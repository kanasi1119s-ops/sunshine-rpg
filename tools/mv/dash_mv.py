#!/usr/bin/env python3
"""計器の画面（DAW・計測器のような縦の動画 1080×1920・30fps）に、女の子の映像の窓を入れる。
2026-12-18 人間「いとつめの画像みたいに2つ目を上手く入れて。音源は先程の」「1分で」→「もうちょい構造をリアルにして。ギミックを細かく」
  v2: 本物の音楽ソフト・計測器に近い作りにして、動く仕掛けを細かくした。
    ・上の帯: 録音ランプ・再生マーク・小節｜拍｜細かい位置の時計・テンポ・拍子・調・サンプルレート・CPU の数字
    ・いまの和音の名前と、次の和音
    ・窓: 録画の赤丸・四すみのかぎ・走査線・コマ番号・タイムコード
    ・小節の時計: 1小節を16に分けたランプ、声部ごとの輪（旋律・分散・和音・左手）、音の頭で光る点
    ・ピアノロール: 左に鍵盤（鳴っている鍵が光る）、16分の細い線、音の強さの欄、ペダルの欄、くり返しの範囲、再生位置の三角
    ・波形: 全体の形と、再生位置のまわりの拡大。音の大きさの数字（M・S・I）、ピークのメーター（ピークを少し保つ）
    ・スコープ（格子つき・残像）、スペクトル（周波数の目盛り・ピークの帽子）、ベクトル（左右の相関メーター）
    ・ミキサー: 旋律・分散・和音・左手の4本のフェーダーとメーター、パンのつまみ、ミュート・ソロのボタン
    ・スペクトログラム: 周波数と時間の目盛り
    ・リズムゲームの道: 長い音は尾をひく、判定（PERFECT / GREAT）、正確さ%
    ・88鍵: 鳴っている鍵が光る（旋律は青・ほかは青緑）
  v3（2026-12-18 人間がインサイトを見せて「作り直してみて。」）: 平均再生時間 12 秒・スキップ率 66% だったので、入口を直した。
    ・Instagram の表示（上の名前と音源の文字・下のアイコンと説明文）にかぶる上の約13%と下の約10%には、大事なものを置かない（曲名・窓・時計は真ん中へ）
    ・最初の 1.8 秒に、大きな一言（--hook「日本語|日本語の2行め」 --hook-en 英語）を出してから計器の画面へ
    ・--start auto で、曲のいちばん盛り上がる 30 秒（4小節の頭から）を自動で選ぶ
    ・女の子の映像はコマを全部ためずに、読みながら使う（メモリを使いすぎない）
  v4（2026-12-18 人間「全体内側に縮小して。開くとはみ出て文字とか切れちゃう」）: 画面全体を --scale（0.86）に縮めて、まわりに余白を入れる。--title "" なら曲名は英語だけ
  v5（2026-12-27）: はじめの暗転をやめた（1コマめが真っ黒だと、Instagram の一覧の絵が黒くなる）。--sharp で音の名前を ♯ にできる。--girl-skip で、女の子の映像のはじめの何コマかをとばせる
使い方: python3 dash_mv.py <曲.json> <音.mp3> <女の子の映像.mp4> <出力.mp4> [--start 0|auto] [--dur 30] [--title …] [--en …] [--credit ARK_songs] [--key "B♭ MINOR"]
"""
import argparse, json, re, subprocess, math
import numpy as np, cv2, librosa
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("json"); ap.add_argument("mp3"); ap.add_argument("girl"); ap.add_argument("out")
ap.add_argument("--start", default="0"); ap.add_argument("--dur", type=float, default=30.0)
ap.add_argument("--scale", type=float, default=0.86); ap.add_argument("--hook", default=""); ap.add_argument("--hook-en", default=""); ap.add_argument("--hook-dur", type=float, default=1.8)
ap.add_argument("--title", default="最初で最後"); ap.add_argument("--en", default="First and Last"); ap.add_argument("--credit", default="ARK_songs")
ap.add_argument("--key", default="B♭ MINOR"); ap.add_argument("--inst", default="PIANO"); ap.add_argument("--legend", default="PIANO")          # 凡例の2つめ（ピアノ以外の曲は SYNTH など）
ap.add_argument("--girl-skip", type=int, default=0)                                              # 女の子の映像の、はじめのコマを何コマとばすか（1コマめから顔が見えるように）
ap.add_argument("--sharp", action="store_true")                                                # 音の名前を ♯ で書く（ホ長調・嬰ハ短調など、♯の調の曲）
a = ap.parse_args()
W, H, FPS = 1080, 1920, 30
N = int(a.dur * FPS)
song = json.load(open(a.json)); BPM = song["bpm"]; SPB = 60 / BPM; BEATS = song.get("beats", 4)
CHORDS = song["chords"].split(); BPC = song.get("barsPerChord", 1)
NAMES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def midi(nm):
    m = re.match(r"([A-G])([#b]?)(-?\d+)", nm); n = NAMES[m[1]] + (1 if m[2] == "#" else -1 if m[2] == "b" else 0); return n + 12 * (int(m[3]) + 1)
def group(role):
    if "旋律" in role: return 0
    if "分散" in role: return 1
    if "和音" in role: return 2
    return 3
NOTES = []                                                                                 # (start秒, 長さ秒, midi, 強さ, 声部)
for p in song["parts"]:
    g = group(p.get("role", "")); t = 0.0
    for tok in p.get("notes", "").split():
        mm = re.match(r"^([^:]+):([\d.]+)", tok)
        if not mm: continue
        L = float(mm[2]); nm = mm[1]
        if not nm.startswith("R"):
            v = re.search(r"%(\d+)", tok); NOTES.append((t * SPB, L * SPB, midi(nm), int(v[1]) if v else 80, g))
        t += L
