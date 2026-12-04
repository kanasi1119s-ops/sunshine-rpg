# PO 08「半音だけの迷い」（仮）A Semitone of Doubt — インスト。Kawaii future bass。150・ハ長調（最後のサビと終わりは変ニ長調）。152小節・約4分3秒。
# 2026-12-04 人間「（録音 a2b0a5c6-_____8.m4a）これで kawaii future base で曲を作って。コンセプトは愛、最初と最後は静かめのメロディにしよう。」（表に「OK」）
# 録音の決まり（docs/sound/composer-preferences.md）: 録音の音はそのまま写さず、形だけを取って、聞きやすくまとまった旋律に作り直す。
# 録音から取った形（口笛・約6分・ド6 のまわり）:
#   ① ドのまわりで半音下のシとゆれ、ミ・ファ・ミへふわっと上がって戻る（始まりと終わり）
#   ② ラ・ソ♯・ソ・ファ♯と半音ずつ下りて、下でゆれる（A のため息）
#   ③ ミを長くのばす（サビの終わり）
#   ④ 上のソ・ラまで跳んで、高い所でゆれる（サビ）
#   ⑤ 半音ずつ登っていく（B。ベースも D→E♭→E→F→F♯→G→A♭ と半音で登る）
#   ★ 録音でいちばん多い音が「ミ」と「ミ♭」 → 明るい3度と切ない3度のあいだで心がゆれる。この曲だけの音: ベルの「ミ⇄ミ♭」。最後に明るいほうに決まって終わる。
# 物語: ひとりで想う → 言えない → 近づく → 「好き」があふれる → ふたりで歩く → すれちがい → もう一度 → 伝わる → 本当の気持ち → 愛になる → ふたりの静けさ。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("99", "hanon", "半音だけの迷い（仮）", "A Semitone of Doubt", 150, 4, "C", "major", "Kawaii future bass（インスト・人間の録音から・愛）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(c) if k == 0 else NAMES[(PCX[c] + n) % 12] for k, c in enumerate(ch.split("/")))
IN = ["Cmaj9", "Cmaj9", "Am9", "Am9", "Fmaj9", "Fmaj9", "Fm9", "Fm9", "Cmaj9", "Cmaj9", "Abmaj7", "G7sus4"]
VA = ["Cmaj9", "Em7", "Am9", "Abmaj7", "Fmaj9", "Em7", "Dm9", "G7sus4"]
GO = ["Dm9", "Ebmaj7", "Em7", "Fmaj9", "F#m7", "G7sus4", "Abmaj7", "G7sus4"]               # ベースが半音で登る（⑤）
HK = ["Fmaj9", "G7sus4", "Em7", "Ebmaj7", "Dm9", "Fm9", "Cmaj9", "G7sus4"]                 # E♭（ミ♭）と Fm（ラ♭）の切なさ → Cmaj9 のミで戻る
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("ひとりで想う", 12, "intro", IN)
scene("言えない", 16, "verse", VA * 2)
scene("近づく", 8, "pre", GO)
scene("好き", 16, "chorus", HK * 2)
scene("すれちがい", 16, "verse", VA * 2)
scene("もう一度", 8, "pre", GO)
scene("伝わる", 16, "chorus", HK * 2)
scene("ふたりで歩く", 16, "solo", ["Cmaj9", "Ebmaj7", "Fmaj9", "G7sus4"] * 4)
scene("本当の気持ち", 8, "bridge", HK)
scene("愛になる", 24, "chorus", [tp(c, 1) for c in HK] * 3)
scene("ふたりの静けさ", 12, "outro", [tp(c, 1) for c in IN[:8]] + ["Dbmaj9"] * 4)
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（録音の形から作り直した）=================
INTRO = ["B5:0.75 C6:1.25 R:0.75 B5:0.25 C6:1", "R:0.25 E6:0.75 F6:0.25 E6:2.75_",               # ① ゆれて、ふわっと上がる（録音のように、拍から少しずらす）
         "C6:1.75 R:0.75 B5:0.25 A5:1.25", "E5:2.5 R:0.5 G5:0.25 A5:0.75",
         "R:0.75 A5:0.25 G5:0.75 E6:2.25", "D6:1.25 C6:0.75 A5:2",
         "R:0.25 Ab5:0.75 G5:0.25 F5:0.75 Eb6:2_", "C6:2.75 R:1.25",                              # ★ ミ♭
         "B5:0.25 C6:1.75 R:0.5 B5:0.75 C6:0.75", "R:0.75 E6:0.25 F6:0.75 E6:2.25_",
         "Eb6:1.75 C6:0.75 Bb5:1.5", "D6:2.75< R:1.25"]
