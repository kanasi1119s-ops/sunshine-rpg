"""「FOOTPRINTS FOR TWO」（UG07 ふたりぶんの足あと・BGM）の縦長の音楽動画（1080×1920・30fps）。2026-11-28 に作ったもの（v2）を、2026-11-29 リポジトリに入れた。
BASEMENT（地下三階）と同じ「計器の画面」の作りで、配置と波形の形を変えた:
・右上の大きな窓: 拍に合わせて踊る女の子（ノイズなし。元の白い地を薄暗くしただけの背景に、雪の結晶がうしろを降る）
・左上: 丸い波形／左中: パートごとの縦のメーター／左下: 場面の道のり（足あと）／中: 楽譜のロール／下: 上下に鏡写しのスペクトル
使い方: python3 footprints_viz.py <出力.mp4> [<秒で切る>] [<確認用の秒,秒,…（PNG だけ書く）>]
  入力（下の SONG・SJ・HI）: 曲の mp3、曲の JSON（と .secs）、踊りの元（ユーザーの動画を minterpolate で 240fps にしたもの。1280×720、女の子は x=360〜920）
  踊りの元の作り方: ffmpeg -i <元の動画> -vf "minterpolate=fps=240:mi_mode=mci" hi240.mp4（元は 24fps・約11秒・14〜237コマめを1周として使う）"""
import json, re, subprocess, sys, os, math
import numpy as np, librosa
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

SONG = os.environ.get("FV_SONG", '/mnt/user-data/outputs/vt3/all/UG07 ふたりぶんの足あと（BGM・仮）v8.mp3')
SJ = os.environ.get("FV_JSON", '/mnt/user-data/outputs/vbq/ug-07-yuki-v8.json')
HI = os.environ.get("FV_DANCE", '/tmp/lp/hi240.mp4')
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/mv/yuki_mv.mp4'
LIMIT = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else None
STILLS = sys.argv[3].split(',') if len(sys.argv) > 3 else None
W, H, FPS = 1080, 1920, 30
BPM = 110; BP = 60 / BPM; BAR = 4 * BP; OFF = 0.0

PAGE = (228, 233, 240); CARD = (240, 243, 247); INK = (26, 38, 62); SUB = (104, 116, 138)
LINE = (182, 192, 208); ICE = (52, 104, 168); ICE2 = (128, 168, 214); ICE3 = (200, 220, 240); GRID = (212, 220, 232)
RED = (196, 58, 64); RED2 = (230, 150, 150)
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'; MONOB = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
def f(p, s): return ImageFont.truetype(p, s)
fT2 = f(MONO, 20); fS = f(MONO, 15); fXS = f(MONO, 12); fM = f(MONOB, 20)

song = json.load(open(SJ)); secs = [s for s in json.load(open(SJ + '.secs')) if not s['name'].startswith('_')]
def group(p):
    r = p['role']
    if 'キック' in r or 'スネア' in r or 'ハイハット' in r or '手びょうし' in r: return 5
    if '鈴' in r or 'きらめき' in r or 'オルゴール' in r: return 4
    if '効果音' in r or 'DJ' in r or 'パチパチ' in r: return 4
    if 'サックス' in r: return 3
    if p['instrument'] == 'bass': return 1
    if p['instrument'] == 'pad': return 2
    return 0
GROUPS = ['KEYS', 'BASS', 'SYNTH', 'LEAD', 'BELLS', 'DRUMS']
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def midi(s):
    m = re.match(r'([A-G])([#b]?)(-?\d)', s); n = NOTE[m[1]] + (1 if m[2] == '#' else -1 if m[2] == 'b' else 0)
    return 12 * (int(m[3]) + 1) + n
notes = []
for p in song['parts']:
    if p['notes'].startswith('g:'): continue
    b = 0.0; g = group(p)
    for t in p['notes'].split():
        mm = re.match(r'([^:]+):([0-9.]+)', t); nm, d = mm[1], float(mm[2])
        if nm != 'R': notes.append((OFF + b * BP, d * BP, midi(nm), g, '旋律' in p['role'] or 'サックス' in p['role'], p['role']))
        b += d
