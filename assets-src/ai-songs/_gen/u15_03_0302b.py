# U15-03「0302後半（仮）」— 2026-12-06 人間「全部曲にしてみて」「聴けるように旋律を整えてアレンジも入れて」「進んで」
# 元: 打ち込み（耳コピ）10/11 3:02 後半。130 BPM・ロ短調／ニ長調・116小節。主役のシンセ（modernLead）・歪みギター（amp loudrock）・ベース（bassSplit）・生ドラム。
# 0417 で学んだこと: ジャンルと楽器は元のまま。旋律は元の形を土台に作り直す（1オクターブ上）。
# 物語: 夜明けまで走りつづける。息が切れても、まだ言いたいことがある。
# 旋律:
#   A  … 元19〜27の「C#-D のゆれ」「D の連打」。後半に元43の「D から1オクターブ上の D へ跳ぶ」
#   B  … 元29〜34の「F# の連打 → G → E をのばす」。最後は A5 へ上がる
#   サビ… 元35〜40の「A から D へ落ちる」「A-G-F#-E と下りる」。終わりで元91の「A → D6」
#   間  … 元73〜88の「E-F#-F#-G-F#」「C# をのばす」長い線（ここだけ和音が F#7・F#m へ寄り道）
# 形: 前奏（ドラムだけ2小節 → 全員）→ A1 → B1 → サビ1 → 間奏（刻み）→ A2 → B2 → サビ2 → 間（長い線）→ 落ち（全員止まって主役だけ）→ サビ3 → 終わり（G で止める）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"   # 2026-12-06 人間「後半の曲にもテトの歌入れよう。リードのシンセもそのまま入れよう」（キュートの声）
MORE = _os.environ.get("MORE") == "1"   # 2026-12-06 人間「さらに別で、音源7種類ぐらい増やしてみよう」→ MORE=1 で音源を増やした版

S = Song("99", "u15-0302b", "始発より先に（仮）", "Before the First Train", 130, 4, "B", "minor", "疾走ロック（インスト・人間の打ち込みの形から作り直し）")
S.kit = _os.environ.get("KIT", "crocell-punch"); S.flags = "--bass finger --ref-tone glossy-jrock " + S.flags   # 2026-12-06 人間「ドラムの音変えようか」→ KIT=crocell-punch-heavy
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.55

VA = ["Bm7", "Gmaj7", "Dmaj7", "A", "Bm7", "Gmaj7", "Em7", "F#7sus4" if _os.environ.get("FLOW") == "1" else "F#7"]
VA2 = ["Bm7", "Gmaj7", "Dmaj7", "A", "Bm7", "Gmaj7", "Em7", "A"]
PRE = ["D", "Dmaj7", "G", "Asus4", "Bm7", "G", "Asus4", "A"]
CHO = ["Bm7", "Asus4", "Bm7", "Gmaj7", "Bm7", "Em7", "Asus4", "A", "Bm7", "Asus4", "Bm7", "Gmaj7", "Bm7", "Em7", "Gmaj7", "Bm"]
CH = {"前奏": CHO[:8], "A1": VA + VA2, "B1": PRE, "サビ1": CHO, "間奏": ["Bm7", "G", "Asus4", "A"] * 2, "A2": VA2, "B2": PRE, "サビ2": CHO,
      "間": ["Em7", "Em7", "F#7", "Dmaj7", "Gmaj7", "Gmaj7", "A", "Asus4", "Em7", "F#7", "F#m", "Bm7", "Em7", "Bm7", "A", "Dmaj7"],
      "落ち": ["Gmaj7", "Asus4" if _os.environ.get("FLOW") == "1" else "A", "Em7", "Bm7"], "サビ3": CHO + ["Gmaj7", "A", "Bm7", "Bm7"], "終わり": ["G", "Gmaj7", "Gmaj7", "G"]}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "間": "bridge", "落ち": "break", "サビ3": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {11, 1, 2, 4, 6, 7, 9, 10}

# ================= 旋律（元の形を土台に、1オクターブ上で）=================
M_V = ["C#5:0.25 D5:0.75 R:1 D5:0.5! E5:1 C#5:0.5",                        # 元19: C#-D のゆれ
       "C#5:0.25 C#5:0.25 D5:2! R:1 A4:0.5",
       "C#5:0.25 D5:0.75 D5:1.5 C#5:1 A4:0.5",
       "A4:1.5 R:1.5 A4:0.25 R:0.25 B4:0.25 C#5:0.25",
       "C#5:0.25 D5:0.75 R:1 D5:0.5 E5:0.5 F#5:1",
       "F#5:1.5 R:1.5 E5:0.5 D5:0.5",
       "C#5:1 C#5:1 C#5:0.5 D5:1 B4:0.5",                                     # 元25: C# の連打
       "C#5:0.75 A#4:1.25 R:1.5 B4:0.5"]
