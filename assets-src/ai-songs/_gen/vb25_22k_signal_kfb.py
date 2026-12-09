# vb25 22k「7色シグナル」Kawaii future bass 版（2026-12-09 人間「7色シグナルのkawaiiフューチャーベース版を編曲で作ってください」
#   → 歌入りとBGMの両方・旋律と歌詞は残す）
# 旋律・歌詞・和音の骨（A・B・サビ・Cメロ・最後のサビ）は vb25_22_signal.py のまま。伴奏・音色・ドラム・前奏・間奏・終わり方は一から書いた。
# もとの版は D短調で書いて、書き出しの前に 6半音下げていた。ここでは、はじめから鳴る高さ（G#短調・サビは B長調・最後のサビは C長調）で書く（音は同じ）。
# 前の版とちがう所:
#   - テンポ 124 → 140（KFB の下の端。半分の速さのドラムで、歌の速さは「ゆったり、はずむ」）
#   - ブラス・808・パルスの信号以外のシンセ → KFB の和音（ポワンと開く和音・しゃくって入る和音・切る和音）、声のチョップ、ベル、オルゴール、サブとFMのベース
#   - ブレイクダンスの間奏 → 歌なしの KFB ドロップ（和音の刻みが 8分 → 16分 → 3連と速くなる「ミョワワ」・声のチョップの節・808 のすべるベース）
#   - 倍のノリ（最後のサビ）→ 4つ打ちのカワイイ・ハウス（開いたハイハットの裏打ち・8分でポンプする和音）
#   - この曲だけの音: 信号の色の数と同じ「7つの音の駆け上がり」（短い矩形波のプラック・やまびこで最後の音が残る）。始まりで上り、終わりで下りる
#   - 使わない: クラップ・グロッケン（オーケストラの楽器）・フルート・オカリナ。歌の版では、歌をなぞるリードは入れない（人間の決まり）
# 物語（もとのまま）: 毎朝8時、交差点の向こう側にいる名前も知らないきみ。今日は「おはよう」を言うと決めてきた。胸の中の信号まで7色に変わる。
from vb25_lib import *
from kp10_lib import grid, chord_tracks, FxBus, low_root
from vocalo_lib import wide9, steps, glitch
import os as _os, sys as _sys

S = Song("22", "signal-kfb", "7色シグナル（仮）KFB版", "Seven-Color Signal (KFB)", 140, 4, "G#", "minor", "Kawaii future bass（ボカロ・編曲し直し）")
S.kit = "naked"
S.keep_vocal_notes = True
K = Key("G#", "minor"); KB = Key("B", "major"); KC = Key("C", "major")
T6 = lambda L: [tr_chord(c, -6) for c in L]


def chk(key, lines, oct=3, beats=4):
    for l in lines: assert abs(total(key.mel(l, oct=oct)) - beats) < 1e-6, ("拍の数", l)


# ================= 和音（もとの D短調の名前を 6半音下げる）=================
HOOK_CH = T6(["Dm", "Bb", "C", "A7"])
A_CH = T6(["Dm", "Bb", "C", "Am"] * 3 + ["Dm", "Bb", "Gm7", "A7"])
B_CH = T6(["Gm7", "Am7", "Bbmaj7", "C", "Gm7", "Am7", "Bbmaj7", "C7sus4"])
C_CH = T6(["Bbmaj7", "C", "Am7", "Dm", "Bbmaj7", "C", "C#dim", "Dm"])
CM_CH = T6(["Bbmaj7", "Am7", "Gm7", "Fmaj7", "Ebmaj7", "Dm7", "Ebmaj7", "Db7"])
LAST_CH = T6(["Bmaj7", "Db", "Bbm7", "Ebm", "Bmaj7", "Db", "Ddim", "Ebm"])
# 歌なしのドロップ（新しく書いた）: KFB の甘い和音（maj7・add9・sus）。4小節目は sus → 3和音へ開く
DROP_CH = T6(["Bbmaj7", "C6", "Am7", "Dm9", "Bbmaj7", "C6", "Gm7", "A7sus4", "Bbmaj7", "C6", "Am7", "Dm9", "Gm7", "Am7", "Bbmaj7", "A7sus4"])
INTRO_CH = T6(["Dm9", "Dm9", "Bbmaj7", "A7sus4"])

