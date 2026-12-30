#!/usr/bin/env python3
# U18-02「きみの左手が止まるまで」（仮）— 重音テト（クリア）。176・ヘ長調（最後のサビから、嬰ヘ長調）
# 2026-12-30 09:43 人間「ブルースプリントを参考に、初めての恋が終わる時(ryo)みたいな曲を作って欲しい」
#   参考にしたのは、進み方だけ（物語のように進む歌詞・速いロックとピアノ・終わりぎわに大きな出来事が起きる流れ）。旋律・和音・歌詞・場面・始まり方は、この曲のために書いた。
#   使わないもの: 駅・電車・ベル・雪・冬・キス・「ありがとう」「さよなら」の言葉、ゆっくりのピアノの一節から始まる形、変ホ長調
#   ブルー・スプリントから: 走る生のバンド・眠れない辞書のドラム・指弾きのベース・左右のギター
# ひと言: 明日、町を出ていくきみと、放課後の音楽室で最後の連弾をする。左手がきみ、右手がわたし。曲が終わったら、初恋も終わる
# この曲だけの決まり:
#   ① ピアノは2人。左がわ＝きみの左手（pl）・右がわ＝わたしの右手（pr）。べつべつのパート
#   ② Aメロの低い音は、1歩ずつ下りていく（きみが、遠くへ行く）。サビの終わりでは、右手が下り、左手が上って、まん中でふれる（ミとファ。となりどうしの音）
#   ③ 「あと三小節で」のあと、本当に3小節で「ふれる」。小節の頭の一撃が、3回・2回・1回とへっていく。「ふれる」で、バンドが止まる
#   ④ 歌の世界が変わる所（天井が空になる）から、電子の音が入る。音楽室の中は、生の楽器だけ
#   ⑤ きみが、はじめて音をまちがえる（ミを弾くはずが、ファ♯）。みんなが、その音についていって、半音上の調になる
#   ⑥ 終わりは、左手が、途中で止まる。右手だけが、つづきを弾く
# 使い方: python3 u18_02_hidarite.py sing [voc…] | fx | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash。PART=9 で、はじめの9場面だけ
from pk_lib import *
import u18_sounds as U
TITLE = "きみの左手が止まるまで（仮）"; BPM = 176; PART = int(os.environ.get("PART", 0))
SC = [("ふた", 2), ("ふたり", 4), ("前奏", 8), ("椅子", 8), ("五時", 8), ("楽譜", 9), ("サビ1", 15), ("ふれる1", 1), ("間奏", 4)]
if PART: SC = SC[:PART]
KIND = {"ふた": "intro", "ふたり": "intro", "前奏": "solo", "椅子": "verse", "五時": "verse", "楽譜": "pre", "サビ1": "chorus", "ふれる1": "bridge", "間奏": "solo"}
k = Kit(BPM, SC, KIND, "/tmp/song182" + (f"p{PART}" if PART else ""), seed=1802, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm; ON = lambda n: n in AT
PEDAL = []      # ピアノのペダル（和音が変わる所で、踏みかえる）
for n, p in dict(kt="naked", bs=22, sub=36, sm="strumL", cr=42, wl="wallL", wr="wallR", ld="leadR", ol=136, oj=91, cho=86, pad=84, bl=83, hm=113, mel=88).items(): s.use(n, p, **(dict(opt=dict(echo=0)) if n == "oj" else {}))
s.use("pl", 62, ped=PEDAL); s.use("pr", 62, ped=PEDAL)
RF = "Bbmaj7|C/Bb|Am7|Dm9|Gm7|Bbm6|F/C|C7sus4"; CC = "Bbmaj7|C/Bb|Am7|D7|Gm7|A7|Dm9|Cm7 F7|Bbmaj7|C/Bb|Am7|Dm7|Gm7|Bbm6|F/C"
CHD = {"ふた": "Fadd9|Fadd9", "ふたり": "Bbmaj7|C/Bb|Am7|Dm9", "前奏": RF, "椅子": "F|C/E|Ebmaj7|Bb/D|Bbm6/Db|F/C|G7/B|C7sus4", "五時": "F|C/E|Ebmaj7|Bb/D|Bbm6/Db|F/C|Gm7|C7sus4",
       "楽譜": "Dm7|Em7b5 A7|Dm7|G7|Gm7|Am7|Bbmaj7|C7sus4|C7", "サビ1": CC, "ふれる1": "Fmaj7", "間奏": "Bbmaj7|C/Bb|Am7|Dm9"}
k.chords({n: c for n, c in CHD.items() if ON(n)})
# ============ 歌（助詞の は・へ は わ・え） ============
R8 = lambda n: " | ".join(["r4"] * n)
HOOK = "F5わ1 E5ら.5 D5な1 C5い.5 A4で.5 G4お.5 | G5わ1 F5ら.5 E5な1 C5い.5 D5で1"      # 前の小節の終わりの「お」（ファ）から、1オクターブ上へ跳ぶ
SING = {
    "ふた": R8(2), "ふたり": R8(4), "前奏": R8(8),
    "椅子": "r1 A4ひ.5 A4と.5 A4つ.5 G4の.5 C5い1 | Bb4す.5 G4に1 G4ふ.5 A4た.5 G4り1.5 | r.5 G4ひ.5 G4だ.5 G4り.5 F4て.5 Eb4わ.5 D4き.5 F4み.5 | r.5 D5み.5 D5ぎ.5 C5て.5 Bb4わ.5 C5わ.5 D5た.5 F5し.5 | "
           "~1 r1 Db5だ.5 Db5れ.5 Bb4も1 | A4い.5 C5な.5 C5い1 F4お.5 A4ん.5 C5が.5 A4く.5 | G4し.5 B4つ1.5 D5ゆ.5 D5う.5 D5が.5 B4た.5 | C5の.5 C5ご1 G4じ1.5 r1",
    "五時": "r.5 A4あ.5 A4し.5 C5た1 A4き.5 G4み.5 F4わ.5 | r.5 G4ま.5 G4ち.5 Bb4お.5 C5で1 G4る1 | r1 D5さ.5 D5い.5 D5ご.5 Bb4に.5 G4ひ.5 Bb4こ.5 | C5お.5 r.5 D5て.5 D5わ.5 F5ら1 D5う1 | "
           "r.5 F5か.5 F5た.5 Db5が.5 Db5ぶ.5 F5つ.5 G5か.5 F5る.5 | r.5 C5い.5 C5つ.5 C5も.5 A4の.5 C5きょ1 D5り.5 | Bb4が1 r.5 G4きょ.5 Bb4お.5 D5わ1 C5く.5 | D5る.5 F5し1 E5い1.5 r1",
    "楽譜": "D5が1 D5く.5 F5ふ1 E5の.5 D5な.5 C5か.5 | Bb4に1 D5ひ.5 E5と.5 G5つ1 E5だ.5 D5け.5 | ~1 r.5 A4ふ.5 A4た.5 C5り.5 D5の1 | F5て1 D5が.5 D5ふ.5 F5れ.5 D5る.5 B4と1 | Bb4こ.5 D5ろ1 Bb4そ.5 Bb4こ.5 D5だ.5 D5け1 | "
           "C5わ.5 C5ざ.5 A4と1 C5ゆ2t r2t E5く2t | F5り2t E5ひ2t D5く8t | r1 G4き.5 Bb4づ.5 C5い.5 C5て1 D5た.5 | E5か1 G5な2.5 F4お.5",
    "サビ1": HOOK + " | r.5 E5ぺ.5 E5え.5 D5じ.5 C5の.5 A4お.5 C5わ.5 D5り.5 | C5が1 D5ち.5 D5か.5 E5づ.5 F#5く1.5 | r.5 D5て.5 D5ん.5 F5じょ1 D5が.5 Bb4ほ.5 C5ど.5 | C#5け.5 E5て1 E5そ.5 E5ら.5 G5に1 F5な.5 | "
           "E5る1.5 r.5 D5つ.5 D5く.5 E5え.5 F5も.5 | G5う1 F5た.5 Eb5い.5 C5だ.5 Eb5す1 F4お.5 | " + HOOK + " | r.5 A4す.5 C5き1 C5の.5 D5か.5 E5わ.5 D5り.5 | C5に.5 D5つ.5 F5よ1 E5く.5 D5ひ.5 E5い.5 F5た.5 | "
           "r.5 G4あ.5 Bb4と.5 D5さ1 D5ん.5 F5しょ1 | F5せ.5 Db5つ.5 Db5で1 Db5き.5 Db5み.5 F5の1 | F5て1 G5に2.5 r.5",
    "ふれる1": "C5ふ1 F5れ1 E5る2", "間奏": R8(4)}
NOTES = k.sung({n: t for n, t in SING.items() if ON(n)}); k.lead(NOTES)
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "notes": print(len(NOTES)); sys.exit()
# ============ 道具 ============
RG = np.random.default_rng(1802); TUNE = {1: 64, 2: 59, 3: 55, 4: 50, 5: 45, 6: 40}
def ch(st, b, pat, v, lo=57, hi=76, n=4, gate=.88, reg=None, **o): k.comp(st, b, pat, v=v, reg=reg or st, lo=lo, hi=hi, n=n, gate=gate, **o)
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
def bass(b, pat, v=98, st="bs", lo=None, gate=.94): k.bl(st, b, pat, v, gate=gate, lo=lo)
def sub(b, pat="r---------------", v=86): k.bl("sub", b, pat, v, gate=.98, lo=26)
gS, gC, gW, gX, gD, gO = (s.gtr(n, 40 + i) for i, n in enumerate(("sm", "cr", "wl", "wr", "ld", "ol")))
def PW(c):      # 左の壁: 根音と5度（分数の和音でも、上の和音の根音）
    r0, q, nm_, _ = split_(c); f6 = (r0 - 4) % 12; b5 = 7 not in q; f5 = (r0 - 9) % 12
    return (f"{f6}-x-{f6 + 2}-x-x-x" if b5 else f"{f6}-{f6 + 2}-{f6 + 2}-x-x-x") if f6 <= 7 else (f"x-{f5}-x-{f5 + 2}-x-x" if b5 else f"x-{f5}-{f5 + 2}-{f5 + 2}-x-x")
def seq(g, b, pats, v=100, sh=PW, sp=.010, d=.97, z=None, strings=None):      # 何小節かを続けて、かき鳴らす。D/U 強い・d/u ふつう・N＝次の小節の和音を先に弾く（食い）・- そこで止める・. のばす
    E = [(b * 4 + i * 4 + j / 4, c) for i, P in enumerate(pats) for j, c in enumerate(P.replace(" ", "")) if c != "."]; end = z if z is not None else (b + len(pats)) * 4
    for n, (q, c) in enumerate(E):
        if c == "-": continue
        nx = E[n + 1][0] if n + 1 < len(E) else end; nm_ = k.at((q // 4 + 1) * 4 + .01) if c == "N" else k.at(q + .01); S_ = sh(nm_); F = g.fr(S_); dn = c in "DdN"; o = sorted(F, reverse=True) if dn else sorted(F)[:4]
        if strings: o = [x for x in o if x in strings]
        g.strum(q, (nx - q) * d, S_, "D" if dn else "U", v * {"D": 1.06, "N": 1.08, "d": .88, "U": .94, "u": .74}[c] + RG.normal(0, 2.5), sp, only=o)
SH = lambda c: k.shape(re.sub(r"maj[79](?=$|/)", "", re.sub(r"m9(?=$|/)", "m7", c)))      # かき鳴らしと壁は、根音と長7度がとなりでぶつからないように、ふつうの和音で
def tone_(c, w, lo):      # 和音の役わり（1 3 5 7 9・b＝分数の和音の低い音）と、オクターブ（+）
    r0, _, _, bs_ = split_(c); q = set(pcs(c)); f = lambda C, z_: next((x for x in C if (r0 + x) % 12 in q), z_); iv = {"b": (bs_ - r0) % 12, "1": 0, "3": f((4, 3, 5, 2), 0), "5": f((7, 6, 8), 0), "7": f((11, 10, 9), 0), "9": f((2,), 0)}[w[0]]
    return lo + (r0 + iv - lo) % 12 + 12 * w.count("+")
def LHAND(b, form, v=78, lo=34, top=64, half=None, d=1.0):      # きみの左手。8つに分けた型（. ＝休み、, ＝同時に）
    T = form.split(); N = len(T)
    for i, w in enumerate(T):
        if w == ".": continue
        q = b * 4 + i * 4 / N; j = next((x for x in range(i + 1, N) if T[x] != "."), N); c = k.at(q + 1e-6)
        for y in w.split(","):
            m = tone_(c, y, lo); m -= 12 * (m > top); s.add("pl", q, (j - i) * 4 / N * d, m, v + (7 if i == 0 else 2 if i % 4 == 0 else -4) + RG.normal(0, 2))
def RHAND(b, spec, v=82, oct_=False):      # わたしの右手。"F5:1 D5,A5:.5 r:1 …"
    q = b * 4.0
    for w in spec.split():
        n, d = w.split(":"); d = float(d[:-1]) / 3 if d.endswith("t") else float(d)
        if n != "r":
            for y in n.split(","):
                m = n2m(y); s.add("pr", q, d * .98, m, v + (5 if q % 1 < .01 else 0) + RG.normal(0, 2)); oct_ and s.add("pr", q, d * .98, m + 12 if m + 12 <= 98 else m - 12, v - 5)
        q += d
def ped(b, n=None):      # その小節のペダル（和音ごとに踏みかえ）
    c = k.cs(b); w = 4 / len(c); [PEDAL.append((b * 4 + i * w + .07, b * 4 + (i + 1) * w - .02)) for i in range(len(c))]
CU = {"lib": [], "wm": [], "ff": []}
L_ = lambda n, b, q, g=.5, p=0.0: CU["lib"].append((n, b * 4 + q, g, p))
def wm(b, beat, L, v=1.0, rise=1.0, lo=58, hi=76, n=4): CU["wm"].append((b * 4 + beat, L, tuple(k.voice(k.at(b * 4 + beat), "wm", lo, hi, n)), v, rise))
# 右手の旋律（前奏）。「1・半・1・半・半・半」のリズムは、サビの「わ・ら・な・い・で・お」と同じ
RIFF = ("F5:1 D5:.5 A5:1 F5:.5 D5:.5 C5:.5", "G5:1 E5:.5 C6:1 G5:.5 E5:.5 D5:.5", "E5:1 C5:.5 G5:1 E5:.5 C5:.5 B4:.5", "F5:1 E5:.5 A5:1.5 F5:.5 E5:.5", "D5:1 Bb4:.5 F5:1 D5:.5 Bb4:.5 A4:.5", "Db5:1 Bb4:.5 G5:1 F5:.5 Db5:.5 Bb4:.5", "C5:2t F5:2t A5:2t C6:2t A5:2t F5:2t", "G5:1.5 F5:.5 C5:1 D5:.5 E5:.5")
def octv(st, b, form, v=66, lo=57, top=91, d=.21):      # オクターブ移動: 和音の役わりと、オクターブ（+）。16分の並び
    for i, w in enumerate(form.split()):
        if w == ".": continue
        c = k.at(b * 4 + i / 4 + 1e-6); m = tone_(c, w, lo); m -= 12 * (m > top); s.add(st, b * 4 + i / 4, d if i % 2 else d * 1.8, m, v + (9 if w.count("+") else -8) + (4 if i % 4 == 0 else 0))
OV = ("1+ . 1++ . 5+ . 1++ 5+ . . 3++ . 5+ . 1++ .", ". . 5+ . 1++ . 3+ 3++ . . 5+ 1++ . . 9++ .", "1+ 1++ . . 5+ . 3++ . . 1++ 5+ . 3++ . 5+ .", ". . 3+ 3++ . . 5+ . 1++ . 5+ . 3+ 5+ 1++ .")
def octg(g, b, spec, v=88, tr=0):      # オクターブ奏法: 同じ音を、1オクターブはなれた2本の弦で（書くのは、低い方の音）
    q = b * 4.0
    for w in spec.split():
        n, d = w.split(":"); d = float(d[:-1]) / 3 if d.endswith("t") else float(d)
        if n != "r": m = n2m(n) + tr; a_, z_ = (3, 1) if m >= 62 else (4, 2) if m >= 55 else (5, 3); g.note(q, d, a_, m - TUNE[a_], v); g.note(q + .012, d, z_, m + 12 - TUNE[z_], v + 3)
        q += d
# ============ 1. ふた（ピアノのふたが開く。低いファ＝きみ、高いファ＝わたし。あいさつのように、1つずつ） ============
b0 = AT["ふた"]; L_("futa", b0, .5, .8, 0); s.add("pl", b0 * 4 + 4, 1.4, n2m("F2"), 56); s.add("pl", b0 * 4 + 4, 1.4, n2m("F3"), 50); s.add("pr", b0 * 4 + 5.5, 1.6, n2m("F5"), 58); s.add("pr", b0 * 4 + 5.5, 1.6, n2m("F6"), 48); PEDAL.append((b0 * 4 + 4, b0 * 4 + 7.4))
# ============ 2. ふたり（2人だけの前奏） ============
b0 = AT["ふたり"]; LA = ("1 5 . 3+ . 5 1+ 5", "b 5 . 1+ . 3+ 5+ 3+")
for i in range(4): b = b0 + i; ped(b); LHAND(b, ("b . 1+ 5+ . 1+ 3++ .", "b . 1+ 3+ . 5+ 1++ .", "1 . 5 1+ . 3+ 5+ .", "1 . 5 1+ . 3+ 5+ 9++")[i], 72 + 2 * i); RHAND(b, RIFF[i], 80 + 2 * i)
s.dr("kt", b0 + 3, SS="........o...o.oo", T3="............x...", v=.8)
# ============ 3. 前奏（バンド全員。右手は、オクターブになる） ============
KA = ("O.....O...O.....", "O...O.....O...o.", "O.....O...O...O.", "O...O...O.O.....") ; SA = ("....O.......O...", "....O..-....O...", "....O.......O..-", "....O..-....O.oo")
WA = ("D.....D.....D...", "D.....D...D...N.", "......D.....D...", "D.....D.D.D.D.D.")
SM = ("D...D.D...D.D.U.", "D...D.U.D.D...N.", "....D.D...D.D.U.", "D...D.D.D.D.D.D.")
BA = ("r-----r-R-r-5---", "r---r-R-..r-5-i-", "r-----r-r---R-5-", "r-r-..R-r-rr5-i-")
if ON("前奏"):
    b0 = AT["前奏"]
    for i in range(8):
        b = b0 + i; e = i % 4; last = i == 7; ped(b); LHAND(b, "b,b+ . 5+ 1+ . 5+ 1+ 5+" if e % 2 == 0 else "b,b+ . 5+ . 1+ 5+ . 1+", 84, lo=29); RHAND(b, RIFF[i], 92, True)
        if last: dr("kt", b, K="O.....O.........", S="....O...o.O.OOOO", T2="........x.......", C1="O...............")
        else: dr("kt", b, K=KA[e], S=SA[e]); dr("kt", b, v=.88, **(dict(RD="O.x.O.x.O.x.O.x.") if i % 2 == 0 else dict(RD="O.x.O.x.O.x.O.xx")))
        bass(b, BA[e] if not last else "r-r-r-r-r-......", 100); sub(b, "r-------r-------" if not last else "r---------......", 82); ch("cho", b, "O_______________", 64, 57, 73, gate=1.0) if i >= 4 else None
    seq(gW, b0, (*WA, *WA[:3], "D.....D.D.------"), 104); seq(gX, b0, (*WA, *WA[:3], "D.....D.D.------"), 100, SH, strings=(4, 3, 2)); seq(gS, b0, (*SM, *SM[:3], "D...D.D.D.------"), 90, SH)
    for q, c in ((0, "C1"), (4, "C2")): s.hit("kt", (b0 + q) * 4, c, 112 if q == 0 else 100)
# ============ 4. 椅子（2人だけの音楽室。低い音が、1歩ずつ下りていく） ============
if ON("椅子"):
    b0 = AT["椅子"]; LV = ("b . 5 1+ . 3+ 5 .", "b . 5 1+ . 5 3+ .")
    for i in range(8): b = b0 + i; ped(b); LHAND(b, LV[i % 2], 66 + i)
    for i, x in ((1, "r:2.75 E5,G5:.25 C6:1"), (2, "D5,G5:.5 r:3.5"), (4, "r:1 F5:.5 Db6:.5 r:2"), (7, "r:2 F5,Bb5:.5 r:.5 F5,Bb5:1")): RHAND(b0 + i, x, 66)      # 「右手は わたし」と、歌のすきまで返事をする
    [s.add("hm", b0 * 4 + 30 + q, 1.8, n2m(m), v) for q, m, v in ((0, "G5", 74), (1, "C5", 70))]      # 夕方の五時の、放送のかね
    bass(b0 + 4, "r-----------....", 74); bass(b0 + 5, "r-----------....", 74); bass(b0 + 6, "r-----------....", 78); bass(b0 + 7, "r-------..r-r-r-", 84)
    dr("kt", b0 + 6, H="....x.......x...", v=.55); dr("kt", b0 + 7, H="....x...x.x.x.x.", SS="............o.o.", v=.6)
# ============ 5. 五時（バンドが、そっと入る） ============
if ON("五時"):
    b0 = AT["五時"]
    for i in range(8):
        b = b0 + i; e = i % 2; ped(b); LHAND(b, LV[e], 74 + i); ch("pr", b, ("..O_....O___..O_", "..O_..O_....O___")[e] if i != 7 else "O___O___O_O_O_O_", 64 + 2 * i, 62, 79, n=3, gate=.7)
        dr("kt", b, K=("O.......o.O.....", "O.....o...O.....")[e], SS="....O.......O..-" if i < 6 else "....O.......O...", H="x.-.x.-.x.-.x.-.", v=.74 + .03 * i) if i < 7 else dr("kt", b, K="O...O...O...O...", S="o.o.o.o.o.o.o.oo", H="x...x...x...x...", v=.92)
        bass(b, ("r-----r-r---5-r-", "r-----r-r-..R-i-")[e], 84 + i); k.strum if 0 else None
        F = k.shape(k.cs(b)[0]); fr = gC.fr(F); K_ = sorted(fr, reverse=True)
        for a, c in ((0, 0), (1.5, 2), (2, 3), (2.5, 1), (3.5, 3)) if e == 0 else ((.5, 2), (1, 3), (2, 1), (3, 2), (3.5, 4)): st = K_[min(c, len(K_) - 1)]; gC.note(b * 4 + a, min(2.0, 4 - a), st, fr[st], 78 + i)
# ============ 6. 楽譜（「ゆっくり 弾く」で、本当に3連の、ゆっくりした刻みになる） ============
if ON("楽譜"):
    b0 = AT["楽譜"]
    for i in range(9):
        b = b0 + i; e = i % 2; ped(b)
        LHAND(b, ("1,1+ . . 5+ . . 1++ .", "1,1+ . . 5+ . 3+ 5+ .")[e] if i not in (5, 6) else ("1,1+ . 5+ 1++" if i == 5 else "1,1+ 5+ 1++ 3++ 1++ 5+"), 80 + i, lo=29)
        if i < 5: dr("kt", b, K=("O.....O.........", "O.........O.O...")[e], S="........O.......", T4=("..x.x.....x.x.x.", "..x.x.x.....x...")[e], v=.80 + .02 * i)
        if i == 5: dr("kt", b, K="O...............", S="........O.......", v=.86); dr("kt", b, T2="......x.x.x.", v=.8)
        if i == 6: dr("kt", b, T3="x.x.x.x.x.x.", K="O.....O.....", v=.86)
        if i == 7: dr("kt", b, K="O...O...O...O...", S="o.o.o.o.O.O.O.O.", v=.95)
        if i == 8: dr("kt", b, K="O...O...O.O.O...", S="oooooooooooooO..", v=1.02)
        bass(b, ("r-----r---------", "r---------r-5-i-")[e] if i < 5 else "r-------r-5-R---" if i == 5 else "r-------5-------" if i == 6 else "r-r-r-r-r-r-r-r-" if i == 7 else "r-r-r-r-r-r-r-..", 90 + i); sub(b, "r---------------" if i < 8 else "r-------------..", 78)
    seq(gS, b0, ("D.....D.....D...", "D.....D.D.....D.", "D.....D.....D...", "D.....D.D.....D.", "D.....D.....D...", "D...............", "D...............", "D.D.D.D.D.D.D.D.", "D.D.D.D.D.D.D.--"), 88, SH); seq(gW, b0 + 7, ("D...............", "D.......D.....--"), 100); seq(gX, b0 + 7, ("D...............", "D.......D.....--"), 96, SH, strings=(4, 3, 2))
    RHAND(b0 + 1, "r:3.5 A5:.5", 72); RHAND(b0 + 3, "r:3 B4:.5 D5:.5", 74); RHAND(b0 + 6, "F5:2t A5:2t C6:2t D6:2t C6:2t A5:2t", 84); RHAND(b0 + 7, "G5,C6:.5 r:.5 G5,C6:.5 r:.5 G5,C6:.5 r:.5 G5,C6:.5 r:.5", 86); RHAND(b0 + 8, "E5,G5,C6:3.4 r:.6", 94)
# ============ 7. サビ（前半は、部屋の中のバンド。「天井が ほどけて」から、電子の音が入って、外の世界になる。さいごの3小節は、数える） ============
KC = ("O...O.....O.O...", "O.....O.O...O...", "O...O.....O...O.", "O.....O...O.O...") ; SC_ = ("....O.......O...", "....O..-....O...", "....O.......O..-", "....O..-....O...")
WC = ("D.....D...D.....", "D.....D.D.....N.", "......D...D...D.", "D.....D...D.D...")
SMC = ("D...D.U.D.U.D.U.", "D...D.U.D.D...N.", "....D.U.D.U.D.U.", "D...D.U.D.D.D.D.")
BC = ("r-----r-R-r-5-r-", "r-r-R---..r-5-i-", "r-----r-r-R-5-3-", "r-r-..r-R-rr5-i-")
LC = ("b,b+ . 5+ 1+ . 5+ 1+ 5+", "b,b+ . 5+ . 1+ 5+ . 1+")
RS = {1: "r:3 G5,C6:.5 E6:.5", 3: "r:2.5 A5:.5 C6:.5 F#6:.5", 6: "r:1.5 A5:.5 r:2", 9: "r:3 G5,C6:.5 E6:.5"}      # 右手: 歌がのびている間に、上へ返す
def refrain(n, dream=True, hard=1.0, tr=0):
    b0 = AT[n]; D3 = ("O.......O.......O...", None)
    for i in range(12):
        b = b0 + i; e = i % 4; two = i >= 8; ped(b); LHAND(b, LC[e % 2], 86, lo=29)
        if i == 7: dr("kt", b, K="O...O.....O.....", S="....O...o.O.oooo", RD="O.x.O.x.O.......", v=hard)
        else: dr("kt", b, K=KC[e], S=SC_[e], v=hard); dr("kt", b, v=.9 * hard, RD=("O.x.O.x.O.x.O.x.", "O.x.O.x.O.x.O.xx")[i % 2] if not two else "O...O.x.O...O.x.")
        bass(b, BC[e], 102); sub(b, "r-------r-------", 86)
        ch("pr", b, ("..O_..O_....O_..", "..O_..O_..O_....")[e % 2], 76, 60, 77, n=3, gate=.7) if i not in RS else RHAND(b, RS[i], 84)
        if i >= 4 and dream: octv("oj", b, OV[i % 4], 62)
        if i >= 4 and dream: ch("cho", b, "O_______________" if len(k.cs(b)) == 1 else "O_______O_______", 74, 58, 75, gate=1.0)
    seq(gW, b0, [WC[i % 4] for i in range(12)], 106); seq(gX, b0, [WC[i % 4] for i in range(12)], 102, SH, strings=(4, 3, 2)); seq(gS, b0, [SMC[i % 4] for i in range(12)], 92, SH)
    if dream: wm(b0 + 4, 0, 3.6, 1.0); wm(b0 + 6, 0, 3.6, .9); wm(b0 + 9, 0, 3.6, .9)
    for q, c in ((0, "C1"), (4, "C2"), (8, "C1")): s.hit("kt", (b0 + q) * 4, c, 114 if q == 0 else 102)
    # あと三小節: 頭の一撃が 3回 → 2回 → 1回。右手は下り、左手は上る
    c0 = b0 + 12; [ped(c0 + i) for i in range(3)]
    for i, (Kp, Wp) in enumerate((("O...O...O.......", "D...D...D......."), ("O...O...........", "D...D..........."), ("O...............", "D..............."))):
        b = c0 + i; dr("kt", b, K=Kp, S=Kp, v=hard); s.hit("kt", b * 4, ("C1", "C2", "C1")[i], 110); [seq(g, b, (Wp,), v_, sh_, strings=st_) for g, v_, sh_, st_ in ((gW, 110, PW, None), (gX, 106, SH, (4, 3, 2)), (gS, 96, SH, None))]
        bass(b, ("r---r---r-------", "r---r-----------", "r---------------")[i], 106); sub(b, "r---------------", 88); ch("cho", b, "O_______________", 78, 58, 75, gate=1.0)
    dr("kt", c0 + 1, S="........o.o.o.o.", v=.8 * hard); dr("kt", c0 + 2, S="....ooooooooOOOO", v=.92 * hard)
    RHAND(c0, "D6:1 Bb5:1 G5:1 F5:.5 D5:.5", 88, True); RHAND(c0 + 1, "Db6:1 Bb5:1 G5:1 F5:.5 Db5:.5", 90, True); RHAND(c0 + 2, "C6:1 A5:1 G5:1 F5:.5 C5:.5", 92, True)
    for i, x in enumerate(("G2:1 Bb2:1 D3:1 F3:1", "Bb2:1 Db3:1 F3:1 G3:1", "C3:1 F3:1 A3:1 C4:1")):
        q = (c0 + i) * 4.0
        for w in x.split(): n_, d_2 = w.split(":"); s.add("pl", q, float(d_2), n2m(n_), 90 + 2 * i); s.add("pl", q, float(d_2), n2m(n_) - 12, 86 + 2 * i); q += float(d_2)
def touch(n, wrong=False, v=74): b = AT[n]; s.add("pl", b * 4, 3.6, n2m("E4") if not wrong else n2m("F#4"), v); s.add("pr", b * 4 + (0 if not wrong else .02), 3.6, n2m("F4"), v); PEDAL.append((b * 4 - .2, b * 4 + 3.7))      # ミとファ（となりどうしの音）。バンドは、いない
if ON("サビ1"): refrain("サビ1")
if ON("ふれる1"): touch("ふれる1"); [k.cut(st, AT["ふれる1"] * 4 - .02, FIN("ふれる1")) for st in s.P if st not in ("pl", "pr", "kt")]
# ============ 8. 間奏（前奏の旋律を、ギターとピアノで） ============
if ON("間奏"):
    b0 = AT["間奏"]
    for i in range(4):
        b = b0 + i; e = i % 4; ped(b); LHAND(b, LC[e % 2], 84, lo=29); RHAND(b, RIFF[i], 90, True); dr("kt", b, K=KA[e], S=SA[e] if i < 3 else "....O...o.O.OOOO"); dr("kt", b, v=.88, RD="O.x.O.x.O.x.O.x." if i < 3 else "O.x.O.x.O......."); bass(b, BA[e], 100); sub(b, "r-------r-------", 82)
    seq(gW, b0, WA, 104); seq(gX, b0, WA, 100, SH, strings=(4, 3, 2)); seq(gS, b0, SM, 90, SH); s.hit("kt", b0 * 4, "C1", 114); [octg(gO, b0 + i, RIFF[i], 94, -12) for i in range(4)]
# ============ 新しい音をステムにする ============
def futa(open_=True, seed=0):
    """ピアノのふた: 木が当たる「ことん」と、弦がかすかに鳴る余韻"""
    n = U.n_(1.6); u = U.u_(n); o = np.zeros((n, 2), np.float32); R = np.random.default_rng(seed + 5)
    for t, f, g in (((0, 210, .5), (.13, 150, .8)) if open_ else ((0, 120, 1.0), (.055, 240, .35))):
        m = U.n_(.22); w = U.u_(m); y = np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.exp(-w / .006))) / SR) * np.exp(-w / .035) + .35 * np.sin(2 * np.pi * f * 2.7 * w) * np.exp(-w / .018); x = U.eq(U.nz(.23, seed + 9)[:m], U.hp(300), U.lp(2600)) * np.exp(-w / .012)[:, None].astype(np.float32); U.put(o, t, (U.S2(y.astype(np.float32)) * .8 + x * .9) * g)
    r_ = sum(np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * u + R.random() * 6) * a for m, a in ((41, 1), (53, .7), (60, .5), (65, .4), (72, .22), (77, .15))) * np.exp(-u / .55) * np.minimum(1, u / .05); return o + U.S2(r_.astype(np.float32)) * (.02 if open_ else .035)
