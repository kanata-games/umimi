# ウミミの箱庭 — 引き継ぎメモ

新しい会話でこのプロジェクトを続けるときは、まずこのファイルを読んでください。

## 概要
- ユーザー：kanata-games（**返答は必ず日本語で**）。Windows。PCは古めなので、軽さを優先する
- ウミミ：ユーザーのキャラ。白い「月のウミウシうさぎ」で、おでこに三日月がある。生みの親は**リリィさん（誕生日 9/29）**
- 遊び方：友達10人くらいとリリィさんが、claude.ai の**本番アーティファクトのリンク**で遊んでいた。2026-10-04 から、オフラインで遊べてデータも消えにくい **GitHub Pages のホーム画面版**への移行を、ユーザーが友達に呼びかけている（claude.ai 版も残して更新は続ける）
- 画像（ウミミ・衣装・訪問者）は、ユーザーが Grok で作った緑背景のドット絵を、こちらで背景抜き・位置合わせしている

## ★新しい会話で続けるとき（最初に読む）
- 作業場所：このリポジトリを clone（例 /home/claude/umimi-repo）。本体は `source/game.html`、画像は直下の png
- **本番・開発版のリンクは絶対に変えない**。Artifact を公開するときは必ず `url` に下の既存URLを渡す（url なしで公開すると別リンクが新しくできてしまう）。別の会話から更新する前に、いったん `action: "read"` でその URL を読む
- 公開するとき、画像は `files` に**絶対パス**で全部渡す：`c_animal.png` `c_food.png` `c_season.png` `c_work.png` `c_fashion.png` `c_relax.png` `c_dream.png` `c_adv.png` `c_princess.png`、2コマ目の `c_<分類>2.png`（9枚）、`umimi-sprites.png` `visitors.png` `roomtex.png` `f_base.png` `f_pearl.png` `f_autumn.png` `f_halloween.png` `f_craft.png` `f_forest.png` `f_farm.png` `bg_forest.png` `bg_forest_n.png` `ex_shallows.png` `ex_wreck.png` `ex_deep.png`。capability は `downloads`（前のバージョンから引き継がれる）
- 開発版は `<title>ウミミの箱庭</title>` を `<title>ウミミの箱庭 開発版</title>` に置き換えたものを公開する
- **2026-12 からの公開のしかた**：公開ツールが変わり、外枠（doctype など）を自分で付ける必要がある。`python3 source/build_artifact.py dev|prod <出力先>` で index.html を作り、`publish_files` に slug・base_version（`get_artifact` で取る）と index.html だけを渡す（patch なので画像は残る。変えた png だけ足す）。slug：開発版 `9ecb54f0-24e9-45ad-abba-a22621f80cf5`／本番 `b07a2ebe-8c77-4f1d-bb1f-4900dac9355a`
- 確認用：ローカルで `python3 -m http.server` を立て、**`build_artifact.py` の PRE／POST（本物と同じ外枠）**で包んだ試験用コピーを Playwright（/opt/pw-browsers）で開く。doctype と charset だけの外枠だと viewport の指定が無く、スマホの画面が 幅980px の縮小表示になって 本物と ちがう見え方になる（2026-12-08 に気づいた）。本体は IIFE なので、試すときは試験用コピーにだけ window.__xxx のフックを足す
- 公開するときは「開発版か本番か」を必ずユーザーに伝える。本番は OK が出てから

## 公開先
| 名前 | URL | 備考 |
|---|---|---|
| 本番 | https://claude.ai/artifact/NnwrAc1v6XpEGsrDqoFUuw | リンクを知っている人は誰でも見られる。友達が遊んでいる |
| 開発版 | https://claude.ai/artifact/LcJJkvKnfMuLo1P3um42CU | 非公開。タイトルは「ウミミの箱庭 開発版」 |
| GitHub Pages | https://kanata-games.github.io/umimi/ | main ブランチの /(root) |

- アーティファクトは `source/game.html`（doctype なしの本体）を公開する。png は `files` で同梱する：おきがえの `c_*.png`（7枚）`umimi-sprites.png` `visitors.png` ほか（絶対パスで指定）。アーティファクトに古い costumes.png が残っているが使っていない
- capability は `downloads`（写真の保存に使う）
- 開発版は、title を `ウミミの箱庭 開発版` に置き換えたものを公開する
- 公開するときは、**開発版か本番か**を必ずユーザーに伝える（本番に出すと思われて止められたことがある）

## 進め方（毎回これ）
1. 開発版で実装し、ユーザーに確認してもらう
2. OK が出たら、本番アーティファクト → このリポジトリ（`python3 source/build_pages.py` で index.html と sw.js を作り直して main に push ＝ Pages のホーム画面版も更新） → デスクトップ版の zip の順に反映する
3. **セーブ互換は絶対に守る**：localStorage `umimi-hakoniwa-v1`（写真は `umimi-photos-v1`、デスクトップ版は `umimi-desktop-v1`）。項目を追加するときは、`defaultState()` と boot 時の補完で古いデータに初期値を入れる。好感度などが消えないようにする
4. ひきつぎコード：`UMIMI2-`（圧縮）か `UMIMI1-` + base64(JSON)。PC とスマホの間の移動用。写真は入らない

## いまの状態（2026-10-07 時点）
- 本番＝開発版＝GitHub Pages＝`source/game.html`（エリアB サンゴの森・こうぼう・たんけん・はたけ・えさばこ・表情コマまで 2026-10-07 に反映済み）。デスクトップ版にはエリアBは まだ出していない。`DESK_RING` のコードはブラウザ版では何もしない
- デスクトップ版の最新は 0.15.0（ながめモードのボタンは無し。バックアップ・みじかいコード・2コマ目のキラキラ・おきがえ123種・BGM・おきがえ分類タブ入り。画面一周ダービーもそのまま。画面一周の窓ではBGMは鳴らさない）。デスクトップの画面は `desktop/desktop_head.html` が別にあるので、本体に要素を足したらこちらにも足す（足りないと getElementById が null で止まる）
- おきがえを増やすとき：1枚のシートは50種くらいまでを目安に。超えそうなら分類を分ける（例：きせつ → はるなつ／あきふゆ）。シートの中身は `CAT`（build_all.py）、タブは `OCATS`（game.html）
- ピッちゃん（ChatGPT）が家具・飾り・衣装の絵を作ってくれる。届いたら背景を抜いてシリーズ別シートに追加する
- じどうバックアップ（`umimi-hakoniwa-v1-bk`、3世代・8時間に1回まで・セーブが読めないと自動で戻す、壊れたセーブは `-broken` にとっておく）、ファイルに保存/読み込み（txt。中身はふつうのコード）、1週間ファイル保存していないと3日に1回声かけ（S.lastExport / S.bkNagAt）。ひきつぎコードは `UMIMI2-`（deflate-raw 圧縮＋base64、約1/8〜1/11）と `UMIMI1-`（ふつう）を選べ、読み込みはどちらも自動判別
- ながめモード（ヘッダー「ながめる」）：body.nagame で水そうだけを全画面、右上「もどる」は3秒で消えタップで出る、Esc でも戻る。Wake Lock で画面が消えない、お知らせは出さない、PCはカーソルが隠れる。左上に時計（タップでうすく、localStorage `umimi-nagclock`）。デスクトップ版には付けていない（要素が無いので if で守っている）
- 今後の候補（ながめモード）：おやすみタイマー（BGMをゆっくり消す）、ゆっくりカメラ
- 今後の候補：毎日のお題（おしゃれコンテスト）、ウミミどうしの暮らし、クリスマスの素材を11月中に頼む、おへやコード（部屋の見せ合い）、デスクトップ版でおけいこ・おへやをウインドウで開く、配信モード

