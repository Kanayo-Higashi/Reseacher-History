#!/usr/bin/env python3
"""第6弾: 英語 Doc『Personal history』と日本語 Doc『Japanese Personal History』のタブにあって、まだゲームになっていなかった10人を data.json に追加する。
  Mesoudi / Muthukrishna / Smaldino / Jeremy Kendal / Bowles / Nielsen / Csibra / Gergely / Acerbi / Bandura(英語 Doc。Csibra と Gergely は1つのタブ)、
  井原泰雄(日本語 Doc)。
  python3 tools/add_researchers.py && python3 tools/add_researchers_4.py && python3 tools/add_researchers_5.py && python3 tools/add_researchers_6.py && python3 tools/build.py
何度実行しても同じ結果になる(同じ id の既存データは消してから入れ直す)。第5弾(add_researchers_5.py)のあとに実行する。

方針(README と同じ):
- 資料(各タブ)に書かれている事実だけを使う。出典のない事実・創作した発言は入れない。
- タブの中で『未確認』『要約から』『推測』とされているものは c="推測" か "未確認" にして、note / warn に理由を書く。
- 出典は tools/doc_links.json の各タブのリンク(S(pid, n) の n はリンクの順番)。各タブの最後の要素は、タブそのものの URL(T(pid))。
  この弾で追加するリンクは LINKS6 に持ち、実行時に doc_links.json へ書き足す(すでにあれば何もしない)。
  Bowles / Nielsen / Csibra / Acerbi / Bandura のタブにはハイパーリンクがなく、『Sources』欄に URL が文字で書かれている。それを出典にした(タブそのものも含む)。
"""
import json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import add_researchers as R  # 第2・3弾の道具(LOC, stay, life, event)
import add_researchers_4 as R4  # 第4弾(街カードの重複を避けるため)
import add_researchers_5 as R5  # 第5弾(同上)

ROOT = R.ROOT
LINKS = R.LINKS
LOC = R.LOC
stay, life, event = R.stay, R.life, R.event
NOW = R.NOW

EN_DOC = "https://docs.google.com/document/d/1AQYI3Ol-8KYY58-KbZBzVEiPJmhElIK7BdPfzbMFpeM/edit?tab="
JP_DOC = "https://docs.google.com/document/d/1KK_q0Qb1j0NdviEX9LrCwqIsEC28dUnofaXHZf4aEaM/edit?tab="


def _tab(name, tab_id, jp=False):
    return [f"Google Doc『{'Japanese Personal History' if jp else 'Personal history'}』の『{name}』タブ(人物史の調査メモ)", (JP_DOC if jp else EN_DOC) + tab_id]


LINKS6 = {
    "Alex Mesoudi": [["Alex Mesoudi CV(本人サイト)", "https://www.alexmesoudi.com/uploads/alex_mesoudi_cv.pdf"],
                     ["Shepherd: The best books on cultural evolution", "https://shepherd.com/best-books/cultural-evolution"],
                     _tab("Alex Mesoudi", "t.bqwt57d08lw2")],
    "Michael Muthukrishna": [["Interview with Michael Muthukrishna — Times Higher Education", "https://www.timeshighereducation.com/people/interview-michael-muthukrishna"],
                             ["Alumni spotlight — UBC Psychology", "https://psych.ubc.ca/news/alumni-spotlight-dr-michael-muthukrishnas-book-launch-and-research-on-cultural-evolution/"],
                             _tab("Michael Muthukrishna", "t.n26ue8xjupgz")],
    "Paul Smaldino": [["Paul Smaldino CV(2025年11月版)", "https://smaldino.com/wp/wp-content/uploads/2025/11/CV-Smaldino-Nov2025.pdf"],
                      ["BJKS Podcast #75: Paul Smaldino", "https://bjks.buzzsprout.com/1390924/13689768-75-paul-smaldino-modeling-social-behavior-the-value-of-false-models-and-research-beyond-traditional-disciplines"],
                      ["neurotree: Paul E. Smaldino(利用者登録の情報)", "https://neurotree.org/neurotree/peopleinfo.php?pid=442708"],
                      _tab("Paul Smaldino", "t.ipxb4h4po8qx")],
    "Jeremy Kendal": [["Jeremy Kendal — Durham University(旧版プロフィール)", "https://www.dur.ac.uk/research/directory/staff/?mode=staff&id=5442"],
                      ["Jeremy Kendal — ResearchGate", "https://www.researchgate.net/profile/Jeremy-Kendal"],
                      _tab("Jeremy Kendal", "t.soqfqgssi5a4")],
    "Samuel Bowles": [["Berkeley, Conversations with History(2019。書き起こしなし)", "https://iis.berkeley.edu/node/808"],
                      ["Bowles(2024)RRPE の追悼記(Santa Fe 研究所サイト)", "https://sites.santafe.edu/~bowles/wp-content/uploads/2024-RRPE-Herb-.pdf"],
                      ["Princeton IRS 100: Bowles の書き起こし", "https://irs100.princeton.edu/sites/default/files/2024-10/032-TWGO-Bowles_transcript.pdf"],
                      _tab("Samuel Bowles", "t.w1o93icvabar")],
    "Mark Nielsen": [["UQ Experts: Mark Nielsen", "https://about.uq.edu.au/experts/1104"],
                     _tab("Mark Nielsen", "t.szm165s0ih79")],
    "Gergely Csibra": [["György Gergely の CV(CEU、2012年5月)", "https://people.ceu.edu/sites/default/files/profile/field_file_attachment/gergelycv2012mayincl-natural-pedagogy-incl-richard-epiggle_0.pdf"],
                       ["CEU: Professors Gergely Csibra and György Gergely win joint award(2011。取得不可と資料にある)", "https://www.ceu.edu/article/2011-10-10/professors-gergely-csibra-and-gyorgy-gergely-win-joint-award"],
                       _tab("Gergely Csibra / György Gergely", "t.z4bw01ah4x91")],
    "Alberto Acerbi": [["Alberto Acerbi CV", "https://acerbialberto.com/uploads/resume.pdf"],
                       ["Weaponised Pasts: Meet the team, Dr Alberto Acerbi", "https://weaponisedpasts.org/news/meet-the-team-dr-alberto-acerbi/"],
                       ["Acerbi の博士論文(CNR。取得不可と資料にある)", "http://gral.ip.rm.cnr.it/Thesis/phdthesis-alberto-acerbi.pdf"],
                       _tab("Alberto Acerbi", "t.ia2zkobo29al")],
    "Albert Bandura": [["Pajares: Albert Bandura の伝記(albertbandura.com)", "https://albertbandura.com/bandura-bio-pajares/t.html"],
                       ["Wikipedia: Albert Bandura", "https://en.wikipedia.org/wiki/Albert_Bandura"],
                       ["Stanford 口述史(未読と資料にある)", "https://purl.stanford.edu/rv872wp8271"],
                       _tab("Albert Bandura", "t.ys6obi8iiweg")],
    "井原泰雄": [["井原泰雄 — researchmap", "https://researchmap.jp/read0209180"],
                 ["Ihara & Feldman 2004 の書誌", "https://data.zhenzhi.com/details/1/876888047"],
                 _tab("井原泰雄", "t.eommypkr8ppo", jp=True)],
}


def _sync_links():
    """doc_links.json に第6弾の分を書き足す(同じ内容なら何もしない)。"""
    p = ROOT / "tools" / "doc_links.json"
    cur = json.loads(p.read_text(encoding="utf-8"))
    changed = False
    for k, v in LINKS6.items():
        if cur.get(k) != v:
            cur[k] = v
            changed = True
    if changed:
        p.write_text(json.dumps(cur, ensure_ascii=False, indent=1), encoding="utf-8")
    LINKS.update(LINKS6)


_sync_links()

TAB6 = {"mesoudi": "Alex Mesoudi", "muthukrishna": "Michael Muthukrishna", "smaldino": "Paul Smaldino", "jkendal": "Jeremy Kendal",
        "bowles": "Samuel Bowles", "nielsen": "Mark Nielsen", "csibra": "Gergely Csibra", "gergely": "Gergely Csibra",
        "acerbi": "Alberto Acerbi", "bandura": "Albert Bandura", "ihara": "井原泰雄"}
SOURCES = {}
for pid, tab in TAB6.items():
    for i, (t, u) in enumerate(LINKS[tab]):
        SOURCES[f"{pid}{i}"] = {"t": t, "u": u}


def S(pid, *idx):
    return [f"{pid}{i}" for i in idx]


def T(pid):
    """タブそのもの(doc_links の最後の要素)。"""
    return [f"{pid}{len(LINKS[TAB6[pid]]) - 1}"]


def ST(h, t, src, warn=None):
    d = {"h": h, "t": t, "src": src}
    if warn:
        d["warn"] = warn
    return d


LOC.update({
    "york": (53.946, -1.053), "brisbane": (-27.4975, 153.0137), "melbourne_latrobe": (-37.721, 145.048), "middletown": (41.556, -72.658),
    "baltimore": (39.33, -76.62), "merced": (37.366, -120.424), "siena": (43.3188, 11.3308), "rome": (41.90, 12.51), "stockholm": (59.365, 18.058),
    "bologna": (44.4949, 11.3426), "trento": (46.067, 11.121), "maiduguri": (11.8333, 13.15), "amherst": (42.3868, -72.53), "mundare": (53.5833, -112.3333),
    "iowacity": (41.6611, -91.536), "wichita": (37.6872, -97.3301), "srilanka": (7.87, 80.77), "rochester": (43.128, -77.629),
    "london_qmul": (51.523, -0.040), "uxbridge": (51.532, -0.472),
})

PERSONS, STAYS, LIFE, EVENTS, GAME = [], [], [], [], {}

# =====================================================================================
# Alex Mesoudi(生年は資料にない)
# =====================================================================================
P = "mesoudi"
M, CV = T(P), S(P, 0)
MS = S(P, 0, 1)
PERSONS.append({"id": P, "name": "Alex Mesoudi", "short": "Mesoudi", "color": "#1f618d", "group": "セント・アンドリューズ系",
                "bio": "文化進化の研究者(エクセター大学教授)。UCLの心理学(学士)、リヴァプールの進化心理学(修士)、セント・アンドリューズ大学で Whiten と Laland のもとで博士(2002〜2005)。ミズーリ大、UBC、ケンブリッジでポスドクをしたのち、Queen Mary(2008)、ダラム(2012)、エクセター(2015)。2011年に『Cultural Evolution』。Cultural Evolution Society の Past President。",
                "bioSrc": MS + M})
STAYS += [
    stay(P, "London (UCL)", "london", 1998.7, 2001.7, "UCLで心理学の学士(BSc Psychology、1998〜2001)。CVの要約では、指導教員は Henry Plotkin。", CV + M, "推測",
         "年(1998〜2001)は CV の要約。月は推測。指導教員が Plotkin というのも CV の要約(原文は未確認)。"),
    stay(P, "Liverpool", "liverpool", 2001.7, 2002.7, "リヴァプール大学で進化心理学の修士(MSc Evolutionary Psychology、2001〜2002)。CVの要約では、指導教員は Robin Dunbar。", CV + M, "推測",
         "年は CV の要約。月は推測。指導教員は CV の要約(原文は未確認)。"),
    stay(P, "St Andrews", "standrews", 2002.7, 2005.5, "セント・アンドリューズ大学の心理学部で博士(2002〜2005)。学位論文『The transmission and evolution of human culture』。リポジトリの指導教員欄は Whiten と Laland の2名。CVの要約では主指導が Whiten、副指導が Laland。", CV + M, "確認",
         "指導教員の主副は CV の要約(CV の原文は資料の筆者が直接読んでいない)。月は推測。"),
    stay(P, "Columbia MO", "columbia_mo", 2005.5, 2006.5, "ミズーリ大学の人類学部でポスドク(2005〜2006)。受入れ研究者は Michael O'Brien(CV の断片と alphaXiv が一致)。", CV + M, "確認", "月は推測。"),
    stay(P, "Vancouver", "vancouver", 2006.5, 2007.5, "UBC の Maurice Young Centre for Applied Ethics でポスドク(2006〜2007)。受入れは CV の要約では Peter Danielson。", CV + M, "確認", "月は推測。受入れ研究者は CV の要約。"),
    stay(P, "Cambridge UK", "cambridge_uk", 2007.5, 2008.5, "ケンブリッジ大学の社会・発達心理学部でポスドク(2007〜2008)。受入れは CV の要約では Michael Lamb と Robert Foley。", CV + M, "推測",
         "alphaXiv の経歴欄はケンブリッジの年が食い違い(『Unverified』の注記つき)、資料の筆者は採用していない。月は推測。受入れ研究者は CV の要約。"),
    stay(P, "London (QMUL)", "london_qmul", 2008.5, 2012.5, "クイーン・メアリー・ロンドン大学の講師(Lecturer、2008〜2012)。", CV + M, "確認", "月は推測。"),
    stay(P, "Univ. of Durham", "durham_uk", 2012.5, 2015.5, "ダラム大学の Reader(2012〜2015)。", CV + M, "確認", "月は推測。"),
    stay(P, "Exeter", "exeter", 2015.5, NOW, "エクセター大学の准教授(2015〜2019)、2019年から教授。研究室は、近年の論文の所属表記では Human Biological and Cultural Evolution Group。", CV + M, "確認", "月は推測。"),
]
LIFE += [
    life(P, 2011, "2011年", "著書『Cultural Evolution』(University of Chicago Press)を出す。出版時の QMUL のニュース記事にある本人のコメントは、ダーウィンの類推を追う研究を総合した、というもの。", M),
    life(P, 2016, "2016〜2020年", "Cultural Evolution Society の会計・執行委員(CV の要約)。", CV + M, "推測", "CV の要約(原文は未確認)。"),
    life(P, 2024, "2024〜2025年", "Cultural Evolution Society の会長(CV の要約。本人のサイトには Past President とある)。", CV + M, "推測", "任期は CV の要約(原文は未確認)。"),
]
EVENTS += [
    event("e1998mesoudi_plotkin", 1998, "1998年", "London (UCL)", "london", ["mesoudi", "plotkin"], "師事", "Mesoudi — UCLの学部で、Plotkin の指導",
          "CV の要約では、UCL の心理学の学士(1998〜2001)の指導教員は Henry Plotkin。本人が Plotkin に言及しているかは資料では確認できていない(進化認識論の影響は、資料の筆者の連想にすぎない)。",
          CV + M, "推測", "CV の要約(原文は未確認)。"),
    event("e2002mesoudi_whiten_laland", 2002, "2002年", "St Andrews", "standrews", ["mesoudi", "whiten", "laland"], "師事", "Mesoudi — Whiten と Laland のもとで博士課程",
          "セント・アンドリューズ大学の博士課程(2002〜2005)。リポジトリの指導教員欄に Whiten と Laland の2名が載る。CV の要約では主指導が Whiten、副指導が Laland。",
          CV + M, "確認", "主副の別は CV の要約(原文は未確認)。"),
    event("e2006mesoudi_bbs", 2006, "2006年", "St Andrews", "standrews", ["mesoudi", "whiten", "laland"], "論文", "Mesoudi, Whiten & Laland — 『Towards a unified science of cultural evolution』(BBS)",
          "文化進化の統一的な科学を提案した Behavioral and Brain Sciences の論文。本人はこの論文を、博士論文の第A部(文化進化の統一的な科学の構想)の流れの目標提案とも位置づけている、と資料にある。",
          M, "確認", "BBS の著者欄とタイトルで確認(資料)。地図の位置は博士課程を取ったセント・アンドリューズ。"),
    event("e2008mesoudi_whiten", 2008, "2008年", "St Andrews", "standrews", ["mesoudi", "whiten"], "論文", "Mesoudi & Whiten / Whiten & Mesoudi — 社会的学習の実験のレビュー",
          "Mesoudi & Whiten (2008) は成人の文化伝達実験のレビュー、Whiten & Mesoudi (2008) は動物の社会的拡散実験のレビュー。",
          M, "確認", "地図の位置は Whiten の所属(セント・アンドリューズ)。"),
    event("e2015mesoudi_acerbi", 2015, "2015年", "Exeter", "exeter", ["mesoudi", "acerbi"], "論文", "Acerbi & Mesoudi — 『If we are all cultural Darwinians what's the fuss about?』",
          "Biology & Philosophy の論文。文化進化の議論を整理した共著。",
          T("acerbi"), "確認", "出典は Acerbi のタブ。地図の位置は Mesoudi の所属。"),
    event("e2022mesoudi_acerbi", 2022, "2022年", "Exeter", "exeter", ["mesoudi", "acerbi"], "刊行", "『Individual-based models of cultural evolution』(2022)",
          "Acerbi と Mesoudi の共著の本(個体ベースモデルによる文化進化)。",
          T("acerbi"), "確認", "出典は Acerbi のタブ。地図の位置は Mesoudi の所属。"),
]
GAME[P] = {"born": 1980, "bornEst": True, "bornNote": "生年・出身・家族は資料にない。学士課程の開始(1998)の年齢からの概算", "start": 1998, "end": 2024,
           "jp": {"London (UCL)": "ロンドン(UCL)", "London (QMUL)": "ロンドン(クイーン・メアリー)", "Liverpool": "リヴァプール(英)", "St Andrews": "セント・アンドリューズ(英・スコットランド)",
                  "Columbia MO": "コロンビア(米・ミズーリ州)", "Vancouver": "バンクーバー(カナダ、UBC)", "Cambridge UK": "ケンブリッジ(英)", "Univ. of Durham": "ダラム(英)", "Exeter": "エクセター(英)"},
           "branches": [{"year": 2005, "q": "セント・アンドリューズで博士論文を書き上げた。次は?", "opts": [{"id": "stay", "t": "セント・アンドリューズに残る"}, {"id": "missouri", "t": "ミズーリ大学の人類学部でポスドクをする"}], "actual": "missouri",
                         "real": "2005〜2006年にミズーリ大学の人類学部でポスドク(受入れは Michael O'Brien)。", "src": CV + M, "c": "確認", "note": "『残る』は演出の選択肢。"}],
           "stories": {
               "1998": ST("UCLで心理学を学び始める", "UCL で心理学の学士課程(1998〜2001)に入る。心理学の学部時代から、進化が人間の心をどう形作ったかという大きな考えに惹かれた、と本人は書いている。CV の要約では、学部の指導教員は Henry Plotkin。",
                          MS + M, "生年・出身・家族は資料にありません(年齢の表示は概算)。Plotkin が指導教員という点は CV の要約で、関係の深さは資料にありません。"),
               "2001": ST("リヴァプールで進化心理学の修士", "リヴァプール大学で進化心理学の修士(2001〜2002)。CV の要約では、指導教員は Robin Dunbar。進化心理学の『石器時代の脳』という見方には満足できず、文化進化へ向かった、と本人は書いている。",
                          MS + M, "Dunbar が指導教員という点は CV の要約です。『文化進化へ向かった』時期は資料にありません。"),
               "2002": ST("セント・アンドリューズの博士課程へ", "セント・アンドリューズ大学の心理学部で博士課程(2002〜2005)に入る。学位論文の題は『The transmission and evolution of human culture』。指導教員は Andrew Whiten と Kevin Laland の2名。",
                          M, "主指導が Whiten、副指導が Laland というのは CV の要約(原文は未確認)です。"),
               "2005": ST("博士号、そしてミズーリへ", "博士論文は三部構成。第A部は文化進化の統一的な科学の構想、第B部は文化伝達のバイアスを検証する実験(社会的情報へのバイアスと階層的バイアスを支持する証拠が出た一方、地位・擬人化・ネオテニーのバイアスは支持されなかった)、第C部は人間の配偶行動の遺伝的基盤と、父性の民間信仰の共進化モデル。ミズーリ大学の人類学部でポスドクを始める(受入れは Michael O'Brien)。",
                          M, "論文の要旨は WebFetch による要約です。博士論文の謝辞(PDF 本文)は未読と資料にあります。"),
               "2006": ST("UBC の応用倫理センターへ、そして BBS 論文", "UBC の Maurice Young Centre for Applied Ethics でポスドクをする(CV の要約では受入れは Peter Danielson)。この年、Whiten・Laland と、Behavioral and Brain Sciences に『Towards a unified science of cultural evolution』を出す。Danielson との共著に『Ethics, evolution and culture』もあり、その引用文献には Boyd & Richerson (1985) や Cavalli-Sforza & Feldman (1981) などの文化進化理論の古典が並ぶ。",
                          M, "『Ethics, evolution and culture』の年は資料にありません。Danielson が受入れというのは CV の要約です。本人が影響を受けたと明言した人物は、資料では見つかっていません(引用文献からの推測にとどまります)。"),
               "2007": ST("ケンブリッジの社会・発達心理学部へ", "ケンブリッジ大学の社会・発達心理学部でポスドクをする(2007〜2008)。CV の要約では、受入れは Michael Lamb と Robert Foley。",
                          M, "alphaXiv の経歴欄はケンブリッジの年が食い違うため、資料の筆者は採用していません。受入れ研究者は CV の要約です。"),
               "2008": ST("Queen Mary の講師に", "クイーン・メアリー・ロンドン大学の講師になる(2008〜2012)。この年、Whiten と成人の文化伝達実験や動物の社会的拡散実験のレビューを出し、O'Brien と、Great Basin の尖頭器技術の文化伝達を実験とエージェントベースモデルで調べた論文も出す。",
                          M),
               "2011": ST("『Cultural Evolution』", "著書『Cultural Evolution』(University of Chicago Press)を出す。出版時の QMUL のニュース記事で本人は、ダーウィンの類推を追う研究を総合した本だと語っている。",
                          M, "本人が影響を受けたと明言した人物は、資料では見つかっていません。"),
               "2012": ST("ダラム大学の Reader に", "ダラム大学の Reader になる(2012〜2015)。", M),
               "2015": ST("エクセターへ、そして『文化的ダーウィン主義者』", "エクセター大学の准教授になる(のち2019年に教授)。この年、Alberto Acerbi と『If we are all cultural Darwinians what's the fuss about?』を Biology & Philosophy に出す。",
                          M + T("acerbi")),
               "2016": ST("Cultural Evolution Society の会計・執行委員", "Cultural Evolution Society の会計・執行委員を務める(2016〜2020)。のち2024〜2025年には会長。", M, "任期は CV の要約(原文は未確認)です。"),
               "2019": ST("教授に", "エクセター大学の教授になる。研究室は、近年の論文の著者所属では Human Biological and Cultural Evolution Group。エクセターのプロフィールには『evolutionary biology, experimental psychology, biological anthropology and the computational social sciences』と書かれている。",
                          M),
               "2022": ST("個体ベースモデルの本", "Alberto Acerbi らと、『Individual-based models of cultural evolution』(2022)を共著で出す。", M + T("acerbi")),
               "2024": ST("Cultural Evolution Society の会長に", "Cultural Evolution Society の会長を務める(CV の要約では2024〜2025年)。その前は、2016〜2020年に会計・執行委員。2022年には Acerbi と、個体ベースモデルによる文化進化の本を出している。",
                          M + T("acerbi"), "会長の任期と委員の年は CV の要約(原文は未確認)です。"),
           }}

