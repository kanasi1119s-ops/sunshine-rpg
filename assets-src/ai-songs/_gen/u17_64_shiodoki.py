#!/usr/bin/env python3
# U17-64「潮時」（仮）— 歌なしのポストロック（ギター2本の7拍子 × 7拍子＋16分1つ）。144・ニ長調（DADGAD のギター）。637拍・約4分30秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」の4曲め（題材・ジャンルは、こちらで決めた）
# 物語: ふたつの島。月に一度の大潮の日だけ、海の底に道が出て、歩いて会いに行ける。1度め、2度め。そして3度めの大潮で、ひとりが、もどらないことにする。
# この曲だけのもの:
#   ① 左のギターは「太陽」: 16分28こ（7拍）で1まわり。右のギターは「月」: 同じ旋律のまま、16分29こで1まわり。28:29 は、太陽の1日（24時間）と、月の1日（24時間50分28秒）の長さの比（1.03571 と 1.03505）
#   ② だから右のギターは、1まわりごとに16分1つずつ遅れて、太陽29まわり＝月28まわりで、また、ぴったり重なる（＝大潮。203拍・84.6秒）。曲の長さは、ちょうど大潮3回ぶん。大きな山は、2本が重なる時にだけ来る
#   ③ 月の頭でベル、太陽の頭でバスドラが鳴るので、ふたりの遠さが、時間の間（ま）で聞こえる。いちばん遠い時は、その2つの音だけになる
#   ④ 上で鳴る音は5つだけで、和音の色は低音だけが変える。どれだけずれても、にごらない
#   ⑤ 最後の大潮のあとは、右のギターも28こになって、ずれなくなる（もどらない）
# 使わないもの: 上がっていく効果音・クラップ・オーケストラの楽器・上下になぞるだけのアルペジオ・ギターの chorus とビブラート
# 使い方: python3 u17_64_shiodoki.py render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | json 出力.json
from pk_lib import *
TITLE = "潮時（仮）"; BPM = 144; GT.TU.update({6: 38, 5: 45, 4: 50, 3: 55, 2: 57, 1: 62})      # レ・ラ・レ・ソ・ラ・レ
LP = [("ふたつの島", 4), ("沖", 8), ("小潮", 5), ("月がふくらむ", 8), ("もうすぐ", 4), ("道", 8), ("歩く", 6), ("遠い月", 6), ("もう一度", 9), ("二度めの道", 8), ("引きかえす", 6), ("ふたつの音", 6), ("潮が引く", 9), ("もどらない", 4)]
SC = [(n, l * 7 / 4) for n, l in LP]; KIND = {"ふたつの島": "intro", "道": "chorus", "二度めの道": "chorus", "もどらない": "outro", "小潮": "bridge", "遠い月": "bridge", "ふたつの音": "bridge", "歩く": "verse", "沖": "verse"}
LO = {}; _l = 0
for n, l in LP: LO[n] = _l; _l += l
NL = _l; WORK = os.environ.get("WORK", "/tmp/song64"); s = Song(BPM, 160, WORK, pre=1, tail=6.0, seed=64); AT = {n: LO[n] * 7 / 4 for n, _ in LP}; T = lambda l: l * 7.0; FIN = lambda n: (LO[n] + dict(LP)[n]) * 7.0; assert abs(28 * 7.25 - 29 * 7) < 1e-9
for n, p in dict(gs=42, gm=138, wl=135, wr=134, ac=59, ld=48, oc=136, bs=22, bd=23, sub=36, pno=62, cp=70, bell=113, gm2=140, air=84, dp=85, glow=101).items(): s.use(n, p)
s.use("dr", "naked")
def spread(D): return {l: c for n, t in D.items() for l, c in zip(range(LO[n], LO[n] + dict(LP)[n]), t.split("|") if len(t.split("|")) == dict(LP)[n] else 1 / 0)}
CHD = spread({
    "ふたつの島": "D5|D5|D5|D5", "沖": "Dadd9|Dadd9|Cmaj9#11|Cmaj9#11|Gmaj9|Gmaj9|D/F#|A9sus4", "小潮": "Bm11|Bm11|Gmaj9|Em11|Em11", "月がふくらむ": "Gmaj9|A9sus4|Bm11|Bm11|Gmaj9|A9sus4|Cmaj9#11|Cmaj9#11", "もうすぐ": "Em11|F#m7|Gmaj9|A9sus4",
    "道": "Dadd9|Dadd9|Bm11|Bm11|Gmaj9|Gmaj9|Cmaj9#11|A9sus4", "歩く": "Bm11|F#m7|Gmaj9|D/F#|Em11|A9sus4", "遠い月": "Gmaj9|Gmaj9|Em11|Em11|Cmaj9#11|Cmaj9#11", "もう一度": "Bm11|A9sus4|Gmaj9|Gmaj9|Em11|F#m7|Gmaj9|A9sus4|A9sus4",
    "二度めの道": "Gmaj9|A9sus4|Bm11|D/F#|Gmaj9|A9sus4|Cmaj9#11|Cmaj9#11", "引きかえす": "Dadd9|Cmaj9#11|Gmaj9|Gmaj9|Em11|Em11", "ふたつの音": "D5|D5|Bm11|Bm11|Gmaj9|Gmaj9", "潮が引く": "Em11|F#m7|Gmaj9|A9sus4|Bm11|Cmaj9#11|Dadd9|Em11|A9sus4", "もどらない": "Dadd9|Dadd9|Dadd9|Dadd9"})
