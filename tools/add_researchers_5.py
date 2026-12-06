#!/usr/bin/env python3
"""第5弾: 英語 Doc『Personal history』と日本語 Doc『Japanese Personal History』のタブにあって、まだゲームになっていなかった14人を data.json に追加する。
  python3 tools/add_researchers.py && python3 tools/add_researchers_4.py && python3 tools/add_researchers_5.py && python3 tools/build.py
何度実行しても同じ結果になる(同じ id の既存データは消してから入れ直す)。第4弾(add_researchers_4.py)のあとに実行する。

方針(README と同じ):
- 資料(各タブ)に書かれている事実だけを使う。出典のない事実・創作した発言は入れない。
- タブの中で『未確認』『要約から』『推測』とされているものは c="推測" か "未確認" にして、note / warn に理由を書く。
- 出典は tools/doc_links.json の各タブのリンク(S(pid, n) の n はリンクの順番)。各タブの最後の要素は、タブそのものの URL(T(pid))。
  Wrangham / Rodriguez Buritica / van den Bos / 西田利貞 のタブにはハイパーリンクがないので、出典はタブそのものだけ。
"""
import json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import add_researchers as R  # 第2・3弾の道具(LOC, stay, life, event)
import add_researchers_4 as R4  # 第4弾(街カードの重複を避けるため)

ROOT = R.ROOT
LINKS = R.LINKS
LOC = R.LOC
stay, life, event = R.stay, R.life, R.event
NOW = R.NOW

TAB5 = {
    "wrangham": "Richard Wrangham", "rodriguez": "Julia M. Rodriguez Buritica", "vandenbos": "Wouter van den Bos",
    "westenberg": "P. Michiel Westenberg", "tinbergen": "Niko Tinbergen", "dawkins": "Richard Dawkins", "hamilton": "W.D. Hamilton",
    "price": "George R. Price", "maynardsmith": "John Maynard Smith",
    "aoki": "青木健一", "takada": "高田壮則", "yamasaki": "山崎剛史", "haseyama": "長谷山美紀", "nishida": "西田利貞",
}
SOURCES = {}
for pid, tab in TAB5.items():
    for i, (t, u) in enumerate(LINKS[tab]):
        SOURCES[f"{pid}{i}"] = {"t": t, "u": u}


def S(pid, *idx):
    return [f"{pid}{i}" for i in idx]


def T(pid):
    """タブそのもの(doc_links の最後の要素)。"""
    return [f"{pid}{len(LINKS[TAB5[pid]]) - 1}"]


LOC.update({
    "leeds": (53.80, -1.55), "kafue": (-15.5, 26.0), "gombe": (-4.67, 29.63), "kibale": (0.56, 30.36), "mahale": (-6.10, 29.85),
    "inuyama": (35.38, 136.94), "denhaag": (52.08, 4.30), "leiden": (52.157, 4.485), "greenland": (65.6, -37.6), "nairobi": (-1.29, 36.82),
    "nyasaland": (-13.5, 34.0), "oundle": (52.48, -0.47), "cairo": (30.04, 31.24), "kent": (51.28, 0.52), "london_imperial": (51.499, -0.175),
    "london_lse": (51.514, -0.117), "somerset": (51.1, -3.0), "eton": (51.49, -0.61), "uk": (52.5, -1.5), "falmer": (50.865, -0.087),
    "eindhoven": (51.44, 5.48), "amsterdam_vu": (52.334, 4.866), "amsterdam_uva": (52.356, 4.955), "stlouis": (38.648, -90.305),
    "wassenaar": (52.14, 4.40), "greifswald": (54.09, 13.40), "glasgow": (55.872, -4.289), "berlin_hu": (52.518, 13.394),
    "berlin_fu": (52.453, 13.29), "berlin_mpib": (52.468, 13.30), "abiko": (35.87, 140.03), "nankoku": (33.58, 133.64), "seattle": (47.655, -122.308),
    "sapporo_tokai": (43.06, 141.35), "chicago": (41.79, -87.60), "newyork": (40.730, -73.995),
})

PERSONS, STAYS, LIFE, EVENTS, GAME = [], [], [], [], {}

# =====================================================================================
# Richard Wrangham(1948–)。タブにリンクがないので、出典はタブそのもの。
# =====================================================================================
P = "wrangham"
SOURCES.update({
    "wr_p91": {"t": "Wrangham, Conklin, Chapman & Hunt (1991) 'The significance of fibrous foods for Kibale Forest chimpanzees' Phil. Trans. R. Soc. B 334: 171-178 — Europe PMC(著者の所属欄: Harvard大学 人類学部・Peabody Museum)", "u": "https://europepmc.org/article/MED/1685575"},
    "wr_p93": {"t": "Wrangham (1993) 'The evolution of sexuality in chimpanzees and bonobos' Human Nature 4: 47-79 — Europe PMC(著者の所属欄: Peabody Museum, Harvard University)", "u": "https://europepmc.org/article/MED/24214293"},
    "wr_p97": {"t": "Wrangham (1997) 'Subtle, secret female chimpanzees' Science 277: 774-775 — Europe PMC(著者の所属欄: Harvard大学 人類学部)", "u": "https://europepmc.org/article/MED/9273699"},
    "wr_p03": {"t": "Wrangham & Conklin-Brittain (2003) 'Cooking as a biological trait' Comp. Biochem. Physiol. A 136: 35-46 — Europe PMC(著者の所属欄: Harvard大学 人類学部)", "u": "https://europepmc.org/article/MED/14527628"},
    "wr_p09": {"t": "Wrangham, Cheney, Seyfarth & Sarmiento (2009) 'Shallow-water habitats as sources of fallback foods for hominins' Am. J. Phys. Anthropol. 140: 630-642 — Europe PMC(著者の所属欄: Department of Human Evolutionary Biology, Harvard University)", "u": "https://europepmc.org/article/MED/19890871"},
    "wr_p12": {"t": "Wrangham & Glowacki (2012) 'Intergroup aggression in chimpanzees and war in nomadic hunter-gatherers' Human Nature 23: 5-29 — Europe PMC(著者の所属欄: Department of Human Evolutionary Biology, Harvard University)", "u": "https://europepmc.org/article/MED/22388773"},
    "wr_p16": {"t": "Emery Thompson ほか(Wrangham を含む, 2016) 'Faster reproductive rates trade off against offspring growth in wild chimpanzees' PNAS 113: 7780-7785 — Europe PMC(著者の所属欄: Kibale Chimpanzee Project, Uganda、Harvard大学)", "u": "https://europepmc.org/article/MED/27354523"},
})
W91, W93, W97, W03, W09, W12, W16 = ["wr_p91"], ["wr_p93"], ["wr_p97"], ["wr_p03"], ["wr_p09"], ["wr_p12"], ["wr_p16"]
PERSONS.append({"id": P, "name": "Richard Wrangham", "short": "Wrangham", "color": "#795548", "group": "霊長類学",
                "bio": "霊長類学者・生物人類学者。1991年以降の論文の所属は、Harvard大学の人類学部(Peabody Museum)、のち人類進化生物学部。ウガンダのキバレの野生チンパンジーの食物、性行動、集団間の攻撃、料理と人類進化を論じてきた。生年・学位・それ以前の経歴は、一次資料では確認できていない。",
                "bioSrc": W91 + W09})
STAYS += [
    stay(P, "Cambridge MA (Harvard)", "cambma", 1991.0, NOW, "Harvard大学の人類学部(Peabody Museum、1991年以降の論文の所属欄)、のち人類進化生物学部(2009年の論文以降)。", W91 + W93 + W09, "推測", "所属の年は論文の所属欄から。着任の年・身分は資料にない。"),
]
GAME[P] = {"born": 1948, "bornEst": True, "bornNote": "生年は一次資料で確認できていない。論文の年からの概算", "start": 1991, "end": 2016,
           "jp": {"Cambridge MA": "ケンブリッジ(米・マサチューセッツ州)"},
           "branches": [],
           "stories": {
               "1991": {"h": "キバレの森のチンパンジーと、繊維質の食べもの", "t": "Conklin、Chapman、Hunt と、『The significance of fibrous foods for Kibale Forest chimpanzees』を Philosophical Transactions of the Royal Society B に出す。ウガンダのキバレの森のチンパンジーの食物は、果実、イチジク、草の髄、地表の葉が中心で、果実が少ない時期には髄を多く食べる、という内容。著者の所属は Harvard大学の人類学部(Peabody Museum)。", "warn": "内容は論文の抄録の範囲で書いています。", "src": W91},
               "1993": {"h": "チンパンジーとボノボの性", "t": "『The evolution of sexuality in chimpanzees and bonobos』を Human Nature に出す。子をなさない性行動の進化を、機能の面から論じ、ボノボでは性が社会関係の伝達に使われる、と整理する。", "warn": "内容は論文の抄録の範囲で書いています。", "src": W93},
               "1997": {"h": "ひそやかな雌のチンパンジー", "t": "『Subtle, secret female chimpanzees』を Science に出す(2ページの解説論文)。著者の所属は Harvard大学の人類学部。", "warn": "抄録がないため、題と書誌だけを載せています。", "src": W97},
               "2003": {"h": "料理は、生物学的な特性か", "t": "Nancy Conklin-Brittain と、『Cooking as a biological trait』を出す。人は料理をしない暮らしが記録されておらず、生食だけの食生活ではエネルギーが足りなくなるかもしれない、と論じる。", "warn": "内容は論文の抄録の範囲で書いています。", "src": W03},
               "2009": {"h": "浅い水辺の、いざというときの食物", "t": "Cheney、Seyfarth、Sarmiento と、『Shallow-water habitats as sources of fallback foods for hominins』を出す。初期人類のいざというときの食物として、水辺の地下貯蔵器官を考える論文。著者の所属は Harvard大学の人類進化生物学部。", "warn": "内容は論文の抄録の範囲で書いています。", "src": W09},
               "2012": {"h": "チンパンジーの集団間の攻撃と、狩猟採集民の戦い", "t": "Luke Glowacki と、『Intergroup aggression in chimpanzees and war in nomadic hunter-gatherers』を Human Nature に出す。チンパンジーと遊動する狩猟採集民の集団間の攻撃が、同じ原理で進化したかどうかを評価する。", "warn": "内容は論文の抄録の範囲で書いています。", "src": W12},
               "2016": {"h": "キバレのチンパンジー・プロジェクト", "t": "Emery Thompson、Muller らと、野生チンパンジーで、繁殖が速いほど子の成長が遅れる、という論文を PNAS に出す(Wrangham は共著者)。著者の所属欄に、ウガンダの Kibale Chimpanzee Project と Harvard大学が並ぶ。", "warn": "筆頭著者は Emery Thompson。内容は論文の題と所属欄の範囲で書いています。", "src": W16},
           }}

# =====================================================================================
# Julia M. Rodriguez Buritica(生年は資料にない)。タブにリンクがないので、出典はタブそのもの。
# =====================================================================================
P = "rodriguez"
SOURCES.update({
    "rod_p16": {"t": "Rodriguez Buritica et al. (2016) Developmental Science 19: 699-709 — Europe PMC(書誌・抄録・著者の所属欄)", "u": "https://europepmc.org/article/MED/26074422"},
    "rod_p18": {"t": "Rodriguez Buritica et al. (2018) Neuropsychologia 119: 12-23 — Europe PMC(書誌・抄録・著者の所属欄)", "u": "https://europepmc.org/article/MED/30036542"},
    "rod_p19": {"t": "Rodriguez Buritica, Heekeren & van den Bos (2019) J Exp Child Psychol 180: 39-54 — Europe PMC(書誌・抄録・著者の所属欄)", "u": "https://europepmc.org/article/MED/30611112"},
    "rod_p24": {"t": "Rodriguez Buritica et al. (2024) npj Science of Learning 9: 18 — Europe PMC(書誌・抄録・著者の所属欄)", "u": "https://europepmc.org/article/MED/38480747"},
})
R16, R18, R19, R24 = ["rod_p16"], ["rod_p18"], ["rod_p19"], ["rod_p24"]
PERSONS.append({"id": P, "name": "Julia M. Rodriguez Buritica", "short": "Rodriguez", "color": "#c2185b", "group": "発達・社会的学習",
                "bio": "心理学者・認知神経科学者。子どもや青年が、他者の経験から学ぶ過程を、行動・EEG・fMRI・計算モデルで調べる。2016年の論文の所属はベルリンのマックス・プランク人間発達研究所、2018〜2019年はベルリン自由大学、2024年の論文の所属はグライフスヴァルト大学の心理学研究所。",
                "bioSrc": R24})
STAYS += [
    stay(P, "Berlin (FU・Mind and Brain)", "berlin_fu", 2016.0, 2024.0, "ベルリンのマックス・プランク人間発達研究所(2016年の論文の所属欄)と、ベルリン自由大学の教育心理学部・Berlin School of Mind and Brain(2018〜2019年の論文の所属欄)で研究する。", R16 + R18 + R19, "推測", "着任・離任の年は資料にない。論文の所属欄から分かる範囲だけ。"),
    stay(P, "Greifswald", "greifswald", 2024.0, NOW, "グライフスヴァルト大学の心理学研究所(2024年の論文の所属欄)。", R24, "確認", "着任の年は、論文の所属欄から分かる範囲では2024年より前かもしれない。"),
]
GAME[P] = {"born": 1986, "bornEst": True, "bornNote": "生年は資料にない。論文の年からの概算", "start": 2016, "end": 2024,
           "jp": {"Berlin (FU・Mind and Brain)": "ベルリン(自由大学・マックス・プランク研)", "Greifswald": "グライフスヴァルト(独)"},
           "branches": [],
           "stories": {
               "2016": {"h": "子どもの観察学習の脳波", "t": "Eppinger、Schuck、Heekeren、Li と、8〜10歳の子どもの観察学習を調べた脳波の研究を Developmental Science に出す。確率的に報酬が出る課題で、自分で選ぶときと、他人の選ぶ様子を見て学ぶときを比べた。見られる情報の量や、見る相手が同年齢の子どもか大人かも操作した。所属欄はマックス・プランク人間発達研究所。",
                        "warn": "内容は論文の抄録の要約です。年齢の表示は概算です。", "src": R16},
               "2018": {"h": "観察学習の、神経のダイナミクス", "t": "Heekeren、Li、Eppinger と、『Developmental differences in the neural dynamics of observational learning』を Neuropsychologia に出す。子ども(8〜10歳)と若い成人で、自分の経験から学ぶときと、他者の経験から学ぶときの行動と脳波を比べた。成人のほうが、社会的な情報から速く学んだ。所属欄はベルリン自由大学。",
                        "warn": "内容は論文の抄録の要約です。", "src": R18},
               "2019": {"h": "青年は、助言にどう従うか", "t": "Heekeren、Wouter van den Bos と、『The computational basis of following advice in adolescents』を出す(Journal of Experimental Child Psychology)。子ども(8〜10歳)、青年(13〜15歳)、成人(18〜22歳)を比べ、青年は、はじめは仲間の助言に流されやすいが、子どもと同じくらい速く、ほかの選択肢を探りに切り替え、成人より自分の経験を重く見た。",
                        "warn": "内容は論文の抄録の要約です。", "src": R19},
               "2024": {"h": "グライフスヴァルト大学で、子どもの観察学習", "t": "Eppinger、Heekeren、Crone、van Duijvenvoorde と、モデルにもとづく fMRI で、子どもと若い成人の観察学習と個人学習の違いを調べた論文を npj Science of Learning に出す。所属欄はグライフスヴァルト大学の心理学部。",
                        "warn": "内容は論文の抄録の要約です。", "src": R24},
           }}

