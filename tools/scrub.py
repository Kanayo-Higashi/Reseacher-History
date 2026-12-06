#!/usr/bin/env python3
"""公開前の仕上げ: ①個人情報を取り除く ②一次資料の無い項目を外す。data/data.json を上書きする。
  python3 tools/add_researchers.py && ... && python3 tools/add_researchers_7.py && python3 tools/scrub.py && python3 tools/build.py
add_researchers*.py を回し直すと元に戻るので、必ずこの順で通す(build.py の前)。

方針(公開の約束):
 ① 個人情報: 誕生日(月日)・結婚/配偶者/子/親きょうだい等の家族・病気や死因・アルバイトは載せない。生年(年だけ)と、仕事上の経歴は載せる。
 ② 一次資料: 項目ごとに、一次資料(本人のCV・サイト、大学/研究機関/学会の公式ページ、公的DB、本人の論文・学位論文等)のリンクが
    1つも無いものは載せない。Wikipedia・報道・ブログ・書誌の集約サイト・調査メモ(Google Doc のタブ)だけが根拠のものは、外す。
    外した項目は tools/scrub_report.json に残す(一次資料が見つかったら、add_researchers*.py に出典を足せば自動で戻る)。
 ③ 場面が4つに満たない人物は、人物ごと表示しない(ゲームにならないため)。
"""
import json, re, sys, pathlib, collections

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from audit_sources import is_secondary

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIN_SCENES = 4

# ---- ① 個人情報 ------------------------------------------------------------
# 文単位で削除する語。研究の話題として出てくる語(下の ALLOW)は先に伏せてから判定する。
SENSITIVE = re.compile(
    r"誕生日|生年月日|結婚|婚約|離婚|再婚|妻|夫妻|夫(?:は|の|と|が|を)|配偶者(?!選択)|息子|娘|祖父|祖母|両親|孫|家族|"
    r"[兄姉弟妹](?!子)|兄弟|(?<![祖])父|母(?![子語校国体])|"
    r"病気|病没|病で|癌|がん|肺炎|中皮腫|精神科|入院|手術|自殺|死因|葬|アルバイト|バイト|"
    r"子は.{0,12}人|年齢を偽|ガールフレンド|恋人")
ALLOW = ["チンパンジーの兄弟姉妹", "兄弟弟子", "師弟", "弟子", "母子関係", "父性", "母親", "ヒトの配偶者選択", "配偶者選択", "子どもに", "子どもの", "子ども期", "子どもと"]
_MD = re.compile(r"\d{1,2}月\d{1,2}日")


def _protect(s):
    for i, a in enumerate(ALLOW):
        s = s.replace(a, f"\x00{i}\x00")
    return s


def _restore(s):
    return re.sub(r"\x00(\d+)\x00", lambda m: ALLOW[int(m.group(1))], s)


def scrub_text(s):
    """文字列から、個人情報にあたる文を取り除く。誕生日は年だけに直す。"""
    if not isinstance(s, str) or not s:
        return s
    # 生まれ・誕生日のそばの月日は、年だけにする
    if re.search(r"生まれ|誕生|生\)|生[、。]|に生", s):
        s = re.sub(r"(\d{4}年)\d{1,2}月\d{1,2}日", r"\1", s)
        s = re.sub(r"(?:^|(?<=。))\s*\d{1,2}月\d{1,2}日、", "", s)
        s = re.sub(r"(\d{4}年)?\d{1,2}月\d{1,2}日(?=(?:に)?生まれ|生)", lambda m: m.group(1) or "", s)
    parts = re.split(r"(?<=。)", s)
    keep = []
    for p in parts:
        if SENSITIVE.search(_protect(p)):
            continue
        keep.append(p)
    return "".join(keep).strip()


def _sens(s):
    return isinstance(s, str) and bool(SENSITIVE.search(_protect(s)))


# 見出しなど、文を削ると意味が変わるものの手直し(人物, 年) → 見出し
H_OVERRIDE = {("feldman", "1964"): "大学を卒業、最初の分かれ道", ("price", "1966"): "ある年の出来事(省略)",
              ("price", "1927"): "少年期(省略)", ("maynardsmith", "1928"): "Somerset で、自然史に興味を持つ", ("maynardsmith", "1975"): "Price と、Hamilton・Maynard Smith"}


