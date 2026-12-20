#!/usr/bin/env python3
# U17-24「既読の三秒前」（仮）— える姉さんの曲 8（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-20）
# 人間「エル姉さん曲に作りましょう」「夜明けの窓口みたいに表現して細かく作ってね」→（歌詞と曲を決める表）→「夜明けのあの細かい刻みの変化めっちゃいいからね。頑張って」
#   見せたあと作る前に気づいた「っ」: 静けさ2「わかってる」→「きづいてる」（人間に伝える）
#   似ていないかの確かめで、前の曲「言いかけの二文字」と言葉が重なる所: B2「すきの ふたもじが」→「むねの おくの ひとことが」（人間に伝える）
# 物語: 仕事の連絡も友だちの相談も、いつもならまばたきで返せる姉さん。なのに、ひとりにだけ返事ができない。
#   「げんき」は普通すぎ、「あいたい」はまだ早い、「おつかれさま」は仕事の顔。書いては消して。やっと「おやすみ」だけ送ると、小さな星がひとつ返ってくる。
#   「好きだよ」は明日のために。今夜は星でじゅうぶん。（姉さんシリーズで、はじめての恋の歌）
# 表現: 夜明けの窓口と同じ細かさにする（2026-12-20 人間「あれぐらい細かく」）。伴奏の右手・左手・ベース・ドラムは、
#   tools/composer/song1_expr.py で旭さんの曲1の弾き方（16分の跳び方・2音3音の重ね方・強弱・左手のリズム・ベースの経過音・ドラムの型）を
#   1音ずつ写し、この曲の和音に当てはめる。静かな場面は曲1の1〜12小節、サビとフックは13〜20小節、終わりは21〜24小節の弾き方。
# 128・イ短調・130小節（約4分4秒）。形の骨組みはくじ（tools/vt3/form_dice.py 種143 --skeleton）から。
# 始まり＝ラスサビの旋律を、先にシンセが弾いて聞かせる（くじ）。終わり＝歌の最後の音（「ない」）で、後奏なしに終わる（くじ）。
# ノリ: 3・3・2（サビでキックを足す）・ファンクの16分（語り）
# 旋律の芯（くじ）: 裏・裏・表の3音を同じ高さで。崩し: 芯をさかさまにして戻す・句を5・3小節に・和音の外の音（4度・2度）をのばしてから解く
# この曲だけのもの: スマホのバイブの「ブブッ」（数字で作る）が、語り2の「ふるえた」と返事の場面だけ鳴る。静けさの Fm6（調の外。胸がきゅっとなる所）
# 声: ウィスパー（1曲通して1種類）。上がる音（キュイーン）は使わない（2026-12-20 の決まり）
# 使い方: python3 assets-src/ai-songs/_gen/u17_24_eru_kidoku.py 出力.json [--buzz 出力.wav]
import sys, json, random, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
from song1_expr import Song1

BPM = 128; BEATS = 4
random.seed(1224)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)
KEY = [9, 11, 0, 2, 4, 5, 7]                                  # イ短調

SC = [("前奏", 8, "intro"), ("半サビ", 8, "chorus"), ("B1", 8, "pre"), ("A", 12, "verse"), ("B2", 8, "pre"), ("静けさ1", 8, "bridge"),
      ("語り1", 10, "verse"), ("静けさ2", 12, "bridge"), ("サビ1", 8, "chorus"), ("サビ2", 8, "chorus"), ("語り2", 8, "pre"), ("返事", 4, "bridge"),
      ("フック", 12, "interlude"), ("ラスサビ", 8, "chorus"), ("終わり", 8, "outro")]
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 130
CH = {}
def setch(name, seq):
    for i in range(dict((n, l) for n, l, _ in SC)[name]): CH[B0[name] + i] = seq[i % len(seq)]
