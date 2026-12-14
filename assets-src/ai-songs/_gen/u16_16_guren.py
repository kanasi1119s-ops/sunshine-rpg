# U16-16「さすらい盃」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…各キャラクター事に作りましょう。」→ 6曲め（紅蓮）
#   月夜に独りで酒を飲む流れ者の剣士。熱かった昔と姉の記憶 →「咲いても十日」を笑って受け入れる → 刀を抜かずに乾杯 → また歩き出す。
#   名前・ゲームの言葉は入れない。歌詞と表を見せて 2026-12-14「良い」（「歌っている」は「っ」が入るので「歌う声」に直した）。
# 眠れない辞書が主体（バンドとピアノは nikke_tone・ギターは辞書のクリーン）。シンセは Kawaii future bass（夢のようなリード・ガラスのベル・きらめく広がり）。
# 今までの NIKKE 曲とちがう所: 3連の跳ねるノリ（swing 0.8＝ほぼ3連のシャッフル・100）／ホ短調にドリアの C# を混ぜる／酒を注ぐ音で始まり、刀を納める「キン」で止まる。
# この曲だけの音（オリジナルの FX・曲の中に重ねる）: ①酒を注ぐ音（ノイズの細い流れ）②鈴（笠の鈴・小刻みに3つ）③刀の鍔鳴り（高いベルの一打＋大きな残響）④花びらが舞うベル（上から下へ落ちる）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
SWING = 0.8                                                     # 8分の裏を 0.8/6 拍おそく（0.633 拍め＝ほぼ3連）。歌は作曲ソフトで跳ねないので、台本で同じだけずらす

