#!/usr/bin/env python3
# U17-37「遠回り日和」（仮）— える姉さんの曲 21（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「順番にあと10曲…辞書と夜明けで別別に似た曲を5曲ずつ…」→ 夜明けに似た曲の5曲め（10曲の最後）
# 物語: いつもの角を、今日は右へ。知らない道に足をむける。ひみつの寄り道、だれにも言わない小さな冒険。川ぞいのベンチ、夕日が水に落ちる。
#   猫があくびをして、わたしもまねしてのびをする。知らないパン屋の焼きたてのにおい。小さな店であんずのあめをひとつ。
#   小道の先の小さなほこらで手をあわせ、「みんなが元気でいますように。それから少し小声で、わたしも」。おさいせんは五円玉。
#   家の明かりが見えたら、いつものわたしにもどります。てのひらに残るあんずのあめ。ひみつはひとつ、甘い味。また今度。
# 夜明けの窓口に似せる所: 伴奏の右手・左手・ベース・ドラムを曲1の弾き方で写す（song1_expr）・同じ音色の組・短調の VI–VII–i（ハ短調）と
#   変ホ長調のサビ・曲1の右手を前に出すフック・2回目からの重いサビ
# 夜明けと変える所: テンポ 134・始まりは曲1の右手だけ（2小節）、終わりは楽器が1つずつ抜けて、また右手だけが残る・
#   サビはファンクの16分、Aメロはあと乗りのハーフ・語りは5小節の句。この曲の色はカリンバ
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1411 --skeleton）を短くした。始まり方とノリは、ほかの曲と同じにならないよう決めなおした
# 旋律の芯: サビは小節のまん中から入る（ひみつの よりみち）。崩し: 低い音から6度跳ぶ（B・サビ2）・同じ音をくり返してから跳ぶ（ほこら）・3小節の句
# 上がる音（キュイーン）は使わない。声: キュート（1曲通して1種類）
# 使い方: python3 assets-src/ai-songs/_gen/u17_37_eru_yorimichi.py 出力.json
import sys, json, random, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
from song1_expr import Song1, chord

BPM = 134; BEATS = 4
random.seed(1237)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s.replace("Bb", "A#").replace("Eb", "D#").replace("Ab", "G#")[:-1]) + 12 * (int(s[-1]) + 1)
KEY = [0, 2, 3, 5, 7, 8, 10]                                  # ハ短調（変ホ長調と同じ音）

SC = [("右手", 2, "intro"), ("A", 4, "verse"), ("フック", 6, "interlude"), ("サビ0", 8, "chorus"), ("B", 12, "pre"), ("A倍", 9, "verse"),
      ("サビ1", 12, "chorus"), ("A2", 4, "verse"), ("フック2", 8, "interlude"), ("新しい", 12, "pre"), ("語り", 10, "verse"), ("ドロップ", 4, "interlude"),
      ("サビ2", 16, "chorus"), ("止まる", 2, "interlude"), ("新しい2", 12, "pre"), ("語り2", 12, "verse"), ("終わり", 4, "outro")]
LEN = dict((n, l) for n, l, _ in SC)
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 137, TOTAL
CH = {}
def setch(name, seq):
    for i in range(LEN[name]): CH[B0[name] + i] = seq[i % len(seq)]
