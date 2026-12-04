# PO 11「海図にない大陸へ」（仮）To the Uncharted Continent — インスト。Kawaii future bass。140・ニ短調 → サビはヘ長調（最後のサビは嬰ヘ長調）。160小節・約4分34秒。
# 2026-12-05 人間「アトランティス大陸の冒険が始まるような、kawaii future base の曲を作って。音源20種類ぐらい使って壮大にして。」（表に「OK」）
# 物語: 深い海の底（ソナーだけ）→ 古い石板が光る → 出航 → 嵐の渦 → 海が割れて大陸が浮かぶ → 遺跡の回廊 → 守り神が目を開く → もう一度空へ
#   → 沈んだ王国の記憶 → 冒険が始まる（半音上がる）→ 夜明けの水平線（ソナーの音が明るい和音に変わって消える）。
# この曲だけの音: 潜水艇のソナーの「ピン」（長いやまびこ）。石板が光ると、ピンが主題の3音（根音・5度・9度）になって返ってくる。
# 主題: 5度上へ跳んで、9度で止まる「呼び声」。和音は定番を避け、サビに ♭Ⅶ（E♭）、渦はベースが半音ずつ下り、守り神はベースが登る。
# 音色は約20種類（夢のシンセ・ガラスのベル・オルゴール・グロッケン・声のかけら・女声のアー・ポワン・スーパーソウ・ブラス・エレピ・ピアノ・
#   きらきらのパッド・矩形波のプラック・DX のプラック・サブベース・808・ソナー・泡・上がる音・逆回し・インパクト）。オーケストラの楽器とシンセのフルートは使わない。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("99", "atlantis", "海図にない大陸へ（仮）", "To the Uncharted Continent", 140, 4, "D", "minor", "Kawaii future bass（インスト・壮大・約20種の音）")
S.kit = "jpop"; S.flags = S.flags + " --space hall --space-wet 0.13"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.26
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
CH = ["Fmaj9", "Am7", "Bbmaj7#11", "C7sus4", "Dm9", "Ebmaj7", "Bbmaj9", "C7sus4"]
VA = ["Dm9", "Fmaj9", "Bbmaj7#11", "Cadd9"] * 2 + ["Dm9", "Am7", "Bbmaj9", "A7sus4"] * 2
VR = ["Dm9", "Bbmaj7#11", "Gm9", "A7sus4"] * 4
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("海の底", 8, "intro", ["Dm9", "Dm9", "Bbmaj7", "Bbmaj7", "Gm9", "Gm9", "A7sus4", "A7sus4"])
scene("光る石板", 8, "intro", ["Dm9", "Bbmaj7#11", "Fmaj9", "Cadd9", "Dm9", "Bbmaj7#11", "Gm9", "A7sus4"])
scene("出航", 16, "verse", VA)
scene("渦", 8, "pre", ["Dm9", "Cmaj7", "Bbmaj7", "Am7", "Abmaj7", "Gm9", "F#maj7", "C7sus4"])
scene("大陸が浮かぶ", 16, "chorus", CH * 2)
scene("遺跡の回廊", 16, "verse", VR)
scene("守り神", 8, "pre", ["Bbmaj9", "Cadd9", "Dm9", "Ebmaj7", "Fmaj9", "Gm9", "Abmaj7", "C7sus4"])
scene("大陸が浮かぶ2", 16, "chorus", CH * 2)
scene("沈んだ王国", 12, "bridge", ["Dm9", "Bbmaj7#11", "Fmaj9", "Cadd9"] * 3)
scene("冒険が始まる", 24, "chorus", [tp(c, 1) for c in CH] * 3)
scene("水平線", 8, "outro", ["Bmaj9", "C#7sus4", "D#m9", "Bmaj9", "C#7sus4", "F#maj9", "F#maj9", "F#maj9"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律 =================
SAIL = ["R:0.5 A4:0.25 D5:0.25 E5:0.5' R:0.25 F5:0.25 E5:0.5 D5:0.5 R:0.5 C5:0.25 D5:0.25",
        "A5:1.5_ R:0.25 G5:0.25 F5:0.25' E5:0.25' C5:0.5 R:1",
        "R:0.5 D5:0.25 F5:0.25 A5:0.5' R:0.25 Bb5:0.25 A5:0.5 F5:0.5 R:0.5 E5:0.5",
        "D5:2_ R:0.5 E5:0.25 G5:0.25 C6:0.5/ D6:0.5",
        "R:0.5 A5:0.25 G5:0.25 F5:0.5' R:0.25 E5:0.25 F5:0.5 A5:0.5 R:0.5 C6:0.25 D6:0.25",
        "E6:1.5_ R:0.25 D6:0.25 C6:0.25' A5:0.25' G5:0.5 R:1",
        "R:0.5 F5:0.25 A5:0.25 D6:0.5' R:0.25 E6:0.25 D6:0.5 A5:0.5 R:0.5 F5:0.5",
        "G5:2_ R:2",
        "R:0.5 D5:0.25 F5:0.25 A5:0.5' R:0.25 G5:0.25 F5:0.5 E5:0.5 R:0.5 D5:0.5",
        "E5:1.5_ R:0.25 G5:0.25 A5:0.25' C6:0.25' B5:0.5 R:1",
        "R:0.5 F5:0.25 Bb5:0.25 C6:0.5' R:0.25 D6:0.25 C6:0.5 A5:0.5 R:0.5 F5:0.5",
        "E5:2_ R:0.5 D5:0.25 E5:0.25 A5:0.5/ B5:0.5",
        "R:0.5 D5:0.25 F5:0.25 A5:0.5' R:0.25 G5:0.25 F5:0.5 E5:0.5 R:0.5 D5:0.5",
        "E5:1.5_ R:0.25 G5:0.25 A5:0.25' C6:0.25' B5:0.5 R:1",
        "R:0.5 F5:0.25 Bb5:0.25 C6:0.5' R:0.25 D6:0.25 C6:0.5 A5:0.5 R:0.5 F5:0.5",
        "B5:2_ R:2"]
RUIN = ["A4:0.25 D5:0.25 R:0.25 E5:0.25' R:0.5 F5:0.25 E5:0.25 D5:0.5 R:0.5 C5:0.25 D5:0.25 F5:0.5",
        "A5:1 R:0.5 F5:0.25 E5:0.25' D5:0.5 R:0.5 E5:1",
        "D5:0.25 G5:0.25 R:0.25 A5:0.25' R:0.5 Bb5:0.25 A5:0.25 G5:0.5 R:0.5 F5:0.25 G5:0.25 A5:0.5",
        "E5:2_ R:1 D5:0.5 E5:0.5"]
VORTEX = ["A5:1 G5:0.5 F5:0.5 E5:2", "G5:1 E5:0.5 D5:0.5 B4:2", "F5:1 D5:0.5 C5:0.5 A4:2", "E5:1 C5:0.5 B4:0.5 G4:2",
          "Eb5:1 C5:0.5 Bb4:0.5 G4:2", "D5:1 Bb4:0.5 A4:0.5 F4:2", "C#5:1 A#4:0.5 G#4:0.5 F#4:2", "C5:2! R:2"]     # 渦: 半音ずつ下へ巻きこまれる
GUARD = ["D5:4", "E5:4", "F5:4<", "G5:4", "A5:4<", "Bb5:4", "C6:4<", "C6:2! R:2"]                               # 守り神: ゆっくり登る
HOOK = ["R:0.5 F5:0.25 C6:0.75! R:0.25 G6:1.25_ F6:0.25 E6:0.25 C6:0.5",                                          # 5度上へ跳んで 9度で止まる「呼び声」
        "E6:1 R:0.25 C6:0.25 B5:0.25' A5:0.25' G5:0.5 E5:0.5 R:1",
        "R:0.5 Bb5:0.25 F6:0.75! R:0.25 E6:1.25_ D6:0.25 C6:0.25 A5:0.5",
        "D6:2_ R:0.5 C6:0.25 D6:0.25 F6:0.5/ G6:0.5",
        "R:0.5 D6:0.25 A6:0.75! R:0.25 E6:1.25_ D6:0.25 C6:0.25 A5:0.5",
        "G6:1 R:0.25 F6:0.25 D6:0.25' Bb5:0.25' G5:0.5 Bb5:0.5 R:1",
        "R:0.5 F5:0.25 Bb5:0.25 D6:0.5' F6:0.5 G6:0.5 F6:0.5 D6:0.5 C6:0.5",
        "D6:3< R:1"]
AUG = ["R:1 F5:1 C6:2", "G6:4_", "R:1 Bb5:1 F6:2", "F6:4_", "R:1 D6:1 A6:2", "G6:4", "F6:2 G6:2", "G6:4<"]        # 最後の 8 小節: 倍の長さで
KING = ["A5:2 F5:1 E5:1", "E5:3 R:1", "C6:2 A5:1 G5:1", "D5:4", "R:1 D5:1 F5:1 A5:1", "E6:3 R:1", "G5:2 A5:1 C6:1", "D6:4",
        "F5:2 E5:1 D5:1", "E5:2 D5:2", "C5:2 F5:2", "D5:4<"]

def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def put(tr, b, s, t=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t) for x in s.split()))
def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())

