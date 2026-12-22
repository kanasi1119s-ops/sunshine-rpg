#!/usr/bin/env python3
"""緑の背景の3Dテト（人間が渡した 1280×720・10秒・240コマ）で、縦の歌の動画（1080×1920・24コマ/秒）を作る。2026-12-22
人間「夜明けの窓口の3分以内の動画もください。これはテト動画でお願いいたします」
決まりごと（これまで人間が言ったこと）:
  ・3Dのテトは緑の背景の版を使う。胸元まで写し、手を上げるコマは一切使わない（手は映さない）。まわりは切り抜く（ふちはきれいに）
  ・口も体も、元の動画のコマを並べ直すだけで動かす（口の切り貼り・はずみ・ゆれは足さない）。口は歌詞の母音に合わせる
  ・縦の画面は、上に歌詞の枠・下にテト。上と下の横幅をそろえ、すき間なくくっつける（上の枠を上のレイヤーにして少し重ねる）
しくみ:
  1. 口の追跡: 肌の重心から顔の位置を出し、その下の「暗い赤（口の中）」のかたまりの幅と高さを測る（閉じた口＝0）
  2. 口の形の見本（このテトの口を測って決めた）: あ (55,21)・い (56,11)・う (25,15)・え (52,15)・お (24,21)・閉じる (0,0)
  3. コマの並び: teto_mv.py と同じ考え（となりのコマへ進む＝自然、向きを変える・止まる・離れたコマへ飛ぶは少し不自然、口の形のちがいは不自然）を動的計画法で解く
  4. 切り抜き: 緑の強さ（G − max(R,B)）から α を作り、ふちの緑を消す（despill）。ふちを 1 ピクセルだけ締めてなめらかにする
使い方: python3 teto_green_mv.py <曲.json（vocals と .kana がある）> <歌入りの mp3> <歌詞の行の json> <出力 mp4> [--cut "0-44,100-140"]
  歌詞の行の json: {"title": .., "en": .., "lines": [[始まりの小節, "日本語", "English"], ...]}
"""
import sys, os, json, re, math, argparse, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("song"); ap.add_argument("mp3"); ap.add_argument("lines"); ap.add_argument("out")
ap.add_argument("--src", default="/tmp/tg/fr"); ap.add_argument("--cut", default="")
ap.add_argument("--hands", default="108-152")                                   # 手が胸の前に来るコマ（0 から数える）。使わない
a = ap.parse_args()
FPS = 24; W, H = 1080, 1920
song = json.load(open(a.song)); BPM = song["bpm"]; BAR = 4 * 60 / BPM
kana = json.load(open(a.song + ".kana")); LN = json.load(open(a.lines))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.mp3], capture_output=True, text=True).stdout)
N = int(dur * FPS)

# ---- 1. 口の追跡 ----
K = 240
def src(k): return cv2.imread(f"{a.src}/{k + 1:03d}.png")
mw = np.zeros(K); mh = np.zeros(K); small = []
for k in range(K):
    im = src(k); I = im.astype(int); B_, G_, R_ = I[..., 0], I[..., 1], I[..., 2]
    skin = (R_ > 200) & (G_ > 175) & (B_ > 150) & (R_ - B_ < 70)
    ys, xs = np.nonzero(skin[150:450, 450:820]); cx, cy = int(xs.mean()) + 450, int(ys.mean()) + 150
    y0, y1, x0, x1 = cy + 22, cy + 78, cx - 60, cx + 60
    reg = I[y0:y1, x0:x1]; b, g, r = reg[..., 0], reg[..., 1], reg[..., 2]
    m = (((r + g + b) / 3 < 150) & (r > g + 20) & (g < 150)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m); best = None
    for i in range(1, n):
        if st[i, 4] < 12 or st[i, 2] > 80 or abs(cen[i][0] - 60) > 25: continue
        d = abs(cen[i][0] - 60) + abs(cen[i][1] - 25)
        if best is None or d < best[0]: best = (d, i)
    if best: mw[k], mh[k] = st[best[1], 2], st[best[1], 3]
    gy = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32); gy[y0:y1, x0:x1] = 128   # 口のちがいは姿勢の差に入れない
    small.append(cv2.resize(gy[0:600, 340:940], (60, 60), interpolation=cv2.INTER_AREA).ravel())