for b in range(160): s.CH[b] = CHD[min(NL - 1, int(b * 4 / 7))]
ch = lambda l: CHD[min(NL - 1, max(0, int(l)))]
vc = Kit(BPM, [("x", 1)], {}, "/tmp/pk64", seed=64)      # 和音の置き方だけを借りる
def rt(l, lo=33): r = split_(ch(l))[3]; return lo + (r - lo) % 12
# 上で鳴る音は、レ・ミ・ファ♯・ラ・シの5つだけ。和音の色は、低音（根音）だけで変える（2本のギターが、どれだけずれても、にごらないように）
UPP = {"D5": "Dadd9", "Dadd9": "Dadd9", "D/F#": "Dadd9", "Gmaj9": "Bm7", "Em11": "E7sus4", "Cmaj9#11": "Bm11", "A9sus4": "E7sus4", "F#m7": "E9sus4", "Bm11": "Bm11"}
SHL = {"D5": "0-0-0-2-0-0", "Dadd9": "0-0-0-2-5-4", "Gmaj9": "5-5-x-4-5-4", "Cmaj9#11": "x-3-2-4-5-2", "Bm11": "x-2-0-4-5-4", "Em11": "2-2-2-4-5-2", "F#m7": "4-x-2-2-0-4", "A9sus4": "x-0-2-2-5-2", "D/F#": "4-0-0-2-5-4"}
SHR = {"D5": "0-0-0-x-x-x", "Dadd9": "0-0-0-x-x-x", "Gmaj9": "5-5-5-x-x-x", "Cmaj9#11": "x-3-5-x-x-x", "Bm11": "x-2-4-4-x-x", "Em11": "2-2-2-x-x-x", "F#m7": "4-x-4-x-x-x", "A9sus4": "x-0-2-2-x-x", "D/F#": "4-0-0-x-x-x"}
# ============ 太陽と月のギター ============
# (16分の何番め, 弦, フレット, 強さ)。上の線は ラ・シ・ファ♯・ラ・レ・シ・ラ・ファ♯・ミ（まん中がいちばん高い）。あいだに、開いた弦が鳴る
R1 = [(0, 1, 7, 12), (1, 3, 4, -14), (2, 2, 0, -8), (3, 1, 9, 8), (5, 2, 0, -12), (6, 1, 4, 6), (8, 3, 4, -10), (9, 2, 5, -4), (10, 1, 7, 8), (12, 2, 0, -12), (13, 1, 12, 14), (15, 2, 5, -6), (16, 1, 9, 6), (18, 4, 7, -8), (19, 2, 0, -12), (20, 1, 7, 6), (22, 1, 4, 4), (24, 2, 5, -6), (26, 1, 2, 2), (27, 2, 0, -14)]
R2 = [(0, 1, 7, 12), (1, 1, 7, -8), (2, 2, 5, -8), (3, 1, 9, 8), (4, 1, 9, -10), (6, 1, 12, 12), (7, 2, 9, -8), (9, 1, 9, 6), (10, 1, 7, 8), (11, 1, 7, -8), (13, 1, 4, 8), (14, 2, 5, -8), (16, 1, 7, 10), (17, 2, 9, -8), (18, 1, 9, 4), (19, 1, 9, -8), (20, 1, 14, 14), (22, 1, 12, 6), (23, 2, 9, -10), (24, 1, 9, 6), (26, 1, 7, 2), (27, 2, 5, -10)]
R3 = [(0, 1, 7, 12), (2, 1, 7, -6), (3, 1, 12, 10), (5, 1, 12, -8), (6, 1, 9, 6), (8, 1, 14, 14), (10, 1, 14, -6), (11, 1, 12, 6), (13, 1, 16, 12), (15, 1, 12, 2), (16, 1, 14, 10), (18, 1, 9, 2), (19, 1, 9, -8), (20, 1, 12, 8), (22, 1, 7, 6), (24, 1, 9, 6), (26, 1, 4, 2)]
G_ = {"gs": s.gtr("gs", 641), "gm": s.gtr("gm", 642), "ac": s.gtr("ac", 643)}
def riff(st, t0, R, v, top=True, n=28, thin=1.0, only=None):
    """1まわりを弾く。only＝上の線だけ（数字の高い音）"""
    g = G_[st]; L = [x for x in R if not only or x[3] >= 0]
    for j, (i, stn, f, a) in enumerate(L):
        nx = next((y[0] for y in L[j + 1:] if y[1] == stn), n + 2); d = min(6, nx - i) / 4 * .98; g.note(t0 + i / 4, d, stn, f, v + a * thin)
