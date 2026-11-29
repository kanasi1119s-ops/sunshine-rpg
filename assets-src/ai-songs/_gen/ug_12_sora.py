# UG 12「空を泳ぐ」（仮）Swimming the Sky — 重音テト（クリア）のボカロ。Kawaii future bass。4分の4・170・ホ長調。195小節・約4分35秒。
#
# 2026-11-29 人間「kawaiifutureベースでギター39を入れて、コンセプト、スカイダイビング。テンポ170。ヘリの音も入れて」→ 歌入りかを聞いて「ボカロ曲（歌入り）」。
# 形: くじ（tools/vt3/form_dice.py --skeleton 1170 270 170 --min-chorus 3 --not-start ドラムだけ --not-start ベースだけ --not-groove tresillo/funk16/twobeat/pogo）。
#   始まり＝最後のサビの旋律を別の楽器で先に聞かせる（→ ヘリの中で、こもったギターがパラシュートの旋律を弾く前奏）／終わり＝始まりと同じ音にもどって終わる。
#   リズム＝まっすぐ4つ打ち（主）・ブレイクビート（静かな場面）。
# 物語: 初めてのスカイダイビング。ヘリで上空へ → ドアの前で足がすくむ → 「3・2・1」→ 自由落下（落ちているんじゃない）→ パラシュートが開いて世界がゆっくりになる
#   → 着地して見上げると、ヘリが遠ざかる。
# 前奏の中身（物語から作る）: すぐそばのヘリのローター → ヘッドセットごしのような、こもったギター39がパラシュートの旋律（サビ半）を先に弾く → ドアのすき間の風 → ドアが開く。
# この曲だけのもの: ヘリと風の音（kawaiiFx に新しく作った A#6 ヘリ・B6 遠くのヘリ・C7 風。音の高さは動かさない）。パラシュートが開く所で、4つ打ちから急に半分の速さになる。
#   自由落下のサビで Cmaj7 → Dmaj7（半音下の明るい和音へ外れる）。
# 音: ギター39（v4 から R の和音だけ。人間「ギターの音和音だけでいいかなー」。v3 までは R・ソロの2本。crystal・コーラスなし。L も入れると点が 0.4〜0.6 下がったので、L は使わない（v2））／ガラスのピアノ surgeKeysAliasGlassPiano2／明るいパッド surgePadBright／スーパーソウ kfbSupersaw（刻み）／
#   プラックのかけ上がり surgeNicePluck／ベース surgeBassPop＋kfbSub／ドラム crocell-punch／効果音 kawaiiFx。鳴りはじめの音の高さは測った（動かない）。
# 歌詞: 曲名の言葉（空を泳ぐ）はそのまま歌わない。
from vocalo_lib import *
import gtr2_lib as G2
from groove_lib import Groove
import re as _re, os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("48", "sora", "空を泳ぐ（仮）", "Swimming the Sky", 170, 4, "E", "major", "カワイイ・フューチャーベース（ボカロ）")
S.kit = "crocell-punch"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key("E", "major")
CH = ["Amaj9", "Bsus4", "G#m7", "C#m9", "Cmaj7", "Dmaj7", "Esus4", "E"]            # IV → V → iii → vi ／ bVI → bVII → I（半音下の明るい和音へ外れて、浮く）
BB = ["C#m9", "Bsus4", "Amaj9", "G#m7"] * 2
NW = ["F#m9", "G#m7", "Amaj9", "B", "C#m9", "Bsus4", "Amaj9", "B"]
QQ = ["Amaj9", "Am6", "Emaj9", "Emaj9"]
UP = ["F#m9", "G#m7", "Amaj9", "Bsus4"]
SC = []


def scene(name, n, kind, chs):
    assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)


