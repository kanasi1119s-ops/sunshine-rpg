#!/usr/bin/env python3
# U17-31「観覧車のてっぺん」（仮）— える姉さんの曲 15（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「順番にあと10曲…辞書と夜明けで別別に似た曲を5曲ずつ…」→ 夜明けに似た曲の2曲め
# 物語: 休みの日に、ひとりで観覧車にのる。ドアがとじて地面が遠くなり、今日はだれの電話も鳴らない。空のいちばん高い所へゆるやかにのぼると、
#   なやみも町も小さくなる。いつもの駅、仕事場の窓、自分の部屋のベランダ。毎日運んだたくさんの頼みは、ぜんぶあの町においてきた。
#   今はだれのわたしでもない。となりの窓で子どもが手をふり、自分のために笑う。いちばん上の十五秒。ここで少しだけ泣いてもいい。
#   おりたらまたいつものわたし。それでいい。空の色を胸に持ちかえる。
# 夜明けの窓口に似せる所: 伴奏の右手・左手・ベース・ドラムを曲1の弾き方で写す（song1_expr）・同じ音色の組・短調の VI–VII–i（ニ短調）・
#   曲1の右手を前に出すドロップ・2回目からの重いサビ
# 夜明けと変える所: テンポ 120・始まりと終わりはベースだけ・ノリははねる16分のあと乗り（Aは2ステップ）・サビは3小節の句・
#   いちばん高い F5 は「うえの」の1回だけ・この曲の色はガラスのベル（kfbOdinGlassybell）
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1331 --skeleton）を短くした。旋律の芯は「6度以上の跳び上がりでのばす」（くじの崩しから。
#   くじの芯「2音を間をあけてくり返す」は忘れものの棚と同じなので使わない）
# 上がる音（キュイーン）は使わない。声: クリア（1曲通して1種類）
# 使い方: python3 assets-src/ai-songs/_gen/u17_31_eru_kanransha.py 出力.json
import sys, json, random, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
from song1_expr import Song1, chord

BPM = 120; BEATS = 4
random.seed(1231)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s.replace("Bb", "A#").replace("Eb", "D#")[:-1]) + 12 * (int(s[-1]) + 1)
KEY = [2, 4, 5, 7, 9, 10, 0]                                  # ニ短調

SC = [("始まり", 2, "intro"), ("A0", 8, "verse"), ("サビ1", 10, "chorus"), ("A", 8, "verse"), ("サビ2", 12, "chorus"), ("B", 12, "pre"),
      ("上", 4, "bridge"), ("A倍", 10, "verse"), ("語り", 8, "verse"), ("サビ3", 12, "chorus"), ("ドロップ", 6, "interlude"), ("B2", 8, "pre"),
      ("ドロップ2", 4, "interlude"), ("ラスサビ", 12, "chorus"), ("終わり", 6, "outro")]
LEN = dict((n, l) for n, l, _ in SC)
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 122, TOTAL
CH = {}
def setch(name, seq):
    for i in range(LEN[name]): CH[B0[name] + i] = seq[i % len(seq)]