M_V2 = M_V[:4] + ["C#5:0.25 D5:0.75 D6:0.5! D6:0.25 D5:0.75 E5:0.5 C#5:0.75 C#5:0.25",   # 元43: 1オクターブ上の D へ跳ぶ
                  "C#5:0.5 D5:0.5 D5:0.5 R:2 D5:0.5",
                  "D5:0.5 A4:0.5 E5:0.5 D5:1 A4:0.5 E5:0.5 D5:0.5",                       # 元40
                  "C#5:1.5 R:1 A4:0.5 B4:0.5 C#5:0.5"]
M_P = ["D5:0.25 R:0.75 D5:1 R:1.5 F#5:0.5",                                   # 元29〜34: F# の連打 → G → E をのばす
       "F#5:2 R:1.5 D5:0.5",
       "F#5:1 F#5:1 D5:0.25 F#5:0.25 G5:1 C#5:0.5",
       "E5:4",
       "R:1 D5:1 D5:0.5 D5:0.5 D5:0.5 B4:0.5",
       "C#5:0.5 D5:1 E5:0.5 F#5:1 G5:1",
       "A5:2 G5:0.5 F#5:0.5 E5:1",
       "C#5:0.5 E5:0.5 A5:2 R:1"]
M_C = ["C#5:0.5! D5:1 D5:1.5 D5:1!",                                         # 元35
       "A5:1! D5:1 D5:0.5 D5:0.75 C#5:0.5 C#5:0.25",                           # 元36: A から D へ落ちる
       "C#5:0.5 D5:0.75 A4:0.75! A4:1.5 D5:0.5",
       "D5:0.25 A5:0.75 G5:1 F#5:0.5 R:1 C#5:0.5",                             # 元38
       "C#5:0.25 B4:0.25 D5:1 D5:1! A4:0.5 E5:0.5 D5:0.5",
       "D5:0.5 A4:0.5 E5:0.5 D5:1 A4:0.5 E5:0.5 D5:0.5",
       "A5:1! G5:1 F#5:0.5 E5:0.75 R:0.5 C#5:0.25",                            # 元101: A-G-F#-E と下りる
       "C#5:0.5 E5:1 C#5:1 A4:1 B4:0.5"]
M_C2 = M_C[:6] + ["D5:0.5 A5:1 D6:1! A5:0.5 F#5:1",                          # 元91: A → D6
                  "D5:0.5 C#5:0.5 B4:3"]
M_M = ["B4:0.5 R:0.5 A4:1 D5:1 R:0.5 E5:0.5",                                 # 元73〜88
       "E5:0.5 F#5:0.5 F#5:0.75 G5:0.25 F#5:0.75 E5:0.5 D5:0.75",
       "C#5:2 C#5:1 C#5:0.5 A#4:0.5",
       "C#5:0.5 D5:1 C#5:1 A4:1 B4:0.5",
       "B4:1.5 B4:0.5 D5:0.75 R:0.75 E5:0.5",
       "E5:0.5 F#5:1 F#5:0.25 G5:0.25 F#5:1 C#5:0.5 E5:0.5",
       "E5:1.5 R:0.25 A4:0.25 C#5:1 C#5:1",
       "C#5:0.25 C#5:0.75 D5:0.5 E5:1 D5:0.5 C#5:0.25 D5:0.75",
       "D5:1 D5:0.75 R:0.75 D5:0.75 R:0.25 E5:0.5",
       "E5:0.5 F#5:0.5 F#5:1 C#5:1 E5:0.25 C#5:0.75",
       "C#5:0.25 A4:1.75 C#5:0.5 C#5:1.25 C#5:0.25",
       "C#5:0.5 R:0.5 D5:0.5 A4:0.5 A4:0.5 A4:0.75 R:0.25 B4:0.5",
       "B4:1.5 B4:0.5 D5:0.5 R:1 E5:0.5",
       "E5:0.5 F#5:1 R:0.25 G5:0.25 F#5:1 E5:0.5 R:0.5",
       "R:1.5 B4:0.25 C#5:0.75 C#5:0.5 D5:0.5 C#5:0.5",
       "A4:0.5 R:0.5 A4:2 D5:0.5 R:0.5"]
M_D = ["A5:1 D6:1! D5:0.5 R:0.75 B4:0.5 B4:0.25", "R:0.5 D5:0.5 A4:0.5 A4:2 D5:0.5",
       "F#5:0.25 A5:0.75 G5:1 F#5:0.5 E5:1 C#5:0.5", "C#5:0.5 D5:1 D5:1 A4:0.5 E5:0.5 D5:0.5"]
