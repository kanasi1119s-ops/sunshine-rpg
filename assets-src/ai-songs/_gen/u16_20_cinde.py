# U16-20「硝子のワルツ」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…各キャラクター事に作りましょう。」→ 10曲め（シンデレラ）
#   2026-12-15 歌詞と曲を決める表を見せて「良い」
#   美しいものを愛し、鏡に映る自分に酔う人。一度は闇にのまれ、汚名を着せられ、助けもなくひとりで戦う。世界のために戦う自分こそ、いちばん美しい。
#   灰の中で目覚める → ひとりで踊る → 傷を誇る → 鏡の中で一度だけ泣く → かけらを冠にして踊りきる
#   （午前零時の招待状と重ならないよう、真夜中・12時の鐘は使わない）
# 今までの NIKKE 曲とちがう所: 初めての3拍子（ワルツ・168・ニ長調）。歌から始まる（サビの頭を歌とピアノのワルツだけで）→ ガラスが割れてバンドが入る。
#   Cメロだけ変ロ長調（夢の中）。最後は全員が止まり、「わたし」だけを歌が残して、ガラスの響きが消える（決めポーズ）。
# 眠れない辞書（バンドとピアノは nikke_tone・クリーンギター）＋ Kawaii（フューチャーサックスのリード・ガラスの結晶の和音・きらめき）
# この曲だけの音（オリジナルの FX）: ①ガラスが割れる音 ②かけらが逆回しで集まる音（サビの前）③鏡がきらめく音
# ギターは辞書のクリーン（見本を使わないので、テクニック版はなし）
# 3拍子: 1小節＝3拍＝16分の12マス。ギターの型（16マスの決まり）には、12マスのうしろに「----」を足して渡す（鳴らしたままで、何も弾かない）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")                         # 場面だけ先に聞く用: PREVIEW=前奏,サビ1 のように場面の名前を書く