P_C = ["Abmaj9", "Bb6", "Gm7", "Cm9", "Fm9", "Bb7sus4", "Ebmaj7", "G7"]
P_Q = ["Cm9", "Abmaj7", "Bb6", "Gm7"]
setch("右手", ["Cm9"]); setch("A", P_Q); setch("フック", P_Q + ["Abmaj7", "Bb7sus4"]); setch("サビ0", P_C); setch("B", ["Fm9", "Gm7", "Abmaj7", "Bb6"])
setch("A倍", ["Cm9", "Abmaj7", "Bb6", "Fm9", "Gm7", "Cm9", "Abmaj7", "Bb7sus4", "Ebmaj7"]); setch("サビ1", P_C + ["Abmaj9", "Bb6", "Ebmaj7", "Ebmaj7"])
setch("A2", P_Q); setch("フック2", P_Q); setch("新しい", ["Ebmaj7", "Bb/D", "Cm9", "Gm7", "Abmaj7", "Eb/G", "Fm9", "Bb7sus4", "Ebmaj7", "Bb/D", "Abmaj7", "Bb7sus4"])
setch("語り", ["Cm9", "Fm9", "Bb6", "Ebmaj7", "Abmaj7", "Dm7b5", "G7sus4", "G7", "Cm9", "Cm9"]); setch("ドロップ", P_Q)
setch("サビ2", P_C + ["Abmaj9", "Bb6", "Gm7", "Cm9", "Fm9", "Bb7sus4", "Ebmaj7", "Ebmaj7"]); setch("止まる", ["G7sus4", "G7"])
setch("新しい2", ["Abmaj7", "Bb6", "Gm7", "Cm9", "Fm9", "Bb7sus4", "Ebmaj7", "Eb/G", "Abmaj7", "Fm9", "Bb7sus4", "Ebmaj7"])
setch("語り2", ["Cm9", "Abmaj7", "Bb6", "Ebmaj7", "Abmaj7", "Gm7", "Fm9", "Bb6", "Cm9", "Abmaj7", "Bb7sus4", "Cm9"]); setch("終わり", ["Cm9"])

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
KAL = ((0, 0.5, 1.5, 2.5), (0.5, 1, 2, 3.5), (0, 1, 1.75, 3), (0.5, 1.5, 2.5, 3))
def kalimba(bar, k=0, vel=60):                                               # この曲の色: カリンバ（小さな冒険の足どり）。和音の音を軽くはねるように
    r, ct, bs = chord(CH[bar]); ps = sorted({72 + ((t - 72) % 12) for t in ct})
    for j, o in enumerate(KAL[k % 4]): addv("kal", [(bar * 4 + o, 0.45, ps[(j * 3 + k) % len(ps)], vel - (j % 2) * 8, "'")])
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
def funk(bar, var=0):                                                       # ファンクの16分（サビ・フック）
    t0 = bar * 4
    for o in ((0, 0.75, 1.5, 2.5) if var % 2 == 0 else (0, 0.75, 2.5, 3.25)): hit("kick", t0 + o, "X" if o == 0 else "x")
    for o in (1, 3): hit("snare", t0 + o, "X")
    for o in (1.75, 2.25): hit("snare", t0 + o, "o")
    for k in range(16): hit("hihat", t0 + k * 0.25, "X" if k % 4 == 2 else "x" if k % 2 == 0 else "o")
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
# 右手: 曲1の右手だけ（1〜2）
b = B0["右手"]
for i, src in enumerate((1, 2)): cp("R", "syn", b + i, src, vs=0.85)
# A: いつもの角を右へ。あと乗りのハーフを小さく、ベースと左手（5〜8）、右手はまばら
def verse(name, start=0):
    b = B0[name]
    for i, src in enumerate(srcs(SPARSE, LEN[name], start)):
        bb = b + i; laid(bb, i); cp("B", "bass", bb, src, vs=0.9); cp("L", "syn_lh", bb, src, vs=0.85)
        if i % 2 == 1: cp("R", "syn_bg", bb, src, vs=0.6, lo=74)
    crash(b)