notes.sort()
NS = np.array([n[0] for n in notes]); NE = np.array([n[0] + n[1] for n in notes]); NP = np.array([n[2] for n in notes]); NG = np.array([n[3] for n in notes])
NMEL = np.array([n[4] for n in notes]); NYOU = np.array(['あなた' in n[5] for n in notes])
pitched = (NG != 5) & ~((NG == 4) & (NP > 90))
PMIN, PMAX = 33, 96
EN = {'サビ別': 'FIRST SNOW', '立ち上げ1': 'BUILD 1', 'フック1': 'HOOK 1', 'B1': 'BRIDGE', 'サビ': 'CHORUS', '立ち上げ2': 'BUILD 2',
      '新': 'NEW PATH', 'フック2': 'HOOK 2', 'A': 'VERSE', 'B2': 'TOGETHER'}
SEC_T = [s['t'] for s in secs]; SEC_N = [EN.get(s['name'], s['name']) for s in secs]

y, sr = librosa.load(SONG, sr=22050); DUR = len(y) / sr
if LIMIT: DUR = min(DUR, LIMIT)
N = int(DUR * FPS)
HOP = sr // 60
st = np.abs(librosa.stft(y, n_fft=2048, hop_length=HOP)); fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
edges = np.geomspace(40, 10000, 49)
BARS = np.stack([st[(fr >= min(edges[i], fr[np.searchsorted(fr, edges[i + 1]) - 1])) & (fr < max(edges[i + 1], edges[i] + 11))].mean(0) for i in range(48)])
BARS = np.nan_to_num(BARS, nan=0.0); BARS = 20 * np.log10(BARS + 1e-6); BARS = np.clip((BARS - np.percentile(BARS, 5)) / (np.percentile(BARS, 99.5) - np.percentile(BARS, 5)), 0, 1)
RMS = librosa.feature.rms(y=y, hop_length=HOP)[0]; RMS = RMS / RMS.max()
BLK = 100; nb = len(y) // BLK; WMX = np.abs(y[:nb * BLK]).reshape(nb, BLK).max(1); WSC = 1 / (WMX.max() + 1e-9)
def col_at(t): return min(int(t * 60), len(RMS) - 1)
LV = np.zeros((6, N + 2))
for s0, d, pch, g, mel, _ in notes:
    i0 = int(s0 * FPS); i1 = int((s0 + d) * FPS)
    if i0 >= N: continue
    for i in range(i0, min(N + 1, i1 + 8)):
        k = (i - i0) / FPS
        v = (np.exp(-k / 0.35) * 0.6 + 0.4) if i <= i1 else 0.4 * np.exp(-(i - i1) / 3)
        LV[g, i] = max(LV[g, i], v)

M = 48
CIRC = (M, 186, 446, 610); METER = (M, 634, 446, 884); ROUTE = (M, 908, 446, 1100)
GIRL = (470, 186, W - M, 1100); ROLL = (M, 1124, W - M, 1490); SPEC = (M, 1514, W - M, 1832)
PANELS = []
def hatch(d, box, step=6, col=LINE):
    x0, y0, x1, y1 = box
    for x in range(x0 - (y1 - y0), x1, step):
        d.line((max(x0, x), y0 + max(0, x0 - x), min(x1, x + (y1 - y0)), y0 + min(y1 - y0, x1 - x)), fill=col, width=1)
