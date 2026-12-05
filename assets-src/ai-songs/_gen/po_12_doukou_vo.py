# PO 12「瞳孔ダイヤル」（仮）Pupil Dial — 重音テト（ウィスパー）のボカロ。Kawaii future bass。128（16分を少しはねる＝猫の足どり）。
#   イ短調（昼の細い目）⇄ イ長調（夜のまるい目）。最後のサビは変ロ長調。136小節・約4分15秒。
# 2026-12-05 人間「同じような感じでコンセプト猫の目で作ってください」（表に「OK」）
# しかけ: 猫の目は昼は細く夜はまるい。「猫の目のように変わる」は気まぐれのたとえ。→ A は短調（そっけない）、サビは同じ主音の長調（甘える）。
#   B はベースが F→G→A→B→C→C♯→D→E と登り、和音が短調から長調へ少しずつ開いていく（瞳がふくらむ）。
# この曲だけの音: まばたき（間奏で、全員が一瞬ずつ消えてすぐ戻る＋まぶたが閉じる「シャッ」）。前奏は鈴とつまびくプラックだけ。
# 歌詞: 曲名の言葉（瞳孔・ダイヤル）は歌わない。「っ」「ー」は使わない。陽だまり・横目・月・雨の窓などのたとえで書く。声はウィスパーで1曲通す。
# 調声（決まり 2026-12-05）: A は語尾を短く切って軽く、B は登る音をしゃくって強く、サビはのびをする音をしゃくってゆらす、落ちはそっと、最後のサビに 3度下のハモリ。
from kp10_lib import *
import os as _os, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("100", "doukou", "瞳孔ダイヤル（仮）", "Pupil Dial", 128, 4, "A", "minor", "Kawaii future bass（ボカロ・重音テト）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.28
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
VA = ["Am9", "Cmaj7", "Fmaj7#11", "E7sus4"] * 2 + ["Dm9", "Am9", "Bbmaj7", "E7sus4"] * 2
GO = ["Fmaj9", "Gadd9", "Am9", "Bm7", "Cmaj9", "C#m7", "Dmaj9", "E7sus4"]          # ベースが登り、短調から長調へ開く
CH = ["Dmaj9", "E7sus4", "C#m7", "F#m9", "Bm9", "Cmaj7#11", "Dmaj9", "E7sus4"]     # イ長調（♭Ⅲ の C で少しだけ昼の色が残る）
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("昼の目", 8, "intro", ["Am9", "Fmaj7#11", "Dm9", "E7sus4"] * 2)
scene("知らんぷり", 16, "verse", VA)
scene("ふくらむ", 8, "pre", GO)
scene("まるい目", 16, "chorus", CH * 2)
scene("まばたき", 8, "solo", ["Amaj9", "Cmaj7#11", "Dmaj9", "E7sus4"] * 2)
scene("気まぐれ", 16, "verse", VA)
scene("また開く", 8, "pre", GO)
scene("甘える", 16, "chorus", CH * 2)
scene("雨の窓", 8, "bridge", ["F#m9", "Dmaj9", "Bm9", "E7sus4"] * 2)
scene("まるいまま", 24, "chorus", [tp(c, 1) for c in CH] * 3)
scene("夜明け", 8, "outro", ["Am9", "Fmaj7#11", "Dm9", "E7sus4", "Am9", "Fmaj7#11", "Am9", "Am9"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 歌（テト・ウィスパー）=================
LYR = {
 "知らんぷり": ["ひなたのまどべで", "めをほそめる", "きみがよんでも", "しらんぷり", "ゆれるさきだけ", "へんじして", "よこめでいつも", "みてるのに",
            "ひるのわたしは", "つめたいふり", "なでるてのひら", "すりぬけて", "ほそいすきまから", "のぞいてる", "ほんとはね", "まだないしょ"],
 "ふくらむ": ["ゆうやけがとけて", "かげがのびて", "くろいまんなかが", "ふくらんでく", "つきがのぼれば", "もうかくせない", "まあるくなる", "よるのいろ"],
 "まるい目": ["まんまるのよるに", "あまえてみたい", "きみのひざのうえ", "まるくなる", "きまぐれなんて", "いわないで", "ひかりのかずだけ", "かわるのよ",
          "つきあかりのした", "のびをして", "すきをかくした", "ひとみがひらく", "よるがおわるまで", "そばにいて", "あさがきたなら", "またほそく"],
 "気まぐれ": ["きのうのことは", "わすれたふり", "ちがうひなたを", "さがしてる", "よばれるたびに", "そらをみる", "だけどみみだけ", "きみのほう",
           "あめのにおいに", "ひげがゆれる", "だれもしらない", "みちをゆく", "かえるばしょなら", "わかるのに", "すなおになれない", "ひるのめで"],
 "また開く": ["ほしがまたたいて", "まどがひかる", "くろいまんなかが", "ひろがりだす", "つきがのぼれば", "もうとめられない", "まあるくなる", "よるのいろ"],
 "雨の窓": ["あめのよるは", "まどべでひとり", "ぬれたがらすに", "うつるかお", "ほんとはね", "ひるもよるも", "きみだけを", "みてたんだ"]}
LYR["甘える"] = ["まんまるのよるに", "ないてみたい", "きみのうでのなか", "ねむるまで", "きまぐれだけど", "うそじゃない", "ひかりのかずだけ", "すきになる"] + LYR["まるい目"][8:]
LYR["まるいまま"] = LYR["まるい目"] + ["あさのひかりが", "さしこんでも", "このひとみだけは", "まるいまま", "きみのなまえを", "よべるまで", "まばたきしない", "よるのまま"]
CV = [["E4", "E4", "A4", "G4", "E4", "C4", "D4", "E4"], ["G4", "E4", "D4", "C4", "D4", "E4", "G4", "E4"],
      ["A4", "A4", "C5", "B4", "A4", "G4", "F4", "E4"], ["D4", "E4", "A4", "B4", "A4", "F#4", "E4", "E4"],
      ["C5", "B4", "A4", "E4", "G4", "A4", "B4", "A4"], ["G4", "G4", "E4", "C4", "E4", "G4", "B4", "G4"],
      ["F4", "A4", "C5", "E5", "C5", "B4", "A4", "B4"], ["A4", "B4", "D5", "B4", "A4", "F#4", "E4", "F#4"],
      ["D4", "F4", "A4", "C5", "A4", "F4", "E4", "E4"], ["E4", "G4", "A4", "B4", "C5", "B4", "A4", "G4"],
      ["D4", "F4", "Bb4", "A4", "F4", "D4", "F4", "A4"], ["B3", "D4", "E4", "A4", "B4", "A4", "E4", "E4"],
      ["A4", "A4", "C5", "D5", "C5", "A4", "F4", "E4"], ["C5", "B4", "A4", "G4", "E4", "G4", "A4", "B4"],
      ["Bb4", "A4", "F4", "D4", "F4", "A4", "Bb4", "A4"], ["B4", "A4", "E4", "D4", "E4", "A4", "B4", "B4"]]
CP = [["A3", "C4", "E4", "F4", "G4", "E4", "C4", "E4"], ["B3", "D4", "G4", "A4", "B4", "A4", "G4", "A4"],
      ["C4", "E4", "A4", "B4", "C5", "B4", "A4", "B4"], ["D4", "F#4", "A4", "B4", "D5", "B4", "A4", "F#4"],
      ["E4", "G4", "B4", "C5", "D5", "C5", "B4", "D5"], ["E4", "G#4", "B4", "C#5", "E5", "C#5", "B4", "E5"],
      ["F#4", "A4", "C#5", "D5", "E5", "D5", "C#5", "E5"], ["B4", "C#5", "D5", "B4", "E5"]]
CC = [["F#4", "A4", "C#5", "E5", "C#5", "A4", "F#4", "E5"], ["D5", "C#5", "B4", "A4", "B4", "C#5", "D5", "B4"],
      ["G#4", "G#4", "B4", "C#5", "E5", "C#5", "B4", "G#4"], ["A4", "C#5", "B4", "A4", "G#4"],
      ["D5", "C#5", "B4", "A4", "F#4", "A4", "B4", "C#5"], ["G4", "B4", "E5", "D5", "B4", "G4", "F#4", "G4"],
      ["F#4", "A4", "C#5", "E5", "D5", "C#5", "A4", "E5"], ["D5", "B4", "A4", "F#4", "E4", "F#4", "A4", "B4"],
      ["A4", "A4", "C#5", "E5", "D5", "C#5", "A4", "C#5"], ["B4", "C#5", "D5", "E5", "D5", "B4", "A4", "B4"],
      ["E5", "E5", "C#5", "B4", "G#4", "B4", "C#5", "B4"], ["C#5", "B4", "A4", "G#4", "A4", "B4", "C#5", "G#4"],
      ["F#4", "A4", "B4", "C#5", "D5", "E5", "D5", "C#5"], ["B4", "A4", "G4", "E4", "F#4", "G4", "B4", "B4"],
      ["A4", "C#5", "E5", "D5", "C#5", "A4", "C#5", "E5"], ["D5", "B4", "A4", "B4"]]
CB = [["A4", "G#4", "F#4", "E4", "F#4", "A4", "C#5", "A4"], ["F#4", "A4", "C#5", "E5", "C#5", "A4", "F#4", "E4"],
      ["D5", "C#5", "B4", "A4", "F#4", "A4", "B4", "C#5"], ["B4", "A4", "E4", "D4", "E4", "A4", "B4", "E4"],
      ["C#5", "B4", "A4", "G#4", "A4", "C#5", "E5", "C#5"], ["E5", "C#5", "A4", "F#4", "A4", "C#5", "E5", "E5"],
      ["D5", "C#5", "B4", "F#4", "A4", "B4", "C#5", "D5"], ["B4", "A4", "F#4", "E4", "F#4", "A4", "B4", "B4"]]
RH = {"stacc": {8: [0.5, 0.25, 0.25, 0.5, 0.5, 0.5, 0.5, 1], 7: ["R0.5", 0.5, 0.25, 0.25, 0.5, 0.5, 0.5, 1], 6: ["R0.5", 0.5, 0.5, 0.5, "R0.5", 0.5, 0.5, 0.5],
                5: [0.5, 0.5, "R0.5", 0.5, 0.5, 1.5], 4: [0.5, 0.5, "R0.5", 0.5, 2], 3: ["R1", 0.5, 0.5, 2]},     # A: 猫の足どり（短く切って、間で止まる）
      "rise": {8: [0.25, 0.25, 0.5, 0.5, 0.5, 0.5, 0.5, 1], 7: ["R0.5", 0.25, 0.25, 0.5, 0.5, 0.5, 0.5, 1], 6: ["R1", 0.25, 0.25, 0.5, 0.5, 0.5, 1],
               5: ["R1", 0.5, 0.5, 0.5, 0.5, 1], 4: [0.5, 0.5, 1, 2], 3: [1, 1, 2]},                                  # B: 前のめりに登る
      "cat": {8: [0.75, 0.25, 0.5, 0.5, 0.75, 0.25, 0.5, 0.5], 7: ["R0.25", 0.25, 0.5, 0.75, 0.25, 0.5, 0.5, 1], 6: ["R0.25", 0.25, 0.5, 0.75, 0.25, "R0.5", 0.5, 1],
              5: [0.75, 0.25, 0.5, 0.5, 2], 4: [0.75, 0.25, "R0.5", 0.5, 2], 3: [0.75, 0.25, 3]},                    # サビ: 付点ではねて、のびをする
      "slow": {8: [0.5] * 8, 7: [1, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5], 6: [1, 0.5, 0.5, 0.5, 0.5, 1], 5: [1, 0.5, 0.5, 1, 1], 4: [1, 0.5, 0.5, 2], 3: [1, 1, 2]}}
def nmor(w): return len(morae(w)) if w else 0
def vline(contour, words, style):
    n = nmor(words); ps = contour[:n - 1] + [contour[-1]] if n <= len(contour) else contour + [contour[-1]] * (n - len(contour))
    out = []; k = 0
    for r in RH[style][n]:
        if isinstance(r, str): out.append(f"R:{r[1:]}")
        else: out.append(f"{ps[k]}:{r:g}" + ("_" if r >= 2 else "")); k += 1
    return " ".join(out)
def sing(b, contour, words, style, t=0, stop=False):
    if not words: return
    line = vline(contour, words, style)
    if stop:
        toks = line.split(); p, d = toks[-1].split(":"); L = float(d.rstrip("_"))
        if L > 1: toks[-1] = f"{p}:1!"; toks.append(f"R:{L - 1:g}")
        line = " ".join(toks)
    ln = " ".join(x if x.startswith("R") else f"{N(midi(x.split(':')[0]) + t)}:{x.split(':', 1)[1]}" for x in line.split())
    V.bar(b, ln); LY.bar(b, ln, words)

def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s, t=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t) for x in s.split()))

