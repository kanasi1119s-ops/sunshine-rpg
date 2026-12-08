# GB01「凍った湖の二人（仮）」— 2026-12-08 人間「ギターのアルペジオとベースだけで完結する曲をください」。インスト（15曲のシリーズとは別）。
# 楽器は2つだけ: ギター（クリーン・コーラスなし。FSBS のクリーンの録音。はじめは Karoryfer の hofner）を左右2本、指弾きの5弦ベース（Black And Blue Basses の録音 bnb。はじめは Karoryfer のジャズベース）。
#   Lギター＝低い開放弦の形のアルペジオ（gtr2_lib の Strummer.arp: 弾いた弦は次に弾くまで鳴りつづける）。
#   Rギター＝まん中の弦の三和音のアルペジオ（同じく Strummer.arp）＋いちばん上の弦で旋律をつなぐ（フィンガースタイル）。
#   ベース＝ルートだけでなく、対旋律と、旋律そのもの（前ぶれ・役の入れかえ・終わり）も弾く。
# 物語: 凍った湖でスケートをする二人。ベース＝先に氷に出た人、ギター＝あとから来た人。ベースがひとりで最後のサビの旋律を先に滑ってみせる →
#   ギターが入ってそれぞれに滑る → だんだん速く → 並んで滑る → 役を入れかえる → 手をつないで回る（調を上げた別の和音のサビ）→ 片方が転んで止まる →
#   起き上がって二人で同じ旋律を滑る → 夕方、ギターが先に上がり、ベースがひとり芯の旋律を残して終わる。
# この曲だけの音: 二人＝ギターとベース。旋律の受けわたし・役の入れかえ・同じ旋律の重ね・転んで止まる2小節。
# 形: くじ（form_dice.py --skeleton 1208 270 88 --min-chorus 2）。始まり＝最後のサビの旋律を別の楽器で先に聞かせる（ベースで）。
#   引き直し: 終わり方「全員で1打して止まる」は10曲め（1130_1019b）と同じ → 「だんだん楽器が抜けて、1つだけ残る」（種 1210 の終わり方）。
#   旋律の芯（くじ）: 同じ2音をゆらしてから、5度上へ跳ぶ。崩し: 句の最後を次の句の頭に食いこませる／芯を1拍ずらして入る／6度以上の大きな跳び上がりでのばす。
# 単調にしないため: アルペジオの型を場面で変える（8分・16分・まばら・交互）、音の高さの場所を動かす、休み、調を1度上げる（ニ長調 → ホ長調 → ニ長調）。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys
VOCAL = False

S = Song("99", "gb-01", "凍った湖の二人（仮）", "Two on the Frozen Lake", 88, 4, "D", "major", "ギターのアルペジオとベースのデュオ（インスト）")
S.kit = "naked"; # v3: v2（6.97）はギターが hofner・ベースが growly。サビだけでくらべて（ギター hofner 6.85・gretsch 6.87・fsbs-clean 7.36／ベース growly 7.36・finger 7.73・bnb 7.77・jpop 7.77）
#   → ギター fsbs-clean、ベース bnb（5弦の指弾き）
S.flags = "--guitar fsbs-clean --bass bnb " + S.flags + " --space hall --space-wet 0.14"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}
def chk(name, bars):
    for k, s in enumerate(bars):
        t = sum(float(x.split(":")[1].rstrip("!")) for x in s.split())
        assert abs(t - 4) < 1e-6, (name, k, t, s)
    return bars

DM7, GM7, BM, A, AS, GM6, EM, FSM, BB, D = "Dmaj7", "Gmaj7", "Bm7", "A", "Asus4", "Gm6", "Em7", "F#m7", "Bbmaj7", "D"
CH = [GM7, A, FSM, BM, GM7, A, DM7, DM7]
SCN = [("前ぶれ", "intro", [GM7, A, FSM, BM]),
       ("A1", "verse", [DM7, GM7, DM7, GM7, BM, A, GM7, GM6, DM7, EM, FSM, AS]),
       ("新しい歌", "verse", [BM, GM7, D, A, BM, GM7, EM, AS]),
       ("だんだん速く", "pre", [GM7, A, BM, D, GM7, A, BB, AS]),
       ("サビ1", "chorus", CH),
       ("入れかえ", "verse", [EM, FSM, GM7, A, EM, FSM, BB, AS]),
       ("静か", "break", [DM7, GM7, DM7, GM7, EM, AS]),
       ("サビ2", "chorus", CH[:7] + [D]),
       ("B", "pre", [BM, FSM, GM7, D, BM, FSM, GM6, AS]),
       ("手をつないで回る", "chorus", ["Amaj7", "B", "G#m7", "C#m7", "Amaj7", "B", "Emaj7", "Emaj7"]),
       ("転ぶ", "bridge", [BB, AS]),
       ("二人で", "verse", [DM7, GM7, DM7, GM7, BM, A, GM7, GM6, DM7, EM, FSM, GM7, BM, A, GM7, AS]),
       ("夕方", "outro", [DM7, GM7, DM7, GM6, DM7, DM7])]
