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
def drop(ev, dur, seed=7, wet=-9):
    """雨のしずく「ピチョン」: 水面にできた小さな泡の音（高さが一瞬で上がって、すぐ消える）。高さを選べるので、旋律を鳴らせる。低い音にすると「ポコ」になるので、ド6（84）より上で使う"""
    n = int(dur * SR); o = np.zeros((n + 2 * SR, 2), np.float32); R = np.random.default_rng(seed); m = int(1.1 * SR); t_ = np.arange(m) / SR
    for t, d, p, v in ev:
        f = 440 * 2 ** ((p - 69) / 12); q = (v / 127) ** 1.3; tau = .16 * (1046 / f) ** .45 * R.uniform(.9, 1.15); y = np.zeros(m)
        for r, a, k, at in ((1, 1, 1, 0), (2.0, .16, .4, 0), (3.01, .05, .25, 0), (2.0, .20 * R.uniform(.5, 1.2), .32, R.uniform(.055, .085)), (3.0, .09 * R.uniform(.3, 1), .22, R.uniform(.10, .14))):      # うしろの2つ: はね返った小さなしずく
            if f * r > 15000: continue
            u = np.maximum(t_ - at, 0); ph = 2 * np.pi * f * r * (u + .13 * .010 * (np.exp(-u / .010) - 1)); y += a * np.sin(ph) * np.exp(-u / (tau * k)) * np.minimum(1, u / .0009) * (t_ >= at)
        y = y.astype(np.float32) * q; z = eq(R.standard_normal(m).astype(np.float32) * np.exp(-t_ / .0022).astype(np.float32), hpf(3500), lpf(11000)) * .10 * q; w = R.uniform(-.65, .65); i = int(t * SR)
        if i < n: o[i:i + m] += ((y + z)[:, None] * np.array([np.cos((w + 1) * np.pi / 4), np.sin((w + 1) * np.pi / 4)], np.float32) * 1.3)[:len(o) - i]
    x = eq(o[:n], hpf(500)); x = W.verb(W.norm(x, -20), 2.6, wet, 12, 500, 9500, 71); return x * .5 / (np.abs(x).max() + 1e-9)
def windchime(ev, dur, seed=8):
    """ウインドチャイム: 細い金属の棒を1本ずつ鳴らす。棒の高さを選べるので、曲の音だけで「シャララ」と鳴らせる（和音とぶつからない）"""
    n = int(dur * SR); o = np.zeros((n + 4 * SR, 2), np.float32); R = np.random.default_rng(seed); m = int(3.2 * SR); t_ = np.arange(m) / SR
    for t, d, p, v in ev:
        f = 440 * 2 ** ((p - 69) / 12) * (1 + R.normal(0, .0012)); q = v / 127; y = np.zeros((m, 2), np.float32)
        for r, a, tau in ((1, 1, 1.25), (2.756, .30, .45), (5.404, .10, .18)):
            if f * r > 17000: continue
            for c in range(2): y[:, c] += (a * q ** (1 + .5 * np.log2(r)) * np.exp(-t_ / (tau * (2093 / f) ** .5)) * np.sin(2 * np.pi * f * r * (1 + R.normal(0, .0004)) * t_ + R.uniform(0, 1))).astype(np.float32)
        y *= np.minimum(1, t_ / .0006)[:, None].astype(np.float32); w = np.clip((p - 98) / 16, -1, 1) * .7 + R.uniform(-.1, .1); i = int(t * SR)
        if i < n: o[i:i + m] += (y * np.array([np.cos((w + 1) * np.pi / 4), np.sin((w + 1) * np.pi / 4)], np.float32) * 1.3)[:len(o) - i]
    x = W.verb(W.norm(eq(o[:n], hpf(900)), -20), 3.2, -10, 15, 900, 11000, 72); return x * .5 / (np.abs(x).max() + 1e-9)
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
# ── 2026-12-27「愛してるゲーム（最新版）」のために足した音 ──
FM = dict(a=((800, 80), (1280, 100), (2750, 150), (3700, 220), (4900, 300)), i=((310, 55), (2350, 110), (3050, 170), (3900, 240), (5000, 320)), u=((350, 60), (1180, 100), (2350, 160), (3600, 240), (4800, 320)), e=((520, 65), (1950, 110), (2700, 160), (3750, 230), (4900, 320)), o=((500, 65), (900, 90), (2600, 160), (3600, 240), (4800, 320)), n=((270, 70), (1150, 260), (2300, 300), (3400, 360), (4700, 420)), r=((400, 90), (1450, 130), (1850, 200), (3500, 260), (4800, 340)))
_G = dict(zip("あいうえお", "aiueo"), **{"ん": "n"})
for _c, _row in (("k", "かきくけこ"), ("s", "さ す せそ"), ("t", "た  てと"), ("n", "なにぬねの"), ("h", "はひふへほ"), ("m", "まみむめも"), ("y", "や ゆ よ"), ("r", "らりるれろ"), ("w", "わ   を"), ("g", "がぎぐげご"), ("z", "ざじずぜぞ"), ("d", "だ  でど"), ("b", "ばびぶべぼ")):
    for _k, _v in zip(_row, "aiueo"):
        if _k != " ": _G[_k] = _c + _v
