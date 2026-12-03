# PP 01「線香花火が落ちるまで」（仮）Until the Sparkler Falls — インスト。ポップな Kawaii future bass。132・ロ長調 → サビ3 から半音上（ハ長調）。約4分7秒。
# 2026-12-03 人間「（PDF）これでkawaiifutureベースのポップな曲を作って」。PDF は 16:03 の録音の書き起こし（131.55 BPM・♯4つ）で、HH03 と同じ素材。
#   HH03（120・シャッフル・ヒップホップ・ピアノが主役・楽譜の出だしで始まり重ね音で終わる）と、テンポ・ノリ・音色・始まり方・終わり方・転調を全部変える。
# 物語: 壁ごしの花火大会（こもったサビ）→ 線香花火に火をつける（A）→ 火花がふくらむ（B）→ パチパチ咲く（サビ）→ 風でゆれる（ブレイク）
#   → 玉がふるえる（Dメロ・ロ短調）→ 息を止める（ため）→ いちばん大きく咲く（半音上のサビ3）→ 玉が落ちる（最後の1音）。
# この曲だけの音: 楽譜の 25小節めの半音の駆け上がり＝「火花が上がる」。サビのたびに出て、最後だけ「落ちる」形（上から下へ）に変わる。
# 学び（2026-12-03）: MIDI のチャンネルは15まで（pan がちがうと別のチャンネル）。和音のパートは pan をそろえる。こもった和音は Dメロのパッド（やわらかい和音）でかね、手びょうしは使わない。
# 学び（2026-12-03）: keys の音域は C2〜C6 で、それより上は鳴らない。楽譜の右手は E6 まで上がるので、旋律はすべて lead（C3〜C7）で鳴らす。
# 2026-12-03 人間「トイグロッケンやめて別のにしようか」→ トイピアノ → デジタルのマレット、グロッケン → FM のクリスタル（電子の感じの音に）。
# 学び（2026-12-03 song_check のステムの大きさ）: 左手の電子ピアノが旋律より 10dB 大きく、サビの KFB の和音が小さかった → 左手 −6dB・トイピアノ +4dB・KFB +5dB、Aメロと Bメロのドラムを弱く。
# 学び（2026-12-03 song_check）: 前奏を場面の音量（gains）で持ち上げると次の場面との境で段差ができる。前奏は楽器で大きさを作る。
import sys, random, copy, os, json as _j
from cc4_lib import *
VOCAL = False
rnd = random.Random(1316)