def sun(l, v=88, R=R1, st="gs", **o): riff(st, T(l), R, v, **o)
def moon(j, v=88, R=R1, st="gm", **o): riff(st, j * 7.25, R, v, n=29, **o)
RL = lambda l: R1 if l < 29 else R2 if l < 58 else R3
def moons(a, z): return [j for j in range(0, 84) if T(a) - 1e-6 <= j * 7.25 < T(z) - 1e-6]      # この間に始まる月
MO = {}
def vol(l, D): return next(v for (a, z), v in D.items() if a <= l < z)
DV = {(0, 4): 90, (4, 12): 86, (12, 17): 76, (17, 25): 86, (25, 29): 92, (29, 37): 96, (37, 43): 86, (43, 49): 72, (49, 58): 88, (58, 66): 98, (66, 72): 82, (72, 78): 0, (78, 87): 78, (87, 92): 92}
for l in range(NL):
    v = vol(l, DV)
    if v == 0: continue
    if 78 <= l < 87: v = 66 + (l - 78) * 3.6
    sun(l, v, RL(l) if l < 87 else R1, only=l in range(43, 49) or 78 <= l < 81)
for j in range(84):
    l = j * 7.25 / 7; v = vol(min(NL - 1, l), DV)
    if v == 0 or l >= 87 - 1e-6: continue
    if 78 <= l < 87: v = 66 + (l - 78) * 3.6
    moon(j, v - 2, R1 if j < 28 else R2 if j < 56 else R3, only=43 <= l < 49 or 78 <= l < 81)
for l in range(87, 90): sun(l, 92 - (l - 87) * 8, R1, st="gm")      # もどらない: 月も28こになって、ずれない
# ============ 月のベルと、太陽の太鼓 ============
for j in range(1, 84):
    l = j * 7.25 / 7; lo_ = ch(l); q = j * 7.25
    if l < 87 - 1e-6 and not 29 <= l < 37 and not 58 <= l < 66: s.add("bell", q, 2.5, 74 if 72 <= l < 78 else 81, 92 if 72 <= l < 78 else 70 if 43 <= l < 49 or 12 <= l < 17 else 60)
# ============ ドラム（7拍＝28この目） ============
DP = {"light": dict(K="o.........x.....o...........", S="............................", H="x...x...x...x...x...x...x...", SS="........o...........o......."),
      "half": dict(K="o.....x...o.....o.........x.", S="........o...........o..-..-.", H="x.-.x.-.x.-.x.-.x.-.x.-.x.-."),
      "drive": dict(K="o..o..o...o.....o..o..o...x.", S="....o.-.....o..-....o..-o...", H="x.x.x.x.x.x.x.x.x.x.x.x.x.x."),
      "path": dict(K="o..o..o.....o...o..o......o.", S="........o..-..-.....o..-.-o.", RD="x...x...x...x...x...x...x..."),
      "path2": dict(K="o.....oo..o.....o..o..o...o.", S="........O..-..-.....O.-...OO", RB="o...o...o...o...o...o...o..."),
      "big": dict(K="o.....o...o.o...o.....o.o...", S="....o.......o.......o...o...", RD="x.x.x.x.x.x.x.x.x.x.x.x.x.x."),
      "tom": dict(T4="o.....x.....o...o.....x.x...", T3="...x.....x.....x....x.....x.", K="o...............o...........", S="............................"),
      "roll": dict(S="x...x...x...x...x.x.x.x.x.x.", K="o...o...o...o...o...o...o...", T4="............................")}
def dr7(l, name, v=1.0, crash=None, **more):
    R = s.R("dr7", l, name)
    for I, pat in {**DP[name], **more}.items():
        assert len(pat) == 28, (I, len(pat), pat)
        for i, c in enumerate(pat):
            if c != ".": s.hit("dr", T(l) + i / 4 + R.normal(0, .004), I, float(np.clip({"O": 122, "o": 112, "x": 90, "-": 50}[c] * v * (1.05 if i in (0, 16) else 1) + R.normal(0, 3), 12, 127)))
    if crash: s.hit("dr", T(l), crash, 104 * v)
def bass7(l, pat, v=98, st="bs", lo=33):
    """r 根音・R 1オクターブ上・5 5度・4 4度上・2 9度・n 次の根音へ近づく・- のばす"""
    r = rt(l, lo); nr = rt(min(NL - 1, l + 1), lo); i = 0; R = s.R(st, l, pat); assert len(pat) == 28, (len(pat), pat)
    while i < 28:
        L = 1
        while i + L < 28 and pat[i + L] == "-": L += 1
        if pat[i] != ".": p = {"r": r, "R": r + 12, "5": r + (3 if ch(l) in ("D/F#", "F#m7") else 7), "4": r + 5, "2": r + 14, "3": r + (3 if 3 in split_(ch(l))[1] else 4), "n": nr + (2 if nr <= r else -2)}[pat[i]]; s.add(st, T(l) + i / 4 + R.normal(0, .004), L / 4 * .95, p, v + (8 if i in (0, 16) else 0) + R.normal(0, 2.5))
        i += L
