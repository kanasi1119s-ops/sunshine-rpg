"""cc_mv.py の「物語の計器」。1つの関数が1つの枠の中を描く。g(im, d, box, X)
X には今の時刻（t・n・拍・場面）と、曲の音から作った合図（KICK・SNARE・主旋律・こたえる音・とくべつな音・つぶれた音）が入っている"""
import math
import numpy as np
from PIL import Image, ImageDraw

def inner(b): return b[0] + 20, b[1] + 44, b[2] - 20, b[3] - 16
def txt(d, X, xy, s, size=15, col=None, bold=False, anchor="la"):
    d.text(xy, s, font=X.f(X.MONOB if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", size), fill=col or X.P["ink"], anchor=anchor)
def big(d, X, xy, s, size=44, col=None, anchor="la"): d.text(xy, s, font=X.f(X.MONOB, size), fill=col or X.P["acc"], anchor=anchor)
def secidx(X, name):
    return X.NM.index(name) if name in X.NM else -1
def after(X, name): i = secidx(X, name); return i >= 0 and X.si >= i

# ======================= CC06 雨の日の金魚 =======================
def bowl(im, d, b, X):
    P = X.P; x0, y0, x1, y1 = inner(b); cx = (x0 + x1) / 2; R = min(x1 - x0, y1 - y0 - 30) / 2 - 4; cy = y0 + R + 4; wl = cy - R * 0.5; t = X.t
    wat = Image.new("L", im.size, 0); wd = ImageDraw.Draw(wat); wd.ellipse((cx - R, cy - R, cx + R, cy + R), fill=255); wd.rectangle((0, 0, im.size[0], wl + 3 * math.sin(t * 2)), fill=0)
    im.paste(Image.new("RGB", im.size, X.lerp(P["soft"], (250, 190, 80), 0.25 * float(X.WARM[X.n]))), (0, 0), wat)
    r_ = np.random.default_rng(5)
    for q in range(60):
        gx = cx + r_.uniform(-0.8, 0.8) * R; gy = cy + R * 0.78 + r_.uniform(-0.12, 0.1) * R
        if (gx - cx) ** 2 + (gy - cy) ** 2 < (R - 8) ** 2: rr = r_.uniform(4, 9); d.ellipse((gx - rr, gy - rr * 0.7, gx + rr, gy + rr * 0.7), fill=X.PAL[q % 8])
    for q in range(3):
        bx = cx - 70 + q * 55; sway = 10 * math.sin(t * 1.3 + q)
        d.line([(bx + sway * (k / 6) ** 2 + 5 * math.sin(k + t), cy + R * 0.75 - k * 18) for k in range(7)], fill=(110, 170, 120), width=6)
    fx = cx + 0.5 * R * math.sin(2 * math.pi * t / 13.0); fc = 1 if math.cos(2 * math.pi * t / 13.0) > 0 else -1
    fy = wl + 30 + (R * 1.25) * (1 - (min(X.PHI, max(X.PLO, X.PSM[X.n])) - X.PLO) / max(1, X.PHI - X.PLO)) * 0.85
    fish(d, fx, fy, 26, fc, math.sin(2 * math.pi * X.beat), P["hot"], P["ink"], X)
    k = X.count(X.SPV2, t) if hasattr(X, "SPV2") else 0
    for j in range(max(0, k - 8), k):
        age = t - X.SPV2[j]
        if age < 2.2:
            for e in range(3):
                by = fy - 10 - age * 70 - e * 16; bx = fx + fc * 30 + 5 * math.sin(age * 6 + e)
                if by > wl: rb = 3 + e * 1.5 + age; d.ellipse((bx - rb, by - rb, bx + rb, by + rb), outline=(255, 255, 255, 230), width=2)
    rings(d, X, cx, wl, R * 0.4, 2, P["acc"], R * 0.8)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=P["acc"], width=4); d.arc((cx - R + 16, cy - R + 16, cx + R - 16, cy + R - 16), 200, 250, fill=(255, 255, 255), width=6)
    d.rectangle((cx - R * 0.62, cy - R * 0.93 - 6, cx + R * 0.62, cy - R * 0.93 + 4), fill=P["card"]); d.ellipse((cx - R * 0.62, cy - R * 0.93 - 12, cx + R * 0.62, cy - R * 0.93 + 8), outline=P["acc"], width=3)
    txt(d, X, (b[0] + 24, b[3] - 30), f"DEPTH {(fy - wl) / (cy + R - wl) * 24:4.1f} cm  NOTE {X.PCN[int(X.PIT[X.n]) % 12]}")
def fish(d, x, y, s, fx, wag, col, ink, X):
    body = [(x + fx * s * math.cos(a), y + s * 0.5 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 28)]
    tail = [(x - fx * s * 0.85, y), (x - fx * s * 1.7, y - s * (0.55 + 0.2 * wag)), (x - fx * s * 1.45, y), (x - fx * s * 1.7, y + s * (0.55 - 0.2 * wag))]
    d.polygon(tail, fill=X.lerp(col, (255, 255, 255), 0.25), outline=X.lerp(col, ink, 0.3)); d.polygon(body, fill=col, outline=X.lerp(col, ink, 0.3))
    d.polygon([(x - fx * s * 0.1, y - s * 0.42), (x - fx * s * 0.55, y - s * 0.85), (x - fx * s * 0.6, y - s * 0.35)], fill=X.lerp(col, (255, 255, 255), 0.3))
    d.ellipse((x + fx * s * 0.55 - 4, y - s * 0.18 - 4, x + fx * s * 0.55 + 4, y - s * 0.18 + 4), fill=ink)
def rings(d, X, cx, cy, sx, sy, col, maxr):
    """とくべつな音（水の輪など）: 1音が3つの輪になって広がる"""
    k = X.count(X.SPV, X.t)
    for j in range(max(0, k - 6), k):
        for e in range(3):
            age = X.t - X.SPV[j] - e * X.BP / 3
            if 0 <= age < 1.6:
                r = maxr * (age / 1.6) ** 0.6; a = int(220 * (1 - age / 1.6) * (1 - 0.25 * e)); rx = np.random.default_rng(j * 7 + 3)
                ox = rx.uniform(-1, 1) * sx; oy = rx.uniform(-1, 1) * sy; d.ellipse((cx + ox - r, cy + oy - r * 0.32, cx + ox + r, cy + oy + r * 0.32), outline=col + (a,), width=2)
def gauge(im, d, b, X):
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; gx0, gx1 = x0 + 20, x0 + 90; lvg = float(X.FXCUM[X.n]); rv = float(X.FXL[X.n])
    d.rectangle((gx0, y0 + 6, gx1, y1 - 6), outline=P["acc"], width=3); top = y1 - 9 - (y1 - y0 - 18) * lvg * 0.92
    d.rectangle((gx0 + 3, top, gx1 - 3, y1 - 9), fill=X.lerp(P["soft"], P["acc"], 0.35))
    for q in range(11):
        yy = y1 - 9 - (y1 - y0 - 18) * 0.92 * q / 10; d.line((gx1, yy, gx1 + (14 if q % 5 == 0 else 7), yy), fill=P["sub"], width=2)
        if q % 5 == 0: txt(d, X, (gx1 + 18, yy - 7), f"{int(38 * q / 10)}", 12, P["sub"])
    if rv > 0.05: ph = (t * 3) % 1; d.ellipse((gx0 + 35 - 20 * ph, top - 4 * ph, gx0 + 35 + 20 * ph, top + 4 * ph), outline=(255, 255, 255, int(255 * (1 - ph))), width=2)
    rx = x0 + 150; big(d, X, (rx, y0 + 10), f"{rv * 24:4.1f}", 50); txt(d, X, (rx + 4, y0 + 68), "mm/h  NOW", 15, P["sub"])
    big(d, X, (rx, y0 + 100), f"{38 * lvg:5.1f} mm", 24, P["ink"]); txt(d, X, (rx + 4, y0 + 130), "TOTAL", 15, P["sub"])
    pts = [(rx + (x1 - rx) * q / 59, y1 - 4 - 34 * float(X.FXL[max(0, X.n - (59 - q) * 4)])) for q in range(60)]; d.line(pts, fill=P["hot"], width=2)
WXK = {}
def wx_icon(d, cx, cy, s, kind, col, sun, X):
    P = X.P
    if kind in ("sun", "sun_cloud"):
        sx, sy = (cx, cy) if kind == "sun" else (cx + s * 0.25, cy - s * 0.22)
        for q in range(8): a = q * math.pi / 4; d.line((sx + s * 0.3 * math.cos(a), sy + s * 0.3 * math.sin(a), sx + s * 0.44 * math.cos(a), sy + s * 0.44 * math.sin(a)), fill=sun, width=2)
        d.ellipse((sx - s * 0.2, sy - s * 0.2, sx + s * 0.2, sy + s * 0.2), fill=sun)
        if kind == "sun": return
    cy2 = cy - s * 0.08 if kind != "sun_cloud" else cy + s * 0.05
    for (ox, oy, r) in ((-0.2, 0.04, 0.17), (0.02, -0.08, 0.22), (0.22, 0.04, 0.16)): d.ellipse((cx + (ox - r) * s, cy2 + (oy - r) * s, cx + (ox + r) * s, cy2 + (oy + r) * s), fill=col)
    d.rectangle((cx - 0.2 * s, cy2, cx + 0.22 * s, cy2 + 0.2 * s), fill=col)
    if kind in ("drizzle", "rain", "heavy", "thunder"):
        k = {"drizzle": 2, "rain": 3, "heavy": 5, "thunder": 2}[kind]
        for q in range(k): x = cx - 0.2 * s + q * 0.4 * s / max(1, k - 1); d.line((x, cy2 + 0.28 * s, x - 0.06 * s, cy2 + 0.44 * s), fill=P["acc"], width=2)
    if kind == "thunder":
        d.polygon([(cx + 0.06 * s, cy2 + 0.18 * s), (cx - 0.06 * s, cy2 + 0.36 * s), (cx + 0.02 * s, cy2 + 0.36 * s), (cx - 0.04 * s, cy2 + 0.52 * s), (cx + 0.14 * s, cy2 + 0.3 * s), (cx + 0.05 * s, cy2 + 0.3 * s)], fill=P["flash"])
def forecast(im, d, b, X):
    P = X.P; x0, y0, x1, y1 = inner(b); n = len(X.NM); cols = 7; cw = (x1 - x0) / cols; rows = math.ceil(n / cols); rh = min(72, (y1 - y0 - 24) / rows)
    for j in range(n):
        rw, cl = divmod(j, cols); xx = x0 + cl * cw; yy = y0 + rw * rh; cur = j == X.si; past = j < X.si
        d.rectangle((xx + 2, yy, xx + cw - 2, yy + rh - 6), fill=X.lerp(P["card"], P["soft"], 0.6) if past else P["card"], outline=P["hot"] if cur else P["line"], width=3 if cur else 1)
        ic = X.lerp(P["sub"], P["ink"], 0.3) if (past or cur) else P["line"]
        wx_icon(d, xx + cw / 2, yy + rh * 0.42, (rh - 10) * 0.62 * (1 + (0.1 * math.sin(X.t * 6) if cur else 0)), X.C["gp"]["wx"].get(X.NM[j], "rain"), ic, (250, 190, 80) if (past or cur) else (250, 225, 190), X)
        txt(d, X, (xx + cw / 2, yy + rh - 20), f"{j + 1:02d}", 11, P["hot"] if cur else P["sub"], anchor="ma")
    rv = float(X.FXL[X.n]); wk = float(X.WARM[X.n])
    txt(d, X, (b[0] + 24, b[3] - 30), f"CLOUD {int(96 - 70 * wk):3d}%  HUMID {int(62 + 30 * rv):2d}%  WIND {1.2 + 4 * rv:3.1f}m/s", 12)

# ======================= CC03 シャボン玉の通学路 =======================
def soapwand(im, d, b, X):
    """ストローからシャボン玉: 主旋律の音1つ＝泡1つ。スネアで一番古い泡がはじける"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; sx, sy = x0 + 30, y1 - 30
    d.line((sx, sy, sx + 60, sy - 40), fill=P["acc"], width=6); d.ellipse((sx + 52, sy - 56, sx + 80, sy - 28), outline=P["acc"], width=4)
    k = X.count(X.EVM, t); cols = [(255, 160, 210), (150, 210, 255), (190, 245, 190), (255, 235, 150), (210, 180, 255)]
    pops = 0
    for j in range(max(0, k - 18), k):
        age = t - X.EVM[j]; r_ = np.random.default_rng(j)
        life = 1.2 + 2.5 * r_.random()
        if age > life: continue
        bx = sx + 70 + age * (x1 - sx - 90) / 3 * (0.6 + 0.6 * r_.random()) + 12 * math.sin(age * 3 + j); by = sy - 40 - age * (y1 - y0) * 0.28 * (0.5 + r_.random())
        rr = 8 + 18 * r_.random() + 4 * age; c = cols[j % 5]
        if by - rr < y0 or bx + rr > x1: continue
        if life - age < 0.12:
            for q in range(8): a = q * math.pi / 4; d.line((bx + rr * math.cos(a), by + rr * math.sin(a), bx + (rr + 9) * math.cos(a), by + (rr + 9) * math.sin(a)), fill=c, width=3)
            pops += 1; continue
        d.ellipse((bx - rr, by - rr, bx + rr, by + rr), fill=c + (50,), outline=c, width=3); d.arc((bx - rr * 0.7, by - rr * 0.7, bx + rr * 0.2, by + rr * 0.2), 200, 250, fill=(255, 255, 255), width=3)
    txt(d, X, (b[0] + 24, b[3] - 30), f"BUBBLES {k:04d}   POP {X.count(X.SNARE, t):04d}")
def schoolclock(im, d, b, X):
    """登校の時計: 7:58 から 8:30 まで。遅刻寸前は赤く光る"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 10; R = min(x1 - x0, y1 - y0 - 30) / 2 - 6
    mins = 7 * 60 + 58 + 32 * (t / X.DUR) ** 1.3; late = X.nm in X.C["gp"].get("late", ())
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=X.lerp(P["card"], P["hot"], 0.25 if late and int(X.beat * 2) % 2 else 0), outline=P["acc"], width=5)
    for q in range(60):
        a = q * math.pi / 30 - math.pi / 2; l = 12 if q % 5 == 0 else 5; d.line((cx + (R - 6) * math.cos(a), cy + (R - 6) * math.sin(a), cx + (R - 6 - l) * math.cos(a), cy + (R - 6 - l) * math.sin(a)), fill=P["ink"], width=3 if q % 5 == 0 else 1)
    ah = (mins / 60 % 12) * math.pi / 6 - math.pi / 2; am = (mins % 60) * math.pi / 30 - math.pi / 2; asec = (t * 6 % 60) * math.pi / 30 - math.pi / 2
    d.line((cx, cy, cx + R * 0.5 * math.cos(ah), cy + R * 0.5 * math.sin(ah)), fill=P["ink"], width=7); d.line((cx, cy, cx + R * 0.78 * math.cos(am), cy + R * 0.78 * math.sin(am)), fill=P["ink"], width=4)
    d.line((cx, cy, cx + R * 0.85 * math.cos(asec), cy + R * 0.85 * math.sin(asec)), fill=P["hot"], width=2); d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=P["hot"])
    a8 = (30) * math.pi / 30 - math.pi / 2; d.pieslice((cx - R + 4, cy - R + 4, cx + R - 4, cy + R - 4), math.degrees(a8) - 2, math.degrees(a8) + 2, fill=P["hot"])
    txt(d, X, (b[0] + 24, b[3] - 30), f"{int(mins // 60):02d}:{int(mins % 60):02d}  " + ("LATE!?" if late else "BELL 08:30"), 15, P["hot"] if late else P["ink"], True)