LAST = ["Fmaj7", "G6", "Em7", "Am9"]
setch("前奏", LAST); setch("半サビ", LAST); setch("B1", ["Dm9", "Em7", "Fmaj7", "G7sus4"]); setch("A", ["Am9", "Am9/G", "Fmaj7", "E7sus4"])
setch("B2", ["Dm9", "Em7", "Fmaj7", "G7sus4", "Dm9", "Em7", "Fmaj7", "E7"]); setch("静けさ1", ["Fmaj7", "Am9", "Fm6", "Am9"])
setch("語り1", ["Dm9", "E7"]); setch("静けさ2", ["Fmaj7", "Am9", "Fm6", "Fmaj7", "Am9", "Am9/G", "Fmaj7", "Em7", "Am9", "Dm9", "E7sus4", "E7"])
setch("サビ1", ["Dm9", "G6", "Cmaj7", "Am9"]); setch("サビ2", ["Fmaj7", "G6", "Em7", "Am9", "Fmaj7", "G6", "Cmaj7", "E7"])
setch("語り2", ["Dm9", "E7"]); setch("返事", ["Fmaj7", "G6", "Cmaj7", "Cmaj7"]); setch("フック", ["Fmaj7", "Am9"])
setch("ラスサビ", LAST); setch("終わり", ["Dm9", "Em7", "Fmaj7", "G6", "Dm9", "Em7", "Fmaj7", "G6", "Am9"])

S1 = Song1()
ROLES = {}
def addv(role, evs): ROLES.setdefault(role, []).extend(evs)
GRID = {}
def hit(inst, beat, ch="x"):
    k = int(round(beat * 4)); g = GRID.setdefault(inst, {})
    if g.get(k) != "X" or ch == "X": g[k] = ch
def crash(bar): hit("crash", bar * 4, "X")
# ---------- 曲1の弾き方を写す ----------
def cp(part, role, bar, src, vs=1.0, va=0, lo=None, hi=None, mark=""):
    evs = S1.part(part, src, CH[bar], KEY, bar * 4, vel_scale=vs, vel_add=va, lo=lo, hi=hi)
    addv(role, [(s, d, p, v, mark if d >= 1.5 else "'" if d <= 0.25 and part == "R" and int(round((s % 1) * 4)) % 2 else "") for s, d, p, v in evs])
def cpdrums(bar, src, keep=("kick", "snare", "hihat"), vs=1.0):
    for s, inst, v in S1.drums(src, bar * 4, vs):
        if inst in keep: hit(inst, s, "X" if v >= 90 else "x")
def srcs(rng, n, start=0): return [rng[(start + i) % len(rng)] for i in range(n)]
SPARSE = [5, 6, 7, 8]; MID = [9, 10, 11, 12]; DENSE = [13, 14, 15, 16, 17, 18, 19, 20]; INTRO = [1, 2, 3, 4]; END = [21, 22, 23, 24]
def keys_pad(bar, vel=58, d=4, mark="<", oct_=0):
    from song1_expr import chord
    r, ct, bs = chord(CH[bar]); base = 55 + oct_; ps = sorted({base + ((t - base) % 12) for t in ct[:4]})
    addv("keys", [(bar * 4, d, p, vel, mark) for p in ps])
def keys_stab(bar, vel=72, offs=(0.75, 1.5, 2.75, 3.5)):
    from song1_expr import chord
    r, ct, bs = chord(CH[bar]); ps = sorted({64 + ((t - 64) % 12) for t in ct[:3]})
    for i, o in enumerate(offs): addv("keys_st", [(bar * 4 + o, 0.28, p, vel + (8 if i == 0 else 0), "'") for p in ps])
def funk(bar):
    t0 = bar * 4
    for o in (0, 0.75, 1.5, 2.5, 3.25): hit("kick", t0 + o, "X" if o in (0, 2.5) else "x")
    for o in (1, 3): hit("snare", t0 + o, "X")
    for o in (1.75, 2.25, 3.75): hit("snare", t0 + o, "x")
    for k in range(16):
        if k % 4 != 3: hit("hihat", t0 + k * 0.25, "X" if k % 4 == 2 else "x")
def tresillo(bar):                                                        # 3・3・2 のキックを足す（8分で 0・1.5・3 拍）
    for o in (0, 1.5, 3): hit("kick", bar * 4 + o, "X" if o == 0 else "x")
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

# ================= 伴奏 =================
# 前奏: ラスサビの旋律を、シンセ（キーボードの弾き方）が先に弾く。下は曲1の1〜4小節の弾き方（まばら）→ 5小節目から左手とベース
LEADM = ["R.5 C5/.5 R.5 C5/.5 C5/.5 D5/.5 E5/1", "F5/1 E5/.5 D5/.5 C5/1 B4/.5 C5/.5", "A4/4", "R4",
         "R.5 C5/.5 R.5 C5/.5 C5/.5 D5/.5 E5/1", "E5/.5 D5/.5 C5/1 B4/.5 C5/.5 E5/1", "E5/4", "R4"]
