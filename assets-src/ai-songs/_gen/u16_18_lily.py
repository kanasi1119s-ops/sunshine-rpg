# U16-18「白百合オーバードライブ」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…各キャラクター事に作りましょう。」→ 8曲め（リリーバイス）
#   2026-12-15 人間「リリーバイス行こう。kawaiiフューチャーベースロックに辞書の組み合わせで」→ 歌詞と表を見せて「良い」
#   （歌詞の「ケーキ」は「ー」、「割って」「いなくなっても」は「っ」が入るので「お菓子」「裂いて」「消えたとしても」に、B1 の最後は「今も　鳴りやまない」に直した）
#   いちばん前を笑って走る人 → みんなで並んだ日 → 白い花びらのように最前線で咲く → ずるもする素顔 → いなくなっても道しるべは残す → 泣いた夜もあるけど前を向く → 手をつないで、誰も見ていない場所へ
# 眠れない辞書（バンドとピアノは nikke_tone・クリーンギターの分散和音）＋ Kawaii future bass ロック（見本1の歪みギター・ポンプする和音・しゃくる和音・声のかけら・ドロップ）。
# 今までの NIKKE 曲とちがう所: 172 で最速・ロ長調。前奏でいきなり全員のドロップ。サビのあとに Kawaii のドロップ。最後はフックを半分の速さで鳴らし、和音をのばして光が昇って終わる。
# この曲だけの音（オリジナルの FX）: ①白い花びらの風（きらめきが吹き上がる）②先頭を駆ける足音（スネアの連打）③ドロップの声のかけら
# TECH=1: 見本1のギターなので、カッティング・チョーキング・スライドの版（2026-12-14 の決まり）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
TECH = _os.environ.get("TECH") == "1"