for n, k, chs in SCN: S.scene(n, len(chs), k, chs)
S.plain_scenes = tuple(n for n, *_ in SCN)
LY = Lyrics(S)
c0 = lambda b: S.chords[b].split("|")[0]

# ================= 旋律 =================
# サビ（2小節の句）: 芯＝F#・E をゆらして B へ（5度上）。7小節めは D5 → B5 と6度跳び上がってのばす
MCH = chk("サビ1", ["R:0.5 F#5:0.5 E5:0.5 F#5:0.5 E5:0.5 B5:1.5!", "A5:1 G5:0.5 F#5:0.5 E5:2",
                    "R:0.5 E5:0.5 C#5:0.5 E5:0.5 C#5:0.5 A5:1.5!", "F#5:1 E5:0.5 D5:0.5 B4:2",
                    "R:0.5 F#5:0.5 E5:0.5 F#5:0.5 E5:0.5 B5:1.5!", "C#6:1 B5:0.5 A5:0.5 E5:2", "R:1 D5:1 B5:2!", "A5:4"])
# サビ2（3小節の句 → 3小節の句 → 2小節）: 芯を1拍ずらして入る。句の最後の音を、次の句の頭に食いこませる
MCH2 = chk("サビ2", ["R:1 F#5:0.5 E5:0.5 F#5:0.5 E5:0.5 B5:1", "B5:1 A5:1 G5:0.5 F#5:0.5 E5:1", "C#5:2 R:0.5 E5:0.5 C#5:0.5 E5:0.5",
                     "D5:2 F#5:1 B5:1!", "G5:1 F#5:1 E5:1 F#5:0.5 E5:0.5", "A5:2 R:2",
                     "R:0.5 F#5:0.5 E5:0.5 F#5:0.5 E5:0.5 D6:1.5!", "D6:2 R:2"])
# 手をつないで回る（ホ長調・1小節の短い句をたたみかける）
MCH3 = chk("手をつないで回る", ["R:0.5 G#5:0.5 F#5:0.5 G#5:0.5 C#6:1! R:1", "R:0.5 F#5:0.5 D#5:0.5 F#5:0.5 B5:1! R:1",
                                "R:0.5 D#5:0.5 B4:0.5 D#5:0.5 G#5:1! R:1", "R:0.5 E5:0.5 C#5:0.5 E5:0.5 G#5:1! R:1",
                                "R:0.5 G#5:0.5 F#5:0.5 G#5:0.5 C#6:1! E6:1", "D#6:1 C#6:0.5 B5:0.5 F#5:2", "R:0.5 G#5:0.5 F#5:0.5 G#5:0.5 B5:2", "B5:4"])
# A（休みから入って最後をのばす）: 低めで、芯を A・F# のゆれで
# v2: v1 は旋律のリズムが前の曲（鍵盤ジャンクション 68.7%）と似ていた（「1拍休んで8分4つ → 4分」「全音符」）→ 16分と付点でゆらし、のばす音の終わりを動かす
MA = chk("A1", ["R:1.5 A4:0.25 F#4:0.25 A4:0.5 F#4:0.75 C#5:0.75", "B4:2.5 A4:0.5 B4:1", "R:1.5 A4:0.25 F#4:0.25 A4:0.5 F#4:0.75 E5:0.75", "D5:3 R:1",
                "R:1.5 B4:0.25 A4:0.25 B4:0.5 A4:0.75 F#5:0.75", "E5:2.5 D5:0.5 E5:1", "R:1.5 D5:0.25 B4:0.25 D5:0.5 B4:0.75 F#5:0.75", "E5:1.5 D5:2.5",
                "R:1.5 A4:0.25 F#4:0.25 A4:0.5 F#4:0.75 C#5:0.75", "B4:1.5 G4:2.5", "R:1.5 C#5:0.25 A4:0.25 C#5:0.5 A4:0.75 E5:0.75", "D5:3 R:1"])