def lead_bar(spec, t0, role="lead", vel=88, tr=0):
    t = t0
    for x in spec.split():
        if x.startswith("R"): t += float(x[1:]); continue
        p, d = x.split("/"); d = float(d)
        addv(role, [(t, d * 0.94, N(p) + tr, min(118, vel + (10 if d >= 1 else 0) + random.randint(-4, 4)), "'" if d <= 0.25 else ("<" if d >= 2 else ""))]); t += d
    assert abs(t - t0 - 4) < 1e-6, spec
b = B0["前奏"]
for i in range(8):
    lead_bar(LEADM[i], (b + i) * 4)
    cp("R", "syn_bg", b + i, srcs(INTRO + SPARSE, 8)[i], vs=0.8)
    if i >= 4: cp("L", "syn_lh", b + i, srcs(SPARSE, 4)[i - 4]); cp("B", "bass", b + i, srcs(SPARSE, 4)[i - 4], vs=0.9)
    if i >= 6: cpdrums(b + i, srcs(SPARSE, 4)[i - 4], keep=("hihat",))
fill(b + 7, 4)
# 半サビ: 夜の真ん中。曲1の5〜12小節の弾き方（左手・右手は歌の下・ベース・ドラム）
b = B0["半サビ"]
for i, src in enumerate(srcs(SPARSE + MID, 8)):
    cp("L", "syn_lh", b + i, src); cp("R", "syn_bg", b + i, src, vs=0.85); cp("B", "bass", b + i, src); cpdrums(b + i, src)
    if i % 4 == 0: keys_pad(b + i, vel=56, d=8, mark="<")
crash(b); fill(b + 7, 2)
# B1: 4小節のばす長い句。ソウの鍵盤ののばしと左手、ベースは曲1の弾き方を少し弱く、ドラムは半分（キックとスネアだけ）
b = B0["B1"]
for i, src in enumerate(srcs(MID, 8)):
    keys_pad(b + i, vel=60 + i * 2, mark="<" if i % 2 == 0 else ""); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src, vs=0.9)
    cpdrums(b + i, src, keep=("kick", "snare"))
    if i >= 4: cp("R", "syn_bg", b + i, src, vs=0.7, hi=88)
fill(b + 7, 1)
# A: 1拍早く食って入る歌。はじめの4小節は左手だけ（話すように）→ ベースとドラム → 右手がうすく
b = B0["A"]
for i, src in enumerate(srcs(SPARSE, 12)):
    cp("L", "syn_lh", b + i, src)
    if i >= 4: cp("B", "bass", b + i, src); cpdrums(b + i, src)
    if i >= 8: cp("R", "syn_bg", b + i, srcs(MID, 4)[i - 8], vs=0.75)
fill(b + 11, 3)
# B2: 高い所から下りる。曲1の9〜12小節の弾き方を全部（右手もこく）
b = B0["B2"]
for i, src in enumerate(srcs(MID, 8)):
    cp("L", "syn_lh", b + i, src); cp("R", "syn_bg", b + i, src, vs=0.85); cp("B", "bass", b + i, src); cpdrums(b + i, src)
    keys_stab(b + i, vel=64, offs=(0.75, 2.75) if i % 2 == 0 else (1.5, 3.5))
crash(b); fill(b + 7, 4)
# 静けさ1: 書いては消して。左手（曲1の1〜4小節）とソウの鍵盤だけ。Fm6 の小節は鍵盤がふくらむ
b = B0["静けさ1"]
for i, src in enumerate(srcs(INTRO, 8)):
    cp("L", "syn_lh", b + i, src, vs=0.9); keys_pad(b + i, vel=64 if CH[b + i] == "Fm6" else 58, mark="<")
    if i >= 4: cp("R", "syn_bg", b + i, src, vs=0.65, lo=72)
# 語り1: ファンクの16分。ベースは曲1の13〜20小節の弾き方（細かい）、右手はまばら
b = B0["語り1"]
for i, src in enumerate(srcs(DENSE, 10)):
    funk(b + i); cp("B", "bass", b + i, src); cp("L", "syn_lh", b + i, srcs(MID, 4)[i % 4], vs=0.8)
    if i >= 2: cp("R", "syn_bg", b + i, srcs(SPARSE, 4)[i % 4], vs=0.7)
