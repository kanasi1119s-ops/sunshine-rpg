#!/usr/bin/env python3
"""プロ音源（鍵盤いろいろ）: グランドピアノ4種・アップライト・エレピ・オルガン。録音のものと、計算で作るものがある
使い方: play([(秒, 長さ, 高さ, 強さ)], 長さ, "名前", ped=[(秒, 秒)]) → 左右の音"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sampler, synth, piano; from dsp import *; from dsp import plate as _plate; from kits import match
def E(x, L): return eq(x, *[dict(pk=pk, hs=hs, ls=ls, hpf=hpf, lpf=lpf)[a[0]](*a[1:]) for a in L]) if L else x
def rotary(x, fast, seed=1):
    """回るスピーカー: 高い音のラッパと、低い音の筒が、べつべつの速さで回る。fast は、時間ごとの速さ（0＝ゆっくり、1＝速い）"""
    n = len(x); m = x.mean(1); hi = eq(m, hpf(800), hpf(800)); lo = m - hi; f = np.asarray(fast, np.float64) if not np.isscalar(fast) else np.full(n, float(fast)); o = np.zeros((n, 2), np.float32); k = np.arange(n)
    for s, sl, fa, dep, am, tau in ((hi, .82, 6.7, .00030, .42, .7), (lo, .68, 5.8, .00012, .28, 2.2)):
        a = np.exp(-1 / (tau * SR)); g = lfilter([1 - a], [1, -a], f, zi=[f[0] * a])[0]; ph = 2 * np.pi * np.cumsum(sl + (fa - sl) * g) / SR
        for c in range(2): w = ph + c * np.pi * .55; d = (dep * 1.3 + dep * np.sin(w)) * SR; y = np.interp(k - d, k, s, left=0); o[:, c] += (y * (1 - am * (.5 - .5 * np.cos(w)))).astype(np.float32)
    return o
DEF = dict(eng="poly", lib=None, art="reg", eq=[], comp=None, sat=None, tgt=None, lim=4, plate=None, width=1.0, trem=None, tape=None, drive=None, rel=.09, relart=None, dyn=1.0, even=.7, near=0, edges=None)
STYLE = {
    "grandpop": dict(eng="sal", style="pop", soft=0, plate=(1.5, -20)),
    "grandsoft": dict(eng="sal", style="soft", soft=2, plate=(2.6, -15), eq=[("hs", 4000, -2)]),
    "steinway": dict(lib="steinway", eq=[("hpf", 32), ("pk", 260, -1.5, .9)], plate=(2.4, -15), dyn=1.1, width=.66),
    "c3close": dict(lib="yamahaC3", eq=[("hpf", 60), ("pk", 260, -3, .9), ("pk", 2800, 2.5, .8), ("hs", 7000, 2.5)], comp=(-20, 4, 10, 120, 2), sat=(1.0, .5), plate=(.9, -20), width=1.1),
    "c3room": dict(lib="yamahaC3", art="far", eq=[("hpf", 40), ("pk", 300, -2, .9)], plate=(1.8, -18), width=1.1),
    "felt": dict(lib="knight", edges=[127], dyn=.8, eq=[("hpf", 45), ("pk", 220, 1.5, .8), ("lpf", 3200), ("lpf", 5200)], comp=(-26, 2, 20, 200, 3), plate=(1.8, -15), rel=.16, hiss=-66, width=.8),
    "upright": dict(lib="yupright", eq=[("hpf", 45), ("pk", 300, -2, .9), ("pk", 1800, 1.5, .8)], comp=(-20, 2, 15, 150, 1), plate=(.7, -18), width=.5),
    "lofi": dict(lib="knight", edges=[118], dyn=.8, eq=[("hpf", 80), ("pk", 500, 1.5, .8), ("lpf", 4200)], comp=(-24, 3, 10, 120, 3), tape=dict(wow=.0030, drive=2.0, lp=5200, noise=-58), plate=(1.1, -18), width=.7),
    "cp80": dict(lib="cp80", eq=[("hpf", 60), ("pk", 350, -2.5, .9), ("pk", 2500, 2, .8), ("hs", 6000, 2)], comp=(-20, 3, 12, 140, 2), plate=(1.8, -15), width=1.0),
    "wurli": dict(lib="wurli", eq=[("hpf", 55), ("pk", 250, 1, .8), ("pk", 2000, 1.5, .8)], comp=(-22, 2.5, 12, 150, 2), sat=(1.4, .6), trem=(5.4, .42), plate=(1.1, -18), rel=.07),
    "wurlidrive": dict(lib="wurli", eq=[("hpf", 80), ("pk", 800, 2, .8)], drive=(1.1, "adventure-kid/vintage-us-002+adventure-kid/misc-004"), trem=(6.2, .3), plate=(.8, -19), rel=.06, tgt=[-50, -14, -2, 0, -2.5, -5, -7, -15, -34], lim=5),
    "pianet": dict(lib="pianet", eq=[("hpf", 80), ("pk", 1200, 2, .8), ("hs", 4500, 2)], comp=(-22, 3, 8, 100, 2), sat=(1.2, .5), plate=(.7, -19), rel=.05),
    "rhodes": dict(eng="rhodes", trem=(4.6, .5), plate=(1.5, -17)),
    "rockorgan": dict(eng="organ", drive_=2.6, plate=(1.0, -20)),
    "softorgan": dict(eng="organ", soft=True, drive_=.8, plate=(2.0, -15)),
    "transistor": dict(eng="cave", eq=[("hpf", 90), ("pk", 1500, 1.5, .8), ("hs", 5000, 1.5)], comp=(-20, 2.5, 10, 120, 1), sat=(1.5, .6), plate=(.9, -17)),
    "dream": dict(eng="dream", plate=(4.5, -11)),
    "koto": dict(lib="tranh", eq=[("hpf", 95), ("pk", 330, -1.5, .9), ("pk", 2600, 1.5, .8), ("hs", 7500, 1.5)], comp=(-20, 2.5, 8, 130, 2), plate=(1.7, -16), width=1.1, rel=.45, near=1),      # 弦は、つぎの音が鳴っても、しばらく鳴りつづける
}
def _rhodes(ev, dur):
    """金属の棒をたたいて、電気で拾うエレピ（計算）: まるい芯＋たたいた瞬間の鈴のような音。強く弾くと、少しゴリッとする"""
    body = dict(o1=dict(wt="sine", lev=.8, phr=0), o2=dict(wt="sine", lev=0, phr=0), fm=.16, fmEnv=1.15, fmVel=.95, fmKey=.35, menv=(.001, 0, .55, .12, .2), filt=0, amp=(.0015, 0, 1.9, .0, .09), velAmp=.85, drift=.6, o3=dict(wt="sine", lev=.10, semi=12, phr=0)); tine = dict(o1=dict(wt="sine", lev=.32, semi=0, phr=0), o2=dict(wt="sine", lev=0, semi=45.6, phr=0), fm=0, fmEnv=1.0, fmVel=.9, fmKey=.6, menv=(.0005, 0, .06, 0, .05), filt=0, amp=(.0008, 0, .35, 0, .06), velAmp=.95, drift=0)
    x = synth.raw(body, ev, dur, 3) + synth.raw(tine, ev, dur, 4) * .8; y = x / (np.sqrt((x ** 2).mean()) + 1e-9) * .1; y = sat(y * 2.2, 1.1, .85, asym=.35, os_=4) / 2.2; return eq(y, hpf(45), pk(180, 1.5, .8), pk(700, -1.5, .8), pk(2600, 2, .8), lpf(9000))
def _organ(ev, dur, st):
    """パイプの長さを混ぜるオルガン（計算）: 倍音を足し算し、押した瞬間の「コッ」と、3倍音の打つ音を足す"""
    soft = st.get("soft"); wt = dict(wt="organ", pos=.0 if soft else .5, lev=.5, phr=1); a = synth.raw(dict(o1=wt, o2=dict(wt="sine", lev=.12 if soft else .22, semi=-12, phr=1), filt=0, amp=(.004, 0, 9, 1, .02), velAmp=.12, drift=.8), ev, dur, 3); p = synth.raw(dict(o1=dict(wt="sine", lev=.32, semi=19.02, phr=0), filt=0, amp=(.001, 0, .16, 0, .03), velAmp=.2, drift=0), ev, dur, 4); k = synth.raw(dict(noise=.4, noiseHp=1500, filt=1, cut=5000, amp=(.0003, 0, .003, 0, .003), velAmp=.3), ev, dur, 5); x = a + (0 if soft else p) + k * (.05 if soft else .12); x = synth.norm(x, -20); d = st["drive_"]; x = sat(x * 3, d, .9, asym=.08, os_=4) / 3; x = eq(x, hpf(45), pk(300, -1.5, .8), lpf(6500 if soft else 7500)); n = len(x); t = np.arange(n) / SR; f = st.get("fast"); return rotary(x, np.where(t > f, 1.0, 0.0) if f else (0.0 if soft else 1.0))
def play(ev, dur, name, ped=(), seed=1, fast=None):
    st = {**DEF, **STYLE[name]}; g = st["eng"]
    if g == "sal": x = piano.render(ev, dur, seed, ped, soft=st["soft"]); x = piano.tone(x, st["style"])
    elif g == "rhodes": x = _rhodes([(t, d + sum(max(0, b - (t + d)) for a, b in ped if a <= t + d < b), p, v) for t, d, p, v in ev], dur)
    elif g == "organ": x = _organ(ev, dur, {**st, "fast": fast})
    elif g == "cave": lo = [e for e in ev if e[2] < 48]; hi = [(t, d, max(e2, 43), 100) for t, d, e2, v in ev if e2 >= 48]; x = sampler.poly(hi, dur, "caveman", "all_all_all", seed, 0, .9, rel=.012) + (sampler.poly([(t, d, max(24, min(42, p)), 100) for t, d, p, v in lo], dur, "caveman", "bass_all", seed, 0, .9, rel=.02) if lo else 0); x = np.repeat(x, 2, 1) if x.shape[1] == 1 else x; w = np.arange(len(x)) / SR; x = x * (1 - .16 * (.5 - .5 * np.cos(2 * np.pi * 6.1 * w)))[:, None].astype(np.float32)
    elif g == "dream":
        x = piano.tone(piano.render(ev, dur, seed, ped, soft=3), "soft"); top = [(t, d * 1.6 + .4, p, v * .8) for t, d, p, v in ev if p >= 55]; pad = synth.raw(dict(o1=dict(wt="round", pos=.3, lev=.35, uni=5, det=9, spr=1), o2=dict(wt="sine", lev=.25, semi=12), filt=1, cut=1500, cKey=.3, amp=(.35, 0, 3, .8, .9), velAmp=.3), top, dur, 7); x = synth.norm(x, -20) + synth.norm(pad, -31); x = synth.shimmer(x, 4.5, -15)
    else: x = sampler.poly(ev, dur, st["lib"], st["art"], seed, st["dyn"], st["even"], ped, st["rel"], st["relart"], near=st["near"], edges=st["edges"], width=st["width"]); x = np.repeat(x, 2, 1) if x.shape[1] == 1 else x
    if db(x) < -100: return x
    x = synth.norm(x, -20); x = E(x, st["eq"])
    if st["drive"]:
        from amp import cab; d, c = st["drive"]; m = x.mean(1); y = sat(m * 6, d, 1, asym=.15, os_=4) / 6; y = resample_poly(cab(resample_poly(y, 160, 147).astype(np.float32), c), 147, 160).astype(np.float32)[:len(m)]; y = np.pad(y, (0, len(m) - len(y))); x = synth.norm(np.stack([y, y], 1), -20)
    if st["comp"]: a = st["comp"]; x = comp(x, a[0], a[1], a[2], a[3], 8, a[4], rms=4, hp=80)
    if st["sat"]: x = sat(x / .3, *st["sat"]) * .3
    if st["tape"]: x = synth.tape(x, **st["tape"])
    if st["tgt"]: x, _ = match(x, st["tgt"], st["lim"])
    if st["trem"]: r, dp = st["trem"]; t = np.arange(len(x)) / SR; w = np.sin(2 * np.pi * r * t); x = x * np.stack([1 - dp * (.5 + .5 * w), 1 - dp * (.5 - .5 * w)], 1).astype(np.float32) if g == "rhodes" else x * (1 - dp * (.5 + .5 * w))[:, None].astype(np.float32)
    if st["plate"]: x = x + _plate(eq(x, hpf(160)), st["plate"][0], 22, 220, 8000, 17) * 10 ** (st["plate"][1] / 20)
    return x * .5 / (np.abs(x).max() + 1e-9)
