#!/usr/bin/env python3
"""顔アップ（肩から上）用のテトの切り抜きを作り直す（2026-12-09 人間「顔アップのやつトリミングやり直し。粗い」）。
前の作り方（/tmp/tc/clean_matte.py、2026-12-07）は、切り抜きの α を「0 か 255」の2値にしてから2倍にしていたので、
ふちが階段のようにギザギザになり、ふちの1〜2ピクセルを線の色で塗りなおしていた分、輪郭が太く粗く見えた。
ここでは:
  ・ふちは、もとの切り抜き（teto_matte2.py が白い背景から計算した、なめらかな α）をそのまま使う
  ・内側の穴（白目・リボンなどで α が薄くなった所）だけを、形をふさいだマスクの内側で α=1 にする（ふちから 3 ピクセル以上内側だけ）
  ・2倍にするときは、色に α をかけてから拡大し、あとで α で割る（ふちに背景の色がにじまない）。α は Lanczos で拡大して、ふちを 0.6 ピクセルだけぼかす
  ・色は軽くシャープにする（拡大でぼやけた線を戻す）。α にはシャープをかけない（ジリジリの元）
使い方: python3 teto_face_matte.py <もとの切り抜きのフォルダ（teto_matte）> <出力フォルダ>
"""
import sys, os, cv2, numpy as np
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
X0, Y0, X1, Y1, S, P = 105, 15, 615, 470, 2.0, 8          # 前と同じ切り出し（顔と肩）。出力の大きさも前と同じ 1020×910
E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
for k in range(240):
    im = cv2.imread(f"{src}/{k:03d}.png", cv2.IMREAD_UNCHANGED)[Y0 - P:Y1 + P, X0 - P:X1 + P].astype(np.float32)
    rgb, a = im[..., :3], im[..., 3] / 255.0
    m = (a > 0.24).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, E(5))
    ff = m.copy(); h, w = m.shape; mk = np.zeros((h + 2, w + 2), np.uint8); cv2.floodFill(ff, mk, (0, 0), 255); filled = m | cv2.bitwise_not(ff)
    inner = cv2.erode(filled, E(7)) > 0                     # ふちから 3 ピクセル以上内側
    hole = inner & (a < 0.98)
    if hole.any():                                          # 内側の薄い所: 色はまわりから埋め、α は 1 に
        rgb = cv2.inpaint(rgb.astype(np.uint8), (hole & (a < 0.5)).astype(np.uint8) * 255, 3, cv2.INPAINT_TELEA).astype(np.float32) if (hole & (a < 0.5)).any() else rgb
        a = np.where(inner, 1.0, a)
    # ふちの白いにじみ: α が薄いふちで色が明るい所は、白い背景が混ざった色 → ふちの線の色（こげ茶がかった黒）に寄せ、α も少し内側へ寄せる
    edge = (a < 0.95) & (a > 0.0)
    light = rgb.min(2) > 150
    LINE = np.array([42, 34, 44], np.float32)
    rgb = np.where((edge & light)[..., None], LINE * 0.7 + rgb * 0.3, rgb)
    a = np.where(inner, a, np.clip((a - 0.3) / 0.7, 0, 1))
    pm = rgb * a[..., None]                                  # α をかけた色で拡大
    big_pm = cv2.resize(pm, None, fx=S, fy=S, interpolation=cv2.INTER_LANCZOS4)
    big_a = np.clip(cv2.resize(a, None, fx=S, fy=S, interpolation=cv2.INTER_LANCZOS4), 0, 1)
    big_a = cv2.GaussianBlur(big_a, (0, 0), 0.6)
    col = np.clip(big_pm / np.maximum(big_a[..., None], 1e-3), 0, 255)
    bl = cv2.GaussianBlur(col, (0, 0), 1.4); col = np.clip(col * 1.35 - bl * 0.35, 0, 255)
    col[big_a < 0.004] = 0
    out = np.dstack([col, big_a * 255]).astype(np.uint8)[2 * P:-2 * P, 2 * P:-2 * P]
    cv2.imwrite(f"{dst}/{k:03d}.png", out, [cv2.IMWRITE_PNG_COMPRESSION, 1])
print("ok", dst)
