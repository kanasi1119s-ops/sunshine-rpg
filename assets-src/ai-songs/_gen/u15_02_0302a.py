# U15-02「0302前半（仮）」— 2026-12-06 人間「全部曲にしてみて」「聴けるように旋律を整えてアレンジも入れて」「他のも進めようか」
# 0417 で学んだこと: ジャンルと楽器は元のまま（「原曲のジャンルと違いすぎる・楽器も変えすぎ」）、旋律は元の形を土台に作り直す。
# 元: 打ち込み（耳コピ）10/11 3:02 前半。100 BPM・変ホ長調・70小節。主役のシンセ（modernLead）・クリーンギター（amp crystal・コーラスなし）・ベース・生ドラム。
# 物語: 夜中の3時、眠れずに考えていたことを、朝までにひとつの言葉にする。
# 旋律（元の形を土台に、1オクターブ上で作り直した）:
#   A  … 元5〜14の「F-G-A♭-F」「E♭-F-G-E♭」と休み。後半で B♭5 まで広げ、D♭maj7 で一度だけ色を変える
#   B  … 元15〜21の「B♭-E♭-B♭-F-G-E♭」の4度で跳ねる線。後半は1オクターブ上へ
#   サビ… 元27〜30の「E♭-G-E♭-C-E♭-D-E♭」を頭に、B♭5・C6 まで。7小節めは D♭maj7。終わりは元68〜69の形
#   落ち… 元49〜56の「B♭-G-C」の低い線
# 形: 前奏（ギターの分散和音だけ → ベースとドラム）→ A1 → B1 → サビ1 → 間奏 → A2 → B2 → サビ2 → 落ち（ギターだけ）→ 登る → サビ3 → 終わり（分散和音に戻ってフェードアウト）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"   # 2026-12-06 人間「前半にテトの歌入れたい」（キュートの声・奥行き版がもと）

S = Song("99", "u15-0302a", "眠れない辞書（仮）", "Sleepless Dictionary", 100, 4, "Eb", "major", "歌もののポップロック（インスト・人間の打ち込みの形から作り直し）")
# 2026-12-06 人間「前半すごく良いね。あと空間系の音入れて、奥行感じるバージョンも欲しいな」→ SPACE=1 で「奥行き版」を書き出す
SPACE = _os.environ.get("SPACE") == "1"
INTRO = _os.environ.get("INTRO") == "1"
LEADON = _os.environ.get("LEADON") == "1"  # 2026-12-06 人間「前奏盛り上げた版の歌にシンセのリードを被せた版も作ろう」→ 歌う所でも主役のシンセを鳴らす    # 2026-12-06 人間「前奏もう少しだけ盛り上げた版も欲しいな」
S.kit = "naked"; S.flags = "--bass finger " + S.flags + (" --space hall --space-wet 0.2" if SPACE else " --space room --space-wet 0.1")
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.4

INTRO = ["Bb", "Ebmaj9", "Bbsus4", "Gm7"] * 2
VA = ["Ebmaj9", "Fm9", "Fm9", "Cm9", "Bbsus4", "Ebmaj9", "Fm9", "Bb7sus4", "Gm7", "Cm9", "Abmaj9", "Bb7sus4", "Ebmaj9", "Fm9", "Dbmaj7", "Bb7sus4"]
VB = ["Cm9", "Abmaj9", "Bb7sus4", "Gm7", "Cm9", "Abmaj9", "Fm9", "Bb7sus4"]
CHO = ["Ebmaj9", "Abmaj9", "Bb7sus4", "Abmaj9", "Cm9", "Abmaj9", "Dbmaj7", "Bb7sus4", "Abmaj9", "Bb7sus4", "Cm9", "Ebmaj9"]
CH = {"前奏": INTRO, "A1": VA, "B1": VB, "サビ1": CHO, "間奏": ["Ebmaj9", "Fm9", "Abmaj9", "Bb7sus4"], "A2": VA[:4] + VA[12:], "B2": VB, "サビ2": CHO,
      "落ち": ["Ebmaj9", "Bb7sus4", "Ebmaj9", "Bb7sus4", "Ebmaj9", "Abmaj9", "Ebmaj9", "Fm9"], "登る": VB[4:], "サビ3": CHO,
      "終わり": ["Ebmaj9", "Fm9", "Cm9", "Bbsus4", "Abmaj9", "Bb7sus4", "Ebmaj9", "Ebmaj9"]}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "落ち": "bridge", "登る": "build", "サビ3": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {3, 5, 7, 8, 10, 0, 2, 1}

