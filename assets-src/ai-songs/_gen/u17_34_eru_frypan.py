#!/usr/bin/env python3
# U17-34「真夜中のフライパン」（仮）— える姉さんの曲 18（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「順番にあと10曲…辞書と夜明けで別別に似た曲を5曲ずつ…」→ 辞書に似た曲の4曲め
# 物語: 冷蔵庫の明かりだけの夜。今日はごほうびの日だから、いちばんぶあついお肉をえらぶ。塩こしょう、にんにく少し、火をつけて油をひいて、
#   じゅうと鳴れば、もう戻れない。夜中のごちそう、ひとりじめ。だれにもないしょのレアの色。重さのことはあした考える。
#   がんばりぬいた日の終わりに、わたしにわたす金メダル。甘いものは冷凍庫の奥。窓の外の、どこかで起きているだれかにもごほうびを。
#   お皿をあらって、はみがきして、ゆめの中でもおいしいにおい。最後に「ごちそうさまでした」。
# 辞書に似せる所: 編成（主役のシンセ modernLead・左右のクリーンギター・指弾きのベース・素直な生ドラム Naked・ピアノ）・9th の響き・シンプルさ
# 辞書と変える所: ヘ長調・104・ファンクの16分（サビ）とはねる16分（A）・ギターは短い「チャッ」の刻みが多い・始まりはフライパンの「じゅっ」
#   （数式で作った音を別のステムで足す: tools/sfx/sizzle.py）・終わりは新しい旋律「ごちそうさまでした」を1回だけ。この曲の色はドローバーオルガン
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1381 → 1382 --skeleton）。始まり方は、ほかの曲と同じにならないよう決めなおした
# 旋律の芯（くじ）: 付点で同じ音を3回打って、1オクターブ下へ落ちる（れ・い・ぞ … う）。崩し: 1小節まるごと休む（語り）・休みの入った2音
# 上がる音（キュイーン）は使わない。声: キュート（1曲通して1種類）
# 使い方: VB_VOCAL=1 python3 assets-src/ai-songs/_gen/u17_34_eru_frypan.py 出力.json
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, random as _rnd
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 104

