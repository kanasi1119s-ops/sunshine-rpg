# vb25 01r「既読メトロノーム」ギターバンド編曲（2026-12-09 人間「既読メトロノームを編曲してください」→ ギターバンド（光の川の音）・旋律と歌詞は残す・BGM だけ）
# 旋律と和音の骨（A・B・サビ・Cメロ・最後のサビ）は vb25_01_metronome.py のまま。伴奏・楽器・前奏・間奏・ソロ・終わり方は一から書いた。
# 前の版とちがう所:
#   - テクノポップ（シンセ・ピアノ・ストリングス）→ ギターバンド。音は「光の川をさかのぼる」の作り（人間「光の川のギターサウンドめちゃくちゃ良かった」）:
#     クリーンは crystal でコーラスなし、左右の歪みは overdrive（うすく）、アコギ、5弦の指弾きのベース、ドラムは crocell-punch
#   - 調は書き出しで下げない（C#短調・サビ E・最後のサビ F）。BGM だけなので、ギターの鳴りやすい高さのまま
#   - 旋律（歌の線）は、リードのギター（うすい歪み・のばす音は少しゆらさない）。2番の前半はクリーンのギターの単音が受け取る。Cメロはクリーンのアルペジオの上で、やわらかく
#   - この曲だけの音（前の版から残す物語の芯）: 胸の音（木のメトロノーム）。前の版は前奏で速くなっていったが、この版は
#     「既読」がついた瞬間に1回だけ鳴って止まり、Bメロの終わり（息を止める所）で速くなり、最後は1つずつ間があいて止まる
#   - 前奏: クリーンのギターだけのアルペジオ → 2音の「通知」をギターの和音で2回 → バンド。間奏はリードのギターの短い句、ピアノの間はギターソロ
#   - 使わない: クラップ・オーケストラの楽器・フルート・オカリナ・コーラスをかけたクリーン・ブリッジミュートの刻みで始めること
# v6・v11vo（2026-12-10 人間「ドラムちょっとだけインパクト強い音のタイプに変えよう。メロディ静かだけど、もっと音足してジャンジャン行って良い。キーボード足そう」）:
#   - ドラム: crocell-punch → naked-punch-stack（Naked Drums の乾いたパンチに、14x8 アルミのスネアを重ねて当たりを強く。キックも胴が太い）
#   - ギター: まばらだった所（A の前半・2番の前半の分散和音・画面を見る・サビ1の左右）を、8分のかき鳴らしで埋めて「ジャンジャン」進める
#   - キーボードを足した: エレピ（温かい鈴の輪郭。右手の和音を8分で押す・左手のオクターブ。J-POP版のピアノと分けるためエレピ）と、ロックのオルガン（回るスピーカー。B とサビで和音をのばして厚みを出す）
# 物語（もとのまま）: 夜中に勇気を出して送ったメッセージに「既読」がついたのに、返事が来ない。胸の音がメトロノームのように速くなる。最後に「ごめん、寝てた。明日会おう」。
from vb25_lib import *
import gtr2_lib as G2
from vp25_lib import rock_gtr_spec, rock_bass_spec, chord_pcs as _cpcs, parse_chord as _pch
import os as _os, sys as _sys, re as _re, random as _r

S = Song("01", "metronome-band", "既読メトロノーム（仮）バンド版", "Read Receipt Metronome (Band)", 164, 4, "C#", "minor", "ギターバンド（BGM・編曲し直し）")
S.kit = _os.environ.get("KIT", "naked-punch-stack"); S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.1"
S.keep_vocal_notes = True; S.no_depth = True
K = S.key; KE = Key("E", "major"); KF = Key("F", "major")

VER = ["C#m", "A", "B", "G#m7", "C#m", "A", "F#m7", "G#7"]
PRE = ["A", "B", "G#m7", "C#m", "F#m7", "G#7", "A", "B"]
CHO = ["A", "B", "G#m7", "C#m", "F#m7", "B", "E", "E/G#", "A", "B", "G#m7", "C#m7", "F#m7", "Am6", "E/G#", "B"]
CHO_F = ["Bb", "C", "Am7", "Dm", "Gm7", "C", "F", "F/A", "Bb", "C", "Am7", "Dm7", "Gm7", "Bbm6", "F/A", "C"]
CMELO = ["A", "G#m7", "F#m7", "E", "A", "B", "C#m", "C#m/B", "A", "G#m7", "F#m7", "E/G#", "A", "B", "Csus4", "C"]
INTRO = ["C#m", "C#m", "A", "B", "C#m", "A", "B", "G#7"]                          # 新しく書いた
INTER = ["A", "B", "C#m", "C#m", "F#m7", "G#m7", "A", "B"]                        # 間奏（新しく書いた）
SOLO_CH = ["A", "B", "G#m7", "C#m", "F#m7", "G#7", "A", "B"]
OUT = ["Bb", "C", "Am7", "Dm7", "Bb", "C", "F", "F"]

