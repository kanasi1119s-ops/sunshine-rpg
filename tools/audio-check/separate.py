#!/usr/bin/env python3
"""曲の音を、種類ごとに分けて聞けるようにする道具（2026-12-20）。参考の曲に「どんな音が入っているか」を調べるため。
人間「もっと色んな音があったはず。音源を分けるツール作るか。」

学習済みの分離モデル（demucs など）は入れない（入れる許可がない）。かわりに、信号処理の組み合わせで分ける:
  1. 左右: まん中（L+R）と、左右に広がった音（L−R）
  2. まん中を「のびる音（音程のある音）」「打つ音（打楽器）」「どちらでもない音（雑音・効果音）」に分ける（HPSS）
  3. 打つ音を高さで3つ: キック（150Hz より下）・スネアなど（150〜4500Hz）・ハットやシンバル（4500Hz より上）
  4. のびる音を「くり返す音（伴奏）」と「くり返さない音（歌・リード・目立つ旋律）」に分ける（REPET-SIM: 似た所をさがして、くり返す分を伴奏とみなす）
  5. 伴奏を高さで3つ: 低音（250Hz より下）・和音（250〜4000Hz）・高い音（4000Hz より上）
  6. --nmf K: 伴奏の中を、さらに音色の似たまとまり K 個に分ける（NMF）
分け方は完ぺきではない（となりの音が少しにじむ）。聞いて「どんな音がいるか」を知るのが目的。
音ごとに、鳴っている割合・高さ・音の立ち上がりと伸び・左右の広がり・数（1秒あたり）を測って、ことばで説明する。
上がるスイープ・音が止まる所（全体が急に小さくなる所）も、時刻を書き出す。

使い方: python3 -I tools/audio-check/separate.py 曲.wav 出力フォルダ [--nmf 6] [--mp3]
"""
import sys, os, json
import numpy as np, soundfile as sf, librosa

SR = 44100; NFFT = 4096; HOP = 1024
args = sys.argv[1:]
if len(args) < 2: print(__doc__); sys.exit(1)
src, out = args[0], args[1]; os.makedirs(out, exist_ok=True)
K = int(args[args.index("--nmf") + 1]) if "--nmf" in args else 0
MP3 = "--mp3" in args

y, sr = librosa.load(src, sr=SR, mono=False)
if y.ndim == 1: y = np.stack([y, y])
L, R = y[0], y[1]; n = len(L)
stft = lambda x: librosa.stft(x, n_fft=NFFT, hop_length=HOP)
istft = lambda X: librosa.istft(X, hop_length=HOP, length=n)
XL, XR = stft(L), stft(R); XM = (XL + XR) / 2; XS = (XL - XR) / 2
fr = librosa.fft_frequencies(sr=SR, n_fft=NFFT)[:, None]
A = np.abs(XM)

# 2. のびる・打つ・そのほか
H, P = librosa.decompose.hpss(A, kernel_size=(31, 31), margin=1.0)
Hs, Ps = librosa.decompose.hpss(A, kernel_size=(31, 31), margin=2.0)
Rz = np.maximum(A - Hs - Ps, 0)                                          # はっきりしない音（雑音・効果音）
# 4. くり返す・くり返さない（REPET-SIM）
Hf = librosa.decompose.nn_filter(Hs, aggregate=np.median, metric="cosine", width=int(2.0 * SR / HOP))
Bg = np.minimum(Hs, Hf); Fg = np.maximum(Hs - Bg, 0)
band = lambda lo, hi: ((fr >= lo) & (fr < hi)).astype(float)
comps = {
    "01_キック": Ps * band(0, 150),
    "02_スネアなど": Ps * band(150, 4500),
    "03_ハット・シンバル": Ps * band(4500, 30000),
    "04_低音": Bg * band(0, 250),
    "05_和音・のばす音": Bg * band(250, 4000),
    "06_高いのばす音": Bg * band(4000, 30000),
    "07_歌・リード（くり返さない音）": Fg,
    "08_雑音・効果音": Rz,
}
if K:
    W, Hn = librosa.decompose.decompose(Bg * band(250, 30000), n_components=K, sort=True, max_iter=300, random_state=0)
    base = comps.pop("05_和音・のばす音") + comps.pop("06_高いのばす音")
    for i in range(K): comps[f"05_{i + 1:02d}_伴奏のまとまり{i + 1}"] = np.outer(W[:, i], Hn[i])
# やわらかいマスク（合計が元の音になるように）
pw = {k: v ** 2 for k, v in comps.items()}; tot = sum(pw.values()) + 1e-12
stems = {}
for k, p in pw.items():
    m = p / tot; stems[k] = np.stack([istft(m * XL), istft(m * XR)], 1)
side = np.stack([istft(XS), -istft(XS)], 1)
stems["09_左右に広がった音（L−R）"] = side

