#!/usr/bin/env python3
"""neo の曲の確かめ（耳のかわりに、数字と絵で見る）
  python3 check.py score 台本の名前 曲.flac "0-4 4-8 …"     場面ごとの 点（PQ・CE）・大きさ・つりあい（ほめられた歌とのちがい）・左右の幅
  python3 check.py words 台本の名前 曲.flac "0-4 …"          まぜたあとの言葉を、機械に聞き取らせる
  python3 check.py spec  台本の名前 曲.flac 出力.png          音の絵（横＝時間、縦＝高さ。白い線＝小節）
  python3 check.py try   台本の名前 "場面 …" '名前:音=+3,音=-2' …   音ごとの大きさ（台本の DLV）を変えて、点をくらべる
場面の番号は、台本の s.t(番号) と同じ"""
import sys, os; A = sys.argv[1:]; sys.argv = ["x"]; H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [R + "/assets-src/ai-songs/_gen", R + "/tools/prosound", H]
import importlib, numpy as np, soundfile as sf, neo; M = importlib.import_module(A[1]); s = M.s; SR = neo.SR; cut = lambda x, r: x[int(max(0, s.t(int(r.split("-")[0]))) * SR):int(s.t(int(r.split("-")[1])) * SR)]
if A[0] in ("score", "words", "spec"): x = sf.read(A[2], dtype="float32", always_2d=True)[0]
if A[0] == "score":
    from score import score
    print(f"{'':7s} 点（PQ・CE）  大きさ  つりあい 目標とのちがい（30・60・120・250・500・1k・2k・4k・8k〜）      幅")
    for r in ["全体"] + A[3].split(): y = x if r == "全体" else cut(x, r); d = score(y, SR); print(f"{r:7s} {d['PQ']:.2f} {d['CE']:.2f} {neo.lufs(y):7.1f}   " + " ".join(f"{v:+5.1f}" for v in neo.bands(y) - np.array(neo.LIKED)) + f"  {neo.width(y):6.1f}", flush=True)
if A[0] == "words":
    from voice import words
    for r in A[3].split(): a, z = [int(v) for v in r.split("-")]; print(r, words(x, max(0, s.t(a) - .25), s.t(z)), flush=True)
if A[0] == "spec":
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, librosa
    m = x.mean(1); D = librosa.power_to_db(librosa.feature.melspectrogram(y=m, sr=SR, n_fft=4096, hop_length=512, n_mels=160, fmin=28, fmax=17000), ref=np.max); T = D.shape[1] * 512 / SR; f, ax = plt.subplots(2, 1, figsize=(20, 9), gridspec_kw=dict(height_ratios=[4, 1])); ax[0].imshow(D, origin="lower", aspect="auto", extent=[0, T, 0, 160], vmin=-70, vmax=0, cmap="magma"); hz = librosa.mel_frequencies(n_mels=160, fmin=28, fmax=17000); ax[0].set_yticks([np.argmin(abs(hz - q)) for q in (60, 120, 250, 500, 1000, 2000, 4000, 8000, 16000)], [60, 120, 250, 500, "1k", "2k", "4k", "8k", "16k"])
    for i in range(200):
        try: v = s.t(i)
        except IndexError: break
        if v > T: break
        [a.axvline(v, color="w" if a is ax[0] else "k", lw=.4, alpha=.5) for a in ax]; ax[0].text(v + .05, 152, str(i), color="w", fontsize=9)
    e = np.array([np.abs(m[i:i + 512]).max() for i in range(0, len(m), 512)]); ax[1].plot(np.arange(len(e)) * 512 / SR, e, lw=.6); ax[1].set_xlim(0, T); ax[1].set_ylim(0, 1); plt.tight_layout(); plt.savefig(A[3], dpi=70)
if A[0] == "try":
    from score import score; V = M.voices(); M.band(V)
    if hasattr(M, "extra"): M.extra(V)
    for sp in A[3:]:
        n, _, d = sp.partition(":"); M.DLV.clear(); M.DLV.update({k: float(v) for k, v in (q.split("=") for q in d.split(",") if q)}); y = M.mixdown(V, "/tmp/neo-try.flac", log=lambda *k: None)[0]; print(f"{n:<14}", "  ".join(f"{r}: {q['PQ']:.2f}/{q['CE']:.2f}" for r in A[2].split() for q in [score(cut(y, r), SR)]), flush=True)
