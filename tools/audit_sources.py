#!/usr/bin/env python3
"""出典の監査: 各項目(在籍・出来事・場面など)が、一次資料を1つでも持つか調べる。
一次資料 = 本人のCV・サイト、大学・研究機関・学会の公式ページ、公的データベース(KAKEN/researchmap 等)、本人の論文・著書・学位論文、公的記録・アーカイブ。
二次資料 = Wikipedia 等の百科事典、報道・雑誌・ブログ、書店・書誌の集約サイト、調査メモ(Google Doc のタブ)そのもの。
python3 tools/audit_sources.py [--json out.json]
"""
import json, re, sys, collections, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SECONDARY_DOMAINS = """wikipedia.org wikidata.org docs.google.com neurotree.org researchgate.net encyclopedia.com britannica.com viaf.org
time.com irishtimes.com vice.com boingboing.net discovermagazine.com nationalgeographic.com scientificamerican.com smithsonianmag.com quantamagazine.org
earth.com theinertia.com theconversation.com stanforddaily.com felixonline.co.uk greenleft.org.au australiangeographic.com.au medium.com substack.com
pharmaceuticalintelligence.com bayesianinvestor.com cambridgeblog.org diyhpl.us eurekalert.org opendemocracy.net newx.sg latitude.to moly.hu abebooks.com
boekwinkeltjes.nl mitpressbookstore.mit.edu aminer.org x-mol.com dntb.gov.ua zhenzhi.com ideas.repec.org shepherd.com timeshighereducation.com
edge.org webofstories.com natureasia.com webreprint.nikkei.co.jp languagelog.ldc.upenn.edu brain-inspired.castos.com bjks.buzzsprout.com
statisticalhorizons.com chicagoreference.com lawzero.org dev7.lt.org langev.com sociostudies.org stanfordmag.org usgo-archive.org alumni.harvard.edu alumni.stanford.edu
amrita.edu asau.ru lms.su.edu.pk jcp.uohyd.ac.in moodle2.units.it academia.edu""".split()


def dom(u):
    m = re.match(r"https?://([^/]+)", u or "")
    return m.group(1).lower() if m else ""


def is_secondary(u):
    d = dom(u)
    return any(d == s or d.endswith("." + s) for s in SECONDARY_DOMAINS)


def main():
    d = json.loads((ROOT / "data" / "data.json").read_text(encoding="utf-8"))
    S = d["sources"]
    prim = {k for k, v in S.items() if not is_secondary(v["u"])}
    rows = []  # (person, kind, key, hasPrimary, nsrc)

    def chk(pid, kind, key, src):
        src = src or []
        rows.append((pid, kind, key, any(s in prim for s in src), len(src)))

    for s in d["stays"]:
        chk(s["person"], "stay", f'{s["place"]} {s["from"]}', s.get("src"))
    for l in d["life"]:
        chk(l["person"], "life", l["year"], l.get("src"))
    for e in d["events"]:
        for p in e["people"]:
            chk(p, "event", e["id"], e.get("src"))
    for pid, g in d["game"].items():
        for y, st in g["stories"].items():
            chk(pid, "story", y, st.get("src"))
        for b in g["branches"]:
            chk(pid, "branch", b["year"], b.get("src"))
    for p in d["persons"]:
        chk(p["id"], "bio", "bio", p.get("bioSrc"))
    tot = collections.Counter(); bad = collections.Counter(); byp = collections.defaultdict(lambda: [0, 0])
    for pid, kind, key, ok, n in rows:
        tot[kind] += 1
        byp[pid][0] += 1
        if not ok:
            bad[kind] += 1; byp[pid][1] += 1
    print("一次資料の無い項目 / 全体:", {k: f"{bad[k]}/{tot[k]}" for k in tot})
    worst = sorted(byp.items(), key=lambda x: -x[1][1] / max(1, x[1][0]))
    print("人物ごと(一次資料なし/全体):")
    for pid, (n, b) in worst:
        print(f"  {pid:14s} {b:3d}/{n:3d}  {100*b//n}%")
    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
        pathlib.Path(out).write_text(json.dumps([r for r in rows if not r[3]], ensure_ascii=False, indent=0), encoding="utf-8")


if __name__ == "__main__":
    main()