setch("始まり", ["Dm9"]); setch("A0", ["Dm9", "Bbmaj7", "C6", "Am7", "Dm9", "Bbmaj7", "Gm9", "A7sus4"])
setch("サビ1", ["Bbmaj9", "C6", "Am7", "Dm9", "F/C", "Gm9", "C6", "Fmaj7", "A7sus4", "A7"]); setch("A", ["Dm9", "Dm9/C", "Bbmaj7", "A7sus4"])
setch("サビ2", ["Bbmaj9", "C6", "Am7", "Dm9", "Gm9", "C6", "Fmaj7", "Fmaj7/E", "Dm9", "Bbmaj9", "Gm9", "A7sus4"]); setch("B", ["Gm9", "Am7", "Bbmaj7", "C6"])
setch("上", ["Fmaj7", "C/E", "Dm9", "C6"]); setch("A倍", ["Dm9", "Bbmaj7", "C6", "Am7", "Dm9", "Gm9", "Bbmaj7", "C6", "A7sus4", "A7"])
setch("語り", ["Dm9", "Gm9", "C6", "Fmaj7", "Bbmaj7", "Em7b5", "A7sus4", "A7"])
setch("サビ3", ["Bbmaj9", "C6", "Dm9", "Gm9", "C6", "Fmaj7", "Bbmaj9", "C6", "Am7", "Gm9", "A7sus4", "A7"])
setch("ドロップ", ["Dm9", "Bbmaj7", "C6", "Dm9", "Bbmaj7", "A7sus4"]); setch("B2", ["Gm9", "Am7", "Bbmaj7", "C6"]); setch("ドロップ2", ["Dm9", "Bbmaj7", "C6", "A7"])
setch("ラスサビ", ["Bbmaj9", "C6", "Dm9", "Gm9", "C6", "Fmaj7", "Bbmaj9", "C6", "Am7", "Gm9", "A7sus4", "Dm9"]); setch("終わり", ["Dm9", "Dm9", "Bbmaj7", "Bbmaj7", "Dm9", "Dm9"])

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
BELL = ((0, 1.5, 2.75), (0.5, 2, 3.5), (1, 2.5), (0, 0.75, 3))
def bell(bar, k=0, vel=60):                                                  # この曲の色: ガラスのベル（観覧車の光・ゴンドラの窓）。和音の高い音をまばらに
    r, ct, bs = chord(CH[bar]); ps = sorted({81 + ((t - 81) % 12) for t in ct})
    for j, o in enumerate(BELL[k % 4]): addv("bell", [(bar * 4 + o, 1.2, ps[(j * 2 + k) % len(ps)], vel - j * 5, "")])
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
# 始まり: ベースだけ（曲1の5〜6）
b = B0["始まり"]
for i, src in enumerate((5, 6)): cp("B", "bass", b + i, src, vs=0.9)
# A0: 観覧車にのる。ベースと曲1の左手（5〜8）、3小節目から2ステップを小さく、ガラスのベルがまばら
b = B0["A0"]
for i, src in enumerate(srcs(SPARSE, 8, 2)):
    bb = b + i; cp("B", "bass", bb, src, vs=0.9); cp("L", "syn_lh", bb, src, vs=0.8)
    if i >= 2: twostep(bb, i, soft=True)
    if i % 2 == 1: bell(bb, i, 54)
fill(b + 7, 2)
# サビ: 曲1の右手（13〜20・歌の下）・左手・ベース・ドラム。はねる16分のあと乗り。鍵盤ののばしと刻み
def chorus(name, heavy=False, bells=False):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, LEN[name])):
        bb = b + i
        cp("R", "syn_bg", bb, src, vs=0.85); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); cpdrums(bb, src, keep=("hihat",)); bounce(bb, i)
        keys_pad(bb, vel=60 + (i % 3) * 3, mark="<" if i % 3 == 0 else "", oct_=12 if heavy else 0)
        keys_stab(bb, vel=64, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
        if bells and i % 3 == 2: bell(bb, i, 56)
        if heavy:
            kn = 28 + (chord(CH[bb])[2] - 4) % 12
            for o in (0, 2.5): addv("hkick", [(bb * 4 + o, 0.9, kn, 108 if o == 0 else 96, "")])
    crash(b)
chorus("サビ1"); crash(B0["サビ1"] + 5); fill(B0["サビ1"] + 9, 1)
# A: 町が小さく見える。2ステップ、ベースは曲1（9〜12）、左手、右手は高い所だけ
b = B0["A"]
for i, src in enumerate(srcs(MID, 8)):
    bb = b + i; twostep(bb, i); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, src, vs=0.9)
    if i >= 4: cp("R", "syn_bg", bb, srcs(SPARSE, 4)[i % 4], vs=0.6, lo=74)