S = Song("99", "u16-18-lily", "白百合オーバードライブ（仮）", "White Lily Overdrive", 172, 4, "B", "major", "眠れない辞書＋Kawaii future bass ロック（172・ロ長調）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

HOOKC = ["Emaj9", "F#", "D#m7", "G#m9", "Emaj9", "F#/A#", "Gmaj7", "A"]
AC = ["Bmaj9", "G#m9", "Emaj9", "F#sus4", "Bmaj9", "D#m7", "Emaj9", "F#", "G#m9", "D#m7", "Emaj9", "Bmaj9", "C#m9", "Emaj9", "F#sus4", "F#"]
A2C = ["Bmaj9", "G#m9", "Emaj9", "F#", "G#m9", "D#m7", "C#m9", "F#sus4"]
BC = ["Emaj9", "F#", "D#m7", "G#m9", "C#m9", "D#m7", "Emaj9", "F#sus4"]
CHO = ["Emaj9", "F#", "D#m7", "G#m9", "C#m9", "F#", "Bmaj9", "B7", "Emaj9", "F#", "D#m7", "G#m9", "Gmaj7", "A", "Bsus4", "B"]
CH = {"前奏": HOOKC * 2, "A1": AC, "B1": BC, "サビ1": CHO, "ドロップ1": HOOKC * 2, "A2": A2C, "B2": BC, "サビ2": CHO, "ドロップ2": HOOKC,
      "ソロ": HOOKC * 2, "Cメロ": ["G#m9", "Emaj9", "Bmaj9", "F#/A#", "G#m9", "Emaj9", "C#m9", "F#sus4"], "ため": ["F#sus4", "F#"],
      "ラスサビ": CHO + CHO, "後奏": ["Emaj9", "Emaj9", "F#", "F#", "D#m7", "D#m7", "G#m9", "G#m9", "Gmaj7", "A", "Bmaj9", "Bmaj9"]}
PREVIEW = _os.environ.get("PREVIEW") == "1"                       # 音の聞きくらべ用: 前奏（8小節）だけ
if PREVIEW: CH = {"前奏": HOOKC}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "ドロップ1": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus", "ドロップ2": "solo",
        "ソロ": "solo", "Cメロ": "bridge", "ため": "pre", "ラスサビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {11, 1, 3, 4, 6, 8, 10}

T = {3: ["R:0.5 x:0.5 x:0.5 x:2.5", "x:1 x:1 x:2", "R:1 x:0.5 x:0.5 x:2"],      # 速いロック: 頭を食う（裏から入る）・短く刻んでのばす
     4: ["x:0.5 x:0.5 x:1 x:2", "R:0.5 x:0.5 x:1 x:0.5 x:1.5", "x:0.75 x:0.25 x:1 x:2"],
     5: ["R:0.5 x:0.5 x:0.5 x:1 x:0.5 x:1", "x:0.5 x:0.5 x:0.5 x:0.5 x:2", "x:1 x:0.5 x:0.5 x:1 x:1", "R:0.5 x:0.25 x:0.25 x:1 x:0.5 x:1.5"],
     6: ["R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:1", "x:0.75 x:0.25 x:0.5 x:0.5 x:1 x:1", "x:0.5 x:0.25 x:0.25 x:1 x:1 x:1"],
     7: ["R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.5 x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:0.5", "x:0.75 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:1",
         "R:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:1 x:0.5 x:0.5"],
     8: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1"]}
def line(pitches, k, seed):
    ps = pitches.split(); t = T[len(ps)]; tmpl = t[(k * 3 + seed) % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, seed): return [line(p, k, seed) for k, p in enumerate(rows)]
P_A1 = ["F#4 F#4 G#4 B4 A#4 G#4 F#4", "E4 F#4 G#4 F#4 D#4 E4", "F#4 F#4 G#4 B4 C#5 B4 G#4", "A#4 G#4 F#4 E4 F#4",
        "B4 B4 A#4 G#4 F#4 G#4 B4", "C#5 B4 A#4 G#4 A#4 B4", "G#4 F#4 E4 D#4 E4 F#4", "F#4 G#4 B4 A#4 B4",
        "D#5 D#5 C#5 B4 A#4 B4 C#5", "D#5 C#5 B4 G#4 F#4 G#4 B4", "E4 F#4 G#4 B4 G#4 F#4 E4 F#4", "G#4 A#4 B4 C#5 B4",
        "B4 B4 C#5 D#5 C#5 B4 A#4 B4", "C#5 D#5 E5 D#5 C#5 B4", "A#4 B4 C#5", "D#5 C#5 B4 A#4 B4"]
P_B1 = ["G#4 G#4 A#4 B4 C#5 B4 A#4", "B4 C#5 D#5 C#5 B4", "E5 D#5 C#5 B4 C#5 D#5", "F#5 E5 D#5 C#5 D#5",
        "B4 B4 C#5 D#5 E5 D#5 C#5", "D#5 E5 F#5 E5 D#5", "C#5 D#5 E5", "F#5 F#5 E5 D#5 E5 F#5"]
P_C = ["F#5 E5 D#5", "B4 C#5 D#5 E5 D#5 C#5 B4", "C#5 D#5 E5 F#5 E5 D#5 C#5", "D#5 C#5 B4 A#4 B4",
       "G#4 A#4 B4 D#5 C#5 B4", "C#5 B4 A#4 B4 C#5 D#5", "E5 D#5 C#5 B4 C#5", "D#5 E5 F#5 E5 D#5 C#5 D#5",
       "F#5 E5 F#5", "G#5 F#5 E5 D#5 E5 F#5 E5", "D#5 C#5 B4 C#5 D#5 E5", "F#5 E5 D#5 C#5",
       "B4 C#5 D#5 E5 D#5 C#5", "D#5 C#5 B4 A#4 B4", "G#4 A#4 B4 C#5", "D#5 C#5 A#4 C#5 B4"]
P_L = list(P_C); P_L[4] = "G#4 A#4 B4 D#5 C#5 B4 C#5"; P_L[5] = "C#5 B4 A#4 B4 C#5"
P_A2 = ["B4 B4 A#4 G#4 A#4 B4 C#5", "D#5 C#5 B4 G#4 F#4 G#4 B4", "F#4 G#4 A#4 B4 C#5 B4 A#4", "G#4 A#4 B4 A#4 F#4",
        "E4 F#4 G#4 B4 A#4 G#4 F#4", "G#4 F#4 E4 F#4 G#4 B4", "C#5 C#5 B4 A#4 B4 C#5", "D#5 C#5 B4 C#5"]
P_B2 = ["G#4 G#4 A#4 B4 C#5 B4 A#4", "B4 C#5 D#5 C#5 B4 A#4 B4", "E5 D#5 C#5 B4 C#5 D#5", "F#5 E5 D#5 C#5 D#5",
        "B4 C#5 D#5 E5 D#5 C#5", "D#5 E5 F#5 E5 D#5", "C#5 D#5 E5", "F#5 E5 D#5 E5 F#5"]
P_CM = ["D#4 E4 F#4 G#4 F#4 E4", "F#4 G#4 B4 A#4 G#4", "G#4 A#4 B4 C#5 B4 A#4", "B4 A#4 G#4 F#4 G#4",
        "F#4 G#4 B4 C#5 D#5 C#5", "B4 C#5 D#5 E5", "F#5 E5 D#5 C#5 D#5", "E5 D#5 C#5 B4 C#5"]
HOOK = ["F#5:0.5 R:0.25 D#5:0.25 E5:0.5 F#5:0.5 R:0.5 G#5:0.5 F#5:1", "R:0.5 E5:0.25 D#5:0.25 C#5:0.5 D#5:0.5 R:0.5 B4:1.5",
        "F#5:0.5 R:0.25 D#5:0.25 E5:0.5 F#5:0.5 R:0.5 A#5:0.5 G#5:1", "R:0.5 F#5:0.5 E5:0.5 D#5:0.5 C#5:1 R:1",
        "B5:0.5 R:0.25 A#5:0.25 G#5:0.5 F#5:0.5 R:0.5 E5:0.5 F#5:1", "R:0.5 F#5:0.25 E5:0.25 D#5:0.5 C#5:0.5 R:0.5 A#4:0.5 C#5:1",
        "R:0.5 D5:0.5 B4:0.5 D5:0.5 F#5:1 E5:1", "C#5:0.5 E5:0.5 A5:1 G#5:1 R:1"]
def slow(h):                                                     # 後奏: フックを半分の速さに（1小節 → 2小節）
    out = []
    for ln in h:
        toks = [f"{t.split(':')[0]}:{float(t.split(':')[1]) * 2:g}" for t in ln.split()]; acc, cur = 0.0, []
        for t in toks:
            cur.append(t); acc += float(t.split(":")[1])
            if abs(acc - 4) < 1e-6: out.append(" ".join(cur)); cur, acc = [], 0.0
        if cur: out.append(" ".join(cur))
    return out
OUTRO = slow(HOOK[:5]) + ["B5:4", "R:4"]                          # 5小節ぶんを10小節に＋最後の音をのばす
OUTRO = OUTRO[:12]
MEL = {"前奏": HOOK * (1 if PREVIEW else 2), "A1": mel(P_A1, 0), "B1": mel(P_B1, 1), "サビ1": mel(P_C, 2), "ドロップ1": HOOK * 2, "A2": mel(P_A2, 3), "B2": mel(P_B2, 2),
       "サビ2": mel(P_C, 1), "ドロップ2": HOOK, "ソロ": ["R:4"] * 16, "Cメロ": mel(P_CM, 0), "ため": ["R:4"] * 2, "ラスサビ": mel(P_L, 3) + mel(P_C, 0), "後奏": OUTRO}
MEL = {k: v for k, v in MEL.items() if k in CH}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v), len(CH[_k]))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

