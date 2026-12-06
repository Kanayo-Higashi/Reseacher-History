"""data/data.json -> data/data.js (file:// でも開けるようにする)"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
d = json.loads((root/"data"/"data.json").read_text(encoding="utf-8"))
(root/"data"/"data.js").write_text("window.DATA = " + json.dumps(d, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
# 古いファイルをスマホのブラウザが使い続けないよう、index.html の読み込みに版番号(?v=)をつける
import re, time
ip = root/"index.html"; h = ip.read_text(encoding="utf-8"); v = str(int(time.time()))
h = re.sub(r'((?:href|src)="(?:style\.css|app\.js|game\.js|data/data\.js|data/world\.js))(?:\?v=\d+)?"', lambda m: m.group(1) + "?v=" + v + '"', h)
ip.write_text(h, encoding="utf-8")
print("ok", len(d["persons"]), "persons", len(d["stays"]), "stays", len(d["events"]), "events")
