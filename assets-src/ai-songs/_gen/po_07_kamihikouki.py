# PO 07「紙ひこうきは放課後へ」（仮）Paper Planes After School — インスト。Kawaii future bass。136・ホ長調（最後のサビはヘ長調）。138小節・約4分4秒。
# 2026-12-04 人間「次 kawaii future base でブルーアーカイブみたいな音楽を作って」（曲を決める表に「OK」）
# 参考にしたのは「青空の学園」の明るさと手ざわりだけ（グロッケンの高いきらめき・エレピとピアノの和音・スチールドラム風の音・ノコギリ波のリード）。
# 旋律・コード進行・決めの音は写さない。ゲームの曲とは言われていないので 8bit のチップ音は使わない。
# 物語: 教室の扉の向こう（こもった音）→ 扉が開く → 廊下を走る → 屋上で空が開ける → 紙ひこうき → 街へ寄り道 → 夕焼け → もう一度空へ → 余韻。
# この曲だけの音: 紙ひこうき（下から上へ滑って飛んでいく音）。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("99", "kamihikouki", "紙ひこうきは放課後へ（仮）", "Paper Planes After School", 136, 4, "E", "major", "Kawaii future bass（インスト・青空の学園の明るさ）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(c) if k == 0 else NAMES[(PCX[c] + n) % 12] for k, c in enumerate(ch.split("/")))
HK = ["Amaj9", "B7sus4", "G#m7", "C#m9", "F#m9", "Gmaj7#11", "Amaj9", "B7sus4"]     # サビ（♭Ⅶ の G が「空が開ける」明るさ）
VA = ["Emaj9", "G#m7", "Amaj9", "Cmaj7#11", "Emaj9", "G#m7", "F#m9", "B7sus4"]      # A（♭Ⅵ の C で廊下の角を曲がる）
GO = ["F#m9", "G#m7", "Amaj9", "B7sus4", "C#m9", "Dmaj9", "Amaj9", "B7sus4"]
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("扉", 8, "intro", HK)
scene("廊下", 16, "verse", VA * 2)
scene("追いつく", 8, "pre", GO)
scene("屋上", 16, "chorus", HK * 2)
scene("紙ひこうき", 8, "solo", ["Amaj9", "Emaj9", "Cmaj7#11", "B7sus4"] * 2)
scene("寄り道", 16, "verse", VA * 2)
scene("夕方の気配", 8, "pre", GO)
scene("もう一度", 16, "chorus", HK * 2)
scene("夕焼け", 12, "bridge", ["C#m9", "Amaj9", "F#m9", "Gmaj7#11"] * 3)
scene("最後の空", 24, "chorus", [tp(c, 1) for c in HK] * 3)
scene("余韻", 6, "outro", ["Bbmaj9", "C7sus4", "Bbmaj9", "C7sus4", "Fmaj9", "Fmaj9"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律 =================
HOOK = ["R:0.5 E5:0.25 F#5:0.25 G#5:0.5' B5:0.25 C#6:0.75! R:0.5 B5:0.25 G#5:0.25 B5:0.5",
        "C#6:1.5_ R:0.25 E5:0.25 E6:0.5!/ C#6:0.5 B5:0.5 R:0.5",                                   # オクターブで跳んで滑り落ちる（9度で止まる）
        "R:0.25 G#5:0.25 B5:0.5' C#6:0.25 D#6:0.5 R:0.25 B5:0.5 G#5:0.25 F#5:0.25 R:0.5 D#5:0.5",
        "D#5:2_ R:0.5 G#5:0.25/ B5:0.25 C#6:0.5' R:0.5",
        "R:0.5 E5:0.25 F#5:0.25 A5:0.5' C#6:0.25 E6:0.75! R:0.5 C#6:0.25 A5:0.25 C#6:0.5",
        "C#6:1.5_ R:0.25 D5:0.25 D6:0.5!/ B5:0.5 F#5:0.5 R:0.5",                                   # #11 でふわっと浮く
        "R:0.25 B5:0.25 C#6:0.25 E6:0.25' R:0.25 F#6:0.5! E6:0.25 C#6:0.5 B5:0.5 R:0.25 G#5:0.25 A5:0.5",
        "C#6:3< R:1"]
AUG = ["R:1 E5:0.5 F#5:0.5 G#5:1 B5:1", "C#6:3! R:1", "C#6:2_ E5:0.5 E6:1/ C#6:0.5", "B5:4",       # 最後の8小節: サビの旋律を倍の長さで
       "R:1 E5:0.5 F#5:0.5 A5:1 C#6:1", "E6:3! R:1", "F#6:2! E6:1 C#6:1", "C#6:4<"]
VERSE = ["R:0.5 B4:0.25 E5:0.25 R:0.25 F#5:0.25 G#5:0.5' R:1 D#5:0.25 E5:0.25 F#5:0.5",
         "G#5:0.75 F#5:0.25 D#5:0.5 R:0.5 B4:0.25 D#5:0.25 F#5:0.5' R:1",
         "R:0.5 C#5:0.25 E5:0.25 R:0.25 G#5:0.25 B5:0.5' R:0.5 A5:0.25 G#5:0.25 E5:0.5 R:0.5",
         "F#5:1.5_ R:0.5 E5:0.25 G5:0.25 B5:0.5/ A5:0.5 R:0.5",
         "B4:0.25 E5:0.25 R:0.25 F#5:0.25 G#5:0.5' R:0.5 B5:0.5' R:0.5 G#5:0.25 F#5:0.25 E5:0.5",
         "D#5:0.75 B4:0.25 R:0.5 F#5:0.25 G#5:0.25 B5:0.5 A#5:0.5' R:1",
         "R:0.25 A5:0.25 G#5:0.25 F#5:0.25 R:0.5 C#5:0.25 E5:0.25 G#5:0.5' R:0.5 F#5:0.5 E5:0.5",
         "C#5:2_ R:2"]
GOM = ["R:0.5 C#5:0.5 E5:0.5 F#5:0.5 G#5:1 A5:0.5 G#5:0.5", "F#5:1.5 R:0.5 D#5:0.5 F#5:0.5 B5:1",
       "R:0.5 E5:0.5 G#5:0.5 A5:0.5 B5:1 C#6:0.5 B5:0.5", "A5:1.5 R:0.5 F#5:0.5 A5:0.5 C#6:1",
       "R:0.5 G#5:0.25 B5:0.25 C#6:0.5' D#6:0.5 E6:1 D#6:0.5 C#6:0.5", "E6:2_ R:0.5 D6:0.25 E6:0.25 F#6:1",
       "R:0.5 E6:0.25 C#6:0.25 B5:0.25 A5:0.25 G#5:0.25 E5:0.25 C#6:1 B5:1", "C#6:2< R:2"]
SUNSET = ["G#5:2 E5:1 R:1", "C#6:3 R:1", "A5:1.5 G#5:0.5 F#5:2", "C#6:2 R:2",
          "R:1 E5:0.5 G#5:0.5 B5:2", "B5:1 C#6:1 E5:2", "R:2 A5:0.5 G#5:0.5 E5:1", "F#5:4",
          "G#5:1 B5:1 D#6:2", "E6:2 C#6:2", "A5:2 B5:1 C#6:1", "C#6:4<"]
CALL = "E6:0.25 R:0.25 B6:0.25 G#6:0.25 R:0.5 F#6:0.25 E6:0.25 R:0.5 C#7:0.5' R:1"            # グロッケンの呼びかけ


def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s, t=0, o=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t + 12 * o) for x in s.split()))
def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())