B7 = ["r-----R--.r-----r-----5---n-", "r-----5---R-----r-----R---n-", "r--r--R---5-----r--r--R-5-n-", "r-----R-2-R---5-r-----5-R-n-"]
def pad(st, l, v, n=3, lo=57, hi=73, d=1): p = vc.voice(UPP[ch(l)], st, lo, hi, n); [s.add(st, T(l), 7 * d * .985, x, v) for x in p]
def hits(st, l, L, v, n=4, lo=57, hi=76): p = vc.voice(UPP[ch(l)], st, lo, hi, n); [s.add(st, T(l) + i / 4, d / 4 * .95, x, v + a) for i, d, a in L for x in p]
walls = {"wl": s.gtr("wl", 644), "wr": s.gtr("wr", 645)}
def wall(l, L, v=104, st="wl", **o): sh = (SHL if st == "wl" else SHR)[ch(l)]; [walls[st].strum(T(l) + i / 4, d / 4 * .97, sh, dn, v + a, .010) for i, d, a, dn in L]
def acst(l, pat, v=88): sh = SHL[ch(l)]; [G_["ac"].strum(T(l) + i / 4, max(.3, (next((j for j in range(i + 1, 28) if pat[j] != "."), 28) - i) / 4 * .97), sh, "D" if x in "Dd" else "U", v + (8 if x in "DU" else -6), .016) for i, x in enumerate(pat) if x != "."]
def sing(st, l, txt, v=100, sl=None):
    """長い旋律: 音:長さ（拍）、1まわり7拍。/n＝n半音下からすべり上げる"""
    t = 0.0; g = s.g.setdefault(st, []) and s.g[st][0] if st in s.g and s.g[st] else s.gtr(st, 646)
    for k_ in txt.split():
        n, L = k_.rsplit(":", 1); d = float(L.rstrip("+-")); q = n.split("/"); a = 8 if L.endswith("+") else -10 if L.endswith("-") else 0
        if n != "r":
            p = n2m(q[0]); C = [(x, p - GT.TU[x]) for x in (1, 2, 3, 4) if 2 <= p - GT.TU[x] <= 19]; x, f = min(C, key=lambda y: abs(y[1] - 9) + (y[0] > 2) * 2); sl_ = float(q[1]) if len(q) > 1 else 0
            if st == "oc": x, f = (4, p - 50) if p - 50 <= 12 else (3, p - 55); g.note(T(l) + t, d * .97, x, f, v + a, sl_, .07 if sl_ else 0); y = 2 if x == 4 else 1; g.note(T(l) + t + .004, d * .97, y, p + 12 - GT.TU[y], v + a - 4, sl_, .07 if sl_ else 0)
            else: g.note(T(l) + t, d * .98, x, f, v + a, sl_, .09 if sl_ else 0)
        t += d
    assert abs(t - 7) < 1e-6, (l, t, txt)
# ---- 1. ふたつの島 / 2. 沖 ----
for l in range(4): s.add("sub", T(l), 6.6, 38, 58 + l * 5) if l >= 2 else 0
s.hit("dr", 0, "K", 86); [s.hit("dr", T(l), "K", 70 + l * 4) for l in (1, 2, 3)]
for i in range(8):
    l = LO["沖"] + i; bass7(l, B7[i % 4] if i >= 2 else "r-----------------------5-n-", 90 + i); pad("air", l, 62 + i); pad("dp", l, 60 + i * 2, n=2, lo=57, hi=70); i >= 2 and dr7(l, "light" if i < 5 else "half", .74 + i * .02, **({"T4": "......................o.o.oo"} if i == 7 else {}))
# ---- 3. 小潮（近づかない。ピアノが、すき間に1つずつ） ----
for i in range(5):
    l = LO["小潮"] + i; pad("dp", l, 62, n=3, lo=57, hi=73); s.add("sub", T(l), 6.8, rt(l), 76); [s.add("pno", T(l) + t, d, n2m(p), v) for t, d, p, v in (((2, 4.8, "F#4", 66), (3.5, 3.4, "D5", 72), (5.75, 2, "A4", 60)), ((2, 4.8, "E4", 66), (4.25, 2.6, "B4", 70)), ((1.5, 5.3, "F#4", 68), (3.5, 3.4, "D5", 74), (5, 2, "E5", 66)), ((2, 4.8, "A4", 66), (4.25, 2.6, "D5", 72)), ((1.5, 5, "B4", 66), (3.75, 3, "F#4", 62)))[i]]
    dr7(l, "light", .52, SS="............................")
# ---- 4. 月がふくらむ / 5. もうすぐ ----
for i in range(8):
    l = LO["月がふくらむ"] + i; bass7(l, B7[(i + 1) % 4], 94 + i); pad("dp", l, 66 + i, n=3, lo=57, hi=73); pad("air", l, 62 + i); dr7(l, "half" if i < 4 else "drive", .82 + i * .02, "C2" if i in (0, 4) else None); i >= 4 and acst(l, "D.....u.D...d.u.D.....u.D.u.", 78 + i)
