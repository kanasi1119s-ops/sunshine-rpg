"""ドルン・カセン・エドレアの立ち絵。手描き（画像生成AIは使っていない）。
見た目は docs/story/characters.md と、会話の顔の設定（src/game/portrait/portraits.ts）の配色に合わせた。
使い方: このフォルダで python3 npc.py（dorun1 / kasen1 / edrea1 の .txt と pal-*.json を書き出す）"""
import math
from parts import *
from yuri import ramps as BASE, fixed as FIXED, EDGE as BEDGE


def flat(bias, sway=0.0):
    """布の面の明暗。sway はひだの強さ。"""
    return lambda x, y, nx, ny: (nx * LIGHT[0]) * -0.55 + bias + sway * math.sin(nx * 8)


def hair_shade(x, y, nx, ny):
    th = math.atan2(y + .5 - 17, x + .5 - 32)
    shine = 0.5 * max(0, 1 - math.hypot((x + .5 - 27) / 8, (y + .5 - 11) / 5))
    return -(nx * LIGHT[0] + ny * LIGHT[1]) * 0.45 + 0.18 + math.sin(th * 9) * 0.14 + shine


def palette(extra_ramps, extra_fixed, extra_edge):
    ramps = {**BASE, **extra_ramps}
    ramps["skinD"] = [extra_fixed.get("skinD", FIXED["skinD"])] * 4
    fixed = {**FIXED, **extra_fixed}
    fixed.pop("skinD")
    return ramps, fixed, {**BEDGE, **extra_edge}


def arms(im, mat, cuff, hand_y=69):
    for s, n in ((-1, "L"), (1, "R")):
        capsule(im, (32 + s * 9.5, 43), (32 + s * 13, 55), 3.3, 2.9, mat, "arm" + n, bulge=0.3)
        capsule(im, (32 + s * 13, 55), (32 + s * 12.8, 65), 2.9, 3.4, mat, "arm" + n + "2")
        poly(im, [(32 + s * 12.8 - 3.6, 63), (32 + s * 12.8 + 3.6, 63), (32 + s * 12.8 + 3.6, 66.5), (32 + s * 12.8 - 3.6, 66.5)], cuff, "cuff" + n)
        ellipse(im, 32 + s * 12.8, hand_y, 2.6, 2.8, "skin", "hand" + n)


def edging(im, parts, mat, hem_from, y0=42, y1=93):
    """外套の前の合わせと、すその縁取り。"""
    for y in range(y0, y1):
        for part in parts:
            xs = [x for x in range(64) if im.part[y][x] == part]
            if not xs:
                continue
            inner = max(xs) if part.endswith("L") else min(xs)
            im.set(inner, y, mat, 0.4, part)
            if y >= hem_from:
                for x in xs:
                    im.set(x, y, mat, 0.4 if y == hem_from else 0.0, part)


SEPS = [("coatL", "armL"), ("coatR", "armR"), ("inner", "coatL"), ("inner", "coatR"), ("sash", "coatL"), ("sash", "coatR"),
        ("hairBack", "armL"), ("hairBack", "armR"), ("hairBack", "coatL"), ("hairBack", "coatR")]


