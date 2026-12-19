#!/usr/bin/env python3
"""ソロのギターを、計算の弦（string_lead.c）＋アンプ＋キャビネットで鳴らす（2026-12-19）。
使い方: python3 tools/guitar/solo_render.py <曲の一部.json（パート1本）> <出力.wav> --bpm 124 [--drive 4] [--bright 0.6] [--pick 0.13] [--sus 3.0] [--tone mid]
  音符の書き方は作曲ソフトのまま: 「D5:1.5^^@0.5%92」＝全音のチョーキング（@ のあとは上げにかける拍）／「B4:0.5%88>D5」＝D5 へすべる／「_」＝次の音へつなぐ（ハンマリング）"""
import sys, re, json, subprocess, os
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
a = sys.argv[1:]; src, out = a[0], a[1]
opt = lambda k, d: float(a[a.index(k) + 1]) if k in a else d
bpm = opt("--bpm", 124); drive = opt("--drive", 4); bright = opt("--bright", 0.6); pick = opt("--pick", 0.13); sus = opt("--sus", 12.0)
spb = 60 / bpm; SR = 44100
NN = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def midi(n): m = re.match(r"([A-G])([#b]?)(-?\d)", n); return 12 * (int(m[3]) + 1) + NN[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]]
js = json.load(open(src)); notes = js["parts"][0]["notes"].split()
t = 0.0; evs = []; prev_leg = False
for tok in notes:
    m = re.match(r"^([^:]+):([0-9.]+)(.*)$", tok); name, L, rest = m[1], float(m[2]), m[3]
    if name != "R":
        vel = int(re.search(r"%(\d+)", rest)[1]) if "%" in rest else 80
        bend = rest.count("^"); bt = float(re.search(r"@([0-9.]+)", rest)[1]) if "@" in rest else 0.4
        sm = re.search(r">([A-G][#b]?-?\d)", rest); slide = midi(sm[1]) if sm else 0
        evs.append([t * spb, L * spb * (1.0 if "_" in rest or bend or slide else 0.92), midi(name), vel, 1 if prev_leg else 0, bend, 0.12 * spb, bt * spb, slide])
        prev_leg = "_" in rest
    else: prev_leg = False
    t += L
total = t * spb + 3
txt = "\n".join(" ".join(f"{x:g}" for x in e) for e in evs)
raw = subprocess.run(["/tmp/string_lead", f"{total}", f"{bright}", f"{pick}", f"{sus}"], input=txt.encode(), capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.float32).astype(np.float64); x /= np.abs(x).max() + 1e-9
# 2026-12-19 人間「出だしから電子感が強く感じちゃう」: ピックで弾いた瞬間（最初の 40〜70ms）は、本物のギターの録音（歪ませる前・fsbs）の出だしを使い、
#   そこから計算の弦へなめらかに受けわたす（のびる所・チョーキング・スライドは計算の弦のまま）。つなぐ音（ハンマリング）は録音を使わない
bank_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "di_attacks_fsbs.npy")
if "--no-real-attack" not in a and os.path.exists(bank_p):
    bank = np.load(bank_p).astype(np.float64); BL = bank.shape[1]
    xa = int(0.035 * SR); xb = int(0.075 * SR)
    for e in evs:
        if e[4]: continue
        i0 = int(e[0] * SR); mi = int(round(e[2])) - 52
        if not (0 <= mi < len(bank)) or i0 + xb >= len(x): continue
        r = bank[mi][:xb].copy(); seg = x[i0:i0 + xb]
        ref = np.sqrt(np.mean(seg[xa:xb] ** 2)) + 1e-9; rr = np.sqrt(np.mean(r[xa:xb] ** 2)) + 1e-9
        r *= ref / rr * (0.8 + 0.4 * e[3] / 127)
        wr = np.ones(xb); wr[xa:] = 0.5 + 0.5 * np.cos(np.pi * np.arange(xb - xa) / (xb - xa))
        x[i0:i0 + xb] = r * wr + seg * (1 - wr)
    x /= np.abs(x).max() + 1e-9
