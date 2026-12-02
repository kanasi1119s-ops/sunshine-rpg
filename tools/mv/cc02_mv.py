"""CC02「スヌーズ10回目」の縦長の音楽動画（1080×1920・30fps）。2026-12-02
人間「スヌーズ10回目の動画もこの動画の作り方に似せて、更に凝ったものにしましょう。あ、画像部分の動画はグラフにしましょう。」
  （見本は人間が送った画面録画: 白い計器の画面の中に、縦長の窓・スペクトル・鍵盤の巻き紙・波形が並ぶ作り。そのままの見た目は写さず、作り方だけ参考にする）
・写真の窓の代わりに「グラフの窓」: 曲の音から作るグラフ（眠りの深さ・音の柱・残り時間のドーナツ・旋律の散布図・楽器のレーダー・音の高さの棒・
  和音の色の表・時計・積み重ね面）を、場面の強さに合わせて切りかえる。モノクロ・モザイク・帯ずれ・白い紙はくじで入る。物語の短い言葉を大きく重ねる
・ほかの計器: 目覚ましの10個のランプ（スヌーズを押した回数）・状態の帯／スペクトルの滝／鍵盤の巻き紙（オルゴールと夢のリード）／
  眠りの記録（曲全体）／楽器の強さ／波形
使い方: python3 cc02_mv.py <出力.mp4> [<終わりの秒>] [<確認用の秒,秒,…>]   環境変数 IV_START＝この秒から"""
import json, re, subprocess, sys, os, math
import numpy as np, librosa
from PIL import Image, ImageDraw, ImageFont, ImageOps

OUT = sys.argv[1]; LIMIT = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else None
STILLS = sys.argv[3].split(",") if len(sys.argv) > 3 else None
START = float(os.environ.get("IV_START", 0))
SONG = "/mnt/user-data/outputs/vt3/all/CC02 スヌーズ10回目（仮）v7.mp3"; JS = "/mnt/user-data/outputs/vbq/cc-02-snooze-v7.json"
W, H, FPS = 1080, 1920, 30
song = json.load(open(JS)); BPM = song["bpm"]; BP = 60 / BPM; BAR = 4 * BP
secs = [s for s in json.load(open(JS + ".secs")) if not s["name"].startswith("_")]
SEC_T = [s["t"] for s in secs]; NM = [s["name"] for s in secs]; CHORDS = song["chords"].split()
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"; JPM = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FC = {}
def f(p, s, i=0):
    k = (p, s, i)
    if k not in FC: FC[k] = ImageFont.truetype(p, s, index=i)
    return FC[k]
fS = f(MONO, 15); fXS = f(MONO, 12)
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
PCN = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
def midi(s):
    m = re.match(r"([A-G])([#b]?)(-?\d)", s); return 12 * (int(m[3]) + 1) + NOTE[m[1]] + (1 if m[2] == "#" else -1 if m[2] == "b" else 0)
EN = {"アラームが鳴る": "ALARM", "あと5分": "5 MORE MINUTES", "夢の中のパレード": "DREAM PARADE", "ふわふわの夢": "FLUFFY DREAM", "二度寝": "BACK TO SLEEP",
      "ハッ": "!?", "時計を見る": "CHECK THE CLOCK", "パジャマのまま": "STILL IN PAJAMAS", "トーストくわえて": "TOAST IN MOUTH", "階段を3段とばし": "3 STEPS AT A TIME",
      "靴が片方ない": "ONE SHOE MISSING", "走れ走れ": "RUN RUN RUN", "駅まで全力": "FULL SPEED", "改札の前で": "AT THE GATE", "ん？": "HUH?", "カレンダー": "CALENDAR",
      "にちようび": "SUNDAY", "なんだ、休みじゃん": "NO SCHOOL TODAY", "フック": "HOOK", "帰り道": "WAY HOME", "おふとんへダイブ": "DIVE INTO BED", "おやすみ": "GOOD NIGHT"}
SEC_N = [EN.get(x, x) for x in NM]
# 窓に大きく重ねる言葉（場面ごと）。たて書きの日本語は、物語の山だけ
WORD = {"アラームが鳴る": "beep beep", "あと5分": "five more\nminutes", "夢の中のパレード": "parade", "ふわふわの夢": "so soft", "二度寝": "zzz", "ハッ": "wait.",
        "時計を見る": "what time\nis it", "パジャマのまま": "no time", "トーストくわえて": "toast!", "階段を3段とばし": "skip skip", "靴が片方ない": "left shoe?",
        "走れ走れ": "run", "駅まで全力": "almost\nthere", "改札の前で": "beep.", "ん？": "huh", "カレンダー": "check\nthe date", "にちようび": "@日曜日", "なんだ、休みじゃん": "never\nmind",
        "フック": "lol", "帰り道": "slow walk", "おふとんへダイブ": "@おふとん", "おやすみ": "good\nnight"}

# ---------------- 音 ----------------
y, sr = librosa.load(SONG, sr=22050); DUR = len(y) / sr
if LIMIT: DUR = min(DUR, LIMIT)
N = int(DUR * FPS); HOP = sr // 60
st = np.abs(librosa.stft(y, n_fft=2048, hop_length=HOP)); fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
NB = 40; edges = np.geomspace(40, 12000, NB + 1)
BARS = np.stack([st[(fr >= edges[i]) & (fr < max(edges[i + 1], edges[i] + 11))].mean(0) for i in range(NB)])
BARS = 20 * np.log10(np.nan_to_num(BARS) + 1e-6); BARS = np.clip((BARS - np.percentile(BARS, 5)) / (np.percentile(BARS, 99.5) - np.percentile(BARS, 5)), 0, 1)
RMS = librosa.feature.rms(y=y, hop_length=HOP)[0]; RMS = RMS / RMS.max(); RSM = np.convolve(RMS, np.ones(45) / 45, mode="same")
CHROMA = librosa.feature.chroma_stft(S=st ** 2, sr=sr); CHROMA = CHROMA / (CHROMA.max(0, keepdims=True) + 1e-6)
def col_at(t): return max(0, min(int(t * 60), len(RMS) - 1))
GR = [("MUSICBOX", "オルゴール"), ("DREAM", "夢のリード"), ("POP", "ポッと"), ("TICK", "刻み"), ("SAW", "スーパーソウ"), ("PAD", "パッド"), ("BASS", "ベース"), ("FX", "効果音")]
def group(p):
    for g, (_, k) in enumerate(GR):
        if k in p["role"]: return g
    return 7
