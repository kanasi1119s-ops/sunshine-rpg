# PO 09「叫んでしまえば」（仮）If I Just Shout It — インスト。Kawaii future bass × ヒップホップ。96 BPM・ホ（最後のフックは半音上）。104小節・約4分20秒。
# 2026-12-04 人間「（録音 af0a26b3-_____9.m4a・約40秒の口笛）この口笛から１曲作って。kawaii future base のヒップホップで。コンセプト、君が好きだと叫びたい」（表に「OK」）
# 旋律の作り方（直前の人間の指示「録音のメロディをなるべく崩さず修正して」と同じ）: 録音をそのまま旋律にし、明らかなまちがいだけ直す
#   （一瞬のとび・オクターブの誤りを消す／調から外れた一瞬の音で、前後と半音のゆれになっていないものを寄せる／16分の升目にそろえる）。
# 録音の速さ: 呼びかけ（ファ♯→ソ♯→レ♯）がほぼ 2.5 秒ごと → 1小節＝2.5 秒＝96 BPM で、録音のリズムがそのまま乗る（表の案の 90 より少しだけ速くした）。
# 録音の小節（録音 3.6 秒から 2.5 秒ずつ）: k0〜3 呼びかけ4回（フック）／k4〜7 中ほど（A）／k8〜11 後半の長い流れ（B）／k12〜13 ミ・ファ・ソ・ソ♯の登り。
#   録音の最初の「ド→ファ♯・ソ→レ♯・レ」と落ちる形と、最後の「ミ・レ♯ーー・ミ」は終わりに使う。
# この曲だけの音: 叫び声のシンセ（メガホンを通したような声のシンセ）が、フックの呼びかけに答える。
# 物語: 胸の中だけで言ってみる → 見ているだけの毎日 → もう言うしかない → 「好きだ」と叫ぶ → 言えなかった日々 → 叫ぶ → 静かになって本音 → 声が届く → 叫んだあとの静けさ。
from kp10_lib import *
import os as _os, re as _re, json as _json
VOCAL = False
HERE = _os.path.dirname(_os.path.abspath(__file__))
REC = _json.load(open(_os.path.join(HERE, "rec", "po09_rec9_notes.json")))
SPB = 2.5 / 4                                                                          # 録音の 0.625 秒 → 1拍
K0 = 3.6                                                                               # 録音の小節 k の始まり＝K0 + 2.5k 秒