S = Song("99", "u16-20-cinde", "硝子のワルツ（仮）", "Glass Waltz", 168, 3, "D", "major", "眠れない辞書＋Kawaii・ワルツ（168・ニ長調・3拍子）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.25

def pairs(*xs): return [c for x in xs for c in (x, x)]
CHO = pairs("E", "B/D#", "C#m7", "A", "F#m7") + ["B7sus4", "B7"] + pairs("G#m7", "C#7", "Amaj7", "B", "G#m7", "C#m7", "F#m9", "Am6", "E/B") + ["B7sus4", "B7"]
LCHO = CHO[:30] + ["E", "E"]
AC = pairs("C#m9", "Aadd9", "E/G#", "F#m7", "C#m9") + ["Bsus4", "B"] + pairs("Amaj7", "G#7", "C#m9", "D#m7b5", "Amaj7", "E/G#", "F#m7") + ["G#7sus4", "G#7"] + pairs("C#m", "B")
BC = pairs("Amaj7", "B/A", "G#m7", "C#m7", "F#m9", "E/G#", "Amaj7") + ["Bsus4", "B"]
A2C = pairs("E", "G#m7", "Amaj7", "E/B", "C#m7", "G#m7", "Amaj7") + ["Bsus4", "B"]
HOOKC = ["E", "B/D#", "C#m7", "Amaj7", "F#m7", "G#m7", "Amaj7", "B7sus4"]
CMC = pairs("Cmaj7", "Em7", "Fmaj7", "G6", "Am7", "Em7", "Fmaj7") + ["B7sus4", "B7"]
CH = {"前奏": CHO[:8] + HOOKC, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": HOOKC * 2, "A2": A2C, "B2": BC, "サビ2": CHO,
      "Cメロ": CMC, "ラスサビ": LCHO, "後奏": ["E", "E", "Amaj7", "Amaj7", "E", "E", "E", "E"]}
# 旋律と和音はホ長調で書き、テトの音域（A3〜F#5）に入るよう、全体を2半音下げてニ長調にする（Cメロは変ロ長調）
from vb25_lib import _tr_chord, _tr_note
TR = -2
CH = {k: [_tr_chord(c, TR) for c in v] for k, v in CH.items()}
def trn(s_): return " ".join(x if x.startswith("R") or x == "-" else _tr_note(x.split(":")[0], TR) + (":" + x.split(":", 1)[1] if ":" in x else "") for x in s_.split())
if PREVIEW: CH = {k: v for k, v in CH.items() if k in PREVIEW.split(",")}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "Cメロ": "bridge", "ラスサビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S)

# 歌: 1つの句＝2小節（6拍）。ワルツの1拍めに重み、2小節めの頭でのばす。句の頭は裏から入ったり、表から入ったり
T = {2: ["x:2 x:4", "R:1 x:1 x:4"],
     3: ["R:1 x:1 x:1 x:3", "x:2 x:1 x:3", "R:2 x:0.5 x:0.5 x:3"],
     4: ["R:1 x:1 x:1 x:1 x:2", "x:1.5 x:0.5 x:1 x:3", "R:2 x:1 x:0.5 x:0.5 x:2"],
     5: ["R:1 x:0.5 x:0.5 x:1 x:1 x:2", "x:1 x:1 x:1 x:1 x:2", "R:0.5 x:0.5 x:1 x:1 x:1 x:2", "x:1.5 x:0.5 x:1 x:2 x:1"],
     6: ["R:1 x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:2", "x:1 x:0.5 x:0.5 x:1 x:1 x:2", "R:0.5 x:0.5 x:0.5 x:0.5 x:1 x:1 x:2", "x:1.5 x:0.5 x:1 x:1 x:1 x:1"],
     7: ["x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:1 x:2", "R:0.5 x:0.5 x:0.5 x:0.5 x:1 x:1 x:1 x:1", "x:1 x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:2", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:2"],
     8: ["x:0.5 x:0.5 x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:2", "R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1 x:0.5 x:1.5"]}
def line(pitches, k, seed):
    ps = trn(pitches).split(); t = T[len(ps)]; tmpl = t[(k * 3 + seed) % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, seed): return [line(p, k, seed) for k, p in enumerate(rows)]
P_C = ["E4 G#4 B4 E5 D#5 B4", "C#5 D#5 E5 F#5 E5 D#5 B4", "A4 B4 C#5 E5 C#5 B4 G#4", "A4 G#4 F#4 E4 C#4",
       "F#4 G#4 A4 C#5 B4 A4 F#4", "A4 B4 D#5 F#5 E5 D#5", "B4 B4 D#5 E5 F#5 G#5 F#5 D#5", "F5 E5 D#5 C#5 B4 C#5",
       "C#5 E5 G#5 F#5 E5 C#5 B4", "A4 B4 C#5 D#5 F#5 E5 D#5", "D#5 E5 F#5 G#5 F#5 D#5", "E5 D#5 C#5 B4 G#4 B4 C#5",
       "A4 C#5 E5 G#5 F#5 E5", "C5 C5 B4 A4 F#4 A4", "G#4 B4 E5 D#5 E5", "F#5 E5 D#5 C#5 B4"]
P_L = P_C[:8] + ["C#5 E5 G#5 F#5 E5 C#5 B4", "A4 B4 C#5 D#5 F#5 E5 D#5", "D#5 E5 F#5 G#5 F#5 E5 D#5", "E5 D#5 C#5 B4 G#4 C#5",
                 "C5 B4 A4 C5 E5", "G#5 F#5 E5 D#5 E5", "F#5 E5 D#5 C#5 B4 D#5", "G#5 F#5 E5"]
P_A1 = ["G#4 G#4 A4 G#4 E4 C#4 E4", "F#4 G#4 A4 B4 A4 G#4", "G#4 G#4 B4 C#5 B4 A4 G#4", "F#4 E4 D#4 E4 B3",
        "C#4 E4 F#4 G#4 G#4 A4 G#4 E4", "D#4 E4 F#4 G#4 F#4", "B4 B4 C#5 B4 A4 G#4 F#4", "G#4 B4 A4 G#4",
        "C#5 C#5 B4 G#4 E4 F#4 G#4", "A4 G#4 F#4 D#4 F#4 A4", "G#4 A4 B4 C#5 B4", "G#4 F#4 E4 D#4 E4",
        "F#4 G#4 A4 C#5 B4 A4 F#4", "G#4 B4 D#5 C5 G#4", "C#5 E5 D#5", "C#5 B4 A4 G#4 F#4 D#4"]
P_B1 = ["E4 F#4 G#4 A4 B4 C#5 B4", "A4 B4 C#5 D#5 B4", "B4 B4 C#5 D#5 E5 D#5 B4 G#4", "G#4 B4 C#5 E5 C#5",
        "C#5 E5 F#5 E5 C#5", "B4 C#5 D#5 E5 B4", "C#5 E5 F#5 G#5", "F#5 E5 D#5 B4"]
P_A2 = ["B4 B4 G#4 E4 G#4 B4 C#5", "B4 G#4 F#4 G#4 D#4", "C#5 C#5 B4 A4 C#5 E5", "D#5 B4 G#4 F#4 E4",
        "E4 F#4 G#4 B4 C#5 B4 G#4", "F#4 G#4 B4 D#5 C#5 B4", "C#5 E5 C#5 B4 A4 G#4 A4", "B4 C#5 D#5 F#5 E5 D#5"]
P_B2 = ["E4 F#4 G#4 A4 B4 C#5 B4", "A4 B4 C#5 E5 D#5", "B4 B4 C#5 D#5 E5 D#5 B4", "G#4 B4 C#5 E5 D#5 C#5",
        "C#5 E5 F#5 G#5 F#5 E5", "D#5 E5 F#5 G#5", "G#5 F#5 E5", "F#5 E5 D#5 C#5 B4"]
P_CM = ["E4 G4 B4 C5 B4 G4 E4", "G4 A4 B4 G4", "A4 C5 E5 D5 C5", "B4 A4 G4 E4 D4",
        "C5 C5 B4 A4 G4 E4", "G4 A4 B4 E5 D5 B4", "C5 E5", "A4 B4 D#5 F#5 D#5"]
def pairs_of(lines):                                              # 句（6拍）を2小節に置く: 1小節めに句ぜんぶ、2小節めは空（"-"）
    return [x for l in lines for x in (l, "-")]
# リードのフック（フューチャーサックス。ワルツで大きく回る）
HOOK = ["B5:1 G#5:0.5 E5:0.5 F#5:1", "D#5:2 B4:1", "E5:0.5 F#5:0.5 G#5:1 C#6:1", "B5:2 A5:0.5 G#5:0.5",
        "A5:1 F#5:1 C#5:1", "D#5:1.5 E5:0.5 F#5:1", "E5:1 C#5:0.5 B4:0.5 A4:1", "B4:3"]
HOOK2 = ["B5:1 G#5:0.5 E5:0.5 F#5:1", "D#5:2 B4:1", "E5:0.5 F#5:0.5 G#5:1 C#6:1", "D#6:2 C#6:0.5 B5:0.5",
         "C#6:1 A5:1 F#5:1", "G#5:1.5 A5:0.5 B5:1", "C#6:1 B5:0.5 A5:0.5 G#5:1", "F#5:1.5 D#5:0.5 B4:1"]
_last = mel(P_L, 3); _last[-1] = trn("G#5:1 F#5:1 E5:4")
HOOK = [trn(x) for x in HOOK]; HOOK2 = [trn(x) for x in HOOK2]
MEL = {"前奏": pairs_of(mel(P_C[:4], 0)) + HOOK, "A1": pairs_of(mel(P_A1, 0)), "B1": pairs_of(mel(P_B1, 1)), "サビ1": pairs_of(mel(P_C, 0)),
       "間奏": HOOK + HOOK2, "A2": pairs_of(mel(P_A2, 2)), "B2": pairs_of(mel(P_B2, 2)), "サビ2": pairs_of(mel(P_C, 2)),
       "Cメロ": pairs_of(mel(P_CM, 1)), "ラスサビ": pairs_of(_last), "後奏": ["-"] * 8}
MEL = {k: v for k, v in MEL.items() if k in CH}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v), len(CH[_k]))
    for _j, _l in enumerate(_v):
        if _l == "-": continue
        _w = 6 if (_j + 1 < len(_v) and _v[_j + 1] == "-") else 3
        assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - _w) < 1e-6, (_k, _j, _l)