for i, t in ((2, "r:3 F#5:1.5 E5:.5 D5:2"), (3, "B4:3 r:4"), (6, "r:2 E5:1.5 F#5:.5 A5:3"), (7, "F#5:2.5 E5:.5 D5:2 B4:2")): sing("ld", LO["月がふくらむ"] + i, t, 88 + i)
for i in range(4):
    l = LO["もうすぐ"] + i; bass7(l, ("r-r-r-r-r-r-r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-r-r-r-r-r-r-r-n-")[i % 2], 94 + i * 3); dr7(l, "tom" if i < 2 else "roll", .84 + i * .06, **({"T3": "................x...x.x.x.xx", "T4": "....................o.o.oooo"} if i == 3 else {})); pad("dp", l, 74 + i * 3, n=3, lo=57, hi=74); acst(l, "D...d.u.D...d.u.D.u.D.u.DuDu", 84 + i * 2); wall(l, [(0, 27.5, 0, "D")], 84 + i * 6, "wl"); i >= 2 and hits("gm2", l, [(0, 28, 0)], 80 + i * 4)
# ---- 6. 道（大潮1。2本のギターが、ぴったり重なって始まる） ----
W1 = [(0, 6, 8, "D"), (6, 4, -4, "D"), (10, 6, 2, "D"), (16, 6, 6, "D"), (22, 4, -4, "D"), (26, 2, -8, "U")]; W2 = [(0, 10, 8, "D"), (10, 6, 0, "D"), (16, 8, 6, "D"), (24, 4, -2, "D")]
MA = ["F#5/2:3+ A5:1.5 F#5:.5- E5:2", "D5:2.5 E5:.5- F#5:2 A4:2", "D5:3+ F#5:1.5 E5:.5- D5:2", "B4:2 D5:1 E5/2:4+", "F#5/2:3+ E5:1.5 D5:.5- B4:2", "D5:2.5+ E5:.5- F#5:2 E5:2", "E5:3 F#5:2 A5/2:2+", "E5:4.5 r:2.5"]
for i in range(8):
    l = LO["道"] + i; dr7(l, "path" if i % 4 != 3 else "path2", 1.0, "C1" if i in (0, 4) else "C2" if i in (2, 6) else None, **({"T3": "................o..o........", "T4": "......................o.oooo", "S": "........o..-..-.oo.oo.o....."} if i == 7 else {})); bass7(l, B7[(2, 0, 3, 1)[i % 4]], 106, "bd"); wall(l, W1 if i % 2 == 0 else W2, 104, "wl"); wall(l, W2 if i % 2 == 0 else W1, 100, "wr", need=3, strings=(6, 5, 4, 3)); acst(l, "D...d.uuD...d.u.D...d.uuD.du", 88); hits("gm2", l, [(0, 16, 0), (16, 12, 0)], 84); sing("ld", l, MA[i], 104)
# ---- 7. 歩く（足音。ベースが旋律） ----
BM = ["B2:1.5 D3:.5 F#3:1 E3:1.5 D3:.5 B2:2", "F#2:1.5 A2:.5 E3:1 F#3:1 E3:1 B2:2", "B2:1.5 D3:.5 G3:1 F#3:1.5 E3:.5 D3:2", "F#2:1.5 A2:.5 D3:1 E3:1 F#3:3", "G3:1.5 F#3:.5 E3:1 D3:1.5 B2:.5 E2:2", "A2:2 D3:1 E3:1 A2:1 B2:1 A2:1"]
for i in range(6):
    l = LO["歩く"] + i; t = 0.0
    for w in BM[i].split(): n, d = w.split(":"); s.add("bs", T(l) + t, float(d) * .96, n2m(n), 104 + (4 if t == 0 else 0)); t += float(d)
    assert abs(t - 7) < 1e-6; dr7(l, "half", .80); pad("dp", l, 66, n=3, lo=57, hi=73); acst(l, "d.......u...d...d.......u...", 74); s.add("pno", T(l) + 4, 2.8, vc.voice(UPP[ch(l)], "pn", 66, 81, 2)[1], 74)
# ---- 8. 遠い月 ----
for i in range(6):
    l = LO["遠い月"] + i; pad("air", l, 66); s.add("sub", T(l), 6.8, rt(l), 74 - i); s.hit("dr", T(l), "K", 66); [s.add("cp", T(l) + t, d, n2m(p), v) for t, d, p, v in (((0, 6.8, "G2", 74), (1.75, 5, "F#4", 64), (4.5, 2.4, "A4", 68)), ((0, 6.8, "G2", 72), (1.75, 5, "D4", 62), (4.5, 2.4, "B4", 70)), ((0, 6.8, "E2", 74), (1.75, 5, "E4", 64), (4.5, 2.4, "D5", 72)), ((0, 6.8, "E2", 72), (1.75, 5, "F#4", 64), (4.5, 2.4, "B4", 66)), ((0, 6.8, "C3", 76), (1.75, 5, "E4", 66), (4.5, 2.4, "F#5", 74)), ((0, 6.8, "C3", 72), (2.5, 4.4, "B4", 62)))[i]]
    hits("glow", l, [(k_, 3, -4) for k_ in ((6, 18), (11,), (4, 21), (14,), (8, 24), (17,))[i]], 66, n=2, lo=74, hi=90)
