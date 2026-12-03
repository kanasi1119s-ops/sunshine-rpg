# HH 03「4時3分の宿題」（仮）Homework at 4:03 — インスト。Kawaii future bass × ヒップホップ。120・ロ長調 ⇄ ロ短調（影の場面）。約4分16秒。
# 2026-12-03 人間「おk。これ使って曲を作成して」（MIDI: 2026-12-03 16:03・120・ロ長調・Synth RH／Synth LH／Synth Bass／Percussion・27小節）
#   「下書きのまま」と同じく、人間が作った節をこの曲の芯にする（右手の音は、オクターブの重なりを整理して、そのまま使う）。
# 楽譜から読みとった素材（人間が作ったもの）:
#   ・主題（4〜10小節め）: E・D#・C# → C#・D#・E → F#・高い C#・A#（行って戻る）／半音で上がる D・E・F・G・G#／C と C# の半音のゆれ
#   ・走り（8小節め）: F# から半音で駆け上がり、16分3つずつの3つ打ちの和音（7・10・13 マスめ）
#   ・影（13〜19小節め）: 低い所でつぶやく D・E・E・F・E・D・C#（ロ短調。ここで転調）。ドラムは鳴っていない。ベースは 2・3・5 と 12・14 マスめ
#   ・戻り（21〜24小節め）: A# から下りて F#・C# で長調へ戻る／半音の上がり
#   ・打楽器: 1つの音で、8分と16分のこまかい型 → ハイハットの型にそのまま使う
#   ・終わり（26〜28小節め）: D# と B の重ね音をのばす
# 物語: 夕方4時3分、宿題を広げたまま窓の外を見ている。明るい主題（考えが走る）と、ロ短調の影（解けない問題）が交互に来て、最後に解けて主題が全開になる。
# 場面と強さ: ピアノだけで楽譜の出だし（小）→ 主題＋ドラム（中）→ 走り → サビ（強）→ 影（ドラムなし・いちばん静か）→ 戻り → 2周め
#   → 鍵盤の早弾きの間奏 → 影2（半分の速さのドラム）→ 戻り → 最後のサビ（最大）→ D# と B の重ね音で終わる
# 主役の右手は、自動の「アヴォイドノート直し」をかけない（人間の半音のゆれを残す）。そのため名前に「旋律」「リード」を入れず、mono にしない。
import sys, random, copy, os, json as _j
from cc4_lib import *
VOCAL = False
rnd = random.Random(1603)