# =====================================================================================
# Michael Muthukrishna(1987–)
# =====================================================================================
P = "muthukrishna"
M, TH, UB = T(P), S(P, 0), S(P, 1)
PERSONS.append({"id": P, "name": "Michael Muthukrishna", "short": "Muthukrishna", "color": "#117a65", "group": "文化進化(カナダ・米・英)",
                "bio": "LSE(ロンドン・スクール・オブ・エコノミクス)の経済心理学の教授。スリランカ生まれと本人が語る(要約)。クイーンズランド大学で工学と心理学、UBC で Joseph Henrich らのもと博士(2012〜2015、論文『The Cultural Brain Hypothesis…』)。ハーヴァードでポスドクののち2016年にLSE。2023年に『A Theory of Everyone』。",
                "bioSrc": TH + UB + M})
STAYS += [
    stay(P, "Sri Lanka", "srilanka", 1987.0, 2005.0, "スリランカ生まれ(1987)と、Times Higher Education のインタビューの要約にある。少年期はボツワナ、パプアニューギニア、オーストラリアで過ごした(順序と年は資料にない)。", TH, "未確認",
         "出生地と生年はインタビューの要約だけの確認(Wikipedia には出身・国籍の情報が欠けている旨の注記がある)。少年期の居住地の年・順序は資料にないので、地図は出生地に置いた。"),
    stay(P, "Brisbane", "brisbane", 2005.0, 2011.0, "クイーンズランド大学で工学(Software、Hons I)と心理学(Arts、Hons I)の二学位(2005〜2010)。", TH + UB, "確認", "年は CV 欄(Times Higher Education)。月は推測。UBC への入学は MA が2012年なので2011年から置いた(開始の年は資料にない)。"),
    stay(P, "Vancouver", "vancouver", 2011.0, 2015.75, "UBC 心理学部。修士(MA、2012年)、博士(PhD、2012〜2015年)。博士論文『The Cultural Brain Hypothesis and the Transmission and Evolution of Culture』(2015年9月授与)。", TH + UB, "確認",
         "MA と PhD の年は Times Higher Education の CV 欄。UBC に来た年は資料にない(仮置き)。正式な指導委員会の構成は大学の記録で未確認。"),
    stay(P, "Cambridge MA (Harvard)", "cambma", 2015.75, 2016.5, "ハーヴァード大学の人類進化生物学部でポスドク(2015)。", TH, "確認", "月は推測。"),
    stay(P, "London (LSE)", "london_lse", 2016.5, NOW, "LSE の社会心理学部の助教(2016)、心理・行動科学部の助教(2016〜2020。Harvard の Associate、Henrich 研も兼ねる)、2020年に准教授、その後教授。現在は経済心理学の教授で、NYU の教授も兼ねるとある。", TH + UB, "確認", "教授昇進の年は資料にない。"),
]
LIFE += [
    life(P, 2015, "2015年", "博士論文『The Cultural Brain Hypothesis and the Transmission and Evolution of Culture』で UBC の博士号(2015年9月授与)。2016年に CGS/ProQuest 優秀博士論文賞(社会科学)を受ける。", TH + UB),
    life(P, 2021, "2021年", "CIFAR Azrieli Global Scholar と APS Rising Star に選ばれる。", TH + UB),
    life(P, 2023, "2023年", "著書『A Theory of Everyone』(MIT Press)を出す。HBES Early Career Award を受ける。LSE Culturalytik と London School of Artificial Intelligence の創設者。", TH + UB),
]
EVENTS += [
    event("e2015muthukrishna_henrich", 2015, "2015年", "Vancouver", "vancouver", ["muthukrishna", "henrich"], "師事", "Muthukrishna — Henrich のもとで博士号(UBC)",
          "UBC 心理学部の記事で本人は、『Joe Henrich、Mark Schaller、Steve Heine が主要なメンターだった』と述べている。Many Minds の紹介文は、UBC で PhD を取り Joseph Henrich に指導された、とする。UBC を選ぶ決め手は、Mark Schaller の編著書を見つけ、Henrich と Heine に会ったことだった。",
          TH + UB, "推測", "Henrich が主指導だった点は番組側の紹介と本人の記事で、大学の公式記録では未確認(正式な指導委員会の構成も不明)。"),
    event("e2016muthukrishna_henrich", 2016, "2016年", "Cambridge MA (Harvard)", "cambma", ["muthukrishna", "henrich"], "論文", "Muthukrishna & Henrich — 『Innovation in the collective brain』",
          "Henrich との共著論文。Henrich は最も多い共著者。博士論文の『Cultural Brain Hypothesis』は、Muthukrishna、Doebeli、Chudek、Henrich の4名の論文でもある。",
          UB + M, "確認", "地図の位置は Muthukrishna のポスドク先(ハーヴァード、Henrich 研)。Doebeli・Chudek はこのゲームにはいない。"),
    event("e2016muthukrishna_morgan", 2016, "2016年", "Cambridge MA (Harvard)", "cambma", ["muthukrishna", "morgan", "henrich"], "論文", "Muthukrishna, Morgan & Henrich — 『The when and who of social learning and conformist transmission』",
          "いつ・誰から学ぶか、同調的伝達についての論文。Thomas Morgan は St Andrews の生物学で博士号を取った人(ASU の CV)。",
          M, "確認", "地図の位置は Henrich 研(ハーヴァード)。"),
]
GAME[P] = {"born": 1987, "bornEst": True, "bornNote": "生年は Times Higher Education のインタビューの要約だけの確認(『I was born in Sri Lanka in 1987』)", "start": 1987, "end": 2023,
           "jp": {"Sri Lanka": "スリランカ", "Brisbane": "ブリスベン(豪、クイーンズランド大学)", "Vancouver": "バンクーバー(カナダ、UBC)", "Cambridge MA": "ケンブリッジ(米・マサチューセッツ州)", "London (LSE)": "ロンドン(LSE)"},
           "branches": [{"year": 2011, "q": "クイーンズランド大学で工学と心理学の二学位を取った。文化の科学を学ぶには?", "opts": [{"id": "stay", "t": "オーストラリアにとどまる"}, {"id": "ubc", "t": "UBC に行き、Henrich と Heine に学ぶ"}], "actual": "ubc",
                         "real": "Mark Schaller の編著書を見つけて会いに行くが、Schaller は在外研究中で、同僚の Henrich と Heine に会うよう勧められた。二人に会って『UBC に行きたい』と決めたという。", "src": TH + UB, "c": "推測", "note": "年(2011)は MA が2012年であることからの仮置き。『とどまる』は演出の選択肢。"},
                        {"year": 2015, "q": "UBC で博士号を取った。次は?", "opts": [{"id": "stay", "t": "カナダにとどまる"}, {"id": "harvard", "t": "ハーヴァードの人類進化生物学部でポスドクをする"}], "actual": "harvard",
                         "real": "2015年、ハーヴァード大学の人類進化生物学部でポスドク。2016年に LSE の助教に。", "src": TH, "c": "確認", "note": "『とどまる』は演出の選択肢。"}],
           "stories": {
               "1987": ST("1987年、スリランカに生まれる", "スリランカで生まれたと、Times Higher Education のインタビュー(要約)にある。少年期はボツワナ、パプアニューギニア、オーストラリアで過ごしたという。兄の Daniel は物理学者だが、本人は影響として挙げていない。",
                          TH, "出生地・生年は要約だけの確認です。少年期の居住地の順序と年は資料にありません。"),
               "2005": ST("工学と心理学、そして二つの出来事", "クイーンズランド大学で工学(ソフトウェア)と心理学の二学位を学び始める(〜2010)。当時はスマートホームの研究をしていて、制御理論を文化の科学に応用できないかと考えた。本人は当初、文化に関する科学は存在しないと思っていたとも述べている。学部で進化心理学を履修し、Pinker、Tooby、Cosmides の研究をよく読んだ。この年ロンドンにいて、同時爆破の犯人が普通の英国市民だったことが印象に残った、とも述べている。",
                          TH + UB, "ロンドンでの経験はインタビューの要約です。留学や滞在の期間は資料になく、クイーンズランドでの在籍との関係も不明です。『制御理論が組み立てに残っている』という見方は推測で、裏づける資料は読まれていません。"),
               "2011": ST("UBC へ", "Mark Schaller の編著書が決め手で UBC を選ぶ。Schaller は在外研究中だったので、同僚の Joe Henrich と Steve Heine に会う。二人に会って、UBC に行きたいと決めた。ここで Boyd・Richerson・Henrich の二重継承理論や文化進化研究に出会う。",
                          TH + UB, "UBC に来た年は資料になく仮置きです。修士(MA)は2012年。"),
               "2012": ST("修士、そして博士課程へ", "UBC 心理学部で修士(MA)を取り、博士課程に進む(〜2015)。進化生物学の Michael Doebeli の授業も受けた。",
                          TH + UB, "Doebeli の授業は UBC の記事の要約です。"),
               "2015": ST("博士号、そしてハーヴァードへ", "博士論文『The Cultural Brain Hypothesis and the Transmission and Evolution of Culture』で博士号(2015年9月授与)。2016年に CGS/ProQuest 優秀博士論文賞(社会科学)を受けた。ハーヴァード大学の人類進化生物学部でポスドクを始める。",
                          TH + UB, "正式な指導委員会の構成は大学の記録で確認できていません(Henrich が主指導だった点も未確認)。博士論文の PDF 本文(謝辞)は未読です。"),
               "2016": ST("LSE へ、『集団の脳』", "LSE の社会心理学部の助教になる(のち心理・行動科学部の助教。Harvard の Henrich 研の Associate も兼ねる)。この年、Henrich と『Innovation in the collective brain』、Thomas Morgan・Henrich と『The when and who of social learning and conformist transmission』を出す。CPA 博士論文賞も受ける。",
                          UB + M),
               "2020": ST("准教授に", "LSE の准教授になる。Mark Schaller と、集団主義的な文化が急速な変化を起こしやすいかを計算モデルで扱う論文(Muthukrishna & Schaller 2020)も出した。",
                          TH + UB, "教授への昇進の年は資料にありません。"),
               "2021": ST("CIFAR と APS の賞", "CIFAR Azrieli Global Scholar と APS Rising Star に選ばれる。", TH + UB),
               "2023": ST("『A Theory of Everyone』", "著書『A Theory of Everyone』(MIT Press)を出す。HBES Early Career Award も受ける。本人は自著を、Harari『Sapiens』や Pinker の著作、Diamond『Guns, Germs, and Steel』と並べて位置づけている。LSE Culturalytik と London School of Artificial Intelligence の創設者。",
                          TH + UB, "本の本文(謝辞・思想的な系譜)は資料の筆者が未読です。"),
           }}

