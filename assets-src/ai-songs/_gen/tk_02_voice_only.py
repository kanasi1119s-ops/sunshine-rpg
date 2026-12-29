#!/usr/bin/env python3
# 特徴のためし 2「声だけの曲」（仮・17秒）— 太鼓も、低音も、和音も、ぜんぶテトの声。116・ハ短調
# 2026-12-29 11:06「多分、曲に特徴が一切ないからつまらない」→ 1つの曲に、1つの特徴だけ。音は少なく、特徴を、いちばん前に出す
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
import neo
BPM = 116; s = Song(BPM, 9, tail=.6); q16 = s.b / 4; T = Teto(); R = np.random.default_rng(2); TOT = s.n / SR; t = s.t
N_ = lambda n: float(n2m(n) if isinstance(n, str) else n); P = lambda *a, **k: s.put(*a, **k)
def LP(bar, ws, ps, st_, fl={}, end=3, gap=3.4):
    W_, P_ = ws.split(), ps.split(); assert len(W_) == len(P_) == len(st_), (ws, len(W_), len(P_), len(st_)); return [(t(bar, a), min((st_[i + 1] - a) if i + 1 < len(st_) else end, gap if i + 1 < len(st_) else 99) * q16 * .95, N_(p), w, fl.get(i, "")) for i, (w, p, a) in enumerate(zip(W_, P_, st_))]
# ---- 太鼓（声）
def onset(x, th=.12): a = np.abs(st(x)).max(1); return max(0, int(np.argmax(a > th * a.max())) - 60)
def one(w, n, d, kind="cool", mode="", **o): x = st(T.sing([(.12, d, n, w, o.pop("fl", ""))], d + .5, kind, mode=mode, **o)); return x[onset(x):]
bo = one("ぼ", "C3", .2, mode="beast", formant=.74, fl="0")[:int(.3 * SR)]; KICK = glide(norm(bo), 1.25, .42)[:int(.34 * SR)]; pu = one("ぷ", "C4", .08, "clear", "whisper")[:int(.05 * SR)]
KICK = fade(clip(mixn(eq(norm(KICK), lp(1400), pk(58, 11, .7), pk(300, -5, .8)), eq(norm(pu), hp(900)) * .28), 5, .7), .5, 120)
ka, pa = one("か", "C4", .12, "clear", "whisper")[:int(.13 * SR)], one("ぱ", "G4", .1, "cute")[:int(.1 * SR)]; SNARE = fade(tin(clip(punch(mixn(eq(norm(ka), hp(500), pk(2200, 4, .7)), eq(norm(pa), hp(160)) * .55), 5, 0), 5, .6), .12, 1.4, .08)[:int(.24 * SR)], .3, 90)
tsu, chi, shi = one("つ", "C4", .08, "clear", "whisper"), one("ち", "C4", .08, "clear", "whisper"), one("し", "C4", .3, "clear", "whisper"); HAT = [fade(eq(norm(x)[:int(d * SR)], hp(4200, 3)), .4, z) for x, d, z in ((tsu, .06, 30), (chi, .045, 24), (shi, .22, 110))]
def beat(bar, k=(0, 6, 7, 10), sn=(4, 12), h=True, a=0, z=16, v=0.0):
    [P("kick", KICK, t(bar, q), v + (0 if q % 4 == 0 else -2)) for q in k if a <= q < z]; [P("snare", SNARE, t(bar, q), v) for q in sn if a <= q < z]
    if h: [P("hat", HAT[2] if i in (14,) else HAT[i % 2], t(bar, i), v + (0, -8, -3, -7)[i % 4], (-1) ** i * .25) for i in range(a, z) if i not in (4, 12, 15)]
# ---- 低音（巨人の声）: ボン ボ ボン
def giant(bar, ev, v=0.0):
    N = [(t(bar, q), d * q16 * .94, N_(n), w, fl) for q, d, n, w, fl in ev]; x = st(T.sing(N, TOT, "cool", mode="beast", formant=.76, seed=3)); s.put("giant", x, 0.0, v)