S = Song("99", "u17-34-eru-frypan", "真夜中のフライパン（仮）", "Midnight Frying Pan", BPM, 4, "F", "major", "眠れない辞書のバンド（104・ヘ長調・ファンクの16分）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("F", "major")
CH_S = ["Bbmaj9", "C6", "Am7", "Dm9", "Gm9", "C7sus4", "Bbmaj9", "C6", "Am7", "Dm9", "Gm9", "C7"]
CHS = [("じゅっ", "intro", ["Fmaj9"]),
       ("A", "verse", ["Fmaj9", "Dm9", "Gm9", "C7sus4"] * 2),
       ("語り", "verse", ["Bbmaj9", "Am7", "Gm9", "C9"] * 2),
       ("サビ1", "chorus", CH_S),
       ("ソロ", "drop", ["Dm9", "Gm9", "C6", "Fmaj9"] * 2),
       ("語り2", "verse", ["Fmaj9", "Dm9", "Gm9", "C7sus4"] * 3),
       ("サビ2", "chorus", ["Dm9", "Bbmaj9", "C6", "Am7", "Gm9", "A7", "Dm9", "Dm9/C", "Bbmaj9", "C6", "Fmaj9", "C7sus4"]),
       ("A2", "verse", ["Fmaj9", "Dm9", "Gm9", "C7sus4"] * 2),
       ("ドロップ", "drop", ["Dm9", "Gm9", "C6", "Fmaj9"] * 2),
       ("サビ3", "chorus", CH_S),
       ("新しい", "pre", ["Bbmaj9", "C6", "Am7", "Dm9", "Gm9", "C6", "Fmaj9", "F7", "Bbmaj9", "C6", "Dm9", "C7sus4"]),
       ("終わり", "outro", ["Bbmaj9", "C7sus4", "Fmaj9", "Fmaj9"])]
SC = [c[0] for c in CHS]
for n_, k_, c_ in CHS: S.scene(n_, len(c_), k_, c_)
assert S.nb == 105, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝F4。テトの音域 A3〜F#5 → この調では 3,〜1'） =================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); R_ = ("R", "", "")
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

# A: 小節のまん中から入る。芯＝付点で同じ音を3回打って、1オクターブ下へ
SG.sing("A", [row("れいぞ", "5 5 5", "8d"), row("うこの あかりだけの よる", "5, 1 2 3 2 1 2 3 2 1 2", "0e 6s 12e"),
              row("おなか", "5 5 5", "8d"), row("が ちいさく なりだした", "5, 1 2 3 4 3 2 1 2 1", "0e 2e 10s"),
              row("きょうは", "5 5 5", "8d"), row("ごほうびの ひだから", "5, 1 2 3 2 1 2 3 2", "0e 10s"),
              row("いちば", "5 5 5", "8d"), row("ん ぶあつい のを えらぶ", "5, 1 2 3 4 3 2 4 5 4", "0e 2s 6e 10e")])
# 語り: 高い音から下りてくる（16分の早口）。崩し＝1小節まるごと休む
SG.sing("語り", [row("しお こしょう にんにく すこし", "1' 1' 7 6 5 4 4 3 2 1 2 1", "0s 2s 6s 11s"), row("ひを つけて", "1' 7 6 5 3", "4e 8e"),
                row("あぶらを ひいて", "1' 1' 7 6 5 4 2", "0s 6s"), row("じゅうと なれば", "5 5 5 6 5 4", "0e 8s"),
                row("もう もどれない", "1' 6 6 5 4 3 4", "0e 6s"), R_,
                row("にじゅうびょうずつ", "1' 1' 7 6 5 4 2", "0s"), row("うらおもて", "3 4 5 4 3", "0e")])
# サビ1: 同じ音を連打してから跳ぶ（2小節の句）
CH1 = [row("よなかの ごちそう", "4 4 4 4 1' 6 5 4", "0e 8e"), row("ひとりじめ", "6 5 3 2 3", "0e"),
       row("だれにも ないしょの", "3 3 3 3 7 6 5 3", "0e 8e"), row("レアの いろ", "1 6, 1 2 3", "0e 8e"),
       row("おもさの ことは", "2 2 2 2 6 5 4", "0e 8e"), row("あした かんがえる", "5 4 2 4 5 4 5 1'", "0e 6s"),
       row("いまは この", "4 4 4 4 1'", "0e 8e"), row("かおりに まけて いい", "7 6 5 3 2 3 5 5 6", "0s 6s 12s"),
       row("がんばりぬいた", "3 3 3 3 7 6 5", "0e"), row("ひの おわりに", "6 5 3 2 1 3", "0e 6e"),
       row("わたしに わたす", "2 2 2 2 6 5 4", "0e 8e"), row("きんメダル", "3 5 7 6 5", "0e")]
SG.sing("サビ1", CH1)
# 語り2: 2小節の句
SG.sing("語り2", [row("ごはんを ちゃわんに", "1 1 2 3 5 5 3 2", "0e 8e"), row("すこしだけ", "3 2 1 6, 1", "0e"),
                 row("サラダは あしたの", "2 2 3 4 6 6 4 2", "0e 8e"), row("わたしに まかせ", "4 4 2 1 2 4 5", "0e 8e"),
                 row("あまい ものは", "1 2 3 5 3 2", "0e 8e"), row("れいとうこの おく", "1 2 3 2 1 6, 1 2", "0s 8e"),
                 row("アイスを ひとつ", "2 2 3 4 6 4 2", "0e 8e"), row("おまけに だす", "4 4 2 1 2 5", "0e 10e"),
                 row("いすで ひざを", "1 2 3 5 3 2", "0e 8e"), row("かかえて すわる", "1 2 3 2 1 6, 1", "0e 8e"),
                 row("テレビの おとを", "2 2 3 4 6 4 2", "0e 8e"), row("ちいさく して", "4 4 2 1 2 5", "0e 10e")])
# サビ2（別の和音）: 高い音から下りてくる
SG.sing("サビ2", [row("よなかの ごちそう", "1' 1' 7 6 5 3 2 1", "0e 8e"), row("ひとりじめ", "2 1 6, 1 2", "0e"),
                 row("だれにも ないしょの", "1' 7 6 5 6 5 3 2", "0e 8e"), row("レアの いろ", "3 6, 3 2 3", "0e 8e"),
                 row("いいよね いいよね", "6 6 5 4 6 6 5 4", "0e 8e"), row("きょうくらい", "7 #5 3 7 3", "0e"),
                 row("わたしが わたしを", "1' 1' 7 6 6 6 5 3", "0e 8e"), row("あまやかす", "3 2 1 2 3", "0e"),
                 row("ナイフの おとが", "1' 1' 6 6 5 4 5", "0e 8e"), row("かちゃりと なる", "6 5 3 2 3 5", "0e 10e"),
                 row("ちいさな ちいさな", "1' 7 6 5 6 5 3 2", "0e 8e"), row("しあわせの おと", "1 2 4 5 4 5 4", "0s 8e")])
# A2: 同じ音を連打してから跳ぶ
SG.sing("A2", [row("まどの そとは", "3 3 3 3 3 1'", "0e 6e"), row("しずかな まち", "7 6 5 3 2 3", "0e 8e"),
               row("だれかも どこかで", "2 2 2 2 2 6 5 4", "0e 8e"), row("おきてる かな", "4 5 4 2 4 5", "0e 10e"),
               row("おなじ よるに", "3 3 3 3 3 1'", "0e 6e"), row("すこしだけ", "7 6 5 3 2", "0e"),
               row("ごほうびを あげて", "2 2 2 2 2 6 5 4", "0e 10e"), row("いますように", "4 5 4 2 4 5", "0e")])
# サビ3: 休みから入って最後をのばす（3小節で1句）
SG.sing("サビ3", [row("よなかの ごちそう", "4 4 4 4 1' 6 5 4", "4e 12s"), row("ひとりじめ", "6 5 3 2 3", "0e", 16), R_,
                 row("だれにも ないしょの", "3 3 3 3 1' 7 6 5", "4e 12s"), row("レアの いろ", "4 2 1 2 4", "0e 8e", 16), R_,
                 row("あしたの わたしが", "4 4 4 4 1' 6 5 4", "4e 12s"), row("なげいても", "6 5 3 2 3", "0e", 16), R_,
                 row("きょうの わたしは", "3 3 3 1' 7 6 5", "4e 12s"), row("まんぞく", "4 5 6 5", "0q", 16), R_])
# 新しい: 1拍早く食って入る気持ちで、2小節の句
SG.sing("新しい", [row("おさらを あらい", "3 3 5 6 6 5 3", "0e 8e"), row("あかりを けして", "2 3 5 3 2 1 2", "0e 8e"),
                  row("はみがき したら", "3 3 5 3 1' 7 5", "0e 8e"), row("まくらへ もぐる", "6 5 3 2 3 2 1", "0e 8e"),
                  row("おなかの なかが", "2 2 4 6 6 5 4", "0e 8e"), row("あたたかい", "3 5 6 5 3", "0e"),
                  row("ゆめの なかでも", "3 3 5 1' 7 6 5", "0e 6e"), row("おいしい におい", "6 5 3 1 3 5 3", "0e 8e"),
                  row("また つかれた", "4 4 4 5 6 5", "0e 6e"), row("ひには", "6 5 3", "0e"),
                  row("このよるを", "3 3 5 6 5", "0e"), row("おもいだそう", "4 4 5 4 2 5", "0e")])
# 終わり: 新しい旋律を1回だけ「ごちそうさまでした」
SG.sing("終わり", [row("ごち そう さま", "6 5 6 1' 6 5", "0q 8e 12e"), row("でした", "5 4 5", "0q", 16), R_, R_])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
LEAD = NT.lead(S, lp=4800, bright=0.0).a                 # 主役は modernLead だけ（重ねのパルスは使わない。辞書の家族の曲と音色を分ける）

BASS = NT.bass(S)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(-0.08, 0.0, 0.08)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=-0.04, reverb=0.35, sustain=1.6)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 3401), G2.Strummer(GR, S, 3402)
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def bl(b, pat, lo=31):
    ch = S.chords[b]; r = low(b, lo); nx = low(min(b + 1, S.nb - 1), lo); fifth = r + 12 if "/" in ch else r + 7
    pit = {"x": r, "o": r + 12, "f": fifth, "a": fifth if nx == r else nx - 1}
    BASS.bar(b, grid("".join("X" if c in "XOFA" else "x" if c in "xofa" else c for c in pat), lambda i: pit[pat[i].lower()]))