scene("前奏", 8, "intro", ["E", "E"] + CH[:6])
scene("機内", 8, "verse", BB)
scene("雲の海", 8, "chorus", CH)                                     # サビ（半分の速さ）
scene("ドア", 8, "pre", UP * 2)                                      # にせの立ち上げ: ドアの前でためらう
scene("合図", 6, "verse", ["Emaj9", "Amaj9", "Bsus4"] * 2)
scene("カウント", 4, "pre", ["Amaj9", "Bsus4", "C#m9", "C#m9"])
scene("息", 4, "pre", UP)                                            # にせの立ち上げ: 息を止める → 無音
scene("飛ぶ", 8, "bridge", NW)                                       # 新しい場面: 飛び出した瞬間（ドラムなし）
scene("サビ1", 8, "chorus", CH)
scene("雲の中", 4, "bridge", QQ)
scene("フック", 8, "break", CH)
scene("サビ2", 10, "chorus", CH + ["Esus4", "E"])
scene("ためらい", 6, "pre", UP + ["F#m9", "Bsus4"])
scene("高度計", 8, "verse", BB)
scene("静か", 12, "bridge", QQ * 3)
scene("サビ3", 12, "chorus", CH + CH[4:])
scene("立ち上げ", 8, "pre", ["F#m9", "G#m7", "Amaj9", "B"] * 2)
scene("落下", 16, "verse", NW * 2)
scene("ドロップ", 10, "drop", ["C#m9", "Amaj9", "Emaj9", "Bsus4"] * 2 + ["Cmaj7", "Dmaj7"])
scene("パラシュート", 8, "chorus", CH)                               # サビ（半分の速さ）
scene("ゆらゆら", 16, "bridge", NW * 2)
scene("着地", 15, "outro", BB + ["Amaj9", "Bsus4", "Amaj9", "Bsus4", "G#m7", "C#m9", "E"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

D = S.drumkit(); LY = Lyrics(S); N = lambda m: nm(m); FXH = {}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, **k}
GL = [S.track(f"Lギター{i + 1}弦め", "guitar", **C39(0.12, -0.55, gainDb=-4)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "guitar", **C39(0.115, 0.55, gainDb=-4)) for i in range(6)]
GS = [S.track(f"ソロのギター{i + 1}弦め", "guitar", **C39(0.22, 0.1, reverb=0.2)) for i in range(6)]
SL, SR, LS = G2.Strummer(GL, S, 41), G2.Strummer(GR, S, 62), G2.Strummer(GS, S, 13); SL.gap = SR.gap = 0.0
GH = S.track("ヘッドセットごしのピアノ（前奏と終わり）", "keys", patch="surgeKeysAliasGlassPiano2", volume=0.12, pan=-0.1, reverb=0.3, fx=[LP(1600)])   # v4: ギターは和音だけにしたので、旋律はピアノに
KEY = [S.track(f"ガラスのピアノ{i + 1}", "keys", patch="surgeKeysAliasGlassPiano2", volume=0.055, pan=(-0.2, 0, 0.2, 0.1)[i], reverb=0.22, fx=[LP(6500)]) for i in range(4)]
PAD = [S.track(f"明るいパッド{i + 1}", "pad", patch="surgePadBright", volume=0.05, pan=(-0.3, 0.3, 0)[i], reverb=0.35, fx=[LP(5000)]) for i in range(3)]
SAW = [S.track(f"スーパーソウの刻み{i + 1}", "lead", patch="kfbSupersaw", volume=0.05, pan=(0, 0.3, -0.3, 0.15)[i], reverb=0.2, duck=0.3, fx=rack_supersaw(lp=4500, wide=0.4)) for i in range(4)]
ARP = S.track("プラックのかけ上がり", "lead", patch="surgeNicePluck", volume=0.06, pan=0.2, reverb=0.25, fx=[LP(5500), {"type": "pingpong", "beats": 0.75, "mix": 0.2, "feedback": 0.3}])
BASS = S.track("ベース（ポップ）", "bass", patch="surgeBassPop", volume=0.16, pan=0, duck=0.1, fx=[LP(2500)])
SUB = S.track("ベース（低い正弦波）", "bass", patch="kfbSub", volume=0.12, pan=0, gainDb=-5)
FX = lambda name, v, pn=0.0, rv=0.2, fx=None: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False, **({"fx": fx} if fx else {}))
HELI, WIND = FX("ヘリの音", 0.09, -0.1, 0.1), FX("風の音", 0.045, 0.0, 0.15)
FXT = FX("効果音（上がる音・下がる音・逆回し・当たる音・きらめき・低く落ちる音）", 0.06, 0.1, 0.3)
FXK = {"riser": "F#4", "down": "G4", "rev": "G#4", "impact": "G5", "kira": "D4", "subdrop": "G#5"}
def fxh(b, at, name, L): FXH.setdefault(b, []).append((at, name, min(L, 4 - at)))
def heli(b, far=False, beats=4): HELI.bar(b, f"{'B6' if far else 'A#6'}:{beats:g}" + ("" if beats >= 4 else f" R:{4 - beats:g}"))
def wind(b, beats=4, at=0): WIND.bar(b, (f"R:{at:g} " if at else "") + f"C7:{beats:g}" + (f" R:{4 - at - beats:g}" if 4 - at - beats > 1e-6 else ""))


