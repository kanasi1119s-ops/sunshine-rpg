# CQ 01「探して」（仮）Find Me — インスト。キュートコア（Kawaii future bass が主体）・180・変ニ長調 → ドロップ2 から2つ上（変ホ長調）。約4分5秒。ドロップ3 は32小節（最後の8小節は呼びかけ・答え・フックが全部重なる）。
# 2026-12-03 v1（7.17）をステムで測ると、和音の電子ピアノが旋律より 4〜5dB 大きく、ドロップの KFB の和音が小さく、どの場面もほぼ同じ大きさだった → 旋律 +3dB・電子ピアノ −6dB・KFB +4dB・ベース −2dB・Aメロのドラムを弱く。
# v2（6.96）: ステムごとの点で、ベース（FM のベース）が 6.77 といちばん低かった → はずむポップのベース（surgeBassPop）に。旋律は +1.5dB にもどす。
# v3（6.82）: 場面ごとの点でドロップと足音だけ 6 点台。ドロップの部分だけ書き出して和音の音色を比べた（曲がって入る和音 6.36・すくい上げる和音 7.42・ワイドなスーパーソウ 6.43・ポワン 6.41・あたたかく歪んだ和音 7.81）→ kfbWarmDrive に。
# v6（7.45）: 足音の場面だけ書き出すと、スネアの連打（32分）と「ピッ」が点を下げていた（なしで +0.4）→ 連打は8分→16分まで・弱く、「ピッ」は −3dB で丸く。
#   動く和音の芯は、こわれる刻みの速さが 1/4→1/8→1/16 と変わる所で出す。
# 呼びかけのリズムは「付点8分・16分・8分・16分・休み」（ありふれた 8分×4＋4分×2 だと、似た曲チェックでリズムが 76% 重なったため）。
# 役割名に「リード」「旋律」を入れない（自動のアヴォイドノート直しで、書いた節が変わらないように）。
# 2026-12-03 人間「探してという曲をテンポ180のキュートコアで作ってください。ドラムも電子寄りにしてください。」
# 物語: かくれんぼを、隠れている子の側から。鬼が10から数える（ベルが1音ずつ下がる）→「もう・いい・かい」（矩形波）と「まだ・だよ」（FM のベル）
#   → 足音が近づく（鬼の「ピッ」が速くなる）→ ドロップ（かわいいリードの下で電子ドラムがこわれる）→ かくれる（オルゴールと心臓のキックだけ）
#   → 物かげ（半音ずつ下がる和音）→ ドロップ2（2つ上）→ 見つからない（Ⅳ→Ⅳm・ドラムなし・「ピッ」が遠ざかる）→ 鬼ごっこ（ブレイクコアの爆発）
#   → ドロップ3（呼びかけと答えが同時に）→ みつけた（「ピッ」が速くなり、和音がグリッチで細かく切れて、ぷつっと止まる）。
# この曲だけの音: 鬼の「ピッ」（DX のベル）。場面ごとに近づいて速くなり、最後は見つかった瞬間に音がこわれて止まる。
# キュートコアの決まり（docs/sound/cutecore-rules.md）から: かわいい × 過激のぶつかり（ドロップでクラッシュした和音の刻みとグリッチ）・KFB のドロップ（半分の速さ・浅いポンプ・1拍前は全員休み）
#   ・動く和音（ピッチが曲がって入る kfbBendSaw）・Ⅱm→♭Ⅱm→Ⅰm→Ⅴ の半音下り・2回めのドロップで +2・ブレイクコアの爆発（2〜4小節）・Ⅳ→Ⅳm。声のチョップは使わない（声なしの曲）。
# ドラムは電子（--drums electro・アナログのドラムマシン風）。手で叩いたずれは小さく（機械のノリ）、強弱はつける。
# 学び（2026-12-03）を最初から: 旋律はすべて lead（C3〜C7）／MIDI のチャンネルは15まで（和音のパートは pan をそろえる）／前奏は場面の音量（gains）で持ち上げない。
import sys, random, copy, os, json as _j
from cc4_lib import *
VOCAL = False
rnd = random.Random(180)

