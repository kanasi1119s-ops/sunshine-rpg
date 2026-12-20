#!/usr/bin/env python3
# U17-21「十年越しの返信」（仮）— える姉さんの曲 5（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-20）
# 人間「同時にもう一曲作れる？」→（える姉さんをもう1曲）→（歌詞と曲を決める表）→「良い」
#   見せたあと作る前に気づいた「っ」: A1「わらって ばかり」→「わらう ばかりで」（人間に伝える）
# 2026-12-20 人間「2曲目歌詞から年齢はなくそう」→ 手紙の「じゅうごさいで」→「まだ こどもで」・A1 の「にじゅうご」→「おとなで」
# 物語: へやのすみの箱の底から、子どものころの自分が書いた手紙が出てくる。「おとなのわたしへ。わらえてますか。わたしの好きをすてないで」。
#   大人になった姉さんは、苦いものも飲めるようになり、涙はひとりの時だけ。それでも甘いものも厚いお肉も、まだ好き。
#   変わらない好きを書いて昔の自分に返事を出し、もう1枚、次の自分への手紙を箱にしまう。
# 曲調: 旭さんの曲1の芯（16分で大きく跳ぶ右手のシンセ・左手の和音・ソウの鍵盤・エレクトロのドラム）。和音・ベース・旋律は新しく書く。
# 126・ロ短調・137小節（約4分21秒）。形の骨組みはくじ（tools/vt3/form_dice.py 種71 --skeleton）から、長い所を短くした。
# ノリ: あと乗りのハーフ（主）・まっすぐ4つ打ち（静かな場面・Aメロ）。背中の地図（前のめり）とちがうノリにする。
# 始まり＝ペンで紙に書く音と、声だけの「おとなの わたしへ」（くじは手びょうしだが、クラップは使わない決まりなのでペンの音）。
# 終わり＝楽器がひとつずつ抜けて、曲1の右手（16分で跳ぶシンセ）だけが残る。
# 旋律の芯（くじ）: 裏・裏・表の3音（シンコペーション）を同じ高さで。崩し: 句の長さを5・3小節／3・3・2小節にする・6度以上跳び上がってのばす
# 和音: 手紙（子どものころの自分）の場面は B の音をずっと下に置いたまま上だけ動かす（止まった部屋）。今の自分の場面だけ、調の外の E（明るい4の和音）を使う。
# この曲だけのもの: 数字で作ったペンの音（書く音）と、紙をまるめる音（B の「いちまいめは まるめて すてた」）。別の音としてステムに足す。
# 声: ウィスパー（1曲通して1種類）
# 使い方: python3 assets-src/ai-songs/_gen/u17_21_eru_henshin.py 出力.json [--pen 出力.wav]
import sys, json, random, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

BPM = 126; BEATS = 4
random.seed(1221)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)

SC = [("始まり", 4, "intro"), ("手紙", 16, "verse"), ("半サビ", 12, "chorus"), ("A1", 12, "verse"), ("A倍", 4, "pre"), ("サビ1", 8, "chorus"),
      ("A2", 6, "verse"), ("語り", 10, "pre"), ("B", 8, "pre"), ("サビ2", 8, "chorus"), ("立ち上げ", 8, "solo"), ("次の手紙", 12, "verse"),
      ("ラスサビ", 12, "chorus"), ("封", 9, "verse"), ("静けさ", 8, "bridge")]
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 137

# 和音: (ベースの音, [和音の音の半音])
PC = {"Bm9": (11, [11, 2, 6, 9, 1]), "Bm7": (11, [11, 2, 6, 9]), "Gmaj7/B": (11, [7, 11, 2, 6]), "A/B": (11, [9, 1, 4]), "Gmaj7": (7, [7, 11, 2, 6]),
      "A": (9, [9, 1, 4]), "A6": (9, [9, 1, 4, 6]), "F#m7": (6, [6, 9, 1, 4]), "E": (4, [4, 8, 11]), "E9": (4, [4, 8, 11, 2, 6]), "Em7": (4, [4, 7, 11, 2]),
      "Em9": (4, [4, 7, 11, 2, 6]), "F#7sus4": (6, [6, 11, 1, 4]), "Dmaj7": (2, [2, 6, 9, 1]), "Bm7/A": (9, [11, 2, 6, 9]), "G": (7, [7, 11, 2])}
def tones(c): return PC[c][1]
def broot(c): return PC[c][0]
CH = {}
def setch(name, seq):
    for i in range(dict((n, l) for n, l, _ in SC)[name]): CH[B0[name] + i] = seq[i % len(seq)]
