#!/usr/bin/env python3
"""本物の声を「数字の列」にして、その数字だけから声を作り直す（2026-12-20）。
人間「数字の羅列で人間っぽい声を作って」→（数式だけで組み立てた声は「全然実用的な喋り方じゃない」）→「本物の声を数字にして作り直す」を選んだ。

声を 5ms ごとに区切り、1つの区切りを次の数字で表す（WORLD という声の分け方を使う）:
  f0        … 声の高さ（Hz。0 は声を出していない＝息や子音）
  env[40]   … 口の中の響きの形（スペクトル包絡）を 40 個の数字にちぢめたもの（メルケプストラム）
  ap[n]     … 高さごとの「息っぽさ」（非周期性）を数個の帯域の数字にしたもの
この数字の列だけを残して（元の録音は使わずに）、声を作り直す。数字をいじれば、言い方や声の色を変えられる:
  --speech      歌のように段になった高さを、話し声のなめらかな上がり下がりにする（0.12 秒でならし、文の終わりに向けて下げる）
  --pitch 半音   声の高さを上げ下げ    --speed 倍   速さ（1.2 で速く）    --formant 倍   声の色（1.1 で若く・明るく、0.9 で太く）
  --breath 0〜1 息っぽさを足す
使い方:
  python3 tools/singer/voice_numbers.py to-numbers 声.wav 数字.json
  python3 tools/singer/voice_numbers.py to-voice 数字.json 出力.wav [--speech] [--pitch 0] [--speed 1] [--formant 1] [--breath 0]
"""
import sys, json
import numpy as np, soundfile as sf, pyworld as pw
from scipy.ndimage import uniform_filter1d, median_filter

FP = 5.0; ORDER = 40

def to_numbers(wav, out):
    x, sr = sf.read(wav, dtype="float64", always_2d=True); x = x.mean(1)
    f0, t = pw.harvest(x, sr, frame_period=FP, f0_floor=70, f0_ceil=900); f0 = pw.stonemask(x, f0, t, sr)
    sp = pw.cheaptrick(x, f0, t, sr); ap = pw.d4c(x, f0, t, sr)
    mc = pw.code_spectral_envelope(sp, sr, ORDER); ca = pw.code_aperiodicity(ap, sr)
    json.dump(dict(sr=sr, frame_ms=FP, order=ORDER, f0=np.round(f0, 2).tolist(), env=np.round(mc, 5).tolist(), ap=np.round(ca, 4).tolist()), open(out, "w"))
    print(f"○ {len(f0)} 区切り（{len(f0) * FP / 1000:.2f} 秒）× {1 + ORDER + ca.shape[1]} 個の数字 → {out}")

def to_voice(js, out, speech=False, pitch=0.0, speed=1.0, formant=1.0, breath=0.0):
    d = json.load(open(js)); sr = d["sr"]; f0 = np.array(d["f0"]); mc = np.array(d["env"]); ca = np.array(d["ap"])
    fft = pw.get_cheaptrick_fft_size(sr)
    if speech:
        v = f0 > 0; lf = np.log(np.where(v, f0, np.nan))
        # 声のある所の高さを、0.12 秒でなめらかに（段をなくす）。声のない所は、前後から線でつなぐ（次の声へ自然に入る）
        idx = np.arange(len(lf)); good = ~np.isnan(lf)
        if good.sum() > 2:
            full = np.interp(idx, idx[good], lf[good]); full = median_filter(full, 9); full = uniform_filter1d(full, int(120 / FP))
            n = len(full); full += np.linspace(0.0, -0.08, n)                  # 文の終わりに向けて少し下がる（約 −1.4 半音）
            last = idx[good][-1]; k = int(250 / FP)                           # 最後の 0.25 秒は、話し終わりらしく さらに下げる（−3 半音まで）
            if last > k: full[last - k:last + 1] += np.linspace(0, -0.17, k + 1)
            f0 = np.where(v, np.exp(full), 0)
    if pitch: f0 = f0 * 2 ** (pitch / 12)
    if speed != 1.0:
        n2 = int(len(f0) / speed); src = np.linspace(0, len(f0) - 1, n2)
        i0 = np.floor(src).astype(int); fr = src - i0; i1 = np.minimum(i0 + 1, len(f0) - 1)
        f0 = np.where((f0[i0] > 0) & (f0[i1] > 0), f0[i0] * (1 - fr) + f0[i1] * fr, f0[np.round(src).astype(int)])
        mc = mc[i0] * (1 - fr)[:, None] + mc[i1] * fr[:, None]; ca = ca[i0] * (1 - fr)[:, None] + ca[i1] * fr[:, None]
    sp = pw.decode_spectral_envelope(np.ascontiguousarray(mc), sr, fft); ap = pw.decode_aperiodicity(np.ascontiguousarray(ca), sr, fft)
    if formant != 1.0:
        k = np.arange(sp.shape[1]); src = np.clip(k / formant, 0, sp.shape[1] - 1)
        sp = np.array([np.interp(src, k, row) for row in sp])
    if breath: ap = np.clip(ap + breath * (1 - ap) * 0.5, 0, 1)
    y = pw.synthesize(np.ascontiguousarray(f0), np.ascontiguousarray(sp), np.ascontiguousarray(ap), sr, FP)
    y = y / (np.abs(y).max() + 1e-12) * 0.85; sf.write(out, y, sr)
    print(f"○ 数字の列から声を作り直した → {out}（{len(y) / sr:.2f} 秒）")

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 3: print(__doc__); sys.exit(1)
    opt = lambda k, dflt: float(a[a.index(k) + 1]) if k in a else dflt
    if a[0] == "to-numbers": to_numbers(a[1], a[2])
    elif a[0] == "to-voice": to_voice(a[1], a[2], "--speech" in a, opt("--pitch", 0.0), opt("--speed", 1.0), opt("--formant", 1.0), opt("--breath", 0.0))
