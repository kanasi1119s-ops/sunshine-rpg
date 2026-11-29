# UG 14「フレンド申請」（仮）Friend Request — 重音テト（クリア）のボカロ。Kawaii future bass。4分の4・テンポ80・変ニ長調（D♭）。100小節・約5分。
#
# 2026-11-29 人間「kawaiifutureベースで5分ぐらい。テンポ80。音を伸ばすのとディレイを上手くつかって、休符もうまく使って。キーボード、シンセ、FXを使う。
#   コンセプトはワクワクしてオンラインゲームが始まり、女の子のプレイヤーと出会い、切磋琢磨して強くなり、助け合い、恋をする物語。楽器交互の刻みも入れて。」→ ボカロ曲（歌入り）
# 形: くじ（tools/vt3/form_dice.py --skeleton 1480 300 80）の骨組みのまま:
#   サビ（別の和音）8 → ドロップ 8 → A（倍の速さ）12 → B 8 → 立ち上げ 8 → サビ 10 → 楽器のソロ 8 → B（5小節の句）16 → A 8 → サビ 14（途中でぷつっと終わる）
#   1つめの「サビ（別の和音）」は、くじの「いちばん静かな場面から始まる」に合わせて、歌のない静かな前奏（起動の前）にした。
# この曲だけのもの: 2人のプレイヤー＝2つの楽器（左＝電子ピアノ＝ぼく、右＝プラックとベル＝女の子）。
#   はじめは交互に刻む（すれちがい）→ 立ち上げで交互がどんどん細かくなる（競い合い）→ ソロで相手の最後の音を拾ってかけ合う →
#   B では片方がのばしている間にもう片方が動く（相手の休符を埋める＝助け合い）→ 最後のサビで初めて同じリズムで重なる（恋）。
#   終わりはサビの途中で音が切れ、2人ぶんのディレイの返事だけが残って消える。
# 歌詞: 曲名の言葉（フレンド申請）は歌わない。
from vocalo_lib import *
from loud25_drums import Library
import re as _re, os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("50", "friend", "フレンド申請（仮）", "Friend Request", 80, 4, "Db", "major", "カワイイ・フューチャーベース（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
KA = Key("Db", "major")
SC = []


def scene(name, n, kind, chs):
    assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)


