# vb25 01k2「既読メトロノーム」Kawaii future bass 版・作り直し（2026-12-10 人間「KFB版再度一から編曲し直して」→「全部まるごと」）
# 旋律・歌詞・和音の骨は vb25_01_metronome.py のまま。前の KFB 版（vb25_01k_metronome_kfb.py）の伴奏・音色・ドラム・形はぜんぶ捨てて、表から作り直した。
# 鳴る高さで書く（A#短調・サビは C#長調・最後のサビは D長調。もとの版の 3半音下）。テンポ 164（ノリは半分の 82）。
# この版の芯「打っては消すメッセージ」:
#   - 打鍵のような短いプラックが Bメロの旋律を打ち、逆回しの音で巻き戻される（送信取り消し）。前奏・Bメロの終わり・ノイズの間に出る
#   - 胸の音は木のメトロノームをやめ、低い「ドクン、ドクン」（心音）。既読で速く、眠れない夜でゆっくり、最後に止まって、返信の着信音（上がる2音）で終わる
#   - サビから始まる: 前奏のすぐあとに、サビの頭を声のチョップで切り刻んだフック
#   - 最後のサビは前半が半分のノリで全開、後半が倍のノリ（ドラムンベース）で朝へ走る
#   - 音色は前の KFB 版・7色シグナルの KFB 版と重ならないもの（広いスーパーソウ・ふくらむスーパーソウ・ガラスのエレピ・打鍵プラック・ワブルのベース・声のようなパッド・星のベル・高い声のチョップ）
#   - 使わない: クラップ・オーケストラの楽器・フルート・オカリナ。歌の版では、歌をなぞるリードは入れない
# 物語（もとのまま）: 夜中に送ったメッセージに「既読」がついたのに返事が来ない。胸の音が速くなる。最後に「ごめん、寝てた。明日会おう」。
from vb25_lib import *
from kp10_lib import grid, chord_tracks, FxBus, low_root
from vocalo_lib import wide9
import os as _os, sys as _sys

S = Song("01", "metronome-kfb2", "既読メトロノーム（仮）KFB版", "Read Receipt Metronome (KFB)", 164, 4, "A#", "minor", "Kawaii future bass（ボカロ・編曲し直し2）")
S.kit = "naked-punch"
S.keep_vocal_notes = True
K = Key("A#", "minor"); KE = Key("C#", "major"); KF = Key("D", "major")
T3 = lambda L: [tr_chord(c, -3) for c in L]

VER = T3(["C#m", "A", "B", "G#m7", "C#m", "A", "F#m7", "G#7"])
PRE = T3(["A", "B", "G#m7", "C#m", "F#m7", "G#7", "A", "B"])
CHO = T3(["A", "B", "G#m7", "C#m", "F#m7", "B", "E", "E/G#", "A", "B", "G#m7", "C#m7", "F#m7", "Am6", "E/G#", "B"])
CHO_F = T3(["Bb", "C", "Am7", "Dm", "Gm7", "C", "F", "F/A", "Bb", "C", "Am7", "Dm7", "Gm7", "Bbm6", "F/A", "C"])
CMELO = T3(["A", "G#m7", "F#m7", "E", "A", "B", "C#m", "C#m/B", "A", "G#m7", "F#m7", "E/G#", "A", "B", "Csus4", "C"])
DRAFT = T3(["Amaj7", "B6", "Amaj7", "G#7sus4"])                                          # 下書き（新しく書いた）
HOOKC = T3(["Amaj7", "B6", "G#m7", "C#m9", "F#m9", "B6", "Emaj7", "G#7sus4"])            # フック（サビの和音を甘く）
DROP = T3(["F#m9", "G#m7", "Amaj7", "B6", "F#m9", "G#m7", "Amaj7", "G#7"])               # 画面を見る（歌なしのドロップ）
NOISE = T3(["C#m9", "C#m9", "Amaj7", "Amaj7", "F#m9", "F#m9", "G#7sus4", "G#7"])         # ノイズの間
REPLY = T3(["Bbmaj7", "C6", "Fmaj7", "Fmaj9"])                                           # 返信（長調で終わる）

