# 研究者の人生を生きてみる

地図 + 年スライダー(案B)と、研究者ごとの場面カード(案A)。第1弾は文化進化の
Boyd & Richerson / Cavalli-Sforza & Feldman。

## ローカルで使う
`index.html` をブラウザで開くだけ(ネット接続不要)。
または `python3 -m http.server 8000` → http://localhost:8000

## データの編集
`data/data.json` を編集 → `python3 tools/build.py` で `data/data.js` を再生成。
- stays: person, place, lat, lon, from, to, role, src[], c(確認/推測/未確認), visit?, secondary?, note?
- events: year, when, place, lat, lon, people[], kind, title, text, src[], c, note?
- 出典は sources に id で登録。**出典のない事実・創作した発言は入れない**。

## GitHub + Render
1. このフォルダを GitHub リポジトリに push
2. Render: New → Static Site → リポジトリ選択 → Build Command 空 / Publish Directory `.`
   (`render.yaml` あり。Blueprintでも可)

## ライセンス・帰属
Leaflet (BSD-2, vendor/leaflet/LICENSE)。白地図は Natural Earth(パブリックドメイン)を world-atlas 経由で同梱(オフライン動作)。

## 人生ゲーム
ヘッダーの「🎲 人生ゲーム」から、遊ぶ人を選んで開始。1年ずつ進み、その年の居場所・個人の出来事・世相を表示。
分岐は data.json の `game` に定義(実際の記録に沿った選択肢。別の選択の先は創作せず『わからない』と表示)。
街の絵は『推測にもとづく雰囲気イラスト』(記録写真ではない)と明記して表示。
追加データ: `life`(個人の出来事) / `world`(世相。where=街名の前方一致、"*"は全地域) / `places`(街の説明+絵の種類)。

`photos`(場所名の前方一致+年の範囲)は所蔵館ページへのリンク。権利の都合で画像は埋め込まない。

data.game.feldman.stories: 場面ごとのあらすじ(出典つき)。

ゲームの1場面: あらすじ / 一次資料の一言(quote) / 数字(stats, dots, 累計移動距離) / 分岐 / 折りたたみの根拠。絵は使わない。

## 場所の座標と写真の紐付け
- `venues`: 場所(大学・街・通り)。id / 名前 / lat,lon(出典 src と確認度 c)/ radius(写真を探す半径m)。座標なしは null。
- `places[].venues`: ある街カードに紐づく場所のid。ゲームの地図ズーム・Googleマップのリンクは venue の座標を使う。
- `images`: 写真。venue に紐づき、from〜to の年に表示。`local`(images/内のファイル名)があるものだけゲーム内に画像表示。
  `local: null` のものは外部リンク(権利の都合で埋め込まない)として「根拠」欄に出る。
- 写真を増やす手順(ネットに繋がったPCで):
  1. `python3 tools/commons_candidates.py` … venueの座標付近のCommons写真から、再利用可能ライセンスで撮影年が在籍年代内のものを `data/image_candidates.json` に出力(全部 approve:false)
  2. 中身を見て、使う写真の approve を true に
  3. `python3 tools/fetch_images.py` … images/ に保存し data.json に登録
     ダウンロードできなかった写真は、表示された URL をブラウザで開いて保存し、表示されたファイル名で images/ に置いて再実行(保存済みファイルはそのまま登録される)。
- 追加する研究者は、stays に場所を書き、venues と places(venues付き)を足すだけで同じ流れが使える。

## 第2弾:『文化進化研究者の系譜』の10人
Laland / Henrich / McElreath / Heyes / Tomasello / Pinker / Sperber / Campbell / Levinson / Haun。
元データは Google Doc『文化進化研究者の系譜』(研究者ごとのタブ)。出典リンクは `tools/doc_links.json`。
- `python3 tools/add_researchers.py && python3 tools/build.py` で `data.json` / `data.js` に追加(何度実行しても同じ結果)。
- 人物を足すには、`add_researchers.py` に persons / stays / game(born, start, end, jp, branches, stories)を書く。
  ゲームの『場面』になるのは、在籍の開始年・life・events・分岐の年・start/end。**場面の年にはすべて stories が必要**。
- 年が資料にない在籍は c=推測/未確認にして note に理由を書く。写真: Commons を座標検索+文章検索し、年代と場所が合うものを目で見て選んだ(34枚。のち、像・街角のような場所の特定が弱い2枚を、研究所・大学の建物の写真に入れ替え)。1960〜70年代の
  Monash / La Trobe / Stanford(博士課程) や Campbell のシカゴ・オハイオ州立などは、再利用できる当時の写真が見つからず、写真なし。
  『当時』ラベルは撮影年が場面の年と一致するものだけ。それ以外は『同年代の写真(この場面の年のものではありません)』と表示される。

