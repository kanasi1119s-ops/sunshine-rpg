#!/usr/bin/env python3
"""プロ音源（ドラムセットいろいろ）: マイクごとの録音を、曲調に合わせた「混ぜ方」で鳴らす。
- 録音は fetch_kits.py で取り寄せる（/home/claude/pro/kits。環境変数 PROSOUND で変えられる）
- 1打ごとに、近い強さの録音から選ぶ（同じ録音が続かない）。強さは、大きさだけでなく、録音そのものが変わる
- 混ぜ方は STYLE に名前で入れてある。使い方: python3 tools/prosound/kits.py <MIDI> <出力.flac> --style arena
- 仕組み: 近くのマイク → 音作り（音程・消える速さ・イコライザー・圧縮） → 上のマイク → 部屋 → つぶした音 → 響き → まとめ → 明るさの目標へ"""
import sys, os, json, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import midi; from dsp import *; from dsp import plate as _plate
D = os.environ.get("PROSOUND", "/home/claude/pro") + "/kits"; _J = {}
GM = {36: "Kick", 35: "Kick", 38: "Snare", 40: "Rim", 37: "SideStick", 42: "HatTight", 44: "HatPedal", 46: "HatOpen", 95: "HatHalf", 50: "Tom1", 48: "Tom1", 47: "Tom2", 45: "Tom3", 43: "Tom4", 41: "Tom4", 51: "Ride", 59: "Ride2", 53: "RideBell", 49: "Crash1", 57: "Crash2", 52: "China", 55: "Splash", 90: "China", 91: "Splash"}
GRP = lambda i: "K" if i == "Kick" else "S" if i in ("Snare", "Rim", "SideStick", "Ghost") else "T" if i[:3] == "Tom" else "H" if i[:3] == "Hat" else "C"
SUB = dict(Rim="Snare", SideStick="Snare", HatClosed="HatTight", HatHalf="HatOpen", HatPedal="HatTight", Tom3="Tom4", Tom2="Tom1", Tom4="Tom3", Ride2="Ride", RideBell="Ride", Crash2="Crash1", China="Crash2", Splash="Crash1", Crash1="HatOpen", Ride="HatOpen")
# 楽器どうしの大きさの手本（人間が気に入った「辞書」のドラムを、強さ112で1打ずつ測ったもの。スネアが0）と、上のマイク・部屋での大きさ
BAL = dict(Kick=4.8, Snare=0, Rim=.5, SideStick=-7.5, HatTight=-10, HatClosed=-9.5, HatPedal=-14, HatHalf=-8, HatOpen=-7.5, Tom1=.8, Tom2=1.5, Tom3=2.8, Tom4=3.6, Ride=-11.5, Ride2=-11.5, RideBell=-11, Crash1=-6.8, Crash2=-7, China=-9, Splash=-9)
OHB = dict(Kick=-10, Snare=0, Rim=.5, SideStick=-10, HatTight=-8.2, HatClosed=-8, HatPedal=-14, HatHalf=-4.5, HatOpen=-3.5, Tom1=-6, Tom2=-4, Tom3=-4, Tom4=-6, Ride=-11, Ride2=-11, RideBell=-11, Crash1=0, Crash2=-.6, China=-5, Splash=-4)
RMB = dict(Kick=-2, Snare=0, Rim=0, SideStick=-12, HatTight=-15, HatClosed=-15, HatPedal=-20, HatHalf=-11, HatOpen=-10, Tom1=-2, Tom2=-1, Tom3=-1, Tom4=-1, Ride=-17, Ride2=-17, RideBell=-16, Crash1=-6, Crash2=-6, China=-9, Splash=-9)
PAN = dict(HatTight=-.38, HatClosed=-.38, HatPedal=-.38, HatHalf=-.38, HatOpen=-.38, Tom1=-.42, Tom2=.02, Tom3=.3, Tom4=.55, Ride=.45, Ride2=.55, RideBell=.45, Crash1=-.5, Crash2=.5, China=.6, Splash=-.15)
kw = lambda x: eq(x, hs(1500, 4), hpf(38))
P2 = lambda p: np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)], np.float32) * 1.414
def _semi(x, st):
    if not st: return x
    r = 2 ** (-st / 12); u = 1000; d = int(round(u / r)); return resample_poly(x, u, d, axis=0).astype(np.float32)