S = Song("99", "sakebu", "叫んでしまえば（仮）", "If I Just Shout It", 96, 4, "E", "minor", "Kawaii future bass × ヒップホップ（インスト・人間の録音から）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); return NAMES[(PCX[m[1]] + n) % 12] + m[2]

# ================= 録音 → 小節ごとの旋律（明らかなまちがいだけ直す）=================
SC_E = {4, 6, 7, 8, 9, 11, 1, 3, 5, 2}                                                 # ミのまわり: 録音に出るファ・ソ・レもふくめる（とり除かない）
FIX = {"とび": 0, "オクターブ": 0, "寄せた": 0}
def clean(rec):
    v = [list(x) for x in rec if x[0] >= 0]; out = []
    for k, x in enumerate(v):
        p, s, d = x; pr = out[-1][0] if out else None; nx = v[k + 1][0] if k + 1 < len(v) else None
        if p >= 97 and d < 0.25:
            FIX["とび"] += 1; (out[-1].__setitem__(2, out[-1][2] + d) if out else None); continue
        if d < 0.2 and pr is not None and nx is not None and abs(p - pr) >= 7 and abs(p - nx) >= 7:
            if abs(p - 12 - pr) <= 2 or abs(p - 12 - nx) <= 2: x = [p - 12, s, d]; FIX["オクターブ"] += 1
            else: FIX["とび"] += 1; out[-1][2] += d; continue
        out.append(x)
    return out
CREC = clean(REC)
def rec_span(rs, nb, shift):
    ev = []; src = [x for x in CREC if rs - 0.05 <= x[1] < rs + nb * 4 * SPB]
    for k, (p, s, d) in enumerate(src):
        pr = src[k - 1][0] if k else None; nx = src[k + 1][0] if k + 1 < len(src) else None
        if p % 12 not in SC_E and d < 0.25 and not (pr is not None and abs(p - pr) == 1) and not (nx is not None and abs(p - nx) == 1):
            p = p + 1 if (p + 1) % 12 in SC_E else p - 1; FIX["寄せた"] += 1
        a = round((s - rs) / SPB * 4) / 4; e = round((s + d - rs) / SPB * 4) / 4
        if a < 0: a = 0.0
        if ev and a <= ev[-1][0]: continue
        if ev and ev[-1][2] == p + shift and a - ev[-1][1] <= 0.25: ev[-1][1] = max(ev[-1][1], e); continue
        ev.append([a, max(e, a + 0.25), p + shift])
    for k, x in enumerate(ev):
        nx = ev[k + 1][0] if k + 1 < len(ev) else nb * 4
        if nx - x[1] <= 0.25: x[1] = nx
        x[1] = min(x[1], nx)
    bars = []
    for b in range(nb):
        b0, b1 = b * 4, b * 4 + 4; t = b0; out = []; pcs = {}
        for a, e, p in ev:
            if e <= b0 or a >= b1: continue
            a2, e2 = max(a, b0), min(e, b1)
            if a2 > t + 1e-6: out.append(f"R:{a2 - t:g}")
            L = e2 - a2; mark = "_" if L >= 1.5 else ("'" if L <= 0.25 and a2 % 1 else "")
            out.append(f"{N(p)}:{L:g}{mark}"); t = e2
            w = L * (1.6 if a2 % 1 == 0 else 1.0); pcs[p % 12] = pcs.get(p % 12, 0) + w
        if t < b1 - 1e-6: out.append(f"R:{b1 - t:g}")
        bars.append((" ".join(out), pcs))
    return bars
def K(a, b, shift=-12): return rec_span(K0 + 2.5 * a, b - a, shift)          # 録音の小節 a〜b-1

# ================= 小節ごとの和音を、録音の音から選ぶ =================
Q = {"maj9": (0, 4, 7, 11, 2), "m9": (0, 3, 7, 10, 2), "7sus4": (0, 5, 7, 10, 2), "m7": (0, 3, 7, 10), "maj7": (0, 4, 7, 11), "maj7#11": (0, 4, 7, 11, 6), "7": (0, 4, 7, 10), "add9": (0, 4, 7, 2)}
PAL = ["Emaj9", "Em9", "Fmaj7", "Gmaj7", "Amaj9", "Am9", "C#m9", "G#m7", "Cmaj7#11", "B7sus4", "Dmaj9", "F#m9", "Fmaj7#11"]   # F（♭Ⅱ）と G（♭Ⅲ）は録音のファ・ソから
def tones(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); r = PCX[m[1]]; return [(r + i) % 12 for i in Q[m[2]]]
def fit(pcs, ch):
    t = tones(ch); core = t[:3]
    return sum(w * (1.25 if pc in core else 1.0) for pc, w in pcs.items() if pc in t) - 1.6 * sum(w for pc, w in pcs.items() if pc not in t)
def rootpc(c): return PCX[_re.match(r"[A-G][#b]?", c)[0]]
def choose(bars, force):
    C = PAL; n = len(bars); INF = -1e9
    best = [[INF] * len(C) for _ in range(n)]; back = [[0] * len(C) for _ in range(n)]
    for j, c in enumerate(C): best[0][j] = fit(bars[0][1], c)
    for i in range(1, n):
        for j, c in enumerate(C):
            for k, c0 in enumerate(C):
                mv = (rootpc(c) - rootpc(c0)) % 12
                v = best[i - 1][k] + (0.25 if mv in (5, 7, 2, 10, 1, 11) else 0.0) - (0.35 if j == k else 0.0)
                if j == k and i >= 2 and back[i - 1][k] == k: v -= 1.6
                if j != k and i >= 2 and back[i - 1][k] == j: v -= 0.6
                if v > best[i][j]: best[i][j] = v; back[i][j] = k
            best[i][j] += fit(bars[i][1], c)
    j = max(range(len(C)), key=lambda j: best[n - 1][j]); seq = [0] * n
    for i in range(n - 1, -1, -1): seq[i] = C[j]; j = back[i][j]
    for i, c in force.items(): seq[i if i >= 0 else n + i] = c
    return seq

HOOK = K(0, 4); HOOKC = choose(HOOK, {3: "Cmaj7#11"}); HOOKH = K(0, 4, 0)        # 4回めの呼びかけ（ソ・ラ）は ♭Ⅵ の C で浮かせる                   # フック: 録音の呼びかけ4回（高い所＝録音のまま）
VA, VB = K(4, 8), K(8, 12); VAC, VBC = choose(VA, {}), choose(VB, {})
UP = K(12, 14); UPC = choose(UP, {-1: "B7sus4"})
FALL = rec_span(0.1, 2, 0); FALLC = choose(FALL, {})
LAST = rec_span(37.1, 1, 0)
print("  フック:", HOOKC, " A:", VAC, " B:", VBC, " 登り:", UPC, " 落ちる形:", FALLC)
print("  直した音:", FIX)

# 場面ごとに、旋律（小節のリスト）と和音
def rep(x, n): return [x[i % len(x)] for i in range(n)]
PLAN = [("胸の中", "intro", HOOKH, HOOKC),
        ("見ているだけ", "verse", [*VA, *VB, *VA, *VB], VAC + VBC + VAC + VBC),
        ("もう言うしかない", "pre", [*UP, *UP], UPC[:-1] + ["G#m7"] + UPC),
        ("叫ぶ", "chorus", rep(HOOKH, 16), rep(HOOKC, 16)),
        ("言えなかった日々", "verse", [*VB, *VA, *VB, *VA], VBC + VAC + VBC + VAC),
        ("もう一度", "pre", [*UP, *UP], UPC[:-1] + ["G#m7"] + UPC),
        ("叫ぶ2", "chorus", rep(HOOKH, 16), rep(HOOKC, 16)),
        ("本音", "bridge", [*VA, *UP, *VA[:2]], VAC + UPC[:-1] + ["Fmaj7"] + VAC[:2]),
        ("届く", "chorus", rep(HOOKH, 16), [tp(c, 1) for c in rep(HOOKC, 16)]),
        ("静けさ", "outro", [*FALL, *LAST, (f"R:4", {})], FALLC + ["Emaj9", "Emaj9"])]
MEL = {}; SC = []
for name, kind, mel, chs in PLAN:
    assert len(mel) == len(chs), (name, len(mel), len(chs))
    MEL[name] = [x[0] for x in mel]; SC.append(name); S.scene(name, len(chs), kind, chs)
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}