# ================= 旋律 =================
M_A = ["F5:0.25 G5:0.75 Ab5:0.75! F5:0.75 R:1.5",                  # 元5: F-G-A♭-F
       "R:0.25 Eb5:0.75 F5:1.25 G5:0.5 Eb5:1.25",                    # 元6
       "R:2 Eb5:1 F5:0.5 D5:0.5",
       "D5:1.5 R:1.5 C5:0.25 D5:0.75",
       "D5:0.25 Eb5:0.75 Bb4:1 R:1.5 Bb4:0.5",
       "F5:0.25 G5:0.75 Ab5:0.75 Bb5:0.75! G5:1.5",                  # 山を B♭5 まで
       "R:0.5 Eb5:0.75 F5:1.25 G5:0.5 Ab5:1",
       "R:1.5 F5:0.5 Eb5:1 D5:0.5 Eb5:0.5",
       "R:0.25 D5:1.75 C5:0.25 R:0.25 D5:0.5 Eb5:0.25 D5:0.75",      # 元13
       "D5:1.5 R:0.5 G4:0.5 C5:0.5 D5:0.5 Eb5:0.5",
       "C5:1 Bb4:0.5 C5:0.5 Eb5:1 G5:1",
       "F5:2 R:1 Eb5:0.5 F5:0.5",
       "G5:0.75 F5:0.25 Eb5:0.5 Bb4:1 R:1 Bb4:0.5",
       "Ab5:0.75 G5:0.25 F5:0.5 C5:1 R:1 C5:0.5",
       "F5:0.75 Eb5:0.25 Db5:0.5 Ab4:1.5 R:1",                        # D♭maj7 で色を変える
       "Eb5:1 F5:1 Ab5:1 R:1"]
M_B = ["R:0.75 Ab4:0.25 Eb5:0.5 R:0.5 Bb4:0.5 F5:0.25 Eb5:0.5 Bb4:0.5 R:0.25",   # 元15〜: 4度で跳ねる
       "R:0.5 Bb4:0.5 Eb5:0.5 Eb5:0.75 Bb4:0.5 F5:0.25 G5:0.5 Eb5:0.5",
       "Eb5:0.25 Bb4:0.75 Eb5:0.5 R:0.5 Eb5:0.75 Bb4:0.5 F5:0.25 Eb5:0.5",
       "D5:0.75 Bb4:0.25 D5:1 R:2",
       "R:0.5 Eb5:0.5 G5:0.5 Eb5:0.5 Bb5:0.75 G5:0.25 F5:0.5 Eb5:0.5",
       "Eb5:0.5 C5:0.5 Eb5:0.5 G5:1 F5:0.5 Eb5:0.5 R:0.5",
       "Ab5:0.75 G5:0.25 F5:0.5 Eb5:0.5 C5:1 R:0.5 C5:0.25 D5:0.25",
       "Eb5:0.5 F5:0.5 Ab5:0.5 Bb5:2.5"]
