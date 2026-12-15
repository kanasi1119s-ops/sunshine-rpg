# U16-21「命令形のない呼び声」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…各キャラクター事に作りましょう。」→ 11曲め（セイレーン）
#   2026-12-15 歌詞と曲を決める表を見せて「良い」
#   命令すると相手が必ず従う声を持つ人。願いを口にすれば命令になるので、本当の気持ちは泡にして逃がす。
#   声をしまいこむ → 言葉が鎖になる → 命令ではない言葉で「来たいなら来て」と呼ぶ → 声をなくしても見つけてほしい → 水面に浮かんで、ここで歌い続ける
# 今までの NIKKE 曲とちがう所: ベースだけで始まる（指弾きのベースがサビの旋律を歌う）。94・変ホ短調（サビは変ト長調）。16分が少しだけ跳ねる。
#   B は「水の中」: 高い音を削った別のピアノと広がりだけ（ギターは休む）→ サビで水面に出て一気に開ける。最後はフェードアウト。
# 眠れない辞書（バンドとピアノは nikke_tone・クリーンギター）＋ Kawaii（しゃべるようなプラックのリード・広がり）
# この曲だけの音（オリジナルの FX）: ①水面の光がゆれる音 ②深い海の呼び声（低くうねって音程がすべる）③水の中にこもる音（B だけの、高い音を削ったピアノと広がり）
# 泡の音は「ポコポコ」に近くなりやすいので使わない。ギターは辞書のクリーン（見本を使わないので、テクニック版はなし）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")

