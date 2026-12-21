#!/usr/bin/env python3
# U17-29「サニー・フォーキャスト」（仮）（もとの曲名「晴れのち、あなた」・2026-12-21 カタカナに変更）— える姉さんの曲 13・応援ソング 2（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「順番にあと10曲…辞書と夜明けで別別に似た曲を5曲ずつ…中で姉さん応援ソングを4曲」→ 夜明けに似た曲の1曲め（応援ソング）
# 物語: わたしは、あなた専用の天気予報。けさの空はくもりがち、心も少しぐずつく。天気図は複雑で、高気圧も低気圧もうずまいている。
#   だけど雲の上はいつも晴れ。「あしたのあなたは晴れ、ところにより笑顔がふるでしょう」。わたしの予報ははずれたことがない。
#   がんばるあなたも、がんばらない日のあなたも好き。最後は「それでは、よい一日を」と予報のあいさつで終わる。
# 夜明けの窓口に似せる所: 伴奏の右手・左手・ベース・ドラムを曲1の弾き方で写す（song1_expr）・同じ音色の組（パルスの鍵盤・ソウの鍵盤・
#   しっぽのベース・音程のあるキック）・短調の VI–VII–i（嬰ヘ短調）・曲1の右手を前に出す間奏
# 夜明けと変える所: テンポ 128・はじめは伴奏なしで歌1句・ノリは2ステップ（はねる）・サビはイ長調寄りの別の和音（Dmaj9 E6 C#m7 F#m9…）・
#   調は上げない・最後は新しい旋律を1回だけ歌って、イ長調の和音で終わる。この曲の色は、エレピ（kfbProEP）の柔らかい和音
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1311 → 1312 --skeleton）を短くした: いきなり歌 → 静か → B → サビ（別の和音）→ ソロ → A（4小節の長い句）→
#   立ち上げ → サビ → 静か（1小節の句をたたみかける）→ ドロップ → 新しい場面 → 静か → ラスサビ → 新しい旋律を1回だけ
# 旋律の芯: サビの頭は小節のまん中から入る（R2 → 4つ上がる）。崩し: 同じ音の16分（ところにより）・1小節の短い句・いちばん高い F#5 は最後の「それでは」だけ
# 上がる音（キュイーン）は使わない。声: ウィスパー（1曲通して1種類）
# 使い方: python3 assets-src/ai-songs/_gen/u17_29_eru_hare.py 出力.json
import sys, json, random, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
from song1_expr import Song1, chord

BPM = 128; BEATS = 4
random.seed(1229)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)
KEY = [6, 8, 9, 11, 1, 2, 4]                                  # 嬰ヘ短調（イ長調と同じ音）

SC = [("歌い出し", 2, "intro"), ("静か", 8, "verse"), ("B", 10, "pre"), ("サビ1", 16, "chorus"), ("ソロ", 4, "solo"), ("A", 12, "verse"),
      ("立ち上げ", 4, "interlude"), ("サビ2", 16, "chorus"), ("静か2", 8, "bridge"), ("ドロップ", 12, "interlude"), ("新しい", 8, "pre"),
      ("静か3", 6, "bridge"), ("ラスサビ", 16, "chorus"), ("終わり", 8, "outro")]
LEN = dict((n, l) for n, l, _ in SC)
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 130, TOTAL
CH = {}
def setch(name, seq):
    for i in range(LEN[name]): CH[B0[name] + i] = seq[i % len(seq)]
