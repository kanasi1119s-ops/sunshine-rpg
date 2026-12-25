#!/usr/bin/env python3
# 参考の録音7（2026-12-26 人間「これ分析して音源つくって」）を測って、数式で一から作ったシンセ。録音の音は使っていない（数値だけ）。
#   360 kfbTwinSquare  1オクターブちがいの四角い波を2つ重ねた、のびるリード。
#     測ったこと: のびている音7つの倍音を、録音全体から1つずつ読んだ（E4〜A4 と C4）。
#       下の音を 1 とすると、2・6・10・14 倍が強く（−0・−7・−14・−20dB）、そのあいだの奇数（1・3・5・7・9）は −4・−18・−22・−24・−28dB。
#       ＝ 上の音（1オクターブ上）はほぼ四角い波（太さ 47%）、下の音はそれより丸い四角い波。5.5kHz から上は急に落ちる。
#       ゆれ（ビブラート）は 2〜5 セントでほとんど無い。左右のちがいも 1dB まで＝まん中で鳴る。入りは 20〜30ms。のびているあいだ、小さくならない
#   使い方: python3 tools/surge/ref7_set.py [--wav-only]
import os, sys
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hard_set as H
SR = H.SR; rng = np.random.default_rng(326)
# 低い音の倍音ごとの丸め（奇数だけ。測った値 − 四角い波）と、全体の明るさの線（Hz, dB）
LOW = {1: 0.0, 3: -4.5, 5: -4.0, 7: -3.0, 9: -5.0, 11: -6.0, 13: -7.0}
CURVE = [(20, 0), (1200, 0), (1569, -3.0), (2000, 2.5), (2400, 2.0), (3300, 3.0), (3900, 0.0), (4600, 0.5), (5500, -4.0), (6200, -7.5), (7100, -16.5), (8000, -20.0), (10000, -30.0), (14000, -44.0), (20000, -60.0)]
def curve(f): return np.interp(f, [c[0] for c in CURVE], [c[1] for c in CURVE])
def square(f, d, t, ph, det=0.0, shape=None):
    y = np.zeros(len(t)); k = 1; g = f * 2 ** (det / 1200)
    while k * g < 15000 and k < 200:
        a = abs(np.sin(np.pi * k * d)) / k / np.sin(np.pi * d)
        db = curve(k * g) + ((LOW.get(k, -8.0) if k % 2 else -6.0) if shape == "low" else 0.0)
        if a > 1e-5: y += a * 10 ** (db / 20) * np.sin(2 * np.pi * k * g * t + ph * k)
        k += 1
    return y
def twin_square(m, sec=4.0):
    """鳴らす高さ＝下の音。上の音は、その1オクターブ上"""
    n = int(sec * SR); t = np.arange(n) / SR; f = H.hz(m); L = np.zeros(n); R = np.zeros(n)
    up = 2 * f                                                              # 上の音: 四角い波。まん中に1本、左右にごくうすく 5セントずらした物
    c = square(up, 0.47, t, 0.3); L += c; R += c
    a = square(up, 0.47, t, 1.7, -5.0); b = square(up, 0.47, t, 2.9, 5.0); g = 10 ** (-13 / 20); L += a * g; R += b * g
    lo = square(f, 0.5, t, 0.9, shape="low") * 10 ** (-3.5 / 20); L += lo; R += lo
    y = np.stack([L, R], 1); env = np.minimum(1, t / 0.022) ** 1.3          # 入りは 20ms ほど。出だしだけ、ほんの少し明るい
    br = H.filt(y, "highpass", 2200) * (0.35 * np.exp(-t / 0.05))[:, None]
    return H.filt(y + br, "highpass", 70) * env[:, None]
if __name__ == "__main__":
    name, prog, keys, sec, rel = "twin-square", 360, list(range(43, 91, 3)), 4.0, 0.16
    d, lines = H.build_keyed(name, twin_square, keys, True, sec); sfz = os.path.join(d, name + ".sfz"); open(sfz, "w").write("\n".join(lines) + "\n"); print(sfz)
    if "--wav-only" not in sys.argv: print(name, H.run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, f"kfb-{name}", "--program", str(prog), "--seconds", f"{sec + 0.1:.2f}", "--rr", "1", "--q", "7", "--release", str(rel), "--fade", "0.03", "--stereo", "--loop"]))
