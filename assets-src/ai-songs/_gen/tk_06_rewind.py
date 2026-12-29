#!/usr/bin/env python3
# 特徴のためし 6「巻き戻し」（仮・19秒）— 言えなかった言葉を、言い直すために、曲そのものが巻き戻る。もどるたびに、速く・半音高くなる
# 物語: 「朝が来る前に」のあとが、毎回ちがう。1回め「さよなら」（下りる節）→ もどれ！ → 2回め「またいつか」（たゆたう節）→ もどれ！ → 3回め「いかないで」（上る節）で、やっと本当のことが言える
# 巻き戻しの音は、いま鳴っていた曲そのものを、逆さまに、速く回したもの（効果音は使わない）
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from trial import *
T = Teto(); R = np.random.default_rng(6)
# ---- 音
def epno(n, d, v=1.0):      # ガラスのような電気ピアノ
    u = t_(d + .4); f = hz(N_(n)); m = np.sin(2 * np.pi * f * 14 * u) * np.exp(-u / .03) * .5 + np.sin(2 * np.pi * f * u) * np.exp(-u / .5) * 1.1 * v; y = np.sin(2 * np.pi * f * u + m) * np.exp(-u / .7) + .3 * np.sin(2 * np.pi * f * 2 * u) * np.exp(-u / .25); return fade(S2(y * .5 * v), 1.5, 350)
def kick(big): u = t_(.24); f = 52 + (180 if big else 60) * np.exp(-u / .007) + 28 * np.exp(-u / .03); return fade(clip(mixn(S2(osc(f) * np.exp(-np.maximum(0, u - .04) / .06)), eq(cut(smp("bd_ada"), .05, 30), hp(800)) * (.35 if big else .1)), 5 if big else 1, .7), .3, 40)
def snare(big): u = t_(.24); return fade(clip(punch(mixn(S2(osc(190 + 70 * np.exp(-u / .008)) * np.exp(-u / .05)) * .5, eq(cut(smp("sn_dub" if big else "elec_lo_snare"), .18, 110), hp(230), pk(3800, 3, .8)) * .85), 5, 0), 5 if big else 1, .65), .2, 90)
HH = [fade(eq(cut(smp(n), .05, 34), hp(5500, 3)), .3, 16) for n in ("hat_gump", "hat_psych")]; CR = fade(eq(cut(smp("drum_cymbal_open"), 1.8, 1200), hp(700)), .3, 900)
def bass(n, d): u = t_(d); f = hz(N_(n) + .6 * np.exp(-u / .01)); return fade(eq(clip(S2(osc(f) + .3 * osc(2 * f) + .22 * saw(f)) * .8, 6, .8), lp(2400)), 2, 26)
def wall(ns, d, seed=4):
    u = t_(d); o = np.zeros((len(u), 2)); r = np.random.default_rng(seed)
    for n in ns:
        for k in range(5): f = hz(n + (k - 2) * .09); p = (k - 2) / 2 * (1 if k % 2 else -1) * .95; o += ((2 * ((f * u + r.random()) % 1) - 1)[:, None] * np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)]))
    return fade(eq(clip(eq((o / (len(ns) * 2.6)).astype(F), hp(160)), 7, .7), pk(600, -3, .8), pk(2600, 2, .7), lp(9500)), 3, 30)
