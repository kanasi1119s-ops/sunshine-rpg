#!/usr/bin/env python3
# U17-60「Bahamut」（仮）— 重音テト（クリア）の、重いギター × 電子音のラウドロック。4分の4・140・ハ長調（使う音は、ピアノの白い鍵盤だけ）。148小節・4分18秒。
# 2026-12-28 人間「ハ長調でCrossfaithっぽい曲を作りましょう。曲名はBahamut」（重いバンドと電子音楽をまぜるジャンルとして作る。旋律・リフ・歌詞は、どれもまねしていない。曲名は、ゲームの竜ではなく、神話の「大地の下のいちばん下にいる、大きな魚」）
# 物語: 昔の人が考えた世界。大地の下には、大地をかつぐ天使。その下に紅い石、牡牛、砂、大きな魚、いちばん下は闇。「ぼく」は、足もとのふるえに気づいて、支えている人をさがしに、下へ落ちていく。
#   だれも「重い」と言わない。いちばん底を踏みぬくと、その下は、空だった。だれかの底は、だれかの空。最後に、魚が聞いた「上は 晴れてるかい」に答える。 曲名の言葉は、歌わない。
# この曲だけのもの:
#   ① 層は、ド・ラ・ファ・レ・シ・ソ・ミと3度ずつ下がる。どの層でも、同じ旋律（3度ずつ落ちる8つの音）を、白い鍵盤のまま3度下から歌う。高さが変わるだけで、明るい・暗い・光る・こわれる、と色が変わる
#   ② 前奏の8つの足音は、曲の地図。1歩ごとに、その層の楽器が1つずつ鳴る（ド・ラ・ファ・レ・シ・ソ・ミ・ド）。すぐあとのリフは、同じ8つの根音を、2小節で落ちる
#   ③ 床がぬける所では、音楽がまるごと3度すべり落ちて、次の層に着く
#   ④ ギターは、6本の弦をぜんぶ白い鍵盤の音（シ・ファ・シ・ミ・ラ・レ）に合わせた。何もおさえずに弾くと、シ＋ファ（ぶつかる音）が鳴る。この音は「砂」の層だけで使う
#   ⑤ 「砂」では、スネアが1小節ごとに16分ずつおそくなる（足が、しずんでいく）
#   ⑥ 最後のサビで、上の層の旋律と下の層の旋律が、同時に重なる。曲の終わりは、前奏の8つの音を、下から上へのぼる
# 使わないもの: クラップ・上がっていく効果音・オーケストラの楽器・歌をなぞるリード・刻みで始まる前奏・ギターのビブラート・黒い鍵盤
# 使い方: python3 u17_60_bahamut.py sing [voc・voc2・voc3・cho・fish・gang] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
import sys, os, math
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *; import songrun, songvoc, gtr as GT; from song1_expr import chord as pc_chord
GT.TU.update({6: 35, 5: 41, 4: 47, 3: 52, 2: 57, 1: 62})      # シ・ファ・シ・ミ・ラ・レ（ぜんぶ白い鍵盤）
TITLE = "Bahamut（仮）"; BPM = 140; WORK = os.environ.get("WORK", "/tmp/song60"); T3 = 1 / 3
SC = [("大地", 8), ("天使", 12), ("落ちる1", 16), ("紅玉", 10), ("牡牛", 12), ("落ちる2", 16), ("砂", 10), ("魚", 14), ("闇", 12), ("底", 2), ("空", 24), ("見上げる", 12)]
KIND = {"大地": "intro", "落ちる1": "chorus", "紅玉": "bridge", "牡牛": "pre", "落ちる2": "chorus", "砂": "solo", "魚": "bridge", "闇": "build", "底": "bridge", "空": "chorus", "見上げる": "outro"}
AT = {}; _b = 0
for _n, _l in SC: AT[_n] = _b; _b += _l
BARS = _b; LEN = dict(SC); FIN = lambda n: (AT[n] + LEN[n]) * 4
s = Song(BPM, BARS, WORK, swing=.0, pre=1, tail=6.0, seed=60)
for n, p in dict(dr=124, ar=126, hk=128, bs=129, fb=132, sub=36, ree=38, wob=141, rf=133, dw=134, wl=135, oc=136, pn=137, cl=138, hs=139, gm=140, ss=79, st=115, hy=98, sq=97, gp=81, be=83, cp=86, dp=85, ap=84, pno=62, mel=88).items(): s.use(n, p)
CHO = "F6 C/E G9 Am7 Dm7 Em7 Fmaj7 G F6 C/E G9 Am7 Dm7 Em7".split()
for n, c in {"大地": "C Am7 F Dm7 Bm7b5 G Em7 C".split(), "天使": "Bm7b5 Am7 Fmaj7 Em7 Bm7b5 Am7 Dm7 Em7 Bm7b5 Am7 Fmaj7 G", "落ちる1": CHO + ["F G", "Am7"], "紅玉": "G/F Fmaj7 Em7 Fmaj7 G/F Fmaj7 Em7 Fmaj7 G/F Fmaj7", "牡牛": "G Dm7 F G Dm7 C F G G Dm7 C Am7", "落ちる2": CHO + ["F Em7", "Dm7"], "砂": "Bm7b5 " * 10,
             "魚": "Am7 G Fmaj7 G Am7 G Fmaj7 G Fmaj7 G Am7 Fmaj7 C/E G", "闇": "Em7 Fmaj7 Em7 Fmaj7 Fmaj7 Em7 Fmaj7 Em7 Am7 Fmaj7 Em7 Em7", "底": "Dm7 G", "空": CHO[:8] + CHO[:4] + CHO[:4] + CHO[8:] + ["F G", "C"], "見上げる": "Fmaj7 C/E Dm7 G Am7 Em7 Fmaj7 G C G/B Dm7 Am7"}.items(): s.chords(AT[n], c)
for i, c in enumerate("C|Am7 F|Dm7 Bm7b5|G Em7|C".split()): s.CH[AT["大地"] + i] = c.replace("|", " ")      # 足音は、1小節に2つ
CH = s.CH
def ch(b, k=0): q = CH[min(BARS - 1, max(0, int(b + 1e-6)))].split(); return q[min(k, len(q) - 1)]
WH = [0, 2, 4, 5, 7, 9, 11]
def dia(p, n):
    """白い鍵盤の上で、n 段動かす"""
    k = WH.index(p % 12) + n; return p // 12 * 12 + (k // 7) * 12 + WH[k % 7]
HI = {"C": "C4,E4,G4", "C/E": "C4,E4,G4", "F6": "C4,F4,A4,D5", "F": "C4,F4,A4", "Fmaj7": "C4,E4,A4", "G": "B3,D4,G4", "G9": "B3,D4,F4,A4", "G/F": "B3,D4,G4", "G/B": "B3,D4,G4", "Am7": "C4,E4,G4", "Dm7": "C4,F4,A4", "Em7": "B3,D4,G4", "Bm7b5": "B3,D4,F4,A4"}
PAD = {"C": "C3,G3,E4", "C/E": "E3,G3,C4", "F6": "F2,C3,A3,D4", "F": "F2,C3,A3", "Fmaj7": "F2,C3,A3,E4", "G": "G2,D3,B3", "G9": "G2,D3,B3,F4", "G/F": "F2,D3,B3", "G/B": "B2,D3,G3", "Am7": "A2,E3,C4,G4", "Dm7": "D3,A3,C4,F4", "Em7": "E3,B3,D4,G4", "Bm7b5": "B2,F3,A3,D4"}
P = lambda n: "0-0-0-x-x-x" if n in (0, 12) else f"{n}-{n + 1}-{n}-x-x-x"      # 太い3本の5度の和音。シだけは、開いた弦のまま（シ・ファ・シ）
PW = lambda c: {"C/E": "5-7-5-x-x-x", "G/F": "6-9-8-x-x-x", "G/B": "8-9-8-x-x-x"}.get(c) or P(FR[c[0]])      # 和音の名前から、太い3本の形
FR = {"C": 1, "D": 3, "E": 5, "F": 6, "G": 8, "A": 10, "B": 0}
WS = {"C": "1-2-1-3-3-x", "C/E": "5-7-5-3-3-x", "F6": "x-0-1-1-3-0", "F": "x-0-1-1-3-x", "Fmaj7": "x-0-1-1-3-2", "G": "x-2-3-3-2-x", "G9": "x-2-3-3-2-3", "G/F": "x-0-3-3-2-x", "G/B": "0-2-3-3-x-x", "Am7": "x-4-5-5-3-5", "Dm7": "3-4-3-5-3-x", "Em7": "5-6-5-3-2-x", "Bm7b5": "0-0-0-5-5-x"}      # 歪んだまま、とめずに鳴らす和音
SH = {"C": "1-2-1-0-3-2", "C/E": "5-x-5-3-3-2", "F6": "x-0-1-0-3-0", "F": "x-0-1-1-3-x", "Fmaj7": "x-0-1-0-3-2", "G": "x-2-3-3-2-0", "G9": "x-2-3-1-2-0", "G/F": "x-0-3-3-2-0", "G/B": "0-2-3-3-2-0", "Am7": "x-4-5-3-3-2", "Dm7": "3-4-3-1-3-0", "Em7": "5-6-5-3-2-0", "Bm7b5": "0-0-3-1-0-0"}      # 澄んだギター
RT = {"C": 36, "D": 38, "E": 28, "F": 29, "G": 31, "A": 33, "B": 35}; LOW = {"C": 24, "D": 26, "E": 28, "F": 29, "G": 31, "A": 33, "B": 23}
name = lambda c: c.split("/")[1] if "/" in c else c[0]
def comp(st, b, pat, V=HI, v=92, k=0, **o): s.comp(st, b, V[ch(b, k)], pat, v=v, **o)
def bl(b, pat, v=98, st="bs", gate=.97, R0=RT, n=16):
    """ベース。r 根音・3・5・7・R 1オクターブ上・- のばす・. 休む・i＝次の根音のとなり。n＝1小節のます目"""
    R = s.R(st, b, pat); i = 0; pat = pat.replace(" ", ""); u = 4 / n; nr = R0[name(ch(b + 1))]
    while i < len(pat):
        L = 1
        while i + L < len(pat) and pat[i + L] == "-": L += 1
        if pat[i] != ".":
            c = ch(b, 1 if i * u >= 2 else 0); r = R0[name(c)]; q = {x % 12 for x in pc_chord(c)[1]}; f = lambda C: next((x for x in C if (r + x) % 12 in q), 12); of = {"r": 0, "R": 12, "3": f((4, 3)), "5": f((7, 6, 8)), "7": f((10, 11, 9))}
            p = r + of[pat[i]] if pat[i] in of else next(nr + j for j in (-1, 1, 2, -2) if (nr + j) % 12 in WH); s.add(st, b * 4 + i * u + R.normal(0, .003), L * u * gate, p, v + (8 if i == 0 else 3 if (i * u) % 1 < .01 else -4) + R.normal(0, 2))
        i += L