P_L = ["Bm9", "Gmaj7/B", "A/B", "Bm9"]
setch("始まり", ["Bm9"]); setch("手紙", P_L)
setch("半サビ", ["Gmaj7", "A", "F#m7", "Bm7", "Em7", "F#m7", "Gmaj7", "A", "Gmaj7", "A", "Bm7", "Bm7"])
setch("A1", ["Bm7", "E9", "Gmaj7", "F#m7"]); setch("A倍", ["Gmaj7", "A", "Gmaj7", "A"]); setch("サビ1", ["Gmaj7", "A", "Bm7", "E"])
setch("A2", ["Bm7", "E9", "Gmaj7", "F#m7", "Gmaj7", "F#7sus4"])
setch("語り", ["Bm7", "Bm7", "Gmaj7", "A", "Bm7", "Bm7/A", "E", "E", "Gmaj7", "F#7sus4"])
setch("B", ["Em7", "F#m7", "Gmaj7", "A", "Em7", "F#m7", "Gmaj7", "F#7sus4"]); setch("サビ2", ["Gmaj7", "A", "Bm7", "E"])
setch("立ち上げ", ["Bm9", "Gmaj7/B", "A/B", "Bm9", "Gmaj7", "A", "Bm7", "F#7sus4"])
setch("次の手紙", ["Dmaj7", "E", "Bm7", "Bm7", "F#m7", "Dmaj7", "E", "Bm7", "Gmaj7", "A", "Gmaj7", "A"])
setch("ラスサビ", ["Gmaj7", "A", "F#m7", "Bm7", "Em7", "F#m7", "Gmaj7", "A", "Gmaj7", "A", "Bm7", "Bm7"])
setch("封", P_L[:3]); setch("静けさ", ["Bm9", "Gmaj7", "Em9", "F#7sus4", "Bm9", "Gmaj7/B", "Bm9", "Bm9"])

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


# あと乗りのハーフ（主）: キックは1拍目と3拍目の手前、スネアは3拍目だけ。ハットは8分（サビは16分）
def dr_laid(bar, hat16=False):
    t0 = bar * 4
    hit("kick", t0, "X"); hit("kick", t0 + 1.75, "x"); hit("kick", t0 + 2.75, "x"); hit("snare", t0 + 2, "X")
    if bar % 2: hit("snare", t0 + 3.75, "x")
    step = 0.25 if hat16 else 0.5; s = 0.0
    while s < 4 - 1e-6: hit("hihat", t0 + s, "X" if abs(s % 1) < 1e-6 else "x"); s += step
def dr_four(bar, snare=False, soft=False):
    t0 = bar * 4
    for q in range(4): hit("kick", t0 + q, "x" if soft or q else "X")
    for q in range(4): hit("hihat", t0 + q + 0.5, "x")
    if snare: hit("snare", t0 + 1, "x"); hit("snare", t0 + 3, "X")
def bass_laid(bar, vel=0):
    c = CH[bar]; r = bass_root(c); t0 = bar * 4
    addv("bass", [(t0, 1.25, r, 98 + vel, ""), (t0 + 1.75, 0.5, r, 80 + vel, "'"), (t0 + 2.75, 0.75, r + 7, 84 + vel, ""), (t0 + 3.5, 0.5, r + 12, 76 + vel, "'")])
def bass_pedal(bar, vel=0):
    t0 = bar * 4; r = bass_root(CH[bar])
    addv("bass", [(t0 + o, 0.4, r, (90 if o == 0 else 70) + vel, "'") for o in (0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5)])