P_C = ["Dmaj9", "E6", "C#m7", "F#m9", "Bm9", "E7sus4", "Amaj7", "C#7"]
P_Q = ["Dmaj7", "E6", "F#m9", "C#m7"]
setch("歌い出し", ["F#m9"]); setch("静か", P_Q); setch("B", ["Bm9", "C#m7", "Dmaj7", "E6", "Bm9", "C#m7", "Dmaj7", "E6", "C#7sus4", "C#7"])
setch("サビ1", P_C); setch("ソロ", ["F#m9", "Dmaj7", "E6", "C#m7"]); setch("A", ["F#m9", "F#m9/E", "Dmaj7", "C#7sus4"])
setch("立ち上げ", ["Bm9", "C#m7", "Dmaj7", "E6"]); setch("サビ2", P_C); setch("静か2", ["Dmaj7", "Dmaj7", "C#m7", "C#m7", "Bm9", "Bm9", "E6", "E6"])
setch("ドロップ", ["F#m9", "Dmaj7", "E6", "C#m7"]); setch("新しい", ["Amaj7", "E/G#", "F#m9", "C#m7", "Dmaj7", "A/C#", "Bm9", "E7sus4"])
setch("静か3", ["Dmaj7", "E6", "C#m7", "F#m9", "Bm9", "C#7sus4"]); setch("ラスサビ", P_C)
setch("終わり", ["Dmaj7", "E6", "F#m9", "F#m9/E", "Dmaj7", "E6", "Aadd9", "Aadd9"])

S1 = Song1()
ROLES = {}
def addv(role, evs): ROLES.setdefault(role, []).extend(evs)
GRID = {}
def hit(inst, beat, ch="x"):
    k = int(round(beat * 4)); g = GRID.setdefault(inst, {})
    if g.get(k) != "X" or ch == "X": g[k] = ch
def crash(bar): hit("crash", bar * 4, "X")
def cp(part, role, bar, src, vs=1.0, va=0, lo=None, hi=None):
    evs = S1.part(part, src, CH[bar], KEY, bar * 4, vel_scale=vs, vel_add=va, lo=lo, hi=hi)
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
def ep(bar, rhythm=((0, 1.5), (1.5, 1), (2.5, 1.5)), vel=60):                 # この曲の色: エレピの柔らかい和音（2拍目の裏で押す）
    r, ct, bs = chord(CH[bar]); ps = sorted({57 + ((t - 57) % 12) for t in ct})[:4]
    for k, (o, d) in enumerate(rhythm): addv("ep", [(bar * 4 + o, d * 0.95, p, vel + (6 if k == 0 else -4 if k == 1 else 0), ">" if d >= 1.5 else "") for p in ps])
# ---- ノリ ----
def twostep(bar, var=0, soft=False):                                         # 2ステップ: キックは1拍めと3拍めの前の裏、スネアは2・4、ハットは裏を強く
    t0 = bar * 4
    hit("kick", t0, "X"); hit("kick", t0 + (2.5 if var % 2 == 0 else 2.75), "x")
    if var % 4 == 3: hit("kick", t0 + 3.75, "x")
    for o in (1, 3): hit("snare", t0 + o, "x" if soft else "X")
    for k in range(8): hit("hihat", t0 + k * 0.5, ("X" if k % 2 else "o") if not soft else ("x" if k % 2 else "o"))
    if var % 2: hit("hihat", t0 + 1.75, "o"); hit("hihat", t0 + 3.25, "o")
def bounce(bar, var=0):                                                     # はねる16分（静かな場面・A）
    t0 = bar * 4
    for o in (0, 0.75) if var % 2 == 0 else (0, 2.5): hit("kick", t0 + o, "x")
    hit("snare", t0 + 3, "x"); hit("snare", t0 + 2.75, "o") if var % 2 else None
    for k in range(16):
        if k % 2 == 0 or k % 4 == 3: hit("hihat", t0 + k * 0.25, "x" if k % 4 == 0 else "o")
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
    elif kind == 5:                                                          # 裏から3つ（2ステップの足どり）
        for o in (2.75, 3.25, 3.75): hit("snare", t0 + o, "X")

