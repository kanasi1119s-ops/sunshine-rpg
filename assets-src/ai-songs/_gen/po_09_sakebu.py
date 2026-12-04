# PO 09「叫んでしまえば」（仮）If I Just Shout It — インスト。Kawaii future bass × ヒップホップ。145 BPM（ドラムはハーフタイム）・変ロ長調（最後のフックはロ長調）。148小節・約4分5秒。
# 2026-12-04 人間「（録音 af0a26b3-_____9.m4a）この口笛から１曲作って。kawaii future base のヒップホップで。コンセプト、君が好きだと叫びたい」
#   v1〜v3: 録音をなるべくそのまま旋律に（96 BPM）。v4〜v8: 一から編曲しなおし（7.07）。
# v9（旋律をガラッと変えた）: 人間「ならメロディガラッと変えて作って見よう」。録音の旋律はやめ、新しく書いた。
#   速さも 96 → 145（ドラムはハーフタイムのヒップホップ）。旋律は今の作り方: 16分の食い込み・前のめり（アンティシペーション）・
#   句の終わりは 9度・#11・13度・オクターブ跳び・すべり・声のかけら。フックは短く、曲の頭から。
#   フック: 「好きだ」と叫ぶ = 1拍めの裏から駆け上がり、オクターブ上へ跳んで、すべり落ちる。
#   ヴァース: ラップのように、せまい音域で同じ音を刻み、休みで区切る。
#   和音: Ebmaj9 → F7sus4 → Dm7 → Gm9 → Cm9 → D♭maj7#11（♭Ⅲ）→ Ebmaj9 → F7sus4。ヴァースは Gm9 → Ebmaj7#11 → Cm9 → Dm7。
#   溜めはベースが Eb→F→G→A→B♭→C→D♭→F と登る。
# v11: 人間「フックやめて流れる旋律でメロディを作りコアキュートっぽさも混ぜてみよう」。
#   短いフックのくり返しをやめ、4小節・8小節で大きな弧をえがいて流れる旋律にした（8分音符でつながり、のばす所でつなぐ）。
#   ヴァース1・ヴァース2・溜め・サビ前半・サビ後半は、それぞれちがう旋律（同じ形をくり返さない）。
#   キュートコアを混ぜる: トイピアノとオルゴールで始まる／声の高いかけら（マンチキン）／矩形波の「ピロピロピーン」／
#   間奏はブレイクビーツと16分の駆けまわり／小節の終わりで音がこまかく震える「グリッチ」。
# この曲だけの音: 叫び声のシンセ（メガホン）。
# 物語: いきなり叫ぶ → 見ているだけの毎日 → 近づく → 「好きだ」→ 声のかけら → 言えなかった日々 → もう一度 → 叫ぶ → 本音 → 届く（半音上がる）→ 叫んだあとの静けさ。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("99", "sakebu", "叫んでしまえば（仮）", "If I Just Shout It", 145, 4, "Bb", "major", "Kawaii future bass × ヒップホップ（インスト）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.24
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
HK = ["Ebmaj9", "F7sus4", "Dm7", "Gm9", "Cm9", "Dbmaj7#11", "Ebmaj9", "F7sus4"]
VC = ["Gm9", "Ebmaj7#11", "Cm9", "Dm7"]
PC = ["Ebmaj9", "F7sus4", "Gm9", "Am7", "Bbmaj9", "Cm9", "Dbmaj7#11", "F7sus4"]
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("トイピアノ", 8, "intro", HK)
scene("見ているだけ", 16, "verse", VC * 4)
scene("近づく", 8, "pre", PC)
scene("好きだ", 16, "chorus", HK * 2)
scene("駆けまわる", 8, "solo", HK)
scene("言えなかった日々", 16, "verse", VC * 4)
scene("もう一度", 8, "pre", PC)
scene("叫ぶ", 16, "chorus", HK * 2)
scene("本音", 16, "bridge", VC * 4)
scene("届く", 24, "chorus", [tp(c, 1) for c in HK] * 3)
scene("静けさ", 12, "outro", HK + ["Ebmaj9", "F7sus4", "Bbmaj9", "Bbmaj9"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（新しく書いた）=================
FV = ["D5:0.5 F5:0.5 G5:0.5 A5:0.5 Bb5:1_ A5:0.5 G5:0.5", "F5:0.5 G5:0.5 A5:1_ G5:0.5 F5:0.5 D5:0.5 Bb4:0.5",       # ヴァース1: 8分でつながって流れる
      "C5:0.5 D5:0.5 Eb5:0.5 G5:0.5 Bb5:1_ G5:0.5 D6:0.5/", "C6:1.5_ A5:0.5 F5:0.5 E5:0.5 F5:1",
      "R:0.5 Bb5:0.5 A5:0.5 G5:0.5 F5:0.5 G5:0.5 A5:0.5 Bb5:0.5", "D6:1_ C6:0.5 Bb5:0.5 A5:1_ G5:0.5 F5:0.5",
      "G5:0.5 Bb5:0.5 D6:0.5 Eb6:0.5 F6:0.5 Eb6:0.5 D6:0.5 C6:0.5", "E6:3_ R:1"]
FW = ["Bb5:1 A5:0.5 G5:0.5 F5:1 D5:0.5 F5:0.5", "G5:1.5_ A5:0.5 Bb5:0.5 D6:0.5 C6:1",                           # ヴァース2: 別の旋律
      "Bb5:0.5 G5:0.5 Eb5:0.5 G5:0.5 D6:1.5_ C6:0.5", "A5:2_ F5:0.5 A5:0.5 C6:0.5 E6:0.5",
      "D6:1 C6:0.5 Bb5:0.5 A5:0.5 Bb5:0.5 D6:1", "G6:1.5_ F6:0.5 D6:0.5 Bb5:0.5 A5:1",
      "Bb5:0.5 C6:0.5 D6:0.5 Eb6:0.5 G6:1_ F6:0.5 Eb6:0.5", "D6:2_ C6:1 A5:1"]
PRE = ["Eb5:0.5 F5:0.5 G5:0.5 Bb5:0.5 D6:1_ C6:0.5 Bb5:0.5", "C6:1_ Bb5:0.5 G5:0.5 F5:0.5 G5:0.5 Bb5:0.5 C6:0.5",   # 溜め: 波が少しずつ高くなる
       "D6:1_ Bb5:0.5 A5:0.5 G5:0.5 A5:0.5 Bb5:0.5 D6:0.5", "E6:1_ C6:0.5 A5:0.5 G5:0.5 A5:0.5 C6:0.5 E6:0.5",
       "F6:1_ D6:0.5 C6:0.5 A5:0.5 C6:0.5 D6:0.5 F6:0.5", "G6:1_ Eb6:0.5 D6:0.5 Bb5:0.5 D6:0.5 Eb6:0.5 G6:0.5",
       "Ab6:1.5_ G6:0.5 F6:0.5 Eb6:0.5 C6:1", "Bb5:2! R:2"]
CHO = ["Bb5:1.5_ C6:0.5 D6:0.5 F6:0.5 G6:1_", "F6:0.5 Eb6:0.5 D6:0.5 C6:0.5 Bb5:1 C6:1",                          # サビ: 大きな弧（前半）
       "D6:1.5_ E6:0.5 F6:0.5 A6:0.5 G6:0.5 F6:0.5", "A6:2_ G6:0.5 F6:0.5 D6:1",
       "Eb6:1.5_ D6:0.5 C6:0.5 Bb5:0.5 G5:0.5 Bb5:0.5", "C6:1.5_ Db6:0.5 Eb6:0.5 F6:0.5 G6:1",
       "F6:1 G6:0.5 F6:0.5 Eb6:0.5 D6:0.5 Bb5:1", "C6:3_ R:1",
       "G6:1.5_ F6:0.5 G6:0.5 Bb6:0.5 D6:1", "C6:0.5 D6:0.5 Eb6:0.5 F6:0.5 G6:1_ F6:1",                            # 後半: もっと高い弧
       "E6:1_ D6:0.5 C6:0.5 A5:0.5 C6:0.5 D6:0.5 F6:0.5", "A6:1.5_ G6:0.5 F6:0.5 D6:0.5 Bb5:1",
       "C6:0.5 D6:0.5 Eb6:0.5 G6:0.5 Bb6:1_ G6:1", "F6:1_ Eb6:0.5 C6:0.5 Ab5:0.5 C6:0.5 Eb6:1",
       "D6:1_ Eb6:0.5 F6:0.5 G6:1 F6:1", "G6:3< R:1"]
BRIDGE = ["D6:1.5_ C6:0.5 Bb5:1 A5:0.5 Bb5:0.5", "A5:2_ G5:0.5 A5:0.5 Bb5:0.5 C6:0.5", "G5:1.5_ A5:0.5 Bb5:0.5 D6:0.5 Eb6:1", "E5:3_ R:1",
          "D6:1 F6:1 G6:1.5_ F6:0.5", "A6:3< R:1", "G6:1.5 F6:0.5 Eb6:1 D6:1", "E6:4<"]
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def put(tr, b, s, t=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t) for x in s.split()))
def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())

