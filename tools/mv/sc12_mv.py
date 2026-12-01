"""SC12「12時40分、川ぞいの自転車」の縦長の音楽動画（1080×1920・30fps）。2026-12-02
人間「川沿いの自転車で、インスト曲動画を作りましょう。以前のインスト楽曲と同じような感じにして更に、モザイク、モノクロ場面場面で追加しましょう。背景は全体白で」
  → 同日「動画、この画像だけ使って。あと、モザイクと、モノクロはランダムで入れるのと、切り抜きも入れて。で、ほかはもっと凝った感じにして」
・絵は人間がくれた1枚（自転車の女の子・あじさい・入道雲の坂道）だけを使う。窓では、その絵の中をゆっくり寄ったり流れたりする（場面の強さで切りかえの速さを変える）
・モノクロ・モザイクはランダム（ショットごとにくじ。キック・スネアでも一瞬だけ入る）。場面の変わり目は画面全体が大きなモザイクから戻る
・切り抜き: 女の子と自転車・あじさいの茂み・入道雲を、絵から切りぬいて（OpenCV の GrabCut。白いふちと影のシール）、窓の外へ飛び出させたり、川の地図の上を走らせたりする
・白い計器の画面。配置: 左に縦長の窓／右にフィルムの帯（次のショット）とペダルの歯車／川の地図／旋律の巻き紙／絵の色の見本と楽器の強さ／風のスペクトル（あじさいの花びらが流れる）
使い方: python3 sc12_mv.py <出力.mp4> [<終わりの秒>] [<確認用の秒,秒,…>]   環境変数 IV_START＝この秒から"""
import json, re, subprocess, sys, os, math
import numpy as np, librosa, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

OUT = sys.argv[1]; LIMIT = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else None
STILLS = sys.argv[3].split(",") if len(sys.argv) > 3 else None
START = float(os.environ.get("IV_START", 0))
SONG = "/mnt/user-data/outputs/vt3/all/SC12 12時40分、川ぞいの自転車（仮）v2.mp3"; JS = "/mnt/user-data/outputs/vbq/sc-12-jitensha-v2.json"
IMG = "/mnt/user-data/uploads/65cc0b9d-image.jpg"
W, H, FPS = 1080, 1920, 30
song = json.load(open(JS)); BPM = song["bpm"]; BP = 60 / BPM; BAR = 4 * BP
secs = [s for s in json.load(open(JS + ".secs")) if not s["name"].startswith("_")]
SEC_T = [s["t"] for s in secs]; NM = [s["name"] for s in secs]; CHORDS = song["chords"].split()
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"; JPM = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def f(p, s, i=0): return ImageFont.truetype(p, s, index=i)
fT2 = f(MONO, 20); fS = f(MONO, 15); fXS = f(MONO, 12)
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
PCN = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
def midi(s):
    m = re.match(r"([A-G])([#b]?)(-?\d)", s); return 12 * (int(m[3]) + 1) + NOTE[m[1]] + (1 if m[2] == "#" else -1 if m[2] == "b" else 0)
EN = {"お昼": "AFTER LUNCH", "走り出す": "START PEDALING", "向かい風": "HEADWIND", "川面": "RIVER SURFACE", "橋の下": "UNDER THE BRIDGE", "すれちがう": "PASSING BY",
      "坂道": "DOWNHILL", "立ち上げ": "SPEEDING UP", "川ぞい": "ALONG THE RIVER", "土手": "THE BANK", "鳥": "BIRDS", "ひと休み前": "SLOWING DOWN", "フック": "HOOK",
      "ひと休み": "A SHORT REST", "帰り道": "WAY BACK", "夕方の手前": "BEFORE EVENING", "また来週": "SEE YOU NEXT WEEK"}
SEC_N = [EN.get(x, x) for x in NM]
KIND = {s["name"]: k for s, k in zip(secs, [None] * len(secs))}

# ---------------- 音 ----------------
y, sr = librosa.load(SONG, sr=22050); DUR = len(y) / sr
if LIMIT: DUR = min(DUR, LIMIT)
N = int(DUR * FPS); HOP = sr // 60
st = np.abs(librosa.stft(y, n_fft=2048, hop_length=HOP)); fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
NB = 40; edges = np.geomspace(40, 12000, NB + 1)
BARS = np.stack([st[(fr >= edges[i]) & (fr < max(edges[i + 1], edges[i] + 11))].mean(0) for i in range(NB)])
BARS = 20 * np.log10(np.nan_to_num(BARS) + 1e-6); BARS = np.clip((BARS - np.percentile(BARS, 5)) / (np.percentile(BARS, 99.5) - np.percentile(BARS, 5)), 0, 1)
RMS = librosa.feature.rms(y=y, hop_length=HOP)[0]; RMS = RMS / RMS.max(); RSM = np.convolve(RMS, np.ones(45) / 45, mode="same")
def col_at(t): return min(int(t * 60), len(RMS) - 1)
GR = [("LEAD", "主役の旋律"), ("PEDAL", "ペダル"), ("SPARK", "きらっと"), ("EP", "電子ピアノ"), ("PAD", "パッド"), ("BASS", "ベース"), ("DRUM", None), ("FX", "効果音")]
def group(p):
    if p["instrument"] in ("kick", "snare", "hihat", "tom", "crash"): return 6
    for g, (_, k) in enumerate(GR):
        if k and k in p["role"]: return g
    return 7