MA2 = MA[:11] + chk("二人で", ["B4:1.5 D5:2.5", "R:1.5 B4:0.25 A4:0.25 B4:0.5 A4:0.75 F#5:0.75", "E5:2.5 D5:0.5 E5:1", "R:1.5 D5:0.25 B4:0.25 D5:0.5 B4:0.75 G5:0.75", "E5:1.5 D5:2.5"])
# 新しい歌（同じ音を連打してから跳ぶ）
MN1 = chk("新しい歌", ["R:0.5 D5:0.5 D5:0.5 D5:0.5 B5:1.5! A5:0.5", "F#5:2 R:2", "R:0.5 A4:0.5 A4:0.5 A4:0.5 F#5:1.5! E5:0.5", "E5:2 R:2",
                       "R:0.5 D5:0.5 D5:0.5 D5:0.5 D6:1.5! B5:0.5", "B5:1 A5:1 F#5:2", "R:0.5 B4:0.5 B4:0.5 B4:0.5 G5:1.5! F#5:0.5", "E5:2 D5:2"])
# だんだん速く: まばらに上がっていく
MU = chk("だんだん速く", ["R:2 B4:1 D5:1", "E5:2 C#5:1 E5:1", "F#5:2 D5:1 F#5:1", "A5:4", "R:2 B5:1 A5:1", "C#6:2 B5:1 A5:1", "D6:2 A5:2", "A5:4"])
# 入れかえ（ベースが旋律・高い音から下りてくる）
MBS = chk("入れかえ", ["B3:1! A3:0.5 G3:0.5 E3:1 D3:1", "C#4:1! B3:0.5 A3:0.5 F#3:2", "D4:1! C#4:0.5 B3:0.5 F#3:1 D3:1", "E3:2 A2:2",
                       "D4:1! B3:0.5 A3:0.5 G3:1 E3:1", "E4:1! C#4:0.5 A3:0.5 F#3:2", "F4:1! D4:0.5 A#3:0.5 F3:1 D3:1", "A2:4"])
MQ = chk("静か", ["R:2 F#5:0.5 E5:0.5 F#5:1", "R:2 B5:1 A5:1", "R:2 F#5:0.5 E5:0.5 A5:1", "R:2 D6:1 B5:1", "R:2 G5:0.5 F#5:0.5 E5:1", "D5:4"])
MB = chk("B", ["R:0.5 F#5:0.5 E5:0.5 F#5:0.5 E5:1 D5:1", "C#5:2 A4:2", "R:0.5 G5:0.5 F#5:0.5 G5:0.5 F#5:1 D5:1", "D5:4",
               "R:0.5 F#5:0.5 E5:0.5 F#5:0.5 B5:2!", "A5:1 E5:1 C#5:2", "R:0.5 G5:0.5 E5:0.5 D5:0.5 A#4:1 D5:1", "E5:2 D5:2"])
ME = chk("夕方", ["D6:1 C#6:0.5 B5:0.5 A5:2", "B5:1 A5:0.5 F#5:0.5 D5:2", "A5:1 F#5:0.5 E5:0.5 C#5:2", "D5:2 R:2"])

