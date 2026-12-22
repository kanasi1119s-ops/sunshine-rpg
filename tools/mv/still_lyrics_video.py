#!/usr/bin/env python3
"""1枚の絵に曲をつけて、歌詞（日本語と英訳）を下に出す動画（横 1920×1080・24コマ/秒）。2026-12-22
人間「静止画に曲つけて歌詞を日本語英訳つければ良いよ」（夜明けの窓口の3分以内の版）
  ・絵は動かさない（そのまま）。下に、うすい影の帯をしいて、日本語の行（白）と英訳（だいだい）を出す。行の入れかえは 0.2 秒で重ねる
  ・曲を切ってつなぐ場合は --cut（小節で）。歌詞の時刻は、もとの曲の時刻で数える
使い方: python3 still_lyrics_video.py <絵> <歌入りの mp3> <歌詞の行の json（teto_green_mv.py と同じ形）> <出力 mp4> [--bpm 132] [--cut "0-44,100-142"]
"""
import argparse, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
ap = argparse.ArgumentParser(); ap.add_argument("img"); ap.add_argument("mp3"); ap.add_argument("lines"); ap.add_argument("out")
ap.add_argument("--bpm", type=float, default=132); ap.add_argument("--cut", default="")
a = ap.parse_args()
W, H, FPS = 1920, 1080, 24; BAR = 4 * 60 / a.bpm
LN = json.load(open(a.lines)); lines = LN["lines"]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.mp3], capture_output=True, text=True).stdout)
segs = [(0.0, dur)]
if a.cut:
    segs = []
    for x in a.cut.split(","):
        s, e = map(float, x.split("-")); segs.append((s * BAR, min(dur, e * BAR)))
base = cv2.resize(cv2.imread(a.img), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
yy = np.linspace(0, 1, H)[:, None, None]
shade = np.clip((yy - 0.68) / 0.32, 0, 1) ** 1.3 * 0.72                          # 下のほうだけ少し暗く（文字を読みやすく）
BASE = base * (1 - shade)
JP = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"; EN = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
def font(p, s): return ImageFont.truetype(p, s, index=0) if p.endswith(".ttc") else ImageFont.truetype(p, s)
def fit(text, p, s, maxw):
    while s > 24 and font(p, s).getlength(text) > maxw: s -= 2
    return font(p, s)
def layer(li):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if li is not None:
        j, e = lines[li][1], lines[li][2]
        fj = fit(j, JP, 64, W - 240); fe = fit(e, EN, 38, W - 240)
        d.text((W // 2, 905), j, font=fj, fill=(255, 255, 255, 255), anchor="ms", stroke_width=4, stroke_fill=(20, 12, 30, 220))
        d.text((W // 2, 968), e, font=fe, fill=(255, 196, 150, 255), anchor="ms", stroke_width=3, stroke_fill=(20, 12, 30, 200))
    return np.asarray(im).astype(np.float32)
CACHE = {}
def line_at(st):
    bar = st / BAR; li = None
    for i, (b0, _, _) in enumerate(lines):
        nxt = lines[i + 1][0] if i + 1 < len(lines) else b0 + 4
        if b0 - 0.25 <= bar < min(nxt, b0 + 4) - 0.25: li = i
    if li not in CACHE: CACHE[li] = layer(li)
    return li
tmpv = a.out + ".v.mp4"
pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-tune", "stillimage", "-pix_fmt", "yuv420p", tmpv], stdin=subprocess.PIPE)
CROSS = int(0.2 * FPS); last = "x"; prev = None; fi = 0; n = 0
for s0, s1 in segs:
    for f in range(int(round(s0 * FPS)), int(round(s1 * FPS))):
        li = line_at(f / FPS)
        if li != last: prev = CACHE.get(last) if last != "x" else None; fi = 0; last = li
        L = CACHE[li]
        if prev is not None and fi < CROSS: w = (fi + 1) / CROSS; L = prev * (1 - w) + L * w; fi += 1
        al = L[..., 3:4] / 255
        out = BASE * (1 - al) + L[..., [2, 1, 0]] * al
        pr.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes()); n += 1
pr.stdin.close(); pr.wait()
fl = []; parts = ""
for i, (s0, s1) in enumerate(segs):
    fl.append(f"[0:a]atrim={s0:.4f}:{s1:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={s1 - s0 - 0.03:.4f}:d=0.03[a{i}]"); parts += f"[a{i}]"
fl.append(f"{parts}concat=n={len(segs)}:v=0:a=1[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.mp3, "-i", tmpv, "-filter_complex", ";".join(fl), "-map", "1:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", a.out], check=True)
import os; os.remove(tmpv); print("ok", a.out, f"{n / FPS:.1f} 秒")
