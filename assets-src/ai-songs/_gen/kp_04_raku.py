# KP 04「ゆるっとパレード」（仮）Lazy Parade — 重音テト（キュート）のボカロ。K-POP × Kawaii future bass。4分の4・112・変ロ長調。133小節・約4分45秒。
# 2026-11-30 人間「ボカロ、k popを10曲…喜怒哀楽で4種類…」→ 4曲め「楽」。
# 形: くじ（form_dice.py --skeleton 3044 285 112）の骨組みのまま。始まり＝伴奏なしの歌1句／終わり＝声の切れはしの「は」1つ（くじの「楽器が抜けて1つ残る」は怒で使ったので変えた）。
#   朝（静か8・2小節の句）→ 早口1（8・3小節の句）→ B1（4）→ A1（6・3小節の句）→ サビ1（8・休みから入って最後をのばす）→ 昼寝（静か8）→ 合いの手1（ドロップ4）
#   → にせ（4）→ A2（8・1拍早く食う）→ 早口2（8・1小節の短い句）→ A3（8・高い音から下りる）→ サビ半（8・半分の速さ）→ 新1（16・仲間がふえる）
#   → 立ち上げ（8）→ 新2（8・1拍早く食う）→ 合いの手2（ドロップ6）→ B2（8・連打してから跳ぶ）→ 早口3（5・まん中から → 「は」で終わる）
# 物語: 予定のない日曜日。パジャマのまま、サンダルで寄り道。地図はいらない。ベンチでひと休み → ねこ・いぬ・となりの子がついてきて、いつのまにか長い行列（ゆるいパレード）→ 町じゅう踊り出す → ただいま。
# のばす／切る: 歌と合いの手（ぱらぱ・へいへい）を「切る」で刻み、はずむ16分（はね 0.3）とキックの連打で弾ませる。のばすのは、サビの最後の音とふくらむ和音・声のようなリードの返事。
# この曲だけのもの: 合いの手（サビのあとのフック）＝ 歌の「ぱらぱ・ぱらぱ」に、声のようなリード（kfbFormantLead）とタンバリンが答える。行列が長くなるほど、楽器が1つずつ増える（新1）。
# 歌詞: 曲名の言葉（ゆるっとパレード）はそのまま歌わない。
from kp10_lib import *
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("54", "raku", "ゆるっとパレード（仮）", "Lazy Parade", 112, 4, "Bb", "major", "K-POP × カワイイ・フューチャーベース（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key("Bb", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

CH = ["Ebmaj9", "F6", "Dm7", "Gm9", "Cm9", "F7sus4", "Bbmaj9", "Ab6"]
AA = ["Bbmaj7", "Gm9", "Cm9", "F6"]
QQ = ["Ebmaj7", "Dm7", "Cm9", "Bbmaj9"]
DR = ["Bbmaj9", "Gm9", "Ebmaj9", "F6"]
NW = ["Gm9", "Ebmaj7", "Bbmaj7", "F6"]
scene("朝", 8, "bridge", QQ * 2)
scene("早口1", 8, "verse", ["Bb6", "Ab6"] * 4)
scene("B1", 4, "pre", ["Ebmaj9", "F", "Gm9", "F7sus4"])
scene("A1", 6, "verse", AA + AA[:2])
scene("サビ1", 8, "chorus", CH)
scene("昼寝", 8, "bridge", QQ * 2)
scene("合いの手1", 4, "drop", DR)
scene("にせ", 4, "pre", ["Cm9", "Dm7", "Ebmaj9", "F7sus4"])
scene("A2", 8, "verse", AA * 2)
scene("早口2", 8, "verse", ["Bb6", "Ab6"] * 4)
scene("A3", 8, "verse", AA * 2)
scene("サビ半", 8, "chorus", CH)
scene("新1", 16, "chorus", NW * 4)
scene("立ち上げ", 8, "pre", ["Cm9", "Dm7", "Ebmaj9", "F7sus4"] * 2)
scene("新2", 8, "chorus", NW * 2)
scene("合いの手2", 6, "drop", DR + DR[:2])
scene("B2", 8, "chorus", CH)
scene("早口3", 5, "outro", ["Ebmaj9", "F6", "Bbmaj9", "Bbmaj9", "Bbmaj9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
SCL = {10, 0, 2, 3, 5, 7, 9}

D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
EPR = [S.track(f"エレピ（右手）{i + 1}", "keys", patch="kfbGlassEp", volume=0.055, pan=(0.15, 0.3, 0.22)[i], reverb=0.2, fx=[LP(6500)]) for i in range(3)]
EPL = S.track("エレピ（左手）", "keys", patch="kfbGlassEp", volume=0.065, pan=-0.2, reverb=0.18, fx=[LP(3000)])
GLK = S.track("鉄琴（こたえ）", "lead", patch="kfbGlocken", volume=0.055, pan=-0.3, reverb=0.28, fx=[LP(7000), DL(0.75, 0.22, 0.35)])
FML = S.track("声のようなリード（合いの手の返事）", "lead", patch="kfbFormantLead", volume=0.075, mono=True, pan=0.2, reverb=0.25, fx=[LP(5000), DL(0.75, 0.18, 0.3)])
CUT = [S.track(f"切るワイドな和音{i + 1}", "lead", patch="kfbSupersawWide", volume=0.038, pan=(0, 0.35, -0.35)[i], reverb=0.18, duck=0.3, fx=[LP(5200)]) for i in range(3)]
SWL = [S.track(f"のばすふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.03, pan=-0.4 + 0.4 * i, reverb=0.3, fx=[LP(5000)]) for i in range(3)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.035, pan=(-0.3, 0.3, 0)[i], reverb=0.35, fx=[LP(6000)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.11, pan=0)
BAS = S.track("ベース（はずむ線）", "bass", patch="surgeBassWarmSquare", volume=0.05, pan=0, fx=[LP(2000)])
FXT = lambda name, v, pn=0.0, rv=0.25: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.055, 0.1, 0.28), FXT("効果音の重ね2（きらめき・逆回し・グリッチ）", 0.045, -0.15, 0.32)])
TMB = FXT("タンバリン（行列）", 0.04, 0.3, 0.15)
CLAP = FXT("手びょうし・指パッチン", 0.05, -0.05, 0.22)
LIB = Library(seed=3044)
NO = "." * 16


def epr(b, pat, center=70): chord_tracks(S, EPR, b, pat, center)
def epl(b, pat):
    r = low_root(S.chords[b], 41); EPL.bar(b, grid(pat, lambda i: r + (7 if i % 8 >= 4 else 0)))
def cut(b, pat, center=69): chord_tracks(S, CUT, b, pat, center)
def swell(b, center=66): chord_tracks(S, SWL, b, "x---------------", center)
def pad(b, center=63, pat="x---------------"): chord_tracks(S, PAD, b, pat, center)
def sub(b, pat, octs=()):
    r = low_root(S.chords[b], 34); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def bas(b, pat, steps): walk(S, BAS, b, pat, steps, 34, SCL)
def glk(b, mel): GLK.bar(b, KA.mel(mel, oct=5))
def fml(b, mel): FML.bar(b, KA.mel(mel, oct=4))
def tamb(b, pat): TMB.bar(b, grid(pat, lambda i: 83))


PRE = {}
for _n, _c in (("A1", dict(kind="verse", energy=(0.35, 0.6), styles=["afrobeat", "latin", "funk"])), ("A2", dict(kind="verse", energy=(0.35, 0.65), styles=["latin", "afrobeat", "funk"])),
               ("A3", dict(kind="verse", energy=(0.4, 0.7), styles=["funk", "afrobeat", "latin"])), ("新1", dict(kind="chorus", energy=(0.5, 0.85), styles=["afrobeat", "latin", "funk"])),
               ("新2", dict(kind="chorus", energy=(0.6, 0.9), styles=["afrobeat", "latin", "funk"]))):
    _k = _c.pop("kind"); _bs = S.sc(_n)
    for _b, _bar in zip(_bs, LIB.fit(len(_bs), kind=_k, bpm=112, **_c)): PRE[_b] = _bar
# はずむ型（サビ・合いの手）: キックは最後の拍で連打する小節がある
KB = ["X.....x...X.....", "X.....x...X..x.x", "X.....x.x.X.....", "X..x..x...X.xxx."]
SB = ["....X.......X...", "....X..o....X...", "....X.......X..o", "....X..o....Xxxx"]
HB = ["x.xxx.xxx.xxx.xx", "x.xxx.xxx.xxx.x.", "x.xxx.Oxx.xxx.xx", "x.xxx.xxx.x....."]
def bounce(b, i, last=False):
    k, s, h = KB[i % 4], SB[i % 4], HB[i % 4]
    if last: k, s, h = k[:12] + "....", s[:12] + "x.XX", h[:12] + "...."
    D.set(b, k, s, h); CLAP.bar(b, "R:1 B4:1 R:1 B4:1")


# ================= 歌（1＝B♭3。テトの歌いやすい A3〜E5）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
P7 = "x.x.x.xx.x.x...."; Q7 = "..x.x.x.xx.x.x.."; S7 = "...x.x.xx.x.xx--"
SG.sing("朝", [("x.x.xx.x.x......", "1 2 3 5 3 2", "にちようびの"), ("x-----x.x-------", "3 2 1", "あさは"), ("x.x.xx.x.x......", "3 5 6 5 3 5", "よていがない"), ("x-----x---------", "6 5", "のよ"),
              ("x.x.xx.x.x......", "1' 6 5 3 5 6", "めざましもね"), ("x---x.x.x-------", "5 3 2 1", "おやすみ"), ("x.x.xx.x.x......", "2 3 5 6 5 3", "ぱじゃまのまま"), ("x-----x.x-------", "2 1 2", "いこう")])
SG.sing("早口1", [("x.xxx.xxx.x.....", "5 5 5 3 5 5 5 3", "さんだるはいてね"), ("x.xxx.xxx.x.....", "6 6 6 5 6 6 6 5", "みちくさしながら"), ("x---x---........", "5 3", "ほら"),
                 ("x.xxx.xxx.x.....", "5 5 5 3 5 5 5 3", "ぱんやのかおりに"), ("x.xxx.xxx.x.....", "6 6 6 5 6 6 1' 6", "ねこまでついてく"), ("x---x---........", "5 3", "よね"),
                 ("x.xxx.xxx.x.....", "1' 1' 1' 6 5 5 6 5", "きょうはなんにもね"), ("x---x---x-------", "3 2 1", "しない")])
SG.sing("B1", [("x..x..x.x.x.x.x.", "5 6 1' 6 5 3 5", "いそがなくても"), ("x-------x-------", "6 5", "いい"), ("x..x..x.x.x.x.x.", "5 6 1' 2' 1' 6 5", "はなうたまじり"), ("x---x---x---x---", "6 1' 2' 1'", "あるこう")])
SG.sing("A1", [(Q7[:9] + "x.x...." if False else "..x.x.x.xx.x....", "3 4 5 6 5 3", "みぎにまがって"), (Q7, "3 4 5 6 1' 6 5", "ひだりにまがる"), R_,
               (Q7, "5 6 1' 2' 1' 6 5", "ちずはいらない"), (Q7, "6 5 3 2 3 5 6", "きぶんでいこう"), R_])
SG.sing("サビ1", [(S7, "3 5 6 1' 6 5 6", "のんびりいこう"), ("x---------------", "5", "よ"), (S7, "3 5 6 2' 1' 6 1'", "はなうたうたお"), ("x---------------", "1'", "う"),
                 (S7, "2' 1' 6 5 6 1' 2'", "あしたのことは"), ("x-------x-------", "1' 6", "あと"), (S7, "3 5 6 1' 2' 3' 2'", "いまはこのまま"), ("x---------------", "1'", "で")])
SG.sing("昼寝", [("x.x.xx.x.x......", "5 3 2 1 2 3", "べんちでひと"), ("x-----x.x-------", "5 6 5", "やすみ"), ("x.x.xx.x.x......", "5 3 2 1 2 3", "くもがにてる"), ("x---x.x.x-------", "2 3 5 6", "わたあめ"),
                ("x.x.xx.x.x......", "6 5 3 2 3 5", "あくびひとつ"), ("x-----x.x-------", "3 2 1", "うつる"), ("x.x.xx.x.x......", "1' 6 5 6 5 3", "しあわせだね"), ("x-----x---------", "2 1", "ほら")])
SG.sing("合いの手1", [("x.x.x...x.x.x...", "5 5 6 5 5 1'", "ぱらぱぱらぱ"), ("x.x.x...x.x.x...", "6 6 5 6 6 2'", "ぱらぱぱらぱ"), ("x.x.x...x.x.x...", "5 5 6 5 5 1'", "らららららら"), ("x.x.x.x.........", "6 5 3 5", "へいへい")])
SG.sing("A2", [("............x.x.", "5 6", "まが"), (P7, "1' 6 5 3 5 6 5", "りかどのさきに"), ("............x.x.", "5 6", "しら"), (P7, "1' 2' 1' 6 5 6 1'", "ないかふぇがある"),
              ("............x.x.", "6 1'", "あま"), (P7, "2' 1' 6 5 6 5 3", "いくりーむのせ"), ("............x.x.", "3 5", "たら"), (P7, "6 5 3 2 3 5 3", "しあわせのあじ")])
SG.sing("早口2", [("xx.xx...........", "5 5 6 5", "ぶらぶら"), ("xx.xx...........", "6 6 1' 6", "ふらふら"), ("xx.xx...........", "5 5 6 5", "てくてく"), ("xx.xx.x.........", "6 6 1' 6 5", "るんるんと"),
                 ("xx.xx...........", "1' 1' 2' 1'", "くるくる"), ("xx.xx...........", "6 6 1' 6", "ころころ"), ("xx.xx.xx........", "5 5 6 5 3 5", "わらいながら"), ("x-------........", "1'", "ね")])
SG.sing("A3", [("x.x.xx.x.x.x....", "3' 2' 1' 6 5 3 5", "ゆうやけいろの"), ("x-----x.x-------", "6 5 3", "かげが"), ("x.x.xx.x.x.x....", "2' 1' 6 5 3 2 3", "ながくのびてく"), ("x-----x---------", "5 3", "ほら"),
              ("x.x.xx.x.x.x....", "3' 2' 1' 6 5 6 1'", "なにもしてない"), ("x---x.x.x-------", "2' 1' 6 5", "いちにち"), ("x.x.xx.x.x.x....", "1' 6 5 3 5 6 5", "それがさいこう"), ("x-----x---------", "3 1", "だよ")])
SG.sing("サビ半", [("x.x.x.x.x-------", "5 5 5 5 3'", "ゆるゆるで"), ("x-------x-------", "2' 1'", "いい"), ("x.x.x.x.x-------", "6 6 6 6 3'", "へとへとも"), ("x-------x-------", "2' 1'", "いい"),
                  ("x.x.x.x.x-------", "5 5 5 5 2'", "わらえれば"), ("x-------x-------", "1' 6", "ほら"), ("x.x.x.x.x-------", "6 6 6 6 3'", "ぱれーどだ"), ("x---------------", "2'", "ね")])
SG.sing("新1", [("....x.x.xx.x----", "1 2 3 5 6", "だれかがね"), ("x---x.x---------", "5 3 2", "ついて"), ("....x.x.xx.x----", "1 2 3 5 6", "きたみたい"), ("x---------------", "5", "だ"),
               ("....x.x.xx.x----", "3 5 6 1' 2'", "ふりかえる"), ("x---x.x---------", "1' 6 5", "ねこと"), ("....x.x.xx.x----", "3 5 6 1' 2'", "いぬととり"), ("x---------------", "1'", "と"),
               ("....x.x.xx.x----", "2' 1' 6 5 6", "となりのこ"), ("x---x.x---------", "5 3 2", "まいご"), ("....x.x.xx.x----", "3 5 6 1' 2'", "みんなでね"), ("x---x-----------", "1' 2'", "ほら"),
               ("....x.x.xx.x----", "3' 2' 1' 6 5", "ながいれつ"), ("x---x.x---------", "6 1' 2'", "できた"), R_, R_])
SG.sing("新2", [("............x.x.", "5 6", "たい"), (P7, "1' 6 5 3 5 6 5", "こたたいてふえ"), ("............x.x.", "6 1'", "ふい"), (P7, "2' 1' 6 5 6 1' 2'", "てるりらりらら"),
               ("............x.x.", "5 6", "まち"), (P7, "1' 2' 3' 2' 1' 6 5", "じゅうおどりだす"), ("............x.x.", "3 5", "きょう"), ("x.x.x.xx.x......", "6 5 3 2 3 5", "はおまつりだ")])
SG.sing("合いの手2", [("x.x.x...x.x.x...", "5 5 6 5 5 1'", "ぱらぱぱらぱ"), ("x.x.x...x.x.x...", "6 6 5 6 6 2'", "ぱらぱぱらぱ"), ("x.x.x...x.x.x...", "5 5 6 5 5 1'", "らららららら"), ("x.x.x.x.........", "6 5 3 5", "へいへい"),
                    ("x.x.x.x.x.x.....", "5 5 6 5 3 5", "へいへいへい"), R_])
SG.sing("B2", [("x.x.x.x.x-------", "5 5 5 5 2'", "かえりみち"), ("x---x---x-------", "1' 6 5", "ゆっくり"), ("x.x.x.x.x-------", "6 6 6 6 3'", "おなじみち"), ("x-------x-------", "2' 1'", "でも"),
              ("x.x.x.x.x.x-----", "5 5 5 5 6 3'", "ちがうけしき"), ("x-------x-------", "2' 1'", "だね"), ("x.x.x.x.x.x-----", "6 6 6 6 1' 3'", "またあしたも"), ("x---------------", "2'", "ね")])
SG.sing("早口3", [("........x.xx.x..", "5 5 6 5", "ただいま"), ("........x.xx.x..", "6 6 1' 6", "おかえり"), ("........x.xx.x.x", "1' 1' 2' 1' 6", "たのしかった"), ("x-------........", "5", "ね"), ("x...............", "1'", "は")])
assert not SG.BAD, SG.BAD


# ================= 伴奏 =================
CUTP = ["x..x..x...x.x...", "..x..x..x...x.x.", "x..x..x...x.x...", "x.x.x...x.x.x..."]
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "朝":                                                         # 伴奏なしの歌1句 → エレピと鉄琴がそっと入る
        if i >= 1: epr(b, "x-------..x-----" if i % 2 == 0 else "x---------------", 69)
        if i >= 2: epl(b, "x-------x-------")
        if i % 2 == 1 and i >= 3: glk(b, ("R:3 5:0.5 6:0.5", "R:3 1':0.5 2':0.5", "R:3 3':0.5 2':0.5")[(i - 3) // 2])
        if i >= 4: D.set(b, NO, NO, "..x...x...x...x."); CLAP.bar(b, "R:1 C5:1 R:1 C5:1")
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("早口1", "早口2"):                                          # 寄り道: はずむ16分。エレピを切って刻み、ベースが歩く
        bounce(b, i, last=last and n == "早口2"); epr(b, "x..x..x.x..x..x." if i % 2 == 0 else "..x..x..x.x..x..", 71)
        sub(b, "X-....x.X-......"); bas(b, "x..x..x.x..x..x.", ("0 0 4 5 4 2 0 a", "0 0 2 4 2 1 0 2")[i % 2])
        if n == "早口2": tamb(b, "x.x.x.x.x.x.x.x.")
        if last and n == "早口1": FXB.add(b, 0, "riser", 4)
    elif n == "B1":                                                       # 上がる: 和音の8分、最後の1拍は無音
        epr(b, "x.x.x.x.x.x.x.x." if i < 3 else "x.x.x.x.x.x.....", 70 + i); sub(b, "x---x---x---x---" if i < 3 else "x---x---x-......", octs=(4, 12))
        D.set(b, "X...X...X...X..." if i < 3 else "X...X...X.......", "....X.......X..." if i < 2 else "x.x.x.x.x.x.x.x." if i < 3 else "xxxxxxxxxx......", "x.x.x.x.x.x.x.x." if i < 2 else NO)
        if i == 3: FXB.add(b, 0, "riser", 2); FXB.add(b, 0, "rev", 2.5)
    elif n in ("A1", "A2", "A3"):                                          # 歩く: GMD のアフロビート・ラテンの演奏に、エレピの左手と鉄琴
        put_bar(D, b, PRE[b]); epl(b, "x--x--x-x--x----" if n != "A2" else "x-----x.x-------"); epr(b, "....x.......x..." if n != "A3" else "..x...x...x...x.", 71)
        sub(b, "X-------..X-----"); bas(b, "x..x..x.x.....x.", ("0 0 4 2 0 2", "0 0 2 4 5 4", "4 2 0 a 0 2", "0 2 4 5 6 5")[i % 4])
        if n == "A1" and i in (2, 5): glk(b, ("R:1 5:0.5 6:0.5 1':1 6:1", "R:1 3':0.5 2':0.5 1':2")[i // 5])
        if n == "A3" and last: FXB.add(b, 0, "riser", 4)
        if n == "A2" and i == 0: crash(D, b, "C2", 4)
    elif n in ("サビ1", "B2"):                                             # サビ: 切るワイドな和音＋のばすふくらむ和音（最後の音）。はずむビート
        cut(b, CUTP[i % 4], 69 + (1 if n == "B2" else 0)); bounce(b, i, last=last)
        if i % 2 == 1: swell(b, 66)
        sub(b, "X-....x.X-....x.", octs=(6, 14)); bas(b, "x..x..x.x.x..x..", ("0 0 4 2 0 4 2", "0 0 2 4 5 4 2")[i % 2]); pad(b, 64); tamb(b, "..x...x...x...x.")
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1); crash(D, b, "C2", 4)
        if i == 4: crash(D, b, "C2", 4)
        if last: FXB.add(b, 2, "glitch", 0.5) if n == "サビ1" else FXB.add(b, 0, "down", 4)
    elif n == "昼寝":                                                     # ベンチでひと休み: エレピのばし、指パッチン、鉄琴のあくび
        epr(b, "x---------------", 68); epl(b, "x---------------"); pad(b, 60); CLAP.bar(b, "R:1 C5:1 R:1 C5:1")
        if i % 2 == 1: glk(b, ("R:2 5:1 3:1", "R:2 1':0.5 6:0.5 5:1", "R:2 6:1 5:1", "R:2 3':0.5 2':0.5 1':1")[i // 2])
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("合いの手1", "合いの手2"):                                   # 合いの手: 歌の「ぱらぱ」に、声のようなリードとタンバリンが答える
        cut(b, "X.X.X...X.X.X...", 70); bounce(b, i, last=last); tamb(b, "x.x.x.x.x.x.x.x.")
        fml(b, ("R:1 5:0.5 R:1.5 1':1", "R:1 6:0.5 R:1.5 2':1", "R:1 5:0.5 R:1.5 3':1", "R:2 5':2", "R:1 5:0.5 R:1.5 5':1", "R:4")[i % 6])
        sub(b, "X-..X-..X-..X-..", octs=(4, 12)); bas(b, "x...x...x...x...", "0 4 2 4")
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "にせ":                                                     # にせの立ち上げ: 上がって、最後は昼寝のように落とす
        if i < 3:
            epr(b, "x.x.x.x.x.x.x.x." if i < 2 else "xxxxxxxxxxxxxxxx", 70 + i); D.set(b, "X...X...X...X...", "....X.......X..." if i < 2 else "x.x.x.x.x.x.x.x.", NO)
            if i == 1: FXB.add(b, 0, "riser", 4)
        else: pad(b, 60, "x-----------...."); FXB.add(b, 0, "down", 3); FXB.add(b, 0, "kiradn", 2)
    elif n == "サビ半":                                                   # 半分の速さ: ふくらむ和音とパッドをのばす。キックは1拍めと3拍めの裏
        swell(b, 66); pad(b, 64); epl(b, "x-------x-------")
        D.set(b, ("X.........X.....", "X......x..X.....")[i % 2], "........X.......", "x.x.x.x.x.x.x.x."); CLAP.bar(b, "R:2 B4:1 R:1")
        sub(b, "x---------------" if i % 2 == 0 else "x-------x-------", octs=(8,))
        if i % 2 == 1: fml(b, ("R:2 3':2", "R:2 5':2", "R:2 2':2", "R:2 1':2")[i // 2])
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("新1", "新2"):                                              # 行列: 4小節ごとに楽器が1つずつ増える（新1）。新2は全部
        put_bar(D, b, PRE[b]); epl(b, "x--x--x-x--x----"); sub(b, "X-------..X-----"); bas(b, "x..x..x.x..x..x.", ("0 0 4 2 0 4 5 4", "0 0 2 4 5 4 2 0")[i % 2])
        k = i // 4 if n == "新1" else 4
        if k >= 1: tamb(b, "..x...x...x...x." if k < 3 else "x.x.x.x.x.x.x.x.")
        if k >= 2: glk(b, ("R:2 5:0.5 6:0.5 1':1", "R:2 1':0.5 2':0.5 3':1")[i % 2]) if i % 2 == 1 else epr(b, "....x.......x...", 71)
        if k >= 3: cut(b, "x..x..x.........", 69); pad(b, 64)
        if k >= 4: fml(b, ("R:3 5:1", "R:3 1':1")[i % 2]) if i % 2 == 0 else swell(b, 66)
        if i % 4 == 0: FXB.add(b, 0, "kira", 1)
        if i == 0: crash(D, b, "C2", 4)
        if n == "新2" and last: FXB.add(b, 0, "riser", 4)
    elif n == "立ち上げ":                                                 # 町じゅう: 和音の8分 → 16分、最後の1拍は無音
        epr(b, "x.x.x.x.x.x.x.x." if i < 4 else "xxxxxxxxxxxxxxxx" if i < 7 else "xxxxxxxxxxxx....", 69 + i); sub(b, "x---x---x---x---" if i < 7 else "x---x---x---....", octs=(4, 12))
        D.set(b, "X...X...X...X..." if i < 7 else "X...X...X.......", "....X.......X..." if i < 4 else "x.x.x.x.x.x.x.x." if i < 6 else "xxxxxxxxxxxxxxxx" if i < 7 else "xxxxxxxxxxxx....", "x.x.x.x.x.x.x.x." if i < 4 else NO)
        tamb(b, "x.x.x.x.x.x.x.x." if i < 7 else "x.x.x.x.x.x.....")
        if i >= 4: swell(b, 64 + i)
        if i == 6: FXB.add(b, 0, "riser", 4)
        if i == 7: FXB.add(b, 0, "riser", 3); FXB.add(b, 0, "rev", 3)
    elif n == "早口3":                                                    # ただいま: 指パッチンとエレピだけ → 「は」1つで終わる
        if i < 4: epr(b, "x-------........" if i < 3 else "x---------------", 69); CLAP.bar(b, "R:1 C5:1 R:1 C5:1"); epl(b, "x---------------")
        if i == 3: FXB.add(b, 0, "kiradn", 2)
S.fade_out = 0
S.desc = ("仮: 重音テト（キュート）の K-POP × カワイイ・フューチャーベース（変ロ長調・112・約4分45秒）。予定のない日曜日、寄り道しているうちに長い行列（ゆるいパレード）になる「楽」の歌。"
          "合いの手の「ぱらぱ」に声のようなリードとタンバリンが答える。伴奏なしの歌で始まり、声の「は」1つで終わる。自作")
FXB.write()
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "cute", gains={"朝": 1.5, "昼寝": 1.2, "早口3": 1.5}, swing=0.3, feel="laidback")
