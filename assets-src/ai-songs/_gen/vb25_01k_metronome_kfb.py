# vb25 01k「既読メトロノーム」Kawaii future bass 版（2026-12-10 人間「jpop版とkawaiiフューチャーベース版も作ろう」→ 歌入りとBGMの両方・旋律と歌詞はそのまま）
# 旋律・歌詞・和音の骨は vb25_01_metronome.py のまま。伴奏・音色・ドラム・前奏・間奏・終わり方は一から書いた。
# もとの版は C#短調で書いて書き出しの前に 3半音下げていた。ここでははじめから鳴る高さ（A#短調・サビは C#長調・最後のサビは D長調）で書く。
# この版の芯（7色シグナルの KFB 版とは別のもの）:
#   - スマホの通知音（2音の「ピコン」）と胸の音（木のメトロノーム）。前奏は通知音のあとに胸の音が 4分 → 8分 → 16分 と速くなり、和音がポワンと開く
#   - 「ピアノの間」は、和音と声のチョップが細かく切れてつまずくグリッチのドロップ（落ち着かない胸）
#   - 終わりは、ピロピロピーンの最後の音が残る中で、胸の音が 1つずつ間をあけて止まる
#   - テンポは 164 のまま（半分の速さのドラムで 82 のノリ）
#   - 使わない: クラップ・オーケストラの楽器・フルート・オカリナ。歌の版では、歌をなぞるリードは入れない
# 音色（2026-12-10）: 7色シグナルのKFB版と音色が81%重なっていたので、和音・パッド・ベル・ベース・うたの音色を別のものに替えた（矩形波のプラックだけ残す）
# 物語（もとのまま）: 夜中に送ったメッセージに「既読」がついたのに返事が来ない。胸の音がメトロノームのように速くなる。最後に「ごめん、寝てた。明日会おう」。
from vb25_lib import *
from kp10_lib import grid, chord_tracks, FxBus, low_root
from vocalo_lib import wide9, steps, glitch
import os as _os, sys as _sys

S = Song("01", "metronome-kfb", "既読メトロノーム（仮）KFB版", "Read Receipt Metronome (KFB)", 164, 4, "A#", "minor", "Kawaii future bass（ボカロ・編曲し直し）")
S.kit = "naked"
S.keep_vocal_notes = True
K = Key("A#", "minor"); KE = Key("C#", "major"); KF = Key("D", "major")
T3 = lambda L: [tr_chord(c, -3) for c in L]

VER = T3(["C#m", "A", "B", "G#m7", "C#m", "A", "F#m7", "G#7"])
PRE = T3(["A", "B", "G#m7", "C#m", "F#m7", "G#7", "A", "B"])
CHO = T3(["A", "B", "G#m7", "C#m", "F#m7", "B", "E", "E/G#", "A", "B", "G#m7", "C#m7", "F#m7", "Am6", "E/G#", "B"])
CHO_F = T3(["Bb", "C", "Am7", "Dm", "Gm7", "C", "F", "F/A", "Bb", "C", "Am7", "Dm7", "Gm7", "Bbm6", "F/A", "C"])
CMELO = T3(["A", "G#m7", "F#m7", "E", "A", "B", "C#m", "C#m/B", "A", "G#m7", "F#m7", "E/G#", "A", "B", "Csus4", "C"])
INTRO = T3(["C#m9", "C#m9", "Amaj7", "B6", "C#m9", "Amaj7", "B6", "G#7sus4"])            # 新しく書いた（KFB の甘い和音）
DROP = T3(["Amaj7", "B6", "G#m7", "C#m9", "F#m9", "G#7sus4", "Amaj7", "B6"])             # 歌なしのドロップ（画面を見る）
GLT = T3(["Amaj7", "Amaj7", "G#m7", "C#m9", "F#m9", "F#m9", "G#7sus4", "G#7"])          # グリッチのドロップ（つまずく胸）
OUT = T3(["Bbmaj7", "C6", "Am7", "Dm9", "Bbmaj7", "C6", "Fmaj7", "Fmaj7"])

SCN = [("通知", "intro", INTRO), ("既読", "verse", VER * 2), ("消したい言葉", "pre", PRE), ("それでも待ってる", "chorus", CHO),
       ("画面を見る", "drop", DROP), ("時計の針", "verse", VER * 2), ("消したい言葉2", "pre", PRE), ("待つのがこわい", "chorus", CHO),
       ("つまずく胸", "drop", GLT), ("眠れない夜", "bridge", CMELO), ("それでも", "break", CHO[:8]), ("明日会おう", "chorus", CHO_F * 2),
       ("胸の音が止まる", "outro", OUT)]
for n_, k_, c_ in SCN: S.scene(n_, len(c_), k_, c_)
S.plain_scenes = {n_ for n_, *_ in SCN}
sc = S.sc