SCN = [("下書き", "intro", DRAFT), ("フック", "intro", HOOKC), ("既読", "verse", VER * 2), ("消したい言葉", "pre", PRE), ("それでも待ってる", "chorus", CHO),
       ("画面を見る", "drop", DROP), ("時計の針", "verse", VER * 2), ("消したい言葉2", "pre", PRE), ("待つのがこわい", "chorus", CHO),
       ("ノイズの間", "drop", NOISE), ("眠れない夜", "bridge", CMELO), ("それでも", "break", CHO[:8]), ("明日会おう", "chorus", CHO_F * 2),
       ("返信", "outro", REPLY)]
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


# ================= 楽器（前の KFB 版と別の音色）=================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
WP = (-0.55, -0.25, 0.0, 0.25, 0.55)
SAW = [S.track(f"広い和音（スーパーソウ）{i + 1}", "lead", patch="kfbSupersawWide", volume=0.026, pan=WP[i], reverb=0.2, duck=0.4, fx=[HP(200), LP(6000)]) for i in range(5)]
SWL = [S.track(f"ふくらむ和音{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.02, pan=(-0.4, 0.4, 0.0)[i], reverb=0.3, duck=0.45, fx=[HP(220), LP(5200)]) for i in range(3)]
GEP = [S.track(f"ガラスのエレピ{i + 1}", "keys", patch="kfbDxGlassEp", volume=0.05, pan=(-0.2, 0.05, 0.25)[i], reverb=0.25, fx=[HP(150), LP(6500)]) for i in range(3)]
VOX = [S.track(f"声のようなパッド{i + 1}", "pad", patch="kfbVowelChoir", volume=0.03, pan=(-0.35, 0.35, 0.0)[i], reverb=0.45, fx=[HP(220), LP(5000)]) for i in range(3)]
TYPI = S.track("前奏の打鍵のプラック", "lead", patch="kfbSnapPluck", volume=0.05, pan=-0.12, reverb=0.2, fx=[HP(300), DL(0.5, 0.12, 0.2), LP(7000)])   # v3: 前奏だけ別のパートで大きく（場面の大きさは2倍で頭打ち）
TYP = S.track("打鍵のプラック（打っては消す）", "lead", patch="kfbSnapPluck", volume=0.05, pan=-0.22, reverb=0.18, fx=[HP(300), DL(0.5, 0.12, 0.2), LP(7000)])
ARP = S.track("のこぎり波のプラック（サビの粒）", "lead", patch="kfbOdinSawPluck", volume=0.03, pan=0.3, reverb=0.22, duck=0.3, fx=[HP(350), DL(0.75, 0.2, 0.3), LP(6000)])
STAR = S.track("星のベル（合いの手）", "bell", patch="kfbOdinEtherealBells", volume=0.045, pan=-0.3, reverb=0.4, fx=[LP(6500), DL(0.75, 0.16, 0.25)])
CHOP = S.track("高い声のチョップ（フック）", "lead", patch="kfbMunchkinVox", volume=0.07, pan=0.1, reverb=0.22, fx=[HP(260), LP(7000), DL(0.5, 0.1, 0.18)])
REV = [S.track(f"逆回しの和音（消す）{i + 1}", "pad", patch="kfbReverseSwell", volume=0.03, pan=(-0.3, 0.3)[i], reverb=0.3, fx=[HP(250), LP(5500)]) for i in range(2)]
CHIME = S.track("着信音（返信）", "bell", patch="kfbOdinGlassybell", volume=0.06, pan=0.15, reverb=0.35, fx=[LP(7000)])
HEART = S.track("心音（ドクン）", "bass", patch="kfbSub", volume=0.09, pan=0.0)
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.075, pan=0.0)
MIDB = S.track("中域のベース（ポップ）", "bass", patch="surgeBassPop", volume=0.04, pan=0.0, duck=0.15, fx=[HP(70), LP(2600)])
WOB = S.track("ゆれるベース（ワブル）", "bass", patch="kfbOdinWobbleBass", volume=0.05, pan=0.0, fx=[HP(40), LP(4000)])
# BGM の旋律（歌の版では外す）: A・B はベルのようなプラック、サビは丸いリード、Cメロは星のベル
LDA = S.track("うた（ベルのプラック）", "lead", patch="kfbFmBellPluck", volume=0.07, pan=0.0, reverb=0.2, fx=[HP(250), LP(6500), DL(0.75, 0.1, 0.2)])
LDC = S.track("うた（丸いリード）", "lead", patch="kfbOdinEdmLead", volume=0.065, pan=0.0, reverb=0.2, fx=[HP(250), LP(5800), DL(0.75, 0.1, 0.2)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・落ちる）", 0.05, 0.1, 0.3), FXT("効果音2（逆回し・グリッチ）", 0.04, -0.15, 0.32)])
D = S.drumkit()
SIL = Silence(S)

def c0(b): return S.chords[b].split("|")[0].split("/")[0]
def saw(b, pat, lo=63): v = wide9(c0(b), lo, 5); [t.bar(b, grid(pat, lambda i, j=j: v[j])) for j, t in enumerate(SAW)]
def swl(b, center=66): chord_tracks(S, SWL, b, "x---------------", center)
def gep(b, pat, center=64): chord_tracks(S, GEP, b, pat, center)
def vox(b, center=62): chord_tracks(S, VOX, b, "x---------------", center)
def rev(b, at=0.0, L=2.0, center=66):
    v = sorted(voice(S.chords[b], center, 2))
    for j, t in enumerate(REV): t.bar(b, (f"R:{at:g} " if at else "") + f"{nm(v[j])}:{L:g}" + (f" R:{4 - at - L:g}" if 4 - at - L > 1e-6 else ""))
def sub(b, pat, octs=()): r = low_root(c0(b), 25); SUB.bar(b, grid(pat, lambda i: r + (12 if i in octs else 0)))
def midb(b, pat, steps_="0"):
    r = low_root(c0(b), 37); st = steps_.split(); seq = iter([r + int(x) for x in st * 16]); MIDB.bar(b, grid(pat, lambda i: next(seq)))
def heart(b, pat): HEART.bar(b, pat)
DOKUN = "C#1:0.25 C#1:0.5"                                            # ドクン、ドクン（2つめを長く）
def tones_of(b, lo, hi): pcs = {v % 12 for v in voice(c0(b), 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def rests(b):
    m = MEL.get(b)
    if not m: return [(0.0, 4.0)]
    out, t = [], 0.0
    for x in m.split():
        L = tok_beats(x)
        if x.startswith("R"): out.append((t, t + L))
        t += L
    return out
def star_answer(b, k, lo=80, hi=94):
    r = [x for x in rests(b) if x[1] - x[0] >= 1.5 - 1e-6]
    if not r: return
    a = r[-1][0]; ts = tones_of(b, lo, hi)
    shapes = [(1, 3, 2), (3, 1, 0), (0, 2, 4), (2, 4, 3)]; sh = [ts[min(q, len(ts) - 1)] for q in shapes[k % 4]]
    L = min(1.5, r[-1][1] - a)
    STAR.bar(b, (f"R:{a:g} " if a else "") + f"{nm(sh[0])}:0.25 {nm(sh[1])}:0.25 {nm(sh[2])}:{L - 0.5:g}" + (f" R:{4 - a - L:g}" if 4 - a - L > 1e-6 else ""))
def arp(b, order=(0, 2, 1, 3, 2, 4, 3, 1), lo=75, hi=94):
    ts = tones_of(b, lo, hi); ARP.bar(b, " ".join(f"{nm(ts[q % len(ts)])}:0.5" for q in order))
def typing(b, line, upto=4.0, trk=None):
    """打鍵: 旋律の音を 16分の連打で打つ（4つめごとに指が休む）。upto 拍より後は打たない"""
    out, t, k = [], 0.0, 0
    for tok in line.split():
        L = tok_beats(tok)
        if tok.startswith("R"): out.append(f"R:{min(L, max(0, upto - t)):g}" if t < upto else ""); t += L; continue
        n = int(round(L * 4))
        for q in range(n):
            if t >= upto - 1e-6: break
            out.append(f"R:0.25" if k % 4 == 3 else f"{tok.split(':')[0]}:0.25"); t += 0.25; k += 1
    s = " ".join(x for x in out if x)
    tot = sum(tok_beats(x) for x in s.split())
    if tot < 4 - 1e-6: s += f" R:{4 - tot:g}"
    (trk or TYP).bar(b, s)
# フック（新しく書いた）: サビの頭「それでもまつ」の形を、高い声のチョップで切り刻む（同じ音の連打がつっかえて、跳ねて戻る）
HOOK = ["6:0.25 6:0.25 6:0.25 R:0.25 1':0.5 6:0.25 R:0.25 5:0.5 R:0.5 3':0.5 R:0.5",
        "5:0.25 5:0.25 5:0.25 R:0.25 7:0.5 5:0.25 R:0.25 4:0.5 R:1.5",
        "3:0.25 3:0.25 R:0.5 3':0.75 2':0.25 1':0.5 R:0.5 6:0.5 1':0.5",
        "2':0.5 1':0.25 R:0.25 6:0.5 5:0.5 6:1 R:1"]
for l in HOOK: assert abs(total(KE.mel(l, oct=4)) - 4) < 1e-6, l
def hook(b, i, oc=4): CHOP.bar(b, KE.mel(HOOK[i % 4], oct=oc))

# ================= BGM の旋律（歌の版では入れない）=================
if not VOCAL:
    for name in ("既読", "時計の針", "消したい言葉", "消したい言葉2"):
        for b in sc(name):
            if b in MEL: LDA.bar(b, shift_oct(MEL[b], 1))
    for name in ("それでも待ってる", "待つのがこわい", "明日会おう", "それでも"):
        for b in sc(name):
            if b in MEL: LDC.bar(b, shift_oct(MEL[b], 1))
    for b in sc("眠れない夜"):
        if b in MEL: STAR.bar(b, shift_oct(MEL[b], 1))

# ================= 伴奏 =================
SAWP = ["x-----x---x-x---", "x-----x---x---x-", "x-----x---x-x---", "x-x---x-x-..x.x."]       # 半分のノリの和音（3・2・…で前へつんのめる）
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "下書き":                    # 打っては消す（2回）。消すと逆回しの和音が吸いこむ
        typing(b, K.mel(BM[i], oct=4), upto=4.0 if i % 2 == 0 else 2.0, trk=TYPI); vox(b, 60)   # v3: 前奏が本体より -9.6dB → 声のようなパッドをうすく敷く
        if i % 2 == 1: rev(b, 2.0, 2.0); FXB.add(b, 2, "rev", 2)
        if i == 0: heart(b, "R:3 " + "C#1:0.25 C#1:0.75")
        if i == 3: FXB.add(b, 0, "riser", 4)
    elif n == "フック":                  # サビから始まる: チョップのフック＋広い和音
        hook(b, i); saw(b, SAWP[i % 4]); sub(b, "x-----x---x-----" if i % 4 != 3 else "x-----x---x.x.x."); swl(b)
        if i in (3, 7): arp(b)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: rev(b, 2.0, 2.0); FXB.add(b, 2, "rev", 2)
    elif n in ("既読", "時計の針"):
        two = n == "時計の針"
        if not two:
            if i < 8: gep(b, "x-------....x---" if i % 2 == 0 else "......x-x-------"); heart(b, DOKUN + " R:1 " + DOKUN + " R:1")   # エレピと心音だけ
            else: gep(b, "x--.x---..x.x---"); sub(b, "x...........x---"); heart(b, DOKUN + " R:3.25") if i % 2 == 0 else None
            if i == 0: heart(b, "C#1:0.25 C#1:0.25 C#1:0.25 C#1:0.25 C#1:0.25 C#1:0.75 R:2")   # 既読がついた瞬間、心音が詰まる
            if i == 7: typing(b, K.mel(BM[0], oct=5), upto=3.0)          # v4: 旋律が1小節休む所（-3.5dB 下がっていた）で、打鍵が言葉を打ちかける
        else:
            gep(b, "x--.x--.x---x---" if i % 2 == 0 else "..x.x--.x---..x."); sub(b, "x--x--x-x--x--x-" if i >= 8 else "x--x--x.........")   # 時計: 3つ割り
            midb(b, "x..x..x.x..x....", "0 0 7 12 0") if i >= 8 else None
        if i % 4 == 3: star_answer(b, i // 4)
        if last: FXB.add(b, 0, "riser", 4)
    elif n.startswith("消したい言葉"):
        two = n.endswith("2")
        vox(b, 62 + (2 if two else 0))
        if not last: typing(b, K.mel(BM[i], oct=5), upto=4.0) if (i >= 4 or two) else None
        sub(b, "x---------------" if i < 6 else "x-x-x-x-x-x-x-x-")
        if i == L - 2: rev(b, 0.0, 4.0, 68); FXB.add(b, 0, "riser", 4)
        if last: saw(b, "x--.x--.x-......"); typing(b, K.mel(BM[i], oct=5), upto=2.0)
    elif n in ("それでも待ってる", "待つのがこわい"):
        two = n == "待つのがこわい"
        saw(b, SAWP[i % 4], 63 + (2 if two else 0)); swl(b, 66 + (2 if two else 0))
        sub(b, "x-----x---x-----" if i % 4 != 3 else "x-----x---x.x.x.", octs=(10,) if two else ())
        midb(b, "..x...x..x....x.", "12 7 0 12")
        if two or i >= 8: arp(b, (0, 2, 1, 3, 2, 4, 3, 1) if i % 2 == 0 else (4, 2, 3, 1, 2, 0, 1, 3))
        if i % 4 == 3: star_answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: rev(b, 2.0, 2.0); FXB.add(b, 2, "rev", 2)
    elif n == "画面を見る":             # ワブルのドロップ。チョップが合いの手
        r = low_root(c0(b), 25)
        WOB.bar(b, [f"{nm(r + 12)}:1.5 {nm(r + 12)}:0.5 {nm(r + 12)}:2", f"{nm(r + 12)}:0.75 {nm(r + 12)}:0.75 R:0.5 {nm(r + 19)}:1 {nm(r + 24)}:1",
                    f"{nm(r + 12)}:2 R:0.5 {nm(r + 12)}:0.5 {nm(r + 15)}:1", f"{nm(r + 12)}:0.5 R:0.5 {nm(r + 12)}:0.5 R:0.5 {nm(r + 24)}:0.5 {nm(r + 22)}:0.5 {nm(r + 19)}:1"][i % 4])
        sub(b, "x-----x---x-----"); swl(b, 64)
        if i % 2 == 1: hook(b, i, 5)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ノイズの間":             # チョップがつっかえて止まる → テープが遅くなるように落ちる
        CHOP.bar(b, KE.mel(["6:0.25 6:0.25 6:0.25 6:0.25 R:1 6:0.25 6:0.25 R:1.5", "5:0.25 R:0.25 5:0.25 5:0.25 5:0.25 R:2.75",
                            "3':0.25 3':0.25 R:0.5 3':0.25 R:0.75 1':0.5 R:1.5", "6:0.25 6:0.25 6:0.25 6:0.25 6:0.25 6:0.25 6:0.25 6:0.25 R:2"][i % 4], oct=4))
        saw(b, ["x.x.xx......x...", "x...x.x.........", "xx..x...x.x.....", "x.x.x.x.x.x.x.x."][i % 4], 62)
        sub(b, ["x.x.xx......x...", "x...x.x.........", "xx..x...x.x.....", "x.x.x.x.x.x.x.x."][i % 4])
        if i % 2 == 1: FXB.add(b, 2, "glitch", 2)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if i == 4: typing(b, K.mel(BM[0], oct=5), upto=2.0); rev(b, 2.0, 2.0)
        if last: FXB.add(b, 0, "down", 4)
    elif n == "眠れない夜":             # ドラムなし。声のようなパッドと星のベル。心音がゆっくりに
        vox(b, 60)
        if VOCAL or b not in MEL:
            ts = tones_of(b, 73, 92); STAR.bar(b, " ".join(f"{nm(ts[q % len(ts)])}:{d:g}" for q, d in ((0, 1.5), (2, 0.5), (1, 1), (3, 1))))
        if i < 8 and i % 2 == 0: heart(b, DOKUN + " R:3.25")
        if 8 <= i < 14 and i % 4 == 0: heart(b, DOKUN + " R:3.25")
        if i >= 8: sub(b, "x---------------"); gep(b, "x-------x-------", 62)
        if last: FXB.add(b, 0, "riser", 3)
    elif n == "それでも":               # 旋律とベルだけ（音の種類を減らして静けさを作る）
        if i % 2 == 1: star_answer(b, i)
        if i < 6: vox(b, 64)
    elif n == "明日会おう":
        if i < 16:                       # 前半: 半分のノリで全開
            saw(b, SAWP[i % 4], 65); swl(b, 68); sub(b, "x-----x---x-----" if i % 4 != 3 else "x-----x---x.x.x.", octs=(10,)); midb(b, "..x...x..x....x.", "12 7 0 12")
        else:                            # 後半: 倍のノリ（ドラムンベース）で朝へ走る
            saw(b, "x.......x.......", 65); swl(b, 68); sub(b, "x.........x....." if i % 2 == 0 else "x.........x...x."); midb(b, "x.x...x.x.x...x.", "0 12 7 12 0 7")
            arp(b, (0, 2, 4, 3, 1, 3, 2, 4) if i % 2 == 0 else (4, 3, 1, 2, 0, 2, 3, 1))
        if i % 4 == 3: star_answer(b, i)
        if i in (0, 16): FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i == 15: FXB.add(b, 0, "riser", 4)
    elif n == "返信":                   # 心音が止まり、着信音の2音（上がる）→ 長調の和音
        if i == 0: heart(b, DOKUN + " R:1 C#1:0.25 R:2.5"); swl(b, 66)
        if i == 1: CHIME.bar(b, "R:1 A5:0.5 D6:2.5")
        if i >= 1: gep(b, "x---------------", 66); vox(b, 64)
        if i == 2: ts = tones_of(b, 74, 94); STAR.bar(b, " ".join(f"{nm(ts[q % len(ts)])}:0.5" for q in (0, 1, 2, 3, 4)) + " R:1.5")
        if i == 3: sub(b, "x---------------"); saw(b, "x---------------", 65)

# ================= ドラム =================
NO = "." * 16
HALF = [("X.......x.X.....", "........X.......", "x.x.x.x.x.x.x.x."), ("X..x......X.....", "........X.......", "x.x.x.x.x.xxx.x."),   # 前の KFB 版とキックの形を変えた
        ("X.......X..x....", "........X.......", "x.x.x.x.xxx.x.x."), ("X..x....x.X.x...", "........X...X.X.", "x.x.x.x.x.x.xxxx")]
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "下書き":
        if i == 3: D.set(b, NO, "........x.x.xxxx", NO)
    elif n == "フック":
        kk, ss, hh = HALF[i % 4]; D.set(b, kk, ss, hh)
        if i == 0: crash(D, b, "C2", 8)
        if last: D.set(b, "X.....x.........", "........x.x.....", NO)
    elif n == "既読":
        if i >= 8: D.set(b, "X.........x.....", "........x.......", "x.x.x.x.x.x.x.x." if i % 2 == 0 else "x.x.x.x.x.x.xxx.")
        if i == 15: put_fill(D, b, "small")
    elif n == "時計の針":
        D.set(b, "X..X..X.X..X..X." if i >= 8 else "X..X..X.........", "....X.......X..." if i >= 8 else "........X.......", "x.x.x.x.x.x.x.x.")
        if i in (0, 8): crash(D, b, "G2", 8)
        if i == 15: put_fill(D, b, "small")
    elif n.startswith("消したい言葉"):
        if i < 4: D.set(b, "X.......X.......", "........x.......", "x...x...x...x...")
        elif i < 6: D.set(b, "X...X...X...X...", "x...x...x...x...", NO)
        elif not last: D.set(b, "X...X...X...X...", "x.x.x.x.x.x.x.x." if i == 6 else "xxxxxxxxxxxxxxxx", NO)
        else: D.set(b, "X..X..X.........", "X..X..X.........", NO); crash(D, b, "C2", 8)
    elif n in ("それでも待ってる", "待つのがこわい"):
        kk, ss, hh = HALF[i % 4]
        if n == "待つのがこわい": hh = "x.x.x.x.x.x.xxxx" if i % 2 else "x.xox.x.x.x.x.x."
        D.set(b, kk, ss, hh)
        if i % 8 == 0: crash(D, b, "C2" if i == 0 else "G2", 8)
        if i % 8 == 7 and not last: put_fill(D, b, "snare16")
        if last: put_fill(D, b, "tomdown")
    elif n == "画面を見る":
        D.set(b, ["X..x......x.....", "X......x..X.....", "X..x....X.......", "X......xX.x....."][i % 4], "........X.......", "x...x...x...x..." if i % 2 == 0 else "x.x.x.x.x.x.x.x.")
        if i == 0: crash(D, b, "C2", 8)
        if last: put_fill(D, b, "snare16")
    elif n == "ノイズの間":
        if i % 2 == 0: D.set(b, ["X..X......X.....", "X.....X..X......"][i // 2 % 2], "........X.......", "x.x.x.x.........")
        if i == 0: crash(D, b, "C2", 8)
    elif n == "眠れない夜":
        if i == 15: D.set(b, NO, "........x.x.xxxx", NO)
    elif n == "それでも":
        pass
    elif n == "明日会おう":
        if i < 16:
            kk, ss, hh = HALF[i % 4]; D.set(b, kk, ss, "x.xox.x.x.xox.x.")
        else:
            D.set(b, "X.........X....." if i % 2 == 0 else "X.........X...x.", "....X.......X..." if i % 4 != 3 else "....X.......XxXX", "x.x.x.x.x.x.x.x.")
        if i % 8 == 0: crash(D, b, "C2" if i % 16 == 0 else "G2", 8)
        if i == 15: put_fill(D, b, "snare16")
        if last: D.set(b, "X.........X.....", "....X.......X...", "x.x.x.x.x.x.x.x.")
    elif n == "返信":
        if i == 3: D.set(b, "X" + "." * 15, NO, NO); crash(D, b, "C2", 8)
D.C.ev = [(st, max(L_, 8.0), x) for st, L_, x in D.C.ev]

for name in ("消したい言葉", "消したい言葉2"): SIL.add(sc(name)[-1], 3, 4)
SIL.add(sc("それでも")[-1], 3, 4)
SIL.add(sc("明日会おう")[-1], 3, 4)
SIL.apply()

FXB.write()
S.fade_out = 0
S.desc = ("仮: 既読メトロノームを Kawaii future bass に一から編曲し直した版（2回め）。A#短調・164（ノリは82。サビは C#、最後のサビは D）。旋律と歌詞はもとのまま。"
          "打鍵のプラックが Bメロを打っては逆回しで消える前奏から、サビの頭を高い声のチョップで切り刻んだフックへ。胸の音は低い心音（ドクン）。"
          "ワブルのドロップ、つっかえるノイズの間、ドラムのない眠れない夜。最後のサビは後半が倍のノリ。心音が止まり、返信の着信音と長調の和音で終わる。自作")
S.no_depth = True
S.flags += " --space hall --space-wet 0.1"
if not VOCAL: S.flags = S.flags.replace("--master -13.5", "--master -14.3")
S.drum_scale = 1.0   # v2: v1 のサビでドラムが -27.6dB（和音より 10dB 小さい）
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
        if p_["role"].startswith(("広い和音", "ふくらむ和音", "ガラスのエレピ", "ベル", "声のチョップ", "打鍵")):
            p_.setdefault("fx", []).append({"type": "eq", "low": 0, "mid": -3, "midHz": 2400, "high": 0})
        p_["volume"] = round(p_.get("volume", 0.1) * 0.9, 4)
    save(_sys.argv[1], js)
# ---- 音量（はじめの値。ミックスダウンで測って直す）----
# ミックスダウン（v1 のサビ1 36+16）: ドラム -27.6・ベース -24.2・チョップ/プラック -26.4・和音/パッド -17.5、和音の低中域がベースより +18.5dB（こもる）
#   → ドラムを 2倍（drum_scale 1.0）、和音とパッド -4dB と 350Hz を -5dB・HP を 280Hz に、ベース +2
GAIN = {"広い和音": -1.0, "ふくらむ和音": -3.0, "ガラスのエレピ": -2.0, "声のようなパッド": -3.0, "キック": 3.0, "スネア": 3.0, "ハイハット": 2.0, "タム": 3.0, "シンバル": 2.0,   # 2回めの測定: ドラム -24.1・低中域 +12.7 → ドラム +3・和音 -3
        "打鍵": 5.0, "前奏の打鍵": 6.0, "のこぎり波": 4.0, "星のベル": 4.0, "高い声のチョップ": 6.0,
        "逆回し": 4.0, "着信音": 4.0, "心音": 2.0, "サブベース": 6.0, "中域のベース": 6.0, "ゆれるベース": 3.0, "うた（": 8.0, "効果音": 2.0}
# 歌の版のミックスダウン（v3vo・サビ2 84+16）: ベース − ドラム +2.1・和音の低中域 +6.5 → ベース -2、和音・チョップ・プラック -1.7
_VMIX = "サブベース=-2,中域のベース=-2,広い和音=-1.7,ふくらむ和音=-1.7,ガラスのエレピ=-1.7,声のようなパッド=-1.7,チョップ=-1.7,打鍵=-1.7,のこぎり波=-1.7"
MIXDB = {k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", _VMIX if VOCAL else "").split(",") if "=" in x)}
from vt3x_lib import load as _ld, save as _sv, scene_gain as _sg
js = _ld(_sys.argv[1])
for p_ in js["parts"]:
    for k_, v_ in list(GAIN.items()) + list(MIXDB.items()):
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
_fl = open(_sys.argv[1] + ".flags").read().strip()
if "--ref-tone" not in _fl: open(_sys.argv[1] + ".flags", "w").write(_fl + " --ref-tone glossy-jrock")
for p_ in js["parts"]:          # 参考の音はドラムとベースだけ。KFB の音は書いた EQ のまま
    if p_["instrument"] not in ("kick", "snare", "hihat", "tom", "crash", "ride", "bass", "sub808"): p_["keepTone"] = True
    if p_["role"].startswith(("広い和音", "ふくらむ和音", "声のようなパッド", "ガラスのエレピ")): p_.setdefault("fx", []).extend([{"type": "eq", "low": 0, "mid": -5, "midHz": 350, "high": 0}, {"type": "filter", "kind": "highpass", "freq": 280, "q": 0.7}])
_sv(_sys.argv[1], js)
# v2 の場面の大きさ（v1 の測定: 下書き -24・フック -24・既読 -17・サビ1 -17・画面を見る -22・時計の針 -16・サビ2 -14・ノイズの間 -20・眠れない夜 -16・それでも -14・最後のサビ -16）
#   サビが A より大きく、最後のサビがいちばん大きく、フックとドロップは山として聞こえるように決め直した
_sg(_sys.argv[1], S, {"下書き": 2.0, "フック": 1.8, "既読": 0.85, "時計の針": 0.8, "消したい言葉2": 0.9, "それでも待ってる": 1.15, "画面を見る": 1.5,
                      "待つのがこわい": 1.1, "ノイズの間": 1.4, "眠れない夜": 0.85, "それでも": 0.75, "明日会おう": 1.35, "返信": 1.0})