# ================= 楽器 =================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
GSP = lambda v, pn, br: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.7, "release": 0.6, "bright": br, "reverb": 0.24, "fx": [HP(85), LP(6500)]}
GL = [S.track(f"Lギター（低い開放弦のアルペジオ）{i + 1}弦め", "guitar", **GSP(0.1, -0.42, -0.35)) for i in range(6)]
GR = [S.track(f"Rギター（三和音のアルペジオ）{i + 1}弦め", "guitar", **GSP(0.085, 0.42, -0.2)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1208), G2.Strummer(GR, S, 1209); SL.gap = SR.gap = 0.02
# v4: 旋律のギターは、FSBS のクリーンだと弾いた頭に「パチッ」が出た（旋律だけで2か所。hofner は0だが曲全体の点が低い）→ 旋律だけジャズギターの音色に（1か所・旋律だけの点 8.17）
TOP = S.track("Rギター（いちばん上の弦の旋律）", "guitar", mono=False, **{**GSP(0.12, 0.3, -0.1), "patch": _os.environ.get("TP_", "jazzGuitar")})
BASS = S.track("指弾きのベース（5弦）", "bass", volume=0.24, pan=0, fx=[{"type": "eq", "low": 1.5, "mid": 1.0, "midHz": 800, "high": -1.5}, LP(3200),
                                                                         {"type": "compressor", "threshold": -18, "ratio": 2.5, "attack": 0.012, "release": 0.18}])

ARP = {"8": "0-1-2-3-4-3-2-1-", "alt": "0-3-1-4-0-3-1-4-", "16": "0123432101234321", "sparse": "0---3---2---4---", "wave": "0-2-4-2-1-3-5-3-",
       "low": "0-1-2-1-0-1-2-1-", "hold": "0-------3-------", "once": "0-1-2-3-4-5-----"}
RARP = {"8": "-0-1-2-1-0-1-2-1", "off": "--0---1---2---1-", "16": "0120120120120120", "sparse": "--0-------1-----"}
def shape_l(b): return G2.open_shape(c0(b))
_prev = [None]
def shape_r(b):
    sh = G2.triad(c0(b), _prev[0], 59, 66); _prev[0] = sh; return sh
def gl(b, kind): SL.arp(b, ARP[kind], shape_l(b))
def gr(b, kind): SR.arp(b, RARP[kind], shape_r(b))
def top(b, s, k=0): TOP.bar(b, transpose(s, k))
def transpose(s, k):
    if not k: return s
    out = []
    for t in s.split():
        n, v = t.split(":", 1)
        out.append(t if n == "R" else f"{N(midi(n) + k)}:{v}")
    return " ".join(out)

def tone(ch, deg):
    q = ch.split("|")[0]; minor = "m" in q.replace("maj", "")
    third = 3 if minor else (5 if "sus4" in q else 4); fifth = 7
    sev = 11 if "maj7" in q else (10 if "7" in q else 9)
    return {"1": 0, "2": 2, "3": third, "5": fifth, "6": 9, "7": sev, "8": 12}[deg]
BP = {"hold": [(0, 8, "1"), (8, 4, "5"), (12, 4, "8")],
      "walk": [(0, 4, "1"), (4, 4, "3"), (8, 4, "5"), (12, 4, "a")],                           # a＝次の和音の根音へ半音で寄る
      "count": [(0, 3, "1"), (3, 1, "5"), (4, 2, "8"), (6, 2, "7"), (8, 3, "5"), (11, 1, "3"), (12, 4, "6")],     # 対旋律
      "push": [(0, 2, "1"), (2, 2, "1"), (4, 2, "8"), (6, 2, "5"), (8, 2, "1"), (10, 2, "3"), (12, 2, "5"), (14, 2, "8")],
      "root": [(0, 16, "1")], "half": [(0, 8, "1"), (8, 8, "5")]}
def bass(b, kind, lo=33):
    ch = c0(b); r = low_root(ch, lo); out = []; pos = 0
    nxt = low_root(c0(b + 1), lo) if b + 1 < S.nb else r
    for st, L, dg in BP[kind]:
        if st > pos: out.append(f"R:{(st - pos) / 4:g}")
        m = (nxt - 1 if nxt > r else nxt + 1) if dg == "a" else r + tone(ch, dg)
        out.append(f"{N(m)}:{L / 4:g}"); pos = st + L
    if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
    BASS.bar(b, " ".join(out))

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "前ぶれ":                                         # ベースがひとりで、最後のサビの旋律を2オクターブ下で先に滑ってみせる
        BASS.bar(b, transpose(MCH[i], -24))
    elif n == "A1":                                           # ギターが入る: Lはゆっくりの8分、Rは裏で少し。旋律はRの上の弦。ベースはのばす
        top(b, MA[i]); gl(b, "8" if i % 4 != 3 else "low"); bass(b, "hold")
        if i >= 4: gr(b, "sparse")
    elif n == "新しい歌":                                     # 新しい歌: 交互のアルペジオ、ベースは歩く
        top(b, MN1[i]); gl(b, "alt"); gr(b, "off"); bass(b, "walk")
    elif n == "だんだん速く":                                  # だんだん速く: Lは8分 → 16分、Rも16分に。ベースは8分で押す
        top(b, MU[i]); gl(b, "8" if i < 4 else "16"); gr(b, "off" if i < 4 else "16"); bass(b, "walk" if i < 4 else "push")
    elif kd == "chorus" and n != "手をつないで回る":           # 並んで滑るサビ: Lは波の形、Rは8分、ベースは対旋律
        top(b, (MCH if n == "サビ1" else MCH2)[i]); gl(b, "wave"); gr(b, "8"); bass(b, "count" if i % 2 == 0 else "push")
    elif n == "手をつないで回る":                              # 調を上げて回る: 16分で回るアルペジオ、ベースは押す
        top(b, MCH3[i]); gl(b, "16" if i % 2 == 0 else "wave"); gr(b, "16"); bass(b, "push" if i % 2 == 0 else "count", 35)
    elif n == "入れかえ":                                     # 役の入れかえ: ベースが旋律、ギターは低い分散和音だけ
        BASS.bar(b, MBS[i]); gl(b, "low" if i % 2 == 0 else "alt"); gr(b, "sparse")
    elif n == "静か":                                         # 静か: 音の種類を減らす（Rの上の弦と、Lのまばらな形だけ。ベースはのばすだけ）
        top(b, MQ[i]); gl(b, "sparse" if i < 4 else "low"); bass(b, "root")     # v3: 後半でまばらすぎて -3.5dB 下がった → 後半は低い弦の8分、ベースは最初から
    elif n == "B":
        top(b, MB[i]); gl(b, "alt"); gr(b, "8" if i >= 4 else "off"); bass(b, "half" if i < 4 else "walk")
    elif n == "転ぶ":                                         # 片方が転んで止まる: Lが1回だけゆっくり下から弾いて、あとは止まる。ベースは2小節めに A をそっと
        if i == 0: SL.arp(b, ARP["once"], shape_l(b))
        else: BASS.bar(b, f"{N(low_root(AS, 33))}:4"); SL.arp(b, "................", shape_l(b))
    elif n == "二人で":                                       # 起き上がって二人で: 旋律をRの上の弦とベース（2オクターブ下）で重ねる。8小節めから
        top(b, MA2[i]); gl(b, "8" if i < 8 else "alt"); gr(b, "off" if i < 8 else "8")
        if i < 8: bass(b, "hold" if i % 2 == 0 else "walk")
        else: BASS.bar(b, " ".join(t if t.startswith("R") else t.rstrip("!") + "%82" for t in transpose(MA2[i], -24).split()))   # v3: 重ねる旋律は少し弱く（仕上げで -1.8dB 押し下げられた）
    elif n == "夕方":                                         # 夕方: ギターが先に上がる（4小節で終わり）、ベースがひとり芯の旋律を残す
        if i < 4: top(b, ME[i]); gl(b, "sparse" if i < 3 else "hold"); bass(b, "root")
        elif i == 4: BASS.bar(b, "R:0.5 F#3:0.5 E3:0.5 F#3:0.5 E3:0.5 B3:1.5!")
        else: BASS.bar(b, "D3:4")
for st in (SL, SR):
    for s_ in list(st.ring): st._stop(s_, S.bar_beat(S.nb) - 0.01)
S.fade_out = 0
S.desc = ("仮: インスト。ギターのアルペジオ（左右2本）と指弾きのベースだけのデュオ（88・ニ長調・途中でホ長調）。"
          "凍った湖でスケートをする二人（ベースとギター）。ベースがひとりで最後のサビの旋律を先に滑ってみせて始まり、"
          "役を入れかえ、手をつないで回り（調を上げる）、片方が転んで止まり、最後は二人で同じ旋律を滑る。ギターが先に上がり、ベースが芯の旋律を残して終わる。形はくじ（種 1208）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save
js = load(_sys.argv[1])
for st in (SL, SR): st.velocity(js)                                                              # 弦ごとの音の強さ（仕上げの前に）
save(_sys.argv[1], js)
post(_sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="laidback", human=0.35)
from vt3x_lib import scene_gain
scene_gain(_sys.argv[1], S, {"サビ1": 1.3, "サビ2": 1.32, "手をつないで回る": 1.38})          # v3: サビが A と同じ大きさ（+0.1dB）だった
js = load(_sys.argv[1])
MIXDB = {}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "popLeadClear"]
save(_sys.argv[1], js)
