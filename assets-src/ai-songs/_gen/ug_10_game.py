# UG 10「愛してるゲーム」（仮）I Love You, Your Move — 重音テト（キュート）のボカロ。Kawaii future bass。4分の4・210・ロ長調。153小節・約2分56秒（Instagram 用に3分以内）。
#
# 2026-11-29 人間「愛してるゲームというボカロ曲を作ってください。音源は透過率100と同じで。テンポ210。交互の刻みと、FX上手く使ってください」
#   音源は「透過率100%」（kfb_04_sky.py）と同じ: ドラム crocell-punch／ギター見本の39番（L・R・ソロ。crystal・コーラスなし）／フレットレスのベース（見本の22番）／
#   広い和音 kfbSupersawWide／きらめくパッド kfbSparklePad／ベルの混ざったピアノ surgeKeysBellPiano／矩形波のプラック kfbSquarePluck／フックのシンセ surgeTropics／
#   ふくらむ和音 kfbSupersawSwell／効果音 kawaiiFx・ウインドチャイム toysFx／声はキュート（同じ調整）。歌をなぞる正弦波のリードは、歌の版ではパートごと外す（「ヒョイ」の音）。
# 交互の刻み: 左ギター → ベルのピアノ → 右ギター → プラック の順に8分（ドロップでは16分）で回す（alt）。
# FX: 上がる音（サビ前）・逆回しのシンバル（場面の変わり目）・当たる音（サビの頭）・きらめき（「あいしてる」の所）・低く落ちる音（ドロップ）・グリッチ（止める所）・
#   下がる音（にせの立ち上げから静かな場面へ落ちる所）・ウインドチャイム（静かな場面）・心臓の音（照れた所だけ。キックの低い2つ打ち＝この曲だけのもの）。
#   「ヒョイ」に聞こえる音（スクラッチ・巻きもどし・テープストップ・音の頭が動くリード）は使わない。
# 形: くじ（tools/vt3/form_dice.py --skeleton 2129 170 210 --min-chorus 3 --not-start 伴奏なし --not-start 歌なしのフック --not-groove laid）。
#   始まり＝リードギターのソロ（4小節）／終わり＝テンポを落として終わる／リズム＝2ビート（ドッタン・前のめり）。静かな場面は軽い2ビート。
# 物語: 「あいしてる」と言い合って、先に照れたほうが負けの遊び。わたしは冗談のふりをして、ほんとうの気持ちを言っている。
#   本気の声で言い返したら、きみの顔も赤くなって引き分け。帰り道、ふたりとも負けた。「あしたもしようね」。
# 歌詞: 曲名（あいしてるげーむ）はそのまま歌わない（「げーむ」は使わない。遊びの言葉の「あいしてる」だけ使う）。
from vocalo_lib import *
import gtr2_lib as G2
from groove_lib import Groove
import re as _re

S = Song("46", "game", "愛してるゲーム（仮）", "I Love You, Your Move", 210, 4, "B", "major", "カワイイ・フューチャーベース（ボカロ）")
S.kit = "crocell-punch"; S.flags = S.flags + " --space room --space-wet 0.08"
KB = Key("B", "major")
CHA = ["Emaj7", "F#/E", "D#m7", "G#m7", "C#m7", "F#7sus4", "Bmaj7", "D#7"]
CHB = ["Emaj7", "F#/E", "D#m7", "G#m7", "Gmaj7", "Em6", "Bmaj7", "F#7sus4"]
SC = []


def scene(name, n, kind, chs):
    assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)