MEL = {"前奏": ["R:4"] * 6 + M_C[6:8], "A1": M_V + M_V2, "B1": M_P, "サビ1": M_C + M_C2, "間奏": ["R:4"] * 4 + M_P[4:8], "A2": M_V2, "B2": M_P,
       "サビ2": M_C + M_C2, "間": M_M, "落ち": M_D, "サビ3": M_C + M_C2[:6] + ["D5:0.5 A5:1 D6:1! A5:0.5 F#5:1", "D5:0.5 C#5:0.5 B4:3"] + ["D5:0.5 A5:1 D6:1.5! A5:1", "A5:0.5 G5:0.5 E5:1 C#5:2", "D5:0.5 C#5:0.5 B4:3", "R:4"],
       "終わり": ["D5:0.25 R:3.75", "R:0.5 B4:0.5 R:3", "R:0.5 D5:0.5 R:3", "D5:3! R:1"]}

# 歌詞（歌入り版）: 前半の続き。夜明けの坂をかけぬけて、ねぼけたきみに「おはよ」を届けに行く。1小節の音の数＝かなの数（「っ」「ー」なし）
LYR = {"A1": ["あさやけを", "けりあげ", "かけだした", "くつひも", "ほどけても", "いいの", "てのなかに", "おはよ", "しんごうの", "あかさえ", "まちきれず", "ふみだす", "ねむるまちぬけて", "きみへと", "あせのかわりに", "こぼれた"],
       "B1": ["よるの", "すそ", "ひるがえして", "あ", "まにあうの", "きみがまだ", "ねている", "うちに"],
       "A2": ["ほそいみち", "ぬけたら", "さかのうえ", "あかりが", "まどにともるのは", "きみかな", "まどのそとまで", "もうすぐ"],
       "B2": ["あさひ", "より", "さきにとどけ", "て", "いちばんに", "きみのこえ", "ききたい", "からね"],
       "サビ1": ["かけぬけ", "よあけのさか", "いきがきれ", "てもいいよ", "まちのはしまで", "ひかりがせなか", "おしてくる", "からいける", "ひとこと", "むねにかかえ", "とびらまで", "あとすこし", "ねぼけたきみに", "いちばんさきの", "あさをあげ", "たいの"],
       "サビ2": ["まちかど", "まがるたびに", "ちかづいた", "こどうのね", "よるにたたんだ", "ちいさなてがみ", "ひらいたら", "わらうかな", "かけぬけ", "よあけのさか", "いきがきれ", "てもいいよ", "ねぼけたきみに", "いちばんさきの", "あさをあげ", "たいの"],
       "落ち": ["ほらきこえ", "るでしょう", "まどをたたく", "わたしのおと"]}
LYR["サビ3"] = LYR["サビ1"] + ["おはよう", "とどいた", "おはよ"]
for _k, _v in LYR.items():
    for _j, _w in enumerate(_v):
        assert len(morae(_w)) == sum(1 for x in MEL[_k][_j].split() if not x.startswith("R")), (_k, _j, _w)
V = Voice(S, vol=0.17, delay=0.14, bright=0.0, patch="kfbSineLead", low=False)

def phrase(s, mode, i=0):
    """シンセの緩急: A は短く切って弱く、B は後半ほど強く、サビは頭とのばす音を強く、間はそっと"""
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "verse" and not on and L in (0.5, 0.75): out += [f"{n}:{L - 0.25:g},", "R:0.25"]; pos += L; first = False; continue
        if mode == "pre": mk = mk or ("!" if (on and i >= 4) else ("," if (not on and i < 4) else ""))
        elif mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode == "soft" and not on: mk = mk or ","
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "chorus", "solo": "pre", "bridge": "soft", "break": "chorus", "outro": "chorus"}

# ================= 楽器（元と同じ: シンセ・歪みギター loudrock・ベース bassSplit・ドラム）=================
LEAD = S.track("主役（モダンな音）", "lead", patch="modernLead", volume=0.085, pan=0.0, reverb=0.2,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.22}])
# v3（人間「主役のシンセの音を変えてみよう。もしくは重ねがけとかもしよう」）: modernLead に、厚いノコギリ波（surgeHappySaws）を同じ高さで重ねがけ
LEAD2 = S.track("主役の重ね（厚いノコギリ波）", "lead", patch="surgeHappySaws", volume=0.06, pan=0.0, reverb=0.18,
                fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6}, {"type": "eq", "low": -3, "mid": 1, "midHz": 1200, "high": -2}])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "amp": "bassSplit", "ampDrive": 0.3})
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k not in ("guitarTone", "fx")}, "amp": "loudrock", "chorus": 0, "sustain": 3.0, "release": 0.9,
                     "fx": [{"type": "filter", "kind": "highpass", "freq": 90, "q": 0.7}]}      # 元と同じ loudrock・コーラスなし