# =====================================================================================
# Paul Smaldino(生年は資料にない)
# =====================================================================================
P = "smaldino"
M, CV, BJ, NT = T(P), S(P, 0), S(P, 1), S(P, 2)
PERSONS.append({"id": P, "name": "Paul Smaldino", "short": "Smaldino", "color": "#a04000", "group": "文化進化(数理モデル)",
                "bio": "UC Merced の認知情報科学の教授、Santa Fe 研究所の External Professor。社会的ダイナミクスと文化進化の数理・エージェントベースモデル。Wesleyan 大学で物理(BA 2002)、New School で心理学(MA 2007)、UC Davis で博士(2011、指導教員は Jeff Schank)。Johns Hopkins と UC Davis(McElreath)でポスドク、2016年に UC Merced。著書『Modeling Social Behavior』(2023)。",
                "bioSrc": CV + BJ + M})
STAYS += [
    stay(P, "Middletown (Wesleyan)", "middletown", 1998.7, 2002.5, "Wesleyan 大学で物理の学士(BA、2002年)。", CV + BJ, "推測", "卒業(2002)の年は CV。入学年は資料にない(仮置き)。大学の所在地(コネチカット州ミドルタウン)は一般的な地理情報。"),
    stay(P, "米国(卒業後の仕事。場所は未確認)", "us", 2002.5, 2005.0, "卒業後は免疫学研究室の技術職を数か月で辞め、録音スタジオや映像関係の仕事などを経る。臨床心理学の博士課程には落ち、病院で精神科の看護助手として働いた(本人の語り)。", BJ, "未確認",
         "ポッドキャストの自動文字起こしを WebFetch で要約したもの。仕事の場所と年は資料にない。地図は米国の中心に仮置き。"),
    stay(P, "New York", "newyork", 2005.0, 2007.5, "New School for Social Research で心理学の修士(MA、2007年)。教授に『場違いな学校にいる』と言われ、NYU の認知神経科学の研究室に1年間所属したという。", CV + BJ, "推測",
         "MA(2007)の年は CV。入学年とNYUの研究室の時期は資料にない(仮置き)。指導教員は CV の断片では確認できなかった。"),
    stay(P, "Davis", "davis", 2007.5, 2011.5, "UC Davis で心理学(Psychobiology)の博士(PhD、2011年)。最新の CV では指導教員は Jeff Schank。", CV + NT, "確認",
         "neurotree には Karen Bales と Richard McElreath も2011年の指導者として載るが、利用者の登録情報で CV と食い違うため、CV を採った。入学年は資料にない(仮置き)。"),
    stay(P, "Baltimore", "baltimore", 2011.5, 2014.5, "Johns Hopkins の Center for Advanced Modeling in the Social, Behavioral, and Health Sciences でポスドク(2011〜2014)。", CV + M, "確認",
         "月は推測。受入れ教員(Joshua Epstein)は neurotree に載るが、本人の CV では確認できていない。"),
    stay(P, "Davis", "davis", 2014.5, 2016.0, "UC Davis の人類学部でポスドク(2014〜2015、CV では受入れ教員は Richard McElreath)。Santa Fe 研究所のプロフィールでは、人類学・政治学・計算機科学の各学部でもポスドクを務め、2016年に UC Merced に着任とある。", CV + M, "推測", "CV は2014〜2015年、Santa Fe 研究所のプロフィールは UC Merced の着任を2016年とする。間の期間は仮置き。"),
    stay(P, "Merced", "merced", 2016.0, NOW, "UC Merced の認知情報科学(Cognitive and Information Sciences)の教授。Santa Fe 研究所の External Professor、Stanford の CASBS の Research Affiliate も兼ねる。", CV + M, "確認", "昇進の年は資料にない。"),
]
LIFE += [
    life(P, 2012, "2012年", "Smaldino & Schank (2012)。移動パターンと協力の進化を扱った論文(Theoretical Population Biology)。Smaldino、Pickett、Sherman、Schank (2012) は社会的アイデンティティ・ダイナミクスのエージェントベースモデル(JASSS)。", S(P, 0) + M),
    life(P, 2023, "2023年", "著書『Modeling Social Behavior: Mathematical and Agent-Based Models of Social Dynamics and Cultural Evolution』(Princeton University Press)を出す。Bret Beheim との共著『Mathematical Foundations of Cultural Evolution』も刊行予定。", CV + M),
]
EVENTS += [
    event("e2013smaldino_mcelreath", 2013, "2013年", "Davis", "davis", ["smaldino", "mcelreath"], "論文", "Smaldino, Schank & McElreath — 『Increased costs of cooperation help cooperators in the long run』",
          "協力のコストが上がるほど、長期的には協力者に有利になる、という論文(American Naturalist)。Schank は博士の指導教員で、McElreath はのちのポスドクの受入れ教員。",
          CV + M, "確認", "McElreath は neurotree に2011年の博士の指導者としても載るが、本人の CV では指導教員は Schank。"),
    event("e2014smaldino_mcelreath", 2014, "2014年", "Davis", "davis", ["smaldino", "mcelreath"], "師事", "Smaldino — McElreath のもとでポスドク(UC Davis)",
          "2014〜2015年に UC Davis の人類学部でポスドク。CV の記載では受入れ教員は Richard McElreath。Santa Fe 研究所のプロフィールでは、人類学・政治学・計算機科学の各学部でもポスドクを務めたとある。",
          CV + M, "確認", "期間は CV(2014〜2015)と Santa Fe 研究所の記述(着任2016)で食い違い。"),
    event("e2016smaldino_mcelreath", 2016, "2016年", "Davis", "davis", ["smaldino", "mcelreath"], "論文", "Smaldino & McElreath — 『The Natural Selection of Bad Science』",
          "科学の研究の質を、自然淘汰の枠組みで論じた有名な論文。",
          CV + M, "確認", "地図の位置は Smaldino のポスドク先(UC Davis)。"),
]
GAME[P] = {"born": 1980, "bornEst": True, "bornNote": "生年は資料にない。学士(2002)を取る年齢からの概算", "start": 1998, "end": 2023,
           "jp": {"Middletown": "ミドルタウン(米・コネチカット州、Wesleyan大学)", "米国": "米国(卒業後の仕事。場所は未確認)", "New York": "ニューヨーク(New School)", "Davis": "デイヴィス(米・カリフォルニア州)",
                  "Baltimore": "ボルティモア(Johns Hopkins)", "Merced": "マーセド(米・カリフォルニア州)"},
           "branches": [{"year": 2011, "q": "UC Davis で博士号を取った。次は?", "opts": [{"id": "stay", "t": "Davis に残る"}, {"id": "jhu", "t": "Johns Hopkins の社会・行動科学モデリングセンターでポスドクをする"}], "actual": "jhu",
                         "real": "2011〜2014年、Johns Hopkins の Center for Advanced Modeling in the Social, Behavioral, and Health Sciences でポスドク。", "src": CV + M, "c": "確認", "note": "『Davis に残る』は演出の選択肢。"},
                        {"year": 2014, "q": "Johns Hopkins でのポスドクが終わる。次は?", "opts": [{"id": "stay", "t": "東海岸にとどまる"}, {"id": "davis", "t": "UC Davis の人類学部に戻り、McElreath のもとでポスドクをする"}], "actual": "davis",
                         "real": "2014〜2015年、UC Davis の人類学部でポスドク(受入れ教員は Richard McElreath)。2016年に UC Merced に着任。", "src": CV + M, "c": "確認", "note": "『とどまる』は演出の選択肢。"}],
           "stories": {
               "1998": ST("物理を学ぶ", "Wesleyan 大学で物理を学ぶ(学士は2002年)。高校時代に Zukav の『The Dancing Wu Li Masters』を読んで、海洋生物学から物理に進路を変えた、と本人は語っている。",
                          BJ, "生年・出身・家族は資料にありません(年齢の表示は概算)。入学年も仮置きです。ポッドキャストの自動文字起こしの要約で、人名の表記ゆれが多いと資料にあります。"),
               "2002": ST("卒業、そして遠回り", "Wesleyan 大学を物理の学士で卒業する。免疫学研究室の技術職を数か月で辞め、録音スタジオや映像関係の仕事などを経る。臨床心理学の博士課程には落ち、病院で精神科の看護助手として働いた。",
                          BJ, "仕事の場所と順序は資料にありません。"),
               "2005": ST("New School で心理学へ", "New School for Social Research で心理学を学ぶ(修士は2007年)。ニューロエコノミクスの助言を Marcel Kinsbourne から受けたと語る。教授に『場違いな学校にいる』と言われ、NYU の認知神経科学の研究室に1年間所属した。",
                          BJ, "Kinsbourne の名は自動文字起こしの表記ゆれからの同定で、資料の筆者の推測です。入学年は仮置きです。"),
               "2007": ST("UC Davis へ、モデルへの関心", "UC Davis の博士課程に入る(博士は2011年)。経済学のモデルは選好を仮定するだけでその起源の理論がない、と感じたことが、進化生態学・文化進化への関心につながった、と本人は語る。影響を受けた本として、Wimsatt の『False models as means to truer theories』(1987)、Boyd & Richerson の『Culture and the Evolutionary Process』(1985)、Turchin の『Historical Dynamics』、Glimcher の『Decisions, Uncertainty, and the Brain』を挙げている。",
                          BJ, "要約です。Richerson を『father figure』と呼んだとあるのも自動文字起こしの要約です。入学年は仮置きです。"),
               "2011": ST("博士号、そして Johns Hopkins へ", "UC Davis で博士号を取る。CV の指導教員は Jeff Schank。論文の題は、neurotree では『Space and Mobility in Agent-Based Models of Social Interactions』とされる。Johns Hopkins のポスドクになる。",
                          CV + NT + M, "論文の題は neurotree(利用者登録)だけの記載です。neurotree は Karen Bales と McElreath も指導者としていますが、CV と食い違うため CV を採りました。"),
               "2012": ST("移動と協力、アイデンティティのモデル", "Schank と、移動パターンと協力の進化を扱った論文を出す(Theoretical Population Biology)。UC Davis の社会心理学者 Cynthia Pickett、Jeffrey Sherman と、社会的アイデンティティ・ダイナミクスのエージェントベースモデルも出す(JASSS、最適弁別性理論を扱う章を含む)。",
                          M),
               "2013": ST("協力のコスト", "Schank、McElreath と、協力のコストが上がると長期的には協力者に有利になるという論文を American Naturalist に出す。",
                          M),
               "2014": ST("McElreath のもとへ", "UC Davis の人類学部に戻り、Richard McElreath のもとでポスドクをする(CV では2014〜2015年)。",
                          CV + M, "Santa Fe 研究所のプロフィールは、UC Merced への着任を2016年とします。"),
               "2016": ST("『悪い科学の自然淘汰』、そして UC Merced", "McElreath と『The Natural Selection of Bad Science』を出す。UC Merced に着任し、認知情報科学で研究室を持つ。研究紹介の書き方は『理論に基づく数理・計算モデルと実証研究のフィードバック』を中心に置いている。",
                          CV + M, "Merced 着任の年(2016)は Santa Fe 研究所のプロフィールの記載です。"),
               "2023": ST("『Modeling Social Behavior』", "著書『Modeling Social Behavior』(Princeton University Press)を出す。Bret Beheim との共著『Mathematical Foundations of Cultural Evolution』も刊行予定。現在は Merced の認知情報科学の教授で、Santa Fe 研究所の External Professor。",
                          CV + M),
           }}

# =====================================================================================
# Jeremy Kendal(生年は資料にない)
# =====================================================================================
P = "jkendal"
M, DU, RG = T(P), S(P, 0), S(P, 1)
PERSONS.append({"id": P, "name": "Jeremy Kendal", "short": "J. Kendal", "color": "#6c3483", "group": "動物行動・文化進化(英)",
                "bio": "ダラム大学の人類学教授(文化進化)。ノッティンガムで生物学(1997)、ヨークで生物計算(修士、1998)、ケンブリッジの動物学で Kevin Laland の指導のもと博士(2003、グッピーの社会学習)。Stanford(Feldman のもと)、St Andrews(Laland のもと、イトヨの社会学習)でポスドクをして、2007年にダラム。",
                "bioSrc": DU + RG + M})