scene("ソロ0", 4, "intro", CHA[:4])
scene("さそう", 16, "verse", ["Bmaj7", "D#m7", "Emaj7", "F#", "G#m7", "D#m7", "C#m7", "F#7sus4"] * 2)
scene("サビ1", 8, "chorus", CHA)
scene("にせ立ち上げ", 8, "pre", ["Emaj7", "Emaj7", "F#", "F#", "G#m7", "G#m7", "Gmaj7", "F#sus4"])
scene("A1", 16, "verse", ["G#m7", "D#m7", "Emaj7", "Bmaj7", "C#m7", "G#m7", "D#m7", "Emaj7", "F#", "F#7sus4", "Emaj7", "D#m7", "C#m7", "G#m7", "Em6", "F#7sus4"])
scene("サビ2", 8, "chorus", CHB)
scene("静か1", 16, "bridge", ["G#m7", "Emaj7", "Bmaj7", "F#", "G#m7", "Emaj7", "C#m7", "D#m7", "Emaj7", "Gmaj7", "Amaj7", "Bmaj7", "G#m7", "Emaj7", "F#sus4", "F#"])
scene("フック", 12, "break", CHA + ["Emaj7", "Em6", "Bmaj7", "F#7sus4"])
scene("サビ3", 8, "chorus", CHA)
scene("静か2", 8, "bridge", ["G#m7", "G#m7", "Emaj7", "Emaj7", "C#m7", "C#m7", "F#sus4", "F#"])
scene("本気", 4, "verse", ["Bmaj7", "D#m7", "Emaj7", "F#"])
scene("B", 8, "bridge", ["Gmaj7", "Amaj7", "Bmaj7", "Bmaj7", "Gmaj7", "Amaj7", "F#sus4", "F#7"])
scene("サビ4", 12, "chorus", CHA + ["Emaj7", "Em6", "Bmaj7", "Bmaj7"])
scene("ドロップ", 9, "drop", ["Emaj7", "F#/E", "D#m7", "G#m7", "Emaj7", "F#/E", "D#m7", "G#m7", "G#m7"])
scene("帰り道", 16, "outro", ["Emaj7", "F#", "D#m7", "G#m7", "Emaj7", "F#", "Bmaj7", "Bmaj7", "Emaj7", "Em6", "D#m7", "G#m7", "C#m7", "F#7sus4", "Bmaj7", "Bmaj7"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)        # 歌なし版の旋律。歌の版ではパートごと外す
BASS = S.track("フレットレスのベース", "bass", patch="fretlessBass", volume=0.2, pan=0, duck=0.1, gainDb=5)
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, **k}
GL = [S.track(f"Lギター{i + 1}弦め", "guitar", **C39(0.17, -0.55)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "guitar", **C39(0.165, 0.55)) for i in range(6)]
GS = [S.track(f"ソロのギター{i + 1}弦め", "guitar", **C39(0.3, 0.1, reverb=0.18)) for i in range(6)]
SL, SR, LS = G2.Strummer(GL, S, 41), G2.Strummer(GR, S, 62), G2.Strummer(GS, S, 13); SL.gap = SR.gap = 0.0
PF = {"type": "pluckfilter", "freq": 2200, "depth": 0.6, "rate": 30, "hold": 4}
SAW = [S.track(f"広い和音{i + 1}", "lead", patch="kfbSupersawWide", volume=0.06, pan=(0, 0.25, -0.5, 0.5, -0.25)[i], reverb=0.22, duck=0.15, fx=[PF] + rack_supersaw(lp=4200, wide=0.5)) for i in range(5)]
PAD = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.06, pan=(-0.25, 0.25, 0)[i], reverb=0.35, fx=[{"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6}]) for i in range(3)]
EP = [S.track(f"ベルの混ざったピアノ{i + 1}", "keys", patch="surgeKeysBellPiano", volume=0.05, pan=(-0.2, 0, 0.2, 0.1)[i], reverb=0.22, fx=[{"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6}]) for i in range(4)]
EPX = S.track("ベルの混ざったピアノ（交互の刻み）", "keys", patch="surgeKeysBellPiano", volume=0.07, pan=-0.15, reverb=0.2, fx=[{"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6}])
ARP = S.track("シンセのかけ上がり（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.058, pan=0.2, reverb=0.22, fx=[{"type": "filter", "kind": "lowpass", "freq": 5500, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.2, "feedback": 0.3}])
HOOK = S.track("フックのシンセ（明るく抜けるリード）", "lead", patch="surgeTropics", volume=0.06, mono=True, pan=-0.1, reverb=0.3, fx=[{"type": "filter", "kind": "lowpass", "freq": 5500, "q": 0.6}])
SWELL = [S.track(f"ふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.03, pan=-0.4 + 0.4 * i, reverb=0.3, fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6}]) for i in range(3)]
FXT = S.track("効果音（上がる音・下がる音・逆回しのシンバル・当たる音・きらめき・低く落ちる音・グリッチ）", "guitar", patch="kawaiiFx", volume=0.06, pan=0.1, reverb=0.3, modulate=False)
HB = S.track("効果音（心臓の音）", "guitar", patch="kawaiiFx", volume=0.07, pan=0, reverb=0.12, modulate=False)
WCH = S.track("効果音（ウインドチャイム）", "guitar", patch="toysFx", volume=0.05, pan=-0.2, reverb=0.3, modulate=False)
D = S.drumkit(); LY = Lyrics(S); N = lambda m: nm(m); FXH = {}
FXK = {"riser": "F#4", "down": "G4", "rev": "G#4", "impact": "G5", "kira": "D4", "subdrop": "G#5", "glitch": "D#6"}


def fxh(b, at, name, L): FXH.setdefault(b, []).append((at, name, min(L, 4 - at)))
def chime(b, at=0, down=False): WCH.bar(b, (f"R:{at:g} " if at else "") + f"{'D5' if down else 'C#5'}:{4 - at:g}")
def heart(b): HB.bar(b, "A4:0.25 R:0.5 A4:0.25 R:3")                               # ドクン、ドクン（照れた所だけ）
mel = lambda s, up=0: KB.mel(s, oct=3 + up)                                          # 1＝B3。歌は 7（A#3）〜 5'（F#5）

# ================= 歌 =================
BAD = []


def put(name, bars_s, segs):
    b0 = S.sc(name)[0]; lines = [x.strip() for x in bars_s.split("|")]; bars = list(range(b0, b0 + len(lines)))
    assert len(lines) == len(S.sc(name)), (name, len(lines), len(S.sc(name)))
    for x in lines: assert abs(sum(float(y.split(":")[1]) for y in x.split()) - 4) < 1e-6, (name, x)
    nn = sum(1 for x in " ".join(lines).split() if not x.startswith("R")); mm = sum(mora(t) for t in segs)
    if nn != mm: BAD.append((name, nn, mm, [mora(t) for t in segs]))
    ml = [x if x == "R:4" else mel(x) for x in lines]
    for b, m in zip(bars, ml):
        if m != "R:4": V.bar(b, m)
    LY.flow(bars, ml, "/".join(segs), name)


# 2026-11-29: はじめは4分音符の並びが多く、旋律のリズムが過去の曲と 84% 同じだった → 付点・食い・タイで書きかえた（音の数＝歌詞の数はそのまま）
DOWN1 = "5':1.5 4':0.5 3':0.5 2':1 1':0.5"; DOWN2 = "4':0.5 3':1 2':0.5 1':1.5 7:0.5"
put("さそう", f"{DOWN1} | 2':1.5 7:1 R:1.5 | {DOWN2} | 1':0.5 2':2 R:1.5 | 5':0.75 3':0.75 2':0.5 1':2 | R:0.5 7:2 R:1.5 | 4':0.5 3':0.5 2':1.5 1':0.5 7:1 | 1':2.5 R:1.5 | "
              f"{DOWN1} | 2':1.5 7:1 R:1.5 | {DOWN2} | 1':2.5 R:1.5 | 5':0.5 5':0.5 4':0.75 3':0.75 2':1.5 | 1':0.5 7:2 R:1.5 | 4':0.5 3':0.5 2':1.5 1':0.5 7:1 | 1':2.5 R:1.5",
    ["ねえあそぼうよ", "かおをみたまま", "いうんだって", "あいしてるって", "さきにてれたら", "まけなんだって", "かんたんでしょう", "わらってたのに"])      # 高い音から下りてくる
CH1 = ("R:0.5 1:0.5 6:1 1':0.5 3':1.5 | 2':3 R:1 | R:0.5 7:0.5 4':1.5 3':0.5 2':0.5 1':0.5 | 1':3 R:1 | "
       "R:0.5 2:0.5 1':1.5 2':0.5 3':1 | 4':3 R:1 | R:0.5 1:0.5 6:1.5 2':0.5 1':1 | 7:3 R:1")
put("サビ1", CH1, ["あいしてる", "なんかいでも", "いえるけど", "ほんとはね"])                                                         # 低い音から6度以上跳ぶ
put("A1", "R:1.5 1':0.5 1':1 2':1 | 3':1.5 2':0.5 1':2 | 7:0.5 1':1 2':2.5 | 5:3 R:1 | R:4 | R:1.5 3':0.5 3':1 4':1 | 5':1.5 4':0.5 3':2 | 2':0.5 3':1 4':2.5 | 3':3 R:1 | R:4 | "
          "R:1 1':0.5 2':0.5 3':2 | 3':1.5 2':0.5 1':2 | 1':0.5 2':1 3':2.5 | 7:3 R:1 | 1':0.75 2':0.75 1':0.5 2':2 | 1':3 R:1",
    ["じゃあつぎわたしのばん", "めをそらさないでいて", "あいしてるいわれたらむねがなる"])                                                # 5小節の句（5＋5＋6）
put("サビ2", "R:2.5 1:0.5 6:1 | 1':0.5 3':1 2':2.5 | R:2.5 7:0.5 4':1 | 3':0.5 2':1 1':2.5 | R:2.5 1':0.5 5':1 | 4':0.5 2':1 1':2.5 | R:2.5 5:0.5 1':1 | 2':0.5 1':1 2':2.5",
    ["あいしてる", "とかえすの", "わらうけど", "てがふるえ"])                                                                       # 小節のまん中から入る
put("静か1", "R:1.5 3':0.5 2':1 1':1 | 1':1.5 7:0.5 1':2 | 3':3 R:1 | R:1.5 2':0.5 1':1 7:1 | 1':1.5 2':0.5 3':2 | 1':3 R:1 | R:1.5 4':0.5 3':1 2':1 | 2':1.5 1':0.5 2':2 | 3':3 R:1 | "
             "R:1.5 5':0.5 4':1 2':1 | 3':1.5 2':0.5 1':2 | 1':3 R:1 | R:1.5 1':0.5 2':1 3':1 | 2':1.5 1':0.5 7:2 | 1':3 R:1 | R:4",
    ["ほんとうはずっと", "じょうだんじゃない", "いえないままの", "ことばがあるの", "きづいてほしい"])                                     # 3小節の句
put("サビ3", CH1, ["あいしてる", "かぞえきれず", "またいうよ", "まけないよ"])
put("静か2", "R:2 1':0.5 2':1.5 | 3':0.5 2':1 1':2.5 | R:2 3':0.5 4':1.5 | 5':0.5 4':1 3':2.5 | R:2 4':0.5 3':1.5 | 2':0.5 1':1 7:2.5 | R:2 1':0.5 2':1.5 | 1':0.5 7:1 1':2.5",
    ["でもねほら", "めがあえば", "わらえない", "どうしよう"])                                                                       # 小節のまん中から入る
put("本気", f"{DOWN1} | 2':1.5 7:1 R:1.5 | {DOWN2} | 1':2.5 R:1.5", ["ほんきのこえで", "いいかえすと"])                            # 高い音から下りてくる
put("B", "1':0.5 2':1 5':2.5 | 4':4 | 3':1.5 2':0.5 1':2 | 1':3 R:1 | 1':0.5 2':1 5':2.5 | 4':4 | 2':1.5 1':0.5 2':2 | 2':4",
    ["きみもあかくなる", "これじゃひきわけね"])                                                                                     # 4小節のばす長い句
put("サビ4", "5':0.75 4':0.75 3':0.5 2':2 | 1':3 R:1 | 5':0.5 3':1 2':0.5 1':2 | 7:3 R:1 | 4':0.75 3':0.75 2':0.5 1':2 | 2':3 R:1 | 5':0.5 4':1 3':0.5 2':2 | 7:3 R:1 | "
             "5':0.75 4':0.75 3':0.5 2':2 | 1':3 R:1 | 3':1.5 2':0.5 1':2 | 1':4",
    ["あいしてる", "ほんとだよ", "まけていい", "このあそび", "あいしてる", "だいすき"])                                                # 高い音から下りてくる
put("帰り道", "R:1.5 1':0.5 2':1 3':1 | 2':4 | R:1.5 3':0.5 2':1 1':1 | 7:4 | R:1 1':0.5 2':1.5 3':1 | 4':4 | R:1.5 3':0.5 2':1 1':1 | 1':3 R:1 | "
              "R:1 5':0.5 4':1 3':1.5 | 1':4 | R:1.5 2':0.5 3':1 2':1 | 3':3 R:1 | R:1 2':0.5 2':0.5 1':1 2':1 | 1':4 | R:4 | R:4",
    ["かえりみちのそら", "ふたりともまけた", "あしたもしようね", "あいしてる"])                                                        # 4小節のばす長い句。最後の2小節は楽器だけでテンポを落とす
assert not BAD, BAD


# ================= 伴奏 =================
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); root, rest = m[1], m[2]
    return root + ("sus4" if "sus4" in rest else "dim" if ("m7b5" in rest or "dim" in rest) else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")


def bass(b, pat="r---------------"):
    ch = S.chords[b]; r = low(ch, "E1"); root, third, fifth, sev, _ = G2.chord_info(simple(ch)); t3 = ((third - root) % 12) if third is not None else 7
    off = {"r": 0, "3": t3, "5": 7, "7": 10, "R": 12, "9": 14}; out = []; i = 0
    while i < 16:
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        out.append(f"R:{L * 0.25:g}" if pat[i] == "." else f"{N(r + off[pat[i]])}:{L * 0.25:g}" + ("!" if i % 8 == 0 else "")); i += L
    BASS.bar(b, " ".join(out))


def _ch(tracks, b, pat, center, n, acc=False):
    v = sorted(voice(S.chords[b], center, n))
    for j in range(n):
        out = []; i = 0
        while i < 16:
            L = 1
            while i + L < 16 and pat[i + L] == "-": L += 1
            out.append(f"R:{L * 0.25:g}" if pat[i] == "." else f"{N(v[j])}:{L * 0.25:g}" + ("!" if acc and i % 4 else "")); i += L
        tracks[j].bar(b, " ".join(out))


def saw(b, pat="x---------------", center=66): _ch(SAW, b, pat, center, 5, acc=True)
def pad(b, center=66): _ch(PAD, b, "x---------------", center, 3)
def ep(b, pat="x-------x-------", center=66): _ch(EP, b, pat, center, 4)


def swell(b):
    v = sorted(voice(S.chords[b], 68, 3))
    for j in range(3): SWELL[j].bar(b, f"{N(v[j])}:4")


def arp(b, k=0):
    """16分のかけ上がり（人間が気に入った「ピロピロピロピーン」）"""
    t = sorted(voice(S.chords[b], 75, 4)); u = t + [t[0] + 12, t[1] + 12]
    o = ([0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3], [0, 2, 1, 3, 2, 4, 3, 5, 4, 3, 2, 1, -1, -1, -1, -1], [0, 1, 2, 3, -1, -1, 2, 3, 4, 5, -1, -1, 4, 3, 2, 1])[k % 3]
    ARP.bar(b, " ".join("R:0.25" if x < 0 else f"{N(u[x])}:0.25" for x in o))


TR = [None]
_ss = sorted(G2.patterns("弾き語り風"), key=lambda p: (abs(p["テンポ"] - 210), -p["打数"]))
PGL, PGR = [p["id"] for p in _ss[0:4:2]], [p["id"] for p in _ss[1:5:2]]
GARP = ("0---1---2---1---", "0---2---1---2---", "0-1-2---1---2---", "2---1---0---1---")


def strum(b, i, right=True):
    c = simple(S.chords[b]); G2.play(SL, b, PGL[(i // 2) % 2], G2.low_shape(c, with_third=True), half=i % 2, human=0.6, single=False)
    if right: TR[0] = G2.triad(c, TR[0], top_lo=64, top_hi=71, groups=((2, 3, 4), (3, 4, 5))); G2.play(SR, b, PGR[(i // 2) % 2], TR[0], half=i % 2, human=0.6, single=False)


def garp(b, i):
    TR[0] = G2.triad(simple(S.chords[b]), TR[0], top_lo=64, top_hi=71, groups=((2, 3, 4), (3, 4, 5))); G2.arp(SR, b, GARP[i % 4], TR[0])


def alt(b, pat, step=0.5):
    """交互の刻み: 左ギター(g) → ベルのピアノ(e) → 右ギター(r) → プラック(p) を pat の文字の順に回す。pat の1文字＝step 拍（8分 0.5・16分 0.25）。'.'＝休み。
    音は和音の音を上から下へ順に。ギターは1本の弦だけを弾く（arp）。"""
    n = len(pat); assert abs(n * step - 4) < 1e-6, (pat, step)
    tones = sorted(voice(S.chords[b], 74, 4), reverse=True); k = 0; e_out, p_out, te, tp = [], [], 0.0, 0.0
    gl, gr = ["."] * 16, ["."] * 16
    c = simple(S.chords[b]); shL = G2.low_shape(c, with_third=True); TR[0] = G2.triad(c, TR[0], top_lo=64, top_hi=71, groups=((2, 3, 4), (3, 4, 5)))
    for s, ch in enumerate(pat):
        at = s * step
        if ch == ".": continue
        if ch in "gr":
            g = gl if ch == "g" else gr; q = int(at / 0.25); g[q] = str(k % 3)
            for z in range(q + 1, min(16, q + int(step / 0.25))): g[z] = "-"
        elif ch == "e":
            if at - te > 1e-6: e_out.append(f"R:{at - te:g}")
            e_out.append(f"{N(tones[k % 4])}:{step * 0.9:g}"); te = at + step * 0.9
        elif ch == "p":
            if at - tp > 1e-6: p_out.append(f"R:{at - tp:g}")
            p_out.append(f"{N(tones[k % 4] + 12)}:{step * 0.9:g}"); tp = at + step * 0.9
        k += 1
    if any(x != "." for x in gl): G2.arp(SL, b, "".join(gl), shL[-3:])
    if any(x != "." for x in gr): G2.arp(SR, b, "".join(gr), TR[0])
    if e_out: EPX.bar(b, " ".join(e_out + ([f"R:{4 - te:g}"] if 4 - te > 1e-6 else [])))
    if p_out: ARP.bar(b, " ".join(p_out + ([f"R:{4 - tp:g}"] if 4 - tp > 1e-6 else [])))


def fill(b, kind):
    if kind == 0: fill_cresc(D, b, 2, True)
    elif kind == 1: fill_cresc(D, b, 1, False)
    elif kind == 2: D.S[b] = D.S[b][:8] + "X.X..X.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25 A3:0.25! F3:0.5!")
    elif kind == 3: D.S[b] = D.S[b][:8] + "XX......"; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:2.5 C4:0.25 C4:0.25 A3:0.25 A3:0.25! F3:0.25! D3:0.25!")
    elif kind == 4: D.S[b] = D.S[b][:12] + "x.xX"; D.H[b] = D.H[b][:12] + "...."


# フック（歌なし・フックのシンセ）: 「あ・い・し・て・る」の5つの音を、照れて言い直すように半拍ずらしてくり返す。歌のサビとは別の形
HK = ("R:0.5 5:0.5 6:0.5 1':0.5 3':1 R:1", "2':0.5 1':0.5 R:3", "R:0.5 5:0.5 6:0.5 1':0.5 4':1 R:1", "3':0.5 2':0.5 R:3",
      "R:0.5 6:0.5 1':0.5 2':0.5 4':1 R:1", "3':1 2':0.5 1':0.5 R:2", "R:0.5 5:0.5 1':0.5 3':0.5 5':1.5 R:0.5", "#4':2 R:2",
      "R:0.5 5:0.5 6:0.5 1':0.5 3':1 R:1", "2':0.5 1':0.5 R:3", "3':1 2':1 1':2", "R:4")
def hook(b, line): HOOK.bar(b, mel(line, 1))                                        # 1＝B4

GM = Groove("twobeat")
NO = "................"
BM = ("r-r-r-r-5-r-R-r-", "r-r-r-r-r-5-R-5-", "r---r-r-5---r-r-", "r-r-5-r-R-r-3-5-")      # ベース（2ビート）: 8分で根音、ときどき5度とオクターブへ
BL = ("r-------5---R---", "r-----3-5-------", "r-------R---5-3-", "r---5---R-9-R-5-")
SOLO_PH = [p["id"] for p in sorted(G2.phrases(offbeat16=6, min_single=6), key=lambda p: (abs(p["テンポ"] - 210), p["id"]))[:6]]


def full(b, i, k=0, gtr=True):
    GM.drums(D, b, i + k); bass(b, BM[(i + k) % 4]); saw(b, GM.C[(i + k) % 4]); ep(b, ("x-------x-------", "x-----x---x-----")[i % 2])
    if gtr: strum(b, i + k)


def light(b, i):
    """静かな場面の軽い2ビート（キックは1拍め、スネアは3拍め、ハイハットは8分の裏）"""
    D.set(b, "X.......x.......", "........x.......", "..x...x...x...x.")


_last = [None]
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ソロ0":                                                    # 始まり: リードギターのソロ（ドラムとベースと広い和音）
        GM.drums(D, b, i); bass(b, BM[i % 4]); saw(b, "x---------------")
        if i % 2 == 0: _last[0] = G2.play_phrase(LS, b, SOLO_PH[i // 2], [simple(S.chords[b]), simple(S.chords[b + 1])], {11, 1, 3, 4, 6, 8, 10}, start=_last[0], lo=59, hi=80)
        if i == 0: crash(D, b, "C2", 4); fxh(b, 0, "impact", 2)
        if last: fill(b, 3); fxh(b, 2, "rev", 2)
    elif n == "さそう":                                                 # 歌が入る: 前半は軽く（右ギターの分散和音・ベース・パッド）、後半（9小節め）から2ビート
        if i < 8: light(b, i); garp(b, i); bass(b, BL[i % 4]); pad(b, 64)
        else: full(b, i, gtr=i >= 12); (i < 12 and garp(b, i))
        if i == 8: crash(D, b, "C2", 4)
        if i == 15: fill(b, 0); fxh(b, 0, "riser", 4)
    elif n in ("サビ1", "サビ2", "サビ3"):                              # サビ: 全員の2ビート。「あいしてる」の頭にきらめき。区切りに交互の刻み
        k = {"サビ1": 0, "サビ2": 1, "サビ3": 2}[n]
        full(b, i, k=k, gtr=i % 4 != 3)                                  # 交互の刻みの小節は、ギターも刻みに回る
        if i % 4 == 3: alt(b, ("g.e.r.p.", "gerpgerp", "g.e.rprp")[k] if i == 7 else "....gerp")
        else: arp(b, i + k) if i % 2 == 1 else None
        if i % 4 == 0: crash(D, b, "C2", 4)
        if i == 0: fxh(b, 0, "impact", 2); fxh(b, 0.5, "kira", 1)
        if i == 4: fxh(b, 0, "kira", 1)
        if last: fill(b, (2, 0, 3)[k]); fxh(b, 2, "rev", 2) if n != "サビ3" else fxh(b, 3, "glitch", 0.5)
    elif n == "にせ立ち上げ":                                          # にせの立ち上げ: 交互の刻みとスネアがふえて上がっていく … と見せて、最後の2小節で下がる音とともに静かになる
        if i < 6:
            alt(b, ("g.e.r.p.", "g.e.r.p.", "gerpgerp", "gerpgerp", "gerpgerpgerpgerp", "gerpgerpgerpgerp")[i], step=0.5 if i < 4 else 0.25)
            bass(b, ("r-------r-------", "r-------r-------", "r---r---r---r---", "r---r---r---r---", "r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-r-r-")[i])
            D.set(b, "X...X...X...X...", ("....x.......x...", "....x.......x...", "x...x...x...x...", "x.x.x.x.x.x.x.x.", "x.x.x.x.xxxxxxxx", "xxxxxxxx........")[i], NO); swell(b)
            if i == 2: fxh(b, 0, "riser", 4)
            if i == 5: fxh(b, 2, "down", 2)
        else:
            pad(b, 62); bass(b, "r---------------"); chime(b, 0, down=True) if i == 6 else None
    elif n == "A1":                                                     # A: ベースが歌い、右ギターの分散和音。ドラムは軽い2ビートから
        light(b, i); garp(b, i); bass(b, BL[(i + 1) % 4]); pad(b, 64)
        if i >= 10: ep(b, ("x-------x-------", "x-----x---x-----")[i % 2])
        if i == 4: heart(b)
        if i == 9: fill(b, 4)
        if last: fill(b, 0); fxh(b, 2, "rev", 2)
    elif n == "静か1":                                                  # 静かな場面（本音）: パッド・ベルのピアノ・ウインドチャイム。照れた所で心臓の音
        pad(b, 64); bass(b, BL[i % 4] if i >= 3 else "r---------------"); ep(b, "x---------------", 64)
        if i >= 6: D.set(b, "X.........X.....", NO, "..x...x...x...x.")
        if i in (0, 9): chime(b, 0)
        if i in (2, 5, 14): heart(b)
        if last: fill_cresc(D, b, 1, False); fxh(b, 2, "rev", 2)
    elif n == "フック":                                                 # 歌なしのフック: フックのシンセと交互の刻み（8分 → 終わりは16分）
        full(b, i, k=1, gtr=False); hook(b, HK[i])
        alt(b, *(("gerpgerp", 0.5) if i < 8 else (("g.e.r.p.", 0.5), ("gerpgerpgerpgerp", 0.25), ("gerpgerpgerpgerp", 0.25), ("gerpgerp........", 0.25))[i - 8]))
        if i % 4 == 0: crash(D, b, "C2", 4)
        if i == 0: fxh(b, 0, "impact", 2)
        if i == 6: fxh(b, 0, "kira", 1)
        if last: D.set(b, "X.......X.......", "X.......X.......", NO); fxh(b, 2, "riser", 2)
    elif n == "静か2":                                                  # 静かな場面: 目が合うと笑えない。心臓の音とベルのピアノ
        pad(b, 62); ep(b, "x-------x-------", 64); bass(b, "r---------------" if i < 4 else BL[i % 4]); light(b, i) if i >= 4 else None
        if i in (1, 3, 5): heart(b)
        if last: fill(b, 1); fxh(b, 2, "rev", 2)
    elif n == "本気":                                                   # 本気の声: 全員が戻る（ギターは左だけ）
        full(b, i, k=2, gtr=True); (i == 0 and crash(D, b, "C2", 4)); (i == 0 and fxh(b, 0, "impact", 2))
        if last: fill(b, 4)
    elif n == "B":                                                      # B: 長い句。ふくらむ和音とパッド。後半は交互の刻み（8分）で引き分けへ
        pad(b, 66); swell(b); bass(b, BL[i % 4]); light(b, i)
        if i >= 4: alt(b, "g.e.r.p." if i < 6 else "gerpgerp")
        if i == 6: fxh(b, 0, "riser", 8)
        if last: fill(b, 0); fxh(b, 2, "rev", 2)
    elif n == "サビ4":                                                  # 最後のサビ: いちばん大きく。かけ上がりも休まず
        full(b, i, k=3); arp(b, i)
        if i % 4 == 0: crash(D, b, "C2", 4)
        if i in (0, 8): fxh(b, 0, "impact", 2); fxh(b, 0.5, "kira", 1)
        if i in (3, 7): fill(b, 4)
        if last: fill(b, 3); fxh(b, 3, "glitch", 0.5)
    elif n == "ドロップ":                                               # ドロップ: 広い和音の刻みと、16分の交互の刻み。低く落ちる音で入る
        GM.drums(D, b, i + 2); bass(b, BM[(i + 1) % 4]); saw(b, "x--x--x-x--x--x-" if i % 2 == 0 else "x-x-x--x-x-x-x--"); swell(b)
        if not last: alt(b, "gerpgerpgerpgerp" if i % 2 else "gerpgerp", step=0.25 if i % 2 else 0.5)
        if i == 0: fxh(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if i == 4: fxh(b, 0, "kira", 1); crash(D, b, "C2", 4)
        if last: D.set(b, "X...............", "X...............", NO); fxh(b, 1, "glitch", 0.5); fxh(b, 2, "rev", 2)
    elif n == "帰り道":                                                  # 帰り道: 前半は静か（分散和音とパッド）、9小節めから2ビートが戻る。最後の2小節はテンポを落として主和音
        if i < 8:
            pad(b, 64); garp(b, i); bass(b, BL[(i + 2) % 4]); light(b, i) if i >= 4 else None
            if i == 0: chime(b, 0)
        elif i < 14:
            full(b, i, gtr=i >= 10)
            if i == 8: crash(D, b, "C2", 4); fxh(b, 0, "kira", 1)
        else:
            ep(b, "x---------------", 64); pad(b, 64); bass(b, "r---------------")
            if i == 14: crash(D, b, "C2", 4); c_ = simple(S.chords[b]); SR.bar(b, "D---------------", G2.triad(c_, TR[0], top_lo=64, top_hi=71, groups=((2, 3, 4), (3, 4, 5))), feel="down"); chime(b, 0)
            if i == 15: fxh(b, 0, "kira", 1)

for b, hits in FXH.items():
    out, t = [], 0.0
    for at, name, L_ in sorted(hits):
        if at < t - 1e-6: continue
        if at - t > 1e-6: out.append(f"R:{at - t:g}")
        out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
    if 4 - t > 1e-6: out.append(f"R:{4 - t:g}")
    if hits: FXT.bar(b, " ".join(out))
SL.end(S.nb); SR.end(S.nb); LS.end(S.nb)
S.fade_out = 0
S.desc = ("仮: 重音テトのカワイイ・フューチャーベース（210・ロ長調・約2分56秒）。「あいしてる」と言い合って先に照れたほうが負けの遊び。冗談のふりをした本音が、最後に引き分けになる。"
          "音源は「透過率100%」と同じ。リードギターのソロで始まり、テンポを落として終わる。交互の刻み（左ギター・ベルのピアノ・右ギター・プラック）と、照れた所の心臓の音。自作")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import *
path = sys.argv[1]
humanize(path, "シンセのかけ上がり（矩形波のプラック）", mid=90, down=12, up=10, seed=46)
js = load(path); print("  ギターの強さ:", SL.velocity(js) + SR.velocity(js) + LS.velocity(js)); save(path, js)
if VOCAL:
    backing(path, 0.9)
    remark(path, S, std_mark(("chorus",)))
    remark(path, S, lambda x: x["mark"].replace("!", "").replace("?", ""))
    vocal_polish(path, S, {"intro": 8, "verse": 8, "pre": 12, "chorus": 16, "bridge": 6, "outro": 6, "break": 8, "drop": 8}, scoop=0.06, slash=0.25, vib_min_beats=1.5, vib_start=0.45, auto=0.6, breaths=0.0)
    harmony(path, S, [("サビ4", 0, None, KB)], vol=0.2)
    voice_by_scene(path, S, {}, default="cute", tweak={"cute": {"formant": 1.15, "consonant": 2.0, "glide": 0.7, "legato": 0.0, "eq": [["peak", 220, 0.8, 1], ["peak", 1600, 1.2, 0], ["peak", 2600, 2.0, 4], ["hshelf", 6500, 0.7, 10]], "deess": -5.0}})
    sing_ends(path, S, human=0.3)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0; v["throw"] = 0.0     # v4: 210 では句の終わりのやまびこが次の句に重なるので外す
    js["vocalLevel"] = round(js.get("vocalLevel", 0.6) * 0.75, 3)                                   # v4: 伴奏だけのサビは 7.22 点なのに、歌が入ると 6.4 点に下がった → 歌を少し下げる
    save(path, js)
js = load(path); drum_center(js)
if VOCAL:                                                                           # 歌のあるサビは、広い和音とかけ上がりを 0.8 倍（透過率100% と同じ）
    for p_ in js["parts"]:
        if "広い和音" in p_["role"] or "かけ上がり" in p_["role"]:
            g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
            for name in ("サビ1", "サビ2", "サビ3", "サビ4"):
                for b in S.sc(name): g[b] = round(g[b] * 0.8, 4)
            p_["barGain"] = g[:S.nb]
js["guitarWobble"] = False
GM.apply(js)
js["rit"] = {"bar": S.nb - 2, "bars": 2, "to": 0.6, "aTempo": False}                # 終わり方: 最後の2小節でテンポを落とす（歌は その前に終わっている）
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]   # 歌の版: 歌をなぞるリードはパートごと外す
save(path, js)
# v3: 曲の中のサビは 6.2〜6.7 点なのに、サビだけ切り出して書き出すと 7.69 点。サビが曲全体より 1.5dB ほど大きく、書き出しの仕上げ（-13.5 LUFS にそろえるリミッター）で
#   押しつぶされていた（あとから final_gain で下げても直らなかった＝v2）。全員の場面は、書き出す前に全パートを 0.8 倍（約 -2dB）にしてから仕上げる
js = load(path); LOUD = ("ソロ0", "サビ1", "サビ2", "サビ3", "サビ4", "本気", "フック", "ドロップ")
for p_ in js["parts"]:
    g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
    for name in LOUD:
        for b in S.sc(name): g[b] = round(g[b] * 0.8, 4)
    for b in S.sc("さそう")[8:] + S.sc("帰り道")[8:14]: g[b] = round(g[b] * 0.85, 4)
    p_["barGain"] = g[:S.nb]
save(path, js)
