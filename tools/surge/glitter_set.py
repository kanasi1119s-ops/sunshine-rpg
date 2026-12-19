# 新しいシンセを一から作る（2026-12-19）: キラキラした2つの音
#   人間「新しいシンセでもうちょいキラキラしたのが良いかも」（「へなちょこヒロイン」を聞いて）。
#   既存のシンセは使わず、数式だけで作る（録音や素材は使っていない）。
#   kfbGlitterPluck（番号 341）: フック用のキラキラしたプラック
#     ① ガラスのベル（FM: 2倍と、とても短い 7倍の当たり）＋ ② 3本の少しずらしたのこぎり波を、すぐ閉じるフィルターで「ぴん」と鳴らす
#     ＋ ③ 1オクターブ上のサインが少し長く残る（キラキラの尾）＋ ④ 6kHz より上の、ごく短い「ち」という当たり
#     高い音ほど倍音を減らす（高音で耳に刺さらないように。人間「高音の部分で尖りやすいので気をつける」）
#   kfbGlitterChord（番号 342）: 和音用のキラキラしたスタブ
#     7本ずらしたのこぎり波（フィルターがゆっくり閉じる）＋ 鳴らした瞬間だけ鳴るベルの倍音（2倍・3倍・5倍）＋ 1オクターブ上の薄いサイン
#   コーラス（音程が周期的にゆれる効果）は使わない。広がりは、ずらした音を左右に置くことだけで作る。
#   使い方: python3 tools/surge/glitter_set.py [--demo]   → assets-src/soundfont/extra/kfb-glitter-pluck.sf3・kfb-glitter-chord.sf3
import os, sys, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SR = 44100; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); WORK = "/tmp/kfbm/glitter"; os.makedirs(WORK, exist_ok=True)
rng = np.random.default_rng(1219)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def top_hz(m): return 13000 - max(0, m - 72) * 260             # 高い音ほど上を早く切る（C5 より上で、1半音ごとに 260Hz ずつ下げる）

def saw_filtered(f, t, fc, top, phase):
    """帯域を制限したのこぎり波（倍音を足していく）。fc(t)＝時間で動くフィルターの切れ目。4次のなだらかな肩"""
    y = np.zeros(len(t)); K = int(min(60, top / f))
    ph = 2 * np.pi * f * t + phase
    for k in range(1, K + 1):
        g = 1.0 / (1.0 + (k * f / fc) ** 4)
        if g.max() < 1e-3: break
        y += (g / k) * np.sin(k * ph)
    return y

def glitter_pluck(m, dur=2.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); top = top_hz(m); L = np.zeros(n); R = np.zeros(n)
    # ① ガラスのベル
    mod = np.sin(2 * np.pi * 2 * f * t) * (1.6 * np.exp(-t / 0.08) + 0.25) + np.sin(2 * np.pi * 7 * f * t) * 0.9 * np.exp(-t / 0.012) * (f * 7 < top)
    bell = np.sin(2 * np.pi * f * t + mod) * np.exp(-t / 0.5)
    # ② ぴんと鳴るのこぎり（3本・±7セント）
    fc = 1200 + 9000 * np.exp(-t / 0.06) + 600 * np.exp(-t / 0.4)
    env = np.minimum(1, t / 0.0015) * (0.75 * np.exp(-t / 0.18) + 0.25 * np.exp(-t / 0.9))
    for det, pan in ((-7, 0.2), (0, 0.5), (7, 0.8)):
        s = saw_filtered(f * 2 ** (det / 1200), t, fc, top, rng.uniform(0, 6.28)) * env
        L += s * (1 - pan) * 0.55; R += s * pan * 0.55
    # ③ 1オクターブ上のキラキラの尾（左右に少しずらす）
    if 2 * f < top:
        for det, pan in ((-4, 0.3), (4, 0.7)):
            sh = np.sin(2 * np.pi * 2 * f * 2 ** (det / 1200) * t + rng.uniform(0, 6.28)) * np.minimum(1, t / 0.004) * np.exp(-t / 0.7) * 0.22
            L += sh * (1 - pan); R += sh * pan
    # ④ ごく短い高い当たり
    nz = rng.normal(0, 1, n); nz = nz - np.convolve(nz, np.ones(8) / 8, "same"); tick = nz * np.exp(-t / 0.004) * 0.12
    L += bell * 0.45 + tick; R += bell * 0.45 + tick * 0.9
    y = np.stack([L, R], 1); y = np.tanh(y / (np.abs(y).max() + 1e-9) * 0.9) / 0.9
    fade = int(0.08 * SR); y[-fade:] *= np.linspace(1, 0, fade)[:, None]
    return y

def glitter_chord(m, dur=2.6):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); top = top_hz(m) - 1500; L = np.zeros(n); R = np.zeros(n)
    fc = 2200 + 5500 * np.exp(-t / 0.25)
    env = np.minimum(1, t / 0.004) * (0.55 + 0.45 * np.exp(-t / 0.35)) * np.exp(-t / 3.0)
    for det, pan in ((-14, 0.05), (-9, 0.2), (-4, 0.35), (0, 0.5), (4, 0.65), (9, 0.8), (14, 0.95)):
        s = saw_filtered(f * 2 ** (det / 1200), t, fc, top, rng.uniform(0, 6.28)) * env
        L += s * (1 - pan) * 0.3; R += s * pan * 0.3
    for h, a, tau in ((2, 0.35, 0.25), (3, 0.18, 0.12), (5, 0.08, 0.05)):           # 鳴らした瞬間だけのベル
        if h * f < top:
            b = np.sin(2 * np.pi * h * f * t + rng.uniform(0, 6.28)) * np.exp(-t / tau) * a * np.minimum(1, t / 0.002); L += b; R += b
    if 2 * f < top:
        sh = np.sin(2 * np.pi * 2 * f * t) * 0.08 * env; L += sh * 0.6; R += sh * 0.4
    y = np.stack([L, R], 1); y = y / (np.abs(y).max() + 1e-9)
    fade = int(0.1 * SR); y[-fade:] *= np.linspace(1, 0, fade)[:, None]
    return y

def build(name, fn, keys):
    d = os.path.join(WORK, name); os.makedirs(d, exist_ok=True); lines = []
    for k in keys:
        x = fn(k); x = x / (np.abs(x).max() + 1e-12) * 0.8; f = f"{name}_{k}.wav"
        sf.write(os.path.join(d, f), x.astype(np.float32), SR, subtype="FLOAT")
        lo = 0 if k == keys[0] else k - 1; hi = 127 if k == keys[-1] else k + 1
        lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={lo} hikey={hi}")
    return d, lines

if __name__ == "__main__":
    keys = list(range(36, 109, 3))
    for name, prog, fn, secs in (("glitter-pluck", 341, glitter_pluck, 2.0), ("glitter-chord", 342, glitter_chord, 2.6)):
        d, lines = build(name, fn, keys)
        sfz = os.path.join(d, name + ".sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
        cmd = ["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, f"kfb-{name}", "--program", str(prog), "--seconds", f"{secs + 0.1:.2f}", "--rr", "1", "--q", "7",
               "--release", "0.6" if "pluck" in name else "0.9", "--fade", "0.08", "--stereo"]
        o = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True); print(name, (o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:])
