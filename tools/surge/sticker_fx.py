#!/usr/bin/env python3
# 効果音「シールをはがす音（ぺり）」「貼る音（ぺた）」を一から作る（2026-12-16・ナガの曲「はなまる係」のための、この曲だけの音）。番号 331 kfbStickerFx
#   鍵: C4＝はがす（ぺり・約0.4秒）／ D4＝貼る（ぺた・指で2回おさえる）／ E4＝貼る（小さく1回）。音の高さは変わらない（鍵ごとに別の音）。
#   どれも numpy で作った音（録音や既存の素材は使っていない）。
# 使い方: python3 tools/surge/sticker_fx.py   → assets-src/soundfont/extra/kfb-sticker-fx.sf3
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 44100; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bp = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x, axis=0)
lp = lambda x, f: sosfilt(butter(2, f, "lowpass", fs=SR, output="sos"), x, axis=0)

def peel(seed):
    """はがす: 台紙からはがれる、細かい「ぱりぱり」が速くなりながら高くなる。最後に小さく「ぷつ」"""
    rng = np.random.default_rng(seed); n = int(0.42 * SR); t = np.arange(n) / SR; y = np.zeros((n, 2))
    dens = 400 + 2600 * (t / t[-1]) ** 1.5                                         # 1秒あたりの粒の数（だんだん細かく）
    hits = rng.random(n) < dens / SR; amp = rng.uniform(0.3, 1.0, n) * hits
    for ch in (0, 1):
        g = np.convolve(amp * rng.choice([-1, 1], n) * (rng.random(n) < 0.8), np.exp(-np.arange(90) / 14.0), "same")
        lo = bp(g[:, None], 1200, 3000)[:, 0]; hi = bp(g[:, None], 3000, 7500)[:, 0]; w = (t / t[-1]) ** 1.2
        y[:, ch] = lo * (1 - w) + hi * w
    y += 0.25 * bp(rng.normal(0, 1, (n, 2)), 1500, 6000) * ((t / t[-1]) ** 2)[:, None]   # 紙のこすれる音（後ろへ行くほど）
    y *= (np.minimum(1, t / 0.01) * np.minimum(1, (t[-1] - t) / 0.03))[:, None]
    k = int(0.385 * SR); m = int(0.03 * SR); tt = np.arange(m) / SR                 # 最後の「ぷつ」
    y[k:k + m] += (0.9 * np.sin(2 * np.pi * (900 - 9000 * tt) * tt) * np.exp(-tt / 0.006))[:, None][:n - k]
    return y / np.abs(y).max() * 0.8

def press(seed, taps=((0.0, 1.0), (0.085, 0.7))):
    """貼る: 指の腹でおさえる、やわらかい「ぺ」「た」。低いふくらみ＋短い高い音"""
    rng = np.random.default_rng(seed); n = int(0.32 * SR); y = np.zeros((n, 2))
    for at, a in taps:
        k = int(at * SR); m = n - k; tt = np.arange(m) / SR
        body = np.sin(2 * np.pi * (115 * tt + 70 * 0.02 * (1 - np.exp(-tt / 0.02)))) * np.exp(-tt / 0.045)         # 185Hz から 115Hz へ落ちるふくらみ
        tick = bp(rng.normal(0, 1, (m, 2)), 1800, 5200) * np.exp(-tt / 0.007)[:, None]
        y[k:] += a * (0.9 * body[:, None] + 0.5 * tick / (np.abs(tick).max() + 1e-9))
    y = lp(y, 9000); y[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
    return y / np.abs(y).max() * 0.8

if __name__ == "__main__":
    work = "/tmp/kfbm/sticker"; os.makedirs(work, exist_ok=True); lines = []
    for key, name, x in ((60, "peel", peel(1)), (62, "press2", press(2)), (64, "press1", press(3, ((0.0, 0.8),)))):
        f = f"{name}.wav"; sf.write(os.path.join(work, f), x.astype(np.float32), SR, subtype="FLOAT")
        lines.append(f"<region> sample={f} pitch_keycenter={key} lokey={key - 1 if key > 60 else 0} hikey={key if key < 64 else 127}")
    open(os.path.join(work, "sticker.sfz"), "w").write("\n".join(lines) + "\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", os.path.join(work, "sticker.sfz"), "kfb-sticker-fx", "--program", "331", "--seconds", "0.6", "--rr", "1", "--q", "6",
                        "--release", "0.3", "--fade", "0.02", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)