S = Song("99", "u16-16-guren", "さすらい盃（仮）", "Wandering Cup", 100, 4, "E", "minor", "眠れない辞書の曲調＋Kawaii のシンセ（100・ホ短調・3連のシャッフル）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

INTRO = ["Em9", "Em9", "A9", "A9", "Cmaj9", "B7sus4"]
AC = ["Em9", "Em9", "A9", "A9", "Cmaj9", "Bm7", "Am9", "B7sus4", "Em9", "Em9", "A9", "A9", "Gmaj9", "F#m7", "Cmaj9", "B7"]
A2C = ["Em9", "A9", "Em9", "A9", "Cmaj9", "Bm7", "Am9", "B7sus4"]
BC = ["Cmaj9", "D", "Bm7", "Em9", "Cmaj9", "D", "Am9", "B7sus4"]
CHO = ["Gmaj9", "D/F#", "Em9", "Cmaj9", "Am9", "D", "Gmaj9", "B7sus4", "Gmaj9", "D/F#", "Em9", "A9", "Cmaj9", "Bm7", "Am9", "B7sus4"]
CH = {"前奏": INTRO, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": ["Em9", "A9", "Cmaj9", "B7sus4"] * 2, "A2": A2C, "B2": BC, "サビ2": CHO,
      "ソロ": ["Cmaj9", "D", "Bm7", "Em9", "Cmaj9", "D", "A9", "B7sus4"], "Cメロ": ["Cmaj9", "Bm7", "Am9", "Em9", "Cmaj9", "Bm7", "Am9", "B7sus4"],
      "ため": ["Cmaj9", "B7sus4"], "ラスサビ": CHO[:15] + ["Em9"], "後奏": ["Em9", "Em9"]}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus", "ソロ": "solo",
        "Cメロ": "bridge", "ため": "pre", "ラスサビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {4, 6, 7, 9, 11, 1, 2}                                     # E ドリア（C# の明るさ）

# ---- 歌の旋律: 音の高さは1行ずつ手で決め、リズムは型から行ごとに選ぶ（同じ形が続かないように） ----
T = {3: ["R:1 x:1 x:1 x:1", "x:1 x:1 x:2", "R:2 x:0.5 x:0.5 x:1"],
     4: ["R:1 x:0.5 x:0.5 x:1 x:1", "x:0.5 x:0.5 x:1 x:2", "R:0.5 x:0.5 x:1 x:0.5 x:1.5"],
     5: ["R:0.5 x:0.5 x:0.5 x:0.5 x:1 x:1", "x:0.5 x:0.5 x:0.5 x:0.5 x:2", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:1 x:0.5 x:0.5 x:1 x:1"],
     6: ["R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:1", "x:1 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5"],
     7: ["R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "R:1 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5",
         "x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:0.5 x:0.5", "x:1 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5"],
     8: ["x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:1"]}
def line(pitches, k, seed):
    ps = pitches.split(); t = T[len(ps)]; tmpl = t[(k * 3 + seed) % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, seed): return [line(p, k, seed) for k, p in enumerate(rows)]
P_A1 = ["B3 D4 E4 E4 D4 E4 G4", "A4 G4 E4 D4 E4 E4", "B3 D4 E4 G4 A4 G4 E4", "D4 E4 D4 B3 A3 B3 D4",
        "E4 G4 A4 B4 A4 G4 A4", "B4 A4 G4 E4 G4 A4", "G4 A4 B4 D5 B4 A4 G4", "A4 G4 E4 D4 E4",
        "E4 E4 G4 A4 B4 B4 A4", "G4 A4 C#5 B4 A4 B4", "B4 B4 A4 G4 A4 B4 D5", "E5 D5 B4 A4 B4",
        "G4 A4 B4 A4 G4 E4 G4", "A4 G4 E4 D4 E4", "D4 E4 G4", "E4 D4 E4"]
P_A2 = ["B3 D4 E4 G4 E4 D4 E4", "G4 A4 G4 E4 D4", "E4 G4 A4 B4 A4 G4 A4", "B4 D5 B4 A4 G4",
        "G4 A4 B4 D5 B4 A4 G4", "A4 B4 A4 G4 E4 G4", "E4 G4 A4 B4 D5 E5 D5", "B4 A4 G4 A4 B4"]
P_B1 = ["G4 G4 A4 B4 A4 G4 E4 G4", "A4 B4 D5 B4 A4", "C5 B4 A4 G4 A4", "B4 A4 F#4 E4 F#4",
        "G4 A4 B4 B4 A4 B4 D5", "E5 D5 B4 A4 B4", "C5 C5 B4 A4 G4 A4", "B4 C#5 D5 E5 F#5"]
P_B2 = ["E4 G4 A4 B4 A4", "B4 A4 G4 A4 B4 D5", "E5 D5 B4 A4 B4", "A4 G4 E4 G4 A4",
        "G4 A4 B4 D5 B4 A4 B4", "D5 E5 D5 B4 A4", "C5 B4 A4 B4", "C#5 D5 E5 F#5 E5"]
P_C = ["B4 D5 E5 B4 D5 E5", "F#5 E5 D5 B4 A4 B4 D5", "E5 D5 B4 A4 G4 A4 B4", "A4 G4 E4 G4 A4",
       "B4 B4 D5 E5 F#5 E5 D5 B4", "D5 E5 G5 F#5 E5 D5", "E5 D5 B4 A4", "B4 A4 G4 A4 B4",
       "B4 D5 E5 E5 F#5 E5 D5", "E5 D5 B4 A4 B4 D5", "E5 E5 D5 B4 D5 E5 G5", "F#5 E5 D5 B4 A4 B4",
       "G4 A4 B4 D5 E5 D5 B4", "A4 B4 D5 B4 A4", "G4 A4 B4 A4 G4", "A4 F#4 E4"]
P_L = list(P_C)
P_L[1] = "F#5 E5 D5 B4 A4 B4"; P_L[3] = "A4 G4 E4 G4 A4 B4"; P_L[6] = "E5 D5 B4"; P_L[7] = "B4 A4 G4 A4 B4"
P_L[9] = "E5 D5 B4 A4 B4 D5"; P_L[11] = "F#5 E5 D5 B4 A4 B4"
P_L[13] = "A4 B4 D5 E5 D5"; P_L[15] = "B4 F#4 E4"                 # 最後の「ままで」は B から下りて主音で終わる（1番は A から）
P_CM = ["E4 E4 G4 A4 G4 E4", "D4 E4 G4 A4 B4 A4", "B4 B4 A4 G4 A4 B4 D5", "E5 D5 B4 A4 B4",
        "G4 A4 B4 D5 E5 D5 B4", "D5 E5 F#5 E5 D5 B4", "A4 B4 D5", "E5 D5 B4 A4 B4"]
HOOK = ["R:1 E5:0.5 F#5:0.5 G5:1 F#5:0.5 E5:0.5", "D5:1.5 B4:0.5 A4:1 R:1", "R:1 C#5:0.5 D5:0.5 E5:1 D5:0.5 B4:0.5", "A4:3 R:1",
        "R:1 E5:0.5 F#5:0.5 G5:1 A5:0.5 G5:0.5", "F#5:1 E5:0.5 D5:0.5 E5:2", "R:0.5 B4:0.5 D5:0.5 E5:0.5 G5:1 F#5:1", "E5:4"]
SOLO = ["R:0.5 B4:0.5 E5:0.5 F#5:0.5 G5:1 E5:1", "D5:0.5 E5:0.5 B4:1 R:2", "R:1 A5:0.5 G5:0.5 F#5:0.5 E5:0.5 D5:1", "C#5:2 A4:2",
        "R:0.5 G5:0.25 A5:0.25 B5:1 A5:0.5 G5:0.5 F#5:1", "E5:1 D5:0.5 E5:0.5 F#5:2", "R:1 B5:0.5 A5:0.5 G5:0.5 F#5:0.5 E5:1", "E5:2 D5:1 B4:1"]
MEL = {"前奏": ["R:4"] * 6, "A1": mel(P_A1, 0), "B1": mel(P_B1, 1), "サビ1": mel(P_C, 2), "間奏": HOOK, "A2": mel(P_A2, 4), "B2": mel(P_B2, 2),
       "サビ2": mel(P_C, 1), "ソロ": SOLO, "Cメロ": mel(P_CM, 3), "ため": ["R:4"] * 2, "ラスサビ": mel(P_L, 0), "後奏": ["R:4"] * 2}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

CH1 = ["さいてさいて", "とおかもたたず", "いろはうつろう", "それでいい", "やいばにやどした", "あのことばを", "いまなら", "わかるから",
       "ふりかえらずに", "あるいてゆく", "こぼれたさけも", "そらのしずく", "またあうひまで", "このみちで", "ほろよいの", "ままで"]
LYR = {"A1": ["かさをかたむけ", "つきをうつす", "ひとくちのめば", "よるがほどける", "さびたせんろを", "まくらにして", "かぜのうわさは", "ききながす",
              "おわれるみでも", "かまわないさ", "ちじょうのさけは", "うまいから", "すずのなるほう", "あしまかせ", "きょうも", "ひとり"],
       "B1": ["むかしのやいばは", "あつすぎて", "なにもかも", "きりすてた", "となりでわらう", "あのひとが", "とめてくれた", "よるもある"],
       "サビ1": CH1, "サビ2": CH1,
       "A2": ["すなのみやこの", "ひのしたで", "まいごのこらが", "うたうこえ", "かたなをおさめ", "みみをすます", "まもるりゆうは", "それでいい"],
       "B2": ["ねえさんの", "せなかばかり", "おいかけた", "あのころも", "いまはじぶんの", "あしあとが", "うしろに", "のびている"],
       "Cメロ": ["さやのなかで", "ねむるほのお", "よべばいつでも", "めをさます", "だけどこんやは", "つきがきれい", "ひとつ", "かんぱいを"],
       "ラスサビ": ["さいてさいて", "ちるさだめも", "わらいとばして", "さけにうかべ", "やいばにやどした", "あのことばを", "むねに", "だきしめて",
                "なもなきはなを", "ふまぬように", "ゆるりとかさを", "かぶりなおす", "またあうひまで", "このみちで", "ほろよいの", "ままで"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("さすらい" in w or "さかずき" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

# ================= 楽器（バンドとピアノは辞書の音色・シンセは Kawaii future bass・空間は残響と広がり（エコーなし）・高い所は最初から丸める） =================
LEAD = S.track("主役 Kawaii の夢のようなリード", "lead", patch="kfbDreamLead", volume=0.08, pan=0.0, reverb=0.42,
               fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4600, "q": 0.5},
                   {"type": "hshelf", "freq": 6000, "gain": -3}, {"type": "peq", "freq": 3000, "gain": -1.5, "q": 1.4},
                   {"type": "plate", "mix": 0.3, "size": 2.8, "tone": -0.25}, {"type": "widen", "mix": 0.45}])
PAD = [S.track(f"うしろのきらめく広がり{i + 1}", "pad", patch="kfbShimmerPad", volume=0.011, pan=0.0, reverb=0.6,
               fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.6},
                   {"type": "plate", "mix": 0.32, "size": 3.2, "tone": -0.3}, {"type": "widen", "mix": 0.65}]) for i in range(3)]
KL, KR = NT.piano(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2161), G2.Strummer(GR, S, 2162)
# ①酒を注ぐ音: ノイズの細い流れ（1.5〜5kHz に通す。「とくとく」の粒は作らない＝ポコポコの音にしない）
POUR = S.track("FX: 酒を注ぐ音", "pad", patch="fxRiser", volume=0.02, pan=0.3, reverb=0.3,
               fx=[{"type": "filter", "kind": "highpass", "freq": 1500, "q": 0.7}, {"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.8},
                   {"type": "plate", "mix": 0.2, "size": 1.6, "tone": -0.2}])
# ②鈴: 高い鈴の粒を 16分で小刻みに3つ（笠の鈴が揺れる）
SUZU = S.track("FX: 笠の鈴", "keys", patch="kfbBrightBells", volume=0.014, pan=-0.35, reverb=0.45,
               fx=[{"type": "filter", "kind": "highpass", "freq": 1500, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.5},
                   {"type": "reverb", "mix": 0.25}, {"type": "widen", "mix": 0.6}])
# ③刀の鍔鳴り: 高いガラスのベルの一打を、大きな残響で長く（キン…）
TSUBA = S.track("FX: 刀の鍔鳴り", "keys", patch="kfbDxBell", volume=0.03, pan=0.0, reverb=0.6,
                fx=[{"type": "filter", "kind": "highpass", "freq": 900, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5},
                    {"type": "plate", "mix": 0.45, "size": 3.6, "tone": -0.2}, {"type": "widen", "mix": 0.5}])
# ④花びらが舞うベル: 和音の音を上から下へ、まばらに落とす
PETAL = S.track("FX: 花びらが舞うベル", "keys", patch="kfbOdinGlassybell", volume=0.016, pan=0.25, reverb=0.55,
                fx=[{"type": "filter", "kind": "highpass", "freq": 900, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.5},
                    {"type": "plate", "mix": 0.35, "size": 3.0, "tone": -0.3}, {"type": "widen", "mix": 0.75}])
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.016, pan=0, reverb=0.3)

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
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=76, groups=((2, 3, 4), (3, 4, 5)))
    if pl: SL.bar(b, pl, sh_open(b), feel=fe)
    if pr: SR.bar(b, pr, TRI[0], feel=fe)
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
FZR = _rnd.Random(2160)
def petal(b, n=4, start=2):                                     # 花びら: 上の音から、ゆっくり不ぞろいに落ちる
    t = tones(b, 79); t = [x + 12 if x < 84 else x for x in t]; t = sorted(set(min(x, 96) for x in t), reverse=True)
    pos = start; evs = []
    for k in range(n):
        if pos >= 16: break
        evs.append((pos, t[k % len(t)] - (12 if k >= len(t) else 0), 2)); pos += FZR.choice((2, 3, 3, 4))
    PETAL.bar(b, ev(evs))
