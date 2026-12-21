#!/usr/bin/env python3
"""窓口の呼び鈴「チン」を、数式で作る（2026-12-21「お礼の行列」の始まりと終わり）。

  python3 tools/sfx/desk_bell.py <出力.flac> --seconds 247.5 --at 0.05 246.1

  ・金属の鈴: 基音（約 2.1kHz）と、整数倍からずれた倍音（2.76・5.40・8.93 倍。鐘らしい「キン」とした響き）。高い倍音ほど早く消える
  ・打った瞬間の「チッ」: ごく短い、高い所だけの息の音（前後をなめらかにして、プチッにならないようにする）
  ・左右に少しだけ広げる（2本を数セントずらす）
  曲の長さと同じ長さのステムにして、ミックスダウンのステムに足して使う。
"""
import argparse
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--seconds", type=float, required=True)
ap.add_argument("--at", type=float, nargs="+", default=[0.05]); ap.add_argument("--freq", type=float, default=2093.0)
a = ap.parse_args(); SR = 44100; n = int(a.seconds * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(1233)
def bell(f0, det):
    m = int(3.5 * SR); t = np.arange(m) / SR; y = np.zeros(m)
    for ratio, amp, tau in ((1.0, 1.0, 1.4), (2.76, 0.45, 0.6), (5.40, 0.22, 0.25), (8.93, 0.1, 0.12)):
        y += amp * np.sin(2 * np.pi * f0 * ratio * (2 ** (det / 1200)) * t) * np.exp(-t / tau)
    y *= np.minimum(1, t / 0.0015)
    tick = sosfilt(butter(2, 6000, "highpass", fs=SR, output="sos"), rng.standard_normal(m)) * np.exp(-t / 0.003) * np.minimum(1, t / 0.0008) * 0.25
    return y + tick
bl, br = bell(a.freq, -4), bell(a.freq, 4)
for t0 in a.at:
    i = int(t0 * SR); j = min(n, i + len(bl)); L[i:j] += bl[:j - i]; R[i:j] += br[:j - i]
y = np.stack([L, R], 1); y *= 0.5 / (np.abs(y).max() + 1e-9)
sf.write(a.out, y, SR, subtype="PCM_24"); print(f"○ 呼び鈴: {a.out}（{a.at} 秒）")
