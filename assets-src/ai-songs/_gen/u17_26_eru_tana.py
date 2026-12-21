#!/usr/bin/env python3
# U17-26「ロスト・アンド・ファウンド」（仮）（もとの曲名「忘れものの棚」・2026-12-21 カタカナに変更）— える姉さんの曲 10（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「次姉さん曲、ちょっと夜明けの窓口に似させよう。許可取らず作り始めて」→ 歌詞と表は見せながら作る
# 物語: みんなが置いていく「なくしもの」をあずかる人。雨の日のかさ、けんかのあとのごめんね、とちゅうでやめた夢。
#   ひとつずつ札に名前を書いて、ひきだしの奥で待つ。閉店の鐘が鳴ったあと、いちばん奥に、札のない小さな箱。
#   だれも迎えに来なかったのは、持ち主がここにいたから。ふたを開けると、こどものころの鼻歌。今日はならんで帰ろう。
# 夜明けの窓口に「ちょっと似させる」所: 伴奏の右手・左手・ベース・ドラムを曲1の弾き方で写す（song1_expr）・同じ音色の組
#   （パルスの鍵盤・ソウの鍵盤・しっぽのベース・音程のあるキック）・テンポ 134（夜明けは 132）・短調の VI–VII–i の色・
#   話すように低いAメロ・2回目からの重いサビ・曲1の右手を前に出す間奏。
# 夜明けの窓口と変える所: 調はロ短調（夜明けは嬰ハ短調）・最後のサビで調を上げない・始まりはドラムの立ち上げからいきなり静かなサビ・
#   終わりは歌の最後の音で終わる（後奏なし）・ソロのリードなし（間奏は曲1の右手）・Aメロのベースは下へ歩く（B A G F#）・
#   サビに Gm6（借りてきた和音）。形の骨組みはくじ（tools/vt3/form_dice.py 種1226 --skeleton）から、長い所を短くした。
# 旋律の芯（くじ）: 2音だけで、間を空けてくり返す（あ…な・た…の）。崩し: 1つの音に居すわって下の和音だけ動く・
#   16分の分散和音で一気にかけ上がる・休みの入った2音
# この曲だけのもの: 箱の場面で、ぼやけたサインのプラック（オルゴールのような音）がサビの芯の2音を鳴らす＝こどものころの鼻歌。
#   音程が落ちるパッドと組で、空間系の FX（残響＋広がり）といっしょに使う。上がる音（キュイーン）は使わない
# 声: キュート（1曲通して1種類）
# 使い方: python3 assets-src/ai-songs/_gen/u17_26_eru_tana.py 出力.json
import sys, json, random, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
from song1_expr import Song1, chord

BPM = 134; BEATS = 4
random.seed(1226)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)
KEY = [11, 1, 2, 4, 6, 7, 9]                                  # ロ短調

SC = [("立ち上げ", 2, "intro"), ("サビ0", 8, "chorus"), ("間奏", 4, "interlude"), ("A1", 16, "verse"), ("B1", 8, "pre"), ("サビ1", 16, "chorus"),
      ("間奏2", 8, "interlude"), ("A2", 8, "verse"), ("語り", 8, "verse"), ("B2", 8, "pre"), ("サビ2", 16, "chorus"), ("ソロ", 8, "solo"),
      ("静けさ", 6, "bridge"), ("箱", 6, "bridge"), ("ラスサビ", 16, "chorus"), ("余韻", 1, "outro")]
LEN = dict((n, l) for n, l, _ in SC)
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 139
CH = {}
def setch(name, seq):
    for i in range(LEN[name]): CH[B0[name] + i] = seq[i % len(seq)]
