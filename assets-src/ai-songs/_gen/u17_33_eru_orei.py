#!/usr/bin/env python3
# U17-33「お礼の行列」（仮）— える姉さんの曲 17・応援ソング 4（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「順番にあと10曲…辞書と夜明けで別別に似た曲を5曲ずつ…中で姉さん応援ソングを4曲」→ 夜明けに似た曲の3曲め（応援ソング）
# 物語: 「夜明けの窓口」のつづき。今日の窓口は少しへん。頼みごとじゃなく、小さなお礼をかかえて、みんなが並んでいる。
#   いちばん前は小さな子（クレヨンの絵・まいごの日のお礼）、となりのおじいさん（みかん）、仕事の仲間（手書きのメモ）、パン屋の娘（プリン）。
#   頼まれるばかりの毎日が、ほんとはだれかの今日をささえていた。最後に並んでいたのは、鏡にうつる疲れた顔のわたし。
#   小さな声で「いつもありがとう」。受けとる光を、またあしたもくばろう。窓口の明かりを今日もともして。
# 夜明けの窓口に似せる所: 伴奏の右手・左手・ベース・ドラムを曲1の弾き方で写す（song1_expr）・サビのドラムは曲1の型そのまま（夜明けと同じ）・
#   同じ音色の組・短調の VI–VII–i（ト短調）とサビの変ロ長調・曲1の右手を前に出すドロップ・窓口という舞台
# 夜明けと変える所: テンポ 138・始まりと終わりは窓口の呼び鈴「チン」（数式で作った音を別のステムで足す: tools/sfx/desk_bell.py）・
#   Aメロと語りはブレイクビート・3小節の句のサビ・半分の速さのサビのあとで全員止まる・この曲の色はマレット（kfbProMallet）
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1371 --skeleton）から。始まり方・ノリは、ほかの曲と同じにならないよう決めなおした
# 旋律の芯: 同じ音をくり返してから大きく跳ぶ（A・B2）。崩し: 高い所から下りるサビ（ありがとうが ならぶ）・3小節の句
# 上がる音（キュイーン）は使わない。声: ウィスパー（1曲通して1種類）
# 使い方: python3 assets-src/ai-songs/_gen/u17_33_eru_orei.py 出力.json
import sys, json, random, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
from song1_expr import Song1, chord

BPM = 138; BEATS = 4
random.seed(1233)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s.replace("Bb", "A#").replace("Eb", "D#")[:-1]) + 12 * (int(s[-1]) + 1)
KEY = [7, 9, 10, 0, 2, 3, 5]                                  # ト短調（変ロ長調と同じ音）

SC = [("ベル", 1, "intro"), ("ドロップ", 8, "interlude"), ("サビ0", 12, "chorus"), ("A", 10, "verse"), ("静か", 10, "bridge"), ("新しい", 12, "pre"),
      ("サビ1", 8, "chorus"), ("B", 8, "pre"), ("語り", 8, "verse"), ("サビ2", 12, "chorus"), ("サビ半", 8, "chorus"), ("止まる", 1, "interlude"),
      ("B2", 8, "pre"), ("新しい2", 12, "pre"), ("ラスサビ", 16, "chorus"), ("フック", 8, "outro")]
LEN = dict((n, l) for n, l, _ in SC)
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 142, TOTAL
CH = {}
def setch(name, seq):
    for i in range(LEN[name]): CH[B0[name] + i] = seq[i % len(seq)]
