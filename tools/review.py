#!/usr/bin/env python3
"""data/image_candidates.json から、写真候補を見て選べる review.html を作る。
  python3 tools/review.py   → review.html をブラウザで開く
画面で「採用」にチェックし、when(当時/同年代/現在)・年代を直して「JSONを書き出す」を押す。
書き出された image_candidates.json を data/ に上書きし、python3 tools/fetch_images.py を実行する。
サムネイルはCommonsから読み込むので、ネットに繋がった状態で開くこと。
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
cands = json.loads((ROOT / "data" / "image_candidates.json").read_text(encoding="utf-8"))
data = json.loads((ROOT / "data" / "data.json").read_text(encoding="utf-8"))
venues = {v["id"]: v["name"] for v in data["venues"]}
have = [im["id"] for im in data["images"] if im.get("local")]
html = """<!doctype html><meta charset="utf-8"><title>写真候補レビュー</title>
<style>body{font-family:sans-serif;margin:16px;background:#f6f6f2}h1{font-size:18px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}
.c{background:#fff;border:2px solid #ddd;border-radius:8px;padding:8px;font-size:12px}.c.on{border-color:#2e7d32;background:#f1fbf2}
.c img{width:100%;height:190px;object-fit:contain;background:#eee;border-radius:4px}
.c label{display:block;margin-top:4px}.c input[type=number]{width:70px}button{font-size:14px;padding:8px 14px}
.m{color:#555;margin:2px 0}.d{background:#fff;padding:8px;border-radius:6px;margin-bottom:10px;font-size:13px}</style>
<h1>写真候補レビュー</h1>
<div class="d">「採用」にチェック → 種類(when)と年代を確認 → 一番下の「JSONを書き出す」。<br>
when: <b>当時</b>=その場所・その年代の写真 / <b>同年代</b>=同じ街の同じ年代 / <b>現在</b>=いまの姿(画面に「当時ではありません」と出ます)。<br>
ライセンス・作者・撮影日は Commons のページ記載から取ったものです。写真の内容が場面に合うかは、目で見て判断してください。</div>
<div class="g" id="g"></div><p><button id="dl">JSONを書き出す</button> <span id="n"></span></p>
<script>
const C=@@C@@, V=@@V@@, HAVE=@@H@@;
const g=document.getElementById('g');
const W={then:'当時',era:'同年代',now:'現在'};
C.forEach((c,i)=>{
 const d=document.createElement('div');d.className='c'+(c.approve?' on':'');
 d.innerHTML=`<a href="${c.page}" target="_blank"><img loading="lazy" src="${c.thumb}" alt=""></a>
 <div><b>${c.title}</b></div><div class="m">${V[c.venue]||c.venue} / 撮影年 ${c.year}${c.dateRaw?'('+c.dateRaw.slice(0,30)+')':''}</div>
 <div class="m">${c.license} / ${c.creator?c.creator.slice(0,70):'作者不明'}</div>
 <div class="m">${HAVE.includes(c.id)?'※取り込み済み':''}</div>
 <label><input type="checkbox" ${c.approve?'checked':''} data-k="approve"> 採用</label>
 <label>when <select data-k="when">${Object.entries(W).map(([k,v])=>`<option value="${k}" ${c.when===k?'selected':''}>${v}</option>`).join('')}</select></label>
 <label>表示する年 <input type="number" data-k="from" value="${c.from??c.year}"> 〜 <input type="number" data-k="to" value="${c.to??c.year+1}"></label>
 <label>用途 <select data-k="role">${['','birthplace','university','event'].map(r=>`<option ${c.role===r?'selected':''}>${r}</option>`).join('')}</select></label>`;
 d.addEventListener('change',e=>{const k=e.target.dataset.k;if(!k)return;
  c[k]=k==='approve'?e.target.checked:(['from','to'].includes(k)?+e.target.value:(e.target.value||null));
  d.classList.toggle('on',!!c.approve);document.getElementById('n').textContent=C.filter(x=>x.approve).length+' 件を採用';});
 g.appendChild(d);});
document.getElementById('n').textContent=C.filter(x=>x.approve).length+' 件を採用';
document.getElementById('dl').onclick=()=>{const a=document.createElement('a');
 a.href=URL.createObjectURL(new Blob([JSON.stringify(C,null,1)],{type:'application/json'}));
 a.download='image_candidates.json';a.click();};
</script>"""
html = html.replace("@@C@@", json.dumps(cands, ensure_ascii=False).replace("</", "<\\/")).replace("@@V@@", json.dumps(venues, ensure_ascii=False)).replace("@@H@@", json.dumps(have))
(ROOT / "review.html").write_text(html, encoding="utf-8")
print("review.html を作りました。ブラウザで開いてください。")