GL = [S.track(f"Lギター{i + 1}弦め", "distGuitar", **GSP(0.095, -0.62)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "distGuitar", **GSP(0.09, 0.62)) for i in range(6)]
GML = [S.track(f"Lギター（刻み）{i + 1}", "distGuitar", **{**GSP(0.11, -0.7), "palmMute": "light"}) for i in range(3)]
GMR = [S.track(f"Rギター（刻み）{i + 1}", "distGuitar", **{**GSP(0.105, 0.7), "palmMute": "light"}) for i in range(3)]
SL, SR = G2.Strummer(GL, S, 3031), G2.Strummer(GR, S, 3032)
for _st in (SL, SR): _st.gap = 0.0
PNL = S.track("ピアノ（左手）", "piano", volume=0.04, pan=0.0, reverb=0.35)
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.04, pan=0.0, reverb=0.35) for i in range(3)]
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="kfbShimmerPad", volume=0.012, pan=0.0, reverb=0.4, fx=[{"type": "filter", "kind": "lowpass", "freq": 4400, "q": 0.6}]) for i in range(3)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.024, pan=0, reverb=0.3)
if MORE:   # 音源を増やした版: 7種類
    ARPS = S.track("① 矩形波のプラック（16分のアルペジオ）", "lead", patch="kfbSquarePluck", volume=0.04, pan=0.3, reverb=0.2, fx=[{"type": "filter", "kind": "lowpass", "freq": 5600, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.2, "feedback": 0.28}])
    SAW = [S.track(f"② スーパーソウの壁{i + 1}", "lead", patch="kfbSupersawWide", volume=0.014, pan=0.0, reverb=0.2, duck=0.3, fx=[{"type": "filter", "kind": "lowpass", "freq": 4500, "q": 0.6}]) for i in range(3)]
    BRS = [S.track(f"③ シンセのブラス（短い打ち）{i + 1}", "lead", patch="kfbSynthBrass", volume=0.03, pan=0.0, reverb=0.15, fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6}]) for i in range(3)]
    BEL = S.track("④ 明るいベル", "lead", patch="kfbBrightBells", volume=0.03, pan=-0.3, reverb=0.35, fx=[{"type": "filter", "kind": "lowpass", "freq": 5800, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.22, "feedback": 0.3}])
    SUB = S.track("⑤ サブベース", "bass", patch="kfbSub", volume=0.07, pan=0.0, duck=0.25)
    CYM = S.track("⑥ 本物のシンバルの逆回し", "pad", patch="cymbalFx", volume=0.06, pan=0.0)
    CLP = S.track("⑦ 手拍子", "pad", patch="seasonFx", volume=0.05, pan=0.0, reverb=0.25)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
TRI = [None]
def gtr(b, pl, pr):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5)))
    SL.bar(b, pl, lo); SR.bar(b, pr, TRI[0])
def garp(b, pat):
    c = simple(S.chords[b]); SR.arp(b, pat, G2.open_shape(c) or G2.low_shape(c, with_third=True))
RNG = _rnd.Random(3033)
def chug(b, pl, pr=None):
    sh = G2.low_shape(simple(S.chords[b]), with_third=False)
    G2.palm(GML, S, b, pl, sh, RNG); G2.palm(GMR, S, b, pr or pl, sh, RNG)
G8 = ("D-u-D-u-D-U-d-u-", "D-u-d-U-D-u-d-U-", "D---D-U---U-D-u-", "D-u-D-U---U-D-U-")
G8R = ("D-U-d-u-D-U-d-u-", "D---d-U-D-u-d-U-", "D-u-D-u-d-U-D-U-", "D-U---U-D-U-d-u-")
HALF = ("D-------D-u-D---", "D-------D---d-U-")
CH_A = ("M-m-m-mmM-m-m-m-", "M-m-mm-mM-m-M---"); CH_B = ("MmmmMmmmMmmmMmmm", "M-mmM-mmMmmmMMMM")
CH_S = ("M--mM--mM-m-M---", "M--mM--mMmm-M-m-"); CH_C = ("M-m-M-m-M-m-M-m-", "M-m-M-m-M-mmM-m-")

def bline(b, pat, steps, lo=28):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); r = lo + ((PCX[bn] - lo) % 12)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
B8 = ("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 0 0")
BV = (("x-xxx-x-x-xxx-x-", "0 0 0 0 0 0 0 0 4 2"), ("x-x-xx-xx-x-xx-x", "0 0 2 2 0 0 4 4 2 0"), ("x-x-x-xxx-x-x-xx", "0 0 0 0 4 4 0 0 a 0"), ("xx-x-x-xx-x-x-x-", "0 0 2 2 4 4 2 0 a"))   # 0302後半だけのベース（16分を混ぜて駆ける）
BC = (("x-xxx-xxx-xxx-xx", "0 0 0 4 4 0 0 7 4 4 2"), ("x-xx-xx-x-xx-xx-", "0 0 4 4 0 2 2 4 4 2"), ("xx-xx-xx-xx-x-x-", "0 0 4 4 7 7 4 4 2 0"), ("x-x-xxx-x-x-xxx-", "0 0 2 2 2 4 4 7 6 4"))

