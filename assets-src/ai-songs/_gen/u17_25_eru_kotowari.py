#!/usr/bin/env python3
# U17-25「断りかたの教科書」（仮）— える姉さんの曲 9（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-20）
# 人間「次作ろう」→（歌詞と曲を決める表）→「良い」
# 物語: 何でも「はい よろこんで」の姉さん。資料の整理、会議の準備、となりの仕事も引き受けて、鞄は石でいっぱい。ひとつ受けとるたびに自分のひとかけらが減る。
#   夜中、手がふるえて言葉がひとつ浮かぶ。鏡の前で小さな声で練習「いいえ」。朝、目を見て「いいえ、それはできません。でも代わりにこれなら」。
#   世界は続いていた。いいえもやさしさ、はいもやさしさ。今日は早く帰ろう。（夜明けの窓口の「断らないよ」の、その先の話。言葉も旋律も別に書く）
# 表現: 夜明けの窓口・既読の三秒前と同じ細かさ。伴奏の右手・左手・ベース・ドラムは tools/composer/song1_expr.py で曲1の弾き方を1音ずつ写す。
# 146・ホ短調 → サビ4からト長調の明るさ。149小節（約4分5秒）。形の骨組みはくじ（tools/vt3/form_dice.py 種151 --skeleton）から、長い所を短くした。
# 始まり＝和音を1回だけ鳴らして、すぐ歌（くじ）。終わり＝フックをくり返しながら消えていく（くじの「テンポを落とす」は白紙の日曜日と同じなので引き直した）。
# ノリ: 2ビート（ドッタン・ドッタン、前のめり）・ブレイクビート（静かな場面）。語り・ドロップは曲1のドラムの型も写す
# 旋律の芯（くじ）: 3つ上がって、4つめで半音下がる（E F# G F#）。崩し: 旋律は1つの音に居すわって下の和音だけ動く（語りの「ない」）・和音の外の音をのばしてから解く・わざと1小節休む（止まる）
# この曲だけのもの: 鏡の場面だけ、声が左右に2重になる（鏡に映る自分）。最後のサビだけト長調の明るさ。上がる音（キュイーン）は使わない
# 声: クリア（1曲通して1種類）
# 使い方: python3 assets-src/ai-songs/_gen/u17_25_eru_kotowari.py 出力.json
import sys, json, random, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
from song1_expr import Song1, chord

BPM = 146; BEATS = 4
random.seed(1225)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)
KEY_M = [4, 6, 7, 9, 11, 0, 2]                                # ホ短調
KEY_G = [7, 9, 11, 0, 2, 4, 6]                                # ト長調（同じ音。和音の重心だけ G へ）

SC = [("始まり", 1, "intro"), ("はい", 6, "verse"), ("ドロップ1", 8, "interlude"), ("語り", 12, "verse"), ("B", 9, "pre"), ("ソロ", 8, "solo"),
      ("サビ1", 8, "chorus"), ("ドロップ2", 4, "interlude"), ("夜中", 6, "bridge"), ("サビ2", 12, "chorus"), ("鏡", 12, "bridge"), ("朝", 8, "verse"),
      ("A", 8, "verse"), ("サビ3", 8, "chorus"), ("止まる", 1, "interlude"), ("静けさ", 8, "bridge"), ("サビ4", 8, "chorus"), ("立ち上げ", 8, "solo"),
      ("フック", 8, "interlude"), ("帰り道", 6, "outro")]
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 149
CH = {}
def setch(name, seq):
    for i in range(dict((n, l) for n, l, _ in SC)[name]): CH[B0[name] + i] = seq[i % len(seq)]
