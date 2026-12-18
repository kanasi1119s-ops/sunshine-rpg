#!/usr/bin/env python3
# この曲だけの効果音を一から作る（2026-12-18・NIKKE のノアの曲「強がりバリア」）。numpy で作った音（録音や既存の素材は使っていない）。
#   339 kfbShieldFx:
#     C4＝盾に当たる「ガンッ」（低い当たり＋厚い金属板の鳴り・0.9秒）
#     D4＝盾にひびが入る音（細かい割れが走って、最後に小さくはじける・0.8秒）
#     E4＝モニターの小さな「ピッ」（やわらかいサイン波の短い音・0.25秒）
# 使い方: python3 tools/surge/shield_fx.py
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parfait_teacher_fx import SR, bp, hp, lp, fade, norm
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def clang(seed, sec=0.9):
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    thump = lp(rng.normal(0, 1, n), 180) * np.exp(-t / 0.05); thump /= np.abs(thump).max() + 1e-9
    plate = sum(np.sin(2 * np.pi * f * t + rng.random() * 6) * a * np.exp(-t / d) for f, a, d in ((311, 0.5, 0.35), (523, 0.4, 0.28), (887, 0.3, 0.2), (1460, 0.22, 0.14), (2210, 0.14, 0.09)))
    hit = bp(rng.normal(0, 1, n), 1500, 8000) * np.exp(-t / 0.006); hit /= np.abs(hit).max() + 1e-9
    m = 0.9 * thump + plate + 0.5 * hit
    return norm(fade(np.stack([m, m * 0.97], 1), 0.0003, 0.2), 0.85)

def crack(seed, sec=0.8):
    rng = np.random.default_rng(seed); n = int(sec * SR); y = np.zeros((n, 2)); t = np.arange(n) / SR
    times = np.sort(rng.random(26) ** 1.6 * 0.55)
    for k, t0 in enumerate(times):
        s = int(t0 * SR); L = min(int(0.02 * SR), n - s); tt = np.arange(L) / SR
        c = bp(rng.normal(0, 1, L), 2500, 11000) * np.exp(-tt / 0.003) * (0.35 + 0.65 * k / len(times)); p = rng.random()
        y[s:s + L, 0] += c * (1 - p); y[s:s + L, 1] += c * p
    s = int(0.6 * SR); L = n - s; tt = np.arange(L) / SR
    pop = bp(rng.normal(0, 1, L), 900, 6000) * np.exp(-tt / 0.02) * 1.4; y[s:, 0] += pop; y[s:, 1] += pop
    return norm(fade(y, 0.001, 0.1), 0.7)

def ping(sec=0.25):
    n = int(sec * SR); t = np.arange(n) / SR
    m = (np.sin(2 * np.pi * 1760 * t) + 0.12 * np.sin(2 * np.pi * 3520 * t)) * np.minimum(1, t / 0.004) * np.exp(-t / 0.07)
    return norm(fade(np.stack([m, m], 1), 0.002, 0.05), 0.5)

if __name__ == "__main__":
    name = "kfb-shield-fx"; work = f"/tmp/kfbm/{name}"; os.makedirs(work, exist_ok=True)
    for nm, y in (("clang", clang(71)), ("crack", crack(72)), ("ping", ping())): sf.write(f"{work}/{nm}.wav", y.astype(np.float32), SR, subtype="FLOAT")
    open(f"{work}/{name}.sfz", "w").write("<region> sample=clang.wav pitch_keycenter=60 lokey=0 hikey=61\n<region> sample=crack.wav pitch_keycenter=62 lokey=62 hikey=63\n"
                                          "<region> sample=ping.wav pitch_keycenter=64 lokey=64 hikey=127\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", f"{work}/{name}.sfz", name, "--program", "339", "--seconds", "1.0", "--rr", "1", "--q", "5",
                        "--release", "0.2", "--fade", "0.03", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)