SCN = [("送信", "intro", INTRO[:4]), ("通知", "intro", INTRO[4:]), ("既読", "verse", VER * 2), ("消したい言葉", "pre", PRE), ("それでも待ってる", "chorus", CHO),
       ("画面を見る", "interlude", INTER), ("時計の針", "verse", VER * 2), ("消したい言葉2", "pre", PRE), ("待つのがこわい", "chorus", CHO),
       ("ギターソロ", "solo", SOLO_CH), ("眠れない夜", "bridge", CMELO), ("それでも", "break", CHO[:8]), ("明日会おう", "chorus", CHO_F * 2),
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
GSOLO = ["R:0.5 3':0.5 5':1 4':0.5 3':0.5 2':1", "R:0.5 2':0.5 4':1 3':0.5 2':0.5 1':1", "R:0.5 1':0.5 3':0.5 5':0.5 1'':1.5 7':0.5", "6':1 5':0.5 3':0.5 5':2",
         "R:0.5 6':0.5 5':0.5 3':0.5 4':1 3':1", "R:0.5 #7:0.5 2':0.5 4':0.5 3':1 2':1", "1':0.5 3':0.5 5':0.5 1'':0.5 7':1.5 6':0.5", "7':4"]

# ================= 楽器（光の川の作り）=================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k not in ("guitarTone", "fx")}, "amp": "overdrive", "chorus": 0, "sustain": 3.0, "release": 0.9, "fx": [HP(150)]}
CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.25, "humanPitch": 0, "sustain": 1.8, "release": 0.5, "fx": [HP(110)]}
AGS = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.4, "bright": -0.4, "reverb": 0.16, "fx": [HP(90), LP(7000)]}
GL = G2.Strummer([S.track(f"Lギター（うすい歪み）{i + 1}弦め", "distGuitar", **GSP(0.06, -0.65)) for i in range(6)], S, 1011)
GR = G2.Strummer([S.track(f"Rギター（うすい歪み）{i + 1}弦め", "distGuitar", **GSP(0.057, 0.65)) for i in range(6)], S, 1012)
for _st in (GL, GR): _st.gap = 0.0
GC = G2.Strummer([S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.075, 0.3)) for i in range(6)], S, 1013)
GCI = G2.Strummer([S.track(f"前奏のクリーンギター{i + 1}弦め", "guitar", **CSP(0.075, 0.15)) for i in range(6)], S, 1015)   # 前奏だけ（場面の大きさは 2 倍までなので、別のパートで大きく）
GA = G2.Strummer([S.track(f"アコギ{i + 1}弦め", "guitar", **AGS(0.09, -0.3)) for i in range(6)], S, 1014); GA.gap = 0.01
LEAD = S.track("ギター（うた・ソロ）", "distGuitar", **{**{k: v_ for k, v_ in rock_gtr_spec(0.075, 0.05).items() if k not in ("guitarTone", "fx")},
               "amp": "overdrive", "chorus": 0, "sustain": 3.0, "release": 0.9,
               "fx": [HP(160), {"type": "compressor", "threshold": -20, "ratio": 3, "attack": 0.003, "release": 0.12}, {"type": "pingpong", "beats": 0.75, "mix": 0.14, "feedback": 0.28}, LP(6500)]})
CLN = S.track("クリーンのギターの単音（うたを受け取る）", "guitar", **{**CSP(0.1, -0.15), "sustain": 1.2, "fx": [HP(200), {"type": "pingpong", "beats": 0.75, "mix": 0.16, "feedback": 0.25}]})
BASS = S.track("5弦の指弾きのベース", "bass", **{**rock_bass_spec(0.2), "amp": "bassSplit", "ampDrive": 0.3})
TICK = S.track("胸の音（木のメトロノーム）", "pad", patch="surgeWoody", volume=0.1, pan=0.3, reverb=0.25, sustain=0.5, fx=[HP(300), {"type": "pingpong", "beats": 0.75, "mix": 0.14, "feedback": 0.22}])
CYR = S.track("FX: シンバルの逆回し", "pad", patch="cymbalFx", volume=0.045, pan=0.0)
KPF = [{"type": "eq", "low": -3, "mid": -4.5, "midHz": 300, "high": 0}, HP(150), LP(6000)]
PKR = [S.track(f"キーボード（エレピの右手の和音{i + 1}）", "keys", volume=0.07, amp="vintageKeys", pan=(-0.25, 0.05, 0.3)[i], reverb=0.16, fx=KPF) for i in range(3)]
PKL = S.track("キーボード（エレピの左手）", "keys", volume=0.07, amp="vintageKeys", pan=-0.1, reverb=0.14, fx=[{"type": "eq", "low": -2, "mid": -2, "midHz": 250, "high": 0}, HP(70)])
PKH = S.track("キーボード（エレピの高い飾り）", "keys", volume=0.06, amp="vintageKeys", pan=0.35, reverb=0.22, fx=KPF)
ORG = [S.track(f"キーボード（オルガン{i + 1}）", "drawbarOrgan", volume=0.035, pan=(-0.45, 0.0, 0.45)[i], reverb=0.25, sustain=2.0, amp="leslie", fx=[HP(250), {"type": "eq", "low": 0, "mid": -3, "midHz": 350, "high": 0}, LP(4500)]) for i in range(3)]
D = S.drumkit()
SIL = Silence(S)