# =====================================================================================
# Wouter van den Bos(生年は資料にない)。タブにリンクがないので、出典はタブそのもの。
# =====================================================================================
P = "vandenbos"
SOURCES.update({
    "vdb_p12": {"t": "van den Bos, Cohen, Kahnt & Crone (2012) Cerebral Cortex 22: 1247-1255 — Europe PMC(書誌・抄録・著者の所属欄)", "u": "https://europepmc.org/article/MED/21817091"},
    "vdb_p13": {"t": "van den Bos, Talwar & McClure (2013) J Neurosci 33: 2137-2146 — Europe PMC(書誌・抄録・著者の所属欄)", "u": "https://europepmc.org/article/MED/23365249"},
    "vdb_p15": {"t": "van den Bos, Rodriguez, Schweitzer & McClure (2015) PNAS 112: E3765-74 — Europe PMC(書誌・抄録・著者の所属欄)", "u": "https://europepmc.org/article/MED/26100897"},
    "vdb_p19": {"t": "Molleman, Kanngiesser & van den Bos (2019) PLoS ONE 14: e0225498 — Europe PMC(書誌・抄録・著者の所属欄)", "u": "https://europepmc.org/article/MED/31751413"},
})
V12, V13, V15, V19 = ["vdb_p12"], ["vdb_p13"], ["vdb_p15"], ["vdb_p19"]
PERSONS.append({"id": P, "name": "Wouter van den Bos", "short": "van den Bos", "color": "#00838f", "group": "発達・社会的学習",
                "bio": "青年期の社会的意思決定と学習を、神経科学と計算モデルで研究する。2012年の論文の所属はライデン大学、2013年はスタンフォード大学、2015年はベルリンのマックス・プランク人間発達研究所(Center for Adaptive Rationality)、2019年の論文の所属はアムステルダム大学。",
                "bioSrc": V19})
STAYS += [
    stay(P, "Leiden", "leiden", 2012.0, 2013.0, "ライデン大学の心理学研究所(2012年の論文の所属欄)。", V12, "推測", "着任・離任の年は資料にない。"),
    stay(P, "Stanford", "stanford", 2013.0, 2015.0, "スタンフォード大学の心理学部(2013年の論文の所属欄)。Samuel McClure と共同研究。", V13, "推測", "着任・離任の年は資料にない。"),
    stay(P, "Berlin (MPI)", "berlin_mpib", 2015.0, 2019.0, "マックス・プランク人間発達研究所(ベルリン)の Center for Adaptive Rationality(2015年の論文の所属欄)。", V15, "推測", "着任・離任の年は資料にない。"),
    stay(P, "Amsterdam (UvA)", "amsterdam_uva", 2019.0, NOW, "アムステルダム大学(2019年の論文の所属欄)。", V19, "推測", "着任の年は、2019年の論文の所属欄から分かる範囲では、それより前かもしれない。"),
]
GAME[P] = {"born": 1979, "bornEst": True, "bornNote": "生年は資料にない。論文の年からの概算", "start": 2012, "end": 2019,
           "jp": {"Leiden": "ライデン(蘭)", "Stanford": "スタンフォード(米・カリフォルニア州)", "Berlin (MPI)": "ベルリン(マックス・プランク人間発達研究所)", "Amsterdam (UvA)": "アムステルダム(蘭)"},
           "branches": [],
           "stories": {
               "2012": {"h": "ライデンで、強化学習の発達", "t": "Michael Cohen、Kahnt、Crone と、『Striatum-medial prefrontal cortex connectivity predicts developmental changes in reinforcement learning』を Cerebral Cortex に出す。8〜22歳の67人が確率的な学習課題をしている間の脳活動を、強化学習モデルで分析した。所属欄はライデン大学の心理学研究所。",
                        "warn": "内容は論文の抄録の要約です。", "src": V12},
               "2013": {"h": "スタンフォードで、競争入札と社会的選好", "t": "Talwar、McClure と、競争入札での強化学習と社会的選好の神経相関を J Neurosci に出す。この年は、青年期の社会的な視点の切り替えについての短い論文も同じ雑誌に出す。所属欄はスタンフォード大学の心理学部。",
                        "warn": "内容は論文の題と所属欄だけから書いています。", "src": V13},
               "2015": {"h": "青年期のせっかちさと、前頭線条体", "t": "Rodriguez、Schweitzer、McClure と、『Adolescent impatience decreases with increased frontostriatal connectivity』を PNAS に出す。青年期に衝動性が高まることを、せっかちさ(将来の報酬を軽く見るか、目の前の報酬に敏感か)に絞って、構造的・機能的な結合から調べた。所属欄は、マックス・プランク人間発達研究所(ベルリン)とスタンフォード大学。",
                        "warn": "内容は論文の抄録の要約です。", "src": V15},
               "2019": {"h": "青年は、大人・仲間の情報を、どう使うか", "t": "Molleman、Kanngiesser と、11〜15歳の青年256人で、社会的情報の影響が強く、とくに情報の出どころが大人のときに強いことを PLoS ONE に報告する。家庭の構成(大家族か核家族か)による違いは見られなかった。所属欄はアムステルダム大学(Amsterdam Brain and Cognition)。",
                        "warn": "内容は論文の抄録の要約です。", "src": V19},
           }}

# =====================================================================================
# P. Michiel Westenberg(生年は資料で食い違う: 1957年か1962年か)
# =====================================================================================
P = "westenberg"
PERSONS.append({"id": P, "name": "P. Michiel Westenberg", "short": "Westenberg", "color": "#5c6bc0", "group": "発達・社会学習(独・蘭)",
                "bio": "オランダの発達心理学者、ライデン大学名誉教授。アムステルダム自由大学で心理学、ワシントン大学(セントルイス)で Jane Loevinger に学び博士(1988)、バークレーで Jack Block のもとポスドク。前半は自我発達論、のち青年期の社会不安の研究。van den Bos の博士論文の指導者の一人。",
                "bioSrc": S(P, 0, 1, 3)})
STAYS += [
    stay(P, "Eindhoven", "eindhoven", 1957.78, 1978.7, "アイントホーフェンに生まれる(ライデン大学の教授データベースでは1957年10月10日)。", S(P, 1), "推測",
         "NIAS のページは『1962年生まれ』としており、資料が食い違う。大学入学(1978)までの居住は資料にない。"),
    stay(P, "Amsterdam (VU)", "amsterdam_vu", 1978.7, 1985.6, "アムステルダム自由大学で心理学(1978〜85)、臨床心理学を専攻。", S(P, 3), "確認", "退任講演の略歴欄(検索結果の抜粋)による。"),
    stay(P, "St. Louis", "stlouis", 1985.6, 1988.97, "ワシントン大学(セントルイス)で発達心理学の PhD(1985〜88、学位授与1988年12月22日)。指導者は Jane Loevinger。", S(P, 3), "確認", "博士論文の題は資料にない。"),
    stay(P, "Berkeley", "berkeley", 1988.97, 1990.5, "カリフォルニア大学バークレーで、Jack Block の指導を受けるポスドク(1988〜90)。", S(P, 3), "確認"),
    stay(P, "Leiden", "leiden", 1990.5, NOW, "ライデン大学。児童青年精神医学(Curium-LUMC)の助教にあたる職(1990〜98)、心理学研究所の准教授(1998〜2000)、教授(2001〜)。2024年に退任し名誉教授。", S(P, 0, 3), "確認"),
    stay(P, "Wassenaar (NIAS)", "wassenaar", 2009.67, 2010.5, "NIAS(オランダ高等研究所)のフェロー(2009年9月〜2010年6月)。青年期の心理社会的発達の文献レビュー。", S(P, 2), "推測",
         "フェローの期間は確認。NIAS の当時の所在地は資料にないため、ワッセナーに置いたのは推測。", visit=True),
]
LIFE += [
    life(P, 1993, "1993年", "Westenberg & Block(1993)の論文。後続の博士論文に引用されている。", S(P, 7), "確認", "論文の題は資料にない。"),
    life(P, 1998, "1998年", "ライデン大学 心理学研究所の発達・教育心理学部門の准教授に。John, Lilgendahl, Westenberg(1998)で、人格のプロトタイプと自我発達の関係を成人女性で調べる。", S(P, 3, 7)),
    life(P, 2001, "2001年", "ライデン大学の教授に任命される。", S(P, 1, 3)),
    life(P, 2002, "2002年6月11日", "就任講演『De psychologische volwassenwording』(心理的な成人になること)。", S(P, 4)),
    life(P, 2005, "2005年", "SAND プロジェクト(Social Anxiety and Normal Development、2005〜2011年)が始まる。Leiden Public Speaking Task を使う。", S(P, 6)),
    life(P, 2024, "2024年10月25日", "退任講演『Een reis door de tijd: over ego ontwikkeling, sociale angst, en het bestuur』。名誉教授に。", S(P, 3)),
]
GAME[P] = {"born": 1957, "bornEst": True, "bornNote": "教授データベースは1957年10月10日、NIAS のページは1962年と食い違う。1957年を採った(大学入学1978年と合う、というのは資料の筆者の推測)", "start": 1957, "end": 2024,
           "jp": {"Eindhoven": "アイントホーフェン(蘭)", "Amsterdam": "アムステルダム(蘭)", "St. Louis": "セントルイス(米・ミズーリ州)", "Berkeley": "バークレー(米・カリフォルニア州)", "Leiden": "ライデン(蘭)", "Wassenaar": "ワッセナー(蘭、NIAS)"},
           "branches": [{"year": 1990, "q": "バークレーで Jack Block のもとポスドクをしてきた。次は?", "opts": [{"id": "us", "t": "アメリカに残る"}, {"id": "leiden", "t": "オランダに戻り、ライデン大学へ"}], "actual": "leiden",
                         "real": "1990年からライデン大学の児童青年精神医学(Curium-LUMC)で助教にあたる職に就いた(〜1998)。", "src": S(P, 3), "c": "確認", "note": "『アメリカに残る』は演出の選択肢。"}],
           "stories": {
               "1957": {"h": "アイントホーフェンに生まれる", "t": "オランダのアイントホーフェンに生まれる(ライデン大学の教授データベースでは1957年10月10日)。", "warn": "NIAS のページは『1962年生まれ』と書いており、資料が食い違います。年齢の表示は1957年生まれとした場合のものです。", "src": S(P, 1, 2)},
               "1978": {"h": "アムステルダム自由大学で心理学", "t": "アムステルダム自由大学で心理学を学び始める(〜1985)。専攻は臨床心理学。", "src": S(P, 3)},
               "1985": {"h": "セントルイスの Loevinger のもとへ", "t": "ワシントン大学(セントルイス)の博士課程に進み、自我発達の段階論と文章完成テスト(WUSCT)を作った Jane Loevinger に学ぶ。", "src": S(P, 3)},
               "1988": {"h": "博士号、そしてバークレーへ", "t": "12月22日に発達心理学の PhD を受ける。続いてカリフォルニア大学バークレーに移り、ego-control と ego-resiliency の理論で知られる Jack Block のもとでポスドクになる。", "warn": "博士論文の題と、Block のもとで何をしたかの詳細は資料にありません。", "src": S(P, 3)},
               "1990": {"h": "ライデンへ", "t": "オランダに戻り、ライデン大学の児童青年精神医学(Curium-LUMC)で助教にあたる職に就く(〜1998)。", "src": S(P, 3)},
               "1993": {"h": "Block との共著", "t": "Westenberg & Block の論文を出す。のちの博士論文にも引用された。前半生の研究の土台は、Loevinger と Block の自我心理学だったと読める。", "warn": "論文の題は資料にありません。『土台』は資料の筆者の推測です。", "src": S(P, 7)},
               "1998": {"h": "准教授に、自我発達と人格", "t": "ライデン大学 心理学研究所の発達・教育心理学部門で准教授になる。John、Lilgendahl と、人格のプロトタイプと自我発達の関係を成人女性で調べた論文も出す。Loevinger の理論を再検討する編著書(Westenberg、Blasi、Cohn 編)の編者の一人でもあった。", "warn": "編著書の刊行年は資料にありません。", "src": S(P, 3, 5, 7)},
               "2001": {"h": "教授に", "t": "ライデン大学の教授に任命される。", "src": S(P, 1, 3)},
               "2002": {"h": "就任講演『心理的な成人になること』", "t": "6月11日、就任講演『De psychologische volwassenwording』を行う。注には Erikson、Blos、Hall、Arnett ら青年期発達の古典が並び、Loevinger も引かれている。", "src": S(P, 4)},
               "2005": {"h": "社会不安の SAND プロジェクト", "t": "SAND プロジェクト(Social Anxiety and Normal Development、〜2011)が始まる。本人は、20年以上の社会不安の研究の計画づくりに、このプロジェクトが重要な役割を果たしたと説明している。Leiden Public Speaking Task が使われた。", "src": S(P, 6, 0)},
               "2009": {"h": "NIAS のフェロー", "t": "NIAS(オランダ高等研究所)のフェローになり(〜2010年6月)、青年期の心理社会的発達の文献を見直す。問いは、青年期への見方がなぜこれほど否定的なのか、だった。", "src": S(P, 2)},
               "2011": {"h": "van den Bos の博士号", "t": "Wouter van den Bos の博士論文に、Crone、van Dijk と並んで指導者(Supervisor)の一人として名を連ねる。", "warn": "正式な promotor と co-promotor の区別は資料では分かりません。", "src": S(P, 7)},
               "2024": {"h": "退任講演『時をめぐる旅』", "t": "10月25日、退任講演『Een reis door de tijd: over ego ontwikkeling, sociale angst, en het bestuur』(自我発達、社会不安、そして運営について)を行い、名誉教授になる。現在は SASP(社会不安と限局性恐怖)の研究室長と、不安とストレスの知識センター KAS の部門長。", "warn": "退任講演の本文は資料の調査では読めていません。", "src": S(P, 3, 0)},
           }}