CHD = {"F": ("F2", "A3 C4 E4 G4"), "G": ("G2", "B3 D4 G4 A4"), "Em": ("E2", "B3 D4 G4"), "Am": ("A2", "A3 C4 E4 G4"), "C": ("C2", "G3 C4 E4 G4"), "E7": ("E2", "G#3 D4 E4 B4")}
A_ = "あ さ が く る ま え に"; AP, AK = "A4 C5 C5 E5 D5 C5 D5 E5", [0, 2, 4, 6, 9, 11, 13, 14]
ENDS = {1: [("さ よ な ら", "G5 E5 D5 C5", [2, 4, 6, 9], 5)], 2: [("ま た い つ か", "E5 F5 G5 E5 D5", [2, 4, 6, 8, 10], 5)], 3: [("い か な い で", "G5 G5 A5 B5 G5", [2, 4, 6, 8, 11], 4)]}
CHO = [("い か な い で い か", "C6 B5 G5 G5 E5 A5 A5", [0, 2, 4, 6, 8, 12, 14], 2), ("な い で", "G5 E5 C5", [0, 2, 4], 9)]
def lap(k, bpm, tr):
    """1回ぶん。k＝何回めか。音の大きさ・広さ・楽器の数が、毎回ふえる"""
    bars = 2 if k < 3 else 4; s = Song(bpm, bars, head=.1, tail=.7); t = s.t; q = s.b / 4; TOT = (s.n + .5) / SR; P = lambda *a, **o: s.put(*a, **o); N = LP(s, 0, A_, AP, AK, {}, 1.9)
    for ws, ps, st_, e in ENDS[k]: N += LP(s, 1, ws, ps, st_, {0: "!"} if k == 3 else {}, e)
    if k == 3: N += LP(s, 2, *CHO[0][:3], {0: "!", 5: "!"}, CHO[0][3]) + LP(s, 3, *CHO[1][:3], {}, CHO[1][3])
    N = [(a, d, p + tr, w, f) for a, d, p, w, f in N]; g = lambda M, sd, kd="clear", **o: st(T.sing(M, TOT, kd, seed=sd, **{"sCons": 1.9, "hCons": 2.6, **o})); ld = g(N, 2, "soft" if k == 1 else "clear"); fx = lambda x, L_, h=115: lv(eq(st(vox(x, 4 if k == 3 else 2)), hp(h), pk(2700, -2, .7), hs(5500, -1.5)), L_)
    pr = [((0, "F"), (8, "G")), ((0, "Em"), (8, "Am" if k < 3 else "E7"))] + ([((0, "Am"), (8, "F")), ((0, "C"),)] if k == 3 else []); KT = []
    for b, cs in enumerate(pr):
        for i, (a, c) in enumerate(cs):
            r, ns = CHD[c]; L_ = (cs[i + 1][0] if i + 1 < len(cs) else 16) - a; ns = [N_(n) + tr for n in ns.split()]; r = N_(r) + tr
            for o, v in ((0, 1.0), (3, .6), (6, .75)) if L_ <= 8 else ((0, 1.0), (3, .6), (6, .75), (10, .6)): [P("ep", epno(n, 2.6 * q, v), t(b, a + o) + j * .006, 0, (-.4, .4, -.15, .2)[j]) for j, n in enumerate(ns)]
            if k == 1: P("bass", bass(r, 7 * q), t(b, a), -3)
            else: [P("bass", bass(r + o2, d * q), t(b, a + o), v) for o, d, o2, v in (((0, 2.6, 0, 0), (3, 2.6, 0, -1), (6, 1.8, 12, -2)) if k == 2 else ((0, 1.8, 0, 0), (2, 1.8, 12, -1), (4, 1.8, 0, 0), (6, 1.8, 12, -1)))]
            if k == 3: P("wall", wall([n for n in ns], min(L_, 12) * q, 4 + b), t(b, a), 0)
        big = k == 3; ks, ss = {1: ((0, 10), (4, 12)), 2: ((0, 6, 10), (4, 12)), 3: ((0, 4, 8, 12), (4, 12))}[k]
        if b == 3: ks, ss = (0,), (4,)
        [(P("kick", kick(k > 1), t(b, x), 0), KT.append(t(b, x))) for x in ks]; [P("snare", snare(k > 1), t(b, x), 0) for x in ss]
        if b < 3: [P("hh", HH[i % 2], t(b, i * (2 if k < 3 else 1)), (0, -5, -2, -6)[i % 4], (-1) ** i * .35) for i in range(8 if k < 3 else 16)]
    if k == 3: P("crash", CR, t(2), 0, .3); [P("snare", snare(True), t(1, x), v) for x, v in ((13, -5), (14, -3), (15, 0))]
    X = tracks(s); D_ = lambda x, a: s.duck(x, KT, a, .015, .08); L = {"ep": -20, "bass": -18.5, "kick": -19, "snare": -22, "hh": -33, "wall": -17.5, "crash": -28}; M = {n: lv(x, L[n]) for n, x in X.items()}; M["bass"] = D_(body(M["bass"], .8), .7 if k == 3 else .4); M["ep"] = D_(rv(M["ep"], .16, 1.6, lo=350), .3)
    if "wall" in M: M["wall"] = D_(rv(M["wall"], .08, 1.4, lo=400), .5)
    vo = fx(ld, -13)
    if k == 3: vo = vo + pan(fx(g(N, 3, glide=.06), -21, 230), -.9) + pan(fx(g(N, 4, "cute"), -21, 230), .9) + fx(g([(a, d, p - (3 if round(p - tr) % 12 in (7, 0) else 4), w, "") for a, d, p, w, f in N], 5, "cute"), -21.5, 230)
    vo = vo + hall(vo, 1.6, 20, 420, 7500)[:s.n] * .06; mx = sum(M.values())
    if k == 1:      # 1回め: 古い思い出の中のような、せまくて、少しゆれる音
        f_ = lambda x: pad(warp(eq(x, hp(170, 2), lp(3600, 2), pk(900, 2, .7)), 9, .6, 2, 2), s.n); m = f_(mx + vo); m = m * .55 + mono(m)[:, None] * .45; return s, m * 0 + f_(mx) * .55 + mono(f_(mx))[:, None] * .45, f_(vo) * .4 + mono(f_(vo))[:, None] * .6
    if k == 2: return s, eq(mx, hp(60), lp(9000)), vo
    return s, mx, vo