STAYS += [
    stay(P, "Nottingham", "nottingham", 1994.75, 1997.5, "ノッティンガム大学で生物学の学士(BSc Biology、1997年)。", DU, "推測", "年(1997)は旧版の教員ページ。入学年は資料にない(仮置き)。指導教員の記載はない。"),
    stay(P, "York", "york", 1997.75, 2000.0, "ヨーク大学で生物計算の修士(MSc Biological Computation、1998年)。", DU, "推測", "修士の年(1998)は旧版の教員ページ。1998〜2000年の所在は資料にない(ケンブリッジの博士課程の開始まで置いた)。"),
    stay(P, "Cambridge UK", "cambridge_uk", 2000.0, 2003.3, "ケンブリッジ大学動物学科の Sub-Dept. of Animal Behaviour(Madingley)で博士(PhD、2003年)。指導教員は Kevin Laland(Durham のプロフィールでは『Lala』と表記)。論文題目『Social Learning: Mechanisms, Functions and Evolutionary Consequences』(旧版の教員ページ)。", DU + RG, "確認",
         "在籍は ResearchGate の学歴欄(2000年1月〜2003年4月)。博士論文の本文・謝辞は未確認。"),
    stay(P, "Stanford", "stanford", 2003.3, 2005.5, "Stanford 大学の Marcus Feldman のもとでポスドク。文化進化の数理モデルを人間について作り、とくに出生力の転換のパターンを、集団内・集団間で調べた。", DU, "未確認", "プロフィールに年の記載がない。仮置き(Kendal & Ihara の2005年のワーキングペーパー、2006年の共著が Stanford 時代の産物)。"),
    stay(P, "St Andrews", "standrews", 2005.5, 2007.5, "セント・アンドリューズ大学で Kevin Laland のもと、イトヨの社会学習の実験をする。", DU, "未確認", "プロフィールに年の記載がない。仮置き(Kendal, Rendell, Pike & Laland のイトヨ論文は2009年)。"),
    stay(P, "Univ. of Durham", "durham_uk", 2007.5, NOW, "2007年に RCUK Research Fellowship でダラム大学の人類学部に移り、講師職に移行。現在は教授で、学科の Deputy Head(要約)。", DU + RG, "確認", "月は推測。教授昇進の年は資料にない。"),
]
LIFE += [
    life(P, 2009, "2009年", "Kendal, Giraldeau & Laland『The evolution of social learning rules: Payoff-biased and frequency-dependent biased transmission』(J. Theoretical Biology)。非バイアス・ペイオフバイアス・頻度依存バイアスの学習規則を遺伝子・文化の共進化で比べた。", M),
]
EVENTS += [
    event("e2000jkendal_laland", 2000, "2000年", "Cambridge UK", "cambridge_uk", ["jkendal", "laland"], "師事", "J. Kendal — Laland のもとで博士課程(ケンブリッジ)",
          "ケンブリッジの動物学の Sub-Dept. of Animal Behaviour で、Kevin Laland(『Lala』)の指導を受けて博士課程(2000〜2003)。研究はグッピーの社会学習の実験と、社会学習が進化する条件を調べる数理モデル。Laland & Kendal (2003)『What the models say about animal social learning』もある。",
          DU + RG + M, "確認", "博士論文の本文・謝辞は未確認(題目は旧版の教員ページのみ)。"),
    event("e2005jkendal_ihara", 2005, "2005年", "Stanford", "stanford", ["jkendal", "ihara"], "共著", "Kendal & Ihara — 少子化を教育の選好と社会的伝達で扱うワーキングペーパー",
          "Morrison Institute のワーキングペーパー(2005)。少子化を、教育の選好と社会的伝達で扱った研究。のち Denton, Kendal, Ihara & Feldman (2023) として刊行。",
          M + T("ihara"), "確認", "Stanford 時代の同僚(Ihara)。"),
    event("e2006jkendal_feldman", 2006, "2006年", "Stanford", "stanford", ["jkendal", "feldman"], "論文", "Borenstein, Kendal & Feldman — 『Cultural niche construction in a metapopulation』",
          "Theoretical Population Biology の論文。Stanford の Feldman のもとでの数理モデルの産物の一つ。",
          M, "確認", "Borenstein はこのゲームにはいない。"),
    event("e2009jkendal_sticklebacks", 2009, "2009年", "St Andrews", "standrews", ["jkendal", "rendell", "laland"], "論文", "Kendal, Rendell, Pike & Laland — イトヨの『hill-climbing』社会学習戦略",
          "『Nine-spined sticklebacks deploy a hill-climbing social learning strategy』。イトヨの社会学習の実験。冒頭は、社会学習戦略(いつ・誰から学ぶか)を Boyd & Richerson (1985)、Rogers (1988)、Giraldeau ら (2002) の枠組みで始めている。",
          M, "確認", "Pike はこのゲームにはいない。枠組みの引用の仕方からの解釈は、資料の筆者の推測を含む。"),
    event("e2011jkendal_niche", 2011, "2011年", "Univ. of Durham", "durham_uk", ["jkendal", "laland", "feldman"], "論文", "Laland, Odling-Smee, Feldman & Kendal — 『Conceptual barriers to progress within evolutionary biology』",
          "Foundations of Science の論文。同じ年、Kendal は Odling-Smee、Tehrani と Phil Trans B の特集『Human niche construction in interdisciplinary focus』(2011)を編んだ。",
          M, "確認", "Odling-Smee・Tehrani はこのゲームにはいない。"),
    event("e2023jkendal_denton", 2023, "2023年", "Univ. of Durham", "durham_uk", ["jkendal", "ihara", "feldman"], "論文", "Denton, Kendal, Ihara & Feldman — 少子化の教育・社会的伝達のモデル",
          "2005年の Kendal & Ihara のワーキングペーパーの内容にあたる研究の刊行。Stanford 時代の縁が続いている。",
          M + T("ihara"), "推測", "『ワーキングペーパーが2023年の論文として刊行された』というのは資料の記述。論文の題は資料に書かれていない。"),
]
GAME[P] = {"born": 1975, "bornEst": True, "bornNote": "生年は資料にない。学士(1997)を取る年齢からの概算", "start": 1994, "end": 2023,
           "jp": {"Nottingham": "ノッティンガム(英)", "York": "ヨーク(英)", "Cambridge UK": "ケンブリッジ(英)", "Stanford": "スタンフォード(米・カリフォルニア州)", "St Andrews": "セント・アンドリューズ(英・スコットランド)", "Univ. of Durham": "ダラム(英)"},
           "branches": [{"year": 2003, "q": "ケンブリッジで博士号を取った。次は?", "opts": [{"id": "stay", "t": "英国にとどまる"}, {"id": "stanford", "t": "Stanford の Feldman のもとでポスドクをする"}], "actual": "stanford",
                         "real": "ポスドクとして Stanford の Marc Feldman のもとへ。人間の文化進化の数理モデルを作った。", "src": DU, "c": "推測", "note": "年は資料にない仮置き(博士号が2003年)。『とどまる』は演出の選択肢。"},
                        {"year": 2007, "q": "セント・アンドリューズでのポスドクが続いてきた。次は?", "opts": [{"id": "stay", "t": "セント・アンドリューズにとどまる"}, {"id": "durham", "t": "RCUK Research Fellowship でダラム大学の人類学部に移る"}], "actual": "durham",
                         "real": "2007年に RCUK Research Fellowship でダラム大学の人類学部に移り、講師職に移行した。", "src": DU + RG, "c": "確認", "note": "『とどまる』は演出の選択肢。"}],
           "stories": {
               "1994": ST("ノッティンガムで生物学", "ノッティンガム大学で生物学を学ぶ(学士は1997年)。", DU, "生年・出身・家族は資料にありません(年齢の表示は概算)。入学年は学士の年(1997)からの仮置きです。"),
               "1997": ST("ヨークで生物計算", "ヨーク大学で生物計算の修士課程に入る(修士は1998年)。", DU, "1998〜2000年の所在は資料にありません。"),
               "2000": ST("ケンブリッジの博士課程へ", "ケンブリッジ大学の動物学科で博士課程に入る(〜2003)。指導は Kevin Laland。グッピーの社会学習の実験と、社会学習が進化する条件を調べる数理モデルに取り組む。Laland の2004年の論文の謝辞には、Giraldeau、Heyes、Kendal、McElreath、Schlag、van Bergen などへの感謝が見え、同じ議論の輪にいたことがわかる。",
                          DU + RG + M, "同姓の Rachel Kendal(Durham 教授)との関係は資料で確認できていません。彼女もケンブリッジで2003年に動物学の博士号を取っており、同じ研究環境にいたことだけがわかります。"),
               "2003": ST("博士号、そして Stanford へ", "論文『Social Learning: Mechanisms, Functions and Evolutionary Consequences』で博士号を取る。ポスドクとして Stanford に行き、Marc Feldman のもとで、人間の出生力の転換のパターンを集団内・集団間で調べる文化進化の数理モデルを作る。",
                          DU + RG, "Stanford と St Andrews の各ポスドクの正確な年は、プロフィールに記載がなく仮置きです。博士論文の本文・謝辞は未確認です。"),
               "2005": ST("Ihara と少子化のモデル、そして St Andrews へ", "Stanford で同僚の井原泰雄(東大)と、少子化を教育の選好と社会的伝達で扱うワーキングペーパーを書く(Kendal & Ihara 2005。のち2023年に Denton, Kendal, Ihara, Feldman として刊行)。このころ St Andrews の Laland のもとへ移り、イトヨの社会学習の実験をする。",
                          M + T("ihara"), "St Andrews に移った年は資料にありません(仮置き)。"),
               "2006": ST("文化的ニッチ構築", "Feldman、Borenstein と『Cultural niche construction in a metapopulation』を Theoretical Population Biology に出す。", M),
               "2007": ST("ダラム大学へ", "RCUK Research Fellowship でダラム大学の人類学部に移り、のち講師職に移行する。OUP の著者紹介も、2007年にダラムへ移ったと書いている。",
                          DU + RG, "本人が影響を受けた人物を明言した資料は、見つかっていません。"),
               "2009": ST("イトヨと、学習規則の進化", "イトヨの社会学習の実験(Kendal, Rendell, Pike & Laland)と、Giraldeau、Laland との『社会学習規則の進化』の論文(J. Theoretical Biology)を出す。後者は、非バイアス・ペイオフバイアス・頻度依存バイアス(同調・反同調)の学習規則を、遺伝子・文化の共進化の分析で比べたもの。Laland、R. Kendal との Laland, Kendal & Kendal (2009) もある。",
                          M, "Giraldeau・Pike はこのゲームにはいません。"),
               "2011": ST("ニッチ構築の特集", "Odling-Smee、Tehrani と Phil Trans B の特集『Human niche construction in interdisciplinary focus』を編む。Laland、Odling-Smee、Feldman との論文もある。Tehrani、Rachel Kendal とは『Oxford Handbook of Cultural Evolution』(OUP)も編んだ(刊行年は資料にない)。",
                          M, "OUP のハンドブック紹介ページは取得できず、検索結果の断片だけの確認です。"),
               "2023": ST("教授として、Ihara・Feldman との論文", "Denton, Kendal, Ihara & Feldman(2023)で、Stanford 時代の少子化の研究を刊行する。現在はダラムの教授で、研究の関心は文化進化、病気の出現、認識論と存在論、学習と記憶など。",
                          M + T("ihara"), "『tacit knowledge in academia』『空間認識と空間記憶の文化進化』なども関心に挙がるとプロフィールにあります(要約)。"),
           }}

# =====================================================================================
# Samuel Bowles(1939–)
# =====================================================================================
P = "bowles"
B, BK, BW, PR = T(P), S(P, 0), S(P, 1), S(P, 2)
PERSONS.append({"id": P, "name": "Samuel Bowles", "short": "Bowles", "color": "#922b21", "group": "経済学・協力の進化",
                "bio": "1939年コネチカット州ニューヘイブン生まれの経済学者。父は駐インド大使などを務めた Chester Bowles。Yale(1960)、北ナイジェリアで教師(1960〜62)、Harvard で博士(1965)。UMass Amherst(1973〜)、Siena 大学(2002〜2010)、Santa Fe 研究所の Behavioral Sciences Program 所長。Herbert Gintis との共同研究、MacArthur の Norms and Preferences ネットワーク、『A Cooperative Species』(2011)。",
                "bioSrc": B})
STAYS += [
    stay(P, "New Haven", "newhaven", 1939.0, 1960.5, "1939年にニューヘイブンに生まれる。中等教育は Valley Regional High School(コネチカット)と Delhi Public School(ニューデリー)。Yale で1960年に学士(Economic and Political Institutions)。", B, "推測",
         "出生地と学歴の年は資料にある。高校とニューデリーの年、Yale 入学の年は資料にない。誕生日は Wikipedia が1月6日と6月1日で食い違う(年のみ確認)。地図はニューヘイブンに置いた。"),
    stay(P, "Maiduguri", "maiduguri", 1960.5, 1962.5, "北ナイジェリア政府の education officer(教師)としてマイドゥグリに赴任(1960〜62)。これが博士論文の主題につながった。", B, "確認", "月は推測。"),
    stay(P, "Cambridge MA (Harvard)", "cambma", 1962.5, 1973.0, "Harvard で博士号(1965年)。論文『The Efficient Allocation of Resources in Education: A Planning Model with Applications to Northern Nigeria』。1965〜71年は助教授、1971〜74年は准教授。", B, "推測",
         "入学の年は資料にない(ナイジェリアの後として置いた)。准教授の期間(1971〜74)と、UMass の採用(1973)が重なる。1972年に同学部は終身在職権を認めなかった。"),
    stay(P, "Amherst", "amherst", 1973.0, 2002.5, "UMass Amherst に、Gintis、Resnick、Wolff、Edwards とともに『radical package』として採用される(1973)。2002年から名誉教授。", B, "確認", "月は推測。"),
    stay(P, "Siena", "siena", 2002.5, 2010.5, "Siena 大学(2002〜2010)。", B, "確認", "月は推測。"),
    stay(P, "Santa Fe", "santafe", 2010.5, NOW, "Santa Fe 研究所の Behavioral Sciences Program 所長。CORE の共同創設者でもある。", B, "未確認", "所長になった年は資料にない(Siena の後として置いた)。"),
]
LIFE += [
    life(P, 1971, "1971年", "Chenery、Bowles、MacEwan、Sims らの共編『Studies in Development Planning』(1971)。Bowles の CV に、共編者として並ぶ。", B),
    life(P, 2011, "2011年", "『A Cooperative Species』(2011)を出す。謝辞の一部には、Camerer、Falk、Fehr、Feldman、Fischbacher、Gächter、Hammerstein、Henrich、Hill、Kaplan、McElreath、Pagano、Richerson、E. A. Smith、Wiessner らの名がある。", B, "推測", "抜粋が途中で切れており、何への謝辞かは確認されていない。"),
]
EVENTS += [
    event("e1997bowles_boyd_henrich", 1997, "1997年", "Amherst", "amherst", ["bowles", "boyd", "henrich"], "共同研究", "MacArthur の Norms and Preferences ネットワーク",
          "Price の書評は、Henrich、Boyd、Bowles、Camerer、Fehr、Gintis が編んだ二冊(『Foundations of Human Sociality』ほか)を、このネットワークの成果と位置づけている。Boyd の CV には、1997〜2008年に MacArthur の Preferences Project の共同ディレクターとある。",
          B, "推測", "年(1997)は Boyd の CV の記載からの仮置き。Bowles 自身の参加時期は資料にない。Richerson との共同研究は確認できていない(『A Cooperative Species』の謝辞に名前が出るだけ)。"),
]
GAME[P] = {"born": 1939, "start": 1939, "end": 2019,
           "jp": {"New Haven": "ニューヘイブン(米・コネチカット州)", "Maiduguri": "マイドゥグリ(ナイジェリア)", "Cambridge MA": "ケンブリッジ(米・マサチューセッツ州)", "Amherst": "アマースト(米・マサチューセッツ州)", "Siena": "シエナ(伊)", "Santa Fe": "サンタフェ(米・ニューメキシコ州)"},
           "branches": [{"year": 1960, "q": "Yale を卒業した。次は?", "opts": [{"id": "grad", "t": "大学院へ進む"}, {"id": "nigeria", "t": "北ナイジェリア政府の教師になる"}], "actual": "nigeria",
                         "real": "1960〜62年、北ナイジェリア政府の education officer(教師)としてマイドゥグリに赴任した。この経験が博士論文の主題につながった。", "src": B, "c": "確認", "note": "『大学院へ進む』は演出の選択肢。"},
                        {"year": 2002, "q": "UMass Amherst で名誉教授になった。次は?", "opts": [{"id": "stay", "t": "アメリカにとどまる"}, {"id": "siena", "t": "Siena 大学に移る"}], "actual": "siena",
                         "real": "2002〜2010年は Siena 大学。その後、Santa Fe 研究所の Behavioral Sciences Program の所長。", "src": B, "c": "確認", "note": "『とどまる』は演出の選択肢。"}],
           "stories": {
               "1939": ST("1939年、ニューヘイブンに生まれる", "ニューヘイブンに生まれる。父は駐インド大使などを務めた Chester Bowles。中等教育はコネチカットの Valley Regional High School と、ニューデリーの Delhi Public School。経済学を選んだ動機について本人は、インドとアメリカの格差への疑問が、何より大きな理由だと語っている。『I was puzzled by that and probably more than anything else that's why I ended up in economics.』",
                          B, "誕生日は Wikipedia が1月6日と6月1日で食い違います(年のみ確認)。高校とニューデリーの年は資料にありません。"),
               "1960": ST("Yale を卒業、そしてナイジェリアへ", "Yale で学士号(Economic and Political Institutions)を取る。1960〜62年、北ナイジェリア政府の education officer(教師)としてマイドゥグリに赴任する。この経験が、博士論文の主題につながった。",
                          B, "Yale でラッセル合唱団の創設メンバーだったこと、労働経済学者 Lloyd Reynolds に学んだという記述は、資料では要約経由で、本人の発言か照合できていません。"),
               "1962": ST("Harvard の博士課程へ", "Harvard の大学院で経済学を学ぶ(1965年に博士号)。博士論文の主題は、北ナイジェリアの教育計画だった。指導教員は、資料では確定できていない。",
                          B, "Math Genealogy は Arthur MacEwan と Hollis Chenery を、Academic Tree も両方を載せますが、いずれも利用者投稿型で、MacEwan は同世代の共編者のため誤登録の可能性があると資料の筆者は見ています。Chenery が最有力という推測も、未確認です。"),
               "1965": ST("博士号、Harvard の助教授に", "論文『The Efficient Allocation of Resources in Education: A Planning Model with Applications to Northern Nigeria』で博士号を取る。1965〜71年は Harvard の助教授。",
                          B),
               "1971": ST("『Studies in Development Planning』", "Chenery、MacEwan、Sims らと『Studies in Development Planning』(1971)を編む。Harvard の准教授になる(1971〜74)。",
                          B, "この共編は Chenery との関係の手がかりですが、博士論文の指導を意味するかは確認できていません。"),
               "1972": ST("終身在職権を認められず", "Harvard の学部が、Bowles と Gintis に終身在職権を認めなかった。Galbraith は、Bowles と Gintis を、Arrow、Leontief らとともに支持していたと書いている(書簡の引用)。",
                          B),
               "1968": ST("MLK からの質問", "Martin Luther King Jr. から貧しい人々の行進についての質問を受け、経済学教育の方向を変えようと決意した、と Santa Fe 研究所の Gintis の追悼記事にある。Gintis は、Bowles の最も重要な共同研究者。",
                          B, "この記述は Gintis の追悼記事(Santa Fe 研究所)にあるもので、Bowles 自身の発言とは限りません。"),
               "1973": ST("UMass Amherst へ", "Gintis、Resnick、Wolff、Edwards とともに『radical package』として UMass Amherst に採用される。2002年から名誉教授。",
                          B),
               "1997": ST("Norms and Preferences ネットワーク", "MacArthur の Norms and Preferences のネットワークに参加。Henrich、Boyd、Bowles、Camerer、Fehr、Gintis が編んだ『Foundations of Human Sociality』などの二冊は、その成果と位置づけられる。Boyd の CV には、1997〜2008年に Preferences Project の共同ディレクターとある。",
                          B, "年は Boyd の CV の記載からの仮置きです。Bowles が進化モデルに向かった時期と、Boyd・Richerson・Feldman との個別の関係は資料で確認できていません。"),
               "2002": ST("名誉教授、そして Siena へ", "UMass Amherst の名誉教授になり、Siena 大学に移る(〜2010)。",
                          B),
               "2010": ST("Santa Fe 研究所へ", "Santa Fe 研究所の Behavioral Sciences Program の所長になる。経済の教育改革 CORE の共同創設者でもある。",
                          B, "所長になった年は資料にありません(Siena の後として置きました)。"),
               "2011": ST("『A Cooperative Species』", "『A Cooperative Species』を出す。謝辞の一部には、Camerer、Falk、Fehr、Feldman、Fischbacher、Gächter、Hammerstein、Henrich、Hill、Kaplan、McElreath、Pagano、Richerson、E. A. Smith、Wiessner らの名がある。",
                          B, "謝辞の抜粋は途中で切れており、何への謝辞かは確認できていません。Richerson との共同研究は確認できていません。"),
               "2019": ST("Berkeley での対話", "Berkeley の Conversations with History(2019)に出る。本人は、Karl Marx の経済学から学ぶものが多かったという趣旨を語り(Princeton の書き起こしの要約)、Wikipedia の infobox は影響を受けた人物を Marx と Polanyi とする。",
                          B + BK, "Berkeley のページは動画の要旨だけで、書き起こしがなく、内容は読めていません。Marx への言及は要約経由の確認です。Wikipedia の infobox に対する本人の言葉の裏付けは取れていません。"),
           }}

