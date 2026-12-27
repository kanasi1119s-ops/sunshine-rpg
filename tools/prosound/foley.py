#!/usr/bin/env python3
"""プロ音源（学校の音）: 黒板のチョーク・教室の引き戸・放送のチャイム。リズムとしても使える
使い方: chalk([(秒, "Tap|Tick|Str|Long|Dot", 強さ[, 長さ秒])], 長さ) → 左右の音 ／ door(長さ) → ガラッ ／ chime([(秒, 長さ, 高さ, 強さ)], 長さ) → 鐘
- チョークのこする音は、本物の録音（OpenGameArt「drawing with chalk」作者 sinny、CC0。assets-src/sfx/opengameart-chalk/）。当たる音の、板の鳴りは計算"""
import os, sys, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsp import *; from dsp import plate as _plate; import synth as W
SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets-src/sfx/opengameart-chalk"); _s = {}
def _rec():
    if not _s:
        for k in ("01", "02"):
            x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{SRC}/chalk_drawing_{k}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); x = eq(x, hpf(420), hpf(420), pk(2700, -4, 1.2), hs(8500, -3)); _s[k] = x / np.sqrt((x ** 2).mean())
    return _s
MODE = ((176, .020, .30), (268, .018, .42), (431, .015, .50), (712, .012, .42), (1130, .009, .40), (1870, .006, .34), (3050, .004, .30))      # 板の鳴り（高さ, 消える速さ, 強さ）。長く鳴らすと「ポコ」になるので、短く
def _knock(R, v, low=1.0, n=int(.16 * SR)):
    t = np.arange(n) / SR; q = v / 127; y = np.zeros(n)
    for f, d, a in MODE: y += a * (low if f < 600 else 1) * np.exp(-t / (d * R.uniform(.85, 1.15))) * np.sin(2 * np.pi * f * R.uniform(.985, 1.015) * t + R.uniform(-.5, .5)) * (q ** .3 if f < 600 else q)
    c = R.standard_normal(n) * np.exp(-t / .0016); c = eq(c.astype(np.float32), hpf(1900), lpf(9000)); y = y * np.minimum(1, t / .0004) + c * .75 * q; return y.astype(np.float32)
def _rub(R, sec, v):
    """こする音: 録音の、好きな所を切り出す（同じ所ばかり使わない）"""
    S = _rec(); x = S["01" if R.random() < .5 else "02"]; r = R.uniform(.92, 1.12); n = int(sec * SR); m = int(n * r) + 4; a = int(R.uniform(.05, max(.06, len(x) / SR - .06 - m / SR)) * SR); a = max(0, min(a, len(x) - m - 1)); p = a + np.arange(n) * r; p = np.minimum(p, len(x) - 2); y = np.interp(p, np.arange(len(x)), x); t = np.arange(n) / SR
    e = np.minimum(1, t / .004) * np.minimum(1, (sec - t) / min(.03, sec * .4)); return (y * e * .16 * (v / 127) ** 1.2).astype(np.float32)
def chalk(ev, dur, seed=1):
    R = np.random.default_rng(seed); o = np.zeros((int(dur * SR), 2), np.float32)
    for e in ev:
        t, k, v = e[:3]; L = e[3] if len(e) > 3 else None; w = R.uniform(-.25, .25)
        if k == "Tap": y = _knock(R, v); y[:int(.03 * SR)] += _rub(R, .03, v * .8)
        elif k == "Tick": y = _knock(R, v, .35) * .7
        elif k == "Dot": y = _knock(R, v, 1.7) * 1.15; y[:int(.05 * SR)] += _rub(R, .05, v)
        else: s = L or dict(Str=.085, Long=.32)[k]; y = _rub(R, s, v); z = _knock(R, v * .7, .5, min(len(y), int(.1 * SR))); y = y.copy(); y[:len(z)] += z * .55
        a = int(t * SR); m = min(len(y), len(o) - a)
        if m > 0: o[a:a + m] += y[:m, None] * np.array([np.cos((w + 1) * np.pi / 4), np.sin((w + 1) * np.pi / 4)], np.float32) * 1.2
    o = o + _plate(o, .55, 4, 220, 7000, 41) * 10 ** (-15 / 20)      # 教室の、短いひびき
    return o * .5 / (np.abs(o).max() + 1e-9)
