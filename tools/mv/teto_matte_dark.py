#!/usr/bin/env python3
"""暗い背景（なめらかなグラデーション）のテトの動画のコマを切り抜く（2026-12-07。人間「テトの周りは切り抜いて使って」「肩から上だけ」「手は映らないように」）。
白い背景用の teto_matte2.py とは別。新しい動画（3D の重音テト・暗い紺の背景・1280×720）のために作った。

しくみ（「既知の背景」の切り抜き）:
  1. 背景の板: 全コマから「暗くて青みのある点」（＝背景）だけを集め、x・y の4次式で背景の色をなめらかに近似する（ふちの暗さ＝ビネットも入る）
  2. α: 各点の色が背景の板からどれだけ離れているか（3色のいちばん大きい差）で決める。差 LO 以下＝背景、HI 以上＝テト、そのあいだはなめらかに
     黒いリボン・黒い腕カバーも、背景（紺）とは色がちがうので残る
  3. テトの中の穴（暗い影など）は埋め、テトにつながっていない小さな点（ちり）は消す
  4. ふちの色は、背景の色をとりのぞいた本当の色に戻す（F = (C − (1−α)B) / α）→ 紺のにじみが残らない
  5. 肩から上の四角（BOX）だけを切り出し、倍率 SC で大きくする
使い方: python3 teto_matte_dark.py <コマのフォルダ（001.png…）> <出力フォルダ> <x0,y0,x1,y1> <倍率>
"""
import sys, os, glob, cv2, numpy as np
SRC, OUT = sys.argv[1], sys.argv[2]
X0, Y0, X1, Y1 = map(int, sys.argv[3].split(",")); SC = float(sys.argv[4])
LO, HI = float(os.environ.get("MATTE_LO", "8")), float(os.environ.get("MATTE_HI", "22"))
os.makedirs(OUT, exist_ok=True)
files = sorted(glob.glob(os.path.join(SRC, "[0-9][0-9][0-9].png")))
H, W = cv2.imread(files[0]).shape[:2]

# ---- 1. 背景の板 ----
yy, xx = np.mgrid[0:H, 0:W]; u = xx / W - 0.5; v = yy / H - 0.5
terms = [u ** i * v ** j for i in range(5) for j in range(5 - i)]
pts, cols = [], []
rng = np.random.default_rng(1)
for f in files[::6]:
    im = cv2.imread(f).astype(np.float32)                   # BGR
    b, g, r = im[..., 0], im[..., 1], im[..., 2]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    m = (b > r + 3) & (lum < 75) & (lum > 5)
    ys, xs = np.where(m); sel = rng.choice(len(ys), min(6000, len(ys)), replace=False)
    pts.append((ys[sel], xs[sel])); cols.append(im[ys[sel], xs[sel]])
ys = np.concatenate([p[0] for p in pts]); xs = np.concatenate([p[1] for p in pts]); C = np.concatenate(cols)
A = np.stack([t[ys, xs] for t in terms], 1)
keep = np.ones(len(ys), bool)
for _ in range(3):                                          # はずれ値（背景でない点）を落としながら合わせ直す
    coef = np.linalg.lstsq(A[keep], C[keep], rcond=None)[0]
    res = np.abs(A @ coef - C).max(1); keep = res < max(6.0, np.percentile(res[keep], 90))
plate = np.stack([sum(c * t for c, t in zip(coef[:, ch], terms)) for ch in range(3)], 2).astype(np.float32)
print("背景の板: 点", int(keep.sum()), "残りの差の中央値", round(float(np.median(res[keep])), 2))

# ---- 1b. 背景の板を、コマどうしで細かく直す（2026-12-07 人間「エリ消えてます」）----
#   式で近似した板は、テトの体の近くで少し明るくずれ、影になった襟（背景より少し明るいだけ）を背景と見まちがえた。
#   背景は動かないので、テトが動いてその点が見えているコマ（青みがあって暗い）の色の中央値を、その点の本当の背景にする
stack = []
for f in files[::3]:
    im = cv2.imread(f)[Y0:Y1, X0:X1].astype(np.float32)
    b, g, r = im[..., 0], im[..., 1], im[..., 2]; lum = 0.299 * r + 0.587 * g + 0.114 * b
    m = (b > r + 3) & (lum < 60) & (np.abs(im - plate[Y0:Y1, X0:X1]).max(2) < 14)
    im[~m] = np.nan; stack.append(im)
