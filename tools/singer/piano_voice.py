#!/usr/bin/env python3
"""512鍵のピアノで声を作る（しゃべる・歌うピアノ。2026-12-20。人間「ピアノ512鍵で声を作って、自由に使えるようにして。」）
ふつうのピアノは88鍵（半音ずつ）。ここでは同じ広さ（A0〜C8）を512鍵に細かく分けた、数式で作るピアノを使う（1鍵は約17セント）。
声の録音を細かい時間（1秒に --rate 回）に区切り、その瞬間の声の「どの高さがどれだけ強いか」を、いちばん近い鍵の強さに置きかえて
弾く。たくさんの鍵がいっしょに鳴ると、ピアノの音なのに、声の母音や言葉のように聞こえる。
  ピアノの音（数式）: 3本の弦（±0.8セントずらす）・弦の硬さで上の倍音が少し高くずれる（B=0.00035）・高い倍音ほど早く消える・
    強く弾くほど明るい・ハンマーの「コッ」・ダンパー（次の区切りで止める。--sustain で長くのばす）
使い方:
  python3 tools/singer/piano_voice.py 声.wav 出力.wav [--keys 512] [--rate 20] [--poly 36] [--range A0 C8] [--sustain 1.0] [--json 音の列.json]
  --rate: 1秒に何回弾き直すか（多いほど言葉がはっきり。ピアノらしさは減る）
  --poly: 1回にいっしょに弾く鍵の数のいちばん多い数
  --sustain: 区切りの長さの何倍のばすか（1.0＝次の区切りで止める）
  --json: 弾いた鍵（時刻・鍵の番号・高さ Hz・強さ）を書き出す（ほかの曲・作曲ソフトで自由に使うため）
"""
import sys, json
import numpy as np, soundfile as sf, librosa
from scipy.signal import fftconvolve

a = sys.argv[1:]
if len(a) < 2: print(__doc__); sys.exit(1)
def opt(k, d, f=float):
    return f(a[a.index(k) + 1]) if k in a else d
src, dst = a[0], a[1]
KEYS = int(opt("--keys", 512)); RATE = opt("--rate", 20.0); POLY = int(opt("--poly", 36)); SUS = opt("--sustain", 1.0)
lo, hi = ("A0", "C8") if "--range" not in a else (a[a.index("--range") + 1], a[a.index("--range") + 2])
SR = 44100; rng = np.random.default_rng(512)
x, sr = librosa.load(src, sr=SR, mono=True)
fk = np.geomspace(librosa.note_to_hz(lo), librosa.note_to_hz(hi), KEYS)           # 512鍵の高さ

# ---- 1. 声を調べる ----
hop = int(SR / RATE); nfft = 8192
S = np.abs(librosa.stft(x, n_fft=nfft, hop_length=hop, window="hann"))
fr = librosa.fft_frequencies(sr=SR, n_fft=nfft)
# 鍵ごとの強さ: その鍵のまわり（となりの鍵との中間まで）でいちばん強い値
edges = np.sqrt(fk[1:] * fk[:-1]); edges = np.concatenate([[fk[0] / 1.01], edges, [fk[-1] * 1.01]])
idx = [np.where((fr >= edges[k]) & (fr < edges[k + 1]))[0] for k in range(KEYS)]
K = np.zeros((KEYS, S.shape[1]))
for k in range(KEYS):
    ii = idx[k]
    if len(ii): K[k] = S[ii].max(0)
    else:                                                                          # 低い鍵は、となりの細かさより鍵のほうが細かいので、間の値で
        j = np.searchsorted(fr, fk[k]); w = (fk[k] - fr[j - 1]) / (fr[j] - fr[j - 1]); K[k] = S[j - 1] * (1 - w) + S[j] * w