## 第3弾:同じ資料の10人
Whiten / Kenny Smith / Hurford / Plotkin / Perreault / Tennie / Hare / Call / Gumperz / Claidière。
`tools/add_researchers.py` に第2弾の続きとして追加(同じコマンドで `data.json` / `data.js` に入る。何度実行しても同じ結果)。
- 選んだ基準: 資料のタブに、在籍先と年(学位・着任の年)がたどれること。Hugo Mercier は学位以外の年がほとんど書かれておらず見送り
  (在籍先は ジャン・ニコ研究所 / ペンシルヴェニア / ヌーシャテル / リヨン近郊のCNRS と分かるが、年が資料にない)。
- 年が資料にない在籍は c=推測/未確認 にして note に理由を書いた(例: Whiten のシェフィールド・ブリストル、Call のセント・アンドリューズ着任、Claidière のポスドクの年、Gumperz の渡米後の居住地)。
- **生年が資料にない人(Kenny Smith, Claidière)と、資料で食い違う人(Call: 1966年か1967年か)**は、`game[id].bornEst: true` と `bornNote` を付けた。
  `born` は学位の年からの概算で、ゲーム内の『約N歳』はその概算にもとづく(最初の場面の warn にも書いてある)。
- 既存の人物との接点がある年は、相手側の場面も足した: Tomasello 2007(文化的知性仮説)・2009(ZLS仮説)、Heyes 1989(Plotkinとの共著)。
  イベント(`events`)には Whiten–Claidière(2012)、Smith–Claidière(2014)、Smith–Hurford(2003)、Plotkin–Heyes(1989)・Plotkin–Laland(1990)、
  Tennie–Call–Tomasello(2009)、Hare–Call–Tomasello(2007)、Call–Haun(2006)、Gumperz–Levinson(1970)など。
- 場面の年に必ず `stories[年].h` がある(検証用シミュレータで全員最後まで進めることを確認)。
- 写真(7枚、すべて目で見て年代・場所を確認): Lancaster 1972(Hurford)・Edinburgh 2007(Hurford)・UCLA 2007(Perreault)・Duke 2008(Hare)・Birmingham 2012(Tennie)は撮影年が場面の年と一致するので『当時』。
  Northumbria 2009(Smith、2006〜2010)・Liverpool 1999(Call、1997〜99)は『同年代の写真』。Lancaster の1枚は、キャンパスから見た景色(建物は写らない)。
  それ以外の新しい場所(Sheffield / Bristol / Marburg / Bielefeld / Tübingen / Barcelona / Marseille / Pune / Hattingen / Johannesburg など)は、
  Commons に年代が合う再利用可能な写真が見つからなかった(Marseille は Palais Longchamp など LPC と関係の薄い名所だけ)ため、写真なし。

## 第4弾:系譜図に残っていた28人
Osiurak / Mercier / Beheim / Dean / Rachel Kendal(`rkendal`。Jeremy Kendal とは別人)/ Morgan / Shea / Fleming / Miu / Rendell / Thornton / Gaissmaier / Toyokawa / Nichols / Goodman
(以上15人は Google Doc に個人タブあり)、Boyd / Richerson / Cavalli-Sforza(persons にはいたがゲームがなかった3人)、
Derex / Caldwell / Hawkins / Shenhav / 小林豊 / 若野友一郎 / 大槻久 / 村瀬洋介 / 木村資生 / 関元秀(以上10人はタブなし。系譜図の人物欄 HTML だけが根拠)。
ゲーム化した人は計49人。

**実行手順**(何度実行しても同じ結果。新しい人物は毎回いったん消してから入れ直す):
```
python3 tools/add_researchers.py && python3 tools/add_researchers_4.py && python3 tools/build.py
```
- 選んだ基準: 『まだゲームになっていない』かつ、資料から在籍先・年が少なくとも数件たどれる人。タブなしの10人は、HTML に書かれた範囲だけで場面を作り、書かれていないことは足さない。
- **出典**: タブあり15人は `tools/doc_links.json` のリンク。タブなしの10人は出典 `lineage`(『系譜図の人物欄』。URL なし)。`app.js` は URL が空の出典を、リンクにせず文字だけで表示する。
- **生年**: 資料にないものは `bornEst: true` と `bornNote`(学位の年などからの概算)を付けた。木村資生(1924)・Boyd・Richerson・Cavalli-Sforza・Gaissmaier(1977)・小林豊(1976)など、生年が資料にある人は付いていない。
  ゲーム内の『約N歳』は概算にもとづく(各人の最初の場面の warn にも書いてある)。**game.js はまだ `bornEst` を『概算』と表示しない**(第3弾のメモにあった未対応のまま)。
