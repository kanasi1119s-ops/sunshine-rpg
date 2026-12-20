#!/usr/bin/env python3
# U17-19「夜明けの窓口」（仮）— える姉さんの曲 3（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-20）
# 人間「（曲1を1曲にした版を聞いて）めちゃくちゃ良い。この曲調、リズム、旋律大事。これ活かしてボカロ曲作ろう。コンセプトは皆のことを承るえる姉さん」
#   →（歌詞と曲を決める表）→「良い」。見せたあとに気づいた「っ」: サビ2「めぐってくる」→「めぐりくる」（人間に伝えた）
# 物語: 朝から夜まで、みんなの頼みや悩みを「うけたまわりました」と受けとめる人。夜、最後の一人を見送ったら、机にお返しのグラス。今日は自分も甘えていいかな。
# 曲調・リズム・旋律の芯: 旭さんの曲1（MIDI。/tmp/song1in/s.mid。SONG1_MIDI で変えられる）と、U17-18（曲1を1曲にした版）のまま。
#   伴奏は曲1の右手（16分で大きく跳ぶ）と左手の和音、ベース、ドラムをそのまま使い、歌の場面では右手を小さくする。
#   歌の旋律はあたらしく書いた（Aメロは話すように低く同じ音と休み・Bメロは長い音でじわっと上がる・サビは曲1の右手の「C#5 C#5 E5 B4」の跳ぶ形）。
# 形: 前奏4 A1 8 A2 8 B1 8 サビ1 16 間奏8 A3 8 B2 8 サビ2 16 ソロ16 静けさ8 ラスサビ24（1音上げて嬰ニ短調）後奏8 ＝140小節（約4分15秒）
# この曲だけのもの: 静けさの「今日は わたしの 番だよ」で、512鍵のピアノが旋律を半音より細かくすべる（別に作った音をステムに足す）
# 声: クリア（1曲通して1種類）。調声: サビの頭を強く・跳ぶ所でしゃくる・のばす音にビブラート・A3 は弱く
# 使い方: python3 assets-src/ai-songs/_gen/u17_19_eru_madoguchi.py 出力.json [--piano512 出力.wav]
import sys, json, random, os
import numpy as np
import mido
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MIDI = os.environ.get("SONG1_MIDI", "/tmp/song1in/s.mid")
BPM = 132; BEATS = 4; TOTAL = 140
random.seed(1219)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s):
    s = s.replace("b", "")
    return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)

# ---------- 場面 ----------
SC = [("前奏", 4, "intro"), ("A1", 8, "verse"), ("A2", 8, "verse"), ("B1", 8, "pre"), ("サビ1", 16, "chorus"), ("間奏", 8, "interlude"),
      ("A3", 8, "verse"), ("B2", 8, "pre"), ("サビ2", 16, "chorus"), ("ソロ", 16, "solo"), ("静けさ", 8, "bridge"), ("ラスサビ", 24, "chorus"), ("後奏", 8, "outro")]
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
assert _b == TOTAL

# ---------- 曲1を読む ----------
def read_midi(path):
    m = mido.MidiFile(path); tpb = m.ticks_per_beat; out = {}
    for ti, tr in enumerate(m.tracks):
        t = 0; on = {}; ev = []
        for x in tr:
            t += x.time
            if x.type == "note_on" and x.velocity > 0: on.setdefault(x.note, []).append(t)
            elif x.type == "note_off" or (x.type == "note_on" and x.velocity == 0):
                if on.get(x.note): s = on[x.note].pop(0); ev.append((s / tpb, (t - s) / tpb, x.note))
        if ev: out[ti] = sorted(ev)
    return out
SK = read_midi(MIDI); SYN, BAS, DRM = SK[1], SK[2], SK[3]
def bars_of(ev, b0, b1, shift_bars=0, tr=0, hand=None):
    s0, s1 = (b0 - 1) * BEATS, b1 * BEATS
    return [(s - s0 + shift_bars * BEATS, d, p + tr) for s, d, p in ev if s0 <= s < s1 and (hand is None or (p >= 60) == (hand == "R"))]
ROLES = {}
def add(role, evs, vel=None, mark=""):
    ROLES.setdefault(role, []).extend((s, d, p, vel, mark) for s, d, p in evs)
GRID = {}
def hit(inst, beat, ch="x"):
    k = int(round(beat * 4)); g = GRID.setdefault(inst, {}); g[k] = ch if g.get(k) not in ("X",) or ch == "X" else g[k]
def drums_from(shift_bars, b0, b1, keep=("kick", "snare", "hihat")):
    MAP = {36: "kick", 35: "kick", 38: "snare", 40: "snare", 42: "hihat", 44: "hihat"}
    for s, d, p in bars_of(DRM, b0, b1, shift_bars):
        inst = MAP.get(p)
        if inst in keep:
            k = int(round(s * 4)); acc = (k % 4 == 0) if inst != "hihat" else (k % 2 == 0)
            hit(inst, s, "X" if acc else "x")