# =====================================================================================
# Niko Tinbergen(1907–)。没年はタブに書かれていないので、退職(1974)で終える。
# =====================================================================================
P = "tinbergen"
PERSONS.append({"id": P, "name": "Niko Tinbergen", "short": "Tinbergen", "color": "#1b5e20", "group": "動物行動学・進化生物学(英)",
                "bio": "1907年ハーグ生まれ。ライデン大学で博士、動物行動学を築き、1949年ごろオックスフォードへ移って動物行動研究グループを作った(1955年に英国籍)。『四つのなぜ』(1963)。1973年に Lorenz、von Frisch とノーベル生理学・医学賞。Dawkins の博士課程の指導者。",
                "bioSrc": S(P, 0, 2, 4)})
STAYS += [
    stay(P, "Den Haag", "denhaag", 1907.29, 1925.75, "ハーグで5人兄弟の3番目に生まれる(1907年4月15日)。父は文法学校のオランダ語・歴史の教師。", S(P, 0), "確認", "ライデン入学の年は資料にない。1925年の決心の後として置いた。"),
    stay(P, "Leiden", "leiden", 1925.75, 1932.6, "ライデン大学で生物学を学ぶ。博士論文は砂地のハチが巣穴への帰り道を見つける方法(指導者 Hilbrand Boschma)。", S(P, 0, 1), "推測",
         "入学年は資料にない。学位取得(1932年4月12日)は百科事典の要約で、原典は未確認。"),
    stay(P, "Greenland", "greenland", 1932.6, 1933.75, "1932〜33年の国際極年に、妻の Lies Rutten とオランダの気象調査隊に加わり、グリーンランドへ。", S(P, 0), "確認", "地図の位置はグリーンランドの中央(滞在地は資料にない)。"),
    stay(P, "Leiden", "leiden", 1933.75, 1949.0, "ライデンに戻り動物学教室の助手、1935年に講師。トゲウオの実験。戦時中はドイツの人質収容所に2年間拘束された。", S(P, 0, 2, 4), "推測",
         "Britannica では1949年までライデンで教えた。収容所の名前と期間の年は資料にない。オックスフォードへ移った年は1947年とも1949年とも書かれ、食い違う。"),
    stay(P, "米国(訪問先は未確認)", "us", 1938.0, 1938.5, "アメリカの研究所を訪ねて講義する(1938)。この講義が1951年の『The Study of Instinct』になった。", S(P, 4), "確認", "訪問先と期間は資料にない。地図の位置は米国の中央に仮置き。", visit=True),
    stay(P, "Oxford", "oxford", 1949.0, 1975.0, "オックスフォード大学の教員(1949〜74)。動物行動学の研究部門を組織し、退職まで研究グループの長。1955年に英国籍を取る。", S(P, 2, 3), "推測",
         "移籍は1947年とも1949年とも書かれ、食い違う(Britannica の1949年を採った)。退職(1974)以降の居住と没年は、資料(タブ)に書かれていない。"),
]
LIFE += [
    life(P, 1935, "1935年", "ライデンの C. J. van der Klaauw に講師として採用される。", S(P, 4), "推測", "百科事典の要約による。"),
    life(P, 1936, "1936年", "van der Klaauw が『本能』のシンポジウムに招いた Konrad Lorenz と初めて会う。Lorenz 夫妻の実家に4か月滞在した。", S(P, 0, 4)),
    life(P, 1951, "1951年", "『The Study of Instinct』を出す(1938年のアメリカでの講義がもと)。", S(P, 4)),
    life(P, 1955, "1955年", "イギリス国籍を取る。", S(P, 2)),
    life(P, 1963, "1963年", "論文『On Aims and Methods of Ethology』で『四つのなぜ』(因果、生存価、進化、個体発生)を示す。Lorenz の60歳の誕生日に献呈された。", S(P, 4, 6)),
    life(P, 1968, "1968年", "オックスフォードの就任講義で、動物と人間の戦争を比較し、動物の結果を人間に安易に当てはめないよう警告した。", S(P, 4), "推測", "要約による。"),
    life(P, 1972, "1972年", "妻との共著『Early Childhood Autism』。", S(P, 4), "推測", "要約による。"),
    life(P, 1973, "1973年", "Lorenz、von Frisch とともにノーベル生理学・医学賞。", S(P, 0, 2)),
]
EVENTS += [
    event("e1966tinbergen_dawkins", 1966, "1966年", "Oxford", "oxford", ["tinbergen", "dawkins"], "師弟", "Tinbergen、Dawkins に講義の代役を頼む",
          "Dawkins は Tinbergen のもとで博士号を得る。この年、Tinbergen が自分の代わりに講義をするよう Dawkins に頼み、Dawkins は Hamilton に触発されたノートに『遺伝子はある意味で不滅だ』と書いた。これが10年後の『The Selfish Gene』の着想になったと、Dawkins の回想録にある。",
          S("dawkins", 0, 4), "確認", "博士号の年は1966年と1967年に資料が分かれる。回想録の本文は未確認(紹介記事による)。"),
]
GAME[P] = {"born": 1907, "start": 1907, "end": 1974,
           "jp": {"Den Haag": "ハーグ(蘭)", "Leiden": "ライデン(蘭)", "Greenland": "グリーンランド", "米国": "米国(訪問先は未確認)", "Oxford": "オックスフォード(英)"},
           "branches": [{"year": 1949, "q": "戦争が終わり、ライデンで教えている。Alister Hardy から、オックスフォードに来ないかと招かれた。", "opts": [{"id": "stay", "t": "ライデンに残る"}, {"id": "oxford", "t": "オックスフォードに移る"}], "actual": "oxford",
                         "real": "Hardy の招きでオックスフォードに定住し、動物行動学の研究部門を組織した(1949〜74)。1955年に英国籍を取った。", "src": S(P, 0, 2), "c": "確認", "note": "『ライデンに残る』は演出の選択肢。移籍の年は1947年とも1949年とも書かれている。"}],
           "stories": {
               "1907": {"h": "ハーグに生まれる", "t": "4月15日、ハーグで5人兄弟の3番目に生まれる。父は文法学校の教師。兄の Jan はのちに第1回のノーベル経済学賞を受け、兄弟でノーベル賞を取ったのはこの2人だけになる。学校の勉強には関心が薄く、本人は『やっと及第する程度』だったと書く。スケートとホッケーに熱中し、オランダ代表でもプレーした。", "src": S(P, 0, 2)},
               "1925": {"h": "渡り鳥を見て、生物学へ", "t": "進学には消極的だったが、クルシュ砂州で渡り鳥を見て、ライデン大学で生物学を学ぶことに決める。", "warn": "入学した年は資料にありません。", "src": S(P, 0)},
               "1932": {"h": "32ページの博士論文、そしてグリーンランドへ", "t": "砂地のハチが巣穴への帰り道を見つける方法についての博士論文で、学位を取る。論文は32ページで、大学で最短だったと伝えられる。指導者は Hilbrand Boschma。国際極年の気象調査隊に妻と加わり、グリーンランドへ。狩猟採集で暮らす人々の生活が、人類の祖先の暮らしを考える手がかりになった。", "warn": "学位取得日(1932年4月12日)とページ数は要約からで、原典は未確認です。", "src": S(P, 0, 4)},
               "1933": {"h": "ライデンに戻る", "t": "帰国して、ライデンの動物学教室の助手になる。トゲウオの実験では、模型を使った。", "src": S(P, 0, 2)},
               "1935": {"h": "講師に", "t": "C. J. van der Klaauw に講師として採用される。", "warn": "百科事典の要約によります。", "src": S(P, 4)},
               "1936": {"h": "Lorenz と出会う", "t": "van der Klaauw が『本能』のシンポジウムに招いた Konrad Lorenz と初めて会う。Lorenz 夫妻の実家に4か月滞在し、Lorenz の2人目の弟子になった。本人は、『弟子』と『師』が最初から互いに影響し合ったと書いている。", "src": S(P, 0, 4)},
               "1938": {"h": "アメリカで講義", "t": "アメリカの研究所を訪ねて講義する。この講義が、のちの『The Study of Instinct』になる。", "warn": "訪問先は資料にありません。このあと戦争中に、ドイツの人質収容所に2年間拘束されたと自伝にありますが、収容所名と年は書かれていません。", "src": S(P, 4)},
               "1949": {"h": "オックスフォードへ、Lorenz との再会", "t": "Alister Hardy の招きでオックスフォードに移る。David Lack が鳥類研究所を訪ねたことが、オックスフォード行きにつながった。戦後、ナチス党員だった Lorenz との関係を再建し、ケンブリッジの Thorpe の家で再会した。", "warn": "移った年は1947年とも1949年とも書かれ、食い違います。", "src": S(P, 0, 2, 4)},
               "1951": {"h": "『本能の研究』", "t": "『The Study of Instinct』を出す。1953年に Lehrman が二人の理論を批判したとき、Tinbergen は議論の末に Lehrman と親しくなったが、Lorenz は批判を受け入れなかった、と要約は書く。", "src": S(P, 4, 6)},
               "1955": {"h": "イギリス国籍に", "t": "イギリス国籍を取る。オックスフォードの研究グループからは、Hinde(Tinbergen を指導教員の Lack より師に近かったと語る)、Desmond Morris、のちに Dawkins や John Krebs が育つ。", "src": S(P, 2, 4)},
               "1963": {"h": "『四つのなぜ』", "t": "『On Aims and Methods of Ethology』で、行動研究の4つの問い(因果、生存価、進化、個体発生)を示す。最初の3つは Julian Huxley が示し、Tinbergen が個体発生を加えた、とされる。論文は Lorenz の60歳の誕生日に献呈された。", "src": S(P, 4, 6)},
               "1966": {"h": "Dawkins に講義を任せる", "t": "博士課程の学生 Richard Dawkins に、自分の代わりに講義をするよう頼む。個別指導では、未発表の博士論文を渡して批評させ、口癖は『Ja ja, but what is your question?』だったという。", "src": S("dawkins", 0, 2, 4)},
               "1968": {"h": "動物と人間の戦争", "t": "オックスフォードの就任講義で、動物と人間の戦争を比較し、動物の結果を人間に安易に当てはめないよう警告した。", "warn": "要約によります。", "src": S(P, 4)},
               "1972": {"h": "自閉症の研究へ", "t": "1970年代は子どもの自閉症の研究に力を注ぎ、妻との共著『Early Childhood Autism』を出す。親の行動が主因とした結論は、批判を受けたとされる。", "warn": "要約によります。", "src": S(P, 4)},
               "1973": {"h": "ノーベル賞", "t": "Konrad Lorenz、Karl von Frisch とともに、ノーベル生理学・医学賞を受ける。", "src": S(P, 0, 2)},
               "1974": {"h": "オックスフォードを退く", "t": "オックスフォード大学を退職する。オックスフォードの人間科学の学際課程の設立にも関わった。弟子の Hans Kruuk は、のちに伝記『Niko's Nature』(2003年)を書いた。", "warn": "退職後のことと没年は、資料(タブ)に書かれていません。人間科学の課程は要約によります。", "src": S(P, 2, 4, 5)},
           }}

# =====================================================================================
# Richard Dawkins(1941–)
# =====================================================================================
P = "dawkins"
SOURCES.update({
    "dk_p90": {"t": "Dawkins (1990) 'Parasites, desiderata lists and the paradox of the organism' Parasitology 100 Suppl: S63-73 — Europe PMC(著者の所属欄: Department of Zoology, University of Oxford)", "u": "https://europepmc.org/article/MED/2235064"},
    "dk_p94": {"t": "Dawkins (1994) 'Evolutionary biology. The eye in a twinkling' Nature 368: 690-691 — Europe PMC", "u": "https://europepmc.org/article/MED/8152479"},
    "dk_p07": {"t": "Krauss & Dawkins (2007) 'Should science speak to faith?' Scientific American 297: 88-91 — Europe PMC", "u": "https://europepmc.org/article/MED/17695847"},
    "dk_p10": {"t": "Dawkins (2010) 'Retrospective. George C. Williams (1926-2010)' Science 330: 49 — Europe PMC(著者の所属欄: Department of Zoology, University of Oxford)", "u": "https://europepmc.org/article/MED/20929802"},
})
DK90, DK94, DK07, DK10 = ["dk_p90"], ["dk_p94"], ["dk_p07"], ["dk_p10"]
PERSONS.append({"id": P, "name": "Richard Dawkins", "short": "Dawkins", "color": "#c75b12", "group": "動物行動学・進化生物学(英)",
                "bio": "イギリスの進化生物学者。1990年と2010年の論文の所属は、オックスフォード大学の動物学教室。遺伝子中心の見方で知られる。生い立ち・学位・それ以前の経歴は、一次資料では確認できていない。",
                "bioSrc": DK90 + DK10})
STAYS += [
    stay(P, "Oxford", "oxford", 1990.0, NOW, "オックスフォード大学の動物学教室(1990年、2010年の論文の所属欄)。", DK90 + DK10, "推測", "所属は論文の所属欄だけ。着任の年・身分は資料にない。"),
]
GAME[P] = {"born": 1941, "bornEst": True, "bornNote": "生年は一次資料で確認できていない。論文の年からの概算", "start": 1990, "end": 2010,
           "jp": {"Oxford": "オックスフォード(英)"},
           "branches": [],
           "stories": {
               "1990": {"h": "寄生者と、『生物体のパラドックス』", "t": "『Parasites, desiderata lists and the paradox of the organism』を Parasitology に出す。著者の所属は、オックスフォード大学の動物学教室。", "warn": "抄録がないため、題と書誌だけを載せています。", "src": DK90},
               "1994": {"h": "ネイチャーの書評『瞬きする間に目が』", "t": "『Evolutionary biology. The eye in a twinkling』を Nature に出す(2ページの解説・書評)。", "warn": "抄録がないため、題と書誌だけを載せています。", "src": DK94},
               "2007": {"h": "科学は、信仰に語るべきか", "t": "Lawrence Krauss と、『Should science speak to faith?』を Scientific American に出す。", "warn": "抄録がないため、題と書誌だけを載せています。", "src": DK07},
               "2010": {"h": "George C. Williams を悼む", "t": "『Retrospective. George C. Williams (1926-2010)』を Science に出す(1ページ)。著者の所属は、オックスフォード大学の動物学教室。", "warn": "抄録がないため、題と書誌だけを載せています。", "src": DK10},
           }}

# =====================================================================================
# W. D. Hamilton(1936–2000)
# =====================================================================================
P = "hamilton"
PERSONS.append({"id": P, "name": "W. D. (Bill) Hamilton", "short": "Hamilton", "color": "#3e2723", "group": "動物行動学・進化生物学(英)",
                "bio": "1936年カイロ生まれ、2000年没のイギリスの進化生物学者。血縁選択(包括適応度)の理論(1964)。ケンブリッジの St John's、LSE と UCL の大学院。Imperial College(1964–77)、ミシガン大学、1984年からオックスフォードの王立協会研究教授。本で出会った R. A. Fisher が実質的な師。",
                "bioSrc": S(P, 0, 1, 9)})