S = Song("84", "hanabi", "線香花火が落ちるまで（仮）", "Until the Sparkler Falls", 132, 4, "B", "major", "ポップな Kawaii future bass（インスト・人間の楽譜から）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.12"
HOOK_CH = ["Emaj9", "F#6", "D#m7", "G#m9", "C#m9", "D#m7", "Emaj7", "F#sus4"]
A_CH = ["Bmaj9", "G#m9", "Emaj9", "F#13"]
B_CH = ["C#m9", "D#m7", "Emaj9", "F#13"]
D_CH = ["Bm9", "Gmaj7", "Em9", "F#7"]
UP = lambda L: [{"Emaj9": "Fmaj9", "F#6": "G6", "D#m7": "Em7", "G#m9": "Am9", "C#m9": "Dm9", "Emaj7": "Fmaj7", "F#sus4": "Gsus4"}[c] for c in L]
SCN = [("こもったサビ", 4, "intro", HOOK_CH[:4]), ("A1", 16, "verse", A_CH), ("B1", 8, "pre", B_CH), ("サビ1", 16, "chorus", HOOK_CH),
       ("ブレイク", 4, "break", ["Emaj9", "D#m7", "C#m9", "F#sus4"]), ("A2", 16, "verse", A_CH), ("B2", 8, "pre", B_CH), ("サビ2", 16, "chorus", HOOK_CH),
       ("間奏", 8, "solo", A_CH), ("Dメロ", 8, "bridge", D_CH), ("ため", 2, "break", ["F#sus4", "G6"]), ("サビ3", 16, "chorus", UP(HOOK_CH)),
       ("大サビ", 8, "chorus", UP(HOOK_CH)), ("おわり", 6, "outro", ["Fmaj9", "Em7", "Am9", "Dm9", "Gsus4", "Fmaj9"])]
for n, L, k, chs in SCN: S.scene(n, L, k, (chs * (L // len(chs) + 1))[:L])
D = S.drumkit(); LY = Lyrics(S)

# ---------------- 楽譜の右手（人間の音のまま。16分のマスを拍に直した）----------------
OPEN = ["R:0.75 G#4:0.5 A#4:0.25 C5:0.25 C#5:0.25 D5:2", "R:0.25 D5:0.25 R:1.5 B4:0.5 B5:0.5 A#4:0.25 G#4:0.75"]
THEME = ["E5:0.25 D#5:0.25 C#5:0.5 C#5:0.25 D#5:0.25 E5:0.25 R:0.25 F#5:0.5 C#6:0.75 A#5:0.5 A#5:0.25",
         "B5:0.5 R:0.75 D#5:0.5 G#5:0.5 D5:0.25 E5:0.25 F5:0.25 G5:0.25 G#5:0.75",
         "G#5:0.5 R:0.25 A#5:0.25 D#5:0.25 A#5:0.25 B5:0.25 C6:0.25 C#6:0.25 C6:0.5 C#6:0.25 C6:0.25 B5:0.5 A#5:0.25",
         "A#5:0.75 B5:0.5 C6:0.25 C#6:0.25 D#6:0.25 B5:0.5 G#5:0.5 F5:0.25 C#5:0.5 F5:0.25",
         "F#5:0.25 G5:0.25 G#5:0.25 A5:0.25 A#5:0.25 B5:0.25 C6:0.25 C#6:0.75 E6:0.75 D#6:0.75",
         "B5:0.5 A#5:0.25 B5:0.25 D#6:0.5 R:0.25 B5:0.5 R:0.25 G#5:0.25 R:0.5 C#6:0.75",
         "B5:0.25 R:1.25 D5:0.25 F#5:0.75 E5:0.75 D#5:0.75",
         "R:4"]
SHADOW = ["D5:0.75 E5:0.5 E5:0.75 F5:0.25 E5:0.25 D5:0.5 C#5:0.75 C#5:0.25",
          "C#5:0.5 D5:0.75 D5:0.75 D5:0.25 B5:0.75 F#5:0.75 F#5:0.25",
          "R:0.5 A5:0.75 A5:0.5 G#5:0.25 A5:0.25 B5:0.25 C6:0.5 C#6:0.5 A5:0.25 C#6:0.25",
          "C#6:0.25 A5:0.25 D6:0.75 D6:0.25 R:1 A5:0.5 F#5:0.5 B5:0.25 D6:0.25",
          "D5:0.25 F#5:0.25 E5:0.5 R:0.5 F#5:0.25 G#5:0.25 A5:0.25 G5:0.25 F#5:0.25 E5:0.25 E5:0.75 C#5:0.25",
          "C#5:0.25 E5:0.25 D5:0.5 R:0.25 F#5:0.25 R:1 C#6:0.5 A5:0.5 D5:0.25 A5:0.25",
          "R:0.25 D5:0.25 C#5:0.5 E5:0.25 C#5:0.25 R:0.5 A5:0.25 A#5:0.25 B5:0.25 C#6:0.25 D6:0.5 R:0.5",
          "A#5:0.25 G#5:0.25 F#5:0.5 R:0.25 E5:0.5 R:0.25 D#5:0.25 C#5:0.25 D#5:0.25 E5:0.25 F#5:0.75 C#6:0.25"]
BACK = ["A#5:0.25 G#5:0.25 F#5:0.5 R:0.25 E5:0.5 R:0.25 D#5:0.25 C#5:0.25 D#5:0.25 E5:0.25 F#5:0.75 C#6:0.25",
        "R:0.5 A#5:0.75 B5:0.5 R:0.25 D#6:0.25 R:0.25 D#6:0.5 G#5:0.25 D5:0.25 E5:0.25 F5:0.25",
        "G5:0.25 G#5:0.25 G5:0.5 R:0.25 G#5:0.5 R:0.25 A#5:0.25 A#5:0.25 B5:0.25 C6:0.25 C#6:0.5 C6:0.25 C#6:0.25",
        "R:0.25 C6:0.5 R:0.25 A#5:0.25 R:0.5 B5:0.5 C6:0.25 C#6:0.25 D#6:0.5 R:0.25 D6:0.25 G#5:0.25"]
RUN25 = "F5:0.25 R:0.25 C#5:0.25 F5:0.25 F#5:0.25 G5:0.25 G#5:0.25 A5:0.25 A#5:0.25 B5:0.25 C6:0.25 C#6:0.75 R:0.25 E6:0.25"   # 25小節め
END = ["R:0.25 D#5:0.75 B4:0.5 R:0.25 B5:0.25 D#6:0.5 R:0.5 B4:0.5 G#5:0.5", "R:0.5 C#5:0.5 B5:0.25 R:1.5 D5:0.25 F#5:0.5 E5:0.5"]
HATS = ["x.xxx.x.x.x.x.x.", "x.x.xxx.x.x.x.xx", "xx.xx.xxx.x.x.x.", "x.x.x.x.x.xxx.x.", "x.x..x.xx.x.xx..", "x.xxx.xxx.x.xx..", "xxx.xxx.x.x.xxxx", "x.x..xx.xxxxx.xx"]   # 打楽器の型（人間）

# ---------------- 音色（HH03 とは全部変える）----------------
LPf = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
TOY = S.track("楽譜の右手（デジタルのマレット）", "lead", patch="kfbDigiMallet", volume=0.068, pan=0.04, reverb=0.2, fx=[LPf(6800)])
LEAD = S.track("楽譜の右手（サビ・やわらかい電子の主役）", "lead", patch="kfbSineLead", volume=0.058, pan=0.0, reverb=0.22, fx=[LPf(6400), DL(0.75, 0.12, 0.2)])
GLO = S.track("楽譜の右手（1オクターブ上・FM のクリスタル）", "lead", patch="kfbDxCrystal", volume=0.022, pan=-0.2, reverb=0.3, fx=[LPf(7000)])
MUF = S.track("楽譜の右手（こもった音）", "lead", patch="kfbSineLead", volume=0.06, pan=0, reverb=0.3, fx=[LPf(650)])
BOX = S.track("オルゴール（玉の光）", "lead", patch="kfbMusicBox", volume=0.05, pan=0.1, reverb=0.35, fx=[LPf(6500)])
RUN = S.track("鍵盤の早弾き（火花）", "lead", patch="kfbDxPluck", volume=0.04, pan=0.16, reverb=0.22, fx=[LPf(6800), DL(0.75, 0.12, 0.2)])
LH = [S.track(f"左手（ガラスの電子ピアノ）{i + 1}", "keys", patch="kfbDxGlassEp", volume=0.016, pan=-0.06, reverb=0.18, fx=[LPf(4600)]) for i in range(3)]
KFB = [S.track(f"KFB のすくい上げる和音{i + 1}", "pad", patch="kfbScoopChord", volume=0.048, pan=0, reverb=0.15, duck=DUCK, fx=rack_supersaw(180, 4800)) for i in range(5)]
STAB = [S.track(f"3つ打ちの和音（四角い和音）{i + 1}", "keys", patch="kfbSquareChord", volume=0.02, pan=0.05, reverb=0.16, fx=[LPf(5200)]) for i in range(3)]
PAD = [S.track(f"きらきらのパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.02, pan=0, reverb=0.4, fx=[LPf(5200)]) for i in range(3)]
DARK = [S.track(f"Dメロのパッド{i + 1}", "pad", patch="kfbMellowChord", volume=0.026, pan=0, reverb=0.35, fx=[LPf(1800)]) for i in range(3)]
SUB = S.track("ベース（低い正弦波）", "bass", patch="kfbSub", volume=0.08, pan=0, duck=0.3)
BSQ = S.track("ベース（はずむゴム）", "bass", patch="kfbRubberBass", volume=0.05, pan=0, duck=0.2, fx=[LPf(1700)])
PIRO = S.track("ピロピロピーン", "lead", patch="kfbSquarePluck", volume=0.032, pan=0.28, reverb=0.2, fx=[LPf(5800), DL(0.75, 0.24, 0.32)])
FX = S.track("効果音", "guitar", patch="kawaiiFx", volume=0.034, pan=-0.05, reverb=0.3, modulate=False)
RH = TOY

def put(tr, b, s, t=0):
    tot = sum(float(x.split(":")[1]) for x in s.split()); assert abs(tot - 4) < 1e-3, (tr.role, b, tot, s)
    tr.bar(b, " ".join(x if x.startswith("R") else f"{N(midi(x.split(':')[0]) + t)}:{x.split(':')[1]}" for x in s.split()))
def tones(b, lo, hi): pcs = chord_pcs(S.chords[b]); return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def lh(b, pat, center=56): chord_tracks(S, LH, b, pat, center)
def pad(b, tr=None, c=62): chord_tracks(S, tr or PAD, b, "x---------------", c)
def stabs(b, ons=(7, 10, 13), center=66):
    v = sorted(voice(S.chords[b], center, 3))
    for j, t in enumerate(STAB):
        out, p = [], 0
        for o in ons:
            if o > p: out.append(f"R:{(o - p) / 4:g}")
            out.append(f"{N(v[j])}:0.5"); out.append("R:0.25"); p = o + 3
        if p < 16: out.append(f"R:{(16 - p) / 4:g}")
        t.bar(b, " ".join(out))
def run_down(b, at, beats):
    ton = 71; pent = [m for m in range(64, 96) if (m - ton) % 12 in (0, 2, 4, 7, 9)]; top = pent[-1]; n = int(beats * 6)
    evs = [(top - 1, 1 / 12), (top, 1 / 12)] + [(pent[-2 - q % (len(pent) - 2)], 1 / 6) for q in range(n - 1)]
    s = (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:{x:.5f}" for m, x in evs); rest = 4 - at - sum(x for _, x in evs)
    RUN.bar(b, s + (f" R:{rest:.5f}" if rest > 1e-3 else ""))
def run_up(b, at, beats):
    ts = (tones(b, 62, 95) * 2)[:int(beats * 6)]
    s = (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:{1 / 6:.5f}" for m in ts); rest = 4 - at - len(ts) / 6
    RUN.bar(b, s + (f" R:{rest:.5f}" if rest > 1e-3 else ""))

# ---------------- ベース ----------------
# 人間のベースのリズム（楽譜 3〜10小節め・21〜24小節め。(マス, 長さ)）。音は和音の根音・1オクターブ上・5度を順に（同じ音を続けない）
BR = [[(8, 2), (14, 1), (15, 1)], [(1, 2), (8, 1), (9, 1), (10, 2), (14, 1), (15, 1)], [(1, 1), (2, 2), (6, 1), (7, 3), (13, 1), (14, 1), (15, 1)],
      [(1, 2), (4, 1), (7, 1), (8, 2), (10, 1), (11, 1), (12, 1), (14, 1)], [(1, 2), (5, 1), (6, 1), (7, 1), (8, 1), (9, 1), (10, 1), (14, 1), (15, 1)],
      [(2, 2), (4, 1), (5, 2), (7, 1), (9, 1), (10, 1), (12, 1), (13, 2), (15, 1)], [(0, 4), (8, 2), (10, 1), (13, 3)], [(0, 1), (7, 2), (9, 1), (10, 1), (11, 1), (13, 3)]]
BRB = [[(2, 1), (3, 2), (5, 1), (6, 1), (7, 1), (10, 1), (11, 1), (12, 1), (13, 1), (14, 2)], [(2, 1), (3, 2), (5, 1), (6, 1), (7, 1), (10, 2), (12, 3)],
       [(2, 2), (5, 2), (8, 1), (9, 1), (10, 1), (12, 2), (14, 1), (15, 1)], [(0, 1), (2, 1), (5, 2), (9, 1), (10, 1), (11, 1), (12, 1), (13, 2)]]
def bass_human(b, rhythm):
    ch = S.chords[b]; r = low_root(ch, 28); cyc = [r, r + 12, r + 7, r + 12, r, r + 7]; out, p = [], 0
    for q, (o, L) in enumerate(rhythm):
        if o > p: out.append(f"R:{(o - p) / 4:g}")
        L = min(L, 16 - o); out.append(f"{N(cyc[q % len(cyc)] if q else r)}:{L / 4:g}"); p = o + L
    if p < 16: out.append(f"R:{(16 - p) / 4:g}")
    BSQ.bar(b, " ".join(out))
def bass(b, k, shadow=False, human=None):
    ch = S.chords[b]; r = low_root(ch, 28); f5 = r + 7; o = r + 12
    if human is not None: bass_human(b, human); shadow = None
    if shadow is None: pass
    elif shadow:                                                         # 影: 人間のベースのリズム（2・3・5 と 12・14 マス）。F# のペダル
        pr = 30 if ch in ("Bm9",) else r
        s = f"R:0.5 {N(pr)}:0.25 {N(pr)}:0.5 {N(pr)}:0.25 R:1.5 {N(r if pr != r else o)}:0.5 {N(f5)}:0.5"
    else:
        s = (f"{N(r)}:0.75 R:0.25 {N(o)}:0.25 R:0.25 {N(r)}:0.5 R:0.5 {N(f5)}:0.5 R:0.5 {N(o)}:0.5",
             f"{N(r)}:1 R:0.5 {N(f5)}:0.25 {N(o)}:0.25 R:1 {N(f5)}:0.5 {N(r)}:0.5",
             f"R:0.25 {N(r)}:0.75 R:0.25 {N(r)}:0.5 {N(o)}:0.25 R:0.5 {N(f5)}:0.75 R:0.25 {N(r)}:0.5")[k % 3]
    if shadow is not None: BSQ.bar(b, s)
    lr = low_root(ch, 28) if not shadow or ch != "Bm9" else 30; src = [e for e in BSQ.ev if b * 4 <= e[0] < b * 4 + 4]; out = []; t = b * 4.0
    for st, L, nn in sorted(src):
        if st > t + 1e-6: out.append(f"R:{st - t:g}")
        out.append(f"{N(lr)}:{L:g}"); t = st + L
    if t < b * 4 + 4 - 1e-6: out.append(f"R:{b * 4 + 4 - t:g}")
    SUB.bar(b, " ".join(out))

# ---------------- 人がたたいたようなドラム（ハイハットは人間の打楽器の型）----------------
KS = {"boom": [("X.....x.x.....x.", "....X..g.g..X..g"), ("X..x......X..x..", "....X.g.....X.g.")],
      "boom2": [("X.....x.x.x.....", "....X..g....X.gg"), ("X..x..x...X..x..", "..g.X..g..g.X...")],
      "half": [("X.....x...x.....", "........X......g"), ("X.........x..x..", "......g.X.......")],
      "kick": [("X.......X.......", NO)],
      "four": [("X...X...X...X...", "....X..g....X..."), ("X...X...X...X..x", "..g.X.......X.g.")],
      "build8": [("X.......X...X...", "x.g.x.g.x.g.x.x.")],
      "build16": [("X.......X.......", "g.g.x.x.xgxgxxXX")]}
VEL = {"k": {"X": 108, "x": 86}, "s": {"X": 116, "x": 98, "g": 38}}
SW8, SW16 = 0.0, 0.0
EVD = {"kick": [], "snare": [], "hihat": [], "crash": []}
def drums(b, mode, vs, hat=None, fill=False, crash=False, cut=None):
    kp, sp = KS[mode][b % len(KS[mode])]
    if fill: sp = sp[:12] + "gxxX"
    hp = HATS[hat % len(HATS)] if hat is not None else NO
    if crash: hp = "." + hp[1:]
    for pat, part in ((kp, "kick"), (sp, "snare"), (hp, "hihat")):
        for p, c in enumerate(pat):
            if c == ".": continue
            t = p / 4 + (SW8 / 6 if p % 4 == 2 else 0) + (SW16 / 12 if p % 2 == 1 else 0)
            t += 0.02 if (part == "snare" and c in "Xx") else (-0.006 + rnd.gauss(0, 0.004) if part == "snare" else (-0.005 + rnd.gauss(0, 0.007) if part == "hihat" else rnd.gauss(0, 0.004)))
            if cut is not None and t >= cut: continue
            if part == "hihat": v = (82 if p % 4 == 0 else 60 if p % 2 == 0 else 42) * (0.8 + 0.2 * vs) + rnd.gauss(0, 5)
            else: v = VEL["k" if part == "kick" else "s"][c] * (0.8 + 0.2 * vs) + rnd.gauss(0, 5)
            EVD[part].append((b * 4 + max(0.0, t), max(18, min(140, round(v))), ""))
    if crash: EVD["crash"].append((b * 4, round(108 * vs), ""))
def R_(x):
    out = []
    while x > 1e-4: d = min(x, 32.0); out.append(f"R:{d:.4f}"); x -= d
    return " ".join(out)
def drum_tokens(evs, total, name="x"):
    evs.sort(); out = []; t = 0.0
    for q, (st, v, mk) in enumerate(evs):
        if st < t - 1e-4: continue
        if st > t + 1e-4: out.append(R_(st - t))
        nx = evs[q + 1][0] if q + 1 < len(evs) else total; d = max(0.02, min(nx - st, 1.0)); out.append(f"{name}:{d:.4f}{mk}%{v}"); t = st + d
    if t < total - 1e-4: out.append(R_(total - t))
    return " ".join(out)

# ポップのベース（HH03 は人間のベースのリズムを使ったので、この曲は別に書く。似た曲チェックでベースの型が 100% 重なったため 2026-12-03）
POPB = [[(0, 3), (3, 1), (6, 2), (8, 3), (11, 1), (14, 2)], [(0, 2), (2, 2), (6, 1), (7, 1), (8, 4), (13, 3)],
        [(0, 6), (6, 2), (10, 2), (12, 4)], [(0, 1), (1, 1), (3, 3), (8, 2), (11, 2), (14, 1), (15, 1)],
        [(0, 4), (4, 2), (7, 1), (8, 2), (10, 2), (12, 1), (13, 3)], [(0, 2), (3, 1), (4, 4), (10, 1), (11, 1), (12, 4)]]
def put_hi(tr, b, s, t):                                 # 1オクターブ上の重ね: lead の音域（C7 まで）をこえる小節は、元の高さで重ねる
    hi = max((midi(x.split(":")[0]) for x in s.split() if not x.startswith("R")), default=0)
    put(tr, b, s, t if hi + t <= 96 else t - 12)
# ---------------- 書く ----------------
def climb(tr, b, t=0):                                     # 火花が上がる（楽譜の 25小節めの半音の駆け上がり）
    put(tr, b, RUN25, t)
def fall(tr, b):                                           # 最後だけ: 上から下へ落ちる1音
    tr.bar(b, "R:1 C7:0.25 R:0.25 B6:0.25 R:0.5 G6:0.25 R:0.5 C6:2" if False else "R:2 E6:0.25 R:0.75 C5:1")
LHP = ("x.....x...x.....", "..x.....x..x....", "x.....x.....x...", "...x....x.....x.")
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "こもったサビ":                                # 壁ごしの花火: こもった音の主題 → 4小節めで開く。前奏から音は大きめ（楽器で）
        if i < 3:
            put(MUF, b, THEME[i]); pump_chords(S, DARK, b, "x-------x--x----", 60); SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:4")
            drums(b, "kick", 0.7); BSQ.bar(b, "R:4")
            if i == 2: FX.bar(b, f"R:2 {FXK['riser']}:2")
        else:
            put(LEAD, b, THEME[3]); pump_chords(S, KFB, b, "x-------x--x----", 60); pad(b); bass(b, 0); drums(b, "half", 0.9, crash=True, cut=3.0)
    elif n in ("A1", "A2"):                                # 火をつける: トイピアノで主題。4つ打ちは弱め。ハイハットは人間の打楽器の型
        drums(b, "four", 0.6 if n == "A1" else 0.66, hat=i, fill=i % 8 == 7, crash=i == 0); bass(b, i, human=POPB[(i % 8) % 6]); lh(b, LHP[i % 4])
        if i % 2 == 0: put(TOY, b, THEME[i % 8], -12)          # Aメロは主題を1オクターブ下で、1小節おき（あいた小節は左手が答える＝間）
        elif i % 8 == 7: run_down(b, 0.5, 3.0)
        if n == "A2" and i >= 8 and i % 2 == 0: stabs(b)
        if i == 0: pad(b)
    elif n in ("B1", "B2"):                                # 火花がふくらむ: 戻りの上がる節。スネアが詰まり、最後は止める（間）
        k = i % 4; stop = 3.0 if n == "B1" else 2.0
        mode = "four" if i < 4 else ("build8" if i < 7 else "build16")
        drums(b, mode, 0.6 + 0.02 * i, hat=i + 2 if i < 6 else None, cut=stop if last else None); bass(b, i, human=POPB[(k) % 6])
        put(TOY, b, BACK[k]) if not last else TOY.bar(b, " ".join(BACK[k].split()[:4]) + f" R:{4 - sum(float(x.split(':')[1]) for x in BACK[k].split()[:4]):g}")
        if k % 2 == 0: stabs(b)
        lh(b, LHP[(i + 1) % 4])
        if i == 6: FX.bar(b, f"R:2 {FXK['riser']}:2")
    elif n.startswith("サビ") or n == "大サビ":            # パチパチ咲く: KFB の和音・ハーフタイム・グロッケンの重ね。8小節めで火花が上がる
        up = 1 if n in ("サビ3", "大サビ") else 0; big = up == 1
        drums(b, "half", 1.0, hat=i + 4, fill=i % 4 == 3, crash=i % 8 == 0)
        pump_chords(S, KFB, b, ("x-------x--x----", "x-----x---x--x--")[i % 2], 60); bass(b, i, human=POPB[((i + 2) % 8) % 6])
        if i % 8 == 7: climb(LEAD, b, up); climb(RUN, b, up) if big else None
        else:
            put(LEAD, b, THEME[i % 8], up); put_hi(GLO, b, THEME[i % 8], up + 12)
        if n == "大サビ" and i % 4 == 3: pirorin(PIRO, S, b, 76, 95, n=8, at=2.0, k=b)
        if i % 8 == 4: stabs(b)
        if i == 0 and n != "サビ3": FX.bar(b, f"{FXK['impact']}:2 R:2")      # サビ3 の頭は打ち上げの音を入れない（仕上げの音量が一瞬下がるため）
        pad(b) if i % 4 == 0 else None
    elif n == "ブレイク":                                   # 風でゆれる: オルゴールとパッドだけ（楽譜の出だし）
        put(BOX, b, (OPEN + OPEN)[i]); pad(b) if i % 2 == 0 else None; SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:4") if i >= 2 else None
        if last: drums(b, "kick", 0.6); FX.bar(b, f"R:2 {FXK['riser']}:2")
    elif n == "間奏":                                       # 鍵盤の早弾き＋火花の駆け上がり
        drums(b, "four", 0.74, hat=i + 3, fill=i % 4 == 3); bass(b, i, human=POPB[((i + 1) % 8) % 6]); lh(b, LHP[i % 4])
        k = i % 4
        if k == 0: climb(RUN, b)
        elif k == 1: run_down(b, 0.0, 4.0)
        elif k == 2: put(TOY, b, THEME[0]); 
        else: run_up(b, 0.0, 3.0); stabs(b, (13,))
    elif n == "Dメロ":                                      # 玉がふるえる: ロ短調。ドラムなし → 最後の2小節はキックだけ
        if i >= 6: drums(b, "kick", 0.7)
        bass(b, i, shadow=True); put(BOX, b, SHADOW[i]); put(LH[0], b, SHADOW[i], -12)
        if i % 4 == 0: pad(b, DARK, 60)
        if i == 0: FX.bar(b, f"{FXK['down']}:2 R:2")
    elif n == "ため":                                       # 息を止める: 1小節めは和音だけ、2小節めは上がる効果音だけ
        if i == 0: pad(b); SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:4"); put(BOX, b, END[0])
        else: FX.bar(b, f"{FXK['riser']}:4")
    elif n == "おわり":                                     # 主題をオルゴールだけでゆっくり → 1音が落ちて終わる
        if i < 4:
            put(BOX, b, THEME[i], 1); pad(b) if i % 2 == 0 else None; SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:4") if i < 2 else None
            if i < 2: drums(b, "half", 0.7 - 0.1 * i)
        elif i == 4: BOX.bar(b, "C6:1 R:3"); pad(b)
        else: fall(BOX, b)
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。ポップな Kawaii future bass・132・ロ長調 → サビ3 から半音上。人間の楽譜（12/3 16:03・PDF）の右手の節を芯にした（HH03 と同じ素材で、"
          "テンポ・ノリ・音色・始まり方・終わり方を変えた）。こもったサビで始まり、楽譜の半音の駆け上がりを火花にして、最後に1音が落ちて終わる")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="tight", human=0.22, kick=0.8)
js = _j.load(open(sys.argv[1])); js.pop("swing", None)
ref = {p["instrument"]: p for p in _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "drum-refs", "prog100-naked.json")))["parts"]}
js["parts"] = [p for p in js["parts"] if not (p["instrument"] in ("kick", "snare", "hihat", "tom", "crash") and p["notes"].startswith("g:"))]
for part, nm_ in (("kick", "x"), ("snare", "x"), ("hihat", "x"), ("crash", "C2")):
    if not EVD[part]: continue
    p = copy.deepcopy(ref[part]); p["role"] = {"kick": "キック（人のノリ）", "snare": "スネア（人のノリ）", "hihat": "ハイハット（人間の打楽器の型）", "crash": "シンバル"}[part]
    p["notes"] = drum_tokens(EVD[part], S.nb * 4, nm_); p["volume"] = round(p["volume"] * 0.7, 4); p["human"] = 0.15; p.pop("push", None); js["parts"].append(p)
_j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