def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def shape_lo(c): return G2.low_shape(c, with_third=True)
def shape_open(c): return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def lr(b, pl, pr, feel=8):
    a = simple(c0(b))
    if pl: GL.bar(b, pl, shape_lo(a), feel=feel)
    if pr:
        TRI[0] = G2.triad(a, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))); GR.bar(b, pr, TRI[0], feel=feel)
def clean(b, pat, feel=8): GC.bar(b, pat, shape_open(simple(c0(b))), feel=feel)
def carp(b, pat): GC.arp(b, pat, shape_open(simple(c0(b))))
def acou(b, pat, feel=8): GA.bar(b, pat, shape_open(simple(c0(b))), feel=feel)
def ticks(note, per_beat, beats=4):
    step = 1 / per_beat
    return " ".join(f"{note}:{step:g}" for _ in range(int(round(beats * per_beat))))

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

# ================= 旋律を置く（BGM だけ。歌の版では歌をなぞるギターは入れない＝人間の決まり）=================
for name in (("既読", "時計の針") if not VOCAL else ()):
    for i, b in enumerate(sc(name)):
        line = K.mel(VERSE[i], oct=4)
        if line.strip() == "R:4": continue
        (CLN if (name == "時計の針" and i < 8) else LEAD).bar(b, line)
if not VOCAL:
    for name in ("消したい言葉", "消したい言葉2"):
        for i, b in enumerate(sc(name)): LEAD.bar(b, K.mel(BM[i], oct=4))
    for name in ("それでも待ってる", "待つのがこわい"):
        for i, b in enumerate(sc(name)): LEAD.bar(b, KE.mel(CH[i], oct=4))
    for i, b in enumerate(sc("眠れない夜")):
        if i >= 2 and CM[i] != "R:4": LEAD.bar(b, K.mel(CM[i], oct=4) if i < 8 else KE.mel(CM[i], oct=3))
    for i, b in enumerate(sc("それでも")): CLN.bar(b, KE.mel(CH[i], oct=4))       # 和音を消して、クリーンの単音だけで
    for i, b in enumerate(sc("明日会おう")): LEAD.bar(b, KF.mel((CH + CH_END)[i], oct=4))

for i, b in enumerate(sc("通知")): LEAD.bar(b, K.mel(GHOOK[i % 4], oct=4))
for i, b in enumerate(sc("画面を見る")): LEAD.bar(b, K.mel(GHOOK[i % 4], oct=4) if i < 4 else K.mel(GHOOK[(i + 2) % 4], oct=4))
for i, b in enumerate(sc("ギターソロ")): LEAD.bar(b, K.mel(GSOLO[i], oct=4))

# 歌の版の点数（2026-12-09）: 7.24（v6vo）→ 参考の音 7.27・ギターだけ外す 7.20・声の設定を前の版の形に 7.20・答えのギター 7.26。
#   伴奏だけを3半音下げても 7.50（下げない BGM は 7.60）、ステムで歌を ±3dB しても ±0.05 しか変わらない → 何回直しても変わらないので、答えのギターの版で完成（人間の決まり）
# 歌の版: 歌が2拍以上休む小節の後半に、リードのギターが短く答える（歌はなぞらない。和音の音で3つ）
ANSW = [(2, 1, 0), (0, 2, 1), (1, 2, 3), (3, 1, 0)]
def answer(b, k, lo="E4", hi="E5"):
    tt = tones(c0(b), lo, hi)
    if len(tt) < 2: return
    sh = [tt[min(q, len(tt) - 1)] for q in ANSW[k % 4]]
    LEAD.bar(b, f"R:2 {nm(sh[0])}:0.5 {nm(sh[1])}:0.5 {nm(sh[2])}:1")
if VOCAL:
    for name, lines in (("既読", VERSE), ("時計の針", VERSE), ("それでも待ってる", CH), ("待つのがこわい", CH)):
        for i, b in enumerate(sc(name)):
            ln = lines[i].split()
            if ln[-1] in ("R:2", "R:4") or lines[i] == "R:4": answer(b, i)

