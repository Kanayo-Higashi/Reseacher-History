#!/usr/bin/env python3
"""Wikimedia Commons から、場所(venue)の座標付近・在籍年代の「再利用できる写真」の候補を集める。

ネットに繋がったPCで実行する(Claudeの作業環境からはCommonsに届かないため)。
  python3 tools/commons_candidates.py                # 座標のある全venue
  python3 tools/commons_candidates.py --venue uwa    # 1か所だけ
出力: data/image_candidates.json (すべて approve:false)。
人が(または私が)中身を見て approve を true にし、tools/fetch_images.py で取り込む。

自動で通すのは「ライセンスが CC0 / パブリックドメイン / CC BY / CC BY-SA」で、
かつ撮影年(DateTimeOriginal)が在籍年代に入るものだけ。撮影年が不明な写真は候補に入れない。
"""
import argparse, json, pathlib, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://commons.wikimedia.org/w/api.php"
UA = "researcher-life/0.1 (offline research project; https://example.invalid)"


def lic_ok(s):
    t = (s or "").strip().lower()
    if not t:
        return False
    if re.search(r"(^|[\s-])(nc|nd)([\s-]|$)", t):
        return False
    return t.startswith(("cc0", "public domain", "pd", "cc by"))


def strip_html(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def year_of(s):
    m = re.search(r"\b(1[89]\d\d|20\d\d)\b", s or "")
    return int(m.group(1)) if m else None


def call(api, **params):
    params["format"] = "json"
    url = api + "?" + urllib.parse.urlencode(params)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.URLError as e:  # macOS の python.org 版 Python は証明書エラーになることがあるので curl で取る
        if "CERTIFICATE_VERIFY_FAILED" not in str(e):
            raise
        r = subprocess.run(["curl", "-fsSL", "--max-time", "30", "-A", UA, url], capture_output=True)
        if r.returncode != 0:
            raise RuntimeError("curl 失敗: " + r.stderr.decode("utf-8", "replace").strip())
        return json.loads(r.stdout)


def windows(data, venue_id):
    ys = [(p["from"], p["to"]) for p in data["places"] if venue_id in p.get("venues", [])]
    if not ys:
        return None
    return min(a for a, _ in ys), max(min(b, 2030) for _, b in ys)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--venue")
    ap.add_argument("--api", default=API)
    ap.add_argument("--years", help="例 1955-1985 (指定がなければ在籍年代)")
    ap.add_argument("--now", type=int, default=0, help="当時の写真に加え、現在の写真(when:now)を各場所N件まで候補に入れる")
    ap.add_argument("--out", default=str(ROOT / "data" / "image_candidates.json"))
    a = ap.parse_args()
    data = json.loads((ROOT / "data" / "data.json").read_text(encoding="utf-8"))
    out, seen, nnow = [], set(), {}
    for v in data["venues"]:
        if a.venue and v["id"] != a.venue:
            continue
        if v.get("lat") is None:
            print(f"- {v['id']}: 座標なし(スキップ)")
            continue
        win = tuple(map(int, a.years.split("-"))) if a.years else windows(data, v["id"])
        if not win:
            print(f"- {v['id']}: 年代の窓なし(スキップ)")
            continue
        r = call(a.api, action="query", list="geosearch", gscoord=f"{v['lat']}|{v['lon']}",
                 gsradius=min(int(v.get("radius", 800)), 10000), gsnamespace=6, gslimit=100)
        titles = [x["title"] for x in r.get("query", {}).get("geosearch", [])]
        print(f"- {v['id']}: 近傍 {len(titles)} 件 / 年代 {win[0]}–{win[1]}")
        for i in range(0, len(titles), 20):
            info = call(a.api, action="query", titles="|".join(titles[i:i + 20]), prop="imageinfo",
                        iiprop="url|extmetadata|size", iiurlwidth=900)
            for pid, pg in info.get("query", {}).get("pages", {}).items():
                ii = (pg.get("imageinfo") or [None])[0]
                if not ii or pid in seen:
                    continue
                m = ii.get("extmetadata", {})
                g = lambda k: strip_html((m.get(k) or {}).get("value", ""))
                lic = g("LicenseShortName")
                yr = year_of(g("DateTimeOriginal"))
                if not lic_ok(lic) or yr is None:
                    continue
                if win[0] <= yr <= win[1]:
                    when = "then"
                elif a.now and yr >= 2005 and nnow.get(v["id"], 0) < a.now:
                    when = "now"; nnow[v["id"]] = nnow.get(v["id"], 0) + 1
                else:
                    continue
                seen.add(pid)
                out.append({"id": "c" + str(pid), "venue": v["id"], "title": pg["title"].replace("File:", ""),
                            "year": yr, "dateRaw": g("DateTimeOriginal"), "dateEvidence": "DateTimeOriginal",
                            "license": lic, "licenseUrl": g("LicenseUrl"), "creator": g("Artist") or None,
                            "credit": g("Credit") or None, "desc": g("ImageDescription")[:200],
                            "page": ii.get("descriptionurl"), "thumb": ii.get("thumburl"), "file": ii.get("url"),
                            "when": when, "role": None, "approve": False})
            time.sleep(0.5)
    pathlib.Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"候補 {len(out)} 件 → {a.out}")


if __name__ == "__main__":
    sys.exit(main())