CH1 = ["くるりまわれ", "かがみのぶたい", "だれもみてない", "よあけでも", "ひびのかずだけ", "つよくひかる", "いちばんきれいな", "わたしでいる",
       "せかいのために", "たたかうすがた", "かがみよりも", "まぶしいでしょう", "ひとりきりの", "ぶとうかいで", "さいごまで", "おどりきる"]
LYR = {"前奏": CH1[:4],
       "A1": ["かかとにうつる", "わたしのかお", "きょうもきれいね", "ささやいて", "よごれたなまえで", "よばれても", "ふりむかないの", "せすじは",
              "はいのなかから", "めざめたあさ", "だれのても", "とどかない", "それでもいいわ", "ひとりなら", "すきに", "おどれるもの"],
       "B1": ["やみにのまれた", "よるのこと", "いまもゆびさきが", "おぼえてる", "だからこそ", "わかるのよ", "ひかりの", "おもさを"],
       "サビ1": CH1, "サビ2": CH1,
       "A2": ["どれすのすそに", "はいがつく", "はらえばまた", "しろくなる", "みにくいものは", "きらいだけど", "じぶんのきずは", "きらいじゃない"],
       "B2": ["とおいなかまの", "わらいごえ", "おなじせいざに", "まだなれない", "ならぶひまで", "このてで", "みちを", "きりひらく"],
       "Cメロ": ["かがみのなかの", "わたしが", "いちどだけ", "ないていた", "みないふりで", "かみをとかし", "また", "まえをむく"],
       "ラスサビ": CH1[:8] + ["われたかけらを", "かんむりにして", "ひとりきりでも", "ぶとうかいは", "おわらない", "よあけまで", "きれいでしょう", "わたし"]}