M_C = ["R:0.5 Eb5:0.5 G5:0.5 Eb5:0.5 C5:0.25 Eb5:0.5 D5:0.5 Eb5:0.75!",          # 元27: E♭-G-E♭-C-E♭-D-E♭
       "Eb5:0.5 R:0.5 G5:0.5 Eb5:0.5 C5:0.25 Eb5:0.5 Bb5:1.25!",
       "Ab5:0.5 G5:0.5 F5:0.5 Eb5:0.5 F5:0.75 Ab5:0.25 G5:1",
       "Eb5:2.5 R:1 Eb5:0.25 G5:0.25",
       "Bb5:0.5 G5:0.5 Eb5:0.5 C5:0.25 Eb5:0.5 D5:0.5 Eb5:0.75! G5:0.5",
       "Ab5:0.5 R:0.5 G5:0.5 Eb5:0.5 C6:1.5! R:0.5",                                  # いちばん高い所
       "C6:0.5 Ab5:0.5 F5:0.5 Db5:0.5 F5:1 Ab5:1",                                    # D♭maj7
       "F5:1.5 Eb5:0.5 Eb5:2",
       "R:0.5 Eb5:0.5 G5:0.5 Eb5:0.5 C5:0.25 Eb5:0.5 D5:0.5 Eb5:0.75",
       "F5:1 G5:0.25 R:0.25 G5:0.5 C5:0.5 D5:0.25 R:1 Eb5:0.25",                     # 元68
       "Eb5:0.25 Eb5:0.75 G5:0.5 Eb5:0.25 C5:0.5 Eb5:1.5! Eb5:0.25",                 # 元69
       "Eb5:3 R:1"]
M_O = ["Eb5:1 C5:0.25 D5:0.5 Eb5:0.5 Bb4:0.75 Bb4:0.75 Bb4:0.25",                  # 元49〜56 の低い線
       "Bb4:0.5 G4:0.5 C5:0.75 Bb4:0.75 Bb4:0.75 R:0.75",
       "R:1 C5:0.25 D5:0.5 Eb5:0.75 Bb4:1.25 Bb4:0.25",
       "Bb4:0.5 G4:0.5 Bb4:0.25 C5:0.5 Bb4:0.75 Bb4:0.75 Ab4:0.25 G4:0.25 R:0.25",
       "R:1 C5:0.25 R:0.5 G5:0.5 Ab4:0.25 Bb4:1.5",
       "Bb4:0.5 G4:0.25 C5:0.25 Eb5:0.25 C5:0.5 Eb5:0.25 Bb4:0.25 R:0.25 Bb4:0.5 D5:0.25 Bb4:0.25 R:0.5",
       "R:1.25 D5:0.5 Eb5:0.5 Bb5:0.25 Bb4:1.5",
       "R:0.5 G4:0.5 C5:1 F5:0.25 Eb5:1 D5:0.75"]
MEL = {"前奏": ["R:4"] * 8, "A1": M_A, "B1": M_B, "サビ1": M_C, "間奏": ["R:4", "R:4", M_A[5], M_A[6]], "A2": M_A[:4] + M_A[12:], "B2": M_B, "サビ2": M_C,
       "落ち": M_O, "登る": M_B[4:], "サビ3": M_C[:11] + ["Eb5:1 G5:1 Bb5:2!"],
       "終わり": ["R:4", "R:0.5 Eb5:0.5 G5:0.5 Eb5:0.5 C5:0.25 Eb5:0.5 D5:0.5 Eb5:0.75", "Eb5:2 R:2", "R:4", "R:4", "R:4", "R:4", "R:4"]}

# 歌詞（歌入り版）: 1小節の音の数＝かなの数（「っ」「ー」なし・曲名なし）。テトは主役の旋律を1オクターブ下で歌う（元の打ち込みの歌と同じ高さ）
LYR = {"A1": ["まよなか", "さんじの", "あおい", "まどべ", "ねむれず", "かぞえてる", "ほしくず", "みたいな", "ことばたち", "ひろいあげ", "ならべても", "かたち", "にならない", "はりのおと", "ひびいて", "いるよ"],
       "A2": ["あしたに", "まにあう", "ように", "あわく", "あかりけす", "ゆびさきに", "ちいさな", "ひかり"],
       "B1": ["いえないまま", "しずめたおもい", "そこにゆれてる", "ように", "ひとことでいい", "よあけまでに", "このてですくう", "あさひを"],
       "B2": ["まくらもとで", "ころがすことば", "まるくなりすぎ", "たかな", "それでもいいよ", "ふるえたこえ", "そのままとどけ", "あさへと"],
       "サビ1": ["しらみだすそら", "しわだらけの", "ほどいたことば", "ひとつ", "がらすにかざして", "ゆらりと", "ひかりがさす", "ように", "つたえたいのは", "ながいてがみ", "よりもちいさな", "ね"],
       "サビ2": ["かぞえたほしが", "ひとつきえて", "かわりにあさが", "くるの", "かすれごえでいい", "いまこそ", "まどをあけて", "かぜに", "とどけたいのは", "きれいなうた", "よりほんとうの", "ね"],
       "サビ3": ["しらみだすそら", "しわだらけの", "ほどいたことば", "ひとつ", "がらすにかざして", "ゆらりと", "ひかりがさす", "ように", "つたえたいのは", "ながいてがみ", "よりもちいさな", "おはよ"]}
