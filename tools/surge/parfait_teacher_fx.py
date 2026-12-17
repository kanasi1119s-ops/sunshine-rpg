#!/usr/bin/env python3
# この曲だけの効果音を一から作る（2026-12-17・NIKKE のティア「うろこ色のパフェ」とマルチャーナ「赤ペンの子守歌」）。どれも numpy で作った音（録音や既存の素材は使っていない）。
#   333 kfbParfaitFx（ティア）: C4＝スプーンでグラスを鳴らす「チン」／ D4＝スプーンでお皿を鳴らす「トン」／ E4＝竜の声（低くうなって上がる・2.6秒）／ F4＝ろうそくを吹き消す息（0.9秒）
#   334 kfbTeacherFx（マルチャーナ）: C4＝ドローンの羽音（8秒。弾きなおせば続く）／ D4＝赤ペンで丸をつける「キュッ」／ E4＝カーテンを引く「シャー」／
#                                     F4＝あかりを消す「カチ」／ G4＝ドローンが机に下りて羽音が止まる（2.6秒）
# 使い方: python3 tools/surge/parfait_teacher_fx.py
import os, subprocess, shutil
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 44100; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bp = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x, axis=0)
lp = lambda x, f: sosfilt(butter(2, f, "lowpass", fs=SR, output="sos"), x, axis=0)
hp = lambda x, f: sosfilt(butter(2, f, "highpass", fs=SR, output="sos"), x, axis=0)
def fade(y, a=0.003, b=0.05):
    na, nb = int(a * SR), int(b * SR); y[:na] *= np.linspace(0, 1, na)[:, None]; y[-nb:] *= np.linspace(1, 0, nb)[:, None]; return y
def norm(y, p=0.8): return y / (np.abs(y).max() + 1e-9) * p

def glass(seed):
    """グラスの「チン」: うすいガラスの、整数でない倍音（2.0・5.3・9.1倍）がゆっくり消える。左右で少しずらしてうなる"""
    rng = np.random.default_rng(seed); n = int(2.2 * SR); t = np.arange(n) / SR; f0 = 1568.0
    y = np.zeros((n, 2))
    for ch, det in ((0, 1.0), (1, 1.0015)):
        y[:, ch] = sum(a * np.sin(2 * np.pi * f0 * r * det * t + rng.uniform(0, 6)) * np.exp(-t / d) for r, a, d in ((1.0, 1.0, 0.9), (2.32, 0.45, 0.5), (4.18, 0.22, 0.25), (6.7, 0.1, 0.12)))
    tick = hp(rng.normal(0, 1, (int(0.004 * SR), 2)), 3000) * 0.5; y[:len(tick)] += tick
    return norm(fade(y, 0.0005, 0.2), 0.75)

def dish(seed):
    """お皿の「トン」: 低めの陶器（480Hz あたり）が短く鳴る＋スプーンの当たり"""
    rng = np.random.default_rng(seed); n = int(0.6 * SR); t = np.arange(n) / SR; y = np.zeros((n, 2))
    body = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((480, 1.0, 0.09), (1130, 0.5, 0.05), (2310, 0.3, 0.03)))
    y += body[:, None] * np.array([1.0, 0.9]); k = int(0.006 * SR); y[:k] += bp(rng.normal(0, 1, (k, 2)), 1500, 7000) * 0.6
    return norm(fade(y, 0.0005, 0.08), 0.8)