P_C = ["Gmaj7", "A6", "Bm9", "D/F#", "Em9", "Gm6", "F#7sus4", "F#7"]
P_A = ["Bm9", "Bm9/A", "Gmaj7", "F#m7"]
P_B = ["Em9", "F#m7", "Gmaj7", "A6", "Em9", "F#m7", "Gmaj7", "F#7sus4"]
setch("立ち上げ", ["Bm9", "F#7sus4"]); setch("サビ0", P_C); setch("間奏", ["Bm9", "Gmaj7", "A6", "F#7sus4"]); setch("A1", P_A); setch("B1", P_B)
setch("サビ1", P_C); setch("間奏2", ["Gmaj7", "A6", "Bm9", "Bm9/A", "Em9", "F#m7", "Gmaj7", "F#7sus4"]); setch("A2", P_A)
setch("語り", ["Bm9", "Gmaj7", "Em9", "F#7sus4"]); setch("B2", P_B); setch("サビ2", P_C); setch("ソロ", P_C)
setch("静けさ", ["Gmaj7", "Gmaj7", "Em9", "Em9", "Gm6", "F#7sus4"]); setch("箱", ["D/F#", "Gmaj7", "A6", "Bm9", "Gm6", "F#7"])
setch("ラスサビ", P_C[:4] + ["Em9", "Gm6", "F#7sus4", "F#7"] + P_C[:4] + ["Em9", "Gm6", "F#7sus4", "Bm9"]); setch("余韻", ["Bm9"])

S1 = Song1()
ROLES = {}
def addv(role, evs): ROLES.setdefault(role, []).extend(evs)
GRID = {}
def hit(inst, beat, ch="x"):
    k = int(round(beat * 4)); g = GRID.setdefault(inst, {})
    if g.get(k) != "X" or ch == "X": g[k] = ch
def crash(bar): hit("crash", bar * 4, "X")
def cp(part, role, bar, src, vs=1.0, va=0, lo=None, hi=None, tr=0):
    evs = S1.part(part, src, CH[bar], KEY, bar * 4, vel_scale=vs, vel_add=va, lo=lo, hi=hi)
    addv(role, [(s, d, p + tr, v, "<" if d >= 1.5 else "'" if d <= 0.25 and part == "R" and int(round((s % 1) * 4)) % 2 else "") for s, d, p, v in evs])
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
def fpad(bar, vel=50, d=4):                                                  # 音程が落ちるパッド（離したときに落ちる）。組のプラックといっしょに
    r, ct, bs = chord(CH[bar]); ps = sorted({62 + ((t - 62) % 12) for t in ct[:3]})
    addv("fpad", [(bar * 4, d - 0.1, p, vel, "") for p in ps])
def twobeat(bar, push=True, soft=False):                                     # 2ビート（ドッタン・ドッタン）。前のめりに、4拍目の裏にキックを食わせる
    t0 = bar * 4
    for o in (0, 2): hit("kick", t0 + o, "x" if soft else "X")
    if push and bar % 2: hit("kick", t0 + 3.5, "x")
    for o in (1, 3): hit("snare", t0 + o, "x" if soft else "X")
    for k in range(8): hit("hihat", t0 + k * 0.5, ("x" if k % 2 else "o") if soft else ("X" if k % 2 else "x"))
def laid(bar, var=0):                                                       # あと乗りのハーフ（3拍目にスネア。ハットは裏を開く所がある）
    t0 = bar * 4
    hit("kick", t0, "X"); hit("kick", t0 + (2.75 if var % 2 == 0 else 1.5), "x")
    if var % 4 == 3: hit("kick", t0 + 3.5, "x")
    hit("snare", t0 + 2, "X"); hit("snare", t0 + 3.25, "o") if var % 2 else None
    for k in range(8): hit("hihat", t0 + k * 0.5, "O" if (k == 7 and var % 4 == 1) else ("x" if k % 2 == 0 else "o"))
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
    elif kind == 5:                                                          # 3つ打って、1拍あける（息をのむ）
        for o in (2, 2.25, 2.5): hit("snare", t0 + o, "X")
        hit("kick", t0 + 2.5, "X")

# ================= 伴奏 =================
# 立ち上げ: ドラムだけで上げる（上がる効果音は使わない）。スネアが4分→8分→16分、最後の1拍は空ける → いきなり静かなサビ
b = B0["立ち上げ"]
for i in range(2):
    t0 = (b + i) * 4
    for q in range(4): hit("kick", t0 + q, "X" if q == 0 else "x")
    sub = 0.5 if i == 0 else 0.25; s = 0.0
    while s < (4 if i == 0 else 3) - 1e-6: hit("snare", t0 + s, "X" if abs(s % 1) < 1e-6 else "x"); s += sub
