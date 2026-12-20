#!/usr/bin/env python3
# U17-22「午前二時のUターン」（仮）— える姉さんの曲 6（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-20）
# 人間「次も行こう姉さんシリーズ行こう」→（歌詞と曲を決める表）→「良い」
# 物語: しごと終わりの夜。「今日もよくがんばりました。だれも言わないから自分で言う」。行き先を決めずに車を出し、街の明かりをうしろへ置いていく。
#   ラジオに合わせて下手な歌を大きな声で。海まで来て、だれも見ていない所で少しだけ弱くなる。ウインカーを出して引き返すと、帰り道はふしぎと軽い。
#   人の前で笑う前に、ここへ来て自分を充電する、姉さんだけの夜。最後は「ただいま」「おかえり わたし」。
# 曲調: 旭さんの曲1の芯（16分で大きく跳ぶ右手のシンセ・左手の和音・ソウの鍵盤・エレクトロのドラム）。和音・ベース・旋律は新しく書く。
# 144・ト短調 → Uターン（「海」の終わり）から ト長調。147小節（約4分5秒）。形の骨組みはくじ（tools/vt3/form_dice.py 種88 --skeleton）から、長い所を短くした。
# ノリ: まっすぐ4つ打ち（主・タイト）・あと乗りのハーフ（静かな場面）
# 始まり＝ウインカーのカチカチ（数字で作る）だけ → すぐ全員。終わり＝新しい旋律を1回だけ「おかえり わたし」で歌って、ト長調の和音で終わる。
# 和音: 行き（短調）は G の音を下に置いたまま上が動く（ヘッドライトのようにまっすぐ）。帰り（長調）は G・D/F#・Em7・Cmaj7。
# この曲だけのもの: ウインカーの音（始まり・Uターン・止まる小節）と、Uターンで短調から同じ主音の長調に変わること。
# 声: クリア（1曲通して1種類）
# 使い方: python3 assets-src/ai-songs/_gen/u17_22_eru_uturn.py 出力.json [--blinker 出力.wav]
import sys, json, random, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

BPM = 144; BEATS = 4
random.seed(1222)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s):
    s = s.replace("Bb", "A#").replace("Eb", "D#")
    return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)

SC = [("始まり", 1, "intro"), ("フック1", 8, "interlude"), ("B1", 6, "pre"), ("夜の街", 10, "verse"), ("B2", 4, "pre"), ("立ち上げ1", 8, "solo"),
      ("フック2", 8, "interlude"), ("サビ1", 8, "chorus"), ("立ち上げ2", 8, "solo"), ("フック3", 4, "interlude"), ("海へ", 12, "verse"),
      ("半サビ", 8, "chorus"), ("海", 8, "bridge"), ("帰り道", 12, "verse"), ("静けさ", 4, "bridge"), ("サビ2", 12, "chorus"), ("止まる", 1, "interlude"),
      ("ラスサビ", 20, "chorus"), ("終わり", 5, "outro")]
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 147

PC = {"Gm9": (7, [7, 10, 2, 5, 9]), "F/G": (7, [5, 9, 0]), "Ebmaj7/G": (7, [3, 7, 10, 2]), "Ebmaj7": (3, [3, 7, 10, 2]), "F": (5, [5, 9, 0]),
      "Dm7": (2, [2, 5, 9, 0]), "Gm7": (7, [7, 10, 2, 5]), "Cm7": (0, [0, 3, 7, 10]), "Cm9": (0, [0, 3, 7, 10, 2]), "D7sus4": (2, [2, 7, 9, 0]),
      "D7": (2, [2, 6, 9, 0]), "Bb": (10, [10, 2, 5]), "F/A": (9, [5, 9, 0]), "Gm7/F": (5, [7, 10, 2, 5]), "G": (7, [7, 11, 2]), "D/F#": (6, [2, 6, 9]),
      "Em7": (4, [4, 7, 11, 2]), "Cmaj7": (0, [0, 4, 7, 11]), "Am7": (9, [9, 0, 4, 7]), "Bm7": (11, [11, 2, 6, 9]), "D": (2, [2, 6, 9]), "Cmaj7/G": (7, [0, 4, 7, 11])}
def tones(c): return PC[c][1]
def broot(c): return PC[c][0]
CH = {}
def setch(name, seq):
    for i in range(dict((n, l) for n, l, _ in SC)[name]): CH[B0[name] + i] = seq[i % len(seq)]
P_G = ["Gm9", "F/G", "Ebmaj7/G", "F/G"]
P_R = ["Ebmaj7", "F", "Dm7", "Gm7"]
P_UP = ["Ebmaj7", "F", "Gm7", "Gm7/F", "Ebmaj7", "F", "D7sus4", "D7"]
P_MAJ = ["G", "D/F#", "Em7", "Cmaj7"]
P_MC = ["Cmaj7", "D", "Bm7", "Em7"]
setch("始まり", ["Gm9"]); setch("フック1", P_G); setch("B1", ["Ebmaj7", "F", "Dm7", "Gm7", "Ebmaj7", "D7sus4"]); setch("夜の街", P_G)
setch("B2", ["Cm7", "Dm7", "Ebmaj7", "F"]); setch("立ち上げ1", P_UP); setch("フック2", P_G); setch("サビ1", P_R); setch("立ち上げ2", P_UP)
setch("フック3", P_G); setch("海へ", ["Gm9", "Ebmaj7", "Bb", "F/A"]); setch("半サビ", P_R); setch("海", ["Cm9", "Cm9", "Ebmaj7", "Ebmaj7", "Cm9", "Cm9", "D7", "D7"])
setch("帰り道", P_MAJ); setch("静けさ", ["Am7", "Bm7", "Cmaj7", "D7sus4"]); setch("サビ2", P_MC * 2 + ["Am7", "D7sus4", "Cmaj7", "D"])
setch("止まる", ["D"]); setch("ラスサビ", P_MC * 2 + ["Am7", "Bm7", "Cmaj7", "D", "Cmaj7", "D", "Em7", "Cmaj7", "D", "Bm7", "Cmaj7", "D7sus4"])
setch("終わり", ["G", "G", "Cmaj7/G", "G", "G"])