def scrub_all(d, rep):
    def S(x, where):
        y = scrub_text(x)
        if y != x:
            rep["scrubbed"].append(where)
        return y

    for p in d["persons"]:
        p["bio"] = S(p["bio"], f'bio:{p["id"]}')
    for s in d["stays"]:
        r = S(s["role"], f'stay:{s["person"]}:{s["from"]}')
        s["role"] = r or "この時期の居所(詳細は省略)"
        if s.get("note"):
            s["note"] = S(s["note"], f'stay-note:{s["person"]}') or None
            if s["note"] is None:
                del s["note"]
    out = []
    for l in d["life"]:
        t = S(l["text"], f'life:{l["person"]}:{l["year"]}')
        if not t:
            rep["dropped"].append(f'life:{l["person"]}:{l["year"]}:個人情報のみ')
            continue
        l["text"] = t
        if l.get("note"):
            l["note"] = S(l["note"], "life-note") or None
            if l["note"] is None:
                del l["note"]
        out.append(l)
    d["life"] = out
    out = []
    for e in d["events"]:
        if _sens(e["title"]) or _sens(e.get("kind", "")):
            rep["dropped"].append(f'event:{e["id"]}:個人情報')
            continue
        t = S(e["text"], f'event:{e["id"]}')
        if not t:
            rep["dropped"].append(f'event:{e["id"]}:個人情報のみ')
            continue
        e["text"] = t
        if e.get("note"):
            e["note"] = S(e["note"], "event-note") or None
            if e["note"] is None:
                del e["note"]
        out.append(e)
    d["events"] = out
    for pid, g in d["game"].items():
        if g.get("bornNote"):
            g["bornNote"] = S(g["bornNote"], f"bornNote:{pid}") or "生年の根拠は資料による"
        for y in list(g["stories"]):
            st = g["stories"][y]
            if (pid, y) in H_OVERRIDE:
                st["h"] = H_OVERRIDE[(pid, y)]
            elif _sens(st["h"]):
                rep["manual"].append(f"見出しに個人情報: {pid} {y} {st['h']}")
            t = S(st["t"], f"story:{pid}:{y}")
            if not t:
                rep["dropped"].append(f"story:{pid}:{y}:個人情報のみ")
                del g["stories"][y]
                continue
            st["t"] = t
            if st.get("warn"):
                w = S(st["warn"], f"warn:{pid}:{y}")
                if w:
                    st["warn"] = w
                else:
                    del st["warn"]
        for b in g["branches"]:
            for k in ("q", "real", "note"):
                if b.get(k) and _sens(b[k]):
                    rep["manual"].append(f"分かれ道に個人情報: {pid} {b['year']} {k}")
        g["branches"] = [b for b in g["branches"] if not (_sens(b.get("q")) or _sens(b.get("real")))]


