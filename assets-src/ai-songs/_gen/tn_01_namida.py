# TN 01「涙のかずだけ星がふる」（仮）As Many Stars as Tears — インスト。Kawaii future bass。150・ロ長調（レ♯が真ん中の音）。約4分10秒。
# 2026-12-04 人間「（録音 61a8bea4-_____5.m4a）これでも曲を作って。テンポ150、kawaii future bass で。コンセプト、涙の数だけ」
# 録音の決まり（2026-12-04 人間「録音の音はあくまで録音の音でしかない」「録音は今後その方向の旋律作りを必ず行うように」。docs/sound/composer-preferences.md）:
#   録音を音に起こした音はそのまま写さず、形だけを取って、聞きやすくまとまった旋律に作り直す。
# 録音から取った形: 口笛（E6 あたり・1分30秒）。①ミ→レ♯ と半音で下がる「ため息」をくり返す ②かけ上がってから、段で下りてレ♯に落ちる
#   ③ソとファ♯のあいだでゆれる ④ソ♯を長くのばしてから落ちる ⑤上へのぼる ⑥最後はミ→レ♯で、レ♯を長くのばして終わる。
# 作り直した点: 半音のこまかいゆれ・ナチュラルの音（ソ・ファ・ラ）の飾りはならし、強い拍に和音の音を置いた。句の終わりをのばし、休みで息つぎ。
#   4つの句で「問い → 答え → 広がり → 落ち着き」。A は低め（レ♯5のあたり）、サビ（ドロップ）は高め（レ♯6のあたり）。
#   残した特徴は1つだけ: 句の終わりの「ミ→レ♯」（涙の粒）。強い拍でミを鳴らしてからレ♯へ落とす。
# 物語: 雨の夜、窓に涙の粒が落ちる → ひとりの部屋 → こらえる → あふれる → こぼれた涙がひとつずつ星になる → 涙のかずだけ星がふる → 雨がやんで空いっぱいの星。
# この曲だけのもの: ミ→レ♯の「涙の粒」。和音もベースが ミ→レ♯→ド♯→ド と半音ずつ下がる（涙がほおをつたう）。最後はレ♯をのばしたまま、音がひとつずつ抜ける。
# アクセント: ドロップの頭は全員の一打とシンバル、ドロップの4小節ごとに和音とドラムをそろえたキメ、Bの最後は休符で止める、ためはスネアがつまって1拍止まる。
# 空間（FX）: 主役＝ピンポンディレイ＋プレート／電子ピアノ＝プレート／雨粒とベル＝長いやまびこ／逆回しのシンバル（ドロップの前）／ライザー（B・ため）／全体はホール。
# 主役の音: やわらかい矩形波のリード（kfbOdinSquareLead）。フルート・オカリナは使わない。
from kp10_lib import *
import os as _os, random, re as _re
VOCAL = False