SCN = [("ボタンを押す", "intro", INTRO_CH), ("青信号", "intro", HOOK_CH * 2), ("交差点", "verse", A_CH), ("黄色", "pre", B_CH),
       ("7色のサビ", "chorus", C_CH * 2), ("点滅", "interlude", HOOK_CH), ("交差点2", "verse", A_CH), ("黄色2", "pre", B_CH),
       ("7色のサビ2", "chorus", C_CH * 2), ("赤信号", "break", T6(["A7"])), ("7色のドロップ", "drop", DROP_CH), ("夜明けの点滅", "bridge", CM_CH),
       ("倍のノリ", "chorus", LAST_CH * 2), ("まだ踊る", "outro", LAST_CH[:2] + LAST_CH[7:] * 2), ("信号が戻る", "outro", [LAST_CH[7]] * 4)]
for n_, k_, c_ in SCN: S.scene(n_, len(c_), k_, c_)
S.plain_scenes = {n_ for n_, *_ in SCN}
sc = S.sc

# ================= 歌の旋律と歌詞（もとの版のまま。度数はもとと同じ、調だけ鳴る高さに）=================
VERSE = ["R:1 3:0.5 3:0.5 5:0.5 3:0.5 1':1", "6:1.5 3:0.5 R:2", "R:1 4:0.5 4:0.5 7:0.5 4:0.5 2':1", "7:1.5 5:0.5 R:2",
         "R:1 1':0.5 1':0.5 7:0.5 6:0.5 5:1", "6:1 3:1 R:2", "R:1 2:0.5 4:0.5 7:0.5 4:0.5 5:1", "5:2 R:2",
         "R:0.5 5:0.5 5:0.5 5:0.5 3:0.5 5:0.5 1':1", "6:1 1':1 R:2", "R:0.5 4:0.5 4:0.5 4:0.5 2:0.5 4:0.5 7:1", "5:1 7:1 R:2",
         "R:0.5 1':0.5 1':0.5 1':0.5 3':0.5 1':0.5 5:1", "6:1 1':1 3':1 R:1", "R:0.5 4:0.5 6:0.5 1':0.5 3':1 1':1", "#7:2 R:2"]
V1 = "まいあさはちじ/このこうさてん/むこうがわにね/きみがいるの/あかのあいだだけ/めのはしでおってる/あおになればすぐに/すれちがうの"
V2 = "なまえもしらず/こえもしらない/だけどきょうはね/きめてきたの/おはようっていうよ/しんごうがかわる/むねのしんごうまで/いろがかわる"
BM = ["R:1 2:0.5 2:0.5 4:0.5 6:0.5 1':1", "7:1 5:1 3:1 R:1", "R:1 4:0.5 4:0.5 6:0.5 1':0.5 3':1", "2':1 7:1 5:1 R:1",
      "R:0.5 6:0.5 6:0.5 6:0.5 1':1 2':1", "3':1 2':1 7:1 R:1", "R:0.5 1':0.5 3':0.5 4':0.5 3':1 1':1", "2':1 R:3"]
P1 = "きいろにかわるよ/きみがこっちをみた/むねがどきいろに/とまれとまれ"
P2 = "こえがとおせんぼ/あしがすくんでる/それでもいわなきゃ/いまだすすめ"
HK = "R:0.5 1':0.5 1':0.5 6:0.5 1':0.75 3':0.75 2':0.5"
CH = [HK, "2':1.5 7:0.5 R:2", "R:0.5 1':0.5 1':0.5 7:0.5 1':0.75 2':0.75 1':0.5", "6:1.5 3:0.5 R:2",
      HK, "2':1.5 7:0.5 R:2", "R:0.5 7:0.5 7:0.5 #5:0.5 7:0.75 2':0.75 2':0.5", "1':2 R:2",
      HK, "2':1.5 7:0.5 R:2", "R:0.5 3':0.5 3':0.5 2':0.5 3':0.75 5':0.75 3':0.5", "3':1.5 1':0.5 R:2",
      "R:0.5 4':0.5 4':0.5 3':0.5 1':0.75 6:0.75 1':0.5", "2':1.5 5:0.5 R:2", "R:0.5 #5:0.5 7:0.5 2':0.5 2':1 7:1", "6:2 R:2"]