# =====================================================================================
# Mark Nielsen(生年は資料にない)
# =====================================================================================
P = "nielsen"
N, UQ = T(P), S(P, 0)
PERSONS.append({"id": P, "name": "Mark Nielsen", "short": "Nielsen", "color": "#1a5276", "group": "発達・社会学習(豪)",
                "bio": "クイーンズランド大学(UQ)の発達心理学教授。乳幼児と子どもの模倣・社会的学習。Flinders 大学で理学士、La Trobe 大学で博士(2002、『乳児の模倣、ごっこ遊び、鏡像自己認知の縦断研究』)、2002年に UQ の博士研究員として着任。2010年にカラハリの子どもの過剰模倣の研究(Tomaselli と)。Whiten、Legare、Haun らと共著。",
                "bioSrc": UQ + N})
STAYS += [
    stay(P, "Melbourne (La Trobe)", "melbourne_latrobe", 2000.0, 2002.5, "La Trobe 大学で博士(2002年)。博士論文『A longitudinal investigation of imitation, pretend play and mirror self-recognition in human infants』。Flinders 大学の理学士と La Trobe の Postgraduate Diploma を経て。", N, "未確認",
         "博士課程の開始年は資料にない。2000年の共著論文(Nielsen & Dissanayake)があることから置いた。指導教員は資料に明記がなく、Cheryl Dissanayake との共著が多いことからの推測(未確認)。"),
    stay(P, "Brisbane", "brisbane", 2002.5, NOW, "2002年にクイーンズランド大学の博士研究員として着任。現在は School of Psychology の Professor。ヨハネスブルグ大学の Senior Research Associate も兼ねる。", UQ + N, "確認", "月は推測。"),
]
LIFE += [
    life(P, 2006, "2006年", "Developmental Psychology 誌に『Copying actions and copying outcomes』。", N),
    life(P, 2012, "2012年", "Journal of Comparative Psychology に『Imitation, pretend play, and childhood: Essential elements in the evolution of human culture?』。", N),
    life(P, 2016, "2016年", "Association for Psychological Science の Fellow に選ばれる(要約)。", UQ),
]
EVENTS += [
    event("e2016nielsen_whiten", 2016, "2016年", "Brisbane", "brisbane", ["nielsen", "whiten"], "共著", "Nielsen と Mushin、Tomaselli、Whiten の共著(2016)",
          "ARC Discovery Project(DP140101410)の支援を受けた研究で、Whiten は Templeton 財団の助成を受けている。2021年、2023年、2025年、2026年の論文にも Whiten の名が並ぶ。",
          N, "確認", "地図の位置は Nielsen の所属(UQ)。論文の題は資料に書かれていない。"),
    event("e2016nielsen_haun", 2016, "2016年", "Brisbane", "brisbane", ["nielsen", "haun"], "論文", "Nielsen & Haun — 『Why developmental psychology is incomplete without comparative and cross-cultural perspectives』",
          "発達心理学に、比較・異文化の視点を取り込む立場を示した論文。誰に影響されたかは書かれていない。",
          N, "確認", "地図の位置は Nielsen の所属(UQ)。"),
]
GAME[P] = {"born": 1974, "bornEst": True, "bornNote": "生年は資料にない。博士号(2002)を取る年齢からの概算", "start": 2000, "end": 2023,
           "jp": {"Melbourne": "メルボルン(豪、La Trobe 大学)", "Brisbane": "ブリスベン(豪、クイーンズランド大学)"},
           "branches": [{"year": 2002, "q": "La Trobe で博士号を取った。次は?", "opts": [{"id": "stay", "t": "メルボルンにとどまる"}, {"id": "uq", "t": "クイーンズランド大学の博士研究員になる"}], "actual": "uq",
                         "real": "2002年にクイーンズランド大学の博士研究員として着任した。以後、同大学で研究を続けている。", "src": UQ + N, "c": "確認", "note": "『とどまる』は演出の選択肢。"}],
           "stories": {
               "2000": ST("乳幼児の模倣を、縦断で追う", "La Trobe 大学で、乳幼児の模倣、ごっこ遊び、鏡像自己認知を縦断的に調べる。この年の論文は、Cheryl Dissanayake との共著。",
                          N, "出身・Flinders から La Trobe への経緯・博士課程の開始年は資料にありません(年齢の表示は概算)。指導教員は明記がなく、Dissanayake との共著の多さからの推測(未確認)です。Yoshihisa Kashima も加わった共著(2003)があります。"),
               "2002": ST("博士号、そしてクイーンズランドへ", "博士論文『A longitudinal investigation of imitation, pretend play and mirror self-recognition in human infants』で La Trobe の博士号を取る。クイーンズランド大学の博士研究員になる。研究テーマは、2002年から現在まで、一貫して模倣。",
                          UQ + N, "博士論文の本文(謝辞)は未読です。博士研究員時代の研究室は資料にありません。"),
               "2006": ST("行為をまねるか、結果をまねるか", "Developmental Psychology 誌に『Copying actions and copying outcomes』を出す。同じ年、UQ の同僚の Suddendorf や Slaughter と、鏡像自己認知の論文もある。",
                          N),
               "2010": ST("カラハリの子どもの過剰模倣", "Keyan Tomaselli と、カラハリのブッシュマンの子どもの過剰模倣を調べた論文を Psychological Science に出す。都市の子どもと遠隔地の子どもが似ていたことから、過剰模倣が普遍的な人間の特性かもしれないと初めて示した研究と要約されている。",
                          N, "『初めて示した』は要約の表現です。"),
               "2012": ST("模倣とごっこ遊びは、文化の進化の要素か", "Journal of Comparative Psychology に『Imitation, pretend play, and childhood: Essential elements in the evolution of human culture?』を出す。この論文が文化進化論にどう接続するかは、資料の筆者はまだ本文を読んでいない。",
                          N, "Boyd・Henrich・Mesoudi らとの直接の共同研究は、今回の検索では確認できていません。"),
               "2015": ST("模倣と革新", "Cristine Legare と、『Imitation and innovation: the dual engines of cultural learning』を Trends in Cognitive Sciences に出す。",
                          N, "Legare はこのゲームにはいません。"),
               "2016": ST("APS の Fellow、Haun と Whiten と", "Association for Psychological Science の Fellow に選ばれる。Daniel Haun と、発達心理学に比較・異文化の視点を取り込む論文を出す。Whiten、Tomaselli、Mushin とも共著。方法の面では、Meltzoff (1995) の行動再現パラダイムを踏襲した研究がある(方法の継承で、思想的影響の証拠にはならないと資料の筆者は書く)。",
                          UQ + N, "『誰に影響を受けたか』を明言した本人の言葉は、見つかっていません。"),
               "2020": ST("『まねるか、革新するか』", "ARC プロジェクト『To imitate or innovate: A new look at children's social learning strategies』(2020〜2025年)。",
                          N),
               "2023": ST("Corriveau、Fong と", "Kathleen Corriveau と Frankie Fong(UQ の共同指導者)との論文を出す。Whiten の名が並ぶ論文は2021年、2023年、2025年、2026年にもある。",
                          N, "論文の題は資料にありません。"),
           }}

# =====================================================================================
# György Gergely と Gergely Csibra(同じタブ。『Gergely Csibra』のタブに、二人分がまとめて書かれている)
# =====================================================================================
P = "csibra"
C = T(P)
PERSONS.append({"id": "csibra", "name": "Gergely Csibra", "short": "Csibra", "color": "#196f3d", "group": "発達・社会的認知(ハンガリー)",
                "bio": "ハンガリー出身の認知発達心理学者。ブダペストで博士(ELTE、1995ごろと資料にある)、ロンドンの MRC 認知発達ユニットと Birkbeck の Centre for Brain and Cognitive Development(1998ごろ〜2008)、2008年から CEU の Cognitive Development Center。György Gergely と natural pedagogy 理論を作り、2011年に Jean Nicod 賞。",
                "bioSrc": C})
STAYS += [
    stay("csibra", "Budapest", "budapest", 1958.0, 1998.8, "ブダペストで学び(Eötvös Loránd 大学、終了年1995)、博士号を取る。1991年には István Czigler と ERP の論文を書いた。1995年の Gergely との Cognition 論文など。", C, "推測",
         "生年は Wikidata(利用者編集型で裏付けにならない)だけの記載。ENS の講師紹介は『ブダペストで博士号』とする。大学入学までの経歴・博士論文の題目・指導教員は資料で確認できなかった。"),
    stay("csibra", "London (Birkbeck)", "london", 1998.8, 2008.0, "ロンドンの MRC 認知発達ユニットと Birkbeck の Centre for Brain and Cognitive Development で働く(1998年ごろ〜)。Mark Johnson は、乳児 EEG/ERP の研究室を作るためにブダペストから Csibra を採用したと自身の CV に書いている。", C, "推測",
         "Wikidata は Birkbeck 着任を1998年10月とする(利用者編集型)。着任の経緯は Johnson の CV の記述。"),
    stay("csibra", "Budapest (CEU)", "budapest", 2008.0, NOW, "2008年に CEU(Cognitive Science、Cognitive Development Center)へ移り、ブダペストに戻る。2011年に Gergely とともに Jean Nicod 賞。", C, "確認"),
]
LIFE += [
    life("csibra", 2003, "2003年", "『teleological stance』は Dennett の志向的スタンスを下敷きにした概念と、Csibra (2003) が述べている。", C),
    life("csibra", 2010, "2010年", "Mind & Language(2010)で、Sperber & Wilson の用語(informative intention と communicative intention)を使う。", C),
]
EVENTS += [
    event("e1995csibra_gergely", 1995, "1995年", "Budapest", "budapest", ["csibra", "gergely"], "共著", "Gergely, Nádasdy, Csibra & Bíró — 『Taking the intentional stance at 12 months of age』(Cognition)",
          "Gergely と Csibra は、この Cognition 論文(1995)以来の長期の共同研究者。のち natural pedagogy(2009年 TICS、2011年 Phil Trans B)をまとめる。",
          C, "確認", "Nádasdy・Bíró はこのゲームにはいない。"),
    event("e2009gergely_pedagogy", 2009, "2009年", "Budapest (CEU)", "budapest", ["csibra", "gergely"], "論文", "Csibra & Gergely — natural pedagogy(TICS 2009、Phil Trans B 2011)",
          "natural pedagogy 理論をまとめた論文。Gergely の2010年の Collège de France の講演資料では、模倣の枠組みとしてミーム論(Dawkins、Blackmore、Dennett)、文化進化論(Boyd & Richerson、Donald)、Meltzoff の『like-me』モデル、Sperber の問題を並べ、natural pedagogy をその対案として位置づけていることが読み取れる。",
          C, "確認", "講演資料の読み取りは資料の筆者の解釈。"),
    event("e2010csibra_sperber", 2010, "2010年", "Budapest (CEU)", "budapest", ["csibra", "sperber"], "論文", "Csibra — Sperber & Wilson の用語を使う(Mind & Language 2010)",
          "Csibra は Mind & Language 2010 で、Sperber & Wilson の関連性理論の用語(informative intention と communicative intention)を使っている。Sperber & Wilson (2025) も natural pedagogy 理論を論じている。",
          C, "確認", "Sperber との直接の共同研究ではない。"),
    event("e2011csibra_gergely_nicod", 2011, "2011年", "Budapest (CEU)", "budapest", ["csibra", "gergely"], "学会", "Csibra と Gergely が、Jean Nicod 賞を共同受賞",
          "natural pedagogy をめぐる共同研究で、2011年に Jean Nicod 賞を受ける(ENS の講師紹介と CEU の記事)。",
          C, "確認", "賞の授与地は資料にない。地図は二人の所属(ブダペスト)に置いた。CEU の記事は取得できなかったと資料にある。"),
    event("e2016heyes_born_pupils", 2016, "2016年", "Oxford", "oxford", ["csibra", "gergely", "heyes"], "論争", "Heyes — 『Born pupils? Natural pedagogy and cultural pedagogy』(2016)",
          "Cecilia Heyes が、natural pedagogy を批判する論文を書く。",
          C, "確認", "地図の位置は批判する側(Heyes)の所属(オックスフォード)。批判の中身は資料に書かれていない。"),
]
GAME["csibra"] = {"born": 1958, "bornEst": True, "bornNote": "生年は Wikidata(利用者編集型)だけの記載。裏付けにならないと資料にある", "start": 1958, "end": 2016,
                  "jp": {"Budapest": "ブダペスト(ハンガリー)", "London": "ロンドン(英)"},
                  "branches": [{"year": 1998, "q": "ブダペストで、乳児の志向性の研究を続けてきた。次は?", "opts": [{"id": "stay", "t": "ブダペストにとどまる"}, {"id": "london", "t": "ロンドンの MRC と Birkbeck へ行く"}], "actual": "london",
                                "real": "1998年ごろ、ロンドンの MRC 認知発達ユニットと Birkbeck の Centre for Brain and Cognitive Development で働き始めた。Mark Johnson が、乳児 EEG/ERP の研究室を作るために採用した。", "src": C, "c": "推測", "note": "年は Wikidata の記載(1998年10月)に基づく。『とどまる』は演出の選択肢。"},
                               {"year": 2008, "q": "ロンドンで10年働いた。次は?", "opts": [{"id": "stay", "t": "ロンドンにとどまる"}, {"id": "ceu", "t": "ブダペストの CEU に移る"}], "actual": "ceu",
                                "real": "2008年に CEU(Cognitive Science、Cognitive Development Center)へ移り、ブダペストに戻った。", "src": C, "c": "確認", "note": "『とどまる』は演出の選択肢。"}],
                  "stories": {
                      "1958": ST("1958年、ハンガリーに生まれる", "1958年1月4日生まれ(Wikidata)。ブダペストの Eötvös Loránd 大学で学ぶ(終了年は1995)。",
                                 C, "生年は Wikidata(利用者編集型)だけの記載です。少年期や大学入学までの経歴、博士論文の題目・大学・指導教員は資料で確認できませんでした。"),
                      "1991": ST("ERP の論文", "István Czigler と、ERP の論文を書く(Csibra & Czigler、Pszichológia、1991)。Czigler が初期の師だった可能性を資料の筆者は推測するが、確認はできていない。Csaba Pléh の記念論文集(A Life in Cognition)を共編しており、Pléh と近い関係にあったが、指導関係かは不明。",
                                 C, "指導関係は未確認です。"),
                      "1995": ST("12か月の乳児の志向的スタンス", "György Gergely らと、『Taking the intentional stance at 12 months of age』を Cognition に出す。以来、長期にわたる共同研究者になる。",
                                 C),
                      "1998": ST("ロンドンへ", "ロンドンの MRC の認知発達ユニットと Birkbeck の Centre for Brain and Cognitive Development で働く。上司で共著者は Mark Johnson。Farroni らと『Eye contact detection』などの論文もある。",
                                 C, "Wikidata は Birkbeck 着任を1998年10月とします(利用者編集型)。ブダペストから移った経緯は資料にありません。"),
                      "2003": ST("目的論的スタンス", "『teleological stance』の論文(Csibra 2003)で、Dennett の志向的スタンスを下敷きにした概念だと述べる。Sperber & Wilson の関連性理論と並んで、論文中の言及から確認できる影響元。『師事した』とまでは言えない。",
                                 C),
                      "2008": ST("CEU へ、ブダペストに戻る", "2008年に CEU(Cognitive Science、Cognitive Development Center)へ移り、ブダペストに戻る。",
                                 C),
                      "2009": ST("Natural pedagogy", "Gergely と、natural pedagogy をまとめる(TICS 2009、のち Phil Trans B 2011)。",
                                 C, "理論の中身はタブに詳しく書かれていません。"),
                      "2010": ST("Sperber & Wilson の用語", "Mind & Language(2010)で、Sperber & Wilson の用語(informative intention と communicative intention)を使う。Sperber & Wilson (2025) も natural pedagogy 理論を論じている。Johannes Mahr と、エピソード記憶の伝達機能についても共著がある。",
                                 C, "Sperber との直接の共同研究は確認されていません。"),
                      "2011": ST("Jean Nicod 賞", "Gergely とともに Jean Nicod 賞を受ける。natural pedagogy の理論を、Phil Trans B にまとめた。",
                                 C),
                      "2016": ST("Heyes の『Born pupils?』", "Cecilia Heyes が、natural pedagogy を批判する論文『Born pupils?』を書く。文化進化の枠組みとの関わりは、natural pedagogy の理論的位置づけを通じたもの。",
                                 C, "批判の中身は資料に書かれていません。"),
                  }}

P = "gergely"
G = T(P)
PERSONS.append({"id": "gergely", "name": "György Gergely", "short": "Gergely", "color": "#7e5109", "group": "発達・社会的認知(ハンガリー)",
                "bio": "1953年ブダペスト生まれ(ハンガリーと米国の国籍)。LSE(社会心理学、1975〜78)、UCL(M.Phil.、1978〜80)、Columbia の実験心理言語学プログラム(1980〜85、博士1986)。ハンガリー科学アカデミー心理学研究所の発達研究部門長(1997〜2008)、2008年から CEU の教授。Csibra と natural pedagogy 理論を作り、2011年に Jean Nicod 賞。",
                "bioSrc": G})