def frame_box(d, b, label, sub=''):
    x0, y0, x1, y1 = b; C = 18
    d.polygon([(x0 + C, y0), (x1, y0), (x1, y1 - C), (x1 - C, y1), (x0, y1), (x0, y0 + C)], fill=CARD, outline=LINE)
    L = 26
    d.line((x1 + 3, y0 - 3, x1 - L, y0 - 3), fill=INK, width=3); d.line((x1 + 3, y0 - 3, x1 + 3, y0 + L), fill=INK, width=3)
    d.line((x0 - 3, y1 + 3, x0 + L, y1 + 3), fill=INK, width=3); d.line((x0 - 3, y1 + 3, x0 - 3, y1 - L), fill=INK, width=3)
    d.line((x0 - 3, y0 + C + 4, x0 + C + 4, y0 - 3), fill=INK, width=3); d.line((x1 - C - 4, y1 + 3, x1 + 3, y1 - C - 4), fill=INK, width=3)
    tw = int(d.textlength(label, font=fS)) + 26
    d.polygon([(x0 + C, y0), (x0 + C + tw, y0), (x0 + C + tw - 12, y0 + 24), (x0 + C - 4, y0 + 24)], fill=INK)
    d.text((x0 + C + 10, y0 + 4), label, font=fS, fill=(236, 242, 250))
    hatch(d, (x0 + C + tw + 6, y0 + 6, x0 + C + tw + 70, y0 + 18), 5, LINE)
    if sub: d.text((x1 - 14, y0 + 6), sub, font=fXS, fill=SUB, anchor='ra')
    for k, yy in enumerate(range(y0 + C + 12, y1 - C - 6, 8)):
        d.line((x0 + 1, yy, x0 + (7 if k % 5 == 0 else 3), yy), fill=SUB if k % 5 == 0 else LINE, width=1)
    d.text((x1 - 14, y1 - 18), f'SN-{(x0 * 5 + y0 * 11) % 4096:03X}', font=fXS, fill=SUB, anchor='ra')
    PANELS.append((b, tw))

