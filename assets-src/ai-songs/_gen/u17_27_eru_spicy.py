#!/usr/bin/env python3
# U17-27「キュートキュートスパイシー」（仮）— える姉さんの曲 11（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「次は姉さん曲でキュートキュートスパイシーという曲を作りましょう。ちょっとアイドルっぽさを入れましょう。夜明けに似させて」
#   →（歌詞と曲を決める表）→「良い」。見せたあとに気づいた「ッ」: A（倍の速さ）「スイッチ オン」→「まほうが かかる」（人間に伝えた）
# 物語: 甘いもの（メロンソーダにクリーム）が好きで、ぶあついレアのお肉も好き。苦いお酒も平気な顔。やさしいけれど、ずるい人はにらむ。
#   甘くて辛い「わたしをめしあがれ」。ほんとは弱い所もある（ないしょ）。どちらもほんとのわたし。
# 夜明けの窓口に似せる所: 伴奏の右手・左手・ベース・ドラムを曲1の弾き方で写す（song1_expr）・同じ音色の組・嬰ハ短調（夜明けと同じ）の
#   Aメロ → サビでホ長調の明るさ・最後のサビで1音上げる（夜明けと同じ）・テンポ 136（夜明けは 132）
# アイドルっぽさ: 問いかけと答え（語り2）・パン・パン・パンの合いの手（キックとスネア。クラップは使わない）・カウント「いち に さん し」・
#   サビの終わりに借りてきた和音（ド→レ→ミ＝Cmaj7→D6→E）でぴりっと辛く・最後は全員で1打して止まる
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1227 → 1228 --skeleton）: いきなりBメロ・早口が早い・サビ3回＋ラスサビ・倍の速さのA・
#   ノリは 3・3・2（サビ）とはねる16分（Aメロ・語り）。長さが足りない所は足した（間奏・B1・ラスサビ24）
# 旋律の芯（くじ）: 3連で3つ上がって、4つめで半音下がる（B C# E → D#）。崩し: 芯をさかさま（B1）・1つの音に居すわる（ラスサビの後半）・
#   休みの入った「しゃっくり」の2音（ち・くり）
# この曲だけのもの: はじめのメロンソーダの「ぽん」と泡（数式で作った音を別のステムで足す: tools/sfx/soda_fizz.py）。上がる音（キュイーン）は使わない
# 声: キュート（1曲通して1種類）
# 使い方: python3 assets-src/ai-songs/_gen/u17_27_eru_spicy.py 出力.json
import sys, json, random, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
from song1_expr import Song1, chord

BPM = 136; BEATS = 4
random.seed(1227)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)
KEY = [4, 6, 8, 9, 11, 1, 3]                                   # ホ長調（嬰ハ短調と同じ音）
KEY2 = [(p + 2) % 12 for p in KEY]                             # ラスサビ: 1音上げる（嬰ヘ長調）

SC = [("開け", 1, "intro"), ("B0", 8, "pre"), ("語り1", 8, "verse"), ("サビ1", 8, "chorus"), ("間奏", 4, "interlude"), ("A1", 12, "verse"),
      ("静か", 6, "bridge"), ("B1", 8, "pre"), ("サビ2", 16, "chorus"), ("フック", 8, "interlude"), ("語り2", 8, "verse"), ("立ち上げ", 4, "interlude"),
      ("サビ3", 8, "chorus"), ("A倍", 8, "verse"), ("ソロ", 8, "solo"), ("ラスサビ", 24, "chorus"), ("終わり", 1, "outro")]
LEN = dict((n, l) for n, l, _ in SC)
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 140
CH = {}
def setch(name, seq):
    for i in range(LEN[name]): CH[B0[name] + i] = seq[i % len(seq)]
P_C = ["Amaj7", "B6", "G#m7", "C#m7", "F#m9", "B7sus4", "Cmaj7", "D6"]
P_C2 = ["Bmaj7", "C#6", "A#m7", "D#m7", "G#m9", "C#7sus4", "Dmaj7", "E6"]
P_A = ["C#m9", "C#m9/B", "Amaj7", "G#7"]
P_B = ["F#m9", "G#m7", "Amaj7", "B6", "F#m9", "G#m7", "Amaj7", "B7sus4"]
P_H = ["Eadd9", "Eadd9/G#", "Amaj7", "B6", "C#m9", "B6", "Cmaj7", "D6"]
P_T = ["C#m9", "Amaj7", "F#m9", "G#7"]
setch("開け", ["Eadd9"]); setch("B0", P_B); setch("語り1", P_T); setch("サビ1", P_C); setch("間奏", ["Eadd9", "Eadd9/G#", "Amaj7", "B6"])
setch("A1", P_A); setch("静か", ["Amaj7", "Amaj7", "G#m7", "C#m9", "F#m9", "B7sus4"]); setch("B1", P_B); setch("サビ2", P_C); setch("フック", P_H)
setch("語り2", P_T); setch("立ち上げ", ["Amaj7", "B6", "B7sus4", "B7"]); setch("サビ3", P_C); setch("A倍", P_A); setch("ソロ", P_H)
setch("ラスサビ", P_C2); setch("終わり", ["F#add9"])
UP = set(range(B0["ラスサビ"], TOTAL))
def key_of(bar): return KEY2 if bar in UP else KEY

