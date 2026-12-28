#!/usr/bin/env python3
"""プロ音源（ベースいろいろ）: 本物のベースの録音を、曲調ごとの音に仕上げる。シンセのベースもここ
使い方: play([(秒, 長さ, 高さ, 強さ)], 長さ, "名前") → 左右の音"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sampler, synth; from dsp import *; from dsp import plate as _plate; from kits import match, E as _E
# 高さごとの量の手本（30-60, 60-120, 120-250, 250-500, 500-1k, 1-2k, 2-4k, 4-8k, 8-16k）
TB = dict(finger=[-4, 0, -3, -8, -14, -19, -25, -33, -46], bright=[-4, 0, -3, -7, -11, -14, -17, -23, -36], loud=[-5, 0, -3.5, -7, -10, -11, -14, -22, -36], flat=[-3, 0, -2.5, -9, -17, -26, -35, -45, -56], mute=[-4, 0, -3, -9, -15, -20, -26, -34, -46], upright=[-5, 0, -1.5, -6, -12, -18, -24, -31, -42], pick=[-5, 0, -3, -8, -12, -15, -19, -27, -40])
DEF = dict(lib="growly", art="reg", dyn=.8, even=.85, rel=-9, edges=None, near=1, rng=(23, 64), stop=.045, short=None, c1=(-20, 2.2, 20, 140, 2), lowc=True, amp=None, ampmix=.4, cab=None, split=300, fuse=None, lat=.002, eq=[], c2=None, tgt="finger", lim=4.5, room=None, vib=None, mwah=None)
def tone(x, st):
    x = eq(x, hpf(30)); x = x * 10 ** ((-20 - db(x[np.abs(x) > 1e-4])) / 20); a = st["c1"]
    if a: x = comp(x, a[0], a[1], a[2], a[3], 8, a[4], rms=2)
    if st["lowc"]: lo = eq(x, lpf(190), lpf(190)); hi = x - lo; lo = comp(lo, -24, 2.5, 25, 180, 8, 1.5, rms=8); x = lo + hi
    if st["amp"]:      # アンプ: 300Hz より上だけを歪ませて、もとの音にまぜる（低い所まで歪ませると、にごって点も下がる。2026-12-27 にくらべた）
        kind, g, *o = st["amp"]; fc = st["split"]; hi = eq(x, hpf(fc), hpf(fc)); lo = x - hi; u4 = lambda q: resample_poly(q, 160, 147).astype(np.float32); d4 = lambda q: resample_poly(q, 147, 160).astype(np.float32)[:len(x)]
        if kind == "nam": import amp; y = d4(amp.nam(u4(x * 10 ** (g / 20)), "bass-preamp"))
        elif kind == "hg": import amp; y = d4(amp.cab(amp.nam(u4(eq(x, hpf(130), pk(850, 4, .7)) * g), o[0]), o[1]))      # ラウド用: 上の帯だけを、ギターの深いアンプと箱へ
        elif kind == "fuzz": u = resample_poly(eq(x, hpf(80), lpf(2800)) * g, 4, 1); z = np.tanh(u + .3) - np.tanh(.3); z = z + .35 * (np.abs(z) - np.abs(z).mean()); y = eq(resample_poly(np.tanh(z * 2.5), 1, 4).astype(np.float32)[:len(x)], lpf(st["cab"] or 4200), lpf(6500))
        else: y = eq(sat(eq(x, hpf(200), pk(900, 4, .7)) * 3, g, 1, asym=.1, os_=4), lpf(st["cab"] or 4500))
        y = eq(y, hpf(fc), hpf(fc)); y = np.pad(y, (0, len(x) - len(y))) * 10 ** ((db(hi) - db(y)) / 20); m = st["ampmix"]; x = lo + hi * (1 - m) + y * m
    x = _E(x, st["eq"]); a = st["c2"]
    if a: x = comp(x, a[0], a[1], a[2], a[3], 6, a[4], rms=1, hp=60)
    y, d = match(np.stack([x, x], 1), TB[st["tgt"]] if isinstance(st["tgt"], str) else st["tgt"], st["lim"])
    if st["room"]: sec, lv = st["room"]; y = y + _plate(eq(y, hpf(110)), sec, 8, 130, 6500, 31) * 10 ** (lv / 20)
    return y
STYLE = {
    "jbass": dict(lib="growly", tgt="bright", eq=[("pk", 900, 2, .8), ("pk", 280, -2, 1), ("pk", 2400, 2, .9)]),
    "jbassamp": dict(lib="growly", amp=("soft", 1.6), ampmix=.45, tgt="bright", lim=5, eq=[("pk", 750, 3, .8)]),
    "funkstac": dict(lib="growly", short=.42, tgt="bright", lim=5, c1=(-22, 3, 10, 80, 3), stop=.02, rel=-6, eq=[("pk", 2600, 4, .8), ("pk", 400, -3, .9), ("hs", 5000, 3)]),
    "flat": dict(lib="swag", lat=.006, tgt="flat", lim=4, eq=[("pk", 110, 2, .8), ("pk", 600, 1.5, .9)], stop=.06),
    "flatpick": dict(lib="linguine", tgt="pick", lim=4.5, amp=("soft", 1.2), ampmix=.3, eq=[("pk", 1400, 2.5, .8)]),
    "mutepick": dict(lib="tagliatelle", tgt="mute", lim=4.5, rel=-60, eq=[("pk", 900, 2, .9)], stop=.03),
    "six": dict(lib="spaghetti", rng=(25, 73), tgt=[-22, -6, 0, -3, -8, -12, -16, -22, -34], lim=5, rel=-60, lowc=False, eq=[("hpf", 60), ("pk", 1800, 2.5, .8)], room=(1.6, -17), stop=.12, amp=("soft", .9), ampmix=.3),
    "neck": dict(lib="fetuccine", tgt="finger", lim=4, rel=-60, eq=[("pk", 130, 1.5, .8), ("pk", 700, 1.5, .8)], stop=.06),
    "deep": dict(lib="fashion", tgt=[-1.5, 0, -3.5, -10, -17, -23, -30, -40, -52], lim=5, eq=[("pk", 70, 2, .8), ("lpf", 3800)], stop=.05),
    "hollow": dict(lib="biglittle", tgt=[-5, 0, -1.5, -6, -11, -16, -22, -30, -42], lim=7, rel=-60, amp=("soft", 1.4), ampmix=.5, eq=[("pk", 180, 1.5, .8), ("hs", 900, 8)], room=(.6, -21), stop=.07, dyn=1.0),
    "fretless": dict(lib="fetuccine", tgt=[-4, 0, -1.5, -5, -10, -17, -26, -36, -48], lim=5, rel=-60, stop=.07, lat=.006, dyn=.7, vib=(.30, 5.1, 13, .55), mwah=(430, 920, .26), c1=(-22, 2.6, 25, 160, 2.5), eq=[("pk", 130, 1, .8), ("hs", 2600, -3)], room=(1.0, -22)),
    "loud": dict(lib="babyblue", rng=(23, 63), rel=-60, amp=("nam", 5), ampmix=.7, tgt="loud", lim=6, c1=(-22, 3, 12, 100, 3), eq=[("pk", 260, -2, .9), ("pk", 2600, 2, .8)], stop=.02),
    "upright": dict(lib="meat", lat=.006, rng=(21, 60), rel=-60, dyn=1.0, even=.75, c1=(-22, 2.2, 25, 160, 2.5), lowc=True, c2=None, tgt="upright", lim=4, eq=[("hpf", 38), ("pk", 100, 1.5, .8), ("pk", 900, 2, .8)], room=(.7, -20), stop=.09),
    "upsoft": dict(lib="meat", rng=(21, 60), rel=-60, dyn=.9, even=.75, edges=[88, 126, 127], c1=(-24, 2, 30, 180, 3), c2=None, lat=.006, tgt=[-5, 0, -1, -7, -15, -24, -34, -44, -55], lim=5, eq=[("hpf", 38), ("lpf", 3800)], room=(1.1, -17), stop=.13),
    "upold": dict(lib="rubner", lat=.006, rng=(24, 57), rel=-60, dyn=1.0, even=.75, c1=(-22, 3, 15, 130, 3), c2=(-20, 2, 10, 120, 1), tgt=[-9, -1.5, 0, -4.5, -10, -15, -20, -27, -38], lim=4.5, eq=[("hpf", 42), ("pk", 1200, 2, .8)], room=(.5, -18), stop=.08),
    # ラウド系（2026-12-28）: 低い所はきれいなまま、上だけを深く歪ませる。いちばん低い弦（シ・ラ）まで使える
    "dropgrit": dict(lib="babyblue", rng=(21, 60), rel=-60, stop=.025, c1=(-24, 4, 8, 90, 4), amp=("hg", .3, "marshall-jvm-g4", "egipt/412-v30-dyn"), split=260, ampmix=.7, eq=[("pk", 330, -4, 1), ("pk", 1200, 2, .8)], tgt=[-2.5, 0, -4, -8, -9.5, -10.5, -13, -23, -39], lim=8),
    "clank": dict(lib="growly", rel=-14, stop=.02, c1=(-24, 4, 5, 70, 4), amp=("nam", 4), ampmix=.35, eq=[("pk", 300, -4, .9), ("pk", 750, -2, 1.2), ("pk", 1800, 4, .8), ("pk", 3400, 5, .9), ("hs", 6000, 2)], tgt=[-5, 0, -4, -8, -11, -10, -10, -18, -31], lim=9),
    "fuzzbass": dict(lib="babyblue", rng=(21, 60), rel=-60, stop=.03, c1=(-22, 3, 12, 110, 3), amp=("fuzz", 14), split=300, ampmix=.6, tgt=[-4, 0, -2.5, -6, -9.5, -12.5, -16, -25, -40], lim=8),
    "fusebass": dict(lib="babyblue", rng=(23, 60), rel=-60, stop=.02, c1=(-24, 4, 8, 80, 4), amp=("nam", 5), ampmix=.6, fuse=-3, tgt=[-2.5, 0, -3.5, -7, -9.5, -11, -14.5, -22, -34], lim=8),
}
W = synth
def _syn(ev, dur, name):
    """シンセのベース。戻り値は左右"""
    S = lambda p, **k: W.raw(p, ev, dur, 3, **k)
    if name == "sub":
        x = S(dict(o1=dict(wt="sine", lev=.85, phr=0), o2=dict(wt="round", pos=.55, lev=.3, phr=0), filt=1, cut=1400, cKey=.5, cEnv=1, fenv=(.004, .02, .25, .3, .1), amp=(.006, .02, 3, .75, .07), glide=.07, velAmp=.35, drift=0), mono=True); x = sat(x / .4, 2.2, .85, asym=.15) * .4; x = W.monolow(eq(x, hpf(26)), 400)
    elif name == "b808":
        x = S(dict(o1=dict(wt="sine", lev=1, phr=0), filt=0, amp=(.002, .06, 1.1, 0, .09), pEnv=22, menv=(.0008, 0, .028, 0, .1), glide=.09, velAmp=.3, drift=0), mono=True); x = sat(x / .4, 3.2, .85, asym=.12, os_=4) * .4; n = W.raw(dict(o1=dict(wt="sine", lev=0), noise=.5, noiseHp=2500, filt=1, cut=7000, amp=(.0005, 0, .012, 0, .01)), ev, dur, 5); x = W.monolow(eq(x, hpf(25), lpf(5500)), 500) + n * .12
    elif name == "reese":
        x = S(dict(o1=dict(wt="saw", lev=.45, uni=3, det=16, spr=.7), o2=dict(wt="saw", lev=.35, uni=2, det=22, spr=.9, cent=7), o3=dict(wt="sine", lev=.55, phr=0), filt=2, cut=760, res=.22, cEnv=1.1, fenv=(.12, .05, .5, .45, .1), cLfo=1.1, lfoR=.37, lfoS=0, drive=1.2, amp=(.004, 0, 1, .95, .05), glide=.05, velAmp=.3), mono=True); x = sat(x / .4, 1.6, .7) * .4; x = W.monolow(x, 160)
    elif name == "fmbass":
        x = S(dict(o1=dict(wt="sine", lev=.8, phr=0), o2=dict(wt="sine", lev=0, semi=12, phr=0), o3=dict(wt="sine", lev=.35, semi=0, phr=0), fm=.35, fmEnv=3.4, fmVel=.6, menv=(.001, 0, .07, .05, .05), filt=1, cut=5200, amp=(.002, .02, .32, .35, .045), velAmp=.45, drift=0)); x = sat(x / .4, 1.7, .7) * .4; x = W.monolow(W.verb(x, .5, -24, lo=500), 250)
    elif name == "analog":
        x = S(dict(o1=dict(wt="saw", lev=.55, uni=2, det=7, spr=.35), o2=dict(wt="pulse", pos=.25, lev=.35, cent=-6), o3=dict(wt="sine", lev=.5, semi=0, phr=0), filt=2, cut=240, res=.34, cEnv=3.3, cVel=1.6, fenv=(.002, .01, .13, .08, .08), drive=1.4, amp=(.002, .01, .4, .6, .05), velAmp=.45)); x = sat(x / .4, 1.6, .7) * .4; x = W.monolow(x, 200)
    elif name == "growl":
        x = S(dict(o1=dict(wt="growl", lev=.55, pos=.1, posLfo=.32, posEnv=.35, uni=3, det=9, spr=.6), o2=dict(wt="saw", lev=.16, uni=2, det=18, spr=.9, semi=12), o3=dict(wt="sine", lev=.6, phr=0), filt=1, cut=2600, res=.3, cLfo=1.1, lfoR=4.6, lfoS=0, lfoGlob=0, menv=(.03, 0, .35, .25, .1), drive=1.8, amp=(.004, .02, .8, .8, .06), glide=.06, velAmp=.3), mono=True); x = W.ott(sat(x / .4, 2.4, .8, os_=4) * .4, .4); x = W.monolow(x, 170)
    elif name == "warp":      # 今のガラージの低音: 口をあけるように明るくなって、すぐ閉じる。はじめに、少し上から落ちて入る（2026-12-29）
        x = S(dict(o1=dict(wt="growl", lev=.42, pos=.18, posEnv=.45, uni=2, det=7, spr=.45), o2=dict(wt="pulse", pos=.32, lev=.34, uni=2, det=9, spr=.5), o3=dict(wt="sine", lev=.62, phr=0), filt=2, cut=300, res=.42, cEnv=3.5, cVel=1.3, fenv=(.010, .02, .15, .12, .07), pEnv=5, menv=(.001, 0, .032, .22, .08), drive=1.7, amp=(.003, .02, .5, .7, .05), glide=.045, velAmp=.35, drift=0), mono=True); x = sat(x / .4, 2.1, .75, os_=4) * .4; x = W.monolow(x, 190)
    elif name == "donk":      # 短くはじける、木をたたいたような低音（高い所は出さない）
        x = S(dict(o1=dict(wt="sine", lev=.9, phr=0), o2=dict(wt="sine", lev=0, semi=19, phr=0), o3=dict(wt="sine", lev=.4, semi=0, phr=0), fm=.6, fmEnv=4.2, fmVel=.5, pEnv=12, menv=(.0008, 0, .035, 0, .05), filt=1, cut=3600, amp=(.0015, .015, .2, .25, .04), velAmp=.4, drift=0)); x = sat(x / .4, 2.0, .75, os_=4) * .4; x = W.monolow(x, 260)
    y, d = match(W.norm(x, -20), {"warp": [-2, 0, -2.5, -6, -10, -12.5, -17, -26, -40], "donk": [-1.5, 0, -2.5, -8, -15, -20, -26, -34, -46], "sub": [-1, 0, -5, -14, -23, -31, -40, -52, -64], "b808": [0, -.5, -5, -12, -20, -28, -34, -40, -50], "reese": [-1, 0, -3, -7, -11, -15, -21, -30, -42], "fmbass": [-2, 0, -3, -8, -13, -18, -23, -31, -42], "analog": [-3, 0, -3, -7, -12, -16, -20, -27, -38], "growl": [-1, 0, -3, -6, -10, -13, -16, -21, -30]}[name], 4); return y
SYN = ("sub", "b808", "reese", "fmbass", "analog", "growl", "warp", "donk")
def slides(ev):
    """フレットレスの、音のつなぎ方: つながった音は、前の高さから すべって入る（遠いほど、近くまで先に動いてから）。間のあいた長い音は、ほんの少し下から"""
    ev = sorted(ev); o = {}
    for i, (t, d, p, v) in enumerate(ev):
        if i and t - (ev[i - 1][0] + ev[i - 1][1]) < .07 and 0 < abs(p - ev[i - 1][2]) <= 12: k = p - ev[i - 1][2]; o[i] = (float(np.clip(k, -2.4, 2.4)) * .92, .055 + .006 * min(7, abs(k)))
        elif d > .7: o[i] = (.45, .07)
    return o
def mwah(x, ev, f0, f1, sec):
    """弦が指板をこする「ムワッ」: 1音ごとに、口をあけるように、ひびきの山が f0 から f1 へ動く"""
    c = np.zeros(len(x), np.float32); E_ = sorted(ev)
    for i, (t, d, p, v) in enumerate(E_): a = int(t * SR); b = min(len(x), int((E_[i + 1][0] if i + 1 < len(E_) else t + d + 1) * SR)); k = np.arange(max(0, b - a)) / SR; c[a:b] = np.minimum(1, k / sec) ** .7 * np.minimum(1, .55 + d)
    bp = lambda f, q: sosfilt(np.array([[(al := np.sin(w := 2 * np.pi * f / SR) / (2 * q)) / (1 + al), 0, -al / (1 + al), 1, -2 * np.cos(w) / (1 + al), (1 - al) / (1 + al)]]), x).astype(np.float32)
    return x + bp(f0, 1.6) * (1 - c) * .5 + bp((f0 * f1) ** .5, 1.8) * (4 * c * (1 - c)) * 1.0 + bp(f1, 2.2) * c * 1.7
def fuse(x, ev, dur, st):
    """同じ音を弾くシンセを、180Hz より上に重ねる（1本の楽器に聞こえるように、大きさをベースの上の帯にそろえる）"""
    z = W.raw(dict(o1=dict(wt="saw", lev=.5, uni=5, det=13, spr=.9), o2=dict(wt="pulse", pos=.3, lev=.3, uni=2, det=8, spr=.6), filt=2, cut=1500, res=.18, cKey=.2, cEnv=1.6, cVel=.8, fenv=(.002, .01, .18, .35, .06), drive=1.2, amp=(.002, .01, .5, .75, .03), velAmp=.35), ev, dur, 5); z = eq(sat(z / .4, 2.0, .8, os_=4) * .4, hpf(180), hpf(180)); h = eq(x, hpf(180), hpf(180)); a = lambda q: db(q[np.abs(q).max(1) > 1e-4]); y = x + z[:len(x)] * 10 ** ((a(h) - a(z) + st["fuse"]) / 20); return match(y, st["tgt"], st["lim"])[0]
def play(ev, dur, name, seed=1, glide=None):
    if name in SYN: x = _syn(ev, dur, name)
    else: st = {**DEF, **STYLE[name]}; glide = slides(ev) if name == "fretless" and glide is None else glide; x = sampler.mono(ev, dur, st["lib"], st["art"], seed, st["even"], st["dyn"], st["rel"], st["edges"], st["near"], st["rng"], st["stop"], glide, 0, st["short"], lat=st["lat"], vib=st["vib"]); x = mwah(transient(x, -5, 2), ev, *st["mwah"]) if st["mwah"] else x; x = fuse(tone(x, st), ev, dur, st) if st["fuse"] is not None else tone(x, st)
    return x * .5 / (np.abs(x).max() + 1e-9)