base = Image.new('RGB', (W, H), PAGE)
rng = np.random.default_rng(4)
arr = np.asarray(base).astype(np.int16) + rng.normal(0, 2.0, (H, W, 1)).astype(np.int16)
for yy in range(0, H, 16): arr[yy, ::2] -= 10
base = Image.fromarray(arr.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(base)
d.text((M, 84), 'FOOTPRINTS FOR TWO', font=f(MONOB, 44), fill=INK)
d.text((M + 2, 138), 'SNOW  ·  CHRISTMAS NIGHT  ·  YOU & ME', font=fXS, fill=SUB)
d.line((M, 166, W - M, 166), fill=LINE, width=2)
for x in range(M, W - M, 24): d.line((x, 166, x + 10, 166), fill=ICE2, width=2)
frame_box(d, CIRC, 'WAVE / RADIAL', '2.0 s'); frame_box(d, METER, 'CHANNELS', 'KEYS · SYNTH · FX'); frame_box(d, ROUTE, 'ROUTE / FOOTPRINTS', '')
frame_box(d, GIRL, 'CAM 07 / SNOWFALL', 'LIVE'); frame_box(d, ROLL, 'NOTE TRAIL', 'YOU · ME'); frame_box(d, SPEC, 'SPECTRUM / MIRROR', '40 Hz - 10 kHz')
d.text((M, 1858), 'SUNSHINE PIXEL SOUND   ·   FOOTPRINTS FOR TWO   ·   ORIGINAL', font=fS, fill=SUB)
MX0, MY0, MX1, MY1 = METER[0] + 30, METER[1] + 40, METER[2] - 20, METER[3] - 46
MW = (MX1 - MX0) // 6
for g, nm in enumerate(GROUPS): d.text((MX0 + g * MW + MW // 2, MY1 + 10), nm, font=fXS, fill=INK, anchor='ma')
RX0, RX1 = ROLL[0] + 50, ROLL[2] - 16; RY0, RY1 = ROLL[1] + 44, ROLL[3] - 24
def ry(p): return RY1 - (p - PMIN) / (PMAX - PMIN) * (RY1 - RY0)
for p in range(PMIN, PMAX + 1):
    if p % 12 == 0:
        d.line((RX0, ry(p), RX1, ry(p)), fill=GRID, width=1); d.text((ROLL[0] + 18, ry(p) - 7), f'C{p // 12 - 1}', font=fXS, fill=ICE)
d.text((ROLL[0] + 30, ROLL[3] - 20), '■ YOU (KEYS)', font=fXS, fill=ICE); d.text((ROLL[0] + 160, ROLL[3] - 20), '■ ME (SAX)', font=fXS, fill=RED)
CX, CY = (CIRC[0] + CIRC[2]) // 2, CIRC[1] + 34 + (CIRC[3] - CIRC[1] - 34) // 2; R0 = 92
d.ellipse((CX - R0 - 64, CY - R0 - 64, CX + R0 + 64, CY + R0 + 64), outline=GRID, width=1)
d.ellipse((CX - R0, CY - R0, CX + R0, CY + R0), outline=LINE, width=1)
for k in range(72):
    a = 2 * math.pi * k / 72; L = 8 if k % 6 == 0 else 4
    d.line((CX + (R0 + 66) * math.cos(a), CY + (R0 + 66) * math.sin(a), CX + (R0 + 66 + L) * math.cos(a), CY + (R0 + 66 + L) * math.sin(a)), fill=SUB if k % 6 == 0 else LINE)

def crystal(dr, cx, cy, r, col, w=1, rot=0.0):
    """雪の結晶（6本の枝と、それぞれに2対の小枝）"""
    for k in range(6):
        a = rot + k * math.pi / 3; ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        dr.line((cx, cy, ex, ey), fill=col, width=w)
        for fr_, ln in ((0.45, 0.32), (0.72, 0.22)):
            bx, by = cx + r * fr_ * math.cos(a), cy + r * fr_ * math.sin(a)
            for s in (1, -1):
                b2 = a + s * math.pi / 4
                dr.line((bx, by, bx + r * ln * math.cos(b2), by + r * ln * math.sin(b2)), fill=col, width=w)

# 女の子の窓（v2 人間「背景を作るんじゃなくて薄暗くするだけでいい。そこに雪の結晶」）
GX0, GY0, GX1, GY1 = GIRL[0] + 10, GIRL[1] + 34, GIRL[2] - 10, GIRL[3] - 12
pw, ph = GX1 - GX0, GY1 - GY0
gy = ph - 20
SKY = np.ones((ph, pw, 3), np.float32) * np.array((246, 246, 246), np.float32) * 0.68
rs = np.random.default_rng(9)
SPR = []
for r in (5, 8, 13, 19):
    for rot in (0.0, 0.26, 0.52):
        im_ = Image.new('L', (2 * r + 5, 2 * r + 5), 0); dd = ImageDraw.Draw(im_)
        crystal(dd, r + 2, r + 2, r, 255, 2 if r >= 13 else 1, rot)
        im_ = im_.filter(ImageFilter.GaussianBlur(0.4 if r < 13 else 0.6))
        SPR.append((r, np.asarray(im_).astype(np.float32) / 255))
NFL = 70
FL = [{'x': rs.uniform(0, pw), 'y': rs.uniform(-ph, ph), 's': int(rs.integers(0, len(SPR))), 'v': 0, 'ph': rs.uniform(0, 6.28)} for _ in range(NFL)]
for q in FL: q['v'] = 22 + 6 * SPR[q['s']][0] + rs.uniform(-10, 10)

# 踊り（拍に合わせる。1歩＝1拍、静かな小節は2倍ゆっくり）
KEY = [14, 23, 32, 51, 73, 88, 95, 109, 131, 142, 152, 162, 183, 237]
BEATS = [1, 1, 2, 2, 2, 1, 1, 2, 1, 1, 1, 2, 4, 2]
rr_ = librosa.feature.rms(y=y)[0]; rt = librosa.times_like(rr_, sr=sr); rr_ = rr_ / rr_.max()
def quiet(t):
    i = int((t - OFF) // BAR); m = (rt >= OFF + i * BAR) & (rt < OFF + (i + 1) * BAR)
    return m.any() and rr_[m].mean() < 0.35
pts = [(0.0, 14.0)]; t = OFF; base_ = 0; full = len(y) / sr
while t < full:
    for k in range(len(KEY) - 1):
        t += BEATS[k] * BP * (2 if quiet(t) else 1); pts.append((t, KEY[k + 1] + base_))
    base_ += 223
    pts.append((t + 1e-3, 14 + base_))
T = np.array([p[0] for p in pts]); FRM = np.array([p[1] for p in pts])
def src_frame(tt):
    fr_ = float(np.interp(tt, T, FRM)); lp = (fr_ - 14) % 223 + 14
    return min(2520, 120 + int(round(lp * 10 / 2)) * 2)
need = sorted(set(src_frame(n / FPS) for n in range(N)))
DW, DH = 560, 720; SC = (pw - 20) / DW; dw, dh = int(DW * SC), int(DH * SC)
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', HI, '-vf', f'crop={DW}:{DH}:360:0,scale={dw}:{dh}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
CACHE = {}; needs = set(need); fi = 0
while True:
    raw = dec.stdout.read(dw * dh * 3)
    if len(raw) < dw * dh * 3: break
    if fi in needs:
        a = np.frombuffer(raw, np.uint8).reshape(dh, dw, 3)
        wh = (a.astype(np.int16).min(2) > 200) & ((a.astype(np.int16).max(2) - a.astype(np.int16).min(2)) < 30)
        lab, nl = ndimage.label(wh)
        border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
        bgm = np.isin(lab, list(border)); bgm = ndimage.binary_dilation(bgm, iterations=1)
        al = 1 - ndimage.gaussian_filter(bgm.astype(np.float32), 0.7); al = np.clip((al - 0.4) / 0.5, 0, 1)
        CACHE[fi] = (a, (al * 255).astype(np.uint8))
    fi += 1
dec.wait()
ox = (pw - dw) // 2; oy = ph - dh - 36

enc = None
if not STILLS:
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-ss', '0', '-t', str(DUR), '-i', SONG, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '22', '-preset', 'veryfast',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUT + '.tmp.mp4'], stdin=subprocess.PIPE)
frames = range(N) if not STILLS else [int(float(s) * FPS) for s in STILLS]
last_t = 0.0
for n in frames:
    t = n / FPS
    dt = t - last_t if STILLS is None else 0.0; last_t = t
    im = base.copy(); d = ImageDraw.Draw(im)
    beat = (t - OFF) / BP; bar = int(beat // 4); bi = beat - bar * 4
    si = max(0, int(np.searchsorted(SEC_T, t, 'right')) - 1)
    lvl = float(RMS[col_at(t)])
    d.text((W - M, 84), 'TRACK UG-07', font=fT2, fill=INK, anchor='ra')
    d.text((W - M, 112), f'{BPM:.1f} BPM  /  {int(t // 60):02d}:{t % 60:04.1f}', font=fS, fill=SUB, anchor='ra')
    d.text((W - M, 136), f'BAR {bar + 1:03d}  BEAT {int(bi) + 1}', font=fS, fill=ICE, anchor='ra')
    K = 180; i_now = int(t * sr / BLK)
    idx = np.clip(i_now - (np.arange(K) * (2.0 * sr / BLK) / K).astype(int), 0, nb - 1); amp = WMX[idx] * WSC
    for k in range(K):
        a = -math.pi / 2 + 2 * math.pi * k / K; L = amp[k] * 58; c = ICE if k < K // 6 else ICE2; ca, sa = math.cos(a), math.sin(a)
        d.line((CX + (R0 + 2) * ca, CY + (R0 + 2) * sa, CX + (R0 + 2 + L) * ca, CY + (R0 + 2 + L) * sa), fill=c, width=2)
        if k % 2 == 0: d.line((CX + (R0 - 2) * ca, CY + (R0 - 2) * sa, CX + (R0 - 2 - L * 0.35) * ca, CY + (R0 - 2 - L * 0.35) * sa), fill=ICE3, width=1)
    pulse = 1 + 0.18 * max(0, 1 - bi % 1 * 4) * (0.5 + lvl)
    crystal(d, CX, CY, 46 * pulse, INK, 3, rot=beat * 0.05); d.ellipse((CX - 5, CY - 5, CX + 5, CY + 5), fill=RED)
    d.text((CIRC[0] + 26, CIRC[3] - 28), f'LVL {lvl:4.2f}', font=fXS, fill=INK); d.text((CIRC[2] - 14, CIRC[3] - 42), 'NOW ▲', font=fXS, fill=ICE, anchor='ra')
    for g in range(6):
        v = LV[g, n] if n < LV.shape[1] else 0; k2 = int(round(v * 20)); x = MX0 + g * MW + MW // 2 - 14
        for j in range(20):
            yy = MY1 - 4 - j * ((MY1 - MY0) / 20); c = (ICE if j < 14 else RED) if j < k2 else (218, 226, 236)
            d.rectangle((x, yy - 7, x + 28, yy), fill=c)
        d.text((x + 14, MY0 - 14), f'{int(v * 99):02d}', font=fXS, fill=SUB, anchor='ma')
    rx0, ry0_ = ROUTE[0] + 30, ROUTE[1] + 46
    for j in range(len(SEC_N)):
        col = j % 2; row = j // 2; x = rx0 + col * 186; yy = ry0_ + row * 26; cur = j == si; done = j < si
        c = RED if cur else (INK if done else LINE)
        d.ellipse((x, yy + 3, x + 7, yy + 13), fill=c); d.ellipse((x + 9, yy, x + 16, yy + 10), fill=c)
        d.text((x + 24, yy - 1), SEC_N[j], font=(f(MONOB, 15) if cur else fXS), fill=(INK if cur or done else SUB))
    nxt = SEC_T[si + 1] if si + 1 < len(SEC_T) else DUR; pr = (t - SEC_T[si]) / max(0.1, nxt - SEC_T[si])
    d.rectangle((rx0, ROUTE[3] - 12, rx0 + int(300 * pr), ROUTE[3] - 9), fill=ICE)
    span = 6 * BAR; tl = t - span / 3
    def rx(tt): return RX0 + (tt - tl) / span * (RX1 - RX0)
    for bb in range(bar - 3, bar + 6):
        x = rx(OFF + bb * BAR)
        if RX0 <= x <= RX1: d.line((x, RY0, x, RY1), fill=GRID, width=1); d.text((x + 3, RY0 - 16), str(bb + 1), font=fXS, fill=SUB)
    sel = np.nonzero((NE > tl) & (NS < tl + span) & pitched & (NP >= PMIN) & (NP <= PMAX))[0]
    for i in sel:
        x0, x1 = max(RX0, rx(NS[i])), min(RX1, rx(NE[i]))
        if x1 - x0 < 2: x1 = x0 + 2
        on = NS[i] <= t <= NE[i]; yy = ry(NP[i])
        if NMEL[i]:
            c = (ICE if NYOU[i] else RED) if on else (ICE2 if NYOU[i] else RED2)
            d.rounded_rectangle((x0, yy - 4, x1, yy + 4), 3, fill=c)
            if on: d.ellipse((x0 - 5, yy - 5, x0 + 5, yy + 5), outline=c, width=2)
        else: d.rectangle((x0, yy - 1, x1, yy + 1), fill=(INK if on else LINE))
    px = rx(t); d.line((px, RY0 - 6, px, RY1), fill=INK, width=2); d.polygon([(px - 6, RY1 + 10), (px + 6, RY1 + 10), (px, RY1 + 2)], fill=INK)
    c0 = col_at(t); v = BARS[:, c0]
    sx0, sx1 = SPEC[0] + 30, SPEC[2] - 20; sm = (SPEC[1] + 40 + SPEC[3] - 30) // 2; sh = (SPEC[3] - SPEC[1] - 80) // 2; bw = (sx1 - sx0) / 48
    d.line((sx0, sm, sx1, sm), fill=LINE, width=1)
    for k in range(48):
        x = sx0 + k * bw; steps = int(v[k] * sh // 8)
        for j in range(steps):
            c = ICE if j < 9 else (ICE2 if j < 12 else RED)
            d.rectangle((x + 2, sm - 4 - j * 8 - 5, x + bw - 2, sm - 4 - j * 8), fill=c)
            d.rectangle((x + 2, sm + 4 + j * 8, x + bw - 2, sm + 4 + j * 8 + 5), fill=ICE3 if j < 9 else ICE2)
    for k, lab in ((0, '40'), (16, '250'), (32, '1.6k'), (44, '10k')): d.text((sx0 + k * bw, SPEC[3] - 24), lab, font=fXS, fill=SUB)
    panel = SKY.copy()
    for q in FL:
        if not STILLS:
            q['y'] += q['v'] * dt; q['x'] += math.sin(t * 0.9 + q['ph']) * 0.35
            if q['y'] > ph + 10: q['y'] = -30; q['x'] = rs.uniform(0, pw)
        else: q['y'] = (q['y'] + q['v'] * t) % (ph + 40) - 30
        r, sp = SPR[q['s'] if (int(t * 2 + q['ph']) % 2 or q['s'] % 3 == 2) else q['s'] - q['s'] % 3 + (q['s'] % 3 + 1) % 3]
        x, yy = int(q['x']), int(q['y']); hh_, ww_ = sp.shape
        a0, b0 = max(0, yy), max(0, x); a1, b1 = min(ph, yy + hh_), min(pw, x + ww_)
        if a1 <= a0 or b1 <= b0: continue
        al = sp[a0 - yy:a1 - yy, b0 - x:b1 - x, None] * (0.55 + 0.45 * min(1, r / 13))
        panel[a0:a1, b0:b1] = panel[a0:a1, b0:b1] * (1 - al) + np.array((236, 244, 255), np.float32) * al
    g_img, g_al = CACHE[src_frame(t)]; al = g_al[..., None].astype(np.float32) / 255
    reg = panel[oy:oy + dh, ox:ox + dw]; panel[oy:oy + dh, ox:ox + dw] = reg * (1 - al) + g_img.astype(np.float32) * al
    panel[::3] *= 0.975
    pim = Image.fromarray(np.clip(panel, 0, 255).astype(np.uint8)); pd = ImageDraw.Draw(pim)
    pd.text((18, 14), '12.24', font=f(MONOB, 56), fill=(236, 242, 252))
    pd.text((20, 80), f'23:{int(t // 60) + 40:02d}:{int(t % 60):02d}  SNOW', font=fS, fill=ICE3)
    pd.text((pw - 18, 18), SEC_N[si], font=f(MONOB, 22), fill=(236, 242, 252), anchor='ra')
    pd.text((pw - 18, 50), f'SEC {si + 1:02d}/{len(SEC_N)}', font=fXS, fill=ICE3, anchor='ra')
    pd.text((18, ph - 22), f'TEMP -2°C  ·  FOOTPRINTS {bar * 4 + int(bi) + 1:04d}', font=fXS, fill=(232, 232, 236))
    if int(t * 2) % 2: pd.ellipse((pw - 30, ph - 22, pw - 20, ph - 12), fill=RED)
    im.paste(pim, (GX0, GY0))
    for k9, ((x0p, y0p, x1p, y1p), tw) in enumerate(PANELS):
        on = (int(beat) + k9) % 2 == 0
        d.rectangle((x0p + 18 + tw + 78, y0p + 6, x0p + 18 + tw + 90, y0p + 18), fill=(ICE if on else GRID), outline=INK)
    rr = np.random.default_rng(int(beat * 2))
    d.text((W - M, 1858), ' '.join(f'{v_:02X}' for v_ in rr.integers(0, 256, 14)), font=fXS, fill=ICE, anchor='ra')
    d.text((W - M, 1878), ' '.join(f'{v_:02X}' for v_ in rr.integers(0, 256, 14)), font=fXS, fill=SUB, anchor='ra')
    d.text((M, 1878), f'> TRACE 2P  {n:06d}/{N:06d}  ' + ('_' if n % 16 < 8 else ' '), font=fXS, fill=INK)
    A = np.asarray(im).copy(); A[::3] = (A[::3].astype(np.uint16) * 244 // 255).astype(np.uint8)
    if STILLS: Image.fromarray(A).save(f'/tmp/mv/yk_{t:06.2f}.png'); continue
    enc.stdin.write(A.tobytes())
if enc:
    enc.stdin.close(); enc.wait(); os.replace(OUT + '.tmp.mp4', OUT); print('ok', OUT)
