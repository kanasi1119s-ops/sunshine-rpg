#!/usr/bin/env python3
# U17-40「重ならない気持ち」（仮）Feelings That Don't Overlap — ボカロ・重音テト。曲名は人間が決めた（歌詞では歌わない）（2026-12-21）
# 人間「アコギメインで重ならない気持ちという曲を作りましょう。バラード曲ですが、要素に辞書を入れてください」→（曲を決める表を見せて、そのまま作った）
# 物語: きみの隣で同じ空を見ても、きみの青とぼくの青は少しちがう色。風にたずねても、この色の名前はない。近いのに届かない、
#   並んでも交わらない。本当は言えないまま、隣で笑う。届かなくてもいい、ちがう青のままでいい。もし同じ時に生まれていたら…でも今はこのままで。
#   それでもここで歌う。きみの隣で。
# アコギが主役: 録音のアコギ（Martin HD-28・Jeff Learman・CC0。patch martinGuitar）。A は指弾き（跳ぶ・戻る分散和音）、サビはかき鳴らし
# 辞書の要素（＝自作の曲「眠れない辞書」の曲調。nikke_tone の音色。歌詞に辞書は出さない。2026-12-22 人間「要素は曲の辞書のことでした笑」）: ピアノ（Salamander）・右のクリーンギター（crystal）の分散和音・指弾きのベース・素直な生ドラム Naked（ライドも）・9th の響き・
#   はねる16分のあと乗り・辞書の主役のシンセ modernLead（立ち上げだけ。歌はなぞらない）
# この曲だけのもの: アコギとピアノは、曲のあいだずっと「同じ瞬間に鳴りはじめない」ように交代で弾く（会話のように）。
#   最後の歌の音（「となりで」の「で」）でだけ、はじめて2つが同じ和音を一緒に鳴らし、後奏なしで終わる（ほんの一瞬だけ重なる）
# 形の骨組みはくじ（tools/vt3/form_dice.py 種2440 --skeleton）のまま。始まり＝和音を1回鳴らしてすぐ歌／終わり＝歌の最後の音で、後奏なし
# 旋律の芯（くじ）: 裏・裏・表の3音で同じ高さ（「き・み・の」「お・な・じ」「ぼ・く・の」）。崩し: わざと1小節まるごと休む（A の最後）・
#   調の外の音を強い拍に置いて半音ですべりこんで終わる（最後の「と」の D♭→D）
# ベースは曲1の弾き方を写す道具（song1_expr）で1音ずつ。上がる音（キュイーン）・クラップは使わない。声: クリア（1曲通して1種類）
# 使い方: VB_VOCAL=1 python3 assets-src/ai-songs/_gen/u17_40_kasanaranai.py 出力.json
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "../../../tools/composer"))
from song1_expr import Song1
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 82

