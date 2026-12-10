#!/usr/bin/env python3
"""顔アップ（肩から上）用のテトの切り抜き・第2版（2026-12-11 人間「トリミングが粗いのと右の髪の毛周り、1部背景の部分が残ってる」）。
前の版（teto_face_matte.py）は、白い背景から一度作った切り抜き（teto_matte）をもとにしていたので、
ふちのギザギザと、すきまに残った背景のかけらを後から直すしかなかった。ここでは、もとの白い背景の絵（/tmp/yt2/fr）から作り直す。
  1. 背景: 「白くて色のない所」のうち、絵の外につながる所。さらに、輪郭の中に閉じこめられた白い所でも、まわりがほとんど髪の赤で、顔（白目）の外にあるもの（ドリルと頭のすきま）
  2. α: 線画は白の上に描かれているので、背景とのさかいの帯では「近くのいちばん暗い線の色」と「白」のあいだのどこにあるかで α を決める（白に近いほど透明）
  3. 色: 白をまぜた分を引いて戻す（ふちに白いにじみが残らない）
  4. 小さな島（リボンの上の点など、面積の小さい切れはし）は消す
  5. 2倍にするときは、α をなめらかに拡大してから軽くぼかし、なめらかな S 字で締める（ふちが階段にならず、ぼやけもしない）
使い方: python3 teto_face_matte2.py <白い背景の絵のフォルダ（fr）> <出力フォルダ>
"""
import sys, os, cv2, numpy as np
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
X0, Y0, X1, Y1, S, P = 105, 15, 615, 470, 2.0, 8          # 前と同じ切り出し（顔と肩）。出力の大きさも前と同じ 1020×910
E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
only = [int(x) for x in os.environ.get("ONLY", "").split(",") if x]
for k in (only or range(240)):
    im = cv2.imread(f"{src}/{k + 1:03d}.png").astype(np.float32)                    # teto_matte の k 番は fr の k+1 番
    big = im
    lo = big.min(2); sat = big.max(2) - lo
    white = (lo > 228) & (sat < 22)                                                   # 背景の白（少しの汚れも入れる）
    near = (lo > 190) & (sat < 38)                                                    # 白に近い（ふちのにじみ）
    # 1. 外につながる白
    nb = ((lo > 234) & (sat < 24)).astype(np.uint8)                                  # 外の背景は「まっ白」でたどる（少し紫がかったリボンの灰色〔明るさ 220 ほど〕には入らない）
    nb_raw = nb.copy()
    nb = cv2.morphologyEx(nb, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3)))   # 1ピクセルの細い道は切る（リボンの白が外とつながって抜けないように）
    n, lab = cv2.connectedComponents(nb, connectivity=4)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    # 閉じこめられた白: まわりが髪の赤で、顔の外にあるものは背景
    R_, G_, B_ = big[..., 2], big[..., 1], big[..., 0]
    redhair = (R_ > G_ * 1.45 + 8) & (R_ > B_ * 1.15)
    yy, xx = np.mgrid[0:big.shape[0], 0:big.shape[1]]
    # 顔: 肌の大きなまとまり（首より上）を囲む形。白目・目のハイライトはこの中にある（テトが動いても顔についていく）
    skinm = ((R_ > G_ + 15) & (lo > 150) & (sat > 25) & (yy < 330)).astype(np.uint8)
    ns, labs, sts, _ = cv2.connectedComponentsWithStats(skinm, connectivity=8)
    face = np.zeros(lo.shape, bool)
    if ns > 1:
        big_ = 1 + int(np.argmax(sts[1:, cv2.CC_STAT_AREA]))
        hull = cv2.convexHull(np.argwhere(labs == big_)[:, ::-1].astype(np.int32))
        fm = np.zeros(lo.shape, np.uint8); cv2.fillConvexPoly(fm, hull, 1)
        face = cv2.erode(fm, E(21)) > 0                                                # ふちから 10 ピクセル内側（ほおと髪のさかいのすきまは顔に入れない）
    # 閉じこめられた白（外につながらない白）: もとの背景は「まっ白」（明るさ 250 以上をふくむ）。リボンは少し紫がかった灰色、白目は青みの白で、
    # どちらもまっ白にはならない。顔の中（白目・目のハイライト）以外で、まっ白をふくむ白いまとまりは、髪のすきまに見えている背景
    nb_raw = ((lo > 200) & (sat < 30)).astype(np.uint8)
    n4, lab4 = cv2.connectedComponents(nb_raw, connectivity=4)
    for q in range(1, n4):
        comp = lab4 == q
        ar = comp.sum()
        if ar < 2 or (comp & bg).sum() == ar: continue
        if (comp & bg).any():                                                           # 外の白につながっている細い所: まっ白（246 以上）だけを外から伸ばす（リボンの明るい所〔243 まで〕は残る）
            can = comp & (((lo >= 246)) | ((lo >= 230) & (sat <= 3)))     # 背景の白は色がまったくない（リボンの白は少し紫で sat 4 以上）
            for _ in range(300):
                g_ = (cv2.dilate(bg.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))) > 0) & can & ~bg
                if not g_.any(): break
                bg |= g_
            # 外から伸ばしても届かなかった「色のないまっ白」の小さなまとまり（すきまの奥）も、顔の外なら背景
            nr, lr = cv2.connectedComponents((comp & ~bg & (lo >= 226)).astype(np.uint8), connectivity=4)
            for r_ in range(1, nr):
                cr = lr == r_
                if cr.sum() < 4: continue
                yy_, xx_ = np.argwhere(cr).mean(0)
                if face[int(yy_), int(xx_)]: continue
                if np.percentile(lo[cr], 90) >= 250 or (lo[cr].mean() >= 234 and sat[cr].mean() <= 4.5): bg |= cr
            continue
        cy, cx = np.argwhere(comp).mean(0)
        v = lo[comp]
        if face[int(cy), int(cx)]:                                                     # 顔の中: 目のハイライト（小さい）・白目（青み）は残す。大きくて色のないまっ白（ほおと髪のすきま）だけ背景
            if ar >= 45 and sat[comp].mean() <= 2.5 and np.percentile(v, 90) >= 250: bg |= comp
            continue
        if (np.percentile(v, 90) >= 250 and v.mean() >= 236) or (v.mean() >= 234 and sat[comp].mean() <= 4.5): bg |= comp   # まっ白か、色のない明るい白（リボンは平均 220 ほどで少し紫）
        else:                                                                           # 髪と髪のあいだの細いくさび（線とまざって少し暗い）: 小さく細長く、青み（白目）がない
            ys_, xs_ = np.nonzero(comp); hh, ww = np.ptp(ys_) + 1, np.ptp(xs_) + 1
            bmr = (B_[comp] - R_[comp]).mean()
            if ar < 150 and max(hh, ww) / max(1, min(hh, ww)) >= 2.5 and abs(bmr) < 10 and np.percentile(v, 90) >= 230: bg |= comp
    if os.environ.get("DBG"): cv2.imwrite(f"/tmp/dbg_bg_{k:03d}.png", bg.astype(np.uint8) * 255); cv2.imwrite(f"/tmp/dbg_face_{k:03d}.png", face.astype(np.uint8) * 255)
    # 白に近い所で、背景にくっついているもの（にじみの帯）も背景側の候補にする
    band = (cv2.dilate(bg.astype(np.uint8), E(5)) > 0) & ~bg
    # 2. α: 帯の中では、近くのいちばん暗い色（線）と白のあいだの位置で決める
    dark = cv2.erode(lo, E(7))                                                        # 近くの線の明るさ
    a = np.ones(lo.shape, np.float32); a[bg] = 0.0
    t = np.clip((255.0 - lo) / np.maximum(255.0 - dark, 30.0), 0, 1)
    a = np.where(band, t, a)
    a = np.where(band & ~near, np.maximum(a, 0.0), a)
    # 3. 色: 白をまぜた分を引く
    col = np.where(a[..., None] > 0.02, (big - (1 - a[..., None]) * 255.0) / np.maximum(a[..., None], 0.02), big)
    col = np.clip(col, 0, 255)
    # 帯の中で色が白っぽく残った所は、すぐ内側の色で塗る（肌のふちの白い点）
    wl = band & (col.min(2) > 225)
    val = ((a > 0.98) & ~band).astype(np.float32)
    num = cv2.GaussianBlur(col * val[..., None], (0, 0), 1.6); den = cv2.GaussianBlur(val, (0, 0), 1.6)
    col = np.where((wl & (den > 0.05))[..., None], num / np.maximum(den, 1e-3)[..., None], col)
    # 肩のふちの欠け: もとの絵で、肩の線がとぎれて肌と線のあいだが白く抜けている所がある → 肩より下だけ、形を閉じて肌の色でうめる
    m_ = (a > 0.5).astype(np.uint8)
    add = (cv2.morphologyEx(m_, cv2.MORPH_CLOSE, E(13)) > 0) & (m_ == 0) & (yy > 330)
    if add.any():
        skinp = (a > 0.98) & (lo > 140) & (sat > 25) & (R_ > G_ + 10)
        sk = cv2.GaussianBlur(skinp.astype(np.float32), (0, 0), 3.0)
        fill = add & (sk > 0.15)
        num = cv2.GaussianBlur(col * skinp[..., None], (0, 0), 3.0)
        col = np.where(fill[..., None], num / np.maximum(sk, 1e-3)[..., None], col)
        a = np.where(fill, 1.0, a)
    # 4. 小さな島を消す
    mk = (a > 0.3).astype(np.uint8)
    n2, lab2, st, _ = cv2.connectedComponentsWithStats(mk, connectivity=8)
    keep = np.zeros(n2, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 40
    a = np.where(keep[lab2] | (mk == 0), a, 0.0)
    a = np.where((mk == 0) & (cv2.dilate((keep[lab2] & (mk > 0)).astype(np.uint8), E(3)) == 0), 0.0, a)
    # 切り出し
    sl = (slice(Y0 - P, Y1 + P), slice(X0 - P, X1 + P))
    col, a = col[sl], a[sl]
    # 5. 2倍
    H, W = a.shape; size = (int(W * S), int(H * S))
    pm = col * a[..., None]
    pm2 = cv2.resize(pm, size, interpolation=cv2.INTER_LANCZOS4)
    a2 = cv2.resize(a, size, interpolation=cv2.INTER_CUBIC)
    a2 = cv2.GaussianBlur(a2, (0, 0), 0.9)
    a2 = np.clip(a2, 0, 1); a2 = a2 * a2 * (3 - 2 * a2)                               # なめらかな S 字で締める
    a2 = np.clip((a2 - 0.08) / 0.84, 0, 1)
    c2 = pm2 / np.maximum(cv2.GaussianBlur(cv2.resize(a, size, interpolation=cv2.INTER_LANCZOS4), (0, 0), 0.01)[..., None], 0.02)
    c2 = np.clip(c2, 0, 255)
    bl = cv2.GaussianBlur(c2, (0, 0), 1.2); c2 = np.clip(c2 * 1.3 - bl * 0.3, 0, 255)  # 線を少し締める
    c2[a2 < 0.004] = 0
    out = np.dstack([c2, a2[..., None] * 255.0]).astype(np.uint8)
    out = out[2 * P:-2 * P, 2 * P:-2 * P]                                             # 前の版と同じ 1020×910
    cv2.imwrite(f"{dst}/{k:03d}.png", out, [cv2.IMWRITE_PNG_COMPRESSION, 1])
print("ok", dst)
