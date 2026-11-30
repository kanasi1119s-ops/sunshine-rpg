"""インスト曲の縦長の音楽動画（1080×1920・30fps）。計器の画面。2026-11-30
人間「インスト曲はこの動画の女の子を抜いて動画の配置、グラフ等を変化させて動画作成して。」（見本: FOOTPRINTS FOR TWO の計器の画面 footprints_viz.py）
・女の子はいない。大きな窓には、曲の物語の景色を毎コマ描く（絵の素材は使わない）
・見本とも、2曲どうしとも、配置とグラフを変えた:
  aoi（SC03 青い時間）: 窓の景色（黒 → 青 → 朝。チョップが鳴るたびに B の泡が上がる）／和音と鍵盤／丸いレーダーのスペクトル／チョップの記録／曲全体の大きさの地図／パートの重なり（横に流れる帯）
  hinode（SC05 日の出まであと2分）: 左に高さの柱（坂をのぼる）／自転車の窓（横から見た坂・日の出）／ペダルの回転計／調の窓（短調 → 長調）／流れる滝のスペクトル
使い方: python3 inst_viz.py <aoi|hinode> <出力.mp4> [<秒で切る>] [<確認用の秒,秒,…（PNG だけ書く）>]"""
import json, re, subprocess, sys, os, math
import numpy as np, librosa
from PIL import Image, ImageDraw, ImageFont, ImageFilter

WHICH = sys.argv[1]; OUT = sys.argv[2]
LIMIT = float(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] else None
STILLS = sys.argv[4].split(",") if len(sys.argv) > 4 else None
CFG = {"aoi": dict(song="/mnt/user-data/outputs/vt3/all/SC03 青い時間（仮）v1.mp3", json="/mnt/user-data/outputs/vbq/sc-03-aoi-v1.json"),
       "hinode": dict(song="/mnt/user-data/outputs/vt3/all/SC05 日の出まであと2分（仮）v2.mp3", json="/mnt/user-data/outputs/vbq/sc-05-hinode-v2.json")}[WHICH]
W, H, FPS = 1080, 1920, 30
song = json.load(open(CFG["json"])); BPM = song["bpm"]; BP = 60 / BPM; BAR = 4 * BP
secs = [s for s in json.load(open(CFG["json"] + ".secs")) if not s["name"].startswith("_")]
SEC_T = [s["t"] for s in secs]; CHORDS = song["chords"].split()
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
JPM = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def f(p, s, i=0): return ImageFont.truetype(p, s, index=i)
fT2 = f(MONO, 20); fS = f(MONO, 15); fXS = f(MONO, 12)
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def midi(s):
    m = re.match(r"([A-G])([#b]?)(-?\d)", s); n = NOTE[m[1]] + (1 if m[2] == "#" else -1 if m[2] == "b" else 0)
    return 12 * (int(m[3]) + 1) + n
PCN = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]

# ---- 音の読みこみ ----
y, sr = librosa.load(CFG["song"], sr=22050); DUR = len(y) / sr
if LIMIT: DUR = min(DUR, LIMIT)
N = int(DUR * FPS)
HOP = sr // 60
st = np.abs(librosa.stft(y, n_fft=2048, hop_length=HOP)); fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
NB = 48; edges = np.geomspace(40, 12000, NB + 1)
BARS = np.stack([st[(fr >= edges[i]) & (fr < max(edges[i + 1], edges[i] + 11))].mean(0) for i in range(NB)])
BARS = 20 * np.log10(np.nan_to_num(BARS) + 1e-6); BARS = np.clip((BARS - np.percentile(BARS, 5)) / (np.percentile(BARS, 99.5) - np.percentile(BARS, 5)), 0, 1)
RMS = librosa.feature.rms(y=y, hop_length=HOP)[0]; RMS = RMS / RMS.max(); RSM = np.convolve(RMS, np.ones(45) / 45, mode="same")
def col_at(t): return min(int(t * 60), len(RMS) - 1)

def group(p, names):
    r = p["role"]
    for g, keys in enumerate(names):
        if any(k in r for k in keys[1]) or p["instrument"] in keys[2]: return g
    return len(names) - 1
GR = {"aoi": [("CHOP", ["チョップ"], ()), ("LEAD", ["主旋律"], ()), ("PLUCK", ["プラック"], ()), ("STAB", ["刻み"], ()), ("KEYS", ["電子ピアノ"], ()),
              ("SAW", ["スーパーソウ", "パッド", "グロッケン"], ()), ("BASS", [], ("bass",)), ("DRUMS", [], ("kick", "snare", "hihat", "tom", "crash")), ("FX", ["効果音"], ())],
      "hinode": [("PIANO", ["ピアノ（楽譜"], ()), ("LEAD", ["主旋律"], ()), ("GLOCK", ["グロッケン"], ()), ("EP", ["電子ピアノ"], ()), ("PAD", ["パッド"], ()),
                 ("BASS", [], ("bass",)), ("DRUMS", [], ("kick", "snare", "hihat", "tom", "crash")), ("FX", ["効果音"], ())]}[WHICH]