# ================= 音色（伴奏は 0.9 倍・歌をなぞるリードは入れない）=================
MAL = S.track("デジタルの木琴（前奏・間奏・終わりの旋律）", "keys", patch="kfbDigiMallet", volume=0.05, pan=-0.1, reverb=0.3, fx=[LP(6000), DL(0.75, 0.16, 0.25)])
BELL = S.track("猫の鈴", "keys", patch="kfbBrightBells", volume=0.03, pan=0.3, reverb=0.35, fx=[LP(7000)])
SNAP = S.track("つまびくプラック", "keys", patch="kfbSnapPluck", volume=0.04, pan=-0.3, reverb=0.25, fx=[LP(5500), DL(0.5, 0.12, 0.2)])
KEYS = [S.track(f"アナログの鍵盤（和音）{i + 1}", "keys", patch="kfbAnalogKeys", volume=0.028, pan=(-0.25, 0.25, 0.0)[i], reverb=0.28, fx=[LP(5000)]) for i in range(3)]
SCOOP = [S.track(f"すくい上げる和音{i + 1}", "pad", patch="kfbScoopChord", volume=0.025, pan=(-0.4, 0.4, 0.0)[i], reverb=0.3, duck=0.45, fx=[LP(5500)]) for i in range(3)]
SHIM = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.02, pan=(-0.45, 0.45, 0.0)[i], reverb=0.4, duck=0.35, fx=[LP(5000)]) for i in range(3)]
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.048, pan=(-0.1, 0.0, 0.1, 0.05)[i], reverb=0.38) for i in range(4)]
CHOP = S.track("声のかけら（チョップ）", "lead", patch="kfbChopAh", volume=0.036, pan=-0.2, reverb=0.28, fx=[LP(5500), DL(0.5, 0.12, 0.2)])
PLK = S.track("矩形波のプラック（ピロピロピーン）", "lead", patch="kfbSquarePluck", volume=0.028, pan=0.3, reverb=0.25, fx=[LP(5500), DL(0.75, 0.22, 0.3)])
RUB = S.track("ゴムのように弾むベース", "bass", patch="kfbRubberBass", volume=0.045, pan=0, duck=0.25, fx=[LP(2600)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.05, pan=0, duck=0.3)
BLINK = S.track("まばたき（まぶたが閉じる「シャッ」）", "pad", patch="kfbFilterDive", volume=0.035, pan=0.0, reverb=0.2)
IMP = S.track("インパクト", "impactHit", volume=0.045, pan=0.0, reverb=0.35)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.028, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.033, pan=0, reverb=0.3, modulate=False)
KFX = S.track("かわいい効果音（きらめき）", "guitar", patch="kawaiiFx", volume=0.026, pan=0.15, reverb=0.3, modulate=False)
V = Voice(S, vol=0.17, delay=0.16, bright=0.0, patch="kfbSineLead", low=False)


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def broot(ch, lo=28): return low_root(ch, lo)
def pluck(b, pat="x..x..x...x.x..."):
    v = sorted(voice(S.chords[b], 72, 4)); it = iter((v + v[::-1][1:3]) * 6); SNAP.bar(b, grid(pat, lambda i: next(it)))
