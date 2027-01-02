# 外部素材の記録（出典・規約・クレジット）

無料で商用利用できる素材を使うときの記録です（`CLAUDE.md` 1-1 の例外の運用）。素材を1つ使うごとに、下の表に1行足します。

## 記録のしかた
- 素材名・入手元（URL）・入手日・使った場所（ファイルや画面）
- 利用規約の要点（商用利用、加工・改変、クレジット、再配布、ゲームへの組み込み）。読んだ規約のURLも書く
- クレジット表記が必要か（必要なら、ゲーム内クレジットまたは README に書いたか）
- 規約が読めない・不明な素材は、使わない

## 使用中の素材

| 素材名 | 入手元 | 入手日 | 使った場所 | 規約の要点 | クレジット |
|---|---|---|---|---|---|
| ぴぽや「フィールドマップセット１」「同 追加パーツ」（`pipo-map001.zip`・`pipo-map001plus.zip`） | https://pipoya.net/sozai/assets/map-chip_tileset32/ | 2026-09-30 | 取得・規約確認済み、元ファイルは `assets-src/pipoya/`。**ゲームに反映済み（2026-09-30）**: 地形テクスチャ5点（草A・草B・土の道・水面・深い森。128×128）に、自動タイルの中央の1枚を並べ、色を24色に減らして使用（`tools/pixel-art/import-pipoya.mjs` → `pipoya-terrain.json` → `export-game-data.mjs` → `src/game/art/sprite-data.generated.ts`）。建物・城・山などの他の絵は未使用 | 無料素材利用規約（https://pipoya.net/sozai/terms-of-use/ ）と同梱の readme を確認。商用利用可、加工可、無償の再配布可（規約とともに）、ゲームへの組み込み・販売可。禁止は素材としての販売（転売）。要点は `assets-src/pipoya/LICENSE-pipoya.md` | 不要（お礼として README・ゲーム内クレジットに「ぴぽや https://pipoya.net/」と書く予定） |
| ぴぽや「RPGキャラ基本セット」から9枚（若者女・老人男・王・魔物・魔物ボス・勇者男・勇者女・魔法使い女・僧侶男）と「シンプルエネミーシンボル32×32キャラチップ」から1枚、計10枚 | https://pipoya.net/sozai/assets/charachip/character-chip-1/ | 2026-09-30 | 元ファイルは `assets-src/pipoya/charachip/`・`assets-src/pipoya/simpleenemy/`（同梱の readme も一緒に保存）。**まだゲームには反映していない**（32×32のキャラチップのため、マップのキャラの大きさを人間が決めてから、縮小・色数の調整をして使うか、描き方の参考にする） | 無料素材利用規約（https://pipoya.net/sozai/terms-of-use/ 、2026-09-30 再確認。AIについての記述なし）と同梱の readme を確認。商用利用可、加工可、無償の再配布可（規約とともに）、ゲームへの組み込み・販売可。禁止は素材としての販売（転売）。敵の一枚絵（絵画調でドット絵ではない）と有料のモンスターセットは使わない | 不要（お礼として README・ゲーム内クレジットに「ぴぽや https://pipoya.net/」と書く予定） |
| ドット絵ライブラリ500枚（ぴぽや倉庫 233枚＝RPGキャラ基本セット・キャラチップ32出力素材・シンボルエネミー・ハロウィン・その他キャラチップ・飛空艇・ウディタ２用マップセット・フィールドマップセット１で組み立てたマップ見本／OpenGameArt の CC0 素材 252枚／Kenney の CC0 素材 15枚。配布元の素材セットは148種類） | 1枚ずつのURL・作者は `assets-src/pixel-library/MANIFEST.md` と `manifest.csv`。主な入手元: https://pipoya.net/sozai/ ・ https://opengameart.org/ ・ https://kenney.nl/assets | 2026-09-30 | 元ファイルは `assets-src/pixel-library/`（キャラクター・モンスター・ボス・フィールド・マップ・ダンジョン・町と屋内・小物の8分類）。**まだゲームには反映していない** | CC0 は各ページのライセンス欄（2026-09-30 に全ページを読み直し）と Kenney の License.txt で確認。ぴぽやは無料素材利用規約と同梱の readme（写しは `assets-src/pixel-library/LICENSES/`）で確認: 商用利用可・加工可・ゲームへの組み込み可・無償の再配布可（規約とともに）、素材としての販売は禁止。既存作品に寄せたと書かれたもの・作者の公開済みゲームで使われた絵・AIを使ったと書かれたもの・ドット絵でないもの・文字入りは外した（`assets-src/pixel-library/README.md`） | 不要（CC0 もぴぽやも不要。お礼として README・ゲーム内クレジットに「ぴぽや https://pipoya.net/」「Kenney」「OpenGameArt の各作者」を書く予定） |
| ドット絵ライブラリ2 500枚（1回目とは別の絵。ぴぽや倉庫 168枚＝RPGキャラ基本セットの色違い・グラフィック合成器用パーツの見本キャラ・猫にん・シンボルエネミー・ハロウィン・クリスマス・光モノ・爆弾と風船・本・ウディタ２用マップセット・フィールドマップセット１で組み立てたマップ見本8枚／OpenGameArt の CC0 素材 329枚（186ページ）／Kenney の CC0 素材 3枚） | 1枚ずつのURL・作者は `assets-src/pixel-library-2/MANIFEST.md` と `manifest.csv`。主な入手元: https://pipoya.net/sozai/ ・ https://opengameart.org/ ・ https://kenney.nl/assets | 2026-09-30 | 元ファイルは `assets-src/pixel-library-2/`（8分類）。**まだゲームには反映していない** | CC0 は186ページすべてを 2026-09-30 に読み直して確認、Kenney は License.txt。ぴぽやは無料素材利用規約と各 readme（写しは `assets-src/pixel-library-2/LICENSES/`）: 商用利用可・加工可・ゲームへの組み込み可・無償の再配布可（規約とともに）、素材としての販売は禁止。説明文の全文を読み、既存のゲームの絵・既存のゲームのために作られた絵・既存作品に似せた絵・有名作品の生き物に似たモンスター集・由来があいまいな絵・AIや3D由来の絵を外した（`assets-src/pixel-library-2/README.md`） | 不要（お礼として README・ゲーム内クレジットに「ぴぽや https://pipoya.net/」「Kenney」「OpenGameArt の各作者」を書く予定） |
| ドット絵の参考素材630点（1000点を用意し、作るのに手間がかからないもの370点を削除。ぴぽや倉庫 249点／OpenGameArt の CC0 素材 381点。アイコン・部品など1点ずつの小さな絵を多く含む） | 1点ずつのURL・作者は `assets-src/pixel-reference/MANIFEST.md` と `manifest.csv`。主な入手元: https://pipoya.net/sozai/ ・ https://opengameart.org/ | 2026-09-30 | 元ファイルは `assets-src/pixel-reference/`（描き方の参考・キャラを組み立てる部品）。**ゲームには反映していない** | CC0 は 199 ページすべてを 2026-09-30 に読み直して確認。ぴぽやは無料素材利用規約と各 readme（写しは `assets-src/pixel-reference/LICENSES/`）: 商用利用可・加工可・ゲームへの組み込み可・無償の再配布可（規約とともに）、素材としての販売は禁止。説明文の全文を読み、既存のゲームの絵・既存のゲームのために作られた絵・既存作品に似せた絵・由来があいまいな絵・AIや3D由来の絵を外した。全年齢に合わない絵（下着・水着など）も外した（`assets-src/pixel-reference/README.md`） | 不要（使う場合は、お礼として README・ゲーム内クレジットに書く） |
| FluidR3 Mono GM サウンドフォント（`FluidR3Mono_GM.sf3`。npm `@librescore/sf3` 0.8.0 に同梱） | https://www.npmjs.com/package/@librescore/sf3 （原典: Frank Wen「Fluid (R3) GM」、Michael Cowgill による Mono 版） | 2026-09-30 | BGMの録音音源。ゲームで使う楽器（GMの約60種＋ドラム7セット。2026-10-02に民族楽器を追加）だけを `tools/soundfont/trim-soundfont.mjs` で切り出し、`src/audio/soundfont/game.sf3`（約3.3MB）としてゲームに同梱。元ファイルは `assets-src/soundfont/` | MITライセンス（`assets-src/soundfont/LICENSE-FluidR3.md`）。商用利用・改変・再配布・ゲームへの組み込みは可。**著作権表示と許諾文を配布物に含める条件**あり（`public/licenses/FluidR3-GM-MIT.txt` をゲームに同梱、README にも表記）。同梱のサンプルは、パブリックドメインの素材と作者本人の録音、Ethan Winer 氏・Michael Schorsch 氏の提供分 | 必要（README・ゲーム内クレジットに「Fluid (R3) GM SoundFont © Frank Wen / Mono版 © Michael Cowgill（MIT）」と書く） |
| spessasynth_lib / spessasynth_core（サウンドフォント再生ライブラリ。npm） | https://github.com/spessasus/spessasynth_lib | 2026-09-30 | BGMの再生（`src/audio/sampled-engine.ts`） | Apache-2.0。商用利用・改変・再配布は可。ライセンス文を同梱する条件あり（`public/licenses/spessasynth-Apache-2.0.txt`） | 必要（README に表記） |
| Neural Amp Modeler Core（WASM版 `@opendaw/nam-wasm`。npm） | https://github.com/sdatkinson/NeuralAmpModelerCore （WASM版: https://www.npmjs.com/package/@opendaw/nam-wasm ） | 2026-09-30 | 作曲ソフトのアンプシミュレーター（`src/audio/nam/`）。作曲ソフト（`tools/composer/`）にだけ埋め込み、ゲーム本体には入れない | MITライセンス（© 2023 Steven Atkinson）。商用利用・改変・再配布は可。著作権表示と許諾文を含める条件あり。.namモデルは同梱していない。利用者が読み込むモデルは、モデルごとに配布元の規約（商用利用・再配布）を確認する。ゲームにはモデルを入れない | 必要（README に表記） |
| NAMの見本モデル3つ（NeuralAmpModelerCore の `example_models/` の `A2.nam`・`my_model.nam`・`wavenet.nam`） | https://github.com/sdatkinson/NeuralAmpModelerCore （コミット 0b3d3c9） | 2026-09-30 | 作曲ソフトの同梱アンプ（ハイゲインアンプA・B、ベース用プリアンプ）。元ファイルは `assets-src/nam-models/`。ゲーム本体には入れない | リポジトリ全体が MITライセンス（© 2023 Steven Atkinson）で、`example_models/` に別の規約はない。商用利用・改変・再配布は可。著作権表示と許諾文を含める（`assets-src/nam-models/LICENSE-NeuralAmpModelerCore.txt`、`public/licenses/NeuralAmpModelerCore-MIT.txt`）。モデル内の機材メーカー名は画面に出さない | 必要（README に表記） |
| Electron（デスクトップ版の土台）・Anthropic TypeScript SDK（AI作曲の通信）・Model Context Protocol SDK（コネクタ。開発用） | https://www.electronjs.org/ ・ https://github.com/anthropics/anthropic-sdk-typescript ・ https://github.com/modelcontextprotocol/typescript-sdk | 2026-09-30 | デスクトップ版（`desktop/`）とコネクタ（`tools/mcp/`）。ゲーム本体には入れない | すべて MIT（Electron に同梱の Chromium は、各部品のライセンスが `LICENSES.chromium.html` として配布物に入る）。商用利用・再配布は可。ライセンス文を配布物に含める（`desktop/copy-licenses.mjs` が `licenses/` にそろえる） | 必要（デスクトップ版の「ヘルプ」→「ライセンス」） |
| LAME（lamejs、npm `@breezystack/lamejs` 1.2.7）・文字フォント Orbitron と JetBrains Mono（npm `@fontsource`） | https://lame.sourceforge.net/ ・ https://github.com/shijinyu/lamejs ・ https://fonts.google.com/specimen/Orbitron ・ https://www.jetbrains.com/lp/mono/ | 2026-09-30 | デスクトップ版だけ（MP3 の書き出し・画面の英数字の文字）。ゲーム本体には入れない | LAME: LGPL-3.0。商用可。条件（部品の説明による）: 本体と別ファイルで使う・LAME を使っていることと入手先を示す・改変したら公開する（改変していない）。LGPL/GPL の本文と表示を `licenses/` に同梱。フォント: SIL OFL 1.1（商用・同梱可。フォント単体の販売は不可。ライセンス文を同梱） | 必要（「ヘルプ」→「ライセンス」） |

## 条件つきで使える素材（元の画像はリポジトリに置かない）

| 素材名 | 入手元 | 確認日 | 置き場 | 規約の要点 | クレジット |
|---|---|---|---|---|---|
| ドット絵世界（Pixel Art World）のタイルセット・キャラ素材（ツクール用の表記がないもの） | http://yms.main.jp （規約: https://yms.main.jp/page-s1/terms.html ） | 2026-09-30 | **リポジトリには元の画像を置かない**（公開リポジトリに置くと「そのままの素材を配る」ことになるため）。素材の一覧・URL・判定は `docs/design/yms-dotworld-catalog.md`。**まだゲームには反映していない** | 編集可、商用可、二次配布は禁止。ツクール用の表記がある素材はツクールでの制作専用なので使えない。サンプルマップは使用NG。作者さんへの問い合わせの答え（2026-09-30、旭さん経由）: ツクールの素材以外は使ってよい、商用のゲームとして配るのは「配る」に含まれない、ダメなのは素材をそのままの形で配ること。→ 使うときは作者のサイトから取得し、加工したものだけをゲームに組み込む | **必要**（配布するときはスタッフロールなど1か所に「ドット絵世界 http://yms.main.jp」） |

## モンスター・悪魔・天使・神・神話・聖書の絵（2026-10-01、合計10,253枚）

| 素材 | 置き場 | 規約の要点 | クレジット |
|---|---|---|---|
| ぴぽや「ポップモンスターイラスト素材（Pipoya RPG Monster Pack）」274枚 | `assets-src/monster-illustrations/01-pipoya/`（同梱の説明は `LICENSES/`） | ぴぽや無料素材利用規約: 商用可・加工可・無償の再配布は条件つきで可・素材としての販売は不可 | 不要 |
| OpenGameArt の絵 315枚（115ページ） | `assets-src/monster-illustrations/02-opengameart/` | CC0／CC-BY 3.0・4.0／OGA-BY 3.0（2026-10-01 に全ページを読み直し）。AI・既存ゲーム由来・3D・ドット絵は除外 | CC-BY・OGA-BY の140枚は必要（`assets-src/monster-illustrations/CREDITS.md`） |
| 美術館のパブリックドメイン作品 9,664枚（メトロポリタン 5,680・NGA 1,638・SMK 1,341・クリーブランド 1,005。聖書・神話・悪魔・天使など） | `assets-src/monster-illustrations/03-museum-art/` | 画像は各館が CC0 で公開。昔の作品そのもので、聖書・宗教の主題を含むので、ゲームにそのまま出すかは人間が判断 | 不要 |

**まだゲームには反映していない。** 1枚ずつの入手元は `assets-src/monster-illustrations/manifest.csv`。

## 使わないと決めた素材（2026-10-01、モンスターの絵）

| 素材 | URL | 外した理由 |
|---|---|---|
| 素材屋『氏』のモンスター素材 | https://uzi-material.com/ （規約: https://uzi-material.com/service/ ） | 二次配布禁止（公開リポジトリに置けない）、AI学習等への使用禁止。ゲームでの利用自体は可（自作ゲーム・商用可、課金要素の強いゲームは不可、商用ならなるべく「氏家まさら／素材屋『氏』」と表記）。使うなら、AIで開発しているゲームへの組み込みと公開リポジトリへの配置を作者に確認してから |
| Free 30 Enemy characters pack（cogabushi） | https://cogabushi.itch.io/free-30-enemy-characters-pack | 再配布禁止（加工・トレースしたものも含む）、使えるのはダウンロードした本人だけ、作者がAIで作った画像と明記 |
| シカゴ美術館の画像 | https://www.artic.edu/ | 画像の自動取得に確認画面（Cloudflare）が出たので、回避せずに取得をやめた |

## AIで作った絵（2026-10-03、試作）

| もの | 置き場 | 使ったモデル（ライセンス） | 状態 |
|---|---|---|---|
| ドット絵の試作7体（スライム・ゴースト・ゴーレム・竜の子・コウモリの悪魔・スケルトン騎士・小悪魔） | `assets-src/ai-generated/trial-2026-10-03/` | PublicPrompts/All-In-One-Pixel-Model（CreativeML OpenRAIL-M）＋ latent-consistency/lcm-lora-sdv1-5（openrail++） | **ゲームには入れていない**。入れる前に、既存作品に似ていないかの確認と人間の確認が要る。1体（キノコ）は有名なキャラを連想させたので外した |
| RPGの戦闘の敵らしいドット絵の試作12体（牙オオカミ・よろいトカゲ兵・フードの亡霊・水晶ゴーレム・紫の怪鳥・亡者の王・呪われた騎士・大ダコ・赤衣の魔術師・翼の魔像・黒い大グモ・沼の獣。64×64・16色） | `assets-src/ai-generated/trial-2026-10-03-rpg/` | 同上。背景の切り抜きに rembg（MIT）＋ isnet-general-use（Apache-2.0）を使用 | **ゲームには入れていない**。入れる前に、既存作品に似ていないかの確認と人間の確認が要る。3枚（火のサラマンダー2枚・角のある緑の怪物1枚）は有名なキャラを連想させるおそれがあるので外した |
| `/make-art` の見本（フィールド用キャラ5人・登場人物の全身の絵3人） | `assets-src/ai-generated/2026-10-03-make-art-examples/` | 全身の絵: stable-diffusion-v1-5（CreativeML OpenRAIL-M）＋ LCM-LoRA（openrail++）、切り抜きに rembg（MIT）＋ isnet-general-use（Apache-2.0）。フィールド用キャラは手描きの型に色を当てはめたもの（AIはデザイン画の色の参考だけ） | **ゲームには入れていない**（見本）。名前は仮 |
| 2026-10-04 | 敵の絵（雑魚・ボス、`assets-src/monsters/`。名簿 `tools/pixel-art/ai-gen/monster-roster.json`） | Stable Diffusion 1.5（CreativeML OpenRAIL-M）の下絵 → sfcize.py → 手直し → ドット絵エディタ | 既存作品に似ていないかを1体ずつ目で確認。顔は右向き |