# ================= ギター（場面ごとに弾き方を変える）=================
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "送信":                                                                # クリーンだけのアルペジオ（夜中の部屋）
        GCI.arp(b, "0-2-3-5-4-3-2-3-" if i % 2 == 0 else "0-3-4-5-2-4-3-5-", shape_open(simple(c0(b))))
        if i == 3: GR.bar(b, "D-------D-------", G2.triad(simple(c0(b)), None, top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))))   # 「通知」の2音
    elif n == "通知":
        clean(b, "D-u-D-U-D-u-D-U-"); lr(b, "D---------------" if i % 2 == 0 else "D-------D-------", "D-------D---D---")
    elif n in ("既読", "時計の針"):
        two = n == "時計の針"
        if not two:
            if i < 8 and VOCAL: clean(b, "D-------D---D-U-" if i % 2 == 0 else "D-----U-D-U-----")   # v14vo: 歌の版の Aメロ前半は、歌の言葉が聞こえるよう少しあける
            elif i < 8: clean(b, "D---D-U-D---D-U-" if i % 2 == 0 else "D---D-U-D-U-D-U-"); acou(b, "D---D-U---U-D-U-")   # v6: 8分で進める
            else: acou(b, "D-U-D-U-D-U-D-U-"); clean(b, "D-U-D---D-U-D-U-"); lr(b, None, "D-------D-------")
        else:
            if i < 8 and VOCAL: clean(b, "D---D-U-D---D-U-" if i % 2 == 0 else "D-----U-D-U-D---")
            elif i < 8: clean(b, "D-U-D-U-D-U-D-U-" if i % 2 == 0 else "D-U-D---D-U-D-U-"); lr(b, "D---------------" if i % 4 == 0 else None, None)   # v6: 2番の前半もかき鳴らす
            else: acou(b, "D-U-D-U-D-U-D-U-"); lr(b, "D-------D-------", "D-------D-------"); clean(b, "D-U-D-U-D-U-D-U-")
    elif n.startswith("消したい言葉"):
        two = n.endswith("2")
        if not last:
            lr(b, "D---------------", "D---------------" if i < 4 else "D-------D-------")
            clean(b, "D-U-D-U-D-U-D-U-" if (two or i >= 4) else "D-------D---D-U-")
        else:                                                                       # 息を止めるように切る（全員のキメ）
            kime = "D-----D---D....." if not two else "D--U--D-D......."
            lr(b, kime, kime, feel=16); clean(b, kime, feel=16)
    elif n in ("それでも待ってる", "待つのがこわい") or (n == "明日会おう"):
        big = n != "それでも待ってる"
        clean(b, "D-U-D-U-D-U-D-U-" if i % 2 == 0 else "D-U-D---D-U-D-U-")
        lr(b, "D---D---D---D-U-" if i % 2 == 0 else "D---D-U-D---D---", "D-------D-------" if (big or i % 2 == 0) else "D---D-------D---")   # v6: 左右も4分・8分で押す
        acou(b, "D-U-D-U-D-U-D-U-")
    elif n == "画面を見る":
        clean(b, "D-U-D-U-D-U-D-U-"); lr(b, "D---D---D---D---", "D-------D-------")
    elif n == "ギターソロ":
        clean(b, "D-U-D-U-D-U-D-U-" if i >= 4 else "D-----U-D-U-D-U-"); lr(b, "D---------------", "D-------D-------" if i >= 4 else None)
    elif n == "眠れない夜":
        carp(b, "0---2---4---3---" if i < 8 else "0-2-4-3-5-3-4-2-")
    elif n == "それでも":
        carp(b, "0-----3-----5---" if i % 2 == 0 else "0---------------")
    elif n == "胸の音が止まる":
        if i < 4: clean(b, "D-U-D-U-D-U-D-U-"); lr(b, "D---------------", "D-------D-------"); acou(b, "D-U-D-U-D-U-D-U-")
        elif i == 4: lr(b, "D---------------", "D---------------"); clean(b, "D---------------")
        elif i == 6: carp(b, "0---2---3---5---")
        elif i == 7: carp(b, "0-------3-------")
for st in (GL, GR, GC, GA, GCI): st.end(min(S.nb, (st.last or 0) + 1))

# ================= キーボード（v6 で足した。エレピの右手の和音・左手・ロックのオルガン）=================
def kchord(b, rhythm, center=66):
    vv = voice(ch_(b), center, 4)
    for j in range(3): PKR[j].bar(b, " ".join(f"{nm(vv[j + 1])}:{x}" if not str(x).startswith("R") else x for x in rhythm))