def signal(im, d, b, X):
    """信号: 場面ごとに 青・黄・赤。信号の場面は赤で止まる"""
    P = X.P; x0, y0, x1, y1 = inner(b); st = X.C["gp"]["sig"].get(X.nm, "g"); r = min((x1 - x0 - 40) / 6.6, (y1 - y0 - 40) / 2.4)
    bx0 = (x0 + x1) / 2 - r * 3.3; d.rounded_rectangle((bx0, y0 + 6, bx0 + r * 6.6, y0 + 6 + r * 2.4), 20, fill=(48, 52, 60))
    for q, (key, col) in enumerate((("g", (60, 200, 130)), ("y", (250, 200, 60)), ("r", (240, 70, 70)))):
        cx = bx0 + r * 1.1 + q * r * 2.2; cy = y0 + 6 + r * 1.2; on = st == key
        if on and key == "y" and int(X.beat * 2) % 2: on = False
        d.ellipse((cx - r * 0.85, cy - r * 0.85, cx + r * 0.85, cy + r * 0.85), fill=col if on else X.lerp((48, 52, 60), col, 0.18))
    walk = {"g": "WALK →", "y": "HURRY", "r": "STOP"}[st]; big(d, X, ((x0 + x1) / 2, y1 - 64), walk, 30, P["ink"], anchor="ma")
    txt(d, X, (b[0] + 24, b[3] - 30), f"CROSSING {X.si + 1:02d}  STEP {X.count(X.KICK, X.t):04d}")

# ======================= CC04 ぬいぐるみの夜会 =======================
def windkey(im, d, b, X):
    """ねじまき: ねじまきの音1つで1/8まわる。ねじが切れる場面で止まり、また巻かれる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = (x0 + x1) / 2, y0 + (y1 - y0) * 0.42; R = min(x1 - x0, y1 - y0) * 0.26
    k = X.count(X.SPV, t); last = X.SPV[k - 1] if k else -9; ang = (k - math.exp(-(t - last) / 0.1)) * math.pi / 4
    stop = X.nm in X.C["gp"].get("stop", ())
    if stop: ang += 0.3 * math.sin(t * 20) * math.exp(-X.since * 2)
    for side in (-1, 1):
        pts = [(cx + side * R * 0.25 * math.cos(ang), cy - R * 0.25 * math.sin(ang) * 0.3)]
        lx = cx + side * R * math.cos(ang); ly = cy + R * 0.35 * math.sin(ang) * side
        d.ellipse((lx - R * 0.55, ly - R * 0.45, lx + R * 0.55, ly + R * 0.45), fill=X.lerp(P["card"], (210, 170, 90), 0.8), outline=(140, 100, 40), width=4)
        d.ellipse((lx - R * 0.2, ly - R * 0.17, lx + R * 0.2, ly + R * 0.17), fill=P["card"], outline=(140, 100, 40), width=3)
    d.rectangle((cx - 8, cy - 8, cx + 8, y1 - 40), fill=(170, 130, 60)); d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=(190, 150, 70), outline=(140, 100, 40), width=3)
    tension = max(0.0, 1 - ((t - last) / 6.0)) if not stop else 0.0
    d.rectangle((x0 + 10, y1 - 30, x1 - 10, y1 - 16), outline=P["line"]); d.rectangle((x0 + 12, y1 - 28, x0 + 12 + (x1 - x0 - 24) * tension, y1 - 18), fill=P["hot"])
    txt(d, X, (b[0] + 24, b[3] - 30), ("RUN DOWN..." if stop else f"TURNS {k / 8:5.2f}") + f"   TENSION {int(tension * 100):3d}%", 13, P["hot"] if stop else P["ink"])
def waltz6(im, d, b, X):
    """8分の6（12）: 6つの足あとが拍で光る。ワルツの円"""
    P = X.P; x0, y0, x1, y1 = inner(b); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 8; R = min(x1 - x0, y1 - y0 - 20) / 2 - 18; bi = X.bi; nb = X.BEATS
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=P["line"], width=2)
    for q in range(nb):
        a = 2 * math.pi * q / nb - math.pi / 2; px = cx + R * math.cos(a); py = cy + R * math.sin(a); on = int(bi) == q; acc = q % 3 == 0
        rr = (16 if acc else 10) * (1.35 if on else 1); c = P["hot"] if on else (P["acc"] if acc else P["soft"])
        d.ellipse((px - rr, py - rr * 1.3, px + rr, py + rr * 1.3), fill=c); d.ellipse((px - rr * 0.5, py - rr * 2.0, px + rr * 0.5, py - rr * 1.3), fill=c)
    a = 2 * math.pi * (bi / nb) - math.pi / 2; d.line((cx, cy, cx + R * 0.8 * math.cos(a), cy + R * 0.8 * math.sin(a)), fill=P["ink"], width=3)
    big(d, X, (cx, cy - 18), f"{int(bi) + 1}", 36, P["ink"], anchor="ma")
    txt(d, X, (b[0] + 24, b[3] - 30), f"1-2-3 4-5-6   BAR {X.bar + 1:03d}")
def nightsky(im, d, b, X):
    """0時から夜明けまで: 空の色が変わり、月が窓をよこぎる"""
    P = X.P; x0, y0, x1, y1 = inner(b); u = X.t / X.DUR
    top = X.lerp((20, 22, 60), (250, 200, 170), max(0, u - 0.82) / 0.18); bot = X.lerp((60, 50, 110), (255, 230, 200), max(0, u - 0.8) / 0.2)
    for yy in range(int(y0), int(y1 - 30), 3): d.rectangle((x0, yy, x1, yy + 3), fill=X.lerp(top, bot, (yy - y0) / (y1 - 30 - y0)))
    mx = x1 - (x1 - x0) * u; my = y0 + 40 + 50 * math.sin(math.pi * u) * -1 + 40; d.ellipse((mx - 26, my - 26, mx + 26, my + 26), fill=(255, 245, 210)); d.ellipse((mx - 14, my - 30, mx + 34, my + 18), fill=X.lerp(top, bot, 0.2))
    r_ = np.random.default_rng(4)
    for q in range(40):
        sx = r_.uniform(x0, x1); sy = r_.uniform(y0, y1 - 60); a = max(0, 1 - u * 1.1) * (0.5 + 0.5 * math.sin(X.t * 2 + q))
        d.point((sx, sy), fill=(255, 255, 255, int(255 * a)))
    d.rectangle((x0, y1 - 70, x1, y1 - 30), fill=(70, 50, 40)); d.rectangle((x0, y1 - 76, x1, y1 - 70), fill=(110, 80, 60))
    for q in range(5):
        hx = x0 + 20 + q * (x1 - x0 - 40) / 4; hop = 6 * max(0, math.sin(math.pi * (X.beat + q) / 3)) if u < 0.93 else 0
        d.ellipse((hx - 12, y1 - 100 - hop, hx + 12, y1 - 76 - hop), fill=X.PAL[(q + 2) % 8]); d.ellipse((hx - 12, y1 - 110 - hop, hx - 4, y1 - 98 - hop), fill=X.PAL[(q + 2) % 8]); d.ellipse((hx + 4, y1 - 110 - hop, hx + 12, y1 - 98 - hop), fill=X.PAL[(q + 2) % 8])
    hh = 0 + 6 * u; txt(d, X, (b[0] + 24, b[3] - 30), f"{int(hh):02d}:{int(hh % 1 * 60):02d} AM   " + ("DAWN" if u > 0.86 else "BALL"))

# ======================= CC05 いちごミルク・ハイパー =======================
def milk(im, d, b, X):
    """いちごミルク3本: 1本ずつ減る。ストローの泡は主旋律"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; drank = X.C["gp"]["drink"]                   # 3本それぞれの「飲みはじめ・飲み終わり」の秒
    gw = (x1 - x0 - 40) / 3
    for q, (s0, s1) in enumerate(drank):
        gx = x0 + 10 + q * (gw + 10); gt = y0 + 40; gb = y1 - 30; lvl = 1 - min(1, max(0, (t - s0) / max(1, s1 - s0)))
        d.polygon([(gx, gt), (gx + gw, gt), (gx + gw - 10, gb), (gx + 10, gb)], outline=P["acc"], fill=P["card"])
        top = gb - (gb - gt - 10) * lvl; d.polygon([(gx + 10 * (1 - (top - gt) / (gb - gt)) + 1, top), (gx + gw - 10 * (1 - (top - gt) / (gb - gt)) - 1, top), (gx + gw - 11, gb - 1), (gx + 11, gb - 1)], fill=(255, 176, 196))
        drinking = s0 <= t < s1
        sx = gx + gw * 0.62; d.line((sx, gt - 36, sx + 6, gb - 10), fill=P["hot"] if drinking else P["line"], width=6)
        if drinking:
            k = X.count(X.EVM, t)
            for j in range(max(0, k - 5), k):
                age = t - X.EVM[j]
                if age < 0.6: by = gb - 14 - age * (gb - top); d.ellipse((sx - 4, by - 4, sx + 8, by + 8), outline=(255, 255, 255), width=2)
        txt(d, X, (gx + gw / 2, gb + 4), f"No.{q + 1}", 12, P["hot"] if drinking else P["sub"], anchor="ma")
    tot = sum(min(1, max(0, (t - s0) / max(1, s1 - s0))) for s0, s1 in drank)
    txt(d, X, (b[0] + 24, b[3] - 30), f"DRANK {tot * 200:5.0f} ml / 600")
