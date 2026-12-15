# 芯のあるシンセ（kfbCoreReso・番号 278）を根本から作り直す（2026-12-15）
#   人間「シンセ、根本的な所から新しく作りましょう。もっと芯のある音にして。」
#   前の2つ（kfbResoNoiseSynth 276・kfbResoNoiseHeavy 277）は「ノイズを共鳴させて音にする」作り方だったので、音の高さの芯が弱かった。
#   この音は土台を入れかえる: 芯は「はっきり音の高さを持つ発振器」、ノイズは息（空気）として薄く足すだけ。
#   1) 発振器: のこぎり波と矩形波を混ぜ（倍音を全部持つ体＋奇数倍音の太さ）、1オクターブ下の正弦波を少し。倍音はナイキストの手前で止めて濁らせない
#   2) 3本ユニゾン（±7セント）を左右に分けて厚みと広がり。ビブラートは入れない（人間「ゴムが伸びている音」は嫌い）
#   3) 2段のローパス（24dB）を、弾いた音の高さに合わせて置く（キートラッキング）。共鳴は3倍音のあたりを少し持ち上げる＝声のような芯
#   4) 弾いた瞬間だけフィルターが開いて 0.15秒で閉じる＝音の頭がはっきりする（埋もれない）
#   5) 息: その音の高さに共鳴させたノイズを -14dB ほど。高い音ほど少し増やして、細くならず空気が残る
#   6) ほんの少し飽和させて密度を上げる。響き（空間系の FX）は焼きこまず、曲の中で付ける
#   使い方: python3 tools/surge/core_reso.py   → assets-src/soundfont/extra/kfb-core-reso.sf3
import os, sys, subprocess
import numpy as np, soundfile as sf
from scipy.signal import lfilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sample as SM

SR = 44100; ROOT = SM.ROOT; WORK = "/tmp/kfbm/core-reso"; os.makedirs(WORK, exist_ok=True)
rng = np.random.default_rng(1278)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, f, q):
    f = min(f, SR * 0.45); w = 2 * np.pi * f / SR; a = np.sin(w) / (2 * q); c = np.cos(w)
    b0 = (1 - c) / 2; a0 = 1 + a
    return lfilter([b0 / a0, (1 - c) / a0, b0 / a0], [1, -2 * c / a0, (1 - a) / a0], x)
def bp(x, f, q):
    f = min(f, SR * 0.45); w = 2 * np.pi * f / SR; a = np.sin(w) / (2 * q); c = np.cos(w); a0 = 1 + a
    return lfilter([a / a0, 0, -a / a0], [1, -2 * c / a0, (1 - a) / a0], x)
def osc(f, n, phase):
    """帯域を制限したのこぎり波＋矩形波（加算合成）。倍音は 16kHz の手前まで"""
    t = np.arange(n) / SR; K = max(1, int(16000 / f)); y = np.zeros(n)
    for k in range(1, K + 1):
        a = 1.0 / k * 0.65 + (1.0 / k * 0.45 if k % 2 else 0.0)          # のこぎり（全部）＋矩形（奇数）
        y += a * np.sin(2 * np.pi * f * k * t + phase * k)
    return y

def voice(m, dur=4.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); hi = np.clip((m - 72) / 24, 0, 1)
    out = []
    for side, dets in ((0, (-7, 0)), (1, (0, 7))):
        y = sum(osc(f * 2 ** (d / 1200), n, rng.uniform(0, 6.28)) for d in dets) / 2
        y = y + 0.35 * np.sin(2 * np.pi * f / 2 * t + rng.uniform(0, 6.28))          # 1オクターブ下の正弦波（重さ）
        body = lp(lp(y, f * 3.2, 1.6), f * 3.2, 0.9)                                    # 24dB・3倍音あたりを少し持ち上げる
        bite = lp(lp(y, f * 7.0, 1.2), f * 7.0, 0.8)                                    # 弾いた瞬間だけ開く
        w = np.exp(-t / 0.15); y = body * (1 - w) + bite * w
        nz = rng.normal(0, 1, n); air = bp(nz, f, 25) * 5 + 0.5 * bp(nz, f * 2, 30) * 5.5   # 息（その音の高さに共鳴したノイズ）
        y = y / (np.abs(y).max() + 1e-9) + (0.2 + 0.15 * hi) * air / (np.abs(air).max() + 1e-9)
        out.append(np.tanh(y * 1.4) / 1.4)
    y = np.stack(out, 1); y -= y.mean(0)
    env = np.minimum(1, t / 0.012) * (0.82 + 0.18 * np.exp(-t / 0.4))                  # すぐ立ち上がり、少しだけ落ちて伸びる
    y = y * env[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

def main():
    keys = list(range(36, 106, 3)); lines = []
    for k in keys:
        x = voice(k)
        ls, le, c = SM.find_loop(x, int(1.2 * SR), int(3.8 * SR), int(1.5 * SR)); x = SM.crossfade_loop(x, ls, le, int(0.15 * SR)); x = x[:le + 2205]
        x = x / (np.abs(x).max() + 1e-12) * 0.8
        f = f"core_{k}.wav"; sf.write(os.path.join(WORK, f), x.astype(np.float32), SR, subtype="FLOAT")
        lo = 0 if k == keys[0] else k - 1; hi = 127 if k == keys[-1] else k + 1
        lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={lo} hikey={hi} loop_mode=loop_continuous loop_start={ls} loop_end={le}")
    sfz = os.path.join(WORK, "core-reso.sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, "kfb-core-reso", "--program", "278", "--seconds", "4.2", "--rr", "1", "--q", "7",
                        "--release", "0.4", "--fade", "0.05", "--stereo", "--loop"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:])

if __name__ == "__main__": main()