P_D = ["Em9", "C#m7b5", "Cmaj7", "B7sus4"]; P_C = ["Cmaj7", "D6", "Bm7", "Em9"]; P_G = ["G", "D/F#", "Em7", "Cmaj7"]
setch("始まり", ["Em9"]); setch("はい", ["Cmaj7", "D6", "Bm7", "Em9", "Cmaj7", "B7sus4"]); setch("ドロップ1", P_D); setch("語り", ["Em9", "D6", "Cmaj7", "B7sus4"])
setch("B", ["Am9", "Bm7", "Cmaj7"]); setch("ソロ", P_D[:3] + ["B7sus4"] + P_D[:3] + ["B7"]); setch("サビ1", P_C); setch("ドロップ2", P_D)
setch("夜中", ["Am9", "Am9", "Cmaj7", "Cmaj7", "B7sus4", "B7"]); setch("サビ2", ["Am9", "D6", "Gmaj7", "B7"])
setch("鏡", ["Em9", "Em9", "Cmaj7", "Cmaj7", "Am9", "Am9", "Cmaj7", "B7sus4", "Em9", "Cmaj7", "Cmaj7", "B7"]); setch("朝", ["Em9", "D6", "Cmaj7", "B7sus4"])
setch("A", P_D); setch("サビ3", ["Cmaj7", "D6", "Bm7", "Em9", "Cmaj7", "D6", "G", "G"]); setch("止まる", ["D6"])
setch("静けさ", ["Cmaj7", "Cmaj7", "G/B", "Am9", "Am9", "D6", "G", "G"]); setch("サビ4", P_G)
setch("立ち上げ", ["Cmaj7", "D6", "Em7", "G/B", "Cmaj7", "D6", "Am9", "D6"]); setch("フック", P_G); setch("帰り道", ["G", "D/F#", "Em7", "Cmaj7", "G", "G"])
GMAJ = set(range(B0["サビ4"], TOTAL)) | set(range(B0["静けさ"], B0["サビ4"]))
def key_of(bar): return KEY_G if bar in GMAJ else KEY_M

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
def keys_pad(bar, vel=58, d=4, mark="<", oct_=0):
    r, ct, bs = chord(CH[bar]); base = 55 + oct_; ps = sorted({base + ((t - base) % 12) for t in ct[:4]})
    addv("keys", [(bar * 4, d, p, vel, mark) for p in ps])
def keys_stab(bar, vel=72, offs=(0.75, 1.5, 2.75, 3.5)):
    r, ct, bs = chord(CH[bar]); ps = sorted({64 + ((t - 64) % 12) for t in ct[:3]})
    for i, o in enumerate(offs): addv("keys_st", [(bar * 4 + o, 0.28, p, vel + (8 if i == 0 else 0), "'") for p in ps])
def twobeat(bar, push=True):                                              # 2ビート（ドッタン・ドッタン）。前のめり＝4拍目の裏にキックを食わせる
    t0 = bar * 4
    for o in (0, 2): hit("kick", t0 + o, "X")
    if push and bar % 2: hit("kick", t0 + 3.5, "x")
    for o in (1, 3): hit("snare", t0 + o, "X")
    for k in range(8): hit("hihat", t0 + k * 0.5, "X" if k % 2 else "x")
def breakbeat(bar):
    t0 = bar * 4
    for o in (0, 1.25, 2.5): hit("kick", t0 + o, "X" if o == 0 else "x")
    for o in (1, 2.75): hit("snare", t0 + o, "X")
    hit("snare", t0 + 3.5, "x")
    for k in range(16):
        if k % 4 != 3: hit("hihat", t0 + k * 0.25, "X" if k % 4 == 2 else "x")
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
def lead_line(spec, t0, role="lead", vel=92):
    t = t0
    for x in spec.split():
        if x.startswith("R"): t += float(x[1:]); continue
        p, d = x.split("/"); d = float(d)
        addv(role, [(t, d * 0.92, N(p), min(118, vel + (12 if d >= 0.75 and N(p) >= 79 else 0) + random.randint(-4, 4)), "'" if d <= 0.25 else ("<" if d >= 2 else ""))]); t += d
    assert abs(t - t0 - 8) < 1e-6, (spec, t - t0)

# ================= 伴奏 =================
# 始まり: 和音を1回だけ（鍵盤・左手・ベース・キック・クラッシュがいっしょに）
b = B0["始まり"]
keys_pad(b, vel=92, d=4, mark=">"); addv("syn_lh", [(0, 3.5, p, 96, ">") for p in (40, 47, 54)]); addv("bass", [(0, 3.5, 28, 104, ">")])
hit("kick", 0, "X"); crash(b)
# はい: 左手（曲1の5〜8）とベース、ブレイクビートを軽く。右手は3小節目からうすく
b = B0["はい"]
for i, src in enumerate(srcs(SPARSE, 6)):
    cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src, vs=0.9)
    if i >= 2: cp("R", "syn_bg", b + i, src, vs=0.7)
    for o in (0, 2.5): hit("kick", (b + i) * 4 + o, "x")
    hit("snare", (b + i) * 4 + 1, "x"); hit("snare", (b + i) * 4 + 3, "X")
    for k in range(8): hit("hihat", (b + i) * 4 + k * 0.5, "x")