ROLES = {}
def add(role, evs, vel=None, mark=""):
    ROLES.setdefault(role, []).extend((s, d, p, vel, mark) for s, d, p in evs)
def addv(role, evs):                                   # (s, d, p, vel, mark)
    ROLES.setdefault(role, []).extend(evs)
GRID = {}
def hit(inst, beat, ch="x"):
    k = int(round(beat * 4)); g = GRID.setdefault(inst, {})
    if g.get(k) != "X" or ch == "X": g[k] = ch
def near(pc, lo, hi, ref):
    c = [p for p in range(lo, hi + 1) if p % 12 == pc]
    return min(c, key=lambda p: abs(p - ref)) if c else lo

# ================= 楽器の型 =================
# 曲1の芯: 16分で大きく跳ぶ右手（低い所と高い所を行き来し、ときどき2音）。音は和音から新しく選ぶ
def rh16(bar, dens=0.82, lo=61, hi=93, vel=0, rng=random, role="syn", two=0.25, start=0, end=16):
    c = CH[bar]; ts = tones(c); t0 = bar * 4; prev = 73; out = []
    ext = ts + [(broot(c) + 2) % 12]                    # 9度の色（曲1の sus2・add9 の響き）
    for k in range(start, end):
        if k % 4 == 0 and rng.random() < 0.9 or rng.random() < dens:
            hiside = (k % 2 == 1) ^ (rng.random() < 0.2)
            rng_lo, rng_hi = (lo, (lo + hi) // 2) if not hiside else ((lo + hi) // 2 - 2, hi)
            pc = rng.choice(ext); p = near(pc, rng_lo, rng_hi, prev + rng.choice([-9, -7, 7, 9, 12, -12]))
            v = (96, 66, 80, 64)[k % 4] + (8 if k == 0 else 0) + vel + int(rng.gauss(0, 5))
            out.append((t0 + k * 0.25, 0.25 if rng.random() < 0.8 else 0.5, p, max(36, min(118, v)), "'" if rng.random() < 0.3 else ""))
            if rng.random() < two:
                q = near(rng.choice(ts), rng_lo, rng_hi, p - 5)
                if q != p: out.append((t0 + k * 0.25, 0.25, q, max(36, min(110, v - 12)), ""))
            prev = p
    addv(role, out)
def lh(bar, vel=0, role="syn_lh", rhythm=(0, 0.75, 1.5, 2.5, 3, 3.5)):
    c = CH[bar]; r = broot(c); ts = tones(c); t0 = bar * 4
    low = near(r, 40, 51, 45); fifth = low + 7; col = near(ts[1] if len(ts) > 1 else r, low + 8, low + 16, low + 12)
    for i, o in enumerate(rhythm):
        v = (84 if i == 0 else 66 if i % 2 else 74) + vel + int(random.gauss(0, 4))
        notes = [low, fifth] if i % 2 == 0 else [fifth, col]
        addv(role, [(t0 + o, 0.5 if o != rhythm[-1] else 0.45, p, max(36, min(110, v)), "'" if i % 2 else "") for p in notes])
def bass_root(c): r = broot(c); return 33 + (r - 9) % 12          # A1(33)〜G#2(44)
def bass_drive(bar, vel=0, nxt=None):
    c = CH[bar]; r = bass_root(c); t0 = bar * 4
    n2 = bass_root(nxt) if nxt else r
    appr = n2 - 2 if n2 - 2 >= 31 else n2 + 1                      # 次の根音へ下から（または半音上から）近づく
    pat = [(0, 0.5, r, 100, ""), (0.75, 0.5, r, 78, "'"), (1.5, 0.25, r + 12, 84, "'"), (1.75, 0.5, r, 80, ""), (2.5, 0.5, r + 7, 86, ""),
           (3, 0.5, r, 76, "'"), (3.5, 0.5, appr, 82, "")]
    addv("bass", [(t0 + o, d, p, v + vel, m) for o, d, p, v, m in pat])
def bass_long(bar, vel=60, d=4, mark="<"):
    addv("bass", [(bar * 4, d, bass_root(CH[bar]), vel, mark)])
def bass_half(bar, vel=0):
    c = CH[bar]; r = bass_root(c); t0 = bar * 4
    addv("bass", [(t0, 1.5, r, 96 + vel, ""), (t0 + 1.5, 0.5, r + 12, 80 + vel, "'"), (t0 + 2, 1.5, r, 88 + vel, ""), (t0 + 3.5, 0.5, r + 7, 78 + vel, "'")])
def bass_rap(bar):
    c = CH[bar]; r = bass_root(c); t0 = bar * 4
    addv("bass", [(t0 + o, 0.25, p, v, "'") for o, p, v in ((0, r, 104), (0.75, r, 84), (1.5, r + 12, 88), (2, r, 92), (2.75, r + 10, 80), (3.25, r + 7, 82), (3.5, r, 86))])
def keys_pad(bar, vel=58, d=4, mark="<", oct_=0):
    c = CH[bar]; ts = tones(c); r = broot(c); t0 = bar * 4
    base = near(r, 54, 65, 59) + oct_
    ps = sorted({near(t, base, base + 14, base + 6) for t in ts[:4]})
    addv("keys", [(t0, d, p, vel, mark) for p in ps])
def keys_stab(bar, vel=78, offs=(0.5, 1.5, 2.75, 3.5)):
    c = CH[bar]; ts = tones(c); t0 = bar * 4; base = 64
    ps = sorted({near(t, base, base + 12, base + 5) for t in ts[:3]})
    for i, o in enumerate(offs): addv("keys_st", [(t0 + o, 0.28, p, vel + (8 if i == 0 else 0), "'") for p in ps])
def lh5(bar, vel=54, d=4, mark=""):
    r = broot(CH[bar]); low = near(r, 42, 53, 47)
    addv("lh5", [(bar * 4, d, low, vel, mark), (bar * 4, d, low + 7, vel - 4, mark)])

# ---------- ドラムの型 ----------
def dr_drive(bar, hat16=False, ghost=True, kick_push=True):
    t0 = bar * 4
    hit("kick", t0, "X"); hit("kick", t0 + 2.5, "x")
    if kick_push: hit("kick", t0 + 1.75, "x")
    hit("snare", t0 + 1, "X"); hit("snare", t0 + 3, "X")
    if ghost and bar % 2: hit("snare", t0 + 3.75, "x")
    step = 0.25 if hat16 else 0.5
    s = 0.0
    while s < 4 - 1e-6:
        hit("hihat", t0 + s, "X" if abs(s % 1 - 0.5) < 1e-6 else "x"); s += step       # 裏を強く（前のめり）
def dr_double(bar):
    t0 = bar * 4
    for o in (0, 0.75, 2, 2.5): hit("kick", t0 + o, "X" if o in (0, 2) else "x")
    for o in (1, 3): hit("snare", t0 + o, "X")
    for o in (1.75, 3.25): hit("snare", t0 + o, "x")
    for k in range(16): hit("hihat", t0 + k * 0.25, "X" if k % 2 == 0 else "x")
def dr_half(bar):
    t0 = bar * 4
    hit("kick", t0, "X"); hit("kick", t0 + 1.5, "x"); hit("kick", t0 + 3.25, "x"); hit("snare", t0 + 2, "X")
    for k in range(8): hit("hihat", t0 + k * 0.5, "X" if k % 2 == 0 else "x")
def dr_quiet(bar, kick=True):
    t0 = bar * 4
    if kick: hit("kick", t0, "x")
    for o in (1, 3): hit("hihat", t0 + o, "x")
def dr_break(bar):
    t0 = bar * 4
    for o in (0, 1.25, 2.5): hit("kick", t0 + o, "X" if o == 0 else "x")
    for o in (1, 2.75): hit("snare", t0 + o, "X")
    hit("snare", t0 + 3.5, "x")
    for k in range(16):
        if k % 4 != 3: hit("hihat", t0 + k * 0.25, "X" if k % 4 == 2 else "x")
# フィル（場面ごとに別の形。ただ回すだけにしない）
def fill(bar, kind):
    t0 = bar * 4; g = GRID.setdefault("hihat", {})
    for k in range(int(t0 * 4) + 8, int(t0 * 4) + 16): g.pop(k, None)                     # 後半のハットを抜いて空ける
    for inst in ("snare", "kick"):
        gg = GRID.setdefault(inst, {})
        for k in range(int(t0 * 4) + 8, int(t0 * 4) + 16): gg.pop(k, None)
    if kind == 1:   # 3連っぽい食い（スネア・キックの会話）
        for o, ins in ((2, "snare"), (2.5, "kick"), (2.75, "snare"), (3.25, "kick"), (3.5, "snare"), (3.75, "snare")): hit(ins, t0 + o, "X" if o in (2, 3.5) else "x")
    elif kind == 2: # 1拍あけてからの強い2打
        for o, ins in ((2.5, "snare"), (3, "kick"), (3.5, "snare")): hit(ins, t0 + o, "X")
    elif kind == 3: # だんだん細かく
        for o in (2, 2.5, 3, 3.25, 3.5, 3.625, 3.75): hit("snare", t0 + o, "X" if o in (2, 3, 3.75) else "x")
    elif kind == 4: # 止めて、裏の1打だけ
        hit("snare", t0 + 3.5, "X")
def crash(bar): hit("crash", bar * 4, "X")


# まっすぐ4つ打ち（主・タイト）
def dr_four(bar, snare=True, soft=False, hat16=False, open_=True):
    t0 = bar * 4
    for q in range(4): hit("kick", t0 + q, "x" if soft or q else "X")
    if snare: hit("snare", t0 + 1, "X"); hit("snare", t0 + 3, "X")
    if hat16:
        for k in range(16): hit("hihat", t0 + k * 0.25, "X" if k % 4 == 2 else "x")
    else:
        for q in range(4): hit("hihat", t0 + q + 0.5, "X" if open_ else "x")
def dr_laid(bar, hat16=False):
    t0 = bar * 4
    hit("kick", t0, "X"); hit("kick", t0 + 1.75, "x"); hit("kick", t0 + 2.75, "x"); hit("snare", t0 + 2, "X")
    if bar % 2: hit("snare", t0 + 3.75, "x")
    step = 0.25 if hat16 else 0.5; s = 0.0
    while s < 4 - 1e-6: hit("hihat", t0 + s, "X" if abs(s % 1) < 1e-6 else "x"); s += step
def bass_pedal(bar, vel=0, oct_jump=True):
    t0 = bar * 4; r = bass_root(CH[bar])
    addv("bass", [(t0 + o, 0.4, r + (12 if oct_jump and k % 4 == 3 else 0), (94 if o == 0 else 72 if k % 2 == 0 else 64) + vel, "'") for k, o in enumerate((0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5))])
def bass_bounce(bar, vel=0):
    c = CH[bar]; r = bass_root(c); t0 = bar * 4
    addv("bass", [(t0, 0.75, r, 98 + vel, ""), (t0 + 0.75, 0.5, r, 76 + vel, "'"), (t0 + 1.5, 0.5, r + 7, 84 + vel, "'"), (t0 + 2, 0.75, r + 12, 88 + vel, ""),
                  (t0 + 2.75, 0.5, r + 7, 74 + vel, "'"), (t0 + 3.5, 0.5, r, 80 + vel, "'")])
def lead_line(spec, t0, role="lead", vel=92, tr=0):
    t = t0; out = []
    for x in spec.split():
        if x.startswith("R"): t += float(x[1:]); continue
        p, d = x.split("/"); d = float(d)
        acc = d >= 0.75 and N(p) >= 79
        out.append((t, d * 0.92, N(p) + tr, min(118, vel + (14 if acc else 0) + int(random.gauss(0, 4))), "'" if d <= 0.25 else ("<" if d >= 2 else "")))
        t += d
    assert abs(t - t0 - 8) < 1e-6, (spec, t - t0)
    addv(role, out)
HC = ["R.5 D5/.5 G5/.5 F5/.5 D5/.5 Bb4/.5 C5/1 D5/.5 F5/.5 G5/1 A5/.5 Bb5/1.5",
      "A5/.5 G5/.5 F5/.5 D5/.5 R.5 C5/.5 D5/1 F5/.5 Eb5/.5 D5/.5 C5/.5 Bb4/2",
      "R.5 D5/.5 G5/.5 F5/.5 D5/.5 Bb4/.5 C5/1 D5/.5 F5/.5 G5/1 Bb5/.5 D6/1.5",
      "C6/.5 Bb5/.5 A5/.5 G5/.5 F5/.5 D5/.5 F5/1 G5/4"]
HCM = [h.replace("Bb", "B").replace("Eb5", "E5").replace("F5", "F#5").replace("F#5/.5 Eb", "F#5/.5 E") for h in HC]   # 長調のフック
SOLO = ["R.5 G5/.25 A5/.25 Bb5/.5 A5/.5 G5/.5 F5/.5 D5/1 F5/.5 G5/.5 Bb5/.5 C6/.5 D6/1.5 R.5",
        "C6/.5 Bb5/.5 A5/.5 F5/.5 G5/1 D5/.5 F5/.5 G5/.5 A5/.5 Bb5/.5 A5/.5 F5/2",
        "R.5 D6/.5 C6/.25 Bb5/.25 A5/.5 Bb5/.5 C6/.5 D6/1 F6/.5 D6/.5 C6/.5 Bb5/.5 A5/.5 G5/1.5",
        "F5/.5 G5/.5 A5/.5 Bb5/.5 C6/.5 D6/.5 Eb6/1 D6/2 F#5/2"]

# ================= 伴奏 =================
R = random.Random(88)
def full_bed(bar, hat16=False, rh=0.8, stab=True, vel=0):
    rh16(bar, dens=rh, rng=R, vel=-4 + vel, role="syn"); lh(bar, vel=vel); bass_pedal(bar, vel=vel) if CH[bar] in ("Gm9", "F/G", "Ebmaj7/G") else bass_drive(bar, vel=vel, nxt=CH.get(bar + 1))
    dr_four(bar, hat16=hat16)
    if stab: keys_stab(bar, vel=68, offs=(0.5, 1.5, 2.5, 3.5) if bar % 2 else (0.75, 2.5, 3.5))
# 始まり: ウインカーだけ（別のステム）
# フック1: すぐ全員。曲1の跳ぶ右手・4つ打ち・ヘッドライトの G の下で上が動く
b = B0["フック1"]
for i, h in enumerate(HC): lead_line(h, (b + 2 * i) * 4, "lead", 94)
for i in range(8): full_bed(b + i)
crash(b); crash(b + 4); fill(b + 7, 2)
# B1: 今日もよくがんばりました。4つ打ちをやわらかく、ベースは弾む、鍵盤ののばし
b = B0["B1"]
for i in range(6):
    bb = b + i; dr_four(bb, soft=True, snare=(i >= 2)); bass_bounce(bb, vel=-14); lh(bb, vel=-10); keys_pad(bb, vel=58, mark="<" if i % 2 == 0 else "")
    if i >= 3: rh16(bb, dens=0.3, lo=72, hi=91, vel=-24, rng=R, role="syn_bg", two=0)
# 夜の街: ヘッドライトの G（ベースは8分で G を刻み、4つめでオクターブ）。右手は流れる明かり
b = B0["夜の街"]
for i in range(10):
    bb = b + i; dr_four(bb); bass_pedal(bb, vel=-8); lh(bb, vel=-8); rh16(bb, dens=0.52, lo=68, hi=92, vel=-18, rng=R, role="syn_bg", two=0.1)
fill(b + 9, 1)
# B2: ラジオに合わせて大きな声で。スネアが8分に
b = B0["B2"]
for i in range(4):
    bb = b + i; dr_four(bb); bass_bounce(bb, vel=-6); lh(bb, vel=-6); keys_pad(bb, vel=60 + i * 4, mark="<"); rh16(bb, dens=0.45 + i * 0.08, lo=68, hi=92, vel=-16, rng=R, role="syn_bg", two=0.1)
    if i >= 2:
        for s in (0.5, 1.5, 2.5, 3.5): hit("snare", bb * 4 + s, "x")
fill(b + 3, 3)
# 立ち上げ1: 高速に乗る。リードのソロ（キーボードの弾き方）・ハットが16分・上がる音
def rise(name, solo=True):
    b = B0[name]
    if solo:
        for i, s_ in enumerate(SOLO): lead_line(s_, (b + 2 * i) * 4, "lead", 92)
    for i in range(8): full_bed(b + i, hat16=(i >= 4), rh=0.7 + i * 0.03)
    crash(b); add("fx", [((b + 4) * 4, 16, 60)], vel=80); fill(b + 7, 3)
rise("立ち上げ1")
# フック2
b = B0["フック2"]
for i, h in enumerate(HC): lead_line(h, (b + 2 * i) * 4, "lead", 96)
for i in range(8): full_bed(b + i, hat16=(i % 4 == 3))
crash(b); crash(b + 4); fill(b + 7, 1)
add("fx", [(B0["サビ1"] * 4 - 2, 2, 67)], vel=70)
# サビ1: のばす長い句。鍵盤ののばし＋刻み、右手は歌の下、ベースは前へ
def chorus_bed(name, bars=None, heavy=False, half=False, major=False):
    b = B0[name]; L_ = bars or dict((n, l) for n, l, _ in SC)[name]
    for i in range(L_):
        bb = b + i
        keys_pad(bb, vel=64 + (i % 4) * 3, mark="<" if i % 2 == 0 else "", oct_=12 if heavy else 0)
        rh16(bb, dens=0.62 if not half else 0.42, lo=68, hi=93, vel=-12, rng=R, role="syn_bg", two=0.15); lh(bb, vel=-4)
        if half: dr_laid(bb); bass_half(bb)
        else:
            dr_four(bb, hat16=heavy); bass_drive(bb, nxt=CH.get(bb + 1))
            keys_stab(bb, vel=70, offs=(0.5, 1.5, 2.75, 3.5) if i % 2 == 0 else (0.75, 2.5, 3.5))
        if heavy:
            kn = bass_root(CH[bb])
            for q in range(4): addv("hkick", [(bb * 4 + q, 0.9, kn, 110 if q == 0 else 96, "")])
    crash(b); add("fx", [(b * 4, 3, 64)], vel=92)
chorus_bed("サビ1"); crash(B0["サビ1"] + 4)
# 立ち上げ2・フック3
rise("立ち上げ2", solo=False)
b = B0["立ち上げ2"]
for i, h in enumerate(HC): lead_line(h, (b + 2 * i) * 4, "lead", 92)
b = B0["フック3"]
for i, h in enumerate(HC[2:]): lead_line(h, (b + 2 * i) * 4, "lead", 98)
for i in range(4): full_bed(b + i, hat16=True)
crash(b); fill(b + 3, 4)
# 海へ: あと乗りのハーフに。鍵盤ののばし・ベースののばし・右手はまばら
b = B0["海へ"]
for i in range(12):
    bb = b + i; dr_laid(bb); keys_pad(bb, vel=60, mark="<" if i % 2 == 0 else ""); lh(bb, vel=-12, rhythm=(0, 1.5, 3))
    addv("bass", [(bb * 4, 2.5, bass_root(CH[bb]), 84, ""), (bb * 4 + 2.75, 1, bass_root(CH[bb]), 70, "")])
    rh16(bb, dens=0.3, lo=74, hi=93, vel=-22, rng=R, role="syn_bg", two=0)
crash(b); fill(b + 11, 2)
# 半サビ: 涙は風にあずけて
chorus_bed("半サビ", half=True)
fill(B0["半サビ"] + 7, 4)
# 海: ドラムなし。鍵盤・左手の5度・右手がまばら。終わりの2小節（D7）でウインカー（別のステム）と上がる音
b = B0["海"]
for i in range(8):
    bb = b + i; keys_pad(bb, vel=62, mark="<" if i in (0, 4, 6) else ""); lh5(bb, vel=56); rh16(bb, dens=0.22, lo=78, hi=93, vel=-26, rng=R, role="syn_bg", two=0)
    bass_long(bb, vel=58) if i >= 4 else None
crash(b); add("fx", [((b + 6) * 4, 8, 60)], vel=78)
# 帰り道: ト長調。4つ打ち（明るく）、ベースは弾む、右手は高く明るく
b = B0["帰り道"]
for i in range(12):
    bb = b + i; dr_four(bb, snare=(i >= 4), soft=(i < 4)); bass_bounce(bb, vel=-8); lh(bb, vel=-8)
    rh16(bb, dens=0.48, lo=71, hi=93, vel=-18, rng=R, role="syn_bg", two=0.1)
    if i % 4 == 0: keys_pad(bb, vel=58, d=8, mark="<")
crash(b); fill(b + 11, 1)
# 静けさ: 鍵盤・左手の5度・右手まばら
b = B0["静けさ"]
for i in range(4):
    bb = b + i; keys_pad(bb, vel=64, mark="<" if i == 0 else ""); lh5(bb, vel=56); rh16(bb, dens=0.24, lo=78, hi=93, vel=-24, rng=R, role="syn_bg", two=0)
add("fx", [(B0["サビ2"] * 4 - 4, 4, 67)], vel=74)
# サビ2: 長調のサビ。きらめくフック（長調）を歌のすき間に
chorus_bed("サビ2"); crash(B0["サビ2"] + 4); crash(B0["サビ2"] + 8)
lead_line(HCM[0], (B0["サビ2"] + 2) * 4, "sparkle", 68); lead_line(HCM[2], (B0["サビ2"] + 6) * 4, "sparkle", 70)
fill(B0["サビ2"] + 11, 4)
# 止まる: 全員止まる。ウインカーだけ（別のステム）と、クラッシュの余韻
crash(B0["止まる"]); keys_pad(B0["止まる"], vel=48, mark="")
# ラスサビ: いちばん強い。12小節は音程のあるキックで押し、そのあと「エンジンを止めて」で楽器が順に止まる
chorus_bed("ラスサビ", bars=12, heavy=True); crash(B0["ラスサビ"] + 4); crash(B0["ラスサビ"] + 8)
b = B0["ラスサビ"]
lead_line(HCM[0], (b + 2) * 4, "sparkle", 72); lead_line(HCM[2], (b + 6) * 4, "sparkle", 74)
for i in range(12, 20):
    bb = b + i; keys_pad(bb, vel=70 - (i - 12) * 2, mark="<" if i in (12, 15, 18) else "")
    rh16(bb, dens=max(0.3, 0.7 - (i - 12) * 0.05), lo=70, hi=93, vel=-10 - (i - 12) * 2, rng=R, role="syn_bg" if i < 18 else "syn", two=0.12)
    if i < 18: lh(bb, vel=-4 - (i - 12) * 2)
    if i < 15: dr_four(bb, hat16=(i < 14)); bass_drive(bb, nxt=CH.get(bb + 1))
    elif i < 17: hit("kick", bb * 4, "x"); hit("hihat", bb * 4 + 2, "x"); bass_long(bb, vel=66)
    elif i < 18: bass_long(bb, vel=58)
    else: lh5(bb, vel=54)
crash(b + 12)
# 終わり: ト長調の和音。右手と鍵盤だけ、最後の和音をのばす
b = B0["終わり"]
for i in range(5):
    bb = b + i; rh16(bb, dens=0.4 - i * 0.05, lo=71, hi=93, vel=-14 - i * 2, rng=R, role="syn", two=0.1)
    if i < 4: keys_pad(bb, vel=60, mark="<" if i == 0 else "")
    lh5(bb, vel=52) if i < 4 else None
addv("keys", [((b + 4) * 4, 4, p, 64, "<") for p in (55, 59, 62, 66, 71)])

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
B1V = [L("きょ/D4/1 う/G4/.5 も/G4/.5 よ/A4/.5 く/Bb4/1 が/A4/.5 ん/G4/.5 ば/F4/.5 り/G4/.5 ま/A4/.5 し/Bb4/.5 た/G4/1.5 だ/D4/1 "
         "れ/D4/.5 も/F4/.5 い/G4/.5 わ/G4/.25 な/A4/.25 い/Bb4/.5 か/A4/.5 ら/G4/1 じ/F4/.5 ぶ/G4/.5 ん/A4/.5 で/Bb4/.5 い/C5/.5 う/Bb4/.5 か/D4/1 "
         "ぎ/F4/.5 を/G4/.5 ま/Bb4/.5 わ/A4/.5 し/G4/.5 て/F4/.5 R.5 よ/D5/.5 る/C5/.5 に/Bb4/.5 で/A4/.5 る/G4/2 R.5", 25)]
CITY = [L("R1 な/G4/.5 が/G4/.5 れ/Bb4/.5 る/A4/.5 ま/G4/.5 ち/F4/.5 の/G4/1 あ/D5/1 か/C5/.5 り/Bb4/.5 を/A4/1 "
          "ひ/G4/.5 と/A4/.5 つ/Bb4/.5 ず/C5/.5 つ/D5/1 う/C5/.5 し/Bb4/.5 ろ/A4/.5 え/G4/.5 お/F4/.5 い/G4/.5 て/A4/.5 ゆ/Bb4/.5 く/G4/1 R4", 20),
        L("R1 め/Bb4/.5 ざ/Bb4/.5 す/C5/.5 ば/D5/.5 しょ/C5/.5 わ/Bb4/.5 き/A4/.5 め/Bb4/.5 て/C5/.5 な/A4/.5 い/G4/2 "
          "R.5 そ/D4/.5 れ/F4/.5 が/G4/.5 きょ/A4/.5 う/Bb4/.5 の/A4/1 ご/G4/.5 ほ/A4/.5 う/Bb4/.5 び/G4/2.5 R4", 20)]
B2V = [L("ら/G4/.25 じ/G4/.25 お/A4/.5 の/Bb4/.5 こ/C5/.5 え/D5/.5 に/C5/.5 R.5 あ/Bb4/.5 わ/C5/.5 せ/D5/.5 て/Eb5/1.5 R1.5"),
       L("へ/D5/.5 た/D5/.25 な/C5/.25 う/Bb4/.5 た/C5/.5 を/D5/.5 R.5 お/F5/.5 お/F5/.5 き/Eb5/.5 な/D5/.5 こ/C5/.5 え/D5/.5 で/D5/2")]
CH1 = [L("よ/Bb4/1 る/C5/.5 を/D5/1.5 ぬ/F5/1 け/Eb5/.5 て/D5/1.5 R.5 ゆ/C5/.5 こ/D5/1 う/G5/6 R2", 16),
       L("だ/Bb4/.5 れ/C5/.5 の/D5/1 た/F5/.5 め/Eb5/.5 で/D5/.5 も/C5/.5 な/Bb4/1 い/C5/1 み/D5/1 ち/C5/1 を/G4/6 R2", 16)]
SEA1 = [L("し/D4/.5 ん/D4/.5 ご/Bb4/1 う/A4/.5 の/G4/.5 な/A4/.5 い/Bb4/.5 み/A4/.5 ち/G4/.5 に/F4/.5 で/G4/.5 て/G4/2"),
        L("す/F4/.5 こ/F4/.5 し/D5/1 だ/C5/.5 け/Bb4/.5 つ/A4/.5 よ/Bb4/.5 く/C5/.5 ふ/Bb4/.5 み/A4/.5 こ/F4/.5 む/G4/2"),
        L("ま/D4/.5 ど/D4/.5 を/C5/1 あ/Bb4/.5 け/A4/.5 た/G4/.5 ら/A4/.5 し/Bb4/.5 お/A4/.5 の/G4/.5 に/F4/.5 お/G4/.5 い/A4/1.5"),
        L("と/F4/.5 お/F4/.5 く/D5/.5 で/C5/.5 ま/Bb4/.5 わ/A4/.5 る/G4/1 と/Bb4/.25 う/Bb4/.25 だ/C5/.5 い/D5/.5 の/C5/.5 ひ/Bb4/.5 か/A4/.5 り/G4/1"),
        L("ほ/D4/.5 ん/D4/.5 と/D5/1 う/C5/.5 わ/Bb4/.5 だ/A4/.5 れ/Bb4/.5 か/C5/.5 に/Bb4/.5 い/A4/.5 い/G4/.5 た/A4/.5 い/Bb4/1.5"),
        L("R.5 つ/G4/.5 か/G4/.5 れ/Eb5/1.5 た/D5/1 の/C5/.5 ひ/Bb4/.5 と/A4/.5 こ/Bb4/.5 と/A4/.5 を/G4/.5 R1")]
HALF = [L("よ/Bb4/1 る/C5/1 を/D5/1 ぬ/F5/1 け/Eb5/.5 て/D5/.5 ゆ/C5/1 こ/Bb4/1 う/G4/1 な/D4/1 "
          "み/G4/.5 だ/A4/.5 わ/Bb4/1 か/C5/.5 ぜ/D5/.5 に/C5/1 あ/Bb4/.5 ず/A4/.5 け/G4/.5 て/A4/1.5 だ/F4/1 "
          "れ/G4/.5 も/A4/.5 み/Bb4/1 て/A4/.5 い/G4/.5 な/A4/.5 い/Bb4/.5 こ/C5/.5 こ/D5/.5 で/F5/1 な/Eb5/.5 ら/D5/1 す/C5/.5 "
          "こ/C5/.5 し/Bb4/.5 だ/C5/.5 け/D5/.5 よ/Eb5/1 わ/D5/.5 く/C5/.5 て/Bb4/.5 も/A4/.5 い/Bb4/1 い/G4/2", 33)]
SEA2 = [L("R1 く/G4/.5 ら/G4/.5 い/Bb4/1 う/A4/.5 み/G4/.5 に/F4/1 よ/G4/.5 せ/A4/.5 る/Bb4/1 な/C5/.5 み/Bb4/.5 の/A4/1 お/G4/1 と/G4/2 R4", 16),
        L("R1 ひ/D5/.5 と/D5/.5 つ/C5/1 い/Bb4/.5 き/A4/.5 を/G4/1 は/A4/.5 い/Bb4/.5 て/A4/2 ひ/F#4/.5 き/G4/.5 か/A4/.5 え/B4/.5 す/A4/2 R4", 16)]
HOME = [L("R.5 か/B4/.5 え/B4/.5 り/D5/.5 み/C5/.5 ち/B4/.5 わ/A4/.5 ふ/G4/.5 し/A4/.5 ぎ/B4/.5 と/C5/.5 か/B4/.5 る/A4/.5 い/G4/1.5"),
        L("R1 お/D4/.5 な/E4/.5 じ/G4/.5 け/A4/.5 し/B4/.5 き/A4/.5 が/G4/.5 ち/A4/.5 が/B4/.5 う/D5/.5 い/C5/.5 ろ/B4/1.5"),
        L("R.5 あ/B4/.25 し/B4/.25 た/D5/.5 の/C5/.5 こ/B4/.5 と/A4/.5 わ/G4/.5 R.5 あ/A4/.25 し/A4/.25 た/B4/.5 に/C5/.5 ま/D5/.5 か/E5/.5 せ/D5/.5 て/B4/1"),
        L("R.5 ほ/G4/.5 ど/G4/.5 い/B4/.5 た/A4/.5 か/G4/.5 み/E4/.5 を/D4/.5 か/E4/.5 ぜ/G4/.5 が/A4/.5 と/B4/.5 か/A4/.5 す/G4/1.5"),
        L("R.5 ひ/D5/.5 と/D5/.5 り/E5/.5 の/D5/.5 じ/B4/.5 か/A4/.5 ん/B4/.25 で/C5/.25 じゅ/D5/.5 う/D5/.5 で/E5/.5 ん/D5/.5 し/B4/.5 て/A4/1.5"),
        L("R.5 い/B4/.5 つ/B4/.5 も/C5/.5 の/D5/.5 わ/G5/1 た/F#5/.5 し/E5/.5 え/D5/.5 か/B4/.5 え/C5/.5 り/B4/.5 ゆ/A4/.5 く/G4/1")]
QUIET = [L("R1 ね/D4/1 え/B4/2 だ/A4/.5 れ/G4/.5 か/A4/.5 の/B4/.5 ま/C5/.5 え/B4/.5 で/A4/1"),
         L("R.5 わ/G4/.5 ら/G4/.5 う/E5/1.5 ま/D5/.5 え/C5/.5 に/B4/.5 こ/A4/.5 こ/B4/.5 え/C5/.5 く/B4/.5 る/A4/.5 の/A4/1")]
CH2 = [L("よ/B4/.5 る/C5/.5 を/D5/1 ぬ/G5/1 け/F#5/.5 て/E5/.5 ゆ/D5/1 こ/E5/1 う/D5/2"),
       L("だ/B4/.5 れ/C5/.5 の/D5/.5 た/E5/.5 め/D5/.5 で/C5/.5 も/B4/1 な/A4/.5 い/B4/.5 み/C5/.5 ち/B4/.5 を/G4/2"),
       L("R.5 な/D5/.5 い/D5/.5 て/E5/.5 わ/G5/1 ら/F#5/.5 い/E5/.5 ひ/D5/.5 と/E5/.5 ま/D5/.5 わ/B4/.5 り/A4/2"),
       L("ま/G4/.5 た/A4/.5 あ/B4/1 さ/C5/.5 に/B4/.5 ま/A4/.5 に/B4/.5 あ/C5/.5 う/D5/.5 よ/E5/.5 う/D5/.5 に/D5/2"),
       L("R.5 ひ/E5/.5 か/E5/.5 り/F#5/.5 の/E5/.5 つ/D5/.5 ぶ/B4/.5 を/C5/.5 か/D5/.5 ぞ/E5/.5 え/D5/.5 な/C5/.5 が/B4/.5 ら/A4/1.5"),
       L("わ/B4/.5 た/C5/.5 し/D5/.5 わ/G5/1 わ/F#5/.5 た/E5/.5 し/D5/.25 を/D5/.25 む/C5/.5 か/B4/.5 え/A4/.5 に/B4/.5 ゆ/A4/.5 く/G4/1.5")]
LASTV = [L("よ/B4/1 る/C5/.5 を/D5/1.5 ぬ/G5/1 け/F#5/.5 て/E5/1.5 R.5 ゆ/D5/.5 こ/E5/1 う/G5/6 R2", 16),
         L("だ/B4/.5 れ/C5/.5 の/D5/1 た/G5/.5 め/F#5/.5 で/E5/.5 も/D5/.5 な/C5/1 い/D5/1 み/E5/1 ち/D5/1 を/B4/6 R2", 16),
         L("よ/D5/.5 わ/D5/.5 さ/E5/.5 も/D5/.5 つ/G5/1 よ/F#5/.5 さ/E5/.5 も/D5/1 の/E5/1 せ/F#5/2 て/G5/4 R4", 16),
         L("R.5 ま/B4/.5 ど/B4/.5 の/D5/.5 そ/C5/.5 と/B4/.5 に/A4/1 あ/G4/.5 さ/A4/.5 が/B4/1 く/D5/1 る/D5/1 R4", 12),
         L("R1 え/E5/1 ん/E5/.5 じ/D5/.5 ん/C5/1 を/B4/1 と/A4/.5 め/B4/.5 て/G4/2 R4", 12),
         L("R1 た/D5/1 だ/B4/1 い/A4/1 ま/G4/3 R1", 8)]
ENDV = [L("R3 お/D5/1 か/G5/1.5 え/F#5/.5 り/E5/1 わ/D5/1 た/B4/1 し/G4/3 R4 R4", 20)]
VOC = []
def place(name, lines, beat_offset=0.0):
    t = B0[name] * BEATS + beat_offset
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((t, k, N(p), d))
            t += d
    return t
place("B1", B1V, -1.0); place("夜の街", CITY); place("B2", B2V); place("サビ1", CH1); place("海へ", SEA1); place("半サビ", HALF, -1.0)
place("海", SEA2); place("帰り道", HOME); place("静けさ", QUIET); place("サビ2", CH2); place("ラスサビ", LASTV); place("終わり", ENDV)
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
SPEC = {"syn": ("シンセ（16分の右手）", "kfbPulseGlide", "lead", 0.105, SP),
        "syn_bg": ("シンセ（16分の右手・歌の下）", "kfbPulseGlide", "lead", 0.07, SP),
        "syn_lh": ("シンセ（左手）", "kfbPulseGlide", "lead", 0.085, SP),
        "lead": ("リード（キーボードの弾き方）", "kfbPulseGlide", "lead", 0.14, [{"type": "pingpong", "beats": 0.75, "mix": 0.1, "feedback": 0.22}] + SP),
        "sparkle": ("きらめくフック", "kfbPulsePluck", "lead", 0.06, [{"type": "pingpong", "beats": 0.75, "mix": 0.2, "feedback": 0.35}] + SP),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.08, SP),
        "keys_st": ("ソウの鍵盤（刻み）", "kfbSawKeys", "lead", 0.07, SP),
        "lh5": ("左手の5度", "kfbPulseGlide", "lead", 0.09, SP),
        "bass": ("ベース", "kfbTailBass", "bass", 0.26, []),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.25, []),
        "fx": ("効果音", "kfbHardFx", "lead", 0.26, [])}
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
            vv = v if v is not None else 80
            out.append(f"{nm(p)}:{fmt(d)}{mk}%{int(max(30, min(120, vv)))}"); t = s + d
        pan = (-0.12, 0.12, -0.24, 0.24, 0.0, -0.3, 0.3, -0.06, 0.06)[vi % 9] if len(voices) > 1 else 0
        if role == "syn_lh": pan -= 0.1
        if role in ("syn", "syn_bg"): pan += 0.08
        P = dict(role=f"{name}{vi + 1 if len(voices) > 1 else ''}", instrument=inst, patch=patch, notes=" ".join(out),
                 volume=vol, pan=round(pan, 2), reverb=0, noRestrike=True, humanTiming=0.2 if inst != "bass" else 0.1)
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst, g in GRID.items():
    parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst,
                      notes="g:" + "".join(g.get(k, ".") if k < CUT * 4 else "." for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="午前二時のUターン（歌：重音テト・仮）", description="仮: える姉さんの曲 6（名前は歌詞に入れない）。しごと終わりの夜、行き先を決めずに車を出し、海で引き返す、ひとりの時間の歌。旭さんの曲1の曲調（16分で跳ぶ右手）で、和音・ベース・旋律は新しく書いた。Uターンで短調から長調へ。",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False,
          chords=" ".join(CH[i] for i in range(TOTAL)), parts=parts, sections=[{"kind": k, "bars": l} for _, l, k in SC],
          vocals=[{"voice": "teto", "notes": vocal_notes(), "volume": 0.74, "pan": 0, "reverb": 0.18, "vibrato": 30, "vibratoRate": 5.3}], vocalLevel=0.62)
