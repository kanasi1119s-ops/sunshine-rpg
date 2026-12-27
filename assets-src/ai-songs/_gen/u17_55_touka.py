#!/usr/bin/env python3
# U17-55「透過率100%（最新版）」（仮）— 重音テト（キュート）のカワイイ・フューチャーベース。4分の4・130・イ長調・134小節・約4分12秒。
# 2026-12-27 人間「透過率100%と愛してるゲームの最新版、眠れない辞書のポップロック版も作りましょう」
#   もとの曲は KFB04（kfb_04_sky.py、2026-11-27）。歌詞・歌の旋律・和音の並び・物語は同じ。音はプロ音源（tools/prosound）だけで、編曲と歌（調声）は新しく作り直した。
# 物語: 何日も続いた雨が上がった朝。窓を開けると、雨にみがかれた青。水たまりを飛びこえて土手へ走り、凧を上げる。雨の日に書いた手紙を糸に通すと、風に運ばれて昇っていく。夕方、糸を巻くてのひらに、青がまだ残っている。
# この版だけのもの:
#   ① 前奏: のき先の雨のしずくが、1粒 → 2粒 → 3粒とふえて、フックの旋律になる（はじめは、旋律の音がところどころ抜けている）。ぜんぶそろった所で窓が開いて、全員が同じ旋律を鳴らす
#   ② 凧 ＝ スライドギター。風に乗って、音から音へすべる。「上がる」では1小節ごとに高く、「届く」では、フックといっしょに飛ぶ
#   ③ 手紙が糸をのぼる所は、ガラスのプラックが、低いラから3オクターブと少し、1段ずつ上がる。最後の1段が、フックの1つめの音（ミ）になる
#   ④ 「雨の音を数え」: 言葉のあとに、しずくが 1つ・2つ・3つ
#   ⑤ ベースは、もとの曲の注文（フレットレス）と同じ。歌うように動く形も、もとの曲から
# 使わないもの: クラップ・上がっていく効果音・オーケストラの楽器・歌をなぞるリード・もとの曲の16分のかけ上がり（人間「パターン化されてる」）。歌詞に曲名の言葉は出さない（もとの曲と同じ）
# 使い方: python3 u17_55_touka.py sing | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *; import songrun, songvoc; from song1_expr import chord as pc_chord
TITLE = "透過率100%（最新版）（仮）"; BPM = 130; WORK = os.environ.get("WORK", "/tmp/song55")
SC = [("雨", 8), ("窓", 4), ("サビ1", 12), ("数える", 6), ("走る", 16), ("凧", 12), ("風", 10), ("上がる", 6), ("サビ2", 12), ("もっと上", 8), ("手紙", 16), ("届く", 12), ("夕方", 12)]
KIND = {"雨": "intro", "窓": "intro", "サビ1": "chorus", "数える": "bridge", "凧": "solo", "上がる": "build", "サビ2": "chorus", "もっと上": "chorus", "届く": "solo", "夕方": "outro"}
AT = {}; _b = 0
for _n, _l in SC: AT[_n] = _b; _b += _l
BARS = _b
s = Song(BPM, BARS, WORK, swing=.012, pre=1, tail=6.0, seed=55); s.rit = ((AT["夕方"] + 7) * 4 + 2, (AT["夕方"] + 9) * 4, .72)
for n, p in dict(drop=117, wch=118, lead=114, lead2=89, pop=115, fc=80, saw=115, choir=86, air=84, deep=85, grain=96, oct=91, glass=81, stab=95, dream=78, upr=68, gsoft=63, pianet=73, rhodes=74,
                 ac=55, spark=42, finger=56, slide=51, amb=53, fl=116, sub=36, fut=19, pic=11, chill=21, mel=88).items(): s.use(n, p)