# ================= 伴奏 =================
# 歌い出し: 伴奏なし（歌だけで1句）
# 静か: 曲くもりがち。エレピと曲1の左手（5〜8）、はねる16分を小さく（3小節目から）、ベースは5小節目から
b = B0["静か"]
for i, src in enumerate(srcs(SPARSE, 8)):
    bb = b + i; ep(bb, vel=56 + (i % 4) * 2); cp("L", "syn_lh", bb, src, vs=0.8)
    if i >= 2: bounce(bb, i)
    if i >= 4: cp("B", "bass", bb, src, vs=0.85)
crash(b); fill(b + 7, 5)
# B: 天気図。ソウの鍵盤ののばし、曲1の左手とベース（9〜12）、2ステップを小さく。最後の2小節（C#7sus4 C#7）は右手がまばらに入る
b = B0["B"]
for i, src in enumerate(srcs(MID, 10)):
    bb = b + i; keys_pad(bb, vel=54 + i * 2, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src, vs=0.9)
    twostep(bb, i, soft=True)
    if i >= 6: cp("R", "syn_bg", bb, src, vs=0.65, lo=72)
fill(b + 9, 3)
# サビ: 曲1の右手（13〜20・歌の下）・左手・ベース・ドラム（曲1）＋2ステップのハット。鍵盤ののばしと刻み
def chorus(name, heavy=False):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, LEN[name])):
        bb = b + i
        cp("R", "syn_bg", bb, src, vs=0.85); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); cpdrums(bb, src); twostep(bb, i)
        keys_pad(bb, vel=60 + (i % 4) * 2, mark="<" if i % 2 == 0 else "", oct_=12 if heavy else 0)
        keys_stab(bb, vel=64, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
        if heavy:
            kn = 28 + (chord(CH[bb])[2] - 4) % 12
            for o in (0, 2.5): addv("hkick", [(bb * 4 + o, 0.9, kn, 108 if o == 0 else 96, "")])
    crash(b); crash(b + 8)
chorus("サビ1"); fill(B0["サビ1"] + 7, 2); fill(B0["サビ1"] + 15, 1)
# ソロ: 曲1の右手を前に（13〜16）
b = B0["ソロ"]
for i, src in enumerate(srcs(DENSE, 4)):
    cp("R", "syn", b + i, src); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src); cpdrums(b + i, src)
    keys_stab(b + i, vel=68, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
crash(b); fill(b + 3, 4)
# A: 4小節の長い句。夕焼け。エレピと曲1の左手（21〜24）、はねる16分、ベースはのばす → 5小節目から曲1の弾き方
b = B0["A"]
for i, src in enumerate(srcs(END, 12)):
    bb = b + i; ep(bb, ((0, 2), (2.5, 1.5)), 58); cp("L", "syn_lh", bb, src, vs=0.85); bounce(bb, i)
    if i < 4:
        r, ct, bs = chord(CH[bb]); bn = 36 + bs - (12 if bs > 7 else 0); addv("bass", [(bb * 4, 3.5, bn, 66, "<")])
    else: cp("B", "bass", bb, srcs(SPARSE, 4)[i % 4], vs=0.9)
    if i >= 8: cp("R", "syn_bg", bb, srcs(INTRO, 4)[i % 4], vs=0.6, lo=72)
fill(b + 11, 1)
# 立ち上げ: ドラムで上げる（上がる効果音なし）。スネア4分→8分→16分、ベースの8分、鍵盤がふくらむ
b = B0["立ち上げ"]
for i in range(4):
    bb = b + i; t0 = bb * 4; keys_pad(bb, vel=58 + i * 6, mark="<")
    r, ct, bs = chord(CH[bb]); bn = 36 + bs - (12 if bs > 7 else 0)
    addv("bass", [(t0 + k * 0.5, 0.45, bn, 70 + i * 6 + (8 if k % 2 == 0 else 0), "'") for k in range(8)])
    for q in range(4): hit("kick", t0 + q, "X" if q == 0 else "x")
    sub = 1 if i < 2 else 0.5 if i < 3 else 0.25; s = 0.0
    while s < (4 if i < 3 else 3) - 1e-6: hit("snare", t0 + s, "X" if abs(s % 1) < 1e-6 else "x"); s += sub
crash(b)
chorus("サビ2", heavy=True); fill(B0["サビ2"] + 7, 5); fill(B0["サビ2"] + 15, 3)
# 静か2: 1小節の短い句。エレピだけ → 3小節目から曲1の左手（1〜4）、5小節目からキックが4分で小さく
b = B0["静か2"]
for i, src in enumerate(srcs(INTRO, 8)):
    bb = b + i; ep(bb, ((0, 4),) if i % 2 == 0 else ((0, 1.5), (1.5, 2.5)), 56)
    if i >= 2: cp("L", "syn_lh", bb, src, vs=0.8)
    if i >= 4:
        for q in range(4): hit("kick", bb * 4 + q, "x")
    if i >= 6: cp("B", "bass", bb, srcs(SPARSE, 4)[i % 4], vs=0.8)
fill(b + 7, 1)
# ドロップ: 曲1の右手を前に（13〜20）、2ステップ、鍵盤の刻み
b = B0["ドロップ"]
for i, src in enumerate(srcs(DENSE, 12)):
    bb = b + i; cp("R", "syn", bb, src); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); twostep(bb, i); cpdrums(bb, src, keep=("hihat",))
    keys_stab(bb, vel=70, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
crash(b); crash(b + 4); crash(b + 8); fill(b + 11, 2)
# 新しい場面: イ長調の明るさ（ベースが A G# F# と下りる）。エレピの和音と曲1の左手・ベース（9〜12）、2ステップ
b = B0["新しい"]
for i, src in enumerate(srcs(MID, 8)):
    bb = b + i; ep(bb, vel=62); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); twostep(bb, i, soft=i < 4)
    if i >= 4: keys_pad(bb, vel=56 + i * 2, mark="<")