small = np.array(small)
D = np.sqrt(((small[:, None, :] - small[None, :, :]) ** 2).mean(2))
Dn = D / np.median([D[k, k + 1] for k in range(K - 1)])
h0, h1 = map(int, a.hands.split("-")); OK = np.ones(K, bool); OK[h0:h1 + 1] = False

# ---- 2. コマごとにほしい口（歌詞の母音） ----
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lyric_mouth as LM
starts = {}
for v in song["vocals"]:
    t = 0.0
    for tok in v["notes"].split():
        p = tok.split(":"); L = float(re.match(r"[0-9.]+", p[1]).group(0))
        if not tok.startswith("R") and len(p) >= 3: starts.setdefault(round(t, 3), L)
        t += L
tl = ["n"] * N; prev = "n"
for i, (bt, k) in enumerate(kana):
    L = starts.get(round(bt, 3)) or min(2.0, (kana[i + 1][0] - bt) if i + 1 < len(kana) else 1.0)
    if i + 1 < len(kana): L = min(L, kana[i + 1][0] - bt)
    s, e = bt * 60 / BPM, (bt + L) * 60 / BPM; vw = LM.vowel(k) or prev
    for q in range(max(0, int(round(s * FPS))), min(N, int(round(e * FPS)))): tl[q] = vw
    if LM.kata2hira(k)[:1] in LM.LIPS and int(round(e * FPS)) - int(round(s * FPS)) >= 3: tl[int(round(s * FPS))] = "n"
    prev = vw
q = 0
while q < N:                                                                    # 0.6 秒より短い休みは「息つぎ」（口は軽くゆるむだけ）
    if tl[q] == "n":
        j = q
        while j < N and tl[j] == "n": j += 1
        if 0 < q and j < N and (j - q) < 0.6 * FPS:
            for z in range(q, j): tl[z] = "r"
        q = j
    else: q += 1
VOW = "naiueor"
PROTO = {"n": (0, 0), "a": (55, 21), "i": (56, 11), "u": (25, 15), "e": (52, 15), "o": (24, 21)}
CK = np.zeros((7, K))
for ci, c in enumerate(VOW):
    if c == "r": CK[ci] = 0.3 * (mh > 18); continue
    pw, ph = PROTO[c]; dist = np.minimum(np.sqrt(((mw - pw) / 8) ** 2 + ((mh - ph) / 4) ** 2), 5)
    CK[ci] = (1.3 if c == "n" else 1.05) * dist
CK[:, ~OK] = 1e6                                                                # 手のコマは使わない
cls = np.array([VOW.index(c) for c in tl])

# ---- 3. コマの並び（状態 = コマ × 進む向き）----
REV, HOLD, JUMP, JNEAR = 4.0, 1.2, 3.0, 1.6
S = 2 * K; kk = np.arange(S) % K; dd = np.arange(S) // K
T = np.full((S, S), np.inf)
for s_ in range(S):
    k, d = kk[s_], dd[s_]
    if not OK[k]: continue
    nx = k + (1 if d == 0 else -1)
    if 0 <= nx < K and OK[nx]: T[s_, nx + K * d] = 0.0
    bk = k + (-1 if d == 0 else 1)
    if 0 <= bk < K and OK[bk]: T[s_, bk + K * (1 - d)] = REV
    T[s_, s_] = HOLD
    for j in np.where((Dn[k] < JNEAR) & (np.abs(np.arange(K) - k) > 2) & OK)[0]:
        for d2 in (0, 1): T[s_, j + K * d2] = min(T[s_, j + K * d2], JUMP + 0.8 * Dn[k, j])