S = Song("99", "u17-40-kasanaranai", "重ならない気持ち（仮）", "Feelings That Don't Overlap", BPM, 4, "Bb", "major", "アコギが主役のバラード × 辞書の要素（82・変ロ長調・はねる16分のあと乗り）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("Bb", "major"); KEYPCS = [10, 0, 2, 3, 5, 7, 9]
P_S = ["Ebmaj9", "F6", "Dm7", "Gm9", "Cm9", "F7sus4", "Bbmaj9", "Gbmaj7"]
CHS = [("A", "verse", ["Ebmaj9", "Dm7", "Gm9", "Fsus4", "Ebmaj9", "F/Eb", "Dm7", "Gm9", "Cm9", "F7sus4", "Bbmaj9", "Bb/D", "Ebmaj9", "Ebm6", "Bbmaj9/D", "F7sus4"]),
       ("フック", "drop", ["Gm9", "Ebmaj9", "Bbmaj9", "F6"] * 3),
       ("サビ1", "chorus", P_S),
       ("B", "pre", ["Cm9", "Dm7", "Ebmaj9", "F6", "Gm9", "Gm9/F", "Ebmaj9", "Dm7", "Cm9", "Dm7", "Ebmaj9", "F7sus4"]),
       ("サビ2", "chorus", P_S),
       ("立ち上げ", "build", ["Ebmaj9", "Ebmaj9", "F6", "F6", "Gm9", "Gm9", "Ab6", "F7sus4"]),
       ("サビ3", "chorus", P_S),
       ("新しい", "bridge", ["Gbmaj7", "Abadd9", "Bbmaj9", "Bbmaj9", "Gbmaj7", "Ab6", "Fm9", "Bb7sus4", "Ebmaj9", "Dm7", "Cm9", "F7sus4"]),
       ("サビ別", "chorus", ["Gm9", "Ebmaj9", "Cm9", "Dm7", "Gm9", "Ebmaj9", "Cm9", "F7sus4", "Ebmaj9", "Bbmaj9"])]
SC = [c[0] for c in CHS]
for n_, k_, c_ in CHS: S.scene(n_, len(c_), k_, c_)
assert S.nb == 94, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.2; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝B♭3。テトの音域 A3〜F#5 → この調では 7,〜5'） =================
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
CORE = lambda a, b, c, d: row(f"{a} {b} {c}", d, "2e 6e 8e")      # 芯: 裏・裏・表の3音で同じ高さ

# A: 3小節の句（2小節うたって、3小節めの頭で句を置く）。最後の1小節はまるごと休む（息をのむ）
SG.sing("A", [CORE("き", "み", "の", "5 5 5"), row("となりで みる", "6 5 3 5 6 5", "0e 10e"), row("そら", "3 2", "0q"),
              CORE("お", "な", "じ", "6 6 6"), row("あおの はずなのに", "5 6 5 3 2 3 5 6", "0e 6e"), row("ちがう", "7 6 5", "0q"),
              CORE("ぼ", "く", "の", "3 3 3"), row("あおわ すこし", "5 6 5 3 2 3", "0e 8e"), row("くらい", "4 3 2", "0q"),
              CORE("き", "み", "の", "1' 1' 1'"), row("あおわ とおく", "2' 1' 6 5 6 5", "0e 8e"), row("すんでる", "3 5 6 5", "0e"),
              row("かぜに たずねても", "5 5 6 5 3 2 3 5", "0e 6e"), row("この いろの", "4 5 b6 5 4", "0e 8e"), row("なまえわ ない", "3 2 1 2 3 3", "0e 10e"), R_])
# サビ1: 1小節の短い句をたたみかける
SAVE = [row("それでも ここに", "3 5 6 1' 2' 1' 6", "0e 8e"), row("いたい", "b6 1' 5", "0q")]
SG.sing("サビ1", [row("ちかいのに", "3' 2' 1' 6 5", "0e"), row("とどかない", "2' 1' 6 5 5", "0e"), row("ならんでも", "3' 2' 1' 6 5", "0e"),
                  row("まじわらない", "3' 3' 2' 1' 6 5", "0e"), row("おなじ うたの", "5' 4' 3' 2' 1' 2'", "0e 8e"), row("ちがう ばしょ", "1' 6 5 4 5", "0e 8q")] + SAVE)
# B: 同じ音を連打してから跳ぶ
SG.sing("B", [row("なんども なんども", "2 2 2 6 2 2 2 1'", "0e 8e"), row("ことばを さがす", "3 3 3 1' 6 5 3", "0e 8e"),
              row("むねの おくまで", "4 4 4 2' 1' 6 5", "0e 8e"), row("ひとり たどる", "5 5 5 2' 1' 6", "0e 8e"),
              row("にてる ことばわ", "6 6 6 3' 2' 1' 6", "0e 8e"), row("たくさん あるのに", "6 6 6 5 6 5 3 5", "0e 8e"),
              row("ぴたりと くる", "5 5 5 2' 1' 6", "0e 10e"), row("ことばが ない", "3 3 3 2' 6 5", "0e 10e"),
              row("ひらいた ままの", "2 2 2 6 5 4 2", "0e 8e"), row("まどの そばで", "3 3 3 1' 6 5", "0e 8e"),
              row("ひとつの ことば", "4 4 4 2' 1' 6 5", "0e 8e"), row("さがしてる", "5 6 5 4 5", "0e")])
# サビ2: 1拍早く食って入る（句の最後の音を、次の小節の 12マスめに置く）
SG.sing("サビ2", [row("ほんとうわ い", "3' 2' 1' 6 5 5", "0e 12e"), row("えないまま と", "1' 6 5 3 5 5", "0e 12e"),
                  row("なりで わ", "6 5 3 3", "0e 12e"), row("らうよ", "2 3 5", "0q"),
                  row("つないだ ての", "5' 4' 3' 2' 1' 2'", "0e 10e"), row("すきまの かぜ", "1' 6 5 4 5 5", "0e 10e")] + SAVE)
# サビ3: 1拍早く食って入る
SG.sing("サビ3", [row("とどかなくても", "3' 2' 1' 6 5 6 5", "0e"), row("いいよ ち", "1' 6 5 5", "0e 12e"),
                  row("がう あおの まま", "6 5 3 5 6 5 5", "0e 4e 10e"), row("き", "5", "12e", 16),
                  row("みが わらうなら", "6 5 4 3 2 3 4", "0e 6e"), row("それで いい", "5 6 5 4 5", "0e 8q")] + SAVE)
# 新しい: 休みから入って最後をのばす
SG.sing("新しい", [row("もしも", "b6 1' 1'", "4e"), row("おなじ ときに", "b7 1' 2' 4' 2' 1'", "4e 10e"),
                   row("うまれて いたら", "3' 2' 1' 6 5 6 5", "4e 12s"), R_,
                   row("なんて", "b6 5 4", "4e"), row("かんがえても", "4 5 b7 1' 2' 1'", "4e"),
                   row("しかたないね", "2' 1' b7 5 4 5", "4e"), R_,
                   row("だから いまわ", "5 6 5 3 2 3", "4e 10e"), row("この ままで", "6 5 3 5 6", "4e 10e"),
                   row("いい", "2' 1'", "4q"), R_])
# サビ別（別の和音）: 高い音から下りてくる。最後の「と」は調の外の D♭ を強い拍に置いて D へすべりこむ。「で」で後奏なしに終わる
SG.sing("サビ別", [row("ちかいのに", "3' 2' 1' 6 5", "0e"), row("とどかない", "2' 1' 6 5 5", "0e"), row("ならんでも", "3' 2' 1' 6 5", "0e"),
                   row("まじわらない", "3' 2' 1' 6 5 3", "0e"), row("それでも ここで", "5' 4' 3' 2' 1' 6 5", "0e 8e"), row("うたう", "3' 2' 1'", "0q"),
                   row("ちがう あおの", "2' 1' 6 5 4 5", "0e 8e"), row("まま", "6 5", "0q"),
                   CORE("き", "み", "の", "1' 1' 1'"), row("と な り で", "b3' 3' 2' 1'", "0s 1s 2s 4e", 16)])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
MARTIN_FX = [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.7}, {"type": "eq", "low": -5, "mid": 2, "midHz": 3000, "high": 4}]
AGM = lambda v, pn: {"volume": v, "pan": pn, "patch": "martinGuitar", "reverb": 0.18, "fx": MARTIN_FX}
GAL = [S.track(f"アコギL{i + 1}弦め", "lead", **AGM(0.13, -0.3)) for i in range(6)]          # 主役のアコギ（左より）
GAR = [S.track(f"アコギR{i + 1}弦め", "lead", **AGM(0.1, 0.36)) for i in range(6)]           # 重ね（サビだけ）
AL, AR = G2.Strummer(GAL, S, 4001), G2.Strummer(GAR, S, 4002)
GL, GR = NT.guitars(S)                                                                        # 辞書のクリーンギター（右だけ使う）
EG = G2.Strummer(GR, S, 4003)
BASS = NT.bass(S)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(0.04, 0.12, 0.2)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=0.08, reverb=0.35, sustain=1.6)
LEAD = NT.lead(S, lp=4800, bright=0.0).a                                                      # 辞書の主役のシンセ（立ち上げだけ）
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
def strum(b, pat, st, fe=16): st.bar(b, pat, sh_open(b), feel=fe)
FP = ("0-3-1-4-2-3-1-4-", "0---2-4-3---1-3-", "1-0-4-2-3---2-1-", "0-3-4-1---2-3---")      # 跳ぶ・戻る指弾き（なぞるだけにしない）
HALF = ("0-3-1-4-2-------", "0---2-4-3-------", "1-0-4-2---------", "0-3-4-1---------")      # 前の半分だけ弾いて、あとはのばす（ピアノに渡す）
def pick(b, k, pats=FP, st=None): (st or AL).arp(b, pats[k % 4], sh_open(b))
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
def piano(b, rs=((0, 8), (8, 8)), v=56, center=66, left=None):
    """右手の和音（3声）と左手。4小節の句で、1小節めを強く入り、2〜3小節めでふくらみ、4小節めで少し引く。上の音を少し強く"""
    n, i, L, kind = S.scene_of(b); ph = i % 4; va = sorted(voice(S.chords[b], center, 3))
    arc = (3, 6, 5, 2)[ph] + (4 if i == 0 else 0)
    for j in range(3):
        pn(KR[j], b, [(i_, L_, N(va[j]), max(30, min(110, v + arc - 7 * k + (-6, -3, 4)[j] + (5 if k == 0 else 0)))) for k, (i_, L_) in enumerate(rs)])
    r = low(b, 40); lf = left if left is not None else ((rs[0][0], 16 - rs[0][0]),)
    pn(KL, b, [(i_, L_, N(r if k == 0 else r + 7), max(30, min(110, v + arc + (8 if k == 0 else -6)))) for k, (i_, L_) in enumerate(lf)])
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# ドラム（辞書: 素直な生ドラム・はねる16分のあと乗り）
KB = ("X......xX.......", "X.....x.X..x....", "X......xX....x..", "X.....x.X.......")
SB = ("....X.......X...", "....X..o....X..o", "....X.......X.o.", "....X..o....X...")
HB = ("x.xox.xox.xox.xo", "x.x.x.xox.x.x.xo", "x.xox.xox.xox.xO", "x.x.x.xox.x.x.x.")
RB = ("r.r.R.r.r.r.R.r.", "r.rrR.r.r.r.R.rr")
FILLS = [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.........", t="........1.2.3.4.", c=NO),
         dict(k="X.....x.X.......", s="....X...o.o.X.XX", h="x.x.x.x.x.......", t=NO, c=NO),
         dict(k="X.......X..X....", s="....X.......X...", h="x.x.x.x.........", t="..........1.2233", c=NO),
         dict(k="X.......X.......", s="....X.....X.X.X.", h="x.x.x.x.x.......", t="..............44", c=NO)]
