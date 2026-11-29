# KP 07「金木犀の留守電」（仮）Osmanthus Voicemail — 重音テト（ウィスパー）のボカロ。K-POP（R&B）× Kawaii future bass。4分の4・92・ニ短調（ドリア）。109小節・約4分44秒。
# 2026-11-30 人間「ボカロ、k popを10曲…春夏秋冬で4種類…」→ 7曲め「秋」。
# 形: くじ（form_dice.py --skeleton 3077 285 92）の骨組みのまま。始まり＝ドラムだけ／終わり＝フックをくり返しながら消えていく。
#   前奏（ソロ10・ドラムだけ → エレピ）→ A1（8・低い音から6度跳ぶ）→ 留守電（早口16・「ピー」のあとの語り）→ ソロ（6）→ A倍1（16・高い音から下りる）→ フック（8）
#   → ドロップ（8）→ A倍2（8・1拍早く食う）→ B（8・まん中から）→ 静か（16・3小節の句）→ 終わり（早口5・フックをくり返して消える）
# 物語: 古い電話に残っていた留守電。1年前の秋、君が「駅の前にいるよ、金木犀の香りがすごくて、二人で行った道を思い出す」と話している。
#   いま聞いた → 今年も同じ花が咲くのに、君だけいない → かけなおそうか、でも番号はもう使われていない → 金木犀の香りに「会いたい」と言えたら → 今度は私が留守電を残す。
# のばす／切る: はねる16分（R&B）の上で、エレピは短く切って弾き、歌（ウィスパー）はのばす。留守電の語りだけ、同じ音を細かく刻む。
# この曲だけのもの: 留守電の「ピー」（高い正弦波の1音）から始まる語りの場面。金木犀の香り＝ベルの短い句が、ふわっと何度も戻ってくる（フック）。
# 歌詞: 曲名の言葉（金木犀の留守電）はそのまま歌わない（「きんもくせい」「るすでん」は別々に使う）。
from kp10_lib import *
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("57", "aki", "金木犀の留守電（仮）", "Osmanthus Voicemail", 92, 4, "D", "minor", "K-POP（R&B）× カワイイ・フューチャーベース（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
KA = Key("D", "minor"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

scene("前奏", 10, "intro", ["Dm9", "G9"] * 5)
scene("A1", 8, "verse", ["Dm9", "G9", "Cmaj9", "A7sus4"] * 2)
scene("留守電", 16, "verse", ["Dm9", "Em7", "Fmaj7", "G9"] * 4)
scene("ソロ", 6, "solo", ["Dm9", "G9", "Dm9", "G9", "Bbmaj7", "A7sus4"])
scene("A倍1", 16, "chorus", ["Bbmaj7", "Am7", "Gm9", "C9"] * 4)
scene("フック", 8, "drop", ["Dm9", "G9", "Fmaj7", "Em7"] * 2)
scene("ドロップ", 8, "drop", ["Gm9", "C9", "Fmaj7", "Bbmaj7"] * 2)
scene("A倍2", 8, "chorus", ["Bbmaj7", "Am7", "Gm9", "C9"] * 2)
scene("B", 8, "pre", ["Bbmaj9", "C6", "Am7", "Dm9"] * 2)
scene("静か", 16, "bridge", ["Fmaj7", "Em7", "Dm9", "Cmaj9"] * 4)
scene("終わり", 5, "outro", ["Dm9", "G9", "Dm9", "G9", "Dm9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.28
SCL = {2, 4, 5, 7, 9, 11, 0}

D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
EPR = [S.track(f"エレピ（右手・切って弾く）{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.055, pan=(0.12, 0.28, 0.2)[i], reverb=0.2, fx=[LP(6000)]) for i in range(3)]
EPL = S.track("エレピ（左手）", "keys", patch="surgeKeysLightEp", volume=0.065, pan=-0.2, reverb=0.16, fx=[LP(2800)])
EPS = S.track("エレピ（右手・ソロ）", "keys", patch="surgeKeysLightEp", volume=0.11, pan=-0.1, reverb=0.2, fx=[LP(6500), {"type": "delay", "beats": 0.75, "mix": 0.14, "feedback": 0.28}])
BEL = S.track("金木犀の香り（ベルの句）", "lead", patch="surgeFantasyBell", volume=0.055, pan=0.3, reverb=0.35, fx=[LP(6500), DL(0.75, 0.28, 0.42)])
BEEP = S.track("留守電の「ピー」", "bass", patch="kfbSub", volume=0.05, pan=0)
SWL = [S.track(f"のばすふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.028, pan=-0.4 + 0.4 * i, reverb=0.32, fx=[LP(4200)]) for i in range(3)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.034, pan=(-0.3, 0.3, 0)[i], reverb=0.38, fx=[LP(4800)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.12, pan=0)
BAS = S.track("ベース（まるい線）", "bass", patch="surgeBassWarmSquare", volume=0.05, pan=0, fx=[LP(1800)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（レコードのパチパチ・落ちるきらめき・逆回し）", 0.04, -0.15, 0.35)])
SNP = FXT("指パッチン", 0.05, -0.1, 0.25)
LIB = Library(seed=3077)
NO = "." * 16


def epr(b, pat, center=67): chord_tracks(S, EPR, b, pat, center)
def epl(b, pat):
    r = low_root(S.chords[b], 38); EPL.bar(b, grid(pat, lambda i: r + (7 if i % 8 >= 4 else 0)))
def swell(b, center=63): chord_tracks(S, SWL, b, "x---------------", center)
def pad(b, center=60, pat="x---------------"): chord_tracks(S, PAD, b, pat, center)
def sub(b, pat, octs=()):
    r = low_root(S.chords[b], 26); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def bas(b, pat, steps): walk(S, BAS, b, pat, steps, 38, SCL)
def bel(b, k): BEL.bar(b, KA.mel(("R:2 5:0.25 6:0.25 1':1.5", "R:2 1':0.25 7:0.25 5:1.5", "R:2 3:0.25 4:0.25 5:0.5 1':1", "R:2 2':0.5 1':0.5 6:1")[k % 4], oct=5))
def solo(b, k):
    t = sorted(voice(S.chords[b], 72, 4)); seq = t + [x + 12 for x in t]
    sh = ([0, -1, 2, 3, -1, 4, 3, 2, -1, 4, 5, 6, -1, 5, 4, -1], [7, 6, -1, 5, 4, -1, 3, 2, 3, -1, 4, -1, 2, 1, 0, -1], [2, 3, 4, -1, 6, -1, 5, 4, 2, -1, 3, 4, -1, 7, -1, -1])[k % 3]
    EPS.bar(b, " ".join("R:0.25" if x < 0 else f"{N(seq[x])}:0.25" for x in sh))


PRE = {}
for _n, _c in (("前奏", dict(kind="verse", energy=(0.3, 0.6), styles=["soul", "hiphop", "funk"])), ("A1", dict(kind="verse", energy=(0.25, 0.5), styles=["soul", "hiphop"])),
               ("留守電", dict(kind="verse", energy=(0.3, 0.55), styles=["hiphop", "soul", "funk"])), ("ソロ", dict(kind="solo", energy=(0.45, 0.75), styles=["funk", "soul", "neworleans"], need_toms=True)),
               ("A倍1", dict(kind="chorus", energy=(0.45, 0.75), styles=["soul", "funk", "hiphop"])), ("フック", dict(kind="inter", energy=(0.45, 0.75), styles=["funk", "soul", "neworleans"])),
               ("A倍2", dict(kind="chorus", energy=(0.5, 0.8), styles=["soul", "funk"])), ("終わり", dict(kind="outro", energy=(0.3, 0.6), styles=["soul", "funk"]))):
    _k = _c.pop("kind"); _bs = S.sc(_n)
    for _b, _bar in zip(_bs, LIB.fit(len(_bs), kind=_k, bpm=92, **_c)): PRE[_b] = _bar


# ================= 歌（1＝D4。この曲は A3〜E5。ウィスパー）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); R_ = ("R", "", "")
A6 = "..x.x..x.x.x.x.."; A5 = "..x.x..x.x.x...."; T6 = "x.x.x..x.x.x...."; T7 = "x.x.x..x.x.x.x.."
SG.sing("A1", [(A6, "5, 3 2 1 2 3", "ふるいでんわ"), ("x---------......", "1", "の"), (A5, "5, 3 4 5 4", "るすでんに"), ("x--x--x---------", "3 2 1", "ひとつ"),
               (A5, "6, 4 5 6 5", "のこったこえ"), ("x--x--x---------", "4 3 2", "きみの"), (A6, "5, 3 4 5 6 5", "あきのよるに"), ("x---------......", "4", "ね")])
SG.sing("留守電", [("....x.x.x.x.x...", "1 1 1 1 5", "もしもしね"), ("x.x.x.x.x-------", "1 1 1 1 4", "わたしだよ"), ("..x.x.x.x.x.x.x.", "1 1 1 1 1 1 6", "いまえきのまえ"), ("x.x.x.x---------", "5 4 3 2", "いるんだ"),
                  ("..x.x.x.x.x.x.x.", "2 2 2 2 2 2 7", "きんもくせいの"), ("x.x.x.x---------", "6 5 4 3", "かおりが"), ("..x.x.x.x.x.x...", "1 1 1 1 1 5", "すごくてねえ"), ("x.x.x.x.x.x-----", "4 3 2 1 2 3", "おもいだすの"),
                  ("..x.x.x.x.x.x...", "3 3 3 3 3 1'", "ふたりでいった"), ("x.x.x.x---------", "7 6 5 4", "あのみち"), ("..x.x.x.x.x.x...", "2 2 2 2 2 7", "おれんじいろ"), ("x.x.x.x---------", "6 5 4 3", "のはなが"),
                  ("....x.x.x.x.x...", "1 1 1 1 6", "かえってきた"), ("x.x.x.x---------", "5 4 3 2", "らでんわ"), ("..x.x.x.x.x.x...", "1 2 3 4 5 6", "してねまってる"), ("x---------------", "5", "ね")])
SG.sing("A倍1", [(T6, "1' 7 6 5 4 3", "いまきいたよ"), ("x--x--x-x-......", "2 1 2 3", "いちねん"), (T6, "1' 7 6 5 6 7", "おくれのこえ"), ("x--x--x---......", "1' 7 6", "きみの"),
                 (T6, "2' 1' 7 6 5 4", "まどのそとで"), ("x--x--x---......", "3 4 5", "ゆれる"), (T6, "1' 7 6 5 4 3", "きんいろのは"), ("x--x--x-x-......", "2 3 4 5", "なびらが"),
                 (T6, "1' 7 6 5 4 3", "ことしもさく"), ("x--x--x---......", "2 1 2", "のにね"), (T7, "1' 7 6 5 6 7 1'", "きみだけいない"), ("x--x--x---......", "7 6 5", "あきの"),
                 (T6, "2' 1' 7 6 5 4", "ゆうぐれどき"), ("x--x--x-x-......", "3 4 5 6", "るすでん"), (T6, "1' 7 6 5 4 3", "なんどもきく"), ("x---------------", "2", "よ")])
SG.sing("A倍2", [("............x.x.", "5 6", "かけ"), ("x.x.x..x.x......", "1' 7 6 5 4", "なおそうか"), ("............x.x.", "5 6", "でも"), ("x.x.x..x.x......", "1' 2' 1' 7 6", "いえないよ"),
                 ("............x.x.", "6 7", "ばん"), ("x.x.x..x.x......", "1' 7 6 5 4", "ごうはもう"), ("............x.x.", "3 4", "つか"), (T6, "5 4 3 2 1 2", "われてないの")])
SG.sing("B", [("........x..x.x..", "5 6 1'", "きいて"), ("x-----x---------", "7 6", "いた"), ("........x..x.x.x", "5 6 1' 2'", "ほんとは"), ("x-----x---------", "1' 7", "ずっと"),
             ("........x..x.x..", "6 5 4", "かけな"), ("x-----x-x-------", "3 4 5", "おせた"), ("........x..x.x.x", "4 5 6 7", "はずなの"), ("x---------------", "1'", "に")])
SG.sing("静か", [("..x..x.x.x.x.x--", "3 4 5 4 3 2", "きんもくせい"), ("x---------------", "1", "の"), R_, ("..x..x.x.x.x----", "4 5 6 5 4", "かおりがね"), ("x-----x---------", "3 2", "ほら"), R_,
                ("..x..x.x.x------", "5 6 1' 7", "すきだった"), ("x-----x---------", "6 5", "よね"), R_, ("..x..x.x.x.x----", "4 5 6 5 4", "いまもまだ"), ("x---------------", "3", "ね"), R_,
                ("..x..x.x.x.x----", "3 4 5 6 1'", "あいたいよ"), ("x---------------", "7", "と"), R_, ("..x..x.x.x------", "6 5 4 3", "いえたら")])
SG.sing("終わり", [(T6, "1' 7 6 5 4 3", "るすでんにね"), ("x--x--x-x-......", "2 1 2 3", "のこすよ"), (T7, "1' 7 6 5 6 7 1'", "こんどはわたし"), ("x--x--x---......", "1' 7 6", "からって"), R_])
assert not SG.BAD, SG.BAD


# ================= 伴奏 =================
CHOP = ["x..x...x..x.....", "..x..x....x..x..", "x..x...x..x...x.", "..x..x..x..x...."]               # エレピを短く切って弾く（はねる）
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "前奏":                                                       # ドラムだけ（GMD のソウル・ヒップホップ）→ エレピのソロ → ベル
        put_bar(D, b, PRE[b])
        if i == 0: FXB.add(b, 0, "vinyl", 4)
        if i >= 2: solo(b, i); epl(b, "x-------x-------")
        if i >= 4: sub(b, "X-------..X-----"); bas(b, "x.....x...x.....", ("0 2 4", "0 4 2")[i % 2])
        if i >= 6 and i % 2 == 1: bel(b, i // 2)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "A1":                                                       # 留守電を見つける: エレピを切って弾く、ベースとソウルのドラム
        put_bar(D, b, PRE[b]); epr(b, CHOP[i % 4], 67); epl(b, "x-------x-------"); sub(b, "X-------..X-----"); bas(b, "x.....x...x..x..", ("0 2 4 5", "0 4 2 1")[i % 2])
        if last:                                                          # 「ピー」
            BEEP.bar(b, "R:3 A5:1")
    elif n == "留守電":                                                   # 語り: 同じ音を細かく刻む歌。伴奏はうすく、パッドとレコードの音
        put_bar(D, b, PRE[b]); pad(b, 58); epl(b, "x---------------"); sub(b, "x-------x-------")
        if i % 4 == 0: FXB.add(b, 0, "vinyl", 4)
        if i % 4 == 3: epr(b, "........x..x....", 67)
        if i == 8: swell(b, 62)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ソロ":                                                     # ソロ: エレピの右手
        put_bar(D, b, PRE[b]); solo(b, i + 1); epl(b, "x-----x-x-------"); sub(b, "X-----x-x-------"); pad(b, 58)
        if i == 0: crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("A倍1", "A倍2"):                                            # 歌が速くなる: ソウルのドラムを強めに、エレピの刻み、のばす和音
        put_bar(D, b, PRE[b]); epr(b, CHOP[i % 4], 68); epl(b, "x--x--x-x-------"); sub(b, "X-....x.X-......"); bas(b, "x..x..x.x..x....", ("0 0 2 4 2 1", "0 4 2 0 a 0")[i % 2])
        if i % 4 == 0: swell(b, 63)
        if i % 4 == 3: bel(b, i // 4)
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if n == "A倍1" and i == 8: crash(D, b, "C2", 4)
        if last and n == "A倍1": FXB.add(b, 0, "kiradn", 2)
        if last and n == "A倍2": FXB.add(b, 0, "riser", 4)
    elif n == "フック":                                                   # 歌なしのフック: ベルの香りの句と、エレピのソロのかけ合い
        put_bar(D, b, PRE[b]); bel(b, i) if i % 2 == 0 else solo(b, i); epr(b, CHOP[i % 4], 67); epl(b, "x-------x-------")
        sub(b, "X-------..X-----"); bas(b, "x.....x...x..x..", "0 2 4 5")
        if i == 0: crash(D, b, "C2", 4)
    elif n == "ドロップ":                                                 # ドロップ: ハーフの重いビート、のばす和音、サブベースのうねり
        D.set(b, ("X.........X.....", "X......x..X..x..")[i % 2], "........X.......", "x.x.x.x.x.x.x.x."); SNP.bar(b, "R:2 C5:1 R:1")
        swell(b, 63); pad(b, 60); sub(b, "x-----x---x-----", octs=(6,)); bel(b, i) if i % 2 == 1 else None
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "down", 4)
    elif n == "B":                                                        # ほんとは: キックとエレピの和音だけ。最後に上げる
        epr(b, "x-----x---x-----", 68); epl(b, "x---------------"); D.set(b, "X.........X.....", NO, "..x...x...x...x."); SNP.bar(b, "R:1 C5:1 R:1 C5:1")
        sub(b, "x---------------")
        if i >= 4: pad(b, 60)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "静か":                                                     # 香り: パッドとエレピ、落ちるきらめき、ベル
        pad(b, 59); epr(b, "x---------------" if i % 2 == 0 else NO, 66); epl(b, "x---------------")
        if i % 3 == 1: bel(b, i)
        if i % 4 == 0: FXB.add(b, 0, "kiradn", 2)
        if i >= 8: sub(b, "x---------------"); SNP.bar(b, "R:1 C5:1 R:1 C5:1")
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "終わり":                                                   # フックをくり返しながら消えていく
        put_bar(D, b, PRE[b]); bel(b, i); epr(b, CHOP[i % 4], 67); epl(b, "x-------x-------"); sub(b, "X-------..X-----"); bas(b, "x.....x...x..x..", "0 2 4 5")
S.fade_out = 12
S.desc = ("仮: 重音テト（ウィスパー）の K-POP（R&B）× カワイイ・フューチャーベース（ニ短調のドリア・92・約4分44秒）。1年前の秋の留守電と、金木犀の香りの「秋」の歌。"
          "はねる16分でエレピを切って弾き、歌はのばす。留守電の「ピー」から始まる語りの場面。ドラムだけで始まり、フックをくり返して消える。自作")
FXB.write()
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "whisper", gains={"静か": 1.5}, swing=0.3, feel="laidback", human=0.4)