crash(b); fill(b + 7, 4)
# 静か3: 楽器をへらす（エレピと左手だけ。最後の2小節でベース）
b = B0["静か3"]
for i, src in enumerate(srcs(END, 6)):
    bb = b + i; ep(bb, ((0, 4),), 54); cp("L", "syn_lh", bb, src, vs=0.8)
    if i >= 4: cp("B", "bass", bb, srcs(SPARSE, 4)[i % 4], vs=0.8)
fill(b + 5, 1)
chorus("ラスサビ", heavy=True); fill(B0["ラスサビ"] + 7, 2); fill(B0["ラスサビ"] + 15, 5)
# 終わり: 新しい旋律を1回だけ（3小節）。そのあと曲1の終わり（21〜24）でしずかにほどけ、イ長調の和音をのばして終わる
b = B0["終わり"]
for i, src in enumerate(srcs(END, 8)):
    bb = b + i
    if i < 6:
        cp("L", "syn_lh", bb, src, vs=0.9 - i * 0.06); ep(bb, ((0, 4),), 58 - i * 2)
        if i < 4: cp("R", "syn_bg", bb, src, vs=0.7 - i * 0.08, lo=70); cp("B", "bass", bb, src, vs=0.85)
        if i < 3: bounce(bb, i)
addv("keys", [((b + 6) * 4, 7.5, p, 62, ">") for p in (57, 61, 64, 68, 71)]); addv("bass", [((b + 6) * 4, 7.5, 33, 70, ">")]); addv("ep", [((b + 6) * 4, 7.5, p, 58, ">") for p in (64, 69, 73)])

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
OPEN = [L("R.5 あ/C#5/.5 し/C#5/.5 た/E5/.5 の/C#5/.5 よ/B4/.5 ほ/A4/.5 う/B4/.5 を/C#5/.5 つ/B4/.5 た/A4/.5 え/F#4/.5 ま/G#4/.5 す/A4/1 R.5")]
QUIET = [L("R.5 け/A3/.5 さ/F#4/1 の/E4/.5 そ/D4/.5 ら/E4/.5 は/F#4/.5 く/E4/.5 も/G#4/.5 り/B4/.5 が/A4/.5 ち/G#4/2"),
         L("R.5 あ/C#4/.5 な/A4/1 た/G#4/.5 の/F#4/.5 こ/E4/.25 こ/E4/.25 ろ/F#4/.25 も/A4/.25 す/G#4/.5 こ/E4/.5 し/E4/.5 ぐ/C#4/.5 ず/E4/.5 つ/G#4/.5 く/G#4/1"),
         L("R.5 か/A3/.5 さ/F#4/1 を/E4/.5 わ/D4/.5 す/E4/.5 れ/F#4/.5 た/A4/.5 ひ/G#4/.5 も/E4/.5 あ/E4/.5 る/G#4/.5 よ/B4/.5 ね/C#5/1"),
         L("R.5 ぬ/C#4/.5 れ/A4/1 た/G#4/.5 か/F#4/.5 た/E4/.5 を/F#4/.5 ふ/G#4/.5 い/E4/.5 て/E4/.5 あ/C#4/.5 げ/E4/.5 る/G#4/1.5")]