_G.update({"し": "Si", "ち": "Ci", "つ": "Cu"})
def talk(ev, dur, say="あいしてる", seed=11, wet=None):
    """しゃべるシンセ: 声の道（のど・口）の形を計算して、音の高さをつけたまま、かなを言う。say: 音の数だけの、かな（足りなければ、句の頭から「あいしてる」をくり返す）。1つの声（重なった音は、前の音を切る）"""
    n = int(dur * SR); o = np.zeros(n + SR, np.float32); R = np.random.default_rng(seed); ev = sorted(ev); K = [c for c in say if c in _G]; dflt = say == "あいしてる"; q = 0; prev = None; H_ = 220
    N = []
    for i, (t, d, p, v) in enumerate(ev):
        head = prev is None or t - (prev[0] + prev[1]) > .12
        if head and dflt: q = 0
        g = _G[K[q % len(K)]] if K else "a"; q += 1
        if i + 1 < len(ev): d = min(d, ev[i + 1][0] - t)
        N.append((t, d, p, v, g, head)); prev = (t, d)
    for i, (t, d, p, v, g, head) in enumerate(N):
        V = g[-1]; C = g[0] if len(g) > 1 else ""; nx = N[i + 1] if i + 1 < len(N) and N[i + 1][0] - (t + d) < .05 else None; pv = N[i - 1] if i and not head else None
        gap = {"S": .085, "s": .08, "C": .06, "t": .05, "k": .045, "z": .03, "d": .02, "b": .02, "g": .02}.get(nx[4][0] if nx and len(nx[4]) > 1 else "", 0)      # 次が「し・て・か」などなら、口を閉じる・こする分だけ、早く切る
        if gap: d = max(.05, d - gap); nx = None
        L = d + (0 if nx else .02 if gap else .05); m = int(L * SR); k = int(np.ceil(m / H_)) + 1; u = np.arange(k) * H_ / SR; q_ = v / 127
        f = np.full(k, float(p)); f += (pv[2] - p) * np.exp(-u / .022) if pv else -.9 * np.exp(-u / .035)            # 前の音からすべる・句の頭は少し下から
        f += .17 * np.sin(2 * np.pi * 5.5 * u + R.uniform(0, 6)) * np.clip((u - .26) / .25, 0, 1) + np.cumsum(R.normal(0, .004, k)); (not nx and not gap) and np.subtract(f, .5 * np.clip((u - (L - .07)) / .07, 0, 1), out=f)
        a0 = {"": V, "y": "i", "w": "u", "r": "r", "n": "n", "m": "n", "S": "i", "C": "i", "s": V, "t": V, "k": V, "h": V, "g": V, "z": "i", "d": "r", "b": "u"}[C]; ct = {"y": .07, "w": .06, "r": .05, "n": .055, "m": .06, "d": .035, "b": .035, "g": .03, "z": .05}.get(C, .03); src = pv[4][-1] if pv and not C else a0; w = 1 / (1 + np.exp(-(u - ct * .8) / (.012 if C in "nm" and C else .016)))
        FF = [((np.log(FM[src][j][0]) * (1 - w) + np.log(FM[V][j][0]) * w), FM[src][j][1] * (1 - w) + FM[V][j][1] * w) for j in range(5)]
        A = np.clip(u / (.012 if head and not C else .008), 0, 1) if head or C in tuple("SCtkhsgzdb") else np.ones(k)
        if C in ("n", "m"): A = A * (.42 + .58 * w)
        if C == "r": A = A * (.25 + .75 * np.clip(np.abs(u - .018) / .022, 0, 1))
        A = A * (.86 + .14 * np.exp(-u / .09)); A = A * (1 if nx else np.clip((L - u) / (.022 if gap else .055), 0, 1)); tt = np.arange(m); idx = tt / H_; fi = np.interp(idx, np.arange(k), 440 * 2 ** ((f - 69) / 12)); ph = np.cumsum(fi) / SR * 2 * np.pi; y = np.zeros(m); hz = 440 * 2 ** ((f - 69) / 12)
        for h in range(1, int(7600 / hz.min()) + 1):
            fr = hz * h; g_ = np.ones(k)
            for lf, bw in FF: F0 = np.exp(lf); g_ = g_ * (F0 ** 2) / np.sqrt((F0 ** 2 - fr ** 2) ** 2 + (bw * 1.25 * fr) ** 2)
            g_ = g_ * (1 / (1 + (fr / (520 + 900 * q_)) ** 2) ** .5) * np.clip((8000 - fr) / 900, 0, 1); y += np.interp(idx, np.arange(k), g_ * A) * np.sin(ph * h + .35 * h)
        y = y * (q_ ** .9) * .16; nz = eq(R.standard_normal(m).astype(np.float32), hpf(900), pk(2600, 5, .9), lpf(6500)); y = y + nz * np.interp(idx, np.arange(k), A) * .0045 * (1 + 2.2 * np.exp(-tt / SR / .05) * (C == "h"))      # 息
        s = int(t * SR); e = min(m, len(o) - s)
        if e <= 0: continue
        if pv and C not in tuple("SsCtkzdbg"): c = min(int(.006 * SR), e); y[:c] *= np.linspace(0, 1, c)
        if nx: c = int(.006 * SR); y[-c:] *= np.linspace(1, 0, c)
        o[s:s + e] += y[:e].astype(np.float32)
        def put(z, at, g_):
            a = s + int(at * SR); z = z[max(0, -a):]; a = max(0, a); w_ = min(len(z), len(o) - a); o[a:a + w_] += (z[:w_] * g_ * q_).astype(np.float32)
        noise = lambda sec, *F: eq(R.standard_normal(int(sec * SR)).astype(np.float32), *F)
        if C in ("S", "s", "C", "z"):
            sec = .085 if C in "Ss" else .055; z = noise(sec, *((hpf(2300), pk(3300, 6, 1.1), lpf(6800)) if C != "s" else (hpf(4300), lpf(9000)))); r = np.arange(len(z)) / len(z); put(z * (np.sin(np.pi * np.minimum(r * (1.15 if C != "C" else 1.0), 1)) ** (.6 if C in "Ss" else .35)), -sec * .86, .085 if C != "z" else .03)
        if C in ("t", "k", "C", "d", "g"): z = noise(.016, hpf(2600 if C in "tC" else 1300), lpf(7500 if C in "tCd" else 3600)) * np.exp(-np.arange(int(.016 * SR)) / (.004 * SR)); put(z, -.008, .24 if C in "tkC" else .07)
    x = np.stack([o[:n], o[:n]], 1); x = eq(x, hpf(110)); x = x / (np.abs(x).max() + 1e-9) * .5
    return x if wet is None else x + _plate(x, 1.4, 18, 250, 7000, 43) * 10 ** (wet / 20)