C1 = "なないろしぐなる/まちがひかりだす/なないろしぐなる/きみまでのみち/なないろしぐなる/あおでもあかでも/わたらせてほしい/このどきいろ"
C2 = "なないろしぐなる/きみがふりむいた/なないろしぐなる/しまうまのみち/なないろしぐなる/まちがおどりだす/いまならいえるよ/はじめまして"
CM = ["R:1 1':1 6:1 4:1", "5:2 R:2", "R:1 2:1 4:1 6:1", "3:2 R:2", "R:1 b7:1 2':1 4':1", "3':2 R:2", "R:0.5 4:0.5 6:0.5 b7:0.5 2':2", "b6:1 1':1 b3':1 R:1"]
LAST = CH[:10] + ["R:0.5 3':0.5 3':0.5 2':0.5 3':0.75 2':0.75 1':0.5", "3':1.5 1':0.5 R:2", HK, "2':1.5 7:0.5 R:2",
                  "R:0.5 7:0.5 2':0.5 #5:0.5 2':2", "1':4"]
CL = "なないろしぐなる/きみとならんでる/なないろしぐなる/ふたりでわたる/なないろしぐなる/あしたもこのみち/なないろしぐなる/わたれるよ"
TAG = [HK, "2':1.5 7:0.5 R:2", "R:4", "R:4"]
chk(K, VERSE); chk(KB, BM); chk(KB, CH); chk(KB, CM); chk(KC, LAST, 4); chk(KC, TAG, 4)
OCT = {id(K): 3, id(KB): 3, id(KC): 4}

LY = Lyrics(S)
MEL = {}                                     # 小節 → 歌の旋律（BGM の旋律と、歌の休みを見つけるため）
def put(name, key, lines, text, bars=None):
    bars = bars or sc(name); ob, om = [], []
    for b, l in zip(bars, lines):
        if l == "R:4": continue
        m = key.mel(l, oct=OCT[id(key)]); ob.append(b); om.append(m); MEL[b] = m
    LY.flow(ob, om, text, name)
put("交差点", K, VERSE, V1); put("交差点2", K, VERSE, V2)
put("黄色", KB, BM, P1); put("黄色2", KB, BM, P2)
put("7色のサビ", KB, CH, C1); put("7色のサビ2", KB, CH, C2)
put("夜明けの点滅", KB, CM, "てんめつ/しんごう/ねむれず/まぶたにともった")
put("倍のノリ", KC, LAST, CL); put("まだ踊る", KC, TAG, "なないろしぐなる")

