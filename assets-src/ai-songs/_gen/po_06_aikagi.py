# PO 06「合鍵」（仮）The Spare Key — 重音テト（クリア）のボカロ。Kawaii future bass。160・変ホ短調（最後のサビはホ短調）。台本はヘ短調で書いて、仕上げで2半音下げる。約4分。
# 2026-12-04 人間「ボカロ曲で寝盗られ曲を作りましょう。苦しむ男の姿の曲。kawaii future base で、泣き叫ぶ姿、テンポは160。場面展開でいっきに盛り上がるサビを入れて。」
# 物語（男の目線）: 知らない甘い香り・伏せたままの画面・窓の下のふたつの影。それでも好きで、こわれるのがこわくて何も言えない。泣き叫んで、それでも待つ。
#   直接的な言葉や性的な言葉は使わず、香り・画面・冷たい鍵・ふたりぶんの歯ブラシで表す。
# 歌詞の決まり: 「っ」「ー」は使わない。曲名（合鍵）は歌わない。1曲通して同じ声（クリア）。伴奏は 0.9 倍。歌をなぞるリードは入れない。
# 形: くじ（form_dice.py --skeleton 1218 260 160）を元に、人間の指定「場面展開でいっきに盛り上がるサビ」＝ 叫ぶ → 1小節の無音 → 半音上がって全員がいっせいに。
# 旋律の芯（くじ）: 同じ2音をゆらしてから、5度上へ跳ぶ（サビ「かえしてよ」）。崩し: 芯をさかさま・16分の分散和音でかけ上がる・6度以上跳び上がってのばす。
# 終わり方（くじ）: 始まりと同じ音（ピアノとグリッチ）にもどって終わる。
# 似た曲との区別: 涙のかずだけ星がふる（150・ロ長調・インスト・録音から）とは、歌・調・テンポ・物語・始まり方が別。
from kp10_lib import *
import os as _os, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("100", "aikagi", "合鍵（仮）", "The Spare Key", 160, 4, "F", "minor", "Kawaii future bass（ボカロ・重音テト）")
S.kit = "electro"; S.flags = S.flags + " --space hall --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(c) if k == 0 else NAMES[(PCX[c] + n) % 12] for k, c in enumerate(ch.split("/")))
VA = ["Fm9", "Dbmaj7", "Bbm9", "C7sus4"]
VB = ["Bbm9", "C7sus4", "Dbmaj7", "Eb", "Bbm9", "C7sus4", "Dbmaj7", "C7"]
CH = ["Dbmaj7", "Eb", "Cm7", "Fm9", "Bbm9", "C7sus4", "Dbmaj7", "C7"]
QU = ["Bbm9", "Fm9", "Dbmaj7", "C7sus4"]
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("前奏", 12, "intro", CH + ["Fm9", "Fm9", "Dbmaj7", "C7"])
scene("A1", 16, "verse", VA * 4)
scene("B1", 8, "pre", VB)
scene("サビ1", 16, "chorus", CH * 2)
scene("間奏", 16, "drop", CH * 2)
scene("A2", 16, "verse", VA * 4)
scene("B2", 8, "pre", VB)
scene("サビ2", 16, "chorus", CH * 2)
scene("落ちる", 12, "bridge", QU * 3)
scene("叫ぶ", 8, "break", ["Bbm9", "C7sus4", "Dbmaj7", "Eb", "Bbm9", "C7", "C7", "C7"])
scene("最後のサビ", 24, "chorus", [tp(c, 1) for c in CH] * 3)
scene("終わり", 8, "outro", [tp(c, 1) for c in ["Fm9", "Fm9", "Dbmaj7", "Dbmaj7", "Bbm9", "C7sus4", "Fm9", "Fm9"]])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 歌の旋律（拍の数＝歌詞の数）=================
A1L = [("ゆびさきに", "のこるのは"), ("しらないあまい", "かおりだけ"), ("ふせたままの", "ひかるがめん"), ("ねむれないよ", "ひとりきり"),
       ("おやすみの", "そのあとで"), ("だれのとなり", "わらうの"), ("つめたいかぎ", "にぎりしめ"), ("ぼくはまだ", "まつだけで")]
