#!/usr/bin/env python3
"""ミックスの「配置図」（2026-12-19）。人間がミックスダウンの参考画像（楽器ごとに 左右・音の高さ・手前と奥 を球で示した図）を見せ、
「ミックスの決まりにする」と決めた。これからの曲は、どのパートにも 自分の場所（左右・高さ・奥行き）を決め、ほかのパートとぶつからないように並べる。

このファイルは、
  1. 測る … ステムごとに、左右の位置と広がり・鳴っている帯域（下〜上・まん中）・大きさ・手前か奥か を測る
  2. ぶつかりを見つける … 帯域が重なり、左右も近く、同じ時に鳴っているパートの組
  3. 図にする … 参考画像のように、横＝左右・縦＝音の高さ・球の大きさ＝大きさ・うすさ＝奥行き
をする。mix_engine.py の「配置」（9）が 1・2 を使って、ぶつかりを直す。

使い方: python3 tools/vt3/mix_map.py <曲.stems.json> <図.png> [--title 曲名] [--report 記録.txt]
"""
import json, sys, os, argparse, math, numpy as np, soundfile as sf
from scipy.signal import resample_poly

FMIN, FMAX = 30.0, 16000.0
# 名前（ステムの key → 日本語）。自作のシンセ（lead-kfb〜）は音色の名前から
NAMES = (("vocal", "歌"), ("drums", "ドラム"), ("bass", "ベース"), ("piano", "ピアノ"), ("guitar-kawaiiFx", "効果音の重ね"), ("guitar", "ギター"),
         ("BellPad", "ベルとパッド"), ("VoxPad", "声のパッド"), ("Sub", "サブベース"), ("DxBell", "ベルのフック"), ("Bell", "ベル"), ("LivePluck", "はじく和音"),
         ("Pluck", "はじく音"), ("Chord", "きらきら和音"), ("Bend", "曲がる和音"), ("LiveVox", "声のリード"), ("Fx", "効果音"), ("Pad", "パッド"), ("Lead", "リード"))
LABELS = {}                                                             # ステムの表（stems.json の names）から決めた名前
def jname(key):
    if key in LABELS: return LABELS[key]
    for a, b in NAMES:
        if a.lower() in key.lower(): return b
    return key