def heart(ev, dur, seed=12):
    """心臓の音「ドクン」: 1つの音で、ド・クンの2つぶん。小さなスピーカーでも聞こえるように、倍の高さの音を少し足す。高さ: 60 ふつう・59 より下は、低くてゆっくり"""
    n = int(dur * SR); o = np.zeros((n + SR, 2), np.float32); R = np.random.default_rng(seed)
    for t, d, p, v in ev:
        q = v / 127; r = 2 ** ((p - 60) / 24)
        for at, f0, f1, tau, g in ((0, 88, 50, .085, 1.0), (min(.26, max(.17, d * .6)) if d < .45 else .26, 104, 62, .055, .62)):
            m = int(.5 * SR); u = np.arange(m) / SR; f = (f1 + (f0 - f1) * np.exp(-u / .028)) * r; y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-u / tau) * np.minimum(1, u / .006); y = np.tanh(y * (1.4 + 1.2 * q)) / 1.4; z = eq(R.standard_normal(m).astype(np.float32), hpf(60), lpf(260), lpf(340)) * np.exp(-u / .03) * np.minimum(1, u / .005) * .5; s = int((t + at) * SR); y = (y + z * .35) * g * q ** 1.1; e = min(m, len(o) - s)
            if e > 0: o[s:s + e] += (y[:e, None] * [1, 1]).astype(np.float32)
    x = eq(o[:n], hpf(34), pk(120, 3, .9), lpf(900)); return x * .5 / (np.abs(x).max() + 1e-9)