KEY_A = [9, 11, 1, 2, 4, 6, 8]
CHS = "Dmaj9 E/D C#m7 F#m7 B9 E7sus4 Dmaj9 E/D C#m7 Bm7 Dm6 Aadd9".split()
s.chords(AT["雨"], "Bm7 Bm7 C#m7 C#m7 Dmaj9 Dmaj9 E7sus4 E9"); s.chords(AT["窓"], CHS[:4])
for n in ("サビ1", "凧", "サビ2", "届く"): s.chords(AT[n], CHS)
s.chords(AT["数える"], "F#m7 F#m7 Dadd9 Dadd9 Bm7 E7sus4"); s.chords(AT["走る"], "Aadd9 C#m7 Dadd9 F#m7 Bm7 Eadd9 Aadd9 E/G# F#m7 C#m7 Dadd9 A/C# Bm7 B9 E7sus4 E9"); s.chords(AT["風"], "Aadd9 Aadd9 F#m7 F#m7 Dadd9 Dadd9 Bm7 Eadd9 Dadd9 E7sus4")
s.chords(AT["上がる"], "Dmaj9 Eadd9 Fadd9 Gadd9 Asus4 Aadd9"); s.chords(AT["もっと上"], "F#m7 E/G# Aadd9 B9 Dadd9 Eadd9 Fadd9 Gadd9"); s.chords(AT["手紙"], "Aadd9 Aadd9 F#m7 F#m7 Dadd9 Dadd9 Eadd9 Eadd9 Aadd9 C#m7 Dadd9 B9 Bm7 Bm7 E7sus4 E9"); s.chords(AT["夕方"], "Dmaj9 Dmaj9 C#m7 C#m7 Bm7 Bm7 Dm6 Dm6 Aadd9 Aadd9 Aadd9 Aadd9")
CH = s.CH; PCS = lambda b, d=0: pc_chord(CH[min(BARS - 1, int((b + min(d, 1) * .5) // 4))])[1]
# 和音の置き方（まん中・広い方・のばす音・ギターの押さえ方）。半音のとなりどうしは作らない
MID = {"Dmaj9": "F#3,C#4,E4,A4", "E/D": "G#3,B3,E4,B4", "C#m7": "G#3,C#4,E4,B4", "B9": "A3,D#4,F#4,C#5", "E7sus4": "A3,D4,F#4,B4", "Dm6": "A3,D4,F4,B4", "Aadd9": "A3,C#4,E4,B4", "Eadd9": "G#3,E4,F#4,B4", "E9": "G#3,D4,F#4,B4",
       "Dadd9": "F#3,A3,E4,A4", "F#m7": "A3,C#4,E4,A4", "Bm7": "A3,D4,F#4,B4", "E/G#": "B3,E4,G#4,B4", "A/C#": "A3,E4,A4", "Fadd9": "A3,C4,G4,C5", "Gadd9": "B3,D4,G4,B4", "Asus4": "A3,D4,E4,A4"}
HI = {"Dmaj9": "C#4,F#4,A4,E5", "E/D": "B3,G#4,B4,E5", "C#m7": "C#4,E4,B4,E5", "B9": "D#4,A4,C#5,F#5", "E7sus4": "D4,A4,B4,E5", "Dm6": "D4,A4,B4,F5", "Aadd9": "C#4,E4,B4,E5", "Eadd9": "B3,G#4,B4,F#5", "E9": "D4,G#4,B4,F#5", "Dadd9": "D4,A4,E5",
      "F#m7": "C#4,E4,A4,E5", "Bm7": "D4,F#4,B4,F#5", "E/G#": "B3,G#4,B4,E5", "A/C#": "E4,A4,E5", "Fadd9": "C4,A4,G5", "Gadd9": "D4,B4,G5", "Asus4": "D4,A4,E5"}
PAD = {"Dmaj9": "F#3,C#4,A4", "E/D": "G#3,B3,E4", "C#m7": "G#3,E4,B4", "B9": "A3,D#4,F#4", "E7sus4": "A3,D4,B4", "Dm6": "A3,D4,F4", "Aadd9": "A3,E4,C#5", "Eadd9": "G#3,E4,B4", "E9": "G#3,D4,B4", "Dadd9": "F#3,D4,A4", "F#m7": "A3,E4,C#5", "Bm7": "A3,D4,F#4", "E/G#": "B3,E4,G#4", "A/C#": "A3,E4,A4", "Fadd9": "A3,C4,F4", "Gadd9": "B3,D4,G4", "Asus4": "A3,D4,E4"}
SHP = {"Dmaj9": "x-5-4-6-0-0", "E/D": "x-5-6-4-0-0", "C#m7": "x-4-6-6-0-0", "B9": "x-2-1-2-2-2", "E7sus4": "0-2-0-2-0-0", "Dm6": "x-x-0-2-0-1", "Aadd9": "x-0-2-4-2-0", "Eadd9": "0-2-4-1-0-0", "E9": "0-2-0-1-0-2", "Dadd9": "x-x-0-2-3-0", "F#m7": "2-4-2-2-2-0", "Bm7": "x-2-0-2-0-2", "E/G#": "4-2-2-1-0-0", "A/C#": "x-4-2-2-2-0", "Fadd9": "1-3-3-2-1-3", "Gadd9": "3-2-0-2-0-3", "Asus4": "x-0-2-2-3-0"}
RT = {"D": 38, "E/D": 38, "C#": 37, "F#": 30, "B": 35, "E": 28, "A": 33, "E/G#": 32, "A/C#": 37, "F": 29, "G": 31}
root = lambda c: RT.get(c) or RT[re.match(r"[A-G]#?", c)[0]]
def comp(st, b, pat, V=MID, v=92, **k): s.comp(st, b, V[CH[b]], pat, v=v, **k)
def bl(b, pat, v=96, st="fl", up=0, gate=.985):
    """フレットレスのベース。r 根音・3・5・7・R 1オクターブ上・9・- のばす・. 休む（もとの曲の動き方）"""
    c = CH[b]; r = root(c); q = {x % 12 for x in pc_chord(c)[1]}; bs = r % 12; ok = lambda i: (bs + i) % 12 in q; t3 = next((i for i in (4, 3, 5, 2) if ok(i)), 7); f5 = next((i for i in (7, 8, 9, 5, 6) if ok(i)), 7); s7 = next((i for i in (10, 11, 9) if ok(i)), 12); off = {"r": 0, "3": t3, "5": f5, "7": s7, "R": 12, "9": 14 if ok(14) or (t3 == 4 and (bs + 2) % 12 in KEY_A) else 12}; i = 0; R = s.R(st, b, pat)
    while i < len(pat):
        L = 1
        while i + L < len(pat) and pat[i + L] == "-": L += 1
        if pat[i] != ".": s.add(st, b * 4 + i / 4 + R.normal(0, .003), L / 4 * gate, r + off[pat[i]] + up, v + (8 if i == 0 else 3 if i % 4 == 0 else -4) + (5 if pat[i] in "R9" else 0) + R.normal(0, 2))
        i += L
BM = ("r-----..r-5-R---", "r-r-..5---r--3-5", "r-----..r-5-R-9-", "r-..r-3-5-R-7-5-"); BQ = ("r--r--5-r--R--5-", "r--3--5-R-----5-", "r--r--5-r--R--3-", "r--5--R-9--R-5-3"); BS = ("r-------5---R---", "r-----3-5-------", "r-------R---5-3-", "r---5---R-9-R-5-")
def sub(b, pat, v=100): s.comp("sub", b, [root(CH[b])], pat, v=v, gate=.97)
def arp(g, b, order, v=84, shp=None, ring=1.0):
    """ギターの分散和音: 数字＝弦（1 いちばん細い 〜 6）。同じ弦を次に弾くまで、のびる"""
    F = g.fr(shp or SHP[CH[b]]); n = len(order); st_ = 4 / n; I = [(i, int(c)) for i, c in enumerate(order) if c != "." and int(c) in F]
    for k, (i, c) in enumerate(I): nx = next((j for j, d in I[k + 1:] if d == c), n); g.note(b * 4 + i * st_, max(.2, (nx - i) * st_ * .98) * ring, c, F[c], v + (6 if i % (n // 4) == 0 else 0) + (4 if c == 1 else 0))
def line(g, b, txt, v=96, tr=0):
    """1音ずつのギター。音/何半音下からすべる:長さ"""
    t = 0.0
    for k in txt.replace("|", " ").split():
        n, L = k.rsplit(":", 1); mk = "".join(c for c in L if c in "+-!~"); L = float(L.rstrip("+-!~")); q = n.split("/"); sl = float(q[1]) if len(q) > 1 else 0
        if n != "r":
            p = n2m(q[0]) + tr; st_ = 1 if p >= 71 else 2 if p >= 66 else 3; g.S[st_].append([b * 4 + t + g.R.normal(0, .005), L * (1.0 if "~" in mk else .97), p, float(np.clip(v + (10 if "+" in mk else -10 if "-" in mk else 0) + g.R.normal(0, 2), 30, 124)), sl, min(L * .6, .10 + .035 * sl), False])
        t += L
    assert abs(t / 4 - round(t / 4)) < 1e-6, (b, t, txt)
def sweep(b, beat, n=13, dur=1.6, down=False, v=78):
    """ウインドチャイム: 曲の音だけで、シャララ"""
    P = [p for p in range(91, 121) if p % 12 in (9, 11, 1, 4, 6)][:n]; P = P[::-1] if down else P
    for i, p in enumerate(P): s.add("wch", b * 4 + beat + dur * (i / n) ** .85, .3, p, v - 14 * abs(i / n - .4))
H0, H1, H2, H3 = "E5:.25 F#5:.25 E5:.5+ A5:1+ r:.5 G#5:.5 E5:1", "E5:.25 F#5:.25 E5:.5+ B5:1+ r:.5 A5:.5 G#5:1", "C#5:.25 E5:.25 G#5:.5 C#6:1.5+ B5:.5 A5:1", "F#5:2+ r:.5 E5:.5 F#5:.5 A5:.5"
HOOK = [H0, H1, H2, "F#5:.25 G#5:.25 F#5:.5+ A5:1+ r:.5 G#5:.5 F#5:1", "F#5:.25 G#5:.25 F#5:.5+ B5:1+ r:.5 D#6:.5 B5:1", "B5:1.5+ A5:.5 B5:2", H0, H1, H2, "D5:.25 F#5:.25 D5:.5+ B5:1+ r:.5 A5:.5 F#5:1", "D5:.25 F5:.25 D5:.5+ A5:1+ r:.5 F5:.5 D5:1", "C#5:.5 E5:.5 A5:1+ C#6:2!"]
P1 = ("O__o__O_.o__o_O_", "O__o__o_O___o.o.", "O__o__O_.o__o_O_", "O_.o__O___o_O_o_")
gs = s.gtr("spark", 11); ga = s.gtr("ac", 12); gf = s.gtr("finger", 13); gk = s.gtr("slide", 14); gm = s.gtr("amb", 15)
def beatA(b, i, kit="pic", v=1.0, hat="HC", ride=False, crash=None):
    """ブレイクビート: 4小節で1まわり。ゴーストの位置と、開いたハットの場所が毎回ちがう"""
    K = ("o.....x...o.....", "o..x......o..x..", "o.....x.o....x..", "o..x..x...o.....")[i % 4]; S = ("....o..-.-..o..-", "....o....-..o.-.", "....o..-....o..-", "....o..-.-..o...")[i % 4]; H = ("x.x.x.x.x.x.x.x.", "x.x.x.x-x.x.x...", "x.x-x.x.x.x-x.x.", "x.x.x.x.x.x.x.x.")[i % 4]
    d = dict(K=K, S=S); d.update({"RD": "x.x.x.x.x.x.x.x.", "RB": "....x.......x..."} if ride else {hat: H}); (i % 4 == 1 and not ride) and d.update(O="..............x."); crash and d.update({crash: "o..............."}); s.dr(kit, b, v=v, **d)
def boom(b, i, v=1.0):
    """電子のキックとスネア（太さを足す）"""
    s.dr("fut", b, K=("o.....x...o.....", "o..x......o..x..", "o.....x.o....x..", "o..x..x...o.....")[i % 4], S="....o.......o...", v=v)
def fill(b, kind, kit="pic", v=1.0):
    F = {"tom": dict(S="........o.o.....", T1="..........xo....", T2="............o.x.", T4="..............oo"), "snare": dict(S="........x-xox-oo"), "stop": dict(S="....o...o.......", K="o.......o......."), "lin": dict(K="..........x...x.", S="........o..o.o..", T2="............x...", T4="...............o"), "run": dict(S="x.-.x.-.x-x-xoxo", T4="............x.o.")}[kind]; s.dr(kit, b, v=v, **F)
# ============ 1. 雨 ============
B = AT["雨"]
for i, t in enumerate(("r:1 A6:1 r:2", "r:1 B6:1 r:1 G#6:1", "E6:1 A6:1 r:1 E6:1", "E6:.25 F#6:.25 r:.5 B6:1 r:.5 A6:.5 r:1", "E6:.25 F#6:.25 E6:.5 A6:1 r:.5 G#6:.5 E6:1", "E6:.25 F#6:.25 E6:.5 B6:1 r:.5 A6:.5 G#6:1", "C#6:.25 E6:.25 G#6:.5 C#7:1.5 B6:.5 A6:1", "F#6:2 r:.5 E6:.5 F#6:.5 A6:.5")): s.mel("drop", B + i, t, v=100 if i < 4 else 94, metric=False, hum=.006)
R_ = s.R("雨つぶ")
for i in range(3, 8):                                                                          # うしろの、小さなしずく（和音の音だけ）
    C_ = [p for p in range(88, 105) if p % 12 in PCS((B + i) * 4)]
    for q in R_.choice(np.arange(16), size=3 + i // 2, replace=False): s.add("drop", (B + i) * 4 + q / 4 + R_.normal(0, .02), .2, int(R_.choice(C_)), 44 + R_.normal(0, 6))
s.mel("deep", B, "D3,F#3,A3:8~ | E3,G#3,B3:8~ | F#3,A3,C#4:8~ | D3,A3,B3:4~ | D3,G#3,B3:3.6~ r:.4".replace("8~ |", "8~"), v=78, metric=False); s.mel("grain", B, "F#4,C#5:8~ G#4,E5:8~ A4,E5:8~ A4,D5:4~ B4,D5:3.6~ r:.4", v=74, metric=False)
s.mel("dream", B + 2, "C#3,G#3,E4:4- | C#3,B3,E4:4- | D3,A3,F#4:4 | D3,C#4,E4:4 | E3,A3,D4:4 | E3,G#3,D4:3 r:1", v=66, roll=.03, metric=False)
for i in range(2, 8): arp(gs, B + i, ("5...3...2...1...", "5...3...1...2...", "5...3.2...1.2...", "5...2.3...1...2.", "5.3.2.1...3.2.1.", "6.4.3.2.1.2.3.1.")[i - 2], 70 + i * 2)
bl(B + 4, "r-------------5-", 84); bl(B + 5, "r-------5---R---", 86); bl(B + 6, "r-------R---5---", 90); bl(B + 7, "r-----r-R--5-...", 94)
s.dr("chill", B + 4, K="x...............", H="....-.......-...", v=.9); s.dr("chill", B + 5, K="x.......-.......", H="..-...-...-...-.", v=.9); s.dr("chill", B + 6, K="x.......x.......", H="..x...x...x...x.", R="....x.......x...", v=.95); s.dr("pic", B + 7, K="o.......o.......", HC="x.x.x.x.x.......", S="....x.......x-oo", T1="..........x.....", v=.9)
sweep(B + 7, 1.8, 14, 2.1)
# ============ 2. 窓が開く ============
B = AT["窓"]
def hook(b, L, v=104, dbl=True):
    for i, t in enumerate(L):
        s.mel("lead", b + i, t, v=v, gate=.97)
        if dbl: s.mel("drop", b + i, t.replace("+", "").replace("!", ""), v=88, tr=12, metric=False)
def body(B, L, k=0, saw=True, fc=True, bass=True, ride=False, v=0):
    """全員の土台: はじける和音・ふくらむ和音・広い和音・フレットレスと低い音・ドラム"""
    for i in range(L):
        b = B + i; j = i + k; comp("pop", b, P1[j % 4], v=98 + v)
        if fc: comp("fc", b, ("O_______O__o____", "O___________O_o_", "O_______O__o____", "O_____o_O___o___")[j % 4], v=92 + v)
        if saw: comp("saw", b, "O_______________" if j % 2 else "O_______O_______", V=HI, v=88 + v)
        if bass: bl(b, BM[j % 4], 98 + v); sub(b, ("O_____..O_______", "O_O_....O__o____", "O_____..O_______", "O_..O_..O___o___")[j % 4], 102)
        boom(b, j); beatA(b, j, ride=ride, crash="C1" if i % 6 == 0 else "C2" if i % 6 == 3 else None)
hook(B, [H0, H1, H2, H3], 106); body(B, 4); fill(B + 3, "tom"); s.mel("choir", B, "F#3,C#4,A4:4~ | G#3,B3,E4:4~ | G#3,E4,B4:4~ | A3,E4,C#5:4~", v=84, metric=False)
for i in range(4): gs.pat(B + i, SHP[CH[B + i]], ("D...d.u.D...d.u.", "D...d.u...u.d.u.")[i % 2], 88, .95, .02)
sweep(B, .1, 16, 2.4, down=True, v=70)
# ============ 3. サビ1 ============
def replies(B, inst="glass", v=92, drop=True):
    """歌の句のあとの返事（フックのかけら）"""
    for i, t in ((2, "r:2 E5:.25 F#5:.25 E5:.5 A5:1+"), (5, "r:2 F#5:.25 G#5:.25 F#5:.5 B5:1+"), (8, "r:2 E5:.25 F#5:.25 E5:.5 C#6:1+"), (11, "r:2 E5:.5 A5:.5 C#6:1+")):
        s.mel(inst, B + i, t, v=v); drop and s.mel("drop", B + i, t.replace("+", ""), v=84, tr=12, metric=False)
B = AT["サビ1"]; body(B, 12); replies(B); fill(B + 5, "lin"); fill(B + 8, "snare", v=.9); fill(B + 11, "stop"); s.mel("choir", B, " | ".join(f"{PAD[c]}:4~" for c in CHS), v=76, metric=False)
for i in range(12): arp(gs, B + i, ("5.3.2.1.3.2.1.2.", "5.3.1.2.3.1.2.3.", "4.3.2.1.2.3.....", "5.4.3.2.1.2.3.2.")[i % 4] if i % 3 != 2 else "4.3.2...1.......", 82)
s.mel("dream", B, "A5:4 | G#5:4 | r:4 | E5:4 | F#5:4 | r:4 | A5:4 | G#5:4 | r:4 | F#5:4 | F5:4 | E5:4", v=58, metric=False, gate=.99)
sweep(B, .1, 12, 1.6, v=62)
# ============ 4. 数える ============
B = AT["数える"]
for i, o in enumerate(("6...4.3.2.......", "3.2...1.........", "4...3.2.1.......", "3.2...1.........", "5...3.2.1.......", "6...4.3.2...1...")): arp(gf, B + i, o, 74)
s.mel("air", B, "A4,E5:8~ A4,E5:8~ | A4,D5:4~ | A4,B4:4~".replace("8~ |", "8~"), v=66, metric=False)
for i, p in ((0, "r-------------5-"), (1, "R-------5-------"), (2, "r-------------3-"), (3, "5-------R---5-3-"), (4, "r-------5---R---"), (5, "r-------R-5-r---")): bl(B + i, p, 82)
s.mel("drop", B + 1, "r:2 A6:2", v=104, metric=False); s.mel("drop", B + 3, "r:2 A6:.75 C#7:1.25", v=104, metric=False); s.mel("drop", B + 5, "r:1 A6:.75 C#7:.75 E7:1.5", v=106, metric=False)      # 1つ・2つ・3つ
s.dr("chill", B + 4, K="x.......-.......", H="..-...-...-...-.", v=.85); s.dr("pic", B + 5, K="x...............", S="........-.-.x-xo", T1="............x...", v=.85)
# ============ 5. 走る ============
B = AT["走る"]; ST = ("D..u..D.u.uD..d.", "D..u..D.u..u.dud", "D..u..D.u.uD..d.", "D..u..D.D.u.D...")
for i in range(16):
    b = B + i; bl(b, BQ[i % 4] if i < 14 else ("r-r-r-r-R-R-9-R-" if i == 14 else "r-..............")[:16], 94 + (i >= 8) * 4)
    if i < 15: ga.pat(b, SHP[CH[b]], ST[i % 4] if i < 14 else "D.u.D.u.DuDuDuDu", 92 + (i >= 8) * 4, .97, .018)
    if i < 4: s.dr("pic", b, K="o..x..o...x..x..", S="........x.......", HC="x.-.x.-.x.-.x.-.", v=.92)
    elif i < 14: s.dr("pic", b, K=("o..x..o...x..x..", "o..x..o.....x...")[i % 2], S=("....o..-....o..-", "....o.-..-..o.-.")[i % 2], HC="x.-.x.x.x.-.x.-." if i % 2 else "x.-.x.x.x.-.x...", v=.98, **({"O": "..............x."} if i % 2 == 0 else {}), **({"C1": "o..............."} if i in (4, 8) else {}))
    if i >= 8 and i < 14: arp(gs, b, ("..1..2..3..1..2.", "..2..1..3..2..1.")[i % 2], 82)
for i, src in enumerate(((2, 6), (5, 2), (23, 6), (5, 23), (2, 6), (6, 5))): s.s1("pianet", B + 4 + i * 2 - (0 if i < 5 else 0), src, [CH[B + 4 + i * 2 + k].replace("E/G#", "E").replace("A/C#", "A").replace("add9", "").replace("E9", "E7") for k in (0, 1)] if B + 4 + i * 2 + 1 < AT["凧"] else ["Bm7", "B7"], KEY_A, "R", .82, 4, 57, 78)
s.ev["pianet"] = [e for e in s.ev["pianet"] if e[0] < (B + 14) * 4]
s.mel("rhodes", B + 8, " | ".join(f"{PAD[CH[B + i]]}:4~" for i in range(8, 15)), v=70, metric=False); s.dr("pic", B + 14, K="o...o...o...o...", S="x.-.x.-.x.-.xoxo", T4="..x...x...x.....", C2="o...............", v=1.0); s.dr("pic", B + 15, K="O...............", C1="O...............", S="O...............", v=1.0)
comp("pop", B + 14, "O__o__O_o_o_O_O_", v=92); comp("pop", B + 15, "O...............", v=108); s.mel("grain", B + 12, "A4,D5:4~ | A4,D#5:4~ | A4,D5:4~ | G#4,D5:3.8~ r:.2", v=70, metric=False)
line(gk, B + 15, "r:2.5 E5/7:1.5~", 92)                                                             # 見上げた先に、風が1すじ
# ============ 6. 凧（スライドギター） ============
B = AT["凧"]; body(B, 12, k=2, v=-2); fill(B + 5, "lin"); fill(B + 11, "tom")
KITE = ["r:.5 F#5/2:.5 A5/3:1.5+ G#5:.5 E5:1", "F#5/2:.5 G#5:1.5 B5/4:2+~", "G#5/2:1.5 E5:.5 C#5:1.5 r:.5", "r:.5 E5/2:.5 A5/3:1 C#6/4:1.5+ B5:.5", "A5/2:.5 B5:1 D#6/4:1.5+ C#6:.5 B5:.5", "B5/2:2.5~ r:.5 A5:.5 B5:.5", "C#6/2:1.5+ A5:.5 F#5/2:1 A5:1", "B5/2:1.5 G#5:.5 E5:1 G#5/2:1", "G#5:.5 B5:.5 C#6/2:2 E6/3:1+", "D6/2:1.5+ C#6:.5 B5:1 A5/2:1", "A5:1 F5/3:1 D5:1 F5/2:1", "E5/3:3~ r:1"]
for i, t in enumerate(KITE): line(gk, B + i, t, 98)
for i in range(12): arp(gs, B + i, ("5.3.2.1.3.2.1.2.", "5.3.1.2.3.1.2.3.")[i % 2], 76)
for i, t in enumerate(("F#5:4", "E5:4", "E5:2 G#5:2", "C#5:4", "D#5:4", "D5:2 E5:2", "E5:4", "G#5:4", "B5:2 G#5:2", "F#5:4", "F5:4", "C#5:2 E5:2")): s.mel("lead2", B + i, t, v=70, metric=False, gate=1.0)
# ============ 7. 風を待つ ============
B = AT["風"]
for i in range(10):
    b = B + i; arp(gf, b, ("5...3.2.1...2.3.", "5.3...2.1.2...3.", "6...4.3.2...1.3.", "6.4...3.2.1...2.", "4...3.2.1...2.3.", "4.3...2.1.2...3.", "5...3.2.1.3.2...", "6...4.3.2.1.2.3.", "4.3.2.1.2.3.1.2.", "6.4.3.2.1.2.3.1.")[i], 82 + i); bl(b, (BS[0], BS[1], BS[2], BS[1], BS[0], BS[3], BQ[0], BQ[1], "r-r-r-r-r-r-R-R-", "r-r-r-r-R-R-9-R-")[i], 86 + i)
s.mel("air", B, "C#4,E4,B4:8~ C#4,E4,A4:8~ D4,F#4,A4:8~ | D4,F#4,B4:4~ | E4,G#4,B4:4~ | D4,F#4,A4:4~ | D4,A4,B4:4~".replace("8~ |", "8~"), v=72, metric=False); s.mel("grain", B + 4, "A4,E5:8~ F#4,D5:4~ | G#4,E5:4~".replace("8~ |", "8~"), v=70, metric=False)
for i in range(4): s.dr("chill", B + i, K="x.......-.x.....", H="-.x.-.x.-.x.-.x.", R="........x......." if i % 2 else "................", v=.85)
for i in range(4, 8): s.dr("chill", B + i, K="x..x..x...x.....", H="x.x.x.x.x.x.x.x.", R="....x.......x...", v=.92)
s.dr("pic", B + 8, K="o...o...o...o...", S="..-.-.-.x.-.x.-.", HC="x.x.x.x.x.x.x.x.", v=.92); s.dr("pic", B + 9, K="o...o...o.o.o.o.", S="x.-.x.x.xxoxoooo", T4="..x...x.........", v=1.0)
sweep(B + 5, 2.0, 13, 1.7, v=80); comp("pop", B + 8, "o_o_o_o_O_o_O_o_", v=86); comp("pop", B + 9, "O_o_O_o_O_O_O_O_", v=96)
s.mel("glass", B + 6, "r:3 D5:.5 F#5:.5 | B5:1 r:2 E5:.5 G#5:.5 | A5:.5. E5:.5. A5:.5. B5:.5. C#6:.5. B5:.5. A5:.5. E5:.5. | B5:.5. A5:.5. B5:.5. D6:.5. E6:.5. D6:.5. B5:.5. r:.5", v=84)
# ============ 8. 上がる ============
B = AT["上がる"]
for i, t in enumerate(("E5:.25 F#5:.25 E5/2:.5 A5/3:1+ B5:1 C#6/2:1", "E5:.25 G#5:.25 E5/2:.5 B5/3:1+ C#6:1 B5/2:1", "F5:.25 A5:.25 F5/2:.5 C6/3:1+ D6:1 C6/2:1", "G5:.25 B5:.25 G5/2:.5 B5/3:1+ D6:1 B5/2:1", "B5/2:1 C#6/2:1 D6/3:2+", "C#6/4:3!~ r:1")): line(gk, B + i, t, 102 + i * 2)
for i in range(6):
    b = B + i; comp("pop", b, ("O___O___O___O___", "O___O___O__o_O__", "O_o_O_o_O_o_O_o_", "O_o_O_o_O_O_O_O_", "O_O_O_O_O_O_O_O_", "O___________....")[i], v=88 + i * 3); comp("fc", b, "O_______________"[:12] + ("____" if i < 5 else "...."), v=88 + i * 3); bl(b, ("r-------r-5-R---", "r-------r---5-R-", "r---r---r---R---", "r---r---r-5-R-R-", "r-r-r-r-r-r-r-r-", "r-----------....")[i], 96 + i * 2)
    s.dr("fut", b, K=("o.......o.......", "o.......o...o...", "o...o...o...o...", "o...o...o...o...", "o.o.o.o.o.o.o.o.", "O...............")[i], S=("................", "............x...", "....x.......x...", "....x.......x.x.", "x.x.x.x.x.x.x.x.", "O...............")[i])
    if i < 5: s.dr("pic", b, HC="x.x.x.x.x.x.x.x." if i < 3 else "................", RD="................" if i < 3 else "x.x.x.x.x.x.x.x.", S=("....-..-....-...", "....x..-....x..-", "....o..-....o..-", "..-.o.-...-.o.xx", "x.xxx.xxo.ooO.OO")[i], T4=("................", "................", "..x...x...x...x.", "..x...x...x..xx.", "................")[i], v=.92 + i * .03)
sub(B + 2, "O___O___O___O___"); sub(B + 3, "O___O___O___O___"); sub(B + 4, "O_O_O_O_O_O_O_O_"); sub(B + 5, "O___________...."); s.dr("pic", B + 5, C1="O...............", C2="o...............")
s.mel("choir", B, " | ".join(f"{PAD[CH[B + i]]}:4~" for i in range(5)) + " | A3,E4,C#5:3~ r:1", v=84, dyn=(0, 14), metric=False); sweep(B + 5, 1.6, 15, 2.2)
# ============ 9. サビ2 ============
B = AT["サビ2"]; body(B, 12, k=1, v=2); replies(B, "lead", 88); fill(B + 5, "tom"); fill(B + 2, "snare", v=.85); fill(B + 11, "run")
OJ = {"Dadd9": ". A4 A5+ . E4 E5 . D5 . F#4 F#5+ . A4 . E5 .", "Dmaj9": ". A4 A5+ . E4 E5 . C#5 . F#4 F#5+ . A4 . E5 .", "E/D": ". G#4 G#5+ . B4 B5 . E5 . B4 B5+ . G#4 . E5 .", "C#m7": ". G#4 G#5+ . E4 E5 . B4 . . . . . . . .", "F#m7": ". A4 A5+ . C#5 C#6 . E5 . A4 A5+ . E4 . C#5 .", "B9": ". F#4 F#5+ . A4 A5 . D#5 . F#4 F#5+ . C#5 . D#5 .", "E7sus4": ". A4 A5+ . B4 B5 . E5 . . . . . . . .", "Bm7": ". F#4 F#5+ . D5 D6 . A4 . F#4 F#5+ . A4 . D5 .", "Dm6": ". F4 F5+ . A4 A5 . D5 . F4 F5+ . B4 . D5 .", "Aadd9": ". E4 E5+ . B4 B5 . C#5 . . . . . . . .",
      "E/G#": ". B4 B5+ . E5 E6 . G#4 . B4 B5+ . E4 . G#5 .", "Eadd9": ". G#4 G#5+ . B4 B5 . F#5 . E4 E5+ . B4 . G#5 .", "Fadd9": ". A4 A5+ . C5 C6 . G5 . A4 A5+ . G4 . C5 .", "Gadd9": ". B4 B5+ . D5 D6 . G5 . . . . . . . ."}
for i in range(12): s.six("oct", B + i, OJ[CH[B + i]], v=86); gs.pat(B + i, SHP[CH[B + i]], ("D...d.u.D...d.u.", "D...d.u...u.d.u.")[i % 2] if i % 3 != 2 else "D.......d.......", 88, .95, .02)
s.mel("choir", B, " | ".join(f"{PAD[c]}:4~" for c in CHS), v=84, metric=False); s.mel("lead2", B + 6, "E5:4 | E5:4 | E5:2 G#5:2 | D5:4 | D5:4 | C#5:2 E5:2", v=66, metric=False, gate=1.0); sweep(B, .1, 14, 1.8, v=70)
# ============ 10. もっと上へ ============
B = AT["もっと上"]; body(B, 8, k=0, ride=True, v=4); fill(B + 3, "lin"); s.dr("pic", B + 7, S="........o.oxoooo", T1="..........o.....", T4="............o.o.", v=1.05)
for i in range(8): s.six("oct", B + i, OJ[CH[B + i]], v=90, tr=0); gs.pat(B + i, SHP[CH[B + i]], ("D...d.u.D.u.d.u.", "D...d.u...u.d.u.")[i % 2], 92, .95, .02)
s.mel("choir", B, " | ".join(f"{PAD[CH[B + i]]}:4~" for i in range(7)) + " | B3,D4,G4:3~ r:1", v=94, dyn=(0, 10), metric=False); s.mel("glass", B, "r:2 C#6:.5 E6:.5 r:1 | r:2 B5:.5 E6:.5 r:1 | r:2 C#6:.5 E6:.5 r:1 | r:2 D#6:.5 F#6:.5 r:1 | r:2 A5:.5 F#6:.5 r:1 | r:2 B5:.5 E6:.5 r:1 | r:2 C6:.5 E6:.5 r:1 | r:4", v=84)
# ============ 11. 手紙 ============
B = AT["手紙"]
for i in range(16):
    b = B + i; arp(gf, b, ("5...3.2.1.......", "5.3...2.1.2.....", "6...4.3.2.......", "6.4...3.2.1.....", "4...3.2.1.......", "4.3...2.1.2.....", "6...4.3.2.......", "6.4.3.2.1.2.....")[i] if i < 8 else ("5.3.2.1.3.2.1.2.", "5.3.1.2.3.1.2.3.")[i % 2], 78 + (i >= 8) * 4)
    if i < 8: bl(b, BS[(i + 2) % 4], 82)
    elif i < 15: bl(b, BQ[i % 4], 90)
    else: bl(b, "r-r-r-r-R-R-....", 96)
for i, t in enumerate(("A2 E3 C#4 B4", "A2 E3 A3 C#4", "F#2 C#3 A3 E4", "F#2 C#3 A3 C#4", "D2 A2 F#3 E4", "D2 A2 F#3 A3 D4", "E2 B2 G#3 F#4", "E2 B2 G#3 B3 E4")): s.roll("dream", B + i, t, 60, step=.5)
s.mel("rhodes", B + 8, " | ".join(f"{PAD[CH[B + i]]}:4~" for i in range(8, 16)), v=68, metric=False); s.mel("air", B + 8, " | ".join(f"{PAD[CH[B + i]]}:4~" for i in range(8, 15)) + " | G#3,D4,B4:3~ r:1", v=74, dyn=(-6, 12), metric=False)
for i in range(4, 8): s.dr("chill", B + i, K="x.........-.....", H="..-...-...-...-.", v=.85)
for i in range(8, 14): s.dr("chill", B + i, K="x..x..x...x.....", H="x.x.x.x.x.x.x.x.", R="....x.......x..." if i % 2 else "....x..-....x...", v=.92); (i >= 12) and s.dr("pic", B + i, HC="..x...x...x...x.", S="....x.......x..-", v=.8)
s.dr("pic", B + 14, K="o...o...o...o...", S="....o..-..-.o.-.", HC="x.x.x.x.x.x.x.x.", v=.95); s.dr("pic", B + 15, K="o...o...o.......", S="x.x.x.x.xxoooo..", T4="..x...x.........", v=1.0)
CLIMB = ("A3:2 B3:2", "C#4:2 r:2", "D4:2 E4:2", "F#4:2 A4:2", "B4:1 C#5:1 D5:1 E5:1", "F#5:1 G#5:1 A5:1 B5:1", "C#6:1 D6:1 E6:1 F#6:1", "G#6:1 A6:1 B6:1 C#7:.5 D7:.5")      # 手紙が糸をのぼる: 低いラから1段ずつ。とちゅうで1回、糸にひっかかって待つ。はじめは2拍に1段 → 1拍に1段 → 半拍。つぎの1段（ミ）で、フックが始まる
for i, t_ in enumerate(CLIMB): s.mel("glass", B + 8 + i, t_, v=80 + i * 4, metric=False, gate=.98)
s.add("glass", (B + 16) * 4, 1.4, n2m("E7"), 112)
comp("pop", B + 14, "o_o_o_o_O_o_O_o_", v=80); comp("pop", B + 15, "O_o_O_o_O_O_....", v=92); sweep(B + 15, 1.9, 15, 1.9)
# ============ 12. 届く ============
B = AT["届く"]; hook(B, HOOK, 106); body(B, 12, k=0, v=4); fill(B + 5, "tom"); fill(B + 8, "lin"); fill(B + 2, "snare", v=.85)
KT = ["r:1 C#5/2:1.5+ E5:.5 C#5:1", "r:1 E5/2:1.5+ G#5:.5 E5:1", "E5/2:1 G#5:1 E5/2:2~", "r:1 C#5/2:1.5+ E5:.5 C#5:1", "r:1 D#5/2:1.5+ F#5:.5 A5/2:1", "A5/3:2+ F#5:1 E5:1", "r:1 F#5/2:1.5+ E5:.5 C#5:1", "r:1 G#5/3:1.5+ E5:.5 B5/3:1", "E5:.5 G#5/2:.5 B5:1 E6/5:2+~", "r:1 D5/2:1.5+ F#5:.5 D5:1", "r:1 F5/3:1.5+ D5:.5 B4:1", "E5/3:1 C#5:1 E5/2:2~"]
for i, t in enumerate(KT): line(gk, B + i, t, 94)
for i in range(12): s.six("oct", B + i, OJ[CH[B + i]], v=84); gs.pat(B + i, SHP[CH[B + i]], ("D...d.u.D.u.d.u.", "D...d.u...u.d.u.")[i % 2], 90, .95, .02)
s.mel("choir", B, " | ".join(f"{PAD[c]}:4~" for c in CHS), v=92, metric=False); s.dr("pic", B + 11, S="....o...O.......", K="o.......O.......", C2="........O......."); sweep(B, .1, 16, 2.0, v=74); sweep(B + 11, 2.0, 16, 2.6, down=True, v=70)
# ============ 13. 夕方 ============
B = AT["夕方"]
for i, o in enumerate(("5...3...2.1.....", "4.3...2...1.....", "5...3...2.1.....", "4.3...2...1.....", "5...4.3...1.....", "4.3...1...3.....", "4...3...2.1.....", "4.3...2...1.....")): arp(gf, B + i, o, 76 - i)      # 夕方: 指で弾くギターだけで、糸を巻く
s.roll("gsoft", B + 8, "A2 E3 C#4 B4 E5 A5", 60, step=.5, L=8.0); s.mel("gsoft", B + 10, "A2,E3,C#4,B4,E5:7.4 r:.6", v=58, roll=.09, gate=1.0, metric=False)
for i in range(8): bl(B + i, (BS[0], BS[1], BS[2], BS[1], BS[0], BS[3], BS[1], "r-------5-------")[i], 80 - i)
bl(B + 8, "r-----5-R-------", 78); s.add("fl", (B + 9) * 4, 2.6, 45, 70); s.add("fl", (B + 10) * 4, 6.0, 33, 74)
s.mel("air", B, "F#3,C#4,A4:8~ G#3,E4,B4:8~ A3,D4,F#4:8~ A3,D4,F4:8~ A3,C#4,E4:14~ r:2", v=70, metric=False, dyn=(0, -8))
for i, c in ((0, "Dmaj9"), (2, "C#m7"), (4, "Bm7"), (6, "Dm6")): gm.strum((B + i) * 4, 7.8, SHP[c], "D", 80, .05)
gm.strum((B + 8) * 4, 14, SHP["Aadd9"], "D", 78, .06); s.mel("lead", B + 8, "r:1 E5:.5- F#5:.5- E5:1- A5:1- | r:4", v=66, metric=False)
s.add("drop", (B + 9) * 4 + 2, .3, n2m("E6"), 92); s.add("drop", (B + 10) * 4 + 2, .3, n2m("A6"), 100)                    # てのひらに残った、最後のしずく
# ============ 歌（もとの曲の旋律と歌詞。助詞の は・へ は「わ・え」と歌う） ============
SING = {
    "サビ1": "r0.5 E4ほ0.5 A4ら1 G#4み0.5 E4て1.5 | r0.5 E4ま0.5 B4ど1 G#4の0.5 G#4む1.5 | G#4こ1.5 E4う0.5 C#4に2 | r0.5 F#4あ0.5 A4め1 G#4た0.5 F#4ち1.5 | r0.5 F#4み0.5 B4が1 D#5い0.5 B4た1.5 | B4あ1.5 A4お0.5 B4が2 | r0.5 E4ど0.5 A4こ1 G#4ま0.5 E4で1.5 | r0.5 E4つ0.5 B4づ1 G#4い0.5 G#4て1.5 | G#4い1.5 A4る0.5 C#5の2 | r0.5 D4きょ0.5 F#4う1 B4な0.5 A4ら1.5 | r0.5 D4と0.5 F4ど1 A4く0.5 F4き1.5 | C#4が1 E4す1 A4る2",
    "数える": "r2 A3あ1 C#4め1 | E4の3 | r2 D4お1 F#4と1 | F#4を3 | r2 B3か1 D4ぞ1 | E4え3.5",
    "走る": "A4み0.5 G#4ず0.5 F#4た0.5 E4ま0.5 F#4り0.5 E4と0.5 C#4び1 | E4こ0.5 C#4え0.5 B3な0.5 A3が0.5 B3ら1.5 | F#4か0.5 E4か0.5 D4え0.5 C#4た0.5 D4た0.5 C#4こ0.5 A3ゆ1 | C#4れ1 A3る2 | B4あ0.5 A4め0.5 G#4あ0.5 F#4が0.5 G#4り0.5 F#4の0.5 D4み1 | E4ち0.5 D4の0.5 C#4に0.5 B3お0.5 B3い1.5 | A4く0.5 G#4つ0.5 F#4し0.5 E4た0.5 F#4ま0.5 E4で0.5 C#4し1 | B3み1 E4る2 | C#5ど0.5 B4て0.5 A4わ0.5 G#4か0.5 A4ぜ0.5 G#4の0.5 F#4と1 | G#4お0.5 F#4り0.5 E4み0.5 C#4ち0.5 E4だ1.5 | A4だ0.5 G#4れ0.5 F#4も0.5 D4い0.5 F#4な0.5 D4い0.5 B3あ1 | C#4さ1 E4だ2 | B4い0.5 A4き0.5 G#4を0.5 F#4き0.5 D4ら1 F#4し1 | D#4み1 F#4あ1 B4げ2 | B4た1.5 A4さ0.5 B4き2 | -",
    "風": "r1 C#4か0.5 C#4ぜ0.5 C#4を0.5 C#4ま0.5 F#4つ1 | E4ゆ1.5 C#4び2 | r1 A3い0.5 A3と0.5 A3ま0.5 A3き0.5 E4に1 | C#4ぎ1.5 A3る2 | r1 D4く0.5 D4さ0.5 D4が0.5 D4ゆ0.5 A4れ1 | F#4た1.5 D4ら2 | r1 B3そ0.5 B3れ0.5 B3が0.5 B3あ0.5 F#4い1 | E4ず1.5 G#4だ2 | r1 D4か0.5 D4け0.5 F#4だ0.5 F#4し0.5 A4た1 | B4ら3",
    "サビ2": "r0.5 E4い0.5 A4と1 G#4が0.5 E4ね1.5 | r0.5 E4ぴ0.5 B4ん1 G#4と0.5 G#4は1.5 | G#4る1.5 E4た0.5 C#4び2 | r0.5 F#4む0.5 A4ね1 G#4ま0.5 F#4で1.5 | r0.5 F#4ひ0.5 B4か1 D#5れ0.5 B4る1.5 | B4み1.5 A4た0.5 B4い2 | r0.5 E4ち0.5 A4い1 G#4さ0.5 E4な1.5 | r0.5 E4わ0.5 B4た1 G#4し0.5 G#4の1.5 | G#4か1.5 A4け0.5 C#5ら2 | r0.5 D4あ0.5 F#4お1 B4さ0.5 A4に1.5 | r0.5 D4と0.5 F4け1 A4て0.5 F4い1.5 | C#4く1 E4ん1 A4だ2",
    "もっと上": "F#4う0.5 F#4え0.5 F#4え0.5 F#4う0.5 A4え1 C#5え1 | B4と2 | E4か0.5 E4ぜ0.5 E4が0.5 E4よ0.5 A4ん1 C#5で1 | D#5る2 | F#4ゆ0.5 F#4び0.5 F#4さ0.5 F#4き0.5 B4か1 D5ら1 | C#5ひ1 B4と1 G#4つ2 | F4つ0.5 F4な0.5 F4が0.5 F4る0.5 A4い1 C5と1 | B4だ3",
    "手紙": "A3ち0.5 A3い0.5 F#4さ1.5 E4く0.5 C#4な1 | E4る2 | A3あ0.5 A3の0.5 F#4ひ1.5 E4し0.5 F#4が1 | A4た2 | B3あ0.5 B3め0.5 A4の1.5 F#4ひ0.5 D4の1 | F#4じ2 | B3お0.5 B3り0.5 G#4た1.5 E4た0.5 G#4ん1 | B4で2 | A3い0.5 A3と0.5 F#4に1.5 E4と0.5 C#4お1 | E4せ1.5 C#4ば2 | B3か0.5 B3ぜ0.5 A4が1.5 F#4は0.5 D4こ1 | D#4ぶ2 F#4よ1.5 | B3す0.5 B3る0.5 B4り1.5 A4の0.5 F#4ぼ1 | D4る1 F#4て1 B4が2 | B4み3 | -",
    "夕方": "r2 F#4ゆ1 E4う1 | C#4や1.5 D4け0.5 E4に2 | r1 E4い1 C#4と1 B3ま1 | C#4く3 | r1 B3て1 D4の1 F#4ひ1 | F#4ら1.5 E4に0.5 D4わ2 | r1 D4あ1 F4お1 A4が1 | A4の1 F4こ1 D4る2.5"}
def sung(t, b0):
    o = []
    for i, bar in enumerate(t.split("|")):
        q = 0.0
        for k in bar.split():
            if k == "-": continue
            if k[0] == "r": q += float(k[1:]); continue
            m = re.match(r"([A-G]#?\d)([ぁ-ゖー]+)([\d.]+)$", k); o.append(((b0 + i) * 4 + q, float(m[3]), n2m(m[1]), m[2])); q += float(m[3])
        assert q <= 5, (b0 + i, bar)
    return o
NOTES = [e for n, t in SING.items() for e in sung(t, AT[n])]
def tune(x):
    """1音ずつの歌い方: 句の頭は強く・4度より大きく跳び上がる音はすくう・短い裏の音は軽く・のばす音は、後ろだけゆれる"""
    mk = ""; k, sc, L, up = x["kind"], x["scene"], x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if sc in ("数える", "夕方"): mk = "?" if not x["head"] or L < 1 else ""; return mk + ("~" if L >= 1.5 else "")
    if k == "chorus":
        if x["head"] and sc != "もっと上": mk += "!" if L >= .5 else ""
        if up and x["midi"] >= x["prev"] + 5 and L >= .9: mk += "/"
        if sc == "もっと上" and L >= .9: mk += "!"
        if x["tail"] and L >= 1.5: mk += "~"
        elif L >= 1.4: mk += "~"
        return mk
    if x["pos"] % 1 and L <= .5: mk += "?"
    elif x["head"]: mk += "!" if sc != "手紙" or x["bar"] - AT[sc] >= 8 else ""
    if up and x["midi"] >= x["prev"] + 7: mk += "/"
    if x["tail"] and L >= 1: mk += "~"
    return mk
def dynamics():
    base = {"サビ1": (.08, .14), "数える": (-.24, -.16), "走る": (-.08, .10), "風": (-.14, .10), "サビ2": (.12, .18), "もっと上": (.18, .26), "手紙": (-.16, .06), "夕方": (-.14, -.24)}; o = []
    for n, (a, z) in base.items():
        l = dict(SC)[n]
        for q in range(0, l, 2): st = (AT[n] + q) * 4; c = a + (z - a) * q / max(1, l - 2); o += [[st, c - .05], [st + 3, c + .05], [st + 7.5, c]]
    return o
VIB = {"verse": 9, "chorus": 20, "bridge": 10, "outro": 13, "もっと上": 24}
VX = songvoc.Vox(s, SC, AT, KIND); VX.N["voc"] = sorted(NOTES)
UNDER = sorted(VX.under(NOTES, PCS, (AT["サビ1"] + 9) * 4, (AT["サビ1"] + 12) * 4) + VX.under(NOTES, PCS, (AT["サビ2"] + 3) * 4, (AT["サビ2"] + 12) * 4) + VX.under(NOTES, PCS, AT["もっと上"] * 4, (AT["もっと上"] + 8) * 4, lo=57) + VX.under(NOTES, PCS, (AT["手紙"] + 12) * 4, (AT["手紙"] + 16) * 4)); VX.N["voc2"] = UNDER
def sing():
    VX.sing("voc", NOTES, "cute", tune, VIB, dynamics()); VX.sing("voc2", UNDER, "cute", lambda x: "", {"chorus": 10, "verse": 6}, [], human=.3, more=dict(blend={"voice": "teto-soft", "amount": .45}, consonant=1.15, formant=1.10))
for n in ("サビ1", "数える", "走る", "風", "サビ2", "もっと上", "手紙", "夕方"):                    # 歌なしの版だけ: 歌のかわりに、声のリードが歌う
    for b, d, p, k in NOTES:
        if AT[n] * 4 <= b < (AT[n] + dict(SC)[n]) * 4: s.add("mel", b, d * .97, p + 12, 92 + (6 if b % 1 == 0 else 0))
# ============ 混ぜる ============
def fx():
    """場面のかわり目: 逆回しのシンバル（次の頭へ）・インパクト・サブドロップ・風。上がっていく音は使わない"""
    import sfx; o = np.zeros((int(s.dur * SR), 2), np.float32)
    def put(x, beat, lv, at=0.0):
        i = int((s.sec(beat) - at) * SR); j = max(0, -i); i = max(0, i); m = min(len(x) - j, len(o) - i); o[i:i + m] += x[j:j + m] * 10 ** (lv / 20)
    im = sfx.make("impact", 6.5, BPM); sd = sfx.make("subdrop", 3.4, BPM); rv = sfx.make("revcym", 2.0, BPM); ar = sfx.make("air", 6 * 4 * s.b, BPM)
    for n, a, c in (("窓", -8, -10), ("サビ2", -11, -11), ("もっと上", -14, -13), ("届く", -8, -9), ("凧", -13, -12)): put(im, AT[n] * 4, a); put(sd, AT[n] * 4, c)
    for n in ("窓", "サビ2", "届く"): put(rv, AT[n] * 4, -10, 2.0)
    put(ar, (AT["風"] + 2) * 4, -24); put(ar, (AT["夕方"]) * 4, -28); return o
LOUD = {"雨": -18.2, "窓": -13, "サビ1": -12.6, "数える": -17.2, "走る": -14.6, "凧": -12.9, "風": -16, "上がる": -13.2, "サビ2": -12, "もっと上": -11.6, "手紙": -15.6, "届く": -11.7, "夕方": -17.4}; SHAPE = [(0, 6), (8, 4), (16, 0)]
KTGT = [-4, 0, -3.5, -6.5, -7, -9, -10.5, -14.5, -19.5]; KICKS = ("fut", "pic", "chill"); BASSES = ("fl", "sub"); LEADS = {"*": ["lead"], "雨": ["drop"], "凧": ["slide"], "上がる": ["slide"]}; FADE = 3.0; DESC = "仮（KFB04 透過率100% の最新版。歌と旋律は同じ、音はプロ音源、編曲は新しい）"
def cfg(vocal=True):
    d = lambda **k: k; H = lambda f: ("hpf", f); vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {
        "fut": d(lv=-15, eq=[("hs", 8500, -3.5)], rm=-24, pl=-28), "pic": d(lv=-15.5, eq=[H(35), ("hs", 9000, -1.5)], rm=-18, pl=-24, au={"雨": -3, "数える": -4, "走る": .5, "手紙": -3}), "chill": d(lv=-19.5, rm=-16, pl=-20),
        "sub": d(lv=-22.5, eq=[H(26), ("lpf", 1500)], duck=6), "fl": d(lv=-18.5, eq=[H(34), ("pk", 230, -1.5, 1), ("pk", 850, 2, .8)], comp=(3, 2.4, 18, 150), duck=2.5, rm=-26, au={"数える": -2, "雨": -1, "夕方": -1}),
        "pop": d(lv=-19, eq=[H(150)], w=1.1, lo=220, duck=4, pl=-24, hl=-28, au={"走る": -3, "風": -4, "手紙": -4, "上がる": -1}, **vk(1900, 3)), "fc": d(lv=-29.5, eq=[H(140), ("pk", 350, -2, .8), ("hs", 4500, -2.5)], w=1.15, lo=220, duck=6.5, pl=-22, hl=-26, **vk(1700, 3)), "saw": d(lv=-24, eq=[H(170), ("hs", 6000, -2)], w=1.2, lo=240, duck=5, pl=-23, hl=-27, **vk(2100, 3)),
        "lead": d(lv=-17, eq=[H(190), ("pk", 2800, -1, 1), ("hs", 8000, .5)], comp=(4, 2.2, 12, 140), duck=1, pl=-19, hl=-24, au={"サビ2": -5, "夕方": -4}), "lead2": d(lv=-27, eq=[H(200)], duck=2, pl=-20, hl=-22), "drop": d(lv=-21, peak=14, eq=[H(500)], w=1.1, pl=-24, hl=-19, au={"雨": 1.5, "窓": -5, "サビ1": -4, "サビ2": -4, "届く": -5, "数える": 1, "夕方": 1}),
        "glass": d(lv=-23, eq=[H(120), ("pk", 3800, -1.5, 1)], pan=.22, pl=-20, hl=-22, au={"もっと上": -3, "手紙": 1, "届く": 2}), "oct": d(lv=-26, eq=[H(200), ("pk", 3500, -1.5, 1)], w=1.15, pan=-.12, duck=1.5, pl=-23, **vk(2600, 2)), "wch": d(lv=-31, eq=[H(1200), ("hs", 9000, -2)], w=1.2, hl=-18),
        "choir": d(lv=-27, eq=[H(220), ("pk", 2500, -2, .8)], w=1.25, duck=4, hl=-20, **vk(1500, 2)), "air": d(lv=-28, eq=[H(240)], w=1.1, hl=-18, duck=1, au={"数える": -8, "夕方": -8}), "deep": d(lv=-25, eq=[H(80)], w=.8, hl=-17, open=[(0, 30)]), "grain": d(lv=-27, eq=[H(400)], w=1.25, duck=2, hl=-16, open=[(0, 30)]),
        "dream": d(lv=-23, eq=[H(130), ("pk", 300, -2, 1)], w=.9, hl=-18, au={"サビ1": -4}), "upr": d(lv=-19, eq=[H(60), ("pk", 260, -2, 1)], w=.7, rm=-20, hl=-18, **vk(1600, 1.5)), "gsoft": d(lv=-19, eq=[H(60), ("pk", 280, -2, 1), ("pk", 2600, 1.2, .9)], w=.75, rm=-20, hl=-15, **vk(1600, 1.5)), "pianet": d(lv=-22, eq=[H(170), ("pk", 1400, 1.5, 1)], comp=(4, 2, 12, 120), pan=.3, rm=-18, pl=-22, duck=1), "rhodes": d(lv=-25, eq=[H(130), ("pk", 300, -2, 1)], pan=-.2, duck=1.5, rm=-20, pl=-24),
        "ac": d(lv=-19, eq=[H(130), ("pk", 230, -3, 1), ("hs", 6500, .5)], w=1.15, duck=1, rm=-22, pl=-28, **vk(2600, 2)), "spark": d(lv=-22.5, eq=[H(170), ("pk", 2500, 1, 1)], w=1.2, rm=-20, pl=-21, duck=1, au={"雨": 1}, **vk(2600, 2)), "finger": d(lv=-19.5, eq=[H(90), ("pk", 240, -2.5, 1)], w=1.0, rm=-19, hl=-20, au={"数える": 2, "夕方": 1.5}, **vk(2400, 1.5)), "slide": d(lv=-17, eq=[H(170), ("pk", 420, -1.5, 1), ("pk", 2300, 1.5, .9)], comp=(4, 2.4, 12, 160), pan=-.1, duck=.8, pl=-18, hl=-20, au={"届く": -4.5, "走る": -3}), "amb": d(lv=-30, eq=[H(140)], w=1.2, hl=-16),
        "fx": d(lv=-22, rm=-30), "_verbduck": dict(pl=3, hl=3, rm=1)}
    if not vocal: C["mel"] = d(lv=-17.5, eq=[H(180), ("pk", 2600, 1, 1)], comp=(4, 2.2, 12, 140), duck=1, pl=-18, hl=-23, au={"数える": -2, "夕方": -2, "手紙": -1.5})
    return C
VOX = dict(vx=VX, main="voc", back=[("voc2", 7.5, .75)], target={"*": -3.0, "サビ1": -3.2, "サビ2": -3.4, "もっと上": -3.4, "数える": -.5, "走る": -2.6, "風": -1.8, "手紙": -1.8, "夕方": -.8}, plate={"*": -16.5, "走る": -19}, hall={"*": -23, "数える": -17, "手紙": -20, "夕方": -16.5, "もっと上": -21})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(); sys.exit()
songrun.main(globals())