def organ(b, beats=4, center=62):
    if VOCAL and _os.environ.get("NOORG"): return            # 試し: 歌の版でオルガンを外す
    vv = voice(ch_(b), center, 4)
    for j in range(3): ORG[j].bar(b, f"{nm(vv[j + 1])}:{beats}" + ("" if beats >= 4 else f" R:{4 - beats}"))
PUMP = ([1, 0.5, 1, 0.5, 1], [0.5, 0.5, 0.5, 1, 0.5, 1])
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1; r = low(ch_(b), "C#2")
    if n == "送信":
        if i < 3: kchord(b, ["R:2", 2] if i == 0 else [4], 62)                       # v7: 前奏のアルペジオの下で、エレピがそっと和音をのばす（前奏が小さすぎた）
    elif n == "通知":
        kchord(b, PUMP[i % 2], 68); PKL.bar(b, f"{nm(r)}:1.5 {nm(r + 12)}:1 {nm(r)}:1.5")
    elif n == "既読":
        if i < 8: kchord(b, ["R:1", 1, "R:1", 1], 64) if not VOCAL else None
        else: kchord(b, PUMP[i % 2], 66); PKL.bar(b, f"{nm(r)}:2 {nm(r + 12)}:2")
    elif n == "時計の針":
        kchord(b, [0.5] * 8 if i % 2 == 0 else [1, 0.5, 0.5, 1, 1], 66); PKL.bar(b, f"{nm(r)}:1 {nm(r + 12)}:1 {nm(r)}:1 {nm(r + 12)}:1")
        if i >= 8: organ(b)
    elif n.startswith("消したい言葉"):
        if not last:
            organ(b, 4, 60 + min(i, 6))                                                    # 上へ少しずつ寄せて、サビへ押し上げる
            if i >= 4: kchord(b, [1, 1, 1, 1], 67); PKL.bar(b, f"{nm(r)}:4")
        else:
            kchord(b, [1.5, 1, "R:1.5"] if not n.endswith("2") else [0.75, 0.75, 0.5, "R:2"], 68)
    elif n in ("それでも待ってる", "待つのがこわい", "明日会おう"):
        kchord(b, PUMP[i % 2], 69 if n == "明日会おう" else 67); organ(b, 4, 60)
        PKL.bar(b, f"{nm(r)}:1.5 {nm(r + 12)}:1 {nm(r + 7)}:1.5")
    elif n == "画面を見る":
        organ(b); kchord(b, ["R:0.5", 0.5, "R:0.5", 0.5, 2], 65)
        if i % 2 == 1 and not VOCAL: t = tones(ch_(b), "C#6", "C#7"); PKH.bar(b, f"R:2 {nm(t[2 % len(t)])}:0.5 {nm(t[1 % len(t)])}:0.5 {nm(t[0])}:1")
    elif n == "ギターソロ":
        organ(b, 4, 58); kchord(b, [1, 1, 1, 1] if i < 4 else PUMP[i % 2], 64); PKL.bar(b, f"{nm(r)}:4")
    elif n == "眠れない夜":
        if i >= 8: kchord(b, [2, 2], 64); PKL.bar(b, f"{nm(r)}:4")
    elif n == "胸の音が止まる":
        if i < 4: kchord(b, PUMP[i % 2], 69); organ(b, 4, 60); PKL.bar(b, f"{nm(r)}:1.5 {nm(r + 12)}:1 {nm(r + 7)}:1.5")
        elif i == 4: kchord(b, [4], 67); organ(b, 4, 60); PKL.bar(b, f"{nm(r)}:4")