STAYS += [
    stay("gergely", "Budapest", "budapest", 1953.87, 1975.7, "1953年11月14日にブダペストに生まれる(ハンガリーと米国の国籍)。", G, "推測", "CV の要約(WebFetch)。少年期の居住は資料にない。"),
    stay("gergely", "London (LSE)", "london_lse", 1975.7, 1978.7, "LSE で社会心理学の学士(B.Sc.、1975〜78)。", G, "確認", "月は推測。"),
    stay("gergely", "London (UCL)", "london", 1978.7, 1980.7, "UCL で M.Phil.(1978〜80)。", G, "確認", "月は推測。"),
    stay("gergely", "New York", "newyork", 1980.7, 1985.7, "Columbia 大学の Experimental Psycholinguistics Program(1980〜85)。博士論文(1986)は『Discourse integrational processes in speech comprehension. A study in comparative psycholinguistics.』。", G, "確認", "月は推測。指導教員は CV の要約に記載がない。"),
    stay("gergely", "Stanford", "stanford", 1985.7, 1986.5, "Stanford で Sloan 博士研究員(1985〜86)。", G, "確認", "月は推測。Columbia の博士号は1986年。"),
    stay("gergely", "Budapest", "budapest", 1986.5, 2008.0, "ハンガリー科学アカデミー言語学研究所の研究員(1986〜89)。1997年に HIETE 大学の臨床児童心理学の資格を得る。1997〜2008年に同アカデミー心理学研究所の発達研究部門長。", G, "確認",
         "HIETE の資格の年は CEU のプロフィールが1977年とし、食い違う(誤記の可能性)。"),
    stay("gergely", "Berkeley", "berkeley", 1987.0, 1989.0, "Berkeley の Summers Visiting(1987〜89)。John S. Watson との共著がある。", G, "確認", "毎夏の滞在と資料にある。1991〜96年にも続く。", secondary=True),
    stay("gergely", "Rochester", "rochester", 1989.7, 1990.5, "Rochester の客員(1989〜90)。", G, "確認", "月は推測。", visit=True),
    stay("gergely", "Berkeley", "berkeley", 1991.0, 1996.0, "Berkeley の Summers Visiting(1991〜96)。", G, "確認", "毎夏の滞在と資料にある。", secondary=True),
    stay("gergely", "Stanford", "stanford", 2007.0, 2008.0, "Stanford の CASBS(Center for Advanced Study in the Behavioral Sciences)に滞在(2007〜08)。", G, "確認", "月は推測。", visit=True),
    stay("gergely", "Budapest (CEU)", "budapest", 2008.0, NOW, "2008年から CEU の教授。", G, "確認"),
]
LIFE += [
    life("gergely", 1999, "1999年", "Rochat 編『Early social cognition』(1999)に、『Early social-emotional development: Contingency perception and the social biofeedback model』を載せる。John S. Watson(Berkeley)との共著の流れ。Peter Fonagy とは『Affect Regulation, Mentalization, and the Development of the Self』を書いている。", G),
]
GAME["gergely"] = {"born": 1953, "start": 1953, "end": 2016,
                   "jp": {"Budapest": "ブダペスト(ハンガリー)", "London (LSE)": "ロンドン(LSE)", "London (UCL)": "ロンドン(UCL)", "New York": "ニューヨーク(Columbia 大学)", "Stanford": "スタンフォード(米・カリフォルニア州)", "Berkeley": "バークレー(米・カリフォルニア州)", "Rochester": "ロチェスター(米・ニューヨーク州)"},
                   "branches": [{"year": 1986, "q": "Columbia で博士号を取り、Stanford でのポスドクを終えた。次は?", "opts": [{"id": "us", "t": "アメリカにとどまる"}, {"id": "budapest", "t": "ブダペストに戻り、ハンガリー科学アカデミーで研究する"}], "actual": "budapest",
                                "real": "1986〜89年、ハンガリー科学アカデミー言語学研究所の研究員。毎夏 Berkeley を訪ね(1987〜89、1991〜96)、1989〜90年は Rochester の客員。", "src": G, "c": "確認", "note": "『アメリカにとどまる』は演出の選択肢。"}],
                   "stories": {
                       "1953": ST("1953年、ブダペストに生まれる", "11月14日、ブダペストに生まれる。ハンガリーと米国の国籍をもつ。",
                                  G, "少年期以降の経緯、LSE や UCL を選んだ理由は資料にありません。資料は CV の要約(前半のみ)です。"),
                      "1975": ST("LSE で社会心理学", "LSE で社会心理学の学士課程(B.Sc.、1975〜78)。", G),
                      "1978": ST("UCL の M.Phil.", "UCL で M.Phil.(1978〜80)を取る。", G),
                      "1980": ST("Columbia の心理言語学", "Columbia 大学の Experimental Psycholinguistics Program に入る(1980〜85)。博士論文の題目は、談話の統合過程の研究。", G, "Columbia の指導教員は CV の要約に記載がなく、確認できていません。"),
                      "1985": ST("Stanford の Sloan ポスドク", "Stanford で Sloan 博士研究員になる(1985〜86)。", G),
                      "1986": ST("博士号、そしてブダペストへ", "Columbia の博士号(1986)を取り、ハンガリー科学アカデミー言語学研究所の研究員になる(〜1989)。1987〜89年と1991〜96年には、毎夏 Berkeley の Summers Visiting。John S. Watson との共著(contingency の理論)がある。",
                                 G, "Watson の影響は共著の多さと Berkeley への毎夏の滞在からの資料の筆者の推測で、本人は明言していません。"),
                      "1989": ST("Rochester へ", "Rochester の客員(1989〜90)。", G),
                      "1995": ST("12か月の乳児の志向的スタンス", "Csibra らと、『Taking the intentional stance at 12 months of age』を Cognition に出す(1995)。Csibra は、以来の長期の共同研究者。", G + C, "資料の筆者は、Gergely と Csibra の影響関係には共通点があるとしています。"),
                      "1999": ST("Watson と Fonagy", "Rochat 編『Early social cognition』(1999)に、『Early social-emotional development: Contingency perception and the social biofeedback model』を載せる。Peter Fonagy とは『Affect Regulation, Mentalization, and the Development of the Self』を書いている。", G, "Fonagy との関係は臨床・精神分析寄りの接点です。"),
                      "1997": ST("発達研究部門長", "ハンガリー科学アカデミー心理学研究所の発達研究部門長になる(〜2008)。HIETE 大学の臨床児童心理学の資格も得る。1995年には Csibra らと、12か月の乳児の志向的スタンスの論文を Cognition に出していた。",
                                 G + C, "HIETE の資格の年は、CEU のプロフィールが1977年とし、食い違います(誤記の可能性)。"),
                      "2007": ST("CASBS", "Stanford の CASBS に滞在する(2007〜08)。", G),
                      "2008": ST("CEU の教授に", "CEU の教授になる。", G),
                      "2009": ST("Natural pedagogy", "Csibra と、natural pedagogy をまとめる(TICS 2009、のち Phil Trans B 2011)。2010年の Collège de France の講演資料では、模倣の枠組みとして、ミーム論(Dawkins、Blackmore、Dennett)、文化進化論(Boyd & Richerson、Donald)、Meltzoff の『like-me』モデル、Sperber の問題を並べ、natural pedagogy を対案として位置づけている。",
                                 G + C, "講演資料の読み取りは資料の筆者の解釈です。Fonagy との関係は臨床・精神分析寄りの接点です。"),
                      "2011": ST("Jean Nicod 賞", "Csibra とともに Jean Nicod 賞を受ける。", G + C),
                      "2016": ST("Heyes の『Born pupils?』", "Cecilia Heyes が、natural pedagogy を批判する論文を書く。", G + C, "批判の中身は資料に書かれていません。"),
                  }}

# =====================================================================================
# Alberto Acerbi(生年は資料にない)
# =====================================================================================
P = "acerbi"
A, AC, WP = T(P), S(P, 0), S(P, 1)
PERSONS.append({"id": P, "name": "Alberto Acerbi", "short": "Acerbi", "color": "#117864", "group": "文化進化(イタリア・欧)",
                "bio": "トレント大学の文化進化の研究者(社会学・社会調査学部の准教授、2025〜)。シエナ大学で哲学(MA 2002)と人類学(PhD 2007)。ローマの ISTC-CNR(人工生命・ロボティクス)、ライプツィヒ MPI、ストックホルム大学の文化進化研究センター、ブリストル、エイントホーフェン、Brunel を経て2023年にトレント。『Cultural Evolution in the Digital Age』(OUP、2020)。研究は文化的魅力理論(Paris School)に触発されたと自身のサイトに書く。",
                "bioSrc": AC + A})
STAYS += [
    stay(P, "Siena", "siena", 2002.0, 2004.0, "シエナ大学で哲学の修士(MA、cum laude、2002年)。のち同大学の人類学の博士課程(民族人類学研究法 MREA)。", A, "推測", "入学年は資料にない。修士の年(2002)から置いた。"),
    stay(P, "Rome", "rome", 2004.0, 2007.5, "ローマの ISTC-CNR(人工生命・ロボティクス研究室)の研究助手(2004〜2007)。2007年にシエナ大学で人類学の博士号(PhD)。博士論文『La natura della cultura. Modelli simulativi dell'apprendimento sociale』(2007)。", AC + A, "確認",
         "博士論文の PDF は取得できず、謝辞は未読。指導教員は確認できていない(Domenico Parisi との共著があり、事実上の師だった可能性を資料の筆者は推測)。"),
    stay(P, "Leipzig", "leipzig", 2007.5, 2008.5, "ライプツィヒの MPI 進化人類学研究所でポスドク(2007〜2008)。", AC + A, "確認", "月は推測。受入れ研究者は資料にない。"),
    stay(P, "Stockholm", "stockholm", 2008.5, 2013.0, "ストックホルム大学の文化進化研究センターでポスドク(2008〜2012)。ボローニャ大学でも並行してポスドク。", AC + A, "確認", "月は推測。センターは Magnus Enquist が2007年に設立。"),
    stay(P, "Bologna", "bologna", 2008.5, 2013.0, "ボローニャ大学でポスドク(2008〜2012)。ストックホルムと並行。", AC + A, "確認", "拠点の移動ではなく兼務として表示。", secondary=True),
    stay(P, "Bristol", "bristol", 2013.0, 2015.0, "Bristol 大学の考古学・人類学部の Newton Research Fellow(2013〜2014、題目『Cultural Evolution Online』)。", AC + A, "確認", "受入れ研究者は資料にない。"),
    stay(P, "Eindhoven", "eindhoven", 2015.0, 2019.0, "エイントホーフェン工科大学(2015〜2019)。", AC + A, "確認"),
    stay(P, "London (Brunel)", "uxbridge", 2019.0, 2023.0, "Brunel 大学ロンドンの講師(2019〜2023)。", AC + A, "確認"),
    stay(P, "Trento", "trento", 2023.0, NOW, "トレント大学の社会学・社会調査学部で助教、2025年から准教授。", AC + A, "確認"),
]
LIFE += [
    life(P, 2012, "2012年", "Ghirlanda、Enquist らと『The logic of fashion cycles』(2012)。ほかにも複数の共著がある。", A),
    life(P, 2020, "2020年", "著書『Cultural Evolution in the Digital Age』(OUP、2020)。", AC + A),
    life(P, 2025, "2025年", "イタリア語の著書『Tecnopanico』(Il Mulino、2025)。英訳『Technopanic』は2026年5月に刊行。", AC + A),
]
EVENTS += [
    event("e2016acerbi_tennie", 2016, "2016年", "Eindhoven", "eindhoven", ["acerbi", "tennie"], "論文", "Acerbi, Tennie ほか(2016、J Comp Psychol)",
          "Claudio Tennie と、Journal of Comparative Psychology の論文を共著で出す。",
          A, "確認", "論文の題は資料に書かれていない。"),
]
GAME[P] = {"born": 1977, "bornEst": True, "bornNote": "生年・出身は資料にない。修士(2002)を取る年齢からの概算", "start": 2002, "end": 2025,
           "jp": {"Siena": "シエナ(伊)", "Rome": "ローマ(伊、ISTC-CNR)", "Leipzig": "ライプツィヒ(独)", "Stockholm": "ストックホルム(瑞)", "Bologna": "ボローニャ(伊)", "Bristol": "ブリストル(英)",
                  "Eindhoven": "エイントホーフェン(蘭)", "London (Brunel)": "ロンドン(Brunel 大学)", "Trento": "トレント(伊)"},
           "branches": [{"year": 2007, "q": "ローマの ISTC-CNR で研究助手をしながら、人類学の博士論文を書き上げた。次は?", "opts": [{"id": "stay", "t": "イタリアにとどまる"}, {"id": "leipzig", "t": "ライプツィヒの MPI 進化人類学研究所でポスドクをする"}], "actual": "leipzig",
                         "real": "2007〜2008年にライプツィヒの MPI 進化人類学研究所でポスドク。その後、ストックホルム大学の文化進化研究センターへ。", "src": AC + A, "c": "確認", "note": "『とどまる』は演出の選択肢。"},
                        {"year": 2019, "q": "エイントホーフェンで4年間働いてきた。次は?", "opts": [{"id": "stay", "t": "オランダにとどまる"}, {"id": "brunel", "t": "Brunel 大学ロンドンの講師になる"}], "actual": "brunel",
                         "real": "2019〜2023年は Brunel 大学ロンドンの講師。2023年からトレント大学。", "src": AC + A, "c": "確認", "note": "『とどまる』は演出の選択肢。"}],
           "stories": {
               "2002": ST("シエナで哲学、そして人類学へ", "シエナ大学で哲学の修士号を cum laude で取る。続いて同大学の人類学の博士課程(民族人類学研究法)に進む。検索結果の断片には、奨学金なしで博士課程を修了した、という趣旨の文がある。",
                          A, "生年・出身は資料にありません(年齢の表示は概算)。博士課程の入学年も資料にありません。"),
               "2004": ST("人工生命のシミュレーションで社会学習を", "ローマの ISTC-CNR の研究助手になる(2004〜2007)。人工生命とロボティクスのシミュレーションで、社会学習をモデル化する。本人は、人類学の博士課程で研究を始め、シミュレーションで社会学習をモデル化し、その後に文化進化論を知った、と語っている(要約)。Domenico Parisi との共著(JASSS 2006 など)もある。",
                          AC + A, "語りは WebFetch の要約で、原文照合はしていません。Parisi がシエナの公式な指導教員かは不明です。"),
               "2007": ST("博士号、そしてライプツィヒへ", "博士論文『La natura della cultura. Modelli simulativi dell'apprendimento sociale』(『文化の本性 — 社会学習のシミュレーション・モデル』)でシエナの人類学の博士号を取る。ライプツィヒの MPI 進化人類学研究所でポスドクを始める。",
                          AC + A, "論文の PDF は取得できず、謝辞は未読です。『文化の本性』の訳は私の仮訳です。ライプツィヒでの受入れ研究者は資料にありません。"),
               "2008": ST("文化進化研究センターへ", "ストックホルム大学の文化進化研究センターと、ボローニャ大学でポスドクをする(〜2012)。センターは Magnus Enquist が2007年に設立した。",
                          AC + A),
               "2012": ST("流行の周期の論理", "Stefano Ghirlanda、Magnus Enquist らと『The logic of fashion cycles』を出す。ほかにも複数の共著がある。",
                          A),
               "2013": ST("Bristol の Newton Fellow", "Bristol 大学の考古学・人類学部の Newton Research Fellow になる(2013〜2014)。題目は『Cultural Evolution Online』。",
                          AC + A, "Bristol での受入れ研究者は資料にありません。"),
               "2015": ST("エイントホーフェンへ、そして『文化的ダーウィン主義者』", "エイントホーフェン工科大学に移る(2015〜2019)。Alex Mesoudi と、『If we are all cultural Darwinians what's the fuss about?』を Biology & Philosophy に出す。",
                          AC + A),
               "2016": ST("Tennie との論文", "Claudio Tennie と、Journal of Comparative Psychology の論文を共著で出す。",
                          A, "論文の題は資料にありません。"),
               "2019": ST("Brunel 大学ロンドンへ", "Brunel 大学ロンドンの講師になる(2019〜2023)。文化的魅力理論(Paris School で発展した)に触発された研究、と本人のサイトにある。文化を『コピーされるもの』より『個人の認知を通じて再構成されるもの』と見る立場で、選択主義的な文化進化モデルとの違いも述べている。",
                          AC + A, "Sperber や Boyer ら Paris School の名前が、本人の文章から直接確認できたわけではありません。確認できたのは枠組みの名前までです。"),
               "2020": ST("『デジタル時代の文化進化』", "『Cultural Evolution in the Digital Age』(OUP、2020)を出す。",
                          AC + A),
               "2022": ST("個体ベースモデルの本", "Mesoudi らと、『Individual-based models of cultural evolution』(2022)を共著で出す。",
                          A),
               "2023": ST("トレント大学へ", "トレント大学の社会学・社会調査学部の助教になる(2025年から准教授)。",
                          AC + A),
               "2025": ST("『Tecnopanico』", "イタリア語の著書『Tecnopanico』(Il Mulino、2025)を出す。英訳『Technopanic』は2026年5月に刊行された。",
                          AC + A),
           }}