S = Song("85", "sagashite", "探して（仮）", "Find Me", 180, 4, "Db", "major", "キュートコア（Kawaii future bass が主体・インスト）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags.replace("--drums naked", "--drums electro") + " --space room --space-wet 0.1"
A_CH = ["Gbmaj7", "F7", "Bbm7", "Db7"]                                   # Ⅳ△7 → Ⅲ7 → Ⅵm7 → Ⅰ7（ぐるぐる）
DROP_CH = ["Gbmaj9", "Ab6", "Fm7", "Bbm9", "Ebm9", "Dm9", "Dbm9", "Ab7"]  # 後半は Ⅱm → ♭Ⅱm → Ⅰm → Ⅴ の半音下り
SHADE_CH = ["Ebm9", "Dm9", "Dbm9", "Ab7", "Gbmaj7", "Gbm7", "Fm7", "Absus4"]
LOST_CH = ["Gbmaj9", "Gbm9", "Dbmaj9", "Bbm9", "Gbmaj9", "Gbm9", "Fm7", "Absus4"]   # Ⅳ → Ⅳm（ふっと切ない）
COUNT_CH = ["Dbmaj9", "Dbmaj9", "Gbmaj7", "Gbmaj7", "Bbm9", "Bbm9", "Absus4", "Ab7"]
UP2 = {"Gbmaj9": "Abmaj9", "Ab6": "Bb6", "Fm7": "Gm7", "Bbm9": "Cm9", "Ebm9": "Fm9", "Dm9": "Em9", "Dbm9": "Ebm9", "Ab7": "Bb7", "Absus4": "Bbsus4"}
up = lambda L: [UP2[c] for c in L]
SCN = [("かぞえる", 8, "intro", COUNT_CH), ("もういいかい", 16, "verse", A_CH), ("足音1", 8, "pre", ["Gbmaj7", "F7", "Bbm7", "Absus4"]),
       ("ドロップ1", 24, "chorus", DROP_CH), ("かくれる", 8, "break", ["Gbmaj7", "Fm7", "Bbm9", "Absus4"]), ("まだだよ", 16, "verse", A_CH),
       ("物かげ", 8, "pre", SHADE_CH), ("足音2", 8, "pre", ["Gbmaj7", "Ab6", "Fm7", "Bbsus4"]), ("ドロップ2", 24, "chorus", up(DROP_CH)),
       ("見つからない", 16, "bridge", LOST_CH), ("鬼ごっこ", 8, "pre", ["Abmaj9", "Bb6", "Gm7", "Bbsus4"]), ("ドロップ3", 32, "chorus", up(DROP_CH)),
       ("みつけた", 8, "outro", ["Abmaj9", "Bb6", "Gm7", "Cm9", "Abmaj9", "Bb6", "Ebmaj9", "Ebmaj9"])]
for n, L, k, chs in SCN: S.scene(n, L, k, (chs * (L // len(chs) + 1))[:L])
D = S.drumkit(); LY = Lyrics(S)

# ---------------- 節（この曲のために書いた。変ニ長調で書き、ドロップ2 から +2）----------------
CALL = ["Ab5:0.75 Ab5:0.25 Bb5:0.5 Ab5:0.25 R:0.25 F5:0.75 Db5:1.25", "Ab5:0.75 Ab5:0.25 Bb5:0.5 Ab5:0.25 R:0.25 F5:0.5 Gb5:1.5",
        "Ab5:0.75 Ab5:0.25 Bb5:0.5 Ab5:0.25 R:0.25 Db6:0.75 Bb5:1.25", "Ab5:0.75 F5:0.75 R:0.5 Db6:2"]                 # もう・いい・かい（4つめは「もう・いい・よ？」）
ANS = ["R:0.75 Eb5:0.25 Eb5:0.5 R:0.25 Db5:0.25 Ab4:2", "Eb5:0.25 Eb5:0.25 F5:0.5 R:0.25 Eb5:0.25 Db5:0.5 Bb4:0.25 Ab4:1.75",
       "R:0.75 F5:0.25 Eb5:0.5 R:0.25 Db5:0.25 Bb4:1 R:1", "R:1.25 Eb5:0.25 Db5:0.5 Ab4:0.75 Bb4:1.25"]                  # まだ・だよ
HOOK = ["Ab5:0.25 Ab5:0.25 Bb5:0.25 Ab5:0.25 R:0.25 F5:0.5 Db5:0.25 R:0.5 Db6:0.75 Bb5:0.25 R:0.5",
        "Ab5:0.5 Gb5:0.25 F5:0.25 R:0.25 Eb5:0.75 Db5:0.5 R:0.5 Eb5:0.25 F5:0.25 Ab5:0.5",
        "Ab5:0.25 Ab5:0.25 Bb5:0.25 Ab5:0.25 R:0.25 F5:0.5 Db5:0.25 R:0.5 Eb6:0.75 Db6:0.25 R:0.5",
        "C6:0.5 Bb5:0.5 Ab5:0.5 R:0.5 F5:0.25 Gb5:0.25 F5:0.25 Eb5:0.25 Db5:1"]
HOOKB = ["Ab5:0.5 R:0.25 Ab5:0.25 Bb5:0.5 Ab5:0.25 F5:0.25 R:0.5 Db6:1 Bb5:0.5", "Ab5:0.25 Gb5:0.25 F5:0.5 Eb5:0.25 R:0.25 Db5:0.5 R:0.5 F5:0.5 Eb5:0.5 Db5:0.5",
         "Ab5:0.5 R:0.25 Ab5:0.25 Bb5:0.5 Ab5:0.25 F5:0.25 R:0.5 Eb6:1 Db6:0.5", "C6:0.75 Bb5:0.25 Ab5:0.5 F5:0.5 Gb5:0.5 Ab5:0.5 Db6:1"]
HOOK2 = ["R:2 Eb6:0.25 Db6:0.25 Bb5:0.5 Ab5:1", "R:2.5 Db6:0.25 Eb6:0.25 F6:1", "R:2 Gb6:0.25 F6:0.25 Eb6:0.5 Db6:1", "R:1 Eb6:0.5 Db6:0.5 Bb5:0.5 Ab5:1.5"]   # 対旋律（答えの形を高く）
SHADE = ["Gb5:1 F5:0.5 Eb5:0.5 R:0.5 Eb5:0.25 F5:0.25 Gb5:1", "F5:1 E5:0.5 D5:0.5 R:0.5 D5:0.25 E5:0.25 F5:1",
         "E5:1 Eb5:0.5 Db5:0.5 R:0.5 Db5:0.25 Eb5:0.25 E5:1", "Eb5:1.5 C5:0.5 Ab4:2"]                   # 物かげ: 半音ずつ下がる和音にそって下がる
LOST = ["Db6:2 Bb5:1 Ab5:1", "A5:2 Gb5:2", "Ab5:1.5 F5:0.5 Db5:2", "R:4"]                                # 見つからない: ゆっくり（Ⅳm で A が出る）
COUNT = [85, 84, 82, 80, 78, 77, 75, 73, 72, 70]                                                         # 10 から数える（Db6 から1音ずつ下がる）

# ---------------- 音色（14 チャンネル）----------------
LPf = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
CALLT = S.track("もう・いい・かい（矩形波）", "lead", patch="kfbSquareLead", volume=0.06, pan=-0.12, reverb=0.2, fx=[LPf(6200), DL(0.75, 0.12, 0.2)])
ANST = S.track("まだ・だよ（FM のベルのプラック）", "lead", patch="kfbFmBellPluck", volume=0.07, pan=0.14, reverb=0.24, fx=[LPf(6800)])
HOOKT = S.track("フック（フォルマントの声のような音）", "lead", patch="kfbFormantLead", volume=0.07, pan=0.0, reverb=0.2, fx=[LPf(6400), DL(0.75, 0.1, 0.18)])
BELL = S.track("数えるベル", "lead", patch="kfbBellStack", volume=0.075, pan=0.0, reverb=0.4, fx=[LPf(7000)])
BOX = S.track("オルゴール（テープの箱）", "lead", patch="kfbTapeBox", volume=0.055, pan=0.08, reverb=0.35, fx=[LPf(6500)])
PING = S.track("鬼の「ピッ」（DX のベル）", "lead", patch="kfbDxBell", volume=0.021, pan=0.3, reverb=0.3, fx=[LPf(6000), DL(0.5, 0.2, 0.25)])
CH = [S.track(f"KFB のあたたかく歪んだ和音{i + 1}", "pad", patch="kfbWarmDrive", volume=0.065, pan=0, reverb=0.16, duck=DUCK, fx=rack_supersaw(180, 4300)) for i in range(4)]
STAB = [S.track(f"こわれる和音の刻み{i + 1}", "keys", patch="kfbCrushStab", volume=0.024, pan=0.05, reverb=0.12, fx=[LPf(5200)]) for i in range(3)]
PAD = [S.track(f"きらきらのパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.02, pan=0, reverb=0.4, fx=[LPf(5000)]) for i in range(3)]
KEYS = [S.track(f"和音の電子ピアノ{i + 1}", "keys", patch="kfbDxTineEp", volume=0.011, pan=-0.05, reverb=0.18, fx=[LPf(4800)]) for i in range(3)]
SUB = S.track("サブベース（低い正弦波）", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
BAS = S.track("ベース（はずむポップのベース）", "bass", patch="surgeBassPop", volume=0.04, pan=0, duck=0.2, fx=[LPf(1800)])
PIRO = S.track("ピロピロピーン", "lead", patch="kfbSquarePluck", volume=0.03, pan=0.28, reverb=0.2, fx=[LPf(5800), DL(0.75, 0.24, 0.32)])
FX = S.track("効果音", "guitar", patch="kawaiiFx", volume=0.034, pan=-0.05, reverb=0.3, modulate=False)

def put(tr, b, s, t=0):
    tot = sum(float(x.split(":")[1]) for x in s.split()); assert abs(tot - 4) < 1e-3, (tr.role, b, tot, s)
    tr.bar(b, " ".join(x if x.startswith("R") else f"{N(midi(x.split(':')[0]) + t)}:{x.split(':')[1]}" for x in s.split()))
def chords(tr, b, pat, c): chord_tracks(S, tr, b, pat, c)
def ping(b, every, at=0.0, hi=92, n=None):                 # 鬼の「ピッ」: every 拍ごと（n 回まで）
    out, t, k = [], 0.0, 0
    if at: out.append(f"R:{at:g}"); t = at
    while t + every <= 4 + 1e-6 and (n is None or k < n):
        L = min(every, 0.25); out.append(f"{N(hi)}:{L:g}"); r = every - L
        if r > 1e-6: out.append(f"R:{r:g}")
        t += every; k += 1
    if t < 4 - 1e-6: out.append(f"R:{4 - t:g}")
    PING.bar(b, " ".join(out))
def stutter(b, div, center=64, gate=0.5):                  # こわれる和音: div 拍ごとに切った和音（グリッチ）
    v = sorted(voice(S.chords[b], center, 3)); n = int(round(4 / div))
    for j, t in enumerate(STAB):
        t.bar(b, " ".join(f"{N(v[j])}:{div * gate:g} R:{div * (1 - gate):g}" for _ in range(n)))
def stab3(b, ons=(0, 3, 6), center=64):                    # 3・3・2 の刻み
    v = sorted(voice(S.chords[b], center, 3));
    for j, t in enumerate(STAB):
        out, p = [], 0
        for o in ons:
            if o > p: out.append(f"R:{(o - p) / 4:g}")
            out.append(f"{N(v[j])}:0.25"); p = o + 1
        if p < 16: out.append(f"R:{(16 - p) / 4:g}")
        t.bar(b, " ".join(out))

# ---------------- ベース（この曲のために書いた型。(16分のマス, 長さ, 音の役)。役 r=根音 o=オクターブ 5=5度 a=次の根音へ半音で近づく）----------------
BPAT = {"verse": [[(0, 3, "r"), (3, 1, "o"), (6, 2, "5"), (8, 2, "r"), (11, 1, "o"), (12, 2, "5"), (15, 1, "a")],
                  [(0, 2, "r"), (2, 1, "r"), (4, 2, "o"), (7, 1, "5"), (8, 3, "r"), (12, 1, "o"), (13, 2, "5"), (15, 1, "a")]],
        "melo": [[(0, 2, "r"), (2, 1, "o"), (3, 1, "5"), (6, 1, "o"), (7, 2, "r"), (10, 1, "5"), (11, 1, "o"), (12, 3, "r"), (15, 1, "a")],
                 [(0, 1, "r"), (2, 2, "5"), (4, 1, "o"), (5, 1, "5"), (6, 2, "r"), (10, 2, "o"), (12, 1, "5"), (13, 1, "o"), (14, 2, "a")]],
        "drop": [[(0, 6, "r"), (6, 2, "o"), (10, 2, "r"), (12, 4, "5")], [(0, 4, "r"), (6, 1, "o"), (7, 3, "r"), (11, 2, "5"), (14, 2, "a")]]}
def bass(b, kind, k, top=True):
    ch = S.chords[b]; r = low_root(ch, 28); nx = low_root(S.chords[min(b + 1, S.nb - 1)], 28)
    role = {"r": r, "o": r + 12, "5": r + 7, "a": nx - 1 if nx - 1 != r else r + 12}
    out, p = [], 0
    for o, L, ro in BPAT[kind][k % len(BPAT[kind])]:
        if o > p: out.append(f"R:{(o - p) / 4:g}")
        out.append(f"{N(role[ro])}:{L / 4:g}"); p = o + L
    if p < 16: out.append(f"R:{(16 - p) / 4:g}")
    if top: BAS.bar(b, " ".join(out))
    SUB.bar(b, f"{N(r)}:4" if kind == "drop" else f"{N(r)}:2 {N(r)}:2")

# ---------------- 電子ドラム（機械のノリ＋強弱）----------------
EVD = {"kick": [], "snare": [], "hihat": [], "crash": []}
DP = {"four": ("X...X...X...X...", "....X.......X...", "..x...x...x...xx"), "four2": ("X...X...X...X..x", "....X.......X.g.", "x.x.x.x.x.x.x.xx"),
      "half": ("X.........x.....", "........X.......", "x.xxx.x.x.xxx.x."), "half2": ("X..x......X.....", "........X.....g.", "x.x.x.xxx.x.x.xx"),
      "heart": ("X..x............", NO, NO), "kick": ("X.......X.......", NO, NO)}
def hit(part, beat, v): EVD[part].append((beat, max(18, min(127, round(v + rnd.gauss(0, 3)))), ""))
def drums(b, mode, vs, crash=False, cut=None, fill=None):
    kp, sp, hp = DP[mode]
    if fill == "roll": sp = sp[:12] + "xxxx"
    if fill == "flam": sp = sp[:8] + "x.x.xxXX"
    for pat, part in ((kp, "kick"), (sp, "snare"), (hp, "hihat")):
        for p, c in enumerate(pat):
            if c == ".": continue
            t = p / 4
            if cut is not None and t >= cut: continue
            base = {"X": 112, "x": 92 if part != "hihat" else (70 if p % 4 == 2 else 52), "g": 40}[c]
            hit(part, b * 4 + t + (0.006 if part == "snare" else 0), base * (0.78 + 0.22 * vs))
    if crash: EVD["crash"].append((b * 4, round(100 * vs), ""))
def roll(b, start, end, div, v0, v1, part="snare"):          # 連打（強さが v0 → v1 へ）
    n = int(round((end - start) / div))
    for q in range(n): hit(part, b * 4 + start + q * div, v0 + (v1 - v0) * q / max(1, n - 1))
def breakcore(b, seed):                                      # ブレイクコアの爆発: 32分を混ぜた細かい刻み（この曲の型）
    r = random.Random(seed); t = 0.0
    while t < 4 - 1e-6:
        d = r.choice((0.125, 0.125, 0.25, 0.25, 0.25, 0.5)); part = r.choice(("kick", "snare", "snare", "hihat"))
        hit(part, b * 4 + t, r.choice((64, 84, 100))); t += d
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
LHP = ("x.....x...x.....", "..x.....x.....x.", "x.......x..x....", "...x....x.....x.")
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "かぞえる":                                   # 10 から数える: ベルが2拍ごとに1音ずつ下がる（5小節）→ 遠くの「もう・いい・かい」
        if i < 5:
            a, c = COUNT[i * 2], COUNT[i * 2 + 1]; BELL.bar(b, f"{N(a)}:2 {N(c)}:2")
        else: put(CALLT, b, (CALL[0], ANS[0], CALL[1])[i - 5], 0)
        chords(PAD, b, "x---------------", 62)
        SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:4")                      # 前奏の頭から低い支え（前奏が小さすぎないように）
        if i % 2 == 1: ping(b, 4, at=3.0)
        chords(KEYS, b, "x.......x.......", 58) if i >= 4 else None
        if i >= 6: drums(b, "kick", 0.6)
        if last: FX.bar(b, f"R:2 {FXK['riser']}:2")
    elif n in ("もういいかい", "まだだよ"):                # 呼びかけ↔答え。まだだよ では答えが先に、ベースが旋律のように動く
        k = i // 2; first = n == "もういいかい"
        if i % 2 == 0: put(CALLT if first else ANST, b, (CALL if first else ANS)[k % 4] if first else ANS[k % 4].replace("R:0.5", "R:0.5", 1))
        else: put(ANST if first else CALLT, b, (ANS if first else CALL)[k % 4])
        drums(b, "four" if first else "four2", 0.58 if first else 0.64, crash=i == 0, fill="roll" if i % 8 == 7 else None)
        bass(b, "verse" if first else "melo", i); chords(KEYS, b, LHP[i % 4], 60)
        if i % 4 == 3: ping(b, 1, at=3.0)
        if not first and i >= 8 and i % 2 == 0: stab3(b)
        if i % 8 == 0: chords(PAD, b, "x---------------", 62)
    elif n in ("足音1", "足音2"):                         # 足音が近づく: 「ピッ」が 4分 → 8分 → 16分。最後の1拍は全員休み
        ping(b, (1, 1, 0.5, 0.5, 0.25, 0.25, 0.25, 0.25)[i], n=12 if last else None)
        if n == "足音2" and i in (4, 5): breakcore(b, 50 + i)                                  # 2小節だけブレイクコアの爆発
        elif i < 4: drums(b, "four2", 0.74 + 0.03 * i)
        else: roll(b, 0, 3 if last else 4, 0.5 if i < 6 else 0.25, 56 + 6 * (i - 4), 84 + 5 * (i - 4))
        if i < 6 or not last: bass(b, "verse", i)
        put(CALLT, b, (CALL[0], CALL[1], CALL[2], CALL[3])[i % 4]) if i < 4 else stutter(b, (0.5, 0.25, 0.25, 0.125)[i - 4], 64, 0.5 if not last else 0.5)
        chords(PAD, b, "x---------------", 62) if i % 4 == 0 else None
        if i == 6: FX.bar(b, f"R:2 {FXK['riser']}:2")
        if last:                                           # 最後の1拍は無音（ドロップの1拍前は全員休み）
            for tr in STAB: tr.bar(b, " ".join(["R:0.0625 " * 0][0:0]) + " ".join(f"{N(sorted(voice(S.chords[b], 64, 3))[STAB.index(tr)])}:0.0625 R:0.0625" for _ in range(24)) + " R:1")
    elif n.startswith("ドロップ"):                        # KFB のドロップ: 半分の速さ・曲がって入る和音・ひずんだ電子ドラム・こわれる刻み
        big = n == "ドロップ3"; k8 = i % 8
        drums(b, "half" if i % 2 == 0 else "half2", 0.92 if not big else 1.0, crash=k8 == 0, fill="flam" if k8 == 7 else None)
        pump_chords(S, CH, b, ("x-------x--x----", "x-----x---x-----")[i % 2], 58); bass(b, "drop", i)
        put(HOOKT, b, (HOOKB if 8 <= i < 16 or i >= 24 else HOOK)[i % 4])     # 2つめの8小節は同じ節のリズムちがい
        if i >= 8 and (n != "ドロップ1" or i >= 16): put(ANST, b, HOOK2[i % 4])                  # 対旋律（ドロップ1 は最後の8小節だけ）
        if big and i >= 8: put(CALLT, b, CALL[i % 4]) if i % 2 == 0 else put(CALLT, b, ANS[i % 4])  # ドロップ3: 呼びかけと答えが同時に
        if k8 in (3, 7): stutter(b, 0.125 if k8 == 7 else 0.25, 66, 0.45)                         # かわいい × 過激: こわれる和音
        elif k8 in (1, 5): stab3(b, (0, 3, 6, 10, 13), 66)
        if k8 == 6 and i >= 8: pirorin(PIRO, S, b, 76, 95, n=8, at=2.0, k=b)
        if k8 == 4: FX.bar(b, f"R:3.5 {FXK['glitch']}:0.5")
        if i == 0: FX.bar(b, f"{FXK['impact']}:2 R:2")
        if i % 8 == 0: chords(PAD, b, "x---------------", 64)
        if i % 4 == 2: ping(b, 2, at=1.0, n=1)
    elif n == "かくれる":                                 # 息をひそめる: オルゴールと心臓のキックだけ
        put(BOX, b, ("Eb5:1 Db5:1 Ab4:2", "R:4", "F5:1 Eb5:1 Bb4:2", "R:2 Ab4:1 Bb4:1")[i % 4])
        drums(b, "heart", 0.45)
        if i % 4 == 0: chords(PAD, b, "x---------------", 60)
        if i >= 4: SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:4")
        if i == 0: FX.bar(b, f"{FXK['down']}:2 R:2")
    elif n == "物かげ":                                   # 半音ずつ下がる和音にそって、オルゴールが下がる
        put(BOX, b, SHADE[i % 4]); chords(KEYS, b, LHP[(i + 1) % 4], 60); bass(b, "melo", i)
        drums(b, "four" if i < 4 else "four2", 0.7, fill="roll" if last else None)
        if i % 4 == 0: chords(PAD, b, "x---------------", 62)
        if i == 4: ping(b, 2)
    elif n == "見つからない":                             # Ⅳ → Ⅳm。ドラムなし。「ピッ」が遠ざかる（だんだん間があく・小さくなるのは音を減らして）
        put(BOX, b, LOST[i % 4]); chords(KEYS, b, "x-------x-------", 58)
        if i % 2 == 0: chords(PAD, b, "x---------------", 62)
        SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:4") if i % 8 < 6 else None
        if i in (1, 5, 11): ping(b, 4, at=2.0)
        if i >= 12: put(ANST, b, ANS[i % 4], 2)                                                  # 答えが戻ってくる（2つ上の調で）
        if i >= 14: drums(b, "kick", 0.6 + 0.1 * (i - 14))
        if last: FX.bar(b, f"R:2 {FXK['riser']}:2")
    elif n == "鬼ごっこ":                                 # ブレイクコアの爆発（4小節）→ 立ち上げ（4小節・最後の1拍は無音）
        if i < 4: breakcore(b, 90 + i); stutter(b, (0.25, 0.125, 0.25, 0.125)[i], 66, 0.5); bass(b, "drop", i)
        else:
            roll(b, 0, 3 if last else 4, (0.5, 0.5, 0.25, 0.25)[i - 4], 60 + 8 * (i - 4), 88 + 6 * (i - 4)); ping(b, (0.5, 0.25, 0.25, 0.125)[i - 4], n=24 if last else None)
            put(CALLT, b, CALL[i % 4], 2); bass(b, "verse", i, top=not last)
        if i == 6: FX.bar(b, f"R:2 {FXK['riser']}:2")
        if i == 0: FX.bar(b, f"{FXK['glitch']}:0.5 R:3.5")
    elif n == "みつけた":                                 # 「ピッ」が速くなり、和音がグリッチで細かく切れていき、ぷつっと止まる
        if i < 4:
            drums(b, "half", 0.9 - 0.05 * i, crash=i == 0); pump_chords(S, CH, b, "x-------x-------", 58); bass(b, "drop", i)
            put(HOOKT, b, HOOK[i], 2); ping(b, (1, 0.5, 0.25, 0.125)[i])
        elif i < 6:
            stutter(b, (0.125, 0.0625)[i - 4], 66, 0.5); ping(b, 0.125); roll(b, 0, 4, 0.0625 if i == 5 else 0.125, 80, 110)
            SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:4")
        elif i == 6: FX.bar(b, f"{FXK['glitch']}:0.25 R:3.75"); EVD["crash"].append((b * 4, 70, ""))   # ぷつっ（見つかった）
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。キュートコア（Kawaii future bass が主体）・180・変ニ長調 → ドロップ2 から2つ上。かくれんぼを隠れている子の側から。"
          "鬼が数えるベル、「もう・いい・かい」と「まだ・だよ」の呼びかけと答え、近づいて速くなる鬼の「ピッ」、電子ドラムがこわれるドロップ、最後は音がこわれてぷつっと止まる")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="tight", human=0.12, kick=0.8)
js = _j.load(open(sys.argv[1])); js.pop("swing", None)
ref = {p["instrument"]: p for p in _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "drum-refs", "prog100-naked.json")))["parts"]}
js["parts"] = [p for p in js["parts"] if not (p["instrument"] in ("kick", "snare", "hihat", "tom", "crash") and p["notes"].startswith("g:"))]
for part, nm_ in (("kick", "x"), ("snare", "x"), ("hihat", "x"), ("crash", "C2")):
    if not EVD[part]: continue
    p = copy.deepcopy(ref[part]); p["role"] = {"kick": "キック（電子）", "snare": "スネア（電子）", "hihat": "ハイハット（電子）", "crash": "シンバル"}[part]
    p["notes"] = drum_tokens(EVD[part], S.nb * 4, nm_); p["volume"] = round(p["volume"] * (0.6 if part == "kick" else 0.75), 4); p["human"] = 0.05; p.pop("push", None); js["parts"].append(p)
_j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
