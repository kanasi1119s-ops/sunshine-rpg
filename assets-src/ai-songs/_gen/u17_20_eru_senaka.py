#!/usr/bin/env python3
# U17-20「背中の地図」（仮）— える姉さんの曲 4（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-20）
# 人間「（夜明けの窓口のあと）うん、同じ曲調で姉さんの曲を別で作ってください」→（歌詞と曲を決める表）→「良い」
#   見せたあと作る前に気づいた「っ」: A1「おとなに なった」→「おとなに なれた」・サビ1「すきだった」→「すきでした」（人間に伝える）
# 物語: 語り手は「妹分」。小さいころから、ふり向かない姉さんのうしろ姿を追って歩き方を覚えた。ある雨の夜、青信号でも動かない姉さんの肩がふるえていた。
#   はじめて見た泣き顔に、昔もらったかさを差し出す。姉さんは「おいつかれたね」と笑い、前だけ見ていたのは、うしろの足音があたたかく聞こえたからだと話す。
# 曲調: 旭さんの曲1の芯（16分で大きく跳ぶ右手のシンセ・左手の和音・ソウの鍵盤・エレクトロのドラム）。ただし音は曲1の写しではなく、新しい和音と新しいベースで書きなおす。
# 136・嬰ヘ短調・144小節（約4分14秒）。形の骨組みはくじ（tools/vt3/form_dice.py 種47 --skeleton）から、長い所を物語に合わせて短くした。
# 始まり＝ドラムだけ（姉さんの足音）→フックで全員。終わり＝ラスサビの途中で、全員がぷつっと止まる。
# 旋律の芯（くじ）: 休みから入って、高い音を1つだけ強く鳴らす。崩し: 6度以上跳び上がってのばす／3回目だけ答えを変える／芯をさかさまにして戻す
# この曲だけのもの: 雨の場面の「雨だれ」（高い所でまばらに鳴るプラック）と、調の外の G（bII）の和音を「肩がふるえていた」と「泣き顔」にだけ使う。
# 声: キュート（1曲通して1種類）。調声: サビの頭を強く・跳ぶ所でしゃくる・のばす音にビブラート・静けさは弱く
# 使い方: python3 assets-src/ai-songs/_gen/u17_20_eru_senaka.py 出力.json
import sys, json, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

BPM = 136; BEATS = 4
random.seed(1220)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)

# ---------- 場面 ----------
SC = [("始まり", 4, "intro"), ("フック1", 8, "interlude"), ("静けさ1", 12, "bridge"), ("A1", 10, "verse"), ("フック2", 8, "interlude"),
      ("サビ1", 8, "chorus"), ("雨", 10, "verse"), ("にせの立ち上げ", 8, "pre"), ("泣き顔", 4, "bridge"), ("ソロ", 8, "solo"),
      ("A2", 16, "verse"), ("A3", 8, "verse"), ("静けさ2", 10, "bridge"), ("語り", 6, "pre"), ("半サビ", 12, "chorus"), ("ラスサビ", 12, "chorus")]
B0 = {}; _b = 0
for n_, L_, k_ in SC: B0[n_] = _b; _b += L_
TOTAL = _b; assert TOTAL == 144

# ---------- 和音 ----------
PC = {"F#m9": (6, [0, 3, 7, 10, 14]), "F#m7": (6, [0, 3, 7, 10]), "F#m/E": (4, [2, 5, 9]), "Dmaj7": (2, [0, 4, 7, 11]), "C#sus4": (1, [0, 5, 7]),
      "C#7": (1, [0, 4, 7, 10]), "C#7sus4": (1, [0, 5, 7, 10]), "Bm7": (11, [0, 3, 7, 10]), "Bm9": (11, [0, 3, 7, 10, 14]), "C#m7": (1, [0, 3, 7, 10]),
      "E": (4, [0, 4, 7]), "E6": (4, [0, 4, 7, 9]), "A": (9, [0, 4, 7]), "Aadd9": (9, [0, 4, 7, 14]), "G": (7, [0, 4, 7]), "Gmaj7": (7, [0, 4, 7, 11]), "E/G#": (8, [8, 11, 15])}
# F#m/E と E/G# は「ベースの音」を root に置き、ほかは和音の音（root からの半音）
def tones(c):
    r, iv = PC[c]
    if c == "F#m/E": return [6, 9, 1, 4]                # F# A C# ＋ベースの E
    if c == "E/G#": return [4, 8, 11]
    return [(r + i) % 12 for i in iv]
def broot(c): return PC[c][0]
P_A = ["F#m9", "F#m/E", "Dmaj7", "C#sus4"]
P_C = ["Bm7", "C#m7", "Dmaj7", "E"]
P_Q = ["F#m9", "Dmaj7", "Bm9", "C#7sus4"]
CH = {}
def setch(name, seq):
    for i in range(dict((n, l) for n, l, _ in SC)[name]): CH[B0[name] + i] = seq[i % len(seq)]