for _k, _v in LYR.items():
    for _j, _w in enumerate(_v):
        assert len(morae(_w)) == sum(1 for x in MEL[_k][_j].split() if not x.startswith("R")), (_k, _j, _w)
V = Voice(S, vol=0.17, delay=0.14, bright=0.0, patch="kfbSineLead", low=False)

def phrase(s, mode):
    """シンセの緩急: A は短く切って弱く、B は後半を強く、サビは頭とのばす音を強く、落ちはそっと"""
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "verse" and not on and L in (0.5, 0.75): out += [f"{n}:{L - 0.25:g},", "R:0.25"]; pos += L; first = False; continue
        if mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode in ("verse", "soft") and not on: mk = mk or ","
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "chorus", "solo": "chorus", "bridge": "soft", "build": "pre", "outro": "soft"}

# ================= 楽器（元と同じ: シンセ・クリーンギター・ベース・ドラム。目立たないピアノと広がり）=================
LEAD = S.track("主役（モダンな音）", "lead", patch="modernLead", volume=0.085, pan=0.0, reverb=0.34 if SPACE else 0.24,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.22 if SPACE else 0.14, "feedback": 0.32 if SPACE else 0.25}])
# 2026-12-06 人間「リードにシンセを重ねがけで足そうか」: 主役（modernLead）に、声のような丸いパルス（surgeFormantPulse）を同じ高さで重ねる
LEAD2 = S.track("主役の重ね（声のような丸いパルス）", "lead", patch="surgeFormantPulse", volume=0.06, pan=0.0, reverb=0.3 if SPACE else 0.2,
                fx=[{"type": "filter", "kind": "lowpass", "freq": 4500, "q": 0.6}, {"type": "eq", "low": -3, "mid": 1, "midHz": 1400, "high": -2}])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.15})
CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.38 if SPACE else 0.22, "humanPitch": 0, "sustain": 2.2, "release": 0.6,
                     "fx": [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.7}] +
                           ([{"type": "pingpong", "beats": 0.75, "mix": 0.26, "feedback": 0.38}] if SPACE else [])}   # 奥行き版: 付点8分のやまびこ（コーラスはなし）     # 元と同じ crystal・コーラスなし
GL = [S.track(f"Lギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.075, -0.55)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.075, 0.55)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 3021), G2.Strummer(GR, S, 3022)
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.04, pan=0.0, reverb=0.35) for i in range(3)]
PNL = S.track("ピアノ（左手）", "piano", volume=0.04, pan=0.0, reverb=0.35)
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadNeverending", volume=0.012, pan=0.0, reverb=0.4, fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6}]) for i in range(3)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.022, pan=0, reverb=0.3)
if SPACE:   # 奥行き版の空間の音: きらめく広がり（遠くで鳴る）・逆回しのふくらみ（場面の入りの前）・ピアノの遠い響き
    SHIM = [S.track(f"遠くのきらめき{i + 1}", "pad", patch="kfbShimmerPad", volume=0.014, pan=0.0, reverb=0.6, fx=[{"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.6}, {"type": "pingpong", "beats": 1.5, "mix": 0.3, "feedback": 0.4}]) for i in range(3)]
    SWL = S.track("逆回しのふくらみ", "pad", patch="kfbReverseSwell", volume=0.03, pan=0.0, reverb=0.5)
    BELLS = S.track("遠い鐘（夜明けの合図）", "lead", patch="kfbOdinEtherealBells", volume=0.035, pan=0.3, reverb=0.6, fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6}, {"type": "pingpong", "beats": 1.5, "mix": 0.35, "feedback": 0.45}])

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def strum(b, pl, pr):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5)))
    SL.bar(b, pl, lo); SR.bar(b, pr, TRI[0])