NG = len(GR)
LV = np.zeros((NG, N + 2)); NOTES = []                                    # (始まり, 終わり, 高さ, 群, 役)
def hit(g, s0, d, strong=1.0):
    i0 = int(s0 * FPS); i1 = int((s0 + d) * FPS)
    for i in range(max(0, i0), min(N + 1, i1 + 8)):
        k = (i - i0) / FPS; v = ((np.exp(-k / 0.3) * 0.6 + 0.4) if i <= i1 else 0.4 * np.exp(-(i - i1) / 3)) * strong
        LV[g, i] = max(LV[g, i], v)
for p in song["parts"]:
    g = group(p, GR)
    if p["notes"].startswith("g:"):
        for k, c in enumerate(p["notes"][2:]):
            if c in "xXoO": hit(g, k * BP / 4, BP / 4, 1.0 if c in "XO" else 0.7)
        continue
    b = 0.0
    for t in p["notes"].split():
        mm = re.match(r"([^:]+):([0-9.]+)", t); nm, d = mm[1], float(mm[2])
        if not nm.startswith("R"):
            hit(g, b * BP, d * BP)
            if p["instrument"] not in ("kick", "snare", "hihat", "tom", "crash") and "効果音" not in p["role"]: NOTES.append((b * BP, (b + d) * BP, midi(nm), g, p["role"]))
        b += d
NOTES.sort()
NS = np.array([n[0] for n in NOTES]); NE = np.array([n[1] for n in NOTES]); NP = np.array([n[2] for n in NOTES]); NGR = np.array([n[3] for n in NOTES])

M = 44; PANELS = []
def frame_box(d, b, label, sub, P):
    x0, y0, x1, y1 = b; C = 14
    d.polygon([(x0 + C, y0), (x1, y0), (x1, y1 - C), (x1 - C, y1), (x0, y1), (x0, y0 + C)], fill=P["card"], outline=P["line"])
    d.line((x0 - 4, y0 + C, x0 + C, y0 - 4), fill=P["acc"], width=3); d.line((x1 + 4, y1 - C, x1 - C, y1 + 4), fill=P["acc"], width=3)
    tw = int(d.textlength(label, font=fS)) + 22
    d.rectangle((x0 + C + 6, y0 + 6, x0 + C + 6 + tw, y0 + 28), outline=P["acc"], width=2); d.text((x0 + C + 17, y0 + 9), label, font=fS, fill=P["acc"])
    if sub: d.text((x1 - 16, y0 + 10), sub, font=fXS, fill=P["sub"], anchor="ra")
    PANELS.append((b, tw))