crash(b); fill(b + 7, 3)
chorus("サビ2", heavy=True); crash(B0["サビ2"] + 4); crash(B0["サビ2"] + 8); fill(B0["サビ2"] + 11, 5)
# B: 夕方の光がガラスに。ソウの鍵盤ののばし、曲1の左手とベース（9〜12）、曲1のキックとスネア、ガラスのベル
b = B0["B"]
for i, src in enumerate(srcs(MID, 12)):
    bb = b + i; keys_pad(bb, vel=54 + i * 2, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src, vs=0.9)
    cpdrums(bb, src, keep=("kick", "snare") if i < 6 else ("kick", "snare", "hihat")); bell(bb, i, 52 + (i % 3) * 3)
    if i >= 8: cp("R", "syn_bg", bb, src, vs=0.7)
fill(b + 11, 1)
# 上: いちばん上の十五秒。ドラムとベースなし。左手（1〜4）とガラスのベル、ソウの鍵盤ののばしだけ
b = B0["上"]
for i, src in enumerate(srcs(INTRO, 4)):
    bb = b + i; cp("L", "syn_lh", bb, src, vs=0.85); bell(bb, i, 60); keys_pad(bb, vel=52, mark="<")
# A（倍の速さ）: 観覧車がまわる。キック4つ・ハット16分、ベースは曲1（13〜20）、左手、右手うすく
b = B0["A倍"]
for i, src in enumerate(srcs(DENSE, 10)):
    bb = b + i; drive(bb); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, srcs(MID, 4)[i % 4], vs=0.9)
    if i >= 2: cp("R", "syn_bg", bb, srcs(SPARSE, 4)[i % 4], vs=0.65, lo=72)
crash(b); crash(b + 5); fill(b + 4, 2); fill(b + 9, 3)
# 語り: 町の名前を早口で。あと乗りのハーフ、ベースは曲1の細かい弾き方、右手は高い所だけ
b = B0["語り"]
for i, src in enumerate(srcs(DENSE, 8)):
    bb = b + i; laid(bb, i); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, srcs(MID, 4)[i % 4], vs=0.8)
    if i % 2 == 0: cp("R", "syn_bg", bb, srcs(SPARSE, 4)[i % 4], vs=0.6, lo=74)