S1 = Song1()
ROLES = {}
def addv(role, evs): ROLES.setdefault(role, []).extend(evs)
GRID = {}
def hit(inst, beat, ch="x"):
    k = int(round(beat * 4)); g = GRID.setdefault(inst, {})
    if g.get(k) != "X" or ch == "X": g[k] = ch
def crash(bar): hit("crash", bar * 4, "X")
def cp(part, role, bar, src, vs=1.0, va=0, lo=None, hi=None):
    evs = S1.part(part, src, CH[bar], key_of(bar), bar * 4, vel_scale=vs, vel_add=va, lo=lo, hi=hi)
    addv(role, [(s, d, p, v, "<" if d >= 1.5 else "'" if d <= 0.25 and part == "R" and int(round((s % 1) * 4)) % 2 else "") for s, d, p, v in evs])
def cpdrums(bar, src, keep=("kick", "snare", "hihat"), vs=1.0):
    for s, inst, v in S1.drums(src, bar * 4, vs):
        if inst in keep: hit(inst, s, "X" if v >= 90 else "x")
def srcs(rng, n, start=0): return [rng[(start + i) % len(rng)] for i in range(n)]
SPARSE = [5, 6, 7, 8]; MID = [9, 10, 11, 12]; DENSE = [13, 14, 15, 16, 17, 18, 19, 20]; INTRO = [1, 2, 3, 4]; END = [21, 22, 23, 24]
def keys_pad(bar, vel=58, d=4, mark="<", oct_=0, role="keys"):
    r, ct, bs = chord(CH[bar]); base = 55 + oct_; ps = sorted({base + ((t - base) % 12) for t in ct[:4]})
    addv(role, [(bar * 4, d, p, vel, mark) for p in ps])
def keys_stab(bar, vel=72, offs=(0.75, 1.5, 2.75, 3.5)):
    r, ct, bs = chord(CH[bar]); ps = sorted({64 + ((t - 64) % 12) for t in ct[:3]})
    for i, o in enumerate(offs): addv("keys_st", [(bar * 4 + o, 0.28, p, vel + (8 if i == 0 else 0), "'") for p in ps])
def fpad(bar, vel=50, d=4):                                                  # 音程が落ちるパッド（組のプラックといっしょに、空間系の FX で）
    r, ct, bs = chord(CH[bar]); ps = sorted({62 + ((t - 62) % 12) for t in ct[:3]})
    addv("fpad", [(bar * 4, d - 0.1, p, vel, "") for p in ps])
def sparkle(bar, offs=(0, 0.75, 1.5), vel=62):                               # ぼやけたサインのプラックで和音の上の音をきらっと（組の音）
    r, ct, bs = chord(CH[bar]); ps = sorted({79 + ((t - 79) % 12) for t in ct})
    for i, o in enumerate(offs): addv("mbox", [(bar * 4 + o, 0.5, ps[(i * 2) % len(ps)], vel - i * 4, "")])
# ---- ノリ ----
def tresillo(bar, soft=False):                                              # 3・3・2（サビ）
    t0 = bar * 4
    for o, c in ((0, "X"), (1.5, "x"), (3, "X")): hit("kick", t0 + o, c)
    for o in (1, 3): hit("snare", t0 + o, "x" if soft else "X")
    for k in range(8): hit("hihat", t0 + k * 0.5, "x" if k % 2 == 0 else "o")
def bounce(bar, soft=False, var=0):                                         # はねる16分（Aメロ・語り）
    t0 = bar * 4
    for o in (0, 0.75, 2.5) if var % 2 == 0 else (0, 1.75, 2.5): hit("kick", t0 + o, "X" if o == 0 else "x")
    for o in (1, 3): hit("snare", t0 + o, "x" if soft else "X")
    hit("snare", t0 + 2.75, "o")
    for k in range(16): hit("hihat", t0 + k * 0.25, ("x" if k % 4 == 0 else "o") if soft else ("X" if k % 4 == 2 else "x" if k % 2 == 0 else "o"))
    if var % 4 == 3: hit("hihat", t0 + 3.5, "O")
def ppph(bar):                                                              # パン・パン・パン（キックとスネアで）→ 4拍目はハットを開く
    t0 = bar * 4
    for o in (0, 1, 2): hit("kick", t0 + o, "X"); hit("snare", t0 + o, "X")
    hit("hihat", t0 + 3, "O"); hit("hihat", t0 + 3.5, "x")
def disco(bar):                                                             # 倍の速さ: キック4つ・裏でハットを開く
    t0 = bar * 4
    for q in range(4): hit("kick", t0 + q, "X" if q == 0 else "x"); hit("hihat", t0 + q + 0.5, "O"); hit("hihat", t0 + q, "o")
    for o in (1, 3): hit("snare", t0 + o, "X")