crash(b); fill(b + 9, 1)
# 静けさ2: 答えを待つのがこわい。左手（曲1の21〜24小節＝終わりの弾き方）とソウの鍵盤。後半から右手がまばらに戻る
b = B0["静けさ2"]
for i, src in enumerate(srcs(END, 12)):
    cp("L", "syn_lh", b + i, src, vs=0.9); keys_pad(b + i, vel=62 if CH[b + i] == "Fm6" else 58, mark="<" if i % 3 == 0 else "")
    if i >= 6: cp("R", "syn_bg", b + i, srcs(INTRO, 4)[i % 4], vs=0.7)
    if i >= 9: cp("B", "bass", b + i, srcs(MID, 4)[i % 4], vs=0.85)
fill(b + 11, 3)
# サビ1・サビ2: 曲1の13〜20小節の弾き方（いちばん細かい）。3・3・2 のキックを足す。サビ2は鍵盤の刻みも
def chorus(name, stab=False, heavy=False):
    b = B0[name]
    for i, src in enumerate(srcs(DENSE, dict((n, l) for n, l, _ in SC)[name])):
        cp("R", "syn_bg", b + i, src, vs=0.85); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src); cpdrums(b + i, src); tresillo(b + i)
        keys_pad(b + i, vel=62 + (i % 4) * 2, mark="<" if i % 2 == 0 else "", oct_=12 if heavy else 0)
        if stab: keys_stab(b + i, vel=68)
        if heavy:
            from song1_expr import chord
            kn = 33 + (chord(CH[b + i])[2] - 9) % 12
            for o in (0, 1.5, 3): addv("hkick", [(b * 4 + i * 4 + o, 0.9, kn, 108 if o == 0 else 94, "")])
    crash(b)
chorus("サビ1"); crash(B0["サビ1"] + 4)
chorus("サビ2", stab=True); crash(B0["サビ2"] + 4); fill(B0["サビ2"] + 7, 4)
# 語り2: 押した・届いた・読まれた… ファンクの16分、左手、まばらな右手。「ふるえた」の小節でバイブ（別のステム）
b = B0["語り2"]
for i, src in enumerate(srcs(MID, 8)):
    funk(b + i) if i < 7 else None; cp("L", "syn_lh", b + i, src, vs=0.85); cp("B", "bass", b + i, srcs(DENSE, 8)[i], vs=0.9)
    if i in (2, 5): cp("R", "syn_bg", b + i, src, vs=0.7)
hit("crash", (b + 7) * 4, "X")
# 返事: 小さな星。鍵盤ののばしと、左手、右手は高い所だけ
b = B0["返事"]
for i, src in enumerate(srcs(INTRO, 4)):
    keys_pad(b + i, vel=62, mark="<"); cp("L", "syn_lh", b + i, src, vs=0.85); cp("R", "syn_bg", b + i, src, vs=0.8, lo=76)