ARP_I = ("0-1-2-3-4-3-2-1-", "0-2-3-1-4-2-3-5-")          # 前奏・終わり: 元の前奏の分散和音
ARP_A = ("0---2-1-3---2-4-", "0-2-1---3-2-4---")          # A: 間をあけてほどく
ARP_C = ("0-1-2-3-4-3-2-3-", "0-2-1-3-2-4-3-1-")
ST_B = ("D---D-u---u-D-u-", "D-u---u-D-u-D---")           # B: 8分で押す
ST_C = ("D-u-D-u-D-U-d-u-", "D---D-U-D-u-d-U-", "D-U-d-u-D-U-d-u-", "D-u-D-U---U-D-U-")

def bline(b, pat, steps, lo=28):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); r = lo + ((PCX[bn] - lo) % 12)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
BV = (("x-------x-----x-", "0 4 2"), ("x-----x-------x-", "0 0 4"), ("x-------x-x-----", "0 2 4"), ("x-----x---x-----", "0 4 a"))
BC = (("x-x---x-x---x-x-", "0 0 4 0 2 4"), ("x---x-x-x---x---", "0 4 0 2 a"), ("x-x---x---x-x---", "0 0 4 0 7"), ("x---x---x-x-x-x-", "0 2 4 4 2 0"))