C3 = ["Ebmaj9", "F6", "Bbmaj7", "Cm9", "F6", "Gm9", "Ebmaj9", "F6", "Dm7"]
P_C = ["Ebmaj9", "F6", "Dm7", "Gm9", "Cm9", "F7sus4", "Bbmaj7", "D7"]
setch("ベル", ["Gm9"]); setch("ドロップ", ["Gm9", "Ebmaj7", "F6", "Dm7"]); setch("サビ0", C3 + ["Cm9", "D7sus4", "D7"])
setch("A", ["Gm9", "Gm9/F", "Ebmaj7", "D7sus4", "Gm9", "Gm9/F", "Ebmaj7", "D7sus4", "Cm9", "D7sus4"])
setch("静か", ["Ebmaj7", "Ebmaj7", "Dm7", "Dm7", "Gm9", "Cm9", "Cm9", "Bbmaj7", "F6", "F6"])
setch("新しい", ["Bbmaj7", "F/A", "Gm9", "Dm7", "Ebmaj7", "Bb/D", "Cm9", "F7sus4", "Bbmaj7", "F/A", "Ebmaj7", "F7sus4"])
setch("サビ1", P_C); setch("B", ["Cm9", "Dm7", "Ebmaj7", "F6", "Cm9", "Dm7", "Ebmaj7", "D7sus4"])
setch("語り", ["Gm9", "Cm9", "F6", "Bbmaj7", "Ebmaj7", "Am7b5", "D7sus4", "D7"]); setch("サビ2", C3 + ["Cm9", "F7sus4", "Bbmaj7"])
setch("サビ半", ["Ebmaj7", "Ebmaj7", "F6", "F6", "Dm7", "Dm7", "Gm9", "Gm9"]); setch("止まる", ["D7sus4"])
setch("B2", ["Cm9", "Dm7", "Ebmaj7", "F6", "Cm9", "Dm7", "Ebmaj7", "F7sus4"])
setch("新しい2", ["Bbmaj7", "F/A", "Gm9", "Dm7", "Ebmaj7", "Bb/D", "Cm9", "F7sus4", "Ebmaj7", "F6", "Gm9", "D7sus4"])
setch("ラスサビ", P_C); setch("フック", ["Gm9", "Ebmaj7", "F6", "Dm7", "Gm9", "Ebmaj7", "F6", "Gm9"])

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
MAL = ((0, 0.75, 2), (0.5, 1.5, 3), (0, 2, 2.75), (1, 2.5, 3.5))
def mallet(bar, k=0, vel=60):                                                # この曲の色: マレット（木の鍵盤）。ささやかなお礼の品のように、和音を軽く
    r, ct, bs = chord(CH[bar]); ps = sorted({67 + ((t - 67) % 12) for t in ct})
    for j, o in enumerate(MAL[k % 4]): addv("mal", [(bar * 4 + o, 0.7, ps[(j + k) % len(ps)], vel - j * 4, "'")])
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
def brk(bar, var=0, soft=False):                                            # ブレイクビート（Aメロ・語り）
    t0 = bar * 4
    for o in ((0, 1.25, 2.5) if var % 2 == 0 else (0, 0.75, 2.5, 3.25)): hit("kick", t0 + o, "X" if o == 0 else "x")
    for o in (1, 2.75): hit("snare", t0 + o, "x" if soft else "X")
    hit("snare", t0 + 3.5, "o")
    for k in range(16):
        if k % 4 != 3: hit("hihat", t0 + k * 0.25, ("x" if k % 4 == 0 else "o") if soft else ("X" if k % 4 == 2 else "x" if k % 2 == 0 else "o"))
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
# ベル: 窓口の呼び鈴「チン」だけ（別のステム）
# ドロップ: 曲1の右手を前に（13〜20）、曲1のドラム（夜明けと同じ型）
def drop(name, start=0, n=None):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, n or LEN[name], start)):
        bb = b + i; cp("R", "syn", bb, src); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); cpdrums(bb, src)
        keys_stab(bb, vel=70, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
    crash(b)
drop("ドロップ"); crash(B0["ドロップ"] + 4); fill(B0["ドロップ"] + 7, 2)
# サビ: 曲1の右手（13〜20・歌の下）・左手・ベース・ドラム（曲1の型そのまま）。鍵盤ののばしと刻み
def chorus(name, heavy=False, mal=False):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, LEN[name])):
        bb = b + i
        cp("R", "syn_bg", bb, src, vs=0.85); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); cpdrums(bb, src)
        keys_pad(bb, vel=60 + (i % 3) * 3, mark="<" if i % 3 == 0 else "", oct_=12 if heavy else 0)
        keys_stab(bb, vel=64, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
        if mal and i % 2 == 1: mallet(bb, i, 54)
        if heavy:
            kn = 28 + (chord(CH[bb])[2] - 7) % 12 + 3
            for o in (0, 2): addv("hkick", [(bb * 4 + o, 0.9, kn, 108 if o == 0 else 96, "")])
    crash(b)
chorus("サビ0"); crash(B0["サビ0"] + 6); fill(B0["サビ0"] + 11, 1)
# A: いちばん前は小さな子。ブレイクビートを小さく、ベースと左手（5〜8）、マレットがお礼の品のように
b = B0["A"]
for i, src in enumerate(srcs(SPARSE, 10)):
    bb = b + i; brk(bb, i, soft=True); cp("B", "bass", bb, src, vs=0.9); cp("L", "syn_lh", bb, src, vs=0.85)
    if i % 2 == 1: mallet(bb, i, 56)
crash(b); fill(b + 9, 3)
# 静か: 受けとるたび胸があたたかい。ソウの鍵盤ののばしと左手（1〜4）とマレットだけ。6小節目からベース
b = B0["静か"]
for i, src in enumerate(srcs(INTRO, 10)):
    bb = b + i; keys_pad(bb, vel=54, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", bb, src, vs=0.85); mallet(bb, i, 52)
    if i >= 5: cp("B", "bass", bb, srcs(SPARSE, 4)[i % 4], vs=0.8)
fill(b + 9, 1)
# 新しい: お礼の行列。ブレイクビート、ベースは曲1（9〜12）、左手、右手は高い所だけ、マレット
b = B0["新しい"]
for i, src in enumerate(srcs(MID, 12)):
    bb = b + i; brk(bb, i); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, src, vs=0.9)
    if i >= 4: cp("R", "syn_bg", bb, srcs(SPARSE, 4)[i % 4], vs=0.6, lo=74)
    if i % 3 == 0: mallet(bb, i, 56)
crash(b); crash(b + 8); fill(b + 11, 2)
chorus("サビ1"); fill(B0["サビ1"] + 7, 5)
# B: 頼まれるばかりの毎日が。ソウの鍵盤ののばし（じわっと）・左手・ベース（9〜12）、曲1のキックとスネア
b = B0["B"]
for i, src in enumerate(srcs(MID, 8)):
    bb = b + i; keys_pad(bb, vel=56 + i * 3, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src, vs=0.9)
    cpdrums(bb, src, keep=("kick", "snare") if i < 4 else ("kick", "snare", "hihat"))
    if i >= 4: cp("R", "syn_bg", bb, src, vs=0.7)
fill(b + 7, 3)
# 語り: お礼の品を早口で。ブレイクビート、ベースは曲1の細かい弾き方、右手は高い所だけ
b = B0["語り"]
for i, src in enumerate(srcs(DENSE, 8)):
    bb = b + i; brk(bb, i); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, srcs(MID, 4)[i % 4], vs=0.8)
    if i % 2 == 0: cp("R", "syn_bg", bb, srcs(SPARSE, 4)[i % 4], vs=0.6, lo=74)
    if i % 2 == 1: mallet(bb, i, 58)