- 年が資料にない在籍は c=推測/未確認 にして note に理由を書いた(例: 若野の東大、大槻の東工大・総研大、小林の京都在籍、村瀬の理研入所、木村の渡米の年)。
  そうした年に置いた仮の場面には、場面の warn に『年は仮置き』と書いてある。
- 場面の年にはすべて `stories[年].h` がある。年に対応する life / event / 分岐 / 在籍がない場面は、`add_researchers_4.py` の `main()` が `life`(出典つき)を自動で補う。
- 既存の人物側にも、接点のある年の場面を足した(Laland 2010・2012・2015)。イベントは Osiurak–Claidière(2016)、Mercier–Sperber(2011)、Dean(2012)、Morgan(2015)、Rendell(2010 トーナメント)、Miu(2017・2020)、Toyokawa–Gaissmaier(2022)、Witt(2024)、Toyokawa–Laland(2019)、Hawkins(2016)など。
- 場所: 新しい街は `_V4`(大学・都市カード)に足した。『Durham』『London』は既存のカードに前方一致で衝突するので、在籍名を `Univ. of Durham`・`ロンドン(Birkbeck・KCL)` にしてある。
- 画面: 人物スイッチの行(`.swrow`)は、49人ぶんが並ぶので `max-height` + 縦スクロールにした(`style.css`)。`game.js` の開始ボタンと `startGame` は触っていない。
- **写真: 第4弾では追加していない(0枚)**。優先度が低く、年代・場所を目で確認する時間を、場面の調査に回した。
- **ゲームにできなかった人**:
  - 系譜図で『個別には調べていません』とされた薄いノード: Migliano / Kirby / Frith / Griffiths / Kosslyn / Harris / Cushman & Gershman / Gigerenzer / Cohen & Botvinick / Garrod / Russell Gray / 亀田達也 / 木原均 / Crow / Wright / 井原泰雄 / 佐竹暁子 / 山村則男 / 巌佐庸 / Nowak & Hauert / 伊藤伸泰 / Hilbe。『Boyd & Richerson』の合成ノードは、個人の2人を作った。
  - 年のある情報が少なすぎる人: Odling-Smee(生年も学位の年もない) / Gunasekaram / Reynaud / Everett / Ronfard / Wu / Witt / Zwirner / FeldmanHall / Fay / van Leeuwen / Jeremy Kendal / 高田壮則 / 長谷山美紀 / 山崎剛史 / 青木健一。
- 既存のデータの問題(第4弾の前からある。直していない): `feldman` は start(1942)に対応する在籍がなく在籍の出典 `fsi_feld` も無効、`plotkin` も start(1940)に対応する在籍がない。検証スクリプトがこの3件を警告する。

## 第5弾:人物史 Doc の残りのタブ14人
英語 Doc『Personal history』の Wrangham / Rodriguez Buritica / van den Bos / Westenberg / Tinbergen / Dawkins / Hamilton / Price / Maynard Smith(9人)と、
日本語 Doc『Japanese Personal History』の 青木健一(`aoki`)/ 高田壮則(`takada`)/ 山崎剛史(`yamasaki`)/ 長谷山美紀(`haseyama`)/ 西田利貞(`nishida`)(5人)。ゲーム化は計63人。

**実行手順**(何度実行しても同じ結果):
```
python3 tools/add_researchers.py && python3 tools/add_researchers_4.py && python3 tools/add_researchers_5.py && python3 tools/build.py
```
- コード: `tools/add_researchers_5.py`(第4弾と同じ流儀。場面の年に life などがない場合は `main()` が life を補う)。
- **出典**: `tools/doc_links.json` に14タブ分を追加。各タブのハイパーリンクを順に並べ、**最後の要素はタブそのものの URL**(`?tab=t.…`)。
  Wrangham / Rodriguez Buritica / van den Bos / 西田利貞 のタブにはハイパーリンクがないので、出典はタブそのものだけ。
  タブはリンクを文末に一覧で並べており、文ごとの出典は書かれていない。本文中の『Harman によると』『Britannica では』のような書き分けから、文ごとに当てはまるリンクを選んだ。