def fill(bar, kind):
    t0 = bar * 4
    for inst in ("snare", "kick", "hihat"):
        g = GRID.setdefault(inst, {})
        for k in range(int(t0 * 4) + 8, int(t0 * 4) + 16): g.pop(k, None)
    if kind == 1:
        for o, ins in ((2, "snare"), (2.5, "kick"), (2.75, "snare"), (3.25, "kick"), (3.5, "snare"), (3.75, "snare")): hit(ins, t0 + o, "X" if o in (2, 3.5) else "x")
    elif kind == 2:
        for o, ins in ((2.5, "snare"), (3, "kick"), (3.5, "snare")): hit(ins, t0 + o, "X")
    elif kind == 3:
        for o in (2, 2.5, 3, 3.25, 3.5, 3.75): hit("snare", t0 + o, "X" if o in (2, 3) else "x")
    elif kind == 4: hit("snare", t0 + 3.5, "X")
    elif kind == 5:
        for o in (2, 2.25, 2.5): hit("snare", t0 + o, "X")
        hit("kick", t0 + 2.5, "X")
    elif kind == 6:                                                          # 3連のような2拍（16分で 3・3・2）
        for o in (2, 2.75, 3.5): hit("snare", t0 + o, "X"); hit("kick", t0 + o, "x")

# ================= 伴奏 =================
# 開け: メロンソーダの「ぽん」と泡だけ（別のステム）。楽器はなし
# B0: いきなりBメロ。曲1の左手（9〜12）と鍵盤、3小節目からベース、5小節目からはねる16分（小さく）と右手、きらっと組の音
b = B0["B0"]
for i, src in enumerate(srcs(MID, 8)):
    bb = b + i; cp("L", "syn_lh", bb, src, vs=0.85); keys_pad(bb, vel=54 + i * 2, mark="<" if i % 2 == 0 else "")
    if i >= 2: cp("B", "bass", bb, src, vs=0.85)
    if i >= 4: bounce(bb, soft=True, var=i); cp("R", "syn_bg", bb, src, vs=0.65, lo=72)
    if i % 2 == 0: sparkle(bb, vel=58)
    fpad(bb, vel=42)
fill(b + 7, 6)
# 語り1: 早口の自己しょうかい。はねる16分、ベースは曲1の細かい弾き方（13〜20）、左手（5〜8）、右手は高い所だけまばら
b = B0["語り1"]
for i, src in enumerate(srcs(DENSE, 8)):
    bb = b + i; bounce(bb, var=i); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, srcs(SPARSE, 4)[i % 4], vs=0.9)
    if i % 2 == 1: cp("R", "syn_bg", bb, srcs(SPARSE, 4)[i % 4], vs=0.6, lo=74)
    if i in (3, 7): keys_stab(bb, vel=66, offs=(2.5, 3.0, 3.5))
crash(b); fill(b + 7, 1)
# サビ: 曲1の右手（13〜20・歌の下）・左手・ベース。3・3・2 のノリに曲1のハット。鍵盤ののばしと刻み、きらっと組の音
def chorus(name, heavy=False):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, LEN[name])):
        bb = b + i
        cp("R", "syn_bg", bb, src, vs=0.85); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); tresillo(bb); cpdrums(bb, src, keep=("hihat",))
        keys_pad(bb, vel=60 + (i % 4) * 2, mark="<" if i % 2 == 0 else "", oct_=12 if heavy else 0)
        keys_stab(bb, vel=64, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
        if i % 4 == 0: sparkle(bb, vel=60)
        if i % 8 >= 6: fpad(bb, vel=48)                                       # 借りてきた和音（ド・レ）の所は、パッドで空気を変える
        if heavy:
            kn = 28 + (chord(CH[bb])[2] - 4) % 12
            for o in (0, 1.5, 3): addv("hkick", [(bb * 4 + o, 0.9, kn, 108 if o == 0 else 96, "")])
    crash(b)
chorus("サビ1"); crash(B0["サビ1"] + 4); fill(B0["サビ1"] + 7, 2)
# 間奏: 曲1の右手を前に（17〜20）、曲1のドラム
b = B0["間奏"]
for i, src in enumerate(srcs(DENSE, 4, 4)):
    cp("R", "syn", b + i, src); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src); cpdrums(b + i, src)
    keys_stab(b + i, vel=66, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
crash(b); fill(b + 3, 4)
# A1: はじめの4小節は左手とハットだけ（小さく）→ はねる16分とベース（曲1の5〜8）→ 最後の4小節に右手
b = B0["A1"]
for i, src in enumerate(srcs(SPARSE, 12)):
    bb = b + i; cp("L", "syn_lh", bb, src, vs=0.85)
    if i < 4:
        for k in range(8): hit("hihat", bb * 4 + k * 0.5, "x" if k % 2 == 0 else "o")
        hit("kick", bb * 4, "x"); keys_pad(bb, vel=50, mark="")
    else:
        cp("B", "bass", bb, src, vs=0.9); bounce(bb, soft=i < 8, var=i)
        if i >= 8: cp("R", "syn_bg", bb, srcs(MID, 4)[i % 4], vs=0.65, lo=70)
fill(b + 3, 4); fill(b + 11, 5)
# 静か: ないしょの話。音程が落ちるパッドと左手（1〜4）、きらっと組の音。4小節目からベース
b = B0["静か"]
for i, src in enumerate(srcs(INTRO, 6)):
    bb = b + i; fpad(bb, vel=50); cp("L", "syn_lh", bb, src, vs=0.85)
    if i % 2 == 0: sparkle(bb, offs=(0.5, 2.0), vel=56)
    if i >= 3: cp("B", "bass", bb, srcs(SPARSE, 4)[i % 4], vs=0.8)
    if i == 5:
        for k in range(8): hit("hihat", bb * 4 + k * 0.5, "x")
fill(b + 5, 1)
# B1: ソウの鍵盤ののばし（じわっと）・左手・ベース（9〜12）。曲1のキックとスネア、5小節目からハット
b = B0["B1"]
for i, src in enumerate(srcs(MID, 8)):
    bb = b + i
    keys_pad(bb, vel=56 + i * 3, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src, vs=0.9)
    cpdrums(bb, src, keep=("kick", "snare") if i < 4 else ("kick", "snare", "hihat"))
    if i >= 4: cp("R", "syn_bg", bb, src, vs=0.7)
fill(b + 7, 3)
chorus("サビ2", heavy=True); crash(B0["サビ2"] + 8); fill(B0["サビ2"] + 7, 6); fill(B0["サビ2"] + 15, 1)
# フック: 歌なし。曲1の右手を前に、パン・パン・パンの合いの手（1・3・5・7小節目）とはねる16分
b = B0["フック"]
for i, src in enumerate(srcs(DENSE, 8)):
    bb = b + i; cp("R", "syn", bb, src); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src)
    if i % 2 == 0: ppph(bb)
    else: bounce(bb, var=i)
    keys_stab(bb, vel=70, offs=(0, 1, 2) if i % 2 == 0 else (0.75, 2.75))