path = sys.argv[1]; json.dump(js, open(path, "w"), ensure_ascii=False, indent=1)
print(f"○ パート {len(parts)}・{TOTAL} 小節・歌 {len(VOC)} 音")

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
    if x["scene"] in ("海", "静けさ", "終わり"): mk += "?"                          # 海・静けさ・終わりは弱く
    elif k == "chorus" and x["head"]: mk += "!"                                     # サビの句の頭は強く
    if up and x["midi"] >= x["prev"] + 5 and x["scene"] not in ("語り",): mk += "/"   # 4度以上跳ぶ所でしゃくる
    if L_ >= 1.0 and x["scene"] not in ("夜の街", "海へ", "帰り道", "B1"): mk += "~"        # のばす音にビブラート（Aメロと語りはまっすぐ）
    return mk
remark(path, S, tune)
vocal_polish(path, S, {"verse": 8, "pre": 14, "chorus": 24, "bridge": 10, "intro": 0, "interlude": 0, "solo": 0, "outro": 0},
             scoop=0.35, slash=0.7, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
dyn = []
base = {"verse": -0.06, "pre": 0.02, "chorus": 0.12, "bridge": -0.2}
for n_, b0, l_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, l_, 2):
        st = (b0 + q) * BEATS; bs = base[k_] + (0.06 if n_ == "ラスサビ" else 0) + (0.04 if n_ == "B2" else 0)
        dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
