// DOM スタブでゲームを最後まで動かす簡易シミュレータ(ブラウザ不要)。
//   osascript -l JavaScript tools/sim.js
// 確認すること: 凡例に全員が1回ずつ出る / 人を選んで「人生ゲーム」で、その人から始まる /
//   全員が最後の場面まで進める / 各場面の見出しが空でない / 遊ぶ人の切替ボタンが人数分ある
ObjC.import("Foundation");
const ROOT = $.NSProcessInfo.processInfo.environment.objectForKey("SIM_ROOT").js || ($.NSFileManager.defaultManager.currentDirectoryPath.js);
const rd = f => $.NSString.stringWithContentsOfFileEncodingError(ROOT + "/" + f, $.NSUTF8StringEncoding, null).js;

const els = {};
const mk = sel => ({ sel, innerHTML: "", textContent: "", value: 0, scrollTop: 0, onclick: null, oninput: null, dataset: {}, style: {}, min: 0, max: 0, disabled: false,
  classList: { add() {}, remove() {}, toggle() {}, contains: () => false }, addEventListener() {}, querySelectorAll: () => [], querySelector: () => null });
const q = s => els[s] || (els[s] = mk(s));
const parse = (html, attr) => { const out = [], re = new RegExp(attr + '="([^"]*)"', "g"); let m; while ((m = re.exec(html))) out.push(m[1]); return out; };
const handlers = {};
const fakeAll = s => {
  if (s === "[data-sw]") return parse(q("#panel").innerHTML, "data-sw").map(id => ({ dataset: { sw: id }, set onclick(f) { handlers["sw:" + id] = f; } }));
  if (s === "[data-opt]") return parse(q("#panel").innerHTML, "data-opt").map(id => ({ dataset: { opt: id }, set onclick(f) { handlers["opt:" + id] = f; } }));
  if (s === ".chip") return parse(q("#legend").innerHTML, 'data-id').map(id => ({ dataset: { id }, classList: { toggle() {} }, set onclick(f) { handlers["chip:" + id] = f; } }));
  return [];
};
const chain = () => new Proxy(function () {}, { get: (t, k) => (k === "addTo" || k === "on" || k === "setView" || k === "setStyle" ? () => chain() : chain()), apply: () => chain() });
globalThis.window = globalThis;
globalThis.document = { getElementById: () => null, querySelector: q, querySelectorAll: fakeAll, body: { classList: { contains: () => false, toggle() {}, add() {}, remove() {} } } };
globalThis.L = { map: () => chain(), geoJSON: () => chain(), layerGroup: () => chain(), marker: () => chain(), circleMarker: () => chain(), polyline: () => chain(), divIcon: () => ({}) };
globalThis.setTimeout = f => 0; globalThis.setInterval = () => 0; globalThis.clearInterval = () => {};
globalThis.console = { log() {}, error() {} };

(0, eval)(rd("data/data.js"));
try { (0, eval)(rd("data/world.js")); } catch (e) {}
(0, eval)(rd("app.js"));
(0, eval)(rd("game.js"));

const A = window.__app, D = A.D, out = [], bad = [];
// 凡例
const leg = q("#legend").innerHTML;
const ids = parse(leg, "data-id");
if (ids.length !== D.persons.length || new Set(ids).size !== ids.length) bad.push("凡例の人数が合わない: " + ids.length + "/" + D.persons.length);
out.push("凡例 " + ids.length + "人 / 分野 " + (leg.match(/class="frow"/g) || []).length);

for (const pid of Object.keys(D.game)) {
  A.state.game = null; A.state.sel = pid;           // 人を選んでから
  q("#gamebtn").onclick();                          // 人生ゲームを押す
  const g = A.state.game;
  if (!g || g.pid !== pid) { bad.push(pid + ": 選んだ人で始まらない(" + (g && g.pid) + ")"); continue; }
  let steps = 1, heads = 0;
  for (let i = 0; i < 400; i++) {
    const html = q("#panel").innerHTML;
    if (!/<h1 class="headline">[^<]+<\/h1>/.test(html)) bad.push(pid + " " + g.y + ": 見出しが空");
    else heads++;
    if (i === 0 && !/class="newsbox ingame"/.test(html)) bad.push(pid + ": ニュース欄が出ない");
    if (i === 0) { const sd = q("#gside").innerHTML; if (!/class="gsteps"/.test(sd)) bad.push(pid + ": 場面の一覧が出ない"); const n = parse(sd, "data-sw").length; if (n !== Object.keys(D.game).length) bad.push(pid + ": 切替ボタン " + n); }
    const op = parse(html, "data-opt")[0]; if (op && handlers["opt:" + op]) handlers["opt:" + op]();
    const y0 = A.state.game.y; q("#gnext").onclick(); if (A.state.game.y === y0) break; steps++;
  }
  out.push(pid + ": " + steps + "場面");
}
// 何も選ばずに押す → 始まらず、案内が出る
A.state.game = null; A.state.sel = null; q("#gamebtn").onclick();
if (A.state.game) bad.push("未選択なのにゲームが始まった");
if (!/まず上の名前/.test(q(".hint").textContent)) bad.push("未選択のときの案内が出ない");
// 人を選ぶと、右の欄に『人生を追う』ボタンが出て、押すとその人で始まる
A.state.sel = "pinker"; A.render();
if (!/id="follow"/.test(q("#panel").innerHTML)) bad.push("人物の欄に『人生を追う』ボタンが無い");
if (!/Pinker の人生を追う/.test(q("#gamebtn").textContent)) bad.push("ボタンの文言が人名にならない: " + q("#gamebtn").textContent);
// ゲーム中の「一覧に戻る」
q("#gamebtn").onclick(); if (!A.state.game) bad.push("選択後に始まらない");
q("#backbtn").onclick(); if (A.state.game || A.state.sel) bad.push("一覧に戻れない");
A.state.game = null; A.state.sel = null;
const nh = A.newsHtml(1969, false); out.push("ニュース(1969年): " + (nh.match(/class="nitem/g) || []).length + "件、2000年: " + (A.newsHtml(2000, false).match(/class="nitem/g) || []).length + "件、1999年(無し想定): " + (A.newsHtml(1999, false).match(/nitem/g) || []).length);
A.state.year = 1969; A.render(); if (!/nitem/.test(q("#news").innerHTML)) bad.push("右上のニュース欄が空");
const dump = $.NSProcessInfo.processInfo.environment.objectForKey("SIM_DUMP");
if (dump && dump.js) { const env = k => { const v = $.NSProcessInfo.processInfo.environment.objectForKey(k); return v && v.js; }; A.state.sel = env("SIM_PID") || "pinker"; if (env("SIM_LIST")) { A.state.sel = env("SIM_PID") || "pinker"; A.render(); } else { q("#gamebtn").onclick(); A.state.year = +(env("SIM_YEAR") || 1982); A.state.game.y = A.state.year; A.render(); }
  $(q("#legend").innerHTML + "\n<!--PANEL-->\n" + q("#panel").innerHTML + "\n<!--SIDE-->\n" + q("#gside").innerHTML).writeToFileAtomicallyEncodingError(dump.js, true, $.NSUTF8StringEncoding, null); }
out.push(bad.length ? "NG: " + bad.join(" | ") : "OK 全員最後まで進みました(" + Object.keys(D.game).length + "人)");
out.join("\n");
