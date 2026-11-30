"""「不死鳥の唐揚げ」の縦長の音楽動画（Instagram 用 1080×1920・30fps）。2026-11-30
人間「インスタ曲はこの動画の女の子を抜いて動画の配置、グラフ等を変化させて動画作成して。」（見本: FOOTPRINTS FOR TWO の計器の画面 footprints_viz.py）
見本との違い:
・女の子はいない。上の大きな窓は、人間がくれた唐揚げの絵（拍で少し近づく・炎のゆらぎ）。鳥がよみがえる「ケーン」で、窓が光って「REVIVED」と数が1つ増える
・色: 雪の青と白 → 夜の屋台の炭色（黒っぽい地）に、油の金色・炎のオレンジ・赤
・丸い波形 → 半円の温度計（油の温度。曲の大きさで針が動く）
・縦のメーター → 横のメーター（パートごと。歌 VOX も入れる）
・足あとの道のり → 串（場面ごとに唐揚げが1つずつ刺さっていく）
・楽譜のロール → 歌の線（歌の高さを線でつなぎ、ひらがなを上に書く）
・鏡写しのスペクトル → 下から立ちのぼる炎のスペクトル
・歌詞の窓（日本語・カラオケのように黄色にぬられる・英訳つき）を足した
使い方: python3 karaage_viz.py <出力.mp4> [<秒で切る>] [<確認用の秒,秒,…（PNG だけ書く）>]"""
import json, re, subprocess, sys, os, math
import numpy as np, librosa
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SONG = os.environ.get("KV_SONG", "/mnt/user-data/outputs/vt3/all/CM01 不死鳥の唐揚げ（歌：重音テト・仮）v2.mp3")
SJ = os.environ.get("KV_JSON", "/mnt/user-data/outputs/vbq/cm-01-karaage-v2vo.json")
IMG = os.environ.get("KV_IMG", "/tmp/karaage_img.jpg")
ROWS = os.environ.get("KV_ROWS", "/tmp/karaage_rows.json")
ENJ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "karaage_en.json")
OUT = sys.argv[1]
LIMIT = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else None
STILLS = sys.argv[3].split(",") if len(sys.argv) > 3 else None
W, H, FPS = 1080, 1920, 30
BPM = 170; BP = 60 / BPM; BAR = 4 * BP

PAGE = (24, 20, 20); CARD = (36, 30, 29); INK = (250, 236, 214); SUB = (168, 142, 120); LINE = (84, 66, 58); GRID = (56, 46, 42)
GOLD = (255, 196, 64); ORG = (255, 128, 32); RED = (232, 52, 40); OIL = (200, 150, 60); DARKO = (120, 64, 30)
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
JPB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"; JPM = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def f(p, s, i=0): return ImageFont.truetype(p, s, index=i)
fT2 = f(MONO, 20); fS = f(MONO, 15); fXS = f(MONO, 12); fJ = f(JPB, 52); fJs = f(JPM, 16); fE = f(MONOB, 22); fK = f(JPM, 14)

song = json.load(open(SJ)); secs = [s for s in json.load(open(SJ + ".secs")) if not s["name"].startswith("_")]
EN_SEC = {"屋台": "FOOD STALL", "揚げる": "INTO THE OIL", "サビ半": "HOT HOT", "よみがえる": "REVIVAL", "ドロップ1": "DROP", "DJのソロ": "DJ SOLO", "レモン": "LEMON",
          "鍵盤のソロ": "KEYS SOLO", "立ち上げ": "BUILD", "冬": "WINTER", "立ち上げ2": "BUILD 2", "けむり": "SMOKE", "サビ": "CHORUS", "止まる": "SIZZLE",
          "ふーふー": "BLOW ON IT", "ラップ": "RAP", "夜の油": "MIDNIGHT OIL", "ぽかぽか": "TOASTY", "サビ半2": "HOT HOT 2", "にせの立ち上げ": "FAKE BUILD", "いただきます": "ITADAKIMASU"}
SEC_T = [s["t"] for s in secs]; SEC_N = [EN_SEC.get(s["name"], s["name"]) for s in secs]

NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def midi(s):
    m = re.match(r"([A-G])([#b]?)(-?\d)", s); n = NOTE[m[1]] + (1 if m[2] == "#" else -1 if m[2] == "b" else 0)
    return 12 * (int(m[3]) + 1) + n
GROUPS = ["VOX", "KEYS", "SAW", "LEAD", "BASS", "DRUMS", "FX/DJ"]
def group(p):
    r = p["role"]
    if p["instrument"] in ("kick", "snare", "hihat", "tom", "crash"): return 5
    if "効果音" in r or "DJ" in r: return 6
    if p["instrument"] == "bass": return 4
    if "スーパーソウ" in r: return 2
    if p["instrument"] == "keys" or "キーボード" in r: return 1
    return 3
y, sr = librosa.load(SONG, sr=22050); DUR = len(y) / sr
if LIMIT: DUR = min(DUR, LIMIT)
N = int(DUR * FPS)
LV = np.zeros((7, N + 2))
def hit(g, s0, d, strong=1.0):
    i0 = int(s0 * FPS); i1 = int((s0 + d) * FPS)
    for i in range(max(0, i0), min(N + 1, i1 + 8)):
        k = (i - i0) / FPS; v = ((np.exp(-k / 0.3) * 0.6 + 0.4) if i <= i1 else 0.4 * np.exp(-(i - i1) / 3)) * strong
        LV[g, i] = max(LV[g, i], v)
for p in song["parts"]:
    g = group(p)
    if p["notes"].startswith("g:"):
        for k, c in enumerate(p["notes"][2:]):
            if c in "xXoO": hit(g, k * BP / 4, BP / 4, 1.0 if c in "XO" else 0.7)
        continue
    b = 0.0
    for t in p["notes"].split():
        mm = re.match(r"([^:]+):([0-9.]+)", t); nm, d = mm[1], float(mm[2])
        if not nm.startswith("R"): hit(g, b * BP, d * BP)
        b += d
VN = []                                                                    # 歌の音（始まり・長さ・高さ・かな）
b = 0.0
for t in song["vocals"][0]["notes"].split():
    p_ = t.split(":"); d = float(p_[1])
    if not p_[0].startswith("R"): VN.append((b * BP, d * BP, midi(p_[0]), p_[2] if len(p_) > 2 else "")); hit(0, b * BP, d * BP)
    b += d
VS = np.array([v[0] for v in VN]); VE = np.array([v[0] + v[1] for v in VN]); VP = np.array([v[2] for v in VN])

HOP = sr // 60
st = np.abs(librosa.stft(y, n_fft=2048, hop_length=HOP)); fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
NB = 40; edges = np.geomspace(40, 12000, NB + 1)
BARS = np.stack([st[(fr >= edges[i]) & (fr < max(edges[i + 1], edges[i] + 11))].mean(0) for i in range(NB)])
BARS = 20 * np.log10(np.nan_to_num(BARS) + 1e-6); BARS = np.clip((BARS - np.percentile(BARS, 5)) / (np.percentile(BARS, 99.5) - np.percentile(BARS, 5)), 0, 1)
RMS = librosa.feature.rms(y=y, hop_length=HOP)[0]; RMS = RMS / RMS.max()
RSM = np.convolve(RMS, np.ones(45) / 45, mode="same")                     # 温度計はゆっくり動く
def col_at(t): return min(int(t * 60), len(RMS) - 1)

rows = json.load(open(ROWS)); EN = json.load(open(ENJ))
units = []
for r in rows:
    u = units[-1] if units else None
    if u and r["bar"] == u["rows"][-1]["bar"] + 1 and len(u["rows"]) < 2 and sum(len(x["text"]) for x in u["rows"]) + len(r["text"]) <= 14: u["rows"].append(r)
    else: units.append({"rows": [r]})
assert len(units) == len(EN)
for k, u in enumerate(units):
    u["en"] = EN[k]; u["start"] = u["rows"][0]["start"] - 0.25
    nxt = units[k + 1]["rows"][0]["start"] - 0.25 if k + 1 < len(units) else DUR
    u["end"] = min(nxt, u["rows"][-1]["end"] + 1.6)
