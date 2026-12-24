#!/usr/bin/env python3
"""歌が伴奏にうもれていないかを、仕上がった曲で場面ごとに測る（2026-12-24・U17-43 で作った）。
  python3 tools/vt3/vocal_clarity.py 曲.json 仕上がった曲.mp3 歌のステム.flac [--asr 歌詞.txt]

  ① 歌 − 伴奏（dB）: 仕上がった曲から歌のステムを引いて伴奏を作り、歌が鳴っている間だけの大きさをくらべる（耳の感じ方に近い重みつき）。
     目安: どの場面も −2〜−3dB くらいにそろえる。−4dB より下の場面は、言葉がうもれやすい（これまでの曲の標準 vocalLevel 0.6 は −5〜−6dB くらい）。
     この目安は測って決めた仮のもの。耳で「声が大きい・小さい」と言われたら、そちらに合わせて直す。歌の大きさを決めておいた音で試して、測りちがいは 0.4dB まで。
     直し方: 台本の js["vocalRide"] = [[はじめの拍, おわりの拍, dB], …]（場面ごと）と vocalLevel（曲全体）を変えて、混ぜ直す（歌い直しはいらない）。
  ② --asr: 音声認識（faster-whisper の small）に聞かせて、書いた歌詞とどれだけ合うかを出す。歌声は話し声より聞き取りにくいので、数字は低く出る。
     同じ作り方の曲どうしをくらべるときだけ使う（「夜明けの窓口」24%・別バージョン 33%・「お礼の行列」46%・「鍵盤荘、空室あり」41%）。最後は耳で確かめる。
     準備: pip install --target /tmp/fw faster-whisper、モデルは Systran/faster-whisper-small を /tmp/fw-small に置く（FW=・FW_MODEL= で場所を変えられる）"""
import sys, os, re, json, subprocess, difflib
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt


def read(path, sr=44100):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(sr), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def weight(z, sr):
    """耳の感じ方に近い重み（低い所を弱め、1.5kHz より上を少し強める）"""
    z = sosfilt(butter(2, 100, "hp", fs=sr, output="sos"), z.mean(1)); return z + 0.6 * sosfilt(butter(1, 1500, "hp", fs=sr, output="sos"), z)


def scenes(js):
    out = []; b = 0; seen = {}
    for s in js["sections"]:
        seen[s["kind"]] = seen.get(s["kind"], 0) + 1; out.append((f"{s['kind']}{seen[s['kind']]}", b, b + s["bars"])); b += s["bars"]
    return out


def balance(js, mix, voc):
    sr = 44100; x, v = read(mix, sr), read(voc, sr); bar = js.get("beats", 4) * 60 / js["bpm"]
    # mp3 の先頭のずれを合わせる: 歌がいちばん大きい20秒で、いちばんよく重なる所をさがす
    e = np.convolve(np.abs(v).mean(1)[::441], np.ones(2000), "valid"); a = int(np.argmax(e)) * 441; a = max(2400, min(a, len(x) - 20 * sr - 2400)); n = 20 * sr; ref = x[a:a + n].mean(1)
    d = max(range(-60, 2400), key=lambda d_: float(np.dot(ref, v[a - d_:a - d_ + n].mean(1)[:n])) if a - d_ >= 0 and a - d_ + n <= len(v) else -1e9)
    v = np.vstack([np.zeros((max(d, 0), 2)), v[max(-d, 0):]])[:len(x)]; v = np.vstack([v, np.zeros((len(x) - len(v), 2))])
    # 半秒ごとに、歌が仕上がった曲の中で何倍になっているかを求める（最小二乗）
    h = sr // 2; G = []
    for i in range(0, len(x) - h, h):
        p = (v[i:i + h] ** 2).sum(); G.append((x[i:i + h] * v[i:i + h]).sum() / p if p > 0.2 else np.nan)
    G = np.array(G); m = np.nanmedian(G); G = np.where(np.isnan(G), m, np.clip(G, m * 0.5, m * 2)); g = np.interp(np.arange(len(x)), (np.arange(len(G)) + 0.5) * h, G)[:, None]
    kv, kb = weight(v * g, sr), weight(x - v * g, sr); w = int(0.05 * sr); rows = []
    for name, b0, b1 in scenes(js):
        s0, s1 = int(b0 * bar * sr), min(int(b1 * bar * sr), len(x)); q = (s1 - s0) // w
        if q < 4: continue
        ra = (kv[s0:s0 + q * w].reshape(q, w) ** 2).mean(1); rb = (kb[s0:s0 + q * w].reshape(q, w) ** 2).mean(1); on = ra > ra.max() * 0.01
        if ra.max() < 1e-6: continue
        r = 10 * np.log10(ra[on].mean() / max(rb[on].mean(), 1e-12)); rows.append((name, b0, b1, r))
        print(f"  {'△' if r < -4 else '○'} {name:12s} {b0 + 1:3d}〜{b1:3d}小節  歌 − 伴奏 {r:+.1f}dB")
    lo = min(rows, key=lambda r: r[3]); print(f"  いちばんうもれやすい場面: {lo[0]}（{lo[3]:+.1f}dB）・場面どうしの差 {max(r[3] for r in rows) - lo[3]:.1f}dB")


def asr(mix, lyr):
    sys.path.insert(0, os.environ.get("FW", "/tmp/fw"))
    from faster_whisper import WhisperModel
    W = WhisperModel(os.environ.get("FW_MODEL", "/tmp/fw-small"), device="cpu", compute_type="int8", cpu_threads=2)
    norm = lambda s: re.sub(r"[\s　、。「」！？!?・…,.（）()]", "", s); T = norm("\n".join(open(lyr).read().split("\n")[1:])); x = read(mix, 16000).mean(1).astype(np.float32); H = ""
    for a in range(0, len(x), 24 * 16000):
        seg, _ = W.transcribe(x[a:a + 25 * 16000], language="ja", beam_size=5, condition_on_previous_text=False, temperature=0); H += "".join(s.text for s in seg)[:140]
    m = sum(b.size for b in difflib.SequenceMatcher(None, T, norm(H), autojunk=False).get_matching_blocks()); print(f"  音声認識で聞き取れた歌詞: {m / len(T) * 100:.0f}%（目安。同じ作り方の曲どうしでくらべる）\n  聞こえた言葉: {H[:300]}")


if __name__ == "__main__":
    A = sys.argv[1:]; js = json.load(open(A[0])); print(f"■ {js['title']}"); balance(js, A[1], A[2])
    if "--asr" in A: asr(A[1], A[A.index("--asr") + 1])