def custom(only=()):
    N = int(s.dur * SR); W = lambda n: not only or n in only; sv = lambda n, o: sf.write(s.path(n), (o * (.9 / max(1e-6, float(np.abs(o).max())))).astype(np.float32), SR, subtype="PCM_24"); T_ = lambda q: s.sec(q)
    if W("lib"):
        o = np.zeros((N, 2), np.float32)
        for j, (n, q, g, p) in enumerate(CU["lib"]): U.put(o, T_(q) - (.19 if n == "page" else 0), dict(page=lambda: U.page(j), futa=lambda: futa(True), tojiru=lambda: futa(False))[n](), g, p)
        sv("lib", o)
    if W("wm") and CU["wm"]:
        o = np.zeros((N, 2), np.float32)
        for j, (q, L, c, v, rs) in enumerate(CU["wm"]): U.put(o, T_(q), U.floatch(c, L * s.b, rs, .13, 3600, .03, .16, j), v)
        sv("wm", o)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if KIND[n] == "chorus": return ("!" if L >= .95 or x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 7 else "") + ("~" if L >= 1.9 else "")
    if n.startswith("ふれる"): return "?" + ("~" if L >= 1.9 else "")
    return ("?" if L <= .5 and not x["head"] and q % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .9 else "") + ("~" if L >= 1.9 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("maj7", "maj9")) and x == split_(k.at(b))[0] and d >= .45)] or pcs(k.at(b))
