# KP 09「わたしにぜんぶ」（仮）Give It All to Me — 重音テト（クリア）のボカロ。K-POP（ガールクラッシュ）× Kawaii future bass。4分の4・118・ロ短調。140小節・約4分45秒。
# 2026-11-30 人間「ボカロ、k popを10曲…私に全てちょうだいで1種類…」→ 9曲め。
# 形: くじ（form_dice.py --skeleton 3099 285 118）の骨組みのまま。始まり＝伴奏なしでサビの句をささやいて止まる → 全員のフック（くじの「歌なしのフックを全員で」に、ささやきの1句を前に置いた）
#   ／終わり＝止まって無音 → ささやきの1句（くじの「始まりと同じ音」は最後の約束で使うので、始まりと同じ「ささやき」で閉じる形にした）。
#   フック（12）→ 立ち上げ（8）→ サビ1（12・1拍早く食う）→ A1（16・連打してから跳ぶ）→ にせ（4）→ サビ半（8・4小節のばす）→ 早口（16・2小節の句）
#   → サビ2（8・休みから入ってのばす）→ A2（16）→ ドロップ（8）→ 本音（静か16・低い音から6度跳ぶ）→ 止まる（1）→ 新（8）→ サビ3（7・まん中から → ささやき）
# 物語: 強気の告白。目も声も指先も、ひとつ残らず私にちょうだい → ほかの子に笑う顔はいや、わがままなのは知ってる → ほんとうはこわい、消えそうで
#   → やきもちを焼いて、ばかみたい → ほんとはただ、となりにいてほしいだけ。強がりは弱さを隠すため → だから言う「すきだ」→ 最後はささやきで「ちょうだい」。
# のばす／切る: ガールクラッシュの「切る和音」（短く鋭いノコギリの和音）と、本音・サビ半ののばす和音を、はっきり入れかえる。
# この曲だけのもの: 「止まる」1小節の無音のあと、無音から入るサビ（最初の1拍は歌だけ）。サビのあとのフックで、声のようなパルスのリードが短く切って答える。
# 歌詞: 曲名の言葉（わたしにぜんぶ）はそのまま歌わない。
from kp10_lib import *
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("59", "zenbu", "わたしにぜんぶ（仮）", "Give It All to Me", 118, 4, "B", "minor", "K-POP（ガールクラッシュ）× カワイイ・フューチャーベース（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.06"
KA = Key("B", "minor"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

CH = ["Gmaj7", "A6", "F#m7", "Bm9", "Em9", "F#7sus4", "Gmaj9", "F#7"]
AA = ["Bm9", "Bm9", "Gmaj7", "A6"]
HK = ["Bm9", "Gmaj7", "Em9", "F#7sus4"]
scene("フック", 12, "drop", HK * 3)
scene("立ち上げ", 8, "pre", ["Em9", "F#m7", "Gmaj7", "F#7sus4"] * 2)
scene("サビ1", 12, "chorus", CH + ["Gmaj7", "A6", "Bm9", "Bm9"])
scene("A1", 16, "verse", AA * 4)
scene("にせ", 4, "pre", ["Em9", "F#m7", "Gmaj7", "F#7sus4"])
scene("サビ半", 8, "chorus", ["Gmaj9", "Gmaj9", "F#m7", "F#m7", "Em9", "Em9", "F#7sus4", "F#7sus4"])
scene("早口", 16, "verse", ["Bm9", "C#m7b5"] * 8)
scene("サビ2", 8, "chorus", CH)
scene("A2", 16, "verse", AA * 4)
scene("ドロップ", 8, "drop", HK * 2)
scene("本音", 16, "bridge", ["Dmaj7", "C#m7", "Bm9", "Amaj7"] * 4)
scene("止まる", 1, "break", ["F#7sus4"])
scene("新", 8, "chorus", ["Gmaj7", "A6", "F#m7", "Bm9"] * 2)
scene("サビ3", 7, "chorus", CH[:6] + ["Bm9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.28
SCL = {11, 1, 2, 4, 6, 7, 9}

D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
STB = [S.track(f"切る和音（ガールクラッシュ）{i + 1}", "lead", patch="kfbSawStab", volume=0.048, pan=(0, 0.3, -0.3)[i], reverb=0.14, duck=0.3, fx=[LP(5000)]) for i in range(3)]
SWL = [S.track(f"のばす和音（本音）{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.03, pan=-0.4 + 0.4 * i, reverb=0.34, fx=[LP(4800)]) for i in range(3)]
PNR = [S.track(f"ベルピアノ（右手）{i + 1}", "keys", patch="surgeKeysBellPiano", volume=0.05, pan=(0.1, 0.25, 0.18)[i], reverb=0.22, fx=[LP(6000)]) for i in range(3)]
PNL = S.track("ベルピアノ（左手・低く）", "keys", patch="surgeKeysBellPiano", volume=0.065, pan=-0.2, reverb=0.18, fx=[LP(2600)])
HOOK = S.track("声のようなパルスのリード（短く切って答える）", "lead", patch="surgeFormantPulse", volume=0.06, mono=True, pan=0.2, reverb=0.2, fx=[LP(5200), DL(0.5, 0.12, 0.2)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.034, pan=(-0.3, 0.3, 0)[i], reverb=0.36, fx=[LP(4500)]) for i in range(3)]
SUB = S.track("サブベース（808 のように）", "bass", patch="kfbSub", volume=0.13, pan=0)
GRL = S.track("うなるベース", "bass", patch="kfbGrowlBass", volume=0.045, pan=0, fx=[LP(2200)])
FXT = lambda name, v, pn=0.0, rv=0.22: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる・下がる）", 0.06, 0.1, 0.25), FXT("効果音の重ね2（逆回し・グリッチ・きらめき）", 0.045, -0.15, 0.3)])
CLAP = FXT("手びょうし・指パッチン", 0.05, 0.05, 0.2)
ROLL = FXT("ハイハットの細かい連打（トラップ）", 0.03, 0.2, 0.1)
NO = "." * 16


def stb(b, pat, center=66): chord_tracks(S, STB, b, pat, center)
def swell(b, center=63): chord_tracks(S, SWL, b, "x---------------", center)
def pnr(b, pat, center=69): chord_tracks(S, PNR, b, pat, center)
def pnl(b, pat):
    r = low_root(S.chords[b], 35); PNL.bar(b, grid(pat, lambda i: r + (12 if i >= 8 else 0)))
def pad(b, center=60, pat="x---------------"): chord_tracks(S, PAD, b, pat, center)
def sub(b, pat, octs=()):
    r = low_root(S.chords[b], 30); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def grl(b, pat, steps): walk(S, GRL, b, pat, steps, 35, SCL)
def hook(b, k): HOOK.bar(b, KA.mel(("1':0.25 R:0.75 7:0.25 R:0.75 5:0.5 R:1.5", "R:1 3':0.25 R:0.25 2':0.25 R:0.25 1':0.5 R:1.5", "5:0.25 R:0.25 5:0.25 R:0.25 1':0.5 R:0.5 7:1 R:1", "R:2 2':0.25 R:0.25 1':0.25 R:0.25 7:1")[k % 4], oct=4))
KF = ["X...X...X...X...", "X...X...X...X..x", "X...X...X..xX...", "X...X...X...X.X."]                # サビ・フック: 4つ打ち
SF = ["....X.......X...", "....X..o....X...", "....X.......X.o.", "....X..o....XXXX"]
HF = ["..x...x...x...x.", "x.x.x.x.x.x.x.x.", "..x...x...x...x.", "x.x.x.x.x.x....."]
KT = ["X......X..X.....", "X..X......X..X..", "X......X..X.X...", "X..X......X....."]                # A・早口: トラップ（スネアは3拍め）
def four(b, i, last=False):
    k, s, h = KF[i % 4], SF[i % 4], HF[i % 4]
    if last: k, s, h = k[:12] + "....", s[:12] + "XXXX", h[:12] + "...."
    D.set(b, k, s, h); CLAP.bar(b, "R:1 B4:1 R:1 B4:1")
def trap(b, i):
    D.set(b, KT[i % 4], "........X.......", "xxxxxxxxxxxxxxxx" if i % 2 == 0 else "xoxoXoxoxoxoXoxo")
    if i % 2 == 1: ROLL.bar(b, "R:3 " + " ".join(["C#5:0.0833"] * 12))


# ================= 歌（1＝B3。この曲は A3〜E5。クリア）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
C6 = "x.x.xx..x.x....."; R6 = "xx.x.x.xx-......"; E8 = "x.xx.x.xx.x.x..."
SG.sing("フック", [("x.x.x.x.xx.x.x..", "5 5 4 3 2 1 2 1", "まるごとちょうだい"), R_] + [R_] * 10)
SG.sing("サビ1", [("............x.x.", "5 5", "あな"), (C6, "1' 7 6 5 3 5", "たのめもこえ"), ("............x.x.", "5 6", "ゆび"), (C6, "1' 2' 1' 7 6 5", "さきもぜんぶ"),
                 ("............x.x.", "6 7", "ひと"), (C6, "2' 1' 7 6 5 4", "つのこらずね"), ("............x.x.", "3 4", "わた"), (C6, "5 6 7 1' 2' 1'", "しにちょうだい"),
                 ("............x.x.", "5 5", "まよ"), (C6, "1' 7 6 5 3 5", "わないでいい"), ("............x.x.", "5 6", "よそ"), (C6, "7 1' 2' 1' 7 6", "みはさせない")])
SG.sing("A1", [(R6, "3 3 3 3 3 1'", "ほかのこには"), ("x--x--x---------", "7 6 5", "わらう"), (R6, "4 4 4 4 4 2'", "そのえがおも"), ("x--x--x---------", "1' 7 6", "いやよ"),
               (R6, "5 5 5 5 5 3'", "わがままでしょ"), ("x--x--x---------", "2' 1' 6", "しってる"), (R6, "3 3 3 3 3 1'", "とまらないの"), ("x--x--x-x-------", "7 6 5 4", "このねつ"),
               (R6, "4 4 4 4 4 2'", "ひとりじめよ"), ("x--x--x---------", "1' 7 6", "させて"), (R6, "5 5 5 5 5 3'", "いいわけはね"), ("x--x--x-x-------", "2' 1' 6 5", "いらない"),
               (R6, "3 3 3 3 3 1'", "めをそらさず"), ("x--x--x---------", "7 6 5", "みてよ"), R_, R_])
SG.sing("サビ半", [("x.x.x.x.x-------", "5 5 6 1' 3'", "ほんとうは"), ("x---------------", "2'", "ね"), ("x---x---x-------", "1' 7 6", "こわい"), R_,
                  ("x.x.x.x.x-------", "5 5 6 1' 4'", "きえそうで"), ("x---------------", "3'", "こ"), ("x---x---x-------", "2' 1' 7", "わいの"), R_])
SG.sing("早口", [(E8, "1 1 2 3 2 1 2 3", "こころのすみまで"), ("x--x--x---------", "4 3 2", "みせて"), (E8, "3 3 4 5 4 3 2 3", "ひみつもうそもね"), ("x--x--x-x-------", "4 5 6 5", "のこさず"),
                (E8, "5 5 6 7 6 5 4 5", "よわいところもね"), ("x--x--x-x-------", "4 3 2 1", "あいして"), (E8, "1 1 2 3 2 1 2 3", "わたしだけにして"), ("x--x--x---------", "4 3 2", "ほしい"),
                (E8, "3 3 4 5 4 3 4 5", "ほかのだれかには"), ("x--x--x-x-x-----", "6 5 4 3 2", "わたさない"), (E8, "5 5 6 7 6 5 6 7", "やきもちやいてる"), ("x--x--x---------", "1' 7 6", "のかな"),
                (E8, "1' 1' 7 6 5 4 3 4", "ばかみたいだよね"), ("x--x--x---------", "5 4 3", "わかる"), (E8, "3 3 4 5 6 7 1' 2'", "それでもほしいの"), ("x---------------", "1'", "よ")])
SG.sing("サビ2", [("...x.x.xx.x.x---", "5 6 7 1' 2' 3'", "まるごとちょう"), ("x-------x-------", "2' 1'", "だい"), ("...x.x.xx.x-----", "5 6 7 1' 4'", "いまここで"), ("x---------------", "3'", "ね"),
                 ("...x.x.xx.x.x---", "1' 2' 3' 2' 1' 7", "ためらいなら"), ("x---x---x-------", "6 5 4", "すてて"), ("...x.x.xx.x.x---", "5 6 7 1' 2' 3'", "てをのばして"), ("x---------------", "2'", "よ")])
SG.sing("A2", [(R6, "3 3 3 3 3 1'", "ねむるまえに"), ("x--x--x---------", "7 6 5", "おもう"), (R6, "4 4 4 4 4 2'", "あなたのこえ"), ("x--x--x---------", "1' 7 6", "ばかり"),
               (R6, "5 5 5 5 5 3'", "ゆめのなかも"), ("x--x--x---------", "2' 1' 6", "あなた"), (R6, "3 3 3 3 3 1'", "ゆるせないよ"), ("x--x--x-x-------", "7 6 5 4", "ずるいよ"),
               (R6, "4 4 4 4 4 2'", "かけひきなら"), ("x--x--x-x-------", "1' 7 6 5", "まけない"), (R6, "5 5 5 5 5 3'", "でもあなたに"), ("x--x--x---------", "2' 1' 6", "だけは"),
               (R6, "3 3 3 3 3 1'", "まけてもいい"), ("x--x--x---------", "7 6 5", "かもね"), R_, R_])
SG.sing("本音", [("x---x-x-x-x-----", "7, 5 4 3 2", "ほんとはね"), ("x-------x-------", "1 7,", "ただ"), ("x---x-x-x-x-----", "1 6 5 4 3", "となりにね"), ("x-------x-------", "2 1", "いて"), R_,
                ("x---x-x-x-x-----", "7, 5 6 7 6", "ほしいだけ"), ("x---------------", "5", "な"), ("x-------x-------", "4 3", "のに"), R_,
                ("x---x-x-x-x-----", "1 6 5 6 7", "つよがりは"), ("x---------------", "1'", "ね"), ("x---x---x-------", "7 6 5", "よわさ"),
                ("x---x-x-x-x-----", "1 6 7 1' 2'", "かくすため"), ("x---------------", "1'", "よ"), R_, R_])
SG.sing("新", [("x.x.x.x.x-------", "5 5 5 5 3'", "だからいま"), ("x---x-x---------", "2' 1' 7", "いうよ"), ("x.x.x.x.x.x-----", "6 6 6 6 6 4'", "あなたのこと"), ("x---x-x---------", "3' 2' 1'", "すきだ"),
              ("x.x.x.x.x-------", "5 5 5 5 3'", "ほかのだれ"), ("x---x-x---------", "2' 1' 7", "よりも"), ("x.x.x.x---------", "6 6 6 5'", "ずっとずっと"), ("x---------------", "4'", "ね")])
SG.sing("サビ3", [("........x.x.xx.x", "5 6 7 1' 2'", "ちょうだいね"), ("x---x-x---------", "1' 7 6", "あなた"), ("........x.x.xx.x", "5 6 7 1' 3'", "ひとつのこ"), ("x---x-x---------", "2' 1' 7", "らずに"),
                 ("........x.x.xx.x", "6 7 1' 2' 4'", "わたしだけ"), ("x---------------", "3'", "に"), ("x.x.x.x.........", "5 4 3 2", "ちょうだい")])
assert not SG.BAD, SG.BAD


# ================= 伴奏 =================
CUTS = ["X..X..X...X.X...", "X..X..X.X...X...", "X..X..X...X.X...", "X.X.X...X.X.XXXX"]
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "フック":                                                     # ささやき1句 → 1小節止まる → 全員: 切る和音と4つ打ち、パルスのリードの答え
        if i < 2:
            if i == 1: FXB.add(b, 2, "rev", 2)
            continue
        j = i - 2; stb(b, CUTS[j % 4], 66); four(b, j, last=last); sub(b, "X-....X...X-....", octs=(6,)); grl(b, "x.....x...x..x..", "0 0 1 0")
        hook(b, j) if j % 2 == 1 else None
        if j == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if j == 4: crash(D, b, "C2", 4)
    elif n in ("立ち上げ", "にせ"):                                        # 上がる（にせは最後に落とす）
        if n == "にせ" and last: pad(b, 59, "x-----------...."); FXB.add(b, 0, "down", 3); continue
        pnr(b, "x.x.x.x.x.x.x.x." if i < 4 else "xxxxxxxxxxxxxxxx" if i < 7 else "xxxxxxxxxxxx....", 67 + i); sub(b, "x---x---x---x---" if i < 7 else "x---x---x---....", octs=(4, 12))
        D.set(b, "X...X...X...X..." if i < 7 else "X...X...X.......", "....X.......X..." if i < 3 else "x.x.x.x.x.x.x.x." if i < 6 else "xxxxxxxxxxxxxxxx" if i < 7 else "xxxxxxxxxxxx....", "x.x.x.x.x.x.x.x." if i < 3 else NO)
        if i >= 3: swell(b, 62 + i)
        if i == 2 and n == "にせ": FXB.add(b, 0, "riser", 4)
        if n == "立ち上げ" and i == 6: FXB.add(b, 0, "riser", 4)
        if n == "立ち上げ" and last: FXB.add(b, 0, "riser", 3); FXB.add(b, 0, "rev", 3)
    elif n in ("サビ1", "サビ2", "新"):                                     # サビ: 切る和音・4つ打ち・808 のサブベース
        stb(b, CUTS[i % 4], 66 + (1 if n == "新" else 0)); four(b, i, last=last and n == "サビ1"); sub(b, "X-....X...X-....", octs=(6,)); grl(b, "x.....x...x..x..", ("0 0 1 0", "0 0 a 0")[i % 2])
        pnr(b, "....x.......x...", 70); pad(b, 61)
        if n == "新" and i % 2 == 0: swell(b, 64)
        if i == 0: FXB.add(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if i in (4, 8): crash(D, b, "C2", 4)
        if last and n == "サビ1": FXB.add(b, 2, "glitch", 0.5)
        if last and n == "サビ2": FXB.add(b, 0, "down", 4)
        if last and n == "新": FXB.add(b, 2, "rev", 2)
    elif n in ("A1", "A2"):                                               # A: トラップ（スネアは3拍め）、ピアノの左手が低く、ベースがうなる
        trap(b, i); pnl(b, "x-----x---x-----"); sub(b, "X......X..X....."); grl(b, "x......x..x.....", ("0 0 1", "0 a 0")[i % 2])
        if i % 4 == 2: pnr(b, "........x..x....", 69)
        if i >= 14: stb(b, "X.X.X..........." if i == 14 else "X.X.X.X.X.X.....", 66)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "サビ半":                                                   # こわい: のばす和音とパッドだけ、キックは1拍め
        swell(b, 63); pad(b, 60); pnl(b, "x---------------"); D.set(b, "X...............", "........x.......", NO)
        sub(b, "x---------------")
        if i == 0: FXB.add(b, 0, "kiradn", 2)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "早口":                                                     # 早口: トラップ、ピアノの短い切れ、ベース
        trap(b, i); pnr(b, ("x..x....x..x....", "..x..x....x.....")[i % 2], 69); sub(b, "X......X..X....."); grl(b, "x......x..x..x..", "0 0 1 0")
        if i == 8: crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ドロップ":                                                 # ドロップ: パルスのリードが短く切って答える、4つ打ち
        stb(b, CUTS[i % 4], 67); four(b, i, last=last); hook(b, i); sub(b, "X-....X...X-....", octs=(6,)); grl(b, "x.....x...x..x..", "0 0 1 0"); pad(b, 61)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if last: FXB.add(b, 0, "down", 4)
    elif n == "本音":                                                     # 本音: のばす和音とピアノ、3・3・2 の軽いキック（後半から）
        swell(b, 62) if i % 2 == 0 else None; pad(b, 59); pnr(b, "x---------------", 67); pnl(b, "x---------------")
        if i >= 8: D.set(b, "X..X..X.........", NO, "..x...x...x...x."); sub(b, "x---------------")
        if i % 4 == 3: FXB.add(b, 2, "kiradn", 2)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "止まる":                                                   # 1小節の無音
        pass
    elif n == "サビ3":                                                    # 最後のサビ（まん中から）→ 最後は止まって、ささやき1句
        if last: continue
        stb(b, CUTS[i % 4], 67); four(b, i, last=i == L - 2); sub(b, "X-....X...X-....", octs=(6,)); swell(b, 64); pad(b, 62)
        if i == 0: crash(D, b, "C2", 4); FXB.add(b, 0, "impact", 2)
        if i == L - 2: FXB.add(b, 2, "rev", 2)
S.fade_out = 0
S.desc = ("仮: 重音テト（クリア）の K-POP（ガールクラッシュ）× カワイイ・フューチャーベース（ロ短調・118・約4分45秒）。強気の告白で「ひとつ残らず私に」と迫る歌。"
          "鋭く切る和音と、本音ののばす和音を入れかえる。1小節の無音のあとに無音から入るサビ。ささやきで始まり、無音のあとのささやきで終わる。自作")
FXB.write()
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "clear", gains={"本音": 1.5}, swing=0.05, feel="tight")