crash(b); crash(b + 4); fill(b + 7, 3)
# 語り2: 問いかけ（1小節）と答え（1小節）。はねる16分、答えの小節は鍵盤の刻みで合いの手
b = B0["語り2"]
for i, src in enumerate(srcs(DENSE, 8)):
    bb = b + i; bounce(bb, var=i); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, srcs(MID, 4)[i % 4], vs=0.9)
    if i % 2 == 1: keys_stab(bb, vel=70, offs=(0.5, 1.0) if i < 6 else (0.5, 1.0, 1.5))
    if i >= 4: cp("R", "syn_bg", bb, src, vs=0.6, lo=74)
crash(b); fill(b + 7, 2)
# 立ち上げ: ドラムで上げる（上がる効果音は使わない）。スネアが4分→8分→16分、ベースは根音の8分、鍵盤がふくらむ。3小節目でカウント
b = B0["立ち上げ"]
for i in range(4):
    bb = b + i; t0 = bb * 4; keys_pad(bb, vel=58 + i * 6, mark="<")
    r, ct, bs = chord(CH[bb]); bn = 36 + bs - (12 if bs > 7 else 0)
    addv("bass", [(t0 + k * 0.5, 0.45, bn, 70 + i * 6 + (8 if k % 2 == 0 else 0), "'") for k in range(8)])
    for q in range(4): hit("kick", t0 + q, "X" if q == 0 else "x")
    sub = 1 if i < 2 else 0.5 if i < 3 else 0.25; s = 0.0
    if i == 3: s = 0.0
    while s < (4 if i < 3 else 3) - 1e-6: hit("snare", t0 + s, "X" if abs(s % 1) < 1e-6 else "x"); s += sub
crash(b)
chorus("サビ3"); crash(B0["サビ3"] + 4); fill(B0["サビ3"] + 7, 4)
# A（倍の速さ）: キック4つ・裏でハットを開く。ベースは曲1（13〜20）、左手、右手うすく
b = B0["A倍"]
for i, src in enumerate(srcs(DENSE, 8)):
    bb = b + i; disco(bb); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, srcs(MID, 4)[i % 4], vs=0.9)
    if i >= 2: cp("R", "syn_bg", bb, srcs(SPARSE, 4)[i % 4], vs=0.65, lo=72)