LIB = Library(seed=3020); TR = _rnd.Random(3020)
GR_ = {"pop": [dict(k="X.......X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.......X.....x.", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
       "pop16": [dict(k="X.......X.x.....", s="....X.......X...", h="xxx.xxx.xxx.xxx."), dict(k="X.....x.X.....x.", s="....X..o....X.o.", h="xxxxxxx.xxx.xxxO")],
       "rimv": [dict(k="X.........X.....", s=NO, h="x...x...x...x...", c=NO), dict(k="X.......x.......", s=NO, h="x...x...x.x.x...")],
       "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
       "ride": [dict(k="X.......X.x.....", s="....X.......X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x.X.......", s="....X..o....X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
       "tom": [dict(k="X.......X.......", s=NO, h=NO, t="4...4...4...4..."), dict(k="X.......X.......", s="............x.x.", h=NO, t="4...4...4.4.4...")]}
LIN4 = ["SK1K", "1K4K", "S1S4", "K2K4"]; LIN8 = ["SK1K2K44", "S1S2K4K4", "SSK1K2K4", "1K2KSN44"]
def put_lin(bar, seq):
    st = 16 - len(seq); L = {k: list(bar[k]) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": L[k][p] = "."
        if ch == "S": L["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": L["k"][p] = "x"
        elif ch == "N": L["c"][p] = "N"; L["k"][p] = "X"
        else: L["t"][p] = ch
    for k in "kshtc": bar[k] = "".join(L[k])
def drum(b, kind, fill=None, crash_=False, i=0):
    g = GR_[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "gmd":
        f = LIB.gmd_fill_bar(bpm=100, energy=(0.45, 0.9))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if VOCAL and n in LYR:                               # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        ln = " ".join(x if x.startswith("R") else f"{N(midi(x.split(':')[0]) - 12)}:{x.split(':', 1)[1]}" for x in MEL[n][i].split())
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
        if LEADON: LEAD.bar(b, phrase(MEL[n][i], MODE[kd])); LEAD2.bar(b, phrase(MEL[n][i], MODE[kd]))
    else: LEAD.bar(b, phrase(MEL[n][i], MODE[kd])); LEAD2.bar(b, phrase(MEL[n][i], MODE[kd]))
    if n == "前奏" and INTRO:                             # 盛り上げた前奏: 3小節めからベースとリム、5小節めから左のギターとハーフタイム、7小節めで主役がサビの頭をそっと見せる
        SR.arp(b, ARP_I[i % 2], sh_open(b))
        if i >= 2: bline(b, *BV[i % 4]); held(PAD, b, 62, "?:4")
        if 2 <= i < 4: drum(b, "rimv", i=i)
        if i >= 4: SL.bar(b, "D-------D-------", G2.low_shape(simple(S.chords[b]), with_third=True)); drum(b, "half", fill="lin8" if last else None, crash_=i == 4, i=i)
        if i == 6: LEAD.bar(b, "R:0.5 Eb5:0.5, G5:0.5, Eb5:0.5, C5:0.25, Eb5:0.5, D5:0.5, Eb5:0.75"); LEAD2.bar(b, "R:0.5 Eb5:0.5, G5:0.5, Eb5:0.5, C5:0.25, Eb5:0.5, D5:0.5, Eb5:0.75")
        if i == 7: LEAD.bar(b, "Eb5:2, R:2"); LEAD2.bar(b, "Eb5:2, R:2"); RIS.bar(b, "D4:4")
    elif n == "前奏":                                     # 分散和音だけ → 5小節めからベースとリム、7小節めから広がり
        SR.arp(b, ARP_I[i % 2], sh_open(b))
        if i >= 4: bline(b, *BV[i % 4]); drum(b, "rimv", fill="lin4" if last else None, i=i)
        if i >= 6: held(PAD, b, 62, "?:4")
    elif kd == "verse":                                  # A: 右は間をあけた分散和音、左は頭だけ。後半からハーフタイム
        SR.arp(b, ARP_A[i % 2], sh_open(b))
        if i >= 4 or n == "A2": SL.bar(b, "D-------D-------" if i % 2 else "D---------------", G2.low_shape(simple(S.chords[b]), with_third=True))
        drum(b, "rimv" if (n == "A1" and i < 4) else "half", fill=fill_at(i, L) if (i % 4 == 3) else None, i=i)
        bline(b, *BV[i % 4])
        if n == "A2": PNL.bar(b, f"{N(low_root(S.chords[b], 40))}:4,")
    elif kd == "pre":                                    # B: 左右で8分を押す。後半はライド
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2]); SR.arp(b, ARP_C[i % 2], sh_open(b)) if False else None
        drum(b, "ride" if i >= 4 else "pop", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BC[i % 4])
        if i >= 4: held(PAD, b, 62, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif kd == "chorus":                                 # サビ: 左右でかき鳴らす。ピアノの右手と広がり
        big = n == "サビ3"
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); held(PAD, b, 64, "?:4"); held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
        drum(b, "pop16" if big and i >= 4 else "pop", fill=fill_at(i, L), crash_=i % 4 == 0, i=i); bline(b, *BC[(i + 1) % 4])
    elif kd == "solo":                                   # 間奏: 分散和音とライド
        SR.arp(b, ARP_C[i % 2], sh_open(b)); SL.bar(b, "D-------D-------", G2.low_shape(simple(S.chords[b]), with_third=True))
        drum(b, "ride", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BV[i % 4])
    elif n == "落ち":                                    # 落ち: ギターとピアノだけ。後半にベースが戻る
        SR.arp(b, ARP_A[i % 2], sh_open(b)); PNL.bar(b, f"{N(low_root(S.chords[b], 38))}:4,"); held(PIANO, b, 62, "R:1 ?:3,")
        if i >= 4: bline(b, "x-------x-------", "0 4"); held(PAD, b, 62, "?:4")
        if i == L - 1: put_bar(D, b, dict(k=NO, s="........x.x.xXxX", h=NO, t=NO, c=NO))
    elif n == "登る":                                    # 登る: フロアタムで歩いて、8分で押し上げる
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2]); held(PAD, b, 64, "?:4"); bline(b, "x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 0 0")
        drum(b, "tom", fill="lin8" if last else None, i=i)
        if i == 0: RIS.bar(b, "D4:16")
    elif n == "終わり":                                  # 終わり: 前奏の分散和音に戻って、フェードアウト
        SR.arp(b, ARP_I[i % 2], sh_open(b)); held(PAD, b, 62, "?:4")
        if i < 4: bline(b, *BV[i % 4]); drum(b, "rimv", i=i)
    if SPACE:
        if kd in ("chorus", "bridge") or n == "終わり" or (n == "前奏" and i >= 2): held(SHIM, b, 72, "?:4")
        if i == L - 1 and n in ("前奏", "B1", "B2", "登る", "落ち", "間奏"): SWL.bar(b, "C4:4")
        if n in ("前奏", "落ち", "終わり") and i % 4 == 0:
            cp = sorted(voice(S.chords[b], 76, 3)); BELLS.bar(b, f"R:2 {N(cp[2])}:1 {N(cp[1])}:1,")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 12.0
S.desc = ("仮: 人間の打ち込み（10/11 3:02 前半）の形を土台に作り直した歌もののポップロック（インスト）。100・変ホ長調。楽器は元と同じ（主役のシンセ・クリーンギター crystal・ベース・ドラム）＋目立たないピアノと広がり。")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path); SL.velocity(js); SR.velocity(js); save(path, js)
final_gain(path, {"前奏": 3.0 if INTRO else 4.2, "A1": 2.4, "B1": 1.0, "サビ1": 1.7, "間奏": 1.3, "A2": 0.8, "B2": 1.1, "サビ2": 2.0, "落ち": 1.6, "登る": 1.4, "サビ3": 2.3, "終わり": 1.6})
scene_gain(path, S, {"A1": 0.85, "B1": 1.0, "サビ1": 1.2, "間奏": 1.1, "A2": 0.9, "B2": 1.05, "サビ2": 1.25, "落ち": 0.8, "登る": 1.1, "サビ3": 1.35, "終わり": 0.85},
           only=lambda p: "主役" in p["role"])
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing16"] = 0.0; js["grooveFeel"] = "laid"
# ミックスダウン（dB）: v1 を mixdown.py --json で測った。ベースがドラムより +2.3dB → -2。ピアノの高域がとがる → -2。
#   クリーンギターが -34dB でほとんど聞こえない → +4（元の曲の主役の伴奏なので前に）。前奏の最初の4秒が -15dB → 前奏 +3.6dB
MIXDB = {"指弾き": -2, "ピアノ": -2, "クリーン": 4, "主役の重ね": -6}
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（人間「ボカロ曲作る時必ず調声するようにして」）— この曲用
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":                                     # A: 夜中のひとりごと。軽く置いて、裏の短い音は弱く、句の終わりののばしはそっとゆらす
            if x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1: mk += "~"
        elif k == "pre":                                     # B: 4度で跳ねる所は跳び上がる音をしゃくる。後半ほど強く
            if up and x["prev"] is not None and x["midi"] >= x["prev"] + 4: mk += "/"
            if x["head"]: mk += "!"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "chorus":                                  # サビ: 句の頭は強く、高く跳ぶ音はしゃくって強く、最後の「ね」「おはよ」は長くゆらす
            if L_ >= 0.75 and x["prev"] is not None and x["midi"] >= x["prev"] + 3: mk += "!/"
            elif x["head"]: mk += "!"
            elif L_ <= 0.25: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
            elif x["tail"] and L_ >= 1 and not up: mk += "\\"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 20, "bridge": 10, "outro": 10, "intro": 8, "solo": 8, "build": 12},
                 scoop=0.12, slash=0.4, vib_min_beats=1.25, vib_start=0.4, auto=0.55, breaths=0.0, head_fade=0.06)
    base = {"verse": -0.14, "pre": 0.0, "chorus": 0.12}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ == "pre" else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")                                    # 1曲通してキュートの声
    harmony(path, S, [("サビ3", 0, 32, Key("Eb", "major", 4))], steps=2, vol=0.3)    # 最後のサビの前半だけ3度下のハモリ
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