def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); root, rest = m[1], m[2]
    return root + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")


def bass(b, pat="r---------------"):
    ch = S.chords[b]; r = low(ch, "E1"); root, third, fifth, sev, _ = G2.chord_info(simple(ch)); t3 = ((third - root) % 12) if third is not None else 7
    off = {"r": 0, "3": t3, "5": 7, "7": 10, "R": 12}; o1, o2 = [], []; i = 0
    while i < 16:
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        if pat[i] == ".": o1.append(f"R:{L * 0.25:g}"); o2.append(f"R:{L * 0.25:g}")
        else: o1.append(f"{N(r + off[pat[i]] + 12)}:{L * 0.25:g}"); o2.append(f"{N(r + off[pat[i]])}:{L * 0.25:g}")
        i += L
    BASS.bar(b, " ".join(o1)); SUB.bar(b, " ".join(o2))


def _ch(tracks, b, pat, center, n, short=None):
    v = sorted(voice(S.chords[b], center, n))
    for j in range(n):
        out = []; i = 0
        while i < 16:
            L = 1
            while i + L < 16 and pat[i + L] == "-": L += 1
            if pat[i] == ".": out.append(f"R:{L * 0.25:g}")
            else:
                d = L * 0.25 if short is None else min(L * 0.25, short)
                out.append(f"{N(v[j])}:{d:g}")
                if L * 0.25 - d > 1e-6: out.append(f"R:{L * 0.25 - d:g}")
            i += L
        tracks[j].bar(b, " ".join(out))


def keys(b, pat="x-------x-------", center=66): _ch(KEY, b, pat, center, 4)
def pad(b, center=66): _ch(PAD, b, "x---------------", center, 3)
def saw(b, pat, center=68): _ch(SAW, b, pat, center, 4, short=0.5)


def arp(b, k=0):
    t = sorted(voice(S.chords[b], 76, 4)); u = t + [t[0] + 12, t[1] + 12]
    o = ([0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3], [0, 2, 1, 3, 2, 4, 3, 5, 4, 3, 2, 1, -1, -1, -1, -1], [0, 1, 2, 3, -1, -1, 2, 3, 4, 5, -1, -1, 4, 3, 2, 1])[k % 3]
    ARP.bar(b, " ".join("R:0.25" if x < 0 else f"{N(u[x])}:0.25" for x in o))


TR = [None]; TL = [None]
_ss = sorted(G2.patterns("弾き語り風"), key=lambda p: (abs(p["テンポ"] - 170), -p["打数"]))
PGL, PGR = [p["id"] for p in _ss[0:4:2]], [p["id"] for p in _ss[1:5:2]]
PSOFT = [p["id"] for p in sorted(G2.patterns("弾き語り風"), key=lambda p: (p["打数"], abs(p["テンポ"] - 170)))[:2]]   # 打つ数の少ない型（静かな場面）
GARP = ("0---1---2---1---", "0---2---1---2---", "0-1-2---1---2---", "2---1---0---1---")