STAYS += [
    stay(P, "Cairo", "cairo", 1936.58, 1937.0, "カイロで、ニュージーランド出身の土木技術者の父と、医師の母のあいだに生まれる(1936年8月1日)。", S(P, 0, 1), "確認", "家族がのちにケントに移った年は資料にない。"),
    stay(P, "Kent", "kent", 1937.0, 1955.0, "家族はケントに移る。大叔母の昆虫コレクションを受け継ぎ、昆虫採集を始めた。", S(P, 0, 1), "推測", "移った年は資料にない。母は戦時中エディンバラに疎開した。"),
    stay(P, "Cambridge UK", "cambridge_uk", 1957.75, 1960.75, "州の奨学金で、ケンブリッジの St John's College で自然科学(1957〜)。", S(P, 0, 1), "推測", "入学(1957)は確認。卒業年は資料にない。"),
    stay(P, "London (LSE・UCL)", "london_lse", 1960.75, 1964.0, "LSE(人口統計学の修士課程から)と UCL の大学院で、包括適応度の理論を作る。指導は LSE の John Hajnal と UCL の Cedric Smith。", S(P, 0, 1, 8), "推測",
         "大学院の年は資料にない。PhD の年は LSE の同窓ページで1963年、Britannica で1968年と食い違う。"),
    stay(P, "London (Imperial)", "london_imperial", 1964.0, 1977.5, "Imperial College London の遺伝学の講師(1964〜77)。", S(P, 0), "確認"),
    stay(P, "Cambridge MA (Harvard)", "cambma", 1969.0, 1969.5, "ハーヴァード訪問。Robert Trivers と出会う。", S(P, 1), "推測", "要約による。期間は資料にない。", visit=True),
    stay(P, "Ann Arbor", "annarbor", 1977.5, 1984.5, "ハーヴァードの短い客員教授を経て、ミシガン大学の博物館教授に(1977)。", S(P, 0, 1), "推測", "Wikipedia ではミシガンの教授職の開始は1978年で、1年ずれる。"),
    stay(P, "Oxford", "oxford", 1984.5, 2000.18, "Richard Southwood の招きでオックスフォードへ。亡くなるまで王立協会研究教授(1984〜)。", S(P, 0, 1), "確認",
         "2000年3月7日に亡くなる。死亡地はオックスフォード(百科事典)かロンドン(Britannica、Wikipedia)かで資料が割れる。"),
]
LIFE += [
    life(P, 1955, "1955年", "2年間の兵役(1955〜57)。", S(P, 0)),
    life(P, 1963, "1963年", "包括適応度の短い概要を Nature に送るが却下され、American Naturalist に送る(1962年末に受理、翌年に掲載)。", S(P, 0)),
    life(P, 1975, "1975年", "論文『Innate Social Aptitudes of Man』で戦争の選択的利益に言及し、激しい批判を受ける。", S(P, 1), "推測", "要約による。"),
    life(P, 1980, "1980年", "王立協会のフェローに。", S(P, 0)),
    life(P, 1981, "1981年", "ミシガンの同僚 Robert Axelrod と Science に『The Evolution of Cooperation』。Axelrod は Dawkins の推薦で Hamilton に連絡したとされる。", S(P, 1), "推測", "要約による。"),
    life(P, 2000, "2000年3月7日", "亡くなる。コンゴ民主共和国での調査の後だった。", S(P, 0, 5, 9)),
]
EVENTS += [
    event("e1964hamilton_jms", 1964, "1964年", "(論文)", "london_imperial", ["hamilton", "maynardsmith"], "論文", "『The Genetical Evolution of Social Behaviour』と『Group Selection and Kin Selection』",
          "Hamilton の包括適応度の論文が出る。査読者(のちに Maynard Smith とわかった)は原稿を2本に分けるよう求め、掲載が遅れた。同じ年の3月、Maynard Smith は Nature に『Group Selection and Kin Selection』を出した。Hamilton は Maynard Smith が功績を取ろうとしたと感じ、摩擦は1970年代後半まで続いた。",
          S(P, 0) + S("maynardsmith", 1, 6), "確認", "『功績を取ろうとした』は Hamilton の見方。Maynard Smith 本人は、kin selection は『essentially Bill Hamilton's』で、自分は普及に貢献しただけだと述べ、関係を『ひどい誤解』と呼んだ。"),
    event("e1968price_hamilton", 1968, "1968年", "London", "london", ["price", "hamilton"], "手紙", "Price、Hamilton に手紙を書く",
          "ロンドンに来ていた George Price が、Hamilton の1964年の論文を読み、別刷りを求めて手紙を書く(3月ごろ)。Price は論文を反証しようとして、結局、自分の共分散の式(Price 方程式)で再導出した。Hamilton はのちに、友人として Price の論文の Nature 掲載に働きかけた。",
          S("price", 1, 0) + S(P, 0), "確認"),
    event("e1975price_funeral", 1975, "1975年1月", "London", "london", ["price", "hamilton", "maynardsmith"], "葬儀", "Price の葬儀",
          "1975年1月、George Price がロンドンで亡くなる。学界から葬儀(追悼式)に出席したのは、Hamilton と Maynard Smith だけだった。",
          S("price", 0, 1) + S(P, 0), "確認"),
]
GAME[P] = {"born": 1936, "start": 1936, "end": 2000,
           "jp": {"Cairo": "カイロ(エジプト)", "Kent": "ケント(英)", "Cambridge UK": "ケンブリッジ(英)", "London": "ロンドン(英)", "Cambridge MA": "ケンブリッジ(米・マサチューセッツ州)", "Ann Arbor": "アナーバー(米・ミシガン州)", "Oxford": "オックスフォード(英)"},
           "branches": [{"year": 1984, "q": "ミシガン大学の博物館教授を務めてきた。Imperial で教授だった Richard Southwood から、オックスフォードに招かれた。", "opts": [{"id": "stay", "t": "ミシガンに残る"}, {"id": "oxford", "t": "オックスフォードに移る"}], "actual": "oxford",
                         "real": "1984年にオックスフォードに移り、亡くなるまで王立協会研究教授を務めた。", "src": S(P, 0, 1), "c": "確認", "note": "『ミシガンに残る』は演出の選択肢。"}],
           "stories": {
               "1936": {"h": "カイロに生まれる", "t": "8月1日、カイロで、ニュージーランド出身の土木技術者の父と、医師の母のあいだに生まれる。", "src": S(P, 0, 1)},
               "1937": {"h": "ケントで、昆虫採集", "t": "家族はイギリスのケントに移る。化学爆発物の実験で死にかけたことがある。大叔母の昆虫コレクションを受け継いで、昆虫採集を始めた。E. B. Ford の『Butterflies』で遺伝学と進化論に触れたとされる。", "warn": "ケントに移った年は資料にありません(仮置き)。Ford の本は要約によります。", "src": S(P, 0, 1)},
               "1955": {"h": "兵役", "t": "2年間の兵役に就く(〜1957)。", "warn": "兵役中の所在地は資料にありません。", "src": S(P, 0)},
               "1957": {"h": "ケンブリッジで、Fisher の本に出会う", "t": "州の奨学金で、ケンブリッジの St John's College に入り、自然科学を学ぶ。進化を信じていないように見える生物学者が多いことに物足りなさを感じた。教員からは『統計学者としては確かだが、生物学者としては疑わしい』と見られていた R. A. Fisher の本が、若い Hamilton には啓示だった。", "warn": "Fisher から直接指導を受けたかどうかは、資料では確認できません。", "src": S(P, 0, 1)},
               "1960": {"h": "ロンドンの大学院へ(年は不明)", "t": "LSE(人口統計学の修士課程から)と UCL の大学院で、包括適応度の理論を作り始める。指導は LSE の John Hajnal と UCL の Cedric Smith に移った。Smith が主催する平和・紛争研究の議論グループで、ゲーム理論に関心を持ったという。書評は、名目上の指導教員さえ、この学生の孤立に気づかなかったようだと書く。", "warn": "大学院に入った年は資料にありません(仮置き)。Smith の議論グループは要約、指導の実態は書評の評価です。", "src": S(P, 0, 1, 6)},
               "1963": {"h": "Nature に却下される", "t": "包括適応度の短い概要を Nature に送ると、却下され、『心理学か社会学の雑誌』を勧められた。代わりに American Naturalist に送り、1962年末に受理され、翌年に掲載された。", "warn": "PhD の年は、LSE の同窓ページでは1963年、Britannica では1968年と食い違います。", "src": S(P, 0, 8, 9)},
               "1964": {"h": "『社会行動の遺伝的進化』", "t": "包括適応度の数学的基礎を示す『The Genetical Evolution of Social Behaviour』が出る。査読者(のちに John Maynard Smith とわかった)が2本に分けるよう求めたため、掲載が遅れた。同じ年、Imperial College の遺伝学の講師になる。教え方はあまり評価されなかったと、Dawkins の追悼文は書く。", "src": S(P, 0, 2)},
               "1968": {"h": "Price からの手紙", "t": "ロンドンに来たばかりの George Price から、1964年の論文の別刷りを求める手紙が届く。Price は論文を反証しようとして、結局、自分の共分散の式で再導出することになる。1960年代には、王立協会などのブラジル探検隊にも加わり、サンパウロ大学の客員教授として約9か月を過ごした。", "warn": "ブラジルにいた年は資料にありません(要約)。", "src": S("price", 1) + S(P, 1)},
               "1969": {"h": "Trivers と出会う", "t": "ハーヴァードを訪ね、Robert Trivers と出会う。のちに共同研究者・同盟者になった。", "warn": "要約によります。", "src": S(P, 1, 3)},
               "1975": {"h": "人間への応用、そして Price の死", "t": "論文『Innate Social Aptitudes of Man』で戦争の選択的利益に触れ、激しい批判を受ける。この年1月、立ち直らせようとしてきた George Price が亡くなり、葬儀に学界から出席したのは Hamilton と Maynard Smith だけだった。", "warn": "論文の件は要約によります。", "src": S(P, 0, 1) + S("price", 1)},
               "1977": {"h": "ミシガンへ", "t": "ハーヴァードの短い客員教授を経て、ミシガン大学の博物館教授になる。", "warn": "Wikipedia では教授職の開始は1978年で、1年ずれます。", "src": S(P, 0, 1)},
               "1980": {"h": "王立協会のフェローに", "t": "王立協会のフェローに選ばれる。", "src": S(P, 0)},
               "1981": {"h": "Axelrod と『協力の進化』", "t": "ミシガンの同僚の政治学者 Robert Axelrod と、Science に『The Evolution of Cooperation』を出す。Axelrod は Dawkins の推薦で Hamilton に連絡したとされる。", "warn": "要約によります。", "src": S(P, 1)},
               "1984": {"h": "オックスフォードへ", "t": "Richard Southwood の招きでオックスフォードに移り、王立協会研究教授になる。寄生者と性の進化の問題は、20年かけて多くの生物学者を説得した仕事だった、と Dawkins は書く。博士課程の学生には Laurence Hurst、Olivia Judson がいる。", "src": S(P, 0, 2)},
               "2000": {"h": "コンゴからの帰国後に", "t": "HIV の起源をポリオワクチンの試験と結びつける仮説のために、コンゴ民主共和国で霊長類の調査をした。帰国後の3月7日に亡くなる。Dawkins は追悼文で、Hamilton をダーウィン以来最も優れたダーウィン主義者の有力な候補と呼んだ。", "warn": "死因(消化管出血に伴う多臓器不全か、マラリアと腸の潰瘍の合併症か)と死亡地(オックスフォードかロンドンか)は、資料によって割れています。", "src": S(P, 0, 2, 5, 9)},
           }}

# =====================================================================================
# George R. Price(1922–1975)
# =====================================================================================
P = "price"
PERSONS.append({"id": P, "name": "George R. Price", "short": "Price", "color": "#607d8b", "group": "動物行動学・進化生物学(英)",
                "bio": "1922年ニューヨーク生まれの物理化学者・科学ジャーナリスト。1967年にロンドンへ移り、UCL の Galton Laboratory で、生物学を独学で始めた。Price 方程式(1970)、Maynard Smith との ESS の論文(1973)。Hamilton と親しかった。1975年ロンドンで没。",
                "bioSrc": S(P, 0, 1)})