def suzu(b, pos=12): SUZU.bar(b, ev([(pos, 93, 1), (pos + 1, 91, 1), (pos + 2, 93, 2)]))
def tsuba(b, pos=0): TSUBA.bar(b, ev([(pos, 95, 8), (pos, 88, 8)]) if pos < 8 else ev([(pos, 95, 16 - pos)]))

# ---- 弾き方（シャッフルなので8分が跳ねる。休符で間を作る） ----
ST_SH = ("D-u-D-u-D-u-D-u-", "D-u---u-D-u-D---")             # 8分のシャッフルのかき鳴らし
ST_SP = ("D-------D-u-----", "D-----u-----D---")              # まばらに残して響かせる（Bメロ）
ST_CH = ("D---D-u---u-D-u-", "D-u---u-D---D-u-")             # サビの食い
ST_ST = ("D---------------", "D-------D-------")
ARP = ("0-2-1-3-2-4-3-2-", "0---3-1-4---2-3-", "1-3-0---4-2-3-1-")
# ベース: シャッフルの根音と5度・オクターブ（今までの曲の型とかぶらないように、2拍めの裏と4拍めの裏で動く）
BA = (("x-----x-x-----x-", "0 4 0 3"), ("x-------x-x---x-", "0 0 4 2"))
BB = (("x---------x-----", "0 4"), ("x-------x-----x-", "0 4 3"))
BCH = (("x---x-x-x---x-x-", "0 7 4 0 7 6"), ("x-x---x-x---x-x-", "0 7 4 0 4 2"))
BSOLO = (("x-x-x-x-x-x-x-x-", "0 2 4 5 7 5 4 2"), ("x-x-x-x-x-x-x-x-", "0 4 7 8 7 4 2 a"))   # ソロ: 歩くように動くベース（指で）

