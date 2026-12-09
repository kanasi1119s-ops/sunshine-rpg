"""CC03〜CC12（キュートコアの10曲・下書きの音の版）の縦長の音楽動画（1080×1920・30fps）。2026-12-03
人間「co06をインスト曲動画で作成お願いします。画像はこれを使って。いつも作ってるやつに似た感じで、新しいバージョンで使って」
  → 同日「最新の10曲も全部動画にしようか。画像は同じので。他は全部部分部分変えて。」
・絵は人間がくれた4枚（線画・黒地のシール・霧の雨の町・額に入れた絵）を10曲ぜんぶで使う（すかしの絵は市松もようが焼きこまれているので使わない）
・いつもの白い計器の画面（SC12・CC02 と同じ作り方）。曲ごとに次を変える:
  配置（5種類＋左右反転）／色／背景の地紋／物語の計器（曲ごとに3つ）／雨の記録・巻き紙・楽器の強さ・下の段のグラフの種類／
  窓にかかる効果（雨・泡・ほこり・網点・歯車・紙・流れ星・サイレン・音符・ねむけ）／窓の色の変え方／場面の変わり目の切りかえ方／大きな言葉
・つぶれた（ビットクラッシュの）音が鳴る所は、曲ごとの色で画面が光る
使い方: python3 cc_mv.py <CC03…CC12> <出力.mp4> [<確認用の秒,秒,…>]
  環境変数 IV_START / IV_END＝この範囲だけ書き出す。IV_NOAUDIO=1 で音なし"""
import json, re, subprocess, sys, os, math
import numpy as np, librosa, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc_mv_songs import SONGS

CODE = sys.argv[1]; OUT = sys.argv[2]; STILLS = sys.argv[3].split(",") if len(sys.argv) > 3 and sys.argv[3] else None
START = float(os.environ.get("IV_START", 0)); END = float(os.environ.get("IV_END", 0)) or None; NOAUDIO = os.environ.get("IV_NOAUDIO") == "1"
C = SONGS[CODE]
SONG = C["mp3"]; JS = C["json"]
UP = "/mnt/user-data/uploads/"
IMG_LINE = UP + "a0cd87d8-image.jpg"; IMG_STK = UP + "e8cc6c78-image.jpg"; IMG_SCN = UP + "7703469f-image.jpg"; IMG_PRT = UP + "bc7316d5-image.jpg"
W, H, FPS = 1080, 1920, 30
song = json.load(open(JS)); BPM = song["bpm"]; BEATS = song["beats"]; BP = 60 / BPM
if C.get("vocal_main") and song.get("vocals"):                     # 歌の曲（MN01〜）: テトの歌を主旋律として読む
    song["parts"].insert(0, {"role": "歌（重音テト）", "instrument": "vocal", "notes": " ".join(":".join(x.split(":")[:2]) for x in song["vocals"][0]["notes"].split())})
allsec = json.load(open(JS + ".secs")); secs = [s for s in allsec if not s["name"].startswith("_")]
SEC_T = [s["t"] for s in secs]; NM = [s["name"] for s in secs]; CHORDS = song["chords"].split()
# 拍 → 秒: 場面の秒（secs）を手がかりにする（終わりでテンポが落ちる曲もずれない）
SB = np.array([s["bar"] for s in allsec], float); ST_ = np.array([s["t"] for s in allsec], float)
def b2t(beat):
    bf = beat / BEATS
    if bf <= SB[-1]: return float(np.interp(bf, SB, ST_))
    return float(ST_[-1] + (bf - SB[-1]) * BEATS * BP)
def t2bar(t):
    if t <= ST_[-1]: return float(np.interp(t, ST_, SB))
    return float(SB[-1] + (t - ST_[-1]) / (BEATS * BP))
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
JPM = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"; JPB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"; SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc"
FC = {}
def f(p, s, i=0):
    k = (p, s, i)
    if k not in FC: FC[k] = ImageFont.truetype(p, s, index=i)
    return FC[k]
fS = f(MONO, 15); fXS = f(MONO, 12)
WORDFONT = {"sans": SANSB, "mono": MONOB, "serif": SERIF, "jp": JPB}[C.get("wordfont", "sans")]
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
PCN = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
def midi(s):
    m = re.search(r"([A-G])([#b]?)(-?\d)", s)
    return 12 * (int(m[3]) + 1) + NOTE[m[1]] + (1 if m[2] == "#" else -1 if m[2] == "b" else 0) if m else None
SEC_N = [C["en"].get(x, x) for x in NM]
def lerp(a, b, k): k = min(1, max(0, k)); return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))

# ---------------- 音 ----------------
y, sr = librosa.load(SONG, sr=22050); DUR = len(y) / sr
N = int(DUR * FPS); HOP = sr // 60
st = np.abs(librosa.stft(y, n_fft=2048, hop_length=HOP)); fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
NB = 40; edges = np.geomspace(40, 12000, NB + 1)
BARS = np.stack([st[(fr >= edges[i]) & (fr < max(edges[i + 1], edges[i] + 11))].mean(0) for i in range(NB)])
BARS = 20 * np.log10(np.nan_to_num(BARS) + 1e-6); BARS = np.clip((BARS - np.percentile(BARS, 5)) / (np.percentile(BARS, 99.5) - np.percentile(BARS, 5)), 0, 1)
CHROMA = librosa.feature.chroma_stft(S=st ** 2, sr=sr); CHROMA = CHROMA / (CHROMA.max(0, keepdims=True) + 1e-6)
del st
RMS = librosa.feature.rms(y=y, hop_length=HOP)[0]; RMS = RMS / RMS.max(); RSM = np.convolve(RMS, np.ones(45) / 45, mode="same")
YW = y[::2].copy()                                                                                     # 波形（スコープ用）
def col_at(t): return max(0, min(int(t * 60), len(RMS) - 1))
DRUMS = ("kick", "snare", "hihat", "tom", "crash")
CRUSHK = ("ビットクラッシュ",)
GEN = [("FM EP", ("FM の電子ピアノ",)), ("DX CUT", ("DX の電子ピアノ（16分",)), ("DX", ("DX",)), ("PIANO", ("ピアノ",)), ("GUITAR", ("ギター",)), ("PAD", ("パッド",)),
       ("BASS", ("ベース",)), ("SAW", ("スーパーソウ",)), ("SYNTH", ("シンセ", "ベル", "グロッケン", "矩形波", "サイレン", "正弦波", "オルゴール")), ("FX", ("効果音",))]
def gkey(p):
    r = p["role"]
    if any(k in r for k in C["main"]): return "MAIN"
    if any(k in r for k in C["ans"]): return "ANSWER"
    if any(k in r for k in C["sp"]): return "SPECIAL"
    if any(k in r for k in CRUSHK): return "CRUSH"
    if p["instrument"] in DRUMS: return "DRUMS"
    for g, ks in GEN:
        if any(k in r for k in ks): return g
    return "FX"
ORDERG = ["MAIN", "ANSWER", "SPECIAL"] + [g for g, _ in GEN] + ["CRUSH", "DRUMS"]
present = []
for p in song["parts"]:
    g = gkey(p)
    if g not in present: present.append(g)
GR = [g for g in ORDERG if g in present]; GI = {g: i for i, g in enumerate(GR)}
LV = np.zeros((len(GR), N + 40)); EV = {g: [] for g in GR}; NOTES = {g: [] for g in GR}; KICK = []; SNARE = []; HAT = []
def hit(g, s0, s1, strong=1.0):
    i0 = int(s0 * FPS); i1 = int(s1 * FPS)
    for i in range(max(0, i0), min(N + 39, i1 + 8)):
        k = (i - i0) / FPS; v = ((np.exp(-k / 0.3) * 0.6 + 0.4) if i <= i1 else 0.4 * np.exp(-(i - i1) / 3)) * strong; LV[g, i] = max(LV[g, i], v)