## ファイル
- `index.html` と `sw.js` … Pages 用（ホーム画面版）。**`python3 source/build_pages.py` で作る**（手で組み立てない）。head（PWA タグ）＋ game.html ＋「ホーム画面に追加」の案内（スマホのブラウザで1回だけ）＋ サービスワーカーの登録。sw.js は `source/sw_template.js` から作られ、VERSION は中身のハッシュで自動（ゲームや画像を変えると自動で新しい版が配られる）。全部の png を最初にまとめて保存するので、電波がなくても遊べる。新しい版は「開いて20秒以内なら すぐ読み込み直し／遊んでいる途中なら 次にアプリに戻ったとき」に切り替わる。png を足したら build_pages.py が自動で拾う
  - 更新のたびに全部（今は約4MB）を取り直す方式。差分アップデート（変わったファイルだけ）は、ユーザーと相談のうえ保留中。画像が20MBを超えるか、通信量の声が出たら切り替えを考える
  - **umimi-portal と同じサイト（kanata-games.github.io）**なので、ブラウザで開くと localStorage とオフライン用キャッシュの置き場所を共有する。ポータル側は `umimi-hakoniwa-*` のキーと `hakoniwa-*` のキャッシュ名を使わないこと。箱庭の sw.js は `hakoniwa-<版>` と `hakoniwa-fonts` を使い、掃除するのは自分の古い版（と前の名前の `umimi-<10桁>` / `umimi-fonts`）だけ。iPhone のホーム画面版どうしは置き場所が別なので、連動はコードやファイルで
  - ホーム画面版のデータは Safari 本体と別で、7日ルールで消されない。ただしアイコン削除・容量不足・機種変更では消えるので、ファイル保存のバックアップとセット
- `source/game.html` … 本体。1ファイル（HTML と canvas、全体が IIFE）
- `umimi-sprites.png` … ウミミ25コマ（5列×5行、セル 245x222）。0〜9コマめは `source/sprites/build_sprites.py`（元画像 src.png、目の位置合わせ済み。出力を base10.png として保存）。10〜24コマめは ピッちゃん作の表情（2026-10-06）で `source/sprites/build_sprites_ext.py`（ext1〜3.png から えらんで 体の下と まんなかを そろえる。256色）
  - 表情コマ `SPRX`：yawn あくび（ねるとき）/ jump びっくり（surprise・つかまれた）/ eat ごはん / hatena はてな（curious。? の文字は描かない）/ blush てれ（なでたとき22%）/ idea ひらめき（森の みっけ）/ tear なみだ（なかまが おわかれ・たんけんを よびもどした）/ shard かけらを わたす（giftShard）/ wave てをふる（訪問者が来た・おかえり・たんけんから ただいま・おわかれ）/ moon つきあかり・bubble しゃぼんだま（ひまなとき10%）/ heart・sway（happy の バリエーション）/ pumpkin（ハロウィン中）・dango（お月見中）
  - `setPose(u,k,秒)` で しばらく その コマ。おきがえ中・パーティー中は 使わない（頭の かざりが ずれるため）。つかわなかったコマ（うしろ向き・おばけと いっしょ 等）は ext*.png に のこっている
- `c_<分類>.png` … おきがえ120枚を分類ごとに分けたシート（animal/food/season/work/fashion/relax/dream/adv=ぼうけん/princess=おひめさま、4列、セル 240x208、scale .8）。**使うときだけ読み込む**（`cosImgFor()`、色変えも分類×色ごと）。作り直すときは `source/costumes/build_all.py`（元画像は src/。新しい衣装は SRC と CAT の両方に足す）。出力された costumes.json の中身を、game.html の `const COS = {...}` に貼る（m[k].s が分類、i はシート内の番号）
  - おきがえコレクションの分類タブは `OCATS`。シートのない normal/cape/choco の分類は `OCAT_EXTRA`
  - 目が自動で見つからない衣装は `MANEYE`、大きさの補正は `SCALEFIX`
  - 緑色の衣装は Grok でマゼンタ背景にしてもらう
  - 2026-10 にピッちゃん（ChatGPT）から74種。1枚に「4種×2コマ」（2行×4列）で届く。切り出して src/<キー>.png にし、目の座標は MANEYE に入れた（`NEWSET` は体だけ残してとなりのコマの切れはしを消す）。顔がかくれている衣装は `NOEYE`（体の幅で大きさを合わせ、ゲームでは meta の ne:1 でまばたきを描かない）
  - 衣装が青・紫だと色変えで染まるので、そういう衣装は `COS_KEEP` に入れる（耳の色も変わらなくなる）
  - 2コマ目（キラキラ・エフェクト）は `c_<分類>2.png`（同じ並び。meta の f2:1 がある子だけ）。build_all.py が体の下6割どうしを重ねて1コマ目の位置に合わせる。ゲームでは、うれしい・光る・芸のときと、水そうで10秒に1回くらい2コマ目になる（コレクションの絵は1コマ目のまま）。2コマ目で触角（耳）が折れる衣装は `NOF2` に入れて使わない（ユーザーの希望）。新しく頼むときは「2コマ目は耳を動かさず、エフェクトだけ足して」と伝える
  - うさぎのきぐるみは10コマ分（ふつうのウミミと同じ並び）が届いているので、将来アニメに使える
  - ウミミの色に合わせた色変え：`recolorSheet()`。色を変えない衣装は `COS_KEEP`。チョコとマントはコードで描いている
