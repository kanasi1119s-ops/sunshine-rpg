#!/usr/bin/env python3
"""曲を楽器ごとに分ける（学習済みモデル Demucs htdemucs_6s を使う。2026-12-20）。
人間「全然音分けられてない。とりあえず1曲づつ音元を分けよう。」→ Demucs（Meta・MIT ライセンス）のダウンロードを人間が許可。
  1. Demucs で6つに分ける: ドラム・ベース・歌・ギター・ピアノ（鍵盤やのばす和音のシンセもここに入りやすい）・その他
  2. ドラムを、高さと「打つ／のびる」でさらに4つ: キック・スネアやクラップ・ハットやシンバル・タムやシンバルの鳴り
参考にした曲は、音の作りを調べるためだけに使う（メロディ・コード進行は写さない）。分けた音は外に出さない。
  3. 分けた音ごとに tools/audio-check/sound_recipe.py で、1音ずつの高さ・包絡・倍音（出だしとあと）・広がり・動き方・リズムの型・空間を測り、
     「分析.txt」（ことば）と「分析_<音>.json」（数字）に書く（人間「数字、文字列の構築まで詳しく分析できるようにして」）
使い方: TORCH_HOME=/tmp/torchhome python3 -I tools/audio-check/separate_ai.py 曲.wav 出力フォルダ [--bpm 132]（テンポを書かないと、曲から見立てる）"""
import sys, os, torch, numpy as np, soundfile as sf, librosa
from demucs.pretrained import get_model
from demucs.apply import apply_model
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
BPM = float(sys.argv[sys.argv.index("--bpm") + 1]) if "--bpm" in sys.argv else None
m = get_model("htdemucs_6s"); m.eval(); torch.set_num_threads(2)
x, sr = sf.read(src, dtype="float32", always_2d=True)
if x.shape[1] == 1: x = np.repeat(x, 2, 1)
if sr != m.samplerate: x = librosa.resample(x.T, orig_sr=sr, target_sr=m.samplerate).T; sr = m.samplerate
wav = torch.from_numpy(np.ascontiguousarray(x.T)); ref = wav.mean(0); wav = (wav - ref.mean()) / (ref.std() + 1e-8)
with torch.no_grad():
    s = apply_model(m, wav[None], device="cpu", shifts=1, split=True, overlap=0.25, progress=False)[0]
s = s * (ref.std() + 1e-8) + ref.mean()
JA = {"drums": "ドラム", "bass": "ベース", "other": "その他", "vocals": "歌", "guitar": "ギター", "piano": "鍵盤・のばす和音"}
for name, y in zip(m.sources, s): sf.write(f"{out}/{JA[name]}.wav", y.numpy().T, sr)
d, _ = sf.read(f"{out}/ドラム.wav"); n = len(d)
XL, XR = [librosa.stft(d[:, c], n_fft=4096, hop_length=1024) for c in (0, 1)]
A = np.abs((XL + XR) / 2); fr = librosa.fft_frequencies(sr=sr, n_fft=4096)[:, None]
H, P = librosa.decompose.hpss(A, kernel_size=(31, 31), margin=1.0)
b = lambda lo, hi: ((fr >= lo) & (fr < hi)).astype(float)
C = {"ドラム_キック": (P + H) * b(0, 140), "ドラム_スネア・クラップ": P * b(140, 5000) + H * b(140, 5000) * 0.5,
     "ドラム_ハット・シンバル": (P + H) * b(5000, 30000), "ドラム_タム・シンバルの鳴り": H * b(140, 5000) * 0.5}
pw = {k: v ** 2 for k, v in C.items()}; t = sum(pw.values()) + 1e-12
for k, p in pw.items():
    mk = p / t; sf.write(f"{out}/{k}.wav", np.stack([librosa.istft(mk * XL, hop_length=1024, length=n), librosa.istft(mk * XR, hop_length=1024, length=n)], 1), sr)
for f in sorted(os.listdir(out)):
    y, _ = sf.read(os.path.join(out, f)); print(f"  {f:28s} {20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9):6.1f}dB")

import subprocess
if BPM is None:
    mono, _ = librosa.load(src, sr=22050); BPM = float(np.atleast_1d(librosa.beat.beat_track(y=mono, sr=22050)[0])[0])
rec = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sound_recipe.py"); txt = [f"テンポ {BPM:.1f}\n"]
for f in sorted(os.listdir(out)):
    if not f.endswith(".wav") or f == "ドラム.wav": continue
    y, _ = sf.read(os.path.join(out, f))
    if 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9) < -55: txt.append(f"== {f[:-4]}: ほとんど鳴っていない\n"); continue
    o = subprocess.run([sys.executable, "-I", rec, os.path.join(out, f), "--bpm", str(BPM), "--json", os.path.join(out, f"分析_{f[:-4]}.json")], capture_output=True, text=True)
    txt.append(f"== {f[:-4]}\n{o.stdout.strip()}\n")
open(os.path.join(out, "分析.txt"), "w").write("\n".join(txt)); print("分析:", os.path.join(out, "分析.txt"))