def phone(ev, dur, seed=13, rate=None):
    """電話の音: 高さを選べる呼び出し音「プルルル」（本物は約400Hzで、ラ♭（415Hz）とほとんど同じ）。高さ 36＝つながる「カチャ」・37＝切れる「プツッ」。rate: ふるえの速さ（曲の32分音符に合わせると、リズムになる）"""
    n = int(dur * SR); o = np.zeros(n + SR, np.float32); R = np.random.default_rng(seed); rate = rate or 16.0
    for t, d, p, v in ev:
        q = v / 127; s = int(t * SR)
        if p in (36, 37):
            m = int(.12 * SR); u = np.arange(m) / SR; y = np.zeros(m)
            for at, g, f in (((0, 1, 1900), (.034, .55, 2600), (.071, .75, 1500)) if p == 36 else ((0, 1.1, 1300), (.018, .35, 2100))): w = np.maximum(u - at, 0); y += (u >= at) * g * (np.exp(-w / .0018) * R.standard_normal(m) * .8 + np.exp(-w / .006) * np.sin(2 * np.pi * f * w) * .5 + np.exp(-w / .012) * np.sin(2 * np.pi * 190 * w) * .5)
        else:
            m = int((d + .03) * SR); u = np.arange(m) / SR; f = 440 * 2 ** ((p - 69) / 12); am = (.5 - .5 * np.cos(2 * np.pi * rate * u)) ** .8; y = (np.sin(2 * np.pi * f * u) + .16 * np.sin(2 * np.pi * 2 * f * u) + .07 * np.sin(2 * np.pi * 3 * f * u)) * am * np.minimum(1, u / .004) * np.clip((d + .025 - u) / .02, 0, 1) * .5
        e = min(len(y), len(o) - s); (e > 0) and np.add(o[s:s + e], (y[:e] * q).astype(np.float32), out=o[s:s + e])
    x = eq(np.stack([o[:n], o[:n]], 1), hpf(300), hpf(300), lpf(3400), lpf(3400)); x = sat(x * 2.2, 1.2, .5) / 2.2; return x * .5 / (np.abs(x).max() + 1e-9)
