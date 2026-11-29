# KP 10「最後の約束」（仮）The Last Promise — 重音テト（クリア）のボカロ。K-POP（バラード → ダンス）× Kawaii future bass。4分の4・84・変イ長調 → 最後のサビからイ長調。100小節・約4分46秒。
# 2026-11-30 人間「ボカロ、k popを10曲…最後の約束で1種類」→ 10曲め。
# 形: くじ（form_dice.py --skeleton 3100 285 84）の骨組みのまま。始まり＝最後のサビの旋律を別の楽器（オルゴール）で先に聞かせる／終わり＝始まりと同じ旋律（オルゴール）にもどって終わる。
#   約束の旋律（ドロップ1 8）→ 前夜（静か1 16・休みから入ってのばす）→ ドロップ2（12）→ フック（6）→ 秘密基地（静か2 8・3小節の句）→ A（6・高い音から下りる）
#   → 思い出（サビ別12・2小節の句）→ 約束（サビ16・まん中から・イ長調へ上がる）→ ありがとう（静か3 8・4小節のばす）→ またね（A倍8・1拍早く食う → オルゴール）
# 物語: 遠くの町へ行く前の夜。いつもより星がきれい → 二人で見た空、内緒の秘密基地 → 口にしたらこぼれそうな言葉のかわりに、指をからめる
#   → 数えても足りない思い出、涙はしまっておく → 「いつかまたここで会おう」と約束する → ありがとう、出会えたこと → また会う日まで。
# のばす／切る: 前半（ドロップ1〜サビ別）はバラードで、のばす音（ピアノ・オルゴールのやまびこ・ふくらむ和音）が主役。サビで半音上がってからはダンスになり、和音を16分で切って刻む。
# この曲だけのもの: 約束の旋律（オルゴール）。曲のはじめと終わりで同じ旋律（終わりは半音上のイ長調）が鳴る。
# 歌詞: 曲名の言葉（最後の約束）はそのまま歌わない（「やくそく」は使う）。
from kp10_lib import *
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("60", "yakusoku", "最後の約束（仮）", "The Last Promise", 84, 4, "Ab", "major", "K-POP（バラード → ダンス）× カワイイ・フューチャーベース（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.12"
KA = Key("Ab", "major"); KB_ = Key("A", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

CHA = ["Dmaj7", "E6", "C#m7", "F#m9", "Bm9", "E7sus4", "Amaj9", "Fmaj7"]                     # イ長調のサビ
scene("約束の旋律", 8, "drop", ["Dbmaj7", "Eb6", "Cm7", "Fm9"] * 2)
scene("前夜", 16, "bridge", ["Abmaj9", "Fm9", "Dbmaj7", "Eb6"] * 4)
scene("ドロップ2", 12, "drop", ["Fm9", "Dbmaj7", "Abmaj7", "Eb6"] * 3)
scene("フック", 6, "drop", ["Dbmaj9", "Eb6", "Cm7", "Fm9", "Dbmaj9", "Eb7sus4"])
scene("秘密基地", 8, "bridge", ["Dbmaj7", "Cm7", "Bbm9", "Ab"] * 2)
scene("A", 6, "verse", ["Abmaj7", "Cm7", "Dbmaj9", "Dbm6", "Abmaj7", "Eb7sus4"])
scene("思い出", 12, "chorus", ["Bbm9", "Eb6", "Cm7", "Fm9"] * 2 + ["Dbmaj9", "Eb6", "E7sus4", "E7sus4"])
scene("約束", 16, "chorus", CHA * 2)
scene("ありがとう", 8, "bridge", ["Dmaj7", "C#m7", "Bm9", "A"] * 2)
scene("またね", 8, "outro", ["Amaj7", "C#m7", "Dmaj9", "Dm6", "Amaj7", "E7sus4", "Amaj9", "Amaj9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.28
KEYUP = S.sc("約束")[0]
SCA = {8, 10, 0, 1, 3, 5, 7}; SCB = {9, 11, 1, 2, 4, 6, 8}
def scl(b): return SCB if b >= KEYUP else SCA

D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
MB = S.track("オルゴール（約束の旋律）", "lead", patch="kfbMusicBox", volume=0.07, pan=0.2, reverb=0.4, fx=[LP(6500), DL(0.75, 0.25, 0.4)])
EPR = [S.track(f"エレピ（右手）{i + 1}", "keys", patch="kfbGlassEp", volume=0.055, pan=(-0.05, 0.2, 0.32)[i], reverb=0.3, fx=[LP(6500), {"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.3}]) for i in range(3)]
EPL = S.track("エレピ（左手）", "keys", patch="kfbGlassEp", volume=0.065, pan=-0.22, reverb=0.25, fx=[LP(3000)])
SWL = [S.track(f"のばすふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.032, pan=-0.4 + 0.4 * i, reverb=0.38, fx=[LP(4800)]) for i in range(3)]
CUT = [S.track(f"16分で切る和音（ダンス）{i + 1}", "lead", patch="kfbSupersaw", volume=0.04, pan=(0, 0.35, -0.35)[i], reverb=0.22, duck=0.35, fx=rack_supersaw(lp=5400, wide=0.45)) for i in range(3)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.04, pan=(-0.3, 0.3, 0)[i], reverb=0.42, fx=[LP(6000)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.12, pan=0)
BAS = S.track("ベース（歩く線）", "bass", patch="surgeBassWarmSquare", volume=0.05, pan=0, fx=[LP(2000)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる・下がる）", 0.055, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.045, -0.15, 0.4)])
CLAP = FXT("手びょうし・指パッチン", 0.05, 0.05, 0.25)
ROLL = FXT("ハイハットの細かい3連", 0.028, 0.2, 0.15)
NO = "." * 16


def epr(b, pat, center=69): chord_tracks(S, EPR, b, pat, center)
def epl(b, pat):
    r = low_root(S.chords[b], 40); EPL.bar(b, grid(pat, lambda i: r + (12 if i >= 8 else 0)))
def arp(b, order, center=67):
    t = sorted(voice(S.chords[b], center, 4)); seq = t + [x + 12 for x in t]
    EPR[0].bar(b, " ".join("R:0.5" if k < 0 else f"{N(seq[k])}:0.5" for k in order))
def swell(b, center=65): chord_tracks(S, SWL, b, "x---------------", center)
def cut(b, pat, center=69): chord_tracks(S, CUT, b, pat, center)
def pad(b, center=63, pat="x---------------"): chord_tracks(S, PAD, b, pat, center)
def sub(b, pat, octs=()):
    r = low_root(S.chords[b], 28); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def bas(b, pat, steps): walk(S, BAS, b, pat, steps, 40, scl(b))
# 約束の旋律（サビの最初の4小節。はじめは変イ長調・終わりはイ長調）
PROMISE = ["R:2 5:0.5 6:0.5 1':0.25 2':0.25 3':0.5", "2':1 1':1 6:2", "R:2 5:0.5 6:0.5 1':0.25 2':0.25 4':0.5", "3':1 2':1 1':2"]
def promise(b, k, key=None): MB.bar(b, (key or KA).mel(PROMISE[k % 4], oct=4))


# ================= 歌（変イ長調: 1＝A♭3・イ長調: 1＝A3。この曲は B♭3〜E5。クリア）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); SG2 = Singer(S, KB_, V, LY, oct=3); R_ = ("R", "", "")
SG.sing("前夜", [("...x..x.x..x.x--", "3 4 5 6 5", "あしたには"), ("x------x--------", "3 2", "もう"), R_, R_,
                ("...x..x.x..x.x--", "3 4 5 1' 7", "とおいまち"), ("x------x--------", "6 5", "へと"), R_, R_,
                ("...x..x.x..x.x--", "5 6 1' 2' 1'", "いつもより"), ("x------x--------", "7 6", "ほし"), ("x---------------", "5", "が"), R_,
                ("...x..x.x..x.x--", "3 4 5 6 1'", "きれいだね"), ("x---------------", "1'", "と"), ("x------x--------", "7 6", "きみ"), R_])
SG.sing("秘密基地", [("..x..x.x..x-----", "5 6 5 3", "ふたりで"), ("x---x--x--x-----", "2 3 5 6", "みたそら"), R_, ("..x..x.x..x-----", "5 6 1' 7", "ないしょの"), ("x---x--x--x-----", "6 5 3 2", "ひみつき"),
                    ("x---------------", "3", "ち"), ("..x..x.x..x.x---", "5 6 1' 2' 1'", "わすれない"), R_])
SG.sing("A", [("x..x.x.xx.x.....", "3' 2' 1' 7 6 5", "くちにしたら"), ("x--x---x--------", "6 5 3", "こぼれ"), ("x..x.x.xx.x.....", "2' 1' 7 6 5 4", "そうなことば"), ("x--x---x--------", "5 6 7", "だから"),
             ("x..x.x.xx.x.x...", "3' 2' 1' 7 6 5 6", "ゆびをからめて"), ("x---------------", "5", "ね")])
SG.sing("思い出", [("x..x.x..x.x-----", "5 5 6 1' 3'", "かぞえても"), ("x---x--x--x-----", "2' 1' 7 6", "たりない"), ("x..x.x..x.x-----", "5 5 6 1' 4'", "おもいでを"), ("x------x--------", "3' 2'", "ぎゅっと"),
                  ("x..x.x..x.x-----", "6 6 1' 2' 4'", "だきしめて"), ("x--x---x--------", "3' 2' 1'", "ねむる"), ("x..x.x..x.x-----", "5 5 6 1' 3'", "なみだはね"), ("x------x--------", "2' 1'", "いま"),
                  ("x..x.x..x.x-----", "6 6 1' 2' 5'", "しまっておく"), ("x------x--------", "4' 3'", "から"), R_, R_])
SG2.sing("約束", [("......x..x.xx.x-", "5 6 1' 2' 3'", "やくそくね"), ("x----x---x------", "2' 1' 6", "いつか"), ("......x..x.xx.x-", "5 6 1' 2' 4'", "またここで"), ("x----x---x------", "3' 2' 1'", "あおう"),
                  ("......x..x.xx.x-", "6 1' 2' 3' 5'", "わすれない"), ("x----x---x------", "4' 3' 2'", "ように"), ("......x..x.xx.x-", "5 6 1' 2' 3'", "ゆびきりを"), ("x---------------", "2'", "ね"),
                  ("......x..x.xx.x-", "5 6 1' 2' 3'", "とおくても"), ("x----x---x------", "2' 1' 6", "おなじ"), ("......x..x.xx.x-", "5 6 1' 2' 4'", "ほしをみて"), ("x----x---x------", "3' 2' 1'", "いるよ"),
                  ("......x..x.xx.x-", "6 1' 2' 3' 5'", "さよならは"), ("x----x---x------", "4' 3' 2'", "いわず"), ("......x..x.x.x..", "5 6 1' 2'", "またねと"), ("x---------------", "1'", "ね")])
SG2.sing("ありがとう", [("x..x.x..x.x-----", "5 5 6 1' 3'", "ありがとう"), ("x---------------", "2'", "ね"), ("x------x--------", "1' 6", "きみ"), R_,
                       ("x..x.x..x.x-----", "5 5 6 1' 4'", "であえたこ"), ("x---------------", "3'", "と"), ("x------x--------", "2' 1'", "ずっと"), R_])
SG2.sing("またね", [("...........x..x.", "5 6", "また"), ("x..x.x.xx.x.....", "1' 2' 1' 6 5 6", "あうひまでね"), ("...........x..x.", "5 6", "げん"), ("x..x.x.xx.x.....", "1' 2' 3' 2' 1' 6", "きでいてねって"),
                   ("...........x..x.", "6 1'", "わら"), ("x..x.x.xx.......", "2' 1' 6 5 6", "いあえたら"), R_, R_])
assert not SG.BAD and not SG2.BAD, (SG.BAD, SG2.BAD)


# ================= 伴奏 =================
CP = ["x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x", "x.xx.x.xx.x.x.xx", "x.x.x.x.xxxx...."]                # ダンスで16分に切る和音
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "約束の旋律":                                                  # 約束の旋律をオルゴールで先に。のばすエレピとパッド、やわらかいハーフのビート
        promise(b, i); epr(b, "x---------------", 68); epl(b, "x-------x-------")
        if i >= 2: pad(b, 62)
        if i >= 4: D.set(b, "X.........X.....", "........x.......", "..x...x...x...x."); sub(b, "x---------------")
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "前夜":                                                     # 前夜: ゆっくり分けて弾くエレピ、パッド、オルゴールの答え
        arp(b, (0, 1, 2, 3, 4, 3, 2, 1) if i % 2 == 0 else (0, 2, 1, 3, 2, 4, 3, -1)); epl(b, "x---------------"); pad(b, 61)
        if i % 4 == 2: MB.bar(b, KA.mel(("R:2 5:1 3:1", "R:2 1':1 6:1", "R:2 2':1 3':1", "R:2 5':2")[i // 4], oct=5))
        if i >= 8: sub(b, "x---------------"); D.set(b, "X.........X.....", NO, NO)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ドロップ2":                                                 # バラードの山: のばすふくらむ和音、ハーフのビート、オルゴール
        swell(b, 65); pad(b, 63); epl(b, "x-------x-------"); sub(b, "x---------------" if i % 2 == 0 else "x-------x-------")
        D.set(b, ("X.........X.....", "X......x..X.....")[i % 2], "........X.......", "x.x.x.x.x.x.x.x.")
        if i % 2 == 1: ROLL.bar(b, "R:3 " + " ".join(["C#5:0.1667"] * 6))
        promise(b, i) if i % 4 in (0, 1) else None
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if i == 8: crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "down", 4)
    elif n == "フック":                                                    # フック: エレピとオルゴールだけ（のばす）
        epr(b, "x-------..x-----", 69); epl(b, "x-------x-------"); pad(b, 62); promise(b, i + 2)
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("秘密基地", "A"):                                           # 秘密基地: 指パッチンとエレピ、ベースが歩く
        epr(b, "x-----x---x-----" if n == "A" else "x---------------", 68); epl(b, "x-------x-------"); CLAP.bar(b, "R:1 C5:1 R:1 C5:1")
        sub(b, "x---------------"); bas(b, "x.......x.....x.", ("0 2 4", "0 4 5")[i % 2])
        if n == "A": D.set(b, "X.........X.....", "........x.......", "x.x.x.x.x.x.x.x."); pad(b, 61)
        if n == "A" and last: FXB.add(b, 0, "riser", 4)
    elif n == "思い出":                                                    # 思い出: バラードのいちばん大きい所。のばす和音、最後は半音上へ
        swell(b, 65); pad(b, 63); epr(b, "x-----x---x-----", 70); epl(b, "x-------x-------")
        D.set(b, ("X.........X.....", "X......x..X.....")[i % 2], "........X.......", "x.x.x.x.x.x.x.x."); CLAP.bar(b, "R:2 B4:1 R:1")
        sub(b, "x---------------" if i % 2 == 0 else "x-------x-------"); bas(b, "x.......x...x...", ("0 4 2", "0 2 4")[i % 2])
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if i == 10: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 0, "riser", 3); FXB.add(b, 0, "rev", 3); D.set(b, "X...X...X.......", "xxxxxxxxxxxx....", NO)
    elif n == "約束":                                                     # 約束（イ長調）: ダンスになる。和音を16分で切って刻む、4つ打ち
        cut(b, CP[i % 4], 69); D.set(b, ("X...X...X...X...", "X...X...X...X..x", "X...X...X..xX...", "X...X...X.X.X...")[i % 4], "....X.......X...", "..O...O...O...O.")
        CLAP.bar(b, "R:1 B4:1 R:1 B4:1"); sub(b, "X-..X-..X-..X-..", octs=(12,)); bas(b, "x..x..x.x..x..x.", ("0 0 4 2 0 4 5 4", "0 0 2 4 5 4 2 0")[i % 2])
        epr(b, "....x.......x...", 72); pad(b, 64)
        if i % 4 == 0: swell(b, 66)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); FXB.add(b, 0, "kira", 1); crash(D, b, "C2", 4)
        if i in (4, 8, 12): crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "down", 4)
    elif n == "ありがとう":                                                # ありがとう: のばすエレピとパッド、半分の速さのキック
        epr(b, "x---------------", 69); epl(b, "x---------------"); pad(b, 62); swell(b, 64) if i % 4 == 0 else None
        if i >= 4: D.set(b, "X.........X.....", NO, NO); sub(b, "x---------------")
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "またね":                                                   # またね: 軽いダンス → 最後はイ長調の約束の旋律（オルゴール）にもどる
        if i < 6:
            cut(b, "x..x..x.........", 69); D.set(b, "X...X...X...X...", "....X.......X...", "..x...x...x...x."); sub(b, "X-------X-------"); epl(b, "x-------x-------")
            if i == 0: crash(D, b, "C2", 4)
        else:
            promise(b, i - 6, KB_); pad(b, 62); epr(b, "x---------------", 69)
S.fade_out = 0
S.desc = ("仮: 重音テト（クリア）の K-POP（バラード → ダンス）× カワイイ・フューチャーベース（変イ長調 → 最後のサビからイ長調・84・約4分46秒）。遠くへ行く前の夜の約束の歌。"
          "前半はのばす音のバラード、半音上がるサビからはダンスで和音を切って刻む。約束の旋律（オルゴール）で始まり、同じ旋律にもどって終わる。自作")
FXB.write()
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "clear", gains={"前夜": 1.5, "秘密基地": 1.5, "フック": 4.0, "ありがとう": 2.0, "約束の旋律": 1.0}, swing=0.0, feel="laidback", human=0.38)
