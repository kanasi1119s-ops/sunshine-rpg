# KP 05「花びらエスカレーター」（仮）Petal Escalator — 重音テト（キュート）のボカロ。K-POP × Kawaii future bass。4分の4・104・ロ長調（ときどきリディア）。124小節・約4分46秒。
# 2026-11-30 人間「ボカロ、k popを10曲…春夏秋冬で4種類…」→ 5曲め「春」。
# 形: くじ（form_dice.py --skeleton 3055 285 104）の骨組みのまま。始まり＝手びょうしと声の切れはし／終わり＝歌の最後の音で、後奏なしに終わる。
#   風（B 8・1小節の短い句）→ 駅前（静か12・5小節の句）→ A1（12・連打してから跳ぶ）→ 花びら（ドロップ10）→ 早口（8・1拍早く食う）→ ソロ1（8）→ 止まる（2）
#   → サビ1（12・高い音から下りる）→ ソロ2（6）→ のぼる（サビ別10・連打してから跳ぶ）→ サビ2（12・3小節の句）→ A2（8）→ 新（16・5小節の句 → 最後の音で終わる）
# 物語: 春の駅。エスカレーターで上へ行く途中、すれちがった人と目が合って、ほほえむ。名前も知らない声が耳に残る → 次の日も同じ時間に → 花びらを手のひらにのせて渡す「はじめまして」。
# のばす／切る: 3・3・2 で切る和音の刻み（tresillo）と、エスカレーターのように1小節ずつ上がっていく、のばす和音。
# この曲だけのもの: 上から舞い落ちる花びら（ベルの音が高い所から下へ、やまびこをつけて落ちていく）。サビ別は和音が1段ずつ上がる「エスカレーター」。
# 調: はじめはホ長調の予定だったが、テトの声の高さ（A3〜E5）に旋律を合わせるためロ長調にした。
# 歌詞: 曲名の言葉（花びらエスカレーター）はそのまま歌わない。
from kp10_lib import *
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("55", "haru", "花びらエスカレーター（仮）", "Petal Escalator", 104, 4, "B", "major", "K-POP × カワイイ・フューチャーベース（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.09"
KA = Key("B", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

CH = ["Emaj9", "F#6", "D#m7", "G#m9", "C#m9", "F#7sus4", "Bmaj9", "C#"]
AA = ["Bmaj7", "G#m9", "Emaj7", "F#6"]
SO = ["Emaj9", "F#6", "D#m7", "G#m9"]
scene("風", 8, "pre", ["Bmaj9", "C#", "G#m7", "Emaj7"] * 2)
scene("駅前", 12, "bridge", ["Emaj9", "D#m7", "C#m9", "Bmaj7"] * 3)
scene("A1", 12, "verse", AA * 3)
scene("花びら", 10, "drop", ["Bmaj9", "C#", "D#m7", "G#m9"] * 2 + ["Emaj9", "F#7sus4"])
scene("早口", 8, "verse", ["G#m9", "C#"] * 4)
scene("ソロ1", 8, "solo", SO * 2)
scene("止まる", 2, "break", ["F#7sus4", "F#7sus4"])
scene("サビ1", 12, "chorus", CH + ["Emaj9", "F#6", "Bmaj9", "Bmaj9"])
scene("ソロ2", 6, "solo", SO + ["Emaj9", "F#7sus4"])
scene("のぼる", 10, "chorus", ["Bmaj7", "C#m7", "D#m7", "Emaj7", "F#6", "G#m7", "Emaj9", "F#7sus4", "Bmaj9", "Bmaj9"])
scene("サビ2", 12, "chorus", CH + ["Emaj9", "F#6", "Bmaj9", "Bmaj9"])
scene("A2", 8, "verse", AA * 2)
scene("新", 16, "chorus", ["G#m9", "Emaj7", "Bmaj7", "C#"] * 4)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
SCL = {11, 1, 3, 4, 6, 8, 10}

D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
EPR = [S.track(f"FMエレピ（右手）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.05, pan=(0.12, 0.28, 0.2)[i], reverb=0.22, fx=[LP(6500)]) for i in range(3)]
EPL = S.track("FMエレピ（左手）", "keys", patch="surgeKeysFmEPiano135", volume=0.06, pan=-0.2, reverb=0.18, fx=[LP(3000)])
PET = S.track("花びら（舞い落ちるベル）", "lead", patch="surgeBell1", volume=0.05, pan=0.25, reverb=0.4, fx=[LP(7000), DL(0.75, 0.3, 0.45)])
TRS = [S.track(f"3・3・2で切る和音{i + 1}", "lead", patch="kfbSupersaw", volume=0.04, pan=(0, 0.35, -0.35)[i], reverb=0.2, duck=0.3, fx=rack_supersaw(lp=5200, wide=0.45)) for i in range(3)]
SWL = [S.track(f"のぼるふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.032, pan=-0.4 + 0.4 * i, reverb=0.3, fx=[LP(5200)]) for i in range(3)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.035, pan=(-0.3, 0.3, 0)[i], reverb=0.38, fx=[LP(6000)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.11, pan=0)
BAS = S.track("ベース（歩く線）", "bass", patch="surgeBassPop", volume=0.05, pan=0, fx=[LP(2200)])
FXT = lambda name, v, pn=0.0, rv=0.25: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.055, 0.1, 0.28), FXT("効果音の重ね2（きらめき・逆回し・グリッチ）", 0.045, -0.15, 0.35)])
CLAP = FXT("手びょうし・指パッチン", 0.05, -0.05, 0.22)
SHK = FXT("シェイカー", 0.03, 0.3, 0.12)
LIB = Library(seed=3055)
NO = "." * 16


def epr(b, pat, center=70): chord_tracks(S, EPR, b, pat, center)
def epl(b, pat):
    r = low_root(S.chords[b], 35); EPL.bar(b, grid(pat, lambda i: r + (7 if i % 8 >= 4 else 0)))
def trs(b, pat, center=69): chord_tracks(S, TRS, b, pat, center)
def swell(b, center=66): chord_tracks(S, SWL, b, "x---------------", center)
def pad(b, center=63, pat="x---------------"): chord_tracks(S, PAD, b, pat, center)
def sub(b, pat, octs=()):
    r = low_root(S.chords[b], 35); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def bas(b, pat, steps): walk(S, BAS, b, pat, steps, 35, SCL)
def petals(b, start=0, n=6, step=2):
    """花びら: 和音の音を高い所から下へ、8分（または16分）で落とす。最後の音はのばす"""
    t = sorted(voice(S.chords[b], 80, 4)); seq = sorted(set(t + [x + 12 for x in t]), reverse=True)
    out = [f"R:{start * 0.25:g}"] if start else []; pos = start
    for k in range(n):
        L_ = step if k < n - 1 else 16 - pos
        out.append(f"{N(seq[k % len(seq)])}:{L_ * 0.25:g}"); pos += step
        if pos >= 16: break
    PET.bar(b, " ".join(out))
def shk(b): SHK.bar(b, grid("x.xxx.xxx.xxx.xx", lambda i: 84))


PRE = {}
for _n, _c in (("A1", dict(kind="verse", energy=(0.35, 0.62), styles=["pop", "rock", "soul"], need_ride=True)), ("A2", dict(kind="verse", energy=(0.35, 0.65), styles=["pop", "rock", "soul"])),
               ("ソロ1", dict(kind="solo", energy=(0.5, 0.8), styles=["funk", "pop", "rock"], need_toms=True)), ("ソロ2", dict(kind="solo", energy=(0.55, 0.85), styles=["funk", "rock", "pop"]))):
    _k = _c.pop("kind"); _bs = S.sc(_n)
    for _b, _bar in zip(_bs, LIB.fit(len(_bs), kind=_k, bpm=104, **_c)): PRE[_b] = _bar
KT = ["X..X..X...X.....", "X..X..X...X..X..", "X..X..X.X.X.....", "X..X..X...X.X.X."]                # 3・3・2 のキック
ST = ["....X.......X...", "....X..o....X...", "....X.......X..o", "....X..o....X.xx"]
HT = ["x.x.x.x.x.x.x.x.", "x.x.x.O.x.x.x.x.", "x.x.x.x.x.x.x.x.", "x.x.x.O.x.x....."]
def tres(b, i, last=False):
    k, s, h = KT[i % 4], ST[i % 4], HT[i % 4]
    if last: k, s, h = k[:12] + "....", s[:12] + "xxXX", h[:12] + "...."
    D.set(b, k, s, h); CLAP.bar(b, "R:1 B4:1 R:1 B4:1")


# ================= 歌（1＝B3。この曲は C#4〜E5。キュート）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
SG.sing("風", [("x.x.x...........", "5 6 1'", "はるが"), ("x.x.x.x.........", "1' 2' 3' 2'", "きたよと"), ("x.x.x...........", "5 6 1'", "かぜが"), ("x.x.x.x.........", "2' 1' 6 5", "ささやく"),
              ("x.x.x...........", "6 1' 2'", "ひかり"), ("x.x.x.x.........", "3' 2' 1' 6", "あふれる"), ("x.x.x.x.x.x.x...", "5 6 1' 2' 3' 2' 1'", "あたらしいみち"), R_])
SG.sing("駅前", [("....x.x.x.x.x---", "3 4 5 6 5", "えきのまえ"), ("x-----x---------", "3 1", "まって"), ("....x.x.xx.x.x--", "3 4 5 6 1' 7", "ちいさなかぜ"), ("x-----x.x-------", "6 5 3", "ふいた"), R_,
                ("....x.x.x.x.x---", "5 6 1' 2' 1'", "はなびらが"), ("x-----x.x-------", "6 5 3", "まうよ"), ("....x.x.xx.x.x--", "5 6 1' 2' 3' 2'", "かみのけにね"), ("x-----x.x-------", "1' 6 5", "ひとつ"), R_,
                ("x.x.x.x.x-------", "3 4 5 6 5", "とまったまま"), R_])
SG.sing("A1", [("x.x.x.x.x.......", "3 3 3 3 1'", "えすかれー"), ("x-x-x-----------", "7 6 5", "たーで"), ("x.x.x.x.x.......", "4 4 4 4 2'", "うえへいく"), ("x-x-x-----------", "1' 7 6", "とちゅう"),
               ("x.x.x.x.x.x.x...", "5 5 5 5 5 6 3'", "すれちがうひと"), ("x-x-x-----------", "2' 1' 6", "のかお"), ("x.x.x.x.x.......", "3 3 3 3 1'", "さくらいろ"), ("x-x-x-x-x-------", "7 6 5 6 5", "のまふらー"),
               ("x.x.x.x.x.x.....", "4 4 4 4 4 2'", "めとめがあう"), ("x-x-x-----------", "1' 7 6", "すこし"), ("x.x.x.x.x.......", "5 5 5 5 3'", "ほほえんだ"), R_])
SG.sing("早口", [("............x.x.", "5 6", "なま"), ("x.x.xx.x.x......", "1' 2' 1' 6 5 6", "えもしらない"), ("............x.x.", "5 6", "あの"), ("x.x.xx.x.x.x....", "1' 2' 3' 2' 1' 6 5", "ひとのこえがね"),
                ("............x.x.", "6 1'", "みみ"), ("x.x.xx.x.x......", "2' 1' 6 5 6 1'", "にのこってるの"), ("............x.x.", "3 5", "はる"), ("x.x.xx.x.x......", "6 5 3 2 3 5", "のせいかもね")])
SG.sing("サビ1", [("x.x.x.x.x.x.x---", "3' 2' 1' 7 6 5 6", "はなびらがまう"), ("x---x.x.x-------", "5 6 5 3", "そらへと"), ("x.x.x.x.x.x.----", "3' 2' 1' 7 6 5", "のぼっていくよ"), ("x---x.x.x-------", "3 4 5 6", "ふたりで"),
                 ("x.x.x.x.x.x.x---", "2' 1' 7 6 5 6 7", "はじめてのはる"), ("x---x.x.x-------", "1' 7 6 5", "はじまる"), ("x.x.x.x.x.x.x---", "3' 2' 1' 7 6 5 6", "きみのなまえを"), ("x---x.x.x-------", "5 6 7 1'", "しりたい"),
                 ("x.x.x.x.x.x.x---", "3' 2' 1' 7 6 5 4", "おしえてくれる"), ("x---x.x---------", "5 6 5", "かなって"), ("x.x.x.x.x.x.x---", "2' 1' 7 6 5 6 7", "はるかぜのなか"), ("x---------------", "1'", "で")])
SG.sing("のぼる", [("x.x.x.x.x-------", "5 5 5 5 3'", "のぼりだす"), ("x-------x-------", "2' 1'", "かぜ"), ("x.x.x.x.x.x-----", "6 6 6 6 6 4'", "ひとだんずつ"), ("x---x---x-------", "3' 2' 1'", "ちかく"),
                  ("x.x.x.x.x-------", "7 7 7 7 4'", "ちかづくよ"), ("x-------x-------", "3' 2'", "ほら"), ("x.x.x.x.x.x-----", "1' 1' 1' 1' 2' 4'", "いちばんうえ"), ("x-------x-------", "3' 1'", "まって"),
                  ("x.x.x.x.x-------", "6 6 6 6 3'", "いいたいの"), ("x---------------", "2'", "ね")])
SG.sing("サビ2", [("x.x.x.x.x.x.----", "3' 2' 1' 7 6 5", "すきですってね"), ("x---x.x.x-------", "5 6 7 1'", "いえたら"), R_, ("x.x.x.x.x.x.x---", "2' 1' 7 6 5 6 7", "はなびらのした"), ("x---x.x---------", "1' 2' 1'", "でまつ"), R_,
                 ("x.x.x.x.x.x.x---", "3' 2' 1' 7 6 5 4", "きみがふりむく"), ("x---x.x.x-------", "5 6 7 1'", "ときまで"), R_, ("x.x.x.x.x.x.x---", "2' 1' 7 6 5 6 7", "はるのひかりが"), ("x---x.x.x-------", "1' 2' 3' 2'", "せなかを"), R_])
SG.sing("A2", [("x.x.x.x.x.......", "3 3 3 3 1'", "あしたもね"), ("x-x-x-----------", "7 6 5", "おなじ"), ("x.x.x.x.x.......", "4 4 4 4 2'", "じかんにね"), ("x-x-x-x-x-------", "1' 7 6 5 6", "ここにいる"),
               ("x.x.x.x.x.x.....", "5 5 5 5 5 3'", "かもしれない"), ("x-x-x-----------", "2' 1' 6", "けれど"), ("x.x.x.x.x.......", "3 3 3 3 1'", "まちわびる"), R_])
SG.sing("新", [("....x.x.xx.x.x--", "3 4 5 6 1' 7", "さくらなみき"), ("x-----x.x-------", "6 5 3", "ぬけて"), ("....x.x.xx.x.x--", "3 4 5 6 1' 2'", "えきのほうへ"), ("x-----x.x-------", "1' 6 5", "かける"), R_,
              ("....x.x.xx.x.xx-", "5 6 1' 2' 3' 2' 1'", "はなびらひとつ"), ("x---x.x.x-------", "6 5 3 2", "てのひら"), ("....x.x.xx.x.xx-", "5 6 1' 2' 1' 6 5", "にのせてわたす"), ("x-----x---------", "3 5", "から"), R_,
              ("....x.x.xx.x.x--", "3' 2' 1' 6 5 6", "はじめまして"), ("x-----x---------", "5 6", "から"), ("....x.x.xx.x.x--", "5 6 1' 2' 3' 2'", "はじまるはる"), ("x---------------", "1'", "の"),
              ("....x.x.xx.x.xx-", "3' 2' 1' 6 5 6 5", "まんなかにいる"), ("x---------------", "1'", "よ")])
assert not SG.BAD, SG.BAD


# ================= 伴奏 =================
TP = ["X..X..X.........", "X..X..X...X..X..", "X..X..X.X.X.X...", "X..X..X...X....."]                # 3・3・2 で切る和音
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "風":                                                         # 手びょうしと声の切れはし → エレピの1打ずつ
        CLAP.bar(b, "R:1 B4:1 R:1 B4:1" if i < 6 else "R:1 B4:1 R:1 B4:0.5 B4:0.5")
        if i >= 2: epr(b, "x.....x.........", 70)
        if i >= 4: epl(b, "x-------x-------"); shk(b)
        if i in (3, 5): petals(b, 8, 4, 2)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "駅前":                                                      # 駅前: のばすエレピとパッド、花びらがときどき
        epr(b, "x---------------", 68); epl(b, "x---------------"); pad(b, 60)
        if i % 5 == 4: petals(b, 0, 8, 2)
        if i >= 6: D.set(b, "X.......X.......", NO, "..x...x...x...x.")
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("A1", "A2"):                                               # エスカレーター: GMD のポップの演奏（ライド）と、裏で弾むエレピ
        put_bar(D, b, PRE[b]); epr(b, "..x...x...x...x.", 71); epl(b, "x-----x---x-----"); sub(b, "X-------..X-----")
        bas(b, "x.....x.x.x.....", ("0 2 4 5", "0 4 2 1", "0 2 3 4", "4 2 1 0")[i % 4])
        if i % 4 == 3: petals(b, 8, 4, 2)
        if n == "A1" and last: FXB.add(b, 0, "riser", 4)
        if n == "A2" and last: FXB.add(b, 0, "riser", 4)
    elif n == "花びら":                                                    # 歌なしのドロップ: 3・3・2 の切る和音と、花びらが落ちつづける
        trs(b, TP[i % 4], 69); tres(b, i, last=last); petals(b, 0, 8, 2) if i % 2 == 0 else petals(b, 4, 6, 2)
        sub(b, "X..X..X...X.....", octs=(3,)); bas(b, "x..x..x...x.....", "0 0 4 2"); pad(b, 63)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if i == 8: crash(D, b, "C2", 4); swell(b, 66)
        if last: FXB.add(b, 0, "down", 3)
    elif n == "早口":                                                      # 耳に残る声: ファンクの16分を軽く、エレピの刻み
        D.set(b, ("X.....x...X.....", "X..x......X..x..")[i % 2], "....X.......X...", "x.xxx.xxx.xxx.xx"); epr(b, "x..x..x...x..x..", 71); sub(b, "X-....x.X-......")
        bas(b, "x..x..x.x..x....", ("0 0 2 4 2 1", "0 4 2 0 a 0")[i % 2])
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("ソロ1", "ソロ2"):                                           # ソロ: エレピの右手と花びらのベルが1小節ずつ
        put_bar(D, b, PRE[b]); epl(b, "x-----x-x-------"); sub(b, "X-----x-x-------"); pad(b, 62)
        t = sorted(voice(S.chords[b], 74, 4)); seq = t + [x + 12 for x in t]
        sh = ([0, 2, 4, -1, 3, 5, -1, 6, 7, -1, 6, 4, 5, 3, 4, -1], [7, 5, -1, 6, 4, -1, 5, 3, 4, 2, -1, 3, 1, 2, 0, -1], [0, 1, 2, 4, -1, 4, 5, 6, -1, 7, 6, 4, -1, 5, -1, 7])[i % 3]
        line = " ".join("R:0.25" if x < 0 else f"{N(seq[x])}:0.25" for x in sh)
        (EPR[0] if i % 2 == 0 else PET).bar(b, line)
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if last and n == "ソロ1": FXB.add(b, 0, "riser", 4)
        if last and n == "ソロ2": FXB.add(b, 0, "riser", 4)
    elif n == "止まる":
        if i == 1: FXB.add(b, 2, "rev", 2); CLAP.bar(b, "R:3 C5:0.5 C5:0.5")
    elif n in ("サビ1", "サビ2"):                                           # サビ: 3・3・2 で切る和音、のばすふくらむ和音、花びら
        trs(b, TP[i % 4], 69 + (1 if n == "サビ2" else 0)); tres(b, i, last=last)
        if i % 2 == 0: swell(b, 66)
        sub(b, "X..X..X...X.....", octs=(3,)); bas(b, "x..x..x...x..x..", ("0 0 4 2 0", "0 0 2 4 5")[i % 2]); pad(b, 64)
        if i % 4 == 3: petals(b, 8, 4, 2)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1); crash(D, b, "C2", 4)
        if i in (4, 8): crash(D, b, "C2", 4)
        if last: FXB.add(b, 2, "glitch", 0.5) if n == "サビ1" else FXB.add(b, 0, "down", 4)
    elif n == "のぼる":                                                    # エスカレーター: 和音が1段ずつ上がる。のばすふくらむ和音が主役、キックは4分
        swell(b, 62 + i); pad(b, 60 + i); epl(b, "x-------x-------")
        D.set(b, "X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x." if i < 8 else "xxxxxxxxxxxxxxxx"); sub(b, "x---------------" if i < 8 else "x---x---x---x---", octs=(4, 12))
        if i % 2 == 1: petals(b, 0, 8, 2)
        if i == 0: FXB.add(b, 0, "kira", 2)
        if i == 8: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 0, "riser", 3); FXB.add(b, 2, "rev", 2)
    elif n == "新":                                                        # はじめまして: 4つ打ちに近い3・3・2、全部の音。最後の歌の音で止まる
        if last:                                                           # 後奏なし: 最後の音（歌）と一緒に1打だけ
            trs(b, "X---------------", 69); swell(b, 66); sub(b, "X---------------"); D.set(b, "X...............", NO, NO); crash(D, b, "C2", 4)
            continue
        trs(b, TP[i % 4], 70); tres(b, i); sub(b, "X..X..X...X.....", octs=(3,)); bas(b, "x..x..x.x..x..x.", ("0 0 4 2 0 4 5 4", "0 0 2 4 5 4 2 1")[i % 2])
        epr(b, "....x.......x...", 72); pad(b, 64)
        if i % 2 == 1: swell(b, 66)
        if i % 4 == 3: petals(b, 8, 4, 2)
        if i in (0, 5, 10): FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
S.fade_out = 0
S.desc = ("仮: 重音テト（キュート）の K-POP × カワイイ・フューチャーベース（ロ長調・104・約4分46秒）。春の駅のエスカレーターで、すれちがった人と目が合う「春」の歌。"
          "3・3・2 で切る和音と、1段ずつ上がっていくのばす和音。上から舞い落ちる花びら（ベル）。手びょうしと声の切れはしで始まり、歌の最後の音で終わる。自作")
FXB.write()
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "cute", gains={"風": 1.5, "駅前": 1.5}, swing=0.0, feel="tight")