S = Song("99", "u16-21-siren", "命令形のない呼び声（仮）", "A Call Without Commands", 94, 4, "Eb", "minor", "眠れない辞書＋Kawaii・ネオソウル寄り（94・変ホ短調）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22

CHO = ["Gbmaj7", "Fm7", "Ebm9", "Dbadd9", "Bmaj7", "Bbm7", "Abm9", "Db7sus4", "Gbmaj7", "Bb7", "Ebm9", "Ebm9/Db", "Bmaj7", "Bm6", "Gbmaj7/Bb", "Db7sus4"]
LCHO = CHO[:15] + ["Gbmaj7"]
AC = ["Ebm9", "Ebm9", "Bmaj7", "Bmaj7", "Abm9", "Abm9", "Bb7sus4", "Bb7", "Ebm9", "Dbadd9", "Bmaj7", "Bbm7", "Abm9", "Fm7b5", "Bb7sus4", "Bb7"]
BC = ["Bmaj7", "Db6", "Bbm7", "Ebm9", "Abm9", "Gbmaj7/Bb", "Bmaj7", "Db7sus4"]
A2C = ["Gbmaj7", "Bbm7", "Bmaj7", "Db6", "Gbmaj7", "Ebm9", "Abm9", "Db7sus4"]
CMC = ["Bmaj7", "Bbm7", "Abm9", "Gbmaj7", "Fm7b5", "Bb7", "Ebm9", "Db7sus4"]
CH = {"前奏": CHO[:4] + CHO[4:8], "A1": AC, "B1": BC, "サビ1": CHO, "間奏": ["Gbmaj7", "Fm7", "Ebm9", "Db7sus4"], "A2": A2C, "B2": BC, "サビ2": CHO,
      "Cメロ": CMC, "ラスサビ": LCHO, "後奏": ["Gbmaj7", "Fm7", "Ebm9", "Dbadd9", "Bmaj7", "Bbm7", "Abm9", "Gbmaj7"]}
if PREVIEW: CH = {k: v for k, v in CH.items() if k in PREVIEW.split(",")}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "Cメロ": "bridge", "ラスサビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)

# 歌: 波のように、ゆっくり上がっては下りる。サビの頭は拍の裏から呼びかける。休符をしっかり置く
T = {3: ["R:1.5 x:0.5 x:0.5 x:1.5", "R:0.75 x:0.25 x:1 x:2", "x:1.5 x:1 x:1.5"],
     4: ["R:0.75 x:0.25 x:0.75 x:0.25 x:2", "R:1.5 x:0.5 x:0.75 x:0.25 x:1", "x:1 x:0.75 x:0.25 x:2"],
     5: ["R:0.75 x:0.25 x:0.5 x:1 x:0.5 x:1", "x:1.5 x:0.5 x:0.75 x:0.25 x:1", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "R:0.25 x:0.25 x:0.5 x:0.75 x:0.25 x:2"],
     6: ["R:0.75 x:0.25 x:0.5 x:0.75 x:0.25 x:0.5 x:1", "x:1 x:0.75 x:0.25 x:0.5 x:0.5 x:1", "R:1.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5", "R:0.25 x:0.25 x:0.25 x:0.25 x:1 x:0.75 x:1.25"],
     7: ["R:0.25 x:0.25 x:0.5 x:0.25 x:0.5 x:0.25 x:1 x:1", "x:0.75 x:0.25 x:0.25 x:0.25 x:0.5 x:0.75 x:1.25", "R:1 x:0.25 x:0.25 x:0.5 x:0.25 x:0.5 x:0.25 x:1",
         "R:0.75 x:0.25 x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:1"],
     8: ["R:0.25 x:0.25 x:0.25 x:0.25 x:0.5 x:0.25 x:0.5 x:0.25 x:1.5", "x:0.5 x:0.25 x:0.25 x:0.5 x:0.25 x:0.5 x:0.25 x:1.5", "R:0.75 x:0.25 x:0.25 x:0.25 x:0.5 x:0.5 x:0.25 x:0.25 x:1"]}
def line(pitches, k, seed):
    ps = pitches.split(); t = T[len(ps)]; tmpl = t[(k * 3 + seed) % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, seed): return [line(p, k, seed) for k, p in enumerate(rows)]
P_A1 = ["Bb3 Db4 Eb4 Gb4 F4 Eb4", "Db4 Eb4 F4 Gb4 F4 Db4", "Bb3 Db4 Eb4 Gb4 Ab4 Gb4", "F4 Eb4 Db4 Bb3 Db4 Eb4",
        "Gb4 Gb4 Ab4 Bb4 Ab4 Gb4 F4 Eb4", "Db4 Eb4 F4 Ab4 Gb4 F4", "Eb4 F4 Gb4 Ab4 Bb4 Ab4 Gb4", "F4 Gb4 F4 Db4 Eb4",
        "Bb4 Bb4 Ab4 Gb4 F4 Gb4", "Ab4 Bb4 B4 Bb4 Ab4 Gb4", "Gb4 Gb4 Ab4 Bb4 Db5 B4 Bb4 Ab4", "Bb4 Ab4 F4 Db4 F4",
        "Eb4 Gb4 Ab4 B4 Bb4 Ab4 Gb4 Eb4", "F4 Ab4 B4 Ab4 Eb4", "Eb4 F4 Ab4 Bb4", "Ab4 F4 D4 F4 Bb3"]
P_B1 = ["Eb4 Eb4 F4 Gb4 Bb4 Ab4 Gb4", "F4 Gb4 Ab4 Bb4 Ab4 F4", "Db4 F4 Ab4 Bb4 Db5 Bb4 Ab4", "Gb4 F4 Eb4 F4 Gb4",
        "Eb4 Gb4 Bb4 Db5 B4 Bb4", "Ab4 Bb4 Db5 Eb5 Db5 Bb4", "Eb5 Db5 B4", "Bb4 Ab4 Gb4 Ab4 F4"]
P_C = ["Db5 Db5 Eb5 F5 Gb5 F5 Db5 Bb4", "Ab4 Bb4 C5 Ab4", "Gb4 Bb4 Db5 F5 Eb5 Db5 Bb4", "Ab4 Bb4 Db5 Eb5 Db5",
       "B4 Db5 Eb5 Gb5 Eb5 Db5 Bb4", "Db5 Bb4 Ab4 Bb4 F4", "Eb4 Gb4 Ab4 B4 Eb5 Db5 B4", "Bb4 Ab4 Gb4 Ab4 Gb4",
       "Db5 Db5 Eb5 F5 Gb5 F5 Db5", "D5 Eb5 F5 D5 Bb4", "Gb4 Bb4 Db5 Eb5 Gb5 F5 Eb5 Db5", "Eb5 Db5 Bb4 Gb4 Ab4",
       "Eb5 Eb5 Db5 B4 Bb4 B4 Db5 Eb5", "Ab4 B4 D5 B4 Ab4", "Bb4 Db5 Gb5 F5", "Eb5 Db5 Ab4 Bb4 Gb4"]
P_L = P_C[:8] + ["Db5 Db5 Eb5 F5 Gb5 F5 Db5", "D5 Eb5 F5 D5 Bb4 D5", "Gb4 Bb4 Db5 Eb5 Gb5 F5 Eb5", "Db5 Eb5 Db5 Bb4 Gb4 Ab4",
                 "Eb5 Eb5 Db5 B4 Bb4 B4 Db5 Eb5", "D5 B4 Ab4", "Bb4 Db5 F5", "F5 Eb5 Db5 Bb4 Gb4"]
P_A2 = ["Bb4 Bb4 Ab4 Gb4 F4 Gb4 Ab4 Bb4", "Db5 Bb4 Ab4 F4 Ab4 Bb4", "B4 Bb4 Ab4 Gb4 Eb4 Gb4", "F4 Gb4 Ab4 Bb4 Ab4 F4",
        "Gb4 Bb4 Db5 F5 Db5", "Eb5 Db5 Bb4 Gb4 Bb4", "Ab4 B4 Eb5 Db5 B4 Ab4", "Gb4 Ab4 Bb4 Db5 Eb5"]
P_B2 = ["Eb4 Eb4 F4 Gb4 Bb4 Ab4 Gb4", "F4 Gb4 Ab4 Bb4 Db5 Bb4", "Db4 F4 Ab4 Bb4 Db5 Bb4", "Ab4 Gb4 F4 Gb4 Ab4",
        "Eb4 Gb4 Bb4 Db5 Eb5 Db5 B4 Bb4", "Ab4 Bb4 Db5 Eb5 F5", "Gb5 F5 Eb5", "Db5 Eb5 Db5 B4 Ab4"]
P_CM = ["Eb4 Gb4 Bb4 B4 Bb4 Gb4 Eb4", "F4 Gb4 Ab4 F4 Db4", "Eb4 Gb4 Ab4 B4 Db5 B4 Bb4", "Ab4 Gb4 F4 Gb4 Bb4",
        "Ab4 Ab4 B4 Eb5 Db5 B4 Ab4 F4", "D5 F5 D5 Bb4 Ab4", "Gb4 Bb4 Db5 Bb4 Gb4 F4", "Eb4 F4 Gb4 Ab4 Bb4"]
# リードのフック（しゃべるようなプラック。水面の上で呼びかける）
HOOK = ["R:0.5 Db5:0.5 Eb5:0.25 F5:0.25 R:0.5 Ab5:0.5 Gb5:0.5 F5:1", "R:1 Eb5:0.5 Db5:0.5 C5:0.5 Ab4:1.5",
        "R:0.5 Gb4:0.5 Bb4:0.5 Db5:0.5 F5:0.75 Eb5:0.25 Db5:1", "Eb5:1.5 Db5:0.5 Ab4:2"]
_last = mel(P_L, 3); _last[-1] = "R:0.5 F5:0.5 Eb5:0.5 Db5:0.5 Bb4:0.5 Gb4:1.5"
MEL = {"前奏": ["R:4"] * 8, "A1": mel(P_A1, 0), "B1": mel(P_B1, 1), "サビ1": mel(P_C, 0), "間奏": HOOK, "A2": mel(P_A2, 2), "B2": mel(P_B2, 2),
       "サビ2": mel(P_C, 1), "Cメロ": mel(P_CM, 0), "ラスサビ": _last, "後奏": HOOK + ["R:4"] * 4}
MEL = {k: v for k, v in MEL.items() if k in CH}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v), len(CH[_k]))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