fill(b + 5, 2)
# ドロップ: 曲1の右手（13〜20）を前に。曲1のドラムの型
def drop(name):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, dict((n, l) for n, l, _ in SC)[name])):
        cp("R", "syn", b + i, src); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src); cpdrums(b + i, src)
        keys_stab(b + i, vel=68, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
    crash(b)
drop("ドロップ1"); crash(B0["ドロップ1"] + 4); fill(B0["ドロップ1"] + 7, 1)
# 語り: 頼みごとが積み重なる早口。ブレイクビート、ベースは曲1の細かい弾き方、左手は 9〜12、右手はまばら
b = B0["語り"]
for i, src in enumerate(srcs(DENSE, 12)):
    breakbeat(b + i); cp("B", "bass", b + i, src); cp("L", "syn_lh", b + i, srcs(MID, 4)[i % 4], vs=0.85)
    if i >= 4: cp("R", "syn_bg", b + i, srcs(SPARSE, 4)[i % 4], vs=0.7)
crash(b); fill(b + 11, 3)
# B: 3小節の句。ソウの鍵盤ののばし、左手と曲1のベース（9〜12）、ドラムはキックとスネアだけ
b = B0["B"]
for i, src in enumerate(srcs(MID, 9)):
    keys_pad(b + i, vel=58 + i * 2, mark="<" if i % 3 == 0 else ""); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src, vs=0.9)
    cpdrums(b + i, src, keep=("kick", "snare"))
    if i >= 6: cp("R", "syn_bg", b + i, src, vs=0.75)
fill(b + 8, 1)
# ソロ: 歯切れのよいリード（キーボードの弾き方）。下は曲1の右手（歌の下の音量）と2ビート
SOLO = ["R.5 E5/.25 F#5/.25 G5/.5 F#5/.5 E5/.5 B4/.5 D5/1 E5/.5 G5/.5 B5/.5 A5/.5 G5/1 R1",
        "A5/.5 G5/.5 F#5/.5 E5/.5 D5/1 B4/.5 C5/.5 D5/.5 E5/.5 F#5/.5 G5/.5 F#5/2",
        "R.25 B5/.25 A5/.5 G5/.25 E5/.25 B5/.5 D6/1 B5/.5 A5/.5 G5/.5 A5/.5 B5/.5 A5/.5 G5/.5 E5/.5 F#5/1",
        "G5/.5 F#5/.25 E5/.25 D5/.5 E5/.5 G5/.5 B5/.5 D6/.5 B5/.5 A5/.75 G5/.25 F#5/.5 E5/.5 D#5/2"]
b = B0["ソロ"]
for i, s_ in enumerate(SOLO): lead_line(s_, (b + 2 * i) * 4, "pluck", 96)
for i, src in enumerate(srcs(DENSE, 8)):
    cp("R", "syn_bg", b + i, src, vs=0.8); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src); twobeat(b + i)