CN = [e for e in NOTES if KIND[k.where(e[0])[0]] == "chorus" or (e[3] == "お" and e[0] % 4 == 3.5)]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VO = "clear"
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, (AT[n] + a) * 4 - .1, (AT[n] + z_) * 4) for n in ("サビ1",) if ON(n) for a, z_ in ((0, 2), (4, 6), (8, 10), (12, 15))), []))
CL = dict(sCons=1.5, zCons=1.0, consMain=1, burst=1.1, rCons=.9)
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({n: v for n, v in {"椅子": (-.28, -.16), "五時": (-.16, .02), "楽譜": (-.06, .22), "サビ1": (.24, .36), "ふれる1": (-.36, -.36)}.items() if ON(n)})
    if W("voc"): VX.sing("voc", NOTES, VO, tune, {"verse": 9, "pre": 11, "chorus": 15, "bridge": 10}, DY, more=dict(human=.18, hCons=1.8) | CL)
    if W("dbl1"): VX.sing("dbl1", CN, VO, tune, {"chorus": 10}, [], human=.4, more=SV_(.2, .985) | CL)
    if W("dbl2"): VX.sing("dbl2", CN, VO, tune, {"chorus": 10}, [], human=.4, more=SV_(.2, 1.02) | CL)
    if W("voc2") and VX.N["voc2"]: VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 9}, [], human=.3, more=SV_(.45, .97) | CL)
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"ふた": -22, "ふたり": -17, "前奏": -11.4, "椅子": -17, "五時": -14.6, "楽譜": -12.8, "サビ1": -10.6, "ふれる1": -20, "間奏": -11.2}
KTGT = [-4, 0, -2, -3, -3.4, -4.4, -6.2, -8.6, -13]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs", "sub"); LEADS = {"前奏": ["pr"], "間奏": ["pr"], "*": []}; SKIP = ("mel",); FADE = 1.6; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テト。放課後の音楽室の、最後の連弾）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {"kt": d(lv=-19.5, tr=(2, 0), peak=17, rm=-24, pl=-27, hl=-33), "bs": d(lv=-19.5, eq=[H(45), ("pk", 800, -1.5, .8), ("pk", 2600, -2, .9), ("lpf", 6500)], comp=(-3, 3, 8, 90), w=.6, lo=150, duck=1.5), "sub": d(lv=-24, eq=[H(25), ("lpf", 700)], duck=2),
        "pl": d(lv=-21, eq=[H(45), ("pk", 300, -1.5, 1), ("pk", 2600, 1, .9)], w=.7, pan=-.45, rm=-20, pl=-22, hl=-25, au={"サビ1": -1.5}, **vk(2100, 2)), "pr": d(lv=-20, eq=[H(150), ("pk", 3200, 1, .9), ("hs", 8000, 1)], w=.7, pan=.45, rm=-20, pl=-19, hl=-22, au={"サビ1": -1.5}, **vk(2500, 4)),
        "wl": d(lv=-21, eq=[H(90), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=-.88, rm=-24, pl=-26, **vk(2500, 4)), "wr": d(lv=-21, eq=[H(110), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=.88, rm=-24, pl=-26, **vk(2500, 4)),
        "sm": d(lv=-23.5, eq=[H(160), ("pk", 420, -1.5, 1)], pan=-.5, rm=-22, pl=-24, **vk(2500, 3)), "cr": d(lv=-22.5, eq=[H(140), ("pk", 420, -1.5, 1)], pan=.35, rm=-21, pl=-19, hl=-25, **vk(2400, 2)), "cho": d(lv=-25, eq=[H(220), ("pk", 400, -2, 1)], w=1.2, pl=-18, hl=-20, **vk(2000, 3)),
        "wm": d(lv=-23, eq=[H(220), ("pk", 400, -1.5, 1)], w=1.2, duck=1, pl=-16, hl=-17, **vk(2300, 4)), "oj": d(lv=-25, eq=[H(300), ("pk", 3400, -1.5, 1), ("hs", 9000, -2)], w=1.1, pan=-.15, duck=.8, pl=-15, hl=-18, **vk(2500, 4)), "ol": d(lv=-22, eq=[H(160), ("pk", 420, -1.5, 1), ("hs", 7000, -1)], comp=(-3, 3, 6, 80), pan=.3, rm=-22, pl=-17, hl=-20), "hm": d(lv=-25, eq=[H(250)], pan=.1, pl=-14, hl=-13), "lib": d(lv=-24, rm=-16, pl=-18), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18)
    return C
VOX = dict(vx=VX, main="voc", space=4.5, duo=[("dbl1", -10, -.85, .2), ("dbl2", -10, .85, .2)], hold=2.0, bright=0, air=-15.5, back=[("voc2", 7.5, .75)], target={"*": 2.0, "椅子": 3.4, "五時": 3.0, "楽譜": 2.6, "サビ1": 2.8, "ふれる1": 8}, plate={"*": -17, "椅子": -18, "ふれる1": -11}, hall={"*": -23, "椅子": -21, "ふれる1": -12})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "fx": custom(sys.argv[2:]); sys.exit()
songrun.main(globals())