S = Song("91", "namida", "涙のかずだけ星がふる（仮）", "As Many Stars as Tears", 150, 4, "B", "major", "Kawaii future bass（インスト・人間の録音から）")
S.kit = "naked"; S.flags = S.flags + " --space hall --space-wet 0.14"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
TEARS = ["Emaj9", "D#m7", "C#m9", "Cmaj7#11"]                                                # ベースが ミ→レ♯→ド♯→ド（涙がつたう）
BB = ["Cmaj7#11", "Dm9", "Cmaj7#11", "Dm9", "E/G#", "D#7", "F#7sus4", "F#7sus4"]            # こらえる: ド・レの暗い色へ
D2 = ["B7", "E7", "C#m9", "D#m7", "Emaj9", "D#m7", "C#m9", "F#7sus4"]                       # 星がふる
S.scene("始まり", 12, "intro", TEARS * 3)
S.scene("A1", 16, "verse", TEARS * 4)
S.scene("B1", 8, "pre", BB)
S.scene("ドロップ1", 16, "drop", TEARS * 4)
S.scene("A2", 16, "verse", TEARS * 4)
S.scene("B2", 8, "pre", BB)
S.scene("ドロップ1b", 16, "drop", TEARS * 4)
S.scene("間", 16, "bridge", ["Emaj9", "Emaj9", "D#m7", "D#m7", "C#m9", "C#m9", "Cmaj7#11", "Cmaj7#11"] * 2)
S.scene("ため", 4, "break", ["F#7sus4", "F#7sus4", "F#7sus4", "F#7"])
S.scene("ドロップ2", 32, "drop", D2 * 4)
S.scene("終わり", 12, "outro", TEARS + ["Dm9", "B/D#", "Emaj9", "B/D#", "Emaj9", "B/D#", "B/D#", "B/D#"])
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（録音の形から作り直した。1つの句＝2小節）=================
TEAR = ["B5:0.75 C#6:0.75 D#6:0.5 G#6:1! F#6:0.5 E6:0.5", "D#6:0.25 E6:0.75! D#6:3"]                  # 涙の粒: かけ上がって、段で下りて、ミ→レ♯（付点で食う KFB のリズム）
AM = [["R:0.5 D#5:0.75 E5:0.75 D#5:0.5 B4:0.5 C#5:0.5 D#5:0.5", "F#5:0.75 E5:0.75 D#5:2.5"],          # A（ひとりの部屋。ゆれて、しゃくり上げる。半拍休んで入る）
      ["R:0.5 D#5:0.75 E5:0.75 D#5:0.5 F#5:0.75 G#5:0.75", "F#5:0.5 E5:0.75 F#5:0.75 B4:2"],
      ["R:0.5 D#5:0.75 E5:0.75 D#5:0.5 B4:0.5 C#5:0.5 D#5:0.5", "F#5:0.75 G#5:0.75 A#5:2.5"],
      ["G#5:0.75 F#5:0.75 E5:0.5 D#5:0.75 E5:0.75! C#5:0.5", "B4:3 R:1"]]
BM = [["G5:1.5 F#5:0.25 G5:0.25 A5:0.75 G5:1.25", "F5:0.75 E5:0.75 F5:0.5 A5:2"],                    # B（ゆれて、こらえる）
      ["G5:1.5 F#5:0.25 G5:0.25 B5:0.75 C6:1.25", "D6:0.75 C6:0.75 A5:0.5 F5:2"],
      ["G#5:0.25 B5:0.25 E6:3! D#6:0.5", "C#6:0.75 A#5:0.75 G5:2.5"],                                  # ソ♯→ミを長くのばしてから落ちる
      ["B5:0.75 C#6:0.75 E6:0.5 F#6:2!", "R:4"]]
ANS = [["E6:0.75 D#6:0.75 C#6:0.5 G#5:0.75 B5:0.75 C#6:0.5", "B5:0.75 A5:0.75 G5:0.5 F#5:2"],         # ドロップの答え
       ["G#5:0.5 B5:0.75 C#6:0.75 E6:1! D#6:0.5 C#6:0.5", "G5:0.75 B5:0.75 E6:2.5"]]
D2M = [["D#6:0.75 F#6:0.75 A6:1! G#6:0.75 F#6:0.75", "E6:0.75 G#6:0.75 B6:1! A6:0.75 D6:0.75"],       # 上へのぼる
       ["C#6:0.75 E6:0.75 G#6:1.5! F#6:0.5 E6:0.5", "F#6:0.75 D#6:3.25"],
       TEAR,
       ["E6:0.75 D#6:0.75 C#6:0.5 B5:0.75 C#6:0.75 E6:0.5", "F#6:2! E6:1 R:1"]]
FIN = ["F6:1.5 E6:0.5 D6:0.5 A6:1.5", "E6:1! D#6:3"]                                                 # 最後のミ→レ♯
CHOPS = "E6:0.25 E6:0.25 R:0.25 D#6:0.25 E6:0.5 D#6:0.5 B5:0.25 B5:0.25 R:0.25 C#6:0.25 D#6:1"      # 声のかけらの「ミ→レ♯」