class Piece:
    """1つの楽器。録音をぜんぶ読みこんで、マイクごとの大きさをそろえる"""
    def __init__(s, kit, inst, tune=0, hold=None, fall=.1, c2=-5, nox=False):
        J = _J.setdefault(kit, json.load(open(f"{D}/{kit}/kit.json"))); q = J[inst]; h = np.array(q["hits"], float); x = sf.read(f"{D}/{kit}/{inst}.flac", dtype="int16")[0]; ch = q["ch"]; ix = lambda k: ch.index(k) if k in ch else None; s.g = GRP(inst); s.i = inst; Q = []
        for v, r, at, n, pk, lv in h: Q.append(x[int(at):int(at + n)].astype(np.float32) * (pk / 32768))
        s.lv = h[:, 5].copy(); o = np.argsort(s.lv); s.lv = s.lv[o]; Q = [Q[i] for i in o]; top = max(3, len(Q) // 5); w = int((.12 if s.g in "KST" else .3) * SR); s.top = float(np.mean(s.lv[-top:])); T = Q[-top:]
        E = lambda f: np.sqrt(np.mean([(f(y[:w]) ** 2).mean() for y in T]) + 1e-20)
        def lo(f):      # 低い所のエネルギー（マイクどうしの向きを決めるため）
            return np.mean([(eq(f(y[:w]), hpf(60), lpf(260)) ** 2).mean() for y in T])
        c1, c2i = ix("C1"), ix("C2"); ol, or_ = ix("OL"), ix("OR"); rl, rr, xl, xr = ix("RL"), ix("RR"), ix("XL"), ix("XR"); mono = c1 is None and ol is not None
        C = (lambda y: y[:, [ol, or_]].mean(1)) if mono else (lambda y: y[:, c1])
        if c2i is not None and c2 > -40: k = E(lambda y: y[:, c1]) / E(lambda y: y[:, c2i]) * 10 ** (c2 / 20); a = C; pol = 1 if lo(lambda y: a(y) + y[:, c2i] * k) >= lo(lambda y: a(y) - y[:, c2i] * k) else -1; C = lambda y: a(y) + y[:, c2i] * (k * pol)
        O = None
        if ol is not None: O = (lambda y: y[:, [ol, or_]]) if or_ is not None else (lambda y: y[:, [ol, ol]])
        if xl is not None and O is not None and not nox: b = O; xx = [xl, xr if xr is not None else xl]; kx = E(b) / E(lambda y: y[:, xx]) * .6; O = lambda y: b(y) + y[:, xx] * kx
        Rm = (lambda y: y[:, [rl, rr if rr is not None else rl]]) if rl is not None else None
        s.has = (O is not None, Rm is not None); gc = .2 / E(C); go = .2 / E(O) if O else 0; gr = .2 / E(Rm) if Rm else 0; sg = lambda f, g: 1 if f is None or s.g not in "KST" or lo(lambda y: C(y) * gc + f(y).mean(1) * g) >= lo(lambda y: C(y) * gc - f(y).mean(1) * g) else -1; go *= sg(O, go); gr *= sg(Rm, gr); s.v = []
        for y in Q:
            z = np.concatenate([C(y)[:, None] * gc, O(y) * go if O else np.zeros((len(y), 2), np.float32), Rm(y) * gr if Rm else np.zeros((len(y), 2), np.float32)], 1).astype(np.float32); z = _semi(z, tune)
            if hold is not None: t = np.arange(len(z)) / SR; e = np.exp(-np.maximum(t - hold, 0) / fall).astype(np.float32); z[:, 0] *= e; z[:, 1:] *= np.sqrt(e)[:, None]
            s.v.append(z)
        p = PAN.get(inst, 0.0); s.pan = P2(p); s.last = []
    def pick(s, dbv, R):
        """dbv = いちばん強い音から見て、何dB小さい音がほしいか（0 以下）"""
        t = s.top + dbv * .95; d = np.abs(s.lv - t); n = len(d); k = np.argsort(d + np.array([99 if i in s.last else 0 for i in range(n)]))[:max(2, min(5, n // 4))]; w = np.exp(-d[k] / 1.2) + .02; i = int(R.choice(k, p=w / w.sum())); s.last = (s.last + [i])[-min(4, n // 3):]; return s.v[i], (t - s.lv[i])
def vol(v, c=1.5): return max(-34.0, 20 * c * np.log10(max(v, 1) / 127))
_P = {}; _tg = {}; _al = {}
def trig(i, a):
    """トリガー（ラウド用）: 生の太鼓に重ねる、いつも同じ形の「当たり」と、下をささえる「重み」。a＝(当たり dB, 重み dB, 重みの高さ Hz, 消える速さ 秒)"""
    k = (GRP(i), *a)
    if k not in _tg:
        c, w, f0, dc = a; n = int(.55 * SR); t = np.arange(n) / SR; z = np.random.default_rng(11).standard_normal(n).astype(np.float32); nm = lambda x: x / np.abs(x).max()
        if GRP(i) == "K": y = nm(eq(z, hpf(2200), hpf(1500), pk(4300, 7, 1.1), lpf(11000)) * np.exp(-t / .0026)) + .6 * np.sin(2 * np.pi * np.cumsum(2600 + 2600 * np.exp(-t / .0018)) / SR) * np.exp(-t / .0035); s = np.sin(2 * np.pi * np.cumsum(f0 + 95 * np.exp(-t / .016) + 240 * np.exp(-t / .0032)) / SR) * np.minimum(1, t / .0012) * np.exp(-np.maximum(t - .035, 0) / dc); s = np.tanh(1.7 * s) / np.tanh(1.7)
        else: y = eq(z, hpf(1100), pk(5200, 4, .8), lpf(13000)) * (np.exp(-t / .035) * .7 + np.exp(-t / .006)); s = np.sin(2 * np.pi * np.cumsum(f0 + 80 * np.exp(-t / .009)) / SR) * np.minimum(1, t / .001) * np.exp(-np.maximum(t - .012, 0) / dc)
        f = np.ones(n); f[-2500:] = np.linspace(1, 0, 2500); _tg[k] = ((nm(y) * f * 10 ** (c / 20)).astype(np.float32), (s * f * 10 ** (w / 20)).astype(np.float32))
    return _tg[k]
def align(p, s, lo, hi):
    """重ねる音の、向きとずれを決める（もとの太鼓と打ち消し合わず、低い所がいちばん増える所。0〜6ミリ秒）"""
    n = int(.16 * SR); c = np.mean([np.pad(y[:n, 0], (0, max(0, n - len(y)))) for y in p.v[-6:]], 0); s = np.pad(s[:n], (0, max(0, n - len(s)))); b = (-1.0, 0, 1)
    for g in (1, -1):
        for d in range(0, int(.006 * SR), 22): z = c + g * np.concatenate([np.zeros(d, np.float32), s[:n - d]]); b = max(b, (float((eq(z, hpf(lo), lpf(hi)) ** 2).sum()), d, g))
    return b[1:]
def layers(st, i, v, d, p, y, R):
    """近くのマイクの列（y の 0 列め）に、トリガーと、ほかの録音（lay＝(録音, 楽器, 音程, dB, のばす長さ)）を重ねる"""
    g = GRP(i); L = []
    for kx, ix_, tn, gd, hd in st.get("lay", {}).get(i, ()):
        a = (kx, ix_, tn, *(hd or (None, .1)), -5, False); p2 = _P.get(a) or _P.setdefault(a, Piece(*a)); z, r = p2.pick(d, R); k = (id(p), a)
        if k not in _al: _al[k] = align(p, p2.v[-1][:, 0], *((40, 140) if g == "K" else (120, 420)))
        L.append((_al[k], z[:, 0] * 10 ** ((r * .85 + gd) / 20)))
    q = st.get("trig", {}).get(g) if i in ("Kick", "Snare", "Rim") else None
    if q:
        c, s = trig(i, q); k = (id(p), g, q)
        if k not in _al: _al[k] = align(p, s, *((40, 130) if g == "K" else (130, 330)))
        L += [((0, 1), c * 10 ** (vol(v, .35) / 20)), (_al[k], s * 10 ** (vol(v, .8) / 20))]
    if not L: return y
    n = max([len(y)] + [len(z) + dl for (dl, _), z in L]); y = np.pad(y, ((0, n - len(y)), (0, 0)))
    for (dl, sg), z in L: y[dl:dl + len(z), 0] += sg * z
    return y
def piece(st, i):
    kit = st["kit"]; J = _J.setdefault(kit, json.load(open(f"{D}/{kit}/kit.json"))); g = GRP(i); ov = st.get("swap", {}).get(i)
    if ov: kit, j = ov
    else:
        j = i
        for _ in range(4):
            if j in J: break
            j = SUB.get(j, "Snare")
    tn = st.get("tune", {}); hd = st.get("hold", {}); a = (kit, j, tn.get(i, tn.get(g, 0)), *(hd.get(i, hd.get(g, (None, .1)))), st.get("c2", {}).get(g, -5), st.get("nox", False))
    if a not in _P:
        if len(_P) > 30: _P.clear(); _al.clear()      # 覚えておくのは、1つのセットのぶんだけ（ためすぎると、メモリーが足りなくなる）
        _P[a] = Piece(*a)
    return _P[a]
def render(ev, dur, st, seed=1, trim={}):
    """ev=[(秒, 楽器, 強さ)] → 太鼓の種類ごと（K S T H C）× マイク（近く・上・部屋）"""
    n = int(dur * SR); R = np.random.default_rng(seed); B = {g + m: np.zeros((n, 2) if g not in "KS" or m else n, np.float32) for g in "KSTHC" for m in ("", "o", "r")}; ev = sorted(ev); by = {}
    for q, (t, i, v) in enumerate(ev): by.setdefault("H" if i[:3] == "Hat" else i, []).append(q)
    stop = {}
    for g, L in by.items():
        for a, b in zip(L, L[1:]):
            if g == "H": stop[a] = (ev[b][0], .03)
            elif GRP(g) in "KST": stop[a] = (ev[b][0], .06)
    for q, (t, i, v) in enumerate(ev):
        p = piece(st, i); d = vol(v, st.get("curve", 1.5)); y, r = p.pick(d, R); a0 = int(t * SR)
        if st.get("trig") or st.get("lay"): y = layers(st, i, v, d, p, y * 10 ** (r * .85 / 20), R); r = 0
        m = min(len(y), n - a0)
        if m <= 0 or a0 < 0: continue
        k = 10 ** ((r * .85 + trim.get(i, 0)) / 20); y = y[:m] * k
        if q in stop:
            z = int((stop[q][0] - t) * SR); f = int(stop[q][1] * SR)
            if z < m: w = min(f, m - z); y = y.copy(); y[z:z + w] *= (np.cos(np.linspace(0, np.pi / 2, f))[:w] ** 2)[:, None]; y[z + w:] = 0
        g = GRP(i); c = y[:, 0]
        if g in "KS": B[g][a0:a0 + m] += c
        else: B[g][a0:a0 + m] += c[:, None] * p.pan
        B[g + "o"][a0:a0 + m] += y[:, 1:3] * 10 ** (OHB[i] / 20)
        if p.has[1]: B[g + "r"][a0:a0 + m] += y[:, 3:5] * 10 ** (RMB[i] / 20)
        else: B.setdefault("_dry", np.zeros((n, 2), np.float32))[a0:a0 + m] += (y[:, 1:3] if p.has[0] else c[:, None] * p.pan) * 10 ** (RMB[i] / 20)      # 部屋のマイクが無い録音は、あとで部屋の響きを作る
    return B
F = dict(pk=pk, ls=ls, hs=hs, hpf=hpf, lpf=lpf)
def E(x, L): return eq(x, *[F[a[0]](*a[1:]) for a in L]) if L else x
def _clip(x, over):
    if over <= 0: return x
    c = np.abs(x).max() * 10 ** (-over / 20); y = resample_poly(x, 4, 1, axis=0); a = np.abs(y); y = np.sign(y) * np.where(a < .6 * c, a, .6 * c + .4 * c * np.tanh((a - .6 * c) / (.4 * c + 1e-9))); return resample_poly(y, 1, 4, axis=0)[:len(x)].astype(np.float32)
# 明るさの手本（30-60, 60-120, 120-250, 250-500, 500-1k, 1-2k, 2-4k, 4-8k, 8-16k。いちばん大きい所が 0）
TONE = dict(jisho=[-2.5, 0, -6, -12.3, -20.2, -19.8, -20.8, -15.8, -17.8], bright=[-2.5, 0, -6.5, -13.5, -20, -18.5, -18.5, -14, -15.5], warm=[-5, 0, -3.5, -9, -14.5, -16.5, -18.5, -16.5, -20], jazz=[-9, -3.5, 0, -5, -9.5, -12, -13, -12, -14.5], metal=[-3, 0, -7.5, -15, -20, -17, -15.5, -13, -15.5], dark=[-3, 0, -4, -8.5, -14.5, -18, -23, -29, -40], funk=[-6, 0, -2.5, -8.5, -14, -14.5, -15.5, -13, -15.5])
def match(x, tgt, lim):
    from scipy.signal import firwin2, oaconvolve
    L = ltas(x); d = np.array(TONE[tgt] if isinstance(tgt, str) else tgt) - (L - L.max()); d -= np.average(d, weights=[1, 2, 2, 1, 1, 1, 1, 1, 1]); d = np.clip(d, -lim, lim); c = [np.sqrt(a * b) for a, b in BANDS]; f = np.linspace(0, SR / 2, 2049); g = 10 ** (np.interp(np.log(np.maximum(f, 20)), np.log(c), d) / 20); h = firwin2(1023, f, g, fs=SR); return oaconvolve(x, h[:, None], mode="same", axes=0).astype(np.float32), d
DEF = dict(gain={}, close=0, oh=0, room=-6, roomsec=.55, crush=-14, plate=None, keq=[("hpf", 32), ("pk", 62, 3, 1.1), ("pk", 330, -6, .9), ("pk", 3600, 4.5, .9), ("hs", 8000, 2)], seq=[("hpf", 85), ("pk", 195, 2.5, 1.2), ("pk", 480, -4, 1.1), ("pk", 950, -2, 1.4), ("pk", 5200, 3.5, .9), ("hs", 9500, 2)], teq=[("hpf", 50), ("pk", 105, 3, 1), ("pk", 420, -5, .9), ("pk", 4200, 4, .9)], heq=[("hpf", 380), ("pk", 1000, -2, 1)], ceq=[("hpf", 300)], oeq=[("hpf", 160), ("pk", 420, -3, .8), ("hs", 9000, 2)], req=[("hpf", 55), ("pk", 450, -4, .8), ("lpf", 11000)], katt=3, ksus=-1.5, satt=2.5, ssus=1, kr=3.5, sr=3.5, tr=3, clip=4, bus=2.2, buss=.8, tgt="jisho", lim=6, bal={}, roomcomp=6)
def _pre(B, st, G):
    """太鼓の種類ごとに音を作る（G = 種類ごとの大きさの直し dB）"""
    g = lambda d: 10 ** (d / 20); S = {**DEF, **st}; u = lambda k: g(G.get(k, 0) + S["gain"].get(k, 0)); cl = g(S["close"])
    def shell(x, e, a, s, r):
        x = E(x, e); x = transient(x, a, s) if a or s else x; return _clip(comp(x, -20, r, 9, 100, 6, 0, rms=1), S["clip"]) if r > 1 else x
    k = shell(B["K"], S["keq"], S["katt"], S["ksus"], S["kr"]) * u("K") * cl; s = shell(B["S"], S["seq"], S["satt"], S["ssus"], S["sr"]) * u("S") * cl; t = shell(B["T"], S["teq"], S["katt"] * .7, 0, S["tr"]) * u("T") * cl; h = E(B["H"], S["heq"]) * u("H") * g(-5); c = E(B["C"], S["ceq"]) * u("C") * g(-6)
    sh = k[:, None] * .9 + s[:, None] * .9 + t * .8; oh = sum(B[a + "o"] * u(a) for a in "KSTHC"); oh = comp(E(oh, S["oeq"]), -24, 2, 18, 160, 8, 1, rms=8) if S["bus"] > 1 else E(oh, S["oeq"]); rm = sum(B[a + "r"] * u(a) for a in "KSTHC")
    if "_dry" in B and S["room"] > -40: rm = rm + _plate(B["_dry"], S["roomsec"], 9, 45, 10500, 11) * .8
    if S["roomcomp"]: rm = comp(E(rm, S["req"]), -34, S["roomcomp"], 4, 130, 6, 5, rms=2)
    else: rm = E(rm, S["req"])
    x = sh + h + c + oh * g(S["oh"] + 1) + rm * g(S["room"] - 4)
    if S["crush"] > -40: x = x + E(comp(sh.copy(), -34, 10, 1.5, 70, 6, 12, rms=1), [("hpf", 60), ("pk", 400, -4, .8)]) * g(S["crush"])
    if S["plate"]: sec, lv, *o = S["plate"]; x = x + _plate(s[:, None] * np.ones(2, np.float32) + t * .6 + (k[:, None] * o[0] if o else 0), sec, 22, 260, 8500, 5) * g(lv)
    return x
def lvl(y, t, i): w = .4 if GRP(i) == "C" or i in ("HatOpen", "HatHalf") else .15; a = max(0, int(t * SR) - 200); return db(kw(y[a:a + int(w * SR) + 2200])[200:200 + int(w * SR)])
_C = {}
def calib(name):
    """楽器どうしの大きさを、手本（BAL ＋ 曲調ごとの違い bal）にそろえる。1打ずつ鳴らして測る"""
    st = STYLE[name]; import hashlib; key = name + "-" + hashlib.md5(json.dumps([st, BAL, OHB, RMB, sorted((k, str(v)) for k, v in DEF.items())], sort_keys=True, default=str).encode()).hexdigest()[:8]; cf = f"{D}/cal.json"
    if name in _C: return _C[name]
    if not _C and os.path.exists(cf): _C["_"] = json.load(open(cf))
    if key in _C.get("_", {}): _C[name] = _C["_"][key]; return _C[name]
    bal = {**BAL, **{k: BAL[k] + v for k, v in st.get("bal", {}).items() if k in BAL}}; gb = {k: v for k, v in st.get("bal", {}).items() if len(k) == 1}; I = [i for i in ("Kick", "Snare", "SideStick", "Rim", "HatTight", "HatPedal", "HatHalf", "HatOpen", "Tom1", "Tom2", "Tom3", "Tom4", "Ride", "RideBell", "Crash1", "Crash2", "China")]; ev = []; at = {}; t = .3
    for i in I:
        for v in (112, 112): ev.append((t, i, v)); at.setdefault(i, []).append(t); t += 1.6 if GRP(i) in "KST" else 3.0
    G = {}; T = {}
    for it in range(3):
        x = _pre(render(ev, t + 2, st, 3, T), {**st, "gain": {}}, G); m = {i: np.mean([lvl(x, a, i) for a in at[i]]) for i in I}; base = np.mean([m[i] - bal[i] - gb.get(GRP(i), 0) for i in ("Kick", "Snare")]) if it == 0 else base; e = {i: bal[i] + gb.get(GRP(i), 0) + base - m[i] for i in I}
        for g in "KSTHC": q = np.mean([e[i] for i in I if GRP(i) == g and i not in ("SideStick", "Rim", "China")]); G[g] = G.get(g, 0) + q; [T.__setitem__(i, np.clip(T.get(i, 0) + (e[i] - q) * .8, -14, 14)) for i in I if GRP(i) == g]
    T["Ride2"] = T["Ride"]; T["HatClosed"] = T["HatTight"]; T["Splash"] = T["Crash1"]; G = {k: float(v) for k, v in G.items()}; T = {k: float(v) for k, v in T.items()}; _C[name] = (G, T); q = json.load(open(cf)) if os.path.exists(cf) else {}; q[key] = (G, T); json.dump(q, open(cf, "w")); return _C[name]
def play(ev, dur, name, seed=1, show=False):
    """できあがりのドラム（左右）。曲のステムに、そのまま使える"""
    st = {**DEF, **STYLE[name]}; G, T = calib(name); x = _pre(render(ev, dur, st, seed, T), st, G); a = db(x[np.abs(x).max(1) > 1e-4]) if np.abs(x).max() > 0 else -60; x *= 10 ** ((-20 - a) / 20)
    if st["bus"] > 1: x = comp(x, -13, st["bus"], 24, 120, 8, .8, rms=6, hp=90, show=show and "まとめ")
    if st["buss"]: x = sat(x / .5, st["buss"], .5) * .5
    x, d = match(x, st["tgt"], st["lim"])
    if show: print("  明るさの直し", np.round(d, 1), "大きさの直し", {k: round(v, 1) for k, v in G.items()})
    if st.get("lofi"): x = lofi(x, **st["lofi"])
    x = _clip(x, st["clip"] * .6); return x * min(1, .89 / (np.abs(x).max() + 1e-9))
def lofi(x, lp=6500, hp=60, wow=.0012, bits=12, noise=-62, drive=2.2, seed=9):
    """古いテープや小さな機械を通したような音: 高い所を落とし、ゆっくりゆらし、少しだけ荒くする"""
    n = len(x); t = np.arange(n) / SR; R = np.random.default_rng(seed); w = wow * SR * (np.sin(2 * np.pi * .55 * t) + .35 * np.sin(2 * np.pi * 4.1 * t + 1)) / (2 * np.pi * .55) * .5; p = np.clip(np.arange(n) - w - w.min(), 0, n - 1); y = np.stack([np.interp(p, np.arange(n), x[:, c]) for c in range(2)], 1).astype(np.float32); y = eq(sat(y / .35, drive, .8) * .35, lpf(lp), lpf(lp * 1.15), hpf(hp)); q = 2 ** (bits - 1); y = np.round(y * q + R.uniform(-.5, .5, y.shape)) / q
    return eq(y.astype(np.float32), lpf(lp * 1.3)) + eq(R.normal(0, 1, y.shape).astype(np.float32), lpf(4500), hpf(300)) * 10 ** (noise / 20)
# 曲調ごとの混ぜ方。kit＝録音、swap＝1つだけ別の録音に、tune＝音程（半音）、hold＝のばす長さ（秒）と消える速さ、bal＝大きさの違い、tgt＝明るさの手本
STYLE = {
    "studio": dict(kit="drs", room=-7, crush=-15, oh=1, tgt="jisho", lim=6),
    "arena": dict(kit="mul", tune=dict(S=-1, T=-1), room=1, roomcomp=8, crush=-12, plate=(1.6, -17), tgt="bright", lim=6, clip=5),
    "metal": dict(kit="mul", hold=dict(K=(.09, .05), T=(.35, .22)), room=-13, crush=-11, keq=[("hpf", 35), ("pk", 68, 4, 1.2), ("pk", 380, -10, .8), ("pk", 4200, 8, .9), ("hs", 8500, 4)], seq=[("hpf", 95), ("pk", 210, 3, 1.2), ("pk", 520, -5, 1.1), ("pk", 5200, 5, .9), ("hs", 9500, 3)], katt=5, ksus=-5, kr=6, sr=5, clip=6, bus=2.8, tgt="metal", lim=7),
    "jazz": dict(kit="vir", room=-8, roomcomp=0, crush=-60, close=-3, oh=2, katt=0, ksus=0, satt=0, ssus=0, kr=1, sr=1, tr=1, clip=1, bus=1, buss=.35, keq=[("hpf", 30), ("pk", 90, 2, .9), ("pk", 420, -2, 1)], seq=[("hpf", 70)], teq=[("hpf", 45)], heq=[("hpf", 200)], ceq=[("hpf", 160)], oeq=[("hpf", 45), ("hs", 9000, 1)], req=[("hpf", 45), ("lpf", 13000)], tgt=[-8, -2, 0, -5, -10, -14, -15, -15, -17], lim=6, curve=1.25, bal=dict(K=-5, S=-2, Ride=3, Ride2=3, RideBell=3, H=2)),
    "brush": dict(kit="bru", room=-9, roomcomp=0, crush=-60, close=-3, oh=3, katt=0, ksus=0, satt=0, ssus=0, kr=1.6, sr=1.8, tr=1.6, clip=1, bus=1.3, buss=.35, keq=[("hpf", 30), ("pk", 80, 2, .9), ("pk", 400, -3, 1)], seq=[("hpf", 90), ("hs", 7000, 2)], teq=[("hpf", 45)], heq=[("hpf", 250)], ceq=[("hpf", 200)], oeq=[("hpf", 60), ("hs", 9000, 2)], tgt="jazz", lim=4, curve=1.2, bal=dict(K=-5, Ride=5, H=2, C=1)),
    "vintage": dict(kit="rus", room=-5, roomsec=.7, crush=-13, oh=3, close=-3, tune=dict(S=-1), keq=[("hpf", 30), ("pk", 75, 3, .9), ("pk", 420, -3, .9), ("pk", 2600, 2, .9)], seq=[("hpf", 75), ("pk", 180, 3, 1), ("pk", 700, -2, 1), ("pk", 3800, 2, .9)], katt=1, ksus=1, satt=1, ssus=2, tgt="warm", lim=6, buss=1.4),
    "garage": dict(kit="unr", room=0, roomsec=.45, roomcomp=9, crush=-7, oh=2, tgt=[-5, 0, -4, -9, -15, -15.5, -16.5, -14, -18], lim=6, buss=2.2, bus=3.2, clip=5),
    "funk": dict(kit="smd", hold=dict(K=(.12, .07), S=(.13, .08)), room=-14, crush=-14, close=1, oh=-3, keq=[("hpf", 40), ("pk", 85, 3, 1), ("pk", 380, -5, .9), ("pk", 3200, 4, .9)], seq=[("hpf", 100), ("pk", 230, 3, 1.2), ("pk", 600, -2, 1), ("pk", 4800, 4, .9), ("hs", 10000, 2)], katt=3, ksus=-4, satt=3, ssus=-3, tgt="funk", lim=6, curve=1.35),
    "dead70": dict(kit="gog", hold=dict(K=(.1, .06), S=(.11, .06), T=(.2, .1)), room=-16, crush=-13, close=2, oh=-4, tune=dict(S=-1.5), keq=[("hpf", 38), ("pk", 80, 3, 1), ("pk", 300, -3, .9), ("pk", 2500, 3, .9)], seq=[("hpf", 80), ("pk", 170, 4, 1), ("pk", 800, -2, 1), ("pk", 3500, 2, .9)], katt=2, ksus=-3, satt=1, ssus=-3, tgt="warm", lim=7, buss=1.6),
    "indie": dict(kit="swi", room=-3, roomcomp=4, crush=-13, oh=-60, tgt=[-4, 0, -4, -9.5, -16, -17, -18, -15.5, -19], lim=6, buss=1.3),
    "piccolo": dict(kit="drs", swap=dict(Snare=("frk", "S13"), Rim=("frk", "S13")), tune=dict(S=1), hold=dict(K=(.13, .08)), room=-10, crush=-14, tgt="funk", lim=6, curve=1.35),
    "deep": dict(kit="drs", swap=dict(Snare=("frk", "S14p"), Rim=("frk", "S14p")), tune=dict(S=-2.5, K=-1, T=-1.5), room=-4, plate=(2.2, -13), crush=-15, tgt=[-2, 0, -4, -11, -18, -19, -20.5, -16.5, -19], lim=6),
    "bigsnare": dict(kit="rus", swap=dict(Snare=("frk", "S20"), Rim=("frk", "S16")), room=0, roomsec=.9, crush=-11, plate=(1.3, -15), tgt="warm", lim=6, buss=1.5),
    "lofi": dict(kit="smd", tune=dict(K=-1, S=-1, H=-1), hold=dict(K=(.14, .08), S=(.15, .09)), room=-12, crush=-10, tgt="dark", lim=7, lofi=dict(), curve=1.3),
    "break": dict(kit="smd", tune=dict(K=2, S=3, T=3, H=2, C=2), hold=dict(K=(.08, .05), S=(.12, .06)), room=-9, roomsec=.3, crush=-5, bus=3.5, buss=2.4, tgt=[-6, 0, -1.5, -8, -14, -14, -14.5, -12, -15], lim=6, clip=6),
    "ballad": dict(kit="mul", tune=dict(S=-2, K=-1, T=-1), room=-2, roomcomp=5, plate=(2.6, -11, .05), crush=-15, tgt="jisho", lim=6, clip=4),
    # ラウド系（2026-12-28）: メタルのキット（CrocellKit）に、トリガーと重みを重ねる
    "core": dict(kit="cro", trig=dict(K=(-5, -4, 52, .08), S=(-13, -10, 205, .05)), lay=dict(Snare=[("mul", "Snare", 0, -6, None)]), hold=dict(K=(.10, .05), T=(.4, .25)), room=-9, roomsec=.5, crush=-10, keq=[("hpf", 34), ("pk", 58, 2.5, 1.2), ("pk", 340, -9, .8), ("pk", 4600, 6, .9), ("hs", 8500, 3)], seq=[("hpf", 95), ("pk", 205, 3, 1.2), ("pk", 520, -4, 1.1), ("pk", 4800, 4, .9), ("hs", 9500, 3)], katt=4, ksus=-4, satt=4, kr=5, sr=5, clip=6, bus=2.8, buss=1.1, tgt=[-3, 0, -7, -14.5, -19.5, -17, -16, -15, -17], lim=7),
    "djent": dict(kit="cro", tune=dict(S=2, T=1), trig=dict(K=(-3, -6, 58, .045), S=(-11, -14, 235, .03)), hold=dict(K=(.07, .035), S=(.12, .05), T=(.2, .09)), room=-20, crush=-9, close=1.5, oh=-2, keq=[("hpf", 38), ("pk", 66, 3, 1.2), ("pk", 380, -11, .8), ("pk", 5200, 8, .9), ("hs", 8500, 4)], seq=[("hpf", 110), ("pk", 235, 3, 1.3), ("pk", 620, -4, 1.1), ("pk", 5600, 5, .9), ("hs", 10000, 3)], teq=[("hpf", 60), ("pk", 110, 3, 1), ("pk", 420, -7, .9), ("pk", 4800, 6, .9)], katt=6, ksus=-6, satt=5, ssus=-4, kr=6, sr=5, tr=4, clip=6, bus=2.4, tgt=[-4, 0, -8, -16, -19.5, -16.5, -15, -14.5, -16.5], lim=7),
    "loudarena": dict(kit="cro", tune=dict(S=-1.5, T=-1), trig=dict(K=(-8, -4, 47, .13), S=(-15, -7, 182, .07)), room=-1, roomsec=.8, roomcomp=6, crush=-14, plate=(1.9, -15, .03), keq=[("hpf", 30), ("pk", 55, 3, 1.1), ("pk", 340, -7, .9), ("pk", 4000, 5, .9), ("hs", 8500, 2)], seq=[("hpf", 85), ("pk", 182, 3, 1.1), ("pk", 520, -4, 1.1), ("pk", 4400, 4, .9), ("hs", 9500, 2)], katt=3, kr=4.5, sr=4.5, clip=6, bus=3, buss=.9, tgt=[-2.5, 0, -5.5, -12, -18, -17, -17, -15, -17], lim=7),
    "numetal": dict(kit="cro", swap=dict(Snare=("frk", "S13"), Rim=("frk", "S13")), tune=dict(S=3.5, K=1), trig=dict(K=(-6, -7, 60, .05)), hold=dict(K=(.09, .05), T=(.3, .15)), room=-6, roomsec=.35, crush=-7, oh=-1, keq=[("hpf", 38), ("pk", 72, 3, 1.1), ("pk", 360, -7, .9), ("pk", 3400, 5, .9)], seq=[("hpf", 120), ("pk", 270, 3, 1.3), ("pk", 760, 2, 1.6), ("pk", 4200, 3, .9)], katt=4, ksus=-4, satt=4, ssus=2, kr=5, sr=3, clip=5, bus=3, buss=2, tgt=[-5, 0, -5, -11.5, -15.5, -14.5, -14, -12.5, -16], lim=7, curve=1.35),
}
def events(mid, map_=GM):
    R, N, P = midi.read(mid); return [(t, map_[a], v) for t, d, c, a, v, i in R if c == 9 and a in map_]
if __name__ == "__main__":
    a = sys.argv; opt = lambda n, d: a[a.index(n) + 1] if n in a else d; ev = events(a[1]); dur = float(opt("--len", max(t for t, _, _ in ev) + 6)); x = play([e for e in ev if e[0] < dur], dur, opt("--style", "studio"), int(opt("--seed", 1)), True); sf.write(a[2], x, SR, subtype="PCM_24"); print(f"大きさ {db(x):.1f}dB", "高さごと", np.round(ltas(x) - ltas(x).max(), 1))