## 素材の置き場
- 元ファイル: `assets-src/`（規約の写しも一緒に置く）
- ゲームに読み込む形（色番号のRLEなど）に変換したもの: `src/game/art/`

## メモ
- 2026-09-30: BGMを録音音源で鳴らすため、サウンドフォントを探した。**GeneralUser GS**（ライセンスは商用利用可だが、作者自身が「サンプルの出どころは100%確認できていない」と明記）は、出どころが不明確なため使わなかった。**MuseScore General**（MIT・一部CC0/PD、出どころが明記）は40MBで大きすぎたため見送り。**FluidR3 Mono GM**（MIT、出どころの明記あり）を採用した。より高品質にしたくなったら、MuseScore General Lite（約40MB）への差し替えを検討する（容量予算は人間が拡大を許可済み）。
- 2026-09-29: 人間から「ぴぽや倉庫（https://pipoya.net/sozai/ ）の無料素材を使う、または参考にする」との指示があった。ただし、この作業環境のネットワークからはpipoya.netに接続できず、素材の取得も規約の確認もできなかった。人間が素材をダウンロードして `assets-src/pipoya/` に置いた時点で、規約（素材に付属のreadmeなど）を確認し、上の表に記録する。
- 2026-09-30: パソコンのClaude Code＋Chrome拡張で、ぴぽや倉庫の規約ページと素材ページを確認し、上の2点を取得した（ダウンロード・展開とも人間の承認済み）。
- 2026-09-30: ぴぽや素材の、生成AI・AI学習・AIが作った作品での利用についての記述を確認した。**結果: 記述なし**（禁止も制限も、許可の明記もない）。
  - 確認した範囲: (1) 素材利用規約 https://pipoya.net/sozai/terms-of-use/ の本文全体（冒頭の「素材利用規約」から末尾の「素材利用許諾者・許諾作品」の表記例まで。無料素材・有料素材・支援サイト限定素材の各規約と特殊事項を含む。約1.1万字）。(2) `assets-src/pipoya/pipo-map001/readme.txt`、`assets-src/pipoya/pipo-map001plus/readme.txt`
  - 確認の方法: Chromeで全文を読んだうえで、本文を取得して「AI」「ＡＩ」「人工知能」「生成」「学習」「機械」「データセット」「ディープ」「深層」「NFT」などの語を検索した
  - 検索に当たったのは「学習」の2か所だけで、どちらも有料素材・支援サイト限定素材の「Scratchでの利用について」にある、購入者自身の学習目的でローカル環境で使うことの話。AIとは関係ない
  - 規約には「予告なく追加変更する場合がある」とあるため、素材を追加で使うときや公開前には、あらためて確認する

## 使わないと決めた素材（2026-09-30 確認）
人間から紹介された Seliel the Shaper（Mana Seed）の素材。Chromeで価格と Mana Seed User License（https://selieltheshaper.weebly.com/user-license.html ）を確認した。

| 素材名 | URL | 価格 | 判断 |
|---|---|---|---|
| Iconic Homestead | https://seliel-the-shaper.itch.io/iconic-homestead | 有料（19.99ドル〜） | 使わない |
| Muddy Cave | https://seliel-the-shaper.itch.io/muddy-cave | 有料（19.99ドル〜） | 使わない |
| Gentle Forest | https://seliel-the-shaper.itch.io/gentle-forest | 無料（0ドル〜。払うと色違いが増える） | 使わない |

理由: 規約の「No GenAI」条項が、AIが作った絵・文章・コードなどと同じ作品で使うことを、例外なく禁じている。このゲームはAI（Claude）がコード・文章・絵を作っているため、無料・有料を問わず条件を満たせない。また Gentle Forest の無料版の色は、既存作品（聖剣伝説3）の各ステージを参考にしたと明記されており、CLAUDE.md 1-1 の点でも避ける。作者の意向を尊重し、技法の参考にもしない（人間の了承済み）。

## 使わないと決めた素材（2026-09-30、ドット絵ライブラリ500枚を選ぶときに外したもの）
既存作品のまね（CLAUDE.md 1-1）や規約・品質の理由で外した主なもの。どれも CC0 だが使わない。

| 素材 | URL | 外した理由 |
|---|---|---|
| 12 Public Domain Boss Sprites | https://opengameart.org/content/12-public-domain-boss-sprites | 画像変換AI（DeepStyle）を使ったと書かれている |
| Versatile 255 tile pixel art pack | https://opengameart.org/content/versatile-255-tile-pixel-art-pack | 既存の有名RPGから着想したと書かれている |
| RPG Town Pixel Art Assets | https://opengameart.org/content/rpg-town-pixel-art-assets | 既存の有名RPGに強く影響を受けたと書かれている |
| 16x16 Overworld Tiles | https://opengameart.org/content/16x16-overworld-tiles-0 | 既存のゲームに着想を得たと書かれている |
| isaiah658's Pixel Pack #1 | https://opengameart.org/content/isaiah658s-pixel-pack-1 | 既存のゲームに着想を得たと書かれている |
| Eyeball boss / Gosoythoth mimic / Walking ice golem | https://opengameart.org/content/eyeball-boss ほか | 既存のゲームや特定の絵を元にしたと書かれている |
| Spring monster pack | https://opengameart.org/content/spring-monster-pack | ツクールの標準素材を含む |
| 2D Retro Baddie Sprites / Knight Enemy / Top Down Adventure Assets / RPG Art Pack | https://opengameart.org/content/2d-retro-baddie-sprites ほか | 作者の公開済みゲームで使われた絵（1-1 を厳しめに解釈） |
| Stalagmite monster | https://opengameart.org/content/stalagmite-monster | 既存のTRPGの魔物を元にしたと書かれている |
| Dungeon Crawl の32×32タイル | https://opengameart.org/content/dungeon-crawl-32x32-tiles-supplemental ほか | 既存のゲームの絵そのもの |
| RotMG Enemy | https://opengameart.org/content/rotmg-enemy | 既存のゲームの絵 |

## 使わないと決めた素材（2026-09-30、BGM）

| 素材 | URL | 外した理由 |
|---|---|---|
| Shade さんの無料曲「RoughEdge20240822」 | https://booth.pm/en/items/6038821 | 規約が「常識の範囲内でお楽しみください」だけで、ゲームへの使用・再配布・学習に使ってよいかが不明 |
| Shade BGM 素材集 VOL1・VOL2 | https://booth.pm/ja/items/1185169 ・ https://booth.pm/ja/items/1185182 | 有料（人間の承認が必要）。再配布の可否は同梱の規約を読まないと分からない。調べた内容は `docs/sound/reference-shade-bgm.md` |
| 日本一フリーBGM の曲（約1万2千曲） | https://nihonichi-bgm.com/ （規約: https://nihonichi-bgm.com/terms/ 、2026-09-30 確認） | **学習（音の作りを数値で測る）だけに使い、ゲームには入れない。** 規約上はゲームへの組み込み・商用利用は可、再配布・販売と誹謗中傷を含む利用は禁止。ただし全曲が生成AI（Suno AI）製で、サイト自身が権利の保証をせず、既存曲と似る可能性を認めているため、オリジナル曲の方針（`roles.md` 3-7）と 1-1 から使わない。mp3 はリポジトリに置かない（二次配布になるため）。測った数値と学んだことは `docs/sound/reference-nihonichi-bgm.md` |

## 使わないと決めた素材（2026-09-30、ドット絵ライブラリ2を選ぶときに外したもの・1回目から差し替えたもの）
説明文の全文を読み直して外した主なもの。どれも CC0 だが使わない。

| 素材 | URL | 外した理由 |
|---|---|---|
| Gnomes / Skeletons Rework / Barrels (Mage City Arcanos remix) / Cave Entrance / Mushroom Houses | https://opengameart.org/content/gnomes ほか | 既存のゲーム（Stendhal）のために作られた絵。1回目の500枚から3枚を差し替えた |
| Eye of Sender / Eye of Sender Animated | https://opengameart.org/content/eye-of-sender ほか | 既存のゲームの品物の名前のもじり。1回目から1枚を差し替えた |
| 8bit NES Big Slime Monster / Slime (Radomir Dopieralski) | https://opengameart.org/content/slime-4 ほか | 元の作者でない人が上げた絵を元にしていて、元の規約が確かめられない。1回目から1枚を差し替えた |
| Main art from Monster RPG 2 / Frogatto / The Battle for Wesnoth 関連 / FLARE 用の絵 / Glitch の絵 | https://opengameart.org/content/main-art-from-monster-rpg-2 ほか | 既存のゲームの絵、または既存のゲームのために作られた絵 |
| 50+ Monsters Pack 2D | https://opengameart.org/content/50-monsters-pack-2d | 見た目が有名な作品の生き物に似ている（同じ作者の別のパックに、その作品に似せたと書かれている） |
| Dragon Maniac & Friends | https://opengameart.org/content/dragon-maniac-friends | 竜がディズニーのキャラクターに似ていると作者が書いている |
| Gothicvania 各パック / Crypt of Dracula NES / Tiny Zelder clone / Legend of Faune / TinyRPG Stranger Forest | https://opengameart.org/content/gothicvania-town ほか | 既存の作品に似せた・寄せたと書かれている |
| Animated Bird Characters / Blue Lizard / Christmas Village / Helgi / Wacky EGA portraits / Kica's Enemy Pack / Witchy Bizness | https://opengameart.org/content/animated-bird-characters ほか | 作者の公開済みゲーム・ゲームジャム作品・制作中のゲームで使われた絵 |
| Tasen soldier / Bird-like RPG character / Trolls (Wesnoth 準拠) | https://opengameart.org/content/tasen-soldier-for-rpg-maker-mv ほか | 既存のゲームの種族・絵柄・規格に合わせた絵 |
| 12 Public Domain Boss Sprites / 25 Portrait pixel art pack / Ogre / 4 summoning circles | https://opengameart.org/content/12-public-domain-boss-sprites ほか | 画像変換AI・人物生成AI・3D描画から作った絵、またはドット絵でない |

## 使わないと決めた素材（2026-09-30、参考素材1000点を選ぶときに外したもの）

| 素材 | URL | 外した理由 |
|---|---|---|
| Assets for Tuxemon | https://opengameart.org/content/assets-for-tuxemon | 既存のゲーム（Tuxemon）の絵 |
| CC0 herb icons / Chick / CC0 leggings icons / Explosion animations | https://opengameart.org/content/cc0-herb-icons ほか | 既存のゲーム（Stendhal・FLARE・Frogatto）のための絵、またはそこから取った絵 |
| 16x16 echinoderms / Chain insect / Jump and run tileset 24x24 | https://opengameart.org/content/16x16-echinoderms ほか | Minecraft 用に作った絵、または Minecraft に似せた絵 |
| Brackeys game jam pack / Gude Jump n Run / Pink Knight / Horde Corp ほか | https://opengameart.org/content/brackeys-game-jam-20221-pack ほか | 公開済みゲーム・ゲームジャム作品・既存作品に着想を得たと書かれたゲームの絵 |
| Slime (slime-4) | https://opengameart.org/content/slime-4 | 元の作者でない人が上げた絵で、元の規約が確かめられない |
| Procedural sword/potion icons / Planet surface skyboxes | https://opengameart.org/content/procedural-sword-icons ほか | 手で描いた絵ではなく、プログラムで生成した絵 |

## ドット絵の練習で見た参考素材（2026-10-03）
練習（模写・なぞり）で見た絵は、すべて `assets-src/pixel-reference/` の無料素材（CC0・ぴぽや）。**練習の成果（`assets-src/pixel-practice/` の模写・なぞり）はゲームに入れていない**。ゲームに入れた雑魚の敵8体（`tools/pixel-art/mobs.mjs`）は一から描いた自作で、参考素材の絵は写していない。
| GeneralUser GS 2.0.3（`GeneralUser-GS.sf2`、約32MB。作曲ソフト用の音源の候補） | https://github.com/mrbumpy409/generaluser-gs （作者: S. Christian Collins、https://www.schristiancollins.com/generaluser） | 2026-10-07 | 作曲ソフトの録音音源の聴き比べ用。`assets-src/soundfont/` に置いた。作曲ソフトに2つとも埋め込み、画面の「録音音源」で切りかえて使う（書き出しは `node tools/composer/song.mjs build … --wav --soundfont gu`）。**ゲーム（`game.sf3`）には入れていない**（作曲ソフトの画面でだけ選べる） | 独自の許諾（`assets-src/soundfont/LICENSE-GeneralUserGS.txt`）。商用の音楽制作・ソフトへの組み込み・改変・再配布は可。ただし作者自身が「含まれるサンプルの出どころを100%は保証できない（市販のサウンドフォントやサンプルCDからのものはない）」と書いている。**ゲームに入れて配布するなら、このリスクを人間（旭さん）が了承してから** | 不要（入れるなら感謝の表記が望ましい） |
| VSCO 2 Community Edition（Versilian Studios。オーケストラ。作曲ソフト用の音源 `orchestra.sf3`） | https://versilian-studios.com/vsco-community/ （GitHub: sgossner/VSCO-2-CE、LICENSE 確認 2026-10-13） | 2026-10-13 | 伸ばす音（弦の独奏・合奏、ホルン・トランペット・トロンボーン・チューバ、フルート・オーボエ・クラリネット・ファゴット・ピッコロ、オルガン）と、ハープ・ティンパニ・マリンバ・グロッケンの録音を、`tools/soundfont/build-orchestra.mjs` で選んで SoundFont に変換（約18MB。元の約870MBは `assets-src` に入れない。環境変数 VSCO で場所を渡す）。作曲ソフト専用で、ゲーム本体（`game.sf3`）には入れていない | CC0（商用・加工・再配布 可）。クレジットは求められているが義務ではない | 任せる（README に「VSCO 2 Community Edition by Versilian Studios」と記載） |
| Salamander Grand Piano V3（作曲ソフト用のピアノ音源 `piano-salamander.sf3`） | https://github.com/sfzinstruments/SalamanderGrandPiano （作者: Alexander Holm。LICENSE 確認 2026-10-13） | 2026-10-13 | 全88鍵のうち3半音ごとの録音を、強さ6（弱）・13（強）の2層だけ使い、モノラル・約7秒に切って変換（約3.4MB）。作曲ソフト専用で、ゲーム本体には入れていない | CC BY 3.0（商用・改変可）。**作者 Alexander Holm のクレジット表記が必要** | **必要** |
| FreePats「Clean Electric Bass YR」（指弾き・ピック弾き。作曲ソフト用のベース音源） | https://freepats.zenvoid.org/ElectricGuitar/clean-electric-bass.html （GitHub: freepats/electric-bass-YR。録音: Andrea Biasior、Yamaha RBX） | 2026-10-07 | 元のSFZを `tools/soundfont/build-bass.mjs` で小さなSF3（約0.6MB。2026-10-08に鍵域を21〜84へ拡張し、A2より上の音も鳴るよう直した）に変換し、GMのエレキベース（33・34）を入れかえる。元は `assets-src/soundfont/extra/src/electric-bass-yr/`、変換後は `assets-src/soundfont/extra/bass-*.sf3`。作曲ソフトの画面「ベース音源」で選ぶ。**ゲームには入れていない** | CC0 1.0（パブリックドメイン）。商用・改変・再配布・ゲームへの組み込みは可。表記は不要 | 不要 |
| Muldjord Kit（生ドラム。作曲ソフト用のドラム音源） | https://github.com/sfzinstruments/DrumGizmo.MuldjordKit （原典: Lars Muldjord / DrumGizmo、SFZ化: sfzinstruments） | 2026-10-07 | 16本のマイク録音を `tools/soundfont/build-drums.mjs` で「近接マイク＋オーバーヘッド＋部屋」のステレオにまぜ、強さ4〜5層・必要な長さだけ切り出して、SF3（約3.1MB）にした。GMドラムの 0・8・16・32 のキットで、鳴らすキーだけ入れかえる。設定ファイルは `assets-src/soundfont/extra/src/muldjord/Data/`、録音（約340MB）はgitに入れず、変換結果は `assets-src/soundfont/extra/drums-muldjord.sf3`。作曲ソフトの画面「ドラム音源」で選ぶ。**ゲームには入れていない** | CC BY 4.0（`assets-src/soundfont/extra/src/muldjord/LICENSE`）。商用・改変・再配布は可。**作者 Lars Muldjord のクレジット表記が必要**（加工したことも書く）。ゲームに入れるときは、ゲーム内クレジットと README に「Muldjord Kit © Lars Muldjord (CC BY 4.0)。ミックス・切り出しの加工あり」と書くこと | 必要（ゲームに入れる場合） |
| 使わない: Meatbass（Karoryfer、ウッドベース） | https://www.kvraudio.com/product/meatbass-by-karoryfer/details | 2026-10-07 | GPL 3 のため、ゲームに入れる素材としては避ける | — | — |
| Sneakybass（Karoryfer、ウッドベース。作曲ソフトの「ジャズ」ベース） | https://github.com/sfzinstruments/karoryfer.sneakybass | 2026-10-07 | リポジトリのライセンス表記が CC0 と確認できたので、`tools/soundfont/build-bass.mjs jazz` でSF3（約1.2MB）にした。`assets-src/soundfont/extra/bass-jazz.sf3`。**ゲームには入れていない** | CC0（クレジット不要） | 不要 |
| Black And Green Guitars（Karoryfer Samples。Gretsch Anniversary〔緑〕と Hofner Club〔黒〕の生ギター。作曲ソフトの「ギター音源」） | https://github.com/sfzinstruments/karoryfer.black-and-green-guitars （コミット b3b3249） | 2026-10-11 | リポジトリの LICENSE が CC0 1.0、readme に「Royalty-free for all commercial and non-commercial use」と確認できたので、`tools/soundfont/build-guitar.mjs` で twang の録音（ラウンドロビン1番目・強さ3段・mono・Vorbis圧縮）を SF3（Gretsch 5.6MB・Hofner 3.7MB）にした。GMのジャズギター(26)・クリーンギター(27)を入れかえる。`assets-src/soundfont/extra/guitar-gretsch.sf3`・`guitar-hofner.sf3`。ライセンス文と readme の写しも同じ場所。**ゲームには入れていない** | CC0（クレジット不要。録音・写真は Brian Wood） | 不要 |
| Martin HD-28 のアコギ（2017年製のスチール弦アコースティックギター。作曲ソフトの「録音のアコギ」patch `martinGuitar`） | https://github.com/sfzinstruments/Discord-SFZ-GM-Bank の「Discord GM/Melodic/026-Acoustic Guitar (steel)」（コミットは `assets-src/soundfont/src/martin-hd28-learman/COMMIT.txt`） | 2026-12-21 | もとの SFZ の先頭に「License: Creative Commons CC0」と書かれている（録音・マッピング: Jeff Learman）。録音した本人が KVR の掲示板で「自分で公開したので CC0 で間違いない」と書いている。1音ずつの録音15個（E2〜B5・3半音おき・強さ1段・mono）を `tools/soundfont/sfz-to-sf3.mjs` で SF3（0.53MB・番号 359）にした。`assets-src/soundfont/extra/martin-acoustic.sf3`。元の WAV と SFZ は `assets-src/soundfont/src/martin-hd28-learman/`。**ゲームには入れていない** | CC0（クレジット不要。録音は Jeff Learman） | 不要 |
| Virtuosity Drums（ジャズ用の生ドラム。作曲ソフトの「ジャズ」ドラム） | https://github.com/sfzinstruments/virtuosity_drums | 2026-10-07 | CC0。`tools/soundfont/build-drums-jazz.mjs` でマイクをまぜ、SF3（約2.9MB）にした。`assets-src/soundfont/extra/drums-jazz.sf3`。**ゲームには入れていない** | CC0（クレジット不要） | 不要 |
| ジャンル別のベース・ドラム（ロック／メタル／J-POP） | 上の FreePats ベース（ピック・指弾き）と Muldjord Kit | 2026-10-07 | 同じ録音に、音量バランスとEQを変えただけのもの（`build-bass.mjs`・`build-drums.mjs` の PROFILES）。`bass-rock/metal/jpop.sf3`、`drums-rock/metal/jpop.sf3` | ベースは CC0。ドラムは Muldjord Kit と同じ CC BY 4.0 | ドラムは必要（ゲームに入れる場合） |
| ドラム「スープラ」（乾いた金属スネア寄せ。作曲ソフトの「ドラム音源」） | 上の Muldjord Kit | 2026-10-08 | 同じ録音に、スネアだけ別のEQ（400Hz付近を引き、5.5kHzを持ち上げ）・短い余韻・部屋の鳴りを減らす設定をかけたもの（`build-drums.mjs` の PROFILES の supra）。`drums-supra.sf3`（約2.6MB）。特定の実機の録音ではなく、あくまで音色を寄せた近似。**ゲームには入れていない** | Muldjord Kit と同じ CC BY 4.0 | 必要（ゲームに入れる場合） |
| タム（ロートタム・キャノンタム・インチ違い。作曲ソフトの「オーケストラ音源」の GM 117〜119） | 上の Muldjord Kit の録音のタム（Tom1〜4） | 2026-10-13 | `tools/soundfont/toms-real.mjs`。録音を音程の測定→鍵盤の高さに合わせて音程をずらし、キャノン＝余韻短縮・高域を丸め、ロート＝打った直後の音程の動きを加えた。`orchestra.sf3` に収録。**ゲームには入れていない** | Muldjord Kit と同じ CC BY 4.0 | 必要（ゲームに入れる場合） |
| バスドラのトリガー・インパクト（`orchestra.sf3` の GM 120・121） | 計算で作った音（`tools/soundfont/toms-synth.mjs`。録音素材なし） | 2026-10-13 | 素材の権利なし | 自作 | 不要 |
| 使わない: Salamander Drumkit（CC BY-SA 3.0）、Big Rusty Drums（CC0、2.3GB） | https://github.com/endolith/Salamander-Drumkit | 2026-10-07 | 前者は改変したサンプルを同じ条件（SA）で公開する義務があり、扱いにくい。後者は容量が大きく、クセの強い古い機材のため見送り | — | — |