def mv(line, key=KA, oct=4, vel=72):
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = key.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 0.01, line
    return " ".join(t if t.startswith("R") else f"{t}%{min(120, vel + 30) if m == '!' else max(30, vel - 26) if m == '?' else vel}" for t, m in zip(out, marks))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b])
    try: return G2.open_shape(c)
    except AssertionError: return G2.low_shape(c, with_third=True)
def clean(b, pat, fe=8, st=None): (st or SL).bar(b, pat, sh_open(b), feel=fe)
ARP = ("0-3-1-4-2-3-1-4-", "0---2-4-3---1-3-", "1-0-4-2-3---2-1-", "0-3-4-1---2-3---")      # 跳ぶ・戻る分散和音（なぞるだけにしない）
def arp(b, k, st=None): (st or SR).arp(b, ARP[k % 4], sh_open(b))
def pn(tr, b, items):
    out = []; pos = 0
    for i, L, nm_, v in items:
        assert i >= pos and i + L <= 16, items
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        out.append(f"{nm_}:{L * 0.25:g}%{v}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    tr.bar(b, " ".join(out))
def piano(b, rs=((0, 8), (8, 8)), v=56, center=66):
    n, i, L, kind = S.scene_of(b); ph = i % 4; va = sorted(voice(S.chords[b], center, 3))
    arc = (3, 6, 5, 2)[ph] + (4 if i == 0 else 0)
    for j in range(3):
        pn(KR[j], b, [(i_, L_, N(va[j]), max(30, min(110, v + arc - 7 * k + (-6, -3, 4)[j] + (5 if k == 0 and i_ == 0 else 0)))) for k, (i_, L_) in enumerate(rs)])
    r = low(b, 43); pn(KL, b, [(0, 8, N(r), max(30, min(110, v + arc + 8))), (8, 8, N(r + 7), max(30, min(110, v + arc - 6)))])
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# この曲の色: ドローバーオルガン（サビとソロの和音の押し）
ORG = [S.track(f"ドローバーオルガン{i + 1}", "drawbarOrgan", volume=0.1, pan=(-0.25, 0.25, 0.0)[i], reverb=0.2) for i in range(3)]
def organ(b, rs=((0, 3), (6, 2), (10, 6)), v=60):
    va = sorted(voice(S.chords[b], 64, 3))
    for j in range(3): pn(ORG[j], b, [(i_, L_, N(va[j]), max(30, v + (6 if k == 0 else 0) - j * 2)) for k, (i_, L_) in enumerate(rs)])
# 主役のシンセのソロ: 付点で同じ音を3回 → 1オクターブ下
SOLO = ["5:0.75 5:0.75 5:0.5 5,:1 R:0.5 6,:0.5", "1:0.5 2:0.5 4:1 2:0.5 1:0.5 2:1", "5:0.75 5:0.75 5:0.5 6:1 5:0.5 3:0.5", "2:0.5 3:0.5 5:2 R:1",
        "1':0.75 1':0.75 1':0.5 1:1 R:1", "2:0.5 4:0.5 6:1 5:0.5 4:0.5 2:1", "5:0.5 6:0.5 1':1 7:0.5 6:0.5 5:1", "6:1 5:1 3:2"]
HK = SOLO
def hook(b, k, vel=74): LEAD.bar(b, mv(HK[k % 8], KA, 5, vel))
# ドラム（素直な生ドラム）: サビはファンクの16分、A ははねる16分
KF = ("X..x..x...X..x..", "X..x..x...X...x.", "X.....x...X..x..", "X..x....x.X...x.")
SF = ("....X..o.o..X..o", "....X..o....X.o.", "....X..o.o..X..o", "....X.o.....X..o")
HF = ("xxXxxxXxxxXxxxXx", "xxXxxxXxxxXxxOXx", "xxXxxxXxxxXxxxXx", "xxXxxOXxxxXxxxXx")
KB = ("X......xX.......", "X.....x.X..x....", "X......xX....x..", "X.....x.X.......")
SB = ("....X.......X...", "....X..o....X..o", "....X.......X.o.", "....X..o....X...")
HB = ("x.xox.xox.xox.xo", "x.x.x.xox.x.x.xo", "x.xox.xox.xox.xO", "x.x.x.xox.x.x.x.")
FILLS = [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.........", t="........1.2.3.4.", c=NO),
         dict(k="X.....x.X.......", s="....X...o.o.X.XX", h="x.x.x.x.x.......", t=NO, c=NO),
         dict(k="X.......X..X....", s="....X.......X...", h="x.x.x.x.........", t="..........1.2233", c=NO),
         dict(k="X.......X.......", s="....X.....X.X.X.", h="x.x.x.x.x.......", t="..............44", c=NO)]
BB = ("X--x--x-o-x--x-a", "X--x--x-o-x-x--a", "X----x--o-x--x-a", "X--x--x-o---x--a")      # 指弾きのベース（ファンク）
BS = ("X--x-o-f--x--o-a", "X--x-o-x--f--o-x", "X----o-x--x-f---", "X--x-o----x--o-a")      # 指弾きのベース（はねる）
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "じゅっ":                                              # 始まり: フライパンの「じゅっ」（別のステム）と、左のギターの短い「チャッ」2つ
        clean(b, "............D-u-", st=SR)
    elif n in ("A", "A2"):                                         # A: はねる16分を小さく、指弾きのベース、右のギターの分散和音、ピアノ。A2 は左の短い「チャッ」
        put_bar(D, b, dict(k=KB[i % 4], s="....x.......x...", h=HB[i % 4], t=NO, c=("c" + "." * 15) if i == 0 else NO)); bl(b, BS[i % 4]); arp(b, i)
        piano(b, ((0, 6), (6, 10)), 52)
        if n == "A2": clean(b, "....D-......D-..", st=SL)
        if last: put_bar(D, b, FILLS[1])
    elif n in ("語り", "語り2"):                                    # 語り: ファンクの16分。ピアノを短く、ギターは2・4拍の短い「チャッ」。語りの6小節目は全員で休む（息をのむ）
        put_bar(D, b, dict(k=KF[i % 4], s=SF[i % 4], h=HF[i % 4], t=NO, c=("c" + "." * 15) if i == 0 else NO))
        bl(b, BB[i % 4]); piano(b, ((0, 2), (6, 2), (10, 2)), 54); clean(b, "....D-......D-..", st=SR)
        if n == "語り" and i == 5: put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c=NO)); bl(b, "X---------------")
        if last: put_bar(D, b, FILLS[3])
    elif n in ("サビ1", "サビ2", "サビ3"):                           # サビ: ファンクの16分。左のギターは16分の刻み、オルガンの押し
        put_bar(D, b, dict(k=KF[i % 4], s=SF[i % 4], h=HF[i % 4], t=NO, c=("c" + "." * 15) if i in (0, 6) else NO))
        bl(b, BB[i % 4]); piano(b, ((0, 8), (8, 8)), 58); organ(b, v=58 + (4 if n == "サビ3" else 0))
        clean(b, ("D-dUd-D-dud-D-du", "D-d-D-dud-D-dUd-")[i % 2], fe=16); arp(b, i)
        if n == "サビ3" and i % 3 == 2: hook(b, (i // 3) * 2, 66)
        if last: put_bar(D, b, FILLS[(2, 0, 1)[("サビ1", "サビ2", "サビ3").index(n)]])
    elif n in ("ソロ", "ドロップ"):                                  # ソロ（歌なし）: 主役のシンセのソロ、オルガン、ファンクの16分
        put_bar(D, b, dict(k=KF[i % 4], s=SF[i % 4], h=HF[i % 4], t=NO, c=("c" + "." * 15) if i in (0, 4) else NO)); bl(b, BB[i % 4])
        clean(b, "....D-......D-..", st=SR); arp(b, i); organ(b, ((0, 2), (8, 2)), 56); hook(b, i, 78)
        if last: put_bar(D, b, FILLS[2])
    elif n == "新しい":                                            # 新しい: ライドで、はねる16分。だんだん楽器を減らして、寝る前へ
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=NO, t=NO, c=("r.r.R.r.r.r.R.r.", "r.r.R.r.r.rrR.r.")[i % 2] if i < 10 else NO))
        bl(b, BS[i % 4]); arp(b, i); piano(b, ((0, 8), (8, 8)), 56 - max(0, i - 8) * 3)
        if i < 8: clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2])
        if last: put_bar(D, b, dict(k="X...............", s="............o.o.", h=NO, t=NO, c=NO))
    elif n == "終わり":                                            # 終わり: 「ごちそうさまでした」のあと、ギターの和音とピアノとオルガンが残って止まる
        piano(b, ((0, 16),), 54 - i * 3)
        if i < 2: arp(b, i); bl(b, "X-------x-------")
        else: clean(b, "D---------------" if i == 2 else "................"); organ(b, ((0, 16),), 50 - (i - 2) * 6) if i == 2 else None
        if i == 2: bl(b, "X---------------")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
mark(LEAD, chain(RUN_LEGATO, LONG_DIM))
for tr in ORG: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "")
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
S.fade_out = 0
S.desc = ("仮: える姉さんの曲 18（名前は歌詞に入れない）。眠れない辞書のバンド（104・ヘ長調・ファンクの16分・約4分2秒）。重音テト（キュート）。"
          "真夜中にごほうびのお肉を焼く。フライパンの「じゅっ」で始まり、「ごちそうさまでした」で終わる。")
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
for _st in (SL, SR): _vel_safe(_st, js)
for s_ in js.get("sections", []): s_["from"] = "none"
save(path, js)
if VOCAL:
    backing(path, 0.9)
    def tune(x):                                                       # 調声（この曲用）: サビの頭を強く・跳ぶ所でしゃくる・のばす音だけゆらす。ありがとうと B はそっと
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if x["scene"] in ("終わり",): mk += "?"
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "pre"):
            if L_ >= 1.5 or (k == "pre" and L_ >= 1): mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 14, "bridge": 6, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.15, slash=0.4, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": 0.02, "chorus": 0.12, "bridge": -0.16}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.05 if n_ == "サビ3" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.18
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.12; js["grooveFeel"] = "laidback"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
