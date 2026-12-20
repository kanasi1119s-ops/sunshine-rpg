#!/usr/bin/env python3
# U17-18 「曲1」を1曲にした版（仮）— 旭さんが作った曲1（MIDI・24小節）を元に、インストの1曲（132小節・約4分）にする（2026-12-20）
# 人間「これで1曲作ってみよう。インストで曲のこの感じを崩さないように。まとまりも作って」→（曲を決める表）→「良い」
# 物語（仮）: 夜の終わり、明かりの残る街を一人で走り抜けて、夜明けの海に出る。
# まとまり: 曲1の前奏・本編・終わりを、そのまま頭と最後に置く。途中の新しい場面も、曲1の右手の動きと2つの和音の流れ
#   （Asus2→Bsus4→C#m7→E/G#、A(add9)→Bsus4→C#m7→C#m7/G#）から作る。曲1の旋律が、長さ・高さ・音色を変えて何度も出てくる。
# 形（小節）: 前奏4 本編1 8 本編2 8 展開16 ビルド8 山1 16 静けさ8 間奏16 ブレイク8 再現8 山2 24 終わり8 ＝132
# この曲だけのもの: 静けさで、曲1の旋律を 512鍵のピアノ（tools/singer/piano_voice.py の考え方。半音より細かい高さ）ですべらせる
#   → 作曲ソフトのパートではなく、別に作った音（piano512.wav）をステムに足して混ぜる（make_piano512()）
# 使い方: python3 assets-src/ai-songs/_gen/u17_18_song1_full.py 出力.json [--piano512 出力.wav]
import sys, json, random, os
import numpy as np
import mido

MIDI = os.environ.get("SONG1_MIDI", "/tmp/song1in/s.mid")
BPM = 132; BEATS = 4
random.seed(1218)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
N = lambda s: (NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1))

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
SK = read_midi(MIDI)
SYN, BAS, DRM = SK[1], SK[2], SK[3]
def bars_of(ev, b0, b1, shift_bars=0, tr=0):
    """曲1の b0〜b1 小節（1から数える。b1 を含む）の音を、shift_bars 小節目（0から）へ動かす"""
    s0, s1 = (b0 - 1) * BEATS, b1 * BEATS
    return [(s - s0 + shift_bars * BEATS, d, p + tr) for s, d, p in ev if s0 <= s < s1]

# ---------- 置き場（役ごとの音の列） ----------
ROLES = {}
def add(role, evs, vel=None, mark=""):
    ROLES.setdefault(role, []).extend((s, d, p, vel, mark) for s, d, p in evs)
GRID = {}
def hit(inst, beat, ch="x"):
    k = int(round(beat * 4)); g = GRID.setdefault(inst, {}); g[k] = ch if g.get(k) not in ("X", "O") or ch in ("X", "O") else g[k]
def drums_from(ev, shift_bars, b0, b1, keep=("kick", "snare", "hihat")):
    MAP = {36: "kick", 35: "kick", 38: "snare", 40: "snare", 42: "hihat", 44: "hihat"}
    for s, d, p in bars_of(ev, b0, b1, shift_bars):
        inst = MAP.get(p)
        if inst in keep:
            k = int(round(s * 4)); acc = (k % 4 == 0) if inst != "hihat" else (k % 2 == 0)
            hit(inst, s, "X" if acc else "x")

CH = {}                                                                          # 小節ごとの和音（0から）
def chords(bar0, names):
    for i, c in enumerate(names): CH[bar0 + i] = c