STAYS += [
    stay(P, "New York", "newyork", 1922.79, 1940.7, "ニューヨークで生まれる(1922年10月16日)。父は舞台照明の電気技師(1927年に急死)、母は端役の女優。Stuyvesant 高校。", S(P, 1), "確認"),
    stay(P, "Cambridge MA (Harvard)", "cambma", 1940.7, 1943.0, "ハーヴァードに入学(1940)。", S(P, 1), "推測", "シカゴ大学に移った年は資料にない。"),
    stay(P, "Chicago", "chicago", 1943.0, 1946.5, "シカゴ大学で化学の学位(1943、Phi Beta Kappa)。1946年に化学の博士号とする要約もある。", S(P, 1, 0), "推測", "博士号(1946)は要約による。指導教員と博士論文の題は資料にない。マンハッタン計画との関わりは資料で書き方が揃わない。"),
    stay(P, "Cambridge MA (Harvard)", "cambma", 1946.5, 1948.5, "ハーヴァードで化学の講師(1946〜48)。", S(P, 0), "確認"),
    stay(P, "米国(所在地は未確認)", "us", 1948.5, 1961.0, "Argonne 国立研究所の顧問、Bell 研究所(トランジスタの化学)、ミネソタ大学医学部の研究員などを経る。", S(P, 0), "未確認", "要約による。それぞれの年と場所は資料にない。地図の位置は米国の中央に仮置き。"),
    stay(P, "米国(IBM。勤務地は未確認)", "us", 1961.0, 1967.87, "IBM でグラフィック・データ処理のコンサルタント(1961〜67)。", S(P, 0), "確認", "勤務地は資料にない。"),
    stay(P, "London (Galton Lab, UCL)", "london", 1967.87, 1975.02, "1967年11月13日にロンドンへ向かう。1968年9月24日、UCL の Galton Laboratory の Cedric Smith を訪ね、事務所と名誉職を得る。", S(P, 1, 2), "確認", "1975年1月6日にロンドンで亡くなる。"),
]
LIFE += [
    life(P, 1927, "1927年", "父が肺炎で急死する。1931年ごろには父の会社が倒産し、家計は苦しくなった。", S(P, 1)),
    life(P, 1955, "1955年", "超感覚的知覚(ESP)の疑似科学的な主張を批判する論文を Science に書く(1956年にも)。", S(P, 0), "推測", "要約による。"),
    life(P, 1966, "1966年", "甲状腺がんの手術を受け、以後、甲状腺ホルモン剤に頼るようになる。", S(P, 1)),
    life(P, 1970, "1970年", "論文『Selection and covariance』が Nature に掲載される(Price 方程式)。6月6日に宗教的体験をし、新約聖書の熱心な研究者になった。", S(P, 0, 1)),
    life(P, 1974, "1974年12月19日", "Hamilton が Price を Maidenhead 駅まで車で送る。Hamilton は Price を立ち直らせようとしていた。", S(P, 1)),
]
EVENTS += [
    event("e1973logic_conflict", 1973, "1973年", "(論文)", "falmer", ["price", "maynardsmith"], "論文", "Maynard Smith & Price『The Logic of Animal Conflict』(Nature)",
          "角の大きな動物が、なぜ実際の戦いで傷つけ合わないのか。Price が1968年8月に Nature へ送った論文『Antlers, Intraspecific Combat, and Altruism』を Maynard Smith が査読し、それが最初の ESS(進化的に安定な戦略)の契機になった。1973年、二人の共著で発表。",
          S(P, 1) + S("maynardsmith", 1), "確認", "地図の位置は Maynard Smith の所属(サセックス大学)。"),
]
GAME[P] = {"born": 1922, "start": 1922, "end": 1975,
           "jp": {"New York": "ニューヨーク(米)", "Cambridge MA": "ケンブリッジ(米・マサチューセッツ州)", "Chicago": "シカゴ(米・イリノイ州)", "米国": "米国(所在地は未確認)", "London": "ロンドン(英)"},
           "branches": [{"year": 1967, "q": "甲状腺がんの手術の後、医療保険の給付金を手にした。何か大きな発見を目指している。", "opts": [{"id": "us", "t": "アメリカにとどまる"}, {"id": "london", "t": "ロンドンへ渡る"}], "actual": "london",
                         "real": "1967年11月13日、Queen Elizabeth 号でロンドンへ向かった。", "src": S(P, 1, 0), "c": "確認", "note": "『アメリカにとどまる』は演出の選択肢。給付金で渡英したことは要約による。"}],
           "stories": {
               "1922": {"h": "ニューヨークに生まれる", "t": "10月16日、ニューヨークで生まれる。父は舞台照明の電気技師、母は端役の女優だった。", "src": S(P, 1)},
               "1927": {"h": "父の死", "t": "父が肺炎で急死する。1931年ごろには父の会社が倒産し、家計は苦しくなった。のちに Stuyvesant 高校に進む。", "src": S(P, 1)},
               "1940": {"h": "ハーヴァードへ", "t": "ハーヴァードに入学する。", "src": S(P, 1)},
               "1943": {"h": "シカゴ大学で化学の学位", "t": "シカゴ大学で化学の学位を取り、Phi Beta Kappa に選ばれる。", "warn": "シカゴに移った年は資料にありません。博士課程でマンハッタン計画に関わったとする書き方もありますが、経緯は資料で揃いません。", "src": S(P, 1, 0)},
               "1946": {"h": "化学の博士号、ハーヴァードの講師に", "t": "シカゴ大学で化学の博士号を取り(要約による)、ハーヴァードで化学の講師になる(〜1948)。", "warn": "博士号は要約によります。指導教員と博士論文の題は資料にありません。", "src": S(P, 0)},
               "1948": {"h": "研究所を渡り歩く", "t": "ハーヴァードを離れ、Argonne 国立研究所の顧問、Bell 研究所でトランジスタの化学、ミネソタ大学医学部の研究員などを経る。", "warn": "要約によります。それぞれの年と場所は資料にありません。", "src": S(P, 0)},
               "1955": {"h": "ESP 批判を Science に", "t": "超感覚的知覚(ESP)の疑似科学的な主張を批判する論文を、Science に書く(1956年にも)。", "warn": "要約によります。", "src": S(P, 0)},
               "1961": {"h": "IBM のコンサルタント", "t": "IBM で、グラフィック・データ処理のコンサルタントになる(〜1967)。", "src": S(P, 0)},
               "1966": {"h": "甲状腺がん", "t": "甲状腺がんの手術を受け、以後、甲状腺ホルモン剤に頼るようになる。翌1967年の冬には、兄が彼を精神科クリニックに入院させた、と Harman の論文にある。", "src": S(P, 1)},
               "1967": {"h": "ロンドンへ", "t": "11月13日、Queen Elizabeth 号でロンドンへ向かう。Price は何か大きな発見を目指していた、と Harman は書いている。", "src": S(P, 1)},
               "1968": {"h": "Hamilton に手紙、Galton Lab へ", "t": "3月ごろ Hamilton の1964年の論文を読み、別刷りを求めて手紙を書く。8月には、角の大きな動物がなぜ傷つけ合わないかを論じた論文『Antlers, Intraspecific Combat, and Altruism』を Nature に送る。9月24日、Hamilton の指導教員でもあった UCL の Cedric Smith に方程式を持ち込み、90分以内に事務所と名誉職の提示を受けた。", "src": S(P, 1, 2)},
               "1970": {"h": "Price 方程式、そして回心", "t": "『Selection and covariance』が Nature に掲載される。集団遺伝学や統計学の訓練を受けずに考えた共分散の式で、Hamilton はこれで血縁選択の理論を再導出した。この年の6月6日、宗教的体験をして新約聖書の熱心な研究者になり、以後、所持品を貧しい人に与え、ホームレスやアルコール依存の人を支援した。", "warn": "回心の日付は要約によります。", "src": S(P, 0, 1, 4)},
               "1973": {"h": "『動物の闘争の論理』", "t": "John Maynard Smith と共著で、Nature に『The Logic of Animal Conflict』を発表する。1968年の自分の論文を Maynard Smith が査読したことが、最初の ESS の契機になった。のちに Steven Frank は、Price の貢献を、Price 方程式、動物行動へのゲーム理論の応用、Fisher の基本定理の解釈の3つにまとめた。", "src": S(P, 1, 4)},
               "1974": {"h": "Maidenhead 駅まで", "t": "12月19日、Hamilton が Price を Maidenhead 駅まで車で送る。Hamilton は Price の論文をある協会に送って掲載や雇用を頼むなど、立ち直らせようとしていた。", "src": S(P, 1)},
               "1975": {"h": "ロンドンでの死", "t": "1月、ロンドンで自ら命を絶つ(52歳)。追悼式に学界から出席したのは、Hamilton と Maynard Smith だけだった。のちに Price 方程式は、文化進化の理論の統一的な道具としても論じられるようになる(Nettle、El Mouden らの論文)。", "warn": "死亡日は Wikipedia では1月6日で、Harman の論文は日付を明記していません。Price 本人が文化進化の研究者と交流した記録は、資料にありません。", "src": S(P, 0, 1, 5, 6)},
           }}

# =====================================================================================
# John Maynard Smith(1920–2004)
# =====================================================================================
P = "maynardsmith"
PERSONS.append({"id": P, "name": "John Maynard Smith", "short": "Maynard Smith", "color": "#0d47a1", "group": "動物行動学・進化生物学(英)",
                "bio": "1920年生まれ、2004年没のイギリスの理論・数理進化生物学者。ケンブリッジで工学、戦時中は航空機の技術者。戦後 UCL で Haldane のもと動物学(博士号は取らず)。UCL の講師(1952–65)、新設のサセックス大学の生物科学部の初代学部長(1965–85)。Price と ESS、『進化とゲーム理論』(1982)。",
                "bioSrc": S(P, 0, 1, 2)})
STAYS += [
    stay(P, "London", "london", 1920.0, 1928.0, "ロンドンで、外科医 Sidney Maynard Smith の息子として生まれる(1920年1月6日)。", S(P, 0, 1), "推測", "生地を Somerset とする資料(Genome Biology)もあり、食い違う。"),
    stay(P, "Somerset", "somerset", 1928.0, 1933.75, "8歳で父を亡くし、Somerset の祖父母の家で自然史に興味を持つ。", S(P, 0), "未確認", "祖父母の家にいた年は資料にない。父の死(8歳)からの仮置き。"),
    stay(P, "Eton", "eton", 1933.75, 1938.75, "Eton。不幸だったが、数学と進化論という2つの情熱を育て、同窓の Haldane の著作を読む。", S(P, 0, 3), "未確認", "在学の年は資料にない。仮置き。"),
    stay(P, "Cambridge UK", "cambridge_uk", 1938.75, 1942.0, "ケンブリッジの Trinity College で工学(1941年に学位を終える)。", S(P, 0, 1), "推測", "入学年は資料にない。"),
    stay(P, "英国(勤務地は未確認)", "uk", 1942.0, 1947.75, "戦時中、Myles Aircraft で航空機の技術者(1942〜47)。", S(P, 2), "確認", "勤務地は資料にない。地図の位置はイギリスの中央に仮置き。"),
    stay(P, "London (UCL)", "london", 1947.75, 1965.5, "UCL の動物学で学ぶ(1947〜51)。J. B. S. Haldane の大学院生だったが、動物学部で職を得たため博士号は取らなかった。UCL の講師(1952〜65)。", S(P, 0, 2), "確認"),
    stay(P, "Brighton (Sussex)", "falmer", 1965.5, 2004.3, "新設のサセックス大学の生物科学部の初代学部長(1965〜85)。退職後も研究を続け、Lewes の自宅で亡くなる(2004年4月19日)。", S(P, 0, 2), "確認",
         "地図の位置はサセックス大学。死因は中皮腫とも肺がんとも書かれ、食い違う。"),
]
LIFE += [
    life(P, 1941, "1941年", "ケンブリッジで工学の学位を終える。", S(P, 0)),
    life(P, 1952, "1952年", "UCL の動物学の講師に(〜1965)。", S(P, 2)),
    life(P, 1956, "1956年", "1930年代末に入った英国共産党を、ハンガリー動乱の後に離れる。", S(P, 0)),
    life(P, 1957, "1957年", "Haldane がインドへ移る。それまで同僚だった。", S(P, 0, 1)),
    life(P, 1977, "1977年", "王立協会のフェローに選ばれる。", S(P, 0)),
    life(P, 1978, "1978年", "『The Evolution of Sex』で『性の費用』を整理する。", S(P, 0)),
    life(P, 1982, "1982年", "『Evolution and the Theory of Games』。", S(P, 0, 8)),
    life(P, 1985, "1985年", "サセックス大学の学部長を退く。退職後も研究を続ける。", S(P, 2)),
    life(P, 1995, "1995年", "Szathmáry と『The Major Transitions in Evolution』。", S(P, 0)),
    life(P, 2003, "2003年", "Harper と『Animal Signals』。インタビューで、Haldane の大学院生だったころに Turing に会った話をする。", S(P, 0, 7)),
    life(P, 2004, "2004年4月19日", "Lewes の自宅で亡くなる。", S(P, 0, 3)),
]
GAME[P] = {"born": 1920, "start": 1920, "end": 2004,
           "jp": {"London": "ロンドン(英)", "Somerset": "サマセット(英)", "Eton": "イートン(英)", "Cambridge UK": "ケンブリッジ(英)", "英国": "英国(勤務地は未確認)", "Brighton": "ブライトン近郊(英、サセックス大学)"},
           "branches": [{"year": 1947, "q": "戦時中は航空機の技術者として働いてきた。戦争が終わった。", "opts": [{"id": "eng", "t": "航空機の技術者を続ける"}, {"id": "bio", "t": "UCL で Haldane のもと、生物学を学び直す"}], "actual": "bio",
                         "real": "航空機を『うるさくて古くさい』と考えて生物学に転じ、UCL の動物学で学んだ(1947〜51)。", "src": S(P, 0, 2), "c": "確認", "note": "『技術者を続ける』は演出の選択肢。"}],
           "stories": {
               "1920": {"h": "ロンドンに生まれる", "t": "1月6日、外科医 Sidney Maynard Smith の息子として、ロンドンに生まれる。", "warn": "生地を Somerset とする資料もあり、食い違います。", "src": S(P, 0, 1, 10)},
               "1928": {"h": "父の死、Somerset で自然史", "t": "8歳で父を亡くす。Somerset の祖父母の家で、自然史に興味を持った。", "warn": "祖父母の家にいた年は資料にありません(仮置き)。", "src": S(P, 0)},
               "1933": {"h": "Eton で、数学と進化論", "t": "Eton では不幸だったが、そこで数学と進化論という2つの情熱を育てた。学校に正式な理科教育が乏しく、独学で学び、同窓の J. B. S. Haldane の著作を読んだ。Haldane の『Possible Worlds』(1930)が人生を変えたと回想している。", "warn": "Eton にいた年は資料にありません(仮置き)。", "src": S(P, 0, 3)},
               "1938": {"h": "ケンブリッジで工学", "t": "ケンブリッジの Trinity College で工学を学び始める。1930年代末には英国共産党に入党した。", "warn": "入学年は資料にありません(仮置き)。", "src": S(P, 0, 1)},
               "1941": {"h": "工学の学位", "t": "ケンブリッジで工学の学位を終える。", "src": S(P, 0)},
               "1942": {"h": "航空機の技術者", "t": "Myles Aircraft で航空機の技術者として働く(〜1947)。", "warn": "勤務地は資料にありません。", "src": S(P, 2)},
               "1947": {"h": "UCL で、Haldane のもとへ", "t": "航空機を『うるさくて古くさい』と考えて生物学に転じ、UCL で動物学を学ぶ。Haldane を『Prof』と呼び、生涯の英雄とした。大学院生のころ、Alan Turing にも会っている。", "src": S(P, 0, 2, 7)},
               "1952": {"h": "UCL の講師に、そして博士号は取らずに", "t": "UCL の動物学部で講師の職を得る。このため、Haldane の大学院生だったが博士号は取らなかった。ショウジョウバエの遺伝学、老化、鳥の飛行の力学、Turing の理論を使った模様形成などを研究した。", "warn": "Wikipedia は Haldane を博士課程の指導者としていますが、学位は取っていないので、Charlesworth の追悼と食い違います。", "src": S(P, 0, 1, 2)},
               "1956": {"h": "共産党を離れる", "t": "ハンガリー動乱の後、英国共産党を離れる。", "src": S(P, 0)},
               "1957": {"h": "Haldane、インドへ", "t": "同僚だった Haldane がインドへ移る。", "src": S(P, 0, 1)},
               "1964": {"h": "群選択と、血縁選択", "t": "1962年の Wynne-Edwards の議論を数学的に検討し、群が遺伝的に均一でなければ群選択は効かないとして、『面白いが誤り』と判断した。Lack に呼ばれ、オックスフォードで Lack、Tinbergen、Cain と夜に話し合った席で、kin selection という語が生まれたと語っている。この年3月、Nature に『Group Selection and Kin Selection』を出す。Hamilton の論文の査読者でもあり、二人の摩擦が始まった。", "warn": "Lack・Tinbergen との会合の年は資料にありません。", "src": S(P, 1, 6)},
               "1965": {"h": "サセックス大学の初代学部長", "t": "新設のサセックス大学で、生物科学部の初代学部長として学部を作る(〜1985)。", "src": S(P, 0, 2)},
               "1973": {"h": "進化的に安定な戦略(ESS)", "t": "George Price の言葉による議論にもとづいて、進化的に安定な戦略を定式化し、Price と共著で『The Logic of Animal Conflict』を Nature に出す。", "src": S(P, 0, 1)},
               "1975": {"h": "Price の葬儀", "t": "George Price がロンドンで亡くなり、葬儀に学界から出席したのは、Maynard Smith と Hamilton だけだった。", "src": S("price", 1) + S(P, 1)},
               "1977": {"h": "王立協会のフェローに", "t": "王立協会のフェローに選ばれる。Charlesworth の追悼は、Fisher 派と Haldane 派の対立が、選出が遅れた理由だと書いている。", "src": S(P, 0)},
               "1978": {"h": "『性の進化』", "t": "『The Evolution of Sex』で、『性の費用』の問題を整理する。", "src": S(P, 0)},
               "1982": {"h": "『進化とゲーム理論』", "t": "『Evolution and the Theory of Games』を出す。", "src": S(P, 0, 8)},
               "1985": {"h": "学部長を退く", "t": "サセックス大学の学部長を退く。退職後も研究を続けた。博士課程の学生には Sean Nee、Andrew Pomiankowski が挙がる。", "src": S(P, 1, 2)},
               "1995": {"h": "『進化の大転換』", "t": "Eörs Szathmáry と『The Major Transitions in Evolution』を出す。", "src": S(P, 0)},
               "2003": {"h": "『Animal Signals』、Turing の思い出", "t": "Harper と『Animal Signals』を出す。インタビューでは、Haldane の大学院生だったころに Turing に会った話をしている。のちに本人は、Hamilton との関係を『ひどい誤解』と呼び、kin selection は『essentially Bill Hamilton's』で、自分は普及に貢献しただけだと述べている。", "src": S(P, 0, 1, 7)},
               "2004": {"h": "Lewes で亡くなる", "t": "4月19日、Lewes の自宅で亡くなる。Haldane の科学の進め方を、本人は『抽象と個別の組み合わせ』と表現していた。", "warn": "死因は中皮腫とも肺がんとも書かれ、食い違います。文化や人間の進化についての本人の発言は、資料では確認できていません。", "src": S(P, 0, 3)},
           }}