def clock(ev, dur, seed=14):
    """柱時計: 高さ 36＝「カチ」・37＝「コチ」・40 より上＝時を打つ「ボーン」（打つ棒の音。高さを選べるので、曲の和音に合わせて鳴らせる）"""
    n = int(dur * SR); o = np.zeros((n + 6 * SR, 2), np.float32); R = np.random.default_rng(seed)
    for t, d, p, v in ev:
        q = v / 127; s = int(t * SR)
        if p in (36, 37):      # 歯車が止まる音: かたい「カ」と、木の箱のうすい鳴り。長く鳴らすと「ポコ」になるので、短く
            m = int(.16 * SR); u = np.arange(m) / SR; k = 1.0 if p == 36 else .82; y = np.zeros(m)
            for at, g in ((0, 1.0), (.011 if p == 36 else .014, .45)):
                w = np.maximum(u - at, 0); y += (u >= at) * g * sum(a * np.exp(-w / tau) * np.sin(2 * np.pi * f * k * R.uniform(.992, 1.008) * w + R.uniform(0, .5)) for f, a, tau in ((2350, .55, .006), (3720, .5, .0045), (5450, .32, .003), (8100, .14, .002), (1240, .28, .007), (610, .16, .008)))
            y += eq(R.standard_normal(m).astype(np.float32), hpf(2500), lpf(10000)) * np.exp(-u / .0016) * .5; y = np.stack([y, y], 1) * q ** 1.1 * .8
        else:
            m = int(5.5 * SR); u = np.arange(m) / SR; f = 440 * 2 ** ((p - 69) / 12); k = (220 / f) ** .3; y = np.zeros((m, 2))
            for r, a, tau in ((1, 1, 2.6), (2.0, .30, 1.5), (2.756, .20, .75), (4.0, .08, .7), (5.404, .10, .28), (8.93, .05, .10)):
                if f * r > 15000: continue
                for c in range(2): y[:, c] += a * q ** (1 + .4 * np.log2(r)) * np.exp(-u / (tau * k)) * np.sin(2 * np.pi * f * r * (1 + R.normal(0, .0004)) * u + R.uniform(0, .5))
            z = eq(R.standard_normal((m, 2)).astype(np.float32), hpf(700), lpf(4500)) * np.exp(-u / .006)[:, None] * .22 * q; y = (y + z) * np.minimum(1, u / .0015)[:, None] * .55; y *= np.exp(-np.maximum(u - d - 1.2, 0) / .8)[:, None]
        e = min(len(y), len(o) - s); (e > 0) and np.add(o[s:s + e], y[:e].astype(np.float32), out=o[s:s + e])
    x = o[:n]; x = x + _plate(eq(x, hpf(250)), 1.1, 9, 260, 6500, 44) * 10 ** (-15 / 20); return x * .5 / (np.abs(x).max() + 1e-9)
def boots(ev, dur, seed=15):
    """かたい靴の足音（かかと → つま先）と、かかとの金具の、小さな「チリン」。すべて計算の音。高さ: 60 ふつう・高いほど軽い足音。見本帳には、まだ入れていない（曲「空砲」で使う）"""
    n = int(dur * SR); o = np.zeros((n + 2 * SR, 2), np.float32); R = np.random.default_rng(seed)
    for t, d, p, v in ev:
        q = v / 127; k = 2 ** ((p - 60) / 24); m = int(.7 * SR); u = np.arange(m) / SR; y = np.zeros(m)
        for at, g, lo in ((0, 1.0, 1.0), (.105 + R.uniform(-.01, .012), .42, 1.25)):      # かかと・つま先
            w = np.maximum(u - at, 0); on = u >= at; f = (58 + 74 * np.exp(-w / .012)) * k * lo; y += on * g * (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-w / .034) * .9 + sum(a * np.exp(-w / tau) * np.sin(2 * np.pi * fr * k * lo * R.uniform(.97, 1.03) * w) for fr, a, tau in ((310, .34, .011), (640, .20, .007), (1150, .10, .004))))
            z = R.standard_normal(m).astype(np.float32); y += on * g * eq(z, hpf(180), lpf(2600)) * (np.exp(-w / .009) * .30 + np.exp(-w / .05) * .035)      # 砂の上の、ざらっとした音
        j = np.zeros((m, 2))
        for _ in range(int(R.integers(5, 8))):      # かかとの金具
            at = .02 + R.beta(1.3, 3.2) * .22; f = R.uniform(3300, 7200); a = R.uniform(.25, 1) * .055; c = R.uniform(.35, .65); w = np.maximum(u - at, 0); z = (u >= at) * a * np.exp(-w / R.uniform(.035, .10)) * (np.sin(2 * np.pi * f * w) + .5 * np.sin(2 * np.pi * f * 1.51 * w)); j += z[:, None] * [1 - c, c]
        y = (y[:, None] * [1, 1] + j) * q ** 1.15; s = int(t * SR); e = min(m, len(o) - s); (e > 0) and np.add(o[s:s + e], y[:e].astype(np.float32), out=o[s:s + e])
    x = eq(o[:n], hpf(38), hs(6000, -2)); return x * .5 / (np.abs(x).max() + 1e-9)
