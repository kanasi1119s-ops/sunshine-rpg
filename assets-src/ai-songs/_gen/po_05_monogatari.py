# PO 05「今から始まる物語」（仮）A Story Starts Now — インスト。キュートコア × Kawaii future bass × ポップ。170・変ニ長調（最後のサビはニ長調）。176小節・約4分8秒。
# 2026-12-04 人間「（録音 289e6352-_____7.m4a）これで曲を作って。キュートコア、kawaii future base、ポップ。コンセプト、今からは始まる物語」（表を見せたあと「とりあえず作って」）
# 録音の決まり（docs/sound/composer-preferences.md）: 録音を音に起こした音はそのまま写さず、形だけを取って、聞きやすくまとまった旋律に作り直す。
# 録音から取った形（口笛・約4分・ド♯6 のまわり）: ①ド♯のまわりで半音ずつゆれる ②高く「ピッ」と跳ねてから、階段で一気に下りてド♯に着地する ③ド♯を長くのばす。
#   → 変ニ長調（ド♯＝レ♭を主音）にして、①＝主音と導音のゆれ（レ♭・ド・レ♭）、②＝6度上へ跳ねて16分で駆け下りる、③＝主音をのばす、の3つで旋律を組んだ。
# 物語: 今から始まる物語。表紙をめくる → 1ページめ → 出発 → 寄り道 → 2ページめ → 白いページ → 最後のサビ → 「続く」。
# 始まり方: ページをめくる音 → 1音の呼び込み → 全員でフック（ソドムのリンゴの「爆発」とはちがう）。終わり方: 解決しない和音でぷつっと切る（続く）。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("99", "monogatari", "今から始まる物語（仮）", "A Story Starts Now", 170, 4, "Db", "major", "キュートコア × Kawaii future bass × ポップ（インスト・人間の録音から）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(c) if k == 0 else NAMES[(PCX[c] + n) % 12] for k, c in enumerate(ch.split("/")))
HK = ["Dbmaj9", "Ebm9", "Amaj7", "Ab7sus4"] * 2                                         # フック（♭Ⅵ の A が「ページをめくった先」の明るさ）
VA = ["Dbmaj9", "Bbm9", "Gbmaj9", "Ab7sus4"]
GO = ["Gbmaj9", "Ab7sus4", "Fm7", "Bbm9", "Gbmaj9", "Ab7sus4", "Ebm9", "Ab7sus4"]
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("表紙", 8, "intro", HK)
scene("1ページめ", 16, "verse", VA * 4)
scene("出発", 8, "pre", GO)
scene("サビ", 16, "chorus", HK * 2)
scene("寄り道", 16, "bridge", ["Bbm9", "Gbmaj9", "Ebm9", "Ab7sus4"] * 4)
scene("2ページめ", 16, "verse", VA * 4)
scene("出発2", 8, "pre", GO)
scene("サビ2", 16, "chorus", HK * 2)
scene("間奏", 16, "solo", ["Dbmaj9", "Amaj7", "Bbm9", "Ab7sus4"] * 4)
scene("白いページ", 16, "bridge", ["Gbmaj9", "Fm7", "Ebm9", "Dbmaj9"] * 4)
scene("最後のサビ", 32, "chorus", [tp(c, 1) for c in HK] * 4)
scene("続く", 8, "outro", [tp(c, 1) for c in VA] + ["Dmaj9", "Bm9", "Gmaj9", "A7sus4"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（録音の形から作り直した）=================
HOOK = ["Db5:0.25 C5:0.25 Db5:0.5! R:0.25 Db5:0.25 C5:0.25 Db5:0.25 Eb5:0.5 F5:0.5 Ab4:1",           # ① ゆれ
        "R:0.5 Bb5:0.25! Ab5:0.25 Gb5:0.25 F5:0.25 Eb5:0.25 Db5:0.25 Bb4:2_",                          # ② ピッと跳ねて駆け下りる
        "C#5:0.25 D5:0.25 C#5:0.5! R:0.25 E5:0.25 G#5:0.25 B5:0.25 C#6:2_",                           # ① を ♭Ⅵ の上で
        "R:0.5 Eb6:0.25! Db6:0.25 Bb5:0.25 Ab5:0.25 Gb5:0.25 Eb5:0.25 Db5:2_",                        # ②
        "Db5:0.25 C5:0.25 Db5:0.5! R:0.25 F5:0.25 Ab5:0.25 C6:0.25 Db6:2<",
        "R:0.5 Bb5:0.25! Ab5:0.25 Gb5:0.25 F5:0.25 Eb5:0.25 F5:0.25 Gb5:2_",
        "E5:0.25 D#5:0.25 E5:0.5! R:0.25 G#5:0.25 B5:0.25 E6:0.25 C#6:2_",
        "Db6:4<"]                                                                                        # ③ 主音をのばす
PAGE = ["R:0.5 Ab4:0.25 Db5:0.25 C5:0.25 Db5:0.75 R:0.5 Eb5:0.25 F5:0.25 Eb5:0.5 Db5:0.5", "C5:1.5 Bb4:0.5 R:1 Db5:0.25 F5:0.25 Ab5:0.5",
        "Gb5:0.25 F5:0.25 Gb5:0.5' R:0.5 Bb5:0.25 Ab5:0.25 F5:1.5 R:0.5", "Eb5:1 Db5:0.5 Eb5:0.5 R:1 F5:0.25 Gb5:0.25 Ab5:0.5",
        "R:0.5 Ab4:0.25 Db5:0.25 C5:0.25 Db5:0.75 R:0.5 Eb5:0.25 F5:0.25 Eb5:0.5 Db5:0.5", "C5:1.5 Db5:0.5 R:1 F5:0.25 Ab5:0.25 C6:0.5",
        "Gb5:0.25 F5:0.25 Gb5:0.5' R:0.5 Db6:0.25 Bb5:0.25 Ab5:1.5 R:0.5", "Ab5:2 R:2"]
PAGE2 = ["Db5:0.25 C5:0.25 Db5:0.25 R:0.25 Ab4:0.5 Db5:0.5 Eb5:0.25 F5:0.25 R:0.5 Ab5:0.5 F5:0.5", "Eb5:0.75 Db5:0.25 C5:0.5 Bb4:0.5 R:0.5 C5:0.25 Db5:0.25 F5:1",
         "Gb5:0.25 F5:0.25 Gb5:0.25 R:0.25 Db5:0.5 Gb5:0.5 Ab5:0.25 Bb5:0.25 R:0.5 Db6:0.5 Bb5:0.5", "Ab5:0.75 Gb5:0.25 Eb5:0.5 Db5:0.5 R:0.5 Eb5:0.25 F5:0.25 Ab5:1",
         "Db5:0.25 C5:0.25 Db5:0.25 R:0.25 Ab4:0.5 Db5:0.5 Eb5:0.25 F5:0.25 R:0.5 Ab5:0.5 F5:0.5", "Eb5:0.75 Db5:0.25 C5:0.5 Bb4:0.5 R:0.5 C5:0.25 Db5:0.25 F5:1",
         "Gb5:0.25 F5:0.25 Gb5:0.25 R:0.25 Db5:0.5 Gb5:0.5 Ab5:0.25 Bb5:0.25 R:0.5 Db6:0.5 Bb5:0.5", "Ab5:2! R:2"]
GOM = ["R:0.5 Db6:0.25! Bb5:0.25 Ab5:0.25 Gb5:0.25 F5:0.25 Db5:0.25 Gb5:2", "R:0.5 Eb6:0.25! Db6:0.25 Bb5:0.25 Ab5:0.25 Gb5:0.25 Eb5:0.25 Ab5:2",
       "R:0.5 F6:0.25! Eb6:0.25 C6:0.25 Ab5:0.25 F5:0.25 Eb5:0.25 C6:2", "Db6:1 C6:1 Bb5:1 Ab5:1",
       "R:0.5 Db6:0.25! Bb5:0.25 Ab5:0.25 Gb5:0.25 F5:0.25 Db5:0.25 Gb5:2", "R:0.5 Eb6:0.25! Db6:0.25 Bb5:0.25 Ab5:0.25 Gb5:0.25 Eb5:0.25 Ab5:2",
       "R:0.5 Gb6:0.25! F6:0.25 Eb6:0.25 Db6:0.25 Bb5:0.25 Gb5:0.25 Bb5:2", "Ab5:0.5 Bb5:0.5 Db6:0.5 Eb6:0.5 F6:2"]
DET = ["R:1 F5:0.5' R:0.5 Db5:0.5' R:1.5", "R:2 Bb4:0.5' Db5:0.5' F5:1", "R:1 Gb5:0.5' R:0.5 Eb5:0.5' R:1.5", "R:2 Eb5:0.5' F5:0.5' Ab5:1",
       "R:1 C6:0.5' R:0.5 Ab5:0.5' R:1.5", "R:2 Db5:0.5' F5:0.5' Bb5:1", "R:1 Bb5:0.5' R:0.5 Gb5:0.5' R:1.5", "Ab5:2 R:2"]
WHITE = ["Bb5:2 Ab5:1 Gb5:1", "Ab5:3 R:1", "Gb5:2 F5:1 Eb5:1", "Db5:4", "R:1 Db5:0.5 C5:0.5 Db5:2", "C5:3 R:1", "R:0.5 Bb5:0.5 Gb5:0.5 Eb5:0.5 Db5:2", "Db5:4",
         "Bb5:2 Db6:1 Bb5:1", "C6:3 R:1", "Bb5:2 Ab5:1 Gb5:1", "F5:4", "R:1 Db5:0.5 C5:0.5 Db5:2", "Eb5:3 R:1", "R:0.5 Bb5:0.5 Gb5:0.5 Eb5:0.5 Db5:2", "Db5:4<"]


def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s, t=0, o=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t + 12 * o) for x in s.split()))
def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())