BV = [L("て/B4/.5 ん/B4/.5 き/D5/.5 ず/C#5/.5 は/B4/1 R1 ふ/G#4/.5 く/G#4/.5 ざ/B4/.5 つ/A4/.5 で/G#4/2"),
      L("こ/A4/.5 う/A4/.5 き/C#5/.5 あ/B4/.5 つ/A4/.5 も/F#4/1 R.5 て/G#4/.5 い/G#4/.5 き/B4/.5 あ/A4/.5 つ/G#4/.5 も/E4/1 R.5"),
      L("あ/D5/.5 な/D5/.5 た/C#5/.5 の/B4/.5 な/A4/.5 か/B4/.5 で/F#4/1 う/E4/.5 ず/G#4/.5 ま/B4/.5 い/C#5/.5 て/B4/.5 る/G#4/1.5"),
      L("だ/A4/.5 け/A4/.5 ど/F#4/1 ちゃ/A4/.5 ん/B4/.5 と/C#5/1 わ/B4/.5 か/C#5/.5 る/E5/1 よ/E5/2"),
      L("く/F#4/.5 も/G#4/.5 の/B4/1 う/C#5/.5 え/B4/.5 は/F#4/1 い/G#4/.5 つ/G#4/.5 も/B4/.5 は/G#4/.5 れ/G#4/2")]
def chorus_lines(c2, c3, c4k, c5, c6, c6k):
    return [L("R2 あ/F#4/.5 し/A4/.5 た/C#5/.5 の/E5/.5 あ/E5/.5 な/D5/.5 た/C#5/.5 は/B4/.5 は/B4/.5 れ/C#5/1.5"), c2, c3,
            L(f"R2 {c4k}/C#5/.5 く/E5/.5 で/C#5/.5 しょ/B4/.5 う/G#4/1 {c4k}/G#4/.5 く/B4/.5 で/C#5/.5 しょ/B4/.5 う/G#4/1"), c5, c6,
            L("R2 あ/D5/.5 さ/D5/.5 い/C#5/.5 ち/B4/.5 ば/A4/.5 ん/B4/.5 の/D5/1 ひ/E5/.5 か/D5/.5 り/B4/.5 は/A4/.5"),
            L("R2 あ/C#5/.5 な/E5/.5 た/C#5/.5 に/B4/.5 い/G#4/.5 ち/G#4/.5 ば/B4/.5 ん/B4/.5 に/C#5/.5 と/B4/.5 ど/G#4/.5 く/G#4/.5")]