# ================= ベース（1本の線: 根音 → 和音の音 → 次の根音へ、となりの音から近づく）=================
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
    # 2026-12-09: サイダーの新編曲と同じ型（oct8・walk・sync）だと、ベースの形が 54% 同じだった → この曲だけの型にする
    #   d332＝3・3・2 で打つ（胸の音がつまずく）／gallop＝8分＋16分2つの駆け足／fifth＝根音・5度・オクターブで跳ぶ／hold＝のばして最後に近づく
    t = {"long": f"{nm(r)}:4", "hold": f"{nm(r)}:3.5 {nm(a)}:0.5",
         "d332": f"{nm(r)}:0.75 {nm(r)}:0.75 {nm(o)}:0.5 {nm(r)}:0.75 {nm(mid)}:0.75 {nm(a)}:0.5",
         "gallop": f"{nm(r)}:0.5 {nm(r)}:0.25 {nm(r)}:0.25 {nm(o)}:0.5 {nm(r)}:0.25 {nm(r)}:0.25 {nm(mid)}:0.5 {nm(mid)}:0.25 {nm(mid)}:0.25 {nm(a)}:1",
         "fifth": f"{nm(r)}:1 {nm(r + 7)}:0.5 {nm(r)}:0.5 {nm(o)}:1 {nm(a)}:1",
         "rest": f"R:0.5 {nm(r)}:1 {nm(r)}:0.5 R:0.5 {nm(mid)}:1 {nm(a)}:0.5"}[kind]
    BASS.bar(b, t.strip()); pb[0] = a if kind != "long" else r
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1; r = low(ch_(b), "E1")
    if n == "通知": bline(b, "d332" if i % 2 == 0 else "fifth")
    elif n == "既読": bline(b, "hold" if i < 8 else "rest")
    elif n == "時計の針": bline(b, "fifth" if i % 2 == 0 else "rest")
    elif n.startswith("消したい言葉"):
        if not last: bline(b, "long" if i < 4 else "gallop")
        else: BASS.bar(b, f"{nm(r)}:1.5! {nm(r)}:1! {nm(r)}:0.5! R:1" if not n.endswith("2") else f"{nm(r)}:0.75! {nm(r)}:0.75! {nm(r)}:0.5! R:2")
    elif n in ("それでも待ってる", "待つのがこわい", "明日会おう"): bline(b, "d332" if i % 4 != 3 else "gallop")
    elif n == "画面を見る": bline(b, "fifth")
    elif n == "ギターソロ": bline(b, "rest" if i < 4 else "gallop")
    elif n == "眠れない夜": bline(b, "long" if i < 8 else "hold")
    elif n == "それでも": pass                                                       # ベースなし（和音を消した所）
    elif n == "胸の音が止まる":
        if i < 4: bline(b, "d332")
        elif i == 4: BASS.bar(b, f"{nm(r)}:4")

# ================= 胸の音（木のメトロノーム）=================
TICK.bar(sc("既読")[0], "C#5:0.25 R:3.75")                                         # 既読がついた瞬間に1回だけ
for name in ("消したい言葉", "消したい言葉2"):
    bs_ = sc(name)
    TICK.bar(bs_[-3], ticks("C#5", 1)); TICK.bar(bs_[-2], ticks("C#5", 2))           # 息を止める前に、胸の音が速くなる
for i, b in enumerate(sc("眠れない夜")):
    if i < 8: TICK.bar(b, ticks("C#5", 0.5))
for i, b in enumerate(sc("胸の音が止まる")):
    if i >= 4: TICK.bar(b, ["C5:1 C5:1 C5:1 C5:1", "C5:2 C5:2", "C5:4", "C5:0.25 R:3.75"][i - 4])   # 1つずつ間があいて止まる

# ================= ドラム（crocell-punch。場面ごとにシンプルな型を変える）=================
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "送信":
        if i == 3: D.set(b, "X.......X.......", "........X.X.XXXX", "." * 16)
    elif n == "通知":
        vgroove(D, b, "beat8", ghosts=0.2, seed=b, h="X.x.X.x.X.x.X.xO" if i % 4 == 3 else None)
        if i == 0: crash(D, b)
        if last: put_fill(D, b, "tomdown")
    elif n == "既読":
        if i < 8: vgroove(D, b, "half", ghosts=0.15, seed=b, h="x.x.x.x.x.x.x.x.")
        else: vgroove(D, b, "beat8", ghosts=0.25, seed=b); D.cym(b, ("F2:0.5 " if i % 4 == 0 else "D2:0.5 ") + "D2:0.5 " * 7); D.H[b] = "." * 16   # ライドで刻む
        if i == 7: put_fill(D, b, "small")
        if last: put_fill(D, b, "snare16")
    elif n == "時計の針":
        vgroove(D, b, "vrock2", ghosts=0.4, seed=b, h="xxXxxxXxxxXxxxXx")
        if i == 0: crash(D, b)
        if i == 7: put_fill(D, b, "tomtrip")
    elif n.startswith("消したい言葉"):
        if last:
            D.set(b, "X.....X...X....." if not n.endswith("2") else "X..X..X.X.......", "X.....X...X....." if not n.endswith("2") else "X..X..X.X.......", "." * 16)
            D.cym(b, "C2:1.5! G2:1! C2:1.5!" if not n.endswith("2") else "C2:0.75! G2:0.75! C2:2.5!")
        else:
            vgroove(D, b, "four" if i >= 4 else "half", ghosts=0.2, seed=b)
            if i == 0: crash(D, b, "G2")
            if i == L - 2: put_fill(D, b, "build")
    elif n in ("それでも待ってる", "待つのがこわい", "明日会おう"):
        name = "beat8" if n == "それでも待ってる" else ("bigbeat" if (n == "待つのがこわい" and i < 8) else "vrock2")
        vgroove(D, b, name, ghosts=0.3, seed=b, h="X.x.X.x.X.x.X.xO" if i % 4 == 3 else None)
        if i % 8 == 0: crash(D, b, "C2" if i % 16 == 0 else "G2")
        if i % 8 == 7 and not last: put_fill(D, b, "snare16" if i % 16 == 7 else "tomtrip")
        if last and n != "明日会おう": put_fill(D, b, "tomdown")
        if last and n == "明日会おう": put_fill(D, b, "snare16")
    elif n == "画面を見る":
        vgroove(D, b, "break1", ghosts=0.35, seed=b)
        if i == 0: crash(D, b)
        if last: put_fill(D, b, "snare16")
    elif n == "ギターソロ":
        vgroove(D, b, "break2" if i < 4 else "vrock2", ghosts=0.35, seed=b)
        if i in (0, 4): crash(D, b)
        if last: put_fill(D, b, "tomdown")
    elif n == "眠れない夜":
        if i >= 8: vgroove(D, b, "half", ghosts=0.2, seed=b, h="." * 16); D.cym(b, ("C2:1 " if i == 8 else "E2:1 ") + "E2:1 E2:1 E2:1")   # ライドのカップ
        if i == 15: put_fill(D, b, "build")
    elif n == "それでも":
        if i >= 4: D.set(b, "X.......X.......", "." * 16, "x.x.x.x.x.x.x.x." if i < 7 else "x.x.x.x.........")
        if last: D.S[b] = "........XXXXXXXX"
    elif n == "胸の音が止まる":
        if i < 4:
            vgroove(D, b, "vrock2", ghosts=0.25, seed=b)
            if i == 0: crash(D, b)
            if i == 3: put_fill(D, b, "tomdown")
        elif i == 4: D.set(b, "X" + "." * 15, "X" + "." * 15, "." * 16); crash(D, b, "C2", 8)
