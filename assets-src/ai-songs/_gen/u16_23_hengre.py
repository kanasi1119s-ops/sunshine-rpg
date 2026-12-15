# U16-23「パンくずの星座」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…クラウン＆チャイム、グレーテル＆ヘンゼルはセットにしましょう。」
#   → 13曲め（ヘンゼル＆グレーテル・2人で1曲）。2026-12-15 歌詞と表を見せ、「辞書混ぜながら、ヘンゼルの要素に使えそうな点を入れましょう」（Numb の構成を調べたあと）。
#   前奏の音: 根本から作り直した芯のあるシンセ（kfbCoreReso）に空間系の FX。旋律は試しの「案3（3つ割りのずれ）」を少しのばした形（人間「これグレーテルにつかって作ってみて」）。
#   黒い服のヘンゼルと白い服のグレーテル。同じ顔でちがう声。森で消息を絶った2人が、落とした光の粒をたどって帰り道を探す。
# 眠れない辞書の曲調: 歌もののポップロック・まっすぐな8分・辞書の音色（nikke_tone）。106・ト短調。
# Numb（リンキン・パーク）を調べて取り入れた考え方（旋律と和音は写さない）:
#   ①4つの和音を最後まで回す（Gm9 → E♭maj7 → Cm9 → D7。自作の並び）。場面は強さと楽器の数だけで変える
#   ②前奏の音を曲の顔にする（芯のあるシンセのフック）
#   ③静かな前奏 → 全員で鳴らす4小節（キッカー）→ 引いた A → 重いサビ（キッカーと同じ強さ）
#   ④ブリッジで落としてから、最後のサビを最大に　⑤終わりは前奏の音に戻って短く止める（フェードアウトしない）
# ふたりの声: 声は1種類（キュート）。A は行ごとに左右に分けて交互に歌う（黒＝左・白＝右）。サビは真ん中で声を重ねる。
# この曲だけの FX: 落とした光の粒（小さく高いベル・場所を決めて少しだけ）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")
ALT = _os.environ.get("ALT") == "1"      # v5（2026-12-15 人間「辞書を主体にオルタナティブロックな感じにしてみて欲しい」）: 静かな A と、歪んだギターで爆発するサビの差（オルタナの「静→轟」）