setch("始まり", ["F#m9"]); setch("フック1", P_A); setch("静けさ1", P_Q); setch("A1", P_A); setch("フック2", P_A); setch("サビ1", P_C)
setch("雨", ["Dmaj7", "Bm7", "Dmaj7", "Bm7", "F#m9", "F#m/E", "Dmaj7", "G", "G", "C#7"])
setch("にせの立ち上げ", P_C[:4] + ["Bm7", "C#m7", "Dmaj7", "C#7"]); setch("泣き顔", ["Dmaj7", "Bm9", "G", "C#7sus4"])
setch("ソロ", P_A); setch("A2", P_A); setch("A3", P_A); setch("静けさ2", P_Q[:4] + P_Q[:4] + ["Dmaj7", "C#7sus4"])
setch("語り", ["F#m7", "E", "Dmaj7", "E", "F#m7", "C#7"]); setch("半サビ", P_C * 2 + ["Bm7", "C#m7", "Dmaj7", "A"]); setch("ラスサビ", P_C)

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

# ================= 伴奏 =================
R = random.Random(47)
# 始まり: ドラムだけ（姉さんの足音）。キック4つ→ハット→スネア→フィル
b = B0["始まり"]
for q in range(4): hit("kick", b * 4 + q, "x")
for q in range(4): hit("kick", (b + 1) * 4 + q, "x"); hit("hihat", (b + 1) * 4 + q + 0.5, "x")
dr_drive(b + 2, ghost=False, kick_push=False); dr_drive(b + 3); fill(b + 3, 3)
add("fx", [((b + 2) * 4, 8 - 0.0, 60)], vel=70)                                      # 上がる音
# フック1: 全員。右手の16分・左手・ベース・リードのフック・ソウの刻み
HOOK = ["R.5 C#5/.25 E5/.25 F#5/.5 A5/.5 R.25 C#6/.75 B5/.5 A5/.5 G#5/.5 F#5/.5 E5/1 C#5/.5 E5/.5 F#5/1",
        "R.5 F#5/.25 D5/.25 C#5/.5 A4/.5 R.25 F#4/.75 G#4/.5 A4/.5 B4/.5 C#5/.5 E5/1 F#5/2",
        "R.5 C#5/.25 E5/.25 F#5/.5 A5/.5 R.25 C#6/.75 B5/.5 A5/.5 G#5/.5 F#5/.5 E5/1 C#5/.5 E5/.5 F#5/1",
        "R.5 C#5/.25 E5/.25 F#5/.5 A5/.5 R.25 E6/.75 C#6/.5 B5/.5 G#5/1 E5/.5 C#5/2.5"]
def lead_line(spec, t0, role="lead", vel=92, tr=0):
    t = t0; out = []
    for x in spec.split():
        if x.startswith("R"): t += float(x[1:]); continue
        p, d = x.split("/"); d = float(d)
        acc = d >= 0.75 and N(p) >= 81
        out.append((t, d * 0.92, N(p) + tr, min(118, vel + (14 if acc else 0) + int(random.gauss(0, 4))), "'" if d <= 0.25 else ("<" if d >= 2 else "")))
        t += d
    assert abs(t - t0 - 8) < 1e-6, (spec, t - t0)
    addv(role, out)
def hook_block(name, order=(0, 1, 2, 3), role="lead", vel=92):
    b = B0[name]
    for i, h in enumerate(order): lead_line(HOOK[h], (b + 2 * i) * 4, role, vel)
    for i in range(8):
        rh16(b + i, dens=0.8, rng=R, vel=-4); lh(b + i); bass_drive(b + i, nxt=CH.get(b + i + 1)); dr_drive(b + i)
        if i % 2 == 1: keys_stab(b + i, vel=70, offs=(0.5, 1.5, 2.5, 3.5))
    crash(b); crash(b + 4)