CH = 96; usage = np.zeros(K); path = np.zeros(N, int); start = None; diag = np.arange(S)
for c0 in range(0, N, CH):
    c1 = min(N, c0 + CH + 48); extra = 0.008 * usage[kk]
    cost = CK[cls[c0]][kk] + extra
    if start is not None: cost = np.where(np.arange(S) == start, 0.0, np.inf)
    back = np.zeros((c1 - c0, S), np.int16); hold = np.zeros(S)
    for i in range(c0 + 1, c1):
        tot = cost[:, None] + T; tot[diag, diag] += hold * HOLD
        arg = np.argmin(tot, 0); best = tot[arg, diag]; hold = np.where(arg == diag, hold + 1, 0)
        cost = best + CK[cls[i]][kk] + extra; back[i - c0] = arg; cost -= cost[np.isfinite(cost)].min()
    p_ = np.zeros(c1 - c0, int); p_[-1] = int(np.argmin(cost))
    for i in range(c1 - c0 - 1, 0, -1): p_[i - 1] = back[i, p_[i]]
    e_ = min(CH, c1 - c0); path[c0:c0 + e_] = p_[:e_]; start = p_[e_] if e_ < c1 - c0 else None
    usage *= 0.75; np.add.at(usage, kk[p_[:e_]], 1.0)
seq = kk[path]
near = np.argmin(np.stack([np.sqrt(((mw - PROTO[c][0]) / 8) ** 2 + ((mh - PROTO[c][1]) / 4) ** 2) for c in VOW[:6]]), 0)
sg = (cls > 0) & (cls < 6)
print(f"手のコマ {int((~OK[seq]).sum())}・歌っていない所で閉じている {np.mean(near[seq][cls == 0] == 0):.0%}・母音の形が合っている {np.mean(near[seq][sg] == cls[sg]):.0%}"
      f"・飛び {int(np.sum(np.abs(np.diff(seq)) > 1))} 回・止まり {int(np.sum(np.diff(seq) == 0))} コマ（全 {N}）")

# ---- 4. 画面 ----
JP = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"; JPM = "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc"
INB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; INR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
FC = {}
def F(p, s):
    if (p, s) not in FC: FC[(p, s)] = ImageFont.truetype(p, s, index=0) if p.endswith(".ttc") else ImageFont.truetype(p, s)
    return FC[(p, s)]
PX, PY, PW, PH = 120, 60, 840, 860                  # 上の歌詞の枠
CX, CY, CW, CHh = 120, PY + PH - 24, 840, 830       # 下のテトの枠（上の枠の下に 24 ピクセルもぐりこむ）
ACC = (255, 172, 112); NAVY = (18, 24, 46)
# 背景（夜明けの空: 紺 → むらさき → だいだい）
yy = np.linspace(0, 1, H)[:, None]
c0_, c1_, c2_ = np.array([16, 20, 44]), np.array([58, 48, 96]), np.array([236, 150, 110])
col = np.where(yy < 0.55, c0_ + (c1_ - c0_) * (yy / 0.55), c1_ + (c2_ - c1_) * ((yy - 0.55) / 0.45))
BG = np.repeat(col[:, None, :], W, 1).reshape(H, W, 3).astype(np.uint8)
rng = np.random.default_rng(3)
for _ in range(90):                                                             # 夜明け前の小さな星（上のほうだけ）
    x, y = int(rng.integers(0, W)), int(rng.integers(0, int(H * 0.45))); r_ = float(rng.uniform(0.6, 1.8))
    cv2.circle(BG, (x, y), int(round(r_)), (235, 235, 255), -1, cv2.LINE_AA)