# ---- 9. もう一度 ----
for i in range(9):
    l = LO["もう一度"] + i; bass7(l, (B7[0], B7[1], B7[3], B7[2], B7[0], B7[1], B7[2], "r-r-r-r-r-r-r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-r-r-r-r-r-rrrrrr")[i], 92 + i * 1.6); pad("dp", l, 64 + i * 2, n=3, lo=57, hi=73); dr7(l, "light" if i < 2 else "half" if i < 4 else "drive" if i < 7 else "roll", .74 + i * .035, "C2" if i in (4,) else None, **({"T3": "................x...x.x.x.xx", "T4": "....................o.o.oooo"} if i == 8 else {})); i >= 2 and acst(l, "D.....u.D...d.u.D.....u.D.u." if i < 6 else "D...d.u.D...d.u.D.u.D.u.DuDu", 78 + i); i >= 4 and wall(l, [(0, 15.5, 0, "D"), (16, 11.5, 0, "D")], 82 + i * 2.5, "wl"); i >= 6 and hits("gm2", l, [(0, 28, 0)], 78 + i * 2)
for i, t in ((1, "r:4 E5:1 F#5:2"), (2, "A5:3+ F#5:1 D5:3"), (4, "r:3 B4:1 D5:1 E5:2"), (5, "F#5:3 E5:1 A4:3"), (6, "D5:2 E5:1 F#5:1 A5:3+")): sing("ld", LO["もう一度"] + i, t, 88 + i * 2)
# ---- 10. 二度めの道（大潮2。いちばん大きい） ----
MB = ["B4:1.5+ A4:.5- B4:1 D5/2:4+", "D5:1.5+ B4:.5- D5:1 E5/2:4+", "D5:1+ E5:1 F#5/2:3+ E5:1 D5:1", "A4:2 D5:1.5 E5:.5- F#5:3+", "B4:1.5+ A4:.5- B4:1 D5:1.5 F#5/2:2.5+", "E5:2+ D5:1 A4:1.5 B4:.5- E5:2", "A5/2:4+ F#5:1 E5:1 D5:1", "E5:3+ D5:1 B4:1 D5:2"]
for i in range(8):
    l = LO["二度めの道"] + i; dr7(l, ("big", "path2", "big", "path2", "big", "path2", "path", "path2")[i], 1.03, "C1" if i in (0, 4, 6) else "C2" if i in (2,) else None, **({"T3": "................o..o........", "T4": "......................o.oooo", "S": "........O..-..-.oo.oo.o....."} if i == 7 else {})); bass7(l, B7[(2, 2, 3, 1)[i % 4]], 110, "bd"); wall(l, W1 if i % 2 == 0 else W2, 108, "wl"); wall(l, W2 if i % 2 else W1, 104, "wr", need=3, strings=(6, 5, 4, 3)); acst(l, "D...d.uuD...d.u.D...d.uuD.du", 92); hits("gm2", l, [(0, 16, 0), (16, 12, 0)], 90); sing("oc", l, MB[i], 106); hits("pno", l, [(0, 6, 6), (6, 4, -6), (10, 6, 0), (16, 6, 4), (22, 6, -4)], 92, n=4, lo=57, hi=78); s.add("pno", T(l), 6.6, rt(l, 33), 96)
# ---- 11. 引きかえす / 12. ふたつの音 ----
for i in range(6):
    l = LO["引きかえす"] + i; bass7(l, ("r-----R---5-----r-----5---n-", "r---------5-----r-------n---")[i % 2] if i < 4 else "r---------------------------", 96 - i * 4); dr7(l, "half" if i < 4 else "light", .86 - i * .06, "C2" if i == 0 else None); pad("dp", l, 74 - i * 2, n=3, lo=57, hi=73); acst(l, "D.......d...d...D.......d...", 82 - i * 4) if i < 4 else None
for i, t in ((0, "D5:4 B4:1 A4:2"), (1, "B4:4 r:3"), (2, "A4:3 F#4:1 D4:3")): sing("ld", LO["引きかえす"] + i, t, 88 - i * 4)
for i in range(6):
    l = LO["ふたつの音"] + i; s.add("pno", T(l), 5.5, 38 if i < 2 else rt(l, 33) + (0 if rt(l, 33) >= 38 else 0), 84); s.add("pno", T(l) + .01, 5.5, 50 if i < 2 else rt(l, 33) + 12, 72); s.hit("dr", T(l), "K", 80); s.add("sub", T(l), 4.5, rt(l), 72); i >= 2 and pad("air", l, 50 + i * 3); i >= 4 and pad("dp", l, 48 + i * 2, n=2, lo=57, hi=71)