# ---- ② 一次資料 ------------------------------------------------------------
def gate(d, rep):
    prim = {k for k, v in d["sources"].items() if not is_secondary(v["u"])}
    ok = lambda src: any(s in prim for s in (src or []))
    for p in d["persons"]:
        if not ok(p.get("bioSrc")):
            p["bio"] = "(一次資料で確かめられた事実だけを、場面ごとに載せています。)"
    n0 = collections.Counter()
    keep_stays = []
    for s in d["stays"]:
        if ok(s.get("src")):
            keep_stays.append(s)
        else:
            rep["hidden"].append(f'stay:{s["person"]}:{s["from"]}')
    d["stays"] = keep_stays
    d["life"] = [l for l in d["life"] if ok(l.get("src")) or rep["hidden"].append(f'life:{l["person"]}:{l["year"]}')]
    d["events"] = [e for e in d["events"] if ok(e.get("src")) or rep["hidden"].append(f'event:{e["id"]}')]
    for pid, g in d["game"].items():
        for y in list(g["stories"]):
            if not ok(g["stories"][y].get("src")):
                rep["hidden"].append(f"story:{pid}:{y}")
                del g["stories"][y]
        g["branches"] = [b for b in g["branches"] if ok(b.get("src")) or rep["hidden"].append(f'branch:{pid}:{b["year"]}')]
    # 整合: 場面・在籍・年表が互いに食い違わないように、安定するまで削る
    for _ in range(20):
        changed = False
        for pid, g in d["game"].items():
            if not g["stories"]:
                continue
            base = sorted((s for s in d["stays"] if s["person"] == pid and not s.get("visit") and not s.get("secondary")), key=lambda s: s["from"])
            first = int(base[0]["from"]) if base else 9999
            for y in list(g["stories"]):
                if int(y) < first:
                    del g["stories"][y]; changed = True
            if not g["stories"]:
                continue
            ys = sorted(int(y) for y in g["stories"])
            if g["start"] != ys[0] or g["end"] != ys[-1]:
                g["start"], g["end"] = ys[0], ys[-1]; changed = True
            keys = {g["start"], g["end"]}
            # 在籍の開始年・年表・分かれ道の年は、場面が必要。無ければ、その項目のほうを外す
            for s in list(d["stays"]):
                if s["person"] == pid and not s.get("secondary") and g["start"] <= int(s["from"]) <= g["end"] and str(int(s["from"])) not in g["stories"]:
                    d["stays"].remove(s); rep["hidden"].append(f'stay:{pid}:{s["from"]}(場面なし)'); changed = True
            for l in list(d["life"]):
                if l["person"] == pid and g["start"] <= l["year"] <= g["end"] and str(l["year"]) not in g["stories"]:
                    d["life"].remove(l); rep["hidden"].append(f'life:{pid}:{l["year"]}(場面なし)'); changed = True
            for e in d["events"]:
                if pid in e["people"] and g["start"] <= e["year"] <= g["end"] and str(e["year"]) not in g["stories"]:
                    e["people"].remove(pid); rep["hidden"].append(f'event-person:{e["id"]}:{pid}'); changed = True
            for b in list(g["branches"]):
                if not (g["start"] <= b["year"] <= g["end"]) or str(b["year"]) not in g["stories"]:
                    g["branches"].remove(b); changed = True
        n = len(d["events"])
        d["events"] = [e for e in d["events"] if len(e["people"]) >= 1]
        if len(d["events"]) != n:
            changed = True
        if not changed:
            break
    # 場面が少なすぎる人は、人物ごと外す
    gone = {pid for pid, g in d["game"].items() if len(g["stories"]) < MIN_SCENES}
    for pid in sorted(gone):
        rep["persons_hidden"].append(pid)
    d["persons"] = [p for p in d["persons"] if p["id"] not in gone]
    d["stays"] = [s for s in d["stays"] if s["person"] not in gone]
    d["life"] = [l for l in d["life"] if l["person"] not in gone]
    for e in d["events"]:
        e["people"] = [p for p in e["people"] if p not in gone]
    d["events"] = [e for e in d["events"] if e["people"]]
    for pid in gone:
        d["game"].pop(pid, None)
    for f in d["fields"]:
        f["ids"] = [i for i in f["ids"] if i not in gone]
    # 他の人物の場面に出てくる、外した人物への相互参照は、本文の言及なので残す(名前の言及だけで、個人情報や未確認の主張は足していない)


def main():
    dp = ROOT / "data" / "data.json"
    d = json.loads(dp.read_text(encoding="utf-8"))
    rep = {"scrubbed": [], "dropped": [], "manual": [], "hidden": [], "persons_hidden": []}
    scrub_all(d, rep)
    if "--no-gate" not in sys.argv:
        gate(d, rep)
    dp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "tools" / "scrub_report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"個人情報を直した箇所 {len(rep['scrubbed'])} / 個人情報のみで削除 {len(rep['dropped'])} / 一次資料なしで非表示 {len(rep['hidden'])} / 人物ごと非表示 {len(rep['persons_hidden'])}")
    for m in rep["manual"]:
        print("要手直し:", m)
    print("人物ごと非表示:", ", ".join(rep["persons_hidden"]))
    print("残り:", len(d["persons"]), "人")


if __name__ == "__main__":
    main()
