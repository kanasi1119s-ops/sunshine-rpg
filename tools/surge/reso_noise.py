# ノイズを「鳴る音」にしたシンセ（kfbResoNoiseSynth・番号 276）を数式で作る（2026-12-15）
#   人間「リンキン・パークの Numb という曲の構成を調べて」→「サンプリングの音を空間足して作りましょう。」
#   Numb の前奏の音そのもの（録音・サンプル）は使わない。調べて分かった作り方の「方向」だけを使い、一から合成する:
#     白いノイズ → 共鳴の強い（Q の大きい）ローパスフィルター → フィルターの位置を弾いた音の高さに合わせる（キートラッキング）
#     ＝ノイズの中から、その音の高さだけが「ヒュー」と鳴る、息まじりの弦のような音になる。
#   この音源は、左右で別のノイズを使って少し広げ、1オクターブ上にも弱い共鳴を足して芯を作る。押している間は伸びる（ループ）。
#   響き（空間系の FX）は音源には焼きこまず、曲の中で付ける（響きの始まりの遅れ・響かせない低い音のつまみを使う）。
#   使い方: python3 tools/surge/reso_noise.py [--demo-only]   → assets-src/soundfont/extra/kfb-reso-noise.sf3
import os, sys, subprocess
import numpy as np, soundfile as sf
from scipy.signal import lfilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sample as SM

SR = 44100; ROOT = SM.ROOT; WORK = "/tmp/kfbm/reso-noise"; os.makedirs(WORK, exist_ok=True)
rng = np.random.default_rng(1276)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def lowpass_q(x, f, q):
    """RBJ のローパス（共鳴つき）。q が大きいほど、f の所だけが強く鳴る"""
    w = 2 * np.pi * f / SR; a = np.sin(w) / (2 * q); c = np.cos(w)
    b0 = (1 - c) / 2; b1 = 1 - c; b2 = b0; a0 = 1 + a; a1 = -2 * c; a2 = 1 - a
    return lfilter([b0 / a0, b1 / a0, b2 / a0], [1, a1 / a0, a2 / a0], x)
def bandpass(x, f, q):
    w = 2 * np.pi * f / SR; a = np.sin(w) / (2 * q); c = np.cos(w); a0 = 1 + a
    return lfilter([a / a0, 0, -a / a0], [1, -2 * c / a0, (1 - a) / a0], x)

def voice(m, dur=4.0, q=28.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); out = []
    for ch in range(2):                                              # 左右で別のノイズ（少し広がる）
        nz = rng.normal(0, 1, n)
        y = lowpass_q(nz, f, q)                                      # 本体: その音の高さで鳴る共鳴＋その下のこもったノイズ
        y = lowpass_q(y, min(f * 6, 16000), 0.7)                     # ざらつく高い所を少しだけ丸める
        y = y + 0.35 * bandpass(nz, f * 2, q * 1.2) * (q ** 0.5)     # 1オクターブ上の弱い共鳴（芯）
        out.append(y)
    y = np.stack(out, 1); y -= y.mean(0)
    env = np.minimum(1, t / 0.035) * (0.85 + 0.15 * np.exp(-t / 0.25))   # すっと立ち上がる（弓をあてるような頭）
    y = y * env[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

def heavy(m, dur=4.0):
    """重く存在感のある版（kfbResoNoiseHeavy・277。2026-12-15 人間「もうちょい存在感ある重いけど高い音も出せる空間系のも欲しいな」）
    ・その音の高さの共鳴を左右2本（少しずらす）＋1オクターブ下の共鳴（体の重さ）＋1オクターブ上の共鳴（高い所の抜け）
    ・下に、のこぎり波を丸めた弦のような芯を薄く敷いて、音の高さをはっきりさせる（ノイズだけより前に出る）
    ・高い音（C6 より上）は下の共鳴を減らし、上の共鳴を増やして、細くならずに抜けるようにする
    ・ほんの少し飽和させて密度を上げる"""
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); hi = np.clip((m - 84) / 12, 0, 1); out = []
    for ch, det in ((0, -6), (1, 6)):
        fd = f * 2 ** (det / 1200); nz = rng.normal(0, 1, n)
        y = lowpass_q(nz, fd, 24.0)
        y = y + (0.55 * (1 - 0.7 * hi)) * bandpass(rng.normal(0, 1, n), fd / 2, 20) * 20 ** 0.5     # 1オクターブ下（重さ）
        y = y + (0.4 + 0.3 * hi) * bandpass(nz, fd * 2, 30) * 30 ** 0.5                             # 1オクターブ上（抜け）
        ph = np.cumsum(fd * 2 ** (np.array([-9, 0, 9])[:, None] / 1200), axis=1) / SR
        saw = ((2 * (ph % 1) - 1)).sum(0) / 3                                                        # 3本ユニゾンののこぎり波
        saw = lowpass_q(lowpass_q(saw, min(fd * 4, 12000), 0.7), min(fd * 6, 15000), 0.7)
        y = y / (np.abs(y).max() + 1e-9) + 0.22 * saw / (np.abs(saw).max() + 1e-9)
        y = lowpass_q(y, min(f * 8, 17000), 0.7)
        out.append(np.tanh(y * 1.6) / 1.6)
    y = np.stack(out, 1); y -= y.mean(0)
    env = np.minimum(1, t / 0.05) * (0.9 + 0.1 * np.exp(-t / 0.3))
    y = y * env[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

def main(demo_only=False):
    keys = list(range(36, 97, 3)); lines = []
    for k in keys:
        x = voice(k)
        ls, le, c = SM.find_loop(x, int(1.2 * SR), int(3.8 * SR), int(1.5 * SR)); x = SM.crossfade_loop(x, ls, le, int(0.2 * SR)); x = x[:le + 2205]
        x = x / (np.abs(x).max() + 1e-12) * 0.8
        f = f"reso_{k}.wav"; sf.write(os.path.join(WORK, f), x.astype(np.float32), SR, subtype="FLOAT")
        lo = 0 if k == keys[0] else k - 1; hi = 127 if k == keys[-1] else k + 1
        lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={lo} hikey={hi} loop_mode=loop_continuous loop_start={ls} loop_end={le}")
    if demo_only: return
    sfz = os.path.join(WORK, "reso-noise.sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, "kfb-reso-noise", "--program", "276", "--seconds", "4.2", "--rr", "1", "--q", "7",
                        "--release", "0.35", "--fade", "0.05", "--stereo", "--loop"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:])
    lines = []
    for k in list(range(36, 106, 3)):                                  # 重い版は高い所（A7 あたり）まで録っておく
        x = heavy(k)
        ls, le, c = SM.find_loop(x, int(1.2 * SR), int(3.8 * SR), int(1.5 * SR)); x = SM.crossfade_loop(x, ls, le, int(0.2 * SR)); x = x[:le + 2205]
        x = x / (np.abs(x).max() + 1e-12) * 0.8
        f = f"heavy_{k}.wav"; sf.write(os.path.join(WORK, f), x.astype(np.float32), SR, subtype="FLOAT")
        lo = 0 if k == 36 else k - 1; hi = 127 if k == 105 else k + 1
        lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={lo} hikey={hi} loop_mode=loop_continuous loop_start={ls} loop_end={le}")
    sfz = os.path.join(WORK, "reso-noise-heavy.sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, "kfb-reso-noise-heavy", "--program", "277", "--seconds", "4.2", "--rr", "1", "--q", "7",
                        "--release", "0.5", "--fade", "0.05", "--stereo", "--loop"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:])

if __name__ == "__main__": main("--demo-only" in sys.argv)
