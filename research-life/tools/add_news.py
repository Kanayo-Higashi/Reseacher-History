#!/usr/bin/env python3
"""世界のニュース(試作)を data.json の news / sources に入れる。何度実行しても同じ結果。
  python3 tools/add_news.py && python3 tools/build.py
事実は tools/news_data.py に書き、tools/verify_news.py で Wikipedia の記事と日付を突き合わせてある。"""
import json, pathlib, sys, urllib.parse
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from news_data import NEWS
dp = HERE.parent / "data" / "data.json"
d = json.loads(dp.read_text(encoding="utf-8"))

def when(date):
    p = date.split("-")
    return p[0] + "年" + (f"{int(p[1])}月" if len(p) > 1 else "") + (f"{int(p[2])}日" if len(p) > 2 else "")

news = []
for nid, date, place, lat, lon, title, text, kind, wp in NEWS:
    sid = "wp_" + nid
    d["sources"][sid] = {"t": "Wikipedia(英語版): " + wp, "u": "https://en.wikipedia.org/wiki/" + urllib.parse.quote(wp.replace(" ", "_"), safe="_(),:'")}
    news.append({"id": nid, "year": int(date[:4]), "date": date, "when": when(date), "place": place, "lat": lat, "lon": lon,
                 "title": title, "text": text, "kind": kind, "src": [sid], "c": "確認"})
d["news"] = sorted(news, key=lambda n: n["date"])
dp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("news", len(news))