g_ = {n: s.gtr(n, 51 + i) for i, n in enumerate(("rf", "dw", "wl", "oc", "pn", "cl"))}; rf, dw, wl, oc, pn, cl = g_.values()
def ch_(g, q, d, sh, v=112, sp=.006):
    """歪みの和音を1回"""
    F = g.fr(sh); j = g.R.normal(0, .004)
    for i, k in enumerate(sorted(F, reverse=True)): g.S[k].append([q + j + i * sp, max(.04, d - i * sp), GT.TU[k] + F[k], float(np.clip(v - i * 2 + g.R.normal(0, 2), 30, 126)), 0, 0.0, False])
def octs(b, txt, v=96, beat=0.0):
    """オクターブのリード: 音:長さ（低い方の音）。/n＝n半音下からすべる"""
    t = beat
    for k in txt.replace("|", " ").split():
        n, L = k.rsplit(":", 1); L = float(L); q = n.split("/"); sl = float(q[1]) if len(q) > 1 else 0
        if n != "r": p = n2m(q[0]); a, z = (4, 2) if p <= 64 else (3, 1); [oc.S[x].append([b * 4 + t + o * .0005, L * .97, p + o, v - (4 if o else 0) + oc.R.normal(0, 2), sl, .06 + .03 * sl, False]) for x, o in ((a, 0), (z, 12))]
        t += L
def wall(b, pat, v=106, k=None): 
    c = [ch(b, 0), ch(b, 1)]; wl.pat(b, WS[c[0]], pat if c[0] == c[1] else pat[:8], v, .97, .010); c[0] != c[1] and wl.pat(b, WS[c[1]], "........" + pat[8:], v, .97, .010)
def dr(b, v=1.0, st="dr", **k): s.dr(st, b, v=v, **k)
def cut(st, a, z):
    """a〜z 拍の音を消し、a より前から続く音は a で止める"""
    if st in s.g:
        for g in s.g[st]:
            for q in g.S: g.S[q] = [[n[0], min(n[1], max(.05, a - n[0])), *n[2:]] if n[0] < a - .03 and n[0] + n[1] > a else n for n in g.S[q] if not a - .03 <= n[0] < z - .03]
    else: s.ev[st] = [e if isinstance(e[1], str) or not (e[0] < a - .03 and e[0] + e[1] > a) else (e[0], max(.05, a - e[0]), *e[2:]) for e in s.ev[st] if not a - .03 <= e[0] < z - .03]
def shut(n, gap=0, keep=()):
    for st in s.P: st not in keep and cut(st, FIN(n) - gap, 1e9)
def held(st, n):
    """ピアノの音は、次の小節の和音にかぶらない所まで"""
    s.ev[st] = [e if not AT[n] * 4 - .05 <= e[0] < FIN(n) else (e[0], min(e[1], AT[n] * 4 + (int((e[0] - AT[n] * 4 + .06) / 4) + 1) * 4 + .04 - e[0]), *e[2:]) for e in s.ev[st]]
FILL = {"tom": dict(S="........o.o.....", T1="...........xo...", T3=".............xo.", T4="..............oo"), "sn": dict(S="........x-xxooOO"), "flam": dict(S="..........-xO.O."), "sync": dict(S="......o..o..o...", T4="........o..o..oo"), "hands": dict(S="........oo..oo..", K="..........oo..oo"), "roll": dict(S="........o.xo....", T2="............oo..", T4="..............oo", K="........oooooooo")}
def fill(b, k, v=1.0, st="dr"): dr(b, v=v, st=st, **FILL[k])
# ============ 8つの層のリフ: ド・ラ・ファ・レ・シ | ソ・ミ・ド（2小節で、3度ずつ落ちる） ============
LAY = "CAFDBGEC"; H8 = [0, 3, 6, 9, 12, 16, 20, 24]; D8 = [3, 3, 3, 3, 4, 4, 4, 8]; TOPS = [n2m(p) for p in "C5 A4 F4 D4 B4 G4 E4 C5".split()]      # いちばん上で聞こえる音
def lay8(b, v=0, idx=range(8), st="dr", lead=True, last=7.4, kick=True):
    for i in idx:
        t = b * 4 + H8[i] / 4; d = (D8[i] if i < 7 else last) / 4 * .96; f = FR[LAY[i]]; vv = 114 + v + (6 if i in (0, 5, 7) else 0); g = rf if d < .9 else dw; ch_(g, t, d, P(f), vv); d >= .9 and ch_(rf, t, .3, P(f), vv - 4)
        s.add("bs", t, d, LOW[LAY[i]] if LAY[i] not in "GEFA" else RT[LAY[i]], 114); s.add("ree", t, d, RT[LAY[i]], 96); kick and s.hit(st, t, "K", 122)
        for p in (TOPS[i], dia(TOPS[i], -3) if LAY[i] != "B" else TOPS[i] - 6, TOPS[i] - 12): s.add("hs", t, d, p, 104 + v)      # 電子音も、同じ形で（根音と、その4度下）
        if lead: s.add("hy", t, d * .98, TOPS[i], 108 + v)