S = Song("99", "u16-23-hengre", "パンくずの星座（仮）", "Constellation of Crumbs", 106, 4, "G", "minor", "眠れない辞書の曲調の歌もの（106・ト短調・4つの和音を回す）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

LOOP = ["Gm9", "Ebmaj7", "Cm9", "D7"]
def loop(n, last=None):
    c = (LOOP * (n // 4 + 1))[:n]
    if last: c[-1] = last
    return c
CH = {"前奏": loop(4), "キッカー": loop(4), "A1": loop(16), "B1": loop(8), "サビ1": loop(16), "キッカー2": loop(4), "A2": loop(8), "B2": loop(8),
      "サビ2": loop(16), "ブリッジ": loop(16), "ラスサビ": loop(16, "Gm9"), "終わり": loop(4, "Gm9")}
if PREVIEW: CH = {k: v for k, v in CH.items() if k in PREVIEW.split(",")}
KIND = {"前奏": "intro", "キッカー": "solo", "A1": "verse", "B1": "pre", "サビ1": "chorus", "キッカー2": "solo", "A2": "verse", "B2": "pre",
        "サビ2": "chorus", "ブリッジ": "bridge", "ラスサビ": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {7, 9, 10, 0, 2, 3, 5, 6}

# ================= 旋律 =================
T = {2: ["x:1 x:3", "R:2 x:1 x:1"],
     3: ["x:1 x:1 x:2", "R:1 x:1 x:0.5 x:1.5", "R:2 x:0.5 x:0.5 x:1"],
     4: ["x:0.5 x:0.5 x:1 x:2", "R:1 x:0.5 x:0.5 x:1 x:1", "R:0.5 x:0.5 x:1 x:0.75 x:1.25"],
     5: ["x:0.5 x:0.5 x:0.5 x:0.5 x:2", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:0.75 x:0.25 x:1 x:0.5 x:1.5", "R:0.5 x:0.5 x:0.5 x:1 x:0.5 x:1"],
     6: ["x:0.5 x:0.5 x:0.5 x:0.5 x:1 x:1", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.75 x:0.25 x:0.5 x:0.5 x:1 x:1", "R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1"],
     7: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.75 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:1"],
     8: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.75 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5"]}
def line(pitches, k, seed):
    ps = pitches.split(); t = T[len(ps)]; tmpl = t[(k * 3 + seed) % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, seed): return [line(p, k, seed) for k, p in enumerate(rows)]
P_A1 = ["D4 D4 F4 G4 F4 D4", "G4 Bb4 G4 F4 G4", "C4 Eb4 G4 F4 Eb4 C4", "A4 C5 A4 F#4 A4",
        "D4 F4 G4 Bb4 A4 G4 F4", "G4 Bb4 C5 D5 C5 Bb4 G4", "Eb4 G4 F4 Eb4 D4 C4", "D4 F#4 A4 C5 A4",
        "D4 D4 F4 G4 Bb4 A4", "Bb4 Bb4 G4 Eb4 F4 G4", "C4 Eb4 G4 Bb4 G4 F4 Eb4", "C5 A4 F#4 D4 F#4 A4",
        "G4 G4 Bb4 D5 C5 Bb4", "Bb4 G4 Eb4 F4 G4 Bb4 C5", "C5 Bb4 G4 Eb4 G4 F4", "F#4 A4 C5 Bb4 A4"]
P_B1 = ["Bb4 Bb4 C5 D5 C5 Bb4", "G4 Bb4 Eb5 D5 C5 Bb4", "C5 C5 Eb5 D5 C5 Bb4 G4", "A4 C5 D5 C5 A4",
        "Bb4 D5 F5 Eb5 D5 Bb4", "C5 D5 Eb5 F5 Eb5", "Eb5 C5", "A4 C5 D5 Eb5 F#5"]
P_C = ["D5 D5 F5 D5 C5 Bb4 D5", "Eb5 D5 C5 Bb4 G4 Bb4", "C5 Eb5 F5 Eb5 D5 C5 Bb4", "A4 C5 D5 F#5 D5 C5",
       "Bb4 Bb4 D5 F5 F5 Eb5 D5 Bb4", "G4 Bb4 Eb5 F5 Eb5 D5 Bb4", "C5 Eb5 D5 C5", "D5 C5 A4 F#4 G4",
       "D5 F5 D5 Bb4 A4 G4", "G4 Bb4 Eb5 D5 C5 Bb4", "C5 C5 D5 Eb5 F5 Eb5 D5", "D5 F#5 D5 C5 A4 F#4",
       "Bb4 Bb4 D5 F5 F5 Eb5 D5 Bb4", "G4 Bb4 C5 Bb4 G4", "Eb5 D5", "C5 A4 F#4 A4 D5"]
P_L = P_C[:8] + ["D5 F5 D5 Bb4 A4 G4 Bb4", "G4 Bb4 Eb5 D5 C5 Bb4", "C5 C5 D5 Eb5 F5 Eb5 D5", "D5 F#5 D5 C5 A4 F#4 A4",
                 "Bb4 D5 F5 Eb5 D5", "C5 Bb4 G4 Bb4 C5", "Eb5 D5 C5 Bb4", "Bb4 A4 Bb4 G4"]
P_A2 = ["D4 F4 G4 Bb4 A4 G4 F4", "G4 Bb4 G4 Eb4 F4", "C4 Eb4 G4 F4 Eb4 D4 C4", "D4 F#4 A4 C5 A4",
        "Bb4 Bb4 D5 C5 Bb4 A4 G4", "G4 G4 Eb4 F4 G4 Bb4 G4", "C5 Bb4 G4 F4 Eb4 F4 G4", "A4 C5 D5 C5 A4"]
P_B2 = ["Bb4 Bb4 A4 G4 A4 Bb4", "G4 Bb4 Eb5 D5 C5", "C5 C5 Eb5 D5 C5 Bb4 G4", "A4 C5 D5 C5 A4 F#4",
        "Bb4 D5 F5 Eb5 D5 C5 Bb4", "C5 D5 Eb5 F5 Eb5 D5 C5", "Eb5 C5", "D5 Eb5 F#5 D5"]
P_BR = ["D4 D4 F4 G4 A4 Bb4 G4", "G4 F4 Eb4 D4 Eb4", "C4 Eb4 G4 Bb4 G4 F4", "F#4 A4 C5 D5 C5 A4",
        "D5 D5 Bb4 A4 G4 F4", "Eb4 F4 G4 Bb4 G4", "C5 Bb4 G4 Eb4", "D4 F#4 A4"]
# フック（芯のあるシンセ。案3＝付点8分ごとに打って4拍に3つ割りがずれる形を、少しのばした版。ト短調へ移した）
HOOK = ["G5:0.5%110 R:0.25 Bb5:0.5%80 R:0.25 D6:0.5%100 R:0.25 C6:0.5%80 R:0.25 Bb5:0.75%95 R:0.25",
        "G5:0.5%110 R:0.25 Bb5:0.5%80 R:0.25 G5:0.5%95 R:0.25 F5:0.5%75 R:0.25 D5:1%90",
        "Eb5:0.5%110 R:0.25 G5:0.5%80 R:0.25 C6:0.5%100 R:0.25 Bb5:0.5%80 R:0.25 G5:0.75%95 R:0.25",
        "F#5:0.5%110 R:0.25 A5:0.5%80 R:0.25 D6:0.5%105 R:0.25 C6:0.5%85 R:0.25 A5:1%95"]
HOOK_END = HOOK[3][:HOOK[3].rindex("A5")] + "A5:1%95"
LAST = "G5:0.5%110 R:0.25 Bb5:0.5%80 R:0.25 D6:0.5%100 R:0.25 G6:2%95"
MEL = {"前奏": ["R:4"] * 4, "キッカー": ["R:4"] * 4, "A1": mel(P_A1, 0), "B1": mel(P_B1, 1), "サビ1": mel(P_C, 0), "キッカー2": ["R:4"] * 4,
       "A2": mel(P_A2, 2), "B2": mel(P_B2, 0), "サビ2": mel(P_C, 2), "ブリッジ": mel(P_BR, 1) + ["R:4"] * 8, "ラスサビ": mel(P_L, 1), "終わり": ["R:4"] * 4}
MEL = {k: v for k, v in MEL.items() if k in CH}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v), len(CH[_k]))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

CH1 = ["ひかりをまいて", "もりをぬけて", "ふたつのかげが", "ひとつになる", "はぐれないように", "こえをかさねて", "かえるよ", "あのばしょへ",
       "くらいそらに", "みちしるべを", "ちいさなつぶで", "えがいていく", "だれかがみつけて", "くれたなら", "また", "あえるから"]
LYR = {"A1": ["くろいそでと", "しろいそで", "おなじかおで", "ちがうこえ", "ひとりがいえば", "ふたりのことば", "そうおもうの", "わたしたち",
              "もりのおくへ", "きえたひから", "だれもなまえを", "よびはしない", "おとしてきた", "ひかりのかけら", "かえりみちを", "おぼえてる"],
       "B1": ["まようときは", "てをつないで", "かたほうだけじゃ", "あるけない", "こわいよるも", "はんぶんこ", "ほら", "ふたりなら"],
       "サビ1": CH1, "サビ2": CH1,
       "A2": ["あまいにおいの", "わなのいえ", "わらうふりして", "みぬいてた", "しろはやさしく", "くろはするどく", "ふたつそろえば", "こわくない"],
       "B2": ["ほどけそうな", "ゆびさきを", "もういちどだけ", "つよくにぎる", "ちがうからこそ", "ひとつになれる", "ねえ", "きこえる"],
       "ブリッジ": ["もしもどちらか", "はぐれても", "もうひとりが", "よびつづける", "くらいもりの", "まんなかで", "なまえを", "ふたつ"],
       "ラスサビ": CH1[:8] + ["ひかりのつぶが", "よあけになる", "ふたりのこえで", "とびらをあける", "ただいまを", "いえるまで", "かえろう", "ふたりで"]}
BAD = [(_k, _j, _w) for _k, _v in LYR.items() if _k in MEL for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("ぱんくず" in w or "せいざ" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

def phrase(s, mode):
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode == "soft" and not on: mk = mk or ","
        out.append(f"{n}:{m[2]}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "soft", "pre": "soft", "chorus": "chorus", "intro": "fan", "solo": "fan", "bridge": "soft", "outro": "soft"}

# ================= 楽器（辞書の音色＋曲の顔の「芯のあるシンセ」） =================
LEAD = NT.lead(S, lp=4800, bright=0.4)
KL, KR = NT.piano(S)
PAD = NT.pad(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2231), G2.Strummer(GR, S, 2232)
if ALT:                                                                            # 歪んだギター（見本3・メロディックパンクの歪み。ラピで使った音作り）を左右に。A は辞書のクリーンのまま
    GT3_FX = [{"type": "eq", "low": 0, "mid": -2.5, "midHz": 300, "high": 0}, {"type": "eq", "low": 0, "mid": 1.5, "midHz": 1000, "high": -1.5},
              {"type": "peq", "freq": 3200, "gain": -2.5, "q": 1.4}, {"type": "hshelf", "freq": 5500, "gain": -3}, {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6}]
    DGL, DGR = NT.guitars(S, sample=3, gainDb=-9, drive=0.22, fx=GT3_FX)
    DL, DR_ = G2.Strummer(DGL, S, 2235), G2.Strummer(DGR, S, 2236)
def dist(b, pl, pr):
    if not ALT: return
    c = simple(S.chords[b]); shp = G2.low_shape(c, with_third=False)            # パワーコード（3度なし）で太く
    if pl: DL.bar(b, pl, shp, feel=16)                                          # 8分の全部ダウン（16分の格子で表の音だけ）
    if pr: DR_.bar(b, pr, shp, feel=16)
ST_ROCK = ("D-D-D-D-D-D-D-D-", "D-D-D-D-D-D-D-Du")
BROCK = (("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 0 0"), ("x-x-x-x-x-x-x-x-", "0 0 0 0 4 4 2 2"))
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.018, pan=0, reverb=0.3)
SPACE = lambda mix, size: [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 300}, {"type": "widen", "mix": 0.8}]
HK = S.track("曲の顔: 芯のあるシンセのフック", "lead", patch="kfbCoreReso", volume=0.075, pan=0.0, reverb=0.4, fx=SPACE(0.4, 3.0))
HKL = S.track("曲の顔: 芯のあるシンセ（1オクターブ下の重ね）", "lead", patch="kfbCoreReso", volume=0.045, pan=0.0, reverb=0.35, fx=SPACE(0.35, 2.8))
HKP = [S.track(f"芯のあるシンセの和音{i + 1}", "pad", patch="kfbCoreReso", volume=0.016, pan=0.0, reverb=0.5, fx=SPACE(0.5, 3.4)) for i in range(3)]
EP = [S.track(f"Kawaii のエレピ（12）{i + 1}", "keys", patch="kfbProEP", volume=0.03, pan=(-0.2, 0.0, 0.2)[i], reverb=0.35,        # v3（2026-12-15 人間「グレーテルにkawaiiの12を足してみて」）
               fx=[{"type": "filter", "kind": "highpass", "freq": 200, "q": 0.6}, {"type": "hshelf", "freq": 6000, "gain": -2},
                   {"type": "plate", "mix": 0.3, "size": 2.6, "tone": -0.2, "predelay": 20, "lowcut": 300}, {"type": "widen", "mix": 0.6}]) for i in range(3)]
def ep(b, kind):
    v = sorted(voice(S.chords[b], 64, 3))
    pat = {"dot": "R:0.5 ?:0.5 R:0.25 ?:0.5 R:0.25 ?:0.5 R:0.5 ?:1", "push": "?:1.5 R:0.5 ?:0.75 R:0.25 ?:1", "long": "?:4"}[kind]
    for j, t in enumerate(EP): t.bar(b, pat.replace("?", N(v[j])))
GLOW = S.track("FX: 落とした光の粒", "keys", patch="kfbOdinGlassybell", volume=0.012, pan=0.3, reverb=0.5,
               fx=[{"type": "filter", "kind": "highpass", "freq": 1200, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5}, {"type": "hshelf", "freq": 7000, "gain": -4},
                   {"type": "plate", "mix": 0.4, "size": 3.0, "tone": -0.3, "predelay": 20, "lowcut": 800}, {"type": "widen", "mix": 0.85}])
def down(s): return " ".join(x if x.startswith("R") else N(midi(x.split(":")[0].split("%")[0]) - 12) + ":" + x.split(":")[1] for x in s.split())
def hook(b, i, low=False, end=False):
    s = HOOK_END if end else HOOK[i % 4]
    HK.bar(b, s)
    if low: HKL.bar(b, down(s))
def hk_chords(b):
    v = sorted(voice(S.chords[b], 55, 3))
    for j, t in enumerate(HKP): t.bar(b, "?:0.5 R:0.25 ?:0.5 R:0.25 ?:0.5 R:0.25 ?:0.5 R:0.25 ?:1".replace("?", N(v[j])))
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def strum(b, pl, pr, fe=8):
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=75, groups=((2, 3, 4), (3, 4, 5)))
    fl = 16 if pl in ST_DOT else fe; fr = 16 if pr in ST_DOT else fe                   # 3つ割りの型は16分で振る
    if pl: SL.bar(b, pl, sh_open(b), feel=fl)
    if pr: SR.bar(b, pr, TRI[0], feel=fr)
def bnote(b, lo=33):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); return lo + ((PCX[bn] - lo) % 12)
def bline(b, pat, steps, lo=33):
    ch = S.chords[b]; r = bnote(b, lo)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x") + pat.count("X")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
def kl(b, kind):
    r = bnote(b, 43); f = r + 7
    KL.bar(b, {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2", "dot": f"{N(r)}:0.75 R:0.25 {N(r)}:0.5 {N(f)}:1 R:0.5 {N(r)}:1"}[kind])
ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")
ST_SP = ("D-------D-u-----", "D---D-------D-u-")
ST_DOT = ("D--u--D--u--D---", "D--u--D--u--D-d-")                       # 3つ割り（フックと同じ付点8分の刻み）
ARP = ("0-3-1-4-2-4-3-1-", "1---3-0-2---4-2-", "0-2-4-3---1-3-2-")
BA = (("x-----x-x-------", "0 0 4"), ("x--x--x---x-----", "0 4 0 2"))
BB = (("x---x---x---x-x-", "0 0 2 0 4"), ("x-x---x-x---x---", "0 2 0 4 2"))
BCH = (("x--x--x-x--x--x-", "0 0 4 0 0 2 0"), ("x--x--x-x-x-x-x-", "0 0 4 0 2 4 2 0"))
LIB = Library(seed=2230)
DR = {}
def fitd(name, n, kind, **c):
    if name not in CH: return
    try: DR[name] = LIB.fit(n, kind=kind, bpm=106, sources=["GMD"], **c)
    except Exception: DR[name] = LIB.fit(n, kind=kind, bpm=106, **c)
fitd("A1", 16, "verse", dynamics="soft"); fitd("A2", 8, "verse", need_ride=True); fitd("B1", 8, "pre"); fitd("B2", 8, "pre")
fitd("サビ1", 16, "chorus"); fitd("サビ2", 16, "chorus"); fitd("ラスサビ", 16, "chorus", dynamics="hard")
KICK_BAR = [dict(k="X.....X...X.....", s="....X.......X...", h=NO, t=NO, c="c.r.r.r.r.r.r.r."), dict(k="X.....X.X.......", s="....X.......X..X", h=NO, t=NO, c="r.r.r.r.r.r.r.r."),
            dict(k="X.....X...X.....", s="....X.......X...", h=NO, t=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....X...X.....", s="....X...X.X.XXXX", h=NO, t="............1.2.", c="r.r.r.r.........")]
def crash(bar): return {**bar, "c": "c" + bar["c"][1:]}
GR_ = _rnd.Random(2233)
def glow(b, n=2):
    t = sorted(voice(S.chords[b], 86, 3)); ev = sorted(GR_.sample(range(0, 16, 2), n))
    out = []; pos = 0
    for p in ev:
        if p > pos: out.append(f"R:{(p - pos) / 4:g}")
        out.append(f"{N(GR_.choice(t))}:0.5"); pos = p + 2
    if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
    GLOW.bar(b, " ".join(out))

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR and ln != "R:4":
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n in DR: put_bar(D, b, DR[n][i])
    if n == "前奏":                                         # 静か: 曲の顔のフックだけ、後ろに薄い広がり
        hook(b, i); held(PAD, b, 62, "?:4") if i >= 2 else None
        if i == 3: RIS.bar(b, "G4:4")
    elif n in ("キッカー", "キッカー2"):                         # 全員で4小節（フックを1オクターブ下でも重ね、3つ割りでかき鳴らす）
        hook(b, i, low=True); hk_chords(b); strum(b, ST_DOT[i % 2], ST_8[i % 2]); bline(b, *(BROCK if ALT else BCH)[i % 2]); kl(b, "dot"); held(PAD, b, 64, "?:4")
        dist(b, ST_ROCK[i % 2], ST_ROCK[(i + 1) % 2])
        put_bar(D, b, KICK_BAR[i])
    elif n in ("A1", "A2"):                                 # 引いて近い: 分散和音・ベースはまばら。光の粒がぽつぽつ
        SR.arp(b, ARP[i % 3], sh_open(b)); bline(b, *BA[i % 2]); kl(b, "long" if n == "A1" and i < 8 else "half")
        if n == "A1" and i >= 8: SL.arp(b, ARP[(i + 1) % 3], sh_open(b))
        if n == "A2": held(PAD, b, 64, "?:4")
        if i % 8 == 6: glow(b)
        if (n == "A1" and i >= 4) or n == "A2": ep(b, "dot")                   # A: エレピが3つ割りで、すき間に答える
    elif n in ("B1", "B2"):                                 # だんだん強く
        strum(b, ST_SP[i % 2] if i < 4 else ST_8[i % 2], ST_8[(i + 1) % 2] if i >= 4 else None); bline(b, *BB[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        if i == L - 2: RIS.bar(b, "G4:8")
        ep(b, "push")
        if i >= 4: dist(b, "D-------D-------", "D-------D---D---")             # B の後半: 歪みがのばしで入ってためる
    elif n in ("サビ1", "サビ2", "ラスサビ"):                    # 重く広い（キッカーと同じ強さ）。ラスサビの後半はフックが歌のうしろで鳴る
        strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); bline(b, *(BROCK if ALT else BCH)[i % 2]); kl(b, "half"); held(PAD, b, 66, "?:4"); held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,")
        dist(b, ST_ROCK[i % 2], ST_ROCK[(i + 1) % 2])                           # サビ: 歪んだギターの8分で爆発（辞書のクリーンは上で鳴りつづける）
        if i == 0: put_bar(D, b, crash(DR[n][0]))
        if n == "ラスサビ" and i >= 8: hook(b, i); hk_chords(b)
        ep(b, "push")
        if i % 8 == 7: glow(b, 1)
    elif n == "ブリッジ":                                     # 前半: いちばん静か（芯のあるシンセの和音と声だけ）→ 後半: フックが戻り、登っていく
        if i < 8:
            held(HKP, b, 55, "?:4"); KL.bar(b, f"{N(bnote(b, 43))}:4") if i >= 4 else None
            ep(b, "long") if i >= 2 else None
            if i % 4 == 3: glow(b, 1)
        else:
            j = i - 8; hook(b, j, low=j >= 4); hk_chords(b); held(PAD, b, 64, "?:4"); bline(b, *BB[j % 2]); kl(b, "half")
            strum(b, ST_SP[j % 2] if j < 4 else ST_DOT[j % 2], None if j < 4 else ST_8[j % 2])
            put_bar(D, b, [dict(k="X.......X.......", s=NO, h="x...x...x...x...", t=NO, c=NO), dict(k="X.......X.......", s="........X.......", h="x...x...x...x...", t=NO, c=NO),
                           dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO), dict(k="X...X...X...X...", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO),
                           dict(k="X...X...X...X...", s="..X...X...X...X.", h="x.x.x.x.x.x.x.x.", t=NO, c=NO), dict(k="X...X...X...X...", s="X.X.X.X.X.X.X.X.", h=NO, t=NO, c=NO),
                           dict(k="X...X...X...X...", s="XXXXXXXXXXXXXXXX", h=NO, t=NO, c=NO), dict(k="X...............", s="X.X.X.X.X.X.X.XX", h=NO, t="........1.2.3.4.", c=NO)][j])
            if j == 6: RIS.bar(b, "G4:8")
            if j >= 4: dist(b, ST_ROCK[j % 2], ST_ROCK[(j + 1) % 2] if j >= 6 else None)
    elif n == "終わり":                                     # 前奏の音に戻り、短く止める（フェードアウトしない）
        if i < 3: hook(b, i); held(PAD, b, 62, "?:4")
        else: HK.bar(b, LAST); HKL.bar(b, down(LAST)); held(HKP, b, 55, "?:3 R:1")
for _st in (SL, SR) + ((DL, DR_) if ALT else ()): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の13曲め（ヘンゼル＆グレーテル）。106・ト短調・4つの和音（Gm9 E♭maj7 Cm9 D7）を最後まで回す。"
          "辞書の音色に、根本から作った芯のあるシンセ（空間系の FX）を曲の顔に。前奏はフックだけ → 全員で4小節 → 引いた A → 重いサビ。ブリッジで落として登り、最後のサビが最大。"
          "A は左右に分けて交互に歌う（黒＝左・白＝右）。終わりは前奏の音に戻って短く止める。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
def _vel_safe(st, js):
    for s_, tr in enumerate(st.tr):
        want = [v for _, v in sorted(st.vel[s_], key=lambda x: x[0])]
        for p_ in js["parts"]:
            if p_.get("role") != tr.role or not want: continue
            nn = [t for t in p_["notes"].split() if not t.startswith("R") and "%" not in t]
            if len(nn) != len(want): print(f"  強さを付けなかった弦: {tr.role}（{len(nn)} 音 / {len(want)}）"); continue
            out, k = [], 0
            for t in p_["notes"].split():
                if t.startswith("R") or "%" in t: out.append(t); continue
                out.append(f"{t}%{want[k]}"); k += 1
            p_["notes"] = " ".join(out)
for _st in (SL, SR) + ((DL, DR_) if ALT else ()): _vel_safe(_st, js)
save(path, js)
FG = {"前奏": 2.6, "キッカー": 1.8, "A1": 2.4, "B1": 2.1, "サビ1": 1.8, "キッカー2": 1.85, "A2": 2.2, "B2": 2.1, "サビ2": 1.85, "ブリッジ": 2.4, "ラスサビ": 1.9, "終わり": 2.4}
FG = {k: v for k, v in FG.items() if k in CH}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
if not PREVIEW: scene_gain(path, S, {"A1": 0.86, "A2": 0.9, "サビ1": 1.15, "サビ2": 1.18, "ラスサビ": 1.25}, only=lambda p: "主役" not in p["role"])
js = load(path)                                                                    # 主役のシンセと広がりも空間系に（エコーは外す）
for p_ in js["parts"]:
    r = p_.get("role", "")
    if r.startswith("主役"):
        p_["fx"] = [f for f in p_.get("fx", []) if f.get("type") not in ("pingpong", "delay")] + [{"type": "plate", "mix": 0.28, "size": 2.6, "tone": -0.25, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": 0.5}]
    elif "うしろの広がり" in r:
        p_["fx"] = p_.get("fx", []) + [{"type": "plate", "mix": 0.35, "size": 3.2, "tone": -0.3, "predelay": 15, "lowcut": 250}, {"type": "widen", "mix": 0.75}]
save(path, js)
js = load(path)                                                                    # v2: 前奏（フックだけ）が本体より -9.4dB → 前奏の4小節を×1.7（キッカーへはなめらかに）
if SC[0] == "前奏":
    for p_ in js["parts"]:
        g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
        for k, f in enumerate((1.7, 1.7, 1.6, 1.45)): g[k] = round(g[k] * f, 4)
        p_["barGain"] = g[:S.nb]
    save(path, js)
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
if ALT: js["diGuitar"] = "emily"
MIXDB = {"エレピ": 1.0, "指弾き": -4.0, "ピアノ": 0.0, "ギター": -1.5, "主役": 3.0, "うしろ": -1.0, "上がっていく": -0.4, "曲の顔": 5.0, "芯のあるシンセの和音": 0.0, "FX: 落とした": 0.0}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろ", "芯のあるシンセの和音"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL and not PREVIEW:                                                          # 調声: キュートの1種類。A は短い問いと答え、サビは高く広く、句の終わりを長く
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        on = abs(x["pos"] % 1) < 1e-6
        if k == "verse":
            if x["head"]: mk += "/"
            elif L_ <= 0.5 and not on: mk += "?"
            if x["tail"] and L_ >= 1: mk += "~"
        elif k == "pre":
            if L_ >= 1: mk += "~"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
        elif k == "chorus":
            if x["head"]: mk += "!/"
            elif up and x["midi"] >= x["prev"] + 4: mk += "/"
            if L_ >= 1.5: mk += "~"
        elif k == "bridge":
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 10, "pre": 12, "chorus": 18, "bridge": 10, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.18, slash=0.45, vib_min_beats=1.5, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.1, "pre": 0.0, "chorus": 0.16, "bridge": -0.22}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.18 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.28} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ in LYR]
    save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    harmony(path, S, [("サビ2", 0, 16, Key("G", "minor", 4)), ("ラスサビ", 0, 16, Key("G", "minor", 4))], steps=2, vol=0.2)   # サビは「声を重ねる」
    sing_ends(path, S, human=0.6)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # v3（2026-12-15 人間「歌声を3つ重ねて、FXもかけて」）: キュートの本線に、同じ旋律のクリア（少し左）とウィスパー（少し右）を小さく重ねる。
    #   ゆれの速さと人間らしい高さのずれを声ごとに変え、ぴったり重なりすぎないようにする（3人で歌うように）。下の左右分けは3つの声それぞれに行う
    import copy as _copy
    from vt3x_lib import TETO_VOICES
    main = js["vocals"][0]; LAYERS = [(main, 0.0)]
    for v_, vol_, off_, rate_, hp_ in (("clear", 0.36, -0.18, 5.4, 0.85), ("whisper", 0.3, 0.18, 5.9, 0.95)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_])); lay.update({"volume": vol_, "vibratoRate": rate_, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.3})
        LAYERS.append((lay, off_))
    print("  声の重ね: キュート（本線）＋クリア 0.36（左寄り）＋ウィスパー 0.3（右寄り）")
    # ふたりの声: A の行を、黒（左）と白（右）に分けて交互に歌う。声の種類は同じ（キュート）。左右だけを分ける
    main = js["vocals"][0]; spans = []
    for nm_ in ("A1", "A2"):
        if nm_ in CH:
            bs = S.sc(nm_); spans += [((bs[0] + k) * S.beats, (bs[0] + k + 1) * S.beats, "L" if k % 2 == 0 else "R") for k in range(len(bs))]
    def side_of(t):
        for a, b_, sd in spans:
            if a - 1e-6 <= t < b_ - 1e-6: return sd
        return "C"
    new = []
    for src, off in LAYERS:
        toks = {"C": [], "L": [], "R": []}; t = 0.0
        for tok in src["notes"].split():
            L_ = float(tok.split(":")[1]); sd = side_of(t) if not tok.startswith("R") else None
            for k_ in toks: toks[k_].append(tok if (sd == k_) else f"R:{L_:g}")
            t += L_
        vC = src if src is main else _copy.deepcopy(src); vL = _copy.deepcopy(src); vR = _copy.deepcopy(src)
        vC.update(notes=" ".join(toks["C"]), pan=off); vL.update(notes=" ".join(toks["L"]), pan=-0.4 + off * 0.5); vR.update(notes=" ".join(toks["R"]), pan=0.4 + off * 0.5)
        new += ([] if src is main else [vC]) + [vL, vR]
    js["vocals"] += new
    print(f"  ふたりの声（左右に分けた A の行）: 3つの声それぞれを左右に分けた（{len(new) + 1} 本）")
    # 声の FX: ①ブリッジの前半（「もしもどちらか…」）は、森の遠くから呼ぶ声（低い所と高い所を切り、中域を前に・残響を深く）
    #          ②サビは1オクターブ下の声（クール）をうすく重ねて土台に　③本線の残響を少し深く（空間系。エコーは使わない）
    def cut(notes, a, b_, keep):
        out = []; t = 0.0
        for tok in notes.split():
            L_ = float(tok.split(":")[1]); inside = a - 1e-6 <= t < b_ - 1e-6
            out.append(tok if (inside == keep or tok.startswith("R")) else f"R:{L_:g}"); t += L_
        return " ".join(out)
    if "ブリッジ" in CH:
        br0 = S.sc("ブリッジ")[0] * S.beats; br1 = br0 + 4 * S.beats
        far = _copy.deepcopy(main); far["notes"] = cut(main["notes"], br0, br1, True)
        far.update({"eq": [["hp", 380, 0.7, 0], ["peak", 1500, 1.0, 5], ["hshelf", 4500, 0.7, -10]], "reverb": 0.42, "volume": 0.95, "pan": 0.0})
        for v in js["vocals"]: v["notes"] = cut(v["notes"], br0, br1, False)
        js["vocals"].append(far)
    low = _copy.deepcopy(main); low.update(_copy.deepcopy(TETO_VOICES["cool"]))
    rngs = [(b0 * S.beats, (b0 + L_) * S.beats) for n_, b0, L_, k_ in S.scenes if k_ == "chorus"]
    out = []; t = 0.0
    for tok in main["notes"].split():
        m = _re.match(r"^([A-G][b#]?)(-?\d)([^:]*):([0-9.]+):(.+)$", tok); L_ = float(tok.split(":")[1])
        if m and any(a - 1e-6 <= t < b_ for a, b_ in rngs): out.append(f"{m.group(1)}{int(m.group(2)) - 1}{m.group(3).replace('/', '').replace('!', '')}:{m.group(4)}:{m.group(5)}")
        else: out.append(f"R:{L_:g}")
        t += L_
    low.update({"notes": " ".join(out), "volume": 0.2, "pan": 0.0, "reverb": 0.35, "vibrato": 10, "vibratoMap": [], "dynamics": []})
    js["vocals"].append(low); main["reverb"] = 0.32
    print("  声の FX: ブリッジ前半は遠くから呼ぶ声・サビは1オクターブ下の声を重ねる・本線の残響を深く")
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