# ================= 伴奏 =================
R = random.Random(71)
# 始まり: ペンの音と声だけ（伴奏なし。ペンの音は別のステム）。最後の小節で鍵盤がふくらんで入る
b = B0["始まり"]; keys_pad(b + 3, vel=40, mark="<")
# 手紙: 曲1の右手がひとりで出てきて、5小節目からドラム（まっすぐ4つ・やわらかく）・ベース・左手
b = B0["手紙"]
for i in range(16):
    bb = b + i
    if i < 4: rh16(bb, dens=0.62 + i * 0.05, lo=64, hi=93, vel=-8 + i * 2, rng=R, role="syn", two=0.2)
    else: rh16(bb, dens=0.45, lo=68, hi=91, vel=-20, rng=R, role="syn_bg", two=0.1)
    keys_pad(bb, vel=48 + (i // 4) * 3, mark="<" if i % 4 == 0 else "")
    if i >= 4: dr_four(bb, soft=(i < 8), snare=(i >= 8)); lh(bb, vel=-10)
    if 4 <= i < 8: bass_long(bb, vel=60)
    elif i >= 8: bass_pedal(bb, vel=-14)
fill(b + 15, 4)
add("fx", [(B0["半サビ"] * 4 - 4, 4, 67)], vel=70)
# 半サビ: 昔の自分の願い。あと乗りのハーフ
def chorus_bed(name, heavy=False, gaps=None):
    b = B0[name]; L_ = dict((n, l) for n, l, _ in SC)[name]
    for i in range(L_):
        bb = b + i
        keys_pad(bb, vel=62 + (i % 4) * 3, mark="<" if i % 2 == 0 else "", oct_=12 if heavy else 0)
        rh16(bb, dens=0.62, lo=68, hi=93, vel=-12, rng=R, role="syn_bg", two=0.15); lh(bb, vel=-4)
        dr_laid(bb, hat16=(name != "半サビ")); bass_laid(bb)
        if name != "半サビ": keys_stab(bb, vel=70, offs=(0.75, 1.5, 3.5) if i % 2 == 0 else (0.5, 2.5, 3.25))
        if heavy:
            kn = bass_root(CH[bb])
            for q in (0, 2.75): addv("hkick", [(bb * 4 + q, 0.9, kn, 110 if q == 0 else 96, "")])
    crash(b); add("fx", [(b * 4, 3, 64)], vel=90)
chorus_bed("半サビ"); crash(B0["半サビ"] + 8); fill(B0["半サビ"] + 7, 1); fill(B0["半サビ"] + 11, 2)
# A1: 今の部屋。まっすぐ4つ（やわらかく）、ベースは8分、右手はまばら。E（調の外）で明るく
b = B0["A1"]
for i in range(12):
    bb = b + i; dr_four(bb, soft=True, snare=(i >= 6)); lh(bb, vel=-8, rhythm=(0, 1.5, 2.5, 3))
    addv("bass", [(bb * 4 + o, 0.45, bass_root(CH[bb]), 82 if o == 0 else 64, "'") for o in (0, 1, 1.5, 2, 3, 3.5)])
    if i >= 4: rh16(bb, dens=0.32, lo=70, hi=91, vel=-24, rng=R, role="syn_bg", two=0)
    if i % 4 == 0: keys_pad(bb, vel=50, d=8, mark="<")
fill(b + 11, 3)
# A倍: 胸の音が早くなる
b = B0["A倍"]
for i in range(4):
    bb = b + i; dr_double(bb); bass_drive(bb, vel=-4, nxt=CH.get(bb + 1)); lh(bb, vel=-2); rh16(bb, dens=0.75, rng=R, vel=-10, role="syn_bg")
add("fx", [(b * 4, 16, 60)], vel=80); fill(b + 3, 3)
# サビ1
chorus_bed("サビ1"); crash(B0["サビ1"] + 4); fill(B0["サビ1"] + 7, 2)
# A2: 楽器を減らす（鍵盤ののばし・左手・ベースののばし・ハットだけ）
b = B0["A2"]
for i in range(6):
    bb = b + i; keys_pad(bb, vel=64, mark="<" if i % 2 == 0 else ""); lh5(bb, vel=58); bass_long(bb, vel=64)
    for q in (0.5, 1.5, 2.5, 3.5): hit("hihat", bb * 4 + q, "x")
    rh16(bb, dens=max(0.25, 0.5 - i * 0.05), lo=72, hi=92, vel=-20, rng=R, role="syn_bg", two=0)   # サビから少しずつ減らす（急に消さない）
crash(b)
# 語り: ブレイクビートで早口。ベースは短く刻む
b = B0["語り"]
for i in range(10):
    bb = b + i; dr_break(bb); bass_rap(bb); lh(bb, vel=-12, rhythm=(0, 1.5, 3))
    if i >= 6: rh16(bb, dens=0.3, lo=72, hi=91, vel=-24, rng=R, role="syn_bg", two=0)
crash(b); fill(b + 9, 1)
# B: ペンを取る。だんだん厚く（スネアが細かく・右手がこく）
b = B0["B"]
for i in range(8):
    bb = b + i; keys_pad(bb, vel=54 + i * 3, mark="<"); lh(bb, vel=-10 + i); bass_laid(bb, vel=-12 + i * 2)
    rh16(bb, dens=0.3 + i * 0.06, lo=68, hi=91, vel=-22 + i * 2, rng=R, role="syn_bg", two=0.1)
    dr_four(bb, snare=True, soft=(i < 4))
    if i >= 6:
        for s in (0.5, 1.5, 2.5, 3.25, 3.5, 3.75): hit("snare", bb * 4 + s, "x")
add("fx", [((b + 4) * 4, 16, 60)], vel=82)
# サビ2: サビ1にきらめくフック（歌のすき間）
chorus_bed("サビ2"); crash(B0["サビ2"] + 4); fill(B0["サビ2"] + 7, 3)
# 立ち上げ: 歌なし。キーボードの弾き方のリードで、曲のフック
HOOKB = ["R.5 B4/.5 R.5 B4/.5 B4/.5 D5/.5 F#5/1 E5/.5 D5/.5 C#5/.5 D5/.5 E5/1 B4/1",
         "R.5 D5/.5 R.5 D5/.5 D5/.5 F#5/.5 A5/1 G5/.5 F#5/.5 E5/.5 F#5/.5 D5/2",
         "R.5 B4/.5 R.5 B4/.5 B4/.5 D5/.5 F#5/1 E5/.5 D5/.5 C#5/.5 B4/.5 A4/1 B4/1",
         "G5/1 F#5/.5 E5/.5 D5/.5 E5/.5 F#5/1 B5/1.5 A5/.5 F#5/2"]
def lead_line(spec, t0, role="lead", vel=92, tr=0):
    t = t0; out = []
    for x in spec.split():
        if x.startswith("R"): t += float(x[1:]); continue
        p, d = x.split("/"); d = float(d)
        acc = d >= 0.75 and N(p) >= 78
        out.append((t, d * 0.92, N(p) + tr, min(118, vel + (14 if acc else 0) + int(random.gauss(0, 4))), "'" if d <= 0.25 else ("<" if d >= 2 else "")))
        t += d
    assert abs(t - t0 - 8) < 1e-6, (spec, t - t0)
    addv(role, out)
b = B0["立ち上げ"]
for i, h in enumerate(HOOKB): lead_line(h, (b + 2 * i) * 4, "lead", 94)
for i in range(8):
    bb = b + i; rh16(bb, dens=0.8, rng=R, vel=-6, role="syn"); lh(bb); bass_laid(bb); dr_laid(bb, hat16=(i >= 4))
    keys_stab(bb, vel=70, offs=(0.75, 1.5, 3.5))
crash(b); crash(b + 4); fill(b + 7, 4)
# 次の手紙: 明るい D・E。楽器を減らして（鍵盤・左手・ベースののばし・まっすぐ4つのやわらかいキック）
b = B0["次の手紙"]
for i in range(12):
    bb = b + i; keys_pad(bb, vel=54, mark="<" if i % 2 == 0 else ""); lh(bb, vel=-14, rhythm=(0, 1.5, 3)); bass_long(bb, vel=62)
    if i >= 2: dr_four(bb, soft=True)
    rh16(bb, dens=0.42 if i < 3 else 0.3, lo=74, hi=93, vel=-22, rng=R, role="syn_bg", two=0)
crash(b)
add("fx", [(B0["ラスサビ"] * 4 - 8, 8, 60)], vel=88); fill(b + 11, 1)
# ラスサビ: いちばん強い。音程のあるキック、フックをきらめく音で歌のすき間に
chorus_bed("ラスサビ", heavy=True); crash(B0["ラスサビ"] + 4); crash(B0["ラスサビ"] + 8)
b = B0["ラスサビ"]
for k, h in ((2, 0), (6, 1), (10, 2)): lead_line(HOOKB[h], (b + k) * 4, "sparkle", 72)
fill(b + 11, 4)
# 封: B の音を下に置いたまま（手紙の部屋に戻る）。曲1の右手・左手・ベースの8分・まっすぐ4つ
b = B0["封"]
for i in range(9):
    bb = b + i; rh16(bb, dens=0.5, lo=68, hi=91, vel=-16, rng=R, role="syn", two=0.1); lh(bb, vel=-10); bass_pedal(bb, vel=-16)
    dr_four(bb, soft=True); keys_pad(bb, vel=50, mark="<" if i % 3 == 0 else "")
# 静けさ: 楽器がひとつずつ抜ける（ベース→左手→鍵盤）。最後は曲1の右手だけ
b = B0["静けさ"]
for i in range(8):
    bb = b + i
    rh16(bb, dens=0.55 - i * 0.03, lo=66, hi=93, vel=-10 - i * 2, rng=R, role="syn", two=0.12)
    if i < 6: keys_pad(bb, vel=62 - i * 2, mark="<" if i == 0 else "")              # 楽器は1つずつ、間をあけて抜く
    if i < 4: lh5(bb, vel=54)
    if i < 3: bass_long(bb, vel=60 - i * 3)
    if i < 1: dr_four(bb, soft=True)
    elif i < 2: hit("kick", bb * 4, "x")
addv("syn", [((b + 7) * 4 + 3.75, 4, 83, 70, "")])                                    # 最後の1音（B5）をのばして終わる

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
def M(kanas, pattern, beats=8):
    ks = kanas.split(); out = []; i = 0
    for x in pattern.split():
        if x.startswith("R"): out.append(x)
        else: _, p, d = x.split("/"); out.append(f"{ks[i]}/{p}/{d}"); i += 1
    assert i == len(ks), (kanas, i, len(ks))
    return L(" ".join(out), beats)
INTRO = [L("R.5 お/F#4/.5 R.5 と/F#4/.5 な/F#4/1 の/E4/.5 わ/D4/.5 た/E4/.5 し/F#4/.5 え/B3/3"),
         L("R.5 こ/F#4/.5 R.5 れ/F#4/.5 を/F#4/.5 よ/A4/.5 む/G4/.5 こ/F#4/.25 ろ/E4/.25 わ/D4/.5 ら/E4/.5 え/F#4/.5 て/B4/1 ま/A4/.5 す/F#4/.25 か/F#4/.75")]
T13a = "x/B3/.25 x/B3/.25 x/B3/.25 x/B3/.25 x/F#4/.5 x/E4/.5 x/D4/.5 R1 x/C#4/.5 x/D4/.5 x/E4/.5 x/F#4/.5 x/A4/.5 x/F#4/1 R1"
T12a = "x/D4/.25 x/D4/.25 x/D4/.5 x/B4/.5 x/A4/.5 x/F#4/1 R1 x/E4/.5 x/F#4/.5 x/D4/.5 x/E4/.5 x/C#4/.25 x/B3/1.75"
T13b = "x/B3/.25 x/B3/.25 x/B3/.25 x/B3/.25 x/A4/.5 x/G4/.5 x/F#4/.5 R1 x/E4/.5 x/F#4/.5 x/G4/.5 x/A4/.5 x/B4/.5 x/A4/1 R1"
T12b = "x/D4/.25 x/D4/.25 x/D4/.5 x/C#5/.5 x/B4/.5 x/A4/1 R1 x/G4/.5 x/F#4/.5 x/E4/.5 x/D4/.5 x/C#4/.25 x/D4/1.75"
LETTER = [M("い ま の わ た し わ ま だ こ ど も で", T13a), M("す き な も の し か え ら べ な い", T12a),
          M("に が い も の わ に が い と い う し", T13b), M("な み だ も す ぐ に こ ぼ れ ま す", T12b),
          M("み ん な が い う お と な に な れ が", T13a), M("ま だ よ く わ か ら な い け れ ど", T12a),
          L("ひ/F#4/.5 と/F#4/.5 つ/F#4/.5 だ/E4/.5 R.5 け/D4/.5 お/E4/.5 ね/F#4/.5 が/D5/1 い/C#5/.5 さ/B4/.5 せ/A4/.5 て/B4/1.5"),
          L("わ/D4/.25 た/D4/.25 し/D4/.5 の/B4/.5 す/A4/.5 き/F#4/1 R1 を/E4/.5 す/F#4/.5 て/D4/.5 な/C#4/.25 い/D4/.25 で/B3/2")]
WISH = [L("つ/D5/1 よ/C#5/.5 く/B4/1.5 な/A4/.5 ら/B4/.5 な/D5/1 く/C#5/.5 て/B4/1 R.5 い/A4/.5 い/F#4/.5 よ/F#4/2.5 R.5 か/B4/1 "
          "し/B4/.5 こ/C#5/.5 く/D5/1 な/E5/.5 ら/D5/.5 な/C#5/.5 く/B4/.5 て/A4/1 い/B4/.5 い/A4/.5 よ/F#4/1.5 R.5 R3 あ/F#4/1 "
          "の/A4/.5 ひ/B4/.5 の/D5/1 わ/F#5/1.5 た/E5/.5 し/D5/.5 が/C#5/.5 す/B4/1 き/A4/.5 だ/B4/.5 と/D5/1 い/C#5/1 え/B4/.5 た/A4/1.5 も/F#4/1 "
          "の/F#4/.5 を/A4/.5 ひ/B4/1 と/D5/.5 つ/C#5/1.5 だ/B4/.5 い/A4/.5 じ/B4/1 に/A4/1 R1 し/F#4/.5 て/E4/.5 い/F#4/1 て/B3/2", 48)]
A1 = [L("R1 へ/D4/.5 や/D4/.5 の/E4/.5 す/F#4/.5 み/A4/.5 の/F#4/.5 は/E4/.5 こ/F#4/.5 の/D4/.5 そ/E4/.5 こ/F#4/2"),
      L("R1 い/D4/.5 ろ/D4/.5 の/E4/.5 あ/F#4/.5 せ/B4/.5 た/A4/.5 ふ/G4/.5 う/F#4/.5 と/E4/.5 う/D4/.5 に/E4/2"),
      L("R.5 み/F#4/.5 お/F#4/.5 ぼ/A4/.5 え/G4/.5 の/F#4/.5 あ/E4/.5 る/D4/.5 ま/E4/.5 る/F#4/.5 い/A4/.5 も/B4/.5 じ/A4/2"),
      L("R1 ゆ/B4/.5 び/A4/.5 が/F#4/1 す/E4/.5 こ/F#4/.5 し/D4/1 ふ/E4/.5 る/F#4/.5 え/E4/.5 た/D4/1.5"),
      L("R1 い/F#4/.5 ま/F#4/.5 の/A4/.5 わ/B4/.5 た/A4/.5 し/F#4/.5 わ/E4/.5 お/F#4/.5 と/A4/.5 な/G#4/.5 で/F#4/2"),
      L("R.5 ひ/D4/.25 と/D4/.25 の/E4/.5 ま/F#4/.5 え/A4/.5 で/B4/.5 わ/A4/.5 わ/F#4/.5 ら/E4/.5 う/D4/.5 ば/E4/.5 か/F#4/.5 り/E4/.5 で/D4/1.5")]
FAST = [L("む/F#4/.25 ね/F#4/.25 の/F#4/.25 お/F#4/.25 と/D5/.5 が/C#5/.5 R.5 は/B4/.5 や/A4/.5 く/B4/.5 な/C#5/.5 る/D5/1.5 R2"),
        L("あ/A4/.25 の/A4/.25 こ/A4/.25 が/A4/.25 ま/E5/.5 だ/D5/.5 R.5 こ/C#5/.5 こ/B4/.5 に/C#5/.5 い/D5/.5 る/E5/1.5 R2")]
CH1 = [L("R.5 だ/D5/.5 R.5 い/D5/.5 じょ/D5/.5 う/C#5/.5 ぶ/B4/.5 だ/A4/.25 よ/B4/.25 と/D5/.5 か/F#5/1 き/E5/.5 た/D5/.5 い/C#5/1.5"),
       L("で/B4/.5 も/C#5/.5 ほ/D5/.5 ん/E5/.5 と/D5/.5 う/C#5/.5 わ/B4/1 ど/A4/.5 う/B4/.5 だ/A4/.5 ろ/F#4/.5 う/F#4/2"),
       L("R.5 す/D5/.5 R.5 き/D5/.5 を/D5/.5 す/E5/.5 き/F#5/.5 と/E5/.25 い/D5/.25 え/C#5/.5 て/B4/.5 い/A4/.5 る/B4/.5 か/C#5/.5 な/D5/1.5"),
       L("あ/F#5/1 の/E5/.5 ひ/D5/.5 の/C#5/.5 こ/B4/.5 え/A4/.5 に/B4/.5 こ/C#5/.5 た/D5/.5 え/C#5/.5 た/A4/.5 い/B4/2")]
A2 = [L("R.5 に/D4/.5 が/E4/.5 い/F#4/.5 も/A4/.5 の/G4/.5 も/F#4/.5 の/E4/.25 め/F#4/.25 る/A4/.5 よ/B4/.5 う/A4/.5 に/G#4/.5 な/F#4/.5 り/E4/1.5"),
      L("R1 な/D4/.5 み/E4/.5 だ/F#4/.5 わ/D4/.5 ひ/B4/.5 と/A4/.5 り/F#4/.5 の/E4/.5 と/F#4/.5 き/A4/.5 だ/F#4/.5 け/E4/1.5"),
      L("R.5 せ/F#4/.5 の/A4/.5 び/B4/.5 を/D5/1 し/C#5/.5 た/B4/.5 ぶ/A4/.5 ん/B4/.5 だ/A4/.5 け/F#4/.5 と/E4/.5 お/D4/.5 く/E4/1")]
RAP = [L("う/D5/.25 ま/D5/.25 く/C#5/.5 や/B4/.25 れ/B4/.25 た/A4/.5 R.5 ひ/F#4/.5 も/E4/1 あ/F#4/.5 れ/E4/.5 ば/D4/1 R2"),
       L("ま/E5/.25 け/E5/.25 た/D5/.5 よ/C#5/.25 る/C#5/.25 も/B4/.5 R.5 か/A4/.25 ぞ/A4/.25 え/G4/.5 き/F#4/.5 れ/E4/.5 な/D4/.5 い/E4/1 R2"),
       L("で/F#5/.5 も/E5/.5 R.5 あ/D5/.25 ま/D5/.25 い/C#5/.5 も/B4/.25 の/B4/.25 わ/A4/.5 ま/B4/.5 だ/A4/.5 す/F#4/.5 き/F#4/1 R2"),
       L("あ/F#5/.5 つ/E5/.5 い/D5/.5 R.5 お/C#5/.25 に/C#5/.25 く/B4/.5 も/A4/.5 ま/B4/.5 だ/A4/.5 す/G#4/.5 き/G#4/1 R2"),
       L("か/D5/.25 わ/D5/.25 ら/C#5/.25 な/B4/.25 い/A4/.5 も/B4/.25 の/B4/.25 が/A4/.5 R.5 こ/F#4/.25 こ/F#4/.25 に/E4/.5 あ/D4/.5 る/E4/.5 よ/B3/1 R2")]
BB = [L("R1 ぺ/B4/.5 ん/B4/.5 を/A4/1 と/F#4/.5 る/E4/.5 て/D4/.5 が/E4/.5 R.5 ゆ/F#4/.5 れ/A4/1 て/G4/3 R2", 12),
      L("R1 い/D5/.5 ち/D5/.5 ま/C#5/.5 い/B4/.5 め/A4/.5 わ/B4/.5 ま/C#5/.5 る/D5/.5 め/E5/1 て/D5/.5 R.5 す/C#5/.5 て/B4/.5 た/A4/3 R1", 12),
      L("に/E5/.5 ま/E5/.5 い/D5/.5 め/C#5/.5 に/B4/.5 よ/C#5/.5 う/D5/.5 や/E5/.5 く/F#5/.5 か/E5/.5 い/D5/.5 た/C#5/.5 ひ/D5/.5 と/C#5/.5 こ/B4/.5 と/A4/.5")]
CH2 = [L("R.5 す/D5/.5 R.5 き/D5/.5 な/D5/.5 ま/E5/.5 ま/F#5/.5 で/E5/.5 こ/D5/.5 こ/C#5/.5 に/B4/.5 い/C#5/.5 る/D5/.5 よ/D5/1.5"),
       L("R1 あ/F#5/.5 の/E5/.5 ひ/D5/.5 の/C#5/.5 わ/B4/.5 た/A4/.5 し/B4/.5 に/C#5/.5 と/D5/1 ど/E5/.5 け/F#5/1.5"),
       L("R.5 ふ/D5/.5 R.5 う/D5/.5 と/D5/.5 う/C#5/.5 に/B4/.5 と/A4/.25 じ/B4/.25 こ/C#5/.5 め/D5/.5 た/C#5/.5 ね/B4/.5 が/A4/.5 い/B4/1.5"),
       L("R1 い/F#4/.5 ま/A4/.5 の/B4/.5 わ/D5/.5 た/F#5/.5 し/E5/.5 が/D5/.5 ひ/C#5/.5 ら/D5/.5 い/C#5/.5 た/B4/.5 よ/B4/1.5")]
NEXT = [L("R1 そ/D4/.5 し/E4/.5 て/F#4/1 も/A4/.5 う/A4/.5 い/B4/.5 ち/A4/.5 ま/F#4/.5 い/E4/.5 か/F#4/.5 く/F#4/1.5 "
          "R.5 つ/A4/.5 ぎ/B4/.5 の/D5/1 わ/C#5/.5 た/B4/.5 し/A4/.5 え/B4/.5 の/A4/.5 て/F#4/.5 が/E4/.5 み/F#4/2 R4", 20),
        L("R1 い/D4/.5 ま/E4/.5 の/F#4/.5 わ/A4/.5 た/B4/.5 し/A4/.5 も/F#4/.5 す/F#4/.5 き/A4/.5 な/B4/.5 も/D5/1 の/C#5/.5 を/B4/.5 "
          "R1 ひ/B4/.5 と/C#5/.5 つ/D5/1 か/C#5/.5 か/B4/.5 え/A4/.5 て/B4/.5 い/C#5/.5 く/D5/.5 か/C#5/.5 ら/B4/1.5 R4", 20)]
LASTC = [L("つ/D5/.25 よ/D5/.25 く/D5/.5 な/F#5/1 ら/E5/.5 な/D5/.5 く/C#5/.5 て/B4/.5 も/C#5/.5 い/D5/1 い/C#5/.5 よ/B4/2 R4", 12),
         L("か/D5/.25 し/D5/.25 こ/D5/.25 く/D5/.25 な/F#5/1 ら/E5/.5 な/D5/.5 く/C#5/.5 て/B4/.5 も/C#5/.5 い/D5/1 い/E5/.5 よ/F#5/2 R4", 12),
         L("す/B4/.25 き/B4/.25 を/B4/.5 す/D5/.5 き/C#5/.5 と/B4/1 い/A4/.5 え/B4/.5 る/C#5/.5 わ/D5/.5 た/E5/.5 し/D5/.5 で/C#5/2 R4", 12),
         L("R1 ま/F#4/.5 た/A4/.5 こ/D5/2 こ/C#5/.5 で/B4/1.5 R1 あ/A4/.5 お/B4/.5 う/B4/4", 12)]
SEAL = [L("R.5 ふ/F#4/.5 う/F#4/.5 を/E4/.5 し/D4/.5 て/E4/1.5", 4), L("R.5 は/A4/.5 こ/A4/.5 に/F#4/.5 し/E4/.5 ま/F#4/.5 う/D4/1", 4),
        L("R.5 あ/B4/.5 か/B4/.5 り/A4/.5 を/F#4/.5 け/E4/.5 し/F#4/.5 て/D4/.5", 4), L("R.5 ま/D5/.5 ど/D5/.5 を/C#5/.5 あ/B4/.5 け/A4/.5 る/B4/1", 4),
        L("R.5 よ/F#5/.5 る/E5/.5 の/D5/.5 か/C#5/.5 ぜ/B4/1.5", 4), L("R.5 ゆ/A4/.5 び/B4/.5 に/A4/.5 い/F#4/.5 ん/E4/.5 く/F#4/1", 4)]
LASTV = [L("R.5 い/F#4/.5 R.5 ま/F#4/.5 の/F#4/1 わ/E4/.5 た/D4/.5 し/E4/.5 わ/F#4/.5 R3 R.5 わ/F#4/.5 ら/A4/.5 え/B4/1 て/A4/.5 い/F#4/.5 る/E4/.5 よ/F#4/4", 16)]
VOC = []
def place(name, lines, beat_offset=0.0):
    t = B0[name] * BEATS + beat_offset
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((t, k, N(p), d))
            t += d
    return t
place("始まり", INTRO); place("手紙", LETTER, 0.0); place("半サビ", WISH); place("A1", A1); place("A倍", FAST); place("サビ1", CH1)
place("A2", A2); place("語り", RAP); place("B", BB); place("サビ2", CH2); place("次の手紙", NEXT); place("ラスサビ", LASTC)
place("封", SEAL); place("静けさ", LASTV)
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
js = dict(title="十年越しの返信（歌：重音テト・仮）", description="仮: える姉さんの曲 5（名前は歌詞に入れない）。子どものころの自分からの手紙に、大人になった今の自分が返事を書く歌。旭さんの曲1の曲調（16分で跳ぶ右手）で、和音・ベース・旋律は新しく書いた。",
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
teto_voice(path, "whisper")
def tune(x):
    mk = ""; k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
    if x["scene"] in ("始まり", "静けさ", "封", "A2"): mk += "?"                    # 手紙の書き出し・封・終わりは弱く
    elif k == "chorus" and x["head"]: mk += "!"                                     # サビの句の頭は強く
    if up and x["midi"] >= x["prev"] + 5 and x["scene"] not in ("語り",): mk += "/"   # 4度以上跳ぶ所でしゃくる
    if L_ >= 1.0 and x["scene"] not in ("A1", "A2", "手紙", "語り"): mk += "~"        # のばす音にビブラート（Aメロと語りはまっすぐ）
    return mk
remark(path, S, tune)
vocal_polish(path, S, {"verse": 8, "pre": 14, "chorus": 24, "bridge": 10, "intro": 0, "interlude": 0, "solo": 0, "outro": 0},
             scoop=0.35, slash=0.7, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
dyn = []
base = {"verse": -0.06, "pre": 0.02, "chorus": 0.12, "bridge": -0.2}
for n_, b0, l_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, l_, 2):
        st = (b0 + q) * BEATS; bs = base[k_] + (0.06 if n_ == "ラスサビ" else 0) + (-0.06 if n_ in ("A2", "封") else 0)
        dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
js = json.load(open(path)); js["vocals"][0]["dynamics"] = dyn; js["vocals"][0]["debreath"] = 0.5; json.dump(js, open(path, "w"), ensure_ascii=False)
sing_ends(path, S, human=0.5)

# ---------- この曲だけの音: 数字で作ったペンの音（書く音）と、紙をまるめる音 ----------
def make_pen(out):
    import soundfile as sf
    SR = 44100; rng = np.random.default_rng(1221); beat = 60 / BPM
    total = int(TOTAL * 4 * beat * SR) + SR; y = np.zeros(total)
    def bp(x, lo, hi):
        X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
    def stroke(d, amp):                                                     # ペン先が紙をこする1画
        n = int(d * SR); t = np.arange(n) / SR
        env = np.sin(np.pi * np.minimum(1, t / d)) ** 0.6 * (0.7 + 0.3 * np.sin(2 * np.pi * rng.uniform(9, 16) * t))
        x = bp(rng.standard_normal(n), 2200, 7500) * env
        tick = np.zeros(n); k = min(n, int(0.004 * SR)); tick[:k] = rng.standard_normal(k) * np.linspace(1, 0, k) * 2.5
        return (x + bp(tick, 1500, 6000)) * amp
    def write(t0, t1, amp):
        t = t0
        while t < t1:
            d = rng.uniform(0.08, 0.32); s = stroke(d, amp * rng.uniform(0.6, 1.0)); i0 = int(t * SR)
            y[i0:i0 + len(s)] += s[:max(0, total - i0)]; t += d + rng.uniform(0.02, 0.22)
    def crumple(t0, dur, amp):                                              # 紙をまるめる: こまかいパリパリ
        n = int(dur * SR); x = np.zeros(n)
        for _ in range(int(dur * 70)):
            i = rng.integers(0, n - 800); L_ = rng.integers(60, 700)
            x[i:i + L_] += rng.standard_normal(L_) * np.exp(-np.arange(L_) / (L_ / 4)) * rng.uniform(0.3, 1)
        x = bp(x, 900, 9000) * np.sin(np.pi * np.arange(n) / n) ** 0.5; i0 = int(t0 * SR); y[i0:i0 + n] += x * amp
    bt = lambda bar, b_=0: (bar * 4 + b_) * beat
    write(bt(B0["始まり"]), bt(B0["始まり"] + 4), 0.5)                       # 始まり: 書く音
    write(bt(B0["手紙"]), bt(B0["手紙"] + 2), 0.25)                          # 手紙の頭: 書き終わり
    write(bt(B0["B"]), bt(B0["B"] + 2, 2), 0.35)                             # B: ペンを取る
    crumple(bt(B0["B"] + 4, 2), 1.6, 0.5)                                   # 「まるめて すてた」
    write(bt(B0["B"] + 6), bt(B0["B"] + 8), 0.3)                             # 2枚目を書く
    write(bt(B0["次の手紙"]), bt(B0["次の手紙"] + 2), 0.3)                    # 次の手紙
    y = y / (np.abs(y).max() + 1e-12) * 0.7
    sf.write(out, np.stack([y, np.roll(y, int(0.0004 * SR)) * 0.9], 1), SR); print("○ ペンの音:", out)
if "--pen" in sys.argv: make_pen(sys.argv[sys.argv.index("--pen") + 1])