def base_page(P, title, line2, line3):
    base = Image.new("RGB", (W, H), P["page"]); rng = np.random.default_rng(3)
    arr = np.asarray(base).astype(np.int16) + rng.normal(0, 2.0, (H, W, 1)).astype(np.int16)
    for yy in range(0, H, 24): arr[yy] += 4
    base = Image.fromarray(arr.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(base)
    d.text((M, 62), title, font=f(MONOB, 42), fill=P["ink"]); d.text((M + 2, 116), line2, font=f(JPM, 20), fill=P["acc"]); d.text((M + 2, 146), line3, font=fXS, fill=P["sub"])
    return base, d

def lerp(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def grad(stops, k):
    k = min(1, max(0, k))
    for (k0, c0), (k1, c1) in zip(stops, stops[1:]):
        if k <= k1: return lerp(c0, c1, (k - k0) / max(1e-6, k1 - k0))
    return stops[-1][1]
def chord_at(t): b = int(t // BAR); return CHORDS[min(b, len(CHORDS) - 1)]
def sec_at(t): return max(0, int(np.searchsorted(SEC_T, t, "right")) - 1)

def footer(d, P, n, beat, name):
    rr = np.random.default_rng(int(beat * 2))
    d.text((M, 1858), f"SUNSHINE PIXEL SOUND   ·   {name}   ·   ORIGINAL", font=fS, fill=P["sub"])
    d.text((W - M, 1858), " ".join(f"{v_:02X}" for v_ in rr.integers(0, 256, 10)), font=fXS, fill=P["acc"], anchor="ra")
    d.text((M, 1882), f"> SCAN {n:06d}/{N:06d}  " + ("_" if n % 16 < 8 else " "), font=fXS, fill=P["ink"])
    for k9, ((x0p, y0p, x1p, y1p), tw) in enumerate(PANELS):
        d.rectangle((x0p + 14 + 6 + tw + 8, y0p + 12, x0p + 14 + 6 + tw + 18, y0p + 22), fill=P["acc"] if (int(beat) + k9) % 2 == 0 else P["line"])

# =====================================================================================
if WHICH == "aoi":
    PCN = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]          # ホ長調はシャープで書く
    P = dict(page=(10, 14, 28), card=(16, 22, 42), ink=(220, 232, 255), sub=(110, 128, 170), line=(44, 58, 96), acc=(120, 178, 255), hot=(255, 214, 140), grid=(30, 40, 70))
    NAME = "BLUE HOUR"
    EN = {"黒い窓": "BLACK WINDOW", "青に変わる": "TURNING BLUE", "冷蔵庫の音": "FRIDGE HUM", "窓をあける": "OPEN THE WINDOW", "にせの夜明け": "FALSE DAWN", "まだ眠れない": "STILL AWAKE",
          "もう一度青": "BLUE AGAIN", "窓をあける2": "OPEN THE WINDOW 2", "チョップのソロ": "CHOP SOLO", "冷たい床": "COLD FLOOR", "鳥": "FIRST BIRD", "朝日のまえ": "BEFORE THE SUN",
          "光": "LIGHT", "朝": "MORNING"}
    SEC_N = [EN.get(s["name"], s["name"]) for s in secs]
    base, d = base_page(P, "BLUE HOUR", "青い時間  ·  SC03  ·  インスト", "FUTURE HOUSE  ·  124 BPM  ·  E MAJOR  ·  ONE NOTE: B")
    HERO = (M, 180, W - M, 800); CHD = (M, 824, 528, 1104); RAD = (552, 824, W - M, 1104)
    CHOPB = (M, 1128, W - M, 1300); SKY = (M, 1324, W - M, 1560); LAY = (M, 1584, W - M, 1830)
    frame_box(d, HERO, "WINDOW / 05:10", "", P); frame_box(d, CHD, "CHORD / KEYBOARD", "", P); frame_box(d, RAD, "RADAR / SPECTRUM", "40 Hz - 12 kHz", P)
    frame_box(d, CHOPB, "CHOP MONITOR", "NOTE B4", P); frame_box(d, SKY, "SKY INDEX / WHOLE SONG", "LOUDNESS MAP", P); frame_box(d, LAY, "LAYERS", "LAST 4 BARS", P)
    # 曲全体の大きさの地図（先に描いておく）
    SX0, SX1, SY0, SY1 = SKY[0] + 24, SKY[2] - 24, SKY[1] + 44, SKY[3] - 44
    env = np.array([RSM[col_at(t)] for t in np.linspace(0, DUR, SX1 - SX0)])
    SKYPTS = [(SX0 + i, SY1 - env[i] * (SY1 - SY0)) for i in range(len(env))]
    for i, (x, yv) in enumerate(SKYPTS): d.line((x, SY1, x, yv), fill=P["grid"])
    for j, tj in enumerate(SEC_T):
        x = SX0 + (SX1 - SX0) * tj / DUR; d.line((x, SY0, x, SY1 + 6), fill=P["line"])
        if j % 2 == 0: d.text((x + 3, SY1 + 8), SEC_N[j][:10], font=fXS, fill=P["sub"])
    # 鍵盤
    KX0, KX1, KY0, KY1 = CHD[0] + 24, CHD[2] - 24, CHD[1] + 150, CHD[3] - 30; KLO = 48; KN = 24
    WHT = [k for k in range(KLO, KLO + KN + 1) if k % 12 in (0, 2, 4, 5, 7, 9, 11)]; ww = (KX1 - KX0) / len(WHT)
    # 窓の景色の材料
    HX0, HY0, HX1, HY1 = HERO[0] + 12, HERO[1] + 40, HERO[2] - 12, HERO[3] - 14; hw, hh = HX1 - HX0, HY1 - HY0
    rs = np.random.default_rng(11)
    STARS = [(rs.uniform(0, hw), rs.uniform(0, hh * 0.6), rs.uniform(0.5, 1.6), rs.uniform(0, 6)) for _ in range(120)]
    BLD = []; x = 0
    while x < hw:
        bw_ = rs.integers(40, 110); bh_ = rs.integers(60, 230); BLD.append((x, bw_, bh_, [(rs.integers(6, bw_ - 12), rs.integers(10, bh_ - 14), rs.uniform(0, 1)) for _ in range(int(bw_ * bh_ / 900))])); x += bw_ + rs.integers(0, 8)
    CHOPS = [(s, e, p_) for s, e, p_, g, r in NOTES if g == 0]
    CS = np.array([c[0] for c in CHOPS]); CP = np.array([c[2] for c in CHOPS])
    T_MORN = SEC_T[[s["name"] for s in secs].index("朝")]
    SKYST = [(0, (4, 5, 12)), (0.25, (10, 18, 52)), (0.55, (24, 54, 128)), (0.85, (54, 104, 186)), (1.0, (120, 160, 220))]
    SKYLOW = [(0, (8, 8, 20)), (0.55, (30, 50, 110)), (0.85, (150, 120, 160)), (1.0, (255, 170, 110))]

    def frame(n, t):
        im = base.copy(); d = ImageDraw.Draw(im)
        beat = t / BP; bar = int(beat // 4); bi = beat - bar * 4; si = sec_at(t); lvl = float(RMS[col_at(t)]); pr = t / DUR
        d.text((W - M, 66), f"SEC {si + 1:02d}/{len(SEC_N)}  {SEC_N[si]}", font=fT2, fill=P["ink"], anchor="ra")
        d.text((W - M, 96), f"{int(t // 60):02d}:{t % 60:04.1f}   BAR {bar + 1:03d}.{int(bi) + 1}", font=fS, fill=P["acc"], anchor="ra")
        # ---- 窓の景色 ----
        top = grad(SKYST, pr); low = grad(SKYLOW, pr)
        g_ = np.linspace(0, 1, hh)[:, None]; sky = (np.array(top)[None, None] * (1 - g_[..., None]) + np.array(low)[None, None] * g_[..., None]) * np.ones((1, hw, 1))
        pim = Image.fromarray(sky.astype(np.uint8)); pd = ImageDraw.Draw(pim)
        sa = max(0, 1 - pr * 1.4)
        for sx, sy, r, ph in STARS:
            a = sa * (0.6 + 0.4 * math.sin(t * 2 + ph)); c = lerp(top, (230, 236, 255), a); pd.ellipse((sx - r, sy - r, sx + r, sy + r), fill=c)
        if t > T_MORN - 2:                                                         # 朝: 日がのぼる
            k = min(1, (t - T_MORN + 2) / (DUR - T_MORN + 2)); sx, sy = hw * 0.68, hh * (0.95 - 0.45 * k)
            for rr_, aa in ((140, 0.15), (90, 0.3), (52, 1.0)):
                pd.ellipse((sx - rr_, sy - rr_, sx + rr_, sy + rr_), fill=lerp(low, (255, 220, 150), aa * min(1, k * 3)))
        bc = lerp((4, 6, 14), (30, 36, 60), pr)
        for (x, bw_, bh_, wins) in BLD:
            pd.rectangle((x, hh - bh_, x + bw_, hh), fill=bc)
            for wx, wy, th in wins:
                if th > pr * 1.1: pd.rectangle((x + wx, hh - bh_ + wy, x + wx + 5, hh - bh_ + wy + 7), fill=(255, 214, 140) if th - pr * 1.1 > 0.08 else (200, 150, 90))
        for k in np.nonzero((CS <= t) & (CS > t - 2.2))[0]:                        # チョップの泡（B）
            age = t - CS[k]; bx = hw * 0.3 + ((k * 97) % 300) - 150 + 30 * math.sin(age * 3 + k); by = hh * 0.62 - age * 130
            a = max(0, 1 - age / 2.2); r = 16 + 6 * (1 - a); nm = PCN[CP[k] % 12]
            pd.ellipse((bx - r, by - r, bx + r, by + r), outline=lerp(top, (190, 220, 255), a), width=2)
            pd.text((bx, by), nm, font=f(MONOB, 18), fill=lerp(top, (230, 240, 255), a), anchor="mm")
        pd.line((hw / 2, 0, hw / 2, hh), fill=(14, 16, 26), width=10); pd.line((0, hh * 0.46, hw, hh * 0.46), fill=(14, 16, 26), width=10)
        pd.rectangle((0, 0, hw - 1, hh - 1), outline=(14, 16, 26), width=12)
        pd.text((26, 22), f"05:{10 + int(t // 60):02d}:{int(t % 60):02d}", font=f(MONOB, 40), fill=(230, 238, 255))
        pd.text((28, 70), f"SKY {int(pr * 100):3d}% BLUE", font=fXS, fill=(170, 190, 230))
        a_ = np.asarray(pim).astype(np.float32); a_[::3] *= 0.96; im.paste(Image.fromarray(a_.astype(np.uint8)), (HX0, HY0))
        # ---- 和音と鍵盤 ----
        ch = chord_at(t); d.text((CHD[0] + 30, CHD[1] + 48), ch, font=f(MONOB, 56), fill=P["ink"])
        nxt = chord_at(t + BAR); d.text((CHD[2] - 26, CHD[1] + 60), f"NEXT  {nxt}", font=fS, fill=P["sub"], anchor="ra")
        on = set(NP[(NS <= t) & (NE > t)] % 12); onfull = set(NP[(NS <= t) & (NE > t)])
        for i_, k in enumerate(WHT):
            x0 = KX0 + i_ * ww; lit = k in onfull or (k + 12) in onfull or (k - 12) in onfull
            d.rectangle((x0, KY0, x0 + ww - 2, KY1), fill=(P["acc"] if lit else (210, 220, 240)), outline=P["line"])
        for i_, k in enumerate(WHT):
            if (k + 1) % 12 in (1, 3, 6, 8, 10) and k + 1 <= KLO + KN:
                x0 = KX0 + (i_ + 1) * ww - ww * 0.3; lit = (k + 1) in onfull or (k + 13) in onfull or (k - 11) in onfull
                d.rectangle((x0, KY0, x0 + ww * 0.6, KY0 + (KY1 - KY0) * 0.6), fill=(P["hot"] if lit else (20, 26, 44)))
        d.text((CHD[0] + 30, CHD[1] + 116), "  ".join(PCN[x] for x in sorted(on))[:40], font=fXS, fill=P["acc"])
        # ---- 丸いレーダー ----
        cx, cy, R = (RAD[0] + RAD[2]) // 2, (RAD[1] + 36 + RAD[3]) // 2, 108
        for rr_ in (36, 72, 108): d.ellipse((cx - rr_, cy - rr_, cx + rr_, cy + rr_), outline=P["grid"])
        for k in range(12): a = 2 * math.pi * k / 12; d.line((cx, cy, cx + R * math.cos(a), cy + R * math.sin(a)), fill=P["grid"])
        for lag, col in ((0.5, P["line"]), (0.0, None)):
            v = BARS[:, col_at(max(0, t - lag))]
            pts = [(cx + (20 + v[k] * (R - 14)) * math.cos(-math.pi / 2 + 2 * math.pi * k / NB), cy + (20 + v[k] * (R - 14)) * math.sin(-math.pi / 2 + 2 * math.pi * k / NB)) for k in range(NB)]
            if col: d.polygon(pts, outline=col)
            else: d.polygon(pts, fill=(36, 70, 140), outline=P["acc"])
        sw = -math.pi / 2 + (t * 0.8) % (2 * math.pi); d.line((cx, cy, cx + R * math.cos(sw), cy + R * math.sin(sw)), fill=P["hot"], width=2)
        d.text((RAD[0] + 26, RAD[3] - 26), f"LVL {lvl:4.2f}", font=fXS, fill=P["ink"])
        # ---- チョップの記録 ----
        cx0, cx1, cy0, cy1 = CHOPB[0] + 24, CHOPB[2] - 24, CHOPB[1] + 46, CHOPB[3] - 20; span = 8 * BAR; tl = t - span * 0.75
        mid = (cy0 + cy1) / 2; d.line((cx0, mid, cx1, mid), fill=P["line"])
        for bb in range(bar - 7, bar + 3):
            x = cx0 + (bb * BAR - tl) / span * (cx1 - cx0)
            if cx0 <= x <= cx1: d.line((x, cy0, x, cy1), fill=P["grid"])
        cnt = int(np.searchsorted(CS, t, "right"))
        for k in np.nonzero((CS > tl) & (CS < tl + span))[0]:
            x = cx0 + (CS[k] - tl) / span * (cx1 - cx0); yv = mid - (CP[k] - 71) * 5; past = CS[k] <= t
            d.ellipse((x - 5, yv - 5, x + 5, yv + 5), fill=(P["hot"] if past and t - CS[k] < 0.3 else P["acc"] if past else P["line"]))
        px = cx0 + 0.75 * (cx1 - cx0); d.line((px, cy0, px, cy1), fill=P["hot"], width=2)
        d.text((CHOPB[2] - 30, CHOPB[1] + 10), f"B x{cnt:04d}", font=f(MONOB, 18), fill=P["hot"], anchor="ra")
        # ---- 曲全体の地図 ----
        k_ = int((SX1 - SX0) * t / DUR)
        for i in range(0, min(k_, len(SKYPTS))): x, yv = SKYPTS[i]; d.line((x, SY1, x, yv), fill=grad(SKYST, i / len(SKYPTS)))
        x = SX0 + k_; d.line((x, SY0 - 6, x, SY1), fill=P["hot"], width=2); d.polygon([(x - 6, SY0 - 12), (x + 6, SY0 - 12), (x, SY0 - 4)], fill=P["hot"])
        # ---- パートの重なり ----
        lx0, lx1, ly0, ly1 = LAY[0] + 90, LAY[2] - 24, LAY[1] + 44, LAY[3] - 16; rh = (ly1 - ly0) / NG; spanL = 4 * BAR; cols = 64
        for g in range(NG):
            d.text((LAY[0] + 22, ly0 + g * rh + 4), GR[g][0], font=fXS, fill=P["ink"])
            for c in range(cols):
                tt = t - spanL + spanL * c / cols; ni = int(tt * FPS)
                v = LV[g, ni] if 0 <= ni < LV.shape[1] else 0
                if v > 0.05: d.rectangle((lx0 + c * (lx1 - lx0) / cols, ly0 + g * rh + 2, lx0 + (c + 1) * (lx1 - lx0) / cols - 1, ly0 + (g + 1) * rh - 3), fill=lerp(P["card"], (P["hot"] if g == 0 else P["acc"]), min(1, v)))
        footer(d, P, n, beat, NAME)
        return im

# =====================================================================================
else:
    P = dict(page=(18, 16, 30), card=(26, 24, 44), ink=(244, 236, 230), sub=(140, 128, 160), line=(70, 62, 100), acc=(255, 150, 90), hot=(255, 214, 120), grid=(44, 40, 66), blue=(120, 140, 230))
    NAME = "TWO MINUTES TO SUNRISE"
    EN = {"坂の下": "FOOT OF THE HILL", "ペダル": "PEDAL", "坂": "THE SLOPE", "向かい風": "HEADWIND", "立ちこぎ": "STANDING UP", "息切れ": "OUT OF BREATH", "ピアノのソロ": "PIANO SOLO",
          "もう一度こぐ": "PEDAL AGAIN", "川の音": "RIVER SOUND", "土手が見える": "THE BANK IN SIGHT", "空が白む": "SKY TURNS WHITE", "ラストスパート": "LAST SPURT", "日の出": "SUNRISE",
          "光の町": "TOWN OF LIGHT", "フック": "HOOK", "遠ざかる": "FADING AWAY"}
    SEC_N = [EN.get(s["name"], s["name"]) for s in secs]; NM = [s["name"] for s in secs]
    T_SUN = SEC_T[NM.index("日の出")]; T_BANK = SEC_T[NM.index("土手が見える")]
    base, d = base_page(P, "TWO MINUTES TO SUNRISE", "日の出まであと2分  ·  SC05  ·  インスト", "UK GARAGE 2-STEP  ·  130 BPM  ·  G MINOR → G MAJOR")
    ALT = (M, 180, 286, 1120); CAM = (310, 180, W - M, 1120); CRK = (M, 1144, 430, 1420); KEY = (454, 1144, W - M, 1420); FALL = (M, 1444, W - M, 1830)
    frame_box(d, ALT, "ALT", "m", P); frame_box(d, CAM, "ROAD CAM / 05:16", "", P); frame_box(d, CRK, "PEDAL / CRANK", "RPM", P)
    frame_box(d, KEY, "KEY / MODE", "", P); frame_box(d, FALL, "WATERFALL", "40 Hz - 12 kHz  ·  6 s", P)
    AX0, AX1, AY0, AY1 = ALT[0] + 70, ALT[0] + 110, ALT[1] + 60, ALT[3] - 40
    for k in range(0, 41):
        yy = AY1 - (AY1 - AY0) * k / 40; d.line((AX1 + 6, yy, AX1 + (20 if k % 5 == 0 else 12), yy), fill=P["sub"] if k % 5 == 0 else P["line"])
        if k % 10 == 0: d.text((AX1 + 26, yy - 7), f"{k * 2}", font=fXS, fill=P["sub"])
    d.rectangle((AX0, AY0, AX1, AY1), outline=P["line"], width=2)
    CX0, CY0, CX1, CY1 = CAM[0] + 12, CAM[1] + 40, CAM[2] - 12, CAM[3] - 14; cw, chh = CX1 - CX0, CY1 - CY0
    rs = np.random.default_rng(5)
    STARS = [(rs.uniform(0, cw), rs.uniform(0, chh * 0.5), rs.uniform(0.6, 1.6), rs.uniform(0, 6)) for _ in range(90)]
    HILL = [np.cumsum(rs.normal(0, a, 4000)) for a in (1.2, 2.0, 3.0)]
    def ridge(k, x, off): return HILL[k][int((x + off)) % 4000]
    SKYT = [(0, (8, 8, 26)), (0.6, (30, 30, 80)), (0.85, (90, 70, 140)), (0.95, (150, 110, 160)), (1.0, (120, 170, 230))]
    SKYB = [(0, (16, 14, 40)), (0.6, (60, 50, 110)), (0.85, (220, 120, 120)), (0.95, (255, 170, 110)), (1.0, (255, 214, 160))]
    PIANO = [(s, e, p_) for s, e, p_, g, r in NOTES if g == 0]; PS = np.array([p_[0] for p_ in PIANO]); PP = np.array([p_[2] for p_ in PIANO])
    FH = 180; FW = NB; WF = np.zeros((FH, FW, 3), np.uint8)
    def wcol(v): return np.array(grad([(0, (26, 24, 44)), (0.4, (70, 60, 160)), (0.7, (230, 110, 90)), (1.0, (255, 230, 150))], v))
    WFT = [-1]

    def frame(n, t):
        im = base.copy(); d = ImageDraw.Draw(im)
        beat = t / BP; bar = int(beat // 4); bi = beat - bar * 4; si = sec_at(t); lvl = float(RMS[col_at(t)])
        d.text((W - M, 66), f"SEC {si + 1:02d}/{len(SEC_N)}  {SEC_N[si]}", font=fT2, fill=P["ink"], anchor="ra")
        left = T_SUN - t
        d.text((W - M, 96), (f"SUNRISE IN {int(left // 60)}:{left % 60:04.1f}" if left > 0 else f"SUNRISE +{int(-left // 60)}:{-left % 60:04.1f}"), font=fS, fill=P["hot"], anchor="ra")
        sk = min(1, t / T_SUN) * 0.95 + (0.05 * min(1, (t - T_SUN) / 6) if t > T_SUN else 0)
        # ---- 高さの柱 ----
        alt = min(1, t / T_BANK) if t < T_BANK else 1.0
        yy = min(AY1 - 4, AY1 - (AY1 - AY0) * alt); d.rectangle((AX0 + 3, yy, AX1 - 3, AY1 - 3), fill=grad([(0, (60, 50, 110)), (1, P["acc"])], alt))
        d.polygon([(AX0 - 14, yy - 8), (AX0 - 2, yy), (AX0 - 14, yy + 8)], fill=P["hot"])
        d.text((ALT[0] + 20, ALT[1] + 40), f"{alt * 80:4.1f}", font=f(MONOB, 22), fill=P["ink"])
        spd = 12 + 26 * float(RSM[col_at(t)]); d.text((ALT[0] + 20, ALT[3] - 30), f"{spd:4.1f}km/h", font=fXS, fill=P["acc"])
        # ---- 自転車の窓 ----
        top = grad(SKYT, sk); low = grad(SKYB, sk)
        g_ = np.linspace(0, 1, chh)[:, None]; sky = (np.array(top)[None, None] * (1 - g_[..., None]) + np.array(low)[None, None] * g_[..., None]) * np.ones((1, cw, 1))
        pim = Image.fromarray(sky.astype(np.uint8)); pd = ImageDraw.Draw(pim)
        for sx, sy, r, ph in STARS:
            a = max(0, 1 - sk * 1.3) * (0.6 + 0.4 * math.sin(t * 2 + ph)); pd.ellipse((sx - r, sy - r, sx + r, sy + r), fill=lerp(top, (240, 240, 255), a))
        horizon = chh * 0.66
        sun_y = horizon + 80 - (max(0, t - (T_SUN - 6)) / 22) * 260; sun_y = max(chh * 0.22, sun_y)
        for rr_, aa in ((150, 0.12), (100, 0.25), (60, 1.0)):
            pd.ellipse((cw * 0.7 - rr_, sun_y - rr_, cw * 0.7 + rr_, sun_y + rr_), fill=lerp(low, (255, 226, 160), aa * min(1, max(0, (t - T_SUN + 10) / 10))))
        off = t * BPM * 0.9
        for k, (base_y, amp, col_k, sp) in enumerate(((0.58, 0.8, 0.25, 0.3), (0.66, 1.0, 0.45, 0.6), (0.76, 1.3, 0.7, 1.2))):
            col = lerp(lerp(top, (10, 10, 20), col_k), (40, 40, 60), sk * 0.3)
            pts = [(x, chh * base_y + ridge(k, x / 3, off * sp) * amp) for x in range(0, cw + 8, 8)] + [(cw, chh), (0, chh)]
            pd.polygon(pts, fill=col)
            if k == 1:
                for li in range(0, cw, 37):
                    if (li * 7) % 5 == 0 and sk < 0.97: pd.ellipse((li, chh * base_y + ridge(k, li / 3, off * sp) * amp + 8, li + 3, chh * base_y + ridge(k, li / 3, off * sp) * amp + 11), fill=(255, 210, 140))
        ry = chh * 0.86; pd.rectangle((0, ry, cw, chh), fill=(16, 14, 24)); pd.line((0, ry, cw, ry), fill=(60, 56, 80), width=2)
        for xx in range(-int(off * 3) % 80 - 80, cw, 80): pd.line((xx, ry + 24, xx + 40, ry + 24), fill=(90, 84, 110), width=3)
        bx, by = cw * 0.38, ry - 6 + 2 * math.sin(beat * math.pi)
        ang = beat * math.pi; col = (240, 236, 230)
        for wx in (-38, 38): pd.ellipse((bx + wx - 26, by - 26 - 26, bx + wx + 26, by - 26 + 26), outline=col, width=4)
        pd.line((bx - 38, by - 26, bx, by - 26), fill=col, width=4); pd.line((bx, by - 26, bx + 38, by - 26), fill=col, width=4); pd.line((bx, by - 26, bx - 10, by - 70), fill=col, width=4)
        pd.line((bx - 10, by - 70, bx + 30, by - 74), fill=col, width=4); pd.line((bx + 30, by - 74, bx + 38, by - 26), fill=col, width=3)
        kx, ky = bx + 14 * math.cos(ang), by - 26 + 14 * math.sin(ang); pd.line((bx, by - 26, kx, ky), fill=P["acc"], width=4)
        hx, hy = bx - 8, by - 112; pd.ellipse((hx - 12, hy - 12, hx + 12, hy + 12), fill=col); pd.line((hx, hy + 10, bx - 10, by - 72), fill=col, width=6)
        pd.line((hx + 2, hy + 24, bx + 28, by - 78), fill=col, width=4); pd.line((bx - 10, by - 72, kx, ky), fill=col, width=5)
        pd.text((22, 18), f"05:16:{int(t % 60):02d}" if t < 60 else f"05:{16 + int(t // 60):02d}:{int(t % 60):02d}", font=f(MONOB, 38), fill=(244, 240, 236))
        pd.text((24, 62), "ROAD TO THE RIVERBANK", font=fXS, fill=(200, 190, 220))
        if t > T_SUN and t < T_SUN + 4: pd.text((cw / 2, chh * 0.12), "SUNRISE", font=f(MONOB, 64), fill=(255, 236, 180), anchor="mm", stroke_width=3, stroke_fill=(150, 70, 40))
        a_ = np.asarray(pim).astype(np.float32); a_[::3] *= 0.96; im.paste(Image.fromarray(a_.astype(np.uint8)), (CX0, CY0))
        # ---- ペダルの回転計 ----
        cx, cy, R = (CRK[0] + CRK[2]) // 2, CRK[1] + 150, 96
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=P["line"], width=2)
        for k in range(16):
            a = 2 * math.pi * k / 16; d.line((cx + (R - 8) * math.cos(a), cy + (R - 8) * math.sin(a), cx + R * math.cos(a), cy + R * math.sin(a)), fill=P["sub"])
        for k in np.nonzero((PS <= t) & (PS > t - 1.2))[0]:
            age = t - PS[k]; a = 2 * math.pi * ((PS[k] / BP) % 2) / 2 - math.pi / 2; rr_ = R + 8 + age * 30
            d.ellipse((cx + rr_ * math.cos(a) - 4, cy + rr_ * math.sin(a) - 4, cx + rr_ * math.cos(a) + 4, cy + rr_ * math.sin(a) + 4), fill=lerp(P["card"], P["hot"], max(0, 1 - age / 1.2)))
        a = 2 * math.pi * (beat % 2) / 2 - math.pi / 2
        d.line((cx - (R - 20) * math.cos(a), cy - (R - 20) * math.sin(a), cx + (R - 20) * math.cos(a), cy + (R - 20) * math.sin(a)), fill=P["acc"], width=6)
        d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=P["hot"])
        d.text((cx, CRK[3] - 34), f"{BPM / 2:.0f} RPM   Bb x{int(np.searchsorted(PS, t, 'right')):04d}", font=fS, fill=P["ink"], anchor="ma")
        # ---- 調の窓 ----
        maj = t >= T_SUN - 0.05 and NM[si] in ("日の出", "光の町", "フック", "遠ざかる")
        d.text((KEY[0] + 30, KEY[1] + 48), "G MAJOR" if maj else "G MINOR", font=f(MONOB, 50), fill=P["hot"] if maj else P["blue"])
        d.text((KEY[0] + 32, KEY[1] + 108), f"CHORD  {chord_at(t)}", font=f(MONOB, 22), fill=P["ink"])
        scale = [7, 9, 11, 0, 2, 4, 6] if maj else [7, 9, 10, 0, 2, 3, 5]
        on = set(NP[(NS <= t) & (NE > t)] % 12); bw_ = (KEY[2] - KEY[0] - 60) / 7
        for i_, pc in enumerate(scale):
            x0 = KEY[0] + 30 + i_ * bw_; lit = pc in on
            d.rectangle((x0, KEY[1] + 150, x0 + bw_ - 8, KEY[1] + 210), fill=(P["acc"] if lit else P["grid"]), outline=P["line"])
            d.text((x0 + bw_ / 2 - 4, KEY[1] + 166), PCN[pc], font=f(MONOB, 20), fill=(P["card"] if lit else P["ink"]), anchor="ma")
            d.text((x0 + bw_ / 2 - 4, KEY[1] + 216), str(i_ + 1), font=fXS, fill=P["sub"], anchor="ma")
        d.text((KEY[0] + 32, KEY[3] - 30), "Bb → B   Eb → E   F → F#" if maj else "waiting for the sun ...", font=fXS, fill=P["sub"])
        # ---- 滝のスペクトル（6秒ぶん、新しいものが下）----
        rowsN = FH; frac = np.array([wcol(v) for v in BARS[:, col_at(t)]]) if False else None
        idx = np.clip(((t - np.linspace(6, 0, FH)) * 60).astype(int), 0, BARS.shape[1] - 1)
        vals = BARS[:, idx].T
        stops = np.array([[26, 24, 44], [70, 60, 160], [230, 110, 90], [255, 230, 150]], np.float32); ks = np.array([0, 0.4, 0.7, 1.0])
        img = np.stack([np.interp(vals, ks, stops[:, c]) for c in range(3)], -1).astype(np.uint8)
        if t <= 0.01: img[:] = 26
        wimg = Image.fromarray(img).resize((FALL[2] - FALL[0] - 48, FALL[3] - FALL[1] - 70), Image.NEAREST)
        im.paste(wimg, (FALL[0] + 24, FALL[1] + 44))
        for k, lab in ((0, "40"), (16, "250"), (32, "1.6k"), (44, "8k")): d.text((FALL[0] + 24 + k * (FALL[2] - FALL[0] - 48) / NB, FALL[3] - 24), lab, font=fXS, fill=P["sub"])
        footer(d, P, n, beat, NAME)
        return im

enc = None
if not STILLS:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-t", str(DUR), "-i", CFG["song"], "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
frames = range(N) if not STILLS else [int(float(s) * FPS) for s in STILLS]
for n in frames:
    t = n / FPS; im = frame(n, t); A = np.asarray(im)
    if STILLS: os.makedirs("/tmp/iv", exist_ok=True); Image.fromarray(A).save(f"/tmp/iv/{WHICH}_{t:06.2f}.png"); continue
    enc.stdin.write(A.tobytes())
if enc:
    enc.stdin.close(); enc.wait(); os.replace(OUT + ".tmp.mp4", OUT); print("ok", OUT)