def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())
def shift(s, n): return " ".join(x if x.startswith("R") else N(midi(_re.match(r"[A-G][#b]?-?\d", x)[0]) + n) + ":" + x.split(":", 1)[1] for x in s.split())

# ================= 音色 =================
VLEAD = S.track("主役（口笛の録音から・ヴァースのしゃべるプラック）", "lead", patch="kfbTalkPluck", volume=0.062, pan=0.0, reverb=0.2, fx=[LP(6000), DL(0.5, 0.1, 0.2)])
HLEAD = S.track("主役（口笛の録音から・フックの夢のシンセ）", "lead", patch="kfbDreamLead", volume=0.052, pan=0.0, reverb=0.24, fx=[LP(6200), DL(0.75, 0.14, 0.24)])
MUF = S.track("胸の中の呼びかけ（こもった音）", "keys", patch="kfbOdinGlassybell", volume=0.085, pan=0.0, reverb=0.45, fx=[LP(1600)])
SHOUT = S.track("叫び声のシンセ（メガホン）", "lead", patch="kfbVowelChoir", volume=0.05, pan=0.2, reverb=0.25, fx=[HP(900), LP(3200), {"type": "bitcrusher", "bits": 8}, DL(0.5, 0.18, 0.25)])
EP = [S.track(f"エレピの和音{i + 1}", "keys", patch="kfbGlassEp", volume=0.032, pan=(-0.25, 0.25, 0.0)[i], reverb=0.28, fx=[LP(5000)]) for i in range(3)]
POW = [S.track(f"ふくらむ和音（ポワン）{i + 1}", "pad", patch="kfbPowanChord", volume=0.026, pan=(-0.4, 0.4, 0.0)[i], reverb=0.3, duck=0.5, fx=[LP(5500)]) for i in range(3)]
SAW = [S.track(f"スーパーソウ{i + 1}", "pad", patch="kfbSupersaw", volume=0.02, pan=(-0.5, 0.5, 0.0)[i], reverb=0.3, duck=0.5, fx=[LP(5000)]) for i in range(3)]
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.05, pan=(-0.1, 0.0, 0.1, 0.05)[i], reverb=0.35) for i in range(4)]
CHOP = S.track("声のかけら（チョップ）", "lead", patch="kfbChopAh", volume=0.04, pan=-0.2, reverb=0.25, fx=[LP(6000), DL(0.5, 0.12, 0.2)])
PLK = S.track("矩形波のプラック（連打）", "lead", patch="kfbSquarePluck", volume=0.03, pan=0.3, reverb=0.22, fx=[LP(6000), DL(0.75, 0.2, 0.28)])
VINYL = S.track("レコードのちりちり", "guitar", patch="kfbVinylFx", volume=0.012, pan=0.0, reverb=0.1, modulate=False)
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.05, pan=0, duck=0.3)
B808 = S.track("808（すべるベース）", "bass", patch="kfb808Slide", volume=0.038, pan=0, duck=0.2, fx=[LP(2400)])
IMP = S.track("インパクト", "impactHit", volume=0.045, pan=0.0, reverb=0.35)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.03, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def broot(ch, lo=28): return low_root(ch.split("/")[0], lo)
def arp(b, pat="xxxxxxxxxxxxxxxx", c=82):
    v = sorted(voice(S.chords[b], c, 4)); seq = v + [v[-1] + 12] + v[::-1][:-1]
    it = iter(seq * 8); PLK.bar(b, grid(pat, lambda i: next(it)))