D.C.ev = [(st, max(L_, 8.0), x) for st, L_, x in D.C.ev]   # シンバルは鳴りを伸ばす（人間の決まり）

# 止め: B の最後の小節（キメのあと）・「それでも」の最後の1拍（完全な無音のあと、最後のサビへ）
for name in ("消したい言葉", "消したい言葉2"):
    b_ = sc(name)[-1]; SIL.add(b_, 3, 4)
SIL.add(sc("それでも")[-1], 3, 4)
SIL.apply()
cym_swell(CYR, sc("明日会おう")[0] - 1, 2, "C4")
S.keep_drums = {sc("消したい言葉")[-1], sc("消したい言葉2")[-1]}

S.fade_out = 0
S.desc = ("仮: 既読メトロノームをギターバンドに編曲し直した BGM（光の川の音）。C#短調・164（サビは E、最後のサビは F）。旋律はもとの歌の線のまま。"
          "クリーンのギターのアルペジオから、「通知」の2音、バンドへ。旋律はリードのギター、2番の前半はクリーンの単音。Bメロの終わりは全員のキメで息を止める。"
          "ピアノの間はギターソロ。最後のサビの前は和音を消してクリーンの単音だけ。最後は胸の音（木のメトロノーム）が1つずつ間をあけて止まる。自作")
S.flags += ""
teto(S, LY, None, transpose=(-3 if (VOCAL or _os.environ.get("TR")) else 0), vocal_level=float(_os.environ.get("VL", "0.68")), settings={"legato": 0.03, "glide": 1.3, "gainSmooth": 0.07, "consonant": 2.0},
     special={"明日会おう": 0.55, "眠れない夜": -0.5, "それでも": -0.35, "既読": 0.0})   # 歌の版は、もとの版と同じく全体を 3 半音下げる（テトの楽な音域 B3〜F#5）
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
        if p_["role"].startswith(("Lギター", "Rギター", "アコギ", "前奏のクリーン", "キーボード")): p_.setdefault("fx", []).append({"type": "eq", "low": 0, "mid": -3, "midHz": 2400, "high": 0})
        p_["volume"] = round(p_.get("volume", 0.1) * 0.9, 4)
    save(_sys.argv[1], js)
REF = _os.environ.get("REF", "")
if REF:
    _fl = open(_sys.argv[1] + ".flags").read().strip()
    if "--ref-tone" not in _fl: open(_sys.argv[1] + ".flags", "w").write(_fl + " --ref-tone glossy-jrock")
    if REF == "dk":   # ドラムとベースだけ参考の音（KFB 版で効いたやり方）
        from vt3x_lib import load as _l2, save as _s2
        _jj = _l2(_sys.argv[1])
        for p_ in _jj["parts"]:
            if p_["instrument"] not in ("kick", "snare", "hihat", "tom", "crash", "ride", "bass"): p_["keepTone"] = True
        _s2(_sys.argv[1], _jj)
    if REF == "g":
        from vt3x_lib import load as _l2, save as _s2
        _jj = _l2(_sys.argv[1])
        for p_ in _jj["parts"]:
            if p_["instrument"] in ("guitar", "distGuitar"): p_["keepTone"] = True
        _s2(_sys.argv[1], _jj)