# ================= 音色（約20種類）=================
LEAD = S.track("主役（夢のシンセ）", "lead", patch="kfbDreamLead", volume=0.055, pan=0.0, reverb=0.25, fx=[LP(6000), DL(0.75, 0.14, 0.24)])
GBELL = S.track("ガラスのベル（石板）", "keys", patch="kfbOdinGlassybell", volume=0.05, pan=-0.15, reverb=0.45, fx=[LP(6500), DL(0.75, 0.25, 0.32)])
MBOX = S.track("オルゴール（沈んだ王国）", "keys", patch="kfbMusicBox", volume=0.04, pan=0.25, reverb=0.45, fx=[LP(6500), DL(0.75, 0.2, 0.3)])
GLK = S.track("グロッケン（きらめき）", "keys", patch="kfbGlocken", volume=0.03, pan=-0.3, reverb=0.4, fx=[LP(6500)])
CHOP = S.track("声のかけら（チョップ）", "lead", patch="kfbChopAh", volume=0.04, pan=-0.2, reverb=0.3, fx=[LP(6000), DL(0.5, 0.12, 0.2)])
AAH = [S.track(f"女声のアー{i + 1}", "pad", patch="kfbOdinFemaleAah", volume=0.022, pan=(-0.35, 0.35, 0.0)[i], reverb=0.45, fx=[LP(5500)]) for i in range(3)]
POW = [S.track(f"ふくらむ和音（ポワン）{i + 1}", "pad", patch="kfbPowanChord", volume=0.026, pan=(-0.45, 0.45, 0.0)[i], reverb=0.32, duck=0.45, fx=[LP(5500)]) for i in range(3)]
SAW = [S.track(f"広いスーパーソウ{i + 1}", "pad", patch="kfbSupersawWide", volume=0.02, pan=(-0.5, 0.5, 0.0)[i], reverb=0.34, duck=0.45, fx=[LP(5200)]) for i in range(3)]
BRASS = [S.track(f"シンセのブラス{i + 1}", "pad", patch="kfbSynthBrass", volume=0.024, pan=(-0.3, 0.3, 0.0)[i], reverb=0.3, fx=[LP(5000)]) for i in range(3)]
EP = [S.track(f"エレピの和音{i + 1}", "keys", patch="kfbGlassEp", volume=0.028, pan=(-0.25, 0.25, 0.0)[i], reverb=0.3, fx=[LP(5200)]) for i in range(3)]
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.05, pan=(-0.1, 0.0, 0.1, 0.05)[i], reverb=0.4) for i in range(4)]
SPARK = S.track("きらきらのパッド", "pad", patch="kfbSparklePad", volume=0.022, pan=0.0, reverb=0.45, fx=[LP(6000)])
PLK = S.track("矩形波のプラック（ピロピロピーン）", "lead", patch="kfbSquarePluck", volume=0.03, pan=0.3, reverb=0.25, fx=[LP(6000), DL(0.75, 0.22, 0.3)])
DXP = S.track("DX のプラック（波の刻み）", "keys", patch="kfbDxPluck", volume=0.026, pan=-0.3, reverb=0.28, fx=[LP(5500), DL(0.5, 0.15, 0.22)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.055, pan=0, duck=0.3)
B808 = S.track("808（すべるベース）", "bass", patch="kfb808Slide", volume=0.038, pan=0, duck=0.2, fx=[LP(2400)])
SONAR = S.track("ソナーの「ピン」（この曲だけの音）", "keys", patch="kfbDxCrystal", volume=0.05, pan=0.1, reverb=0.55, fx=[LP(4500), DL(1.5, 0.45, 0.55)])
BUB = S.track("泡の音", "keys", patch="kfbBoops", volume=0.022, pan=0.35, reverb=0.4, fx=[LP(5000)])
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.03, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
IMP = S.track("インパクト", "impactHit", volume=0.05, pan=0.0, reverb=0.4)
KFX = S.track("かわいい効果音（きらめき）", "guitar", patch="kawaiiFx", volume=0.028, pan=0.15, reverb=0.3, modulate=False)


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def broot(ch, lo=26): return low_root(ch, lo)
def rootpc(ch): return PCX[_re.match(r"[A-G][#b]?", ch)[0]]
def arp(b, pat="xxxxxxxxxxxxxxxx", c=82):
    v = sorted(voice(S.chords[b], c, 4)); seq = v + [v[-1] + 12] + v[::-1][:-1]
    it = iter(seq * 8); DXP.bar(b, grid(pat, lambda i: next(it)))
def piro(b):
    v = sorted(voice(S.chords[b], 79, 4)); up = v + [m + 12 for m in v]
    PLK.bar(b, "R:2 " + " ".join(f"{N(m)}:0.25" for m in up[:8]))
def chop(b):
    v = sorted(voice(S.chords[b], 77, 4)); CHOP.bar(b, f"R:2.5 {N(v[-1])}:0.25' {N(v[-2])}:0.25' {N(v[-1])}:0.5 R:0.5")
def sparkle(b):
    v = sorted(voice(S.chords[b], 88, 4)); GLK.bar(b, "R:2 " + " ".join(f"{N(m)}:0.25" for m in v + v[::-1][1:3]) + " R:0.5")
def ping(b, n=1, theme=False):                                         # ソナー: 根音の「ピン」／石板が光ると、根音・5度・9度の3音
    r = 72 + (rootpc(S.chords[b]) - 0) % 12
    if theme: SONAR.bar(b, f"{N(r)}:1 {N(r + 7)}:1 {N(r + 14)}:2")
    else: SONAR.bar(b, f"{N(r + 9 if False else r)}:4" if n == 1 else f"{N(r)}:2 {N(r)}:2")
def bubbles(b, k=0):
    import random as _r; rr = _r.Random(b * 7 + k); s = []; t = 0.0
    while t < 4 - 1e-6:
        L = rr.choice((0.25, 0.25, 0.5, 0.75))
        if t + L > 4: L = 4 - t
        s.append(f"{N(rr.choice((84, 86, 88, 91, 93, 96)))}:{L:g}'" if rr.random() < 0.45 else f"R:{L:g}"); t += L
    BUB.bar(b, " ".join(s))
def piano(b, kind):
    ch = S.chords[b]; r = broot(ch, 38); v = sorted(voice(ch, 64, 3))
    if kind == "lr":
        PIANO[0].bar(b, f"{N(r)}:1.5 {N(r + 12)}:0.5 R:0.5 {N(r + 7)}:0.5 {N(r + 12)}:1")
        [PIANO[1 + j].bar(b, f"R:0.5 {N(v[j])}:0.5' R:0.75 {N(v[j])}:0.25' R:0.5 {N(v[j])}:1.5") for j in range(3)]
    elif kind == "lh": PIANO[0].bar(b, f"{N(r)}:1.5 {N(r + 7)}:0.5 {N(r + 12)}:1 {N(r + 7)}:1")
    elif kind == "wide": PIANO[0].bar(b, f"{N(r)}:4"); [PIANO[1 + j].bar(b, f"R:{0.25 * j + 0.25:g} {N(v[j])}:{3.75 - 0.25 * j:g}") for j in range(3)]
def bass(b, kind):
    ch = S.chords[b]; r = broot(ch)
    if kind == "chorus":                                               # 大きな波: 頭で長く、裏で 808 が押す
        SUB.bar(b, f"{N(r)}:2! R:0.5 {N(r)}:1 R:0.5"); B808.bar(b, f"R:2.5 {N(r + 12)}:0.5' {N(r)}:0.5 {N(r)}:0.25/ {N(r + 7)}:0.25"); return
    if kind == "verse": SUB.bar(b, f"{N(r)}:1.5 R:0.5 {N(r)}:0.75 R:0.25 {N(r + 12)}:0.5' {N(r)}:0.5"); return
    if kind == "pre": SUB.bar(b, f"{N(r)}:1 R:0.5 {N(r)}:1 R:0.5 {N(r)}:1"); return
    SUB.bar(b, f"{N(r)}:4")


DR = {"sail": ("X.....X...X.....", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "sail2": ("X..X..X...X..X..", "....X.......X..x", "x.xxx.x.x.xxx.x."),
      "chorus": ("X.....X...X.....", "....X.......X...", "..x...x...x...x."),
      "chorus2": ("X.....X.X.X..X..", "....X..x....X...", "x.x.x.x.x.x.xxxx"),
      "vortex": ("X...X...X...X...", "....X..x....X.xx", "xxxxxxxxxxxxxxxx"),
      "march": ("X.......X.......", "....X.......X...", "x...x...x...x..."),
      "build": ("X...X...X...X...", "x.x.x.x.xxxxXXXX", NO),
      "half": ("X.........X.....", "........X.......", "x...x...x...x...")}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    elif fill == "stop": k, s, h = k[:8] + "........", s[:8] + "........", h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "海の底":                                     # ソナーと泡と、ひくいパッドだけ。後半からサブベースがうなる
        if i % 2 == 0: ping(b)
        bubbles(b); held(AAH, b, 57, "?:4") if i >= 2 else None
        if i >= 4: SUB.bar(b, f"{N(broot(ch))}:4")
        if i == 6: RIS.bar(b, "D4:8")
        if last: REV.bar(b, "R:2 C4:2")
    elif n == "光る石板":                                 # 石板が光る: ピンが主題の3音で返ってくる。ガラスのベルとオルゴールが主題の断片
        ping(b, theme=True) if i % 2 == 0 else None
        put(GBELL, b, ("R:2 D5:0.5 A5:0.5 E6:1", "R:4")[i % 2] if i < 4 else ("R:1 F5:0.5 C6:0.5 G6:2", "R:2 A5:0.5 E6:0.5 B6:1")[i % 2])
        if i >= 2: put(MBOX, b, "R:0.5 " + " ".join(f"{N(m)}:0.5" for m in sorted(voice(ch, 76, 4))) + " R:1.5")
        held(SPARK, b, 64, "?:4") if False else SPARK.bar(b, f"{N(sorted(voice(ch, 72, 3))[-1])}:4")
        held(AAH, b, 60, "?:4"); piano(b, "wide") if i >= 4 else None; SUB.bar(b, f"{N(broot(ch))}:4")
        if i >= 4: D.set(b, "X.........X.....", "........X.......", "x...x...x...x...")
        if last: RIS.bar(b, "C4:4"); REV.bar(b, "R:2 C4:2")
    elif kd == "verse":                                  # 出航・遺跡の回廊: 16分の食い込みで弾む。DX の刻みが波
        two = n == "遺跡の回廊"
        if two: put(LEAD, b, RUIN[i % 4], 12 if (i // 4) % 2 == 1 else 0)
        else: put(LEAD, b, SAIL[i] if (i >= 4 or i % 2 == 0) else soft(SAIL[i]))
        chords(EP, b, ("x..x....x.......", "x.....x...x..x..")[i % 2], 64); arp(b, "x.x.x.x.x.x.x.x." if i < 8 else "x.xxx.x.x.xxx.x.")
        piano(b, "lh" if two else "lr") if i >= 4 or two else None
        if i >= 8: held(SAW, b, 62, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<")
        if i % 4 == 3: chop(b) if i % 8 == 3 else sparkle(b)
        if i % 8 == 0: ping(b)
        if two and i % 4 == 1: bubbles(b, 1)
        bass(b, "verse"); dr(b, "sail2" if two or i >= 8 else "sail", crash=i in (0, 8), fill="roll" if i in (7, 15) else None)
    elif n == "渦":                                       # 渦: 旋律もベースも半音ずつ下へ。16分の嵐。最後の 2 拍は全員止める
        put(LEAD, b, VORTEX[i]); held(SAW, b, 62, "?:4<" if not last else "?:2 R:2"); arp(b, "xxxxxxxxxxxxxxxx" if not last else "xxxxxxxx........")
        if last: SUB.bar(b, f"{N(broot(ch))}:1! {N(broot(ch))}:1 R:2")
        else: bass(b, "pre"); held(BRASS, b, 60, "R:2 ?:2<") if i >= 4 else None
        dr(b, "build" if i >= 6 else "vortex", fill="stop" if last else None)
        if i == 2: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:3 C4:1")
    elif n == "守り神":                                   # 守り神: 低いブラスと旋律がゆっくり登る。ベースも登る
        put(LEAD, b, GUARD[i]); held(BRASS, b, 58, "?:4<" if not last else "?:2! R:2"); held(AAH, b, 62, "?:4") if not last else None
        if last: SUB.bar(b, f"{N(broot(ch))}:2! R:2")
        else: SUB.bar(b, f"{N(broot(ch))}:4"); B808.bar(b, f"R:3 {N(broot(ch) + 12)}:0.5' {N(broot(ch))}:0.5")
        dr(b, "march" if i < 6 else "build", crash=i == 0, fill="stop" if last else None)
        if i == 4: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:3 C4:1")
    elif kd == "chorus":                                 # 大陸が浮かぶ: 呼び声の主題。全部が鳴る
        t = 1 if n == "冒険が始まる" else 0; j = i % 8; big = n != "大陸が浮かぶ"; aug = n == "冒険が始まる" and i >= 16
        put(LEAD, b, (AUG if aug else HOOK)[j], t); chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66)
        held(SAW, b, 66, "?:4" if j % 4 == 0 else "R:0.5 ?:3.5<"); held(BRASS, b, 60, "?:1! R:1 ?:0.5' R:1.5") if j % 2 == 0 else None
        held(AAH, b, 64, "?:4"); piano(b, "lr")
        if big or i >= 8: arp(b, "xxxxxxxxxxxxxxxx" if big and j % 2 == 0 else "x.x.x.x.x.x.x.x.")
        if j % 2 == 1 and not aug: chop(b)
        if j in (3, 7): piro(b)
        if j == 5: sparkle(b)
        if n == "冒険が始まる" and 8 <= i < 16 and j in (0, 4): put(GLK, b, HOOK[j], t + 12)
        bass(b, "chorus"); dr(b, "chorus2" if big else "chorus", crash=j == 0, fill="roll" if j == 7 and not last else ("stop" if last and n != "冒険が始まる" else None))
        if i == 0: IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3")
        if j == 3 and not aug:                           # 4小節めの最後の拍は全員で止める（間）
            D.set(b, D.K[b][:12] + "....", D.S[b][:12] + "....", D.H[b][:12] + "....")
            held(SAW, b, 66, "?:3 R:1"); chords(POW, b, "x..x..x.x..x....", 66); r_ = broot(ch); SUB.bar(b, f"{N(r_)}:2! R:0.5 {N(r_)}:0.5 R:1"); B808.bar(b, "R:4")
        if last and n != "冒険が始まる": REV.bar(b, "R:3 C4:1")
    elif n == "沈んだ王国":                               # 沈んだ王国: ピアノの左手と右手、オルゴール。ソナーが戻る
        put(PIANO[3], b, soft(KING[i])); piano(b, "lh")
        if i % 4 == 2: put(MBOX, b, "R:2 " + " ".join(f"{N(m)}:0.5" for m in sorted(voice(ch, 84, 3))) + " R:0.5")
        if i % 4 == 0: ping(b)
        if i >= 4: held(AAH, b, 60, "?:4")
        if i >= 8: SUB.bar(b, f"{N(broot(ch))}:4"); dr(b, "half", fill="roll" if last else None)
        if i == 8: RIS.bar(b, "D4:16")
        if last: D.set(b, D.K[b][:8] + "........", D.S[b][:8] + "....XxXX", NO); REV.bar(b, "R:2 C4:2")
    elif n == "水平線":                                   # 水平線: ソナーのピンが明るい和音（嬰ヘ長調）に変わって消える
        if i < 5:
            held(SAW, b, 66, "?:4"); held(AAH, b, 64, "?:4"); piano(b, "wide"); SUB.bar(b, f"{N(broot(ch))}:4")
            put(LEAD, b, ("R:1 C#6:1 G#6:2", "F#6:4_", "R:1 F#6:1 C#7:2", "D#7:4_", "C#7:2 D#7:2")[i]); dr(b, "half", crash=i == 0)
        else:
            v = sorted(voice(ch, 72, 3)); SONAR.bar(b, f"{N(v[0])}:1 {N(v[1])}:1 {N(v[2])}:2" if i == 5 else ("R:4" if i == 7 else f"{N(v[2] + 12)}:4"))
            held(AAH, b, 64, "?:4" if i < 7 else "?:2 R:2"); piano(b, "wide") if i == 5 else None; SUB.bar(b, f"{N(broot(ch))}:4") if i < 7 else None
            if i == 6: sparkle(b)

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass・140・ニ短調 → サビはヘ長調（最後のサビは嬰ヘ長調）。アトランティス大陸の冒険が始まる。深い海の底のソナーの「ピン」だけで始まり、"
          "石板が光ると主題の3音になって返る。渦はベースが半音ずつ下り、守り神はゆっくり登る。サビは5度上へ跳んで9度で止まる呼び声。約20種類の音。"
          "最後はソナーが明るい和音に変わって水平線に消える。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"海の底": 1.5, "光る石板": 1.0, "出航": 0.0, "渦": 0.5, "大陸が浮かぶ": 1.8, "遺跡の回廊": 0.4, "守り神": 0.8,
                                          "大陸が浮かぶ2": 2.1, "沈んだ王国": 1.0, "冒険が始まる": 2.5, "水平線": 1.6},
     swing=0.0, feel="tight", human=0.25, kick=0.9)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