# ============ 1. 大地（8つの足音 → リフ） ============
B = AT["大地"]; q0 = B * 4; CHAIN = [n2m(p) for p in "C5 A4 F4 D4 B3 G3 E3 C3".split()]
for i, p in enumerate(CHAIN):
    t = q0 + i * 2; [s.hit("ar", t, k, v) for k, v in (("K", 122), ("T4", 122), ("T3", 104))]; s.hit("ar", t + .02, "S", 60); s.add("sub", t, 1.5, 24 if i % 2 == 0 else 33, 112 - i); [s.add("pno", t, 1.92, p - o, 112 - o // 3) for o in (0, 12, 24) if p - o >= 24]      # 足音。ピアノは、ぜんぶの層をつなぐ1本の線
    j = s.R("dust", i); [s.hit("ar", t + .5 + .17 * k + abs(j.normal(0, .04)), ("SS", "P")[k % 2], 44 - 6 * k) for k in range(4)]      # 足もとの石が、ころがる
[s.add("cp", q0 + 2, 1.9, n2m(x), 104) for x in "A3,C4,E4,A4".split(",")]                                                     # 2歩め: 天使の声
[s.add("be", q0 + 4 + k * .25, 1.4, n2m(x), 112 - k * 3) for k, x in enumerate("F5 C6 A5 E6 B5 F6".split())]                    # 3歩め: 紅い石の光
ch_(dw, q0 + 6, 1.85, P(3), 116); [s.hit("dr", q0 + 6 + k * T3, "K", 112) for k in (0, 2, 3, 5)]                              # 4歩め: 牡牛
ch_(dw, q0 + 8, 1.85, "0-0-0-x-x-x", 114); ch_(pn, q0 + 8.02, .5, "x-x-x-1-x-x", 100)                                          # 5歩め: 砂（シとファ）
[s.add("dp", q0 + 10, 1.95, n2m(x), 112) for x in "G2,D3,B3".split(",")]; s.add("ree", q0 + 10, 1.9, 31, 70)                  # 6歩め: 魚
s.add("wob", q0 + 12, 1.9, 28, 112); ch_(dw, q0 + 12, 1.85, P(5), 116)                                                        # 7歩め: 闇
[s.add("ss", q0 + 14, 1.9, n2m(x), 112) for x in "C4,E4,G4,C5,E5".split(",")]; s.dr("dr", B + 3, S="........x-xxooOO", T4="............oooo", K="........o...o.o.")      # 8歩め: 空
lay8(B + 4, 2); lay8(B + 6, 4, last=4.4)
for i in range(4):
    b = B + 4 + i; e = i % 2; dr(b, S="....O.......O..." if not e else "....O...O...O...", **({"C1": "o..............."} if not e else {"C2": "o..............."}), RB="o...o...o...o..."); s.six("sq", b, ("C5 C5 G4 C5 . C5 E5 C5 D5 . C5 G4 C5 . E5 G5", "G4 G4 D5 G4 . G4 B4 G4 E5 . C5 G4 C5 . G4 C5")[e], v=84)
dr(B + 5, K="..........o.o.oo"); dr(B + 7, K="..............oo", T4="...........o....")
shut("大地")
# ============ 2. 天使 ============
B = AT["天使"]
AR = {"Bm7b5": ((6, 0), ((3, 5), (4, 3), (2, 5), (3, 1), (1, 0), (2, 0), (4, 6))), "Am7": ((5, 4), ((4, 5), (2, 3), (3, 3), (1, 2), (2, 0), (4, 5), (3, 5))), "Fmaj7": ((5, 0), ((4, 1), (3, 5), (2, 3), (1, 2), (3, 5), (2, 5), (1, 5))), "Em7": ((6, 5), ((4, 5), (2, 2), (3, 3), (1, 0), (2, 5), (3, 7), (1, 2))), "Dm7": ((6, 3), ((4, 3), (3, 5), (2, 3), (1, 3), (3, 1), (2, 5), (1, 0))), "G": ((5, 2), ((4, 3), (3, 3), (2, 2), (1, 0), (3, 7), (2, 5), (1, 5))), "C/E": ((6, 5), ((4, 5), (3, 3), (2, 3), (1, 2), (3, 8), (2, 3), (1, 5))), "C": ((6, 1), ((4, 1), (3, 3), (2, 3), (1, 2), (3, 0), (2, 5), (1, 5)))}
def arp(b, v=92, L=((0, 1), (.75, 2), (1.25, 3), (1.75, 4), (2.5, 5), (3, 6), (3.5, 7))):
    """低い弦をのばしたまま、上の弦を1音ずつ（間を不ぞろいに）"""
    lo, H = AR[ch(b)]; cl.note(b * 4, 3.9, *lo, v + 8); [cl.note(b * 4 + t, min(1.9, 3.95 - t), *H[i - 1], v + (6 if i in (3, 6) else -8)) for t, i in L if t]
for i in range(12):
    b = B + i; arp(b, 90 + i // 3); comp("cp", b, "O_______________", V=PAD, v=70 + i * 2, k=0); s.add("sub", b * 4, 3.8, RT[name(ch(b))] + (0 if RT[name(ch(b))] >= 31 else 12), 84)
    if i >= 2: dr(b, v=.72 + i * .012, K=("o.........o.....", "o.....o.....x...")[i % 2], SS="........o.......", RD=("x...x.-.x...x.-.", "x...x.-.x.-.x...")[i % 2], **({"C2": "x..............."} if i in (4, 8) else {}))
    if i >= 4: bl(b, ("r-----r---5-----", "r---------r---i-")[i % 2], 90 + i)
    if i >= 8: ch_(dw, b * 4, 3.9, PW(ch(b)), 84 + (i - 8) * 6); comp("gm", b, "O_______________", v=70 + (i - 8) * 6)
s.dr("dr", B + 11, S="..........oooooO", T4="..............oo", K="o...o...o.o.....", v=.95); s.mel("pno", B + 3, "r:2.5 D5:.5- B4:1-", v=84, gate=1.4); s.mel("pno", B + 7, "r:3 E5:.5- D5:.5-", v=84, gate=1.4)
shut("天使", .5)
# ============ 3. 落ちる（サビ） ============
QA = ("D.....D.....D...", "D.....D...D.....", "D.....D.....d.D.", "D.....D...D...D.")
def chorus(B, a, z, mode, v=0, up=False):
    """mode 1＝半分の速さで重く。2＝ふつうの8ビート。3＝倍の速さ"""
    for i in range(a, z):
        b = B + i; q = i % 4; c = ch(b); two = len(CH[b].split()) > 1; wall(b, QA[q] if not two else "D.....d.D.....D.", 106 + v)
        bl(b, ("r-r-r-r-r-r-r-r-", "r-r-r-r-R-r-r-r-", "r-r-r-r-r-r-R-r-", "r-r-R-r-r-r-r-i-")[q], 106 + v, R0=RT); s.add("ree", b * 4, 1.9 if two else 3.9, RT[name(c)], 74 + v); two and s.add("ree", b * 4 + 2, 1.9, RT[name(ch(b, 1))], 74 + v)
        comp("gm", b, "O_______________" if not two else "O_______", v=92 + v); two and comp("gm", b, "........O_______", v=92 + v, k=1)
        comp("st", b, ("..O...O...O..O..", "..O..O....O...O.", "..O...O...O..O..", "..O..O..O...O...")[q] if not two else "..O...O.", v=88 + v, gate=.9); two and comp("st", b, "..........O..O..", v=88 + v, k=1, gate=.9)
        dw.strum(b * 4, 1.9 if two else 3.85, PW(c), "D", 104 + v, .008); two and dw.strum(b * 4 + 2, 1.9, PW(ch(b, 1)), "D", 104 + v, .008)
        if mode == 1: dr(b, K=("o.o...o...o..oo.", "o..oo.....o.o...", "o.o...o...o..oo.", "o..oo.o...o.oooo")[q], S="........O.......", RD="o...x...o...x...", **({"C1": "o..............."} if q == 0 else {"C2": "o..............."} if q == 2 else {}))
        elif mode == 2: dr(b, K=("o..o..o.o.o..o..", "o.o..oo.o..o..o.", "o..o..o.o.o..o..", "o.o..oo.o.oo.oo.")[q], S=("....O.......O...", "....O..-....O..-")[q % 2], RD="o.x.o.x.o.x.o.x.", **({"C1": "o..............."} if q == 0 else {"C2": "x..............."} if q == 2 else {}))
        else: dr(b, K=("oo..oo..oo..oo..", "oo..oo..oo.ooooo")[q % 2], S="..o...o...o...o.", RD="o...o...o...o...", **({"C1": "o..............."} if q % 2 == 0 else {}))
B = AT["落ちる1"]; chorus(B, 0, 16, 1); fill(B + 3, "flam"); fill(B + 7, "tom"); fill(B + 11, "sync"); dr(B + 15, S="..........o.oo..", T4="............o.oo")
octs(B + 3, "r:2.5 G3:.5 A3:.5 C4:.5"); octs(B + 6, "r:2 | r:2"); octs(B + 11, "r:2.5 A3:.5 C4:.5 D4:.5"); octs(B + 13, "r:3 G4/2:1")
shut("落ちる1")
# ============ 4. 紅玉（電子音の四つ打ち。ファの上で、シが光る） ============
B = AT["紅玉"]
SP_ = {"G/F": "F4 B5 G5 D6 . B5 G4 D5 F5 . B5 G5 D5 . G5 B4", "Fmaj7": "F4 A5 E5 C6 . A5 C5 E5 F5 . C6 A5 E5 . A5 C5", "Em7": "E4 B5 G5 D6 . G5 B4 E5 G5 . D6 B5 G5 . E5 B4"}
for i in range(10):
    b = B + i; c = ch(b); s.six("gp", b, SP_[c], v=96); i < 8 and comp("gm", b, "O_______________", V={"G/F": "B4,D5,G5", "Fmaj7": "A4,C5,E5", "Em7": "G4,B4,D5"}, v=84 + i); i % 2 == 0 and s.mel("be", b, "r:1.5 B5:.5 r:1 F6:1", v=88, gate=1.6)
    if i < 8: dr(b, st="hk", K="o...o...o...o...", S="....o.......o..." if i >= 4 else "............o...", O="..o...o...o...o.", H="x.-xx.-xx.-xx.-x" if i >= 2 else "................"); bl(b, ("..r-..r-..r-.rr-", "..r-..r-..r-..i-")[i % 2], 108, "fb"); comp("st", b, ("O..O..O.....O...", "O..O....O..O....")[i % 2], v=88 + i, gate=.7)
    if i >= 4: dr(b, v=.9, K="o...o...o...o...", **({"C1": "o..............."} if i == 4 else {}), RB="..x...x...x...x." if i < 8 else "................"); ch_(dw, b * 4, 3.9, PW(c), 90 + i * 2)
for i, t in ((3, "r:3.5 C6:.5"), (7, "r:3 A5:.5 C6:.5")): s.mel("be", B + i, t, v=96, gate=1.4)
for k, (q, f) in enumerate(((0, 6), (.75, 8), (1.5, 6), (2.5, 5), (3, 6), (4, 10), (4.75, 8), (5.5, 6))): t = (B + 8) * 4 + q; d = (.7, .7, .9, .45, .9, .7, .7, 2.4)[k]; ch_(rf if d < .9 else dw, t, d, P(f), 114 + k); s.add("bs", t, d, {6: 29, 8: 31, 5: 28, 10: 33}[f], 114); s.hit("dr", t, "K", 120); s.hit("dr", t, "C1" if k in (0, 5) else "O", 110); [s.add("hs", t, d, p, 104) for p in ((n2m("F4") + {6: 0, 8: 2, 5: -1, 10: 4}[f]), n2m("C5"), n2m("B4") if f != 6 else n2m("F5"))]
dr(B + 8, S="....O.......O..."); dr(B + 9, S="....O.....oooOoO", T4="..............oo")
shut("紅玉")
# ============ 5. 牡牛（3つずつの、走るリズム） ============
B = AT["牡牛"]; G12 = "o.oo.oo.oo.o"
def gal(b, pat, v=112, f=None, g=None):
    """1小節を12に分けて、ギターとベースとキックを同じ形で"""
    f = FR[name(ch(b))] if f is None else f
    for i, c in enumerate(pat):
        if c == ".": continue
        n = next((j for j in range(i + 1, 12) if pat[j] != "."), 12) - i; t = b * 4 + i * T3; d = n * T3 * .93; ff = f if c == "o" else {"u": f + 2 if (f + 2) in (3, 5, 8, 10) else f + 3 if (f + 3) in (6, 8, 1, 3) else f + 1, "O": f}[c]
        if c == "O": ch_(dw, t, d, P(f), v + 6); s.add("bs", t, d, RT[name(ch(b))], 116)
        else: ch_(rf, t, d, P(ff), v - (0 if i % 3 == 0 else 8)); s.add("bs", t, d, RT[name(ch(b))], 110 if i % 3 == 0 else 98)
        s.hit("dr", t, "K", 118 if i % 3 == 0 else 106)
for i in range(12):
    b = B + i; c = ch(b); ans = 2 <= i <= 5
    if i < 11: gal(b, "...ooo...ooo" if ans else ("O..o.oo.oo.o", "o.oo.oo.oooo")[i % 2] if i < 10 else "O.....O.....")
    if i < 10: dr(b, S="...o.....o.." if not ans else "o.....o.....", RD="o.xo.xo.xo.x" if not ans else "x..x..x..x..", **({"C1": "o..........."} if i in (0, 6, 8) else {"CH": "o.........."} if i == 2 else {})); s.add("ree", b * 4, 3.8, RT[name(c)], 84)
    if ans: s.add("wob", b * 4 + 1, .95, RT[name(c)] + (12 if RT[name(c)] < 30 else 0), 104); s.add("wob", b * 4 + 3, .95, RT[name(c)] + (12 if RT[name(c)] < 30 else 0), 104)
    i in (0, 1, 6, 7, 8, 9) and comp("hs", b, ("O_______________", "O_______O_______")[i % 2], v=92 + i)
s.dr("dr", B + 1, S="........oooo"); s.dr("dr", B + 7, S=".......ooooo", T4="..........oo"); s.dr("dr", B + 9, S="......o.oooo", T4="........o.oo"); s.dr("dr", B + 10, S="......O.....", C1="o.....o.....")
hit12 = (B + 11) * 4; ch_(dw, hit12, 1.3, P(10), 118); s.add("bs", hit12, 1.3, 33, 114); [s.hit("dr", hit12, k, 118) for k in ("K", "S", "C1")]; comp("hs", B + 11, "O____", v=100)
shut("牡牛", 1); s.dr("dr", B + 11, S=".........ooo", T4="..........oo", v=1.0); cut("wob", hit12, 1e9)
# ============ 6. 落ちる2 ============
B = AT["落ちる2"]; chorus(B, 0, 16, 2, v=3); fill(B + 3, "hands"); fill(B + 7, "roll"); fill(B + 11, "flam"); dr(B + 14, S="............o.oo"); dr(B + 15, S="........o.ooO...", T4="..........o.o.oo")
FALLS = {"F6": "C5 A5 F5 . D5 C5 . A5 F5 D5 . C5 A4 . D5 F5", "C/E": "B4 G5 E5 . C5 B4 . G5 E5 C5 . B4 G4 . C5 E5", "G9": "A4 F5 D5 . B4 A4 . F5 D5 B4 . A4 F4 . B4 D5", "Am7": "G4 E5 C5 . A4 G4 . E5 C5 A4 . G4 E4 . A4 C5", "Dm7": "F5 D5 A4 . C5 F5 . D5 A4 C5 . D5 F5 . A5 F5", "Em7": "G5 E5 B4 . D5 G5 . E5 B4 D5 . E5 G5 . B5 G5", "Fmaj7": "A5 E5 C5 . F5 A5 . E5 C5 A4 . C5 E5 . A5 C6", "G": "B5 G5 D5 . B4 D5 . G5 B5 G5 . D5 B4 . D5 G5", "F": "A5 F5 C5 . A4 F5 . C5", "C": "G5 E5 C5 . G4 C5 . E5 G5 E5 . C5 G4 . C5 E5"}      # サビの後ろの粒: 3度ずつ落ちて、とちゅうで跳びかえる
for i in range(14): s.six("sq", B + i, FALLS[ch(B + i)], v=82)
octs(B + 3, "r:2.5 C4:.5 E4:.5 G4:.5"); octs(B + 11, "r:2.5 E4:.5 G4:.5 A4:.5"); octs(B + 13, "r:3 B4/2:1")
shut("落ちる2")
# ============ 7. 砂（シとファだけの和音。スネアが、1小節ごとに16分ずつ、おそくなる） ============
B = AT["砂"]
for i in range(8):
    b = B + i; k = i % 4; q = b * 4; sn = 2 + k * .25; hits = [(0, .7, 0), (.75, .45, 0), (1.25, .2, 1), (1.5, .45, 0)] + [(sn, 1.0 if k < 3 else 1.2, 0)] + ([(sn + 1, .2, 0), (sn + 1.25, 3.95 - sn - 1.25, (3, 1, 3, 1)[k])] if k < 3 else [])
    if i >= 4: hits = [(0, .45, 0), (.5, .2, 0), (.75, .45, 1), (1.25, .2, 0), (1.5, .45, 3)] + hits[4:]
    for t, d, f in hits: g = dw if d >= .7 else rf; ch_(g, q + t, d * .95, P(f), 120); s.add("bs", q + t, d * .95, {0: 23, 1: 24, 3: 26}[f], 116); s.add("ree", q + t, d * .9, {0: 35, 1: 36, 3: 38}[f], 96); s.hit("dr", q + t, "K", 122)
    s.hit("dr", q + sn, "S", 124); s.hit("ar", q + sn, "S", 118); s.hit("dr", q, "C1" if k == 0 else "CH", 112); dr(b, RB="o...o...o...o...")
    for t in (sn + .5, sn + .75): ch_(pn, q + t, .22, "x-x-x-x-2-10", 112 if t < sn + .6 else 100)      # シとド: 半音でぶつかる高い音
    s.rollh("hk", q + 3, 6 + k * 2, .95, "HatTight", 40, 84)      # 砂の粒
    i >= 4 and s.add("gm", q, 3.9, 74, 84); i >= 4 and s.add("gm", q, 3.9, 77, 80)
for i in range(2):      # くずれる: 全員が、同じ形のまま低くなっていく
    for k, (t, d, f) in enumerate(((0, .7, 6), (.75, .7, 5), (1.5, .45, 3), (2, .7, 3), (2.75, .7, 1), (3.5, .45, 0)) if i == 0 else ((0, 3.9, 0),)): t += (B + 8 + i) * 4; ch_(dw if d > .6 else rf, t, d * .95, P(f), 118); s.add("bs", t, d * .95, {6: 29, 5: 28, 3: 26, 1: 24, 0: 23}[f], 116); s.add("ree", t, d * .95, {6: 41, 5: 40, 3: 38, 1: 36, 0: 35}[f], 98); s.hit("dr", t, "K", 122); s.hit("dr", t, "S" if k % 2 else "T4", 116)
s.hit("dr", (B + 8) * 4, "C1", 116); s.hit("dr", (B + 9) * 4, "C2", 118); s.dr("dr", B + 9, T3="....o...........", T4="......o.....o...", K="....o.o.....o...")
shut("砂")
# ============ 8. 魚（しずかに。あとから、大きく） ============
B = AT["魚"]
for i in range(14):
    b = B + i; c = ch(b); r = RT[name(c)]; comp("dp", b, "O_______________", V=PAD, v=84 + i); s.add("sub", b * 4, 3.8, r + (12 if r < 31 else 0), 86); i % 2 == 0 and i < 10 and s.mel("be", b, "r:3 D5:1", v=60, gate=2.0)
    if i < 8: arp(b, 78 + i, L=((0, 1), (1.5, 2), (2.25, 4), (3.25, 3)) if i < 4 else ((0, 1), (.75, 2), (1.5, 3), (2.25, 4), (3.25, 5)))
    if i in (0, 2, 4, 6): [s.hit("ar", b * 4, k, 70 + i * 2) for k in ("K", "T4")]      # 遠くの、ゆっくりした鼓動
    if 4 <= i: comp("ap", b, "O_______________", v=60 + i * 2)
    if i >= 10: j = i - 10; dr(b, st="ar", v=.86 + j * .05, K=("o.......o.......", "o...o...o...o...")[j // 2], T4=("....x.......x.x.", "..x...x...x.x.xx", "..x.x.x...x.x.xx", "..o.o.o.........")[j], S=("................", "................", "........x...x.x.", "o.o.oooo........")[j], **({"C1": "o..............."} if j in (0, 2) else {})); ch_(dw, b * 4, 3.9, PW(c), 100 + j * 5); bl(b, "r-------r---r---", 100 + j * 4); comp("gm", b, "O_______________", v=88 + j * 6); comp("pno", b, "O_______O_______", v=88 + j * 4); comp("pno", b, "O_______O_______", V=PAD, v=84 + j * 4)
shut("魚")
# ============ 9. 闇（いちばん重い。ミの上に、ファが半音で乗る） ============
B = AT["闇"]; E1 = [(0, 5), (.5, 5), (.75, 5), (1, 6), (1.5, 5), (2, 3), (2.5, 5), (2.75, 5), (3, 6), (3.5, 8)]; E2 = [(0, 5), (.5, 5), (.75, 5), (1, 6), (1.5, 5), (2, 10), (2.75, 8), (3.5, 6)]
def dark(b, H, v=0):
    for i, (t, f) in enumerate(H): d = (H[i + 1][0] if i + 1 < len(H) else 4) - t; q = b * 4 + t; ch_(rf if d < .7 else dw, q, d * .95, P(f), 116 + v); s.add("bs", q, d * .95, {5: 28, 6: 29, 3: 26, 8: 31, 10: 33}[f], 116); s.add("ree", q, d * .92, {5: 40, 6: 41, 3: 38, 8: 43, 10: 45}[f], 92)
for i in range(10):
    b = B + i; dark(b, (E1, E2)[i % 2], min(6, i)); dr(b, K=("o.ooo.o.o.ooo.o.", "o.ooo.o.o..o..o.")[i % 2], S=("....O.......O...", "....O..o....O...")[i % 2] if i < 8 else "..O...O...O...O.", RD="o.o.o.o.o.o.o.o." if i < 8 else "o...o...o...o...", **({"C1": "o..............."} if i % 4 == 0 else {"CH": "o..............."} if i % 4 == 2 else {}))
    dr(b, st="hk", v=.9, K="o...o...o...o..."); i < 4 and [s.add("wob", b * 4 + t, d, p, 114) for t, d, p in ((1, .45, 41), (3, .95, 43 if i % 2 else 41))]; i >= 4 and comp("hs", b, ("O_____O_____O___", "O_____O___O_O___")[i % 2], v=98 + i)
    for t in ((1, 3) if i < 4 else ()): ch_(pn, b * 4 + t, .4, "x-x-x-x-7-3", 110)      # ミとファ
    i >= 4 and s.six("sq", b, "E5 E5 B4 E5 F5 . E5 B4 D5 . E5 E5 F5 . G5 F5", v=84)
fill(B + 3, "hands"); fill(B + 7, "sync")
for i, p in enumerate("E5 C5 A4 F5 D5 B4 G4 E5".split()):      # いちばん底を、8回踏む（ミから、また3度ずつ）
    t = (B + 10) * 4 + i; f = FR[p[0]]; ch_(dw, t, .9, P(f), 120); ch_(rf, t, .3, P(f), 114); s.add("bs", t, .9, LOW[p[0]] if p[0] in "CDB" else RT[p[0]], 118); s.add("ree", t, .9, RT[p[0]] + (0 if RT[p[0]] >= 34 else 12), 98); [s.hit("dr", t, k, 122) for k in ("K", "S", "T4")]; s.hit("dr", t, ("C1", "CH")[i % 2], 114); [s.hit("dr", t + .5 + j * .25, "K", 112) for j in range(2)]; [s.add("hs", t, .9, n2m(p) - o, 106) for o in (0, 12)]; s.add("hy", t, .9, n2m(p), 108)
shut("闇")
# ============ 10. 底（低い音が、ぜんぶ消える） ============
B = AT["底"]
for i in range(2): b = B + i; comp("ap", b, "O_______________", V={"Dm7": "D4,A4,C5,F5", "G": "D4,G4,B4,D5"}, v=96); comp("gm", b, "O_______________", v=96)
s.mel("be", B, "D6:1 A5:1 F6:1 C6:1 | B5:1 G5:1 D6:.5 r:1.5", v=88, gate=1.8); s.dr("dr", B + 1, S="..........oooooO", T4="............oooo", K="............o.oo", v=1.02)
shut("底")
# ============ 11. 空（上の層と下の層の旋律が、同時に重なる） ============
B = AT["空"]; chorus(B, 0, 8, 2, v=5); chorus(B, 8, 12, 1, v=6); chorus(B, 12, 16, 1, v=7); chorus(B, 16, 22, 3, v=7); chorus(B, 22, 24, 1, v=7)
for i in range(24):
    b = B + i; two = len(CH[b].split()) > 1; c = ch(b); comp("ss", b, ("O_____O___O_____", "O_____O_____O___")[i % 2] if not two else "O_____O_", v=100 + i // 4); two and comp("ss", b, "........O_____O_", v=104, k=1); comp("pno", b, ("O_____O___O_o_o_", "O___o_O_____O___")[i % 2] if not two else "O___O___", v=94); two and comp("pno", b, "........O___O___", v=94, k=1)
    s.dr("ar", b, S=("........O......." if 8 <= i < 16 or i >= 22 else "....O.......O..." if i < 8 else "................"), v=.9)
    if i < 22 and not two: s.six("sq", b, FALLS[c], v=84)
fill(B + 3, "tom"); fill(B + 7, "roll"); fill(B + 11, "flam"); fill(B + 15, "hands"); dr(B + 21, S="........ooooooOO", T4="..............oo")
octs(B + 12, "D4/2:1.5 C4:.5 A3:1 F4:1 | C4:1.5 B3:.5 G3:1 E4:1 | B3:1.5 A3:.5 D4:1 F4:1 | A4/2:3 r:1", 104)      # 「だれかの底で」の、2回め。ギターが、上の層の旋律を弾く
octs(B + 3, "r:2.5 E4:.5 G4:.5 A4:.5", 100); octs(B + 19, "r:2.5 C4:.5 E4:.5 G4:.5", 100)
for st in ("dr", "ar", "bs", "ree", "wl", "dw", "st", "ss", "pno", "gm"): cut(st, (B + 23) * 4 + .1, FIN("空"))
q = (B + 23) * 4; [cut(st, q - .02, q + .1) for st in ("wl", "dw", "ss", "pno", "gm", "bs", "ree")]; ch_(dw, q, 3.7, P(1), 120); wl.strum(q, 3.7, WS["C"], "D", 116, .012); s.add("bs", q, 3.7, 24, 118); s.add("ree", q, 3.6, 36, 96); [s.add("ss", q, 3.7, n2m(p), 110) for p in "C4,E4,G4,C5,E5".split(",")]; [s.add("pno", q, 3.8, n2m(p), 112) for p in "C2,C3,G3,C4,E4,G4".split(",")]; [s.add("gm", q, 3.7, n2m(p), 100) for p in "C5,E5,G5".split(",")]; s.dr("dr", B + 23, S="........o.......", C2="o...............")
shut("空")
# ============ 12. 見上げる → 8つの音を、下から上へのぼる ============
B = AT["見上げる"]
for i in range(8):
    b = B + i; c = ch(b); arp(b, 76); comp("dp", b, "O_______________", V=PAD, v=76); comp("ap", b, "O_______________", v=58); s.add("sub", b * 4, 3.8, RT[name(c)] + (12 if RT[name(c)] < 31 else 0), 78)
for i, p in enumerate("C3 E3 G3 B3 D4 F4 A4 C5".split()): t = (B + 8) * 4 + i * 2; [s.add("pno", t, (1.95 if i < 7 else 5.5), n2m(p) - o, 92 + i * 2 - o // 3) for o in (0, 12) if n2m(p) - o >= 36]
t = (B + 8) * 4; s.add("sub", t, 5.8, 36, 84); [s.add("dp", t, 1.95, n2m(x), 84) for x in "C3,G3".split(",")]; ch_(dw, t + 2, 1.8, "5-x-5-x-x-x", 74); [s.add("dp", t + 4, 1.95, n2m(x), 84) for x in "G2,D3,G3".split(",")]; cl.strum(t + 6, 1.9, "x-x-0-3-2-x", "D", 84, .03); cl.strum(t + 8, 1.9, "3-4-3-x-x-0", "D", 86, .03); [s.add("be", t + 10 + k * .25, 1.6, n2m(x), 90) for k, x in enumerate("F5 A5 C6 E6".split())]; [s.add("cp", t + 12, 1.95, n2m(x), 92) for x in "A3,C4,E4,A4".split(",")]; [s.add("gm", t + 14, 5.0, n2m(x), 96) for x in "C5,E5,G5".split(",")]; [s.add("ap", t + 14, 5.0, n2m(x), 80) for x in "C4,G4,E5".split(",")]; [s.add("dp", t + 14, 5.0, n2m(x), 80) for x in "C3,G3,E4".split(",")]; s.add("sub", t + 14, 4.5, 36, 84)
# ============ 歌（助詞の「は」「へ」は「わ」「え」と歌う。長さのうしろの t は、1拍の3分の1） ============
SING = {
    "天使": "A4じ1 F4め0.5 D4ん0.5 B3を1.5 r0.5 | G4は1 E4が0.5 C4せ0.5 A3ば1.5 r0.5 | r0.5 A3せ0.5 C4な0.5 E4か0.5 A4が1.5 r0.5 | G4み1 E4え0.5 D4た1.5 r1 | A4お1 F4れ0.5 D4た0.5 B3つ1.5 r0.5 | G4ば1 E4さ0.5 C4で2 r0.5 | r0.5 D4だ0.5 D4い0.5 F4ち0.5 A4を1.5 r0.5 | G4さ0.5 G4さ0.5 B4え2 r1 | A4か1 F4る0.5 D4い0.5 B3よ1 D4と0.5 r0.5 | G4わ1 E4ら0.5 C4う2 r0.5 | r0.5 A4そ0.5 A4の0.5 C5あ0.5 C5し0.5 A4が1 r0.5 | B4ふ0.5 B4る0.5 D5え0.5 D5て0.5 D5る1 r1",
    "落ちる1": "C5お0.75 C5ち0.25 A4て0.5 F4ゆ0.5 D5け2 | B4ま0.75 B4さ0.25 G4か0.5 E4さ0.5 C5ま1.5 r0.5 | A4だ0.75 A4れ0.25 F4も0.5 D4み0.5 B4な0.75 B4い0.75 r0.5 | G4ほ0.75 E4う0.75 A4え2 r0.5 | r0.5 D4ふ0.5 F4る0.5 A4え0.5 A4る0.75 r0.25 A4あ0.5 G4し0.5 | B4も0.75 B4と0.75 G4の1.5 r0.5 E4そ0.5 | A4の0.5 C5し0.5 C5た0.5 A4の1 r0.5 C5て0.5 D5を0.5 | r0.5 D5さ0.5 D5が0.5 B4し0.5 E5て1.5 r0.5 | C5お0.75 C5ち0.25 A4て0.5 F4ゆ0.5 D5け2 | B4ま0.75 B4だ0.25 G4し0.5 E4た0.5 C5え1.5 r0.5 | A4あ0.75 A4か0.25 F4り0.5 D4の0.5 B4な0.75 B4い0.75 r0.5 | G4ほ0.75 E4う0.75 A4え2 r0.5 | r0.5 F4さ0.5 A4さ0.5 D5え0.5 D5る0.75 r0.25 C5ひ0.5 C5と0.5 | B4の0.75 E5な0.75 D5を1.5 r1 | r0.5 C5ま0.5 C5だ0.5 A4だ0.5 B4れ0.5 D5も1 r0.5 | E5し0.75 D5ら0.25 C5な1 C5い1 r1",
    "紅玉": "r0.5 F5そ0.5 F5の0.25 r0.25 D5し0.5 B4た0.5 G4わ1 r0.5 | r0.5 E5あ0.5 E5か0.25 r0.25 C5い0.5 A4い0.5 F4し1 r0.5 | r0.5 B4な0.5 B4ん0.5 D5ま0.5 D5ん0.5 B4ね0.5 B4ん0.5 G4の0.5 | r0.5 A4ね0.5 A4つ0.5 C5を0.5 r0.5 E5だ0.5 C5い0.5 B4て0.5 | r0.5 F5ひ0.5 F5び0.25 r0.25 D5わ0.5 B4れ0.5 G4た1 r0.5 | r0.5 E5む0.5 E5ね0.25 r0.25 C5の0.5 A4お0.5 F4く1 r0.5 | r0.5 B4あ0.5 D5さ0.5 E5を1 r0.5 D5ひ0.5 B4と0.5 | C5つ0.5 r0.5 A4か0.5 C5く0.5 E5し0.5 C5て0.5 B4い0.5 C5た0.5 | r4 | r4",
    "牡牛": "D5よ2t D5ん1t B4ま2t B4ん1t G4の2t r1t E5つ1t E5の2t | C5よ2t C5ん1t A4ま2t A4ん1t F4の2t F4ひ1t D5づ2t D5め1t | A4い1t A4き1t C5を1t r1 A4は1t A4け1t C5ば1t r1 | B4し1t B4お1t D5が1t r1 B4み1t B4ち1t D5て1t r1 | A4い1t A4き1t F4を1t r1 A4す1t A4え1t F4ば1t r1 | G4し1t G4お1t E4が1t r1 G4ひ1t C5く2t r1 | C5ま2t C5ば1t C5た2t A4き1t r1t A4ひ1t C5と1t C5つ2t D5で1t | D5ま2t D5ち1t B4が2t r1t D5き2t D5え1t E5る2t r1t | D5そ2t D5れ1t B4で2t B4も1t G4う2t G4し1t E5わ2t r1t | C5う2t C5ご1t A4か2t F4な1t D5い1 r1 | r1t E4う1t G4ご1t C5け2t C5ば1t r1t B4だ1t B4れ1t D5か2t B4が1t | C5お2t C5ち1t E5る2t D5か1t C5ら1 r1",
    "落ちる2": "C5お0.75 C5ち0.25 A4て0.5 F4ゆ0.5 D5け2 | B4ま0.75 B4さ0.25 G4か0.5 E4さ0.5 C5ま1.5 r0.5 | A4だ0.75 A4れ0.25 F4も0.5 D4み0.5 B4な0.75 B4い0.75 r0.5 | G4ほ0.75 E4う0.75 A4え2 r0.5 | r0.5 D4へ0.5 F4い0.5 A4き0.5 A4と0.75 r0.25 A4わ0.5 G4ら0.5 | B4う0.75 B4た0.75 G4び1.5 r0.5 E4ゆ0.5 | A4か0.5 C5が0.5 r0.5 A4ひ0.5 C5と0.5 C5つ1 r0.5 | r0.5 D5ひ0.5 D5び0.5 B4わ0.5 D5れ0.5 E5る1 r0.5 | C5お0.75 C5ち0.25 A4て0.5 F4ゆ0.5 D5け2 | B4ま0.75 B4だ0.25 G4し0.5 E4た0.5 C5え1.5 r0.5 | A4な0.75 A4み0.25 F4だ0.5 D4よ0.5 B4り1.5 r0.5 | G4ふ0.75 E4か0.75 A4く0.5 A4え1.5 r0.5 | r0.5 F4さ0.5 A4さ0.5 D5え0.5 D5る0.75 r0.25 C5ひ0.5 C5と0.5 | B4の0.75 E5せ0.75 D5を1.5 r1 | r0.5 C5だ0.5 C5れ0.5 A4が0.5 r0.5 G4さ0.5 B4さ0.5 B4え0.5 | D5て1 C5い1 A4る1 r1",
    "砂": "r4 | r4 | r4 | r4 | B4あ1 G4し0.5 E4あ0.5 C5と1.5 r0.5 | A4さ1 F4え0.5 D4も2 r0.5 | r1 F4の0.5 F4こ0.5 A4ら1 C5な1 | B4い2.5 r1.5 | r4 | r4",
    "魚": "G4ひ1 E4と0.5 C4つ0.5 A3の1.5 r0.5 | F4ひ1 D4と0.5 B3み0.5 D4に1.5 r0.5 | r0.5 A3う0.5 C4み0.5 F4が0.5 r0.5 E4ぜ0.5 F4ん0.5 E4ぶ0.5 | D4し0.5 D4ず0.5 G4む2 r1 | G4さ0.5 G4さ0.5 E4え0.5 C4た0.5 r0.5 A3と0.5 C4し0.5 E4を0.5 | F4か1 D4ぞ0.5 D4え0.5 B3ず0.5 D4に1 r0.5 | r0.5 A4そ0.5 A4の0.5 C5め0.5 A4が0.5 r0.5 F4ぼ0.5 G4く0.5 | G4を0.5 r0.5 G4み0.5 B4つ0.5 D5け1 D5た1 | r4 | r4 | r0.5 C5こ0.5 C5た0.5 E5え0.5 D5が1 r0.5 C5で0.5 | C5な0.5 A4い0.5 r0.5 A4ま0.5 C5ま1.5 r0.5 | r0.5 C5ぼ0.5 C5く0.5 B4わ0.5 r0.5 G4ま0.5 C5だ0.5 r0.5 | D5お0.5 D5ち0.5 D5て0.5 B4ゆ0.5 D5く1 r1",
    "闇": "r4 | r4 | r4 | r4 | E5さ0.5 E5さ0.5 C5え0.5 A4る0.5 r0.5 F4も0.5 A4の0.5 C5の0.5 | D5な1 B4い1.5 r1.5 | E5い0.5 E5ち0.5 C5ば0.5 A4ん0.5 r0.5 C5そ0.5 C5こ0.5 A4で0.5 | r4 | r0.5 E5だ0.5 E5れ0.5 C5が0.5 r0.5 D5ひ0.5 E5と0.5 E5り0.5 | r4 | r4 | r4",
    "底": "r1 G4そ0.5 G4こ0.5 A4を1 r0.5 C5ぬ0.5 | D5け0.5 D5た0.5 E5ら1.5 r1.5",
    "空": "C5そ0.75 C5ら0.25 A4が0.5 F4あ0.5 D5る2 | B4あ0.75 B4し0.25 G4も0.5 E4と0.5 C5に1.5 r0.5 | A4お0.75 A4ち0.25 F4る0.5 D4ほ0.5 B4ど1.5 r0.5 | G4は0.75 E4れ0.75 A4て0.5 A4ゆ0.5 A4く1 r0.5 | r0.5 D4み0.5 F4あ0.5 A4げ0.5 D5れ0.5 D5ば0.5 r0.5 C5お0.5 | B4お0.75 B4き0.75 G4な1.5 r0.5 E4さ0.5 | A4か0.5 C5な0.5 A4の0.5 r0.5 C5は0.5 C5ら0.5 D5が0.5 r0.5 | r0.5 D5く0.5 D5も0.5 B4の0.5 D5よ0.5 E5う1 r0.5 | C5だ0.5 C5れ0.5 A4か0.5 F4の0.5 D5そ1 D5こ0.5 C5で0.5 | B4ぼ0.5 B4く0.5 G4ら0.5 E4わ0.5 C5そ1 C5ら0.5 B4で0.5 | A4だ0.5 A4れ0.5 F4か0.5 D4の0.5 B4そ1 B4ら0.5 A4で0.5 | G4ぼ0.5 G4く0.5 E4ら0.5 C4わ0.5 A4そ1 A4こ0.5 A4だ0.5 | r4 | r4 | r4 | r4 | C5お0.75 C5ち0.25 A4て0.5 F4ゆ0.5 D5け2 | B4ま0.75 B4だ0.25 G4し0.5 E4た0.5 C5え1.5 r0.5 | A4だ0.75 A4れ0.25 F4か0.5 D4の0.5 B4そ0.75 B4ら0.5 B4の0.75 | G4な0.75 E4か0.75 A4え2 r0.5 | r0.5 F4さ0.5 A4さ0.5 D5え0.5 D5る0.75 r0.25 C5ひ0.5 C5と0.5 | B4の0.75 E5な0.75 D5を1.5 r1 | r0.5 C5ぼ0.5 C5く0.5 A4わ0.5 B4も0.5 D5う1 r0.5 | E5わ0.5 E5す0.5 D5れ0.5 C5な1 C5い1.5",
    "見上げる": "r1 A4こ0.5 A4ん0.5 C5ど1 A4わ1 | G4ぼ0.5 G4く0.5 E4が2 r1 | r1 F4さ0.5 F4さ0.5 A4え1 F4る1 | D4ば0.5 D4ん0.5 G4だ2 r1 | r1 E4き0.5 A4こ0.5 C5え2 | B4ま0.5 B4す0.5 G4か2 r1 | r1 A4う0.5 C5え0.5 E5わ1.5 r0.5 | D5は1 D5れ1 B4て0.5 B4る1 r0.5 | C5よ4 | r4 | r4 | r4"}
_d = lambda x: float(x[:-1]) * T3 if x.endswith("t") else float(x)
def sung(n, t):
    o = []; q = 0.0; L = t.split("|"); assert len(L) == LEN[n], (n, len(L))
    for i, bar in enumerate(L):
        for k in bar.split():
            if k[0] == "r": q += _d(k[1:]); continue
            m = re.match(r"([A-G]\d)([ぁ-ゖー]+)([\d.]+t?)$", k); assert m, k; o.append((AT[n] * 4 + q, _d(m[3]), n2m(m[1]), m[2])); q += _d(m[3])
        assert abs(q - (i + 1) * 4) < 1e-6, (n, i + 1, q, bar); q = (i + 1) * 4.0
    return o
NOTES = sorted(e for n, t in SING.items() for e in sung(n, t)); assert all(p % 12 in WH for _, _, p, _ in NOTES)
def where(q):
    for n, _ in SC:
        if AT[n] * 4 - .01 <= q < FIN(n) - .01: return n, q - AT[n] * 4
    return SC[-1][0], 0.0
def tune(x):
    """1音ずつの歌い方。天使と魚は、話すように。サビは、3度ずつ落ちたあとの、跳ね上がる音を大きく。牡牛は、はっきり短く"""
    n, q = where(x["bar"] * 4 + x["pos"]); k = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if k == "chorus":
        if x["head"] or L >= .7 or q % 2 < .01: mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and L >= .7: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if n in ("牡牛", "闇", "紅玉"): return "!" if x["head"] or (up and x["midi"] >= x["prev"] + 3) else ""
    if n == "砂": return "!~" if L >= 1.4 else "!"
    if q % 1 > .01 and L <= .5: mk += "?"
    if up and x["midi"] >= x["prev"] + 5 and L >= .75: mk += "/"
    return mk + ("~" if L >= 1.4 else "")
def dynamics():
    base = {"天使": (-.14, .04), "落ちる1": (.12, .20), "紅玉": (-.02, .10), "牡牛": (.08, .18), "落ちる2": (.16, .24), "砂": (.06, .14), "魚": (-.24, .02), "闇": (.16, .24), "底": (-.10, .06), "空": (.22, .32), "見上げる": (-.24, -.18)}; o = []
    for n, (a, z) in base.items():
        for q in range(0, LEN[n], 2): st = (AT[n] + q) * 4; c = a + (z - a) * q / max(1, LEN[n] - 2); o += [[st, c - .05], [st + 3, c + .05], [st + 7.5, c]]
    return sorted(o)
VIB = {"verse": 9, "chorus": 20, "pre": 6, "bridge": 11, "build": 12, "solo": 12, "outro": 12, "空": 24}
VX = songvoc.Vox(s, SC, AT, KIND); VX.N["voc"] = NOTES; z_ = lambda n, a=0, z=None: ((AT[n] + a) * 4, (AT[n] + (LEN[n] if z is None else z)) * 4)
def PCS(b, d=0): c = ch(b // 4, 1 if b % 4 >= 2 else 0); return [9, 0, 4] if c == "Fmaj7" else [x % 12 for x in pc_chord(c)[1]]
def para(a, z, n, lo=52, hi=79, off=0.0):
    """歌を、白い鍵盤のまま n 段動かして重ねる（＝上の層・下の層の旋律）。高すぎる音・低すぎる音は、1オクターブ動かす"""
    o = []
    for b, d, p, k in NOTES:
        if a - 1e-6 <= b < z - 1e-6: q = next((x for m in (n, n - 1, n + 1) if (x := dia(p, m)) % 12 in PCS(b)), dia(p, n)) if d >= .7 else dia(p, n); q = q - 12 if q > hi else q + 12 if q < lo else q; o.append((b + off, d - off, q, k))
    return o
VX.N["voc2"] = sorted(VX.under(NOTES, PCS, *z_("落ちる1", 4)) + VX.under(NOTES, PCS, *z_("落ちる2")) + VX.under(NOTES, PCS, *z_("牡牛", 8)) + VX.under(NOTES, PCS, *z_("闇", 4, 10)) + para(*z_("空", 0, 12), -2) + VX.under(NOTES, PCS, *z_("空", 16)))      # 下の層（3度下）
VX.N["voc3"] = sorted(para(*z_("空", 0, 12), 2, hi=77) + VX.under(NOTES, PCS, *z_("空", 16), up=True, table=((3, 0), (4, 0), (5, 1.0), (7, 3), (8, 1.5), (9, 1.5))))                      # 上の層（3度上）
CH4 = [e for e in NOTES if (AT["空"] + 8) * 4 <= e[0] < (AT["空"] + 12) * 4]; VX.N["cho"] = sorted([(b + 16, d, p, k) for b, d, p, k in CH4])      # 「だれかの底で」の2回めは、うしろの声たちが歌う
VX.N["cho2"] = sorted([(b + 16 + .015, d, p, k) for b, d, p, k in para(*z_("空", 8, 12), 2)]); VX.N["cho3"] = sorted([(b + 16 + .02, d, p, k) for b, d, p, k in para(*z_("空", 8, 12), -2)])
FISH = [(9, 1, 1, "う"), (9, 2, 1, "え"), (9, 3, 1, "わ"), (10, 0, 1, "は"), (10, 1, .75, "れ"), (10, 1.75, .75, "て"), (10, 2.5, .5, "る"), (10, 3, .5, "か"), (10, 3.5, 1.4, "い")]; FP = "A4 C5 A4 C5 C5 B4 A4 G4 B4".split(); FR_ = 1.6      # 魚の声「上は 晴れてるかい」。速く・高く歌わせて、1.6倍にのばすと、大きな生きものの声になる
SHOUT = [("大地", 5, 0, "おちろ", 1), ("大地", 7, 0, "おちろ", 1), ("砂", 0, 3, "たて", .5), ("砂", 1, 3, "たて", .5), ("砂", 3, 0, "くずれる", .5), ("砂", 8, 0, "しずむ", .75), ("闇", 0, 3, "まだ", .5), ("闇", 1, 3, "した", .5), ("闇", 2, 3, "まだ", .5), ("闇", 3, 2.5, "したえ", .5), ("闇", 7, 0, "そこで", .5), ("闇", 9, 0, "ないている", .5), ("闇", 10, 0, "ふみ", 1), ("闇", 10, 2, "ぬけ", 1), ("闇", 11, 0, "ふみ", 1), ("闇", 11, 2, "ぬけ", 1)]
def shouts(p0=0):
    o = []
    for n, b, q, w, L in SHOUT:
        for i, k in enumerate(w): o.append(((AT[n] + b) * 4 + q + i * L, L * .92 if i < len(w) - 1 else max(L, .9), (67 if n != "闇" else 71) + p0 - (2 if i % 2 else 0), k))
    return sorted(o)
def sing(only=()):
    """歌わせる。only（voc・voc2・voc3・cho・fish・gang）を書くと、そこだけ"""
    W = lambda k: not only or k in only; soft = lambda a, f, c=1.1: dict(blend={"voice": "teto-soft", "amount": a}, consonant=c, formant=f)
    if W("voc"): VX.sing("voc", NOTES, "clear", tune, VIB, dynamics(), more=dict(consonant=2.0))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "clear", lambda x: "", {"chorus": 10, "pre": 5}, [], human=.3, more=soft(.45, 1.04, 1.15))
    if W("voc3"): VX.sing("voc3", VX.N["voc3"], "clear", lambda x: "", {"chorus": 10}, [], human=.35, more=soft(.5, .97))
    if W("cho"):
        for k, f in (("cho", 1.03), ("cho2", 1.08), ("cho3", .95)): VX.sing(k, VX.N[k], "clear", lambda x: "!" if x["head"] else "", {"chorus": 12}, [], human=.5, more=soft(.35, f, 1.5))
    if W("fish"):
        b0 = 40.0; N = [(b0 + ((b - 9) * 4 + q) / FR_, d / FR_, n2m(p), k) for (b, q, d, k), p in zip(FISH, FP)]; VX.sing("fishraw", N, "clear", lambda x: "~", {}, [], human=.3, more=soft(.5, 1.0, 1.6)); x = songvoc.treat(s.load("fishraw"), back=False).mean(1); i = int((s.sec(b0) - .06) * SR); y = x[i:i + int(9.4 / FR_ * s.b * SR)]; y = np.interp(np.arange(int(len(y) * FR_)) / FR_, np.arange(len(y)), y).astype(np.float32); o = np.zeros((int(s.dur * SR), 2), np.float32); j = int((s.sec((AT["魚"] + 8) * 4) - .06 * FR_) * SR); y = eq(y, hpf(90), pk(220, 3, .9), pk(1600, 2, .9), hs(5000, -2)); o[j:j + len(y)] = songvoc.double(np.stack([y, y], 1), 1.0, (.009, .015)) + y[:, None] * .8; sf.write(s.path("fish"), (o * .9 / np.abs(o).max()).astype(np.float32), SR, subtype="PCM_24"); open(s.path("fish") + ".key", "w").write("fish")
    if W("gang"):
        y = 0
        for k, p, f, d, pan in (("g1", 0, 1.0, 0.0, -.55), ("g2", -4, .95, .016, .6), ("g3", 0, 1.10, .028, .05), ("g4", -12, .90, .022, 0)):      # 3人＋1オクターブ下
            VX.sing(k, [(b, d_, max(52, dia(q + (12 if p == -12 else 0), {0: 0, -4: -2, -12: 0}[p]) - (12 if p == -12 else 0)), c) for b, d_, q, c in shouts()], "clear", lambda x: "!\\" if x["tail"] else "!", {}, [], human=.2, ends=False, more=dict(consonant=2.2, formant=f)); x = songvoc.treat(s.load(k), bright=.5).mean(1); x = np.concatenate([np.zeros(int(d * SR), np.float32), x])[:len(x)]; a = (pan + 1) * np.pi / 4; z = np.stack([x * np.cos(a), x * np.sin(a)], 1) * (.8 if k == "g4" else 1); y = z if isinstance(y, int) else y + z
        y = sat(y / np.abs(y).max() * 1.6, 1.4, .7, os_=4); sf.write(s.path("gang"), (y * .9 / np.abs(y).max()).astype(np.float32), SR, subtype="PCM_24"); open(s.path("gang") + ".key", "w").write("gang")
for n in SING:                    # 歌なしの版だけ: 声のリードが、歌の1オクターブ上で歌う
    for b, d, p, k in NOTES:
        if AT[n] * 4 <= b < FIN(n): s.add("mel", b, d * .97, p + 12, 92 + (6 if b % 1 == 0 else 0))
# ============ 混ぜる ============
FALL = [("大地", 1.75, 3), ("落ちる1", 1.5, 4), ("紅玉", 1.0, 3), ("落ちる2", 1.25, 3), ("砂", 2.5, 4), ("魚", 1.0, 3), ("闇", .75, 4)]      # 場面の終わりの何拍かで、音楽まるごとが3度（3〜4半音）すべり落ちる
def fx():
    """足音のひびき・床がぬける音・弦をこすり下ろす音・全員の一撃（上がっていく音は使わない）"""
    import sfx; o = np.zeros((int(s.dur * SR), 2), np.float32)
    def put(x, beat, lv, at=0.0):
        i = int((s.sec(beat) - at) * SR); j = max(0, -i); i = max(0, i); m = min(len(x) - j, len(o) - i); o[i:i + m] += x[j:j + m] * 10 ** (lv / 20)
    im = sfx.make("impact", 6.0, BPM); mt = sfx.make("metalhit", 5.0, BPM); sd = sfx.make("subdrop", 4.0, BPM); oh = sfx.make("onehit", 5.0, BPM, 1, 36); ps = sfx.make("pickscrape", 1.7, BPM); q = lambda n, b=0: (AT[n] + b) * 4
    f = int(1.1 * SR); step = im[:f] * np.linspace(1, 0, f)[:, None].astype(np.float32) ** .6
    for i in range(8): put(step, q("大地") + i * 2, -7 + (1.5 if i == 0 else 0))
    for n, b, v in (("大地", 4, -7), ("落ちる1", 0, -8), ("落ちる2", 0, -8), ("砂", 0, -5), ("闇", 0, -6), ("空", 0, -4), ("空", 8, -7), ("空", 16, -7), ("空", 23, -5)): put(im, q(n, b), v)
    for n, b, v in (("砂", 4, -12), ("闇", 4, -13), ("闇", 10, -12)): put(mt, q(n, b), v)
    for n, b, v in (("大地", 4, -10), ("砂", 0, -7), ("闇", 0, -9), ("空", 0, -7)): put(sd, q(n, b), v)
    far = eq(im[:int(2.4 * SR)], lpf(520), lpf(900)); far = sum(np.pad(far * g, ((int(d * SR), int((.5 - d) * SR)), (0, 0))) for d, g in ((0, 1), (.11, .35), (.23, .22), (.41, .12))); far[-4410:] *= np.linspace(1, 0, 4410)[:, None]; put(far.astype(np.float32), q("見上げる", 8) + 17, -11)      # 最後に、遠くで足音が1つ。だれかが、下で支えている
    put(oh, q("空"), -8); put(oh, q("空", 23), -8); put(ps, FIN("落ちる2"), -9, 1.68); put(ps, FIN("魚"), -10, 1.68); return o
def POST(M, S):
    """床がぬける所: 読む速さをおそくして、音の高さごと、3度すべり落とす"""
    for n, w, semi in FALL:
        a, z = FIN(n) - w, FIN(n)
        if M.seg and not (M.seg[0] <= a and z <= M.seg[1]): continue
        i, j = M.smp(a), M.smp(z); m = j - i; u = np.linspace(0, 1, m); r = 2 ** (-semi / 12 * np.clip(u * 1.25, 0, 1) ** 1.5); p = np.cumsum(r) - r[0]; x = S[i:j + 8].copy(); y = np.stack([np.interp(p, np.arange(len(x)), x[:, c]) for c in range(2)], 1).astype(np.float32); f = 200; y[-f:] *= np.linspace(1, 0, f)[:, None].astype(np.float32); S = S.copy() if S.base is None and i == 0 else S; S[i:j] = y
    return S
LOUD = {"大地": -12.4, "天使": -16.4, "落ちる1": -12.1, "紅玉": -13.4, "牡牛": -12.4, "落ちる2": -11.8, "砂": -11.7, "魚": -17.6, "闇": -11.5, "底": -16, "空": -11.1, "見上げる": -17.8}
_f = AT["魚"] * 4; SHAPE = [(_f, 0), (_f + 36, 0), (_f + 40, 1.0), (_f + 52, 4.0), (_f + 55.9, 5.0), (_f + 56, 0)]      # 魚の後半は、だんだん大きく
KTGT = [-5.0, 0, -2.5, -6.3, -7, -8, -9.3, -13.4, -19]; KICKS = ("dr", "hk"); BASSES = ("bs", "fb"); LEADS = {"*": ["hy"]}; SKIP = ("mel", "st", "sq", "gp", "be"); FADE = 2.5; RAMP = .03; DESC = "仮（重音テトの、重いギター × 電子音のラウドロック。ハ長調。大地の下の8つの層を、3度ずつ落ちていく）"
def cfg(vocal=True):
    d = lambda **k: k; H = lambda f: ("hpf", f); vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {
        "dr": d(lv=-18, rm=-30, pl=-32, au={"闇": 2.5, "砂": 2}), "ar": d(lv=-20, rm=-28, pl=-26, au={"大地": 2, "魚": -1}), "hk": d(lv=-20, rm=-32, au={"砂": -8, "闇": -4}),
        "bs": d(lv=-17.2, eq=[H(28), ("pk", 230, -1.5, 1)], comp=(3, 2.4, 18, 150), duck=1.8, rm=-30, au={"天使": -4, "魚": -3, "闇": -1.5}), "fb": d(lv=-18.5, eq=[H(30)], duck=2.5, rm=-28), "sub": d(lv=-23, eq=[H(24), ("lpf", 1200)], duck=2.0, au={"天使": -3, "魚": -1}), "ree": d(lv=-23, eq=[H(34), ("pk", 260, -2, 1)], w=.8, lo=140, duck=3, au={"闇": -4, "砂": -4}), "wob": d(lv=-22, eq=[H(30)], w=.9, lo=160, duck=1.5, rm=-28),
        "rf": d(lv=-18.6, eq=[H(62), ("pk", 300, -1.5, 1), ("pk", 800, 3, .8), ("pk", 3200, -2, 1)], rm=-28, duck=.8, **vk(2400, 2)), "dw": d(lv=-19.6, eq=[H(58), ("pk", 330, -1, 1), ("pk", 800, 3, .8), ("pk", 3200, -2, 1)], rm=-28, pl=-32, duck=.8, au={"落ちる1": -3, "落ちる2": -3, "空": -3, "天使": -3, "紅玉": -2, "見上げる": -4}, **vk(2300, 3)),
        "wl": d(lv=-21, eq=[H(78), ("pk", 300, -1.5, 1)], rm=-26, pl=-30, duck=.6, **vk(2400, 5)), "oc": d(lv=-20, eq=[H(170)], duck=.5, pl=-20, hl=-22, **vk(2300, 3)), "pn": d(lv=-22.5, eq=[H(160)], rm=-24, pl=-24), "cl": d(lv=-20.5, eq=[H(75)], w=1.05, pl=-20, hl=-20, au={"見上げる": -1}),
        "hs": d(lv=-20.5, eq=[H(170), ("pk", 420, -1.5, 1), ("hs", 8500, -1.5)], w=1.1, duck=2, rm=-28, pl=-22, au={"闇": -1.5, "牡牛": -2}, **vk(2300, 3.5)), "gm": d(lv=-24.5, eq=[H(330)], w=1.1, duck=2, au={"底": 2, "砂": 1}, **vk(2600, 3)), "ss": d(lv=-22.5, eq=[H(190), ("pk", 420, -1.5, 1), ("hs", 9000, -1.5)], w=1.15, duck=3, rm=-28, pl=-21, **vk(2300, 4)),
        "st": d(lv=-22.5, eq=[H(210), ("hs", 8500, -1.5)], w=1.1, duck=1.5, rm=-24, pl=-19, **vk(2400, 3)), "hy": d(lv=-20.5, eq=[H(230), ("pk", 3200, -1.5, 1), ("hs", 7500, -2)], w=.9, duck=1.5, pl=-18, hl=-21), "sq": d(lv=-25.5, eq=[H(260), ("hs", 7000, -2)], w=.8, pan=.3, duck=2, rm=-26, pl=-20, **vk(2400, 3)),
        "gp": d(lv=-21, eq=[H(230), ("hs", 8000, -1.5)], w=1.0, duck=1.5, pl=-19, **vk(2500, 3)), "be": d(lv=-24, eq=[H(300), ("hs", 7000, -2)], pan=-.25, pl=-18, hl=-17), "cp": d(lv=-23.5, eq=[H(140), ("pk", 3000, -1.5, 1)], w=1.1, pl=-20, hl=-17, **vk(2200, 3)), "dp": d(lv=-23.5, eq=[H(60)], w=.9, hl=-18), "ap": d(lv=-27.5, eq=[H(240)], w=1.1, hl=-16),
        "pno": d(lv=-20, eq=[H(60), ("pk", 300, -2, 1), ("pk", 3000, 1.2, 1)], comp=(4, 2.0, 14, 140), w=.95, duck=.6, rm=-24, pl=-22, hl=-20, au={"大地": 1, "天使": -4}, **vk(2000, 2.5)),
        "fx": d(lv=-20.5, rm=-30), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)}
    if vocal: C["gang"] = d(lv=-19, eq=[H(160), ("pk", 320, -1.5, 1), ("pk", 1800, 1.5, .8)], comp=(2, 3, 4, 90), rm=-20, pl=-17, hl=-26); C["fish"] = d(lv=-19, eq=[H(70)], rm=-26, pl=-14, hl=-9)
    else: C["mel"] = d(lv=-17.5, eq=[H(180), ("pk", 2600, 1, 1)], comp=(4, 2.2, 12, 140), duck=.5, pl=-18, hl=-23)
    return C
VOX = dict(vx=VX, main="voc", hold=1.5, bright=-1.0, back=[("voc2", 7.5, .75), ("voc3", 9.5, .85)], target={"*": -2.0, "天使": .1, "落ちる1": -1.8, "紅玉": -1.6, "牡牛": -1.6, "落ちる2": -1.8, "砂": -2.6, "魚": -.3, "闇": -2.0, "底": .4, "空": -1.8, "見上げる": -.2}, plate={"*": -18, "天使": -15, "魚": -14, "砂": -14, "底": -13, "見上げる": -14}, hall={"*": -25, "天使": -21, "魚": -17, "砂": -19, "底": -16, "見上げる": -19})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