LV = np.zeros((len(GR), N + 40)); NOTES = []; KICK = []; SNARE = []
def hit(g, s0, d, strong=1.0):
    i0 = int(s0 * FPS); i1 = int((s0 + d) * FPS)
    for i in range(max(0, i0), min(N + 39, i1 + 8)):
        k = (i - i0) / FPS; v = ((np.exp(-k / 0.3) * 0.6 + 0.4) if i <= i1 else 0.4 * np.exp(-(i - i1) / 3)) * strong; LV[g, i] = max(LV[g, i], v)
for p in song["parts"]:
    g = group(p)
    if p["notes"].startswith("g:"):
        for k, c in enumerate(p["notes"][2:]):
            if c in "xXoO": hit(g, k * BP / 4, BP / 4, 1.0 if c in "XO" else 0.7)
            if c in "xX" and p["instrument"] == "kick": KICK.append(k * BP / 4)
            if c in "xX" and p["instrument"] == "snare": SNARE.append(k * BP / 4)
        continue
    b = 0.0
    for t in p["notes"].split():
        mm = re.match(r"([^:]+):([0-9.]+)", t); nm, d = mm[1], float(mm[2])
        if not nm.startswith("R"):
            hit(g, b * BP, d * BP)
            if g < 6: NOTES.append((b * BP, (b + d) * BP, midi(nm), g))
        b += d
NOTES.sort(); KICK = np.array(sorted(KICK)); SNARE = np.array(sorted(SNARE))
def env(arr, t, tau):
    k = np.searchsorted(arr, t, "right") - 1
    return math.exp(-(t - arr[k]) / tau) if k >= 0 else 0.0
