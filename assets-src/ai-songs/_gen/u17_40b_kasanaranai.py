#!/usr/bin/env python3
# U17-40b「重ならない気持ち」（仮・作り直し）Feelings That Don't Overlap — ボカロ・重音テト。曲名は人間が決めた（歌詞では歌わない）
# 2026-12-21 人間「アコギメインで重ならない気持ちという曲を作りましょう。バラード曲ですが、要素に辞書を入れてください」
# 2026-12-22 人間「要素は曲の辞書のことでした笑」→「1から作り直しましょうー」: 形・旋律・歌詞・編曲をすべて新しくした（前の版は u17_40_kasanaranai.py）
# 辞書＝自作の曲「眠れない辞書」（u15_02_0302a.py）の曲調。nikke_tone の音色をそのまま使う:
#   主役のシンセ（modernLead＋声のような丸いパルスの重ね）・左右のクリーンギター（crystal・コーラスなし）の分散和音・指弾きのベース・
#   目立たないピアノ・うしろの広がり（surgePadNeverending）・Naked Drums・部屋の響き・maj9／m9／sus4 の和音と、1か所だけ借りてくる和音（辞書の D♭maj7 のように）
# 主役はアコギ（録音の Martin HD-28・Jeff Learman・CC0。patch martinGuitar）: 16分の指弾き（跳ぶ・戻る形）・かき鳴らし・間奏のソロ
# 物語: 夕方、ならんで同じ道を歩く。ふたつの影はならんでのびるのに、ひとつにならない。きみは楽しそうに誰かの話をして、ぼくはうなずいて笑うふり。
#   この思いの名前も知らない。でも日が沈めば、影はひとつの夜にとけていける。それでいい。
# この曲だけのもの: 辞書のシンセ（主役の音）と歌は、同じ旋律を一度も同時に鳴らさない。シンセは最後のサビの旋律を歌より先に前奏で歌い、
#   歌がやっとその旋律を歌う所では黙り、歌い終わったあとで、もう一度ひとりで答えて消えていく（重ならない2つの気持ち）
# 形の骨組みはくじ（tools/vt3/form_dice.py 種4420 268秒 72 --skeleton）のまま:
#   フック8（最後のサビの旋律を別の楽器で先に）→サビ（別の和音）16→止まる1→A8→新しい歌の場面10→A10→ドロップ6→止まる1→新しい歌の場面8（最後のサビ）→ソロ8（フックをくり返しながら消える）
# 旋律の芯（くじ）: 2音だけで、間を空けてくり返す（ターン…タ・ターン）。崩し: 休みの入った「しゃっくり」の2音・6度以上跳び上がってのばす・
#   旋律が1つの音に居すわり、下の和音だけが動く（新しい歌の場面の終わり）
# ベースは曲1の弾き方を写す道具（song1_expr）。上がる音（キュイーン）・クラップは使わない。声: キュート（1曲通して1種類）
# 使い方: VB_VOCAL=1 python3 assets-src/ai-songs/_gen/u17_40b_kasanaranai.py 出力.json
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "../../../tools/composer"))
from song1_expr import Song1
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 72

