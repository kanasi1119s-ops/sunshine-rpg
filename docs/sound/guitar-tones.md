# ギターの音色プリセット（guitarTone）

人間が聞き比べて「いい」と言ったギターの音を、名前で使い回すための一覧。中身は `src/audio/guitar-tones.ts`。
AIソング形式のパートに `"guitarTone": "<名前>"` と書くと、アンプ・歪み・高音・キャビネット・残響・ディレイがまとめて入る。
パートに同じ項目（`amp`・`reverb` など）を書けば、そちらが優先。プリセットを使った曲は、自動のしゃくり（`autoScoop`）も止まる。

| 名前 | 音 | 中身 | 決めた日・曲 |
|---|---|---|---|
| `warm-lead-a` | 響く温かいリード。浅い歪みで中域（1〜2kHz）が太く、2〜4kHz を丸める | `amp: lead`・drive 1.0・tone -3・残響 0.32・ディレイ 0.75拍（mix 0.18・feedback 0.35）＋プレート 0.16 | 2026-10-15『ネオンハートビート』聞き比べ A |
| `warm-lead-b` | こもった軽い歪みのリード。中域（500Hz〜2kHz）が厚く丸い | `amp: overdrive`・drive 1.2・tone -4・録音キャビネット `dfc-ampmix`・残響とディレイは A と同じ | 2026-10-15『ネオンハートビート』聞き比べ B（曲の標準） |
| `running-wall` | 左右いっぱいの歪みの壁。125〜400Hz が厚く、5kHz から上は丸い | `amp: namJVM`・drive 1.0・ゲート 15・tight 0.5（120Hz）・箱は左 V30／右 Greenback・EQ（低い所 −2.5・330Hz −3・1.4kHz +1・3.3kHz −2） | 2026-12-26 参考の録音7（docs/sound/reference-tones.md）。人間の確認はまだ |
| `ringing-arp` | 1音ずつ弾いて、鳴らしたまま重ねる分散和音。消えずにのびる | `amp: namJVM`・drive 0.7・ゲートなし・ハイパス 140Hz・420Hz +3・800Hz −3・1.85kHz +5・小さな部屋 0.12 | 同上 |

- どちらも、ビブラート（`~`）・チョーキング（`^`）・自動のしゃくりなし（banned-sounds 17）。旋律やソロの `leadGuitar`・`guitar` 向け。
- `warm-lead-b` は録音キャビネット（David Fau Casquel、CC BY 3.0）を通す。この音をゲームに入れるときはクレジットが必要（docs/assets-credits.md）。キャビネットIRは作曲ソフトだけにあるので、ゲーム本体で鳴らすとキャビネットなしの音になる。
- 足すとき: 聞き比べで人間が選んだ音だけを、`GUITAR_TONES` に名前・説明・決めた経緯と一緒に足し、この表にも書く。

例:
```json
{ "instrument": "leadGuitar", "role": "旋律", "volume": 0.16, "pan": 0.08, "gainDb": 3, "guitarTone": "warm-lead-b", "notes": "..." }
```

## アコギ版の作り方（2026-10-15）
- 生成スクリプトに `ACOUSTIC=1` を付けると、旋律のギターを `instrument: guitar`・`amp: clean`・`humanPitch: 0`・`noRestrike: true`・プレート少し、にして1オクターブ下げて弾く（例: `_gen/natsu-tonari.py`・`_gen/midnight-velvet.py`）。
- 音源: 鉄弦の生音は `--guitar shiny-acoustic`（Shinyguitar のマイク録音。CC0）、ナイロン弦は `--guitar nylon`（FreePats Spanish classical。CC0）。規約の分かる鉄弦アコギの多サンプル音源は見つからなかった。