TOKORO = "R2 と/E5/.25 こ/E5/.25 ろ/C#5/.25 に/B4/.25 よ/C#5/.5 り/E5/.5 "
CH1 = chorus_lines(L(TOKORO + "え/E5/.5 が/C#5/.5 お/A4/.5 が/G#4/.5 ふ/A4/.25 る/A4/.25 で/C#5/.5 しょ/B4/.5 う/A4/.5"),
                   L("R2 か/D5/.5 ぜ/D5/.5 は/C#5/.5 せ/B4/.5 な/A4/.5 か/B4/.5 を/E5/1 お/D5/.5 す/C#5/.5 む/B4/.25 き/A4/.25 に/B4/.5"), "ふ",
                   L("R2 な/F#4/.5 み/A4/.5 だ/C#5/.5 の/E5/.5 あ/E5/.5 め/D5/.5 は/C#5/.5 よ/B4/.5 る/B4/.25 の/B4/.25 う/C#5/.5 ち/B4/.5 に/G#4/.5"),
                   L("R2 や/E5/.5 む/E5/.5 で/C#5/.5 しょ/B4/.5 う/A4/1 や/C#5/.5 む/C#5/.5 で/B4/.5 しょ/G#4/.5 う/A4/1"), "や")
CH2 = chorus_lines(L(TOKORO + "に/E5/.5 じ/C#5/.5 が/A4/1 で/A4/.25 る/A4/.25 で/C#5/.5 しょ/B4/.5 う/A4/.5"),
                   L("R2 つ/D5/.5 ま/D5/.5 ず/C#5/.5 い/B4/.5 た/A4/.5 ば/B4/.5 しょ/E5/1 に/D5/.5 は/C#5/.5 な/B4/.25 が/A4/.25 さ/B4/.25 く/B4/.25"), "さ",
                   L("R2 こ/F#4/.5 こ/A4/.5 ろ/C#5/.5 の/E5/.5 き/E5/.25 お/E5/.25 ん/D5/.25 は/C#5/.25 じょ/B4/.5 う/B4/.5 しょ/C#5/.5 う/B4/.5 ちゅ/A4/.5 う/G#4/.5"),
                   L("R2 あ/E5/.5 が/E5/.5 る/C#5/.5 で/B4/.5 しょ/A4/.5 う/A4/.5 あ/C#5/.5 が/C#5/.5 る/B4/.5 で/A4/.5 しょ/G#4/.5 う/A4/.5"), "さ")
LASTC = chorus_lines(CH1[1], CH1[2], "ふ",
                     L("R2 つ/F#4/.5 ぎ/A4/.5 の/C#5/.5 ひ/E5/.5 も/E5/1 そ/D5/.5 の/C#5/.5 つ/B4/.5 ぎ/C#5/.5 も/G#4/1"),
                     L("R2 は/E5/.5 れ/E5/.5 る/C#5/.5 で/B4/.5 しょ/A4/.5 う/A4/.5 は/C#5/.5 れ/C#5/.5 る/B4/.5 で/A4/.5 しょ/G#4/.5 う/A4/.5"), "ふ")
AV = [L("ゆ/C#5/1 う/B4/.5 や/A4/.5 け/G#4/1 の/A4/1 い/C#5/1 ろ/B4/1 が/A4/2 な/F#4/.5 が/A4/.5 く/C#5/1 の/B4/1 び/A4/1 て/G#4/4", 16),
      L("か/C#5/.5 え/E5/.5 り/E5/1 み/C#5/1 ち/B4/1 の/A4/2 か/B4/.5 げ/A4/.5 を/F#4/1 つ/F#4/1 な/A4/1 ぐ/C#5/2 R4", 16),
      L("ひ/A4/.5 と/A4/.5 り/C#5/1 じゃ/B4/1 な/A4/1 い/G#4/1 と/A4/1 お/B4/1 し/C#5/1 え/E5/2 て/D5/1 る/C#5/1 R4", 16)]
