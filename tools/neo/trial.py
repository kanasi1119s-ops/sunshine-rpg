#!/usr/bin/env python3
"""neo のためし（15〜20秒）で共通の、小さな道具。音・リズム・旋律は、ためしごとの台本に書く（ここには入れない）
2026-12-29 11:06 人間「多分、曲に特徴が一切ないからつまらない」→ 曲を作る前に、特徴を1つだけ決めて、それだけの短いためしを作る
  LP(s, 小節, "は ち が", "E5 D5 E5", [0, 2, 3], {番号: 印}, 最後の長さ)  歌の並び（16分の番号）
  out(台本の mix の引数, s, 伴奏, 歌, …)  仕上げて書く
  python3 tools/neo/trial.py 台本 曲.flac "0-2 2-4 …"   言葉・つりあい・点・音の絵"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voice import *
N_ = lambda n: float(n2m(n) if isinstance(n, str) else n)
_L = [0]      # 最後に t_() で作った時間の、長さ
def t_(sec): _L[0] = int(sec * SR); return np.arange(_L[0]) / SR
def _fr(f):
    """高さが1つの数だけのときは、直前の t_() の長さに のばす（2026-12-29: のばさずに使うと、音にならずに ずっと無音になっていた。水中花火の低音と、花火の光の鈴が鳴っていなかった）"""
    f = np.asarray(f, dtype=float); return np.full(_L[0], float(f)) if f.ndim == 0 else f
osc = lambda f, ph=0.0: np.sin(2 * np.pi * np.cumsum(_fr(f)) / SR + ph)
nz = lambda sec, seed=1: np.random.default_rng(seed).standard_normal((int(sec * SR), 2)).astype(F)
saw = lambda f, ph=0.0: 2 * ((np.cumsum(_fr(f)) / SR + ph) % 1) - 1
S2 = lambda y: st(np.asarray(y).astype(F))
def LP(s, bar, ws, ps, st_, fl={}, end=3, gap=3.4):
    W_, P_ = ws.split(), ps.split(); assert len(W_) == len(P_) == len(st_), (ws, len(W_), len(P_), len(st_)); q = s.b / 4
    return [(s.t(bar, a), min((st_[i + 1] - a) if i + 1 < len(st_) else end, gap if i + 1 < len(st_) else 99) * q * .96, N_(p), w, fl.get(i, "")) for i, (w, p, a) in enumerate(zip(W_, P_, st_))]
def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
def rv(x, a, sec, **k): return x + hall(x, sec, **k)[:len(x)] * a
def tracks(s): return {k: pad(st(v), s.n) for k, v in s.T.items() if np.abs(v).max() > 1e-6}
def out(path, mx, vo, tone=None, bal=LIKED, wide=-8.0, loud=-13.5, z=300, **k):
    y = mx + vo; q = path.rsplit(".", 1)[0]; sf.write(q + "-mx.wav", mx, SR, subtype="FLOAT"); sf.write(q + "-vo.wav", vo, SR, subtype="FLOAT")      # 言葉のためしに使う、伴奏だけ・歌だけ
    y = master(fade(y, 1, z), loud, tone=tone, bal=bal, wide=wide, **k); sf.write(path, y, SR, subtype="PCM_24"); print("長さ", round(len(y) / SR, 1)); return y
def picture(s, x, png):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, librosa; m = mono(x)
    D = librosa.power_to_db(librosa.feature.melspectrogram(y=m, sr=SR, n_fft=4096, hop_length=512, n_mels=160, fmin=28, fmax=17000), ref=np.max); T = D.shape[1] * 512 / SR
    f, ax = plt.subplots(2, 1, figsize=(17, 8), gridspec_kw=dict(height_ratios=[4, 1])); ax[0].imshow(D, origin="lower", aspect="auto", extent=[0, T, 0, 160], vmin=-70, vmax=0, cmap="magma"); hz_ = librosa.mel_frequencies(n_mels=160, fmin=28, fmax=17000); K = (60, 120, 250, 500, 1000, 2000, 4000, 8000, 16000); ax[0].set_yticks([np.argmin(abs(hz_ - q)) for q in K], K)
    for i in range(60):
        try: v = s.t(i)
        except IndexError: break
        if v < T: [a.axvline(v, color="w" if a is ax[0] else "k", lw=.5, alpha=.6) for a in ax]; ax[0].text(v + .03, 152, str(i), color="w", fontsize=9)
    e = np.array([np.abs(m[i:i + 512]).max() for i in range(0, len(m), 512)]); ax[1].plot(np.arange(len(e)) * 512 / SR, e, lw=.7); ax[1].set_xlim(0, T); ax[1].set_ylim(0, 1); plt.tight_layout(); plt.savefig(png, dpi=58)
def clicks(x):
    """とても短い、高い音だけの突起（プチッ）をさがす"""
    h = np.abs(eq(mono(x), hp(9000, 4))); w = 44; k = len(h) // w; e = h[:k * w].reshape(k, w).max(1); m = signal.medfilt(e, 41) + 1e-4; i = np.where((e > .02) & (e > 14 * m))[0]; return [(round(j * w / SR, 2), round(float(e[j]), 3)) for j in i]
def tryw(s, mxf, T, V, kind="clear", lvl=-12.5, mix=True, **o):
    """言葉のためし: V＝[(名前, LP の並び), …]。声だけ・伴奏と混ぜた時の、両方を機械に聞き取らせる"""
    mx = sf.read(mxf, dtype="float32")[0]
    for nm, N in V: x = lv(eq(st(vox(st(T.sing(N, s.n / SR, kind, **o)), 4)), pk(2700, -2, .7), hs(5500, -1.5)), lvl); a, z = max(0, N[0][0] - .15), N[-1][0] + N[-1][1] + .25; print(f"{nm:28s} 声だけ {words(x, a, z)}" + (f"  | まぜて {words(x + mx[:len(x)], a, z)}" if mix else ""), flush=True)
if __name__ == "__main__":
    A = sys.argv[1:]; sys.argv = ["x"]; sys.path.insert(0, ROOT + "/assets-src/ai-songs/_gen"); import importlib; s = importlib.import_module(A[0]).s; x = sf.read(A[1], dtype="float32", always_2d=True)[0]
    for r in A[2].split(): a, z = [float(v) for v in r.split("-")]; print(r, words(x, max(0, s.t(0) + (s.t(a) - s.t(0)) - .15), s.t(z)))
    B = int(max(float(r.split("-")[1]) for r in A[2].split())); print("小節ごと", " ".join(f"{lufs(x[int(s.t(b) * SR):int(s.t(b + 1) * SR)]):.1f}" for b in range(B)))
    print("つりあい", np.round(bands(x) - np.array(LIKED), 1), "幅", round(width(x), 1), "プチッ", clicks(x)[:12]); picture(s, x, A[1].rsplit(".", 1)[0] + ".png")
    import torch; from audiobox_aesthetics.infer import initialize_predictor
    o = initialize_predictor().forward([{"path": torch.from_numpy(x.T.copy()), "sample_rate": SR}])[0]; print({k: round(v, 2) for k, v in o.items()})
