#!/usr/bin/env python3
# 曲1を芯にした、新しい歌（仮）の伴奏の部品 — 旭さんの曲1（MIDI。SONG1_MIDI。本人の曲。2026-12-29 12:57「自分で作った」）の右手と左手を、
#   調（ホ→ニ）・速さ（132→136）・和音・低音・太鼓を変えて使う。夜明けの窓口（調も和音も曲1のまま・4つ打ち）とは、使う所も役目も変える
#   ・夜の場面（Aメロ）: 右手をやわらかい音で、低音だけが半音で動く（ハ ↔ ロ。曲1の右手は五音なので、下の和音を変えても、にごらない）
#   ・サビ: 「タタタン・タタタン」の刻み（低音・和音・歌が、いっしょに）。すきまに、曲1の右手が答える
import sys, os, functools; _H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(_H, "../../../tools/neo"), os.path.join(_H, "../../../tools/surge")]
from full import *
from trial import N_, t_, osc, nz, saw, S2, LP
import hard_set as HS, mido
NM = "C C# D D# E F F# G G# A A# B".split(); nm = lambda p: NM[int(p) % 12] + str(int(p) // 12 - 1)
def read1(path=os.environ.get("SONG1_MIDI", "/tmp/song1in/s.mid")):
    m = mido.MidiFile(path); o = []
    for tr in m.tracks:
        t = 0; on = {}; ev = []
        for x in tr:
            t += x.time
            if x.type == "note_on" and x.velocity > 0: on.setdefault(x.note, []).append(t)
            elif x.type in ("note_off", "note_on") and on.get(getattr(x, "note", -1)): a = on[x.note].pop(0); ev.append((a / m.ticks_per_beat, (t - a) / m.ticks_per_beat, x.note))
        o.append(sorted(ev))
    return o[1], o[2], o[3]
SYN, BAS, DRM = read1()
def bar1(k, hand):      # 曲1の k 小節め（1から）→ [(16分の番号, 長さ(16分), 音)]
    return [(a * 4 - (k - 1) * 16, d * 4, p) for a, d, p in SYN if (k - 1) * 4 - .01 <= a < k * 4 - .01 and (p >= 60) == (hand == "R")]
# ---- 和音: (右手で使ってよい音・和音の音・ひろげた和音・低音)
_p = lambda s: {n2m(x + "4") % 12 for x in s.split()}
CH = {"C": (_p("C D E F# G A B"), _p("C E G B D F#"), "G3 B3 E4 F#4 D5", "C2"), "Bm": (_p("B C# D E F# A"), _p("B D F# A C#"), "F#3 A3 D4 E4 C#5", "B1"), "G": (_p("G A B D E F#"), _p("G B D F# A"), "G3 B3 D4 F#4 A4", "G1"),
      "F#m": (_p("F# A B C# E D"), _p("F# A C# E"), "F#3 A3 C#4 E4 B4", "F#1"), "Em": (_p("E F# G A B D"), _p("E G B D F#"), "G3 B3 D4 F#4 B4", "E1"), "A": (_p("A B D E F# G"), _p("A D E G B"), "A3 D4 E4 G4 B4", "A1"),
      "D": (_p("D E F# A B C#"), _p("D F# A C# E"), "F#3 A3 C#4 E4 A4", "D2"), "F#7": (_p("F# G# A# B C# E"), _p("F# A# C# E B"), "F#3 A#3 C#4 E4 B4", "F#1"), "Bb": (_p("A# C D E F G A"), _p("A# D F A E"), "A3 A#3 D4 E4 F4", "A#1")}
def fit(p, pcs):      # 和音に合わない音は、いちばん近い、合う音へ
    p = int(p); return next(q for d in (0, -1, 1, -2, 2) for q in (p + d,) if q % 12 in pcs)
# ==================== 音 ====================
@functools.lru_cache(None)
def tone(fn, m, sec=1.6): return norm(getattr(HS, fn)(m, sec).astype(F))
def rel(x, d, r): n, m = int(d * SR), int(r * SR); y = x[:n + m].copy(); k = len(y) - n; y[n:] *= (np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 1.5).astype(F) if k > 0 else 1; return y
def key(m, d, v):      # サビと合間の鍵盤: パルスのシンセ＋録音のピアノの当たり
    a = rel(tone("pulse_glide", m), d, .26) * v; p = keys("knight", m, min(1, .35 + .6 * v), d + .25) * (.42 if m < 84 else .28); return mixn(a, eq(p, hp(300), pk(2600, 3, .8), hs(7000, 3)))
@functools.lru_cache(None)
def _hz(m):      # 夜の鍵盤: かすんだサイン波。録音のビブラフォンを、うすく重ねる
    u = t_(2.2); w = 1 + .0016 * np.sin(2 * np.pi * 4.6 * u + m) * np.minimum(1, u / .25); f = hz(m) * w; y = osc(f) * np.exp(-u / .75) + .34 * osc(2 * f, 1.0) * np.exp(-u / .32) + .16 * osc(3.0 * f, 2.0) * np.exp(-u / .12) + .05 * osc(5.01 * f) * np.exp(-u / .035); y = y * np.minimum(1, u / .004)
    return norm(mixn(S2(y) * .8, eq(pad(st(rec("Vibraphone", m)), int(2.2 * SR)), hp(350)) * (.3 if m < 90 else .16)))
def hazy(m, d, v): return rel(_hz(int(m)), min(1.7, d + .12), .5) * v
def felt(m, d, v): return fade(eq(keys("knight", m, min(1, .3 + .6 * v), d + .5), lp(5200), pk(300, -1.5, .8)), 1.5, 200) * v      # 朝の鍵盤: ただのピアノ
def wide(ns, d, v=1.0, fn="dark_wide", a=60, z=350): return fade(sum(pad(pan(rel(tone(fn, N_(n), 4.2), d, .5), (-.75, .55, -.3, .75, 0)[i % 5]), int((d + .5) * SR)) for i, n in enumerate(ns.split())), a, z) * .3 * v
def stab(ns, d, v=1.0):      # きざむ和音: ノコギリ波の鍵盤＋パルスのシンセ
    return fade(clip(sum(pad(mixn(pan(rel(tone("saw_keys", N_(n), 3.0), d, .07), (-.8, .6, -.3, .8, .1)[i % 5]), rel(tone("pulse_glide", N_(n) + 12), d, .06) * .35), int((d + .08) * SR)) for i, n in enumerate(ns.split())) * .34 * v, 4, .8), 1, 40)
def low(m, d, to=None): x = tone("tail_bass", int(m), 1.8); return fade(x[:int(d * SR)], 1.5, 16)
@functools.lru_cache(None)
def _gr(m, d, to):      # 前に出る低音: サイン波の体＋ノコギリ波をつぶした、ゴリッとした声
    u = t_(d); g = m + ((to - m) * np.clip((u - d * .55) / .07, 0, 1) if to is not None else 0) + 7 * np.exp(-u / .007); f = hz(g); y = osc(f) * .9; w = sweep(S2(saw(f) * .5 + saw(f * 1.004, .3) * .4), 420 + 2600 * np.exp(-u / .09), "lp", 1.1); x = clip(mixn(S2(y), eq(w, hp(110)) * .7), 7, .75); return fade(x, 1, 18)
def growl(m, d, to=None): return _gr(int(m), round(d, 4), to)
def kik(m): return fade(norm(HS.sharp_kick(m, .34).astype(F)), .1, 40)
def snare(): u = t_(.2); return fade(tin(clip(punch(mixn(S2(osc(196 + 80 * np.exp(-u / .008)) * np.exp(-u / .045)) * .5, eq(cut(smp("elec_hi_snare"), .13, 80), hp(300)) * .5, eq(cut(smp("sn_zome"), .14, 90), hp(260), pk(4600, 3, .8)) * .7), 5, 0), 4, .7), .1, 1.6, .09)[:int(.22 * SR)], .2, 80)
def rimk(): u = t_(.09); return fade(mixn(S2(osc(1080 + 500 * np.exp(-u / .003)) * np.exp(-u / .012)) * .5, eq(cut(smp("elec_wood"), .09, 60), hp(500)) * .6, eq(cut(smp("sn_dub"), .07, 45), hp(900)) * .5), .1, 40)
SN, RM = snare(), rimk(); HH = [fade(eq(cut(smp(n), .05, 36), hp(6200, 3)), .3, 18) for n in ("hat_gem", "hat_star", "hat_tap")]; OP = fade(eq(cut(smp("hat_zild"), .22, 150), hp(6000, 3)), .3, 110); CR = fade(eq(cut(smp("drum_splash_soft"), 1.8, 1200), hp(900)), .3, 900); BEL = lambda m, sec=2.0: fade(eq(st(rec("Tubular Glockenspiel", m))[:int(sec * SR)], hp(700)), 1.6, 500)
TICK = [fade(eq(cut(smp(n), .05, 34), hp(1500), lp(9000)), .2, 24) for n in ("elec_tick", "tbd_perc_tap_1")]      # 時計の「チク・タク」
def air(sec, seed=1): u = t_(sec); return fade(sweep(nz(sec + .01, seed)[:len(u)], 700 + 500 * np.sin(2 * np.pi * u / 5.3 + seed), "lp", .7), 500, 900) * .1      # 夜の空気
def suck(ns, d, fn="dark_wide"): x = wide(ns, d, 1.0, fn); return fade(x[::-1][-int(d * SR):] * (np.linspace(0, 1, int(d * SR)) ** 1.6)[:, None].astype(F), 5, 25)      # 逆回しに吸いこまれる和音
# ==================== 曲1の弾き方を置く ====================
AC = (1.0, .74, .86, .76, .94, .72, .88, .8, .98, .74, .86, .76, .92, .74, .9, .84)
class Part:
    def __init__(s, song, seed=5): s.s, s.R, s.KT = song, np.random.default_rng(seed), []
    def P(s, *a, **k): s.s.put(*a, **k)
    def see(s, b, n=1): q = s.s; return q.t(b + n + 1) > q.o and q.t(b) < q.o + q.n / SR      # 一部だけを作る時: その小節が、見える所か
    def rh(s, tr, bar, src, c, snd=key, g=0.0, tp=-2, lo=0, hi=200, a=0, z=16, w=.5, thin=0, dmin=1.0):      # 曲1の右手の src 小節めを、bar に。a〜z の16分だけ・thin＝重なる音を上から何個まで
        if not s.see(bar): return
        q16 = s.s.b / 4; E = {}
        for q, d, p in bar1(src, "R"):
            if a - .3 <= q < z - .3 and lo <= p + tp <= hi: E.setdefault(round(q), []).append((q, d, fit(p + tp, CH[c][0])))
        T = [max(n for _, _, n in v) for v in E.values()] or [0]; h0, h1 = min(T), max(T)
        for k, v in E.items():
            v = sorted(v, key=lambda e: -e[2]); v = v[:thin] if thin else v
            for j, (q, d, n) in enumerate(v): vel = AC[k % 16] * (.8 + .2 * (n - h0) / max(1, h1 - h0)) * (1 if j == 0 else .72); s.P(tr, snd(n, max(d, dmin) * q16, vel), s.s.t(bar, q) + s.R.normal(0, .0025) + j * .003, g + 20 * np.log10(vel) * .5 + s.R.normal(0, .4), w * ((n - 76) / 20) + (.12 if j % 2 else -.12))
    def lh(s, tr, bar, src, c, snd=key, g=0.0, tp=-2, a=0, z=16):      # 曲1の左手（和音の下の音）: 新しい和音の音へ
        if not s.see(bar): return
        q16 = s.s.b / 4
        for q, d, p in bar1(src, "L"):
            if a - .3 <= q < z - .3: n = fit(p + tp, CH[c][1]); vel = AC[round(q) % 16] * .8; s.P(tr, snd(n, max(d, 1.2) * q16, vel), s.s.t(bar, q) + s.R.normal(0, .003), g + s.R.normal(0, .4), -.3 + .015 * (n - 48))
    def pad(s, tr, bar, c, bars=1.0, g=0.0, fn="dark_wide", v=1.0): s.see(bar, bars) and s.P(tr, wide(CH[c][2], bars * 16 * s.s.b / 4, v, fn), s.s.t(bar), g)
    def bass(s, tr, bar, c, ev, g=0.0, snd=low):      # "番号:何度か（根音からの半音）:長さ"
        if not s.see(bar): return
        r = N_(CH[c][3]); q16 = s.s.b / 4
        for e in ev.split(): q, o, d, *to = e.split(":"); s.P(tr, snd(r + int(o), float(d) * q16, *([r + int(to[0])] if to else [])), s.s.t(bar, float(q)) + s.R.normal(0, .002), g + (0 if float(q) % 4 == 0 else -1.2))
    def dr(s, bar, c, k="", sn="", rm="", h="", op="", g=0.0, kt=True):      # 太鼓: 16文字の型。大文字＝強く
        L_ = lambda p: [(i, x) for i, x in enumerate(p) if x != "."]; r = N_(CH[c][3])
        for i, x in L_(k): s.P("kick", kik(r if r >= 30 else r + 12), s.s.t(bar, i), g + {"X": 0, "x": -2.5, "o": -7}[x]); s.KT.append(s.s.t(bar, i)) if kt and x != "o" else None
        for i, x in L_(sn): s.P("sn", SN, s.s.t(bar, i) + s.R.normal(0, .001), g + {"X": 0, "x": -6, "o": -14}[x])
        for i, x in L_(rm): s.P("rim", RM, s.s.t(bar, i) + s.R.normal(0, .002), g + {"X": 0, "x": -5, "o": -11}[x], .25)
        for i, x in L_(h): s.P("hat", HH[i % 3], s.s.t(bar, i) + s.R.normal(0, .0015), g + {"X": 0, "x": -4, "o": -9}[x] + s.R.normal(0, .7), (-1) ** i * .4)
        for i, x in L_(op): s.P("op", OP, s.s.t(bar, i), g + (0 if x == "X" else -4), .25)
