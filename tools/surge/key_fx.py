#!/usr/bin/env python3
# この曲だけの効果音を一から作る（2026-12-18・NIKKE のイサベルの曲「消印のない恋」）。numpy で作った音（録音や既存の素材は使っていない）。
#   338 kfbKeyFx:
#     C4＝鍵がまわって錠が開く「カチャリ」（金属の小さな当たり2つ＋ばねの短い鳴り＋錠の箱の低い響き・0.6秒）
#     D4＝鍵の小さなゆれ（細い金属がふれあう高い音が3〜4回・0.9秒）
#     E4＝絵はがきを指でなでる紙の音（紙のこすれが1往復・1.0秒）
# 使い方: python3 tools/surge/key_fx.py
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parfait_teacher_fx import SR, bp, hp, lp, fade, norm
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def tick(rng, n, f0, dec, amp):
    t = np.arange(n) / SR
    noise = bp(rng.normal(0, 1, n), 2000, 10000) * np.exp(-t / 0.003)
    ring = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((f0, 0.5), (f0 * 2.76, 0.3), (f0 * 5.4, 0.15))) * np.exp(-t / dec)
    return (noise / (np.abs(noise).max() + 1e-9) + ring) * amp

def unlock(seed, sec=0.6):
    rng = np.random.default_rng(seed); n = int(sec * SR); y = np.zeros(n); t = np.arange(n) / SR
    for t0, f0, a in ((0.0, 3100, 0.7), (0.11, 2450, 1.0)):
        s = int(t0 * SR); y[s:] += tick(rng, n - s, f0, 0.035, a)
    spring = np.sin(2 * np.pi * 1180 * t) * np.exp(-np.maximum(0, t - 0.11) / 0.06) * (t > 0.11) * 0.18
    box = lp(rng.normal(0, 1, n), 380) * np.exp(-np.maximum(0, t - 0.11) / 0.05) * (t > 0.11)
    m = y + spring + 0.5 * box / (np.abs(box).max() + 1e-9)
    return norm(fade(np.stack([m * 0.95, m], 1), 0.0005, 0.12), 0.8)

def jingle(seed, sec=0.9):
    rng = np.random.default_rng(seed); n = int(sec * SR); y = np.zeros((n, 2))
    for t0, f0, a, p in ((0.0, 4200, 0.8, 0.4), (0.13, 5100, 0.6, 0.6), (0.24, 3700, 0.7, 0.45), (0.41, 4700, 0.4, 0.55)):
        s = int(t0 * SR); m = tick(rng, n - s, f0, 0.09, a); y[s:, 0] += m * (1 - p); y[s:, 1] += m * p
    return norm(fade(y, 0.0005, 0.2), 0.7)

def paper(seed, sec=1.0):
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; w = t / t[-1]
    env = np.where(w < 0.5, np.clip(np.sin(np.pi * w * 2), 0, 1) ** 1.5, np.clip(np.sin(np.pi * (w - 0.5) * 2), 0, 1) ** 1.5 * 0.7)    # 1往復（行きと、少し弱い帰り）
    grain = bp(rng.normal(0, 1, n), 1500, 7000) * (1 + 0.5 * np.sign(rng.normal(0, 1, n)) * (rng.random(n) < 0.02))
    m = grain * env
    y = np.stack([m * (0.6 + 0.3 * w), m * (0.9 - 0.3 * w)], 1)
    return norm(fade(y, 0.02, 0.1), 0.55)

if __name__ == "__main__":
    name = "kfb-key-fx"; work = f"/tmp/kfbm/{name}"; os.makedirs(work, exist_ok=True)
    for nm, y in (("unlock", unlock(61)), ("jingle", jingle(62)), ("paper", paper(63))): sf.write(f"{work}/{nm}.wav", y.astype(np.float32), SR, subtype="FLOAT")
    open(f"{work}/{name}.sfz", "w").write("<region> sample=unlock.wav pitch_keycenter=60 lokey=0 hikey=61\n<region> sample=jingle.wav pitch_keycenter=62 lokey=62 hikey=63\n"
                                          "<region> sample=paper.wav pitch_keycenter=64 lokey=64 hikey=127\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", f"{work}/{name}.sfz", name, "--program", "338", "--seconds", "1.1", "--rr", "1", "--q", "5",
                        "--release", "0.2", "--fade", "0.03", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)