REV = [r["start"] for r in rows if "ケーン" in r["text"] or "復活" in r["text"]]      # 鳥がよみがえる時刻

M = 44
HERO = (M, 180, W - M, 760); GAUGE = (M, 784, 420, 1060); METER = (444, 784, W - M, 1060)
LYR = (M, 1084, W - M, 1322); VLINE = (M, 1346, W - M, 1580); FLAME = (M, 1604, W - M, 1830)
PANELS = []
def frame_box(d, b, label, sub=""):
    x0, y0, x1, y1 = b; C = 16
    d.polygon([(x0, y0), (x1 - C, y0), (x1, y0 + C), (x1, y1), (x0 + C, y1), (x0, y1 - C)], fill=CARD, outline=LINE)
    for (xa, ya, xb, yb) in ((x0 - 3, y0 - 3, x0 + 24, y0 - 3), (x0 - 3, y0 - 3, x0 - 3, y0 + 24), (x1 + 3, y1 + 3, x1 - 24, y1 + 3), (x1 + 3, y1 + 3, x1 + 3, y1 - 24)):
        d.line((xa, ya, xb, yb), fill=ORG, width=3)
    tw = int(d.textlength(label, font=fS)) + 24
    d.rectangle((x0 + 10, y0 - 10, x0 + 10 + tw, y0 + 12), fill=ORG); d.text((x0 + 22, y0 - 7), label, font=fS, fill=(30, 18, 12))
    if sub: d.text((x1 - 20, y0 + 8), sub, font=fXS, fill=SUB, anchor="ra")
    for k, xx in enumerate(range(x0 + C + 10, x1 - C - 10, 10)):
        d.line((xx, y1 - 1, xx, y1 - (6 if k % 5 == 0 else 3)), fill=SUB if k % 5 == 0 else LINE, width=1)
    PANELS.append((b, tw))