def roar(seed, sec=2.6):
    """竜の声: 低いのこぎり波の束（55→110Hz へ上がる）を、口の形（帯の共鳴）が開きながら通る。のどのざらつきと、遠い残り"""
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; w = t / t[-1]
    f = 55 * 2 ** (1.0 * np.clip(w * 1.6, 0, 1)) * (1 + 0.012 * np.sin(2 * np.pi * 6.5 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR; src = np.zeros(n)
    for k in range(1, 30): src += np.sin(k * ph + rng.uniform(0, 6)) / k
    src += 0.35 * rng.normal(0, 1, n) * (0.5 + 0.5 * np.sin(ph * 0.5))           # のどのざらつき
    y = np.zeros((n, 2))
    for ch, sh in ((0, 1.0), (1, 1.04)):
        out = np.zeros(n)
        for lo, hi, g in ((300, 700, 1.0), (900, 1600, 0.6), (2200, 3200, 0.25)):
            out += g * bp(src, lo * sh * (0.8 + 0.4 * w.mean()), hi * sh)
        y[:, ch] = out
    env = np.minimum(1, t / 0.35) ** 1.5 * np.clip((t[-1] - t) / 0.9, 0, 1) ** 1.3
    y = lp(y, 5000) * env[:, None]
    return norm(fade(y, 0.01, 0.3), 0.85)

def blow(seed, sec=0.9):
    """ろうそくを吹き消す息: 「ふう」。息の雑音が強く出て弱まる。最後に、火が消える小さな「ぽ」"""
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    y = bp(rng.normal(0, 1, (n, 2)), 500, 4500) * (np.minimum(1, t / 0.06) * np.exp(-np.maximum(0, t - 0.08) / 0.22))[:, None]
    y = y / np.abs(y).max() * 0.7; k = int(0.45 * SR); tt = t[: n - k]
    y[k:] += (0.12 * np.sin(2 * np.pi * 180 * tt) * np.exp(-tt / 0.03))[:, None]
    return norm(fade(y, 0.005, 0.1), 0.75)

def drone(seed, sec=8.0):
    """ドローンの羽音: 4枚の羽（約190Hz の羽根の音の倍音）＋小さなモーターの高い音。ゆっくり近づいたり離れたり"""
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; y = np.zeros((n, 2))
    for ch, (f0, d) in enumerate(((188.0, 0.0), (193.5, 0.8))):
        ph = 2 * np.pi * f0 * t + 0.6 * np.sin(2 * np.pi * 0.31 * t + d)
        blade = sum(np.sin(k * ph) / k ** 1.3 for k in range(1, 18))
        motor = 0.12 * np.sin(2 * np.pi * 2350 * t * (1 + 0.004 * np.sin(2 * np.pi * 0.5 * t)))
        y[:, ch] = bp(blade, 150, 3500) + motor + 0.08 * bp(rng.normal(0, 1, n), 2000, 6000)
    y *= (0.75 + 0.25 * np.sin(2 * np.pi * 0.13 * t + np.array([[0.0, 1.2]]).T).T)
    f = int(0.8 * SR); y[:f] *= np.linspace(0, 1, f)[:, None] ** 2; y[-f:] *= np.linspace(1, 0, f)[:, None] ** 2
    return norm(y, 0.5)

def pen(seed):
    """赤ペンの「キュッ」: 紙の上をペン先がこすれて止まる（高い帯の音程が少し上がる）"""
    rng = np.random.default_rng(seed); n = int(0.32 * SR); t = np.arange(n) / SR
    f = 2600 + 1400 * (t / t[-1]) ** 2; ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) * (1 + 0.5 * np.sin(2 * np.pi * 37 * t)); scr = bp(rng.normal(0, 1, n), 3000, 9000)
    y = (0.35 * tone + 0.8 * scr / np.abs(scr).max()) * (np.minimum(1, t / 0.02) * np.minimum(1, (t[-1] - t) / 0.04))
    return norm(fade(np.stack([y, y * 0.9], 1), 0.002, 0.03), 0.7)

def curtain(seed, sec=0.95):
    """保健室のカーテンを引く「シャー」: レールの車輪のころころ（細かい当たり）＋布のこすれ。右から左へ流れる"""
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; w = t / t[-1]
    cloth = bp(rng.normal(0, 1, n), 1200, 7000) * np.sin(np.pi * w) ** 0.7
    roll = np.convolve((rng.random(n) < 260 / SR) * rng.uniform(0.3, 1, n), np.exp(-np.arange(80) / 10.0), "same"); roll = hp(roll, 2500)
    m = 0.6 * cloth / np.abs(cloth).max() + 0.5 * roll / (np.abs(roll).max() + 1e-9)
    y = np.stack([m * (0.4 + 0.6 * w), m * (1.0 - 0.6 * w)], 1)
    return norm(fade(y, 0.01, 0.08), 0.7)

def click(seed):
    """あかりを消す「カチ」: 小さなスイッチの2つの当たり（押す・戻る）"""
    rng = np.random.default_rng(seed); n = int(0.18 * SR); y = np.zeros((n, 2))
    for at, g in ((0, 1.0), (int(0.045 * SR), 0.55)):
        k = int(0.012 * SR); tt = np.arange(k) / SR
        y[at:at + k] += g * (bp(rng.normal(0, 1, (k, 2)), 1800, 9000) * np.exp(-tt / 0.0018)[:, None] + (0.4 * np.sin(2 * np.pi * 3100 * tt) * np.exp(-tt / 0.004))[:, None])
    return norm(fade(y, 0.0003, 0.02), 0.7)

def land(seed, sec=2.6):
    """ドローンが机に下りる: 羽音の高さが下がりながら止まり、最後に脚が机に当たる小さな「こつ」"""
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; w = t / t[-1]
    f = 190 * (1 - 0.82 * w ** 1.4); ph = 2 * np.pi * np.cumsum(f) / SR
    blade = sum(np.sin(k * ph) / k ** 1.3 for k in range(1, 16)); m = bp(blade, 80, 3200) * (1 - w) ** 1.2
    y = np.stack([m, m * 0.95], 1) / np.abs(m).max() * 0.6
    k = int(0.06 * SR); at = int(0.78 * n); tt = np.arange(k) / SR
    y[at:at + k] += (0.4 * np.sin(2 * np.pi * 820 * tt) * np.exp(-tt / 0.012))[:, None] + bp(rng.normal(0, 1, (k, 2)), 1500, 6000) * np.exp(-tt / 0.003)[:, None] * 0.4
    return norm(fade(y, 0.01, 0.2), 0.6)

def bank(name, prog, items, seconds):
    work = f"/tmp/kfbm/{name}"; os.makedirs(work, exist_ok=True); lines = []
    keys = [k for k, _, _ in items]
    for i, (key, nm, x) in enumerate(items):
        f = f"{nm}.wav"; sf.write(os.path.join(work, f), x.astype(np.float32), SR, subtype="FLOAT")
        lo = 0 if i == 0 else key; hi = 127 if i == len(items) - 1 else key
        lines.append(f"<region> sample={f} pitch_keycenter={key} lokey={lo} hikey={hi}")
    open(os.path.join(work, f"{name}.sfz"), "w").write("\n".join(lines) + "\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", os.path.join(work, f"{name}.sfz"), name, "--program", str(prog), "--seconds", str(seconds), "--rr", "1", "--q", "5",
                        "--release", "0.3", "--fade", "0.05", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)

if __name__ == "__main__":
    bank("kfb-parfait-fx", 333, [(60, "glass", glass(11)), (62, "dish", dish(12)), (64, "roar", roar(13)), (65, "blow", blow(14))], 3)
    bank("kfb-teacher-fx", 334, [(60, "drone", drone(21)), (62, "pen", pen(22)), (64, "curtain", curtain(23)), (65, "click", click(24)), (67, "land", land(25))], 8)
