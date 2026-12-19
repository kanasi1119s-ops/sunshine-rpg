# Surge XT を作曲ソフトにつなぐ（直接鳴らす）と、現代シンセ20

2026-12-19 記録。人間「新しい音を作ってみて。現代の作曲家がよく使う音を20種類」「それか、作曲ソフトに surge つなげて」。

## しくみ
- 曲の JSON のパートに `surge` を書くと、書き出しのとき（tools/composer/song-lib.mjs → `surge-live.mjs`）にそのパートの音符を集め、
  `tools/surge/surgelive.py` が **Surge XT のエンジンに直接弾かせて** 音を作り、録音トラック（score.audioTracks）として曲に入れる。
  録音して音源ファイルにする方法（tools/surge/sample.py・surge-*.sf3）とちがい、つまみを変えればその音で鳴り直す。LFO・グライド・エンベロープも本物のまま。
- 同じ設定（パッチ・つまみ・左右）のパートは1台の Surge にまとめて弾く（和音が1つのシンセで鳴る）。作った音は /tmp/surgelive-cache に取っておく。
- パートの `volume`（0.2 が標準）が大きさ、`pan` が左右。パートの `fx` は使えない（Surge の中の FX を使う）。

```json
{"role": "和音", "instrument": "pad", "notes": "…", "volume": 0.2, "pan": 0,
 "surge": {"patch": "fb-wobble-chord",
           "params": {"A Filter 1 Resonance": "32.5%", "A Filter 1 Cutoff": 14.2, "A Osc 2 Volume": "-6dB"},
           "mods": [["A Filter 1 Cutoff", "lfo1", 0.3]],
           "sync": {"A LFO 1 Rate": "1/16"}, "gain": 1.0, "human_ms": 3, "tail": 3}}
```

- つまみの名前と範囲: `python3 tools/surge/surgelive.py params <パッチ名>`（762 個。名前・いまの値・範囲・表示）。
- 値: 数字＝Surge の中の値／"35.7%"＝つまみの一番下〜一番上を 0〜100%（小数まで細かく）／"-6dB"＝音量のつまみ（0〜1。値の3乗が大きさ）／種類は表示の名前（"LP 24 dB"・"Reverb 2" など）。
- テンポに合わせる速さ: "1/8"・"1/4t"（3連）・"1/8d"（付点）。作った音の `.json` の `sync` が既定、曲の `sync` で上書き。

## Surge XT のエンジン（surgepy）の用意
プラグインの配布物は取れなかったので、ソースから Python 版だけを組み立てた（JUCE・画面なし）。
```
git clone --depth 1 https://github.com/surge-synthesizer/surge /home/claude/ext/surge
cd /home/claude/ext/surge && git submodule update --init --depth 1 <JUCE・melatonin・clap-juce 以外の libs>
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DSURGE_SKIP_JUCE_FOR_RACK=ON -DSURGE_BUILD_PYTHON_BINDINGS=ON \
      -DSURGE_BUILD_TESTRUNNER=OFF -DSURGE_BUILD_FX=OFF -DSURGE_BUILD_XT=OFF -DSURGE_BUILD_CLAP=OFF
ninja -C build surgepy          # 2コアで約8分
ln -sfn /home/claude/ext/surge/resources/data /usr/local/share/surge-xt   # 工場出荷のパッチ・波形
```
置き場所が違うときは環境変数 `SURGEPY_DIR`。

## つまずいた所（同じことをしないために）
1. **音量のつまみは dB ではない**: `A Osc 2 Volume` などは 0〜1 で、値の3乗が大きさ（0.5＝−18dB）。dB の数字をそのまま入れると最小（−inf）になり、2本め・3本めの音が消える。
2. **FX の種類は番号で切りかえる**: 表示の名前を順に試して切りかえると FX が読みこまれず、中身のつまみ（Mix など）の値が入らない。`surgelive.py` は表（FX_TYPES）の番号で入れる。
3. **種類を変えたら何十回か動かす**: FX の中身のつまみは、エンジンを 64 回ほど動かしてから使えるようになる（`refresh()`）。
4. **1つの処理で Surge を2台作らない**: パッチの目録のデータベースを取り合って落ちる（SQL Error 5）。
5. **"%" は範囲全体に対して**: 範囲が −1〜1 のつまみ（Room Size など）で "60%" は 0.2 になる。こういうつまみは数字で書く。
6. 強いレゾナンスのフィルターを一瞬で開くと、鳴り始めにパチッと出る（アシッドベースはフィルターのアタックを 4ms に）。オルガンのサイン波は位相をそろえないと鳴り始めにパチッ（Retrigger を On）。