def chord_at(t): return CHORDS[min(int(t // BAR), len(CHORDS) - 1)]
def sec_at(t): return max(0, int(np.searchsorted(SEC_T, t, "right")) - 1)
LEADN = [(s, e, p) for s, e, p, g in NOTES if g == 0]; PEDS = np.array([s for s, e, p, g in NOTES if g == 1])
CHORUS = {"走り出す", "川面", "川ぞい", "フック", "帰り道", "夕方の手前"}

# ---------------- 絵と切り抜き（人間がくれた1枚だけ）----------------
SRC = cv2.imread(IMG); SC4 = 4; BIG = cv2.cvtColor(cv2.resize(SRC, None, fx=SC4, fy=SC4, interpolation=cv2.INTER_LANCZOS4), cv2.COLOR_BGR2RGB)
BIGI = Image.fromarray(BIG).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
def grabcut(poly, fg_rects, bg_rects, box, it=10):
    big = cv2.cvtColor(BIG, cv2.COLOR_RGB2BGR); mask = np.full(big.shape[:2], cv2.GC_BGD, np.uint8)
    cv2.fillPoly(mask, [np.array(poly) * SC4], cv2.GC_PR_FGD)
    for (x0, y0, x1, y1) in fg_rects: mask[y0 * SC4:y1 * SC4, x0 * SC4:x1 * SC4] = cv2.GC_FGD
    for (x0, y0, x1, y1) in bg_rects: mask[y0 * SC4:y1 * SC4, x0 * SC4:x1 * SC4] = cv2.GC_BGD
    bg = np.zeros((1, 65)); fg = np.zeros((1, 65)); cv2.grabCut(big, mask, None, bg, fg, it, cv2.GC_INIT_WITH_MASK)
    m = np.where((mask == 1) | (mask == 3), 255, 0).astype(np.uint8)
    n, lab, stt, _ = cv2.connectedComponentsWithStats(m); keep = np.zeros_like(m)
    for i in range(1, n):
        if stt[i, 4] > 3000: keep[lab == i] = 255
    m = cv2.GaussianBlur(keep, (3, 3), 0); x0, y0, x1, y1 = [v * SC4 for v in box]
    return Image.fromarray(np.dstack([BIG, m])[y0:y1, x0:x1])
# 女の子と自転車（頭・ポニーテール・自転車の前輪まで欠けないように、ふちの多角形と「必ず残す／必ず消す」所を手で決めた）
GIRL = grabcut([(205, 228), (225, 224), (240, 238), (265, 246), (291, 250), (293, 266), (270, 272), (258, 290), (262, 320), (266, 350), (263, 360), (273, 375), (271, 385), (273, 400),
                (276, 425), (271, 472), (250, 477), (235, 452), (229, 446), (212, 441), (194, 438), (183, 420), (184, 372), (170, 345), (172, 322), (193, 308), (199, 280), (203, 255)],
               [(206, 285, 250, 350), (212, 360, 224, 425), (213, 232, 232, 262)],
               [(268, 270, 286, 340), (259, 296, 276, 338), (236, 265, 250, 277), (293, 259, 298, 272), (186, 318, 204, 327), (263, 364, 272, 378)], (165, 220, 300, 480))
def flowers():
    big = cv2.cvtColor(BIG, cv2.COLOR_RGB2BGR); mask = np.zeros(big.shape[:2], np.uint8); bg = np.zeros((1, 65)); fg = np.zeros((1, 65))
    x, y, w, h = [v * SC4 for v in (0, 335, 105, 177)]; cv2.grabCut(big, mask, (x, y, w, h), bg, fg, 6, cv2.GC_INIT_WITH_RECT)
    m = cv2.GaussianBlur(np.where((mask == 1) | (mask == 3), 255, 0).astype(np.uint8), (5, 5), 0)
    return Image.fromarray(np.dstack([BIG, m])[y:y + h, x:x + w])
FLOW = flowers()
def cloud():
    hsv = cv2.cvtColor(cv2.cvtColor(BIG, cv2.COLOR_RGB2BGR), cv2.COLOR_BGR2HSV); x0, y0, x1, y1 = [v * SC4 for v in (30, 28, 190, 140)]
    sub = hsv[y0:y1, x0:x1]; m = ((sub[..., 1] < 75) & (sub[..., 2] > 180)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8))
    n, lab, stt, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(stt[1:, 4]); m = cv2.GaussianBlur(np.where(lab == k, 255, 0).astype(np.uint8), (15, 15), 0)
    return Image.fromarray(np.dstack([BIG[y0:y1, x0:x1], m]))
CLOUD = cloud()
def sticker(im, border=10, shadow=(0, 0, 0, 60)):
    """切り抜きをシールにする: 白いふち＋うすい影"""
    a = np.asarray(im.getchannel("A")); pad = border * 2 + 12
    A = np.pad(a, pad); ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (border * 2 + 1, border * 2 + 1)); dil = cv2.dilate(A, ker)
    out = Image.new("RGBA", (A.shape[1], A.shape[0]), (0, 0, 0, 0))
    sh = Image.fromarray(dil).filter(ImageFilter.GaussianBlur(7)); shl = Image.new("RGBA", out.size, shadow); shl.putalpha(sh.point(lambda v: v * shadow[3] // 255))
    out.alpha_composite(shl, (6, 9)); wl = Image.new("RGBA", out.size, (255, 255, 255, 255)); wl.putalpha(Image.fromarray(dil)); out.alpha_composite(wl)
    out.alpha_composite(im, (pad, pad)); return out
GIRL_S = sticker(GIRL, 12); FLOW_S = sticker(FLOW, 10); CLOUD_S = sticker(CLOUD, 8, (0, 0, 0, 30))
def scaled(im, s):
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
# 絵の色の見本（8色）
small = np.asarray(Image.fromarray(BIG).resize((86, 128))).reshape(-1, 3).astype(np.float32)
_, lab_, cent = cv2.kmeans(small, 8, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 4, cv2.KMEANS_PP_CENTERS)
PAL = [tuple(int(v) for v in c) for c in cent[np.argsort([-(lab_ == i).sum() for i in range(8)])]]
PETAL = [(122, 140, 230), (170, 130, 220), (230, 150, 200), (110, 180, 235), (150, 110, 200)]

# ---------------- 画面の色と枠 ----------------
P = dict(page=(250, 250, 248), card=(255, 255, 255), ink=(28, 32, 40), sub=(132, 138, 150), line=(206, 212, 220), acc=(40, 130, 210), hot=(236, 110, 140), grid=(236, 239, 244), river=(160, 210, 236))
M = 44; PANELS = []
def frame_box(d, b, label, sub):
    x0, y0, x1, y1 = b; C = 14
    d.polygon([(x0 + C, y0), (x1, y0), (x1, y1 - C), (x1 - C, y1), (x0, y1), (x0, y0 + C)], fill=P["card"], outline=P["line"])
    d.line((x0 - 4, y0 + C, x0 + C, y0 - 4), fill=P["acc"], width=3); d.line((x1 + 4, y1 - C, x1 - C, y1 + 4), fill=P["acc"], width=3)
    tw = int(d.textlength(label, font=fS)) + 22
    d.rectangle((x0 + C + 6, y0 + 6, x0 + C + 6 + tw, y0 + 28), outline=P["acc"], width=2); d.text((x0 + C + 17, y0 + 9), label, font=fS, fill=P["acc"])
    if sub: d.text((x1 - 16, y0 + 10), sub, font=fXS, fill=P["sub"], anchor="ra")
    PANELS.append((b, tw))
def lerp(a, b, k): k = min(1, max(0, k)); return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
WIN = (M, 196, 640, 1104); FILM = (664, 196, W - M, 690); PED = (664, 714, W - M, 1104); MAP = (M, 1128, W - M, 1300)
ROLL = (M, 1324, 600, 1590); MIX = (624, 1324, W - M, 1590); WIND = (M, 1614, W - M, 1836)
base = Image.new("RGB", (W, H), P["page"]); d = ImageDraw.Draw(base)
for yy in range(0, H, 24): d.line((0, yy, W, yy), fill=(244, 245, 246))
d.text((M, 62), "12:40, RIVERSIDE BICYCLE", font=f(MONOB, 42), fill=P["ink"]); d.text((M + 2, 116), "12時40分、川ぞいの自転車  ·  SC12  ·  インスト", font=f(JPM, 20), fill=P["acc"])
d.text((M + 2, 146), "MATH ROCK × E.PIANO  ·  144 BPM  ·  C MAJOR  ·  CORE: D E C  ·  ONE PICTURE ONLY", font=fXS, fill=P["sub"])
frame_box(d, WIN, "WINDOW / SAT", ""); frame_box(d, FILM, "FILM / NEXT SHOTS", ""); frame_box(d, PED, "PEDAL GEAR / 3 OVER 4", "")
frame_box(d, MAP, "RIVER MAP", "km"); frame_box(d, ROLL, "MELODY ROLL", "2 BARS"); frame_box(d, MIX, "PALETTE / LAYERS", ""); frame_box(d, WIND, "WIND / SPECTRUM", "40 Hz - 12 kHz")
WX0, WY0, WX1, WY1 = WIN[0] + 12, WIN[1] + 40, WIN[2] - 12, WIN[3] - 14; ww, wh = WX1 - WX0, WY1 - WY0
MX0, MX1, MY = MAP[0] + 30, MAP[2] - 30, (MAP[1] + MAP[3]) // 2 + 18
def river_y(x): return MY + 18 * math.sin((x - MX0) / 70.0) + 8 * math.sin((x - MX0) / 23.0)
for x in range(MX0, MX1): d.line((x, river_y(x) - 8, x, river_y(x) + 8), fill=P["river"])
for j, tj in enumerate(SEC_T):
    x = MX0 + (MX1 - MX0) * tj / DUR if DUR else MX0; d.line((x, river_y(x) - 16, x, river_y(x) + 16), fill=P["line"], width=3)
    if j % 3 == 0: d.text((x + 4, river_y(x) - 34), SEC_N[j][:12], font=fXS, fill=P["sub"])

# ---------------- 窓のショット（1枚の絵の中を動く。モノクロ・モザイクはくじ）----------------
BW, BH = BIG.shape[1], BIG.shape[0]; AR = ww / wh
SPOTS = {"all": (0.5, 0.5, 1.0), "girl": (0.66, 0.66, 2.0), "sky": (0.32, 0.18, 1.7), "town": (0.5, 0.34, 1.8), "flowers": (0.14, 0.82, 2.1), "stairs": (0.88, 0.62, 2.0),
         "road": (0.55, 0.86, 1.8), "pole": (0.8, 0.35, 2.1), "hair": (0.72, 0.5, 2.8), "basket": (0.58, 0.64, 2.6)}
ORDER = ["all", "girl", "sky", "flowers", "town", "hair", "road", "stairs", "basket", "pole"]
rng = np.random.default_rng(1240); SHOTS = []; t = 0.0; k = 0
while t < DUR + 1:
    lv = float(np.mean(RMS[col_at(t):col_at(t + BAR) + 1])) if col_at(t) < len(RMS) - 1 else 0
    L = 2 * BAR if lv < 0.45 else BAR if lv < 0.72 else 2 * BP
    if any(abs(t - s) < 1e-3 for s in SEC_T[1:]): L = 2 * BAR
    spot = ORDER[(k * 3 + int(rng.integers(0, 3))) % len(ORDER)] if k else "all"
    r = rng.random(); eff = "mono" if r < 0.28 else "mosaic" if r < 0.52 else "both" if r < 0.64 else None
    SHOTS.append(dict(t0=t, t1=t + L, spot=spot, eff=eff, z=rng.uniform(1.0, 1.18), dz=rng.uniform(0.04, 0.2) * (1 if rng.random() < 0.6 else -1), dx=rng.uniform(-0.06, 0.06), dy=rng.uniform(-0.05, 0.05)))
    t += L; k += 1
SHT = np.array([s["t0"] for s in SHOTS])
def shot_at(t): return SHOTS[max(0, int(np.searchsorted(SHT, t, "right")) - 1)]
def crop_spot(sh, t, w, h):
    u = (t - sh["t0"]) / max(1e-3, sh["t1"] - sh["t0"]); cx, cy, z0 = SPOTS[sh["spot"]]; z = z0 * (sh["z"] + sh["dz"] * u)
    ar = w / h; cw = min(BW, BH * ar) / z; ch = cw / ar
    x0 = min(max(0, (cx + sh["dx"] * u) * BW - cw / 2), BW - cw); y0 = min(max(0, (cy + sh["dy"] * u) * BH - ch / 2), BH - ch)
    return BIGI.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((w, h), Image.BILINEAR)
def mosaic(im, bs):
    bs = max(2, int(bs)); w0, h0 = im.size; return im.resize((max(1, w0 // bs), max(1, h0 // bs)), Image.BILINEAR).resize((w0, h0), Image.NEAREST)
def mono(im): return ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1).convert("RGB")
def window(t, beat, lvl):
    sh = shot_at(t); im = crop_spot(sh, t, ww, wh); ek = env(KICK, t, 0.18); es = env(SNARE, t, 0.2); r = np.random.default_rng(int(beat * 4) * 13 + 7)
    eff = sh["eff"]
    if es > 0.6 and r.random() < 0.25: eff = "mono" if eff is None else eff                 # スネアで一瞬モノクロ（ランダム）
    if eff in ("mono", "both"): im = mono(im)
    if eff in ("mosaic", "both"): im = mosaic(im, 7 + 16 * ek)
    a = np.asarray(im).astype(np.int16)
    if ek > 0.3 or t - sh["t0"] < 0.2:                                                     # 色ずれ（キック・切りかわり）
        s_ = int(2 + 8 * max(ek, math.exp(-(t - sh["t0"]) / 0.2))); o = a.copy(); o[..., 0] = np.roll(a[..., 0], s_, 1); o[..., 2] = np.roll(a[..., 2], -s_, 1); a = o
    if es > 0.3:                                                                            # 横の帯がずれる
        for _ in range(int(r.integers(2, 5))):
            y0 = int(r.integers(0, wh - 30)); hh = int(r.integers(6, 34)); a[y0:y0 + hh] = np.roll(a[y0:y0 + hh], int(r.integers(-36, 36) * es), 1)
    if es > 0.55 and r.random() < 0.5:                                                      # 白い四角（紙を貼ったような）
        x0, y0 = int(r.integers(0, ww - 120)), int(r.integers(0, wh - 80)); sl = a[y0:y0 + int(r.integers(30, 120)), x0:x0 + int(r.integers(60, 220))]; sl[:] = (sl * 0.2 + 255 * 0.8).astype(np.int16)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA"); dd = ImageDraw.Draw(im)
    # 窓の中の切り抜き: 入道雲が後ろを流れる（静かな場面）、サビでは女の子のシールが拍に合わせてはずむ
    nm = NM[sec_at(t)]
    if nm in ("お昼", "ひと休み", "また来週", "ひと休み前"):
        c = scaled(CLOUD_S, 0.33); im.alpha_composite(c, (int(ww - (t * 12) % (ww + c.width)), 30))
    clock = 12 * 3600 + 40 * 60 + t * 10
    dd.text((22, 16), f"{int(clock // 3600):02d}:{int(clock % 3600 // 60):02d}:{int(clock % 60):02d}", font=f(MONOB, 36), fill=(255, 255, 255), stroke_width=2, stroke_fill=(20, 22, 26))
    tag = {None: "COLOR", "mono": "MONO", "mosaic": "MOSAIC", "both": "MONO+MOSAIC"}[eff]
    dd.text((ww - 18, 20), f"{tag}  #{SHOTS.index(sh):03d}", font=f(MONOB, 16), fill=(255, 255, 255), anchor="ra", stroke_width=2, stroke_fill=(20, 22, 26))
    dd.text((22, wh - 30), sh["spot"].upper(), font=f(MONOB, 16), fill=(255, 255, 255), stroke_width=2, stroke_fill=(20, 22, 26))
    return im.convert("RGB"), sh, eff

GW = scaled(GIRL_S, 0.5); FW = scaled(FLOW_S, 0.42)
def frame(n, t):
    im = base.copy(); d = ImageDraw.Draw(im)
    beat = t / BP; bar = int(beat // 4); bi = beat - bar * 4; si = sec_at(t); lvl = float(RMS[col_at(t)]); pr = t / DUR; nm = NM[si]; since = t - SEC_T[si]
    ek = env(KICK, t, 0.18)
    # 見出しの後ろの入道雲（シール）
    cs = scaled(CLOUD_S, 0.34); im.paste(cs, (int(W - 40 - cs.width + 18 * math.sin(t / 3)), 14), cs)
    d = ImageDraw.Draw(im)
    d.text((W - M, 160), f"SEC {si + 1:02d}/{len(SEC_N)}  {SEC_N[si]}   BAR {bar + 1:03d}.{int(bi) + 1}", font=fS, fill=P["ink"], anchor="ra")
    # ---- 窓 ----
    wim, sh, eff = window(t, beat, lvl); im.paste(wim, (WX0, WY0))
    # ---- フィルムの帯: 次のショット3つ（上へ流れる）----
    fx0, fx1, fy0, fy1 = FILM[0] + 20, FILM[2] - 20, FILM[1] + 44, FILM[3] - 16; k0 = SHOTS.index(sh); th = (fy1 - fy0) / 3 - 8
    u = min(1, (t - sh["t0"]) / 0.3)
    for j in range(4):
        s2 = SHOTS[min(len(SHOTS) - 1, k0 + j)]; yy = fy0 + (j + (1 - u)) * (th + 8) if j else fy0 + (1 - u) * (th + 8)
        if yy > fy1 - 10 or yy + th < fy0: continue
        thumb = crop_spot(s2, s2["t0"], int(fx1 - fx0 - 70), int(th))
        if s2["eff"] in ("mono", "both"): thumb = mono(thumb)
        if s2["eff"] in ("mosaic", "both"): thumb = mosaic(thumb, 8)
        top = int(max(fy0, yy)); cut = top - int(yy); hh = int(min(fy1, yy + th)) - top
        if hh > 4: im.paste(thumb.crop((0, cut, thumb.width, cut + hh)), (int(fx0 + 60), top))
        d.rectangle((fx0 + 58, yy - 2, fx0 + 60 + thumb.width + 1, yy + th + 1), outline=P["hot"] if j == 0 else P["line"], width=2 if j == 0 else 1)
        if fy0 <= yy + 4 <= fy1: d.text((fx0, yy + 4), f"#{k0 + j:03d}", font=fXS, fill=P["hot"] if j == 0 else P["sub"]); d.text((fx0, yy + 22), (s2["eff"] or "color")[:6], font=fXS, fill=P["sub"])
    for yy in range(int(fy0), int(fy1), 14): d.rectangle((fx0 + 40, yy, fx0 + 48, yy + 7), fill=P["line"]); d.rectangle((fx1 - 6, yy, fx1 + 2, yy + 7), fill=P["line"])
    # ---- ペダルの歯車（ペダルのギターが鳴るたびに 1/9 回る。3つの点は 3つ割り）----
    cx, cy, R = (PED[0] + PED[2]) // 2, PED[1] + 200, 118; kk = int(np.searchsorted(PEDS, t, "right")) - 1
    ang = (kk + 1 - math.exp(-(t - PEDS[kk]) / 0.08) if kk >= 0 else 0) * 2 * math.pi / 9
    teeth = []
    for q in range(36):
        a0 = ang + 2 * math.pi * q / 36; r_ = R if q % 2 == 0 else R - 14; teeth += [(cx + r_ * math.cos(a0), cy + r_ * math.sin(a0))]
    d.polygon(teeth, fill=lerp(P["card"], P["river"], 0.35 + 0.5 * lvl), outline=P["acc"])
    d.ellipse((cx - R + 34, cy - R + 34, cx + R - 34, cy + R - 34), fill=P["card"], outline=P["line"], width=2)
    for q in range(5): a0 = ang + 2 * math.pi * q / 5; d.line((cx, cy, cx + (R - 36) * math.cos(a0), cy + (R - 36) * math.sin(a0)), fill=P["line"], width=5)
    for q in range(3):
        a0 = 2 * math.pi * q / 3 - math.pi / 2; age = (t - PEDS[kk]) if kk >= 0 and kk % 3 == q else 9
        c = lerp(P["grid"], P["hot"], max(0, 1 - age / 0.45)); d.ellipse((cx + (R + 24) * math.cos(a0) - 13, cy + (R + 24) * math.sin(a0) - 13, cx + (R + 24) * math.cos(a0) + 13, cy + (R + 24) * math.sin(a0) + 13), fill=c, outline=P["line"])
    d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=P["ink"])
    d.text((cx, PED[3] - 32), f"3:4   STROKE x{max(0, kk + 1):04d}   {14 + 12 * float(RSM[col_at(t)]):4.1f} km/h", font=fS, fill=P["ink"], anchor="ma")
    # ---- 川の地図: 女の子のシールが川ぞいを走る。あじさいは通りすぎた場面の印で咲く ----
    for j, tj in enumerate(SEC_T):
        if tj <= t and j > 0:
            x = MX0 + (MX1 - MX0) * tj / DUR; age = t - tj; s_ = 0.045 * min(1, age / 0.3) * (1 + 0.25 * math.exp(-age / 0.2))
            fl = scaled(FLOW_S, s_); im.paste(fl, (int(x - fl.width / 2), int(river_y(x) + 6)), fl)
    x = MX0 + (MX1 - MX0) * pr; bob = 4 * abs(math.sin(math.pi * beat)); gs = scaled(GIRL_S, 0.085)
    for kq in range(1, 24):
        xx = x - kq * 7
        if xx > MX0: d.ellipse((xx - 2, river_y(xx) - 2, xx + 2, river_y(xx) + 2), fill=lerp(P["card"], P["acc"], 1 - kq / 24))
    im.paste(gs, (int(x - gs.width / 2), int(river_y(x) - gs.height + 6 - bob)), gs); d = ImageDraw.Draw(im)
    d.text((MAP[0] + 30, MAP[1] + 40), f"{pr * 6.2:4.2f} km", font=f(MONOB, 24), fill=P["ink"])
    # ---- 旋律の巻き紙（光る尾つき）----
    rx0, rx1, ry0, ry1 = ROLL[0] + 20, ROLL[2] - 20, ROLL[1] + 46, ROLL[3] - 36; span = 2 * BAR; tl = t - span * 0.5; lo, hi = 62, 90
    for pp in range(lo, hi + 1):
        if pp % 12 in (1, 3, 6, 8, 10): yy = ry1 - (pp - lo) * (ry1 - ry0) / (hi - lo); d.rectangle((rx0, yy - 3, rx1, yy + 3), fill=P["grid"])
    for bb in range(bar - 2, bar + 3):
        xx = rx0 + (bb * BAR - tl) / span * (rx1 - rx0)
        if rx0 <= xx <= rx1: d.line((xx, ry0, xx, ry1), fill=P["line"])
    cur = None
    for s_, e_, p_ in LEADN:
        if e_ < tl or s_ > tl + span: continue
        x0 = max(rx0, rx0 + (s_ - tl) / span * (rx1 - rx0)); x1 = min(rx1, rx0 + (e_ - tl) / span * (rx1 - rx0)); yy = ry1 - (min(hi, max(lo, p_)) - lo) * (ry1 - ry0) / (hi - lo)
        on = s_ <= t < e_
        if on: cur = p_; d.rounded_rectangle((x0 - 3, yy - 9, max(x0 + 6, x1 + 2), yy + 9), 6, fill=lerp(P["card"], P["hot"], 0.35))
        d.rounded_rectangle((x0, yy - 5, max(x0 + 3, x1 - 1), yy + 5), 4, fill=P["hot"] if on else (P["acc"] if s_ <= t else P["line"]))
    px = rx0 + 0.5 * (rx1 - rx0); d.line((px, ry0, px, ry1), fill=P["hot"], width=2)
    nn = (PCN[cur % 12] + str(cur // 12 - 1)) if cur else "--"
    d.text((ROLL[0] + 30, ROLL[3] - 30), f"NOTE {nn:>4}    CHORD {chord_at(t)}", font=fS, fill=P["ink"])
    # ---- 絵の色の見本と、楽器の強さ ----
    sx0 = MIX[0] + 24; sy0 = MIX[1] + 46; sw = (MIX[2] - MIX[0] - 48) / 8
    for j, c in enumerate(PAL):
        v = float(BARS[j * 5:(j + 1) * 5, col_at(t)].mean()); hgt = 24 + 26 * v
        d.rectangle((sx0 + j * sw + 2, sy0 + 50 - hgt, sx0 + (j + 1) * sw - 2, sy0 + 50), fill=c)
    d.text((sx0, sy0 + 56), "PALETTE FROM THE PICTURE", font=fXS, fill=P["sub"])
    ly0 = sy0 + 82; lh = (MIX[3] - 20 - ly0) / len(GR)
    for g, (gn, _) in enumerate(GR):
        v = LV[g, min(n, LV.shape[1] - 1)]; yy = ly0 + g * lh
        d.text((sx0, yy + 2), gn, font=fXS, fill=P["ink"]); bx0 = sx0 + 60; bx1 = MIX[2] - 24
        d.rectangle((bx0, yy + 3, bx1, yy + lh - 4), fill=P["grid"]); d.rectangle((bx0, yy + 3, bx0 + (bx1 - bx0) * v, yy + lh - 4), fill=lerp(P["river"], PAL[g % 8], 0.6))
    # ---- 風のスペクトル＋あじさいの花びら ----
    fx0, fx1, fy0, fy1 = WIND[0] + 24, WIND[2] - 24, WIND[1] + 44, WIND[3] - 18; cxm = (fx0 + fx1) / 2
    for k in range(NB // 2):
        v = float(BARS[2 * k:2 * k + 2, col_at(t)].mean()); yy = fy1 - k * (fy1 - fy0) / (NB // 2); L = v * (fx1 - fx0) / 2
        d.line((cxm - L, yy, cxm + L, yy), fill=lerp(P["river"], P["acc"], v), width=3)
    pr_ = np.random.default_rng(77); spd = 80 + 420 * float(RSM[col_at(t)])
    for q in range(46):
        x0p = pr_.uniform(0, 1); y0p = pr_.uniform(0, 1); sp = pr_.uniform(0.6, 1.4); rr = pr_.uniform(3, 7); c = PETAL[q % 5]
        xx = fx0 + ((x0p * (fx1 - fx0) + t * spd * sp) % (fx1 - fx0)); yy = fy0 + y0p * (fy1 - fy0) + 6 * math.sin(t * 2 + q)
        d.ellipse((xx - rr, yy - rr * 0.7, xx + rr, yy + rr * 0.7), fill=c)
    # ---- 切り抜きのシール: サビの小節の頭で、女の子が窓の外へ飛び出す（窓の右下から右の欄へ）----
    if nm in CHORUS:
        ph = (beat % 8) / 8; pop = math.exp(-((beat % 8)) / 1.6)
        s_ = 0.42 + 0.06 * pop; g = scaled(GIRL_S, s_); gx = int(WIN[2] - g.width * 0.55 + 10 * math.sin(beat * math.pi / 2)); gy = int(WIN[3] - g.height + 40 - 18 * pop)
        im.paste(g, (gx, gy), g)
    if nm in ("坂道", "フック", "向かい風", "すれちがう"):                                     # あじさいの茂みのシールが、窓の左下でキックに合わせてはずむ
        s_ = 0.36 * (1 + 0.08 * ek); fl = scaled(FLOW_S, s_); im.paste(fl, (WIN[0] - 30, int(WIN[3] - fl.height * 0.8)), fl)
    d = ImageDraw.Draw(im)
    rr = np.random.default_rng(int(beat * 2))
    d.text((M, 1858), "SUNSHINE PIXEL SOUND   ·   12:40, RIVERSIDE BICYCLE   ·   ORIGINAL", font=fS, fill=P["sub"])
    d.text((W - M, 1858), " ".join(f"{v_:02X}" for v_ in rr.integers(0, 256, 10)), font=fXS, fill=P["acc"], anchor="ra")
    d.text((M, 1882), f"> SCAN {n:06d}/{N:06d}  " + ("_" if n % 16 < 8 else " "), font=fXS, fill=P["ink"])
    for k9, ((x0p, y0p, x1p, y1p), tw) in enumerate(PANELS):
        d.rectangle((x0p + 20 + tw + 8, y0p + 12, x0p + 20 + tw + 18, y0p + 22), fill=P["acc"] if (int(beat) + k9) % 2 == 0 else P["line"])
    # ---- 画面全体: 場面の変わり目は大きなモザイクから戻る。ランダムで一瞬モノクロ ----
    if si > 0 and since < 0.35: im = mosaic(im, 4 + 60 * (1 - since / 0.35) ** 2)
    rf = np.random.default_rng(bar * 31 + 5)
    if rf.random() < 0.12 and abs(bi - rf.integers(0, 4)) < 0.15: im = mono(im)
    return im

enc = None
if not STILLS:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-ss", str(START), "-t", str(DUR - START), "-i", SONG, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
frames = range(int(START * FPS), N) if not STILLS else [int(float(s) * FPS) for s in STILLS]
for n in frames:
    t = n / FPS; im = frame(n, t)
    if STILLS: os.makedirs("/tmp/iv", exist_ok=True); im.save(f"/tmp/iv/sc12_{t:06.2f}.png"); continue
    enc.stdin.write(np.asarray(im).tobytes())
if enc: enc.stdin.close(); enc.wait(); os.replace(OUT + ".tmp.mp4", OUT); print("ok", OUT)
