#!/usr/bin/env python3
"""プロ音源（電子のドラム）: 計算で作った低い音・雑音に、本物の太鼓の「当たる音」を重ねた、今のドラム。クラップの音は使わない。
使い方: ekits.play([(秒, 楽器, 強さ)], 長さ, "house|trap|future|hybrid|chill|industrial|garage2|club") → 左右の音"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kits; from dsp import *; from dsp import plate as _plate
T = lambda s: np.arange(int(s * SR)) / SR
def tone_drop(sec, f0, drops, amp, hold=.0, dec=.25, ph=0.0):
    """高い所から低い所へ落ちる正弦波。drops=[(はじめの高さHz, 落ちる速さ秒)]。hold のあと、dec の速さで消える"""
    t = T(sec); f = f0 + sum(a * np.exp(-t / d) for a, d in drops); y = np.sin(2 * np.pi * np.cumsum(f) / SR + ph); e = np.where(t < hold, 1, np.exp(-(t - hold) / dec)); y = y * e * amp; y[-400:] *= np.linspace(1, 0, 400); y[:24] *= np.linspace(0, 1, 24); return y.astype(np.float32)
def noise(sec, dec, eqs, amp, R, st=True, att=.0004, hold=0.0):
    t = T(sec); x = R.standard_normal((len(t), 2 if st else 1)).astype(np.float32); x = eq(x, *eqs); e = np.minimum(1, t / att) * np.where(t < hold, 1, np.exp(-(t - hold) / dec)); y = x * e[:, None]; y[-200:] *= np.linspace(1, 0, 200)[:, None]; y = y / (np.abs(y).max() + 1e-9) * amp; return y.astype(np.float32) if st else y[:, 0].astype(np.float32)
_p = {}
def real(kit, inst, tune, sec, dbv, R, c=1.0, o=.4, r=0.0, eqs=None, fade=.02):
    """本物の録音を短く切って重ねる（左右の音で返す）"""
    k = (kit, inst, tune); p = _p.get(k) or _p.setdefault(k, kits.Piece(kit, inst, tune)); y, d = p.pick(dbv, R); n = min(len(y), int(sec * SR)); y = y[:n] * 10 ** (d * .8 / 20); z = y[:, :1] * c + y[:, 1:3] * o + y[:, 3:5] * r; f = min(n, int(fade * SR)); z = z.copy(); z[-f:] *= (np.cos(np.linspace(0, np.pi / 2, f)) ** 2)[:, None]; return eq(z, *eqs) if eqs else z
def mixin(L):
    n = max(len(a) for a in L); o = np.zeros((n, 2), np.float32)
    for a in L: a = a if a.ndim > 1 else a[:, None] * np.ones(2, np.float32); o[:len(a)] += a
    return o
def soft(x, d): return np.tanh(x * d) / np.tanh(d) if d else x
def clang(f0, sec, dec, R, n_=9, bend=.04):
    """鉄の板や、ドラム缶をたたいた音: 倍音のそろわない音を重ねる（高いほど早く消える）"""
    t = T(sec); o = np.zeros((len(t), 2), np.float32)
    for k, r in enumerate((1, 1.483, 1.932, 2.546, 2.63, 3.377, 3.894, 4.721, 5.317, 6.79, 8.15)[:n_]):
        f = f0 * r * (1 + R.normal(0, .004)); g = np.exp(-t / (dec / (1 + .33 * k))) / (1 + .28 * k); w = 2 * np.pi * np.cumsum(f * (1 + bend * np.exp(-t / .012))) / SR; o += np.stack([np.sin(w + k), np.sin(w * 1.0015 + k * 1.7)], 1).astype(np.float32) * g[:, None].astype(np.float32)
    o[:40] *= np.linspace(0, 1, 40)[:, None]; o[-300:] *= np.linspace(1, 0, 300)[:, None]; return o / np.abs(o).max()
def tin(sec, dec, f, R, hp=7000):
    """電子の金属のハット: ずれた四角い波を6つ重ねて、高い所だけ残す"""
    t = np.arange(int(sec * SR * 2)) / (SR * 2); x = sum(np.sign(np.sin(2 * np.pi * f * r * t + R.uniform(0, 6))) for r in (1, 1.342, 1.519, 1.783, 2.09, 2.63)).astype(np.float32); x = resample_poly(x, 1, 2).astype(np.float32); t = np.arange(len(x)) / SR; y = eq(x, hpf(hp), hpf(hp), lpf(14000)) * np.exp(-t / dec); y[-200:] *= np.linspace(1, 0, 200); return y / (np.abs(y).max() + 1e-9)
def hit(name, i, v, R):
    """1打を作る。強さで、明るさと長さが変わる"""
    q = v / 127; g = 10 ** (kits.vol(v, 1.2) / 20); b = .5 + .5 * q; dv = kits.vol(v); N = lambda *a, **k: noise(*a, R=R, **k); up = 10 ** (R.normal(0, .35) / 20); H = i[:3] == "Hat"
    if name == "house":
        if i == "Kick": y = mixin([soft(tone_drop(.42, 47, [(150, .021), (420, .0032)], .95, .055, .115), 1.6), real("mul", "Kick", 2, .02, -2, R, .22 * b, .1, eqs=[hpf(1800)], fade=.012)])
        elif i in ("Snare", "Rim"): y = mixin([tone_drop(.18, 188, [(130, .012)], .42, .01, .05), real("smd", "Snare", 3, .16, dv, R, 0, .55, fade=.08, eqs=[hpf(140)]), N(.26, .075, [hpf(1400), pk(7500, 4, .7)], .34 * b)])
        elif i == "SideStick": y = mixin([real("smd", "SideStick", 4, .1, -3, R, 0, .7, fade=.05), tone_drop(.05, 1650, [(500, .002)], .2, 0, .009)])
        elif i in ("HatOpen", "HatHalf"): y = mixin([real("smd", "HatOpen", 2, .26, -4, R, 0, .5, eqs=[hpf(3500)], fade=.1), N(.26, .085, [hpf(7000), hpf(5000)], .22 * b)])
        elif H: y = mixin([real("smd", "HatTight", 3, .07, dv, R, 0, .5, eqs=[hpf(4500)], fade=.03), N(.06, .014, [hpf(8000), hpf(6000)], .2 * b)])
        else: y = None
    elif name == "trap":
        if i == "Kick": y = mixin([soft(tone_drop(.24, 52, [(190, .016), (900, .0026)], .8, .03, .06), 2.2), real("mul", "Kick", 1, .018, -2, R, .3 * b, .1, eqs=[hpf(1500)], fade=.01)])
        elif i in ("Snare", "Rim"): y = mixin([tone_drop(.14, 215, [(180, .01)], .4, .008, .035), real("frk", "S13", 2, .15, dv, R, .5, .3, fade=.08, eqs=[hpf(170)]), N(.22, .055, [hpf(2000), pk(6500, 5, .8)], .4 * b)])
        elif i == "SideStick": y = mixin([real("drs", "SideStick" if "SideStick" in kits._J.get("drs", {}) else "Rim", 5, .08, -4, R, .5, .3, fade=.04), tone_drop(.04, 1900, [(700, .002)], .22, 0, .008)])
        elif i in ("HatOpen", "HatHalf"): y = mixin([real("drs", "HatOpen", 1, .32, -4, R, .4, .4, eqs=[hpf(4200)], fade=.12), N(.3, .1, [hpf(8000), hpf(6500)], .2 * b)])
        elif H: y = mixin([real("drs", "HatTight", 2, .055, dv, R, .5, .3, eqs=[hpf(5200)], fade=.03), N(.045, .009, [hpf(9000), hpf(7000)], .22 * b)])
        else: y = None
    elif name == "future":
        if i == "Kick": y = mixin([soft(tone_drop(.36, 45, [(165, .024), (600, .003)], .95, .05, .09), 2.0), real("mul", "Kick", 3, .02, -2, R, .26 * b, .1, eqs=[hpf(2000)], fade=.012)])
        elif i in ("Snare", "Rim"): s = mixin([tone_drop(.24, 196, [(150, .014)], .5, .02, .06), real("mul", "Snare", 1, .3, dv, R, .4, .25, .35, fade=.16, eqs=[hpf(130)]), N(.42, .13, [hpf(900), pk(5200, 4, .7), hs(9000, 3)], .42 * b, hold=.02)]); y = soft(s, 1.5) * .8
        elif i == "SideStick": y = real("smd", "SideStick", 6, .1, -3, R, 0, .7, fade=.05)
        elif i in ("HatOpen", "HatHalf"): y = mixin([real("smd", "HatOpen", 3, .3, -4, R, 0, .42, eqs=[hpf(4000)], fade=.14), N(.3, .11, [hpf(8000), hpf(5000)], .2 * b)])
        elif H: y = mixin([real("smd", "HatTight", 5, .06, dv, R, 0, .45, eqs=[hpf(5000)], fade=.03), N(.05, .011, [hpf(8500), hpf(6500)], .2 * b)])
        else: y = None
    elif name == "hybrid":
        if i == "Kick": y = mixin([soft(tone_drop(.4, 44, [(150, .02), (700, .003)], .75, .05, .1), 1.8), real("mul", "Kick", 0, .5, dv, R, .75, .15, .22, eqs=[hpf(55), pk(350, -7, .9), pk(3800, 6, .9)], fade=.2)])
        elif i in ("Snare", "Rim"): y = mixin([tone_drop(.2, 182, [(120, .014)], .35, .015, .06), real("mul", "Snare", -1, .9, dv, R, .7, .3, .4, eqs=[hpf(95), pk(500, -4, 1), pk(5000, 4, .9)], fade=.4), N(.32, .1, [hpf(1300), hs(8000, 3)], .24 * b, hold=.015)])
        elif i in ("HatOpen", "HatHalf"): y = real("mul", "HatOpen", 0, 1.2, dv, R, .4, .5, .15, eqs=[hpf(500)], fade=.3) * .5
        elif H: y = real("mul", "HatTight", 0, .3, dv, R, .5, .4, .1, eqs=[hpf(600)], fade=.1) * .5
        else: y = real("mul", kits.SUB.get(i, i) if i not in ("Tom1", "Tom2", "Tom3", "Tom4", "Crash1", "Crash2", "China", "Ride", "RideBell") else i, 0, 5, dv, R, .6 if i[:3] == "Tom" else 0, .5, .4, eqs=[hpf(60 if i[:3] == "Tom" else 280), pk(420, -4, .9)], fade=.8) * (.9 if i[:3] == "Tom" else .55)
    elif name == "industrial":      # 歪ませた電子の太鼓に、鉄の音と、メタルのドラムの当たりを重ねる
        if i == "Kick": a = mixin([tone_drop(.34, 47, [(200, .015), (900, .0028)], 1, .05, .07), N(.03, .006, [hpf(1200), pk(3600, 5, .8)], .5)]); y = mixin([soft(a, 4.5) * .8, real("cro", "Kick", 0, .25, dv, R, .55, .1, .1, eqs=[hpf(260), pk(4300, 6, .9)], fade=.1)])
        elif i in ("Snare", "Rim"): a = mixin([tone_drop(.22, 176, [(160, .011)], .55, .015, .05), real("cro", "Snare", -1, .5, dv, R, .6, .3, .3, eqs=[hpf(120)], fade=.25), clang(411, .3, .05, R) * .22 * b, N(.26, .06, [hpf(900), pk(3900, 5, .7)], .5 * b, hold=.03)]); y = soft(a, 2.6) * .8
        elif i == "SideStick": y = clang(1180, .16, .035, R) * .6
        elif i in ("HatOpen", "HatHalf"): y = mixin([tin(.42, .16, 540, R) * .5, real("cro", "HatOpen", 1, .45, -4, R, .3, .4, eqs=[hpf(3500)], fade=.2)])
        elif H: y = mixin([tin(.09, .02, 540, R) * .5, real("cro", "HatTight", 1, .08, dv, R, .5, .3, eqs=[hpf(4000)], fade=.03)])
        elif i[:3] == "Tom": f = dict(Tom1=196, Tom2=147, Tom3=110, Tom4=82)[i]; y = soft(mixin([clang(f, .9, .3, R, 7, .1) * .5, tone_drop(.5, f * .5, [(f, .02)], .8, .03, .14), real("cro", i, 0, .5, dv, R, .5, .3, .2, eqs=[hpf(200)], fade=.2)]), 2.0) * .8
        elif i in ("China", "Crash1", "Crash2", "Splash"): y = soft(mixin([real("cro", i, -1, 4, dv, R, 0, .6, .3, eqs=[hpf(300)], fade=1.0), clang(620 if i == "China" else 930, 1.0, .25, R, 11) * .12]), 1.6) * .6; g = 1
        else: y = real("cro", i if i in ("Ride", "RideBell") else "Ride", 0, 3, dv, R, .4, .5, .2, eqs=[hpf(400)], fade=1.0) * .6; g = 1
    elif name == "garage2":      # 今のガラージ（2ステップ）: 短くて芯のあるキック、かわいたリムと細いスネア、細かい金属のハット。2026-12-29
        if i == "Kick": y = mixin([soft(tone_drop(.26, 51, [(175, .0135), (760, .0028)], .95, .028, .072), 1.9), real("mul", "Kick", 2, .016, -2, R, .24 * b, .08, eqs=[hpf(2200)], fade=.01)])
        elif i in ("Snare", "Rim"): y = mixin([tone_drop(.12, 212, [(150, .009)], .46, .008, .034), real("smd", "Snare", 5, .12, dv, R, 0, .6, fade=.06, eqs=[hpf(170), pk(900, -3, 1)]), real("smd", "SideStick", 3, .06, -4, R, 0, .5, fade=.03), N(.17, .042, [hpf(1900), pk(5200, 5, .8)], .36 * b)])
        elif i == "SideStick": y = mixin([real("smd", "SideStick", 6, .07, -3, R, 0, .7, fade=.03), tone_drop(.04, 1850, [(600, .002)], .16, 0, .007)])
        elif i in ("HatOpen", "HatHalf"): y = mixin([tin(.3, .075, 610, R, 7600) * .42, N(.26, .07, [hpf(8200), hpf(6000)], .22 * b)])
        elif i == "HatPedal": y = N(.1, .026, [hpf(5200), hpf(4200), lpf(12500)], .34, att=.011)      # シェイカー
        elif H: y = mixin([tin(.06, .013, 640, R, 8200) * .36, N(.05, .010, [hpf(9000), hpf(7000)], .24 * b), real("smd", "HatTight", 6, .04, dv, R, 0, .22, eqs=[hpf(6000)], fade=.02)])
        else: y = None
    elif name == "club":      # 今のクラブ（ジャージークラブ・速いダンス曲）: 歪ませた長めのキック、短く切ったひびきのスネア。2026-12-29
        if i == "Kick": y = mixin([soft(tone_drop(.34, 49, [(210, .0125), (1100, .0022)], 1.0, .045, .085), 3.4) * .92, real("mul", "Kick", 1, .016, -2, R, .3 * b, .1, eqs=[hpf(2400)], fade=.01)])
        elif i in ("Snare", "Rim"): s = mixin([tone_drop(.16, 226, [(190, .010)], .5, .012, .045), real("mul", "Snare", 3, .22, dv, R, .45, .3, .3, fade=.03, eqs=[hpf(150), pk(600, -3, 1)]), N(.21, .16, [hpf(1300), pk(4800, 5, .7), hs(9000, 2)], .4 * b, hold=.03)]); s = s[:int(.2 * SR)].copy(); s[-900:] *= np.linspace(1, 0, 900)[:, None]; y = soft(s, 1.8) * .8
        elif i == "SideStick": y = mixin([real("drs", "SideStick" if "SideStick" in kits._J.get("drs", {}) else "Rim", 7, .06, -4, R, .5, .3, fade=.03), tone_drop(.035, 2100, [(800, .002)], .2, 0, .007)])
        elif i in ("HatOpen", "HatHalf"): y = mixin([tin(.36, .11, 560, R, 7000) * .5, N(.3, .1, [hpf(7600), hpf(5600)], .2 * b)])
        elif i == "HatPedal": y = N(.09, .022, [hpf(5600), hpf(4600), lpf(13000)], .34, att=.008)
        elif H: y = mixin([tin(.05, .011, 590, R, 8000) * .4, N(.045, .009, [hpf(9000), hpf(7200)], .24 * b)])
        else: y = None
    else:      # chill
        if i == "Kick": y = mixin([soft(tone_drop(.34, 50, [(95, .018), (180, .004)], .85, .03, .085), 1.2), real("gog", "Kick", -1, .12, -8, R, .28, .1, .1, eqs=[hpf(110), lpf(3200)], fade=.06)])
        elif i in ("Snare", "Rim"): y = mixin([tone_drop(.16, 176, [(70, .012)], .3, .01, .045), real("bru", "Snare", 1, .3, dv, R, .5, .4, fade=.15, eqs=[hpf(150), lpf(9000)]), N(.2, .05, [hpf(900), lpf(7000)], .16 * b)])
        elif i == "SideStick": y = real("smd", "SideStick", -1, .14, dv, R, 0, .8, fade=.07, eqs=[lpf(6500)])
        elif i in ("HatOpen", "HatHalf"): y = real("bru", "HatOpen", 0, .5, dv, R, .4, .5, eqs=[hpf(1800), lpf(10500)], fade=.25) * .6
        elif H: y = real("bru", "HatTight", 1, .12, dv, R, .5, .4, eqs=[hpf(2200), lpf(10500)], fade=.05) * .7
        else: y = None
    if y is None:      # シンバル・タムは、本物の録音を明るく
        kk = "drs" if name in ("trap", "chill") else "mul"; y = real(kk, i if i in kits._J.setdefault(kk, kits.json.load(open(f"{kits.D}/{kk}/kit.json"))) else kits.SUB.get(i, "Crash1"), 0, 4, dv, R, .5 if i[:3] == "Tom" else 0, .55, .25, eqs=[hpf(70 if i[:3] == "Tom" else 350), hs(9000, 2)], fade=1.0) * .55; g = 1
    if i in ("Snare", "Rim", "SideStick") or H: g = 10 ** (kits.vol(v, .75) / 20)      # 本物の層は、もう強さが入っている
    return y * (g * up)
BALE = dict(Kick=0, Snare=-3.5, Rim=-3, SideStick=-9, HatTight=-15, HatPedal=-18, HatHalf=-13, HatOpen=-13, Tom1=-4, Tom2=-3.5, Tom3=-3, Tom4=-2.5, Ride=-16, RideBell=-15, Crash1=-11, Crash2=-11, China=-12)
SET = {  # tgt＝明るさの手本、verb＝スネアの響き（秒, dB）、duck＝キックが鳴る間、ほかを少し下げる
    "house": dict(tgt=[-3.5, 0, -9, -17, -22, -19, -18, -14, -14], lim=5, verb=(.7, -17), clip=4, drive=.8, bal={}),
    "trap": dict(tgt=[-1, 0, -9, -17, -21, -17.5, -16.5, -13, -13], lim=5, verb=(.9, -20), clip=5, drive=1.2, bal=dict(HatTight=1)),
    "future": dict(tgt=[-2, 0, -8, -14, -18.5, -16.5, -16, -13, -13.5], lim=5, verb=(1.5, -12), clip=5, drive=1.3, bal=dict(Snare=1)),
    "hybrid": dict(tgt="bright", lim=5, verb=(1.2, -15), clip=5, drive=1.4, bal={}),
    "industrial": dict(tgt=[-2.5, 0, -6.5, -11.5, -15.5, -14, -13.5, -12, -14.5], lim=6, verb=(.8, -15), clip=6, drive=2.4, bal=dict(Snare=.5, Rim=.5, China=1.5, Tom1=1, Tom2=1, Tom3=1, Tom4=1)),
    "garage2": dict(tgt=[-2.5, 0, -8.5, -16, -20.5, -18, -16.5, -12.5, -13], lim=5, verb=(.45, -19), clip=4, drive=1.0, bal=dict(Snare=.5, SideStick=2, HatPedal=2)),
    "club": dict(tgt=[-1.5, 0, -7, -14, -18.5, -16.5, -15.5, -12.5, -13], lim=5, verb=(.6, -17), clip=6, drive=1.7, bal=dict(Snare=1, HatPedal=2)),
    "chill": dict(tgt=[-4, 0, -4.5, -11, -17, -18.5, -20, -20, -24], lim=5, verb=(1.1, -16), clip=2, drive=.8, bal=dict(Kick=-1.5)),
}
_C = {}
def _lv(name):
    if name in _C: return _C[name]
    R = np.random.default_rng(5); o = {}
    for i in BALE:
        y = np.concatenate([np.zeros((400, 2), np.float32), hit(name, i, 112, R), np.zeros((9000, 2), np.float32)]); o[i] = kits.lvl(y, 400 / SR, i)
    _C[name] = {i: BALE[i] + SET[name]["bal"].get(i, 0) - o[i] - 12 for i in BALE}; return _C[name]
def play(ev, dur, name, seed=1, show=False):
    st = SET[name]; LV = _lv(name); R = np.random.default_rng(seed); n = int(dur * SR); B = {k: np.zeros((n, 2), np.float32) for k in "KSHX"}; ev = sorted(ev); hats = [(t, q) for q, (t, i, v) in enumerate(ev) if i[:3] == "Hat"]; stop = {a: tb for (ta, a), (tb, b) in zip(hats, hats[1:])}
    for q, (t, i, v) in enumerate(ev):
        y = hit(name, i, v, R) * 10 ** (LV.get(i, -12) / 20); a = int(t * SR); m = min(len(y), n - a)
        if m <= 0: continue
        if q in stop:
            z = int((stop[q] - t) * SR)
            if z < m: w = min(1000, m - z); y = y.copy(); y[z:z + w] *= (np.cos(np.linspace(0, np.pi / 2, 1000))[:w] ** 2)[:, None]; y[z + w:] = 0
        if i[:3] in ("Hat", "Rid", "Cra", "Chi", "Spl", "Tom"): p = kits.PAN.get(i, 0) * .7; y = y * (kits.P2(p) / 1.0)
        B["K" if i == "Kick" else "S" if kits.GRP(i) == "S" else "H" if i[:3] == "Hat" else "X"][a:a + m] += y[:m]
    s = B["S"]; sec, lv = st["verb"]; s = s + _plate(s, sec, 14, 300, 9500, 21) * 10 ** (lv / 20); x = B["K"] + s + B["H"] + B["X"]; x = comp(x, db(x[np.abs(x).max(1) > 1e-4]) + 8, 2, 20, 90, 8, .5, rms=4, hp=80); x = sat(x / .6, st["drive"], .5) * .6; x, d = kits.match(x, st["tgt"], st["lim"]); show and print("  明るさの直し", np.round(d, 1)); x = kits._clip(x, st["clip"] * .7); return x * .89 / np.abs(x).max()
