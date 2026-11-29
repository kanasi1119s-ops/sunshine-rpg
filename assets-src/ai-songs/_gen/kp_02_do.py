# KP 02「沸点ノック」（仮）Boiling-Point Knock — 重音テト（クリア）のボカロ。K-POP × Kawaii future bass。4分の4・96・ヘ短調。110小節・約4分35秒。
# 2026-11-30 人間「ボカロ、k popを10曲…喜怒哀楽で4種類…」→ 2曲め「怒」。
# 形: くじ（form_dice.py --skeleton 3022 285 96）の骨組みのまま。始まり＝低いベース1音だけ（くじの「効果音→すぐA」は喜と同じなので変えた）／終わり＝だんだん楽器が抜けてベース1つが残る。
#   B1（8・まん中から）→ A1（16・低い音から6度跳ぶ）→ サビ（16・高い音から下りる）→ サビb（8・低い音から跳ぶ）→ A2（4・連打してから跳ぶ）
#   → 早口（10・1拍早く食う）→ サビ別（8・高い音から下りる）→ B2（16・2小節の句）→ 静か（8・まん中から）→ A3（16・連打してから跳ぶ／楽器が抜けていく）
# 物語: 返事が来ない。約束の時間はとっくに過ぎた。胸の「やかん」がふつふつ沸く → 爆発（ふたを飛ばして言う）→ 一人でぬるいお湯を飲む夜。
#   ほんとうは「となりにいてほしい」だけ。ドアをノックする音 → 君がふくれっつらで立っている → 二人で笑って、やかんの火を消す。
# のばす／切る: この曲は「切る」が主役。全員で叩いて止める・ドアを閉めるような無音。のばすのは、サビ別（本音）と静か（ひとりの夜）だけ。
# この曲だけのもの: ノックの3連打（全員の和音＋木をたたく音）。怒りの合図として何度も出て、最後の静かな場面では本物のノック（君が来た）になる。
# リズム: A＝デンボウ風（3・3・2 を少しずらす）／サビ＝ハーフの重いビート／早口＝トラップのハイハット／B2＝まばら。
# 歌詞: 曲名の言葉（沸点ノック）はそのまま歌わない。
from kp10_lib import *
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("52", "do", "沸点ノック（仮）", "Boiling-Point Knock", 96, 4, "F", "minor", "K-POP × カワイイ・フューチャーベース（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.06"
KA = Key("F", "minor"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

AA = ["Fm9", "Ebm9", "Dbmaj7", "C7sus4"]
CH = ["Dbmaj7", "Eb6", "Cm7", "Fm9", "Bbm9", "C7sus4", "Dbmaj7", "C7"]
scene("B1", 8, "pre", ["Fm9", "Gbmaj7", "Dbmaj7", "C7sus4"] * 2)
scene("A1", 16, "verse", AA * 4)
scene("サビ", 16, "chorus", CH * 2)
scene("サビb", 8, "chorus", ["Gbmaj7", "Ab6", "Fm9", "Fm9"] * 2)
scene("A2", 4, "verse", AA)
scene("早口", 10, "verse", ["Fm9", "Gbmaj7"] * 5)
scene("サビ別", 8, "chorus", ["Bbm9", "Cm7", "Dbmaj7", "Eb6"] * 2)
scene("B2", 16, "bridge", ["Dbmaj7", "Cm7", "Bbm9", "Ab6"] * 4)
scene("静か", 8, "bridge", ["Dbmaj7", "Cm7", "Bbm9", "Ab6"] * 2)
scene("A3", 16, "outro", AA * 4)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.28
SCL = {5, 7, 8, 10, 0, 1, 3}

D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
STB = [S.track(f"切る和音（ノコギリの短い音）{i + 1}", "lead", patch="kfbSawStab", volume=0.05, pan=(0, 0.3, -0.3)[i], reverb=0.12, duck=0.3, fx=[LP(4800)]) for i in range(3)]
SWL = [S.track(f"のばす和音（本音）{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.032, pan=-0.4 + 0.4 * i, reverb=0.32, fx=[LP(4600)]) for i in range(3)]
FML = S.track("FMピアノ（左手・低い和音）", "keys", patch="surgeKeysFmPiano1", volume=0.07, pan=-0.2, reverb=0.15, fx=[LP(2600)])
FMR = [S.track(f"FMピアノ（右手）{i + 1}", "keys", patch="surgeKeysFmPiano1", volume=0.05, pan=(0.12, 0.28, 0.2)[i], reverb=0.2, fx=[LP(5600)]) for i in range(3)]
PLK = S.track("短いプラック（いらだちの刻み）", "lead", patch="surgeNicePluck", volume=0.05, mono=True, pan=0.25, reverb=0.18, fx=[LP(5200), DL(0.5, 0.12, 0.2)])
PAD = [S.track(f"暗いパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.035, pan=(-0.3, 0.3, 0)[i], reverb=0.35, fx=[LP(3800)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.12, pan=0)
GRL = S.track("うなるベース（怒り）", "bass", patch="kfbGrowlBass", volume=0.055, pan=0, fx=[LP(2600)])
FXT = lambda name, v, pn=0.0, rv=0.2: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる・下がる）", 0.06, 0.1, 0.25), FXT("効果音の重ね2（逆回し・グリッチ・きらめき）", 0.05, -0.15, 0.3)])
KNK = FXT("ノック（木をたたく音）", 0.07, 0.0, 0.18)
CLAP = FXT("手びょうし", 0.05, 0.05, 0.22)
ROLL = FXT("ハイハットの細かい連打（トラップ）", 0.032, 0.2, 0.1)
NO = "." * 16


def stb(b, pat, center=65): chord_tracks(S, STB, b, pat, center)
def swell(b, center=63): chord_tracks(S, SWL, b, "x---------------", center)
def pad(b, center=60, pat="x---------------"): chord_tracks(S, PAD, b, pat, center)
def fmr(b, pat, center=67): chord_tracks(S, FMR, b, pat, center)
def fml(b, pat):
    r = low_root(S.chords[b], 41); FML.bar(b, grid(pat, lambda i: r + (7 if i % 8 >= 4 else 0)))
def sub(b, pat, octs=()):
    r = low_root(S.chords[b], 29); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def grl(b, pat, steps): walk(S, GRL, b, pat, steps, 41, SCL)
def plk(b, pat, steps): walk(S, PLK, b, pat, steps, 65, SCL)
def knock(b, at=0):
    """ノックの3連打: 16分おきに3つ（全員の和音＋木の音）"""
    p = "." * at + "X.X.X" + "." * (16 - at - 5); p = p[:16]
    stb(b, p.replace("X", "X"), 65); KNK.bar(b, (f"R:{at * 0.25:g} " if at else "") + "D6:0.25! R:0.25 D6:0.25! R:0.25 D6:0.5!" + (f" R:{(16 - at - 6) * 0.25:g}" if 16 - at - 6 > 0 else ""))
    return p


# ---- ドラム ----
KD = ["X.......X.......", "X.......X..x....", "X.....X.X.......", "X.......X...X..."]               # デンボウ風（A）
SD = ["...x..x....x..x.", "...x..x....x..xo", "...x..x....x..x.", "...x..x..x.x.xx."]
HD = ["x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.xxx.", "x.x.x.O.x.x.x.x.", "x.x.x.x.x.x....."]
KS = ["X.....X...X.....", "X.....X.X.X.....", "X..X..X...X.....", "X.....X...X.X.X."]                # サビ: ハーフの重いビート
HS = ["xxxxxxxxxxxxxxxx", "xoxoxoxoXoxoxoxo", "xxxxxxxxxxxxxxxx", "xoxoxoxoxoxo...."]
def dembow(b, i, cut=False):
    k, s, h = KD[i % 4], SD[i % 4], HD[i % 4]
    if cut: k, s, h = k[:12] + "....", s[:12] + "....", h[:12] + "...."
    D.set(b, k, s, h)
def heavy(b, i, cut=False):
    k, s, h = KS[i % 4], "........X.......", HS[i % 4]
    if cut: k, s, h = k[:12] + "....", s, h[:12] + "...."
    D.set(b, k, s, h); CLAP.bar(b, "R:2 B4:1 R:1")
    if i % 2 == 1 and not cut: ROLL.bar(b, "R:3 " + " ".join(["C#5:0.1667"] * 6))


# ================= 歌（1＝F4。この曲は C4〜E♭5）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); R_ = ("R", "", "")
SG.sing("B1", [("......x.xx.x.x--", "1 1 2 3 2", "まただよね"), ("x..x..x---------", "1 7, 5,", "へんじ"), ("......x.xx.x.x--", "1 1 2 3 4", "きどくだけ"), ("x..x..x---------", "3 2 1", "ついた"),
               ("......x.xx.x.x--", "3 3 4 5 4", "やくそくの"), ("x..x..x---------", "3 2 1", "じかん"), ("......x.xx.x.x--", "5 5 6 5 4", "とうにすぎ"), ("x..x..x---------", "3 2 1", "てるよ")])
SG.sing("A1", [("xx.x.xx.x.......", "5, 3 2 3 2 1", "わらってすます"), ("x..x..x---------", "2 3 1", "きみの"), ("xx.x.xx.x.x.....", "5, 4 3 4 5 4 3", "そのくせがほら"), ("x..x..x.x-------", "2 1 7, 1", "むかつく"),
               ("xx.x.xx.x.x.....", "1 6 5 4 3 4 5", "ふつふつとおと"), ("x..x..x---------", "4 3 2", "たてて"), ("xx.x.xx.x.x.....", "1 6 5 6 7 6 5", "むねのやかんが"), ("x..x..x.x-------", "4 3 2 1", "さけぶよ"),
               ("xx.x.xx.x.x.....", "5, 3 2 3 4 3 2", "がまんしたぶん"), ("x..x..x---------", "1 2 3", "だけね"), ("xx.x.xx.x.x.....", "5, 4 3 4 5 6 5", "あついじょうきが"), ("x..x..x---------", "4 3 2", "たまる"),
               ("xx.x.xx.x.x.....", "1 6 5 4 5 6 7", "もうがまんでき"), ("x..x..x---------", "6 5 4", "ないの"), R_, R_])
SG.sing("サビ", [("xx.x.xx.x.......", "7 6 5 4 3 4", "ふっとうてんの"), ("x..x..x---------", "5 4 3", "さきへ"), ("xx.x.xx.x.x.....", "7 6 5 6 7 6 5", "ふたをとばして"), ("x..x..x---------", "4 3 1", "いうよ"),
                ("xx.x.xx.x.x.....", "7 7 6 5 4 5 6", "ちゃんとみてよと"), ("x..x..x---------", "5 4 3", "さけぶ"), ("xx.x.xx.x.x.....", "7 6 5 4 3 2 1", "わたしのこえを"), ("x..x..x---------", "2 3 1", "きいて"),
                ("xx.x.xx.x.x.....", "7 6 5 4 3 4 5", "いいたいことが"), ("x..x..x---------", "5 4 3", "あふれ"), ("xx.x.xx.x.......", "7 6 5 6 7 6", "ゆげになってく"), ("x..x..x.x-------", "4 3 2 1", "しゅーしゅー"),
                ("xx.x.xx.x.......", "7 7 6 5 4 5", "のっくしてるの"), ("x..x..x---------", "5 4 3", "わかる"), ("xx.x.xx.x.x.....", "7 6 5 4 3 2 1", "こころのとびら"), ("x..x..x---------", "2 3 1", "あけて")])
SG.sing("サビb", [("xx.x.x..........", "1 6 6 5", "どんどん"), ("xx.x.x..........", "1 6 6 7", "どんどん"), ("xx.x.xx.x.x.....", "1 6 5 4 3 4 5", "たたいてるのに"), ("x..x..x---------", "3 2 1", "なんで"),
                 ("xx.x.x..........", "1 6 6 5", "どんどん"), ("xx.x.x..........", "1 6 6 7", "どんどん"), ("xx.x.xx.x.......", "1 6 5 6 7 6", "ほうっておくの"), ("x-----x---------", "5 4", "ねえ")])
SG.sing("A2", [("x.x.xx.xx-------", "3 3 3 3 3 7", "いいかげんに"), ("x..x..x---------", "6 5 4", "してよ"), ("x.x.xx.xx-------", "4 4 4 4 4 7", "もうしらない"), ("x-----x---------", "6 5", "から")])
SG.sing("早口", [("............x-x-", "3 3", "だい"), ("x.xxx.xx.x.x....", "3 3 3 2 1 2 3 4", "たいいつもあとま"), ("x.xxx.xx.x.x....", "5 4 3 3 2 1 2 3", "わしわたしはつぎ"), ("xx.x.xx.x.......", "4 4 3 2 1 2", "のつぎのつぎ"),
                ("............x-x-", "3 3", "すま"), ("xx.x.xx.x.x.....", "3 3 3 2 1 2 3", "ほばかりみてる"), ("x.xxx.xx.x.x....", "5 4 3 3 2 1 2 3", "きみのよこがおに"), ("xx.x.xx.........", "4 4 3 2 1", "はなしかけ"),
                ("xx.x.xx.x.x.....", "1 2 3 4 5 6 7", "てもかえるのは"), ("x-----x---------", "6 5", "うん")])
SG.sing("サビ別", [("xx.x.xx.x.......", "7 6 5 4 3 2", "おこってるのは"), ("x..x..x---------", "4 3 2", "すきだ"), ("xx.x.xx.x.......", "7 6 5 6 5 4", "からだってこと"), ("x-----x---------", "3 1", "しって"),
                  ("xx.x.xx.x.x.....", "7 7 6 5 4 5 6", "さめるまえにね"), ("x..x..x.x-------", "5 4 3 2", "きづいて"), ("xx.x.xx.x.x.....", "7 6 5 4 3 2 1", "ゆげのむこうで"), ("x..x..x---------", "2 3 1", "まつよ")])
SG.sing("B2", [("xx.x.xx.........", "5 4 3 2 1", "ぬるくなった"), ("x-----x---------", "2 3", "おゆ"), ("xx.x.xx.x.......", "5 4 3 4 5 6", "ひとりでのむ"), ("x-----x---------", "5 4", "よる"),
               ("xx.x.xx.x.......", "3 4 5 6 5 4", "ほんとうはね"), ("x-----x---------", "3 2", "ただ"), ("xx.x.xx.x.......", "4 5 6 7 6 5", "となりにいて"), ("x..x..x---------", "4 3 2", "ほしい"),
               ("xx.x.xx.x.......", "5 4 3 2 1 2", "いえないから"), ("x-----x---------", "2 3", "こえ"), ("xx.x.xx.x.......", "5 4 3 4 5 6", "とがらせてた"), ("x-----x---------", "5 4", "だけ"),
               ("xx.x.xx.........", "3 4 5 6 5", "ごめんねって"), ("x-----x---------", "3 2", "まだ"), ("xx.x.xx.x.......", "4 5 6 7 6 5", "いえないまま"), ("x---------------", "4", "ね")])
SG.sing("静か", [(".......x.x.xx...", "5 6 5 4", "しずかな"), ("x..x............", "3 2", "へや"), (".......x.x.xx...", "5 6 7 6", "とけいの"), ("x..x............", "5 4", "おと"),
                ("......x.xx.x.x--", "5 6 7 6 5", "こんこんと"), ("x..x..x---------", "4 3 2", "どあが"), (".......x.x.x----", "1 2 3", "なってる"), R_])
SG.sing("A3", [("x.x.xx.x--------", "3 3 3 3 7", "どああけた"), ("x..x..x---------", "6 5 4", "きみが"), ("x.x.xx.x--------", "4 4 4 4 7", "ふくれてる"), ("x..x..x---------", "6 5 3", "わたし"),
               ("x.x.xx.x--------", "3 3 3 3 6", "わらいだす"), ("x..x..x---------", "5 4 3", "ふたり"), ("x.x.xx.x--------", "5 5 5 5 7", "やかんのひ"), ("x..x..x---------", "6 5 4", "けした"),
               ("x.x.xx.x--------", "3 3 3 3 6", "ゆげのあと"), ("x..x..x---------", "5 4 3", "のこる"), ("x.x.xx.x--------", "4 4 4 4 7", "あたたかさ"), ("x..x..x---------", "6 5 4", "だけね"), R_, R_, R_, R_])
assert not SG.BAD, SG.BAD


# ================= 伴奏 =================
CUTS = ["X..X..X...X..X..", "X..X..X.X.......", "X..X..X...X..X..", "X.X.X..........."]               # サビの切る和音（4小節め＝ノック）
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "B1":                                                         # 低いベース1音だけ → いらだちの刻みが入ってくる
        sub(b, "x---------------")
        if i >= 2: grl(b, "x..x....x..x....", "0 0 0 1")
        if i >= 4: plk(b, "..x...x...x.x...", ("0 2 1 0", "0 2 3 2")[i % 2]); D.set(b, NO, "........x.......", "..x...x...x...x.")
        if i >= 6: fmr(b, "x-------........", 66)
        if last: knock(b, 10); FXB.add(b, 0, "riser", 2)
    elif n in ("A1", "A2"):                                               # デンボウ風。プラックの刻みとうなるベース
        cut = (n == "A1" and i >= 14) or (n == "A2" and last)
        if n == "A1" and i >= 14:                                         # ノックの合図を2回
            knock(b, 0); knock(b, 0) if False else None; D.set(b, "X.X.X...........", "X.X.X...........", NO); sub(b, "X.X.X...........")
            if i == 15: FXB.add(b, 2, "rev", 2)
            continue
        dembow(b, i, cut=cut); sub(b, "X-......X-......" if i % 2 == 0 else "X-....X.X-......")
        grl(b, "x..x..x.x..x..x.", ("0 0 1 0 0 0 a 0", "0 0 2 1 0 0 1 2")[i % 2])
        plk(b, "x.x...x.x.x...x." if i % 4 != 3 else "x.x...x.x.x.x.x.", ("0 2 4 2 1 0", "0 2 4 5 4 2", "4 2 1 0 1 2", "0 1 2 4 5 4 2 1")[i % 4])
        fml(b, "x-------x-------")
        if i % 4 == 0: FXB.add(b, 0, "glitch", 0.25)
        if n == "A2" and last: knock(b, 12)
    elif n in ("サビ", "サビb"):                                           # 爆発: ハーフの重いビート、和音を切って叩きつける
        if n == "サビ":
            pat = CUTS[i % 4]
            if i % 4 == 3: knock(b, 0); heavy(b, i, cut=False); D.set(b, "X.X.X.....X.....", "X.X.X...X.......", NO)
            else: stb(b, pat, 66); heavy(b, i)
        else:
            if i % 4 in (0, 1): stb(b, "X.X.X.X.........", 66); D.set(b, "X.X.X.X.........", "X.X.X.X.........", NO)
            else: stb(b, "X..X..X...X..X..", 66); heavy(b, i, cut=last)
        sub(b, "X-----X---X-----" if i % 2 == 0 else "X-----X.X.X-----", octs=(6,))
        grl(b, "x.....x...x..x..", ("0 0 0 1", "0 0 a 0")[i % 2]); pad(b, 60); fmr(b, "....x.......x...", 68)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if n == "サビ" and i == 8: crash(D, b, "C2", 4)
        if last and n == "サビb": FXB.add(b, 2, "glitch", 0.5); FXB.add(b, 2, "rev", 2)
    elif n == "早口":                                                     # まくしたてる: トラップのハイハットと3連の連打
        D.set(b, ("X......X..X.....", "X..X......X..X..")[i % 2], "........X.......", "xxxxxxxxxxxxxxxx" if i % 2 == 0 else "xoxoXoxoxoxoXoxo")
        if i % 2 == 1: ROLL.bar(b, "R:3 " + " ".join(["C#5:0.0833"] * 12))
        sub(b, "X-......X-....X-"); grl(b, "x..x....x..x..x.", "0 0 1 0 0 0 a")
        plk(b, "x.x.x.x.........", ("0 2 4 2", "4 2 1 0")[i % 2])
        if i == 0: knock(b, 0); crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "サビ別":                                                   # 本音: ここだけのばす（ふくらむ和音）。刻みは裏の1打だけ
        swell(b, 63); pad(b, 62); fmr(b, "x---------------", 67); fml(b, "x-------x-------")
        D.set(b, "X.........X.....", "........X.......", "x.x.x.x.x.x.x.x."); CLAP.bar(b, "R:2 B4:1 R:1")
        sub(b, "x---------------" if i % 2 == 0 else "x-------x-------", octs=(8,))
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1); crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "down", 4)
    elif n == "B2":                                                       # ひとりの夜: まばら。後半からキックが戻る
        fmr(b, "x---------------" if i % 2 == 0 else "x-------........", 66); fml(b, "x---------------")
        if i >= 4: sub(b, "x---------------")
        if i >= 8: D.set(b, "X.......X.......", "........x.......", "..x...x...x...x."); plk(b, "......x.......x.", "0 2")
        if i % 4 == 3: FXB.add(b, 2, "kiradn", 2)
        if last: FXB.add(b, 0, "down", 4)
    elif n == "静か":                                                     # 静かな部屋 → 本物のノック（君が来た）
        pad(b, 60); fmr(b, "x---------------" if i % 2 == 0 else NO, 66)
        if i == 4: KNK.bar(b, "R:2 D6:0.25 R:0.25 D6:0.25 R:0.25 D6:0.5 R:0.5")
        if i == 6: KNK.bar(b, "R:2 D6:0.25! R:0.25 D6:0.25! R:0.25 D6:0.5! R:0.5"); FXB.add(b, 2, "rev", 2)
        if last: swell(b, 63); FXB.add(b, 0, "riser", 4)
    elif n == "A3":                                                       # 二人で笑う → 楽器が4小節ずつ抜けて、うなるベース1つが残る
        grl(b, "x..x..x.x..x..x.", ("0 0 1 0 0 0 a 0", "0 0 2 1 0 0 1 2")[i % 2])
        if i < 12: sub(b, "X-......X-......")
        if i < 8: dembow(b, i)
        if i < 4: plk(b, "x.x...x.x.x...x.", ("0 2 4 2 1 0", "0 2 4 5 4 2")[i % 2]); fmr(b, "....x.......x...", 68); pad(b, 60)
        if i < 8: fml(b, "x-------x-------")
        if i == 0: crash(D, b, "C2", 4); FXB.add(b, 0, "impact", 2)
        if i in (4, 8, 12): FXB.add(b, 0, "kiradn", 2)
S.fade_out = 0
S.desc = ("仮: 重音テト（クリア）の K-POP × カワイイ・フューチャーベース（ヘ短調・96・約4分35秒）。返事が来なくて胸のやかんが沸騰する「怒」の歌。"
          "全員で叩いて止める「切る」が主役。ノックの3連打（和音＋木の音）が怒りの合図で、最後は本物のノックになる。低いベース1音で始まり、楽器が抜けてベースだけが残る。自作")
FXB.write()
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "clear", gains={"B1": 1.5, "静か": 5.0, "B2": 1.0}, swing=0.06, feel="tight")