CH1 = ["はしれ", "しろいはなびら", "さいぜんせんで", "さきほこれ", "なみだなんて", "おいていこう", "だれもまだ", "みてないばしょへ",
       "さけべ", "いちばんたかく", "ひとりきりじゃ", "ないから", "わらいながら", "こえてゆけ", "あしたの", "むこうまで"]
LYR = {"A1": ["だれよりはやく", "はしりだして", "ふりむきざまに", "てをふるの", "ほらおそいよと", "わらうこえが", "かぜをさいて", "とどいてく",
              "こわいものなら", "ぜんぶまとめて", "わたしのせなかに", "あずけてよ", "ころんだかずより", "おおくはねて", "きょうを", "おいこすの"],
       "B1": ["みんなのかげが", "ならんだひ", "そらはやけに", "まぶしくて", "あのひのうたが", "まだむねで", "いまも", "なりやまない"],
       "サビ1": CH1, "サビ2": CH1,
       "A2": ["たまにはあまい", "おかしもほしい", "しきのふりして", "ずるをする", "それでもみんな", "ついてくるの", "しかたないな", "いこうか"],
       "B2": ["もしもわたしが", "きえたとしても", "みちしるべは", "のこすから", "しろくひかる", "あしあとが", "きみを", "つれてくる"],
       "Cメロ": ["ほんとうはね", "すこしだけ", "ないたよるも", "あるんだよ", "だけどあさは", "くるから", "もういちど", "まえをむく"],
       "ラスサビ": CH1[:4] + ["そのてをつなぎ", "はなさない"] + CH1[6:] + CH1}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() if _k in MEL for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("しらゆり" in w or "おおばあ" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

# ================= 楽器 =================
LEADP = _os.environ.get("LEADP", "surgeTropics")                  # 2026-12-15 人間「最初からあるシンセの音変えたいな」→ 候補11種を聞きくらべて「11で」（南国風のやわらかいシンセ）
LEAD = S.track("主役 Kawaii のリード", "lead", patch=LEADP, volume=0.1, pan=0.0, reverb=0.3,
               fx=[{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.5},
                   {"type": "hshelf", "freq": 6000, "gain": -3}, {"type": "peq", "freq": 3200, "gain": -1.5, "q": 1.4},
                   {"type": "plate", "mix": 0.24, "size": 2.4, "tone": -0.25}, {"type": "widen", "mix": 0.45}])
# 2026-12-15 人間「南国シンセに空間シンセを入れてください」→ 主役と同じ音を、ゆっくり立ち上がるきらめく広がりの音で重ね、大きな残響と左右の広がりで包む（空間系＝残響と広がり。エコーは使わない）
LEADSP = S.track("空間シンセ（主役に重ねる・きらめく広がり）", "pad", patch="kfbShimmerPad", volume=0.03, pan=0.0, reverb=0.6,
                 fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.5},
                     {"type": "hshelf", "freq": 6000, "gain": -3}, {"type": "plate", "mix": 0.5, "size": 3.6, "tone": -0.3}, {"type": "widen", "mix": 0.9}])
