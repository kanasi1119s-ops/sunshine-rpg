#!/usr/bin/env python3
# U17-58「スーパーノヴァ」（仮）— 重音テト（クリア）のラウドロック。4分の4・148・ロ短調（いちばん低い弦をシまで下げたギター）。172小節・約4分45秒。
# 2026-12-27 人間「ラウドロックで1曲作ろう。タイトルはスーパーノヴァ」
# 物語: 燃えていないと、自分の重さでつぶれてしまう星。見上げてくれた「君」のために、もう少しだけ持ちこたえて、最後にぜんぶ光になる。鉄は君の血の赤になって、体の中から、君の鼓動を聞いている。曲名の言葉は、歌わない。
# この曲だけのもの:
#   ① 出だしの11の音は、本物の信号: 1987年2月23日、星が爆発したときのニュートリノ11個が、光より先に、岐阜の地下の水（カミオカンデII）に届いた。その時刻（12.4秒の間）を、テンポ148の8小節（12.97秒）に置く。ピアノは、時刻をそのまま使う（16分の升目とのずれは、平均9ミリ秒）
#      高さは、測られた強さ（MeV）× 9.1Hz に、いちばん近いロ短調の音。数字は、論文の表（Hirata ほか 1987。Phys. Rev. Lett. 58, 1490。12個のうち、6番めは雑音とされているので使わない）
#   ② その形（16分の 0・1・3・5・15・17・19）が、重いリフ。半分の速さ（8分）にしたものが、サビの歌の頭（ファ♯・シ・ミ・ラ→ド♯ … ミ・ソ・ファ♯）。さらに「鉄」では、バンド全員が半分の速さで打つ
#   ③ 上がりきらずに落ちる所が3回（B → 声だけのサビの頭／早口 → 風／鉄 → 燃えつきる）。4回めで、本当に爆発する（形のくじ・種73535 の骨組み「にせの立ち上げが3つ」から）
#   ④ 「燃えつきる」は 8・4・2・1・半・4分の1小節と、半分ずつ短くなる。燃やすもの（水・灰・炭）と、もつ時間（700万年・50万年・600年・1年・半年・1日）は、太陽の25倍の星のもの。そのあと、4分の1秒の無音（芯がつぶれる時間）
#   ⑤ 長調の3度（レ♯）は、最後のサビの「血の赤に」まで、1回も出てこない
#   ⑥ 終わりは、出だしの11の音にもどる。さよならが先に届いていた。148の半分は74で、落ち着いた心臓の速さ。静かな所のバスドラは、はじめから、君の鼓動だった
# 形のくじからの引き直し: 1つめのサビを60秒あたりへ早めた／くり返す場面を減らした／終わりの「サビの途中でぷつっと」は残し、そのあとに「君の音」を足した
# 使わないもの: クラップ・上がっていく効果音・オーケストラの楽器・歌をなぞるリード・ブリッジミュートの刻み・ギターのビブラート・前の曲の「心臓の音」の素材（鼓動は、太鼓で作る）
# 使い方: python3 u17_58_supernova.py sing | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *; import songrun, songvoc, gtr as GT; from song1_expr import chord as pc_chord
GT.TU.update({6: 35, 5: 42, 4: 47, 3: 52, 2: 56, 1: 61})      # ドロップB: シ・ファ♯・シ・ミ・ソ♯・ド♯
TITLE = "スーパーノヴァ（仮）"; BPM = 148; WORK = os.environ.get("WORK", "/tmp/song58")
SC = [("十一粒", 8), ("リフ", 8), ("A1", 16), ("B1", 8), ("サビ1", 16), ("間奏", 8), ("早口", 16), ("風", 10), ("サビ2", 16), ("鉄", 12), ("燃えつきる", 16), ("サビ3", 16), ("朝", 10), ("君の音", 12)]
KIND = {"十一粒": "intro", "リフ": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "風": "bridge", "サビ2": "chorus", "鉄": "pre", "燃えつきる": "build", "サビ3": "chorus", "朝": "chorus", "君の音": "outro"}
AT = {}; _b = 0
for _n, _l in SC: AT[_n] = _b; _b += _l
BARS = _b; LEN = dict(SC)
s = Song(BPM, BARS, WORK, swing=.0, pre=1, tail=5.0, seed=58)
for n, p in dict(dr=20, bs=32, gl="loudL", gr="loudR", ol="openL", orr="openR", gc=42, tp=61, amb=53, ld="leadR", le="leadL", pno=64, deep=85, air=84, sub=36, mel=88).items(): s.use(n, p)
CHO = "Bm A/C# D E Gmaj7 F#m7 Em7 F#7sus4 Bm A/C# D E Gmaj7 A Bm Bm".split(); CH2 = "Bm A/C# D E Gmaj7 F#m7 Em7 F#7sus4 Gmaj7 A Bm7 E/G# Gmaj7 A Bm Cmaj7".split()
for n, c in {"十一粒": "Bm Bm Bm Bm Bm Em7 Bm Em7", "リフ": "Bm " * 8, "A1": "Bm Bm7 Gmaj7 Gmaj7 Em9 Em7 Cmaj7 F#7sus4 Bm A/C# D F#m7 Gmaj7 Em7 Cmaj7 F#7sus4", "B1": "Em7 F#m7 Gmaj7 A Bm7 A/C# D F#sus4", "サビ1": CHO, "間奏": "Bm Bm Gmaj7 A Bm D Cmaj7 F#",
             "早口": "Bm7 Bm7 Gmaj7 Gmaj7 Em7 Em7 F#m7 F#m7 Bm A/C# D E Gmaj7 A Cmaj7 F#sus4", "風": "Gmaj7 D/F# Em9 Dadd9 Cmaj7 Bm7 Em7 A/C# D F#sus4", "サビ2": CH2, "鉄": "Bm " * 8 + "Cmaj7 Cmaj7 Bm Bm", "燃えつきる": "Bm Bm Gmaj7 Gmaj7 Em9 Em9 F#sus4 F# Bm A/C# D E Gmaj7 A Bm Cmaj7",
             "サビ3": CH2[:14] + ["B", "B"], "朝": "Eadd9 F# G#m7 B/D# Eadd9 F# G#m7 F#sus4 Bm A/C#", "君の音": "Bm Bm Gmaj7 Gmaj7 Em9 Em9 A/C# D Gmaj7 A Badd9 Badd9"}.items(): s.chords(AT[n], c)
