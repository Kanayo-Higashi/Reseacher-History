#!/usr/bin/env python3
"""image_candidates.json で approve:true にした写真を images/ に保存し、data.json の images に登録する。
  python3 tools/fetch_images.py
ライセンス(CC0/PD/CC BY/CC BY-SA)と撮影年がない候補は取り込まない。CC BY-SA は出典表示の際にライセンス名を必ず出す。

ダウンロードできない場合(ネットワーク制限など)は、表示される URL をブラウザで開いて画像を保存し、
表示されたファイル名で images/ に置いてから、もう一度このスクリプトを実行する(保存済みのファイルはそのまま登録する)。
"""
import json, pathlib, re, sys, urllib.error, urllib.parse, urllib.request, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from commons_candidates import lic_ok, UA

ROOT = pathlib.Path(__file__).resolve().parent.parent
WIDTH = 1200  # 取り込む画像の横幅(px)。原寸は重いことがあるので縮小版を取る


def sized_url(c):
    """Commons のファイルページ名から、縮小版を返す Special:FilePath の URL を作る。"""
    m = re.search(r"/wiki/File:(.+)$", c.get("page") or "")
    if not m:
        return c["thumb"]
    name = urllib.parse.unquote(m.group(1))
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name) + f"?width={WIDTH}"


def download(url):
    """macOS の python.org 版 Python は証明書エラーになることがあるので、まず urllib、だめなら curl で取る。"""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        return urllib.request.urlopen(req, timeout=60).read()
    except urllib.error.URLError as e:
        if "CERTIFICATE_VERIFY_FAILED" not in str(e):
            raise
        r = subprocess.run(["curl", "-fsSL", "--max-time", "60", "-A", UA, url], capture_output=True)
        if r.returncode != 0:
            raise RuntimeError("curl 失敗: " + r.stderr.decode("utf-8", "replace").strip())
        return r.stdout


def main():
    cands = json.loads((ROOT / "data" / "image_candidates.json").read_text(encoding="utf-8"))
    dp = ROOT / "data" / "data.json"
    data = json.loads(dp.read_text(encoding="utf-8"))
    have = {im["id"] for im in data["images"]}
    imgdir = ROOT / "images"
    imgdir.mkdir(exist_ok=True)
    n, failed = 0, []
    for c in cands:
        if not c.get("approve") or c["id"] in have:
            continue
        if not lic_ok(c.get("license")) or not c.get("year"):
            print("スキップ(ライセンス/撮影年が不十分):", c["id"]); continue
        existing = sorted(imgdir.glob(c["id"] + ".*"))
        if existing:
            fn = existing[0].name
            print("保存済みのファイルを使用:", fn)
        else:
            ext = (re.search(r"\.(jpe?g|png|gif|webp)(\?|$)", c["thumb"], re.I) or [None, "jpg"])[1].lower()
            fn = f"{c['id']}.{ext}"
            url = sized_url(c)
            try:
                body = download(url)
                if len(body) < 1000:
                    raise ValueError(f"受信サイズが小さすぎます({len(body)} bytes)")
                (imgdir / fn).write_bytes(body)
                print("ダウンロード:", fn)
            except Exception as e:
                failed.append((c, fn, url, e)); continue
        data["images"].append({"id": c["id"], "venue": c["venue"], "from": c.get("from", c["year"]), "to": c.get("to", c["year"] + 1), "when": c.get("when", "then"),
                               "title": c["title"], "year": str(c["year"]), "role": c.get("role"), "holder": "Wikimedia Commons",
                               "license": c["license"], "rights": c["license"] + "(Wikimedia Commons)",
                               "page": c["page"], "local": fn, "creator": c.get("creator")})
        n += 1
    dp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build.py")], check=True)
    print(f"{n} 件を登録しました")
    if failed:
        print(f"\n{len(failed)} 件はダウンロードできませんでした。ブラウザで開いて保存し、images/ に次の名前で置いて再実行してください:")
        for c, fn, url, e in failed:
            print(f"  - {fn}  ←  {url}\n      (エラー: {e})")


if __name__ == "__main__":
    main()