top = K.max()
events = []
for j in range(K.shape[1]):
    col = K[:, j]
    if col.max() < top * 10 ** (-50 / 20): continue
    pk = np.where((col[1:-1] > col[:-2]) & (col[1:-1] >= col[2:]))[0] + 1          # となりより強い鍵だけ（山）
    pk = pk[col[pk] > col.max() * 10 ** (-36 / 20)]
    pk = pk[np.argsort(col[pk])[::-1][:POLY]]
    for k in pk:
        v = 20 * np.log10(col[k] / top + 1e-12)                                   # 0dB がいちばん強い
        events.append((j * hop / SR, int(k), float(fk[k]), round(float(np.clip(1 + v / 60, 0.05, 1)), 3)))

# ---- 2. 数式のピアノで弾く ----
def piano_note(f, vel, dur):
    n = int((dur + 0.08) * SR); t = np.arange(n) / SR; B = 0.00035 * (f / 261.6) ** 0.5; y = np.zeros(n)
    bright = 0.35 + 0.65 * vel; N = int(min(40, 12000 / f))
    for h in range(1, N + 1):
        fh = h * f * np.sqrt(1 + B * h * h)
        if fh > 16000: break
        amp = (1 / h ** 1.1) * np.exp(-h / (3 + 14 * bright))
        dec = 1 / (0.6 + 0.025 * fh ** 0.9)                                    # 高い倍音ほど早く消える（秒）
        for c in (-0.8, 0.0, 0.8):
            y += amp / 3 * np.sin(2 * np.pi * fh * 2 ** (c / 1200) * t + rng.uniform(0, 6.28)) * (0.7 * np.exp(-t / (dec * 0.15)) + 0.3 * np.exp(-t / dec))
    thump = np.convolve(rng.normal(0, 1, int(0.01 * SR)), np.ones(30) / 30, "same") * np.exp(-np.arange(int(0.01 * SR)) / (0.002 * SR)) * 0.15 * vel
    y[:len(thump)] += thump
    damp = np.ones(n); s = int(dur * SR); damp[s:] = np.exp(-(np.arange(n - s)) / (0.035 * SR))    # ダンパー
    y *= np.minimum(1, t / 0.0015) * damp
    return y * vel
dur = SUS / RATE
cache = {}
out = np.zeros(len(x) + int(SR * (dur + 0.2)))
for t0, k, f, v in events:
    vq = round(v * 8) / 8
    if (k, vq) not in cache: cache[(k, vq)] = piano_note(f, max(vq, 0.06), dur)
    y = cache[(k, vq)]; s = int(t0 * SR); e = min(len(out), s + len(y)); out[s:e] += y[:e - s]
# 小さなホールの響き（数式）
ir_n = int(1.2 * SR); tt = np.arange(ir_n) / SR; L = rng.normal(0, 1, ir_n) * np.exp(-tt / 0.35); R = rng.normal(0, 1, ir_n) * np.exp(-tt / 0.35)
dry = out / (np.abs(out).max() + 1e-12)
wl = fftconvolve(dry, L)[:len(dry)]; wr = fftconvolve(dry, R)[:len(dry)]; w = max(np.abs(wl).max(), np.abs(wr).max()) + 1e-12
y = np.stack([dry * 0.85 + wl / w * 0.18, dry * 0.85 + wr / w * 0.18], 1); y = y / np.abs(y).max() * 0.85
sf.write(dst, y, SR)
print(f"○ {KEYS}鍵・1秒に {RATE:g} 回・いっしょに最大 {POLY} 鍵 → 弾いた鍵 {len(events)} 回（1回あたり平均 {len(events) / max(1, len(set(e[0] for e in events))):.1f} 鍵） → {dst}")
if "--json" in a:
    json.dump(dict(keys=KEYS, range=[lo, hi], rate=RATE, key_hz=[round(float(v), 3) for v in fk],
                   notes=[dict(t=round(t0, 4), key=k, hz=round(f, 2), vel=v) for t0, k, f, v in events]), open(opt("--json", "", str), "w"))
