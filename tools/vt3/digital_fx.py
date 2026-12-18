#!/usr/bin/env python3
"""ピアノ（ステム）にデジタル系の FX を場面ごとにかける（2026-12-18 人間「ミルクピアノにデジタル系のエフェクトかけて」）。
エコー（くり返すやまびこ）は使わない（2026-12-12 の決まり）。小節は 0 から。
  crush  [始, 終, 量]        : ビットを荒く＋サンプルレートを下げた音を、元の音に「量」だけ重ねる（デジタルのざらつき）
  sweep  [始, 終, Hz始, Hz終]: ローパスのフィルターを、だんだん開く（または閉じる）
  pump   [始, 終, 深さ]       : 拍ごとに音がへこんで戻る（サイドチェインの形）
  stutter[小節, 拍, 拍数, 細かさ(拍)] : その拍から、細かい1切れを何度もくり返す（グリッチ）
  tapestop[小節, 拍, 拍数]    : 音程と速さが下がって止まる
使い方: python3 digital_fx.py <入力> <出力> --bpm 165 --plan plan.json
"""
import sys, json, argparse, numpy as np, soundfile as sf
from pedalboard import Pedalboard, Bitcrush, Resample, LowpassFilter, HighpassFilter
ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("--bpm", type=float, required=True); ap.add_argument("--plan", required=True)
a = ap.parse_args()
x, sr = sf.read(a.src, dtype="float32", always_2d=True); y = x.copy(); spb = 60 / a.bpm; bar = spb * 4; P = json.load(open(a.plan))
S = lambda b, bt=0.0: int((b * bar + bt * spb) * sr)
def ramp(n, fade):
    r = np.ones(n, np.float32); f = min(fade, n // 2)
    if f > 0: r[:f] = np.linspace(0, 1, f); r[-f:] = np.linspace(1, 0, f)
    return r
for b0, b1, amt in P.get("crush", []):
    s0, s1 = S(b0), min(len(y), S(b1)); seg = x[s0:s1]
    wet = Pedalboard([Resample(target_sample_rate=16000), Bitcrush(bit_depth=8), HighpassFilter(300), LowpassFilter(9000)])(seg.T, sr).T
    y[s0:s1] += wet[:s1 - s0] * amt * ramp(s1 - s0, int(0.03 * sr))[:, None]
for b0, b1, f0, f1 in P.get("sweep", []):                                               # 固定のフィルターをいくつも通した音を、なめらかに入れかえる（切りかえ目でプチッを出さない）
    s0, s1 = S(b0), min(len(y), S(b1)); n = s1 - s0; pre = int(0.1 * sr); seg = y[max(0, s0 - pre):s1]
    cuts = np.geomspace(f0, f1, 14); vers = np.stack([Pedalboard([LowpassFilter(float(fc))])(seg.T, sr).T[-n:] for fc in cuts])
    pos = np.log(f0 * (f1 / f0) ** (np.arange(n) / max(1, n)) / f0) / np.log(f1 / f0) * (len(cuts) - 1)
    i0 = np.clip(np.floor(pos).astype(int), 0, len(cuts) - 2); w = (pos - i0)[:, None].astype(np.float32)
    out = vers[i0, np.arange(n)] * (1 - w) + vers[i0 + 1, np.arange(n)] * w
    f = int(0.03 * sr); xf = np.linspace(0, 1, f)[:, None].astype(np.float32)
    out[-f:] = out[-f:] * (1 - xf) + y[s1 - f:s1] * xf                                     # 終わりは元の音へなめらかにもどす
    out[:f] = y[s0:s0 + f] * (1 - xf) + out[:f] * xf                                      # 始まりも、元の音からなめらかに入る
    y[s0:s1] = out
for b0, b1, depth in P.get("pump", []):
    s0, s1 = S(b0), min(len(y), S(b1)); t = (np.arange(s1 - s0) / sr) % spb / spb
    env = 1 - depth * np.exp(-t / 0.18) * (1 - np.clip(t / 0.06, 0, 1) * 0)       # 拍の頭でへこみ、すぐ戻る
    env = 1 - depth * np.where(t < 0.04, t / 0.04, np.exp(-(t - 0.04) / 0.2))
    y[s0:s1] *= env[:, None].astype(np.float32)
for b, bt, nb, q in P.get("stutter", []):                                               # 1切れを、端を重ねながら並べる（重ね足し）。継ぎ目にすき間も段差も作らない
    s0 = S(b, bt); L = int(q * spb * sr); n = int(nb * spb * sr); ov = int(0.008 * sr)
    piece = y[s0:s0 + L + ov].copy(); win = np.ones(L + ov, np.float32); win[:ov] = np.sin(np.linspace(0, np.pi / 2, ov)) ** 2; win[-ov:] = np.cos(np.linspace(0, np.pi / 2, ov)) ** 2
    acc = np.zeros((n + ov, y.shape[1]), np.float32)
    for k in range(0, n, L):
        g = max(0.0, 1 - k / n) ** 0.8; m = min(L + ov, n + ov - k); acc[k:k + m] += piece[:m] * win[:m, None] * g
    keep = y[s0:s0 + n + ov].copy(); fin = np.ones(n + ov, np.float32); fin[:ov] = np.cos(np.linspace(0, np.pi / 2, ov)) ** 2; fin[ov:n] = 0
    fin[n:] = np.sin(np.linspace(0, np.pi / 2, ov)) ** 2 * 0                              # 終わりは下でゆっくり戻す
    acc[:ov] = acc[:ov] * (np.sin(np.linspace(0, np.pi / 2, ov)) ** 2)[:, None] + 0
    y[s0:s0 + n + ov] = keep * fin[:, None] + acc
    e = s0 + n + ov; f = int(0.06 * sr); y[e:e + f] *= np.linspace(0, 1, f)[:, None].astype(np.float32)
for b, bt, nb in P.get("tapestop", []):
    s0 = S(b, bt); n = int(nb * spb * sr); src = y[s0:s0 + n].copy()
    rate = np.linspace(1, 0, n) ** 0.7; pos = np.cumsum(rate); pos = np.clip(pos, 0, n - 1)
    for c in range(y.shape[1]): y[s0:s0 + n, c] = np.interp(pos, np.arange(n), src[:, c]) * np.linspace(1, 0, n) ** 0.5
    f = int(0.12 * sr); y[s0 + n:s0 + n + f] *= np.linspace(0, 1, f)[:, None].astype(np.float32)   # 止まったあと、残っている響きはゆっくり戻す
pk = np.abs(y).max()
if pk > 0.99: y *= 0.99 / pk
sf.write(a.out, y, sr); print(f"デジタル系の FX: {', '.join(k for k in P)}・山 {pk:.2f}")