LV = np.zeros((len(GR), N + 40)); NOTES = []; KICK = []; SNARE = []
def hit(g, s0, d, strong=1.0):
    i0 = int(s0 * FPS); i1 = int((s0 + d) * FPS)
    for i in range(max(0, i0), min(N + 39, i1 + 8)):
        k = (i - i0) / FPS; v = ((np.exp(-k / 0.3) * 0.6 + 0.4) if i <= i1 else 0.4 * np.exp(-(i - i1) / 3)) * strong; LV[g, i] = max(LV[g, i], v)
# 曲の終わりはテンポが落ちる。拍→秒は、場面の秒（secs）を手がかりに、場面ごとに伸び縮みさせて合わせる
SB = [s["bar"] for s in secs] + [json.load(open(JS + ".secs"))[-1]["bar"]]; ST = SEC_T + [json.load(open(JS + ".secs"))[-1]["t"]]
def b2t(b):
    bb = b / 4; k = max(0, min(len(SB) - 2, int(np.searchsorted(SB, bb, "right")) - 1))
    return ST[k] + (bb - SB[k]) / max(1e-6, SB[k + 1] - SB[k]) * (ST[k + 1] - ST[k])
for p in song["parts"]:
    g = group(p)
    if p["notes"].startswith("g:"):
        for k, c in enumerate(p["notes"][2:]):
            if c in "xXoO":
                t0 = b2t(k / 4); hit(g, t0, BP / 4, 1.0 if c in "XO" else 0.7)
                if c in "xX" and p["instrument"] == "kick": KICK.append(t0)
                if c in "xX" and p["instrument"] == "snare": SNARE.append(t0)
        continue
    b = 0.0
    for tk in p["notes"].split():
        mm = re.match(r"([^:]+):([0-9.]+)", tk)
        if not mm: continue
        nm, d = mm[1], float(mm[2])
        if not nm.startswith("R"):
            t0, t1 = b2t(b), b2t(b + d); hit(g, t0, t1 - t0)
            try:
                for one in nm.split("+"): NOTES.append((t0, t1, midi(one), g))
            except Exception: pass
        b += d
NOTES.sort(); KICK = np.array(sorted(KICK)); SNARE = np.array(sorted(SNARE))
# ドラムのない版なので、音の立ち上がり（オンセット）を「キック・スネアの代わり」の合図にする
ON = librosa.onset.onset_strength(y=y, sr=sr, hop_length=HOP); ONT = librosa.onset.onset_detect(onset_envelope=ON, sr=sr, hop_length=HOP, units="time")
ONV = ON[np.minimum((ONT * 60).astype(int), len(ON) - 1)]; HITS = ONT[ONV > np.percentile(ONV, 70)]; SOFT = ONT[(ONV > np.percentile(ONV, 40)) & (ONV <= np.percentile(ONV, 70))]
if len(KICK) < 10: KICK = HITS
if len(SNARE) < 10: SNARE = SOFT
def env(arr, t, tau):
    if len(arr) == 0: return 0.0
    k = np.searchsorted(arr, t, "right") - 1
    return math.exp(-(t - arr[k]) / tau) if k >= 0 else 0.0
def chord_at(t):
    bb = 0
    for k in range(len(SB) - 1):
        if ST[k] <= t < ST[k + 1]: bb = SB[k] + (t - ST[k]) / max(1e-6, ST[k + 1] - ST[k]) * (SB[k + 1] - SB[k])
    return CHORDS[min(int(bb), len(CHORDS) - 1)]
def sec_at(t): return max(0, int(np.searchsorted(SEC_T, t, "right")) - 1)
MEL = [(s, e, p, g) for s, e, p, g in NOTES if g in (0, 1, 2)]
BOXN = np.array([s for s, e, p, g in NOTES if g == 0])
# スヌーズ: 目覚ましのオルゴールが鳴りはじめる所（前の音から 1 小節以上あいた所）を「また鳴った」とみなし、「ハッ」までに 10 回押す
_rings = [BOXN[0]] if len(BOXN) else []
for s in BOXN[1:]:
    if s - _rings[-1] > BAR * 1.5 and s < SEC_T[NM.index("ハッ")]: _rings.append(s)
_hat = SEC_T[NM.index("ハッ")]
RINGS = [min(_rings, key=lambda r: abs(r - g)) if _rings and min(abs(r - g) for r in _rings) < BAR else g for g in np.linspace(0.6, _hat - 0.6, 10)]   # ハッまでに均等に10回（近くでオルゴールが鳴りはじめていればそこに合わせる）
CHORUS = {"ふわふわの夢", "走れ走れ", "駅まで全力", "おふとんへダイブ", "フック"}
# 眠りの深さ（曲全体の線）: 静かなほど深い。走る所は浅い
DEPTH = 1 - np.clip(RSM / max(1e-6, np.percentile(RSM, 98)), 0, 1)

# ---------------- 画面の色と枠 ----------------
P = dict(page=(251, 249, 250), card=(255, 255, 255), ink=(34, 30, 44), sub=(140, 134, 150), line=(214, 208, 220), acc=(96, 170, 170), hot=(240, 110, 150),
         grid=(240, 237, 243), mint=(170, 222, 210), lav=(196, 180, 236), butter=(250, 222, 140), night=(60, 64, 98))
