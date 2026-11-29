# KP 08「スノードーム・ハイウェイ」（仮）Snow Globe Highway — 重音テト（クリア）のボカロ。K-POP × Kawaii future bass（ブレイクビート）。4分の4・150・嬰ヘ長調。174小節・約4分38秒。
# 2026-11-30 人間「ボカロ、k popを10曲…春夏秋冬で4種類…」→ 8曲め「冬」。
# 形: くじ（form_dice.py --skeleton 3088 285 150）の骨組みのまま。始まり＝ベルだけ（くじの「効果音→すぐA」は喜と同じなので変えた）／終わり＝新しい旋律を最後に1回だけ歌って終わる。
#   雪（サビ0 8・4小節のばす長い句 → ベルと歌だけ）→ フック1（6）→ サビa（8・まん中から）→ ソロ1（8）→ ドロップ1（12）→ 早口1（4）→ ドロップ2（12）
#   → A1（8・まん中から）→ サビb（10・高い音から下りる）→ 早口2（4・低い音から跳ぶ）→ フック2（12）→ ソロ2（12）→ サビ別（16・5小節の句）
#   → フック3（12）→ 早口3（6・2小節の句）→ A2（6・休みから入ってのばす）→ 立ち上げ（8）→ 新（10・高い音から下りる）→ A3（12・最後に新しい旋律を1回）
# 物語: 雪の夜、高速道路を走る車の窓。外の光が流れていく。どこかで同じ雪を見ている君 → 降りつもる雪の中の街は、ガラスの中で回るスノードームのよう
#   → 振り向くと、うしろの窓に君がいた → 白い息が重なる → 雪がやんでもこの夜を忘れない → 最後に1回だけ「おやすみね」。
# のばす／切る: 速いブレイクビート（ハイハットとスネアのゴーストで細かく切る）の上で、のばす和音とパッドが雪のように漂う。
# この曲だけのもの: 半分の速さで重いサビ（キックとスネアはゆっくり）と、倍の速さのハイハット・ブレイクビートが同時に鳴る。雪が降る音（kawaiiFx の雪のきらめき）。
# 歌詞: 曲名の言葉（スノードーム・ハイウェイ）はそのまま歌わない。
from kp10_lib import *
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("58", "fuyu", "スノードーム・ハイウェイ（仮）", "Snow Globe Highway", 150, 4, "F#", "major", "K-POP × カワイイ・フューチャーベース（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
KA = Key("F#", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

CH = ["Bmaj9", "C#6", "A#m7", "D#m9", "G#m9", "C#7sus4", "F#maj9", "E6"]
HK = ["F#maj9", "D#m9", "Bmaj9", "C#6"]
DR = ["D#m9", "Bmaj7", "F#maj7", "C#6"]
scene("雪", 8, "chorus", ["Bmaj9", "Bmaj9", "A#m7", "A#m7", "G#m9", "G#m9", "C#7sus4", "C#7sus4"])
scene("フック1", 6, "drop", HK + ["Bmaj9", "C#7sus4"])
scene("サビa", 8, "chorus", CH)
scene("ソロ1", 8, "solo", HK * 2)
scene("ドロップ1", 12, "drop", DR * 3)
scene("早口1", 4, "verse", ["G#m9", "C#6", "G#m9", "C#6"])
scene("ドロップ2", 12, "drop", DR * 3)
scene("A1", 8, "verse", ["F#maj7", "D#m9", "G#m9", "C#6"] * 2)
scene("サビb", 10, "chorus", CH + ["Bmaj9", "C#7sus4"])
scene("早口2", 4, "verse", ["G#m9", "C#6", "G#m9", "C#6"])
scene("フック2", 12, "drop", HK * 3)
scene("ソロ2", 12, "solo", HK * 3)
scene("サビ別", 16, "chorus", ["Emaj7", "F#6", "D#m9", "G#m9"] * 4)
scene("フック3", 12, "drop", HK * 3)
scene("早口3", 6, "verse", ["G#m9", "C#6"] * 3)
scene("A2", 6, "verse", ["F#maj7", "D#m9", "G#m9", "C#6", "Bmaj9", "C#7sus4"])
scene("立ち上げ", 8, "pre", ["G#m9", "A#m7", "Bmaj9", "C#7sus4"] * 2)
scene("新", 10, "chorus", CH + ["Bmaj9", "C#7sus4"])
scene("A3", 12, "outro", ["F#maj7", "D#m9", "G#m9", "C#6"] * 2 + ["Bmaj9", "C#6", "F#maj9", "F#maj9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
SCL = {6, 8, 10, 11, 1, 3, 5}

D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
BEL = S.track("ベル（雪の夜の旋律）", "lead", patch="kfbBrightBells", volume=0.065, pan=0.25, reverb=0.4, fx=[LP(7000), DL(1.0, 0.3, 0.45)])
GPR = [S.track(f"ガラスのピアノ（右手）{i + 1}", "keys", patch="surgeKeysAliasGlassPiano2", volume=0.05, pan=(-0.1, 0.15, 0.3)[i], reverb=0.3, fx=[LP(6500)]) for i in range(3)]
GPL = S.track("ガラスのピアノ（左手）", "keys", patch="surgeKeysAliasGlassPiano2", volume=0.06, pan=-0.25, reverb=0.25, fx=[LP(3000)])
SWL = [S.track(f"漂うふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.032, pan=-0.4 + 0.4 * i, reverb=0.38, fx=[LP(5000)]) for i in range(3)]
CUT = [S.track(f"切る和音{i + 1}", "lead", patch="kfbSupersaw", volume=0.036, pan=(0, 0.35, -0.35)[i], reverb=0.2, duck=0.35, fx=rack_supersaw(lp=5200, wide=0.45)) for i in range(3)]
PAD = [S.track(f"雪のパッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.04, pan=(-0.3, 0.3, 0)[i], reverb=0.42, fx=[LP(6500)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.11, pan=0)
RSE = S.track("うねるベース（ブレイクビートの下）", "bass", patch="surgeBassModernDirtyFat", volume=0.045, pan=0, fx=[LP(1600)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる・下がる）", 0.055, 0.1, 0.3), FXT("効果音の重ね2（雪のきらめき・逆回し・グリッチ）", 0.045, -0.15, 0.4)])
ROLL = FXT("ハイハットの細かい連打", 0.03, 0.2, 0.12)
NO = "." * 16
FXK["snow"] = "A6"


def gpr(b, pat, center=70): chord_tracks(S, GPR, b, pat, center)
def gpl(b, pat):
    r = low_root(S.chords[b], 42); GPL.bar(b, grid(pat, lambda i: r + (12 if i >= 8 else 0)))
def swell(b, center=66): chord_tracks(S, SWL, b, "x---------------", center)
def cut(b, pat, center=69): chord_tracks(S, CUT, b, pat, center)
def pad(b, center=64, pat="x---------------"): chord_tracks(S, PAD, b, pat, center)
def sub(b, pat, octs=()):
    r = low_root(S.chords[b], 30); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def rse(b, pat, steps): walk(S, RSE, b, pat, steps, 30, SCL)
def bel(b, mel): BEL.bar(b, KA.mel(mel, oct=5))
def snow(b): FXB.add(b, 0, "snow", 4)
BELLS = ["5:1 6:1 1':2", "2':1 1':1 6:2", "5:1 3':1 2':2", "1':4", "3':1 2':1 1':1 6:1", "5:2 6:2", "1':1 2':1 3':2", "2':4"]
# ブレイクビート（速い・細かく切る）／半分の速さで重いサビ（キック・スネアはゆっくり、ハイハットは倍）
KB = ["X.X.......X.....", "X.........X.X...", "X.X.......X..X..", "X.........X....."]
SB = ["....X..o.o..X..o", "....X..o....X.o.", ".o..X..o.o..X..o", "....X..o.o..XoXX"]
HB = ["x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x....."]
def brk(b, i, last=False, hats=True):
    k, s, h = KB[i % 4], SB[i % 4], HB[i % 4] if hats else NO
    if last: k, s, h = k[:12] + "....", s[:12] + "XXXX", h[:12] + "...."
    D.set(b, k, s, h)
def heavy(b, i):
    D.set(b, ("X...........X...", "X.........X.....")[i % 2], "........X.......", "xxxxxxxxxxxxxxxx" if i % 2 == 0 else "xoxoXoxoxoxoXoxo")
    if i % 4 == 3: ROLL.bar(b, "R:3 " + " ".join(["C#5:0.125"] * 8))


# ================= 歌（1＝F#3。この曲は A#3〜D#5。クリア）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
L7 = "x-x-x---x-x-x-x-"; L6 = "x-x-x---x-x-x---"; L5 = "x-x-x---x-x-----"
SG.sing("雪", [("x---x---x-------", "5 6 1'", "ゆきが"), ("x---------------", "3'", "ふ"), ("x-------x-------", "2' 1'", "るよ"), R_,
              ("x---x---x-------", "5 6 2'", "しろく"), ("x---------------", "3'", "そ"), ("x-------x-------", "2' 1'", "まる"), R_])
SG.sing("サビa", [(".......x-x-x-xx-", "5 6 1' 2' 1'", "まどのそと"), ("x---x-x---------", "6 5 3", "ひかり"), (".......x-x-x-xx-", "5 6 1' 3' 2'", "ながれてく"), ("x---x-----------", "1' 6", "よる"),
                 (".......x-x-x-xx-", "6 1' 2' 3' 2'", "はしりだす"), ("x---x-x---------", "1' 6 5", "みちを"), (".......x-x-x-xx-", "5 6 1' 2' 3'", "ゆきのなか"), ("x---------------", "2'", "へ")])
SG.sing("早口1", [(".......x-x-x-x--", "3 5 6 5", "かじかむ"), ("x-x-------......", "5 3", "ゆび"), (".......x-x-x-xx-", "3 5 6 1' 6", "いきをはく"), ("x-x-------......", "5 6", "しろ")])
SG.sing("A1", [(".......x-x-x-x--", "5 6 1' 6", "ねえきみ"), ("x---x-x---------", "6 5 3", "はいま"), (".......x-x-x-xx-", "5 6 1' 2' 1'", "どこにいる"), ("x---------------", "6", "の"),
              (".......x-x-x-xx-", "3 5 6 1' 6", "おなじゆき"), ("x---x-x---------", "6 5 3", "みてる"), (".......x-x-x----", "5 6 1'", "かなって"), R_])
SG.sing("サビb", [(L7, "5' 4' 3' 2' 1' 6 1'", "ふりつもるゆき"), ("x---x-x---------", "2' 1' 6", "のなか"), (L7, "5' 4' 3' 2' 1' 2' 3'", "まちのあかりが"), ("x---x-x---------", "2' 1' 6", "とけて"),
                 (L7, "4' 3' 2' 1' 6 5 6", "がらすのなかで"), ("x---x-x---------", "1' 2' 3'", "まわる"), (L7, "5' 4' 3' 2' 1' 6 5", "ふたりのせかい"), ("x---x-x---------", "6 1' 2'", "みたい"),
                 (L7, "4' 3' 2' 1' 2' 3' 4'", "とじこめたいよ"), R_])
SG.sing("早口2", [(L6, "3 1' 6 5 6 1'", "ろうそくのひ"), ("x---x-x-x-------", "2' 1' 6 5", "ちいさく"), (L6, "3 1' 6 5 6 2'", "ともるこころ"), R_])
SG.sing("サビ別", [("x---x---x---x-x-", "3 5 6 1' 2'", "ふりむいて"), ("x---------------", "1'", "ね"), ("x---x---x-x-x-x-", "3 5 6 1' 2' 3'", "うしろのまど"), ("x---x-x---------", "2' 1' 6", "みたら"), R_,
                  ("x---x---x-x-x-x-", "5 6 1' 2' 3' 2'", "きみがいたよ"), ("x-------x-------", "1' 6", "ほら"), ("x---x---x---x---", "5 6 1' 4'", "てをふって"), ("x---x-x---------", "3' 2' 1'", "いるの"), R_,
                  ("x---x---x-x-x-x-", "5 6 1' 2' 3' 2'", "ゆきのなかで"), ("x---------------", "2'", "ね"), ("x---x---x---x-x-", "5 6 1' 2' 4'", "かけよるよ"), ("x---------------", "3'", "ね"),
                  ("x---x-x---------", "2' 1' 6", "いまね"), R_])
SG.sing("早口3", [(L5, "5 5 6 5 3", "さむいけど"), ("x---x-x---------", "5 6 1'", "わらう"), (L6, "6 6 1' 6 5 3", "しろいいきが"), ("x---x-x-x-------", "5 6 1' 2'", "かさなる"),
                 (L6, "1' 1' 2' 1' 6 5", "てぶくろごし"), ("x---x-x---------", "6 1' 2'", "のてと")])
SG.sing("A2", [("...x-x-x-x-x----", "3 5 6 1' 6", "あたたかい"), ("x---------------", "5", "ね"), ("...x-x-x-x-x----", "3 5 6 2' 1'", "ふゆのよる"), ("x---------------", "6", "に"),
              ("...x-x-x-x-x-x--", "5 6 1' 2' 3' 2'", "であえたこと"), R_])
SG.sing("新", [(L7, "6' 5' 4' 3' 2' 1' 2'", "ゆきがやんでも"), ("x-------x-------", "3' 1'", "きっと"), (L7, "5' 4' 3' 2' 1' 6 1'", "このよるのこと"), ("x---x---x---x-x-", "2' 3' 4' 3' 2'", "わすれない"),
              (L7, "6' 5' 4' 3' 2' 1' 6", "はるがきてもね"), ("x---x-x---------", "1' 2' 3'", "きみと"), (L7, "5' 4' 3' 2' 3' 4' 5'", "まどのそとみて"), ("x---x-x---------", "4' 3' 2'", "いたい"), R_, R_])
SG.sing("A3", [(L6, "3 1' 7 6 5 3", "よるのみちを"), ("x---x-x---------", "3 5 6", "はしる"), (L6, "3 2' 1' 6 5 6", "ひかりのつぶ"), ("x---x-x---------", "6 5 3", "ゆきの"),
               (L7, "5 3' 2' 1' 6 1' 2'", "なかでかがやく"), ("x---x-x---------", "1' 6 5", "ふたり"), (L6, "3 1' 7 6 5 3", "ゆめのなかの"), ("x---x-x---------", "3 5 6", "ような"), R_,
               ("x---x---x---x---", "1' 4' 3' 6'", "おやすみ"), ("x---------------", "5'", "ね"), R_])
assert not SG.BAD, SG.BAD


# ================= 伴奏 =================
CP = ["X..X..X...X..X..", "..X..X..X...X...", "X..X..X...X..X..", "X.X.X...X.X.X..."]
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "雪":                                                         # ベルだけ（と歌）→ 雪のパッドがふえる
        bel(b, BELLS[i]); snow(b) if i % 2 == 0 else None
        if i >= 4: pad(b, 62)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("フック1", "フック2", "フック3"):                            # 歌なしのフック: ブレイクビートで切る和音、ベルの旋律
        brk(b, i, last=last); cut(b, CP[i % 4], 69); sub(b, "X-....X...X-....", octs=(6,)); rse(b, "x.....x...x..x..", "0 0 4 2")
        bel(b, BELLS[i % 8]) if i % 2 == 0 else None
        if n == "フック3": pad(b, 64)
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if i == 8: crash(D, b, "C2", 4)
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("サビa", "サビb", "新"):                                     # 半分の速さで重いサビ ＋ 倍の速さのハイハット。のばす和音が漂う
        heavy(b, i); swell(b, 66); pad(b, 64); gpl(b, "x-------x-------"); sub(b, "x-----------x---" if i % 2 == 0 else "x---------x-----")
        if i % 2 == 1: gpr(b, "....x.......x...", 72)
        if i % 4 == 3: bel(b, BELLS[(i // 4 + 3) % 8])
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if i in (4, 8): crash(D, b, "C2", 4)
        if last and n != "新": FXB.add(b, 0, "down", 3)
        if i % 4 == 0: snow(b)
    elif n in ("ソロ1", "ソロ2"):                                           # ソロ: ガラスのピアノの右手とベルのかけ合い、ブレイクビート
        brk(b, i, last=last); gpl(b, "x-----x-x-------"); sub(b, "X-----x-x-------"); pad(b, 62)
        t = sorted(voice(S.chords[b], 76, 4)); seq = t + [x + 12 for x in t]
        sh = ([0, 2, -1, 4, 3, -1, 5, 4, 6, -1, 5, 7, -1, 6, 4, -1], [7, -1, 6, 4, -1, 5, 3, -1, 4, 2, -1, 3, 1, -1, 0, -1], [0, 1, 2, -1, 4, 5, -1, 6, -1, 7, 6, 5, -1, 4, -1, 3])[i % 3]
        line = " ".join("R:0.25" if x < 0 else f"{N(seq[x])}:0.25" for x in sh)
        (GPR[0] if i % 2 == 0 else BEL).bar(b, line)
        if i == 0: crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("ドロップ1", "ドロップ2"):                                    # ドロップ: うねるベースとブレイクビート、切る和音は少なく
        brk(b, i, last=last); rse(b, "x..x..x...x.x...", ("0 0 1 0 4", "0 0 a 0 2")[i % 2]); sub(b, "X..X..X...X.X...")
        cut(b, "X...........X..." if i % 2 == 0 else NO, 68); pad(b, 62) if n == "ドロップ2" else None
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if i % 4 == 2: FXB.add(b, 0, "glitch", 0.25)
        if last: FXB.add(b, 0, "down", 3)
    elif n in ("早口1", "早口2", "早口3"):                                   # 早口: ハイハットだけのブレイク、ピアノの左手
        brk(b, i, hats=True); gpl(b, "x-------x-------"); sub(b, "x-------x-------")
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("A1", "A2"):                                               # 窓の外: ブレイクビートを軽く（スネアはゴーストだけ）、ガラスのピアノ
        D.set(b, KB[i % 4], SB[i % 4].replace("X", "x"), "x.x.x.x.x.x.x.x."); gpr(b, "x-----x---x-----", 70); gpl(b, "x-------x-------"); sub(b, "x---------------"); pad(b, 61)
        if i % 4 == 1: snow(b)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "サビ別":                                                   # 振り向く: のばす和音とパッドが主役、ブレイクビートは軽く
        swell(b, 65); pad(b, 63); gpl(b, "x-------x-------"); D.set(b, "X.........X.....", "....x.......X...", "x.x.x.x.x.x.x.x.")
        sub(b, "x---------------" if i % 2 == 0 else "x-------x-------")
        if i % 5 == 4: bel(b, BELLS[i % 8])
        if i in (0, 5, 10): FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4); snow(b)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "立ち上げ":                                                 # 上がる: ピアノの8分 → 16分、最後の1拍は無音
        gpr(b, "x.x.x.x.x.x.x.x." if i < 4 else "xxxxxxxxxxxxxxxx" if i < 7 else "xxxxxxxxxxxx....", 68 + i); sub(b, "x---x---x---x---" if i < 7 else "x---x---x---....", octs=(4, 12))
        D.set(b, "X...X...X...X..." if i < 7 else "X...X...X.......", "....X.......X..." if i < 4 else "x.x.x.x.x.x.x.x." if i < 6 else "xxxxxxxxxxxxxxxx" if i < 7 else "xxxxxxxxxxxx....", "x.x.x.x.x.x.x.x." if i < 4 else NO)
        if i >= 4: swell(b, 63 + i)
        if i == 6: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 0, "riser", 3); FXB.add(b, 0, "rev", 3)
    elif n == "A3":                                                       # 夜の道: ブレイクビート → 最後の新しい旋律はベルとパッドだけ
        if i < 8:
            brk(b, i); gpr(b, "x-----x---x-----", 70); gpl(b, "x-------x-------"); sub(b, "x-------x-------"); rse(b, "x.....x...x.....", "0 0 4")
            if i == 0: crash(D, b, "C2", 4)
        else:
            pad(b, 62); gpl(b, "x---------------") if i < 11 else None
            if i == 8: snow(b)
            if i == 10: bel(b, "R:2 5:1 1':1")
S.fade_out = 0
S.desc = ("仮: 重音テト（クリア）の K-POP × カワイイ・フューチャーベース（嬰ヘ長調・150・約4分38秒）。雪の夜の高速道路、窓の外の光とガラスの中のような街の「冬」の歌。"
          "速いブレイクビートで細かく切り、のばす和音が雪のように漂う。半分の速さの重いサビに倍の速さのハイハット。ベルだけで始まり、最後に新しい旋律を1回歌って終わる。自作")
FXB.write()
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "clear", gains={"雪": 2.0}, swing=0.0, feel="tight")