# ================= 音色 =================
LEAD = S.track("主役（明るいノコギリ波のシンセ）", "lead", patch="kfbOdinEdmLead", volume=0.06, pan=0.0, reverb=0.2, fx=[LP(5800), DL(0.75, 0.12, 0.22)])
GLK = S.track("グロッケン（呼びかけ・きらめき）", "keys", patch="kfbGlocken", volume=0.04, pan=-0.25, reverb=0.35, fx=[LP(6500), DL(0.75, 0.2, 0.3)])
GLKD = S.track("グロッケン（扉の向こう）", "keys", patch="kfbGlocken", volume=0.035, pan=-0.25, reverb=0.4, fx=[LP(1100)])
EP = [S.track(f"エレピの和音{i + 1}", "keys", patch="kfbGlassEp", volume=0.032, pan=(-0.25, 0.25, 0.0)[i], reverb=0.25, fx=[LP(6000)]) for i in range(3)]
EPD = [S.track(f"エレピの和音（扉の向こう）{i + 1}", "keys", patch="kfbGlassEp", volume=0.052, pan=(-0.2, 0.2, 0.0)[i], reverb=0.4, fx=[LP(700)]) for i in range(3)]
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.05, pan=(-0.1, 0.0, 0.1, 0.05)[i], reverb=0.3) for i in range(4)]
SAW = [S.track(f"ふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.022, pan=(-0.45, 0.45, 0.0)[i], reverb=0.3, duck=0.45, fx=[LP(5500)]) for i in range(3)]
STEEL = S.track("南国の打楽器（スチールドラム風）", "keys", patch="surgeTropics", volume=0.035, pan=0.3, reverb=0.25, fx=[LP(6000)])
CHOP = S.track("声のかけら（チョップ）", "lead", patch="kfbChopAh", volume=0.04, pan=-0.15, reverb=0.28, fx=[LP(6200), DL(0.5, 0.12, 0.2)])
PLK = S.track("矩形波のプラック（連打）", "lead", patch="kfbSquarePluck", volume=0.036, pan=0.3, reverb=0.22, fx=[LP(6000), DL(0.75, 0.2, 0.28)])
PLANE = S.track("紙ひこうき（滑って飛んでいく音）", "lead", patch="kfbBendSaw", volume=0.04, pan=0.35, reverb=0.4, fx=[LP(5000), DL(0.75, 0.3, 0.35)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.06, pan=0, duck=0.3)
FMB = S.track("FMベース（歌うベース）", "bass", patch="kfbFmBass", volume=0.045, pan=0, duck=0.2, fx=[LP(2600)])
SUBD = S.track("サブベース（扉の向こう）", "bass", patch="kfbSub", volume=0.06, pan=0, fx=[LP(300)])
IMP = S.track("インパクト", "impactHit", volume=0.05, pan=0.0, reverb=0.35)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.03, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
KFX = S.track("かわいい効果音（きらめき）", "guitar", patch="kawaiiFx", volume=0.03, pan=0.15, reverb=0.3, modulate=False)


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def broot(ch, lo=28): return low_root(ch.split("/")[0], lo)
def arp(b, pat="xxxxxxxxxxxxxxxx", c=82):
    v = sorted(voice(S.chords[b], c, 4)); seq = v + [v[-1] + 12] + v[::-1][:-1]
    it = iter(seq * 8); PLK.bar(b, grid(pat, lambda i: next(it)))
def sparkle(b, hi=88):
    v = sorted(voice(S.chords[b], hi, 4)); GLK.bar(b, "R:2 " + " ".join(f"{N(m)}:0.25" for m in v + v[::-1][1:3]) + " R:0.5")
def chop(b, t=0):
    v = sorted(voice(S.chords[b], 79, 4)); CHOP.bar(b, f"R:2.5 {N(v[-1])}:0.25' {N(v[-2])}:0.25' {N(v[-1])}:0.5 R:0.5")
def steel(b, kind):
    v = sorted(voice(S.chords[b], 76, 3))
    if kind == "off": STEEL.bar(b, f"R:0.5 {N(v[2])}:0.25' R:0.75 {N(v[1])}:0.25' R:0.25 {N(v[2])}:0.25' R:0.75 {N(v[0])}:0.25' R:0.25 {N(v[2])}:0.5")
    else: STEEL.bar(b, f"R:1.5 {N(v[2])}:0.25' {N(v[1])}:0.25' R:1.5 {N(v[0])}:0.25' {N(v[2])}:0.25'")
def piano(b, kind):
    ch = S.chords[b]; r = broot(ch, 36); v = sorted(voice(ch, 64, 3))
    if kind == "sparse": PIANO[0].bar(b, f"{N(r)}:2 {N(r + 7)}:1 {N(r + 12)}:1"); [PIANO[1 + j].bar(b, f"R:1 {N(v[j])}:1.5 R:1.5") for j in range(3)]
    elif kind == "lh": PIANO[0].bar(b, f"{N(r)}:1.5 {N(r + 7)}:0.5 {N(r + 12)}:1 {N(r + 7)}:1")
    elif kind == "drive": PIANO[0].bar(b, f"{N(r)}:0.75 {N(r + 12)}:0.75 {N(r)}:0.5 R:0.5 {N(r + 7)}:0.75 {N(r + 12)}:0.75"); [PIANO[1 + j].bar(b, f"R:0.5 {N(v[j])}:0.25' R:0.75 {N(v[j])}:0.25' R:0.75 {N(v[j])}:0.5 R:0.5 {N(v[j])}:0.25' R:0.25") for j in range(3)]
def bass(b, kind):
    ch = S.chords[b]; r = broot(ch)
    if kind == "hold": SUB.bar(b, f"{N(r)}:4"); return
    if kind == "chorus":                                              # ドン・ドンと前に出る（休符で弾む）
        SUB.bar(b, f"{N(r)}:0.75! R:0.25 {N(r)}:0.5 R:1 {N(r)}:0.5 R:0.5 {N(r)}:0.5")
        FMB.bar(b, f"R:0.5 {N(r + 12)}:0.25' R:0.25 {N(r + 12)}:0.25' {N(r + 14)}:0.25' R:0.5 {N(r + 7)}:0.5 R:0.5 {N(r + 12)}:0.25' R:0.25 {N(r + 19)}:0.25' R:0.25"); return
    if kind == "verse":
        SUB.bar(b, f"{N(r)}:1.5 R:0.5 {N(r)}:1 R:1")
        FMB.bar(b, f"R:2 {N(r + 12)}:0.25' R:0.75 {N(r + 7)}:0.25' {N(r + 12)}:0.25' R:0.5"); return
    if kind == "sing":                                                # 寄り道: ベースが歌う（根音 → 5度 → 9度へ上がる）
        SUB.bar(b, f"{N(r)}:2 R:0.5 {N(r)}:1.5")
        FMB.bar(b, f"{N(r + 12)}:0.75 {N(r + 7)}:0.25 R:0.5 {N(r + 12)}:0.5 {N(r + 14)}:0.5/ {N(r + 19)}:0.75 R:0.25 {N(r + 14)}:0.5"); return
    if kind == "pre":
        SUB.bar(b, f"{N(r)}:1 {N(r)}:1 {N(r)}:1 {N(r)}:1")
        FMB.bar(b, f"{N(r + 12)}:0.5' R:0.5 {N(r + 12)}:0.5' R:0.5 {N(r + 12)}:0.5' R:0.5 {N(r + 19)}:0.5' {N(r + 24)}:0.5'"); return
    if kind == "half": SUB.bar(b, f"{N(r)}:3 R:1"); return


DR = {"verse": ("X..X....X.X.....", "....X.......X..x", "x.xxx.xxx.xxx.xx"),
      "verse2": ("X.....X...X..X..", "....X.......X...", "xxxxxxxxxxxxxxxx"),
      "chorus": ("X...X...X...X...", "....X.......X...", "..x...x...x...x."),
      "chorus2": ("X...X...X..XX...", "....X..x....X..x", "x.x.x.x.x.x.x.x."),
      "pre": ("X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "build": ("X...X...X...X...", "x.x.x.x.xxxxXXXX", NO),
      "half": ("X.........X.....", "........X.......", "x...x...x...x..."),
      "plane": ("X.......X..X....", "....X.......X...", "..x...x...x...x.")}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    elif fill == "flam": s = s[:12] + "XxXx"; h = h[:12] + "...."
    elif fill == "stop": k, s, h = k[:8] + "........", s[:8] + "........", h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "扉":                                         # 扉の向こう（こもった音）→ 扉が開く → フックの後半
        if i < 4:
            chords(EPD, b, ("x.....x.........", "x.....x...x.....")[i % 2], 64)
            if i >= 1: SUBD.bar(b, f"{N(broot(ch))}:1 R:1 {N(broot(ch))}:1 R:1")
            if i in (0, 2): GLKD.bar(b, CALL)
            if i == 3: REV.bar(b, "R:2 C4:2"); D.set(b, NO, "............xxxX", NO)
        else:
            put(LEAD, b, HOOK[i]); chords(EP, b, "x..x..x.x..x.x..", 66); held(SAW, b, 66, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<")
            bass(b, "chorus"); dr(b, "chorus", crash=i == 4, fill="stop" if last else None); piano(b, "lh")
            if i == 4: IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3"); GLK.bar(b, CALL)
            if i == 6: GLK.bar(b, CALL)
            if i % 2 == 1: chop(b)
            if last: PLANE.bar(b, "R:2.5 E5:0.25/ B6:1.25")
    elif n in ("廊下", "寄り道"):                         # A: 跳ねる旋律。休符多め。寄り道はベースが歌い、リードは間引く
        two = n == "寄り道"
        if not two or i % 2 == 0 or i >= 12: put(LEAD, b, VERSE[i % 8] if not (two and i < 8) else soft(VERSE[i % 8]))
        elif two: GLK.bar(b, CALL) if i % 4 == 1 else None
        chords(EP, b, ("x..x....x.......", "x.....x...x..x..")[i % 2], 64)
        piano(b, "sparse" if not two else "lh"); steel(b, "off" if two else "on")
        bass(b, "sing" if two else "verse"); dr(b, "verse2" if two else "verse", crash=i in (0, 8), fill="roll" if i in (7, 15) else ("flam" if i == 11 else None))
        if i >= 8 and not two: held(SAW, b, 62, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<")
        if i % 4 == 3 and not two: sparkle(b)
        if two and i % 8 == 0: PLANE.bar(b, "R:3 E5:0.25/ G#6:0.75")
    elif n in ("追いつく", "夕方の気配"):                 # B: 駆け上がって 9 度で止める
        put(LEAD, b, GOM[i]); chords(EP, b, "x.x.x.x.x.x.x.x." if not last else "x.x.x.x.........", 66); held(SAW, b, 64, "?:4<" if i % 2 == 0 else ("?:2 R:2" if last else "?:4"))
        if last: SUB.bar(b, f"{N(broot(ch))}:1! {N(broot(ch))}:1 R:2"); PIANO[0].bar(b, f"{N(broot(ch, 36))}:2! R:2")
        else: bass(b, "pre" if i >= 4 else "verse"); piano(b, "drive" if i >= 4 else "lh")
        dr(b, "build" if i >= 6 else "pre", fill="stop" if last else None)
        if i == 4: RIS.bar(b, "D4:16")
        if i in (1, 3): sparkle(b)
        if last: REV.bar(b, "R:3 C4:1")
    elif n in ("屋上", "もう一度", "最後の空"):           # サビ: 空が開ける
        t = 1 if n == "最後の空" else 0; j = i % 8; aug = n == "最後の空" and i >= 16
        put(LEAD, b, (AUG if aug else HOOK)[j], t); held(SAW, b, 66, "?:4" if j % 4 == 0 else "R:0.5 ?:3.5<")
        chords(EP, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66); piano(b, "drive")
        if n != "屋上" or i >= 8: arp(b, pat="xxxxxxxxxxxxxxxx" if (n != "屋上" and j % 2 == 0) else "x.x.x.x.x.x.x.x.")
        if j % 2 == 1 and not aug: chop(b)
        if j in (3, 7): sparkle(b, 90)
        if n == "最後の空" and 8 <= i < 16 and j in (0, 4): put(GLK, b, HOOK[j], t, 1)
        steel(b, "off")
        bass(b, "chorus"); dr(b, "chorus2" if n != "屋上" else "chorus", crash=j == 0, fill=("stop" if (n == "もう一度" and i == 15) else "roll") if j == 7 else None)
        if i == 0: IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3")
        if j == 3 and n != "最後の空":                     # 4小節めの最後の拍は全員で止める（間）
            D.set(b, D.K[b][:12] + "....", D.S[b][:12] + "....", D.H[b][:12] + "....")
            held(SAW, b, 66, "?:3 R:1"); chords(EP, b, "x..x..x.x..x....", 66); r_ = broot(ch)
            SUB.bar(b, f"{N(r_)}:0.75! R:0.25 {N(r_)}:0.5 R:1 {N(r_)}:0.5 R:1"); FMB.bar(b, f"R:0.5 {N(r_ + 12)}:0.25' R:0.25 {N(r_ + 12)}:0.25' {N(r_ + 14)}:0.25' R:0.5 {N(r_ + 7)}:0.5 R:1.5")
            PIANO[0].bar(b, f"{N(broot(ch, 36))}:0.75 {N(broot(ch, 36) + 12)}:0.75 {N(broot(ch, 36))}:0.5 R:2"); STEEL.bar(b, "R:4")
            if n != "屋上" or i >= 8: arp(b, pat="x.x.x.x.x.x.....")
        if j == 1 and i < 8: PLANE.bar(b, "R:3 E5:0.25/ B6:0.75")
    elif n == "紙ひこうき":                               # 間奏: リードは休み。紙ひこうきが飛ぶ。グロッケンとプラックだけで空を描く
        PLANE.bar(b, "E5:0.25/ B6:1.75_ R:2" if i % 2 == 0 else "R:2 B5:0.25/ E7:1.75")
        GLK.bar(b, CALL) if i % 2 == 0 else sparkle(b, 90)
        arp(b, pat="x.x.x.x.xxx.x.x." if i < 4 else "xxxxxxxxxxxxxxxx")
        chords(EP, b, "x.......x.......", 64); held(SAW, b, 64, "?:4" if i >= 4 else "R:4")
        bass(b, "half" if i < 4 else "verse"); dr(b, "plane" if i < 6 else "pre", crash=i in (0, 4), fill="roll" if last else None)
        if last: RIS.bar(b, "C4:4")
    elif n == "夕焼け":                                   # 夕焼け: ピアノの左手と右手だけ → 後半からパッドとハーフのドラム
        put(PIANO[3], b, SUNSET[i]); piano(b, "lh")
        held(SAW, b, 62, "?:4")
        SUB.bar(b, f"{N(broot(ch))}:4")
        if i >= 8: dr(b, "half", fill="roll" if last else None); chords(EP, b, "x.......x.......", 62)
        if i == 8: RIS.bar(b, "D4:16")
        if i in (3, 7): GLK.bar(b, CALL)
        if last: D.set(b, D.K[b][:8] + "........", D.S[b][:8] + "........", NO)   # 最後の 2 拍は止めて、半音上のサビへ
    elif n == "余韻":                                     # 余韻: 呼びかけ → 全員でひと打ち → グロッケンの余韻
        if i < 4:
            chords(EP, b, "x..x....x.......", 64); piano(b, "sparse"); bass(b, "verse"); dr(b, "verse", crash=i == 0)
            GLK.bar(b, " ".join(tok(x, 1) for x in CALL.split())) if i % 2 == 0 else None
            put(LEAD, b, VERSE[i], 1, 0) if i % 2 == 1 else None
            if i == 3: REV.bar(b, "R:2 C4:2"); D.set(b, D.K[b][:8] + "........", D.S[b][:8] + "....XxXX", NO)
        elif i == 4:
            held(SAW, b, 66, "?:1! R:3"); chords(EP, b, "X...............", 66); put(LEAD, b, "G6:1! R:3"); SUB.bar(b, f"{N(broot(ch))}:1! R:3")
            PIANO[0].bar(b, f"{N(broot(ch, 36))}:4"); D.set(b, "X...............", "X...............", NO); D.cym(b, "C2:4"); IMP.bar(b, "C2:4")
            GLK.bar(b, "R:1.5 F6:0.25 R:0.25 C7:0.25 A6:0.25 R:0.5 G6:0.25 F6:0.25 R:0.5")
        else:
            GLK.bar(b, "D7:1' R:3")

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass・136・ホ長調（最後のサビはヘ長調）。教室の扉の向こうのこもった音から始まり、扉が開くと空が開ける。"
          "紙ひこうきが滑って飛んでいく音がこの曲だけの音。夕焼けはピアノの左手と右手だけ。全員のひと打ちとグロッケンの余韻で終わる。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"扉": 1.0, "廊下": 0.0, "追いつく": 0.3, "屋上": 1.3, "紙ひこうき": 0.4, "寄り道": 0.1, "夕方の気配": 0.5, "もう一度": 1.6, "夕焼け": 0.9, "最後の空": 2.1, "余韻": 1.0}, swing=0.0, feel="tight", human=0.25, kick=0.9)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