for p in song["parts"]:
    gk = gkey(p); g = GI[gk]; ins = p["instrument"]
    if p["notes"].startswith("g:"):
        for k, c in enumerate(p["notes"][2:]):
            if c in "xXoO":
                t0 = b2t(k / 4); hit(g, t0, b2t(k / 4 + 0.25), 1.0 if c in "XO" else 0.7)
                if c in "xX" and ins == "kick": KICK.append(t0)
                if c in "xX" and ins == "snare": SNARE.append(t0)
                if ins == "hihat": HAT.append(t0)
        continue
    b = 0.0
    for tk in p["notes"].split():
        mm = re.match(r"([^:]+):([0-9.]+)", tk)
        if not mm: continue
        nm, d = mm[1], float(mm[2])
        if not nm.startswith("R"):
            t0 = b2t(b); t1 = b2t(b + d); hit(g, t0, t1); EV[gk].append(t0)
            if ins == "kick" and gk == "DRUMS": KICK.append(t0)
            if ins == "snare" and gk == "DRUMS": SNARE.append(t0)
            pm = midi(nm)
            if pm and ins not in DRUMS: NOTES[gk].append((t0, t1, pm))
        b += d
for g in GR: NOTES[g].sort(); EV[g] = np.array(sorted(set(round(x, 3) for x in EV[g])))
KICK = np.array(sorted(KICK)); SNARE = np.array(sorted(SNARE)); HAT = np.array(sorted(HAT))
E0 = np.array([])
CR = EV.get("CRUSH", E0); SPV = EV.get("SPECIAL", E0); MAINN = NOTES.get("MAIN", []); ANSN = NOTES.get("ANSWER", []); SPN = NOTES.get("SPECIAL", [])
if not MAINN:
    for g in ("FM EP", "PIANO", "DX"):
        if NOTES.get(g): MAINN = NOTES[g]; break
def env(arr, t, tau):
    if len(arr) == 0: return 0.0
    k = np.searchsorted(arr, t, "right") - 1
    return math.exp(-(t - arr[k]) / tau) if k >= 0 else 0.0
def count(arr, t): return int(np.searchsorted(arr, t, "right"))
def chord_at(t): return CHORDS[min(max(0, int(t2bar(t))), len(CHORDS) - 1)]
def sec_at(t): return max(0, int(np.searchsorted(SEC_T, t, "right")) - 1)
def note_at(lst, t):
    for s_, e_, p_ in lst:
        if s_ <= t < e_: return p_
    return None
# 主旋律の高さ（毎コマ・ゆっくり追う）
PIT = np.full(N + 2, 72.0); cs = np.array([c[0] for c in MAINN]) if MAINN else np.array([0.0]); cp = np.array([c[2] for c in MAINN]) if MAINN else np.array([72])
for n in range(N + 2):
    k = np.searchsorted(cs, n / FPS, "right") - 1
    if k >= 0: PIT[n] = cp[k]
PSM = PIT.copy()
for n in range(1, N + 2): PSM[n] = PSM[n - 1] + (PIT[n] - PSM[n - 1]) * 0.05
PLO, PHI = float(np.percentile(cp, 3)) - 2, float(np.percentile(cp, 97)) + 2
# 効果の強さ（毎コマ）: 場面ごとの値×曲の大きさ
FXL = np.zeros(N + 2); WARM = np.zeros(N + 2)
for n in range(N + 2):
    t = n / FPS; nm = NM[sec_at(t)]; base_v = C["fxsec"].get(nm, 0.5); FXL[n] = base_v * (0.55 + 0.45 * float(RSM[col_at(t)])); WARM[n] = C.get("warmsec", {}).get(nm, 0)
for n in range(1, N + 2): FXL[n] = FXL[n - 1] + (FXL[n] - FXL[n - 1]) * 0.04; WARM[n] = WARM[n - 1] + (WARM[n] - WARM[n - 1]) * 0.02
FXCUM = np.cumsum(FXL) / max(1e-6, FXL.sum())

# ---------------- 絵 ----------------
def load(p): return Image.open(p).convert("RGB")
SCN = load(IMG_SCN).filter(ImageFilter.UnsharpMask(radius=1.6, percent=50, threshold=2)); LINE = load(IMG_LINE); PRT = load(IMG_PRT)
def make_sticker():
    """黒地のシールの絵から、外側の黒だけを消す（ふちの外とつながった黒＋電線のすきまの黒）。髪や服の黒は白いふちの内側なので残る"""
    a = cv2.imread(IMG_STK); dark = (a.max(2) < 46).astype(np.uint8)
    n, lab, stt, _ = cv2.connectedComponentsWithStats(dark, connectivity=4)
    bg = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    for i in range(1, n):
        x, y_, w_, h_, ar = stt[i]
        if y_ + h_ < 600 and ar > 150: bg.add(i)
    al = cv2.GaussianBlur(np.where(np.isin(lab, list(bg)), 0, 255).astype(np.uint8), (3, 3), 0)
    im = Image.fromarray(np.dstack([cv2.cvtColor(a, cv2.COLOR_BGR2RGB), al])); return im.crop(im.getbbox())