CH1 = ["こなくてもいいよ", "それでも", "きてくれたなら", "うれしいな", "えらんだあしで", "このうみへ", "およいできてよ", "きみのまま",
       "ゆれるひかりの", "あいだから", "ほんとうのこえを", "きかせたい", "しばらないうたが", "とどいたら", "ふたりで", "うたおうよ"]
LYR = {"A1": ["ふかいあおの", "そこのほうで", "こえをひとつ", "しまいこんだ", "わたしがうたえば", "なみもとまる", "だれもがおなじ", "かおをして",
              "ふりむいてと", "ねがうだけで", "きみはふりむいて", "しまうから", "ほんとのきもちは", "あわにして", "みなもへ", "にがしてる"],
       "B1": ["ことばにすれば", "くさりになる", "やさしくしても", "かせになる", "だからきょうも", "くちびるには", "かぎを", "かけたまま"],
       "サビ1": CH1, "サビ2": CH1,
       "A2": ["むかしのなかまは", "ものがたりの", "ほんのおくで", "ねむりつづけ", "わたしだけ", "なみのうえ", "ひとりきりで", "めをあけた"],
       "B2": ["うろこのふくに", "ひかりがさす", "ながいかみが", "ほどけてく", "きこえないふりは", "もうやめる", "きみの", "なまえだけ"],
       "Cメロ": ["こえをなくした", "わたしでも", "きみはみつけて", "くれるかな", "こたえはいらない", "ただいまは", "なみのおとを", "きいていて"],
       "ラスサビ": CH1[:8] + ["ふかいあおから", "うかびあがる", "あわのひとつが", "わたしのこえ", "こなくてもいいよ", "でもね", "ここで", "うたうから"]}
