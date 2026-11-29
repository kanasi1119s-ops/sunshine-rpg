# UG 13「空気を切る」（仮）Slicing the Air — 重音テト（クリア）のボカロ。Kawaii future bass × プログレメタル。4分の4・ロ短調。
#   テンポは 120 → 140 → 160 の3段階（変わり目は1〜2小節止める）。最後はテンポを落として終わる。約7分30秒。
#
# 2026-11-29 人間「kawaiifutureベースのプログレメタルを7から8分の曲で。シンセ、FXは重ねがけ。キーボードはクリアと重低音の重ね。テンポは120から160で3段階の変化あり。
#   ボカロ曲。間も緩急も入れて。dメロとかサビが3種類あっても良い。コンセプトは空気を切るバイクとジェット機」「バイクのFXもダウンロードしてよし。ジェット音もダウンロードしてよし」
# 形: くじ（tools/vt3/form_dice.py --skeleton 2161 450 140 --min-chorus 4 --not-start ドラムだけ --not-start 最後のサビ --not-groove four --not-groove funk16）。
#   29の場面を、テンポで3つの部に分けた。始まり＝ベースだけ（→ バイクのエンジンがかかり、アイドリングにベースが合わせる前奏）／終わり＝テンポを落として終わる。
#   くじの「Dメロ3（5小節の句）」は歌を休ませて、キーボードとシンセのソロにした（歌の場面が長すぎるため）。
# 物語: 第1部（120）夜明け前、バイクで高速道路へ。第2部（140）空港の横で、滑走路のジェット機と並んで走る。追いつけない。
#   第3部（160）ジェットが離陸する瞬間、アクセル全開で空気を切る。朝日の中でテンポが落ちて、エンジンを止める。
# この曲だけのもの: バイクとジェットの録音（kawaiiFx C#7 エンジン・D7 加速・D#7 通りすぎる・E7 ジェットの離陸。docs/assets-credits.md。ジェットは CC-BY 3.0 でクレジットが必要）。
#   部の変わり目で、ギアを上げるように1〜2小節止めて「加速の音」→ 次のテンポ。サビは3種類（①5小節の句・②1拍早く食う・③高く長くのばす）。
# 音: ラウドのギター（看板リフ＋透明感の層・左右のリズム。参考の音 wide-dark-wall）／ベース bnb-loud／ドラム crocell-punch（プログレの型: 3・3・2、5つずつ、リニア、3連のタム）／
#   キーボード＝クリア（ガラスのピアノ）と重低音（同じ和音を2オクターブ下の FMピアノ＋低い正弦波）の重ね／シンセ＝スーパーソウ・ふくらむ和音・プラック・パッドの重ね／FX の重ねがけ。
# 歌詞: 曲名の言葉（空気を切る）はそのまま歌わない（「きりさいて」は使う）。
from vocalo_lib import *
import lm25_lib as L9
import re as _re, os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("49", "kiru", "空気を切る（仮）", "Slicing the Air", 120, 4, "B", "minor", "カワイイ・フューチャーベース × プログレメタル（ボカロ）")
S.kit = "crocell-punch"; S.flags = S.flags + " --ref-tone wide-dark-wall --bass bnb-loud --space room --space-wet 0.06"
KA = Key("B", "minor")
AA = ["Bm9", "Gmaj7", "Em9", "F#7sus4"]
CH1 = ["Gmaj9", "A", "F#m7", "Bm9", "Em9", "Gmaj7", "A", "Bm9"]
CH2 = ["Dmaj9", "Em9", "F#m7", "Gmaj7", "Em9", "C#m7b5", "F#7sus4", "F#7sus4"]
CH3 = ["Dmaj9", "A", "Bm9", "Gmaj7"]
QQ = ["Gmaj7", "Gm6", "Dmaj9", "Dmaj9"]
DD = ["Em9", "F#m7", "Gmaj7", "Asus4", "Em9", "F#m7", "Gmaj7", "A"]
SOL = ["Bm9", "Dmaj9", "Em9", "F#7sus4"]
DR = ["Bm9", "Gmaj7", "Em9", "F#7sus4"]
SC = []


def scene(name, n, kind, chs):
    assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)


# ---- 第1部（120）----
scene("前奏", 8, "intro", ["Bm9"] * 8)
scene("走り出し", 8, "verse", ["Bm9", "Bm9", "Gmaj7", "Gmaj7", "Em9", "Em9", "F#7sus4", "F#7sus4"])
scene("サビ1", 16, "chorus", CH1 * 2)
scene("にせ1", 8, "pre", ["Em9", "F#m7", "Gmaj7", "A"] * 2)
scene("静か1", 16, "bridge", QQ * 4)
scene("ソロ1", 8, "solo", SOL * 2)
scene("A1", 8, "verse", AA * 2)
scene("フック1", 10, "break", CH1 + ["Em9", "F#7sus4"])
scene("サビ2", 8, "chorus", CH2)
scene("ソロ2", 8, "solo", SOL * 2)
# ---- 第2部（140）----
scene("B1", 4, "pre", ["Em9", "Gmaj7", "Asus4", "A"])
scene("A2", 12, "verse", AA * 3)
scene("早口1", 6, "verse", ["Bm9", "Bm9", "Gmaj7", "Gmaj7", "Em9", "F#7sus4"])
scene("A3", 4, "verse", AA)
scene("フック2", 8, "break", CH1)
scene("ドロップ1", 6, "drop", DR + DR[:2])
scene("A4", 8, "verse", AA * 2)
scene("サビ1b", 16, "chorus", CH1 * 2)
scene("D1", 8, "bridge", DD)
scene("フック3", 8, "break", CH2)
# ---- 第3部（160）----
scene("D2", 12, "bridge", DD + DD[:4])
scene("A5", 16, "verse", AA * 4)
scene("ソロ3", 12, "solo", SOL * 3)
scene("B2", 8, "pre", ["Em9", "Gmaj7", "Asus4", "A"] * 2)
scene("サビ3", 8, "chorus", CH3 * 2)
scene("早口2", 4, "verse", AA)
scene("ドロップ2", 6, "drop", DR + DR[:2])
scene("サビ3b", 10, "chorus", CH3 * 2 + ["Gmaj7", "A"])
scene("静か2", 6, "bridge", QQ + QQ[:2])
scene("終わり", 6, "outro", ["Bm9", "Gmaj7", "Em9", "F#7sus4", "Bm9", "Bm9"])
B2_ = S.sc("B1")[0]; B3_ = S.sc("D2")[0]; BE = S.sc("終わり")[0]
S.tempo = [{"bar": B2_ + 1, "bpm": 140}, {"bar": B3_ + 1, "bpm": 160}] + [{"bar": BE + 1 + k, "bpm": v} for k, v in enumerate((156, 150, 142, 134, 126, 118))]
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

