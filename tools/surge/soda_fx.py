#!/usr/bin/env python3
# この曲だけの効果音を一から作る（2026-12-20・える姉さんの2曲「フロート・クイーン」「ミッドナイト・スイートトゥース」）。numpy で作った音（録音や既存の素材は使っていない）。
#   344 kfbSodaFx:
#     C4＝炭酸の泡がはじける「しゅわ」（細かい泡のつぶが立ちのぼって消える・1.6秒）
#     D4＝グラスの氷が「からん」（氷どうしが当たって、グラスが少し鳴る・1.2秒）
#     E4＝鉄板でお肉が焼ける「じゅう」（油がはねる音が広がって、だんだん落ちつく・2.4秒）
#     F4＝グラスを置く「ことん」（短い・0.5秒）
# 使い方: python3 tools/surge/soda_fx.py
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parfait_teacher_fx import SR, bp, hp, lp, fade, norm
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def fizz(seed, sec=1.6):
    """泡: 1つ1つの泡は、高い音程が少し上がりながら消える短い「ぷち」。数がはじめ多く、だんだん減る"""
    rng = np.random.default_rng(seed); n = int(sec * SR); y = np.zeros((n, 2)); t_all = np.arange(n) / SR
    dens = lambda t: 900 * np.exp(-t / 0.45) + 60
    t = 0.0
    while t < sec - 0.02:
        t += rng.exponential(1 / dens(t)); s = int(t * SR); k = int(SR * (0.004 + rng.random() * 0.01))
        if s + k >= n: break
        tt = np.arange(k) / SR; f0 = 2500 + rng.random() * 6500
        b = np.sin(2 * np.pi * f0 * tt * (1 + 3 * tt)) * np.exp(-tt / (k / SR / 3)) * (0.2 + rng.random() * 0.8) * (0.4 + 0.6 * np.exp(-t / 0.6))
        p = rng.random(); y[s:s + k, 0] += b * (1 - p); y[s:s + k, 1] += b * p
    hiss = bp(rng.normal(0, 1, (n, 2)), 5000, 12000) * (np.exp(-t_all / 0.5) * 0.08)[:, None]
    return norm(fade(y + hiss, 0.002, 0.3), 0.7)

def ice(seed, sec=1.2):
    """氷の「からん」: かたい当たりが2〜3回＋グラスの高い鳴り（整数でない倍音）"""
    rng = np.random.default_rng(seed); n = int(sec * SR); y = np.zeros((n, 2)); t = np.arange(n) / SR
    for at, g in ((0.0, 1.0), (0.09, 0.55), (0.21, 0.3)):
        s = int(at * SR); k = int(0.025 * SR); tt = np.arange(k) / SR
        clk = bp(rng.normal(0, 1, (k, 2)), 2000, 9000) * np.exp(-tt / 0.004)[:, None] * g
        y[s:s + k] += clk
        ring = sum(a * np.sin(2 * np.pi * 2093 * r * t[:n - s] + rng.random() * 6) * np.exp(-t[:n - s] / d) for r, a, d in ((1, 0.35, 0.5), (2.41, 0.18, 0.25), (3.9, 0.1, 0.12)))
        y[s:, 0] += ring * g * 0.6; y[s:, 1] += ring * g * 0.5
    return norm(fade(y, 0.0005, 0.2), 0.65)

def sizzle(seed, sec=2.4):
    """じゅう: 帯をしぼった雑音のざわめき＋油がはねる細かい「ぱち」。はじめ大きく、だんだん落ちつく"""
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    env = (1 - np.exp(-t / 0.03)) * (0.35 + 0.65 * np.exp(-t / 0.9))
    base = bp(rng.normal(0, 1, (n, 2)), 1800, 9000) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 7 * t + rng.random())))[:, None]
    y = base * env[:, None] * 0.35
    for _ in range(int(140 * sec)):
        s = int(rng.random() ** 1.6 * (n - 500)); k = int(SR * 0.003); g = rng.random() * (1.2 - s / n)
        y[s:s + k, int(rng.random() * 2)] += bp(rng.normal(0, 1, k), 2500, 10000) * g
    return norm(fade(y, 0.01, 0.4), 0.6)

def knock(seed, sec=0.5):
    """グラスを木の台に置く「ことん」"""
    rng = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    body = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((210, 1.0, 0.06), (620, 0.4, 0.03), (1900, 0.25, 0.02)))
    y = np.stack([body, body * 0.9], 1); k = int(0.005 * SR); y[:k] += bp(rng.normal(0, 1, (k, 2)), 800, 6000) * 0.5
    return norm(fade(y, 0.0005, 0.06), 0.75)

if __name__ == "__main__":
    name = "kfb-soda-fx"; work = f"/tmp/kfbm/{name}"; os.makedirs(work, exist_ok=True)
    for f_, fn in (("fizz", fizz(71)), ("ice", ice(72)), ("sizzle", sizzle(73)), ("knock", knock(74))):
        sf.write(f"{work}/{f_}.wav", fn.astype(np.float32), SR, subtype="FLOAT")
    open(f"{work}/{name}.sfz", "w").write("<region> sample=fizz.wav pitch_keycenter=60 lokey=0 hikey=61\n<region> sample=ice.wav pitch_keycenter=62 lokey=62 hikey=63\n"
                                          "<region> sample=sizzle.wav pitch_keycenter=64 lokey=64 hikey=64\n<region> sample=knock.wav pitch_keycenter=65 lokey=65 hikey=127\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", f"{work}/{name}.sfz", name, "--program", "344", "--seconds", "2.5", "--rr", "1", "--q", "5",
                        "--release", "0.2", "--fade", "0.03", "--stereo", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:]); shutil.rmtree(work, ignore_errors=True)