NOTES.sort(); NS = np.array([n[0] for n in NOTES])
if a.start == "auto":                                                                    # いちばん盛り上がる所: 4小節の頭から a.dur 秒の大きさの平均がいちばん大きい所
    ya, sra = librosa.load(a.mp3, sr=8000, mono=True); ra = librosa.feature.rms(y=ya, frame_length=2048, hop_length=400)[0]; fps_a = sra / 400; tot = len(ya) / sra
    best = (-1, 0.0)
    for b4 in range(0, 400, 4):
        st = b4 * BEATS * SPB
        if st + a.dur > tot - 2: break
        v = float(np.mean(ra[int(st * fps_a):int((st + a.dur) * fps_a)]))
        if v > best[0]: best = (v, st)
    T0 = best[1]; print(f"いちばん盛り上がる所: {T0:.2f} 秒から（{int(T0 / SPB / BEATS) + 1} 小節め）"); del ya, ra
else: T0 = float(a.start)
y, sr = librosa.load(a.mp3, sr=22050, mono=False, offset=T0, duration=a.dur + 1)
if y.ndim == 1: y = np.stack([y, y])
mono = y.mean(0); hop = sr // FPS; MX = np.abs(mono).max() + 1e-9
S = np.abs(librosa.stft(mono, n_fft=2048, hop_length=hop)); fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
NB = 48; edges = np.geomspace(40, 10500, NB + 1)
band = np.stack([S[(fr >= edges[i]) & (fr < edges[i + 1])].mean(0) if ((fr >= edges[i]) & (fr < edges[i + 1])).any() else S[np.argmin(np.abs(fr - edges[i]))] for i in range(NB)], 1)
bdb = 20 * np.log10(band + 1e-6); bdb = np.nan_to_num(np.clip((bdb - np.percentile(bdb, 15)) / (np.percentile(bdb, 99.5) - np.percentile(bdb, 15)), 0, 1))
rms = librosa.feature.rms(y=mono, frame_length=2048, hop_length=hop)[0]; ldb = 20 * np.log10(rms + 1e-6)
mom = np.convolve(ldb, np.ones(12) / 12, mode="same"); sht = np.convolve(ldb, np.ones(90) / 90, mode="same")
lsm = np.clip((mom + 50) / 44, 0, 1)
pk = np.array([np.abs(mono[k * hop:(k + 1) * hop]).max() if k * hop < len(mono) else 0 for k in range(N + 2)]); pkdb = 20 * np.log10(pk / MX + 1e-6)
BG = (224, 227, 230); INK = (36, 40, 48); GRID = (198, 203, 208); LINE = (150, 156, 164); SUB = (104, 110, 120)
BLUE = (34, 92, 214); TEAL = (24, 158, 168); LBLUE = (150, 175, 230); PANEL = (238, 240, 242); RED = (226, 64, 74)
GC = [BLUE, TEAL, (60, 120, 190), (20, 120, 128)]
FC = {}
def F(p, s):
    if (p, s) not in FC: FC[(p, s)] = ImageFont.truetype(p, s, index=0) if p.endswith(".ttc") else ImageFont.truetype(p, s)
    return FC[(p, s)]
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; INTERB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
JP = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
PC = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]
if a.sharp: PC = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"]
def label(d, r, s, col=INK):
    d.rectangle((r[0], r[1], r[0] + 10 + len(s) * 9, r[1] + 20), fill=col); d.text((r[0] + 5, r[1] + 2), s, font=F(MONOB, 14), fill=(255, 255, 255))
def box(d, r, s=None, fill=PANEL, ol=LINE, w=2):
    d.rounded_rectangle(r, 5, fill=fill, outline=ol, width=w)
    if s: label(d, (r[0] + 8, r[1] + 8), s)
TOP = (0, 0, W, 54)
WIN = (36, 430, 596, 930); CLK = (838, 682, 172)
ROLL = (28, 950, 1052, 1330); KB = 46; VEL = 44; PED = 14
WAVE = (28, 1345, 520, 1497)
SCOPE = (28, 1505, 182, 1681); SPEC = (194, 1505, 360, 1681); VEC = (372, 1505, 520, 1681)
MIXR = (534, 1345, 790, 1681); SGRAM = (802, 1345, 1052, 1681)
HWY = (100, 1712, 980, 1820); PIANO = (28, 1834, 1052, 1914)
base = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(base)
d.rectangle(TOP, fill=(30, 34, 42))
if a.title: d.text((36, 262), a.title, font=F(JP, 62), fill=INK); d.text((38, 348), a.en.upper(), font=F(INTERB, 28), fill=BLUE)
else: d.text((36, 276), a.en, font=F(INTERB, 58 if len(a.en) <= 20 else 46), fill=INK)                              # 2026-12-18 人間「和名外して英名にしようか」: 曲名は英語だけ
d.text((38, 386), f"{a.inst} · {BPM} BPM · {a.key}", font=F(SANSB, 16), fill=SUB)
for k, (nm, c) in enumerate((("LEAD", BLUE), (a.legend, TEAL))):
    d.rectangle((W - 220 + k * 106, 392, W - 204 + k * 106, 408), fill=c); d.text((W - 198 + k * 106, 390), nm, font=F(MONOB, 17), fill=INK)
