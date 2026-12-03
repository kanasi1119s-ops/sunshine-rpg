# レコードの効果音（スクラッチ・針を落とす／上げる・レコードが止まる）を数式で作り、作曲ソフトの音源 kfbVinylFx（番号 273）にする。
#   2026-12-03「路地裏ねこサイファー」（KFB × ヒップホップ）のために作った。今までの音源にスクラッチがなかったため。
#   既存の曲や録音は使っていない（声の「あー」も、のこぎり波を口の形のフィルターに通して作った）。
#   使い方: python3 tools/surge/vinyl_fx.py [--demo-only]   → assets-src/soundfont/extra/kfb-vinyl-fx.sf3・見本 /tmp/kfbm/demo/vinyl-fx.wav
#   鍵盤: C4 ベイビースクラッチ（前・後ろ）／D4 チャープ（短く2回）／E4 トランスフォーマー（細かく切る）／F4 針を落とす／G4 針を上げる／A4 レコードが止まる
#         B4 フレア（4回こする・1小節の半分＝1秒）／C5 シャッター／D5 写真が出てくる「ジーッ」／E5 コイン／F5 缶が落ちる（2026-12-03 追加）
import os, sys, subprocess
import numpy as np, soundfile as sf
from scipy.signal import lfilter, butter, sosfilt

SR = 44100; ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = "/tmp/kfbm/vinyl-fx"; os.makedirs(WORK, exist_ok=True); os.makedirs("/tmp/kfbm/demo", exist_ok=True)
rng = np.random.default_rng(73)

def formant(x, f, bw):
    r = np.exp(-np.pi * bw / SR); th = 2 * np.pi * f / SR
    return lfilter([1 - r], [1, -2 * r * np.cos(th), r * r], x)

def source(sec=1.6):
    """こする元の音: 「ふあっ」という短い声のような音（のこぎり波＋口の形）と、下にうすい金管の和音"""
    t = np.arange(int(sec * SR)) / SR; f0 = 196 * (1 + 0.03 * np.exp(-t * 6))
    ph = np.cumsum(f0) / SR; saw = 2 * (ph % 1) - 1
    v = formant(saw, 760, 90) + 0.7 * formant(saw, 1180, 110) + 0.25 * formant(saw, 2700, 160)
    br = sum(np.sin(2 * np.pi * np.cumsum(f0 * m) / SR) / k for k, m in enumerate((1, 1.5, 2, 3), 1))
    env = np.minimum(1, t / 0.012) * np.exp(-t * 1.4)
    y = (v / np.abs(v).max() * 0.8 + br * 0.15) * env
    return y / np.abs(y).max()

SRC = source()
def crackle(n, amt=1.0):
    x = np.zeros(n); k = rng.random(n) < 0.0009 * amt; x[k] = rng.normal(0, 0.5, k.sum())
    hiss = sosfilt(butter(2, [2500, 9000], "band", fs=SR, output="sos"), rng.normal(0, 0.012 * amt, n))
    return sosfilt(butter(1, 7000, "low", fs=SR, output="sos"), x) + hiss

def scratch(path_pos, gate=None):
    """path_pos: 時間ごとの「元の音のどこを読むか」（秒）。速さが音の高さ、止まっている所は鳴らない"""
    pos = np.clip(path_pos, 0, len(SRC) / SR - 0.01) * SR
    y = np.interp(pos, np.arange(len(SRC)), SRC)
    vel = np.abs(np.gradient(path_pos) * SR); amp = np.clip(vel / 1.0, 0, 1) ** 0.6
    y = y * amp * (gate if gate is not None else 1)
    y = sosfilt(butter(2, 6500, "low", fs=SR, output="sos"), y)        # レコードの針の丸さ（高音を尖らせない）
    return y + crackle(len(y), 0.5)

def stroke(a, b, dur, curve=1.6):
    s = np.linspace(0, 1, max(2, int(dur * SR))); e = (1 - np.cos(np.pi * s ** (1 / curve) )) / 2
    return a + (b - a) * e

def baby():    # 前に押して、後ろに戻す（1拍＝0.5秒）
    return scratch(np.concatenate([stroke(0.0, 0.32, 0.22), stroke(0.32, 0.0, 0.26)]))
def chirp():   # 押す時だけ音を出し、戻す時は切る（2回）
    p = np.concatenate([stroke(0, 0.25, 0.12), stroke(0.25, 0, 0.13), stroke(0, 0.25, 0.12), stroke(0.25, 0, 0.13)])
    g = np.ones(len(p)); n = int(0.12 * SR); m = int(0.13 * SR); g[n:n + m] = 0.08; g[2 * n + m:] = 0.08
    return scratch(p, sosfilt(butter(1, 200, "low", fs=SR, output="sos"), g))
def transformer():   # こすりながら、クロスフェーダーで16分の3連で細かく切る
    p = np.concatenate([stroke(0, 0.45, 0.5), stroke(0.45, 0, 0.5)]); t = np.arange(len(p)) / SR
    g = ((t * 12) % 1 < 0.55).astype(float); return scratch(p, sosfilt(butter(1, 300, "low", fs=SR, output="sos"), g))
def flare():   # 4回こする（1秒）
    p = np.concatenate([stroke(0, 0.3, 0.12), stroke(0.3, 0.05, 0.13)] * 4); return scratch(p)
def needle_drop():   # 「ボッ」という針の当たる音のあと、ぱちぱち
    n = int(1.6 * SR); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * 70 * t) * np.exp(-t * 22) * 0.9 + sosfilt(butter(2, 900, "low", fs=SR, output="sos"), rng.normal(0, 1, n)) * np.exp(-t * 60) * 0.5
    return thump + crackle(n, 3.0) * np.minimum(1, t / 0.05)