- **未確認として残した点**(c=推測/未確認、場面の warn にも書いた):
  - 生年がない人は `bornEst`(Rodriguez Buritica、van den Bos、青木、高田、長谷山)。Westenberg は1957年(教授DB)と1962年(NIAS)が食い違うため1957年を採り `bornEst`。
  - Tinbergen は没年がタブにないので、退職(1974)で終える。オックスフォード移籍は1947年か1949年か。Hamilton の PhD の年(1963/1968)・死亡地・死因、Maynard Smith の生地・死因、Dawkins の博士号の年(1966/1967)、西田の出生地(市川市/京都府)・学位審査の年、長谷山の留学先(シアトルかセントルイスか)・助手の開始年。
  - 年が資料にない在籍(仮置き): Wrangham のザンビア、Tinbergen のライデン入学、Hamilton のケント・LSE/UCL、Price のシカゴ・1948〜61年、Maynard Smith の Somerset・Eton・Trinity 入学、van den Bos のプリンストン・ライデン入学・MPI、青木のウィスコンシン(1970年代、推測)と明治大学、高田の1986〜88年と北海道東海大学のキャンパス、山崎の京大入学、西田の京大入学・マハレ滞在の期間。
  - 『要約から(原文未確認)』の記述: 西田の餌付けの方法・最初の論文の年・Wrangham との出会い(1971)、Tinbergen の学位日・就任講義・自閉症の本、Price の博士号・回心の日付、Hamilton の Trivers との出会い・Axelrod との共著など。
  - 山崎・長谷山のバイオミメティクスの年(2012)は KAKEN 報告書の URL(2012年度)からの推測。山崎の2018年の科研費への小林豊の関わりは推測(2022年の後継課題は小林の KAKEN にも載る)。
- **既存の人物とのつながり**: イベント Hare の博士号(2004、Wrangham 指導)、『Cultures in chimpanzees』(1999、Wrangham・西田。Whiten 側は既存の life)、Wrangham–西田(1971)、Tinbergen–Dawkins(1966)、Hamilton–Maynard Smith(1964)、Price–Hamilton(1968)、Price–Maynard Smith(1973 ESS)、Price の葬儀(1975)、van den Bos の博士号(2011、Westenberg)、Rodriguez Buritica–van den Bos(2019)、青木–Feldman(1987)、関–高田(2014、関の場面に2014年を追加)、山崎–長谷山(2012)、山崎–小林(2022)。
  木村資生との関係(青木は遺伝研で木村の部門)は、青木の在籍の note と1980年の場面に書いた(木村側には第4弾の life がすでにある)。
- 場所: 新しい街・大学は `_V5`。`St. Louis` は `St Andrews` の街カードに前方一致で吸われないよう、自分のカードを持つ。
- 場面数: wrangham18 rodriguez10 vandenbos12 westenberg13 tinbergen16 dawkins13 hamilton15 price15 maynardsmith21 aoki15 takada6 yamasaki10 haseyama12 nishida20(計196)。
- **写真: 第5弾では追加していない(0枚)**。

## 研究者の並び(分野)
上部の名前一覧とゲーム中の「遊ぶ人」は、`data.json` の `fields`(分野名と人物idの並び)ごとにまとめて表示される。
どの分野にも入っていない人は「その他」に出るので、人を足したら `fields` にも id を足す。
動作確認(ブラウザ不要): `SIM_ROOT=$PWD osascript -l JavaScript tools/sim.js`(全員が最後まで進むか、選んだ人で始まるかを確認する)。

## 世界のニュース
その年の前後2年の世界の出来事を、地図(📰)と、右上の欄(ゲーム中はパネルの上部)に出す。ヘッダーの「📰 ニュース」でON/OFF。
- データは `tools/news_data.py`(46件。見出し・一文・場所の座標・Wikipedia記事名)。`python3 tools/add_news.py && python3 tools/build.py` で `data.json` の `news` に入る。
- `python3 tools/verify_news.py` で、各ニュースの日付が Wikipedia の記事に載っているかを突き合わせる(要約に日が無いものは記事本文を見て確認した。ChatGPT は記事に日が無いので月まで)。
- 研究者個人に紐づく『世相』(`world`、場所の前方一致)とは別。こちらは場所に関係なく世界全体の主要な出来事。
- まだ主要なものだけなので、1920〜26年・1932〜36年・2025〜26年の前後には載っていない。

## 著作権
© Kanayo Higashi
