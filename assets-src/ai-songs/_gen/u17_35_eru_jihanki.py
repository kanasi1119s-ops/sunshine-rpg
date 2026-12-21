#!/usr/bin/env python3
# U17-35「冬の自販機」（仮）— える姉さんの曲 19（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「順番にあと10曲…辞書と夜明けで別別に似た曲を5曲ずつ…」→ 夜明けに似た曲の4曲め
# 物語: 白い息がのぼって消える夜。角の明かりがひとつ光る。手ぶくろの中で小銭を数えて、あたたかいものをひとつ。ことんと落ちる小さな光。
#   バスをひとつのがして、ベンチで空を見る。隣で小さな子がふるえていた。少しまよって、もうひとつボタンをおしてさしだす。
#   「ありがとう」と小さな声。ふたつの缶のふたがあく音、白い息がふたつならぶ。寒い夜ほど明かりは明るい。わたしはだれかの明かりになれる。
# 夜明けの窓口に似せる所: 伴奏の右手・左手・ベース・ドラムを曲1の弾き方で写す（song1_expr）・同じ音色の組・短調の VI–VII–i（イ短調）とハ長調のサビ・
#   曲1の右手を前に出すドロップ・2回目からの重いサビ
# 夜明けと変える所: テンポ 126・始まりは曲のいちばん静かな場面（ベルと左手と歌）・サビは2ステップ・倍の速さのAが2回・
#   最後は歌の「なれる」で終わり、FM のベルの響きだけが残る。この曲の色は FM のベル
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1391 → 1392 --skeleton）から。終わり方は、ほかの曲と同じにならないよう少し変えた
# 旋律の芯（くじ）: 1拍めを休んで、2拍めの裏から4音を細かく（R1.5 → 16分の4音）。崩し: いちばん高い F5 は「ことんと」の1回だけ・
#   1つの音に居すわる・1小節まるごと休む（止まる）
# 上がる音（キュイーン）は使わない。声: ウィスパー（1曲通して1種類）
# 使い方: python3 assets-src/ai-songs/_gen/u17_35_eru_jihanki.py 出力.json
import sys, json, random, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
from song1_expr import Song1, chord

BPM = 126; BEATS = 4
random.seed(1235)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)
KEY = [9, 11, 0, 2, 4, 5, 7]                                  # イ短調（ハ長調と同じ音）

SC = [("静か0", 6, "bridge"), ("サビ0", 12, "chorus"), ("新しい", 12, "verse"), ("サビ1", 16, "chorus"), ("新しい2", 8, "pre"), ("止まる", 2, "interlude"),
      ("A倍", 12, "verse"), ("サビ2", 16, "chorus"), ("サビ半", 8, "chorus"), ("A", 8, "verse"), ("ドロップ", 8, "interlude"), ("静か", 10, "bridge"),
      ("A倍2", 9, "verse"), ("終わり", 2, "outro")]
LEN = dict((n, l) for n, l, _ in SC)
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 129, TOTAL
CH = {}
def setch(name, seq):
    for i in range(LEN[name]): CH[B0[name] + i] = seq[i % len(seq)]