# ---- 13. 潮が引く（低い音が、1段ずつ上がっていく） ----
for i in range(9):
    l = LO["潮が引く"] + i; lo = 40; r = [40, 42, 43, 45, 47, 48, 50, 52, 45][i]; pat = ["r-----------r---r-----------", "r-------r---r---r-------r---", "r---r---r---r---r---r---r---", "r---r---r---r---r---r---r---", "r-r-r-r-r-r-r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-r-r-rrrrrrrrrrrr"][i]; j = 0
    while j < 28:
        L = 1
        while j + L < 28 and pat[j + L] == "-": L += 1
        s.add("bd" if i >= 4 else "bs", T(l) + j / 4, L / 4 * .93, r - (12 if r > 47 and i < 8 else 0), 84 + i * 3 + (6 if j in (0, 16) else 0)); j += L
    pad("dp", l, 60 + i * 3, n=3, lo=57, hi=75); pad("air", l, 60 + i * 2); i >= 2 and dr7(l, "tom" if i < 6 else "roll", .62 + i * .05, **({"H": "x...x...x...x...x...x...x..."} if i in (4, 5) else {"T4": "o...o...o...o...o.o.o.o.o.o.", "T3": "..x...x...x...x...x...x...x."} if i in (6, 7) else {"T4": "o...o...o...o...o.o.oooooooo", "T3": "................x...x.x.x.xx"} if i == 8 else {})); i >= 3 and acst(l, "D.......D.......D.......D..." if i < 5 else "D...d...D...d...D...d...D.du" if i < 7 else "D.d.D.d.D.d.D.d.DuDuDuDuDuDu", 74 + i * 3); i >= 5 and wall(l, [(0, 15.5, 0, "D"), (16, 11.5, 0, "D")], 78 + i * 3.4, "wl"); i >= 7 and wall(l, [(0, 15.5, 0, "D"), (16, 11.5, 0, "D")], 100, "wr", need=3, strings=(6, 5, 4, 3)); i >= 6 and hits("gm2", l, [(0, 28, 0)], 74 + i * 3)
