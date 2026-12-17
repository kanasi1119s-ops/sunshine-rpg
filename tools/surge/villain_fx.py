#!/usr/bin/env python3
# この曲だけの効果音を一から作る（2026-12-17・NIKKE のドレイクの曲「わるものの言いわけ」）。numpy で作った音（録音や既存の素材は使っていない）。
#   336 kfbVillainFx: C4＝マントがひるがえる「ばさっ」（布が空気をたたく低い当たり＋布のこすれが左から右へ・0.7秒）／D4＝指を鳴らす「ぱちん」（はじける当たり＋皮ふの短い響き）
# 使い方: python3 tools/surge/villain_fx.py
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parfait_teacher_fx import SR, bp, hp, lp, fade, norm
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def cape(seed, sec=0.7):
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; w = t / t[-1]
    whoosh = bp(rng.normal(0, 1, n), 300, 5000) * (np.sin(np.pi * np.minimum(1, w * 1.4)) ** 1.5)
    flap = lp(rng.normal(0, 1, n), 220) * np.exp(-np.maximum(0, t - 0.12) / 0.05) * (t > 0.1)      # 布が空気をたたく
    m = 0.6 * whoosh / np.abs(whoosh).max() + 0.9 * flap / (np.abs(flap).max() + 1e-9)
    y = np.stack([m * (1 - 0.6 * w), m * (0.4 + 0.6 * w)], 1)
    return norm(fade(y, 0.005, 0.12), 0.8)

def snap(seed):
    rng = np.random.default_rng(seed); n = int(0.35 * SR); t = np.arange(n) / SR
    click = bp(rng.normal(0, 1, n), 1500, 9000) * np.exp(-t / 0.004)
    body = (np.sin(2 * np.pi * 1850 * t) * 0.5 + np.sin(2 * np.pi * 2900 * t) * 0.3) * np.exp(-t / 0.018)
    room = bp(rng.normal(0, 1, n), 800, 6000) * np.exp(-t / 0.06) * 0.15
    m = click / np.abs(click).max() + body + room
    return norm(fade(np.stack([m, m * 0.95], 1), 0.0003, 0.08), 0.85)

if __name__ == "__main__":
    name = "kfb-villain-fx"; work = f"/tmp/kfbm/{name}"; os.makedirs(work, exist_ok=True)
    sf.write(f"{work}/cape.wav", cape(41).astype(np.float32), SR, subtype="FLOAT"); sf.write(f"{work}/snap.wav", snap(42).astype(np.float32), SR, subtype="FLOAT")
    open(f"{work}/{name}.sfz", "w").write("<region> sample=cape.wav pitch_keycenter=60 lokey=0 hikey=61\n<region> sample=snap.wav pitch_keycenter=62 lokey=62 hikey=127\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", f"{work}/{name}.sfz", name, "--program", "336", "--seconds", "1", "--rr", "1", "--q", "5",
                        "--release", "0.2", "--fade", "0.03", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)