BGB = cv2.cvtColor(BG, cv2.COLOR_RGB2BGR)
def rrect_mask(w, h, r):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return np.asarray(m).astype(np.float32) / 255
# テトの枠の中（明るい朝の色）
cg = np.linspace(0, 1, CHh)[:, None]
card = (np.array([255, 241, 228]) * (1 - cg) + np.array([250, 214, 196]) * cg)[:, None, :].repeat(CW, 1)
CARD = cv2.cvtColor(card.astype(np.uint8), cv2.COLOR_RGB2BGR).astype(np.float32); CMASK = rrect_mask(CW, CHh, 30)[..., None]
SX0, SY0, SX1, SY1 = 340, 0, 940, 590               # 元の動画から切り出す所（髪の上から胸元まで。腕カバーより上）
SC = 1.36; TW, TH = int((SX1 - SX0) * SC), int((SY1 - SY0) * SC); TX = (CW - TW) // 2; TY = CHh - TH
_f = src(0).astype(np.float32); _sp = _f[..., 1] - np.maximum(_f[..., 0], _f[..., 2])
KEY = np.median(_f[_sp > 60], 0)                                                # 緑の背景の色
cache = {}
def teto(k):
    if k in cache: return cache[k]
    im = src(k)[SY0:SY1, SX0:SX1].astype(np.float32); b, g, r = im[..., 0], im[..., 1], im[..., 2]
    spill = g - np.maximum(r, b)
    al = 1 - np.clip((spill - 12) / (52 - 12), 0, 1)                          # 緑が強いほど透明
    al = cv2.erode(al, np.ones((3, 3), np.uint8)); al = cv2.GaussianBlur(al, (3, 3), 0.8)   # ふちを1ピクセル締めて、なめらかに
    al = np.clip((al - 0.05) / 0.9, 0, 1)
    a3 = np.maximum(al, 1e-3)[..., None]
    im = np.clip((im - (1 - a3) * KEY) / a3, 0, 255)                          # ふちの色から緑の背景の分を引いて、本当の色に戻す
    b, g, r = im[..., 0], im[..., 1], im[..., 2]
    im = np.dstack([b, np.minimum(g, np.maximum(r, b) + 6), r])               # 残った緑みを消す（despill）
    im = cv2.resize(im, (TW, TH), interpolation=cv2.INTER_AREA); al = cv2.resize(al, (TW, TH), interpolation=cv2.INTER_AREA)[..., None]
    if len(cache) > 260: cache.clear()
    cache[k] = (im, al); return cache[k]
# 歌詞の枠（行ごとに作っておく）
def fit(text, path, size, maxw):
    while size > 20 and F(path, size).getlength(text) > maxw: size -= 2
    return F(path, size)
def wrap_en(text, font, maxw):
    out, cur = [], ""
    for w_ in text.split():
        t_ = (cur + " " + w_).strip()
        if font.getlength(t_) > maxw and cur: out.append(cur); cur = w_
        else: cur = t_
    return out + ([cur] if cur else [])