def tok(x, t=0, k=1):
    if x.startswith("R"): return f"R:{float(x.split(':')[1]) * k:g}"
    n_, d = x.split(":", 1); acc = "!" if d.endswith("!") else ""
    return f"{N(midi(n_) + t)}:{float(d.rstrip('!')) * k:g}{acc}"


def mel(tr, b, two, t=0, k=1):
    for j, s in enumerate(two):
        assert abs(sum(float(x.split(":")[1].rstrip("!")) for x in s.split()) - 4) < 1e-6, s
        tr.bar(b + j * k, " ".join(tok(x, t, k) for x in s.split()))


# ================= 音色（13 チャンネル）=================
WH = S.track("笛の主題（やわらかい矩形波・録音の口笛の形）", "lead", patch="kfbOdinSquareLead", volume=0.08, pan=0.0, reverb=0.25,
             fx=[LP(5600), DL(0.75, 0.14, 0.24), {"type": "plate", "mix": 0.12}])
DROPP = S.track("雨粒のプラック", "lead", patch="kfbDropPluck", volume=0.032, pan=-0.25, reverb=0.35, fx=[LP(6000), DL(0.75, 0.22, 0.32)])
MBOX = S.track("オルゴール（窓の灯）", "lead", patch="kfbMusicBox", volume=0.03, pan=0.25, reverb=0.45, fx=[LP(6500), {"type": "plate", "mix": 0.15}])
STAR = S.track("星のベル（分散和音）", "lead", patch="kfbOdinEtherealBells", volume=0.026, pan=0.3, reverb=0.45, fx=[LP(6500), DL(0.75, 0.2, 0.3)])
EP = [S.track(f"ガラスの電子ピアノ{i + 1}", "keys", patch="kfbDxGlassEp", volume=0.034, pan=-0.08, reverb=0.3, fx=[LP(4800), {"type": "plate", "mix": 0.1}]) for i in range(4)]
SCP = [S.track(f"しなる和音{i + 1}", "keys", patch="kfbScoopChord", volume=0.032, pan=0, reverb=0.25, duck=0.35, fx=[LP(6000)]) for i in range(4)]
PAD = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.02, pan=0, reverb=0.5, duck=0.25, fx=[LP(5000)]) for i in range(3)]
SUB = S.track("サブベース（低い正弦波）", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
RUB = S.track("ゴムのベース（ドロップ）", "bass", patch="kfbRubberBass", volume=0.032, pan=0, duck=0.2, fx=[LP(1800)])
CHOP = S.track("声のかけら", "lead", patch="kfbChopAh", volume=0.045, pan=0.18, reverb=0.25, fx=[DL(0.5, 0.15, 0.2)])
FX = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
CYM = S.track("シンバルの効果音（逆回し）", "guitar", patch="cymbalFx", volume=0.055, pan=0, modulate=False)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.035, pan=0, reverb=0.3)


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def broot(ch, lo=28):
    if "/" in ch: pc = PCX[ch.split("/")[1]]; return lo + ((pc - lo) % 12)
    return low_root(ch, lo)