fill(b + 7, 1)
chorus("サビ2", heavy=True, mal=True); crash(B0["サビ2"] + 6); fill(B0["サビ2"] + 11, 3)
# サビ（半分の速さ）: こんなに愛されてた。キックは1拍め、スネアは3拍めだけ。鍵盤ののばしと左手（21〜24）、ベースはのばす
b = B0["サビ半"]
for i, src in enumerate(srcs(END, 8)):
    bb = b + i; keys_pad(bb, vel=60, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", bb, src, vs=0.9)
    hit("kick", bb * 4, "X"); hit("snare", bb * 4 + 2, "X")
    for k in range(4): hit("hihat", bb * 4 + k, "x")
    r, ct, bs = chord(CH[bb]); bn = 36 + bs - (12 if bs > 7 else 0); addv("bass", [(bb * 4, 3.8, bn, 74, ">")])
    if i % 2 == 1: mallet(bb, i, 54)
crash(b)
# 止まる: 全員止まる（息をのむ）。鍵盤だけ少し残る
keys_pad(B0["止まる"], vel=44, d=2, mark=">")
# B2: 最後に並んでいたのは。左手とベースだけ → 後半にソウの鍵盤、ブレイクビートを小さく
b = B0["B2"]
for i, src in enumerate(srcs(MID, 8, 2)):
    bb = b + i; cp("L", "syn_lh", bb, src, vs=0.85); cp("B", "bass", bb, src, vs=0.85)
    if i >= 4: keys_pad(bb, vel=54 + i * 2, mark="<"); brk(bb, i, soft=True)
fill(b + 7, 4)
# 新しい2: 鏡の自分にありがとう。小節のまん中から入る歌の下で、ブレイクビートと曲1の左手・ベース、マレット
b = B0["新しい2"]
for i, src in enumerate(srcs(SPARSE, 12)):
    bb = b + i; brk(bb, i, soft=i < 6); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, src, vs=0.9)
    if i % 2 == 0: mallet(bb, i, 56)
    if i >= 8: cp("R", "syn_bg", bb, srcs(MID, 4)[i % 4], vs=0.65, lo=72)