S = Song("99", "u17-40b-kasanaranai", "重ならない気持ち（仮）", "Feelings That Don't Overlap", BPM, 4, "A", "major", "アコギが主役のバラード × 眠れない辞書の曲調（72・イ長調）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("A", "major"); KEYPCS = [9, 11, 1, 2, 4, 6, 8]
HOOK = ["Dmaj9", "E6", "C#m7", "F#m9", "Bm9", "Dm6", "Amaj9/C#", "E7sus4"]
CHS = [("フック", "intro", HOOK),
       ("サビ別", "chorus", ["F#m9", "Dmaj9", "Amaj9", "E6", "Bm9", "C#m7", "Dmaj9", "E7sus4", "F#m9", "Dmaj9", "Amaj9/C#", "Cmaj7", "Bm9", "Dm6", "Esus4", "E7sus4"]),
       ("止まる1", "break", ["E7sus4"]),
       ("A1", "verse", ["Amaj9", "C#m7", "Dmaj9", "E6", "F#m9", "Dmaj9", "Bm9", "E7sus4"]),
       ("新しい1", "pre", ["Dmaj9", "E6", "F#m9", "C#m7", "Bm9", "Amaj9/C#", "Dmaj9", "Gmaj7", "E7sus4", "E7sus4"]),
       ("A2", "verse", ["Amaj9", "C#m7", "Dmaj9", "E6", "F#m9", "Dmaj9", "Bm9", "E7sus4", "F#m9", "E7sus4"]),
       ("ドロップ", "drop", ["F#m9", "Dmaj9", "Amaj9", "E6", "Bm9", "E7sus4"]),
       ("止まる2", "break", ["E7sus4"]),
       ("新しい2", "chorus", HOOK),
       ("ソロ", "solo", HOOK[:7] + ["Amaj9"])]
SC = [c[0] for c in CHS]
for n_, k_, c_ in CHS: S.scene(n_, len(c_), k_, c_)
assert S.nb == 76, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.2; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝A3。テトの音域 A3〜F#5 → この調では 1〜6'） =================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
class _Flow:
    def __init__(self, LY): self.LY = LY
    def flow(self, bars, ml, text, tag=""):
        ks = [k for p_ in text.split("/") for k in morae(p_)]; out = []; cur = []; k = 0; end = None
        for b, line in zip(bars, ml):
            t = b * S.beats
            for x in line.split():
                L_ = float(x.split(":")[1])
                if not x.startswith("R"):
                    if end is not None and t - end >= 0.45 and cur: out.append("".join(cur)); cur = []
                    cur.append(ks[k] if k < len(ks) else "あ"); k += 1; end = t + L_
                t += L_
        if cur: out.append("".join(cur))
        assert k == len(ks), (tag, k, len(ks))
        self.LY.flow(bars, ml, "/".join(out), tag)
SG.LY = _Flow(LY)
def row(text, deg, spec, hold=14):
    chunks = text.split(); specs = spec.split(); assert len(chunks) == len(specs), (text, spec)
    d = deg.split(); kana = "".join(chunks); assert len(d) == len(morae(kana)), (text, len(morae(kana)), len(d))
    groups = []
    for ch, sp in zip(chunks, specs):
        p = int(sp[:-1]); u = {"s": 1, "e": 2, "d": 3, "q": 4}[sp[-1]]
        groups.append(([p + k * u for k in range(len(morae(ch)))], u))
    flat = [x for g, _ in groups for x in g]
    assert all(a < b for a, b in zip(flat, flat[1:])) and flat[-1] < 16, (text, spec, flat)
    pat = ["."] * 16
    for gi, (g, u) in enumerate(groups):
        for k, x in enumerate(g):
            if k < len(g) - 1: end = g[k + 1]
            elif gi < len(groups) - 1:
                nx = groups[gi + 1][0][0]; end = nx if nx - x <= 4 else x + 2 * u
            else: end = max(hold, x + 1)
            pat[x] = "x"
            for q in range(x + 1, min(end, 16)): pat[q] = "-"
    return ("".join(pat), deg, kana)
CORE = lambda a, b, c, hi, lo: row(f"{a} {b} {c}", f"{hi} {lo} {hi}", "0q 10s 12e", 16)    # 芯: ターン…タ・ターン（2音だけ）

# 新しい2（最後のサビ）＝前奏でシンセが先に聞かせる旋律
LAST = [row("ほ ら ね", "3' 2' 3'", "0q 10s 12e", 16),
        row("ならんだ かげわ", "5' 5' 3' 2' 7 2' 3'", "0e 8e"),
        row("ひとつに なれない", "3' 2' 1' 2' 3' 2' 7 5", "0e 8e", 15),
        row("それでも おなじ", "6 6 1' 3' 5' 3' 1'", "0e 8e"),
        row("ゆうひを みてた", "4' 3' 2' 4' 3' 2' 1'", "0e 8e"),
        row("ひが しずめば", "1' 4' b6' 4' 2' 1'", "0e 6e"),
        row("ひとつの よるに", "3' 2' 3' 5' 6' 5' 3'", "0e 8e"),
        row("とけて ゆける", "4' 2' 1' 2' 4' 5'", "0e 8e", 16)]
# サビ（別の和音）: 4小節で1つの長い句。2小節め・4小節めはのばす。4小節めで 6度跳び上がってのばす（崩し）
SG.sing("サビ別", [row("おなじ みちを", "6 1' 3' 5' 5' 3'", "0e 8e"), row("あ るく", "4' 3' 2'", "0e 4q", 16),
                   row("ゆうやけの", "3' 2' 1' 7 1'", "0e", 16), row("なか", "7 5'", "0e", 16),
                   row("ふたつの かげわ", "2' 2' 1' 6 4' 3' 2'", "0e 8e"), row("ならんで ゆく", "3' 2' 7 3' 2' 3'", "0e 8q", 16),
                   row("のびて ゆく", "4' 3' 2' 1' 6", "0e 8q", 16), row("けれど", "2' 1' 2'", "4e", 16),
                   row("ふれそうで", "6 1' 3' 5' 3'", "0e", 16), row("ふれない", "4' 3' 2' 3'", "0e", 16),
                   row("このきょりが", "5 6 7 1' 3'", "0e", 16), row("すこし いたい", "5' 5' 2' b3' 2' 5'", "0e 8e", 16),
                   row("だけど きみが", "2' 2' 4' 6 1' 2'", "0e 8e"), row("わらうと", "4' b6' 4' 2'", "0e", 16),
                   row("むねの おくが", "1' 2' 5' 4' 2' 1'", "0e 8e"), row("あたたかい", "2' 1' 2' 4' 5'", "0e", 16)])
SG.sing("止まる1", [R_])
# A1: 1小節の短い句をたたみかける（芯から入る）
SG.sing("A1", [CORE("き", "み", "の", "5", "3"), row("こえが ちかい", "5 3 5 7 5 3", "0e 8e"),
               row("かたが ふれる", "6 4 6 3' 1' 6", "0e 8e"), row("でも とおい", "5 7 2' 1' 7", "4e 10e", 16),
               CORE("そ", "ば", "に", "1'", "6"), row("いるのに なぜ", "6 1' 3' 2' 1' 6", "0e 10e"),
               row("こころの きょり", "4' 3' 2' 1' 2' 6", "0e 10e"), row("はかれない", "1' 2' 4' 2' 1'", "4e", 16)])
# 新しい1: 低い音から6度以上跳ぶ。終わりの2小節は、旋律が1つの音（B）に居すわり、下の和音だけが動く（崩し）
SG.sing("新しい1", [row("あのひ きみが", "1 6 5 4 3 4", "0e 8e"), row("ないた わけを", "2 7 5 7 1' 7", "0e 8e"),
                    row("しらない ままで", "1 6 5 6 1' 6 5", "0e 8e"), row("ほほえんで いた", "3 1' 7 5 3 5 3", "0e 12e", 16),
                    row("ひとりで かえる", "2 2' 1' 6 4 6 2'", "0e 8e"), row("みちの とちゅうで", "3 3' 2' 1' 7 5 3", "0e 8e"),
                    row("ようやく きづく", "1 6 1' 3' 2' 1' 6", "0e 8e"), row("この おもいの", "b7 2' 4' 6' 4' 2'", "0e 6e", 16),
                    row("なまえを", "2' 2' 2' 2'", "4e", 16), row("しらない", "2' 2' 2' 1'", "0e", 16)])
# A2: 1拍早く食って入る（句の最後の音を前の小節の 12マスめに置く）
SG.sing("A2", [CORE("き", "み", "わ", "5", "3"), row("だれかの はなし", "3 5 7 2' 3' 2' 7", "0e 8e"),
               row("たのしそうに わ", "4 6 1' 3' 2' 1' 6", "0e 12e", 16), row("らう よこがお", "5 7 2' 1' 7 5", "0e 6e"),
               CORE("ぼ", "く", "わ", "1'", "6"), row("うなずくだけ", "6 4 6 1' 3' 2'", "0e"),
               row("いえない ひとこと", "4' 3' 2' 1' 2' 1' 6 4", "0e 8e"), row("のみこんで ま", "1' 2' 4' 2' 1' 2'", "0e 12e", 16),
               row("た わらう ふり", "1' 6 5 3 5 6", "0e 4e 10e"), row("ずるいね", "2' 1' 2' 4'", "4e", 16)])
SG.sing("ドロップ", [R_] * 6); SG.sing("止まる2", [R_])
SG.sing("新しい2", LAST)
SG.sing("ソロ", [R_] * 8)
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
MARTIN_FX = [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.7}, {"type": "eq", "low": -5, "mid": 2, "midHz": 3000, "high": 4}]
AGM = lambda v, pn, rv=0.18: {"volume": v, "pan": pn, "patch": "martinGuitar", "reverb": rv, "fx": MARTIN_FX}
GAL = [S.track(f"アコギL{i + 1}弦め", "lead", **AGM(0.13, -0.28)) for i in range(6)]         # 主役のアコギ（左より）
GAR = [S.track(f"アコギR{i + 1}弦め", "lead", **AGM(0.1, 0.34)) for i in range(6)]          # 重ね（山の場面だけ）
SOLO = S.track("アコギ（ソロ）", "lead", **AGM(0.15, -0.05, 0.22))
AL, AR = G2.Strummer(GAL, S, 4101), G2.Strummer(GAR, S, 4102)
GL, GR = NT.guitars(S)                                                                       # 辞書の左右のクリーンギター
CL, CR = G2.Strummer(GL, S, 4103), G2.Strummer(GR, S, 4104)
BASS = NT.bass(S)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.12, pan=(0.06, 0.14, 0.22)[i], reverb=0.35, sustain=1.5) for i in range(3)]   # 辞書のピアノ（目立たない）
KL = S.track("ピアノ（左手）", "piano", volume=0.12, pan=0.1, reverb=0.35, sustain=1.6)
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadNeverending", volume=0.014, pan=0.0, reverb=0.4,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6}]) for i in range(3)]
LEAD = NT.lead(S, lp=4600, bright=0.5)                                                      # 辞書の主役のシンセ
S1 = Song1()
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b])
    try: return G2.open_shape(c)
    except AssertionError: return G2.low_shape(c, with_third=True)