Q2 = [L("す/A4/.5 こ/A4/.5 し/F#4/.5 つ/A4/.5 か/C#5/.5 れ/B4/.5 た/A4/1", 4), L("ね/A4/.5 む/A4/.5 れ/F#4/.5 な/A4/.5 い/C#5/.5 よ/E5/.5 る/C#5/1", 4),
      L("そ/G#4/.5 れ/G#4/.5 な/E4/.5 ら/G#4/.5 き/B4/.5 い/C#5/.5 て/G#4/1", 4), L("わ/G#4/.5 た/G#4/.5 し/E4/.5 の/G#4/.5 よ/B4/.5 ほ/C#5/.5 う/E5/1", 4),
      L("は/F#4/.5 ず/F#4/.5 れ/D4/.5 た/F#4/.5 こ/A4/.5 と/B4/.5 は/C#5/1", 4), L("い/F#4/.5 ち/F#4/.5 ど/D4/.5 も/F#4/.5 な/A4/.5 い/B4/.5 の/D5/1", 4),
      L("う/E4/.5 そ/G#4/.5 じゃ/B4/.5 な/C#5/.5 い/B4/.5 よ/G#4/1.5", 4), L("R1 ほ/B4/.5 ん/C#5/.5 と/E5/.5 だ/C#5/.5 よ/B4/1", 4)]
NEW = [L("が/C#5/.5 ん/C#5/.5 ば/E5/.5 る/C#5/.5 あ/B4/.5 な/A4/.5 た/B4/.5 が/C#5/.5 す/B4/1 き/G#4/.5 だ/E4/.5 よ/G#4/2"),
       L("が/A4/.5 ん/A4/.5 ば/C#5/.5 ら/B4/.5 な/A4/.5 い/F#4/.5 ひ/G#4/.5 も/A4/.5 す/G#4/1 き/E4/.5 だ/G#4/.5 よ/B4/2"),
       L("ど/A4/.5 ん/A4/.5 な/F#4/.5 そ/A4/.5 ら/C#5/.5 で/D5/.5 も/E5/1 つ/E5/.5 い/C#5/.5 て/A4/.5 い/C#5/.5 く/E5/2"),
       L("あ/D5/.5 な/C#5/.5 た/B4/.5 の/A4/.5 そ/B4/.5 ら/C#5/.5 の/D5/1 し/E5/.5 た/D5/.5 に/B4/1 い/A4/1 る/B4/1")]
Q3 = [L("R2 あ/F#4/.5 め/A4/.5 の/C#5/.5 ひ/B4/.5 も/G#4/4"), L("R2 く/E4/.5 も/G#4/.5 り/B4/.5 の/E5/.5 ひ/C#5/1 も/C#5/3"),
      L("R2 あ/D5/.5 な/C#5/.5 た/B4/.5 の/A4/.5 ひ/B4/1 だ/C#5/1 よ/F#4/2")]
BYE = [L("R1 そ/F#5/1 れ/E5/.5 で/D5/.5 は/C#5/1 よ/B4/1 い/C#5/1 い/E5/1 ち/C#5/1 に/A4/1 ち/C#5/1 を/A4/2", 12)]
VOC = []
def place(name, lines, off=0.0):
    t = B0[name] * BEATS + off
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((round(t, 6), k, N(p), d))
            t += d
    assert t <= (B0[name] + LEN[name]) * BEATS + 1e-6, (name, t)