G1 = ((0, 1.7, "C2", "ぼ", "0"), (3, .9, "C2", "ぼ", "0"), (4, 1.8, "Eb2", "ぼ", "0"), (7, .9, "F2", "ぼ", "0"), (8, .9, "F#2", "ぼ", "0"), (9, 2.6, "G2", "ぼ", "/"), (13, .9, "Bb1", "ぼ", "0"), (14, 1.7, "B1", "ぼ", "/"))
G2 = ((0, 1.7, "Ab1", "ぼ", "0"), (3, .9, "Ab1", "ぼ", "0"), (4, 1.8, "C2", "ぼ", "0"), (7, .9, "Eb2", "ぼ", "0"), (8, 1.8, "G1", "ぼ", "0"), (11, .9, "G2", "ぼ", "0"), (12, 1.5, "G1", "ぼ", "0"), (14, 1.7, "B1", "ぼ", "/"))
# ---- 和音（声の合唱）
def chord(bar, q, d, ch, w="あ", v=0.0, tr="chor"):
    for i, n in enumerate(ch.split()): x = st(T.sing([(.12, d * q16 * .95, N_(n), w, "0")], d * q16 + .55, ("soft", "cute", "clear", "cool")[i % 4], seed=20 + i, formant=(1.02, 1.12, 1.0, .95)[i % 4])); P(tr, x, t(bar, q) - .12, v, (-.85, .85, -.4, .45)[i % 4])
