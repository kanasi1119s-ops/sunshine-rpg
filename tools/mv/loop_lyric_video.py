# ループ動画（ドット絵）に曲と歌詞をのせて、YouTube 用（横 1920×1080）と Instagram 用（縦 1080×1920 のフルと1分）を作る。
# 2026-11-30 人間「これ曲に合わせてループ動画にしよう。インスタ用とYouTube用にしましょう。」（夕暮れのベランダのループ × カーテンのない朝）
# 使い方: python3 tools/mv/loop_lyric_video.py <設定.json>
#   設定: {"loop": ループ動画, "audio": 曲の mp3, "secs": 場面の時刻（vbq の .secs）, "bpm": 112, "beats": 4,
#          "title": 曲名, "artist": 歌, "lines": [[場面名, 場面の中の小節, 小節の数, 歌詞], ...],
#          "ig_crop_x": 縦にするときの切り出しの左（ループ動画の画素）, "ig1_start": 1分の切り抜きの始まり（秒）, "out": 出力フォルダ, "name": 出力の名前}
# 縦は、ループ動画の人物のあたりを 9:16 で切り出して大きくする（ドットがにじまないよう最近傍で拡大）。
# 文字はドット絵（2026-11-30 人間「文字とかピクセル系にして」）: 小さい紙になめらかにしない字で書いて最近傍で4倍。最初の7秒だけ曲名を出す。映像は最初から絵が出る（黒から始めない）。
import json, subprocess, sys, os

C = json.load(open(sys.argv[1]))
secs = {s["name"]: s["t"] for s in json.load(open(C["secs"]))}
bar = 60 / C["bpm"] * C["beats"]
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", C["audio"]]).decode())
os.makedirs(C["out"], exist_ok=True)


FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
from PIL import Image, ImageDraw, ImageFont


def pixel_text(path, W, H, k, items, band=False):
    """ドット絵の文字: 画面の 1/k の大きさの紙に、なめらかにしない（fontmode 1）文字と1ドットの縁取りを書き、最近傍で k 倍にする。
    items: [(文字, 大きさ, 位置 'title'|'artist'|'lyric', 色)]"""
    w, h = W // k, H // k
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.fontmode = "1"
    for it in items:
        text, size, where, col = it[:4]; en = it[4] if len(it) > 4 else ""
        f = ImageFont.truetype(FONT, size, index=0); fe = ImageFont.truetype(FONT, max(11, size - 3), index=0)
        rows = [text]
        if where == "lyric" and d.textlength(text, font=f) > w - 16 and "　" in text:      # はばに入らなければ、全角の空白で2行に分ける
            parts = text.split("　"); best = min(range(1, len(parts)), key=lambda i: abs(d.textlength("　".join(parts[:i]), font=f) - d.textlength("　".join(parts[i:]), font=f)))
            rows = ["　".join(parts[:best]), "　".join(parts[best:])]
        # 英訳: 単語の切れ目で、はばに入るように折り返す
        erows = []
        for wd in en.split():
            if erows and d.textlength(erows[-1] + " " + wd, font=fe) <= w - 16: erows[-1] += " " + wd
            else: erows.append(wd)
        lh = size + 3; le = fe.size + 3
        total = lh * len(rows) + (2 + le * len(erows) if erows else 0)
        if where == "lyric":
            y0 = h - int(h * (0.2 if h > w else 0.06)) - total
        else:
            y0 = int(h * 0.05) + {"title": 0, "title_en": 40, "artist": 60}[where]
        if band and where == "lyric":
            d.rectangle([0, y0 - 5, w, y0 + total + 3], fill=(28, 16, 34, 150))
        lines = [(r, f, col, lh) for r in rows] + [(r, fe, (226, 214, 255, 255), le) for r in erows]
        y = y0
        for i, (r, ff, cc, hh) in enumerate(lines):
            if i == len(rows) and erows: y += 2
            tw = d.textlength(r, font=ff)
            x = (w - tw) / 2 if where == "lyric" else int(w * 0.04)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if dx or dy: d.text((x + dx, y + dy), r, font=ff, fill=(48, 24, 40, 255))
            d.text((x, y), r, font=ff, fill=cc)
            y += hh
    im.resize((W, H), Image.NEAREST).save(path)