cp("L", "syn_lh", b + 1, 24, vs=0.8)
# サビ0: いきなり落とす。音程が落ちるパッドと曲1の左手（1〜4）、ぼやけたプラックが曲1の右手を高い所でまばらに（オルゴールのよう）
b = B0["サビ0"]
for i, src in enumerate(srcs(INTRO, 8)):
    fpad(b + i, vel=46 + (i % 4) * 3); cp("L", "syn_lh", b + i, src, vs=0.75)
    if i % 2 == 0: cp("R", "mbox", b + i, src, vs=0.6, lo=74)
    if i >= 4: cp("B", "bass", b + i, srcs(SPARSE, 4)[i % 4], vs=0.7)
hit("crash", B0["間奏"] * 4 - 0.5, "x"); fill(b + 7, 5)
# 間奏: 曲1の右手を前に（13〜16）、曲1のドラム（夜明けの窓口の前奏に近い所）
b = B0["間奏"]
for i, src in enumerate(srcs(DENSE, 4)):
    cp("R", "syn", b + i, src); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src); cpdrums(b + i, src)
    keys_stab(b + i, vel=66, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
crash(b); fill(b + 3, 2)
# A1: 話すように低く。はじめの8小節は曲1の左手とハットだけ、ベースは下へ歩く（B A G F#）。後半8小節から2ビートを小さく
b = B0["A1"]
for i, src in enumerate(srcs(SPARSE, 16)):
    bb = b + i; cp("L", "syn_lh", bb, src, vs=0.85)
    if i < 8:
        for k in range(8): hit("hihat", bb * 4 + k * 0.5, "x" if k % 2 == 0 else "o")
        if i % 2 == 0: hit("kick", bb * 4, "x")
        r, ct, bs = chord(CH[bb]); bn = 36 + bs - (12 if bs > 7 else 0)
        addv("bass", [(bb * 4, 3.5, bn, 64, "<")])
    else:
        cp("B", "bass", bb, src, vs=0.9); twobeat(bb, soft=True)
        if i >= 12: cp("R", "syn_bg", bb, srcs(MID, 4)[i % 4], vs=0.6, lo=70)
fill(b + 7, 4); fill(b + 15, 1)
# B1: ソウの鍵盤ののばし（じわっと強く）と曲1の左手・ベース（9〜12）。ドラムは曲1のキックとスネアだけ、後半からハット
b = B0["B1"]
for i, src in enumerate(srcs(MID, 8)):
    keys_pad(b + i, vel=56 + i * 3, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src, vs=0.9)
    cpdrums(b + i, src, keep=("kick", "snare") if i < 4 else ("kick", "snare", "hihat"))
    if i >= 4: cp("R", "syn_bg", b + i, src, vs=0.7)
fill(b + 7, 3)
# サビ: 曲1の右手（13〜20・歌の下）・左手・ベース・ドラム。鍵盤ののばしと刻み。heavy は夜明けの窓口の2回目のサビと同じ考え（音程のあるキック）
def chorus(name, heavy=False, start=0, n=None):
    b = B0[name] + start
    for i, src in enumerate(srcs(DENSE, n or LEN[name] - start)):
        bb = b + i
        cp("R", "syn_bg", bb, src, vs=0.85); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); cpdrums(bb, src)
        keys_pad(bb, vel=60 + (i % 4) * 2, mark="<" if i % 2 == 0 else "", oct_=12 if heavy else 0)
        keys_stab(bb, vel=64, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
        if heavy:
            kn = 28 + (chord(CH[bb])[2] - 4) % 12
            for o in (0, 2): addv("hkick", [(bb * 4 + o, 0.9, kn, 108 if o == 0 else 96, "")])
    crash(b)
chorus("サビ1"); crash(B0["サビ1"] + 8); fill(B0["サビ1"] + 7, 2); fill(B0["サビ1"] + 15, 1)
# 間奏2: 曲1の右手を前に（17〜20 → 13〜16）、鍵盤の刻み
b = B0["間奏2"]
for i, src in enumerate(srcs(DENSE, 8, 4)):
    cp("R", "syn", b + i, src); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src); cpdrums(b + i, src)
    keys_stab(b + i, vel=68, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
crash(b); crash(b + 4); fill(b + 7, 3)
# A2: 1小節の句をたたみかける。2ビート、ベースは曲1（5〜8）、左手（9〜12）
b = B0["A2"]
for i, src in enumerate(srcs(SPARSE, 8)):
    twobeat(b + i); cp("B", "bass", b + i, src); cp("L", "syn_lh", b + i, srcs(MID, 4)[i % 4], vs=0.9)
    if i % 2 == 1: keys_stab(b + i, vel=58, offs=(2.75,))
crash(b); fill(b + 7, 4)
# 語り: 札を早口で読む。あと乗りのハーフ、ベースは曲1の細かい弾き方（13〜20）、右手は高い所だけまばら
b = B0["語り"]
for i, src in enumerate(srcs(DENSE, 8)):
    laid(b + i, i); cp("B", "bass", b + i, src); cp("L", "syn_lh", b + i, srcs(MID, 4)[i % 4], vs=0.8)
    if i % 2 == 0: cp("R", "syn_bg", b + i, srcs(SPARSE, 4)[i % 4], vs=0.6, lo=74)
fill(b + 7, 3)
# B2: 閉店の鐘。はじめの4小節は鍵盤と左手だけ（ドラムなし）。後半はキックが4分で心臓のように、ベースが入る
b = B0["B2"]
for i, src in enumerate(srcs(END, 8)):
    keys_pad(b + i, vel=56 + i * 2, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", b + i, src, vs=0.9)
    if i >= 4:
        cp("B", "bass", b + i, srcs(MID, 4)[i % 4], vs=0.85)
        for q in range(4): hit("kick", (b + i) * 4 + q, "X" if q == 0 else "x")
        if i >= 6: cp("R", "syn_bg", b + i, srcs(MID, 4)[i % 4], vs=0.7)
addv("bell", [(B0["B2"] * 4, 3.5, 83, 74, ""), (B0["B2"] * 4 + 4, 3.5, 78, 62, "")])     # 閉店の鐘（2つ）
fill(b + 7, 1)
chorus("サビ2", heavy=True); crash(B0["サビ2"] + 8); fill(B0["サビ2"] + 7, 2); fill(B0["サビ2"] + 15, 3)
# ソロ: 曲1の右手を前に（歌の旋律はなぞらない）、鍵盤の刻み
b = B0["ソロ"]
for i, src in enumerate(srcs(DENSE, 8)):
    cp("R", "syn", b + i, src); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src); cpdrums(b + i, src)
    keys_stab(b + i, vel=70, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
crash(b); crash(b + 4); fill(b + 7, 5)
# 静けさ: 楽器をへらしていく（曲1の左手と音程が落ちるパッド。5小節目から左手だけ）
b = B0["静けさ"]
for i, src in enumerate(srcs(END, 6)):
    cp("L", "syn_lh", b + i, src, vs=0.85)
    if i < 4: fpad(b + i, vel=48 - i * 2)
# 箱: ふたを開けると、こどものころの鼻歌（ぼやけたプラックがサビの芯の2音。歌のすき間に）
b = B0["箱"]
MB = [(0, "D6", 1), (1.5, "C#6", .5), (2, "D6", 1), (3.5, "C#6", .5)]
for i in range(6):
    bb = b + i; fpad(bb, vel=50); cp("L", "syn_lh", bb, srcs(INTRO, 4)[i % 4], vs=0.8)
    if i in (0, 2, 4):
        for o, p, d in MB:
            q = N(p); r, ct, bs = chord(CH[bb])
            if q % 12 not in ct and q % 12 not in KEY: q -= 1
            addv("mbox", [(bb * 4 + o, d, q, 70 if o == 0 else 60, "")])
    if i >= 4: cp("B", "bass", bb, srcs(SPARSE, 4)[i % 4], vs=0.8)
    if i == 5:
        for k in range(8): hit("hihat", bb * 4 + k * 0.5, "x")
fill(b + 5, 1)
# ラスサビ: 重いサビ（調は上げない）。最後の4小節は鍵盤ののばしを大きく
chorus("ラスサビ", heavy=True); crash(B0["ラスサビ"] + 8); crash(B0["ラスサビ"] + 12); fill(B0["ラスサビ"] + 7, 1); fill(B0["ラスサビ"] + 14, 3)
# 余韻: 歌の最後の音といっしょに、最後の和音を1回だけ鳴らして響かせる（後奏はなし）
b = B0["余韻"]
keys_pad(b - 1, vel=70, d=5, mark=">", oct_=12); addv("syn_lh", [(b * 4 - 4, 6, p, 80, ">") for p in (47, 54, 61)]); addv("bass", [((b - 1) * 4, 5, 35, 90, ">")])

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
# サビ（前半）: 1行＝2小節。①低い音から6度跳ぶ ②2音を間を空けてくり返す（芯） ③1つの音に居すわる ④16分でかけ上がる
H1 = [L("R.5 あ/F#4/.5 ず/D5/1 か/C#5/.5 り/B4/.5 ま/A4/.5 す/B4/2.5 R2"),
      L("あ/D5/1 R.5 な/C#5/.5 た/D5/1 R.5 の/C#5/.5 な/F#5/.5 く/E5/.5 し/D5/.5 た/C#5/.5 も/D5/1 の/A4/1"),
      L("な/B4/.5 ま/B4/.5 え/B4/.5 の/B4/.5 ふ/D5/1 だ/D5/.5 を/E5/.5 む/E5/.5 す/D5/.5 ん/D5/.5 で/D5/2 R.5"),
      L("ひ/C#5/.5 き/B4/.5 だ/B4/.5 し/C#5/.5 の/B4/1 R.5 お/F#4/.5 く/F#4/.25 で/A#4/.25 ま/C#5/.25 つ/E5/.25 か/F#5/1 ら/E5/2")]
H2 = [L("R.5 い/F#4/.5 つ/D5/1 か/C#5/.5 R.5 む/B4/.5 か/A4/.5 え/B4/1 に/C#5/1 R2"),
      L("く/D5/1 R.5 る/C#5/.5 ひ/D5/1 R.5 ま/C#5/.5 で/B4/1 こ/D5/.5 こ/E5/.5 に/F#5/1 い/E5/.5 る/D5/.25 よ/D5/.25"),
      L("あ/B4/.5 か/B4/.5 り/B4/.5 を/B4/.5 ひ/D5/1 と/D5/.5 つ/E5/.5 の/E5/.5 こ/D5/.5 し/D5/.5 て/D5/2 R.5"),
      L("と/C#5/.5 び/B4/.5 ら/B4/.5 は/C#5/.5 あ/B4/1 R.5 け/F#4/.5 て/F#4/.25 お/A#4/.25 く/C#5/.25 か/E5/.25 ら/F#5/3")]
A1 = [L("R1 あ/F#4/1 め/D4/.5 の/E4/.5 ひ/F#4/1 R.5 の/E4/.5 か/D4/.5 さ/E4/.5 ひ/F#4/.5 と/E4/.5 つ/D4/1"),
      L("R.5 け/B3/.5 ん/B3/.5 か/D4/.5 の/E4/.5 あ/F#4/.5 と/E4/.5 の/D4/.5 ご/F#4/1 め/A4/.5 ん/A4/.5 ね/F#4/.5 ひ/E4/.5 と/C#4/.5 つ/C#4/.5"),
      L("R1 と/F#4/1 ちゅ/D4/.5 う/E4/.5 で/F#4/1 や/E4/.5 め/D4/.5 た/E4/.5 ゆ/F#4/.5 め/A4/.5 も/F#4/.5 ひ/E4/.25 と/E4/.25 つ/D4/.5"),
      L("R.5 み/B3/.5 ん/D4/.5 な/E4/.5 こ/F#4/1 こ/E4/.5 に/D4/.5 お/C#4/.5 い/E4/.5 て/F#4/.5 ゆ/E4/.5 く/C#4/2"),
      L("R.5 ほ/B4/.5 こ/A4/.5 り/F#4/.5 を/F#4/1 は/E4/.5 ら/F#4/.5 い/D4/1 R.5 な/F#4/.5 ら/A4/.5 べ/F#4/.5 て/D4/1"),
      L("R.5 ち/D4/.5 い/E4/.5 さ/F#4/.5 な/G4/.5 ふ/B4/1 だ/A4/.5 に/B4/.5 な/A4/.5 ま/F#4/.5 え/E4/.5 を/F#4/.5 か/E4/.5 く/C#4/1"),
      L("R1 と/F#4/1 り/D4/.5 に/E4/.5 く/F#4/1 る/A4/.5 ひ/B4/.5 の/A4/.5 か/F#4/.5 お/F#4/1 を/D4/1"),
      L("R.5 お/B3/.5 も/D4/.5 い/E4/.5 う/F#4/.5 か/G4/.5 べ/F#4/.5 て/D4/.5 あ/C#4/.5 か/E4/.5 り/F#4/.5 を/A4/.5 け/F#4/.5 す/C#4/1.5")]
B1 = [L("R2 ね/B4/1.5 え/A4/.5 だ/F#4/.5 れ/E4/.5 か/F#4/.5 の/A4/.5 R1 た/C#5/.5 か/B4/.5"),
      L("ら/A4/.5 も/B4/.5 の/G4/1 だ/D5/.5 れ/D5/.5 か/B4/.5 が/A4/.5 お/C#5/1 い/B4/.5 て/A4/.5 き/F#4/.5 た/E4/.5 R1"),
      L("R1 こ/E4/.5 こ/F#4/.5 ろ/G4/2 R2 だ/A4/.5 か/A4/.5 ら/C#5/1"),
      L("ひ/B4/.5 と/B4/.5 つ/B4/.5 ず/B4/.5 つ/D5/.5 て/C#5/.5 い/B4/.5 ね/A4/.5 い/B4/.5 に/C#5/.5 な/B4/.5 で/E4/.5 る/F#4/2")]
A2 = [L("い/D4/.5 ち/F#4/.5 ま/F#4/.5 い/E4/1 R1.5 に/D4/.5 ま/F#4/.5 い/E4/1 R2"),
      L("ふ/B4/.5 だ/A4/.5 を/G4/.5 か/F#4/.5 く/D4/1 R1 な/C#4/.5 ま/E4/.5 え/F#4/.5 を/A4/.5 か/F#4/.5 く/E4/1 R.5"),
      L("あ/F#4/.5 の/F#4/.5 こ/A4/.5 の/B4/1 R1.5 あ/F#4/.5 の/F#4/.5 ひ/A4/.5 と/C#5/.5 の/B4/1 R1"),
      L("わ/D5/.5 た/C#5/.5 し/B4/.5 の/A4/.5 は/B4/1 R1 ど/A4/.5 こ/A4/.5 に/F#4/.5 も/E4/.5 な/C#4/.5 い/C#4/1 R.5")]
RAP = [L("だ/F#4/.25 せ/F#4/.25 な/F#4/.25 い/E4/.25 て/D4/.5 が/E4/.5 み/F#4/1 R1 か/B4/.25 た/B4/.25 ほ/B4/.25 う/A4/.25 の/G4/.5 ゆ/F#4/.5 び/D4/.5 わ/D4/.5 R1"),
       L("こ/E4/.25 た/E4/.25 え/E4/.25 の/E4/.25 な/G4/.5 い/F#4/.5 な/E4/.25 ぞ/E4/.25 な/D4/.25 ぞ/E4/.25 R1 や/C#4/.25 く/C#4/.25 そ/E4/.25 く/F#4/.25 の/B4/.5 は/C#5/.5 ん/B4/.5 ぶ/F#4/.5 ん/E4/1"),
       L("し/F#4/.25 ろ/F#4/.25 い/F#4/.25 え/E4/.25 の/D4/.5 ぐ/E4/.5 の/F#4/1 R1 か/B4/.25 た/B4/.25 お/B4/.25 も/A4/.25 い/G4/.5 の/F#4/.5 し/D4/.5 お/D4/.5 り/E4/1"),
       L("み/E4/.25 ん/E4/.25 な/G4/.25 み/B4/.25 ん/B4/.25 な/A4/.25 だ/G4/.5 い/F#4/.5 じ/E4/.5 な/B3/1 も/C#4/1 の/E4/1 R2")]
B2 = [L("R2 へ/B4/.5 い/B4/.5 て/A4/.5 ん/G4/.5 の/F#4/1 か/E4/.5 ね/F#4/.5 が/A4/1 な/C#5/.5 り/B4/.5"),
      L("R1 い/B4/.5 ち/B4/.5 ば/D5/.5 ん/C#5/.5 お/B4/.5 く/A4/.5 の/C#5/.5 く/B4/.5 ら/A4/.5 が/F#4/.5 り/E4/1 で/E4/1"),
      L("R2 ち/G4/.5 い/A4/.5 さ/B4/.5 な/D5/.5 は/C#5/1 こ/A4/1 が/C#5/.5 ひ/B4/.5 と/A4/.5 つ/F#4/.5"),
      L("ほ/B4/.5 こ/B4/.5 り/D5/.5 を/D5/.5 か/E5/.5 ぶ/D5/.5 り/B4/1 ね/C#5/1 む/B4/1 る/F#4/2")]
CH2A = [L("R.5 い/F#4/.5 つ/D5/1 の/B4/1 ひ/A4/.5 に/B4/2.5 R2"),
        L("な/D5/1 R.5 ま/C#5/.5 え/D5/1 R.5 の/C#5/.5 な/F#5/.5 い/E5/.5 は/D5/.5 こ/C#5/.5 が/D5/1 ひ/A4/.5 と/A4/.25 つ/A4/.25"),
        L("だ/B4/.5 れ/B4/.5 も/B4/.5 む/B4/.5 か/D5/1 え/D5/.5 に/E5/.5 こ/E5/.5 な/D5/.5 い/D5/.5 の/D5/.5 は/D5/1.5 R.5"),
        L("も/C#5/.5 ち/B4/.5 ぬ/B4/.5 し/C#5/.5 が/B4/1 R.5 こ/F#4/.5 こ/F#4/.25 に/A#4/.25 い/C#5/.25 た/E5/.25 か/F#5/1 ら/E5/2")]
CH2B = [L("R.5 ふ/F#4/.5 た/D5/1 を/C#5/.5 R.5 あ/B4/.5 け/A4/.5 た/B4/1 ら/C#5/1 R2"),
        L("こ/D5/1 R.5 ど/C#5/.5 も/D5/1 R.5 の/C#5/.5 こ/B4/.5 ろ/D5/.5 の/E5/.5 は/F#5/.5 な/E5/.5 う/D5/.5 た/D5/.5 が/D5/.5"),
        L("ね/B4/.5 じ/B4/.5 を/B4/.5 ま/B4/.5 い/D5/1 た/D5/.5 こ/E5/.5 と/E5/.5 り/D5/.5 み/D5/.5 た/D5/.5 い/E5/.5 に/D5/1.5"),
        L("わ/C#5/.5 た/B4/.5 し/B4/.5 の/C#5/.5 な/B4/.5 ま/B4/.5 え/F#4/.5 を/F#4/.5 よ/F#4/.25 ん/A#4/.25 で/C#5/.25 い/E5/.25 た/F#5/3")]
CALM = [L("R.5 み/E5/.5 ん/D5/.5 な/B4/.5 の/A4/1 だ/G4/.5 い/F#4/.5 じ/G4/.5 を/A4/.5 あ/B4/.5 ず/A4/.5 か/G4/.5 り/F#4/1.5"),
        L("R.5 じ/D5/.5 ぶ/C#5/.5 ん/B4/.5 の/A4/1 だ/G4/.5 い/F#4/.5 じ/G4/1 を/E4/3"),
        L("R.5 ど/D5/.5 こ/D5/.5 か/E5/.5 に/D5/1 お/A#4/1 い/B4/.5 て/C#5/.5 き/B4/.5 た/F#4/2.5")]
BOX = [L("R1 お/A3/.5 か/F#4/1 え/E4/.5 り/D4/1 R.5 ち/D4/.5 い/E4/.5 さ/F#4/.5 な/G4/.5 わ/A4/.5 た/B4/.5 し/A4/.5"),
       L("R.5 な/C#4/.5 が/A4/1 い/F#4/.5 こ/E4/.5 と/F#4/1 ま/D4/.5 た/F#4/.5 せ/B4/.5 て/A4/.5 ご/F#4/.5 め/E4/.5 ん/D4/.5 ね/C#4/.5"),
       L("R.5 きょ/D4/.5 う/D5/1 は/A#4/.5 な/G4/.5 ら/E4/1 ん/F#4/.5 で/A#4/.5 か/C#5/.5 え/E5/.5 ろ/F#5/1 う/E5/1")]
LAST = [H1[0], H1[1],
        L("そ/B4/.5 れ/B4/.5 か/B4/.5 ら/B4/.5 わ/D5/1 た/D5/.5 し/E5/.5 の/E5/.5 な/D5/.5 く/D5/.5 し/D5/.5 た/D5/2"),
        L("も/C#5/1 の/B4/1 も/F#5/4 R2"),
        L("R.5 ふ/F#4/.5 た/D5/1 り/C#5/.5 ぶ/B4/.5 ん/A4/.5 の/B4/2.5 R2"),
        L("は/D5/1 R.5 な/C#5/.5 う/D5/1 R.5 た/C#5/.5 を/F#5/4"),
        L("あ/B4/.5 し/B4/.5 た/B4/.5 の/B4/.5 ま/D5/1 ど/E5/.5 を/D5/.5 あ/D5/2 け/E5/2"),
        L("る/F#5/7.5 R.5")]
VOC = []
def place(name, lines, off=0.0):
    t = B0[name] * BEATS + off
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((t, k, N(p), d))
            t += d
    assert t <= (B0[name] + LEN[name]) * BEATS + 1e-6, (name, t)
    return t
place("サビ0", H1); place("A1", A1); place("B1", B1); place("サビ1", H1 + H2); place("A2", A2); place("語り", RAP); place("B2", B2)
place("サビ2", CH2A + CH2B); place("静けさ", CALM); place("箱", BOX); place("ラスサビ", LAST)
VOC.sort()
for i in range(len(VOC) - 1): assert VOC[i][0] + VOC[i][3] <= VOC[i + 1][0] + 1e-6, ("歌が重なる", VOC[i], VOC[i + 1])
# 和音とぶつかる歌の音を調べる（1拍以上のばす音が、和音の音・やさしいテンション以外ならとめる）
for s, k, q, d in VOC:
    if d < 1: continue
    bar = int(s // 4); r, ct, bs = chord(CH[bar]); iv = (q - r) % 12
    ok = q % 12 in ct or iv in (2, 9) or (iv == 5 and 3 in [(t - r) % 12 for t in ct]) or (iv == 11 and 4 in [(t - r) % 12 for t in ct])
    assert ok, ("和音とぶつかる", bar, CH[bar], k, nm(q), d)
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
        "mbox": ("組の音: ぼやけたサインのプラック（オルゴールのように）", "kfbHazySinePluck", "keys", 0.07, PL_FX, 0.42),
        "fpad": ("組の音: 音程が落ちるパッド", "kfbVelocityFallPad", "pad", 0.016, PD_FX, 0.5),
        "bell": ("閉店の鐘", "kfbHazySinePluck", "keys", 0.06, PL_FX, 0.42)}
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
        if role == "bell": pan = 0.28
        P = dict(role=f"{name}{vi + 1 if len(voices) > 1 else ''}", instrument=inst, patch=patch, notes=" ".join(out),
                 volume=vol, pan=round(pan, 2), reverb=rv, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst, g in GRID.items():
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst,
                      notes="g:" + "".join(g.get(k, ".") if k < CUT * 4 else "." for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="ロスト・アンド・ファウンド（歌：重音テト・仮）", description="仮: える姉さんの曲 10（名前は歌詞に入れない）。みんなのなくしものをあずかる人が、いちばん奥の札のない箱に、自分のこどものころの鼻歌を見つける歌。伴奏は旭さんの曲1の弾き方を写す（夜明けの窓口に少し似せた）",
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
    if x["scene"] in ("サビ0", "静けさ", "箱"): mk += "?"                        # 静かなサビ・静けさ・箱は、そっと
    elif k == "chorus" and x["head"]: mk += "!"
    if up and x["midi"] >= x["prev"] + 5 and x["scene"] not in ("語り",): mk += "/"
    if L_ >= 1.0 and x["scene"] not in ("A1", "A2", "語り"): mk += "~"
    return mk
remark(path, S, tune)
vocal_polish(path, S, {"verse": 8, "pre": 14, "chorus": 22, "bridge": 10, "intro": 0, "interlude": 0, "solo": 0, "outro": 8},
             scoop=0.3, slash=0.6, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
dyn = []
base = {"verse": -0.06, "pre": 0.02, "chorus": 0.12, "bridge": -0.2}
for n_, b0, l_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, l_, 2):
        st = (b0 + q) * BEATS; bs = base[k_] + (-0.18 if n_ == "サビ0" else 0.06 if n_ == "ラスサビ" else 0.03 if n_ == "サビ2" else 0)
        dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
js = json.load(open(path)); js["vocals"][0]["dynamics"] = dyn; js["vocals"][0]["debreath"] = 0.5
json.dump(js, open(path, "w"), ensure_ascii=False)
sing_ends(path, S, human=0.5)