VERSE = ["R:0.75 E5:0.25 G5:0.5 B5:0.75' A5:0.25 G#5:0.25 G5:0.25 F#5:0.5 G5:0.5",           # ② 半音で下りてゆれる
         "R:1 D5:0.25 E5:0.25 G5:0.5' B5:1_ R:1",
         "R:0.25 C6:0.75 B5:0.25 A5:0.75' R:0.5 E5:0.25 G5:0.25 B5:0.5 A5:0.5",
         "G5:1.5_ R:0.5 Eb5:0.25 G5:0.25 Bb5:0.5/ C6:1",
         "R:0.75 A5:0.25 G5:0.5 E5:0.75' A5:0.25 G#5:0.25 G5:0.25 F#5:0.5 G5:0.5",
         "R:1 B4:0.25 D5:0.25 E5:0.5' F#5:1_ R:1",
         "R:0.25 F5:0.75 E5:0.25 D5:0.75' R:0.5 A5:0.25 C6:0.25 E6:0.5 D6:0.5",
         "A5:2_ R:2"]
VERSE2 = ["E5:0.25 G5:0.25 R:0.25 B5:0.25' R:0.5 A5:0.25 G#5:0.25 G5:0.25 F#5:0.25 R:0.5 G5:1",  # すれちがい: ② をずらす
          "R:0.5 D5:0.25 E5:0.25 R:0.25 G5:0.25 B5:0.5' R:0.5 D6:0.5' B5:1",
          "C6:0.25 B5:0.25 R:0.25 A5:0.25' R:0.5 E5:0.25 G5:0.25 B5:0.5 A5:0.5 R:0.5 E5:0.5",
          "R:0.5 Eb5:0.25 G5:0.25 Bb5:0.5' C6:0.5 Bb5:0.5 G5:1.5",
          "A5:0.25 G5:0.25 R:0.25 E5:0.25' R:0.5 A5:0.25 G#5:0.25 G5:0.25 F#5:0.25 R:0.5 G5:1",
          "R:0.5 B4:0.25 D5:0.25 R:0.25 E5:0.25 F#5:0.5' R:0.5 A5:0.5' G5:1",
          "F5:0.25 E5:0.25 R:0.25 D5:0.25' R:0.5 A5:0.25 C6:0.25 E6:0.5 D6:0.5 R:0.5 A5:0.5",
          "B5:2_ R:2"]
GOM = ["R:0.5 D5:0.5 F5:0.5 A5:0.5 E5:2", "R:0.5 Eb5:0.5 G5:0.5 Bb5:0.5 F5:2",                   # ⑤ のばす音が半音ずつ登る（E F F♯ G G♯ A B♭）
       "R:0.5 E5:0.5 G5:0.5 B5:0.5 F#5:2", "R:0.5 F5:0.5 A5:0.5 C6:0.5 G5:2",
       "R:0.5 F#5:0.25 A5:0.25 C#6:0.5' E6:0.5 G#5:2", "R:0.5 G5:0.25 C6:0.25 D6:0.5' F6:0.5 A5:2",
       "R:0.5 Ab5:0.25 C6:0.25 Eb6:0.5' G6:0.5 Bb5:2<", "A5:2! R:2"]
GOM2 = ["R:0.5 A5:0.5 D6:0.5 F6:0.5 E6:2", "R:0.5 Bb5:0.5 Eb6:0.5 G6:0.5 F6:2",                  # もう一度: 高い所から
        "R:0.5 B5:0.5 E6:0.5 G6:0.5 F#6:2", "R:0.5 C6:0.5 F6:0.5 A6:0.5 G6:2",
        "R:0.5 C#6:0.25 E6:0.25 A6:0.5' G#6:2.5", "R:0.5 D6:0.25 F6:0.25 C7:0.5' A6:2.5",
        "R:0.5 Eb6:0.25 G6:0.25 C7:0.5' Bb6:2.5<", "A6:2! R:2"]
