#!/usr/bin/env python3
"""計器の画面（小節の時計・ピアノロール・波形・スコープ・スペクトル・ベクトル・スペクトログラム・リズムゲームの道・鍵）に、
女の子の映像の窓を入れた縦の動画（1080×1920・30fps）。2026-12-18 人間「いとつめの画像みたいに2つ目を上手く入れて。音源は先程の」「1分で」
  1つめ（人間がくれた見本の動画）の形をまねて、曲の音とデータ（作曲ソフトの JSON の音符）に合わせて一から描く。
  2つめ（女の子のグリッチの映像）は、別の曲の歌詞・文字が焼きこまれているので、文字のない上の部分（顔と上半身）だけを切り出して窓に入れる。
使い方: python3 dash_mv.py <曲.json> <音.mp3> <女の子の映像.mp4> <出力.mp4> [--start 0] [--dur 60] [--title 最初で最後] [--en "First and Last"] [--credit ARK_songs]
"""
import argparse, json, re, subprocess, math
import numpy as np, cv2, librosa
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("json"); ap.add_argument("mp3"); ap.add_argument("girl"); ap.add_argument("out")
ap.add_argument("--start", type=float, default=0.0); ap.add_argument("--dur", type=float, default=60.0)
ap.add_argument("--title", default="最初で最後"); ap.add_argument("--en", default="First and Last"); ap.add_argument("--credit", default="ARK_songs")
ap.add_argument("--sub", default="PIANO · 140 BPM · B♭ MINOR")
ap.add_argument("--lead", default="右手の旋律", help="この言葉を含むパートを LEAD として青く描く")
a = ap.parse_args()
W, H, FPS = 1080, 1920, 30
N = int(a.dur * FPS)
song = json.load(open(a.json)); BPM = song["bpm"]; SPB = 60 / BPM; BEATS = song.get("beats", 4)
NAMES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def midi(nm):
    m = re.match(r"([A-G])([#b]?)(-?\d+)", nm); n = NAMES[m[1]] + (1 if m[2] == "#" else -1 if m[2] == "b" else 0); return n + 12 * (int(m[3]) + 1)
NOTES = []                                                                                 # (start秒, 長さ秒, midi, 強さ, lead?)
for p in song["parts"]:
    lead = a.lead in p.get("role", ""); t = 0.0
    for tok in p.get("notes", "").split():
        mm = re.match(r"^([^:]+):([\d.]+)", tok)
        if not mm: continue
        L = float(mm[2]); nm = mm[1]
        if not nm.startswith("R"):
            v = re.search(r"%(\d+)", tok); NOTES.append((t * SPB, L * SPB, midi(nm), int(v[1]) if v else 80, lead))
        t += L
NOTES.sort()
T0 = a.start
# 音
y, sr = librosa.load(a.mp3, sr=22050, mono=False, offset=T0, duration=a.dur + 1)
if y.ndim == 1: y = np.stack([y, y])
mono = y.mean(0); hop = sr // FPS
S = np.abs(librosa.stft(mono, n_fft=2048, hop_length=hop)) ** 1.0
fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
NB = 24; edges = np.geomspace(50, 10000, NB + 1)
band = np.stack([S[(fr >= edges[i]) & (fr < edges[i + 1])].mean(0) for i in range(NB)], 1)
bdb = 20 * np.log10(band + 1e-6); bdb = np.clip((bdb - np.percentile(bdb, 20)) / (np.percentile(bdb, 99.5) - np.percentile(bdb, 20)), 0, 1)
rms = librosa.feature.rms(y=mono, frame_length=2048, hop_length=hop)[0]
ldb = 20 * np.log10(rms + 1e-6); lv = np.clip((ldb + 50) / 44, 0, 1)
lsm = np.convolve(lv, np.ones(12) / 12, mode="same")                                       # なめらかな音の大きさ（0.4秒）
env = np.array([np.abs(mono[k * hop:(k + 1) * hop]).max() if k * hop < len(mono) else 0 for k in range(N + 2)])
envn = env / (env.max() + 1e-9)
# 色・字
BG = (226, 229, 231); INK = (40, 44, 52); GRID = (196, 201, 206); LINE = (150, 156, 164)
BLUE = (34, 92, 214); TEAL = (24, 158, 168); LBLUE = (150, 175, 230); LTEAL = (140, 205, 210); PANEL = (236, 238, 240)
F = lambda p, s: ImageFont.truetype(p, s)
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; INTERB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
JP = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def jp(s): return ImageFont.truetype(JP, s, index=0)
# 場所
WIN = (40, 210, 600, 770); CLK = (840, 485, 200)                                            # 窓／時計（中心x, 中心y, 半径）
ROLL = (30, 820, 1050, 1230)
WAVE = (30, 1280, 500, 1410); SCOPE = (30, 1430, 170, 1620); SPEC = (190, 1430, 330, 1620); VEC = (350, 1430, 500, 1620)
CARD = (540, 1280, 760, 1620); SGRAM = (790, 1280, 1050, 1620)
HWY = (90, 1650, 990, 1800); KEYS = (60, 1815, 1020, 1900)
PC = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]
def box(d, r, fill=PANEL, ol=LINE, w=2, rad=4): d.rounded_rectangle(r, rad, fill=fill, outline=ol, width=w)
# 動かない下地
base = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(base)
d.text((40, 42), a.title, font=jp(50), fill=INK); d.text((42, 112), a.en.upper(), font=F(INTERB, 26), fill=BLUE)
d.text((42, 148), a.sub, font=F(MONO, 18), fill=(100, 106, 116))
d.text((W - 40, 52), a.credit, font=F(MONOB, 22), fill=INK, anchor="ra")
for k, (nm, c) in enumerate((("LEAD", BLUE), ("PIANO", TEAL))):
    d.rectangle((W - 220 + k * 110, 100, W - 202 + k * 110, 118), fill=c); d.text((W - 196 + k * 110, 98), nm, font=F(MONOB, 18), fill=INK)
