# PO 08「半音だけの迷い」（仮）A Semitone of Doubt — インスト。Kawaii future bass。150。約4分29秒。コンセプトは愛。
# 2026-12-04 人間「（録音 a2b0a5c6-_____8.m4a・約6分の口笛）これで kawaii future base で曲を作って。コンセプトは愛、最初と最後は静かめのメロディにしよう。」
# v3（作り直し）: 人間「もうちょい、録音に寄せて作り直そうか。大分カットされてるし。」
#   v1・v2 は録音から「形」を5つだけ取って旋律を書き直していた → 録音の大部分が使われていなかった。
#   v3 は録音そのものの流れを使う: 録音を音に起こし（rec/po08_rec8_notes.json）、短すぎる飾りの音をまとめ、
#   録音の1秒＝曲の 2.5 拍（150 BPM）のまま 16分の升目にそろえて旋律にした。録音の約6分のうち約4分30秒ぶんを使う（くり返しの多い所だけ省いた）。
#   和音は、決まった進行を当てはめず、小節ごとに録音の音から選んだ（その小節で長く・拍の頭で鳴る音を多くふくむ和音）。
# 録音の流れ: はじめはドのまわり（ハ長調）でシ⇄ドとゆれる → 半音ずつ登る → 中ほどはミのまわり（ホ長調）でレ♯⇄ミとゆれる → 最後はドのまわりに戻る。
#   → 曲も同じ: 静かな始まり・A はハ長調、サビはホ長調（長3度上）、落ちと終わりはハ長調に戻る。最後のサビはヘ長調（半音上）。
# この曲だけの音: 迷いのベル（ハ長調ではミ⇄ミ♭、ホ長調ではミ⇄レ♯＝録音にいちばん多い2音）。
# v5: 人間「録音のメロディをなるべく崩さず修正して、曲を作って。」
#   録音を最初から最後まで、順番どおりに全部使う（省かない・並べかえない・くり返さない）。録音の 1 秒＝曲の 2 拍（録音より 1.25 倍だけ速く）で、約4分54秒。
#   直したのは「明らかなまちがい」だけ: 音を起こしたときの一瞬のとび（オクターブの誤り・高すぎる一瞬の音）を消す／オクターブを戻す、
#   調から外れた一瞬の音で、となりの音と半音のゆれになっていないものだけを、近い調の音に寄せる、リズムを 16 分の升目にそろえる。
#   録音のシ⇄ド・レ♯⇄ミの半音のゆれ、跳ぶ所、のばす所はそのまま。サビも録音の場所そのまま（ミのまわり＝ホ長調）。
# 物語: ひとりで想う → 言えない → 近づく → 「好き」があふれる → 高く跳ぶ → すれちがい → もう一度 → 伝わる → 迷い → 本当の気持ち → 愛になる → ふたりの静けさ。
from kp10_lib import *
import os as _os, re as _re, json as _json
VOCAL = False
HERE = _os.path.dirname(_os.path.abspath(__file__))
REC = _json.load(open(_os.path.join(HERE, "rec", "po08_rec8_notes.json")))         # [midi（-1 は鳴っていない）, 秒, 長さ]
SPB = 0.5                                                                              # 録音の 0.5 秒 → 曲の 1 拍（150 BPM なので録音の 1.25 倍の速さ）