def strum(b, pat, st): st.bar(b, pat, sh_open(b), feel=16)
FP = ("0-3-1-4-2-4-1-3-", "0-2-4-3-1-3-4-2-", "1-0-3-4-2---1-3-", "0---4-2-3-1-4-2-", "0-4-1-3-2-4-3-1-")   # 16分の指弾き（跳ぶ・戻る。なぞるだけにしない）
SOFT = ("0-------3---4---", "0---2-------4---", "1-------0---3---")                          # 間を空けた指弾き（静かな場面）
def pick(b, k, pats=FP, st=None): (st or AL).arp(b, pats[k % len(pats)], sh_open(b))
def ev(tr, t, L, p, v, mk=""): tr.ev.append((t, L, f"{N(p)}:{L:g}{mk}%{int(max(30, min(118, v)))}"))
SRC = (5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)
def bassb(b, k, vs=1.0):
    for t, L, p, v in S1.part("B", SRC[k % len(SRC)], S.chords[b], KEYPCS, b * 4, vel_scale=vs, lo=28, hi=50): ev(BASS, t, L, p, v)
def pn(tr, b, items):
    out = []; pos = 0
    for i, L, nm_, v in items:
        assert i >= pos and i + L <= 16, items
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        out.append(f"{nm_}:{L * 0.25:g}%{v}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    tr.bar(b, " ".join(out))
def piano(b, rs=((0, 8), (8, 8)), v=52, center=68, left=None):
    """右手の和音（3声）と左手。4小節の句で、1小節めを強く入り、2〜3小節めでふくらみ、4小節めで少し引く。上の音を少し強く"""
    n, i, L, kind = S.scene_of(b); ph = i % 4; va = sorted(voice(S.chords[b], center, 3))
    arc = (3, 6, 5, 2)[ph] + (4 if i == 0 else 0)
    for j in range(3):
        pn(KR[j], b, [(i_, L_, N(va[j]), max(30, min(110, v + arc - 7 * k + (-6, -3, 4)[j] + (5 if k == 0 else 0)))) for k, (i_, L_) in enumerate(rs)])
    r = low(b, 40); lf = left if left is not None else ((rs[0][0], 16 - rs[0][0]),)
    pn(KL, b, [(i_, L_, N(r if k == 0 else r + 7), max(30, min(110, v + arc + (8 if k == 0 else -6)))) for k, (i_, L_) in enumerate(lf)])
def pad(b, v=50):
    va = sorted(voice(S.chords[b], 64, 3))
    for tr, p in zip(PAD, va): ev(tr, b * 4, 4, p, v, "<" if v < 50 else "")
def mel(line, oct=3, vel=72):
    out = KA.mel(line, oct=oct).split(); assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 0.01, line
    return " ".join(t if t.startswith("R") else f"{t}%{vel}" for t in out)
def row_mel(r):
    """歌の行（16マスの型・度数）を、シンセの旋律に写す（同じ高さ・同じリズム）"""
    g, ds, _ = r; dl = ds.split(); out = []; i = 0; k = 0
    while i < 16:
        L = 1
        if g[i] == "x":
            while i + L < 16 and g[i + L] == "-": L += 1
            out.append(f"{dl[k]}:{L * 0.25:g}"); k += 1
        else:
            while i + L < 16 and g[i + L] != "x": L += 1
            out.append(f"R:{L * 0.25:g}")
        i += L
    return " ".join(out)
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# ドラム（辞書の Naked Drums。72 のバラード: 2・4拍めのスネア、ライドとハイハットを場面で使い分け、ゴースト）
RIDE = ("r...r...r...r...", "r...r...r.r.r...")
KB = ("X.........X.....", "X......x..X.....", "X.........X..x..", "X......x..X...x.")
SB = ("....X.......X...", "....X..o....X...", "....X.......X..o", "....X..o....X.o.")
HB = ("x.x.x.x.x.x.x.x.", "x.x.x.xox.x.x.x.", "x.x.x.x.x.x.xox.", "x.x.x.x.x.x.x.xO")
FILLS = [dict(k="X.........X.....", s="....X.......X...", h="x.x.x.x.x.......", t="..........1.2.3.", c=NO),
         dict(k="X.........X.....", s="....X...o.o.XoXX", h="x.x.x.x.x.......", t=NO, c=NO),
         dict(k="X.......X.......", s="....X...........", h="x.x.x.x.........", t="........1122.334", c=NO),
         dict(k="X.........X.....", s="....X.....X.X.X.", h="x.x.x.x.x.......", t="..............44", c=NO)]
# 辞書のシンセ: ドロップの芯（ターン…タ・ターン）と、しゃっくりの2音
DROP = ["3':2 R:0.5 1':0.5 3':1", "2':0.5 3':0.5 R:0.25 3':0.25 5':1 4':0.5 3':1", "3':2 R:0.5 2':0.5 3':1",
        "5':1.5 R:0.5 7:0.5 2':0.5 5':1", "4':2 R:0.5 2':0.5 4':1", "5':1 4':0.5 2':0.5 1':2"]
SOLO_L = ["3':0.5 R:0.25 3':0.25 2':0.5 1':0.5 6:1 R:0.5 4:0.5", "5:0.75 7:0.25 2':1 R:0.25 2':0.25 3':0.5 5':1",
          "5':0.5 3':0.5 2':0.5 7:0.5 3':1.5 R:0.5", "1':0.5 R:0.25 1':0.25 6:0.5 5:0.5 6:2"]
ANS = [row_mel(LAST[4]), row_mel(LAST[5]), row_mel(LAST[6]), "5':1 3':1 1':2"]

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "フック":                                                  # フック: 辞書のシンセが最後のサビの旋律を先に歌う。アコギの指弾きとうしろの広がり。5小節めからベース、7小節めからライド
        LEAD.bar(b, mel(row_mel(LAST[i]), 3, 80 + i)); pick(b, i); pad(b, 56 + i)          # 前奏が小さすぎないように: シンセとうしろの広がりを前に、2小節めからベースと右のクリーン
        if i >= 1: bassb(b, i, 0.78); CR.arp(b, ("0---3-------4---", "1-------3---0---")[i % 2], sh_open(b))
        if i >= 4: put_bar(D, b, dict(k="X.........x.....", s=NO, h=NO, t=NO, c=RIDE[0]))
        if last: put_bar(D, b, dict(k="X.........X.....", s="............o.o.", h=NO, t=NO, c=RIDE[1]))
    elif n == "サビ別":                                                # サビ（別の和音）: 前半はアコギの指弾き＋右のクリーン、後半はかき鳴らし（左右）と左右のクリーン
        h2 = i >= 8; bassb(b, i, 0.85 if not h2 else 1.0); pad(b, 52)
        if not h2:
            pick(b, i); CR.arp(b, ("0---3-1-4-------", "1---4-2---3-----")[i % 2], sh_open(b))
            put_bar(D, b, dict(k=("X.........X.....", "X......x..X.....")[i % 2], s="....x.......X...", h=NO, t=NO, c=RIDE[i % 2]))
        else:
            strum(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], AL); strum(b, ("D---D-d-D-dud-d-", "D-d-D---D-d-D-du")[i % 2], AR)
            CL.arp(b, ("0-3-1-4-2-3-1-4-", "0---2-4-3---1-3-")[i % 2], sh_open(b)); CR.arp(b, ("4---2---3-------", "3---1---4---2---")[i % 2], sh_open(b))
            put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4] if i < 12 else NO, t=NO, c=NO if i < 12 else RIDE[i % 2]))
        if i in (0, 8): CRASH(b)
        if i == 11: piano(b, ((0, 16),), 54)                           # 借りてくる和音（Cmaj7）の小節だけピアノが色を足す
        if i == 7: put_bar(D, b, FILLS[0])
        if last: put_bar(D, b, FILLS[1])
    elif n in ("止まる1", "止まる2"):                                   # 止まる: 全員が1打して止まり、アコギとうしろの広がりの響きだけ残る（音量を下げるのではなく、音の種類を減らす）
        strum(b, "D---------------", AL); pad(b, 40)
        put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="c..............."))
        ev(BASS, b * 4, 2.0, low(b, 28), 80)
    elif n == "A1":                                                    # A1: 間を空けたアコギの指弾き。2小節に1回ピアノが後ろで答える（同じ瞬間には弾きはじめない）
        pick(b, i); pad(b, 54); bassb(b, i, 0.75 + (0.05 if i >= 4 else 0))                 # 止まったあと急に小さくしない: 指弾きは16分のまま、ベースもいる
        if i % 2 == 1: piano(b, ((8, 8),), 50)
        put_bar(D, b, dict(k="X.........x.....", s="............o..." if i >= 2 else NO, h=NO, t=NO, c=RIDE[0] if i >= 2 else NO))
    elif n == "新しい1":                                              # 新しい1: 左右のクリーン（辞書）が入り、ベースは曲1の弾き方。8分のハイハット。最後の2小節はアコギのかき鳴らしで上がる
        pick(b, i); bassb(b, i, 0.9); pad(b, 50)
        CL.arp(b, ("0---2---4---3---", "1---3---0---4---")[i % 2], sh_open(b)); CR.arp(b, ("4---3-------1---", "3-------2---0---")[i % 2], sh_open(b))
        put_bar(D, b, dict(k=KB[i % 4], s=("....x.......X...", "....x..o....X...")[i % 2], h="x.x.x.x.x.x.x.x.", t=NO, c=NO))
        if i >= 8: strum(b, ("D-d-D-d-D-dud-d-", "D-dudud-D-dudud-")[i - 8], AR)
        if i == 7: put_bar(D, b, FILLS[2])
        if last: put_bar(D, b, FILLS[3])
    elif n == "A2":                                                    # A2: かき鳴らし（左）・右のクリーン・ライドで刻む。4小節ごとの終わりにピアノが答える
        strum(b, ("D---d--uD-d---du", "D-d----uD---d--u")[i % 2], AL); bassb(b, i, 0.95); pad(b, 50)
        CR.arp(b, ("0---3-1-4-------", "1---0-4-2---3---")[i % 2], sh_open(b))
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=NO, t=NO, c=RIDE[i % 2]))
        if i % 4 == 3: piano(b, ((8, 8),), 50)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[0])
    elif n == "ドロップ":                                              # ドロップ（歌なし）: 辞書のシンセが芯を鳴らし、全員で。アコギは左右でかき鳴らす
        LEAD.bar(b, mel(DROP[i], 3, 74 + (2 if i >= 3 else 0))); bassb(b, i, 1.0); pad(b, 56)
        strum(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], AL); strum(b, ("D---D-d-D-dud-d-", "D-d-D---D-d-D-du")[i % 2], AR)
        CL.arp(b, ("0-3-1-4-2-3-1-4-", "0---2-4-3---1-3-")[i % 2], sh_open(b))
        put_bar(D, b, dict(k=("X.....x.X.x.....", "X.....x.X.....x.")[i % 2], s="....X.......X...", h=NO, t=NO, c=RIDE[1]))
        if i == 0: CRASH(b)
        if last: put_bar(D, b, dict(k="X.........X.....", s="....X...o.o.X.XX", h=NO, t="..........1122..", c=NO))
    elif n == "新しい2":                                              # 新しい2（最後のサビ）: 歌がやっとこの旋律を歌う。シンセは黙る。全員で、アコギは左右
        strum(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], AL); strum(b, ("D---D-d-D-dud-d-", "D-d-D---D-d-D-du")[i % 2], AR)
        CL.arp(b, ("0-3-1-4-2-3-1-4-", "0---2-4-3---1-3-")[i % 2], sh_open(b)); CR.arp(b, ("4---2---3-------", "3---1---4---2---")[i % 2], sh_open(b))
        bassb(b, i, 1.0); pad(b, 58)
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4], t=NO, c=NO))
        if i == 5: piano(b, ((0, 16),), 56)                            # 借りてくる和音（Dm6）の小節だけピアノ
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[3])
    elif n == "ソロ":                                                  # ソロ: 前の4小節はアコギのソロ（しゃっくりの2音）、後の4小節は辞書のシンセがひとりで答え、楽器が1つずつ抜けて消えていく
        pad(b, 52 - i * 2); bassb(b, i, 0.9 - i * 0.05)
        if i < 4:
            SOLO.bar(b, mel(SOLO_L[i], 3, 80 - i * 2)); CR.arp(b, ("0---3-1-4-------", "1---0-4-2---3---")[i % 2], sh_open(b))
            put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=NO, t=NO, c=RIDE[i % 2]))
            if i == 0: CRASH(b)
        else:
            LEAD.bar(b, mel(ANS[i - 4], 3, 70 - (i - 4) * 3)); pick(b, i, SOFT if i >= 6 else FP)
            if i < 6: put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c=RIDE[0]))