box(d, WIN, fill=(20, 22, 26), ol=INK, w=3)
d.text((WIN[0], WIN[1] - 26), "WINDOW", font=F(MONOB, 18), fill=INK)
cx, cy, R = CLK
for q in range(60):
    ang = q / 60 * 2 * math.pi; r1 = R + (8 if q % 15 == 0 else 4)
    d.line((cx + R * math.sin(ang), cy - R * math.cos(ang), cx + r1 * math.sin(ang), cy - r1 * math.cos(ang)), fill=LINE, width=2)
d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=GRID, width=2)
for k, lab in enumerate(("1", "2", "3", "4")):
    ang = k / 4 * 2 * math.pi; d.text((cx + (R + 30) * math.sin(ang), cy - (R + 30) * math.cos(ang)), lab, font=F(MONOB, 22), fill=INK, anchor="mm")
box(d, ROLL, fill=(244, 245, 246))
box(d, WAVE); d.text((WAVE[0] + 14, WAVE[1] + 10), "WAVEFORM", font=F(MONO, 18), fill=INK); d.text((WAVE[0] + 140, WAVE[1] + 10), "LOUDNESS S", font=F(MONOB, 18), fill=BLUE)
for r_, nm in ((SCOPE, "SCOPE"), (SPEC, "SPECTRUM"), (VEC, "VECTOR")): box(d, r_); d.text((r_[0] + 10, r_[1] + 10), nm, font=F(MONO, 16), fill=INK)
box(d, CARD, fill=(244, 245, 246))
for k, c in enumerate((BLUE, (60, 60, 150), TEAL)): d.ellipse((CARD[0] + 16 + k * 22, CARD[1] + 16, CARD[0] + 30 + k * 22, CARD[1] + 30), fill=c)
d.line((CARD[2] - 80, CARD[1] + 23, CARD[2] - 18, CARD[1] + 23), fill=GRID, width=4)
d.rectangle(SGRAM, fill=(6, 10, 14))
box(d, (HWY[0] - 40, HWY[1] - 10, HWY[2] + 40, HWY[3] + 10), fill=(244, 245, 246))
BASE = np.array(base)
# ピアノロールの格子（1小節＝4拍、見える幅は4小節）
VIEW = 4 * BEATS; PX = (ROLL[2] - ROLL[0] - 20) / VIEW; LO, HI = 33, 98
def ry(m): return ROLL[3] - 14 - (m - LO) / (HI - LO) * (ROLL[3] - ROLL[1] - 28)
# 波形（全体の形を先に）
wav_w = WAVE[2] - WAVE[0] - 28; wav_seg = np.array_split(np.abs(mono[:int(a.dur * sr)]), wav_w); wav_pk = np.array([s.max() for s in wav_seg]); wav_pk /= wav_pk.max() + 1e-9
# 女の子の映像（文字のない上の部分だけ）
cap = cv2.VideoCapture(a.girl); GF = []
while True:
    ok, fr_ = cap.read()
    if not ok: break
    h0, w0 = fr_.shape[:2]; y0, y1 = int(h0 * 0.06), int(h0 * 0.395)                     # 上の見出しの文字と、まん中の歌詞の文字を外す
    crop = fr_[y0:y1]; ww, hh = WIN[2] - WIN[0] - 6, WIN[3] - WIN[1] - 6
    cw = int(crop.shape[0] * ww / hh); x0 = max(0, (w0 - cw) // 2); crop = crop[:, x0:x0 + cw]
    GF.append(cv2.cvtColor(cv2.resize(crop, (ww, hh), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB))
print("女の子の映像:", len(GF), "コマ")
sg = np.zeros((SGRAM[3] - SGRAM[1] - 40, SGRAM[2] - SGRAM[0] - 20, 3), np.uint8)
score = 0; combo = 0; last_hit = -9; hit_i = 0
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-ss", str(T0), "-t", str(a.dur), "-i", a.mp3, "-map", "0:v", "-map", "1:a",
                         "-vf", f"fade=t=in:d=0.5,fade=t=out:st={a.dur - 0.8}:d=0.8", "-af", f"afade=t=in:d=0.3,afade=t=out:st={a.dur - 1.5}:d=1.5",
                         "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.out],
                        stdin=subprocess.PIPE)
for f in range(N):
    t = T0 + f / FPS; beat = t / SPB; bar = int(beat // BEATS); bib = beat % BEATS
    im = Image.fromarray(BASE.copy()); d = ImageDraw.Draw(im, "RGBA")
    k = min(f, len(lv) - 1)
    # 窓（女の子）。強い音で少しだけ明るくなる
    g = GF[f % len(GF)].astype(np.float32) * (0.92 + 0.12 * lsm[k]); im.paste(Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)), (WIN[0] + 3, WIN[1] + 3))
    d.text((WIN[0] + 14, WIN[3] - 30), f"{int(t // 60):02d}:{t % 60:05.2f}  BAR {bar + 1:03d}", font=F(MONO, 18), fill=(235, 240, 245, 230))
    # 時計
    cx, cy, R = CLK; b0 = bar * BEATS * SPB; b1 = b0 + BEATS * SPB
    for (s_, L_, m_, v_, ld) in NOTES:
        if s_ > b1: break
        if s_ + L_ < b0: continue
        a0 = max(0, (s_ - b0) / (b1 - b0)) * 360 - 90; a1 = min(1, (s_ + L_ - b0) / (b1 - b0)) * 360 - 90
        if s_ > t: continue                                                                    # まだ鳴っていない音は描かない（鳴った所から輪がのびる）
        a1 = min(a1, (t - b0) / (b1 - b0) * 360 - 90)
        rr = (R - 22) if ld else (R - 60 - (m_ % 12) * 4)
        col = BLUE if ld else TEAL; on = s_ <= t <= s_ + L_
        d.arc((cx - rr, cy - rr, cx + rr, cy + rr), a0, max(a0 + 2, a1), fill=col + ((255,) if on else (120,)), width=14 if ld else 8)
    ang = bib / BEATS * 2 * math.pi
    d.line((cx, cy, cx + (R + 24) * math.sin(ang), cy - (R + 24) * math.cos(ang)), fill=INK, width=3)
    d.text((cx, cy - 26), "BAR", font=F(INTER, 20), fill=(90, 96, 106), anchor="mm"); d.text((cx, cy + 14), str(bar + 1), font=F(INTERB, 60), fill=INK, anchor="mm")
    # ピアノロール
    left_beat = beat - VIEW * 0.25; x0 = ROLL[0] + 10
    for bb in range(int(left_beat) - 1, int(left_beat + VIEW) + 2):
        x = x0 + (bb - left_beat) * PX
        if ROLL[0] + 4 < x < ROLL[2] - 4:
            d.line((x, ROLL[1] + 6, x, ROLL[3] - 6), fill=(GRID if bb % BEATS else LINE) + (255,), width=2 if bb % BEATS == 0 else 1)
            if bb % BEATS == 0: d.text((x + 6, ROLL[1] + 10), str(bb // BEATS + 1), font=F(MONO, 18), fill=INK)
    for m_ in range(LO, HI, 12):
        d.line((ROLL[0] + 4, ry(m_), ROLL[2] - 4, ry(m_)), fill=GRID, width=1); d.text((ROLL[0] + 12, ry(m_) - 20), f"C{m_ // 12 - 1}", font=F(MONO, 16), fill=(90, 96, 106))
    for (s_, L_, m_, v_, ld) in NOTES:
        sb = s_ / SPB
        if sb > left_beat + VIEW: break
        if sb + L_ / SPB < left_beat: continue
        xa = max(ROLL[0] + 6, x0 + (sb - left_beat) * PX); xb = min(ROLL[2] - 6, x0 + (sb + L_ / SPB - left_beat) * PX - 2)
        if xb <= xa or not (LO <= m_ <= HI): continue
        on = s_ <= t <= s_ + L_; c = BLUE if ld else TEAL
        d.rectangle((xa, ry(m_) - 4, xb, ry(m_) + 3), fill=c + ((255,) if on else (150 if s_ < t else 210,)))
    px = x0 + VIEW * 0.25 * PX; d.line((px, ROLL[1] - 10, px, ROLL[3] + 10), fill=INK, width=4)
    # 波形と音の大きさ
    wx0 = WAVE[0] + 14; wy = (WAVE[1] + WAVE[3]) // 2 + 14; pos = int(f / N * wav_w)
    for i, p in enumerate(wav_pk):
        hgt = p * 36; d.line((wx0 + i, wy - hgt, wx0 + i, wy + hgt), fill=(INK if i <= pos else (165, 170, 176)))
    pts = [(wx0 + i, wy + 30 - lsm[min(int(i / wav_w * N), len(lsm) - 1)] * 70) for i in range(0, pos, 3)]
    if len(pts) > 1: d.line(pts, fill=BLUE, width=3)
    d.line((wx0 + pos, WAVE[1] + 34, wx0 + pos, WAVE[3] - 6), fill=BLUE, width=2)
    # スコープ
    s0 = f * hop; seg = mono[s0:s0 + 900]
    if len(seg) > 10:
        sx = np.linspace(SCOPE[0] + 8, SCOPE[2] - 8, len(seg)); sy = (SCOPE[1] + SCOPE[3]) / 2 + 22 - seg / (np.abs(mono).max() + 1e-9) * 60
        d.line(list(zip(sx[::6], sy[::6])), fill=BLUE, width=3)
    # スペクトル
    bw = (SPEC[2] - SPEC[0] - 20) / 12
    for i in range(12):
        v_ = bdb[min(k, len(bdb) - 1), i * 2:(i + 1) * 2].mean(); x = SPEC[0] + 10 + i * bw
        d.rectangle((x, SPEC[3] - 10 - v_ * 130, x + bw - 2, SPEC[3] - 10), fill=INK)
        d.line((x, SPEC[3] - 14 - v_ * 140, x + bw - 2, SPEC[3] - 14 - v_ * 140), fill=BLUE, width=2)
    # ベクトル（左右の音の広がり）
    vc = ((VEC[0] + VEC[2]) / 2, (VEC[1] + VEC[3]) / 2 + 16); d.ellipse((vc[0] - 54, vc[1] - 54, vc[0] + 54, vc[1] + 54), outline=GRID, width=2)
    L_, R_ = y[0][s0:s0 + 600:3], y[1][s0:s0 + 600:3]; mx = np.abs(mono).max() + 1e-9
    for l_, r_ in zip(L_, R_):
        xx = vc[0] + (l_ - r_) / mx * 60; yy = vc[1] - (l_ + r_) / mx * 40; d.point((xx, yy), fill=BLUE + (200,))
    # 小さなカード（帯ごとの強さ）
    for i in range(16):
        v_ = bdb[min(k, len(bdb) - 1), min(23, i + 4)]; x = CARD[0] + 16 + i * 12
        d.rectangle((x, CARD[1] + 60, x + 8, CARD[1] + 60 + 150), fill=(215, 232, 234))
        d.rectangle((x, CARD[1] + 210 - v_ * 150, x + 8, CARD[1] + 210), fill=LTEAL if i % 3 else TEAL)
    lx = CARD[0] + 16 + (f % 90) / 90 * 190; d.line((lx, CARD[1] + 54, lx, CARD[3] - 16), fill=(40, 60, 120), width=3)
    for i, (s_, L_, m_, v_, ld) in enumerate([n for n in NOTES if t - 2 < n[0] <= t][-20:]):
        x = CARD[0] + 16 + ((m_ * 7) % 190); yy = CARD[1] + 232 + (i % 8) * 10
        d.rectangle((x, yy, x + 18, yy + 6), fill=(BLUE if ld else TEAL))
    # スペクトログラム（黒い窓・右から左へ流れる）
    col = (bdb[min(k, len(bdb) - 1)][::-1, None] * np.array([[40, 210, 200]])).astype(np.uint8)
    sg = np.roll(sg, -2, axis=1); colz = cv2.resize(col[None], (sg.shape[0], 1)).reshape(sg.shape[0], 3)
    sg[:, -2:] = colz[:, None, :]; im.paste(Image.fromarray(sg), (SGRAM[0] + 10, SGRAM[1] + 30))
    for q in range(5): d.text((SGRAM[0] + 8, SGRAM[1] + 6 + q * 64), f"{int(t // 60)}:{int(t % 60) - q * 2 if int(t % 60) >= q * 2 else 0:02d}", font=F(MONO, 14), fill=(60, 160, 160))
    # リズムゲームの道（2拍先から音が流れてきて、下の線で鳴る）
    top_y, bot_y = HWY[1] + 6, HWY[3] - 18; mid = (HWY[0] + HWY[2]) / 2; tw, bwid = 120, (HWY[2] - HWY[0])
    for q in range(13):
        u = q / 12; d.line((mid - tw / 2 + u * tw, top_y, HWY[0] + u * bwid, bot_y), fill=(LBLUE if q in (0, 12) else GRID), width=2 if q in (0, 12) else 1)
    d.line((HWY[0], bot_y, HWY[2], bot_y), fill=LINE, width=2)
    for q in range(12):
        xx = HWY[0] + (q + 0.5) / 12 * bwid; d.ellipse((xx - 11, bot_y - 11, xx + 11, bot_y + 11), outline=LINE, width=2)
    LOOK = 2 * SPB
    for (s_, L_, m_, v_, ld) in NOTES:
        if s_ > t + LOOK: break
        if s_ < t - 0.15: continue
        u = 1 - (s_ - t) / LOOK; u = max(0, min(1, u)); lane = m_ % 12; w_ = 0.35 + 0.65 * u
        xx = mid + ((lane + 0.5) / 12 - 0.5) * (tw + (bwid - tw) * u); yy = top_y + (bot_y - top_y) * u
        c = BLUE if ld else TEAL; d.rounded_rectangle((xx - 14 * w_, yy - 5 * w_, xx + 14 * w_, yy + 5 * w_), 3, fill=c + (int(140 + 115 * u),))
    while hit_i < len(NOTES) and NOTES[hit_i][0] <= t:
        s_, L_, m_, v_, ld = NOTES[hit_i]; combo = combo + 1 if s_ - last_hit < 2.0 else 1; last_hit = s_; score += int(v_ * 10 * (1 + combo / 100)); hit_i += 1
        xx = HWY[0] + (m_ % 12 + 0.5) / 12 * bwid
    for (s_, L_, m_, v_, ld) in NOTES[max(0, hit_i - 30):hit_i]:
        if t - s_ < 0.25:
            xx = HWY[0] + (m_ % 12 + 0.5) / 12 * bwid; e = 1 - (t - s_) / 0.25
            d.ellipse((xx - 12 - 10 * e, bot_y - 12 - 10 * e, xx + 12 + 10 * e, bot_y + 12 + 10 * e), fill=(BLUE if ld else TEAL) + (int(90 * e),))
    d.text((HWY[0] - 24, HWY[1] - 2), f"SCORE {score:07d}", font=F(MONOB, 22), fill=INK)
    d.text((HWY[2] + 24, HWY[1] - 2), f"{combo} COMBO", font=F(MONOB, 20), fill=BLUE, anchor="ra")
    d.text((HWY[2] + 24, HWY[3] - 8), f"{BPM} BPM", font=F(MONO, 16), fill=(90, 96, 106), anchor="ra"); d.text((HWY[0] - 24, HWY[3] - 8), "TRACK", font=F(MONO, 16), fill=(90, 96, 106))
    # 鍵（いま鳴っている音の名前が光る）
    onpc = {}
    for (s_, L_, m_, v_, ld) in NOTES[max(0, hit_i - 60):hit_i]:
        if s_ <= t <= s_ + L_: onpc[m_ % 12] = BLUE if (ld or onpc.get(m_ % 12) == BLUE) else TEAL
    kw = (KEYS[2] - KEYS[0]) / 12
    for q in range(12):
        x = KEYS[0] + q * kw; c = onpc.get(q)
        d.rounded_rectangle((x + 3, KEYS[1], x + kw - 3, KEYS[3]), 6, fill=(c if c else (246, 247, 248)), outline=LINE, width=2)
        d.text((x + kw / 2, (KEYS[1] + KEYS[3]) / 2), PC[q], font=F("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24), fill=((255, 255, 255) if c else INK), anchor="mm")
    proc.stdin.write(np.asarray(im).tobytes())
    if f % 300 == 0: print(f"{f}/{N}", flush=True)
proc.stdin.close(); proc.wait(); print("ok", a.out)