js = json.load(open(path)); js["vocals"][0]["dynamics"] = dyn; js["vocals"][0]["debreath"] = 0.5; json.dump(js, open(path, "w"), ensure_ascii=False)
sing_ends(path, S, human=0.5)

# ---------- この曲だけの音: 数字で作ったウインカーの音（カチ・コチ） ----------
def make_blinker(out):
    import soundfile as sf
    SR = 44100; rng = np.random.default_rng(1222); beat = 60 / BPM
    total = int(TOTAL * 4 * beat * SR) + SR; y = np.zeros(total)
    def click(f1, f2, amp):
        n = int(0.05 * SR); t = np.arange(n) / SR
        x = (np.sin(2 * np.pi * f1 * t) * np.exp(-t / 0.006) + 0.6 * np.sin(2 * np.pi * f2 * t) * np.exp(-t / 0.012)
             + 0.5 * rng.standard_normal(n) * np.exp(-t / 0.002))
        return x * amp
    def blink(bar0, bars, amp):
        for q in range(int(bars * 4)):
            t = (bar0 * 4 + q) * beat
            for dt, (f1, f2) in ((0, (2300, 1400)), (beat * 0.5, (1700, 1100))):       # 光る時の「カチ」と消える時の「コチ」
                c = click(f1, f2, amp * (1 if dt == 0 else 0.8)); i0 = int((t + dt) * SR); y[i0:i0 + len(c)] += c
    blink(B0["始まり"], 1, 0.6)                                                       # 始まり
    blink(B0["海"] + 6, 2, 0.45)                                                      # Uターン
    blink(B0["止まる"], 1, 0.55)                                                      # 止まる小節
    y = y / (np.abs(y).max() + 1e-12) * 0.7
    sf.write(out, np.stack([y * 0.85, y], 1), SR); print("○ ウインカーの音:", out)        # 左右をほんの少しずらす
if "--blinker" in sys.argv: make_blinker(sys.argv[sys.argv.index("--blinker") + 1])