P_S = ["Fmaj9", "G6", "Em7", "Am9", "Dm9", "G7sus4", "Cmaj7", "C7", "Fmaj9", "G6", "Em7", "Am9", "Dm9", "E7sus4", "Am9", "Am9"]
setch("静か0", ["Fmaj7", "G6", "Am9", "Am9/G", "Fmaj7", "E7sus4"]); setch("サビ0", ["Fmaj9", "G6", "Em7", "Am9", "Dm9", "G7sus4", "Cmaj7", "C7", "Fmaj9", "G6", "Am9", "E7sus4"])
setch("新しい", ["Am9", "Fmaj7", "G6", "Em7", "Am9", "Fmaj7", "Dm9", "E7sus4", "Am9", "Fmaj7", "G6", "E7"]); setch("サビ1", P_S)
setch("新しい2", ["Dm9", "Em7", "Fmaj7", "G6", "Dm9", "Em7", "Fmaj7", "G7sus4"]); setch("止まる", ["E7sus4", "E7"]); setch("A倍", ["Am9", "Fmaj7", "G6", "Em7"])
setch("サビ2", P_S); setch("サビ半", ["Fmaj7", "Fmaj7", "G6", "G6", "Em7", "Em7", "Am9", "Am9"]); setch("A", ["Am9", "Fmaj7", "G6", "Em7", "Am9", "Fmaj7", "Dm9", "E7sus4"])
setch("ドロップ", ["Am9", "Fmaj7", "G6", "Em7"]); setch("静か", ["Fmaj7", "G6", "Am9", "Am9/G", "Fmaj7", "Em7", "Dm9", "G6", "Cmaj7", "E7sus4"])
setch("A倍2", ["Fmaj7", "G6", "Am9", "Dm9", "E7sus4", "Am9", "Fmaj7", "G6", "Am9"]); setch("終わり", ["Am9"])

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
FB = ((0, 1.5, 3), (0.5, 2.5), (0, 0.75, 2), (1, 3.5))
def fbell(bar, k=0, vel=58):                                                 # この曲の色: FM のベル（白い息・冬の星）。和音の高い音をまばらに、長く響かせる
    r, ct, bs = chord(CH[bar]); ps = sorted({79 + ((t - 79) % 12) for t in ct})
    for j, o in enumerate(FB[k % 4]): addv("fb", [(bar * 4 + o, 2.0, ps[(j * 2 + k) % len(ps)], vel - j * 5, ">")])
# ---- ノリ ----
def twostep(bar, var=0, soft=False):                                         # 2ステップ: キックは1拍めと3拍めの前の裏、スネアは2・4、ハットは裏を強く
    t0 = bar * 4
    hit("kick", t0, "X"); hit("kick", t0 + (2.5 if var % 2 == 0 else 2.75), "x")
    if var % 4 == 3: hit("kick", t0 + 3.75, "x")
    for o in (1, 3): hit("snare", t0 + o, "x" if soft else "X")
    for k in range(8): hit("hihat", t0 + k * 0.5, ("X" if k % 2 else "o") if not soft else ("x" if k % 2 else "o"))
    if var % 2: hit("hihat", t0 + 1.75, "o"); hit("hihat", t0 + 3.25, "o")
def bounce(bar, var=0, soft=False):                                         # はねる16分（サビ・ドロップ。あと乗り）
    t0 = bar * 4
    for o in (0, 0.75, 2.5) if var % 2 == 0 else (0, 1.75, 2.5): hit("kick", t0 + o, "X" if o == 0 else "x")
    for o in (1, 3): hit("snare", t0 + o, "x" if soft else "X")
    if var % 2: hit("snare", t0 + 3.75, "o")
    for k in range(16):
        if k % 2 == 0 or k % 4 == 3: hit("hihat", t0 + k * 0.25, ("X" if k % 8 == 4 else "x") if k % 2 == 0 else "o")
    if var % 4 == 3: hit("hihat", t0 + 3.5, "O")
def drive(bar):                                                             # 倍の速さ: キック4つ・スネア2と4・ハット16分
    t0 = bar * 4
    for q in range(4): hit("kick", t0 + q, "X" if q == 0 else "x")
    for o in (1, 3): hit("snare", t0 + o, "X")
    for k in range(16): hit("hihat", t0 + k * 0.25, "x" if k % 2 == 0 else "o")
def laid(bar, var=0):                                                       # あと乗りのハーフ（語り）
    t0 = bar * 4
    hit("kick", t0, "X"); hit("kick", t0 + (2.75 if var % 2 == 0 else 1.5), "x")
    hit("snare", t0 + 2, "X")
    for k in range(8): hit("hihat", t0 + k * 0.5, "x" if k % 2 == 0 else "o")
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
# 静か0: いちばん静かな場面から。FM のベルと曲1の左手（1〜4）だけ。最後の2小節でベースがそっと
b = B0["静か0"]
for i, src in enumerate(srcs(INTRO, 6)):
    bb = b + i; cp("L", "syn_lh", bb, src, vs=0.8); fbell(bb, i, 56)
    if i >= 4: cp("B", "bass", bb, srcs(SPARSE, 4)[i % 4], vs=0.75)