base = Image.new("RGB", (W, H), PAGE)
rng = np.random.default_rng(7)
arr = np.asarray(base).astype(np.int16) + rng.normal(0, 2.2, (H, W, 1)).astype(np.int16)
for xx in range(0, W, 18): arr[:, xx] += 3
base = Image.fromarray(arr.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(base)
d.text((M, 66), "PHOENIX KARAAGE", font=f(MONOB, 46), fill=INK)
d.text((M + 2, 124), "不死鳥の唐揚げ  ·  歌：重音テト", font=f(JPM, 20), fill=GOLD)
d.text((M + 2, 152), "STREET FOOD STALL  ·  170 BPM  ·  D MAJOR  ·  KYAAAN!", font=fXS, fill=SUB)
for x in range(M, W - M, 22): d.line((x, 170, x + 11, 170), fill=ORG if (x // 22) % 3 else RED, width=3)
frame_box(d, HERO, "CAM 01 / STALL", ""); frame_box(d, GAUGE, "OIL TEMP", "°C"); frame_box(d, METER, "MIXER / HEAT", "7 CH")
frame_box(d, LYR, "LYRICS / 歌詞".replace("歌詞", "JP+EN"), ""); frame_box(d, VLINE, "VOCAL LINE", "TETO"); frame_box(d, FLAME, "FLAME SPECTRUM", "40 Hz - 12 kHz")
d.text((M, 1858), "SUNSHINE PIXEL SOUND   ·   PHOENIX KARAAGE   ·   ORIGINAL", font=fS, fill=SUB)
# 温度計（半円）
GX, GY, GR = (GAUGE[0] + GAUGE[2]) // 2, GAUGE[3] - 70, 132
for k in range(0, 61):
    a = math.pi + math.pi * k / 60; L_ = 16 if k % 10 == 0 else 7; c = (GOLD if k < 30 else ORG if k < 48 else RED) if k % 10 == 0 else LINE
    d.line((GX + (GR - L_) * math.cos(a), GY + (GR - L_) * math.sin(a), GX + GR * math.cos(a), GY + GR * math.sin(a)), fill=c, width=2)
    if k % 10 == 0: d.text((GX + (GR - 32) * math.cos(a), GY + (GR - 32) * math.sin(a)), str(140 + k), font=fXS, fill=SUB, anchor="mm")
d.arc((GX - GR - 8, GY - GR - 8, GX + GR + 8, GY + GR + 8), 180, 360, fill=LINE, width=2)
# ミキサーの名前
MX0, MX1 = METER[0] + 92, METER[2] - 64; MY0 = METER[1] + 36; MH = (METER[3] - 30 - MY0) / 7
for g, nm in enumerate(GROUPS): d.text((METER[0] + 22, MY0 + g * MH + 6), nm, font=fXS, fill=INK)
# 歌の線の目もり
VX0, VX1 = VLINE[0] + 50, VLINE[2] - 18; VY0, VY1 = VLINE[1] + 46, VLINE[3] - 22; PMIN, PMAX = 55, 80
def vy(p): return VY1 - (p - PMIN) / (PMAX - PMIN) * (VY1 - VY0)
for p in range(PMIN, PMAX + 1):
    if p % 12 in (2, 9): d.line((VX0, vy(p), VX1, vy(p)), fill=GRID, width=1); d.text((VLINE[0] + 14, vy(p) - 7), ("D" if p % 12 == 2 else "A") + str(p // 12 - 1), font=fXS, fill=OIL)

# 唐揚げの絵（上の窓）
HX0, HY0, HX1, HY1 = HERO[0] + 10, HERO[1] + 18, HERO[2] - 10, HERO[3] - 44
hw, hh = HX1 - HX0, HY1 - HY0
SRC = Image.open(IMG).convert("RGB"); BIG = SRC.resize((int(hw * 1.12), int(hw * 1.12 * SRC.height / SRC.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
def hero_frame(t, beat, lvl, flash):
    z = 1.0 + 0.03 * math.sin(2 * math.pi * t / 9) + 0.025 * max(0, 1 - (beat % 1) * 3) * lvl
    cw, ch = hw / z, hh / z; cx = BIG.width / 2 + 14 * math.sin(t / 5.3); cy = BIG.height / 2 - 6
    im = BIG.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((hw, hh), Image.BILINEAR)
    a = np.asarray(im).astype(np.float32)
    fl = 1 + 0.03 * math.sin(t * 10.7) + 0.02 * math.sin(t * 27.1) + 0.25 * flash
    a[..., 0] *= fl; a[..., 1] *= 1 + (fl - 1) * 0.8; a[..., 2] *= 1 + (fl - 1) * 0.4
    a[::3] *= 0.97
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def karaoke(d, cx, y, text, frac, font):
    tw = d.textlength(text, font=font); x0 = cx - tw / 2
    for dx in (-3, 0, 3):
        for dy in (-3, 0, 3):
            if dx or dy: d.text((x0 + dx, y + dy), text, font=font, fill=(150, 40, 10))
    d.text((x0, y), text, font=font, fill=INK)
    if frac > 0:
        m = Image.new("L", (int(tw) + 6, font.size + 20), 0); ImageDraw.Draw(m).text((0, 0), text, font=font, fill=255)
        cut = int(tw * min(1, frac)); m2 = Image.new("L", m.size, 0); m2.paste(m.crop((0, 0, cut, m.height)), (0, 0))
        d._image.paste(Image.new("RGB", m.size, GOLD), (int(x0), int(y)), m2)

enc = None
if not STILLS:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-t", str(DUR), "-i", SONG, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
frames = range(N) if not STILLS else [int(float(s) * FPS) for s in STILLS]
SKEW = [s for s in range(len(SEC_T))]
for n in frames:
    t = n / FPS; beat = t / BP; bar = int(beat // 4); bi = beat - bar * 4
    si = max(0, int(np.searchsorted(SEC_T, t, "right")) - 1); lvl = float(RMS[col_at(t)])
    nrev = int(np.searchsorted(REV, t, "right")); since = t - REV[nrev - 1] if nrev else 99; flash = max(0, 1 - since / 0.8)
    im = base.copy(); d = ImageDraw.Draw(im)
    d.text((W - M, 70), f"SEC {si + 1:02d}/{len(SEC_N)}  {SEC_N[si]}", font=fT2, fill=INK, anchor="ra")
    d.text((W - M, 100), f"{int(t // 60):02d}:{t % 60:04.1f}   BAR {bar + 1:03d}.{int(bi) + 1}", font=fS, fill=GOLD, anchor="ra")
    # 上の窓
    hp = hero_frame(t, beat, lvl, flash); hd = ImageDraw.Draw(hp)
    if flash > 0:
        txt = "REVIVED!"; ft = f(MONOB, int(60 + 30 * (1 - flash)))
        hd.text((hw / 2, hh * 0.18), txt, font=ft, fill=(255, int(220 * flash + 30), 60), anchor="mm", stroke_width=4, stroke_fill=(120, 20, 0))
    hd.rectangle((14, hh - 76, 250, hh - 16), fill=(20, 14, 12)); hd.text((24, hh - 72), f"REVIVE x{nrev:02d}", font=f(MONOB, 30), fill=GOLD); hd.text((26, hh - 36), "PHOENIX COUNTER", font=fXS, fill=SUB)
    hd.text((hw - 40, 18), "LIVE", font=fS, fill=INK, anchor="ra")
    if int(t * 2) % 2: hd.ellipse((hw - 30, 20, hw - 18, 32), fill=RED)
    im.paste(hp, (HX0, HY0))
    # 串（場面ごとに唐揚げが1つずつ）
    sy = HERO[3] - 22; sx0, sx1 = HERO[0] + 30, HERO[2] - 40
    d.line((sx0, sy, sx1 + 20, sy), fill=OIL, width=4); d.polygon([(sx1 + 20, sy - 6), (sx1 + 36, sy), (sx1 + 20, sy + 6)], fill=OIL)
    for j in range(len(SEC_T)):
        x = sx0 + (sx1 - sx0) * (SEC_T[j] / DUR); done = j <= si
        if done:
            r_ = 9 if j == si else 7; c = GOLD if j == si else (214, 140, 52)
            d.ellipse((x - r_, sy - r_, x + r_, sy + r_), fill=c, outline=DARKO)
        else: d.ellipse((x - 3, sy - 3, x + 3, sy + 3), fill=LINE)
    px = sx0 + (sx1 - sx0) * t / DUR; d.line((px, sy - 14, px, sy + 14), fill=RED, width=2)
    # 温度計
    v = float(RSM[col_at(t)]); temp = 140 + 60 * v; a = math.pi + math.pi * (temp - 140) / 60
    d.line((GX, GY, GX + (GR - 22) * math.cos(a), GY + (GR - 22) * math.sin(a)), fill=RED, width=5); d.ellipse((GX - 10, GY - 10, GX + 10, GY + 10), fill=GOLD, outline=RED, width=2)
    d.text((GX, GY + 26), f"{temp:5.1f} °C", font=f(MONOB, 30), fill=GOLD if temp < 185 else RED, anchor="ma")
    for k in range(6):                                                      # 泡
        bx = GAUGE[0] + 30 + (k * 53 + int(t * 40 * (1 + k % 3))) % (GAUGE[2] - GAUGE[0] - 60); byy = GAUGE[1] + 40 + ((k * 37 - int(t * 60 * (0.5 + lvl))) % 60)
        d.ellipse((bx, byy, bx + 4 + k % 3 * 2, byy + 4 + k % 3 * 2), outline=OIL)
    # 横のミキサー
    for g in range(7):
        vv = LV[g, n] if n < LV.shape[1] else 0; k2 = int(round(vv * 24)); yy = MY0 + g * MH + 4
        for j in range(24):
            x = MX0 + j * (MX1 - MX0) / 24; c = (GOLD if j < 14 else ORG if j < 20 else RED) if j < k2 else GRID
            d.rectangle((x, yy, x + (MX1 - MX0) / 24 - 3, yy + MH - 12), fill=c)
        d.text((METER[2] - 18, yy + 2), f"{int(vv * 99):02d}", font=fXS, fill=SUB, anchor="ra")
    # 歌詞
    cur = next((u for u in units if u["start"] <= t < u["end"]), None)
    if cur:
        rws = cur["rows"]; ly0 = LYR[1] + 26 if len(rws) == 2 else LYR[1] + 52
        for j, r in enumerate(rws):
            frac = (t - r["start"]) / max(0.1, r["end"] - r["start"])
            karaoke(d, W / 2, ly0 + j * 66, r["text"], frac, fJ)
        e = cur["en"]; ef = fE
        while d.textlength(e, font=ef) > LYR[2] - LYR[0] - 60: ef = f(MONOB, ef.size - 1)
        d.text((W / 2, LYR[3] - 46), e, font=ef, fill=(255, 214, 160), anchor="ma")
    # 歌の線
    span = 5 * BAR; tl = t - span * 0.35
    def vx(tt): return VX0 + (tt - tl) / span * (VX1 - VX0)
    for bb in range(bar - 3, bar + 6):
        x = vx(bb * BAR)
        if VX0 <= x <= VX1: d.line((x, VY0, x, VY1), fill=GRID, width=1); d.text((x + 3, VY0 - 18), str(bb + 1), font=fXS, fill=SUB)
    sel = np.nonzero((VE > tl) & (VS < tl + span))[0]; prev = None
    for i in sel:
        x0, x1 = max(VX0, vx(VS[i])), min(VX1, vx(VE[i])); yy = vy(min(PMAX, max(PMIN, VP[i]))); on = VS[i] <= t < VE[i]; past = VE[i] <= t
        if prev and VS[i] - prev[2] < 0.3 and prev[0] >= VX0: d.line((prev[0], prev[1], x0, yy), fill=(GOLD if past else LINE), width=2)
        d.line((x0, yy, x1, yy), fill=(RED if on else GOLD if past else OIL), width=5 if on else 4)
        if on: d.ellipse((x0 - 7, yy - 7, x0 + 7, yy + 7), outline=RED, width=3)
        if VN[i][3] and x1 - x0 > 4 and VX0 <= x0 <= VX1 - 10: d.text((x0, yy - 24), VN[i][3], font=fK, fill=(INK if on or past else SUB))
        prev = (x1, yy, VE[i])
    pxl = vx(t); d.line((pxl, VY0 - 6, pxl, VY1), fill=ORG, width=2)
    # 炎のスペクトル
    vv = BARS[:, col_at(t)]; fx0, fx1 = FLAME[0] + 24, FLAME[2] - 24; fy1 = FLAME[3] - 30; fh = FLAME[3] - FLAME[1] - 60; bw = (fx1 - fx0) / NB
    for k in range(NB):
        steps = int(vv[k] * fh // 9); x = fx0 + k * bw
        for j in range(steps):
            q = j * 9 / fh; c = (int(255), int(220 - 170 * q), int(80 - 70 * q)) if q < 0.95 else RED
            w_ = (bw - 3) * (1 - 0.5 * q * q); xm = x + bw / 2
            d.rectangle((xm - w_ / 2, fy1 - j * 9 - 6, xm + w_ / 2, fy1 - j * 9), fill=c)
    for k, lab in ((0, "40"), (13, "250"), (27, "1.6k"), (37, "8k")): d.text((fx0 + k * bw, FLAME[3] - 24), lab, font=fXS, fill=SUB)
    for k9, ((x0p, y0p, x1p, y1p), tw) in enumerate(PANELS):
        on = (int(beat) + k9) % 2 == 0
        d.rectangle((x0p + 10 + tw + 8, y0p - 6, x0p + 10 + tw + 20, y0p + 6), fill=(GOLD if on else LINE))
    rr = np.random.default_rng(int(beat * 2))
    d.text((W - M, 1858), " ".join(f"{v_:02X}" for v_ in rr.integers(0, 256, 12)), font=fXS, fill=ORG, anchor="ra")
    d.text((M, 1880), f"> FRY {n:06d}/{N:06d}  OIL {140 + 60 * v:5.1f}C  " + ("_" if n % 16 < 8 else " "), font=fXS, fill=INK)
    A = np.asarray(im)
    if STILLS: Image.fromarray(A).save(f"/tmp/kmv/kv_{t:06.2f}.png"); continue
    enc.stdin.write(A.tobytes())
if enc:
    enc.stdin.close(); enc.wait(); os.replace(OUT + ".tmp.mp4", OUT); print("ok", OUT)
