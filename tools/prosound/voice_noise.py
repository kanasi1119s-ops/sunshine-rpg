#!/usr/bin/env python3
"""歌だけの音（ステム）から、のばす声の中のチリチリの数を数える（2027-01-01 人間「satellite歌にノイズない？」で作った）
使い方: python3 tools/prosound/voice_noise.py 歌.flac …   目安: 1秒に2回まで（低い音の歌では、声の振動そのものを少し数えてしまう）。混ぜる前に、必ず見る"""
import sys, numpy as np, soundfile as sf; from scipy import signal
def crack(x, sr, show=False):
    x = x.mean(1) if x.ndim > 1 else x; bp = lambda a, b: signal.sosfiltfilt(signal.butter(4, [a, b], "band", fs=sr, output="sos"), x)
    h = int(.001 * sr); n = len(x) // h; E = lambda y: 10 * np.log10((y[:n * h].reshape(n, h) ** 2).mean(1) + 1e-13); lo, hi = bp(150, 3500), bp(6000, 15000); k = np.ones(20) / 20; L = 10 * np.log10(np.convolve(10 ** (E(lo) / 10), k, "same") + 1e-13); H1 = E(hi); H = 10 * np.log10(np.convolve(10 ** (H1 / 10), k, "same") + 1e-13)
    top = np.percentile(L[L > L.max() - 40], 75); v = (L > top - 12) & (L > H + 14)      # のばす声
    med = signal.medfilt(H1, 41); d = H1 - med; c = v & (d > 9); I = np.nonzero(c)[0]; I = I[np.insert(np.diff(I) > 5, 0, True)] if len(I) else I
    return v.sum() / 1000, len(I), np.median((H - L)[v]), float(np.std(d[v])), I / 1000
if __name__ == "__main__":
    for f in sys.argv[1:]: x, sr = sf.read(f, dtype="float32", always_2d=True); a, c, m, sd, _ = crack(x, sr); print(f"{f[-34:]:<36} のばす声 {a:5.1f}秒・山 {c:4d}（1秒に {c / a:.1f}）・高い音 {m:.1f}dB・ばらつき {sd:.2f}")