BAD = [(_k, _j, _w) for _k, _v in LYR.items() if _k in MEL for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("めいれい" in w or "よびごえ" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

# ================= 楽器 =================
LEAD = S.track("主役 Kawaii のしゃべるようなプラック", "lead", patch="kfbTalkPluck", volume=0.085, pan=0.0, reverb=0.42,
               fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5600, "q": 0.5},
                   {"type": "hshelf", "freq": 6500, "gain": -3}, {"type": "plate", "mix": 0.34, "size": 3.2, "tone": -0.25}, {"type": "widen", "mix": 0.55}])
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="kfbOdinSynthwavePad", volume=0.01, pan=0.0, reverb=0.55,
               fx=[{"type": "filter", "kind": "highpass", "freq": 200, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4400, "q": 0.6},
                   {"type": "plate", "mix": 0.36, "size": 3.4, "tone": -0.3}, {"type": "widen", "mix": 0.75}]) for i in range(3)]
KL, KR = NT.piano(S)
UW = [S.track(f"FX: 水の中にこもるピアノ{i + 1}", "piano", volume=0.045, pan=0.0, reverb=0.5,
              fx=[{"type": "filter", "kind": "lowpass", "freq": 900, "q": 0.9}, {"type": "plate", "mix": 0.42, "size": 3.4, "tone": -0.4}, {"type": "widen", "mix": 0.6}]) for i in range(3)]
UWP = [S.track(f"FX: 水の中にこもる広がり{i + 1}", "pad", patch="kfbOdinSynthwavePad", volume=0.012, pan=0.0, reverb=0.6,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 1100, "q": 0.9}, {"type": "plate", "mix": 0.45, "size": 3.6, "tone": -0.4}, {"type": "widen", "mix": 0.8}]) for i in range(2)]
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2211), G2.Strummer(GR, S, 2212)
SHIM = S.track("FX: 水面の光がゆれる音", "guitar", patch="kfbReverseSwell", volume=0.024, pan=0, reverb=0.5, modulate=False,
               fx=[{"type": "filter", "kind": "highpass", "freq": 600, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6},
                   {"type": "plate", "mix": 0.42, "size": 3.4, "tone": -0.2}, {"type": "widen", "mix": 0.85}])
CALL = S.track("FX: 深い海の呼び声", "pad", patch="kfbOdinSynthwavePad", volume=0.02, pan=-0.2, reverb=0.6,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 1600, "q": 1.2}, {"type": "plate", "mix": 0.5, "size": 3.8, "tone": -0.4}, {"type": "widen", "mix": 0.7}])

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
def ev(events, total=16):
    out = []; pos = 0
    for p, m, L in sorted(events):
        if p > pos: out.append(f"R:{(p - pos) / 4:g}")
        L = min(L, total - p); out.append(f"{N(m)}:{L / 4:g}"); pos = p + L
    if pos < total: out.append(f"R:{(total - pos) / 4:g}")
    return " ".join(out)