def dorun():
    """仲介人ドルン: なでつけた黒髪、金色の目、紫がかった丈の長い外套、手袋、薄い笑み。"""
    ramps, fixed, edge = palette(
        {"hair": ["#101014", "#20201f", "#3a3a44", "#70708a"],
         "coat": ["#341e38", "#5a3a5a", "#7c5680", "#a880a8"],
         "vest": ["#1c1820", "#302a36", "#4a4254", "#6a6078"],
         "boots": ["#121014", "#242028", "#3c3642", "#5a5262"],
         "skin": ["#a88872", "#c4a48c", "#d8c0a8", "#ecdccc"]},
        {"skinD": "#b09078", "iris1": "#5a4008", "iris2": "#a07c20", "iris3": "#c9a03a", "iris4": "#fff0b0",
         "brow": "#20201f", "lash": "#101014", "mouth": "#8a4448", "blush": "#d8c0a8"},
        {"hair": "#08080c", "coat": "#200c24", "vest": "#0c0a10", "boots": "#08060a", "skin": "#5a4034"})
    im = Img(64, 104)
    legs(im, hip_y=64, knee_y=80, ankle_y=95, mat="vest", xs=((29, 28, 27.5), (35, 36, 36.5)), r=(3.8, 3.1, 2.6))
    boots(im, mat="boots", cuff="gold", top=92)
    arms(im, "coat", "vest")
    for s in (-1, 1):  # 黒い手袋
        ellipse(im, 32 + s * 12.8, 69, 2.9, 3.1, "vest", "hand" + ("L" if s < 0 else "R"))
    poly(im, [(25, 40), (39, 40), (39, 66), (25, 66)], "vest", "inner", shade=flat(0.22, 0.08))
    poly(im, [(23, 40), (28.5, 41), (31, 58), (26, 90), (17, 90), (21.5, 58), (22, 52)], "coat", "coatL", shade=flat(0.34, 0.14))
    poly(im, [(41, 40), (35.5, 41), (33, 58), (38, 90), (47, 90), (42.5, 58), (42, 52)], "coat", "coatR", shade=flat(0.2, 0.14))
    edging(im, ("coatL", "coatR"), "gold", 88)
    for y in (46, 52, 58):  # 金のボタン
        im.set(32, y, "gold", 0.7, "inner"); im.set(32, y + 1, "gold", 0.0, "inner")
    neck(im, 33, 41)
    # 立てた高い襟
    poly(im, [(22, 34), (29, 40), (29, 45), (21.5, 43)], "coat", "collarL", shade=flat(0.5))
    poly(im, [(42, 34), (35, 40), (35, 45), (42.5, 43)], "coat", "collarR", shade=flat(0.3))
    poly(im, [(29, 40), (35, 40), (33.5, 46), (30.5, 46)], "shirt", "tie")
    head(im, rx=10.2, ry=11.3)
    # 後ろへなでつけた髪（額を広く出す）
    mass = [(21.5, 28), (20.4, 20), (22, 13), (26, 9.5), (33, 7.5), (40, 9), (43.5, 14), (43.8, 22), (42.5, 28)]
    inner = [(41.8, 24), (40.8, 18), (37, 15.5), (33, 17.5), (28, 15), (23.5, 18.5), (22.4, 25)]
    poly(im, mass + inner, "hair", "hairMass", shade=hair_shade)
    for k, (x0, y0) in enumerate(((27, 14), (32, 16), (37, 14))):  # くしの流れ
        for t in range(6):
            im.set(x0 + t, y0 - t, "hair", 1.0 if t in (2, 3) else -0.5, "hairMass")
    face(im, iris=("iris1", "iris2", "iris3", "iris4"), smile=False, lashes=False, blush=False)
    for x in range(26, 39):  # 細めた目（上まぶた）
        if im.part[24][x] == "eye":
            im.fixed(x, 24, "lash", "eye")
    for x in range(20, 44):
        if im.part[24][x] == "eye":
            im.fixed(x, 24, "lash", "eye")
    # 片側だけ上がった口元
    im.fixed(34, 33, "mouth", "mouth")
    return im, ramps, fixed, edge, "dorun1"