crash(b); fill(b + 7, 3)
# サビ: 曲1の右手（13〜20・歌の下）・左手・ベース。2ビートに曲1のハットを重ねる。鍵盤ののばしと刻み
def chorus(name, heavy=False, stab=True):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, dict((n, l) for n, l, _ in SC)[name])):
        bb = b + i
        cp("R", "syn_bg", bb, src, vs=0.85); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); twobeat(bb); cpdrums(bb, src, keep=("hihat",))
        keys_pad(bb, vel=62 + (i % 4) * 2, mark="<" if i % 2 == 0 else "", oct_=12 if heavy else 0)
        if stab: keys_stab(bb, vel=66, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
        if heavy:
            kn = 28 + (chord(CH[bb])[2] - 4) % 12
            for o in (0, 2): addv("hkick", [(bb * 4 + o, 0.9, kn, 108 if o == 0 else 96, "")])
    crash(b)
chorus("サビ1"); crash(B0["サビ1"] + 4); fill(B0["サビ1"] + 7, 2)
drop("ドロップ2"); fill(B0["ドロップ2"] + 3, 4)
# 夜中: ソウの鍵盤と左手（曲1の1〜4）だけ。後半から右手がまばら
b = B0["夜中"]
for i, src in enumerate(srcs(INTRO, 6)):
    keys_pad(b + i, vel=62, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", b + i, src, vs=0.9)
    if i >= 3: cp("R", "syn_bg", b + i, src, vs=0.65, lo=72)
    if i >= 4: cp("B", "bass", b + i, srcs(SPARSE, 4)[i % 4], vs=0.85)
fill(b + 5, 3)
chorus("サビ2", heavy=True); crash(B0["サビ2"] + 4); crash(B0["サビ2"] + 8); fill(B0["サビ2"] + 11, 4)
# 鏡: ドラムなし。鍵盤と左手（曲1の21〜24）、右手は高い所だけまばら（声は2重）
b = B0["鏡"]
for i, src in enumerate(srcs(END, 12)):
    keys_pad(b + i, vel=62, mark="<" if i % 3 == 0 else ""); cp("L", "syn_lh", b + i, src, vs=0.9)
    if i % 3 != 2: cp("R", "syn_bg", b + i, srcs(INTRO, 4)[i % 4], vs=0.6, lo=76)
    if i >= 8: cp("B", "bass", b + i, srcs(SPARSE, 4)[i % 4], vs=0.8)
# 朝: ブレイクビート、ベース（曲1の5〜8）、左手、右手うすく
b = B0["朝"]
for i, src in enumerate(srcs(SPARSE, 8)):
    breakbeat(b + i); cp("B", "bass", b + i, src); cp("L", "syn_lh", b + i, src, vs=0.9); cp("R", "syn_bg", b + i, srcs(MID, 4)[i % 4], vs=0.7)
crash(b); fill(b + 7, 2)
# A: はじめの4小節は左手だけ → ベースとドラム（曲1の5〜8）
b = B0["A"]
for i, src in enumerate(srcs(SPARSE, 8)):
    cp("L", "syn_lh", b + i, src); keys_pad(b + i, vel=54, mark="") if i < 4 else None
    if i >= 4: cp("B", "bass", b + i, src); cpdrums(b + i, src); cp("R", "syn_bg", b + i, srcs(MID, 4)[i % 4], vs=0.7)
fill(b + 7, 3)
chorus("サビ3", heavy=False); crash(B0["サビ3"] + 4)
# 止まる: 全員止まる（息をのむ）。サビ3 の最後の鍵盤が少しだけ残る
keys_pad(B0["止まる"], vel=44, d=2, mark=">")
# 静けさ: 世界は続いていた。鍵盤と左手（曲1の21〜24）、後半からベース
b = B0["静けさ"]
for i, src in enumerate(srcs(END, 8)):
    keys_pad(b + i, vel=60, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", b + i, src, vs=0.9)
    if i >= 4: cp("B", "bass", b + i, srcs(SPARSE, 4)[i % 4], vs=0.85); cp("R", "syn_bg", b + i, srcs(INTRO, 4)[i % 4], vs=0.65)
fill(b + 7, 1)
chorus("サビ4", heavy=True); crash(B0["サビ4"] + 4)
# 立ち上げ: 楽器だけで上げる（上がる音は使わない）。スネアがだんだん細かく、右手がこくなる
b = B0["立ち上げ"]
for i, src in enumerate(srcs(DENSE, 8)):
    cp("R", "syn_bg" if i < 4 else "syn", b + i, src, vs=0.75 + i * 0.04); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src)
    keys_pad(b + i, vel=58 + i * 3, mark="<")
    for q in range(4): hit("kick", (b + i) * 4 + q, "X" if q == 0 else "x")
    sub = 1 if i < 3 else 0.5 if i < 6 else 0.25; s = 0.0
    while s < 4 - 1e-6: hit("snare", (b + i) * 4 + s, "X" if abs(s % 1) < 1e-6 else "x"); s += sub
# フック: 歌なし。曲1の右手（13〜20）を前に、2ビート
b = B0["フック"]
for i, src in enumerate(srcs(DENSE, 8)):
    cp("R", "syn", b + i, src); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src); twobeat(b + i); cpdrums(b + i, src, keep=("hihat",))
    keys_stab(b + i, vel=70, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
crash(b); crash(b + 4); fill(b + 7, 4)
# 帰り道: フックをくり返しながら消えていく（右手・左手・鍵盤・ベースの強さを少しずつ下げる。急には下げない）
b = B0["帰り道"]
for i, src in enumerate(srcs(DENSE, 6)):
    f = 1.0 - i * 0.12
    cp("R", "syn", b + i, src, vs=0.9 * f); cp("L", "syn_lh", b + i, src, vs=f); cp("B", "bass", b + i, src, vs=f)
    keys_pad(b + i, vel=int(60 * f), mark="")
    if i < 4: cpdrums(b + i, src, keep=("kick", "hihat"), vs=f)

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
HAI = [L("R1 は/B4/.5 い/B4/1 R.5 よ/G4/.5 ろ/A4/.5 こ/B4/.5 ん/A4/.5 で/G4/3"),
       L("R1 は/B4/.5 い/B4/1 R.5 ま/C5/.5 か/B4/.5 せ/A4/.5 て/F#4/3.5"),
       L("R.5 は/E4/.5 い/F#4/.5 と/G4/.5 い/F#4/.5 う/E4/.5 た/F#4/.5 び/G4/.5 か/A4/.5 る/B4/.5 く/C5/.5 な/B4/.5 る/A4/.5 ふ/G4/.5 り/F#4/1")]
RAP = [L("し/E5/.25 りょ/E5/.25 う/D5/.5 の/C5/.5 せ/B4/.25 い/B4/.25 り/A4/.5 R.5 あ/G4/.5 す/F#4/.5 ま/G4/.5 で/F#4/.5 に/E4/1 R2"),
       L("か/E5/.25 い/E5/.25 ぎ/D5/.5 の/C5/.5 じゅ/B4/.25 ん/B4/.25 び/A4/.5 つ/G4/.25 い/G4/.25 で/F#4/.5 に/E4/.5 お/G4/.5 ね/A4/.5 が/B4/.5 い/A4/1 R1.5"),
       L("と/D5/.25 な/D5/.25 り/C5/.5 の/B4/.5 し/A4/.25 ご/A4/.25 と/G4/.5 も/F#4/.5 R.5 ひ/E4/.5 き/F#4/.5 う/G4/.5 け/A4/.5 て/G4/1 R1.5"),
       L("る/D5/.25 す/D5/.25 ば/C5/.25 ん/C5/.25 で/B4/.25 ん/B4/.25 わ/A4/.5 の/G4/.5 R.5 こ/F#4/.5 と/G4/.5 づ/A4/.5 て/G4/.5 も/F#4/1 R2"),
       L("き/E5/.25 が/E5/.25 つ/D5/.5 け/C5/.25 ば/B4/.25 R.5 か/B4/.25 ば/A4/.25 ん/A4/.25 わ/G4/.25 つ/F#4/.5 ま/G4/.5 る/A4/.5 い/B4/.5 し/A4/.5 で/G4/1 R1.5"),
       L("て/D5/.25 ちょ/D5/.25 う/C5/.5 の/B4/.5 す/A4/.25 き/A4/.25 ま/G4/.25 わ/G4/.25 ど/F#4/.5 こ/G4/.5 に/A4/.25 も/A4/.25 な/B4/1 い/B4/3")]
BV = [L("R.5 わ/E4/.5 た/F#4/.5 し/G4/.5 な/F#4/.5 ら/E4/.5 で/B4/1 き/A4/1 る/G4/3 R4", 12),
      L("R.5 だ/G4/.5 か/A4/.5 ら/B4/.5 ま/A4/.5 か/G4/.5 せ/D5/1 て/C5/4 R4", 12),
      L("R.5 え/B4/.5 が/C5/.5 お/D5/.5 の/C5/.5 ま/B4/.5 ま/A4/1 ひ/G4/.5 き/A4/.5 う/B4/.5 け/A4/.5 る/G4/2 R4", 12)]
CH1 = [L("ひ/B3/.5 と/B3/.5 つ/G4/1 う/F#4/.5 け/G4/.5 と/A4/.5 る/B4/.5 た/C5/.5 び/B4/.5 に/A4/3"),
       L("わ/D4/.5 た/D4/.5 し/B4/1 の/A4/.5 ひ/G4/.5 と/A4/.5 か/B4/.5 け/C5/.5 ら/B4/.5 が/A4/.5 へ/G4/.5 る/E4/2"),
       L("だ/B3/.5 れ/B3/.5 も/G4/1 き/F#4/.5 づ/G4/.5 か/A4/.5 な/B4/.5 い/B4/4"),
       L("わ/E4/.5 た/E4/.5 し/C5/1 も/B4/.5 き/A4/.5 づ/G4/.5 か/F#4/.5 な/G4/.5 い/A4/.5 ふ/F#4/1 り/E4/2")]
NIGHT = [L("R1 よ/E4/.5 な/E4/.5 か/G4/.5 の/F#4/.5 て/E4/.5 が/D4/.5 ふ/E4/.5 る/G4/.5 え/A4/.5 て/B4/2.5"),
         L("R1 ね/B4/.5 む/A4/.5 れ/G4/.5 な/F#4/.5 い/E4/1 ま/G4/.5 く/A4/.5 ら/B4/.5 の/C5/.5 う/B4/.5 え/A4/1.5"),
         L("R1 こ/E4/.5 と/F#4/.5 ば/G4/.5 が/F#4/.5 ひ/E4/1 と/G4/.5 つ/A4/.5 う/B4/.5 か/A4/.5 ぶ/B4/2")]
CH2 = [L("ほ/E4/.25 ん/E4/.25 と/E4/.25 う/E4/.25 わ/C5/1 い/B4/.5 や/A4/.5 だ/G4/1 と/A4/4"),
       L("い/G4/.5 い/A4/.5 た/B4/.5 い/C5/.5 ひ/D5/1 が/C5/1 あ/B4/1 る/A4/3"),
       L("ほ/G4/.25 ん/G4/.25 と/G4/.25 う/G4/.25 わ/E5/1 つ/D5/.5 か/C5/.5 れ/B4/.5 た/A4/.5 と/B4/4"),
       L("い/A4/.5 え/B4/.5 る/C5/.5 ば/D5/.5 しょ/E5/1 が/D5/1 ほ/B4/1 し/A4/1 い/F#4/2"),
       L("や/B4/.25 さ/B4/.25 し/B4/.25 い/B4/.25 だ/F#5/1 け/E5/1 じゃ/D5/1 R4"),
       L("わ/E5/.5 た/D5/.5 し/C5/.5 が/B4/.5 き/A4/.5 え/G4/.5 て/F#4/1 し/G4/1 ま/F#4/1 う/E4/2")]
MIRROR = [L("R1 か/D5/.5 が/C5/.5 み/B4/1 の/A4/1 ま/G4/.5 え/F#4/.5 で/E4/3 R4", 12),
          L("R1 く/D5/.5 ち/C5/.5 び/B4/.5 る/A4/.5 を/G4/1 う/A4/.5 ご/G4/.5 か/F#4/.5 す/E4/2.5 R4", 12),
          L("R1 い/B4/1 い/A4/1 え/G4/1 R1 い/A4/1 い/G4/1 え/F#4/1 R4", 12),
          L("R1 ち/D5/.5 い/C5/.5 さ/B4/.5 な/A4/.5 こ/G4/1 え/A4/.5 で/G4/.5 れ/F#4/.5 ん/G4/.5 しゅ/A4/1 う/B4/1 R4", 12)]
MORN = [L("あ/E4/.5 さ/F#4/.5 の/G4/1 で/F#4/.5 ん/E4/.5 しゃ/B4/1 R4"),
        L("ま/G4/.5 ど/A4/.5 に/B4/1 う/A4/.5 つ/G4/.5 る/D5/1 か/C5/1 お/B4/3"),
        L("き/E4/.5 の/F#4/.5 う/G4/.5 よ/F#4/.5 り/E4/.5 す/B4/.5 こ/A4/.5 し/G4/.5 R4"),
        L("せ/B4/.5 す/C5/.5 じ/D5/.5 を/C5/.5 の/B4/1 ば/A4/1 す/B4/4")]
AV = [L("R2 ま/E4/.5 た/E4/.5 と/G4/.5 ど/F#4/.5 く/E4/.5 た/G4/.5 の/A4/.5 み/B4/.5 ご/A4/.5 と/G4/1.5"),
      L("R2 い/B4/.5 つ/B4/.5 も/C5/.5 の/B4/.5 え/A4/.5 が/G4/.5 お/F#4/.5 で/E4/2.5"),
      L("R2 い/E4/.5 き/F#4/.5 を/G4/.5 す/F#4/.5 い/G4/.5 こ/A4/.5 ん/B4/.5 で/B4/2.5"),
      L("R2 め/D5/.5 を/C5/.5 み/B4/.5 て/A4/.5 こ/B4/.5 た/A4/.5 え/G4/.5 る/F#4/2.5")]
CH3 = [L("R.5 い/B4/.5 い/B4/.5 え/D5/1.5 そ/C5/.5 れ/B4/.5 わ/A4/1 で/B4/.5 き/C5/.5 ま/D5/1 せ/C5/1 ん/B4/4 R4", 16),
       L("R.5 で/B4/.5 も/C5/.5 か/D5/.5 わ/E5/1 り/D5/.5 に/C5/.5 こ/B4/.5 れ/C5/.5 な/D5/1 ら/D5/2 R4 R4", 16)]
CALM = [L("R1 せ/G4/.5 か/A4/.5 い/B4/1 わ/A4/1 つ/G4/.5 づ/A4/.5 い/B4/.5 て/D5/.5 い/C5/1 た/B4/1 R4", 12),
        L("R1 あ/G4/.5 い/A4/.5 て/B4/.5 わ/A4/.5 ふ/G4/1 つ/A4/.5 う/B4/.5 に/C5/.5 う/B4/.5 な/A4/.5 ず/G4/.5 い/A4/.5 た/B4/.5 R4", 12),
        L("R4 R4")]
CH4 = [L("R.5 い/B4/.5 R.5 い/B4/.5 え/B4/.5 も/D5/1.5", 4), L("R.5 や/D5/.5 さ/E5/.5 し/D5/.5 さ/B4/2", 4), L("R.5 は/B4/.5 い/C5/.5 も/D5/2.5", 4),
       L("R.5 や/D5/.5 さ/E5/.5 し/F#5/.5 さ/E5/2", 4), L("R.5 え/G4/.5 ら/A4/.5 べ/B4/.5 る/D5/2", 4), L("R.5 わ/E5/.5 た/D5/.5 し/C5/.5 が/B4/2", 4),
       L("R.5 い/D5/.5 ち/E5/.5 ば/F#5/.5 ん/E5/2", 4), L("R.5 や/D5/.5 さ/C5/.5 し/B4/.5 い/G4/2", 4)]
HOME = [L("R1 きょ/D5/1 う/B4/1 わ/G4/1", 4), L("R1 は/A4/1 や/B4/1 く/D5/1", 4), L("R1 か/E5/1 え/D5/1 ろ/B4/.5 う/A4/.5", 4),
        L("R1 ゆ/G4/1 う/A4/1 や/B4/.5 け/G4/.5", 4), L("R1 み/B4/1 な/A4/1 が/G4/.5 ら/E4/.5", 4),
        L("い/D5/.5 い/D5/.25 え/B4/.25 の/A4/.5 あ/B4/.5 と/A4/.5 の/G4/.25 そ/A4/.25 ら/G4/1", 4)]
VOC = []
def place(name, lines, off=0.0):
    t = B0[name] * BEATS + off
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((t, k, N(p), d))
            t += d
    return t
place("はい", HAI); place("語り", RAP); place("B", BV); place("サビ1", CH1); place("夜中", NIGHT); place("サビ2", CH2); place("鏡", MIRROR)
place("朝", MORN); place("A", AV); place("サビ3", CH3); place("静けさ", CALM); place("サビ4", CH4); place("帰り道", HOME)
VOC.sort()
for i in range(len(VOC) - 1): assert VOC[i][0] + VOC[i][3] <= VOC[i + 1][0] + 1e-6, ("歌が重なる", VOC[i], VOC[i + 1])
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
SPEC = {"syn": ("シンセ（曲1の右手）", "kfbPulseGlide", "lead", 0.11, SP),
        "syn_bg": ("シンセ（曲1の右手・歌の下）", "kfbPulseGlide", "lead", 0.07, SP),
        "syn_lh": ("シンセ（曲1の左手）", "kfbPulseGlide", "lead", 0.09, SP),
        "pluck": ("歯切れのよいリード（ソロ）", "kfbPulsePluck", "lead", 0.13, [{"type": "pingpong", "beats": 0.75, "mix": 0.1, "feedback": 0.22}] + SP),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.08, SP),
        "keys_st": ("ソウの鍵盤（刻み）", "kfbSawKeys", "lead", 0.07, SP),
        "bass": ("ベース（曲1の弾き方）", "kfbTailBass", "bass", 0.26, []),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.25, [])}