def needle_lift():   # 「ジッ」と針がこすれて、ぱちっと離れる
    n = int(0.7 * SR); t = np.arange(n) / SR
    rip = sosfilt(butter(2, [600, 5000], "band", fs=SR, output="sos"), rng.normal(0, 1, n)) * np.exp(-((t - 0.09) / 0.06) ** 2) * 0.8
    sweep = np.sin(2 * np.pi * np.cumsum(np.linspace(900, 140, n)) / SR) * np.exp(-((t - 0.1) / 0.07) ** 2) * 0.3
    click = np.zeros(n); i = int(0.19 * SR); click[i:i + 30] = np.hanning(30) * 0.7
    return rip + sweep + click + crackle(n, 2.0) * np.exp(-t * 4)
def brake():   # レコードが止まる（元の音がだんだん遅く低くなる）
    d = 1.2; s = np.linspace(0, 1, int(d * SR)); speed = (1 - s) ** 1.8
    p = np.cumsum(speed) / SR * 1.0; return scratch(p * 1.0)

def shutter():   # インスタントカメラのシャッター（カシャッ）
    n = int(0.35 * SR); t = np.arange(n) / SR; nz = rng.normal(0, 1, n)
    a = sosfilt(butter(2, [1500, 7000], "band", fs=SR, output="sos"), nz) * np.exp(-t * 90) * 0.9
    b2 = np.roll(sosfilt(butter(2, [900, 5000], "band", fs=SR, output="sos"), nz) * np.exp(-t * 60) * 0.7, int(0.06 * SR))
    thump = np.sin(2 * np.pi * 180 * t) * np.exp(-t * 50) * 0.4
    return a + b2 + thump
def eject():   # 写真が出てくる「ジーッ」（小さなモーターと歯車）
    n = int(1.4 * SR); t = np.arange(n) / SR; f = 118 + 6 * np.sin(2 * np.pi * 3 * t)
    ph = np.cumsum(f) / SR; buzz = np.sign(np.sin(2 * np.pi * ph)) * 0.25 + np.sin(2 * np.pi * ph * 2) * 0.2
    gear = sosfilt(butter(2, [2000, 6000], "band", fs=SR, output="sos"), rng.normal(0, 1, n)) * (0.5 + 0.5 * np.sin(2 * np.pi * 42 * t) ** 8) * 0.25
    env = np.minimum(1, t / 0.04) * np.minimum(1, (1.4 - t) / 0.08)
    return sosfilt(butter(2, 5200, "low", fs=SR, output="sos"), (buzz + gear) * env)

def coin():   # コインを入れる（チャリン → 中で転がって落ちる）
    n = int(0.9 * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for f, a, d in ((3150, 0.5, 9), (4720, 0.35, 12), (6210, 0.25, 15), (2280, 0.3, 7)): y += np.sin(2 * np.pi * f * t) * a * np.exp(-t * d)
    for k, at in enumerate((0.22, 0.31, 0.37, 0.41)):                                       # 中で転がる小さな当たり
        i = int(at * SR); m = min(n - i, int(0.04 * SR)); tt = np.arange(m) / SR
        y[i:i + m] += np.sin(2 * np.pi * (2600 - k * 200) * tt) * np.exp(-tt * 120) * (0.25 - k * 0.04)
    return sosfilt(butter(2, 9000, "low", fs=SR, output="sos"), y)
def can():   # 缶が取り出し口に落ちる「ガコン」
    n = int(0.8 * SR); t = np.arange(n) / SR; nz = rng.normal(0, 1, n)
    thud = np.sin(2 * np.pi * 95 * t) * np.exp(-t * 18) * 0.9 + sosfilt(butter(2, [250, 1200], "band", fs=SR, output="sos"), nz) * np.exp(-t * 30) * 0.6
    clank = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((830, 14), (1370, 18), (2210, 25))) * 0.25
    sec = np.roll(thud * 0.35 + clank * 0.4, int(0.09 * SR)); sec[:int(0.09 * SR)] = 0
    return thud + clank + sec

KEYS = [(60, baby, "ベイビースクラッチ"), (62, chirp, "チャープ"), (64, transformer, "トランスフォーマー"), (65, needle_drop, "針を落とす"),
        (67, needle_lift, "針を上げる"), (69, brake, "レコードが止まる"), (71, flare, "フレア（4回こする）"), (72, shutter, "シャッター"), (74, eject, "写真が出てくる（ジーッ）"), (76, coin, "コインを入れる"), (77, can, "缶が落ちる（ガコン）")]

def main(demo_only=False):
    lines, outs = [], []
    for k, fn_, label in KEYS:
        x = fn_(); x = x / (np.abs(x).max() + 1e-12) * 0.8
        st = np.stack([x, np.roll(x, 7) * 0.97], 1)            # ほんの少しだけ左右に開く
        f = f"fx_{k}.wav"; sf.write(os.path.join(WORK, f), st.astype(np.float32), SR, subtype="FLOAT"); outs.append(st)
        lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={k} hikey={k}"); print(label, f"{len(x) / SR:.2f}秒")
    gap = np.zeros((int(0.4 * SR), 2)); sf.write("/tmp/kfbm/demo/vinyl-fx.wav", np.vstack(sum([[o, gap] for o in outs], [])), SR)
    if demo_only: return
    sfz = os.path.join(WORK, "vinyl-fx.sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
    secs = max(len(o) for o in outs) / SR
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, "kfb-vinyl-fx", "--program", "273", "--seconds", f"{secs + 0.2:.2f}", "--rr", "1", "--q", "7",
                        "--release", "0.3", "--fade", "0.1", "--stereo"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:])

if __name__ == "__main__": main("--demo-only" in sys.argv)
