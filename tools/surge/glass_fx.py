#!/usr/bin/env python3
# この曲だけの効果音を一から作る（2026-12-17・NIKKE のラプラスの曲「窓から来た朝」）。numpy で作った音（録音や既存の素材は使っていない）。
#   335 kfbGlassFx: C4（〜60）＝窓ガラスが割れる「ガシャン」（当たり＋割れる高い音のかたまり＋かけらが散る・2.4秒）
#                   C#4 から上＝ガラスのかけら1つが落ちて鳴る「チリン」。弾いた音の高さで鳴る（D5 が元の高さ）。サビのきらめきを、和音の音でかけらに鳴らす
# 使い方: python3 tools/surge/glass_fx.py
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parfait_teacher_fx import SR, bp, hp, lp, fade, norm
import subprocess, shutil, soundfile as sf
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def ping(rng, f0, dur, n_total, at, g):
    """ガラスのかけら1つ: 整数でない倍音が速く消える"""
    t = np.arange(int(dur * SR)) / SR; out = np.zeros(n_total)
    s = sum(a * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / d) for r, a, d in ((1.0, 1.0, dur * 0.35), (2.41, 0.5, dur * 0.18), (4.6, 0.25, dur * 0.08), (7.3, 0.1, dur * 0.04)))
    e = min(n_total, at + len(s)); out[at:e] += g * s[: e - at]; return out

def smash(seed, sec=2.4):
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; y = np.zeros((n, 2))
    hit = lp(rng.normal(0, 1, n), 900) * np.exp(-t / 0.05) * 1.3                       # 当たりのにぶい音
    crack = hp(rng.normal(0, 1, n), 2500) * np.exp(-t / 0.18)                           # 割れる高いノイズ
    for ch in range(2):
        m = hit + 0.8 * crack
        for _ in range(70):                                                              # 散るかけら（だんだんまばらに）
            at = int(min(n - 1, rng.exponential(0.35) * SR)); m += ping(rng, rng.uniform(1800, 6500), rng.uniform(0.08, 0.35), n, at, rng.uniform(0.15, 0.6) * np.exp(-at / SR / 0.9))
        y[:, ch] = m
    return norm(fade(y, 0.0005, 0.3), 0.85)

def shard(seed):
    rng = np.random.default_rng(seed); n = int(1.2 * SR); y = np.zeros((n, 2))
    for ch, det in ((0, 1.0), (1, 1.002)):
        y[:, ch] = ping(rng, 587.33 * det, 1.1, n, 0, 1.0) + 0.3 * ping(rng, 587.33 * 2 * det, 0.4, n, int(0.018 * SR), 1.0)
    k = int(0.003 * SR); y[:k] += hp(rng.normal(0, 1, (k, 2)), 4000) * 0.4
    return norm(fade(y, 0.0004, 0.15), 0.75)

if __name__ == "__main__":
    name = "kfb-glass-fx"; work = f"/tmp/kfbm/{name}"; os.makedirs(work, exist_ok=True)
    sf.write(f"{work}/smash.wav", smash(31).astype(np.float32), SR, subtype="FLOAT"); sf.write(f"{work}/shard.wav", shard(32).astype(np.float32), SR, subtype="FLOAT")
    open(f"{work}/{name}.sfz", "w").write("<region> sample=smash.wav pitch_keycenter=60 lokey=0 hikey=60\n<region> sample=shard.wav pitch_keycenter=74 lokey=61 hikey=127\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", f"{work}/{name}.sfz", name, "--program", "335", "--seconds", "3", "--rr", "1", "--q", "5",
                        "--release", "0.3", "--fade", "0.05", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)