# ================= 音色 =================
TOY = S.track("トイピアノ（キュートコア）", "keys", patch="kfbOdinToyPiano", volume=0.05, pan=-0.1, reverb=0.3, fx=[LP(6000), DL(0.75, 0.15, 0.25)])
MBOX = S.track("オルゴール（キュートコア）", "keys", patch="kfbMusicBox", volume=0.04, pan=0.2, reverb=0.4, fx=[LP(6500), DL(0.75, 0.2, 0.3)])
HLEAD = S.track("主役（サビ・夢のシンセ）", "lead", patch="kfbDreamLead", volume=0.054, pan=0.0, reverb=0.24, fx=[LP(6200), DL(0.75, 0.14, 0.24)])
VLEAD = S.track("主役（ヴァース・声のようなシンセ）", "lead", patch="kfbFormantLead", volume=0.058, pan=0.0, reverb=0.2, fx=[LP(5600), DL(0.5, 0.1, 0.2)])
MVOX = S.track("高い声のかけら（マンチキン）", "lead", patch="kfbMunchkinVox", volume=0.036, pan=0.25, reverb=0.25, fx=[LP(6000), DL(0.5, 0.12, 0.2)])
SHOUT = S.track("叫び声のシンセ（メガホン）", "lead", patch="kfbVowelChoir", volume=0.045, pan=0.2, reverb=0.25, fx=[HP(800), LP(3600), DL(0.5, 0.18, 0.25)])
POW = [S.track(f"ふくらむ和音（ポワン）{i + 1}", "pad", patch="kfbPowanChord", volume=0.027, pan=(-0.45, 0.45, 0.0)[i], reverb=0.3, duck=0.45, fx=[LP(5500)]) for i in range(3)]
SAW = [S.track(f"広いスーパーソウ{i + 1}", "pad", patch="kfbSupersawWide", volume=0.019, pan=(-0.5, 0.5, 0.0)[i], reverb=0.32, duck=0.45, fx=[LP(5000)]) for i in range(3)]
EP = [S.track(f"エレピの和音{i + 1}", "keys", patch="kfbGlassEp", volume=0.03, pan=(-0.25, 0.25, 0.0)[i], reverb=0.28, fx=[LP(5000)]) for i in range(3)]
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.05, pan=(-0.1, 0.0, 0.1, 0.05)[i], reverb=0.35) for i in range(4)]
CHOP = S.track("声のかけら（チョップ）", "lead", patch="kfbChopAh", volume=0.044, pan=-0.2, reverb=0.25, fx=[LP(5500), DL(0.5, 0.12, 0.2)])
PLK = S.track("矩形波のプラック（連打）", "lead", patch="kfbSquarePluck", volume=0.03, pan=0.3, reverb=0.22, fx=[LP(5500), DL(0.75, 0.22, 0.3)])
GLK = S.track("グロッケン（きらめき）", "keys", patch="kfbGlocken", volume=0.03, pan=-0.3, reverb=0.35, fx=[LP(6000)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.052, pan=0, duck=0.3)
B808 = S.track("808（すべるベース）", "bass", patch="kfb808Slide", volume=0.04, pan=0, duck=0.2, fx=[LP(2400)])
IMP = S.track("インパクト", "impactHit", volume=0.048, pan=0.0, reverb=0.35)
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
def chop(b):
    v = sorted(voice(S.chords[b], 77, 4)); CHOP.bar(b, f"R:2.5 {N(v[-1])}:0.25' {N(v[-2])}:0.25' {N(v[-1])}:0.5 R:0.5")
def shout(b):
    v = sorted(voice(S.chords[b], 76, 3)); SHOUT.bar(b, f"R:3 {N(v[-1])}:0.5! {N(v[-2])}:0.5")
def sparkle(b):
    v = sorted(voice(S.chords[b], 88, 4)); GLK.bar(b, "R:2 " + " ".join(f"{N(m)}:0.25" for m in v + v[::-1][1:3]) + " R:0.5")
def glitch(b):                                                         # 小節の終わりで、声のかけらがこまかく震える（キュートコア）
    v = sorted(voice(S.chords[b], 79, 3)); x = N(v[-1]); y = N(v[-2])
    MVOX.bar(b, f"R:3 {x}:0.125 {x}:0.125 {x}:0.125 {x}:0.125 {y}:0.125 {y}:0.125 {x}:0.25")
def piro(b):                                                           # 矩形波で和音を16分で駆け上がり、最後の音がやまびこで残る
    v = sorted(voice(S.chords[b], 79, 4)); up = v + [m + 12 for m in v]
    PLK.bar(b, "R:2 " + " ".join(f"{N(m)}:0.25" for m in up[:7]) + f" {N(up[7])}:0.25")
def piano(b, kind):
    ch = S.chords[b]; r = broot(ch, 36); v = sorted(voice(ch, 64, 3))
    if kind == "lr":
        PIANO[0].bar(b, f"{N(r)}:1.5 {N(r + 12)}:0.5 R:0.5 {N(r + 7)}:0.5 {N(r + 12)}:1")
        [PIANO[1 + j].bar(b, f"R:0.5 {N(v[j])}:0.5' R:0.75 {N(v[j])}:0.25' R:0.5 {N(v[j])}:1.5") for j in range(3)]
    elif kind == "lh": PIANO[0].bar(b, f"{N(r)}:1.5 {N(r + 7)}:0.5 {N(r + 12)}:1 {N(r + 7)}:1")
    elif kind == "soft": PIANO[0].bar(b, f"{N(r)}:4"); [PIANO[1 + j].bar(b, f"R:{0.25 * j + 0.25:g} {N(v[j])}:{3.75 - 0.25 * j:g}") for j in range(3)]
def bass(b, kind):
    ch = S.chords[b]; r = broot(ch)
    if kind == "hook":                                                 # 808: 長く押して、4拍めでオクターブへすべる
        B808.bar(b, f"{N(r)}:2.5! R:0.5 {N(r)}:0.5 {N(r)}:0.25/ {N(r + 12)}:0.25"); SUB.bar(b, f"{N(r)}:3 R:1"); return
    if kind == "verse": B808.bar(b, f"{N(r)}:1! R:0.5 {N(r)}:0.25' R:1.25 {N(r + 7)}:0.5 {N(r)}:0.5"); return
    if kind == "pre": SUB.bar(b, f"{N(r)}:1 R:0.5 {N(r)}:1 R:0.5 {N(r)}:1"); return
    SUB.bar(b, f"{N(r)}:4")


DR = {"hook": ("X.........X..X..", "........X.......", "x.x.x.x.x.x.xxxx"),         # ハーフタイム（3拍めにスネア）
      "hook2": ("X......X..X..X..", "........X.....x.", "x.xxx.x.x.x.xxxx"),
      "verse": ("X..X......X.....", "........X.......", "x.x.x.xxx.x.x.x."),
      "verse2": ("X.....X...X..X..", "........X......x", "x.xxx.x.xxx.x.x."),
      "pre": ("X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "build": ("X...X...X...X...", "x.x.x.x.xxxxXXXX", NO),
      "half": ("X...............", "........X.......", "x...x...x...x..."),
      "break": ("X.....X.X.......", "....X..x.x..X..x", "xxxxxxxxxxxxxxxx")}                   # キュートコアのブレイクビーツ（倍の速さ）
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    elif fill == "stop": k, s, h = k[:8] + "........", s[:8] + "........", h[:8] + "........"
    elif fill == "drop": k, s = NO, NO
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if kd == "intro":                                    # トイピアノとオルゴールで、サビの旋律をかわいく。5小節めからブレイクビーツ
        put(TOY, b, CHO[i]); put(MBOX, b, CHO[i], 12) if i >= 4 else None; held(EP, b, 64, "?:4")
        if i % 2 == 1: glitch(b)
        if i >= 4: dr(b, "break", crash=i == 4); SUB.bar(b, f"{N(broot(ch))}:4")
        if i == 3: piro(b)
        if last: REV.bar(b, "R:3 C4:1")
    elif kd == "chorus":                                 # サビ: 流れる大きな弧。キュートコアのきらめきを混ぜる
        t = 1 if n == "届く" else 0; j = i % 16
        put(HLEAD, b, CHO[j], t); chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66)
        held(SAW, b, 66, "?:4" if j % 4 == 0 else "R:0.5 ?:3.5<"); piano(b, "lr")
        if j % 4 == 1: chop(b)
        if j % 4 == 3: glitch(b) if j % 8 == 3 else piro(b)
        if j % 8 == 7: shout(b)
        if n != "好きだ" or i >= 8: arp(b, "x.x.x.x.x.x.x.x.")
        if j in (5, 13): sparkle(b)
        bass(b, "hook"); dr(b, "hook2" if n != "好きだ" else "hook", crash=j % 8 == 0, fill="roll" if j % 8 == 7 and not last else None)
        if i == 0: IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3")
        if last and n != "届く": REV.bar(b, "R:3 C4:1")
    elif kd == "verse":                                  # ヴァース: 流れる旋律（1と2で別の旋律）。ヒップホップのビート
        two = n == "言えなかった日々"
        put(VLEAD, b, (FW if two else FV)[i % 8] if (two or i >= 8 or i % 2 == 0) else soft(FV[i % 8]))
        chords(EP, b, ("x..x....x.......", "x.....x...x..x..")[i % 2], 62); piano(b, "lh") if two else None
        if i >= 8 or two: held(SAW, b, 62, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<")
        if i % 4 == 3: chop(b) if i % 8 == 3 else glitch(b)
        if i in (5, 13): put(TOY, b, "R:2 " + " ".join(f"{N(m)}:0.25" for m in sorted(voice(ch, 84, 4))) + " R:1")
        bass(b, "verse"); dr(b, "verse2" if two else "verse", crash=i in (0, 8), fill="roll" if i in (7, 15) else ("drop" if i == 11 else None))
    elif kd == "pre":                                    # 溜め: 波が高くなる。最後の 2 拍は全員止める
        put(HLEAD, b, PRE[i]); held(SAW, b, 64, "?:4<" if not last else "?:2 R:2")
        chords(EP, b, "x.x.x.x.x.x.x.x." if not last else "x.x.x.x.........", 66)
        if last: SUB.bar(b, f"{N(broot(ch))}:1! {N(broot(ch))}:1 R:2")
        else: bass(b, "pre"); piano(b, "lh")
        if i == 6: piro(b)
        dr(b, "build" if i >= 6 else "pre", fill="stop" if last else None)
        if i == 4: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:3 C4:1")
    elif kd == "solo":                                   # 駆けまわる: キュートコアの間奏。ブレイクビーツ・16分の駆けまわり・トイピアノ・高い声のかけら
        put(TOY, b, FW[i]); arp(b, "xxxxxxxxxxxxxxxx"); chords(POW, b, "x..x..x.x..x.x..", 66); bass(b, "hook")
        glitch(b) if i % 2 == 1 else shout(b) if i == 6 else None
        dr(b, "break", crash=i in (0, 4), fill="roll" if last else None)
    elif kd == "bridge":                                 # 本音: ピアノの右手が流れる旋律。後半から和音とハーフのドラム
        put(PIANO[3], b, soft(BRIDGE[i % 8])); piano(b, "lh")
        if i >= 4: held(SAW, b, 62, "?:4")
        if i >= 8: SUB.bar(b, f"{N(broot(ch))}:4"); dr(b, "half", fill="roll" if last else None)
        if i % 4 == 3: put(MBOX, b, "R:2 " + " ".join(f"{N(m)}:0.5" for m in sorted(voice(ch, 84, 3))) + " R:0.5")
        if i == 12: RIS.bar(b, "D4:16")
        if last: D.set(b, D.K[b][:8] + "........", D.S[b][:8] + "....XxXX", NO); REV.bar(b, "R:2 C4:2")
    elif kd == "outro":                                  # 静けさ: オルゴールがサビの旋律をそっと → 最後に叫びと、こまかく震える声
        if i < 8: put(MBOX, b, CHO[i]); piano(b, "soft")
        elif i < 10: piano(b, "soft"); held(SAW, b, 62, "?:4")
        elif i == 10: piano(b, "soft"); SHOUT.bar(b, "R:2 F5:0.5! D5:1.5"); glitch(b); GLK.bar(b, "R:2.5 D7:0.25 F7:0.25 Bb7:1")
        else: piano(b, "soft"); held(SAW, b, 62, "?:3 R:1")

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass × ヒップホップ・145（ハーフタイム）・変ロ長調（最後のフックはロ長調）。コンセプトは「君が好きだと叫びたい」。"
          "v11: フックのくり返しをやめ、大きな弧で流れる旋律にした（ヴァース1・2・溜め・サビ前半・後半はそれぞれ別の旋律）。キュートコアを混ぜた: "
          "トイピアノとオルゴールで始まる・高い声のかけら・ピロピロピーン・ブレイクビーツの間奏・グリッチ。最後はオルゴールと叫び。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"トイピアノ": 1.4, "見ているだけ": 0.0, "近づく": 0.4, "好きだ": 1.8, "駆けまわる": 1.2, "言えなかった日々": 0.2,
                                          "もう一度": 0.6, "叫ぶ": 2.1, "本音": 1.0, "届く": 2.5, "静けさ": 1.2},
     swing=0.0, feel="tight", human=0.25, kick=0.95)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