# 辞書の主役のシンセ（立ち上げ）: 歌はなぞらない、上がっていく対旋律
LD = ["5:1.5 6:0.5 5:1 3:1", "2:1 3:0.5 5:0.5 6:2", "2':1.5 1':0.5 7:1 5:1", "6:1 5:0.5 3:0.5 2:2",
      "3':1.5 2':0.5 1':1 6:1", "5':1 4':0.5 3':0.5 2':2", "4':1.5 2':0.5 b7:1 5:1", "1':2 5:1 R:1"]
def mv(line, key=KA, oct=4, vel=72):
    out = key.mel(line, oct=oct).split(); assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 0.01, line
    return " ".join(t if t.startswith("R") else f"{t}%{vel}" for t in out)
STRUM = ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")
SOFTST = ("D-------d--uD---", "D---d------uD---")

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "A":                                                       # A: 和音を1回鳴らしてすぐ歌 → 指弾き。3小節めの後ろ半分はピアノが答える（アコギは鳴らしはじめない）
        if i == 0: strum(b, "D---------------", AL)
        elif i == 15: AL.arp(b, "0-------3-----2-", sh_open(b))       # 歌はまるごと休む（息をのむ）。楽器は消さず、アコギが3音だけそっと置く
        elif i % 3 == 2: pick(b, i, HALF); piano(b, ((8, 8),), 50 + i)
        else: pick(b, i)
        if 3 <= i < 16: bassb(b, i, 0.7 + i * 0.01)
        if 9 <= i < 16: put_bar(D, b, dict(k="X.......x.......", s="............o...", h="x...x...x...x...", t=NO, c=NO))
    elif n == "フック":                                                # フック: アコギとピアノが半小節ずつ交代で話す。右のクリーンギター（辞書）は分散和音で下に
        pick(b, i, HALF); piano(b, ((8, 4), (12, 4)), 56, 68 + (i % 4) * 2); bassb(b, i, 0.85)
        put_bar(D, b, dict(k=("X.........x.....", "X.....x...x.....")[i % 2], s="........x.......", h="x.x.x.x.x.x.x.x.", t=NO, c=NO))
        if i >= 4: EG.arp(b, ("0---3-1-4-------", "1---0-4-2-------")[i % 2], sh_open(b))
        if i in (0, 8): CRASH(b)
        if last: put_bar(D, b, FILLS[1])
    elif n in ("サビ1", "サビ2", "サビ3"):                              # サビ: かき鳴らし（サビ3 は左右）。最後の小節（調の外の G♭）だけ、アコギは休んでピアノ
        big = n == "サビ3"
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=NO if (n != "サビ1" and i >= 4) else HB[i % 4], t=NO, c=RB[i % 2] if (n != "サビ1" and i >= 4) else NO))
        if i < 7:
            strum(b, STRUM[i % 2], AL)
            if n != "サビ1": strum(b, STRUM[(i + 1) % 2], AR)
        else: piano(b, ((0, 16),), 60 + (4 if big else 0))
        bassb(b, i, 1.0 if big else 0.92)
        if n != "サビ1": EG.arp(b, ("0-3-1-4-2-3-1-4-", "0---2-4-3---1-3-")[i % 2], sh_open(b))
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[(0, 2, 3)[("サビ1", "サビ2", "サビ3").index(n)]])
    elif n == "B":                                                     # B: 指弾きと、右のクリーンギター。4小節ごとの終わりはピアノが答える。ライドで刻む
        put_bar(D, b, dict(k=("X.......X.......", "X.....x.X.......")[i % 2], s="....x.......X...", h=NO, t=NO, c=RB[i % 2]))
        if i % 4 == 3: piano(b, ((0, 8), (8, 8)), 56)
        else: pick(b, i)
        EG.arp(b, ("0---3-1-4-------", "1---0-4-2---3---")[i % 2], sh_open(b)); bassb(b, i, 0.9)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[0])
    elif n == "立ち上げ":                                              # 立ち上げ: アコギの16分のかき鳴らしと、辞書の主役のシンセの対旋律。タムで上がる（上がる音は使わない）
        strum(b, ("D-d-D-d-D-d-D-d-", "D-dudud-D-dudud-", "DudududuDudududu", "DudududuDudududu")[min(3, i // 2)], AL)
        LEAD.bar(b, mv(LD[i], KA, 4, 70 + i * 3)); bassb(b, i, 0.9 + i * 0.02)
        put_bar(D, b, dict(k=("X.......X.......", "X...X...X...X...")[i >= 4], s=("....X.......X...", "....X..o....X.o.")[i >= 4], h=NO, t=NO, c=RB[i % 2]))
        if i == 3: put_bar(D, b, FILLS[2])
        if last: put_bar(D, b, dict(k="X.......X...X...", s="....X...o.o.X.XX", h=NO, t="........1.2.3344", c=NO))
    elif n == "新しい":                                                # 新しい: ここだけピアノが主役（アコギは休む）。4小節めはピアノが休み、アコギが答える
        if i % 4 == 3: pick(b, i, HALF)
        else: piano(b, ((4, 4), (8, 8)) if i % 2 == 0 else ((0, 8), (8, 8)), 58, 66 + (i % 3) * 2, left=((0, 8), (8, 8)))
        bassb(b, i, 0.78)
        put_bar(D, b, dict(k="X...............", s="........o.......", h="x...x...x...x...", t=NO, c=NO) if i < 8 else dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4], t=NO, c=NO))
        if last: put_bar(D, b, FILLS[3])
    elif n == "サビ別":                                                # サビ別: 左右のかき鳴らし → だんだん軽く。最後の小節の「で」で、はじめてアコギとピアノが一緒に鳴る（後奏なし）
        if i < 8:
            put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4] if i < 4 else NO, t=NO, c=RB[i % 2] if i >= 4 else NO))
            strum(b, STRUM[i % 2] if i < 6 else SOFTST[i % 2], AL); strum(b, STRUM[(i + 1) % 2] if i < 6 else SOFTST[(i + 1) % 2], AR)
            bassb(b, i, 1.0 - max(0, i - 5) * 0.06); EG.arp(b, ("0-3-1-4-2-3-1-4-", "0---2-4-3---1-3-")[i % 2], sh_open(b))
            if i == 0: CRASH(b)
        elif i == 8:
            pick(b, i); strum(b, SOFTST[0], AR); bassb(b, i, 0.75)       # 急に細くしない: 右のかき鳴らしとベースは軽くして残す
            put_bar(D, b, dict(k="X.......x.......", s="............o...", h=NO, t=NO, c="r...r...r...r..."))
        else:
            strum(b, "----D-----------", AL); strum(b, "----D-----------", AR); piano(b, ((4, 12),), 60, left=((4, 12),))
            ev(BASS, b * 4 + 1, 3.0, low(b, 28), 84)