S = Song("99", "hanon", "半音だけの迷い（仮）", "A Semitone of Doubt", 150, 4, "C", "major", "Kawaii future bass（インスト・人間の録音の流れから・愛）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); return NAMES[(PCX[m[1]] + n) % 12] + m[2]

# ================= 録音 → 小節ごとの旋律 =================
SCALE = {"C": {0, 2, 4, 5, 7, 9, 11}, "E": {4, 6, 8, 9, 11, 1, 3}}
SCALE["CE"] = SCALE["C"] | SCALE["E"]; SCALE["UP"] = SCALE["CE"]
FIX = {"とび": 0, "オクターブ": 0, "寄せた": 0}
def clean(rec):
    """音を起こしたときの明らかなまちがいだけを直す（一瞬のとび・オクターブの誤り）"""
    v = [list(x) for x in rec if x[0] >= 0]; out = []
    for k, x in enumerate(v):
        p, s, d = x; pr = out[-1][0] if out else None; nx = v[k + 1][0] if k + 1 < len(v) else None
        if p >= 95 and d < 0.25:                                                       # 高すぎる一瞬の音（口笛の「ピッ」というかすれ）
            FIX["とび"] += 1; (out[-1].__setitem__(2, out[-1][2] + d) if out else None); continue
        if d < 0.2 and pr is not None and nx is not None and abs(p - pr) >= 7 and abs(p - nx) >= 7:
            if abs(p - 12 - pr) <= 2 or abs(p - 12 - nx) <= 2: x = [p - 12, s, d]; FIX["オクターブ"] += 1
            elif abs(p + 12 - pr) <= 2 or abs(p + 12 - nx) <= 2: x = [p + 12, s, d]; FIX["オクターブ"] += 1
            else: FIX["とび"] += 1; out[-1][2] += d; continue
        out.append(x)
    return out
CREC = clean(REC)
def rec_bars(rs, nb, shift, pal):
    """録音の rs 秒から nb 小節ぶん。16分の升目にそろえ、同じ所に重なった音は1つに。すきまが16分以下ならつなぐ。
    調から外れた一瞬の音（録音で 0.25 秒未満）で、前後の音と半音のゆれになっていないものだけ、近い調の音に寄せる。"""
    sc = SCALE[pal]; ev = []; src = [x for x in CREC if rs - 0.05 <= x[1] < rs + nb * 4 * SPB]
    for k, (p, s, d) in enumerate(src):
        pr = src[k - 1][0] if k else None; nx = src[k + 1][0] if k + 1 < len(src) else None
        if p % 12 not in sc and d < 0.25 and not (pr is not None and abs(p - pr) == 1) and not (nx is not None and abs(p - nx) == 1):
            up, dn = p + 1, p - 1; p = up if (nx is not None and nx > p and up % 12 in sc) or dn % 12 not in sc else dn; FIX["寄せた"] += 1
        a = round((s - rs) / SPB * 4) / 4; e = round((s + d - rs) / SPB * 4) / 4
        if a < 0: a = 0.0
        if ev and a <= ev[-1][0]: continue
        if ev and ev[-1][2] == p + shift and a - ev[-1][1] <= 0.25: ev[-1][1] = max(ev[-1][1], e); continue   # 同じ高さが続くなら1音に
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

# ================= 小節ごとの和音を、録音の音から選ぶ =================
Q = {"maj9": (0, 4, 7, 11, 2), "m9": (0, 3, 7, 10, 2), "7sus4": (0, 5, 7, 10, 2), "m7": (0, 3, 7, 10), "maj7": (0, 4, 7, 11), "maj7#11": (0, 4, 7, 11, 6), "7": (0, 4, 7, 10), "add9": (0, 4, 7, 2)}
PAL = {"C": ["Cmaj9", "Am9", "Fmaj9", "G7sus4", "Em7", "Dm9", "Abmaj7", "Ebmaj7", "E7", "Fm9", "Bbadd9"],
       "E": ["Emaj9", "C#m9", "Amaj9", "B7sus4", "G#m7", "F#m9", "Cmaj7#11", "Dmaj9", "C#7", "Am9"]}
PAL["CE"] = PAL["C"] + [c for c in PAL["E"] if c not in PAL["C"]]
PAL["UP"] = ["Dm9", "Ebmaj7", "Em7", "Fmaj9", "F#m9", "G7sus4", "Abmaj7", "Amaj9", "Bbadd9", "B7sus4"]   # 半音ずつ登る所: 根音も登る
def tones(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); r = PCX[m[1]]; return [(r + i) % 12 for i in Q[m[2]]]
def fit(pcs, ch):
    t = tones(ch); core = t[:3]
    inn = sum(w * (1.25 if pc in core else 1.0) for pc, w in pcs.items() if pc in t)
    out = sum(w for pc, w in pcs.items() if pc not in t)
    return inn - 1.6 * out
def rootpc(c): return PCX[_re.match(r"[A-G][#b]?", c)[0]]
def choose(bars, pal, force, climb=False):
    """動的計画法: 録音の音に合う和音を選ぶ。同じ和音が3小節続くのは避け、根音が4度・5度・2度で動くと少しよい"""
    C = PAL[pal]; n = len(bars); INF = -1e9
    best = [[INF] * len(C) for _ in range(n)]; back = [[0] * len(C) for _ in range(n)]
    for j, c in enumerate(C): best[0][j] = fit(bars[0][1], c)
    for i in range(1, n):
        for j, c in enumerate(C):
            for k, c0 in enumerate(C):
                mv = (rootpc(c) - rootpc(c0)) % 12
                bonus = (0.9 if mv in (1, 2) else -0.3) if climb else (0.25 if mv in (5, 7, 2, 10) else 0.0)
                pen = 0.35 if j == k else 0.0
                if j == k and i >= 2 and back[i - 1][k] == k: pen = 2.0
                if j != k and i >= 2 and back[i - 1][k] == j: pen += 0.6          # A・B・A・B と行き来するだけになるのを避ける
                v = best[i - 1][k] + bonus - pen
                if v > best[i][j]: best[i][j] = v; back[i][j] = k
            best[i][j] += fit(bars[i][1], c)
    j = max(range(len(C)), key=lambda j: best[n - 1][j]); seq = [0] * n
    for i in range(n - 1, -1, -1): seq[i] = C[j]; j = back[i][j]
    for i, c in force.items(): seq[i if i >= 0 else n + i] = c
    return seq

# 場面: 名前, 種類, 録音の始まり（秒）, 小節, 和音の組, 最後の小節の和音, 旋律の上げ下げ
# 場面: 名前, 種類, 録音の始まり（秒）, 小節（1小節＝録音の 2 秒）, 和音の組, 最後の小節の和音, 旋律の上げ下げ。録音の順番どおり、すき間なく
PLAN = [("ひとりで想う", "intro", 0, 10, "C", "G7sus4", 0),             # 録音 0〜20 秒: ドのまわりのゆれ
        ("言えない", "verse", 20, 18, "C", None, -12),                  # 20〜56 秒
        ("高く跳ぶ", "solo", 56, 14, "CE", None, -12),                  # 56〜84 秒: 上のソ・ラへ跳ぶ
        ("近づく", "pre", 84, 13, "UP", "B7sus4", -12),                 # 84〜110 秒: 半音ずつ登る
        ("好き", "chorus", 110, 20, "E", None, -12),                    # 110〜150 秒: ミのまわり（ホ長調）
        ("ふたりで歩く", "verse", 150, 20, "E", None, -12),             # 150〜190 秒
        ("もう一度", "pre", 190, 11, "UP", "B7sus4", -12),              # 190〜212 秒: また登る
        ("伝わる", "chorus", 212, 19, "E", None, -12),                  # 212〜250 秒
        ("迷い", "solo", 250, 19, "E", "G7sus4", -12),                  # 250〜288 秒: ミ⇄レ♯のゆれ
        ("本当の気持ち", "bridge", 288, 6, "C", "B7sus4", -12),          # 288〜300 秒: 半音で下りるため息
        ("愛になる", "chorus", 300, 18, "E", "G7sus4", -12),            # 300〜336 秒
        ("ふたりの静けさ", "outro", 336, 16, "C", "Cmaj9", 0)]          # 336〜368 秒: ドに戻る
MEL = {}; SC = []
for name, kind, rs, nb, pal, last, sh in PLAN:
    bars = rec_bars(rs, nb, sh, pal)
    force = {-1: last} if last else {}
    if kind == "chorus": force[0] = "Amaj9"
    if kind == "verse": force[0] = "Cmaj9" if pal == "C" else "Emaj9"
    chs = choose(bars, pal, force, climb=pal == "UP")
    MEL[name] = [x[0] for x in bars]; SC.append(name); S.scene(name, nb, kind, chs)
    print(f"  {name}: {' '.join(chs)}")
print("  直した音:", FIX)
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}