def piro(b):
    v = sorted(voice(S.chords[b], 79, 4)); up = v + [m + 12 for m in v]
    PLK.bar(b, "R:2 " + " ".join(f"{N(m)}:0.25" for m in up[:8]))
def chop(b):
    v = sorted(voice(S.chords[b], 76, 4)); CHOP.bar(b, f"R:2.5 {N(v[-1])}:0.25' {N(v[-2])}:0.25' {N(v[-1])}:0.5 R:0.5")
def jingle(b, at=0.0):                                                  # 猫の鈴: こまかくふるえる 2 音
    hi = 96; s = (f"R:{at:g} " if at else "") + f"{N(hi)}:0.125 {N(hi - 3)}:0.125 {N(hi)}:0.125 {N(hi - 3)}:0.125 {N(hi)}:0.5"
    BELL.bar(b, s + (f" R:{4 - at - 1:g}" if 4 - at - 1 > 0 else ""))
def piano(b, kind):
    ch = S.chords[b]; r = broot(ch, 38); v = sorted(voice(ch, 64, 3))
    if kind == "lh": PIANO[0].bar(b, f"{N(r)}:1.5 {N(r + 7)}:0.5 {N(r + 12)}:1 {N(r + 7)}:1")
    elif kind == "lr":
        PIANO[0].bar(b, f"{N(r)}:1.5 {N(r + 12)}:0.5 R:0.5 {N(r + 7)}:0.5 {N(r + 12)}:1")
        [PIANO[1 + j].bar(b, f"R:0.5 {N(v[j])}:0.5' R:0.75 {N(v[j])}:0.25' R:0.5 {N(v[j])}:1.5") for j in range(3)]
    elif kind == "wide": PIANO[0].bar(b, f"{N(r)}:4"); [PIANO[1 + j].bar(b, f"R:{0.25 * j + 0.25:g} {N(v[j])}:{3.75 - 0.25 * j:g}") for j in range(3)]
