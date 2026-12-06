"""data/data.json -> data/data.js (file:// でも開けるようにする)"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
d = json.loads((root/"data"/"data.json").read_text(encoding="utf-8"))
(root/"data"/"data.js").write_text("window.DATA = " + json.dumps(d, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print("ok", len(d["persons"]), "persons", len(d["stays"]), "stays", len(d["events"]), "events")
