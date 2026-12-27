#!/usr/bin/env python3
# U17-56「愛してるゲーム（最新版）」（仮）— 重音テト（キュート）の、電子とロックをまぜた曲。4分の4・150・変イ長調。178小節・約4分45秒。
# 2026-12-27 人間「透過率100%と愛してるゲームの最新版、眠れない辞書のポップロック版も作りましょう」
#   もとの曲は UG10（ug_10_game.py）と、ロックを混ぜた版 UG10K（ug_10k_mix.py。人間「ギター39だけにしよう」＝澄んだギターだけ）。歌詞・歌の旋律・和音の並び・場面の順は同じ。音はプロ音源だけで、編曲と歌は新しく作り直した。
# 物語: 夜の電話で「愛してる」を言い合って、照れたほうが負け。わたしは、ずっと前から本気。わざと負けたふりをしている。
# この版だけのもの（＝ぜんぶ、この物語からしか出てこない音）:
#   ① 「きみ」は、しゃべるシンセ（120番）。電話ごしの、こもった音で「もしもし」「うん」「きこえる」と返事をする
#   ② きみは「あ・い・し・て・る」の、最後の「る」がどうしても言えない。前奏では「あいして」で止まり、照れて心臓の音だけになる。サビでは2文字・3文字・4文字とふえていく
#      言えなかった「る」（ラ♭）は、前奏では全員が代わりに鳴らす。曲のいちばん最後、電話が切れたあと、すぐとなりの声（こもっていない音）で、きみが5文字ぜんぶを言う
#   ③ 呼び出し音「プルルル」の高さは、本物とほとんど同じ約400Hz＝この曲の主音のラ♭。はじめの呼び出しは「あ・い・し・て・る」のリズムで鳴る
#   ④ 心臓の音: 左がわたし・右がきみ。ずっとばらばらに打っていて、最後だけ、まん中でいっしょに打つ
#   ⑤ 言い合い（ドロップ）: テトの「あいしてる」のかけらと、電話の声が、1小節ずつ → 2拍ずつ → 1文字ずつ言い合う。和音も、シンセとギターが1拍ずつ交互（もとのロック版から）
#   ⑥ 交互の刻み（もとの曲の注文）: 左ギター → 鍵盤 → 右ギター → プラックの順。サビでは、左右のギターが8分で交互にかき鳴らす
# 使わないもの: クラップ・上がっていく効果音・歪みギター・歌をなぞるリード・16分のかけ上がり・ゲームの音
# 使い方: python3 u17_56_aishiteru.py sing | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *; import songrun, songvoc; from song1_expr import chord as pc_chord
TITLE = "愛してるゲーム（最新版）（仮）"; BPM = 150; WORK = os.environ.get("WORK", "/tmp/song56")
SC = [("呼び出し", 8), ("通話", 8), ("はじめ", 4), ("決まり", 16), ("きみも", 4), ("サビ1", 8), ("本音", 8), ("サビ2", 8), ("サビ3", 8), ("言い合い1", 8), ("回す", 4), ("語り", 16), ("ソロ", 8), ("言い合い2", 12), ("声", 8), ("こんどは", 8), ("ためす", 4), ("かぞえる", 12), ("サビ半", 16), ("最後", 5), ("となり", 5)]
KIND = {"呼び出し": "intro", "はじめ": "pre", "きみも": "bridge", "サビ1": "chorus", "本音": "bridge", "サビ2": "chorus", "サビ3": "chorus", "言い合い1": "drop", "回す": "break", "ソロ": "solo", "言い合い2": "drop", "ためす": "break", "かぞえる": "bridge", "サビ半": "chorus", "最後": "outro", "となり": "outro"}
AT = {}; _b = 0
for _n, _l in SC: AT[_n] = _b; _b += _l
BARS = _b
s = Song(BPM, BARS, WORK, swing=.008, pre=1, tail=5.0, seed=56)
for n, p in dict(kimi=120, kimi2=120, ring=122, hl=121, hr=121, hc=121, gl=42, gr=42, dk=93, pk=82, stab=115, sup=79, fc=80, gate=92, choir=86, air=84, amb=53, fin=56, felt=67, pno=65, pia=73, oct=91, wch=118,
                 bs=26, fk=24, soft=22, sub=36, ana=40, hyb=20, brk=15, chill=21, trap=18, mel=88).items(): s.use(n, p)
s.O["ring"]["fo"] = dict(rate=1 / (s.b / 8)); s.O["gate"]["grid"] = s.t0
KEY_A = [8, 10, 0, 1, 3, 5, 7]
CHO = "Fm7 Dbadd9 Ab/C Eb7sus4 Fm7 Dbadd9 Gbadd9 Eb".split(); QT = "Dbadd9 Cm7 Bbm7 Eb7sus4 Dbadd9 Cm7 Bbm7 Eb7sus4".split(); RU = "Abadd9 Eb/G Fm7 Dbadd9 Bbm7 Cm7 Dbadd9 Eb7sus4".split(); DR = "Fm7 Dbmaj7 Ab/C Eb7sus4".split()
for n, c in {"呼び出し": "Abadd9 Abadd9 Fm7 Eb/G Abadd9 Dbmaj7 Dbm6 Fm7", "通話": QT, "はじめ": "Gbadd9 Fm7 Dbm6 Eb", "決まり": RU * 2, "きみも": "Dbadd9 Dbm6 Abadd9 Eb", "サビ1": CHO, "本音": QT, "サビ2": CHO, "サビ3": CHO, "言い合い1": DR * 2, "回す": "Dbmaj7 Eb Fm7 Fm7", "語り": "Fm7 Fm7 Dbadd9 Eb".split() * 4,
             "ソロ": "Dbmaj7 Eb Cm7 Fm7 Bbm7 Cm7 Dbadd9 Eb7sus4", "言い合い2": DR * 3, "声": "Dbadd9 Eb Fm7 Fm7 Dbadd9 Eb Gbadd9 Gbadd9", "こんどは": "Abadd9 Eb/G Fm7 Dbadd9 Bbm7 Cm7 Dbm6 Eb", "ためす": "Dbmaj7 Eb Fm7 Fm7", "かぞえる": "Dbadd9 Ebsus4 Cm7 Db/F Bbm7 Gbadd9 Fm7 Dbm6 Ebsus4 Eb Fm7 Eb", "サビ半": CHO * 2, "最後": "Dbadd9 Eb Fm7 Dbm6 Abadd9", "となり": "Abadd9 Abadd9 Abadd9 Abadd9 Abadd9"}.items(): s.chords(AT[n], c)