STK = make_sticker()
STK_SH = Image.new("RGBA", STK.size, (0, 0, 0, 0)); STK_SH.putalpha(STK.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 70 // 255))
small = np.asarray(SCN.resize((80, 120))).reshape(-1, 3).astype(np.float32)
_, lab_, cent = cv2.kmeans(small, 8, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 4, cv2.KMEANS_PP_CENTERS)
PAL = [tuple(int(v) for v in c) for c in cent[np.argsort([-(lab_ == i).sum() for i in range(8)])]]

# ---------------- 色と配置 ----------------
P = dict(page=(246, 248, 250), card=(255, 255, 255), ink=(26, 30, 38), sub=(128, 136, 150), line=(204, 210, 220), grid=(236, 240, 245))
P.update(C["pal"])                                                                                     # acc（枠と主な色）・hot（主旋律）・ans（こたえる音）・soft・flash
M = 44
LAY = {"A": dict(WIN=(440, 196, 1036, 1150), G1=(44, 196, 416, 600), G2=(44, 624, 416, 900), G3=(44, 924, 416, 1150), LOG=(44, 1174, 1036, 1330),
                 ROLL=(44, 1354, 640, 1600), MIX=(664, 1354, 1036, 1600), BOT=(44, 1624, 1036, 1836)),
       "C": dict(WIN=(44, 196, 1036, 960), G1=(44, 984, 364, 1290), G2=(380, 984, 700, 1290), G3=(716, 984, 1036, 1290), LOG=(44, 1314, 1036, 1440),
                 ROLL=(44, 1464, 640, 1650), MIX=(664, 1464, 1036, 1650), BOT=(44, 1674, 1036, 1836)),
       "D": dict(WIN=(420, 196, 1036, 1000), G1=(44, 196, 396, 1000), G2=(44, 1024, 530, 1250), G3=(554, 1024, 1036, 1250), LOG=(44, 1274, 1036, 1400),
                 ROLL=(44, 1424, 1036, 1620), BOT=(44, 1644, 1036, 1836)),
       "E": dict(WIN=(44, 196, 700, 1060), G1=(724, 196, 1036, 620), G2=(724, 644, 1036, 1060), G3=(44, 1084, 1036, 1250), LOG=(44, 1274, 1036, 1400),
                 ROLL=(44, 1424, 520, 1620), MIX=(544, 1424, 1036, 1620), BOT=(44, 1644, 1036, 1836))}
L = dict(LAY[C["layout"]])
if C.get("mirror"): L = {k: (W - b[2], b[1], W - b[0], b[3]) for k, b in L.items()}
PANELS = []
def frame_box(d, b, label, sub):
    x0, y0, x1, y1 = b; Cc = 14; style = C.get("box", "cut")
    if style == "round": d.rounded_rectangle(b, 16, fill=P["card"], outline=P["line"], width=2)
    elif style == "square": d.rectangle(b, fill=P["card"], outline=P["line"], width=2); d.rectangle((x0, y0, x1, y0 + 4), fill=P["acc"])
    else:
        d.polygon([(x0 + Cc, y0), (x1, y0), (x1, y1 - Cc), (x1 - Cc, y1), (x0, y1), (x0, y0 + Cc)], fill=P["card"], outline=P["line"])
        d.line((x0 - 4, y0 + Cc, x0 + Cc, y0 - 4), fill=P["acc"], width=3); d.line((x1 + 4, y1 - Cc, x1 - Cc, y1 + 4), fill=P["acc"], width=3)
    tw = int(d.textlength(label, font=fS)) + 22
    if C.get("label", "fill") == "fill": d.rectangle((x0 + Cc + 6, y0 + 8, x0 + Cc + 6 + tw, y0 + 30), fill=P["acc"]); d.text((x0 + Cc + 17, y0 + 11), label, font=fS, fill=(255, 255, 255))
    else: d.rectangle((x0 + Cc + 6, y0 + 8, x0 + Cc + 6 + tw, y0 + 30), outline=P["acc"], width=2); d.text((x0 + Cc + 17, y0 + 11), label, font=fS, fill=P["acc"])
    if sub: d.text((x1 - 16, y0 + 12), sub, font=fXS, fill=P["sub"], anchor="ra")
    PANELS.append((b, tw))
base = Image.new("RGB", (W, H), P["page"]); d = ImageDraw.Draw(base)
bgp = C.get("bgpat", "v")
if bgp == "v":
    for xx in range(0, W, 24): d.line((xx, 0, xx, H), fill=lerp(P["page"], P["line"], 0.25))
elif bgp == "h":
    for yy in range(0, H, 24): d.line((0, yy, W, yy), fill=lerp(P["page"], P["line"], 0.25))
elif bgp == "dots":
    for yy in range(0, H, 22):
        for xx in range(0, W, 22): d.point((xx, yy), fill=lerp(P["page"], P["sub"], 0.5))
elif bgp == "diag":
    for k in range(-H, W, 28): d.line((k, 0, k + H, H), fill=lerp(P["page"], P["line"], 0.22))
elif bgp == "grid":
    for xx in range(0, W, 48): d.line((xx, 0, xx, H), fill=lerp(P["page"], P["line"], 0.25))
    for yy in range(0, H, 48): d.line((0, yy, W, yy), fill=lerp(P["page"], P["line"], 0.25))
d.text((M, 62), C["title_en"], font=f(MONOB, 42 if len(C["title_en"]) < 24 else 36), fill=P["ink"])
d.text((M + 2, 116), f"{C['title_jp']}  ·  {CODE}  ·  {C.get('kind_jp', 'インスト')}", font=f(JPM, 20), fill=P["hot"])
d.text((M + 2, 146), C["tech"], font=fXS, fill=P["sub"])
LBL = C["labels"]
frame_box(d, L["WIN"], LBL["WIN"], ""); frame_box(d, L["G1"], LBL["G1"], ""); frame_box(d, L["G2"], LBL["G2"], ""); frame_box(d, L["G3"], LBL["G3"], "")
frame_box(d, L["LOG"], LBL.get("LOG", "STORY LOG / WHOLE SONG"), ""); frame_box(d, L["ROLL"], LBL.get("ROLL", "MELODY ROLL"), "2 BARS")
if "MIX" in L: frame_box(d, L["MIX"], "LAYERS", f"{len(GR)} CH")
frame_box(d, L["BOT"], LBL.get("BOT", "SPECTRUM"), "40 Hz - 12 kHz")
WX0, WY0, WX1, WY1 = L["WIN"][0] + 12, L["WIN"][1] + 42, L["WIN"][2] - 12, L["WIN"][3] - 14; ww, wh = WX1 - WX0, WY1 - WY0
# 記録（曲全体）
LGb = L["LOG"]; LX0, LX1, LY0, LY1 = LGb[0] + 24, LGb[2] - 24, LGb[1] + 50, LGb[3] - 32
def lx(t): return LX0 + (LX1 - LX0) * t / DUR
NSL = 160; SLV = [float(FXL[int(i * N / NSL):int((i + 1) * N / NSL) + 1].mean()) for i in range(NSL)]; SLR = [float(RSM[col_at((i + 0.5) * DUR / NSL)]) for i in range(NSL)]
LOGK = C.get("log", "bars")
def draw_log(dd, tnow):
    done = lambda i: (i + 0.5) * DUR / NSL <= tnow
    if LOGK == "bars":
        for i in range(NSL):
            x0 = LX0 + (LX1 - LX0) * i / NSL + 1; x1 = LX0 + (LX1 - LX0) * (i + 1) / NSL - 1; hh = 3 + (LY1 - LY0 - 3) * min(1, SLV[i] / 0.85)
            dd.rectangle((x0, LY1 - hh, x1, LY1), fill=P["acc"] if done(i) else lerp(P["card"], P["acc"], 0.25))
    elif LOGK == "line":
        pts = [(LX0 + (LX1 - LX0) * i / (NSL - 1), LY1 - (LY1 - LY0) * SLR[i]) for i in range(NSL)]
        k = sum(1 for i in range(NSL) if done(i))
        if k > 1: dd.polygon(pts[:k] + [(pts[k - 1][0], LY1), (LX0, LY1)], fill=lerp(P["card"], P["acc"], 0.3))
        dd.line(pts, fill=lerp(P["card"], P["acc"], 0.45), width=2)
        if k > 1: dd.line(pts[:k], fill=P["acc"], width=3)
    elif LOGK == "blocks":
        for j, tj in enumerate(SEC_T):
            t1 = SEC_T[j + 1] if j + 1 < len(SEC_T) else DUR; x0 = lx(tj) + 1; x1 = lx(t1) - 1; v = C["fxsec"].get(NM[j], 0.5)
            fill = lerp(P["card"], P["acc"], 0.15 + 0.6 * v) if t1 <= tnow else P["card"]
            dd.rectangle((x0, LY0 + (1 - v) * 30, x1, LY1), fill=fill, outline=P["line"])
            if tj <= tnow < t1: dd.rectangle((x0, LY0 + (1 - v) * 30, x0 + (x1 - x0) * (tnow - tj) / max(1e-3, t1 - tj), LY1), fill=lerp(P["card"], P["hot"], 0.5))
    elif LOGK == "dots":
        for i in range(NSL // 2):
            v = SLV[2 * i]; x = LX0 + (LX1 - LX0) * (i + 0.5) / (NSL // 2)
            for q in range(5):
                on = v > q * 0.18; yy = LY1 - 6 - q * (LY1 - LY0 - 6) / 5
                c = (P["acc"] if done(2 * i) else lerp(P["card"], P["acc"], 0.3)) if on else P["grid"]
                dd.ellipse((x - 3, yy - 3, x + 3, yy + 3), fill=c)
draw_log(d, -1)
for j, tj in enumerate(SEC_T):
    x = lx(tj); d.line((x, LY0 - 6, x, LY1 + 4), fill=P["line"])
    if j % 2 == 0: d.text((x + 3, LY1 + 6), SEC_N[j][:11], font=fXS, fill=P["sub"])
for tt in CR: d.polygon([(lx(tt), LY0 - 12), (lx(tt) + 5, LY0 - 4), (lx(tt) - 5, LY0 - 4)], fill=P["flash"])

# ---------------- 窓のショット ----------------
SPOTS = {"scene": {"all": (0.5, 0.5, 1.0), "face": (0.5, 0.42, 3.0), "girl": (0.5, 0.6, 1.6), "pole": (0.62, 0.22, 2.2), "wires": (0.28, 0.12, 2.0), "shoes": (0.45, 0.88, 2.8),
                   "bikes": (0.1, 0.62, 2.3), "street": (0.5, 0.86, 1.5), "building": (0.88, 0.36, 2.0), "bag": (0.66, 0.6, 2.7), "hands": (0.42, 0.67, 2.7), "drops": (0.66, 0.3, 3.2)},
         "line": {"all": (0.5, 0.5, 1.0), "face": (0.5, 0.42, 3.0), "girl": (0.5, 0.62, 1.6), "top": (0.55, 0.15, 1.9), "bag": (0.66, 0.6, 2.6)},
         "print": {"frame": (0.5, 0.5, 1.0), "face": (0.497, 0.21, 3.4), "girl": (0.49, 0.5, 1.5), "bikes": (0.37, 0.42, 2.6), "shoes": (0.5, 0.85, 2.6), "pole": (0.6, 0.4, 2.0)},
         "sticker": {"fit": (0.5, 0.5, 1.0)}}
SRCW = C["srcw"]                                                                                      # 絵の出やすさ（scene, line, print, sticker）
rng = np.random.default_rng(C["seed"]); SHOTS = []; t = 0.0
srcs = ["scene", "line", "print", "sticker"]; pw = np.array([SRCW[s] for s in srcs], float); pw /= pw.sum()
while t < DUR + 1:
    si = sec_at(t + 1e-3); nm = NM[si]
    lv = float(np.mean(RMS[col_at(t):col_at(t + BEATS * BP) + 1])) if col_at(t) < len(RMS) - 1 else 0
    BARL = BEATS * BP
    Ls = 2 * BARL if lv < 0.45 or nm in C.get("slow", ()) else BARL if lv < 0.72 else max(2 * BP, BARL / 2)
    nxt = SEC_T[si + 1] if si + 1 < len(SEC_T) else DUR + 5; first = abs(t - SEC_T[si]) < 1e-3
    if first and nm in C.get("first", {}): src, spot = C["first"][nm]
    else:
        src = srcs[int(rng.choice(4, p=pw))]; keys = list(SPOTS[src]); spot = keys[int(rng.integers(0, len(keys)))]
    if first: Ls = max(Ls, BARL)
    Ls = min(Ls, nxt - t) if nxt - t > 0.05 else Ls
    r = rng.random(); mp = C.get("monop", 0.24); zp = C.get("mosp", 0.2)
    eff = "mono" if r < mp else "mosaic" if r < mp + zp else "both" if r < mp + zp + 0.1 else ("tint" if rng.random() < C.get("tintp", 0.3) else None)
    if src == "line" and eff in ("mono", "tint"): eff = None
    SHOTS.append(dict(t0=t, t1=t + Ls, src=src, spot=spot, eff=eff, z=rng.uniform(1.0, 1.15), dz=rng.uniform(0.04, 0.18) * (1 if rng.random() < 0.6 else -1),
                      dx=rng.uniform(-0.05, 0.05), dy=rng.uniform(-0.04, 0.04)))
    t += Ls
SHT = np.array([s["t0"] for s in SHOTS])
def shot_at(t): return SHOTS[max(0, int(np.searchsorted(SHT, t, "right")) - 1)]
SRCIM = {"scene": SCN, "line": LINE, "print": PRT}
def crop_spot(sh, t, w, h, src=None):
    src = src or sh["src"]
    if src == "sticker": return sticker_card(sh, t, w, h)
    spot = sh["spot"] if sh["spot"] in SPOTS[src] else list(SPOTS[src])[0]
    im = SRCIM[src]; BW, BH = im.size
    u = (t - sh["t0"]) / max(1e-3, sh["t1"] - sh["t0"]); cx, cy, z0 = SPOTS[src][spot]; z = max(1.0, z0 * (sh["z"] + sh["dz"] * u))
    ar = w / h; cw = min(BW, BH * ar) / z; ch = cw / ar
    x0 = max(0, min(max(0, (cx + sh["dx"] * u) * BW - cw / 2), BW - cw)); y0 = max(0, min(max(0, (cy + sh["dy"] * u) * BH - ch / 2), BH - ch))
    return im.resize((w, h), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
def sticker_card(sh, t, w, h):
    """シール: 方眼の紙に、切り抜きを丸ごと（欠けずに）貼る"""
    u = (t - sh["t0"]) / max(1e-3, sh["t1"] - sh["t0"])
    bgc = lerp(P["grid"], P["soft"], 0.5); im = Image.new("RGB", (w, h), bgc); dd = ImageDraw.Draw(im)
    for xx in range(0, w, 28): dd.line((xx, 0, xx, h), fill=lerp(bgc, P["acc"], 0.16))
    for yy in range(0, h, 28): dd.line((0, yy, w, yy), fill=lerp(bgc, P["acc"], 0.16))
    s = min((w - 40) / STK.width, (h - 40) / STK.height) * (0.94 + 0.05 * u); sw, shh = int(STK.width * s), int(STK.height * s); bob = int(6 * env(KICK, t, 0.15))
    x = (w - sw) // 2; y0 = (h - shh) // 2
    b_ = im.convert("RGBA"); b_.alpha_composite(STK_SH.resize((sw, shh), Image.BILINEAR), (x + 8, y0 + 12 + bob)); b_.alpha_composite(STK.resize((sw, shh), Image.BICUBIC), (x, y0 - bob))
    return b_.convert("RGB")
def mosaic(im, bs):
    bs = max(2, int(bs)); w0, h0 = im.size; return im.resize((max(1, w0 // bs), max(1, h0 // bs)), Image.BILINEAR).resize((w0, h0), Image.NEAREST)
def mono(im): return ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1).convert("RGB")
TINT = C["tint"]                                                                                      # 窓の色の変え方（暗い所の色, 明るい所の色）
def tint(im): return ImageOps.colorize(ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1), TINT[0], TINT[1])

# ---------------- 窓にかかる効果（曲ごと）----------------
FR = np.random.default_rng(14); NP_ = 260
PX = FR.uniform(0, 1, NP_); PY = FR.uniform(0, 1, NP_); PS = FR.uniform(0.6, 1.4, NP_); PL = FR.uniform(0, 1, NP_); PORD = FR.permutation(NP_)
def overlay(im, n, t, beat):
    k = C["wfx"]; v = float(FXL[min(n, N)]); dd = ImageDraw.Draw(im, "RGBA"); w, h = im.size
    if k == "rain":
        cnt = int(NP_ * min(1, v)); spd = 900 + 900 * v
        for j in PORD[:cnt]:
            yy = ((PL[j] + t * spd * PS[j] / h) % 1.2 - 0.1) * h; xx = PX[j] * w - 0.06 * yy; Ln = (18 + 42 * PL[j]) * (0.6 + v)
            dd.line((xx, yy, xx + 0.06 * Ln, yy + Ln), fill=(255, 255, 255, int(70 + 90 * v)), width=1)
        for j in range(14 + int(30 * v)):
            xx = PX[j] * w; yy = ((PY[j] + (t * 0.03 * PS[j] if PL[j] > 0.6 else 0)) % 1) * h; br = 3 + 5 * PL[j]
            dd.ellipse((xx - br, yy - br, xx + br, yy + br * 1.15), fill=(255, 255, 255, 40), outline=(255, 255, 255, 120))
    elif k == "bubbles":
        for j in range(int(10 + 40 * v)):
            u = (PL[j] + t * 0.08 * PS[j]) % 1; xx = PX[j] * w + 30 * math.sin(t * PS[j] + j); yy = h * (1.05 - 1.15 * u); r = 10 + 34 * PY[j]
            pop = env(SNARE, t, 0.12) > 0.6 and j % 5 == 0
            if pop: r *= 1.3
            col = [(255, 170, 220), (160, 220, 255), (200, 255, 200), (255, 240, 160)][j % 4]
            dd.ellipse((xx - r, yy - r, xx + r, yy + r), outline=col + (200 if not pop else 90,), width=3)
            dd.arc((xx - r * 0.7, yy - r * 0.7, xx + r * 0.3, yy + r * 0.3), 200, 250, fill=(255, 255, 255, 230), width=3)
    elif k == "dust":
        for j in range(int(30 + 60 * v)):
            xx = (PX[j] * w + t * 12 * PS[j]) % w; yy = (PY[j] * h - t * 8 * PS[j]) % h; a = int(120 + 120 * math.sin(t * 3 * PS[j] + j))
            r = 1 + 2.5 * PL[j]; dd.ellipse((xx - r, yy - r, xx + r, yy + r), fill=P["soft"] + (max(0, a),))
        g = np.zeros((h, w), np.float32); yy_, xx_ = np.ogrid[0:h, 0:w]
        vig = Image.fromarray((np.clip(np.hypot((xx_ - w / 2) / (w / 2), (yy_ - h / 2) / (h / 2)) - 0.55, 0, 1) * 200).astype(np.uint8))
        im.paste(Image.new("RGB", im.size, (20, 16, 30)), (0, 0), vig)
    elif k == "halftone":
        s_ = 18; amp = 0.3 + 0.7 * env(KICK, t, 0.25)
        for yy in range(0, h, s_):
            for xx in range(((yy // s_) % 2) * s_ // 2, w, s_):
                r = (s_ / 2) * amp * (0.4 + 0.6 * ((xx + yy + t * 200) % 300) / 300) * v
                if r > 1: dd.ellipse((xx - r * 0.7, yy - r * 0.7, xx + r * 0.7, yy + r * 0.7), fill=P["hot"] + (55,))
    elif k == "gears":
        ang = (t / BP) * 2 * math.pi / BEATS
        for (gx, gy, R, nT, sgn) in ((w * 0.08, h * 0.08, 70, 7, 1), (w * 0.92, h * 0.9, 90, 9, -1), (w * 0.85, h * 0.12, 40, 7, -1)):
            pts = []
            for q in range(nT * 2):
                a = sgn * ang + q * math.pi / nT; rr_ = R if q % 2 == 0 else R * 0.8; pts.append((gx + rr_ * math.cos(a), gy + rr_ * math.sin(a)))
            dd.polygon(pts, fill=P["soft"] + (120,), outline=P["acc"] + (200,)); dd.ellipse((gx - R * 0.3, gy - R * 0.3, gx + R * 0.3, gy + R * 0.3), fill=(255, 255, 255, 140))
    elif k == "paper":
        for yy in range(40, h, 44): dd.line((0, yy, w, yy), fill=P["soft"] + (90,), width=1)
        dd.line((60, 0, 60, h), fill=P["hot"] + (110,), width=2)
        for j in range(3):
            u = (t * 0.05 + j / 3) % 1; dd.text((80, h * u), "・" * int(6 + 10 * PL[j]), font=f(JPM, 18), fill=P["acc"] + (90,))
    elif k == "snow":   # 2026-12-06 PO14: 降る雪。つぶれたスネア（ひび）の瞬間だけ、雪が一瞬横にふき飛ぶ
        gust = env(SPV, t, 0.25) if len(SPV) else 0
        for j in range(int(40 + 70 * v)):
            u = (PL[j] + t * 0.05 * (0.6 + PS[j])) % 1; xx = (PX[j] * w + 40 * math.sin(t * 0.7 * PS[j] + j) + 160 * gust * PY[j]) % w; yy = h * u
            r = 2 + 4 * PY[j]; dd.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 255, 255, int(150 + 90 * PL[j])))
    elif k == "glitch":   # 2026-12-09 U15-08c カチッとノイズの子: ペダルを踏んだ（つぶれた主役が鳴る）間だけ、窓が横にずれてノイズの粒がまじる。切った間は細い走査線だけ
        on = note_at(SPN, t) is not None; e = max(env(SPV, t, 0.3), 0.6 if on else 0.0) * max(v, 0.4)
        for yy in range(0, h, 6): dd.line((0, yy, w, yy), fill=(0, 0, 0, 14))
        if e > 0.05:
            r_ = np.random.default_rng(int(t * 24)); a_ = np.asarray(im)
            for q in range(int(3 + 9 * e)):
                y0_ = int(r_.uniform(0, h - 30)); hh = int(r_.uniform(6, 40)); dx = int(r_.uniform(-60, 60) * e)
                im.paste(Image.fromarray(np.roll(a_[y0_:y0_ + hh], dx, axis=1)), (0, y0_))
            dd = ImageDraw.Draw(im, "RGBA")
            for q in range(int(40 * e)):
                xx, yy = r_.uniform(0, w), r_.uniform(0, h); s_ = r_.integers(4, 14)
                dd.rectangle((xx, yy, xx + s_, yy + s_), fill=[P["hot"], P["ans"], (255, 255, 255), (40, 40, 60)][q % 4] + (int(200 * e),))
    elif k == "stars":
        for j in range(60):
            a = int(120 + 120 * math.sin(t * 2 * PS[j] + j)); dd.point((PX[j] * w, PY[j] * h * 0.7), fill=(255, 255, 240, max(0, a)))
        kk = count(SPV, t)
        for j in range(max(0, kk - 6), kk):
            age = t - SPV[j]
            if age < 1.2:
                r_ = np.random.default_rng(j); x0 = r_.uniform(0.2, 1.0) * w; y0 = r_.uniform(0, 0.4) * h; Lm = 260 * min(1, age / 0.3)
                x1 = x0 - Lm * 0.8; y1 = y0 + Lm * 0.6; a = int(255 * (1 - age / 1.2))
                dd.line((x0 - 0.8 * Lm * age / 1.2 * 2, y0 + 0.6 * Lm * age / 1.2 * 2, x1 - 0.8 * Lm * age / 1.2 * 2, y1 + 0.6 * Lm * age / 1.2 * 2), fill=(255, 250, 220, a), width=3)
    elif k == "siren":
        e = max(env(SPV, t, 0.4), 1.0 if note_at(SPN, t) is not None else 0.0) * max(v, 0.3)
        if e > 0.02:
            side = int(t * 4) % 2; c_ = (255, 60, 60) if side == 0 else (60, 120, 255)
            g = Image.new("L", im.size, 0); gd = ImageDraw.Draw(g)
            gd.rectangle((0 if side == 0 else w // 2, 0, w // 2 if side == 0 else w, h), fill=int(110 * e)); g = g.filter(ImageFilter.GaussianBlur(60))
            im.paste(Image.new("RGB", im.size, c_), (0, 0), g)
    elif k == "notes":
        gl = ["♪", "♫", "♩", "♬"]; kk = count(SPV, t)
        for j in range(max(0, kk - 10), kk):
            age = t - SPV[j]
            if age < 2.0:
                r_ = np.random.default_rng(j); x0 = r_.uniform(0.1, 0.9) * w; y0 = h * 0.85; xx = x0 + 120 * age * (1 if j % 2 else -1); yy = y0 - 380 * age + 60 * age * age
                dd.text((xx, yy), gl[j % 4], font=f("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 54), fill=P["hot"] + (int(255 * (1 - age / 2)),), stroke_width=3, stroke_fill=(255, 255, 255, int(200 * (1 - age / 2))))
    elif k == "sleep":
        a = np.asarray(im).astype(np.float32); gn = np.random.default_rng(int(t * 30)).normal(0, 9, a.shape[:2])[..., None]
        dim = 0.08 + 0.32 * (1 - v); a = a * (1 - dim) + np.array([30, 28, 60]) * dim + gn; im.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
        dd = ImageDraw.Draw(im, "RGBA")
        lid = max(0, 1 - v * 1.4) * 0.12                                                                # まぶた（顔をかくさないよう、うすくぼかす）
        for q in range(12):
            a_ = int(120 * (1 - q / 12)); y_ = h * lid * q / 12
            dd.rectangle((0, y_, w, y_ + h * lid / 12 + 1), fill=(10, 8, 20, a_)); dd.rectangle((0, h - y_ - h * lid / 12 - 1, w, h - y_), fill=(10, 8, 20, a_))
def big_word(im, word, age, w, h, r):
    if not word or age > 3.4: return
    fade = 1 if age < 2.8 else max(0, 1 - (age - 2.8) / 0.6)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(lay); pos = C.get("wordpos", 0.58)
    if word.startswith("@"):
        s = word[1:]; fs = 100 if len(s) < 4 else 84 if len(s) < 6 else 70; side = C.get("jpside", "left")
        x = 26 if side == "left" else w - 146; dd.rectangle((x - 26, 0, x + 120, h), fill=P["ink"] + (235,))
        n_ = min(len(s), int(age / 0.16) + 1)
        for i, ch in enumerate(s[:n_]): dd.text((x + 60, 110 + i * (fs + 10)), ch, font=f(JPB, fs), fill=(255, 255, 255), anchor="mt")
    else:
        lines = word.split("\n"); fs = 96
        while fs > 40 and max(dd.textlength(l, font=f(WORDFONT, fs)) for l in lines) > w - 90: fs -= 4
        vis = int(age / 0.06) + 1; used = 0
        for i, ln in enumerate(lines):
            part = ln[:max(0, vis - used)]; used += len(ln); yy = h * pos + i * (fs + 6); jx = int(r.integers(-4, 5)) if age < 0.4 else 0
            dd.text((42 + jx, yy), part, font=f(WORDFONT, fs), fill=(255, 255, 255), stroke_width=6, stroke_fill=P["ink"])
    if fade < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * fade)))
    im.alpha_composite(lay)
def window(t, beat, n):
    sh = shot_at(t); ek = env(KICK, t, 0.18); es = env(SNARE, t, 0.2); ec = env(CR, t, 0.14); r = np.random.default_rng(int(beat * 4) * 13 + 7)
    src = sh["src"]; eff = sh["eff"]; flash = ec > 0.35
    if flash:
        im = crop_spot(dict(sh, spot="all"), t, ww, wh, "line"); im = ImageOps.invert(im) if C.get("crushinv", True) else im; eff = None
    else: im = crop_spot(sh, t, ww, wh)
    if es > 0.6 and r.random() < 0.25 and src != "line" and not flash: eff = "mono" if eff is None else eff
    if eff in ("mono", "both"): im = mono(im)
    if eff == "tint": im = tint(im)
    if eff in ("mosaic", "both"): im = mosaic(im, 7 + 16 * ek)
    a = np.asarray(im).astype(np.int16)
    wk = float(WARM[min(n, N)])
    if wk > 0.01 and eff not in ("mono", "both") and not flash:
        gy, gx = np.mgrid[0:wh, 0:ww]; g = np.clip(1.2 - np.hypot(gx - ww, gy) / (1.1 * wh), 0, 1)[..., None] * wk
        a = a * (1 - 0.35 * g) + np.array(C.get("warmcol", (250, 190, 80))) * 0.35 * g + 14 * wk
    if ek > 0.3 or t - sh["t0"] < 0.2:
        s_ = int(2 + 8 * max(ek, math.exp(-(t - sh["t0"]) / 0.2))); o = a.copy(); o[..., 0] = np.roll(a[..., 0], s_, 1); o[..., 2] = np.roll(a[..., 2], -s_, 1); a = o
    if es > 0.3:
        for _ in range(int(r.integers(2, 5))):
            y0 = int(r.integers(0, wh - 30)); hh = int(r.integers(6, 34)); a[y0:y0 + hh] = np.roll(a[y0:y0 + hh], int(r.integers(-36, 36) * es), 1)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    overlay(im, n, t, beat); im = im.convert("RGBA")
    si = sec_at(t); nm = NM[si]; big_word(im, C["word"].get(nm), t - SEC_T[si], ww, wh, r)
    dd = ImageDraw.Draw(im)
    dd.text((22, 16), C["wclock"](t), font=f(MONOB, 24), fill=(255, 255, 255), stroke_width=2, stroke_fill=P["ink"])
    tag = {None: "COLOR", "mono": "MONO", "mosaic": "MOSAIC", "both": "MONO+MOSAIC", "tint": C.get("tintname", "TINT")}[eff] if not flash else "FLASH"
    dd.text((ww - 18, 20), f"{tag}  #{SHOTS.index(sh):03d}", font=f(MONOB, 16), fill=(255, 255, 255), anchor="ra", stroke_width=2, stroke_fill=P["ink"])
    dd.text((22, wh - 30), f"{sh['src'].upper()} / {sh['spot'].upper()}", font=f(MONOB, 16), fill=(255, 255, 255), stroke_width=2, stroke_fill=P["ink"])
    return im.convert("RGB")

# ---------------- 物語の計器（曲ごとに3つ）----------------
from cc_mv_gadgets import GADGETS
class Ctx: pass
X = Ctx(); X.P = P; X.f = f; X.fS = fS; X.fXS = fXS; X.MONOB = MONOB; X.JPM = JPM; X.JPB = JPB; X.lerp = lerp; X.env = env; X.count = count
X.KICK = KICK; X.SNARE = SNARE; X.HAT = HAT; X.CR = CR; X.SPV = SPV; X.EVM = EV.get("MAIN", E0); X.EVA = EV.get("ANSWER", E0); X.MAINN = MAINN; X.ANSN = ANSN; X.SPN = SPN
X.PSM = PSM; X.PIT = PIT; X.PLO = PLO; X.PHI = PHI; X.FXL = FXL; X.FXCUM = FXCUM; X.WARM = WARM; X.N = N; X.DUR = DUR; X.BP = BP; X.BEATS = BEATS; X.NM = NM; X.SEC_T = SEC_T; X.SEC_N = SEC_N
X.LV = LV; X.GR = GR; X.RSM = RSM; X.RMS = RMS; X.col_at = col_at; X.BARS = BARS; X.CHROMA = CHROMA; X.PAL = PAL; X.C = C; X.PCN = PCN; X.chord_at = chord_at; X.t2bar = t2bar
X.SPV2 = EV.get("FX", E0); X.note_at = note_at; X.np = np; X.math = math; X.Image = Image; X.ImageDraw = ImageDraw

# ---------------- 下の段・巻き紙・楽器の強さ ----------------
def draw_roll(d, t, bar):
    R = L["ROLL"]; rx0, rx1, ry0, ry1 = R[0] + 20, R[2] - 20, R[1] + 48, R[3] - 36; span = 2 * BEATS * BP; tl = t - span * 0.5
    allp = [p for _, _, p in MAINN + ANSN] or [60, 84]; lo, hi = min(allp) - 2, max(allp) + 2
    kind = C.get("roll", "roll")
    def yp(p): return ry1 - (min(hi, max(lo, p)) - lo) * (ry1 - ry0) / max(1, hi - lo)
    def xp(s): return rx0 + (s - tl) / span * (rx1 - rx0)
    if kind == "staff":
        for q in range(5): yy = ry0 + 14 + q * (ry1 - ry0 - 28) / 4; d.line((rx0, yy, rx1, yy), fill=P["sub"], width=2)
    else:
        for pp in range(int(lo), int(hi) + 1):
            if pp % 12 in (1, 3, 6, 8, 10) and kind == "roll": yy = yp(pp); d.rectangle((rx0, yy - 2, rx1, yy + 2), fill=P["grid"])
    cur = None
    for lst, col in ((MAINN, P["hot"]), (ANSN, P["ans"])):
        for s_, e_, p_ in lst:
            if e_ < tl or s_ > tl + span: continue
            x0 = max(rx0, xp(s_)); x1 = min(rx1, xp(e_)); yy = yp(p_); on = s_ <= t < e_
            if on and col == P["hot"]: cur = p_
            if kind == "roll":
                if on: d.rounded_rectangle((x0 - 3, yy - 9, max(x0 + 6, x1 + 2), yy + 9), 6, fill=lerp(P["card"], col, 0.35))
                d.rounded_rectangle((x0, yy - 5, max(x0 + 3, x1 - 1), yy + 5), 4, fill=col if (on or s_ <= t) else lerp(P["card"], col, 0.35))
            elif kind == "staff":
                rr_ = 8 if not on else 11; d.ellipse((x0 - rr_, yy - rr_ * 0.75, x0 + rr_, yy + rr_ * 0.75), fill=col if s_ <= t else P["card"], outline=col, width=2)
                d.line((x0 + rr_ - 1, yy, x0 + rr_ - 1, yy - 34), fill=col, width=2)
            else:
                rr_ = 4 + 6 * (on); d.ellipse((x0 - rr_, yy - rr_, x0 + rr_, yy + rr_), fill=col if s_ <= t else lerp(P["card"], col, 0.4))
    px = (rx0 + rx1) / 2; d.line((px, ry0, px, ry1), fill=P["ink"], width=2)
    nn_ = (PCN[cur % 12] + str(cur // 12 - 1)) if cur else "--"
    d.text((R[0] + 30, R[3] - 30), f"NOTE {nn_:>4}   CHORD {chord_at(t)}", font=fS, fill=P["ink"])
    d.rectangle((R[2] - 210, R[3] - 27, R[2] - 198, R[3] - 15), fill=P["hot"]); d.text((R[2] - 192, R[3] - 30), C.get("mainname", "MAIN"), font=fXS, fill=P["sub"])
    d.rectangle((R[2] - 120, R[3] - 27, R[2] - 108, R[3] - 15), fill=P["ans"]); d.text((R[2] - 102, R[3] - 30), "ANSWER", font=fXS, fill=P["sub"])
def draw_mix(d, n):
    if "MIX" not in L: return
    R = L["MIX"]; kind = C.get("mix", "seg")
    vals = [LV[g, min(n, LV.shape[1] - 1)] for g in range(len(GR))]
    def col(g): return P["hot"] if GR[g] == "MAIN" else P["ans"] if GR[g] == "ANSWER" else P["flash"] if GR[g] == "CRUSH" else lerp(P["acc"], PAL[g % 8], 0.35)
    if kind == "radar":
        cx, cy = (R[0] + R[2]) / 2, (R[1] + R[3]) / 2 + 16; rad = min(R[2] - R[0], R[3] - R[1] - 50) / 2 - 22; k = len(GR)
        for q in (0.33, 0.66, 1.0): d.polygon([(cx + rad * q * math.cos(2 * math.pi * i / k - math.pi / 2), cy + rad * q * math.sin(2 * math.pi * i / k - math.pi / 2)) for i in range(k)], outline=P["line"])
        pts = [(cx + rad * (0.08 + 0.92 * vals[i]) * math.cos(2 * math.pi * i / k - math.pi / 2), cy + rad * (0.08 + 0.92 * vals[i]) * math.sin(2 * math.pi * i / k - math.pi / 2)) for i in range(k)]
        d.polygon(pts, fill=P["soft"] + (160,), outline=P["acc"])
        for i in range(k):
            a = 2 * math.pi * i / k - math.pi / 2; d.text((cx + (rad + 12) * math.cos(a), cy + (rad + 12) * math.sin(a)), GR[i][:6], font=fXS, fill=P["sub"], anchor="mm")
    elif kind == "cols":
        x0, x1, y0, y1 = R[0] + 20, R[2] - 20, R[1] + 46, R[3] - 30; cw = (x1 - x0) / len(GR)
        for g in range(len(GR)):
            hh = (y1 - y0) * vals[g]; d.rectangle((x0 + g * cw + 3, y0, x0 + (g + 1) * cw - 3, y1), fill=P["grid"])
            d.rectangle((x0 + g * cw + 3, y1 - hh, x0 + (g + 1) * cw - 3, y1), fill=col(g)); d.text((x0 + (g + 0.5) * cw, y1 + 4), GR[g][:4], font=f(MONO, 10), fill=P["sub"], anchor="ma")
    else:
        ly0 = R[1] + 46; lh = (R[3] - 16 - ly0) / len(GR); bx0 = R[0] + 96; bx1 = R[2] - 24
        for g in range(len(GR)):
            yy = ly0 + g * lh; d.text((R[0] + 24, yy + 1), GR[g], font=fXS, fill=P["ink"]); d.rectangle((bx0, yy + 2, bx1, yy + lh - 2), fill=P["grid"])
            segs = 24
            for q in range(int(vals[g] * segs + 0.5)): d.rectangle((bx0 + (bx1 - bx0) * q / segs + 1, yy + 3, bx0 + (bx1 - bx0) * (q + 1) / segs - 2, yy + lh - 3), fill=col(g))
WFH = 0
def draw_bot(im, d, t, n):
    R = L["BOT"]; x0, x1, y0, y1 = R[0] + 24, R[2] - 24, R[1] + 46, R[3] - 16; kind = C.get("bot", "bars"); ci = col_at(t)
    if kind == "puddle":
        hy = y0 + (y1 - y0) * 0.52; d.rectangle((x0, hy, x1, y1), fill=lerp(P["card"], P["soft"], 0.6)); bw = (x1 - x0) / NB
        for k_ in range(NB):
            v = float(BARS[k_, ci]); hh = v * (hy - y0 - 4); a0 = x0 + k_ * bw + 2; a1 = x0 + (k_ + 1) * bw - 2; c = lerp(P["acc"], P["hot"], max(0, v - 0.55) * 2)
            d.rectangle((a0, hy - hh, a1, hy), fill=c); wob = 3 * math.sin(t * 5 + k_ * 0.7); d.rectangle((a0 + wob, hy + 2, a1 + wob, hy + 2 + hh * 0.55), fill=lerp(c, (255, 255, 255), 0.55))
        d.line((x0, hy, x1, hy), fill=P["acc"], width=2)
    elif kind == "mirror":
        cxm = (x0 + x1) / 2
        for k_ in range(NB // 2):
            v = float(BARS[2 * k_:2 * k_ + 2, ci].mean()); yy = y1 - k_ * (y1 - y0) / (NB // 2); Lx = v * (x1 - x0) / 2
            d.line((cxm - Lx, yy, cxm + Lx, yy), fill=lerp(P["soft"], P["acc"], v), width=3)
    elif kind == "waterfall":
        cols = 200; i0 = max(0, ci - cols * 2); arr = BARS[:, i0:ci + 1:2]
        if arr.shape[1] < cols: arr = np.concatenate([np.zeros((NB, cols - arr.shape[1])), arr], 1)
        a = arr[::-1]; c0 = np.array(P["card"], float); c1 = np.array(P["acc"], float); c2 = np.array(P["hot"], float)
        rgb = c0 + (c1 - c0) * np.clip(a * 1.4, 0, 1)[..., None]; rgb = rgb + (c2 - rgb) * np.clip(a - 0.7, 0, 1)[..., None] * 2
        img = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).resize((int(x1 - x0), int(y1 - y0)), Image.NEAREST); im.paste(img, (int(x0), int(y0)))
    elif kind == "scope":
        i = int(t * sr / 2); seg = YW[max(0, i - 1400):i + 1400]
        if len(seg) > 10:
            xs = np.linspace(x0, x1, 300); ys = (y0 + y1) / 2 - seg[np.linspace(0, len(seg) - 1, 300).astype(int)] * (y1 - y0) * 0.9
            d.line(list(zip(xs, ys)), fill=P["acc"], width=2)
        d.line((x0, (y0 + y1) / 2, x1, (y0 + y1) / 2), fill=P["line"])
        bw = (x1 - x0) / NB
        for k_ in range(NB): v = float(BARS[k_, ci]); d.rectangle((x0 + k_ * bw + 1, y1 - 10 * v - 2, x0 + (k_ + 1) * bw - 1, y1), fill=P["hot"])
    elif kind == "dots":
        cols_ = NB; rows = 8; cw = (x1 - x0) / cols_; rh = (y1 - y0) / rows
        for k_ in range(cols_):
            v = float(BARS[k_, ci])
            for q in range(rows):
                on = v * rows > q; c = (P["hot"] if q > rows * 0.7 else P["acc"]) if on else P["grid"]
                d.ellipse((x0 + k_ * cw + cw * 0.2, y1 - (q + 1) * rh + rh * 0.2, x0 + k_ * cw + cw * 0.8, y1 - q * rh - rh * 0.2), fill=c)
    elif kind == "radial":
        cx, cy = (x0 + x1) / 2, y1 - 6; rad = (y1 - y0) * 0.35
        for k_ in range(NB):
            v = float(BARS[k_, ci]); a = math.pi + math.pi * (k_ + 0.5) / NB
            d.line((cx + rad * math.cos(a), cy + rad * math.sin(a), cx + (rad + 8 + v * (y1 - y0) * 0.6) * math.cos(a), cy + (rad + 8 + v * (y1 - y0) * 0.6) * math.sin(a)), fill=lerp(P["acc"], P["hot"], v), width=6)
        for side in (-1, 1):
            for k_ in range(14):
                v = float(BARS[k_ * 2, ci]); xx = cx + side * ((x1 - x0) * 0.22 + k_ * 14); d.rectangle((xx - 4, y1 - 8 - v * (y1 - y0) * 0.8, xx + 4, y1), fill=lerp(P["soft"], P["acc"], v))
    else:
        bw = (x1 - x0) / NB
        for k_ in range(NB): v = float(BARS[k_, ci]); d.rectangle((x0 + k_ * bw + 2, y1 - v * (y1 - y0), x0 + (k_ + 1) * bw - 2, y1), fill=lerp(P["acc"], P["hot"], max(0, v - 0.5) * 2))

def transition(im, since):
    k = C.get("trans", "mosaic"); u = since / 0.35
    if k == "mosaic": return mosaic(im, 4 + 60 * (1 - u) ** 2)
    if k == "wipe":
        a = np.asarray(im).copy(); x = int(W * u); a[:, x:] = (a[:, x:] * 0.15 + np.array(P["acc"]) * 0.85).astype(np.uint8); return Image.fromarray(a)
    if k == "iris":
        m = Image.new("L", im.size, 0); md = ImageDraw.Draw(m); r = 1400 * u; md.ellipse((W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r), fill=255)
        o = Image.new("RGB", im.size, P["ink"]); o.paste(im, (0, 0), m); return o
    if k == "slice":
        a = np.asarray(im).copy(); r = np.random.default_rng(int(since * 100))
        for _ in range(14):
            y0 = int(r.integers(0, H - 40)); hh = int(r.integers(10, 80)); a[y0:y0 + hh] = np.roll(a[y0:y0 + hh], int(r.integers(-200, 200) * (1 - u)), 1)
        return Image.fromarray(a)
    if k == "fade": return Image.blend(Image.new("RGB", im.size, P["page"]), im, min(1, u))
    return im

def frame(n, t):
    im = base.copy(); d = ImageDraw.Draw(im, "RGBA")
    bf = t2bar(t); bar = int(bf); bi = (bf - bar) * BEATS; beat = bf * BEATS; si = sec_at(t); since = t - SEC_T[si]
    d.text((W - M, 160), f"SEC {si + 1:02d}/{len(SEC_N)}  {SEC_N[si]}   BAR {bar + 1:03d}.{int(bi) + 1}", font=fS, fill=P["ink"], anchor="ra")
    d.text((W - M, 62), f"{int(t // 60)}:{t % 60:05.2f}", font=f(MONOB, 30), fill=P["acc"], anchor="ra")
    im.paste(window(t, beat, n), (WX0, WY0)); d = ImageDraw.Draw(im, "RGBA")
    X.t = t; X.n = min(n, N); X.beat = beat; X.bar = bar; X.bi = bi; X.si = si; X.nm = NM[si]; X.lvl = float(RMS[col_at(t)]); X.since = since
    for gname, key in zip(C["gadgets"], ("G1", "G2", "G3")):
        GADGETS[gname](im, ImageDraw.Draw(im, "RGBA"), L[key], X)
    d = ImageDraw.Draw(im, "RGBA")
    draw_log(d, t); px = lx(t); d.line((px, LY0 - 14, px, LY1 + 2), fill=P["hot"], width=2); d.ellipse((px - 5, LY0 - 19, px + 5, LY0 - 9), fill=P["hot"])
    d.text((LGb[0] + 26, LGb[1] + 34), SEC_N[si], font=fXS, fill=P["hot"])
    draw_roll(d, t, bar); draw_mix(d, n); draw_bot(im, d, t, n); d = ImageDraw.Draw(im, "RGBA")
    rr = np.random.default_rng(int(beat * 2))
    d.text((M, 1858), f"ARK_songs   ·   {C["title_en"]}   ·   ORIGINAL" + (C.get("credit_tail", "")), font=fS, fill=P["sub"])
    d.text((W - M, 1858), " ".join(f"{v_:02X}" for v_ in rr.integers(0, 256, 10)), font=fXS, fill=P["acc"], anchor="ra")
    d.text((M, 1882), f"> SCAN {n:06d}/{N:06d}  " + ("_" if n % 16 < 8 else " "), font=fXS, fill=P["ink"])
    for k9, ((x0p, y0p, x1p, y1p), tw) in enumerate(PANELS):
        d.rectangle((x0p + 20 + tw + 8, y0p + 14, x0p + 20 + tw + 18, y0p + 24), fill=P["hot"] if (int(beat) + k9) % 2 == 0 else P["line"])
    if si > 0 and since < 0.35: im = transition(im, since)
    ec = env(CR, t, 0.12)
    if ec > 0.05: im = Image.blend(im, Image.new("RGB", im.size, C.get("flashbg", (255, 255, 250))), 0.5 * ec)
    rf = np.random.default_rng(bar * 31 + 5)
    if rf.random() < 0.1 and abs(bi - rf.integers(0, BEATS)) < 0.15: im = mono(im)
    return im

enc = None; T1 = min(DUR, END) if END else DUR
if not STILLS:
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if not NOAUDIO: cmd += ["-ss", str(START), "-t", str(T1 - START), "-i", SONG, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-shortest"]
    cmd += ["-c:v", "libx264", "-crf", str(C.get("crf", 20)), "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT + ".tmp.mp4"]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
frames = range(int(round(START * FPS)), int(round(T1 * FPS))) if not STILLS else [int(float(s) * FPS) for s in STILLS]
for n in frames:
    t = n / FPS; im = frame(n, t)
    if STILLS: os.makedirs("/tmp/ccv", exist_ok=True); im.save(f"/tmp/ccv/{CODE}_{t:06.2f}.png"); continue
    enc.stdin.write(np.asarray(im).tobytes())
if enc: enc.stdin.close(); enc.wait(); os.replace(OUT + ".tmp.mp4", OUT); print("ok", OUT)