S = Song("83", "shukudai", "4時3分の宿題（仮）", "Homework at 4:03", 120, 4, "B", "major", "Kawaii future bass × ヒップホップ（インスト・人間の楽譜から）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
THEME_CH = ["Emaj9", "C#m9", "G#m9", "G#m11", "C#7", "F#13", "G#m7", "Bmaj9"]
RUN_CH = ["F#13", "G#m7", "F#13", "Bmaj9"]
SHADOW_CH = ["Bm9", "G#m7b5", "Bm9", "Gmaj7", "A6", "Bm7", "F#7", "F#13"]
BACK_CH = ["F#13", "G#m9", "D#7", "C#m9"]
SCN = [("はじまり", 4, "intro", ["Gmaj7", "Emaj9", "C#m9", "G#m9"]), ("主題1", 16, "verse", THEME_CH), ("走る1", 4, "pre", RUN_CH), ("サビ1", 16, "chorus", THEME_CH),
       ("影1", 8, "bridge", SHADOW_CH), ("戻る1", 4, "pre", BACK_CH), ("主題2", 8, "verse", THEME_CH), ("走る2", 4, "pre", RUN_CH), ("サビ2", 16, "chorus", THEME_CH),
       ("間奏", 12, "solo", THEME_CH + THEME_CH[:4]), ("影2", 8, "bridge", SHADOW_CH), ("戻る2", 4, "pre", BACK_CH), ("サビ3", 16, "chorus", THEME_CH),
       ("おわり", 4, "outro", ["G#m7", "F#13", "Bmaj9", "Bmaj9"])]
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

# ---------------- 音色 ----------------
LPf = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
RH = S.track("楽譜の右手（ピアノ）", "piano", volume=0.11, pan=0.06, reverb=0.2, sustain=0.45)
RH8 = S.track("楽譜の右手（1オクターブ上・矩形波）", "keys", patch="kfbSquarePluck", volume=0.026, pan=-0.22, reverb=0.22, fx=[LPf(5600), DL(0.75, 0.14, 0.24)])
RUN = S.track("ピアノの早弾き", "piano", volume=0.085, pan=0.16, reverb=0.2, sustain=0.35)
LH = [S.track(f"左手（FM の電子ピアノ）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.04, pan=(-0.18, -0.06, 0.08)[i], reverb=0.18, fx=[LPf(4200)]) for i in range(3)]
LHM = S.track("左手（影で右手をなぞる・FM の電子ピアノ）", "keys", patch="surgeKeysFmEPiano135", volume=0.045, pan=-0.12, reverb=0.2, fx=[LPf(3800)])
KFB = [S.track(f"KFB の和音（ポワン）{i + 1}", "pad", patch="kfbPowanChord", volume=0.02, pan=(-0.3, -0.12, 0.0, 0.12, 0.3)[i], reverb=0.15, duck=DUCK, fx=rack_supersaw(180, 4600)) for i in range(5)]
STAB = [S.track(f"3つ打ちの和音（DX の電子ピアノ）{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.04, pan=(-0.2, 0.0, 0.2)[i], reverb=0.16, fx=[LPf(5800)]) for i in range(3)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.02, pan=(-0.3, 0.3, 0)[i], reverb=0.4, fx=[LPf(4200)]) for i in range(3)]
DARK = [S.track(f"影のパッド{i + 1}", "pad", patch="kfbMellowChord", volume=0.026, pan=(-0.25, 0.25, 0)[i], reverb=0.35, fx=[LPf(1800)]) for i in range(3)]
SUB = S.track("ベース（低い正弦波）", "bass", patch="kfbSub", volume=0.085, pan=0, duck=0.3)
BSQ = S.track("ベース（あたたかい矩形波）", "bass", patch="surgeBassWarmSquare", volume=0.055, pan=0, duck=0.2, fx=[LPf(1500)])
PIRO = S.track("ピロピロピーン", "keys", patch="kfbSquarePluck", volume=0.036, pan=0.28, reverb=0.2, fx=[LPf(5800), DL(0.75, 0.24, 0.32)])
FX = S.track("効果音", "guitar", patch="kawaiiFx", volume=0.036, pan=-0.05, reverb=0.3, modulate=False)
CLAP = S.track("手びょうし", "guitar", patch="kawaiiFx", volume=0.04, pan=0.08, reverb=0.16, modulate=False)

def put(tr, b, s, t=0):
    tot = sum(float(x.split(":")[1]) for x in s.split()); assert abs(tot - 4) < 1e-3, (tr.role, b, tot, s)
    tr.bar(b, " ".join(x if x.startswith("R") else f"{N(midi(x.split(':')[0]) + t)}:{x.split(':')[1]}" for x in s.split()))
def tones(b, lo, hi): pcs = chord_pcs(S.chords[b]); return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def lh(b, pat, center=56): chord_tracks(S, LH, b, pat, center)
def pad(b, tr=PAD, c=62): chord_tracks(S, tr, b, "x---------------", c)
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
    ts = (tones(b, 62, 98) * 2)[:int(beats * 6)]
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
    ch = S.chords[b]; r = low_root(ch, 33); cyc = [r, r + 12, r + 7, r + 12, r, r + 7]; out, p = [], 0
    for q, (o, L) in enumerate(rhythm):
        if o > p: out.append(f"R:{(o - p) / 4:g}")
        L = min(L, 16 - o); out.append(f"{N(cyc[q % len(cyc)] if q else r)}:{L / 4:g}"); p = o + L
    if p < 16: out.append(f"R:{(16 - p) / 4:g}")
    BSQ.bar(b, " ".join(out))
def bass(b, k, shadow=False, human=None):
    ch = S.chords[b]; r = low_root(ch, 33); f5 = r + 7; o = r + 12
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
    lr = low_root(ch, 26) if not shadow or ch != "Bm9" else 30; src = [e for e in BSQ.ev if b * 4 <= e[0] < b * 4 + 4]; out = []; t = b * 4.0
    for st, L, nn in sorted(src):
        if st > t + 1e-6: out.append(f"R:{st - t:g}")
        out.append(f"{N(lr)}:{L:g}"); t = st + L
    if t < b * 4 + 4 - 1e-6: out.append(f"R:{b * 4 + 4 - t:g}")
    SUB.bar(b, " ".join(out))

# ---------------- 人がたたいたようなドラム（ハイハットは人間の打楽器の型）----------------
KS = {"boom": [("X.....x.x.....x.", "....X..g.g..X..g"), ("X..x......X..x..", "....X.g.....X.g.")],
      "boom2": [("X.....x.x.x.....", "....X..g....X.gg"), ("X..x..x...X..x..", "..g.X..g..g.X...")],
      "half": [("X.....x...x.....", "........X......g"), ("X.........x..x..", "......g.X.......")],
      "kick": [("X.......X.......", NO)]}
VEL = {"k": {"X": 108, "x": 86}, "s": {"X": 116, "x": 98, "g": 38}}
SW8, SW16 = 0.3, 0.15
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

# ---------------- 書く ----------------
LHP = ("x.....x...x.....", "..x.....x..x....", "x.....x.....x...", "...x....x.....x.")
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "はじまり":                                    # ピアノだけで楽譜の出だし（ドラムなし）
        put(RH, b, (OPEN + THEME[:2])[i]); lh(b, "x---------------" if i < 2 else "x-------x-------"); pad(b) if i == 0 else None
        SUB.bar(b, f"{N(low_root(S.chords[b], 26))}:4") if i >= 2 else None
        if last: FX.bar(b, f"R:2 {FXK['riser']}:2")
    elif n.startswith("主題"):                             # 主題: 楽譜の右手。ドラムのハイハットは人間の打楽器の型
        drums(b, "boom", 0.86, hat=i, fill=i % 8 == 7, crash=i == 0); bass(b, i, human=BR[i % 8]); lh(b, LHP[i % 4])
        put(RH, b, THEME[i % 8])
        if i % 8 == 7: run_down(b, 0.5, 3.0)                # 主題の8小節めは休み → ピアノの早弾き
        if i == 8: pad(b)
    elif n.startswith("走る"):                             # 走り: 半音で駆け上がり → 3つ打ちの和音
        drums(b, "boom2", 0.92, hat=i + 2, fill=last); bass(b, i, human=BR[(5, 6, 5, 7)[i]]); put(RH, b, (THEME[4], THEME[5], THEME[4], THEME[6])[i])
        if i % 2 == 0: stabs(b)
        if last: FX.bar(b, f"R:2 {FXK['riser']}:2")
    elif n.startswith("サビ"):                             # サビ: 主題を KFB の和音で。矩形波が1オクターブ上で重なる
        big = n == "サビ3"; drums(b, "boom2", 1.0, hat=i + 4, fill=i % 4 == 3, crash=i % 8 == 0)
        for at in (1, 3): CLAP.bar(b, f"R:{at:g} {FXK['clap']}:0.5 R:{3.5 - at:g}") if at == 1 else None
        CLAP.bar(b, f"R:1 {FXK['clap']}:0.5 R:1.5 {FXK['clap']}:0.5 R:0.5")
        pump_chords(S, KFB, b, ("x-------x--x----", "x-----x---x-----")[i % 2], 60); bass(b, i, human=BR[i % 8])
        put(RH, b, THEME[i % 8]); put(RH8, b, THEME[i % 8], 12) if (big or i >= 8) and i % 8 != 7 else None
        if i % 8 == 4: stabs(b)
        if i % 8 == 7: (run_down(b, 0.5, 3.0) if i < 8 else PIRO.bar(b, "R:4")); pirorin(PIRO, S, b, 74, 98, n=8, at=1.0, k=b) if i >= 8 else None
        if i == 0: FX.bar(b, f"{FXK['impact']}:2 R:2")
        if i % 8 == 0: pad(b)
    elif n.startswith("影"):                               # 影: ロ短調。低くつぶやく節。影1 はドラムなし、影2 は半分の速さ
        if n == "影2": drums(b, "half", 0.8, hat=(i % 4) + 4, fill=last)
        elif i >= 6: drums(b, "kick", 0.7)
        bass(b, i, shadow=True); put(RH, b, SHADOW[i]); put(LHM, b, SHADOW[i], -12)
        if i % 4 == 0: pad(b, DARK, 60)
        if i == 0: FX.bar(b, f"{FXK['down']}:2 R:2")
    elif n.startswith("戻る"):                             # 戻り: 長調へ戻る（楽譜の 21〜24小節め）
        drums(b, "boom" if n == "戻る1" else "boom2", 0.88, hat=i, fill=last); bass(b, i, human=BRB[i]); lh(b, LHP[(i + 1) % 4])
        put(RH, b, BACK[i])
        if last: FX.bar(b, f"R:2 {FXK['riser']}:2")
    elif n == "間奏":                                       # 鍵盤の早弾きの番（楽譜の 25小節めの半音の駆け上がりをはさむ）
        drums(b, "boom", 0.9, hat=i + 3, fill=i % 4 == 3); bass(b, i, human=BR[(i + 1) % 8]); lh(b, LHP[i % 4])
        k = i % 4
        if k == 0: put(RH, b, RUN25)
        elif k == 1: run_down(b, 0.0, 4.0)
        elif k == 2: put(RH, b, THEME[0]); run_up(b, 2.0, 2.0) if False else None
        else: run_up(b, 0.0, 3.0); stabs(b, (13,))
    elif n == "おわり":                                     # 楽譜の終わり: D# と B の重ね音をのばす
        if i < 2:
            drums(b, "half", 0.7 - 0.1 * i, hat=i); put(RH, b, END[i]); lh(b, "x-------x-------"); bass(b, i)
        elif i == 2:
            RH.bar(b, "B4:4"); LHM.bar(b, "D#4:4"); pad(b); SUB.bar(b, f"{N(35)}:4"); EVD["crash"].append((b * 4, 80, ""))
        else: pad(b)
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。Kawaii future bass × ヒップホップ・120・ロ長調 ⇄ ロ短調。人間の楽譜（12/3 16:03）の右手の節を芯にした。主題（行って戻る節・半音のゆれ）、"
          "走り（半音の駆け上がり＋3つ打ちの和音）、影（ロ短調でつぶやく節＝転調）、戻り、打楽器の型をハイハットに、終わりの D#・B の重ね音。ピアノの早弾きの間奏")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"はじまり": 8.0, "サビ1": 1.2, "サビ2": 1.2, "サビ3": 2.0}, swing=SW16, feel="laidback", human=0.25, kick=0.72)
js = _j.load(open(sys.argv[1])); js["swing"] = SW8
ref = {p["instrument"]: p for p in _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "drum-refs", "prog100-naked.json")))["parts"]}
js["parts"] = [p for p in js["parts"] if not (p["instrument"] in ("kick", "snare", "hihat", "tom", "crash") and p["notes"].startswith("g:"))]
for part, nm_ in (("kick", "x"), ("snare", "x"), ("hihat", "x"), ("crash", "C2")):
    if not EVD[part]: continue
    p = copy.deepcopy(ref[part]); p["role"] = {"kick": "キック（人のノリ）", "snare": "スネア（人のノリ）", "hihat": "ハイハット（人間の打楽器の型）", "crash": "シンバル"}[part]
    p["notes"] = drum_tokens(EVD[part], S.nb * 4, nm_); p["volume"] = round(p["volume"] * 0.85, 4); p["human"] = 0.15; p.pop("push", None); js["parts"].append(p)
_j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