def sweet(im, d, b, X):
    """甘さのドーナツ: 曲が進むほど甘く、ドロップで一気に上がる"""
    P = X.P; x0, y0, x1, y1 = inner(b); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 8; R = min(x1 - x0, y1 - y0 - 30) / 2 - 6
    v = min(1.0, float(X.FXCUM[X.n]) * 1.02); w = R * 0.34
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=P["grid"]); d.pieslice((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * v, fill=P["hot"])
    d.ellipse((cx - R + w, cy - R + w, cx + R - w, cy + R - w), fill=P["card"])
    r_ = np.random.default_rng(3)
    for q in range(26):
        a = r_.uniform(-90, -90 + 360 * v); rr = r_.uniform(R - w + 6, R - 6); px = cx + rr * math.cos(math.radians(a)); py = cy + rr * math.sin(math.radians(a))
        d.line((px - 4, py, px + 4, py + 2), fill=[(255, 255, 255), (255, 230, 100), (140, 220, 255)][q % 3], width=3)
    big(d, X, (cx, cy - 22), f"{int(v * 100)}%", 34, P["hot"], anchor="ma"); txt(d, X, (cx, cy + 16), "SWEET", 13, P["sub"], anchor="ma")
    key = X.C["gp"]["keys"].get(X.nm); txt(d, X, (b[0] + 24, b[3] - 30), f"KEY {key or '--'}   SUGAR RUSH x{1 + X.si // 6}")
def battery(im, d, b, X):
    """電池: 曲の終わりへ向かってへる。電池がへる場面で点滅"""
    P = X.P; x0, y0, x1, y1 = inner(b); u = 1 - float(X.FXCUM[X.n]) * 0.9; low = X.nm in X.C["gp"].get("low", ())
    bx0, by0, bx1, by1 = x0 + 10, y0 + 30, x1 - 30, y1 - 60; d.rounded_rectangle((bx0, by0, bx1, by1), 10, outline=P["ink"], width=5); d.rectangle((bx1, (by0 + by1) / 2 - 16, bx1 + 14, (by0 + by1) / 2 + 16), fill=P["ink"])
    segs = 5; filled = math.ceil(u * segs)
    for q in range(segs):
        if q < filled and not (low and int(X.beat * 2) % 2 and q == filled - 1):
            c = (90, 210, 130) if u > 0.5 else (250, 200, 60) if u > 0.2 else (240, 80, 80)
            d.rectangle((bx0 + 10 + q * (bx1 - bx0 - 20) / segs, by0 + 10, bx0 + 4 + (q + 1) * (bx1 - bx0 - 20) / segs, by1 - 10), fill=c)
    big(d, X, (x0 + 10, y1 - 50), f"{int(u * 100):3d}%", 30, P["ink"]); txt(d, X, (b[0] + 24, b[3] - 30), "LOW BATTERY!" if low else "ENERGY", 15, P["hot"] if low else P["sub"])

# ======================= CC07 キャンディの歯車 =======================
def gear7(im, d, b, X):
    """7拍の歯車: 1拍で1/7まわる。7拍めの歯は欠けていて、そこで「カチン」"""
    P = X.P; x0, y0, x1, y1 = inner(b); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 8; R = min(x1 - x0, y1 - y0 - 30) / 2 - 10
    bf = X.beat; k = int(bf); fr = bf - k; ang = (k + min(1, fr / 0.25)) * 2 * math.pi / 7
    pts = []
    for q in range(7):
        a = ang + 2 * math.pi * q / 7; miss = q == 6
        for dd, rr in ((-0.18, R * 0.78), (-0.12, R if not miss else R * 0.78), (0.12, R if not miss else R * 0.78), (0.18, R * 0.78)):
            pts.append((cx + rr * math.cos(a + dd * 2 * math.pi / 7 * 2), cy + rr * math.sin(a + dd * 2 * math.pi / 7 * 2)))
    d.polygon(pts, fill=X.lerp(P["card"], P["hot"], 0.55), outline=P["ink"])
    for q in range(7):
        a = ang + 2 * math.pi * q / 7; d.line((cx, cy, cx + R * 0.7 * math.cos(a), cy + R * 0.7 * math.sin(a)), fill=[(255, 255, 255), (255, 210, 230)][q % 2], width=10)
    d.ellipse((cx - R * 0.25, cy - R * 0.25, cx + R * 0.25, cy + R * 0.25), fill=P["card"], outline=P["ink"], width=3)
    clink = int(X.bi) == 6
    d.polygon([(cx - 10, cy - R - 16), (cx + 10, cy - R - 16), (cx, cy - R + 2)], fill=P["flash"] if clink else P["ink"])
    if clink: big(d, X, (cx + R * 0.45, cy - R - 10), "CLINK!", 20, P["hot"])
    txt(d, X, (b[0] + 24, b[3] - 30), f"TOOTH {int(X.bi) + 1}/7   TURN {X.bar + 1:03d}")
def conveyor(im, d, b, X):
    """ベルトコンベア: 拍ごとに飴が1つ進む"""
    P = X.P; x0, y0, x1, y1 = inner(b); bf = X.beat; k = int(bf); fr = min(1, (bf - k) / 0.3); step = (x1 - x0) / 6
    by = (y0 + y1) / 2 + 10; d.rounded_rectangle((x0, by, x1, by + 26), 13, fill=(60, 64, 76))
    for q in range(14): xx = x0 + ((q * 30 + (k + fr) * step) % (x1 - x0)); d.line((xx, by + 4, xx, by + 22), fill=(110, 116, 130), width=2)
    cols = [(255, 120, 160), (120, 200, 255), (255, 210, 90), (150, 230, 160), (200, 150, 255)]
    for q in range(-1, 7):
        xx = x0 + (q + fr) * step; c = cols[(k - q) % 5]
        if x0 - 20 < xx < x1 + 20 and x0 < xx < x1:
            d.ellipse((xx - 18, by - 34, xx + 18, by - 2), fill=c, outline=P["ink"], width=2); d.polygon([(xx - 18, by - 18), (xx - 30, by - 28), (xx - 30, by - 8)], fill=c); d.polygon([(xx + 18, by - 18), (xx + 30, by - 28), (xx + 30, by - 8)], fill=c)
    txt(d, X, (b[0] + 24, b[3] - 30), f"CANDY {k:05d}   {60 / X.BP:5.1f} PER MIN")
def lamps(im, d, b, X):
    """拍のランプ: 7拍（2・2・3）。区切りの頭は大きく"""
    P = X.P; x0, y0, x1, y1 = inner(b); nb = X.BEATS; cw = (x1 - x0) / nb; heads = X.C["gp"].get("heads", (0,))
    for q in range(nb):
        cx = x0 + (q + 0.5) * cw; on = int(X.bi) == q; hd = q in heads; r = cw * (0.36 if hd else 0.26)
        c = P["hot"] if on else (P["acc"] if hd else P["soft"]); d.ellipse((cx - r, (y0 + y1) / 2 - r - 10, cx + r, (y0 + y1) / 2 + r - 10), fill=c, outline=P["line"])
        txt(d, X, (cx, (y0 + y1) / 2 + r), str(q + 1), 12, P["sub"], anchor="ma")
    txt(d, X, (b[0] + 24, b[3] - 30), X.C["gp"].get("meter", "7/4"))

# ======================= CC08 ひみつの交換日記 =======================
def diary(im, d, b, X):
    """日記のページ: 主旋律（ギター）と こたえる音（電子ピアノ）が、1音ずつ文字を書く。返事がきたら色が変わる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t
    d.rectangle((x0, y0, x1, y1 - 20), fill=(255, 252, 240), outline=P["line"]); d.line((x0 + 34, y0, x0 + 34, y1 - 20), fill=P["hot"], width=2)
    rows = int((y1 - 20 - y0 - 20) / 26)
    for q in range(rows): d.line((x0 + 6, y0 + 30 + q * 26, x1 - 6, y0 + 30 + q * 26), fill=(200, 215, 235))
    km = X.count(X.EVM, t); ka = X.count(X.EVA, t); tot = km + ka; per = 22; page_n = tot // (rows * per); pos = tot % (rows * per)
    r_ = np.random.default_rng(page_n)
    for q in range(pos):
        row, colq = divmod(q, per); xx = x0 + 42 + colq * (x1 - x0 - 50) / per; yy = y0 + 30 + row * 26 - 4
        c = P["hot"] if r_.random() < km / max(1, tot) else P["ans"]; hh = r_.uniform(4, 12)
        d.line((xx, yy, xx + (x1 - x0 - 50) / per - 3, yy - hh * 0.4), fill=c, width=3)
    if X.nm in X.C["gp"].get("secret", ()): d.rectangle((x0 + 40, y0 + 40, x1 - 10, y0 + 120), fill=P["ink"]); big(d, X, ((x0 + x1) / 2, y0 + 64), "SECRET", 26, (255, 255, 255), anchor="ma")
    txt(d, X, (b[0] + 24, b[3] - 30), f"PAGE {page_n + 1:02d}   ME {km:04d} / YOU {ka:04d}", 13)
def ecg(im, d, b, X):
    """どきどき: キックが心臓の音。どきどきの場面は速く高く"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; span = 3.0; cy = (y0 + y1) / 2; pts = []; hot = X.nm in X.C["gp"].get("doki", ())
    for q in range(240):
        tt = t - span + span * q / 239; e = X.env(X.KICK, tt, 0.05); k = X.count(X.KICK, tt); dt = tt - X.KICK[k - 1] if k else 9
        v = 0
        if dt < 0.03: v = -dt / 0.03
        elif dt < 0.08: v = 2.6 * (1 - abs(dt - 0.055) / 0.025)
        elif dt < 0.12: v = -0.8 * (1 - abs(dt - 0.1) / 0.02)
        pts.append((x0 + (x1 - x0) * q / 239, cy - v * (y1 - y0) * (0.22 if hot else 0.14)))
    for q in range(0, int(x1 - x0), 24): d.line((x0 + q, y0, x0 + q, y1 - 30), fill=P["grid"])
    d.line(pts, fill=P["hot"], width=3); d.ellipse((pts[-1][0] - 5, pts[-1][1] - 5, pts[-1][0] + 5, pts[-1][1] + 5), fill=P["hot"])
    bpm = int(60 / X.BP * (1.3 if hot else 1.0) * (0.85 + 0.15 * float(X.RSM[X.col_at(t)])))
    big(d, X, (x1 - 6, y0 + 4), f"{bpm}", 30, P["hot"], anchor="ra")
    txt(d, X, (b[0] + 24, b[3] - 30), "DOKI DOKI!" if hot else "HEART RATE", 15, P["hot"] if hot else P["sub"])
def mailbox(im, d, b, X):
    """返事: 返事がきた場面で封筒が届く。待つ間は点が流れる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; got = [X.SEC_T[i] for i, n_ in enumerate(X.NM) if n_ in X.C["gp"]["reply"]]
    k = sum(1 for s in got if s <= t); last = max([s for s in got if s <= t], default=-99); age = t - last
    ex, ey = (x0 + x1) / 2, (y0 + y1) / 2 - 14; w = min(x1 - x0, 260) * 0.8; h = w * 0.6; drop = max(0, 1 - age / 0.6) * 120 if age < 0.6 else 0
    d.rectangle((ex - w / 2, ey - h / 2 - drop, ex + w / 2, ey + h / 2 - drop), fill=P["card"], outline=P["ink"], width=3)
    opn = age < 6
    if opn: d.polygon([(ex - w / 2, ey - h / 2 - drop), (ex, ey - h / 2 - h * 0.45 - drop), (ex + w / 2, ey - h / 2 - drop)], fill=(255, 240, 230), outline=P["ink"])
    else: d.line([(ex - w / 2, ey - h / 2), (ex, ey + h * 0.05), (ex + w / 2, ey - h / 2)], fill=P["ink"], width=3)
    d.ellipse((ex - 12, ey - 4 - drop, ex + 12, ey + 20 - drop), fill=P["hot"])
    if not opn:
        for q in range(3): a = (math.sin(t * 4 - q) + 1) / 2; d.ellipse((ex - 30 + q * 30 - 5, y1 - 54, ex - 30 + q * 30 + 5, y1 - 44), fill=X.lerp(P["grid"], P["acc"], a))
    txt(d, X, (b[0] + 24, b[3] - 30), f"REPLIES {k}   " + ("NEW!" if age < 6 else "WAITING"), 15, P["hot"] if age < 6 else P["ink"])

# ======================= CC09 わたあめ流星群 =======================
def meteors(im, d, b, X):
    """流れ星: グロッケン（星が降る）の音1つで星が1つ降る。わたあめの雲から"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t
    for yy in range(int(y0), int(y1 - 24), 4): d.rectangle((x0, yy, x1, yy + 4), fill=X.lerp((18, 20, 52), (70, 50, 110), (yy - y0) / (y1 - y0)))
    r_ = np.random.default_rng(9)
    for q in range(50): sx = r_.uniform(x0, x1); sy = r_.uniform(y0, y1 - 30); d.point((sx, sy), fill=(255, 255, 255, int(150 + 100 * math.sin(t * 3 + q))))
    for (ox, oy, rr) in ((0.3, 0.16, 34), (0.45, 0.12, 40), (0.6, 0.17, 32), (0.38, 0.22, 30), (0.53, 0.23, 30)):
        cx = x0 + ox * (x1 - x0); cy = y0 + oy * (y1 - y0) + 4 * math.sin(t + ox * 9); d.ellipse((cx - rr, cy - rr * 0.8, cx + rr, cy + rr * 0.8), fill=(255, 200, 225))
    k = X.count(X.SPV, t)
    for j in range(max(0, k - 10), k):
        age = t - X.SPV[j]; r2 = np.random.default_rng(j)
        if age < 1.4:
            sx = x0 + r2.uniform(0.25, 0.7) * (x1 - x0); sy = y0 + 0.25 * (y1 - y0); u = age / 1.4; ex = sx - 140 * u * r2.uniform(0.6, 1.4); ey = sy + (y1 - y0 - 60) * u * 0.8
            d.line((ex, ey, ex + 30 * (1 - u) + 14, ey - 50 * (1 - u) - 10), fill=(255, 250, 200, int(255 * (1 - u))), width=3); d.ellipse((ex - 4, ey - 4, ex + 4, ey + 4), fill=(255, 255, 230))
    big_ = X.nm in X.C["gp"].get("big", ())
    if big_:
        u = min(1, X.since / 3); ex = x1 - (x1 - x0) * u; ey = y0 + 40 + (y1 - y0 - 120) * u; Lb = min(160, x1 - ex, (ey - y0) / 0.5625); d.line((ex, ey, ex + Lb, ey - Lb * 0.5625), fill=(255, 230, 150), width=8); d.ellipse((ex - 12, ey - 12, ex + 12, ey + 12), fill=(255, 255, 230))
    txt(d, X, (b[0] + 24, b[3] - 30), f"METEORS {k:04d}" + ("   BIG ONE!" if big_ else ""), 15, P["hot"] if big_ else P["ink"])
def wishes(im, d, b, X):
    """願いごと: 流れ星3つで願いが1つかなう（星を3つためるメーター）"""
    P = X.P; x0, y0, x1, y1 = inner(b); k = X.count(X.SPV, X.t); w = k // 3; part = k % 3
    big(d, X, ((x0 + x1) / 2, y0 + 6), f"{w:03d}", 52, P["hot"], anchor="ma"); txt(d, X, ((x0 + x1) / 2, y0 + 66), "WISHES", 13, P["sub"], anchor="ma")
    for q in range(3):
        cx = (x0 + x1) / 2 + (q - 1) * 70; cy = y1 - 70; R = 24; on = q < part
        pts = [(cx + (R if i % 2 == 0 else R * 0.45) * math.cos(-math.pi / 2 + i * math.pi / 5), cy + (R if i % 2 == 0 else R * 0.45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
        d.polygon(pts, fill=(255, 215, 80) if on else P["grid"], outline=P["line"])
    txt(d, X, (b[0] + 24, b[3] - 30), "3 STARS = 1 WISH", 13)
def constellation(im, d, b, X):
    """星図: 主旋律の高さが星になり、線でつながっていく（2小節で消える）"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; span = 2 * X.BEATS * X.BP
    d.rectangle((x0, y0, x1, y1 - 24), fill=(24, 26, 60))
    pts = []
    for s_, e_, p_ in X.MAINN:
        if t - span < s_ <= t:
            u = (s_ - (t - span)) / span; xx = x0 + 10 + (x1 - x0 - 20) * u; yy = y1 - 34 - (y1 - y0 - 60) * (p_ - X.PLO) / max(1, X.PHI - X.PLO); pts.append((xx, yy, u))
    for i in range(1, len(pts)): d.line((pts[i - 1][0], pts[i - 1][1], pts[i][0], pts[i][1]), fill=(180, 190, 255, int(60 + 150 * pts[i][2])), width=2)
    for xx, yy, u in pts: r = 2 + 4 * u; d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 250, 220))
    txt(d, X, (b[0] + 24, b[3] - 30), f"STARS {len(pts):02d}   CHORD {X.chord_at(t)}", 13)

# ======================= CC10 ペンギンの非常ベル =======================
def bell(im, d, b, X):
    """非常ベル: サイレンが鳴ると打ち子が速くゆれ、音の輪が広がる。止めると静かに"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = (x0 + x1) / 2, y0 + (y1 - y0) * 0.42; R = min(x1 - x0, y1 - y0) * 0.3
    e = max(X.env(X.SPV, t, 0.5), 1.0 if X.note_at(X.SPN, t) is not None else 0.0); ring = (e > 0.05 or X.nm in X.C["gp"].get("ring", ())) and X.nm not in X.C["gp"].get("quiet", ()); e = max(e, 0.6 if ring else 0)
    for q in range(3):
        if ring:
            u = (t * 2 + q / 3) % 1; rr = R * (1.1 + 0.8 * u); d.arc((cx - rr, cy - rr, cx + rr, cy + rr), 200, 340, fill=P["hot"] + (int(200 * (1 - u)),), width=3)
    sh = 6 * math.sin(t * 60) * e if ring else 0
    d.ellipse((cx - R + sh, cy - R, cx + R + sh, cy + R), fill=(230, 60, 60), outline=P["ink"], width=4); d.ellipse((cx - R * 0.6 + sh, cy - R * 0.6, cx + R * 0.6 + sh, cy + R * 0.6), fill=(250, 110, 110))
    d.ellipse((cx - 8 + sh * 2, cy - 8, cx + 8 + sh * 2, cy + 8), fill=P["ink"]); d.rectangle((cx - R * 1.1, y1 - 50, cx + R * 1.1, y1 - 34), fill=P["ink"])
    txt(d, X, (b[0] + 24, b[3] - 30), "RINGING!!" if ring else "QUIET", 15, P["hot"] if ring else P["sub"], True)
def penguin_draw(d, x, y, s, step, P):
    d.ellipse((x - s * 0.5, y - s, x + s * 0.5, y + s * 0.2), fill=(30, 34, 44)); d.ellipse((x - s * 0.32, y - s * 0.72, x + s * 0.32, y + s * 0.12), fill=(255, 255, 255))
    d.ellipse((x - s * 0.36, y - s * 1.35, x + s * 0.36, y - s * 0.72), fill=(30, 34, 44)); d.ellipse((x - s * 0.18, y - s * 1.16, x - s * 0.06, y - s * 1.04), fill=(255, 255, 255))
    d.polygon([(x + s * 0.3, y - s * 1.06), (x + s * 0.55, y - s * 1.0), (x + s * 0.3, y - s * 0.95)], fill=(250, 180, 60))
    d.ellipse((x - s * 0.36 + step * s * 0.12, y + s * 0.1, x - s * 0.04 + step * s * 0.12, y + s * 0.26), fill=(250, 180, 60)); d.ellipse((x + s * 0.04 - step * s * 0.12, y + s * 0.1, x + s * 0.36 - step * s * 0.12, y + s * 0.26), fill=(250, 180, 60))
def penguins(im, d, b, X):
    """行進: 拍ごとに1歩。すべって転ぶ場面では先頭が転ぶ"""
    P = X.P; x0, y0, x1, y1 = inner(b); bf = X.beat; k = int(bf); fr = bf - k; s = min(36, (y1 - y0) * 0.28)
    d.rectangle((x0, y1 - 46, x1, y1 - 30), fill=(200, 230, 250)); fall = X.nm in X.C["gp"].get("fall", ())
    for q in range(5):
        xx = x0 + ((q * (x1 - x0) / 5 + (k + min(1, fr / 0.3)) * 10) % (x1 - x0 + 40)) - 20; yy = y1 - 50 - 6 * abs(math.sin(math.pi * bf)) * (q % 2)
        if x0 < xx < x1:
            if fall and q == 4: d.ellipse((xx - s, yy - s * 0.3, xx + s * 0.6, yy + 2), fill=(30, 34, 44)); continue
            penguin_draw(d, xx, yy, s, 1 if (k + q) % 2 else -1, P)
    txt(d, X, (b[0] + 24, b[3] - 30), f"STEPS {k:05d}" + ("   OOPS!" if fall else ""), 15, P["hot"] if fall else P["ink"])
def sirenwave(im, d, b, X):
    """サイレン: ぴーぽーの高さの線。こわれると線がぎざぎざ"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; span = 4.0; broken = X.nm in X.C["gp"].get("broken", ())
    pts = []; lo, hi = 999, 0
    for s_, e_, p_ in X.SPN: lo, hi = min(lo, p_), max(hi, p_)
    for q in range(200):
        tt = t - span + span * q / 199; p_ = X.note_at(X.SPN, tt); xx = x0 + (x1 - x0) * q / 199
        if p_ is None: pts.append(None); continue
        yy = y1 - 40 - (y1 - y0 - 70) * (p_ - lo) / max(1, hi - lo)
        if broken: yy += np.random.default_rng(q + int(t * 30)).uniform(-8, 8)
        pts.append((xx, yy))
    seg = []
    for p in pts + [None]:
        if p is None:
            if len(seg) > 1: d.line(seg, fill=(240, 70, 70), width=4)
            seg = []
        else: seg.append(p)
    for q in range(5): d.line((x0, y0 + q * (y1 - y0 - 30) / 4, x1, y0 + q * (y1 - y0 - 30) / 4), fill=P["grid"])
    txt(d, X, (b[0] + 24, b[3] - 30), "PEE-POH  " + ("BROKEN" if broken else f"x{X.count(X.SPV, t):04d}"), 15, P["hot"] if broken else P["ink"])

# ======================= CC11 楽譜から逃げた音符 =======================
def escapestaff(im, d, b, X):
    """五線: 主旋律の音符が並び、逃げる音符は上へ飛び出して画面の外へ"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; span = 2 * X.BEATS * X.BP; top = y0 + (y1 - y0) * 0.45; gap = 12
    for q in range(5): d.line((x0, top + q * gap, x1, top + q * gap), fill=P["ink"], width=2)
    d.text((x0 + 4, top - 22), "𝄞", font=X.f("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 64), fill=P["ink"])
    for s_, e_, p_ in X.MAINN:
        if t - span * 0.3 < s_ < t + span * 0.7:
            xx = x0 + 60 + (x1 - x0 - 70) * (s_ - (t - span * 0.3)) / span; yy = top + 4 * gap - (p_ - 64) * gap / 3.5
            on = s_ <= t < e_; d.ellipse((xx - 7, yy - 5, xx + 7, yy + 5), fill=P["hot"] if on else P["ink"]); d.line((xx + 6, yy, xx + 6, yy - 30), fill=P["ink"], width=2)
    k = X.count(X.SPV, t)
    for j in range(max(0, k - 8), k):
        age = t - X.SPV[j]
        if age < 1.8:
            r_ = np.random.default_rng(j); xx = x0 + 60 + r_.uniform(0, 1) * (x1 - x0 - 90) + 80 * age * (1 if j % 2 else -1); yy = top + 20 - 260 * age + 80 * age * age
            d.text((xx, yy), "♪", font=X.f("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 34), fill=P["ans"])
            d.text((xx + 22, yy - 12), "!", font=X.f(X.MONOB, 20), fill=P["hot"])
    txt(d, X, (b[0] + 24, b[3] - 30), f"ESCAPED {k:03d}", 15, P["hot"])
def keyboard(im, d, b, X):
    """鍵盤: 今鳴っている主旋律・こたえる音の鍵が光る"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; lo = 48; nw = 22; kw = (x1 - x0) / nw; ky0, ky1 = y0 + 20, y1 - 40
    whites = [0, 2, 4, 5, 7, 9, 11]; on = {}
    for lst, c in ((X.MAINN, P["hot"]), (X.ANSN, P["ans"])):
        p_ = X.note_at(lst, t)
        if p_ is not None:
            while p_ < lo: p_ += 12
            while p_ >= lo + 12 * (nw // 7) + 12: p_ -= 12
            on[p_] = c
    wi = 0; wpos = {}
    for m in range(lo, lo + 12 * 4):
        if m % 12 in whites:
            xx = x0 + wi * kw; wpos[m] = xx; d.rectangle((xx, ky0, xx + kw - 2, ky1), fill=on.get(m, P["card"]), outline=P["line"]); wi += 1
            if wi >= nw: break
    for m in range(lo, lo + 12 * 4):
        if m % 12 not in whites and m - 1 in wpos: xx = wpos[m - 1] + kw * 0.65; d.rectangle((xx, ky0, xx + kw * 0.7, ky0 + (ky1 - ky0) * 0.6), fill=on.get(m, P["ink"]))
    txt(d, X, (b[0] + 24, b[3] - 30), f"KEYS   CHORD {X.chord_at(t)}", 13)
def hideseek(im, d, b, X):
    """かくれんぼのレーダー: 回る線が逃げた音符（点）を探す"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 10; R = min(x1 - x0, y1 - y0 - 30) / 2 - 6
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(20, 40, 36)); [d.ellipse((cx - R * q, cy - R * q, cx + R * q, cy + R * q), outline=(50, 120, 90)) for q in (0.33, 0.66, 1.0)]
    a = (t * 1.5) % (2 * math.pi); d.pieslice((cx - R, cy - R, cx + R, cy + R), math.degrees(a) - 30, math.degrees(a), fill=(80, 220, 150, 90)); d.line((cx, cy, cx + R * math.cos(a), cy + R * math.sin(a)), fill=(120, 255, 180), width=2)
    k = X.count(X.SPV, t); found = 0
    for j in range(max(0, k - 12), k):
        r_ = np.random.default_rng(j); ang = r_.uniform(0, 2 * math.pi); rr = r_.uniform(0.2, 0.9) * R; diff = (a - ang) % (2 * math.pi)
        br = max(0, 1 - diff / 2.5); found += br > 0.6
        d.ellipse((cx + rr * math.cos(ang) - 5, cy + rr * math.sin(ang) - 5, cx + rr * math.cos(ang) + 5, cy + rr * math.sin(ang) + 5), fill=(120, 255, 180, int(255 * br)))
    txt(d, X, (b[0] + 24, b[3] - 30), f"SEARCH   SPOTTED {found:02d}")

# ======================= CC12 おやすみの手前 =======================
def sheep(im, d, b, X):
    """羊を数える: 小節ごとに1匹がさくをとびこえる（羊を数える場面から）"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; i0 = X.NM.index(X.C["gp"]["sheep_from"]) if X.C["gp"]["sheep_from"] in X.NM else 0; ts = X.SEC_T[i0]
    gy = y1 - 50; d.rectangle((x0, gy, x1, y1 - 30), fill=(180, 210, 170)); fx = (x0 + x1) / 2
    for q in range(3): d.line((fx - 20 + q * 20, gy - 50, fx - 20 + q * 20, gy), fill=(150, 110, 70), width=5)
    d.line((fx - 30, gy - 40, fx + 30, gy - 40), fill=(150, 110, 70), width=5); d.line((fx - 30, gy - 20, fx + 30, gy - 20), fill=(150, 110, 70), width=5)
    cnt = 0
    if t >= ts:
        bar_len = X.BEATS * X.BP; k = (t - ts) / bar_len; cnt = int(k); u = k - cnt
        sx = x0 + (x1 - x0) * u; sy = gy - 20 - 70 * math.sin(math.pi * min(1, max(0, (u - 0.3) / 0.4))) if 0.3 < u < 0.7 else gy - 20
        for q in range(7): a = q * 2 * math.pi / 7; d.ellipse((sx + 16 * math.cos(a) - 14, sy + 10 * math.sin(a) - 12, sx + 16 * math.cos(a) + 14, sy + 10 * math.sin(a) + 12), fill=(250, 250, 250))
        d.ellipse((sx + 14, sy - 14, sx + 34, sy + 6), fill=(60, 60, 70)); d.line((sx - 8, sy + 14, sx - 8, sy + 24), fill=(60, 60, 70), width=4); d.line((sx + 10, sy + 14, sx + 10, sy + 24), fill=(60, 60, 70), width=4)
    big(d, X, (x0 + 6, y0 + 4), f"{cnt:03d}", 40, P["acc"]); txt(d, X, (x0 + 100, y0 + 18), "SHEEP", 13, P["sub"])
    txt(d, X, (b[0] + 24, b[3] - 30), "zzz..." if cnt > 12 else "1, 2, 3 ...", 15)
def moonphase(im, d, b, X):
    """月の満ち欠け（曲の進みで細くなり、最後は新月）と時計"""
    P = X.P; x0, y0, x1, y1 = inner(b); u = X.t / X.DUR; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 14; R = min(x1 - x0, y1 - y0 - 40) / 2 - 8
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(205, 208, 228))
    mk = Image.new("L", im.size, 0); md = ImageDraw.Draw(mk); md.ellipse((cx - R, cy - R, cx + R, cy + R), fill=255)
    off = 2 * R * (1 - u); md.ellipse((cx - R + off, cy - R, cx + R + off, cy + R), fill=0)
    im.paste(Image.new("RGB", im.size, (255, 240, 190)), (0, 0), mk)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=P["line"], width=2)
    nm_ = X.nm in X.C["gp"].get("nightmare", ())
    if nm_: d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(120, 20, 40, 160))
    mins = 22 * 60 + 40 + 50 * u; txt(d, X, (b[0] + 24, b[3] - 30), f"{int(mins // 60) % 24:02d}:{int(mins % 60):02d}   " + ("NIGHTMARE" if nm_ else "MOON " + f"{int((1 - u) * 100):3d}%"), 13, P["hot"] if nm_ else P["ink"])
def sleepdepth(im, d, b, X):
    """眠りの深さ: 静かなほど深い（曲全体の線＋今の点）"""
    P = X.P; x0, y0, x1, y1 = inner(b); n = X.N; pts = []
    for q in range(120):
        i = int(q * n / 119); v = float(X.RSM[X.col_at(i / 30)]); pts.append((x0 + (x1 - x0) * q / 119, y0 + 10 + (y1 - y0 - 50) * (1 - v)))
    for q, lab in enumerate(("AWAKE", "", "DEEP")): txt(d, X, (x0, y0 + q * (y1 - y0 - 50) / 2 - 2), lab, 11, P["sub"])
    d.line(pts, fill=X.lerp(P["card"], P["acc"], 0.5), width=2); k = int(119 * X.t / X.DUR); d.line(pts[:k + 1], fill=P["acc"], width=3) if k > 0 else None
    px, py = pts[min(119, k)]; d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=P["hot"])
    v = float(X.RSM[X.col_at(X.t)]); txt(d, X, (b[0] + 24, b[3] - 30), f"DEPTH {int((1 - v) * 100):3d}%   BLINK x{X.count(X.KICK, X.t):04d}", 13)

# ======================= SC01 下書きのまま =======================
DRAFT_TEXT = "元気？ひさしぶり。このまえの写真、まだ持ってるよ。あのね、ずっと言えなかったことがあって"
def draftbox(im, d, b, X):
    """下書き: 主旋律の1音で1文字ずつ打つ。消す場面では1文字ずつ消える。カーソルは「カーソルの点滅」の音で光る"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; gp = X.C["gp"]
    typing = set(gp.get("type", ())); erase = set(gp.get("erase", ())); n = 0
    for i, nm_ in enumerate(X.NM):
        s0 = X.SEC_T[i]; s1 = X.SEC_T[i + 1] if i + 1 < len(X.SEC_T) else 1e9
        if s0 > t: break
        k = X.count(X.EVM, min(t, s1)) - X.count(X.EVM, s0)
        if nm_ in typing: n += k
        elif nm_ in erase: n -= k * 2
        n = max(0, min(n, len(DRAFT_TEXT)))
    saved = X.nm in gp.get("saved", ())
    d.rounded_rectangle((x0, y0 + 6, x1, y1 - 40), 18, fill=P["card"], outline=P["line"], width=2)
    fnt = X.f(X.JPM, 26); s = DRAFT_TEXT[:n]; lines = []; cur = ""
    for ch in s:
        if d.textlength(cur + ch, font=fnt) > x1 - x0 - 44: lines.append(cur); cur = ""
        cur += ch
    lines.append(cur); lines = lines[-3:]
    for q, ln in enumerate(lines): d.text((x0 + 20, y0 + 22 + q * 38), ln, font=fnt, fill=P["ink"])
    on = X.note_at(X.SPN, t) is not None or (int(t * 2) % 2 == 0 and not saved)
    if on and not saved:
        cx = x0 + 22 + d.textlength(lines[-1], font=fnt); cy = y0 + 22 + (len(lines) - 1) * 38
        d.rectangle((cx, cy + 2, cx + 4, cy + 34), fill=P["hot"])
    if n == 0 and not on: d.text((x0 + 24, y0 + 22), "メッセージを入力", font=fnt, fill=P["sub"])
    txt(d, X, (b[0] + 24, b[3] - 30), "SAVED TO DRAFTS" if saved else f"CHARS {n:03d} / {len(DRAFT_TEXT):03d}", 14, P["hot"] if saved else P["ink"])
def sendbtn(im, d, b, X):
    """送信ボタン: 指が近づく場面で、ボタンのまわりの輪が縮む。押さずに離れる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; gp = X.C["gp"]; near = X.nm in gp.get("near", ()); back = X.nm in gp.get("back", ())
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 16; R = min(x1 - x0, y1 - 40 - y0) / 2 - 4; r = R * 0.5
    i = X.si; s0 = X.SEC_T[i]; s1 = X.SEC_T[i + 1] if i + 1 < len(X.SEC_T) else s0 + 10; u = (t - s0) / max(0.1, s1 - s0)
    dist = 1 - u * 0.92 if near else (0.08 + u * 0.9 if back else 1.0)
    pulse = X.env(X.KICK, t, 0.18)
    for q in range(3):
        rr = r + (R - r) * (0.25 + 0.75 * dist) * (0.45 + q * 0.275); d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=X.lerp(P["grid"], P["acc"], (1 - dist) * 0.8), width=2)
    rr = r * (1 + pulse * 0.05); d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=P["acc"] if not near else X.lerp(P["acc"], P["hot"], 1 - dist))
    d.polygon([(cx - r * 0.42, cy - r * 0.36), (cx + r * 0.5, cy), (cx - r * 0.42, cy + r * 0.36), (cx - r * 0.22, cy)], fill=(255, 255, 255))
    lab = "HOVERING..." if near and dist < 0.4 else "PULLED BACK" if back else "SEND?"
    txt(d, X, (b[0] + 24, b[3] - 30), f"{lab}   SENT 0", 15, P["hot"] if near else P["ink"])
def typespeed(im, d, b, X):
    """打つ速さ: 主旋律とこたえる音の数を、1秒ごとの文字の速さにして流す"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; nb = 32; span = 8.0; w = (x1 - x0) / nb; vals = []
    cnt = lambda a: X.count(X.EVM, a) + X.count(X.EVA, a)
    for q in range(nb):
        a = t - span + span * q / nb; vals.append(cnt(a + span / nb) - cnt(a))
    mx = max(4, max(vals))
    for q, v in enumerate(vals):
        h = (y1 - y0 - 70) * v / mx; c = X.lerp(P["soft"], P["acc"], v / mx)
        d.rectangle((x0 + q * w + 2, y1 - 44 - h, x0 + (q + 1) * w - 2, y1 - 44), fill=c)
    cpm = int(sum(vals[-8:]) / (span / 4) * 60)
    big(d, X, (x1 - 6, y0 + 2), f"{cpm}", 30, P["hot"], anchor="ra"); txt(d, X, (b[0] + 24, b[3] - 30), "KEYSTROKES / MIN", 14)

# ======================= MN01 午前1時の冷蔵庫 =======================
def fridge(im, d, b, X):
    """冷蔵庫: 扉は曲の頭で開き、おわりの「パタン」で閉まる。中の灯りは曲の大きさで明るさが変わり、うなりが止まる2小節はちらつく"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; gp = X.C["gp"]
    fw = min(x1 - x0, (y1 - y0 - 40) * 0.62); cx = (x0 + x1) / 2; fx0, fx1 = cx - fw / 2, cx + fw / 2; fy0, fy1 = y0 + 6, y1 - 44
    close_t = gp.get("close_t", 1e9); opn = min(1, t / 1.2) * (1 if t < close_t else max(0, 1 - (t - close_t) / 0.35))
    stop = X.nm in gp.get("stop", ())
    lv = float(X.RSM[X.col_at(t)]); fl = 0.35 + 0.65 * lv
    if stop: fl *= 0.35 + 0.3 * (math.sin(t * 37) > 0.6)
    inside = X.lerp((34, 42, 58), (246, 251, 255), min(1, 0.25 + fl) * opn)
    d.rounded_rectangle((fx0, fy0, fx1, fy1), 14, fill=inside, outline=P["line"], width=3)
    for q in (0.38, 0.62): yy = fy0 + (fy1 - fy0) * q; d.line((fx0 + 10, yy, fx1 - 10, yy), fill=X.lerp(inside, P["line"], 0.4), width=3)
    k = X.count(X.SPV, t)                                             # 氷の「カラン」で、灯りの中に小さな光
    if k and t - X.SPV[k - 1] < 0.8: a = 1 - (t - X.SPV[k - 1]) / 0.8; d.ellipse((cx - 30 * a - 6, fy0 + 40 - 6, cx + 30 * a + 6, fy0 + 40 + 6 + 30 * a), outline=P["ans"], width=2)
    dw = fw * (1 - 0.85 * opn); d.rounded_rectangle((fx0, fy0, fx0 + dw, fy1), 12, fill=P["card"], outline=P["line"], width=3)
    d.line((fx0 + dw - 14, (fy0 + fy1) / 2 - 30, fx0 + dw - 14, (fy0 + fy1) / 2 + 30), fill=P["sub"], width=5)
    lab = "CLOSED" if opn < 0.05 else ("HUM STOPPED" if stop else "OPEN")
    txt(d, X, (b[0] + 24, b[3] - 30), f"DOOR {lab:<11}  LIGHT {int(fl * opn * 100):3d}%   OPEN {int(min(t, close_t)):3d}s", 13, P["hot"] if stop else P["ink"])
def icecubes(im, d, b, X):
    """コップの氷: 曲が進むと少しずつとける。「カラン」の音で氷がゆれて、輪が広がる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; u = t / X.DUR
    gw = min(x1 - x0 - 40, 200); cx = (x0 + x1) / 2; gx0, gx1 = cx - gw / 2, cx + gw / 2; gy0, gy1 = y0 + 20, y1 - 46
    wl = gy0 + (gy1 - gy0) * (0.42 - 0.12 * u)
    d.polygon([(gx0 + 6, wl), (gx1 - 6, wl), (gx1 - 18, gy1), (gx0 + 18, gy1)], fill=X.lerp(P["card"], P["ans"], 0.28))
    k = X.count(X.SPV, t); kick = X.env(X.KICK, t, 0.2); shake = (1 - min(1, (t - X.SPV[k - 1]) / 0.6)) if k else 0
    for q in range(3):
        sz = 46 * (1 - 0.55 * u) * (1 - 0.08 * q); ang = math.sin(t * 1.1 + q * 2) * 0.15 + shake * math.sin(t * 40 + q) * 0.25
        qx = cx - 50 + q * 50; qy = wl + 8 + 16 * math.sin(t * 0.9 + q) - kick * 3
        pts = [(qx + sz / 2 * math.cos(ang + a) * 1.41 - 0, qy + sz / 2 * math.sin(ang + a) * 1.41) for a in (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4)]
        d.polygon(pts, fill=(238, 248, 255), outline=X.lerp(P["ans"], P["line"], 0.4)); d.line((pts[0][0] - 6, pts[0][1] - 4, pts[1][0] + 6, pts[1][1] - 2), fill=(255, 255, 255), width=3)
    if shake > 0:
        for q in range(2): rr = 20 + (1 - shake) * 70 + q * 18; d.ellipse((cx - rr, wl - rr * 0.18, cx + rr, wl + rr * 0.18), outline=X.lerp(P["card"], P["ans"], shake), width=2)
    d.line([(gx0, gy0), (gx0 + 18, gy1), (gx1 - 18, gy1), (gx1, gy0)], fill=P["line"], width=3)
    txt(d, X, (b[0] + 24, b[3] - 30), f"ICE {3 - int(u * 2.99)}   MELT {int(u * 100):3d}%   CLINK x{k:02d}", 13)
def humwave(im, d, b, X):
    """冷蔵庫のうなり: 低い音の波（49Hz を目に見える速さに）。止まる場面ではまっすぐになる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; stop = X.nm in X.C["gp"].get("stop", ()); my = (y0 + y1 - 40) / 2
    for q in range(5): yy = y0 + 8 + q * (y1 - y0 - 56) / 4; d.line((x0, yy, x1, yy), fill=P["grid"], width=1)
    amp = 0 if stop else (y1 - y0 - 70) * 0.32 * (0.6 + 0.4 * float(X.RSM[X.col_at(t)]))
    pts = [(x0 + (x1 - x0) * q / 140, my + amp * math.sin(q / 140 * 6 * math.pi + t * 3) * (1 + 0.12 * math.sin(q * 0.7 + t * 9))) for q in range(141)]
    d.line(pts, fill=P["hot"] if stop else P["acc"], width=3)
    txt(d, X, (b[0] + 24, b[3] - 30), "HUM  ---- Hz   SILENCE" if stop else f"HUM  49.0 Hz   LEVEL {int(float(X.RSM[X.col_at(t)]) * 100):3d}%", 13, P["hot"] if stop else P["ink"])

# ======================= PO04 ソドムのリンゴ =======================
def sodom_apple(im, d, b, X):
    """リンゴ: 「艶」のベルが鳴るたびに光が走る。かじる場面からは歯のあとがつき、つぶれた音（灰）のたびに灰色が広がる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; gp = X.C["gp"]; bitten = after(X, gp.get("bite", "かじる"))
    cx, cy = (x0 + x1) / 2, (y0 + y1 - 40) / 2 + 6; R = min(x1 - x0, y1 - y0 - 60) * 0.36
    ash = min(1.0, X.count(X.CR, t) / 60.0) if bitten else 0.0; lv = float(X.RSM[X.col_at(t)])
    body = X.lerp((225, 40, 70), (120, 118, 124), ash)
    d.ellipse((cx - R, cy - R * 0.92, cx + R, cy + R), fill=body, outline=P["ink"], width=3)
    d.line((cx, cy - R * 0.9, cx + 6, cy - R * 1.25), fill=P["ink"], width=5)
    d.polygon([(cx + 6, cy - R * 1.1), (cx + R * 0.55, cy - R * 1.32), (cx + R * 0.25, cy - R * 0.98)], fill=X.lerp((90, 190, 120), (130, 130, 130), ash), outline=P["ink"])
    sh = X.env(X.SPV, t, 0.5)                                            # 艶のベル
    if sh > 0: d.ellipse((cx - R * 0.62, cy - R * 0.62, cx - R * 0.62 + R * 0.5 * (0.6 + sh), cy - R * 0.62 + R * 0.28 * (0.6 + sh)), fill=X.lerp(body, (255, 255, 255), 0.4 + 0.5 * sh))
    if bitten:
        for q in range(5):
            a = -0.3 + q * 0.18; bx = cx + R * math.cos(a) * 0.98; by = cy + R * math.sin(a) * 0.98
            d.ellipse((bx - R * 0.16, by - R * 0.16, bx + R * 0.16, by + R * 0.16), fill=P["card"])
        rng = X.np.random.default_rng(int(t * 8))
        for q in range(int(10 + 50 * ash)):                             # 灰が煙になって上へ
            u = (q * 0.137 + t * 0.21) % 1; px = cx + R * 0.9 + rng.normal(0, 10) + 30 * math.sin(q + t); py = cy - u * (R * 2.2)
            c = X.lerp((120, 118, 124), P["card"], u); d.ellipse((px - 3, py - 3, px + 3, py + 3), fill=c)
    txt(d, X, (b[0] + 24, b[3] - 30), f"SHINE {int((1 - ash) * (60 + 40 * lv)):3d}%   ASH {int(ash * 100):3d}%", 13, P["hot"] if bitten else P["ink"])
def sodom_neon(im, d, b, X):
    """ネオンの看板: 文字が拍で光る。かじったあとは、つぶれた音のたびにちらついて、1文字ずつ消えていく"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; gp = X.C["gp"]; bitten = after(X, gp.get("bite", "かじる"))
    d.rounded_rectangle((x0, y0 + 6, x1, y1 - 44), 14, fill=(22, 18, 34))
    word = "APPLE"; fnt = X.f(X.MONOB, 46); kick = X.env(X.KICK, t, 0.25); gone = min(len(word), X.count(X.CR, t) // 18) if bitten else 0
    tw = d.textlength(word, font=fnt); sx = (x0 + x1 - tw) / 2; sy = (y0 + y1 - 44) / 2 - 26
    flick = X.env(X.CR, t, 0.12) if bitten else 0
    for q, ch in enumerate(word):
        on = q < len(word) - gone and not (flick > 0.5 and q % 2 == int(t * 20) % 2)
        col = X.lerp((255, 70, 150), (255, 220, 240), kick * 0.6) if on else (60, 50, 70)
        x = sx + d.textlength(word[:q], font=fnt)
        if on: d.text((x, sy), ch, font=fnt, fill=col, stroke_width=4, stroke_fill=X.lerp((22, 18, 34), (255, 70, 150), 0.35))
        else: d.text((x, sy), ch, font=fnt, fill=col)
    txt(d, X, (b[0] + 24, b[3] - 30), f"NEON {len(word) - gone}/{len(word)}   {'FLICKER' if flick > 0.3 else 'ON'}", 13, P["hot"] if flick > 0.3 else P["ink"])
def sodom_scent(im, d, b, X):
    """甘い匂い: 主旋律と主題の音が、甘さの波になって流れる。かじったあとは波が苦く（灰色に）なる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; gp = X.C["gp"]; bitten = after(X, gp.get("bite", "かじる"))
    nb = 36; span = 6.0; w = (x1 - x0) / nb; vals = []
    cnt = lambda a: X.count(X.EVM, a) + X.count(X.EVA, a)
    for q in range(nb):
        a = t - span + span * q / nb; vals.append(cnt(a + span / nb) - cnt(a))
    mx = max(3, max(vals)); my = (y0 + y1 - 44) / 2
    pts = [(x0 + q * w + w / 2, my - (y1 - y0 - 90) * 0.45 * (v / mx) * math.sin(q * 0.7 + t * 3)) for q, v in enumerate(vals)]
    col = (150, 148, 156) if bitten else P["hot"]
    d.line(pts, fill=col, width=4); d.line([(x, 2 * my - y) for x, y in pts], fill=X.lerp(col, P["card"], 0.5), width=2)
    sweet = int(100 * sum(vals[-6:]) / (mx * 6))
    big(d, X, (x1 - 6, y0 + 2), f"{0 if bitten else sweet}", 30, col, anchor="ra")
    txt(d, X, (b[0] + 24, b[3] - 30), "BITTER" if bitten else "SWEETNESS", 14, col)


# ======================= PO10 0.5秒の一目ぼれ =======================
def hito_eye(im, d, b, X):
    """目: キックのたびに瞳がひらく（一目ぼれの0.5秒）。「止まる」で目を閉じ、「落ちる」からハートの光が瞳に入る"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = (x0 + x1) / 2, (y0 + y1 - 40) / 2 + 4; R = min(x1 - x0, y1 - y0 - 60) * 0.46
    shut = X.nm == "止まる"; open_ = 0.08 if shut else 1.0
    d.ellipse((cx - R, cy - R * 0.55 * open_, cx + R, cy + R * 0.55 * open_), fill=P["card"], outline=P["ink"], width=4)
    if not shut:
        k = X.env(X.KICK, t, 0.5); ir = R * 0.42; pr = ir * (0.35 + 0.4 * k)
        d.ellipse((cx - ir, cy - ir, cx + ir, cy + ir), fill=P["acc"], outline=P["ink"], width=3)
        d.ellipse((cx - pr, cy - pr, cx + pr, cy + pr), fill=(30, 20, 40))
        if after(X, "落ちる"):
            hs = pr * 0.55; hx, hy = cx - pr * 0.25, cy - pr * 0.3
            d.ellipse((hx - hs, hy - hs * 0.6, hx, hy + hs * 0.2), fill=P["flash"]); d.ellipse((hx - hs * 0.1, hy - hs * 0.6, hx + hs * 0.9, hy + hs * 0.2), fill=P["flash"])
            d.polygon([(hx - hs * 0.95, hy - hs * 0.05), (hx + hs * 0.85, hy - hs * 0.05), (hx - hs * 0.05, hy + hs)], fill=P["flash"])
        else: d.ellipse((cx - pr * 0.7, cy - pr * 0.7, cx - pr * 0.25, cy - pr * 0.25), fill=(255, 255, 255))
    txt(d, X, (b[0] + 24, b[3] - 30), "BLINK" if shut else f"PUPIL {int(40 + 60 * X.env(X.KICK, t, 0.5)):3d}%", 13, P["hot"] if shut else P["ink"])
def hito_watch(im, d, b, X):
    """ストップウォッチ: 0.5秒を何度もはかる。主旋律が鳴るたびに針が止まり、「息をのむ」では 0.500 のまま止まる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = (x0 + x1) / 2, (y0 + y1 - 40) / 2 + 8; R = min(x1 - x0, y1 - y0 - 70) * 0.44
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=P["card"], outline=P["ink"], width=4); d.rectangle((cx - 10, cy - R - 18, cx + 10, cy - R), fill=P["ink"])
    for q in range(10):
        a = -math.pi / 2 + q * 2 * math.pi / 10; d.line((cx + R * 0.82 * math.cos(a), cy + R * 0.82 * math.sin(a), cx + R * 0.95 * math.cos(a), cy + R * 0.95 * math.sin(a)), fill=P["ink"], width=3)
    hold = X.nm == "息をのむ"; v = 0.5 if hold else (t % 0.5)
    a = -math.pi / 2 + v / 0.5 * 2 * math.pi
    d.line((cx, cy, cx + R * 0.8 * math.cos(a), cy + R * 0.8 * math.sin(a)), fill=P["hot"], width=5); d.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=P["hot"])
    big(d, X, (cx, b[3] - 70), f"{v:0.3f}s", 30, P["hot"] if hold else P["acc"], anchor="ma")
    txt(d, X, (b[0] + 24, b[3] - 30), f"LOOKS {X.count(X.EVM, t):4d}", 13)
def hito_heart(im, d, b, X):
    """心拍: 主旋律の音が鳴るたびに波が跳ねる。「落ちる」からは心拍の数が上がる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; mid = (y0 + y1 - 40) / 2; span = 2.5; pts = []
    for q in range(120):
        a = t - span + span * q / 120; e = X.env(X.EVM, a, 0.12) + 0.6 * X.env(X.KICK, a, 0.08)
        pts.append((x0 + (x1 - x0) * q / 120, mid - (y1 - y0) * 0.32 * min(1.2, e) * (1 if q % 2 else -0.5)))
    d.line(pts, fill=P["hot"], width=3)
    bpm = 160 if after(X, "落ちる") else 92
    txt(d, X, (b[0] + 24, b[3] - 30), f"HEART {bpm + int(10 * X.env(X.KICK, t, 0.3)):3d} BPM", 13, P["hot"] if bpm > 100 else P["ink"])

# ======================= PO09 叫んでしまえば =======================
def sakebu_mega(im, d, b, X):
    """メガホン: 主旋律が鳴るたびに声の輪が飛ぶ。「叫ぶ」までは輪が小さい（まだ言えない）"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cy = (y0 + y1 - 40) / 2; mx = x0 + 40
    d.polygon([(mx, cy - 18), (mx + 70, cy - 52), (mx + 70, cy + 52), (mx, cy + 18)], fill=P["acc"], outline=P["ink"])
    d.rectangle((mx - 22, cy - 16, mx, cy + 16), fill=P["ink"])
    loud = 1.0 if after(X, "叫ぶ") else 0.45
    for j in range(max(0, X.count(X.EVM, t) - 8), X.count(X.EVM, t)):
        age = t - X.EVM[j]
        if age > 1.2: continue
        r = 30 + age * 260 * loud; a = 1 - age / 1.2
        d.arc((mx + 70 - r, cy - r, mx + 70 + r, cy + r), -40, 40, fill=X.lerp(P["card"], P["hot"], a), width=4)
    txt(d, X, (b[0] + 24, b[3] - 30), "VOICE: LOUD" if loud > 0.9 else "VOICE: whisper", 13, P["hot"] if loud > 0.9 else P["ink"])
def sakebu_meter(im, d, b, X):
    """声の大きさの針: 曲の大きさで針がふれる。いちばん大きい所で MAX が光る"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = (x0 + x1) / 2, y1 - 60; R = min((x1 - x0) / 2, y1 - y0 - 80) * 0.95
    d.pieslice((cx - R, cy - R, cx + R, cy + R), 180, 360, fill=P["card"], outline=P["ink"], width=3)
    d.pieslice((cx - R, cy - R, cx + R, cy + R), 330, 360, fill=P["hot"])
    lv = min(1.0, float(X.RSM[X.col_at(t)]) * 1.1 + 0.15 * X.env(X.KICK, t, 0.2)); a = math.pi + lv * math.pi
    d.line((cx, cy, cx + R * 0.9 * math.cos(a), cy + R * 0.9 * math.sin(a)), fill=P["ink"], width=5)
    txt(d, X, (b[0] + 24, b[3] - 30), "MAX!" if lv > 0.92 else f"LEVEL {int(lv * 100):3d}", 13, P["hot"] if lv > 0.92 else P["ink"])
def sakebu_type(im, d, b, X):
    """言葉: 主旋律の音のたびに1文字ずつ打たれて、消される。「好きだ」から消されなくなる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; word = "きみがすき"; k = X.count(X.EVM, t)
    keep = after(X, "好きだ"); n = len(word) if keep else (k % (len(word) + 3))
    shown = word[:min(n, len(word))]
    if not keep and n > len(word): shown = "…"
    d.text(((x0 + x1) / 2, (y0 + y1 - 40) / 2), shown or "_", font=X.f(X.JPB, 46), fill=P["hot"] if keep else P["ink"], anchor="mm")
    txt(d, X, (b[0] + 24, b[3] - 30), "SEND" if keep else "DELETE", 13, P["hot"] if keep else P["ink"])

# ======================= PO08 半音だけの迷い =======================
def hanon_keys(im, d, b, X):
    """鍵盤: 迷いのベルが鳴るたびに、E と E♭（D#）が交互に光る。どちらにも決められない半音"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; nw = 8; w = (x1 - x0) / nw; top, bot = y0 + 10, y1 - 50
    k = X.count(X.SPV, t); e = X.env(X.SPV, t, 0.5); lit = "E" if k % 2 else "Eb"
    for q in range(nw):
        on = (q == 2 and lit == "E")
        d.rectangle((x0 + q * w, top, x0 + (q + 1) * w - 2, bot), fill=X.lerp(P["card"], P["acc"], e) if on else P["card"], outline=P["ink"])
    for q in (0, 1, 3, 4, 5):
        on = (q == 1 and lit == "Eb"); bx = x0 + (q + 1) * w - w * 0.3
        d.rectangle((bx, top, bx + w * 0.6, top + (bot - top) * 0.6), fill=X.lerp((30, 26, 40), P["hot"], e) if on else (30, 26, 40))
    txt(d, X, (b[0] + 24, b[3] - 30), f"{'E ' if lit == 'E' else 'E♭'}  ?  {k:3d}", 13, P["hot"] if e > 0.3 else P["ink"])
def hanon_scale(im, d, b, X):
    """天秤: 片方に「E」、もう片方に「E♭」。迷いのベルのたびに、かたむきがゆれる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = (x0 + x1) / 2, y0 + 50; L = (x1 - x0) * 0.38
    k = X.count(X.SPV, t); tilt = 0.25 * math.sin(k * 1.7) * (0.4 + X.env(X.SPV, t, 0.8))
    d.line((cx, cy, cx, y1 - 60), fill=P["ink"], width=5); d.polygon([(cx - 40, y1 - 50), (cx + 40, y1 - 50), (cx, y1 - 80)], fill=P["ink"])
    ax, ay = cx - L * math.cos(tilt), cy - L * math.sin(tilt); bx, by = cx + L * math.cos(tilt), cy + L * math.sin(tilt)
    d.line((ax, ay, bx, by), fill=P["ink"], width=5)
    for (px, py, s, col) in ((ax, ay, "E", P["acc"]), (bx, by, "E♭", P["hot"])):
        d.line((px, py, px, py + 50), fill=P["ink"], width=2); d.ellipse((px - 34, py + 50, px + 34, py + 92), fill=col, outline=P["ink"])
        d.text((px, py + 71), s, font=X.f(X.MONOB, 22), fill=(255, 255, 255), anchor="mm")
    txt(d, X, (b[0] + 24, b[3] - 30), f"TILT {tilt * 100:+5.0f}", 13)
def hanon_steps(im, d, b, X):
    """足あと: 主旋律の音が1歩。「ふたりで歩く」までは足あとが1列、そこから2列になる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; k = X.count(X.EVM, t); two = after(X, "ふたりで歩く"); n = 14
    for q in range(n):
        j = k - n + q
        if j < 0: continue
        a = (q + 1) / n; px = x0 + 20 + (x1 - x0 - 40) * q / n
        for lane in ((0,) if not two else (0, 1)):
            py = (y0 + y1 - 40) / 2 + (-28 if lane == 0 else 28) * (1 if two else 0) + (10 if j % 2 else -10)
            d.ellipse((px - 9, py - 13, px + 9, py + 13), fill=X.lerp(P["card"], P["acc"] if lane == 0 else P["hot"], a))
    txt(d, X, (b[0] + 24, b[3] - 30), f"{'TWO' if two else 'ONE'}  STEPS {k:4d}", 13)


# ======================= PO11 海図にない大陸へ =======================
def atl_sonar(im, d, b, X):
    """ソナー: 「ピン」が鳴るたびに輪が広がる。「大陸が浮かぶ」からは、画面のはしに大陸の影が映る"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = (x0 + x1) / 2, (y0 + y1 - 40) / 2 + 4; R = min(x1 - x0, y1 - y0 - 60) * 0.47
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(14, 40, 52), outline=P["ink"], width=3)
    for q in (0.33, 0.66): d.ellipse((cx - R * q, cy - R * q, cx + R * q, cy + R * q), outline=(40, 110, 120), width=1)
    a = (t * 1.6) % (2 * math.pi); d.line((cx, cy, cx + R * math.cos(a), cy + R * math.sin(a)), fill=(90, 230, 200), width=3)
    for j in range(max(0, X.count(X.SPV, t) - 4), X.count(X.SPV, t)):
        age = t - X.SPV[j]
        if age < 2.0: r = R * age / 2.0; d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=X.lerp((90, 230, 200), (14, 40, 52), age / 2.0), width=3)
    if after(X, "大陸が浮かぶ"):
        d.polygon([(cx + R * 0.3, cy - R * 0.5), (cx + R * 0.7, cy - R * 0.3), (cx + R * 0.6, cy + R * 0.1), (cx + R * 0.35, cy - R * 0.05)], fill=(240, 200, 90))
    txt(d, X, (b[0] + 24, b[3] - 30), f"PING {X.count(X.SPV, t):3d}" + ("   LAND!" if after(X, "大陸が浮かぶ") else ""), 13, P["hot"] if after(X, "大陸が浮かぶ") else P["ink"])
def atl_depth(im, d, b, X):
    """水深計: 曲が進むほど浅くなる（海の底 → 水面 → 大陸）。泡は主旋律の音で上がる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; frac = min(1.0, t / max(1.0, X.DUR * 0.45)); depth = int(3000 * (1 - frac))
    top, bot = y0 + 6, y1 - 50; d.rectangle((x0 + 30, top, x0 + 70, bot), fill=(14, 40, 52), outline=P["ink"], width=2)
    yy = top + (bot - top) * (1 - frac); d.rectangle((x0 + 30, yy, x0 + 70, bot), fill=(40, 150, 170))
    for q in range(5): ty = top + (bot - top) * q / 4; d.line((x0 + 70, ty, x0 + 82, ty), fill=P["ink"], width=2); txt(d, X, (x0 + 88, ty - 7), f"{3000 - 750 * q}m", 12)
    for j in range(max(0, X.count(X.EVM, t) - 10), X.count(X.EVM, t)):
        age = t - X.EVM[j]
        if age < 1.5: bx = x1 - 60 + 14 * math.sin(j); by = bot - (bot - top) * age / 1.5; d.ellipse((bx - 6, by - 6, bx + 6, by + 6), outline=(90, 200, 220), width=2)
    txt(d, X, (b[0] + 24, b[3] - 30), f"DEPTH {depth:4d} m", 13, P["hot"] if depth < 300 else P["ink"])
def atl_tablet(im, d, b, X):
    """光る石板: ガラスのベルが鳴るたびに、古い文字が1つずつ光る"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; d.rounded_rectangle((x0 + 10, y0 + 6, x1 - 10, y1 - 48), 10, fill=(70, 72, 80), outline=P["ink"], width=3)
    glyph = "ΔΨΩΦΞΣΛΘΠΓ◇△"; k = X.count(X.EVA, t); e = X.env(X.EVA, t, 0.6); cols, rows = 4, 3
    gw, gh = (x1 - x0 - 40) / cols, (y1 - y0 - 70) / rows
    for q in range(cols * rows):
        on = q < k % (cols * rows + 1); last = q == (k - 1) % (cols * rows)
        c = X.lerp((110, 112, 120), (120, 240, 220), (0.6 + 0.4 * e) if last else 0.6) if on else (110, 112, 120)
        d.text((x0 + 20 + gw * (q % cols) + gw / 2, y0 + 16 + gh * (q // cols) + gh / 2), glyph[q], font=X.f("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30), fill=c, anchor="mm")
    txt(d, X, (b[0] + 24, b[3] - 30), f"GLYPHS {min(k, cols * rows):2d}/{cols * rows}", 13)

# ===== PO14「零下のきらめき」キュートコア版（2026-12-06 人間「れいかのインスタ用動画を作成しましょう」）=====
def reika_thermo(im, d, b, X):
    """温度計: 曲が進むほど冷えていく（-2℃ → 凍るで -20℃）。ドロップからは目もりがきらめく。主旋律の音で目もりに霜の点が付く"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx = (x0 + x1) / 2
    k = secidx(X, "凍る"); tf = X.SEC_T[k] if k >= 0 else X.DUR * 0.5
    temp = -2 - 18 * min(1.0, t / max(1.0, tf)) if not after(X, "着地") else -20 + 6 * min(1.0, (t - X.SEC_T[secidx(X, "着地")]) / 2.0)
    top, bot = y0 + 20, y1 - 110; d.rounded_rectangle((cx - 22, top, cx + 22, bot), 22, fill=(230, 240, 252), outline=P["ink"], width=3)
    d.ellipse((cx - 44, bot - 20, cx + 44, bot + 68), fill=(90, 160, 235), outline=P["ink"], width=3)
    frac = (temp + 25) / 30; yy = bot - (bot - top) * frac; d.rectangle((cx - 12, yy, cx + 12, bot + 10), fill=(90, 160, 235))
    for q in range(7):
        v = 5 - 5 * q; ty = bot - (bot - top) * (v + 25) / 30
        d.line((cx + 26, ty, cx + 44, ty), fill=P["ink"], width=2); txt(d, X, (cx + 50, ty - 8), f"{v:+d}", 13)
    for j in range(max(0, X.count(X.EVM, t) - 12), X.count(X.EVM, t)):
        age = t - X.EVM[j]
        if age < 0.8:
            fy = top + (bot - top) * ((j * 0.37) % 1); a = 1 - age / 0.8; r = 4 + 6 * a
            d.ellipse((cx - 70 - r, fy - r, cx - 70 + r, fy + r), outline=X.lerp((255, 255, 255), P["acc"], a), width=2)
    txt(d, X, (b[0] + 24, b[3] - 30), f"{temp:+5.1f} °C" + ("  FREEZE" if after(X, "凍る") and not after(X, "雪けむり") else ""), 14, P["hot"] if temp < -15 else P["ink"], bold=True)
def reika_flake(im, d, b, X):
    """雪の結晶: 主旋律の音ごとに、6本の枝が1段ずつのびる。声のチョップが答えると、小さな結晶がまわりにひとつ生まれる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = (x0 + x1) / 2 - 60, (y0 + y1 - 40) / 2; R = min(x1 - x0, y1 - y0 - 40) * 0.46
    k = X.count(X.EVM, t); grow = min(1.0, k / 40); e = X.env(X.EVM, t, 0.3); rot = t * 0.15
    for q in range(6):
        a = rot + q * math.pi / 3; L = R * (0.25 + 0.75 * grow); ex, ey = cx + L * math.cos(a), cy + L * math.sin(a)
        d.line((cx, cy, ex, ey), fill=X.lerp(P["acc"], (255, 255, 255), 0.3 * e), width=4)
        for s_ in (0.45, 0.7):
            if grow > s_ - 0.2:
                bx, by = cx + L * s_ * math.cos(a), cy + L * s_ * math.sin(a); bl = L * 0.22
                for sgn in (-1, 1): d.line((bx, by, bx + bl * math.cos(a + sgn * 0.8), by + bl * math.sin(a + sgn * 0.8)), fill=P["acc"], width=3)
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=P["hot"])
    for j in range(min(X.count(X.EVA, t), 8)):
        sx, sy = x1 - 110 + 50 * (j % 2), y0 + 10 + 34 * (j // 2); r = 12
        for q in range(3):
            a = q * math.pi / 3; d.line((sx - r * math.cos(a), sy - r * math.sin(a), sx + r * math.cos(a), sy + r * math.sin(a)), fill=P["ans"], width=2)
    txt(d, X, (b[0] + 24, b[3] - 30), f"CRYSTAL {int(grow * 100):3d}%   ANSWERS {X.count(X.EVA, t):2d}", 13)
def reika_ice(im, d, b, X):
    """氷の板: 「ひび割れる」で、つぶれたスネアが鳴るたびにひびが1本ずつ走る。ドロップからは割れた氷のかけらが光る"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; d.rectangle((x0 + 10, y0 + 6, x1 - 10, y1 - 48), fill=(214, 232, 248), outline=P["ink"], width=3)
    for q in range(5): d.line((x0 + 20 + q * 90, y0 + 14, x0 + 60 + q * 90, y0 + 30), fill=(255, 255, 255), width=2)
    n = X.count(X.SPV, t); rng = np.random.default_rng(14); cx, cy = (x0 + x1) / 2, (y0 + y1 - 42) / 2
    for j in range(n):
        a = rng.uniform(0, 2 * math.pi); px, py = cx, cy
        for s_ in range(4):
            a += rng.uniform(-0.6, 0.6); L = rng.uniform(18, 40); nx_ = min(max(px + L * math.cos(a), x0 + 12), x1 - 12); ny_ = min(max(py + L * math.sin(a), y0 + 8), y1 - 50)
            d.line((px, py, nx_, ny_), fill=X.lerp(P["hot"], (60, 90, 140), min(1.0, (t - X.SPV[j]) / 0.6)), width=2); px, py = nx_, ny_
    if after(X, "雪けむり"):
        e = X.env(X.EVM, t, 0.4)
        for j in range(10):
            sx, sy = x0 + 30 + (j * 47) % (x1 - x0 - 60), y0 + 20 + (j * 29) % (y1 - y0 - 80)
            d.polygon([(sx, sy - 6), (sx + 5, sy), (sx, sy + 6), (sx - 5, sy)], fill=X.lerp((255, 255, 255), P["acc"], e))
    txt(d, X, (b[0] + 24, b[3] - 30), f"CRACKS {n:3d}" + ("   SHATTERED" if after(X, "雪けむり") else ""), 13, P["hot"] if n else P["ink"])

# ===== U15-08c「カチッとノイズの子」キュートコア版（2026-12-09 人間「1130に曲名つけてインスト用インスタ用動画を作りましょう」）=====
def kachi_pedal(im, d, b, X):
    """エフェクターのペダル: つぶれた音の主役が鳴っている間は ON（赤い光）。切りかわるたびに足が「カチッ」と踏み、踏んだ回数を数える"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx = (x0 + x1) / 2
    on = X.note_at(X.SPN, t) is not None
    flips = 0; prev = None
    for tt in np.arange(0, t, 0.05):
        st = X.note_at(X.SPN, tt) is not None
        if prev is not None and st and not prev: flips += 1
        prev = st
    ex = X.env(X.SPV, t, 0.18)
    bx0, by0, bx1, by1 = cx - 95, y0 + 40, cx + 95, y1 - 60
    d.rounded_rectangle((bx0, by0, bx1, by1), 18, fill=X.lerp((250, 236, 244), P["hot"], 0.25 if on else 0), outline=P["ink"], width=4)
    for q in range(3):
        kx = bx0 + 40 + q * 55; ky = by0 + 46; d.ellipse((kx - 18, ky - 18, kx + 18, ky + 18), fill=(255, 255, 255), outline=P["ink"], width=3)
        a = -2.3 + 1.6 * q + (0.6 * math.sin(t * 2 + q) if on else 0); d.line((kx, ky, kx + 14 * math.cos(a), ky + 14 * math.sin(a)), fill=P["ink"], width=3)
    lx, ly = cx, by0 + 104; r = 12 + 6 * ex
    d.ellipse((lx - r, ly - r, lx + r, ly + r), fill=(255, 60, 90) if on else (200, 200, 210), outline=P["ink"], width=2)
    if on: d.ellipse((lx - r - 10, ly - r - 10, lx + r + 10, ly + r + 10), outline=(255, 90, 130), width=2)
    sy = by1 - 52 + 8 * ex; d.ellipse((cx - 26, sy - 12, cx + 26, sy + 12), fill=(210, 214, 224), outline=P["ink"], width=3)
    fy = sy - 40 - 30 * (1 - ex)
    d.rounded_rectangle((cx - 40, fy - 22, cx + 70, fy + 6), 12, fill=P["acc"], outline=P["ink"], width=3)
    txt(d, X, (cx, by1 + 6), "NOISE KID  ·  FUZZ", 13, P["sub"], bold=True, anchor="ma")
    txt(d, X, (b[0] + 24, b[3] - 30), ("ON " if on else "OFF") + f"   CLICKS {flips:2d}", 14, P["hot"] if on else P["ink"], bold=True)
def kachi_kid(im, d, b, X):
    """ノイズの子: ペダルから飛び出した小さな子。こたえる高い声のシンセの音で跳ね、つぶれた音の間は体がざらざらにくずれる"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx = (x0 + x1) / 2; gy = y1 - 60
    HOPV = np.sort(np.concatenate([np.asarray(X.EVA, float), np.asarray(X.EVM, float), np.asarray(X.SPV, float)]))   # 30秒の中は答える声が少ないので、主役（かわいい音・つぶれた音）でも跳ねる
    jump = X.env(HOPV, t, 0.35); hop = 70 * jump; on = X.note_at(X.SPN, t) is not None
    bx = cx + 80 * math.sin(t * 0.9); by = max(y0 + 96, gy - 60 - hop)   # 跳んでも触角が枠の名前にかからない
    d.line((x0 + 10, gy, x1 - 10, gy), fill=P["ink"], width=3)
    d.ellipse((bx - 46, gy - 6, bx + 46, gy + 6), fill=X.lerp(P["soft"], P["ink"], 0.2 * (1 - jump)))
    rng = np.random.default_rng(int(t * 12))
    if on:
        for q in range(70):
            a = rng.uniform(0, 2 * math.pi); rr = 52 * math.sqrt(rng.uniform(0, 1)); px, py = bx + rr * math.cos(a), by + rr * math.sin(a) * 0.9; s_ = rng.integers(4, 10)
            d.rectangle((px, py, px + s_, py + s_), fill=[P["hot"], P["ans"], (255, 255, 255), P["acc"]][q % 4])
    else:
        d.ellipse((bx - 52, by - 46, bx + 52, by + 46), fill=X.lerp((255, 255, 255), P["ans"], 0.35), outline=P["ink"], width=4)
    d.line((bx - 10, by - 44, bx - 26, by - 82 + 8 * math.sin(t * 6)), fill=P["ink"], width=3); d.ellipse((bx - 34, by - 92 + 8 * math.sin(t * 6), bx - 18, by - 76 + 8 * math.sin(t * 6)), fill=P["hot"])
    d.line((bx + 12, by - 44, bx + 30, by - 80 + 8 * math.cos(t * 5)), fill=P["ink"], width=3); d.rectangle((bx + 24, by - 88 + 8 * math.cos(t * 5), bx + 38, by - 74 + 8 * math.cos(t * 5)), fill=P["acc"])
    blink = (t % 3.1) < 0.12
    for ex_ in (-18, 18):
        if blink: d.line((bx + ex_ - 7, by - 6, bx + ex_ + 7, by - 6), fill=P["ink"], width=3)
        else: d.rectangle((bx + ex_ - 6, by - 12, bx + ex_ + 6, by), fill=P["ink"])
    m = 6 + 10 * jump; d.rectangle((bx - 8, by + 12, bx + 8, by + 12 + m * 0.6), fill=P["hot"])
    txt(d, X, (b[0] + 24, b[3] - 30), f"HOPS {X.count(HOPV, t):3d}   {'GLITCH' if on else 'CUTE  '}", 13, P["hot"] if on else P["ink"])
def kachi_clock(im, d, b, X):
    """オルゴールの時計: 朝 5:16 の時計。主役の音の高さで、くし歯が1本ずつ光る（ペダルを踏むと歯がずれる）"""
    P = X.P; x0, y0, x1, y1 = inner(b); t = X.t; cx, cy = x0 + 95, (y0 + y1 - 30) / 2; R = min(85, (y1 - y0 - 40) / 2)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(255, 255, 255), outline=P["ink"], width=4)
    for q in range(12):
        a = q * math.pi / 6; d.line((cx + (R - 12) * math.sin(a), cy - (R - 12) * math.cos(a), cx + (R - 4) * math.sin(a), cy - (R - 4) * math.cos(a)), fill=P["ink"], width=3)
    sec = 16 * 60 + t; ma = 2 * math.pi * (sec / 3600); ha = 2 * math.pi * ((5 + sec / 3600) / 12); sa = 2 * math.pi * ((t / X.BP) / 60 % 1)
    d.line((cx, cy, cx + R * 0.5 * math.sin(ha), cy - R * 0.5 * math.cos(ha)), fill=P["ink"], width=6)
    d.line((cx, cy, cx + R * 0.78 * math.sin(ma), cy - R * 0.78 * math.cos(ma)), fill=P["ink"], width=4)
    d.line((cx, cy, cx + R * 0.85 * math.sin(sa), cy - R * 0.85 * math.cos(sa)), fill=P["hot"], width=2)
    on = X.note_at(X.SPN, t) is not None; pit = X.note_at(X.MAINN, t); pit = pit if pit is not None else X.note_at(X.SPN, t)
    tx0 = cx + R + 30; tw = (x1 - 10 - tx0) / 12
    for q in range(12):
        lit = pit is not None and int(pit) % 12 == q; L_ = 40 + 6 * q; off = (6 * math.sin(t * 30 + q) if on else 0)
        d.rectangle((tx0 + q * tw + 2, cy + 50 - L_ + off, tx0 + (q + 1) * tw - 4, cy + 50 + off), fill=(P["hot"] if on else P["acc"]) if lit else (225, 228, 236), outline=P["ink"])
    d.rectangle((tx0, cy + 50, x1 - 10, cy + 62), fill=P["ink"])
    nm = X.PCN[int(pit) % 12] if pit is not None else "--"
    txt(d, X, (b[0] + 24, b[3] - 30), f"05:{16 + int(t // 60):02d}:{int(t % 60):02d} AM   NOTE {nm}", 13)

GADGETS = dict(draftbox=draftbox, sendbtn=sendbtn, typespeed=typespeed, bowl=bowl, gauge=gauge, forecast=forecast, soapwand=soapwand, schoolclock=schoolclock, signal=signal, windkey=windkey, waltz6=waltz6, nightsky=nightsky,
               milk=milk, sweet=sweet, battery=battery, gear7=gear7, conveyor=conveyor, lamps=lamps, diary=diary, ecg=ecg, mailbox=mailbox, meteors=meteors, wishes=wishes,
               constellation=constellation, bell=bell, penguins=penguins, sirenwave=sirenwave, escapestaff=escapestaff, keyboard=keyboard, hideseek=hideseek,
               sheep=sheep, moonphase=moonphase, sleepdepth=sleepdepth, fridge=fridge, icecubes=icecubes, humwave=humwave,
               sodom_apple=sodom_apple, sodom_neon=sodom_neon, sodom_scent=sodom_scent,
               hito_eye=hito_eye, hito_watch=hito_watch, hito_heart=hito_heart, sakebu_mega=sakebu_mega, sakebu_meter=sakebu_meter, sakebu_type=sakebu_type,
               hanon_keys=hanon_keys, hanon_scale=hanon_scale, hanon_steps=hanon_steps,
               atl_sonar=atl_sonar, atl_depth=atl_depth, atl_tablet=atl_tablet,
               reika_thermo=reika_thermo, reika_flake=reika_flake, reika_ice=reika_ice,
               kachi_pedal=kachi_pedal, kachi_kid=kachi_kid, kachi_clock=kachi_clock)
