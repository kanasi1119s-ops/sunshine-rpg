#!/usr/bin/env python3
"""歌だけの音（ステム）から、のばす声の中のチリチリの数を数える（2027-01-01 人間「satellite歌にノイズない？」で作った）
使い方: python3 tools/prosound/voice_noise.py 歌.flac …   目安: 1秒に1回まで（ノイズがあると言われた版は 2.4、直した版は 0.4）。混ぜる前に、必ず見る
低い声では、声の振動そのもの（1周期ごとの山）が目立つので、となりの山どうしをくらべて、飛びぬけた山だけを数える"""
import sys, numpy as np, soundfile as sf; from scipy import signal, ndimage
def crack(x, sr, th=6.0):
    x = x.mean(1) if x.ndim > 1 else x; x = x + np.random.default_rng(1).normal(0, 1e-7, len(x)); bp = lambda a, b: signal.sosfiltfilt(signal.butter(4, [a, b], "band", fs=sr, output="sos"), x)      # ごく小さい雑音を足すのは、無音のところの計算が、とてもおそくなるのを防ぐため
    h = int(.001 * sr); n = len(x) // h; E = lambda y: 10 * np.log10((y[:n * h].reshape(n, h) ** 2).mean(1) + 1e-13); k = np.ones(20) / 20; sm = lambda e: 10 * np.log10(np.convolve(10 ** (e / 10), k, "same") + 1e-13); H1 = E(bp(6000, 15000)); L, H = sm(E(bp(150, 3500))), sm(H1)
    top = np.percentile(L[L > L.max() - 40], 75); v = (L > top - 12) & (L > H + 14)      # のばす声
    M = ndimage.maximum_filter1d(H1, 8); d = H1 - signal.medfilt(M, 81); I = np.nonzero(v & (d > th))[0]; I = I[np.insert(np.diff(I) > 5, 0, True)] if len(I) else I
    return v.sum() / 1000, len(I), float(np.median((H - L)[v])), I / 1000
if __name__ == "__main__":
    for f in sys.argv[1:]: x, sr = sf.read(f, dtype="float32", always_2d=True); a, c, m, _ = crack(x, sr); print(f"{f[-34:]:<36} のばす声 {a:5.1f}秒・飛びぬけた山 {c:4d}（1秒に {c / a:.2f}）・高い音 {m:.1f}dB")