crash(b + 6); fill(b + 11, 2)
chorus("ラスサビ", heavy=True, mal=True); crash(B0["ラスサビ"] + 8); fill(B0["ラスサビ"] + 15, 1)
# フック: 曲1の右手を前に。最後の小節は窓口の呼び鈴「チン」（別のステム）で終わる
drop("フック", 0, 7)
b = B0["フック"] + 7
addv("keys", [(b * 4, 3.5, p, 60, ">") for p in (55, 58, 62, 65)]); addv("syn_lh", [(b * 4, 3.5, p, 70, ">") for p in (43, 50, 58)]); addv("bass", [(b * 4, 3.5, 31, 80, ">")]); crash(b)

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
C0 = [L("きょ/Bb4/.5 う/Bb4/.5 の/G4/1 ま/Bb4/.5 ど/C5/.5 ぐ/D5/.5 ち/C5/.5 は/A4/1 す/A4/.5 こ/C5/.5 し/F5/1 R1 へ/D5/1 ん/D5/3", 12),
      L("R1 た/G4/.5 の/G4/.5 み/C5/.5 ご/Bb4/.5 と/G4/.5 じゃ/Eb4/.5 な/F4/1 く/A4/1 て/C5/2 R4", 12),
      L("ち/Bb4/.5 い/Bb4/.5 さ/G4/.5 な/Bb4/.5 お/C5/.5 れ/D5/.5 い/C5/.5 を/Bb4/.5 か/A4/1 か/C5/1 え/F5/2 R4", 12),
      L("R1 み/G4/.5 ん/G4/.5 な/C5/.5 が/Bb4/.5 な/G4/.5 ら/Eb4/.5 ん/D4/1 で/G4/1 る/A4/2 R4", 12)]
AV = [L("い/D4/.5 ち/D4/.5 ば/D4/.5 ん/D4/.5 ま/Bb4/1 え/A4/.5 は/G4/.5 ち/F4/.5 い/F4/.5 さ/F4/.5 な/G4/.5 こ/A4/2"),
      L("ク/Eb4/.5 レ/Eb4/.5 ヨ/Eb4/.5 ン/Eb4/.5 の/C5/1 え/Bb4/.5 を/G4/.5 さ/A4/.5 し/A4/.5 だ/G4/.5 し/D4/.5 て/G4/2"),
      L("あ/D4/.5 の/D4/.5 と/D4/.5 き/D4/.5 は/Bb4/2 あ/A4/.5 り/G4/.5 が/F4/.5 と/G4/.5 う/A4/2"),
      L("ま/Eb4/.5 い/Eb4/.5 ご/Eb4/.5 の/Eb4/.5 ひ/C5/1 を/Bb4/1 お/A4/.5 ぼ/G4/.5 え/A4/.5 て/C5/.5 る/A4/2"),
      L("わ/C4/.5 た/C4/.5 し/C4/.5 は/C4/.5 も/G4/1 う/Eb4/1 わ/D4/.5 す/G4/.5 れ/A4/.5 て/C5/.5 た/A4/.5 の/G4/.5 に/A4/1")]
QV = [L("ひ/G4/.5 と/G4/.5 つ/Bb4/1 ひ/G4/.5 と/G4/.5 つ/Bb4/1 う/C5/.5 け/Bb4/.5 と/G4/.5 る/Eb4/.5 た/F4/.5 び/G4/1.5 "
        "む/A4/.5 ね/A4/.5 の/F4/1 お/D4/.5 く/F4/.5 が/A4/1 あ/C5/.5 た/A4/.5 た/F4/.5 か/D4/.5 い/F4/2 R4", 20),
      L("わ/G4/.5 た/G4/.5 し/Bb4/.5 が/G4/.5 く/Eb4/.5 ば/F4/.5 る/G4/1 ち/C5/.5 い/Bb4/.5 さ/G4/.5 な/Eb4/.5 ひ/D4/.5 か/Eb4/.5 り/G4/.5 が/Bb4/.5 "
        "わ/D5/.5 た/C5/.5 し/Bb4/.5 に/A4/.5 め/Bb4/1 ぐ/C5/1 る/A4/4 R4", 20)]