def kasen():
    """灯里支部長カセン: 白髪まじりの短い髪、丸眼鏡、青灰色の上着と肩掛け、胸に相談所の徽章。"""
    ramps, fixed, edge = palette(
        {"hair": ["#4e4a44", "#7a746a", "#a49e92", "#d0cabc"],
         "coat": ["#4c5c70", "#7a8fa6", "#9cb0c4", "#c8d8e6"],
         "shawl": ["#7a3c14", "#b4642a", "#d88c48", "#f4b878"],
         "pants": ["#34302c", "#4e4842", "#6c645a", "#8c8476"],
         "skin": ["#a8744c", "#c08e62", "#d9a878", "#ecc49c"]},
        {"skinD": "#b07c54", "iris1": "#3a2414", "iris2": "#6a4a2f", "iris3": "#9a7650", "iris4": "#f0dcc0",
         "brow": "#6a645a", "lash": "#2c1c10", "mouth": "#9a4a3c", "blush": "#d8906c"},
        {"hair": "#322e28", "coat": "#243040", "shawl": "#4a2008", "pants": "#1c1814", "skin": "#6a4028"})
    im = Img(64, 104)
    legs(im, hip_y=66, knee_y=81, ankle_y=95, mat="pants", xs=((28.8, 28, 27.5), (35.2, 36, 36.5)), r=(4.2, 3.5, 2.9))
    boots(im, mat="boots", cuff="leather", top=92)
    arms(im, "coat", "shirt")
    poly(im, [(25, 40), (39, 40), (39, 66), (25, 66)], "shirt", "inner", shade=flat(0.25, 0.06))
    poly(im, [(22.5, 40), (30, 41), (31, 56), (29.5, 76), (19.5, 76), (22, 58)], "coat", "coatL", shade=flat(0.34, 0.12))
    poly(im, [(41.5, 40), (34, 41), (33, 56), (34.5, 76), (44.5, 76), (42, 58)], "coat", "coatR", shade=flat(0.2, 0.12))
    edging(im, ("coatL", "coatR"), "leather", 74, y1=77)
    poly(im, [(23, 61), (41, 61), (41, 64.5), (23, 64.5)], "leather", "sash", shade=lambda x, y, nx, ny: ny * -0.4 + 0.35)
    ellipse(im, 32, 62.7, 2.0, 1.9, "gold", "buckle")
    neck(im, 33, 41)
    # 肩掛け（だいだい色）と、胸の徽章
    poly(im, [(22, 39), (29, 39), (32, 47), (35, 39), (42, 39), (45, 47), (35, 49), (32, 52), (29, 49), (19, 47)], "shawl", "shawl", shade=flat(0.32, 0.1))
    ellipse(im, 26.5, 53, 2.2, 2.2, "gold", "badge")
    head(im, rx=10.4, ry=11.3)
    mass = [(20.8, 30), (19.8, 20), (21.5, 13), (26, 9), (32, 7.8), (38, 9), (42.5, 13), (44.2, 20), (43.2, 30)]
    inner = [(42, 25), (40, 19), (35, 16.5), (28, 18.5), (24, 18), (22, 25)]
    poly(im, mass + inner, "hair", "hairMass", shade=hair_shade)
    for cx, cy in ((22, 27), (42, 27), (24, 13), (40, 13), (33, 9)):  # くせ毛
        ellipse(im, cx, cy, 3.0, 2.8, "hair", "hairTuft" + str(cx) + str(cy))
    face(im, iris=("iris1", "iris2", "iris3", "iris4"), smile=True, lashes=False)
    # 丸眼鏡（ふちだけ）とつる
    for ex in (26.8, 37.2):
        for a in range(0, 360, 6):
            x = int(ex + 4.2 * math.cos(math.radians(a))); y = int(26.8 + 3.9 * math.sin(math.radians(a)))
            im.fixed(x, y, "frame", "glasses")
    for x in (31, 32):
        im.fixed(x, 25, "frame", "glasses")
    for x in (21, 22, 42, 43):
        im.fixed(x, 26, "frame", "glasses")
    fixed["frame"] = "#5a4a30"
    return im, ramps, fixed, edge, "kasen1"


