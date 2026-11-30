# ループ動画（ドット絵）に曲と歌詞をのせて、YouTube 用（横 1920×1080）と Instagram 用（縦 1080×1920 のフルと1分）を作る。
# 2026-11-30 人間「これ曲に合わせてループ動画にしよう。インスタ用とYouTube用にしましょう。」（夕暮れのベランダのループ × カーテンのない朝）
# 使い方: python3 tools/mv/loop_lyric_video.py <設定.json>
#   設定: {"loop": ループ動画, "audio": 曲の mp3, "secs": 場面の時刻（vbq の .secs）, "bpm": 112, "beats": 4,
#          "title": 曲名, "artist": 歌, "lines": [[場面名, 場面の中の小節, 小節の数, 歌詞], ...],
#          "ig_crop_x": 縦にするときの切り出しの左（ループ動画の画素）, "ig1_start": 1分の切り抜きの始まり（秒）, "out": 出力フォルダ, "name": 出力の名前}
# 縦は、ループ動画の人物のあたりを 9:16 で切り出して大きくする（ドットがにじまないよう最近傍で拡大）。
# 歌詞は ASS 字幕（Noto Sans CJK JP・白・こい縁取り）。最初の数秒だけ曲名を出す。映像は最初から絵が出る（黒から始めない）。
import json, subprocess, sys, os

C = json.load(open(sys.argv[1]))
secs = {s["name"]: s["t"] for s in json.load(open(C["secs"]))}
bar = 60 / C["bpm"] * C["beats"]
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", C["audio"]]).decode())
os.makedirs(C["out"], exist_ok=True)


def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass(path, W, H, fs, mv, t0=0.0, t1=None):
    t1 = dur if t1 is None else t1
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,Noto Sans CJK JP,{fs},&H00FFFFFF,&H00FFFFFF,&H00301828,&H64000000,1,0,0,0,100,100,2,0,1,{fs * 0.09:.1f},{fs * 0.05:.1f},2,40,40,{mv},1
Style: T,Noto Sans CJK JP,{fs * 1.25:.0f},&H00FFFFFF,&H00FFFFFF,&H00301828,&H64000000,1,0,0,0,100,100,4,0,1,{fs * 0.1:.1f},{fs * 0.05:.1f},7,{int(W * 0.05)},40,{int(H * 0.06)},1
Style: S,Noto Sans CJK JP,{fs * 0.7:.0f},&H00F0E6FF,&H00FFFFFF,&H00301828,&H64000000,1,0,0,0,100,100,2,0,1,{fs * 0.08:.1f},{fs * 0.04:.1f},7,{int(W * 0.05)},40,{int(H * 0.06 + fs * 1.6)},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    if t0 < 7:
        ev.append(f"Dialogue: 0,{ts(0)},{ts(7 - t0)},T,,0,0,0,,{{\\fad(0,600)}}{C['title']}")
        ev.append(f"Dialogue: 0,{ts(0)},{ts(7 - t0)},S,,0,0,0,,{{\\fad(0,600)}}{C['artist']}")
    for sc, b, n, text in C["lines"]:
        a = secs[sc] + b * bar; e = a + n * bar - 0.12
        if e <= t0 or a >= t1: continue
        ev.append(f"Dialogue: 0,{ts(a - t0)},{ts(min(e, t1) - t0)},L,,0,0,0,,{{\\fad(150,200)}}{text}")
    open(path, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")


def run(args): subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error"] + args, check=True)


name, out, loop, au = C["name"], C["out"], C["loop"], C["audio"]
lw, lh = (int(v) for v in subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", loop]).decode().strip().split(","))
# YouTube（横）
ass("/tmp/llv_yt.ass", 1920, 1080, 54, 70)
run(["-stream_loop", "-1", "-i", loop, "-i", au, "-filter_complex", "[0:v]scale=1920:1080:flags=neighbor,ass=/tmp/llv_yt.ass[v]", "-map", "[v]", "-map", "1:a",
     "-t", f"{dur:.3f}", "-r", "60", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", f"{out}/tmp_yt.mp4"])
os.replace(f"{out}/tmp_yt.mp4", f"{out}/{name}（YouTube）.mp4")
# Instagram（縦）: 人物のあたりを 9:16 で切り出す
cw = round(lh * 9 / 16 / 2) * 2; cx = C["ig_crop_x"]
IGV = f"[0:v]crop={cw}:{lh}:{cx}:0,scale=1080:1920:flags=neighbor"
ass("/tmp/llv_ig.ass", 1080, 1920, 58, 330)
run(["-stream_loop", "-1", "-i", loop, "-i", au, "-filter_complex", f"{IGV},ass=/tmp/llv_ig.ass[v]", "-map", "[v]", "-map", "1:a", "-t", f"{dur:.3f}", "-r", "30",
     "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{out}/tmp_igf.mp4"])
os.replace(f"{out}/tmp_igf.mp4", f"{out}/{name}（Instagram・フル）.mp4")
s0 = C["ig1_start"]
ass("/tmp/llv_ig1.ass", 1080, 1920, 58, 330, s0, s0 + 60)
run(["-stream_loop", "-1", "-i", loop, "-ss", f"{s0:.3f}", "-t", "60", "-i", au, "-filter_complex",
     f"{IGV},ass=/tmp/llv_ig1.ass[v];[1:a]afade=t=in:d=0.3,afade=t=out:st=58.5:d=1.5[a]", "-map", "[v]", "-map", "[a]", "-t", "60", "-r", "30",
     "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{out}/tmp_ig1.mp4"])
os.replace(f"{out}/tmp_ig1.mp4", f"{out}/{name}（Instagram・1分）.mp4")
print("ok", name, f"{dur:.1f}秒")