def stop(x, sec=.42): return glide(x[:int(sec * SR * .62)], 1.0, .02, .8)      # テープが止まる
def rewind(x, sec=.75):      # いまの曲を、逆さまに、速く回す
    y = x[::-1]; r = len(y) / (sec * SR); u = np.linspace(0, 1, int(sec * SR)); sp = np.interp(u, [0, .18, .85, 1], [.4, 1.25, 1.25, .5]); p = np.cumsum(sp); p = p / p[-1] * (len(y) - 2); i = p.astype(int); z = y[i]; return fade(eq(z, hp(250), lp(6500, 3)), 6, 40) * dB(-3)
def build():
    A, B = [], []; now = 0.0; put = lambda L, x, sec: L.append((x, sec)); no = lambda sd: st(T.sing([(.1, .13, 60, "も", "0"), (.24, .13, 64, "ど", "0"), (.38, .26, 60, "れ", "")], .95, "cool", seed=sd, sCons=2.0, hCons=2.4))      # 「もどれ！」と言うと、巻き戻る
    for k, bpm, tr, L_, z in ((1, 108, 0, -17.5, 13.2), (2, 130, 1, -15.8, 13.8), (3, 158, 2, -12.8, None)):
        s, mx, vo = lap(k, bpm, tr); l = lufs((mx + vo)[:int(s.t(2) * SR)]); g = dB(L_ - l); mx, vo = mx * g, vo * g
        if z is None: put(A, mx, now); put(B, vo, now); now += s.n / SR; break
        e = int(s.t(1, z) * SR); full = mx + vo; put(A, fade(mx[:e], 0, 2), now); put(B, fade(vo[:e], 0, 2), now); put(A, fade(stop(full[e:]), 1, 60), now + e / SR); now += e / SR + .36; v = no(30 + k); put(B, lv(eq(st(vox(v, 3)), hp(120)), -17), now - .05); now += .62; rw = rewind(full[:e], .8 if k == 1 else .68); put(A, rw, now); now += len(rw) / SR + .02
    n = int(now * SR); a, b = np.zeros((n, 2), F), np.zeros((n, 2), F)
    for L, o in ((A, a), (B, b)):
        for x, sec in L: i = int(sec * SR); m = min(len(x), n - i); o[i:i + m] += x[:m]
    return a, b
class _S:      # 確かめの道具のための、小節の代わり（0〜は、台本の区切りの秒）
    def t(s, b, step=0.0): return s.M[int(b)] + (b - int(b)) * (s.M[min(int(b) + 1, len(s.M) - 1)] - s.M[int(b)])
    M = [0.0, 4.2, 5.95, 9.5, 11.1, 14.2, 17.3, 18.2]
s = _S()
if __name__ == "__main__" and "mix" in sys.argv: mx, vo = build(); out(sys.argv[sys.argv.index("mix") + 1], mx, vo, [pk(300, -1, .8), hs(9000, 1.0)], z=400)
