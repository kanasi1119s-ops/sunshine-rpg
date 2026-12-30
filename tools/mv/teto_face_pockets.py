#!/usr/bin/env python3
"""顔アップのテトの切り抜きの、仕上げ（2026-12-30）: teto_face_matte2.py のあとに残る、髪のすきまの白（ドリルと頭のあいだ・ドリルの上・毛先のあいだ）を、すき通らせる。
  ・「まっ白で色のない所」のうち、顔（目・歯）とリボンの外にあるものを、背景のとりこぼしと見なす
  ・ふちは、近くのいちばん暗い線の色と白のあいだのどこにあるかで、すき通る度合いを決める（線はのこる・白いにじみはのこらない）
使い方: python3 teto_face_pockets.py <teto_face_matte2 の出力フォルダ> <出力フォルダ>
"""
import sys, os, glob, cv2, numpy as np
src, dst = sys.argv[1:3]; os.makedirs(dst, exist_ok=True); E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n)); left = []; FACE = {}
for f in sorted(glob.glob(src + "/*.png")):
    im = cv2.imread(f, cv2.IMREAD_UNCHANGED).astype(np.float32); c, a = im[..., :3], im[..., 3]; H, W = a.shape; lo = c.min(2); sat = c.max(2) - lo; on = a > 100
    b, g, r = c[..., 0], c[..., 1], c[..., 2]
    skin = ((r > 215) & (g > 165) & (b > 140) & (r - b > 22) & (r - b < 95) & on).astype(np.uint8); skin[int(H * .72):] = 0; skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, E(5))
    n, lab, st, ce = cv2.connectedComponentsWithStats(skin, connectivity=8); j = 1 + int(np.argmax(st[1:, 4]))
    # 前髪で肌が2つに分かれるコマでも、両方の目が入るように、近くの肌のかたまりも合わせて囲む。目の高さでは、さらに外へ広げる（目じりの白を守る。ほおから下は、髪とのすきまがあるので広げない）
    js = [q for q in range(1, n) if st[q, 4] >= 500 and H * .33 < ce[q][1] < H * .69 and abs(ce[q][0] - ce[j][0]) < 210]; pts = cv2.findNonZero(np.isin(lab, js + [j]).astype(np.uint8)); hull = cv2.convexHull(pts); face = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(face, hull, 1)
    fy = np.nonzero(face.any(1))[0]; up = cv2.dilate(face, E(61)); up[int(fy[0] + .62 * (fy[-1] - fy[0])):] = 0; face = face | up; face = cv2.erode(face, E(21)) > 0
    FACE[os.path.basename(f)[:-4]] = face > 0
    # リボン: 右上の、いちばん大きい、うすい紫がかった白のかたまり
    L = ((lo > 175) & (sat < 48) & on).astype(np.uint8); L[:, :int(W * .5)] = 0; L[int(H * .42):] = 0; n, lab, st, ce = cv2.connectedComponentsWithStats(cv2.morphologyEx(L, cv2.MORPH_OPEN, E(3)), connectivity=4)
    rib = np.zeros((H, W), bool)
    for q in np.argsort(-st[1:, 4])[:8] + 1:      # リボン（2枚と結び目）は、青がみどりより 7 以上強い。とりこぼした背景の白は、6 より小さい
        if st[q, 4] >= 40 and (b - g)[lab == q].mean() > 6.6: rib |= lab == q
    rib = cv2.dilate(rib.astype(np.uint8), E(5)) > 0
    seed = (lo > 224) & (sat < 20) & on & ~face & ~rib; seed = cv2.morphologyEx(seed.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)); seed[int(H * .70):] = 0      # 服・腕の光は、さわらない
    for _ in range(3): seed = (((cv2.dilate(seed, E(5)) > 0) & (lo > 186) & (sat < 46) & on & ~face & ~rib) | (seed > 0)).astype(np.uint8)      # となりの、白に近い点へ、少し広げる
    seed[int(H * .72):] = 0; R = cv2.dilate(seed, E(9)) > 0; R &= ~face & ~rib
    dark = cv2.erode(lo, E(9)); al = np.clip((246 - lo) / np.maximum(40, 246 - np.minimum(dark, 150)), 0, 1); al = np.where(seed > 0, np.minimum(al, .06), al); al = np.where(R, al, 1.0).astype(np.float32); al = np.minimum(al, cv2.GaussianBlur(al, (0, 0), .8) + .12)
    al = np.where(al < .08, 0, al); k = np.maximum(al, .12)[..., None]; cc = np.where(R[..., None] & (al[..., None] < .98), np.clip((c - (1 - k) * 248) / k, 0, 255), c)
    out = np.dstack([cc, a * al]); m = (out[..., 3] > 110) & (cc.min(2) > 215) & (cc.max(2) - cc.min(2) < 22) & ~face & ~rib; m[int(H * .70):] = False; left.append(int(m.sum())); cv2.imwrite(f"{dst}/{os.path.basename(f)}", np.clip(out, 0, 255).astype(np.uint8))
# たしかめ（2026-11-07・11-22 人間「テトの目がかけてる」）: 目と口のまわりに、切り抜く前よりすき通った所ができていないか
bad = []
for f in sorted(glob.glob(src + "/*.png")):
    a0, a1 = (cv2.imread(x, cv2.IMREAD_UNCHANGED)[..., 3].astype(int) for x in (f, f"{dst}/{os.path.basename(f)}")); k = os.path.basename(f)[:-4]
    if (FACE[k] & (a0 - a1 > 8)).sum(): bad.append(k)
print("顔の中がすき通ったコマ", len(bad), bad[:20])
print("のこった白（1コマあたりの点の数）: いちばん多い", max(left), "平均", round(float(np.mean(left)), 1))
