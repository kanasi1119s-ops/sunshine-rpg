#!/usr/bin/env python3
"""フライパンの「じゅっ」を、数式で作る（2026-12-21「真夜中のフライパン」の始まり）。

  python3 tools/sfx/sizzle.py <出力.flac> --seconds 242 [--at 0.05] [--len 3.0]

  ・じゅう: 2〜9kHz の息の音を、こまかく強弱をつけてゆらす（油がはねるざわめき）。すっと立ち上がって、ゆっくり静まる
  ・ぱちっ: 小さな油のはね。1つ 2〜6ms の少し音程の下がるサイン（前後をなめらかにして、プチッにならないようにする）。はじめに多く、だんだん少なく
  ・左右にちらす。曲の長さと同じ長さのステムにして、ミックスダウンのステムに足して使う。
"""
import argparse
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--seconds", type=float, required=True)
ap.add_argument("--at", type=float, default=0.05); ap.add_argument("--len", type=float, default=3.0)
a = ap.parse_args(); SR = 44100; n = int(a.seconds * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(1234)
m = int((a.len + 1.0) * SR); t = np.arange(m) / SR
nz = sosfilt(butter(2, [2000, 9000], "bandpass", fs=SR, output="sos"), rng.standard_normal((2, m)), axis=1)
flut = uniform_filter1d(np.abs(rng.standard_normal(m)), int(0.012 * SR)); flut /= flut.max()
env = np.minimum(1, t / 0.03) * np.where(t < a.len * 0.4, 1.0, np.exp(-(t - a.len * 0.4) / (a.len * 0.3))) * (0.5 + 0.5 * flut)
i0 = int(a.at * SR); j0 = min(n, i0 + m)
L[i0:j0] += nz[0, :j0 - i0] * env[:j0 - i0] * 0.25; R[i0:j0] += nz[1, :j0 - i0] * env[:j0 - i0] * 0.25
tt = a.at + 0.02
while tt < a.at + a.len:
    k = tt - a.at; tt += rng.exponential(1 / (60 * np.exp(-k / (a.len * 0.4)) + 3))
    d = rng.uniform(0.002, 0.006); mm = int(d * SR); tb = np.arange(mm) / SR; f0 = rng.uniform(1200, 3500)
    blip = np.sin(2 * np.pi * np.cumsum(f0 * (1 - 0.2 * tb / d)) / SR) * np.hanning(mm) * rng.uniform(0.1, 0.35) * np.exp(-k / (a.len * 0.5))
    i = int(tt * SR); j = min(n, i + mm); pan = rng.uniform(-0.8, 0.8)
    L[i:j] += blip[:j - i] * np.sqrt(0.5 * (1 - pan)); R[i:j] += blip[:j - i] * np.sqrt(0.5 * (1 + pan))
y = np.stack([L, R], 1); y *= 0.5 / (np.abs(y).max() + 1e-9)
sf.write(a.out, y, SR, subtype="PCM_24"); print(f"○ じゅっ: {a.out}（{a.at}秒から {a.len}秒）")
