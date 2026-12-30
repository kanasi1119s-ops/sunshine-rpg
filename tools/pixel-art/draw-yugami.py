"""「灯里の歪み」（最初のボス）と「初源の歪み」（裏ボス）の戦闘の絵（128×128）を、図形を重ねて描く。

画像生成AIに接続できないときの手描き。出力: assets-src/monsters/<id>/final.{txt,json}
使い方（リポジトリの最上位で）: python3 tools/pixel-art/draw-yugami.py
そのあと editor-draw.mjs で確かめ、monster_batch.py done / export → export-game-data.mjs。
"""
import json
import math
import os
import random

N = 128
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class Art:
    def __init__(self):
        self.g = [["."] * N for _ in range(N)]

    def put(self, x, y, c):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.g[y][x] = c

    def blob(self, inside, ramp, light, outline, flow=None):
        """inside(x,y) が真の場所を塗る。ramp は暗い→明るいの色の並び。light=(cx,cy,r) は明るい所。"""
        cells = {(x, y) for y in range(N) for x in range(N) if inside(x, y)}
        cx, cy, r = light
        for x, y in cells:
            v = 1 - math.hypot(x - cx, y - cy) / r
            if flow:
                v += flow(x, y)
            v = max(0.0, min(0.999, v)) * len(ramp)
            i = int(v)
            # 色の境目は市松模様でなじませる
            if v - i > 0.7 and (x + y) % 2 == 0 and i + 1 < len(ramp):
                i += 1
            self.g[y][x] = ramp[i]
        for x, y in cells:
            if any((x + dx, y + dy) not in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                self.g[y][x] = outline

    def ellipse(self, cx, cy, rx, ry, ramp, outline, light=None):
        light = light or (cx - rx * 0.4, cy - ry * 0.5, max(rx, ry) * 1.7)
        self.blob(lambda x, y: ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1, ramp, light, outline)

    def poly(self, pts, ramp, outline, light=None):
        def inside(x, y):
            hit = False
            for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
                if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                    hit = not hit
            return hit

        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        light = light or (min(xs), min(ys), math.hypot(max(xs) - min(xs), max(ys) - min(ys)) * 1.2)
        self.blob(inside, ramp, light, outline)

    def tentacle(self, pts, w0, w1, ramp, outline):
        """3次ベジェ曲線に沿って、太さが変わる腕・尾を描く。"""
        path = []
        for k in range(121):
            t = k / 120
            x, y = (sum(c * p[i] for c, p in zip(((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3), pts)) for i in (0, 1))
            path.append((x, y, w0 + (w1 - w0) * t))
        cells = {}
        for px, py, w in path:
            for y in range(int(py - w - 1), int(py + w + 2)):
                for x in range(int(px - w - 1), int(px + w + 2)):
                    d = math.hypot(x - px, y - py)
                    if d <= w and 0 <= x < N and 0 <= y < N:
                        # 左上から光が当たる向き
                        side = ((px - x) + (py - y)) / (2 * w + 0.01)
                        cells[(x, y)] = max(cells.get((x, y), -9), (1 - d / (w + 0.01)) * 0.7 + side * 0.7)
        for (x, y), v in cells.items():
            i = int(max(0.0, min(0.999, v + 0.15)) * len(ramp))
            self.g[y][x] = ramp[i]
        for x, y in cells:
            if any((x + dx, y + dy) not in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                self.g[y][x] = outline

    def line(self, x1, y1, x2, y2, c, only=None):
        steps = int(max(abs(x2 - x1), abs(y2 - y1))) + 1
        for k in range(steps + 1):
            x, y = round(x1 + (x2 - x1) * k / steps), round(y1 + (y2 - y1) * k / steps)
            if 0 <= x < N and 0 <= y < N and (only is None or self.g[y][x] in only):
                self.g[y][x] = c

    def crack(self, x, y, angle, length, c, only, rng):
        for _ in range(length // 4):
            nx = x + math.cos(angle) * 4 + rng.uniform(-1.5, 1.5)
            ny = y + math.sin(angle) * 4 + rng.uniform(-1.5, 1.5)
            self.line(x, y, nx, ny, c, only)
            x, y = nx, ny

    def save(self, eid, pal):
        d = f"{ROOT}/assets-src/monsters/{eid}"
        os.makedirs(d, exist_ok=True)
        used = sorted({c for row in self.g for c in row if c != "."})
        open(f"{d}/final.txt", "w").write("\n".join("".join(r) for r in self.g) + "\n")
        json.dump({c: pal[c] for c in used}, open(f"{d}/final.json", "w"))
        print(eid, len(used), "色")


def shard(a, cx, cy, w, h, ramp, outline):
    a.poly([(cx, cy - h), (cx + w, cy), (cx, cy + h), (cx - w, cy)], ramp, outline)
    a.line(cx - 1, cy - h + 2, cx - 1, cy + h - 3, ramp[-1], set(ramp))


def chapter0():
    """灯り石の力が乱れて生まれた異形。割れた灯り石を、ねじれた紫の影が抱えこんでいる。"""
    rng = random.Random(7)
    pal = {
        "k": "#0c0612", "a": "#1d0f2c", "b": "#321a4a", "c": "#4c2a6c", "d": "#6c3f92", "e": "#9460b8", "f": "#c490dc",
        "g": "#5a2408", "h": "#a04a0c", "i": "#e08418", "j": "#ffc040", "l": "#fff0a8", "w": "#ffffff",
        "r": "#d8305c", "s": "#801838", "q": "#48403c", "t": "#8c8078", "u": "#c8bcb0",
    }
    body = ["a", "b", "c", "d", "e"]
    stone = ["g", "h", "i", "j", "l"]
    a = Art()
    # 足もとのうねる影
    for pts, w in [([(62, 96), (38, 104), (30, 124), (8, 116)], 8), ([(66, 96), (92, 104), (96, 124), (120, 114)], 8),
                   ([(62, 100), (68, 114), (52, 120), (46, 126)], 7), ([(66, 100), (70, 112), (86, 118), (80, 126)], 5)]:
        a.tentacle(pts, w, 1.2, body[:4], "k")
    # 後ろの炎のようなたてがみ
    for pts, w in [([(46, 50), (26, 40), (40, 22), (22, 10)], 10), ([(60, 36), (50, 20), (70, 14), (60, 2)], 10),
                   ([(80, 48), (104, 40), (88, 20), (108, 8)], 10), ([(40, 66), (20, 62), (22, 46), (8, 40)], 8),
                   ([(88, 66), (110, 64), (104, 44), (121, 36)], 8)]:
        a.tentacle(pts, w, 0.8, body[:4], "k")
    # 胴
    a.ellipse(64, 66, 35, 37, body, "k", (46, 42, 66))
    for k in range(7):
        ang = -2.9 + k * 0.95
        a.crack(64 + math.cos(ang) * 22, 66 + math.sin(ang) * 24, ang, 12, "f", set(body), rng)
    # 腕と、かぎ爪
    for side in (-1, 1):
        x = lambda v: 64 + side * v
        a.tentacle([(x(28), 58), (x(52), 52), (x(60), 70), (x(48), 92)], 9, 4.5, body, "k")
        for dx, dy in [(-9, 13), (0, 16), (8, 11)]:
            a.tentacle([(x(48), 91), (x(48 + dx * 0.9), 92), (x(48 + dx), 92 + dy * 0.6), (x(48 + dx * 0.6), 92 + dy)],
                       3.8, 0.6, ["q", "t", "u"], "k")
    # 割れた灯り石（体の真ん中）
    a.ellipse(64, 77, 17, 21, ["a", "a", "b"], "k")
    a.poly([(64, 56), (77, 71), (73, 89), (64, 97), (55, 89), (51, 71)], stone, "g", (58, 68, 36))
    a.poly([(64, 62), (70, 73), (64, 88), (58, 73)], ["i", "j", "l", "l"], "h", (62, 70, 22))
    a.line(63, 68, 63, 80, "w")
    for x1, y1, x2, y2 in [(64, 56, 68, 66), (68, 66, 62, 74), (62, 74, 70, 84), (70, 84, 66, 96), (62, 74, 52, 76)]:
        a.line(x1, y1, x2, y2, "k")
    # ひとつ目
    a.ellipse(64, 42, 15, 11, ["a"], "k")
    a.ellipse(64, 43, 12, 8, ["t", "u", "u", "w"], "k")
    a.ellipse(65, 43, 6, 7, ["s", "r", "r"], "s")
    a.ellipse(65, 43, 1.8, 5.5, ["k"], "k")
    a.put(62, 40, "w"), a.put(61, 40, "w"), a.put(62, 41, "w")
    a.tentacle([(45, 36), (55, 27), (70, 29), (83, 37)], 3, 2, ["a", "b", "c"], "k")
    # まわりに浮く、灯り石のかけら
    for cx, cy, w, h in [(9, 20, 4, 8), (120, 17, 4, 8), (32, 14, 3, 5), (94, 12, 2, 4), (12, 102, 3, 6), (115, 104, 3, 5)]:
        shard(a, cx, cy, w, h, stone, "g")
    for _ in range(46):
        x, y = rng.randrange(6, 122), rng.randrange(4, 122)
        if a.g[y][x] == ".":
            a.put(x, y, rng.choice(["d", "e", "j", "f"]))
    a.save("chapter0-yugami", pal)


def deep():
    """砕けた「灯の環」から最初に生まれた歪み。割れた金の環を背に、目を閉じて涙を流し続ける。"""
    rng = random.Random(11)
    pal = {
        "k": "#05040c", "a": "#10102a", "b": "#1c2048", "c": "#2c356c", "d": "#445494", "e": "#6c80bc", "f": "#a4bce4",
        "g": "#4a340c", "h": "#866218", "i": "#c49830", "j": "#f0d060", "l": "#fff4c0",
        "m": "#1c6c84", "n": "#38b8c8", "o": "#a0f0f0", "w": "#ffffff",
        "p": "#585478", "q": "#8c88ac", "r": "#c4c0dc", "s": "#ece8f8", "v": "#70285c",
    }
    robe = ["a", "b", "c", "d", "e"]
    gold = ["g", "h", "i", "j", "l"]
    a = Art()
    # 割れた「灯の環」（3つに分かれて背に浮かぶ）
    cx, cy = 64, 52
    for a0, a1 in [(-198, -108), (-96, -18), (-2, 58), (122, 148)]:
        def ring(x, y, a0=a0, a1=a1):
            d = math.hypot(x - cx, y - cy)
            ang = math.degrees(math.atan2(y - cy, x - cx))
            jag = ((x * 7 + y * 13) % 9) - 4
            return 42 <= d <= 51 and any(a0 + jag <= v <= a1 + jag for v in (ang, ang - 360, ang + 360))

        a.blob(ring, gold, (24, 8, 112), "g")
    for k in range(28):
        ang = k * math.tau / 28
        x, y = cx + math.cos(ang) * 46.5, cy + math.sin(ang) * 46.5
        for dx, dy in ((0, 0), (1, 0), (0, 1)):
            if a.g[int(y + dy)][int(x + dx)] in ("h", "i", "j", "l"):
                a.put(x + dx, y + dy, "g")
    # すその帯（下へたれる影）
    for pts, w in [([(46, 82), (30, 100), (34, 114), (14, 125)], 8), ([(82, 82), (98, 100), (94, 114), (114, 125)], 8),
                   ([(56, 90), (46, 108), (58, 114), (46, 127)], 8), ([(72, 90), (82, 108), (70, 114), (82, 127)], 8),
                   ([(64, 94), (64, 110), (62, 118), (64, 127)], 7)]:
        a.tentacle(pts, w, 1, robe[:4], "k")
    # ころも（しずくの形）
    a.poly([(64, 12), (76, 20), (84, 40), (88, 64), (98, 92), (84, 108), (64, 100), (44, 108), (30, 92), (40, 64), (44, 40), (52, 20)],
           robe, "k", (44, 24, 96))
    for x1, y1, x2, y2 in [(48, 62, 38, 96), (54, 74, 50, 102), (80, 62, 90, 96), (74, 74, 78, 102)]:
        a.line(x1, y1, x2, y2, "a", set(robe))
        a.line(x1 + 1, y1, x2 + 1, y2, "e", set(robe))
    # 両腕は、胸の前で光をかこむ
    for side in (-1, 1):
        x = lambda v: 64 + side * v
        a.tentacle([(x(20), 50), (x(46), 62), (x(36), 88), (x(12), 80)], 8, 4, robe, "k")
        for k, (ex, ey) in enumerate([(2, 70), (0, 76), (1, 83), (5, 88)]):
            a.tentacle([(x(13), 79), (x(9), 75 + k * 3), (x(7), ey), (x(ex), ey)], 2.2, 0.6, ["p", "q", "r"], "k")
    # 胸の光（大きな涙の形の核）
    a.ellipse(64, 76, 12, 13, ["b", "m", "m"], "k")
    a.poly([(64, 62), (69, 71), (73, 79), (70, 85), (64, 88), (58, 85), (55, 79), (59, 71)], ["m", "n", "o", "w"], "m", (62, 76, 22))
    a.put(61, 75, "w"), a.put(61, 76, "w"), a.put(62, 74, "w")
    # フードと、白い面
    a.ellipse(64, 34, 17, 21, ["k", "a"], "c")
    a.poly([(52, 24), (64, 19), (76, 24), (77, 36), (72, 47), (64, 54), (56, 47), (51, 36)], ["p", "q", "r", "s"], "a", (56, 24, 40))
    # 閉じた目（下がり目）と、流れる涙
    for side in (-1, 1):
        x = lambda v: int(63.5 + side * v + (0.5 if side > 0 else -0.5))
        for px, py in [(3, 33), (4, 34), (5, 34), (6, 35), (7, 35), (8, 35), (9, 34), (10, 34)]:
            a.put(x(px), py, "k")
            a.put(x(px), py - 1, "p")
        a.line(x(4), 29, x(10), 27, "p")
        for y in range(36, 58):
            a.put(x(6 + (y > 46)), y, "o" if y % 6 < 3 else "n")
        a.ellipse(x(7), 60, 1.6, 2.4, ["n", "o", "w"], "m")
    a.line(63, 36, 63, 42, "q")
    a.line(60, 46, 67, 46, "p")
    a.put(59, 47, "p"), a.put(68, 47, "p")
    # ひたいの割れ目
    a.crack(64, 20, math.pi / 2, 12, "v", {"p", "q", "r", "s"}, rng)
    # ころもの中に浮かぶ、うすい面影（のみこんできた気配）
    for fx, fy in [(47, 56), (83, 52), (42, 82), (86, 86), (54, 96), (76, 97)]:
        for dx, dy, c in [(-2, 0, "f"), (-1, 0, "f"), (2, 0, "f"), (3, 0, "f"), (-2, 1, "d"), (3, 1, "d"), (0, 4, "e"), (1, 4, "e")]:
            a.put(fx + dx, fy + dy, c)
    # 環のかけらと、光の粒
    for px, py, w, h in [(12, 84, 3, 7), (116, 82, 3, 7), (22, 104, 2, 4), (106, 104, 2, 5), (64, 3, 3, 3)]:
        shard(a, px, py, w, h, gold, "g")
    for _ in range(60):
        x, y = rng.randrange(4, 124), rng.randrange(2, 124)
        if a.g[y][x] == ".":
            a.put(x, y, rng.choice(["e", "f", "j", "n"]))
    a.save("deep-yugami", pal)


if __name__ == "__main__":
    chapter0()
    deep()