def hammer(ev, dur, seed=16):
    """金属の部品が落ちる「カチッ」（弾の出ない、から撃ち）。すべて計算の音。高さ: 36＝カチッ・37＝もう1人の、少し高いカチッ・38＝起こす音「チャキ」。見本帳には、まだ入れていない（曲「空砲」で使う）"""
    n = int(dur * SR); o = np.zeros((n + SR, 2), np.float32); R = np.random.default_rng(seed); M_ = ((1720, .60, .0085), (2680, .55, .0065), (4120, .42, .0048), (6350, .26, .0032), (8900, .13, .0022), (910, .26, .011), (238, .55, .017))
    for t, d, p, v in ev:
        q = v / 127; k = {36: 1.0, 37: 1.12, 38: 1.3}.get(p, 1.0); m = int(.22 * SR); u = np.arange(m) / SR; y = np.zeros(m)
        for at, g in (((0, .20), (.021, 1.0), (.034, .22)) if p != 38 else ((0, .55), (.052, .30), (.094, .85))):
            w = np.maximum(u - at, 0); on = u >= at; y += on * g * sum(a * np.exp(-w / tau) * np.sin(2 * np.pi * f * k * R.uniform(.99, 1.01) * w + R.uniform(0, .4)) for f, a, tau in M_[:7 if p != 38 else 6]); y += on * g * eq(R.standard_normal(m).astype(np.float32), hpf(1800), lpf(11000)) * np.exp(-w / .0013) * .7
        y = np.tanh(y * 1.3) * q ** 1.1; s = int(t * SR); e = min(m, len(o) - s); (e > 0) and np.add(o[s:s + e], (y[:e, None] * [1, 1]).astype(np.float32), out=o[s:s + e])
    x = o[:n]; return x * .5 / (np.abs(x).max() + 1e-9)
def click(ev, dur, seed=17):
    """拍を数える音「チッ」（舞台の人が、耳の中で聞いている合図）。すべて計算の音。高さ: 60 ふつう・高いほど高い音（小節の頭は 64）。見本帳には、まだ入れていない（曲「主旋律」で使う）"""
    n = int(dur * SR); o = np.zeros(n + SR, np.float32); R = np.random.default_rng(seed)
    for t, d, p, v in ev:
        k = 2 ** ((p - 60) / 12); m = int(.09 * SR); u = np.arange(m) / SR; y = sum(a * np.exp(-u / tau) * np.sin(2 * np.pi * f * k * u) for f, a, tau in ((1950, .7, .011), (3900, .22, .006), (5870, .10, .004))) + eq(R.standard_normal(m).astype(np.float32), hpf(3500), lpf(12000)) * np.exp(-u / .0016) * .25
        y = y * np.minimum(1, u / .0006) * (v / 127) ** 1.1; s = int(t * SR); e = min(m, len(o) - s); (e > 0) and np.add(o[s:s + e], y[:e].astype(np.float32), out=o[s:s + e])
    x = np.stack([o[:n], o[:n]], 1); return x * .5 / (np.abs(x).max() + 1e-9)