CH = s.CH; PCS = lambda b, d=0: pc_chord(CH[min(BARS - 1, int((b + min(d, 1) * .5) // 4))])[1]
MID = {"Dbmaj7": "F3,Ab3,C4,F4", "Dbadd9": "F3,Ab3,Eb4,Ab4", "Cm7": "G3,C4,Eb4,Bb4", "Bbm7": "F3,Ab3,Db4,F4", "Eb7sus4": "Ab3,Db4,Eb4,Bb4", "Gbadd9": "Gb3,Bb3,Db4,Ab4", "Fm7": "Ab3,C4,Eb4,Ab4", "Dbm6": "Ab3,Db4,E4,Bb4", "Eb": "G3,Bb3,Eb4,G4", "Abadd9": "Ab3,C4,Eb4,Bb4", "Eb/G": "G3,Bb3,Eb4,Bb4", "Ab/C": "Ab3,Eb4,Ab4", "Ebsus4": "Ab3,Bb3,Eb4,Ab4", "Db/F": "F3,Ab3,Db4,Ab4"}
HI = {"Dbmaj7": "C4,F4,Ab4,C5", "Dbadd9": "Db4,F4,Ab4,Eb5", "Cm7": "Eb4,G4,Bb4,Eb5", "Bbm7": "Db4,F4,Bb4,F5", "Eb7sus4": "Db4,Ab4,Bb4,Eb5", "Gbadd9": "Db4,Gb4,Ab4,Db5", "Fm7": "C4,Eb4,Ab4,Eb5", "Dbm6": "Db4,E4,Ab4,Bb4", "Eb": "Eb4,G4,Bb4,Eb5", "Abadd9": "C4,Eb4,Bb4,Eb5", "Eb/G": "Eb4,G4,Bb4,Eb5", "Ab/C": "Eb4,Ab4,Eb5", "Ebsus4": "Eb4,Ab4,Bb4,Eb5", "Db/F": "Db4,F4,Ab4,F5"}
PAD = {"Dbmaj7": "F3,Ab3,C4", "Dbadd9": "F3,Ab3,Eb4", "Cm7": "G3,Eb4,Bb4", "Bbm7": "F3,Db4,Ab4", "Eb7sus4": "Ab3,Db4,Bb4", "Gbadd9": "Gb3,Db4,Ab4", "Fm7": "Ab3,C4,Eb4", "Dbm6": "Ab3,E4,Bb4", "Eb": "G3,Bb3,Eb4", "Abadd9": "Ab3,Eb4,Bb4", "Eb/G": "G3,Bb3,Eb4", "Ab/C": "Ab3,Eb4,Ab4", "Ebsus4": "Ab3,Bb3,Eb4", "Db/F": "F3,Db4,Ab4"}
# ギターは、1フレットにカポをつけて、ト長調の開いた形で弾く（1＝開いた弦）
SHP = {"Dbmaj7": "x-4-3-1-1-1", "Dbadd9": "x-4-3-1-4-4", "Cm7": "x-3-1-3-1-3", "Bbm7": "x-1-3-1-2-1", "Eb7sus4": "x-x-1-3-2-4", "Gbadd9": "x-x-4-3-2-4", "Fm7": "1-3-3-1-4-4", "Dbm6": "x-4-2-3-2-4", "Eb": "x-x-1-3-4-3", "Abadd9": "4-x-1-3-1-4", "Eb/G": "3-x-1-3-4-3", "Ab/C": "x-3-1-1-4-4", "Ebsus4": "x-x-1-3-4-4", "Db/F": "1-4-3-1-2-1"}
RT = {"Db": 37, "C": 36, "Bb": 34, "Eb": 39, "Gb": 30, "F": 29, "Ab": 32, "Eb/G": 31, "Ab/C": 36, "Db/F": 29}
root = lambda c: RT.get(c) or RT[re.match(r"[A-G][#b]?", c)[0]]
def comp(st, b, pat, V=MID, v=92, **k): s.comp(st, b, V[CH[b]], pat, v=v, **k)
def bl(b, pat, v=96, st="bs", up=0, gate=.985):
    """ベース。r 根音・3・5・7・R 1オクターブ上・9・- のばす・. 休む。i,j＝次の根音へ近づく音"""
    c = CH[b]; r = root(c); q = {x % 12 for x in pc_chord(c)[1]}; bs = r % 12; ok = lambda i: (bs + i) % 12 in q; t3 = next((i for i in (4, 3, 5, 2) if ok(i)), 7); f5 = next((i for i in (7, 8, 9, 5, 6) if ok(i)), 7); s7 = next((i for i in (10, 11, 9) if ok(i)), 12); off = {"r": 0, "3": t3, "5": f5, "7": s7, "R": 12, "9": 14 if ok(14) else 12}; i = 0; R = s.R(st, b, pat); nr = root(CH.get(b + 1, c))
    while i < len(pat):
        L = 1
        while i + L < len(pat) and pat[i + L] == "-": L += 1
        if pat[i] != ".":
            p = r + off[pat[i]] if pat[i] in off else nr + (-1 if pat[i] == "i" else 2 if (nr + 2) % 12 in KEY_A else 1); s.add(st, b * 4 + i / 4 + R.normal(0, .003), L / 4 * gate, p + up, v + (8 if i == 0 else 5 if i in (6, 12) else -4) + (4 if pat[i] in "R9" else 0) + R.normal(0, 2))
        i += L
def sub(b, pat, v=100): s.comp("sub", b, [root(CH[b])], pat, v=v, gate=.97)
gl = s.gtr("gl", 21); gr = s.gtr("gr", 22); gm = s.gtr("amb", 23); gf = s.gtr("fin", 24)
def arp(g, b, order, v=84, shp=None):
    """分散和音: 数字＝弦（1 いちばん細い 〜 6）。同じ弦を次に弾くまで、のびる"""
    F = g.fr(shp or SHP[CH[b]]); n = len(order); st_ = 4 / n; I = [(i, int(c)) for i, c in enumerate(order) if c != "." and int(c) in F]
    for k, (i, c) in enumerate(I): nx = next((j for j, d in I[k + 1:] if d == c), n); g.note(b * 4 + i * st_, max(.2, (nx - i) * st_ * .98), c, F[c], v + (6 if i in (0, 6, 12) else 0) + (4 if c == 1 else 0))
def line(g, b, txt, v=96, tr=0, oc=False, beat=0.0):
    """1音ずつのギター。音/何半音下からすべる:長さ。oc＝1オクターブ下も重ねる（オクターブ奏法）"""
    t = beat
    for k in txt.replace("|", " ").split():
        n, L = k.rsplit(":", 1); mk = "".join(c for c in L if c in "+-!~"); L = float(L.rstrip("+-!~")); q = n.split("/"); sl = float(q[1]) if len(q) > 1 else 0
        if n != "r":
            p = n2m(q[0]) + tr; st_ = 1 if p >= 70 else 2 if p >= 65 else 3 if p >= 60 else 4; vv = float(np.clip(v + (10 if "+" in mk else -10 if "-" in mk else 0) + g.R.normal(0, 2), 30, 124)); g.S[st_].append([b * 4 + t + g.R.normal(0, .005), L * (1.0 if "~" in mk else .97), p, vv, sl, min(L * .6, .10 + .035 * sl), False])
            if oc: g.S[min(6, st_ + 2)].append([b * 4 + t + .006, L * .97, p - 12, vv - 8, sl, min(L * .6, .10 + .035 * sl), False])
        t += L
    assert beat or abs(t / 4 - round(t / 4)) < 1e-6, (b, t, txt)
def one(who, beat, d, p, v):
    """だれか1人が、1音だけ（交互の刻み用）"""
    if who in ("gl", "gr"): g = gl if who == "gl" else gr; g.S[1 if p >= 70 else 2 if p >= 65 else 3 if p >= 60 else 4].append([beat + g.R.normal(0, .004), d, p, float(v), 0, 0.0, False])
    else: s.add(who, beat + s.R(who, beat).normal(0, .003), d, p, v)
RING = ("gl", "dk", "gr", "pk")
def hocket(b, order=(0, 2, 1, 3, 1, 2, 0, 3), v=84, who=RING, step=.5, ring=1.6, V=HI, only=None):
    """交互の刻み: 4人が順番に、1音ずつ"""
    T = [n2m(q) for q in V[CH[b]].split(",")]
    for i in range(int(4 / step)):
        if only is None or i in only: one(who[i % len(who)], b * 4 + i * step, step * ring, T[order[i % len(order)] % len(T)], v + (7 if i * step in (0, 1.5, 3) else 0))
def sweep(b, beat, n=13, dur=1.6, down=False, v=74):
    P = [p for p in range(90, 121) if p % 12 in (8, 10, 0, 3, 5)][:n]; P = P[::-1] if down else P
    for i, p in enumerate(P): s.add("wch", b * 4 + beat + dur * (i / n) ** .85, .3, p, v - 14 * abs(i / n - .4))
KM = {"kimi": [], "kimi2": []}
def kimi(b, txt, v=100, st="kimi", beat=0.0):
    """きみの声: かな:高さ:拍"""
    t = beat
    for k in txt.replace("|", " ").split():
        q = k.split(":")
        if q[0] == "r": t += float(q[1]); continue
        d = float(q[2].rstrip("+-")); KM[st].append((b * 4 + t, d, n2m(q[1]), v + (8 if "+" in q[2] else -10 if "-" in q[2] else 0), q[0])); t += d
CHOP = []
def chop(b, txt, beat=0.0):
    """テトの「あいしてる」のかけら（言い合い）"""
    t = beat
    for k in txt.replace("|", " ").split():
        q = k.split(":")
        if q[0] == "r": t += float(q[1]); continue
        CHOP.append((b * 4 + t, float(q[2]), n2m(q[1]), q[0])); t += float(q[2])
beatv = lambda st, b, beats, v=100: [s.add(st, b * 4 + q, .9, 60, v - (0 if i % 2 == 0 else 6)) for i, q in enumerate(beats)]
M5 = "F5:.75+ D#5:.75 C#5:.5 C5:1 G#4:1+"
def beatC(b, i, v=1.0, ride=False, crash=None, kit="hyb"):
    K = ("o.....o...o.....", "o..x..o.....x.x.", "o.....o...o..x..", "o..x..o...x.x...")[i % 4]; S = ("....o.......o...", "....o..-....o..-", "....o.......o.-.", "....o..-.-..o...")[i % 4]; H = ("x.x.x.x.x.x.x.x.", "x.x-x.x.x.x.x.x.", "x.x.x.x.x.x-x.x.", "x.x.x.x.x.x.x...")[i % 4]
    d = dict(K=K, S=S); d.update(dict(RD="x.x.x.x.x.x.x.x.", RB="x.....x.....x...") if ride else dict(HC=H)); (i % 4 == 3 and not ride) and d.update(O="..............x."); crash and d.update({crash: "o..............."}); s.dr(kit, b, v=v, **d)
def fill(b, kind, kit="hyb", v=1.0):
    F = {"tom": dict(S="........o..o....", T1="..........x..o..", T2="............o...", T4="..............oo"), "flam": dict(S="..............-O"), "sn": dict(S="........x.xxooOO"), "lin": dict(K="..........x..x..", S="........o..o..o.", T4="...............o"), "tres": dict(S="......o.....o.oo", T4="...o.....o......"), "down": dict(T1="........oo......", T2="..........oo....", T4="............oooo")}[kind]; s.dr(kit, b, v=v, **F)
# ============ 1. 呼び出し ============
B = AT["呼び出し"]
s.mel("ring", B, "G#4:.72 r:.03 G#4:.72 r:.03 G#4:.47 r:.03 G#4:.96 r:.04 G#4:.96 r:.04 | G#4:.96 r:3.04", v=104, gate=1.0, metric=False, hum=0); s.add("ring", (B + 1) * 4 + 1.25, .1, 36, 118); kimi(B + 1, "r:2 も:G#3:.5 し:C4:.5 も:G#3:.5 し:C4:.5")
line(gl, B + 2, M5, 104, oc=True); s.mel("dk", B + 3, "D#5,D#4:.75+ C#5,C#4:.75 C5,C4:.5 A#4,A#3:1 G4,G3:1+", v=104, metric=False); line(gr, B + 4, "G#5:.75+ F5:.75 D#5:.5 C5:1 G#4:1+", 104, oc=True); kimi(B + 5, "あ:F4:.75+ い:D#4:.75 し:C#4:.5 て:C4:.9", 108)
for i in range(4):
    b = B + 2 + i; e = i == 3; bl(b, "r-----r-----R-5-" if not e else "r-----r-----....", 98); s.dr("hyb", b, K="o.....o.....o..." if not e else "o.....o.........", SS="....x.......x..." if not e else "....x...........", HC=("................", "..x...x...x...x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.....")[i], S=("................", "................", "..........-...-.", "................")[i]); (i >= 1) and hocket(b, v=78, who=("pk",), only=(1, 2, 4, 5, 7) if i < 3 else (1, 2, 4)); comp("stab", b, "O_____o_____o___" if not e else "O_____o_____....", v=78 + i * 5)
s.dr("hyb", B + 2, C1="o..............."); beatv("hr", B + 6, (0, 1.5), 116); s.mel("air", B + 6, "G#3,E4,A#4:3.6 r:.4", v=70); s.dr("hyb", B + 6, S="..............oO", T4="............o...")
for t, d, c, r_ in ((0, .7, "Ab3,C4,Eb4,F5", 29), (.75, .7, "G3,Bb3,Eb4,Eb5", 39), (1.5, .45, "F3,Ab3,Db4,Db5", 37), (2, .95, "Ab3,C4,Eb4,C5", 36), (3, .95, "Ab3,C4,Eb4,Ab4", 32)):      # 全員で「あ・い・し・て・る」
    for st, v, tr in (("stab", 108, 0), ("sup", 100, 0), ("pno", 106, 0)):
        for q in c.split(","): s.add(st, (B + 7) * 4 + t, d, n2m(q) + tr, v)
    s.add("bs", (B + 7) * 4 + t, d, r_, 110); s.add("sub", (B + 7) * 4 + t, d, r_, 104); s.hit("hyb", (B + 7) * 4 + t, "K", 116); s.hit("hyb", (B + 7) * 4 + t, "S" if t in (.75, 2) else "C1" if t in (0, 3) else "HH", 108)
line(gl, B + 7, M5, 108, oc=True); line(gr, B + 7, M5, 104, oc=True); s.mel("dk", B + 7, "F6:.75+ D#6:.75 C#6:.5 C6:1 G#5:1+", v=92, metric=False)
# ============ 2. 通話 ============
B = AT["通話"]
for i in range(8):
    b = B + i; hocket(b, (1, 2, 3, 2, 1, 0, 3, 2) if i == 6 else ((0, 2, 1, 3, 1, 2, 0, 3), (0, 1, 2, 3, 2, 1, 3, 2))[i % 2], v=82 + (i >= 4) * 3); bl(b, ("r-----------5---", "r-------5-------", "r---------3-5---", "r-------R-------")[i % 4] if i < 4 else ("r-----r-----5---", "r-----5-----R---", "r-----r-----3---", "r-----R-----5---")[i % 4], 88, "soft")
    s.dr("chill", b, K="o.......o......." if i < 4 else "o.....o...o.....", HC="..x...x...x...x." if i < 4 else "x.x-x.x.x.x-x.x.", R="....x.......x...", v=.95)
s.mel("air", B, " | ".join(f"{PAD[c]}:4~" for c in QT), v=64, metric=False)
kimi(B + 2, "r:.5 う:D#4:.5 ん:A#3:1"); kimi(B + 4, "r:.5 き:C4:.5 こ:D#4:.5 え:F4:.5 る:D#4:.75"); kimi(B + 6, "r:.5 い:F4:.5 る:G#4:.5 よ:F4:1")
# ============ 3. はじめ ============
B = AT["はじめ"]
for i in range(2): b = B + i; comp("stab", b, "O_____O_____O___", v=84 + i * 6); hocket(b, v=86); bl(b, "r-----r-----r-5-", 94, "soft"); s.dr("chill", b, K="o.....o.....o...", HC="x.x.x.x.x.x.x.x.", S="....x.......x...", v=1.0)
beatv("hl", B + 2, (0, 2), 112); beatv("hl", B + 3, (0,), 112); s.mel("air", B + 2, "G#3,E4,A#4:4~ | G3,D#4,A#4:3~ r:1", v=72, metric=False); kimi(B + 3, "r:1.5 え:D#4:.5 え:A#4:.9+", 104); s.dr("hyb", B + 3, S="............x.xo", T4="..............o.", K="............o...")
# ============ 4. 決まり ============
B = AT["決まり"]; BK = ("r-----r-----R-5-", "r-----R---5-R-i-", "r-----r-----5-R-", "r-r---5---R-5-i-"); STL = ("D.d.d.D.d.d.D.d.", "D.d.d.D.d.d.D.du", "D.d.d.D.d.d.D.d.", "D.d.d.D.d.D.....")
for i in range(16):
    b = B + i; h = i >= 8; bl(b, BK[i % 4], 98 + h * 3); gl.pat(b, SHP[CH[b]], STL[i % 4], 88 + h * 4, .96, .018); arp(gr, b, ("5.3.2.4.3.2.4.1.", "6.4.3.5.2.3.4.2.", "5.3.2.4.3.2.3.1.", "4.3.2.4.3.2.1.2.")[i % 4], 80 + h * 4)
    s.dr("hyb", b, K=("o.....o.....o...", "o.....o...o.....", "o..x..o.....o...", "o.....o.....o.x.")[i % 4], S=("....o.......o...", "....o..-....o...", "....o.......o..-", "....o..-..-.o...")[i % 4], v=.92 + h * .05, **({"HC": "x.x.x.x.x.x.x.x."} if not h else {"RD": "x...x...x...x...", "HC": "..x...x...x...x."}), **({"C1": "o..............."} if i in (0, 8) else {}))
    if h: comp("stab", b, ("O_____o_____o___", "O_____o___o_____")[i % 2], v=80); sub(b, "O_____O_____O___", 92)
    (not h and i % 2 == 0) and hocket(b, v=76, who=("dk", "pk"), only=(1, 2, 4, 5, 7))
for i, src in enumerate(((2, 6), (5, 2), (23, 6), (2, 5))): s.s1("pno", B + 8 + i * 2, src, [CH[B + 8 + i * 2 + k].replace("Eb/G", "Eb").replace("add9", "") for k in (0, 1)], KEY_A, "R", .84, 4, 56, 79)
line(gr, B + 1, "r:2 D#5/2:.5 C5:.5 A#4:1", 96); s.mel("dk", B + 3, "r:2 F5:.25 D#5:.25 C5:.5 G#4:1", v=96); line(gr, B + 5, "r:2 D#5/2:.5 G5:.5 F5:.5 D#5:.5", 96); s.mel("dk", B + 7, "r:2 C5:.25 C#5:.25 D#5:.5 A#4:1", v=96); kimi(B + 9, "r:2 へ:A#3:.5 え:D#4:1.25"); beatv("hl", B + 11, (2, 3), 116); kimi(B + 13, "r:2 う:G4:.5 そ:D#4:1.25"); fill(B + 7, "lin", v=.95); fill(B + 11, "flam"); fill(B + 15, "tres")
# ============ 5. きみも ============
B = AT["きみも"]
s.mel("choir", B, "F3,G#3,D#4:4~ | G#3,C#4,E4:1.9~ G#3,C#4:2~ r:.1 | G#3,C4,D#4:4~ | G3,A#3,D#4:3~ r:1", v=84, metric=False); s.mel("felt", B, "C#3,G#3,F4:4 | C#3,G#3,E4:2 r:2 | G#2,D#3,C4:4 | D#3,A#3,G4:3 r:1", v=80, roll=.03, metric=False)
for i, p in enumerate(("r---------------", "r---------------", "r-------R-------", "r-----r-........")): bl(B + i, p, 90, "soft")
beatv("hl", B, (0,), 100); beatv("hr", B + 1, (2,), 104); beatv("hr", B + 2, (0, 2), 110); gm.strum((B + 0) * 4, 1.9, SHP["Dbadd9"], "D", 78, .05); gm.strum((B + 2) * 4, 1.9, SHP["Abadd9"], "D", 78, .05); s.dr("hyb", B + 3, S="........o..o..oO", T1=".........x......", T2="..........x.....", T4="............x...", K="..............o.")
# ============ サビの土台 ============
PL = ("D...d...D...d...", "D...d...D...d...", "D...d...D...d...", "D...d...D.d.D..."); PR = ("..D...d...D...d.", "..D...d...D...d.", "..D...d...D...du", "..D...d.....D...")      # 交互にかき鳴らす: 左 → 右 → 左 → 右
P1 = ("O_____O___O_O___", "O_____O___o___o_", "O_____O___O_O___", "O_____O_O_______"); BC = ("r-r-r-R-r-r-5-r-", "r-r-r-R-r-5-R-i-", "r-r-r-R-r-r-R-5-", "r-r-r-R-5-r-R-i-")
def body(B, L, k=0, v=0, ride=False, alt=True, fc=True, bass=True, drums=True):
    for i in range(L):
        b = B + i; j = i + k; comp("stab", b, P1[j % 4], v=98 + v); comp("sup", b, "O_______________" if j % 2 == 0 else "O_________O_____", V=HI, v=88 + v)
        if fc: comp("fc", b, ("O_____O_____O___", "O_____O___O_____")[j % 2], v=90 + v)
        if alt: gl.pat(b, SHP[CH[b]], PL[j % 4], 94 + v, .96, .016); gr.pat(b, SHP[CH[b]], PR[j % 4], 92 + v, .96, .016)
        if bass: bl(b, BC[j % 4], 100 + v); sub(b, ("O_____O_____O___", "O_____O___O_____")[j % 2], 102)
        if drums: beatC(b, j, ride=ride, crash="C1" if i == 0 else "C2" if i == 4 else None)
# ============ 6. サビ1 ============
B = AT["サビ1"]; body(B, 8); kimi(B + 3, "r:2 あ:F4:.5 い:D#4:.9", 100); kimi(B + 7, "r:2 あ:F4:.5 い:D#4:.5 し:C#4:.75", 100); fill(B + 3, "flam"); s.dr("hyb", B + 7, S="..........o...o.", T4="............o..."); sweep(B, .1, 13, 1.7, v=62)
# ============ 7. 本音（電話には聞こえない、ひとりごと） ============
B = AT["本音"]
for i, t in enumerate(("C#3 G#3 F4 G#4 D#5", "C3 G3 D#4 A#4 D#5", "A#2 F3 C#4 G#4 C#5", "D#3 A#3 C#4 G#4", "C#3 G#3 F4 G#4 D#5", "C3 G3 D#4 A#4 D#5", "A#2 F3 C#4 F4 G#4", "D#3 A#3 C#4 G#4")): s.roll("felt", B + i, t, 74 + i, step=.5)
for i in range(8): beatv("hl", B + i, (0, 2) if i < 7 else (0,), 92 + i * 2); bl(B + i, ("r---------------", "r-----------5---", "r---------------", "r-------R-------")[i % 4], 78 + i, "soft")
[arp(gf, B + i, ("5...3...2...1...", "4...3...2...1...", "5...4...2...1...", "4...3...2.......")[i % 4], 78 + i) for i in range(8)]      # 電気を通さないギター ＝ 電話ごしではない、ほんとうの気持ち（本音・最後・となり）
for i in range(4, 7): s.dr("chill", B + i, HC="..x...x...x...x.", R="............x..." if i < 6 else "....x.......x...", v=.85)
s.mel("air", B + 4, "G#3,F4:4~ | G3,D#4:4~ | G#3,F4:4~ | G#3,C#4:2.4~ r:1.6", v=66, metric=False); s.dr("hyb", B + 7, S="............o.o.", K="..............o.")
# ============ 8. サビ2 ============
B = AT["サビ2"]; body(B, 8, k=1, v=3)
for i in range(8): comp("pno", B + i, ("O_____O___O_o_o_", "O___o_O_____O___")[i % 2], V=HI, v=94)
s.mel("choir", B, " | ".join(f"{PAD[c]}:4~" for c in CHO), v=80, metric=False); kimi(B + 3, "r:2 あ:F4:.5 い:D#4:.5 し:C#4:.75", 104); kimi(B + 7, "r:1.75 あ:F4:.5 い:D#4:.5 し:C#4:.4 て:C4:.7", 104); fill(B + 3, "tom", v=.9); s.dr("hyb", B + 7, S="........-.-.x-xo")
# ============ 9. サビ3 ============
B = AT["サビ3"]
for i in range(8):
    b = B + i
    if i < 4:      # 半分の速さで、大きくかき鳴らす
        gl.strum(b * 4, 2.9, SHP[CH[b]], "D", 104, .03); gr.strum(b * 4 + .02, 2.9, SHP[CH[b]], "D", 102, .036); gl.strum(b * 4 + 3, .95, SHP[CH[b]], "D", 88, .02); gr.strum(b * 4 + 3.5, .45, SHP[CH[b]], "U", 84, .02); bl(b, "r-----------5-R-" if i % 2 == 0 else "r-------R---5-i-", 104); sub(b, "O___________O___", 104); comp("sup", b, "O_______________", V=HI, v=94); comp("fc", b, "O_______O_______", v=96)
        s.dr("hyb", b, K=("o.........x.....", "o.....x...x..x..")[i % 2], S="........o.......", RD="x...x...x...x...", RB="..............x." if i % 2 else "................", v=1.02, **({"C1": "o..............."} if i % 2 == 0 else {}))
    else: body(b, 1, k=i, v=5, ride=True); comp("pno", b, "O___O___O___O_O_", V=HI, v=98)
s.mel("choir", B, " | ".join(f"{PAD[c]}:4~" for c in CHO), v=90, dyn=(-4, 8), metric=False)
for st in ("stab", "sup", "fc", "bs", "sub", "hyb", "pno"): s.ev[st] = [e for e in s.ev[st] if not (B + 7) * 4 + 2.9 <= e[0] < (B + 8) * 4 - .05]
s.dr("hyb", B + 7, S="............O...", K="............O...", T4="............O...")
# ============ 言い合いの土台 ============
def duel(B, L, k=0, v=0, four=True, gate=False):
    """和音: シンセが1拍 → ギターが1拍 → シンセ → ギター"""
    for i in range(L):
        b = B + i; j = i + k; comp("stab", b, ("O__O....O__O....", "O__O....O_O_....")[j % 2], v=108 + v); comp("sup", b, ("O__O....O__O....", "O__O....O_O_....")[j % 2], V=HI, v=100 + v)
        for g in (gl, gr): g.pat(b, SHP[CH[b]], ("....D..u....D..u", "....D..u....D.du")[j % 2], 106 + v, .9, .014)
        comp("ana", b, ("O__O..O...O.O_..", "O__O..O.O...O_O_")[j % 2], V={c: str(root(c)) for c in RT} | {c: "" for c in ()}, v=104) if False else [s.add("ana", b * 4 + q / 4, d / 4 * .95, root(CH[b]) + (12 if o else 0), 104 + (6 if q == 0 else 0)) for q, d, o in (((0, 3, 0), (3, 3, 0), (6, 2, 1), (10, 2, 0), (12, 3, 0)), ((0, 3, 0), (3, 3, 0), (6, 2, 1), (8, 3, 0), (12, 2, 1), (14, 2, 0)))[j % 2]]; sub(b, ("O__O__O___O_O___", "O__O__O_O___O_O_")[j % 2], 106)
        s.dr("hyb", b, K="o...o...o...o..." if four else ("o..x..o...o..x..", "o..x..o.o...x...")[j % 2], S=("....o.......o...", "....o..-....o.-.")[j % 2], O="..x...x...x...x.", HC=("x...x.x-x...x.x.", "x.-.x...x.-.x...")[j % 2], v=1.02, **({"C1": "o..............."} if i % 4 == 0 else {}))
        if gate: comp("gate", b, "O_______________", V=HI, v=96)
def hush(b, beat, sts=("stab", "sup", "ana", "sub", "hyb", "fc", "gate", "bs", "choir", "oct", "pno")):
    """ここから小節の終わりまで、だれも鳴らさない"""
    for st in sts: s.ev[st] = [((e[0], min(e[1], b * 4 + beat - e[0]), *e[2:]) if not isinstance(e[1], str) and e[0] < b * 4 + beat < e[0] + e[1] else e) for e in s.ev[st] if not b * 4 + beat - .03 <= e[0] < (b + 1) * 4 - .05]
    for g in (gl, gr):
        for q in g.S: g.S[q] = [[n[0], min(n[1], b * 4 + beat - n[0]), *n[2:]] if n[0] < b * 4 + beat < n[0] + n[1] else n for n in g.S[q] if not b * 4 + beat - .03 <= n[0] < (b + 1) * 4 - .05]
# ============ 10. 言い合い1 ============
B = AT["言い合い1"]; duel(B, 7)
chop(B, "あ:F5:.75 い:D#5:.75 し:C#5:.5 て:C5:1 る:G#4:.9"); kimi(B + 1, "あ:F4:.75+ い:D#4:.75 し:C#4:.5 て:C4:1.5+", 108); chop(B + 2, "あ:D#5:.5 い:D#5:.5 し:C5:.5 て:D#5:.5 る:G#5:1.75"); kimi(B + 3, "r:.5 あ:G#4:.75+ r:.25 い:F4:.9 r:.5 あ:D#4:.5", 108)
chop(B + 4, "あ:F5:.25 い:F5:.25 し:D#5:.5 て:C5:.5 る:G#4:.5"); kimi(B + 4, "r:2 あ:G#4:.5 い:F4:.5 し:D#4:.75", 108); chop(B + 5, "あ:F5:.25 い:F5:.25 し:D#5:.5 て:C5:.5 る:F5:.5"); kimi(B + 5, "r:2 あ:G#4:.5 い:F4:.5 し:D#4:.75", 108); chop(B + 6, "あ:D#5:.9 r:1.1 し:D#5:.9"); kimi(B + 6, "r:1 い:D#4:.9+ r:1.1 て:D#4:.9+", 110)
comp("stab", B + 7, "O_..............", v=114); comp("sup", B + 7, "O_..............", V=HI, v=104); s.dr("hyb", B + 7, K="O...............", S="O.............oO", C1="O..............."); sub(B + 7, "O_..............", 108); beatv("hl", B + 7, (1,), 118); beatv("hr", B + 7, (1.75,), 116)
OJ = {"Fm7": ". Ab4 Ab5+ . C5 C6 . Eb5 . Ab4 Ab5+ . Eb4 . C5 .", "Dbmaj7": ". F4 F5+ . Ab4 Ab5 . C5 . F4 F5+ . Ab4 . C5 .", "Ab/C": ". Eb4 Eb5+ . Ab4 Ab5 . C5 . Eb4 Eb5+ . C5 . Eb5 .", "Eb7sus4": ". Bb4 Bb5+ . Eb5 Eb6 . Ab4 . Bb4 Bb5+ . Db5 . Eb5 ."}
# ============ 11. 回す（5つの音を、4人で回す） ============
B = AT["回す"]; ORD = [77, 75, 73, 72, 68]
for i in range(4):
    b = B + i; st = .5 if i < 2 else .25; n = int(4 / st)
    for q in range(n): who = RING[(q + i) % 4]; p = ORD[(q + (8 if i == 1 else 0) + (12 if i == 3 else 0)) % 5] - (0 if i < 2 else 0); p = p if (p % 12) in pc_chord(CH[b])[1] or p % 12 in (3, 0) else p - 1 if (p - 1) % 12 in pc_chord(CH[b])[1] else p + 2; (i < 3 or q < 12) and one(who, b * 4 + q * st, st * 1.5, p, 92 + (8 if q % (3 if i < 2 else 6) == 0 else 0))
    bl(b, ("r-----r-----r---", "r-----r-----r---", "r-----r-----R---", "r-----r-....R-5-")[i], 96); s.dr("hyb", b, K="o.....o.....o..." if i < 3 else "o.....o.........", HC="x.x.x.x.x.x.x.x." if i < 2 else "x-x-x-x-x-x-x-x-" if i == 2 else "x-x-x-x-x-x-....", SS="....x.......x..." if i < 3 else "....x...........", v=.9)
s.dr("brk", B + 3, S="............x-xo", K="..............o.")
# ============ 12. 語り ============
B = AT["語り"]; BR = ("r..r--R.r..5--i.", "r..r--R.r-..7-5-", "r..r--R.r..5--R.", "r..r--5.R-..5-i-")
for i in range(16):
    b = B + i; q = i // 4
    if i < 14: bl(b, BR[i % 4], 100, "fk", gate=.93)
    if i < 12: s.dr("brk", b, K=("o..o..x...o..x..", "o..o..x...o.....", "o..o..x...o..x..", "o..x..x.o...x.x.")[i % 4], S=("....o..-.-..o..-", "....o..-....o.-.", "....o..-.-..o..-", "....o..-..-.o-..")[i % 4], HC="x.x.x.x-x.x.x.x." if i % 2 else "x.x.x-x.x.x.x-x.", v=.95, **({"O": "......x........."} if i % 4 == 1 else {}))
    elif i < 14: s.dr("brk", b, K="o.........o.....", S="........o.......", HC="x...x...x...x...", v=.95)
    if 4 <= i < 12: comp("pia", b, ("..o.....O.....o.", "..o.....O..o....")[i % 2], v=92, gate=.8)
    if 8 <= i < 12: gl.pat(b, SHP["Dbmaj7" if i == 10 else CH[b]], ("D.....D.....D...", "D.....D...d.D...")[i % 2], 90, .94, .018); hocket(b, v=80, who=("pk", "dk"), only=(1, 2, 4, 5, 7))
    if 12 <= i < 15: comp("air", b, "O_______________", V=PAD, v=70)
s.mel("dk", B + 3, "r:3.5 A#5:.25 C6:.25", v=88); s.mel("dk", B + 7, "r:3.5 A#5:.25 D#6:.25", v=88); kimi(B + 11, "r:3.45 え:A#4:.5+", 104); bl(B + 14, "r---------------", 92, "fk"); beatv("hl", B + 14, (0, 2), 112); beatv("hl", B + 15, (0, 1, 2), 118); s.dr("hyb", B + 15, S="..............oO", T4="............o...")
# ============ 13. ソロ（左右のギターの言い合い） ============
B = AT["ソロ"]
for i in range(8):
    b = B + i; bl(b, BC[i % 4], 100); sub(b, "O_____O_____O___", 98); comp("stab", b, P1[i % 4], v=84); beatC(b, i + 2, v=.97, crash="C1" if i in (0, 4) else None); comp("fc", b, "O_____O_____O___", v=84)
line(gl, B, "r:.5 F5:.5 G#5/2:1.5+ F5:.5 D#5:.5 C5:.5", 108); line(gr, B + 1, "r:.5 D#5:.5 G5/2:1.5+ F5:.5 D#5:.5 A#4:.5", 108); line(gl, B + 2, "C5:.5 D#5:.5 G5/2:1+ F5:.5 D#5:.5 C5:1~", 108); line(gr, B + 3, "C5:.5 D#5:.5 G#5/2:1+ G5:.5 F5:.5 D#5:1~", 108)
line(gl, B + 4, "F5/2:.5+ D#5:.5 C#5:1 r:2", 110); line(gr, B + 4, "r:2 F5:.5 G#5:.5 A#5/2:1+", 110); line(gl, B + 5, "G5/2:.5+ F5:.5 D#5:1 r:2", 110); line(gr, B + 5, "r:2 G5:.5 A#5:.5 C6/2:1+", 110)
line(gl, B + 6, "C6/2:1.5+ A#5:.5 G#5:1 F5:1", 112); line(gr, B + 6, "G#5/2:1.5+ F5:.5 F5:1 C#5:1", 108); line(gl, B + 7, "A#5/2:2+~ G#5:.5 F5:.5 D#5:.9 r:.1", 112); line(gr, B + 7, "D#5/2:2+~ C#5:.5 A#4:.5 A#4:.9 r:.1", 108)
for i in (0, 2): gr.strum((B + i) * 4, 3.8, SHP[CH[B + i]], "D", 78, .03)
for i in (1, 3): gl.strum((B + i) * 4, 3.8, SHP[CH[B + i]], "D", 78, .03)
fill(B + 3, "lin"); fill(B + 7, "down")
# ============ 14. 言い合い2 ============
B = AT["言い合い2"]; duel(B, 4, v=2, gate=True); duel(B + 4, 4, k=1, v=2, four=False); duel(B + 8, 4, v=4, gate=True)
kimi(B, "あ:F4:.75+ い:D#4:.75 し:C#4:.5 て:C4:1.75+", 110); chop(B + 1, "あ:F5:.75 い:D#5:.75 し:C#5:.5 て:C5:1 る:G#4:.9"); kimi(B + 2, "あ:D#4:.5 い:D#4:.5 し:C4:.5 て:D#4:2+", 110); chop(B + 3, "あ:D#5:.5 い:D#5:.5 し:C#5:.5 て:D#5:.5 る:G#5:1.75")
for i in range(3): chop(B + 4 + i, ("あ:C5:.25 い:C5:.25 し:D#5:.5 て:F5:.5 る:G#5:.45", "あ:C5:.25 い:C5:.25 し:F5:.5 て:F5:.5 る:C5:.45", "あ:D#5:.25 い:D#5:.25 し:G#5:.5 て:G#5:.5 る:D#5:.45")[i]); kimi(B + 4 + i, ("r:2 あ:G#4:.25 い:G#4:.25 し:F4:.5 て:D#4:.75", "r:2 あ:G#4:.25 い:G#4:.25 し:F4:.5 て:C4:.75", "r:2 あ:G#4:.25 い:G#4:.25 し:D#4:.5 て:C4:.75")[i], 110)
chop(B + 7, "あ:D#5:.45 r:.55 し:D#5:.45 r:.55 る:A#5:1.75"); kimi(B + 7, "r:.5 い:D#4:.45 r:.55 て:D#4:.45", 112)
for i in range(4): s.six("oct", B + 8 + i, OJ[CH[B + 8 + i]], v=88); comp("fc", B + 8 + i, "O_____O_____O___", v=94)
s.mel("choir", B + 8, " | ".join(f"{PAD[c]}:4~" for c in DR), v=90, metric=False); chop(B + 8, "あ:F5:.75 い:D#5:.75 し:C#5:.5 て:C5:1 る:G#4:.9"); kimi(B + 8, "あ:F4:.75+ い:D#4:.75 し:C#4:.5 て:C4:1.5+", 110); chop(B + 10, "あ:D#5:.75 い:D#5:.75 し:C5:.5 て:D#5:1 る:F5:.9"); kimi(B + 10, "あ:G#4:.75+ い:F4:.75 し:D#4:.5 て:D#4:1.5+", 110); kimi(B + 11, "r:.5 あ:F4:.5 い:D#4:.5 し:C#4:.4 て:C4:.7+", 112)      # さいごは、同時に言う。それでも「る」は、わたしだけ; fill(B + 3, "tom"); fill(B + 7, "sn"); hush(B + 11, 2.75); beatv("hr", B + 11, (3,), 116)
# ============ 15. 声（長い句。伴奏は、うかぶ） ============
B = AT["声"]
for i in range(8):
    b = B + i; arp(gl, b, ("5...3.2...1.3...", "4...3.2...1.2...", "6...4.3...2.1...", "5...4.3...2.1...", "5...3.2...1.3...", "4...3.2...1.2...", "4...3.2...1.2...", "4...3.2.1.2.3...")[i], 88); bl(b, ("r-----------5---", "r---------5-R---", "r-----------5---", "R-------5---r---")[i % 4], 92, "soft"); sub(b, "O_______________", 88)
    s.dr("chill", b, K="o.........o....." if i % 2 == 0 else "o.....x...o.....", S="........o.......", RD="x...x...x...x...", HC="..-...-...-...-.", v=.98)
s.mel("choir", B, " | ".join(f"{PAD[CH[B + i]]}:4~" for i in range(8)), v=84, metric=False); s.mel("air", B, " | ".join(f"{HI[CH[B + i]].split(',')[1]},{HI[CH[B + i]].split(',')[2]}:4~" for i in range(8)), v=68, metric=False)
for i, t in ((1, "r:1 D#5:.5 G5:.5 A#5:2"), (3, "r:3 C6:.5 A#5:.5"), (5, "r:1 G5:.5 A#5:.5 D#6:2")): s.mel("pk", B + i, t, v=88)
s.dr("chill", B, C1="x..............."); s.dr("hyb", B + 7, S="........x.x.x.xo", T4="..............o.", v=.92)
# ============ 16. こんどは（1つずつ、いなくなって待つ） ============
B = AT["こんどは"]
for i in range(8):
    b = B + i
    if i < 2: gl.pat(b, SHP[CH[b]], STL[i], 92, .96, .018); comp("stab", b, "O_____o_____o___", v=86); sub(b, "O_____O_____O___", 94)
    if i < 4: arp(gr, b, ("5.3.2.4.3.2.4.1.", "6.4.3.5.2.3.4.2.", "5.3.2.4.3.2.3.1.", "4.3.2.4.3.2.1.2.")[i], 86); s.dr("hyb", b, K=("o.....o.....o...", "o.....o...o.....")[i % 2], S="....o.......o...", HC="x.x.x.x.x.x.x.x.", v=.93)
    elif i < 6: s.dr("hyb", b, K="o.....o.....o...", SS="....x.......x...", HC="..x...x...x...x.", v=.88)
    if i < 6: bl(b, BK[i % 4], 98 if i < 4 else 90)
    if i >= 2: (i < 6) and hocket(b, v=80, who=("dk", "pk"), only=(1, 2, 4, 5, 7))
s.mel("air", B + 4, "F3,C#4,G#4:4~ | G3,D#4,A#4:4~ | G#3,E4,A#4:4~ | G3,D#4,A#4:3.6~ r:.4", v=70, metric=False); beatv("hl", B + 6, (0, 2), 104); beatv("hr", B + 6, (1.2, 3.2), 104); beatv("hl", B + 7, (0, 2), 110); beatv("hr", B + 7, (1.2, 3.1), 112); bl(B + 6, "r---------------", 84); s.dr("hyb", B, C1="o...............")
# ============ 17. ためす（きみが言おうとする。1小節ごとに、1文字ふえる） ============
B = AT["ためす"]
for i, t in enumerate(("r:1 あ:F4:1.5+", "r:1 あ:G4:.75 い:D#4:1.25+", "r:1 あ:F4:.75 い:D#4:.75 し:C4:1", "あ:F4:.75+ い:D#4:.75 し:C#4:.5 て:C4:.9+")): kimi(B + i, t, 104 + i * 2)
for i in range(4): b = B + i; gl.strum(b * 4, 3.0 if i < 3 else 2.8, SHP[CH[b]], "D", 86 + i * 3, .03); bl(b, ("r-----------....", "r-----r-----....", "r-----r-----....", "r-----r-----....")[i], 90 + i * 2); s.dr("hyb", b, K=("o...............", "o.....o.........", "o.....o.....o...", "o.....o.........")[i], SS=("................", "................", "....x...........", "....x...........")[i], HC=("................", "..x...x...x...x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.....")[i], v=.88)
beatv("hr", B + 3, (3, 3.5), 116)
# ============ 18. かぞえる ============
B = AT["かぞえる"]
for i, t in enumerate(("C#3 G#3 F4 G#4", "D#3 A#3 D#4 G#4", "C3 G3 D#4 A#4", "F3 C#4 F4 G#4", "A#2 F3 C#4 G#4 C#5 F5", "F#3 C#4 F#4 G#4", "F3 C4 D#4 G#4", "C#3 G#3 E4 A#4", "D#3 A#3 D#4 G#4", "D#3 A#3 D#4 G4 A#4 D#5", "F3 C4 D#4 G#4", "D#3 A#3 D#4 G4")): s.roll("felt", B + i, t, 76, step=.5, L=2.9 if i == 7 else 4.0)
for i in range(12): beatv("hl", B + i, (0,), 90 + (i >= 8) * 6); (i < 11) and beatv("hr", B + i, (2 + (i % 3) * .1,), 88 + (i >= 8) * 6)
s.mel("air", B + 4, "F3,C#4,G#4:4~ | F#3,C#4,G#4:4~ | G#3,C4,D#4:4~ | G#3,E4,A#4:2.9~ r:1.1 | G#3,A#3,D#4:4~ | G3,A#3,D#4:4~ | G#3,C4,D#4:4~ | G3,A#3,D#4:3~ r:1", v=70, metric=False); [bl(B + i, "r---------------" if i < 11 else "r-------....r-R-", 82 + (i >= 8) * 6, "soft") for i in range(4, 12)]
s.mel("wch", B + 4, "r:2 D#7:.5 F7:.5 G#7:1", v=70); s.mel("choir", B + 8, "G#3,A#3,D#4:4~ | G3,A#3,D#4:4~ | G#3,C4,D#4:4~ | G3,A#3,D#4:3~ r:1", v=76, dyn=(-4, 10), metric=False); s.dr("hyb", B + 10, HC="..-...x...x...x.", v=.85); s.dr("hyb", B + 11, S="........x.x.oooO", T4="............o.o.", K="o...............", v=.98)
# ============ 19. 半分の速さのサビ ============
B = AT["サビ半"]
for i in range(16):
    b = B + i; h = i >= 8; comp("sup", b, "O_______________", V=HI, v=100 + h * 3); comp("fc", b, ("O_____O_____O___", "O_______O___O___")[i % 2], v=96 + h * 3); comp("stab", b, ("O_____O_________", "O_______O___O_O_")[i % 2], v=94 + h * 4); bl(b, ("r-------r---5-R-", "r-----R-----5-i-", "r-------r-R-5---", "r-----r-R---5-i-")[i % 4], 104 + h * 2); sub(b, ("O_______O___O___", "O_____O_____O_O_")[i % 2], 108)
    for g, dl in ((gl, 0), (gr, .015)):
        if not h: g.strum(b * 4 + dl, 1.9, SHP[CH[b]], "D", 104, .03); g.strum(b * 4 + 2 + dl, 1.4, SHP[CH[b]], "D", 94, .024); g.strum(b * 4 + 3.5 + dl, .45, SHP[CH[b]], "U", 84, .018)
    if h: gl.pat(b, SHP[CH[b]], PL[i % 4], 98, .96, .016); gr.pat(b, SHP[CH[b]], PR[i % 4], 96, .96, .016); comp("pno", b, ("O_______O___O___", "O_____O_O_____O_")[i % 2], V=HI, v=98)
    s.dr("hyb", b, K=("o.....x...x.....", "o..x......o...x.", "o.....x...x..x..", "o..x...x..o.....")[i % 4], S=("........O.......", "........O......-", "........O.......", "........O..-..o.")[i % 4], v=1.04, **({"C1": "o..............."} if i % 4 == 0 else {}), **({"RD": "x...x...x...x..."} if h else {})); s.dr("trap", b, HC=("x.x.x.x.x.x.x-x-", "x.x.x-x-x.x.x.x.", "x.x.x.x.x-x-x.x.", "x-x-x.x.x.xxxxxx")[i % 4], v=.8)
s.mel("choir", B, " | ".join(f"{PAD[c]}:4~" for c in CHO * 2), v=92, metric=False); comp("gate", B + 8, "O_______________", V=HI, v=92); [comp("gate", B + i, "O_______________", V=HI, v=92) for i in range(9, 16)]
kimi(B + 3, "r:1.5 う:D#4:.5 ん:C#4:1"); kimi(B + 7, "r:1.5 う:D#4:.5 ん:A#3:1"); kimi(B + 11, "r:1.5 う:D#4:.5 ん:C#4:1"); fill(B + 7, "tom"); fill(B + 11, "lin"); sweep(B, .1, 15, 2.0, v=66); hush(B + 15, 3.0)
# ============ 20. 最後の1回 ============
B = AT["最後"]
for i, o in enumerate(("5...3...2...1...", "4...3...2...1...", "6...4...3...2...", "5...4...3...1...", "6...4...3...2...")): arp(gf, B + i, o, 82)
beatv("hl", B, (0, 2), 92); beatv("hr", B, (1.1, 3.1), 92); beatv("hl", B + 1, (0, 2), 92); beatv("hr", B + 1, (1, 3), 92); beatv("hl", B + 2, (0, 2), 94); beatv("hr", B + 2, (.7, 2.7), 94); beatv("hl", B + 3, (0, 2), 96); beatv("hr", B + 3, (.35, 2.35), 96); s.mel("air", B, "F3,G#3,D#4:4~ | G3,A#3,D#4:4~ | G#3,C4,D#4:4~ | G#3,A#3,E4:4~ | G#3,C4,D#4:2.9~ r:1.1", v=58, metric=False)
for q in gf.S: gf.S[q] = [[n[0], min(n[1], (B + 4) * 4 + 3 - n[0]), *n[2:]] if (B + 4) * 4 <= n[0] else n for n in gf.S[q] if not (B + 4) * 4 + 2.9 <= n[0] < (B + 5) * 4]
s.add("ring", (B + 4) * 4 + 3, .1, 37, 120)                                                                      # 電話が切れる「プツッ」
# ============ 21. となり（電話ごしじゃない、きみの声） ============
B = AT["となり"]
kimi(B, "r:1.5 あ:F4:1.1 い:D#4:.9 し:C#4:.75 て:C4:1.25 r:1.5 る:G#3:4.6", 100, "kimi2")                            # 「て」のあと、ためらって …「る」
q0 = B * 4 + 1.5 + 1.1 + .9 + .75 + 1.25 + 1.5; W0 = q0 - B * 4                                                      # 「る」の時刻
for i, p in enumerate(("Ab2", "Eb3", "C4", "Eb4", "Bb4")): s.add("felt", q0 + i * .06, 9.0, n2m(p), 74 - i * 2)
gf.strum(q0 + .1, 8.5, SHP["Abadd9"], "D", 78, .07); s.add("soft", q0, 6.0, 32, 78)
for p in ("Ab3", "Eb4", "Bb4"): s.add("air", q0, 8.5, n2m(p), 62)
for i in range(4): s.add("hc", q0 + i * 2, .9, 60, 110 - i * 8)                                                      # 2つの心臓が、いっしょに打つ
for i, (p, d) in enumerate((("F5", .9), ("D#5", .9), ("C#5", .6), ("C5", 1.2), ("G#4", 3.4))): s.add("dk", q0 + 2.5 + sum((.9, .9, .6, 1.2)[:i]), d, n2m(p), 66 - i * 2)      # わたしの返事（小さく「あいしてる」）
for st, L in KM.items(): L.sort(); s.ev[st] = [(t, d, p, float(v)) for t, d, p, v, k in L]; s.O[st]["fo"] = dict(say="".join(k for *_, k in L))
# ============ 歌（もとの曲の旋律と歌詞。助詞の「は」は「わ」と歌う） ============
SING = {
    "通話": "r3 D#4こ0.5 F4ん0.5 | G4や1.5 F4も0.5 D#4ね2 | r3 C#4つ0.5 D#4う0.5 | F4わ1.5 D#4ご0.5 C#4し2 | r3 D#4が0.5 F4め0.5 | G4ん0.75 G4の0.75 F4む0.5 D#4こ1 C4う2 | r3 C#4き0.5 D#4み0.5 | F4が1.5 G4い0.5 G#4る2",
    "はじめ": "r1 A#4じゃ0.5 G#4あ0.5 F#4や1 F4ろ1 | D#4う4 | r1 G#4あ0.5 A#4い0.5 G#4し1 E4て1 | D#4る3.5",
    "決まり": "C4め0.5 G#4を1 A#4そ0.5 C5ら1.5 A#4し0.5 | G4た1 G4ら2 | C4ま0.5 G#4け1 C5に0.5 A#4な1.5 G#4る0.5 | F4ん1 D#4だっ0.5 C4て1.75 | A#3わ0.5 G4らっ1 G#4た0.5 A#4ほ1.5 G#4う0.5 | G4も2 | C4ま0.5 G#4け1 C5な0.5 C#5ん1.5 C5だっ0.5 | A#4て1 G#4さ2 | C4か0.5 G#4ん1 A#4た0.5 C5ん1.5 D#5な0.5 | C#5は1 C5ず0.5 A#4が1.75 | C4な0.5 G#4ぜ1 C5か0.5 D#5ど1.5 C#5き0.5 | C5ど1 G#4き2 | A#3こ0.5 G4と1 G#4ば0.5 A#4の1 C#5う1 | C5ら1.5 A#4で1.75 | C4こ0.5 G#4こ1 C5ろ0.5 C#5が1 D#5な1 | C#5る2",
    "きみも": "r1 G#4ね1 G4え1 F4き1 | E4み2 D#4も2 | r1 C5て1 A#4れ1 G#4て1 | G4る3",
    "サビ1": "F5あ0.75 D#5い0.75 C#5し0.5 C5て1 G#4るっ1 | C5て0.5 C#5い1 C5う2 | D#5た0.75 C#5び0.75 C5に0.5 A#4ま1 G#4け1 | A#4そ0.5 G#4う1 A#4で2 | F5か0.75 D#5お0.75 C#5が0.5 C5あ1 G#4つ1 | C5く0.5 D#5な1 C#5る2 | D#5ず0.75 C#5る0.75 A#4い0.5 G#4よ1 F#4き1 | G4み0.5 G4の1 A#4め2.5",
    "本音": "r3 C5ほ0.5 A#4ん0.5 | C5と1 A#4わ0.5 G4ね2.5 | r3 A#4ま0.5 G#4け0.5 | F4た1 G#4い0.5 A#4の2.5 | r3 C5な0.5 C#5ん0.5 | D#5ど1 C5で0.5 A#4も2.5 | r3 A#4い0.5 C5わ0.5 | C#5せ1 A#4た0.5 G#4い2.25",
    "サビ2": "F5す0.75 D#5き0.75 C#5だ0.5 C5よっ1 G#4て1 | C5か0.5 C#5え1 C5す2 | D#5こ0.75 C#5え0.75 C5が0.5 A#4う1 G#4ら1 | A#4が0.5 G#4え1 A#4る2 | F5め0.75 D#5わ0.75 C#5そ0.5 C5ら1 G#4さ1 | C5な0.5 D#5い1 C#5よ2 | D#5ま0.75 C#5け0.75 A#4ず0.5 G#4ぎ1 F#4ら1 | G4い0.5 G4だ1 A#4し2.5",
    "サビ3": "r1 G#4い0.5 C5つ0.5 D#5の1 F5ま1 | D#5に1 C#5か3 | r1 G#4ほ0.5 C5ん0.5 D#5き1 C5に1 | A#4なっ1 G#4て3 | r1 C5こ0.5 C#5の0.5 D#5あ1 F5そ1 | D#5び1 C5わ3 | r1 C#5も0.5 D#5う0.5 C#5お0.5 A#4わ0.5 G#4ら1 | G4な1 G4い1.85",
    "語り": "C4て0.5 G#4い0.5 G#4う0.5 G4か0.5 F4さ0.5 D#4き0.5 F4み1 | D#4ず0.5 F4る0.5 G#4く0.5 F4な0.5 D#4い1.5 | C4そ0.5 G#4の0.5 G#4え0.5 A#4が0.5 G#4お0.5 G4ひ0.5 F4と1 | D#4つ0.5 F4で0.5 G4ぼ0.5 G#4く0.5 A#4わ1.5 | A#3か0.5 G4ん0.5 G4た0.5 F4ん0.5 D#4に0.5 C4ま0.5 D#4け1 | F4ちゃ0.5 D#4う0.5 C4ん0.5 D#4だ0.5 F4よ1.5 | C4ずっ0.5 G#4と0.5 A#4ま0.5 C5え0.5 A#4か0.5 G#4ら0.5 G4き1 | F4づ0.5 G4い0.5 G#4て0.5 A#4た0.5 G4よ1.5 | C4で0.5 G#4も0.5 G#4い0.5 G4わ0.5 G#4な0.5 A#4い0.5 C5こ1 | A#4れ0.5 G#4わ0.5 G4ひ0.5 F4み0.5 D#4つ1.5 | C4ば0.5 G#4れ0.5 C5た0.5 C#5ら0.5 C5ぜ0.5 G#4ん0.5 G4ぶ1 | F4お0.5 D#4し0.5 F4ま0.5 G4い0.5 G4だ1.4 | A#3だ0.5 G4か0.5 G#4ら0.5 A#4きょ0.5 C5う0.5 A#4も0.5 G#4ま1 | G4け0.5 F4た0.5 D#4ふ0.5 F4り0.5 G#4を1.5 | C4ほっ0.5 G#4ぺ0.5 C5た0.5 D#5が0.5 C#5あ0.5 C5か0.5 G#4い1 | A#4の0.5 G#4わ0.5 G4な0.5 G#4ぜ0.5 A#4か1.25",
    "声": "r1 C5き0.5 A#4み0.5 G#4の1 A#4こ1 | A#4え4 | r1 G#4が0.5 G4ほ0.5 F4し1 D#4く1 | F4て3 | r1 C5よ0.5 C#5あ0.5 D#5け1 C#5ま1 | C5で4 | r1 C#5つ0.5 D#5づ0.5 C#5け1 A#4た1 | G#4い3.5",
    "こんどは": "A#3こ0.5 G4ん1 G#4ど0.5 C5わ1 A#4き1 | G4み1 G4が2 | C4いっ0.5 G#4て1 C5み0.5 C5て1 C5よ1 | G#4ほ1 F4ら2 | A#3ち0.5 G#4い1 A#4さ0.5 C5な1 A#4こ1 | G4え1 G4で0.5 D#4も1.75 | A#3ちゃ0.5 G#4ん1 A#4と0.5 G#4き1 E4く1 | D#4か1 C4ら2",
    "かぞえる": "r1 G#4か0.5 A#4ぞ0.5 C5え1 A#4き1 | G#4れ1.5 G4な0.5 G#4い2 | r1 G4あ0.5 G#4い0.5 A#4し1 C5て1 | C#5る2 C5の2 | - | r1 C#5ほ0.5 C5ん0.5 A#4と1 G#4わ1 | G#4ひ1.5 F4と0.5 D#4つ2 | r1 E4だ0.5 D#4け0.5 C#4で1 D#4い1 | F4い2 D#4の2 | - | r1 C5き1 A#4み1 G#4だ1 | G4け3",
    "サビ半": "F5あ1.5 D#5い0.5 C5し1 C5て1 | G#4る3.5 | D#5ほ1.5 C#5ん0.5 C5と1 A#4う1 | G#4に3.5 | F5ま1.5 D#5け0.5 C5で1 D#5い1 | C5い3.5 | D#5ずっ1 C#5と0.5 A#4こ0.5 G#4の1 A#4ま1 | G4ま3.5 | F5て1.5 D#5れ0.5 C5た1 C5か1 | G#4お3.5 | D#5み1.5 C#5せ0.5 C5あ1 A#4お1 | G#4う3.5 | F5ま1.5 D#5け0.5 C5た1 D#5の1 | C5わ3.5 | D#5ふ1.5 C#5た0.5 A#4り1 G#4と1 | G4も3",
    "最後": "r2 D#4ま0.5 F4け0.5 G#4て1 | A#4い1.5 G#4い0.5 G4よ2 | r2 F4あ0.5 G#4し0.5 C5た1 | A#4も1 G#4いっ1 E4て2 | G#4ね2.9"}
def sung(t, b0):
    o = []
    for i, bar in enumerate(t.split("|")):
        q = 0.0
        for k in bar.split():
            if k == "-": continue
            if k[0] == "r": q += float(k[1:]); continue
            m = re.match(r"([A-G]#?\d)([ぁ-ゖー]+)([\d.]+)$", k); assert m, k; o.append(((b0 + i) * 4 + q, float(m[3]), n2m(m[1]), m[2])); q += float(m[3])
        assert q <= 5.01, (b0 + i, bar)
    return o
for n, t in SING.items(): assert len(t.split("|")) == dict(SC)[n], (n, len(t.split("|")))
NOTES = [e for n, t in SING.items() for e in sung(t, AT[n])]
def tune(x):
    """1音ずつの歌い方"""
    mk = ""; k, sc, L, up = x["kind"], x["scene"], x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if sc in ("本音", "かぞえる", "最後"): return ("?" if not x["head"] or L < 1 else "") + ("~" if L >= 1.5 else "")
    if sc == "語り": return ("!" if x["head"] or x["pos"] % 4 == 0 else "?" if x["pos"] % 1 else "") + ("~" if L >= 1.4 else "")
    if k == "chorus":
        if x["head"] or x["pos"] % 4 == 0: mk += "!"
        if up and x["midi"] >= x["prev"] + 4 and L >= .9: mk += "/"
        return mk + ("~" if L >= 1.5 else "")
    if up and x["midi"] >= x["prev"] + 7 and L >= .9: mk += "/"      # 低い音から6度以上跳ぶ所は、すくう
    elif x["pos"] % 1 and L <= .5: mk += "?"
    elif x["head"]: mk += "!"
    return mk + ("~" if L >= 1.5 else "")
def dynamics():
    base = {"通話": (-.14, -.04), "はじめ": (-.04, -.10), "決まり": (-.04, .10), "きみも": (-.10, -.06), "サビ1": (.10, .16), "本音": (-.22, -.10), "サビ2": (.14, .20), "サビ3": (.16, .26), "語り": (-.04, .10), "声": (-.04, .10), "こんどは": (.04, -.16), "かぞえる": (-.22, -.10), "サビ半": (.18, .28), "最後": (-.20, -.26)}; o = []
    for n, (a, z) in base.items():
        l = dict(SC)[n]
        for q in range(0, l, 2): st = (AT[n] + q) * 4; c = a + (z - a) * q / max(1, l - 2); o += [[st, c - .05], [st + 3, c + .05], [st + 7.5, c]]
    return o
VIB = {"verse": 8, "chorus": 19, "bridge": 10, "outro": 12, "pre": 10, "サビ半": 24, "声": 16}
VX = songvoc.Vox(s, SC, AT, KIND); VX.N["voc"] = sorted(NOTES); z_ = lambda n: ((AT[n]) * 4, (AT[n] + dict(SC)[n]) * 4)
UNDER = sorted(VX.under(NOTES, PCS, (AT["サビ1"] + 4) * 4, z_("サビ1")[1]) + VX.under(NOTES, PCS, *z_("サビ2")) + VX.under(NOTES, PCS, *z_("サビ3"), lo=56) + VX.under(NOTES, PCS, *z_("サビ半"), lo=56) + VX.under(NOTES, PCS, (AT["声"] + 4) * 4, z_("声")[1])); VX.N["voc2"] = UNDER
def sing():
    VX.sing("voc", NOTES, "cute", tune, VIB, dynamics()); VX.sing("voc2", UNDER, "cute", lambda x: "", {"chorus": 10, "verse": 6}, [], human=.3, more=dict(blend={"voice": "teto-soft", "amount": .45}, consonant=1.15, formant=1.10))
    N = VX.N.pop("chop", None); VX.sing("chop", CHOP, "cute", lambda x: "!" if x["head"] else "", {"verse": 0, "drop": 6}, [], human=.2); VX.N.pop("chop")
for n in SING:                    # 歌なしの版だけ: 歌のかわりに、声のリードが歌う
    for b, d, p, k in NOTES:
        if AT[n] * 4 <= b < (AT[n] + dict(SC)[n]) * 4: s.add("mel", b, d * .97, p, 92 + (6 if b % 1 == 0 else 0))
for st in ("air", "pk", "stab", "choir"): s.tidy(st, AT["通話"], AT["言い合い1"], lead=("mel",)); s.tidy(st, AT["語り"], AT["ソロ"], lead=("mel",)); s.tidy(st, AT["声"], AT["ためす"], lead=("mel",))
# ============ 混ぜる ============
def fx():
    """場面のかわり目: 逆回しのシンバル（次の頭へ）・インパクト・サブドロップ。上がっていく音は使わない"""
    import sfx; o = np.zeros((int(s.dur * SR), 2), np.float32)
    def put(x, beat, lv, at=0.0):
        i = int((s.sec(beat) - at) * SR); j = max(0, -i); i = max(0, i); m = min(len(x) - j, len(o) - i); o[i:i + m] += x[j:j + m] * 10 ** (lv / 20)
    im = sfx.make("impact", 6.0, BPM); sd = sfx.make("subdrop", 3.2, BPM); rv = sfx.make("revcym", 1.55, BPM)
    for n, a, c in (("サビ2", -13, -13), ("サビ3", -10, -11), ("言い合い1", -9, -9), ("言い合い2", -9, -9), ("サビ半", -7, -7)): put(im, AT[n] * 4, a); put(sd, AT[n] * 4, c)
    put(im, (AT["呼び出し"] + 2) * 4, -14); put(im, (AT["言い合い2"] + 8) * 4, -12)
    for n in ("サビ1", "サビ3", "サビ半", "声"): put(rv, AT[n] * 4, -9, 1.55)
    put(rv, (AT["呼び出し"] + 7) * 4, -10, 1.55); return o
LOUD = {"呼び出し": -14.6, "通話": -15.6, "はじめ": -15.2, "決まり": -13.6, "きみも": -15.2, "サビ1": -12.5, "本音": -16, "サビ2": -12.1, "サビ3": -12, "言い合い1": -11.6, "回す": -13.4, "語り": -13.8, "ソロ": -12.7, "言い合い2": -11.4, "声": -13.8, "こんどは": -14.2, "ためす": -14.8, "かぞえる": -16, "サビ半": -11.6, "最後": -16.8, "となり": -16}
SHAPE = [(0, 4), (7.9, 4), (8, 0)] + [q for n, a, g in (("はじめ", 2, 2.5), ("語り", 14, 2.5), ("こんどは", 6, 2.0)) for b0, b1 in [((AT[n] + a) * 4, (AT[n] + dict(SC)[n]) * 4)] for q in ((b0 - .1, 0), (b0 + .1, g), (b1 - .6, g), (b1 - .1, 0))]      # 呼び出し音と、「愛してる」だけになる所を、少し持ち上げる
KTGT = [-4, 0, -3.5, -6.5, -7, -8.5, -10, -14, -19]; KICKS = ("hyb", "brk", "chill"); BASSES = ("bs", "fk", "soft", "ana", "sub"); SKIP = ("mel", "hl", "hr", "hc", "ring"); LEADS = {"*": ["dk"], "ソロ": ["gl"], "言い合い1": ["kimi"], "言い合い2": ["kimi"], "ためす": ["kimi"], "となり": ["kimi2"]}; FADE = 1.5; RAMP = .04; DESC = "仮（UG10 愛してるゲーム の最新版。歌と旋律は同じ、音はプロ音源、編曲は新しい）"
def cfg(vocal=True):
    d = lambda **k: k; H = lambda f: ("hpf", f); vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}; TEL = [H(320), H(320), ("lpf", 3300), ("lpf", 3300), ("pk", 1500, 3, .8)]
    C = {
        "hyb": d(lv=-15, eq=[("hs", 9000, -2.5)], rm=-24, pl=-28, au={"通話": -3, "決まり": -.5, "語り": -2, "こんどは": -1.5, "ためす": -2, "回す": -2, "かぞえる": -3}), "brk": d(lv=-15.5, eq=[H(32), ("hs", 9000, -2)], rm=-20, pl=-26), "chill": d(lv=-18, rm=-18, pl=-22), "trap": d(lv=-25, rm=-26, pl=-26),
        "sub": d(lv=-22.5, eq=[H(26), ("lpf", 1500)], duck=6), "bs": d(lv=-18.3, eq=[H(34), ("pk", 230, -1.5, 1), ("pk", 900, 2, .8)], comp=(3, 2.4, 18, 150), duck=2.5, rm=-28), "fk": d(lv=-17.5, eq=[H(34), ("pk", 900, 2, .8)], comp=(3, 2.4, 14, 120), duck=2, rm=-26), "soft": d(lv=-19, eq=[H(34), ("pk", 230, -1.5, 1), ("pk", 850, 1.5, .8)], comp=(3, 2.2, 18, 150), duck=2, rm=-26, au={"本音": 1, "かぞえる": 1}), "ana": d(lv=-20.5, eq=[H(40), ("pk", 1200, 1, .8)], duck=5, w=.4),
        "stab": d(lv=-19, eq=[H(150)], w=1.1, lo=220, duck=4, pl=-24, hl=-28, au={"通話": -3, "はじめ": -3, "決まり": -4, "こんどは": -4, "ソロ": -3, "言い合い1": 1.5, "言い合い2": 1.5}, **vk(1900, 3)), "sup": d(lv=-23, eq=[H(170), ("hs", 6000, -2)], w=1.2, lo=240, duck=5, pl=-23, hl=-27, au={"言い合い1": 1.5, "言い合い2": 1.5}, **vk(2100, 3)), "fc": d(lv=-27.5, eq=[H(140), ("pk", 350, -2, .8), ("hs", 4500, -2.5)], w=1.15, lo=220, duck=6.5, pl=-22, hl=-26, au={"ソロ": -2}, **vk(1700, 3)), "gate": d(lv=-26, eq=[H(260), ("hs", 6000, -1)], w=1.3, duck=4, hl=-22, **vk(2100, 2.5)),
        "gl": d(lv=-18.5, eq=[H(130), ("pk", 240, -2, 1), ("pk", 2700, 1.2, 1)], w=.5, pan=-.62, rm=-20, pl=-24, duck=1, au={"呼び出し": 1.5, "通話": -2, "決まり": -1, "語り": -2, "ソロ": 2.5, "声": 1, "こんどは": -1, "かぞえる": 0}, **vk(2600, 2)), "gr": d(lv=-18.5, eq=[H(130), ("pk", 240, -2, 1), ("pk", 2500, 1.2, 1)], w=.5, pan=.62, rm=-20, pl=-24, duck=1, au={"呼び出し": 1.5, "通話": -2, "決まり": -1.5, "ソロ": 2.5, "こんどは": -1}, **vk(2600, 2)), "amb": d(lv=-25, eq=[H(140)], w=1.2, hl=-16), "fin": d(lv=-18.5, au={"本音": -1}, eq=[H(80), ("pk", 230, -2, 1)], rm=-19, hl=-21, **vk(2400, 1.5)),
        "dk": d(lv=-20.5, eq=[H(180), ("pk", 3000, 1, 1)], pan=-.2, pl=-21, hl=-25, au={"通話": -2, "決まり": -1, "語り": -2, "こんどは": -2, "となり": 1}, **vk(2600, 2)), "pk": d(lv=-22, eq=[H(170)], pan=.25, pl=-21, hl=-24, au={"声": 1}, **vk(2400, 2)),
        "pno": d(lv=-20.5, eq=[H(110), ("pk", 300, -2.5, 1), ("pk", 3000, 1.5, 1)], comp=(4, 2.2, 12, 130), w=.9, duck=1, rm=-20, pl=-25, au={"決まり": -.5}, **vk(2000, 2.5)), "pia": d(lv=-21, eq=[H(170), ("pk", 1400, 1.5, 1)], comp=(4, 2, 12, 120), pan=.3, rm=-18, pl=-24, **vk(1800, 2)), "felt": d(lv=-19, eq=[H(60), ("pk", 260, -2, 1), ("pk", 2600, 1.5, .9)], w=.8, rm=-20, hl=-17, au={"となり": -1, "本音": -2.5, "きみも": -2}, **vk(1700, 1.5)),
        "choir": d(lv=-26, eq=[H(220), ("pk", 2500, -2, .8)], w=1.25, duck=4, hl=-20, **vk(1500, 2)), "air": d(lv=-29, eq=[H(240)], w=1.1, hl=-18, duck=1, au={"最後": -9, "となり": -6}), "oct": d(lv=-25, eq=[H(200), ("pk", 3500, -1.5, 1)], w=1.15, pan=-.1, duck=1.5, pl=-23), "wch": d(lv=-31, eq=[H(1200), ("hs", 9000, -2)], w=1.2, hl=-18),
        "kimi": d(lv=-19, eq=TEL, comp=(-2, 3, 6, 90), sat=(1.5, .55), pan=.34, rm=-32, pl=-34, au={"言い合い1": 2.5, "言い合い2": 3, "サビ1": 1.5, "サビ2": 2, "サビ半": -1, "呼び出し": 2, "ためす": 1.5}), "kimi2": d(lv=-15.5, eq=[H(95), ("pk", 230, 1.5, 1), ("pk", 3000, 1.5, 1), ("hs", 7500, 2)], comp=(2, 2.4, 8, 110), rm=-20, hl=-23),
        "ring": d(lv=-19, pan=.2, rm=-30), "hl": d(lv=-23.5, pan=-.45, rm=-26, au={"本音": 1.5, "かぞえる": 1, "最後": -2}), "hr": d(lv=-23.5, pan=.45, rm=-26, au={"かぞえる": 1, "最後": -2}), "hc": d(lv=-21, rm=-26), "fx": d(lv=-22, rm=-30), "_verbduck": dict(pl=3, hl=3, rm=1)}
    if vocal: C["chop"] = d(lv=-17, eq=[H(170), ("pk", 320, -2, 1), ("pk", 2900, -1.5, 1), ("hs", 8000, -1.5)], comp=(-2, 3.5, 4, 80), pan=-.16, pl=-17, hl=-24)
    else: C["mel"] = d(lv=-17.5, eq=[H(180), ("pk", 2600, 1, 1)], comp=(4, 2.2, 12, 140), duck=1, pl=-18, hl=-23, au={"本音": -2, "かぞえる": -2, "最後": -2})
    return C
VOX = dict(vx=VX, main="voc", back=[("voc2", 8.5, .75)], target={"*": -3.0, "通話": -1.6, "はじめ": -1.2, "決まり": -2.6, "きみも": -1.2, "サビ1": -3.3, "本音": -.8, "サビ2": -3.5, "サビ3": -3.6, "語り": -2.2, "声": -2.2, "こんどは": -2.0, "かぞえる": -.8, "サビ半": -3.7, "最後": -.3}, plate={"*": -17, "語り": -20, "通話": -19}, hall={"*": -23, "本音": -18, "かぞえる": -16.5, "最後": -19, "サビ半": -20.5, "声": -20})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(); sys.exit()
songrun.main(globals())