def door(dur=1.2, slide=.40, seed=3):
    """教室の引き戸（ガラッ）: 車輪がレールを転がる細かい音＋ガラスのふるえ＋わくに当たる音。slide 秒かけて開く。当たる所が slide 秒"""
    R = np.random.default_rng(seed); n = int(dur * SR); m = int(slide * SR); t = np.arange(n) / SR; o = np.zeros((n, 2), np.float32)
    env = np.where(t < slide, np.minimum(1, t / .03) * (.55 + .45 * np.sin(np.pi * np.clip(t / slide, 0, 1)) ** .7), 0); roll = R.standard_normal((n, 2)).astype(np.float32); roll = eq(roll, hpf(130), lpf(900), pk(260, 5, 1)); roll /= np.sqrt((roll ** 2).mean()); o += roll * (env * .10)[:, None].astype(np.float32); q = 0.0
    while q < slide - .012:
        f = 26 + 34 * np.sin(np.pi * q / slide); a = int(q * SR); k = int(.05 * SR); u = np.arange(k) / SR; g = R.uniform(.45, 1) * env[a]
        y = sum(b * np.exp(-u / d) * np.sin(2 * np.pi * fr * R.uniform(.98, 1.02) * u) for fr, d, b in ((148, .016, .5), (263, .012, .55), (505, .008, .45), (1480, .006, .24), (2350, .007, .22), (3720, .006, .17), (5200, .004, .10))) * g; w = R.uniform(-.5, .5); e = min(k, n - a); o[a:a + e] += (y[:e, None] * np.array([np.cos((w + 1) * np.pi / 4), np.sin((w + 1) * np.pi / 4)])).astype(np.float32) * .42; q += R.uniform(.7, 1.3) / f
    a = m; k = min(n - a, int(.35 * SR)); u = np.arange(k) / SR; y = sum(b * np.exp(-u / d) * np.sin(2 * np.pi * fr * u) for fr, d, b in ((96, .05, .8), (187, .04, .7), (342, .028, .5), (760, .016, .35), (1900, .009, .22), (3300, .02, .10), (4100, .018, .07))) + eq((R.standard_normal(k) * np.exp(-u / .004)).astype(np.float32), hpf(700)) * .35; o[a:a + k] += (y * .75)[:, None].astype(np.float32)
    o = eq(o, hpf(70)); o = o + _plate(o, .8, 6, 180, 7000, 42) * 10 ** (-14 / 20); return o * .89 / (np.abs(o).max() + 1e-9)
CHIME = ((.5, .10, 2.6), (1, 1, 2.0), (2, .42, 1.3), (3, .20, .8), (4, .10, .5), (5.42, .05, .16), (8.1, .03, .06))      # （何倍の高さか, 強さ, 消える速さ）
def chime(ev, dur, seed=5):
    """放送のチャイム: 倍音を1つずつ足して作る鐘。きれいな倍音が中心なので、和音の上で鳴らしても、にごりにくい（見本帳83番のベルは、金属の倍音が多く、和音とぶつかりやすい）"""
    n = int(dur * SR); o = np.zeros((n + 6 * SR, 2), np.float32); R = np.random.default_rng(seed); m = 5 * SR; t_ = np.arange(m) / SR
    for t, d, p, v in ev:
        f = 440 * 2 ** ((p - 69) / 12); q = v / 127; k = (440 / f) ** .35; y = np.zeros((m, 2), np.float32)
        for r, a, tau in CHIME:
            if f * r > 15000: continue
            e = np.exp(-t_ / (tau * k)); b = q ** (1 + .35 * np.log2(max(r, 1)))
            for c in range(2): y[:, c] += (a * b * e * np.sin(2 * np.pi * f * r * (1 + R.normal(0, .00035)) * t_ + R.uniform(0, .6))).astype(np.float32)
        z = eq(R.standard_normal((m, 2)).astype(np.float32) * np.exp(-t_ / .004)[:, None].astype(np.float32), hpf(1200), lpf(7000)) * .10 * q; y = (y + z) * np.minimum(1, t_ / .0012)[:, None].astype(np.float32); y *= np.exp(-np.maximum(t_ - d - .02, 0) / .55)[:, None].astype(np.float32); w = R.uniform(-.35, .35); i = int(t * SR)
        if i < n: y *= np.array([np.cos((w + 1) * np.pi / 4), np.sin((w + 1) * np.pi / 4)], np.float32) * 1.3; o[i:i + m] += y[:len(o) - i]
    x = W.verb(eq(W.norm(o[:n], -20), hpf(180)), 3.0, -11); x = W.shimmer(x, 3.6, -23); return x * .5 / (np.abs(x).max() + 1e-9)