FB = [S.track(f"Kawaii のポンプする和音{i + 1}", "lead", patch="kfbSupersawWide", volume=0.016, pan=0.0, reverb=0.2, duck=0.62,
              fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4600, "q": 0.5},
                  {"type": "hshelf", "freq": 5500, "gain": -3}, {"type": "plate", "mix": 0.22, "size": 2.4, "tone": -0.3}, {"type": "widen", "mix": 0.75}]) for i in range(3)]
PW = [S.track(f"Kawaii のしゃくる和音{i + 1}", "keys", patch="kfbPowanChord", volume=0.016, pan=0.0, reverb=0.25, duck=0.5,
              fx=[{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.5},
                  {"type": "plate", "mix": 0.25, "size": 2.6, "tone": -0.3}, {"type": "widen", "mix": 0.6}]) for i in range(3)]
CHOP = S.track("ドロップの声のかけら", "lead", patch="kfbChopAh", volume=0.03, pan=0.25, reverb=0.3,
               fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.5}, {"type": "widen", "mix": 0.5}])
KL, KR = NT.piano(S)
BASS = NT.bass(S)
SUB = S.track("ドロップの低い支え", "bass", patch="kfbSub", volume=0.05, pan=0.0, duck=0.6)
GL, GR = NT.guitars(S)                                            # 辞書のクリーン（分散和音）
GSMP = 28                                                         # 2026-12-15 人間「見本の1があってないんだよね。28にしてみよう」→ 見本28（作曲ソフトの内蔵アンプ「オーバードライブ」）
DL, DR = NT.guitars(S, sample=GSMP, gainDb=-12)    # v4 で -5 にしたら -21.4dB（ドラムより大きい）→ -12（見本1のときの -28dB くらいへ）
SL, SR = G2.Strummer(GL, S, 2181), G2.Strummer(GR, S, 2182)
XL, XR = G2.Strummer(DL, S, 2183), G2.Strummer(DR, S, 2184)
LG = NT.tech_lead(S, GSMP, gainDb=-10)                                # リードギター（ソロ。TECH ではチョーキングとスライドのフレーズも）
WIND = S.track("FX: 白い花びらの風", "pad", patch="kfbTransitionFx", volume=0.02, pan=0.0, reverb=0.35,
               fx=[{"type": "filter", "kind": "highpass", "freq": 500, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.5}, {"type": "widen", "mix": 0.8}])