GC = [(240, 110, 150), (150, 120, 220), (96, 170, 170), (250, 180, 90), (110, 160, 230), (200, 150, 220), (70, 80, 120), (170, 170, 180)]
M = 44; PANELS = []
def frame_box(d, b, label, sub):
    x0, y0, x1, y1 = b; C = 14
    d.polygon([(x0 + C, y0), (x1, y0), (x1, y1 - C), (x1 - C, y1), (x0, y1), (x0, y0 + C)], fill=P["card"], outline=P["line"])
    for (cx_, cy_) in ((x0 + 6, y1 - 6), (x1 - 6, y0 + 6)): d.line((cx_ - 5, cy_, cx_ + 5, cy_), fill=P["sub"]); d.line((cx_, cy_ - 5, cx_, cy_ + 5), fill=P["sub"])
    tw = int(d.textlength(label, font=fS)) + 22
    d.rectangle((x0 + C + 6, y0 + 6, x0 + C + 6 + tw, y0 + 28), fill=P["acc"]); d.text((x0 + C + 17, y0 + 9), label, font=fS, fill=P["card"])
    if sub: d.text((x1 - 16, y0 + 10), sub, font=fXS, fill=P["sub"], anchor="ra")
    PANELS.append((b, tw))
def lerp(a, b, k): k = min(1, max(0, k)); return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
TOP = (M, 196, W - M, 440); WIN = (M, 464, 640, 1300); SPEC = (664, 464, W - M, 760); ROLL = (664, 784, W - M, 1300)
HYP = (M, 1324, W - M, 1500); MIX = (M, 1524, 560, 1836); SCOPE = (584, 1524, W - M, 1836)
base = Image.new("RGB", (W, H), P["page"]); d = ImageDraw.Draw(base)
for yy in range(0, H, 24): d.line((0, yy, W, yy), fill=(246, 244, 247))
for xx in range(0, W, 24): d.line((xx, 0, xx, H), fill=(248, 246, 249))
d.text((M, 58), "SNOOZE No.10", font=f(MONOB, 46), fill=P["ink"]); d.text((M + 2, 116), "スヌーズ10回目  ·  CC02  ·  インスト", font=f(JPM, 20), fill=P["hot"])
d.text((M + 2, 146), "CUTECORE / ELECTRONIC  ·  196 BPM  ·  D♭ MAJOR  ·  NO DRUMS  ·  ALL CHARTS FROM THE SOUND", font=fXS, fill=P["sub"])
frame_box(d, TOP, "ALARM ARRAY / 10 SLOTS", "SNOOZE LOG"); frame_box(d, WIN, "CHART WINDOW", ""); frame_box(d, SPEC, "SPECTRO / WATERFALL", "40 Hz - 12 kHz")
frame_box(d, ROLL, "MUSIC BOX ROLL", "4 BARS"); frame_box(d, HYP, "SLEEP RECORD / WHOLE SONG", "DEPTH"); frame_box(d, MIX, "LAYERS", "8 CH"); frame_box(d, SCOPE, "SCOPE / L+R", "")
WX0, WY0, WX1, WY1 = WIN[0] + 12, WIN[1] + 40, WIN[2] - 12, WIN[3] - 14; ww, wh = WX1 - WX0, WY1 - WY0
# 眠りの記録（曲全体の線）は先に描いておく
HX0, HX1, HY0, HY1 = HYP[0] + 30, HYP[2] - 30, HYP[1] + 50, HYP[3] - 34
def hx(t): return HX0 + (HX1 - HX0) * t / DUR
def hy(v): return HY0 + (HY1 - HY0) * (0.08 + 0.84 * v)
for k in range(4): yy = HY0 + (HY1 - HY0) * k / 3; d.line((HX0, yy, HX1, yy), fill=P["grid"]); d.text((HX0 - 6, yy - 6), ["AWAKE", "LIGHT", "DREAM", "DEEP"][k], font=f(MONO, 9), fill=P["sub"], anchor="ra")
HPTS = [(hx(t_), hy(DEPTH[col_at(t_)])) for t_ in np.linspace(0, DUR, 600)]
d.line(HPTS, fill=P["line"], width=2)
for j, tj in enumerate(SEC_T):
    d.line((hx(tj), HY1 + 4, hx(tj), HY1 + 12), fill=P["sub"])
    if NM[j] in CHORUS: d.rectangle((hx(tj), HY1 + 14, hx(SEC_T[j + 1] if j + 1 < len(SEC_T) else DUR), HY1 + 18), fill=P["mint"])

# ---------------- グラフの窓 ----------------
KINDS = ["depth", "bars", "donut", "scatter", "radar", "hist", "chroma", "clock", "stack", "step"]
rng = np.random.default_rng(1010); SHOTS = []; t = 0.0; k = 0
while t < DUR + 1:
    lv = float(np.mean(RMS[col_at(t):col_at(t + BAR) + 1])) if col_at(t) < len(RMS) - 1 else 0
    L = 4 * BAR if lv < 0.35 else 2 * BAR if lv < 0.7 else BAR
    nxt = [s for s in SEC_T if s > t + 1e-3]
    if nxt and t + L > nxt[0]: L = nxt[0] - t                                            # 場面の変わり目でかならず切りかえる
    kind = KINDS[(k * 3 + int(rng.integers(0, 4))) % len(KINDS)] if k else "clock"
    r = rng.random(); eff = "mono" if r < 0.26 else "mosaic" if r < 0.46 else "both" if r < 0.56 else "invert" if r < 0.64 else None
    SHOTS.append(dict(t0=t, t1=t + L, kind=kind, eff=eff, seed=int(rng.integers(0, 1 << 30)), z=rng.uniform(1.0, 1.12)))
    t += max(L, BP); k += 1