# サビ: 曲1の右手（13〜20・歌の下）・左手・ベース・曲1のハット＋2ステップ。鍵盤ののばしと刻み
def chorus(name, heavy=False, bells=False):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, LEN[name])):
        bb = b + i
        cp("R", "syn_bg", bb, src, vs=0.85); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); cpdrums(bb, src, keep=("hihat",)); twostep(bb, i)
        keys_pad(bb, vel=60 + (i % 4) * 2, mark="<" if i % 2 == 0 else "", oct_=12 if heavy else 0)
        keys_stab(bb, vel=64, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
        if bells and i % 4 == 3: fbell(bb, i, 54)
        if heavy:
            kn = 28 + (chord(CH[bb])[2] - 4) % 12
            for o in (0, 2.5): addv("hkick", [(bb * 4 + o, 0.9, kn, 108 if o == 0 else 96, "")])
    crash(b); crash(b + 8)
chorus("サビ0", bells=True); fill(B0["サビ0"] + 11, 1)
# 新しい: 仕事帰り。はねる16分、ベースと左手（5〜8）、後半から右手が高い所だけ
b = B0["新しい"]
for i, src in enumerate(srcs(SPARSE, 12)):
    bb = b + i; bounce(bb, i, soft=i < 4); cp("B", "bass", bb, src, vs=0.9); cp("L", "syn_lh", bb, src, vs=0.85)
    if i >= 8: cp("R", "syn_bg", bb, srcs(MID, 4)[i % 4], vs=0.6, lo=74)
crash(b); fill(b + 11, 3)
chorus("サビ1", bells=True); fill(B0["サビ1"] + 15, 2)
# 新しい2: となりの小さな子。ソウの鍵盤ののばし、曲1の左手とベース（9〜12）、曲1のキックとスネア
b = B0["新しい2"]
for i, src in enumerate(srcs(MID, 8)):
    bb = b + i; keys_pad(bb, vel=54 + i * 3, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src, vs=0.9)
    cpdrums(bb, src, keep=("kick", "snare"))
fill(b + 7, 5)
# 止まる: 全員止まる（息をのむ）。ベルがひとつだけ
fbell(B0["止まる"], 1, 50)
# A（倍の速さ）: ふたつの缶。キック4つ・ハット16分、ベースは曲1（13〜20）、左手、右手うすく
def dbl(name, vs=1.0):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, LEN[name])):
        bb = b + i; drive(bb); cp("B", "bass", bb, src, vs=vs); cp("L", "syn_lh", bb, srcs(MID, 4)[i % 4], vs=0.9 * vs)
        if i >= 2: cp("R", "syn_bg", bb, srcs(SPARSE, 4)[i % 4], vs=0.65 * vs, lo=72)
    crash(b)