# ================= 音色（キュートコア × Kawaii future bass）=================
LEAD = S.track("主役（夢のシンセ・録音の口笛の形）", "lead", patch="kfbDreamLead", volume=0.068, pan=0.0, reverb=0.22, fx=[LP(6000), DL(0.75, 0.12, 0.22)])
BOX = S.track("オルゴール（答え・白いページ）", "keys", patch="kfbMusicBox", volume=0.05, pan=0.25, reverb=0.35, fx=[LP(6500), DL(0.75, 0.15, 0.25)])
TOY = [S.track(f"トイピアノの和音{i + 1}", "keys", patch="kfbToyPiano", volume=0.03, pan=(-0.2, 0.2, 0.0)[i], reverb=0.25, fx=[LP(6000)]) for i in range(3)]
SCOOP = [S.track(f"すくい上げる和音{i + 1}", "pad", patch="kfbMellowChord", volume=0.026, pan=(-0.35, 0.35, 0.0)[i], reverb=0.3, duck=0.4, fx=[LP(6000)]) for i in range(3)]
SAW = [S.track(f"ふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.024, pan=(-0.45, 0.45, 0.0)[i], reverb=0.32, duck=0.4, fx=[LP(5500)]) for i in range(3)]
VOX = S.track("ちいさな声のかけら", "lead", patch="kfbMunchkinVox", volume=0.04, pan=-0.2, reverb=0.25, fx=[DL(0.5, 0.12, 0.2)])
PLK = S.track("矩形波のプラック（かけ上がり）", "lead", patch="kfbSquarePluck", volume=0.042, pan=0.3, reverb=0.22, fx=[LP(6000), DL(0.75, 0.22, 0.3)])
GLK = S.track("グロッケン（きらめき）", "keys", patch="kfbGlocken", volume=0.03, pan=-0.3, reverb=0.35, fx=[LP(6500)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.06, pan=0, duck=0.3)
RUB = S.track("ゴムのベース", "bass", patch="kfbRubberBass", volume=0.045, pan=0, duck=0.2, fx=[LP(2400)])
PAGEFX = S.track("ページをめくる音（シュッ）", "guitar", patch="kfbTransitionFx2", volume=0.04, pan=0.1, reverb=0.3, modulate=False)
IMP = S.track("インパクト", "impactHit", volume=0.05, pan=0.0, reverb=0.35)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.032, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
KFX = S.track("かわいい効果音（きらめき）", "guitar", patch="kawaiiFx", volume=0.035, pan=0.15, reverb=0.3, modulate=False)


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def broot(ch, lo=32): return low_root(ch.split("/")[0], lo)
def arp(b, up=True, pat="x.x.x.x.x.x.x.x.", c=84):
    v = sorted(voice(S.chords[b], c, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); PLK.bar(b, grid(pat, lambda i: next(it)))
def sparkle(b): v = sorted(voice(S.chords[b], 88, 4)); GLK.bar(b, " ".join(f"{N(m)}:0.25" for m in v + v[::-1]) + " R:2")
def vox(b):
    v = sorted(voice(S.chords[b], 79, 4)); VOX.bar(b, f"R:2 {N(v[-1])}:0.25' {N(v[-2])}:0.25' {N(v[-1])}:0.5 R:0.5 {N(v[-1] + 12 if v[-1] + 12 < 90 else v[-1])}:0.25' R:0.25")
def bass(b, kind):
    ch = S.chords[b]; r = broot(ch)
    if kind == "hold": SUB.bar(b, f"{N(r)}:4"); return
    if kind == "drive":
        SUB.bar(b, f"{N(r)}:0.75! R:0.25 {N(r)}:0.5 R:0.5 {N(r)}:0.75 R:0.25 {N(r)}:0.5 {N(r)}:0.5")
        RUB.bar(b, f"{N(r + 12)}:0.25' R:0.25 {N(r + 12)}:0.25' R:0.25 {N(r + 19)}:0.25' R:0.25 {N(r + 12)}:0.25' R:0.25 {N(r + 24)}:0.25' R:0.25 {N(r + 22)}:0.25' R:0.25 {N(r + 19)}:0.25' R:0.25 {N(r + 12)}:0.25' R:0.25"); return
    if kind == "verse":
        SUB.bar(b, f"{N(r)}:1.5 {N(r)}:0.5 R:0.5 {N(r)}:1.5")
        RUB.bar(b, f"{N(r + 12)}:0.25' R:1.25 {N(r + 12)}:0.25' R:0.75 {N(r + 19)}:0.25' R:0.25 {N(r + 24)}:0.25' R:0.75"); return
    if kind == "half": SUB.bar(b, f"{N(r)}:2.5 R:0.5 {N(r + 7)}:1"); return


DR = {"pop": ("X...X...X...X...", "....X.......X...", "..x...x...x...x."),
      "cute": ("X..X..X...X..X..", "....X..x....X..x", "x.xxx.xxx.xxx.xx"),
      "dnb": ("X.........X.....", "....X..x.x..X...", "x.x.x.x.x.x.x.x."),
      "break": ("X.....X.X.......", "....X..x.x..X..x", "xxxxxxxxxxxxxxxx"),
      "half": ("X.........X.....", "........X.......", "x...x...x...x..."),
      "build": ("X...X...X...X...", "x.x.x.x.xxxxXXXX", NO)}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    elif fill == "stop": k, s, h = k[:8] + "........", s[:8] + "........", h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "表紙":                                     # ページをめくる音 → 1音の呼び込み → 全員でフック
        if i == 0:
            PAGEFX.bar(b, "C4:1 R:3"); put(LEAD, b, "R:3.5 Ab4:0.5!")                                # 表紙だけ: 最初の1拍はページの音、終わりに1音の呼び込み
            BOX.bar(b, "R:1 Db6:0.5 R:2.5")
        else:
            put(LEAD, b, HOOK[i - 1] if i < 8 else HOOK[7]); held(SAW, b, 66, "?:4"); chords(SCOOP, b, "x..x..x.x..x.x..", 66)
            arp(b, up=i % 2 == 0); bass(b, "drive"); dr(b, "cute", crash=i == 1, fill="roll" if last else None)
            if i == 1: IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3")
            if i % 2 == 0: vox(b)
    elif n in ("1ページめ", "2ページめ"):               # A: 録音の「ゆれ」の形。トイピアノの左手と右手、オルゴールが答える
        two = n == "2ページめ"
        put(LEAD, b, (PAGE2 if two else PAGE)[i % 8]); chords(TOY, b, ("x..x..x.........", "x.....x...x.....")[i % 2], 62)
        if i % 2 == 1: BOX.bar(b, f"R:2.5 {N(sorted(voice(ch, 84, 3))[-1])}:0.5 {N(sorted(voice(ch, 84, 3))[-2])}:0.5 R:0.5")
        bass(b, "verse"); dr(b, "pop" if not two else "dnb", crash=i in (0, 8), fill="roll" if i in (7, 15) else None)
        if i >= 8: held(SCOOP, b, 64, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<")
        if i % 4 == 0: sparkle(b)
    elif n in ("出発", "出発2"):                         # 出発: 録音の「ピッと跳ねて駆け下りる」形を階段で上げていく
        put(LEAD, b, GOM[i]); chords(TOY, b, "x.x.x.x.x.x.x.x.", 64); held(SAW, b, 64, "?:4<" if i % 2 == 0 else "?:4")
        bass(b, "drive" if i >= 4 else "verse"); dr(b, "build" if i >= 6 else "cute", fill="stop" if last else None)
        if i == 4: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:2 C4:2")
    elif n in ("サビ", "サビ2", "最後のサビ"):           # サビ: フック。のばすド♯（レ♭）が山
        t = 1 if n == "最後のサビ" else 0; j = i % 8
        put(LEAD, b, HOOK[j], t); held(SAW, b, 66, "?:4" if j % 4 == 0 else "R:0.5 ?:3.5<")
        chords(SCOOP, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66); arp(b, up=i % 2 == 0, pat="xxxxxxxxxxxxxxxx" if t else "x.x.x.x.x.x.x.x.")
        if j % 2 == 1: vox(b)
        if i >= 8: put(BOX, b, HOOK[j], t, 1) if j in (0, 4) else None
        bass(b, "drive"); dr(b, "cute", crash=j == 0, fill="roll" if j == 7 else None)
        if i == 0: IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3")
        if j == 3 and n != "最後のサビ": D.set(b, D.K[b][:12] + "....", D.S[b][:12] + "....", D.H[b][:12] + "....")   # 4小節めの最後の拍は止める（間）
    elif n == "寄り道":                                 # 寄り道: 休符で間を作る。ドラムはハーフ
        put(LEAD, b, DET[i % 8] if i < 8 else (soft(DET[i % 8]) if i % 2 == 0 else DET[i % 8]), 0, 0 if i < 8 else 0); chords(TOY, b, "x.......x.......", 62); held(SCOOP, b, 62, "?:2 R:2")
        bass(b, "half"); dr(b, "half", fill="roll" if last else None)
        if i % 2 == 0: BOX.bar(b, f"R:3 {N(sorted(voice(ch, 84, 3))[-1])}:1")
    elif n == "間奏":                                   # 間奏: キュートコアの駆けまわり（ブレイクビーツ・プラック・声のかけら）
        arp(b, up=i % 2 == 0, pat="xxxxxxxxxxxxxxxx"); vox(b) if i % 2 == 0 else None
        put(LEAD, b, (HOOK[0], "R:4", HOOK[2], "R:4", HOOK[4], "R:4", HOOK[6], "R:4")[i % 8], 0, 1 if i >= 8 else 0) if i % 2 == 0 else None
        chords(SCOOP, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66); bass(b, "drive")
        dr(b, "break" if i % 4 != 3 else "cute", crash=i in (0, 8), fill="roll" if last else None)
        if i % 4 == 3: sparkle(b)
        if last: RIS.bar(b, "C4:4")
    elif n == "白いページ":                             # 白いページ: オルゴールだけで形をたどる（後半からパッドとハーフのドラム）
        put(BOX, b, WHITE[i]); held(SCOOP, b, 62, "?:4") if i >= 4 else None
        SUB.bar(b, f"{N(broot(ch))}:4") if i >= 8 else None
        if i >= 8: chords(TOY, b, "x.......x.......", 60)
        if i >= 12: dr(b, "half", fill="roll" if last else None)
        if i == 12: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:2 C4:2")
    elif n == "続く":                                   # 続く: 1ページめの形 → 解決しない和音でぷつっと切る
        if i < 7:
            put(LEAD, b, PAGE[i % 4], 1); chords(TOY, b, "x..x..x.........", 63); bass(b, "verse"); dr(b, "pop", crash=i == 0)
            if i % 2 == 1: BOX.bar(b, f"R:2.5 {N(sorted(voice(ch, 84, 3))[-1])}:0.5 {N(sorted(voice(ch, 84, 3))[-2])}:0.5 R:0.5")
            if i == 6: RIS.bar(b, "C4:4")
        else:                                           # 最後: A7sus4（解決しない）を全員で1拍だけ鳴らして、ぷつっと切る
            held(SAW, b, 66, "?:1! R:3"); held(SCOOP, b, 66, "?:1! R:3"); chords(TOY, b, "X...............", 64)
            put(LEAD, b, "D6:1! R:3"); SUB.bar(b, f"{N(broot(ch))}:1! R:3"); D.set(b, "X...............", "X...............", NO); D.cym(b, "C2:1")
            PAGEFX.bar(b, "R:1.5 C4:1 R:1.5")

S.fade_out = 0
S.desc = ("仮: インスト。キュートコア × Kawaii future bass × ポップ・170・変ニ長調（最後のサビはニ長調）。人間の録音（口笛・約4分）の形——主音のまわりの半音のゆれ・"
          "ピッと跳ねて駆け下りる・主音をのばす——から作り直した旋律。ページをめくる音と1音の呼び込みで始まり、解決しない和音で「続く」と切れる。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"サビ": 0.6, "サビ2": 0.6, "白いページ": 1.0, "最後のサビ": 0.9}, swing=0.0, feel="tight", human=0.25, kick=0.9)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