SHT = np.array([s["t0"] for s in SHOTS])
def shot_at(t): return SHOTS[max(0, int(np.searchsorted(SHT, t, "right")) - 1)]
def mosaic(im, bs):
    bs = max(2, int(bs)); w0, h0 = im.size; return im.resize((max(1, w0 // bs), max(1, h0 // bs)), Image.BILINEAR).resize((w0, h0), Image.NEAREST)
def mono(im): return ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1).convert("RGB")
def axes(dd, x0, y0, x1, y1, xl, yl, nx=6, ny=5):
    for i in range(nx + 1): xx = x0 + (x1 - x0) * i / nx; dd.line((xx, y0, xx, y1), fill=P["grid"])
    for i in range(ny + 1): yy = y0 + (y1 - y0) * i / ny; dd.line((x0, yy, x1, yy), fill=P["grid"])
    dd.line((x0, y0, x0, y1), fill=P["ink"], width=2); dd.line((x0, y1, x1, y1), fill=P["ink"], width=2)
    dd.text((x1, y1 + 8), xl, font=fXS, fill=P["sub"], anchor="ra"); dd.text((x0 + 6, y0 - 4), yl, font=fXS, fill=P["sub"])
def chart(kind, t, w, h, seed, n):
    im = Image.new("RGB", (w, h), P["card"]); dd = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    x0, y0, x1, y1 = 56, 110, w - 30, h - 120; lvl = float(RMS[col_at(t)]); c = col_at(t)
    ek = env(KICK, t, 0.15)
    if kind == "depth":                                     # 眠りの深さ: 直前 12 秒の線（面ぬり）
        axes(dd, x0, y0, x1, y1, "-12 s .. now", "SLEEP DEPTH")
        ts = np.linspace(t - 12, t, 160); vs = [DEPTH[col_at(max(0, q))] for q in ts]
        pts = [(x0 + (x1 - x0) * i / 159, y1 - (y1 - y0) * (0.1 + 0.8 * v)) for i, v in enumerate(vs)]
        dd.polygon(pts + [(x1, y1), (x0, y1)], fill=lerp(P["card"], P["lav"], 0.55)); dd.line(pts, fill=P["night"], width=3)
        dd.ellipse((pts[-1][0] - 9, pts[-1][1] - 9, pts[-1][0] + 9, pts[-1][1] + 9), fill=P["hot"])
        dd.text((x0 + 10, y0 + 10), f"{vs[-1] * 100:5.1f} %", font=f(MONOB, 54), fill=P["night"])
    elif kind == "bars":                                    # 音の柱（40 本）
        axes(dd, x0, y0, x1, y1, "40 Hz .. 12 kHz", "LEVEL", nx=8)
        bw = (x1 - x0) / NB
        for i in range(NB):
            v = float(BARS[i, c]); hh = (y1 - y0) * v; cc = GC[i * 8 // NB]
            dd.rectangle((x0 + i * bw + 2, y1 - hh, x0 + (i + 1) * bw - 2, y1), fill=lerp(P["card"], cc, 0.4 + 0.6 * v))
            pk = float(BARS[i, max(0, c - 40):c + 1].max()); dd.line((x0 + i * bw + 2, y1 - (y1 - y0) * pk, x0 + (i + 1) * bw - 2, y1 - (y1 - y0) * pk), fill=P["ink"], width=2)
    elif kind == "donut":                                   # 家を出るまでの残り時間（走る所までの残りの秒）
        tgt = SEC_T[NM.index("走れ走れ")]; left = max(0.0, tgt - t) if t < tgt else 0.0
        cx, cy, R = w / 2, (y0 + y1) / 2, min(x1 - x0, y1 - y0) * 0.42
        dd.ellipse((cx - R, cy - R, cx + R, cy + R), fill=P["grid"]); frac = 1 - left / tgt if t < tgt else (t - tgt) / max(1, DUR - tgt)
        dd.pieslice((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * frac, fill=P["hot"] if t < tgt else P["acc"])
        dd.ellipse((cx - R * 0.62, cy - R * 0.62, cx + R * 0.62, cy + R * 0.62), fill=P["card"])
        lab = f"{int(left // 60)}:{int(left % 60):02d}" if t < tgt else f"{frac * 100:3.0f}%"
        dd.text((cx, cy - 18), lab, font=f(MONOB, 64), fill=P["ink"], anchor="mm"); dd.text((cx, cy + 34), "TIME LEFT" if t < tgt else "WAY HOME", font=fS, fill=P["sub"], anchor="mm")
    elif kind == "scatter":                                 # 旋律の散布図（音の高さ × 時間）と、ならした線
        axes(dd, x0, y0, x1, y1, "-8 s .. now", "PITCH")
        pts = [(s, p, g) for s, e, p, g in MEL if t - 8 <= s <= t]
        for s, p, g in pts:
            xx = x0 + (x1 - x0) * (s - t + 8) / 8; yy = y1 - (y1 - y0) * (min(96, max(48, p)) - 48) / 48; rr = 4 + 10 * math.exp(-(t - s) / 0.4)
            dd.ellipse((xx - rr, yy - rr, xx + rr, yy + rr), fill=GC[g], outline=P["card"])
        if len(pts) > 3:
            xs = np.array([s for s, p, g in pts]); ys = np.array([p for s, p, g in pts], float); a, b_ = np.polyfit(xs - t, ys, 1)
            dd.line((x0, y1 - (y1 - y0) * (a * -8 + b_ - 48) / 48, x1, y1 - (y1 - y0) * (b_ - 48) / 48), fill=P["ink"], width=2)
            dd.text((x1, y0 + 6), f"slope {a:+.2f}", font=fS, fill=P["ink"], anchor="ra")
    elif kind == "radar":                                   # 楽器のレーダー
        cx, cy, R = w / 2, (y0 + y1) / 2, min(x1 - x0, y1 - y0) * 0.44
        for q in range(1, 5): dd.polygon([(cx + R * q / 4 * math.cos(2 * math.pi * i / 8 - math.pi / 2), cy + R * q / 4 * math.sin(2 * math.pi * i / 8 - math.pi / 2)) for i in range(8)], outline=P["line"])
        vs = [LV[g, min(n, LV.shape[1] - 1)] for g in range(8)]; vp = [LV[g, max(0, n - 12)] for g in range(8)]
        for vv, cc_, wd in ((vp, P["lav"], 2), (vs, P["hot"], 4)):
            pts = [(cx + R * (0.12 + 0.88 * v) * math.cos(2 * math.pi * i / 8 - math.pi / 2), cy + R * (0.12 + 0.88 * v) * math.sin(2 * math.pi * i / 8 - math.pi / 2)) for i, v in enumerate(vv)]
            dd.line(pts + [pts[0]], fill=cc_, width=wd)
        for i, (gn, _) in enumerate(GR):
            a0 = 2 * math.pi * i / 8 - math.pi / 2; dd.text((cx + (R + 26) * math.cos(a0), cy + (R + 26) * math.sin(a0)), gn, font=fXS, fill=P["ink"], anchor="mm")
    elif kind == "hist":                                    # ここまでに鳴った音の高さ（12 の音名）
        axes(dd, x0, y0, x1, y1, "PITCH CLASS", "COUNT", nx=12)
        cnt = np.zeros(12)
        for s, e, p, g in MEL:
            if s > t: break
            cnt[p % 12] += 1 + 2 * math.exp(-(t - s) / 0.5)
        mx = max(1, cnt.max()); bw = (x1 - x0) / 12
        for i in range(12):
            hh = (y1 - y0) * cnt[i] / mx; dd.rectangle((x0 + i * bw + 4, y1 - hh, x0 + (i + 1) * bw - 4, y1), fill=P["hot"] if cnt[i] == mx else P["mint"])
            dd.text((x0 + (i + 0.5) * bw, y1 + 10), PCN[i], font=f(MONO, 11), fill=P["sub"], anchor="ma")
    elif kind == "chroma":                                  # 和音の色の表（12 音 × 直前 6 秒）
        axes(dd, x0, y0, x1, y1, "-6 s .. now", "CHROMA", nx=6, ny=12)
        cols = 48; cw = (x1 - x0) / cols; rh = (y1 - y0) / 12
        for i in range(cols):
            cc = col_at(t - 6 + 6 * i / (cols - 1))
            for pc in range(12):
                v = float(CHROMA[pc, min(cc, CHROMA.shape[1] - 1)]); dd.rectangle((x0 + i * cw + 1, y1 - (pc + 1) * rh + 1, x0 + (i + 1) * cw - 1, y1 - pc * rh - 1), fill=lerp(P["card"], P["night"], v ** 1.5))
        dd.text((x1, y0 - 4), "CHORD " + chord_at(t), font=f(MONOB, 18), fill=P["hot"], anchor="rd")
    elif kind == "clock":                                   # 目覚まし時計（物語の時刻: 7:00 から。日曜日に気づいたら止まる）
        cx, cy, R = w / 2, (y0 + y1) / 2, min(x1 - x0, y1 - y0) * 0.43
        dd.ellipse((cx - R, cy - R, cx + R, cy + R), fill=P["card"], outline=P["ink"], width=6)
        for q in range(60):
            a0 = 2 * math.pi * q / 60; l_ = 26 if q % 5 == 0 else 10; dd.line((cx + (R - 10) * math.sin(a0), cy - (R - 10) * math.cos(a0), cx + (R - 10 - l_) * math.sin(a0), cy - (R - 10 - l_) * math.cos(a0)), fill=P["ink"], width=4 if q % 5 == 0 else 2)
        mins = 7 * 60 + min(t, SEC_T[NM.index("にちようび")]) * 0.35; hh_, mm_ = mins / 60, mins % 60
        for ang, ln, wd, cc_ in ((hh_ / 12 * 2 * math.pi, R * 0.5, 12, P["ink"]), (mm_ / 60 * 2 * math.pi, R * 0.78, 7, P["ink"]), ((t % 60) / 60 * 2 * math.pi, R * 0.85, 3, P["hot"])):
            dd.line((cx, cy, cx + ln * math.sin(ang), cy - ln * math.cos(ang)), fill=cc_, width=wd)
        dd.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=P["hot"])
        sh_ = 4 * ek * math.sin(t * 90); dd.ellipse((cx - R * 0.8 + sh_, cy - R - 46, cx - R * 0.35 + sh_, cy - R - 4), fill=P["butter"], outline=P["ink"], width=4)
        dd.ellipse((cx + R * 0.35 - sh_, cy - R - 46, cx + R * 0.8 - sh_, cy - R - 4), fill=P["butter"], outline=P["ink"], width=4)
        dd.text((cx, cy + R * 0.42), f"{int(hh_):02d}:{int(mm_):02d}", font=f(MONOB, 30), fill=P["night"], anchor="mm")
    elif kind == "stack":                                   # 楽器の強さの積み重ね（直前 6 秒）
        axes(dd, x0, y0, x1, y1, "-6 s .. now", "LAYERS")
        T = 90; acc = np.zeros(T)
        for g in range(8):
            vs = np.array([LV[g, max(0, n - T + i)] for i in range(T)]) * 0.32; nxt = acc + vs
            pts = [(x0 + (x1 - x0) * i / (T - 1), y1 - (y1 - y0) * min(1, nxt[i])) for i in range(T)] + [(x0 + (x1 - x0) * i / (T - 1), y1 - (y1 - y0) * min(1, acc[i])) for i in reversed(range(T))]
            dd.polygon(pts, fill=lerp(P["card"], GC[g], 0.75)); acc = nxt
    elif kind == "step":                                    # スヌーズを押した回数（階段の線）
        axes(dd, x0, y0, x1, y1, "TIME", "SNOOZE", nx=10, ny=10)
        k_ = int(np.searchsorted(RINGS, t, "right")); tm = max(t, 1)
        pts = [(x0, y1)]; cur = 0
        for q, rt in enumerate(RINGS):
            if rt > t: break
            xx = x0 + (x1 - x0) * rt / tm; pts += [(xx, y1 - (y1 - y0) * cur / 10), (xx, y1 - (y1 - y0) * (q + 1) / 10)]; cur = q + 1
        pts.append((x1, y1 - (y1 - y0) * cur / 10)); dd.line(pts, fill=P["hot"], width=4)
        dd.text((x0 + 14, y0 + 10), f"x{k_:02d}", font=f(MONOB, 80), fill=P["night"])
    dd.text((x0, 40), kind.upper(), font=f(MONOB, 30), fill=P["ink"]); dd.text((x0, 76), f"FIG.{seed % 97:02d}  ·  t={t:6.2f}s  ·  lvl {lvl:4.2f}", font=fXS, fill=P["sub"])
    return im
def big_word(im, word, age, t, w, h, r):
    if not word: return
    dd = ImageDraw.Draw(im)
    if word.startswith("@"):                                # たて書きの日本語（黒い帯の上に白）
        s = word[1:]; fs = 92; x = w - 130; dd.rectangle((x - 22, 0, w, h), fill=(20, 18, 28))
        n_ = min(len(s), int(age / 0.18) + 1)
        for i, ch in enumerate(s[:n_]): dd.text((x + 46, 120 + i * (fs + 8)), ch, font=f(JPM, fs), fill=(255, 255, 255), anchor="mt")
        return
    lines = word.split("\n"); fs = 92
    while fs > 40 and max(ImageDraw.Draw(im).textlength(l, font=f(SANSB, fs)) for l in lines) > w - 80: fs -= 4
    vis = int(age / 0.06) + 1; used = 0
    for i, ln in enumerate(lines):
        part = ln[:max(0, vis - used)]; used += len(ln)
        yy = h * 0.34 + i * (fs + 6); jx = int(r.integers(-4, 5)) if age < 0.4 else 0
        dd.text((40 + jx, yy), part, font=f(SANSB, fs), fill=(255, 255, 255), stroke_width=6, stroke_fill=(20, 18, 28))
def window(t, beat, n):
    sh = shot_at(t); u = (t - sh["t0"]) / max(1e-3, sh["t1"] - sh["t0"]); z = sh["z"] + 0.06 * u
    cw, ch = int(ww * z), int(wh * z); im = chart(sh["kind"], t, cw, ch, sh["seed"], n)
    ox, oy = (cw - ww) // 2, (ch - wh) // 2; im = im.crop((ox, oy, ox + ww, oy + wh))
    ek = env(KICK, t, 0.16); es = env(SNARE, t, 0.2); r = np.random.default_rng(int(beat * 4) * 13 + 7); eff = sh["eff"]
    if es > 0.6 and r.random() < 0.22: eff = "mono" if eff is None else eff
    if eff in ("mono", "both"): im = mono(im)
    if eff in ("mosaic", "both"): im = mosaic(im, 6 + 18 * ek)
    if eff == "invert": im = ImageOps.invert(im)
    a = np.asarray(im).astype(np.int16)
    if ek > 0.35 or t - sh["t0"] < 0.18:
        s_ = int(2 + 9 * max(ek, math.exp(-(t - sh["t0"]) / 0.18))); o = a.copy(); o[..., 0] = np.roll(a[..., 0], s_, 1); o[..., 2] = np.roll(a[..., 2], -s_, 1); a = o
    if es > 0.3:
        for _ in range(int(r.integers(2, 6))):
            y0 = int(r.integers(0, wh - 30)); hh = int(r.integers(6, 40)); a[y0:y0 + hh] = np.roll(a[y0:y0 + hh], int(r.integers(-40, 40) * es), 1)
    if ek > 0.5 and r.random() < 0.45:                       # 白い紙と、黒い四角（かすれた貼り紙）
        x0, y0 = int(r.integers(0, ww - 160)), int(r.integers(0, wh - 80)); sl = a[y0:y0 + int(r.integers(24, 90)), x0:x0 + int(r.integers(80, 260))]; sl[:] = (sl * 0.15 + 250 * 0.85).astype(np.int16)
    if es > 0.5 and r.random() < 0.3:
        x0, y0 = int(r.integers(0, ww - 60)), int(r.integers(0, wh - 60)); a[y0:y0 + int(r.integers(8, 50)), x0:x0 + int(r.integers(20, 140))] = 22
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); si = sec_at(t)
    big_word(im, WORD.get(NM[si]), t - SEC_T[si], t, ww, wh, r)
    dd = ImageDraw.Draw(im)
    tag = {None: "COLOR", "mono": "MONO", "mosaic": "MOSAIC", "both": "MONO+MOSAIC", "invert": "NEGATIVE"}[eff]
    dd.rectangle((0, wh - 36, ww, wh), fill=(20, 18, 28)); dd.text((14, wh - 28), f"#{SHOTS.index(sh):03d}  {sh['kind'].upper():8s} {tag}", font=f(MONOB, 15), fill=(255, 255, 255))
    dd.text((ww - 14, wh - 28), SEC_N[si][:18], font=f(MONOB, 15), fill=P["mint"], anchor="ra")
    return im, sh

WF = np.zeros((90, NB), np.float32)                         # スペクトルの滝（上から下へ流れる）
def frame(n, t):
    global WF
    im = base.copy(); d = ImageDraw.Draw(im)
    beat = t / BP; bar = int(beat // 4); bi = beat - bar * 4; si = sec_at(t); c = col_at(t); lvl = float(RMS[c]); pr = t / DUR; since = t - SEC_T[si]
    ek = env(KICK, t, 0.18)
    d.text((W - M, 64), f"{SEC_N[si]}", font=f(MONOB, 22), fill=P["hot"], anchor="ra")
    d.text((W - M, 96), f"SEC {si + 1:02d}/{len(SEC_N)}  ·  BAR {bar + 1:03d}.{int(bi) + 1}  ·  {int(t // 60)}:{t % 60:05.2f}", font=fS, fill=P["ink"], anchor="ra")
    # ---- 目覚ましの 10 個のランプ ＋ 状態 ----
    tx0, ty0 = TOP[0] + 24, TOP[1] + 46; k_ = int(np.searchsorted(RINGS, t, "right"))
    for q in range(10):
        cx_, cy_ = tx0 + 30 + (q % 5) * 62, ty0 + 30 + (q // 5) * 62; age = t - RINGS[q] if q < k_ else -1
        on = q < k_; flash = math.exp(-age / 0.35) if age >= 0 else 0
        d.rounded_rectangle((cx_ - 26, cy_ - 26, cx_ + 26, cy_ + 26), 8, fill=lerp(P["mint"] if on else P["grid"], P["hot"], flash), outline=P["ink"] if q == k_ - 1 else P["line"], width=3 if q == k_ - 1 else 1)
        d.text((cx_, cy_), f"{q + 1:02d}", font=f(MONOB, 18), fill=P["card"] if on else P["sub"], anchor="mm")
    d.text((tx0, ty0 + 134), f"SNOOZE  {k_:02d} / 10", font=f(MONOB, 22), fill=P["ink"])
    # 状態の帯
    state = "SLEEPING" if t < SEC_T[NM.index("ハッ")] else "PANIC" if t < SEC_T[NM.index("ん？")] else "CONFUSED" if t < SEC_T[NM.index("なんだ、休みじゃん")] else "RELIEVED" if t < SEC_T[NM.index("おやすみ")] else "SLEEPING AGAIN"
    bx0, bx1, by = tx0, TOP[2] - 24, TOP[3] - 38
    d.rectangle((bx0, by, bx1, by + 24), outline=P["acc"], width=2); d.rectangle((bx0 + 2, by + 2, bx0 + 2 + (bx1 - bx0 - 4) * pr, by + 22), fill=lerp(P["mint"], P["hot"], ek * 0.6))
    d.text(((bx0 + bx1) / 2, by + 12), state + ("  _" if n % 20 < 10 else "   "), font=f(MONOB, 15), fill=P["ink"], anchor="mm")
    # 右がわ: 結線とメーター（楽器の強さを縦の小さな柱で）
    mx0 = tx0 + 340; my0 = ty0 + 4
    for g in range(8):
        v = LV[g, min(n, LV.shape[1] - 1)]; yy = my0 + g * 16
        d.text((mx0, yy), GR[g][0][:8], font=f(MONO, 10), fill=P["sub"])
        for s_ in range(24):
            on = s_ / 24 < v; d.rectangle((mx0 + 70 + s_ * 9, yy + 1, mx0 + 76 + s_ * 9, yy + 11), fill=GC[g] if on else P["grid"])
    gx0 = mx0 + 300
    for q in range(16):
        xx = gx0 + (q % 4) * 34; yy = my0 + (q // 4) * 34; v = float(BARS[q * 2:(q + 1) * 2 + 1, c].mean())
        d.rectangle((xx, yy, xx + 28, yy + 28), fill=lerp(P["grid"], P["acc"], v ** 1.4), outline=P["ink"] if v > 0.8 else P["line"])
    for g in range(8):                                       # 結線（強い楽器ほど濃い線）
        v = LV[g, min(n, LV.shape[1] - 1)]
        if v > 0.45: d.line((mx0 + 290, my0 + g * 16 + 6, gx0 - 4, my0 + 14 + (g % 4) * 34), fill=lerp(P["line"], P["hot"], v), width=2)
    # ---- グラフの窓 ----
    wim, sh = window(t, beat, n); im.paste(wim, (WX0, WY0))
    # ---- スペクトルの滝 ----
    WF = np.roll(WF, 1, 0); WF[0] = BARS[:, c]
    sx0, sx1, sy0, sy1 = SPEC[0] + 16, SPEC[2] - 16, SPEC[1] + 40, SPEC[3] - 34
    cw_ = (sx1 - sx0) / NB; rh = (sy1 - sy0) / WF.shape[0]
    arr = np.asarray(im).copy()
    sub = (np.clip(1 - WF[:, :, None] * np.array([0.80, 0.86, 0.66])[None, None, :], 0, 1) * 255).astype(np.uint8)
    sub = np.asarray(Image.fromarray(sub).resize((int(sx1 - sx0), int(sy1 - sy0)), Image.NEAREST)); arr[int(sy0):int(sy0) + sub.shape[0], int(sx0):int(sx0) + sub.shape[1]] = sub
    im = Image.fromarray(arr); d = ImageDraw.Draw(im)
    for hz, lab in ((100, "100"), (500, "500"), (1000, "1k"), (4000, "4k")):
        xx = sx0 + (sx1 - sx0) * math.log(hz / 40) / math.log(12000 / 40); d.line((xx, sy1, xx, sy1 + 5), fill=P["ink"]); d.text((xx, sy1 + 7), lab, font=f(MONO, 10), fill=P["sub"], anchor="ma")
    d.text((SPEC[2] - 18, SPEC[3] - 20), f"EXP 1/{30 + int(60 * lvl)}  @{t:06.2f}", font=f(MONO, 10), fill=P["ink"], anchor="ra")
    # ---- 鍵盤の巻き紙（オルゴール・夢のリード・ポッと）----
    rx0, rx1, ry0, ry1 = ROLL[0] + 46, ROLL[2] - 14, ROLL[1] + 44, ROLL[3] - 40; span = 4 * BAR; tl = t - span * 0.25; lo, hi = 60, 100
    kh = (ry1 - ry0) / (hi - lo + 1)
    for pp in range(lo, hi + 1):
        yy = ry1 - (pp - lo + 1) * kh; blk = pp % 12 in (1, 3, 6, 8, 10)
        d.rectangle((ROLL[0] + 16, yy, ROLL[0] + 42, yy + kh), fill=P["ink"] if blk else P["card"], outline=P["line"])
        if blk: d.rectangle((rx0, yy, rx1, yy + kh), fill=P["grid"])
        if pp % 12 == 1: d.text((ROLL[0] + 44, yy), f"Db{pp // 12 - 1}", font=f(MONO, 9), fill=P["sub"])
    for bb in range(-2, 6):
        xx = rx0 + (bb * BAR - (tl % BAR)) / span * (rx1 - rx0)
        if rx0 <= xx <= rx1: d.line((xx, ry0, xx, ry1), fill=P["line"])
    act = set()
    for s_, e_, p_, g in MEL:
        if e_ < tl or s_ > tl + span or not lo <= p_ <= hi: continue
        x0 = max(rx0, rx0 + (s_ - tl) / span * (rx1 - rx0)); x1 = min(rx1, rx0 + (e_ - tl) / span * (rx1 - rx0)); yy = ry1 - (p_ - lo + 1) * kh
        on = s_ <= t < e_
        if on: act.add(p_); d.rectangle((x0 - 2, yy - 2, max(x0 + 5, x1 + 2), yy + kh + 2), fill=lerp(P["card"], GC[g], 0.3))
        d.rectangle((x0, yy + 1, max(x0 + 3, x1 - 1), yy + kh - 1), fill=GC[g] if (on or s_ > t) else lerp(P["card"], GC[g], 0.45))
    for p_ in act: yy = ry1 - (p_ - lo + 1) * kh; d.rectangle((ROLL[0] + 16, yy, ROLL[0] + 42, yy + kh), fill=P["hot"])
    px = rx0 + 0.25 * (rx1 - rx0); d.line((px, ry0, px, ry1), fill=P["hot"], width=2); d.polygon([(px - 7, ry0 - 10), (px + 7, ry0 - 10), (px, ry0)], fill=P["hot"])
    d.text((ROLL[0] + 18, ROLL[3] - 30), f"CHORD {chord_at(t):8s}  NOTES {len(act):d}", font=fS, fill=P["ink"])
    # ---- 眠りの記録（曲全体）: 通った所を濃く ----
    pts = [(hx(t_), hy(DEPTH[col_at(t_)])) for t_ in np.linspace(0, t, max(2, int(600 * pr)))]
    if len(pts) > 1: d.line(pts, fill=P["night"], width=3)
    xh = hx(t); yh = hy(DEPTH[c]); d.line((xh, HY0, xh, HY1), fill=P["hot"]); d.ellipse((xh - 7, yh - 7, xh + 7, yh + 7), fill=P["hot"])
    for q, rt in enumerate(RINGS):
        if rt <= t: xr = hx(rt); d.text((xr, HY0 - 16), "z" if q < 9 else "Z", font=f(MONOB, 12), fill=P["acc"], anchor="ma")
    # ---- 楽器の強さ（横の柱）----
    lx0, ly0 = MIX[0] + 24, MIX[1] + 48; lh = (MIX[3] - 20 - ly0) / 8
    for g, (gn, _) in enumerate(GR):
        v = LV[g, min(n, LV.shape[1] - 1)]; yy = ly0 + g * lh; pk = LV[g, max(0, n - 20):n + 1].max() if n > 0 else v
        d.text((lx0, yy + 6), gn, font=fXS, fill=P["ink"]); bx0_ = lx0 + 86; bx1_ = MIX[2] - 24
        d.rectangle((bx0_, yy + 4, bx1_, yy + lh - 6), fill=P["grid"]); d.rectangle((bx0_, yy + 4, bx0_ + (bx1_ - bx0_) * v, yy + lh - 6), fill=GC[g])
        d.line((bx0_ + (bx1_ - bx0_) * pk, yy + 2, bx0_ + (bx1_ - bx0_) * pk, yy + lh - 4), fill=P["ink"], width=2)
    # ---- 波形 ----
    qx0, qx1, qy0, qy1 = SCOPE[0] + 20, SCOPE[2] - 20, SCOPE[1] + 44, SCOPE[3] - 20; i0 = int(t * sr); seg = y[i0:i0 + 2048]
    if len(seg) < 2048: seg = np.pad(seg, (0, 2048 - len(seg)))
    mid = (qy0 + qy1) / 2; d.line((qx0, mid, qx1, mid), fill=P["line"])
    for row, (sc, cc_) in enumerate(((1.0, P["night"]), (0.6, P["hot"]))):
        ss = seg[row * 700:row * 700 + 1300]; pts = [(qx0 + (qx1 - qx0) * i / (len(ss) - 1), mid + (qy1 - qy0) * 0.45 * sc * float(np.clip(ss[i] * 2.2, -1, 1))) for i in range(0, len(ss), 4)]
        d.line(pts, fill=cc_, width=2)
    d.text((qx0, qy1 - 16), f"RMS {lvl:4.2f}   PEAK {float(np.abs(seg).max()):4.2f}", font=fXS, fill=P["ink"])
    # ---- 下の帯 ----
    rr = np.random.default_rng(int(beat * 2))
    d.text((M, 1858), "SUNSHINE PIXEL SOUND   ·   SNOOZE No.10   ·   ORIGINAL", font=fS, fill=P["sub"])
    d.text((W - M, 1858), " ".join(f"{v_:02X}" for v_ in rr.integers(0, 256, 10)), font=fXS, fill=P["acc"], anchor="ra")
    d.text((M, 1882), f"> SCAN {n:06d}/{N:06d}  " + ("_" if n % 16 < 8 else " "), font=fXS, fill=P["ink"])
    for k9, ((x0p, y0p, x1p, y1p), tw) in enumerate(PANELS):
        d.rectangle((x0p + 20 + tw + 8, y0p + 12, x0p + 20 + tw + 18, y0p + 22), fill=P["hot"] if (int(beat) + k9) % 2 == 0 else P["line"])
    # ---- 画面全体: 場面の変わり目は大きなモザイクから戻る。ときどき一瞬モノクロ ----
    if si > 0 and since < 0.35: im = mosaic(im, 4 + 60 * (1 - since / 0.35) ** 2)
    rf = np.random.default_rng(bar * 31 + 5)
    if rf.random() < 0.1 and abs(bi - rf.integers(0, 4)) < 0.15: im = mono(im)
    return im

enc = None
if not STILLS:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-ss", str(START), "-t", str(DUR - START), "-i", SONG, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
frames = range(int(START * FPS), N) if not STILLS else [int(float(s) * FPS) for s in STILLS]
for n in frames:
    t = n / FPS
    if STILLS:                                               # 確認用: 滝をためるため、少し前から回す
        for m in range(max(0, n - 90), n): frame(m, m / FPS)
    im = frame(n, t)
    if STILLS: os.makedirs("/tmp/iv", exist_ok=True); im.save(f"/tmp/iv/cc02_{t:06.2f}.png"); continue
    enc.stdin.write(np.asarray(im).tobytes())
if enc: enc.stdin.close(); enc.wait(); os.replace(OUT + ".tmp.mp4", OUT); print("ok", OUT)