A2L = [("まどのした", "ふたつのかげ"), ("がいとうが", "てらしてた"), ("ぼくにむけた", "えがおより"), ("ずいぶんやさしい", "かおしてた"),
       ("ゆびわのあと", "かくしたね"), ("きづかない", "ふりをした"), ("こわれるのが", "こわくてさ"), ("なにもいえず", "たちつくす")]
B1L = ["しんじてた", "しんじたい", "うそならば", "いいのにね", "こわれそうな", "このへやで", "きみのこえ", "さがしてる"]
B2L = ["わかるのに", "わからない", "ゆるせない", "すきなのに", "なみだのあじ", "にがいんだ", "きみのなを", "よんでいる"]
C1 = ["かえしてよ", "あのひびを", "なきさけぶ", "こえはもう", "とどかない", "よるのそこ", "ちぎれたあいが", "いたむの"]
C1b = ["どうしてさ", "ぼくはどこ", "ほどけてく", "ゆびのいと", "だきしめた", "ぬくもりは", "ほかのだれかのもの", "いやだよ"]
C2b = ["ほほえんで", "ぼくのまえで", "むかしみたいに", "もういちど", "ねがうほど", "みじめだね", "それでもきみが", "すきだよ"]
CX = ["さよならを", "いえなくて", "このむねに", "のこるきず", "いつまでも", "ぼくはまだ", "きみをまつ", "ばかだね"]
QL = [("しずかなへや", "なにもない"), ("ふたりぶんの", "はぶらしが"), ("ひとつだけ", "のこされて"), ("ばかみたいに", "みつめてる"),
      ("ねえきみは", "いまどこで"), ("だれのうでで", "ねむるの")]
SL = ["もうなにも", "みたくない", "こころごと", "つぶれそう", "さけんでも", "かえらない", "あ", ""]

# A: 低い音から6度跳ぶ（1小節め）→ 落ち着く（2小節め）。Fm9・Bbm9（1小節め）／Dbmaj7・C7sus4（2小節め）
AF = {5: "R:1 C4:0.5 C4:0.5 Ab4:1 G4:0.5 F4:0.5", 6: "R:0.5 C4:0.5 C4:0.5 Ab4:1 G4:0.5 F4:0.5 Eb4:0.5",
      7: "R:0.5 C4:0.5 C4:0.5 Ab4:0.5 Bb4:0.5 G4:0.5 F4:0.5 Eb4:0.5", 8: "C4:0.5 C4:0.5 Ab4:0.5 Bb4:0.5 G4:0.5 F4:0.5 Eb4:0.5 F4:0.5"}
AS = {"Dbmaj7": {4: "Eb4:1 F4:0.5 Ab4:0.5 F4:2", 5: "Eb4:0.5 F4:0.5 G4:0.5 Ab4:0.5 F4:2", 6: "Eb4:0.5 F4:0.5 G4:0.5 Ab4:0.5 Bb4:0.5 Ab4:1.5"},
      "C7sus4": {4: "F4:1 G4:0.5 Bb4:0.5 C5:2", 5: "Bb4:0.5 C5:0.5 F4:0.5 G4:0.5 C5:2", 6: "Bb4:0.5 C5:0.5 Bb4:0.5 G4:0.5 F4:0.5 G4:1.5"}}
BMEL = {0: {5: "R:0.5 F4:0.5 Ab4:0.5 Bb4:0.5 Db5:1 C5:1", 6: "R:0.5 F4:0.5 Ab4:0.5 Bb4:0.5 Db5:0.5 F5:1 Eb5:0.5"},
        1: {5: "R:0.5 G4:0.5 Bb4:0.5 C5:0.5 F5:1 Eb5:1"},
        2: {5: "R:0.5 Ab4:0.5 C5:0.5 Db5:0.5 F5:1 Eb5:1", 6: "R:0.5 Ab4:0.5 C5:0.5 Db5:0.5 F5:0.5 G5:1 Eb5:0.5"},
        3: {5: "R:0.5 Bb4:0.5 Eb5:0.5 F5:0.5 G5:1 F5:1"},
        7: {5: "R:0.5 G4:0.5 C5:0.5 E5:0.5 G5:1.5! F5:0.5"}}