## 現代シンセ20（assets-src/surge-patches/modern/。作り方は tools/surge/build_modern20.py）
すべて Init Saw から組み立てた。見本の聞き比べはアーティファクト「Surge XT 現代シンセ20」。
| 名前 | 中身 |
|---|---|
| fb-supersaw-chord | ソー9本（21cent）＋1オクターブ上5本、LP12 が 0.12 秒でふくらむ、HP 170Hz、軽い歪み、Reverb 2 |
| fb-wobble-chord | ソー7本＋矩形、LP24 を 1/8 の三角の LFO で開閉 |
| pump-pad | ソー7本、のこぎりの LFO（1/4）で音量を凹ませる（サイドチェイン風） |
| analog-pad | ソー4本＋矩形の PWM、OB-Xd 12dB、アタック 0.6 秒、ドリフト |
| shimmer-pad | サイン3本（1オクターブ上）＋ソー5本、アタック 1.4 秒、長い残響（7.5 秒） |
| synth-brass | ソー3本＋少しずらしたソー、LP24 がフィルターEG で開く |
| house-organ-stab | サインを3つ（基音・1オクターブ上・2オクターブ上）、短い減衰、ロータリー |
| hyper-pluck | ソー3本＋矩形、LP24 が 0.17 秒で閉じる |
| tropical-pluck | FM2（3倍）、鳴った瞬間だけ明るく、すぐ丸く |
| glass-bell | FM3、変調の深さが 0.9 秒で減る、2.2 秒で消える |
| lofi-ep | FM2（1倍＋14倍を少し）、テープの揺れ（Tape） |
| glide-lead | Modern（ソー＋矩形）、モノ・グライド 70ms、遅れて入る 5.6Hz の揺れ |
| vowel-lead | Twist の Vowels/Speech、0.5Hz で「あ」「お」に動く、グライド |
| 808-glide | サイン、鳴った瞬間に音程が上から落ちる、歪み、グライド 85ms |
| sub-sine | サイン、軽い歪み、LP 900Hz |
| reese-bass | ソー2本×2（ずれ 24〜30cent）、LP24 640Hz、ゆっくりうなる |
| growl-bass | FM2＋ラダーのフィルターを 1/8 で動かす |
| acid-bass | ダイオードラダー（レゾナンス強め）、フィルターEG、強さで開く、グライド |
| riser | ソー7本＋ノイズ、7 秒かけて音程と明るさが上がる |
| impact-down | サイン（1オクターブ下）＋ノイズ、音程が落ちる、長い残響 |

## クラウド（Claude のチャット側）での用意（2026-12-19）
- 空き容量が少ないので、ソースを取ったあと `.git`（約320MB）と `resources/data/patches_3rdparty`・`wavetables_3rdparty`（約400MB）を消した。
  工場出荷のパッチ・波形（patches_factory・wavetables）は残す。作った20種は Init Saw からなので、3rdparty が無くても鳴る。
- サブモジュールは JUCE・melatonin_inspector・clap-juce-extensions を除いて、決まったコミットだけを1つずつ取った（`git fetch --depth 1 origin <コミット>`）。
- 組み立ては上と同じ cmake・ninja（2コアで約10分）。`SURGEPY_DIR=/home/claude/ext/surge/build/src/surge-python`。

## 書き出したステムの1本を Surge の音に入れかえる（tools/vt3/surge_stem.py）
- 曲の JSON のパートを名前の頭で選び、その音符を Surge に弾かせて1本の WAV にする。
  `python3 tools/vt3/surge_stem.py <曲.json> "キラキラしたプラック" <設定.json> <出力.wav>`
- できた WAV を、もとのステムと同じ大きさ（RMS）にそろえて .stems.json の1本と入れかえ、いつものミックスダウン（kao_mixfinish.sh）にかける。
  「まだ試していないこと: ミックスダウンに Surge のパートが入るか」は、この形なら入る（「つまずきスター」で確かめた）。