LIB = Library(seed=3030); TR = _rnd.Random(3030)
GR_ = {"drive": [dict(k="X.....x.X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X.....x.", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
       "two": [dict(k="X...X...X...X...", s="..x...x...x...x.", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X...X.X.", s="..x...x...x...X.", h="x.x.x.x.x.x.x.x.")],
       # v3（人間「後半のサビのバスドラ、シングルとダブルを混ぜて欲しい」）: 1打と16分の2連打（xx）を小節ごとに混ぜる
       "twomix": [dict(k="X...XX..X...X...", s="..x...x...x...x.", h="x.x.x.x.x.x.x.x."), dict(k="X...X...XX..X.X.", s="..x...x...x...X.", h="x.x.x.x.x.x.x.x."),
                  dict(k="XX..X...X...XX..", s="..x...x...x...x.", h="x.x.x.x.x.x.x.x."), dict(k="X...X..XX...X...", s="..x...x...x...x.", h="x.x.x.x.x.x.x.xO")],
       "drivemix": [dict(k="X.....xxX.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="XX....x.X.....xx", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
       "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
       "ride": [dict(k="X.....x.X.x.....", s="....X..o....X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x...x.X...", s="....X.......X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
       "push": [dict(k="X...X...X...X...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X.X.X...", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")]}
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "SKS1K2K4"]; LIN4 = ["SK1K", "1K4K", "SS4K", "K2K4"]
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
    g = GR_[kind][i % len(GR_[kind])]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "gmd":
        f = LIB.gmd_fill_bar(bpm=130, energy=(0.6, 1.0))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    elif fill == "stop": bar = {k: bar[k][:8] + "." * 8 for k in "kshtc"}
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None

SMOOTH = _os.environ.get("SMOOTH") == "1"   # 2026-12-06 人間「歌の旋律も少し滑らかに変えようか。あとリードの旋律も合わせて変えよう」
_PREV = [None]
def smooth(line, ch=None):
    """滑らかにする: 前の音から 7 半音（5度）より大きく跳ぶ音は、同じ音名のまま 1オクターブ近い方へ寄せる。
    歌の楽な音域（歌の高さで B3〜E5）からはみ出たら、はみ出ない方のオクターブに。リードはこれの1オクターブ上（歌と同じ形）"""
    out = []
    for x in line.split():
        m = _re.match(r"^([A-G][#b]?\d):(.*)$", x)
        if not m: out.append(x); continue
        o = midi(m[1])
        if ch and FLOW and False and o - 12 < 59:      # （人間「オクターブ上がるのは良い」→ 置きかえはやめ、1オクターブ上げたままにする）                # 歌の音域より下の音は、1オクターブ上げずに、その和音のいちばん近い音（B3 以上）に置きかえる（音域が飛ばない）
            cp = {x % 12 for x in voice(ch, 60, 4)}; o = 12 + min(q for q in range(59, 72) if q % 12 in cp)
        cands = [c for c in (o - 12, o, o + 12) if 59 <= c - 12 <= 76] or [o]
        # 元の高さから離れすぎず（もとの音域のまま）、前の音からの跳びが小さい方を選ぶ
        v = min(cands, key=lambda c: (abs(c - _PREV[0]) if _PREV[0] is not None else 0) * (1.0 if abs(c - (_PREV[0] or c)) > 7 else 0.2) + abs(c - o) * 0.6)
        _PREV[0] = v; out.append(f"{N(v)}:{m[2]}")
    return " ".join(out)

FLOW = _os.environ.get("FLOW") == "1"   # 2026-12-06 人間「歌もうちょい滑らかな流れにした方がいいな。変に聞こえる部分が多々あり」
# 歌のリズムを作り直す: 元の旋律は 16分（0.25拍＝0.12秒）が多く、130 では1音1かなには速すぎて言葉がつぶれていた。
# 音の高さはそのまま（滑らかにした形）で、1小節のかなの数ごとに、8分より短くならないリズムに並べ直す。行の終わりはのばす
RHY = {1: [4], 2: [2, 2], 3: [1, 1, 2], 4: [1, 0.5, 0.5, 2], 5: [0.5, 0.5, 1, 0.5, 1.5], 6: [0.5, 0.5, 0.5, 0.5, 1, 1],
       7: [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1], 8: [0.5] * 8}
RHY_C = {4: [1, 1, 0.5, 1.5], 5: [0.5, 0.5, 0.5, 0.5, 2], 6: [1, 0.5, 0.5, 0.5, 0.5, 1], 7: [0.5, 0.5, 1, 0.5, 0.5, 0.5, 0.5]}   # サビは少し変える
def reflow(line, kd):
    ps = [x.split(":")[0] for x in line.split() if not x.startswith("R")]
    if not ps: return line
    rh = (RHY_C if kd in ("chorus", "break") else {}).get(len(ps)) or RHY[len(ps)]
    return " ".join(f"{p_}:{r_:g}" for p_, r_ in zip(ps, rh))

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    mline = MEL[n][i]
    if SMOOTH and VOCAL and kd == "chorus" and n in LYR and i < len(LYR[n]): mline = smooth(mline)   # 人間「滑らかに変えるのはサビの部分ね」→ サビだけ。歌もリードも同じ形
    if FLOW and VOCAL and n in LYR and i < len(LYR[n]): mline = reflow(smooth(MEL[n][i], S.chords[b]), kd)   # 歌う所はぜんぶ: 跳びを小さく＋言葉が聞こえるリズム（リードも同じ）
    elif SMOOTH: _PREV[0] = None
    LEAD.bar(b, phrase(mline, MODE[kd], i)); LEAD2.bar(b, phrase(mline, MODE[kd], i))     # 歌入り版でもリードはそのまま（人間の指示）
    if VOCAL and n in LYR and i < len(LYR[n]):                                         # テトは1オクターブ下（元の打ち込みの歌と同じ高さ）
        # v3vo（人間「テトの声が聞きにくい」）: 歌の楽な音域は B3〜E5。B3 より下（A3）は声が弱くなるので、その音だけ1オクターブ上で歌う
        ln = " ".join(x if x.startswith("R") else f"{N((lambda m: m + 12 if m < 59 else m)(midi(x.split(':')[0]) - 12))}:{x.split(':', 1)[1]}" for x in mline.split())
        if _os.environ.get("VOCT") == "-12":            # 2026-12-06 人間「テトさん1オクターブ下げよう」→ 歌だけ1オクターブ下（リードはそのまま）
            ln = " ".join(x if x.startswith("R") else f"{N(midi(x.split(':')[0]) - 12)}:{x.split(':', 1)[1]}" for x in ln.split())
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    if n == "前奏":                                       # ドラムだけ2小節（スネアで押し上げる）→ 全員が頭で入る
        if i == 0: put_bar(D, b, dict(k="X.......X.......", s="....x.......x.x.", h="x.x.x.x.x.x.x.x.", t=NO, c=NO))
        elif i == 1: put_bar(D, b, dict(k="X...X...X...X...", s="x.x.x.x.xxxxXXXX", h=NO, t=NO, c=NO))
        else:
            gtr(b, G8[i % 4], G8R[i % 4]); bline(b, *BC[i % 4]); drum(b, "drive", fill=fill_at(i, L) if i != 2 else None, crash_=i in (2, 6), i=i)
            if i >= 4: held(PAD, b, 64, "?:4")
    elif kd == "verse":                                  # A: 刻みと、右の分散和音。後半は左右のかき鳴らし
        if i < 8 or n == "A2": chug(b, CH_A[i % 2], CH_A[(i + 1) % 2]); garp(b, ("0-1-2-3-2-1-2-3-", "0-2-1-3-2-4-3-1-")[i % 2])
        else: gtr(b, HALF[i % 2], HALF[(i + 1) % 2]); chug(b, CH_C[i % 2])
        drum(b, "half" if (n == "A1" and i < 8) else "drive", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i in (0, 8), i=i)
        bline(b, *BV[i % 4])
    elif kd == "pre":                                    # B: 16分の刻みで押し上げ、最後の2拍で全員止まる
        gtr(b, G8[i % 4], G8R[i % 4] if not last else "D---D---........"); chug(b, CH_B[0] if i < L - 2 else CH_B[1]) if not last else None
        drum(b, "push" if i >= L - 3 else "drive", fill="stop" if last else fill_at(i, L), crash_=i == 0, i=i)
        if last: BASS.bar(b, f"{N(low_root(S.chords[b], 28))}:1! {N(low_root(S.chords[b], 28))}:1 R:2")
        else: bline(b, *B8) if i >= L - 3 else bline(b, *BC[i % 4])
        if i == L - 3: RIS.bar(b, "D4:12")
    elif kd == "chorus":                                 # サビ: 2ビートで駆ける。左右のかき鳴らし＋刻み、うすい広がり
        big = n == "サビ3"
        gtr(b, G8[i % 4], G8R[(i + 1) % 4]); held(PAD, b, 64, "?:4")
        if i >= 8 or big: chug(b, CH_C[i % 2])
        drum(b, "twomix" if (i % 8 < 6) else "drivemix", fill=fill_at(i, L), crash_=i % 4 == 0, i=i)
        bline(b, *BC[(i + 2) % 4])
    elif kd == "solo":                                   # 間奏: ライドと、裏で引っかける刻み
        gtr(b, HALF[i % 2], HALF[(i + 1) % 2]); chug(b, CH_S[i % 2]); drum(b, "ride", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BV[i % 4])
    elif n == "間":                                      # 間: 半分のテンポの感じ。ピアノと分散和音、後半から刻み
        held(PIANO, b, 62, "R:0.5 ?:3.5,"); PNL.bar(b, f"{N(low_root(S.chords[b], 38))}:4,"); garp(b, ("0---2-1-3---2-4-", "0-2-1---3-2-4---")[i % 2])
        drum(b, "half", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i in (0, 8), i=i); bline(b, *(("x-------x-------", "0 4"), ("x-----x-x-------", "0 0 4"))[i % 2])
        if i >= 8: chug(b, CH_A[i % 2]); held(PAD, b, 62, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif n == "落ち":                                    # 落ち: 全員止まって主役だけ → 3小節めからスネアで押し上げる
        if i == 0: gtr(b, "D---------------", "D---------------"); put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="C..............."))
        if i == 2: put_bar(D, b, dict(k="X.......X.......", s="....x.......x.x.", h=NO, t=NO, c=NO))
        if i == 3: put_bar(D, b, dict(k="X...X...X...X...", s="x.x.x.x.xxxxXXXX", h=NO, t=NO, c=NO)); bline(b, *B8)
    elif n == "終わり":                                  # 終わり: G のまま、全員で打って止める
        lo, hi = G2.low_shape("G", with_third=True), G2.triad("G", TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5)))
        pat = ("D--U--D---D-D---", "D--U--D---D-D---", "D--U--D---D-D-D-", "D---------------")[i]
        SL.bar(b, pat, lo, feel=16); SR.bar(b, pat, hi, feel=16)
        put_bar(D, b, dict(k=pat.replace("U", "X").replace("D", "X").replace("-", "."), s=pat.replace("U", "X").replace("D", "X").replace("-", "."), h=NO, t=NO, c=("C" + "." * 15) if i in (0, 3) else NO))
        BASS.bar(b, " ".join((f"G1:{0.25 * (len(x) + 1):g}" if True else "") for x in _re.split("[DU]", pat[1:])) if i < 3 else "G1:4!")
    if MORE:
        cp = sorted(voice(S.chords[b], 72, 4))
        if kd in ("chorus", "pre") or (n == "前奏" and i >= 2):                         # ① 16分で和音を上下する
            seq = (cp + cp[::-1][1:-1]) * 4; ARPS.bar(b, " ".join(f"{N(m)}:0.25" for m in seq[:16]))
        if kd == "chorus": held(SAW, b, 64, "?:4")                                    # ② サビの壁
        if kd == "chorus" and i % 4 == 3 or (kd == "pre" and i >= L - 3 and not last):  # ③ ブラスの打ち（裏で2回）
            held(BRS, b, 67, "R:2.5 ?:0.25 R:0.25 ?:0.5 R:0.5")
        if kd == "chorus" and i % 4 == 0 or n == "落ち" and i == 0:                      # ④ ベルの合図
            BEL.bar(b, f"{N(cp[-1] + 12 if cp[-1] < 80 else cp[-1])}:1 {N(cp[-2] + 12 if cp[-2] < 80 else cp[-2])}:1 R:2")
        if kd == "chorus" or n == "前奏" and i >= 2: SUB.bar(b, f"{N(low_root(S.chords[b], 24))}:4")   # ⑤ サビの下を支える
        if (kd == "pre" and i == L - 2) or (n == "間" and i == L - 1) or (n == "前奏" and i == 1): CYM.bar(b, "R:2 C4:2")   # ⑥ 次の場面の頭に山
        if kd == "chorus" and i >= 8 or n == "落ち" and i >= 2: CLP.bar(b, "R:1 B4:1 R:1 B4:1")   # ⑦ 2拍・4拍の手拍子
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: 人間の打ち込み（10/11 3:02 後半）の形を土台に作り直した疾走ロック（インスト）。130・ロ短調。楽器は元と同じ（主役のシンセ・歪みギター loudrock・ベース bassSplit・ドラム）＋目立たないピアノと広がり。")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path); SL.velocity(js); SR.velocity(js); save(path, js)
final_gain(path, {"前奏": 1.4, "A1": 0.8, "B1": 1.1, "サビ1": 1.7, "間奏": 1.4, "A2": 0.9, "B2": 1.2, "サビ2": 2.0, "間": 1.3, "落ち": 1.6, "サビ3": 2.3, "終わり": 2.0})
scene_gain(path, S, {"A1": 0.85, "B1": 1.0, "サビ1": 1.2, "間奏": 1.1, "A2": 0.9, "B2": 1.05, "サビ2": 1.25, "間": 0.85, "落ち": 1.2, "サビ3": 1.35, "終わり": 1.2},
           only=lambda p: "主役" in p["role"])
js = load(path); js["human"] = 0.35; js["guitarWobble"] = False; js["diGuitar"] = "emily"; js["swing16"] = 0.0; js["grooveFeel"] = "tight"
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
# ミックスダウン（dB）: v1 のサビ2 を mixdown.py --json で測った。主役が伴奏より中域で +11.4dB と強すぎ → -3。
#   ベースがドラムより -5.3dB で小さい → +4（アンプを通るので効きは半分ほど）。v1 は音割れ 26 点 → ギターもさらに -1
MIXDB = {"Lギター": -4, "Rギター": -4, "主役（": -3, "指弾き": 4, "主役の重ね": -6,
         "①": -2, "②": -2, "④": -2, "（刻み）": -1}   # v5: 音源を増やした版は高音が +3.3dB・音割れ 20 点 → 足した高い音を -2dB、刻みを -1dB
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用。疾走感: 前に出る・短く切る）
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    # v3vo（人間「テトの声が聞きにくい」）: 伴奏の volume は強さ（ベロシティ）でシンセにはほとんど効かないので、gainDb で下げる。
    #   声と同じ高さ帯（1〜3kHz）を占めるリードとギターを、歌の場面だけでなく曲全体で引く。歌の大きさ vocalLevel も上げる
    js = load(path)
    for p_ in js["parts"]:
        r_ = p_["role"]; g_ = -1.5
        if "主役" in r_: g_ = -6                                   # リードは歌の1オクターブ上で一緒に鳴る → 6dB 下げて、歌の後ろに
        elif "ギター" in r_:
            g_ = -2.5; p_["fx"] = p_.get("fx", []) + [{"type": "eq", "low": 0, "mid": -3, "midHz": 2200, "high": 0}]   # 声の帯域を空ける
        elif r_[:1] in "①②③④": g_ = -3
        p_["gainDb"] = round(p_.get("gainDb", 0) + g_, 2)
    js["vocalLevel"] = round(js.get("vocalLevel", 0.6) * (1.15 if SMOOTH else 1.4), 2)   # v6（人間「テトの声でかいかも」）: 0.84 → 0.69        # 0.6 → 0.84（+3dB ほど。声を大きくしすぎない）
    save(path, js)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if FLOW and x["prev"] is not None and abs(x["midi"] - x["prev"]) >= 5:     # 大きく動く所は、すべるようにつなぐ（上はしゃくり、下は落とす）
            mk += "/" if x["midi"] > x["prev"] else "\\"
        if k == "verse":                                     # A: 走りながら。拍の頭は押し、裏の短い音は弱く。のばす音はゆらさず前へ
            if x["pos"] % 1 == 0 and L_ <= 1: mk += "!"
            elif x["pos"] % 1 and not FLOW: mk += "?"
        elif k == "pre":                                     # B: 長い音（E をのばす所）はしゃくって、ゆらす
            if L_ >= 1.5 and up: mk += "/"
            if L_ >= 2: mk += "~"
        elif k in ("chorus", "break"):                       # サビ: A から D へ落ちる所は強く入って落とす、跳ぶ音はしゃくる、終わりののばしはゆらす
            if L_ >= 0.75 and x["prev"] is not None and x["midi"] >= x["prev"] + 3: mk += "!/"
            elif x["head"]: mk += "!"
            elif L_ <= 0.25: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
            elif x["prev"] is not None and x["midi"] <= x["prev"] - 5: mk += "\\"
        if FLOW: mk = mk.replace("//", "/").replace("\\\\", "\\")
        return mk
    remark(path, S, tune)
    # 音源を増やした版（MORE）: 音が厚いぶん、サビのしゃくりとビブラートを少し深くして、歌を前に出す
    vocal_polish(path, S, {"verse": 6, "pre": 12, "chorus": 22 if MORE else 18, "break": 14, "bridge": 10, "outro": 10, "intro": 8, "solo": 8},
                 scoop=0.13 if MORE else 0.1, slash=0.4 if MORE else 0.35, vib_min_beats=1.5, vib_start=0.42 if MORE else 0.45, auto=0.5, breaths=0.0, head_fade=0.04)
    base = {"verse": -0.06, "pre": 0.02, "chorus": 0.18 if MORE else 0.14, "break": 0.08}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ == "pre" else 0.06)
            dyn += [[st, base[k_] + lift - 0.05], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    harmony(path, S, [("サビ3", 0, 32, Key("B", "minor", 4))], steps=2, vol=0.3)
    sing_ends(path, S, human=0.4)
    js = load(path)
    for v in js.get("vocals", []):
        v["debreath"] = 0.5; v["softCons"] = 0.0
        if FLOW: v["legato"] = 0.35; v["glide"] = 1.1                 # 音と音をなめらかにつなぐ
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