# =====================================================================================
# 青木健一(生年は資料にない)
# =====================================================================================
P = "aoki"
SOURCES.update({
    "aoki_kk": {"t": "KAKEN 研究者情報: 青木 健一(東京大学 理学部 助教授 1989年度〜 → 教授 1997年度〜 → 名誉教授 2012年度 → 明治大学 客員教授 2013年度・教授 2014年度)", "u": "https://nrid.nii.ac.jp/ja/nrid/1000030150056"},
    "aoki_p87": {"t": "Aoki & Feldman (1987) 'Toward a theory for the evolution of cultural communication' PNAS 84: 7164-7168 — Europe PMC(著者の所属欄: 国立遺伝学研究所)", "u": "https://europepmc.org/article/MED/3478689"},
    "aoki_p91": {"t": "Aoki & Feldman (1991) 'Recessive hereditary deafness, assortative mating, and persistence of a sign language' Theor. Popul. Biol. 39: 358-372 — Europe PMC(著者の所属欄: 東京大学 理学部 人類学教室)", "u": "https://europepmc.org/article/MED/1896949"},
    "aoki_p97": {"t": "Aoki & Feldman (1997) 'A gene-culture coevolutionary model for brother-sister mating' PNAS 94: 13046-13050 — Europe PMC(著者の所属欄: 東京大学 生物科学)", "u": "https://europepmc.org/article/MED/9371797"},
    "aoki_p14": {"t": "Aoki & Feldman (2014) 'Evolution of learning strategies in temporally and spatially variable environments: a review of theory' Theor. Popul. Biol. 91: 3-19 — Europe PMC(著者の所属欄: 明治大学)", "u": "https://europepmc.org/article/MED/24211681"},
})
AK, A87, A91, A97, A14 = ["aoki_kk"], ["aoki_p87"], ["aoki_p91"], ["aoki_p97"], ["aoki_p14"]
PERSONS.append({"id": P, "name": "青木健一 (Kenichi Aoki)", "short": "青木健一", "color": "#4e6e58", "group": "日本・数理生物系",
                "bio": "理論集団遺伝学の出身で、文化進化の数理理論を研究してきた。1987〜89年の論文の所属は国立遺伝学研究所、KAKENでは1989年度から東京大学 理学部の助教授、1997年度から教授、2012年度に名誉教授、2013年度から明治大学。Marcus Feldmanと、文化的コミュニケーションの進化(1987)、きょうだい婚の遺伝子・文化共進化(1997)、学習戦略の進化の総説(2014)など。生年・学位などの経歴は、一次資料では確認できていない。",
                "bioSrc": AK})
STAYS += [
    stay(P, "Mishima", "mishima", 1987.0, 1989.0, "国立遺伝学研究所(静岡県三島、1987年・1989年の論文の所属欄)。", A87, "推測", "所属の年は論文の所属欄から。着任・離任の年は資料にない。所在地(三島)は研究所の所在地。"),
    stay(P, "Tokyo", "tokyo", 1989.0, 2013.0, "東京大学 理学部 人類学教室の助教授(KAKENでは1989年度〜)、のち大学院理学系研究科の教授(1997年度〜)。1991年の論文の所属は理学部、1997年は生物科学。2012年度に名誉教授。", AK + A91 + A97, "確認", "KAKENは年度単位の記録。月は不明。"),
    stay(P, "Tokyo (明治大学)", "tokyo", 2013.0, NOW, "明治大学(KAKENでは、2013年度から客員教授、2014年度に研究知財戦略センターの教授)。", AK + A14, "確認", "KAKENは年度単位の記録。月は不明。"),
]
GAME[P] = {"born": 1952, "bornEst": True, "bornNote": "生年は一次資料で確認できていない。論文の年からの概算", "start": 1987, "end": 2014,
           "jp": {"Mishima": "三島(静岡県)", "Tokyo": "東京", "Tokyo (明治大学)": "東京(明治大学)"},
           "branches": [],
           "stories": {
               "1987": {"h": "文化的コミュニケーションの進化", "t": "Marcus Feldman と、『Toward a theory for the evolution of cultural communication: coevolution of signal transmission and reception』を PNAS に出す。著者の所属は国立遺伝学研究所。", "warn": "所属は論文の所属欄から。それ以前の経歴は、資料にありません。", "src": A87},
               "1989": {"h": "東京大学の助教授に", "t": "東京大学 理学部の助教授になる(KAKENの所属履歴は1989年度から)。この年、Feldman と『Pleiotropy and preadaptation in the evolution of human language capacity』(所属欄は国立遺伝学研究所)も出す。", "warn": "KAKENは年度単位の記録です。月は不明です。", "src": AK + ["aoki_p87"]},
               "1991": {"h": "手話の文化伝達", "t": "Feldman と、『Recessive hereditary deafness, assortative mating, and persistence of a sign language』を出す。劣性遺伝の聴覚障害と、同類婚が、手話の存続にどうかかわるかを扱う。著者の所属は東京大学 理学部 人類学教室。", "warn": "内容は論文の題の範囲で書いています。", "src": A91},
               "1997": {"h": "きょうだい婚の回避", "t": "Feldman と、『A gene-culture coevolutionary model for brother-sister mating』を PNAS に出す。この年度から、東京大学の教授(KAKEN)。著者の所属は生物科学。", "warn": "KAKENは年度単位の記録です。", "src": A97 + AK},
               "2012": {"h": "名誉教授に", "t": "東京大学の名誉教授になる(KAKENの所属履歴は2012年度)。", "warn": "KAKENは年度単位の記録です。", "src": AK},
               "2014": {"h": "明治大学で、学習戦略の総説", "t": "Feldman と、『Evolution of learning strategies in temporally and spatially variable environments: a review of theory』を Theoretical Population Biology に出す。著者の所属は明治大学。KAKENでは2013年度に明治大学の客員教授、2014年度に教授。", "warn": "内容は論文の題の範囲で書いています。", "src": A14 + AK},
           }}

# =====================================================================================
# 高田壮則(生年は資料にない)
# =====================================================================================
P = "takada"
PERSONS.append({"id": P, "name": "高田壮則 (Takenori Takada)", "short": "高田壮則", "color": "#689f38", "group": "日本・数理生物系",
                "bio": "数理生態学。植物の生活史の進化と個体群動態を、推移行列モデルで研究。京都大学 理学研究科 生物物理学専攻(1986年に退学、理学博士)、北海道東海大学 国際文化学部の講師(1988)・教授(1999)、2005年から北海道大学 地球環境科学研究院の教授。関元秀の北大でのポスドク時代の共著者。",
                "bioSrc": S(P, 0, 1, 2)})
STAYS += [
    stay(P, "Kyoto", "kyoto", 1979.25, 1988.25, "京都大学。1986年に大学院 理学研究科 生物物理学専攻を退学(満期退学と推測)。学位は京都大学の理学博士。", S(P, 0, 2), "推測",
         "researchmap の学歴欄に1979年と1984年の項目があるが、中身は読めなかった。在籍の始まりと、1986〜88年の所在は資料にない。指導教員も未確認(寺本英らの研究室の系譜という推測が資料にある)。"),
    stay(P, "北海道東海大学(キャンパスは未確認)", "sapporo_tokai", 1988.25, 2005.25, "北海道東海大学 国際文化学部の講師(1988)、教授(1999)。", S(P, 0, 2), "確認", "キャンパスの所在地は資料にない。地図は札幌に仮置き。"),
    stay(P, "Sapporo", "sapporo", 2005.25, NOW, "北海道大学 大学院地球環境科学研究科(研究院)の教授(2005〜)。", S(P, 0, 2), "確認"),
]
LIFE += [
    life(P, 1992, "1992年", "密度依存の推移行列モデルで、突然変異型が集団に侵入できる条件を求め、Mathematical Biosciences に出す。科研費『多年生植物の生活史戦略の進化』(1992〜93年)。", S(P, 3, 5)),
    life(P, 1999, "1999年", "北海道東海大学の教授に。", S(P, 0)),
]
EVENTS += [
    event("e2014seki_takada", 2014, "2014年", "Sapporo", "sapporo", ["takada", "seki"], "論文", "Seki, Yoshida & Takada — 最適な葉の寿命(J Math Biol)",
          "北大の研究員だった関元秀と、高田壮則・吉田の共著。炭素収支の観点から最適な葉の寿命を計算する一般的な方法を扱った。樹木は、葉が純炭素獲得の最大化に貢献しなくなった時点で葉を落とすと予想される、という問題設定。",
          S(P, 5, 6, 7), "確認", "吉田のフルネームは資料で未確認。高田が関の受入れ研究者だったかは明記されていない。"),
]
GAME[P] = {"born": 1957, "bornEst": True, "bornNote": "生年は資料にない。researchmap の1979年の学歴項目が学部卒業なら1950年代後半生まれ、という資料の推測による概算", "start": 1986, "end": 2014,
           "jp": {"Kyoto": "京都", "北海道東海大学": "北海道東海大学(キャンパスは未確認)", "Sapporo": "札幌(北海道)"},
           "branches": [{"year": 2005, "q": "北海道東海大学の国際文化学部で、数理生態学を17年研究してきた。次は?", "opts": [{"id": "stay", "t": "北海道東海大学に残る"}, {"id": "hokudai", "t": "北海道大学 地球環境科学研究科の教授になる"}], "actual": "hokudai",
                         "real": "2005年、北海道大学 大学院地球環境科学研究科(研究院)の教授になった。", "src": S(P, 0, 2), "c": "確認", "note": "『残る』は演出の選択肢。"}],
           "stories": {
               "1986": {"h": "京都大学の大学院を退学", "t": "京都大学 大学院理学研究科の生物物理学専攻を退学する。いわゆる満期退学で、のちに京都大学の理学博士の学位を取ったと思われる。", "warn": "生年は資料にありません(年齢の表示は概算)。満期退学と学位の経緯は推測です。指導教員は未確認で、京大の生物物理学教室の数理生態学の研究室(寺本英ら)の系譜にいる可能性は、資料の筆者の推測です。", "src": S(P, 0, 2)},
               "1988": {"h": "国際文化学部で、数理生態学", "t": "北海道東海大学 国際文化学部の講師になる。文系の学部で、長く数理生態学を研究する、珍しい経歴になる。", "warn": "1986〜88年の所在と、キャンパスの所在地は資料にありません。", "src": S(P, 0, 2)},
               "1992": {"h": "侵入条件の定理", "t": "密度依存の推移行列モデルで、突然変異型が集団に侵入できる条件を求め、Mathematical Biosciences に出す。多年生植物の生活史戦略(繁殖の頻度、種子繁殖と栄養繁殖への資源の配分)の科研費の研究(〜1993年)。", "src": S(P, 3, 5)},
               "1999": {"h": "教授に", "t": "北海道東海大学の教授になる。", "src": S(P, 0)},
               "2005": {"h": "北海道大学へ", "t": "北海道大学 大学院地球環境科学研究科(研究院)の教授になる。研究室の分野は数理生物学で、推移行列モデル、競争系モデル、ゲーム理論を道具にする。のちに植物の行列データベース COMPADRE から約4000の個体群行列を集め、種をまたいで比べる研究も行った。", "warn": "COMPADRE の研究の年は資料に書かれていません。", "src": S(P, 1, 2, 4)},
               "2014": {"h": "関元秀と、葉の寿命", "t": "研究員の関元秀、吉田と、炭素収支から最適な葉の寿命を計算する方法の論文を J Math Biol に出す。関は、青木健一・井原泰雄の文化伝達のモデルから、生活史や植物の数理へ移っていく途中だった。", "warn": "『途中だった』は資料の筆者の見立てです。高田が関の受入れ研究者だったかは明記されていません。", "src": S(P, 5, 6, 7)},
           }}

