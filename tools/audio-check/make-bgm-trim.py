#!/usr/bin/env python3
"""ゲームBGMの「曲ごとの音量補正」の表（src/audio/bgm-trim.ts）を、測定結果から作る。

使い方:
    node tools/composer/build.mjs                                   # 作曲ソフトの再ビルド
    node tools/audio-check/render-catalog.mjs --raw /tmp/catraw     # ピークをそろえず全曲を書き出す
    python3 tools/audio-check/analyze.py /tmp/catraw/*.wav > /tmp/catraw.json
    python3 tools/audio-check/make-bgm-trim.py /tmp/catraw.json

書き出し（--raw）には、いまの表の「下げる分」が、ゲームと同じく仕上げの回路の手前で掛かっている（「上げる分」は掛からない）。
そこで、新しい補正量 = いまの補正量 +（目標 -15 LUFS − いまの仕上がりの音量）。仕上がりの音量 = 測った値 + いまの「上げる分」。ただし
- 上げるときは、True Peak が -1dBTP を超えない範囲まで（TP の余裕ぶんだけ）
- 上げるのは +12dB まで、下げるのは -24dB まで
下げると回路の頭打ちがなくなる分、音量は補正量ほどには下がらないので、**値が落ち着くまで 2〜3回くり返す**（書き出し先は毎回新しく）。
曲を作り直したり足したりしたら、同じ手順で作り直す。
"""
import json
import re
import sys

TARGET_LUFS = -15.0
MAX_BOOST_DB = 12.0
MAX_CUT_DB = 24.0
CEILING_TP = -1.0

data = json.load(open(sys.argv[1], encoding="utf-8"))
# 今回測っていない曲（保管庫の曲など）の値は、いまの表のまま残す
rows = {k: float(v) for k, v in re.findall(r'"([\w-]+)": (-?[\d.]+)', open("src/audio/bgm-trim.ts", encoding="utf-8").read())}
for name, v in data.items():
    song = name[:-4] if name.endswith(".wav") else name
    old = rows.get(song, 0.0)
    gain = old + TARGET_LUFS - (v["I"] + max(0.0, old))
    if gain > 0:
        gain = min(gain, max(0.0, CEILING_TP - v["TP"]))  # 上げすぎてピークが天井を超えないように
    gain = max(-MAX_CUT_DB, min(MAX_BOOST_DB, gain))
    rows[song] = round(gain, 1)

lines = [
    "// 曲ごとの音量補正（dB）。`tools/audio-check/make-bgm-trim.py` が測定結果から作る（手で書き換えない）。",
    f"// 目標 {TARGET_LUFS} LUFS、上げるのは +{MAX_BOOST_DB:g}dB、下げるのは -{MAX_CUT_DB:g}dB まで、上げるときは True Peak が {CEILING_TP}dBTP を超えない範囲まで。",
    "// 下げる分は仕上げの回路（コンプ・リミッター）の手前で、上げる分は後ろで掛ける（`splitTrim`）。",
    "// 曲どうしの音量差（測定で最大 約22dB）を縮めて、場面が変わるたびの音量の飛びをなくす。",
    "export const BGM_TRIM_DB: Record<string, number> = {",
]
for k in sorted(rows):
    lines.append(f'  "{k}": {rows[k]},')
lines.append("};")
open("src/audio/bgm-trim.ts", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"{len(rows)}曲の補正表を src/audio/bgm-trim.ts に書きました（最小 {min(rows.values())}dB、最大 {max(rows.values())}dB）")