med = np.nanmedian(np.stack(stack), 0)
cnt = np.sum(~np.isnan(np.stack([s_[..., 0] for s_ in stack])), 0)
B = np.where((cnt >= 3)[..., None], med, plate[Y0:Y1, X0:X1]).astype(np.float32)
B = cv2.GaussianBlur(B, (0, 0), 2.0)
print("背景の板（コマから）: 見えている点", round(float((cnt >= 3).mean()) * 100, 1), "%")
del stack
# ---- 2〜5. 1コマずつ ----
k3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
for i, f in enumerate(files):
    im = cv2.imread(f).astype(np.float32)[Y0:Y1, X0:X1]
    d = np.abs(im - B).max(2)
    hue = np.abs((im[..., 0] - im[..., 2]) - (B[..., 0] - B[..., 2]))    # 背景は青み（B>R）。黒いリボンの影などの「青くない暗さ」もテトとして拾う
    d = np.maximum(d, 1.6 * hue)
    d = cv2.GaussianBlur(d, (0, 0), 0.8)                    # 動画の圧縮のざらつきで、ふちがちらつかないように
    a = np.clip((d - LO) / (HI - LO), 0, 1)
    # 外の背景＝「画面のふちから、背景に近い色（差 < BGT）の点だけを通って届く所」。リボンの下の暗い影のように、
    #   背景に似ていても外から届かない所はテトの一部として残す（人間「リボンのところ切り取られてる」）
    BGT = float(os.environ.get("MATTE_BGT", "10"))
    low = (d < BGT).astype(np.uint8)
    n, lab = cv2.connectedComponents(low, connectivity=4)
    edge = np.unique(np.concatenate([lab[0, :], lab[:, 0], lab[:, -1]])); edge = edge[edge > 0]
    outside = np.isin(lab, edge)
    # 外から届かない暗いすき間のうち、色が背景と同じ「青み」（B−R が大きい）ものは背景（髪の巻きとほおのあいだなど）。
    #   リボンの下の影は赤み〜灰色（B−R が小さい）なので残る（人間「右側の髪の毛と頬の間は黒いグレーの背景残ってる」）
    if n > 1:
        area = np.bincount(lab.ravel(), minlength=n)
        br = np.bincount(lab.ravel(), weights=(im[..., 0] - im[..., 2]).ravel(), minlength=n) / np.maximum(area, 1)
        pocket = (area > 80) & (br >= 7.0); pocket[0] = False; pocket[edge] = False
        outside |= pocket[lab]
    # 襟: 首のうしろの襟は影でほぼ背景と同じ色になる → 体（明るいシャツ・肌）の凸包の中は、背景と決めない
    #   （人間「エリも切り取られてる」）。凸包は胸から下（四角の下 40%）の明るい点だけで作る
    lum = 0.114 * im[..., 0] + 0.587 * im[..., 1] + 0.299 * im[..., 2]
    hgt = lum.shape[0]; torso = np.zeros(lum.shape, np.uint8)
    sat = im.max(2) - im.min(2)
    yy0 = int(hgt * 0.6); torso[yy0:] = ((lum[yy0:] > 70) & (lum[yy0:] < 200) & (sat[yy0:] < 22)).astype(np.uint8)   # 灰色のシャツと襟だけ（肩の肌は入れない）
    torso = cv2.morphologyEx(torso, cv2.MORPH_OPEN, k3)
    cs, _ = cv2.findContours(torso, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if cs:
        hull = np.zeros(lum.shape, np.uint8); cv2.fillPoly(hull, [cv2.convexHull(np.vstack([c for c in cs if cv2.contourArea(c) > 300] or [max(cs, key=cv2.contourArea)]))], 1)
        outside &= ~(hull.astype(bool))
    for _ in range(2):                                       # 外の背景から、ふちの帯（数ピクセル）だけを、α のなめらかな所にする
        outside_d = cv2.dilate(outside.astype(np.uint8), k3) > 0
    band = cv2.dilate(outside.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 0
    a = np.where(outside, 0.0, np.where(band, np.maximum(a, 0.0), 1.0)).astype(np.float32)
    body = (a > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(body, connectivity=8)
    if n > 1:                                                # テトから離れたちり（小さなまとまり）は消す
        keepc = np.zeros(n, bool); keepc[1 + np.argmax(st[1:, 4])] = True; keepc[1:] |= st[1:, 4] > 1500
        a = np.where(keepc[lab] | (cv2.dilate(keepc[lab].astype(np.uint8), k3) > 0), a, 0.0).astype(np.float32)
    a = cv2.medianBlur((a * 255).astype(np.uint8), 5).astype(np.float32) / 255   # リボンのまわりの小さなちらつき（点々）をならす
    a[-1, :] = np.maximum(a[-1, :], a[-2, :])                # 下のふち（四角で切った所）はそのまま
    am = np.maximum(a, 1e-3)[..., None]
    F = np.clip((im - (1 - a[..., None]) * B) / am, 0, 255)
    F = np.where(a[..., None] > 0.02, F, 0)
    big = cv2.resize(F, None, fx=SC, fy=SC, interpolation=cv2.INTER_LANCZOS4)
    ab = cv2.resize(a, None, fx=SC, fy=SC, interpolation=cv2.INTER_LINEAR)
    o = np.dstack([np.clip(big, 0, 255), np.clip(ab * 255, 0, 255)]).astype(np.uint8)
    cv2.imwrite(os.path.join(OUT, f"{i:03d}.png"), o, [cv2.IMWRITE_PNG_COMPRESSION, 1])
print("ok", len(files), "コマ", o.shape)