hook_block("フック1")
fill(B0["フック1"] + 7, 2)
# 静けさ1: 小さいころの記憶。ソウの鍵盤ののばしと左手の5度。半分すぎから右手がまばらに、ベースは最後の4小節だけ
b = B0["静けさ1"]
crash(b)                                                                          # フックの終わりをクラッシュの余韻でつなぐ（急に消さない）
for i in range(12):
    keys_pad(b + i, vel=64 + i, mark="<" if i % 2 == 0 else "")
    lh5(b + i, vel=58 + i // 2)
    rh16(b + i, dens=max(0.24, 0.5 - i * 0.06) if i < 6 else 0.3, lo=73, hi=93, vel=-22, rng=R, role="syn_bg", two=0)   # 右手は少しずつ減らして残す
    if i >= 8: bass_long(b + i, vel=58 + i)
    if i >= 8: dr_quiet(b + i, kick=(i % 2 == 0))
add("fx", [((b + 11) * 4 + 2, 2, 67)], vel=60)                                       # 次へのかすかな逆シンバル（F4）
# A1: 大人になっても人ごみで追う。左手＋ベース＋ドラム（クラッシュなし）。右手は歌の下で小さく
b = B0["A1"]
for i in range(10):
    lh(b + i, vel=-6); bass_drive(b + i, vel=-10, nxt=CH.get(b + i + 1)); dr_drive(b + i, ghost=(i > 3))
    if i >= 4: rh16(b + i, dens=0.5, lo=66, hi=88, vel=-22, rng=R, role="syn_bg", two=0.1)
fill(b + 9, 1)
# フック2: 答えから始める（芯をさかさまに）
hook_block("フック2", order=(1, 0, 1, 3))
fill(B0["フック2"] + 7, 3)
add("fx", [(B0["サビ1"] * 4 - 4 * 60 / BPM * BPM / 60, 4, 60)], vel=80)
# サビ1: 4・5・6・7と上がる和音。ソウの鍵盤ののばし＋裏の刻み、右手は歌の下、ベースは前のめり
def chorus_bed(name, bars, half=False, heavy=False, cut=None):
    b = B0[name]
    for i in range(bars):
        bb = b + i
        if cut is not None and i > cut: break
        keys_pad(bb, vel=64 + (i % 4) * 3, mark="<" if i % 2 == 0 else "", oct_=12 if heavy else 0)
        rh16(bb, dens=0.7 if not half else 0.45, lo=68, hi=93, vel=-14, rng=R, role="syn_bg", two=0.15)
        lh(bb, vel=-4)
        if half: bass_half(bb); dr_half(bb)
        else:
            bass_drive(bb, nxt=CH.get(bb + 1)); dr_drive(bb, hat16=heavy)
            keys_stab(bb, vel=72, offs=(0.5, 1.5, 2.75, 3.5) if i % 2 == 0 else (0.75, 2.5, 3.5))
        if heavy:
            kn = bass_root(CH[bb])
            for q in range(4): addv("hkick", [(bb * 4 + q, 0.9, kn, 110 if q == 0 else 98, "")]); hit("kick", bb * 4 + q, "X" if q == 0 else "x")
    crash(b); add("fx", [(b * 4, 3, 64)], vel=96)
chorus_bed("サビ1", 8)
fill(B0["サビ1"] + 7, 4)
# 雨: 楽器を減らす。ソウの鍵盤ののばし・ベースののばし・ハットだけ・雨だれ。G の和音は「肩がふるえていた」だけ
b = B0["雨"]; RR = random.Random(5)
for i in range(10):
    keys_pad(b + i, vel=54, mark="<" if i in (0, 7) else ""); bass_long(b + i, vel=62 if CH[b + i] != "G" else 70)
    for q in (0.5, 1.5, 2.5, 3.5): hit("hihat", (b + i) * 4 + q, "x")
    if i in (0, 4, 8): hit("kick", (b + i) * 4, "x")
    t = 0.0
    while t < 4:                                                                       # 雨だれ: まばらな高い音（嬰ヘ短調の5音）
        t += RR.choice([0.75, 1.0, 1.25, 1.5, 0.5])
        if t < 4: addv("rain", [((b + i) * 4 + t, 0.2, RR.choice([85, 88, 90, 92, 93, 97, 100]), RR.randint(38, 58), "'")])
add("fx", [((b + 7) * 4, 3, 62)], vel=60)                                           # G に入る所で、かすかに下がる音
# にせの立ち上げ: かけよる足。右手が戻り、スネアがだんだん細かく → 最後の小節で全員が止まって、下がる音だけ
b = B0["にせの立ち上げ"]
for i in range(7):
    rh16(b + i, dens=0.3 + i * 0.08, lo=66, hi=92, vel=-20 + i * 3, rng=R, role="syn_bg", two=0.1); lh(b + i, vel=-10 + i * 2)
    keys_pad(b + i, vel=56 + i * 3, mark="<")
    addv("bass", [((b + i) * 4 + o, 0.45, bass_root(CH[b + i]), 70 + i * 4, "'") for o in (0, 1, 2, 3)])
    for q in range(4): hit("kick", (b + i) * 4 + q, "X" if q == 0 else "x")
    sub = 1 if i < 2 else 0.5 if i < 4 else 0.25
    s = 0.0
    while s < 4 - 1e-6: hit("snare", (b + i) * 4 + s, "X" if abs(s % 1) < 1e-6 else "x"); s += sub
add("fx", [((b + 3) * 4, 15.5, 60)], vel=84)                                         # 上がる音（7小節目のおわりまで）
keys_pad(b + 7, vel=62, mark=""); lh5(b + 7, vel=54); crash(b + 7)                    # 止まった小節も鍵盤ののばしとクラッシュの余韻を残す
add("fx", [((b + 7) * 4, 4, 62)], vel=70)                                           # 止まった所で下がる音
# 泣き顔: ソウの鍵盤と左手の5度だけ（G＝調の外）
b = B0["泣き顔"]
for i in range(4):
    keys_pad(b + i, vel=64, mark="<" if i == 0 else ""); lh5(b + i, vel=56)
    rh16(b + i, dens=0.2, lo=78, hi=93, vel=-26, rng=R, role="syn_bg", two=0)
# ソロ: キーボードの弾き方のリード（右手の和音の頭に旋律）。2小節ずつ問いと答え
SOLO = ["R.5 F#5/.25 A5/.25 C#6/.5 B5/.25 A5/.25 F#5/.5 E5/.5 C#5/1 E5/.25 F#5/.25 A5/.5 B5/.5 C#6/.5 B5/.5 A5/1.5",
        "G#5/.5 A5/.25 G#5/.25 F#5/.5 E5/.5 C#5/.5 E5/.5 F#5/1 R.5 C#5/.25 D5/.25 E5/.5 F#5/.5 G#5/2",
        "R.25 A5/.25 C#6/.5 A5/.25 F#5/.25 C#6/.5 E6/1 C#6/.5 B5/.5 A5/.5 B5/.5 C#6/.5 B5/.5 A5/.5 F#5/.5 E5/1",
        "F#5/.5 E5/.25 C#5/.25 B4/.5 C#5/.5 E5/.5 F#5/.5 A5/.5 C#6/.5 B5/.75 A5/.25 G#5/.5 E5/.5 C#5/2"]
b = B0["ソロ"]
for i, s_ in enumerate(SOLO): lead_line(s_, (b + 2 * i) * 4, "lead", 96)
for i in range(8):
    rh16(b + i, dens=0.75, rng=R, vel=-8, role="syn_bg"); lh(b + i); bass_drive(b + i, nxt=CH.get(b + i + 1)); dr_drive(b + i)
    keys_stab(b + i, vel=70, offs=(0, 1.5, 2.5) if i % 2 == 0 else (0.5, 2, 3.5))
crash(b); fill(b + 7, 1)
# A2（倍の速さ）: かさを差し出す。ドラムが倍で走る。左手・ベース・ソウの刻み。後半は右手も
b = B0["A2"]
for i in range(16):
    dr_double(b + i); lh(b + i, vel=-4); bass_drive(b + i, vel=-4, nxt=CH.get(b + i + 1))
    if i % 2 == 1: keys_stab(b + i, vel=66, offs=(0.5, 1.5, 2.5, 3.5))
    if i >= 8: rh16(b + i, dens=0.55, lo=68, hi=90, vel=-18, rng=R, role="syn_bg", two=0.1)
crash(b); crash(b + 8); fill(b + 15, 4)
# A3: 背たけが並んだ。ふつうの速さに戻し、ハットは8分、右手はまばら
b = B0["A3"]
for i in range(8):
    dr_drive(b + i, ghost=False); lh(b + i, vel=-8); bass_drive(b + i, vel=-12, nxt=CH.get(b + i + 1))
    rh16(b + i, dens=0.35, lo=70, hi=90, vel=-22, rng=R, role="syn_bg", two=0)
fill(b + 7, 2)
# 静けさ2: 姉さんの言葉。音の種類を減らしていく（ベース→左手→鍵盤だけ）
b = B0["静けさ2"]
for i in range(10):
    keys_pad(b + i, vel=68 - (i // 4) * 2, mark="<" if i % 2 == 0 else "")
    if i < 6: lh5(b + i, vel=58 - i)
    if i < 3: bass_long(b + i, vel=58 - i * 3)
    if 4 <= i < 9: rh16(b + i, dens=0.22, lo=76, hi=93, vel=-30, rng=R, role="syn_bg", two=0)
add("fx", [((b + 9) * 4, 4, 60)], vel=70)
# 語り: ブレイクビートで早口。ベースは短く刻む、鍵盤なし
b = B0["語り"]
for i in range(6):
    dr_break(b + i); bass_rap(b + i); lh(b + i, vel=-12, rhythm=(0, 1.5, 3))
crash(b); fill(b + 5, 3)
add("fx", [(B0["半サビ"] * 4 - 4, 4, 67)], vel=74)
# 半サビ: 半分の速さ。並んで歩く
chorus_bed("半サビ", 12, half=True)
for i in (3, 7): fill(B0["半サビ"] + i, 4 if i == 3 else 1)
crash(B0["半サビ"] + 8); fill(B0["半サビ"] + 11, 3)
add("fx", [(B0["ラスサビ"] * 4 - 4, 4, 60)], vel=86)
# ラスサビ: いちばん強い。音程のあるキック。フックをきらめく音で歌のすき間に。最後の小節の2拍目で全員ぷつっと止まる
chorus_bed("ラスサビ", 11, heavy=True)
b = B0["ラスサビ"]; crash(b + 4); crash(b + 8)
lead_line(HOOK[0], (b + 2) * 4, "sparkle", 70); lead_line(HOOK[2], (b + 6) * 4, "sparkle", 74)
bl = b + 11
rh16(bl, dens=0.9, rng=R, vel=-6, role="syn_bg", end=8); lh(bl, rhythm=(0, 0.75, 1.5)); keys_stab(bl, vel=86, offs=(0, 1))
addv("bass", [(bl * 4, 0.5, bass_root(CH[bl]), 104, ""), (bl * 4 + 0.75, 0.5, bass_root(CH[bl]), 84, "'"), (bl * 4 + 1.5, 0.45, bass_root(CH[bl]) + 12, 96, "'")])
for o in (0, 1, 1.5): hit("kick", bl * 4 + o, "X")
hit("snare", bl * 4 + 1, "X"); hit("crash", bl * 4, "X")
for k in range(0, 8): hit("hihat", bl * 4 + k * 0.25, "x")
addv("hkick", [(bl * 4, 0.9, bass_root(CH[bl]), 110, ""), (bl * 4 + 1, 0.9, bass_root(CH[bl]), 100, "")])

# ================= 歌 =================
def L(pairs, beats=8):
    out = []
    for x in pairs.split():
        if x.startswith("R"): out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (pairs, sum(d for *_, d in out))
    return out
def M(kanas, pattern, beats=8):                       # 同じ旋律の型に言葉をのせる（x が言葉の場所）
    ks = kanas.split(); out = []; i = 0
    for x in pattern.split():
        if x.startswith("R"): out.append(x)
        else: _, p, d = x.split("/"); out.append(f"{ks[i]}/{p}/{d}"); i += 1
    assert i == len(ks), (kanas, i, len(ks))
    return L(" ".join(out), beats)
Q1 = [L("R1 な/C#4/.5 き/C#4/.5 む/E4/.5 し/F#4/.5 の/F#4/1 わ/E4/.5 た/F#4/.5 し/A4/.5 の/G#4/.5 ま/F#4/.5 え/E4/.5 で/C#4/1"),
      L("R.5 ふ/C#4/.5 り/E4/.5 む/F#4/.5 か/A4/.5 な/C#5/1 い/B4/.5 か/A4/.5 た/G#4/.5 が/F#4/.5 ゆ/E4/.5 れ/E4/.5 た/F#4/1.5"),
      L("R1 こ/C#4/.5 ろ/C#4/.5 ん/E4/.5 で/F#4/.5 も/E4/1 て/B3/.5 を/C#4/.5 ひ/D5/1 か/C#5/.5 な/B4/.5 い/A4/.5 で/G#4/.5"),
      L("R.5 ま/A4/.5 つ/G#4/.5 だ/F#4/.5 け/E4/.5 の/C#4/1 R.5 う/C#4/.5 し/E4/.5 ろ/F#4/.5 す/F#4/.5 が/E4/.5 た/F#4/1.5"),
      L("R1 そ/F#4/.5 の/F#4/.5 か/A4/.5 げ/G#4/.5 を/F#4/1 ふ/E4/.5 む/F#4/.5 よ/A4/.5 う/B4/.5 に/C#5/2"),
      L("R.5 わ/C#5/.25 た/C#5/.25 し/B4/.5 わ/A4/.5 あ/G#4/.5 る/A4/.25 き/B4/.25 か/A4/.5 た/G#4/.5 を/F#4/.5 お/E4/.5 ぼ/F#4/.5 え/G#4/.5 た/F#4/2")]
A1 = [L("お/C#4/.25 と/C#4/.25 な/C#4/.25 に/C#4/.25 R.25 な/A4/.75 れ/G#4/.5 た/F#4/.5 R1 い/E4/.5 ま/F#4/.5 で/E4/.5 も/C#4/1.5 R1"),
      L("ひ/C#4/.25 と/C#4/.25 ご/C#4/.25 み/C#4/.25 の/B4/.5 R.5 な/A4/.5 か/G#4/.5 で/F#4/1 さ/E4/.5 が/F#4/.5 す/A4/.5 の/G#4/.5 わ/F#4/1.5 R.5"),
      L("R.5 か/E4/.25 ぜ/E4/.25 を/E4/.25 き/E4/.25 る/C#5/.5 よ/B4/.5 う/A4/.5 な/G#4/1 あ/F#4/.5 し/G#4/.5 ど/A4/.5 り/B4/1.5 R1"),
      L("ほ/D4/.5 そ/D4/.5 い/D4/.5 R.5 か/B4/.5 か/A4/.5 と/G#4/.5 の/F#4/.5 お/E4/.5 と/F#4/.5 が/E4/1 R2"),
      L("ま/C#4/.25 ち/C#4/.25 の/C#4/.5 ざ/C#4/.5 わ/A4/.5 め/G#4/.5 き/F#4/.5 を/E4/1 わ/F#4/.5 け/G#4/.5 て/A4/.5 ゆ/G#4/.5 く/F#4/2")]
CH1 = [L("お/F#5/1 い/E5/.5 か/D5/.5 け/C#5/.5 て/B4/1 R.5 お/E5/1 い/D5/.5 か/C#5/.5 け/B4/.5 て/A4/1 R.5"),
       L("と/C#5/.5 ど/C#5/.5 か/E5/.5 な/D5/.5 い/C#5/.5 R.25 きょ/B4/.25 り/A4/.5 が/B4/.5 す/C#5/.5 き/D5/.5 で/C#5/.5 し/B4/.5 た/A4/2"),
       L("あ/F#5/.5 な/E5/.5 た/D5/.5 が/C#5/.5 ひ/D5/.5 い/C#5/.5 た/B4/1 み/A4/.5 え/B4/.5 な/C#5/.5 い/D5/.5 せ/E5/1 ん/E5/1"),
       L("そ/E5/.5 れ/D5/.5 を/C#5/.5 R.5 た/B4/.5 ど/C#5/.5 れ/D5/.5 ば/C#5/.5 ま/B4/.5 よ/A4/.5 わ/G#4/.5 な/A4/.5 い/F#4/2")]
RAIN = [L("R1 あ/A4/.5 る/A4/.5 よ/G#4/.5 る/F#4/.5 あ/E4/.5 め/F#4/.25 の/E4/.25 こ/C#4/.5 う/E4/.5 さ/F#4/.5 て/A4/.5 ん/G#4/.5 で/F#4/1.5"),
        L("R1 し/A4/.5 ん/A4/.5 ご/B4/.5 う/C#5/.5 が/B4/1 あ/A4/.5 お/G#4/.5 に/F#4/.5 か/E4/.25 わ/F#4/.25 る/G#4/.5 の/A4/.5 に/B4/1"),
        L("R1 う/B4/.5 ご/B4/.5 か/A4/.5 な/G#4/.5 い/F#4/1 R1 ひ/E4/.5 と/F#4/.5 が/G#4/1 い/A4/1 た/G#4/3 R1", 12),
        L("R1 か/G4/.5 た/G4/.5 が/B4/1 ふ/D5/1 る/C#5/.5 え/B4/.5 て/A4/1 R1 い/G4/1 た/F#4/3 R1", 12)]
FAKE = [L("か/C#5/.25 け/C#5/.25 よ/C#5/.5 る/B4/.5 R.5 あ/A4/.5 し/B4/.5 が/C#5/1 は/D5/.5 や/D5/.5 く/E5/.5 な/D5/.5 る/C#5/2"),
        L("な/E5/.5 の/E5/.5 に/E5/1 R.5 な/D5/.5 ま/C#5/.5 え/B4/.5 が/A4/.5 よ/B4/.5 べ/C#5/.5 な/B4/.5 く/A4/.5 て/G#4/1.5")]
CRY = [L("R1 つ/F#5/.5 よ/E5/.5 い/D5/1 ひ/C#5/.5 と/B4/.5 の/A4/1 な/C#5/.5 き/B4/.5 が/A4/.5 お/G#4/.5 わ/F#4/1 "
         "R.5 こ/A4/.5 ん/A4/.5 な/G#4/.5 に/F#4/1 し/E4/.5 ず/F#4/.5 か/G#4/.5 な/A4/.5 ん/G#4/.5 だ/F#4/.5 ね/F#4/2", 16)]
PA = "x/C#4/.25 x/C#4/.25 x/C#4/.5 x/F#4/.5 x/A4/.5 R.5 x/G#4/.5 x/F#4/.5 x/E4/.5 x/F#4/.5 x/G#4/.5 x/A4/.5 x/B4/1 R1.5"
PB = "x/E4/.25 x/E4/.25 x/E4/.5 x/A4/.5 x/C#5/.5 R.5 x/B4/.5 x/A4/.5 x/G#4/.5 x/A4/.5 x/G#4/.5 x/F#4/.5 x/E4/1 R1.5"
PC3 = "x/C#4/.25 x/C#4/.25 x/C#4/.25 x/C#4/.25 x/B4/.5 x/A4/.5 R.5 x/G#4/.5 x/A4/.5 x/B4/.5 x/C#5/.5 x/B4/.5 x/A4/.5 x/G#4/2.5"
PD = "x/E4/.25 x/E4/.25 x/E4/.25 x/E4/.25 x/D5/.5 x/C#5/.5 R.5 x/B4/.5 x/C#5/.5 x/D5/.5 x/E5/.5 x/D5/.5 x/C#5/.5 x/C#5/2.5"
A2 = [M("か さ を さ し だ す わ た し の て", PA), M("あ な た が い つ か く れ た か さ", PB),
      M("ぬ れ て も い い よ と わ ら う か ら", PC3), M("こ ん ど わ わ た し が ぬ れ る か ら", PD),
      L("な/B4/.25 に/B4/.25 も/B4/.5 き/A4/.5 R.5 か/B4/.25 な/B4/.25 い/B4/.5 な/A4/.5 に/G#4/.5 も/A4/.5 い/B4/.5 わ/C#5/.5 な/B4/.5 い/A4/2"),
      L("あ/C#5/.25 な/C#5/.25 た/C#5/.5 が/B4/.5 そ/A4/.5 う/G#4/.5 し/A4/.25 て/B4/.25 く/C#5/.5 れ/B4/.5 た/A4/.5 よ/G#4/.5 う/F#4/.5 に/G#4/2.5"),
      L("と/F#4/.5 な/F#4/.5 り/F#4/.5 に/A4/.5 R.5 た/D5/1 つ/C#5/.5 そ/B4/.5 れ/A4/.5 だ/B4/.5 け/C#5/.5 で/E5/2"),
      L("あ/E5/.5 め/D5/.5 の/C#5/.5 R.5 お/B4/.5 と/A4/.5 が/G#4/.5 す/A4/.5 こ/F#4/.5 し/G#4/.5 か/A4/.5 わ/G#4/.5 る/F#4/1 R1")]
A3 = [L("い/C#4/1 つ/E4/.5 の/E4/.5 ま/F#4/.5 に/A4/.5 か/G#4/1 せ/F#4/.5 た/E4/.5 け/F#4/.5 が/G#4/.5 な/A4/.5 ら/G#4/.5 ん/F#4/.5 で/E4/1 み/E4/.5 "
        "あ/F#4/.5 げ/A4/.5 て/B4/1 い/A4/.5 た/G#4/.5 か/F#4/.5 お/E4/.5 が/F#4/.5 す/G#4/.5 ぐ/A4/.5 そ/B4/.5 こ/C#5/1 R.5 お/E4/.5 "
        "な/F#4/.5 じ/G#4/.5 た/A4/.5 か/A4/.5 さ/G#4/.5 の/F#4/.5 め/E4/.5 に/F#4/.5 う/G#4/.5 つ/A4/.5 る/B4/1.5 R.5 に/C#5/1 "
        "じ/B4/.5 ん/A4/.5 だ/B4/.5 し/C#5/.5 ん/B4/.5 ご/A4/.5 う/G#4/.5 の/F#4/.5 み/G#4/.5 ど/A4/.5 り/F#4/3", 33)]
Q2 = [L("R1 お/E5/1 い/D5/.5 つ/C#5/.5 か/B4/.5 れ/A4/.5 た/B4/.5 ね/A4/1.5 と/G#4/.5 R.5 あ/A4/.5 な/B4/.5 た/C#5/.5 が/B4/.5 わ/A4/.5 ら/G#4/.5 う/F#4/2", 12),
      L("R.5 な/D5/.5 み/C#5/.5 だ/B4/.5 の/A4/1 あ/B4/.5 と/A4/.5 を/G#4/.5 か/A4/.5 く/B4/.5 さ/A4/.5 ず/G#4/.5 に/F#4/1.5"),
      L("R1 ま/C#5/.5 え/C#5/.5 だ/B4/.5 け/A4/.5 R.5 み/A4/.5 て/G#4/.5 い/A4/.5 た/B4/.5 の/C#5/.5 わ/D5/.5 ね/C#5/1.5"),
      L("う/B4/.5 し/A4/.5 ろ/G#4/.5 の/F#4/.5 あ/A4/.5 し/A4/.5 お/G#4/.25 と/F#4/.25 が/E4/.5 R.5 あ/F#4/.5 た/G#4/.5 た/A4/.5 か/B4/.5 く/C#5/1 R.5 "
        "き/D5/.5 こ/C#5/.5 え/B4/.5 た/A4/.5 か/G#4/.5 ら/F#4/1.5", 12)]
RAP = [L("し/A4/.25 ら/A4/.25 ず/A4/.25 に/G#4/.25 い/A4/.5 た/G#4/.25 よ/F#4/.75 R.5 ふ/C#5/.25 り/C#5/.25 む/B4/.25 か/A4/.25 な/B4/.5 い/A4/.5 R.5 わ/G#4/.5 け/F#4/1 R1"),
       L("わ/A4/.25 た/A4/.25 し/A4/.25 の/G#4/.25 ま/A4/.5 え/G#4/.25 で/F#4/.75 R.5 つ/C#5/.25 よ/C#5/.25 く/B4/.5 い/A4/.5 た/B4/.5 R.5 わ/C#5/.5 け/A4/1 R1"),
       L("そ/E4/.25 れ/E4/.25 な/F#4/.25 ら/G#4/.25 こ/A4/.5 れ/B4/.25 か/C#5/.25 ら/C#5/1 R1 わ/D5/.5 け/C#5/.5 あ/B4/.5 お/A4/.5 う/A4/2")]
HALF = [L("R.5 お/C#4/.5 い/E4/.5 か/F#4/.5 け/A4/.5 た/F#5/1.5 ひ/E5/.5 び/D5/.5 を/C#5/.5 ほ/B4/.5 ど/C#5/.5 い/B4/.5 て/A4/1"),
        L("きょ/C#5/.5 う/B4/.5 か/A4/.5 ら/B4/.5 わ/C#5/1 な/E5/.5 ら/D5/.5 ん/C#5/.5 で/B4/.5 あ/A4/.5 る/G#4/.5 こ/A4/.5 う/A4/1.5"),
        L("あ/C#4/.5 な/E4/.5 た/F#4/.5 が/A4/.5 ひ/F#5/1 い/E5/.5 た/D5/.5 み/C#5/.5 え/D5/.5 な/C#5/.5 い/B4/.5 せ/A4/.5 ん/B4/.5 の/C#5/1"),
        L("と/C#5/.5 な/B4/.5 り/A4/.5 に/B4/.5 わ/C#5/1 た/E5/.5 し/D5/.5 の/C#5/.5 せ/B4/.5 ん/A4/.5 を/G#4/.5 ひ/A4/.5 く/A4/1.5"),
        L("ふ/C#4/.5 た/E4/.5 つ/F#4/.5 の/A4/.5 せ/F#5/1 ん/E5/.5 が/D5/.5 か/C#5/.5 さ/D5/.5 な/E5/.5 る/D5/.5 と/C#5/.5 こ/B4/.5 ろ/C#5/1"),
        L("そ/C#5/.5 こ/B4/.5 を/A4/.5 ふ/B4/.5 た/C#5/1 り/E5/.5 の/F#5/.5 か/E5/.5 え/D5/.5 り/C#5/.5 み/B4/.5 ち/C#5/.5 に/A4/1.5")]
LAST = [CH1[0],
        L("と/C#5/.5 ど/C#5/.5 い/E5/.5 た/D5/.5 R.5 きょ/B4/.5 り/A4/.5 が/B4/.5 い/C#5/1 と/D5/.5 し/E5/.5 く/F#5/1 て/E5/1 R4", 12),
        L("ぬ/F#5/1 れ/E5/.5 た/D5/.5 R.5 み/C#5/.5 ち/B4/.5 に/A4/.5 な/B4/.5 ら/C#5/.5 ぶ/D5/1 あ/C#5/.5 し/B4/.5 あ/A4/.5 と/B4/2.5 R2", 12),
        L("ど/C#5/.5 こ/C#5/.5 ま/E5/.5 で/F#5/.5 も/E5/1 R1 つ/D5/.5 づ/C#5/.5 け/B4/.5 て/C#5/1.5 R1 ゆ/A4/1 こ/B4/1 う/C#5/1.5", 11.5)]
VOC = []
SCL = [6, 8, 9, 11, 1, 2, 4]
def place(name, lines, beat_offset=0.0):
    t = B0[name] * BEATS + beat_offset
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((t, k, N(p), d))
            t += d
    return t
place("静けさ1", Q1); place("A1", A1); place("サビ1", CH1); place("雨", RAIN)
place("にせの立ち上げ", FAKE, 8.0); place("泣き顔", CRY); place("A2", A2); place("A3", A3, -1.0); place("静けさ2", Q2)
place("語り", RAP); place("半サビ", HALF); place("ラスサビ", LAST)
VOC.sort()
for i in range(len(VOC) - 1): assert VOC[i][0] + VOC[i][3] <= VOC[i + 1][0] + 1e-6, ("歌が重なる", VOC[i], VOC[i + 1])
END_BEAT = (TOTAL - 1) * 4 + 2                                                     # ぷつっと止まる所（最後の小節の3拍目のあたま）
assert VOC[-1][0] + VOC[-1][3] <= END_BEAT + 1e-6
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
        "rain": ("雨だれ", "kfbPulsePluck", "lead", 0.05, [{"type": "pingpong", "beats": 0.5, "mix": 0.3, "feedback": 0.4}] + SP),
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
js = dict(title="背中の地図（歌：重音テト・仮）", description="仮: える姉さんの曲 4（名前は歌詞に入れない）。うしろ姿を追ってきた妹分が、雨の夜にとなりに並ぶ歌。旭さんの曲1の曲調（16分で跳ぶ右手）で、和音・ベース・旋律は新しく書いた。",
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
teto_voice(path, "cute")
def tune(x):
    mk = ""; k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
    if x["scene"] in ("静けさ1", "静けさ2", "泣き顔", "雨"): mk += "?"            # 記憶・雨・泣き顔・姉さんの言葉は弱く
    elif k == "chorus" and x["head"]: mk += "!"                                     # サビの句の頭は強く
    if up and x["midi"] >= x["prev"] + 5 and x["scene"] not in ("語り",): mk += "/"   # 4度以上跳ぶ所でしゃくる
    if L_ >= 1.0 and x["scene"] not in ("A1", "A2", "A3", "語り"): mk += "~"        # のばす音にビブラート（Aメロと語りはまっすぐ）
    return mk
remark(path, S, tune)
vocal_polish(path, S, {"verse": 8, "pre": 14, "chorus": 24, "bridge": 10, "intro": 0, "interlude": 0, "solo": 0, "outro": 0},
             scoop=0.35, slash=0.7, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
dyn = []
base = {"verse": -0.06, "pre": 0.02, "chorus": 0.12, "bridge": -0.2}
for n_, b0, l_, k_ in S.scenes:
    if k_ not in base: continue
    for q in range(0, l_, 2):
        st = (b0 + q) * BEATS; bs = base[k_] + (0.06 if n_ == "ラスサビ" else 0) + (-0.06 if n_ == "雨" else 0) + (0.05 if n_ == "A2" else 0)
        dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
js = json.load(open(path)); js["vocals"][0]["dynamics"] = dyn; js["vocals"][0]["debreath"] = 0.5; json.dump(js, open(path, "w"), ensure_ascii=False)
sing_ends(path, S, human=0.5)