## シンセ音色の音源（作曲ソフト専用）
- `assets-src/soundfont/extra/synths.sf3`: FluidR3（MIT。記録済み）から、シンセ系の音色（GM 38・39・50・51・80〜103の一部）だけを切り出したもの。作曲ソフトの書き出しだけで使い、ゲームには入れていない。

## 使わないと決めた素材（2026-10-11、アンプシミュレーターのモデル）

| 素材 | URL | 外した理由 |
|---|---|---|
| TONE3000 のアンプ・ペダルのキャプチャ（`.nam`）の多く（ライセンス表記「T3K」） | https://www.tone3000.com/ | 「再アップロード・再配布は作者の許可が必要」。作曲ソフトに埋め込んで配る形になるので使えない。ダウンロードにもログインが必要な可能性が高い（アカウント作成は人間の判断） |
| pelennor2170/NAM_models（コミュニティのキャプチャ集） | https://github.com/pelennor2170/NAM_models | ライセンスが GNU GPL v3。作曲ソフトへの埋め込みは、ソフト全体への GPL の適用が必要になるおそれがあるので、人間の判断を待つ（今は使わない） |

## 作曲ソフト用の追加音源（2026-10-14、Suno との差を調べたときに足したもの。作曲ソフト専用で、ゲーム本体 `dist/` には入れていない）
調べと変換の詳細は `docs/sound/band-ensemble/suno-gap-and-sources.md`。変換後の SF3 は `assets-src/soundfont/extra/`、規約の本文・README の写しは `assets-src/soundfont/extra/src/licenses/`。**どれも耳での確認は未実施（数値で無音でないこと・音程のみ確認）。**

| 素材 | URL | 入手日 | 使い方 | 規約 | クレジット |
|---|---|---|---|---|---|
| FSBS Electric Guitar（Fender 基本機種の直接録音。direct・clean bridge small・jazz bridge small） | https://freepats.zenvoid.org/ElectricGuitar/clean-electric-guitar.html | 2026-10-14 | `tools/soundfont/build-fsbs.mjs` で SF3 に変換。`guitar-fsbs-direct.sf3`・`guitar-fsbs-clean-small.sf3`・`guitar-fsbs-jazz-small.sf3`（GM 27・27・26 を入れかえる）。direct はアンプ（NAM）に通す前提 | CC0 1.0（各版の README とライセンス文で確認） | 不要 |
| FSBS Electric Guitar の歪み版（dist2） | 同上 | 2026-10-14 | `guitar-fsbs-dist2.sf3`（GM 30）。禁止音（「みんなで」の曲の歪みギター）には使わない | 同じシリーズが CC0。この版の README の写しは保存できていない（元の入手元で再確認すること） | 不要 |
| Emilyguitar（Karoryfer Samples、D. Smolken。Epiphone Emily the Strange の直接録音） | https://github.com/sfzinstruments/karoryfer.emilyguitar | 2026-10-14 | `tools/soundfont/sfz-to-sf3.mjs` で `guitar-emily.sf3`（GM 27） | CC0 1.0（LICENSE 本文を確認） | 不要 |
| Shinyguitar（Karoryfer Samples、D. Smolken。アーチトップの電気ギター。ピックアップ録音〔electric_one〕を使用。4層×ラウンドロビン） | https://github.com/sfzinstruments/karoryfer.shinyguitar | 2026-10-15 | `tools/soundfont/sfz-to-sf3.mjs`（--rr 2 --q 6）で `guitar-shiny.sf3`（GM 27）。作曲ソフトの `--guitar shiny`。マイク録音〔acoustic_one〕は `guitar-shiny-acoustic.sf3`（`--guitar shiny-acoustic`。アコギ代わり。2026-10-15） | CC0 1.0（LICENSE 本文を確認。readme に「royalty-free for all commercial and non-commercial use」。写しは `assets-src/soundfont/extra/LICENSE-karoryfer-shinyguitar-CC0.txt`） | 不要 |
| David Fau Casquel's Impulse Responses（ギターのキャビネット／アンプのインパルス応答6つ。作者本人が作成） | https://archive.org/details/ImpulseResponses （musical-artifacts.com/artifacts/156） | 2026-10-15 | 元ファイルは `assets-src/ir/david-fau-casquel/`。`tools/soundfont/build-cab-irs.py` で約93ミリ秒に切って `tools/composer/cab-irs.ts`（作曲ソフト専用。ゲーム本体には入れない）。fx の `{"type":"cabir","ir":"dfc-bestplugins"}` などで使う | CC BY 3.0（archive.org の licenseurl で確認） | **必要**: 「Impulse Responses by David Fau Casquel (CC BY 3.0)」。この IR を通した曲をゲームに入れるときは、ゲーム内クレジット（または README）に書く |
| 使わない: Bestplugins AMPS IR Pack 2 ほか同作者の「バンド名・アンプ名」のIR集 | https://archive.org/details/BestpluginsAmpsIRPack2 | 2026-10-15 | 規約は CC BY 3.0 だが、有名アンプ・バンドの音に寄せたもので、他人の録音から作った可能性があり出どころが不明確なため使わない | — | — |
| Growlybass（Karoryfer Samples。Squier Jazz Bass） | https://github.com/sfzinstruments/karoryfer.growlybass | 2026-10-14 | `sfz-to-sf3.mjs --shift -12` で `bass-growly.sf3`（GM 33） | CC0 1.0（LICENSE 本文を確認） | 不要 |
| VSCO 2 Community Edition の独奏コントラバス・ピチカート（Versilian Studios） | https://github.com/sgossner/VSCO-2-CE （Strings/Solo Contrabass/Pizz） | 2026-10-20 | 出だしの大きさをそろえた SFZ（`assets-src/soundfont/src/upright-vsco/upright.sfz`）から `sfz-to-sf3.mjs --program 33` で `bass-upright.sf3`（作曲ソフトの `--bass upright`＝ウッドベース） | CC0 1.0（LICENSE 本文を確認） | 不要 |
| VCSL（Versilian Community Sample Library）の小物打楽器（クラップ、タンバリン、カウベル、アゴゴ、カバサ、ギロ、クラベス、ウッドブロック、トライアングル、シェイカー、スレイベル、ベルツリー） | https://github.com/sgossner/VCSL | 2026-10-14 | `tools/soundfont/build-aux-percussion.mjs` で既存のドラム SF3 に足し、`drums-{rock,muldjord,jpop,metal,jazz,supra}-aux.sf3` にした | CC0 1.0（LICENSE を確認） | 不要（任意） |
| FreePats World Percussion（ボンゴ、コンガ、マラカス、カスタネット） | https://freepats.zenvoid.org/ | 2026-10-14 | 同上（`drums-*-aux.sf3` に組み込み） | CC0（LICENSE.txt を確認）。付属の picture.jpg だけ CC BY 4.0 だが使っていない | 不要 |
| Greg Sullivan E-Pianos（Wurlitzer EP200、Yamaha CP80、Hohner Pianet T。マッピング: kinwie） | https://github.com/sfzinstruments/GregSullivan.E-Pianos （作者: http://www.sullivang.net/） | 2026-10-14 | `sfz-to-sf3.mjs` で `epiano-wurlitzer-ep200.sf3`・`epiano-cp80.sf3`・`epiano-pianet-t.sf3` | **CC BY 3.0**（LICENSE 本文を確認。作者がクレジットを求めている） | **必要（ゲームに入れる場合）。案: 「Electric piano samples by Greg Sullivan (CC BY 3.0)」** |
| FreePats Upright piano KW（Kawai アップライト。small と bright） | http://freepats.zenvoid.org/Piano/acoustic-grand-piano.html#UprightKW | 2026-10-14 | `tools/soundfont/sf2-to-sf3.mjs` で `piano-upright-kw.sf3`・`piano-upright-kw-bright.sf3` | CC0（cc0.txt を確認） | 不要 |
| FreePats Spanish classical guitar（ナイロン弦） | http://freepats.zenvoid.org/Guitar/acoustic-guitar.html | 2026-10-14 | `guitar-nylon-spanish.sf3`（GM 24） | CC0（cc0.txt を確認） | 不要 |
| FreePats Drawbar / Percussive / Rock / Church organ emulation（setBfree・Aeolus の録音） | http://freepats.zenvoid.org/Organ/ | 2026-10-14 | `organ-drawbar.sf3`・`organ-percussive.sf3`・`organ-rock.sf3`・`organ-church.sf3`（GM 16〜19） | CC0（README に明記）。GPL のソフトで鳴らした録音だが、音そのものには及ばないという一般的な理解。法的な最終判断は人間 | 不要 |
| FreePats Synth pads（New age、Sweep、Bowed、Choir。ZynAddSubFX / Yoshimi で作成） | http://freepats.zenvoid.org/ | 2026-10-14 | `synth-pad-newage.sf3`（GM 88）・`synth-pad-choir.sf3`（91）・`synth-pad-bowed.sf3`（92）・`synth-pad-sweep.sf3`（95） | CC0（README に明記）。上のオルガンと同じ注意 | 不要 |
| FreePats Synth Lead（Square・Calliope・Fifths・Bass & Lead）。Zyn/Yoshimi・Hexter・Surge で作成（作者: Roberto、快乐爱的小精灵） | https://freepats.zenvoid.org/Synthesizer/synth-lead.html | 2026-10-14 | `tools/soundfont/sf2-to-sf3.mjs` で `synth-lead-square.sf3`（GM 80）・`synth-lead-calliope.sf3`（82）・`synth-lead-fifths.sf3`（86）・`synth-lead-bass.sf3`（87） | CC0（各 README に明記。写しは `src/licenses/README-freepats-synth-lead-*.txt`） | 不要 |
| FreePats Synth Bass（Synth Bass 1・Synth Bass 2＝DX7 BASS 1・Lately Bass＝TX81Z） / Synth Brass（Brass 1・Brass 2＝DX7 BRASS 7） / Synth Strings（1・2） | https://freepats.zenvoid.org/Synthesizer/ （synth-bass.html・synth-brass.html・synth-strings.html） | 2026-10-14 | `sf2-to-sf3.mjs` で `synth-bass-zyn.sf3`・`synth-bass-lately.sf3`（GM 38）、`synth-bass-dx7.sf3`（39）、`synth-brass-zyn.sf3`（62）、`synth-brass-dx7.sf3`（63）、`synth-strings-1.sf3`（50）、`synth-strings-2.sf3`（51） | CC0（各 README に明記。DX7 の音は Hexter／Dexed という自由ソフトで鳴らした録音） | 不要 |
| FreePats FM Piano 1・FM Piano 2（DX7 の電子ピアノ風。Hexter の録音） | https://freepats.zenvoid.org/ElectricPiano/synthesized-piano.html | 2026-10-14 | `sf2-to-sf3.mjs --first-only` で `epiano-fm-dx7.sf3`・`epiano-fm-bright.sf3`（GM 4） | CC0（README に明記） | 不要 |
| FreePats Piano FB（Francis Bacon の自動演奏ピアノ。ホンキートンク。small 版） | https://freepats.zenvoid.org/Piano/honky-tonk-piano.html | 2026-10-14 | `sf2-to-sf3.mjs` で `piano-honkytonk.sf3`（GM 3） | CC0（README に明記） | 不要 |
| FreePats Button Accordion HN（Hohner。録音: Jeff Stauffer、整形: michael02022） | https://freepats.zenvoid.org/Organ/accordion.html | 2026-10-14 | `sfz-to-sf3.mjs --loop` で `accordion-hohner.sf3`（GM 21）。リリース用の録音は読み捨て、ループの終点をファイル末尾の手前に直した SFZ（作業用）から変換 | CC0（README・LICENSE に明記） | 不要 |
| FreePats Glass（水のグラスを叩いた録音。Roberto） | https://freepats.zenvoid.org/ChromaticPercussion/glass.html | 2026-10-14 | `sf2-to-sf3.mjs` で `glass-water.sf3`（GM 8。セレスタの代わり。範囲は A4〜G6 だけ） | CC0（readme・cc0.txt を確認） | 不要 |
| **FreePats YDP Grand Piano（Zenph Studios の Yamaha Disklavier Pro の録音を元に Roberto が SoundFont 化）** | https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html （YDP-GrandPiano-SF2-20160804） | 2026-10-14 | `sf2-to-sf3.mjs --q 3 --first-only` で `piano-ydp-grand.sf3`（GM 0。9.96MB） | **CC BY 3.0**（同梱 txt の本文を確認: 元の「Zenph Studios Yamaha Disklavier Pro Piano Multisamples for OLPC」は CC BY、FreePats の加工も CC BY 3.0） | **必要（ゲームに入れる場合）。案: 「Grand piano samples: Zenph Studios (Yamaha Disklavier Pro, OLPC sound library) / SoundFont by Roberto, FreePats (CC BY 3.0)」** |
| VCSL（Versilian Community Sample Library）の TX81Z（Clavisynth・FM Piano・Piano 1）。ヤマハ TX81Z 実機の FM 音を Samplit で録音 | https://github.com/sgossner/VCSL | 2026-10-14 | WAV から作った SFZ を `sfz-to-sf3.mjs` で `keys-clavi-tx81z.sf3`（GM 7）・`epiano-tx81z-fm.sf3`・`epiano-tx81z-piano1.sf3`（GM 4）。ファイル名の音名がオクターブずれているため、実測（倍音検査）で +24 / 0 / +12 のずれを直してある | CC0 1.0（リポジトリの LICENSE 本文を確認） | 不要（任意で感謝） |
| VCSL のグロッケンシュピール・ビブラフォン（ハードマレット）・マリンバ・シロフォン（ミディアム）・ハンドチャイム・チェンバロ（フランス型 Harpsi2、イタリア型 Harpsichord_stop1） | https://github.com/sgossner/VCSL | 2026-10-14 | 同上で `glockenspiel-vcsl.sf3`（GM 9）・`vibraphone-vcsl.sf3`（11）・`marimba-vcsl.sf3`（12）・`xylophone-vcsl.sf3`（13）・`chimes-vcsl.sf3`（8）・`harpsichord-french.sf3`・`harpsichord-italian.sf3`（6）。VCSL の音名は 1 オクターブ低く書かれていたため、実測で +12 している。マリンバは録音レベルが低い（-15〜-68dB）ので、サンプルごとに音量をそろえた | CC0 1.0（同上） | 不要（任意で感謝） |
| VCSL のテナーサックス（Non-Vibrato）・カリンバ（Tanzania）・カホン | https://github.com/sgossner/VCSL | 2026-10-19 | `gen-vcsl-sfz.py`／手書きの SFZ（`assets-src/soundfont/src/cajon-vcsl/cajon.sfz`）を `sfz-to-sf3.mjs` で `sax-tenor-vcsl.sf3`（GM 66）・`kalimba-vcsl.sf3`（GM 108）・`cajon-vcsl.sf3`（GM 115。C3 付近＝低音・D3＝トーン・E3〜＝スラップ、強さ3層×2回ずつ）。作曲ソフト専用（ゲーム本体には入れない） | CC0 1.0（リポジトリの LICENSE 本文を確認） | 不要（任意で感謝） |
| **自作のシンセ音（アナログ風）**: ソーリード・スーパーソー・アルペジオ向けの短い音・ジュピター系ポリシンセ・シンセブラス・ストリングスマシン・ムーグ系ベース・アシッドベース | 外部の素材なし。`tools/soundfont/build-analog-synths.mjs` が、ソー波・パルス波（polyBLEP）→ ラダーフィルター → アンサンブルコーラスで合成 | 2026-10-14 | `synth-lead-saw.sf3`・`synth-lead-supersaw.sf3`・`synth-lead-arp.sf3`（GM 81）、`synth-poly-analog.sf3`（90）、`synth-brass-analog.sf3`（62）、`synth-strings-machine.sf3`（50）、`synth-bass-moog.sf3`（38）、`synth-bass-acid.sf3`（39） | 外部の著作物を含まない（このプロジェクトで書いたプログラムが作った波形）。実在のシンセの録音・プリセット・サンプルは使っていない | 不要 |