HOOK = ["C5:0.75 F5:0.25 G5:0.5 C6:0.75! E6:0.25/ F6:0.5 E6:0.5 C6:0.25 A5:0.25",
        "A5:1.5_ R:0.25 D5:0.25 D6:0.5!/ C6:0.5 A5:0.5 R:0.5",                                     # オクターブで跳ぶ
        "R:0.25 B5:0.25 D6:0.25 F#6:0.25' G6:0.5 F#6:0.25 G6:0.25 R:0.25 E6:0.5 D6:0.25 B5:0.5 R:0.5",   # ④ 高い所でゆれる
        "G5:3_ R:0.5 Bb5:0.25 C6:0.25",
        "D6:0.75' E6:0.25 F6:0.5 E6:0.75 C6:0.25 A5:0.5 C6:0.5 E6:0.5",
        "Eb6:1.5_ R:0.25 G5:0.25 Ab5:0.5 C6:0.5 Eb6:0.5 F6:0.5",                                   # ★ ミがミ♭に
        "E6:3< R:0.5 D6:0.25 E6:0.25",                                                              # ③ ミに戻って、のばす
        "D6:2 R:2"]
CALL = {"C": "R:0.5 E6:1.5 R:0.5 E6:0.5' R:1", "Eb": "R:0.5 Eb6:1.5 R:0.5 Eb6:0.5' R:1",           # ベルの「ミ⇄ミ♭」（この曲だけの音）
        "F": "R:0.5 E6:1 Eb6:0.5 R:0.5 C6:0.5' R:1", "G": "R:2 E6:0.5 Eb6:0.5 D6:1"}


def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s, t=0, o=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t + 12 * o) for x in s.split()))
def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())


