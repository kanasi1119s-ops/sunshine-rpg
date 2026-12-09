# vb25 01j「既読メトロノーム」J-POP 版（ピアノとバンド）（2026-12-10 人間「jpop版とkawaiiフューチャーベース版も作ろう」→ 歌入りとBGMの両方・旋律と歌詞はそのまま・ピアノとバンド）
# 旋律・歌詞・和音の骨は vb25_01_metronome.py のまま。伴奏・楽器・前奏・間奏・ソロ・終わり方は一から書いた。
# この版の芯（サイダーの新編曲・ギターバンド版とのちがい）:
#   - 始まり: ピアノだけが、サビの「それでもまつ」の形をそっと弾く → 胸の音が1回 → バンドとピアノのリフ（サイダーはベースだけで始まる）
#   - 主役はピアノ（右手の和音・左手の8分・オクターブ・分散和音を場面で弾き分ける）。ギターは脇役（クリーンのかき鳴らしと、うすい歪みののばし）
#   - もとの「ピアノの間」は、ピアノソロ8小節（新しく書いた）。Cメロはピアノと歌だけ
#   - 終わり: バンドで1回止めたあと、ピアノだけがフックを弾き、和音が残る中で胸の音が止まる
#   - ベースは、ギターバンド版・サイダーの新編曲と別の型（pump・dot2・climb・tie）
#   - 使わない: クラップ・オーケストラの楽器・フルート・オカリナ・コーラスをかけたクリーン。歌の版では、歌をなぞる楽器は入れない
# 物語（もとのまま）: 夜中に送ったメッセージに「既読」がついたのに返事が来ない。胸の音がメトロノームのように速くなる。最後に「ごめん、寝てた。明日会おう」。
from vb25_lib import *
import gtr2_lib as G2
from vp25_lib import rock_gtr_spec, chord_pcs as _cpcs, parse_chord as _pch
import os as _os, sys as _sys, re as _re

S = Song("01", "metronome-jpop", "既読メトロノーム（仮）J-POP版", "Read Receipt Metronome (J-POP)", 164, 4, "C#", "minor", "J-POP（ピアノとバンド・編曲し直し）")
S.kit = "naked-x"; S.flags = "--bass bnb " + S.flags + " --piano salamander --space room --space-wet 0.12"
S.keep_vocal_notes = True; S.no_depth = True
K = S.key; KE = Key("E", "major"); KF = Key("F", "major")

VER = ["C#m", "A", "B", "G#m7", "C#m", "A", "F#m7", "G#7"]
PRE = ["A", "B", "G#m7", "C#m", "F#m7", "G#7", "A", "B"]
CHO = ["A", "B", "G#m7", "C#m", "F#m7", "B", "E", "E/G#", "A", "B", "G#m7", "C#m7", "F#m7", "Am6", "E/G#", "B"]
CHO_F = ["Bb", "C", "Am7", "Dm", "Gm7", "C", "F", "F/A", "Bb", "C", "Am7", "Dm7", "Gm7", "Bbm6", "F/A", "C"]
CMELO = ["A", "G#m7", "F#m7", "E", "A", "B", "C#m", "C#m/B", "A", "G#m7", "F#m7", "E/G#", "A", "B", "Csus4", "C"]
PRELUDE = ["Amaj7", "B", "G#m7", "C#m"]                                       # ピアノだけ（サビの和音で、サビの形をそっと）
RIFF = ["C#m", "A", "B", "G#7"]                                              # バンドとピアノのリフ（新しく書いた）
INTER = ["A", "B", "C#m", "C#m/B", "F#m7", "G#m7", "A", "B"]                 # 間奏
SOLO_CH = ["Amaj7", "B", "G#m7", "C#m7", "F#m7", "B", "Emaj7", "G#7"]        # ピアノソロ
OUT = ["Bb", "C", "Am7", "Dm7", "Bbmaj7", "C", "Fmaj7", "Fmaj7"]

SCN = [("ピアノだけ", "intro", PRELUDE), ("リフ", "intro", RIFF), ("既読", "verse", VER * 2), ("消したい言葉", "pre", PRE), ("それでも待ってる", "chorus", CHO),
       ("画面を見る", "interlude", INTER), ("時計の針", "verse", VER * 2), ("消したい言葉2", "pre", PRE), ("待つのがこわい", "chorus", CHO),
       ("ピアノソロ", "solo", SOLO_CH), ("眠れない夜", "bridge", CMELO), ("それでも", "break", CHO[:8]), ("明日会おう", "chorus", CHO_F * 2),
       ("胸の音が止まる", "outro", OUT)]
for n_, k_, c_ in SCN: S.scene(n_, len(c_), k_, c_)
S.plain_scenes = {n_ for n_, *_ in SCN}
sc = S.sc
ch_ = lambda b: S.chords[b]
c0 = lambda b: S.chords[b].split("|")[0].split("/")[0]