d.text((W - 36, 266), "CHORD", font=F(MONO, 15), fill=SUB, anchor="ra")
d.rounded_rectangle(WIN, 4, fill=(16, 18, 22), outline=INK, width=3); label(d, (WIN[0], WIN[1] - 26), "WINDOW / CAM 01")
cx, cy, R = CLK
d.ellipse((cx - R - 30, cy - R - 30, cx + R + 30, cy + R + 30), fill=(232, 235, 238), outline=GRID, width=1)
for q in range(64):
    ang = q / 64 * 2 * math.pi; r1 = R + (14 if q % 16 == 0 else 8 if q % 4 == 0 else 4)
    d.line((cx + R * math.sin(ang), cy - R * math.cos(ang), cx + r1 * math.sin(ang), cy - r1 * math.cos(ang)), fill=(INK if q % 16 == 0 else LINE), width=2)
for rr in (R - 22, R - 50, R - 74, R - 98): d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(214, 218, 223), width=1)
for k, lab in enumerate(("1", "2", "3", "4")):
    ang = k / 4 * 2 * math.pi; d.text((cx + (R + 34) * math.sin(ang), cy - (R + 34) * math.cos(ang)), lab, font=F(MONOB, 22), fill=INK, anchor="mm")
for k, nm in enumerate(("MEL", "ARP", "CHD", "LH")): d.text((cx - R - 26, cy + R - 6 - (3 - k) * 18), nm, font=F(MONO, 12), fill=GC[k])
box(d, ROLL, fill=(246, 247, 248))
box(d, WAVE, "WAVEFORM · LOUDNESS")
for r_, nm in ((SCOPE, "SCOPE"), (SPEC, "SPECTRUM"), (VEC, "VECTOR")): box(d, r_, nm)
box(d, MIXR, "MIXER")
d.rounded_rectangle(SGRAM, 5, fill=(8, 12, 16), outline=INK, width=2); label(d, (SGRAM[0] + 8, SGRAM[1] + 8), "SPECTROGRAM", col=(24, 110, 116))
box(d, (HWY[0] - 72, HWY[1] - 12, HWY[2] + 72, HWY[3] + 10), fill=(244, 245, 246))
d.rounded_rectangle(PIANO, 5, fill=(30, 34, 42))
for fq, lab in ((100, "100"), (1000, "1k"), (10000, "10k")):
    x = SPEC[0] + 10 + (math.log(fq / 40) / math.log(10500 / 40)) * (SPEC[2] - SPEC[0] - 20); d.line((x, SPEC[1] + 34, x, SPEC[3] - 22), fill=GRID); d.text((x, SPEC[3] - 18), lab, font=F(MONO, 11), fill=SUB, anchor="ma")
for q in range(1, 4): yy = SCOPE[1] + 34 + q * (SCOPE[3] - SCOPE[1] - 44) / 4; d.line((SCOPE[0] + 6, yy, SCOPE[2] - 6, yy), fill=GRID)
for q in range(1, 6): xx = SCOPE[0] + 6 + q * (SCOPE[2] - SCOPE[0] - 12) / 6; d.line((xx, SCOPE[1] + 34, xx, SCOPE[3] - 10), fill=GRID)
vc = ((VEC[0] + VEC[2]) / 2, (VEC[1] + VEC[3]) / 2 + 6)
d.ellipse((vc[0] - 56, vc[1] - 56, vc[0] + 56, vc[1] + 56), outline=GRID, width=1); d.line((vc[0] - 56, vc[1], vc[0] + 56, vc[1]), fill=GRID); d.line((vc[0], vc[1] - 56, vc[0], vc[1] + 56), fill=GRID)
for s_, (ox, oy) in (("L", (-44, -44)), ("R", (40, -44)), ("M", (-4, -70))): d.text((vc[0] + ox, vc[1] + oy), s_, font=F(MONO, 11), fill=SUB)
d.text((VEC[0] + 10, VEC[3] - 18), "-1", font=F(MONO, 11), fill=SUB); d.text((VEC[2] - 18, VEC[3] - 18), "+1", font=F(MONO, 11), fill=SUB)
SG_H = SGRAM[3] - SGRAM[1] - 62; SG_W = SGRAM[2] - SGRAM[0] - 52
for fq, lab in ((100, "100"), (1000, "1k"), (5000, "5k")):
    yy = SGRAM[1] + 36 + SG_H - (math.log(fq / 40) / math.log(10500 / 40)) * SG_H; d.text((SGRAM[2] - 8, yy - 6), lab, font=F(MONO, 11), fill=(70, 150, 150), anchor="ra")
WHITE = [m for m in range(21, 109) if m % 12 not in (1, 3, 6, 8, 10)]; KW = (PIANO[2] - PIANO[0] - 12) / len(WHITE)
KX = {}
for i, m in enumerate(WHITE): KX[m] = (PIANO[0] + 6 + i * KW, KW)
for m in range(21, 109):
    if m % 12 in (1, 3, 6, 8, 10): x = KX[m - 1][0] + KW * 0.68; KX[m] = (x, KW * 0.64)