## 作曲ソフト用の追加素材（2026-10-20、人間「現代のロック・ラウドロックに必要なものを全部やって」「ジャズ、ケルト音楽、電子音楽、テクノポップ、ダンスミュージック、ボカロ向けの音源も追加して」。作曲ソフト専用で、ゲーム本体 `dist/` には入れていない）
規約は配布元のページと同梱のライセンス文で確認した。変換後の SF3 は `assets-src/soundfont/extra/`、IR は `assets-src/ir/`、NAM は `assets-src/nam-models/`。

| 素材 | URL | 入手日 | 使い方 | 規約 | クレジット |
|---|---|---|---|---|---|
| Dark Days のハイゲインアンプの NAM（トランジスタアンプ・ゲイン最大。アンプのみの `DI.nam`） | https://darkdays.net （直接配布の zip） | 2026-10-20 | `assets-src/nam-models/darkdays-ss-highgain-di.nam`。AIソングの amp `namDD`（キャビネットIRを通す前提）。画面では機材名を出さない | CC BY 4.0（同梱の LICENSE.txt。商用・改変・再配布可。作者名とリンク、変更したことの表示が条件） | **必要**: 「Amp capture by Dark Days — https://darkdays.net (CC BY 4.0)」。この NAM で書き出した曲を公開するときは、概要欄・ゲーム内クレジットに書く |
| Adventure Kid「AK-SPKRS」（ギターアンプ・スピーカーのキャビネットIR 36個。作者が自分の機材で録ったもの。箱の機種は書かれていない） | https://www.adventurekid.se/akrt/free-reverb-impulse-responses/ | 2026-10-21 | `assets-src/ir/adventure-kid/` → `cab-irs.ts`（名前 `ak-vintage-us-001` など）。クリーン〜クランチ向けの箱として耳で選ぶ | CC BY 4.0（ページの表示）。「ソフトに入れて再配布するときはどこかにクレジットを」と明記 | **必要**: 「Cabinet impulse responses by Kristoffer Ekstrand / Adventure Kid Research & Technology — https://www.adventurekid.se/ (CC BY 4.0)」 |
| マーシャルの中くらいの歪みの NAM（この作曲ソフトで学習。`assets-src/nam-models/marshall-jvm-g4.nam`、amp `namJVM`。2026-11-07 追加: 同じデータの OD1・ゲイン2（B5_M5_T5_G2）から学習した `marshall-jvm-g2.nam`、amp `namJVM2`。和音のかき鳴らし向けの浅めの歪み） | 学習データ: Marshall JVM 410H Dataset（Š. Miklánek, A. Wright, V. Välimäki, J. Schimmel）https://zenodo.org/records/7970723 （doi:10.5281/zenodo.7970723） | 2026-10-21 | OD1 チャンネル・ゲイン4・ベース/ミドル/トレブル5 の入力と出力（スピーカー出力をロードボックスで録ったもの＝アンプだけ）を 48kHz にして、neural-amp-modeler 0.13（MIT）で学習（WaveNet、30周目、検証の誤差 ESR 0.050）。キャビネットIR を通す前提 | データは CC BY 4.0（Zenodo の記録）。学習したモデルは改変物として同じく表記する | **必要**: 「Amp model trained on the Marshall JVM 410H Dataset by Š. Miklánek, A. Wright, V. Välimäki, J. Schimmel (CC BY 4.0), doi:10.5281/zenodo.7970723」。**注意**: データの入力のギター演奏は IDMT のデータセット（CC BY-NC-ND 4.0）から取られている（論文に記載）。モデルに元の演奏そのものは入らないが、権利の扱いは灰色。人間の判断（2026-10-21「使うかは使ってみて判断する」）で試用中 |
| Dark Days のキャビネットIR（2x12・V30。cap/cone/edge・ミックス3種のうち7つ） | 同上 | 2026-10-20 | `assets-src/ir/darkdays/` → `tools/composer/cab-irs.ts`（名前 `dd-v30-2x12-…`） | CC BY 4.0（同梱の LICENSE.txt） | **必要**: 「Cabinet IRs by Dark Days — https://darkdays.net (CC BY 4.0)」 |
| Jester's Brutal Pack 1.0・Emerald Pack 1.0（4x12 のキャビネットIR。作者 Bastian Karschewski が自分で録音） | https://www.jester-dyne-productions.com/brutal-ir-pack/ ・ https://www.jester-dyne-productions.com/emerald-ir-pack/ | 2026-10-20 | `assets-src/ir/jester-dyne/`（元の名前は下品なものがあるので `brutal-4x12-01〜15`・`greenback-4x12-01〜06` に付け直した）→ `cab-irs.ts`（名前 `jd-…`） | CC0（同梱の手引き PDF「LICENSED 2022 UNDER: CC0」） | 不要 |
| Weresax（Karoryfer。アルトサックス） | https://github.com/sfzinstruments/karoryfer.weresax | 2026-10-20 | `sax-alto-weresax.sf3`（GM 65、patch `altoSax`） | CC0 1.0（LICENSE） | 不要 |
| Bear Sax（Karoryfer。1926年のバリトンサックス） | https://github.com/sfzinstruments/karoryfer.bear-sax | 2026-10-20 | `sax-bari-bear.sf3`（GM 67、patch `bariSax`。抜けていた C4 は B3 の録音で埋めた） | CC0 1.0（LICENSE） | 不要 |
| D. Smolken's double bass（1958年 Otto Rubner のコントラバスのピチカート） | https://github.com/sfzinstruments/dsmolken.double-bass | 2026-10-20 | `bass-upright-rubner.sf3`（GM 33。書き出しの `--bass rubner`）。雑音の録音は除いた | CC0 1.0（LICENSE、readme「Royalty-free for all commercial and non-commercial use」） | 不要 |
| VSCO 2 CE の弦の合奏の奏法（ヴァイオリン・ヴィオラ・チェロの合奏のスピッカート〔Spic〕とトレモロ〔Trem〕） | https://github.com/sgossner/VSCO-2-CE | 2026-11-07 | `tools/soundfont/build-strings-art.py` で音名と大きさをそろえた SFZ を作り、`sfz-to-sf3.mjs` で `strings-spiccato-vsco.sf3`（patch `stringsSpiccato`＝189。ラウンドロビン2・強さ2層）・`strings-tremolo-vsco.sf3`（`stringsTremolo`＝190。ループ）。チェロ〜E3・ヴィオラ G3〜F#4・ヴァイオリン G4〜を高さで受けもつ。作曲ソフト専用 | CC0 1.0（リポジトリの LICENSE 本文を確認） | 不要 |
| VSCO 2 CE のトランペット（ハーマンミュート） | https://github.com/sgossner/VSCO-2-CE | 2026-10-20 | `trumpet-harmon-vsco.sf3`（GM 59、patch `mutedTrumpet`） | CC0（既存の VSCO 2 CE と同じ） | 不要 |
| VCSL の Folk Harp・Baroque Soprano Recorder・Frame Drum | https://github.com/sgossner/VCSL | 2026-10-20 | `harp-folk-vcsl.sf3`（GM 111、`folkHarp`）・`whistle-recorder-vcsl.sf3`（GM 78、`tinWhistle`。ティンホイッスルの代わり）・`framedrum-vcsl.sf3`（GM 116、`frameDrum`。バウロンの代わり） | CC0 1.0（LICENSE） | 不要 |
| VCSL の オカリナ・ハーモニカ（Hohner Special 20）・筒の鉄琴（Tubular Glockenspiel）・グラスハープ（Wine Glasses）・バラフォン・ストラムスティック・おもちゃと小物（おもちゃの汽笛・玉の笛・サイレン笛・フレクサトーン・ラチェット・スラップスティック・ビブラスラップ・ウインドチャイム・フィンガーシンバル・トライアングル） | https://github.com/sgossner/VCSL | 2026-11-11 | `ocarina-vcsl.sf3`・`harmonica-vcsl.sf3`・`tubeglock-vcsl.sf3`・`wineglass-vcsl.sf3`・`balafon-vcsl.sf3`・`strumstick-vcsl.sf3`・`toys-vcsl.sf3`（patch: ocarina・harmonica・tubeGlock・wineGlass・balafon・strumstick・toysFx）。作り方は `tools/soundfont/build-vcsl-daily.py` | CC0 1.0（商用・加工・再配布・ゲームへの組み込みすべて可） | 不要 |
| VCSL の Dan Tranh（ダン・チャイン。ベトナムの16弦の琴。Normal・Vibrato・Tremolo） | https://github.com/sgossner/VCSL （Chordophones/Zithers/Dan Tranh） | 2026-12-28 | `tools/prosound/fetch_notes.py tranh` で取り、`tools/prosound/patches.py` の144番「箏（こと）」として鳴らす。元の録音はリポジトリに入れない | CC0（同梱 LICENSE）。商用・改変・再配布・組み込み可 | 不要 |
| FreePats Bagpipe（2026-08-06版。G のバグパイプの録音とドローン） | https://freepats.zenvoid.org/Ethnic/bagpipe.html | 2026-10-20 | `bagpipe-freepats.sf3`（GM 109。instrument `bagpipe` を使う曲で重なる） | CC0（README・LICENSE.txt） | 不要 |
| FreePats Synthesizer Percussion（2022-07-18版。アナログのドラムマシン風の音を Yoshimi・Geonkick で作ったもの） | https://freepats.zenvoid.org/Percussion/electric-percussion.html | 2026-10-20 | `drums-electro.sf3`（ドラムのバンク 128。書き出しの `--drums electro`）。GM の鍵盤に並べ直し、ダンス向けのキック（36）はこのソフトで合成した音 | CC0（readme・LICENSE） | 不要 |
| このソフトで合成した音（外部の録音なし） | `tools/soundfont/build-analog-synths.mjs`・効果音は Python で合成 | 2026-10-20 | `synth-pluck-edm.sf3`（GM 85、`pluckSynth`）・`synth-chip-pulse25/12.sf3`（GM 124・125）・`synth-bass-reese.sf3`（GM 34、`reeseBass`）・`fx-electro.sf3`（GM 126、`fxRiser`。ライザー・ダウンリフター・逆再生シンバル・サブドロップ・シュッ）・2026-10-21 追加 `synth-pad-supersaw-air.sf3`（GM 122、`supersawPad`）・`synth-pluck-glass.sf3`（GM 123、`glassPluck`） | 自作（CC0 扱い） | 不要 |

### 使わないと決めた素材（2026-10-20）
| 素材 | URL | 理由 |
|---|---|---|
| Kay 703 NAM Profiles（以前 `kay703-g3〜g10.nam` として同梱） | https://www.tone3000.com/tones/kay-703-6302 | ページの表記は CC0 だが、TONE3000 の利用規約（2025-03-12 発効、https://www.tone3000.com/terms ）が「サイトから入手したトーンの再配布」と「作者と TONE3000 の書面の許可のない商用配布」を禁じている。人間の判断（2026-10-20「他の物で代用しましょう」）で外した。`namKay3〜10` は blues・crunch・lead・loudrock に置きかえ |
| TONE3000 のほかの CC0／CC BY のキャプチャ | https://www.tone3000.com/ | 同じ利用規約のため。使うなら作者の別の配布元か書面の許可が必要 |
| Origin Effects・Celestion・OwnHammer・God's Cab ほかの市販系キャビネットIR | 各社 | 改変・再配布の禁止、有料、または規約が読めない |
| CrocellKit・Aasimonster（DrumGizmo。メタル向けドラム、CC BY 4.0） | https://drumgizmo.org/ | 使えるが、数GB と大きく、今回は見送り（候補） |
| Cowsynth・Caveman Cosmonaut（Karoryfer、CC0） | https://github.com/sfzinstruments | 使えるが、プラックやシンセらしさは SFZ のフィルター・エンベロープ頼みで、録音だけを SF3 にするとバグパイプやオルガンの持続音になるため見送り。プラックは自作の合成にした |
| smpldsnds/supersaw・Hydrogen のドラムキット・FreePats の古い SF2 | GitHub ほか | GPL（作曲ソフト全体に影響するおそれ） |
| Michael Fischer の TR-808 サンプルほか「無料」とだけあるドラムマシンの音 | — | 再配布の許可が書かれていない |

## 作曲ソフト用の効果音（2026-11-29、人間「ヘリのFXを手に入れるか作っていいよ」→ 下のファイルのダウンロードを人間が承認。作曲ソフト専用で、ゲーム本体 `dist/` には入れていない）

| 素材 | 入手元 | 規約の要点 | クレジット |
|---|---|---|---|
| Helicopter Sounds（`helicopter_0.mp3`・37秒・ヘリの音いくつか） | OpenGameArt https://opengameart.org/content/helicopter-sounds （作者 aquinn） | CC0（パブリックドメイン。商用・加工・再配布・ゲームへの組み込み可） | 不要（任意で「Helicopter Sounds by aquinn (CC0)」） |

| バイクの音3つ（`bsb_0906.mp3` 2台のバイクが通りすぎる・`bsb_0603.mp3` 75cc の加速・`bsb_0281.mp3` バイクのエンジン） | BigSoundBank https://bigsoundbank.com/2-motorcycle-passing-s0906.html ・ https://bigsoundbank.com/75-cm3-motorcycle-acceleration-s0603.html ・ https://bigsoundbank.com/motorcycle-s0281.html （Joseph Sardin） | CC0（ページに「License CC0 (public domain)」。帰属は不要） | 不要 |
| Jet Engine Takeoff（`engine_takeoff.wav`・3.6秒・少しドップラー） | OpenGameArt https://opengameart.org/content/jet-engine-takeoff （作者 dklon） | CC-BY 3.0（商用・加工可。帰属が必要） | **必要**: 「Jet Engine Takeoff by dklon (CC-BY 3.0)」。この音を入れた曲の動画の説明欄に書く |

