# 夕暮れのベランダ（旭さんが画像生成AIで作った動画 1280×720・24fps・10秒）を、ドット絵の質にする。
# 2026-11-30 旭さん「動画の質を2枚目に送ったドット絵の質に変えて」（2枚目＝ベッドでスマホの絵。1ドット＝約4画素・平らな塗り・色数をしぼる・
#   グラデーションに細かい網目（ディザ）・形のまわりの暗い縁）
# 使い方: python3 gen.py <フレームの入ったフォルダ（src_001.png…）> <出力 anim.json> [<見本のPNGを出すフォルダ>]
# やること（1フレームごと）:
#   1) 塗りを平らにする（bilateral を2回）→ 線が消えないように少しくっきりさせる（アンシャープ）
#   2) 320×180 に縮める（1ドット＝4画素。INTER_AREA）
#   3) 全フレーム共通のパレット（Lab の k-means・PAL 色）に、4×4 の網目（Bayer）を少し混ぜて置きかえる
#      （網目の位置は全フレームで同じ。フレームごとに色が変わってちらつかないように、パレットも共通）
#   4) 暗い縁: 明るさが大きくちがう境目で、暗いほうのドットをさらに少し暗くする（形がくっきりする）
#   5) ちらつき止め: 元の絵がほとんど変わっていないドットは、前のフレームの色のまま（縁取りの前の色で。縁取りは毎フレーム決め直す）
# 出力: ドット絵エディタで組み立てる anim.json（動かない所＝全フレームでいちばん多い色、動く所＝それと違うドットだけ）。
#   組み立て: node tools/pixel-practice/editor-anim.mjs anim.json <出力>（エディタの書き出した各フレームから動画を作る）
import sys, os, json, glob
import numpy as np, cv2

src, out = sys.argv[1], sys.argv[2]
prev_dir = sys.argv[3] if len(sys.argv) > 3 else None
W, H, PX = (int(v) for v in os.environ.get("GRID", "320x180x4").split("x"))
PAL = int(os.environ.get("PAL", "96"))
DITHER, EDGE_L, EDGE_K, STILL = float(os.environ.get("DITHER", "4.0")), 38.0, 0.72, float(os.environ.get("STILL", "6.0"))
files = sorted(glob.glob(os.path.join(src, "src_*.png")))


def small(img):
    a = cv2.bilateralFilter(img, 9, 40, 9); f = cv2.bilateralFilter(a, 9, 30, 9)
    sh = cv2.addWeighted(f, 1.8, cv2.GaussianBlur(f, (0, 0), 2.0), -0.8, 0)
    return cv2.cvtColor(cv2.resize(sh, (W, H), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2LAB).astype(np.float32)


smp = [small(cv2.imread(f)) for f in files[::20]]
cv2.setRNGSeed(5)
_, _, CEN = cv2.kmeans(np.concatenate([s.reshape(-1, 3) for s in smp]), PAL, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 50, 0.3), 3, cv2.KMEANS_PP_CENTERS)
BAYER = np.tile(np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) / 16 - 0.47, (H // 4 + 1, W // 4 + 1))[:H, :W]


def q(L): return ((L[:, :, None, :] - CEN[None, None]) ** 2).sum(-1).argmin(-1)


def nb_max(a):
    """上下左右のとなりの最大（端はくり返さない）"""
    p = np.pad(a, 1, mode="edge")
    return np.maximum.reduce([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]])


frames_idx, prev_idx, prev_lab = [], None, None
for n, f in enumerate(files):
    L = small(cv2.imread(f))
    Ld = L.copy(); Ld[:, :, 0] += BAYER * DITHER
    base = q(Ld)
    # ちらつき止めは縁取りの前の色にかける（縁取りはとなりで決まるので、毎フレーム決め直す。古い縁が残らないように）
    #   動いている所（前のフレームの元の絵から 4 以上変わったドットの、まわり2ドットまで）は止めない（古い形が残らないように）
    if prev_idx is not None:
        moving = cv2.dilate((np.sqrt(((L - prev_raw) ** 2).sum(-1)) > 4).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        still = (~moving) & (np.sqrt(((L - prev_lab) ** 2).sum(-1)) < STILL)
        base = np.where(still, prev_idx, base); prev_lab = np.where(still[:, :, None], prev_lab, L)
    else:
        prev_lab = L
    prev_idx = base; prev_raw = L
    lum = CEN[base][:, :, 0]
    dark = (nb_max(lum) - lum) > EDGE_L
    idx = base
    if dark.any():
        o = CEN[base].copy(); o[dark, 0] *= EDGE_K; idx = np.where(dark, q(o), base)
    frames_idx.append(idx.astype(np.int16))
    if prev_dir and n in (0, 120, 239):
        bgr = cv2.cvtColor(CEN[idx].astype(np.uint8), cv2.COLOR_LAB2BGR)
        cv2.imwrite(os.path.join(prev_dir, f"prev_{n:03d}.png"), cv2.resize(bgr, (W * PX, H * PX), interpolation=cv2.INTER_NEAREST))

A = np.stack(frames_idx)[int(os.environ.get("SKIP", "0")):]          # ループ動画: 2周ぶん入れて2周めだけ使う（つなぎ目でも、ちらつき止めの状態が続くように）
used = np.unique(A); remap = -np.ones(PAL, int); remap[used] = np.arange(len(used)); A = remap[A]
pal = cv2.cvtColor(CEN[used][None].astype(np.uint8), cv2.COLOR_LAB2RGB)[0]
flat = A.reshape(len(A), -1)
bg = np.array([np.bincount(flat[:, i], minlength=len(used)).argmax() for i in range(flat.shape[1])]).reshape(H, W)
frames = [np.where(a == bg, -1, a) for a in A]
print(f"色 {len(used)}・{len(A)}フレーム・動く所 平均 {np.mean([(fr >= 0).mean() for fr in frames]) * 100:.1f}%")
json.dump({"palette": ["#%02x%02x%02x" % tuple(c) for c in pal], "bg": bg.tolist(), "frames": [fr.tolist() for fr in frames],
           "dur": 42, "names": ["動かない所", "動く所"]}, open(out, "w"))