crash(b); fill(b + 3, 6); fill(b + 7, 3)
# ソロ: 曲1の右手を前に（歌の旋律はなぞらない）。3・3・2 と鍵盤の刻み
b = B0["ソロ"]
for i, src in enumerate(srcs(DENSE, 8)):
    bb = b + i; cp("R", "syn", bb, src); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); tresillo(bb); cpdrums(bb, src, keep=("hihat",))
    keys_stab(bb, vel=70, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
crash(b); crash(b + 4); fill(b + 7, 5)
# ラスサビ: 1音上げる。重いサビ（音程のあるキック）
chorus("ラスサビ", heavy=True); crash(B0["ラスサビ"] + 8); crash(B0["ラスサビ"] + 16); fill(B0["ラスサビ"] + 7, 1); fill(B0["ラスサビ"] + 15, 6); fill(B0["ラスサビ"] + 23, 3)
# 終わり: 全員で1打して止まる
b = B0["終わり"]; t0 = b * 4
keys_pad(b, vel=86, d=2.5, mark=">", oct_=12); addv("syn_lh", [(t0, 2.5, p, 92, ">") for p in (42, 49, 56, 61)]); addv("bass", [(t0, 2, 30, 104, ">")])
addv("hkick", [(t0, 0.9, 30, 112, "")]); hit("kick", t0, "X"); hit("snare", t0, "X"); crash(b)

# ================= 歌 =================
def dur(s): return {"T": 1 / 3, "TT": 2 / 3}.get(s) or float(s)
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, dur(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
B0V = [L("め/C#5/T ろ/D#5/T ん/E5/T の/D#5/1 あ/C#5/.5 わ/B4/.5 が/C#5/1 は/B4/.5 じ/G#4/.5 け/F#4/.5 た/G#4/.5 ら/B4/2"),
       L("み/C#5/T ど/D#5/T り/E5/T の/C#5/1 う/C#5/.5 み/B4/.5 に/A4/1 し/G#4/.5 ろ/B4/.5 い/C#5/.5 く/B4/.5 も/G#4/2"),
       L("R.5 ひ/F#4/.5 と/A4/.5 く/C#5/.5 ち/B4/1 の/A4/.5 め/G#4/.5 ば/F#4/1 R.5 ほ/B4/.5 ら/D#5/2"),
       L("あ/E5/.5 ま/C#5/.5 い/E5/1 わ/C#5/.5 た/B4/.5 し/A4/.5 の/G#4/.5 で/F#4/.5 き/G#4/.5 あ/A4/.5 が/B4/.5 り/E4/2")]
T1 = [L("す/G#4/.25 き/G#4/.25 な/G#4/.25 も/G#4/.25 の/B4/.5 は/G#4/.5 あ/E4/.25 ま/E4/.25 い/G#4/.5 も/B4/.5 の/C#5/.5 "
        "そ/C#5/.25 れ/C#5/.25 か/B4/.25 ら/A4/.25 ぶ/E4/.5 あ/E4/.25 つ/A4/.25 い/C#5/.5 レ/E5/.5 ア/C#5/.5 の/B4/.5 "
        "お/A4/.5 に/G#4/.5 く/F#4/1 R.5 に/C#5/.25 が/C#5/.25 い/B4/.5 お/A4/.25 さ/A4/.25 "
        "け/G#4/.5 も/F#4/.5 R.5 へ/D#4/.25 い/D#4/.25 き/F#4/.5 な/G#4/.5 か/C5/.5 お/D#5/.5 で/C#5/1.5 R2.5", 20),
      L("R1 ほ/E5/.5 ほ/E5/.5 え/C#5/.5 む/A4/.5 R1 だ/C#5/.5 け/B4/.5 で/A4/1 み/F#4/.5 ん/A4/.5 な/C#5/1 ま/C5/1 い/D#5/1 る/G#4/2", 12)]
CH1 = [L("R1 あ/B4/T ま/C#5/T く/E5/T て/E5/.5 か/C#5/.5 ら/B4/.5 い/C#5/.5 わ/B4/.5 た/C#5/.5 し/D#5/3"),
       L("R.5 め/G#4/.5 し/B4/.5 あ/D#5/.5 が/C#5/2 れ/E5/4"),
       L("ひ/A4/.5 と/A4/.5 く/C#5/.5 ち/B4/.5 R.5 と/A4/.5 け/F#4/.5 て/A4/.5 ふ/B4/.5 た/B4/.5 く/E5/.5 ち/E5/.5 R.5 ち/A4/.25 く/A4/.25 り/B4/1"),
       L("く/E5/.5 せ/D5/.5 に/C5/1 R.5 な/G4/.5 る/B4/.5 で/C5/.5 しょ/D5/4")]
A1V = [L("R.5 あ/B3/.5 さ/G#4/1 の/F#4/.5 で/E4/.5 ん/E4/.5 しゃ/E4/.5 で/F#4/.5 ゆ/G#4/.5 ず/B4/.5 る/G#4/.5 せ/F#4/.5 き/E4/1.5"),
       L("R.5 ま/C#4/.5 い/A4/1 ご/G#4/.5 の/E4/.5 こ/E4/.5 に/C#4/.5 は/D#4/.5 しゃ/F#4/.5 が/G#4/.5 ん/C5/.5 で/G#4/.5 わ/F#4/.25 ら/F#4/.25 う/G#4/1"),
       L("R1 だ/E4/.5 け/E4/.5 ど/G#4/1 R1 ず/B4/.5 る/B4/.5 い/C#5/1 ひ/B4/.5 と/G#4/.5 に/E4/.5 は/D#4/.5"),
       L("R.5 ま/C#4/.5 ゆ/A4/1 を/G#4/1 ひ/E4/.5 と/F#4/.5 つ/G#4/.5 あ/C5/.5 げ/D#5/.5 て/C5/.5 に/G#4/.5 ら/F#4/.5 む/G#4/1"),
       L("R.5 や/E4/.5 さ/G#4/.5 し/B4/.5 い/C#5/1 だ/B4/.5 け/G#4/.5 じゃ/E4/.5 た/F#4/.5 り/G#4/.5 な/B4/.5 い/G#4/.5 の/E4/1.5"),
       L("R.5 ひ/A3/.5 と/F#4/1 さ/E4/.5 じ/C#4/.5 か/E4/.5 ら/A4/.5 さ/G#4/.5 を/F#4/.5 ま/D#4/.5 ぜ/F#4/.25 て/G#4/.25 る/C5/.5 の/G#4/.5 R1")]
QUIET = [L("ほ/E4/.5 ん/E4/.5 と/C#5/1 は/B4/1 R.5 ね/A4/2.5 R3", 9),
         L("R.5 よ/G#4/.5 わ/B4/.5 い/D#5/1 と/C#5/.5 こ/B4/.5 も/G#4/.5 あ/E4/1 る/G#4/1 よ/C#5/2"),
         L("R.5 な/A4/.5 い/A4/.5 しょ/C#5/1 に/B4/1.5 し/A4/1 て/F#4/.5 ね/E4/1.5", 7)]
B1V = [L("R1 ゆ/E5/T び/C#5/T さ/A4/T き/G#4/1 ひ/A4/.5 と/B4/.5 つ/C#5/.5 で/B4/1.5 R2"),
       L("R1 ふ/E5/T り/C#5/T む/A4/T か/G#4/1 せ/A4/.5 て/B4/.5 あ/D#5/1 げ/C#5/1 る/B4/2"),
       L("R1 こ/F#5/T こ/E5/T ろ/C#5/T の/B4/1 ね/C#5/.5 つ/E5/.5 を/D#5/2 R2"),
       L("R1 あ/F#5/T げ/E5/T て/C#5/T い/B4/1 く/C#5/1 よ/E5/4")]
# サビ2・ラスサビ前半: 5小節＋5小節＋6小節の長い句
LONG = [L("R1 あ/B4/T ま/C#5/T く/E5/T て/E5/.5 か/C#5/.5 ら/B4/.5 い/C#5/.5 わ/B4/.5 た/C#5/.5 し/D#5/1 を/B4/1 R1"
          " R.5 め/G#4/.5 し/B4/.5 あ/D#5/.5 が/C#5/2 れ/E5/6 R2", 20),
        L("R1 ひ/E4/.5 と/F#4/.5 く/A4/1 ち/B4/1 R.5 と/C5/.5 け/B4/.5 て/G4/2.5 R1 ふ/D5/.5 た/D5/.5 く/E5/1 ち/D5/1"
          " R.5 ち/A4/.25 く/A4/.25 り/C#5/3 R4", 20),
        L("く/D#5/.5 せ/C#5/.5 に/B4/1 な/B4/.5 る/C#5/.5 で/D#5/.5 しょ/E5/.5 R1 も/E5/1 う/C#5/2"
          " も/C#5/1 ど/B4/1 れ/A4/2 な/A4/1 い/B4/3 R8", 24)]
ASK = [L("あ/E5/.5 ま/D#5/.5 い/C#5/.5 の/B4/.5 は/G#4/1 R1 R.5 メ/C#5/.5 ロ/B4/.5 ン/A4/1.5 R1"),
       L("か/E5/.5 ら/C#5/.5 い/B4/.5 の/A4/.5 は/F#4/1 R1 R.5 ま/D#5/.5 な/C5/.5 ざ/G#4/.5 し/F#4/1 R1"),
       L("す/E5/.5 き/D#5/.5 な/C#5/.5 の/B4/.5 は/G#4/1 R1 み/C#5/.5 ん/C#5/.5 な/B4/.5 の/A4/.5 え/C#5/.5 が/B4/.5 お/A4/1"),
       L("き/E5/.25 ら/E5/.25 い/C#5/.5 な/B4/.5 の/A4/.5 は/F#4/1 R1 う/D#5/.5 そ/C5/.5 と/G#4/.5 が/F#4/.5 ま/D#4/.5 ん/G#4/1 R.5")]
COUNT = [L("い/B4/.5 ち/B4/.5 に/B4/1 さ/B4/.5 ん/B4/.5 し/B4/1", 4)]
CH3 = [L("あ/B4/T ま/C#5/T く/E5/T て/C#5/1 か/B4/.5 ら/A4/.5 い/B4/1 R1 わ/B4/.5 た/C#5/.5 し/D#5/1 の/B4/2", 9),
       L("R.5 と/D#5/.5 り/C#5/1 こ/B4/2 R4"),
       L("に/A4/.5 げ/A4/.5 て/C#5/.5 も/B4/.5 む/A4/.5 だ/F#4/.5 よ/A4/1 も/B4/1 う/A4/.5 お/E4/.5 そ/F#4/.5 い/E4/1.5"),
       L("R.5 め/E5/.5 し/D5/.5 あ/C5/.5 が/B4/1 れ/D5/3 R1", 7)]
AX = [L("か/B3/.5 が/G#4/.5 み/G#4/.5 の/F#4/.5 ま/E4/.5 え/D#4/.5 で/E4/1 ま/B3/.5 つ/G#4/.5 げ/G#4/.5 を/F#4/.5 あ/E4/.5 げ/F#4/.5 て/G#4/1"),
      L("く/C#4/.5 ち/A4/.5 べ/A4/.5 に/G#4/.5 ひ/E4/.5 け/C#4/.5 ば/E4/1 ま/C5/.5 ほ/C5/.5 う/D#5/.5 が/C5/.5 か/G#4/.5 か/F#4/.5 る/G#4/1"),
      L("か/B3/.5 か/G#4/.5 と/G#4/.5 で/F#4/.5 な/E4/.5 ら/F#4/.5 す/G#4/1 こ/B4/.25 つ/B4/.25 こ/B4/.25 つ/B4/.25 リ/C#5/.5 ズ/B4/.5 ム/G#4/2"),
      L("ほ/C#4/.5 ら/A4/1 きょ/B4/.5 う/C#5/.5 も/B4/.5 R1 わ/G#4/.5 た/C5/.5 し/D#5/.5 の/C5/.5 ば/D#5/.5 ん/G#4/1.5")]
LAST3 = [L("メ/B4/.5 ロ/B4/.5 ン/B4/.5 の/B4/.5 あ/B4/1 わ/B4/.5 と/C#5/.5 レ/B4/.5 ア/B4/.5 の/B4/.5 ね/D#5/.5 つ/B4/2"),
         L("ど/B4/.5 ち/B4/.5 ら/B4/.5 も/B4/.5 ほ/B4/1 ん/B4/.5 と/C#5/.5 の/B4/.5 わ/B4/.5 た/B4/.5 し/C#5/.5 だ/E5/.5 よ/E5/1.5"),
         L("R1 あ/B4/T ま/C#5/T く/E5/T て/E5/1 か/C#5/.5 ら/B4/.5 い/A4/1 わ/B4/.5 た/E5/.5 し/E5/.5 を/E5/1.5"),
         L("R.5 め/G4/.5 し/C5/.5 あ/E5/.5 が/D5/1 れ/E5/4 R1")]
VOC = []
def place(name, lines, off=0.0, tr=0):
    t = B0[name] * BEATS + off
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((round(t, 6), k, N(p) + tr, d))
            t += d
    assert t <= (B0[name] + LEN[name]) * BEATS + 1e-6, (name, t)
    return t
place("B0", B0V); place("語り1", T1); place("サビ1", CH1); place("A1", A1V); place("静か", QUIET, -1); place("B1", B1V); place("サビ2", LONG)
place("語り2", ASK); place("立ち上げ", COUNT, 8); place("サビ3", CH3, -1); place("A倍", AX); place("ラスサビ", LONG + LAST3, tr=2)
VOC.sort()
for i in range(len(VOC) - 1): assert VOC[i][0] + VOC[i][3] <= VOC[i + 1][0] + 1e-6, ("歌が重なる", VOC[i], VOC[i + 1])
for s, k, q, d in VOC: assert N("A3") <= q <= N("F#5"), ("声の高さの外", k, nm(q), s)
# 和音とぶつかる歌の音を調べる（1拍以上のばす音が、和音の音・やさしいテンション以外ならとめる）
for s, k, q, d in VOC:
    if d < 1: continue
    bar = int((s + 1e-6) // 4); r, ct, bs = chord(CH[bar]); iv = (q - r) % 12
    ok = q % 12 in ct or iv in (2, 9) or (iv == 5 and 3 in [(t - r) % 12 for t in ct]) or (iv == 11 and 4 in [(t - r) % 12 for t in ct])
    assert ok, ("和音とぶつかる", bar, CH[bar], k, nm(q), d)
for s, k, q, d in VOC:                                                       # 8分以上の音: 半音ぶつかり・調の外の音を知らせる
    bar = int((s + 1e-6) // 4); r, ct, bs = chord(CH[bar]); iv = (q - r) % 12
    if d >= 0.5 and q % 12 not in ct and (iv == 1 or q % 12 not in key_of(bar) or (iv == 6 and 4 in [(t - r) % 12 for t in ct])):
        print("  ！ぶつかりの疑い", bar, CH[bar], k, nm(q), d)
END_BEAT = TOTAL * 4
def vocal_notes():
    out = []; t = 0.0
    for s, k, q, d in VOC:
        gap = s - t
        while gap > 1e-6: out.append(f"R:{fmt(min(gap, 16))}"); gap -= min(gap, 16)
        out.append(f"{nm(q)}:{fmt(d)}:{k}"); t = s + d
    gap = TOTAL * BEATS - t
    while gap > 1e-6: out.append(f"R:{fmt(min(gap, 16))}"); gap -= min(gap, 16)
    return " ".join(out)
# ================= パートにする =================
SP = [{"type": "plate", "mix": 0.22, "size": 2.6, "tone": -0.1, "predelay": 15, "lowcut": 350}]
PL_FX = [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5},
         {"type": "plate", "mix": 0.38, "size": 2.8, "tone": -0.2, "predelay": 25, "lowcut": 300}, {"type": "widen", "mix": 0.6}]
PD_FX = [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6},
         {"type": "plate", "mix": 0.45, "size": 3.6, "tone": -0.3, "predelay": 15, "lowcut": 200}, {"type": "widen", "mix": 0.75}]
SPEC = {"syn": ("シンセ（曲1の右手）", "kfbPulseGlide", "lead", 0.11, SP, 0),
        "syn_bg": ("シンセ（曲1の右手・歌の下）", "kfbPulseGlide", "lead", 0.07, SP, 0),
        "syn_lh": ("シンセ（曲1の左手）", "kfbPulseGlide", "lead", 0.09, SP, 0),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.08, SP, 0),
        "keys_st": ("ソウの鍵盤（刻み）", "kfbSawKeys", "lead", 0.07, SP, 0),
        "bass": ("ベース（曲1の弾き方）", "kfbTailBass", "bass", 0.26, [], 0),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.25, [], 0),
        "mbox": ("組の音: ぼやけたサインのプラック（きらっと）", "kfbHazySinePluck", "keys", 0.06, PL_FX, 0.42),
        "fpad": ("組の音: 音程が落ちるパッド", "kfbVelocityFallPad", "pad", 0.014, PD_FX, 0.5)}
