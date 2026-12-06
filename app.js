(function () {
  const D = window.DATA;
  const P = Object.fromEntries(D.persons.map(p => [p.id, p]));
  const state = { year: 1971, playing: false, on: Object.fromEntries(D.persons.map(p => [p.id, true])), sel: null, timer: null, news: true };
  const $ = s => document.querySelector(s);
  const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  // ---------- map ----------
  const map = L.map("map", { minZoom: 0, maxZoom: 9, attributionControl: false, zoomSnap: 0.5 }).setView([35, -20], 2);
  L.geoJSON(window.WORLD, { style: { color: "#b9c2c9", weight: 0.7, fillColor: "#f4f1ea", fillOpacity: 1 }, interactive: false }).addTo(map);
  // 端末によっては地図の入れ物の大きさが、読み込みのあとで決まる(アドレスバー、回転、折りたたみの開閉)。
  // 大きさが変わるたびに Leaflet へ知らせないと、地図が真っ白(見えない)になる。
  const fixSize = () => { try { map.invalidateSize(); } catch (e) {} };
  const mapEl = document.getElementById && document.getElementById("map");
  if (window.ResizeObserver && mapEl) new ResizeObserver(fixSize).observe(mapEl);
  if (window.addEventListener) { window.addEventListener("load", fixSize); window.addEventListener("pageshow", fixSize); window.addEventListener("orientationchange", () => setTimeout(fixSize, 300)); }
  setTimeout(fixSize, 400); setTimeout(fixSize, 1500);
  const layer = L.layerGroup().addTo(map);
  const newsLayer = L.layerGroup().addTo(map);

  // ---------- 世界のニュース: その年の前後2年。地図には📰、右上と人生ゲームのパネルに一覧 ----------
  const NEWS_SPAN = 2;
  const newsFor = y => (D.news || []).filter(n => Math.abs(n.year - y) <= NEWS_SPAN).sort((a, b) => Math.abs(a.year - y) - Math.abs(b.year - y) || a.date.localeCompare(b.date));
  function newsHtml(y, inGame) {
    const L2 = newsFor(y);
    if (!state.news) return "";
    const items = L2.length ? L2.map(n => `<details class="nitem${n.year === y ? " ex" : ""}" id="n-${n.id}"><summary><span class="nwhen">${esc(n.when)}</span> ${esc(n.title)}</summary>
      <div class="ntext">${esc(n.text)}</div><div class="nmeta">📍 ${esc(n.place)}・${esc(n.kind)} ${badge(n.c)}</div><div class="src">出典: ${srcLinks(n.src)}</div></details>`).join("")
      : `<div class="nnone">この前後${NEWS_SPAN}年に載せているニュースはありません(載せているのは主要な出来事だけです)。</div>`;
    return `<div class="newsbox${inGame ? " ingame" : ""}"><div class="nhead">📰 世界のニュース <small>${y}年の前後${NEWS_SPAN}年</small></div>${items}</div>`;
  }
  function openNews(id) {
    const el = document.getElementById && document.getElementById("n-" + id);
    if (el) { el.open = true; if (el.scrollIntoView) el.scrollIntoView({ block: "nearest" }); }
  }

  // ---------- helpers ----------
  function srcLinks(ids) {
    return (ids || []).map(id => D.sources[id] ? (D.sources[id].u ? `<a href="${esc(D.sources[id].u)}" target="_blank" rel="noopener">${esc(D.sources[id].t)}</a>` : esc(D.sources[id].t)) : "").filter(Boolean).join(" / ");
  }
  const badge = c => `<span class="badge b-${esc(c)}">${esc(c)}</span>`;
  const fmtYear = t => Math.floor(t);

  // その時点(t)の位置: visit優先 → 通常の最新 from。secondary は別扱い。
  function activeAt(pid, t) {
    const all = D.stays.filter(s => s.person === pid && s.from <= t && t < s.to);
    const visit = all.filter(s => s.visit).sort((a, b) => b.from - a.from)[0];
    const base = all.filter(s => !s.visit && !s.secondary).sort((a, b) => b.from - a.from)[0];
    const sec = all.filter(s => s.secondary);
    return { main: visit || base || null, sec };
  }

  function trail(pid, tEnd) {
    const first = Math.min(...D.stays.filter(s => s.person === pid).map(s => s.from));
    const seq = [];
    for (let t = first + 0.01; t <= tEnd; t += 0.25) {
      const s = activeAt(pid, t).main;
      if (s && (!seq.length || seq[seq.length - 1] !== s)) seq.push(s);
    }
    return seq;
  }

  const show = id => !state.sel || state.sel === id;
  const key = s => s.lat.toFixed(1) + "," + s.lon.toFixed(1);

  // ---------- render ----------
  function render() {
    const y = state.year, t = y + 0.5;
    layer.clearLayers();
    $("#yearlabel").textContent = y;
    $("#slider").value = y;

    // trails
    D.persons.forEach(p => {
      if (!show(p.id)) return;
      const seq = trail(p.id, t);
      for (let i = 1; i < seq.length; i++) {
        const a = seq[i - 1], b = seq[i];
        if (key(a) === key(b)) continue;
        const sure = a.c === "確認" && b.c === "確認";
        L.polyline([[a.lat, a.lon], [b.lat, b.lon]], { color: p.color, weight: 2, opacity: 0.55, dashArray: sure ? null : "6 6" }).addTo(layer);
      }
    });

    // positions
    const now = [];
    D.persons.forEach(p => {
      if (!show(p.id)) return;
      const a = activeAt(p.id, t);
      if (a.main) now.push({ p, s: a.main, sec: a.sec });
    });
    const groups = {};
    now.forEach(n => (groups[key(n.s)] = groups[key(n.s)] || []).push(n));
    Object.values(groups).forEach(g => {
      L.marker([g[0].s.lat, g[0].s.lon], { interactive: false, icon: L.divIcon({ className: "", iconSize: [0, 0], html: `<div class="plabel">${esc(g[0].s.place.replace(/ \(.*\)/, ""))}</div>` }) }).addTo(layer);
      if (g.length > 1) L.circleMarker([g[0].s.lat, g[0].s.lon], { radius: 26, color: "#d6b800", weight: 3, fillColor: "#ffe66b", fillOpacity: 0.35 }).addTo(layer);
      g.forEach((n, i) => {
        const ang = (2 * Math.PI * i) / g.length, r = g.length > 1 ? 16 : 0;
        const dx = Math.cos(ang) * r, dy = Math.sin(ang) * r;
        const sure = n.s.c === "確認";
        const icon = L.divIcon({
          className: "", iconSize: [22, 22], iconAnchor: [11 - dx, 11 - dy],
          html: `<div class="pin ${sure ? "fill" : ""}" style="border-color:${n.p.color};border-style:${sure ? "solid" : "dashed"};background:${sure ? n.p.color : "#fff"}">${esc(n.p.short[0])}</div>`
        });
        L.marker([n.s.lat, n.s.lon], { icon, title: `${n.p.short} — ${n.s.place}` }).on("click", () => selectPerson(n.p.id)).addTo(layer);
        if (state.game) L.circleMarker([n.s.lat, n.s.lon], { radius: 20, color: n.p.color, weight: 3, fillColor: n.p.color, fillOpacity: 0.18 }).addTo(layer);
        n.sec.forEach(sc => L.circleMarker([sc.lat, sc.lon], { radius: 7, color: n.p.color, weight: 2, dashArray: "3 3", fill: false }).bindTooltip(`${n.p.short}: ${sc.role}`).addTo(layer));
      });
    });

    // events of the year
    const evs = D.events.filter(e => e.year === y && e.people.some(show));
    evs.forEach(e => {
      const icon = L.divIcon({ className: "", iconSize: [20, 20], iconAnchor: [10, 10], html: `<div class="evpin">★</div>` });
      L.marker([e.lat, e.lon], { icon, zIndexOffset: 1000, title: e.title }).on("click", () => showEvent(e.id)).addTo(layer);
    });

    // 世界のニュースの印(📰)。その年のものは濃く、前後の年は薄く
    newsLayer.clearLayers();
    if (state.news) newsFor(y).forEach(n => {
      const icon = L.divIcon({ className: "", iconSize: [22, 22], iconAnchor: [11, 11], html: `<div class="npin${n.year === y ? " ex" : ""}">📰</div>` });
      L.marker([n.lat, n.lon], { icon, zIndexOffset: 500, title: `${n.when} ${n.title}` }).on("click", () => openNews(n.id)).addTo(newsLayer);
    });
    const nb = $("#news"); if (nb) nb.innerHTML = newsHtml(y, false);

    syncChips();
    const gOn = !!state.game; if (document.body.classList.contains("game") !== gOn) { document.body.classList.toggle("game", gOn); setTimeout(() => { map.invalidateSize(); if (window.__afterResize) window.__afterResize(gOn); }, 80); }
    if (state.game && window.__renderGame) window.__renderGame(); else if (state.sel) renderPerson(state.sel); else renderYear(now, groups, evs);
  }

  // ---------- panels ----------
  function renderYear(now, groups, evs) {
    let h = `<h2>${state.year}年</h2>`;
    if (window.matchMedia && matchMedia("(max-width:700px),(max-height:520px)").matches) h += newsHtml(state.year, true);   // スマホでは地図の上に重ねず、ここに出す
    if (!now.length) h += `<p>この年に表示できる人がいません(未確認の空白、または出生前)。</p>`;
    now.forEach(n => {
      h += `<div class="card click" data-p="${n.p.id}"><div class="t"><span class="dot" style="background:${n.p.color}"></span> ${esc(n.p.name)} ${badge(n.s.c)}</div>
        <div>${esc(n.s.place)} — ${esc(n.s.role)}</div>
        ${n.s.note && n.s.c !== "推測" ? `<div class="note">${esc(n.s.note)}</div>` : ""}
        <div class="src">出典: ${srcLinks(n.s.src)}</div></div>`;
      n.sec.forEach(sc => { h += `<div class="src">└ 兼任: ${esc(sc.role)} ${badge(sc.c)} ${sc.note ? esc(sc.note) : ""}</div>`; });
    });
    Object.values(groups).filter(g => g.length > 1).forEach(g => {
      h += `<div class="coloc">📍 同じ街に在籍: <b>${esc(g[0].s.place)}</b> — ${g.map(n => esc(n.p.short)).join("・")}<br><span class="src">※在籍記録が同じ街で重なるという意味で、実際に会ったかは別途『出来事』の確認度を参照。</span></div>`;
    });
    h += `<h2>この年の出来事 (${evs.length})</h2>`;
    if (!evs.length) h += `<p class="src">収録済みの出来事はありません。出会いデータは今後追加します。</p>`;
    evs.forEach(e => { h += eventCard(e); });
    const next = D.events.filter(e => e.year > state.year).sort((a, b) => a.year - b.year)[0];
    if (next) h += `<p class="src">次の出来事: <a href="#" data-year="${next.year}">${next.year}年 ${esc(next.title)}</a></p>`;
    $("#panel").innerHTML = h;
    bindPanel();
  }

  function eventCard(e) {
    return `<div class="card click" data-e="${e.id}"><div class="t">★ ${esc(e.when)} — ${esc(e.title)} ${badge(e.c)}</div>
      <div class="src">${esc(e.kind)} / ${esc(e.place)} / ${e.people.map(id => `<span class="who"><span class="dot" style="background:${P[id].color}"></span>${esc(P[id].short)}</span>`).join("")}</div>
      <div>${esc(e.text)}</div>
      ${e.note ? `<div class="note">${esc(e.note)}</div>` : ""}
      <div class="src">出典: ${srcLinks(e.src)}</div></div>`;
  }

  function showEvent(id) {
    const e = D.events.find(x => x.id === id);
    state.sel = null;
    if (state.year !== e.year) { state.year = e.year; render(); }
    map.flyTo([e.lat, e.lon], Math.max(map.getZoom(), 5), { duration: 0.8 });
  }

  function selectPerson(id) { state.sel = id; render(); }

  // mode A: 人物カード(時系列の場面)
  function renderPerson(id) {
    const p = P[id];
    const items = [];
    D.stays.filter(s => s.person === id).forEach(s => items.push({ t: s.from, type: "s", o: s }));
    D.events.filter(e => e.people.includes(id)).forEach(e => items.push({ t: e.year + 0.5, type: "e", o: e }));
    items.sort((a, b) => a.t - b.t);
    let h = `<div class="back" id="back">← 全員の年表示に戻る</div>
      <h2><span class="dot" style="background:${p.color}"></span> ${esc(p.name)}</h2>
      ${D.game && D.game[id] ? `<button class="follow" id="follow">▶ ${esc(label(p))} の人生を追う</button>` : ""}
      <p>${esc(p.bio)}</p><p class="src">出典: ${srcLinks(p.bioSrc)}</p><h2>人生の場面(クリックで地図・年へ移動)</h2>`;
    items.forEach(it => {
      if (it.type === "s") {
        const s = it.o;
        h += `<div class="card click" data-go="${s.lat},${s.lon},${Math.floor(s.from)}"><div class="t">${fmtYear(s.from)}–${s.to > 2026 ? "現在" : fmtYear(s.to)} ${esc(s.place)} ${badge(s.c)}${s.visit ? " (客員・滞在)" : ""}${s.secondary ? " (兼任)" : ""}</div>
          <div>${esc(s.role)}</div>${s.note && s.c !== "推測" ? `<div class="note">${esc(s.note)}</div>` : ""}<div class="src">出典: ${srcLinks(s.src)}</div></div>`;
      } else h += eventCard(it.o);
    });
    $("#panel").innerHTML = h;
    bindPanel();
    const fb = $("#follow"); if (fb) fb.onclick = () => window.__startGame && window.__startGame(id);
  }

  function bindPanel() {
    const panel = $("#panel");
    panel.querySelectorAll("[data-p]").forEach(el => el.onclick = () => selectPerson(el.dataset.p));
    panel.querySelectorAll("[data-e]").forEach(el => el.onclick = ev => { if (ev.target.tagName !== "A") showEvent(el.dataset.e); });
    panel.querySelectorAll("[data-go]").forEach(el => el.onclick = ev => {
      if (ev.target.tagName === "A") return;
      const [la, lo, yr] = el.dataset.go.split(",").map(Number);
      state.year = Math.max(D.meta.yearMin, yr); render();
      map.flyTo([la, lo], Math.max(map.getZoom(), 5), { duration: 0.8 });
    });
    panel.querySelectorAll("[data-year]").forEach(el => el.onclick = ev => { ev.preventDefault(); state.year = +el.dataset.year; render(); });
    const b = $("#back"); if (b) b.onclick = () => { state.sel = null; render(); };
  }

  // ---------- controls ----------
  const sl = $("#slider");
  sl.min = D.meta.yearMin; sl.max = D.meta.yearMax; sl.value = state.year;
  sl.oninput = () => { state.year = +sl.value; render(); };
  $("#play").onclick = () => {
    state.playing = !state.playing;
    $("#play").textContent = state.playing ? "⏸" : "▶";
    clearInterval(state.timer);
    if (state.playing) state.timer = setInterval(() => {
      if (state.year >= D.meta.yearMax) { state.playing = false; $("#play").textContent = "▶"; clearInterval(state.timer); return; }
      state.year++; render();
    }, 700);
  };
  // 一覧には短い名前(日本人は漢字の名前)。フルネームはホバーで出る
  const label = p => /[぀-ヿ一-鿿]/.test(p.name) ? p.name.replace(/\s*\(.*\)/, "") : p.short;
  const chipHtml = p => `<button class="chip" data-id="${p.id}" title="${esc(p.name)}"><span class="dot" style="background:${p.color}"></span>${esc(label(p))}</button>`;
  // 分野ごとにまとめて表示(data.fields)。どの分野にも無い人は『その他』
  const fieldRows = () => {
    const fs = (D.fields || []).map(f => ({ name: f.name, ids: f.ids.filter(id => P[id]) }));
    const used = new Set(fs.flatMap(f => f.ids));
    const rest = D.persons.map(p => p.id).filter(id => !used.has(id));
    if (rest.length || !fs.length) fs.push({ name: "その他", ids: rest });
    return fs.filter(f => f.ids.length);
  };
  $("#legend").innerHTML = fieldRows().map(f => `<section class="frow"><h2 class="flabel">${esc(f.name)} <span class="fcount">${f.ids.length}</span></h2><div class="fchips">${f.ids.map(id => chipHtml(P[id])).join("")}</div></section>`).join("");
  const nbtn = $("#newsbtn"); if (nbtn) nbtn.onclick = () => { state.news = !state.news; nbtn.textContent = state.news ? "📰 ニュース: ON" : "📰 ニュース: OFF"; render(); };
  // スマホ: 研究者の一覧は折りたたみ(押すと開く)。人を選ぶと閉じて、ボタンに名前が出る
  const lbtn = $("#legendbtn");
  if (lbtn) lbtn.onclick = () => { document.body.classList.toggle("legend-open"); };
  function syncChips() {
    if (lbtn) { lbtn.textContent = state.sel && P[state.sel] ? `👥 ${label(P[state.sel])}(選びなおす)` : `👥 研究者を選ぶ(${D.persons.length}人)`; if (state.sel) document.body.classList.remove("legend-open"); }
    const gb = $("#gamebtn"); if (gb) gb.textContent = state.sel && D.game && D.game[state.sel] ? `▶ ${label(P[state.sel])} の人生を追う` : "▶ この人の人生を追う";
    const hint = document.querySelector(".hint"); if (hint && state.sel) hint.textContent = ""; document.querySelectorAll(".chip").forEach(c => c.classList.toggle("sel", c.dataset.id === state.sel)); }
  document.querySelectorAll(".chip").forEach(c => c.onclick = () => { state.game = null; state.sel = state.sel === c.dataset.id ? null : c.dataset.id; render(); });
  render();
  window.__app = { state, render, map, D, P, activeAt, esc, badge, srcLinks, bindPanel, fieldRows, newsHtml, label };
})();