def beep(ev, dur, seed=18):
    """体温計の「ピピッ」。まるい、短い電子音。すべて計算の音。高さは、そのままの高さ（95〜100 くらい）。見本帳には、まだ入れていない（曲「平熱」で使う）"""
    n = int(dur * SR); o = np.zeros(n + SR, np.float32)
    for t, d, p, v in ev:
        m = int((min(d, .3) + .03) * SR); u = np.arange(m) / SR; f = 440 * 2 ** ((p - 69) / 12); y = (np.sin(2 * np.pi * f * u) + .10 * np.sin(2 * np.pi * 2 * f * u) + .05 * np.sin(2 * np.pi * 3 * f * u)) * np.minimum(1, u / .002) * np.clip((min(d, .3) + .01 - u) / .012, 0, 1) * (v / 127) ** 1.1
        s = int(t * SR); e = min(m, len(o) - s); (e > 0) and np.add(o[s:s + e], y[:e].astype(np.float32), out=o[s:s + e])
    x = np.stack([o[:n], o[:n]], 1); return x * .5 / (np.abs(x).max() + 1e-9)
def shutter(ev, dur, seed=19):
    """カメラのシャッター「カシャ」。鏡がはね上がる音・幕が走る音・もどる音の3つを、計算で作る。高さ: 60 ふつう・62 少し高い（べつのカメラ）・57 重い・72 連写のように短い。見本帳には、まだ入れていない（曲「スキャンダル」で使う）"""
    n = int(dur * SR); o = np.zeros((n + SR, 2), np.float32); R = np.random.default_rng(seed)
    for t, d, p, v in ev:
        q = v / 127; k = 2 ** ((p - 60) / 12); short = p >= 70; k = 1.12 if short else k; m = int(.2 * SR); u = np.arange(m) / SR; y = np.zeros((m, 2), np.float32)
        for at, g, f0, tau, bw in ((0, .85, 1450, .0045, 1.0), (.016 / k, .38, 3200, .010, 1.3), (.052 / k, 1.0, 1150, .0055, 1.0), (.060 / k, .42, 2500, .015, 1.2)) if not short else ((0, .8, 1700, .0035, 1.0), (.024, 1.0, 1350, .0045, 1.0), (.029, .34, 3000, .008, 1.2)):
            w = np.maximum(u - at, 0); on = (u >= at); e = np.exp(-w / tau) * np.minimum(1, w / .0003 + .02) * on; z = R.standard_normal((m, 2)).astype(np.float32); z = eq(z, hpf(f0 * k * .6), pk(f0 * k, 9, .9), lpf(min(15000, f0 * k * 4.2 * bw))); z /= np.abs(z).max() + 1e-9; y += (z * e[:, None] * g).astype(np.float32)
            y += (on * g * .28 * np.exp(-w / (tau * 1.6)) * np.sin(2 * np.pi * f0 * k * .74 * w))[:, None].astype(np.float32)
        y += (np.exp(-u / .012) * np.sin(2 * np.pi * 190 * k * u) * .22)[:, None].astype(np.float32); y = np.tanh(y * 1.5) * q ** 1.15; a = R.uniform(-.25, .25); y *= np.array([np.cos((a + 1) * np.pi / 4), np.sin((a + 1) * np.pi / 4)], np.float32) * 1.4142
        s = int(t * SR); e = min(m, len(o) - s); (e > 0) and np.add(o[s:s + e], y[:e], out=o[s:s + e])
    x = o[:n]; return x * .5 / (np.abs(x).max() + 1e-9)
