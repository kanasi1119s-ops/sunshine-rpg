#!/usr/bin/env python3
# この曲だけの効果音を一から作る（2026-12-18・NIKKE のハランの曲「種火のゆくえ」）。numpy で作った音（録音や既存の素材は使っていない）。
#   337 kfbRavenFx:
#     C4＝黒い鳥が飛び立つ羽音（羽ばたき4回。1回ごとに空気をたたく低い当たり＋羽根のこすれ。だんだん速く・右へ動く・1.3秒）
#     D4＝鎌をふる「ひゅっ」（空気を切る音が高くなりながら左から右へ＋最後に刃がかすかに鳴る・0.9秒）
#     E4＝遠ざかる羽音（小さな羽ばたきが6回、だんだん小さく遠く・2.4秒。終わりに使う）
# 使い方: python3 tools/surge/raven_fx.py
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parfait_teacher_fx import SR, bp, hp, lp, fade, norm
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def flap1(rng, n_, amp=1.0, bright=1.0):
    t = np.arange(n_) / SR
    thump = lp(rng.normal(0, 1, n_), 260) * np.exp(-t / 0.035)                        # 羽が空気をたたく
    rustle = bp(rng.normal(0, 1, n_), 900, 5500 * bright) * np.sin(np.pi * np.minimum(1, t / (n_ / SR))) ** 2 * np.exp(-t / 0.09)   # 羽根のこすれ
    m = 0.9 * thump / (np.abs(thump).max() + 1e-9) + 0.55 * rustle / (np.abs(rustle).max() + 1e-9)
    return m * amp

def wings(seed, times, amps, sec, pan0, pan1, bright=1.0):
    rng = np.random.default_rng(seed); n = int(sec * SR); y = np.zeros((n, 2))
    for k, (t0, a) in enumerate(zip(times, amps)):
        s = int(t0 * SR); L = min(int(0.22 * SR), n - s)
        if L <= 0: continue
        m = flap1(rng, L, a, bright); p = pan0 + (pan1 - pan0) * t0 / sec
        y[s:s + L, 0] += m * (1 - p); y[s:s + L, 1] += m * p
    return norm(fade(y, 0.003, 0.15), 0.8)

def scythe(seed, sec=0.9):
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; w = t / t[-1]
    env = np.sin(np.pi * np.minimum(1, w * 1.25)) ** 2.2
    lo = bp(rng.normal(0, 1, n), 400, 2200); hi = bp(rng.normal(0, 1, n), 2500, 9000)
    cut = (lo * (1 - w) + hi * w * 0.8) * env                                          # 空気を切る音が高くなっていく
    ring = (np.sin(2 * np.pi * 2637 * t) + 0.5 * np.sin(2 * np.pi * 3951 * t)) * np.exp(-np.maximum(0, t - 0.55) / 0.12) * (t > 0.55) * 0.12   # 刃がかすかに鳴る
    m = cut / (np.abs(cut).max() + 1e-9) + ring
    y = np.stack([m * (1 - 0.7 * w), m * (0.3 + 0.7 * w)], 1)
    return norm(fade(y, 0.01, 0.12), 0.75)

if __name__ == "__main__":
    name = "kfb-raven-fx"; work = f"/tmp/kfbm/{name}"; os.makedirs(work, exist_ok=True)
    take = wings(51, [0.0, 0.34, 0.62, 0.86], [1.0, 0.9, 0.8, 0.65], 1.3, 0.35, 0.8)
    away = wings(52, [0.0, 0.32, 0.62, 0.9, 1.16, 1.4], [0.8, 0.62, 0.46, 0.33, 0.22, 0.14], 2.4, 0.5, 0.75, 0.7)
    sf.write(f"{work}/take.wav", take.astype(np.float32), SR, subtype="FLOAT")
    sf.write(f"{work}/scythe.wav", scythe(53).astype(np.float32), SR, subtype="FLOAT")
    sf.write(f"{work}/away.wav", away.astype(np.float32), SR, subtype="FLOAT")
    open(f"{work}/{name}.sfz", "w").write("<region> sample=take.wav pitch_keycenter=60 lokey=0 hikey=61\n<region> sample=scythe.wav pitch_keycenter=62 lokey=62 hikey=63\n"
                                          "<region> sample=away.wav pitch_keycenter=64 lokey=64 hikey=127\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", f"{work}/{name}.sfz", name, "--program", "337", "--seconds", "2.5", "--rr", "1", "--q", "5",
                        "--release", "0.2", "--fade", "0.03", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)