# サビ（1小節に1つの句）: 芯「同じ2音をゆらして5度上へ跳ぶ」と、16分のかけ上がり・6度の跳び上がり
CM = {(0, 5): "Ab4:0.5 Bb4:0.5 Ab4:0.5 Eb5:1.5! Db5:1",
      (1, 5): "G4:0.5 Bb4:0.5 Eb5:0.5 F5:1.5! Eb5:1", (1, 6): "G4:0.5 Bb4:0.5 Eb5:0.5 F5:0.5 G5:1.5! F5:0.5",
      (2, 5): "C5:0.5 Db5:0.5 C5:0.5 G5:1.5! F5:1", (2, 7): "C5:0.5 Db5:0.5 C5:0.5 G5:0.5 F5:0.5 Eb5:0.5 C5:1",
      (3, 5): "Eb5:0.5 C5:0.5 Ab4:0.5 G4:1 F4:1.5",
      (4, 5): "Ab4:0.25 Db5:0.25 F5:0.5 Eb5:1.5! Db5:1.5",
      (5, 5): "C5:0.5 Bb4:0.5 C5:0.5 G5:2! F5:0.5",
      (6, 7): "F5:0.5 Eb5:0.5 Db5:0.5 C5:0.5 Ab4:0.5 Bb4:0.5 C5:1", (6, 9): "F5:0.5 Eb5:0.5 Db5:0.5 C5:0.5 Db5:0.5 Eb5:0.5 F5:0.25 Eb5:0.25 Db5:0.5",
      (6, 5): "Ab4:0.5 Bb4:0.5 Ab4:0.5 Eb5:1.5! Db5:1",
      (7, 4): "E5:0.5 F5:0.5 G5:2! E5:1"}
QF = {6: "R:1 F4:0.5 Ab4:0.5 C5:0.5 Bb4:0.5 Ab4:0.5 F4:0.5", 5: "R:1.5 F4:0.5 Ab4:0.5 C5:0.5 Bb4:0.5 Ab4:0.5"}
QS = {5: "G4:0.5 Ab4:0.5 F4:0.5 Eb4:0.5 F4:2", 4: "G4:0.5 Ab4:0.5 G4:1 F4:2"}
SM = ["F4:0.5 Ab4:0.5 Bb4:0.5 Db5:0.5 C5:2", "C5:0.5 Bb4:0.5 C5:0.5 F5:0.5 Eb5:2", "Ab4:0.5 C5:0.5 Db5:0.5 F5:0.5 Eb5:2",
      "Bb4:0.5 Eb5:0.5 F5:0.5 G5:0.5 F5:2", "Db5:0.5 F5:0.5 Ab5:1.5! G5:0.5 F5:1", "C5:0.5 E5:0.5 G5:2! F5:0.5 E5:0.5", "G5:4!", "R:4"]


def nmor(w): return len(morae(w)) if w else 0
def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def vo(b, line, words, t=0):
    if not words: return
    assert abs(beats(line) - 4) < 1e-3, (b, line)
    ln = " ".join(tok(x, t) for x in line.split()); V.bar(b, ln); LY.bar(b, ln, words)
def put(tr, b, s, t=0, o=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s)
    tr.bar(b, " ".join(tok(x, t + 12 * o) for x in s.split()))