- 2026-11-29 人間「バイクのFXもダウンロードしてよし。ジェット音もダウンロードしてよし」。ジェットは CC0 のよいものがなく、GPL・CC-BY-SA のものは使わないことにした。
- 元のファイル: `assets-src/sfx/opengameart-helicopter/helicopter_0.mp3`。kawaiiFx（`tools/soundfont/build-kawaii-fx.py`）の A#6（ヘリ・近い）・B6（遠くのヘリ＝同じ音をこもらせたもの）に、4秒を切り出して入れた。

## 使わないと決めた素材（2026-10-14、音源の調査で外したもの）

| 素材 | URL | 外した理由 |
|---|---|---|
| Voxengo の無料インパルス応答 | https://www.voxengo.com/impulses/ | 「売ったり、配布で直接・間接の利益を得てはならない」とあり、ゲームでの扱いが排除できない |
| EchoThief / MIT IR Survey / OpenAIR | https://www.echothief.com/ ・ https://mcdermottlab.mit.edu/Reverb/IR_Survey.html ・ https://www.openair.hosted.york.ac.uk/ | 読めたページに規約の記載がない（OpenAIR は応答が空）。規約が読めない素材は使わない |
| Rickenbacker 4001（Project 16） / jRhodes3c・jRhodes3d / MF Tin Whistle | https://sfzinstruments.github.io/ | 非商用（CC BY-NC 系） |
| Kay 5-String Banjo | https://sfzinstruments.github.io/ | GPL-3.0-or-later |
| Sonatina Symphonic Orchestra / G-Town Church Sampling Project | https://sfzinstruments.github.io/ | CC Sampling Plus 1.0（宣伝・広告目的の利用を禁じる条項があり、ゲームでの扱いが不明） |
| Sam's Sonor / LivingRoom Upright Micro / BJDNielPercussions | https://sfzinstruments.github.io/ | CC BY-SA 4.0（ShareAlike の扱いがむずかしい） |
| Unreal Instruments の各種 / Standard Bass / Estate Grand LE / Piano in 162 / Church Steinway / Maestro Concert Grand / Terkelsen's Marimba ほか、規約が Custom または空欄のもの | https://sfzinstruments.github.io/ | 規約の本文を読めていない |
| Karoryfer の有料品（Baconwulf、Beefowulf ほか） / SFZ 一覧で Commercial のもの | https://sfzinstruments.github.io/ | 有料（人間の承認が必要） |
| Meatbass（Karoryfer） | https://shop.karoryfer.com/pages/free-meatbass | **記録のくいちがい**: 上の記録（2026-10-07）は GPL 3、SFZ 一覧は CC0-1.0。LICENSE を直接読んで確かめるまで使わない → **2026-12-27 に GitHub の LICENSE を直接読み、CC0 1.0 の全文と確かめた。使ってよい**（下の「プロ音源 見本帳」で使用） |
| Sforzatron（Plogue。Taijiguy の無料メロトロン） | https://sfzinstruments.github.io/keyboards/sforzatron/ | SFZ 一覧のライセンス欄が空で、配布元の規約も確かめられていない（2026-10-14）。規約が読めないので使わない |
| Pianobook の各サンプルパック | https://www.pianobook.co.uk/faq/ | FAQ は「作曲・制作に商用でも使ってよい。ただしこれらを商用のサンプルライブラリにしないこと」。パックごとに作者の規約が違い、SoundFont をソフトに同梱して配る形が認められるか不明。個別のパックの規約を読むまで使わない |

### 規約は使える（CC0 / CC BY）が、まだ変換していない候補（2026-10-14）
Naked Drums（Wilkinson Audio、CC BY 4.0、1.3GB）、DRS Kit（CC BY 4.0）、SM Drums（Public Domain）、Swirly Drums・Unruly Drums・Frankensnare・Gogodze Phu Vol I/II（CC0）、Fashionbass・Pastabass・Black and Blue Basses・Swagbass・Ergo EUB（CC0）、Shinyguitar（CC0）、Headroom Piano（CC BY 4.0）、VCSL Keys（CC0）、MTG Solo Sax（CC BY 4.0）、Bear Sax・Weresax・War Tuba（CC0）、Minifreak Pads・Wavestate Pads（SHLD Music、CC0）。根拠は SFZ Instruments の一覧（https://sfzinstruments.github.io/ 、2026-10-14 確認）。**使う前に各リポジトリの LICENSE 本文を読んでから、この表に移すこと。**

### 2026-10-14 人間の判断（旭さん）
- 作曲ソフトへの追加音源の組み込みを許可（「入れて良いです」）。組み込み先は作曲ソフト（tools/composer/entry.ts）のみで、ゲーム本体の `dist/` には入れていない。ゲームに入れる場合は別途、容量予算とクレジット（Greg Sullivan のエレピ3種は CC BY 3.0 で表記必須）を確認する。
- 書き出しの仕上げは「B」（-13.5 LUFS・左右の広げなし）を標準にした（rock-clean・rock-clear・jpop-band）。

### 歌声の音源（2026-10-18、人間の指示「作曲ソフトに歌う機能を追加しよう」）
| 素材 | 入手元 | 規約の要点 | 扱い |
|---|---|---|---|
| 重音テト UTAU 音源（通常 単独音＋連続音 TETO-tougou-110401・弱音源 TETO-jakuongen210725・滑らか音源 TETO-namerakaongen211125） | https://kasaneteto.jp/utau/ （規約: https://kasaneteto.jp/guidelines/voice.html ） | 個人が歌わせた曲を動画サイトに投稿・広告収入を得る・同人で販売・配信するのは許諾不要（公式は「今のところ商用利用に当たらない」）。**音源そのものの配布・販売は、改変の有無を問わず禁止**。企業の商用利用・規約の範囲を超える利用は別途許諾（窓口: クリプトン・フューチャー・メディア）。犯罪・自殺系など問題のある作品、第三者を傷つける作品には使わない。「重音テト」の表記は必須ではない | **リポジトリに入れない**（再配布になるため）。各自が公式から入手して `assets-src/voicebanks/teto/`（gitignore 済み）か `~/voicebanks/teto/`、または環境変数 `SUNSHINE_VOICEBANKS` の場所に置く。歌声エンジン（`tools/singer/sing.py`）は書き出しのときにだけ読む。**ゲーム本体（dist/）には入れない**。ゲームの販売に歌声を使う場合は、別途の許諾が必要か窓口に確認してから（人間の承認が必要） |
| 重音テト UTAU 英語音源（TETO-English-150401） | https://kasaneteto.jp/utau/ の「英語音源ライブラリー」（zip は https://kasaneteto.jp/assets/download/utau/TETO-English-150401.zip ・83.8MB。2026-12-31 に入手） | 中に入っている「使用許諾条件.txt」は、上の日本語の音源と同じ文。個人が歌わせた曲の公開・同人での配布は、連絡なしでよい。**音源そのものの配布・販売は、改変の有無を問わず禁止**。企業の商用利用は別途許諾（窓口: クリプトン・フューチャー・メディア）。「重音テト」の表記は必須ではない | **リポジトリに入れない**（再配布になるため）。`assets-src/voicebanks/teto_en/`（gitignore 済み）か `~/voicebanks/teto_en/`、または環境変数 `SUNSHINE_VOICEBANKS` の場所に置く。英語で歌わせる時だけ、`tools/singer/sing_en.py` が書き出しのときに読む。**ゲーム本体（dist/）には入れない**。使った曲: 「satellite」（U18-11・仮） |

## 作曲ソフト用の追加音源（2026-10-22、ラウドロック・メタル向け。人間〔旭さん〕が候補から4つを選んで承認）
作曲ソフト専用で、ゲーム本体 `dist/` には入れていない。元の録音はリポジトリに入れず（必要な分だけ取り出して変換し、変換後に消した）、変換結果の SF3 は `assets-src/soundfont/extra/`、規約の本文の写しは `assets-src/soundfont/extra/src/licenses/`。
**CC BY のものは作曲ソフト専用で、その音を使った曲をゲームに入れるとき（や公開するとき）はクレジットが必要。** どれも耳での確認は未実施（数値で鳴ること・音程・クリップしないことだけ確認）。

| 素材 | URL | 入手日 | 使い方 | 規約 | クレジット |
|---|---|---|---|---|---|
| CrocellKit 1.1（DrumGizmo。キット: Crocell のドラマー Andreas、マイク: Jacob Olsen〔JBOSound〕、サンプリングと編集: Lars Muldjord） | https://drumgizmo.org/wiki/doku.php?id=kits:crocellkit （本体 https://drumgizmo.org/kits/CrocellKit/CrocellKit1_1.zip） | 2026-10-22 | zip（5.6GB）は落とさず、`tools/soundfont/dg-extract.py` で必要な152打の頭だけを Range で取り出し（通信 815MB）、`build-drums.mjs --kit crocell` で `drums-crocell.sf3`（6.6MB）・`drums-crocell-aux.sf3`（8.1MB。補助打楽器は既存の VCSL・FreePats の録音）にした。作曲ソフトの `--drums crocell`。鍵盤は `docs/sound/drum-keys-crocell.md` | CC BY 4.0（同梱 README と wiki に明記。写し: `licenses/README-CrocellKit-CCBY4.md`・`licenses/CC-BY-4.0-legalcode.txt`）。商用・改変・再配布・組み込み可。表示と変更の明記が条件 | **必要**: 「Drum samples: CrocellKit by DrumGizmo.org (Lars Muldjord / JBOSound), CC BY 4.0。ミックス・切り出しの加工あり」 |
| Naked Drums（Wilkinson Audio、2016。Yamaha Recording Custom・タム5つ・Sabian／Zildjian のシンバル。SFZ 化 kinwie） | https://github.com/sfzinstruments/WilkinsonAudio.NakedDrums | 2026-10-22 | 人間の承認（2026-10-22「取り込んで」）。録音（数GB）は落とさず、`tools/soundfont/naked-extract.py` で使う打音（強さの層ごとに録音2つ。計418ファイル）だけを git から取り寄せて切り出し、`build-drums.mjs --kit naked` で `drums-naked.sf3`・`drums-naked-punch.sf3`・`drums-naked-punch-fs.sf3`・`drums-naked-punch-stack.sf3` にした。作曲ソフトの `--drums naked` など。鍵盤は `docs/sound/drum-keys-naked.md`。元の録音はリポジトリに入れない（設定と SFZ の該当部分の写しだけ `assets-src/soundfont/extra/src/naked/`） | CC BY 4.0（sfzinstruments のリポジトリの LICENSE と README に明記。写し: `licenses/LICENSE-WilkinsonAudio-NakedDrums-CCBY4.txt`・`licenses/README-WilkinsonAudio-NakedDrums.md`）。商用・改変・再配布・組み込み可。表示と変更の明記が条件。**作者本人の規約は店のサイトの閉鎖で未確認。人間が承知で承認** | **必要**: 「Drum samples: Naked Drums by Wilkinson Audio (SFZ conversion by kinwie), CC BY 4.0。ミックス・切り出し・EQ・圧縮・合成クリックの加工あり」 |
| Frankensnare（Karoryfer Samples。いろいろなスネアの録音集）の 14x8 アルミ（センター・リムショット）と 14x6.5 メイプル | https://github.com/sfzinstruments/karoryfer.frankensnare | 2026-10-22 | 人間の承認（2026-10-22「取り込んで」）。`naked-extract.py` で 14x8 アルミのセンター6層・リム3層・14x6.5 メイプル6層の各2録音（計90ファイル）だけ取り寄せ、Naked Drums のスネアの差しかえ（`naked-punch-fs`）・重ね（`naked-punch-stack`）に使った。メイプルは取り出しただけで、今は鳴らしていない（予備） | CC0 1.0（リポジトリの `license` 本文で確認。写し: `licenses/LICENSE-karoryfer-frankensnare-CC0.txt`） | 不要 |
| Black And Blue Basses（Karoryfer Samples、D. Smolken、2023）の darkblack（Washburn AB-95 の5弦ベース。指弾き・ネック側ピックアップのライン録音） | https://github.com/sfzinstruments/karoryfer.black-and-blue-basses | 2026-10-22 | sparse checkout で必要な録音（通常の4層の rr1・rr2、ゴーストの rr1、スタッカートの rr1・rr2。計504個・244MB）だけ取り、`tools/soundfont/build-bass-bnb.mjs` で `bass-bnb-finger.sf3`（11.8MB。そのまま）と `bass-bnb-loud.sf3`（12.6MB。250Hz を引き 900Hz・2.5kHz を持ち上げた明るい版）にした。GM 33・34＝強さ4層×録音2つ（B0 から）、GM 37（patch `bassMute`）＝ゴーストノートとスタッカート。作曲ソフトの `--bass bnb`・`--bass bnb-loud`。元の録音は変換後に消した | CC0 1.0（リポジトリの `license` 本文と同梱の手引き PDF「CC 0 license」で確認。写し: `licenses/LICENSE-karoryfer-black-and-blue-basses-CC0.txt`） | 不要 |
| EG-IPT Dataset（Electric Guitar Instrumental Playing Techniques。M. Fiorini, N. Brochec, J. Borg, R. Pasini、2025） | https://zenodo.org/records/15205644 （doi:10.5281/zenodo.15205644） | 2026-10-22 | 23.8GB の zip は落とさず、`tools/soundfont/egipt-fetch.py` で必要な分（飾り用の DI 281個・IR 用の DI とマイクの組 128個、通信 約0.4GB）だけ取り出した。(a) `tools/soundfont/build-guitar-fx.mjs` で `guitar-fx-egipt.sf3`（1.7MB。ピックスクレイプ・弦こすり・手でたたく・ナチュラルハーモニクス・全音スライド。patch `guitarFx`・`guitarSlideUp`・`guitarSlideDown`）、(b) `tools/soundfont/egipt-cab-ir.py` で DI とマイク録音から 4x12（V30）の IR を計算し `assets-src/ir/egipt/`→`cab-irs.ts`（`eg-412-v30-dyn/cond/rib/mix`）。説明は `docs/sound/guitar-fx-egipt.md`。元の録音は変換後に消した | CC BY 4.0（Zenodo の記録の license 欄。写し: `licenses/CC-BY-4.0-legalcode.txt`）。商用・改変・再配布・組み込み可。表示と変更の明記が条件 | **必要**: 「Electric guitar samples / cabinet IRs computed from: EG-IPT Dataset by M. Fiorini, N. Brochec, J. Borg, R. Pasini (CC BY 4.0), doi:10.5281/zenodo.15205644。切り出し・計算の加工あり」 |
| Cymbal percussion（オスロ大学 fourMs Lab、2011。A. R. Jensenius, R. I. Godøy, A. Voldsund, B. A. Løken）のサスペンデッドシンバル | https://zenodo.org/records/21710617 （`WAV.zip` 38MB） | 2026-10-22 | ロールのクレッシェンド・ディミヌエンド・ふちの強打を、`tools/soundfont/cymbal-fx-prep.py` で切り出し（スウェルは 0.25〜8 秒の 11 段）、CrocellKit のクラッシュ・チャイナの一打（逆再生 0.25〜4 秒の 9 段と長い一打）と合わせて `build-cymbal-fx.mjs` で `fx-cymbal-real.sf3`（2.2MB、GM 127）にした。作曲ソフトの patch `cymbalFx`。説明は `docs/sound/cymbal-fx-real.md`。元の録音はリポジトリに入れない | CC BY 4.0（同梱 README・Zenodo の記録。写し: `licenses/README-UiO-fourMs-cymbal-percussion-CCBY4.md`） | **必要**: 「Cymbal recordings: A. R. Jensenius, R. I. Godøy, A. Voldsund, B. A. Løken, University of Oslo (CC BY 4.0)。切り出し・加工あり」（逆再生・一打は CrocellKit の表記も） |
| 使わない（今回）: freesound の CC0／CC BY のシンバル（quartertone のチャイナ 20" など） | https://freesound.org/ | 2026-10-22 | 原音の取得にログインが要るため取り込んでいない | — | — |
| GuitarSet（Q. Xi, R. Bittner, J. Pauwels, X. Ye, J. P. Bello、ISMIR 2018。NYU MARL・QMUL。アコースティックギターの演奏の注釈 annotation.zip だけ。録音は使わない） | https://zenodo.org/records/3371780 （doi:10.5281/zenodo.3371780。README: https://github.com/marl/GuitarSet） | 2026-10-22 | `assets-src/guitar-phrases/tools/guitarset_extract.py` で、進行1（12小節のブルース形式）・進行3（I-V-vi-iii-IV-I-IV-V）の演奏から、1〜2小節の「根音からの半音＋リズム」だけを取り出し、`assets-src/guitar-phrases/phrases.json`（ギター 1194）・`assets-src/bass-phrases/phrases.json`（低い声部 114）に入れた（id が gbx・gax・glx・bgx で始まる型）。既存のスタンダード曲の進行に基づく進行2は使わない（CLAUDE.md 1-1）。元の注釈（39MB）はリポジトリに置かない。作曲ソフト専用。2026-11-07 追加: `tools/composer/gset_to_parts.py` で、進行1・3のロックの伴奏（comp）から「弦ごとのはじく時刻・鳴らした弦・音の長さ」をそのまま取り出し、押さえる音だけを曲のコードに置きかえる。強さはマイク録音（audio_mono-mic）の音量を測るだけで、録音そのものは曲に入れない。進行2は使わない | CC BY 4.0（Zenodo の記録で確認。商用・改変可） | **必要**（GuitarSet 由来の型〔id が gbx・gax・glx・bgx で始まるもの〕を使った曲をゲームに入れるとき）: 「Phrase shapes derived from GuitarSet by Q. Xi, R. Bittner, J. Pauwels, X. Ye, J. P. Bello (CC BY 4.0), doi:10.5281/zenodo.3371780」 |
| POP909（ポップス909曲のピアノ編曲の MIDI と、和音・拍・調の注釈） | https://github.com/music-x-lab/POP909-Dataset | 2026-11-15 | 休符・音の伸ばし方・和音の統計を出すためだけに使った（`tools/audio-check/pop909-stats.py`・`pop909-sustain.py`）。データそのものはリポジトリに入れていない・測ったあと消した。曲にもゲームにも入れない | MIT License（© 2020 Music X Lab） | 不要（`docs/sound/reference-pop909.md` に出典を書いた） |
| Demucs（音を歌・ドラム・ベース・ギター・ピアノ・そのほかに分ける道具。モデル htdemucs_6s） | https://github.com/adefossez/demucs （pip install demucs） | 2026-11-16 | 曲の分析ソフト（`tools/song-analyzer/`）で、分析のためだけに使う。ゲームにも曲にも入れない | MIT License（© Meta Platforms, Inc.） | 不要 |
| Hussalonia「The Public Domain EP」（2006）の1曲（Like Tetanus In A Wound） | https://archive.org/details/The_Public_Domain_EP （本人がアップロード） | 2026-11-16 | 分析ソフトの動作確認に1曲だけ使った。音は保存していない（カルテ＝数字だけを `docs/sound/karte/` に置いた） | CC BY 4.0。本人の説明:「著作権を主張せずに公開。サンプリング・配布・カバー・私的／商用の利用は自由。ただし自分の著作物だと主張しないこと」 | カルテの名前に作者名と曲名を入れた |
| Groove MIDI Dataset（GMD）v1.0.0（Google Magenta。J. Gillick, A. Roberts, J. Engel, D. Eck, D. Bamman、ICML 2019。10人のドラマーが Roland TD-11 でたたいた演奏の MIDI） | https://magenta.tensorflow.org/datasets/groove （MIDI だけの zip https://storage.googleapis.com/magentadata/datasets/groove/groove-v1.0.0-midionly.zip 3.3MB） | 2026-10-22 | 4/4 の演奏を8小節ずつ切って16分の格子に直し、ドラムのフレーズ集 `assets-src/drum-phrases/phrases.json.gz`（2,439個）・`fills.json.gz`（647個）にした（`extract_gmd.py`）。曲づくりで `assets-src/ai-songs/_gen/loud25_drums.py` が選んで使う。説明は `docs/sound/drum-phrase-library.md`。元の zip はリポジトリに入れない。作曲ソフト専用 | CC BY 4.0（同梱 LICENSE とデータセットのページに明記。写し: `licenses/README-GrooveMIDI-CCBY4.md`・`licenses/CC-BY-4.0-legalcode.txt`）。商用・改変・再配布・組み込み可。表示と変更の明記が条件。E-GMD（同じ演奏の録り直し・CC BY 4.0）は新しいリズムが増えないので使わない | **必要**（ゲームに入れる曲でこのフレーズを使うとき）: 「Drum patterns: Groove MIDI Dataset (Google Magenta; Gillick et al., 2019), CC BY 4.0。16分の格子への変換・切り出しの加工あり」 |