def bass(b, kind):
    ch = S.chords[b]; r = broot(ch)
    if kind == "cat":                                                  # 猫の足どり: 弾んで、休む
        RUB.bar(b, f"{N(r)}:0.75! R:0.25 {N(r + 12)}:0.25' R:0.75 {N(r)}:0.5 R:0.5 {N(r + 7)}:0.25' R:0.25 {N(r + 12)}:0.25' R:0.25"); return
    if kind == "chorus":
        SUB.bar(b, f"{N(r)}:2! R:0.5 {N(r)}:1 R:0.5"); RUB.bar(b, f"R:2.5 {N(r + 12)}:0.25' R:0.25 {N(r + 7)}:0.5 {N(r + 12)}:0.5"); return
    if kind == "pre": SUB.bar(b, f"{N(r)}:1 R:0.5 {N(r)}:1 R:0.5 {N(r)}:1"); return
    SUB.bar(b, f"{N(r)}:4")


DR = {"paw": ("X.....X...X.....", "....X.......X...", "x.x.x.x.x.x.x.x."),            # 猫の足どり（はねは swing で）
      "paw2": ("X..X..X...X..X..", "....X.......X..x", "x.xxx.x.x.xxx.x."),
      "chorus": ("X.....X...X.....", "....X.......X...", "..x...x...x...x."),
      "chorus2": ("X.....X.X.X..X..", "....X..x....X...", "x.x.x.x.x.x.xxxx"),
      "pre": ("X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "build": ("X...X...X...X...", "x.x.x.x.xxxxXXXX", NO),
      "blink": ("X.....X.....X...", "....X.......X...", "x.x.x.x.....x.x."),            # 3拍めはまばたき（全員が消える）
      "half": ("X.........X.....", "........X.......", "x...x...x...x...")}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    elif fill == "stop": k, s, h = k[:8] + "........", s[:8] + "........", h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")

DAY = ["R:0.5 A5:0.25 C6:0.25 R:0.5 E6:0.5' R:1 D6:0.25 C6:0.25 A5:0.5", "R:1 G5:0.25 A5:0.25 R:0.5 C6:1 R:1",          # 昼の目: はねる短い旋律（細い目）
       "R:0.5 F5:0.25 A5:0.25 R:0.5 D6:0.5' R:1 C6:0.25 A5:0.25 F5:0.5", "E5:2 R:2"]
NIGHT = ["R:0.5 A5:0.5 C#6:0.5 E6:1.5 R:1", "R:0.5 G5:0.5 B5:0.5 E6:1 D6:0.5 R:1",                                   # まばたき: 長調の旋律（まるい目）
         "R:0.5 F#5:0.5 A5:0.5 E6:1.5 R:1", "R:0.5 E5:0.5 A5:0.5 B5:2.5"]

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "昼の目":                                    # 鈴とつまびくプラックだけ → 5小節めから木琴の旋律と足どり
        jingle(b, 0.0 if i % 2 == 0 else 2.0); pluck(b, "x..x......x....." if i < 4 else "x..x..x...x.x...")
        if i >= 4: put(MAL, b, DAY[i % 4]); RUB.bar(b, f"{N(broot(ch))}:0.5 R:3.5") if i % 2 == 0 else None; D.set(b, "X.........X.....", NO, "x.x.x.x.x.x.x.x.")
        held(SHIM, b, 60, "?:4"); SUB.bar(b, f"{N(broot(ch))}:4") if i >= 2 else None
        if i in (2, 3): put(MAL, b, DAY[i % 4])
        if last: REV.bar(b, "R:2 C4:2")
    elif kd == "verse":                                  # A: 昼の細い目。語尾を短く切る。足どりのベース
        two = n == "気まぐれ"
        sing(b, CV[i], LYR[n][i], "stacc")
        pluck(b, "x..x..x...x.x..." if i % 2 == 0 else "x.....x..x..x...")
        chords(KEYS, b, ("x..x....x.......", "x.....x...x..x..")[i % 2], 62)
        if i >= 8 or two: held(SHIM, b, 60, "?:4")
        if i % 4 == 3: jingle(b, 2.0)
        if two and i % 4 == 1: chop(b)
        piano(b, "lh") if two else None
        bass(b, "cat"); dr(b, "paw2" if two else "paw", crash=i in (0, 8), fill="roll" if i in (7, 15) else None)
    elif kd == "pre":                                    # B: 瞳がふくらむ。和音が開いていく。最後の 2 拍は全員止める
        sing(b, CP[i], LYR[n][i], "rise", stop=last); held(SHIM, b, 62, "?:4<" if not last else "?:2 R:2")
        chords(KEYS, b, "x.x.x.x.x.x.x.x." if not last else "x.x.x.x.........", 64)
        if last: SUB.bar(b, f"{N(broot(ch))}:1! {N(broot(ch))}:1 R:2")
        else: bass(b, "pre"); piano(b, "lh")
        dr(b, "build" if i >= 6 else "pre", fill="stop" if last else None)
        if i == 4: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:3 C4:1")
    elif kd == "chorus":                                 # サビ: 夜のまるい目（長調）。のびをするように
        t = 1 if n == "まるいまま" else 0; j = i % 8; big = n != "まるい目"
        sing(b, CC[i % 16], LYR[n][i], "cat", t); chords(SCOOP, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66)
        held(SHIM, b, 66, "?:4" if j % 4 == 0 else "R:0.5 ?:3.5<"); piano(b, "lr")
        if j % 2 == 1: chop(b)
        if j in (3, 7): piro(b)
        if j == 5: jingle(b, 3.0)
        bass(b, "chorus"); dr(b, "chorus2" if big else "chorus", crash=j == 0, fill="roll" if j == 7 and not last else ("stop" if last and n != "まるいまま" else None))
        if i == 0: IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3")
        if j == 3:                                        # 4小節めの最後の拍は全員で止める（間）
            D.set(b, D.K[b][:12] + "....", D.S[b][:12] + "....", D.H[b][:12] + "....")
            held(SHIM, b, 66, "?:3 R:1"); chords(SCOOP, b, "x..x..x.x..x....", 66); r_ = broot(ch); SUB.bar(b, f"{N(r_)}:2! R:0.5 {N(r_)}:0.5 R:1"); RUB.bar(b, "R:4")
        if last and n != "まるいまま": REV.bar(b, "R:3 C4:1")
    elif kd == "solo":                                   # まばたき: 3拍めで全員が一瞬消える（まぶたが閉じる「シャッ」）→ すぐ戻る
        put(MAL, b, NIGHT[i % 4]); v = sorted(voice(ch, 64, 3))
        for j_, tr in enumerate(SCOOP): tr.bar(b, f"{N(v[j_])}:2 R:0.5 {N(v[j_])}:1.5")
        BLINK.bar(b, "R:1.5 C5:0.5 R:2"); RUB.bar(b, f"{N(broot(ch))}:1.5! R:1 {N(broot(ch) + 12)}:0.5' {N(broot(ch))}:1")
        dr(b, "blink", crash=i in (0, 4), fill="roll" if last else None)
        if i % 2 == 1: chop(b)
        if i in (3, 7): piro(b)
    elif kd == "bridge":                                 # 雨の窓: ピアノと歌だけ（後半からパッド）
        sing(b, CB[i], LYR[n][i], "slow"); piano(b, "wide" if i < 4 else "lr")
        if i >= 4: held(SHIM, b, 60, "?:4"); SUB.bar(b, f"{N(broot(ch))}:4")
        if i == 4: RIS.bar(b, "D4:16")
        if i >= 6: dr(b, "half", fill="roll" if last else None)
        if last: D.set(b, D.K[b][:8] + "........", D.S[b][:8] + "....XxXX", NO); REV.bar(b, "R:2 C4:2")
    elif kd == "outro":                                  # 夜明け: 短調に戻って目が細くなる。最後は鈴ひとつ
        if i < 6: put(MAL, b, DAY[i % 4]); pluck(b, "x..x......x....."); held(SHIM, b, 60, "?:4"); piano(b, "wide") if i % 2 == 0 else None
        if i < 4: D.set(b, "X.........X.....", NO, "x...x...x...x...")
        if i == 6: held(SHIM, b, 60, "?:3 R:1"); PIANO[0].bar(b, f"{N(broot(ch, 38))}:4")
        if i == 7: jingle(b, 0.0)

S.fade_out = 0
S.desc = ("仮: ボカロ（重音テト・ウィスパー）。Kawaii future bass・128（猫の足どりではねる）。猫の目: A はイ短調（昼の細い目・知らんぷり）、"
          "サビはイ長調（夜のまるい目・甘える）。B は瞳がふくらむように和音が開く。間奏はまばたき（全員が一瞬消える）。最後のサビは変ロ長調。"
          "夜明けに短調へ戻り、鈴ひとつで終わる。調声あり。自作")
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "whisper", gains={"昼の目": 1.8, "知らんぷり": 0.8, "ふくらむ": 1.0, "まるい目": 2.7, "まばたき": 2.2, "気まぐれ": 1.0,
                                             "また開く": 1.2, "甘える": 2.9, "雨の窓": 2.0, "まるいまま": 3.1, "夜明け": 2.0},
     swing=0.14, feel="tight", human=0.3, kick=0.9)