dbl("A倍"); fill(B0["A倍"] + 11, 3)
chorus("サビ2", heavy=True); fill(B0["サビ2"] + 7, 5); fill(B0["サビ2"] + 15, 1)
# サビ（半分の速さ）: 寒い夜ほど明かりは明るい。キックは1拍め、スネアは3拍めだけ。鍵盤と左手（21〜24）、ベースはのばす、ベル
b = B0["サビ半"]
for i, src in enumerate(srcs(END, 8)):
    bb = b + i; keys_pad(bb, vel=60, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", bb, src, vs=0.9); fbell(bb, i, 52)
    hit("kick", bb * 4, "X"); hit("snare", bb * 4 + 2, "X")
    for k in range(4): hit("hihat", bb * 4 + k, "x")
    r, ct, bs = chord(CH[bb]); bn = 36 + bs - (12 if bs > 7 else 0); addv("bass", [(bb * 4, 3.8, bn, 74, ">")])
crash(b); fill(b + 7, 4)
# A: バスが来た。2ステップを小さく、ベースと左手（5〜8）
b = B0["A"]
for i, src in enumerate(srcs(SPARSE, 8, 2)):
    bb = b + i; twostep(bb, i, soft=True); cp("B", "bass", bb, src, vs=0.9); cp("L", "syn_lh", bb, src, vs=0.85)
fill(b + 7, 2)
# ドロップ: 曲1の右手を前に（13〜20）、2ステップ、鍵盤の刻み
b = B0["ドロップ"]
for i, src in enumerate(srcs(DENSE, 8)):
    bb = b + i; cp("R", "syn", bb, src); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); twostep(bb, i); cpdrums(bb, src, keep=("hihat",))
    keys_stab(bb, vel=70, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
crash(b); crash(b + 4); fill(b + 7, 1)
# 静か: 缶を両手でつつむ。ベルとソウの鍵盤と左手、6小節目からベース
b = B0["静か"]
for i, src in enumerate(srcs(INTRO, 10)):
    bb = b + i; cp("L", "syn_lh", bb, src, vs=0.85); fbell(bb, i, 54); keys_pad(bb, vel=50, mark="<" if i % 2 == 0 else "")
    if i >= 5: cp("B", "bass", bb, srcs(SPARSE, 4)[i % 4], vs=0.8)
fill(b + 9, 3)
dbl("A倍2"); crash(B0["A倍2"] + 6)
# 終わり: 歌の「なれる」で止まり、FM のベルの響きだけが残る
fbell(B0["終わり"], 0, 58)

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
Q0 = [L("R.5 し/A3/.5 ろ/F4/1 い/E4/.5 い/C4/.5 き/D4/.5 が/E4/.5 の/D4/.5 ぼ/E4/.5 り/G4/1 き/B4/.5 え/A4/.5 る/G4/1"),
      L("R.5 か/C4/.5 ど/A4/1 の/G4/.5 あ/E4/.5 か/G4/.5 り/A4/.5 が/B4/.5 ひ/C5/.5 と/B4/.5 つ/A4/.5 ひ/G4/.5 か/E4/.5 る/A4/1"),
      L("て/C4/.5 ぶ/A4/1 く/G4/.5 ろ/F4/.5 の/E4/.5 な/F4/.25 か/G4/.25 で/A4/.5 こ/B4/.25 ぜ/B4/.25 に/A4/.25 を/G4/.25 か/A4/.5 ぞ/B4/.5 え/A4/.5 る/E4/1.5")]
S0 = [L("R1.5 あ/A4/.25 た/C5/.25 た/E5/.25 か/D5/.25 い/C5/1 も/C5/.5 の/B4/.5 を/A4/.5 ひ/G4/1 と/A4/.5 つ/B4/1.5"),
      L("R1.5 ほ/G4/.25 そ/B4/.25 い/D5/.25 ゆ/B4/.25 び/G4/1 で/E4/.5 お/E4/.5 し/G4/.5 た/A4/1 ら/C5/2"),
      L("R1.5 こ/A4/.25 と/C5/.25 ん/D5/.25 と/F5/.25 お/E5/.5 ち/D5/.5 る/C5/.5 ち/D5/.5 い/C5/.5 さ/G4/.5 な/F4/.5 ひ/G4/.5 か/C5/.5 り/D5/1"),
      L("R1.5 て/G4/.25 の/C5/.25 ひ/E5/.25 ら/D5/.25 に/C5/1 ぬ/B4/.5 く/G4/.5 も/E4/.5 り/G4/3"),
      L("R1.5 こ/A4/.25 ん/C5/.25 な/E5/.25 よ/D5/.25 る/C5/1 で/A4/.5 も/B4/4"),
      L("R1.5 ひ/A4/.25 と/C5/.25 り/E5/.25 じゃ/D5/.25 な/C5/.5 い/B4/.5 と/A4/.5 お/B4/.5 も/A4/.5 え/D5/1 た/E5/2")]
NV = [L("きょ/C4/.5 う/A4/1 も/G4/.5 い/E4/.5 ち/E4/.5 に/G4/.5 ち/A4/.5 よ/A4/.5 く/C5/.5 は/A4/.5 た/G4/.5 ら/F4/.5 い/E4/.5 た/F4/1"),
      L("ゆ/B3/.5 び/G4/1 さ/A4/.5 き/B4/.5 が/G4/.5 ほ/D4/.5 ら/E4/.5 こ/E4/.5 ん/G4/.5 な/B4/.5 に/A4/.5 あ/G4/.5 か/E4/.5 い/B4/1"),
      L("バ/C4/.5 ス/A4/1.5 を/G4/.5 ひ/E4/.5 と/G4/.5 つ/A4/.5 の/A4/.5 が/G4/.5 し/F4/.5 た/E4/2.5"),
      L("つ/A3/.5 ぎ/F4/1 の/E4/.5 バ/D4/.5 ス/F4/.5 ま/A4/.5 で/A4/.5 あ/B4/.5 と/A4/.5 じゅ/E4/.5 う/E4/.5 ご/D4/.5 ふ/E4/.5 ん/A4/1"),
      L("べ/C4/.5 ん/A4/1 ち/G4/.5 に/E4/.5 す/G4/.5 わ/A4/.5 り/C5/.5 そ/C5/.5 ら/A4/.5 を/G4/1 み/F4/.5 る/A4/1.5"),
      L("ほ/B3/.5 し/G4/1.5 が/E4/.5 ふ/D4/.5 た/E4/.5 つ/G4/.5 に/G#4/.5 じ/B4/.5 ん/D5/1 で/B4/.5 る/G#4/1.5")]
S1V = [L("R1.5 あ/A4/.25 た/C5/.25 た/E5/.25 か/D5/.25 い/C5/1.5 も/B4/1 の/A4/1 を/G4/2 ひ/E4/1 と/G4/1 つ/B4/2 R4", 16),
       L("R1.5 て/A4/.25 の/C5/.25 ひ/D5/.25 ら/E5/.25 に/D5/1.5 ぬ/C5/1 く/G4/1 も/F4/2 り/E4/4 R4", 16),
       L("R1.5 こ/A4/.25 ん/C5/.25 な/E5/.25 よ/D5/.25 る/C5/1.5 で/B4/2 も/D5/2 R4 R4", 16),
       L("R1.5 ひ/A4/.25 と/C5/.25 り/D5/.25 じゃ/E5/.25 な/D5/.5 い/C5/1 と/B4/1 お/A4/1 も/D5/1 え/B4/1 た/A4/4 R4", 16)]
N2V = [L("R2 と/A4/.5 な/A4/.5 り/F4/.5 に/A4/.5 ち/B4/.25 い/B4/.25 さ/G4/.25 な/E4/.25 こ/G4/.5 が/B4/.5 ふ/D5/.5 る/B4/.5 え/G4/.5 て/E4/.25 た/E4/.25"),
       L("R2 す/C5/.5 こ/A4/.5 し/F4/1 ま/G4/.5 よ/B4/.5 い/D5/1 も/B4/.5 う/A4/.5 ひ/G4/.5 と/E4/.25 つ/G4/.25"),
       L("R2 ボ/A4/.5 タ/A4/.5 ン/F4/.5 を/A4/.5 お/B4/.5 し/G4/.5 て/E4/.5 さ/G4/.5 し/B4/.5 だ/D5/.5 し/B4/.5 た/G4/.5"),
       L("R2 は/C5/.5 に/C5/.5 か/A4/.5 む/F4/.5 え/G4/.25 が/G4/.25 お/C5/.25 が/D5/.25 あ/C5/.5 た/G4/.5 た/F4/.5 か/G4/.5 い/D5/1")]
AX = [L("R2 あ/C5/.5 り/C5/.5 が/A4/.5 と/G4/.5 う/A4/.5 と/C5/1 ち/A4/.5 い/G4/.5 さ/F4/.5 な/E4/1 こ/D4/1 え/E4/3 R4", 16),
      L("R2 ふ/E5/.5 た/E5/.5 つ/C5/.5 の/A4/.5 か/A4/.5 ん/C5/.5 の/E5/1 ふ/C5/.5 た/A4/.5 が/F4/1 あ/G4/.5 く/B4/.5 お/D5/1 と/E5/2 R4", 16),
      L("R2 し/C5/.5 ろ/C5/.5 い/A4/1 い/A4/.5 き/C5/.5 が/A4/1 ふ/G4/.5 た/F4/.5 つ/E4/1 な/D4/1 ら/G4/1 ぶ/B4/2 R4", 16)]
S2V = [L("あ/C4/.5 た/A4/1 た/C5/.5 か/E5/.5 い/C5/1.5 も/B4/.5 の/A4/.5 を/G4/1 ふ/A4/.5 た/B4/.5 つ/D5/1"),
       L("ほ/B3/.5 そ/G4/1 い/B4/.5 ゆ/D5/.5 び/B4/.5 で/G4/1 お/E4/.5 し/G4/.5 た/A4/1 ら/C5/2"),
       L("こ/A3/.5 と/F4/1 ん/A4/.5 と/D5/.5 お/C5/.5 ち/A4/.5 る/F4/.5 ち/G4/.5 い/C5/.5 さ/D5/.5 な/C5/.5 ひ/G4/.5 か/F4/.5 り/G4/1"),
       L("て/C4/.5 の/G4/1 ひ/C5/.5 ら/E5/.5 に/D5/.5 ぬ/C5/1 く/G4/.5 も/E4/.5 り/G4/3"),
       L("こ/C4/.5 ん/A4/1 な/C5/.5 よ/E5/.5 る/C5/1.5 だ/B4/.5 か/A4/.5 ら/G4/3"),
       L("ち/B3/.5 い/G4/1 さ/B4/.5 な/D5/.5 こ/B4/.5 と/G4/1 が/A4/4"),
       L("こ/A3/.5 ん/F4/1 な/A4/.5 に/D5/.5 う/C5/.5 れ/A4/1 し/B4/1 い/E5/3"),
       L("ひ/C4/.5 と/A4/1 り/C5/.5 じゃ/E5/.5 な/D5/.5 い/C5/.5 と/B4/.5 お/A4/.5 も/B4/.5 え/C5/1 た/A4/2")]
HV = [L("R2 さ/A4/1 む/C5/1 い/E5/2 よ/D5/2 る/B4/1 ほ/A4/1 ど/G4/2 R4", 16), L("R2 あ/G4/1 か/B4/1 り/D5/1 は/B4/1 あ/G4/1 か/B4/1 る/C5/2 い/A4/2 R4", 16)]
AV = [L("バ/E4/.5 ス/E4/.5 が/A4/1 き/G4/.5 た/A4/.5 よ/C5/.5 と/A4/1 R.5 て/G4/.5 を/F4/.5 ふ/E4/1 り/F4/2", 9),
      L("R.5 ち/D4/.5 い/D4/.5 さ/G4/.5 な/B4/.5 こ/A4/.5 は/G4/1 か/E4/.5 け/G4/.5 て/B4/.5 い/A4/.5 く/G4/2"),
      L("R.5 の/E4/.5 こ/E4/.5 る/A4/1.5 わ/G4/.5 た/E4/.5 し/F4/1 と/A4/3"),
      L("R.5 か/A4/.5 ど/A4/.5 の/D5/1.5 あ/C5/.5 か/A4/.5 り/B4/4")]
QV = [L("か/C4/.5 ん/A4/1 を/G4/.5 りょ/F4/.5 う/E4/.5 て/F4/.5 で/A4/.5 つ/B4/.5 つ/B4/.5 み/A4/.5 こ/G4/.5 む/D4/2"),
      L("さ/C4/.5 め/A4/1 る/G4/.5 ま/E4/.5 で/G4/.5 の/A4/.5 み/C5/.25 じ/C5/.25 か/B4/.5 い/A4/.5 じ/G4/.5 か/E4/.5 ん/G4/2"),
      L("そ/C4/.5 れ/A4/1 で/G4/.5 じゅ/F4/.5 う/E4/.5 ぶ/F4/.5 ん/A4/.5 あ/B4/.5 た/B4/.5 た/G4/.5 ま/E4/.5 る/G4/2"),
      L("こ/A3/.5 こ/F4/1 ろ/E4/.5 の/D4/.5 お/F4/.5 く/A4/.5 の/A4/.5 だ/B4/.5 ん/A4/.5 ろ/G4/1 に/D4/2"),
      L("ち/C4/.5 い/A4/1.5 さ/G4/.5 な/E4/.5 ひ/G4/.5 が/C5/.5 と/B4/1 も/A4/1 る/E4/2")]
END = [L("さ/A4/.5 む/C5/.5 い/E5/1 よ/D5/.5 る/C5/.5 で/A4/1 も/B4/4 R4", 12), L("わ/A4/.5 た/C5/.5 し/D5/1 は/F4/2 だ/B4/.5 れ/A4/.5 か/D5/1 の/B4/2 R4", 12),
       L("あ/C5/.5 か/C5/.5 り/A4/1 に/C5/2 な/B4/2 れ/D5/2 る/C5/4", 12)]
VOC = []
def place(name, lines, off=0.0):
    t = B0[name] * BEATS + off
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((round(t, 6), k, N(p), d))
            t += d
    assert t <= (B0[name] + LEN[name]) * BEATS + 1e-6, (name, t)
place("静か0", Q0); place("サビ0", S0); place("新しい", NV); place("サビ1", S1V); place("新しい2", N2V); place("A倍", AX); place("サビ2", S2V)
place("サビ半", HV); place("A", AV, -1); place("静か", QV); place("A倍2", END)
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
FBFX = [{"type": "filter", "kind": "highpass", "freq": 350, "q": 0.6}, {"type": "plate", "mix": 0.4, "size": 3.4, "tone": -0.15, "predelay": 30, "lowcut": 450}, {"type": "widen", "mix": 0.6}]
BLFX = [{"type": "filter", "kind": "highpass", "freq": 400, "q": 0.6}, {"type": "plate", "mix": 0.36, "size": 3.2, "tone": -0.1, "predelay": 30, "lowcut": 500}, {"type": "widen", "mix": 0.6}]
EPFX = [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.6}, {"type": "plate", "mix": 0.24, "size": 2.4, "tone": -0.2, "predelay": 20, "lowcut": 300}, {"type": "widen", "mix": 0.4}]
SPEC = {"syn": ("シンセ（曲1の右手）", "kfbPulseGlide", "lead", 0.11, SP, 0),
        "syn_bg": ("シンセ（曲1の右手・歌の下）", "kfbPulseGlide", "lead", 0.07, SP, 0),
        "syn_lh": ("シンセ（曲1の左手）", "kfbPulseGlide", "lead", 0.09, SP, 0),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.08, SP, 0),
        "keys_st": ("ソウの鍵盤（刻み）", "kfbSawKeys", "lead", 0.07, SP, 0),
        "bass": ("ベース（曲1の弾き方）", "kfbTailBass", "bass", 0.26, [], 0),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.25, [], 0),
        "fb": ("FM のベル（この曲の色）", None, "fmBell", 0.08, FBFX, 0.4)}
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
        if role == "fb": pan = (0.3, -0.3, 0.12)[vi % 3]
        P = dict(role=f"{name}{vi + 1 if len(voices) > 1 else ''}", instrument=inst, notes=" ".join(out),
                 volume=vol, pan=round(pan, 2), reverb=rv, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
        if patch: P["patch"] = patch
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst, g in GRID.items():
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst,
                      notes="g:" + "".join(g.get(k, ".") if k < CUT * 4 else "." for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="冬の自販機（歌：重音テト・仮）", description="仮: える姉さんの曲 19（名前は歌詞に入れない）。寒い夜、角の明かりであたたかいものを買い、ふるえる小さな子にもうひとつさしだす歌。伴奏は旭さんの曲1の弾き方を写す（夜明けの窓口に似せた）",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False, swing16=0.15,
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
    if x["scene"] in ("静か0", "静か", "サビ半"): mk += "?"
    elif k == "chorus" and x["head"]: mk += "!"
    if up and x["midi"] >= x["prev"] + 5: mk += "/"
    if L_ >= 1.0 and x["scene"] not in ("語り",): mk += "~"
    return mk
remark(path, S, tune)
vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 20, "bridge": 10, "intro": 0, "interlude": 0, "solo": 0, "outro": 0},
             scoop=0.3, slash=0.6, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
dyn = []
base = {"verse": -0.06, "pre": 0.02, "chorus": 0.12, "bridge": -0.14}
for n_, b0, l_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, l_, 2):
        st = (b0 + q) * BEATS; bs = base[k_] + (0.06 if n_ == "ラスサビ" else 0.03 if n_ == "サビ2" else 0)
        dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
js = json.load(open(path)); js["vocals"][0]["dynamics"] = dyn; js["vocals"][0]["debreath"] = 0.5
json.dump(js, open(path, "w"), ensure_ascii=False)
sing_ends(path, S, human=0.5)