# =====================================================================================
# Albert Bandura(1925–2021)
# =====================================================================================
P = "bandura"
B, PJ, WK = T(P), S(P, 0), S(P, 1)
PERSONS.append({"id": P, "name": "Albert Bandura", "short": "Bandura", "color": "#2874a6", "group": "社会学習・心理学",
                "bio": "1925–2021年。アルバータ州の移民の農村に生まれたカナダ生まれの心理学者。UBC(BA 1949)、Iowa(MA 1951、臨床心理学の PhD 1952)。1953年から2010年まで Stanford。1961年の Bobo doll 実験で、観察学習が強化なしでも成り立つことを示し、後の模倣・社会学習研究の出発点になった。指導教員は複数の資料で Arthur Benton で一致。",
                "bioSrc": PJ + WK + B})
STAYS += [
    stay(P, "Mundare", "mundare", 1925.9, 1946.0, "1925年12月4日にアルバータ州 Mundare に生まれる。ポーランド人の父とウクライナ人の母のもと、移民の農村で育つ。", PJ + WK, "推測", "出生地と誕生日は資料にある。UBC に入る年は資料にない(1949年の卒業から置いた)。きょうだい数は Stanford の訃報が7人、Pajares などが6人と食い違う。"),
    stay(P, "Vancouver", "vancouver", 1946.0, 1949.5, "UBC(ブリティッシュ・コロンビア大学)で学士(BA、1949年)。通学の相乗りの時間に合わせて取れる授業を探し、入門心理学に出会ったとされる。", PJ + WK, "推測", "入学年は資料にない(仮置き)。この偶然の出会いは Pajares と百科事典の伝記にあり、本人もそう語っていると、WebFetch の要約は伝える。"),
    stay(P, "Iowa City", "iowacity", 1949.5, 1952.7, "Iowa 大学で修士(1951年)と臨床心理学の博士(1952年)。指導教員は Arthur Benton が有力(Wikipedia、Pajares、EBSCO が一致)。博士論文『A study of some of the psychological processes associated with the Rorschach white space response』。", PJ + WK, "確認",
         "Kenneth Spence は Iowa の心理学科を率いた人物で、Wikipedia は指導教員ではなく影響を与えた共同研究者の扱い。Benton は神経心理学者で、実際の関係の深さは確認できていない。月は推測。"),
    stay(P, "Wichita", "wichita", 1952.7, 1953.5, "カンザス州 Wichita Guidance Center でポスドク。所長は Joseph Brewer。", PJ, "確認", "月は推測。"),
    stay(P, "Stanford", "stanford", 1953.5, 2010.5, "Stanford 大学に着任(1953)。最初は1年間の臨時講師で、その後 Robert Sears から助教授の職を提示されたと Pajares は書く。2010年に退職するまで在籍した。", PJ + WK, "確認", "月は推測。"),
    stay(P, "Stanford (退職後)", "stanford", 2010.5, 2021.6, "2010年の退職後。2021年7月26日に自宅で亡くなる(Stanford の訃報)。", WK + B, "未確認", "退職後の居住地と自宅の所在地は資料にない。地図は Stanford に仮置き。"),
]
LIFE += [
    life(P, 1951, "1951年", "Iowa で修士号を取る。", PJ + WK),
    life(P, 1952, "1952年", "Iowa で臨床心理学の博士号を取る。看護学校の講師 Virginia Varns と出会い、結婚する。", PJ + WK),
    life(P, 1959, "1959年", "最初の博士課程の学生 Richard Walters と『Adolescent Aggression』(1959)を共著。", PJ),
    life(P, 2021, "2021年7月26日", "自宅で亡くなる(Stanford の訃報)。", WK + B),
]
GAME[P] = {"born": 1925, "start": 1925, "end": 2021,
           "jp": {"Mundare": "マンデア(カナダ・アルバータ州)", "Vancouver": "バンクーバー(カナダ、UBC)", "Iowa City": "アイオワシティ(米・アイオワ州)", "Wichita": "ウィチタ(米・カンザス州)", "Stanford": "スタンフォード(米・カリフォルニア州)"},
           "branches": [{"year": 1953, "q": "Wichita Guidance Center でのポスドクが終わる。次は?", "opts": [{"id": "stay", "t": "カンザスで臨床の仕事を続ける"}, {"id": "stanford", "t": "Stanford の臨時講師になる"}], "actual": "stanford",
                         "real": "1953年に Stanford に着任した。最初は1年間の臨時講師で、その後 Robert Sears から助教授の職を提示されたと Pajares は書く。2010年に退職するまで在籍した。", "src": PJ, "c": "確認", "note": "『カンザスで続ける』は演出の選択肢。"}],
           "stories": {
               "1925": ST("1925年、アルバータの農村に生まれる", "12月4日、アルバータ州 Mundare に生まれる。ポーランド人の父とウクライナ人の母のもとで、移民の農村で育つ。",
                          PJ + WK, "きょうだい数は、Stanford の訃報が7人、Pajares などが6人と食い違います。"),
               "1946": ST("UBC で、偶然の心理学", "UBC に入る。通学の相乗りの時間に合わせて取れる授業を探し、入門心理学に出会ったとされる。",
                          PJ + WK, "入学の年は資料にありません(1949年の卒業から置きました)。偶然の出会いの話は、Pajares と百科事典の伝記に出ます。"),
               "1949": ST("UBC を卒業、Iowa へ", "UBC で学士(BA)を取り、Iowa 大学の大学院に進む。Iowa の心理学科は Kenneth Spence らが率い、Hull と Spence の学習理論が理論的な基盤だった。ただし教科書的な記述では、Bandura は Hull の学習理論自体には強く惹かれなかったとされる(Dollard と Miller の概念には感銘を受けた)。",
                          PJ + WK, "トルコ語系の百科事典サイトは、Spence と Kurt Lewin に学んだと書きますが、Lewin は入学前に Iowa を離れていたはずだ、と資料の筆者は疑っています(裏付けは未取得)。"),
               "1951": ST("Iowa で修士号", "Iowa で修士号(MA)を取る。", PJ + WK),
               "1952": ST("博士号、そして Wichita へ", "臨床心理学の博士号を取る。論文は『A study of some of the psychological processes associated with the Rorschach white space response』で、後の社会学習の研究とは主題が離れている。Iowa で、看護学校の講師 Virginia Varns と出会い、この年に結婚。カンザス州の Wichita Guidance Center(所長は Joseph Brewer)でポスドク。指導教員は、Wikipedia、Pajares、EBSCO が Arthur Benton で一致する。",
                          PJ + WK, "Benton は神経心理学者で、社会学習とは分野が違います。名目上の指導だった可能性は推測で、資料では確認していません。学位論文の謝辞(PDF は Iowa のリポジトリにある)は未読です。"),
               "1953": ST("Stanford へ", "Stanford 大学に着任する。最初は1年間の臨時講師だったが、Robert Sears から助教授の職を提示された、と Pajares は書く。Sears の研究に影響され、社会学習と攻撃性のフィールド研究を始めた。",
                          PJ, "Sears から助教授の提示があった年は資料にありません。"),
               "1959": ST("『Adolescent Aggression』", "最初の博士課程の学生 Richard Walters と、『Adolescent Aggression』(1959)を共著で出す。Miller と Dollard のモデリングと模倣の概念に感銘を受けたが、条件づけで説明する点には賛同しなかった。",
                          PJ, "Miller と Dollard への評価は Pajares の伝記の要約です。"),
               "1961": ST("Bobo doll 実験", "Dorothea Ross、Sheila Ross と Bobo doll 実験を行う。『観察学習は強化なしでも成立する』という結論は、後の模倣・社会学習研究の出発点として位置づけられている。のちに、メキシコの Miguel Sabido が実験の原理を使って連続テレビドラマを作り、Bandura は Population Media Center とも協力した。",
                          PJ + WK, "『古典として扱われている』という位置づけは資料の筆者の理解です。Sabido と Population Media Center の年は資料にありません。Boyd、Richerson、Henrich らとの直接の接点は、今回の検索範囲では確認できていません。"),
               "2010": ST("Stanford を退職", "2010年に退職するまで Stanford に在籍した。",
                          PJ + WK, "Stanford の口述史(共同研究者の話があるとの記述)は、資料の筆者が本文を読んでいません。"),
               "2021": ST("2021年、亡くなる", "7月26日、自宅で亡くなる(Stanford の訃報)。",
                          WK + B, "自宅の所在地は資料にありません。"),
           }}

# =====================================================================================
# 井原泰雄(日本語 Doc。生年は資料にない)
# =====================================================================================
P = "ihara"
I, RM = T(P), S(P, 0)
PERSONS.append({"id": P, "name": "井原泰雄 (Yasuo Ihara)", "short": "井原泰雄", "color": "#b9770e", "group": "日本・数理生物系",
                "bio": "東京大学 理学系研究科の准教授(進化人類学・数理生物学)。教養学部理科2類(1992年入学)、生物科学専攻の生態人類学研究室(1996〜2001)で、配偶戦略の進化の理論研究により博士(理学、2001)。2001〜2004年は Stanford の Feldman 研でポスドク、文化進化の理論に入る。2004年に東大の講師、2021年から准教授。指導教員は公開資料から確定できていない(青木健一の可能性が高いと資料の筆者は推測)。",
                "bioSrc": RM + I})
STAYS += [
    stay(P, "Tokyo", "tokyo", 1992.25, 2001.6, "東京大学。教養学部理科2類(1992〜94)、理学部生物学科(1994〜96)、大学院理学系研究科 生物科学専攻の生態人類学研究室(1996〜2001)。博士論文『A theoretical study on evolution of mating strategy』(2001年、博士(理学))。", RM, "確認",
         "researchmap の学歴欄(1996〜2001年は一括表記で、修士・博士の区切りは未確認)。指導教員名の記載はない。"),
    stay(P, "Kyoto (日文研)", "kyoto", 2000.85, 2000.95, "2000年11月、日文研(国際日本文化研究センター)の国際シンポジウム『Human Mate Choice and Prehistoric Marital Networks』で、MHC と配偶者選択についての論文を発表(報告書に収録)。", I, "推測",
         "シンポジウムの開催地(京都の日文研)は、タブの記述から。滞在の日数は資料にないので短く置いた。", visit=True),
    stay(P, "Stanford", "stanford", 2001.6, 2004.2, "Stanford 大学の Feldman Lab でポスドク(2001年8月〜2004年3月)。ここで文化進化の理論に入ったと見られる。", RM + I, "確認", "『文化進化の理論に入った』は資料の筆者の見方。"),
    stay(P, "Tokyo", "tokyo", 2004.2, NOW, "東京大学 理学系研究科の講師(2004年3月〜)、2021年5月から准教授。", RM, "確認"),
]
LIFE += [
    life(P, 1999, "1999年", "Ihara & Aoki (1999)。男性による選り好みの性淘汰を、一夫一妻と一夫多妻の人類集団で扱った論文。Kirkpatrick (1982) 型の多遺伝子座モデルを使ったと、後続研究が評価している。", I),
    life(P, 2017, "2017年", "『文化進化の考古学』(中尾央、松木武彦、三中信宏、井原泰雄、田村光平、2017年)。新学術領域『言語の創発過程の人類学的研究』(2017〜2021年度)の研究代表者。", I),
    life(P, 2018, "2018年", "『進化心理学を学びたいあなたへ』(2018年)の分担執筆。", I),
    life(P, 2020, "2020年", "人口シミュレーションで、偶然の漂流による島への進出を検討(国立科学博物館・民博との共同研究)。日本文化進化学会(CES2020)で、Feldman の基調講演の司会を務める。", I),
]
EVENTS += [
    event("e1996ihara_aoki", 1996, "1996年", "Tokyo", "tokyo", ["ihara", "aoki"], "同所(候補)", "井原泰雄と青木健一 — 東大の生物科学専攻",
          "Ihara & Aoki (1999) は Univ Tokyo Dept Biol Sci の2名の共著。Ihara, Aoki ら5名による HLA と配偶者選択の論文(2000年)の著者所属も、同じ生物科学専攻だった。青木健一は東大理学部の助教授(1989年度〜)、1997年度から教授で、研究課題に『遺伝子・文化の共進化に関する理論集団遺伝学的研究』がある。",
          I, "推測", "青木が井原の指導教員だったというのは、共著関係からの資料の筆者の推測(確認できていない)。『生態人類学研究室』を誰が主宰していたかも未確認。"),
    event("e1999ihara_aoki", 1999, "1999年", "Tokyo", "tokyo", ["ihara", "aoki"], "論文", "Ihara & Aoki — 男性の選り好みの性淘汰(1999)",
          "男性による選り好みの性淘汰を、一夫一妻と一夫多妻の人類集団で扱った論文。Kirkpatrick (1982) 型の多遺伝子座モデルを使ったと、後続研究が評価している。",
          I, "確認"),
    event("e2001ihara_feldman", 2001, "2001年", "Stanford", "stanford", ["ihara", "feldman"], "師事", "井原泰雄 — Feldman 研のポスドク(Stanford)",
          "2001年8月〜2004年3月に Stanford の Feldman Lab でポスドク。Aoki は Feldman と共著論文があり(例:Aoki, Lehmann & Feldman 2011)、Aoki 研から Feldman 研という流れは自然、と資料の筆者は見ている。",
          RM + I, "確認", "『Aoki 研 → Feldman 研』は資料の筆者の見方(推測)。"),
    event("e2004ihara_feldman", 2004, "2004年", "Stanford", "stanford", ["ihara", "feldman"], "論文", "Ihara & Feldman — 『Cultural niche construction and the evolution of small family size』",
          "少子化を、文化的ニッチ構築のモデルで扱った論文。",
          I, "確認"),
    event("e2020ihara_feldman", 2020, "2020年", "Tokyo", "tokyo", ["ihara", "feldman"], "学会", "日本文化進化学会(CES2020)— Feldman の基調講演を、井原泰雄が司会",
          "日本文化進化学会(CES2020)で、Feldman の基調講演の司会を井原泰雄が務めたことが、学会要旨で確認できる。Denton, Kendal, Ihara & Feldman (2023) など、Feldman との共著も続く。",
          I, "推測", "学会の開催地は資料にない。地図は井原の所属(東京)に仮置き。"),
]
GAME[P] = {"born": 1974, "bornEst": True, "bornNote": "生年は資料にない。1992年の入学からの資料の筆者の推測(1970年代前半の生まれ)を、1974年として置いた", "start": 1992, "end": 2024,
           "jp": {"Tokyo": "東京", "Kyoto": "京都(日文研)", "Stanford": "スタンフォード(米・カリフォルニア州)"},
           "branches": [{"year": 2001, "q": "東京大学の大学院で、配偶戦略の進化の理論研究により博士号を取った。次は?", "opts": [{"id": "stay", "t": "東京に残る"}, {"id": "stanford", "t": "Stanford の Feldman 研でポスドクをする"}], "actual": "stanford",
                         "real": "2001年8月〜2004年3月に Stanford の Feldman Lab でポスドク。ここで文化進化の理論に入ったと見られる。", "src": RM + I, "c": "確認", "note": "『東京に残る』は演出の選択肢。"},
                        {"year": 2004, "q": "Stanford でのポスドクが終わる。次は?", "opts": [{"id": "stay", "t": "アメリカにとどまる"}, {"id": "todai", "t": "東京大学 理学系研究科の講師になる"}], "actual": "todai",
                         "real": "2004年3月に東京大学 理学系研究科の講師になり、2021年5月から准教授。", "src": RM, "c": "確認", "note": "『とどまる』は演出の選択肢。"}],
           "stories": {
               "1992": ST("東大の理科2類へ", "東京大学の教養学部(理科2類)に入学する。1994年に理学部生物学科に進む。",
                          RM, "生年・出身・学部進学時の動機は資料にありません(年齢の表示は概算)。"),
               "1996": ST("生態人類学研究室へ", "東京大学大学院 理学系研究科 生物科学専攻の生態人類学研究室に入る(〜2001)。配偶システム・配偶者選択の理論研究に取り組む。",
                          RM, "指導教員名は researchmap に記載がなく、確認できていません。『生態人類学研究室』の当時の主宰者も未確認です。青木健一(KAKEN では理学部の助教授1989年度〜、教授1997年度〜)が指導教員だった可能性は高いが、共著関係からの推測にすぎません。"),
               "1999": ST("男性の選り好みの性淘汰", "青木健一と『Ihara & Aoki (1999)』を出す。男性による選り好みの性淘汰を、一夫一妻と一夫多妻の人類集団で扱った論文。",
                          I),
               "2000": ST("日文研のシンポジウム", "11月、日文研で開かれた国際シンポジウム『Human Mate Choice and Prehistoric Marital Networks』で、MHC と配偶者選択についての論文を発表する(報告書に収録)。Ihara、Aoki ら5名による HLA と配偶者選択の論文(2000年)もある。",
                          I, "後者の所属表記は WebFetch の要約によります。"),
               "2001": ST("博士号、そして Stanford へ", "論文『A theoretical study on evolution of mating strategy』(配偶戦略の進化に関する理論的研究)で、東京大学の博士(理学)を取る。8月から Stanford の Feldman Lab でポスドクになる。",
                          RM + I, "博士論文の全文・謝辞は未読です(国立国会図書館の書誌のみ)。修士と博士の区切りも確認していません。"),
               "2004": ST("少子化と文化的ニッチ構築、東大の講師に", "Feldman と『Cultural niche construction and the evolution of small family size』を出す。少子化を、文化的ニッチ構築のモデルで扱った論文。3月、東京大学 理学系研究科の講師になる。",
                          RM + I),
               "2005": ST("Kendal との少子化の研究", "Stanford で、Jeremy Kendal と、少子化を教育の選好と社会的伝達で扱う Morrison Institute のワーキングペーパーを書く(Kendal & Ihara 2005)。のち2023年に Denton, Kendal, Ihara & Feldman として刊行された。",
                          I + T("jkendal"), "Stanford 時代の同僚だった、と資料にあります。"),
               "2017": ST("言語の創発と、文化進化の考古学", "新学術領域『言語の創発過程の人類学的研究』(2017〜2021年度)の研究代表者になる。『文化進化の考古学』(中尾央、松木武彦、三中信宏、井原泰雄、田村光平、2017年)も出す。研究室では、琉球列島の民謡や日本語アクセントの文化進化も扱う。",
                          RM + I),
               "2018": ST("進化心理学の本", "『進化心理学を学びたいあなたへ』(2018年)の分担執筆をする。", I),
               "2020": ST("島への移住と、Feldman の基調講演", "人口シミュレーションで、偶然の漂流による島への進出を検討する(国立科学博物館・民博との共同研究)。日本文化進化学会(CES2020)で、Feldman の基調講演の司会を務める。",
                          I, "2020年取材のインタビュー記事(リクルートMS)は、経歴は『博士課程修了』とあるだけで、影響を受けた人物への言及はありませんでした(要約)。見出しの『意図共有と階層性』から Tomasello を参照している可能性は推測で、本文に名前は確認されていません。"),
               "2021": ST("准教授に", "5月、東京大学 理学系研究科の准教授になる。",
                          RM),
               "2023": ST("Kendal・Feldman との論文", "Denton, Kendal, Ihara & Feldman (2023) を出す。Stanford 時代の Kendal との少子化の研究が、論文になった。", I + T("jkendal")),
               "2024": ST("狩猟採集民と農耕民のモデル", "常微分方程式のモデルに、最適食餌幅モデルと社会学習モデルを導入する研究(2024年開始の科研費課題)。ホモ属の認知進化も研究紹介にテーマとして挙がるが、特定の認知科学者との共同研究は、資料から言えない。",
                          I),
           }}