def edrea():
    """合議会代表エドレア: 黒に近い長い髪、銀の額飾り、灰色の目、紺の丈の長い衣と銀の縁、胸の合議会の飾り。"""
    ramps, fixed, edge = palette(
        {"hair": ["#16161f", "#2a2a3a", "#424258", "#74748e"],
         "coat": ["#24244a", "#3f3f6a", "#5a5a8c", "#8686b4"],
         "indigo": ["#15142a", "#222040", "#343258", "#504e78"],
         "mantle": ["#8c8a9c", "#b8b6c4", "#dcdae4", "#f8f6fc"],
         "silver": ["#586070", "#8890a0", "#c0c8d4", "#eef2f8"],
         "gem": ["#14304a", "#22587a", "#48a0c0", "#d0f4ff"],
         "boots": ["#14121c", "#24222e", "#3a3846", "#585664"],
         "skin": ["#b49c90", "#d0bcae", "#e5d6c6", "#f6ece0"]},
        {"skinD": "#bca498", "iris1": "#3c3c4a", "iris2": "#6a6a7c", "iris3": "#9a9aac", "iris4": "#f0f0f8",
         "brow": "#2a2a3a", "lash": "#14141c", "mouth": "#9a5460", "blush": "#d8b8b0"},
        {"hair": "#0a0a12", "coat": "#101030", "indigo": "#08081a", "mantle": "#54525e", "silver": "#2c323c",
         "gem": "#081c2c", "boots": "#08060c", "skin": "#62483e"})
    im = Img(64, 104)
    def back(x, y, nx, ny):
        return -(nx * LIGHT[0]) * 0.35 + 0.1 + 0.18 * math.sin(x * 1.1) - 0.15 * ny
    poly(im, [(21, 18), (43, 18), (45.5, 34), (46, 50), (42, 55), (22, 55), (18, 50), (18.5, 34)], "hair", "hairBack", shade=back)
    boots(im, mat="boots", cuff="silver", top=92)
    arms(im, "coat", "silver")
    poly(im, [(24, 40), (40, 40), (40, 58), (47, 97), (17, 97), (24, 58)], "coat", "robe", shade=flat(0.28, 0.16))
    poly(im, [(29, 42), (35, 42), (36.5, 97), (27.5, 97)], "indigo", "inner", shade=flat(0.22, 0.08))
    for y in range(43, 98):
        xs = [x for x in range(64) if im.part[y][x] == "inner"]
        if xs:
            im.set(min(xs) - 1, y, "silver", 0.4, "robe"); im.set(max(xs) + 1, y, "silver", 0.1, "robe")
    for x in range(17, 48):
        if im.part[95][x] in ("robe", "inner"):
            im.set(x, 95, "silver", 0.4, "robe")
    poly(im, [(24.5, 58), (39.5, 58), (39.5, 61.5), (24.5, 61.5)], "silver", "sash", shade=lambda x, y, nx, ny: ny * -0.4 + 0.3)
    neck(im, 33, 41)
    # 白い肩衣と、合議会の飾り
    poly(im, [(24, 39), (29, 39), (32, 45), (35, 39), (40, 39), (46, 48), (38, 50), (32, 54), (26, 50), (18, 48)], "mantle", "mantle", shade=flat(0.36, 0.08))
    for x, y in ((25, 47), (27, 49), (29, 50), (35, 50), (37, 49), (39, 47)):
        im.set(x, y, "silver", 0.0, "mantle")
    ellipse(im, 32, 51, 2.4, 2.6, "gem", "brooch")
    head(im, rx=10.0, ry=11.3)
    for sx in (-1, 1):
        capsule(im, (32 + sx * 11.0, 23), (32 + sx * 10.8, 47), 2.4, 1.6, "hair", "lock" + str(sx), bulge=0.3)
    mass = [(20.8, 29), (19.8, 20), (21.5, 13), (25.5, 9), (32, 7), (38.5, 9), (42.5, 13), (44.2, 20), (43.2, 29)]
    inner = [(42, 27), (41, 20), (36, 16), (29, 17), (24, 21), (22, 27)]
    poly(im, mass + inner, "hair", "hairMass", shade=hair_shade)
    face(im, iris=("iris1", "iris2", "iris3", "iris4"), smile=False, blush=False)
    for x in range(22, 43):
        y = 17 + int(round(1.6 * (1 - ((x - 32) / 10) ** 2)))
        im.fixed(x, y, "circlet", "circlet")
    for x, y, k in ((31, 18, "circletShine"), (32, 18, "circletGem"), (31, 19, "circletGem"), (32, 19, "circletGem")):
        im.fixed(x, y, k, "circlet")
    fixed.update({"circlet": "#c8d0e0", "circletGem": "#48a0c0", "circletShine": "#d0f4ff"})
    return im, ramps, fixed, edge, "edrea1"


if __name__ == "__main__":
    for build in (dorun, kasen, edrea):
        im, ramps, fixed, edge, name = build()
        print(name, "色数", finish(im, ramps, fixed, edge, SEPS, name))
