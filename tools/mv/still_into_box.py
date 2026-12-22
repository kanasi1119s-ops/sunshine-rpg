#!/usr/bin/env python3
"""縦のテト動画（上に歌詞の枠・下にテトの箱）の「下の箱」を、人間がくれた1枚の絵に入れかえる。2026-12-22
人間「この静止画でも動画作って」（夜明けの窓口・顔アップのテトの3分以内の版と同じ形で）
  ・下の箱は x 120〜960・y 917〜1869（840×952）。上の歌詞の枠（y 41〜926、teto_panel_mask.png の形）は上のレイヤーのまま残す
  ・絵は横長なので、箱の縦横に合わせて切り出し、ゆっくり左右に動かして（約48秒で行って戻る）、絵の全部（マイク・顔・のばした手）が見えるようにする。
    ほんの少しずつ寄る（1.00→1.06）。小節の頭で明るさがわずかにふくらむ（拍に合わせた息づかい）
使い方: python3 still_into_box.py <もとの縦の動画> <絵> <出力 mp4> [--bpm 132] [--cut "0-80,181.8182-"]（もとの動画が切ってつないだものなら、その切り方）
"""
import argparse, subprocess, json, math, numpy as np, cv2
ap = argparse.ArgumentParser(); ap.add_argument("base"); ap.add_argument("img"); ap.add_argument("out")
ap.add_argument("--bpm", type=float, default=132); ap.add_argument("--cut", default="")
a = ap.parse_args()
W, H = 1080, 1920; BX, BY, BW, BH = 120, 895, 840, 974                     # 箱の上を枠の下へ 22 ピクセルもぐりこませる（枠の角の下にすき間を作らない）
info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate:format=duration", "-of", "json", a.base], capture_output=True, text=True).stdout)
fps = eval(info["streams"][0]["r_frame_rate"]); dur = float(info["format"]["duration"]); N = int(dur * fps)
mask = cv2.imread("/home/claude/wt-mix/tools/mv/teto_panel_mask.png", cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255
keep = np.zeros((BH, BW), np.float32); keep[0:926 - BY] = mask[BY - 41:885]          # 上の枠が重なる所は、もとの動画（枠）を残す
keep = keep[..., None]
img = cv2.imread(a.img).astype(np.float32); ih, iw = img.shape[:2]
segs = []
for x in (a.cut.split(",") if a.cut else []):
    s, e = x.split("-"); segs.append((float(s), float(e) if e else 1e9))
def song_t(t):                                                                       # 切ってつないだ動画の時刻 → もとの曲の時刻（小節の頭を合わせるため）
    acc = 0.0
    for s, e in segs:
        L = min(e, 1e8) - s
        if t < acc + L: return s + (t - acc)
        acc += L
    return t
BAR = 4 * 60 / a.bpm
rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.base, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", a.base,
                       "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "copy",
                       "-movflags", "+faststart", "-shortest", a.out], stdin=subprocess.PIPE)
f = 0
while True:
    buf = rd.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    t = f / fps
    z = 1.0 + 0.06 * min(1.0, t / dur)                                              # ゆっくり寄る
    ch = ih / z; cw = ch * BW / BH                                                   # 切り出す大きさ（箱の縦横に合わせる）
    u = 0.5 - 0.5 * math.cos(2 * math.pi * t / 48.0)                                # 0→1→0（約48秒で左右を行って戻る）
    x0 = 300 + u * (iw - 150 - cw - 300); y0 = (ih - ch) * 0.35                    # 左は顔とマイク、右はのばした手まで
    sc = BW / cw
    M = np.float32([[sc, 0, -x0 * sc], [0, sc, -y0 * sc]])
    pic = cv2.warpAffine(img, M, (BW, BH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    st = song_t(t); ph = (st % BAR) / BAR
    pic = pic * (1.0 + 0.035 * math.exp(-ph * 6))                                    # 小節の頭でわずかに明るく
    box = fr[BY:BY + BH, BX:BX + BW].astype(np.float32)
    out = fr.copy(); out[BY:BY + BH, BX:BX + BW] = np.clip(box * keep + pic * (1 - keep), 0, 255).astype(np.uint8)
    wr.stdin.write(out.tobytes()); f += 1
    if f % 600 == 0: print(f"{f}/{N}", flush=True)
wr.stdin.close(); wr.wait(); rd.wait(); print("ok", a.out, f, "コマ")
