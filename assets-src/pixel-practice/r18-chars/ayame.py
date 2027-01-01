"""アヤメ（第6章で加入する案内人）の立ち絵。手描き（画像生成AIは使っていない）。
薄紫の長いまっすぐな髪・額の飾り・紫の目・白い肌（docs/story/characters.md）。霜原の人なので、
毛皮の襟がついた灰白の長い外套に藍の内着、腰に細身の剣。使い方: このフォルダで python3 ayame.py"""
import math
from parts import *
from yuri import ramps as BASE, fixed as FIXED, EDGE as BEDGE

ramps = {**BASE,
    "hairA": ["#6a5a9a", "#9a8cc8", "#c4b8e8", "#ece4ff"],
    "coat": ["#8890a8", "#b4bcd0", "#dce2ee", "#ffffff"],
    "indigo": ["#241e4a", "#38306a", "#524890", "#746ab4"],
    "fur": ["#a8a0a8", "#d0c8d0", "#f4eef4", "#ffffff"],
    "silver": ["#586070", "#8890a0", "#c0c8d4", "#eef2f8"],
    "gem": ["#5a2a9a", "#8a50d0", "#c090ff", "#f0e0ff"],
}
fixed = {**FIXED, "skin": "#eddce8", "iris1": "#3a2266", "iris2": "#6a46a8", "iris3": "#a888e0", "iris4": "#f0e4ff",
         "brow": "#6a5a9a", "lash": "#281c48", "mouth": "#b06478", "blush": "#eab0c0"}
fixed.pop("skin")  # 肌は色の段（ramps）で指定する
ramps["skin"] = ["#b8909c", "#d8b8c4", "#f2e0e8", "#fff4f8"]
ramps["boots"] = ["#2c2a44", "#46445e", "#66647e", "#8a88a0"]
edge_boots = "#141224"
ramps["skinD"] = ["#c09aa8"] * 4
edge = {**BEDGE, "hairA": "#3a2c60", "coat": "#4a5068", "indigo": "#120c2a", "fur": "#6a6270",
        "boots": edge_boots, "silver": "#2c323c", "gem": "#2a104a", "skin": "#6a4450"}


def flat(bias, sway=0.0):
    """布の面の明暗。sway はひだの強さ。"""
    return lambda x, y, nx, ny: (nx * LIGHT[0]) * -0.55 + bias + sway * math.sin(nx * 8)