def overlays(tag, W, H, k, fs, band, t0=0.0, t1=None):
    """歌詞と曲名の重ね絵（PNG）と、出す時間の並び"""
    t1 = dur if t1 is None else t1
    out = []
    if t0 < 7:
        p = f"/tmp/llv_{tag}_title.png"
        pixel_text(p, W, H, k, [(C["title"], 32, "title", (255, 255, 255, 255)), (C.get("title_en", ""), 15, "title_en", (226, 214, 255, 255)), (C["artist"], 15, "artist", (255, 226, 238, 255))])
        out.append((p, 0.0, 7 - t0))
    for i, (sc, b, n, text, *en) in enumerate(C["lines"]):
        a = secs[sc] + b * bar; e = a + n * bar - 0.12
        if e <= t0 or a >= t1: continue
        p = f"/tmp/llv_{tag}_{i:03d}.png"
        pixel_text(p, W, H, k, [(text, fs, "lyric", (255, 255, 255, 255), en[0] if en else "")], band)
        out.append((p, max(0, a - t0), min(e, t1) - t0))
    return out


def chain(base, ovs, first_input):
    """[base] に重ね絵を順に重ねる filter の文字列"""
    f = []; cur = base
    for j, (p, a, e) in enumerate(ovs):
        nxt = f"o{j}"
        f.append(f"[{cur}][{first_input + j}:v]overlay=0:0:enable='between(t,{a:.3f},{e:.3f})'[{nxt}]"); cur = nxt
    return ";".join(f), cur


def run(args): subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error"] + args, check=True)


name, out, loop, au = C["name"], C["out"], C["loop"], C["audio"]
lw, lh = (int(v) for v in subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", loop]).decode().strip().split(","))
# YouTube（横）: 1ドット＝3画素の文字（2026-11-30 人間「もう少し見やすいピクセル文字に」→ 4画素から3画素に細かく、字を大きく、うすい帯を敷く）
ovs = overlays("yt", 1920, 1080, 3, 17, True)
fc, last = chain("b", ovs, 2)
run(["-stream_loop", "-1", "-i", loop, "-i", au] + sum([["-i", p] for p, _, _ in ovs], []) + ["-filter_complex", f"[0:v]scale=1920:1080:flags=neighbor[b];{fc}", "-map", f"[{last}]", "-map", "1:a",
     "-t", f"{dur:.3f}", "-r", "60", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", f"{out}/tmp_yt.mp4"])
os.replace(f"{out}/tmp_yt.mp4", f"{out}/{name}（YouTube）.mp4")
# Instagram（縦）: 人物のあたりを 9:16 で切り出す。歌詞はうすい帯の上に
cw = round(lh * 9 / 16 / 2) * 2; cx = C["ig_crop_x"]
IGV = f"[0:v]crop={cw}:{lh}:{cx}:0,scale=1080:1920:flags=neighbor[b]"
ovs = overlays("ig", 1080, 1920, 3, 18, True)
fc, last = chain("b", ovs, 2)
run(["-stream_loop", "-1", "-i", loop, "-i", au] + sum([["-i", p] for p, _, _ in ovs], []) + ["-filter_complex", f"{IGV};{fc}", "-map", f"[{last}]", "-map", "1:a", "-t", f"{dur:.3f}", "-r", "30",
     "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{out}/tmp_igf.mp4"])
os.replace(f"{out}/tmp_igf.mp4", f"{out}/{name}（Instagram・フル）.mp4")
s0 = C["ig1_start"]
ovs = overlays("ig1", 1080, 1920, 3, 18, True, s0, s0 + 60)
fc, last = chain("b", ovs, 2)
run(["-stream_loop", "-1", "-i", loop, "-ss", f"{s0:.3f}", "-t", "60", "-i", au] + sum([["-i", p] for p, _, _ in ovs], []) + ["-filter_complex",
     f"{IGV};{fc};[1:a]afade=t=in:d=0.3,afade=t=out:st=58.5:d=1.5[a]", "-map", f"[{last}]", "-map", "[a]", "-t", "60", "-r", "30",
     "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{out}/tmp_ig1.mp4"])
os.replace(f"{out}/tmp_ig1.mp4", f"{out}/{name}（Instagram・1分）.mp4")
print("ok", name, f"{dur:.1f}秒")
