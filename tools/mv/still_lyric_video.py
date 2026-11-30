# 1枚の絵に曲と歌詞をのせて、YouTube 用（横 1920×1080・曲まるごと）と Instagram 用（縦 1080×1920・1分の切り抜き）を作る。
# 2026-11-30 人間「不死鳥の唐揚げこの画像で動画作って。歌詞も付けて」
# 使い方: python3 tools/mv/still_lyric_video.py <絵> <曲.mp3> <行ごとの時刻.json（karaage_lines.py）> <場面の時刻 .secs> <出力フォルダ> [--preview]
#   絵: ゆっくり近づいたり離れたりする（8秒で1往復）。炎がゆらぐように、明るさを少しだけゆらす。
#   歌詞: 2行ずつ（短い行はまとめる）、カラオケのように左から黄色にぬられていく（ASS の \kf）。オレンジの太い縁どり。
#   最初の6秒だけ右上に「歌：重音テト」。縦は、ぼかした絵の上に絵を横いっぱいに置き、歌詞はその下。1分はサビの頭から。
import json, subprocess, sys, os

img, audio, rows_p, secs_p, out = sys.argv[1:6]; PREVIEW = "--preview" in sys.argv
EN = json.load(open(sys.argv[sys.argv.index("--en") + 1])) if "--en" in sys.argv else None      # 2026-11-30 人間「英語付けて」: 画面のまとまりごとの英訳（数をそろえる）
rows = json.load(open(rows_p)); secs = {s["name"]: s["t"] for s in json.load(open(secs_p))}
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", audio]).decode())
os.makedirs(out, exist_ok=True)

# ---- 画面に出す単位: となりの小節で、合わせて14字以内なら1つにまとめる ----
units = []
for r in rows:
    u = units[-1] if units else None
    if u and r["bar"] == u["rows"][-1]["bar"] + 1 and len(u["rows"]) < 2 and sum(len(x["text"]) for x in u["rows"]) + len(r["text"]) <= 14:
        u["rows"].append(r)
    else: units.append({"rows": [r]})
for k, u in enumerate(units):
    u["start"] = u["rows"][0]["start"] - 0.25
    nxt = units[k + 1]["rows"][0]["start"] - 0.25 if k + 1 < len(units) else dur
    u["end"] = min(nxt, u["rows"][-1]["end"] + 1.6)
if EN: assert len(EN) == len(units), (len(EN), len(units)); [u.__setitem__("en", e) for u, e in zip(units, EN)]