# ================= 旋律（もとの歌の線のまま）=================
VERSE = ["R:1 3:0.5 3:0.5 2:0.5 1:1 R:0.5", "3:1 4:0.5 3:1.5 R:1", "R:0.5 2:0.5 4:0.5 5:0.5 5:2", "4:1 2:1.5 R:1.5",
         "R:0.5 3:0.5 3:0.5 4:0.5 5:1 3:1", "6:1 5:0.5 3:1.5 R:1", "R:0.5 4:0.5 3:3", "R:4",
         "R:1 3:0.5 3:0.5 4:0.5 5:1.5", "6:1 5:0.5 3:1.5 R:1", "R:0.5 4:0.5 4:0.5 5:0.5 7:2", "5:2 R:2",
         "R:0.5 3:0.5 3:0.5 3:0.5 5:2", "6:1 5:0.5 3:0.5 3:2", "R:0.5 4:0.5 3:0.5 4:0.5 6:2", "5:1 #7:1 2':2"]
BM = ["3:1 4:0.5 3:0.5 6:1.5 R:0.5", "4:1 5:0.5 4:0.5 7:1.5 R:0.5", "5:1 7:0.5 1':0.5 2':1 1':1", "1':2 R:1 5:0.5 6:0.5",
      "6:1 1':0.5 6:0.5 3':1.5 R:0.5", "#7:1 2':0.5 #7:0.5 4':1.5 R:0.5", "3':1.5 2':0.5 3':1 4':1", "5':2 R:2"]
CH = ["R:0.5 6:0.25 6:0.25 6:0.5 1':0.5 6:0.5 5:0.5 R:1", "R:0.5 5:0.25 5:0.25 5:0.5 7:0.5 5:0.5 4:0.5 R:1",
      "R:0.5 3:0.25 3:0.25 3:0.5 3':1.5 2':0.5 R:0.5", "1':0.5 7:0.5 6:0.5 5:0.5 6:1.5 R:0.5",
      "R:0.5 6:0.25 6:0.25 6:0.5 1':0.5 2':0.5 1':0.5 6:1", "R:0.5 5:0.25 5:0.25 5:0.5 7:0.5 1':0.5 2':1 R:0.5",
      "3':1 2':0.5 1':0.5 2':1.5 1':0.5", "1':2 R:1 5:0.5 6:0.5",
      "R:0.5 6:0.25 6:0.25 6:0.5 1':0.5 6:0.5 5:0.5 R:1", "R:0.5 5:0.25 5:0.25 5:0.5 7:0.5 5:0.5 4:0.5 R:1",
      "R:0.5 3:0.25 3:0.25 3:0.5 3':1.5 2':0.5 R:0.5", "1':1 7:1 6:2",
      "R:0.5 3':0.25 3':0.25 3':0.5 2':0.5 1':0.5 6:0.5 1':1", "1':1.5 6:0.5 b6:1 4:1", "4:1 3:1 R:1 1:0.5 3:0.5", "5:3 R:1"]
CH_END = CH[:12] + ["R:0.5 3':0.25 3':0.25 3':0.5 2':0.5 1':0.5 6:0.5 1':1", "2':1 3':1 5':2", "5':2 4':1 3':1", "3':4"]
CM = ["3':4", "2':2 1':2", "1':2 6:2", "5:4", "3':4", "4':2 2':2", "3':3 R:1", "R:4",
      "R:1 6:0.5 1':0.5 3':2", "R:1 5:0.5 7:0.5 2':2", "R:1 4:0.5 6:0.5 1':2", "R:1 3:0.5 5:0.5 1':2",
      "R:0.5 1':0.5 3':0.5 4':0.5 6':2", "R:0.5 2':0.5 4':0.5 5':0.5 7':2", "1'':4", "R:4"]
# 新しく書いた: 前奏・間奏のギターの句（付点ではずむ、句の頭を休む）と、ギターソロ
GHOOK = ["R:0.5 5:0.5 1':0.75 7:0.75 5:0.5 3:1", "R:0.5 4:0.5 6:0.75 5:0.75 4:0.5 2:1", "R:0.5 3:0.5 5:0.75 1':0.75 2':0.5 3':1", "2':1.5 1':0.5 7:1 R:1"]
# 新しく書いた: リフ・間奏・ソロのピアノの句（句の頭を休み、付点ではずむ）
RIFFL = ["R:0.5 5':0.5 3':0.5 1':0.5 7:0.75 1':0.75 3':0.5", "R:0.5 3':0.5 1':0.5 6:0.5 5:0.75 6:0.75 1':0.5", "R:0.5 4':0.5 2':0.5 7:0.5 6:0.75 7:0.75 2':0.5", "#7:1 2':0.5 4':0.5 3':2"]
PSOLO = ["R:0.5 3':0.5 6':0.75 5':0.75 3':0.5 1':1", "R:0.5 2':0.5 4':0.5 6':0.5 5':1.5 4':0.5", "3':0.5 5':0.5 1'':1 7':0.5 6':0.5 5':1", "6':0.25 7':0.25 1'':0.5 3'':1.5 R:1.5",
         "R:0.5 6':0.5 4':0.5 1':0.5 3':0.75 4':0.75 6':0.5", "7':0.75 6':0.75 5':0.5 4':1 2':1", "3':0.5 4':0.5 5':0.5 7':0.5 1'':1.5 7':0.5", "#5':2 7':1 R:1"]