# ================= 音色 =================
LEAD = S.track("主役（声のようなシンセ）", "lead", patch="kfbFormantLead", volume=0.062, pan=0.0, reverb=0.24, fx=[LP(5600), DL(0.75, 0.14, 0.24)])
BELLM = S.track("始まりと終わりの旋律（ガラスのベル）", "keys", patch="kfbOdinGlassybell", volume=0.068, pan=0.05, reverb=0.45, fx=[LP(6000), DL(0.75, 0.22, 0.3)])
ROLE = S.track("迷いのベル（ミ⇄ミ♭）", "keys", patch="kfbOdinEtherealBells", volume=0.04, pan=-0.25, reverb=0.45, fx=[LP(6500), DL(0.5, 0.2, 0.3)])
EP = [S.track(f"エレピの和音{i + 1}", "keys", patch="kfbDxTineEp", volume=0.03, pan=(-0.25, 0.25, 0.0)[i], reverb=0.3, fx=[LP(5500)]) for i in range(3)]
POW = [S.track(f"すくい上げる和音{i + 1}", "pad", patch="kfbScoopChord", volume=0.026, pan=(-0.4, 0.4, 0.0)[i], reverb=0.3, duck=0.45, fx=[LP(5500)]) for i in range(3)]
SAW = [S.track(f"広いスーパーソウ{i + 1}", "pad", patch="kfbSupersawWide", volume=0.02, pan=(-0.5, 0.5, 0.0)[i], reverb=0.34, duck=0.45, fx=[LP(5000)]) for i in range(3)]
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.05, pan=(-0.1, 0.0, 0.1, 0.05)[i], reverb=0.35) for i in range(4)]
AAH = S.track("女声のアー（チョップ）", "lead", patch="kfbOdinFemaleAah", volume=0.035, pan=0.15, reverb=0.3, fx=[LP(6000), DL(0.5, 0.12, 0.2)])
PLK = S.track("DX のプラック（連打）", "lead", patch="kfbDxPluck", volume=0.034, pan=0.3, reverb=0.25, fx=[LP(6000), DL(0.75, 0.2, 0.28)])
GLK = S.track("グロッケン（きらめき）", "keys", patch="kfbGlocken", volume=0.03, pan=-0.3, reverb=0.35, fx=[LP(6500)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.06, pan=0, duck=0.3)
B808 = S.track("808（すべるベース）", "bass", patch="kfb808Slide", volume=0.04, pan=0, duck=0.2, fx=[LP(2200)])
IMP = S.track("インパクト", "impactHit", volume=0.045, pan=0.0, reverb=0.35)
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
def aah(b):
    v = sorted(voice(S.chords[b], 77, 4)); AAH.bar(b, f"R:2.5 {N(v[-1])}:0.25' {N(v[-2])}:0.25' {N(v[-1])}:0.5 R:0.5")
def role(b, t=0):
    r = _re.match(r"([A-G][#b]?)", S.chords[b])[1]; r = NAMES[(PCX[r] - t) % 12]
    s = CALL.get(r)
    if s: ROLE.bar(b, " ".join(tok(x, t) for x in s.split()))
def piano(b, kind):
    ch = S.chords[b]; r = broot(ch, 36); v = sorted(voice(ch, 64, 3))
    if kind == "sparse": PIANO[0].bar(b, f"{N(r)}:2 {N(r + 7)}:1 {N(r + 12)}:1"); [PIANO[1 + j].bar(b, f"R:1 {N(v[j])}:1.5 R:1.5") for j in range(3)]
    elif kind == "lh": PIANO[0].bar(b, f"{N(r)}:1.5 {N(r + 7)}:0.5 {N(r + 12)}:1 {N(r + 7)}:1")
    elif kind == "wide": PIANO[0].bar(b, f"{N(r)}:4"); [PIANO[1 + j].bar(b, f"R:0.5 {N(v[j])}:3.5") for j in range(3)]
    elif kind == "drive": PIANO[0].bar(b, f"{N(r)}:1 {N(r + 12)}:0.5 {N(r + 7)}:1 {N(r + 12)}:0.5 {N(r)}:1"); [PIANO[1 + j].bar(b, f"R:0.5 {N(v[j])}:0.5' R:1 {N(v[j])}:0.5' R:0.5 {N(v[j])}:1") for j in range(3)]
def bass(b, kind):
    ch = S.chords[b]; r = broot(ch)
    if kind == "hold": SUB.bar(b, f"{N(r)}:4"); return
    if kind == "chorus":                                                  # 長くのばして、最後に 808 がすべって次へ
        SUB.bar(b, f"{N(r)}:1.5! R:0.5 {N(r)}:1 R:0.5 {N(r)}:0.5")
        B808.bar(b, f"R:2.5 {N(r + 12)}:0.5' R:0.5 {N(r + 12)}:0.25/ {N(r + 19)}:0.25"); return
    if kind == "verse": SUB.bar(b, f"{N(r)}:2.5 R:0.5 {N(r)}:0.5 R:0.5"); return
    if kind == "pre": SUB.bar(b, f"{N(r)}:1 R:0.5 {N(r)}:1 R:0.5 {N(r)}:1"); return
    if kind == "walk":
        SUB.bar(b, f"{N(r)}:1.5 R:0.5 {N(r)}:1.5 R:0.5")
        B808.bar(b, f"R:1 {N(r + 12)}:0.5' R:1 {N(r + 7)}:0.5' {N(r + 12)}:0.5' R:0.5"); return


DR = {"verse": ("X.........X.....", "........X.......", "x.x.x.x.x.x.x.x."),
      "verse2": ("X.....X...X.....", "....X.......X...", "x.xxx.x.x.xxx.x."),
      "chorus": ("X.....X...X.....", "....X.......X...", "..x...x...x...x."),
      "chorus2": ("X.....X...X..X..", "....X..x....X...", "x.x.x.x.x.x.xxxx"),
      "pre": ("X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "build": ("X...X...X...X...", "x.x.x.x.xxxxXXXX", NO),
      "walk": ("X.......X.X.....", "....X.......X...", "..x...x...x.x.x."),
      "half": ("X.........X.....", "........X.......", "x...x...x...x...")}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    elif fill == "trap": h = h[:12] + "xxxx"
    elif fill == "stop": k, s, h = k[:8] + "........", s[:8] + "........", h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n in ("ひとりで想う", "ふたりの静けさ"):         # 静かな旋律。始まりは旋律だけ → 和音がそっと答える。終わりは迷いがミに決まる
        end = n == "ふたりの静けさ"; t = 1 if end else 0
        if i < 8 or not end:
            put(BELLM, b, INTRO[i], t)
            if i >= 4: held(POW, b, 62, "R:0.5 ?:3.5<" if i % 2 == 0 else "?:4") if i < 8 or end else held(POW, b, 62, "?:4")
            if i >= 4: piano(b, "wide" if i < 8 else "sparse")
            if i >= 8 and not end: SUB.bar(b, f"{N(broot(ch))}:4"); sparkle(b)
            if not end and i == 11: RIS.bar(b, "C4:4"); REV.bar(b, "R:2 C4:2")
            if i in (6, 7): ROLE.bar(b, " ".join(tok(x, t) for x in CALL["Eb"].split()))
            if end and i < 4: piano(b, "sparse"); held(POW, b, 62, "?:4")
        else:                                           # 最後の4小節: ベルが「ミ（変ニ長調ではファ♭）→ ファ」に決まる。旋律は1音だけ
            v = sorted(voice(ch, 64, 3))
            if i == 8: ROLE.bar(b, "R:0.5 E6:1.5 R:0.5 E6:0.5' R:1"); put(BELLM, b, INTRO[8], 1); held(POW, b, 62, "?:4"); PIANO[0].bar(b, f"{N(broot(ch, 36))}:4")
            if i == 9: ROLE.bar(b, "R:0.5 E6:1 F6:2.5_"); put(BELLM, b, INTRO[9], 1); held(POW, b, 62, "?:4"); PIANO[0].bar(b, f"{N(broot(ch, 36))}:4")
            if i == 10: ROLE.bar(b, "F6:4"); put(BELLM, b, "R:2 C6:1 Db6:1"); [PIANO[1 + j].bar(b, f"{N(v[j])}:4") for j in range(3)]; PIANO[0].bar(b, f"{N(broot(ch, 36))}:4")
            if i == 11: put(BELLM, b, "F6:4_"); held(POW, b, 62, "?:3 R:1")
    elif n in ("言えない", "すれちがい"):                 # A: ② のため息。すれちがいはずらして、ベースが歩く
        two = n == "すれちがい"
        put(LEAD, b, (VERSE2 if two else VERSE)[i % 8] if (two or i >= 8 or i % 2 == 0) else soft(VERSE[i % 8]))
        chords(EP, b, ("x..x....x.......", "x.....x...x..x..")[i % 2], 64)
        piano(b, "lh" if two else "sparse")
        bass(b, "walk" if two else "verse"); dr(b, "verse2" if two else "verse", crash=i in (0, 8), fill="roll" if i in (7, 15) else ("trap" if i % 4 == 1 else None))
        if i >= 8: held(POW, b, 62, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<")
        if i % 4 == 3: sparkle(b)
        if two and i % 8 == 3: role(b)
    elif n in ("近づく", "もう一度"):                     # B: ⑤ 半音で登る。最後の 2 拍は全員止める
        put(LEAD, b, (GOM2 if n == "もう一度" else GOM)[i]); held(SAW, b, 64, "?:4<" if i % 2 == 0 else ("?:2 R:2" if last else "?:4"))
        chords(EP, b, "x.x.x.x.x.x.x.x." if not last else "x.x.x.x.........", 66)
        if last: SUB.bar(b, f"{N(broot(ch))}:1! {N(broot(ch))}:1 R:2"); PIANO[0].bar(b, f"{N(broot(ch, 36))}:2! R:2")
        else: bass(b, "pre"); piano(b, "drive" if i >= 4 else "lh")
        dr(b, "build" if i >= 6 else "pre", fill="stop" if last else None)
        if i == 4: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:3 C4:1")
    elif n in ("好き", "伝わる", "愛になる"):             # サビ: ④ 跳んで高い所でゆれる → ③ ミをのばす
        t = 1 if n == "愛になる" else 0; j = i % 8
        put(LEAD, b, HOOK[j], t); held(SAW, b, 66, "?:4" if j % 4 == 0 else "R:0.5 ?:3.5<")
        chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66); piano(b, "drive")
        if n != "好き" or i >= 8: arp(b, pat="xxxxxxxxxxxxxxxx" if (n != "好き" and j % 2 == 0) else "x.x.x.x.x.x.x.x.")
        if j % 2 == 1: aah(b)
        if j in (3, 7): sparkle(b, 90)
        if j in (3, 5): role(b, t)                                        # ミ♭の和音の所で、迷いのベル
        if n == "愛になる" and 8 <= i < 16 and j in (0, 4): put(GLK, b, HOOK[j], t, 1) if j == 4 else None
        bass(b, "chorus" if not (n == "愛になる" and 8 <= i < 12) else "walk"); dr(b, ("walk" if (n == "愛になる" and 8 <= i < 12) else "chorus2") if n != "好き" else "chorus", crash=j == 0, fill=("stop" if (n == "愛になる" and i == 15) else "roll") if j == 7 else ("trap" if j == 2 else None))
        if i == 0: IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3")
        if j == 3 and n != "愛になる":                    # 4小節めの最後の拍は全員で止める（間）
            D.set(b, D.K[b][:12] + "....", D.S[b][:12] + "....", D.H[b][:12] + "....")
            held(SAW, b, 66, "?:3 R:1"); chords(POW, b, "x..x..x.x..x....", 66); r_ = broot(ch)
            SUB.bar(b, f"{N(r_)}:1.5! R:0.5 {N(r_)}:1 R:1"); B808.bar(b, "R:4")
            PIANO[0].bar(b, f"{N(broot(ch, 36))}:1 {N(broot(ch, 36) + 12)}:0.5 {N(broot(ch, 36) + 7)}:1 R:1.5")
            if n != "好き" or i >= 8: arp(b, pat="x.x.x.x.x.x.....")
    elif n == "ふたりで歩く":                             # 間奏: 迷いのベルが前に出る。後半はグロッケンがサビの形をたどる
        role(b); arp(b, pat="x.x.x.x.xxx.x.x." if i < 8 else "xxxxxxxxxxxxxxxx")
        chords(EP, b, "x..x....x..x....", 64); held(POW, b, 64, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<")
        if i >= 8: put(GLK, b, HOOK[i % 8])
        elif i % 2 == 1: aah(b)
        bass(b, "walk"); dr(b, "walk" if i < 8 else "chorus", crash=i in (0, 8), fill="roll" if last else ("trap" if i % 4 == 3 else None))
        if last: RIS.bar(b, "C4:4")
    elif n == "本当の気持ち":                             # 落ちサビ: ピアノの左手と右手だけで ④⑤。後半からパッド
        put(PIANO[3], b, soft(HOOK[i])); piano(b, "lh"); SUB.bar(b, f"{N(broot(ch))}:4") if i >= 4 else None
        if i >= 4: held(POW, b, 62, "?:4")
        if i in (3, 5): role(b)
        if i == 4: RIS.bar(b, "D4:16")
        if i >= 6: dr(b, "half", fill="roll" if last else None)
        if last: D.set(b, D.K[b][:8] + "........", D.S[b][:8] + "....XxXX", NO); REV.bar(b, "R:2 C4:2")

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass・150・ハ長調（最後のサビと終わりは変ニ長調）。コンセプトは愛。人間の録音（口笛・約6分）の形——ドのまわりのゆれ・"
          "半音で下りるため息・半音で登る・高い所へ跳んでゆれる・ミをのばす——から作り直した旋律。録音にいちばん多い「ミ」と「ミ♭」を、迷いのベルにした。"
          "旋律だけの静かな始まりから、最後は迷いが明るいミに決まって静かに終わる。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ひとりで想う": 1.2, "言えない": 0.0, "近づく": 0.3, "好き": 1.3, "すれちがい": 0.1,
                                          "もう一度": 0.5, "伝わる": 1.6, "ふたりで歩く": 1.0, "本当の気持ち": 0.6, "愛になる": 2.1, "ふたりの静けさ": 0.9},
     swing=0.0, feel="tight", human=0.25, kick=0.9)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