def shift(line_, semis):
    return " ".join(x if x.startswith("R") else N(midi(x.split(":")[0]) + semis) + ":" + x.split(":", 1)[1] for x in line_.split())
# 指弾きのベース: ネオソウルの形（根音・8分のウラ・オクターブ・下からのすべり）。場面ごとに形を変え、同じ音の連打はしない
def bline(b, form):
    r = bnote(b); o = r + 12; f5 = r + 7 if r + 7 <= 50 else r - 5; c7 = r + 10 if r + 10 <= 52 else r - 2
    F = (f"{N(r)}:1.5 R:0.25 {N(o)}:0.25 R:0.5 {N(f5)}:0.75 {N(r)}:0.75",
         f"{N(r)}:0.75 R:0.25 {N(r - 1)}:0.25>{N(r)} {N(r)}:0.75 R:0.5 {N(c7)}:0.5 {N(f5)}:1",
         f"R:0.25 {N(r)}:1.25 {N(o)}:0.5 R:0.5 {N(f5)}:0.5 {N(c7)}:0.5 {N(o)}:0.5",
         f"{N(r)}:2 R:0.5 {N(f5)}:0.5 {N(r + 2 if r + 2 <= 52 else r - 10)}:0.5 {N(r)}:0.5")
    BASS.bar(b, F[form % 4])
