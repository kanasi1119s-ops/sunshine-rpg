"""計器の画面の「動いている絵の窓」を、人間がくれた絵と動画の切りはりにして、リズムに合わせたノイズをかぶせる。2026-11-30
人間「03.と05の動いてる絵の部分、今送った画像を適当にカットしてリズムノイズ被せて34秒の動画みたいにしようか。」
見本（34秒の録画）から取り入れたもの:
  ・拍ごと・小節ごとに素材が切りかわる（場面の強さで切りかえの速さを変える）。ゆっくり寄る・横に流れる
  ・暗い所が四角いブロックで黒くぬりつぶされる（キック・スネアのたびに広がって、すっと引く）
  ・色ずれ（赤と青が左右にずれる）・横の帯がずれる・白っぽい四角が重なる
  ・小さな数字や英字の書きこみ、場面の頭に大きな英字の言葉と、大きな数字の輪郭
  ・人物の切りぬきを、別の景色の上に重ねる（白い背景の立ち絵）
素材（人間がくれたもの）: 夜の部屋の絵・白い背景の立ち絵・星空と音符の絵・夕焼けのベランダの動画・紫のステージの動画"""
import math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

U = "/mnt/user-data/uploads/"
SRC_IMG = {"room": U + "1b57c8fa-image.png", "girl": U + "14412d0c-image.jpg", "sky": U + "77c4b5df-image.png"}
SRC_VID = {"balcony": (U + "6e151cd0-gemini_generated_video_425A1E6B.mp4", 900), "stage": (U + "3f6193f0-______________.mov", 524)}
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load_video(path, w):
    h = int(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", path]).decode().split(",")[1])
    W0 = int(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width", "-of", "csv=p=0", path]).decode())
    hh = int(round(h * w / W0 / 2) * 2)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={w}:{hh}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, hh, w, 3)


def cutout(path):
    """白い背景の立ち絵: 白い所を透明にして、人物の所だけ切りぬく"""
    im = Image.open(path).convert("RGB"); a = np.asarray(im).astype(np.int16)
    white = (a.min(-1) > 232)
    al = Image.fromarray(((~white) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    rgba = im.copy(); rgba.putalpha(al); bb = al.point(lambda v: 255 if v > 40 else 0).getbbox()
    return rgba.crop(bb)


class Collage:
    def __init__(self, hw, hh, bp, dur, secs, sec_names, drums, rms, order, seed, words):
        self.hw, self.hh, self.bp, self.dur = hw, hh, bp, dur
        self.secs, self.names, self.rms, self.words = secs, sec_names, rms, words
        self.img = {k: Image.open(v).convert("RGB") for k, v in SRC_IMG.items() if k != "girl"}
        self.girl = cutout(SRC_IMG["girl"])
        self.vid = {k: load_video(p, w) for k, (p, w) in SRC_VID.items()}
        self.rng = np.random.default_rng(seed); r = self.rng
        self.kick, self.snare = np.array(sorted(drums[0])), np.array(sorted(drums[1]))
        # ---- ショットの表: 場面の強さで、2小節・1小節・2拍ごとに切りかえる ----
        self.shots = []; t = 0.0; bar = 4 * bp; k = 0
        while t < dur:
            lv = float(np.mean(rms[int(t * 60):int((t + bar) * 60) + 1])) if int(t * 60) < len(rms) else 0
            L = 2 * bar if lv < 0.45 else bar if lv < 0.7 else 2 * bp
            si = max(0, int(np.searchsorted(secs, t + 1e-3, "right")) - 1)
            if any(abs(t - s) < 1e-3 for s in secs[1:]): L = 2 * bar
            kind = order[(k + si * 3) % len(order)]
            self.shots.append(dict(t0=t, t1=t + L, kind=kind, z0=r.uniform(1.0, 1.25), z1=r.uniform(1.05, 1.45), px=r.uniform(0.2, 0.8), py=r.uniform(0.25, 0.75),
                                   dx=r.uniform(-0.12, 0.12), off=r.uniform(0, 9), flip=r.random() < 0.2, bg=order[(k + 2) % len(order)], gx=r.uniform(0.2, 0.8)))
            t += L; k += 1
        self.fS = ImageFont.truetype(MONO, 12); self.fM = ImageFont.truetype(MONO, 15)

    def crop(self, src, z, px, py):
        H, W = src.shape[:2] if isinstance(src, np.ndarray) else (src.height, src.width)
        ar = self.hw / self.hh
        cw, ch = (W, W / ar) if W / H < ar else (H * ar, H)
        cw, ch = cw / z, ch / z; x0 = (W - cw) * px; y0 = (H - ch) * py
        im = Image.fromarray(src) if isinstance(src, np.ndarray) else src
        return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((self.hw, self.hh), Image.BILINEAR)

    def source(self, kind, sh, t):
        u = (t - sh["t0"]) / max(1e-3, sh["t1"] - sh["t0"]); z = sh["z0"] + (sh["z1"] - sh["z0"]) * u
        px = min(1, max(0, sh["px"] + sh["dx"] * u))
        if kind in self.vid:
            v = self.vid[kind]; fi = int(((t - sh["t0"]) + sh["off"]) * 24) % len(v)
            return self.crop(v[fi], z, px, sh["py"])
        if kind == "girl":
            bgk = sh["bg"] if sh["bg"] != "girl" else "sky"
            bg = self.source(bgk, {**sh, "z0": 1.1, "z1": 1.2}, t)
            g = self.girl; sc = self.hh * (0.9 + 0.2 * u) / g.height; gi = g.resize((int(g.width * sc), int(g.height * sc)), Image.BILINEAR)
            bg.paste(gi, (int(self.hw * sh["gx"] - gi.width / 2), int(self.hh * 0.12)), gi); return bg
        return self.crop(self.img[kind], z, px, sh["py"])

    def env(self, t, arr, tau):
        k = np.searchsorted(arr, t, "right") - 1
        return math.exp(-(t - arr[k]) / tau) if k >= 0 else 0.0

    def frame(self, t, beat, lvl):
        k = 0
        while k + 1 < len(self.shots) and self.shots[k + 1]["t0"] <= t: k += 1
        sh = self.shots[k]; im = self.source(sh["kind"], sh, t)
        if sh["flip"]: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        ek = self.env(t, self.kick, 0.18); es = self.env(t, self.snare, 0.22)
        since_cut = t - sh["t0"]; ec = math.exp(-since_cut / 0.25)
        si = max(0, int(np.searchsorted(self.secs, t, "right")) - 1); since_sec = t - self.secs[si]
        g = min(1.0, 0.15 + 0.45 * ek + 0.35 * es + 0.6 * ec + 0.5 * lvl * lvl)
        r = np.random.default_rng(int(beat * 4) * 7 + k)
        a = np.asarray(im).astype(np.int16)
        # 暗い所を四角いブロックで黒く（キック・スネア・切りかわりで広がる）
        if g > 0.3:
            bs = 14 if lvl > 0.6 else 20
            small = np.asarray(im.convert("L").resize((max(1, self.hw // bs), max(1, self.hh // bs)), Image.BILINEAR)).astype(np.int16)
            thr = np.percentile(small, 8 + 50 * (g - 0.3))                 # 絵の明るさに合わせる（暗い絵が全部黒にならないように）
            m = (small < thr).astype(np.uint8) * 255
            mm = np.asarray(Image.fromarray(m).resize((self.hw, self.hh), Image.NEAREST)) > 0
            a[mm] = (12, 12, 15)
        # 白っぽい四角（スネアで）
        if es > 0.35:
            for _ in range(r.integers(1, 4)):
                x0, y0 = r.integers(0, self.hw - 60), r.integers(0, self.hh - 40); w, h = r.integers(40, self.hw // 3), r.integers(20, self.hh // 4)
                sl = a[y0:y0 + h, x0:x0 + w]; sl[:] = (sl * 0.25 + np.array((222, 224, 230)) * 0.75).astype(np.int16)
        # 横の帯がずれる
        if es > 0.25 or ec > 0.4:
            for _ in range(r.integers(2, 6)):
                y0 = r.integers(0, self.hh - 30); h = r.integers(6, 40); sft = int(r.integers(-40, 40) * max(es, ec))
                a[y0:y0 + h] = np.roll(a[y0:y0 + h], sft, axis=1)
        # 色ずれ
        sft = int(2 + 9 * max(ek, ec))
        out = a.copy(); out[..., 0] = np.roll(a[..., 0], sft, axis=1); out[..., 2] = np.roll(a[..., 2], -sft, axis=1)
        out[::3] = out[::3] * 0.93
        im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
        # 小さな書きこみ
        for j in range(3):
            x, y = r.integers(10, self.hw - 160), r.integers(10, self.hh - 20)
            d.text((x, y), ("N35°36'%02d\" E138°%02d'" % (r.integers(0, 60), r.integers(0, 60)), f"{t:07.2f}s  REC", f"ch.{r.integers(1, 99):02d}  {r.integers(100, 999)} kHz", "weak signal", "typing...")[r.integers(0, 5)],
                   font=self.fS, fill=(236, 238, 244))
        if since_cut < 0.6 and k % 3 == 0:
            x0 = r.integers(0, self.hw // 2); d.rectangle((x0, 12, x0 + 120, 34), fill=(236, 236, 240)); d.text((x0 + 6, 15), f"SHOT {k + 1:03d}", font=self.fM, fill=(20, 20, 24))
        # 場面の頭: 大きな数字の輪郭と英字の言葉
        if since_sec < 4 * self.bp * 2:
            fb = ImageFont.truetype(MONOB, int(self.hh * 0.42)); num = f"{si + 1:02d}"
            if since_sec < 4 * self.bp:                                     # 輪郭だけの数字（ふちの形 − 中の形）
                mo = Image.new("L", im.size, 0); mi = Image.new("L", im.size, 0)
                ImageDraw.Draw(mo).text((self.hw * 0.58, self.hh * 0.5), num, font=fb, fill=255, stroke_width=3, stroke_fill=255, anchor="mm")
                ImageDraw.Draw(mi).text((self.hw * 0.58, self.hh * 0.5), num, font=fb, fill=255, anchor="mm")
                im.paste((240, 240, 244), (0, 0), ImageChops.subtract(mo, mi)); d = ImageDraw.Draw(im)
            w = self.words[si % len(self.words)]; fw = ImageFont.truetype(MONOB, max(26, int(self.hw * 0.065)))
            show = w[:max(1, int(len(w) * min(1, since_sec / (2 * self.bp))))]
            d.text((22, self.hh * 0.36), show, font=fw, fill=(250, 250, 252), stroke_width=2, stroke_fill=(20, 20, 24))
            if int(beat * 2) % 2 == 0: d.line((22, self.hh * 0.36 + fw.size * 0.62, 22 + d.textlength(show, font=fw) * 0.7, self.hh * 0.36 + fw.size * 0.62), fill=(250, 250, 252), width=4)
        return im