def measure(x, sr, hop_s=0.1, nfft=4096):
    """1本のステム（n×2）を測る。返す: 鳴っている割合・大きさ(dB)・左右(-1〜1)・広がり(0〜1)・帯域(下・まん中・上 Hz)・手前らしさ(0〜1)・鳴っている時の印"""
    if sr > 24000: x = resample_poly(x, 1, 2, axis=0).astype(np.float32); sr //= 2
    L, R = x[:, 0].astype(np.float64), x[:, 1].astype(np.float64); hop = int(sr * hop_s); n = len(L) // hop
    if n < 2: return None
    fl = lambda y: y[:n * hop].reshape(n, hop)
    l2, r2 = (fl(L) ** 2).mean(1), (fl(R) ** 2).mean(1); m2 = (fl((L + R) / 2) ** 2).mean(1); s2 = (fl((L - R) / 2) ** 2).mean(1)
    e = 10 * np.log10(l2 + r2 + 1e-12); top = e.max()
    act = e > max(top - 35, -75)
    if act.sum() < 3: return None
    w = 10 ** (e[act] / 10)
    pan = float(np.sum(w * (np.sqrt(r2[act]) - np.sqrt(l2[act])) / (np.sqrt(r2[act]) + np.sqrt(l2[act]) + 1e-12)) / w.sum())
    width = float(np.clip(np.sum(w * s2[act] / (m2[act] + s2[act] + 1e-12)) / w.sum() * 2, 0, 1))
    # 帯域: 鳴っている所から最大 400 コマを選んで平均のスペクトル
    idx = np.where(act)[0]; idx = idx[np.linspace(0, len(idx) - 1, min(400, len(idx))).astype(int)]
    mono = (L + R) / 2; win = np.hanning(nfft); spec = np.zeros(nfft // 2 + 1)
    for i in idx:
        a = i * hop; seg = mono[a:a + nfft]
        if len(seg) < nfft: seg = np.pad(seg, (0, nfft - len(seg)))
        spec += np.abs(np.fft.rfft(seg * win)) ** 2
    f = np.fft.rfftfreq(nfft, 1 / sr); ok = (f >= FMIN) & (f <= min(FMAX, sr / 2))
    p = spec[ok]; ff = f[ok]; c = np.cumsum(p) / (p.sum() + 1e-12)
    lo, mid, hi = (float(ff[np.searchsorted(c, q)]) for q in (0.1, 0.5, 0.9))
    cent = float(np.exp(np.sum(p * np.log(ff)) / (p.sum() + 1e-12)))
    # 手前らしさ: 音の頭がはっきりしている（山と平均の差）・高域が残っている ほど手前
    crest = float(np.percentile(e[act], 95) - np.median(e[act]))
    hf = float(10 * np.log10(p[ff > 4000].sum() / (p.sum() + 1e-12) + 1e-9))
    front = float(np.clip(0.5 * np.clip(crest / 12, 0, 1) + 0.5 * np.clip((hf + 30) / 22, 0, 1), 0, 1))
    return dict(active=float(act.mean()), level=float(10 * np.log10(np.mean(l2[act] + r2[act]) + 1e-12)), pan=pan, width=width,
                lo=lo, mid=mid, hi=hi, cent=cent, front=front, act=act)

def overlap(a, b):
    """2つのパートのぶつかり（0〜1）= 帯域の重なり（オクターブで）× 左右の近さ × 同じ時に鳴る割合"""
    la, ha, lb, hb = (math.log2(v) for v in (a["lo"], a["hi"], b["lo"], b["hi"]))
    band = max(0.0, min(ha, hb) - max(la, lb)) / max(0.5, min(ha - la, hb - lb))
    cm = abs(math.log2(a["cent"] / b["cent"]))                           # まん中の高さが 1 オクターブ以上ずれていれば軽い
    band *= max(0.0, 1 - cm / 1.5)
    near = max(0.0, 1 - abs(a["pan"] - b["pan"]) / (0.5 + 0.5 * (a["width"] + b["width"]) / 2 + 1e-9))
    n = min(len(a["act"]), len(b["act"])); both = float((a["act"][:n] & b["act"][:n]).mean()) / max(1e-9, min(a["active"], b["active"]))
    return float(np.clip(band, 0, 1) * near * min(1.0, both))

def collisions(meas, th=0.25):
    ks = [k for k in meas if meas[k]]; out = []
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            o = overlap(meas[ks[i]], meas[ks[j]])
            if o >= th: out.append((o, ks[i], ks[j]))
    return sorted(out, reverse=True)

COLS = [(120, 230, 140), (255, 120, 190), (110, 220, 255), (255, 190, 90), (190, 150, 255), (255, 235, 120), (150, 240, 210), (255, 150, 120), (140, 170, 255), (230, 230, 240)]
def draw(meas, out, title="", coll=()):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    W, H = 1600, 1200; X0, X1, Y0, Y1 = 220, 1480, 1020, 170
    font = lambda s, b=True: ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-" + ("Bold" if b else "Medium") + ".ttc", s)
    img = Image.new("RGB", (W, H), (8, 10, 22)); glow = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(img); g = ImageDraw.Draw(glow)
    fy = lambda f: Y0 + (Y1 - Y0) * (math.log(max(FMIN, min(FMAX, f))) - math.log(FMIN)) / (math.log(FMAX) - math.log(FMIN))
    fx = lambda p: (X0 + X1) / 2 + p * (X1 - X0) / 2
    for f_, lab in ((50, "50"), (100, "100"), (250, "250"), (500, "500"), (1000, "1k"), (2000, "2k"), (5000, "5k"), (10000, "10k")):
        d.line([(X0, fy(f_)), (X1, fy(f_))], fill=(40, 46, 80), width=1); d.text((X0 - 70, fy(f_) - 12), lab, font=font(20, False), fill=(110, 120, 160))
    for p in (-1, -0.5, 0, 0.5, 1): d.line([(fx(p), Y1), (fx(p), Y0)], fill=(40, 46, 80), width=1)
    d.rectangle([X0, Y1, X1, Y0], outline=(80, 90, 150), width=2)
    d.text((X0, Y0 + 20), "左 L", font=font(30), fill=(130, 140, 190)); d.text((X1 - 70, Y0 + 20), "右 R", font=font(30), fill=(130, 140, 190))
    d.text((40, Y1 - 10), "高い音", font=font(28), fill=(130, 140, 190)); d.text((40, Y0 - 30), "低い音", font=font(28), fill=(130, 140, 190))
    d.text((60, 40), "ミックスの配置図", font=font(30, False), fill=(180, 190, 230)); d.text((60, 80), title, font=font(52), fill=(255, 205, 110))
    d.text((W - 620, 60), "球が大きい＝大きい音　くっきり＝手前　うすい＝奥", font=font(22, False), fill=(150, 160, 200))
    order = sorted([k for k in meas if meas[k]], key=lambda k: meas[k]["front"])
    lv = [meas[k]["level"] for k in order]; lmax = max(lv) if lv else 0
    labels = []
    for i, k in enumerate(order):
        m = meas[k]; c = COLS[sum(map(ord, jname(k))) % len(COLS)] if k != "vocal" else (255, 210, 120)
        cx = fx(np.clip(m["pan"], -0.95, 0.95)); cy = fy(m["cent"]); yt, yb = fy(m["hi"]), fy(m["lo"])
        hw = 26 + 90 * m["width"]; a = 0.35 + 0.65 * m["front"]
        r = 18 + 42 * np.clip((m["level"] - lmax + 30) / 30, 0, 1)
        cc = tuple(int(v * a) for v in c)
        g.ellipse([cx - hw, yt, cx + hw, yb], fill=tuple(int(v * 0.35 * a) for v in c))
        g.ellipse([cx - r * 1.6, cy - r * 1.6, cx + r * 1.6, cy + r * 1.6], fill=tuple(int(v * 0.6 * a) for v in c))
        labels.append((cx, cy, r, cc, k))
    glow = glow.filter(ImageFilter.GaussianBlur(18)); img = Image.fromarray(np.clip(np.array(img, np.int32) + np.array(glow, np.int32), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)
    for _, a_, b_ in coll[:6]:
        pa = next(l for l in labels if l[4] == a_); pb = next(l for l in labels if l[4] == b_)
        d.line([(pa[0], pa[1]), (pb[0], pb[1])], fill=(255, 90, 90), width=3)
    for cx, cy, r, cc, k in labels: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=tuple(min(255, int(v * 1.25 + 40)) for v in cc))
    boxes = []                                                          # 名前の札は、重ならない所へずらす（線で球とつなぐ）
    for cx, cy, r, cc, k in sorted(labels, key=lambda l: -l[2]):
        t = jname(k); bb = d.textbbox((0, 0), t, font=font(26)); tw = bb[2] - bb[0] + 24; th = 38
        for dx, dy in [(0, -r - 46), (r + 14 + tw / 2, -th / 2), (-r - 14 - tw / 2, -th / 2), (0, r + 8), (r + tw / 2, -r - 40), (-r - tw / 2, -r - 40), (0, -r - 90), (0, r + 52), (r + tw / 2 + 20, 30), (-r - tw / 2 - 20, 30)]:
            x0, y0 = cx + dx - tw / 2, cy + dy
            if not any(x0 < b_[2] and x0 + tw > b_[0] and y0 < b_[3] and y0 + th > b_[1] for b_ in boxes): break
        boxes.append((x0, y0, x0 + tw, y0 + th))
        if dy not in (-r - 46,): d.line([(cx, cy), (x0 + tw / 2, y0 + th / 2)], fill=cc, width=2)
        d.rounded_rectangle([x0, y0, x0 + tw, y0 + th], 8, fill=(25, 28, 50), outline=cc, width=2)
        d.text((x0 + 12, y0 + 2), t, font=font(26), fill=(240, 240, 250))
    if coll:
        d.text((60, H - 80), "赤い線＝帯域・左右・鳴る時が重なってぶつかっている組: " + "、".join(f"{jname(a)}×{jname(b)}" for _, a, b in coll[:4]), font=font(22, False), fill=(255, 150, 150))
    img.save(out)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("manifest"); ap.add_argument("out"); ap.add_argument("--title", default=""); ap.add_argument("--report")
    a = ap.parse_args(); man = json.load(open(a.manifest)); meas = {}
    items = [(s["key"], s["wav"]) for s in man["stems"]] + ([("vocal", man["vocal"]["wav"])] if man.get("vocal") and os.path.exists(man["vocal"]["wav"]) else [])
    import re
    for s_ in man["stems"]:
        if s_["key"].split("-")[0] in ("lead", "pad", "fx") and s_.get("names"):
            LABELS[s_["key"]] = re.sub(r"[0-9０-９]+$", "", s_["names"][0]).strip()
    for k, w in items:
        x, sr = sf.read(w, dtype="float32", always_2d=True); meas[k] = measure(x, sr)
    co = collisions(meas); draw(meas, a.out, a.title, co); lines = []
    for k, m in meas.items():
        if m: lines.append(f"{jname(k):10} 左右 {m['pan']:+.2f} 広がり {m['width']:.2f}  帯域 {m['lo']:.0f}〜{m['hi']:.0f}Hz（まん中 {m['cent']:.0f}）  大きさ {m['level']:.1f}dB  手前らしさ {m['front']:.2f}  鳴る割合 {m['active']:.2f}")
    lines += [f"ぶつかり {o:.2f}: {jname(x)} × {jname(y)}" for o, x, y in co]
    print("\n".join(lines))
    if a.report: open(a.report, "w").write("\n".join(lines) + "\n")

if __name__ == "__main__": main()