def describe(x):
    m = x.mean(1) if np.abs(x.mean(1)).max() > 1e-4 * (np.abs(x).max() + 1e-12) else x[:, 0]    # 左右に広がった音（L−R）は、まん中が0なので片方で測る
    env = librosa.feature.rms(y=m, frame_length=2048, hop_length=512)[0]; db = 20 * np.log10(env + 1e-9)
    peak = db.max(); act = float((db > peak - 25).mean())
    Sx = np.abs(librosa.stft(m, n_fft=2048, hop_length=512)); f2 = librosa.fft_frequencies(sr=SR, n_fft=2048)
    cen = float((Sx * f2[:, None]).sum() / (Sx.sum() + 1e-9))
    on = librosa.onset.onset_detect(y=m, sr=SR, hop_length=512, units="time"); rate = len(on) / (n / SR)
    # 立ち上がりのあと、どれだけ伸びるか（音の出だしから 0.25 秒後の大きさ）
    sus = []
    for t in on[:200]:
        i = int(t * SR / 512)
        if i + 12 < len(env): sus.append(20 * np.log10(env[i + 11] / (env[i:i + 3].max() + 1e-9) + 1e-9))
    sus = float(np.median(sus)) if sus else 0.0
    l, r = x[:, 0], x[:, 1]; c = float(np.corrcoef(l, r)[0, 1]) if np.std(l) > 0 and np.std(r) > 0 else 1.0
    lev = float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9))
    words = []
    words.append("低い" if cen < 300 else "中くらいの高さ" if cen < 1500 else "高め" if cen < 4500 else "とても高い")
    words.append("短く切れる（打つ・はじく）" if sus < -15 else "少し伸びる" if sus < -6 else "長くのびる")
    words.append("細かく何度も" if rate > 6 else "拍ごとくらい" if rate > 1.5 else "ときどき")
    words.append("左右に広い" if c < 0.5 else "まん中")
    if act < 0.35: words.append("曲の一部だけ")
    return dict(大きさdB=round(lev, 1), 鳴っている割合=round(act, 2), 重心Hz=round(cen), 一秒あたりの数=round(rate, 1), 伸び_dB=round(sus, 1), 左右の相関=round(c, 2), ことば="・".join(words))

def events(x):
    """上がるスイープ（いちばん強い高さが 1.5 秒以内に 2 オクターブ以上上がる）と、急に止まる所"""
    m = x.mean(1); Sx = np.abs(librosa.stft(m, n_fft=2048, hop_length=512)); f2 = librosa.fft_frequencies(sr=SR, n_fft=2048)
    hi = Sx[(f2 > 150) & (f2 < 12000)]; ff = f2[(f2 > 150) & (f2 < 12000)]
    pk = ff[np.argmax(hi, 0)]; dt = 512 / SR; w = int(1.5 / dt); sweeps = []; i = 0
    lp = np.log2(np.maximum(pk, 1))
    sm = np.convolve(lp, np.ones(5) / 5, mode="same")
    while i < len(sm) - w:
        if sm[i + w] - sm[i] > 2 and np.all(np.diff(sm[i:i + w:4]) > -0.3):
            sweeps.append(round(i * dt, 1)); i += w
        else: i += 1
    env = librosa.feature.rms(y=m, frame_length=2048, hop_length=512)[0]; db = 20 * np.log10(env + 1e-9); stops = []
    for j in range(8, len(db) - 4):
        if db[j - 8:j].mean() - db[j:j + 4].mean() > 18: stops.append(round(j * dt, 1))
    st2 = []
    for s in stops:
        if not st2 or s - st2[-1] > 1.0: st2.append(s)
    return sweeps, st2

rep = {"曲": os.path.basename(src), "長さ秒": round(n / SR, 1), "音": {}}
for k, x in stems.items():
    p = os.path.join(out, k + ".wav"); pk = np.abs(x).max()
    sf.write(p, x / max(pk, 1e-9) * 0.9 if pk > 0 else x, SR)                # 聞きやすいよう、1つずつ大きさをそろえる（大きさは表に書く）
    rep["音"][k] = describe(x)
    if MP3:
        os.system(f'ffmpeg -v error -y -i "{p}" -b:a 192k "{p[:-4]}.mp3" && rm "{p}"')
sw, stp = events(np.stack([L, R], 1))
rep["上がるスイープ（秒）"] = sw; rep["急に止まる所（秒）"] = stp
json.dump(rep, open(os.path.join(out, "分けた音の説明.json"), "w"), ensure_ascii=False, indent=1)
print(f"== {rep['曲']}（{rep['長さ秒']} 秒）")
for k, d in rep["音"].items(): print(f"  {k:28s} {d['大きさdB']:6.1f}dB  {d['ことば']}  （重心 {d['重心Hz']}Hz・1秒に {d['一秒あたりの数']}・伸び {d['伸び_dB']}dB・相関 {d['左右の相関']}）")
print("  上がるスイープ:", sw, " 急に止まる所:", stp)
