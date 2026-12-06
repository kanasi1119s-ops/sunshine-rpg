# U15-07「1130_0514（仮）」— 2026-12-06 人間「次作ろうか」（15曲の7曲め）。歌：重音テト（クリア）。
# 元: 打ち込みの書き起こし（ScreenRecording 2026-11-30 05:14・13小節）。80 BPM・ロ長調。
#   歌（低い B3 で語るように16分で連打し、C#4・A#3 がまざる。最後に E4・F#4・G#4 へ上がる）・アコギ（16分のかき鳴らし。休みをはさんで、低い弦と高い和音を弾き分ける）。
#   同じ楽譜から 11/30 に「始発前のひとりごと」（SC04・アコギ × ローファイ・ささやく声）を作った。今回は重ならないように、
#   ジャンルはアコギの弾き語り＋バンド（ローファイのはねたドラムは使わない）、声はクリア、物語・形・旋律も別にした。
# 決まり（15曲で学んだこと）: ジャンルと楽器は元のまま（歌とアコギが芯）。旋律は元の形（B に居すわって語る・最後に上がる）から作り直す。少し足すのはよい。
# 骨組みはくじ（tools/vt3/form_dice.py 70518 270 80 --skeleton --min-chorus 2 --not-start 効果音 --not-start 手びょうし）: 9場面・90小節。
#   始まり＝和音を1回鳴らしてすぐ歌／終わり＝だんだん楽器が抜けて、アコギだけが残る。
#   旋律の芯（くじ）: 休みから入って、高い音を1つだけ強く鳴らす。崩し: 旋律は1つの音に居すわり、下の和音だけが動く（＝元の楽譜の語り）／
#   休みの入った「しゃっくり」の2音／いちばん高い音（G#5）は曲の中で1回だけ。
# 物語（2026-12-06 人間「港の物語は却下」「日の出でいい」）: 朝5時14分、日の出を見に、まだ暗い坂道を自転車でのぼる。息を切らして、ひとりごとを話すように語る
#   → 日の出の前に着きたくて歌いだす → 雲がかかる → 丘の上に着いて、全員が止まり息をのむ → 雲が切れて日の出。
# この曲だけの音: 自転車のベル「チリン」（角を曲がる所・丘の上に着いた所・最後）。
from kp10_lib import *
from vp25_lib import midi
import gtr2_lib as G2
import os as _os, sys as _sys, re as _re
VOCAL = True

