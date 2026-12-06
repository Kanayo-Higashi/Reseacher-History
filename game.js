(function () {
  const A = window.__app, D = A.D, esc = A.esc, badge = A.badge, srcLinks = A.srcLinks;
  const $ = s => document.querySelector(s);

  const G = () => A.state.game;
  const cfg = () => D.game[G().pid];
  const born = () => cfg().born != null ? cfg().born : cfg().start;

  let last = "feldman";
  function startGame(pid) {
    const st = A.state; last = pid;
    st.sel = pid; st.game = { pid, y: D.game[pid].start, chosen: {} };
    st.year = st.game.y; A.render(); fly();
  }
  function fly() {
    const s = A.activeAt(G().pid, G().y + 0.5).main;
    A.map.fitBounds([[-58, -165], [72, 190]], { animate: false });
  }
  // 特筆事項のある年だけを順にたどる(何も変わらない年は飛ばす)
  function keyYears() {
    const g = G(), c = cfg(), set = new Set([c.start, c.end]);
    D.life.filter(e => e.person === g.pid).forEach(e => set.add(e.year));
    D.events.filter(e => e.people.includes(g.pid)).forEach(e => set.add(e.year));
    c.branches.forEach(b => set.add(b.year));
    D.stays.filter(s => s.person === g.pid && !s.secondary).forEach(s => set.add(Math.floor(s.from)));
    for (let y = c.start; y <= c.end; y++) {
      const st = A.activeAt(g.pid, y + 0.5).main;
      if (c.stories[y] && st && D.world.some(w => w.year === y && w.where.some(k => k === "*" || st.place.startsWith(k)))) set.add(y);
    }
    return [...set].filter(y => y >= c.start && y <= c.end).sort((a, b) => a - b);
  }
  function go(dir) {
    const g = G(), ys = keyYears();
    const t = dir > 0 ? ys.find(y => y > g.y) : [...ys].reverse().find(y => y < g.y);
    if (t == null) return;
    g.y = t; A.state.year = t; A.render(); fly();
  }
  function placeCard(stay, y) {
    return D.places.find(p => stay && stay.place.startsWith(p.key) && p.from <= y && y < p.to) ||
           D.places.find(p => stay && stay.place.startsWith(p.key.split(" ")[0]) && p.from <= y && y < p.to);
  }

  const rad = x => x * Math.PI / 180;
  const hav = (a, b) => { const R = 6371, dLa = rad(b.lat - a.lat), dLo = rad(b.lon - a.lon), s = Math.sin(dLa / 2) ** 2 + Math.cos(rad(a.lat)) * Math.cos(rad(b.lat)) * Math.sin(dLo / 2) ** 2; return 2 * R * Math.asin(Math.sqrt(s)); };
  function travelled(y) {
    const seq = D.stays.filter(s => s.person === G().pid && !s.visit && !s.secondary && Math.floor(s.from) <= y).sort((a, b) => a.from - b.from);
    let tot = 0; for (let i = 1; i < seq.length; i++) { const d = hav(seq[i - 1], seq[i]); if (d > 50) tot += d; }
    return Math.round(tot / 10) * 10;
  }
  function venuesOf(pc) { return (pc && pc.venues || []).map(id => D.venues.find(v => v.id === id)).filter(Boolean); }
  function focus(stay, pc) { const v = venuesOf(pc).find(v => v.lat != null); return v ? { lat: v.lat, lon: v.lon, name: v.name } : (stay ? { lat: stay.lat, lon: stay.lon, name: stay.place } : null); }
  const jpPlace = p => { const m = cfg().jp; const k = Object.keys(m).find(x => p.startsWith(x)); return k ? m[k] : p; };

  window.__renderGame = function () {
    const g = G(), c = cfg(), y = g.y, P = A.P[g.pid];
    const stay = A.activeAt(g.pid, y + 0.5).main || A.activeAt(g.pid, y + 0.99).main;
    const pc = placeCard(stay, y);
    const ys = keyYears(), idx = ys.indexOf(y), prevY = ys[idx - 1];
    const br = c.branches.find(b => b.year === y);
    const answered = br && g.chosen[br.year];
    const st = c.stories[y] || { h: "", t: "" };
    const cap = $("#mapcap");
    if (cap) cap.innerHTML = stay ? `📍 ${esc(jpPlace(stay.place))} <a href="https://www.google.com/maps/@${(focus(stay, pc) || stay).lat},${(focus(stay, pc) || stay).lon},16z" target="_blank" rel="noopener">Googleマップで開く↗</a>` : "";
    g.zoomed = false; setZoomBtn();

    // ---- 左のサイドバー: 戻る / 人物 / 場面の一覧(クリックで移動)/ 遊ぶ人を変える ----
    const fieldOf = (fs => { const f = fs.find(f => f.ids.includes(g.pid)); return f ? f.name : ""; })(A.fieldRows());
    const firstOpen = (c.branches.find(b2 => !g.chosen[b2.year]) || {}).year;   // 未回答の最初の分岐。そこより先へは飛べない
    let side = `<div class="gperson"><span class="dot big" style="background:${P.color}"></span><div><div class="gname">${esc(P.name)}</div><div class="gfield">${esc(fieldOf)}</div></div></div>
      ${P.bio ? `<p class="gbio">${esc(P.bio)}</p>` : ""}
      <div class="gsteps-h">場面 <b>${idx + 1}</b> / ${ys.length}</div>
      <ol class="gsteps">` + ys.map(yy => {
        const hd = (c.stories[yy] || {}).h || "";
        const locked = firstOpen != null && yy > firstOpen;
        return `<li class="${yy === y ? "now" : yy < y ? "done" : "todo"}${locked ? " lock" : ""}" ${locked ? "" : `data-y="${yy}"`} id="gs-${yy}"><span class="gy">${yy}</span><span class="gh">${esc(hd)}</span></li>`;
      }).join("") + `</ol>
      <details class="swdet"><summary>遊ぶ人を変える</summary><div class="swrow">` + A.fieldRows().map(f => {
      const ids = f.ids.filter(id => D.game[id]);
      return ids.length ? `<div class="swgroup"><span class="swlabel">${esc(f.name)}</span>` + ids.map(id => `<button class="swbtn${id === g.pid ? " on" : ""}" data-sw="${id}" title="${esc(A.P[id].name)}"><span class="dot" style="background:${A.P[id].color}"></span>${esc(A.label(A.P[id]))}</button>`).join("") + `</div>` : "";
    }).join("") + `</div></details>`;
    const gs = $("#gside"); if (gs) gs.innerHTML = side;

    let h = "";
    if (prevY != null && y - prevY > 1) h += `<div class="skip">${y - prevY > 2 ? `${prevY + 1}〜${y - 1}年` : `${y - 1}年`}は特筆事項なし(省略)</div>`;
    h += `<div class="hero"><div class="bigyear">${y}<small>年</small> <span class="agebar">${stay ? `<span class="placechip">📍 ${esc(jpPlace(stay.place))}</span>` : ""}<span class="agechip">約${y - born()}歳</span></span></div>
      <h1 class="headline">${esc(st.h)}</h1><p class="story">${esc(st.t)}</p>${st.warn ? `<p class="warn">⚠ ${esc(st.warn)}</p>` : ""}</div>`;
    h += A.newsHtml(y, true);

    // 写真(権利を確認し、ローカルに保存済みのものだけ表示)
    const vids = venuesOf(pc).map(v => v.id);
    const imgs = D.images.filter(im => vids.includes(im.venue) && (im.when === "now" || (im.from <= y && y <= im.to)));
    const WHEN = { then: ["当時", "w-then"], era: ["同年代の写真(この場面の年のものではありません)", "w-era"], now: ["現在の姿(当時ではありません)", "w-now"] };
    const rank = im => ({ then: 0, era: 1, now: 2 }[im.when || "then"]);
    const locals = imgs.filter(im => im.local).sort((a, b) => rank(a) - rank(b));
    const best = locals.length ? rank(locals[0]) : 9;
    // 当時/同年代の写真があれば「現在の姿」は出さない。最大2枚。
    const shown = locals.filter(im => best === 2 || rank(im) < 2).slice(0, 2);
    if (shown.length) h += `<div class="figs">` + shown.map(im => { const w = WHEN[im.when || "then"]; return `<figure><img class="photoimg" src="images/${esc(im.local)}" alt="${esc(im.title)}"><figcaption><span class="wtag ${w[1]}">${w[0]}</span> ${esc(im.title)} (${esc(im.year)}) / ${esc(im.creator || "作者不明")} / ${esc(im.holder)} / ${esc(im.license)} / <a href="${esc(im.page)}" target="_blank" rel="noopener">出典ページ↗</a></figcaption></figure>`; }).join("") + `</div>`;
    // 一次資料の一言 (B)
    if (st.quote) {
      const q = st.quote;
      h += `<blockquote class="quote"><div class="qen">“${esc(q.en)}”</div><div class="qja">${esc(q.ja)}</div><div class="qwho">— ${esc(q.who)} ${badge(q.c)}</div>${q.note ? `<div class="qnote">${esc(q.note)}</div>` : ""}<div class="src">出典: ${srcLinks(q.src)}</div></blockquote>`;
    }
    // 数字で体感 (C)
    const dist = travelled(y);
    let nums = "";
    if (dist != null) nums += `<div class="num"><div class="nl">ここまでの累計移動距離</div><div class="nv">約${dist.toLocaleString()} km</div><div class="ns">地球${(dist / 40075).toFixed(2)}周分(都市の座標から直線で概算)</div></div>`;
    (st.stats || []).forEach(s => { nums += `<div class="num"><div class="nl">${esc(s.label)}</div><div class="nv sm">${esc(s.value)}</div><div class="ns">${srcLinks(s.src)}</div></div>`; });
    h += `<div class="nums">${nums}</div>`;
    if (st.dots) {
      const t = st.dots; let dd = "";
      for (let i = 0; i < t.total; i++) dd += `<span class="pdot ${i < t.solid ? "s" : "f"}"></span>`;
      h += `<div class="dots"><div class="dl">${esc(t.label)} <span class="src">(1つ=${esc(t.unitLabel)})</span></div><div class="dwrap">${dd}</div><div class="src">${esc(t.note)} 出典: ${srcLinks(t.src)} ${badge(t.c)}</div></div>`;
    }

    // 分岐
    if (br) {
      h += `<div class="branch"><div class="tagline">🎲 分岐</div><div class="q">${esc(br.q)}</div>`;
      if (!answered) h += `<div class="btnrow">` + br.opts.map(o => `<button class="btn" data-opt="${o.id}">${esc(o.t)}</button>`).join("") + `</div><div class="src">※選択肢は実際の記録に沿った演出です。</div>`;
      else {
        const mine = br.opts.find(o => o.id === answered), act = br.opts.find(o => o.id === br.actual);
        h += `<div>あなたの選択: <b>${esc(mine.t)}</b></div>`;
        h += answered === br.actual ? `<div>→ 記録上の本人と<b>同じ選択</b>でした。</div>` : `<div>→ 記録上の本人は <b>${esc(act.t)}</b> を選びました。あなたの選択のその先は、資料がなく<b>わかりません</b>。ここから記録どおりの道に戻ります。</div>`;
        h += `<div class="note">記録: ${esc(br.real)}${br.note ? "<br>" + esc(br.note) : ""}</div><div class="src">出典: ${srcLinks(br.src)} ${badge(br.c)}</div>`;
      }
      h += `</div>`;
    }

    h += `<div class="gnav btnrow"><button class="btn" id="gprev" ${idx <= 0 ? "disabled" : ""}>◀ 前の場面</button>
      <button class="btn primary" id="gnext" ${idx >= ys.length - 1 || (br && !answered) ? "disabled" : ""}>${br && !answered ? "先に選択してください" : (idx >= ys.length - 1 ? "ここまで" : "次の場面へ ▶")}</button></div>`;

    // ---- 根拠・出典(折りたたみ) ----
    const life = D.life.filter(e => e.person === g.pid && e.year === y);
    const ev = D.events.filter(e => e.people.includes(g.pid) && e.year === y);
    const world = D.world.filter(w => w.year === y && stay && w.where.some(k => k === "*" || stay.place.startsWith(k)));
    const photos = imgs.filter(im => !im.local && im.when !== "now");
    let d = "";
    if (st.src && st.src.length) d += `<div class="src">この場面の主な出典: ${srcLinks(st.src)}</div>`;
    if (stay) d += `<div class="card"><div class="t">📍 ${esc(stay.place)} ${badge(stay.c)}</div><div>${esc(stay.role)}</div>${stay.note && stay.c !== "推測" ? `<div class="note">${esc(stay.note)}</div>` : ""}<div class="src">出典: ${srcLinks(stay.src)}</div></div>`;
    life.forEach(e => { d += `<div class="card"><div class="t">${esc(e.when)} ${badge(e.c)}</div><div>${esc(e.text)}</div>${e.note ? `<div class="note">${esc(e.note)}</div>` : ""}<div class="src">出典: ${srcLinks(e.src)}</div></div>`; });
    ev.forEach(e => { d += `<div class="card"><div class="t">★ ${esc(e.when)} — ${esc(e.title)} ${badge(e.c)}</div><div>${esc(e.text)}</div>${e.note ? `<div class="note">${esc(e.note)}</div>` : ""}<div class="src">出典: ${srcLinks(e.src)}</div></div>`; });
    world.forEach(w => { d += `<div class="card"><div class="t">🌏 ${esc(w.when)} — ${esc(w.title)} ${badge(w.c)}</div><div>${esc(w.text)}</div>${w.note ? `<div class="note">${esc(w.note)}</div>` : ""}<div class="src">出典: ${srcLinks(w.src)}</div></div>`; });
    if (pc && pc.src.length) d += `<div class="card"><div>${esc(pc.text)} ${badge(pc.c)}</div><div class="src">出典: ${srcLinks(pc.src)}</div></div>`;
    if (photos.length) {
      d += `<div class="t" style="margin-top:8px">📷 当時の実物の写真(所蔵館のページ・外部リンク)</div>` + photos.map(ph => `<a class="photo" href="${esc(ph.page)}" target="_blank" rel="noopener"><div class="pt">${esc(ph.title)} ↗</div><div class="src">${esc(ph.year)} / ${esc(ph.holder)} / ${esc(ph.rights)}</div></a>`).join("") +
        `<div class="cap">権利の都合でゲーム内には埋め込めません。題名・年・権利表示は各ページの記載から転記したもので、画像そのものは私は確認していません。</div>`;
    }
    h += `<details class="evidence"><summary>📚 根拠・出典を開く(${life.length + ev.length + world.length + photos.length + 1}件)</summary>${d}</details>`;

    $("#panel").innerHTML = h;
    $("#panel").scrollTop = 0;
    document.querySelectorAll("[data-sw]").forEach(b => b.onclick = () => startGame(b.dataset.sw));
    document.querySelectorAll("[data-y]").forEach(li => li.onclick = () => { const t = +li.dataset.y; g.y = t; A.state.year = t; A.render(); fly(); });
    const cur = document.getElementById && document.getElementById("gs-" + y), gsd = $("#gside");
    // 左の列が独立してスクロールする(PC)ときだけ、現在の場面が見える位置へ。スマホでは画面全体が動いてしまうのでしない
    if (cur && gsd && window.getComputedStyle && getComputedStyle(gsd).position === "fixed") gsd.scrollTop = Math.max(0, cur.offsetTop - 160);
    const mn = document.querySelector("main"); if (mn) mn.scrollTop = 0;
    $("#gprev").onclick = () => go(-1);
    $("#gnext").onclick = () => go(1);
    document.querySelectorAll("[data-opt]").forEach(b => b.onclick = () => { g.chosen[br.year] = b.dataset.opt; window.__renderGame(); });
  };

  function setZoomBtn() { const b = $("#mapzoom"); if (b) b.textContent = G() && G().zoomed ? "🌏 世界全体" : "🔍 この街へ"; }
  $("#mapzoom").onclick = () => {
    const g = G(); if (!g) return; g.zoomed = !g.zoomed; setZoomBtn();
    const s = A.activeAt(g.pid, g.y + 0.5).main, f = s && focus(s, placeCard(s, g.y));
    if (g.zoomed && f) A.map.flyTo([f.lat, f.lon], 8, { duration: 1.4 }); else A.map.flyTo([15, 10], 0.5, { duration: 1.2 });
  };
  window.__afterResize = on => { if (on && G()) fly(); };
  window.__startGame = startGame;
  // 人を選んでから押すと、その人の人生が始まる。未選択なら、名前の一覧を光らせて案内する
  $("#gamebtn").onclick = () => {
    const sel = A.state.sel;
    if (sel && D.game[sel]) return startGame(sel);
    const hint = document.querySelector(".hint"); if (hint) hint.textContent = "👆 まず上の名前から1人選んでください";
    const lg = $("#legend"); if (lg) { lg.classList.add("pulse"); setTimeout(() => lg.classList.remove("pulse"), 1600); }
  };
  $("#backbtn").onclick = () => { A.state.game = null; A.state.sel = null; A.render(); };
})();
