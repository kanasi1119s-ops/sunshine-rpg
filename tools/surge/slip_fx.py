#!/usr/bin/env python3
# この曲だけの効果音を一から作る（2026-12-18・ゆにさんの曲「へなちょこヒロイン」）。numpy で作った音（録音や既存の素材は使っていない）。
#   340 kfbSlipFx:
#     C4＝「つるっ」とすべる音（くつ底がこすれる短いきゅっ＋空気を切る音が下がる・0.5秒）
#     D4＝「ぽすっ」とクッションに落ちる音（やわらかい低い当たり＋布のふくらみ・0.5秒）
#     E4＝「きらん」と星が出る音（上へすべるやわらかいベル＋小さなきらめき・1.2秒）
# 使い方: python3 tools/surge/slip_fx.py
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parfait_teacher_fx import SR, bp, hp, lp, fade, norm
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def slip(seed, sec=0.5):
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    f = 2300 * np.exp(-t / 0.05) + 1300; ph = 2 * np.pi * np.cumsum(f) / SR
    squeak = np.sin(ph) * np.exp(-t / 0.06) * 0.35
    w = t / t[-1]; air = bp(rng.normal(0, 1, n), 500, 4000) * np.sin(np.pi * np.minimum(1, w * 1.3)) ** 2
    air = lp(air * (1 - w), 6000)
    m = squeak + 0.6 * air / (np.abs(air).max() + 1e-9)
    y = np.stack([m * (0.7 + 0.3 * w), m * (1 - 0.3 * w)], 1)
    return norm(fade(y, 0.002, 0.08), 0.6)

def thud(seed, sec=0.5):
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (95 + 40 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.07)
    puff = lp(rng.normal(0, 1, n), 1200) * np.exp(-t / 0.05); puff /= np.abs(puff).max() + 1e-9
    m = body + 0.45 * puff
    return norm(fade(np.stack([m, m * 0.96], 1), 0.001, 0.1), 0.75)

def star(seed, sec=1.2):
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; y = np.zeros((n, 2))
    f = 1760 * 2 ** (np.minimum(t, 0.12) / 0.12 * 7 / 12); ph = 2 * np.pi * np.cumsum(f) / SR
    bell = (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3.01 * ph)) * np.minimum(1, t / 0.004) * np.exp(-t / 0.35) * 0.5
    y[:, 0] += bell; y[:, 1] += bell
    for k in range(7):
        t0 = 0.08 + k * 0.07 + rng.random() * 0.03; s = int(t0 * SR); L = n - s; tt = np.arange(L) / SR
        fk = 2637 * 2 ** (rng.integers(0, 12) / 12); g = np.sin(2 * np.pi * fk * tt) * np.exp(-tt / 0.12) * 0.16 * (1 - k / 9); p = rng.random()
        y[s:, 0] += g * (1 - p); y[s:, 1] += g * p
    return norm(fade(y, 0.001, 0.3), 0.6)

if __name__ == "__main__":
    name = "kfb-slip-fx"; work = f"/tmp/kfbm/{name}"; os.makedirs(work, exist_ok=True)
    for nm, y in (("slip", slip(81)), ("thud", thud(82)), ("star", star(83))): sf.write(f"{work}/{nm}.wav", y.astype(np.float32), SR, subtype="FLOAT")
    open(f"{work}/{name}.sfz", "w").write("<region> sample=slip.wav pitch_keycenter=60 lokey=0 hikey=61\n<region> sample=thud.wav pitch_keycenter=62 lokey=62 hikey=63\n"
                                          "<region> sample=star.wav pitch_keycenter=64 lokey=64 hikey=127\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", f"{work}/{name}.sfz", name, "--program", "340", "--seconds", "1.3", "--rr", "1", "--q", "5",
                        "--release", "0.2", "--fade", "0.03", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)