def phrases_of(n): return [l for l in MEL[n] if l != "-"][:len(LYR[n])]
BAD = [(_k, _j, _w) for _k, _v in LYR.items() if _k in MEL for _j, (_w, _l) in enumerate(zip(_v, phrases_of(_k)))
       if len(morae(_w)) != sum(1 for x in _l.split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("がらす" in w or "わるつ" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

# ================= 楽器 =================
LEAD = S.track("主役 Kawaii のフューチャーサックスのリード", "lead", patch="kfbFutureSax", volume=0.08, pan=0.0, reverb=0.4,
               fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.5},
                   {"type": "hshelf", "freq": 6500, "gain": -3}, {"type": "plate", "mix": 0.3, "size": 3.0, "tone": -0.2}, {"type": "widen", "mix": 0.5}])
XTAL = [S.track(f"Kawaii のガラスの結晶の和音{i + 1}", "keys", patch="kfbDxCrystal", volume=0.012, pan=0.0, reverb=0.45,
                fx=[{"type": "filter", "kind": "highpass", "freq": 450, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.5},
                    {"type": "hshelf", "freq": 7000, "gain": -3}, {"type": "plate", "mix": 0.34, "size": 3.0, "tone": -0.3}, {"type": "widen", "mix": 0.7}]) for i in range(3)]
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="kfbShimmerPad", volume=0.01, pan=0.0, reverb=0.55,
               fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.6},
                   {"type": "plate", "mix": 0.36, "size": 3.4, "tone": -0.3}, {"type": "widen", "mix": 0.75}]) for i in range(3)]
KL, KR = NT.piano(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2201), G2.Strummer(GR, S, 2202)
CRACK = S.track("FX: ガラスが割れる音", "keys", patch="kfbCrushStab", volume=0.03, pan=0.0, reverb=0.45,
                fx=[{"type": "filter", "kind": "highpass", "freq": 1200, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7500, "q": 0.5},
                    {"type": "plate", "mix": 0.42, "size": 3.4, "tone": -0.2}, {"type": "widen", "mix": 0.8}])
