"""CC06「雨の日の金魚」の縦長の音楽動画（1080×1920・30fps）。2026-12-03
人間「co06をインスト曲動画で作成お願いします。画像はこれを使って。いつも作ってるやつに似た感じで、新しいバージョンで使って」
  （絵は人間がくれた5枚: 線画（黒地に白い線）・黒地のシール・すかし（市松もようが絵に焼きこまれている＝使わない）・霧の雨の町・額に入れた絵）
・いつもの白い計器の画面（SC12・CC02 と同じ作り方）を、雨の日用に組みかえた新しい版:
  右に大きな窓（窓ガラスに雨すじ・しずく。絵は 霧の町／線画／シール／額の絵 を場面ごとに切りかえる。モノクロ・モザイク・帯ずれはくじ）
  左に 金魚鉢（旋律の高さで金魚が上下・泡は効果音2・水の輪は水面の輪）／雨量計（ハイハットで雨がたまる）／空もようの予報（場面ごとの天気）
  下に 雨の記録（曲全体）／旋律とこたえる音の巻き紙／楽器の強さ／水たまりのスペクトル（雨が落ちて輪が広がる）
・雷の水の輪: つぶれたドラムと雷の電子ピアノが鳴る所で画面が光り、窓は線画の白黒反転になる
・雨がやむ → 日が差す → 晴れ: 雨すじが止まり、窓に日の色がさし、最後は額の絵
・物語の短い言葉を窓に大きく重ねる（日本語のたて書きは 雷・どしゃぶり・晴れ だけ）
使い方: python3 cc06_mv.py <出力.mp4> [<確認用の秒,秒,…>]
  環境変数 IV_START / IV_END＝この範囲だけ書き出す（2つに分けて同時に書き出す用）。IV_NOAUDIO=1 で音なしの映像だけ"""
import json, re, subprocess, sys, os, math
import numpy as np, librosa, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

OUT = sys.argv[1]; STILLS = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else None
START = float(os.environ.get("IV_START", 0)); END = float(os.environ.get("IV_END", 0)) or None; NOAUDIO = os.environ.get("IV_NOAUDIO") == "1"
SONG = "/mnt/user-data/outputs/vt3/all/CC06 雨の日の金魚（仮）d1.mp3"; JS = "/mnt/user-data/outputs/vbq/cc-06-kingyo-d1.json"
UP = "/mnt/user-data/uploads/"
IMG_LINE = UP + "a0cd87d8-image.jpg"; IMG_STK = UP + "e8cc6c78-image.jpg"; IMG_SCN = UP + "7703469f-image.jpg"; IMG_PRT = UP + "bc7316d5-image.jpg"
W, H, FPS = 1080, 1920, 30
song = json.load(open(JS)); BPM = song["bpm"]; BP = 60 / BPM; BAR = 4 * BP
secs = [s for s in json.load(open(JS + ".secs")) if not s["name"].startswith("_")]
SEC_T = [s["t"] for s in secs]; NM = [s["name"] for s in secs]; CHORDS = song["chords"].split()
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
JPM = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"; JPB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"; SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FC = {}
def f(p, s, i=0):
    k = (p, s, i)
    if k not in FC: FC[k] = ImageFont.truetype(p, s, index=i)
    return FC[k]
fS = f(MONO, 15); fXS = f(MONO, 12)
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
PCN = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
def midi(s):
    m = re.search(r"([A-G])([#b]?)(-?\d)", s)
    return 12 * (int(m[3]) + 1) + NOTE[m[1]] + (1 if m[2] == "#" else -1 if m[2] == "b" else 0) if m else None
EN = {"ぽつぽつ": "DRIP DROP", "金魚鉢": "GOLDFISH BOWL", "窓辺": "BY THE WINDOW", "水の輪ドロップ": "RIPPLE DROP", "ゆっくり泳ぐ": "SWIM SLOWLY", "金魚鉢2": "BOWL II",
      "エレピのソロ": "E.PIANO SOLO", "雷の水の輪": "THUNDER RIPPLE", "雨の音": "RAIN SOUND", "どしゃぶり": "DOWNPOUR", "くもり空": "GRAY SKY", "雨がやむ": "RAIN STOPS",
      "日が差す": "SUNLIGHT", "晴れ": "CLEAR"}
SEC_N = [EN.get(x, x) for x in NM]
WORD = {"ぽつぽつ": "drip,\ndrop", "金魚鉢": "goldfish\nbowl", "窓辺": "by the\nwindow", "水の輪ドロップ": "ripple", "ゆっくり泳ぐ": "swim\nslowly", "金魚鉢2": "round\nand round",
        "エレピのソロ": "solo", "雷の水の輪": "@雷", "雨の音": "listen", "どしゃぶり": "@どしゃぶり", "くもり空": "gray sky", "雨がやむ": "it\nstopped", "日が差す": "light",
        "晴れ": "@晴れ"}
# 場面ごとの天気と雨の強さ
WX = {"ぽつぽつ": ("drizzle", 0.28), "金魚鉢": ("rain", 0.5), "窓辺": ("rain", 0.55), "水の輪ドロップ": ("rain", 0.8), "ゆっくり泳ぐ": ("rain", 0.5), "金魚鉢2": ("rain", 0.62),
      "エレピのソロ": ("rain", 0.55), "雷の水の輪": ("thunder", 0.9), "雨の音": ("rain", 0.62), "どしゃぶり": ("heavy", 1.0), "くもり空": ("cloud", 0.26),
      "雨がやむ": ("cloud", 0.08), "日が差す": ("sun_cloud", 0.0), "晴れ": ("sun", 0.0)}
SUNNY = {"日が差す": 0.55, "晴れ": 1.0}

# ---------------- 音 ----------------
y, sr = librosa.load(SONG, sr=22050); DUR = len(y) / sr
N = int(DUR * FPS); HOP = sr // 60
st = np.abs(librosa.stft(y, n_fft=2048, hop_length=HOP)); fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
NB = 40; edges = np.geomspace(40, 12000, NB + 1)
BARS = np.stack([st[(fr >= edges[i]) & (fr < max(edges[i + 1], edges[i] + 11))].mean(0) for i in range(NB)])
BARS = 20 * np.log10(np.nan_to_num(BARS) + 1e-6); BARS = np.clip((BARS - np.percentile(BARS, 5)) / (np.percentile(BARS, 99.5) - np.percentile(BARS, 5)), 0, 1)
RMS = librosa.feature.rms(y=y, hop_length=HOP)[0]; RMS = RMS / RMS.max(); RSM = np.convolve(RMS, np.ones(45) / 45, mode="same")
del st
def col_at(t): return max(0, min(int(t * 60), len(RMS) - 1))
DRUMS = ("kick", "snare", "hihat", "tom", "crash")
GR = [("CALL", ("FM の電子ピアノ（右",)), ("LEFT", ("FM の電子ピアノ（左",)), ("DX CUT", ("DX",)), ("PAD", ("パッド",)), ("BASS", ("ベース",)), ("SAW", ("スーパーソウ",)),
      ("RING", ("水の輪",)), ("ANSWER", ("こたえる",)), ("THUNDER", ("雷", "ビットクラッシュ")), ("FX", ("効果音",)), ("DRUMS", ())]