verse("A"); fill(B0["A"] + 3, 2)
# フック: 曲1の右手を前に（13〜18）、ファンクの16分、カリンバ
def hook(name, start=0):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, LEN[name], start)):
        bb = b + i; cp("R", "syn", bb, src); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); funk(bb, i); kalimba(bb, i, 56)
        keys_stab(bb, vel=68, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
    crash(b)
hook("フック"); fill(B0["フック"] + 5, 1)
# サビ: 曲1の右手（13〜20・歌の下）・左手・ベース・曲1のハット＋ファンクの16分。鍵盤ののばしと刻み
def chorus(name, heavy=False):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, LEN[name])):
        bb = b + i
        cp("R", "syn_bg", bb, src, vs=0.85); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src); funk(bb, i); cpdrums(bb, src, keep=("hihat",))
        keys_pad(bb, vel=60 + (i % 4) * 2, mark="<" if i % 2 == 0 else "", oct_=12 if heavy else 0)
        keys_stab(bb, vel=64, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
        if i % 4 == 3: kalimba(bb, i, 54)
        if heavy:
            kn = 28 + (chord(CH[bb])[2] - 4) % 12
            for o in (0, 1.5, 2.5): addv("hkick", [(bb * 4 + o, 0.9, kn, 108 if o == 0 else 94, "")])
    crash(b); crash(b + 8) if LEN[name] > 8 else None
chorus("サビ0"); fill(B0["サビ0"] + 7, 2)
# B: 川ぞい。ソウの鍵盤ののばし、曲1の左手とベース（9〜12）、曲1のキックとスネア、カリンバが足どりのように
b = B0["B"]
for i, src in enumerate(srcs(MID, 12)):
    bb = b + i; keys_pad(bb, vel=54 + i * 2, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", bb, src); cp("B", "bass", bb, src, vs=0.9)
    cpdrums(bb, src, keep=("kick", "snare") if i < 6 else ("kick", "snare", "hihat")); kalimba(bb, i, 50 + (i % 3) * 3)
    if i >= 8: cp("R", "syn_bg", bb, src, vs=0.7)
fill(b + 11, 3)
# A（倍の速さ）: 小さな店。キック4つ・ハット16分、ベースは曲1（13〜20）
b = B0["A倍"]
for i, src in enumerate(srcs(DENSE, 9)):
    bb = b + i; drive(bb); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, srcs(MID, 4)[i % 4], vs=0.9)
    if i >= 3: cp("R", "syn_bg", bb, srcs(SPARSE, 4)[i % 4], vs=0.65, lo=72)
crash(b); crash(b + 3); crash(b + 6); fill(b + 8, 1)
chorus("サビ1"); fill(B0["サビ1"] + 11, 4)
verse("A2", 2); fill(B0["A2"] + 3, 3)
hook("フック2", 2); fill(B0["フック2"] + 7, 2)
# 新しい: 小さなほこら。ソウの鍵盤ののばしと曲1の左手（1〜4）・ベース、ドラムは曲1のキックとスネアだけ、カリンバ
b = B0["新しい"]
for i, src in enumerate(srcs(INTRO, 12)):
    bb = b + i; keys_pad(bb, vel=56, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", bb, src, vs=0.9); cp("B", "bass", bb, srcs(MID, 4)[i % 4], vs=0.85)
    cpdrums(bb, srcs(MID, 4)[i % 4], keep=("kick", "snare")); kalimba(bb, i, 52)
fill(b + 11, 1)
# 語り: 今日の見つけもの。あと乗りのハーフ、ベースは曲1の細かい弾き方、右手は高い所だけ
b = B0["語り"]
for i, src in enumerate(srcs(DENSE, 10)):
    bb = b + i; laid(bb, i); cp("B", "bass", bb, src); cp("L", "syn_lh", bb, srcs(MID, 4)[i % 4], vs=0.8)
    if i % 2 == 0: cp("R", "syn_bg", bb, srcs(SPARSE, 4)[i % 4], vs=0.6, lo=74)
fill(b + 9, 3)
hook("ドロップ", 4); fill(B0["ドロップ"] + 3, 5)
chorus("サビ2", heavy=True); fill(B0["サビ2"] + 7, 2); fill(B0["サビ2"] + 15, 1)
# 止まる: 全員止まる。カリンバがひとつだけ
kalimba(B0["止まる"] + 1, 1, 50)
# 新しい2: 家の明かり。ソウの鍵盤と左手（21〜24）、ハーフを小さく
b = B0["新しい2"]
for i, src in enumerate(srcs(END, 12)):
    bb = b + i; keys_pad(bb, vel=58, mark="<" if i % 3 == 0 else ""); cp("L", "syn_lh", bb, src, vs=0.9); cp("B", "bass", bb, srcs(SPARSE, 4)[i % 4], vs=0.85)
    hit("kick", bb * 4, "X"); hit("snare", bb * 4 + 2, "x")
    for k in range(4): hit("hihat", bb * 4 + k, "x")
fill(b + 11, 2)
# 語り2: ただいま。楽器が1つずつ抜けていく（ドラム → 鍵盤 → ベース → 左手）。最後は曲1の右手だけが残る（始まりと同じ）
b = B0["語り2"]
for i, src in enumerate(srcs(SPARSE, 12)):
    bb = b + i
    if i < 4: laid(bb, i)
    if i < 6: keys_pad(bb, vel=54 - i * 2, mark="")
    if i < 8: cp("B", "bass", bb, src, vs=0.9 - i * 0.05)
    if i < 10: cp("L", "syn_lh", bb, src, vs=0.85 - i * 0.04)
    cp("R", "syn_bg" if i < 8 else "syn", bb, srcs(INTRO, 4)[i % 4], vs=0.6 + (0.15 if i >= 8 else 0))
b = B0["終わり"]
for i, src in enumerate((1, 2, 3, 4)): cp("R", "syn", b + i, src, vs=0.8 - i * 0.1)

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
AV = [L("い/G4/.5 つ/G4/.5 も/Bb4/.5 の/C5/.5 か/Bb4/.5 ど/G4/.5 を/Eb4/1 きょ/C5/.5 う/C5/.5 は/Eb5/1 み/C5/.5 ぎ/Bb4/.5 へ/Ab4/1"),
      L("し/F4/.5 ら/F4/.5 な/Bb4/.5 い/D5/.5 み/C5/.5 ち/Bb4/.5 に/G4/1 あ/G4/.5 し/Bb4/.5 を/D5/1 む/C5/.5 け/Bb4/.5 る/G4/1")]
S0 = [L("R2 ひ/Eb5/.5 み/Eb5/.5 つ/C5/.5 の/Bb4/.5 よ/C5/1 り/Bb4/.5 み/G4/.5 ち/F4/2"),
      L("R2 だ/D5/.5 れ/D5/.5 に/Bb4/.5 も/G4/.5 い/G4/1 わ/Bb4/.5 な/C5/.5 い/Eb5/2"),
      L("R2 ち/C5/.5 い/C5/.5 さ/Ab4/.5 な/F4/.5 ぼ/F4/1 う/Bb4/.5 け/C5/.5 ん/Eb5/2"),
      L("R2 こ/Bb4/.5 こ/Bb4/.5 ろ/G4/.5 が/Eb4/.5 は/D4/1 ず/F4/1 む/G4/2")]
BV = [L("か/C4/.5 わ/Ab4/1.5 ぞ/G4/.5 い/F4/.5 の/Eb4/1 ベ/D4/1 ン/F4/1 チ/G4/2"),
      L("ゆ/Eb4/.5 う/C5/1.5 ひ/Bb4/.5 が/Ab4/.5 み/G4/.5 ず/Ab4/.5 に/Bb4/1 お/C5/.5 ち/Bb4/.5 る/F4/2"),
      L("ね/C4/.5 こ/Ab4/1 が/G4/.5 ひ/F4/.5 と/G4/.5 つ/Ab4/1 あ/Bb4/.5 く/Bb4/.5 び/G4/.5 を/F4/.5 す/D4/.5 る/G4/1.5"),
      L("わ/Eb4/.5 た/C5/1 し/Bb4/.5 も/Ab4/.5 ま/G4/.5 ね/Ab4/.5 し/Bb4/.25 て/Bb4/.25 の/C5/.5 び/D5/.5 を/C5/1 す/Bb4/.5 る/F4/1.5"),
      L("し/C4/.5 ら/Ab4/1.5 な/G4/.5 い/F4/.5 パ/Eb4/1 ン/F4/.5 や/G4/.5 の/Bb4/3"),
      L("や/Eb4/.5 き/C5/1.5 た/Bb4/.5 て/Ab4/.5 の/G4/1 に/F4/1 お/G4/1 い/Bb4/2")]
AX = [L("ち/G4/.5 い/G4/.5 さ/C5/1 な/Bb4/1 み/G4/1 せ/Ab4/1 で/C5/3 R4", 12),
      L("あ/F4/.5 ん/F4/.5 ず/C5/1 の/Ab4/1 あ/F4/1 め/G4/1 を/D5/3 R4", 12),
      L("ひ/Eb5/1 と/C5/1 つ/Ab4/2 か/Bb4/2 う/Bb4/2 R4", 12)]
S1V = [L("ひ/Eb5/.5 み/C5/.5 つ/Bb4/.5 の/Ab4/.5 よ/Bb4/1 り/C5/1 み/D5/1 ち/F5/3"),
       L("だ/F5/.5 れ/D5/.5 に/Bb4/.5 も/G4/.5 い/Bb4/1 わ/C5/1 な/D5/1 い/Eb5/3"),
       L("ち/Eb5/.5 い/C5/.5 さ/Ab4/.5 な/F4/.5 ぼ/Ab4/1 う/C5/1 け/Bb4/1 ん/Eb5/3"),
       L("こ/Eb5/.5 こ/D5/.5 ろ/Bb4/.5 が/G4/.5 は/Bb4/1 ず/D5/1 む/D5/4"),
       L("か/Eb5/.5 え/C5/.5 り/Bb4/.5 が/Ab4/.5 す/Bb4/.5 こ/C5/.5 し/Eb5/1 お/D5/.5 そ/C5/.5 く/Bb4/.5 な/F4/.5 る/Bb4/2"),
       L("そ/G4/.5 れ/G4/.5 く/Bb4/.5 ら/Eb5/.5 い/D5/1 い/C5/.5 い/Bb4/.5 よ/G4/1 ね/Eb4/3")]
A2V = [L("R1 こ/G4/.5 み/G4/.5 ち/Bb4/.5 の/C5/.5 さ/Bb4/.5 き/G4/.5 に/C5/4"), L("R1 ち/F4/.5 い/F4/.5 さ/Bb4/.5 な/D5/.5 ほ/C5/.5 こ/Bb4/.5 ら/G4/4")]
NV = [L("て/G4/.5 を/G4/.5 あ/G4/.5 わ/G4/.5 せ/Eb5/1 て/D5/1 ね/D5/.5 が/C5/.5 い/Bb4/.5 ご/F4/.5 と/Bb4/2"),
      L("み/G4/.5 ん/G4/.5 な/G4/.5 が/G4/.5 げ/Eb5/.5 ん/D5/.5 き/C5/.5 で/Bb4/.5 い/Bb4/.5 ま/G4/.5 す/F4/.5 よ/G4/.5 う/Bb4/.5 に/D5/1.5"),
      L("そ/Ab4/.5 れ/Ab4/.5 か/Ab4/.5 ら/Ab4/.5 す/Eb5/1 こ/C5/.5 し/Bb4/.5 こ/G4/.5 ご/G4/.5 え/Bb4/.5 で/Eb4/2.5"),
      L("わ/F4/.5 た/F4/.5 し/F4/.5 も/F4/.5 げ/C5/.5 ん/Ab4/.5 き/G4/.5 で/F4/.5 い/F4/.5 ま/Ab4/.5 す/Bb4/.5 よ/C5/.5 う/Bb4/.5 に/Eb5/1.5"),
      L("お/G4/.5 さ/G4/.5 い/G4/.5 せ/G4/.5 ん/Eb5/.5 は/D5/.5 ご/C5/.5 え/Bb4/.5 ん/Bb4/.5 だ/F4/.5 ま/Bb4/.5 で/D5/2.5"),
      L("ご/Ab4/.5 え/Ab4/.5 ん/Ab4/.5 が/Ab4/.5 あ/Eb5/1 り/C5/.5 ま/Bb4/.5 す/Ab4/.5 よ/Bb4/.5 う/C5/1 に/Eb5/2")]
TV = [L("か/G4/.5 え/G4/.5 り/Bb4/.5 み/C5/.5 ち/Eb5/2 か/C5/.5 ぞ/C5/.5 え/Ab4/.5 る/F4/2.5 きょ/F4/.5 う/G4/.5 の/Bb4/1 R2 み/Bb4/.5 つ/Bb4/.5 け/G4/.5 も/Bb4/.5 の/Eb5/2 R4", 20),
      L("ね/F4/.5 こ/Ab4/1.5 ゆ/C5/.5 う/C5/.5 ひ/Ab4/1 あ/G4/.5 ん/D5/.5 ず/C5/1 ほ/D5/.5 こ/C5/.5 ら/G4/1 パ/F4/.5 ン/G4/.5 の/B4/1 に/D5/.5 お/B4/.5 い/G4/1 R4 R4", 20)]
S2V = [L("ひ/C4/.5 み/Ab4/1 つ/C5/.5 の/Eb5/.5 よ/C5/1.5 り/Bb4/.5 み/D5/.5 ち/F5/3"),
       L("だ/D4/.5 れ/Bb4/1 に/D5/.5 も/F5/.5 い/D5/1.5 わ/C5/.5 な/Bb4/.5 い/G4/3"),
       L("ち/C4/.5 い/Ab4/1 さ/C5/.5 な/Eb5/.5 ぼ/C5/1.5 う/Bb4/.5 け/Ab4/.5 ん/F4/3"),
       L("こ/Bb3/.5 こ/G4/1 ろ/Bb4/.5 が/Eb5/.5 は/D5/1.5 ず/B4/1 む/G4/3"),
       L("あ/C4/.5 し/Ab4/1 た/C5/.5 も/Eb5/2 ま/D5/1 た/Bb4/3"),
       L("べ/D4/.5 つ/Bb4/1 の/D5/.5 か/F5/.5 ど/D5/.5 で/Bb4/1 ま/C5/.5 が/Bb4/.5 ろ/G4/.5 う/Eb4/.5 か/G4/2"),
       L("わ/C4/.5 た/Ab4/1 し/C5/.5 だ/Eb5/.5 け/C5/.5 の/Ab4/1 ち/Bb4/2 ず/Eb5/2"),
       L("ひ/G4/.5 み/Bb4/.5 つ/Eb5/1 の/D5/1 よ/Bb4/1 り/C5/1 み/Bb4/1 ち/G4/2")]
N2V = [L("い/Eb4/.5 え/Ab4/.5 の/C5/1 あ/Bb4/1 か/Ab4/1 り/Bb4/1 が/D5/3 R4", 12),
       L("み/G4/.5 え/C5/.5 て/Eb5/1 き/D5/1 た/C5/1 ら/Ab4/4 R4", 12),
       L("い/G4/.5 つ/Bb4/.5 も/Eb5/1 の/D5/1 わ/Bb4/1 た/G4/1 し/Bb4/1 に/Eb5/2 R4", 12),
       L("も/F4/1 ど/Ab4/1 り/C5/2 ま/Bb4/2 す/Eb5/2 R4", 12)]
T2V = [L("た/G4/.5 だ/G4/.5 い/Bb4/.5 ま/C5/.5 と/Eb5/1 ド/C5/.5 ア/Bb4/.5 を/C5/.5 あ/Ab4/.5 け/G4/.5 て/Eb4/2.5"),
       L("か/F4/.5 ば/F4/.5 ん/Bb4/.5 を/D5/.5 お/C5/.5 い/Bb4/.5 て/F4/1 く/G4/.5 つ/Bb4/.5 を/Eb5/1 ぬ/D5/.5 ぐ/Bb4/1.5"),
       L("て/Eb4/.5 の/Ab4/.5 ひ/C5/.5 ら/Eb5/.5 に/C5/.5 の/Ab4/.5 こ/G4/.5 る/Ab4/.5 あ/Bb4/.5 ん/Bb4/.5 ず/G4/.5 の/F4/.5 あ/D4/.5 め/G4/1.5"),
       L("ひ/F4/.5 み/Ab4/.5 つ/C5/1 は/Ab4/1 ひ/F4/1 と/F4/1 つ/D5/3"),
       L("あ/G4/1 ま/Bb4/1 い/C5/2 あ/Eb5/2 じ/C5/2"),
       L("ま/F4/1 た/Ab4/1 こ/Bb4/2 ん/G4/2 ど/C5/2")]
VOC = []
def place(name, lines, off=0.0):
    t = B0[name] * BEATS + off
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((round(t, 6), k, N(p), d))
            t += d
    assert t <= (B0[name] + LEN[name]) * BEATS + 1e-6, (name, t)
place("A", AV); place("サビ0", S0); place("B", BV); place("A倍", AX); place("サビ1", S1V); place("A2", A2V); place("新しい", NV); place("語り", TV)
place("サビ2", S2V); place("新しい2", N2V); place("語り2", T2V)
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
KLFX = [{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "plate", "mix": 0.28, "size": 2.6, "tone": -0.1, "predelay": 20, "lowcut": 350}, {"type": "widen", "mix": 0.45}]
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
        "kal": ("カリンバ（この曲の色）", None, "kalimba", 0.12, KLFX, 0.3)}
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
        if role == "kal": pan = (0.24, -0.24, 0.08)[vi % 3]
        P = dict(role=f"{name}{vi + 1 if len(voices) > 1 else ''}", instrument=inst, notes=" ".join(out),
                 volume=vol, pan=round(pan, 2), reverb=rv, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
        if patch: P["patch"] = patch
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst, g in GRID.items():
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst,
                      notes="g:" + "".join(g.get(k, ".") if k < CUT * 4 else "." for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="遠回り日和（歌：重音テト・仮）", description="仮: える姉さんの曲 21（名前は歌詞に入れない）。いつもの角を右へまがる、だれにも言わない小さな冒険の歌。伴奏は旭さんの曲1の弾き方を写す（夜明けの窓口に似せた）",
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
    if x["scene"] in ("新しい2", "語り2"): mk += "?"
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