fill(b + 3, 2)
# フック: 歌なし。曲1の右手（13〜20）を前に。鍵盤の刻みとドラム、3・3・2 のキック
b = B0["フック"]
for i, src in enumerate(srcs(DENSE, 12)):
    cp("R", "syn", b + i, src); cp("L", "syn_lh", b + i, src); cp("B", "bass", b + i, src); cpdrums(b + i, src); tresillo(b + i)
    keys_stab(b + i, vel=70, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
crash(b); crash(b + 8); fill(b + 7, 1); fill(b + 11, 3)
# ラスサビ: いちばん強い（音程のあるキックも 3・3・2）
chorus("ラスサビ", stab=True, heavy=True); crash(B0["ラスサビ"] + 4)
# 終わり: 曲1の5〜12小節 → 21〜24小節の弾き方で薄くしていき、歌の最後の音で止まる（後奏なし）
b = B0["終わり"]
for i, src in enumerate(srcs(SPARSE + END, 8)):
    cp("L", "syn_lh", b + i, src, vs=0.9)
    if i < 6: cp("B", "bass", b + i, src, vs=0.9); cp("R", "syn_bg", b + i, src, vs=0.75)
    if i < 4: cpdrums(b + i, src)
    elif i < 6: cpdrums(b + i, src, keep=("hihat",))
    keys_pad(b + i, vel=60 - max(0, i - 5) * 2, mark="<" if i % 2 == 0 else "")

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
HALF = [L("R2 ひ/E4/.5 と/E4/.5 こ/G4/.5 と/A4/.5 で/C5/1 R.5 い/B4/.5 い/A4/.5 の/G4/.5 に/A4/1"),
        L("R2 ゆ/E4/.5 び/E4/.5 が/D4/1 う/E4/.5 ご/G4/.5 か/A4/.5 な/G4/.5 い/E4/2"),
        L("R2 よ/A4/.5 る/A4/.5 の/C5/1 ま/E5/.5 ん/D5/.5 な/C5/.5 か/B4/.5 で/A4/2"),
        L("R2 ひ/G4/.5 か/A4/.5 る/B4/1 ち/C5/.5 い/B4/.5 さ/A4/.5 な/G4/.5 ま/E4/1 ど/E4/1")]
B1V = [L("R.5 だ/C5/.5 R.5 れ/C5/.5 に/C5/.5 で/D5/.5 も/E5/1 す/D5/.5 ぐ/C5/.5 に/B4/1 こ/A4/.5 た/B4/.5 え/C5/.5 る/D5/.5 の/E5/2 に/D5/2 R4", 16),
       L("R.5 あ/C5/.5 R.5 な/C5/.5 た/C5/.5 に/D5/.5 だ/F5/.5 け/E5/.5 お/D5/.5 く/C5/.5 れ/B4/1 る/A4/1 R1 へ/G4/1 ん/A4/1 じ/E4/2 R4", 16)]
AV = [L("し/A3/1 ご/C4/.25 と/C4/.25 の/E4/.5 れ/E4/.25 ん/E4/.25 ら/G4/.5 く/A4/.5 R.5 と/G4/.25 も/G4/.25 だ/E4/.5 ち/D4/.5 の/E4/.5 そ/G4/.5 う/A4/.5 だ/G4/.5 ん/E4/.5 い/A3/1 "
        "つ/C4/.5 も/C4/.5 な/E4/.5 ら/G4/1 ま/A4/.5 ば/G4/.5 た/E4/.5 き/D4/.5 で/E4/.5 か/G4/.5 え/A4/.5 せ/C5/.5 る/B4/.5 だ/A3/1 "
        "い/C4/.5 じょ/C4/.5 う/C4/.5 ぶ/E4/.5 R.5 ま/G4/.5 か/A4/.5 せ/G4/.5 て/E4/1 ま/G4/.5 た/A4/.5 あ/C5/.5 し/B4/.5 た/A4/.5 な/A3/.5 "
        "の/A3/.5 に/C4/.5 R.5 い/E4/.5 ま/E4/.5 わ/D4/.5 R1 も/C4/.5 じ/D4/.5 が/E4/1 に/G4/.5 げ/E4/.5 る/D4/.5 と/A3/.5 "
        "け/C4/.5 い/E4/.5 の/G4/.5 は/A4/1 り/G4/.5 だ/E4/.5 け/D4/.5 す/E4/.5 す/G4/.5 ん/A4/.5 で/C5/.5 ゆ/B4/.5 く/A4/1 て/A3/.5 "
        "の/C4/.5 ひ/E4/.5 ら/G4/.5 の/A4/1 な/G4/.5 か/E4/.5 で/D4/.5 ね/E4/.5 つ/G4/.5 を/A4/1 も/G4/.5 つ/E4/1.5", 49)]
B2V = [L("む/E5/.5 ね/E5/.5 の/D5/.5 お/C5/.5 く/B4/.5 の/A4/.5 ひ/G4/.5 と/A4/.5 こ/B4/.5 と/A4/.5 が/E4/1 R2"),
       L("ど/F5/1 こ/E5/.5 に/D5/.5 も/C5/.5 み/B4/.5 つ/A4/.5 か/G4/.5 ら/A4/.5 な/B4/.5 い/C5/3"),
       L("ひ/E5/.5 き/E5/.5 だ/D5/.5 し/C5/.5 を/B4/.5 ぜ/C5/.5 ん/B4/.5 ぶ/A4/.5 あ/G4/.5 け/A4/.5 て/B4/.5 も/G4/2.5"),
       L("こ/E5/1 と/D5/.5 ば/C5/.5 が/B4/1 た/A4/.5 り/G#4/.5 な/A4/1 い/B4/3")]
Q1 = [L("R1 か/A4/.5 い/G4/.5 て/E4/1 わ/D4/1 け/E4/1 し/G4/1 て/A4/2 R4 R4", 16),
      L("R1 け/A4/.5 し/C5/.5 て/E5/1 わ/D5/1 か/C5/1 い/B4/1 て/A4/2 R4 R4", 16)]
RAP1 = [L("R2 げ/A4/.25 ん/A4/.25 き/A4/.5 わ/G4/.5 ふ/E4/.5 つ/G4/.5 う/A4/.5 す/C5/.5 ぎ/A4/1 R1.5"),
        L("R2 あ/C5/.25 い/C5/.25 た/C5/.5 い/B4/.5 わ/A4/.5 ま/G4/.5 だ/A4/.5 R.5 は/E5/.5 や/D5/.5 い/C5/1.5"),
        L("R2 お/A4/.25 つ/A4/.25 か/A4/.25 れ/A4/.25 さ/G4/.5 ま/E4/.5 わ/G4/.5 し/A4/.25 ご/A4/.25 と/C5/.5 の/B4/.5 か/A4/.5 お/A4/1.5"),
        L("R2 ね/E5/.5 て/E5/.5 た/D5/.5 わ/C5/.5 ず/B4/.5 る/A4/.5 い/G4/.5 R.5 き/A4/.5 が/B4/.5 す/C5/.5 る/A4/.5"), L("R4 R4")]
Q2 = [L("R.5 ほ/E4/.5 R.5 ん/E4/.5 と/E4/.5 う/G4/.5 わ/A4/1 き/C5/.5 づ/B4/.5 い/A4/.5 て/G4/.5 る/E4/2 R4", 12),
      L("R.5 こ/G4/.5 R.5 た/G4/.5 え/G4/.5 を/A4/.5 ま/C5/.5 つ/B4/.5 の/A4/.5 が/G4/.5 こ/A4/.5 わ/C5/.5 い/D5/1 だ/C5/.5 け/B4/.5 R4", 12),
      L("R.5 た/A4/.5 い/A4/.5 く/G4/.5 つ/E4/.5 な/D4/.5 ふ/E4/.5 り/G4/.25 で/A4/.25 ま/C5/.5 く/B4/.5 ら/A4/.5 に/G4/.5 か/A4/.5 お/G4/.5 を/E4/1 う/D4/1 め/E4/1 る/A3/2", 12),
      L("R.5 い/C5/.5 R.5 つ/C5/.5 も/C5/.5 の/D5/.5 わ/E5/.5 た/D5/.5 し/C5/.5 わ/B4/.5 ど/A4/.5 こ/G4/.5 え/A4/1 き/C5/.5 え/B4/.5 た/A4/1 の/E4/2 R1", 12)]
CH1 = [L("お/E4/1 く/A4/.5 れ/A4/.5 お/A4/1 く/C5/.5 れ/C5/.5 ひ/E5/1 と/D5/.5 こ/C5/.5 と/B4/.5 だ/C5/.5 け/A4/1 せ/E4/1 "
         "か/A4/.5 い/C5/.5 の/B4/.5 す/A4/.5 み/G4/.5 で/A4/.5 R1 ひ/C5/.5 か/D5/.5 る/E5/1 ほ/D5/.5 し/C5/.5 ゆ/E4/1 "
         "び/A4/.5 さ/A4/.5 き/C5/.5 ひ/E5/.5 と/D5/.5 つ/C5/.5 で/B4/1 と/C5/.5 ど/D5/.5 く/E5/.5 の/F5/.5 に/E5/1 こ/E4/1 "
         "ん/A4/1 な/G4/.5 に/A4/.5 と/C5/1 お/B4/1 い/A4/4", 33)]
CH2 = [L("す/A4/.25 き/A4/.25 だ/A4/.25 よ/A4/.25 な/E5/1.5 ん/D5/.5 て/C5/1 い/B4/.5 え/C5/.5 な/D5/.5 い/C5/.5 け/B4/.5 ど/A4/1.5"),
       L("お/A4/.25 や/A4/.25 す/A4/.25 み/A4/.25 く/F5/1 ら/E5/.5 い/D5/.5 な/C5/.5 ら/B4/.5 い/C5/.5 え/D5/.5 る/E5/.5 か/D5/.5 な/E5/2"),
       L("こ/E5/.25 こ/E5/.25 ろ/E5/.25 の/E5/.25 ま/A4/1 ど/B4/.5 を/C5/.5 す/D5/1 こ/E5/.5 し/D5/.5 あ/C5/.5 け/B4/.5 て/A4/2"),
       L("し/A4/.5 ず/A4/.5 か/A4/.5 に/C5/.5 お/E5/1 く/D5/1 る/A4/2 R2")]
RAP2 = [L("R1 お/E4/.5 し/G4/.5 た/A4/1 R1", 4), L("R1 と/A4/.5 ど/A4/.5 い/C5/.5 た/B4/1 R.5", 4), L("R1 よ/C5/.5 ま/C5/.5 れ/D5/.5 た/E5/1 R.5", 4),
        L("R2 ま/E5/.5 だ/D5/1.5", 4), L("R2 ま/D5/.5 だ/C5/1.5", 4), L("R1 ま/C5/.5 だ/B4/.5 か/A4/.5 な/G4/1.5", 4),
        L("R1 ふ/E4/.5 る/G4/.5 え/A4/.5 た/C5/1.5", 4), L("R1 ひ/E5/1 か/D5/1 る/E5/1", 4)]
REPLY = [L("R.5 お/G4/.5 R.5 や/G4/.5 す/G4/.5 み/A4/.5 の/C5/1 あ/B4/.5 と/A4/.5 に/G4/3"),
         L("R.5 ち/C5/.5 い/C5/.5 さ/D5/.5 な/E5/.5 ほ/E5/1 し/D5/.5 が/C5/.5 ひ/D5/.5 と/E5/1 つ/C5/2")]
LASTV = [L("R.5 す/C5/.5 R.5 き/C5/.5 だ/C5/.5 よ/D5/.5 わ/E5/1 あ/F5/1 し/E5/.5 た/D5/.5 の/C5/1 た/B4/.5 め/C5/.5 に/A4/4 R4", 16),
         L("R.5 こ/C5/.5 R.5 ん/C5/.5 や/C5/.5 わ/D5/.5 ほ/E5/1 し/E5/.5 で/D5/.5 じゅ/C5/1 う/B4/.5 ぶ/C5/.5 ん/E5/5 R4", 16)]
ENDV = [L("だ/C5/1 れ/C5/.5 に/C5/.5 で/D5/.5 も/E5/1 す/D5/.5 ぐ/C5/1 こ/B4/.5 た/A4/.5 え/B4/.5 る/C5/1 わ/A4/.5 た/G4/.5 し/A4/.5 が/E4/3 あ/A4/1 "
          "な/C5/.5 た/C5/.5 に/D5/.5 だ/E5/1 け/D5/.5 R1 ま/C5/1 よ/B4/1 う/A4/2 R3 そ/E4/1 "
          "れ/G4/.5 も/A4/.5 R1 わ/C5/1 る/B4/1 く/A4/1 な/G4/1 い/A4/2", 33)]
VOC = []
def place(name, lines, off=0.0):
    t = B0[name] * BEATS + off
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((t, k, N(p), d))
            t += d
    return t
place("半サビ", HALF); place("B1", B1V); place("A", AV, -1.0); place("B2", B2V); place("静けさ1", Q1); place("語り1", RAP1); place("静けさ2", Q2)
place("サビ1", CH1, -1.0); place("サビ2", CH2); place("語り2", RAP2); place("返事", REPLY); place("ラスサビ", LASTV); place("終わり", ENDV, -1.0)
VOC.sort()
for i in range(len(VOC) - 1): assert VOC[i][0] + VOC[i][3] <= VOC[i + 1][0] + 1e-6, ("歌が重なる", VOC[i], VOC[i + 1])
END_BEAT = VOC[-1][0] + VOC[-1][3]                                           # 歌の最後の音で止まる（後奏なし）
assert END_BEAT <= TOTAL * 4 + 1e-6, END_BEAT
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
        "lead": ("リード（前奏・キーボードの弾き方）", "kfbPulseGlide", "lead", 0.13, [{"type": "pingpong", "beats": 0.75, "mix": 0.1, "feedback": 0.22}] + SP),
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
js = dict(title="既読の三秒前（歌：重音テト・仮）", description="仮: える姉さんの曲 8（名前は歌詞に入れない）。ひとりにだけ返事ができない、恋の歌。伴奏は旭さんの曲1の弾き方を1音ずつ写して、新しい和音に当てはめた（song1_expr）。",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False,
          chords=" ".join(CH[i] for i in range(TOTAL)), parts=parts, sections=[{"kind": k, "bars": l} for _, l, k in SC],
          vocals=[{"voice": "teto", "notes": vocal_notes(), "volume": 0.74, "pan": 0, "reverb": 0.18, "vibrato": 30, "vibratoRate": 5.3}], vocalLevel=0.62)
path = sys.argv[1]; json.dump(js, open(path, "w"), ensure_ascii=False, indent=1)
print(f"○ パート {len(parts)}・{TOTAL} 小節・歌 {len(VOC)} 音・歌の終わり {END_BEAT / 4:.2f} 小節")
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
teto_voice(path, "whisper")
def tune(x):
    mk = ""; k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
    if x["scene"] in ("静けさ1", "静けさ2", "返事", "半サビ"): mk += "?"               # 夜の真ん中・書いては消して・待つのがこわい・星は、そっと
    elif k == "chorus" and x["head"]: mk += "!"
    if up and x["midi"] >= x["prev"] + 5 and x["scene"] not in ("語り1", "語り2"): mk += "/"
    if L_ >= 1.0 and x["scene"] not in ("A", "語り1", "語り2"): mk += "~"
    return mk
remark(path, S, tune)
vocal_polish(path, S, {"verse": 8, "pre": 14, "chorus": 22, "bridge": 10, "intro": 0, "interlude": 0, "solo": 0, "outro": 8},
             scoop=0.3, slash=0.6, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
dyn = []
base = {"verse": -0.06, "pre": 0.02, "chorus": 0.12, "bridge": -0.2, "outro": -0.1}
for n_, b0, l_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, l_, 2):
        st = (b0 + q) * BEATS; bs = base[k_] + (0.06 if n_ == "ラスサビ" else -0.12 if n_ == "半サビ" else 0)
        dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
js = json.load(open(path)); js["vocals"][0]["dynamics"] = dyn; js["vocals"][0]["debreath"] = 0.5; json.dump(js, open(path, "w"), ensure_ascii=False)
sing_ends(path, S, human=0.5)

# ---------- この曲だけの音: 数字で作ったスマホのバイブ（ブブッ） ----------
def make_buzz(out):
    import soundfile as sf
    SR = 44100; beat = 60 / BPM; total = int(TOTAL * 4 * beat * SR) + SR; y = np.zeros(total)
    def buzz(t0, dur, amp):
        n = int(dur * SR); t = np.arange(n) / SR
        x = np.sign(np.sin(2 * np.pi * 172 * t)) * 0.5 + np.sin(2 * np.pi * 344 * t) * 0.3            # モーターのうなり
        x *= (0.6 + 0.4 * np.sin(2 * np.pi * 31 * t)) * np.minimum(1, t / 0.008) * np.minimum(1, (dur - t) / 0.02)
        x += 0.15 * np.random.default_rng(int(t0 * 10)).standard_normal(n) * np.exp(-t / 0.05)       # 机に当たる音
        i0 = int(t0 * SR); y[i0:i0 + n] += x * amp
    for bar, beat_ in ((B0["語り2"] + 6, 1), (B0["返事"] + 1, 3)):                                  # 「ふるえた」と、星が返ってきた時
        t = (bar * 4 + beat_) * beat; buzz(t, 0.18, 0.5); buzz(t + 0.28, 0.24, 0.5)
    from scipy.signal import butter, sosfiltfilt
    y = sosfiltfilt(butter(4, [90, 4000], "bandpass", fs=SR, output="sos"), y)
    y = y / (np.abs(y).max() + 1e-12) * 0.7
    sf.write(out, np.stack([y, y * 0.92], 1), SR); print("○ バイブの音:", out)
if "--buzz" in sys.argv: make_buzz(sys.argv[sys.argv.index("--buzz") + 1])
