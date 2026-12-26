# プロ音源（tools/prosound）

2026-12-27、人間の指示「もっと全体的にプロ仕様の音源を作り上げて」で作った、ドラム・ベース・エレキギター・アコギ・ピアノの音源と、弾かせる道具です。

作曲ソフトの音源（SF3）は、ブラウザで鳴らすために、録音を減らして小さくしてあります。ここでは、曲を書き出すときだけ使う前提で、録音を減らさずに使います。曲（JSON）の書き方は、これまでと同じです。

## これまでの音源とのちがい

| 楽器 | これまで（SF3） | プロ音源 |
|---|---|---|
| ドラム | 強さ5段 × くり返し2通り。マイクの音は、まぜたあと（ほぼまん中） | 強さ5段（ほかは3段）× くり返し10通り。近くのマイク・上のマイク・部屋のマイクを別々に持っていて、スタジオと同じようにまぜる |
| ベース | 録音30個・強さ1段・くり返しなし（`bass-jpop`） | 半音ごと42音 × 強さ4段 × くり返し4通り（672個）と、指を離す音 |
| エレキギター | 1つの音に1〜3通り | 2本のちがうギター。半音ごと47音 × 強さ3段 × くり返し2〜4通り（1本430個）と、弦を止める音・ハンマリング。左と右で別のギターを弾く |
| アコギ | エレキの弦の音を、澄んだアンプに通して代わりにしていた（または、録音16個・強さ1段のマーティン） | マイクで録った鉄の弦のギター。3半音ごとの17音 × 強さ4段 × くり返し4通り（272個）。明るさは、マーティンの録音を測って合わせた |
| ピアノ | 強さ2段・まん中だけ | 強さ16段・左右あり・ペダルを踏んだときの弦の共鳴・指を離した音 |

## 使い方

1. 録音を取り寄せる（1回だけ。あわせて約1GB。置き場は `/home/claude/pro`、変えるときは環境変数 `PROSOUND`）

       git clone --filter=blob:none --no-checkout https://github.com/sfzinstruments/WilkinsonAudio.NakedDrums
       python3 -I tools/prosound/fetch_drums.py <その置き場> /home/claude/pro/drums
       python3 -I tools/prosound/fetch_bass.py <Black And Blue Basses の置き場> /home/claude/pro/bass
       python3 -I tools/prosound/fetch_guitar.py <ファイル名の一覧> /home/claude/pro/guitar
       python3 -I tools/prosound/fetch_acoustic.py <ファイル名の一覧> /home/claude/pro/guitar
       python3 -I tools/prosound/fetch_piano.py /home/claude/pro/piano

2. 曲の楽器を、プロ音源で弾き直して、ステム（楽器ごとの音）にする

       python3 tools/prosound/render_band.py <曲の JSON> <出力の置き場> [--gtr ギターの JSON] [--tones 音づくりの表.json] [--old 前のステムの置き場] [--only drums,bass]

   ドラム・ベース・ピアノは、曲の JSON から作曲ソフトの書き出し（人間らしいずれと強さ入りの MIDI）を通して弾きます。ギターは、弦1本を1パートに書いた JSON（`band_lib.Guitars` が書くもの）を読みます。

3. できたステムを、いつものミックス（`tools/composer/mix_engine.py` など）に渡す

1つの楽器だけ試すとき: `drums.py`・`bass.py`・`piano.py` は、MIDI を渡せば、それだけで鳴ります。

## 弾き方の決まり

- 同じ録音を続けて使わない。足りないときは、となりの半音の録音を、高さを直して借りる
- 音の頭は、録音ごとに「はじいた・たたいた瞬間」を測ってそろえる（書いた拍の 3ミリ秒あと）。指がふれる小さな音は、その前に鳴る
- 録音ごとの高さのずれ（最大23セント）と、大きさのむらを測って直す
- ギターは、弦をぜんぶ足してからアンプに通す（弦どうしの音がアンプの中で混ざるのが、本物の和音の響き）。ビブラートは付けない
- ドラムのハイハットは、閉じる・踏むと、開いた音が止まる

## 音づくり

- ドラム: 目標は、人間が好きな「眠れない辞書」のドラムの明るさ（`drums.TARGET["jisho"]`）。`--room` で部屋の響き、`--dry` で近くのマイクの量
- ベース: `pop`（ふつう）・`jrock`（少し歪ませる）・`clean`・`loud`
- ギター: `guitar.TONES`。アンプは学習式（`assets-src/nam-models`）を C で動かす（`nam.c`。PyTorch の計算と 0.000001 まで同じ）。`tgt` は、人間が聞いて決めた前の音（`running-wall` など）を測った明るさ
- アコギ: `acoustic`・`acoustic-soft`（高い所をおさえた、やわらかい版）。アンプは通さない
- ピアノ: `pop`（バンドの中で通る）・`natural`・`soft`

## クレジット

- ドラム: Naked Drums（Wilkinson Audio、CC BY 4.0）… **必要**
- ピアノ: Salamander Grand Piano V3（Alexander Holm、CC BY 3.0）… **必要**
- ベース: Black And Blue Basses、エレキギター: Black And Green Guitars、アコギ: Shinyguitar（どれも Karoryfer Samples、CC0）… 不要
- ギターのアンプと箱: 使った音色によって必要（`docs/assets-credits.md`）

## 数字での確かめ（2026-12-27。音質の点数は Audiobox Aesthetics の PQ / CE。10点満点）

| | 前 | 新 |
|---|---|---|
| ラブオール（歌入り） | 8.09 / 6.74 | 8.18 / 6.96 |
| ラブオール（伴奏だけ） | 8.20 / 7.58 | 8.26 / 7.67 |
| アコギだけ | 7.42 / 7.05 | 7.99 / 7.70 |
| ピアノだけ | 7.70 / 6.78 | 7.85 / 7.3 |
| ドラムだけ | 7.73 | 7.80 |

- できあがりの明るさ（高さごとの量）は、人間が好きな「眠れない辞書」と、どの高さも 2dB 以内（伴奏どうし）
- 歪みなしのエレキギター（`crystal`）は、前の録音（Emily）のほうが点が高かったので、前のまま使う
- 作者は音を聞けない。最後は人間の耳で決める