- `visitors.png` … 訪問者10種×2コマ。作り直すときは `source/visitors/build_visitors.py`。出力された visitors_meta.json を game.html の `const VIS_SPR = {...}` に貼る。絵がまだ読み込まれていないときは、コードで描いた旧訪問者を表示する
- `f_base.png` `f_pearl.png` `f_autumn.png` `f_halloween.png` `f_craft.png` `f_forest.png`（森の岩・海藻。緑っぽい物は build の `NOSPILL`）… 家具・飾りのシリーズ別シート（ピッちゃん=ChatGPT作の絵を背景抜き・色数圧縮）。**使うときだけ読み込む**（`fsheet()`）。作り直しは `source/furniture/build_furniture2.py`（SERIES に「キー:(おへや幅, 水そう幅[, コマ数, 基準])」を足す）→ 出力 furniture_meta.json を game.html の `const FIMG = {m:...}` に貼る。`python3 build_furniture2.py craft` のようにシリーズ名を渡すと、そのシートだけ作り直す（他のシートの meta は残す）（jbox/chandelier は _0 のエイリアスも）
- `roomtex.png` … おへやの壁紙・床の模様タイル4枚（`source/furniture/build_tex.py`）
- デスクトップ版の「画面一周ダービー」：水そうの「ダービー」ボタン → main.js が作業領域いっぱいの透明ウインドウを `index.html#derby` で開く（`DESK_RING`）。予想の画面は真ん中、スタートするとクリックが下のアプリに通る。5匹は画面のいちばん外側を1列で一周（左下がスタート・ゴール、水そうの上も通る）。名前は出さず、賭けた子が金色に光る。閉じると水そうが読み込み直して結果を反映（開いているあいだは水そう側は保存しない `window.__noSave`）。Esc で閉じる
- `desktop/` … Windows デスクトップ版（Electron）。`python3 build_desktop.py` で、game.html から画面の下に出る細長い水そう版の `desktop/app/index.html` を作る（ウミミ・訪問者・おきがえ c_*.png は data URI で埋め込む＝色変えのため。家具 f_*.png と roomtex.png は app に png をコピー。どこから実行してもよい。index.html から作るので、先に index.html を作り直す。置き換える文字列が合わないと assert で止まるので、本体を変えたら置き換え側も直す）
  - zip は **Python の zipfile で作る**（Linux の zip コマンドだと日本語のファイル名に UTF-8 の印が付かず、Windows で解凍すると文字化けする）
  - 配布は小さい zip（最新 0.15.0）：`はじめにダブルクリック.bat` を実行すると `_files/setup.ps1` が Electron v33.2.1 を取ってくる（SHA256 で確認）。更新のときは `_files/app/index.html` を差し替えるだけ。（家具の画像は app フォルダに png として同梱。setup zip は desktop/setup の3ファイル＋ `_files/app` に desktop/app の中身を入れて作る）