# =====================================================================================
# 山崎剛史(1974–)
# =====================================================================================
P = "yamasaki"
PERSONS.append({"id": P, "name": "山崎剛史 (Takeshi Yamasaki)", "short": "山崎剛史", "color": "#00695c", "group": "鳥類学",
                "bio": "1974年、高知県南国市生まれ。鳥類の分類学と進化学。京都大学で博士(理学、2004)、同年から山階鳥類研究所(千葉県我孫子市)の研究員。島での種分化や適応放散、カレドニアガラスの嘴の形の研究。小林豊と、島の鳥の適応放散の数理モデルを共同研究。",
                "bioSrc": S(P, 0, 2, 3)})
STAYS += [
    stay(P, "Nankoku", "nankoku", 1974.75, 1999.0, "高知県南国市に生まれる(1974年10月3日)。", S(P, 0), "推測", "出身地は確認。大学入学までの居住と、京都に移った年は資料にない。"),
    stay(P, "Kyoto", "kyoto", 1999.0, 2004.25, "京都大学 理学研究科 生物科学。修士(理学)、博士後期課程を2004年3月に修了し博士(理学)。", S(P, 0, 2), "推測", "京大に在籍した年の始まりは資料にない。指導教員と研究室も未確認。"),
    stay(P, "Abiko (山階鳥類研究所)", "abiko", 2004.25, NOW, "山階鳥類研究所の研究員(2004〜)。鳥類標本の管理が本務。自然誌研究室の室長(KAKEN では2018〜2019年度)を経て、再び研究員。", S(P, 0, 3), "確認"),
]
LIFE += [
    life(P, 2009, "2009年", "若手研究(B)『先島諸島の鳥類を用いた「島の規則」成立メカニズムの解明』(2009〜2011年)。", S(P, 6)),
    life(P, 2010, "2010年", "『カラスの自然史』(北海道大学出版会、樋口広芳・黒沢令子 編)で『カラスの種分化と地理的変異』の章を書く。", S(P, 1)),
    life(P, 2016, "2016年", "Matsui ら(2016, Sci Rep)『Adaptive bill morphology for enhanced tool manipulation in New Caledonian crows』の共著者に。", S(P, 9, 10)),
    life(P, 2018, "2018年", "基盤研究(C)『島の鳥の適応放散はなぜ起きるか―数理モデルと幾何学的形態測定学によるアプローチ』(2018〜2021年)。自然誌研究室の室長(2018〜2019年度)。", S(P, 4, 5, 3), "確認", "資料ではこの研究を『小林豊さんとの共同研究』としているが、科研費の分担者は島田将喜と荻原直道で、小林の関わり方は推測。"),
    life(P, 2020, "2020年", "亀谷辰朗と、世界の鳥類の目・科の新しい和名リストを『山階鳥類学雑誌』に(〜2023年)。", S(P, 13, 14)),
]
EVENTS += [
    event("e2012biomimetics", 2012, "2012年", "(研究プロジェクト)", "sapporo", ["yamasaki", "haseyama"], "共同研究", "新学術領域『生物規範工学(バイオミメティクス)』の計画研究",
          "山崎剛史と長谷山美紀は、新学術領域の同じ計画研究(24120002)の研究分担者だった(上田恵介、松原始、溝口理一郎らも)。山崎は鳥の標本を工学研究に提供・解析し、長谷山は画像検索とデータベースを担当したと思われる。",
          S(P, 8) + S("haseyama", 7), "推測", "年は KAKEN の報告書(2012年度の実績報告)の URL によるもので、領域の期間そのものは資料に書かれていない。長谷山の担当は資料の推測。地図の位置は長谷山の所属(北大)。"),
    event("e2022yamasaki_kobayashi", 2022, "2022年", "(研究プロジェクト)", "abiko", ["yamasaki", "kobayashi"], "共同研究", "適応放散のメカニズム — 分散力の進化的変化",
          "山崎の科研費『適応放散のメカニズムを解明する―分散力の進化的変化に注目して』(2022〜2025年)は、KAKEN の小林豊のページにも載っている。高い海上分散力を持つはずの鳥類が、なぜ海洋島で多数の種に分化できるのか、という問いの続き。",
          S(P, 7, 3), "確認", "小林が数理モデルの担当として加わっていると思われる、というのは資料の推測。"),
]
GAME[P] = {"born": 1974, "start": 1974, "end": 2022,
           "jp": {"Nankoku": "南国市(高知県)", "Kyoto": "京都", "Abiko": "我孫子(千葉県、山階鳥類研究所)"},
           "branches": [{"year": 2004, "q": "京都大学で博士号を取った。次は?", "opts": [{"id": "univ", "t": "大学に残って研究を続ける"}, {"id": "yamashina", "t": "山階鳥類研究所の研究員になる"}], "actual": "yamashina",
                         "real": "2004年から山階鳥類研究所の研究員。研究所の鳥類標本の管理を本務としながら、島での種分化や適応放散を研究した。", "src": S(P, 0), "c": "確認", "note": "『大学に残る』は演出の選択肢。"}],
           "stories": {
               "1974": {"h": "高知県南国市に生まれる", "t": "10月3日、高知県南国市に生まれる。", "src": S(P, 0)},
               "1999": {"h": "京都大学の大学院で(年は不明)", "t": "京都大学 理学研究科の生物科学で学ぶ(修士・博士)。同じ年に同じ専攻で博士号を取ることになる小林豊とは、大学院の同期か、同じ時期に在籍していた可能性がある。", "warn": "京大で学び始めた年は資料にありません(仮置き)。指導教員と研究室は未確認です。小林との関係は推測です。", "src": S(P, 2, 7)},
               "2004": {"h": "山階鳥類研究所へ", "t": "3月に京都大学の博士後期課程を修了して博士(理学)を取り、同じ年に山階鳥類研究所(千葉県我孫子市)の研究員になる。専門は分類学で、主な仕事は研究所の鳥類標本の管理。", "src": S(P, 0, 2)},
               "2009": {"h": "『島の規則』", "t": "若手研究『先島諸島の鳥類を用いた「島の規則」成立メカニズムの解明』を始める(〜2011年)。島の規則とは、島で体のサイズが変わる傾向のこと。ハシブトガラスが、この規則に従う種の例として挙げられている。", "src": S(P, 6)},
               "2010": {"h": "『カラスの自然史』", "t": "樋口広芳・黒沢令子 編『カラスの自然史』(北海道大学出版会)で、『カラスの種分化と地理的変異』の章を書く。", "src": S(P, 1)},
               "2012": {"h": "鳥から何を学ぶか — バイオミメティクス", "t": "新学術領域『生物規範工学』の計画研究で、鳥の標本を工学研究に提供・解析する役割を担う。羽ばたき翼、柔らかい翼、飛行の起源などで、ロボット工学者の田中博人、中田敏是と共著論文がある。同じ計画研究の分担者には、北大の情報科学の長谷山美紀もいた。", "warn": "年は KAKEN の報告書(2012年度)によるもので、山崎の参加期間は資料に書かれていません。", "src": S(P, 8, 12)},
               "2016": {"h": "カレドニアガラスの嘴", "t": "Matsui、Hunt、Gray、伊澤栄一らとの共著で、カレドニアガラスの独特な嘴は、少なくともある程度、道具を扱うために適応している、と Sci Rep に出す。道具が早い段階で高度化するには、操作能力を高める形態との共進化が必要だったのかもしれない。共著者の Hunt と Gray は、カレドニアガラスの道具の『多様化と累積的進化』を論じた研究者でもある。", "warn": "山崎の役割(標本の提供か、形態の比較か)は確認されていません。", "src": S(P, 9, 10, 11)},
               "2018": {"h": "島の鳥は、なぜ適応放散するのか", "t": "自然誌研究室の室長になる(〜2019年度)。研究室の名の『自然誌』は Natural history の訳で、『鳥の博物学研究室』だと本人は説明する。科研費『島の鳥の適応放散はなぜ起きるか』(〜2021年)では、適応放散が起きる条件のもとでは、自然淘汰が分散能力を速やかに低下させる方向に働くことを、シミュレーションで示した。", "warn": "資料はこの研究を小林豊との共同研究としていますが、科研費の分担者は島田将喜と荻原直道で、小林の関わり方は推測です。", "src": S(P, 4, 5, 0, 3)},
               "2020": {"h": "世界の鳥の和名", "t": "亀谷辰朗と、世界の鳥類の目・科や種の新しい和名リストを、最新の分類体系に合わせて作り、『山階鳥類学雑誌』に出す(〜2023年)。", "src": S(P, 13, 14)},
               "2022": {"h": "分散力の進化、小林豊と", "t": "後継の科研費『適応放散のメカニズムを解明する―分散力の進化的変化に注目して』(〜2025年)を始める。この課題は、KAKEN の小林豊(数理モデル)のページにも載っている。", "warn": "小林が数理モデルの担当として加わっているというのは推測です。", "src": S(P, 7, 3)},
           }}

# =====================================================================================
# 長谷山美紀(生年は資料にない)
# =====================================================================================
P = "haseyama"
PERSONS.append({"id": P, "name": "長谷山美紀 (Miki Haseyama)", "short": "長谷山美紀", "color": "#d81b60", "group": "情報科学",
                "bio": "北海道大学 大学院情報科学研究院の教授。画像・映像・音響のマルチメディア信号処理と AI。北海道大学で電子工学の学士(1986)・修士(1988)・博士(1993)。応用電気研究所の助手、工学部の助教授を経て、2006年から情報科学研究科の教授。北大の副学長、情報科学院長、D-RED の拠点長。",
                "bioSrc": S(P, 3, 4, 0)})
STAYS += [
    stay(P, "Sapporo", "sapporo", 1982.25, NOW, "北海道大学。電子工学の学士(1986)・修士(1988)・博士(1993)。応用電気研究所(現 電子科学研究所)の助手、工学部・工学研究科の助教授(1994〜2004)、情報科学研究科の助教授(2004〜06)、教授(2006〜)。", S(P, 3, 4), "推測",
         "入学年は資料にない(学士1986年から逆算した仮置き)。"),
    stay(P, "Seattle", "seattle", 1995.75, 1996.55, "University of Washington の客員准教授(1995年10月〜1996年7月)。", S(P, 3), "未確認",
         "研究室の英語ページの別版では『Washington University, USA』(1995年10月〜1997年3月)となっており、セントルイスのワシントン大学とシアトルのワシントン大学のどちらか判断できない。地図はシアトルに置いた。", visit=True),
]
LIFE += [
    life(P, 1986, "1986年", "北海道大学で電子工学の学士。", S(P, 4)),
    life(P, 1988, "1988年", "北海道大学で電子工学の修士。", S(P, 4)),
    life(P, 1989, "1989年8月", "北海道大学 応用電気研究所(現 電子科学研究所)の助手に(Google Scholar の経歴)。", S(P, 3), "推測", "助手の開始は、KAKEN では1991年、研究室ページの別版では1992年4月で、資料が食い違う。"),
    life(P, 1993, "1993年", "北海道大学で工学博士。", S(P, 4)),
    life(P, 1994, "1994年1月", "北大 工学部・工学研究科の助教授に(〜2004年3月)。", S(P, 3)),
    life(P, 2004, "2004年4月", "北大 情報科学研究科の助教授に。", S(P, 3)),
    life(P, 2006, "2006年4月", "北大 情報科学研究科の教授に。", S(P, 3)),
    life(P, 2017, "2017年", "基盤研究(B)『次世代高精度検索を実現するスーパーマルチモーダル人間情報解析基盤』(2017〜2021年)。", S(P, 6)),
    life(P, 2021, "2021年", "北大の情報科学院長。", S(P, 9)),
    life(P, 2026, "2026年", "北大 情報科学研究院の教授と、データ駆動型融合研究創発拠点(D-RED)の拠点長を兼ねる。", S(P, 11)),
]
GAME[P] = {"born": 1964, "bornEst": True, "bornNote": "生年は資料にない。学士(1986)を取る年齢からの概算。資料は1960年代前半生まれと推測している", "start": 1986, "end": 2026,
           "jp": {"Sapporo": "札幌(北海道)", "Seattle": "シアトル(米・ワシントン州)"},
           "branches": [{"year": 1995, "q": "北大の工学部で助教授になって2年。海外で研究する?", "opts": [{"id": "stay", "t": "札幌で研究を続ける"}, {"id": "us", "t": "アメリカで客員准教授になる"}], "actual": "us",
                         "real": "1995年10月から、アメリカのワシントン大学で客員准教授を務めた。", "src": S(P, 3, 1), "c": "確認", "note": "『札幌で続ける』は演出の選択肢。留学先がシアトルのワシントン大学か、セントルイスのワシントン大学かは資料が食い違う。"}],
           "stories": {
               "1986": {"h": "北海道大学で電子工学", "t": "北海道大学で電子工学の学士を取る。学部から博士まで、すべて北海道大学で学ぶことになる。", "warn": "生年は資料にありません。年齢の表示は、学士(1986)を取る年齢からの概算です。指導教員も資料にありません。", "src": S(P, 4)},
               "1988": {"h": "修士", "t": "北海道大学で電子工学の修士を取る。", "src": S(P, 4)},
               "1989": {"h": "応用電気研究所の助手に", "t": "北海道大学の応用電気研究所(現在の電子科学研究所)の助手になる(Google Scholar の経歴)。", "warn": "助手の開始は、KAKEN では1991年、研究室ページの別版では1992年4月で、資料が食い違います。", "src": S(P, 3, 5, 1)},
               "1993": {"h": "工学博士", "t": "北海道大学で工学博士の学位を取る。", "src": S(P, 4)},
               "1994": {"h": "工学部の助教授に", "t": "北大 工学部・工学研究科の助教授になる(〜2004年)。", "src": S(P, 3)},
               "1995": {"h": "アメリカで客員准教授", "t": "アメリカのワシントン大学で客員准教授を務める。", "warn": "Google Scholar の経歴では University of Washington(1995年10月〜1996年7月)、研究室の英語ページの別版では Washington University(1995年10月〜1997年3月)となっており、どちらが正しいか判断できていません。", "src": S(P, 3, 1)},
               "2004": {"h": "情報科学研究科へ", "t": "北大に新しくできた情報科学研究科の助教授になる。", "warn": "『新しくできた』の部分は資料にありません。資料にあるのは、2004年4月に情報科学研究科の助教授になったことです。", "src": S(P, 3)},
               "2006": {"h": "教授に、連想型の画像検索", "t": "情報科学研究科の教授になる。研究室(メディアダイナミクス研究室)は、画像・映像処理、音響、音楽、知識発見を扱う。連想型の画像検索システム『Image Vortex』を作って CEATEC JAPAN に出展し、のちに商用化された。", "warn": "Image Vortex の年は資料にありません。", "src": S(P, 3, 4, 10)},
               "2012": {"h": "生物規範工学の分担者に", "t": "新学術領域『生物規範工学(バイオミメティクス)』の計画研究で、上田恵介、松原始、溝口理一郎、山階鳥類研究所の山崎剛史らとともに研究分担者になる。KAKEN の研究分野に『文化財科学・博物館学』が含まれるのも、こうした標本や自然史資料の画像を扱う共同研究によると思われる。", "warn": "年は KAKEN の報告書(2012年度)によります。担当(画像検索とデータベース)と研究分野の理由は資料の推測です。", "src": S(P, 7, 5)},
               "2017": {"h": "スーパーマルチモーダル", "t": "基盤研究(B)『次世代高精度検索を実現するスーパーマルチモーダル人間情報解析基盤』を始める(〜2021年)。センサーデータからユーザーの興味を推定する技術。", "src": S(P, 6)},
               "2021": {"h": "情報科学院長", "t": "北大の情報科学院長を務める。北大の副学長も務めてきた。日経の記事によれば、『応用されて初めて研究の意義がある』という考えで、インフラ設備の維持管理や胃がんのリスク判定に役立つ AI を開発してきた。", "warn": "副学長の年は資料にありません。", "src": S(P, 9, 8)},
               "2026": {"h": "D-RED の拠点長", "t": "情報科学研究院の教授と、データ駆動型融合研究創発拠点(D-RED)の拠点長を兼ねる。研究室は、土木工学、材料科学、医学、脳科学との融合研究を掲げている。", "warn": "文化進化や社会学習の研究とのつながりは、資料では確認されていません。", "src": S(P, 11, 0)},
           }}

