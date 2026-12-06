#!/usr/bin/env python3
"""news_data.py の各ニュースを Wikipedia の要約(REST API)と突き合わせる。
記事が存在するか / 要約か本文の冒頭に年が出てくるか を調べ、結果を表示する。
  python3 tools/verify_news.py"""
import json, subprocess, sys, pathlib, urllib.parse, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from news_data import NEWS
def get(t):
    u = "https://en.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(t.replace(" ", "_"), safe="")
    import time
    for wait in (0, 3, 8, 20):
        time.sleep(wait)
        r = subprocess.run(["curl", "-sSL", "--max-time", "30", "-A", "research-life/1.0 (verify)", u], capture_output=True)
        try:
            d = json.loads(r.stdout)
        except Exception:
            continue
        if d.get("extract") is not None: return d
        if d.get("type", "").endswith("not_found"): return None
    return None
res = {}
for n in NEWS:
    nid, date, title = n[0], n[1], n[8]
    time.sleep(0.4); d = get(title)
    if not d: print("NG 記事なし", nid, title); continue
    ex = (d.get("extract") or "")
    y = date[:4]
    import datetime
    mon = ""
    if len(date) >= 7:
        mon = datetime.date(2000, int(date[5:7]), 1).strftime("%B")
    day = str(int(date[8:10])) if len(date) >= 10 else ""
    ok_y = y in ex; ok_md = bool(mon and mon in ex and (not day or day in ex))
    res[nid] = {"page": d["content_urls"]["desktop"]["page"], "title": d["title"], "yearInExtract": ok_y, "dateInExtract": ok_md, "extract": ex[:300]}
    print(("OK " if ok_y else "?? "), ("日付も一致 " if ok_md else "日付は要約に無し"), nid, date, "|", d["title"])
pathlib.Path(__file__).with_name("news_verify.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