for _st in (AL, AR, CL, CR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
mark(LEAD.a, chain(RUN_LEGATO, LONG_DIM, SWELL_IN)); mark(LEAD.b, chain(RUN_LEGATO, LONG_DIM, SWELL_IN))
mark(SOLO, chain(RUN_LEGATO, LONG_DIM))
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
S.fade_out = 0
S.desc = ("仮: アコギが主役のバラード × 眠れない辞書の曲調（72・イ長調・約4分13秒）。重音テト（キュート）。"
          "ならんだふたつの影は、ひとつにならない。辞書のシンセと歌は同じ旋律を一度も同時に鳴らさず、シンセが先に、歌があとで、最後のサビの旋律を歌う。")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends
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
for _st in (AL, AR, CL, CR): _vel_safe(_st, js)
for s_ in js.get("sections", []): s_["from"] = "none"
save(path, js)
if VOCAL:
    backing(path, 0.9)
    def tune(x):                                                       # 調声（この曲用）: A は話すようにそっと。サビは頭を強く、跳ぶ所でしゃくる。のばす音だけゆらす
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if x["scene"] in ("A1",): mk += "?"
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 7: mk += "/"
            if L_ >= 1: mk += "~"
        elif k == "pre":
            if L_ >= 1.25: mk += "~"
            if up and x["midi"] >= x["prev"] + 7: mk += "/"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 5, "pre": 8, "chorus": 12, "intro": 0, "drop": 0, "break": 0, "solo": 0},
                 scoop=0.12, slash=0.3, vib_min_beats=1.0, vib_start=0.5, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.08, "pre": -0.02, "chorus": 0.08}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.06 if n_ == "新しい2" else 0) + (0.04 if n_ == "サビ別" and q >= 8 else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.2
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["grooveFeel"] = "laidback"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
