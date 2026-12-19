#!/usr/bin/env python3
# この曲だけの効果音を一から作る（2026-12-19・NIKKE のウンファの曲「鉄の子守歌」）。numpy で作った音（録音や既存の素材は使っていない）。
#   343 kfbBoltFx:
#     C4＝銃のボルトを引いて戻す「ガチャ・カシャ」（金属がこすれる短い音＋2つの当たり・0.7秒）
#     D4＝たたんだ手紙を開く音（紙がこすれて広がる、小さな音のつぶが3回・1.1秒）
#     E4＝遠くで金属がひとつ鳴る「キン」（やわらかく、長い余韻・2.0秒。静かな場面と終わりに使う）
# 使い方: python3 tools/surge/bolt_fx.py
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parfait_teacher_fx import SR, bp, hp, lp, fade, norm
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def hit(rng, k, f0, g, bright=9000):
    tt = np.arange(k) / SR
    nz = bp(rng.normal(0, 1, (k, 2)), 1500, bright) * np.exp(-tt / 0.004)[:, None]
    ring = sum(a * np.sin(2 * np.pi * f0 * r * tt) for r, a in ((1, 0.5), (2.71, 0.3), (4.13, 0.18))) * np.exp(-tt / 0.03)
    return g * (nz + ring[:, None] * 0.6)

def bolt(seed, sec=0.7):
    rng = np.random.default_rng(seed); n = int(sec * SR); y = np.zeros((n, 2))
    k = int(0.12 * SR); tt = np.arange(k) / SR                                           # 引く: 金属がこすれる
    slide = bp(rng.normal(0, 1, (k, 2)), 2500, 7000) * (np.sin(np.pi * tt / tt[-1]) ** 1.5)[:, None] * 0.35
    y[int(0.02 * SR):int(0.02 * SR) + k] += slide
    for at, f0, g in ((0.0, 1450, 1.0), (0.14, 1180, 0.8), (0.36, 1320, 0.55), (0.47, 1700, 1.0)):   # ガチャ（引き切る）・カシャ（押しこむ）
        s = int(at * SR); kk = min(int(0.09 * SR), n - s); y[s:s + kk] += hit(rng, kk, f0, g)
    k2 = int(0.1 * SR); y[int(0.38 * SR):int(0.38 * SR) + k2] += bp(rng.normal(0, 1, (k2, 2)), 3000, 8000) * np.linspace(0.25, 0, k2)[:, None]
    y[:, 0] *= 1.0; y[:, 1] *= 0.8
    return norm(fade(y, 0.0005, 0.08), 0.8)

def letter(seed, sec=1.1):
    rng = np.random.default_rng(seed); n = int(sec * SR); y = np.zeros((n, 2))
    for at, L, g, p in ((0.0, 0.28, 0.7, 0.4), (0.33, 0.34, 1.0, 0.55), (0.72, 0.3, 0.6, 0.65)):
        s = int(at * SR); k = min(int(L * SR), n - s); tt = np.arange(k) / SR
        crk = rng.normal(0, 1, k) * (rng.random(k) < 0.08) * 3 + rng.normal(0, 0.4, k)         # 紙のこすれ（ぱりぱりした粒）
        m = bp(crk, 1200, 7500) * np.sin(np.pi * tt / tt[-1]) ** 1.2 * g
        y[s:s + k, 0] += m * (1 - p); y[s:s + k, 1] += m * p
    return norm(fade(y, 0.003, 0.1), 0.6)

def ping(seed, sec=2.0):
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    m = sum(a * np.sin(2 * np.pi * 1760 * r * t + rng.random() * 6) * np.exp(-t / d) for r, a, d in ((1, 0.6, 0.9), (2.76, 0.25, 0.4), (5.4, 0.1, 0.15)))
    m += bp(rng.normal(0, 1, n), 3000, 9000) * np.exp(-t / 0.002) * 0.3
    y = np.stack([m * 0.9, m], 1)
    return norm(fade(y, 0.0005, 0.3), 0.55)

if __name__ == "__main__":
    name = "kfb-bolt-fx"; work = f"/tmp/kfbm/{name}"; os.makedirs(work, exist_ok=True)
    sf.write(f"{work}/bolt.wav", bolt(61).astype(np.float32), SR, subtype="FLOAT")
    sf.write(f"{work}/letter.wav", letter(62).astype(np.float32), SR, subtype="FLOAT")
    sf.write(f"{work}/ping.wav", ping(63).astype(np.float32), SR, subtype="FLOAT")
    open(f"{work}/{name}.sfz", "w").write("<region> sample=bolt.wav pitch_keycenter=60 lokey=0 hikey=61\n<region> sample=letter.wav pitch_keycenter=62 lokey=62 hikey=63\n"
                                          "<region> sample=ping.wav pitch_keycenter=64 lokey=64 hikey=127\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", f"{work}/{name}.sfz", name, "--program", "343", "--seconds", "2.1", "--rr", "1", "--q", "5",
                        "--release", "0.2", "--fade", "0.03", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)