def ayame():
    im = Img(64, 104)
    # 後ろ髪（腰の下までまっすぐ。毛先は少し細く）
    def back(x, y, nx, ny):
        return -(nx * LIGHT[0]) * 0.35 + 0.12 + 0.2 * math.sin(x * 1.1) - 0.18 * ny
    poly(im, [(21, 18), (43, 18), (46, 34), (48, 52), (50, 70), (46, 74), (44, 66), (41, 72),
              (23, 72), (20, 66), (18, 74), (14, 70), (16, 52), (18, 34)], "hairA", "hairBack", shade=back)
    # 脚（外套の下からブーツ）
    legs(im, hip_y=70, knee_y=84, ankle_y=95, mat="indigo", xs=((29, 28.5, 28), (35, 35.5, 36)), r=(3.6, 3.0, 2.5))
    boots(im, mat="boots", cuff="fur", top=92)
    # 腕（体の横へ静かに下ろす）
    capsule(im, (41.5, 43), (45.5, 55), 3.2, 2.9, "coat", "armR", bulge=0.3)
    capsule(im, (45.5, 55), (45, 65), 2.9, 3.4, "coat", "armR2")
    ellipse(im, 45, 69, 2.6, 2.8, "skin", "handR")
    # 内着（藍）と長い外套（前が開いて、下へ広がる）
    poly(im, [(25, 41), (39, 41), (40, 52), (38, 60), (42, 88), (22, 88), (26, 60), (24, 52)], "indigo", "inner", shade=flat(0.2, 0.1))
    poly(im, [(23.5, 41), (29.5, 42), (30.5, 60), (26, 91), (17, 91), (22.5, 60), (23, 52)], "coat", "coatL", shade=flat(0.34, 0.14))
    poly(im, [(40.5, 41), (34.5, 42), (33.5, 60), (38, 91), (47, 91), (41.5, 60), (41, 52)], "coat", "coatR", shade=flat(0.2, 0.14))
    # すそと前の合わせの藍の縁取り
    for y in range(42, 92):
        for part in ("coatL", "coatR"):
            xs = [x for x in range(64) if im.part[y][x] == part]
            if not xs:
                continue
            inner = max(xs) if part == "coatL" else min(xs)
            im.set(inner, y, "indigo", 0.4, part)
            if y >= 87:
                for x in xs:
                    im.set(x, y, "indigo", 0.4 if y == 87 else 0.0, part)
    # 帯と留め金
    poly(im, [(24.5, 57), (39.5, 57), (39.5, 61), (24.5, 61)], "indigo", "sash", shade=lambda x, y, nx, ny: ny * -0.4 + 0.45)
    ellipse(im, 32, 59, 2.2, 2.0, "silver", "buckle")
    # 腰の細身の剣（左腰。帯に差し、さやは斜め下へ）
    capsule(im, (24.5, 61), (10, 86), 1.6, 1.3, "indigo", "sheath")
    capsule(im, (25, 60), (29.5, 52.5), 1.2, 1.2, "silver", "hilt")
    capsule(im, (21.8, 58.2), (28.2, 62.2), 1.0, 1.0, "silver", "guard")
    ellipse(im, 30, 51.5, 1.8, 1.8, "gem", "pommel")
    ellipse(im, 10, 86.5, 1.6, 1.6, "silver", "chape")
    # 左腕（手前）
    capsule(im, (22.5, 43), (18.5, 55), 3.2, 2.9, "coat", "armL", bulge=0.3)
    capsule(im, (18.5, 55), (19, 65), 2.9, 3.4, "coat", "armL2")
    for x0, x1, name in ((15.5, 22.5, "cuffA"), (41.5, 48.5, "cuffB")):
        poly(im, [(x0, 63), (x1, 63), (x1, 66.5), (x0, 66.5)], "indigo", name)
    ellipse(im, 19, 69, 2.6, 2.8, "skin", "handL")
    neck(im, 33, 41)
    # 毛皮の襟
    for cx, cy, r, name in ((24.5, 40.5, 4.0, "fur1"), (39.5, 40.5, 4.0, "fur2"), (28, 43, 3.4, "fur3"), (36, 43, 3.4, "fur4")):
        ellipse(im, cx, cy, r, r * 0.8, "fur", name)
    ellipse(im, 32, 45.5, 2.0, 2.4, "gem", "brooch")
    head(im, rx=10.2, ry=11.3)

    def hs(x, y, nx, ny):
        th = math.atan2(y + .5 - 17, x + .5 - 32)
        shine = 0.5 * max(0, 1 - math.hypot((x + .5 - 27) / 8, (y + .5 - 11) / 5))
        return -(nx * LIGHT[0] + ny * LIGHT[1]) * 0.45 + 0.18 + math.sin(th * 9) * 0.14 + shine
    # 顔の横に胸まで下りる房
    for sx in (-1, 1):
        capsule(im, (32 + sx * 11.3, 24), (32 + sx * 11.8, 52), 2.6, 1.5, "hairA", "lock" + str(sx), bulge=0.3)
    # 頭の髪（まん中分けで、額の飾りが見える）
    mass = [(20.6, 29), (19.6, 21), (21, 13.5), (25, 9), (32, 7), (39, 9), (43, 13.5), (44.4, 21), (43.4, 29)]
    inner = [(42, 27), (40.5, 22), (37, 18.5), (32, 16), (27, 18.5), (23.5, 22), (22, 27)]
    poly(im, mass + inner, "hairA", "hairMass", shade=hs)
    for y in range(8, 16):
        im.set(32, y, "hairA", -1.0, "hairMass")
    face(im, iris=("iris1", "iris2", "iris3", "iris4"), smile=False)
    # 額の飾り（銀の細い輪と紫の石）
    for x in range(23, 42):
        y = 18 + int(round(1.6 * (1 - ((x - 32) / 9.5) ** 2)))
        im.fixed(x, y, "circlet", "circlet")
    for x, y, k in ((31, 19, "circletGem"), (32, 19, "circletGem"), (31, 20, "circletGem"), (32, 20, "circletDark"), (32, 21, "circletDark"), (31, 18, "circletShine")):
        im.fixed(x, y, k, "circlet")
    return im


fixed.update({"circlet": "#c8d0e0", "circletGem": "#9a60e0", "circletDark": "#5a2a9a", "circletShine": "#f0e0ff"})

if __name__ == "__main__":
    seps = [("coatL", "armL"), ("coatR", "armR"), ("inner", "coatL"), ("inner", "coatR"), ("coatL", "sheath"),
            ("armL", "armL2"), ("fur1", "fur3"), ("fur2", "fur4"), ("hairBack", "armL"), ("hairBack", "armR"),
            ("hairBack", "coatL"), ("hairBack", "coatR"), ("sash", "coatL"), ("sash", "coatR")]
    seps = [s for s in seps if s != ("armL", "armL2")]
    print("色数", finish(ayame(), ramps, fixed, edge, seps, "ayame1"))