def group(p):
    for g, (_, ks) in enumerate(GR[:-1]):
        if any(k in p["role"] for k in ks): return g
    return len(GR) - 1
LV = np.zeros((len(GR), N + 40)); NOTES = []; KICK = []; SNARE = []; HAT = []; TH = []; RINGS = []; BUBB = []
def hit(g, s0, d, strong=1.0):
    i0 = int(s0 * FPS); i1 = int((s0 + d) * FPS)
    for i in range(max(0, i0), min(N + 39, i1 + 8)):
        k = (i - i0) / FPS; v = ((np.exp(-k / 0.3) * 0.6 + 0.4) if i <= i1 else 0.4 * np.exp(-(i - i1) / 3)) * strong; LV[g, i] = max(LV[g, i], v)
for p in song["parts"]:
    g = group(p); ins = p["instrument"]; role = p["role"]
    if p["notes"].startswith("g:"):
        for k, c in enumerate(p["notes"][2:]):
            if c in "xXoO": hit(g, k * BP / 4, BP / 4, 1.0 if c in "XO" else 0.7)
            if c in "xX" and ins == "kick": KICK.append(k * BP / 4)
            if c in "xX" and ins == "snare": SNARE.append(k * BP / 4)
            if c in "xXoO" and ins == "hihat": HAT.append(k * BP / 4)
        continue
    b = 0.0
    for tk in p["notes"].split():
        mm = re.match(r"([^:]+):([0-9.]+)", tk)
        if not mm: continue
        nm, d = mm[1], float(mm[2])
        if not nm.startswith("R"):
            hit(g, b * BP, d * BP)
            if GR[g][0] == "THUNDER": TH.append(b * BP)
            elif GR[g][0] == "RING": RINGS.append(b * BP)
            elif "しずく" in role: BUBB.append(b * BP)
            pm = midi(nm)
            if pm and ins not in DRUMS and GR[g][0] not in ("FX", "THUNDER"): NOTES.append((b * BP, (b + d) * BP, pm, g))
        b += d
NOTES.sort(); KICK = np.array(sorted(KICK)); SNARE = np.array(sorted(SNARE)); HAT = np.array(sorted(HAT)); RINGS = np.array(sorted(RINGS)); BUBB = np.array(sorted(BUBB))
TH = np.array(sorted(set(round(x, 3) for x in TH)))
def env(arr, t, tau):
    if len(arr) == 0: return 0.0
    k = np.searchsorted(arr, t, "right") - 1
    return math.exp(-(t - arr[k]) / tau) if k >= 0 else 0.0