if VOCAL:                                                              # 調声（決まり 2026-12-05）
    from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    path = sys.argv[1]; backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":                                                  # A: ささやくように軽く。裏の短い音は弱く、句の終わりはのばさず切る（そっけない）
            if L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1 and not up: mk += "\\"
        elif k == "pre":                                                  # B: 登る長い音はしゃくって強く
            if L_ >= 1 and up: mk += "!/"
            elif x["head"]: mk += "!"
        elif k == "chorus":                                               # サビ: のびをする（跳び上がる）音はしゃくって強く、のばしはゆらす
            if L_ >= 0.75 and x["prev"] is not None and x["midi"] >= x["prev"] + 3: mk += "!/"
            elif x["head"]: mk += "!"
            elif L_ <= 0.25: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":                                               # 雨の窓: そっと。のばしは長めにゆらす
            mk = mk.replace("/", "") + "?" + ("~" if L_ >= 1 else "")
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 7, "pre": 12, "chorus": 20, "bridge": 12, "outro": 8, "intro": 8, "solo": 8},
                 scoop=0.12, slash=0.45, vib_min_beats=1.25, vib_start=0.4, auto=0.55, breaths=0.0, head_fade=0.06)
    base = {"verse": -0.16, "pre": -0.02, "chorus": 0.1, "bridge": -0.3}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ == "pre" else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="whisper")                        # 1曲通してウィスパーの声
    harmony(path, S, [("甘える", 8, 16, Key("A", "major", 4)), ("まるいまま", 0, 24, Key("Bb", "major", 4))], steps=2, vol=0.3)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