for l in RIFFL + PSOLO: assert abs(total(K.mel(l, oct=4)) - 4) < 1e-6, l

# ================= 楽器 =================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
PNFX = [{"type": "eq", "low": -2, "mid": -4, "midHz": 320, "high": 1}, {"type": "eq", "low": 0, "mid": 2, "midHz": 3000, "high": 0}]
def piano(role, vol, pan=-0.1, rv=0.2): return S.track(role, "piano", volume=vol, pan=pan, reverb=rv, fx=PNFX)
PR = piano("ピアノ（右手）", 0.1, 0.15)
PL = piano("ピアノ（左手）", 0.1, -0.2)
PC = [piano(f"ピアノ（右手の和音{i + 1}）", 0.085, 0.1) for i in range(3)]
PM = piano("ピアノ（うた・ソロ・リフ）", 0.13, 0.0, 0.18)             # 役の名前に「旋律」「リード」を入れない（歌とちがう音に直されないように）
PMO = piano("ピアノ（うたのオクターブ）", 0.07, 0.05, 0.18)
CSP = {"amp": "crystal", "chorus": 0, "reverb": 0.24, "humanPitch": 0, "sustain": 1.6, "release": 0.5, "fx": [HP(160), {"type": "eq", "low": 0, "mid": -3.5, "midHz": 350, "high": 0}]}
ODS = {**{k: v for k, v in rock_gtr_spec(0.05, 0).items() if k not in ("guitarTone", "fx", "volume", "pan")}, "amp": "overdrive", "chorus": 0, "sustain": 2.6, "release": 0.7,
       "fx": [HP(170), {"type": "eq", "low": 0, "mid": -2.5, "midHz": 400, "high": 0}]}