GLIT = S.track("FX: 光のきらめき", "keys", patch="kfbDxCrystal", volume=0.014, pan=-0.25, reverb=0.5,
               fx=[{"type": "filter", "kind": "highpass", "freq": 1000, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6200, "q": 0.5},
                   {"type": "plate", "mix": 0.32, "size": 2.8, "tone": -0.3}, {"type": "widen", "mix": 0.75}])

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
def sh_pow(b):
    c = simple(S.chords[b]); return G2.low_shape(c, with_third=True)
TRI = [None]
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
def ev(events, total=16):
    out = []; pos = 0
    for p, m, L in sorted(events):
        if p > pos: out.append(f"R:{(p - pos) / 4:g}")
        L = min(L, total - p); out.append(f"{N(m)}:{L / 4:g}"); pos = p + L
    if pos < total: out.append(f"R:{(total - pos) / 4:g}")
    return " ".join(out)
def tones(b, lo):
    cs = sorted(set(x % 12 for x in voice(S.chords[b], 60, 4)))
    return sorted(lo + ((c - lo) % 12) for c in cs)
GR_ = _rnd.Random(2180)
def glitter(b, n=6, start=4):                                    # 光のきらめき: 下から上へ吹き上がる
    t = tones(b, 79); lad = t + [x + 12 for x in t]; pos = start; evs = []
    for k in range(n):
        if pos >= 16: break
        evs.append((pos, min(96, lad[k % len(lad)]), 1)); pos += GR_.choice((1, 1, 2))
    GLIT.bar(b, ev(evs))
def strum(b, pl, pr, fe=8):
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=76, groups=((2, 3, 4), (3, 4, 5)))
    if pl: XL.bar(b, pl, sh_pow(b), feel=fe)
    if pr:
        if TECH and S.scene_of(b)[3] == "chorus": XR.bar(b, NT.CUT[b % 2], TRI[0], feel=16)   # テクニック版: サビの右はカッティング
        else: XR.bar(b, pr, sh_pow(b), feel=fe)
ARP = ("0-2-4-3-1-3-4-2-", "0---3-2-4---1-3-", "1-4-2---3-0-2-4-")
ST_ROCK = ("D-D-D-D-D-D-D-Du", "D-D-D-DuD-D-D-D-")              # サビ: 8分をダウンで押すロックのかき鳴らし（feel=16。裏の16分でたまにアップ）
ST_SP = ("D-------D-u-----", "D-----u-----D---")                 # A: まばら
ST_DROP = ("D-----u---u-D---", "D---D-u-----D-u-")              # ドロップ: 休符まじりで、ポンプする和音と交互に
CHOPR = ("A5:0.5 R:0.5 A5:0.25 A5:0.25 R:0.5 E5:0.5 R:0.5 F#5:1", "R:1 G#5:0.5 R:0.5 F#5:0.5 E5:0.5 R:1", "B5:0.25 B5:0.25 R:0.5 G#5:0.5 R:1 F#5:0.5 E5:1",
         "R:0.5 E5:0.5 R:0.5 F#5:0.5 G#5:1 R:1")