lines = LN["lines"]
def panel(li):
    im = Image.new("RGBA", (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, PW - 1, PH - 1), 34, fill=NAVY + (236,), outline=ACC + (150,), width=3)
    d.text((48, 40), "SUNSHINE PIXEL SOUND", font=F(INB, 22), fill=ACC)
    d.text((46, 78), LN["title"], font=F(JP, 66), fill=(255, 255, 255))
    d.text((48, 168), LN["en"], font=F(INB, 34), fill=(205, 212, 240))
    d.text((48, 214), "Vocal: Kasane Teto（重音テト）", font=F(JPM, 24), fill=(150, 158, 190))
    d.line((48, 268, PW - 48, 268), fill=(255, 255, 255, 50), width=2)
    if li is None:
        d.text((PW // 2, 470), "♪", font=F(JP, 90), fill=(255, 255, 255, 200), anchor="mm")
    else:
        if li > 0 and lines[li - 1][0] >= lines[li][0] - 2.5:
            pj = lines[li - 1][1]; d.text((48, 300), pj, font=fit(pj, JPM, 32, PW - 96), fill=(150, 158, 190))
        j = lines[li][1]; f = fit(j, JP, 56, PW - 96); d.text((48, 380), j, font=f, fill=(255, 255, 255))
        fe = F(INR, 32); y = 380 + f.size + 34
        for ln in wrap_en(lines[li][2], fe, PW - 96): d.text((48, y), ln, font=fe, fill=ACC); y += 44
        if li + 1 < len(lines) and lines[li + 1][0] <= lines[li][0] + 2.5:
            nj = lines[li + 1][1]; d.text((48, 660), nj, font=fit(nj, JPM, 30, PW - 96), fill=(110, 118, 150))
    return np.asarray(im).astype(np.float32)
PANELS = {}
def panel_at(t):
    bar = t / BAR; li = None
    for i, (b0, _, _) in enumerate(lines):
        nxt = lines[i + 1][0] if i + 1 < len(lines) else b0 + 4
        if b0 - 0.25 <= bar < min(nxt, b0 + 4) - 0.25: li = i
    if li not in PANELS: PANELS[li] = panel(li)
    return li
segs = [(0, N)]
if a.cut: segs = [(int(float(x.split("-")[0]) * BAR * FPS), min(N, int(float(x.split("-")[1]) * BAR * FPS) if float(x.split("-")[1]) * BAR < dur - 0.5 else N)) for x in a.cut.split(",")]
total = sum(e - s for s, e in segs)
tmpv = a.out + ".v.mp4"
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmpv], stdin=subprocess.PIPE)
CROSS = int(0.2 * FPS); done = 0; last_li = "x"; fade_from = None; fade_i = 0
for s0, s1 in segs:
    for f in range(s0, s1):
        t = f / FPS; fr = BGB.copy().astype(np.float32)
        # テトの枠
        c = CARD.copy(); im, al = teto(int(seq[f])); c[TY:TY + TH, TX:TX + TW] = im * al + c[TY:TY + TH, TX:TX + TW] * (1 - al)
        reg = fr[CY:CY + CHh, CX:CX + CW]; fr[CY:CY + CHh, CX:CX + CW] = c * CMASK + reg * (1 - CMASK)
        # 歌詞の枠（行が変わるときは 0.2 秒で入れかえる）
        li = panel_at(t)
        if li != last_li:
            fade_from = PANELS.get(last_li) if last_li != "x" else None; fade_i = 0; last_li = li
        P = PANELS[li]
        if fade_from is not None and fade_i < CROSS: w_ = (fade_i + 1) / CROSS; P = fade_from * (1 - w_) + P * w_; fade_i += 1
        pa = P[..., 3:4] / 255; reg = fr[PY:PY + PH, PX:PX + PW]; fr[PY:PY + PH, PX:PX + PW] = P[..., [2, 1, 0]] * pa + reg * (1 - pa)
        out = fr.astype(np.uint8)
        # 進みぐあい（切り出したあとの長さで）
        x0p, x1p, yb = PX + 48, PX + PW - 48, PY + PH - 70
        cv2.line(out, (x0p, yb), (x1p, yb), (90, 80, 70), 4, cv2.LINE_AA)
        cv2.line(out, (x0p, yb), (int(x0p + (x1p - x0p) * done / total), yb), ACC[::-1], 4, cv2.LINE_AA)
        proc.stdin.write(out.tobytes()); done += 1
        if done % 600 == 0: print(f"{done}/{total}", flush=True)
proc.stdin.close(); proc.wait()
# 音: 同じ所を切り出してつなぐ（つなぎ目は 30 ミリ秒だけ小さくして、プチッとしないように）
fl = []; parts = ""
for i, (s0, s1) in enumerate(segs):
    ss, ee = s0 / FPS, s1 / FPS
    fl.append(f"[0:a]atrim={ss:.4f}:{ee:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={ee - ss - 0.03:.4f}:d=0.03[a{i}]"); parts += f"[a{i}]"
fl.append(f"{parts}concat=n={len(segs)}:v=0:a=1[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.mp3, "-i", tmpv, "-filter_complex", ";".join(fl), "-map", "1:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", a.out], check=True)
os.remove(tmpv); print("ok", a.out, f"{total / FPS:.1f} 秒")
