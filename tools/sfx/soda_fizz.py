#!/usr/bin/env python3
"""メロンソーダの「ぽん」と泡の音を、数式で作る（2026-12-21「キュートキュートスパイシー」のはじめの効果音）。

  python3 tools/sfx/soda_fizz.py <出力.flac> --seconds 247.5 [--at 0.08] [--fizz 5.0]

  ・ぽん: 栓が抜ける音。低い「ぽ」（140Hz から 70Hz へ落ちるサイン）と、短い口の鳴り（900Hz 前後）と、ごく短い空気の音
  ・しゅわ: 4〜10kHz のやわらかい息の音が、ふくらんでから、ゆっくり消えていく
  ・泡: 小さな泡がはじける音。1つ 3〜8ms の、少しだけ音程が上がるサイン（前後をなめらかにして、プチッにならないようにする）。
        はじめは多く、だんだん少なく。左右にちらす
  曲の長さと同じ長さのステムにして、ミックスダウンのステムに足して使う（音量はステムの dB で決める）。
"""
import argparse
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("--seconds", type=float, required=True)
ap.add_argument("--at", type=float, default=0.08, help="ぽんの時刻（秒）")
ap.add_argument("--fizz", type=float, default=5.0, help="泡が聞こえる長さ（秒）")
ap.add_argument("--seed", type=int, default=1227)
a = ap.parse_args()
SR = 44100; n = int(a.seconds * SR); rng = np.random.default_rng(a.seed)
L = np.zeros(n); R = np.zeros(n)
def add(sig, t0, pan=0.0):
    i = int(t0 * SR); j = min(n, i + len(sig))
    if j <= i: return
    gl, gr = np.sqrt(0.5 * (1 - pan)), np.sqrt(0.5 * (1 + pan))
    L[i:j] += sig[:j - i] * gl; R[i:j] += sig[:j - i] * gr
def env(m, att, tau):
    t = np.arange(m) / SR; e = np.minimum(1, t / att) * np.exp(-t / tau); return e
# ---- ぽん ----
m = int(0.12 * SR); t = np.arange(m) / SR
f = 70 + 70 * np.exp(-t / 0.02); thump = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(m, 0.002, 0.03)
mouth = np.sin(2 * np.pi * (950 - 200 * t / 0.12) * t) * env(m, 0.0015, 0.012) * 0.5
air = sosfilt(butter(2, [800, 4000], "bandpass", fs=SR, output="sos"), rng.standard_normal(m)) * env(m, 0.001, 0.006) * 0.35
add((thump * 0.9 + mouth + air) * 0.6, a.at)
# ---- しゅわ（息の音） ----
m = int((a.fizz + 1.5) * SR); t = np.arange(m) / SR
hiss = sosfilt(butter(2, [4000, 10000], "bandpass", fs=SR, output="sos"), rng.standard_normal((2, m)), axis=1)
he = np.minimum(1, t / 0.08) * np.exp(-t / (a.fizz * 0.35)) * 0.05
i0 = int((a.at + 0.03) * SR); j0 = min(n, i0 + m)
L[i0:j0] += hiss[0, :j0 - i0] * he[:j0 - i0]; R[i0:j0] += hiss[1, :j0 - i0] * he[:j0 - i0]
# ---- 泡 ----
tt = a.at + 0.04
while tt < a.at + a.fizz + 1.0:
    k = tt - a.at; rate = 140 * np.exp(-k / (a.fizz * 0.3)) + 4
    tt += rng.exponential(1 / rate)
    d = rng.uniform(0.003, 0.008); m = int(d * SR); tb = np.arange(m) / SR
    f0 = rng.uniform(2500, 8000); f = f0 * (1 + 0.12 * tb / d)
    blip = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(m) * rng.uniform(0.015, 0.06) * np.exp(-k / (a.fizz * 0.4))
    add(blip, tt, rng.uniform(-0.8, 0.8))
y = np.stack([L, R], 1); p = np.abs(y).max(); y = y * (0.5 / p)
sf.write(a.out, y, SR, subtype="PCM_24")
print(f"○ ソーダの音: {a.out}（ぽん {a.at}秒・泡 {a.fizz}秒・山 0.5）")