CUT = END_BEAT
parts = []
for role, evs in ROLES.items():
    name, patch, inst, vol, fx = SPEC[role]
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
                 volume=vol, pan=round(pan, 2), reverb=0, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst, g in GRID.items():
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst,
                      notes="g:" + "".join(g.get(k, ".") if k < CUT * 4 else "." for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="断りかたの教科書（歌：重音テト・仮）", description="仮: える姉さんの曲 9（名前は歌詞に入れない）。何でも引き受けてきた人が、はじめてやさしく『いいえ』と言う歌。伴奏は旭さんの曲1の弾き方を1音ずつ写して、新しい和音に当てはめた（song1_expr）。",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False,
          chords=" ".join(CH[i] for i in range(TOTAL)), parts=parts, sections=[{"kind": k, "bars": l} for _, l, k in SC],
          vocals=[{"voice": "teto", "notes": vocal_notes(), "volume": 0.74, "pan": 0, "reverb": 0.18, "vibrato": 30, "vibratoRate": 5.3}], vocalLevel=0.62)
path = sys.argv[1]; json.dump(js, open(path, "w"), ensure_ascii=False, indent=1)
print(f"○ パート {len(parts)}・{TOTAL} 小節・歌 {len(VOC)} 音")
json.dump([[s, k] for s, k, q, d in VOC], open(path + ".kana", "w"), ensure_ascii=False)