def chord_at(t): return CHORDS[min(int(t // BAR), len(CHORDS) - 1)]
def sec_at(t): return max(0, int(np.searchsorted(SEC_T, t, "right")) - 1)
CALLN = [(s, e, p) for s, e, p, g in NOTES if g == 0]; ANSN = [(s, e, p) for s, e, p, g in NOTES if g == 7]; RINGN = [(s, e, p) for s, e, p, g in NOTES if g == 6]
# 金魚の深さ: 旋律（右手）の高さを毎コマにして、ゆっくり追いかける
PIT = np.full(N + 2, 75.0); cs = np.array([c[0] for c in CALLN]); cp = np.array([c[2] for c in CALLN])
for n in range(N + 2):
    k = np.searchsorted(cs, n / FPS, "right") - 1
    if k >= 0: PIT[n] = cp[k]
FISHY = PIT.copy()
for n in range(1, N + 2): FISHY[n] = FISHY[n - 1] + (PIT[n] - FISHY[n - 1]) * 0.05
# 雨の強さ（毎コマ）: 場面の雨×曲の大きさ。場面の変わり目はなめらかに
RAIN = np.zeros(N + 2); SUN = np.zeros(N + 2)
for n in range(N + 2):
    t = n / FPS; nm = NM[sec_at(t)]; RAIN[n] = WX[nm][1] * (0.55 + 0.45 * float(RSM[col_at(t)])); SUN[n] = SUNNY.get(nm, 0)
for n in range(1, N + 2): RAIN[n] = RAIN[n - 1] + (RAIN[n] - RAIN[n - 1]) * 0.04; SUN[n] = SUN[n - 1] + (SUN[n] - SUN[n - 1]) * 0.02
# 雨量計: ハイハット1つ＝雨つぶ。そのときの雨の強さの分だけたまる
GAUGE = np.zeros(N + 2); hi = 0; acc = 0.0
for n in range(N + 2):
    while hi < len(HAT) and HAT[hi] <= n / FPS: acc += RAIN[n]; hi += 1
    GAUGE[n] = acc
GTOT = max(1.0, GAUGE[-1]); MMTOT = 38.0

# ---------------- 絵 ----------------
def load(p): return Image.open(p).convert("RGB")
SCN = load(IMG_SCN).filter(ImageFilter.UnsharpMask(radius=1.6, percent=50, threshold=2)); LINE = load(IMG_LINE); PRT = load(IMG_PRT)
LINEN = ImageOps.invert(LINE)                                                                # 線画の白黒反転（白地に黒い線）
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
STK_SH = Image.new("RGBA", STK.size, (0, 0, 0, 0)); _sh = STK.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 70 // 255)
STK_SH.putalpha(_sh)
# 絵の色の見本（8色）
small = np.asarray(SCN.resize((80, 120))).reshape(-1, 3).astype(np.float32)
_, lab_, cent = cv2.kmeans(small, 8, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 4, cv2.KMEANS_PP_CENTERS)
PAL = [tuple(int(v) for v in c) for c in cent[np.argsort([-(lab_ == i).sum() for i in range(8)])]]

# ---------------- 画面の色と枠 ----------------
P = dict(page=(246, 248, 250), card=(255, 255, 255), ink=(26, 30, 38), sub=(128, 136, 150), line=(204, 210, 220), acc=(58, 110, 170), hot=(240, 112, 52),
         grid=(236, 240, 245), water=(196, 222, 240), sun=(250, 190, 80), bolt=(255, 206, 40), deep=(120, 160, 200))
M = 44; PANELS = []
def frame_box(d, b, label, sub):
    x0, y0, x1, y1 = b; C = 14
    d.polygon([(x0 + C, y0), (x1, y0), (x1, y1 - C), (x1 - C, y1), (x0, y1), (x0, y0 + C)], fill=P["card"], outline=P["line"])
    d.line((x0 - 4, y0 + C, x0 + C, y0 - 4), fill=P["acc"], width=3); d.line((x1 + 4, y1 - C, x1 - C, y1 + 4), fill=P["acc"], width=3)
    tw = int(d.textlength(label, font=fS)) + 22
    d.rectangle((x0 + C + 6, y0 + 6, x0 + C + 6 + tw, y0 + 28), fill=P["acc"]); d.text((x0 + C + 17, y0 + 9), label, font=fS, fill=(255, 255, 255))
    if sub: d.text((x1 - 16, y0 + 10), sub, font=fXS, fill=P["sub"], anchor="ra")
    PANELS.append((b, tw))
def lerp(a, b, k): k = min(1, max(0, k)); return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
WIN = (440, 196, W - M, 1150); BOWL = (M, 196, 416, 600); GAU = (M, 624, 416, 900); SKY = (M, 924, 416, 1150)
LOG = (M, 1174, W - M, 1330); ROLL = (M, 1354, 640, 1600); MIX = (664, 1354, W - M, 1600); PUD = (M, 1624, W - M, 1836)
base = Image.new("RGB", (W, H), P["page"]); d = ImageDraw.Draw(base)
for xx in range(0, W, 24): d.line((xx, 0, xx, H), fill=(241, 243, 246))                       # たての細い線（雨の紙）
d.text((M, 62), "RAINY DAY GOLDFISH", font=f(MONOB, 42), fill=P["ink"]); d.text((M + 2, 116), "雨の日の金魚  ·  CC06  ·  インスト", font=f(JPM, 20), fill=P["hot"])
d.text((M + 2, 146), "CUTECORE × KAWAII FUTURE BASS  ·  110 BPM  ·  Ab MAJOR  ·  FM / DX E.PIANO  ·  NO VOCALS", font=fXS, fill=P["sub"])
frame_box(d, WIN, "WINDOW / RAIN ON GLASS", ""); frame_box(d, BOWL, "GOLDFISH BOWL", ""); frame_box(d, GAU, "RAIN GAUGE", "mm")
frame_box(d, SKY, "SKY / FORECAST", ""); frame_box(d, LOG, "RAIN LOG / WHOLE SONG", "mm/h"); frame_box(d, ROLL, "CALL / ANSWER ROLL", "2 BARS")
frame_box(d, MIX, "LAYERS", "11 CH"); frame_box(d, PUD, "PUDDLE / SPECTRUM", "40 Hz - 12 kHz")
WX0, WY0, WX1, WY1 = WIN[0] + 12, WIN[1] + 40, WIN[2] - 12, WIN[3] - 14; ww, wh = WX1 - WX0, WY1 - WY0
# 雨の記録（曲全体）: 1小節ごとの雨の強さ。雷は黄色、晴れはだいだい
LX0, LX1, LY0, LY1 = LOG[0] + 24, LOG[2] - 24, LOG[1] + 48, LOG[3] - 34
NBAR = int(math.ceil(DUR / BAR)); BARV = []
for b in range(NBAR):
    i0, i1 = int(b * BAR * FPS), min(N, int((b + 1) * BAR * FPS)); nm = NM[sec_at(b * BAR + 0.01)]
    BARV.append((float(RAIN[i0:i1 + 1].mean()) if i1 > i0 else 0, WX[nm][0]))
def lx(t): return LX0 + (LX1 - LX0) * t / DUR
def log_bar(dd, b, done):
    v, kind = BARV[b]; x0 = lx(b * BAR) + 1; x1 = lx((b + 1) * BAR) - 1
    if kind in ("sun", "sun_cloud"): c = lerp(P["card"], P["sun"], 0.55 if done else 0.25); hh = 10
    else: c = (P["bolt"] if kind == "thunder" else P["acc"]) if done else lerp(P["card"], P["deep"], 0.35); hh = 4 + (LY1 - LY0 - 4) * min(1, v / 0.85)
    dd.rectangle((x0, LY1 - hh, x1, LY1), fill=c)
for b in range(NBAR): log_bar(d, b, False)
d.line((LX0, LY1 + 1, LX1, LY1 + 1), fill=P["line"])
for j, tj in enumerate(SEC_T):
    x = lx(tj); d.line((x, LY0 - 6, x, LY1 + 6), fill=P["line"])
    if j % 2 == 0: d.text((x + 3, LY1 + 6), SEC_N[j][:11], font=fXS, fill=P["sub"])
for tt in TH: d.polygon([(lx(tt), LY0 - 12), (lx(tt) + 5, LY0 - 4), (lx(tt) - 5, LY0 - 4)], fill=P["bolt"])

# ---------------- 天気の絵（線だけの小さな記号）----------------
def icon(dd, cx, cy, s, kind, col, sun=P["sun"]):
    if kind in ("sun", "sun_cloud"):
        sx, sy = (cx, cy) if kind == "sun" else (cx + s * 0.25, cy - s * 0.22)
        for q in range(8):
            a = q * math.pi / 4; dd.line((sx + s * 0.3 * math.cos(a), sy + s * 0.3 * math.sin(a), sx + s * 0.44 * math.cos(a), sy + s * 0.44 * math.sin(a)), fill=sun, width=2)
        dd.ellipse((sx - s * 0.2, sy - s * 0.2, sx + s * 0.2, sy + s * 0.2), fill=sun)
        if kind == "sun": return
    cy2 = cy - s * 0.08 if kind != "sun_cloud" else cy + s * 0.05
    for (ox, oy, r) in ((-0.2, 0.04, 0.17), (0.02, -0.08, 0.22), (0.22, 0.04, 0.16)):
        dd.ellipse((cx + (ox - r) * s, cy2 + (oy - r) * s, cx + (ox + r) * s, cy2 + (oy + r) * s), fill=col)
    dd.rectangle((cx - 0.2 * s, cy2, cx + 0.22 * s, cy2 + 0.2 * s), fill=col)
    if kind in ("drizzle", "rain", "heavy", "thunder"):
        k = {"drizzle": 2, "rain": 3, "heavy": 5, "thunder": 2}[kind]
        for q in range(k):
            x = cx - 0.2 * s + q * 0.4 * s / max(1, k - 1); dd.line((x, cy2 + 0.28 * s, x - 0.06 * s, cy2 + 0.44 * s), fill=P["acc"], width=2)
    if kind == "thunder":
        dd.polygon([(cx + 0.06 * s, cy2 + 0.18 * s), (cx - 0.06 * s, cy2 + 0.36 * s), (cx + 0.02 * s, cy2 + 0.36 * s), (cx - 0.04 * s, cy2 + 0.52 * s),
                    (cx + 0.14 * s, cy2 + 0.3 * s), (cx + 0.05 * s, cy2 + 0.3 * s)], fill=P["bolt"])

# ---------------- 窓のショット（4枚の絵。モノクロ・モザイクはくじ）----------------
SPOTS = {"scene": {"all": (0.5, 0.5, 1.0), "face": (0.5, 0.42, 3.0), "girl": (0.5, 0.6, 1.6), "pole": (0.62, 0.22, 2.2), "wires": (0.28, 0.12, 2.0), "shoes": (0.45, 0.88, 2.8),
                   "bikes": (0.1, 0.62, 2.3), "street": (0.5, 0.86, 1.5), "building": (0.88, 0.36, 2.0), "bag": (0.66, 0.6, 2.7), "hands": (0.42, 0.67, 2.7), "drops": (0.66, 0.3, 3.2)},
         "line": {"all": (0.5, 0.5, 1.0), "face": (0.5, 0.42, 3.0), "girl": (0.5, 0.62, 1.6), "top": (0.55, 0.15, 1.9), "bag": (0.66, 0.6, 2.6)},
         "print": {"frame": (0.5, 0.5, 1.0), "face": (0.497, 0.21, 3.4), "girl": (0.49, 0.5, 1.5), "bikes": (0.37, 0.42, 2.6), "shoes": (0.5, 0.85, 2.6), "pole": (0.6, 0.4, 2.0)},
         "sticker": {"fit": (0.5, 0.5, 1.0), "near": (0.5, 0.62, 1.45), "top": (0.5, 0.25, 1.5)}}
PREF = {"ぽつぽつ": ["line"], "金魚鉢": ["scene", "scene", "sticker"], "窓辺": ["print", "scene"], "水の輪ドロップ": ["scene", "sticker", "line", "scene"],
        "ゆっくり泳ぐ": ["scene", "print"], "金魚鉢2": ["sticker", "scene", "scene"], "エレピのソロ": ["print", "scene", "line"], "雷の水の輪": ["line", "scene", "sticker"],
        "雨の音": ["scene", "scene", "print"], "どしゃぶり": ["scene", "sticker", "scene", "line"], "くもり空": ["print", "scene"], "雨がやむ": ["scene", "print"],
        "日が差す": ["print", "scene"], "晴れ": ["print"]}
FIRST = {"ぽつぽつ": ("line", "all"), "金魚鉢": ("scene", "all"), "窓辺": ("print", "frame"), "水の輪ドロップ": ("sticker", "fit"), "ゆっくり泳ぐ": ("scene", "girl"),
         "金魚鉢2": ("sticker", "fit"), "エレピのソロ": ("print", "girl"), "雷の水の輪": ("line", "all"), "雨の音": ("scene", "street"), "どしゃぶり": ("scene", "face"),
         "くもり空": ("print", "frame"), "雨がやむ": ("scene", "all"), "日が差す": ("print", "girl"), "晴れ": ("print", "frame")}
rng = np.random.default_rng(6060); SHOTS = []; t = 0.0; k = 0
while t < DUR + 1:
    si = sec_at(t + 1e-3); nm = NM[si]
    lv = float(np.mean(RMS[col_at(t):col_at(t + BAR) + 1])) if col_at(t) < len(RMS) - 1 else 0
    L = 2 * BAR if lv < 0.45 or nm in ("ゆっくり泳ぐ", "雨がやむ", "日が差す", "晴れ", "くもり空") else BAR if lv < 0.72 else 2 * BP
    nxt = SEC_T[si + 1] if si + 1 < len(SEC_T) else DUR + 5
    first = abs(t - SEC_T[si]) < 1e-3
    if first: src, spot = FIRST[nm]; L = max(L, BAR)
    else:
        src = PREF[nm][int(rng.integers(0, len(PREF[nm])))]; keys = list(SPOTS[src]); spot = keys[int(rng.integers(0, len(keys)))]
    L = min(L, nxt - t) if nxt - t > 0.05 else L
    r = rng.random(); eff = "mono" if r < 0.24 else "mosaic" if r < 0.44 else "both" if r < 0.54 else None
    if first or nm in ("日が差す", "晴れ") or src == "line": eff = None if src != "scene" or r > 0.3 else "mono"
    SHOTS.append(dict(t0=t, t1=t + L, src=src, spot=spot, eff=eff, z=rng.uniform(1.0, 1.15), dz=rng.uniform(0.04, 0.18) * (1 if rng.random() < 0.6 else -1),
                      dx=rng.uniform(-0.05, 0.05), dy=rng.uniform(-0.04, 0.04), sec=nm))
    t += L; k += 1
SHT = np.array([s["t0"] for s in SHOTS])
def shot_at(t): return SHOTS[max(0, int(np.searchsorted(SHT, t, "right")) - 1)]
SRCIM = {"scene": SCN, "line": LINE, "print": PRT}
def crop_spot(sh, t, w, h, src=None):
    src = src or sh["src"]; spot = sh["spot"] if sh["spot"] in SPOTS[src] else list(SPOTS[src])[0]
    if src == "sticker": return sticker_card(sh, t, w, h)
    im = SRCIM[src]; BW, BH = im.size
    u = (t - sh["t0"]) / max(1e-3, sh["t1"] - sh["t0"]); cx, cy, z0 = SPOTS[src][spot]; z = max(1.0, z0 * (sh["z"] + sh["dz"] * u))
    ar = w / h; cw = min(BW, BH * ar) / z; ch = cw / ar
    x0 = max(0, min(max(0, (cx + sh["dx"] * u) * BW - cw / 2), BW - cw)); y0 = max(0, min(max(0, (cy + sh["dy"] * u) * BH - ch / 2), BH - ch))
    return im.resize((w, h), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
def sticker_card(sh, t, w, h):
    """シール: 白い方眼の紙に、切り抜きを丸ごと貼る（欠けないように、窓に入りきる大きさにしてから寄る）"""
    u = (t - sh["t0"]) / max(1e-3, sh["t1"] - sh["t0"]); cx, cy, z0 = SPOTS["sticker"][sh["spot"]]
    bgc = lerp(P["grid"], P["water"], 0.4); im = Image.new("RGB", (w, h), bgc); dd = ImageDraw.Draw(im)
    for xx in range(0, w, 28): dd.line((xx, 0, xx, h), fill=lerp(bgc, P["deep"], 0.18))
    for yy in range(0, h, 28): dd.line((0, yy, w, yy), fill=lerp(bgc, P["deep"], 0.18))
    s = min((w - 40) / STK.width, (h - 40) / STK.height) * z0 * (1 + 0.06 * u * (1 if sh["dz"] > 0 else -1))
    sw, shh = int(STK.width * s), int(STK.height * s); bob = int(6 * env(KICK, t, 0.15))
    x = int(w / 2 - cx * sw + (0.5 - cx) * 0) ; x = int(w / 2 - sw / 2 + (0.5 - cx) * sw * 0); y0 = int(h / 2 - cy * shh)
    if z0 <= 1.0: y0 = int((h - shh) / 2)
    ss = STK.resize((sw, shh), Image.BICUBIC); sd = STK_SH.resize((sw, shh), Image.BILINEAR)
    base_ = im.convert("RGBA"); base_.alpha_composite(sd, (x + 8, y0 + 12 + bob)); base_.alpha_composite(ss, (x, y0 - bob)); return base_.convert("RGB")
def mosaic(im, bs):
    bs = max(2, int(bs)); w0, h0 = im.size; return im.resize((max(1, w0 // bs), max(1, h0 // bs)), Image.BILINEAR).resize((w0, h0), Image.NEAREST)
def mono(im): return ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1).convert("RGB")

# 窓ガラスの雨すじ（あらかじめ決めた雨つぶ。雨が強いほど多く見える）
DR = np.random.default_rng(14); NDROP = 260
DX_ = DR.uniform(0, 1, NDROP); DSP = DR.uniform(0.7, 1.4, NDROP); DLN = DR.uniform(18, 60, NDROP); DPH = DR.uniform(0, 1, NDROP); DORD = DR.permutation(NDROP)
BEAD = [(DR.uniform(0, 1), DR.uniform(0, 1), DR.uniform(3, 9), DR.uniform(0, 1)) for _ in range(70)]
def rain_glass(im, n, t, sunk):
    rv = float(RAIN[min(n, N)]); dd = ImageDraw.Draw(im, "RGBA"); w, h = im.size
    k = int(NDROP * min(1, rv)); spd = 900 + 900 * rv
    for j in DORD[:k]:
        yy = ((DPH[j] + t * spd * DSP[j] / h) % 1.2 - 0.1) * h; xx = DX_[j] * w - 0.06 * (yy)
        L = DLN[j] * (0.6 + rv); dd.line((xx, yy, xx + 0.06 * L, yy + L), fill=(255, 255, 255, int(70 + 90 * rv)), width=2 if DSP[j] > 1.15 else 1)
    nb = int(len(BEAD) * min(1, 0.25 + rv))                                                  # ガラスにつくしずく（晴れても少し残る）
    for q, (bx, by, br, bp) in enumerate(BEAD[:max(nb, 10)]):
        slide = ((t * 0.04 * (0.5 + bp)) % 1) if bp > 0.6 else 0; yy = (by + slide) % 1 * h; xx = bx * w
        dd.ellipse((xx - br, yy - br, xx + br, yy + br * 1.15), fill=(255, 255, 255, 50), outline=(255, 255, 255, 140))
        dd.ellipse((xx - br * 0.45, yy - br * 0.55, xx - br * 0.05, yy - br * 0.15), fill=(255, 255, 255, 190))
        if sunk > 0.1: dd.ellipse((xx + br * 0.1, yy + br * 0.2, xx + br * 0.5, yy + br * 0.6), fill=P["sun"] + (int(140 * sunk),))
def ripples(dd, t, cx, cy, sx, sy, col, maxr, alpha=200, width=2):
    """水の輪: 1音が3連のやまびこ → 3つの輪がずれて広がる"""
    k = np.searchsorted(RINGS, t, "right")
    for j in range(max(0, k - 6), k):
        for e in range(3):
            age = t - RINGS[j] - e * BP / 3
            if 0 <= age < 1.6:
                r = maxr * (age / 1.6) ** 0.6; a = int(alpha * (1 - age / 1.6) * (1 - 0.25 * e))
                rx = np.random.default_rng(j * 7 + 3); ox = (rx.uniform(-1, 1)) * sx; oy = (rx.uniform(-1, 1)) * sy
                dd.ellipse((cx + ox - r, cy + oy - r * 0.32, cx + ox + r, cy + oy + r * 0.32), outline=col + (a,), width=width)
def big_word(im, word, age, w, h, r):
    if not word or age > 3.4: return
    fade = 1 if age < 2.8 else max(0, 1 - (age - 2.8) / 0.6)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    if word.startswith("@"):
        s = word[1:]; fs = 100 if len(s) < 4 else 84; x = 26; dd.rectangle((0, 0, x + 120, h), fill=(16, 20, 30, 235))
        n_ = min(len(s), int(age / 0.16) + 1)
        for i, ch in enumerate(s[:n_]): dd.text((x + 60, 110 + i * (fs + 10)), ch, font=f(JPB, fs), fill=(255, 255, 255), anchor="mt")
    else:
        lines = word.split("\n"); fs = 96
        while fs > 40 and max(dd.textlength(l, font=f(SANSB, fs)) for l in lines) > w - 90: fs -= 4
        vis = int(age / 0.06) + 1; used = 0
        for i, ln in enumerate(lines):
            part = ln[:max(0, vis - used)]; used += len(ln); yy = h * 0.58 + i * (fs + 6); jx = int(r.integers(-4, 5)) if age < 0.4 else 0
            dd.text((42 + jx, yy), part, font=f(SANSB, fs), fill=(255, 255, 255), stroke_width=6, stroke_fill=(16, 20, 30))
    if fade < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * fade)))
    im.alpha_composite(lay)
def window(t, beat, n):
    sh = shot_at(t); ek = env(KICK, t, 0.18); es = env(SNARE, t, 0.2); eth = env(TH, t, 0.14); r = np.random.default_rng(int(beat * 4) * 13 + 7)
    src = sh["src"]; eff = sh["eff"]
    if eth > 0.35: src = "lineN"                                                              # 雷: 線画の白黒反転
    if src == "lineN":
        tmp = dict(sh); im = crop_spot(dict(tmp, spot="all" if sh["src"] != "line" else sh["spot"]), t, ww, wh, "line"); im = ImageOps.invert(im); eff = None
    else: im = crop_spot(sh, t, ww, wh)
    if es > 0.6 and r.random() < 0.25 and src not in ("line", "lineN"): eff = "mono" if eff is None else eff
    if eff in ("mono", "both"): im = mono(im)
    if eff in ("mosaic", "both"): im = mosaic(im, 7 + 16 * ek)
    a = np.asarray(im).astype(np.int16)
    sunk = float(SUN[min(n, N)])
    if sunk > 0.01 and eff not in ("mono", "both") and src != "line":                           # 日が差す: 右上から日の色
        gy, gx = np.mgrid[0:wh, 0:ww]; g = np.clip(1.2 - np.hypot(gx - ww, gy) / (1.1 * wh), 0, 1)[..., None] * sunk
        a = a * (1 - 0.35 * g) + np.array(P["sun"]) * 0.35 * g + 18 * sunk
    if ek > 0.3 or t - sh["t0"] < 0.2:
        s_ = int(2 + 8 * max(ek, math.exp(-(t - sh["t0"]) / 0.2))); o = a.copy(); o[..., 0] = np.roll(a[..., 0], s_, 1); o[..., 2] = np.roll(a[..., 2], -s_, 1); a = o
    if es > 0.3:
        for _ in range(int(r.integers(2, 5))):
            y0 = int(r.integers(0, wh - 30)); hh = int(r.integers(6, 34)); a[y0:y0 + hh] = np.roll(a[y0:y0 + hh], int(r.integers(-36, 36) * es), 1)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    rain_glass(im, n, t, sunk)
    dd = ImageDraw.Draw(im, "RGBA"); ripples(dd, t, ww * 0.5, wh * 0.86, ww * 0.32, wh * 0.06, (255, 255, 255), 150, 220, 3)
    si = sec_at(t); nm = NM[si]; big_word(im, WORD.get(nm), t - SEC_T[si], ww, wh, r)
    dd = ImageDraw.Draw(im)
    clock = 16 * 3600 + 12 * 60 + t * 6
    dd.text((22, 16), f"{int(clock // 3600):02d}:{int(clock % 3600 // 60):02d}  RAIN {float(RAIN[min(n, N)]) * 24:4.1f} mm/h", font=f(MONOB, 24), fill=(255, 255, 255), stroke_width=2, stroke_fill=(16, 20, 30))
    tag = {None: "COLOR", "mono": "MONO", "mosaic": "MOSAIC", "both": "MONO+MOSAIC"}[eff] if src != "lineN" else "FLASH"
    dd.text((ww - 18, 20), f"{tag}  #{SHOTS.index(sh):03d}", font=f(MONOB, 16), fill=(255, 255, 255), anchor="ra", stroke_width=2, stroke_fill=(16, 20, 30))
    dd.text((22, wh - 30), f"{sh['src'].upper()} / {sh['spot'].upper()}", font=f(MONOB, 16), fill=(255, 255, 255), stroke_width=2, stroke_fill=(16, 20, 30))
    return im.convert("RGB"), sh, eff

def goldfish(dd, x, y, s, facing, wag, col=P["hot"]):
    fx = facing
    body = [(x + fx * s * math.cos(a) * 1.0, y + s * 0.5 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 28)]
    tail = [(x - fx * s * 0.85, y), (x - fx * s * 1.7, y - s * (0.55 + 0.2 * wag)), (x - fx * s * 1.45, y), (x - fx * s * 1.7, y + s * (0.55 - 0.2 * wag))]
    dd.polygon(tail, fill=lerp(col, (255, 255, 255), 0.25), outline=lerp(col, P["ink"], 0.3))
    dd.polygon(body, fill=col, outline=lerp(col, P["ink"], 0.3))
    dd.polygon([(x - fx * s * 0.1, y - s * 0.42), (x - fx * s * 0.55, y - s * 0.85), (x - fx * s * 0.6, y - s * 0.35)], fill=lerp(col, (255, 255, 255), 0.3))
    dd.ellipse((x + fx * s * 0.55 - 4, y - s * 0.18 - 4, x + fx * s * 0.55 + 4, y - s * 0.18 + 4), fill=P["ink"])
    dd.ellipse((x + fx * s * 0.55 - 1, y - s * 0.18 - 3, x + fx * s * 0.55 + 2, y - s * 0.18), fill=(255, 255, 255))

def frame(n, t):
    im = base.copy(); d = ImageDraw.Draw(im, "RGBA")
    beat = t / BP; bar = int(beat // 4); bi = beat - bar * 4; si = sec_at(t); lvl = float(RMS[col_at(t)]); pr = t / DUR; nm = NM[si]; since = t - SEC_T[si]
    ek = env(KICK, t, 0.18); rv = float(RAIN[min(n, N)]); sunk = float(SUN[min(n, N)])
    d.text((W - M, 160), f"SEC {si + 1:02d}/{len(SEC_N)}  {SEC_N[si]}   BAR {bar + 1:03d}.{int(bi) + 1}", font=fS, fill=P["ink"], anchor="ra")
    d.text((W - M, 62), f"{int(t // 60)}:{t % 60:05.2f}", font=f(MONOB, 30), fill=P["acc"], anchor="ra")
    # ---- 窓 ----
    wim, sh, eff = window(t, beat, n); im.paste(wim, (WX0, WY0)); d = ImageDraw.Draw(im, "RGBA")
    # ---- 金魚鉢 ----
    cx, cy, R = (BOWL[0] + BOWL[2]) // 2, BOWL[1] + 228, 150; wl = cy - R * 0.5
    d.chord((cx - R, cy - R, cx + R, cy + R), 180 - 30 + 0, 360 + 30, fill=None)
    wat = Image.new("L", (W, H), 0); wd = ImageDraw.Draw(wat); wd.ellipse((cx - R, cy - R, cx + R, cy + R), fill=255); wd.rectangle((0, 0, W, wl + 3 * math.sin(t * 2)), fill=0)
    wc = lerp(P["water"], P["sun"], 0.25 * sunk); im.paste(Image.new("RGB", (W, H), wc), (0, 0), wat); d = ImageDraw.Draw(im, "RGBA")
    gr_ = np.random.default_rng(5)
    for q in range(60):
        gx = cx + gr_.uniform(-0.8, 0.8) * R; gy = cy + R * 0.78 + gr_.uniform(-0.12, 0.1) * R
        if (gx - cx) ** 2 + (gy - cy) ** 2 < (R - 8) ** 2: rr_ = gr_.uniform(4, 9); d.ellipse((gx - rr_, gy - rr_ * 0.7, gx + rr_, gy + rr_ * 0.7), fill=PAL[q % 8])
    for q in range(3):                                                                          # 水草（パッドの強さでゆれる）
        bx = cx - 70 + q * 55; sway = 10 * LV[3, min(n, LV.shape[1] - 1)] * math.sin(t * 1.3 + q)
        pts = [(bx + sway * (k_ / 6) ** 2 + 5 * math.sin(k_ + t), cy + R * 0.75 - k_ * 18) for k_ in range(7)]
        d.line(pts, fill=(110, 170, 120), width=6)
    fx = cx + 0.5 * R * math.sin(2 * math.pi * t / 13.0); facing = 1 if math.cos(2 * math.pi * t / 13.0) > 0 else -1
    fy = wl + 30 + (R * 1.25) * (1 - (min(92, max(64, FISHY[min(n, N)])) - 64) / 28) * 0.85
    wag = math.sin(2 * math.pi * beat * (1 if lvl < 0.6 else 2))
    goldfish(d, fx, fy, 26, facing, wag)
    k = np.searchsorted(BUBB, t, "right")                                                      # 泡: 効果音2（しずく・泡）
    for j in range(max(0, k - 8), k):
        age = t - BUBB[j]
        if age < 2.2:
            for e in range(3):
                by = fy - 10 - age * 70 - e * 16; bx = fx + facing * 30 + 5 * math.sin(age * 6 + e)
                if by > wl: rb = 3 + e * 1.5 + age; d.ellipse((bx - rb, by - rb, bx + rb, by + rb), outline=(255, 255, 255, 230), width=2)
    ripples(d, t, cx, wl, R * 0.4, 2, P["acc"], R * 0.8, 230, 2)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=P["deep"], width=4)
    d.arc((cx - R + 16, cy - R + 16, cx + R - 16, cy + R - 16), 200, 250, fill=(255, 255, 255), width=6)
    d.rectangle((cx - R * 0.62, cy - R * 0.93 - 6, cx + R * 0.62, cy - R * 0.93 + 4), fill=P["card"]); d.ellipse((cx - R * 0.62, cy - R * 0.93 - 12, cx + R * 0.62, cy - R * 0.93 + 8), outline=P["deep"], width=3)
    dep = (fy - wl) / (cy + R - wl) * 24
    d.text((BOWL[0] + 24, BOWL[3] - 30), f"DEPTH {dep:4.1f} cm  NOTE {PCN[int(PIT[min(n, N)]) % 12]}", font=fS, fill=P["ink"])
    # ---- 雨量計 ----
    gx0, gx1, gy0, gy1 = GAU[0] + 40, GAU[0] + 110, GAU[1] + 50, GAU[3] - 22; lvg = GAUGE[min(n, N)] / GTOT
    d.rectangle((gx0, gy0, gx1, gy1), outline=P["deep"], width=3)
    d.rectangle((gx0 + 3, gy1 - (gy1 - gy0 - 6) * lvg * 0.92 - 3, gx1 - 3, gy1 - 3), fill=lerp(P["water"], P["acc"], 0.35))
    sur = gy1 - (gy1 - gy0 - 6) * lvg * 0.92 - 3
    if rv > 0.05 and lvg > 0.01:
        ph = (t * 3) % 1; d.ellipse((gx0 + 35 - 20 * ph, sur - 4 * ph, gx0 + 35 + 20 * ph, sur + 4 * ph), outline=(255, 255, 255, int(255 * (1 - ph))), width=2)
    for q in range(11):
        yy = gy1 - 3 - (gy1 - gy0 - 6) * 0.92 * q / 10; d.line((gx1, yy, gx1 + (14 if q % 5 == 0 else 7), yy), fill=P["sub"], width=2)
        if q % 5 == 0: d.text((gx1 + 18, yy - 7), f"{int(MMTOT * q / 10)}", font=fXS, fill=P["sub"])
    hk = np.searchsorted(HAT, t, "right")
    for j in range(max(0, hk - 3), hk):
        age = t - HAT[j]
        if age < 0.35 and rv > 0.04: yy = gy0 - 30 + age * 260; d.line((gx0 + 30 + (j % 3) * 6, yy, gx0 + 30 + (j % 3) * 6, yy + 12), fill=P["acc"], width=2)
    rx_ = GAU[0] + 180
    d.text((rx_, GAU[1] + 56), f"{rv * 24:4.1f}", font=f(MONOB, 52), fill=P["acc"]); d.text((rx_ + 4, GAU[1] + 116), "mm/h  NOW", font=fS, fill=P["sub"])
    d.text((rx_, GAU[1] + 148), f"{MMTOT * lvg:5.1f} mm", font=f(MONOB, 26), fill=P["ink"]); d.text((rx_ + 4, GAU[1] + 180), "TOTAL", font=fS, fill=P["sub"])
    sx0, sx1, sy1 = rx_, GAU[2] - 22, GAU[3] - 26; pts = []
    for q in range(60):
        nn = max(0, n - (59 - q) * 4); pts.append((sx0 + (sx1 - sx0) * q / 59, sy1 - 34 * float(RAIN[min(nn, N)])))
    d.line(pts, fill=P["hot"], width=2)
    # ---- 空もようの予報（場面ごと）----
    cw_ = (SKY[2] - SKY[0] - 40) / 7
    for j in range(len(NM)):
        rw, cl = divmod(j, 7); x0 = SKY[0] + 20 + cl * cw_; y0 = SKY[1] + 44 + rw * 72
        cur = j == si; past = j < si
        d.rectangle((x0 + 2, y0, x0 + cw_ - 2, y0 + 66), fill=lerp(P["card"], P["water"], 0.5) if past else P["card"], outline=P["hot"] if cur else P["line"], width=3 if cur else 1)
        kind = WX[NM[j]][0]; ic = lerp(P["sub"], P["ink"], 0.3) if (past or cur) else P["line"]
        pul = 1 + (0.1 * math.sin(t * 6) if cur else 0)
        icon(d, x0 + cw_ / 2, y0 + 30, 40 * pul, kind, ic, P["sun"] if (past or cur) else lerp(P["card"], P["sun"], 0.4))
        d.text((x0 + cw_ / 2, y0 + 54), f"{j + 1:02d}", font=fXS, fill=P["hot"] if cur else P["sub"], anchor="ma")
    cloud = int(96 - 70 * sunk - 20 * (1 - min(1, rv * 2)) * (1 - sunk)); hum = int(62 + 30 * rv)
    d.text((SKY[0] + 24, SKY[3] - 34), f"CLOUD {cloud:3d}%  HUMID {hum:2d}%  WIND {1.2 + 4 * rv:3.1f}m/s", font=fXS, fill=P["ink"])
    # ---- 雨の記録（すんだ所を濃くぬる）----
    for b in range(min(NBAR, int(t // BAR) + 1)): log_bar(d, b, True)
    px = lx(t); d.line((px, LY0 - 14, px, LY1 + 2), fill=P["hot"], width=2); d.ellipse((px - 5, LY0 - 19, px + 5, LY0 - 9), fill=P["hot"])
    d.text((LOG[0] + 24, LOG[1] + 34), f"{SEC_N[si]}", font=fXS, fill=P["hot"])
    # ---- 旋律とこたえる音の巻き紙 ----
    rx0, rx1, ry0, ry1 = ROLL[0] + 20, ROLL[2] - 20, ROLL[1] + 46, ROLL[3] - 36; span = 2 * BAR; tl = t - span * 0.5; lo, hi = 62, 92
    for pp in range(lo, hi + 1):
        if pp % 12 in (1, 3, 6, 8, 10): yy = ry1 - (pp - lo) * (ry1 - ry0) / (hi - lo); d.rectangle((rx0, yy - 3, rx1, yy + 3), fill=P["grid"])
    for bb in range(bar - 2, bar + 3):
        xx = rx0 + (bb * BAR - tl) / span * (rx1 - rx0)
        if rx0 <= xx <= rx1: d.line((xx, ry0, xx, ry1), fill=P["line"])
    cur = None
    for lst, col in ((CALLN, P["hot"]), (ANSN, P["acc"])):
        for s_, e_, p_ in lst:
            if e_ < tl or s_ > tl + span: continue
            x0 = max(rx0, rx0 + (s_ - tl) / span * (rx1 - rx0)); x1 = min(rx1, rx0 + (e_ - tl) / span * (rx1 - rx0)); yy = ry1 - (min(hi, max(lo, p_)) - lo) * (ry1 - ry0) / (hi - lo)
            on = s_ <= t < e_
            if on: cur = p_; d.rounded_rectangle((x0 - 3, yy - 9, max(x0 + 6, x1 + 2), yy + 9), 6, fill=lerp(P["card"], col, 0.35))
            d.rounded_rectangle((x0, yy - 5, max(x0 + 3, x1 - 1), yy + 5), 4, fill=col if (on or s_ <= t) else lerp(P["card"], col, 0.35))
    for s_, e_, p_ in RINGN:
        if s_ < tl or s_ > tl + span: continue
        x0 = rx0 + (s_ - tl) / span * (rx1 - rx0); yy = ry1 - (min(hi, max(lo, p_)) - lo) * (ry1 - ry0) / (hi - lo)
        for e in range(3): rr_ = 6 + e * 6; d.ellipse((x0 - rr_, yy - rr_, x0 + rr_, yy + rr_), outline=lerp(P["card"], P["deep"], 0.9 - 0.25 * e), width=2)
    pxr = rx0 + 0.5 * (rx1 - rx0); d.line((pxr, ry0, pxr, ry1), fill=P["ink"], width=2)
    nn_ = (PCN[cur % 12] + str(cur // 12 - 1)) if cur else "--"
    d.text((ROLL[0] + 30, ROLL[3] - 30), f"NOTE {nn_:>4}   CHORD {chord_at(t)}", font=fS, fill=P["ink"])
    d.rectangle((ROLL[2] - 190, ROLL[3] - 27, ROLL[2] - 178, ROLL[3] - 15), fill=P["hot"]); d.text((ROLL[2] - 172, ROLL[3] - 30), "CALL", font=fXS, fill=P["sub"])
    d.rectangle((ROLL[2] - 120, ROLL[3] - 27, ROLL[2] - 108, ROLL[3] - 15), fill=P["acc"]); d.text((ROLL[2] - 102, ROLL[3] - 30), "ANSWER", font=fXS, fill=P["sub"])
    # ---- 楽器の強さ ----
    ly0 = MIX[1] + 44; lh = (MIX[3] - 16 - ly0) / len(GR); bx0 = MIX[0] + 96; bx1 = MIX[2] - 24
    for g, (gn, _) in enumerate(GR):
        v = LV[g, min(n, LV.shape[1] - 1)]; yy = ly0 + g * lh
        d.text((MIX[0] + 24, yy + 2), gn, font=fXS, fill=P["ink"])
        d.rectangle((bx0, yy + 3, bx1, yy + lh - 3), fill=P["grid"])
        c = P["bolt"] if gn == "THUNDER" else P["hot"] if gn in ("CALL",) else P["acc"] if gn in ("ANSWER", "RING") else lerp(P["deep"], PAL[g % 8], 0.4)
        segs = 24; filled = int(v * segs + 0.5)
        for q in range(filled): d.rectangle((bx0 + (bx1 - bx0) * q / segs + 1, yy + 4, bx0 + (bx1 - bx0) * (q + 1) / segs - 2, yy + lh - 4), fill=c)
    # ---- 水たまりのスペクトル ----
    fx0, fx1, fy0, fy1 = PUD[0] + 24, PUD[2] - 24, PUD[1] + 44, PUD[3] - 16; hy = fy0 + (fy1 - fy0) * 0.52
    d.rectangle((fx0, hy, fx1, fy1), fill=lerp(P["card"], P["water"], 0.55 + 0.2 * rv))
    bw = (fx1 - fx0) / NB
    for k_ in range(NB):
        v = float(BARS[k_, col_at(t)]); hh = v * (hy - fy0 - 4); x0 = fx0 + k_ * bw + 2; x1 = fx0 + (k_ + 1) * bw - 2
        c = lerp(P["deep"], P["hot"], max(0, v - 0.55) * 2) if sunk < 0.5 else lerp(P["sun"], P["hot"], v)
        d.rectangle((x0, hy - hh, x1, hy), fill=c)
        wob = 3 * math.sin(t * 5 + k_ * 0.7) * (0.3 + rv)
        d.rectangle((x0 + wob, hy + 2, x1 + wob, hy + 2 + hh * 0.55), fill=lerp(c, (255, 255, 255), 0.55) + (170,))
    d.line((fx0, hy, fx1, hy), fill=P["deep"], width=2)
    pr_ = np.random.default_rng(9); nd = int(40 * rv)
    for q in range(40):
        x0p = pr_.uniform(0, 1); ph = pr_.uniform(0, 1); sp = pr_.uniform(0.7, 1.3)
        if q >= nd: continue
        u = (t * 1.6 * sp + ph) % 1; xx = fx0 + x0p * (fx1 - fx0)
        if u < 0.5: yy = fy0 + (hy - fy0) * (u / 0.5); d.line((xx, yy - 10, xx, yy), fill=P["acc"] + (160,), width=1)
        else:
            a_ = (u - 0.5) / 0.5; rr_ = 4 + 26 * a_; yy = hy + 14 + x0p * (fy1 - hy - 22)
            d.ellipse((xx - rr_, yy - rr_ * 0.25, xx + rr_, yy + rr_ * 0.25), outline=P["deep"] + (int(200 * (1 - a_)),), width=2)
    ripples(d, t, (fx0 + fx1) / 2, hy + 30, (fx1 - fx0) * 0.35, 4, P["hot"], 80, 230, 2)
    # ---- 下の行 ----
    rr = np.random.default_rng(int(beat * 2))
    d.text((M, 1858), "SUNSHINE PIXEL SOUND   ·   RAINY DAY GOLDFISH   ·   ORIGINAL", font=fS, fill=P["sub"])
    d.text((W - M, 1858), " ".join(f"{v_:02X}" for v_ in rr.integers(0, 256, 10)), font=fXS, fill=P["acc"], anchor="ra")
    d.text((M, 1882), f"> SCAN {n:06d}/{N:06d}  " + ("_" if n % 16 < 8 else " "), font=fXS, fill=P["ink"])
    for k9, ((x0p, y0p, x1p, y1p), tw) in enumerate(PANELS):
        d.rectangle((x0p + 20 + tw + 8, y0p + 12, x0p + 20 + tw + 18, y0p + 22), fill=P["hot"] if (int(beat) + k9) % 2 == 0 else P["line"])
    # ---- 画面全体: 場面の変わり目は大きなモザイクから戻る／雷で光る／ランダムで一瞬モノクロ ----
    if si > 0 and since < 0.35: im = mosaic(im, 4 + 60 * (1 - since / 0.35) ** 2)
    eth = env(TH, t, 0.12)
    if eth > 0.05: im = Image.blend(im, Image.new("RGB", im.size, (255, 255, 250)), 0.55 * eth)
    rf = np.random.default_rng(bar * 31 + 5)
    if rf.random() < 0.12 and abs(bi - rf.integers(0, 4)) < 0.15: im = mono(im)
    return im

enc = None; T1 = min(DUR, END) if END else DUR
if not STILLS:
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if not NOAUDIO: cmd += ["-ss", str(START), "-t", str(T1 - START), "-i", SONG, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-shortest"]
    cmd += ["-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT + ".tmp.mp4"]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
frames = range(int(round(START * FPS)), int(round(T1 * FPS))) if not STILLS else [int(float(s) * FPS) for s in STILLS]
for n in frames:
    t = n / FPS; im = frame(n, t)
    if STILLS: os.makedirs("/tmp/cc06v", exist_ok=True); im.save(f"/tmp/cc06v/cc06_{t:06.2f}.png"); print("still", t, flush=True); continue
    enc.stdin.write(np.asarray(im).tobytes())
    if n % 300 == 0: print("frame", n, flush=True)
if enc: enc.stdin.close(); enc.wait(); os.replace(OUT + ".tmp.mp4", OUT); print("ok", OUT)