BASE = np.array(base)
RX0, RX1 = ROLL[0] + KB + 6, ROLL[2] - 8; RY0, RY1 = ROLL[1] + 30, ROLL[3] - VEL - PED - 14
VIEW = 4 * BEATS; PX = (RX1 - RX0) / VIEW; LO, HI = 33, 98
def ry(m): return RY1 - (m - LO + 0.5) / (HI - LO + 1) * (RY1 - RY0)
wav_w = WAVE[2] - WAVE[0] - 120; wav_seg = np.array_split(np.abs(mono[:int(a.dur * sr)]), wav_w); wav_pk = np.array([s.max() for s in wav_seg]) / MX
WW, WH = WIN[2] - WIN[0] - 6, WIN[3] - WIN[1] - 6
scan = np.ones((WH, WW, 1), np.float32); scan[::3] = 0.9
class Girl:
    """女の子の映像を1コマずつ読む（終わったら頭にもどる）。黒いコマ（元の映像の暗転）はとばす"""
    def __init__(self, path): self.path = path; self.cap = cv2.VideoCapture(path); self.n = 0; [self.cap.read() for _ in range(a.girl_skip)]
    def next(self):
        for _ in range(4000):
            ok, fr_ = self.cap.read()
            if not ok: self.cap.release(); self.cap = cv2.VideoCapture(self.path); continue
            h0, w0 = fr_.shape[:2]; y0, y1 = int(h0 * 0.06), int(h0 * 0.395)          # 上の見出しの文字と、まん中の歌詞の文字を外す
            crop = fr_[y0:y1]; cw = int(crop.shape[0] * WW / WH); x0 = max(0, (w0 - cw) // 2); crop = crop[:, x0:x0 + cw]
            g = cv2.cvtColor(cv2.resize(crop, (WW, WH), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
            if g.mean() <= 28: continue
            self.n += 1; return (g.astype(np.float32) * scan).astype(np.uint8)
        raise SystemExit("女の子の映像が読めません")
GIRL = Girl(a.girl)
sg = np.zeros((SG_H, SG_W, 3), np.uint8); trail = []
score = 0; combo = 0; last_hit = -9; hit_i = 0; judged = []; perfect = 0; total = 0; pkhold = -60; pkt = 0; specpk = np.zeros(24)
hit_i = int(np.searchsorted(NS, T0))                                                     # 点数とコンボは、切り出しの頭から数える
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-ss", str(T0), "-t", str(a.dur), "-i", a.mp3, "-map", "0:v", "-map", "1:a",
                         "-vf", f"scale={int(W * a.scale) // 2 * 2}:{int(H * a.scale) // 2 * 2}:flags=lanczos,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=0x{BG[0]:02x}{BG[1]:02x}{BG[2]:02x},fade=t=out:st={a.dur - 0.8}:d=0.8", "-af", f"afade=t=in:d=0.04,afade=t=out:st={a.dur - 1.5}:d=1.5",
                         "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.out],
                        stdin=subprocess.PIPE)
rng = np.random.default_rng(7)
for f in range(N):
    t = T0 + f / FPS; beat = t / SPB; bar = int(beat // BEATS); bib = beat % BEATS; k = min(f, len(lsm) - 1)
    i0 = max(0, np.searchsorted(NS, t - 4) - 1); i1 = np.searchsorted(NS, t + 6 * SPB * BEATS)
    NW = NOTES[i0:i1]; ON = [n for n in NW if n[0] <= t <= n[0] + n[1]]
    im = Image.fromarray(BASE.copy()); d = ImageDraw.Draw(im, "RGBA")
    # 上の帯
    d.ellipse((22, 18, 40, 36), fill=RED if f % 30 < 20 else (120, 40, 46)); d.text((48, 16), "REC", font=F(MONOB, 16), fill=(240, 240, 240))
    d.polygon([(104, 16), (104, 38), (122, 27)], fill=(90, 210, 140))
    d.text((140, 14), f"{bar + 1:03d} | {int(bib) + 1} | {int((bib % 1) * 960):03d}", font=F(MONOB, 22), fill=(240, 244, 248))
    d.text((390, 18), f"{int(t // 60):02d}:{t % 60:06.3f}", font=F(MONO, 18), fill=(170, 180, 190))
    d.text((560, 18), f"♩={BPM}  {BEATS}/4  {a.key}  44.1kHz/24bit", font=F(SANSB, 15), fill=(170, 180, 190))
    d.text((W - 24, 18), f"CPU {11 + int(9 * lsm[k]) + int(rng.integers(0, 3)):02d}%", font=F(MONO, 16), fill=(120, 200, 150), anchor="ra")
    ow = np.interp(np.linspace(0, len(wav_pk) - 1, 252), np.arange(len(wav_pk)), wav_pk); op = int(f / N * 252)   # 上の帯の下: 切り出した全体の波形（Instagram の文字がのる所なので、飾りだけ）
    for q_, v_ in enumerate(ow): d.rectangle((36 + q_ * 4, 165 - v_ * 60, 38 + q_ * 4, 165 + v_ * 60), fill=(INK if q_ <= op else (196, 200, 206)))
    d.text((36, 70), "CLIP OVERVIEW", font=F(MONOB, 13), fill=SUB); d.text((W - 36, 70), f"{T0:06.2f}s → {T0 + a.dur:06.2f}s", font=F(MONO, 13), fill=SUB, anchor="ra")
    ci = (bar // BPC) % len(CHORDS); ch = CHORDS[ci]; nch = CHORDS[(ci + 1) % len(CHORDS)]
    d.text((W - 36, 284), ch.replace("b", "♭").replace("#", "♯"), font=F(SANSB, 40), fill=INK, anchor="ra")
    d.text((W - 36, 334), f"NEXT  {nch.replace('b', '♭').replace('#', '♯')}", font=F(SANSB, 14), fill=SUB, anchor="ra")
    d.text((WIN[2], WIN[1] - 24), a.credit, font=F(MONOB, 17), fill=INK, anchor="ra")
    # 窓
    g = GIRL.next(); im.paste(Image.fromarray(np.clip(g.astype(np.float32) * (0.93 + 0.1 * lsm[k]), 0, 255).astype(np.uint8)), (WIN[0] + 3, WIN[1] + 3))
    d.rectangle((WIN[0] + 3, WIN[1] + 3, WIN[2] - 3, WIN[1] + 54), fill=(10, 12, 16, 120)); d.rectangle((WIN[0] + 3, WIN[3] - 56, WIN[2] - 3, WIN[3] - 3), fill=(10, 12, 16, 120))
    for (x, y_, sx, sy) in ((WIN[0] + 14, WIN[1] + 14, 1, 1), (WIN[2] - 14, WIN[1] + 14, -1, 1), (WIN[0] + 14, WIN[3] - 14, 1, -1), (WIN[2] - 14, WIN[3] - 14, -1, -1)):
        d.line((x, y_, x + 30 * sx, y_), fill=(240, 240, 240, 220), width=3); d.line((x, y_, x, y_ + 30 * sy), fill=(240, 240, 240, 220), width=3)
    d.ellipse((WIN[0] + 26, WIN[1] + 28, WIN[0] + 40, WIN[1] + 42), fill=RED + (230 if f % 30 < 18 else 60,)); d.text((WIN[0] + 48, WIN[1] + 26), "LIVE", font=F(MONOB, 16), fill=(245, 245, 245, 230))
    d.text((WIN[2] - 26, WIN[1] + 26), f"F{GIRL.n:04d}", font=F(MONO, 15), fill=(235, 235, 235, 210), anchor="ra")
    d.text((WIN[0] + 26, WIN[3] - 46), f"TC {int(t // 60):02d}:{int(t % 60):02d}:{f % FPS:02d}  ISO 800  1/60", font=F(MONO, 15), fill=(235, 240, 245, 220))
    lvw = int((WIN[2] - WIN[0] - 60) * lsm[k]); d.rectangle((WIN[0] + 26, WIN[3] - 24, WIN[0] + 26 + lvw, WIN[3] - 20), fill=(240, 240, 240, 200))
    # 小節の時計
    cx, cy, R = CLK; b0 = bar * BEATS * SPB; b1 = b0 + BEATS * SPB
    step = int(bib * 4)
    for q in range(16):
        ang = q / 16 * 2 * math.pi; rx, ry_ = cx + (R - 8) * math.sin(ang), cy - (R - 8) * math.cos(ang)
        hit = any(b0 + q * SPB / 4 <= n[0] < b0 + (q + 1) * SPB / 4 for n in NW)
        col = (BLUE if q == step else (LBLUE if hit and q < step else (210, 214, 220)))
        d.ellipse((rx - 5, ry_ - 5, rx + 5, ry_ + 5), fill=col)
    for (s_, L_, m_, v_, gp) in NW:
        if s_ > t or s_ + L_ < b0 or s_ > b1: continue
        a0 = max(0, (s_ - b0) / (b1 - b0)) * 360 - 90; a1 = min((s_ + L_ - b0) / (b1 - b0), (t - b0) / (b1 - b0)) * 360 - 90
        rr = (R - 22, R - 50, R - 74, R - 98)[gp]; on = s_ <= t <= s_ + L_
        d.arc((cx - rr, cy - rr, cx + rr, cy + rr), a0, max(a0 + 2, a1), fill=GC[gp] + ((255,) if on else (110,)), width=(12, 8, 8, 10)[gp])
        if t - s_ < 0.15:
            aa = math.radians(a0 + 90); d.ellipse((cx + rr * math.sin(aa) - 7, cy - rr * math.cos(aa) - 7, cx + rr * math.sin(aa) + 7, cy - rr * math.cos(aa) + 7), fill=(255, 255, 255, 230), outline=GC[gp], width=2)
    ang = bib / BEATS * 2 * math.pi
    d.line((cx, cy, cx + (R + 26) * math.sin(ang), cy - (R + 26) * math.cos(ang)), fill=INK, width=3); d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=INK)
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=(232, 235, 238, 235))
    d.text((cx, cy - 30), "BAR", font=F(INTER, 18), fill=SUB, anchor="mm"); d.text((cx, cy + 8), str(bar + 1), font=F(INTERB, 58), fill=INK, anchor="mm")
    d.text((cx, cy + 50), f"BEAT {int(bib) + 1}", font=F(MONO, 14), fill=SUB, anchor="mm")
    # ピアノロール
    left = beat - VIEW * 0.25
    d.rectangle((RX0, RY0, RX1, RY1), fill=(250, 251, 252))
    for m_ in range(LO, HI + 1):
        if m_ % 12 in (1, 3, 6, 8, 10): d.rectangle((RX0, ry(m_) - 3, RX1, ry(m_) + 3), fill=(240, 242, 244))
    lb = int(left // 4) * 4 + 4; d.rectangle((max(RX0, RX0 + (lb - left) * PX), ROLL[1] + 8, min(RX1, RX0 + (lb + 8 - left) * PX), ROLL[1] + 20), fill=(LBLUE + (90,)))
    for q in range(int(left * 4) - 1, int((left + VIEW) * 4) + 2):
        bb = q / 4; x = RX0 + (bb - left) * PX
        if not (RX0 <= x <= RX1): continue
        w_ = 2 if q % (BEATS * 4) == 0 else 1; c = LINE if q % (BEATS * 4) == 0 else (GRID if q % 4 == 0 else (230, 233, 236))
        d.line((x, RY0, x, ROLL[3] - 8), fill=c, width=w_)
        if q % (BEATS * 4) == 0: d.text((x + 5, ROLL[1] + 6), str(q // (BEATS * 4) + 1), font=F(MONOB, 16), fill=INK)
    for m_ in range(36, HI, 12): d.text((RX0 + 4, ry(m_) - 8), f"C{m_ // 12 - 1}", font=F(MONO, 12), fill=SUB)
    VY0 = RY1 + 8; VY1 = VY0 + VEL; d.line((RX0, VY0, RX1, VY0), fill=GRID); d.text((ROLL[0] + 6, VY0 + 4), "VEL", font=F(MONO, 11), fill=SUB)
    PY0 = VY1 + 6; d.line((RX0, PY0, RX1, PY0), fill=GRID); d.text((ROLL[0] + 6, PY0 + 2), "PED", font=F(MONO, 11), fill=SUB)
    for (s_, L_, m_, v_, gp) in NW:
        sb = s_ / SPB
        if sb > left + VIEW or sb + L_ / SPB < left or not (LO <= m_ <= HI): continue
        xa = max(RX0, RX0 + (sb - left) * PX); xb = min(RX1, RX0 + (sb + L_ / SPB - left) * PX - 2)
        if xb <= xa: continue
        on = s_ <= t <= s_ + L_; c = GC[gp]; al = 255 if on else (140 if s_ < t else 215)
        d.rectangle((xa, ry(m_) - 4, xb, ry(m_) + 3), fill=c + (al,), outline=(20, 30, 60, 120) if gp == 0 else None)
        if gp == 0 and xb - xa > 40: d.text((xa + 3, ry(m_) - 17), PC[m_ % 12] + str(m_ // 12 - 1), font=F(SANSB, 11), fill=BLUE)
        vx = RX0 + (sb - left) * PX
        if RX0 <= vx <= RX1:
            vh = v_ / 127 * (VEL - 8); d.line((vx, VY1, vx, VY1 - vh), fill=c + (200,), width=2); d.ellipse((vx - 2, VY1 - vh - 2, vx + 2, VY1 - vh + 2), fill=c)
    for q in range(int(left // BEATS), int((left + VIEW) // BEATS) + 1):                    # ペダル: 小節ごとに踏みかえ
        xa = RX0 + (q * BEATS - left) * PX + 3; xb = RX0 + ((q + 1) * BEATS - left) * PX - 4
        if xb > RX0 and xa < RX1: d.rectangle((max(RX0, xa), PY0 + 4, min(RX1, xb), PY0 + PED - 2), fill=(120, 130, 150, 150))
    onm = {}
    for n in ON: onm[n[2]] = GC[n[4]] if (n[4] == 0 or n[2] not in onm) else onm[n[2]]
    for m_ in range(LO, HI + 1):                                                            # 左の鍵盤
        blk = m_ % 12 in (1, 3, 6, 8, 10)
        col = onm.get(m_, (40, 44, 52) if blk else (252, 252, 252))
        d.rectangle((ROLL[0] + 6, ry(m_) - 3, ROLL[0] + (KB - 16 if blk else KB), ry(m_) + 3), fill=col, outline=(180, 186, 192))
    px = RX0 + VIEW * 0.25 * PX; d.line((px, RY0 - 6, px, ROLL[3] - 8), fill=INK, width=3); d.polygon([(px - 8, RY0 - 16), (px + 8, RY0 - 16), (px, RY0 - 4)], fill=INK)
    # 波形・音の大きさ
    wx0 = WAVE[0] + 12; wy = WAVE[1] + 58; pos = int(f / N * wav_w)
    for i, p_ in enumerate(wav_pk):
        hgt = p_ * 24; d.line((wx0 + i, wy - hgt, wx0 + i, wy + hgt), fill=(INK if i <= pos else (168, 172, 178)))
    d.line((wx0 + pos, WAVE[1] + 34, wx0 + pos, wy + 28), fill=BLUE, width=2)
    zy = WAVE[1] + 112; s0 = f * hop; zs = mono[max(0, s0 - 4000):s0 + 4000]
    if len(zs) > 10:
        zx = np.linspace(wx0, wx0 + wav_w, 200); zv = np.array([np.abs(c).max() for c in np.array_split(zs, 200)]) / MX * 26
        for x_, v_ in zip(zx, zv): d.line((x_, zy - v_, x_, zy + v_), fill=(BLUE if x_ < wx0 + wav_w / 2 else LBLUE))
        d.line((wx0 + wav_w / 2, zy - 30, wx0 + wav_w / 2, zy + 30), fill=RED, width=1)
    mx_ = WAVE[2] - 100
    for j, (nm, v_) in enumerate((("M", mom[k]), ("S", sht[k]), ("I", np.mean(ldb[:k + 1])))): d.text((mx_, WAVE[1] + 36 + j * 22), f"{nm} {v_ - 3:5.1f}", font=F(MONOB, 15), fill=(BLUE if j == 1 else INK))
    d.text((mx_, WAVE[1] + 104), "LUFS", font=F(MONO, 12), fill=SUB)
    if pkdb[k] > pkhold or f - pkt > 45: pkhold = pkdb[k]; pkt = f
    for j in range(2):
        mxx = WAVE[2] - 28 + j * 12; d.rectangle((mxx, WAVE[1] + 34, mxx + 8, WAVE[3] - 10), fill=(210, 214, 218))
        vv = np.clip((pkdb[k] + 40) / 40, 0, 1) * (0.96 + 0.04 * j); h_ = (WAVE[3] - WAVE[1] - 44) * vv
        d.rectangle((mxx, WAVE[3] - 10 - h_, mxx + 8, WAVE[3] - 10), fill=(TEAL if vv < 0.85 else (230, 170, 60)))
        hy = WAVE[3] - 10 - (WAVE[3] - WAVE[1] - 44) * np.clip((pkhold + 40) / 40, 0, 1); d.line((mxx, hy, mxx + 8, hy), fill=RED, width=2)
    # スコープ（残像つき）
    seg = mono[s0:s0 + 700]
    if len(seg) > 10:
        sx = np.linspace(SCOPE[0] + 8, SCOPE[2] - 8, len(seg[::5])); sy = (SCOPE[1] + SCOPE[3]) / 2 + 12 - seg[::5] / MX * 56
        trail = (trail + [list(zip(sx, sy))])[-4:]
        for j, tr in enumerate(trail): d.line(tr, fill=BLUE + (60 + 60 * j,), width=2 if j == len(trail) - 1 else 1)
    # スペクトル（ピークの帽子）
    bw = (SPEC[2] - SPEC[0] - 20) / 24
    for i in range(24):
        v_ = bdb[k, i * 2:(i + 1) * 2].mean(); specpk[i] = max(v_, specpk[i] - 0.02); x = SPEC[0] + 10 + i * bw
        d.rectangle((x, SPEC[3] - 24 - v_ * 104, x + bw - 1, SPEC[3] - 24), fill=INK)
        yy = SPEC[3] - 26 - specpk[i] * 104; d.line((x, yy, x + bw - 1, yy), fill=BLUE, width=2)
    # ベクトル・相関
    L_, R_ = y[0][s0:s0 + 900:3], y[1][s0:s0 + 900:3]
    for l_, r_ in zip(L_, R_): d.point((vc[0] + (l_ - r_) / MX * 70, vc[1] - (l_ + r_) / MX * 46), fill=BLUE + (190,))
    corr = float(np.corrcoef(L_, R_)[0, 1]) if len(L_) > 10 and np.std(L_) > 1e-6 and np.std(R_) > 1e-6 else 1.0
    d.rectangle((VEC[0] + 30, VEC[3] - 14, VEC[2] - 26, VEC[3] - 10), fill=(210, 214, 218)); cxp = VEC[0] + 30 + (corr + 1) / 2 * (VEC[2] - VEC[0] - 56)
    d.rectangle((cxp - 3, VEC[3] - 17, cxp + 3, VEC[3] - 7), fill=(TEAL if corr > 0 else RED))
    # ミキサー
    act = [sum(n[3] for n in ON if n[4] == q) for q in range(4)]
    for q in range(4):
        x = MIXR[0] + 16 + q * 60; d.text((x + 22, MIXR[1] + 40), ("MEL", "ARP", "CHD", "LH")[q], font=F(MONOB, 13), fill=GC[q], anchor="ma")
        kx, ky = x + 22, MIXR[1] + 76; d.ellipse((kx - 13, ky - 13, kx + 13, ky + 13), fill=(250, 250, 250), outline=LINE, width=2)
        pan = (0.1, 0.14, 0.08, -0.1)[q]; aa = pan * 2.4; d.line((kx, ky, kx + 11 * math.sin(aa), ky - 11 * math.cos(aa)), fill=INK, width=2)
        my0, my1 = MIXR[1] + 100, MIXR[3] - 56; d.rectangle((x + 2, my0, x + 10, my1), fill=(210, 214, 218))
        lv_ = min(1, act[q] / (120 if q in (0, 3) else 200)) * (0.85 + 0.15 * lsm[k]); hh = (my1 - my0) * lv_
        for qq in range(int(hh // 5)): d.rectangle((x + 2, my1 - qq * 5 - 3, x + 10, my1 - qq * 5), fill=(TEAL if qq < (my1 - my0) * 0.75 / 5 else (230, 170, 60)))
        fy = my0 + (my1 - my0) * (0.32 + 0.06 * q); d.rectangle((x + 24, my0, x + 28, my1), fill=(190, 196, 202))
        d.rounded_rectangle((x + 16, fy - 9, x + 36, fy + 9), 3, fill=(60, 64, 72)); d.line((x + 18, fy, x + 34, fy), fill=(240, 240, 240), width=2)
        for j, (lab, on_) in enumerate((("M", False), ("S", q == 0 and (bar % 8) < 2))):
            bx = x + 4 + j * 22; d.rounded_rectangle((bx, MIXR[3] - 44, bx + 18, MIXR[3] - 26), 3, fill=((240, 200, 70) if on_ else (250, 250, 250)), outline=LINE)
            d.text((bx + 9, MIXR[3] - 35), lab, font=F(MONOB, 11), fill=INK, anchor="mm")
        d.text((x + 22, MIXR[3] - 18), f"{-12 + 12 * lv_:+.1f}", font=F(MONO, 11), fill=SUB, anchor="ma")
    # スペクトログラム
    col = cv2.resize((bdb[k][::-1, None] * np.array([[30, 220, 210]])).astype(np.uint8)[:, None, :], (1, SG_H)).reshape(SG_H, 3)
    sg = np.roll(sg, -2, axis=1); sg[:, -2:] = col[:, None, :]; im.paste(Image.fromarray(sg), (SGRAM[0] + 8, SGRAM[1] + 36))
    for q in range(4):
        tt = t - (3 - q) * (SG_W / 2 / FPS) / 3; d.text((SGRAM[0] + 8 + q * SG_W / 3, SGRAM[3] - 22), f"{max(0, tt):4.1f}s", font=F(MONO, 11), fill=(70, 150, 150))
    # リズムゲームの道
    top_y, bot_y = HWY[1] + 4, HWY[3] - 20; mid = (HWY[0] + HWY[2]) / 2; tw, bwid = 130, (HWY[2] - HWY[0])
    def lanex(lane, u): return mid + ((lane + 0.5) / 12 - 0.5) * (tw + (bwid - tw) * u)
    for q in range(13):
        u = q / 12; d.line((mid - tw / 2 + u * tw, top_y, HWY[0] + u * bwid, bot_y), fill=(LBLUE if q in (0, 12) else GRID), width=2 if q in (0, 12) else 1)
    for q in range(1, 5):
        u = (q - (bib % 1)) / 4
        if 0 < u < 1: yy = top_y + (bot_y - top_y) * u ** 1.6; xl = mid - (tw + (bwid - tw) * u ** 1.6) / 2; d.line((xl, yy, W - xl, yy), fill=(214, 218, 223))
    d.line((HWY[0], bot_y, HWY[2], bot_y), fill=INK, width=3)
    LOOK = 2 * SPB
    for (s_, L_, m_, v_, gp) in NW:
        if s_ > t + LOOK: break
        if s_ + L_ < t - 0.1: continue
        lane = m_ % 12; c = GC[gp]
        ua = max(0.0, min(1.0, 1 - (s_ - t) / LOOK)); ub = max(0.0, min(1.0, 1 - (s_ + L_ - t) / LOOK))
        if L_ > SPB * 0.9 and ua > 0:
            ya, yb = top_y + (bot_y - top_y) * ua ** 1.6, top_y + (bot_y - top_y) * ub ** 1.6
            d.polygon([(lanex(lane, ub ** 1.6) - 4, yb), (lanex(lane, ub ** 1.6) + 4, yb), (lanex(lane, ua ** 1.6) + 6, ya), (lanex(lane, ua ** 1.6) - 6, ya)], fill=c + (90,))
        if s_ >= t - 0.05:
            u = ua ** 1.6; xx = lanex(lane, u); yy = top_y + (bot_y - top_y) * u; w_ = 0.3 + 0.7 * u
            d.rounded_rectangle((xx - 15 * w_, yy - 5 * w_, xx + 15 * w_, yy + 5 * w_), 3, fill=c + (int(120 + 135 * ua),), outline=(255, 255, 255, 160))
    while hit_i < len(NOTES) and NOTES[hit_i][0] <= t:
        s_, L_, m_, v_, gp = NOTES[hit_i]; combo = combo + 1 if s_ - last_hit < 2.0 else 1; last_hit = s_
        jd = "PERFECT" if (hit_i * 7919) % 10 < 8 else "GREAT"; perfect += jd == "PERFECT"; total += 1
        score += int(v_ * (12 if jd == "PERFECT" else 8) * (1 + combo / 100)); judged.append((s_, m_ % 12, jd, gp)); hit_i += 1
    judged = [j for j in judged if t - j[0] < 0.4]
    for (s_, lane, jd, gp) in judged[-8:]:
        e = 1 - (t - s_) / 0.4; xx = lanex(lane, 1.0)
        d.ellipse((xx - 12 - 12 * e, bot_y - 12 - 12 * e, xx + 12 + 12 * e, bot_y + 12 + 12 * e), outline=GC[gp] + (int(220 * e),), width=3)
    if judged:
        s_, lane, jd, gp = judged[-1]; e = 1 - (t - s_) / 0.4
        d.text((mid, top_y + 36 - 8 * (1 - e)), jd, font=F(INTERB, 26), fill=(BLUE if jd == "PERFECT" else TEAL) + (int(255 * e),), anchor="mm")
    for q in range(12):
        xx = lanex(q, 1.0); d.ellipse((xx - 11, bot_y - 11, xx + 11, bot_y + 11), outline=LINE, width=2)
    d.text((HWY[0] - 64, HWY[1] - 4), f"SCORE {score:07d}", font=F(MONOB, 20), fill=INK)
    d.text((HWY[2] + 64, HWY[1] - 4), f"{combo} COMBO", font=F(MONOB, 19), fill=BLUE, anchor="ra")
    d.text((HWY[2] + 64, HWY[1] + 20), f"ACC {100 * perfect / max(1, total):5.1f}%", font=F(MONO, 14), fill=SUB, anchor="ra")
    d.text((HWY[0] - 64, HWY[3] - 10), "TRACK 01", font=F(MONO, 13), fill=SUB); d.text((HWY[2] + 64, HWY[3] - 10), f"{BPM} BPM", font=F(MONO, 13), fill=SUB, anchor="ra")
    # 88鍵
    ky0, ky1 = PIANO[1] + 22, PIANO[3] - 8
    for m in WHITE:
        x, w_ = KX[m]; d.rectangle((x, ky0, x + w_ - 1, ky1), fill=onm.get(m, (250, 250, 250)), outline=(120, 126, 134))
    for m in range(21, 109):
        if m % 12 in (1, 3, 6, 8, 10):
            x, w_ = KX[m]; d.rectangle((x, ky0, x + w_, ky0 + (ky1 - ky0) * 0.6), fill=onm.get(m, (24, 26, 30)))
    for m in range(24, 109, 12): d.text((KX[m][0] + 2, ky1 - 14), f"C{m // 12 - 1}", font=F(MONO, 9), fill=(110, 116, 124))
    d.text((PIANO[0] + 10, PIANO[1] + 3), "88 KEYS", font=F(MONOB, 13), fill=(200, 206, 214))
    d.text((PIANO[2] - 10, PIANO[1] + 3), "  ".join(PC[m % 12] + str(m // 12 - 1) for m in sorted(onm)[:6]) or "—", font=F(SANSB, 13), fill=(200, 206, 214), anchor="ra")
    if a.hook and t - T0 < a.hook_dur:                                                     # 最初の一言（指を止めてもらう）: 少しずつ消えて計器の画面になる
        e = 1.0 if t - T0 < a.hook_dur - 0.45 else max(0.0, (a.hook_dur - (t - T0)) / 0.45)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rectangle((0, 560, W, 900), fill=(18, 20, 26, int(232 * e)))
        lines = a.hook.split("|"); fs = 60 if max(len(x) for x in lines) <= 15 else 52
        for li, tx in enumerate(lines): od.text((W / 2, 650 + li * (fs + 18) - (len(lines) - 1) * (fs + 18) / 2), tx, font=F(JP, fs), fill=(255, 255, 255, int(255 * e)), anchor="mm")
        if a.hook_en: od.text((W / 2, 832), a.hook_en, font=F(INTERB, 28), fill=(150, 180, 240, int(255 * e)), anchor="mm")
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    proc.stdin.write(np.asarray(im).tobytes())
    if f % 300 == 0: print(f"{f}/{N}", flush=True)
proc.stdin.close(); proc.wait(); print("ok", a.out)