S = Song("99", "u15-0514", "1130_0514（仮）", "05:14", 80, 4, "B", "major", "アコギの弾き語り＋バンド（歌：重音テト）")
S.kit = "naked"; S.flags = "--bass finger --guitar shiny-acoustic " + S.flags + " --space room --space-wet 0.14"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.25
KA = Key("B", "major"); SC = []
def scene(name, n, kind, chs):
    chs = (chs * (n // len(chs) + 1))[:n]; SC.append(name); S.scene(name, n, kind, chs)
AV = ["Bmaj9", "G#m7", "Emaj7", "F#sus4|F#"]                 # 語り: 旋律は B に居すわり、和音だけが動く（B は4つの和音のどれにも入る）
CH = ["Emaj9", "D#m7", "C#m9", "F#7sus4"]
scene("語り1", 10, "verse", AV)
scene("サビ1", 12, "chorus", CH)
scene("雲", 12, "chorus", ["G#m9", "Emaj7", "D#m7", "C#m7|F#7"])     # サビ（別の和音）
scene("丘の上", 2, "bridge", ["F#7sus4"])
scene("にせの立ち上げ", 8, "build", ["Emaj7", "F#6", "G#m7", "A#m7b5", "Emaj7", "F#6", "Gmaj7", "F#sus4"])   # ♭VI の Gmaj7 で霧の色
scene("朝の風", 8, "verse", ["Emaj7", "Em6", "Bmaj7", "Bmaj7", "Emaj7", "Em6", "C#m7", "F#sus4"])        # 新しい歌（IV → iv）
scene("語り2", 16, "verse", AV)
scene("サビ2", 14, "chorus", CH * 3 + ["Emaj9", "F#7sus4"])
scene("日の出", 8, "chorus", ["Emaj9", "F#6", "D#m7", "G#m7", "Emaj9", "F#6", "Bmaj9", "Bmaj9"])
S.plain_scenes = tuple(SC)
SCL = {11, 1, 3, 4, 6, 8, 10}
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 楽器 =================
SOFT = [{"type": "eq", "low": 0, "mid": 0, "high": -2.5}]                     # アコギはやわらかく
AG = lambda v, pn, rv=0.16: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.4, "bright": -0.4, "reverb": rv, "fx": SOFT}
GL = [S.track(f"Lアコギ{i + 1}弦め", "guitar", **AG(0.11, -0.45)) for i in range(6)]
GR = [S.track(f"Rアコギ{i + 1}弦め", "guitar", **AG(0.085, 0.5)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 7514), G2.Strummer(GR, S, 17514); SL.gap = SR.gap = 0.02
BASS = S.track("エレキベース（録音・指弾き）", "bass", volume=0.17, pan=0, duck=0.1, fx=[{"type": "eq", "low": 1, "mid": 1.5, "midHz": 800, "high": 0}])
PNO = [S.track(f"ピアノ（和音）{i + 1}", "piano", volume=0.045, pan=(-0.2, 0.2, 0.0)[i], reverb=0.3) for i in range(3)]
PAD = [S.track(f"うすいパッド{i + 1}", "pad", patch="surgePadVerbPad", volume=0.012, pan=(-0.35, 0.35)[i], reverb=0.45, fx=[HP(250), LP(4500)]) for i in range(2)]
BIKE = S.track("自転車のベル（チリン）", "lead", patch="kfbDxBell", volume=0.03, pan=0.3, reverb=0.35, fx=[LP(7000), DL(0.75, 0.2, 0.25)])
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.022, pan=0, reverb=0.3)

# アコギ: 楽譜の 4〜10 小節めの、休みをはさむ16分のかき鳴らしを元に
GP = {"score": "D..uDudud..uDu-.", "score2": "D.du..duD.du-ud.", "full": "D-du-uduD-du-udu", "push": "DudUd.duDudUd-du",
      "half": "D-------D-----du", "ring": "D---------------", "two": "D-------D-------"}
TRI = [None]
def c0(b): return S.chords[b].split("|")[0]
def gl(b, key): SL.bar(b, GP[key], G2.open_shape(c0(b)) or G2.low_shape(c0(b), with_third=True), feel=16)
def gr(b, key):
    TRI[0] = G2.triad(c0(b).split("/")[0], TRI[0], top_lo=66, top_hi=74, groups=((2, 3, 4), (3, 4, 5))); SR.bar(b, GP[key], TRI[0], feel=16)
def bass(b, pat, steps): walk(S, BASS, b, pat, steps, 35, SCL)
BP = [("x-------x---x---", "0 0 4"), ("x-----x-x-------", "0 2 4"), ("x-------x-----x-", "0 4 a"), ("x---------x-x---", "0 2 1")]
def pno(b, pat, c=62): chord_tracks(S, PNO, b, pat, c)
def pad(b, c=64): chord_tracks(S, PAD, b, "x---------------", c)
DR = {"rim": [dict(k="X.......x.......", s="....o.......o...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.........", s="....o.......o..o", h="x.x.x.x.x.x.x.x.")],
      "soft": [dict(k="X.......x.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.x.......", s="....X.......X..o", h="x.x.x.x.x.x.x.xO")],
      "ride": [dict(k="X.......x.......", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....x.x.......", s="....X..o....X...", h=NO, c="r.r.r.r.r.rrr.r.")],
      "full": [dict(k="X.....x.X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X.x.....", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")]}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")

# ================= 歌（ロ長調: 1＝B3。テトの音域 A3〜。いちばん高い 6'＝G#5 は「おかえり」で1回だけ）=================
V = Voice(S, vol=0.17, delay=0.14, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
SG.sing("語り1", [("..x-x-xx-x-x-x--", "1 1 1 1 2 1 7,", "まだくらいさか"), ("x-x-x-xx-x-x----", "1 1 2 1 1 7, 1", "ぺだるをふんで"),
                 ("..x-x-x-x-x-x-x-", "1 1 1 2 3 2 1", "ほしがねむそう"), ("x-x-x-x-x-------", "1 2 1 7, 1", "しろいいき"),
                 ("..x-xx-x-x-x-x--", "1 1 1 1 2 1 1", "あといくつかな"), ("x-x-x-x-x-x-x---", "1 1 2 3 2 1 7,", "ひだりにまがる"),
                 ("..x-x-x-xx-x-x--", "1 1 1 1 1 2 1", "ひざがわらうよ"), ("x-x-x-x-x-------", "1 7, 1 2 1", "それでもね"),
                 ("....x-x-x-x-x-x-", "1 1 2 4 5 6", "ねえまにあう"), ("x---x---x-------", "5 6 1'", "あさの")])
C7 = "..x-xx-x-x-x-x--"; C7b = "...x-x-xx-x-x-x-"; C4 = "x--x--x---x-----"; C4b = "x---x---x---x---"; C5 = "x--x--x-x---x---"; C5b = "x---x-x---x-x---"
# v1 は旋律のリズムが ug-08・sc-04 と 64% 似ていた（8分を並べる形が多い）→ 付点・16分・食いを混ぜた形を句ごとに変える
SABI = [(C7, "3 3 5 6 1' 2' 3'", "ひかりのまえに"), (C4, "2' 1' 6 5", "つきたい"),
        (C7b, "3 3 5 6 1' 6 5", "そらのふちから"), (C4b, "6 5 3 5", "にじむよ"),
        (C7, "4 4 6 1' 2' 1' 6", "おれんじいろの"), (C5, "1' 6 5 4 3", "やねのうみ"),
        (C7b, "3 3 5 6 1' 2' 3'", "かぜがせなかを"), (C5b, "2' 1' 6 5 6", "おしてゆく"),
        ("..x-x-x-x-x-x---", "5 6 1' 2' 3' 5'", "あとすこしだ"), ("x-------x-------", "4' 3'", "いま"),
        (C7, "3' 3' 2' 1' 6 5 6", "おかのうえまで"), ("x---x---x-------", "2' 2' 1'", "はしれ")]
SG.sing("サビ1", SABI)
D7 = "...x-x-x-x-x-x-x"
SG.sing("雲", [(D7, "5 6 1' 1' 2' 1' 6", "くもがでてきた"), ("x-------x---x---", "5 3 5", "おもい"),
              (D7, "5 6 1' 3' 2' 1' 6", "そらがかくれる"), ("x---x---x-------", "5 6 5", "けれど"),
              (D7, "6 6 1' 2' 3' 2' 1'", "とりがなきだす"), (C5, "2' 3' 2' 1' 6", "あさだよと"),
              ("..xx-x-x-x-x-x-x", "3' 3' 2' 1' 1' 2' 3' 2'", "くものすきまから"), ("x-------x-------", "1' 6", "すじ"),
              (D7, "5 6 1' 2' 3' 4' 3'", "ひかりがのびる"), (C5, "2' 1' 6 5 6", "みちしるべ"),
              (D7, "5 5 6 1' 2' 1' 6", "ぺだるにのせて"), ("x---x-----------", "2' 1'", "いま")])
N4 = "........x-x-x-x-"
SG.sing("朝の風", [(N4, "3 5 6 5", "きのうは"), (C4, "3 2 1 2", "ないてた"), (N4, "3 5 6 1'", "きょうはね"), (C4, "6 5 3 5", "ちがうよ"),
                (N4, "4 4 3 4", "まえむき"), (C4, "6 5 4 3", "こいでく"), (N4, "2 3 5 6", "あさひへ"), ("x-------x-------", "5 6", "もう")])
G8 = "x-x-x-xx-x-x-x--"; G6 = "..xx-x-x-xx-----"; G8b = "x-xx-x-x-xx-x---"; G6b = "...x-xx-x-x-x---"
SG.sing("語り2", [(G8, "1 6 6 5 5 3 2 1", "あさのとりたちが"), (G6, "1 1 1 2 1 7,", "うたいだした"),
                 (G8b, "1 6 6 5 5 3 2 1", "はたけのみどりが"), (G6b, "1 1 2 1 7, 1", "めざめてゆく"),
                 (G8, "1 6 5 5 3 2 1 2", "いつものみちさえ"), (G6, "3 3 2 1 2 1", "べつのかおで"),
                 (G8b, "1 6 6 5 3 2 1 7,", "ほおをなでるかぜ"), (G6b, "1 1 2 3 2 1", "つめたいけど"),
                 (G8, "1 6 6 5 5 3 2 1", "むねのなかだけは"), (G6, "1 1 1 2 1 7,", "あたたかいの"),
                 (G8b, "1 6 5 5 3 2 1 2", "さいごのさかみち"), (G6b, "3 3 2 1 2 1", "たちこぎして"),
                 (G8, "1 6 6 5 5 3 2 1", "いきをきらしても"), (G6, "1 1 2 1 7, 1", "まだいけるよ"),
                 ("....x-x-x-x-x-x-", "1 2 3 5 6 1'", "もうすぐだよ"), ("x---x---x-------", "5 6 1'", "ほらね")])
SG.sing("サビ2", SABI + [(C7, "3' 3' 2' 1' 6 5 6", "おかについたよ"), ("x---x---x-------", "5 6 1'", "そらが")])
E6 = "..x-xx-x-xx-----"; E6b = "..xx-x-x-x-x----"
SG.sing("日の出", [(E6, "3 5 6 1' 2' 3'", "ひかりがきた"), (E6b, "3' 2' 1' 6 5 6", "まちがそまる"),
                    (E6, "4' 3' 2' 1' 2' 3'", "かおをあげて"), (E6b, "5' 4' 3' 2' 1' 2'", "てをのばせば"),
                    ("..x-x-x-x-x-----", "3' 3' 2' 1' 6", "とどきそう"), (E6, "4' 3' 2' 1' 2' 3'", "あたらしいひ"),
                    ("....x---x---x---", "4' 5' 3'", "まぶし"), R_])
if SG.BAD:
    for x in SG.BAD: print("  ×", x)
    raise SystemExit("歌詞の数が合わない")

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "語り1":                                      # 和音を1回鳴らしてすぐ歌。アコギは楽譜の休みをはさむ刻み。5小節めからベース
        if i == 0: gl(b, "ring")
        else: gl(b, "score" if i % 2 else "score2")
        if i >= 4: bass(b, *BP[i % 4])
        if i >= 6: gr(b, "half")
        if i == 5: BIKE.bar(b, "R:3 F#6:0.125 F#6:0.875")                                   # 角を曲がる所でベル
    elif n in ("サビ1", "サビ2"):                         # サビ: 2本のアコギ・ピアノ・ベース・ドラム（サビ1 はやさしく、サビ2 は全部）
        gl(b, "full"); gr(b, "score2" if n == "サビ1" else "push"); bass(b, *BP[(i + 1) % 4]); pno(b, "x-------x-------"); pad(b)
        dr(b, "rim" if (n == "サビ1" and i < 4) else ("soft" if n == "サビ1" else "full"), i, crash_=i % 4 == 0, fill="cresc" if last else ("toms" if i % 4 == 3 else None))
    elif n == "雲":                                       # 別の和音のサビ: ライドで刻み、ピアノが少し前に
        gl(b, "full"); gr(b, "half"); bass(b, *BP[i % 4]); pno(b, "x--x--x-x--x----"); pad(b, 66)
        dr(b, "ride", i, crash_=i == 0, fill="toms" if i % 4 == 3 else None)
    elif n == "丘の上":                                   # 丘の上: 全員が止まり、自転車のベルだけ
        if i == 0: BIKE.bar(b, "F#6:0.125 F#6:0.125 F#6:0.125 F#6:3.625")                       # 丘の上に着いた: 全員が止まり、自転車のベルが1回だけ
    elif n == "にせの立ち上げ":                           # にせの立ち上げ: ドラムとアコギが上がっていくが、最後で落ちて静かな場面へ
        gl(b, "push" if i < 6 else "two"); bass(b, *BP[i % 4]); pad(b)
        if i < 6: D.set(b, "X...X...X...X...", ("x.......x.......", "x...x...x...x...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxx", "xxxxxxxxxxxx....")[i], NO)
        if i == 6: D.set(b, "X.......X.......", "x...x...x.......", NO)          # v3: いきなり全部止めず、キックと4分のハイハットだけ残して1つずつ抜く
        if i == 3: RIS.bar(b, "D4:8")
    elif n == "朝の風":                                     # 新しい歌: アコギ1本とピアノだけ（小節のまん中から入る歌）
        gl(b, "half"); pno(b, "x-------x-------", 60)
    elif n == "語り2":                                    # 語り2: 楽譜の刻み・ベース・リムのドラム。後半はライド
        gl(b, "score" if i % 2 else "score2"); gr(b, "half" if i < 8 else "score"); bass(b, *BP[i % 4])
        dr(b, "rim" if i < 8 else "ride", i, fill="cresc" if last else None)
        if last: RIS.bar(b, "R:2 D4:2")
    elif n == "日の出":                                 # 最後のサビ: 全員 → 5小節めからドラム・ピアノ・ベースが1つずつ抜け、アコギと歌だけが残る。最後に自転車のベル
        gl(b, "full" if i < 6 else "ring"); gr(b, "push") if i < 4 else None
        if i < 5: bass(b, *BP[i % 4])
        if i < 6: pno(b, "x-------x-------")
        if i < 4: dr(b, "full", i, crash_=i == 0)
        if i == 7: BIKE.bar(b, "R:2 F#6:0.125 F#6:0.125 F#6:1.75")                           # 最後: ベルがもう一度（坂を下りて帰る）
for st in (SL, SR): st.end(min(S.nb, (st.last or 0) + 1))
S.fade_out = 3.0
S.desc = ("仮: 人間の打ち込みの書き起こし（11/30 05:14・13小節）の形を土台にした歌もの。80・ロ長調。歌：重音テト（クリア）。アコギの弾き語り＋バンド。"
          "朝5時14分、日の出を見に、まだ暗い坂道を自転車でのぼる。語りの歌は元の楽譜どおり B に居すわって和音だけが動く。雲がかかり、丘の上で全員が止まって自転車のベルが鳴る。"
          "雲が切れて日の出のサビ。最後は楽器が1つずつ抜けて、アコギと歌だけが残る。")
finish(S, LY, V, 0, flat=True)
post(_sys.argv[1], S, VOCAL, "clear", gains={"語り1": 2.0, "サビ1": 1.3, "雲": 1.5, "丘の上": 2.5, "にせの立ち上げ": 1.6, "朝の風": 2.2, "語り2": 1.9, "サビ2": 1.4, "日の出": 1.6},
     swing=0.0, feel="laidback", human=0.35)
# ---- 調声（人間「ボカロ曲作る時必ず調声するようにして」）— この曲用: 語りは置くように弱く、サビは跳び上がる音をしゃくって強く、句の終わりはゆらす ----
from vt3x_lib import load, save, remark, harmony
def tune(x):
    mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
    if k == "verse":
        if x["pos"] % 1: mk += "?"                           # 語り: 裏の短い音は弱く（話すように）
        if x["tail"] and L_ >= 1: mk += "~"
        if up and x["prev"] is not None and x["midi"] >= x["prev"] + 7: mk += "/!"    # 語り2 の6度の跳び上がりはしゃくって強く
    elif k == "chorus":
        if L_ >= 0.5 and x["prev"] is not None and x["midi"] >= x["prev"] + 3: mk += "!/"
        elif x["head"]: mk += "!"
        elif L_ <= 0.25: mk += "?"
        if x["tail"] and L_ >= 1.5: mk += "~"
        elif x["tail"] and L_ >= 1 and not up: mk += "\\"
    return mk
remark(_sys.argv[1], S, tune)
js = load(_sys.argv[1]); base = {"verse": -0.16, "chorus": 0.1}; dyn = []
for n_, b0, L_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, L_, 2):
        st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * 0.12
        dyn += [[st, base[k_] + lift - 0.05], [st + 3, base[k_] + lift + 0.05], [st + 7.5, base[k_] + lift]]
js["vocals"][0]["dynamics"] = dyn; save(_sys.argv[1], js)
harmony(_sys.argv[1], S, [("サビ2", 8, 24, KA)], steps=2, vol=0.28)          # サビ2 の後半だけ3度下のハモリ
js = load(_sys.argv[1])
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
MIXDB = {}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
# v3: 前奏の最初の4秒が本体より -8.6dB → 語り1 の頭4小節のアコギを大きめにして、なめらかに元へ（人間「前奏が小さすぎる曲がある」）
for p_ in js["parts"]:
    if "アコギ" in p_["role"]:
        g = (list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb)[:S.nb]
        for k_, r_ in enumerate([1.7, 1.55, 1.4, 1.25, 1.12, 1.0]): g[k_] = round(g[k_] * r_, 4)
        p_["barGain"] = g
save(_sys.argv[1], js)