GATHER = S.track("FX: かけらが逆回しで集まる音", "guitar", patch="kfbReverseSwell", volume=0.026, pan=0, reverb=0.45, modulate=False,
                 fx=[{"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.6}, {"type": "plate", "mix": 0.38, "size": 3.2, "tone": -0.3}, {"type": "widen", "mix": 0.75}])
GLINT = S.track("FX: 鏡がきらめく音", "keys", patch="kfbOdinEtherealBells", volume=0.012, pan=0.35, reverb=0.5,
                fx=[{"type": "filter", "kind": "highpass", "freq": 1500, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5},
                    {"type": "hshelf", "freq": 7000, "gain": -4}, {"type": "plate", "mix": 0.4, "size": 3.2, "tone": -0.3}, {"type": "widen", "mix": 0.8}])

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def strum(b, pl, pr):                                             # 12マスの型に「----」を足して、16マスの決まりで弾く
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=76, groups=((2, 3, 4), (3, 4, 5)))
    if pl: SL.bar(b, pl + "----", sh_open(b), feel=8)
    if pr: SR.bar(b, pr + "----", TRI[0], feel=8)
def arp(st, b, pat): st.arp(b, pat + "----", sh_open(b))
def bnote(b, lo=33):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); return lo + ((PCX[bn] - lo) % 12)
def ev(events, total=12):
    out = []; pos = 0
    for p, m, L in sorted(events):
        if p > pos: out.append(f"R:{(p - pos) / 4:g}")
        L = min(L, total - p); out.append(f"{N(m)}:{L / 4:g}"); pos = p + L
    if pos < total: out.append(f"R:{(total - pos) / 4:g}")
    return " ".join(out)
def waltz_piano(b, lo=40, center=62, soft=False):                # ワルツの左手（1拍め）と右手（2・3拍め）
    KL.bar(b, f"{N(bnote(b, lo))}:1 R:2" if not soft else f"{N(bnote(b, lo))}:3")
    held(KR, b, center, "R:1 ?:0.9, ?:1," if not soft else "R:1 ?:2,")
def bass_waltz(b, i, style="a"):                                  # 指弾き: 場面ごとに形を変える（ワルツの根音と5度・のばし・2拍ずつのヘミオラ・上へ歩く）
    r = bnote(b); f5 = r + 7 if r + 7 <= 50 else r - 5; o = r + 12
    F = {"a": (f"{N(r)}:3", f"{N(r)}:2 {N(f5)}:1", f"{N(r)}:1 R:1 {N(o)}:1", f"{N(r)}:3"),
         "b": (f"{N(r)}:2 {N(f5)}:1", f"{N(r)}:1.5 {N(o)}:0.5 {N(f5)}:1", f"{N(r)}:1 {N(f5)}:1 {N(o)}:1", f"R:0.5 {N(r)}:2.5"),
         "c": (f"{N(r)}:1.5 {N(o)}:1.5", f"{N(r)}:2 {N(f5)}:0.5 {N(o)}:0.5", f"{N(r)}:1 R:0.5 {N(r)}:0.5 {N(f5)}:1", f"{N(o)}:1 {N(f5)}:1 {N(r)}:1")}[style]
    BASS.bar(b, F[i % 4])
ARP = ("0-2-3-4-3-2-", "0---3-4-5-4-", "1-3-4---5-3-")
ST_V = "D---d-u-d-u-"; ST_V2 = "D-u-d-u-d-u-"; ST_SOFT = "D-------d---"
# ワルツのドラム（12マス）。ふつう: 1拍めにキック、2・3拍めは軽いスネアとハイハット
NO = "." * 12
DV = {"thin": [dict(k="X...........", s=NO, h="....x...x...", t=NO, c=NO), dict(k="X.......x...", s=NO, h="....x...x...", t=NO, c=NO)],
      "mid": [dict(k="X...........", s="....x...x...", h="x.x.x.x.x.x.", t=NO, c=NO), dict(k="X.........x.", s="....x...x..o", h="x.x.x.x.x.x.", t=NO, c=NO)],
      "big": [dict(k="X.......x...", s="....X...x...", h=NO, t=NO, c="r...r...r..."), dict(k="X.....x.....", s="....X...X...", h=NO, t=NO, c="r.r.r.r.r.r."),
              dict(k="X.......x.x.", s="....X...x..o", h=NO, t=NO, c="r...r...r...")]}
FILLS = [dict(k="X...........", s="....o.o.X.XX", h=NO, t=NO, c=NO), dict(k="X...........", s="....X.......", h=NO, t="......1.2.34", c=NO),
         dict(k="X.....X.....", s="........XXXX", h=NO, t=NO, c=NO)]
DRR = _rnd.Random(2203)
def drum(b, style, i, L, fill_every=8, crash_first=False):
    bar = dict(DV[style][(i // 2 + DRR.randrange(2)) % len(DV[style])])
    if i % fill_every == fill_every - 1 or i == L - 1: bar = dict(DRR.choice(FILLS))
    if crash_first and i == 0: bar["c"] = "c" + bar["c"][1:]
    put_bar(D, b, bar)
GR_ = _rnd.Random(2204)
def glint(b):
    tones_ = sorted(voice(S.chords[b], 88, 3)); GLINT.bar(b, ev([(GR_.choice((0, 2, 4, 6)), tones_[GR_.randrange(3)], 6)]))

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if ln != "-":
        k = sum(1 for x in MEL[n][:i] if x != "-")
        if VOCAL and n in LYR and k < len(LYR[n]):
            V.bar(b, ln); LY.bar(b, ln, LYR[n][k])
        else:
            LEAD.bar(b, ln)
    if n == "前奏":
        if i < 8:                                             # サビの頭を、歌とピアノのワルツだけで
            waltz_piano(b, center=64); held(PAD, b, 62, "?:3") if i >= 4 else None
            if i == 7: GATHER.bar(b, "E4:3")
        else:                                                 # ガラスが割れて、バンドが入る（フック）
            if i == 8: CRACK.bar(b, "E6:1 R:2")
            j = i - 8; strum(b, ST_V, None); arp(SR, b, ARP[j % 3]); bass_waltz(b, j, "b"); waltz_piano(b); held(XTAL, b, 74, "R:1 ?:0.5 R:0.5 ?:0.5 R:0.5")
            held(PAD, b, 64, "?:3"); drum(b, "mid", j, 8, crash_first=True)
            if j % 2 == 1: glint(b)
    elif n in ("A1", "A2"):                                   # 近く: クリーンギターの分散和音・ピアノのワルツ・ベース。A2 は明るく、結晶の音が少し
        arp(SR, b, ARP[(i // 2) % 3]); waltz_piano(b, soft=(n == "A1" and i < 8)); bass_waltz(b, i, "a")
        drum(b, "thin" if n == "A1" and i < 16 else "mid", i, L, fill_every=16)
        if n == "A2" and i % 4 == 2: held(XTAL, b, 76, "R:1 ?:2")
        if n == "A1" and i % 8 == 5: glint(b)
    elif n in ("B1", "B2"):                                   # だんだん強く: 両方のギターが入り、最後にかけらが逆回しで集まる
        strum(b, ST_V if i >= 8 else ST_SOFT, None); arp(SR, b, ARP[i % 3]); waltz_piano(b); bass_waltz(b, i, "b"); held(PAD, b, 62, "?:3")
        drum(b, "mid", i, L, fill_every=8)
        if i >= L - 2: GATHER.bar(b, "E4:3")
        if last: put_bar(D, b, dict(k="X...........", s="....X.X.XXXX", h=NO, t=NO, c=NO))
    elif n in ("サビ1", "サビ2", "ラスサビ"):                    # 強く広く: かき鳴らし・ライドのワルツ・結晶の和音・ピアノ・きらめき
        stop = n == "ラスサビ" and i >= L - 2
        if stop:                                              # 全員が止まり、「わたし」だけ
            if i == L - 2: put_bar(D, b, dict(k="X...........", s=NO, h=NO, t=NO, c="c...........")); KL.bar(b, f"{N(bnote(b, 40))}:3"); held(KR, b, 64, "?:3,")
            if i == L - 1: GLINT.bar(b, ev([(4, 88, 8)]))
            continue
        strum(b, ST_V2 if i % 4 < 2 else ST_V, ST_V); bass_waltz(b, i, "c"); waltz_piano(b, center=64); held(XTAL, b, 76, "R:1 ?:0.5 R:0.5 ?:0.5 R:0.5"); held(PAD, b, 64, "?:3")
        drum(b, "big", i, L, crash_first=True)
        if i % 4 == 3: glint(b)
    elif n == "間奏":                                         # フューチャーサックスのフック（2回め は高く）
        strum(b, ST_V2, ST_V); bass_waltz(b, i, "b" if i < 8 else "c"); waltz_piano(b); held(XTAL, b, 74, "R:1 ?:0.5 R:0.5 ?:0.5 R:0.5"); held(PAD, b, 64, "?:3")
        drum(b, "big" if i >= 8 else "mid", i, L, crash_first=(i in (0, 8)))
        if i % 2 == 1: glint(b)
    elif n == "Cメロ":                                         # 夢の中（変ロ長調）: ピアノと広がりと歌だけ。後半でギターの分散和音とベース
        waltz_piano(b, soft=True, center=60); held(PAD, b, 60, "?:3")
        if i >= 8: arp(SR, b, ARP[i % 3]); BASS.bar(b, f"{N(bnote(b))}:3")
        if i % 4 == 1: glint(b)
        if i >= L - 2: GATHER.bar(b, "E4:3")
        if last: put_bar(D, b, dict(k="X...........", s="......X.XXXX", h=NO, t=NO, c=NO))
    elif n == "後奏":                                         # ガラスの響きが消えていく
        if i == 0: held(XTAL, b, 76, "?:3"); held(PAD, b, 64, "?:3")
        if i == 1: GLINT.bar(b, ev([(0, 92, 12)]))
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の10曲め（美しさを誇り、ひとりで戦う人）。初めての3拍子（ワルツ・168・ニ長調、Cメロだけ変ロ長調）。"
          "辞書のバンドとピアノに、Kawaii のフューチャーサックスのリード・ガラスの結晶の和音・きらめき。オリジナルの FX「ガラスが割れる音」「かけらが逆回しで集まる音」「鏡がきらめく音」。"
          "歌とピアノのワルツだけで始まり、ガラスが割れてバンドが入る。最後は「わたし」だけが残る。自作")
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
for _st in (SL, SR): _vel_safe(_st, js)
save(path, js)
FG = {"前奏": 2.5, "A1": 2.3, "B1": 2.2, "サビ1": 1.8, "間奏": 1.9, "A2": 2.2, "B2": 2.2, "サビ2": 1.85, "Cメロ": 2.8, "ラスサビ": 1.9, "後奏": 2.8}
FG = {k: v for k, v in FG.items() if k in CH}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
if not PREVIEW: scene_gain(path, S, {"A1": 0.92, "A2": 0.95, "サビ1": 1.15, "サビ2": 1.18, "ラスサビ": 1.25}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
MIXDB = {"指弾き": -4.0, "ピアノ": 3.0, "ギター（クリーン）": 3.0, "主役": 6.0, "結晶": 1.0, "うしろ": 0.0, "FX: ガラス": 2.0, "FX: かけら": 0.5, "FX: 鏡": 0.0}
if VOCAL:
    for _k in ("ギター", "ピアノ", "結晶"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL and not PREVIEW:                                                          # 調声: キュートの1種類で、自信たっぷりに。A は近く軽く、サビは澄んで張る
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        on = abs(x["pos"] % 3) < 1e-6; down = x["prev"] is not None and x["midi"] < x["prev"]
        if k in ("verse", "intro"):
            if x["head"]: mk += "/"
            elif L_ <= 0.5 and not on: mk += "?"
            if x["tail"] and L_ >= 2: mk += "~"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 1.5: mk += "~"
            elif on: mk += "!"
        elif k == "chorus":                                   # ワルツの1拍めは強く、跳ね上がる音はしゃくり、長い音は遅いビブラート
            if x["head"]: mk += "!/"
            elif up and x["midi"] >= x["prev"] + 4: mk += "/"
            elif on: mk += "!"
            elif L_ <= 0.5: mk += "?"
            if L_ >= 2: mk += "~"
            if x["tail"] and L_ >= 2 and down: mk += "\\"
        elif k == "bridge":
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 12, "pre": 16, "chorus": 24, "bridge": 10, "outro": 10, "intro": 14, "solo": 10},
                 scoop=0.3, slash=0.55, vib_min_beats=1.5, vib_start=0.45, auto=0.3, breaths=0.0, head_fade=0.05,
                 humanPitch=0.7, legato=0.03, glide=1.2, vibratoRate=5.2, endDecay=3.0)
    base = {"intro": -0.05, "verse": -0.12, "pre": -0.02, "chorus": 0.2, "bridge": -0.25}
    dyn = []; _hr = _rnd.Random(2208)
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.24 if k_ in ("pre", "bridge") else 0.08); w = _hr.uniform(-0.03, 0.03)
            dyn += [[st, base[k_] + lift - 0.08 + w], [st + 1, base[k_] + lift + 0.08 + w], [st + 3, base[k_] + lift + 0.12 + w], [st + 5.5, base[k_] + lift - 0.06 + w]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.25} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ in LYR]
    save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    harmony(path, S, [("ラスサビ", 16, 29, Key("D", "major", 4))], steps=2, vol=0.2)
    sing_ends(path, S, human=0.75)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and not p_.get("role", "").startswith("歌の役")]
save(path, js)