# ================= 音色（伴奏は 0.9 倍・歌をなぞるリードは入れない）=================
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.06, pan=(-0.1, 0.0, 0.1, 0.05)[i], reverb=0.35) for i in range(4)]
GLT = S.track("グリッチ（こわれた着信）", "guitar", patch="kawaiiFx", volume=0.035, pan=0.15, reverb=0.25, modulate=False)
HOOKS = S.track("前奏・間奏のシンセ（歌のない所だけ）", "lead", patch="kfbDreamLead", volume=0.07, pan=0.0, reverb=0.25, fx=[LP(6000), DL(0.75, 0.14, 0.24)])
SAW = [S.track(f"ふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.024, pan=(-0.45, 0.45, 0.0)[i], reverb=0.32, duck=0.4, fx=[LP(5500)]) for i in range(3)]
SCP = [S.track(f"しなる和音{i + 1}", "keys", patch="kfbScoopChord", volume=0.026, pan=(-0.3, 0.3, 0.0)[i], reverb=0.25, duck=0.4, fx=[LP(6000)]) for i in range(3)]
PLK = S.track("矩形波のプラック（かけ上がり）", "lead", patch="kfbSquarePluck", volume=0.036, pan=0.3, reverb=0.22, fx=[LP(6000), DL(0.75, 0.22, 0.3)])
PAD = [S.track(f"暗いパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.02, pan=(-0.3, 0.3, 0.0)[i], reverb=0.45, fx=[LP(5000)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.058, pan=0, duck=0.3)
FMB = S.track("FM ベース", "bass", patch="kfbFmBass", volume=0.042, pan=0, duck=0.25, fx=[LP(2200)])
IMP = S.track("インパクト", "impactHit", volume=0.05, pan=0.0, reverb=0.4)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.032, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
CYM = S.track("シンバルの効果音（逆回し）", "guitar", patch="cymbalFx", volume=0.045, pan=0, modulate=False)
V = Voice(S, vol=0.17, delay=0.16, bright=0.0, patch="kfbSineLead", low=False)


def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def chords(tr, b, pat, c): chord_tracks(S, tr, b, pat, c)
def broot(ch, lo=29): return low_root(ch.split("/")[0], lo)
def piano(b, kind):
    """ピアノ: 左手（根音とオクターブ）と右手（和音）"""
    ch = S.chords[b]; r = broot(ch, 36); v = sorted(voice(ch, 64, 3))
    if kind == "ballad": PIANO[0].bar(b, f"{N(r)}:2 {N(r + 7)}:1 {N(r + 12)}:1"); [PIANO[1 + j].bar(b, f"R:1 {N(v[j])}:1 R:0.5 {N(v[j])}:1.5") for j in range(3)]
    elif kind == "drive": PIANO[0].bar(b, f"{N(r)}:1 {N(r + 12)}:0.5 {N(r)}:1 {N(r + 12)}:0.5 {N(r + 7)}:1"); [PIANO[1 + j].bar(b, f"{N(v[j])}:0.75 {N(v[j])}:0.75 {N(v[j])}:0.5 R:0.5 {N(v[j])}:0.75 {N(v[j])}:0.75") for j in range(3)]
    elif kind == "sparse": PIANO[0].bar(b, f"{N(r)}:4"); [PIANO[1 + j].bar(b, f"R:2 {N(v[j])}:2") for j in range(3)]
def arp(b, up=True, pat="x.x.x.x.x.x.x.x."):
    v = sorted(voice(S.chords[b], 80, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); PLK.bar(b, grid(pat, lambda i: next(it)))
def bass(b, kind):
    r = broot(S.chords[b])
    if kind == "hold": SUB.bar(b, f"{N(r)}:4"); return
    if kind == "drop":
        SUB.bar(b, f"{N(r)}:1.5! {N(r)}:0.5 R:0.5 {N(r)}:0.5 {N(r + 7)}:1")                  # 合鍵だけの形: のばして、すすり泣くように2つ押す
        FMB.bar(b, f"R:0.25 {N(r + 12)}:0.25' R:0.5 {N(r + 12)}:0.5' R:0.25 {N(r + 19)}:0.25' R:0.5 {N(r + 12)}:0.25' {N(r + 12)}:0.25' R:0.5 {N(r + 24)}:0.5'"); return
    if kind == "verse": SUB.bar(b, f"{N(r)}:3 R:0.5 {N(r - 2 if r - 2 >= 24 else r)}:0.5"); return
def glitch(b, at=0): GLT.bar(b, f"R:{at:g} D#6:0.25 R:0.25 D#6:0.125 D#6:0.125 R:{3.25 - at:g}" if at < 3.25 else "R:4")
HOOKL = ["R:0.5 Ab5:0.5 Bb5:0.5 Ab5:0.5 Eb6:1.5! Db6:0.5", "C6:0.75 Bb5:0.25 G5:0.5 Eb5:0.5 R:0.5 F5:0.5 G5:0.5 Bb5:0.5",
         "R:0.5 C6:0.5 Db6:0.5 C6:0.5 G6:1.5! F6:0.5", "Eb6:0.75 C6:0.25 Ab5:0.5 G5:0.5 F5:2_",
         "Ab5:0.25 Db6:0.25 F6:0.5 Eb6:1.5! Db6:1.5", "C6:0.5 Bb5:0.5 C6:0.5 G6:2! F6:0.5", "F6:0.5 Eb6:0.5 Db6:0.5 C6:0.5 Ab5:0.5 Bb5:0.5 C6:1", "E6:0.5 F6:0.5 G6:2! E6:1"]

DR = {"drop": ("X..x..X...X..x..", "....X.......X...", "x.xxx.xxx.xxx.xx"),
      "big": ("X...X...X...X...", "....X.......X..x", "xxOxxxOxxxOxxxOx"),
      "verse": ("X.....x...X.....", "....X.......X...", "x.x.x.x.x.x.x.x."),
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
    if n == "前奏":                                     # ピアノとグリッチ → シンセのフック
        piano(b, "sparse" if i < 4 else "drive"); glitch(b, 1.5 if i < 4 else 3)
        if i >= 4: put(HOOKS, b, HOOKL[(i - 4) % 8]); held(SAW, b, 66, "?:4"); bass(b, "drop"); arp(b, up=i % 2 == 0)
        if i >= 4: dr(b, "drop", crash=i == 4, fill="stop" if last else None)
        if i == 4: IMP.bar(b, "C2:4")
        if i == 3: RIS.bar(b, "C4:4")
        if last: REV.bar(b, "R:2 C4:2")
    elif n in ("A1", "A2"):                             # A: 弱く、つぶやく。低い音から6度跳ぶ
        lines = A1L if n == "A1" else A2L; p = lines[i // 2]; w = p[i % 2]
        if i % 2 == 0: vo(b, AF[nmor(w)], w, 0 if ch == "Fm9" else 5)
        else: vo(b, AS[ch][nmor(w)], w)
        piano(b, "ballad"); bass(b, "verse"); held(PAD, b, 62, "?:4")
        dr(b, "half" if n == "A1" and i < 8 else "verse", crash=i == 0, fill="roll" if last else None)
        if i % 4 == 3: glitch(b, 3)
    elif n in ("B1", "B2"):                             # B: 1小節の短い句をたたみかけ、だんだん高く
        w = (B1L if n == "B1" else B2L)[i]; m = BMEL.get(i if i in BMEL else i % 4, BMEL[i % 4])
        vo(b, m[nmor(w)] if nmor(w) in m else BMEL[i % 4][5], w)
        piano(b, "drive"); held(SAW, b, 64, "?:4<" if i % 2 == 0 else "?:4"); bass(b, "verse")
        dr(b, "verse" if i < 4 else "build" if i >= 6 else "drop", fill="stop" if last else None)
        if i == 4: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:2 C4:2"); CYM.bar(b, "R:2 C4:2")
    elif n in ("サビ1", "サビ2", "最後のサビ"):         # サビ: 叫ぶ。全員でふくらむ和音、プラック、ドロップのベース
        t = 1 if n == "最後のサビ" else 0; j = i % 8
        words = (C1 + (C1b if n == "サビ1" else C2b) + (CX if n == "最後のサビ" else []))[i]
        k = nmor(words); key = (j, k) if (j, k) in CM else (0, 5) if k == 5 else None
        if key is None: key = next(kk for kk in CM if kk[1] == k)
        vo(b, CM[key], words, t)
        held(SAW, b, 66, "?:4" if j % 4 == 0 else "R:0.5 ?:3.5<"); chords(SCP, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66)
        arp(b, up=i % 2 == 0, pat="xxxxxxxxxxxxxxxx" if t else "x.x.x.x.x.x.x.x."); piano(b, "drive"); bass(b, "drop")
        dr(b, "big" if t else "drop", crash=j == 0, fill="roll" if j == 7 and not last else None)
        if i == 0: IMP.bar(b, "C2:4")
        if t and i % 8 == 0: held(PAD, b, 70, "?:4")
    elif n == "間奏":                                   # 間奏: 歌のない所だけシンセがフック
        put(HOOKS, b, HOOKL[i % 8], 0, 0); held(SAW, b, 66, "?:4" if i % 4 == 0 else "R:0.5 ?:3.5<")
        chords(SCP, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66); arp(b, up=i % 2 == 0); bass(b, "drop")
        dr(b, "drop", crash=i in (0, 8), fill="roll" if last else None)
        if i % 4 == 3: glitch(b, 2)
    elif n == "落ちる":                                 # 静か: ピアノだけ。休みから入ってのばす。歯ブラシがひとつ
        p = QL[i // 2]; w = p[i % 2]
        vo(b, QF[nmor(w)] if i % 2 == 0 else QS[nmor(w)], w)
        piano(b, "sparse" if i < 8 else "ballad"); held(PAD, b, 62, "?:4") if i >= 4 else None
        if i >= 8: SUB.bar(b, f"{N(broot(ch))}:4")
        if i == 10: RIS.bar(b, "C4:8")
    elif n == "叫ぶ":                                   # 叫ぶ: 声がだんだん高く → 最後の1小節は無音（場面展開の前のため）
        w = SL[i]
        if w: vo(b, SM[i], w)
        if i < 7:
            piano(b, "drive"); held(SAW, b, 64, "?:4<"); bass(b, "verse" if i < 4 else "drop")
            dr(b, "half" if i < 2 else "verse" if i < 4 else "build", fill=None)
            if i == 4: RIS.bar(b, "D4:12")
            if i == 6: CYM.bar(b, "R:2 C4:2"); D.set(b, "X...X...X...X...", "xxxxxxxxXXXXXXXX", NO)
        # i == 7: 1小節の無音（場面展開）
    elif n == "終わり":                                 # 前奏と同じピアノとグリッチにもどる
        piano(b, "sparse"); glitch(b, 1.5) if i % 2 == 0 else None
        if i < 4: held(PAD, b, 62, "?:4")

S.fade_out = 0
S.desc = ("仮: ボカロ（重音テト・クリア）。Kawaii future bass・160・変ホ短調（最後のサビは半音上）。男の目線: 知らない香り・伏せた画面・窓の下のふたつの影。"
          "泣き叫ぶサビ「かえしてよ」。叫ぶ場面 → 1小節の無音 → 半音上がって全員がいっせいに入る最後のサビ。始まりと同じピアノとグリッチで終わる。自作")
finish(S, LY, V, -2, flat=True)                                      # テトの音域（ラ3〜ファ♯5）に入れるため、全体を2半音下げる（変ホ短調）

from vt3x_lib import load, save, backing, remark, std_mark, vocal_polish, voice_by_scene, sing_ends
path = sys.argv[1]
if VOCAL:
    backing(path, 0.9)                                                    # 伴奏は 0.9 倍（人間 2026-11-13）
    def idx_in(x): return x["bar"] - S.sc(x["scene"])[0] if x["scene"] else 0
    def tune(x):
        """泣き叫ぶ: A はつぶやき（弱く）、B はだんだん強く、サビは跳び上がる音を強くしゃくって当て、句の終わりは泣くように落とす。叫ぶ場面はいちばん強く"""
        mk = x["mark"].replace("!", "").replace("?", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; i_ = idx_in(x)
        if k == "verse":
            mk += "?" if not x["head"] else ""
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "pre":
            mk += ("?" if i_ < 4 and not x["head"] else "!" if i_ >= 4 and (x["head"] or L_ >= 1) else "")
            if L_ >= 1 and x["prev"] is not None and x["midi"] > x["prev"]: mk += "/"
        elif k == "chorus":
            if L_ >= 1.5 and x["prev"] is not None and x["midi"] > x["prev"]: mk += "!/"           # 跳び上がる音: しゃくって強く（叫び）
            elif L_ <= 0.5 and not x["head"]: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"                                                   # 句の終わり: 泣くように落とす
        elif k == "bridge":
            mk = mk.replace("/", "") + "?" + ("~" if L_ >= 2 else "")
        elif k == "break":
            mk += "!" + ("/" if L_ >= 1.5 else "") + ("~" if L_ >= 2 else "")
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 7, "bridge": 9, "pre": 12, "chorus": 20, "break": 22, "outro": 10, "drop": 8, "intro": 8},
                 scoop=0.16, slash=0.5, vib_min_beats=1.5, vib_start=0.4, auto=0.55, breaths=0.0)
    voice_by_scene(path, S, {}, default="clear")                          # 1曲通してクリアの声
    sing_ends(path, S, human=0.55)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path); drum_center(js); js["human"] = 0.3; js["swing16"] = 0.0; js["grooveFeel"] = "tight"
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.9
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
from vt3x_lib import final_gain
final_gain(path, {"前奏": 1.0, "A1": 0.8, "落ちる": 1.5, "叫ぶ": 1.2, "最後のサビ": 0.5})