def arp(tr, b, pat, center=76, up=True):
    v = sorted(voice(S.chords[b], center, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); tr.bar(b, grid(pat, lambda i: next(it)))


def rain(b, k=0):                                                     # 雨粒: 和音の音を、ばらばらの間で落とす
    v = sorted(voice(S.chords[b], 79, 4)); pats = ("x..x.....x...x..", "..x....x..x.....", "x.....x....x..x.", ".x...x....x...x.")
    it = iter([v[(j * 3 + k) % 4] for j in range(16)]); DROPP.bar(b, grid(pats[(b + k) % 4], lambda i: next(it)))


def swell(b, beats=2): CYM.bar(b, f"R:{4 - beats:g} C4:{beats:g}")


def bass(b, kind, i=0):
    ch = S.chords[b]; r = broot(ch); nx = broot(S.chords[min(b + 1, S.nb - 1)])
    ps = nx + 1 if nx < r else nx - 1 if nx > r else r + 7                         # 次の根音へ半音でつたう（涙のつたい）
    P = {"long": f"R:0.5 {N(r)}:2.5 {N(ps)}:1",                                  # キックのあとから入る
         "half": (f"{N(r)}:1.75! {N(r)}:0.25 {N(r + 12)}:0.75 {N(r + 7)}:0.75 {N(r)}:0.5", f"{N(r)}:1! R:0.5 {N(r)}:0.5 {N(r + 7)}:1 {N(ps)}:1")[i % 2],
         "drop": (f"{N(r)}:0.75! {N(r)}:0.75 {N(r + 12)}:0.5 R:0.25 {N(r)}:0.75! {N(r + 7)}:0.5 {N(r + 12)}:0.5",
                  f"{N(r)}:1.25! R:0.25 {N(r)}:0.5 {N(r + 10)}:0.75 {N(r + 12)}:0.75 {N(ps)}:0.5")[i % 2],
         "kime": f"{N(r)}:0.75! {N(r)}:0.75! {N(r)}:1! R:0.5 {N(r + 12)}:0.5! {N(ps)}:0.5",
         "drop2": (f"{N(r)}:0.75! {N(r)}:0.75 R:0.5 {N(r)}:0.5 {N(r + 12)}:0.5 {N(r + 7)}:0.5 {N(ps)}:0.5",
                   f"{N(r)}:1.5! R:0.5 {N(r + 7)}:0.5 {N(r + 12)}:0.5 R:0.5 {N(r)}:0.5")[i % 2]}[kind]
    SUB.bar(b, P)


# ================= ドラム（X 強い・x ふつう・o ゴースト）=================
DR = {
    "laid": ("X.........X.....", "........x.......", "x...x...x...x..."),
    "laid2": ("X.......x.......", "........x.....o.", "x...x...x.x.x..."),
    "half": ("X.........X.....", "........X.......", "x.x.x.x.x.x.x.x."),
    "half2": ("X.....X...X.....", "........X...o...", "x.x.x.x.x.x.xOx."),
    "full": ("X..X..X...X.....", "....X.......X...", "x.x.x.x.x.x.x.x."),
    "full2": ("X.....X.X.....x.", "....X..o....X...", "x.x.x.x.x.xOx.x."),
    "kime": ("X..X..X.....X...", "X..X..X.....X...", "................"),
}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxxxXXXXXXXX"[8:]; h = h[:8] + "." * 8
    elif fill == "tom": s = s[:12] + "...."; h = h[:12] + "...."; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.25 D3:0.25!")
    elif fill == "stop": k, s, h = k[:12] + "....", s[:12] + "....", h[:12] + "...."
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")
    elif kind == "kime": D.cym(b, "C2:0.75! C2:0.75! C2:1.5! R:1")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "始まり":                                     # 雨の夜の窓: 雨粒とオルゴール、口笛の「涙の粒」
        rain(b); chords(PAD, b, "x---------------", 64)
        if i % 4 == 0: mel(WH, b, TEAR)
        elif i % 4 >= 2: MBOX.bar(b, " ".join(f"{N(v)}:0.5" for v in (sorted(voice(ch, 80, 4))[::-1] if i % 4 == 2 else sorted(voice(ch, 80, 4)))) + " R:2")   # 口笛が休む間はオルゴールが答える
        chords(EP, b, "x-------x-------" if i >= 4 else "x---------------", 62)                                                  # 鳴りを切らさない
        if i >= 8: bass(b, "long")
        if i == 10: RIS.bar(b, "C4:8")
        if last: FX.bar(b, "C5:4"); D.set(b, "........X.X.X.X.", "............x.xX", NO)
    elif n in ("A1", "A2"):                               # ひとりの部屋: ゆれて、しゃくり上げる（低めの音域）
        if i % 2 == 0: mel(WH, b, AM[(i // 2) % 4])
        chords(EP, b, ("x-----x---x-----", "x-------x-x-----", "x-----x-----x---", "x---------x-x---")[i % 4], 62)
        if i % 4 == 3 or n == "A2": rain(b, i)
        if n == "A2" and i >= 8: arp(STAR, b, "x...x...x...x...", up=i % 2 == 0)
        bass(b, "half", i); dr(b, "laid" if i % 2 == 0 else "laid2", fill="tom" if i % 8 == 7 else None, crash=i == 0 and n == "A2")
    elif n in ("B1", "B2"):                               # こらえる: ゆれて、ソ♯をのばして、最後の1小節は休符で止める
        if i % 2 == 0: mel(WH, b, BM[i // 2])
        if not last:
            chords(EP, b, "x---x---x---x---" if i >= 4 else "x-------x-------", 62); chords(PAD, b, "x---------------", 62)
            bass(b, "long"); dr(b, "half" if i >= 4 else "laid2", fill="roll" if i == 6 else None)
            if i == 5: RIS.bar(b, "C4:8")
        else:                                              # 2拍目まで鳴らしてから、ふっと消える
            chords(SCP, b, "x-------........", 66); D.set(b, "X...............", NO, NO); swell(b, 2)
    elif n.startswith("ドロップ1"):                       # あふれる: しなる和音・声のかけら。ハーフタイム。4小節ごとにキメ
        j = i % 4
        if j == 0: mel(WH, b, TEAR)
        elif j == 2 and i % 8 == 2: mel(WH, b, ANS[(i // 8) % 2])
        if i % 8 == 6: CHOP.bar(b, CHOPS)
        if i % 8 == 7:                                     # キメ: 和音とドラムとベースがそろう
            chords(SCP, b, "x..x..x.....x---", 66); bass(b, "kime"); dr(b, "kime", fill=None)
            if last and n == "ドロップ1": swell(b, 2)
        else:
            chords(SCP, b, ("x-----x-----x---", "x-----x---x---x-", "x-----x-----x-x-", "x--x--x---x-----")[j], 66)
            bass(b, "drop", i); dr(b, "half" if j % 2 == 0 else "half2", fill="roll" if (last and n == "ドロップ1b") else None, crash=i % 8 == 0)
        RUB.bar(b, f"R:0.25 {N(broot(ch) + 12)}:0.75! R:0.5 {N(broot(ch) + 12)}:0.5 {N(broot(ch) + 19)}:0.5 R:0.5 {N(broot(ch) + 12)}:0.75 R:0.25") if i % 8 != 7 else None
        chords(PAD, b, "x---------------", 64) if j == 0 else None
        if i >= 8: arp(STAR, b, "x.x.x.x.x.x.x.x.", up=j % 2 == 0)
    elif n == "間":                                      # こぼれた涙が、ひとつずつ星になる（涙の粒を半分の速さで）
        if i in (0, 8): mel(WH, b, TEAR, k=2, t=-12 if i == 0 else 0)
        chords(PAD, b, "x---------------", 64); chords(EP, b, "x---------------", 60)                       # 鳴りを切らさない（場面の中で急に小さくしない）
        if i >= 2: MBOX.bar(b, " ".join(f"{N(v)}:0.5" for v in (sorted(voice(ch, 80, 4)) * 2)[:8]))
        if i >= 8: arp(STAR, b, "x...x...x...x..." if i < 12 else "x.x.x.x.x.x.x.x.")
        if i >= 12: bass(b, "long"); D.set(b, "X.......X.......", NO, "x.x.x.x.x.x.x.x." if i >= 14 else "x...x...x...x...")
    elif n == "ため":                                    # ためて、スネアがだんだん細かく、最後の1拍は止まる
        chords(PAD, b, "x---------------", 64); bass(b, "long")
        D.set(b, "X.......X.......", ("....x.......x...", "..x...x...x...x.", "x.x.x.x.x.x.x.x.", "xxxxxxxxXXXX....")[i], NO)
        if i == 0: RIS.bar(b, "C4:8")
        if i < 2: mel(WH, b, BM[3]) if i == 0 else None
        if i == 3: swell(b, 1); CHOP.bar(b, "D#6:0.5 R:0.5 D#6:0.5 R:0.5 D#6:0.25 D#6:0.25 D#6:0.25 D#6:0.25 R:1")
    elif n == "ドロップ2":                               # 涙のかずだけ星がふる: フルタイム、星の分散和音が全部に
        j = i % 8
        if j % 2 == 0: mel(WH, b, D2M[j // 2])
        if j == 5 and i >= 16: CHOP.bar(b, CHOPS)
        kime = j == 7 and i % 16 == 15
        chords(SCP, b, ("x-----x-----x---", "x--x--x---x-x---")[i % 2] if not kime else "x..x..x.....x---", 66)
        arp(STAR, b, "x.x.x.x.x.x.x.x.", up=i % 2 == 0)
        if i % 4 == 0: chords(PAD, b, "x---------------", 64)
        if i >= 16: rain(b, i)
        if kime: bass(b, "kime"); dr(b, "kime")
        else:
            bass(b, "drop2", i); RUB.bar(b, f"{N(broot(ch) + 12)}:0.5! R:0.25 {N(broot(ch) + 12)}:0.25 R:0.5 {N(broot(ch) + 19)}:0.5 {N(broot(ch) + 12)}:0.75! R:0.25 {N(broot(ch) + 22)}:0.5 R:0.5")
            dr(b, "full" if i % 2 == 0 else "full2", fill="tom" if j == 7 and not last else "stop" if last else None, crash=j == 0)
        if i == 15: swell(b, 2)
    elif n == "終わり":                                  # 雨がやんで空いっぱいの星: 音がひとつずつ抜けて、レ♯が残る
        if i < 4:
            if i % 2 == 0: mel(WH, b, TEAR) if i == 0 else MBOX.bar(b, " ".join(f"{N(v)}:0.5" for v in sorted(voice(ch, 80, 4))[::-1]) + " R:2")
            chords(EP, b, "x-------x-------", 62); arp(STAR, b, "x...x...x...x..."); bass(b, "long"); dr(b, "laid")
        elif i == 4: mel(WH, b, FIN); chords(PAD, b, "x---------------", 64); chords(EP, b, "x---------------", 62); bass(b, "long")
        elif i == 5: chords(EP, b, "x---------------", 62); bass(b, "long")
        elif i < 10:
            if i in (6, 8): arp(STAR, b, "x...x...x...x...")
            chords(PAD, b, "x---------------", 64) if i % 2 == 0 else None
            if i == 6: rain(b)
        if i == 9: MBOX.bar(b, "D#6:4")
        if i == 10: WH.bar(b, "R:2 E6:0.5! D#6:1.5")                                   # 最後の涙の粒
        if i == 11: WH.bar(b, "D#6:4")

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass・150・ロ長調（レ♯が真ん中の音）。人間の録音（口笛・1分30秒）の旋律の形を元に、聞きやすく作り直した旋律が主題。"
          "ミ→レ♯の半音の「涙の粒」と、ベースが ミ→レ♯→ド♯→ド と半音ずつ下がる和音。ドロップのキメ、Bの最後の止め。雨の夜の窓から始まり、こぼれた涙が星になって、最後はレ♯だけが残る。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="tight", human=0.25, kick=0.85)
import json as _jj; _js = _jj.load(open(sys.argv[1])); _js["rit"] = {"bar": S.nb - 3, "bars": 3, "to": 0.8}
_js.setdefault("drumMix", {}).setdefault("snare", {})["reverb"] = 0.25
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