# ================= 旋律と歌詞（もとの版のまま）=================
VERSE = ["R:1 3:0.5 3:0.5 2:0.5 1:1 R:0.5",          # 既読の
         "3:1 4:0.5 3:1.5 R:1",                       # しるし
         "R:0.5 2:0.5 4:0.5 5:0.5 5:2",               # 返事は
         "4:1 2:1.5 R:1.5",                           # まだ
         "R:0.5 3:0.5 3:0.5 4:0.5 5:1 3:1",           # 砂時計
         "6:1 5:0.5 3:1.5 R:1",                       # 落ちて
         "R:0.5 4:0.5 3:3",                           # ゆく
         "R:4",
         "R:1 3:0.5 3:0.5 4:0.5 5:1.5",               # 心の
         "6:1 5:0.5 3:1.5 R:1",                       # 音が
         "R:0.5 4:0.5 4:0.5 5:0.5 7:2",               # うるさく
         "5:2 R:2",                                   # て
         "R:0.5 3:0.5 3:0.5 3:0.5 5:2",               # 何度も
         "6:1 5:0.5 3:0.5 3:2",                       # 画面を
         "R:0.5 4:0.5 3:0.5 4:0.5 6:2",               # 見てしま
         "5:1 #7:1 2':2"]
BM = ["3:1 4:0.5 3:0.5 6:1.5 R:0.5", "4:1 5:0.5 4:0.5 7:1.5 R:0.5", "5:1 7:0.5 1':0.5 2':1 1':1", "1':2 R:1 5:0.5 6:0.5",
      "6:1 1':0.5 6:0.5 3':1.5 R:0.5", "#7:1 2':0.5 #7:0.5 4':1.5 R:0.5", "3':1.5 2':0.5 3':1 4':1", "5':2 R:2"]
CH = ["R:0.5 6:0.25 6:0.25 6:0.5 1':0.5 6:0.5 5:0.5 R:1",          # それでも待ってる
      "R:0.5 5:0.25 5:0.25 5:0.5 7:0.5 5:0.5 4:0.5 R:1",           # それでも待ってる
      "R:0.5 3:0.25 3:0.25 3:0.5 3':1.5 2':0.5 R:0.5",             # 君からの（3回目でオクターブ上へ）
      "1':0.5 7:0.5 6:0.5 5:0.5 6:1.5 R:0.5",                      # 一言を
      "R:0.5 6:0.25 6:0.25 6:0.5 1':0.5 2':0.5 1':0.5 6:1",        # 眠れない夜を
      "R:0.5 5:0.25 5:0.25 5:0.5 7:0.5 1':0.5 2':1 R:0.5",         # 数えてる
      "3':1 2':0.5 1':0.5 2':1.5 1':0.5",                          # この胸の
      "1':2 R:1 5:0.5 6:0.5",                                      # （息つぎ）
      "R:0.5 6:0.25 6:0.25 6:0.5 1':0.5 6:0.5 5:0.5 R:1",
      "R:0.5 5:0.25 5:0.25 5:0.5 7:0.5 5:0.5 4:0.5 R:1",
      "R:0.5 3:0.25 3:0.25 3:0.5 3':1.5 2':0.5 R:0.5",
      "1':1 7:1 6:2",
      "R:0.5 3':0.25 3':0.25 3':0.5 2':0.5 1':0.5 6:0.5 1':1",     # メトロノーム（高い所で同じ音の連打）
      "1':1.5 6:0.5 b6:1 4:1",                                     # 借りてきた短調の和音（Am6）の上で、切なく下がる
      "4:1 3:1 R:1 1:0.5 3:0.5",                                   # 倚音（A → G#）
      "5:3 R:1"]
CM = ["3':4", "2':2 1':2", "1':2 6:2", "5:4", "3':4", "4':2 2':2", "3':3 R:1", "R:4",
      "R:1 6:0.5 1':0.5 3':2", "R:1 5:0.5 7:0.5 2':2", "R:1 4:0.5 6:0.5 1':2", "R:1 3:0.5 5:0.5 1':2",
      "R:0.5 1':0.5 3':0.5 4':0.5 6':2", "R:0.5 2':0.5 4':0.5 5':0.5 7':2", "1'':4", "R:4"]
CH_END = CH[:12] + ["R:0.5 3':0.25 3':0.25 3':0.5 2':0.5 1':0.5 6:0.5 1':1", "2':1 3':1 5':2", "5':2 4':1 3':1", "3':4"]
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

MEL = {}
LY = Lyrics(S)
def put(b, line, words):
    MEL[b] = line
    LY.bar(b, line, words)
for name, words in (("既読", V1), ("時計の針", V2)):
    for i, b in enumerate(sc(name)): put(b, K.mel(VERSE[i], oct=3), words[i])
