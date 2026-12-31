"""時間が止まる音（2026-12-31、「忘れられない瞬間(とき)を今ここに」クール版のために作った。録音は使っていない。計算だけ）
  frozen(x, i, n, 大きさdB（(はじめ, あと, 何秒で) とも書ける）, 出来事, 前から何秒)  … 直前に鳴っていた響き（部屋の余韻もふくむ）の中から、強い高さだけを取り出して、そのまま鳴らしつづける
  snap  … 指をパチンと鳴らす音   heart … 心臓の「ドクン」（スマホの小さいスピーカーでも聞こえるように、低い音の上の倍音も入れる）
曲の台本からは、songrun の EDIT に (拍, 長さ, "frz", 大きさdB, [(はじまりからの秒, "snap" か "heart", dB, 左右 −1〜1, 高さの倍率) …], 前から何秒, 消えていくか) と書く"""
import numpy as np
from dsp import *
def _pan(m, p): return m[:, None] * (np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)], np.float32) * 1.4142)
def partials(z, top=48, lo=60, hi=7000):
    """響きの中の、強い高さ [(Hz, 左の大きさ, 右の大きさ)]"""
    w = np.hanning(len(z)); NF = 1 << 17; F = np.abs(np.fft.rfft(z * w[:, None], NF, axis=0)) * 2 / w.sum(); m = F.sum(1); f = np.arange(len(m)) * SR / NF; k = np.flatnonzero((m[1:-1] > m[:-2]) & (m[1:-1] >= m[2:]) & (f[1:-1] > lo) & (f[1:-1] < hi)) + 1; o = []
    fl = np.convolve(m, np.ones(801) / 801, "same")      # まわりの平均。これより、ずっと高い山だけが「音」
    for i in k[np.argsort(-m[k])]:
        if m[i] < 2.6 * fl[i]: continue
        if m[i] < m.max() * 10 ** (-52 / 20) or len(o) >= top: break
        if all(abs(f[i] - q[0]) > 5 + .012 * f[i] for q in o): o.append((float(f[i]), float(F[i, 0]), float(F[i, 1])))
    return o
def frozen(x, i, n, gain=-3.0, ev=(), back=.22, fade=False, seed=7):
    z = x[max(0, i - int(back * SR)):i]; R = np.random.default_rng(seed); t = np.arange(n) / SR; y = np.zeros((n, 2), np.float64)
    for f, a, b in partials(z):
        r, q = R.uniform(.12, .5), R.uniform(0, 6.28); e = 1 + .13 * np.sin(2 * np.pi * r * t + q); d = R.uniform(-.25, .25); c = R.uniform(0, 6.28); tilt = 10 ** (-(max(0, np.log2(f / 1600)) * 4.0) / 20)
        y[:, 0] += a * tilt * e * np.cos(2 * np.pi * (f + d) * t + c); y[:, 1] += b * tilt * e * np.cos(2 * np.pi * (f - d) * t + c + .5)
    y *= (np.sqrt((z ** 2).mean()) + 1e-9) / (np.sqrt((y ** 2).mean()) + 1e-9) * (10 ** (np.interp(t, (0, gain[2]), (gain[0], gain[1])) / 20)[:, None] if isinstance(gain, (tuple, list)) else 10 ** (gain / 20))
    w = plate(y.astype(np.float32), 3.2, 20, 260, 6500, 77)[:n]; y = y * .86 + w * .5 * (np.sqrt((y ** 2).mean()) + 1e-9) / (np.sqrt((w ** 2).mean()) + 1e-9)      # 広い部屋で、ひびきつづける
    if fade: y *= (np.cos(np.linspace(0, np.pi / 2, n)) ** 1.6)[:, None]
    y = y.astype(np.float32); ref = np.sqrt((z ** 2).mean()) + 1e-9
    for j, (sec, kind, db_, pan, pitch) in enumerate(ev):
        s = (snap if kind == "snap" else heart)(pitch, seed + j); a = int(sec * SR); m = min(len(s), n - a)
        if m > 0: y[a:a + m] += _pan(s[:m], pan) * ref * 10 ** (db_ / 20)
    return y
def snap(pitch=1.0, seed=1):
    """指パッチン: こする音（ごく小さく）→ 指が手のひらを打つ「パチン」（広い山を3つ重ねた、短い雑音）→ 部屋の返りと、短い響き"""
    R = np.random.default_rng(900 + seed); n = int(1.1 * SR); t = np.arange(n) / SR; w = R.standard_normal(n + 2000).astype(np.float32); f = 1750 * pitch; t0 = .010; u = np.maximum(t - t0, 0); on = t >= t0
    lay = lambda f0, g, q, d: g * eq(w, pk(f0, 18, q), hpf(f0 * .5), hpf(f0 * .5), lpf(min(12000, f0 * 2.2)))[2000:] * np.where(on, np.minimum(1, u / .0004) * np.exp(-u / d), 0)
    nz = lambda x: x / (np.abs(x).max() + 1e-9); b = nz(lay(f, 1, 1.5, .012)) + .55 * nz(lay(f * 1.9, 1, 1.3, .007)) + .32 * nz(lay(f * .52, 1, 1.6, .016)); c = eq(w, hpf(4200), lpf(9500))[2000:]; b = b + .05 * nz(c) * np.where(t < t0, t / t0, 0) ** 2; r = np.zeros(n)
    for d, g in ((.011, .20), (.019, .15), (.031, .11), (.047, .08), (.068, .05)): k = int(d * SR); r[k:] += g * b[:n - k]
    y = (b + eq(r.astype(np.float32), lpf(5200))).astype(np.float32); h = plate(np.stack([y, y], 1), .9, 12, 500, 6500, 55)[:n].mean(1); y = y / np.abs(y).max() + h / (np.abs(h).max() + 1e-9) * .16
    return (y * np.minimum(1, (n - np.arange(n)) / 2000) / np.abs(y).max() * 5.5).astype(np.float32)
def heart(pitch=1.0, seed=1):
    """ドクン（強い「ド」と、0.17秒あとの、少し高くて弱い「クン」）"""
    n = int(.55 * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for t0, g, f0, d in ((.0, 1.0, 1.0, .075), (.172, .62, 1.16, .055)):
        u = np.maximum(t - t0, 0); on = t >= t0; f = (50 + 34 * np.exp(-u / .022)) * pitch * f0; ph = 2 * np.pi * np.cumsum(np.where(on, f, 0)) / SR; e = np.where(on, np.minimum(1, u / .004) * np.exp(-u / d), 0)
        y += g * e * (np.sin(ph) + .55 * np.sin(2 * ph) + .34 * np.sin(3 * ph) + .16 * np.sin(5 * ph))
    y = eq(y.astype(np.float32), hpf(38), lpf(900)); return (y / np.abs(y).max() * 3.2).astype(np.float32)