MIXDB = {k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)}
from vt3x_lib import load as _ld, save as _sv
js = _ld(_sys.argv[1])
for st in (GL, GR, GC, GA, GCI): st.velocity(js)
# ミックスダウン 1回め（v2 のサビ1・最後のサビ）: ドラム -18〜-19・ベース -17・クリーンのかき鳴らし -29・左右の歪み -22〜-24・旋律のギター -13〜-14 dB。
#   旋律のギターがドラムより 5dB 大きく、高い所がとがる（+14〜18dB）・ベースがドラムより大きい（+0.8〜2.3）・クリーンのかき鳴らしが埋もれている
#   → 旋律のギター -4dB と 4kHz より上を -2.5dB、クリーンのかき鳴らし +4dB、ベース -2dB
MIX1 = {"ギター（うた": -4.0, "クリーンのギターの単音": -3.0, "Rギター（クリーン）": 4.0, "5弦": -2.0}
# ミックスダウン（v7 のサビ1 32+16）: ドラム -25.7（naked-punch-stack は crocell より小さく鳴る）・ベース -18.8・歪みの壁 -19.2・クリーン -25.4・キーボードなど -16.6
#   → ドラムを +4dB（人間「インパクト強く」）、ベース -2、左右の歪み・クリーン -1、キーボードは -2.5 で低中域（300Hz）と高域をけずる
MIX1.update({"キック": 5.5, "スネア": 5.5, "ハイハット": 5.0, "タム": 5.5, "シンバル": 5.0, "ライド": 5.0})   # 2回め測定: ドラム -22.2・ベース − ドラム +1.4 → さらに +1.5
MIX1["5弦"] = -4.0
MIX1.update({"Lギター（うすい歪み）": -1.0, "Rギター（うすい歪み）": -1.0, "キーボード": -2.5})
MIX1["Rギター（クリーン）"] = 3.0
MIX1.update({"ギター（うた": -6.0, "Lギター（うすい歪み）": -2.0, "Rギター（うすい歪み）": -2.0, "キーボード": -3.5, "5弦": -4.6})   # 3回めの測定の提案（旋律 -2.4・歪み/クリーン -1・ベース -0.6）を入れた
MIX1["Rギター（クリーン）"] = 2.0
if VOCAL:   # 歌の版の測定（v12vo・サビ2 80+16）: 和音の楽器の低中域がベースより +7.4dB（こもる）→ 左右の歪み・クリーン・キーボード -2、アコギ -3
    for _k, _v in (("Lギター（うすい歪み）", -2.0), ("Rギター（うすい歪み）", -2.0), ("Rギター（クリーン）", -2.0), ("キーボード", -2.0), ("アコギ", -3.0)): MIX1[_k] = MIX1.get(_k, 0) + _v
for p_ in js["parts"]:
    for k_, v_ in MIX1.items():
        if p_["role"].startswith(k_): p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
    if p_["role"].startswith(("ギター（うた", "クリーンのギターの単音")): p_.setdefault("fx", []).append({"type": "eq", "low": 0, "mid": 0, "midHz": 1000, "high": -4.0})   # v7: 旋律のギターの高域がほかより +8dB とがる
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").replace("g:", "").replace(".", "").strip()]
_sv(_sys.argv[1], js)
# v1: 前奏の最初の4秒（クリーンのアルペジオだけ）が本体より -28dB → 前奏の楽器そのものを上げる（仕上げで持ち上げない）
from vt3x_lib import scene_gain as _sg
_sg(_sys.argv[1], S, {"送信": 2.0, "明日会おう": 1.12, "待つのがこわい": 0.96})   # v7: 最後のサビがサビ2より 1.1dB 小さかった
_j7 = _ld(_sys.argv[1]); _c = sc("眠れない夜")
for p_ in _j7["parts"]:                          # v7: 眠れない夜の 15・16 小節め（旋律がのばして休む所）で -3.2dB 下がっていた → 伴奏を少し上げる
    if p_["role"].startswith(("ギター（うた", "クリーンのギターの単音")): continue
    g_ = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
    for b_ in (_c[14], _c[15]): g_[b_] = round(min(2.0, g_[b_] * 1.35), 4)
    p_["barGain"] = g_[:S.nb]
_sv(_sys.argv[1], _j7)
for p_ in js["parts"]: pass
_j = _ld(_sys.argv[1])
for p_ in _j["parts"]:
    if p_["role"].startswith("前奏のクリーンギター"): p_["gainDb"] = round(p_.get("gainDb", 0) + 6.0, 2)   # v4: 場面の大きさは 2 倍（+6dB）で頭打ち。まだ -11.3dB → パートを +6dB
_sv(_sys.argv[1], _j)
