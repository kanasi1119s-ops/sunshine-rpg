"""U18-04「雨天決行」のために、一から計算で作った音（2026-12-30）。録音は使っていない
  rain      雨: 遠くの「ざー」（ゆっくり大きさが動く）＋ 近くの粒（傘やアスファルトに当たる、短い音）＋ 水たまりの「ぽつ」
  applause  拍手: 1人ずつ、手の大きさ（音の高さ）・速さ・場所がちがう人を、大ぜい重ねる。遠い人ほど、こもって小さい
  fence     金網のフェンスを、手のひらでたたく音: 金属の「カン」と、あとから鳴る網の「シャラ」
  drop1     水たまりに落ちる1つぶ（曲のおわり用）"""
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../../../tools/prosound"))
from dsp import *
def _pan(x, p): return x[:, None] * np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)], np.float32) * 1.4142
def rain(sec, seed=1, near=70, plink=2.2):
    R = np.random.default_rng(seed); n = int(sec * SR); z = R.standard_normal((n, 2)).astype(np.float32); t = np.arange(n) / SR
    far = eq(z, hpf(420), hpf(300), pk(2300, 3, .6), lpf(8200)); q = int(SR * .25); m = R.normal(0, 1, (n // q + 4, 2)); m = np.stack([np.interp(t, np.arange(len(m)) * .25, np.convolve(m[:, c], np.ones(4) / 4, "same")) for c in (0, 1)], 1); far *= (10 ** (1.6 * m / 20)).astype(np.float32); far /= np.sqrt((far ** 2).mean()) + 1e-9
    o = np.zeros((n + SR, 2), np.float32); T_ = []
    for _ in range(48): L = int(R.uniform(.0025, .011) * SR); f = 10 ** R.uniform(3.15, 3.85); c = R.standard_normal(L + 400).astype(np.float32); c = eq(c, pk(f, 14, 1.6), hpf(f * .45), lpf(min(15000, f * 2.6)))[400:]; T_.append((c * np.exp(-np.arange(L) / (L * .24))).astype(np.float32) / (np.abs(c).max() + 1e-9))
    for _ in range(int(near * sec)): c = T_[R.integers(len(T_))]; i = R.integers(0, n); g = R.pareto(2.6) * .22 + .05; o[i:i + len(c)] += _pan(c * min(g, .45), R.uniform(-.95, .95))
    for _ in range(int(plink * sec)):
        L = int(R.uniform(.03, .07) * SR); f0 = R.uniform(620, 1500); u = np.arange(L) / SR; f = f0 * (1 + .55 * (u / u[-1]) ** 1.6); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-u / (.22 * u[-1])) * np.minimum(1, u / .0012); i = R.integers(0, n); o[i:i + L] += _pan(y.astype(np.float32) * R.uniform(.1, .5), R.uniform(-.8, .8))
    o = o[:n]; o /= np.sqrt((o ** 2).mean()) + 1e-9; x = far * .8 + o * .75; return x / np.abs(x).max() * .8
def applause(sec, n=150, seed=2, grow=0.0):
    """n 人の拍手。grow＝はじめの何秒で、全員がそろうか（ぱらぱら → いっせいに）"""
    R = np.random.default_rng(seed); N = int(sec * SR); o = np.zeros((N + SR, 2), np.float32); far = np.zeros_like(o)
    for k in range(n):
        f = 10 ** R.uniform(2.92, 3.36); L = int(.045 * SR); u = np.arange(L) / SR; C = []
        for _ in range(3): c = R.standard_normal(L + 300).astype(np.float32); c = eq(c, hpf(f * .5), pk(f, 9, 1.3), lpf(f * 3.4))[300:]; c = c * (np.exp(-u / R.uniform(.004, .008)) + .25 * np.exp(-u / .018)) * np.minimum(1, u / .0006); C.append((c / (np.abs(c).max() + 1e-9)).astype(np.float32))
        rate = R.uniform(3.4, 5.4); t = R.uniform(0, .3) + (R.uniform(0, grow) if grow else 0); p = R.uniform(-1, 1); d = R.uniform(0, 1); g = 10 ** ((-3 - 13 * d) / 20) * R.uniform(.7, 1); B = far if d > .4 else o
        while t < sec - .02:
            i = int(t * SR); B[i:i + L] += _pan(C[R.integers(3)] * g * R.uniform(.6, 1), p); t += 1 / rate * (1 + R.normal(0, .07))
    x = o + eq(far, lpf(5200)) ; z = R.standard_normal((N, 2)).astype(np.float32); z = eq(z, hpf(500), lpf(2600), pk(1100, 3, .8)); x = x[:N]; x /= np.sqrt((x ** 2).mean()) + 1e-9; z /= np.sqrt((z ** 2).mean()) + 1e-9; x = x + z * .16; return x / np.abs(x).max() * .85
def fence(seed=0, v=1.0, high=False):
    R = np.random.default_rng(seed); L = int(.5 * SR); u = np.arange(L) / SR; f0 = (640 if high else 430) * R.uniform(.97, 1.03); o = np.zeros((L, 2), np.float32)
    for j, (r, a, d) in enumerate(((1, .8, .10), (1.53, .7, .12), (2.17, .6, .09), (2.91, .5, .07), (3.67, .45, .06), (4.93, .4, .045), (6.7, .3, .03))): y = np.sin(2 * np.pi * f0 * r * u + R.uniform(0, 6)) * np.exp(-u / (d * R.uniform(.8, 1.2))) * a; o += _pan(y.astype(np.float32), R.uniform(-.5, .5))
    z = R.standard_normal(L).astype(np.float32); o += _pan(eq(z, hpf(1800), lpf(9000)) * np.exp(-u / .012).astype(np.float32) * 1.1, 0)
    for _ in range(9): i = int(R.uniform(.012, .13) * SR); m = int(.02 * SR); c = eq(R.standard_normal(m + 200).astype(np.float32), hpf(3200), pk(R.uniform(4000, 7500), 9, 2))[200:] * np.exp(-np.arange(m) / (m * .2)); o[i:i + m] += _pan((c * R.uniform(.1, .32) * np.exp(-i / SR / .07)).astype(np.float32), R.uniform(-.8, .8))      # 網の「シャラ」
    o = eq(o, hpf(240)); return (o / np.abs(o).max() * .8 * v).astype(np.float32)
def drop1(f=1150, seed=3):
    L = int(.5 * SR); u = np.arange(L) / SR; f_ = f * (1 + .7 * np.minimum(1, u / .05) ** 1.5); y = np.sin(2 * np.pi * np.cumsum(f_) / SR) * np.exp(-u / .035) * np.minimum(1, u / .001); return _pan((y * .6).astype(np.float32), .15)