FBR = ("?:0.5 R:0.25 ?:0.25 R:0.5 ?:0.5 R:0.5 ?:0.5 ?:1", "R:0.5 ?:0.5 ?:0.5 R:0.5 ?:1 ?:1", "?:1.5/ ?:0.5' R:0.5 ?:1.5/", "?:0.5' ?:0.5' R:0.5 ?:0.5' ?:2/")
BA = (("x-----x-x-----x-", "0 4 0 7"), ("x---x-----x-x---", "0 7 4 2"))        # A: 跳ねるベース（ハーフタイムの上で）
BB = (("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 4 4"), ("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 7 7"))   # B: 8分で押して上がる
BCH = (("x-x-x-x-x-x-x-x-", "0 0 7 0 0 0 4 2"), ("x-x-x-x-x-x-x-x-", "0 7 0 0 4 0 2 0"))
BDR = (("x-------x-x-----", "0 0 7"), ("x-----x---x-----", "0 4 7"))
DV = {"half": [dict(k="X.........X.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.", t=NO, c=NO), dict(k="X.....x...X.....", s="........X.......", h="x.x.xxx.x.x.x.xx", t=NO, c=NO)],
      "four": [dict(k="X...X...X...X...", s="....X.......X...", h="..x...x...x...x.", t=NO, c=NO), dict(k="X...X...X...X...", s="....X.......X..o", h="..x...x...x...x.", t=NO, c=NO)],
      "rock": [dict(k="X.....x.X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO), dict(k="X.x...x.X.....x.", s="....X.......X..o", h="x.x.x.x.x.x.x.x.", t=NO, c=NO),
               dict(k="X.....x.X.....x.", s="....X..o....X...", h=NO, t=NO, c="r.r.r.r.r.r.r.r.")],
      "drop": [dict(k="X.........X.x...", s="........X.......", h="x.xxx.xxx.xxx.xx", t=NO, c=NO), dict(k="X.....x...X.....", s="........X.....oo", h="x.xxx.xxx.xxx.xx", t=NO, c=NO)]}
FILLS = [dict(k="X.......X.......", s="....X...X.x.X.XX", h=NO, t="............3.4.", c=NO), dict(k="X.......X.......", s="....X.......o.o.", h=NO, t="........1.2.3.4.", c=NO),
         dict(k="X...............", s="X.X.X.X.XXXXXXXX", h=NO, t=NO, c=NO)]       # 3つめ: 先頭を駆ける足音（スネアの連打）
DRR = _rnd.Random(2185)
def drum(b, style, i, L, fill_every=8, crash_first=False, run=False):
    bar = dict(DV[style][(i // 2 + DRR.randrange(2)) % len(DV[style])])
    if i % fill_every == fill_every - 1 or i == L - 1: bar = dict(FILLS[2] if run else DRR.choice(FILLS[:2]))
    if crash_first and i == 0: bar["c"] = "c" + bar["c"][1:]
    put_bar(D, b, bar)

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, ln); LEADSP.bar(b, ln)
    if n in ("前奏", "ドロップ1", "ドロップ2"):                  # Kawaii のドロップ: ポンプする和音・声のかけら・低い支え・休符まじりの歪みギター
        held(FB, b, 64, FBR[i % 4]); CHOP.bar(b, CHOPR[i % 4]) if i % 2 == 1 else None; SUB.bar(b, f"{N(bnote(b, 28))}:4")
        strum(b, ST_ROCK[i % 2], ST_ROCK[(i + 1) % 2], fe=16); bline(b, *BDR[i % 2]); SR.arp(b, ARP[i % 3], sh_open(b))   # v9: 人間「ドロップ時のギターの音が小さいけど？」→ 休符まじりの刻み（ST_DROP）をやめ、左右とも8分で押すかき鳴らしに
        drum(b, "drop", i, L, crash_first=(i % 8 == 0), run=(n == "前奏" and last))
        if i % 8 == 7: WIND.bar(b, "C5:4")
        if i % 4 == 0: glitter(b, 5, 8)
    elif n in ("A1", "A2"):                                   # ハーフタイムで、跳ねるベースと分散和音。後半は歪みがまばらに入る
        bline(b, *BA[i % 2]); SR.arp(b, ARP[(i + 1) % 3], sh_open(b)); held(KR, b, 64, "R:0.5 ?:1, R:1 ?:1.5,")
        if i >= L // 2: strum(b, ST_SP[i % 2], None)
        drum(b, "half", i, L)
        if i % 4 == 3: held(PW, b, 64, "R:2 ?:2/")
    elif n in ("B1", "B2", "ため"):                            # 4つ打ちで上がっていく。最後は足音（スネアの連打）と白い花びらの風
        bline(b, *BB[i % 2]); strum(b, "D-u-D-u-D-u-D-u-", None); SR.arp(b, ARP[i % 3], sh_open(b)); held(PW, b, 64, "?:2/ ?:2/")
        drum(b, "four", i, L, fill_every=99, run=True)
        if last: WIND.bar(b, "C5:4")
    elif n in ("サビ1", "サビ2", "ラスサビ"):                    # 8ビートのロックで全開: 左右の歪みのかき鳴らし・ポンプする和音・ピアノの和音
        strum(b, ST_ROCK[i % 2], ST_ROCK[(i + 1) % 2], fe=16); bline(b, *BCH[i % 2]); held(FB, b, 64, "?:2 ?:2"); held(KR, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
        KL.bar(b, f"{N(bnote(b, 40))}:2 {N(bnote(b, 40) + 7)}:2")
        drum(b, "rock" if not (n == "サビ2" and i < 8) else "rock", i, L, crash_first=(i % 16 == 0))
        if i % 8 == 0: glitter(b, 6, 2)
        if n == "ラスサビ" and i == 15: WIND.bar(b, "C5:4")
    elif n == "ソロ":                                         # 歪みのリードギターのソロ（フックを1オクターブ下で）。和音は歪みとポンプ
        hk = HOOK[i % 8]; LG.bar(b, " ".join(f"{N(PCX[t.split(':')[0][:-1]] + 12 * int(t.split(':')[0][-1]))}:{t.split(':')[1]}" if not t.startswith("R") else t for t in hk.split()))
        strum(b, ST_ROCK[i % 2], None, fe=16); bline(b, *BCH[i % 2]); held(FB, b, 64, FBR[(i + 2) % 4]); drum(b, "rock", i, L, crash_first=(i % 8 == 0))
    elif n == "Cメロ":                                         # ピアノと歌だけ。後半で分散和音とベース
        held(KR, b, 62, "?:2 ?:2") if i % 2 == 0 else held(KR, b, 62, "R:1 ?:3"); KL.bar(b, f"{N(bnote(b, 40))}:4")
        if i >= 4: SR.arp(b, ARP[i % 3], sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:4")
        if i == 6: held(PW, b, 62, "R:2 ?:2/")
    elif n == "後奏":                                         # フックを半分の速さで。最後の和音をのばし、光が昇って終わる
        held(FB, b, 64, "?:4"); bline(b, *BDR[0]) if i < 10 else BASS.bar(b, f"{N(bnote(b))}:4")
        strum(b, "D---------------", "D---------------") if i < 11 else None
        put_bar(D, b, dict(k="X.......X.......", s="........X.......", h=NO, t=NO, c="r.r.r.r.r.r.r.r.") if i < 10 else dict(k="X...............", s=NO, h=NO, t=NO, c="c..............." if i == 10 else NO))
        if i >= 10: glitter(b, 6, 2)
if TECH:                                                          # テクニック版: 句の終わり・ドロップの終わりにスライドで入りチョーキングで止めるリードギター
    _lk = 0
    for b in range(S.nb):
        n, i, L, kd = S.scene_of(b)
        if (kd == "chorus" and i % 4 == 3 and i != L - 1) or (n.startswith("ドロップ") and i % 4 == 3):
            LG.bar(b, NT.lick(S, b, SCL, _lk, voice, N)); _lk += 1
for _st in (SL, SR, XL, XR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の8曲め（いちばん前を笑って走るリーダー）。172・ロ長調の Kawaii future bass ロック。辞書のバンドとピアノ・クリーンの分散和音に、"
          "見本1の歪みギター、ポンプする和音・しゃくる和音・声のかけらのドロップ。オリジナルの FX「白い花びらの風」「光のきらめき」「先頭を駆ける足音」。"
          "前奏でいきなり全員のドロップ、最後はフックを半分の速さで鳴らして和音をのばす。自作")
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
for _st in (SL, SR, XL, XR): _vel_safe(_st, js)
save(path, js)
FG = {"前奏": 1.9, "A1": 2.2, "B1": 2.0, "サビ1": 1.7, "ドロップ1": 1.8, "A2": 2.1, "B2": 2.0, "サビ2": 1.75, "ドロップ2": 1.8, "ソロ": 1.8, "Cメロ": 2.6, "ため": 2.0, "ラスサビ": 1.85, "後奏": 2.0}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.9, "A2": 0.92, "サビ1": 1.15, "サビ2": 1.18, "ラスサビ": 1.25}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
if NT.GT_DI[GSMP]: js["diGuitar"] = "emily"
# v3: ミックスダウンで測ると和音の楽器が小さすぎた（歪み -33・ポンプ -40.6・クリーン -53.4・ピアノ -45dB、和音の低中域がベースより -8.7dB）→ ロックの壁になるよう上げる
MIXDB = {"指弾き": -4.5, "ピアノ": 3.0, "ギター（クリーン）": 5.0, "ギター（見本": 0.0, "リードギター": 1.5, "空間シンセ": 0.0, "主役": 14.0,   # v7: surgeTropics はもとの音が小さく、+8dB でも -33.8dB のまま → 音量 0.075→0.1・+14dB。v6: 人間「さっき音埋もれて聞こえなかったんですよ」→ 主役のシンセ -32.6dB（歪みギター -27.3dB より下）だった → 歪みギターより上（-26dB くらい）へ
          "ポンプ": 4.0, "しゃくる": 1.5, "声のかけら": 0.0,
         "低い支え": -3.0, "FX: 白い": 0.5, "FX: 光": 0.0}
if VOCAL:
    for _k in ("ギター", "ピアノ", "ポンプ"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声: キュートの1種類で、明るく張って歌う（歌手らしく）
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, chops
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        on = abs(x["pos"] % 1) < 1e-6
        if k == "verse":                                      # 弾むように: 拍の頭は少し強く、裏の短い音は軽く
            if x["head"]: mk += "/"
            elif on and x["pos"] % 2 < 1e-6: mk += "!"
            elif L_ <= 0.5 and not on: mk += "?"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 1: mk += "~"
        elif k == "chorus":                                   # 張る: 「走れ」「叫べ」の頭は強くしゃくる、跳ね上がる音はしゃくる、長い音はビブラート
            if x["head"]: mk += "!/"
            elif up and x["midi"] >= x["prev"] + 3: mk += "/"
            elif on: mk += "!"
            if L_ >= 1.5: mk += "~"
        elif k == "bridge":
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 10, "pre": 14, "chorus": 20, "bridge": 12, "outro": 10, "intro": 10, "solo": 10},
                 scoop=0.26, slash=0.5, vib_min_beats=1.0, vib_start=0.4, auto=0.32, breaths=0.0, head_fade=0.04,
                 humanPitch=0.65, legato=0.04, glide=1.2, vibratoRate=5.6, endDecay=3.0)
    base = {"verse": -0.08, "pre": 0.0, "chorus": 0.2, "bridge": -0.22}
    dyn = []; _hr = _rnd.Random(2188)
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.22 if k_ in ("pre", "bridge") else 0.06); w = _hr.uniform(-0.03, 0.03)
            dyn += [[st, base[k_] + lift - 0.08 + w], [st + 2, base[k_] + lift + 0.06 + w], [st + 4.5, base[k_] + lift + 0.1 + w], [st + 7.5, base[k_] + lift - 0.06 + w]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.3} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ in LYR]
    save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    harmony(path, S, [("ラスサビ", 16, 31, Key("B", "major", 4))], steps=2, vol=0.22)
    sing_ends(path, S, human=0.7)
    d1 = S.sc("ドロップ1")                                         # ドロップの声のかけら（テトの声で「や・は」）
    chops(path, S, {d1[3]: "R:2 F#5:0.5:や R:0.5 E5:0.5:は F#5:0.5:や", d1[11]: "B5:0.25:や B5:0.25:や R:1.5 G#5:0.5:は R:0.5 F#5:1:あ"}, vol=0.2, pan=-0.3, chopFx={"pitch": 12, "gate": 0.7})
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and not p_.get("role", "").startswith("歌の役")]
save(path, js)
