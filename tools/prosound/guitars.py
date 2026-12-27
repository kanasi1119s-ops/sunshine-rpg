#!/usr/bin/env python3
"""プロ音源（ギターいろいろ）: 弦1本ごとに鳴らし、ぜんぶ合わせてからアンプに通す。左右は、べつべつに弾いた2回の演奏
使い方: play({弦の番号: [(秒, 長さ, 高さ, 強さ[, すべらせる半音, 秒])]}, 長さ, "名前") → 左右の音
- ギターに chorus は掛けない。ビブラートも付けない（人間の好み）。チョーキング・すべりこみは、すべらせる半音で書く"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guitar, sampler, synth; from dsp import *; from dsp import plate as _plate; from amp import nam, cab, FS
AK, JD, DD, EG = "adventure-kid/", "jester-dyne/", "darkdays/", "egipt/"
G0 = {"green", "black", "aco"}
def di(S, dur, lib, seed, trans=0, even=.6, dyn=.9, rel=-9, near=1, stop=.05, ghost=-13):
    """弦ごとに弾いて、合わせた直の音（44.1kHz・1本）"""
    o = np.zeros(int(dur * SR) + 2, np.float32)
    for s, N in S.items():
        if not N: continue
        N = sorted(N); 
        if lib in G0:
            y = guitar.string([(n[0], n[1], n[2], n[3], n[4] if len(n) > 4 else 0, n[5] if len(n) > 5 else 0, len(n) > 6 and n[6]) for n in N], dur, lib, seed * 31 + s, rel=rel + 2, trans=trans); y = resample_poly(y, 147, 160).astype(np.float32)
        else:
            M = [n for n in N if len(n) > 6 and n[6]]; K = [n for n in N if not (len(n) > 6 and n[6])]; y = sampler.mono([n[:4] for n in K], dur, lib, "reg", seed * 31 + s, even, dyn, rel, None, near, (37, 88), stop, {i: (n[4], n[5]) for i, n in enumerate(K) if len(n) > 4 and n[4]}, 0, None, settle=.5, lat=-.002) if K else o * 0
            if M: z = guitar.string([(n[0], n[1], max(40, n[2]), n[3], 0, 0, True) for n in M], dur, "green", seed * 31 + s, rel=-60); z = resample_poly(z, 147, 160).astype(np.float32); g = db(y[np.abs(y) > 1e-4]) if (np.abs(y) > 1e-4).any() else -30; h = db(z[np.abs(z) > 1e-4]) if (np.abs(z) > 1e-4).any() else -30; m = min(len(y), len(z)); y = y[:m] + z[:m] * 10 ** ((g - h + ghost) / 20)      # こする音は、別の録音から借りる
        m = min(len(o), len(y)); o[:m] += y[:m]
    return o[:int(dur * SR)]
up = lambda x: resample_poly(x, 160, 147).astype(np.float32); dn = lambda x: resample_poly(x, 147, 160).astype(np.float32)
def one(x, c):
    """1本ぶんの音づくり: 前の EQ → 圧縮 → アンプ → 箱 → 後ろの EQ → 明るさの手本"""
    act = x[np.abs(x) > 1e-4]
    if len(act) < 500: return x
    x = guitar.eq(x, *[F_(a) for a in c.get("pre", [("hpf", 75)])]); x = x * 10 ** ((-26 - db(act)) / 20)
    if c.get("comp"): t, r = c["comp"]; x = comp(x, t, r, 8, 120, 8, 0, rms=2); x = x * 10 ** ((-26 - db(x[np.abs(x) > 1e-4])) / 20)
    if c.get("amp"): y = nam(up(x * c["drive"]), c["amp"]); y = dn(cab(y, c["cab"]) if c.get("cab") else y)
    elif c.get("soft"): d, a = c["soft"]; y = sat(eq(x, pk(700, 3, .6)) * 6, d, 1, asym=a, os_=4) / 6; y = sat(y * 5, d * .6, .8, asym=-a * .5, os_=4) / 5; y = dn(cab(up(y), c["cab"])) if c.get("cab") else y
    elif c.get("fuzz"): y = eq(x, hpf(120), lpf(3500)); y = np.tanh(resample_poly(y, 4, 1) * c["fuzz"] + .25) - np.tanh(.25); y = np.tanh(y * 3); y = resample_poly(y, 1, 4).astype(np.float32); y = dn(cab(up(y), c["cab"]))
    else: y = dn(cab(up(x), c["cab"])) if c.get("cab") else x
    y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]; y = guitar.eq(y, *[F_(a) for a in c.get("post", [])]) if c.get("post") else y
    if c.get("tgt") is not None: y, _ = guitar.fft_eq(y, c["tgt"], lim=c.get("lim", 7))
    return y * 10 ** ((-20 - db(y[np.abs(y) > 1e-4])) / 20)
FN = dict(pk=pk, hs=hs, ls=ls, hpf=hpf, lpf=lpf); F_ = lambda a: FN[a[0]](*a[1:])
# 明るさの手本
TG = dict(clean=[-60, -20, -3, 0, -3, -6.5, -11, -20, -38], jazz=[-60, -13, 0, -1, -6.5, -15, -27, -42, -58], crunch=[-55, -17, -4, -1, -1, -2.5, -4, -11, -32], wall=[-50, -14, -1.8, -1.4, -1.9, -.6, 0, -6.7, -30], lead=[-58, -28, -17, -9, -3, 0, -2, -9, -29], fuzz=[-50, -14, -2, 0, -2, -3, -5, -13, -30], aco=[-60, -8, 0, -2.5, -7, -9.5, -10.5, -15, -26], finger=[-60, -8, 0, -3, -9, -12.5, -14, -20, -33], nylon=[-60, -9, 0, -3, -9.5, -15.5, -23, -33, -48], twang=[-60, -18, -3, 0, -3, -5, -7, -15, -33],
          drop=[-38, -7, -.5, -2.5, -3.5, -1.5, 0, -7, -27], dark=[-36, -6, 0, -3, -6, -3.8, -2.5, -10.5, -33], gloss=[-50, -14, -2.5, -1, -1.5, -1, 0, -6.5, -26], oct=[-60, -30, -14, -4, -1, 0, -2, -9, -29], panic=[-58, -26, -10, -4, -2, 0, -.5, -7, -26], night=[-52, -12, 0, -1.5, -6, -9.5, -13, -22, -38])
CH = {  # 名前: 左右のもとになる演奏 [(ギター, 種, 左右, 音づくり)] と、仕上げ
    "sparkle": dict(takes=[("green", 1, -.35, {}), ("black", 2, .35, {})], tone=dict(pre=[("hpf", 80)], comp=(-24, 3), soft=(.5, .1), cab=AK + "vintage-us-002+" + AK + "misc-001", tgt=TG["clean"]), plate=(1.7, -15)),
    "jazzbox": dict(takes=[("archE", 1, 0, {})], tone=dict(pre=[("hpf", 70)], comp=(-22, 2), soft=(.35, .1), cab=AK + "vintage-us-002", tgt=TG["jazz"]), plate=(1.1, -17)),
    "cutting": dict(takes=[("emily", 1, -.3, {}), ("archE", 4, .3, {})], tone=dict(pre=[("hpf", 120), ("hs", 2500, 3)], comp=(-20, 2), soft=(.4, .08), cab=AK + "misc-004+" + AK + "vintage-us-002", tgt=[-60, -26, -7, -2, 0, -1, -4, -11, -28]), plate=(.7, -19)),
    "britcrunch": dict(takes=[("green", 1, -.6, {}), ("black", 5, .6, dict(cab=AK + "misc-006"))], tone=dict(pre=[("hpf", 80)], amp="marshall-jvm-g2", drive=.05, cab=AK + "vintage-uk-002+" + AK + "vintage-uk-001", post=[("hpf", 75)], tgt=TG["crunch"]), plate=(1.0, -19)),
    "modernwall": dict(takes=[("green", 1, -.9, {}), ("black", 2, .9, dict(cab=JD + "greenback-4x12-02+" + DD + "v30-2x12-edge-1in"))], tone=dict(pre=[("hpf", 85)], amp="marshall-jvm-g2", drive=.2, cab=JD + "greenback-4x12-01+" + DD + "v30-2x12-cone-1in", post=[("hpf", 70)], tgt=TG["wall"]), plate=None),
    "loudriff": dict(takes=[("black", 1, -.9, {}), ("green", 2, .9, dict(cab=JD + "greenback-4x12-05+" + DD + "v30-2x12-edge-1in"))], tone=dict(pre=[("hpf", 95)], amp="darkdays-ss-highgain-di", drive=.1, cab=JD + "greenback-4x12-01+" + DD + "v30-2x12-cone-1in", post=[("hpf", 75)], tgt=[-45, -10, -1.5, -2.5, -4, -2.5, 0, -7, -29]), plate=None),
    "singlead": dict(takes=[("green", 1, 0, {})], tone=dict(pre=[("hpf", 110), ("hs", 2500, 2)], amp="darkdays-ss-highgain-di", drive=.3, cab=JD + "greenback-4x12-01+" + DD + "v30-2x12-cone-1in", tgt=TG["lead"]), plate=(2.2, -13), dly=(.75, -19)),
    "twinlead": dict(takes=[("green", 1, -.45, {}), ("black", 2, .45, {})], split=True, tone=dict(pre=[("hpf", 110)], amp="marshall-jvm-g2", drive=.5, cab=JD + "greenback-4x12-01+" + DD + "v30-2x12-cone-1in", tgt=TG["lead"]), plate=(1.6, -15)),
    "fuzz": dict(takes=[("emily", 1, -.15, {}), ("black", 3, .2, {})], tone=dict(fuzz=38, cab=AK + "modern-uk-002", tgt=TG["fuzz"]), plate=(.8, -20)),
    "slide": dict(takes=[("archE", 1, 0, {})], tone=dict(pre=[("hpf", 90)], comp=(-24, 3), soft=(.6, .1), cab=AK + "vintage-us-001+" + AK + "vintage-us-002", post=[("hpf", 75)], tgt=[-58, -20, -5, -1, 0, -3, -8, -18, -38]), plate=(2.0, -13)),
    "octave": dict(takes=[("archE", 1, 0, {})], tone=dict(pre=[("hpf", 85)], comp=(-24, 3), soft=(.8, .12), cab=AK + "misc-006", tgt=[-60, -18, -2, 0, -4, -9, -17, -29, -47]), plate=(1.2, -16)),
    "ambient": dict(takes=[("green", 1, -.5, {}), ("archE", 2, .5, {})], tone=dict(pre=[("hpf", 100)], comp=(-28, 4), soft=(.3, .05), cab=AK + "misc-001", tgt=[-60, -22, -4, 0, -3, -7, -13, -24, -42]), swell=.5, plate=(5.5, -5), shim=(4.5, -14)),
    "tremolo": dict(takes=[("black", 1, 0, {})], tone=dict(pre=[("hpf", 85)], soft=(.45, .1), cab=AK + "vintage-us-002+" + AK + "misc-004", tgt=TG["twang"]), trem=(None, .55), plate=(1.8, -12)),
    "acostrum": dict(takes=[("aco", 1, -.75, {}), ("aco", 7, .75, {})], tone=dict(pre=[("hpf", 80)], comp=(-22, 2.2), tgt=TG["aco"], lim=12), plate=(.9, -22)),
    "acofinger": dict(takes=[("aco", 1, -.2, {}), ("aco", 9, .35, {})], mix=[0, -7], tone=dict(pre=[("hpf", 75)], comp=(-22, 2), tgt=TG["finger"], lim=12), plate=(1.5, -17)),
    "archtop": dict(takes=[("archA", 1, -.35, {}), ("archA", 5, .35, {})], tone=dict(pre=[("hpf", 90)], comp=(-22, 2), tgt=[-60, -14, -2, 0, -3, -6, -9, -16, -30], lim=8), plate=(.7, -19)),
    "nylon": dict(takes=[("nylon", 1, 0, {})], tone=dict(pre=[("hpf", 70)], comp=(-22, 2), tgt=TG["nylon"], lim=7), plate=(1.4, -16)),
    "twelve": dict(takes=[("aco", 1, -.6, {}), ("aco", 4, .6, {})], twelve=True, tone=dict(pre=[("hpf", 90)], comp=(-22, 2.2), tgt=[-60, -13, -1, -1, -5, -6.5, -7.5, -11, -22], lim=12), plate=(1.6, -16)),
    "blues": dict(takes=[("emily", 1, 0, {})], tone=dict(pre=[("hpf", 95), ("hs", 2000, 5)], amp="marshall-jvm-g2", drive=.16, cab=AK + "vintage-us-002+" + AK + "vintage-us-001", post=[("hpf", 75)], tgt=[-58, -21, -7, -2, 0, -2, -5, -14, -34]), plate=(1.7, -14)),
    "tapping": dict(takes=[("black", 1, -.3, {}), ("green", 2, .3, {})], tone=dict(pre=[("hpf", 110), ("hs", 3000, 3)], comp=(-30, 6), soft=(.45, .08), cab=AK + "misc-003", tgt=[-60, -26, -7, -1, 0, -3, -7, -14, -31]), plate=(1.4, -15)),
    # ラウド系（2026-12-28）。弦を下げたギター用。低い弦のにごりは、アンプの前の hpf で切る
    "dropriff": dict(takes=[("black", 1, -.95, {}), ("green", 2, .95, dict(pre=[("hpf", 100), ("pk", 950, 4, .8), ("lpf", 7000)], amp="highgain-a", drive=.08, cab=JD + "brutal-4x12-04+" + DD + "v30-2x12-edge-1in"))], groups=[(6, 5), (4, 3, 2, 1)], tone=dict(pre=[("hpf", 95), ("pk", 800, 4, .8), ("lpf", 7000)], amp="darkdays-ss-highgain-di", drive=.11, cab=JD + "greenback-4x12-01+" + DD + "v30-2x12-cone-1in", post=[("hpf", 70), ("pk", 420, -2, .9), ("lpf", 9500)], tgt=TG["drop"]), stop=.03, plate=None),
    "darkwall": dict(takes=[("black", 1, -1, {}), ("green", 2, 1, dict(cab=JD + "greenback-4x12-05+" + EG + "412-v30-dyn"))], groups=[(6, 5, 4), (3, 2, 1)], tone=dict(pre=[("hpf", 80), ("pk", 700, 2, .8)], amp="highgain-a", drive=.08, cab=JD + "greenback-4x12-01+" + DD + "v30-2x12-mix-deep", post=[("hpf", 62), ("lpf", 8000)], tgt=TG["dark"]), plate=(2.4, -24)),
    "glosswall": dict(takes=[("green", 1, -.92, {}), ("black", 2, .92, dict(cab=JD + "greenback-4x12-02+" + DD + "v30-2x12-edge-1in"))], groups=[(6, 5, 4), (3, 2, 1)], tone=dict(pre=[("hpf", 95), ("hs", 2500, 2)], amp="marshall-jvm-g2", drive=.1, cab=JD + "greenback-4x12-01+" + DD + "v30-2x12-cone-1in", post=[("hpf", 80)], tgt=TG["gloss"]), plate=(1.2, -23)),
    "octlead": dict(takes=[("green", 1, -.4, {}), ("black", 2, .4, dict(cab=JD + "brutal-4x12-11"))], tone=dict(pre=[("hpf", 150), ("pk", 900, 3, .7)], amp="darkdays-ss-highgain-di", drive=.16, cab=JD + "greenback-4x12-01+" + DD + "v30-2x12-cone-1in", post=[("pk", 4200, -2, .9)], tgt=TG["oct"]), dly=(.75, -15), plate=(2.6, -12)),
    "panic": dict(takes=[("black", 1, -.85, {}), ("green", 2, .85, dict(cab=JD + "brutal-4x12-07"))], tone=dict(pre=[("hpf", 170), ("pk", 1400, 4, .7)], amp="highgain-a", drive=.2, cab=JD + "brutal-4x12-04+" + DD + "v30-2x12-cap-1in", post=[("hpf", 120), ("lpf", 9000)], tgt=TG["panic"]), stop=.02, plate=(.5, -20)),
    "loudclean": dict(takes=[("archE", 1, -.45, {}), ("green", 4, .45, {})], tone=dict(pre=[("hpf", 70), ("hs", 3000, 3)], comp=(-26, 3.5), soft=(.75, .1), cab=AK + "vintage-us-002+" + DD + "v30-2x12-mix-balanced", tgt=TG["night"]), dly=(.75, -13), plate=(4.2, -9), shim=(4.0, -21)),
}
def play(S, dur, name, seed=1, bpm=100, trans=0):
    c = CH[name]; O = np.zeros((int(dur * SR), 2), np.float32); SS = S if c.get("split") else [S] * len(c["takes"])
    for i, (lib, sd, p, ov) in enumerate(c["takes"]):
        T = SS[i]; R = np.random.default_rng(seed * 77 + sd)
        if i: T = {s: [(max(0, n[0] + R.normal(0, .0045)), *n[1:3], float(np.clip(n[3] + R.normal(0, 3), 20, 127)), *n[4:]) for n in N] for s, N in T.items()}      # 2回目の演奏は、少しちがう
        x = di(T, dur, lib, seed + sd, trans, stop=c.get("stop", .05))
        if c.get("twelve"): x = x + di({s: [(n[0] + .006, n[1], n[2] + (12 if s < 4 else 0), n[3] * .86) for n in N] for s, N in T.items()}, dur, lib, seed + sd + 50, trans) * .8      # 12弦: 低い4本は1オクターブ上、高い2本は同じ高さの弦を重ねる
        if c.get("swell"):      # 音量を、弾いたあとからふくらませる
            e = np.zeros(len(x), np.float32); st = sorted({round(n[0], 2) for N in T.values() for n in N}); g = []; [g.append(t) for t in st if not g or t - g[-1] > .35]
            for a, b in zip(g, g[1:] + [dur]): i0, i1 = int(a * SR), int(b * SR); u = np.arange(i1 - i0) / SR; e[i0:i1] = np.minimum(1, u / c["swell"]) ** 1.6 * np.minimum(1, (len(u) - np.arange(len(u))) / (.06 * SR))
            x = x * e[:len(x)]
        if c.get("groups"):      # 弦の組ごとに、別のアンプに通す（1台に全部入れると、弦どうしが混ざってにごる。和音の1音ずつを聞かせたいとき）
            D_ = [di({k: v for k, v in T.items() if k in q}, dur, lib, seed + sd, trans, stop=c.get("stop", .05)) for q in c["groups"]]; lv = [db(d[np.abs(d) > 1e-4]) if (np.abs(d) > 1e-4).sum() > 500 else None for d in D_]; top = max([l for l in lv if l is not None] or [0]); y = sum(one(d, {**c["tone"], **ov}) * 10 ** (max(-9, (l - top) * .6) / 20) for d, l in zip(D_, lv) if l is not None)
        else: y = one(x, {**c["tone"], **ov})
        y = y * 10 ** ((c.get("mix", [0] * 9)[i]) / 20); O += guitar.pan(y, p)[:len(O)]
    if c.get("trem"): r, dp = c["trem"]; r = r or bpm / 60 * 2; t = np.arange(len(O)) / SR; w = .5 - .5 * np.cos(2 * np.pi * r * t); O = O * (1 - dp * w ** .8)[:, None].astype(np.float32)
    if c.get("dly"): O = synth.echo(O, bpm, c["dly"][0], .3, c["dly"][1])
    if c.get("shim"): O = synth.shimmer(O, *c["shim"])
    if c.get("plate"): O = O + _plate(eq(O, hpf(180)), c["plate"][0], 24, 240, 7500, 13) * 10 ** (c["plate"][1] / 20)
    return O * .5 / (np.abs(O).max() + 1e-9)