def chop(b):
    v = sorted(voice(S.chords[b], 77, 4)); CHOP.bar(b, f"R:1.5 {N(v[-1])}:0.25' {N(v[-2])}:0.25' R:1 {N(v[-1])}:0.25' R:0.25 {N(v[-3])}:0.5")
def shout(b, t=0):                                                     # 呼びかけに「叫び」で答える（4拍めの裏から）
    v = sorted(voice(S.chords[b], 76, 3)); SHOUT.bar(b, f"R:3 {N(v[-1] + t * 0)}:0.5! {N(v[-2])}:0.5")
def piano(b, kind):
    ch = S.chords[b]; r = broot(ch, 36); v = sorted(voice(ch, 64, 3))
    if kind == "lh": PIANO[0].bar(b, f"{N(r)}:1.5 {N(r + 7)}:0.5 {N(r + 12)}:1 {N(r + 7)}:1")
    elif kind == "wide": PIANO[0].bar(b, f"{N(r)}:4"); [PIANO[1 + j].bar(b, f"R:0.5 {N(v[j])}:3.5") for j in range(3)]
    elif kind == "stab": [PIANO[1 + j].bar(b, f"R:0.75 {N(v[j])}:0.25' R:1 {N(v[j])}:0.5' R:0.25 {N(v[j])}:0.25' R:1") for j in range(3)]
def bass(b, kind):
    ch = S.chords[b]; r = broot(ch)
    if kind == "hook":                                                 # 808 がすべって弾む
        B808.bar(b, f"{N(r)}:1.5! R:0.25 {N(r)}:0.25' R:0.5 {N(r)}:0.75 {N(r + 12)}:0.25/ {N(r)}:0.5")
        SUB.bar(b, f"{N(r)}:2 R:0.5 {N(r)}:1.5"); return
    if kind == "verse":
        B808.bar(b, f"{N(r)}:0.75! R:0.75 {N(r)}:0.25' R:0.75 {N(r)}:0.5 R:0.5 {N(r + 7)}:0.25' {N(r + 12)}:0.25'"); return
    if kind == "pre": SUB.bar(b, f"{N(r)}:1 {N(r)}:1 {N(r)}:1 {N(r)}:1"); return
    SUB.bar(b, f"{N(r)}:4")