place("歌い出し", OPEN); place("静か", QUIET); place("B", BV); place("サビ1", CH1); place("A", AV); place("サビ2", CH2); place("静か2", Q2)
place("新しい", NEW); place("静か3", Q3); place("ラスサビ", LASTC); place("終わり", BYE)
VOC.sort()
for i in range(len(VOC) - 1): assert VOC[i][0] + VOC[i][3] <= VOC[i + 1][0] + 1e-6, ("歌が重なる", VOC[i], VOC[i + 1])
for s, k, q, d in VOC: assert N("A3") <= q <= N("F#5"), ("声の高さの外", k, nm(q), s)
for s, k, q, d in VOC:
    bar = int((s + 1e-6) // 4); r, ct, bs = chord(CH[bar]); iv = (q - r) % 12
    if d >= 1:
        ok = q % 12 in ct or iv in (2, 9) or (iv == 5 and 3 in [(t - r) % 12 for t in ct]) or (iv == 11 and 4 in [(t - r) % 12 for t in ct])
        assert ok, ("和音とぶつかる", bar, CH[bar], k, nm(q), d)
    if d >= 0.5 and q % 12 not in ct and (iv == 1 or q % 12 not in KEY): print("  ！ぶつかりの疑い", bar, CH[bar], k, nm(q), d)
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
EPFX = [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.6}, {"type": "plate", "mix": 0.24, "size": 2.4, "tone": -0.2, "predelay": 20, "lowcut": 300}, {"type": "widen", "mix": 0.4}]
SPEC = {"syn": ("シンセ（曲1の右手）", "kfbPulseGlide", "lead", 0.11, SP, 0),
        "syn_bg": ("シンセ（曲1の右手・歌の下）", "kfbPulseGlide", "lead", 0.07, SP, 0),
        "syn_lh": ("シンセ（曲1の左手）", "kfbPulseGlide", "lead", 0.09, SP, 0),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.08, SP, 0),
        "keys_st": ("ソウの鍵盤（刻み）", "kfbSawKeys", "lead", 0.07, SP, 0),
        "bass": ("ベース（曲1の弾き方）", "kfbTailBass", "bass", 0.26, [], 0),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.25, [], 0),
        "ep": ("エレピ（この曲の色）", "kfbProEP", "keys", 0.1, EPFX, 0.3)}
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
        if role == "ep": pan = (-0.2, 0.2, -0.08, 0.08)[vi % 4]
        P = dict(role=f"{name}{vi + 1 if len(voices) > 1 else ''}", instrument=inst, patch=patch, notes=" ".join(out),
                 volume=vol, pan=round(pan, 2), reverb=rv, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst, g in GRID.items():
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst,
                      notes="g:" + "".join(g.get(k, ".") if k < CUT * 4 else "." for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="サニー・フォーキャスト（歌：重音テト・仮）", description="仮: える姉さんの曲 13・応援ソング 2（名前は歌詞に入れない）。あなた専用の天気予報が『あしたのあなたは晴れ』と告げる歌。伴奏は旭さんの曲1の弾き方を写す（夜明けの窓口に似せた）",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False, swing16=0.12,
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
teto_voice(path, "whisper")
def tune(x):
    mk = ""; k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
    if x["scene"] in ("静か", "静か2", "静か3", "歌い出し"): mk += "?"
    elif k == "chorus" and x["head"]: mk += "!"
    if up and x["midi"] >= x["prev"] + 5: mk += "/"
    if L_ >= 1.0 and x["scene"] not in ("静か2",): mk += "~"
    return mk
remark(path, S, tune)
vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 20, "bridge": 8, "intro": 6, "interlude": 0, "solo": 0, "outro": 10},
             scoop=0.3, slash=0.6, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
dyn = []
base = {"intro": -0.12, "verse": -0.08, "pre": 0.02, "chorus": 0.12, "bridge": -0.18, "outro": 0.0}
for n_, b0, l_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, l_, 2):
        st = (b0 + q) * BEATS; bs = base[k_] + (0.06 if n_ == "ラスサビ" else 0.03 if n_ == "サビ2" else 0)
        dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
js = json.load(open(path)); js["vocals"][0]["dynamics"] = dyn; js["vocals"][0]["debreath"] = 0.5
json.dump(js, open(path, "w"), ensure_ascii=False)
sing_ends(path, S, human=0.5)