def strum(b, i, right=True, left=True):
    """L と R を同時に重ねると点が下がった（v1 6.94 → L か R を外すと 7.4〜7.6）。L と R は小節ごとに交代する（かけ合い）"""
    c = simple(S.chords[b])
    if left:                                                                         # L は低い弦の形をやめ、R より少し低い3和音（低い弦はベースとぶつかって、こもった）
        TL[0] = G2.triad(c, TL[0], top_lo=59, top_hi=66, groups=((1, 2, 3), (2, 3, 4))); G2.play(SL, b, PGL[(i // 2) % 2], TL[0], half=i % 2, human=0.6, single=False)
    if right: TR[0] = G2.triad(c, TR[0], top_lo=64, top_hi=71, groups=((2, 3, 4), (3, 4, 5))); G2.play(SR, b, PGR[(i // 2) % 2], TR[0], half=i % 2, human=0.6, single=False)


def garp(b, i):
    """v4（人間「ギターの音和音だけでいいかなー」）: 分散和音（1音ずつ）をやめ、打つ数の少ないゆったりしたかき鳴らし（和音）にした"""
    c = simple(S.chords[b]); TR[0] = G2.triad(c, TR[0], top_lo=64, top_hi=71, groups=((2, 3, 4), (3, 4, 5)))
    G2.play(SR, b, PSOFT[i % len(PSOFT)], TR[0], half=0, human=0.6, single=False)


def fill(b, kind):
    if kind == 0: fill_cresc(D, b, 2, True)
    elif kind == 1: fill_cresc(D, b, 1, False)
    elif kind == 2: D.S[b] = D.S[b][:8] + "X.X..X.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25 A3:0.25! F3:0.5!")
    elif kind == 3: D.S[b] = D.S[b][:12] + "x.xX"; D.H[b] = D.H[b][:12] + "...."


GM = Groove("four"); GQ = Groove("break")
NO = "." * 16
SOLO_PH = [p["id"] for p in sorted(G2.phrases(offbeat16=6, min_single=6), key=lambda p: (abs(p["テンポ"] - 170), p["id"]))[:6]]
_last = [None]
def solo(b, i):
    if i % 2 == 0 and b + 1 < S.nb:
        _last[0] = G2.play_phrase(LS, b, SOLO_PH[(i // 2) % len(SOLO_PH)], [simple(S.chords[b]), simple(S.chords[b + 1])], {8, 10, 0, 1, 3, 5, 7}, start=_last[0], lo=59, hi=82)


# v5（人間「ドラムプログレッシブでもいいかも」）: 盛り上がる場面（サビ・フック・落下・ドロップ）のドラムをプログレ風にする。
#   気に入られたプログレの譜面（drum-refs/prog100-naked.json）の要素: 3・3・2 のキックとライドのベル、5つずつのかたまり、リニアのフィル、3連16分のタム下り。
#   ふつうの場面（機内・合図・静か など）は今までどおりシンプルに（全部に当てはめると「ぐじゃぐじゃ」になる）
PK = ("X..X..X..X..X.X.", "X.....X...X..X..", "X..X..X...X.X...", "X..X..X.........")
PS = ("....X.......X...", "....X..o.o..X...", "....X.......X.o.", "....X.......X...")
RIDE = ("F2:0.5! D2:0.5 D2:0.5 F2:0.5! D2:0.5 D2:0.5 F2:0.5! D2:0.5", "F2:0.5! D2:0.5 D2:0.5 F2:0.5! D2:0.5 D2:0.5 F2:0.5! D2:0.5")
H5 = "X....X....X....X"                                                            # 5つずつのかたまり（4拍子の上に5）


def bass_k(kp):
    """キックの位置に合わせたベース（キックで根音、3回めごとに5度）"""
    out = []; n = 0
    for j, c in enumerate(kp):
        if c in "Xx": out.append("5" if n % 3 == 2 else "r"); n += 1
        else: out.append("-" if out else ".")
    return "".join(out)


def prog(b, i, five=False):
    k = i % 4; kp, sp = PK[k], PS[k]
    if k == 3:                                                                     # 4小節め: 後半2拍はリニアのフィル（キック・スネア・タムを1打ずつ）
        kp = "X..X..X.X..X..X."; sp = "....X....X..X..X"
        D.tom(b, "R:2.5 A3:0.25 R:0.5 F3:0.25 R:0.5") if i % 8 != 7 else D.tom(b, "R:3 A3:0.1667 A3:0.1667 F3:0.1667 F3:0.1667 D3:0.1667 A2:0.1665!")
        if i % 8 == 7: kp = kp[:12] + "...."; sp = sp[:12] + "...."                  # 8小節め: 最後の1拍は3連16分のタム下り
    D.set(b, kp, sp, H5 if five else (NO if k != 2 else "X.x.X.x.X.x.X.x."))
    if not five and k != 2 and k != 3: D.R.bar(b, RIDE[k % 2])
    if i % 8 == 0: crash(D, b, "C2", 4)
    bass(b, bass_k(kp))


def full(b, i, gtr=True, stab=True):
    n_ = S.scene_of(b)[0]
    if n_ in ("サビ1", "サビ2", "サビ3", "フック", "落下", "ドロップ"): prog(b, i, five=n_ in ("ドロップ", "フック") and i % 2 == 1)
    else: GM.drums(D, b, i); bass(b, GM.B[i % 4])
    keys(b, GM.C[i % 4])
    if stab: saw(b, ("x..x..x...x..x..", "x..x..x...x.x...")[i % 2])
    if gtr: strum(b, i, right=True, left=False)


def half(b, i):
    D.set(b, "X.......X.......", "........X.......", "x...x...x...x...") if i % 4 != 3 else D.set(b, "X.......X.....X.", "........X...x.x.", "x...x...x...xxxx")
    bass(b, "r-------r-------"); pad(b, 66)
    if i % 2 == 0: strum(b, i, right=True, left=False)


def light(b, i): GQ.drums(D, b, i); bass(b, GQ.B[i % 4])


# ================= 旋律（1＝E。歌は oct=3 で 1＝E3。サビと半分の速さのサビは oct=4）=================
SH = ["R:2 5:1 6:1", "1':4", "R:2 5:1 3:1", "3:4", "R:2 5,:1 1:1", "6,:4", "R:2 1:1 2:1", "1:4"]                         # パラシュートの旋律（長くのばす）
CHO = ["R:0.5 3:0.5 5:0.5 6:0.5 1':1 7:0.5 6:0.5", "6:1 5:1 R:2", "R:0.5 3:0.5 3:0.5 5:0.5 7:1 6:0.5 5:0.5", "3:1 2:1 R:2",
       "R:0.5 5,:0.5 5,:0.5 1:0.5 b3:1 2:0.5 1:0.5", "b7,:1 6,:1 R:2", "R:0.5 5,:0.5 6,:0.5 1:0.5 2:1 1:0.5 7,:0.5", "1:1 5,:1 3:1 R:1"]
BM = ["R:1 3:0.5 1':0.5 7:0.5 6:0.5 5:1", "6:2 R:2", "R:1 3:0.5 1':0.5 2':0.5 1':0.5 7:1", "5:2 R:2",                           # B: 低い 3 から 6度上の 1' へ跳ぶ
      "R:1 3:0.5 1':0.5 3':0.5 2':0.5 1':1", "6:2 R:2", "R:1 6:0.5 1':0.5 3':1 2':1", "3':2 R:2"]
NWM = ["R:2 5:0.5 6:0.5 1':0.5 2':0.5", "3':1 2':0.5 7:0.5 R:2", "R:2 1':0.5 2':0.5 3':0.5 1':0.5", "2':1.5 7:0.5 R:2",            # 新: 小節のまん中から入る
       "R:2 5:0.5 6:0.5 1':0.5 3':0.5", "2':1 1':0.5 6:1.5 R:1", "R:2 6:0.5 1':0.5 3':0.5 2':0.5", "2':1.5 1':0.5 R:2"]
FLOAT = ["R:2.5 5:0.5 6:1", "7:4", "R:2.5 6:0.5 1':1", "2':4", "R:2.5 1':0.5 3':1", "2':4", "R:2.5 3':0.5 2':1", "7:4"]     # 休みから入ってのばす（ゆらゆら）
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
BAD = []


def put(name, lines, segs, oct=3, start=0):
    bars = S.sc(name)[start:start + len(lines)]; assert len(bars) == len(lines), (name, len(lines), len(bars))
    for x in lines: assert abs(sum(float(y.split(":")[1]) for y in x.split()) - 4) < 1e-6, (name, x)
    nn = sum(1 for x in " ".join(lines).split() if not x.startswith("R")); mm = sum(mora(t) for t in segs)
    if nn != mm: BAD.append((name, nn, mm, [mora(t) for t in segs]))
    ml = [x if x == "R:4" else KA.mel(x, oct=oct) for x in lines]
    for b, m in zip(bars, ml):
        if m != "R:4": V.bar(b, m)
    LY.flow(bars, ml, "/".join(segs), name)


CL = ["おちてるんじゃない", "くもをかきわけて", "かぜのまんなかで", "わたしはとりになる"]
put("機内", BM, ["へりのおとが", "むねをたたく", "まどのしたは", "しろいうみ"])
put("雲の海", SH, ["ひろい", "そらが", "いつか", "よぶよ"], oct=4)
put("合図", ["R:1 3:0.5 5:0.5 1':1 2':1", "1':0.5 7:0.5 6:1 R:2", "R:4", "R:1 3:0.5 5:0.5 1':0.5 3':0.5 2':1", "1':0.5 7:0.5 6:2 R:1", "R:4"],
    ["おやゆびたてて", "だいじょうぶだよと"])                                                                                  # 3小節の句
put("カウント", ["R:2 5:1 5:1", "6:1 6:1 R:2", "R:2 1':1 1':1", "3':1 2':1 1':2"], ["さん", "にい", "いち", "いくよ"])               # 休みから入ってのばす
put("飛ぶ", NWM, ["からだがかるい", "おとがきえた", "ひかりのなかへ", "てをひろげて"])
put("サビ1", CHO, CL, oct=4)
put("雲の中", ["R:1 3:0.5 1':0.5 7:1 6:1", "5:2 R:2", "R:1 3:1 5:1 1':1", "R:4"], ["くものなか", "まっしろ"])                     # 低い音から6度跳ぶ
put("サビ2", CHO + CHO[6:], CL + CL[3:], oct=4)
put("高度計", BM, ["あとすこしで", "とびだすそら", "ゆびさきから", "ふるえてる"])
put("静か", ["R:1 5:0.5 6:0.5 1':2", "1':4", "7:4", "R:4", "R:1 1':0.5 2':0.5 3':2", "2':4", "1':4", "R:4", "R:1 3':0.5 2':0.5 1':2", "1':4", "7:4", "R:4"],
    ["おとがない", "かぜだけが", "ささやいた"])                                                                                   # 4小節のばす長い句
put("サビ3", CHO + CHO[4:], CL + CL[2:], oct=4)
put("落下", NWM + NWM, ["かぜのおとだけ", "ひびいている", "せかいがひろい", "まるくひかる", "もうこわくない", "わらいだした", "このそらぜんぶ", "わたしのもの"])
put("パラシュート", SH, ["ひらく", "はなが", "ゆっくり", "ふわり"], oct=4)
put("ゆらゆら", FLOAT, ["ゆらり", "ゆれて", "かぜに", "まかせ"])
put("着地", BM + ["R:1 3:0.5 1':0.5 7:0.5 6:0.5 5:1", "6:2 R:2"], ["あしがついた", "くさのにおい", "みあげたそら", "まだあおい", "またとぼうね"])
assert not BAD, BAD


# ================= 伴奏 =================
def gh(b, line): GH.bar(b, KA.mel(line, oct=4))


for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if i == 0 and b > 0: SL.end(b); SR.end(b)                               # 場面の変わり目で、鳴りっぱなしの弦を止める
    if n == "着地" and i == 8: SL.end(b); SR.end(b)
    if n == "前奏":                                                       # ヘリの中: ローター → こもったギターがパラシュートの旋律 → 風 → ドアが開く
        if i % 2 == 0 and i < 6: heli(b, beats=8 if b + 1 < S.nb else 4)
        if i >= 2: gh(b, SH[i - 2]); pad(b, 64)
        if i >= 4: bass(b, "r---------------")
        if i == 6: heli(b, far=True, beats=8); wind(b, 2, 2)
        if i == 7: wind(b); fxh(b, 0, "riser", 4); D.set(b, NO, "........x.x.xxxx", NO)
    elif n == "機内":                                                     # 上昇するヘリの中: 遠くのローター、ブレイクビートを軽く、右のギターの分散和音
        light(b, i); garp(b, i); keys(b, "x---------------", 64)
        if i in (0, 2): heli(b, far=True, beats=8)
        if i == 0: fxh(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if last: fill(b, 1)
    elif n in ("雲の海", "パラシュート"):                                 # 半分の速さ: 長い音。パラシュートは当たる音で開く
        half(b, i); keys(b, "x---------------", 66)
        if i % 2 == 1: arp(b, i)
        if i == 0: fxh(b, 0, "impact" if n == "パラシュート" else "kira", 2); crash(D, b, "C2", 4)
        if n == "パラシュート" and i < 2: wind(b, 4)
        if last: fxh(b, 0, "riser", 4); fill(b, 0)
    elif n in ("ドア", "ためらい", "息"):                                 # にせの立ち上げ: 上がっていって、静かな場面へ落とす
        up = L - (2 if n != "息" else 1)
        if i < up:
            GM.drums(D, b, i, snare="....X.......X..." if i < up - 2 else ("x.x.x.x.x.x.x.x." if i < up - 1 else "xxxxxxxxxxxxxxxx")); bass(b, "r-r-r-r-r-r-r-r-"); saw(b, "x.x.x.x.x.x.x.x.")
            if i == 0: fxh(b, 0, "riser", 4 * min(up, 4) if up <= 1 else 4)
            if i % 2 == 1 and i > 0: fxh(b, 0, "riser", 4)
            if i == up - 1: wind(b, 4)
        else:                                                                # 落とす: 風とパッドだけ（足がすくむ／息を止める）
            pad(b, 64); wind(b, 4)
            if n == "息" and last: WIND.bar(b, "C7:1 R:3")                   # 飛び出す直前は、風も止まる（無音）
            if i == up: fxh(b, 0, "down", 4)
    elif n == "合図":
        light(b, i); garp(b, i); keys(b, "x-------x-------", 64)
        if last: fill(b, 3)
    elif n == "カウント":                                                 # 「さん・にい・いち」: ドラムなし。ギターを1回ずつ
        strum(b, 0, right=True, left=False) if i % 2 == 0 else None
        pad(b, 64)
        if last: fxh(b, 0, "riser", 4); wind(b, 4)
    elif n in ("飛ぶ", "ゆらゆら"):                                       # 飛び出した瞬間・ゆらゆら: ドラムなし（ゆらゆらは後半だけ軽く）。分散和音とパッド
        pad(b, 66); (garp(b, i) if not (n == "ゆらゆら" and i >= 8) else None); arp(b, i) if i % 2 == 1 else None
        if n == "飛ぶ" and i < 2: wind(b, 4)
        if n == "ゆらゆら" and i >= 8: light(b, i); strum(b, i, right=True, left=False)
        if i == 0: fxh(b, 0, "kira", 2)
        if last: fxh(b, 0, "riser", 4)
    elif n in ("サビ1", "サビ2", "サビ3"):                                # サビ: 4つ打ちで全員
        full(b, i)
        if i % 2 == 1: arp(b, i)
        if i % 4 == 0: crash(D, b, "C2", 4)
        if i == 0: fxh(b, 0, "impact", 2); fxh(b, 0.5, "kira", 1)
        if last: fill(b, 2); fxh(b, 2, "rev", 2)
    elif n == "雲の中":                                                   # 雲の中: 風とパッド、ガラスのピアノだけ
        pad(b, 66); keys(b, "x---------------", 66); bass(b, "r---------------")
        if i == 0: wind(b, 4)
        if last: fxh(b, 2, "rev", 2)
    elif n == "フック":                                                   # ギター39のソロ
        full(b, i); arp(b, i); pad(b, 66)                                  # v4: ギターのソロをやめ、かき鳴らしの和音とプラックのかけ上がり
        if i == 0: crash(D, b, "C2", 4); fxh(b, 0, "impact", 2)
        if last: fill(b, 0)
    elif n == "高度計":
        light(b, i); strum(b, i, right=True, left=False); keys(b, "x-------x-------", 64)
        if i == 0: crash(D, b, "C2", 4)
        if last: fill(b, 1); fxh(b, 0, "down", 4)
    elif n == "静か":                                                     # ドラムなし: パッド、ガラスのピアノ、風を小さく
        pad(b, 66); keys(b, "x-------........" if i % 2 == 0 else "x---------------", 64)
        if i % 4 == 0: bass(b, "r---------------")
        if i >= 8: garp(b, i)
        if last: fxh(b, 0, "riser", 4); fill(b, 0)
    elif n == "立ち上げ":                                                 # 立ち上げ: 4つ打ちのキックとスネアがつまっていく
        D.set(b, "X...X...X...X...", ("....X.......X...", "..X...X...X...X.", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx")[i // 2], "..x...x...x...x.")
        bass(b, "r-r-r-r-r-r-r-r-"); saw(b, "x.x.x.x.x.x.x.x." if i < 6 else "xxxxxxxxxxxxxxxx"); pad(b, 66)
        if i >= 6: wind(b, 4)
        if i % 4 == 0: fxh(b, 0, "riser", 4)
        if last: fxh(b, 3, "subdrop", 1)
    elif n == "落下":                                                     # 自由落下: 4つ打ちで全員、風を大きく
        full(b, i)
        if i < 2: wind(b, 4)
        if i % 2 == 1: arp(b, i)
        if i % 8 == 0: crash(D, b, "C2", 4)
        if i == 0: fxh(b, 0, "impact", 2)
        if i == 7: fill(b, 3)
        if last: fill(b, 0); fxh(b, 0, "riser", 4)
    elif n == "ドロップ":                                                 # いちばんの山: ギター39のソロとスーパーソウ、風
        full(b, i); arp(b, i)                                              # v4: ギターのソロをやめ、かき鳴らしの和音とプラックのかけ上がり
        if i == 0: fxh(b, 0, "subdrop", 4); crash(D, b, "C2", 4)
        if i == 4: crash(D, b, "C2", 4)
        if last: D.set(b, "X.......X.......", "........X.x.XXXX", NO); fxh(b, 0, "down", 4)
    elif n == "着地":                                                     # 着地 → 前奏と同じ、こもったギターと遠くのヘリにもどって終わる
        if i < 8: light(b, i); garp(b, i); keys(b, "x-------x-------", 64)
        elif i < 10: pad(b, 64); keys(b, "x---------------", 64); bass(b, "r---------------")
        else:
            pad(b, 64); gh(b, SH[i - 10] if i < 14 else "1:4")
            if i in (10, 12): heli(b, far=True, beats=8)
            if i == 14: heli(b, far=True)
        if i == 8: fxh(b, 0, "kira", 2)

for b, hits in FXH.items():
    out, t = [], 0.0
    for at, name, L_ in sorted(hits):
        if at < t - 1e-6: continue
        if at - t > 1e-6: out.append(f"R:{at - t:g}")
        out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
    if 4 - t > 1e-6: out.append(f"R:{4 - t:g}")
    if hits: FXT.bar(b, " ".join(out))
SL.end(S.nb); SR.end(S.nb); LS.end(S.nb)
S.fade_out = 0
S.desc = ("仮: 重音テトのカワイイ・フューチャーベース（170・ホ長調・約4分35秒）。初めてのスカイダイビング。ヘリの中 → ドアの前でためらう → 3・2・1 → 自由落下 → パラシュートが開く → 着地。"
          "ギター39（L・R・ソロ）、ヘリと風の音。前奏はヘリの中でこもったギターがパラシュートの旋律を先に弾き、最後は同じギターと遠くのヘリにもどって終わる。自作")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import *
path = sys.argv[1]
js = load(path); print("  ギターの強さ:", SL.velocity(js) + SR.velocity(js) + LS.velocity(js)); save(path, js)
final_gain(path, {"前奏": 1.5, "カウント": 1.5, "飛ぶ": 1.5, "静か": 1.0, "サビ3": 0.5, "ドロップ": 0.5})
if VOCAL:
    backing(path, 0.9)
    remark(path, S, std_mark(("chorus",)))
    remark(path, S, lambda x: x["mark"].replace("!", "").replace("?", ""))
    vocal_polish(path, S, {"intro": 8, "verse": 8, "pre": 12, "chorus": 16, "bridge": 6, "outro": 6, "break": 8, "drop": 8, "solo": 8}, scoop=0.06, slash=0.25, vib_min_beats=1.5, vib_start=0.45, auto=0.6, breaths=0.0)
    voice_by_scene(path, S, {}, default="clear")
    sing_ends(path, S, human=0.3)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path); drum_center(js); js["guitarWobble"] = False; GM.apply(js)
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = round(js["drumMix"]["kick"].get("level", 1.0) * 0.85, 4)   # v6 人間「バスドラの音100だとしたら95ぐらいに」→ v7「バスドラ85にしよう」
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]   # 歌の版: 歌をなぞる正弦波はパートごと外す
save(path, js)
