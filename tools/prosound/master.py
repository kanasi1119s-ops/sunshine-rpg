"""1つの音を聞いてもらうときの仕上げ（曲の中で足される明るさを足し、大きさをそろえ、山をおさえて、mp3 にする）"""
import os, sys, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsp import *
def lufs(x):
    """聞こえる大きさ（LUFS）。BS.1770 と同じ考え方（400ms ずつ、静かな所をのぞく）"""
    y = eq(np.asarray(x, np.float32), hs(1500, 4), hpf(38, .5)); y = y if y.ndim > 1 else np.stack([y, y], 1); n = int(.4 * SR); h = n // 4; c = np.cumsum(np.vstack([np.zeros((1, 2)), y.astype(np.float64) ** 2]), 0); k = np.arange(0, max(1, len(y) - n), h); p = ((c[np.minimum(k + n, len(y))] - c[k]) / n).sum(1); L = -.691 + 10 * np.log10(p + 1e-12); a = p[L > -70]
    if not len(a): return -70.0
    g = -.691 + 10 * np.log10(a.mean()) - 10; b = p[(L > -70) & (L > g)]; return float(-.691 + 10 * np.log10(b.mean()))
def finish(x, target=-16.0, tilt=True, fade=.6, ceil=-1.0):
    x = np.asarray(x, np.float32); x = x if x.ndim > 1 else np.stack([x, x], 1)
    if tilt: x = eq(x, hs(1100, 1.8, .5), hs(5000, .8, .7))
    for _ in range(3): x = x * 10 ** ((target - lufs(x)) / 20); x, m = limit(x, ceil)
    f = min(len(x), int(fade * SR)); x = x.copy(); x[-f:] *= (np.cos(np.linspace(0, np.pi / 2, f)) ** 2)[:, None]; return x
def mp3(x, path, title="", kbps=192):
    m = ["-metadata", f"title={title}", "-metadata", "artist=サンシャインソフトウェア"] if title else []; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", *m, "-c:a", "libmp3lame", "-b:a", f"{kbps}k", path], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)