# ================= 楽器（置き場所も決める: 左右・上下（帯域）・前後（響き））=================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
DUCK = 0.32
WP = (-0.5, -0.22, 0.0, 0.22, 0.5)            # 和音の5声: 低い声ほど真ん中、高い声ほど外へ（KFB #94）
POW = [S.track(f"ポワンと開く和音{i + 1}", "lead", patch="kfbPowanChord", volume=0.03, pan=WP[i], reverb=0.2, duck=DUCK, fx=[HP(190), LP(5200)]) for i in range(5)]
SCP = [S.track(f"しゃくって入る和音{i + 1}", "lead", patch="kfbScoopChord", volume=0.03, pan=WP[i] * 1.1, reverb=0.18, duck=DUCK, fx=[HP(200), LP(5600)]) for i in range(5)]
STB = [S.track(f"切る和音{i + 1}", "lead", patch="kfbSawStab", volume=0.036, pan=(-0.3, 0.0, 0.3)[i], reverb=0.14, duck=0.2, fx=[HP(220), LP(5000)]) for i in range(3)]
PAD = [S.track(f"きらめきのパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.02, pan=(-0.35, 0.35, 0.0)[i], reverb=0.4, duck=0.25, fx=[HP(250), LP(4400)]) for i in range(3)]
BELL = S.track("ベル（合いの手・対旋律）", "bell", patch="kfbBrightBells", volume=0.045, pan=0.32, reverb=0.36, fx=[LP(6500), DL(0.75, 0.16, 0.25)])
MBOX = S.track("オルゴール（夜明けの点滅）", "bell", patch="kfbMusicBox", volume=0.06, pan=-0.2, reverb=0.4, fx=[LP(6000)])
PLK = S.track("7つの音の駆け上がり（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.034, pan=-0.28, reverb=0.22, fx=[HP(300), DL(0.75, 0.24, 0.34), LP(5200)])
CHOP = S.track("声のチョップ（フック・合いの手）", "lead", patch="vocalChop", volume=0.085, pan=0.14, reverb=0.22, fx=[HP(250), LP(7000), DL(0.5, 0.1, 0.18)])
SIG = S.track("信号の音（パルス波）", "lead", patch="chipPulse12", volume=0.05, pan=-0.35, reverb=0.25, fx=[HP(300), LP(6000)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.075, pan=0.0)
FMB = S.track("FM のベース（中域の輪郭）", "bass", patch="kfbFmBass", volume=0.036, pan=0.0, duck=0.15, fx=[HP(60), LP(2400), {"type": "eq", "low": 0, "mid": -1.5, "midHz": 300, "high": 0}])
SLD = S.track("808（すべるベース・ドロップ）", "bass", patch="kfb808Slide", volume=0.07, pan=0.0)
# BGM の旋律（歌の版では外す）: A・B は丸い矩形波、サビと最後のサビは声のようなリード。1オクターブ上で弾く
LDS = S.track("うた（丸い矩形波）", "lead", patch="kfbSquareLead", volume=0.07, pan=0.0, reverb=0.2, fx=[HP(250), LP(6000), DL(0.75, 0.1, 0.2)])
LDF = S.track("うた（声のような音）", "lead", patch="kfbFormantLead", volume=0.075, pan=0.0, reverb=0.2, fx=[HP(250), LP(6200), DL(0.75, 0.1, 0.2)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・落ちる）", 0.05, 0.1, 0.3), FXT("効果音2（きらめき・グリッチ・逆回し）", 0.04, -0.15, 0.32)])
D = S.drumkit()
SIL = Silence(S)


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
SCALE7 = [68, 70, 71, 73, 75, 76, 78]            # G#4 A#4 B4 C#5 D#5 E5 F#5（G#短調の7つの音＝7色）
def run7(b, up=True, at=0.0, last=None):
    seq = SCALE7 if up else SCALE7[::-1]; out = [f"R:{at:g}"] if at else []
    out += [f"{nm(m)}:0.25" for m in seq[:-1]]; rest = (last or 4) - at - 0.25 * 6
    out.append(f"{nm(seq[-1])}:{rest:g}")
    if (last or 4) < 4: out.append(f"R:{4 - last:g}")
    PLK.bar(b, " ".join(out))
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

# ================= フック（もとのブラスの節を、声のチョップで短く切って）=================
HOOK = ["1:0.25' 1:0.25' R:0.5 3:0.5 1:0.25' R:0.75 5:0.5 4:0.5 3:0.5", "6:0.25' 6:0.25' R:0.5 1':0.5 6:0.25' R:0.75 5:0.5 4:0.5 3:0.5",
        "7:0.25' 7:0.25' R:0.5 2':0.5 7:0.25' R:0.75 1':0.5 7:0.5 5:0.5", "#7:0.5 R:0.5 #7:0.5 2':0.5 R:0.5 4':0.5 #7:1"]
chk(K, HOOK, 4)
def hook(b, i): CHOP.bar(b, K.mel(HOOK[i % 4], oct=4))
# ドロップの声の節（新しく書いた）: サビの「なないろしぐなる」の付点のはねを、チョップの音程で（2小節の句・答えはベル）
DROPV = ["R:0.5 5':0.25 5':0.25 3':0.5 5':0.75 6':0.75 5':0.5 R:0.5", "3':0.25 R:0.25 3':0.25 R:0.25 2':0.5 1':1 R:1.5",
         "R:0.5 5':0.25 5':0.25 3':0.5 5':0.75 1'':0.75 7':0.5 R:0.5", "6':0.25 R:0.25 6':0.25 6':0.25 5':0.5 #5':1 R:1.5"]
chk(KB, DROPV, 3)

# ================= BGM の旋律 =================
if not VOCAL:
    for name in ("交差点", "黄色", "黄色2", "夜明けの点滅"):
        for b in sc(name):
            if b in MEL: LDS.bar(b, shift_oct(MEL[b], 1))
    for i, b in enumerate(sc("交差点2")):                # 2番: 前半8小節は声のチョップが歌を受け取る（同じ高さ）、後半は矩形波
        if b in MEL: (CHOP if i < 8 else LDS).bar(b, MEL[b] if i < 8 else shift_oct(MEL[b], 1))
    for name in ("7色のサビ", "7色のサビ2", "倍のノリ", "まだ踊る"):
        for b in sc(name):
            if b in MEL: LDF.bar(b, shift_oct(MEL[b], 1))

# ================= 伴奏 =================
CL3 = "x--.x--.x-x-x---"                                 # 3・3・2 で打つ和音
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "ボタンを押す":
        # 信号のボタン「ピッ」→ 7つの音が駆け上がる → 和音がポワンと開く（ドラムなし）→ 3小節めからキックだけ → 4小節めの終わりにスネアの連打
        if i == 0: SIG.bar(b, "D#5:0.5 R:0.5 R:3"); run7(b, True, at=1.0)
        if i == 0: pow_(b, "........x-------")      # v6: 7つの音の後半で和音がにじみ出す（前奏の頭だけ小さく、仕上げが持ち上げて戻していた -1.6dB）
        if i >= 1: pow_(b, "x---------------" if i < 3 else "x---x---x---x---")
        if i >= 2: sub(b)
        if i == 1: FXB.add(b, 0, "kira", 2)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("青信号", "点滅"):
        hook(b, i)
        if n == "青信号": scp(b, CL3 if i % 4 != 3 else "x--.x--.x-x-xxxx")
        else: stb(b, "x.x...x.x.x...x." if i % 2 == 0 else "x.x...x.x...x.x.")
        sub(b, "x--.x--.x-x-x---" if n == "青信号" else "x---------------"); fmb(b, "x.....x...x.....", "0 12 0")
        pad(b)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if n == "青信号" and i == 4: pirorin(b, 8)
        if last: FXB.add(b, 2, "rev", 2)
    elif n.startswith("交差点"):
        two = n == "交差点2"
        sub(b, "x-------x-------" if not two else "x--.....x.x.....")
        if two or i >= 8: fmb(b, "x.....x.....x..." if not two else "x..x..x...x..x..", "0 0 12" if not two else "0 7 12 0")
        if i >= 8 or two: pow_(b, "x---------------" if i % 2 == 0 else "........x-------")
        if i % 4 == 3: bell_answer(b, i // 4)
        if i in (7, 15): pirorin(b, 6, at=2.0)
        if last: FXB.add(b, 0, "riser", 4)
    elif n.startswith("黄色"):
        # Bメロ: 和音はのばして溜め、後半は8分で刻む → 最後の小節の後半2拍は全員止まる（赤信号の止め）
        two = n == "黄色2"
        if i < 4: pow_(b, "x---------------" if not two else "x-------x-------"); pad(b)
        elif not last: scp(b, "x-x-x-x-x-x-x-x-" if i < 6 else "xxxxxxxxxxxxxxxx")
        else: scp(b, "x-x-x-x-........")
        sub(b, "x---------------" if not last else "x-------........")
        if two and i < 6:                                    # 2回目: 16分の分散和音が少しずつ上がる（フィルターを開くかわりに音域で）
            ts = tones_of(b, 70 + 2 * i, 92); PLK.bar(b, " ".join(f"{nm(ts[q % len(ts)])}:0.25" for q in (0, 1, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5, 3, 4, 5, 6)))
        if i == 4: FXB.add(b, 0, "riser", 4)
        if i == 6: FXB.add(b, 0, "riser", 4)
    elif n.startswith("7色のサビ"):
        two = n == "7色のサビ2"
        scp(b, CL3 if i % 4 != 3 else "x--.x--.x-..x-x-")
        sub(b, "x--.x--.x-x-x---" if i % 4 != 3 else "x--.x--.x-..x.x.", octs=(12,) if two else ())
        fmb(b, "x..x..x.x.x.x...", "0 0 0 12 0 7")
        if i == 0: run7(b, True, at=2.0)
        if i == 8: pirorin(b, 7, at=2.0)
        if two and i % 4 in (1, 3): bell_answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i == 7: FXB.add(b, 2, "kira", 2)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "赤信号":
        SIG.bar(b, "R:1.5 D#5:0.5 R:0.5 D#5:0.5 R:1")
    elif n == "7色のドロップ":
        # 歌なしのドロップ: 和音の刻みが 8分 → 16分 → 3連（ミョワワ）、声のチョップの節、808 のすべるベース。後半はベルの対旋律
        pats = ["x-x-x-x-x-x-x-x-", "x--.x--.x-x-x---", "xxxxxxxxxxxxxxxx", "x--.x--.x-x-x---"]   # 8分 → 3・3・2 → 16分
        scp(b, "x..x..x..x..x..x" if i % 8 == 6 else pats[i % 4])   # 6小節めは付点8分の刻み（ミョワワの3つめ）
        CHOP.bar(b, KB.mel(DROPV[i % 4], oct=3))
        r = low_root(c0(b), 25)
        SLD.bar(b, f"{nm(r)}:1.5 {nm(r)}:1 {nm(r + 12)}:0.5 {nm(r)}:1" if i % 2 == 0 else f"{nm(r)}:2.5 {nm(r + 12)}:0.5>{nm(r)} {nm(r)}:1")
        if i >= 8 and i % 2 == 1: bell_answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i == 7: FXB.add(b, 2, "glitch", 2)
        if last: FXB.add(b, 0, "down", 4)
    elif n == "夜明けの点滅":
        # 静けさは「音の種類を減らして」作る（人間の決まり）: オルゴールの分散和音とパッドだけ → 後半からサブとキック
        ts = tones_of(b, 63, 87)
        MBOX.bar(b, " ".join(f"{nm(ts[q % len(ts)])}:0.5" for q in (0, 2, 4, 3, 5, 4, 2, 1)))
        pad(b, 62)
        if i >= 4: sub(b)
        if last: FXB.add(b, 0, "riser", 3)
    elif n in ("倍のノリ", "まだ踊る"):
        # 最後のサビ: 4つ打ちのカワイイ・ハウス。和音は 8分の裏でポンプ、FM のベースは裏打ち、2小節ごとにピロピロ
        end = n == "まだ踊る" and i == L - 1
        if end:
            scp(b, "x---------------"); sub(b, "x-----------....")
            continue
        scp(b, ".x.x.x.x.x.x.x.x" if i % 4 != 3 else ".x.x.x.x.x.xxxxx", lo=65)
        sub(b, "x---x---x---x---"); fmb(b, "..x...x...x...x.", "0 12")
        pad(b, 66)
        if i % 2 == 1 and n == "倍のノリ": bell_answer(b, i)
        if i in (0, 8): run7(b, True, at=2.0)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "信号が戻る":
        # 終わり: 7つの音が逆に下りて、最後の G#（家の音）が残る。信号の「ピッ」で閉じる
        if i == 0: run7(b, False, at=0.0)
        if i == 2: SIG.bar(b, "R:2 D#5:0.5 R:1.5")
        if i == 3: SIG.bar(b, "G#5:1 R:3")

# ================= ドラム（半分の速さが土台。場面ごとに型を変える）=================
NO = "." * 16
HALF = [("X.........x.....", "........X.......", "x.x.x.x.x.x.x.x."), ("X.....x...x.....", "........X.......", "x.x.x.xxx.x.x.x."),
        ("X.........X.....", "........X.....o.", "x.x.x.x.x.x.xxx."), ("X.....x.x.......", "........X...X.X.", "x.x.x.x.x.x....." )]
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "ボタンを押す":
        if i == 2: D.set(b, "X...X...X...X...", NO, NO)
        if i == 3: D.set(b, "X...X...X...X...", "........x.x.xxXX", NO)
    elif n in ("青信号", "点滅"):
        kk, ss, hh = HALF[i % 4]; D.set(b, kk, ss, hh)
        if i == 0: crash(D, b, "C2", 8)
        if last and n == "青信号": put_fill(D, b, "snare16")
    elif n.startswith("交差点"):
        two = n == "交差点2"
        if not two:
            if i < 8: D.set(b, "X...............", "........x.......", "....x.......x..." if i % 2 else "x...x...x...x...")
            else: D.set(b, "X.........x.....", "........X.......", "x.x.x.x.x.x.x.x." if i % 4 != 3 else "x.x.x.x.x.xxxxxx")
        else:
            D.set(b, "X.......x.x.....", "....X.......X...", "x.xox.x.x.xox.x.")   # 2番は 2ステップ（はずむ）
        if i == 0: crash(D, b, "C2", 8)
        if i in (7, 15): put_fill(D, b, "small")
    elif n.startswith("黄色"):
        if i < 4: D.set(b, "X.......X.......", "........x.......", "x...x...x...x...")
        elif i < 6: D.set(b, "X...X...X...X...", "x...x...x...x...", NO)
        elif not last: D.set(b, "X...X...X...X...", "x.x.x.x.x.x.x.x.", NO)
        else: D.set(b, "X...X...........", "xxxxxxxx........", NO)
    elif n.startswith("7色のサビ"):
        kk, ss, hh = HALF[i % 4]
        if n == "7色のサビ2" and i >= 8: hh = "x.xox.x.x.xox.x."
        D.set(b, kk, ss, hh)
        if i % 8 == 0: crash(D, b, "C2" if i == 0 else "G2", 8)
        if i % 8 == 7 and not last: put_fill(D, b, "snare16")
        if last: put_fill(D, b, "tomdown")
    elif n == "赤信号":
        D.set(b, "X" + "." * 15, "X" + "." * 15, NO); crash(D, b, "C2", 8)
    elif n == "7色のドロップ":
        kk = ["X.........X.....", "X.....X...X.....", "X.........X.X...", "X.....X.X......."][i % 4]
        D.set(b, kk, "........X.......", "x.x.x.x.x.x.x.x." if i < 8 else "x.xox.x.x.xox.x.")
        if i % 8 == 0: crash(D, b, "C2", 8)
        if i == 7: D.set(b, "X.........X.....", "........X.X.XXXX", NO)
        if last: put_fill(D, b, "tomdown")
    elif n == "夜明けの点滅":
        if i >= 4: D.set(b, "X...............", NO, "..x...x...x...x." if not last else NO)
    elif n in ("倍のノリ", "まだ踊る"):
        D.set(b, "X...X...X...X..." if i % 4 != 3 else "X...X...X...X.X.", "....X.......X..." if i % 8 != 7 else "....X.......XXXX", "..O...O...O...O.")
        if i % 8 == 0: crash(D, b, "C2" if i % 16 == 0 else "G2", 8)
        if n == "まだ踊る" and i == L - 1: D.set(b, "X" + "." * 15, "X" + "." * 15, NO); crash(D, b, "C2", 8)
D.C.ev = [(st, max(L_, 8.0), x) for st, L_, x in D.C.ev]   # シンバルは鳴りを伸ばす（人間の決まり）

# 止め: 黄色の最後（2回・後半2拍）・赤信号の1小節（頭の一打のあと）・夜明けの点滅の最後の1拍
for name in ("黄色", "黄色2"): SIL.add(sc(name)[-1], 2, 4)
SIL.add(sc("赤信号")[0], 1, 4)
SIL.add(sc("夜明けの点滅")[-1], 3, 4)
SIL.apply()
SIG.bar(sc("赤信号")[0], "R:1.5 D#5:0.5 R:0.5 D#5:0.5 R:1")   # 止めの中で信号の音だけ鳴らす

FXB.write()
S.fade_out = 0
S.desc = ("仮: 7色シグナルを Kawaii future bass に編曲し直した版。G#短調・140（サビは B、最後のサビは +1 の C）。旋律と歌詞はもとのまま。"
          "信号のボタンの「ピッ」と7つの音の駆け上がりから、ポワンと開く和音、声のチョップのフック、半分の速さのドラム。"
          "もとのブレイクダンスの所は歌なしの KFB ドロップ（和音の刻みが 8分→16分→3連）。最後のサビは4つ打ちのカワイイ・ハウス。7つの音が下りて終わる。自作")
S.no_depth = True
S.flags += " --space hall --space-wet 0.1"
if not VOCAL: S.flags = S.flags.replace("--master -13.5", "--master -14.3")   # v6: 最後の全員の一打（4:01）で、仕上げの高い所の持ち上げが音割れ（26点）→ BGM だけ少し下げる
# ミックスダウン 1回め（v1 をサビ1・ドロップ・最後のサビで測った）: ドラム -20・ベース -30〜-33・和音とうた -37〜-39・チョップとプラック -38 dB。
#   ドラムだけが前に出て、KFB の主役の和音が 18dB も下にいた（ベース − ドラム = -10〜-13、目安 -3〜0）→ ドラム全体を半分（-6dB）にし、ほかを上げる
S.drum_scale = float(_os.environ.get("DSC", "0.5"))
teto(S, LY, None, vocal_level=0.62, settings={"legato": 0.03, "glide": 1.3, "gainSmooth": 0.07, "consonant": 2.0},
     special={"倍のノリ": 0.55, "夜明けの点滅": -0.5, "まだ踊る": 0.3, "7色のサビ": 0.3, "7色のサビ2": 0.35})

# ---- 調声（この曲用。2026-12-05 人間「ボカロ曲作る時必ず調声するようにして」）。声は1種類（クリア）で通す ----
#   A（交差点）: 8分で語る。句の頭だけ少し強く、句の終わりの短い音は弱く（つぶやく）、のばす音だけゆらす。
#   B（黄色）: どきどきして高くなる。上がる音はしゃくり、「とまれとまれ」「いまだすすめ」の短い音ははっきり。
#   サビ: 付点のはね「なないろ」の3連打は2つめを弱く、跳んだ音はしゃくって強く、のばしはゆらす。Cメロ: ささやくようにやわらかく、のばす音を長くゆらす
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
            if up and x["midi"] >= x["prev"] + 3: mk += "!/"
            elif x["head"]: mk += "!"
            elif rep and L_ <= 0.5: mk += "?"
            if L_ >= 1.5: mk += "~"
        elif k_ == "bridge":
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
# ミックスダウン 2回め（参考の音をドラムとベースだけに使った v4。サビ1・ドロップ）: ドラム -18.7〜-19.4・ベース -25.5〜-29.8・チョップとプラック -20・和音とうた -18〜-25・ベル -26 dB。
#   ベースがまだ小さい（ベース − ドラム = -7〜-10）・和音の低中域がベースより +7〜16dB（こもる）・ベルの高い所がとがる（+13dB）
#   → ベース +3、チョップとプラック -2、和音とうた -3、ベル -4。和音の 350Hz を -3dB けずる（音量でなく帯域で）
MIX2 = {"ポワン": -3.0, "しゃくって": -3.0, "切る和音": -3.0, "きらめき": -3.0, "うた（": -3.0, "声のチョップ": -2.0, "7つの音": -2.0, "ベル": -7.0,
        "FM のベース": 3.0, "サブベース": 3.0, "808": 6.0}
# ミックスダウン 3回め（v7・v8vo のサビ1 とドロップ）: サビ1 は目安の中（ベース − ドラム -3.8・低中域 +1.4）。
#   ドロップはベース − ドラム -7.4・和音の低中域がベースより +11.5・ベルの高い所のとがり +12 → 808 をもう +3、ベルを -3（下の BELLFIX）、ドロップの和音（しゃくって入る和音）の 280Hz をもう -2.5dB
GAIN = {"ポワン": 7.0, "しゃくって": 7.0, "切る和音": 6.0, "きらめき": 4.0, "声のチョップ": 7.0, "7つの音": 7.0, "うた（": float(_os.environ.get("UTA", "9")), "ベル": 6.0, "オルゴール": 6.0,
        "FM のベース": 5.0, "サブベース": 3.0, "808": 3.0, "信号の音": 3.0, "効果音": 2.0}
MIXDB = {k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)}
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
    _sg(_sys.argv[1], S, {"ボタンを押す": 1.9 if VOCAL else 1.4, "まだ踊る": 0.88, "7色のサビ": 1.12, "7色のサビ2": 1.2, "黄色2": 0.92, "交差点": 0.92, "交差点2": 0.92, **({} if VOCAL else {"交差点": 1.0, "交差点2": 1.0})})