# --- アンプ: 前の EQ（低音を削って中域を少し前へ）→ 2倍で歪ませる → トーン → キャビネット → 部屋の残響
def peq(y, f0, q, db):
    A = 10 ** (db / 40); w = 2 * np.pi * f0 / SR; al = np.sin(w) / (2 * q); c = np.cos(w)
    from scipy.signal import lfilter
    return lfilter([1 + al * A, -2 * c, 1 - al * A], [1 + al / A, -2 * c, 1 - al / A], y)
y = sosfilt(butter(2, 110, "hp", fs=SR, output="sos"), x)
y = peq(y, opt("--midhz", 750), 0.8, opt("--mid", 4.0 if drive > 2 else 1.5))
env = np.sqrt(np.convolve(y ** 2, np.ones(882) / 882, "same")) + 1e-3           # やわらかいコンプ（のびを育てる）
y = y * (env ** -0.55); y /= 3 * np.sqrt(np.mean(y ** 2)) + 1e-9                  # 強めにならして、のばす音でも歪みが続くようにする                                 # 2026-12-19 直し: 前は歪みの入口が小さすぎて、どの drive でも歪まなかった（4本とも同じ音）
y2 = resample_poly(y, 2, 1)
k = drive * 0.25; bias = 0.12                                                      # 2026-12-19: drive 4＝ほぼクリーン、14＝よく伸びる歪み
y2 = np.tanh(k * y2 + bias) - np.tanh(bias)
y2 = sosfilt(butter(4, 9000, "lp", fs=2 * SR, output="sos"), y2)
y2 = sosfilt(butter(1, 180, "hp", fs=2 * SR, output="sos"), y2)                   # 2段めの前に低音をしめる（ロックの歪みで低音がもたつかないように）
if opt("--stage2", 0) > 0:                                                            # 2段めの歪み（ロックのリード: 1段めで太らせ、2段めで伸ばす）
    g2 = opt("--stage2", 0); y2 = np.tanh(g2 * y2 + 0.05) - np.tanh(0.05)
    y2 = sosfilt(butter(4, 8500, "lp", fs=2 * SR, output="sos"), y2); y2 = sosfilt(butter(2, 90, "hp", fs=2 * SR, output="sos"), y2)   # 片寄りの歪みで出る低いうなりを切る
y = resample_poly(y2, 1, 2)
y = peq(y, 400, 0.7, -2.0); y = peq(y, 2500, 0.9, opt("--pres", 1.5 if drive > 2 else 2.5))
ir, isr = sf.read(os.path.join(os.path.dirname(__file__), "../../assets-src/ir/jester-dyne/greenback-4x12-01.wav"))
if ir.ndim > 1: ir = ir.mean(1)
if isr != SR: ir = resample_poly(ir, SR, isr)
y = fftconvolve(y, ir[: int(0.08 * SR)])[: len(y)]
y = sosfilt(butter(2, opt("--lp", 5800 if drive > 2 else 7000), "lp", fs=SR, output="sos"), y)
y /= np.abs(y).max() + 1e-9
rng = np.random.default_rng(7); n = int(1.6 * SR); tt = np.arange(n) / SR
rv = [sosfilt(butter(2, [300, 6000], "bp", fs=SR, output="sos"), rng.normal(0, 1, n)) * np.exp(-tt / opt("--roomlen", 0.45)) for _ in range(2)]
pre = int(0.03 * SR)
st = np.stack([y, y], 1) * 0.85
for c in range(2):
    r = fftconvolve(y, rv[c])[: len(y)]; r /= np.abs(r).max() + 1e-9
    st[pre:, c] += opt("--room", 0.16) * r[:-pre]
st /= np.abs(st).max() / 0.9
sf.write(out, st.astype(np.float32), SR)
print("ok", out, f"{len(evs)} 音")