## プロ用のシンセ Surge XT（2026-10-25、人間「プロ仕様のシンセ入ってると思ってたよ」「クロードでもパソコンでも使えるようにして」。作曲ソフト専用）
| 素材 | 入手元 | 規約の要点 | クレジット |
|---|---|---|---|
| Surge XT 1.3.4（シンセ本体・プリセット・ウェーブテーブル） | 公式の配布元 https://github.com/surge-synthesizer/releases-xt/releases/tag/1.3.4（md5 を公式の md5sum.txt と照合済み） | GPL3（本体・同梱のプリセット）。**このシンセで鳴らした音（録った音・曲）は利用者のもの**で、商用利用・加工・ゲームへの組み込みに制限なし。GPL がかかるのはソフトそのもので、ソフトを配らないかぎり義務はない。リポジトリには Surge 本体を入れない（`tools/surge/` は鳴らすための自作の小道具だけ） | 不要（入れるなら README に「一部の電子音は Surge XT で作りました」） |
| Dexed 1.1.1（DX7 を再現した FM シンセ） | 公式 https://github.com/asb2m10/dexed/releases/tag/v1.1.1 の Dexed-1.1.1-lnx.zip（md5 を公式の artifact_md5sum.txt と照合済み） | GPL3（本体）。**鳴らした音は利用者のもの**。リポジトリには本体を入れない。同梱の音色カートリッジは使っていない（音色は `tools/surge/kfb_more.py` の DX に自分で書いた） | 不要 |
| Odin 2（2.4.1 夜間版。公式の安定版は GitHub に本体が無いため） | 公式 https://github.com/TheWaveWarden/odin2 の NightlyDevel の Odin2.4.1Linux.zip（公式の md5 は無い）。工場出荷パッチは同じリポジトリの assets/Soundbanks | GPL3（本体・リポジトリの中身）。**鳴らした音は利用者のもの**。リポジトリには本体もパッチも入れない（録った SF3 だけ） | 不要 |
- 雲: `/opt/surge-xt` に Linux 版を展開、`/usr/share/surge-xt` にリンク。pip の pedalboard（Spotify・GPL3）で VST3 を読みこんで鳴らす。
- パソコン: Windows 版のインストーラーを `ダウンロード\surge-xt\` に置いた（入れるのは人間）。
- 作曲ソフトに入れるのは、プリセットを 3半音ごとに録った SF3（`tools/surge/sample.py`）。
- 2026-11-11 カワイイ・フューチャーベースの音（人間「電子系音源は Kawaii future bass 系に」「足しましょう」）: Surge XT 1.3.4 を公式の配布元から入れ直し（md5 を照合）、同梱のプリセット 11 個を録った。
  `kfb-supersaw`（Luna／96 Osc Supersaw）・`kfb-supersaw-swell`（Luna／JP8K Supersaw）・`kfb-saw-stab`（Vincent Zauhar／Viva La Trance）・`kfb-square-pluck`（Plucks／Pure Square）・
  `kfb-glocken`（Giana Brotherz／Glockenmorph）・`kfb-music-box`（Plucks／Magic Music Box）・`kfb-bright-bells`（Luna／Big Bright Bells）・`kfb-square-lead`（Rozzer／Delicious Square）・
  `kfb-sine-lead`（Altenberg／Sine Lead）・`kfb-formant-lead`（Giana Brotherz／Formant Tables）・`kfb-sub`（Basses／Sub 3）。規約は上と同じ（鳴らした音は利用者のもの）。クレジット不要。
  1オクターブずれて鳴るプリセット（sub・formant-lead は下、sine-lead・music-box は上）は、鍵盤の割り当てを直して書いた高さで鳴るようにした。
  「Music Toy」は音程がはっきりしない音だったので使わない。
- 2026-11-11 人間「ブルーアーカイブで使われてそうなの追加して」: 学園もののゲームに多い「かわいい日常の曲」「激しい電子の戦いの曲」で使われる音の**種類**を足した（特定の曲の旋律・音そのものは まねていない。CLAUDE.md 1-1）。同じく Surge XT 同梱のプリセットの録音 13 個:
  `kfb-supersaw-wide`（2026-11-15 追加: Luna／96 Osc Supersaw に、1オクターブ上の Luna／JP8K Supersaw（500Hz より上だけ・0.4倍）を `tools/surge/layer.py` で重ね、8kHz から上を 2dB 持ち上げた和音用。Surge XT の同梱プリセット。規約は上と同じ・クレジット不要）
  `kfb-growl-bass`（Zoozither／Growl）・`kfb-neuro-bass`（Psiome Send Sound／Neuro Mini）・`kfb-fm-bass`（Luna／Better FM Bass）・`kfb-hoover`（Kuniklo／Hoover）・`kfb-hardcore-lead`（2026-11-11 作り直し: Giana Brotherz／Cut Through・Crisp Cross ＋ John Valentine／Distorted Electric Guitar（根音と5度上）＋ Inigo Kennedy／Glitter 2 を `tools/surge/layer.py` で重ねた。前は Rozzer／He Never Lost His Hardcore）・
  `kfb-rave-stab`（Giana Brotherz／Ravin' Stalker）・`kfb-chip-lead`（Luna／Gameboy）・`kfb-trance-lead`（Argitoth／Trance Lead 2）・`kfb-glass-ep`（Giana Brotherz／Glassy E-Piano）・`kfb-boops`（John Valentine／FM Square Glassy Boops）・
  `kfb-dream-lead`（2026-11-11。Cybersoda／Funky Sine・Music Box Lead ＋ Inigo Kennedy／Delicate を重ねた）・`kfb-wobble-lead`（Inigo Kennedy／Wobbly）・`kfb-future-sax`（Giana Brotherz／Future Sax）・
  `kfb-charm-organ`（Giana Brotherz／Charmy Organ）・`kfb-flute`（Winds／Flute 1）・`kfb-sparkle-pad`（Pads／Sparkly）。1〜2オクターブずれて鳴るものは、鍵盤の割り当てを直した（`/tmp/kfb/sample2.py` と同じやり方: 録った音の基音を測る）。
  kfbChipLead はチップ風の音。ゲームの曲と言われていない曲では使わない（人間の決まり 2026-10-25）。

- 2026-12-03 追加（人間「kawaiifutureベース用の音源もっと追加したい」。Surge XT 1.3.4 を入れ直して録った。`tools/surge/kfb_more.py`。規約は上と同じ＝鳴らした音は利用者のもの・クレジット不要）:
  `kfb-powan-chord`（Luna／96 Osc Supersaw に、録ったあとでフィルターの「ポワン」を足した）・`kfb-scoop-chord`（Luna／JP8K Supersaw に、フィルターEGで音の高さを -3半音からしゃくる動きを足した）・
  `kfb-808-slide`（Cybersoda／Simple 808 に、音の頭で高さが落ちる動きを足した）・`kfb-munchkin-vox`（Zoozither／Munchkin 1）・`kfb-toy-piano`（Plucks／Good Childhood）・
  `kfb-digi-mallet`（Vospi／Flat Computer Marimba）・`kfb-fm-bell-pluck`（Damon Armani／Modern Bell）・`kfb-warm-drive`（Dan Maurer／Warm Reception に、やわらかいひずみを足した）・
  `kfb-reverse-swell`（Plucks／Diamonds を逆再生）・`kfb-transition-fx`（Giana Brotherz／Pitch Up Drop 1・Cybersoda／Sub Drop・Vospi／White Noise Flutter・Cybersoda／Tape Stop）。
  使わないと決めたもの: Argitoth／Music Toy（鍵盤どおりの高さで鳴らない）・Luna／Alias Supersaw（元が暗く、ポワンにならない）
- 2026-12-03 追加2（人間が送った参考の画面録画8本の音を、スペクトログラムで見て近い性格の音を作った。録画の音そのものは使わず、作業のあと消した）:
  `kfb-bend-saw`・`kfb-mellow-chord`・`kfb-filter-dive`（Luna／96 Osc Supersaw に、しゃくり＋ビブラート／1.5kHz の低域通過／3秒でこもる動き）・`kfb-drop-pluck`（Plucks／Square Pop に、頭で1オクターブ落ちる動き）・
  `kfb-crush-stab`（Luna／JP8K Supersaw をビットクラッシュ）・`kfb-laser-blip`（Luna／Sine Drops に、2オクターブ落ちる動き）・`kfb-vowel-choir`（Giana Brotherz／OAH Choir に、ゆっくりしたうねり）・`kfb-snap-pluck`（Plucks／Snap）。
- 2026-12-03 追加3（人間「更に追加できない？」）: `kfb-chop-ah`（Zoozither／Munchkin 2 を短く）・`kfb-bell-stack`（Slowboat／Bell Square 1 に1オクターブ上を重ねた）・`kfb-square-chord`（Inigo Kennedy／Fat Detuned Squares）・
  `kfb-rubber-bass`（Nick Moritz／Rubber Bass）・`kfb-talk-pluck`（Damon Armani／Talking）・`kfb-synth-brass`（Damon Armani／Brass Pluck 1）・`kfb-tape-box`（Plucks／Magic Music Box にテープのゆれ）・
  `kfb-shimmer-pad`（Luna／Big Brightness Pad Release に1オクターブ上を重ねた）・`kfb-analog-keys`（Landosonic／Like Old Analog Gear 1）・
  `kfb-transition-fx2`（Damon Armani／Reverse Crash・Databroth／Rezdrop・John Valentine／Fireworks - Launch・Giana Brotherz／Pitch Up Drop 2・Noisegeek／Slow-mo Samurai・FX／Space Cadet）。
- 2026-12-03 追加4（人間「プロが使うような音源も欲しい」→「A許可！」）: Dexed で自分で音作りした `kfb-dx-tine-ep`・`kfb-dx-glass-ep`・`kfb-dx-bell`・`kfb-dx-crystal`・`kfb-dx-fm-bass`・`kfb-dx-pluck`、
  Odin 2 の工場出荷パッチを録った `kfb-odin-glassybell`（Synth Glassybell）・`kfb-odin-ethereal-bells`・`kfb-odin-saw-pluck`（Saw Pluck [Projektor]）・`kfb-odin-synthwave-pad`・`kfb-odin-female-aah`・`kfb-odin-edm-lead`（EDM Synth Projektor）・`kfb-odin-square-lead`（Lead Square A）・`kfb-odin-wobble-bass`（Bass Wobble [4T]）・`kfb-odin-toy-piano`。
  使わないと決めたもの: Odin 2 の House Stab（パッチ自体が和音で鳴る）。OB-Xd は GitHub に公式の Linux 版が見つからず入れていない
- 2026-11-11 `kawaii-fx.sf3`（かわいい効果音 19 種と電子ドラム 9 種。2回目に ハードなキック・インパクト・サブドロップ・レーザー・レコードのパチパチ・タンバリン・シェイカー・ウッドブロック・グリッチ を足した）: `tools/soundfont/build-kawaii-fx.py` が自分で合成する（録音は使わない。CC0 扱い・クレジット不要）。

## 動画用の文字フォント（2026-10-26 追加。YouTube 用の歌の動画『SCARLET FREQUENCY』）
| 素材 | 入手元 | 規約の要点 | クレジット |
|---|---|---|---|
| DotGothic16（歌詞・日本語の文字。デジタル風） | Google Fonts（https://github.com/google/fonts/tree/main/ofl/dotgothic16） | SIL OFL 1.1。商用可・動画の文字に使ってよい・同梱可（ライセンス文を一緒に置く）。フォント単体の販売は不可 | 動画への表記は不要。`tools/mv/fonts/OFL-DotGothic16.txt` |
| Orbitron（英語の文字） | Google Fonts（https://github.com/google/fonts/tree/main/ofl/orbitron） | SIL OFL 1.1（同上） | 不要。`tools/mv/fonts/OFL-Orbitron.txt` |
- 舞台の背景の絵と、テトの動画（元の動き）は人間が用意したもの（リポジトリには入れない）。

## AI の歌声 DiffSinger（2026-10-27 追加。人間「作曲ソフトに使えそうなボカロソフトは？」「使えるようにできない？」→ OpenUtau＋DiffSinger を選んだ。作曲ソフト専用で、ゲーム本体 `dist/` には入れていない）

動かし方は `tools/singer/ds_engine.py`（OpenUtau〔MIT〕の DiffSinger の書き出しと同じ手順を、onnxruntime で直接動かす）。歌の書き方で `"voice": "ds:ruko"` とすると使える。

| 素材 | 入手元 | 規約の要点 | クレジット |
|---|---|---|---|
| 欲音ルコ♀ DiffSinger Ver.2.00（声。Normal・Soft） | 公式 long-sleeper.net（配布 zip を雲から直接） | 無料。ガイドライン https://long-sleeper.net/index.php?id=22 。個人の活動なら、動画・音楽配信で収益を得るのは問い合わせなしで可。それ以外の商用は事前の問い合わせが必要。同梱 Readme:「想定されたソフトウェア以外」で使うことの制限はない。**ほかのモデルの元（転移学習・ファインチューニング）にするのは禁止**。再配布は不可（作者と連絡が取れない場合のみ可）→ リポジトリには入れない | 収益化するときは「featuring 欲音ルコ」などを、できる限り表示する。ラベリング: カノン様・ちかの様 |
| BigVGAN v2（44.1kHz・128本・hop 512。声を波形にする部分） | NVIDIA 公式 huggingface.co/nvidia/bigvgan_v2_44khz_128band_512x | MIT ライセンス（商用可） | 不要（MIT の著作権表示は同梱の LICENSE） |

- **ゲームに入れて売る場合**は、ルコのガイドラインの「それ以外の商用」に当たるので、使う前に欲音ルコの窓口へ問い合わせる（人間の判断）。
- **使わないと決めたもの**: openvpi の NSF-HiFiGAN（DiffSinger で標準のボコーダー）。重みの規約が CC BY-NC-SA 4.0（非営利のみ）で、書き出した音への扱いもはっきりしないため。代わりに BigVGAN で鳴らす（DiffSinger のメル〔40〜16000Hz〕を BigVGAN のメル〔0〜22050Hz〕に周波数で読みかえる。本物の歌声で確かめたら、劣化は本物のメルを使った時とほぼ同じ: 8.02dB 対 8.07dB）。
- 候補として調べたほかの声（波音リツ・星野花見・No.7・戯白メリー・レウィ・筆音クミ・西蓮ガルド）と、外した理由は会話の記録（2026-10-27）に。

## BigSoundBank（環境音の録音。2026-10-28 採用予定・まだ曲には未使用）
- 入手元: https://bigsoundbank.com/ （Joseph Sardin / LaSonothèque）
- 規約の要点: 各音のページに「CC0（パブリックドメイン相当）。無料・商用可・加工と再配布も可・クレジット不要」と明記。ライセンスページは「Royalty-Free Sound License (CC0-like)」。
- 用途: ケルト・フルート100曲の「場面の空気」（風・小川・森・雨・炎・鐘など）の下敷き。使う素材の番号は docs/sound/celtic-flute-100-plan.md に記録。
- 元ファイルは assets-src/ambience/ に置く（容量予算を確認してから）。クレジット表記は不要だが、説明文には感謝として記す。
- 2026-10-28 使用中の番号（assets-src/ambience/）: 1046（浜辺の小さな波）・0595（風）・0698・1059（海）・0164（ページをめくる音）・0493（ページがめくれる音）・0305（戸棚のきしみ）・0306（長いドアのきしみ）・0180・0181（木の階段の足音）。追加: 0292・0293（小さな鈴）・0135（教会の鐘）・2571（小さな漁港）・2573（港のカモメ）・3515（50〜60人のざわめき）・0267（波とカモメ）・0555（雨上がりの夜の森）・0266（海の波）・0908（背の高い草の風）・1097（麦畑の風）・0222（目覚める鳥）・0904（林の木々の風）・0821（ヤギの小さな群れ）・1019（夏の雨・テラス）・0740（雨と嵐）・0213（小さな小川）・0219（小さな滝）・0991（牛のいる納屋）・0911（田舎の午後）・0110・0114（夜の田舎）・0864（小川）・0997（蛙）・0819（蛙1匹）・0429（梟）・0936（トラフズク）・0905（森のへり）・0136（ランブイエの森）・0424・0425（夜の虫）・0621（雨上がりの夜）・0935・0999（目覚める鳥）。入手は https://bigsoundbank.com/UPLOAD/mp3/<4桁の番号>.mp3。

## 曲の分析ソフトのお手本（2026-11-16 追加分）と、学習に使わないサイト

- **お手本**: Internet Archive の「netlabels」コレクションにある、CC BY・CC BY-SA・CC0 の曲だけ。1作品につき1曲を取って測り、音は消す。残すのは数字のカルテ（`docs/sound/karte/ref-*.karte.json`。作品の識別子・作者・曲名・ライセンスを `source` に記録）。2026-11-16 に38曲を足して、51曲。同じ日の夜に116曲を足して、167曲（リミックス・カバー・寄せ集めらしい題の作品は外した）。
- **学習に使わないサイト**（規約で AI の学習に使うことを禁じている）: 日本一フリーBGM（2026-09-30 までに測った数字だけは使ってよい、と人間が確認）・魔王魂・**DOVA-SYNDROME（2026-11-16 に確認。AI の学習への利用を禁止）**。
- J-POP・K-POP は、ライセンスを確かめられる音が見つからなかったので、音からは学んでいない。


## ギターの演奏データ GuitarSet（2026-11-26 追加。人間「ギターの打ち込みデータを外部から100種類ぐらい導入してみようか」→ ダウンロードを承認。作曲ソフト専用で、ゲーム本体 `dist/` には入れていない）
| 素材 | 入手元 | 規約の要点 | クレジット |
|---|---|---|---|
| GuitarSet v1.1.0 の注釈だけ（`annotation.zip` 39.1MB・md5 b39b78e63d3446f2e54ddb7a54df9b10。6人のギタリストが弾いた 360本の演奏を、弦ごとに記録した JAMS。音声は入れていない） | https://zenodo.org/records/3371780 （Zenodo の記録の license 欄＝cc-by-4.0 を API で確認） | CC BY 4.0: 商用利用・加工・再配布・組みこみ可。出典の表記が必要 | **必要**: Q. Xi, R. Bittner, J. Pauwels, X. Ye, J. P. Bello, "GuitarSet: A Dataset for Guitar Transcription", ISMIR 2018（CC BY 4.0）。この型を使った曲を公開する時は、説明欄かクレジットに書く |
- 元ファイル: `assets-src/guitar-patterns/guitarset/annotation.zip`。
- 使い方: 伴奏の演奏 180本から、**手の動きだけ**（いつ・どの向きに・何本の弦を・形のどのあたりを・何ミリ秒かけて・どれだけのばして）を 110種類の型にした（`assets-src/guitar-patterns/guitarset-strums.json`。作り方 `tools/guitar/guitarset_patterns.py`）。**音の高さ・和音・旋律は取り出していない**（元の演奏の曲は写さない。1-1）。
- 記録に無いもの: 音の強さ（強さは、拍の位置と向きからこちらで付けている）。楽器はアコースティックギター（ピックアップつき）で、歪んだエレキの演奏ではない。

### 追加（2026-11-26、人間「色々な弾き方をダウンロードしよう」→ 候補から2つを選んで承認）
| 素材 | 入手元 | 規約の要点 | クレジット |
|---|---|---|---|
| EGSet12 の譜面と注釈（`01`〜`12` の `.gp` と `.jams`、24ファイル・約1.0MB。md5 を Zenodo の値と照合済み。プロが作曲して弾いたエレキのオリジナル 12曲。音声は入れていない） | https://zenodo.org/records/11406378 | CC BY 4.0: 商用利用・加工・再配布・組みこみ可。出典の表記が必要 | **必要**: "EGSet12: twelve real & original solo electric guitar performances with diverse playing styles to evaluate guitar tablature transcription"（Zenodo 11406378, CC BY 4.0） |
| Guitar-TECHS の曲の演奏の MIDI（`P3_music.zip` 129.5MB を落とし、md5 071ba80aecf00f4a31fbd167b3f22198 を照合 → 中の `midi_01`〜`12.mid` だけ残して、**音声と zip は消した**。P3 のオリジナルのソロ 12本。弦ごとの MIDI・強さつき） | https://zenodo.org/records/14963133 | CC BY 4.0: 同上。論文に「original musical passages in the form of guitar solos」とあり、既存曲の演奏ではない | **必要**: H. Pedroza, W. Abreu, R. M. Corey, I. R. Roman, "Guitar-TECHS: An Electric Guitar Dataset Covering Techniques, Musical Excerpts, Chords and Scales Using a Diverse Array of Hardware", ICASSP 2025（CC BY 4.0） |
- 元ファイル: `assets-src/guitar-patterns/egset12/`・`assets-src/guitar-patterns/guitar-techs/`。
- 使い方: GuitarSet のソロ 180本と合わせて、**単音まじりの弾き方の型 120種類**にした（`assets-src/guitar-patterns/guitar-phrases.json`。作り方 `tools/guitar/phrase_patterns.py`）。入れたのは、いつ・単音か和音か・のばし方・前の音から上がるか下がるか（となり／1つとばし／とぶ、の3段階）・強さ（Guitar-TECHS だけ）。**音の高さ・音程の数は入れていない**（元の旋律は再現できない）。
- 候補から外したもの: ToqueFlamenco（CC BY だが、実在の奏者・既存曲の採譜なので使わない）／GAPS（非営利のみ）／IDMT-SMT-Guitar（非営利・改変不可）／配布に会員登録やメールが要るもの。


## 空気を感じる空間系の音 40種類（BigSoundBank・2026-12-02）
- 置き場: `assets-src/sfx/air-bsb/`（一覧は同じ場所の README.md）
- 入手元: https://bigsoundbank.com/ （Joseph Sardin）。各ページの表記「CC0 (public domain): Free and royalty-free」を確認（例: https://bigsoundbank.com/whoosh-4-s1796.html ）
- 規約の要点: CC0（パブリックドメイン）。商用利用・加工・ゲームや曲への組み込みとも可。クレジット表記は不要
- 番号: 1796 1795 1801 0573 1797 1800 0128 1798 1799 0572 1802 0147 0155 0146 0152 0153 0154 1714 1715 1716 0659 0907 1633 1632 1787 1789 2135 2136 0080 2458 0107 1486 0747 0748 1939 2562 0432 1037 1469 1880

- 2026-12-03 kfbVinylFx（kfb-vinyl-fx.sf3）: スクラッチ・針・レコードが止まる音。外部の素材は使わず、数式で自作（tools/surge/vinyl_fx.py）。クレジット不要。
- 2026-12-26 `drums-crocell-warm.sf3`: CrocellKit（CC BY 4.0・**クレジット必要**。上の表の「CrocellKit 1.1」と同じ書き方で）のキックを、EQ・余韻だけ変えた版。スネアは、数式の波と乱数の雑音に、Muldjord Kit（CC BY 4.0・**クレジット必要**。上の表の書き方で）の録音を帯ごとに平らにして混ぜて作った（tools/soundfont/shape-kit.py）。使うときは、両方のクレジットを書く。変えたことも書く。作曲ソフト専用で、ゲーム本体 `dist/` には入れていない。
- 2026-12-26 kfbTwinSquare（kfb-twin-square.sf3）: 外部の素材は使わず、数式で自作（tools/surge/ref7_set.py）。クレジット不要。
- 2026-12-26 ギターの音色（午後に作り直した版）: `running-wall` は、マーシャル JVM410H の NAM（CC BY 4.0・**クレジット必要**）と Greenback の箱（Jester Dyne、CC0）。`ringing-arp` は、Dark Days のハイゲインの NAM（CC BY 4.0・**クレジット必要**）と Brutal の箱（Jester Dyne、CC0）と、シングルコイルの弦の録音 `fsbs`（上の表の書き方で）。`singing-sustain` は、Dark Days のハイゲインの NAM（CC BY 4.0・**クレジット必要**）と Greenback の箱。
- 2026-12-27 プロ音源（`tools/prosound`。曲を書き出すときだけ使う。録音は git に入れず、道具で取り寄せる）: 上の表にある4つの録音を、減らさずに使う。
  - ドラム: Naked Drums（Wilkinson Audio、CC BY 4.0・**クレジット必要**。書き方は上の表と同じ）
  - ピアノ: Salamander Grand Piano V3（Alexander Holm、CC BY 3.0・**クレジット必要**）
  - ベース: Black And Blue Basses の darkblack（Karoryfer Samples、CC0・不要）
  - エレキギター: Black And Green Guitars（Karoryfer Samples、録音 Brian Wood、CC0・不要）
  - アコギ: Shinyguitar の acoustic（Karoryfer Samples、D. Smolken、CC0・不要）。明るさの目標は、Discord GM Bank のマーティン HD-28 の録音を測った数字だけ（音は使っていない）
  - ギターのアンプと箱は、使った音色による: `wall`・`wallR`・`crunch` はマーシャル JVM410H のデータから学習した NAM（CC BY 4.0・**必要**）。`lead`・`leadR`・`ring` は Dark Days の NAM（CC BY 4.0・**必要**）。箱の Greenback・Brutal（Jester Dyne、CC0・不要）と、リードと `strum` に混ぜた V30（Dark Days、CC BY 4.0・**必要**）

## プロ音源 見本帳 115種類（2026-12-27。はじめは110種類、同じ日に5つ足した。`tools/prosound`・曲を書き出すときだけ使う。録音は git にもゲームにも入れず、道具で取り寄せる）

曲に使ったとき、書かなければいけないクレジットは `python3 tools/prosound/play.py credits <番号…>` で出る。どの番号がどの録音かは `play.py list`。

| 録音 | 入手元（2026-12-27 に取り寄せ） | 規約（確かめた所） | クレジット |
|---|---|---|---|
| DRSKit（Lars Muldjord・Bent Bisballe Nyeng・Jes Eiler〔DRSDrums〕。SFZ 化 kinwie） | https://github.com/sfzinstruments/DrumGizmo.DRSKit | CC BY 4.0（LICENSE）。商用・改変可 | **必要**: 「Drum samples: DRSKit by the DrumGizmo team (Lars Muldjord, Bent Bisballe Nyeng) and Jes Eiler (DRSDrums), SFZ by kinwie (CC BY 4.0), edited」 |
| MuldjordKit（Lars Muldjord。Tama Superstar。SFZ 化 kinwie） | https://github.com/sfzinstruments/DrumGizmo.MuldjordKit | CC BY 4.0（LICENSE） | **必要**: 「Drum samples: MuldjordKit by Lars Muldjord / DrumGizmo, SFZ by kinwie (CC BY 4.0), edited」 |
| Virtuosity Drums（Versilian Studios。演奏 Austin McMahon） | https://github.com/sfzinstruments/virtuosity_drums | CC0 1.0（LICENSE） | 不要 |
| Big Rusty Drums・Unruly Drums・Swirly Drums・Gogodze Phu Vol II・Frankensnare（Karoryfer Samples） | https://github.com/sfzinstruments/karoryfer.big-rusty-drums ほか、同じ書き方 | CC0 1.0（それぞれの LICENSE） | 不要 |
| SM Drums（Scott McLean・Tod Stillwell・Suleiman Ali。1965年の Ludwig など） | https://github.com/sfzinstruments/SMDrums | パブリックドメイン（SFZ 一覧 https://sfzinstruments.github.io/drums/sm_drums の表記）。リポジトリに LICENSE の文書は無い。公開したときの記事（Bedroom Producers Blog・AudioTechnology）にも、商用でも個人でも無料で使ってよい、という作者の説明がある | 不要 |
| Growlybass・Fashionbass・Pastabass（録音 spacecoyote）・Swagbass・Big Little Bass・Black And Blue Basses（babyblue）・Meatbass・Double Bass（D. Smolken、2013） | https://github.com/sfzinstruments/karoryfer.growlybass ほか、同じ書き方。最後の1つは https://github.com/sfzinstruments/dsmolken.double-bass | CC0 1.0（それぞれの LICENSE） | 不要 |
| Black And Green Guitars・Emilyguitar・Shinyguitar（Karoryfer Samples） | 上の表にあるもの | CC0 1.0 | 不要 |
| Spanish Classical Guitar（FreePats、roberto@zenvoid.org、2008） | https://github.com/freepats/spanish-classical-guitar | CC0 1.0（LICENSE・README） | 不要 |
| Salamander Grand Piano V3（Alexander Holm） | 上の表にあるもの | CC BY 3.0 | **必要** |
| Splendid Grand Piano（AKAI が 2000年ごろパブリックドメインで公開したスタインウェイの録音。SFZ 化 kinwie） | https://github.com/sfzinstruments/SplendidGrandPiano | パブリックドメイン（README） | 不要 |
| Headroom Piano（Bengt Nilsson。Yamaha C3。SFZ 化 kinwie） | https://github.com/sfzinstruments/BengtNilsson.HeadroomPiano | CC BY 4.0（LICENSE）。README に「もとの楽器の名前を残すこと」 | **必要**: 「Piano samples: Headroom Piano by Bengt Nilsson, SFZ by kinwie (CC BY 4.0), edited」 |
| Greg Sullivan's E-Pianos（Yamaha CP80・Hohner Pianet T・Wurlitzer EP200。SFZ 化 kinwie） | https://github.com/sfzinstruments/GregSullivan.E-Pianos | CC BY 3.0（LICENSE・README） | **必要**: 「Electric piano samples: Greg Sullivan's E-Pianos, SFZ by kinwie (CC BY 3.0), edited」 |
| VCSL（Versilian Studios。アップライトピアノ Knight・Yamaha） | https://github.com/sgossner/VCSL | CC0 1.0（LICENSE） | 不要 |
| Caveman Cosmonaut（Karoryfer Samples。Unitra B-11 トランジスタオルガン） | https://github.com/sfzinstruments/karoryfer.caveman-cosmonaut | CC0 1.0（LICENSE） | 不要 |
| ギターとベースのアンプ・箱: マーシャル JVM の NAM、Dark Days の NAM と V30、Adventure Kid のスピーカー、NeuralAmpModelerCore の bass-preamp | 上の表にあるもの | CC BY 4.0（bass-preamp は MIT） | CC BY のものは **必要**（上の表の書き方で） |
| Groove MIDI Dataset（1〜16番の試し聞きのドラムの演奏。`tools/prosound/phrases/drums.json` に19フレーズ） | 上の表にあるもの | CC BY 4.0 | この演奏を曲やページで鳴らすときは **必要**（上の表の書き方で） |

- 使わないことにしたもの: Sneakybass（CC0。とても小さい音で弾いてあり、高さが安定しない）、jRhodes3c・3d（非営利）、Salamander Drumkit・Sam's Sonor・BJDNiel（同じ条件で公開する義務）、Rickenbacker 4001（非営利）、Kay banjo（GPL）、Terkelsen Marimba（規約の文書が無い）。Osiris Piano（CC0）は使えるが、強さが2段だけなので、今回は見送った。
- シンセ（79〜101番）・シンセのベース・オルガン・まろやかエレピは、外部の素材を使わず、計算で自作（`synth.c`）。クレジット不要。
- **2026-12-27 に足した5つ（111〜115番。曲「予鈴」のため）**
  - 111 黒板のチョーク: こする音は、録音「drawing with chalk」（作者 sinny、https://opengameart.org/content/drawing-with-chalk ）の2本を、短く切り出して使う。ページの表記 License: **CC0**。作者の言葉「No credits needed but I appreciate it」＝クレジットは不要（書くと喜ばれる）。元ファイルは `assets-src/sfx/opengameart-chalk/`（51KB、加工なし）。板に当たる音は計算で自作。
  - 112 教室の引き戸・113 放送のチャイム・114 ガラスのリード・115 はじける和音: 外部の素材は使わず、計算で自作（`tools/prosound/foley.py`・`synths.py`）。クレジット不要。
  - 113 のチャイムは**音色だけ**。学校のチャイムの本物の旋律は使わない（曲「予鈴」の鐘の4つの音も自作）。
- 曲「予鈴」（U17-54・仮）で書かなければいけないクレジット: DRSKit、MuldjordKit、Greg Sullivan's E-Pianos、Salamander Grand Piano、Adventure Kid のスピーカー（書き方は上の表。曲のページ「12月27日からの曲」のいちばん下に書いた）。
- **2026-12-27 に足した8つ（116〜123番。曲「透過率100%」「愛してるゲーム」の最新版と、「眠れない辞書（ポップロック版）」のため）**
  - 116 フレットレス: 録音は Pastabass（Karoryfer Samples、CC0。26・27・28番と同じ置き場 `fetuccine`）。すべり・ゆれ・「ムワッ」という出だしは計算。クレジットは不要。
  - 119 逆回しのシンバル: MuldjordKit のクラッシュを逆から鳴らしたもの → **MuldjordKit のクレジットが必要**。
  - 117 雨のしずく・118 ウインドチャイム・120 しゃべるシンセ・121 心臓の音・122 電話の音・123 柱時計: ぜんぶ計算の音（録音は使っていない）。クレジットは不要。
  - 120 のしゃべるシンセは、口の形（母音のひびき）を計算しただけの声。**本物の人の声や、歌声合成の声は使っていない。**
- 曲「透過率100% 最新版」（U17-55・仮）・「愛してるゲーム 最新版」（U17-56・仮）・「眠れない辞書 ポップロック版」（U17-57・仮）で書かなければいけないクレジット: DRSKit、MuldjordKit、Naked Drums（U17-57 だけ）、Greg Sullivan's E-Pianos、Headroom Piano（U17-56 だけ）、Salamander Grand Piano、Adventure Kid・Dark Days のスピーカー、Marshall JVM のアンプの学習データ、Dark Days のアンプ（U17-57 だけ）。書き方は上の表。曲のページ「12月27日からの曲」のいちばん下に書いた。歌は重音テト（規約は上の「歌声」の表のとおり）。
- 曲「スーパーノヴァ」（U17-58・仮）で書かなければいけないクレジット: MuldjordKit、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表。曲のページ「12月27日からの曲」のいちばん下に、もう書いてある。ピアノは Splendid Grand Piano、ベースは Black and Blue Basses、ギターは Black And Green Guitars で、どれもクレジットは不要。歌は重音テト（規約は上の「歌声」の表のとおり）。
  - 曲のもとにした数字（1987年の超新星のニュートリノ11個の時刻と強さ）は、論文の表にある事実の数字だけで、図や文章は使っていない。
- 動画「予鈴 Instagram 1分」（2026-12-27）: 窓の女の子の映像は、人間が渡したもの（30秒の MV）。投稿用の文章には、ピアノ（Salamander Grand Piano）とドラム（MuldjordKit・DRSKit）のクレジットを書いた。この1分で鳴っている音で、クレジットが必要なのはこの3つ。
- 曲「FIRSTAttack」（U17-59・仮）で書かなければいけないクレジット: MuldjordKit、Salamander Grand Piano、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表。曲のページ「12月27日からの曲」のいちばん下に、もう書いてある。シンセ・効果音は、計算で作った音と、クレジットのいらない録音。歌は重音テト（規約は上の「歌声」の表のとおり）。
- **2026-12-28 に足した「ラウド系」20種類（124〜143番）**
  - 124〜128（ドラム）と 142（全員の一撃）: **CrocellKit 1.1**（DrumGizmo、CC BY 4.0。上の表と同じもの）の打音を、`tools/prosound/fetch_crocell.py` で取り出して使う（元の zip は落とさない。取り出した録音は git に入れない）→ **クレジットが必要**: 「Drum samples: CrocellKit by DrumGizmo.org (Lars Muldjord / JBOSound), CC BY 4.0, edited」。124 と 142 はスネアに MuldjordKit も重ねる → **MuldjordKit のクレジットも必要**。127 のスネアは Frankensnare（CC0・不要）。
  - 129・131・132（ベース）は Black And Blue Basses、130 は Growlybass（どちらも CC0・不要）。129 はマーシャル JVM のアンプの学習データと、EG-IPT の箱の響きを通す → **どちらも必要**。
  - 133〜138（ギター）は Black And Green Guitars・Shinyguitar（CC0・不要）。アンプは、Dark Days・マーシャル JVM（CC BY 4.0・**必要**）と、`highgain-a.nam`（NeuralAmpModelerCore、MIT。著作権の表示は `assets-src/nam-models/LICENSE-NeuralAmpModelerCore.txt`）。箱は Jester Dyne（CC0・不要）、Dark Days・Adventure Kid・EG-IPT（**必要**）。
  - 139〜141（シンセ）: 計算で自作。クレジット不要。
  - 143（ピック・スクレイプ）: **EG-IPT Dataset**（CC BY 4.0）の録音（作曲ソフト用の `guitar-fx-egipt.sf3` に入れてあるもの）→ **必要**: 「Guitar pick scrape samples: EG-IPT Dataset by M. Fiorini, N. Brochec, J. Borg, R. Pasini (CC BY 4.0), doi:10.5281/zenodo.15205644, edited」。
  - どの番号に何が必要かは `python3 tools/prosound/play.py credits <番号…>` で出る。見本帳のページのいちばん下にも書いてある。
- 曲「Bahamut」（U17-60・仮）で書かなければいけないクレジット: MuldjordKit、CrocellKit、Salamander Grand Piano、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、EG-IPT（弦こすりの音と箱の響き）、Adventure Kid のスピーカー。曲のページ「12月27日からの曲」のいちばん下に、もう書いてある。
- 曲「ポリグラフ」（U17-61・仮）: DRSKit、Greg Sullivan's E-Pianos、Marshall JVM のアンプの学習データ、Adventure Kid のスピーカー。曲「うろ覚え」（U17-62・仮）: Headroom Piano、Naked Drums、Adventure Kid のスピーカー。どちらも、曲のページ「12月27日からの曲」のいちばん下に、もう書いてある。
- 動画「愛してるゲーム テト動画」（2026-12-27）: テトの映像は、人間が渡したもの。投稿用の文章に、曲の音のクレジット（DRSKit・MuldjordKit・Headroom Piano・Greg Sullivan's E-Pianos・Kristoffer Ekstrand / AKRT）を書いた。
- 曲「マリオネット 編曲しなおし」（U17-67・仮）: DRSKit、Headroom Piano、Salamander Grand Piano、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー、Groove MIDI Dataset（太鼓の演奏の一部）。曲「日付変更線」（U17-73・仮）: MuldjordKit、Salamander Grand Piano、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー、Groove MIDI Dataset（太鼓の演奏の一部）。
- 曲「補色残像」（U17-74・仮）: MuldjordKit、Salamander Grand Piano。シンセと効果音は、計算で作った音。曲「伏せ字」（U17-75・仮）: Naked Drums、CrocellKit、MuldjordKit、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、EG-IPT（箱の響き）、Adventure Kid のスピーカー、Groove MIDI Dataset（太鼓の演奏の一部）。4曲とも、書き方は上の表のとおりで、曲のページ「12月27日からの曲」のいちばん下に、もう書いてある。歌は重音テト（規約は上の「歌声」の表のとおり）。
- 動画「マリオネット テト動画」（2026-12-28）: テトの映像は、人間が渡したもの。投稿用の文章に、曲の音のクレジットを書いた。
- 曲「空砲」（U17-76・仮）: Big Rusty Drums、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー、Groove MIDI Dataset（太鼓の演奏の一部）。曲「主旋律」（U17-77・仮）: MuldjordKit、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー、Groove MIDI Dataset（太鼓の演奏の一部）。曲「平熱」（U17-78・仮）: DRSKit、MuldjordKit、Salamander Grand Piano、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Groove MIDI Dataset（行進の小太鼓）。ブーツの足音・撃鉄・体温計の音は、計算で作った音。3曲とも、はじめの部分だけを人間に送った。曲のページには、まだ入れていない（入れる時に、書き方の行も足す）。歌は重音テト（規約は上の「歌声」の表のとおり）。
- 新しい音の道具 `tools/neo/`（2026-12-29）の材料: **VCSL（Versilian Community Sample Library）**（<https://github.com/sgossner/VCSL>、CC0。README に「何に使ってもよい・クレジット不要」とある）のワイングラス・カリンバ・鉄床・枠太鼓・指シンバル・カバサ・トライアングル・弓でこすったビブラフォン・ダン・チャイン・海の太鼓・割れ目太鼓・アップライトピアノ（Knight）。**Sonic Pi に入っている録音**（<https://github.com/sonic-pi-net/sonic-pi> の `etc/samples`、すべて CC0。README に1つずつ元の場所が書いてある）の短い音。どちらも**クレジット不要**。録音は、リポジトリに入れていない（`NEO_SRC` の場所に取り寄せて使う）。
  - 同じ日に足した VCSL のフォルダ（どれも CC0）: プサルテリー（指ではじく・弓でこする）・イタリア式チェンバロ・拍子木・カウベル・そりの鈴・木魚・ツリーチャイム・ラチェット・ハンドチャイム・ベルツリー・タンバリン・ハイハット・むち・どら・大太鼓。
  - 曲「Liar in Bloom」「Stay Red」「Borrowed Time」「Storm in a Bottle」「Midnight Elevator」（どれも仮・`_gen/nd_01`〜`nd_05`）: 使った録音は VCSL（大太鼓・枠太鼓・カホン・シェイカー・カバサ・タンバリン・トライアングル・ベルツリー・ウィンドチャイム・そりの鈴・拍子木・カウベル・鉄床・ブレーキドラム・ラチェット・ハイハット・木の音）と、Sonic Pi の短い音（`hat_*`・`sn_*`・`bd_*`・`elec_tick`・`perc_door`）だけ。ピアノは VCSL のアップライト（Knight）。ほかの音は、計算と、重音テトの声から作った。
  - Sonic Pi の `loop_amen`・`loop_amen_full` は使わない（CC0 と書いてあるが、もとは市販の曲の太鼓の演奏なので）。ほかの `loop_` も、機械の音（3D プリンター）だけを使う。
- 曲「きみの左手が止まるまで」（U18-02・仮、2026-12-30）で書かなければいけないクレジット: Naked Drums、Salamander Grand Piano、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表のとおりで、曲のページ「12月27日からの曲」のいちばん下に、もう書いてある。歌は重音テト（規約は上の「歌声の素材」）。シンセと効果音（ピアノのふた など）は、計算で作った音。
- 動画「きみの左手が止まるまで テト動画 はじめの80秒」（2026-12-30）: テトの映像と背景の絵は、人間が渡したもの（リポジトリには入れない）。投稿用の文章に、曲の音のクレジットを書いた。
- 曲「ゴーストライター」（U18-03・仮、2026-12-30）・曲「雨天決行」（U18-04・仮、2026-12-30）で書かなければいけないクレジット: Naked Drums（ふだんのドラムと、ゴスペル・チョップスのドラム）、Salamander Grand Piano、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表のとおり。歌は重音テト（規約は上の「歌声の素材」）。シンセ・雨・拍手・フェンス・えんぴつの音は、計算で作った（録音は使っていない。`_gen/u18_sounds.py`・`_gen/u18_04_sounds.py`）。
- **スチールのスネア**（`tools/prosound/drums.py` の `steel()`、2026-12-30）: Frankensnare（Karoryfer Samples。上の表と同じもの。CC0・クレジット不要）の 12x5 スチールと 14x8 アルミの録音を、高さ・響き・部屋の音だけ変えて使う。録音は git に入れない。
- 参考にした曲（2026-12-30、人間の指示「曲の展開を真似てください」）: supercell「君の知らない物語」。ならったのは、区間の順番と、楽器の増減だけ。旋律・和音・歌詞・録音は使っていない。
- 曲「ブルーモーメント」（U18-05・仮、2026-12-30）で書かなければいけないクレジット: Naked Drums、Salamander Grand Piano、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表のとおり（スネアの鉄の音は Frankensnare＝CC0）。歌は重音テト（規約は上の「歌声の素材」）。シンセと効果音は使っていない。
- 曲「スタンバイ」（U18-06・仮、2026-12-31）で書かなければいけないクレジット: Naked Drums、Salamander Grand Piano、Headroom Piano（右のピアノ）、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表のとおり。歌は重音テト（規約は上の「歌声の素材」）。無線の「ザー」「ザッ」は、計算で作った（録音は使っていない）。
- 曲「忘れられない瞬間(とき)を今ここに」（U18-07・仮、2026-12-31）で書かなければいけないクレジット: Naked Drums、Salamander Grand Piano、Headroom Piano（右のピアノ）、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表のとおり。アコギは Shinyguitar（CC0・不要）。歌は重音テト（規約は上の「歌声の素材」）。シンセと効果音は使っていない。
- 曲「忘れられない瞬間(とき)を今ここに」クール版（U18-08・仮、2026-12-31）で書かなければいけないクレジット: Naked Drums、Salamander Grand Piano、Headroom Piano（切って弾くピアノ）、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表のとおり。ベースは Growlybass、ギターは Black And Green Guitars と Shinyguitar、止まった時間がもどる「ドーン」は Big Rusty Drums と Frankensnare（どれも CC0・不要）。シンセ・凍る和音・指のパチン・心臓の音は計算で作った。歌は重音テト（規約は上の「歌声の素材」）。
- 曲「インクライン」（U18-09・仮、2026-12-31）で書かなければいけないクレジット: Naked Drums、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表のとおり。ベースは Growlybass、ギターは Black And Green Guitars・Emilyguitar・Shinyguitar、ドロップの「ドーン」は Big Rusty Drums と Frankensnare（どれも CC0・不要）。ドロップの低い一撃と、机に落ちるペンの音は計算で作った。歌は重音テト（規約は上の「歌声の素材」）。参考にした曲（「ヒトリエみたいな曲」）からは、速さ・編成・弾き方の特徴だけを学び、旋律・リフ・和音の並び・歌詞・録音は使っていない。
- 曲「ムーンサルト」（U18-10・仮、2026-12-31）で書かなければいけないクレジット: Naked Drums、Salamander Grand Piano、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表のとおり。ベースは Growlybass、月の音（フレットレス）は Pastabass、ギターは Black And Green Guitars・Emilyguitar・Shinyguitar、ドロップの「ドーン」は Big Rusty Drums と Frankensnare（どれも CC0・不要）。鐘・エレピ・ドロップの低い一撃は計算で作った音。合いことば「だるまさんがころんだ」は昔からある遊びの言葉で、わらべ歌の節は使っていない
- 曲「satellite」（U18-11・仮、2027-01-01）で書かなければいけないクレジット: Naked Drums（ふだんのドラムと、ゴスペル・チョップスのドラム）、Salamander Grand Piano、Marshall JVM のアンプの学習データ、Dark Days のアンプとスピーカー、Adventure Kid のスピーカー。書き方は上の表のとおりで、曲のページ「12月30日からの曲」に、もう書いてある。スネアの鉄の音は Frankensnare、ベースは Growlybass、ギターは Black And Green Guitars・Emilyguitar・Shinyguitar（どれも CC0・不要）。鐘・うしろの和音・低い一撃は計算で作った音。歌は重音テトの英語音源（規約は上の表。音源はリポジトリに入れていない）
- 曲「Blinker」（U18-12・仮、2027-01-01）で書かなければいけないクレジット: MuldjordKit（電子ドラムに重ねた、生のドラムの録音。CC BY 4.0）。書き方は「Drum samples: MuldjordKit by Lars Muldjord / DrumGizmo, SFZ by kinwie (CC BY 4.0), edited」で、曲のページ「12月30日からの曲」に、もう書いてある。スネアの鉄の音は Frankensnare、フェルトのピアノは VCSL、くじらの声にしたフレットレスのベースは Pastabass（どれも CC0・不要）。そのほかのシンセ・低音・鐘と、ウインカー・ナビの「ピンポン」・エンジン・ドアの音は、自分で計算して作った音。歌は重音テトの英語音源（規約は上の表。音源はリポジトリに入れていない）
- 曲「Priceless」（U18-13・仮、2027-01-02）で書かなければいけないクレジット: Naked Drums（さいごのサビの生のドラムと、ゴスペル・チョップス）、MuldjordKit・CrocellKit（電子ドラムに重ねた録音）、Headroom Piano、Greg Sullivan's E-Pianos（歪ませたエレピ）、Marshall JVM のアンプの学習データ、Dark Days のスピーカー、Adventure Kid のスピーカー。書き方は上の表のとおりで、曲のページ「12月30日からの曲」に、もう書いてある。スネアの鉄の音は Frankensnare、フェルトのピアノは VCSL、低音の一部は Black And Blue Basses、「ドーン」は Big Rusty Drums と Frankensnare（どれも CC0・不要）。そのほかのシンセ・低音・オルゴール（自作の音源 kfb-music-box）と、木づち・ドアのベル・カップの音は、自分で計算して作った音。歌は重音テトの英語音源（規約は上の表。音源はリポジトリに入れていない）
- 参考にした人（2027-01-02、人間の指示「レディ・ガガみたいな曲」）: 調べたのは、記事に書いてある作り方（編成・声の重ね方・太鼓の打ち方・低音の動かし方・場面の作り方）だけ。旋律・和音の並び・歌詞・題・お話・録音は使っていない。
- 参考にした曲（2026-12-30、人間の指示「君の知らない物語(supercell)みたいな曲」）: 調べたのは、編成・場面の順番と長さ・1小節に入る言葉の数・和音の種類・音の高さの範囲だけ。旋律・和音の並び・歌詞・お話・録音は使っていない。元の曲の調・始まりの和音・サビの和音・サビの旋律の形は「使わないもの」として台本の頭に書いた。