CUT = END_BEAT
parts = []
for role, evs in ROLES.items():
    name, patch, inst, vol, fx, rv = SPEC[role]
    evs = [(s, min(d, CUT - s), p, v, mk) for s, d, p, v, mk in evs if s < CUT - 1e-6]
    voices = []
    for e in sorted(evs, key=lambda e: (e[0], -e[2])):
        s, d = e[0], e[1]; free = [i for i, vo in enumerate(voices) if vo[0] <= s + 1e-6]
        if free: i = min(free, key=lambda i: abs(voices[i][1][-1][2] - e[2])); voices[i][0] = s + d; voices[i][1].append(e)
        else: voices.append([s + d, [e]])
    for vi, (_, notes) in enumerate(voices):
        out = []; t = 0.0
        for s, d, p, v, mk in notes:
            gap = s - t
            while gap > 1e-6: out.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)
            out.append(f"{nm(p)}:{fmt(d)}{mk}%{int(max(30, min(120, v)))}"); t = s + d
        pan = (-0.12, 0.12, -0.24, 0.24, 0.0, -0.3, 0.3, -0.06, 0.06)[vi % 9] if len(voices) > 1 else 0
        if role == "syn_lh": pan -= 0.1
        if role in ("syn", "syn_bg"): pan += 0.06
        P = dict(role=f"{name}{vi + 1 if len(voices) > 1 else ''}", instrument=inst, patch=patch, notes=" ".join(out),
                 volume=vol, pan=round(pan, 2), reverb=rv, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst, g in GRID.items():
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst,
                      notes="g:" + "".join(g.get(k, ".") if k < CUT * 4 else "." for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="キュートキュートスパイシー（歌：重音テト・仮）", description="仮: える姉さんの曲 11（名前は歌詞に入れない）。甘くて辛い『わたしをめしあがれ』のアイドルっぽい曲。伴奏は旭さんの曲1の弾き方を写す（夜明けの窓口に似せた）",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False,
          chords=" ".join(CH[i] for i in range(TOTAL)), parts=parts, sections=[{"kind": k, "bars": l} for _, l, k in SC],
          vocals=[{"voice": "teto", "notes": vocal_notes(), "volume": 0.74, "pan": 0, "reverb": 0.18, "vibrato": 30, "vibratoRate": 5.3}], vocalLevel=0.62)
path = sys.argv[1]; json.dump(js, open(path, "w"), ensure_ascii=False, indent=1)
print(f"○ パート {len(parts)}・{TOTAL} 小節・歌 {len(VOC)} 音・約 {TOTAL * 4 * 60 / BPM:.0f} 秒")
json.dump([[s, k] for s, k, q, d in VOC], open(path + ".kana", "w"), ensure_ascii=False)

# ================= 調声（この曲用） =================
from vt3x_lib import teto_voice, vocal_polish, remark, sing_ends, backing
class _S:
    bpm = BPM; beats = BEATS; nb = TOTAL; scenes = [(n_, B0[n_], l_, k_) for n_, l_, k_ in SC]
    def sc(self, name): return list(range(B0[name], B0[name] + LEN[name]))
    def scene_of(self, b):
        for n_, b0, l_, k_ in self.scenes:
            if b0 <= b < b0 + l_: return n_, b - b0, l_, k_
        return SC[-1][0], 0, 1, SC[-1][2]
S = _S()
backing(path, 0.9)
teto_voice(path, "cute")
def tune(x):
    mk = ""; k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
    if x["scene"] in ("静か",): mk += "?"                                          # ないしょの話は、そっと
    elif k == "chorus" and x["head"]: mk += "!"
    elif x["scene"] in ("語り2", "立ち上げ") and x["head"]: mk += "!"                # 問いかけ・カウントは元気に
    if up and x["midi"] >= x["prev"] + 5 and x["scene"] not in ("語り1",): mk += "/"
    if L_ >= 1.0 and x["scene"] not in ("A1", "A倍", "語り1", "語り2", "立ち上げ"): mk += "~"
    return mk
remark(path, S, tune)
vocal_polish(path, S, {"verse": 8, "pre": 14, "chorus": 22, "bridge": 10, "intro": 0, "interlude": 0, "solo": 0, "outro": 8},
             scoop=0.3, slash=0.6, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
dyn = []
base = {"verse": -0.04, "pre": 0.02, "chorus": 0.12, "bridge": -0.18, "interlude": 0.0}
for n_, b0, l_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, l_, 2):
        st = (b0 + q) * BEATS; bs = base[k_] + (0.06 if n_ == "ラスサビ" else 0.03 if n_ == "サビ2" else 0)
        dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
js = json.load(open(path)); js["vocals"][0]["dynamics"] = dyn; js["vocals"][0]["debreath"] = 0.5
json.dump(js, open(path, "w"), ensure_ascii=False)
sing_ends(path, S, human=0.5)