# ================= 調声（この曲用） =================
from vt3x_lib import teto_voice, vocal_polish, remark, sing_ends, backing
class _S:
    bpm = BPM; beats = BEATS; nb = TOTAL; scenes = [(n_, B0[n_], l_, k_) for n_, l_, k_ in SC]
    def sc(self, name): return list(range(B0[name], B0[name] + dict((n, l) for n, l, _ in SC)[name]))
    def scene_of(self, b):
        for n_, b0, l_, k_ in self.scenes:
            if b0 <= b < b0 + l_: return n_, b - b0, l_, k_
        return SC[-1][0], 0, 1, SC[-1][2]
S = _S()
backing(path, 0.9)
teto_voice(path, "clear")
def tune(x):
    mk = ""; k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
    if x["scene"] in ("夜中", "鏡", "静けさ", "帰り道"): mk += "?"                    # 夜中・鏡の練習・静けさ・帰り道は、そっと
    elif k == "chorus" and x["head"]: mk += "!"
    if up and x["midi"] >= x["prev"] + 5 and x["scene"] not in ("語り",): mk += "/"
    if L_ >= 1.0 and x["scene"] not in ("A", "語り", "はい"): mk += "~"
    return mk
remark(path, S, tune)
vocal_polish(path, S, {"verse": 8, "pre": 14, "chorus": 22, "bridge": 10, "intro": 0, "interlude": 0, "solo": 0, "outro": 8},
             scoop=0.3, slash=0.6, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
dyn = []
base = {"verse": -0.06, "pre": 0.02, "chorus": 0.12, "bridge": -0.2, "outro": -0.1}
for n_, b0, l_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, l_, 2):
        st = (b0 + q) * BEATS; bs = base[k_] + (0.06 if n_ == "サビ4" else 0.03 if n_ == "サビ3" else 0)
        dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
js = json.load(open(path)); js["vocals"][0]["dynamics"] = dyn; js["vocals"][0]["debreath"] = 0.5
js["vocalDouble"] = [{"from": B0["鏡"] * BEATS, "to": (B0["鏡"] + 12) * BEATS, "amount": 0.45}]          # 鏡に映る声（この場面だけ2重）
json.dump(js, open(path, "w"), ensure_ascii=False)
sing_ends(path, S, human=0.5)