# =====================================================================================
# 西田利貞(1941–2011)。タブにリンクがないので、出典はタブそのもの。
# =====================================================================================
P = "nishida"
SOURCES.update({
    "nis_kk": {"t": "KAKEN 研究者情報: 西田 利貞(東京大学 理学部 助教授 1987年度 → 京都大学 理学部・大学院理学研究科 教授 1988〜2003年度 → 日本モンキーセンター 所長 2004〜2010年度)", "u": "https://nrid.nii.ac.jp/ja/nrid/1000040011647"},
    "nis_p72": {"t": "Nishida (1972) 'Preliminary information of the pygmy chimpanzees (Pan paniscus) of the Congo basin' Primates 13: 415-425 — Europe PMC(著者の所属欄: 東京大学 理学部 人類学教室)", "u": "https://europepmc.org/article/MED/27520646"},
    "nis_p00": {"t": "Nakamura, McGrew, Marchant & Nishida (2000) 'Social scratch: Another custom in wild chimpanzees?' Primates 41: 237-248 — Europe PMC(著者の所属欄: 京都大学 大学院理学研究科 動物学教室)", "u": "https://europepmc.org/article/MED/30545176"},
    "nis_p03": {"t": "Nishida & Wallauer (2003) 'Leaf-pile pulling: an unusual play pattern in wild chimpanzees' Am. J. Primatology 60: 167-173 — Europe PMC(著者の所属欄: 京都大学 大学院理学研究科)", "u": "https://europepmc.org/article/MED/12910468"},
    "nis_p09": {"t": "Nishida & Inaba (2009) 'Pirouettes: the rotational play of wild chimpanzees' Primates 50: 333-341 — Europe PMC(著者の所属欄: 日本モンキーセンター)", "u": "https://europepmc.org/article/MED/19562436"},
})
NK, N72, N00, N03, N09 = ["nis_kk"], ["nis_p72"], ["nis_p00"], ["nis_p03"], ["nis_p09"]
PERSONS.append({"id": P, "name": "西田利貞 (Toshisada Nishida)", "short": "西田利貞", "color": "#bf360c", "group": "霊長類学",
                "bio": "霊長類学者。タンザニアのマハレ山塊の野生チンパンジーの研究で知られる。1972年の論文の所属は東京大学の人類学教室、KAKENでは1987年度に東京大学の助教授、1988〜2003年度に京都大学の教授、2004〜2010年度に日本モンキーセンターの所長。生年・学位などの経歴は、一次資料では確認できていない。",
                "bioSrc": NK})
STAYS += [
    stay(P, "Tokyo", "tokyo", 1972.0, 1988.0, "東京大学 理学部 人類学教室(1972年の論文の所属欄)。KAKENでは1987年度に助教授。", N72 + NK, "確認", "所属の年は論文の所属欄とKAKENの年度から。着任の年は資料にない。"),
    stay(P, "Kyoto", "kyoto", 1988.0, 2004.0, "京都大学の教授(KAKENでは理学部、のち大学院理学研究科、1988〜2003年度)。", NK + N00 + N03, "確認", "KAKENは年度単位の記録。月は不明。"),
    stay(P, "Inuyama", "inuyama", 2004.0, 2011.0, "日本モンキーセンター(愛知県犬山市)の所長(KAKENでは2004〜2010年度)。2009年の論文の所属欄も日本モンキーセンター。", NK + N09, "確認", "KAKENは年度単位の記録。所在地(犬山)は2009年の論文の所属欄にある住所。"),
]
GAME[P] = {"born": 1941, "bornEst": True, "bornNote": "生年は一次資料で確認できていない。論文の年からの概算", "start": 1972, "end": 2010,
           "jp": {"Tokyo": "東京", "Kyoto": "京都", "Inuyama": "犬山(愛知県、日本モンキーセンター)"},
           "branches": [],
           "stories": {
               "1972": {"h": "コンゴ盆地のピグミーチンパンジー", "t": "『Preliminary information of the pygmy chimpanzees (Pan paniscus) of the Congo basin』を Primates に出す。ザイール(当時)のトゥンバ湖地方で、ボノボの生態を現地の聞き取りで調べた予備報告。著者の所属は東京大学 理学部 人類学教室。", "warn": "内容は論文の抄録の範囲で書いています。マハレでの研究の始まりは、一次資料で確認できていません。", "src": N72},
               "1987": {"h": "東京大学の助教授に", "t": "KAKENの所属履歴では、1987年度は東京大学 理学部の助教授。", "warn": "KAKENは年度単位の記録です。それ以前の経歴は、資料にありません。", "src": NK},
               "1988": {"h": "京都大学の教授に", "t": "京都大学 理学部の教授になる(KAKENの所属履歴は1988年度から)。1995年度からは大学院理学研究科の教授。", "warn": "KAKENは年度単位の記録です。", "src": NK},
               "2000": {"h": "社会的な毛づくろいの『ひっかき』", "t": "中村美知夫、McGrew、Marchant と、『Social scratch: Another custom in wild chimpanzees?』を Primates に出す。マハレのチンパンジーは、毛づくろいの最中に相手の体をひっかくが、ゴンベではこの行動が見られない、という地域差を報告する。著者の所属は京都大学 大学院理学研究科。", "warn": "内容は論文の抄録の範囲で書いています。", "src": N00},
               "2003": {"h": "落ち葉の山を引く遊び", "t": "Wallauer と、『Leaf-pile pulling: an unusual play pattern in wild chimpanzees』を American Journal of Primatology に出す。動物の遊びに地域差があるかを調べ、マハレの野生チンパンジーの、地域に特有な遊びを報告する。", "warn": "内容は論文の抄録の範囲で書いています。", "src": N03},
               "2004": {"h": "日本モンキーセンターの所長に", "t": "日本モンキーセンター(愛知県犬山市)の所長になる(KAKENの所属履歴は2004年度から、2010年度まで)。", "warn": "KAKENは年度単位の記録です。", "src": NK},
               "2009": {"h": "新しい行動の出現と伝わり方", "t": "松阪崇久、McGrew と、『Emergence, propagation or disappearance of novel behavioral patterns in the habituated chimpanzees of Mahale: a review』を Primates に出す。新しい行動がどう生まれ、広がり、消えるかを、マハレの餌付けされたチンパンジーで整理する総説。この年、稲葉と、チンパンジーの『ピルエット』という回転遊びの論文も出す。著者の所属は日本モンキーセンター。", "warn": "内容は論文の抄録の範囲で書いています。", "src": N09},
           }}

# ===== (人物の追加はここより上に書く) =====
# =====================================================================================
# 既存の人物に、第5弾との接点の場面を足す(その年に共通の出来事があるため)
# =====================================================================================
CROSS = {"seki": {}}
CROSS["seki"]["2014"] = {"h": "高田壮則と、葉の寿命", "t": "北大の研究員として、高田壮則、吉田と共著で、炭素収支の観点から最適な葉の寿命を計算する一般的な方法を J Math Biol に出す(Seki, Yoshida & Takada 2014)。", "warn": "高田が受入れ研究者だったかは明記されていません。", "src": S("takada", 5, 6, 7)}

# =====================================================================================
# 場所(venues)と街カード(places)。座標は大学・街の中心付近の概算なので c="推測"(出典なし)。
# 街カードの key は stays[].place の前方一致(St. Louis は St Andrews に前方一致で吸われないよう、自分のカードを持つ)。
# =====================================================================================
_V5 = [
    ("leeds", "リーズ", "Leeds", "city", "Leeds", 53.8008, -1.5491, 1500, "Leeds"),
    ("kafue", "カフエ国立公園(ザンビア)", "Kafue National Park", "city", "Kafue", -15.5, 26.0, 20000, "Zambia"),
    ("gombe", "ゴンベ国立公園(タンザニア)", "Gombe Stream National Park", "city", "Gombe", -4.67, 29.63, 5000, "Gombe"),
    ("mahale", "マハレ山塊国立公園(タンザニア)", "Mahale Mountains National Park", "city", "Mahale", -6.10, 29.85, 10000, "Mahale"),
    ("jmc", "日本モンキーセンター(犬山)", "Japan Monkey Centre", "university", "Inuyama", 35.3787, 136.9431, 800, "Inuyama"),
    ("denhaag", "ハーグ", "The Hague", "city", "Den Haag", 52.0705, 4.3007, 1500, "Den Haag"),
    ("leiden", "ライデン大学", "Leiden University", "university", "Leiden", 52.1570, 4.4850, 1000, "Leiden"),
    ("greenland", "グリーンランド", "Greenland", "city", "Greenland", 65.6, -37.6, 50000, "Greenland"),
    ("nairobi", "ナイロビ", "Nairobi", "city", "Nairobi", -1.2864, 36.8172, 1500, "Nairobi"),
    ("nyasaland", "ニヤサランド(現マラウイ)", "Nyasaland (Malawi)", "city", "Malawi", -13.5, 34.0, 50000, "Nyasaland"),
    ("oundle", "アウンドル", "Oundle", "city", "Oundle", 52.4810, -0.4700, 800, "Oundle"),
    ("cairo", "カイロ", "Cairo", "city", "Cairo", 30.0444, 31.2357, 2000, "Cairo"),
    ("kent", "ケント", "Kent", "city", "Kent", 51.28, 0.52, 20000, "Kent"),
    ("somerset", "サマセット", "Somerset", "city", "Somerset", 51.1, -3.0, 20000, "Somerset"),
    ("eton", "イートン", "Eton", "city", "Eton", 51.4914, -0.6086, 800, "Eton"),
    ("sussex", "サセックス大学", "University of Sussex", "university", "Falmer", 50.8650, -0.0870, 1000, "Brighton"),
    ("eindhoven", "アイントホーフェン", "Eindhoven", "city", "Eindhoven", 51.4416, 5.4697, 1500, "Eindhoven"),
    ("vu_amsterdam", "アムステルダム自由大学", "Vrije Universiteit Amsterdam", "university", "Amsterdam", 52.3340, 4.8660, 800, "Amsterdam (VU)"),
    ("uva", "アムステルダム大学", "University of Amsterdam", "university", "Amsterdam", 52.3560, 4.9550, 1000, "Amsterdam (UvA)"),
    ("wustl", "ワシントン大学(セントルイス)", "Washington University in St. Louis", "university", "St. Louis", 38.6488, -90.3108, 800, "St. Louis"),
    ("wassenaar", "ワッセナー", "Wassenaar", "city", "Wassenaar", 52.1450, 4.4000, 1500, "Wassenaar"),
    ("glasgow", "グラスゴー大学", "University of Glasgow", "university", "Glasgow", 55.8721, -4.2882, 800, "Glasgow"),
    ("greifswald", "グライフスヴァルト大学", "University of Greifswald", "university", "Greifswald", 54.0950, 13.3740, 1000, "Greifswald"),
    ("nankoku", "南国市", "Nankoku", "city", "Nankoku", 33.5757, 133.6413, 2000, "Nankoku"),
    ("yamashina", "山階鳥類研究所(我孫子)", "Yamashina Institute for Ornithology", "university", "Abiko", 35.8700, 140.0300, 800, "Abiko"),
    ("uw_seattle", "ワシントン大学(シアトル)", "University of Washington", "university", "Seattle", 47.6553, -122.3035, 1000, "Seattle"),
]
VENUES = [{"id": i, "name": n, "en": e, "kind": k, "city": c, "lat": la, "lon": lo, "radius": r, "src": [], "c": "推測"} for i, n, e, k, c, la, lo, r, _ in _V5]
_old_keys = {p["key"] for p in R.PLACES} | {p["key"] for p in R4.PLACES}
PLACES = [{"key": key, "from": 1900, "to": 2030, "scene": "campus", "src": [], "c": "未確認", "venues": [i]} for i, n, e, k, c, la, lo, r, key in _V5 if key not in _old_keys]


def main():
    dp = ROOT / "data" / "data.json"
    data = json.loads(dp.read_text(encoding="utf-8"))
    ids = {p["id"] for p in PERSONS}
    evids = {e["id"] for e in EVENTS}
    # 既存の人物・場所と id がぶつかっていないか(第5弾の id は新しいはず)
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
    # そういう年には、場面の最初の一文を個人の出来事(life)として足し、必ずたどれるようにする(第4弾と同じ)。
    for pid in sorted(ids):
        g = data["game"][pid]
        ks = {g["start"], g["end"]} | {l["year"] for l in data["life"] if l["person"] == pid} | {e["year"] for e in data["events"] if pid in e["people"]}
        ks |= {b["year"] for b in g["branches"]} | {int(s["from"]) for s in data["stays"] if s["person"] == pid and not s.get("secondary")}
        for y in sorted(g["stories"], key=int):
            if g["start"] <= int(y) <= g["end"] and int(y) not in ks:
                st = g["stories"][y]
                data["life"].append(life(pid, int(y), f"{y}年", st["t"].split("。")[0] + "。", st.get("src", []), "確認", st.get("warn")))
    # 既存の人物の場面を足す(add_researchers_4.py が先に書いた game を上書きしないよう、ここで反映する)
    for pid, st in CROSS.items():
        data["game"][pid]["stories"].update(st)
    cast = data["meta"].get("cast", "").split("。第5弾:")[0]
    data["meta"]["cast"] = cast + "。第5弾: 人物史 Doc の残りのタブ(" + ", ".join(p["short"] for p in PERSONS) + ")"
    dp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("追加:", ", ".join(sorted(ids)))


if __name__ == "__main__":
    main()
