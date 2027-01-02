#!/usr/bin/env python3
"""ギターアンプを通したシンセ（2027-01-02。U18-13「Priceless」で作った）: 計算で作ったのこぎりの音を、歪みの壁と同じアンプと箱（NAM・CC0 の録音）に通す。ギターの代わりに、シンセで「ジャッ、ジャッ」と押す曲に
使い方: play([(秒, 長さ, 高さ, 強さ)], 長さ, "saw"|"lead"|"bass", 種) → 左右の音。songkit では s.use("rf", "ampsaw") / "amplead" / "ampbass"
  saw   根音・5度・オクターブ（和音の3度は入れない。歪ませると、にごる）。左右で、ゆらぎのちがう2つを、別のアンプへ
  lead  1音ずつ。つなげて書いた音は、すべって動く（跳ぶ音に）
  bass  1音ずつ。180Hz より下はそのまま、上だけをアンプへ（低い所まで歪ませると、にごる）"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import synth as W, guitar as Gt; from dsp import *
SAW = dict(o1=dict(wt="saw", lev=.5, uni=3, det=8, spr=0), o2=dict(wt="pulse", pos=.25, lev=.32, cent=5), o3=dict(wt="saw", lev=.2, semi=12, cent=-4), filt=2, cut=2400, res=.15, cKey=.3, cEnv=1.6, fenv=(.001, 0, .14, .35, .06), amp=(.002, 0, .9, .85, .035), velAmp=.35, drift=2.0)
LEAD = {**SAW, "o3": dict(wt="square", lev=.22, semi=-12), "cut": 2800, "glide": .030, "amp": (.002, 0, 1.2, .85, .05)}
BASS = dict(o1=dict(wt="saw", lev=.5, uni=1), o2=dict(wt="pulse", pos=.3, lev=.34, cent=6), o3=dict(wt="sine", lev=.5, phr=0), filt=2, cut=520, res=.28, cKey=.25, cEnv=2.3, cVel=1.0, fenv=(.001, 0, .16, .22, .06), amp=(.002, 0, 1.2, .85, .03), velAmp=.35, glide=.022, drift=1.0)
T_SAW = [-40, -12, -4, -3, -1.5, 0, -3, -10, -30]; T_LEAD = [-50, -24, -9, -3, 0, -1, -4, -11, -30]; T_BASS = [-2, 0, -3, -7, -10, -12, -16, -24, -40]
_up = lambda x: resample_poly(x, 160, 147).astype(np.float32)
def _fit(y, n): return np.pad(y, (0, max(0, n - len(y))))[:n]
def _amp(x, name, drive, tgt, n):
    """音のある所だけをアンプへ通す（長い曲で、休みの間まで計算しない）"""
    o = np.zeros(n, np.float32); on = np.flatnonzero(np.abs(x) > 1e-5); g = None
    if not len(on): return o
    cut = np.flatnonzero(np.diff(on) > SR); S = [(a, b) for a, b in zip(np.r_[on[0], on[cut + 1]], np.r_[on[cut], on[-1]])]; z = np.concatenate([np.pad(x[a:b + 1], (200, 6000)) for a, b in S]); y = _fit(Gt.tone(_up(z), name, drive=drive, tgt=tgt), len(z)); i = 0
    for a, b in S:
        L = b + 1 - a + 6200; p = max(0, a - 200); q = min(n, p + L - (200 - (a - p)) if a < 200 else p + L); w = y[i + (200 - min(200, a)):i + L][:q - p].copy(); f = min(3000, len(w) // 4); w[-f:] *= np.linspace(1, 0, f); o[p:p + len(w)] += w; i += L
    return o
def play(ev, dur, kind="saw", seed=3):
    n = int(dur * SR); ev = [tuple(e[:4]) for e in ev]
    if kind == "bass":
        x = _fit(W.raw(BASS, ev, dur, seed, mono=True).mean(1), n); lo = eq(x, lpf(180), lpf(180)); hi = x - lo; y = _amp(eq(hi, hpf(150)), "openL", .09, None, n); k = np.abs(hi) > 1e-4; y = eq(y, hpf(170), lpf(5200)) * 10 ** ((db(hi[k]) - db(y[k])) / 20) if k.any() else y
        from kits import match; z, _ = match(np.stack([lo + hi * .35 + y * .8] * 2, 1), T_BASS, 5); return z * (.5 / (np.abs(z).max() + 1e-9))
    P, T, A = (SAW, T_SAW, ("openL", "openR")) if kind == "saw" else (LEAD, T_LEAD, ("openR", "openL")); mono = kind == "lead"; L, R = (_amp(_fit(W.raw(P, ev, dur, sd, mono=mono).mean(1), n), a, .07, T, n) for sd, a in zip((seed, seed + 5), A))
    w = .8 if kind == "saw" else .35; z = Gt.pan(L, -w) + Gt.pan(R, w); dry = _fit(W.raw(P, ev, dur, seed + 2, mono=mono).mean(1), n); dry = eq(dry / (np.abs(dry).max() + 1e-9) * np.abs(z).max(), hpf(200), lpf(5000)); z = eq(z + dry[:, None] * .5, hpf(80)); return z * (.5 / (np.abs(z).max() + 1e-9))