GC = G2.Strummer([S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", volume=0.07, pan=0.45, **CSP) for i in range(6)], S, 31)
GL = G2.Strummer([S.track(f"Lギター（うすい歪み）{i + 1}弦め", "distGuitar", volume=0.03, pan=-0.55, **ODS) for i in range(6)], S, 32)
GL.gap = 0.0
BASS = S.track("ベース（指弾き）", "bass", volume=0.6, pan=0, fx=[{"type": "eq", "low": 1.5, "mid": 1.0, "midHz": 800, "high": -1.0}, LP(3200),
                                                          {"type": "compressor", "threshold": -18, "ratio": 2.5, "attack": 0.012, "release": 0.18}])
TICK = S.track("胸の音（木のメトロノーム）", "pad", patch="surgeWoody", volume=0.1, pan=0.3, reverb=0.25, sustain=0.5, fx=[HP(300), {"type": "pingpong", "beats": 0.75, "mix": 0.14, "feedback": 0.22}])
D = S.drumkit()
SIL = Silence(S)

def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def shape_open(c): return G2.open_shape(c) or G2.low_shape(c, with_third=True)
def shape_lo(c): return G2.low_shape(c, with_third=True)
def clean(b, pat, feel=8): GC.bar(b, pat, shape_open(simple(c0(b))), feel=feel)
def odl(b, pat, feel=8): GL.bar(b, pat, shape_lo(simple(c0(b))), feel=feel)
def ticks(note, per_beat, beats=4):
    step = 1 / per_beat; return " ".join(f"{note}:{step:g}" for _ in range(int(round(beats * per_beat))))
def chords3(b, rhythm, center=67):
    vv = voice(ch_(b), center, 4)
    for j in range(3): PC[j].bar(b, " ".join(f"{nm(vv[j + 1])}:{x}" if not str(x).startswith("R") else x for x in rhythm))

# ================= 歌詞（もとの版のまま。2026-12-09 人間「歌版も欲しい」）=================
V1 = ["きどくの", "しるし", "へんじは", "まだ", "すなどけい", "おちて", "ゆく", "", "ひだりの", "こどう", "うるさく", "て", "なんども", "がめんを", "みてしま", "うーー"]
V2 = ["とけいの", "はりが", "おおきく", "なる", "めをとじて", "みても", "きみ", "", "わすれた", "ふりを", "してても", "ね", "そとはね", "あまおと", "やんだよ", "ねーー"]
P1 = ["けしたい", "ことばと", "まよなかの", "てがみ", "いえたら", "らくなの", "ちがうの", "よ"]
P2 = ["ひこうき", "とばして", "ふるえても", "いのる", "あしたの", "きみにも", "あいたい", "ね"]
C1 = ["それでもまつ", "それでもまつ", "きみからの", "ことだまを", "ねむれないよる", "ひつじかぞえ", "このむねの", "めとろ",
      "それでもまつ", "それでもまつ", "そのさきに", "あすが", "なりやまないの", "このおと", "きいてよ", "ね"]
C2 = ["それでもまつ", "それでもまつ", "きどくいろ", "このよるを", "ひとりのへやで", "ひかるがめん", "このむねの", "めとろ",
      "それでもまつ", "それでもまつ", "すなどけい", "かえす", "なりやまないの", "このおと", "とどけて", "よ"]
C3 = ["ごめんねてた", "あしたあおう", "そのことば", "とけていく", "ねむれないよる", "あけてゆくよ", "このむねの", "めとろ",
      "ごめんねてた", "あしたあおう", "くりかえし", "よむの", "なりやまないの", "このおと", "あしたも", "ね"]
C4 = ["ごめんねてた", "あしたあおう", "まちあわせ", "あさのえき", "なにをきてこう", "かんがえてる", "このむねの", "めとろ",
      "ごめんねてた", "あしたあおう", "ようやくね", "ねむる", "なりやまないの", "めとろ", "のーむ", "ー"]
CMV = {2: "もう", 3: "い", 4: "い", 5: "かな", 6: "と", 8: "おもう", 9: "けれど", 10: "まだね", 11: "なるの", 12: "このむね", 13: "のおくで", 14: "ね"}
# 最後のサビの終わり: テトの楽な高さに収める（リードは元の高い旋律のまま＝上で重なる）
CH_END_V = CH_END[:13] + ["2':1 3':1 3':2", "3':2 2':1 1':1", "1':4~"]
LY = Lyrics(S)
VOC_SC = ("既読", "時計の針", "消したい言葉", "消したい言葉2", "それでも待ってる", "待つのがこわい", "眠れない夜", "それでも", "明日会おう")
if VOCAL:
    for name, words in (("既読", V1), ("時計の針", V2)):
        for i, b in enumerate(sc(name)): LY.bar(b, K.mel(VERSE[i], oct=4), words[i])
    for name, words in (("消したい言葉", P1), ("消したい言葉2", P2)):
        for i, b in enumerate(sc(name)): LY.bar(b, K.mel(BM[i], oct=4), words[i])
    for name, words in (("それでも待ってる", C1), ("待つのがこわい", C2)):
        for i, b in enumerate(sc(name)): LY.bar(b, KE.mel(CH[i], oct=4), words[i])
    for i, b in enumerate(sc("眠れない夜")):
        if i in CMV: LY.bar(b, K.mel(CM[i], oct=4) if i < 8 else KE.mel(CM[i], oct=3), CMV[i])
    for i, b in enumerate(sc("それでも")): LY.bar(b, KE.mel(CH[i], oct=4), C1[i])
    for i, b in enumerate(sc("明日会おう")): LY.bar(b, KF.mel((CH + CH_END_V)[i], oct=4), (C3 + C4)[i])


# ================= 旋律（BGM はピアノ。サビはオクターブで重ねる。歌の版では弾かない）=================
if not VOCAL:
    for name, lines, key, oc in (("既読", VERSE, K, 4), ("時計の針", VERSE, K, 4), ("消したい言葉", BM, K, 4), ("消したい言葉2", BM, K, 4)):
        for i, b in enumerate(sc(name)):
            if lines[i] != "R:4": PM.bar(b, key.mel(lines[i], oct=oc))
    for name in ("それでも待ってる", "待つのがこわい"):
        for i, b in enumerate(sc(name)): PM.bar(b, KE.mel(CH[i], oct=4)); PMO.bar(b, KE.mel(CH[i], oct=5))
    for i, b in enumerate(sc("眠れない夜")):
        if i >= 2 and CM[i] != "R:4": PM.bar(b, K.mel(CM[i], oct=4) if i < 8 else KE.mel(CM[i], oct=3))
    for i, b in enumerate(sc("それでも")): PM.bar(b, KE.mel(CH[i], oct=4))
    for i, b in enumerate(sc("明日会おう")): PM.bar(b, KF.mel((CH + CH_END)[i], oct=4)); PMO.bar(b, KF.mel((CH + CH_END)[i], oct=5)) if i >= 16 else None
for i, b in enumerate(sc("ピアノだけ")): PM.bar(b, KE.mel(CH[i], oct=5) if i < 3 else "R:4")         # サビの「それでもまつ」の形をそっと（1オクターブ上）
for i, b in enumerate(sc("リフ")): PM.bar(b, K.mel(RIFFL[i], oct=4))
for i, b in enumerate(sc("画面を見る")): PM.bar(b, K.mel(RIFFL[i % 4], oct=4) if i < 4 else K.mel(RIFFL[(i + 1) % 4], oct=5))
for i, b in enumerate(sc("ピアノソロ")): PM.bar(b, K.mel(PSOLO[i], oct=4))
# 歌の版: 歌が2拍以上休む小節の後半に、ピアノの右手が高い所で短く答える（歌はなぞらない）
ANSW = [(2, 1, 0), (0, 2, 1), (1, 2, 3), (3, 1, 0)]
def answer(b, k, lo="C#5", hi="C#6"):
    tt = tones(c0(b), lo, hi)
    if len(tt) >= 2: PR.bar(b, f"R:2 {nm(tt[min(ANSW[k % 4][0], len(tt) - 1)])}:0.5 {nm(tt[min(ANSW[k % 4][1], len(tt) - 1)])}:0.5 {nm(tt[min(ANSW[k % 4][2], len(tt) - 1)])}:1")
ANSWERED = set()
if VOCAL:
    for name, lines in (("既読", VERSE), ("時計の針", VERSE), ("それでも待ってる", CH), ("待つのがこわい", CH)):
        for i, b in enumerate(sc(name)):
            if lines[i].split()[-1] in ("R:2", "R:4") or lines[i] == "R:4": answer(b, i); ANSWERED.add(b)

# ================= ピアノ（場面ごとに弾き方を変える）=================
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1; ch = ch_(b); r = low(ch, "C#2")
    if n == "ピアノだけ":
        vv = voice(ch, 62, 4)
        for j in range(3): PC[j].bar(b, f"{nm(vv[j + 1])}:4")
        PL.bar(b, f"{nm(r)}:4")
    elif n == "リフ":
        chords3(b, ["R:0.5", 0.5, "R:0.5", 0.5, "R:0.5", 0.5, 1]); PL.bar(b, f"{nm(r)}:1.5 {nm(r + 12)}:1 {nm(r + 7)}:1.5")
    elif n == "既読":
        if i < 8: PL.bar(b, piano_left8(ch, "C#2")); chords3(b, ["R:1", 1, "R:1", 1], 66)          # 左手の8分と、2拍め4拍めの和音
        else:
            if b not in ANSWERED: PR.bar(b, piano_arp16(ch, "C#4", "C#6", (0, 1, 2, 3, 2, 1, 2, 3)))
            PL.bar(b, f"{nm(r)}:2 {nm(r + 12)}:2")
    elif n == "時計の針":                                                       # 2番: 分散和音の形を変え、左手は5度で跳ぶ
        if b not in ANSWERED: PR.bar(b, piano_arp16(ch, "G#3", "G#5", (0, 2, 1, 3, 2, 4, 3, 1)))
        PL.bar(b, f"{nm(r)}:1 {nm(r + 7)}:1 {nm(r + 12)}:1 {nm(r + 7)}:1")
    elif n.startswith("消したい言葉"):
        if last: continue
        t = tones(ch, "C#4", "C#6")
        if i < 4: PR.bar(b, " ".join(f"{nm(t[q % len(t)])}:1" for q in (0, 1, 2, 3)))
        else: PR.bar(b, " ".join(f"{nm(t[q % len(t)])}:0.5" for q in (0, 2, 1, 3, 2, 4, 3, 5)))             # オクターブで上がる8分
        PL.bar(b, piano_left8(ch, "C#2") if i >= 4 else f"{nm(r)}:4")
    elif n in ("それでも待ってる", "待つのがこわい") or (n == "明日会おう"):
        chords3(b, [1, 0.5, 1, 0.5, 1] if i % 2 == 0 else [0.5, 0.5, 0.5, 1, 0.5, 1], 69)
        PL.bar(b, f"{nm(r)}:1.5 {nm(r + 12)}:1 {nm(r + 7)}:1.5")
        if n == "明日会おう" and i >= 16 and b not in ANSWERED and VOCAL and i % 2 == 1:
            t = tones(ch, "C#6", "C#7"); PR.bar(b, f"R:2 {nm(t[2 % len(t)])}:0.5 {nm(t[1])}:0.5 {nm(t[0])}:1")     # 後半: 高い所の飾り
    elif n == "画面を見る":
        chords3(b, ["R:0.5", 0.5, "R:0.5", 0.5, 2], 64); PL.bar(b, f"{nm(r)}:2 {nm(r + 12)}:2")
    elif n == "ピアノソロ":
        chords3(b, ["R:0.5", 0.5, "R:1", "R:0.5", 0.5, "R:1"], 62); PL.bar(b, f"{nm(r)}:1 {nm(r + 12)}:1 {nm(r + 7)}:1 {nm(r + 12)}:1")
    elif n == "眠れない夜":
        vv = voice(ch, 64, 4)
        for j in range(3): PC[j].bar(b, f"{nm(vv[j + 1])}:4")
        PL.bar(b, f"{nm(r)}:4")
        if i >= 8: t = tones(ch, "C#4", "C#5"); PR.bar(b, " ".join(f"{nm(t[q % len(t)])}:1" for q in (0, 2, 1, 3)))
    elif n == "それでも":
        PL.bar(b, f"{nm(r)}:4") if i % 2 == 0 else None
        if VOCAL: t = tones(ch, "C#4", "C#5"); PR.bar(b, " ".join(f"{nm(t[q % len(t)])}:1" for q in (0, 2, 1, 3)))
    elif n == "胸の音が止まる":
        if i < 4: chords3(b, [1, 0.5, 1, 0.5, 1], 69); PL.bar(b, f"{nm(r)}:1.5 {nm(r + 12)}:1 {nm(r + 7)}:1.5")
        elif i == 4: chords3(b, [4], 67); PL.bar(b, f"{nm(r)}:4")
        elif i in (5, 6): PM.bar(b, KF.mel(CH[i - 5], oct=5))                     # ピアノだけがフックを弾く
        elif i == 7: vv = voice(ch, 64, 4); [PC[j].bar(b, f"{nm(vv[j + 1])}:4") for j in range(3)]; PL.bar(b, f"{nm(r)}:4")

# ================= ギター（脇役）=================
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "リフ": clean(b, "D---D-U-D---D-U-")
    elif n == "既読" and i >= 8: clean(b, "D-------D-----U-")
    elif n == "時計の針": clean(b, "D---D-U-D---D-U-" if i % 2 == 0 else "D-------D-U-D-U-")
    elif n.startswith("消したい言葉"):
        if not last: odl(b, "D---------------" if i < 4 else "D-------D-------"); clean(b, "D-U-D-U-D-U-D-U-") if i >= 4 else None
        else: kime = "D-----D---D....." if not n.endswith("2") else "D--U--D-D......."; clean(b, kime, feel=16); odl(b, kime, feel=16)
    elif n in ("それでも待ってる", "待つのがこわい", "明日会おう"):
        clean(b, "D-U-D-U-D-U-D-U-" if i % 2 == 0 else "D-U-D---D-U-D-U-"); odl(b, "D---------------" if i % 2 == 0 else "D-------D-------")
    elif n == "画面を見る": clean(b, "D---D---D---D---"); odl(b, "D---------------")
    elif n == "ピアノソロ" and i >= 4: clean(b, "D-------D-U-D---")
    elif n == "胸の音が止まる" and i < 4: clean(b, "D-U-D-U-D-U-D-U-"); odl(b, "D---------------")
    elif n == "胸の音が止まる" and i == 4: clean(b, "D---------------")
for st in (GC, GL): st.end(min(S.nb, (st.last or 0) + 1))

# ================= ベース（この曲だけの型: pump・dot2・climb・tie）=================
MOD = sc("明日会おう")[0]
SCALE = lambda b: ([4, 6, 8, 9, 11, 1, 3] if b < MOD else [5, 7, 9, 10, 0, 2, 4])
pb = [37]
def bpick(pc, near, lo=28, hi=47): return min((m for m in range(lo, hi + 1) if m % 12 == pc), key=lambda m: abs(m - near))
def broot(c): r_, q_, bs_ = _pch(c); return midi(bs_ + "2") % 12
def app(tgt, frm, b, avoid=()):
    sc_ = SCALE(b); ups = [m for m in range(tgt + 1, tgt + 3) if m % 12 in sc_]; dns = [m for m in range(tgt - 2, tgt) if m % 12 in sc_][::-1]
    for a in (dns + ups if frm < tgt else ups + dns) + [tgt - 1, tgt + 1]:
        if a not in (tgt, frm) + tuple(avoid): return a
    return tgt + 7
def bline(b, kind):
    c = ch_(b); r = bpick(broot(c), pb[0]); nxt = ch_(b + 1) if b + 1 < S.nb else c
    tgt = bpick(broot(nxt), r); pcs = sorted(_cpcs(c))
    mid = next((m for m in range(r + 3, r + 8) if m % 12 in pcs), r + 7)
    a = app(tgt, mid, b, (r,)); o = r + 12 if r + 12 <= 52 else r - 12
    t = {"long": f"{nm(r)}:4",
         "pump": f"{nm(r)}:0.5 {nm(r)}:0.5 {nm(o)}:0.5 {nm(r)}:0.5 {nm(mid)}:1 {nm(a)}:1",          # 8分で押して、和音の音から近づく
         "dot2": f"{nm(r)}:1.5 {nm(mid)}:1.5 {nm(a)}:1",                                           # 付点4分2つ（ピアノの左手と組む）
         "climb": f"{nm(r)}:1 {nm(mid)}:1 {nm(r + 7)}:1 {nm(a)}:1",                                 # 4分で登る
         "tie": f"{nm(r)}:2.5 {nm(o)}:0.5 {nm(a)}:1"}[kind]                                       # のばして、オクターブで跳ねる
    BASS.bar(b, t); pb[0] = a if kind != "long" else r
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1; r = low(ch_(b), "E1")
    if n == "ピアノだけ": continue
    elif n == "リフ": bline(b, "dot2")
    elif n == "既読": bline(b, "tie" if i < 8 else "climb")
    elif n == "時計の針": bline(b, "dot2" if i % 2 == 0 else "climb")
    elif n.startswith("消したい言葉"):
        if not last: bline(b, "long" if i < 4 else "pump")
        else: BASS.bar(b, f"{nm(r)}:1.5! {nm(r)}:1! {nm(r)}:0.5! R:1" if not n.endswith("2") else f"{nm(r)}:0.75! {nm(r)}:0.75! {nm(r)}:0.5! R:2")
    elif n in ("それでも待ってる", "待つのがこわい", "明日会おう"): bline(b, "pump" if i % 4 != 3 else "climb")
    elif n == "画面を見る": bline(b, "dot2")
    elif n == "ピアノソロ": bline(b, "tie" if i < 4 else "climb")
    elif n == "眠れない夜": bline(b, "long") if i >= 8 else None
    elif n == "それでも": pass
    elif n == "胸の音が止まる":
        if i < 4: bline(b, "pump")
        elif i == 4: BASS.bar(b, f"{nm(r)}:4")

# ================= 胸の音 =================
TICK.bar(sc("ピアノだけ")[-1], "R:3 C#5:0.25 R:0.75")                               # ピアノだけの前奏の終わりに1回（既読がついた音）
for name in ("消したい言葉", "消したい言葉2"):
    bs_ = sc(name); TICK.bar(bs_[-3], ticks("C#5", 1)); TICK.bar(bs_[-2], ticks("C#5", 2))
for i, b in enumerate(sc("眠れない夜")):
    if i < 8: TICK.bar(b, ticks("C#5", 0.5))
for i, b in enumerate(sc("胸の音が止まる")):
    if i >= 5: TICK.bar(b, ["C5:2 C5:2", "C5:4", "C5:0.25 R:3.75"][i - 5])

# ================= ドラム（naked-x。サイダーの新編曲・ギターバンド版と型を変える）=================
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "リフ":
        vgroove(D, b, "halfdrive", ghosts=0.25, seed=b)
        if i == 0: crash(D, b)
        if last: put_fill(D, b, "snare16")
    elif n == "既読":
        if i < 8: D.set(b, "X.......X.......", "....x.......x...", "x.x.x.x.x.x.x.x.")     # 軽い（リムの代わりに弱いスネア）
        else: vgroove(D, b, "boombap", ghosts=0.3, seed=b); D.cym(b, ("F2:0.5 " if i % 4 == 0 else "D2:0.5 ") + "D2:0.5 " * 7); D.H[b] = "." * 16
        if i == 7: put_fill(D, b, "small")
        if last: put_fill(D, b, "build")
    elif n == "時計の針":
        vgroove(D, b, "twostep", ghosts=0.35, seed=b)
        if i == 0: crash(D, b)
        if i in (7, 15): put_fill(D, b, "tomtrip")
    elif n.startswith("消したい言葉"):
        if last:
            D.set(b, "X.....X...X....." if not n.endswith("2") else "X..X..X.X.......", "X.....X...X....." if not n.endswith("2") else "X..X..X.X.......", "." * 16)
            D.cym(b, "C2:1.5! G2:1! C2:1.5!" if not n.endswith("2") else "C2:0.75! G2:0.75! C2:2.5!")
        else:
            vgroove(D, b, "halfdrive" if i < 4 else "four16", ghosts=0.2, seed=b)
            if i == L - 2: put_fill(D, b, "build")
    elif n in ("それでも待ってる", "待つのがこわい", "明日会おう"):
        name = "disco" if n == "それでも待ってる" else ("four16" if (n == "待つのがこわい") else ("disco" if i < 16 else "punk"))   # J-POP は4つ打ちで跳ねる（バンド版の8ビートと分ける）
        vgroove(D, b, name, ghosts=0.3, seed=b, h="X.x.X.x.X.x.X.xO" if i % 4 == 3 else None)
        if i % 8 == 0: crash(D, b, "C2" if i % 16 == 0 else "G2")
        if i % 8 == 7 and not last: put_fill(D, b, "snare16" if i % 16 == 7 else "tomtrip")
        if last and n != "明日会おう": put_fill(D, b, "tomdown")
    elif n == "画面を見る":
        vgroove(D, b, "shuffle", ghosts=0.35, seed=b)
        if i == 0: crash(D, b)
        if last: put_fill(D, b, "snare16")
    elif n == "ピアノソロ":
        vgroove(D, b, "half" if i < 4 else "boombap", ghosts=0.3, seed=b)
        if i < 4: D.cym(b, "E2:1 E2:1 E2:1 E2:1"); D.H[b] = "." * 16
        if i == 4: crash(D, b)
        if last: put_fill(D, b, "tomdown")
    elif n == "眠れない夜":
        if i == 15: D.set(b, "X.......X.......", "........x.x.xxxx", "." * 16)
    elif n == "それでも":
        if i >= 6: D.set(b, "X.......X.......", "." * 16, "x.x.x.x.x.x.x.x." if i < 7 else "x.x.x.x.........")
    elif n == "胸の音が止まる":
        if i < 4:
            vgroove(D, b, "disco", ghosts=0.25, seed=b)
            if i == 0: crash(D, b)
            if i == 3: put_fill(D, b, "tomdown")
        elif i == 4: D.set(b, "X" + "." * 15, "X" + "." * 15, "." * 16); crash(D, b, "C2", 8)
D.C.ev = [(st, max(L_, 8.0), x) for st, L_, x in D.C.ev]

for name in ("消したい言葉", "消したい言葉2"): SIL.add(sc(name)[-1], 3, 4)
SIL.add(sc("それでも")[-1], 3, 4)
SIL.apply()
S.keep_drums = {sc("消したい言葉")[-1], sc("消したい言葉2")[-1]}

S.fade_out = 0
S.desc = ("仮: 既読メトロノームをピアノとバンドの J-POP に編曲し直した版。C#短調・164（サビは E、最後のサビは F）。旋律と歌詞はもとのまま。"
          "ピアノだけがサビの形をそっと弾いて始まり、胸の音が1回、バンドとピアノのリフへ。ピアノの左手の8分・右手の和音・分散和音を場面で弾き分ける。"
          "もとのピアノの間はピアノソロ。Cメロはピアノと歌だけ。最後はピアノだけがフックを弾き、胸の音が止まる。自作")
teto(S, LY, None, transpose=(-3 if VOCAL else 0), vocal_level=0.68, settings={"legato": 0.03, "glide": 1.3, "gainSmooth": 0.07, "consonant": 2.0},
     special={"明日会おう": 0.55, "眠れない夜": -0.5, "それでも": -0.35, "既読": 0.0})
# ---- 調声（この曲用。2026-12-05 人間「ボカロ曲作る時必ず調声するようにして」）。声は1種類（クリア）で通す ----
#   A（既読・時計の針）: つぶやくように。句の頭だけ少し強く、句の終わりの短い音は弱く、のばす音はゆらす。
#   B（消したい言葉）: 上がる音をしゃくり、最後の短い音（「よ」「ね」）ははっきり置いて、キメで息を止める。
#   サビ: 「それでもまつ」の連打は2つめを弱く、オクターブ上へ跳ぶ所はしゃくって強く、のばしはゆらす。
#   Cメロ・それでも: ささやくようにやわらかく（短い音は弱く、のばす音は長くゆらす）
if VOCAL:
    from vt3x_lib import load, save, remark
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k_ = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]; rep = x["prev"] is not None and x["midi"] == x["prev"]
        if k_ == "verse":
            if x["head"]: mk += "!"
            elif x["tail"] and L_ < 1: mk += "?"
            if L_ >= 1.5: mk += "~"
        elif k_ == "pre":
            if up and x["midi"] >= x["prev"] + 2: mk += "/"
            if x["tail"] and L_ <= 0.5: mk += "!"
            if L_ >= 1.5: mk += "~"
        elif k_ == "chorus":
            if up and x["midi"] >= x["prev"] + 5: mk += "!/"
            elif x["head"]: mk += "!"
            elif rep and L_ <= 0.5: mk += "?"
            if L_ >= 1.5: mk += "~"
        elif k_ in ("bridge", "break"):
            mk += "?" if L_ < 1 else "~"
            if up and x["midi"] >= x["prev"] + 4: mk += "/"
        return mk
    remark(_sys.argv[1], S, tune)
    js = load(_sys.argv[1])
    _nj = load("/mnt/user-data/outputs/vbq/u15-02-0302a-v4vo.json")["vocals"][0]   # 人間が「めちゃくちゃ好き」と言った眠れない辞書の声の設定を出発点に
    if _os.environ.get("VSET", "copy") == "copy":
        for _k, _v in _nj.items():
            if _k not in ("notes", "dynamics", "vibratoMap"): js["vocals"][0][_k] = _v
        js["vocals"][0].update({"legato": 0.03, "consonant": 2.0, "auto": 0.8, "humanPitch": 0.75, "glideFloor": 0.06, "vibrato": 32})
    for p_ in js["parts"]:                      # 歌の版: 伴奏は 0.9 倍（人間の決まり）。言葉の聞こえる 2.4kHz をギターで少しあける
        if p_["role"].startswith(("Lギター", "Rギター", "ピアノ（右手の和音", "ピアノ（右手）")): p_.setdefault("fx", []).append({"type": "eq", "low": 0, "mid": -3, "midHz": 2400, "high": 0})
        p_["volume"] = round(p_.get("volume", 0.1) * 0.9, 4)
    save(_sys.argv[1], js)
# ミックスダウン（v1 のサビ1 32+16）: ピアノ -27.6・ドラム -18.2・ベース -22.1・歪み -25.2・クリーン -29.7 dB。主役のピアノがドラムより 9dB 小さい
#   → ピアノ（右手の和音・左手・うた）+5、ドラム -2、ベース +1.3
MIX1 = {"ピアノ": 5.0, "キック": -2.0, "スネア": -2.0, "ハイハット": -2.0, "タム": -2.0, "シンバル": -2.0, "ベース": 1.3}
if VOCAL and _os.environ.get("REF") == "dk":   # 歌の版（参考の音をドラムとベースに使う v3vo）の測定（サビ2 80+16）: ベース − ドラム -6.3・和音の低中域 +11.7 → ベース +3、ギター・ピアノ -2
    for _k, _v in (("ベース", 3.0), ("ギター", -2.0), ("ピアノ", -2.0)): MIX1[_k] = MIX1.get(_k, 0) + _v
MIXDB = {k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)}
from vt3x_lib import load as _ld, save as _sv, scene_gain as _sg
js = _ld(_sys.argv[1])
for st in (GC, GL): st.velocity(js)
for p_ in js["parts"]:
    for k_, v_ in list(MIX1.items()) + list(MIXDB.items()):
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").replace("g:", "").replace(".", "").strip()]
if _os.environ.get("REF") == "dk":   # ドラムとベースだけ参考の音（ほかは書いた音のまま）
    _fl = open(_sys.argv[1] + ".flags").read().strip()
    if "--ref-tone" not in _fl: open(_sys.argv[1] + ".flags", "w").write(_fl + " --ref-tone glossy-jrock")
    for p_ in js["parts"]:
        if p_["instrument"] not in ("kick", "snare", "hihat", "tom", "crash", "ride", "bass"): p_["keepTone"] = True
_sv(_sys.argv[1], js)
_sg(_sys.argv[1], S, {"ピアノだけ": 2.0, "それでも待ってる": 1.1, "待つのがこわい": 1.1, "眠れない夜": 1.2, "明日会おう": 1.2})   # v2: 最後のサビがサビ2より 2.2dB 小さかった