SKETCH_CH = ["Esus2", "C#m7", "Esus2", "C#m7", "Asus2", "C#m7", "Asus2", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7",
             "Aadd9", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7", "C#m7", "Aadd9/C#", "C#m7/E", "Esus4"]
TONES = {"A": [9, 13, 16, 11], "B": [11, 16, 18, 13], "C#m": [13, 16, 20, 23], "E/G#": [8, 16, 20, 11], "C#m/G#": [8, 13, 16, 23]}   # 半音（C=0）: 根音・3度（sus は4度）・5度・9度など
FLOW1 = ["A", "B", "C#m", "E/G#"]; FLOW2 = ["A", "B", "C#m", "C#m/G#"]
FLOW1_N = ["Asus2", "Bsus4", "C#m7", "E/G#"]; FLOW2_N = ["Aadd9", "Bsus4", "C#m7", "C#m7/G#"]
ROOT = {"A": 9, "B": 11, "C#m": 1, "E/G#": 8, "C#m/G#": 8}

def topline(ev):
    """同じ時に鳴る音のいちばん上だけ（旋律）"""
    by = {}
    for s, d, p in ev:
        if p >= 60 and (round(s, 4) not in by or p > by[round(s, 4)][2]): by[round(s, 4)] = (s, d, p)
    return sorted(by.values())

# ================= 場面 =================
# 1. 前奏（0〜4）・2. 本編1（4〜12）・3. 本編2（12〜20）: 曲1の1〜20小節そのまま
add("syn", bars_of(SYN, 1, 20, 0)); add("bass", bars_of(BAS, 1, 20, 0)); drums_from(DRM, 0, 1, 20)
for i in range(20): CH[i] = SKETCH_CH[i]
hit("crash", 4 * 4, "X")

# 4. 展開（20〜36）: 曲1の旋律（本編1の右手のいちばん上）を2倍の長さで、ゆったり。半分の速さのノリ。ソウの鍵盤の和音が広がる
mel = topline(bars_of(SYN, 5, 12, 0))
aug = [(20 * 4 + s * 2, d * 2, p) for s, d, p in mel if s < 32]
add("glide_line", aug)
for b in range(16):
    c = FLOW1[(b // 1) % 4]; CH[20 + b] = FLOW1_N[b % 4]
    base = 60 + ROOT[c] - 12 if ROOT[c] > 4 else 60 + ROOT[c]
    vo = sorted({base + t % 12 + (12 if (base + t % 12) < 56 else 0) for t in TONES[c][1:]} | {base})
    add("keys", [((20 + b) * 4, 4, p) for p in vo], vel=64 + 6 * (b % 4 == 0), mark="<" if b % 2 == 0 else "")
    add("bass", [((20 + b) * 4, 2, 36 + ROOT[c] % 12 - (12 if ROOT[c] % 12 > 7 else 0)), ((20 + b) * 4 + 2.5, 1.5, 36 + ROOT[c] % 12 - (12 if ROOT[c] % 12 > 7 else 0))])
    hit("kick", (20 + b) * 4, "X"); hit("snare", (20 + b) * 4 + 2, "X")
    if b % 4 == 3: hit("kick", (20 + b) * 4 + 3.5, "x")
    for e in range(8): hit("hihat", (20 + b) * 4 + e * 0.5, "x" if e % 2 else "X")
hit("crash", 20 * 4, "X"); hit("crash", 28 * 4, "x")

# 5. ビルド（36〜44）: 流れ1を、1小節ごとに分散和音の高さを上げる。スネアがだんだん細かく。最後の半小節は止める（効果音だけ）
for b in range(8):
    c = FLOW1[b % 4]; CH[36 + b] = FLOW1_N[b % 4]; t0 = (36 + b) * 4
    pool = sorted({60 + 12 * o + t % 12 for o in (0, 1) for t in TONES[c]})
    for k in range(16 if b < 7 else 8):                                          # 1小節ごとに、分散和音の始まりを1つ上の音へ（だんだん高く）
        p = pool[(k % 4 + b) % len(pool)] + 12 * ((k % 4 + b) // len(pool))
        add("pluck", [(t0 + k * 0.25, 0.25, min(p, 96))], vel=70 + b * 5 + (8 if k % 4 == 0 else 0))
    add("bass", [(t0 + q, 0.5, 36 + ROOT[c] % 12 - (12 if ROOT[c] % 12 > 7 else 0)) for q in (0, 1, 2, 3) if not (b == 7 and q >= 2)])
    for q in range(4):
        if not (b == 7 and q >= 2): hit("kick", t0 + q, "X")
    sub = 1 if b < 2 else 0.5 if b < 4 else 0.25 if b < 7 else 0.125
    s = 0.0
    while s < (4 if b < 7 else 2) - 1e-6:
        hit("snare", t0 + s, "X" if abs(s % 1) < 1e-6 else "x"); s += max(sub, 0.25)
add("fx", [(44 * 4 - 7.0 * BPM / 60, 7.0 * BPM / 60, 60)], vel=90)                 # 雑音の上昇（C4・7秒）が 44 小節目の頭で終わる
add("fx", [(44 * 4 - 2, 2, 67)], vel=80)                                         # 駆け上がるスイープ（G4）

# 6. 山1（44〜60）: 曲1の本編2（13〜20）を2回。音程のあるキック（和音の根音）＋キックのすき間に入る裏のベース。ソウの鍵盤の付点の刻み
for rep in range(2):
    sh = 44 + rep * 8
    add("syn", bars_of(SYN, 13, 20, sh)); drums_from(DRM, sh, 13, 20, keep=("snare", "hihat"))
    for b in range(8): CH[sh + b] = SKETCH_CH[12 + b]
for b in range(16):
    c = FLOW2[b % 4] if CH[44 + b].startswith(("Aadd9", "C#m7")) else FLOW2[b % 4]
    t0 = (44 + b) * 4; r = ROOT[c] % 12; kn = 36 + r - (12 if r > 4 else 0)
    for q in range(4):
        add("hkick", [(t0 + q, 0.9, kn)], vel=110 if q == 0 else 100); hit("kick", t0 + q, "X" if q == 0 else "x")
        add("tail", [(t0 + q + 0.5, 0.45, kn)], vel=80, mark="<")
    for i_, (o, d) in enumerate(((0, 0.75), (0.75, 0.75), (1.5, 0.5), (2, 0.75), (2.75, 0.75), (3.5, 0.5))):
        add("keys_st", [(t0 + o, d * 0.8, 60 + ROOT[c] % 12 + t % 12 - (12 if ROOT[c] % 12 + t % 12 > 14 else 0)) for t in (0, TONES[c][1], TONES[c][2])], vel=96 if i_ in (0, 3) else 78, mark="'")
hit("crash", 44 * 4, "X"); hit("crash", 52 * 4, "X")
add("fx", [(44 * 4, 3, 64)], vel=100)                                            # 低い一撃（E4）

# 7. 静けさ（60〜68）: 楽器を順に減らす（1〜2小節目はソウの鍵盤の余韻と曲1の旋律、3小節目から左手の5度と1本の旋律だけ）。
#    曲1の旋律（17〜20小節のいちばん上）を 512鍵ピアノで（別の音。make_piano512）。ここでは左手の5度だけ書く
QUIET = ["C#m", "E/G#", "A", "B", "C#m", "E/G#", "A", "B"]
for b in range(8):
    c = QUIET[b]; CH[60 + b] = {"C#m": "C#m7", "E/G#": "E/G#", "A": "Aadd9", "B": "Bsus4"}[c]
    r = ROOT[c] % 12; add("lh5", [((60 + b) * 4, 4, 48 + r), ((60 + b) * 4, 4, 55 + r)], vel=58 if b < 6 else 50, mark="<" if b == 0 else "")
    if b < 2: add("keys", [((60 + b) * 4, 3, p) for p in (64 + r - (12 if r > 7 else 0), 68 + r - (12 if r > 7 else 0))], vel=50)
quiet_line = [(60 * 4 + s, d * 1.0, p) for s, d, p in topline(bars_of(SYN, 17, 20, 0)) if s < 32][::2]
add("glide_line", [(s, min(d * 2, 1.5), p) for s, d, p in quiet_line[:10]], vel=60)
add("fx", [(60 * 4 - 0.8 * BPM / 60, 0.8 * BPM / 60, 69)], vel=70)              # 止まる音（A4）で静けさへ

# 8. 間奏（68〜84）: 歯切れのよいリードのソロ。2小節ずつ問いと答え。ドラムはハットで8分（裏を強く）。ソウの鍵盤が裏で刻む
SC = [1, 3, 4, 6, 8, 9, 11]                                                       # 嬰ハ短調（C# D# E F# G# A B）
def in_scale(p): return p % 12 in SC
def solo_phrase(t0, c, rise, rng):
    rh = rng.choice([[0.5, 0.25, 0.25, 0.5, 0.5, 1, 1], [0.25, 0.25, 0.5, 0.75, 0.25, 1, 1], [1, 0.5, 0.5, 0.25, 0.25, 0.5, 1], [0.75, 0.75, 0.5, 0.5, 0.25, 0.25, 1]])
    ch = [60 + 12 * o + t % 12 for o in (0, 1, 2) for t in TONES[c]]; ch = sorted(p for p in ch if 64 <= p <= 93)
    cur = rng.choice(ch[1:4]) + rise; t = 0.0; out = []
    for i, d in enumerate(rh):
        if t >= 8: break
        if rng.random() < 0.15 and i > 0: t += d; continue                        # 間（休み）
        step = rng.choice([-2, -1, 1, 2, 3, -3, 5, -5, 7])
        cand = cur + step
        while not in_scale(cand): cand += 1 if step > 0 else -1
        if d >= 0.75: cand = min(ch, key=lambda q: abs(q - cand))               # のばす音は和音の音へ
        cur = max(64, min(93, cand)); out.append((t0 + t, d * 0.9, cur)); t += d
    return out
rr = random.Random(68)
for ph in range(8):
    b0 = 68 + ph * 2; c = FLOW2[(ph * 2) % 4]
    add("pluck", solo_phrase(b0 * 4, c, (ph // 2) * 2, rr), vel=None)
for b in range(16):
    c = FLOW2[b % 4]; CH[68 + b] = FLOW2_N[b % 4]; t0 = (68 + b) * 4; r = ROOT[c] % 12
    for e in range(8): hit("hihat", t0 + e * 0.5, "X" if e % 2 else "x")
    hit("snare", t0 + 1, "X"); hit("snare", t0 + 3, "X"); hit("kick", t0, "X"); hit("kick", t0 + 2.5, "x")
    if b % 2 == 1: hit("kick", t0 + 1.75, "x")
    add("keys_st", [(t0 + o, 0.3, 64 + r + t % 12 - (12 if r + t % 12 > 11 else 0)) for o in (0.5, 1.5, 2.5, 3.5) for t in (0, TONES[c][2])], vel=66, mark="'")
add("bass", bars_of(BAS, 9, 12, 68)); add("bass", bars_of(BAS, 9, 12, 72)); add("bass", bars_of(BAS, 9, 12, 76)); add("bass", bars_of(BAS, 9, 12, 80))
hit("crash", 68 * 4, "X")

# 9. ブレイク（84〜92）: ドラムとベースだけ（曲1の本編1の型）。最後の1小節は全部止める（止まる音だけ）
add("bass", bars_of(BAS, 5, 11, 84)); drums_from(DRM, 84, 5, 11)
for i in range(8): CH[84 + i] = SKETCH_CH[4 + i] if i < 7 else "C#m7"
add("fx", [(91 * 4, 0.8 * BPM / 60, 69)], vel=90)

# 10. 再現（92〜100）: 曲1の本編2。最後の2小節は右手を1オクターブ上に
ev = bars_of(SYN, 13, 20, 92); ev = [(s, d, p + (12 if s >= 98 * 4 and 72 <= p <= 84 else 0)) for s, d, p in ev]
add("syn", ev); add("bass", bars_of(BAS, 13, 20, 92)); drums_from(DRM, 92, 13, 20)
for b in range(8): CH[92 + b] = SKETCH_CH[12 + b]
hit("crash", 92 * 4, "X")
for b in range(8):
    c = FLOW2[b % 4]; r = ROOT[c] % 12
    add("keys", [((92 + b) * 4, 4, p) for p in (64 + r - (12 if r > 7 else 0), 68 + r - (12 if r > 7 else 0), 71 + r - (12 if r > 7 else 0))], vel=60)

# 11. 山2（100〜124）: 1音上げて嬰ニ短調（＋2）。曲1の本編2を3回。きらめく高い音（3回目は旋律を2オクターブ上で重ねる）
TR = 2
for rep in range(3):
    sh = 100 + rep * 8
    add("syn", bars_of(SYN, 13, 20, sh, TR)); drums_from(DRM, sh, 13, 20, keep=("snare", "hihat"))
    for b in range(8): CH[sh + b] = {"Aadd9": "Badd9", "C#m7": "D#m7"}.get(SKETCH_CH[12 + b], SKETCH_CH[12 + b])
    if rep >= 1: add("sparkle", [(s, d, p + 12 if p + 12 <= 96 else p) for s, d, p in topline(bars_of(SYN, 13, 20, sh, TR))], vel=70 if rep == 1 else 84)
    hit("crash", sh * 4, "X")
for b in range(24):
    c = FLOW2[b % 4]; t0 = (100 + b) * 4; r = (ROOT[c] + TR) % 12; kn = 36 + r - (12 if r > 4 else 0)
    for q in range(4):
        add("hkick", [(t0 + q, 0.9, kn)], vel=112 if q == 0 else 102); hit("kick", t0 + q, "X" if q == 0 else "x")
        add("tail", [(t0 + q + 0.5, 0.45, kn)], vel=84, mark="<")
    for i_, (o, d) in enumerate(((0, 0.75), (0.75, 0.75), (1.5, 0.5), (2, 0.75), (2.75, 0.75), (3.5, 0.5))):
        add("keys_st", [(t0 + o, d * 0.8, 60 + r + t % 12 - (12 if r + t % 12 > 14 else 0)) for t in (0, TONES[c][1], TONES[c][2])], vel=98 if i_ in (0, 3) else 80, mark="'")
add("fx", [(100 * 4, 3, 64)], vel=110); add("fx", [(100 * 4 - 2, 2, 65)], vel=80)  # 低い一撃・逆回しシンバル

# 12. 終わり（124〜132）: 曲1の終わり（21〜24）のあと、最後の和音 C#m7/B を長く響かせる
add("syn", bars_of(SYN, 21, 24, 124)); add("bass", bars_of(BAS, 21, 24, 124)); drums_from(DRM, 124, 21, 24)
for i in range(4): CH[124 + i] = SKETCH_CH[20 + i]
for b in range(4): CH[128 + b] = "C#m7/B"
add("keys", [(128 * 4, 15, p) for p in (47, 56, 61, 64, 68, 71)], vel=62, mark="<")
add("lh5", [(128 * 4, 15, 49), (128 * 4, 15, 56)], vel=48)

# ================= パートにする =================
SP = [{"type": "plate", "mix": 0.22, "size": 2.6, "tone": -0.1, "predelay": 15, "lowcut": 350}]
SPEC = {"syn": ("シンセ（曲1）", "kfbPulseGlide", "lead", 0.11, SP, True),
        "glide_line": ("ゆったりした旋律", "kfbPulseGlide", "lead", 0.14, [{"type": "pingpong", "beats": 0.75, "mix": 0.16, "feedback": 0.32}] + SP, False),
        "pluck": ("歯切れのよいリード", "kfbPulsePluck", "lead", 0.15, [{"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.25}] + SP, False),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.1, SP, False),
        "keys_st": ("ソウの鍵盤（刻み）", "kfbSawKeys", "lead", 0.09, SP, False),
        "lh5": ("左手の5度", "kfbPulseGlide", "lead", 0.1, SP, False),
        "sparkle": ("きらめく高い旋律", "kfbPulsePluck", "lead", 0.07, [{"type": "pingpong", "beats": 0.75, "mix": 0.2, "feedback": 0.35}] + SP, False),
        "bass": ("ベース", "kfbTailBass", "bass", 0.28, [], False),
        "tail": ("裏のベース", "kfbTailBass", "bass", 0.2, [], False),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.3, [], False),
        "fx": ("効果音", "kfbHardFx", "lead", 0.3, [], False)}
def human_vel(start):
    pos = round((start % 1) * 4) % 4; v = (100, 74, 86, 70)[pos] + (6 if abs(start % BEATS) < 1e-6 else 0)
    return int(max(40, min(118, v + random.gauss(0, 5))))
parts = []
for role, evs in ROLES.items():
    name, patch, inst, vol, fx, split = SPEC[role]
    hands = [("右手", [e for e in evs if e[2] >= 60]), ("左手", [e for e in evs if e[2] < 60])] if split else [("", evs)]
    for hand, hev in hands:
        if not hev: continue
        voices = []
        tops = {}
        for s, d, p, v, mk in hev: tops[round(s, 4)] = max(tops.get(round(s, 4), 0), p)
        for e in sorted(hev, key=lambda e: (e[0], -e[2])):
            s, d = e[0], e[1]
            free = [i for i, vo in enumerate(voices) if vo[0] <= s + 1e-6]
            if free: i = min(free, key=lambda i: abs(voices[i][1][-1][2] - e[2])); voices[i][0] = s + d; voices[i][1].append(e)
            else: voices.append([s + d, [e]])
        for vi, (_, notes) in enumerate(voices):
            out = []; t = 0.0
            for s, d, p, v, mk in notes:
                gap = s - t
                while gap > 1e-6: out.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)      # 長い休みは 32 拍ずつ
                vv = v if v is not None else human_vel(s) + (6 if tops.get(round(s, 4)) == p else 0)
                out.append(f"{nm(p)}:{fmt(d)}{mk}%{int(max(30, min(120, vv)))}"); t = s + d
            pan = ((-0.12, 0.12, -0.24, 0.24, 0.0, -0.3, 0.3, -0.06, 0.06)[vi % 9] if len(voices) > 1 else 0) + (-0.08 if hand == "左手" else 0.06 if hand == "右手" else 0)
            P = dict(role=f"{name}{('・' + hand) if hand else ''}{vi + 1 if len(voices) > 1 else ''}", instrument=inst, patch=patch, notes=" ".join(out),
                     volume=vol, pan=round(pan, 2), reverb=0, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
            if fx: P["fx"] = fx
            parts.append(P)
TOTAL = 132; steps = TOTAL * 16
VOL = {"kick": 0.2, "snare": 0.16, "hihat": 0.11, "crash": 0.13}
for inst, g in GRID.items():
    s = "".join(g.get(k, ".") for k in range(steps))
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst, notes="g:" + s, volume=VOL[inst], pan=0))
chs = " ".join(CH.get(i, "C#m7") for i in range(TOTAL))
js = dict(title="曲1（1曲にした版・仮）", description="仮: 旭さんの曲1（MIDI）を元にしたインストの1曲。夜の終わり、明かりの残る街を走り抜けて、夜明けの海に出る。",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False, chords=chs, parts=parts,
          sections=[{"kind": k, "bars": b} for k, b in (("intro", 4), ("verse", 8), ("verse", 8), ("bridge", 16), ("build", 8), ("drop", 16), ("break", 8), ("solo", 16), ("break", 8), ("verse", 8), ("drop", 24), ("outro", 8))])
json.dump(js, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(f"○ パート {len(parts)}・{TOTAL} 小節")

# ---------- この曲だけの音: 512鍵のピアノで、静けさの旋律を半音より細かくすべらせる ----------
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
    line = [(s, d, p) for s, d, p in quiet_line[:10]]
    for i, (s, d, p) in enumerate(line):
        f0 = 440 * 2 ** ((p - 69) / 12); nxt = line[i + 1][2] if i + 1 < len(line) else p; f1 = 440 * 2 ** ((nxt - 69) / 12)
        steps = 6                                                                 # 次の音へ、512鍵の細かい鍵で6歩すべる（1歩 約 1/6 半音〜）
        for k in range(steps):
            f = f0 * (f1 / f0) ** (k / steps); kk = int(np.argmin(np.abs(fk - f)))
            st = (s + k * min(d * 2, 1.5) / steps) * beat
            v = 0.55 if k == 0 else 0.22; a = note(fk[kk], v, 0.6); i0 = int(st * SR); y[i0:i0 + len(a)] += a[:max(0, total - i0)]
    y = y / (np.abs(y).max() + 1e-12) * 0.8
    L = y; R = np.roll(y, int(0.0007 * SR)) * 0.95
    sf.write(out, np.stack([L, R], 1), SR)
    print("○ 512鍵ピアノの音:", out)
if "--piano512" in sys.argv: make_piano512(sys.argv[sys.argv.index("--piano512") + 1])