CH = s.CH; PCS = lambda b, d=0: pc_chord(CH[min(BARS - 1, int((b + min(d, 1) * .5) // 4))].replace("maj7", "").replace("add9", "").replace("m9", "m7"))[1]
# ピアノ・パッドの和音（歌の音のとなりの半音を、高い所に置かない）
HI = {"Bm": "D4,F#4,B4", "Bm7": "D4,F#4,A4", "A/C#": "C#4,E4,A4", "D": "D4,A4", "Dadd9": "D4,E4,A4", "E": "E4,G#4,B4", "Eadd9": "E4,G#4,B4", "Gmaj7": "D4,G4,B4", "F#m7": "C#4,E4,A4", "Em7": "E4,G4,B4", "Em9": "E4,G4,B4", "F#7sus4": "E4,F#4,B4", "F#sus4": "C#4,F#4,B4", "F#": "C#4,F#4,A#4", "A": "C#4,E4,A4", "Cmaj7": "E4,G4,B4", "B": "D#4,F#4,B4", "Badd9": "D#4,F#4,C#5", "E/G#": "E4,G#4,B4", "D/F#": "D4,F#4,A4", "G#m7": "D#4,F#4,B4", "B/D#": "D#4,F#4,B4"}
PAD = {"Bm": "B2,F#3,D4", "Bm7": "B2,F#3,A3", "A/C#": "C#3,A3,E4", "D": "D3,A3,D4", "Dadd9": "D3,A3,E4", "E": "E3,G#3,B3", "Eadd9": "E3,B3,F#4", "Gmaj7": "G2,D3,B3", "F#m7": "F#3,A3,C#4", "Em7": "E3,G3,B3", "Em9": "E3,B3,E4", "F#7sus4": "F#3,B3,E4", "F#sus4": "F#3,B3,C#4", "F#": "F#3,A#3,C#4", "A": "A2,E3,C#4", "Cmaj7": "G3,B3,E4", "B": "B2,F#3,D#4", "Badd9": "B2,F#3,D#4", "E/G#": "G#2,E3,B3", "D/F#": "F#2,D3,A3", "G#m7": "G#2,D#3,B3", "B/D#": "D#3,F#3,B3"}
# ギター: 澄んだ音の形／歪みの左（根音・5度・オクターブ）／歪みの右（3度や9度を足す）
SHP = {"Bm": "0-0-3-2-3-5", "Bm7": "0-0-3-2-1-5", "A/C#": "2-x-2-0-1-0", "D": "3-3-3-5-1-1", "Dadd9": "3-3-3-0-1-1", "E": "5-5-5-4-3-3", "Eadd9": "5-5-5-4-3-5", "Gmaj7": "x-1-0-3-3-1", "F#m7": "x-0-2-0-1-0", "Em7": "5-5-3-3-3-3", "Em9": "5-5-3-3-3-3", "F#7sus4": "x-0-0-0-5-5", "F#sus4": "7-7-7-7-5-5", "F#": "7-7-7-6-5-5", "A": "x-3-2-0-1-0", "Cmaj7": "1-1-0-0-3-3", "B": "0-0-4-2-3-2", "Badd9": "0-0-4-2-5-5", "E/G#": "x-2-0-0-3-3", "D/F#": "x-0-3-2-1-1", "G#m7": "x-2-4-2-3-2", "B/D#": "4-x-4-2-3-2"}
P = lambda n: f"{n}-{n}-{n}-x-x-x"
WL = {"Bm": P(0), "Bm7": P(0), "A/C#": "2-3-5-x-x-x", "D": P(3), "Dadd9": P(3), "E": P(5), "Eadd9": P(5), "Gmaj7": P(8), "F#m7": P(7), "Em7": P(5), "Em9": P(5), "F#7sus4": P(7), "F#sus4": P(7), "F#": P(7), "A": "x-3-5-5-x-x", "Cmaj7": "1-1-x-x-x-x", "B": P(0), "Badd9": P(0), "E/G#": "x-2-0-0-x-x", "D/F#": "x-0-3-5-x-x", "G#m7": P(9), "B/D#": "4-0-4-x-x-x"}
WR = {"Bm": "0-0-3-2-x-x", "Bm7": "0-0-3-2-x-x", "A/C#": "x-3-2-0-x-x", "D": "3-3-3-5-x-x", "Dadd9": "3-3-3-0-x-x", "E": "5-5-5-4-x-x", "Eadd9": "5-5-5-4-x-x", "Gmaj7": "8-8-8-7-x-x", "F#m7": "7-7-7-5-x-x", "Em7": "5-5-5-3-x-x", "Em9": "5-5-5-3-x-x", "F#7sus4": "7-7-7-7-x-x", "F#sus4": "7-7-7-7-x-x", "F#": "7-7-7-6-x-x", "A": "x-3-5-5-5-x", "Cmaj7": "1-1-0-0-x-x", "B": "0-0-4-2-x-x", "Badd9": "0-0-2-2-x-x", "E/G#": "x-2-0-0-3-x", "D/F#": "x-0-3-2-x-x", "G#m7": "9-9-9-7-x-x", "B/D#": "4-x-4-2-3-x"}
RT = {"B": 23, "C": 24, "C#": 25, "D": 26, "D#": 27, "E": 28, "F#": 30, "G": 31, "G#": 32, "A": 33}
root = lambda c: RT[c.split("/")[1]] if "/" in c else RT[re.match(r"[A-G]#?", c)[0]]
MIN, MAJ = [11, 1, 2, 4, 6, 7, 9], [11, 1, 3, 4, 6, 8, 10]
keyof = lambda b: MAJ if AT["サビ3"] + 14 <= b < AT["朝"] + 8 or b >= AT["君の音"] + 10 else MIN
def comp(st, b, pat, V=HI, v=92, **k): s.comp(st, b, V[CH[b]], pat, v=v, **k)
def bl(b, pat, v=98, st="bs", up=0, gate=.97):
    """ベース。r 根音・3・5・7・R 1オクターブ上・- のばす・. 休む・i＝次の根音のとなり"""
    c = CH[b]; r = root(c); q = {x % 12 for x in pc_chord(c)[1]}; bs = r % 12; K = keyof(b); ok = lambda i: (bs + i) % 12 in q; t3 = next((i for i in (4, 3, 5, 2) if ok(i)), 7); f5 = next((i for i in (7, 8, 9, 5, 6) if ok(i)), 7); s7 = next((i for i in (10, 11, 9) if ok(i)), 12); off = {"r": 0, "3": t3, "5": f5, "7": s7, "R": 12, "2": 14 if (bs + 2) % 12 in K else 12}; i = 0; R = s.R(st, b, pat); nr = root(CH.get(b + 1, c))
    while i < len(pat):
        L = 1
        while i + L < len(pat) and pat[i + L] == "-": L += 1
        if pat[i] != ".":
            p = r + off[pat[i]] if pat[i] in off else next(nr + j for j in (2, -1, 1, -2) if (nr + j) % 12 in K and nr + j >= 23); s.add(st, b * 4 + i / 4 + R.normal(0, .003), L / 4 * gate, p + up, v + (8 if i == 0 else 3 if i % 8 == 0 else -4) + (4 if pat[i] in "R2" else 0) + R.normal(0, 2))
        i += L
g_ = {n: s.gtr(n, 41 + i) for i, n in enumerate(("gl", "gr", "ol", "orr", "gc", "tp", "amb", "ld", "le"))}; gl, gr, ol, orr, gc, tp, amb, ld, le = g_.values()
def ch_(g, q, d, sh, v=112, sp=.007, sl=0, sec=.09):
    """歪みの和音を1回。sl＝何半音下から、すべり上げるか"""
    F = g.fr(sh); j = g.R.normal(0, .004)
    for i, k in enumerate(sorted(F, reverse=True)): g.S[k].append([q + j + i * sp, max(.04, d - i * sp), GT.TU[k] + F[k], float(np.clip(v - i * 2 + g.R.normal(0, 2), 30, 126)), sl, sec, False])
def arp(g, b, order, v=84, shp=None, step=.25):
    """分散和音。数字は弦（1＝いちばん細い）。弦は、次に同じ弦を弾くまで鳴らしたまま"""
    F = g.fr(shp or SHP[CH[b]]); n = len(order); I = [(i, int(c)) for i, c in enumerate(order) if c != "." and int(c) in F]
    for k, (i, c) in enumerate(I): nx = next((j for j, d in I[k + 1:] if d == c), n); g.note(b * 4 + i * step, max(.2, (nx - i) * step * .98), c, F[c], v + (6 if i % 4 == 0 else 0) + (4 if c == 1 else 0))
def line(g, b, txt, v=100, tr=0, oc=False, beat=0.0):
    """1音ずつのギター。音/何半音下からすべる:長さ、印は + ! - ~"""
    t = beat
    for k in txt.replace("|", " ").split():
        n, L = k.rsplit(":", 1); mk = "".join(c for c in L if c in "+-!~"); L = float(L.rstrip("+-!~")); q = n.split("/"); sl = float(q[1]) if len(q) > 1 else 0
        if n != "r":
            p = n2m(q[0]) + tr; st_ = 1 if p >= 71 else 2 if p >= 66 else 3 if p >= 61 else 4 if p >= 56 else 5; vv = float(np.clip(v + (10 if "+" in mk else 18 if "!" in mk else -10 if "-" in mk else 0) + g.R.normal(0, 2), 30, 124)); g.S[st_].append([b * 4 + t + g.R.normal(0, .005), L * (1.0 if "~" in mk else .97), p, vv, sl, min(L * .6, .10 + .035 * sl), False])
            if oc: g.S[min(6, st_ + 2)].append([b * 4 + t + .006, L * .97, p - 12, vv - 8, sl, min(L * .6, .10 + .035 * sl), False])
        t += L
    assert beat or abs(t / 4 - round(t / 4)) < 1e-6, (b, t, txt)
def wall(b, pl, pr=None, v=106): ol.pat(b, WL[CH[b]], pl, v, .97, .009); orr.pat(b, WR[CH[b]], pr or pl, v - 2, .97, .011)
def ambs(b0, n, v=82):
    """空間のギター: 1小節ずつ、和音を鳴らしてのばす"""
    for i in range(n): amb.strum((b0 + i) * 4, 3.95, SHP[CH[b0 + i]], "D", v, .06)
def ring(b, d=3.9, beat=0.0, v=108): ol.strum(b * 4 + beat, d, WL[CH[b]], "D", v, .012); orr.strum(b * 4 + beat + .01, d, WR[CH[b]], "D", v - 2, .014)
def dr(b, v=1.0, **k): s.dr("dr", b, v=v, **k)
def cut(st, a, z):
    """a〜z 拍の音を消し、a より前から続く音は a で止める（全員で止まる所）"""
    if st in s.g:
        for g in s.g[st]:
            for q in g.S: g.S[q] = [[n[0], min(n[1], max(.05, a - n[0])), *n[2:]] if n[0] < a - .03 and n[0] + n[1] > a else n for n in g.S[q] if not a - .03 <= n[0] < z - .03]
    else: s.ev[st] = [e if isinstance(e[1], str) or not (e[0] < a - .03 and e[0] + e[1] > a) else (e[0], max(.05, a - e[0]), *e[2:]) for e in s.ev[st] if not a - .03 <= e[0] < z - .03]
FILL = {"tom": dict(S="........o.o.....", T1="...........xo...", T3=".............xo.", T4="..............oo"), "sn": dict(S="........x-xxooOO"), "flam": dict(S="..........-xO.O."), "sync": dict(S="......o..o..o...", T4="........o..o..oo"), "down": dict(T1="........oo......", T2="..........oo....", T4="............oooo"), "one": dict(S="............o.oo"), "hands": dict(S="........oo..oo..", K="..........oo..oo"), "trip": dict(S="........o..o..o.", T4=".........x..x..x")}
def fill(b, k, v=1.0): dr(b, v=v, **FILL[k])
# ============ 信号（本物の時刻と強さ） ============
SIG = [(0, "F#3", 20.0), (.107, "B2", 13.5), (.303, "C#2", 7.5), (.324, "E2", 9.2), (.507, "A2", 12.8), (1.541, "E4", 35.4), (1.728, "G3", 21.0), (1.915, "F#3", 19.8), (9.219, "E2", 8.6), (10.433, "B2", 13.0), (12.439, "E2", 8.9)]
_near = lambda mev, k=9.1: min((q for q in range(20, 90) if q % 12 in MIN), key=lambda q: abs(q - 69 - 12 * np.log2(mev * k / 440)))
assert all(_near(m) == n2m(p) for _, p, m in SIG)      # 高さは、強さ × 9.1Hz に、いちばん近いロ短調の音
def signal(st, b0, v=0, tr=0, octave=True, late=True, hold=7.9, skip=()):
    for t, p, m in SIG:
        if p in skip or t > 5 and not late: continue
        q = t / s.b; nx = [u / s.b for u, r, _ in SIG if t < u < 5 and (n2m(r) - n2m(p)) % 12 in (1, 11)]; d = (nx[0] if nx else hold) - q if q < 12 else 3.4; vv = 86 + 13.5 * np.log2(m / 6.3) + v      # となりの半音が来たら、前の音をはなす
        s.add(st, b0 * 4 + q, d, n2m(p) + tr, vv); octave and s.add(st, b0 * 4 + q + .004, d, n2m(p) + 12 + tr, vv - 9)
# ============ リフ（信号の形を、16分の升目で） ============
OCT = "x-x-5-x-8-x"; A5 = "x-3-5-5-x-x"
RF = [(0, 1, P(7), 30), (1, 2, P(0), 23), (3, 2, P(5), 28), (5, 7, A5, 33), (15, 2, OCT, 28), (17, 2, P(8), 31), (19, 5, P(7), 30)]
RESP = {"a": [(24, 3, P(0), 23), (27, 1, P(0), 23), (28, 2, P(3), 26), (30, 2, P(1), 24)], "b": [(24, 2, P(0), 23), (26, 3, P(5), 28), (29, 1.5, P(3), 26), (30.5, 1.5, P(2), 25)], "c": [(24, 1.5, P(0), 23), (26, 1.5, P(0), 23), (28, 1.5, P(8), 31), (30, 2, P(7), 30)], "hold": [(24, 7.6, P(0), 23)], "none": [], "up": [(24, 2, P(3), 26), (26, 2, P(5), 28), (28, 2, P(7), 30), (30, 2, A5, 33)]}
def riff(b, resp="a", v=0, drums="full", top=True, bass=True, end=None):
    """2小節のリフ。end＝最後の和音（19）をのばす長さ（16分）"""
    R = [x for x in RF if not (end and x[0] == 19)] + ([(19, end, P(7), 30)] if end else []) + RESP[resp]
    for q, d, sh, r in R:
        t = b * 4 + q / 4; sl = 2 if q == 15 else 1 if q in (28, 29) and resp in "ab" else 0; vv = (116 if q in (1, 15, 19) else 110) + v; ch_(gl, t, d / 4 * .97, sh, vv, .006, sl, .07); ch_(gr, t + .004, d / 4 * .97, sh if sh != A5 else "x-3-5-5-5-x", vv - 2, .007, sl, .07)
        if bass: s.add("bs", t, d / 4 * .96, r if q != 15 else r + 12, 112 if d >= 2 else 102)
    if resp != "none": [s.add("pno", b * 4 + q / 4, d / 4 * .98 if q != 5 else 2.4, n2m(p) + o, 108 + (8 if q == 15 else 0) - (8 if o else 0) + v) for q, d, p in ((0, 1, "F#3"), (1, 2, "B2"), (3, 2, "E2"), (5, 7, "A2"), (15, 2, "E4"), (17, 2, "G3"), (19, 5, "F#3")) for o in (0, 12)]      # 出だしのピアノが、同じ形で重なりつづける
    if bass and resp != "none": [s.add("bs", b * 4 + (12.5 + k) / 4, .24, p, 96 + k * 2) for k, p in enumerate((33, 30))]      # すき間を、ベースが下りてつなぐ
    if drums == "half": dr(b, K="oo.o.o........o.", S="........O.......", HC="....x...x...x...", C1="o..............."); dr(b + 1, K=".o.o....x..xo.o.", S="........O.....-.", HC="x...x...x...x...")
    elif drums == "full": dr(b, K="oo.o.o.x..o....o", S="....o..-....o...", HC="....x.x.x.x.x.x.", C1="o..............."); dr(b + 1, K=".o.o....o..xo.o.", S="....o..-....o.-.", HC="x.x.x.x.x.x.x...", O="..............x.")
    elif drums == "two": dr(b, K="oo.oo...o.x.o..o", S="..o...o...o...o.", HC="....x...x...x...", C1="o..............."); dr(b + 1, K=".o.oo...o...o.x.", S="..o...o...o...o.", HC="x...x...x...x...")
def hit_(q, d, ch, v=116, crash="C1", sn=True, piano=False, long=True):
    """全員で1回"""
    (ol if long else gl).strum(q, d, WL[ch], "D", v, .010); (orr if long else gr).strum(q + .006, d, WR[ch], "D", v - 2, .012); s.add("bs", q, d * .98, root(ch), 114); s.hit("dr", q, "K", 120); sn and s.hit("dr", q, "S", 116); crash and s.hit("dr", q, crash, 112)
    if piano: [s.add("pno", q, d, n2m(p), v - 8) for p in (HI[ch] + "," + PAD[ch]).split(",")]
# ============ 1. 十一粒 ============
B = AT["十一粒"]; signal("pno", B, v=6); s.mel("deep", B, "B1,F#2:16~", v=66, metric=False); s.mel("air", B, "F#4,C#5:8~", v=52, metric=False)
riff(B + 2, "none", v=4, drums="none", end=28); dr(B + 2, K="oo.o.o.........o", S="oo.o.O.........o", C1="o....o..........", C2="...............o"); dr(B + 3, K=".o.o............", S=".o.O............", C1="...o............")      # バンドが、同じ形で答える
for i in range(4): dr(B + 4 + i, v=.62 + i * .1, K="o.x.....o.x.....", T4="x.......x.......")      # 静かなバスドラは、君の鼓動（1分に74）
for (t, p, m), ch, c in zip(SIG[8:], ("Em7", "Bm", "Em7"), ("C1", "C2", "C1")): hit_(B * 4 + round(t / s.b * 4) / 4, (2.95, 4.9, .24)[(8.6, 13.0, 8.9).index(m)], ch, 112, c)
line(ld, B + 4, "r:1.5 F#4/2:2.5~ | E4:1.5~ D4:1.25~ r:1.25 | r:2 C#4:1 D4:1 | E4:1.5 F#4/2:1.25~ r:1.25", 92); dr(B + 7, S="............oooO", T4=".............o.o", K="............o.o.")
# ============ 2. リフ ============
B = AT["リフ"]; riff(B, "a", drums="half"); riff(B + 2, "b", drums="half"); riff(B + 4, "a", drums="full", v=2); riff(B + 6, "hold", drums="full", v=2); fill(B + 3, "flam"); s.dr("dr", B + 5, T1="............o...", T3=".............o..", T4="..............oo")
cut("dr", (B + 7) * 4 + 2, (B + 8) * 4); line(ld, B + 5, "r:3 B4/2:1+", 98); line(ld, B + 6, "A4:2~ F#4:2~ | E4:1~ r:3", 98)
# ============ 3. A1 ============
B = AT["A1"]
def cry(b, notes=("E4", "G3", "F#3"), t=1.75, v=112, both=True, tr=0):
    """信号の終わりの3つ（高く叫んで、低く落ちる）"""
    for k, (n, d) in enumerate(zip(notes, (.5, .5, 1.1))):
        p = n2m(n) + tr; q = b * 4 + t + k * .5
        for g in (gl, gr) if both else (gr,): g.S[2 if p >= 64 else 3 if p >= 57 else 4].append([q, d * .96, p, v + (6 if k == 0 else 0), 2 if k == 0 else 0, .08, False]); g.S[4 if p >= 64 else 5 if p >= 57 else 6].append([q + .006, d * .96, p - 12, v - 6, 2 if k == 0 else 0, .08, False])
BA = ("r--r--r-..r-5-7-", "r--r--5-r-....r-", "r--r--r-..5-R-5-", "r--r--r-......i-", "r--r--r-..r-3-5-", "r--r--5-r-....r-", "r--r--r-R-..5-r-", "r--r--5-r-5-7-i-", "r-r-r-r-R-r-5-7-", "r-r-5-r-r-5-3-i-", "r-r-r-R-r-r-5-i-", "r-r-5-r-R-5-r-i-", "r-r-r-r-R-7-5-r-", "r-r-5-r-r-r-5-i-", "r-r-r-r-r-r-R-5-", "r-r-r-R-5-r-3-i-")
for i in range(16):
    b = B + i; bl(b, BA[i], 98 + (4 if i >= 8 else 0))
    if i < 4: dr(b, v=.94, K=("o..o..x.........", "o..o......x..o.."), S="........o.......") if False else dr(b, v=.94, K=("o..o..x.........", "o..o......x..o..")[i % 2], S=("........o.......", "........o....-..")[i % 2], HC=("x.x.x.x.x.x.x.x.", "x.x-x.x.x.x-x.x.")[i % 2])
    elif i < 8: dr(b, v=.95, K=("o..o..x...o.....", "o..o......o..x..")[i % 2], S=("....o..-....o...", "....o.......o..-")[i % 2], HC=("x.x.x.x.x.x.x.x.", "x.x-x.x.x.x.x...")[i % 2], **({"O": "..............x."} if i % 2 else {}))
    elif i < 14: dr(b, v=.98, K=("o..o..x.o.o.....", "o..o..o...o..x..", "o..x..o.o.....x.")[i % 3], S=("....o..-....o...", "....o..-.-..o..-")[i % 2], RD="x.x.x.x.x.x.x.x.", **({"C1": "o..............."} if i in (8, 12) else {}))
    if i < 8 and i % 2 == 0: ch_(gl, b * 4, 1.4, WL[CH[b]], 108); ch_(gr, b * 4 + .004, 1.4, WR[CH[b]], 106)
    if i in (1, 3, 5): cry(b)
    if i >= 4: arp(gc, b, ("5...3.2...1.3...", "4...2...1......." if i == 5 else "4...2.3...1...2.", "5...2.3.1...2...", "4.3...2...1.3...")[i % 4], 84 + (4 if i >= 8 else 0))
    if 8 <= i < 14: orr.strum(b * 4, 3.9, WR[CH[b]], "D", 96, .014); i % 2 == 0 and ol.strum(b * 4, 3.9, WL[CH[b]], "D", 98, .012); i % 2 == 1 and ol.pat(b, WL[CH[b]], "D.......D...d.d.", 98, .97, .01)
cry(B + 7, ("E4", "C4", "B3"), 1.75, 110); [comp("pno", B + i, "O_______________", V=PAD, v=92) for i in (0, 4, 6, 8, 10, 12)]
for i, (pl, pr) in enumerate((("D...d...D.d.....", "D...d...D.d....."), ("D..D..D..D..D.D.", "D..D..D..D..D.D."))): b = B + 14 + i; wall(b, pl, pr, 108); dr(b, v=1.0, K=("o...o...o.o.....", "o..o..o..o..o.o.")[i], S=("....o.......o...", "...o..o..o..o.oo")[i], **({"C1": "o...............", "O": "x...x...x...x..."} if i == 0 else {"C2": "o..o..o..o......", "T4": ".............o.o"}))
line(ld, B + 14, "E4/2:1.5+ G4:.5 B4:1 D5/2:1+ | C#5:.75 B4:.75 A4:.75 F#4:.75 E4:.5 F#4:.5", 100)
# ============ 4. B1（上がりきらずに落ちる・1回め） ============
B = AT["B1"]
for i in range(8):
    b = B + i; bl(b, ("r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-5-i-", "r-r-r-r-R-r-r-r-", "r-r-r-r-R-r-5-i-")[i % 4], 100 + i); arp(gc, b, ("5.3.4.2.5.3.4.1.", "4.3.2.1.4.3.2.1.")[i % 2], 88 + i)
    if i < 4: dr(b, v=.88 + i * .03, K=("o...o...o...o...", "o...o...o...o.x.")[i % 2], T4=("..x...x...x...x.", "..x...x...x.x.x.")[i % 2], S="............o..." if i < 2 else "....o.......o...", **({"C2": "x..............."} if i == 0 else {})); orr.strum(b * 4, 3.9, WR[CH[b]], "D", 94 + i * 2, .02)
    elif i < 7: dr(b, v=1.0, K=("o.x.o.o.o.x.o...", "o..x..o.o...o.x.")[i % 2], S=("....o.......o..-", "....o..-....o.oo")[i % 2], O="x...x...x...x...", **({"C1": "o..............."} if i in (4, 6) else {})); wall(b, ("D.d.d.d.D.d.d.d.", "D.d.d.D.d.d.D.d.")[i % 2], ("D.......D.......", "D.....D.....D...")[i % 2], 102 + i)
    comp("pno", b, "O___o___O___o___" if i < 4 else "O___O___O___O_O_", v=88 + i * 2); comp("deep", b, "O_______________", V=PAD, v=70 + i * 2) if i < 4 else None
b = B + 7; wall(b, "D.D.D.D.D.D.....", "D.D.D.D.D.D.....", 114); dr(b, v=1.05, K="o.o.o.o.o.o.....", S="o.o.o.o.xxoo....", C1="o.......o.......")
for q in ("bs", "dr", "pno", "gc", "ol", "orr", "deep"): cut(q, b * 4 + 3, (b + 1) * 4)
line(ld, B + 4, "r:2 F#4/2:2~ | r:3 E4:1 | r:1 A4/2:3~ | F#4:3~ r:1", 90)
# ============ 5. サビ ============
QW = ("D.....d.D...d...", "D...d...d.D.....", "D.....d.D...d.d.", "D...d...d.D.d..."); QV = ("D.........D.d...", "D.....D.........", "D.........D...d.", "D.....D.....d.d."); PW = ("D.d.d.d.D.d.d.d.", "D.d.d.D.d.d.D.d.", "D.d.d.d.D.d.D.d.", "D.d.d.D.d.d.d.du"); PV = ("D...d.d.D...d.d.", "D...d.D.d...D.d.", "D...d.d.D.d.D...", "D...d.D.d...d.d.")
BC = ("r-r-r-r-r-r-R-5-", "r-r-r-R-r-r-5-i-", "r-r-r-r-R-r-5-r-", "r-r-5-R-r-5-r-i-"); KC = ("o.....o.o.......", "o..x..o...o...x.", "o.....o.o....x..", "o..x..o.o.x....."); SC_ = ("....o.......o...", "....o..-....o..-", "....o.......o.-.", "....o..-.-..o...")
KD = ("o.....oooo......", "o..x..o...oooo..", "o.oo..o.o....xoo", "o..x..o.oooo....")
def chorus(B, a, z, mode=1, v=0, k=0, pno=True):
    """mode 1＝壁をのばす・ライドを4分で（クラッシュの4分は、歌とぶつかって点が下がった 7.2 → 7.5）、2＝ライドの8分、3＝左の壁が走る・ツーバス、4＝半分の速さで大きく"""
    for i in range(a, z):
        b = B + i; j = i + k; wall(b, (PW if mode == 3 else QW)[j % 4] if mode != 4 else "D.........d.D...", QV[j % 4] if mode != 4 else "D...............", 106 + v); bl(b, BC[j % 4] if mode != 4 else ("r-----r-r---5-r-", "r-----r-r-r-5-i-")[j % 2], 104 + v)
        if mode == 4: dr(b, v=1.02, K=("o.....o.....x...", "o.....x...o.....")[j % 2], S="........O.......", RB="x...x...x...x...", **({"C1": "o..............."} if j % 2 == 0 else {}))
        else: dr(b, v=1.0 + v * .006, K=(KD if mode == 3 else KC)[j % 4], S=SC_[j % 4], **({"RD": "o...o...o...o...", "P": "..x...x...x...x."} if mode == 1 else {"RD": "x.x.x.x.x.x.x.x.", "RB": "....x.......x..."} if mode == 2 else {"RD": "o.x.o.x.o.x.o.x."}), **({"C1": "o..............."} if j % 4 == 0 else {"C2": "x..............."} if j % 4 == 2 and mode == 3 else {}))
        pno and comp("pno", b, ("O_____O___O_o_o_", "O___o_O_____O___", "O_____O___O_o_o_", "O___O___o_O___o_")[j % 4], v=96 + v)
B = AT["サビ1"]      # はじめの4小節: 声と、澄んだギターと、鼓動だけ
for i in range(4): b = B + i; arp(gc, b, ("5...3...2...1...", "4...3...2...1...", "5...4...2...1...", "5...3...2...1...")[i], 92); dr(b, v=.72, K="o.x.....o.x....."); s.add("sub", b * 4, 3.9, root(CH[b]) + 12, 84); comp("deep", b, "O_______________", V=PAD, v=70)
comp("pno", B, "O_______________", V=PAD, v=88); comp("pno", B + 2, "O_______________", V=PAD, v=86); ambs(B, 4)
s.dr("dr", B + 3, S="......-.x.xoxooO", T4="..........o.o.oo"); cry(B + 3, ("E4", "G#3", "F#3"), 1.75, 114)
chorus(B, 4, 14, 1); fill(B + 7, "flam"); fill(B + 11, "tom"); [arp(gc, B + i, ("5.3.2.1.3.2.1.2.", "4.3.1.2.3.1.2.3.")[i % 2], 86) for i in range(4, 14)]
chorus(B, 14, 16, 3, v=2, k=2); dr(B + 15, S="..........o.oxoO", T4="...........o...o")
for i, t in ((4, "r:2.5 G4:.5 A4:1"), (8, "D4:4~"), (12, "r:3 D4:1"), (14, "F#4/2:1+ B4:1 E4:1 A4:1"), (15, "F#4:.5 E4:.5 D4:1 C#4:.5 D4:.5 E4:.5 F#4:.5")): line(ld, B + i, t, 90 if i < 14 else 102)
# ============ 6. 間奏（倍の速さのドラムと、2本のリード） ============
B = AT["間奏"]; TA = ["F#4:.25+ B4:.5 E4:.5 A4:2.25~ r:.25 E5/2:.25+", "r:.25 G4:.5 F#4:1.25~ B4:.5 D5:.5 C#5:.5 A4:.5", "B4/2:1.5+~ D5:.5 G4:.75 A4:.25 B4:1", "C#5/2:1.5+~ E5:.5 C#5:.5 B4:.5 A4:1", "F#4:.25+ B4:.5 E4:.5 A4:2.25~ r:.25 E5/2:.25+", "r:.25 A4:.5 F#4:1.25~ A4:.5 D5:.5 F#5/2:1+", "E5/2:1.5+~ G4:.5 B4:.5 E5:.5 D5:.5 B4:.5", "C#5:1+ A#4:1 F#4:2~"]
def third(txt, up=True):
    """音階の3度上（または下）"""
    o = []
    for k in txt.split():
        n, L = k.split(":"); q = n.split("/")
        if n != "r": p = n2m(q[0]); d = -5 if q[0] == "F#4" and not up else next(i for i in ((3, 4) if up else (-3, -4)) if (p + i) % 12 in (MIN if "A#" not in q[0] else [10, 1, 6])) if (p % 12) in MIN else 3; p += d; n = NMS[p % 12] + str(p // 12 - 1) + ("/" + q[1] if len(q) > 1 else "")
        o.append(f"{n}:{L}")
    return " ".join(o)
NMS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
for i, t in enumerate(TA): line(ld, B + i, t, 106); line(le, B + i, third(t, up=False), 100)
riff(B, "a", drums="two", v=2); riff(B + 4, "up", drums="none", v=2)
for i in (2, 3, 6, 7): b = B + i; wall(b, PW[i % 4], QV[i % 4], 108); bl(b, ("r-r-r-r-R-r-5-r-", "r-r-5-R-r-r-5-i-")[i % 2], 106)
for q in ("gl", "gr", "bs"): cut(q, (B + 6) * 4 - .02, (B + 6) * 4 - .01)
for i in (2, 3, 4, 5, 6): dr(B + i, K=("o.x.o...o.x.o...", "o...o.x.o...o.xo")[i % 2], S="..o...o...o...o.", HC="x...x...x...x...", **({"C1": "o..............."} if i % 2 == 0 else {}))
dr(B + 7, K="o...o...o...o...", S="..o...o.o.o.oooo", C2="o...o...........", T4="............o.oo"); fill(B + 3, "sn", .9)
# ============ 7. 早口（11こで1周する、16分の輪） ============
B = AT["早口"]; RING = [("F#4", 100), ("B4", 84), ("E4", 80), ("A4", 90), ("C#5", 88), ("E5", 102), ("C#5", 82), ("A4", 84), ("F#4", 88), ("E4", 78), ("B3", 82)]
for i in range(12 * 16):      # 4拍子の上を、11この音の輪がずれながら回る（11粒）
    n, v = RING[i % 11]; p = n2m(n); tp.S[1 if p >= 71 else 2 if p >= 66 else 3].append([B * 4 + i / 4 + tp.R.normal(0, .003), .3, p, v - 8 + (4 if i >= 128 else 0), 0, 0.0, False])
BR = ("r-..r...r-..5-7-", "r-..r-r...5-..i-", "r-..r...r-..R-5-", "r-..r-r-..5-r-i-")
for i in range(16):
    b = B + i
    if i < 8: bl(b, BR[i % 4], 104); dr(b, v=.95, K=("o...x...o.......", "o...o.x.......x.", "o...x...o.....x.", "o...o.x...o.....")[i % 4], S=("....-...-...O...", "....-..-....O..-")[i % 2] if i < 4 else ("....o..-....o.-.", "..-.o..-.-..o...")[i % 2], HC=("x.x-x.x.x-x.x.x.", "x.x.x-x.x.x.x-xx")[i % 2], **({"O": "..............x."} if i % 4 == 3 else {}), **({"C1": "x..............."} if i % 4 == 0 else {}))
    elif i < 15: bl(b, BC[i % 4], 102 + i // 4); dr(b, v=1.0, K=KC[i % 4], S=SC_[i % 4], RD="x.x.x.x.x.x.x.x.", **({"C1": "o..............."} if i in (8, 12) else {})); wall(b, (QW if i < 12 else PW)[i % 4], QV[i % 4], 98 + (i - 8))
    if i < 8 and i % 2 == 1: q = b * 4 + 3; ch_(gl, q, .45, WL[CH[b]], 110); ch_(gr, q + .004, .45, WR[CH[b]], 108); ch_(gl, q + .5, .45, WL[CH[min(BARS - 1, b + 1)]], 112); ch_(gr, q + .504, .45, WR[CH[min(BARS - 1, b + 1)]], 110)
    i >= 8 and i < 15 and comp("pno", b, "O___o___O___o___", v=88 + (i - 8))
b = B + 15; [hit_(b * 4 + q, d, "F#sus4", 114, c, piano=q == 1.5) for q, d, c in ((0, .7, "C1"), (.75, .7, "O"), (1.5, .5, "C2"))]; cut("tp", (B + 12) * 4, (B + 16) * 4); fill(B + 7, "hands", .95); fill(B + 11, "tom")
line(ld, B + 12, "B3:4~ | C#4:4~ | E4/2:3~ G4:1", 92)
# ============ 8. 風（静かな所。信号が、君の体を通りぬける） ============
B = AT["風"]; signal("pno", B, v=-10, tr=12, octave=False, skip=("C#2",)); ambs(B, 9, 84)
for i in range(10):
    b = B + i; comp("deep", b, "O_______________", V=PAD, v=72 + i); i >= 2 and arp(gc, b, ("5...3...2...1...", "4...2...3...1...", "5...2...3...1...", "4...3...2...1...")[i % 4], 84 + i)
    if i < 9: dr(b, v=.66 + i * .02, K="o.x.....o.x....."); s.add("sub", b * 4, 3.9, root(CH[b]) + (12 if root(CH[b]) < 31 else 0), 74 + i)
s.mel("air", B, "F#4,B4:4~ F#4,A4:4~ E4,B4:4~ E4,A4:4~ E4,B4:4~ D4,A4:4~ B3,G4:4~ A3,E4:4~ A3,D4:4~ B3,F#4:4~", v=54, metric=False)
b = B + 9; dr(b, v=1.0, K="o...o...o.o.o.o.", T4="o.x.o.x.o.x.oooo", S="........x.xxoooO"); wall(b, "D.......D...D...", "D.......D...D...", 104); bl(b, "r-r-r-r-r-r-r-i-", 104); cry(B + 8, ("E4", "G3", "F#3"), 2.75, 104)
# ============ 9. サビ2 ============
B = AT["サビ2"]; chorus(B, 0, 8, 1, v=2, k=1); chorus(B, 8, 12, 2, v=2); chorus(B, 12, 16, 3, v=3); fill(B + 3, "sync"); fill(B + 7, "tom"); fill(B + 11, "hands"); dr(B + 15, S="..........oooooO", T1="........oo......", T4="..............oo")
for i in range(14): arp(gc, B + i, ("..1..2..1..3..2.", "..2..1..2..3..1.")[i % 2], 90)
for i, t in ((0, "D4:4~"), (3, "r:1 E4/2:1+ G#4:1 F#4:1"), (4, "B3:4~"), (7, "r:2 E4:1 F#4:1"), (8, "D4:4~"), (9, "E4:4~"), (11, "r:1 B4/2:1+ G#4:1 E4:1"), (13, "C#4:4~"), (14, "F#4/2:1+ B4:1 E4:1 A4:1"), (15, "G4:1 E4:1 B3:2~")): line(ld, B + i, t, 90 if "~" in t and t.count(":") < 3 else 102)
# ============ 10. 鉄（半分の速さ。信号の形を、全員で打つ） ============
B = AT["鉄"]
def slab(b, v=0, drop=False, more=False):
    """4小節: リフを、8分の升目で"""
    for q, d, sh, r in [(x[0], x[1], x[2], x[3]) for x in RF]:
        t = b * 4 + q / 2; L = {5: 2.6, 19: 2.2}.get(q, d / 2 * .94); sh2 = sh if q != 5 else P(10) if not more else A5; ch_(gl, t, L, sh2, 118 + v, .005, 2 if q == 15 else 0, .1); ch_(gr, t + .004, L, sh2, 116 + v, .006, 2 if q == 15 else 0, .1); s.add("bs", t, L, r if r != 33 else 33, 118); s.hit("dr", t, "K", 124)
        s.hit("dr", t, "CH" if q in (0, 5) else "C2" if q in (15, 19) else "O", 108)
    for k, S_ in enumerate(("........O.......", "........O...-.-.", "........O.......", "........O.......")): dr(b + k, S=S_, RB=("....x...x...x...", "x...x...x.......", "x.......x...x...", "x...x...x.......")[k])
slab(B); slab(B + 4, 2, more=True)
for b_, r in ((B + 1, 0), (B + 5, 0)): s.hit("dr", b_ * 4 + 2.5, "K", 112); s.hit("dr", b_ * 4 + 3, "K", 116)
for b_ in (B + 3, B + 7): [ch_(g, b_ * 4 + 3 + k * .25, .22, P(n), 116, .004) for g in (gl, gr) for k, n in enumerate((3, 3, 1, 1))]; [s.add("bs", b_ * 4 + 3 + k * .25, .22, p, 114) for k, p in enumerate((26, 26, 24, 24))]; [s.hit("dr", b_ * 4 + 3 + k * .25, "K", 118) for k in range(4)]; s.hit("dr", b_ * 4 + 3, "S", 118); s.hit("dr", b_ * 4 + 3.5, "S", 120)
for i in range(2):      # 3回め: ドとシの間をゆれて、くずれていく
    b = B + 8 + i; [ch_(g, b * 4 + q, d, P(n), 118, .005, sl, .1) for g in (gl, gr) for q, d, n, sl in (((0, 1.4, 1, 0), (1.5, .9, 0, 0)) if i == 0 else ((3.5, 1.4, 1, 1),))]; [s.add("bs", b * 4 + q, d, p, 116) for q, d, p in (((0, 1.4, 24), (1.5, .9, 23)) if i == 0 else ((3.5, 1.4, 24),))]; dr(b, K="o.....o........." if i == 0 else "..............o.", S="........O......." if i == 0 else "................", CH="o...x...x......." if i == 0 else "..............o.")
line(ld, B + 9, "r:1.5 E4/2:2.5~ | F#4/2:4~", 96); dr(B + 10, v=.9, K="o.x.....o.x.....", T4="x.......x.......")
b = B + 11; [ch_(g, b * 4 + q, d, P(n), 120, .005) for g in (gl, gr) for q, d, n in ((1, .9, 0), (2, .22, 0), (2.25, .22, 0), (2.5, 1.45, 0))]; [s.add("bs", b * 4 + q, d, 23, 118) for q, d in ((1, .9), (2, .22), (2.25, .22), (2.5, 1.45))]; dr(b, v=1.05, K="....o...ooo.....", S="....O...ooO.....", CH="....o.....o.....")
# ============ 11. 燃えつきる（8・4・2・1・半・4分の1小節） ============
B = AT["燃えつきる"]; PNO8 = ("B2:2 F#3:.5 B3:.5 D4:1", "B2:1 F#3:1 A3:.5 D4:1.5", "G2:2 D3:.5 B3:.5 F#4:1", "G2:1 D3:1 A3:.5 B3:1.5", "E2:2 B2:.5 G3:.5 F#4:1", "E2:1 B2:1 E3:.5 G3:1.5", "F#2:2 C#3:.5 F#3:.5 B3:1", "F#2:1 C#3:1 F#3:.5 A#3:1.5")
for i, t in enumerate(PNO8): s.mel("pno", B + i, t, v=84 + i, gate=1.6); comp("deep", B + i, "O_______________", V=PAD, v=66 + i); dr(B + i, v=.6 + i * .02, K="o.x.....o.x.....")
ambs(B + 2, 6, 78); s.ev["pno"] = [e if not B * 4 - .1 <= e[0] < (B + 8) * 4 - .1 else (e[0], min(e[1], (int(e[0] / 4 + .02) + 1) * 4 + .04 - e[0]), *e[2:]) for e in s.ev["pno"]]; s.add("sub", (B + 4) * 4, 7.6, 28 + 12, 72); s.add("sub", (B + 6) * 4, 7.6, 30 + 0, 78)
for i in range(4):      # 4小節: 歩き出す
    b = B + 8 + i; bl(b, "r---r---r---r-i-" if i < 3 else "r-r-r-r-r-r-r-i-", 96 + i * 2); arp(gc, b, ("5.3.4.2.5.3.4.1.", "4.3.2.1.4.3.2.1.")[i % 2], 90 + i); dr(b, v=.86 + i * .04, K="o...o...o...o...", T4="..x...x...x...x." if i < 3 else "..x...x...x.x.xo", S="................" if i < 2 else "............o..." if i < 3 else "........o...o.o."); comp("pno", b, "O___o___O___o___", v=90 + i * 2); orr.strum(b * 4, 3.9, WR[CH[b]], "D", 92 + i * 3, .02)
line(ld, B + 11, "r:1 E4/2:1+ G#4:1 B4:1", 98)
for i in range(2): b = B + 12 + i; bl(b, "r-r-r-r-r-r-r-i-", 106); wall(b, "D.d.d.d.D.d.d.d.", "D.......D.......", 108 + i * 2); comp("pno", b, "O_o_O_o_O_o_O_o_", v=98 + i * 2); dr(b, v=1.0, K="o...o...o...o...", S="....o.......o..." if i == 0 else "o...o...o.o.o.o.", O="x...x...x...x...")
b = B + 14; bl(b, "r-r-r-r-r-r-r-r-", 112); wall(b, "DdDdDdDdDdDdDdDd", "D.D.D.D.D.D.D.D.", 112); comp("pno", b, "O_O_O_O_O_O_O_O_", v=104); dr(b, v=1.0, K="o.o.o.o.o.o.o.o.", S="x.x.x.x.xxxxoooo", C2="o.......o.......")
b = B + 15; [hit_(b * 4 + q, d, c, 118 + k, "C1" if k != 1 else "C2", piano=True) for k, (q, d, c) in enumerate(((0, .95, "Cmaj7"), (1, .95, "Cmaj7"), (2, .95, "F#")))]; dr(b, v=1.05, K="oooooooo........", S="....oooo........")      # 半小節（1日）→ 4分の1小節（鉄）→ 無音
# ============ 12. サビ3（爆発） ============
B = AT["サビ3"]; chorus(B, 0, 8, 3, v=6, k=0); chorus(B, 8, 12, 4, v=6); chorus(B, 12, 14, 3, v=6, k=2); chorus(B, 14, 16, 2, v=5, k=0); fill(B + 3, "hands"); fill(B + 7, "sync"); fill(B + 11, "sn"); dr(B + 15, S="........o.o.oooO", T4=".........o.o...o")
for i in range(16): i not in (8, 9, 10, 11) and arp(gc, B + i, ("..1..2..1..3..2.", "..2..1..2..3..1.")[i % 2], 94)
for i, t in ((0, "F#4:4~"), (1, "E4:4~"), (3, "r:1 E4/2:1+ G#4:1 B4:1"), (4, "D4:4~"), (5, "C#4:4~"), (7, "r:2 E4:1 F#4:1"), (8, "D4:4~"), (9, "E4:4~"), (10, "F#4:4~"), (11, "r:1 G#4/2:1+ B4:1 E5:1"), (12, "D4:4~"), (13, "E4:4~"), (15, "r:1 F#4/2:1+ B4:1 D#5:1")): line(ld, B + i, t, 92 if "~" in t else 106)
# ============ 13. 朝（ロ長調。ぷつっと止まる） ============
B = AT["朝"]
for i in range(8):
    b = B + i; wall(b, PW[i % 4], ("D.....D.....D...", "D...D.....D.....")[i % 2], 112); bl(b, ("r-r-R-r-r-r-R-5-", "r-r-R-r-5-r-R-i-")[i % 2], 108); arp(gc, b, ("1.2.3.2.1.2.3.2.", "1.3.2.3.1.3.2.3.")[i % 2], 94); comp("pno", b, ("O_____O_____O___", "O___O_____O_____")[i % 2], v=102)
    dr(b, v=1.04, K=("o...o...o...o...", "o...o...o...o.x.")[i % 2], S=("....o.......o...", "....o..-....o..-")[i % 2], RB="x...x...x...x...", P="..x...x...x...x.", **({"C1": "o..............."} if i % 2 == 0 else {}))
fill(B + 3, "tom"); fill(B + 7, "sync"); chorus(B, 8, 10, 3, v=7, k=0)
for i, t in ((0, "G#4/2:2+~ F#4:1 E4:1"), (1, "F#4:4~"), (2, "D#4:4~"), (3, "F#4:3~ G#4:1"), (4, "G#4/2:2+~ B4:2~"), (5, "A#4:4~"), (6, "G#4:4~"), (7, "F#4:4~")): line(ld, B + i, t, 98)
for q in ("bs", "dr", "pno", "gc", "ol", "orr", "ld"): cut(q, (B + 9) * 4 + 3.5, (B + 10) * 4)
# ============ 14. 君の音 ============
B = AT["君の音"]; signal("pno", B, v=-6)
for i in range(12): b = B + i; i < 11 and dr(b, v=.74 - max(0, i - 8) * .06, K="o.x.....o.x....."); i == 11 and dr(b, v=.5, K="o.x............."); i >= 2 and comp("deep", b, "O_______________", V=PAD, v=70 - max(0, i - 8) * 3)
ambs(B + 2, 8, 80); amb.strum((B + 10) * 4, 8.4, SHP["Badd9"], "D", 80, .08)
s.mel("pno", B + 2, "G2,D3:3.5 r:.5 | r:2 B3:1 D4:1", v=74, gate=1.3); s.mel("pno", B + 9, "A2:1 E3:1 A3:1 C#4:1 | B2:1 F#3:1 B3:1 C#4:.5 D#4:.5 | F#4:4~", v=78, gate=1.5); s.mel("air", B, "F#4,C#5:8~ D4,B4:8~ E4,B4:8~ E4,A4:4~ F#4,A4:4~ D4,B4:4~ C#4,A4:4~ D#4,F#4,C#5:8~", v=50, metric=False)
# ============ 歌（助詞の「は」「へ」は「わ」「え」と歌う。っ＝短い間） ============
SING = {
    "リフ": "r4 | r4 | r4 | r4 | r4 | r4 | r4 | r3 B3と0.5 D4ま0.5",
    "A1": "E4れ0.75 D4ば1.25 r1 B3つ0.5 D4ぶ0.5 | E4れ0.5 F#4る1.5 r1 F#4だ0.5 E4か0.5 | D4ら1 r0.5 D4も0.5 E4え0.75 D4て0.75 B3い0.5 | D4た2 r1 B3お0.5 D4も0.5 | E4た0.75 F#4い1.25 r1 E4も0.5 F#4の0.5 | G4ほ0.5 F#4ど1.5 r1 F#4む0.5 E4ね0.5 | D4に1 r0.5 E4お0.5 G4ち0.75 F#4て0.75 E4く0.5 | F#4る2 r1 D4だ0.5 E4れ0.5 | F#4か0.5 E4の0.5 r0.5 F#4よ0.75 A4る0.75 F#4を1 | r0.5 E4て0.5 E4ら0.5 F#4す0.5 r0.5 A4た0.5 A4め0.5 F#4じゃ0.5 | E4な0.5 F#4い2 r0.5 F#4く0.5 F#4ず0.5 | A4れ0.75 F#4な0.75 E4い0.5 r0.5 C#4よ0.5 E4う0.5 F#4に1 | r0.5 B4ひ0.75 A4か0.5 r0.25 F#4て0.5 D4い0.5 E4た0.5 | G4だ0.5 F#4け2.5 r1 | r4 | r4",
    "B1": "r0.5 E4な0.5 E4の0.5 G4に0.5 r0.5 F#4き0.5 G4み0.5 A4わ0.5 | A4み0.5 B4あ0.5 A4げ0.5 F#4た1.5 r1 | r0.5 B4ち0.5 B4い0.5 A4さ0.5 B4な0.5 D5ゆ0.5 B4び0.5 A4で0.5 | C#5ぼ0.5 B4く0.5 A4を1 r0.5 E4さ0.5 A4し0.5 B4た1.5 | r0.5 D5そ0.5 D5れ0.5 C#5だ0.5 B4け0.5 A4で0.5 | r0.5 E4も0.5 A4う0.5 C#5す0.5 B4こ0.5 C#5し1 r0.5 | r0.5 D5も0.5 D5ち0.5 C#5こ0.5 D5た0.5 E5え0.5 D5て1 | C#5い0.5 C#5ら0.5 B4れ0.5 C#5た1.5 r1",
    "サビ1": "F#4ま0.5 B4だ1 E4も1 A4え1 C#5ろ3.25 | r0.75 E5こ1 | G4こ1 F#4で3 | r3.5 | r0.5 D5き0.5 D5み0.5 B4の0.5 D5め0.75 C#5に0.75 B4と0.5 | A4ど0.5 B4く0.5 C#5ま1 A4で1.5 r0.5 | r0.5 E4な0.5 G4ん0.5 B4ど0.5 D5で1 C#5も2.5 | r2.5 | F#4く0.5 B4ず1 E4れ1 A4る1 C#5な3.25 | r0.75 E5ぼ1 | D5く1 B4よ2.5 | r4 | r0.5 B4も0.5 B4や0.5 D5す0.5 D5も0.5 C#5の0.5 B4が1 | r0.5 C#5つ0.5 C#5き0.5 E5よ1 D5う0.5 C#5と1 | B4も3 r1 | r4",
    "早口": "r0.5 F#4ね0.5 F#4が0.5 F#4い0.5 F#4ご0.5 F#4と0.5 B4を1 | r0.5 A4か0.5 A4け0.5 F#4ら0.5 F#4れ0.5 E4た1 r0.5 | r0.5 F#4か0.5 F#4な0.5 F#4え0.5 F#4る0.5 D5ち0.75 B4か0.75 | B4ら0.5 A4わ0.5 F#4な0.5 F#4か0.25 r0.25 F#4た0.5 D4け0.5 E4ど1 | r0.5 G4も0.5 G4え0.5 G4る0.5 r0.5 G4り0.5 B4ゆ0.5 B4う0.5 | A4に0.5 G4わ0.5 r0.5 G4た0.5 A4り0.5 B4て0.5 A4い0.5 G4た0.5 | r0.5 A4き0.5 A4み0.5 A4が0.5 A4わ0.5 C#5ら0.75 B4う0.75 | A4そ0.5 A4の0.5 F#4た0.5 E4び0.5 F#4に1.5 r0.5 | r0.5 B4し0.5 B4ん0.5 B4が0.5 D5す0.5 C#5こ0.5 B4し0.5 A4ず0.5 | A4つ0.5 r0.5 A4ひ0.5 C#5え0.5 B4て0.5 A4い0.5 E4た1 | r0.5 A4へ0.5 A4い0.5 A4き0.5 A4な0.5 D5か0.75 C#5お0.75 | B4で0.5 r0.5 B4ま0.5 B4た0.5 B4た0.5 G#4い0.5 E4た1 | r0.5 D5だ0.5 D5れ0.5 D5も0.5 B4し0.5 B4ら0.5 A4な0.5 B4い0.5 | C#5き1 C#5し0.5 A4む0.5 C#5お0.5 E5と1 r0.5 | r0.5 E5て0.5 D5つ0.5 B4が0.5 G4む0.5 G4ね0.5 B4に1 | C#5つ0.5 B4も0.5 C#5る0.5 F#4お0.5 F#4と1 r1",
    "風": "r1 B4い0.5 A4ま0.5 r0.5 F#4き0.5 A4み0.5 B4を0.5 | A4ぬ0.75 F#4け0.75 E4た0.5 D4の0.5 E4わ1.5 | r1 G4か0.5 F#4ぜ0.5 E4じゃ0.5 F#4な0.5 G4い1 | F#4ぼ0.75 E4く0.75 D4だ0.5 F#4よ2 | r0.5 E4ひ0.5 G4か0.5 B4り0.5 D5よ0.75 B4り0.75 r0.5 | A4さ0.5 B4き0.5 A4に0.5 F#4つ0.5 E4い0.5 F#4た1.5 | r0.5 G4じゅ0.5 G4う0.5 G4い0.5 B4ち0.5 r0.5 A4つ0.5 G4ぶ0.5 | A4の1 r0.5 C#5さ0.75 B4よ0.75 A4な1 | F#4ら3 r1 | r4",
    "サビ2": "F#4ま0.5 B4だ1 E4み1 A4え1 C#5ぬ3.25 | r0.75 E5き1 | G4み1 F#4え3 | r3.5 | r0.5 D5ひ0.5 D5か0.5 B4り0.5 D5わ0.75 C#5い0.75 B4つ0.5 | A4も0.5 r0.5 A4お0.5 B4く0.5 C#5れ1 A4て1 | r1 B4と0.5 D5ど1 C#5く3 | r2.5 | F#4さ0.5 B4よ1 E4な1 A4ら1 C#5が3.25 | r0.75 E5さ1 | D5き1 B4に2.5 | r4 | r0.5 B4き0.5 B4み0.5 D5の0.5 D5む0.5 C#5ね0.5 B4を1 | r0.5 C#5と0.5 C#5お0.5 E5り1 D5ぬ0.5 C#5け1 | B4る3 r1 | r4",
    "鉄": "r4 | r0.5 D4て0.5 F#4つ0.5 E4わ0.5 r0.5 D4も0.5 B3う0.5 r0.5 | r4 | r0.5 D4も0.5 F#4え0.5 E4な1 D4い1 r0.5 | r4 | r0.5 D4し0.5 F#4ん0.5 E4わ0.5 r0.5 D4も0.5 B3う0.5 r0.5 | r4 | r0.5 D4さ0.5 F#4さ0.5 G4え0.5 F#4な0.5 E4い1 r0.5 | r4 | r0.5 F#4ぼ0.5 A4く0.5 G4わ0.5 r0.5 F#4も0.5 D4う0.5 r0.5 | r4 | r4",
    "燃えつきる": "r1 F#4み1 F#4ず0.5 E4を1.5 | r1 D4も0.5 E4や0.5 F#4し0.5 B3て1.5 | r1 D4な1 D4な0.5 F#4ひゃ1.5 | E4く1 r0.5 D4ま0.5 B3ん0.5 D4ね1.5 | E4ん1.5 r0.5 G4き0.5 F#4み0.5 E4が1 | r0.5 E4ま0.5 G4だ1 r0.5 G4ど0.5 A4こ0.5 G4に0.5 | F#4も1 r0.5 E4い0.5 F#4な0.5 B4い1.5 | A#4こ1 F#4ろ2 r1 | F#4は0.5 F#4い0.5 E4を1 r0.5 F#4も0.5 G4や0.5 A4し0.5 | E4て1.5 r0.5 A4ご0.5 A4じゅ0.5 B4う1 | A4ま0.5 F#4ん0.5 A4ね1 F#4ん1.5 r0.5 | r4 | B4す0.5 B4み0.5 A4を0.5 B4も0.5 D5や0.5 B4し0.5 A4て0.5 r0.5 | C#5ろ0.25 r0.25 C#5ぴゃ0.5 B4く0.5 C#5ね0.75 C#5ん1.25 r0.5 | D5い0.5 D5ち0.5 C#5ね0.5 D5ん0.5 D5は0.5 D5ん0.5 C#5と0.5 D5し0.5 | E5い0.5 E5ち0.5 D5に0.5 E5ち0.5 r2",
    "サビ3": "F#4い0.5 B4ま1 E4ひ1 A4か1 C#5れ3.25 | r0.75 E5す1 | G4べ1 F#4て3 | r3.5 | r0.5 D5ぼ0.5 D5く0.5 B4の0.5 D5か0.75 C#5け0.75 B4ら0.5 | r0.5 A4ひ0.5 B4と0.5 C#5つ1 A4も1 r0.5 | r0.5 E4の0.5 G4こ0.5 B4さ0.5 D5ず1 C#5に2.5 | r2.5 | F#4ち0.5 B4り1 E4に1 A4な1 C#5れ3.25 | r0.75 E5と1 | D5お1 B4く2.5 | r4 | r0.5 B4い0.5 B4つ0.5 D5か0.5 D5き0.5 C#5み0.5 B4の1 | r0.5 C#5ち0.5 C#5の0.5 E5あ1 F#5か1.5 | D#5に3.5 r0.5 | r4",
    "朝": "r0.5 B4よ0.5 G#4る0.5 B4を0.5 D#5さ1 C#5い0.5 B4て0.5 | r0.5 A#4ひ0.5 A#4る0.5 C#5に0.5 D#5す1 C#5る1 | r0.5 B4い0.5 B4ち0.5 B4ど0.5 D#5き0.75 C#5り0.75 B4の0.5 | D#5あ1 F#5さ1 D#5を0.5 C#5あ0.5 B4げ0.5 C#5る0.5 | r0.5 B4み0.5 B4あ0.5 G#4げ0.5 B4た0.5 r0.5 D#5き0.5 C#5み0.5 | C#5の0.5 r0.5 C#5ほ0.5 C#5ほ0.5 D#5を0.5 E5て0.5 D#5ら0.5 C#5せ0.5 | B4ば1 r0.5 B4ぼ0.5 B4く0.5 C#5わ0.5 D#5そ0.5 D#5れ0.5 | C#5で0.5 r0.5 B4お0.5 C#5わ0.5 D#5れ0.5 E5る0.5 D#5か0.5 C#5ら0.5 | F#4い0.5 B4ま1 E4ひ1 A4か1 C#5れ3.5 | r1",
    "君の音": "r4 | r4 | r0.5 F#4も0.5 D4う0.5 r0.5 D4ぼ0.5 E4く0.5 F#4わ1 | r0.5 E4い0.5 D4な0.5 B3い2 r0.5 | r0.5 G4き0.5 F#4み0.5 E4の0.5 r0.5 F#4う0.5 E4で0.5 D4の0.5 | E4な0.75 F#4か0.75 B3で2 r0.5 | r0.5 E4ま0.5 E4だ0.5 r0.5 A4あ0.75 F#4か0.75 E4く0.5 | F#4も0.75 E4え0.75 D4て0.5 F#4る1.5 r0.5 | r1 D4な0.5 E4か0.5 F#4か0.5 D4ら0.5 r1 | r0.5 E4き0.5 E4い0.5 F#4て0.5 E4る1.5 r0.5 | r1 F#4き0.5 F#4み0.5 E4の0.5 r0.5 D#4お1 | F#4と3 r1"}
def sung(n, t):
    """小節をまたいでのばす音は、次の小節の頭に食いこむ（次の小節は、そのぶん短く書く）"""
    o = []; q = 0.0; L = t.split("|"); assert len(L) == LEN[n], (n, len(L))
    for i, bar in enumerate(L):
        for k in bar.split():
            if k[0] == "r": q += float(k[1:]); continue
            m = re.match(r"([A-G]#?\d)([ぁ-ゖー]+)([\d.]+)$", k); assert m, k; o.append((AT[n] * 4 + q, float(m[3]), n2m(m[1]), m[2])); q += float(m[3])
        assert q >= (i + 1) * 4 - 1e-6 and (q < (i + 1) * 4 + 3.6), (n, i + 1, q, bar)
    assert abs(q - LEN[n] * 4) < 1e-6, (n, q); return o
NOTES = sorted(e for n, t in SING.items() for e in sung(n, t))
def tune(x):
    """1音ずつの歌い方: Aは低く話すように、Bは後半を強く、サビは頭と跳ぶ音を強く。早口はまっすぐ"""
    mk = ""; k, sc, L, up = x["kind"], x["scene"], x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if k == "chorus":
        if x["head"] or L >= .9 or x["pos"] % 2 == 0: mk += "!"
        if up and x["midi"] >= x["prev"] + 4 and L >= .9: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if sc == "早口": return "!" if x["head"] or (up and x["midi"] >= x["prev"] + 4) else ""
    if sc == "鉄": return "!"
    if x["pos"] % 1 and L <= .5: mk += "?"
    elif x["head"] and L >= .5: mk += "!" if k in ("pre", "build") else ""
    if up and x["midi"] >= x["prev"] + 5 and L >= .75: mk += "/"
    return mk + ("~" if L >= 1.5 else "")
def dynamics():
    base = {"A1": (-.12, 0), "B1": (-.04, .16), "サビ1": (.10, .18), "早口": (-.04, .12), "風": (-.18, -.10), "サビ2": (.15, .22), "鉄": (.06, .12), "燃えつきる": (-.18, .22), "サビ3": (.22, .30), "朝": (.24, .32), "君の音": (-.20, -.22)}; o = []
    for n, (a, z) in base.items():
        for q in range(0, LEN[n], 2): st = (AT[n] + q) * 4; c = a + (z - a) * q / max(1, LEN[n] - 2); o += [[st, c - .05], [st + 3, c + .05], [st + 7.5, c]]
    return o
VIB = {"verse": 9, "chorus": 20, "pre": 13, "bridge": 11, "build": 13, "outro": 10, "サビ3": 24, "朝": 24}
VX = songvoc.Vox(s, SC, AT, KIND); VX.N["voc"] = NOTES; z_ = lambda n, a=0, z=None: ((AT[n] + a) * 4, (AT[n] + (LEN[n] if z is None else z)) * 4)
UNDER = sorted(sum((VX.under(NOTES, PCS, *z_(*a)) for a in (("B1", 4), ("サビ1", 4), ("早口", 12), ("サビ2",), ("鉄",), ("サビ3",), ("朝", 0, 8))), [])); VX.N["voc2"] = UNDER
AH = {"サビ3": ("F#4 E4 D4 E4 D4 E4 E4 E4 D4 E4 D4 E4 D4 E4 F#4 F#4", "B4 A4 A4 B4 B4 A4 B4 B4 B4 A4 B4 B4 B4 A4 B4 B4"), "朝": ("G#4 F#4 F#4 F#4 G#4 F#4 F#4 F#4", "B4 A#4 B4 B4 B4 C#5 B4 B4")}      # 爆発と朝だけ、うしろで「あ」とのばす声
VX.N["cho"] = sorted((AT[n] * 4 + i * 4, 3.9, n2m(p), "あ") for n, (a, z) in AH.items() for i, p in enumerate(a.split())); VX.N["cho2"] = sorted((AT[n] * 4 + i * 4 + .02, 3.88, n2m(p), "あ") for n, (a, z) in AH.items() for i, p in enumerate(z.split()))
def sing():      # consonant: 重いバンドの中でも言葉が聞こえるように、子音を少し強く
    VX.sing("voc", NOTES, "clear", tune, VIB, dynamics(), more=dict(consonant=2.0)); VX.sing("voc2", UNDER, "clear", lambda x: "", {"chorus": 10, "pre": 6}, [], human=.3, more=dict(blend={"voice": "teto-soft", "amount": .45}, consonant=1.15, formant=1.04))
    for k, f in (("cho", 1.03), ("cho2", 1.09)): VX.sing(k, VX.N[k], "clear", lambda x: "~", {"chorus": 14}, [], human=.6, more=dict(blend={"voice": "teto-soft", "amount": .6}, consonant=1.0, formant=f))
for n in SING:                    # 歌なしの版だけ: 声のリードが、歌の1オクターブ上で歌う
    for b, d, p, k in NOTES:
        if AT[n] * 4 <= b < (AT[n] + LEN[n]) * 4: s.add("mel", b, d * .97, p + 12, 92 + (6 if b % 1 == 0 else 0))
# ============ 混ぜる ============
def fx():
    """爆発の低い一打・鉄の板・逆回しのシンバル（上がっていく音は使わない）"""
    import sfx; o = np.zeros((int(s.dur * SR), 2), np.float32)
    def put(x, beat, lv, at=0.0):
        i = int((s.sec(beat) - at) * SR); j = max(0, -i); i = max(0, i); m = min(len(x) - j, len(o) - i); o[i:i + m] += x[j:j + m] * 10 ** (lv / 20)
    im = sfx.make("impact", 6.0, BPM); rv = sfx.make("revcym", 1.62, BPM); mt = sfx.make("metalhit", 5.0, BPM); sd = sfx.make("subdrop", 4.0, BPM); q = lambda n, b=0: (AT[n] + b) * 4
    for n, b, v in (("十一粒", 2, -9), ("リフ", 0, -8), ("サビ1", 4, -8), ("サビ2", 0, -8), ("鉄", 0, -9), ("サビ3", 0, -5), ("朝", 0, -9)): put(im, q(n, b), v)
    for n, b, v in (("リフ", 0, -13), ("サビ1", 4, -11), ("サビ2", 0, -11), ("朝", 0, -13)): put(rv, q(n, b), v, 1.62)
    for b, v in ((0, -13), (4, -14), (8, -12), (11.25, -14)): put(mt, q("鉄", b), v)
    put(sd, q("サビ3"), -6); put(sd, q("鉄"), -9); put(sd, q("鉄", 11) + 2.5, -7); return o
_t0 = AT["サビ3"] * 4; _e = .25 / s.b; SHAPE = [(_t0 - _e - .04, 0), (_t0 - _e + .04, -70), (_t0 - .02, -70), (_t0 - .008, 0)]      # 芯がつぶれる4分の1秒は、ひびきも残さない（場面の境目の「音が急に小さくなる」ではなく、全員で止まる一度きりの無音）
LOUD = {"十一粒": -13.6, "リフ": -12, "A1": -14, "B1": -13.2, "サビ1": -12.4, "間奏": -11.5, "早口": -13.6, "風": -16.8, "サビ2": -11.9, "鉄": -11.9, "燃えつきる": -15, "サビ3": -11.3, "朝": -11.2, "君の音": -17.6}
KTGT = [-5.5, 0, -2.5, -6.3, -7, -8, -9.3, -13.6, -19]; KICKS = ("dr",); BASSES = ("bs",); LEADS = {"*": ["pno"], "リフ": ["ld"], "間奏": ["ld"]}; SKIP = ("mel", "tp"); FADE = 2.5; RAMP = .05; DESC = "仮（重音テトのラウドロック。1987年の信号の時刻と強さから作ったリフ）"
def cfg(vocal=True):
    d = lambda **k: k; H = lambda f: ("hpf", f); vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    WV = {"サビ1": -3.3, "サビ2": -3.5, "サビ3": -3, "朝": -3, "B1": -1.8, "早口": -2.3} if vocal else {}
    C = {
        "dr": d(lv=-18, rm=-30, pl=-32, au={"A1": -1, "早口": -1}), "sub": d(lv=-25, eq=[H(26), ("lpf", 1200)], au={"風": -7, "燃えつきる": -3}),
        "bs": d(lv=-17.5, eq=[H(30), ("pk", 230, -1.5, 1), ("pk", 900, 2, .8)], comp=(3, 2.4, 18, 150), duck=1.5, rm=-30, au={"A1": .5, "早口": .5}),
        "gl": d(lv=-18.5, eq=[H(70), ("pk", 300, -1.5, 1), ("pk", 620, 2, .8)], pan=-.92, rm=-28, pl=-34, duck=.8, **vk(2400, 2)), "gr": d(lv=-18.5, eq=[H(70), ("pk", 300, -1.5, 1), ("pk", 620, 2, .8)], pan=.92, rm=-28, pl=-34, duck=.8, **vk(2400, 2)),
        "ol": d(lv=-19, eq=[H(80), ("pk", 300, -1.5, 1)], pan=-.9, rm=-26, duck=.6, au=WV, **vk(2400, 5.5)), "orr": d(lv=-19, eq=[H(80), ("pk", 300, -1.5, 1)], pan=.9, rm=-26, duck=.6, au=WV, **vk(2400, 5.5)),
        "gc": d(lv=-22, eq=[H(150), ("pk", 260, -2, 1), ("pk", 2700, 1.2, 1)], w=.5, pan=-.45, rm=-20, pl=-21, hl=-25, duck=.6, au={"サビ1": -1, "サビ2": -3, "サビ3": -3, "朝": -2, "風": 1.5, "A1": .5}, **vk(2600, 2)), "tp": d(lv=-25, eq=[H(260), ("hs", 6000, -2)], w=.6, pan=.5, rm=-22, pl=-19, hl=-22, duck=.5, **vk(2400, 3)),
        "amb": d(lv=-24, eq=[H(140)], w=1.2, hl=-14, au={"風": -2.5}), "ld": d(lv=-18.5, eq=[H(170), ("pk", 420, -1.5, 1), ("hs", 6500, -1.5)], comp=(4, 2.4, 12, 160), pan=.12, duck=.5, pl=-19, hl=-20, au={"サビ1": -4, "サビ2": -5, "サビ3": -5, "朝": -5, "B1": -4, "早口": -5, "間奏": .5}, **vk(2300, 2)), "le": d(lv=-20, eq=[H(170), ("pk", 420, -1.5, 1), ("hs", 6500, -1.5)], comp=(4, 2.4, 12, 160), pan=-.35, duck=.5, pl=-19, hl=-20),
        "pno": d(lv=-20, eq=[H(60), ("pk", 300, -2, 1), ("pk", 3000, 1.2, 1)], comp=(4, 2.0, 14, 140), w=.95, duck=.6, rm=-24, pl=-22, hl=-20, au={"十一粒": 2.5, "リフ": 0, "間奏": 0, "サビ1": 1, "サビ2": 0, "サビ3": 0, "朝": .5, "B1": -1, "早口": -2, "風": 0, "君の音": 1}, **vk(2000, 2.5)),
        "deep": d(lv=-25, eq=[H(70)], w=.9, hl=-18, au={"風": 1, "君の音": 1}), "air": d(lv=-29, eq=[H(240)], w=1.1, hl=-16), "fx": d(lv=-20.5, rm=-30), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)}
    if not vocal: C["mel"] = d(lv=-17.5, eq=[H(180), ("pk", 2600, 1, 1)], comp=(4, 2.2, 12, 140), duck=.5, pl=-18, hl=-23)
    return C
VOX = dict(vx=VX, main="voc", hold=1.5, bright=-1.5, back=[("voc2", 7.5, .75), ("cho", 12, .9), ("cho2", 13, .9)], target={"*": -2.6, "リフ": -1.8, "A1": -2.0, "B1": -2.6, "サビ1": -2.2, "早口": -2.0, "風": -1.0, "サビ2": -2.1, "鉄": -1.8, "燃えつきる": -1.4, "サビ3": -2.1, "朝": -2.1, "君の音": -.5}, plate={"*": -18, "風": -14, "君の音": -14, "燃えつきる": -15}, hall={"*": -24, "風": -19, "君の音": -19, "燃えつきる": -20, "サビ3": -21, "朝": -21})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(); sys.exit()
songrun.main(globals())
