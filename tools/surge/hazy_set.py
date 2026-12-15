# 2つで1組の音源を数式で作り、作曲ソフトの音源にする（2026-12-15）
#   kfbHazySinePluck（番号 274）: ぼやけたサインのプラック
#   kfbVelocityFallPad（番号 275）: 音程が落ちるパッド
#   人間が「学習ページ」のチャットで作らせた2つの音（「つめて」で詰めた版。「これセットで使うようにして」）を、こちらの作曲ソフトにも入れる。
#   2026-12-15 人間が、その音の録音2本（空間FXあり）を渡し「録音と同じ音になるよう作り直す」を選んだ。
#   あちらのチャットの作り方（詰めた版の数値）をそのまま写し、渡された録音と測りくらべて合わせる。番号もあちらと同じ 274・275。
#   プラック: サイン＋控えめな1オクターブ下のサイン・2本のユニゾン（±10セント・左右に少し広げる）・短く減ったあとに長い余韻が残る・
#             0.186秒ごとに新しい値へなめらかに移るゆっくりした音程のゆれ・鳴らした直後に少し高く、1秒かけて落ち着く
#   パッド: 押している間は音程がまっすぐ。離したときに約0.3秒で落ちる。落ち幅は強さで変わる（強さ0で約2.5半音・127で1オクターブ。
#           音源の設定でやる: sfz-to-sf3.mjs の --fall）。7本ユニゾンのやわらかいサイン系。重ねた音どうしの打ち消し（音が痩せる）はならす
#   使い方: python3 tools/surge/hazy_set.py [--demo-only]   → assets-src/soundfont/extra/kfb-hazy-sine-pluck.sf3・kfb-velocity-fall-pad.sf3
#   曲の台本では hazy_lib.hazy_set(S) で、2つを空間系の FX（残響＋広がり）と一緒に作る（片方だけ・FX なしでは使わない）。
import os, sys, subprocess
import numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sample as SM

SR = 44100; ROOT = SM.ROOT; WORK = "/tmp/kfbm/hazy"; os.makedirs(WORK, exist_ok=True)
rng = np.random.default_rng(1215)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def smooth_rand(n, step_s, depth):
    """一定の間かくで新しい値を選び、サインの形でなめらかにつなぐゆれ（RAND・Sine Interpolate）"""
    k = int(step_s * SR); pts = rng.uniform(-1, 1, n // k + 3) * depth; i = np.arange(n); j, f = np.divmod(i, k)
    w = 0.5 - 0.5 * np.cos(np.pi * f / k); return pts[j] * (1 - w) + pts[j + 1] * w
def osc(freq_curve, detune_c, phase=0.0, harm=None):
    ph = 2 * np.pi * np.cumsum(freq_curve * 2 ** (detune_c / 1200)) / SR + phase
    y = np.sin(ph)
    if harm: y = y + sum(a * np.sin(h * ph) for h, a in harm)
    return y

PL = dict(drift=7.0, settle=14.0, sub=0.32, tau=0.22, tail=0.28, tail_tau=0.9)   # 詰めた版の数値（録音の音を測って: 短い減衰のあと長い余韻・下のオクターブは控えめ）
def pluck(m, dur=2.4):
    n = int(dur * SR); t = np.arange(n) / SR
    drift = smooth_rand(n, 0.186, PL["drift"]) + PL["settle"] * np.exp(-t / 0.35)
    f = hz(m) * 2 ** (drift / 1200); L = np.zeros(n); R = np.zeros(n)
    for det, pan in ((-10, 0.25), (10, 0.75)):
        a = osc(f, det, rng.uniform(0, 6.28)) + PL["sub"] * osc(f / 2, -det * 0.6, rng.uniform(0, 6.28))
        L += a * (1 - pan); R += a * pan
    env = np.minimum(1, t / 0.002) * (np.where(t < 0.02, 1.0, np.exp(-(t - 0.02) / PL["tau"])) * (1 - PL["tail"]) + PL["tail"] * np.exp(-t / PL["tail_tau"]))
    y = np.stack([L, R], 1) * env[:, None]; y = y / (np.abs(y).max() + 1e-9); y = np.tanh(y * 0.7) / 0.7       # ほんの少しあたたかく（倍音はわずか）
    fade = int(0.05 * SR); y[-fade:] *= np.linspace(1, 0, fade)[:, None]
    return y

def pad(m, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR
    f = hz(m) * 2 ** (smooth_rand(n, 0.5, 4.0) / 1200)                # 音程は鳴らしている間はまっすぐ。落ちるのは離したとき（音源の設定）
    L = np.zeros(n); R = np.zeros(n)
    for det, pan in ((-15, 0.05), (-10, 0.2), (-4, 0.38), (0, 0.5), (4, 0.62), (10, 0.8), (15, 0.95)):     # 7本ユニゾン
        a = osc(f, det, rng.uniform(0, 6.28), harm=[(2, 0.12), (3, 0.05)])
        L += a * (1 - pan); R += a * pan
    for ch in (L, R):                                                  # うなりで音量が上下しすぎないよう、なめらかな音量（80ms）でならす
        lv = np.sqrt(uniform_filter1d(ch ** 2, int(0.08 * SR)) + 1e-9); ch *= (np.sqrt((ch ** 2).mean()) / lv) ** 0.85
    env = np.minimum(1, t / 0.06) * (0.75 + 0.25 * np.exp(-t / 0.5))
    return np.stack([L, R], 1) * env[:, None] * 0.5

def build(name, fn, sustain, keys):
    d = os.path.join(WORK, name); os.makedirs(d, exist_ok=True); lines = []
    for k in keys:
        x = fn(k)
        if sustain:
            ls, le, c = SM.find_loop(x, int(2.0 * SR), int(4.6 * SR), int(1.2 * SR)); x = SM.crossfade_loop(x, ls, le, int(0.12 * SR)); x = x[:le + 2205]; loop = (ls, le)
        else: loop = None
        x = x / (np.abs(x).max() + 1e-12) * 0.8
        f = f"{name}_{k}.wav"; sf.write(os.path.join(d, f), x.astype(np.float32), SR, subtype="FLOAT")
        lo = 0 if k == keys[0] else k - 1; hi = 127 if k == keys[-1] else k + 1
        lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={lo} hikey={hi}" + (f" loop_mode=loop_continuous loop_start={loop[0]} loop_end={loop[1]}" if loop else ""))
    return d, lines

if __name__ == "__main__":
    keys = list(range(24, 109, 3))
    for name, prog, fn, sus in (("hazy-sine-pluck", 274, pluck, False), ("velocity-fall-pad", 275, pad, True)):
        d, lines = build(name, fn, sus, keys)
        if "--demo-only" in sys.argv: continue
        sfz = os.path.join(d, name + ".sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
        secs = (5.0 if sus else 2.4) + 0.2
        cmd = ["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, f"kfb-{name}", "--program", str(prog), "--seconds", f"{secs:.2f}", "--rr", "1", "--q", "7",
               "--release", "1.6" if sus else "2.2", "--fade", "0.05" if sus else "0.3", "--stereo"] + (["--loop", "--fall", "1200", "--fall-min", "250", "--fall-time", "0.28"] if sus else [])
        o = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True); print(name, (o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:])