def cut(s, upto):
    """旋律を upto 拍までで止め、あとは休み（全員で止める「間」）"""
    out = []; t = 0.0
    for x in s.split():
        L = float(_re.match(r"[0-9.]+", x.split(":")[1])[0])
        if t >= upto: break
        if t + L > upto:
            p, rest = x.split(":", 1); out.append(f"{p}:{upto - t:g}"); t = upto; break
        out.append(x); t += L
    if t < 4: out.append(f"R:{4 - t:g}")
    return " ".join(out)
def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())

# ================= 音色 =================
LEAD = S.track("主役（口笛の録音から・声のようなシンセ）", "lead", patch="kfbFormantLead", volume=0.06, pan=0.0, reverb=0.24, fx=[LP(5600), DL(0.75, 0.12, 0.22)])
BELLM = S.track("始まりと終わりのベル（口笛の録音から）", "keys", patch="kfbOdinGlassybell", volume=0.066, pan=0.05, reverb=0.45, fx=[LP(6000), DL(0.75, 0.2, 0.28)])
ROLE = S.track("迷いのベル（ミ⇄ミ♭・ミ⇄レ♯）", "keys", patch="kfbOdinEtherealBells", volume=0.04, pan=-0.25, reverb=0.45, fx=[LP(6500), DL(0.5, 0.2, 0.3)])
EP = [S.track(f"エレピの和音{i + 1}", "keys", patch="kfbDxTineEp", volume=0.03, pan=(-0.25, 0.25, 0.0)[i], reverb=0.3, fx=[LP(5500)]) for i in range(3)]
POW = [S.track(f"すくい上げる和音{i + 1}", "pad", patch="kfbScoopChord", volume=0.026, pan=(-0.4, 0.4, 0.0)[i], reverb=0.3, duck=0.45, fx=[LP(5500)]) for i in range(3)]
SAW = [S.track(f"広いスーパーソウ{i + 1}", "pad", patch="kfbSupersawWide", volume=0.02, pan=(-0.5, 0.5, 0.0)[i], reverb=0.34, duck=0.45, fx=[LP(5000)]) for i in range(3)]
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.05, pan=(-0.1, 0.0, 0.1, 0.05)[i], reverb=0.35) for i in range(4)]
AAH = S.track("女声のアー（チョップ）", "lead", patch="kfbOdinFemaleAah", volume=0.035, pan=0.15, reverb=0.3, fx=[LP(6000), DL(0.5, 0.12, 0.2)])
PLK = S.track("DX のプラック（連打）", "lead", patch="kfbDxPluck", volume=0.032, pan=0.3, reverb=0.25, fx=[LP(6000), DL(0.75, 0.2, 0.28)])
GLK = S.track("グロッケン（きらめき）", "keys", patch="kfbGlocken", volume=0.034, pan=-0.3, reverb=0.35, fx=[LP(6500)])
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
def role(b, key):
    if key == "E": ROLE.bar(b, "R:0.5 E6:1.5 R:0.5 D#6:0.5' E6:1")
    elif key == "F": ROLE.bar(b, "R:0.5 F6:1.5 R:0.5 E6:0.5' F6:1")
    else: ROLE.bar(b, "R:0.5 E6:1.5 R:0.5 Eb6:0.5' E6:1")