def firework(ev, dur, seed=20):
    """花火。すべて計算の音。高さ: 36＝大きな1発「ドーン」・41＝遠くの1発・60＝開いたあとの「パラパラ」。上がっていく「ヒュー」は、作らない（人間の好み）。見本帳には、まだ入れていない（曲「カウントダウン」で使う）"""
    n = int(dur * SR); o = np.zeros((n + 6 * SR, 2), np.float32); R = np.random.default_rng(seed)
    for t, d, p, v in ev:
        q = (v / 127) ** 1.2; s = int(t * SR); pan = R.uniform(-.55, .55); P = np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)], np.float32) * 1.4142
        if p < 50:
            far = p >= 40; m = int((2.6 if not far else 2.2) * SR); u = np.arange(m) / SR; z = R.standard_normal((m, 2)).astype(np.float32)
            y = eq(z, hpf(32), lpf(150 if not far else 110)) * np.exp(-u / .42)[:, None] * 2.6 + eq(z, hpf(150), lpf(1500 if not far else 520)) * np.exp(-u / .17)[:, None] * 2.3 + (0 if far else 1) * eq(z, hpf(1500), lpf(7500)) * np.exp(-u / .030)[:, None] * 1.2      # 腹にひびく低い音・空気の破れる音・はじめの「バッ」
            f = 46 * (1 + 1.4 * np.exp(-u / .03)); y += (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-u / .30) * 1.3)[:, None]; w = np.zeros((m, 2), np.float32)
            for k, (a, g) in enumerate(((.19, .30), (.37, .20), (.61, .13), (.93, .08))): i = int((a + R.uniform(-.02, .02)) * SR); c = k % 2; w[i:, c] += eq(y[:m - i, c:c + 1], lpf(700))[:, 0] * g      # まわりの建物や水面からの、はね返り
            y = np.tanh((y + w) * .8) * P
        else:
            m = int(1.9 * SR); y = np.zeros((m, 2), np.float32); N = 150
            for _ in range(N):
                a = R.exponential(.42) + .02; i = int(a * SR); L = int(R.uniform(.004, .02) * SR)
                if i + L >= m: continue
                c = R.standard_normal(L).astype(np.float32) * np.exp(-np.arange(L) / (L * .22)); g = R.uniform(.15, 1) * np.exp(-a / .9); x = R.uniform(0, 1); y[i:i + L] += c[:, None] * np.array([1 - x, x], np.float32) * g
            y = eq(y, hpf(1600), pk(4200, 3, .7), lpf(10500)) * .8
        e = min(len(y), len(o) - s); (e > 0) and np.add(o[s:s + e], y[:e].astype(np.float32) * q, out=o[s:s + e])
    x = o[:n]; return x * .5 / (np.abs(x).max() + 1e-9)
def crowd(ev, dur, seed=21, src=None):
    """人ごみのざわめき。歌声のステム src（自分たちで作った歌の声）を、こまかく切って、高さと時間をばらばらにして、80人ぶん重ねる。だれの言葉も聞き取れない。ev＝[(秒, 長さ, 高さ（使わない）, 強さ)]"""
    import soundfile as sf; n = int(dur * SR); o = np.zeros((n, 2), np.float32); R = np.random.default_rng(seed); x = sf.read(src, dtype="float32", always_2d=True)[0].mean(1); e = np.convolve(np.abs(x), np.ones(2205) / 2205, "same"); on = np.flatnonzero(e > e.max() * .15); on = on[on < len(x) - SR]
    for t, d, p, v in ev:
        m = int(d * SR); y = np.zeros((m, 2), np.float32)
        for _ in range(int(80 * d / .3)):
            L = int(R.uniform(.12, .34) * SR); k = 2 ** (R.uniform(-9, 2) / 12); i = int(R.choice(on)); g = np.interp(np.arange(L) * k, np.arange(int(L * k) + 2), x[i:i + int(L * k) + 2] if i + int(L * k) + 2 < len(x) else np.zeros(int(L * k) + 2)); g = g * np.hanning(L); a = int(R.uniform(0, max(1, m - L)))
            if a + L > m: continue
            q = R.uniform(0, 1); y[a:a + L] += (g[:, None] * np.array([np.cos(q * np.pi / 2), np.sin(q * np.pi / 2)]) * R.uniform(.3, 1)).astype(np.float32)
        y = eq(y, hpf(220), lpf(3400), pk(700, 2, .8)); y /= np.sqrt((y ** 2).mean()) + 1e-9; f = int(min(1.2, d / 3) * SR); y[:f] *= np.linspace(0, 1, f)[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None]; s = int(t * SR); z = min(m, n - s); (z > 0) and np.add(o[s:s + z], y[:z] * (v / 127) ** 1.2, out=o[s:s + z])
    return o * .3 / (np.abs(o).max() + 1e-9)