# =====================================================================================
# 既存の人物に、第6弾との接点の場面を足す(その年に共通の出来事があるため。場面が無いと『見出しが空』になる)
# =====================================================================================
CROSS = {pid: {} for pid in ["laland", "henrich", "mcelreath", "heyes", "haun", "whiten", "plotkin", "rendell", "boyd", "aoki"]}
CROSS["laland"]["2000"] = {"h": "J. Kendal を、博士課程に迎える", "t": "ケンブリッジ大学動物学科の Sub-Dept. of Animal Behaviour で、Jeremy Kendal(『Lala』と呼ぶ表記)の博士課程(2000〜2003)を指導する。グッピーの社会学習の実験と、社会学習が進化する条件を調べる数理モデルが研究テーマだった。", "src": S("jkendal", 0, 1, 2)}
CROSS["laland"]["2006"] = {"h": "Mesoudi、Whiten と BBS 論文", "t": "Mesoudi、Whiten と、Behavioral and Brain Sciences に『Towards a unified science of cultural evolution』を出す。Mesoudi は、Laland と Whiten の2名の指導のもとで博士号を取った(2005年)。", "warn": "Mesoudi の博士の指導の主副(主指導が Whiten、副指導が Laland)は CV の要約です。", "src": S("mesoudi", 0, 2)}
CROSS["laland"]["2009"] = {"h": "J. Kendal と、社会学習の戦略", "t": "J. Kendal、Rendell、Pike と、イトヨの『hill-climbing』社会学習戦略の実験を出す。J. Kendal、Giraldeau とは、社会学習規則の進化(ペイオフバイアスと頻度依存バイアス)の論文もある。Laland、Kendal & Kendal (2009) もある。", "src": S("jkendal", 0, 2)}
CROSS["laland"]["2011"] = {"h": "進化生物学の概念的な壁", "t": "Odling-Smee、Feldman、J. Kendal と、『Conceptual barriers to progress within evolutionary biology』を Foundations of Science に出す。同じ年、J. Kendal は Odling-Smee、Tehrani と、Phil Trans B の特集『Human niche construction in interdisciplinary focus』を編んでいる。", "src": S("jkendal", 0, 2)}
CROSS["henrich"]["1997"] = {"h": "MacArthur の Norms and Preferences ネットワーク", "t": "Boyd、Bowles、Camerer、Fehr、Gintis らと編んだ二冊(『Foundations of Human Sociality』ほか)は、MacArthur の Norms and Preferences ネットワークの成果と位置づけられる。Boyd の CV には、1997〜2008年に MacArthur の Preferences Project の共同ディレクターとある。", "warn": "年(1997)は Boyd の CV からの仮置きです。Bowles の参加時期は資料にありません。", "src": S("bowles", 3)}
CROSS["henrich"]["2016"] = {"h": "Muthukrishna と、『集団の脳』", "t": "UBC の博士課程で指導した Michael Muthukrishna と、『Innovation in the collective brain』を出す。Muthukrishna、Morgan と『The when and who of social learning and conformist transmission』も出した。", "warn": "Henrich が Muthukrishna の主指導だった点は、番組側の紹介と本人の記事で、大学の公式記録では未確認です。", "src": S("muthukrishna", 0, 1, 2)}
CROSS["mcelreath"]["2013"] = {"h": "Smaldino と、協力のコスト", "t": "Smaldino、Schank と、協力のコストが上がると長期的には協力者に有利になるという論文を American Naturalist に出す。", "src": S("smaldino", 0, 3)}
CROSS["mcelreath"]["2014"] = {"h": "Smaldino を、ポスドクに迎える", "t": "UC Davis の人類学部で、Paul Smaldino のポスドクの受入れ教員になる(CV では2014〜2015年)。", "warn": "neurotree は McElreath を Smaldino の2011年の指導者としても載せますが、利用者の登録情報で、本人の CV では博士の指導教員は Jeff Schank です。", "src": S("smaldino", 0, 3)}
CROSS["mcelreath"]["2016"] = {"h": "悪い科学の自然淘汰", "t": "Smaldino と、『The Natural Selection of Bad Science』を出す。", "src": S("smaldino", 0, 3)}
CROSS["heyes"]["2016"] = {"h": "『Born pupils?』", "t": "Csibra と Gergely の natural pedagogy 理論を批判する論文『Born pupils?』を書く。", "warn": "批判の中身は資料に書かれていません。", "src": T("csibra")}
CROSS["haun"]["2016"] = {"h": "Nielsen と、比較・異文化の視点", "t": "Mark Nielsen と、『Why developmental psychology is incomplete without comparative and cross-cultural perspectives』を共著で出す。", "src": T("nielsen")}
CROSS["whiten"]["2002"] = {"h": "Mesoudi の博士課程", "t": "Alex Mesoudi が博士課程(2002〜2005)に入る。リポジトリの指導教員欄に Whiten と Laland の2名が載り、CV の要約では主指導が Whiten、副指導が Laland。", "warn": "主副の別は CV の要約(原文は未確認)です。", "src": S("mesoudi", 0, 2)}
CROSS["whiten"]["2006"] = {"h": "Mesoudi、Laland と BBS 論文", "t": "Mesoudi、Laland と、『Towards a unified science of cultural evolution』を Behavioral and Brain Sciences に出す。", "src": S("mesoudi", 2)}
CROSS["whiten"]["2016"] = {"h": "Nielsen、Tomaselli、Mushin と", "t": "Mark Nielsen、Tomaselli、Mushin との共著(2016)を出す。ARC Discovery Project(DP140101410)の支援で、Whiten は Templeton 財団の助成を受けている。Nielsen との共著は、2021年、2023年、2025年、2026年にも続く。", "warn": "論文の題は資料に書かれていません。", "src": T("nielsen")}
CROSS["plotkin"]["1998"] = {"h": "Mesoudi の学部の指導", "t": "UCL の心理学の学部生 Alex Mesoudi(1998〜2001)の指導教員だった、と Mesoudi の CV の要約にある。", "warn": "CV の要約(原文は未確認)です。Plotkin の進化認識論の影響を Mesoudi 本人が語っているかは、資料で確認できていません。", "src": S("mesoudi", 0, 2)}
CROSS["rendell"]["2009"] = {"h": "J. Kendal と、イトヨの社会学習", "t": "J. Kendal、Pike、Laland と、『Nine-spined sticklebacks deploy a hill-climbing social learning strategy』を出す。イトヨの社会学習の実験。", "src": S("jkendal", 2)}
CROSS["boyd"]["1997"] = {"h": "Preferences Project の共同ディレクター", "t": "MacArthur の Preferences Project の共同ディレクターを務める(1997〜2008)。Bowles、Henrich、Camerer、Fehr、Gintis が編んだ二冊は、Norms and Preferences ネットワークの成果と位置づけられる。", "warn": "Boyd の CV の記載(Bowles の側の資料の記述)です。Bowles が進化モデルに向かったきっかけと、Boyd との個別の関係は確認できていません。", "src": S("bowles", 3)}
CROSS["aoki"]["1999"] = {"h": "井原泰雄と、性淘汰", "t": "東大の井原泰雄と、『Ihara & Aoki (1999)』を出す。男性による選り好みの性淘汰を、一夫一妻と一夫多妻の人類集団で扱った論文。", "warn": "青木が井原の指導教員だったというのは、共著関係からの資料の筆者の推測です(確認できていません)。", "src": S("ihara", 0, 2)}

# ===== (人物の追加はここより上に書く) =====
# =====================================================================================
# 場所(venues)と街カード(places)。座標は大学・街の中心付近の概算なので c="推測"(出典なし)。
# 街カードの key は stays[].place の前方一致。
# =====================================================================================
_V6 = [
    ("srilanka", "スリランカ", "Sri Lanka", "city", "Sri Lanka", 7.87, 80.77, 50000, "Sri Lanka"),
    ("brisbane_uq", "クイーンズランド大学", "University of Queensland", "university", "Brisbane", -27.4975, 153.0137, 1000, "Brisbane"),
    ("latrobe", "La Trobe 大学", "La Trobe University", "university", "Melbourne", -37.7210, 145.0480, 1000, "Melbourne"),
    ("wesleyan", "Wesleyan 大学", "Wesleyan University", "university", "Middletown", 41.5560, -72.6590, 800, "Middletown"),
    ("jhu", "ジョンズ・ホプキンズ大学", "Johns Hopkins University", "university", "Baltimore", 39.3299, -76.6205, 1000, "Baltimore"),
    ("ucmerced", "UC Merced", "UC Merced", "university", "Merced", 37.3660, -120.4240, 1000, "Merced"),
    ("york_uni", "ヨーク大学", "University of York", "university", "York", 53.9460, -1.0530, 1000, "York"),
    ("siena_uni", "シエナ大学", "University of Siena", "university", "Siena", 43.3188, 11.3308, 1000, "Siena"),
    ("cnr_rome", "ISTC-CNR(ローマ)", "ISTC-CNR", "university", "Rome", 41.9028, 12.5100, 1000, "Rome"),
    ("stockholm_uni", "ストックホルム大学", "Stockholm University", "university", "Stockholm", 59.3650, 18.0580, 1000, "Stockholm"),
    ("bologna_uni", "ボローニャ大学", "University of Bologna", "university", "Bologna", 44.4960, 11.3520, 1000, "Bologna"),
    ("trento_uni", "トレント大学", "University of Trento", "university", "Trento", 46.0670, 11.1210, 1000, "Trento"),
    ("maiduguri", "マイドゥグリ(ナイジェリア)", "Maiduguri", "city", "Maiduguri", 11.8333, 13.15, 3000, "Maiduguri"),
    ("umass", "UMass Amherst", "UMass Amherst", "university", "Amherst", 42.3868, -72.5300, 1000, "Amherst"),
    ("mundare", "マンデア(カナダ・アルバータ州)", "Mundare", "city", "Mundare", 53.5833, -112.3333, 2000, "Mundare"),
    ("iowa", "アイオワ大学", "University of Iowa", "university", "Iowa City", 41.6611, -91.5360, 1000, "Iowa City"),
    ("wichita", "ウィチタ", "Wichita", "city", "Wichita", 37.6872, -97.3301, 2000, "Wichita"),
    ("rochester", "ロチェスター(米・ニューヨーク州)", "Rochester", "city", "Rochester", 43.1280, -77.6290, 2000, "Rochester"),
]
VENUES = [{"id": i, "name": n, "en": e, "kind": k, "city": c, "lat": la, "lon": lo, "radius": r, "src": [], "c": "推測"} for i, n, e, k, c, la, lo, r, _ in _V6]
_old_keys = {p["key"] for p in R.PLACES} | {p["key"] for p in R4.PLACES} | {p["key"] for p in R5.PLACES}
PLACES = [{"key": key, "from": 1900, "to": 2030, "scene": "campus", "src": [], "c": "未確認", "venues": [i]} for i, n, e, k, c, la, lo, r, key in _V6 if key not in _old_keys]

# 研究の一覧(分野)。data.json の fields の ids に、新しい人物を足す(足したものは重複させない)。
FIELD_OF = {
    "文化進化の理論と人間集団": ["mesoudi", "muthukrishna", "smaldino", "jkendal", "bowles", "acerbi", "ihara"],
    "動物と比較認知": ["nielsen"],
    "心・言語・意思決定": ["csibra", "gergely", "bandura"],
}


def main():
    dp = ROOT / "data" / "data.json"
    data = json.loads(dp.read_text(encoding="utf-8"))
    ids = {p["id"] for p in PERSONS}
    evids = {e["id"] for e in EVENTS}
    old_v = {v["id"] for v in data["venues"]} - {v["id"] for v in VENUES}
    assert not ({v["id"] for v in VENUES} & old_v), "venue id の衝突"
    data["persons"] = [p for p in data["persons"] if p["id"] not in ids] + PERSONS
    data["stays"] = [s for s in data["stays"] if s["person"] not in ids] + STAYS
    data["life"] = [e for e in data["life"] if e["person"] not in ids] + LIFE
    data["events"] = [e for e in data["events"] if e["id"] not in evids] + EVENTS
    vids = {v["id"] for v in VENUES}
    data["venues"] = [v for v in data["venues"] if v["id"] not in vids] + VENUES
    pk = {p["key"] for p in PLACES}
    data["places"] = [p for p in data["places"] if not (p["key"] in pk and p["from"] == 1900 and p["to"] == 2030)] + PLACES
    data["sources"].update(SOURCES)
    for pid, g in GAME.items():
        data["game"][pid] = g
    # 年表(life/events/分岐/在籍の開始)に出てこない年の場面は、ゲームで選ばれず見られない。
    # そういう年には、場面の最初の一文を個人の出来事(life)として足し、必ずたどれるようにする(第4・5弾と同じ)。
    for pid in sorted(ids):
        g = data["game"][pid]
        ks = {g["start"], g["end"]} | {l["year"] for l in data["life"] if l["person"] == pid} | {e["year"] for e in data["events"] if pid in e["people"]}
        ks |= {b["year"] for b in g["branches"]} | {int(s["from"]) for s in data["stays"] if s["person"] == pid and not s.get("secondary")}
        for y in sorted(g["stories"], key=int):
            if g["start"] <= int(y) <= g["end"] and int(y) not in ks:
                st = g["stories"][y]
                data["life"].append(life(pid, int(y), f"{y}年", st["t"].split("。")[0] + "。", st.get("src", []), "確認", st.get("warn")))
    # 既存の人物の場面を足す(add_researchers_4/5.py が先に書いた game を上書きしないよう、ここで反映する。すでにある年は残す)
    for pid, st in CROSS.items():
        for y, v in st.items():
            data["game"][pid]["stories"].setdefault(y, v)
    # 分野(fields)に入れる。どの分野にも入っていない人は画面で『その他』に出るので、必ず足す。
    by_name = {f["name"]: f for f in data["fields"]}
    for name, pids in FIELD_OF.items():
        f = by_name[name]
        for pid in pids:
            assert pid in ids, pid
            for other in data["fields"]:
                if other is not f and pid in other["ids"]:
                    other["ids"].remove(pid)
            if pid not in f["ids"]:
                f["ids"].append(pid)
    assert sorted(sum(FIELD_OF.values(), [])) == sorted(ids), "分野に入っていない人がいる"
    cast = data["meta"].get("cast", "").split("。第6弾:")[0]
    data["meta"]["cast"] = cast + "。第6弾: 人物史 Doc の新しいタブ(" + ", ".join(p["short"] for p in PERSONS) + ")"
    dp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("追加:", ", ".join(sorted(ids)))


if __name__ == "__main__":
    main()