# ---- ドラム（手で書く: シャッフルのノリ・ゴースト・アクセント・ライド・タム。場面ごとに型を変え、同じ型を続けない） ----
DV = {   # 歌の場面（A）: ハイハットのシャッフル＋スネアのゴースト
    "A": [dict(k="X.....x...X.....", s="....X..o....X..o", h="x.x.x.x.x.x.x.x."), dict(k="X.........X..x..", s="....X.o.....X...", h="x.x.x.x.x.x.x.x."),
          dict(k="X.....x...X.....", s="..o.X.......X.o.", h="x.x.x.x.x.x.x.x."), dict(k="X.........x.X...", s="....X..o....X...", h="x.x.x.x.x.x.x.x.")],
    "B": [dict(k="X.........x.....", s="........X.......", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....x.........", s="........X.....o.", h=NO, c="r.r.r.r.r.r.r.r.")],
    "C": [dict(k="X.....x.X.....x.", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...X.x...", s="....X.......X..o", h="x.x.x.x.x.x.x.x."),
          dict(k="X.....x.X.......", s="....X..o....X...", h="x.x.x.x.x.x.x.x."), dict(k="X...x.....X.x...", s="....X.......X.X.", h="x.x.x.x.x.x.x.x.")],
    "R": [dict(k="X.....x.X.....x.", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....x...X.x...", s="....X..o....X...", h=NO, c="r.r.rr.r.r.r.rr.")],
}
FILLS = [dict(k="X.......X.......", s="....X...X.x.X.XX", h=NO, t="............3.4."), dict(k="X.......X.......", s="....X.......o.o.", h=NO, t="........1.2.3.4."),
         dict(k="X.....x.........", s="....X.....X.X...", h=NO, t="..........2.3.4."), dict(k="X...............", s="........X.X.X.XX", h=NO, t="....1...2...3...")]
DRR = _rnd.Random(2163)
def drum(b, style, i, L, fill_every=8, crash_first=False):
    bar = dict(DV[style][(i // 2 + DRR.randrange(2)) % len(DV[style])]); bar.setdefault("t", NO); bar.setdefault("c", NO)
    if i % fill_every == fill_every - 1 or i == L - 1: bar = dict(DRR.choice(FILLS)); bar.setdefault("c", NO)
    if crash_first and i == 0: bar["c"] = "c" + bar["c"][1:]
    put_bar(D, b, bar)

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, ln)
    if n == "前奏":                                           # 酒を注ぐ音と鈴 → クリーンギターの分散和音。後半で花びらと広がり
        SR.arp(b, ARP[i % 3], sh_open(b))
        if i == 0: POUR.bar(b, "R:1 E5:2.5 R:0.5")
        if i in (1, 3): suzu(b)
        if i >= 2: held(PAD, b, 62, "?:4"); petal(b, 3, 4)
        if i >= 4: BASS.bar(b, f"{N(bnote(b))}:2 R:2" if i == 4 else f"{N(bnote(b))}:3 R:1"); KL.bar(b, f"{N(bnote(b, 45))}:4")
        if last: RIS.bar(b, "C4:4"); put_bar(D, b, dict(k=NO, s="............o.o.", h=NO, t="............3.4.", c=NO))
    elif n in ("A1", "A2"):                                   # ベースと歌で語る。分散和音は小さく残す。後半でハイハットとかき鳴らし
        half = i >= L // 2
        bline(b, *BA[i % 2])
        if not half: SR.arp(b, ARP[(i + 1) % 3], sh_open(b)); KL.bar(b, f"{N(bnote(b, 45))}:4")
        else: strum(b, ST_SH[i % 2], None); drum(b, "A", i, L); held(KR, b, 64, "R:0.5 ?:1.5, R:1 ?:1,")
        if not half and i % 2 == 1: put_bar(D, b, dict(k="X...............", s=NO, h="....x.......x...", t=NO, c=NO))
        if n == "A1" and i == 12: suzu(b, 13)
        if n == "A2" and i == 0: held(PAD, b, 62, "?:4")
    elif n in ("B1", "B2"):                                   # ドラムが半分の速さで入り、ためる。最後に上がっていく音
        strum(b, ST_SP[i % 2], None); SR.arp(b, ARP[i % 3], sh_open(b)); bline(b, *BB[i % 2]); held(PAD, b, 64, "?:4")
        held(KR, b, 67, "?:2, ?:2,") if i % 2 == 0 else None
        drum(b, "B", i, L, fill_every=99)
        if i == L - 2: petal(b, 4, 2)
        if last: RIS.bar(b, "C4:4")
    elif n in ("サビ1", "サビ2", "ラスサビ"):                    # 跳ねるリズムで、ほろ酔いの明るさ。頭で花びら。サビ2 はライドで刻む
        strum(b, ST_CH[i % 2], ST_SH[(i + 1) % 2]); bline(b, *BCH[i % 2]); held(PAD, b, 66, "?:4")
        held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,"); KL.bar(b, f"{N(bnote(b, 40))}:2 {N(bnote(b, 40) + 7)}:2")
        drum(b, "R" if n == "サビ2" and i < 8 else "C", i, L, crash_first=True)
        if i in (0, 8): petal(b, 5, 2)
        if i == 7: suzu(b, 12)
        if n == "ラスサビ" and last:                              # 刀を納める「キン」で、全員ぴたりと止まる
            SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", TRI[0] or sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:1 R:3")
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
    elif n == "間奏":                                         # Kawaii の夢のようなリードのフック。ギターはまばら、ドラムはライドで
        strum(b, ST_SP[i % 2], None); bline(b, *BCH[i % 2]); held(PAD, b, 64, "?:4"); KL.bar(b, f"{N(bnote(b, 45))}:4")
        drum(b, "R", i, L, crash_first=True)
        if i % 4 == 3: petal(b, 3, 6)
    elif n == "ソロ":                                         # リードのソロ。ベースが歩くように動く（ギターは刻まず、和音を置く）
        strum(b, ST_ST[i % 2], None); bline(b, *BSOLO[i % 2]); held(PAD, b, 64, "?:4"); held(KR, b, 64, "?:1.5, ?:2.5,")
        drum(b, "C", i, L, crash_first=True)
        if last: RIS.bar(b, "C4:4")
    elif n == "Cメロ":                                         # 音を減らして月だけ: ピアノと広がり、あとからベース。最後に鍔鳴り
        held(KR, b, 62, "?:2, ?:2,") if i % 2 == 0 else held(KR, b, 62, "R:1 ?:3,"); KL.bar(b, f"{N(bnote(b, 45))}:4"); held(PAD, b, 60, "?:4")
        if i >= 2: BASS.bar(b, f"{N(bnote(b))}:4")
        if i >= 4: SR.arp(b, ARP[i % 3], sh_open(b))
        if i == 3: petal(b, 4, 4)
        if last: tsuba(b, 12)
    elif n == "ため":                                         # ラスサビの前: ライドの8分 → スネアで詰める
        held(PAD, b, 64, "?:4"); strum(b, ST_SH[0], None); BASS.bar(b, " ".join([f"{N(bnote(b))}:0.5"] * 8))
        put_bar(D, b, dict(k="X...X...X...X...", s=("....X.......X.X.", "X.X.X.X.XxXxXXXX")[i], h=NO, t=NO, c="r.r.r.r.r.r.r.r." if i == 0 else NO))
        if i == 0: RIS.bar(b, "D4:8")
    elif n == "後奏":                                         # 刀を納めた余韻: 鍔鳴りと、広がりの和音と花びらだけが消えていく
        held(PAD, b, 62, "?:4")
        if i == 0: tsuba(b, 0); petal(b, 3, 6)
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の6曲め（月夜に独りで酒を飲む流れ者の剣士）。100・ホ短調（ドリアの C#）・3連のシャッフル。バンドとピアノは辞書の音色、"
          "シンセは Kawaii future bass（夢のようなリード・きらめく広がり）。オリジナルの FX「酒を注ぐ音」「笠の鈴」「刀の鍔鳴り」「花びらが舞うベル」。"
          "酒を注ぐ音とギターだけで始まり、最後は刀を納める音でぴたりと止まる。自作")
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
FG = {"前奏": 2.4, "A1": 2.4, "B1": 2.2, "サビ1": 1.8, "間奏": 2.0, "A2": 2.3, "B2": 2.2, "サビ2": 1.9, "ソロ": 1.9, "Cメロ": 2.8, "ため": 2.1, "ラスサビ": 2.0, "後奏": 2.4}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.85, "A2": 0.88, "サビ1": 1.2, "サビ2": 1.22, "ラスサビ": 1.3}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = SWING; js["swing16"] = 0.0
MIXDB = {"指弾き": -4.5, "ピアノ": 0.5, "ギター": -1.5, "主役": 1.5, "FX: 酒": 1.0, "FX: 笠": 0.0, "FX: 刀": 1.5, "FX: 花びら": 0.0, "うしろ": -0.5, "上がっていく": -0.6}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろ"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）: クリアの声を低めの音域で、力を抜いて語るように。歌手らしい歌い方（緋色のしんがり v4 の考え方）を、ほろ酔いの軽さに合わせて弱めに
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        on = abs(x["pos"] % 1) < 1e-6; down = x["prev"] is not None and x["midi"] < x["prev"]
        if k == "verse":                                      # 語り: 句の頭はやわらかくしゃくる・裏の短い音は軽く・句の終わりは力を抜いて下げる
            if x["head"]: mk += "/"
            elif L_ <= 0.5 and not on: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                      # ため: 長い音はふくらませる
            if x["head"]: mk += "/"
            if L_ >= 1: mk += "~"
            elif L_ <= 0.5 and not on: mk += "?"
        elif k == "chorus":                                   # 張る: 跳ね上がる音はしゃくり、拍の頭は強く、長い音はビブラート
            if x["head"]: mk += "!/"
            elif up and x["midi"] >= x["prev"] + 3: mk += "/"
            elif on and x["pos"] % 2 < 1e-6: mk += "!"
            elif L_ <= 0.25: mk += "?"
            if L_ >= 1.5: mk += "~"
            if x["tail"] and L_ >= 1.5 and down: mk += "\\"
        elif k == "bridge":                                   # 月だけ: ささやくように軽く、最後だけのばす
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 14, "chorus": 22, "bridge": 10, "outro": 10, "intro": 10, "solo": 10},
                 scoop=0.3, slash=0.55, vib_min_beats=1.0, vib_start=0.4, auto=0.3, breaths=0.0, head_fade=0.05,
                 humanPitch=0.7, legato=0.05, glide=1.35, vibratoRate=5.1, endDecay=3.2)
    base = {"verse": -0.12, "pre": -0.02, "chorus": 0.18, "bridge": -0.22}
    dyn = []; _hr = _rnd.Random(2168)
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.24 if k_ in ("pre", "bridge") else 0.08); w = _hr.uniform(-0.03, 0.03)
            dyn += [[st, base[k_] + lift - 0.1 + w], [st + 2, base[k_] + lift + 0.06 + w], [st + 4.5, base[k_] + lift + 0.12 + w], [st + 7.5, base[k_] + lift - 0.08 + w]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.28} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ in LYR]
    save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("ラスサビ", 8, 15, Key("E", "minor", 4))], steps=2, vol=0.2)
    sing_ends(path, S, human=0.75)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 歌もバンドと同じだけ跳ねさせる: 8分の裏（拍の 0.5）から始まる音を SWING/6 拍おそく（前の音をのばし、その音を縮める）
    d_ = SWING / 6
    for v in js.get("vocals", []):
        toks = v["notes"].split(); pos = 0.0; lens = []
        for t_ in toks:
            a_ = t_.split(":"); L0 = float(_re.match(r"[0-9.]+", a_[1])[0]); lens.append(L0)
        starts = []; p = 0.0
        for L0 in lens: starts.append(p); p += L0
        new = list(lens)
        for j_ in range(1, len(toks)):
            if abs((starts[j_] % 1) - 0.5) < 1e-6 and new[j_] > d_ + 0.05: new[j_ - 1] += d_; new[j_] -= d_
        out = []
        for t_, L1 in zip(toks, new):
            a_ = t_.split(":"); a_[1] = _re.sub(r"^[0-9.]+", f"{L1:.4f}", a_[1]); out.append(":".join(a_))
        v["notes"] = " ".join(out)
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and not p_.get("role", "").startswith("歌の役")]
save(path, js)