for _st in (AL, AR, EG): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
mark(LEAD, chain(RUN_LEGATO, LONG_DIM, SWELL_IN))
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
S.fade_out = 0
S.desc = ("仮: アコギが主役のバラード × 辞書の要素（82・変ロ長調・はねる16分のあと乗り・約4分35秒）。重音テト（クリア）。"
          "きみの青とぼくの青は少しちがう。風にたずねても、この色の名前はない。アコギとピアノは同じ瞬間に鳴りはじめず交代で弾き、最後の歌の音でだけ一緒に鳴る。")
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
for _st in (AL, AR, EG): _vel_safe(_st, js)
for s_ in js.get("sections", []): s_["from"] = "none"
save(path, js)
if VOCAL:
    backing(path, 0.9)
    def tune(x):                                                       # 調声（この曲用）: A と新しいは話すようにそっと。サビは頭を強く、跳ぶ所でしゃくる。のばす音だけゆらす
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if x["scene"] in ("A", "新しい"): mk += "?"
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "pre"):
            if L_ >= 1.25: mk += "~"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 5, "pre": 8, "chorus": 12, "bridge": 6, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.15, slash=0.35, vib_min_beats=1.0, vib_start=0.5, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.08, "pre": 0.0, "chorus": 0.1, "bridge": -0.06}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.06 if n_ in ("サビ3", "サビ別") else 0) - (0.08 if n_ == "サビ別" and q >= 8 else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.2
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.28; js["grooveFeel"] = "laidback"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