for i, t in ((4, "r:3 F#4:1 B4:1 D5:2"), (5, "E5:4 D5:1 B4:2"), (6, "D5:3 E5:1 F#5:3"), (7, "F#5/2:4 A5:1 E5:2"), (8, "A5/2:5+ r:2")): sing("ld", LO["潮が引く"] + i, t, 84 + i * 2.6)
# ---- 14. もどらない（大潮3。2本が、もうずれない） ----
l = LO["もどらない"]; q = T(l); [s.hit("dr", q, x, v) for x, v in (("K", 122), ("C1", 116), ("C2", 108))]; s.add("bd", q, 6.8, 38, 114); s.add("sub", q, 13, 38, 96); [walls[w].strum(q, 9.0, "0-0-0-2-0-0" if w == "wl" else "0-0-0-x-x-x", "D", 112, .012) for w in ("wl", "wr")]; [s.add("pno", q, 6.8, n2m(p), 104) for p in ("D2", "D3", "A3", "D4", "F#4", "A4")]; hits("gm2", l, [(0, 27, 0)], 92); G_["ac"].strum(q, 6.8, "0-0-0-2-0-0", "D", 98, .02)
for i in (1, 2): s.add("pno", T(l + i), 6.6, 38, 80 - i * 6); s.add("pno", T(l + i), 6.6, 50, 72 - i * 6); pad("dp", l + i, 66 - i * 5, n=2, lo=57, hi=70); s.hit("dr", T(l + i), "K", 76 - i * 8); s.add("bell", T(l + i), 3, 81, 74 - i * 8)
for st, f, v in ((1, 7, 88), (2, 5, 74), (3, 0, 64)): [G_[g].note(T(l + 3) + (.0 if st == 1 else .03 * st), 6.5, st, f, v) for g in ("gs", "gm")]      # 最後は、2本いっしょに、1つだけ
s.add("pno", T(l + 3), 6.5, 38, 72); s.add("pno", T(l + 3), 6.5, 50, 62); s.add("bell", T(l + 3), 4, 81, 70); s.hit("dr", T(l + 3), "K", 62)
# ============ 混ぜる ============
LOUD = {"ふたつの島": -16, "沖": -15, "小潮": -16.2, "月がふくらむ": -14.6, "もうすぐ": -13.4, "道": -11.9, "歩く": -14.6, "遠い月": -16.6, "もう一度": -13.8, "二度めの道": -11.3, "引きかえす": -15.6, "ふたつの音": -17.4, "潮が引く": -13.8, "もどらない": -16}
_f = T(LO["潮が引く"]); END = 269.2; SHAPE = [(_f, -2.5), (_f + 21, -1.2), (_f + 42, .4), (_f + 62.9, 1.4), (_f + 63, 0), (T(LO["もどらない"]), 1.6), (T(LO["もどらない"]) + 6.9, .5), (T(LO["もどらない"]) + 8, 0)]
KTGT = [-6, 0, -2, -4.5, -5.5, -7.5, -9.5, -13.5, -19]; KICKS = ("dr",); BASSES = ("bs", "bd"); LEADS = {"*": ["bell"]}; SKIP = ("bell", "glow"); FADE = 3.5; RAMP = .05; LUFS = -13.6; DESC = "仮（歌なしのポストロック。同じ旋律のギターが、太陽の1日と月の1日の長さの比で、ずれては、また重なる）"
def cfg(vocal=False):
    d, H = D_, H_
    return {
        "gs": d(lv=-19, eq=[H(120), ("pk", 260, -1.5, 1), ("pk", 3300, -1, 1)], w=.5, pan=-.72, rm=-22, pl=-20, hl=-23, au={"道": -1.5, "二度めの道": -1.5}), "gm": d(lv=-19, eq=[H(120), ("pk", 260, -1.5, 1), ("pk", 3300, -1, 1)], w=.5, pan=.72, rm=-22, pl=-20, hl=-23, au={"道": -1.5, "二度めの道": -1.5}),
        "wl": d(lv=-20.5, eq=[H(80), ("pk", 300, -1.5, 1), ("pk", 800, 2, .8), ("pk", 3200, -2, 1)], rm=-26, pl=-28, duck=.5), "wr": d(lv=-23, eq=[H(75), ("pk", 300, -1.5, 1), ("pk", 800, 2, .8), ("pk", 3200, -2, 1)], rm=-26, pl=-28, duck=.5), "ac": d(lv=-23, eq=[H(130), ("pk", 240, -2.5, 1), ("hs", 7000, -1)], w=1.15, rm=-22, pl=-25),
        "ld": d(lv=-19, eq=[H(170), ("pk", 3000, -1.5, 1), ("hs", 7000, -2)], pan=.08, pl=-17, hl=-19), "oc": d(lv=-19, eq=[H(170), ("pk", 3000, -1.5, 1), ("hs", 7000, -2)], pan=-.06, pl=-18, hl=-20), "bs": d(lv=-18, eq=[H(34), ("pk", 230, -1.5, 1), ("pk", 850, 1.5, .8)], comp=(3, 2.3, 16, 140), peak=14, duck=1, rm=-28, au={"歩く": 1}), "bd": d(lv=-17.6, eq=[H(34), ("pk", 230, -1.5, 1), ("pk", 850, 1.5, .8)], comp=(3, 2.3, 16, 140), peak=14, duck=1.2, rm=-28),
        "sub": d(lv=-23, eq=[H(26), ("lpf", 900)], duck=2), "pno": d(lv=-19.5, eq=[H(50), ("pk", 300, -1.5, 1)], w=.95, rm=-24, pl=-22, hl=-19, au={"二度めの道": -2, "ふたつの音": 1}), "cp": d(lv=-20, eq=[H(55), ("pk", 280, -1.5, 1)], w=.95, rm=-22, hl=-18), "bell": d(lv=-25, eq=[H(300), ("hs", 7000, -2)], pan=.55, pl=-18, hl=-15, au={"ふたつの音": 6}), "gm2": d(lv=-25, eq=[H(330)], w=1.15, duck=1.5, hl=-24),
        "air": d(lv=-28, eq=[H(240)], w=1.2, hl=-18), "dp": d(lv=-24, eq=[H(90), ("pk", 260, -1.5, 1)], w=1.15, hl=-20, duck=1), "glow": d(lv=-27, eq=[H(400)], w=1.1, hl=-15), "dr": d(lv=-17.5, eq=[("hs", 9000, 1)], peak=15, rm=-24, pl=-28, hl=-28), "_verbduck": dict(pl=1, hl=1, rm=0)}
def straight():
    """似た曲さがしに渡すため、場面の長さを、まるの小節にそろえた写し"""
    G = dict(globals()); L = []; q = 0
    for n, l in SC: a = round(q); q += l; L.append((n, round(q) - a))
    G["SC"] = L; b = 0; G["AT"] = {}
    for n, l in L: G["AT"][n] = b; b += l
    N = lambda *S: [(n[0], n[1], int(round(n[2])), 90) for st in S for g in s.g.get(st, ()) for q in g.S.values() for n in q]; A, B_ = N("ld", "oc"), N("gs"); s.P["ldx"] = 48; s.O["ldx"] = {}; s.ev["ldx"] = []      # 旋律: 上のギターがいる場面はそれ、いない場面は左のギター
    for n, l in L: a, z = G["AT"][n] * 4 - .05, (G["AT"][n] + l) * 4 - .05; s.ev["ldx"] += [e for e in A if a <= e[0] < z] or [e for e in B_ if a <= e[0] < z]
    G["LEADS"] = {"*": ["ldx"]}; return G
if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "json": songrun.export(straight(), sys.argv[2]); print("書いた", sys.argv[2]); sys.exit()
songrun.main(globals())