DR = {"boom": ("X.....X...X.X...", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "boom2": ("X..X..X...X..X..", "....X.......X..x", "x.xxx.x.x.x.xxx."),
      "trap": ("X......XX.X.....", "........X.......", "x.x.xxx.x.x.x.xx"),
      "trap2": ("X......XX.X...X.", "........X.....x.", "xxx.x.xxx.x.xxxx"),
      "pre": ("X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "build": ("X...X...X...X...", "x.x.x.x.xxxxXXXX", NO),
      "half": ("X.........X.....", "........X.......", "x...x...x...x...")}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    elif fill == "stop": k, s, h = k[:8] + "........", s[:8] + "........", h[:8] + "........"
    elif fill == "drop": k, s, h = NO, NO, h                           # キックとスネアを抜く（1小節の「間」）
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]; m = MEL[n][i]
    if n == "胸の中":                                    # こもった呼びかけ4回 + レコードのちりちり。最後の小節でこもりが抜ける
        MUF.bar(b, m); held(EP, b, 62, "?:4"); held(POW, b, 60, "?:4") if i >= 2 else None
        if i >= 2: D.set(b, "X.........X.....", "........X.......", NO)
        if last: REV.bar(b, "R:2 C4:2")
    elif kd == "verse":                                  # ヴァース: 録音の中ほど・後半をしゃべるプラックで。ブンバップ寄り
        two = n == "言えなかった日々"
        VLEAD.bar(b, m if i % 8 < 6 else soft(m)); piano(b, "stab"); held(EP, b, 62, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5")
        bass(b, "verse"); dr(b, "boom2" if (two or i >= 8) else "boom", crash=i in (0, 8), fill="roll" if i in (7, 15) else ("drop" if i == 11 else None))
        if i % 2 == 1: chop(b)
        held(POW, b, 62, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<") if (i >= 4 or two) else None
        if i >= 8: held(SAW, b, 62, "?:4")
    elif kd == "pre":                                    # 溜め: 録音の登り。最後の 2 拍は全員止める
        HLEAD.bar(b, m); held(SAW, b, 64, "?:4<" if not last else "?:2 R:2"); chords(EP, b, "x.x.x.x.x.x.x.x." if not last else "x.x.x.x.........", 66)
        if last: SUB.bar(b, f"{N(broot(ch))}:1! {N(broot(ch))}:1 R:2")
        else: bass(b, "pre")
        dr(b, "build" if i >= 2 else "pre", fill="stop" if last else None)
        if i == 0: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:3 C4:1")
    elif kd == "chorus":                                 # フック: 呼びかけ4回を高い所で。叫び声のシンセが答える。808 とトラップのハイハット
        j = i % 4; t = 1 if n == "届く" else 0; big = n != "叫ぶ"
        HLEAD.bar(b, shift(m, t)); chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66)
        held(SAW, b, 66, "?:4" if j == 0 else "R:0.5 ?:3.5<"); piano(b, "stab")
        if j in (1, 3): shout(b)
        if big or i >= 8: arp(b, pat="xxxxxxxxxxxxxxxx" if big and j % 2 == 0 else "x.x.x.x.x.x.x.x.")
        if j == 2: chop(b)
        bass(b, "hook"); dr(b, "trap2" if big else "trap", crash=j == 0 and i % 8 == 0, fill="roll" if i % 8 == 7 else None)
        if i == 0: IMP.bar(b, "C2:4")
        if i == 7 and n != "届く": D.set(b, D.K[b][:12] + "....", D.S[b][:12] + "....", D.H[b][:12] + "....")
        if last and n != "届く": REV.bar(b, "R:3 C4:1")
    elif kd == "bridge":                                 # 本音: ピアノの右手が録音の中ほどと登りをたどる。ビートは半分
        PIANO[3].bar(b, soft(m)); piano(b, "lh"); held(POW, b, 62, "?:4") if i >= 2 else None
        if i >= 4: dr(b, "half", fill="roll" if last else None)
        if i >= 2: SUB.bar(b, f"{N(broot(ch))}:4")
        if i == 4: RIS.bar(b, "D4:16")
        if last: D.set(b, D.K[b][:8] + "........", D.S[b][:8] + "....XxXX", NO); REV.bar(b, "R:2 C4:2")
    elif kd == "outro":                                  # 静けさ: 録音の最初の「落ちる形」と最後の「ミ・レ♯ーー・ミ」。こもった音へ戻る
        MUF.bar(b, m)
        if i < 3: held(EP, b, 62, "?:4"); PIANO[0].bar(b, f"{N(broot(ch, 36))}:4")
        if i == 2: SHOUT.bar(b, "R:3 E5:1")

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass × ヒップホップ・96・ホ（最後のフックは半音上）。コンセプトは「君が好きだと叫びたい」。人間の録音（口笛・約40秒）を"
          "なるべくそのまま旋律にした（明らかなまちがいだけ直した）。録音の呼びかけ4回がフック。叫び声のシンセ（メガホン）が答える。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"胸の中": 1.0, "見ているだけ": 0.0, "もう言うしかない": 0.3, "叫ぶ": 2.0, "言えなかった日々": 0.6, "もう一度": 0.5,
                                          "叫ぶ2": 2.4, "本音": 1.0, "届く": 2.8, "静けさ": 1.0},
     swing=0.12, feel="laid", human=0.3, kick=0.95)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
