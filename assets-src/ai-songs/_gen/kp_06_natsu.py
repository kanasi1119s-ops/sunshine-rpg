# KP 06「夕立ダイブ」（仮）Summer Shower Dive — 重音テト（クリア）のボカロ。K-POP × Kawaii future bass。4分の4・140（最後に遅くなる）・ト長調。161小節・約4分40秒。
# 2026-11-30 人間「ボカロ、k popを10曲…春夏秋冬で4種類…」→ 6曲め「夏」。
# 形: くじ（form_dice.py --skeleton 3066 285 140）の骨組みのまま。始まり＝歌なしのフックを全員で／終わり＝テンポを落として終わる。
#   フック1（10）→ ドロップ（12）→ かげろう（静か4）→ B1（8・まん中から）→ A1（16・4小節のばす長い句）→ 雲（A倍10）→ 夕立（サビ別16・4小節のばす）
#   → 雨のフック（12・ブレイクビート）→ 新1（12・2小節の句）→ 雨のフック2（10）→ 止まる（1）→ 雨あがり（静か4）→ B2（6）→ 早口（8・3小節の句）
#   → サビ別2（12・2小節の句）→ 新2（16・高い音から下りる）→ 終わり（静か4・テンポを落とす）
# 物語: 夏休み、ひまわり畑の道を自転車で。遠くの空に黒い雲 → 大つぶの夕立 → かさなんていらない、びしょぬれで笑う → 雨あがりの虹 → 夕焼けにほほが赤いのは夕日のせい。
# のばす／切る: 晴れの場面は4つ打ちで和音を裏で切る（トロピカル）。夕立の場面だけブレイクビートに切りかえ、歌はのばす。雨のしずく＝細かく切った音。
# この曲だけのもの: 夕立の場面だけビートが入れかわる（4つ打ち → ブレイクビート → 4つ打ち）。夏のリードは、サックスのような音（kfbFutureSax）が晴れの場面にだけ出てくる。
# 歌詞: 曲名の言葉（夕立ダイブ）はそのまま歌わない。
from kp10_lib import *
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("56", "natsu", "夕立ダイブ（仮）", "Summer Shower Dive", 140, 4, "G", "major", "K-POP × カワイイ・フューチャーベース（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key("G", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

HK = ["Gmaj9", "Em9", "Cmaj9", "D6"]
RN = ["Em9", "Cmaj7", "Am9", "Bm7"]
CH = ["Cmaj9", "D6", "Bm7", "Em9", "Am9", "D7sus4", "Gmaj9", "F6"]
scene("フック1", 10, "drop", HK * 2 + ["Cmaj9", "D7sus4"])
scene("ドロップ", 12, "drop", HK * 3)
scene("かげろう", 4, "bridge", ["Cmaj7", "Bm7", "Am9", "D6"])
scene("B1", 8, "pre", ["Cmaj9", "D6", "Em9", "Gmaj7"] * 2)
scene("A1", 16, "verse", ["Gmaj7", "Gmaj7", "Cmaj9", "Cmaj9"] * 2 + ["Em9", "Em9", "Am9", "D6"] * 2)
scene("雲", 10, "verse", ["Em9", "Cmaj7", "Am9", "Bm7"] * 2 + ["Cmaj9", "D7sus4"])
scene("夕立", 16, "chorus", ["Cmaj9", "Cmaj9", "D6", "D6", "Bm7", "Bm7", "Em9", "Em9"] * 2)
scene("雨のフック", 12, "drop", RN * 3)
scene("新1", 12, "chorus", CH + ["Cmaj9", "D6", "Gmaj9", "Gmaj9"])
scene("雨のフック2", 10, "drop", RN * 2 + ["Cmaj9", "D7sus4"])
scene("止まる", 1, "break", ["D7sus4"])
scene("雨あがり", 4, "bridge", ["Cmaj7", "Bm7", "Am9", "D6"])
scene("B2", 6, "pre", ["Cmaj9", "D6", "Em9", "Gmaj7", "Cmaj9", "D7sus4"])
scene("早口", 8, "verse", ["Em9", "A", "Cmaj7", "D6"] * 2)
scene("サビ別2", 12, "chorus", ["Cmaj9", "D6", "Bm7", "Em9"] * 2 + ["Am9", "Bm7", "Cmaj9", "D7sus4"])
scene("新2", 16, "chorus", CH * 2)
scene("終わり", 4, "outro", ["Cmaj9", "D6", "Gmaj9", "Gmaj9"])
_E = S.sc("終わり")[0]
S.tempo = [{"bar": _E + 1 + k, "bpm": v} for k, v in enumerate((128, 116, 104, 92))]
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32
SCL = {7, 9, 11, 0, 2, 4, 6}

D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
TRP = S.track("トロピカルな刻み（マリンバのような音）", "lead", patch="surgeTropics", volume=0.06, pan=-0.25, reverb=0.2, fx=[LP(6500), DL(0.75, 0.15, 0.25)])
SAX = S.track("夏のリード（サックスのような音）", "lead", patch="kfbFutureSax", volume=0.07, mono=True, pan=0.15, reverb=0.25, fx=[LP(5500), DL(0.75, 0.15, 0.3)])
CUT = [S.track(f"裏で切る和音{i + 1}", "lead", patch="kfbSupersaw", volume=0.038, pan=(0, 0.35, -0.35)[i], reverb=0.18, duck=0.35, fx=rack_supersaw(lp=5400, wide=0.45)) for i in range(3)]
SWL = [S.track(f"のばすふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.032, pan=-0.4 + 0.4 * i, reverb=0.32, fx=[LP(5000)]) for i in range(3)]
EPR = [S.track(f"エレピ（右手）{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.05, pan=(0.12, 0.28, 0.2)[i], reverb=0.22, fx=[LP(6500)]) for i in range(3)]
EPL = S.track("エレピ（左手）", "keys", patch="surgeKeysLightEp", volume=0.06, pan=-0.2, reverb=0.18, fx=[LP(3000)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadBright", volume=0.034, pan=(-0.3, 0.3, 0)[i], reverb=0.36, fx=[LP(6000)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.11, pan=0)
BAS = S.track("ベース（はずむ線）", "bass", patch="surgeBassPop", volume=0.05, pan=0, fx=[LP(2200)])
FXT = lambda name, v, pn=0.0, rv=0.25: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる＝かみなり・下がる）", 0.06, 0.1, 0.3), FXT("効果音の重ね2（風・きらめき・逆回し）", 0.045, -0.15, 0.35)], first=("riser", "impact", "subdrop", "down"))
RAIN = FXT("雨つぶ（しずくの音を細かく）", 0.035, 0.0, 0.3)
CLAP = FXT("手びょうし", 0.05, 0.05, 0.22)
NO = "." * 16
FXK["wind"] = "C7"


def cut(b, pat, center=69): chord_tracks(S, CUT, b, pat, center)
def swell(b, center=66): chord_tracks(S, SWL, b, "x---------------", center)
def pad(b, center=63, pat="x---------------"): chord_tracks(S, PAD, b, pat, center)
def epr(b, pat, center=70): chord_tracks(S, EPR, b, pat, center)
def epl(b, pat):
    r = low_root(S.chords[b], 43); EPL.bar(b, grid(pat, lambda i: r + (7 if i % 8 >= 4 else 0)))
def sub(b, pat, octs=()):
    r = low_root(S.chords[b], 31); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def bas(b, pat, steps): walk(S, BAS, b, pat, steps, 43, SCL)
def trp(b, pat, steps): walk(S, TRP, b, pat, steps, 67, SCL)
def sax(b, mel): SAX.bar(b, KA.mel(mel, oct=4))
def rain(b, dense=1):
    p = ("x...x..x..x...x.", "x.x.x..xx.x.x..x", "xxx.x.xxx.xx.xxx")[dense]; RAIN.bar(b, grid(p, lambda i: 61))
KF = ["X...X...X...X...", "X...X...X...X..x", "X...X...X...X...", "X...X...X.X.X..."]                # 晴れ: 4つ打ち
SF = ["....X.......X...", "....X.......X..o", "....X..o....X...", "....X.......XxXX"]
HF = ["..O...O...O...O.", "x.O.x.O.x.O.x.O.", "..O...O...O.xxO.", "x.O.x.O.x.O....."]
KR = ["X.........X.X...", "X.X.......X.....", "X.........X.X...", "X.X.....X.X....."]                # 夕立: ブレイクビート
SR = ["....X..X.X..X...", "....X.....X.X..X", "....X..X.X..X...", "....X..X.X..XXXX"]
HR = ["x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x....."]
def four(b, i, last=False):
    k, s, h = KF[i % 4], SF[i % 4], HF[i % 4]
    if last: k, s, h = k[:12] + "....", s[:12] + "x.XX", h[:12] + "...."
    D.set(b, k, s, h); CLAP.bar(b, "R:1 B4:1 R:1 B4:1")
def brk(b, i, last=False):
    k, s, h = KR[i % 4], SR[i % 4], HR[i % 4]
    if last: k, s, h = k[:12] + "....", s[:12] + "XXXX", h[:12] + "...."
    D.set(b, k, s, h)


# ================= 歌（1＝G3。この曲は A3〜E5。クリア）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
L7 = "x..x..x.x..x.xx-"
SG.sing("かげろう", [("...x..x.x.x.x---", "3 5 6 5 3", "せみのこえ"), ("x---------------", "2", "と"), ("...x..x.x.x.x---", "3 5 6 1' 6", "かげろうが"), ("x--x-----x------", "5 3 2", "ゆれる")])
SG.sing("B1", [(".......x..xx.x.x", "5 5 6 1' 6", "なつやすみ"), ("x-----------x---", "5 3", "まだ"), (".......x..xx.x.x", "5 5 6 2' 1'", "はじまりの"), ("x-----------x---", "6 5", "ひる"),
               (".......x..xx.x.x", "1' 1' 2' 3' 2'", "らむねびん"), ("x-----------x---", "1' 6", "から"), (".......x..xx.x.x", "6 5 3 5 6", "ころころと"), ("x--x--x-x-------", "5 3 2 3", "びーだま")])
SG.sing("A1", [(L7, "3 5 6 1' 6 5 6", "ひまわりばたけ"), ("x---------------", "5", "の"), ("x-----------x---", "3 2", "みち"), R_,
               (L7, "3 5 6 1' 2' 1' 6", "じてんしゃこいで"), ("x---------------", "5", "く"), ("x-----------x---", "6 5", "きみ"), ("x---------------", "3", "と"),
               (L7, "5 6 1' 2' 3' 2' 1'", "あおいそらには"), ("x---------------", "6", "ね"), ("x-----------x---", "5 6", "くも"), R_,
               (L7, "5 6 1' 2' 1' 6 5", "ひとつもないよ"), ("x---------------", "3", "ね"), ("x-----------x---", "2 3", "まだ"), R_])
SG.sing("雲", [("x..x..x.x.x.x...", "3 3 3 3 3 1'", "とおくのそら"), ("x--x----x-------", "7 6 5", "くろい"), ("x..x..x.x.x.x.x.", "4 4 4 4 4 4 2'", "くもがわいてる"), ("x--x----x-------", "1' 7 6", "ほらね"),
              ("x..x..x.x.x.x...", "5 5 5 5 5 3'", "かぜがかわった"), ("x--x----x-------", "2' 1' 6", "いそげ"), ("x..x..x.x.x.x...", "3 3 3 3 3 1'", "ぽつりぽつり"), ("x--x----x-------", "7 6 5", "おちる"),
              ("x..x..x.x.x.x.x.", "4 4 4 4 4 4 3'", "おおつぶのあめ"), R_])
SG.sing("夕立", [("x..x..x.x.x-----", "5 5 6 1' 3'", "どしゃぶりの"), ("x---------------", "2'", "な"), ("x---------------", "1'", "か"), R_,
                ("x..x..x.x.x-----", "5 5 6 1' 4'", "わらいだす"), ("x---------------", "3'", "ふ"), ("x-----------x---", "2' 1'", "たり"), R_,
                ("x..x..x.x.x-----", "6 6 1' 2' 4'", "かさなんて"), ("x---------------", "3'", "い"), ("x--x----x-------", "2' 1' 6", "らない"), R_,
                ("x..x..x.x.x-----", "5 5 6 1' 3'", "びしょぬれの"), ("x---------------", "2'", "ま"), ("x-----------x---", "1' 6", "まで"), R_])
SG.sing("新1", [("x..x..x.x.x.x...", "5 6 5 3 5 6", "みずたまりを"), ("x-----------x---", "5 3", "とぶ"), ("x..x..x.x.x.x.x.", "5 6 1' 6 5 6 1'", "くつのなかまで"), ("x-----------x---", "2' 1'", "ぬれ"),
               ("x..x..x.x.x.x...", "1' 2' 1' 6 5 6", "てもへいきさ"), ("x-----------x---", "5 3", "ほら"), ("x..x..x.x.x.x...", "5 6 5 3 2 3", "まえがみから"), ("x--x----x-------", "5 6 1'", "しずく"),
               ("x..x..x.x.x.x...", "1' 2' 3' 2' 1' 6", "わらいながら"), ("x-----------x---", "5 6", "ふく"), ("x..x..x.x.x.x.x.", "1' 2' 3' 2' 1' 6 5", "きみのゆびさき"), R_])
SG.sing("雨あがり", [("x--x--x-x-x-----", "2 7 6 5 3", "あめあがり"), ("x---------------", "5", "の"), ("x--x--x---------", "2 7 1'", "におい"), R_])
SG.sing("B2", [("...x..x.x.x.x---", "3 5 6 1' 6", "にじがでた"), ("x---------------", "5", "よ"), ("...x..x.x.x.x---", "3 5 6 2' 1'", "ふりむいて"), ("x---------------", "6", "ね"),
               ("...x..x.x.x.x.x-", "5 6 1' 2' 3' 2'", "みあげたそら"), R_])
SG.sing("早口", [("x..x..x.x.x.x.x.", "5 5 6 5 3 5 6", "ぬれたしゃつもね"), ("x..x..x.x.x.x.x.", "1' 1' 6 5 3 5 6", "かわいていくよ"), R_,
                ("x..x..x.x.x.x.x.", "5 5 6 5 3 5 6", "ゆうひがさして"), ("x..x..x.x.x.x.x.", "1' 1' 2' 1' 6 5 6", "かげがのびてく"), R_,
                ("x..x..x.x.x.x.x.", "3' 2' 1' 6 5 6 1'", "ふたりならんで"), R_])
SG.sing("サビ別2", [("x..x..x.x.x-----", "5 5 6 1' 3'", "なつのそら"), ("x-----------x---", "2' 1'", "ずっと"), ("x..x..x.x.x-----", "5 5 6 1' 4'", "おぼえてる"), ("x-----------x---", "3' 2'", "よね"),
                   ("x..x..x.x.x-----", "6 6 1' 2' 4'", "ずぶぬれの"), ("x-----------x---", "3' 2'", "ひを"), ("x..x..x.x.x-----", "5 5 6 1' 3'", "わらいごえ"), ("x-----------x---", "2' 1'", "ごと"),
                   ("x..x..x.x.x-----", "6 6 1' 2' 5'", "だきしめて"), ("x---------------", "4'", "ね"), R_, R_])
SG.sing("新2", [(L7, "5' 4' 3' 2' 1' 6 1'", "ゆうやけのいろ"), ("x--x----x-------", "2' 1' 6", "そめた"), (L7, "5' 4' 3' 2' 1' 2' 3'", "ほほがあかいの"), ("x--x----x-------", "2' 1' 6", "ゆうひ"),
               (L7, "4' 3' 2' 1' 6 5 6", "のせいにしてね"), ("x--x----x-------", "1' 2' 3'", "いまは"), (L7, "5' 4' 3' 2' 1' 6 5", "なつがおわるよ"), ("x--x----x-------", "6 1' 2'", "まえに"),
               (L7, "5' 4' 3' 2' 3' 4' 5'", "もういちどだけ"), ("x--x--x-x-------", "4' 3' 2' 1'", "とびこも"), ("x---------------", "2'", "う"), R_,
               (L7, "5' 4' 3' 2' 1' 6 5", "あのそらのなか"), ("x--x----x-------", "6 1' 2'", "へとね"), R_, R_])
SG.sing("終わり", [("x--x--x-x-x-x---", "2 7 6 5 3 2", "なつのおわり"), ("x---------------", "3", "に"), ("x--x--x-x-------", "2 7 1' 7", "ありがと"), ("x---------------", "1'", "う")])
assert not SG.BAD, SG.BAD


# ================= 伴奏 =================
CP = ["..x...x...x...x.", "..x...x...x.x.x.", "..x...x...x...x.", "..x.x.x...x.xx.."]                # 裏で切る和音
HOOK = ["5 6 1' 6 5 3 5 6", "1' 2' 1' 6 5 6 5 3", "5 6 1' 2' 3' 2' 1' 6", "5 3 5 6 5 3 2 1"]
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in ("フック1", "ドロップ", "新1", "新2"):                         # 晴れ: 4つ打ち、裏で切る和音、トロピカルな刻み、夏のリード
        cut(b, CP[i % 4], 69); four(b, i, last=last and n != "新2")
        sub(b, "X-..X-..X-..X-..", octs=(12,)); bas(b, "x..x..x.x..x..x.", ("0 0 4 2 0 4 5 4", "0 0 2 4 5 4 2 0")[i % 2])
        TRP.bar(b, KA.mel(" ".join(f"{d}:0.5" for d in HOOK[i % 4].split()), oct=4)) if n in ("フック1", "ドロップ") else (trp(b, "......x.x.x.x...", "5 4 2 0") if i % 2 == 1 else None)
        if n == "ドロップ" and i % 4 in (1, 3): sax(b, ("R:2 5:0.5 6:0.5 1':1", "R:2 2':0.5 1':0.5 6:1")[i % 4 // 3])
        if n == "新1" and i % 4 == 3: sax(b, "R:2 3':0.5 2':0.5 1':1")
        if n == "新2": pad(b, 64); swell(b, 66) if i % 4 == 0 else None
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4); FXB.add(b, 0, "kira", 1)
        if i in (4, 8) and n != "フック1": crash(D, b, "C2", 4)
        if last and n in ("フック1",): FXB.add(b, 2, "rev", 2)
        if last and n == "ドロップ": FXB.add(b, 0, "down", 4)
        if last and n == "新1": FXB.add(b, 0, "subdrop", 2); FXB.add(b, 0, "wind", 4)
    elif n in ("かげろう", "雨あがり"):                                    # 静か: パッドとエレピ、風（かげろう）／きらめき（虹）
        pad(b, 62); epr(b, "x---------------", 69); epl(b, "x---------------")
        if n == "かげろう": FXB.add(b, 0, "wind", 4) if i % 2 == 0 else None
        else: FXB.add(b, 0, "kira", 2) if i == 0 else None
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("B1", "B2"):                                               # エレピの裏打ち、軽いキック
        epr(b, "..x...x...x...x.", 71); epl(b, "x-------x-------"); D.set(b, "X.......X.......", "....x.......x...", "x.x.x.x.x.x.x.x."); sub(b, "x---------------")
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "A1":                                                       # ひまわり畑: 4つ打ちを軽く。歌がのばしている所にトロピカルな刻みが答える
        epr(b, "..x...x...x...x.", 71); epl(b, "x-----x---x-----"); D.set(b, "X...X...X...X...", NO if i < 4 else "....x.......x...", "..x...x...x...x.")
        sub(b, "X-------X-------"); bas(b, "x.....x.x.......", ("0 4 5", "0 2 4", "0 4 2", "4 2 0")[i % 4])
        if i % 4 in (2, 3): trp(b, "........x.x.x.x.", ("4 5 4 2", "2 4 5 7")[i % 2])
        if last: FXB.add(b, 0, "wind", 4)
    elif n == "雲":                                                       # 雲がわく: ハイハットが倍に、風、暗い和音
        epr(b, "x.x.x.x.x.x.x.x.", 68); D.set(b, "X...X...X...X...", "....X.......X...", "xxxxxxxxxxxxxxxx" if i < 8 else "xxxxxxxxxxxx...."); sub(b, "x---x---x---x---")
        if i % 4 == 0: FXB.add(b, 0, "wind", 4)
        if i >= 6: pad(b, 60)
        if i == 8: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 0, "subdrop", 2); FXB.add(b, 2, "rev", 2)
    elif n == "夕立":                                                     # 夕立: ブレイクビート、雨つぶ、歌はのばす（ふくらむ和音）
        brk(b, i, last=last); swell(b, 65) if i % 2 == 0 else None; pad(b, 61); rain(b, 1 if i < 8 else 2)
        sub(b, "x---------------" if i % 2 == 0 else "x-------x-------"); epl(b, "x---------------")
        if i % 4 == 0: FXB.add(b, 0, "subdrop", 2)
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if i == 8: crash(D, b, "C2", 4)
    elif n in ("雨のフック", "雨のフック2"):                                  # 雨のフック: ブレイクビートで切る和音、雨つぶ、かみなり
        brk(b, i, last=last); cut(b, ("X..X..X...X..X..", "X..X..X.X.......")[i % 2], 66); rain(b, 2 if n == "雨のフック" else max(0, 2 - i // 4))
        sub(b, "X-....X...X-....", octs=(6,)); bas(b, "x.....x...x..x..", "0 0 4 2")
        if i % 4 == 0: FXB.add(b, 0, "subdrop", 2)
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if last and n == "雨のフック2": FXB.add(b, 0, "down", 3)
    elif n == "早口":                                                     # 2ステップ: キックが跳ねる、エレピを切る
        D.set(b, ("X.........X.....", "X......X..X.....")[i % 2], "....X.......X...", "..x.x.xx..x.x.xx"); epr(b, "x..x....x..x....", 70)
        sub(b, "X-........X-...."); bas(b, "x.........x..x..", "0 4 2")
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "サビ別2":                                                  # 夏の空: のばすふくらむ和音が主役、4つ打ちを軽く
        swell(b, 66); pad(b, 64); epl(b, "x-------x-------"); D.set(b, "X...X...X...X...", "....X.......X...", "..O...O...O...O."); CLAP.bar(b, "R:1 B4:1 R:1 B4:1")
        sub(b, "x---------------" if i % 2 == 0 else "x-------x-------", octs=(8,))
        if i % 2 == 1: sax(b, ("R:2 5':2", "R:2 3':2", "R:2 2':1 1':1", "R:2 6:2")[(i // 2) % 4])
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1); crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "終わり":                                                   # 夕暮れ: テンポを落とす。エレピとパッドと夏のリード
        epr(b, "x---------------", 69); epl(b, "x---------------"); pad(b, 62)
        if i < 2: D.set(b, "X.......X.......", NO, NO)
        if i == 1: sax(b, "R:2 5:1 3:1")
        if last: FXB.add(b, 0, "kiradn", 2)
S.fade_out = 0
S.desc = ("仮: 重音テト（クリア）の K-POP × カワイイ・フューチャーベース（ト長調・140 → 最後に遅く・約4分40秒）。ひまわり畑の道で夕立にあって、びしょぬれで笑う「夏」の歌。"
          "晴れは4つ打ちで和音を裏で切り、夕立の場面だけブレイクビートに切りかえる。歌なしのフックで始まり、テンポを落として終わる。自作")
FXB.write()
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "clear", gains={"かげろう": 3.5, "雨あがり": 4.5, "終わり": 3.0, "フック1": -1.0, "ドロップ": -1.0, "新1": -1.2, "サビ別2": -1.5, "新2": -1.3, "夕立": -0.6}, swing=0.0, feel="tight")