for name, words in (("消したい言葉", P1), ("消したい言葉2", P2)):
    for i, b in enumerate(sc(name)): put(b, K.mel(BM[i], oct=3), words[i])
for name, words in (("それでも待ってる", C1), ("待つのがこわい", C2)):
    for i, b in enumerate(sc(name)): put(b, KE.mel(CH[i], oct=4), words[i])
for i, b in enumerate(sc("眠れない夜")):
    if i in CMV: put(b, K.mel(CM[i], oct=3) if i < 8 else KE.mel(CM[i], oct=3), CMV[i])
for i, b in enumerate(sc("それでも")): put(b, KE.mel(CH[i], oct=4), C1[i])
for i, b in enumerate(sc("明日会おう")): put(b, KF.mel((CH + CH_END_V)[i], oct=4), (C3 + C4)[i])

# ================= 楽器 =================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
DUCK = 0.32
WP = (-0.5, -0.22, 0.0, 0.22, 0.5)            # 和音の5声: 低い声ほど真ん中、高い声ほど外へ（KFB #94）
POW = [S.track(f"ポワンと開く和音{i + 1}", "lead", patch="kfbMellowChord", volume=0.03, pan=WP[i], reverb=0.2, duck=DUCK, fx=[HP(190), LP(5200)]) for i in range(5)]
SCP = [S.track(f"しゃくって入る和音{i + 1}", "lead", patch="kfbSquareChord", volume=0.03, pan=WP[i] * 1.1, reverb=0.18, duck=DUCK, fx=[HP(200), LP(5600)]) for i in range(5)]
STB = [S.track(f"切る和音{i + 1}", "lead", patch="kfbCrushStab", volume=0.036, pan=(-0.3, 0.0, 0.3)[i], reverb=0.14, duck=0.2, fx=[HP(220), LP(5000)]) for i in range(3)]
PAD = [S.track(f"きらめきのパッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.02, pan=(-0.35, 0.35, 0.0)[i], reverb=0.4, duck=0.25, fx=[HP(250), LP(4400)]) for i in range(3)]
BELL = S.track("ベル（合いの手・対旋律）", "bell", patch="kfbDxBell", volume=0.045, pan=0.32, reverb=0.36, fx=[LP(6500), DL(0.75, 0.16, 0.25)])
MBOX = S.track("オルゴール（眠れない夜）", "bell", patch="kfbToyPiano", volume=0.06, pan=-0.2, reverb=0.4, fx=[LP(6000)])
PLK = S.track("ピロピロ（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.034, pan=-0.28, reverb=0.22, fx=[HP(300), DL(0.75, 0.24, 0.34), LP(5200)])
CHOP = S.track("声のチョップ（フック・合いの手）", "lead", patch="kfbChopAh", volume=0.085, pan=0.14, reverb=0.22, fx=[HP(250), LP(7000), DL(0.5, 0.1, 0.18)])
SIG = S.track("通知の音（パルス波）", "lead", patch="chipPulse12", volume=0.05, pan=-0.35, reverb=0.25, fx=[HP(300), LP(6000)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.075, pan=0.0)
FMB = S.track("FM のベース（中域の輪郭）", "bass", patch="kfbDxFmBass", volume=0.036, pan=0.0, duck=0.15, fx=[HP(60), LP(2400), {"type": "eq", "low": 0, "mid": -1.5, "midHz": 300, "high": 0}])
SLD = S.track("808（すべるベース・ドロップ）", "bass", patch="kfbRubberBass", volume=0.07, pan=0.0)
# BGM の旋律（歌の版では外す）: A・B は丸い矩形波、サビと最後のサビは声のようなリード。1オクターブ上で弾く
LDS = S.track("うた（丸い矩形波）", "lead", patch="kfbOdinSquareLead", volume=0.07, pan=0.0, reverb=0.2, fx=[HP(250), LP(6000), DL(0.75, 0.1, 0.2)])
LDF = S.track("うた（声のような音）", "lead", patch="kfbSineLead", volume=0.075, pan=0.0, reverb=0.2, fx=[HP(250), LP(6200), DL(0.75, 0.1, 0.2)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・落ちる）", 0.05, 0.1, 0.3), FXT("効果音2（きらめき・グリッチ・逆回し）", 0.04, -0.15, 0.32)])
D = S.drumkit()
SIL = Silence(S)



TICK = S.track("胸の音（木のメトロノーム）", "pad", patch="surgeWoody", volume=0.1, pan=0.25, reverb=0.25, sustain=0.5, fx=[HP(300), DL(0.75, 0.14, 0.22)])

def c0(b): return S.chords[b].split("|")[0].split("/")[0]
def pow_(b, pat, lo=63): v = wide9(c0(b), lo, 5); [t.bar(b, grid(pat, lambda i, j=j: v[j])) for j, t in enumerate(POW)]
def scp(b, pat, lo=63):
    v = wide9(c0(b), lo, 5)
    for j, t in enumerate(SCP):
        s = grid(pat, lambda i, j=j: v[j]).split()
        for k_, tok in enumerate(s):
            if not tok.startswith("R"): s[k_] = tok + "/"; break
        t.bar(b, " ".join(s))
def stb(b, pat, center=68): chord_tracks(S, STB, b, pat, center)
def pad(b, center=64): chord_tracks(S, PAD, b, "x---------------", center)
def sub(b, pat="x---------------", octs=()):
    r = low_root(c0(b), 25); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def fmb(b, pat, steps_=None):
    r = low_root(c0(b), 37); st = (steps_ or "0").split(); seq = iter([r + int(x) for x in (st * 16)])
    FMB.bar(b, grid(pat, lambda i: next(seq)))
def tones_of(b, lo, hi): pcs = {v % 12 for v in voice(c0(b), 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]

def pirorin(b, n=8, at=0.0, lo=72, hi=96):
    ts = tones_of(b, lo, hi)[:n]; out = [f"R:{at:g}"] if at else []
    out += [f"{nm(m)}:0.25" for m in ts[:-1]]; out.append(f"{nm(ts[-1])}:{4 - at - 0.25 * (len(ts) - 1):g}"); PLK.bar(b, " ".join(out))
def rests(b):
    """歌が休んでいる拍（小節の中の 0〜4 の区間）"""
    m = MEL.get(b)
    if not m: return [(0.0, 4.0)]
    out, t = [], 0.0
    for x in m.split():
        L = tok_beats(x)
        if x.startswith("R"): out.append((t, t + L))
        t += L
    return out
def bell_answer(b, k, lo=80, hi=92):
    """歌の休み（2拍以上）に、ベルが和音の音で短く答える"""
    r = [x for x in rests(b) if x[1] - x[0] >= 2 - 1e-6]
    if not r: return
    a = r[-1][0]; ts = tones_of(b, lo, hi)
    shapes = [(2, 1, 0), (0, 2, 1), (1, 2, 3), (3, 1, 0)]; sh = [ts[min(q, len(ts) - 1)] for q in shapes[k % 4]]
    BELL.bar(b, (f"R:{a:g} " if a else "") + f"{nm(sh[0])}:0.25 {nm(sh[1])}:0.25 {nm(sh[2])}:0.5" + (f" R:{4 - a - 1:g}" if 4 - a - 1 > 1e-6 else ""))

def chop_line(b, line): CHOP.bar(b, line)
# フック（新しく書いた）: 「きどく」の3音のチョップが、2音の通知音に答える
HOOK = ["1':0.5 1':0.25 R:0.25 5:0.5 R:0.5 b7:0.5 1':0.5 R:1", "b3':0.5 b3':0.25 R:0.25 1':0.5 R:0.5 b7:1 R:1",
        "1':0.5 1':0.25 R:0.25 5:0.5 R:0.5 b7:0.5 1':0.5 3':0.5 R:0.5", "2':0.5 1':0.5 b7:0.5 5:0.5 R:2"]
for l in HOOK: assert abs(total(K.mel(l, oct=4)) - 4) < 1e-6, l
def hook(b, i): CHOP.bar(b, K.mel(HOOK[i % 4], oct=4))
def ping(b, at=0.0): SIG.bar(b, (f"R:{at:g} " if at else "") + "F5:0.25 A#5:0.5" + (f" R:{4 - at - 0.75:g}" if 4 - at - 0.75 > 1e-6 else ""))
def ticks(per_beat, beats=4, note="C#5"):
    st = 1 / per_beat; return " ".join(f"{note}:{st:g}" for _ in range(int(round(beats * per_beat))))

# ================= BGM の旋律（歌の版では入れない）: A・B は丸い矩形波、サビは声のような音（1オクターブ上）、2番の前半は声のチョップ =================
if not VOCAL:
    for name in ("既読", "消したい言葉", "消したい言葉2", "眠れない夜", "それでも"):
        for b in sc(name):
            if b in MEL: (MBOX if name == "眠れない夜" else LDS).bar(b, shift_oct(MEL[b], 1))
    for i, b in enumerate(sc("時計の針")):
        if b in MEL: (CHOP if i < 8 else LDS).bar(b, shift_oct(MEL[b], 1))
    for name in ("それでも待ってる", "待つのがこわい", "明日会おう"):
        for b in sc(name):
            if b in MEL: LDF.bar(b, shift_oct(MEL[b], 1))

# ================= 伴奏 =================
CL3 = "x--.x--.x-x-x---"
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "通知":
        if i == 0: ping(b, 0.0); TICK.bar(b, "R:2 " + ticks(1, 2))
        elif i == 1: TICK.bar(b, ticks(2)); pow_(b, "........x-------")
        elif i == 2: TICK.bar(b, ticks(4)); pow_(b, "x---------------")
        elif i == 3: TICK.bar(b, ticks(4, 2) + " R:2"); pow_(b, "x---x---x-x-xxxx"); FXB.add(b, 0, "riser", 4)
        else:
            hook(b, i); scp(b, CL3); sub(b, "x--x--x---x....."); pad(b)
            if i == 4: FXB.add(b, 0, "impact", 2)
            if i % 2 == 1: ping(b, 3.0) if i != 7 else None
        if i == 0: pad(b)
    elif n in ("既読", "時計の針"):
        two = n == "時計の針"
        sub(b, "x-----x........." if not two else "x.......x--.x...")      # この曲だけのベースの型（7色シグナルの KFB 版と 100% 同じだったので書き直した）
        if two or i >= 8: fmb(b, "x..x....x..x...." if not two else "x.x...x.x.....x.", "0 12 0 7" if not two else "0 0 12 7")
        if i >= 8 or two: pow_(b, "x---------------" if i % 2 == 0 else "........x-------")
        else: pad(b)
        if i % 4 == 3: bell_answer(b, i // 4)
        if i in (7, 15): pirorin(b, 6, at=2.0)
        if i == 0 and not two: TICK.bar(b, "C#5:0.25 R:3.75")             # 既読がついた瞬間に1回だけ
        if last: FXB.add(b, 0, "riser", 4)
    elif n.startswith("消したい言葉"):
        two = n.endswith("2")
        if i < 4: pow_(b, "x---------------" if not two else "x-------x-------"); pad(b)
        elif not last: scp(b, "x-x-x-x-x-x-x-x-" if i < 6 else "xxxxxxxxxxxxxxxx")
        else: scp(b, "x--.x--.x-......")
        sub(b, "x---------------" if not last else "x--.x--.x-......")
        if i == L - 3: TICK.bar(b, ticks(2))
        if i == L - 2: TICK.bar(b, ticks(4))
        if i == 4: FXB.add(b, 0, "riser", 4)
    elif n in ("それでも待ってる", "待つのがこわい"):
        two = n == "待つのがこわい"
        scp(b, CL3 if i % 4 != 3 else "x--.x--.x-..x-x-")
        sub(b, "x--x--x---x-x-x-" if i % 4 != 3 else "x--x--x-x.x.x...", octs=(10,) if two else ())
        fmb(b, ".x..x..x.x..x...", "0 12 7 12")
        if i in (0, 8): pirorin(b, 8, at=2.0)
        if two and i % 4 in (1, 3): bell_answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "画面を見る":
        # 歌なしのドロップ: 和音の刻みが 8分 → 3・3・2 → 16分 → 付点8分、声のチョップのフック、808 のすべるベース、通知音が答える
        pats = ["x-x-x-x-x-x-x-x-", "x--.x--.x-x-x---", "xxxxxxxxxxxxxxxx", "x..x..x..x..x..x"]
        scp(b, pats[i % 4]); hook(b, i)
        r = low_root(c0(b), 25)
        SLD.bar(b, f"{nm(r)}:1 {nm(r)}:0.5 {nm(r + 12)}:0.5 {nm(r)}:2" if i % 2 == 0 else f"{nm(r)}:0.75 {nm(r)}:0.75 {nm(r + 7)}:0.5 {nm(r + 12)}:1>{nm(r)} R:1")
        if i % 2 == 1: ping(b, 3.0)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "つまずく胸":
        # グリッチのドロップ: 和音とチョップが細かく切れてつまずく（胸の音が落ち着かない）。胸の音は 3連で走る
        gp = ["x.x.xxxx....x.x.", "xx..x.xx..x.....", "x.xxx...x.x.xxxx", "x...x...xxxxxxxx"]
        stb(b, gp[i % 4]); sub(b, gp[i % 4].replace("x", "x"))
        CHOP.bar(b, K.mel(["1':0.25 1':0.25 1':0.25 1':0.25 R:1 5:0.25 5:0.25 R:0.5 b7:1", "b3':0.25 b3':0.25 R:0.5 1':0.25 1':0.25 R:0.5 b7:0.5 5:0.5 R:1"][i % 2], oct=4))
        TICK.bar(b, "C#5:0.25 C#5:0.25 C#5:0.5 R:1 C#5:0.25 C#5:0.75 R:1")   # つまずく胸の音
        if i in (1, 3, 5, 7): FXB.add(b, 2, "glitch", 2)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: FXB.add(b, 0, "down", 4)
    elif n == "眠れない夜":
        ts = tones_of(b, 61, 85)
        MBOX.bar(b, " ".join(f"{nm(ts[q % len(ts)])}:0.5" for q in (0, 2, 4, 3, 5, 4, 2, 1))) if (VOCAL or b not in MEL) else None
        pad(b, 62)
        if i >= 8: sub(b)
        if i < 8: TICK.bar(b, ticks(0.5))
        if last: FXB.add(b, 0, "riser", 3)
    elif n == "それでも":
        # 和音を消す: パッドとベルの答えだけ（静けさは音の種類を減らして作る）
        pad(b, 64)
        if i % 2 == 1: bell_answer(b, i)
    elif n == "明日会おう":
        if i < 16:      # 前半: 4つ打ちのカワイイ・ハウス
            scp(b, ".x.x.x.x.x.x.x.x" if i % 4 != 3 else ".x.x.x.x.x.xxxxx", lo=62); sub(b, "x---x---x---x-x-"); fmb(b, ".x.x..x..x.x..x.", "0 12 7")
        else:           # 後半: 半分の速さで、いちばん大きく
            scp(b, CL3 if i % 4 != 3 else "x--.x--.x-..x-x-", lo=62); sub(b, "x--x--x---x-x-x-", octs=(10,)); fmb(b, ".x..x..x.x..x...", "0 12 7 12")
        pad(b, 66)
        if i % 2 == 1: bell_answer(b, i)
        if i in (0, 16): pirorin(b, 8, at=2.0); FXB.add(b, 0, "impact", 2)
        if i == 15: FXB.add(b, 0, "riser", 4)
    elif n == "胸の音が止まる":
        if i < 4: scp(b, CL3, lo=62); sub(b, "x--x--x---x-x-x-"); pad(b, 64)
        elif i == 4: scp(b, "x---------------", lo=62); sub(b, "x-----------....")
        if i == 5: pirorin(b, 8, at=0.0)
        if i >= 4: TICK.bar(b, ["C5:1 C5:1 C5:1 C5:1", "C5:2 C5:2", "C5:4", "C5:0.25 R:3.75"][i - 4])

# ================= ドラム =================
NO = "." * 16
HALF = [("X.........x.....", "........X.......", "x.x.x.x.x.x.x.x."), ("X.....x...x.....", "........X.......", "x.x.x.xxx.x.x.x."),
        ("X.........X.....", "........X.....o.", "x.x.x.x.x.x.xxx."), ("X.....x.x.......", "........X...X.X.", "x.x.x.x.x.x.....")]
TRAP = ["x.x.x.x.xxx.x.x.", "x.x.x.x.x.x.xxxx", "x.xxx.x.x.x.x.x.", "x.x.x.x.xxxxxxxx"]
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "通知":
        if i == 3: D.set(b, "X...X...X...X...", "........x.x.xxXX", NO)
        if i >= 4:
            kk, ss, hh = HALF[i % 4]; D.set(b, kk, ss, hh)
            if i == 4: crash(D, b, "C2", 8)
            if last: put_fill(D, b, "snare16")
    elif n in ("既読", "時計の針"):
        two = n == "時計の針"
        if not two:
            if i < 8: D.set(b, "X...............", "........x.......", "....x.......x..." if i % 2 else "x...x...x...x...")
            else: D.set(b, "X.........x.....", "........X.......", TRAP[i % 4])
        else:
            D.set(b, "X.......x.x.....", "....X.......X...", "x.xox.x.x.xox.x.")
        if i == 0: crash(D, b, "C2", 8)
        if i in (7, 15): put_fill(D, b, "small")
    elif n.startswith("消したい言葉"):
        if i < 4: D.set(b, "X.......X.......", "........x.......", "x...x...x...x...")
        elif i < 6: D.set(b, "X...X...X...X...", "x...x...x...x...", NO)
        elif not last: D.set(b, "X...X...X...X...", "x.x.x.x.x.x.x.x.", NO)
        else: D.set(b, "X..X..X.........", "X..X..X.........", NO); crash(D, b, "C2", 8)
    elif n in ("それでも待ってる", "待つのがこわい"):
        kk, ss, hh = HALF[i % 4]
        if n == "待つのがこわい" and i >= 8: hh = "x.xox.x.x.xox.x."
        D.set(b, kk, ss, hh)
        if i % 8 == 0: crash(D, b, "C2" if i == 0 else "G2", 8)
        if i % 8 == 7 and not last: put_fill(D, b, "snare16")
        if last: put_fill(D, b, "tomdown")
    elif n == "画面を見る":
        kk = ["X.........X.....", "X.....X...X.....", "X.........X.X...", "X.....X.X......."][i % 4]
        D.set(b, kk, "........X.......", "x.x.x.x.x.x.x.x.")
        if i == 0: crash(D, b, "C2", 8)
        if last: put_fill(D, b, "tomdown")
    elif n == "つまずく胸":
        D.set(b, ["X..X......X.....", "X.....X..X......", "X..X..X.........", "X.....X.X.X.X..."][i % 4], ["........X.......", "........X..X....", "........X.......", "........X.X.XXXX"][i % 4], "x.x.x.x.x.x.x.x." if i % 2 == 0 else NO)
        if i == 0: crash(D, b, "C2", 8)
    elif n == "眠れない夜":
        if i >= 8: D.set(b, "X...............", NO, "..x...x...x...x." if i < 15 else NO)
        if i == 15: D.set(b, "X...............", "........x.x.xxxx", NO)
    elif n == "それでも":
        if i >= 4: D.set(b, "X.......X.......", NO, "x.x.x.x.x.x.x.x." if i < 7 else "x.x.x.x.........")
    elif n == "明日会おう":
        if i < 16:
            D.set(b, "X...X...X...X..." if i % 4 != 3 else "X...X...X...X.X.", "....X.......X..." if i % 8 != 7 else "....X.......XXXX", "..O...O...O...O.")
        else:
            kk, ss, hh = HALF[i % 4]; D.set(b, kk, ss, "x.xox.x.x.xox.x.")
            if i == L - 1: put_fill(D, b, "tomdown")
        if i % 8 == 0: crash(D, b, "C2" if i % 16 == 0 else "G2", 8)
    elif n == "胸の音が止まる":
        if i < 4: kk, ss, hh = HALF[i % 4]; D.set(b, kk, ss, hh)
        if i == 4: D.set(b, "X" + "." * 15, "X" + "." * 15, NO); crash(D, b, "C2", 8)
D.C.ev = [(st, max(L_, 8.0), x) for st, L_, x in D.C.ev]

for name in ("消したい言葉", "消したい言葉2"): SIL.add(sc(name)[-1], 2.5, 4)
SIL.add(sc("それでも")[-1], 3, 4)
SIL.apply()

FXB.write()
S.fade_out = 0
S.desc = ("仮: 既読メトロノームを Kawaii future bass に編曲し直した版。A#短調・164（半分の速さのドラム。サビは C#、最後のサビは D）。旋律と歌詞はもとのまま。"
          "スマホの通知音と胸の音（木のメトロノーム）が 4分→8分→16分と速くなって、和音がポワンと開く。声のチョップのフック、歌なしのドロップ、"
          "ピアノの間はつまずくグリッチのドロップ。最後のサビは前半が4つ打ち、後半が半分の速さ。胸の音が1つずつ間をあけて止まって終わる。自作")
S.no_depth = True
S.flags += " --space hall --space-wet 0.1"
if not VOCAL: S.flags = S.flags.replace("--master -13.5", "--master -14.3")
S.drum_scale = 0.5
teto(S, LY, None, vocal_level=0.66, settings={"legato": 0.03, "glide": 1.3, "gainSmooth": 0.07, "consonant": 2.0},
     special={"明日会おう": 0.55, "眠れない夜": -0.5, "それでも": -0.35, "それでも待ってる": 0.3, "待つのがこわい": 0.35})

# ---- 調声（この曲用。2026-12-05 人間「ボカロ曲作る時必ず調声するようにして」）。声は1種類（クリア）で通す ----
#   A（既読・時計の針）: つぶやくように。句の頭だけ少し強く、句の終わりの短い音は弱く、のばす音だけゆらす。
#   B（消したい言葉）: 上がる音はしゃくり、最後の「よ」「ね」ははっきり置いて、キメで息を止める。
#   サビ: 「それでもまつ」の連打は2つめを弱く、大きく跳ぶ所はしゃくって強く、のばしはゆらす。Cメロ・それでも: ささやくようにやわらかく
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
            if L_ <= 0.5 and x["tail"]: mk += "!"
            if L_ >= 1: mk += "~"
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
    for _k, _v in _nj.items():
        if _k not in ("notes", "dynamics", "vibratoMap"): js["vocals"][0][_k] = _v
    js["vocals"][0].update({"legato": 0.035, "consonant": 2.0, "auto": 0.8, "humanPitch": 0.7, "glideFloor": 0.06, "vibrato": 32})
    for p_ in js["parts"]:                      # 歌の版: 伴奏は 0.9 倍（人間の決まり）。言葉の聞こえる 2.4kHz を和音の楽器で少しあける
        if p_["role"].startswith(("ポワン", "しゃくって", "切る和音", "きらめき", "ベル", "声のチョップ")):
            p_.setdefault("fx", []).append({"type": "eq", "low": 0, "mid": -3, "midHz": 2400, "high": 0})
        p_["volume"] = round(p_.get("volume", 0.1) * 0.9, 4)
    save(_sys.argv[1], js)
# 音量の上げ下げは 7色シグナルの KFB 版（同じ楽器の組み合わせ）で3回測って決めた値から始める（この曲でも測り直す）
# ミックスダウン 2回め（参考の音をドラムとベースだけに使った v4。サビ1・ドロップ）: ドラム -18.7〜-19.4・ベース -25.5〜-29.8・チョップとプラック -20・和音とうた -18〜-25・ベル -26 dB。
#   ベースがまだ小さい（ベース − ドラム = -7〜-10）・和音の低中域がベースより +7〜16dB（こもる）・ベルの高い所がとがる（+13dB）
#   → ベース +3、チョップとプラック -2、和音とうた -3、ベル -4。和音の 350Hz を -3dB けずる（音量でなく帯域で）
MIX2 = {"ポワン": -3.0, "しゃくって": -3.0, "切る和音": -3.0, "きらめき": -3.0, "うた（": -3.0, "声のチョップ": -2.0, "ピロピロ": -2.0, "ベル": -7.0,
        "FM のベース": 3.0, "サブベース": 3.0, "808": 6.0}
# ミックスダウン 3回め（v7・v8vo のサビ1 とドロップ）: サビ1 は目安の中（ベース − ドラム -3.8・低中域 +1.4）。
#   ドロップはベース − ドラム -7.4・和音の低中域がベースより +11.5・ベルの高い所のとがり +12 → 808 をもう +3、ベルを -3（下の BELLFIX）、ドロップの和音（しゃくって入る和音）の 280Hz をもう -2.5dB
GAIN = {"ポワン": 7.0, "しゃくって": 7.0, "切る和音": 6.0, "きらめき": 4.0, "声のチョップ": 7.0, "ピロピロ": 7.0, "うた（": float(_os.environ.get("UTA", "9")), "ベル": 6.0, "オルゴール": 6.0,
        "FM のベース": 5.0, "サブベース": 3.0, "808": 3.0, "通知の音": 3.0, "効果音": 2.0}
# ミックスダウン（v2vo・最後のサビ 128+16）: ベース −22.5・ドラム −15.1 → ベース − ドラム = −7.3dB（目安 −3〜0）→ 歌の版はベース +3dB（v3vo）
MIXDB = {k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "ベース=3" if VOCAL else "").split(",") if "=" in x)}
if True:
    from vt3x_lib import load as _ld, save as _sv
    js = _ld(_sys.argv[1])
    for p_ in js["parts"]:
        for k_, v_ in list(GAIN.items()) + (list(MIX2.items()) if _os.environ.get("REF", "dk") == "dk" else []) + list(MIXDB.items()):
            if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
    if _os.environ.get("REF", "dk"):
        _fl = open(_sys.argv[1] + ".flags").read().strip()
        if "--ref-tone" not in _fl: open(_sys.argv[1] + ".flags", "w").write(_fl + " --ref-tone glossy-jrock")
        if _os.environ.get("REF", "dk") == "dk":   # ドラムとベースだけ参考の音を使い、KFB の音（和音・うた・ベル・チョップ）は書いた EQ と大きさのまま
            for p_ in js["parts"]:
                if p_["instrument"] not in ("kick", "snare", "hihat", "tom", "crash", "ride", "bass", "sub808"): p_["keepTone"] = True
                if p_["role"].startswith(("ポワン", "しゃくって", "切る和音", "きらめき")): p_.setdefault("fx", []).append({"type": "eq", "low": 0, "mid": -3, "midHz": 350, "high": 0})
                if p_["role"].startswith("しゃくって"): p_["fx"].append({"type": "eq", "low": 0, "mid": -2.5, "midHz": 280, "high": 0})
    _sv(_sys.argv[1], js)
    # 場面の大きさ: 前奏の最初の4秒が本体より -11.4dB（ボタンと7つの音だけで小さすぎた）→ 前奏を上げる。サビが A より +0.9dB しか大きくない → サビを上げ、A を少し下げる
    from vt3x_lib import scene_gain as _sg
    _sg(_sys.argv[1], S, {"通知": 1.6, "それでも待ってる": 1.12, "待つのがこわい": 1.18, "既読": 0.92 if VOCAL else 1.0, "時計の針": 0.92 if VOCAL else 1.0, "胸の音が止まる": 0.9})
    # v2: 最後のサビの後半（半分の速さのノリ）で -3.4dB 下がっていた所と、前奏の最初の4秒（-9dB）を上げる。歌のパートは変えない
    _js = _ld(_sys.argv[1]) if "_ld" in dir() else None
    from vt3x_lib import load as _ld2, save as _sv2
    _js = _ld2(_sys.argv[1]); _m0 = sc("明日会おう")[16]; _n0 = sc("通知")[0]
    for _p in _js["parts"]:
        if _p.get("role", "").startswith(("歌", "テト")) or _p.get("vocal"): continue
        _g = list(_p.get("barGain", [1] * S.nb)) + [1] * S.nb
        for _b in range(_m0, _m0 + 16): _g[_b] = round(min(2.0, _g[_b] * 1.3), 4)
        for _b in range(_n0, _n0 + 3): _g[_b] = round(min(2.0, _g[_b] * 1.25), 4)
        _p["barGain"] = _g[:S.nb]
    _sv2(_sys.argv[1], _js)