NV = [L("つ/F4/.5 ぎ/G4/.5 は/Bb4/2 と/A4/.5 な/Bb4/.5 り/C5/.5 の/D5/.5 お/C5/.5 じ/A4/.5 い/F4/.5 さ/A4/.5 ん/C5/2", 9),
      L("R.5 ふ/D5/.5 く/D5/.5 ろ/Bb4/.5 あ/A4/.5 ふ/G4/.5 れ/A4/.5 る/Bb4/.5 み/A4/1 か/F4/1 ん/D4/2"),
      L("そ/Bb4/.5 の/Bb4/.5 つ/G4/.5 ぎ/Bb4/.5 は/C5/1 し/Bb4/.5 ご/G4/.5 と/F4/.5 の/F4/.5 な/D4/.5 か/F4/.5 ま/Bb4/2"),
      L("R.5 て/G4/.5 が/G4/.5 き/Eb4/.5 の/G4/.5 メ/C5/.5 モ/Bb4/.5 を/G4/.5 く/F4/1 れ/Bb4/1 た/C5/2"),
      L("パ/D5/.5 ン/D5/.5 や/Bb4/.5 の/F4/.5 む/F4/.5 す/G4/.5 め/A4/.5 は/Bb4/.5 あ/C5/.5 ま/A4/.5 い/F4/.5 プ/F4/.5 リ/A4/.5 ン/C5/1.5"),
      L("R.5 み/G4/.5 ん/G4/.5 な/Bb4/.5 え/Eb5/1 が/D5/.5 お/C5/.5 で/Bb4/.5 な/C5/.5 ら/Eb5/1 ぶ/F5/2")]
ARI1 = L("あ/F5/.5 り/Eb5/.5 が/D5/.5 と/C5/.5 う/Bb4/.5 が/G4/.5 R.5 な/G4/.5 ら/A4/1 ぶ/C5/3")
ARI2 = L("あ/F5/.5 り/D5/.5 が/C5/.5 と/A4/.5 う/G4/.5 が/F4/.5 R.5 な/F4/.5 ら/G4/1 ぶ/Bb4/3")
S1V = [ARI1, ARI2, L("い/Eb5/.5 つ/D5/.5 の/C5/.5 ま/Bb4/.5 に/G4/.5 か/G4/.5 わ/Bb4/.5 た/C5/.5 し/Bb4/.5 の/G4/.5 ま/F4/.5 え/Eb4/.5 に/F4/2"),
       L("な/D5/.5 が/C5/.5 い/Bb4/1 な/D5/.5 が/C5/.5 い/A4/1 れ/F#4/1 つ/A4/2 R1")]
BV = [L("た/G4/.5 の/G4/.5 ま/C5/1.5 れ/Bb4/.5 る/G4/.5 ば/Eb4/.5 か/G4/.5 り/Bb4/.5 の/A4/.5 ま/F4/.5 い/F4/.5 に/A4/.5 ち/C5/.5 が/A4/1.5", 9),
      L("R.5 ほ/G4/.5 ん/G4/.5 と/Bb4/.5 は/Eb5/2 こ/D5/.5 ん/C5/.5 な/A4/.5 に/C5/2.5"),
      L("R.5 だ/G4/.5 れ/G4/.5 か/C5/.5 の/Bb4/2 きょ/A4/.5 う/F4/.5 を/A4/3"),
      L("R.5 さ/Bb4/.5 さ/Bb4/.5 え/G4/.5 て/Bb4/2 い/A4/1 た/G4/2", 7)]