CH = ["Gbmaj9", "Fm7", "Ebm9", "Ab7sus4", "Amaj7", "Abadd9", "Gbmaj7#11", "Ab13", "Dbmaj9", "Dbmaj9"]
AA = ["Dbmaj9", "Fm9", "Bbm11", "Bmaj7"]
BB = ["Ebm9", "Fm7", "Gbmaj9", "Ab6"]
scene("起動", 8, "intro", ["Bbm9", "Bbm9", "Gbmaj7", "Gbmaj7", "Dbmaj7/F", "Dbmaj7/F", "Cm7b5", "F7"])
scene("はじまり", 8, "drop", ["Gbmaj9", "Ab6", "Fm7", "Bbm9"] * 2)
scene("冒険", 12, "verse", AA * 3)
scene("出会い", 8, "pre", BB * 2)
scene("競う", 8, "pre", ["Ebm9", "Fm7", "Gbmaj7", "Ab7sus4"] * 2)
scene("サビ1", 10, "chorus", CH)
scene("かけ合い", 8, "solo", ["Bbm9", "Bmaj7", "Bbm9", "Ab13"] * 2)
scene("助け合い", 16, "bridge", BB * 4)
scene("想い", 8, "verse", AA * 2)
scene("サビ2", 14, "chorus", CH + ["Gbmaj9", "Fm7", "Ebm9", "Ab7sus4"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
CUT = S.sc("サビ2")[12]                                                                        # この小節の3拍目で、ぷつっと切れる

D = S.drumkit(); LY = Lyrics(S); N = lambda m: nm(m); FXH = {}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
EP = [S.track(f"電子ピアノ（左の人・和音）{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.07, pan=(-0.5, -0.36, -0.43)[i], reverb=0.25,
              fx=[LP(7000), {"type": "delay", "beats": 0.75, "mix": 0.16, "feedback": 0.32}]) for i in range(3)]
EPLO = S.track("電子ピアノ（左手・根音と5度）", "keys", patch="surgeKeysFmEPiano135", volume=0.06, pan=-0.15, reverb=0.18, fx=[LP(3200)])
EPS = S.track("電子ピアノ（右手・ソロ）", "keys", patch="surgeKeysLightEp", volume=0.12, pan=-0.3, reverb=0.22, fx=[LP(7500), {"type": "delay", "beats": 0.75, "mix": 0.18, "feedback": 0.3}])
PL = [S.track(f"プラック（右の人・和音）{i + 1}", "lead", patch="kfbSquarePluck", volume=0.05, pan=(0.5, 0.36, 0.43)[i], reverb=0.22, fx=[LP(6500), DL(0.75, 0.22, 0.35)]) for i in range(3)]
PLS = S.track("プラック（右の人・ソロ）", "lead", patch="kfbSquarePluck", volume=0.1, mono=True, pan=0.3, reverb=0.22, fx=[LP(6500), DL(0.75, 0.24, 0.35)])
BELL = S.track("ベル（女の子の声のかわり）", "lead", patch="kfbBrightBells", volume=0.07, pan=0.35, reverb=0.35, fx=[LP(7000), DL(0.75, 0.26, 0.42)])
ARP = S.track("プラックのかけ上がり（ピロピロピーン）", "lead", patch="kfbSquarePluck", volume=0.05, pan=0.2, reverb=0.25, fx=[LP(6500), DL(0.75, 0.3, 0.45)])
DRM = S.track("のばす音（ドリームリード）", "lead", patch="kfbDreamLead", volume=0.045, mono=True, pan=-0.1, reverb=0.35, fx=[LP(4500), DL(1.5, 0.25, 0.4)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.04, pan=(-0.3, 0.3, 0)[i], reverb=0.4, fx=[LP(6000)]) for i in range(3)]
SWL = [S.track(f"ふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.03, pan=-0.4 + 0.4 * i, reverb=0.3, fx=[LP(5000)]) for i in range(3)]
SAW = [S.track(f"スーパーソウの和音{i + 1}", "lead", patch="kfbSupersaw", volume=0.04, pan=(0, 0.35, -0.35, 0.15)[i], reverb=0.22, duck=0.3, fx=rack_supersaw(lp=5000, wide=0.45)) for i in range(4)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.13, pan=0)
BS2 = S.track("ベース（輪郭）", "bass", patch="surgeBassWarmSquare", volume=0.045, pan=0, fx=[LP(1800)])
FX = lambda name, v, pn=0.0, rv=0.25: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXA, FXB = FX("効果音の重ね1（上がる音・当たる音・低く落ちる音・下がる音）", 0.06, 0.1, 0.3), FX("効果音の重ね2（逆回しのシンバル・きらめき・グリッチ）", 0.05, -0.15, 0.35)
CLAP = FX("手びょうし・指パッチン（スネアに重ねる）", 0.05, 0.05, 0.3)
ROLL = FX("ハイハットの細かい連打（32分・3連）", 0.035, 0.2, 0.15)
FXK = {"riser": "F#4", "down": "G4", "rev": "G#4", "impact": "G5", "subdrop": "G#5", "kira": "D4", "kiradn": "D#4", "glitch": "D#6"}
def fxh(b, at, name, L): FXH.setdefault(b, []).append((at, name, min(L, 4 - at)))


def root(ch): return _re.match(r"([A-G][#b]?)", ch)[1]
PCX = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
def low_root(ch, lo=25):
    pc = PCX[root(ch)]; return lo + ((pc - lo) % 12)


def grid_notes(pat, pitch_of):
    """16マスの型を音にする。x/X＝打つ（X は強く）、-＝のばす、.＝休み"""
    out = []; i = 0
    while i < 16:
        L = 1
        if pat[i] in "xX":
            while i + L < 16 and pat[i + L] == "-": L += 1
            out.append(f"{N(pitch_of(i))}:{L * 0.25:g}" + ("!" if pat[i] == "X" else "")); i += L
        else:
            while i + L < 16 and pat[i + L] not in "xX": L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)


def _ch(tracks, b, pat, center, n=3):
    v = sorted(voice(S.chords[b], center, n))
    for j in range(len(tracks)): tracks[j].bar(b, grid_notes(pat, lambda i, j=j: v[j % len(v)]))


# ---- 2人の交互の刻み。L＝左の人（電子ピアノの和音）、R＝右の人（プラックの和音）、B＝2人いっしょ、-＝前の人がのばす、.＝休み ----
def trade(b, pat, epc=63, plc=75, saw=False):
    assert len(pat) == 16, pat
    own = []; cur = "."
    for c in pat:
        if c in "LRB": cur = c
        elif c == ".": cur = "."
        own.append(cur)
    for side, tracks, center in (("L", EP, epc), ("R", PL, plc)):
        g = "".join(("x" if c in (side, "B") else "-" if c == "-" and own[k] in (side, "B") else ".") for k, c in enumerate(pat))
        if "x" in g: _ch(tracks, b, g, center)
    if saw:
        g = "".join(("x" if c == "B" else "-" if c == "-" and own[k] == "B" else ".") for k, c in enumerate(pat))
        if "x" in g: _ch(SAW, b, g, 68, 4)


def trade32(b, beats=3):
    """32分で交互（競い合いのいちばん細かい所）。最後の拍は休む"""
    l, r = sorted(voice(S.chords[b], 63, 3)), sorted(voice(S.chords[b], 75, 3))
    for j in range(3):
        a, c = [], []
        for k in range(beats * 8): (a if k % 2 == 0 else c).append(k)
        EP[j].bar(b, " ".join((f"{N(l[j])}:0.125" if k % 2 == 0 else "R:0.125") for k in range(beats * 8)) + f" R:{4 - beats:g}")
        PL[j].bar(b, " ".join((f"{N(r[j])}:0.125" if k % 2 == 1 else "R:0.125") for k in range(beats * 8)) + f" R:{4 - beats:g}")


def piro(b, at=8, n=7):
    """ピロピロピーン: 和音の音を16分でかけ上がり、最後の音をのばす（やまびこで残る）"""
    t = sorted(voice(S.chords[b], 72, 4)); seq = t + [x + 12 for x in t]
    rest = 16 - at - (n - 1)
    ARP.bar(b, (f"R:{at * 0.25:g} " if at else "") + " ".join(f"{N(seq[k])}:0.25" for k in range(n - 1)) + f" {N(seq[n - 1])}:{rest * 0.25:g}")


def pad(b, center=64, L="x---------------"): _ch(PAD, b, L, center, 3)
def swell(b): _ch(SWL, b, "x---------------", 66, 3)
def eplo(b, pat="x---------------"):
    r = low_root(S.chords[b], 37); EPLO.bar(b, grid_notes(pat, lambda i: r + (7 if i >= 8 else 0)))
def sub(b, pat, oct_at=()):
    r = low_root(S.chords[b], 25); SUB.bar(b, grid_notes(pat, lambda i: r + (12 if i in oct_at else 0)))
SCL = {1, 3, 5, 6, 8, 10, 0}                                                                     # 変ニ長調の音
def bs2(b, pat, steps="0"):
    """輪郭のベース: 根音から音階の上下に歩く（steps は打つ音ごとの段。a＝1段下）"""
    ch = S.chords[b]; r = low_root(ch, 37); cp = {x % 12 for x in voice(ch, 60, 4)}
    L = [m for m in range(r - 12, r + 20) if m % 12 in (SCL | cp) and not (m % 12 not in cp and any((m - c) % 12 in (1, 11) for c in cp))]
    z = L.index(r); st = steps.split(); it = iter(L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:pat.count("x") + pat.count("X")])
    BS2.bar(b, grid_notes(pat, lambda i: next(it)))
def drm(b, which=1, pat="x---------------"):
    """のばす音: 和音の中の音（歌より低い所）を長く。which＝下から何番目"""
    v = sorted(voice(S.chords[b], 62, 4)); DRM.bar(b, grid_notes(pat, lambda i: v[which]))
def bell(b, mel): BELL.bar(b, KA.mel(mel, oct=5))


# ---- 2人のソロのかけ合い: 相手の最後の音を拾って続ける ----
SOLO_SH = [[0, -1, 2, 3, -1, 4, 3, 2, 4, 5, -1, 6, 5, -1, 7, -2], [7, 6, -1, 5, 4, -1, 2, 3, -1, 4, 2, -1, 1, 0, -2, -2],
           [0, 2, 4, -1, 3, 5, 7, -1, 6, 4, -1, 5, 3, -1, 2, -2], [4, -1, 5, 6, -1, 7, -1, 6, 5, 4, 2, -1, 3, -2, -2, -2]]
LAST = [None]
def solo(b, k):
    t = sorted(voice(S.chords[b], 72, 4)); seq = t + [x + 12 for x in t]
    sh = SOLO_SH[k % 4]; out = []; i = 0; first = True
    while i < 16:
        x = sh[i]
        if x == -1: out.append("R:0.25"); i += 1; continue
        if x == -2:
            L = 1
            while i + L < 16 and sh[i + L] == -2: L += 1
            if out and not out[-1].startswith("R"):
                nn, d = out[-1].split(":"); out[-1] = f"{nn}:{float(d) + L * 0.25:g}"
            else: out.append(f"R:{L * 0.25:g}")
            i += L; continue
        p = seq[x]
        if first and LAST[0] is not None: p = LAST[0]                                           # 相手の最後の音から始める
        first = False; out.append(f"{N(p)}:0.25"); LAST[0] = p; i += 1
    (EPS if k % 2 == 0 else PLS).bar(b, " ".join(out))


# ---- ドラム ----
LIB = Library(seed=1480)
NO = "." * 16
TOMQ = {"1": "C4", "2": "A3", "3": "F3", "4": "D3", "a": "C4", "b": "A3", "c": "F3", "d": "D3"}
CYMP = {"c": "C2", "g": "G2", "s": "A2", "n": "B2"}; RIDEP = {"r": "D2", "u": "F2"}
def _lane(s, table, ring):
    out = []; hits = [k for k, c in enumerate(s) if c.lower() in table]
    if not hits: return None
    if hits[0] > 0: out.append(f"R:{hits[0] * 0.25:g}")
    for j, k in enumerate(hits):
        e = hits[j + 1] if j + 1 < len(hits) else 16; L_ = (e - k) if ring else min(e - k, 2)
        out.append(f"{table[s[k].lower()]}:{L_ * 0.25:g}" + ("!" if s[k].isupper() else ""))
        if not ring and e - k > L_: out.append(f"R:{(e - k - L_) * 0.25:g}")
    return " ".join(out)
def lib_bar(b, bar, hat=None):
    D.set(b, bar["k"], bar["s"], hat or bar["h"])
    tm = _lane(bar["t"], TOMQ, False); cy = _lane(bar["c"], CYMP, True); rd = _lane(bar["c"], RIDEP, True)
    if tm: D.tom(b, tm)
    if cy: D.cym(b, cy)
    if rd: D.R.bar(b, rd)
PRE = {}
for _n, _c in (("冒険", dict(kind="verse", energy=(0.3, 0.55), styles=["hiphop", "soul", "funk"])), ("出会い", dict(kind="bridge", energy=(0.2, 0.45), styles=["soul", "hiphop", "funk", "jazz"])),
               ("かけ合い", dict(kind="solo", energy=(0.5, 0.8), styles=["funk", "hiphop", "soul"], need_toms=True)), ("助け合い", dict(kind="bridge", energy=(0.12, 0.6), styles=["soul", "hiphop", "funk"]))):
    _k = _c.pop("kind"); _bs = S.sc(_n)
    for _b, _bar in zip(_bs, LIB.fit(len(_bs), kind=_k, bpm=80, **_c)): PRE[_b] = _bar
USED = sorted({v["_id"] for v in PRE.values()})

# フューチャーベースの型（80 の上で、スネアは 2・4拍）。キックは小節ごとに変える
KD = ["X.........X.....", "X......x..X.....", "X.........X..x..", "X.....X...X....."]
KC = ["X.....x...X..x..", "X.....x.x.X.....", "X..x......X..x..", "X.....x...X.x..."]
SN = ["....X.......X...", "....X..o....X..o", "....X.......X.o.", "....X...o...X..."]
HD = ["x.x.x.x.x.x.x.x.", "x.x.x.O.x.x.x.x.", "x.xxx.x.x.x.xxx.", "x.x.x.x.x.x.O..."]
def fb_drums(b, i, chorus=False, last=False):
    k = (KC if chorus else KD)[i % 4]; s = SN[i % 4]; h = HD[i % 4]
    if last: k = k[:12] + "...."; s = s[:12] + "x.XX"; h = h[:12] + "...."
    D.set(b, k, s, h)
    CLAP.bar(b, "R:1 B4:1 R:2 B4:1" if chorus else "R:1 C5:0.5 R:2.5 C5:0.5 R:0.5" if i % 2 else "R:1 B4:1 R:2 B4:1")
    if i % 2 == 1 and not last: ROLL.bar(b, "R:3.5 C#5:0.125 C#5:0.125 C#5:0.125 C#5:0.125")
    elif i % 4 == 2: ROLL.bar(b, "R:2.5 " + " ".join(["C#5:0.1667"] * 3) + " R:1")


# ================= 歌（1＝D♭4。テトの歌いやすい A3〜E5。この曲は B♭3〜E♭5）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
BAD = []
def sing(name, rows, start=0):
    """rows: [(16マスの型, 度数, 歌詞)]。型の x の数 = 度数の数 = 歌詞の拍（モーラ）の数"""
    bars = S.sc(name)[start:start + len(rows)]; assert len(bars) == len(rows), (name, len(rows), len(bars))
    ml, segs = [], []
    for (g, ds, ly) in rows:
        if g == "R": ml.append("R:4"); continue
        dl = ds.split(); nx = g.count("x")
        if nx != len(dl) or (ly and nx != mora(ly)): BAD.append((name, g, ds, ly, nx, len(dl), mora(ly)))
        out = []; i = 0; k = 0
        while i < 16:
            L = 1
            if g[i] == "x":
                while i + L < 16 and g[i + L] == "-": L += 1
                out.append(f"{dl[k]}:{L * 0.25:g}"); k += 1; i += L
            else:
                while i + L < 16 and g[i + L] != "x": L += 1
                out.append(f"R:{L * 0.25:g}"); i += L
        ml.append(KA.mel(" ".join(out), oct=4)); segs.append(ly)
    for b, m in zip(bars, ml):
        if m != "R:4": V.bar(b, m)
    LY.flow(bars, ml, "/".join(s_ for s_ in segs if s_), name)


R_ = ("R", "", "")
# 冒険（倍の速さ: 16分で言葉をつめる。低い音から6度以上跳んで入る）
sing("冒険", [("x-x-x-x-x-x-x---", "6, 4 3 4 5 4 3", "ひかるがめんに"), ("x--x--------....", "2 1", "とぶ"),
             ("x-x-x-x-x-x-x---", "6, 5 4 5 6 5 4", "しらないまちの"), ("x--x--------....", "3 2", "かぜ"),
             ("x-x-x-xx-x-x-x--", "6, 5 4 3 4 5 6 5", "ひとりであるいた"), ("x--x--------....", "3 2", "みち"),
             ("x-x-x-x-x-x-x---", "6, 4 3 4 5 4 3", "そのときだれか"), ("x--x--x---------", "4 5 6", "のこえ"),
             ("....x-x-x-x-x-x-", "5 6 1' 7 6 5", "ついておいで"), R_,
             ("....x-x-x-x-xx-x", "3 4 5 6 5 4 3", "てをふるきみの"), ("x--x--x---------", "2 3 1", "なまえ")])
# 出会い（小節のまん中から入る）
sing("出会い", [("........x-x--x-x", "5 6 5 3", "よろしく"), ("x-------........", "2", "と"), ("........x-x--x-x", "5 6 1' 7", "ちいさな"), ("x--x--------....", "6 5", "こえ"),
               ("........x-x-xx-x", "6 1' 2' 1' 6", "がめんごし"), ("x-x---x---x-----", "5 4 3 2", "のひかり"), ("........x-x--x-x", "4 5 6 5", "ふたりで"), ("x--x--x---------", "3 4 5", "すすむ")])
# 競う（短い言葉を投げ合う。後半4小節は楽器だけで細かくなっていく）
sing("競う", [("x-x-x-x-........", "1 1 2 3", "まけない"), ("x-x-x-x-........", "3 3 4 5", "きみにも"), ("x-x-x-x-x-x-x-..", "5 5 6 5 4 3 4", "つよくなりたい"), ("x-------x-------", "4 5", "もっと")])
# サビ1（小節のまん中から入る）
sing("サビ1", [("........x-x--x-x", "5 6 1' 2'", "かさねた"), ("x-x-x-xx--x-----", "2' 1' 6 5 6 1'", "ひかりのかず"), ("........x-x--x-x", "5 6 1' 2'", "きのうの"), ("x-x-x-xx--x-----", "2' 1' 6 5 4 5", "ぼくをこえて"),
              ("........x-x--x-x", "4 5 6 1'", "となりで"), ("x-x-x-xx--x-----", "2' 2' 1' 6 5 6", "わらうきみが"), ("........x-x-xx-x", "6 1' 2' 1' 6", "くれたから"), ("x-------x-------", "5 6", "いま"),
              ("x-x-x-x-x-x-x-x-", "1' 1' 2' 1' 6 5 6 1'", "どこまでもいける"), ("x---------------", "1'", "よ")])
# 助け合い（5小節の句: 5＋5＋6）
sing("助け合い", [("x-x-x-x-........", "3 4 5 4", "ころんだ"), ("x--x--------....", "3 2", "ひに"), ("....x-x-x-x-x---", "5 6 5 4 3", "さしだした"), ("x--x--x---------", "4 3 2", "ひかり"), R_,
                 ("x-x-x-x-x-......", "5 6 1' 6 5", "きみのばん"), ("x--x--x---------", "3 4 5", "ぼくが"), ("....x-x-x-x-x---", "6 5 4 3 2", "まもるから"), ("x---------------", "1", "ね"), R_,
                 ("x-x-x-x-........", "1' 1' 6 5", "たりない"), ("x--x--------....", "6 5", "ぶん"), ("....x-x-x-x-x-x-", "4 5 6 5 4 3", "うめあうよう"), ("x---------------", "4", "に"),
                 ("........x-x--x-x", "5 6 1' 2'", "ならんだ"), ("x--x--------....", "1' 6", "かげ")])
# 想い（1拍早く食って入る。いちばん音が少ない）
sing("想い", [("............x-x-", "5 6", "ほん"), ("x--x--x---------", "1' 6 5", "とうは"), ("............x-x-", "4 5", "この"), ("x--x--x---------", "6 5 3", "きもち"),
             ("............x-x-", "3 4", "まだ"), ("x---x---x---x---", "5 4 3 2", "いえない"), ("x-------........", "1", "の"), R_])
# サビ2（同じ音を連打してから跳ぶ）。13小節めの2拍で切れる
sing("サビ2", [("x-x-xx-x--------", "5 5 5 5 2'", "すきなんだ"), ("x--x----........", "1' 6", "いま"), ("x-x-xx-x--------", "5 5 5 5 1'", "とどけたい"), ("x--x--x-----....", "6 5 6", "きみに"),
              ("x-x-xx-x--------", "6 6 6 6 2'", "つないだて"), ("x-------........", "1'", "の"), ("x-x-x-x-x-x-x---", "2' 1' 6 5 6 1' 2'", "ぬくもりがほら"), ("x---------------", "1'", "ね"),
              ("x-x-xx-x--------", "5 5 5 5 2'", "ふたりなら"), ("x--x--x-----....", "1' 6 1'", "どこへ"), ("x-x-xx-x--------", "6 6 6 6 2'", "でもいける"), ("x--x----........", "1' 1'", "よね"),
              ("x-x-x-x-........", "5 5 5 5", "だいすき"), R_])
assert not BAD, BAD


# ================= 伴奏 =================
TR_DROP = ["L.R.L.R.L-..R-..", "L-R-..L.R.L.R---", "LR.LR.LR..L-R-..", "L.R.L.R.LRLR....", "L.R.L.R.L-..R-..", "L-R-..L.R.L.R.L.", "LR.LR.LR..L-R-..", "L.R.L.R.LRLRL..."]
TR_CH1 = ["L--R--L---R--L--", "..R--L--R---L-R-", "L--R--L---R--L--", "R--L--R-..L-R---"]
TR_CH2 = ["B--B--B---B-B---", "B--B--B-..B-B-B-", "B--B--B---B--B--", "B-B---B-B---B..."]
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "起動":                                                       # 画面がつく前: 電子ピアノの和音1つとやまびこ。休みの間に、遠くのベルがサビの断片
        if i in (0, 2, 4, 6): _ch(EP, b, "x---------------", 63)
        if i == 7: _ch(EP, b, "x-----------....", 63)
        if i >= 2: pad(b, 62, "x---------------" if i < 7 else "x-----------....")
        if i == 3: bell(b, "R:2 5:0.5 6:0.5 1':0.5 2':0.5")
        if i == 5: bell(b, "2':0.5 1':0.5 6:0.5 5:0.5 6:1 1':1")
        if i == 6: drm(b, 1, "x---------------")
        if i == 7: fxh(b, 0, "rev", 3)                                     # 逆回しのシンバルが3拍で止まり、4拍目は無音
    elif n == "はじまり":                                                  # ピン → ワクワク: 2人の交互の刻み
        trade(b, TR_DROP[i]); fb_drums(b, i, last=i in (3, 7))
        sub(b, "X---------x-----" if i not in (3, 7) else "X---------x-x...", oct_at=(12,)); bs2(b, ("x---......x-x...", "x---......x--x-.", "x--x......x-....", "x---.....x-x-x..")[i % 4], ("0 4 2", "0 2 a", "0 4 5", "0 2 3 4")[i % 4])
        if i in (1, 5): piro(b, 8)
        if i in (0, 4): drm(b, 2, "x-------........")
        if i == 0: fxh(b, 0, "impact", 2); fxh(b, 0, "kira", 2); fxh(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if i == 4: crash(D, b, "C2", 4)
        if last: fxh(b, 0, "down", 3)
    elif n == "冒険":                                                     # ひとりで進む（ハイハットは倍の速さ）→ 8小節めから右の人（ベル）がこたえる
        _ch(EP, b, "x-------..x-----" if i % 2 == 0 else "x---------------", 63); eplo(b, "x-------x-------")
        bar = PRE[b]
        if i < 4: lib_bar(b, dict(bar, s="".join("o" if c in "xXo" else "." for c in bar["s"])), hat=NO)    # 入り: キックとゴーストだけ
        else: lib_bar(b, bar, hat="xoxoXoxoxoxoXoxo" if i % 4 != 3 else "xoxoXoxoxoxo....")
        if i >= 4: sub(b, "X-----------...." if i % 2 == 0 else "X-------x-------")
        if i % 2 == 1 and 4 <= i < 8: trade(b, "..........R...R.")                             # 歌がのばす所に、右の人が小さく
        if i == 9: bell(b, "R:1 5:0.5 6:0.5 1':1 6:1")
        if i == 11: bell(b, "R:3 3':0.5 2':0.5")
        if i == 0: fxh(b, 0, "kiradn", 2)
        if last: fxh(b, 2, "rev", 2)
    elif n == "出会い":                                                   # よろしく: 休みを多く。のばす和音のやまびこに、ベルの返事
        _ch(EP, b, "x-------........", 63); pad(b, 64); lib_bar(b, PRE[b])
        sub(b, "x---------------" if i % 2 == 0 else "x-------........")
        if i % 2 == 1: bell(b, ("R:2 5:0.5 6:0.5 1':1", "R:2 6:0.5 1':0.5 2':1", "R:2 1':0.5 6:0.5 5:1", "R:2 5:0.5 1':0.5 3':1")[i // 2])
        if i == 0: fxh(b, 0, "kira", 1)
        if last: fxh(b, 0, "riser", 4)
    elif n == "競う":                                                     # 切磋琢磨: 交互の刻みが 8分 → 16分 → 32分。最後の1拍は無音
        if i < 2: trade(b, "L.R.L.R.L.R.L.R.")
        elif i < 4: trade(b, "L.R.L.R.LRLRLRLR")
        elif i < 7: trade(b, "LRLRLRLRLRLRLRLR")
        else: trade32(b, 3)
        if i < 4: D.set(b, "X...x...X...x...", "....X.......X...", "x.x.x.x.x.x.x.x.")
        elif i < 6: D.set(b, "X...X...X...X...", "x.x.x.x.x.x.x.x.", NO)
        elif i == 6: D.set(b, "X...X...X...X...", "xxxxxxxxxxxxxxxx", NO)
        else: D.set(b, "X...X...X.......", "xxxxxxxxxxxx....", NO); ROLL.bar(b, " ".join(["A#4:0.125"] * 24) + " R:1")
        sub(b, "x---x---x---x---" if i < 7 else "x---x---x---....", oct_at=(4, 12)); pad(b, 64 + i, "x---------------" if i < 7 else "x-----------....")
        if i >= 4: swell(b)
        if i == 6: fxh(b, 0, "riser", 4)
        if i == 7: fxh(b, 0, "riser", 3); fxh(b, 0, "rev", 3)
    elif n == "サビ1":                                                    # 強くなる: 2人はまだ交互。のばす和音とピロピロピーン
        trade(b, TR_CH1[i % 4] if i < 9 else "L--R--L-........"); fb_drums(b, i, chorus=True, last=i == 9)
        swell(b) if i % 2 == 0 else None; pad(b, 66); drm(b, (1, 2)[i % 2])
        sub(b, "X-----x---X-----" if i % 2 == 0 else "X---------x---x-", oct_at=(6,)); bs2(b, ("x-----x--x-x----", "x--x-----x--x---", "x-----x--x-x----", "x---x--x--x-.x--")[i % 4], ("0 4 5 4", "0 2 4 7", "0 a 2 4", "0 7 6 4 2")[i % 4])
        if i % 2 == 1 and i < 9: piro(b, 8)
        if i == 0: fxh(b, 0, "impact", 2); fxh(b, 0, "subdrop", 2); fxh(b, 0, "kira", 1); crash(D, b, "C2", 4)
        if i in (4, 8): crash(D, b, "C2", 4)
        if last: fxh(b, 0, "down", 3); fxh(b, 2, "glitch", 0.5)
    elif n == "かけ合い":                                                 # 競い合い: 電子ピアノとプラックが1小節ずつ、相手の最後の音から
        solo(b, i); eplo(b, "x-------x-------"); pad(b, 62)
        lib_bar(b, PRE[b]); sub(b, "X-----x-x-------" if i % 2 == 0 else "X---------x-x---")
        if i == 0: fxh(b, 0, "impact", 2); crash(D, b, "C2", 4)
        if last: fxh(b, 0, "riser", 4)
    elif n == "助け合い":                                                 # 片方がのばしている間に、もう片方が動く
        pad(b, 62)
        if i % 2 == 0: drm(b, 1); ARP.bar(b, "R:2 " + " ".join(f"{N(x)}:0.5" for x in sorted(voice(S.chords[b], 74, 4))))
        else: _ch(EP, b, "x---------------", 63); bell(b, ("R:2.5 5:0.5 6:0.5 5:0.5", "R:2.5 1':0.5 2':0.5 1':0.5", "R:2.5 6:0.5 5:0.5 3:0.5", "R:2.5 5:0.5 1':1",
                                                             "R:2.5 2':0.5 1':0.5 6:0.5", "R:2.5 5:0.5 6:0.5 1':0.5", "R:2.5 3':0.5 2':0.5 1':0.5", "R:2 5:0.5 6:0.5 1':1")[i // 2])
        if i >= 8: sub(b, "x-------x-------"); lib_bar(b, PRE[b])
        elif i >= 4: lib_bar(b, dict(PRE[b], k="".join(c if c != "X" else "x" for c in PRE[b]["k"])))
        if i in (8, 12): swell(b)
        if i == 0: fxh(b, 0, "kiradn", 2)
        if last: fxh(b, 0, "down", 4)
    elif n == "想い":                                                     # 言えない気持ち: 電子ピアノとやまびこだけ。最後に2拍休む
        _ch(EP, b, "x---------------" if i < 7 else "x-------........", 61); eplo(b, "x---------------" if i < 7 else "x-------........")
        if i == 0: fxh(b, 0, "kiradn", 2)
    elif n == "サビ2":                                                    # 恋: 2人が初めて同じリズムで重なる。13小節めの3拍目で切れる
        if b < CUT:
            trade(b, TR_CH2[i % 4], saw=True); fb_drums(b, i, chorus=True, last=i == 11)
            swell(b) if i % 2 == 0 else None; pad(b, 66); drm(b, (1, 2)[i % 2])
            sub(b, "X-----x---X-----" if i % 2 == 0 else "X---------x---x-", oct_at=(6,)); bs2(b, ("x-----x--X-x----", "x--x-----X--x---", "x-----x--X-x-x--", "x---x--x--X-.x--")[i % 4], ("0 4 5 4", "0 2 4 7", "0 a 2 4 5", "0 7 6 4 2")[i % 4])
            if i % 2 == 1: piro(b, 8)
            if i == 0: fxh(b, 0, "impact", 2); fxh(b, 0, "subdrop", 2); fxh(b, 0, "kira", 1); crash(D, b, "C2", 4)
            if i in (4, 8): crash(D, b, "C2", 4)
        elif b == CUT:                                                     # ぷつっ: 2人いっしょに打って、音が切れる。やまびこだけが残る
            trade(b, "B--B--B-........", saw=True); D.set(b, "X.....X.........", "....X...........", "x.x.x.x........."); sub(b, "X-----x-........")
            fxh(b, 2, "glitch", 0.5)

for b, hits in FXH.items():                                                     # 効果音の重ねがけ: 1つめ・2つめのパートに振り分ける
    A_, B__ = [], []
    for at, name, L_ in sorted(hits): (A_ if name in ("riser", "impact", "subdrop", "down") else B__).append((at, name, L_))
    for tr, lst in ((FXA, A_), (FXB, B__)):
        out, t = [], 0.0
        for at, name, L_ in lst:
            if at < t - 1e-6: continue
            if at - t > 1e-6: out.append(f"R:{at - t:g}")
            out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
        if 4 - t > 1e-6: out.append(f"R:{4 - t:g}")
        if lst: tr.bar(b, " ".join(out))
S.fade_out = 0
S.desc = ("仮: 重音テトのカワイイ・フューチャーベース（変ニ長調・テンポ80・約5分）。オンラインゲームで女の子のプレイヤーと出会い、競い合い、助け合い、恋をする。"
          "2人を左の電子ピアノと右のプラック・ベルにして、交互の刻み → かけ合い → 相手の休みを埋める → 最後のサビで初めて重なる。サビの途中で切れて、やまびこだけが残る。自作")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import *
path = sys.argv[1]
final_gain(path, {"起動": 6.5, "想い": 4.5, "助け合い": 1.1})                                     # 値は dB。前奏と想いが他より7〜9dB小さかった
if VOCAL:
    backing(path, 0.9)
    remark(path, S, std_mark(("chorus",)))
    remark(path, S, lambda x: x["mark"].replace("!", "").replace("?", ""))
    vocal_polish(path, S, {"intro": 8, "verse": 8, "pre": 12, "chorus": 16, "bridge": 6, "outro": 6, "break": 8, "drop": 8, "solo": 8}, scoop=0.06, slash=0.25, vib_min_beats=1.5, vib_start=0.45, auto=0.6, breaths=0.0)
    voice_by_scene(path, S, {}, default="clear")
    sing_ends(path, S, human=0.3)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path); drum_center(js); js["human"] = 0.35; js["swing16"] = 0.08; js["grooveFeel"] = "laidback"
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85                         # 人間「バスドラ85にしよう」
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