# ---- 歌
KW, KS = "こ れ も わ た し の こ え", [0, 1, 2, 4, 6, 8, 9, 10, 12]
L1 = LP(0, KW, "G4 G4 C5 Eb5 Eb5 C5 C5 F5 G5", KS, {}, 3); L2 = LP(2, KW, "G4 G4 C5 Eb5 Eb5 C5 C5 F5 G5", KS, {7: "!"}, 3); L3 = LP(4, KW, "G4 G4 C5 Eb5 Eb5 C5 C5 F5 G5", KS, {7: "!"}, 3)
L4 = LP(6, "ぜ ん ぶ わ た し の こ え", "G4 G4 C5 G5 G5 Eb5 Eb5 F5 G5", KS, {3: "!", 7: "!"}, 4) + LP(7, "ぜ ん ぶ ぜ ん ぶ ぜ ん ぶ", "G4 G4 C5 C5 C5 F5 F5 F5 Bb5", [3, 4, 6, 7, 8, 10, 11, 12, 14], {8: "!"}, 1.8)
LEAD = st(T.sing(L1 + L2 + L3 + L4, TOT, "clear", seed=2, sCons=2.2, hCons=2.6)); DL, DR = [st(T.sing(L4, TOT, k, seed=sd, glide=g, sCons=2.0, hCons=2.4)) for k, sd, g in (("clear", 3, .06), ("cute", 4, .035))]
LOW = [st(T.sing([(a, d, p - x, w, "") for a, d, p, w, f in L4], TOT, k, seed=5 + i, sCons=2.0, hCons=2.4)) for i, (x, k) in enumerate(((12, "cool"), (5, "soft")))]
if __name__ == "__main__" and "words" in sys.argv: q = vox(LEAD); [print(a, words(q, max(0, t(a) - .2), t(a + 2))) for a in (0, 2, 4, 6)]
# ---- 並べる
beat(1, (0, 3, 6, 10, 11), (4, 12)); [P("hat", HAT[1], t(1, 13 + k * .5), -3 + k * .6, (-1) ** k * .5) for k in range(4)]; P("snare", SNARE, t(1, 15), -1); P("snare", SNARE, t(1, 15.5), 0)
beat(2, (0, 6, 10), (4, 12), v=-1); beat(3, (0, 6, 7, 10), (4, 12), v=-1); giant(3, G1[:6] + ((13, 2.7, "G2", "わ", "V"),))
beat(4, (0, 6, 10), (4, 12), v=-1); giant(4, G1, -1); beat(5, (0, 6, 7, 10), (4, 12), v=-1); giant(5, G2, -1)
for q, d, c, w in ((0, 2.6, "C4 Eb4 G4 Bb4", "た"), (3, 2.6, "C4 Eb4 G4 Bb4", "ら"), (6, 1.7, "C4 F4 Ab4 Bb4", "ら"), (8, 2.6, "B3 F4 G4 D5", "た"), (11, .9, "B3 F4 G4 D5", "ら"), (12, 3.6, "D4 F4 Ab4 B4", "あ")): chord(5, q, d, c, w, 2)
beat(6, (0, 3, 6, 10, 11), (4, 12)); beat(7, (0, 3), (4, 8, 12), h=False); giant(6, G1); giant(7, ((0, 3.6, "Ab1", "ぼ", "0"), (4, 2.8, "Ab1", "ぼ", "0"), (8, 2.8, "G1", "ぼ", "0"), (12, 1.6, "G1", "ぼ", "0"), (14, 1.6, "B1", "ぼ", "0")))
for q, d, c, w in ((0, 5.6, "C4 Eb4 G4 Bb4", "あ"), (6, 5.4, "C4 F4 Ab4 Bb4", "あ"), (12, 3.7, "D4 F4 Bb4 C5", "あ")): chord(6, q, d, c, w)
for q, d, c, w in ((0, 3.6, "C4 Eb4 Ab4 C5", "あ"), (4, 2.8, "C4 Eb4 Ab4 C5", "あ"), (8, 2.8, "D4 F4 G4 B4", "あ"), (12, 1.6, "D4 F4 G4 B4", "あ"), (14, 1.6, "F4 G4 B4 D5", "あ")): chord(7, q, d, c, w)
E8 = t(8); P("kick", KICK, E8, 1); P("snare", SNARE, E8, -2); giant(8, ((0, 1.6, "C2", "ぼ", "0"),)); chord(8, 0, 1.4, "C4 Eb4 G4 C5", "ぱ", 2); P("tail", st(T.sing([(.12 + i * .16, .13 if i < 5 else .3, 60, w, "0") for i, w in enumerate("ぜ ん ぶ わ た し".split())], 1.6, "soft", mode="whisper", sCons=2.2)), E8 + .55, 0, 0)
def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a; X = {k: pad(st(v), s.n) for k, v in s.T.items()}
M = {"kick": lv(X["kick"], -18), "snare": lv(rv(X["snare"], .06, .7, lo=500), -20.5), "hat": lv(rv(X["hat"], .05, .6), -31), "giant": lv(body(eq(clip(X["giant"] / np.abs(X["giant"]).max(), 4, .8), hp(38), lp(4200), pk(68, 7, .7)), 1.0), -16.5), "chor": lv(rv(ott(eq(X["chor"], hp(180), pk(800, -4, .8), hs(5000, 3)), .3), .1, 1.4, lo=400), -20), "tail": lv(eq(X["tail"], hp(300)), -20)}
sub = eq(shift(X["giant"], -12), hp(30, 3), lp(105, 4)); M["giant"] = M["giant"] + lv(clip(sub / (np.abs(sub).max() + 1e-9), 6, .8), -19)
ld = lv(eq(st(vox(LEAD)), pk(2700, -2, .7), hs(5500, -1.5)), -13); dbl = pan(lv(eq(st(vox(DL, 4, .4)), hp(230)), -18), -.9) + pan(lv(eq(st(vox(DR, 4, .4)), hp(230)), -18), .9); lo = pan(lv(eq(st(vox(LOW[0], 3, .3)), hp(120)), -19), -.35) + pan(lv(eq(st(vox(LOW[1], 3, .3)), hp(200)), -19), .35)
vo = ld + dbl * dB(-3) + lo * dB(-2); vo = vo + hall(vo, 1.2, 20, 420, 7500)[:s.n] * .05
mx = s.duck(M["giant"], [t(b, q) for b, L_ in ((3, (0, 6, 7, 10)), (4, (0, 6, 10)), (5, (0, 6, 7, 10)), (6, (0, 3, 6, 10, 11)), (7, (0, 3)), (8, (0,))) for q in L_], .5, .015, .05) + clip(M["kick"] + M["snare"], 1.5, .5) + M["hat"] + M["chor"] + M["tail"]
g = s.ramp([(0, 0), (t(2) - .02, 0), (t(2), -5), (t(2, 14), -5), (t(3) - .02, 1), (t(4) - .02, 1), (t(4), -5), (t(4, 14), -5), (t(5) - .02, 1), (t(6) - .02, 1), (t(6), -3.5), (t(6, 14), -3.5), (t(7) - .02, -1), (s.n / SR, -1)]); mx = mx * g
if __name__ == "__main__" and "mix" in sys.argv: y = master(fade(mx + vo, 1, 400), -13.5, tone=[pk(900, -2.5, .7), hs(8000, 2.5)], bal=LIKED, wide=-8.0); sf.write(sys.argv[sys.argv.index("mix") + 1], y, SR, subtype="PCM_24"); print("長さ", round(len(y) / SR, 1))