def piano(b, kind):
    ch = S.chords[b]; r = broot(ch, 36); v = sorted(voice(ch, 64, 3))
    if kind == "sparse": PIANO[0].bar(b, f"{N(r)}:2 {N(r + 7)}:1 {N(r + 12)}:1"); [PIANO[1 + j].bar(b, f"R:1 {N(v[j])}:1.5 R:1.5") for j in range(3)]
    elif kind == "lh": PIANO[0].bar(b, f"{N(r)}:1.5 {N(r + 7)}:0.5 {N(r + 12)}:1 {N(r + 7)}:1")
    elif kind == "wide": PIANO[0].bar(b, f"{N(r)}:4"); [PIANO[1 + j].bar(b, f"R:0.5 {N(v[j])}:3.5") for j in range(3)]
    elif kind == "drive": PIANO[0].bar(b, f"{N(r)}:1 {N(r + 12)}:0.5 {N(r + 7)}:1 {N(r + 12)}:0.5 {N(r)}:1"); [PIANO[1 + j].bar(b, f"R:0.5 {N(v[j])}:0.5' R:1 {N(v[j])}:0.5' R:0.5 {N(v[j])}:1") for j in range(3)]
def bass(b, kind):
    ch = S.chords[b]; r = broot(ch)
    if kind == "chorus":
        SUB.bar(b, f"{N(r)}:1.5! R:0.5 {N(r)}:1 R:0.5 {N(r)}:0.5")
        B808.bar(b, f"R:2.5 {N(r + 12)}:0.5' R:0.5 {N(r + 12)}:0.25/ {N(r + 19)}:0.25"); return
    if kind == "verse": SUB.bar(b, f"{N(r)}:2.5 R:0.5 {N(r)}:0.5 R:0.5"); return
    if kind == "pre": SUB.bar(b, f"{N(r)}:1 R:0.5 {N(r)}:1 R:0.5 {N(r)}:1"); return
    if kind == "walk":
        SUB.bar(b, f"{N(r)}:1.5 R:0.5 {N(r)}:1.5 R:0.5")
        B808.bar(b, f"R:1 {N(r + 12)}:0.5' R:1 {N(r + 7)}:0.5' {N(r + 12)}:0.5' R:0.5"); return
    SUB.bar(b, f"{N(r)}:4")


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
KEY = {"ひとりで想う": "C", "言えない": "C", "高く跳ぶ": "C", "近づく": "C", "好き": "E", "ふたりで歩く": "E", "もう一度": "E", "伝わる": "E", "迷い": "E",
       "本当の気持ち": "C", "愛になる": "E", "ふたりの静けさ": "C"}


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]; m = MEL[n][i]
    if n in ("ひとりで想う", "ふたりの静けさ"):         # 静かな旋律: ベルが録音をそのままたどる。始まりは旋律だけ → 和音がそっと答える
        end = n == "ふたりの静けさ"
        BELLM.bar(b, m)
        if i >= 4 or end: held(POW, b, 62, "?:4" if not (end and last) else "?:3 R:1"); piano(b, "wide" if i % 2 == 0 else "sparse")
        if i >= 8 and not end: SUB.bar(b, f"{N(broot(ch))}:4"); sparkle(b)
        if i in (6, 7) or (end and i in (8, 10)): role(b, "C")
        if not end and last: RIS.bar(b, "C4:4"); REV.bar(b, "R:2 C4:2")
    elif kd == "verse":                                  # A: 録音のゆれ
        two = n == "ふたりで歩く"
        LEAD.bar(b, m if (i >= 4 or i % 2 == 0) else soft(m))
        chords(EP, b, ("x..x....x.......", "x.....x...x..x..")[i % 2], 64)
        piano(b, "lh" if two else "sparse")
        bass(b, "walk" if two else "verse"); dr(b, "verse2" if two else "verse", crash=i in (0, 8), fill="roll" if i in (7, 15) else ("trap" if i % 4 == 1 else None))
        if i >= 8: held(POW, b, 62, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<")
        if i % 4 == 3: sparkle(b)
    elif kd == "pre":                                    # B: 録音の「半音ずつ登る」。最後の 2 拍は全員止める
        LEAD.bar(b, m); held(SAW, b, 64, "?:4<" if i % 2 == 0 else ("?:2 R:2" if last else "?:4"))
        chords(EP, b, "x.x.x.x.x.x.x.x." if not last else "x.x.x.x.........", 66)
        if last: SUB.bar(b, f"{N(broot(ch))}:1! {N(broot(ch))}:1 R:2"); PIANO[0].bar(b, f"{N(broot(ch, 36))}:2! R:2")
        else: bass(b, "pre"); piano(b, "drive" if i >= 4 else "lh")
        dr(b, "build" if i >= 6 else "pre", fill="stop" if last else None)
        if i == 4: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:3 C4:1")
    elif kd == "chorus":                                 # サビ: 録音の中ほど（ミのまわり）。全員で
        j = i % 8; big = n != "好き"
        LEAD.bar(b, m); held(SAW, b, 66, "?:4" if j % 4 == 0 else "R:0.5 ?:3.5<")
        chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66); piano(b, "drive")
        if big or i >= 8: arp(b, pat="xxxxxxxxxxxxxxxx" if (big and j % 2 == 0) else "x.x.x.x.x.x.x.x.")
        if j % 2 == 1: aah(b)
        if j in (3, 7): sparkle(b, 90)
        if j == 5: role(b, KEY[n])
        mid = n == "伝わる" and 8 <= i < 12
        bass(b, "walk" if mid else "chorus"); dr(b, ("walk" if mid else "chorus2") if big else "chorus", crash=j == 0,
                                                 fill=("stop" if last else "roll") if j == 7 else ("trap" if j == 2 else None))
        if i == 0: IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3")
        if j == 3 and not n == "愛になる":               # 4小節めの最後の拍は全員で止める（間）
            D.set(b, D.K[b][:12] + "....", D.S[b][:12] + "....", D.H[b][:12] + "....")
            held(SAW, b, 66, "?:3 R:1"); chords(POW, b, "x..x..x.x..x....", 66); r_ = broot(ch)
            SUB.bar(b, f"{N(r_)}:1.5! R:0.5 {N(r_)}:1 R:1"); B808.bar(b, "R:4")
            PIANO[0].bar(b, f"{N(broot(ch, 36))}:1 {N(broot(ch, 36) + 12)}:0.5 {N(broot(ch, 36) + 7)}:1 R:1.5")
            if big or i >= 8: arp(b, pat="x.x.x.x.x.x.....")
    elif kd == "solo":                                   # 高く跳ぶ: 録音の跳ぶ所をリードで。迷い: リードは休み、グロッケンが録音をたどり、迷いのベルが前に出る
        if n == "高く跳ぶ":
            LEAD.bar(b, m); aah(b) if i % 2 == 1 else None
            arp(b, pat="x.x.x.x.xxx.x.x."); chords(EP, b, "x..x....x..x....", 64); held(POW, b, 64, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<")
            bass(b, "walk"); dr(b, "walk", crash=i in (0, 8), fill="roll" if last else ("trap" if i % 4 == 3 else None))
        else:
            GLK.bar(b, " ".join(tok if tok.startswith("R") else N(midi(_re.match(r"[A-G][#b]?-?\d", tok)[0]) + 12) + ":" + tok.split(":", 1)[1] for tok in m.split()))
            if i % 2 == 0: role(b, "E")
            arp(b, pat="xxxxxxxxxxxxxxxx" if i >= 8 else "x.x.x.x.x.x.x.x."); chords(EP, b, "x.......x.......", 64); held(POW, b, 64, "?:4")
            bass(b, "walk" if i >= 4 else "hold"); dr(b, "half" if i < 8 else "walk", crash=i in (0, 8), fill="roll" if last else None)
        if last: RIS.bar(b, "C4:4")
    elif kd == "bridge":                                 # 本当の気持ち: ピアノの右手が録音の「ため息」をたどる。左手と、後半からパッド
        PIANO[3].bar(b, soft(m)); piano(b, "lh")
        if i >= 4: held(POW, b, 62, "?:4"); SUB.bar(b, f"{N(broot(ch))}:4")
        if i in (1, 5): role(b, "C")
        if i == 4: RIS.bar(b, "D4:16")
        if i >= 6: dr(b, "half", fill="roll" if last else None)
        if last: D.set(b, D.K[b][:8] + "........", D.S[b][:8] + "....XxXX", NO); REV.bar(b, "R:2 C4:2")

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass・150。コンセプトは愛。人間の録音（口笛・約6分）の流れをそのまま旋律にした（約4分30秒ぶん。16分の升目にそろえ、"
          "短すぎる飾りの音だけまとめた）。和音は小節ごとに録音の音から選んだ。録音と同じく、ハ長調 → サビはホ長調 → 終わりはハ長調に戻る。"
          "旋律だけの静かな始まりと終わり。迷いのベル（ミ⇄ミ♭・ミ⇄レ♯）がこの曲だけの音。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ひとりで想う": 0.6, "言えない": 0.0, "高く跳ぶ": 0.4, "近づく": 0.0, "好き": 2.2,
                                          "ふたりで歩く": 1.0, "もう一度": 0.4, "伝わる": 2.4, "迷い": 1.5, "本当の気持ち": 0.6, "愛になる": 2.7, "ふたりの静けさ": 0.9},
     swing=0.0, feel="tight", human=0.2, kick=0.9)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