D = S.drumkit(); LY = Lyrics(S); N = lambda m: nm(m); FXH = {}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
_strip = lambda p: {k: v for k, v in p.items() if k not in ("role", "instrument", "notes")}
_rf = L9.riff_parts("R:4", vol=0.1); _rh = L9.rhythm_parts("R:4", "R:4")
RIFF = S.track("看板リフ", "distGuitar", **_strip(_rf[0])); RIFFC = S.track("看板リフ（透明感の層）", "distGuitar", **_strip(_rf[1]))
RL = S.track("リズム（根音）", "distGuitar", **_strip(_rh[0])); RH = S.track("リズム（5度）", "distGuitar", **_strip(_rh[1]))
BASS = S.track("ベース", "bass", volume=0.15, pan=0, amp="bassSplit", ampDrive=0.6, duck=0.2, fx=[{"type": "eq", "low": 0, "mid": 3, "midHz": 2200, "high": 2}])
KC = [S.track(f"キーボード（クリア）{i + 1}", "keys", patch="surgeKeysAliasGlassPiano2", volume=0.06, pan=(-0.25, -0.05, 0.15, 0.3)[i], reverb=0.25, fx=[LP(7000)]) for i in range(4)]
KH = [S.track(f"キーボード（重低音）{i + 1}", "keys", patch="surgeKeysFmPiano1", volume=0.07, pan=(-0.1, 0.1)[i], reverb=0.12, fx=[LP(1800)]) for i in range(2)]
SUB = S.track("キーボードの下の低い正弦波", "bass", patch="kfbSub", volume=0.1, pan=0, gainDb=-6)
KS = S.track("キーボード（右手・ソロ）", "keys", patch="surgeKeysAliasGlassPiano2", volume=0.14, pan=-0.1, reverb=0.2, fx=[LP(7500), {"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.25}])
SAW = [S.track(f"スーパーソウの重ね{i + 1}", "lead", patch="kfbSupersaw", volume=0.045, pan=(0, 0.35, -0.35, 0.15)[i], reverb=0.22, duck=0.3, fx=rack_supersaw(lp=5000, wide=0.45)) for i in range(4)]
SWL = [S.track(f"ふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.03, pan=-0.4 + 0.4 * i, reverb=0.3, fx=[LP(5000)]) for i in range(3)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.045, pan=(-0.3, 0.3, 0)[i], reverb=0.35, fx=[LP(6000)]) for i in range(3)]
ARP = S.track("プラックのかけ上がり", "lead", patch="surgeNicePluck", volume=0.055, pan=0.22, reverb=0.25, fx=[LP(6000), {"type": "pingpong", "beats": 0.75, "mix": 0.2, "feedback": 0.3}])
SL = S.track("シンセのソロ（重ね: ベルの鳴るリード）", "lead", patch="surgeFantasyBell", volume=0.08, mono=True, pan=0.1, reverb=0.25, fx=[LP(6000), {"type": "delay", "beats": 0.75, "mix": 0.15, "feedback": 0.3}])
FX = lambda name, v, pn=0.0, rv=0.2: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXA, FXB = FX("効果音の重ね1（上がる音・当たる音・低く落ちる音）", 0.06, 0.1, 0.3), FX("効果音の重ね2（逆回し・グリッチ・きらめき・風）", 0.05, -0.15, 0.3)
VEH = FX("バイクとジェットの音", 0.1, 0.0, 0.1)
FXK = {"riser": "F#4", "down": "G4", "rev": "G#4", "impact": "G5", "subdrop": "G#5", "kira": "D4", "glitch": "D#6", "wind": "C7"}
VK = {"engine": "C#7", "accel": "D7", "pass": "D#7", "jet": "E7"}
def fxh(b, at, name, L): FXH.setdefault(b, []).append((at, name, min(L, 4 - at)))
def veh(b, name, at=0, L=4): VEH.bar(b, (f"R:{at:g} " if at else "") + f"{VK[name]}:{min(L, 4 - at):g}" + (f" R:{4 - at - min(L, 4 - at):g}" if 4 - at - min(L, 4 - at) > 1e-6 else ""))
def layer_up(b): fxh(b, 0, "riser", 4)                                                     # 立ち上げの重ねがけ（上がる音＋逆回し）
def layer_hit(b, big=False): fxh(b, 0, "impact", 2); fxh(b, 0, "subdrop" if big else "kira", 2)


def root(ch):
    m = _re.match(r"([A-G][#b]?)", ch); return m[1]
PCX = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
def low_root(ch, lo=35):                                                                     # 35 = B1（ギターの7弦・ドロップ）
    pc = PCX[root(ch)]; m = lo + ((pc - lo) % 12); return m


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


# ---- 音の階段（ロ短調の音。和音にぶつかる音は外す）----
SCALE = {11, 1, 2, 4, 6, 7, 9}
def ladder(b, lo):
    """その小節の根音から上下に、使える音を並べる。返り値 (並び, 根音の位置)"""
    ch = S.chords[b]; r = low_root(ch, lo); cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCALE if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]
    return L, L.index(r)

def tone(L, z, ch, r):
    """riff の1文字 → 音。0〜9＝根音から上へ何段目、a/b＝下へ1・2段、p＝半音上（フリジアンの暗さ）、f＝増4度"""
    if ch == "p": return r + 1
    if ch == "f": return r + 6
    if ch in "ab": return L[z - (1 if ch == "a" else 2)]
    return L[z + int(ch)]

def riff_notes(s, pitch, kick=False):
    """16文字の riff を音にする。休みのあとの音は強く（！）。kick=True なら、同じ所のキックの型も返す"""
    out = []; kk = ["."] * 16; i = 0
    while i < 16:
        c = s[i]; L_ = 1
        if c not in ".-":
            while i + L_ < 16 and s[i + L_] == "-": L_ += 1
            acc = i == 0 or s[i - 1] == "."; out.append(f"{N(pitch(c))}:{L_ * 0.25:g}" + ("!" if acc else "")); kk[i] = "X" if acc else "x"
        else:
            while i + L_ < 16 and s[i + L_] in ".-": L_ += 1
            out.append(f"R:{L_ * 0.25:g}")
        i += L_
    return (" ".join(out), "".join(kk)) if kick else " ".join(out)


# ---- ギター（プログレメタルのリフ）。根音のきざみだけでなく、音が動く・フリジアンの半音・7つずつのかたまりで小節をまたぐ ----
RIFFS = {
    "332":  ["0-.0-.7-.0-.p-4-", "0-.0-.6-.4-.3-2-", "0-.0-.7-.0-.p-4-", "0-.p-.0-.7-.6-5-"],
    "5":    ["0-0-.4-3-.0-0-.7", "0-0-.p-0-.6-5-.4"],
    "gal":  ["0.00p.007.006.00", "0.004.005.006.77"],
    "chug": ["0.0.p.0.0.4.3.2.", "0.0.p.0.2.3.4.5."],
    "stab": ["0-------....4-5-", "0-------....6-4-"],
    "long": ["0---------------", "0-------4-------"],
    "run":  ["0123456776543210"],
}
SEVEN = "0-.07-."                                                                              # 7マスのかたまり（4/4 の上で、小節をまたいでずれていく）
GR = {}                                                                                        # 小節ごとのギターの riff（ベース・キックが合わせる）

def riff_of(b, kind):
    n, i, L, _ = S.scene_of(b)
    if kind == "7": return "".join(SEVEN[(i * 16 + k) % 7] for k in range(16))
    v = RIFFS[kind]; s = v[i % len(v)]
    if i == L - 1 and kind in ("332", "5", "7", "gal") and n not in ("ソロ2", "フック3"): s = RIFFS["run"][0]   # 場面の最後: 16分で駆け上がって下りる
    return s

def guitar(b, kind, clear=True):
    s = riff_of(b, kind); GR[b] = s
    L, z = ladder(b, 35); r = L[z]
    RIFF.bar(b, riff_notes(s, lambda c: tone(L, z, c, r)))
    RL.bar(b, riff_notes(s, lambda c: tone(L, z, c, r))); RH.bar(b, riff_notes(s, lambda c: tone(L, z, c, r) + 7))
    if clear:
        if kind in ("long", "stab"):                                                            # 透明感の層: のばす所は、上で和音を分けて弾く
            t = sorted(voice(S.chords[b], 64, 4)); o = (0, 1, 2, 3, 2, 1, 3, 2) if b % 2 else (0, 2, 1, 3, 0, 2, 3, 1)
            RIFFC.bar(b, " ".join(f"{N(t[k])}:0.5" for k in o))
        else: RIFFC.bar(b, riff_notes(s, lambda c: tone(L, z, c, r) + 12))


# ---- ベース（メロディを持つ）。リフの場面はギターと同じ動き（ユニゾン）、歌の場面は和音の音とつなぎの音で歩く ----
BMEL = {
    "verse":  [("X-.x-.X-..x-x-x-", "0 0 4 2 3 4"), ("X---x-.x-.x-X-.-", "0 7 6 4 2"), ("X-.x-.X-x-x-.xx-", "0 0 2 4 5 4 2"), ("X-.x-.X-.x-.xxxx", "0 0 7 0 4 5 6 7")],
    "light":  [("X-------..x-x---", "0 4 2"), ("X-------..x---x-", "0 6 4"), ("X-------x---x-x-", "0 2 3 4"), ("X-------..x-xxx-", "0 7 6 5 4")],
    "chorus": [("x-x-x-x-x-x-x-x-", "0 0 7 0 0 0 4 5"), ("x-x-x-x-x-x-x-x-", "0 0 2 0 4 0 6 7"), ("x-x-x-x-x-x-x-x-", "0 7 0 7 0 4 3 2"), ("x-x-x-x-x-xxxxx-", "0 0 0 4 0 7 6 5 4 2")],
    "half":   [("X-------x---x-x-", "0 6 5 4"), ("X-----x-x---x---", "0 2 4 7")],
    "heavy":  [("X-----------x-x-", "0 a b"), ("X-------x-x-x-x-", "0 7 6 5 4")],
    "quiet":  [("x---x-x-x-------", "7 9 8 7"), ("x-----x-x-x-x---", "7 6 4 2 0"), ("x---x---x-x-x-x-", "4 5 7 8 9 7"), ("x-------x-----x-", "7 4 6")],
    "outro":  [("X-------x---x---", "0 4 2"), ("X---------------", "0")],
}
BCAT = {"A1": "light", "A4": "light", "A2": "verse", "A3": "verse", "A5": "verse", "サビ1": "chorus", "サビ1b": "chorus", "サビ2": "chorus",
        "サビ3": "chorus", "サビ3b": "chorus", "B1": "half", "B2": "half", "D1": "heavy", "D2": "heavy", "静か1": "quiet", "静か2": "quiet", "終わり": "outro"}

def bass(b, pat):
    n, i, Lsc, _ = S.scene_of(b)
    L, z = ladder(b, 28); r = L[z]
    if n == "前奏" or (n not in BCAT and b not in GR):                                          # 前奏: エンジンのアイドリングに根音で合わせる
        BASS.bar(b, grid_notes(pat, lambda k: r)); return
    if n not in BCAT:                                                                          # リフの場面: ギターと同じ動き（1オクターブ下）
        BASS.bar(b, riff_notes(GR[b], lambda c: tone(L, z, c, r))); return
    g, sh = BMEL[BCAT[n]][i % len(BMEL[BCAT[n]])]; ds = sh.split(); pos = [k for k, c in enumerate(g) if c in "xX"]; assert len(ds) == len(pos), (g, sh)
    ps = [tone(L, z, d, r) if not d.isdigit() or int(d) < 10 else r for d in ds]
    nb = b + 1 if b + 1 < S.nb else None
    if nb is not None and root(S.chords[nb]) != root(S.chords[b]) and pos[-1] >= 12 and BCAT[n] not in ("quiet",):   # 次の和音へ半音でつなぐ
        nr = low_root(S.chords[nb], 28); ps[-1] = nr - 1 if abs(nr - 1 - ps[-2 if len(ps) > 1 else -1]) <= abs(nr + 2 - ps[-1]) else nr + 2
    BASS.bar(b, _gn(g, ps))

def _gn(g, ps):
    out = []; k = 0; i = 0
    while i < 16:
        L_ = 1
        if g[i] in "xX":
            while i + L_ < 16 and g[i + L_] == "-": L_ += 1
            out.append(f"{N(ps[k])}:{L_ * 0.25:g}" + ("!" if g[i] == "X" else "")); k += 1
        else:
            while i + L_ < 16 and g[i + L_] not in "xX": L_ += 1
            out.append(f"R:{L_ * 0.25:g}")
        i += L_
    return " ".join(out)


def _ch(tracks, b, pat, center, n):
    v = sorted(voice(S.chords[b], center, n))
    for j in range(n):
        tracks[j].bar(b, grid_notes(pat, lambda i, j=j: v[j]))


def keys(b, pat="x-------x-------", center=72):
    """キーボード: クリア（高い和音）と重低音（同じ和音の根音と5度を2オクターブ下＋低い正弦波）を重ねる"""
    _ch(KC, b, pat, center, 4)
    r = low_root(S.chords[b], 36); KH[0].bar(b, grid_notes(pat, lambda i: r)); KH[1].bar(b, grid_notes(pat, lambda i: r + 7))
    SUB.bar(b, grid_notes(pat, lambda i: r))


def saw(b, pat="x..x..x...x..x..", center=70): _ch(SAW, b, pat, center, 4)
def swell(b): _ch(SWL, b, "x---------------", 68, 3)
def pad(b, center=66): _ch(PAD, b, "x---------------", center, 3)


def arp(b, k=0):
    t = sorted(voice(S.chords[b], 76, 4)); u = t + [t[0] + 12, t[1] + 12]
    o = ([0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3], [0, 2, 1, 3, 2, 4, 3, 5, 4, 3, 2, 1, -1, -1, -1, -1])[k % 2]
    ARP.bar(b, " ".join("R:0.25" if x < 0 else f"{N(u[x])}:0.25" for x in o))


def solo(b, k):
    """キーボード（右手）とシンセのソロが1小節ずつかけ合う。和音の音を 16分で上下（重ね: シンセのほうにプラックも）"""
    t = sorted(voice(S.chords[b], 76, 4)); seq = t + [x + 12 for x in t]
    shapes = ([0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 2, 3, 4, 5], [7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, -1, 4, -1, 7], [0, 2, 4, 6, 7, 5, 3, 1, 0, -1, 2, -1, 4, -1, 6, 7])[k % 3]
    line = " ".join("R:0.25" if x < 0 else f"{N(seq[x])}:0.25" for x in shapes)
    (KS if k % 2 == 0 else SL).bar(b, line)
    if k % 2 == 1: ARP.bar(b, line)


# ---- ドラム: 学んだフレーズ集（GMD＝実際のドラマーの演奏 2,628個と自作の型。docs/sound/drum-phrase-library.md）から場面ごとに選ぶ ----
#   リフの場面は、キックだけギターのリフに合わせる（プログレのユニゾン）。スネアのゴースト・ハイハットの強弱・ライド・タム・フィルは演奏のまま
from loud25_drums import Library
LIB = Library(seed=2161)
NO = "." * 16
TOMP = {"1": "C4", "2": "A3", "3": "F3", "4": "D3"}; CYMP = {"c": "C2", "g": "G2", "s": "A2", "n": "B2"}; RIDEP = {"r": "D2", "u": "F2"}
DP = {
    "走り出し": dict(kind="chorus", energy=(0.65, 0.95), styles=["metal", "loudrock", "rock", "metalcore"]),
    "サビ1": dict(kind="chorus", energy=(0.65, 0.95), styles=["rock", "loudrock", "funk"]),
    "にせ1": dict(kind="pre", energy=(0.6, 0.95), styles=["metal", "metalcore", "loudrock"]),
    "ソロ": dict(kind="solo", energy=(0.55, 0.9), styles=["funk", "rock", "afrobeat", "latin"], need_toms=True),
    "A1": dict(kind="verse", energy=(0.25, 0.5), styles=["funk", "soul", "hiphop", "rock"]),
    "A": dict(kind="verse", energy=(0.4, 0.68), styles=["funk", "rock", "soul", "hiphop"]),
    "フック": dict(kind="inter", energy=(0.6, 0.9), styles=["rock", "funk", "loudrock"], need_toms=True),
    "サビ2": dict(kind="chorus", energy=(0.6, 0.9), styles=["rock", "funk", "latin"], need_ride=True),
    "B": dict(kind="bridge", energy=(0.35, 0.7), need_ride=True),
    "早口": dict(kind="verse", energy=(0.8, 1.0), styles=["metal", "metalcore", "punk"]),
    "ドロップ": dict(kind="break", energy=(0.85, 1.0), styles=["metalcore", "metal", "loudrock"]),
    "D": dict(kind="break", energy=(0.6, 1.0), feel="half"),
    "サビ3": dict(kind="chorus", energy=(0.8, 1.0), styles=["metal", "loudrock", "metalcore", "rock"]),
    "終わり": dict(kind="outro", energy=(0.3, 0.6), need_ride=True),
}
UNI = ("走り出し", "ソロ", "フック", "早口", "ドロップ", "にせ")
def _dp(n):
    for k in (n, n.rstrip("0123456789b"), n[0] if n[0] in "AB" else None, "サビ3" if n.startswith("サビ3") else None, "サビ1" if n.startswith("サビ1") else None, "D" if n[0] == "D" and n[1:].isdigit() else None):
        if k and k in DP: return k, DP[k]
    return None, None
def _bpm(b): return 160 if b >= B3_ else 140 if b >= B2_ else 120
PRE = {}
_done = set()
for _b in range(S.nb):
    _n, _i, _L, _ = S.scene_of(_b)
    if _n in _done: continue
    _done.add(_n); _k, _c = _dp(_n)
    if not _c: continue
    _c = dict(_c); _kind = _c.pop("kind")
    for _j, _bar in enumerate(LIB.fit(_L, kind=_kind, bpm=_bpm(_b), **_c)): PRE[_b + _j] = _bar
USED_IDS = sorted({v["_id"] for v in PRE.values()})

def _lane(s, table, ring):
    out, t = [], 0
    hits = [k for k, c in enumerate(s) if c.lower() in table]
    if not hits: return None
    if hits[0] > 0: out.append(f"R:{hits[0] * 0.25:g}")
    for j, k in enumerate(hits):
        e = hits[j + 1] if j + 1 < len(hits) else 16
        L_ = (e - k) if ring else min(e - k, 2)
        out.append(f"{table[s[k].lower()]}:{L_ * 0.25:g}" + ("!" if s[k].isupper() else ""))
        if not ring and e - k > L_: out.append(f"R:{(e - k - L_) * 0.25:g}")
    return " ".join(out)

TOMQ = {"1": "C4", "2": "A3", "3": "F3", "4": "D3", "a": "C4", "b": "A3", "c": "F3", "d": "D3"}     # 大文字の A〜D は強く
CR = set()                                                                                     # 場面の頭などで crash() を足した小節
_crash0 = crash
def crash(D_, b, which="C2", L=4): CR.add(b); _crash0(D_, b, which, L)

# ---- テクニカルに: 4小節ごとのフィル（リニア・GMD の実演のフィル）、チャイナ、スプラッシュ、ツーバスの連打 ----
import random as _rnd
TR = _rnd.Random(2913)
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "S.SK1.4N", "K1K2K4SS", "SKS1K2KN", "1S2S4KKN", "SK2K4K4N"]   # S スネア・K キック・1〜4 タム・N チャイナ（キックと一緒）
LIN4 = ["SK1K", "1K4K", "SS4N", "K2K4", "S1S4"]
def put_lin(bar, seq):
    st = 16 - len(seq); L = {k: list(bar[k]) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": L[k][p] = "."
        if ch == "S": L["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": L["k"][p] = "x"
        elif ch == "N": L["c"][p] = "N"; L["k"][p] = "X"
        elif ch.isdigit(): L["t"][p] = "ABCD"[int(ch) - 1] if j == 0 or seq[j - 1] in ".SK" and j % 4 == 0 else ch
    for k in "kshtc": bar[k] = "".join(L[k])
    bar["_fill"] = True
def _set(bar, k, p, v):
    x = list(bar[k]); x[p] = v; bar[k] = "".join(x)

for b, bar in sorted(PRE.items()):
    n, i, L, _ = S.scene_of(b); last = i == L - 1; has_fill = any(c != "." for c in bar["t"])
    if not last and i % 4 == 3 and not has_fill:
        if n[0] == "A": put_lin(bar, TR.choice(LIN4))                                         # 歌の場面は短く（最後の1拍）
        elif (i // 4) % 2 == 1:
            g = LIB.gmd_fill_bar(bpm=_bpm(b), energy=(0.5, 1.0))
            if g: bar.update({k: g[k] for k in "kshtc"}); bar["_fill"] = True; bar["_fid"] = g["_id"]
        else: put_lin(bar, TR.choice(LIN8))
    if bar.get("_fill"): continue
    if (n[0] in "AB" or n.startswith(("サビ1", "サビ2", "フック", "ソロ"))) and i % 4 == 1 and bar["c"][14] == ".":
        _set(bar, "c", 14, "s"); _set(bar, "h", 14, ".")                                       # スプラッシュ: 4拍目の裏
    if n[0] == "A" and i % 4 == 2 and bar["c"][6] == ".": _set(bar, "c", 6, "s")               # 2拍目の裏にも、ときどき
    if n in ("D1", "D2") and i % 2 == 1: bar["h"] = NO; bar["c"] = "N...n...N...n..."           # Dメロ: ハーフの上でチャイナを4分で
    if n.startswith(("早口", "ドロップ")):
        if i % 2 == 1: bar["k"] = bar["k"][:12] + "xxxx"                                      # ツーバスの連打
        else:
            for q in (4, 12): _set(bar, "c", q, "N"); _set(bar, "h", q, ".")                    # 2・4拍にチャイナ
    if n.startswith("サビ3") and i % 2 == 1: _set(bar, "c", 14, "N"); _set(bar, "h", 14, ".")
FILL_IDS = sorted({v["_fid"] for v in PRE.values() if "_fid" in v})

def write_bar(b, bar):
    D.set(b, bar["k"], bar["s"], bar["h"])
    c = bar["c"]
    if b in CR and c[0] == ".": c = "C" + c[1:]
    tm = _lane(bar["t"], TOMQ, False); cy = _lane(c, CYMP, True); rd = _lane(c, RIDEP, True)
    if tm: D.tom(b, tm)
    if cy: D.cym(b, cy)
    if rd: D.R.bar(b, rd)

def drums(b, i, kick="332", sn="back", hat=None, ride=False, fill_at=8):
    bar = PRE.get(b)
    if bar is not None: write_bar(b, bar)

def drums_unison():
    """伴奏を書いたあと: リフの場面のキックを、ギターのリフと同じ所にする（フィルの小節と場面の最後はフレーズのまま）。1小節おきに、リフの強い所へチャイナ"""
    for b, bar in PRE.items():
        n, i, L, _ = S.scene_of(b)
        if not (n.startswith(UNI) and b in GR) or i == L - 1 or bar.get("_fill") or any(c != "." for c in bar["t"]): continue
        kk = riff_notes(GR[b], lambda c: 60, kick=True)[1]; bar["k"] = kk
        if i % 2 == 1 and not n.startswith(("早口", "ドロップ")):
            for q in range(8, 16):
                if kk[q] == "X": _set(bar, "c", q, "N"); _set(bar, "h", q, ".")
        write_bar(b, bar)


# ================= 歌（1＝B3。テトの歌いやすい A3〜E5）=================
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)
BAD = []


def sing(name, rows, start=0):
    """rows: [(16マスの型, 度数, 歌詞)]。型の x の数 = 度数の数 = 歌詞の拍（モーラ）の数"""
    bars = S.sc(name)[start:start + len(rows)]; assert len(bars) == len(rows), (name, len(rows), len(bars))
    ml, segs = [], []
    for (g, ds, ly) in rows:
        if g == "R":
            ml.append("R:4"); continue
        dl = ds.split(); nx = g.count("x")
        if nx != len(dl) or (ly and nx != mora(ly)): BAD.append((name, g, ds, ly, nx, len(dl), mora(ly)))
        out = []; i = 0; k = 0
        while i < 16:
            L = 1
            if g[i] == "x":
                while i + L < 16 and g[i + L] == "-": L += 1
                out.append(f"{dl[k]}:{L * 0.25:g}"); k += 1; i += L
            else:
                while i + L < 16 and g[i + L] not in "x": L += 1
                out.append(f"R:{L * 0.25:g}"); i += L
        ml.append(KA.mel(" ".join(out), oct=3)); segs.append(ly)
    for b, m in zip(bars, ml):
        if m != "R:4": V.bar(b, m)
    LY.flow(bars, ml, "/".join(s_ for s_ in segs if s_), name)


R_ = ("R", "", "")
# 走り出し（休みから入って最後をのばす）
sing("走り出し", [("...x-x--x-x-x-x-", "1 3 5 4 3 1", "よあけまえの"), ("x-------x-------", "3 1", "そら"), ("...x-x--x-x-x-x-", "3 5 6 5 5 3", "きーをまわす"), ("x-------x-------", "5 3", "いま"),
                  ("...x-x--x-x-x-x-", "4 5 6 5 4 2", "つめたいかぜ"), ("x-------x-------", "4 6", "ほほ"), ("...x-x--x-x-x-x-", "5 1' 2' 1' 5 4", "はしりだすよ"), ("x-------x-------", "5 4", "ほら")])
# サビ①（5小節の句: 5＋5＋6）
C1 = [("x-x-x-x-x-x-x---", "5 5 6 1' 2' 1' 7", "くうきをきり"), ("x-x---..........", "1' 7", "いて"), ("...x-x--x-x-x---", "5 7 2' 7 5", "かぜのかべ"), ("x-x--x-x--------", "1' 2' 3' 1'", "をこえて"), ("x-------x-------", "2' 4'", "ゆく"),
      ("x-x-x-x-x-x-x---", "5 5 6 1' 2' 1' 7", "とまらないこど"), ("x-x---..........", "1' 7", "うが"), ("...x-x--x-x-x---", "1' 2' 3' 2' 1'", "あさをよぶ"), ("x-x--x-x--------", "7 1' 2' 1'", "ひかりへ"), ("x-------x-------", "1' 2'", "とぶ"),
      ("x-x-x-x-x-x-x---", "5 7 2' 2' 1' 7 5", "どこまでもゆけ"), ("x-x-x-x-x---....", "1' 3' 2' 1' 1'", "るきがした"), ("...x-x--x-x-x-x-", "4' 3' 2' 1' 7 5", "あさひのなか"), ("x-x-x-----------", "7 1' 2'", "まっすぐ"),
      ("x-------x-------", "1' 7", "いく"), ("x---------------", "1'", "よ")]
C1[0] = ("x-x-x-x-x-x-x---", "5 5 6 1' 2' 1' 7", "くうきをきりさ")
sing("サビ1", C1)
sing("静か1", [R_, R_, R_, R_, ("x-xx-x-x--------", "3 3 3 3 1'", "へっどらいと"), ("x-------........", "3", "が"), ("x-xx-x-x--------", "5 5 5 5 3'", "やみをさく"), R_,
               ("x-xx-x-x--------", "3 3 3 3 1'", "ひとりきり"), ("x-------........", "3", "の"), ("x-xx-x-x--------", "5 5 5 5 3'", "あさのみち"), R_])
sing("A1", [(".......x-x--x-x-", "1 3 5 4", "めーたー"), ("x--x-x----......", "3 5 3", "のはり"), (".......x-x--x-x-", "4 5 6 5", "あがってく"), ("x--x-x----......", "4 5 1'", "そらへ"),
            (".......x-x--x-x-", "1 3 5 1'", "うしろへ"), ("x--x-x-x--......", "7 5 3 5", "ながれる"), (".......x-x--x-x-", "4 5 6 1'", "まちのひ"), ("x--x-x-x--......", "1' 2' 1' 5", "かりたち")])
sing("サビ2", [("............x--x", "5 1'", "おい"), ("x--x--x-x---x---", "2' 1' 7 1' 5", "かぜがふく"), ("............x--x", "5 7", "ぼく"), ("x--x--x-x---x---", "1' 7 5 3' 2'", "のせなかを"),
               ("............x--x", "6 1'", "ふり"), ("x--x--x-x---x---", "2' 1' 6 1' 6", "むかないで"), ("............x--x", "1' 2'", "いこ"), ("x---------------", "1'", "う")])
sing("B1", [("...x-x--x-x-----", "4 5 6 1'", "ひこうき"), ("x---------------", "7", "の"), ("...x-x--x-x-x---", "4 3 4 5 4", "おとがする"), ("x---------------", "2", "よ")])
PA = [(".......x-x--x-x-", "1 3 5 4"), ("x--x-x----......", "3 5 3")]; PB = [(".......x-x--x-x-", "4 5 6 5"), ("x--x-x----......", "4 5 1'")]
def pairs(lines, shapes):
    rows = []
    for k, ly in enumerate(lines):
        a, b_ = shapes[k % len(shapes)]
        rows += [(a[0], a[1], ly[:4] if mora(ly[:4]) == 4 else None), (b_[0], b_[1], None)]
    return rows


def pairs2(lines, shapes):
    """2小節の句: 1小節め4音・2小節め3音（歌詞は7拍）"""
    rows = []
    for k, ly in enumerate(lines):
        (g1, d1), (g2, d2) = shapes[k % len(shapes)]
        rows += [(g1, d1, ly), (g2, d2, "")]
    return rows


def sing_pairs(name, lines, shapes):
    bars = S.sc(name); ml, segs = [], []
    for k, ly in enumerate(lines):
        (g1, d1), (g2, d2) = shapes[k % len(shapes)]
        n1 = g1.count("x"); n2 = g2.count("x")
        if mora(ly) != n1 + n2: BAD.append((name, ly, mora(ly), n1 + n2))
        for g, ds in ((g1, d1), (g2, d2)):
            dl = ds.split(); out = []; i = 0; j = 0
            while i < 16:
                L = 1
                if g[i] == "x":
                    while i + L < 16 and g[i + L] == "-": L += 1
                    out.append(f"{dl[j]}:{L * 0.25:g}"); j += 1; i += L
                else:
                    while i + L < 16 and g[i + L] != "x": L += 1
                    out.append(f"R:{L * 0.25:g}"); i += L
            ml.append(KA.mel(" ".join(out), oct=3))
        segs.append(ly)
    bars = bars[:len(ml)]
    for b, m in zip(bars, ml): V.bar(b, m)
    LY.flow(bars, ml, "/".join(segs), name)


sing_pairs("A2", ["ならんではしる", "しろいつばさと", "えんじんのうた", "かさなるおとが", "とどかないまま", "あくせるをふむ"], [(PA[0][:2], PA[1][:2]), (PB[0][:2], PB[1][:2])])
sing("早口1", [("x-x-x-x-x-x-x-x-", "3' 2' 1' 7 6 5 4 3", "かぜがいろをかえ"), ("x-x-x-x-x-x-x-x-", "2' 1' 7 6 5 4 3 1", "てくもがわれてく"), ("x-x-x-x-x-x-x-x-", "3' 2' 1' 7 5 3 5 7", "さあいまだぜんぶ"),
               ("x-x-x-x-x-x-x-x-", "1' 7 5 3 2 3 5 7", "おいこしてみせる"), ("x-------x-------", "1' 7", "ほら"), ("x---x-----------", "1' 2'", "いま")])
sing("A3", [("x-xx-x-x--------", "3 3 3 3 1'", "まだとおい"), ("x-------........", "7", "よ"), ("x-xx-x-x--------", "4 4 4 4 2'", "あとすこし"), ("x-------........", "1'", "で")])
sing("A4", [("...x--x-x-------", "1 3 5", "そらの"), ("x---------------", "7", "み"), ("x---------------", "6", "ち"), R_, ("...x--x-x-------", "3 5 1'", "あけて"), ("x---------------", "7", "ゆ"), ("x---------------", "1'", "く"), R_])
sing("サビ1b", C1)
DM = [(("............x--x", "4 5"), ("x--x---x--x-----", "7 5 7 2'")), (("............x--x", "5 7"), ("x--x---x--x-----", "1' 7 5 4")),
      (("............x--x", "4 5"), ("x--x---x--x-----", "7 2' 1' 7")), (("............x--x", "5 7"), ("x--x--x---------", "1' 2' 1'"))]
sing_pairs("D1", ["こわくはない", "ほんとうはね", "ふるえていた", "でもいくよ"], DM)
sing_pairs("D2", ["ぜんそくりょく", "そらがせまる", "ならんでいた", "まいあがる", "おいつけない", "それでもいい"], DM[:3] + [DM[3]] + DM[:2])
PA6 = [((".......x-x--x-x-", "3 1' 7 5"), ("x--x-x----......", "3 5 3")), ((".......x-x--x-x-", "4 2' 1' 7"), ("x--x-x----......", "4 5 1'"))]
sing_pairs("A5", ["かぜをつきぬけ", "すべてをおいて", "かがやくそらへ", "いきをとめたら", "おとがきえてく", "ふたつのかげが", "ひとつにとける", "このしゅんかんに"], PA6)
BS = [((".......x-x--x-x-", "4 5 6 5"), ("x--x-x----......", "4 5 1'")), ((".......x-x--x-x-", "4 5 4 3"), ("x--x-x----......", "2 1 2"))]
sing_pairs("B2", ["そらがひらける", "いまだとびこめ", "かぜになるんだ", "ぼくもつばさも"], BS)
C3 = [("x-x-x-------....", "5 1' 3'", "きりさ"), ("x---------------", "2'", "い"), ("x---------------", "3'", "て"), R_, ("x-x-x-------....", "5 1' 4'", "そらの"), ("x---------------", "2'", "は"), ("x---------------", "1'", "て"), R_]
sing("サビ3", C3)
sing("早口2", [("x-x-xx-.........", "3' 2' 1' 7", "まだまだ"), ("x-x-xx-.........", "1' 7 5 3", "とべるよ"), ("x-x-xx-.........", "1' 7 6 5", "いまなら"), ("x-x-xx-.........", "1' 2' 1' 5", "とどくよ")])
sing("サビ3b", [(g, d, l) for (g, d, l) in [("x-x-x-------....", "5 1' 3'", "かぜに"), ("x---------------", "2'", "な"), ("x---------------", "3'", "る"), R_, ("x-x-x-------....", "5 1' 4'", "きみと"), ("x---------------", "2'", "な"), ("x---------------", "1'", "ら"), R_,
                                              ("x-xx-x-x--------", "3 1' 2' 3' 4'", "どこまでも"), R_]])
sing("静か2", [("...x--x-x-------", "3 5 7", "あさひ"), ("x---------------", "3", "が"), ("...x-x--x-x-----", "5 3 1 3", "さしこむ"), R_, ("...x-x--x-x-----", "3 2 1 7,", "えんじん"), ("x---------------", "3", "を")])
sing("終わり", [(".......x-x--x-x-", "1 3 5 4", "とめてみ"), ("x--x-x----......", "3 5 3", "あげる"), (".......x-x--x-x-", "4 5 6 5", "ひこうき"), ("x--x-x----......", "4 5 1'", "ぐもが"),
                ("x-x--x-x--------", "1' 7 5 3", "のびてく"), ("x---------------", "1", "よ")])
assert not BAD, BAD


# ================= 伴奏 =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "前奏":                                                       # キーを回す → エンジンがかかる → アイドリングにベースが合わせる → 回転を上げる → リフ
        if i == 0: veh(b, "engine", 1, 3); fxh(b, 0, "kira", 1)
        if i in (1, 3): veh(b, "engine", 0, 4)
        if i >= 2: bass(b, "x...x...x...x..." if i < 5 else "x.x.x.x.x.x.x.x.")
        if i >= 3: pad(b, 64)
        if i == 5: keys(b, "x---------------")
        if i == 6: veh(b, "accel", 0, 4); layer_up(b); D.set(b, NO, "....x...x...xxxx", NO)
        if i == 7: guitar(b, "stab"); D.set(b, "X.......X.......", "........X.X.XXXX", NO); fxh(b, 2, "rev", 2)
    elif n == "走り出し":                                                # 走り出す: 332 のリフとプログレのドラム、キーボードはクリアと重低音
        drums(b, i, "332", "back"); guitar(b, "332"); bass(b, "X-.x-.X-.x-.X-x-"); keys(b, "x-------x-------", 72)
        if i == 0: layer_hit(b); crash(D, b, "C2", 4)
        if last: layer_up(b)
    elif n in ("サビ1", "サビ1b"):                                        # サビ①: 全員。スーパーソウとふくらむ和音を重ねる
        drums(b, i, "drive", "back", hat="x.x.x.x.x.x.x.x."); guitar(b, "long" if i % 2 == 0 else "stab"); bass(b, "x-x-x-x-x-x-x-x-"); keys(b, "x---x---x---x---", 74)
        saw(b, "x..x..x...x..x.." if i % 2 == 0 else "x.......x.......")
        if i % 4 == 0: swell(b); crash(D, b, "C2", 4)
        if i % 2 == 1: arp(b, i)
        if i == 0: layer_hit(b, big=n == "サビ1b")
        if last: fxh(b, 2, "rev", 2); fxh(b, 3, "glitch", 0.5)
    elif n.startswith("にせ"):                                            # にせの立ち上げ: 上がっていって、静かへ落とす
        if i < L - 2: drums(b, i, "dbl", "back", hat=NO); guitar(b, "chug", clear=False); bass(b, "x.x.x.x.x.x.x.x."); saw(b, "x.x.x.x.x.x.x.x.")
        else: pad(b, 64); fxh(b, 0, "wind", 4)
        if i == 0: layer_up(b)
        if i == L - 2: fxh(b, 0, "down", 4); fxh(b, 0, "glitch", 0.5)
    elif n in ("静か1", "静か2"):                                         # 静か: キーボード（クリア＋重低音）とパッドだけ。ギターなし
        keys(b, "x---------------", 72); pad(b, 66); bass(b, "")                     # ベースが高めの音でメロディを弾く
        if i % 4 == 0: fxh(b, 0, "kira", 1)
        if n == "静か2" and last: veh(b, "engine", 0, 4)
        if last and n == "静か1": layer_up(b)
    elif n.startswith("ソロ"):                                            # キーボードとシンセのソロのかけ合い、5つずつのかたまりのドラム
        drums(b, i); guitar(b, ("7", "7", "5", "332")[i % 4]); bass(b, "X-x-.X-x-.X-x-.x"); solo(b, i); pad(b, 64)
        if i == 0: layer_hit(b); crash(D, b, "C2", 4)
        if last: layer_up(b)
        if n == "ソロ2" and last:                                         # 第1部 → 第2部: ギアを上げる（後半2拍止めて加速の音）
            D.set(b, D.K[b][:8] + "." * 8, D.S[b][:8] + "." * 8, NO); veh(b, "accel", 2, 2)
    elif n in ("A1", "A2", "A3", "A4", "A5"):                             # A: 歌の場面。リフは低く、間をあける
        drums(b, i, "light" if n in ("A1", "A4") else "332", "ghost", hat="X.x.X.x.X.x.X.x." if n != "A5" else "x.x.x.x.x.x.x.x.")
        guitar(b, "stab" if n in ("A1", "A4") else "332", clear=False); bass(b, "X-------..x-----" if n in ("A1", "A4") else "X-.x-.X-.x-.X-x-"); keys(b, "x-------x-------", 72)
        if n == "A2" and i % 4 == 0: veh(b, "pass", 0, 4)                 # 滑走路の横: ジェット機と並ぶ（通りすぎる音）
        if last: layer_up(b) if n != "A3" else fxh(b, 2, "rev", 2)
    elif n in ("B1", "B2"):
        drums(b, i, "half", "half", hat=NO, ride=True); keys(b, "x---x---x---x---", 72); pad(b, 66); bass(b, "x-------x-------")
        if i == 0: layer_hit(b); crash(D, b, "C2", 4)
        if n == "B1" and i == 0: veh(b, "jet", 0, 4)                      # 第2部のはじめ: ジェット機の音
        if last: layer_up(b)
    elif n in ("早口1", "早口2"):                                         # 早口: ギャロップのリフとダブルバス
        drums(b, i, "dbl", "back", hat="x.x.x.x.x.x.x.x."); guitar(b, "gal"); bass(b, "X.xxX.xxX.xxX.xx"); saw(b, "x...x...x...x...")
        if last: fxh(b, 2, "rev", 2)
    elif n.startswith("フック"):                                          # フック（歌なし）: シンセのソロとスーパーソウの重ね
        drums(b, i, "332", "back", ride=i % 2 == 0); guitar(b, "332"); bass(b, "X-.x-.X-.x-.X-x-"); saw(b); solo(b, i + 1); keys(b, "x-------x-------", 74)
        if i == 0: layer_hit(b); crash(D, b, "C2", 4)
        if last: layer_up(b)
        if n == "フック3" and last:                                       # 第2部 → 第3部: もう一段ギアを上げる
            D.set(b, D.K[b][:8] + "." * 8, D.S[b][:8] + "." * 8, NO); veh(b, "accel", 2, 2)
    elif n.startswith("ドロップ"):                                        # ドロップ: いちばんの山。ダブルバス、全部を重ねる、ジェット
        drums(b, i, "dbl", "back", hat="x.x.x.x.x.x.x.x."); guitar(b, "gal" if i % 2 else "5"); bass(b, "X.xxX.xxX.xxX.xx"); saw(b, "xxx.xxx.xx.xxx.x"); swell(b) if i % 2 == 0 else None; arp(b, i); pad(b, 66)
        if i == 0: layer_hit(b, big=True); veh(b, "jet", 0, 4); crash(D, b, "C2", 4)
        if i == 3: crash(D, b, "C2", 4)
        if last: fxh(b, 0, "down", 4)
    elif n in ("D1", "D2"):                                               # Dメロ: ハーフの重いリフ、キーボードの重低音を前に
        drums(b, i, "half", "half", hat="X...X...X...X..."); guitar(b, "long"); bass(b, "X---------------"); keys(b, "x---x---x---x---", 70); pad(b, 64)
        if i == 0: layer_hit(b); crash(D, b, "C2", 4)
        if last: layer_up(b)
    elif n in ("サビ2",):                                                 # サビ②（別の和音・1拍早く食う）: ライドで刻む
        drums(b, i, "drive", "back", ride=True); guitar(b, "stab"); bass(b, "x-x-x-x-x-x-x-x-"); keys(b, "x-x-x-x-x-x-x-x-", 74); saw(b, "x.......x.......")
        if i == 0: layer_hit(b); crash(D, b, "C2", 4)
        if i % 2 == 1: arp(b, i)
        if last: fxh(b, 2, "rev", 2)
    elif n in ("サビ3", "サビ3b"):                                        # サビ③（高く長くのばす）: いちばん大きい。ダブルバスとふくらむ和音
        drums(b, i, "dbl", "back", hat="x.x.x.x.x.x.x.x."); guitar(b, "long"); bass(b, "x.x.x.x.x.x.x.x."); keys(b, "x---x---x---x---", 76); saw(b, "x..x..x...x..x.."); swell(b); pad(b, 68)
        if i % 4 == 0: crash(D, b, "C2", 4)
        if i == 0: layer_hit(b, big=True); veh(b, "jet", 0, 4)
        if last: fxh(b, 2, "rev", 2)
    elif n == "終わり":                                                   # テンポを落として終わる: 最後はバイクのエンジンが止まる
        if i < 4: drums(b, i, "half", "half", hat=NO, ride=True); guitar(b, "long"); bass(b, "X---------------"); keys(b, "x---------------", 72); pad(b, 66)
        elif i == 4: keys(b, "x---------------", 72); pad(b, 66); veh(b, "engine", 0, 2)
        else: keys(b, "x---------------", 72)

drums_unison()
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
S.desc = ("仮: 重音テトのカワイイ・フューチャーベース × プログレメタル（ロ短調・テンポ 120 → 140 → 160・約7分30秒）。夜明けのバイク、滑走路のジェット機と並んで走り、離陸の瞬間に空気を切る。"
          "サビは3種類、Dメロあり。バイクとジェットの録音（ジェットは Jet Engine Takeoff by dklon, CC-BY 3.0）。自作")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import *
path = sys.argv[1]
final_gain(path, {"前奏": 2.2, "静か": 1.4, "終わり": 1.2})                                       # v2: 前奏が他より7dBほど小さかったので上げる（エンジンがかかるところの小ささは残す）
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
js = load(path); drum_center(js); js["guitarWobble"] = False; js["human"] = 0.4
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85                         # 人間「バスドラ85にしよう」（UG12 で言われた好み）
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