## エリア（2026-10-05 開発版で追加。2026-10-07 本番・Pages に反映）
- 方針：A＝いつもの海（いままでの水そう、そのまま）／B＝サンゴの森（素材・クラフト・畑の場所）／C＝イベント・特別な景観（いまは「？？？」でロック）
- 水そうの左上のタブで切り替え（パネルを開いているあいだは隠れる）（`buildAreaTabs()`。`nav.tools` が無いデスクトップ版では作らない＝`areaUI()`）。B のときは body.areaB でツールを隠し、トレイは `renderTrayB()`（おでかけする子をえらぶ）
- B は同じキャンバスに `drawAreaB()` で描く。A の `update()` は B を見ているあいだも動き続ける（A の暮らしはそのまま）
- おでかけ：えらんだ子（最大 `B_MAX`=3）の**コピー**が B を歩く（A にもいる）。`S.areaB = {members:[id], visited}`、いま見ているエリアは `S.area`（'a'|'b'）。コピーは `bCopies`（保存しない）、パーティクルは `pB`
- B の背景はピッちゃん作の手前なしの絵：ひる `bg_forest.png`／よる `bg_forest_n.png`（1672x941、256色。元は source/furniture/src/forestday_src.png・forestnight_src.png）。絵の砂のはじまり `BGF_HZ`=.69 を floorTop に合わせ、よるは よるの絵を night の濃さで重ねる（よるの絵は よるに森を見たとき はじめて読み込む）。たて長の画面は 絵の下を砂の色でのばす。手前の岩・サンゴ・海藻は `B_ROCKS`（f_forest.png の frock1〜6・fkelp1〜2 と bcoral。海藻はゆらゆら）。ウミミと前後が入れかわる。読み込み前はコードの絵。おへやの壁紙「サンゴの森」（WALLS.coralforest）も この絵の上のほうを使う（デスクトップ版は bg_forest.png を app にコピー）
- B の作業台（`B_BENCH`）・貝殻窯（`B_KILN`）・看板（`B_SIGN`）は 2026-10-05 に森と同じタッチの絵へ差し替え（元は src/*_old.png）。看板の絵は無地で、「こうぼう」の文字は drawSign() がコードで書く
- そざい（ステップ2）：`MATS` 5種＝流木 wood／貝がら shell／サンゴのかけら coral／海ガラス glass／ほしのすな sand（w は出やすさ）。もっている数は `S.mats`
  - 流れ着く：森の砂に `S.bDrops`（さいだい `DROP_MAX`=6）。開いているあいだ 70〜130秒に1こ（A を見ていても）、るすのあいだは30分に1こ（`awayDrops`）。タップで +1
  - おでかけの子が拾う：`S.areaB.bag`（かご、さいだい12）。メンバーがいれば `GATHER_MS`=20分に1こ、時刻 `S.areaB.gT` から計算するので見ていなくても たまる。かご（`B_BASKET`）をタップで まとめて受け取る。性格で拾いやすい物が少し変わる（`PERS_FIND`）
  - 森で「？」になった子が ときどき「みっけ！」と その場に落とす
  - トレイに所持数（`#matRow`）。最初に森へ行くと そざいが3こ 落ちている
  - そざいの絵とかごは ピッちゃん作（f_forest.png の `m_<そざい>` と `bbasket`）。`drawMat()`／`drawBasket()` は絵があれば絵、読み込み前はコードの絵。`matIcon()` は絵が届いたら かき直す
- こうぼう（ステップ3）：森の さぎょうだいを タップ → パネル `#craftp`（JS で作る。`buildCraftPanel()`）。レシピは `RECIPES` の5種（流木のベンチ／貝がらランプ／流木のミニテーブル／サンゴのうえきばち／海ガラスのモビール。ピッちゃん案）
  - てづくり家具は `DECOR` の `craft:1`。絵はピッちゃん作の `f_craft.png`（ふつう5＋きれい5、こうぼうの作業台 bwork・看板 bsign・貝殻窯 bkiln もこのシート）。シートが読み込まれるまでは `drawCraft()` のコードの絵で代わりに描く。モビールは吊るす物なので、流木の柱をコードで描いて つるしている。`FINE_RATE`=15% で「きれいにできた」版＝キー`_f`（貝が1こ多い等、みためだけ）。もちものは `S.crafted`、つくった回数 `S.craftN`
  - 2026-10-06 に10点とも 森と同じタッチ（白っぽい流木・紺のふち）の絵に描き直し（元は src/c*_old.png）。モビールをつるす柱も 同じ色にした
  - 置き場所：いつもの海の「かざる」→「てづくり」タブ（もちものが あるときだけ出る）。置くと1つへり、しまうと もどる（かけらは使わない）。ミニテーブルは `SURF` なので小物がのる
  - 方針：ふつうの家具＝完成品／てづくり＝そざい感のある手作り／将来のプレミア家具＝専用アニメ・特別な反応
- たんけん（ステップ4）：森のトレイの「🧭たんけん」→ パネル `#explp`（`buildExplPanel()`）。おでかけ組（最大3）が いっしょに出かける。状態は `S.expl`（trip/found/runs/xp/pals/log/cHint）
  - 行き先 `DESTS`：ひかりの浅瀬1時間 → しずんだふね3時間 → しんかいの谷6時間。次の行き先は たんけん中に見つかる（35%＋こうきしん25%、3回目で かならず）。谷から帰ると エリアC のヒント（cHint）だけ出る
  - 時間は実時間（`trip.end`）。出かけているあいだ 森のコピーは消え、かごも たまらない。いつもの海には ふつうにいる。帰ると森に戻ってきて「おはなし きいて！」、タブに ピンクの点、パネルで「おはなしを きく」→ そざい・しんじゅ・日記・けいけん
  - 成長：ウミミごとの たんけんLv（`EXPL_LV`、けいけん＝行った時間、Lv8 まで。称号 みならい/たんけんか/ベテラン/でんせつ）。Lvで そざい・しんじゅが少し増える。性格の得意 `EXPL_PERS`（げんき＝15%はやく、くいしんぼう＝そざい+2、のんびり＝しんじゅ、こうきしん＝発見、ねぼすけ＝けいけん+1、あまえんぼう＝なかよし2倍）。3回いっしょに行った2匹は「たんけんなかま」。アルバムの詳しいページに たんけんLv
  - しんじゅ（`MATS.pearl`、rare：森では出ない）：こうぼうで 1こ使うと かならず「きれいにできた」になる
  - 行き先の絵：ピッちゃん作 `ex_shallows.png` `ex_wreck.png` `ex_deep.png`（768x432、256色。元は source/furniture/src/ex_*_src.png）。行き先の一覧（`.exthumb`、まだ見つかっていない所は「？」）、たんけん中、帰ってきた おはなしの上（`.exban`）に出す。パネルを開いたときだけ読み込む
  - テスト用：`#tanken` を付けると 1時間＝5秒
- てづくり家具の置き場所（ステップ5、2026-10-06）：
  - いつもの海：「かざる」→「てづくり」（前から）
  - サンゴの森：トレイの「🪑もりに かざる」→ 編集モード（`bEdit`/`bSel`、`renderTrayBEdit()`、`bEditTap()`）。`S.bDecor`=[{id,type,x,d}]、さいだい `B_DECOR_MAX`=8。id は S.decorId を共用
  - おへや：もようがえ →「てづくり」シリーズ（FURN の craft:true。のこりがある物だけ出る。モビールは かべ spot:'wall'）
  - どこでも 置くと S.crafted が1へり、しまうと もどる
- ベンチに すわる：`SEAT_H`（cbench/_f）。いつもの海は `trySeat(u)`（pickNext で10%）、森のコピーは `trySeatB(c)`（bPick で14%）、state 'sit' と u.seatId。1つのベンチに1匹。おへやは REST に cbench/_f
- はたけ（ステップ6、2026-10-07）：森の手前に 4マス（`FARM_PLOTS`）。`S.farm.plots`=[{c,t0,end,w,told}]、`CROPS` 4種
  - うみレタス1時間（ほしのすな1）／しんじゅいちご3時間（貝がら1＋ほしのすな1）／ほしくらげだけ5時間（サンゴのかけら1＋海ガラス1、よる光る）／つきのみ8時間（しんじゅ1、たべると かけらを くれる）
  - からのマスを タップ → トレイが たねえらび（`farmPick`、`renderTrayFarm()`）。そだつ あいだに タップ＝水やり（30分に1回、のこりが全体の10%へる）。おでかけ中の子も `tryWaterB()` で 水やり。みのると タブに ピンクの点（`farmReady()`）
  - とれた さくもつは そざいと同じ `S.mats`（MATS の crop:1・rare）。絵は ピッちゃん作の `f_farm.png`（マス fplot、そだつようす p_<さくもつ>_1〜3＝芽/そだちかけ/みのった、アイコン m_<さくもつ>・m_bento。マゼンタ背景で届いた）。そだつようすは 1枚に3つ ならんで届くので `source/furniture/split_farm.py` で 3まいに わけてから build。読み込み前は コードの絵（`drawMat()`／`drawPlot()`）
  - つかいみち：いつもの海の「ごはん」で おやつに えらべる（`foodSel`、food.k。なかよし＋、表情、つきのみは かけら）／こうぼうの「りょうり」（`COOK`）で おべんとう（うみレタス2＋いちご1）→ たんけんに もっていくと そざい+3・しんじゅ+30%（trip.bento）
  - テスト用：`#hatake` で 1時間＝6秒
- えさばこ（2026-10-07、ピッちゃんの絵 f_farm.png の tbox_0〜2・abox_1〜2、元は src/feeder_*_src.png を `split_feeder.py` で切り分け）：こうぼうの RECIPES に `cfeeder`（アオサの えさばこ、流木3＋貝がら1）と `ctreat`（おやつばこ、流木2＋サンゴ1＋しんじゅいちご1）。nofine（きれい版なし）。DECOR の feeder:'aosa'|'treat'
  - いつもの海の「ごはん」モードで 箱を タップ＝補充（`fillFeeder()`。アオサは +3、さいだい `FEED_MAX`=9／おやつは えらんだ さくもつを1こ、さいだい `TREAT_MAX`=6）。中身は o.food／o.treats（セーブに入る）。絵は のこりで から/はんぶん/いっぱい（`feederLevel()`）
  - ウミミは pickNext で 9% `tryFeeder()` → 箱の よこで eat → `feederEat()`（なかよし+1、おやつは CROPS の aff・表情）。るすのあいだは 40分に1回 たべる（`feederAway()`、日記に のこる）。森に おいた箱は 飾りだけ
  - しずむ アオサの絵も ピッちゃん作（aosa1／aosa2 を ランダム）
- にっき（2026-10-17）：「〜していた」の ひとことは `DIA`（ふつう・性格・2匹・3匹・よる/ひる・かざり・イベント・天気）＋ おきがえ・芸・森・はたけ・たんけん から `diaryLines()` が えらぶ（約140文）。るすのあいだは `awayDiary(mins)`（2時間未満1つ／8時間未満2つ／それ以上3つ）、開いているあいだは `liveDiaryTick()`（40〜70分に1つ、1日6つまで、`S.diaryLive`）。さいきん30件と おなじ文は 出さない
- 貝殻窯：2026-12 に実装した（下の「クリスマス2026」）
- 次の予定：C エリア（2026-12 は 先に クリスマスを 作った）
- 2026-12-08 時点：本番＝開発版＝GitHub Pages＝`source/game.html`（クリスマス2026・ツリーの絵・冬の おきがえ・サンタぼうしの絵・お正月2027・としこし・いつもの料理12種・つり・年末とパーティーの おきがえと かざり まで反映済み。デスクトップ版 0.15.0 には どれも まだ）
- 呼び方（ユーザーと そろえた）：claude.ai の本番アーティファクト＝**「クラちゃんサイト版」**、GitHub Pages＝**「GitHub版」**。友達は いま ほぼ GitHub版で 遊んでいる

## クリスマス2026（2026-12-07 開発版に追加。2026-12-08 本番・Pages に反映。デスクトップ版は まだ）
- かいがらがま（森の窯をタップ → `#kilnp`、`buildKilnPanel()`）：`BAKES` 9種。いつもの5種（レタスせんべい senbei／ほしのクッキー cookie／いちごのタルト tart／きのこグラタン gratin／つきのみパイ pie）＋ `xmas:1` の4種（ウミミクッキー ginger／ホットココア cocoa／シュトーレン stollen／ブッシュドノエル buche）は `evOn('xmas')` のあいだだけ やける。焼き時間は実時間（`min` 分）、いちどに `KILN_SLOTS`=2。`S.kiln = {slots:[{k,t0,end,told}], n, fav:{ウミミid:キー}}`
  - やいた物は `MATS` の `baked:1`（`S.mats`）。いつもの海の「ごはん」で えらべる（`FOOD_KEYS`）、おやつばこにも入る。たべたときは `treatFx()`（はたけの作物と共通、`foodFx()`）
  - ひみつの こうぶつ：`favOf(u)`（born と id から決まる。いつもの5種のどれか）。あげると なかよし+3 と思い出・日記、`S.kiln.fav` に記録（窯のパネルに出る）
  - 絵はコード（`drawBaked()`）。ピッちゃんの絵が届いたら f_*.png に `m_<キー>` で入れれば `drawMat()` が自動で絵を使う
  - テスト用：`#kama` で 1分＝0.1秒
- アドベントカレンダー（イベントパネルの中、`renderXmasCard()`）：`ADVENT` 25日ぶん。すぎた日も あけられる。`S.advent = {y, open:[日]}`。あけられる窓があると イベントのチップに ピンクの点（`advBadge()`）
- ツリーの かざりつけ：`ORN` 9種（貝がら・海ガラス・しんじゅ・ウミミクッキーは そざいを1こ使う／ベル・リボン・キャンディケイン・ゆきのけっしょう・つきのかざりは アドベントでもらう `S.xtree.inv`）。1日 `XTREE_DAY`=5こ、`XTREE_MAX`=20こで かんせい。5・10・15・20こで ごほうび（`XTREE_MILE`）。`S.xtree = {y, orn:[キー], inv, day, dayN}`。水そうのツリーは `drawXTree()`（かざりの数で 1.1〜2倍に そだつ。場所を x=.86 → .78 に動かした。タップでイベントパネル）。写真のスタンプは もとの絵
- クリスマスの かざり（`DECOR` の `xmas:1`、シリーズ「クリスマス」）：つきのキャンドル xcandle／プレゼントの やま xgifts／ゆきだるま xsnowman／かいがらの リース xwreath／ウミミの スノードーム xdome（アドベントの 5・10・15・20・25日）＋ ちいさな ツリー xminitree（ツリーかんせい）。`S.unlocked` で解放。絵はコード（`drawXDecor()`）。ピッちゃんの絵が届いたら img:1 に差し替える
- 訪問者は クリスマスのあいだ サンタぼうし（`VIS_HAT` に 種類ごとの位置、`drawVisHat()`）
- クリスマスの おきがえ 11種（2026-12-07 開発版に追加）：reindeer トナカイ／snowman ゆきだるま／santadress サンタドレス／treesuit ツリーのきぐるみ／giftbox プレゼントばこ／choir せいかたい／snowfairy ゆきのようせい／santacape サンタケープ／starcape せいやのケープ／wreathcape リースのケープ／gingerbread ジンジャーブレッド。みんな `how:{months:[12]}`
  - ユーザーが先に作ってもらっていた 緑背景の3枚（1枚に 2種×2コマが 2段）。衣装の緑（ツリー・リース・ひいらぎ）は 暗い深緑なので、いつもの背景抜きで 欠けずに抜けた（マゼンタに作り直さなくてよい）
  - シートは別の `c_xmas.png`／`c_xmas2.png`（CAT の 'xmas'）。きせつシートに足すと 256色に まとめるときに 前の衣装の色と ふちが くずれるため。ゲームでは `OCAT_SHEET` で「きせつ」タブに出す。**公開するときは この2枚も files に足す**
  - build_all.py を回すと ほかの c_*.png も 中身は同じで バイト列だけ変わるので、変えていないシートは `git checkout` で戻す
  - 青・紫の giftbox／starcape／snowfairy は `COS_KEEP`。2コマ目は 1コマ目と ほぼ同じ絵（ろうそくの火などが 少し ちがうだけ）
- かざり6種と おかし9種の絵も 届いて差し替え済み（2026-12-07）：シートは `f_xmas.png`（build_furniture2.py の SERIES 'xmas'。かざりは マゼンタ背景の1枚を切り分け、おかしは 緑背景で1枚ずつ `src/m_<キー>.png`）。**公開するときは f_xmas.png も files に足す**
  - 'xmas' の絵は 緑の にじみ消しを しない（NOSPILL）うえ、絵の内側で 半透明に なった所を もとの色に戻す（`restore_inner`。グラタンの 緑の豆や ピンクのリボンが 欠けないように）
  - game.html の `FIMG.m` は furniture_meta.json と 完全には同じでない（jbox・chandelier など）ので、丸ごと置き換えず 足した分だけ 追記する
  - 絵の読み込み前だけ コードの絵（`drawXDecor()`／`drawBaked()`）が出る。オーナメントと 水そうのツリーは コードの絵のまま
- **日にちの しばりは ゆるく**（ユーザーの希望：25日は忙しくて遊べないかもしれない）：イベント `EV.xmas` は 12/1〜12/31。アドベントの窓は 31日まで さかのぼって開けられる。プレゼントは「24日からの さいしょに遊んだ日」に届く（前は 24・25日だけ）。衣装は 12月なら全部もらえる。特定の日でないと もらえない物は 作らない
- 水そうのツリーも ピッちゃんの絵に（2026-12-08 本番・Pages に反映）：f_xmas.png に 部品で入れた＝本体 `xtree`／星 `xstar`／プレゼント `xgift1〜3`／オーナメント `o_<キー>` 9種（マゼンタ背景の1枚を切り分け）。`drawXTree()` は 絵があれば絵（はば72・たかさ88 の単位、かざりの位置は `XTREE_SLOTS`）、読み込み前は コードの絵（`XTREE_SLOTS_OLD`）。あかりと モールは コードのまま。大きさは `xtreeGrow()` 1.9〜2.6倍（ユーザーの希望で さいしょから大きめ）。星は かんせい前は小さく、かんせいで大きく光る。イベントパネルの見本は `drawXTree(...,1)` で大きさ固定
  - f_xmas.png を作り直すと 中の位置が変わるので、game.html の `FIMG.m` の xmas の分（29こ）を 入れ直す
- 冬の おきがえ 6種（2026-12-08 本番・Pages に反映）：sailorcoat 冬凪のセーラーコート 12／hanten こたつのはんてん 10／iceexplorer 氷上探検隊 14／onsenhaori 湯けむり温泉羽織 12／sealbaby あざらしの赤ちゃん 14／beret 雪の日のベレー帽 10（数字は つきのかけら。`how:{cost}`。名前は ユーザーがつけた。値段は こちらで仮に決めた）。シートは `c_winter.png`／`c_winter2.png`（CAT の 'winter'、`OCAT_SHEET` で「きせつ」タブ）。青・紫の sailorcoat／onsenhaori／beret／iceexplorer は `COS_KEEP`
- 訪問者の サンタぼうしも ピッちゃんの絵に（2026-12-08 本番・Pages に反映）：f_xmas.png の `xhat`。`drawVisHat()` は 絵があれば絵、位置は 前と同じ `VIS_HAT`

## お正月2027（2026-12-08 本番・Pages に反映。1月に なるまで 画面には出ない。デスクトップ版は まだ）
- 方針（ユーザー）：友達は サービス業が多く 正月は忙しいので、**期間は 1/1〜1/20**（`EV.newyear`）。おきがえの `how:{newyear:true}` も 1/20 まで。特定の日でないと もらえない物は 作らない
- はつひので：お正月の あいだ、さいしょに あそんだ朝（5〜10時）に 1回（`hatsuhiOn()`、`S.hatsuhiY`／`S.hatsuhiDay`）。前は 元日の朝だけ
- おみくじ：前のまま 1日1回
- ふくぶくろ（イベントパネル、`renderFukuCard()`／`openFuku()`／`fukuRoll()`）：1つめは むりょう、2つめからは つきのかけら `FUKU_COST`=10。なかみ＝まだ持っていない お正月の かざり1つ（かならず・かぶりなし）＋そざい3こ＋お正月の おかし2こ＋かけら4〜6（25%で しんじゅ）。かざりが そろったら そざい5こ。`S.fuku = {y, free, n}`。絵は f_newyear.png の `nfuku0`（とじた）／`nfuku1`（あけた）
- お正月の かざり 6種（`DECOR` の `ny:1`、シリーズ「おしょうがつ」、`NY_DECOR`）：nkadomatsu かどまつ／nkagami かがみもち／nkotatsu こたつ／ndaruma つきの だるま／nhagoita はごいた／nema ウミミの えま。水そうの 両はしに立つ イベントの かどまつ（drawProp の 'kadomatsu'）も 絵になった
- かいがらがまの お正月の りょうり 4種（`BAKES` の `ny:1`、`bakeEv(r)` が 'xmas'／'newyear' を返す）：mochi おもち／oshiruko おしるこ／ozoni おぞうに／osechi おせち（party）。1/20 まで やける
- お正月の おきがえ 4種（シート `c_newyear.png`／`c_newyear2.png`、CAT の 'newyear'）：furisode はれぎ／hakama はおりはかま／shishimai ししまい／fukubukuro ふくぶくろ。ししまいの目は 手で入れた（獅子の目と まちがえる）。ふくぶくろは 下が切れるので `SCALEFIX` .86。hakama／shishimai は `COS_KEEP`
- 画像シートは `f_newyear.png`（build_furniture2.py の SERIES 'newyear'）。**公開するときは f_newyear.png・c_newyear.png・c_newyear2.png・c_winter.png・c_winter2.png・f_xmas.png も files に足す**
- としこし（2026-12-08 本番・Pages に反映。`toshiInfo()`／`toshiUpdate()`／`drawToshi()`、時計は端末の時刻）：
  - 12/31 は 水そうの上に「おおみそか・ことしも あと ○じかん ○ふん」→ さいごの10分は 分:秒 → 60秒は「あと ○びょう」→ 10秒は 大きな数字（1秒ごとに ポン）
  - 0:00 に「2027 ハッピー ニュー イヤー！」＋花火（26秒）＋紙ふぶき＋ファンファーレ（BGM が OFF なら こうかおん）＋みんなが よろこぶ。すぐ `checkDay()` を回して お正月に きりかえる。0:30 までは「2027年 あけまして おめでとう」と ときどき花火。日記と思い出に のこる
  - 年越しを 見ていない人：お正月（1/1〜1/20）に さいしょに ひらいたとき、みじかい あいさつ（8秒）を 1回。`S.nyGreetY`（年）で 1年に1回
  - 文字は キャンバスに描くので ながめモードでも 森でも 出る。大きさは 画面上の px で決めている（`P()`）。左上の エリアのタブ・ながめモードの時計と かさならないように よける（`toshiTabs()`／`toshiClear()`）
  - テスト：`#toshikoshi` で「年が かわる 20秒まえ」から（みためだけ。イベントは きりかわらず、セーブにも のこさない）
- かいがらがまの いつもの料理 12種（2026-12-08 本番・Pages に反映。絵は ピッちゃん、名前は ユーザー）：`BAKES` に追加。きせつに 関係なく いつでも やける
  - ごはん・おかず（`meal:1`）：onigiri うみレタスのおにぎり／tamago 貝だしのたまご焼き／chowder かいがらのクラムチャウダー／pasta ほしくらげだけのクリームパスタ／takikomi ほしくらげだけのたきこみごはん／oden おでん
  - おかし：mushipan うみレタスのチーズむしパン／pudding うみしおミルクプリン／sando しんじゅいちごのクリームサンド／parfait しんじゅいちごの雪どけパフェ／honey はちみつ焼きつきのみ／taiyaki つきのみカスタードのたい焼き（honey・taiyaki は `shard:1`）
  - そざい・時間・こ数・なかよしは こちらで仮に決めた。ひみつの こうぶつ（`FAV_KEYS`）は 前の5種のまま（変えると みんなの こうぶつが 変わってしまう）
  - 窯のパネルは「（きせつの物）／いつもの おかし／ごはん・おかず」の だんに 分けた
  - 絵は `f_food.png`（build_furniture2.py の SERIES 'food'）。マゼンタ背景の 2×2 が 3枚（src/food1〜3_src.png）→ `source/furniture/split_food.py` で `src/m_<キー>.png` に 切り分け（ゆげは 落とす）。**公開するときは f_food.png も files に足す**
  - いつもの海の「ごはん」の欄：おやつを 持っているときは 説明を上、おやつを 下の よこスクロール（`.tray.col`／`.frow`）に した。前は おやつが 多いと 説明が 1文字幅に つぶれていた。絵が あとから届いたら ごはんの欄と 窯の一覧を かきなおす（`fsheet()` の onload）
- テスト：`#ev-newyear`。日付を進めるときは Playwright の add_init_script で Date を ずらす
- のこり：デスクトップ版は `desktop_head.html` に要素の追加は不要（窯のパネルは JS で作る）が、build_desktop.py の置き換え文字列が合うか確認する

## つり（2026-12-08 本番・Pages に反映。デスクトップ版は まだ）
- ユーザーの希望：ミニゲームを 入れたい → 釣り。**つった さかなは にがす**（おれいを もらう）。料理には 使わない。箱庭の つりは「だれでも つれる 息ぬき」の むずかしさの まま にする（ゲーム性を 持たせた 本格版は 別の作品として 作る考え）
- 入口：サンゴの森の トレイの「🎣つり」→ パネル `#fishp`（JS で作る。`buildFishPanel()`／`openFish()`／`renderFish()`）。つるのは おでかけ中の子（たんけん中は のぞく。`fishers()`）。2匹以上なら えらべる
- ながれ（`fg.st`）：idle → wait（かげが よってくる。にせの あたり あり）→ bite（「！」。`FISH_LV.bite` 秒いないに タップ）→ reel（おしっぱなしで わくが 上がり、はなすと 下がる。さかなの しるしが わくの中だと ゲージが たまる）→ got／miss。操作は ボタンでも 絵でも スペースキーでも（`fishPress()`）
- えさ：1日 `FISH_BAIT`=10。いとを たらすと 1こ へる（はやすぎ・おそすぎ・にげられても もどらない）。`S.fish = {day, n, dex:{キー:{n,max}}, boots, total}`（`fishOf()` が 日がわりで n を 0 に）
- さかな `FISH` 10種：いつでも＝こあじ koaji／みずたまはぜ mizutama／しんじゅだい shinju（めずらしい。おれいに しんじゅ）、ひる＝ひだまりうお hidamari／さんごだい sangodai／うみまんぼう manbo（ぬし）、よる＝ほたるうお hotaru／つきよいか tsukiyo／みかづきうお mikazuki（めずらしい。かけら3）／りゅうぐうのつかい ryugu（ぬし）。ひる・よるは `night>.5`
  - ほかに ながぐつ 6%（ほしのすな1こ）、そざい 12%（5% で しんじゅ）。出やすさは `w`
  - おれい：ふつう＝70% で そざい1／lv2＝そざい1＋35% で かけら1／ぬし＝かけら5＋しんじゅ1。はじめての 種類は かけら+2。つった子は なかよし+1
  - むずかしさ `FISH_LV`（lv1〜4）。人の うごきを まねた計算（/home/claude/work の t21.py と 同じ やり方）で「ふつうの人：ふつう 100%・めずらしい 93%・ぬし 75%／にがてな人：100%・65%・36%」。なにも しないと にげる
- さかなずかん（パネルの タブ）：種類・つった回数・さいだい cm。まだの 種類は かげと「ひる／よる」の ヒント
- 絵：ピッちゃんの絵が 届いて 差し替え済み（2026-12-08）。`f_fish.png`（build_furniture2.py の SERIES 'fish'）に `s_<キー>` 10種＋ `s_boot`（ながぐつ）＋ `s_lure`（つきのルアー）。マゼンタ背景の 2×2 が 3枚（src/fish1〜3_src.png）→ `source/furniture/split_quad.py` で 切り分け。`drawFish()` は 絵を「len × len*.72」の わくに おさめる（まんぼう など たてながの絵の ため）。図鑑の かげも 絵から 作る（`drawFish.sil`）。読み込み前だけ コードの絵。**公開するときは f_fish.png も files に足す**
- テスト：`#tsuri` で えさが へらない・あたりが 早い
- 今後の案：つった さかなを いつもの海に 泳がせる

## 年末・パーティーの おきがえと かざり（2026-12-08 本番・Pages に反映。デスクトップ版は まだ）
- ピッちゃんの絵（名前は ユーザー）。おきがえと かざりが 1つずつ 対に なっている
- おきがえ 8種（緑背景の 2枚。1枚に 2種×2コマが 2段）：
  - 年末（`how:{months:[12]}`＝12月に あえる。シート `c_yearend.png`／`c_yearend2.png`、CAT の 'yearend'）：sobaya 年越しそば屋／osoji 大そうじ／joya 除夜の鐘／otsukai 歳末のおつかい
  - パーティー（`how:{cost}`＝つきのかけらで こうかん。シート `c_party.png`／`c_party2.png`、CAT の 'party'）：cracker 紙ふぶきクラッカー 10／tuxedo 星あかりのタキシード 14／soda しゅわしゅわソーダ 12／ribbondress おめかしリボンドレス 14
  - どちらも `OCAT_SHEET` で「きせつ」タブ。joya・otsukai は 下が切れるので `SCALEFIX` .91。あたまに 物が ある cracker／sobaya／osoji は `HEADWEAR`。青・紫の cracker／tuxedo／soda／sobaya／joya／otsukai は `COS_KEEP`
- かざり 8種（マゼンタ背景の 2×2 が 2枚 → `split_quad.py`。`DECOR` の img:1、つきのかけらで かう。水そうだけ。おへやの FURN には 入れていない）：
  - ねんまつ（`f_yearend.png`、SERIES 'yearend'）：yesoba 年越しそばの屋台 5／yeclean 大そうじセット 3／yebell 除夜の鐘 5／yebasket 歳末のおつかいかご 3
  - パーティー（`f_party.png`、SERIES 'party'）：ptballoon 紙ふぶきバルーン 3／ptmirror 星あかりのミラーボール 4（よるに 色を かえて ひかる）／ptsoda しゅわしゅわソーダ台 4／ptcake リボンのケーキスタンド 4
  - 「かざる」の タブは `DSERIES` の 'yearend'＝ねんまつ／'party'＝パーティー（シート名が そのまま タブに なる）。日記の ひとこと（`DIA` の かざり）も 足した
- 入手のしかた・値段は こちらで 仮に 決めた（年末の おきがえ＝12月に もらえる／ほかは かけら）
- **公開するときは c_yearend.png・c_yearend2.png・c_party.png・c_party2.png・f_yearend.png・f_party.png も files に足す**

## ゲームの中身（game.html の主な定数）
- `OUTFITS` おきがえ123種、`HEADWEAR`、`PERS` 性格、`DECOR` 飾り、`RECOLOR`/`PALS` ウミミの色
- `MILESTONES` 記念日（7, 30, 50, 100, 200, 500, 1000日と毎年）、アルバム、日記
- 写真：`FILTERS`/`FRAMES`/`STAMPS`。撮るときは、写す子・ピント・集合・人数・笑顔を選べる
- `EV` 季節イベント：お月見 9/15–10/10、ハロウィン 10月、クリスマス 12/1–25、正月 1/1–7（おみくじ）、バレンタイン 2/7–14、ひな祭り 2/25–3/3、お花見 3/20–4/15、こどもの日 4/25–5/5、七夕 7/1–7、夏祭り 8月
- 誕生日：リリィさん 9/29 はパーティー。プレイヤー自身の誕生日は `S.myBday {m,d,name}`（名前はそのまま使われる。例：「カナタさん」）
- `VISITORS` 訪問者10種：クラゲ、ヒトデ、タツノオトシゴ、カニ、イルカ、ペンギン、ウミガメ、タコ、フグ、ラッコ。2時間おきに1種ランダムで来て、1時間いる（`VISIT_GAP` と `VISIT_STAY`）。触らなくても時間になったら帰る。初めて会うとおみやげの飾りをくれる。それ以降は1日3回まで、かけらを3こくれる
- ウミミダービー（ヘッダーの「ダービー」）：うちの子最大3＋ゲストで5匹。倍率はレースを裏で500回シミュレーションして決める。ひとりで＝賭け方5種（1着あて／2着まで／1・2着ペア／1→2着／1→2→3着）、みんなで＝最大20人・1着あてのみ・まとめて入力（「カナ 3 50」）。ダービーメダルは人ごと（初期100、10未満で次レースにおこづかい30）、`S.derby.pstats[名前].medals`。こうかんじょ（ロゼット150／ゴールフラッグ250／トロフィー300／ひょうしょうだい450）はプレイヤー1人目のメダルで交換。つきのかけらは1日3回まで。成績は u.wins / u.druns / u.dbest（アルバムに表示）。スマホ（幅700px以下）はダービー画面が全画面。デスクトップ版は高さが足りないのでダービーボタンを隠している
- あそびば（ヘッダー「あそびば」）：ウミミダービー／おけいこ／おへや をまとめたメニュー
- おけいこ：うちの子に芸（ジャンプ・くるくる・おじぎ・ぷかぷか・ぴょんぴょん・ハートぽわぽわ）を1日1回練習。5ポイントで習得し水そうで自分から披露。性格ごとに得意芸。u.tricks / u.learned / u.lessonDay
- おへや：うちの子ごとの部屋（u.room = {wall, floor, items:[{k,x,y,id,on,dx}]}）。家具は FURN、購入済みは S.furn（つきのかけらで1回買えば全員の部屋で使える）。壁紙・床は WALLS / FLOORS（tex は roomtex の番号）。ベッド・椅子・クッションで休む（REST）。写真をアルバムへ
- 水そうの飾り DECOR：img:1 の物は画像。かざるはシリーズタブ（DSERIES：きほん/おみやげ/ダービー/パール/あきまつり/ハロウィン）
- パールシリーズに 2026-10-05 追加（ピッちゃん作・ドット絵）：シェルドレッサー pdresser／パールのドレッサー pdresser2／つきのナイトテーブル pnight／シェルソファ psofa（おへやで座る REST）／リボンのかいがらばこ pbox（小物 SMALLS、テーブルにのる）。水そう DECOR と おへや FURN の両方
- テーブルの上に小物を置ける：テーブル=SURF（shelltable, table）、小物=SMALLS。水そうは o.on=テーブルid, o.dx、おへやは it.on, it.dx
- 動く家具はコマ切り替えだけ（animKey：かぼちゃびっくりばこ）。シャンデリアは静止に変更済み
- BGM（`const BGM`）：音のファイルは使わず Web Audio でその場で鳴らす（数KB）。曲は `SONGS`：base（水そうのオルゴール。ひる72/ゆうがた64/よる56 BPM）、derby（待ち時間。オーケストラ風）、derbyRace（レース中）、room（木琴）、lesson（ピチカート）、halloween、tsukimi、xmas、wa（正月・ひなまつり・お花見・こどもの日）、natsu（七夕・夏祭り）。バレンタインは base。10月はじめのハロウィン＋お月見は、夜だけ tsukimi
  - 1曲＝8小節×8分音符8つ。`ch`=小節ごとの[ベース, 和音の音…]（MIDI番号）、`mel`=小節ごとの[8分の位置, 音, (長さ8分)]、`acc()`=伴奏とリズム。楽器は `INST`（box/mari/pluck/bell/sub/koto/str/brass/spic）と `ORC`・`PERC`
  - 場面は `scene()` で決まり、変わると0.5秒でフェードして次の曲へ。曲ごとの音量は `gain`。ダービーのゴールで `BGM.fanfare(当たり)`（別の出口 fxIn で鳴らすので切り替えで消えない）
  - おとボタンは OFF → ON ♪（BGMあり）→ ON（こうかおんだけ）→ OFF。`S.bgm`（古いセーブは true 扱い）
  - 新しい曲の音量は、Playwright で `--autoplay-policy=no-user-gesture-required` にして MediaRecorder で録音し、ffmpeg の volumedetect で平均 -31〜-35dB にそろえた
- テスト用のハッシュ：`#birthday` `#mybday` `#ev-<イベント名>` `#visit-<訪問者>` `#okeiko`（おけいこの1日1回制限を外す）`#tanken`（たんけん 1時間＝5秒）（例 `#visit-crab`）

## Grok 用のプロンプト（新しい素材を頼むとき）
- 衣装：「Pixel art sprite sheet of this exact character (attached Umimi)… Wearing 〔衣装〕. 2 frames side by side, idle, side view facing left… Solid pure green background (#00FF00), no shadows, no effects, no text.」
- 訪問者：同じ形で「a cute sea creature… same pixel style as the reference… Character: 〔生き物〕… 2 frames… facing left… green background」
- 緑色のものはマゼンタ背景（#FF00FF）にしてもらう。サイズや位置はこちらでそろえるので、ばらばらでもよい

## やってはいけないこと
- GitHub は **kanata-games/umimi だけ**触る（meteo-flick、rockside、konkantan は Grok や ChatGPT が使っているので触らない）
- 新しいリポジトリの作成はポリシーで 403 になる。再試行しない
- 本番への公開は、ユーザーの OK が出てから
- コミットの末尾には、指示された Co-Authored-By と Claude-Session の行を付ける
