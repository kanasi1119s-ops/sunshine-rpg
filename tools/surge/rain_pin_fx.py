#!/usr/bin/env python3
# 効果音「雨」「ピンを抜く音（かちっ）」「火花の走る音（しゅー）」を一から作る（2026-12-17・「ぬれた導火線」のための、この曲だけの音）。番号 332 kfbRainPinFx
#   鍵: C4＝雨（20秒。細かい粒＋遠くのざー。弾きなおせば続く）／ D4＝ピンを抜く（金属の輪が外れる「ち・かちっ」）／ E4＝火花が走る（だんだん大きくなる「しゅー」1.6秒）
#   どれも numpy で作った音（録音や既存の素材は使っていない）。
# 使い方: python3 tools/surge/rain_pin_fx.py   → assets-src/soundfont/extra/kfb-rain-pin-fx.sf3
import os, subprocess, shutil
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 44100; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bp = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x, axis=0)
lp = lambda x, f: sosfilt(butter(2, f, "lowpass", fs=SR, output="sos"), x, axis=0)
hp = lambda x, f: sosfilt(butter(2, f, "highpass", fs=SR, output="sos"), x, axis=0)

def rain(seed, sec=20.0):
    """雨: 遠くの「ざー」（やわらかい帯の雑音がゆっくりゆれる）＋ 近くの粒（屋根や地面に当たる、短い粒。左右ばらばら）"""
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    bed = bp(rng.normal(0, 1, (n, 2)), 700, 5200); sway = 1 + 0.18 * np.sin(2 * np.pi * 0.11 * t + 1.0) + 0.1 * np.sin(2 * np.pi * 0.37 * t)
    y = 0.5 * bed / np.abs(bed).max() * sway[:, None]
    drops = np.zeros((n, 2)); k = np.exp(-np.arange(260) / 30.0)
    for ch in (0, 1):
        hit = (rng.random(n) < 70 / SR) * rng.uniform(0.2, 1.0, n) * rng.choice([-1, 1], n)
        drops[:, ch] = np.convolve(hit, k, "same")
    y += 0.55 * bp(drops, 1800, 7500) / (np.abs(drops).max() + 1e-9) * 3.0
    y = hp(lp(y, 9000), 250); f = int(1.2 * SR); y[:f] *= np.linspace(0, 1, f)[:, None] ** 2; y[-f:] *= np.linspace(1, 0, f)[:, None] ** 2
    return y / np.abs(y).max() * 0.5

def pin(seed):
    """ピンを抜く: 小さく金属がこすれる「ち」→ 輪が外れて当たる「かちっ」（高い金属の響きが2つ、すぐ消える）"""
    rng = np.random.default_rng(seed); n = int(0.5 * SR); t = np.arange(n) / SR; y = np.zeros((n, 2))
    m = int(0.05 * SR); y[:m] += 0.25 * bp(rng.normal(0, 1, (m, 2)), 4000, 9000) * np.linspace(0.2, 1, m)[:, None]          # こすれる
    k = int(0.06 * SR); tt = t[: n - k]
    ring = sum(a * np.sin(2 * np.pi * f * tt + p) * np.exp(-tt / d) for f, a, d, p in ((3150, 1.0, 0.05, 0.3), (5230, 0.7, 0.035, 1.1), (7810, 0.4, 0.02, 2.0), (1480, 0.5, 0.03, 0.0)))
    click = bp(rng.normal(0, 1, (n - k, 2)), 1500, 8000) * np.exp(-tt / 0.004)[:, None]
    y[k:] += 0.9 * ring[:, None] * np.array([1.0, 0.85]) + 0.8 * click / (np.abs(click).max() + 1e-9)
    k2 = int(0.11 * SR); t2 = t[: n - k2]; y[k2:] += (0.35 * np.sin(2 * np.pi * 4200 * t2) * np.exp(-t2 / 0.015))[:, None] * np.array([0.8, 1.0])   # はね返り
    y[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
    return y / np.abs(y).max() * 0.8

def fuse(seed, sec=1.6):
    """火花が走る: 高い帯の雑音に細かいぱちぱち。だんだん大きく・明るくなる"""
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; w = (t / t[-1])
    a = bp(rng.normal(0, 1, (n, 2)), 2500, 6000); b = bp(rng.normal(0, 1, (n, 2)), 5000, 11000); y = a * (1 - w)[:, None] + b * w[:, None]
    cr = np.zeros((n, 2)); k = np.exp(-np.arange(60) / 8.0)
    for ch in (0, 1): cr[:, ch] = np.convolve((rng.random(n) < (200 + 900 * w) / SR) * rng.uniform(0.3, 1, n) * rng.choice([-1, 1], n), k, "same")
    y = y / np.abs(y).max() * 0.6 + 0.6 * hp(cr, 3000) / (np.abs(cr).max() + 1e-9) * 2.5
    y *= ((0.08 + 0.92 * w ** 2.2) * np.minimum(1, (t[-1] - t) / 0.02))[:, None]
    return y / np.abs(y).max() * 0.8

if __name__ == "__main__":
    work = "/tmp/kfbm/rainpin"; os.makedirs(work, exist_ok=True); lines = []
    for key, name, x in ((60, "rain", rain(1)), (62, "pin", pin(2)), (64, "fuse", fuse(3))):
        f = f"{name}.wav"; sf.write(os.path.join(work, f), x.astype(np.float32), SR, subtype="FLOAT")
        lines.append(f"<region> sample={f} pitch_keycenter={key} lokey={key - 1 if key > 60 else 0} hikey={key if key < 64 else 127}")
    open(os.path.join(work, "rainpin.sfz"), "w").write("\n".join(lines) + "\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", os.path.join(work, "rainpin.sfz"), "kfb-rain-pin-fx", "--program", "332", "--seconds", "20", "--rr", "1", "--q", "5",
                        "--release", "0.4", "--fade", "0.05", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)