fill(b + 7, 1)
chorus("サビ3", bells=True); crash(B0["サビ3"] + 6); fill(B0["サビ3"] + 11, 2)
# ドロップ: 曲1の右手を前に（13〜18）、はねる16分、鍵盤の刻み
def drop(name, start=0):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, LEN[name], start)):
        bb = b + i; cp("R", "syn", bb, src); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); bounce(bb, i); cpdrums(bb, src, keep=("hihat",))
        keys_stab(bb, vel=70, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
    crash(b)
drop("ドロップ"); fill(B0["ドロップ"] + 5, 4)
# B2: ゴンドラがおりてくる。B より楽器を少なく（左手とベース・2ステップを小さく）、ベルは2小節に1回
b = B0["B2"]
for i, src in enumerate(srcs(MID, 8, 2)):
    bb = b + i; cp("L", "syn_lh", bb, src, vs=0.9); cp("B", "bass", bb, src, vs=0.85); twostep(bb, i, soft=True)
    if i % 2 == 0: bell(bb, i, 54)
    if i >= 4: keys_pad(bb, vel=54 + i * 2, mark="<")
fill(b + 7, 3)
drop("ドロップ2", 4); fill(B0["ドロップ2"] + 3, 5)
chorus("ラスサビ", heavy=True, bells=True); crash(B0["ラスサビ"] + 6); fill(B0["ラスサビ"] + 5, 1)
# 終わり: 始まりと同じ、ベースだけにもどる（はじめの2小節は左手と右手がほどける）
b = B0["終わり"]
for i, src in enumerate((21, 22, 5, 6, 5, 6)):
    bb = b + i; cp("B", "bass", bb, src, vs=0.9 - max(0, i - 3) * 0.08)
    if i < 2: cp("L", "syn_lh", bb, src, vs=0.8 - i * 0.15); cp("R", "syn_bg", bb, src, vs=0.6 - i * 0.15, lo=72); bell(bb, i, 50 - i * 6)

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
A0V = [L("や/A3/.5 す/A3/.5 み/F4/1.5 の/E4/.5 ひ/D4/.5 に/E4/.5 R.5 ひ/F4/.5 と/G4/.5 り/A4/.5 で/G4/.5 の/F4/.5 る/D4/2", 9),
       L("R.5 ち/C4/.5 い/A4/1.5 さ/G4/.5 な/E4/.5 ゴ/E4/.5 ン/G4/.5 ド/A4/.5 ラ/G4/.5 ゆ/E4/.5 れ/C4/.5 る/E4/1.5"),
       L("R.5 ド/D4/.5 ア/A4/1.5 が/A4/.5 と/F4/.5 じ/G4/.5 て/A4/.5 じ/F4/.5 め/F4/.5 ん/D4/.5 が/F4/.5 と/A4/.5 お/G4/.5 く/F4/.5"),
       L("R.5 きょ/G4/.5 う/G4/.5 は/Bb4/.5 だ/A4/.5 れ/G4/.5 の/F4/1 で/E4/.5 ん/E4/.5 わ/D4/.5 も/E4/.5 な/G4/.5 ら/E4/.5 な/D4/.5 い/E4/.5")]
CH1 = [L("そ/F4/.5 ら/D5/2 の/C5/.5 い/Bb4/.5 ち/A4/.5 ば/G4/.5 ん/A4/.5 た/C5/1 か/A4/.5 い/G4/1.5 と/E4/.5 こ/A4/2 ろ/G4/.5 へ/E4/1 "
           "ゆ/A4/.5 る/A4/.5 や/C5/.5 か/A4/.5 に/F4/2 の/G4/1 ぼ/A4/1 る/F4/2", 20),
       L("な/D4/.5 や/Bb4/2 み/A4/.5 も/G4/1 ま/G4/.5 ち/A4/.5 も/C5/1 R2 ち/A4/.5 い/C5/.5 さ/E5/1 く/C5/2 な/D5/1.5 る/E5/2.5 R4", 20)]
AV = [L("R2 み/A4/.5 え/A4/.5 る/F4/.5 よ/A4/.5 い/C5/.5 つ/A4/.5 も/G4/.5 の/F4/.5 え/E4/.5 き/F4/.5 が/D4/1"),
      L("R2 し/D5/.5 ご/C5/.5 と/A4/.5 ば/F4/.5 の/E4/.5 ま/D4/.5 ど/E4/.5 が/G4/.5 ひ/A4/.5 か/G4/.5 る/E4/1"),
      L("R2 わ/A4/.5 た/A4/.5 し/F4/.5 の/A4/.5 へ/C5/.5 や/A4/.5 の/G4/.5 べ/F4/.5 ラ/E4/.5 ン/F4/.5 ダ/A4/.5 も/F4/.5"),
      L("R2 お/D5/.5 も/C5/.5 ちゃ/A4/.5 み/F4/.5 た/E4/.5 い/G4/.5 に/A4/.5 ち/G4/.5 い/E4/.5 さ/D4/.5 い/E4/1")]
CH2 = [L("あ/D5/.5 ん/D5/.5 な/C5/.5 に/Bb4/.5 お/C5/.5 お/C5/.5 き/Bb4/.5 く/A4/.5 み/A4/.5 え/G4/.5 た/A4/1 こ/C5/.5 と/A4/.5 も/G4/1"),
       L("こ/E5/.5 こ/E5/.5 か/D5/.5 ら/C5/.5 み/A4/.5 れ/C5/.5 ば/E5/1 て/D5/.5 の/C5/.5 ひ/A4/.5 ら/F4/.5 サ/E4/.5 イ/F4/.5 ズ/A4/1"),
       L("ま/D5/.5 い/D5/.5 に/C5/.5 ち/Bb4/.5 は/A4/.5 こ/Bb4/.5 ん/A4/.5 だ/G4/.5 た/G4/.25 く/G4/.25 さ/A4/.25 ん/A4/.25 の/C5/.5 た/E5/.5 の/D5/.5 み/C5/1.5"),
       L("ぜ/C5/.5 ん/C5/.5 ぶ/A4/1 あ/G4/.5 の/A4/.5 ま/C5/.5 ち/A4/.5 に/G4/.5 お/F4/.5 い/E4/.5 て/F4/.5 き/G4/.5 た/A4/1.5"),
       L("い/A4/.5 ま/A4/.5 は/F4/1 だ/E4/.5 れ/F4/.5 の/A4/1 わ/D5/.5 た/C5/.5 し/Bb4/.5 で/A4/.5 も/F4/.5 な/D5/.5 い/D5/1"),
       L("そ/Bb4/.5 ら/A4/.5 の/G4/1 ま/D4/.5 ん/F4/.5 な/G4/.5 か/A4/.5 ひ/G4/.5 と/E4/.5 り/D4/.5 き/E4/.5 り/D4/2")]
BV = [L("ゆ/D4/.5 う/Bb4/1.5 が/A4/.5 た/G4/.5 の/F4/1 ひ/E4/.5 か/G4/.5 り/A4/.5 が/C5/.5 ガ/E5/.5 ラ/C5/.5 ス/A4/.5 に/G4/.5"),
      L("オ/D4/.5 レ/Bb4/1.5 ン/A4/.5 ジ/F4/.5 い/F4/.5 ろ/G4/.5 の/A4/.5 ふ/G4/.5 ち/E4/.5 を/G4/.5 え/A4/.5 が/G4/.5 く/E4/1"),
      L("と/D4/.5 な/Bb4/1 り/A4/.5 の/G4/.5 ま/F4/.5 ど/G4/.5 で/A4/.5 こ/C5/.5 ど/A4/.5 も/G4/.5 が/E4/.5 て/G4/.5 を/A4/.5 ふ/C5/.5 る/A4/.5"),
      L("わ/D4/.5 た/Bb4/1 し/A4/.5 も/F4/.5 ふ/G4/.5 り/A4/.5 か/C5/.5 え/A4/.5 し/G4/.5 て/E4/.5 わ/G4/.5 ら/A4/.5 う/C5/1.5"),
      L("だ/D4/.5 れ/Bb4/1.5 か/A4/.5 の/G4/.5 た/F4/.5 め/G4/.5 に/A4/1 じゃ/C5/.5 な/A4/.5 く/E4/2"),
      L("じ/F4/.5 ぶ/D5/1.5 ん/C5/.5 の/Bb4/.5 た/A4/.5 め/C5/.5 に/E5/1 わ/D5/.5 ら/C5/.5 う/C5/2")]
TOP = [L("い/A4/.5 ち/A4/.5 ば/A4/.5 ん/A4/.5 う/F5/1.5 え/E5/.5 の/C5/4"), L("じゅ/F4/.5 う/F4/.5 ご/F4/.5 びょ/F4/.5 う/D5/4 R2")]
AX = [L("ま/A4/.5 わ/A4/.5 る/F4/1 ま/A4/.5 わ/A4/.5 る/F4/1 ひ/D5/.5 か/C5/.5 り/Bb4/.5 の/A4/.5 わ/F4/2 わ/G4/.5 た/A4/.5 し/C5/.5 を/A4/.5 の/G4/.5 せ/E4/.5 て/G4/1 ま/A4/.5 わ/C5/.5 る/E5/3 R4", 20),
      L("お/D4/.5 り/Bb4/1 た/A4/.5 ら/G4/.5 ま/F4/.5 た/G4/1 い/F4/.5 つ/D4/.5 も/F4/.5 の/A4/.5 わ/Bb4/.5 た/A4/.5 し/F4/1 そ/G4/.5 れ/G4/.5 で/E4/.5 い/G4/.5 い/A4/.5 の/C5/1.5 "
        "そ/D5/.5 れ/D5/.5 が/A4/.5 い/E5/.5 い/D5/.5 の/E5/1.5 R4", 20)]
TALK = [L("あ/D5/.25 そ/D5/.25 こ/C5/.25 の/A4/.25 パ/A4/.5 ン/G4/.25 や/F4/.25 さ/E4/.5 ん/F4/.5 R1 あ/D5/.25 そ/D5/.25 こ/Bb4/.25 の/A4/.25 は/G4/.5 な/G4/.25 や/F4/.25 さ/D4/.5 ん/D4/.5 R1"),
        L("し/C5/.25 ん/C5/.25 ご/A4/.25 う/G4/.25 で/E4/.5 ま/G4/.5 つ/A4/.5 ひ/G4/.5 と/E4/1 コ/C5/.25 ン/C5/.25 ビ/A4/.25 ニ/G4/.25 の/F4/.5 ね/A4/.5 こ/C5/2"),
        L("み/D5/.5 ん/D5/.5 な/Bb4/.5 み/D5/.5 ん/D5/.5 な/A4/.5 あ/F4/.5 の/A4/.5 ま/G4/.5 ち/Bb4/.5 の/D5/1 な/D5/.5 か/Bb4/1.5"),
        L("わ/E5/.5 た/D5/.5 し/D5/.5 の/A4/.5 す/G4/.5 き/A4/.5 な/D5/1 ま/C#5/.5 ち/A4/.5 の/E4/.5 な/G4/.5 か/A4/2")]
SKY = "そ/F4/.5 ら/D5/2 の/C5/.5 い/Bb4/.5 ち/A4/.5 ば/G4/.5 ん/A4/.5 た/C5/1 か/A4/.5 い/G4/1.5 と/F4/.5 こ/A4/1.5 ろ/D4/2"
CH3 = [L(SKY, 12),
       L("こ/D4/.5 こ/Bb4/1.5 で/A4/.5 す/G4/.5 こ/F4/.5 し/G4/.5 だ/A4/.5 け/C5/.5 な/E5/1 い/D5/.5 て/C5/.5 も/A4/1 い/G4/1 い/A4/3", 12),
       L("だ/F4/.5 れ/D5/2 も/C5/.5 み/Bb4/.5 て/A4/.5 な/G4/.5 い/A4/1 す/C5/.5 い/C5/.5 へ/A4/.5 い/G4/1 せ/E4/1 ん/A4/3", 12),
       L("な/D4/.5 み/Bb4/1.5 だ/A4/.5 も/G4/.5 ゆ/F4/.5 う/G4/.5 ひ/A4/.5 に/D5/1 と/E5/.5 け/D5/.5 て/A4/.5 い/G4/1 く/A4/4", 12)]
B2V = [L("ゴ/D4/.5 ン/Bb4/1.5 ド/A4/.5 ラ/G4/.5 は/F4/1 ゆ/E4/.5 る/G4/.5 り/A4/.5 と/C5/.5 お/A4/.5 り/G4/.5 て/E4/.5 く/G4/.5"),
       L("じ/D4/.5 め/Bb4/1.5 ん/A4/.5 が/F4/.5 ま/G4/.5 た/A4/.5 ち/G4/.5 か/E4/.5 づ/G4/.5 く/C5/2.5"),
       L("で/D4/.5 も/Bb4/1.5 む/A4/.5 ね/G4/.5 の/F4/.5 な/G4/.5 か/A4/.5 に/C5/.5 ひ/E5/1 と/C5/.5 つ/A4/1.5"),
       L("そ/F4/.5 ら/D5/1.5 の/C5/.5 い/Bb4/.5 ろ/A4/.5 を/F4/.5 も/G4/.5 ち/A4/.5 か/C5/.5 え/E5/.5 る/C5/2")]
LASTV = [L(SKY, 12),
         L("ま/D4/.5 た/Bb4/1.5 い/A4/.5 つ/G4/.5 か/F4/1 こ/G4/.5 こ/A4/.5 へ/C5/1 く/E5/1 る/D5/1 ね/C5/4", 12),
         L("つ/F4/.5 か/D5/1.5 れ/C5/.5 た/Bb4/.5 と/A4/.5 き/Bb4/.5 の/A4/.5 ひ/G4/.5 み/A4/.5 つ/C5/.5 の/E5/1 ば/D5/1 しょ/C5/4", 12),
         L("わ/D4/.5 た/Bb4/1.5 し/A4/.5 の/G4/.5 そ/F4/.5 ら/G4/.5 の/A4/.5 ま/D5/1.5 ん/E5/.5 な/D5/1.5 か/D5/4", 12)]
VOC = []
def place(name, lines, off=0.0):
    t = B0[name] * BEATS + off
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((round(t, 6), k, N(p), d))
            t += d
    assert t <= (B0[name] + LEN[name]) * BEATS + 1e-6, (name, t)
place("A0", A0V, -1); place("サビ1", CH1); place("A", AV); place("サビ2", CH2); place("B", BV); place("上", TOP); place("A倍", AX)
place("語り", TALK); place("サビ3", CH3); place("B2", B2V); place("ラスサビ", LASTV)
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
BLFX = [{"type": "filter", "kind": "highpass", "freq": 400, "q": 0.6}, {"type": "plate", "mix": 0.36, "size": 3.2, "tone": -0.1, "predelay": 30, "lowcut": 500}, {"type": "widen", "mix": 0.6}]
EPFX = [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.6}, {"type": "plate", "mix": 0.24, "size": 2.4, "tone": -0.2, "predelay": 20, "lowcut": 300}, {"type": "widen", "mix": 0.4}]
SPEC = {"syn": ("シンセ（曲1の右手）", "kfbPulseGlide", "lead", 0.11, SP, 0),
        "syn_bg": ("シンセ（曲1の右手・歌の下）", "kfbPulseGlide", "lead", 0.07, SP, 0),
        "syn_lh": ("シンセ（曲1の左手）", "kfbPulseGlide", "lead", 0.09, SP, 0),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.08, SP, 0),
        "keys_st": ("ソウの鍵盤（刻み）", "kfbSawKeys", "lead", 0.07, SP, 0),
        "bass": ("ベース（曲1の弾き方）", "kfbTailBass", "bass", 0.26, [], 0),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.25, [], 0),
        "bell": ("ガラスのベル（この曲の色）", "kfbOdinGlassybell", "keys", 0.06, BLFX, 0.4)}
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
        if role == "bell": pan = (0.3, -0.3, 0.12)[vi % 3]
        P = dict(role=f"{name}{vi + 1 if len(voices) > 1 else ''}", instrument=inst, patch=patch, notes=" ".join(out),
                 volume=vol, pan=round(pan, 2), reverb=rv, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst, g in GRID.items():
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst,
                      notes="g:" + "".join(g.get(k, ".") if k < CUT * 4 else "." for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="観覧車のてっぺん（歌：重音テト・仮）", description="仮: える姉さんの曲 15（名前は歌詞に入れない）。休みの日にひとりで観覧車にのり、空のいちばん高い所でだれのわたしでもなくなる歌。伴奏は旭さんの曲1の弾き方を写す（夜明けの窓口に似せた）",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False, swing16=0.2,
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
teto_voice(path, "clear")
def tune(x):
    mk = ""; k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
    if x["scene"] in ("上",): mk += "?"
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