TV = [L("ど/D5/.25 ん/D5/.25 ぐ/Bb4/.25 り/G4/.25 ひ/A4/.5 と/Bb4/.5 つ/D5/1 R1 お/C5/.25 り/C5/.25 が/G4/.25 み/Eb4/.25 の/G4/.5 つ/Bb4/.5 る/C5/1 R1"),
      L("しゃ/C5/.25 し/C5/.25 ん/A4/.5 い/F4/.25 ち/F4/.25 ま/A4/.25 い/C5/.25 R2 は/D5/.5 な/Bb4/.5 の/F4/.5 た/A4/.5 ね/Bb4/2"),
      L("あ/Bb4/.25 ま/Bb4/.25 い/G4/.5 プ/Eb4/.25 リ/G4/.25 ン/Bb4/.25 と/C5/.25 R2 み/C5/.5 か/A4/.5 ん/G4/.5 の/Eb4/.5 や/G4/.5 ま/A4/1.5"),
      L("ま/A4/.25 ど/A4/.25 ぐ/C5/.25 ち/A4/.25 の/G4/.5 つ/A4/.5 く/D5/.5 え/C5/.5 が/A4/1 あ/F#4/.5 ふ/A4/.5 れ/C5/.5 そ/D5/.5 う/A4/2")]
S2V = [L("あ/G4/.5 り/Bb4/.5 が/D5/1 と/C5/.5 う/Bb4/.5 が/G4/1 な/A4/1 ら/C5/1 ぶ/F5/2 R4", 12),
       L("あ/G4/.5 り/Bb4/.5 が/Eb5/1 と/D5/.5 う/C5/.5 が/G4/1 な/A4/1 ら/C5/1 ぶ/D5/2 R4", 12),
       L("こ/G4/.5 と/G4/.5 ば/Bb4/.5 の/D5/.5 ひ/C5/.5 と/Bb4/.5 つ/G4/1 ひ/A4/.5 と/A4/.5 つ/C5/.5 が/F5/2.5 R4", 12),
       L("わ/G4/.5 た/G4/.5 し/Eb5/1 を/D5/1 あ/C5/1 た/Bb4/1 た/C5/1 め/Eb5/2 る/D5/4", 12)]
HV = [L("ね/G4/1 え/G4/1 わ/G4/1 た/Eb5/1 し/D5/4 R4 R4", 16), L("こ/F4/1 ん/F4/1 な/F4/1 に/D5/1 あ/C5/1 い/A4/1 さ/F4/1 れ/A4/1 て/Bb4/2 た/A4/2 R4", 16)]
B2V = [L("さ/G4/.5 い/G4/.5 ご/G4/.5 に/G4/.5 な/Eb5/1 ら/D5/.5 ん/C5/.5 で/A4/.5 い/F4/.5 た/A4/.5 の/C5/.5 は/A4/2"),
       L("か/G4/.5 が/G4/.5 み/G4/.5 に/G4/.5 う/Eb5/2 つ/C5/1 る/A4/3"),
       L("つ/G4/.5 か/G4/.5 れ/G4/.5 た/G4/.5 か/Eb5/2 お/D5/1 の/A4/3"),
       L("R2 わ/G4/1 た/Bb4/1 し/C5/4")]
N2V = [L("R2 ち/F4/.5 い/F4/.5 さ/Bb4/.5 な/D5/.5 こ/C5/.5 え/A4/.5 で/F4/1 つ/A4/.5 ぶ/C5/.5 や/A4/.5 く/F4/.5"),
       L("R2 い/D5/.5 つ/D5/.5 も/Bb4/1 あ/A4/.5 り/F4/.5 が/D4/.5 と/F4/.5 う/A4/2"),
       L("R2 よ/G4/.5 く/Bb4/.5 つ/Eb5/1 づ/D5/.5 け/C5/.5 て/Bb4/.5 る/F4/.5 ね/Bb4/2"),
       L("R2 ほ/G4/.5 ん/G4/.5 と/C5/.5 う/Bb4/.5 に/G4/.5 え/Bb4/.5 ら/C5/1 い/Eb5/1 よ/C5/1"),
       L("R2 か/G4/.5 が/G4/.5 み/Bb4/.5 の/Eb5/.5 わ/D5/.5 た/C5/.5 し/A4/1 が/C5/2"),
       L("R2 す/D5/.5 こ/C5/.5 し/Bb4/1 ほ/A4/.5 ほ/G4/.5 え/A4/1 む/D4/2")]