ARP = ("0-2-3-4---3-2-1-", "0---4-3-5---3-4-", "1-3-4-2---4-3---")
ST_A = "D-------d-u-----"; ST_C = ("D---d-u---u-d-u-", "D-u---u-d---D---")
# ドラム（16マス）: ネオソウル寄り。ゴースト（o）とハイハットの抜き、キックは裏に
DV = {"thin": [dict(k="X.........X.....", s=NO, h="x...x...x...x...", t=NO, c=NO), dict(k="X.....x.........", s=NO, h="x...x.x.x...x...", t=NO, c=NO)],
      "mid": [dict(k="X.........x.....", s="....X..o....X...", h="x.x.x.xxx.x.x.x.", t=NO, c=NO), dict(k="X.....x...X.....", s="..o.X.......X..o", h="x.x.x.x.x.xxx.x.", t=NO, c=NO),
              dict(k="X..x......X.....", s="....X...o...X...", h="x.x.xxx.x.x.x.x.", t=NO, c=NO)],
      "big": [dict(k="X.....x...X.....", s="....X..o....X...", h=NO, t=NO, c="r.r.r.r.r.r.r.r."), dict(k="X..x......X..x..", s="..o.X.......X.o.", h=NO, t=NO, c="r.r.r.r.r.r.r.r."),
              dict(k="X.........X.x...", s="....X..o....X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO)],
      "sea": [dict(k="X...............", s=NO, h=NO, t=NO, c=NO), dict(k="X.........X.....", s=NO, h=NO, t=NO, c=NO)]}
FILLS = [dict(k="X.........X.....", s="....X.......o.XX", h=NO, t=NO, c=NO), dict(k="X...............", s="....X...........", h=NO, t="........1.2.3.4.", c=NO),
         dict(k="X.....x.........", s="....X.....o.X.X.", h=NO, t=NO, c=NO)]
DRR = _rnd.Random(2213)
def drum(b, style, i, L, fill_every=8, crash_first=False):
    bar = dict(DV[style][(i // 2 + DRR.randrange(2)) % len(DV[style])])
    if fill_every and (i % fill_every == fill_every - 1 or i == L - 1): bar = dict(DRR.choice(FILLS))
    if crash_first and i == 0: bar["c"] = "c" + bar["c"][1:]
    put_bar(D, b, bar)
def call(b, i):                                                   # 深い海の呼び声: 低くうねって、音程がすべる
    r = bnote(b, 46); CALL.bar(b, (f"{N(r)}:2 {N(r)}:1>{N(r + 5)} {N(r + 5)}:1", f"{N(r + 7)}:1.5 {N(r + 7)}:1>{N(r)} {N(r)}:1.5")[i % 2])
BASSMEL = [shift(x, -24) for x in mel(P_C[:4], 0)] + [shift(x, -24) for x in mel(P_C[4:8], 0)]

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, ln)
    if n == "前奏":                                            # 水面の光と、ベースだけ。ベースがサビの旋律を歌い、5小節めからドラムと広がり
        BASS.bar(b, BASSMEL[i])
        if i == 0: SHIM.bar(b, "Gb4:4")
        if i >= 2: held(PAD, b, 62, "?:4")
        if i >= 4: drum(b, "thin" if i < 6 else "mid", i - 4, 4, fill_every=0); SR.arp(b, ARP[i % 3], sh_open(b))
        if i == 7: SHIM.bar(b, "Gb4:4")
    elif n in ("A1", "A2"):                                   # 近く: ピアノの和音は休符まじり、ギターの分散和音、ベースはネオソウルの形
        bline(b, i); SR.arp(b, ARP[(i // 2) % 3], sh_open(b)); held(KR, b, 63, ("R:0.5 ?:1, R:1 ?:1.5,", "?:1.5, R:1 ?:1, R:0.5")[i % 2])
        KL.bar(b, f"{N(bnote(b, 40))}:2 R:2")
        drum(b, "thin" if (n == "A1" and i < 8) else "mid", i, L)
        if n == "A2": held(PAD, b, 64, "?:4")
        if i % 8 == 3: call(b, i // 8)
    elif n in ("B1", "B2"):                                   # 水の中: 高い音を削ったピアノと広がりだけ・呼び声。ギターは休む。最後に水面の光でサビへ
        held(UW, b, 60, "?:2 ?:2"); held(UWP, b, 58, "?:4"); BASS.bar(b, f"{N(bnote(b))}:3 R:1" if i % 2 == 0 else f"{N(bnote(b))}:2 R:0.5 {N(bnote(b) + 7 if bnote(b) + 7 <= 50 else bnote(b) - 5)}:1.5")
        drum(b, "sea", i, L, fill_every=0); call(b, i) if i % 2 == 0 else None
        if i >= L - 1: SHIM.bar(b, "Gb4:4"); put_bar(D, b, dict(k="X...........X...", s="............X.XX", h=NO, t=NO, c=NO))
    elif n in ("サビ1", "サビ2", "ラスサビ"):                    # 水面に出て一気に開ける: かき鳴らし・ピアノ・広がり・ライド
        strum(b, ST_C[i % 2], ST_C[(i + 1) % 2]); bline(b, i + 1); held(KR, b, 65, "R:0.5 ?:1, R:0.5 ?:1, R:1"); KL.bar(b, f"{N(bnote(b, 40))}:2 {N(bnote(b, 40) + 7)}:2")
        held(PAD, b, 64, "?:4"); drum(b, "big", i, L, crash_first=True)
        if i == 8: SHIM.bar(b, "Gb4:4")
    elif n == "間奏":                                         # しゃべるプラックのフック
        strum(b, ST_A, None); bline(b, i); held(PAD, b, 64, "?:4"); drum(b, "mid", i, L); SR.arp(b, ARP[i % 3], sh_open(b))
    elif n == "Cメロ":                                         # ベースと歌の掛け合い（いちばん静か）。ベースは歌の休みで旋律を返す
        r = bnote(b); BASS.bar(b, (f"{N(r)}:2 R:0.5 {N(r + 7 if r + 7 <= 50 else r - 5)}:0.5 {N(r + 12)}:0.5 {N(r + 10 if r + 10 <= 52 else r - 2)}:0.5",
                                    f"{N(r)}:1 R:1 {N(r + 3 if r + 3 <= 50 else r - 9)}:0.5 {N(r + 5 if r + 5 <= 50 else r - 7)}:0.5 {N(r + 7 if r + 7 <= 50 else r - 5)}:1")[i % 2])
        held(PAD, b, 60, "?:4") if i >= 4 else None
        if i >= 4: held(KR, b, 60, "R:2 ?:2,")
        if i == L - 1: SHIM.bar(b, "Gb4:4"); put_bar(D, b, dict(k="X...............", s="........o.o.X.XX", h=NO, t=NO, c=NO))
    elif n == "後奏":                                         # フェードアウト: ベースの旋律とリードが、海の底へ遠ざかる
        BASS.bar(b, BASSMEL[i]); held(PAD, b, 62, "?:4"); SR.arp(b, ARP[i % 3], sh_open(b)); drum(b, "mid" if i < 4 else "thin", i, L, fill_every=0)
        if i == 4: call(b, 0)
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の11曲め（命令になってしまう声を持つ人が、命令ではない言葉で呼ぶ）。94・変ホ短調（サビは変ト長調）、16分が少しだけ跳ねる。"
          "辞書のバンドとピアノに、Kawaii のしゃべるようなプラックのリードと広がり。オリジナルの FX「水面の光がゆれる音」「深い海の呼び声」「水の中にこもる音」。"
          "ベースだけで始まり、ベースがサビの旋律を歌う。B は水の中、サビで水面に出る。最後はフェードアウト。自作")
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
js = load(path)                                                                    # 終わり: 後奏の後半6小節で、ゆっくりフェードアウト（急に下げない・海の底へ遠ざかる）
if "後奏" in CH:
    for p_ in js["parts"]:
        g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
        for k, f in enumerate((0.9, 0.75, 0.6, 0.45, 0.3, 0.18)): g[S.nb - 6 + k] = round(g[S.nb - 6 + k] * f, 4)
        p_["barGain"] = g[:S.nb]
    save(path, js)
FG = {"前奏": 2.6, "A1": 2.3, "B1": 2.6, "サビ1": 1.8, "間奏": 1.9, "A2": 2.2, "B2": 2.6, "サビ2": 1.85, "Cメロ": 2.9, "ラスサビ": 1.9, "後奏": 2.2}
FG = {k: v for k, v in FG.items() if k in CH}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
if not PREVIEW: scene_gain(path, S, {"A1": 0.92, "A2": 0.95, "サビ1": 1.15, "サビ2": 1.18, "ラスサビ": 1.25}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.4; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.12
MIXDB = {"指弾き": -2.0, "ピアノ": 3.0, "ギター（クリーン）": 3.0, "主役": 6.0, "うしろ": 0.0, "FX: 水面": 1.0, "FX: 深い海": 1.0, "FX: 水の中": 2.0}
if VOCAL:
    for _k in ("ギター", "ピアノ"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL and not PREVIEW:                                                          # 調声: クリアの1種類。澄んでやさしく、命令にならないよう柔らかく（強い頭は少なめ）
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        on = abs(x["pos"] % 1) < 1e-6; down = x["prev"] is not None and x["midi"] < x["prev"]
        if k == "verse":
            if x["head"]: mk += "/"
            elif L_ <= 0.5 and not on: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":
            if L_ <= 0.5: mk += "?"
            if L_ >= 1: mk += "~"
        elif k == "chorus":                                   # 呼びかけ: 句の頭はしゃくって柔らかく、跳ね上がる音だけ少し強く、長い音は遅いビブラート
            if x["head"]: mk += "/"
            elif up and x["midi"] >= x["prev"] + 4: mk += "!/"
            elif L_ <= 0.25: mk += "?"
            if L_ >= 1: mk += "~"
            if x["tail"] and L_ >= 1 and down: mk += "\\"
        elif k == "bridge":
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 10, "pre": 12, "chorus": 20, "bridge": 10, "outro": 10, "intro": 10, "solo": 10},
                 scoop=0.32, slash=0.55, vib_min_beats=1.0, vib_start=0.4, auto=0.3, breaths=0.0, head_fade=0.05,
                 humanPitch=0.7, legato=0.05, glide=1.4, vibratoRate=5.0, endDecay=3.0)
    base = {"verse": -0.12, "pre": -0.18, "chorus": 0.16, "bridge": -0.25}
    dyn = []; _hr = _rnd.Random(2218)
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.24 if k_ in ("pre", "bridge") else 0.08); w = _hr.uniform(-0.03, 0.03)
            dyn += [[st, base[k_] + lift - 0.1 + w], [st + 2, base[k_] + lift + 0.06 + w], [st + 4.5, base[k_] + lift + 0.12 + w], [st + 7.5, base[k_] + lift - 0.08 + w]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.25} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ in LYR]
    save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("ラスサビ", 8, 15, Key("Gb", "major", 4))], steps=2, vol=0.2)
    sing_ends(path, S, human=0.75)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and not p_.get("role", "").startswith("歌の役")]
save(path, js)