def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass(path, W, H, fs, mv, t0=0.0, t1=None, credit=True, efs=0, emv=0):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Ly,Noto Sans CJK JP Black,{fs},&H0030E8FF,&H00FFFFFF,&H000A4CE8,&H96000000,0,0,0,0,100,100,2,0,1,{fs // 11},{fs // 18},2,60,60,{mv},1
Style: En,Noto Sans CJK JP Black,{efs or 40},&H00FFFFFF,&H00FFFFFF,&H000A4CE8,&H96000000,0,0,0,0,100,100,1,0,1,{max(2, (efs or 40) // 12)},2,2,80,80,{emv},1
Style: Cr,Noto Sans CJK JP Black,{fs // 2},&H00FFFFFF,&H00FFFFFF,&H000A4CE8,&H96000000,0,0,0,0,100,100,1,0,1,{fs // 20},2,9,50,50,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    if credit: ev.append(f"Dialogue: 0,{ts(0)},{ts(6)},Cr,,0,0,0,,{{\\fad(400,600)}}歌：重音テト")
    t1 = t1 if t1 is not None else dur
    for u in units:
        if u["end"] <= t0 or u["start"] >= t1: continue
        txt = ""; pos = u["start"]
        for j, r in enumerate(u["rows"]):
            if r["start"] > pos + 0.01: txt += f"{{\\k{round((r['start'] - pos) * 100)}}}"
            txt += f"{{\\kf{round((r['end'] - r['start']) * 100)}}}{r['text']}"; pos = r["end"]
            if j < len(u["rows"]) - 1: txt += "\\N"
        ev.append(f"Dialogue: 0,{ts(u['start'] - t0)},{ts(min(u['end'], t1) - t0)},Ly,,0,0,0,,{{\\fad(120,180)}}" + txt)
        if EN and efs: ev.append(f"Dialogue: 0,{ts(u['start'] - t0)},{ts(min(u['end'], t1) - t0)},En,,0,0,0,,{{\\fad(120,180)}}" + u["en"])
    open(path, "w").write(head + "\n".join(ev) + "\n")


MOVE = "zoompan=z='1.04+0.035*sin(2*PI*on/240)':x='iw/2-(iw/zoom/2)+12*sin(2*PI*on/330)':y='ih/2-(ih/zoom/2)':d=1:fps=30:s={s}"
FLICK = "eq=brightness='0.018*sin(2*PI*t*1.7)+0.012*sin(2*PI*t*4.3)':saturation=1.06:eval=frame"
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart"]

# ---- YouTube（横） ----
a_yt = os.path.join(out, "yt.ass"); ass(a_yt, 1920, 1080, 80, 150, efs=46, emv=62) if EN else ass(a_yt, 1920, 1080, 84, 64)
vf = f"scale=-2:1188:flags=lanczos,crop=2112:1188,unsharp=5:5:0.6,{MOVE.format(s='1920x1080')},{FLICK},ass={a_yt},format=yuv420p"
if PREVIEW:
    for t in (3.5, 30.5, 92.0):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", f"{t + 0.1}", "-i", img, "-vf", vf, "-update", "1", "-frames:v", "1", "-ss", f"{t}",
                        os.path.join(out, f"preview_yt_{t:g}.png")], check=True)
else:
    tmp = os.path.join(out, "_yt.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", img, "-i", audio, "-vf", vf, "-t", f"{dur:.3f}", "-shortest", *ENC, tmp], check=True)
    os.replace(tmp, os.path.join(out, "不死鳥の唐揚げ（歌詞動画・英訳つき・YouTube）.mp4" if EN else "不死鳥の唐揚げ（歌詞動画・YouTube）.mp4"))

# ---- Instagram（縦・1分。サビの頭から） ----
s0 = secs["サビ"] - 1.4; s1 = s0 + 60
a_ig = os.path.join(out, "ig1.ass"); ass(a_ig, 1080, 1920, 78, 560, s0, s1, credit=False, efs=44, emv=440) if EN else ass(a_ig, 1080, 1920, 78, 470, s0, s1, credit=False)
fc = (f"[0:v]split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=24:2,eq=brightness=-0.18[bg];"
      f"[b]scale=1180:-2:flags=lanczos,unsharp=5:5:0.6,{MOVE.format(s='1080x590')}[fg];"
      f"[bg][fg]overlay=0:560:shortest=1,{FLICK},ass={a_ig},format=yuv420p[v]")
if PREVIEW:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "3", "-i", img, "-filter_complex", fc, "-map", "[v]", "-update", "1", "-frames:v", "1", "-ss", "2",
                    os.path.join(out, "preview_ig.png")], check=True)
else:
    tmp = os.path.join(out, "_ig.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", img, "-ss", f"{s0:.3f}", "-t", "60", "-i", audio, "-filter_complex", fc + f";[1:a]afade=t=in:d=0.4,afade=t=out:st=58.3:d=1.7[aa]",
                    "-map", "[v]", "-map", "[aa]", "-t", "60", *ENC, tmp], check=True)
    os.replace(tmp, os.path.join(out, "不死鳥の唐揚げ（歌詞動画・英訳つき・Instagram 1分）.mp4" if EN else "不死鳥の唐揚げ（歌詞動画・Instagram 1分）.mp4"))
print("units", len(units))