LV = [ARI1, ARI2, L("わ/Eb5/.5 た/D5/.5 し/C5/.5 の/Bb4/.5 ま/G4/1 え/Bb4/1 に/C5/1 も/Eb5/3"),
      L("わ/D5/.5 た/C5/.5 し/Bb4/.5 の/A4/.5 う/Bb4/1 し/C5/1 ろ/A4/1 に/F#4/1 も/A4/2"),
      L("う/F5/.5 け/Eb5/.5 と/D5/.5 る/C5/.5 ひ/Bb4/1 か/G4/1 り/A4/1 を/C5/3"),
      L("ま/F5/.5 た/D5/.5 あ/C5/.5 し/A4/.5 た/F4/.5 も/A4/.5 く/C5/.5 ば/A4/.5 ろ/G4/1 う/Bb4/3"),
      L("ま/Eb5/.5 ど/D5/.5 ぐ/C5/.5 ち/Bb4/.5 の/G4/1 あ/Bb4/.5 か/C5/.5 り/Bb4/1 を/C5/3"),
      L("きょ/D5/.5 う/C5/.5 も/Bb4/1 と/A4/.5 も/Bb4/.5 し/D5/1 て/D5/4")]
VOC = []
def place(name, lines, off=0.0):
    t = B0[name] * BEATS + off
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((round(t, 6), k, N(p), d))
            t += d
    assert t <= (B0[name] + LEN[name]) * BEATS + 1e-6, (name, t)
place("サビ0", C0); place("A", AV); place("静か", QV); place("新しい", NV, -1); place("サビ1", S1V); place("B", BV, -1); place("語り", TV)
place("サビ2", S2V); place("サビ半", HV); place("B2", B2V); place("新しい2", N2V); place("ラスサビ", LV)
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
MLFX = [{"type": "filter", "kind": "highpass", "freq": 200, "q": 0.6}, {"type": "plate", "mix": 0.26, "size": 2.4, "tone": -0.1, "predelay": 20, "lowcut": 350}, {"type": "widen", "mix": 0.4}]
BLFX = [{"type": "filter", "kind": "highpass", "freq": 400, "q": 0.6}, {"type": "plate", "mix": 0.36, "size": 3.2, "tone": -0.1, "predelay": 30, "lowcut": 500}, {"type": "widen", "mix": 0.6}]
EPFX = [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.6}, {"type": "plate", "mix": 0.24, "size": 2.4, "tone": -0.2, "predelay": 20, "lowcut": 300}, {"type": "widen", "mix": 0.4}]
SPEC = {"syn": ("シンセ（曲1の右手）", "kfbPulseGlide", "lead", 0.11, SP, 0),
        "syn_bg": ("シンセ（曲1の右手・歌の下）", "kfbPulseGlide", "lead", 0.07, SP, 0),
        "syn_lh": ("シンセ（曲1の左手）", "kfbPulseGlide", "lead", 0.09, SP, 0),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.08, SP, 0),
        "keys_st": ("ソウの鍵盤（刻み）", "kfbSawKeys", "lead", 0.07, SP, 0),
        "bass": ("ベース（曲1の弾き方）", "kfbTailBass", "bass", 0.26, [], 0),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.25, [], 0),
        "mal": ("マレット（この曲の色）", "kfbProMallet", "keys", 0.08, MLFX, 0.3)}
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
        if role == "mal": pan = (0.26, -0.26, 0.1)[vi % 3]
        P = dict(role=f"{name}{vi + 1 if len(voices) > 1 else ''}", instrument=inst, patch=patch, notes=" ".join(out),
                 volume=vol, pan=round(pan, 2), reverb=rv, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst, g in GRID.items():
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst,
                      notes="g:" + "".join(g.get(k, ".") if k < CUT * 4 else "." for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="お礼の行列（歌：重音テト・仮）", description="仮: える姉さんの曲 17・応援ソング 4（名前は歌詞に入れない）。夜明けの窓口のつづき。頼みごとではなくお礼をかかえた人たちが並び、最後に鏡の自分にありがとうを言う歌。伴奏は旭さんの曲1の弾き方を写す",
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
teto_voice(path, "whisper")
def tune(x):
    mk = ""; k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
    if x["scene"] in ("静か", "サビ半", "B2"): mk += "?"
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