CH = {}
TONES = {"A": [9, 13, 16, 11], "B": [11, 16, 18, 13], "C#m": [13, 16, 20, 23], "E/G#": [8, 16, 20, 11], "C#m/G#": [8, 13, 16, 23]}
FLOW1 = ["A", "B", "C#m", "E/G#"]; FLOW2 = ["A", "B", "C#m", "C#m/G#"]
FLOW1_N = ["Asus2", "Bsus4", "C#m7", "E/G#"]; FLOW2_N = ["Aadd9", "Bsus4", "C#m7", "C#m7/G#"]
ROOT = {"A": 9, "B": 11, "C#m": 1, "E/G#": 8, "C#m/G#": 8}
SKETCH_CH = ["Esus2", "C#m7", "Esus2", "C#m7", "Asus2", "C#m7", "Asus2", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7",
             "Aadd9", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7", "C#m7", "Aadd9/C#", "C#m7/E", "Esus4"]
def bass_root(c, tr=0): r = (ROOT[c] + tr) % 12; return 36 + r - (12 if r > 7 else 0)

# ================= 伴奏 =================
b = B0["前奏"]; add("syn", bars_of(SYN, 1, 4, b)); drums_from(b, 1, 4)
for i in range(4): CH[b + i] = SKETCH_CH[i]
# A1: 曲1の左手の和音だけ（5〜12小節）。歌は話すように
b = B0["A1"]; add("syn_lh", bars_of(SYN, 5, 12, b, hand="L"))
for i in range(8): CH[b + i] = FLOW1_N[i % 4]
for i in range(8): hit("hihat", (b + i) * 4 + 2, "x") if i % 2 == 1 else None
# A2: 左手＋ベース＋ドラム（曲1の5〜12）。右手はうすく
b = B0["A2"]; add("syn_lh", bars_of(SYN, 5, 12, b, hand="L")); add("syn_bg", bars_of(SYN, 5, 12, b, hand="R")); add("bass", bars_of(BAS, 5, 12, b)); drums_from(b, 5, 12)
for i in range(8): CH[b + i] = FLOW1_N[i % 4]
hit("crash", b * 4, "X")
# B1: ソウの鍵盤がのびる・ベースは長く・ドラムは半分のノリ
b = B0["B1"]
for i in range(8):
    c = FLOW2[i % 4]; CH[b + i] = FLOW2_N[i % 4]; r = ROOT[c] % 12; t0 = (b + i) * 4
    add("keys", [(t0, 4, p) for p in (52 + r - (12 if r > 7 else 0) + 12, 56 + r - (12 if r > 7 else 0) + 12, 59 + r - (12 if r > 7 else 0) + 12)], vel=64 + i * 3, mark="<" if i % 2 == 0 else "")
    add("bass", [(t0, 2.5, bass_root(c)), (t0 + 2.5, 1.5, bass_root(c))])
    hit("kick", t0, "X"); hit("snare", t0 + 2, "X")
    for e in range(4): hit("hihat", t0 + e, "x")
    if i == 7:
        for k in range(8): hit("snare", t0 + 2 + k * 0.25, "x")
add("syn_lh", bars_of(SYN, 9, 12, b, hand="L")); add("syn_lh", bars_of(SYN, 9, 12, b + 4, hand="L"))
# サビ1・サビ2: 曲1の13〜20を2回（右手は歌の下で小さく）。サビ2は音程のあるキックと裏のベースも
def chorus_block(name, tr=0, heavy=False, reps=2):
    b = B0[name]
    for rep in range(reps):
        sh = b + rep * 8
        add("syn_bg", bars_of(SYN, 13, 20, sh, tr, hand="R")); add("syn_lh", bars_of(SYN, 13, 20, sh, tr, hand="L"))
        add("bass", bars_of(BAS, 13, 20, sh, tr)) if not heavy else None
        drums_from(sh, 13, 20, keep=("kick", "snare", "hihat") if not heavy else ("snare", "hihat"))
        for i in range(8): CH[sh + i] = {"Aadd9": "Badd9", "C#m7": "D#m7"}.get(SKETCH_CH[12 + i], SKETCH_CH[12 + i]) if tr else SKETCH_CH[12 + i]
        hit("crash", sh * 4, "X")
    if heavy:
        for i in range(8 * reps):
            c = FLOW2[i % 4]; t0 = (b + i) * 4; kn = bass_root(c, tr)
            for q in range(4):
                add("hkick", [(t0 + q, 0.9, kn)], vel=110 if q == 0 else 100); hit("kick", t0 + q, "X" if q == 0 else "x")
                add("tail", [(t0 + q + 0.5, 0.45, kn)], vel=80, mark="<")
            r = (ROOT[c] + tr) % 12
            for i_, (o, d) in enumerate(((0, 0.75), (0.75, 0.75), (1.5, 0.5), (2, 0.75), (2.75, 0.75), (3.5, 0.5))):
                add("keys_st", [(t0 + o, d * 0.8, 60 + r + t % 12 - (12 if r + t % 12 > 14 else 0)) for t in (0, TONES[c][1], TONES[c][2])], vel=92 if i_ in (0, 3) else 74, mark="'")
chorus_block("サビ1")
# 間奏: 曲1の本編2（右手を前に）
b = B0["間奏"]; add("syn", bars_of(SYN, 13, 20, b)); add("bass", bars_of(BAS, 13, 20, b)); drums_from(b, 13, 20)
for i in range(8): CH[b + i] = SKETCH_CH[12 + i]
hit("crash", b * 4, "X")
# A3: 楽器を減らす（左手の5度とベースだけ）
b = B0["A3"]
for i in range(8):
    c = FLOW1[i % 4]; CH[b + i] = FLOW1_N[i % 4]; r = ROOT[c] % 12
    add("lh5", [((b + i) * 4, 4, 48 + r), ((b + i) * 4, 4, 55 + r)], vel=56, mark="<" if i == 0 else "")
    add("bass", [((b + i) * 4, 3.5, bass_root(c))], vel=60)
add("fx", [(b * 4 - 0.8 * BPM / 60, 0.8 * BPM / 60, 69)], vel=70)               # 止まる音で夜へ
# B2: B1 を高く。だんだん細かくなるスネア
b = B0["B2"]
for i in range(8):
    c = FLOW2[i % 4]; CH[b + i] = FLOW2_N[i % 4]; r = ROOT[c] % 12; t0 = (b + i) * 4
    add("keys", [(t0, 4, p) for p in (64 + r - (12 if r > 7 else 0), 68 + r - (12 if r > 7 else 0), 71 + r - (12 if r > 7 else 0))], vel=66 + i * 3, mark="<" if i % 2 == 0 else "")
    add("bass", [(t0 + q, 0.5, bass_root(c)) for q in (0, 1, 2, 3)])
    for q in range(4): hit("kick", t0 + q, "X" if q == 0 else "x")
    sub = 1 if i < 2 else 0.5 if i < 5 else 0.25
    s = 0.0
    while s < 4 - 1e-6: hit("snare", t0 + s, "X" if abs(s % 1) < 1e-6 else "x"); s += sub
add("syn_lh", bars_of(SYN, 9, 12, b, hand="L")); add("syn_lh", bars_of(SYN, 9, 12, b + 4, hand="L"))
add("fx", [(B0["サビ2"] * 4 - 7.0 * BPM / 60, 7.0 * BPM / 60, 60)], vel=80)
chorus_block("サビ2", heavy=True); add("fx", [(B0["サビ2"] * 4, 3, 64)], vel=100)
# ソロ: 歯切れのよいリード（2小節ずつ問いと答え）。ハットは8分で裏を強く
SCL = [1, 3, 4, 6, 8, 9, 11]
def solo_phrase(t0, c, rise, rng):
    rh = rng.choice([[0.5, 0.25, 0.25, 0.5, 0.5, 1, 1], [0.25, 0.25, 0.5, 0.75, 0.25, 1, 1], [1, 0.5, 0.5, 0.25, 0.25, 0.5, 1], [0.75, 0.75, 0.5, 0.5, 0.25, 0.25, 1]])
    ch = sorted(p for p in (60 + 12 * o + t % 12 for o in (0, 1, 2) for t in TONES[c]) if 64 <= p <= 93)
    cur = rng.choice(ch[1:4]) + rise; t = 0.0; out = []
    for i, d in enumerate(rh):
        if t >= 8: break
        if rng.random() < 0.15 and i > 0: t += d; continue
        step = rng.choice([-2, -1, 1, 2, 3, -3, 5, -5, 7]); cand = cur + step
        while cand % 12 not in SCL: cand += 1 if step > 0 else -1
        if d >= 0.75: cand = min(ch, key=lambda q: abs(q - cand))
        cur = max(64, min(93, cand)); out.append((t0 + t, d * 0.9, cur)); t += d
    return out
rr = random.Random(1919); b = B0["ソロ"]
for ph in range(8): add("pluck", solo_phrase((b + ph * 2) * 4, FLOW2[(ph * 2) % 4], (ph // 2) * 2, rr))
for i in range(16):
    c = FLOW2[i % 4]; CH[b + i] = FLOW2_N[i % 4]; t0 = (b + i) * 4; r = ROOT[c] % 12
    for e in range(8): hit("hihat", t0 + e * 0.5, "X" if e % 2 else "x")
    hit("snare", t0 + 1, "X"); hit("snare", t0 + 3, "X"); hit("kick", t0, "X"); hit("kick", t0 + 2.5, "x")
    if i % 2 == 1: hit("kick", t0 + 1.75, "x")
    add("keys_st", [(t0 + o, 0.3, 64 + r + t % 12 - (12 if r + t % 12 > 11 else 0)) for o in (0.5, 1.5, 2.5, 3.5) for t in (0, TONES[c][2])], vel=64, mark="'")
for k in range(4): add("bass", bars_of(BAS, 9, 12, b + k * 4))
hit("crash", b * 4, "X")
# 静けさ: 楽器をなくしていく（1〜2小節は左手の5度とソウの鍵盤の余韻、3小節目から左手の5度だけ）。512鍵ピアノは別の音
QUIET = ["C#m", "E/G#", "A", "B", "C#m", "E/G#", "A", "B"]; b = B0["静けさ"]
for i in range(8):
    c = QUIET[i]; CH[b + i] = {"C#m": "C#m7", "E/G#": "E/G#", "A": "Aadd9", "B": "Bsus4"}[c]; r = ROOT[c] % 12
    if i < 6: add("lh5", [((b + i) * 4, 4, 48 + r), ((b + i) * 4, 4, 55 + r)], vel=54 - i * 2)
    if i < 2: add("keys", [((b + i) * 4, 3, p) for p in (64 + r - (12 if r > 7 else 0), 68 + r - (12 if r > 7 else 0))], vel=48)
add("fx", [(b * 4 - 0.8 * BPM / 60, 0.8 * BPM / 60, 69)], vel=80)
add("fx", [(B0["ラスサビ"] * 4 - 2, 2, 67)], vel=80); add("fx", [(B0["ラスサビ"] * 4 - 2, 2, 65)], vel=70)
# ラスサビ: 1音上げる（＋2）。3回目の8小節は、きらめく高い旋律も
TR = 2
chorus_block("ラスサビ", tr=TR, heavy=True, reps=3); add("fx", [(B0["ラスサビ"] * 4, 3, 64)], vel=110)
def topline(ev):
    by = {}
    for s, d, p in ev:
        if p >= 60 and (round(s, 4) not in by or p > by[round(s, 4)][2]): by[round(s, 4)] = (s, d, p)
    return sorted(by.values())
add("sparkle", [(s, d, p + 12 if p + 12 <= 96 else p) for s, d, p in topline(bars_of(SYN, 13, 20, B0["ラスサビ"] + 16, TR))], vel=70)
# 後奏: 曲1の終わり（21〜24）、最後の和音 C#m7/B を響かせる
b = B0["後奏"]; add("syn", bars_of(SYN, 21, 24, b)); add("bass", bars_of(BAS, 21, 24, b)); drums_from(b, 21, 24)
for i in range(4): CH[b + i] = SKETCH_CH[20 + i]
for i in range(4): CH[b + 4 + i] = "C#m7/B"
add("keys", [((b + 4) * 4, 15, p) for p in (47, 56, 61, 64, 68, 71)], vel=60, mark="<")

# ================= 歌 =================
#   1行＝2小節（8拍）。(かな, 音, 拍) と ("R", 拍)。サビの1〜8行は同じ旋律（言葉だけ変える）
def L(pairs):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - 8) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
A1 = [L("R.5 あ/C#4/.25 さ/C#4/.25 い/E4/.5 ち/E4/.25 ば/E4/.25 ん/C#4/.5 の/B3/1 R.5 れ/B3/.25 つ/B3/.25 に/D#4/.5 な/E4/.5 ら/E4/.25 ぶ/D#4/.25 こ/B3/.5 え/B3/1 R.5"),
      L("お/G#3/.25 と/G#3/.25 し/B3/.25 も/C#4/.25 の/E4/.5 R.5 た/E4/.25 め/D#4/.25 い/C#4/.5 き/B3/.5 R.5 ち/G#3/.25 い/B3/.25 さ/C#4/.5 な/C#4/.5 ね/D#4/.5 が/E4/.5 い/D#4/1 R.5"),
      L("R.5 ひ/C#4/.25 と/C#4/.25 つ/E4/.5 ず/E4/.25 つ/F#4/.75 R.5 て/E4/.5 の/C#4/.5 ひ/B3/.25 ら/B3/.25 で/D#4/.5 う/E4/.25 け/E4/.25 と/F#4/.5 め/E4/.5 て/D#4/1 R.5"),
      L("え/G#4/.5 が/G#4/.25 お/E4/.25 で/C#4/.5 R.25 こ/B3/.25 た/C#4/.25 え/E4/.25 る/E4/.5 R.5 う/F#4/.25 け/G#4/.25 た/G#4/.25 ま/F#4/.25 わ/E4/.5 り/E4/.5 ま/D#4/.5 し/C#4/.25 た/C#4/1.25 R.5")]
A2 = [L("R.5 い/E4/.25 そ/E4/.25 ぎ/F#4/.5 の/G#4/.5 た/G#4/.25 の/F#4/.25 み/E4/.5 も/E4/1 い/D#4/.25 え/D#4/.25 な/E4/.5 い/F#4/.5 な/F#4/.25 や/E4/.25 み/D#4/.5 も/B3/1 R.5"),
      L("じゅ/C#4/.25 ん/C#4/.25 ば/E4/.25 ん/E4/.25 な/G#4/.5 ん/F#4/.25 て/E4/.75 R.5 き/E4/.25 に/E4/.25 し/C#4/.5 な/D#4/.25 く/D#4/.25 て/E4/.5 R.5 い/G#4/.5 い/F#4/.5 よ/E4/1.5"),
      L("R.5 か/E4/.25 き/F#4/.25 と/G#4/.5 め/G#4/.5 た/A4/.5 R.25 か/G#4/.25 み/G#4/.25 の/F#4/.25 た/E4/.25 ば/E4/.25 わ/D#4/.5 た/D#4/.25 か/E4/.25 ら/F#4/.5 も/F#4/.5 の/D#4/1.5 R.5"),
      L("だ/C#4/.25 れ/C#4/.25 か/E4/.5 の/E4/.5 あ/G#4/.25 す/G#4/.25 に/B4/.5 R.5 は/G#4/.25 ん/G#4/.25 こ/F#4/.5 を/E4/.5 R.25 ひ/E4/.25 と/F#4/.5 つ/G#4/2 R.5")]
B1 = [L("ほ/B4/.5 ん/B4/.5 と/C#5/.5 う/B4/.5 わ/A4/1 R.5 わ/G#4/.25 た/A4/.25 し/B4/.5 の/B4/.5 む/B4/.25 ね/C#5/.25 の/B4/.5 お/A4/.5 く/G#4/.25 に/F#4/.25 も/E4/1"),
      L("し/G#4/.25 ま/G#4/.25 い/B4/.5 き/C#5/.5 れ/C#5/.5 な/B4/.5 い/G#4/1 R.5 あ/E4/.5 め/F#4/.5 が/G#4/.5 ふ/B4/.5 る/B4/.5 け/C#5/.25 れ/B4/.25 ど/G#4/1"),
      L("R.5 し/C#5/.25 め/C#5/.25 る/B4/.5 じ/C#5/.5 か/D#5/.25 ん/E5/.25 の/C#5/1 R.5 か/B4/.5 ね/C#5/.5 が/D#5/.5 な/E5/.5 る/F#5/.5 ま/E5/.5 で/D#5/1"),
      L("あ/E5/.5 か/D#5/.5 り/C#5/.5 わ/B4/.5 け/C#5/.25 さ/C#5/.25 な/D#5/.25 い/E5/.25 と/E5/1 き/D#5/.5 め/C#5/.5 て/B4/.5 い/C#5/.5 る/B4/1.5 R.5")]
# サビの旋律（8行分の音と拍）。言葉は行ごとに差しかえる（かなの数が合う行は同じ旋律、合わない行は下の別形）
CH1 = [L("な/C#5/.25 ん/C#5/.25 で/E5/.5 も/B4/.5 R.25 ど/B4/.25 う/C#5/.5 ぞ/E5/1 R.5 わ/G#4/.25 た/B4/.25 し/C#5/.5 が/E5/.5 あ/E5/.5 ず/D#5/.5 か/C#5/.5 る/B4/1"),
       L("お/C#5/.5 も/C#5/.25 た/E5/.25 い/B4/.5 R.5 に/B4/.25 も/C#5/.25 つ/D#5/.5 わ/E5/1 は/E5/.5 ん/D#5/.5 ぶ/C#5/.5 ん/B4/.5 こ/C#5/1.5 R.5"),
       L("な/C#5/.25 き/C#5/.25 が/E5/.5 お/B4/.5 の/B4/.25 ま/C#5/.25 ま/E5/1 R1 き/E5/.5 て/F#5/.5 も/G#5/1 い/E5/.5 い/C#5/.5 の/B4/1"),
       L("か/B4/.25 え/B4/.25 り/C#5/.5 に/D#5/.5 わ/E5/.5 す/E5/.25 こ/D#5/.25 し/C#5/.5 だ/B4/.5 け/C#5/.5 か/E5/.5 る/D#5/.5 く/C#5/.5 し/B4/.5 て/C#5/1.5 R.5"),
       L("ど/C#5/.25 ん/C#5/.25 な/E5/.5 た/B4/.5 R.25 の/B4/.25 み/C#5/.5 も/E5/1 R.5 こ/G#4/.25 と/B4/.25 わ/C#5/.5 ら/E5/.5 な/E5/.5 い/D#5/.5 よ/B4/1.5"),
       L("ほ/C#5/.5 ど/C#5/.25 け/E5/.25 た/B4/.5 R.5 い/B4/.25 と/C#5/.25 な/D#5/.5 ら/E5/1 む/E5/.25 す/D#5/.25 び/C#5/.5 な/B4/.5 お/C#5/.5 す/G#4/1.5 R.5"),
       L("こ/C#5/.25 こ/C#5/.25 わ/E5/.5 ま/B4/.5 い/B4/.25 ご/C#5/.25 の/E5/1 R1 と/E5/.5 ま/F#5/.5 り/G#5/1 ぎ/E5/.5 だ/C#5/.5 か/B4/.5 ら/C#5/.5"),
       L("は/B4/.25 ね/B4/.25 を/C#5/.5 や/D#5/.5 す/E5/.5 め/E5/.25 て/D#5/.25 ま/C#5/.5 た/B4/.5 R.5 と/E5/.5 べ/D#5/.5 る/C#5/.5 ま/B4/.5 で/C#5/1.5 R.5")]
def relyric(line, kanas):
    """同じ旋律に別の言葉（かなの数が同じこと）"""
    ks = kanas.split(); out = []; i = 0
    for k, p, d in line:
        if k == "R": out.append((k, p, d))
        else: out.append((ks[i], p, d)); i += 1
    assert i == len(ks), (kanas, i, len(ks)); return out
CH2 = [CH1[0], CH1[1],
       L("う/C#5/.25 け/C#5/.25 と/E5/.5 る/B4/.5 て/B4/.25 の/C#5/.25 ひ/E5/1 R1 ら/E5/.5 あ/F#5/.5 た/G#5/1 た/E5/.5 か/C#5/.5 い/B4/1"),
       L("わ/B4/.25 た/B4/.25 し/C#5/.5 た/D#5/.5 R.5 ぶ/E5/.25 ん/D#5/.25 だ/C#5/.5 け/B4/1 め/E5/.5 ぐ/D#5/.5 り/C#5/.5 く/B4/.5 る/C#5/1.5 R.5"),
       CH1[4],
       relyric(CH1[5], "け れ ど と き ど き か た を か り る ね"),
       relyric(CH1[6], "こ こ わ み ん な の と ま り ぎ だ か ら"),
       relyric(CH1[7], "わ た し も は ね を や す め て い い ね")]
A3 = [L("R.5 よ/G#3/.25 る/G#3/.25 が/B3/.5 ふ/C#4/.25 け/C#4/.25 て/E4/.5 さ/E4/.25 い/E4/.25 ご/D#4/.25 の/C#4/.25 せ/C#4/.25 な/B3/.25 か/B3/.25 を/C#4/.25 R.25 み/D#4/.25 お/E4/.5 く/E4/.5 れ/D#4/.5 ば/B3/1 R.5"),
      L("つ/G#3/.25 く/G#3/.25 え/B3/.5 の/C#4/.25 う/C#4/.25 え/E4/.5 に/E4/.5 R.25 お/D#4/.25 か/D#4/.25 れ/C#4/.25 た/B3/.5 ひ/B3/.25 と/C#4/.25 つ/D#4/.5 の/E4/.5 ぐ/G#4/.5 ら/F#4/.5 す/E4/1 R.5"),
      L("R.5 み/C#4/.25 ど/C#4/.25 り/E4/.5 の/E4/.5 あ/F#4/.25 わ/E4/.25 と/C#4/1 R.5 あ/D#4/.5 ま/E4/.5 い/F#4/.5 く/F#4/.25 ち/E4/.25 ど/D#4/.5 け/B3/1.5"),
      L("な/E4/.5 ま/E4/.25 え/G#4/.25 の/F#4/.5 な/E4/.5 い/C#4/1 R.5 ち/C#4/.25 い/D#4/.25 さ/E4/.5 な/E4/.5 お/F#4/.5 か/G#4/.5 え/F#4/.5 し/E4/1.5")]
B2 = [L("う/C#5/.25 け/C#5/.25 た/E5/.5 ま/E5/.5 わ/D#5/.5 る/C#5/.5 ば/B4/.25 か/C#5/.25 り/E5/.5 の/E5/.5 ま/F#5/.5 い/E5/.5 に/D#5/.5 ち/D#5/.5 に/B4/1.5 R.5"),
      L("へ/E5/.5 ん/E5/.5 じ/D#5/.5 が/C#5/.5 と/C#5/.25 ど/D#5/.25 く/E5/.5 ひ/F#5/.5 が/E5/.5 く/D#5/.5 る/C#5/.5 な/B4/.5 ん/C#5/.5 て/G#4/1.5 R.5"),
      L("R.5 あ/C#5/.25 り/C#5/.25 が/E5/.5 と/F#5/.5 う/E5/.5 の/C#5/1 R.5 も/D#5/.5 じ/E5/.5 が/F#5/.5 に/F#5/.5 じ/E5/.5 む/D#5/.5 か/C#5/.5 ら/B4/.5"),
      L("こ/C#5/.25 ん/C#5/.25 や/E5/.5 わ/E5/.5 わ/D#5/.25 た/C#5/.25 し/D#5/.5 も/E5/.5 あ/F#5/.25 ま/E5/.25 え/D#5/.5 て/C#5/.5 い/B4/.5 い/C#5/.5 か/D#5/.5 な/E5/1.5 R.5")]
QUIETV = [L("R1 ね/E4/1 え/C#4/1 R1 き/C#4/.5 い/E4/.5 て/F#4/.5 く/E4/.5 れ/C#4/.5 る/B3/1.5"),
          L("R4 R2 きょ/B3/.5 う/C#4/.5 わ/E4/1"),
          L("わ/E4/.5 た/F#4/.5 し/G#4/.5 の/F#4/.5 ば/E4/.5 ん/D#4/.5 だ/C#4/1 よ/C#4/2 R2"),
          L("R4 R4")]
LAST = [CH1[0], CH1[1], CH1[2], CH1[3],
        relyric(CH1[4], "あ な た の こ え も う け と め る か ら"),
        L("わ/C#5/.5 た/C#5/.25 し/E5/.25 の/B4/.5 R.5 こ/B4/.25 え/C#5/.25 も/D#5/.5 う/E5/1 け/E5/.5 と/D#5/.5 め/C#5/1 て/C#5/1.5 R.5"),
        L("あ/C#5/.25 し/C#5/.25 た/E5/.5 も/B4/.5 あ/B4/.25 か/C#5/.25 り/E5/1 を/E5/.5 R.5 と/E5/.5 も/F#5/.5 し/G#5/1 て/E5/.5 ま/C#5/.5 つ/B4/.5 よ/C#5/.5"),
        L("う/B4/.25 け/B4/.25 た/C#5/.5 ま/D#5/.5 わ/E5/.5 り/E5/.25 ま/D#5/.25 す/C#5/1 R.5 な/E5/.5 ん/D#5/.5 ど/C#5/.5 で/B4/.5 も/C#5/1.5 R.5"),
        L("あ/C#5/1 ま/D#5/.5 い/E5/1 R.5 ご/C#5/.25 ほ/D#5/.25 う/E5/.5 び/F#5/.5 わ/E5/.5 あ/C#5/.5 と/E5/.5 で/D#5/.5 い/C#5/.5 い/B4/1"),
        L("ま/C#5/.5 ず/C#5/.5 わ/E5/.5 あ/B4/.25 な/C#5/.25 た/E5/.5 の/F#5/1 R.5 は/E5/.25 な/E5/.25 し/D#5/.5 を/C#5/.5 き/B4/.5 か/C#5/.5 せ/D#5/.5 て/E5/1"),
        L("い/E5/.5 つ/E5/.5 で/D#5/.5 も/C#5/.5 こ/C#5/.5 こ/D#5/.5 で/E5/1 あ/C#5/.5 か/D#5/.5 り/E5/.5 を/F#5/.5 と/E5/.5 も/D#5/.5 す/E5/1"),
        L("う/C#5/.5 け/D#5/.5 た/E5/.5 ま/F#5/.5 わ/E5/.5 り/D#5/.5 ま/C#5/.5 す/B4/.5 い/C#5/.5 つ/B4/.5 ま/C#5/.5 で/E5/.5 も/C#5/2")]
VOC = []                                                                         # (はじめの拍, かな, 音MIDI, 拍)
def place(name, lines, bar_offset=0, tr=0):
    t = (B0[name] + bar_offset) * BEATS
    for line in lines:
        for k, p, d in line:
            if k != "R":
                q = N(p) + tr
                if q > 80: q -= 2 if (q - 2) % 12 in [(x + tr) % 12 for x in SCL] else 3      # 1音上げたとき G#5 をこえる音は、すぐ下の音階の音へ
                VOC.append((t, k, q, d))
            t += d
place("A1", A1); place("A2", A2); place("B1", B1); place("サビ1", CH1); place("A3", A3); place("B2", B2); place("サビ2", CH2)
place("静けさ", QUIETV); place("ラスサビ", LAST, tr=TR)
# 歌の文字列（休みは 16 拍まで）
def vocal_notes():
    out = []; t = 0.0
    for s, k, q, d in sorted(VOC):
        gap = s - t
        while gap > 1e-6: out.append(f"R:{fmt(min(gap, 16))}"); gap -= min(gap, 16)
        out.append(f"{nm(q)}:{fmt(d)}:{k}"); t = s + d
    gap = TOTAL * BEATS - t
    while gap > 1e-6: out.append(f"R:{fmt(min(gap, 16))}"); gap -= min(gap, 16)
    return " ".join(out)

# ================= パートにする =================
SP = [{"type": "plate", "mix": 0.22, "size": 2.6, "tone": -0.1, "predelay": 15, "lowcut": 350}]
SPEC = {"syn": ("シンセ（曲1）", "kfbPulseGlide", "lead", 0.11, SP, True),
        "syn_bg": ("シンセ（曲1・歌の下）", "kfbPulseGlide", "lead", 0.07, SP, False),
        "syn_lh": ("シンセ（曲1・左手）", "kfbPulseGlide", "lead", 0.09, SP, False),
        "pluck": ("歯切れのよいリード", "kfbPulsePluck", "lead", 0.14, [{"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.25}] + SP, False),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.085, SP, False),
        "keys_st": ("ソウの鍵盤（刻み）", "kfbSawKeys", "lead", 0.075, SP, False),
        "lh5": ("左手の5度", "kfbPulseGlide", "lead", 0.1, SP, False),
        "sparkle": ("きらめく高い旋律", "kfbPulsePluck", "lead", 0.055, [{"type": "pingpong", "beats": 0.75, "mix": 0.2, "feedback": 0.35}] + SP, False),
        "bass": ("ベース", "kfbTailBass", "bass", 0.26, [], False),
        "tail": ("裏のベース", "kfbTailBass", "bass", 0.18, [], False),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.27, [], False),
        "fx": ("効果音", "kfbHardFx", "lead", 0.28, [], False)}
def human_vel(start):
    pos = round((start % 1) * 4) % 4; v = (100, 74, 86, 70)[pos] + (6 if abs(start % BEATS) < 1e-6 else 0)
    return int(max(40, min(118, v + random.gauss(0, 5))))
parts = []
for role, evs in ROLES.items():
    name, patch, inst, vol, fx, split = SPEC[role]
    hands = [("右手", [e for e in evs if e[2] >= 60]), ("左手", [e for e in evs if e[2] < 60])] if split else [("", evs)]
    for hand, hev in hands:
        if not hev: continue
        voices = []; tops = {}
        for s, d, p, v, mk in hev: tops[round(s, 4)] = max(tops.get(round(s, 4), 0), p)
        for e in sorted(hev, key=lambda e: (e[0], -e[2])):
            s, d = e[0], e[1]; free = [i for i, vo in enumerate(voices) if vo[0] <= s + 1e-6]
            if free: i = min(free, key=lambda i: abs(voices[i][1][-1][2] - e[2])); voices[i][0] = s + d; voices[i][1].append(e)
            else: voices.append([s + d, [e]])
        for vi, (_, notes) in enumerate(voices):
            out = []; t = 0.0
            for s, d, p, v, mk in notes:
                gap = s - t
                while gap > 1e-6: out.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)
                vv = v if v is not None else human_vel(s) + (6 if tops.get(round(s, 4)) == p else 0)
                out.append(f"{nm(p)}:{fmt(d)}{mk}%{int(max(30, min(120, vv)))}"); t = s + d
            pan = ((-0.12, 0.12, -0.24, 0.24, 0.0, -0.3, 0.3, -0.06, 0.06)[vi % 9] if len(voices) > 1 else 0) + (-0.08 if hand == "左手" else 0.06 if hand == "右手" else 0)
            P = dict(role=f"{name}{('・' + hand) if hand else ''}{vi + 1 if len(voices) > 1 else ''}", instrument=inst, patch=patch, notes=" ".join(out),
                     volume=vol, pan=round(pan, 2), reverb=0, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
            if fx: P["fx"] = fx
            parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst, g in GRID.items():
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst,
                      notes="g:" + "".join(g.get(k, ".") for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="夜明けの窓口（歌：重音テト・仮）", description="仮: える姉さんの曲 3（名前は歌詞に入れない）。みんなの頼みを受けとめる人の歌。旭さんの曲1の曲調・リズム・旋律を生かしたボカロ曲（132・嬰ハ短調→嬰ニ短調・約4分15秒）。",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False,
          chords=" ".join(CH.get(i, "C#m7") for i in range(TOTAL)), parts=parts, sections=[{"kind": k, "bars": l} for _, l, k in SC],
          vocals=[{"voice": "teto", "notes": vocal_notes(), "volume": 0.74, "pan": 0, "reverb": 0.18, "vibrato": 30, "vibratoRate": 5.3}], vocalLevel=0.62)
path = sys.argv[1]; json.dump(js, open(path, "w"), ensure_ascii=False, indent=1)
print(f"○ パート {len(parts)}・{TOTAL} 小節・歌 {len(VOC)} 音")

# ================= 調声（この曲用） =================
from vt3x_lib import teto_voice, vocal_polish, remark, sing_ends, backing, harmony
class _S:                                                                        # vt3x_lib が使う最小限の「曲」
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
    if x["scene"] == "A3" or x["scene"] == "静けさ": mk += "?"                    # 夜の場面は弱く、そっと
    elif k == "chorus" and x["head"]: mk += "!"                                   # サビの句の頭は強く
    if up and x["prev"] is not None and x["midi"] >= x["prev"] + 5 and k in ("chorus", "pre"): mk += "/"   # 4度以上跳ぶ所でしゃくる
    if L_ >= 1.0 and x["scene"] not in ("A1", "A2", "A3"): mk += "~"              # のばす音にビブラート（Aメロは話すようにまっすぐ）
    return mk
remark(path, S, tune)
vocal_polish(path, S, {"verse": 8, "pre": 16, "chorus": 24, "bridge": 10, "intro": 0, "interlude": 0, "solo": 0, "outro": 0},
             scoop=0.35, slash=0.7, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
dyn = []
base = {"verse": -0.06, "pre": 0.02, "chorus": 0.12, "bridge": -0.2}
for n_, b0, l_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, l_, 2):
        st = (b0 + q) * BEATS; bs = base[k_] + (0.05 if n_ == "ラスサビ" else 0) + (-0.08 if n_ == "A3" else 0)
        dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
js = json.load(open(path)); js["vocals"][0]["dynamics"] = dyn; js["vocals"][0]["debreath"] = 0.5; json.dump(js, open(path, "w"), ensure_ascii=False)
from kp10_lib import Key
harmony(path, S, [("ラスサビ", 0, 16, Key("D#", "minor"))], steps=2, vol=0.16)
sing_ends(path, S, human=0.5)

# ---------- この曲だけの音: 512鍵のピアノで「今日は わたしの 番だよ」の旋律を、半音より細かくすべらせる ----------
def make_piano512(out):
    import soundfile as sf
    SR = 44100; rng = np.random.default_rng(512); fk = np.geomspace(27.5, 4186.0, 512)
    def note(f, vel, dur):
        n = int((dur + 1.2) * SR); t = np.arange(n) / SR; B = 0.00035 * (f / 261.6) ** 0.5; y = np.zeros(n)
        for h in range(1, int(min(30, 12000 / f)) + 1):
            fh = h * f * np.sqrt(1 + B * h * h); dec = 1 / (0.6 + 0.025 * fh ** 0.9)
            y += (h ** -1.1) * np.exp(-h / (3 + 12 * vel)) * np.sin(2 * np.pi * fh * t + rng.uniform(0, 6.28)) * (0.6 * np.exp(-t / (dec * 0.2)) + 0.4 * np.exp(-t / dec))
        return y * np.minimum(1, t / 0.002) * vel
    beat = 60 / BPM; total = int(TOTAL * 4 * beat * SR) + SR; y = np.zeros(total)
    line = sorted((s, q + 12, d) for s, k, q, d in VOC if B0["静けさ"] * 4 <= s < (B0["静けさ"] + 8) * 4)   # 歌の1オクターブ上
    for i, (s, p, d) in enumerate(line):
        f0 = 440 * 2 ** ((p - 69) / 12); nxt = line[i + 1][1] if i + 1 < len(line) else p; f1 = 440 * 2 ** ((nxt - 69) / 12)
        stp = 6
        for k in range(stp):
            f = f0 * (f1 / f0) ** (k / stp); kk = int(np.argmin(np.abs(fk - f)))
            st = (s + k * min(d, 1.5) / stp) * beat; v = 0.5 if k == 0 else 0.2
            a = note(fk[kk], v, 0.6); i0 = int(st * SR); y[i0:i0 + len(a)] += a[:max(0, total - i0)]
    y = y / (np.abs(y).max() + 1e-12) * 0.8
    sf.write(out, np.stack([y, np.roll(y, int(0.0007 * SR)) * 0.95], 1), SR); print("○ 512鍵ピアノの音:", out)
if "--piano512" in sys.argv: make_piano512(sys.argv[sys.argv.index("--piano512") + 1])
