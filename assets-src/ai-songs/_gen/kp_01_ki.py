# KP 01「スキップ記念日」（仮）Skip Anniversary — 重音テト（キュート）のボカロ。K-POP × Kawaii future bass。4分の4・128・イ長調。148小節・約4分38秒。
# 2026-11-30 人間「ボカロ、k popを10曲作りましょうか。kawaiifutureベース要素入れて、音を伸ばすことと、切ってリズムとることを意識して。喜怒哀楽で4種類…」→ 1曲め「喜」。
# 形: くじ（tools/vt3/form_dice.py --skeleton 3011 285 128）の骨組みのまま。始まり＝効果音ひとつ → すぐ歌／終わり＝全員の1打（くじの「始まりと同じ音」は最後の約束で使うので変えた）。
#   知らせ（静か16）→ サビ1（8・1小節の短い句をたたみかける）→ A1（16）→ サビ半1（12・半分の速さ）→ A2（8）→ B（8）→ ソロ（12）→ サビ半2（16・5小節の句）
#   → 止まる（2）→ フック（8・歌なし）→ サビ2（8）→ 静か2（12・3小節の句）→ サビ3（8）→ にせの立ち上げ（8）→ A3（6・最後に全員の1打）
# 物語: 待っていた知らせが届く。封筒を開ける手がふるえる → 「ばんざい」→ いつもの街がちがって見える → うれしくて泣く（半分の速さで噛みしめる）→ 君に会いに走る。
# のばす／切る: サビ（速い）＝スーパーソウの和音を16分で切って刻む（切る）／サビ半（半分の速さ）＝ふくらむ和音とベルのやまびこ（のばす）。同じ「うれしい」を2つの速さで。
# この曲だけのもの: クラッカー（指パッチン＋きらめき）の「パン」で始まる。Aメロのピアノは付点の「スキップ」（はずむ足どり）。
# 歌詞: 曲名の言葉（スキップ記念日）は歌わない。
from kp10_lib import *
import os as _os, random as _rnd
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("51", "ki", "スキップ記念日（仮）", "Skip Anniversary", 128, 4, "A", "major", "K-POP × カワイイ・フューチャーベース（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key("A", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

CH = ["Amaj9", "C#m7", "F#m9", "Dmaj7", "Bm9", "E6", "Fmaj7", "E7sus4"]
AA = ["Amaj7", "C#m7", "Dmaj9", "Dm6"]
HC = ["Dmaj9", "E", "C#m7", "F#m7", "Bm11", "Gmaj7", "Amaj7", "Amaj7", "Dmaj9", "E", "Fmaj7", "E7sus4"]
BB = ["Bm9", "C#m7", "Dmaj9", "E7sus4"]
SOL = ["F#m9", "Dmaj7", "Amaj7", "E6"]
scene("知らせ", 16, "bridge", ["Amaj9", "Amaj9", "Fmaj7", "Fmaj7", "Dmaj9", "Dmaj9", "E6", "E6"] * 2)
scene("サビ1", 8, "chorus", CH)
scene("A1", 16, "verse", AA * 4)
scene("サビ半1", 12, "chorus", HC)
scene("A2", 8, "verse", AA * 2)
scene("B", 8, "pre", BB * 2)
scene("ソロ", 12, "solo", SOL * 3)
scene("サビ半2", 16, "chorus", HC + ["Dmaj9", "E", "Amaj9", "Amaj9"])
scene("止まる", 2, "break", ["E7sus4", "E7sus4"])
scene("フック", 8, "drop", ["Amaj9", "Fmaj7", "Gmaj7", "Amaj9"] * 2)
scene("サビ2", 8, "chorus", CH)
scene("静か2", 12, "bridge", ["Fmaj7", "Gmaj7", "Amaj9", "Amaj9"] * 3)
scene("サビ3", 8, "chorus", CH)
scene("にせ", 8, "pre", BB * 2)
scene("A3", 6, "outro", ["Amaj7", "C#m7", "Dmaj9", "E7sus4", "Amaj9", "Amaj9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32
SCL = {9, 11, 1, 2, 4, 6, 8}

D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
STAB = [S.track(f"切るスーパーソウ{i + 1}", "lead", patch="kfbSupersaw", volume=0.045, pan=(0, 0.35, -0.35)[i], reverb=0.18, duck=0.35, fx=rack_supersaw(lp=5200, wide=0.4)) for i in range(3)]
SWL = [S.track(f"のばすふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.034, pan=-0.4 + 0.4 * i, reverb=0.32, fx=[LP(5000)]) for i in range(3)]
PNL = S.track("ベルピアノ（左手）", "keys", patch="surgeKeysBellPiano", volume=0.07, pan=-0.2, reverb=0.2, fx=[LP(3600)])
PNR = [S.track(f"ベルピアノ（右手）{i + 1}", "keys", patch="surgeKeysBellPiano", volume=0.055, pan=(0.1, 0.25, 0.18)[i], reverb=0.22, fx=[LP(7000)]) for i in range(3)]
BELL = S.track("ベル（こたえ・やまびこ）", "lead", patch="kfbBrightBells", volume=0.065, pan=0.3, reverb=0.32, fx=[LP(7000), DL(0.75, 0.25, 0.4)])
ARP = S.track("ピロピロピーン", "lead", patch="kfbSquarePluck", volume=0.05, pan=-0.25, reverb=0.25, fx=[LP(6500), DL(0.75, 0.3, 0.45)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadBright", volume=0.035, pan=(-0.3, 0.3, 0)[i], reverb=0.38, fx=[LP(6000)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.12, pan=0)
BAS = S.track("ベース（はずむ線）", "bass", patch="surgeBassPop", volume=0.05, pan=0, fx=[LP(2200)])
FXT = lambda name, v, pn=0.0, rv=0.25: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる・下がる）", 0.06, 0.1, 0.3), FXT("効果音の重ね2（クラッカー・きらめき・逆回し・グリッチ）", 0.05, -0.15, 0.35)])
CLAP = FXT("手びょうし・指パッチン", 0.05, 0.05, 0.28)
ROLL = FXT("ハイハットの細かい連打", 0.032, 0.2, 0.12)
LIB = Library(seed=3011)
NO = "." * 16


def stab(b, pat, center=69): chord_tracks(S, STAB, b, pat, center)
def swell(b, center=66): chord_tracks(S, SWL, b, "x---------------", center)
def pad(b, center=64, pat="x---------------"): chord_tracks(S, PAD, b, pat, center)
def pr(b, pat, center=72): chord_tracks(S, PNR, b, pat, center)
def pl(b, pat):
    r = low_root(S.chords[b], 45); PNL.bar(b, grid(pat, lambda i: r + (7 if i % 8 >= 4 else 0)))
def sub(b, pat, octs=()):
    r = low_root(S.chords[b], 26); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def bas(b, pat, steps): walk(S, BAS, b, pat, steps, 38, SCL)
def bell(b, mel): BELL.bar(b, KA.mel(mel, oct=5))
def piro(b, at=8, n=7):
    t = sorted(voice(S.chords[b], 72, 4)); seq = t + [x + 12 for x in t]; rest = 16 - at - (n - 1)
    ARP.bar(b, (f"R:{at * 0.25:g} " if at else "") + " ".join(f"{N(seq[k])}:0.25" for k in range(n - 1)) + f" {N(seq[n - 1])}:{rest * 0.25:g}")


# ---- ドラム ----
PRE = {}
for _n, _c in (("A1", dict(kind="verse", energy=(0.35, 0.62), styles=["funk", "pop", "dance", "soul"])), ("A2", dict(kind="verse", energy=(0.25, 0.5), styles=["funk", "soul", "pop"])),
               ("ソロ", dict(kind="solo", energy=(0.5, 0.85), styles=["funk", "dance", "rock"], need_toms=True)), ("A3", dict(kind="verse", energy=(0.35, 0.65), styles=["funk", "pop", "dance"]))):
    _k = _c.pop("kind"); _bs = S.sc(_n)
    for _b, _bar in zip(_bs, LIB.fit(len(_bs), kind=_k, bpm=128, **_c)): PRE[_b] = _bar
# 速いサビ: 4つ打ち＋裏の開いたハイハット（小節ごとに少しずつ変える）
K4 = ["X...X...X...X...", "X...X...X...X..x", "X...X...X..xX...", "X...X...X...X.X."]
S4 = ["....X.......X...", "....X..o....X...", "....X.......X.o.", "....X..o....X.XX"]
H4 = ["..O...O...O...O.", "x.O.x.O.x.O.x.O.", "..O...O.xxO...O.", "x.O.x.O.x.O....."]
# 半分の速さのサビ: キックは1拍めと3拍めの裏、スネアは3拍め、ハイハットは16分で強弱
KH = ["X.........X.....", "X......x..X.....", "X.........X..x..", "X.....X...X....."]
SH = ["........X.......", "........X......o", "........X.......", "........X...o.o."]
HH = ["XoxoXoxoXoxoXoxo", "XoxoXoxoXoxOXoxo", "XoxoXoxoXoxoXxxx", "XoxoXoxoXoxo...."]
def four(b, i, last=False):
    k, s, h = K4[i % 4], S4[i % 4], H4[i % 4]
    if last: k = k[:12] + "...."; s = s[:12] + "xXXX"; h = h[:12] + "...."
    D.set(b, k, s, h); CLAP.bar(b, "R:1 B4:1 R:1 B4:1")
def half(b, i, last=False):
    k, s, h = KH[i % 4], SH[i % 4], HH[i % 4]
    if last: h = h[:12] + "...."; s = s[:12] + "x.xX"
    D.set(b, k, s, h); CLAP.bar(b, "R:2 C5:1 R:1")
    if i % 2 == 1 and not last: ROLL.bar(b, "R:3.5 C#5:0.125 C#5:0.125 C#5:0.125 C#5:0.125")


# ================= 歌（1＝A3。テトの歌いやすい A3〜E5）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
X8 = "x-x-x-x-x-x-xx--"                                                                        # 8音の小節（最後の2つは16分）
SG.sing("知らせ", [("........x-x-xx-x", "5 6 5 3 2", "ふうとうの"), ("x---x---........", "3 2", "はし"), ("........x-x-xx-x", "5 6 1' 7 6", "ふるえるて"), ("x-------........", "5", "で"),
                  ("........x-x-x-x-", "6 1' 2' 1'", "ひらいた"), ("x---x---x---x---", "7 6 5 3", "しゅんかん"), ("........x-x-x-x-", "4 5 6 5", "そらまで"), ("x---x---x-------", "3 2 1", "とんだ"),
                  ("........x-x-xx-x", "5 6 5 3 2", "みまちがい"), ("x---x---........", "3 4", "かな"), ("........x-x-xx-x", "5 6 1' 7 6", "もういちど"), ("x---x---x-------", "5 6 7", "よんだ"),
                  ("........x-x-x-x-", "1' 1' 2' 3'", "ほんとだ"), ("x---x---........", "2' 1'", "よね"), ("........x-x-x-x-", "6 1' 2' 3'", "ほんとに"), ("x---------------", "2'", "ね")])
SG.sing("サビ1", [("x-x-x-x-........", "5 5 6 1'", "ばんざい"), ("x-x-x-x-x-......", "1' 1' 2' 3' 2'", "とびはねて"), ("x-x-x-x-........", "5 5 6 1'", "ばんざい"), ("x-x-x-x-x-......", "3' 2' 1' 6 1'", "おどりだす"),
                 ("x-x-x-x-........", "6 6 1' 2'", "きょうだけ"), ("x-x-x-x-x-......", "3' 3' 2' 1' 2'", "ゆるしてね"), (X8, "2' 1' 6 5 6 1' 2' 1'", "かおがにやけちゃう"), ("x---------------", "1'", "よ")])
SG.sing("A1", [("x-x-x-x-x-x-x---", "3' 2' 1' 7 6 5 6", "いつものまちが"), ("x---x---x-------", "5 4 3", "ちがう"), (X8, "3' 2' 1' 7 6 5 4 3", "しんごうもみんな"), ("x---x---x-------", "2 3 5", "あおい"),
              ("x-x-x-x-x-x-x---", "2' 1' 7 6 5 4 5", "かけだすくつが"), ("x---x---x-------", "6 5 3", "かるい"), ("x-x-x-x-x-x-x---", "2' 1' 6 5 4 3 4", "すれちがうひと"), ("x---x---x-------", "5 6 1'", "にまで"),
              (X8, "3' 2' 1' 7 6 5 6 5", "てをふりたくなる"), ("x---x-----------", "3 1", "んだ"), (X8, "2' 1' 7 6 5 4 5 6", "きのうまでのぼく"), ("x---x---x---x---", "5 3 2 1", "さよなら"),
              (X8, "3' 2' 1' 7 6 5 6 5", "かぜがおいかけて"), ("x---x---x-------", "6 1' 2'", "くるよ"), R_, R_])
SG.sing("サビ半1", [("x-x-x-x-x-------", "5 5 5 5 3'", "うれしくて"), ("x-------x-------", "2' 1'", "なく"), ("x-x-x-x-x-------", "5 5 5 5 2'", "こんなひが"), ("x-------x-------", "1' 6", "ある"),
                   ("x-x-x-x-x-------", "6 6 6 6 3'", "しらなかった"), ("x---------------", "2'", "よ"), ("x-x-x-x-x-x-----", "5 5 5 5 6 4'", "だきしめたい"), ("x---------------", "3'", "の"),
                   ("x-x-x-x-x-------", "5 5 5 5 2'", "このきもち"), ("x---x---x-------", "1' 2' 3'", "ぜんぶ"), ("x-x-x-x-x-------", "6 6 6 6 3'", "おぼえてる"), ("x---------------", "2'", "ね")])
SG.sing("A2", [("...x-x-x-x-x-x--", "1 2 3 5 6 5", "だれかにいい"), ("x-------x-------", "5 6", "たい"), ("...x-x-x-xx-x-x-", "1 2 3 5 6 1' 2'", "でんわのあいて"), ("x---------------", "1'", "は"),
              ("...x-x-x-x-x-x--", "2 3 5 6 5 3", "やっぱりきみに"), ("x-------x-------", "2 3", "する"), ("...x-x-x-xx-x-x-", "3 5 6 1' 2' 1' 6", "いまからいくね"), R_])
SG.sing("B", [("x-x-x-x-x-x-x-..", "1 6 5 6 5 3 2", "のぼるかいだん"), ("x---x---x-------", "3 4 5", "いきが"), ("x-x-x-x-x-x-x-..", "2 7 6 7 6 5 3", "はずんでくるよ"), ("x---x---x---x---", "5 6 7 1'", "どきどき"),
             ("x-x-x-x-x-x-x-..", "1 6 5 6 1' 2' 1'", "どあのむこうに"), ("x---x---x-------", "2' 3' 2'", "きみが"), ("x-x-x-x-x-x-....", "3 1' 7 6 5 6", "まっているから"), ("x---------------", "5", "ね")])
SG.sing("サビ半2", [("x-x-x-x-x-------", "5 5 6 1' 2'", "うれしいよ"), ("x-------x-------", "1' 6", "ほら"), ("x-x-x-x-x-------", "5 5 6 1' 3'", "きみのかお"), ("x---x---x-------", "2' 1' 6", "みたら"), R_,
                   ("x-x-x-x-x-x-----", "6 6 1' 2' 3' 2'", "はなびみたい"), ("x---------------", "1'", "に"), ("x-x-x-x-x-------", "5 5 6 1' 2'", "はじけそう"), ("x---x---x-------", "3' 2' 1'", "なんだ"), R_,
                   ("x-x-x-x-x-------", "5 5 6 1' 2'", "わらいごえ"), ("x---x---x-------", "1' 6 5", "ひびく"), ("x-x-x-x-x-------", "6 6 1' 2' 4'", "よぞらまで"), ("x---------------", "3'", "ね"),
                   ("x-x-x-x-x-......", "2' 1' 6 5 6", "いつまでも"), ("x---------------", "1'", "ね")])
SG.sing("サビ2", [("x-x-x-x-x-x-....", "1 6 6 5 6 1'", "まわれまわれ"), ("x---x---x-------", "2' 1' 6", "きょうは"), ("x-x-x-x-x-x-....", "2 7 7 6 7 2'", "はしれはしれ"), ("x---x---x-------", "3' 2' 1'", "とおく"),
                 ("x-x-x-x-x-x-....", "3 1' 1' 7 1' 3'", "うたえうたえ"), ("x---x---x---x---", "2' 1' 6 1'", "おおきく"), (X8, "1 6 1' 2' 3' 2' 1' 6", "せかいでいちばん"), ("x-------x-------", "2' 1'", "ひよ")])
SG.sing("静か2", [("....x-x-x-x-x---", "5 6 5 3 2", "ゆめじゃない"), ("x-------x-------", "3 2", "よね"), R_, ("....x-x-x-x-x---", "5 6 1' 7 6", "ほおをつね"), ("x-------x-------", "5 6", "ると"), R_,
                 ("....x-x-x-x-x---", "6 1' 2' 1' 6", "いたいけど"), ("x-------x-------", "5 3", "へへ"), R_, ("....x-x-x-x-x---", "1' 2' 3' 2' 1'", "ありがとう"), ("x---------------", "2'", "ね"), R_])
SG.sing("サビ3", [("x-x-x-x-x-------", "5 5 5 5 3'", "ばんざいだ"), ("x---x---x-------", "2' 1' 6", "いくよ"), ("x-x-x-x-x-------", "6 6 6 6 4'", "てをつない"), ("x---x---x-------", "3' 2' 1'", "でさあ"),
                 ("x-x-x-x-x-------", "5 5 5 5 3'", "とびこもう"), ("x---------------", "2'", "よ"), (X8, "1' 1' 2' 3' 4' 3' 2' 1'", "あしたのむこうへ"), R_])
SG.sing("A3", [("x-x-x-x-x-------", "3 3 3 3 1'", "まだまだね"), ("x---x---x-------", "7 6 5", "つづく"), ("x-x-x-x-x-------", "5 5 5 5 3'", "きょうという"), ("x---x---x-------", "2' 1' 6", "きねん"),
              ("x-x-x-x-x-------", "6 6 6 6 2'", "かろやかに"), ("x---------------", "1'", "ね")])
assert not SG.BAD, SG.BAD


# ================= 伴奏 =================
TR_CH = ["X.xX..x.X.x..x..", "X..x..X...x.X...", "X.xX..x.X.x..x..", "X..x..X.x.X.XxXx"]
TR_HK = ["X.X..X.XX..X.X..", "X..X..X.X.X..X..", "X.X..X.XX..X.X..", "X..X..X.XXXX...."]
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "知らせ":                                                     # パン！（クラッカー）→ のばすピアノの和音、歌の休みにベルが答える
        if i == 0: FXB.add(b, 0, "snap", 1); FXB.add(b, 0, "kira", 2)
        if i % 2 == 0: pr(b, "x---------------", 70); pl(b, "x---------------")
        if i % 2 == 1: bell(b, ("R:2 3':0.5 2':0.5 1':1", "R:2 5:0.5 6:0.5 1':1", "R:2 2':0.5 1':0.5 6:1", "R:2 1':0.5 2':0.5 3':1",
                                "R:2 3':0.5 5':0.5 3':1", "R:2 6:0.5 1':0.5 2':1", "R:3 3':0.5 2':0.5", "R:4")[i // 2])
        if i >= 4: pad(b, 62)
        if i >= 8:
            D.set(b, "X.......X.......", NO, "..x...x...x...x."); CLAP.bar(b, "R:1 C5:1 R:1 C5:1"); sub(b, "x---------------")
        if i == 14: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 0, "riser", 3); FXB.add(b, 2, "rev", 2); D.set(b, "X.......X.......", "........x.x.xxxx", NO)
    elif n in ("サビ1", "サビ2", "サビ3"):                                   # 速いサビ: 和音を16分で切って刻む（切る）
        stab(b, TR_CH[i % 4] if not (n == "サビ3" and last) else "X.xX..x.X.......", 69 + (1 if n == "サビ3" else 0)); four(b, i, last=last and n != "サビ3")
        sub(b, "X-..X-..X-..X-..", octs=(12,)); bas(b, "x.xx..x.x.x..xx.", ("0 0 4 2 0 4 5 4", "0 0 2 4 0 2 4 5")[i % 2])
        pr(b, "....x.......x...", 74)
        if n != "サビ1" and i % 4 == 0: swell(b, 67)
        if n == "サビ3": pad(b, 66); bell(b, ("3':2 2':2", "1':2 6:2", "2':2 3':2", "5':4")[i % 4]) if i % 2 == 1 else None
        if i % 4 == 3 and not last: piro(b, 8)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if i == 4: crash(D, b, "C2", 4)
        if last and n == "サビ1": FXB.add(b, 2, "glitch", 0.5)
    elif n in ("A1", "A2", "A3"):                                           # スキップ: ピアノの左手が付点ではずむ。右手は裏で軽く
        if n == "A3" and last:                                              # 終わり: 全員の1打
            stab(b, "X---------------"); pr(b, "X---------------", 74); pl(b, "X---------------"); swell(b, 67); sub(b, "X---------------"); bas(b, "X---------------", "0")
            D.set(b, "X...............", "X...............", NO); crash(D, b, "C2", 4); FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 2)
            continue
        pl(b, "x--x--x-x--x--x-" if n != "A2" else "x-----x-x-------"); pr(b, "..x...x...x...x." if n != "A2" else "..x.......x.....", 73)
        bar = PRE[b]; put_bar(D, b, bar if n != "A2" else dict(bar, k="".join("x" if c == "X" else c for c in bar["k"])))
        sub(b, "X-------..X-----" if i % 2 == 0 else "X-----------....")
        bas(b, "x--x--x-x-----x-", ("0 0 4 2 0 a", "0 0 2 4 5 4", "0 4 2 1 0 a", "0 2 4 5 4 2")[i % 4])
        if n == "A1" and i % 2 == 1 and i < 14: bell(b, ("R:3 5:0.5 6:0.5", "R:3 1':0.5 2':0.5", "R:3 3':0.5 2':0.5", "R:3 6:0.5 5:0.5")[(i // 2) % 4])
        if n == "A1" and i >= 14: stab(b, "X.X.X.X........." if i == 14 else "X.X.X.X.X.X.X.X.", 69)
        if n == "A1" and last: FXB.add(b, 0, "riser", 4)
        if n == "A2" and last: FXB.add(b, 2, "rev", 2)
        if n == "A3" and i == 0: crash(D, b, "C2", 4)
    elif n in ("サビ半1", "サビ半2"):                                       # 半分の速さ: ふくらむ和音とベルのやまびこ（のばす）
        swell(b, 66); pad(b, 64); half(b, i, last=last)
        sub(b, "x---------------" if i % 2 == 0 else "x-------x-------", octs=(8,))
        if i % 2 == 1: bell(b, ("5':4", "3':2 2':2", "1':4", "2':2 3':2", "6:4", "5':2 3':2", "2':4", "1':4")[(i // 2) % 8])
        if i % 4 == 3 and not last: piro(b, 8)
        if n == "サビ半2": stab(b, "............X.X." if i % 2 == 0 else NO, 69) if i % 2 == 0 else None
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1); crash(D, b, "C2", 4)
        if n == "サビ半2" and i in (5, 10): crash(D, b, "C2", 4)
        if last and n == "サビ半1": FXB.add(b, 0, "down", 4)
    elif n == "B":                                                          # 上がっていく: ピアノの8分 → 16分。最後の1拍は無音
        pr(b, "x.x.x.x.x.x.x.x." if i < 4 else "xxxxxxxxxxxxxxxx" if i < 7 else "xxxxxxxxxxxx....", 70 + i)
        sub(b, "x---x---x---x---" if i < 7 else "x---x---x---....", octs=(4, 12))
        if i < 4: D.set(b, "X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x.")
        elif i < 7: D.set(b, "X...X...X...X...", "x.x.x.x.x.x.x.x.", NO)
        else: D.set(b, "X...X...X.......", "xxxxxxxxxxxx....", NO)
        if i >= 4: pad(b, 64 + i)
        if i == 6: FXB.add(b, 0, "riser", 4)
        if i == 7: FXB.add(b, 0, "riser", 3); FXB.add(b, 0, "rev", 3)
    elif n == "ソロ":                                                       # ソロ: ベルとプラックが1小節ずつ答え合う
        t = sorted(voice(S.chords[b], 76, 4)); seq = t + [x + 12 for x in t]
        sh = ([0, 1, 2, 3, 4, 5, -1, 4, 3, 2, -1, 3, 4, 5, 6, 7], [7, -1, 6, 5, -1, 4, 3, 2, 1, -1, 2, 3, 2, 1, 0, -1], [0, 2, 4, 6, -1, 5, 3, 1, -1, 2, 4, 6, 7, -1, 7, -1])[i % 3]
        line = " ".join("R:0.25" if x < 0 else f"{N(seq[x])}:0.25" for x in sh)
        (BELL if i % 2 == 0 else ARP).bar(b, line)
        put_bar(D, b, PRE[b]); stab(b, "X.......X.......", 67); pl(b, "x-----x-x-------"); sub(b, "X-----x-x-------"); pad(b, 62)
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "止まる":                                                     # 全部止まる（1小節）→ 指パッチンの合図
        if i == 1: FXB.add(b, 3, "snap", 1); FXB.add(b, 2, "rev", 2)
    elif n == "フック":                                                     # 歌なしのフック: 切る和音とベルの動機
        stab(b, TR_HK[i % 4], 70); four(b, i, last=last); sub(b, "X-..X-..X-..X-..", octs=(4, 12)); bas(b, "x..x..x.x..x..x.", "0 4 2 0 4 5 4 2")
        bell(b, ("1':0.5 3':0.5 5':1 3':1 2':1", "1':0.75 6:0.75 5:2.5", "1':0.5 3':0.5 5':1 6':1 5':1", "3':0.75 2':0.75 1':2.5")[i % 4])
        pad(b, 64)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "down", 3)
    elif n == "静か2":                                                      # 静か: ピアノとベルだけ。後半から軽いキック
        pr(b, "x---------------" if i % 3 != 2 else "x-------x-------", 70); pl(b, "x---------------")
        if i % 3 == 2: bell(b, ("R:1 5:1 6:1 1':1", "R:1 3':1 2':1 1':1", "R:1 6:1 1':1 2':1", "R:1 3':1 5':2")[i // 3])
        if i >= 6: D.set(b, "X.......X.......", NO, NO); CLAP.bar(b, "R:1 C5:1 R:1 C5:1"); pad(b, 62)
        if last: FXB.add(b, 0, "riser", 3); FXB.add(b, 2, "rev", 2)
    elif n == "にせ":                                                       # にせの立ち上げ: 上がって、最後は静かに落とす
        if i < 7:
            pr(b, "x.x.x.x.x.x.x.x." if i < 4 else "xxxxxxxxxxxxxxxx", 70 + i); sub(b, "x---x---x---x---", octs=(4, 12))
            D.set(b, "X...X...X...X...", "....X.......X..." if i < 4 else "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.x." if i < 4 else NO)
            if i == 5: FXB.add(b, 0, "riser", 4)
        else:
            pad(b, 60, "x-----------...."); FXB.add(b, 0, "down", 3); FXB.add(b, 0, "kiradn", 2)
S.fade_out = 0
S.desc = ("仮: 重音テト（キュート）の K-POP × カワイイ・フューチャーベース（イ長調・128・約4分38秒）。待っていた知らせが届いて、うれしくて走り出す一日。"
          "速いサビは和音を切って刻み、半分の速さのサビはふくらむ和音とやまびこでのばす。クラッカーの「パン」で始まり、全員の1打で終わる。自作")
FXB.write()
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "cute", gains={"知らせ": 2.0, "静か2": 1.5}, swing=0.12, feel="laidback")
