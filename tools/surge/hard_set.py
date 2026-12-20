#!/usr/bin/env python3
# 「電子音楽系／ロックと電子の混ざり」の曲のための音源を、数式で一から作る（2026-12-20）。録音や既存の素材は使っていない。
#   人間が渡した参考の録音4本（テンポ 120・132・140・185。映像はまっ黒で音だけ）を測って分かったこと:
#     - キックは「音程のある楽器」。打った瞬間は高く（約 350Hz）、0.1〜0.15 秒で下がって、低い音程のまま伸びる（尾）。尾の音程は小節ごとに変わる（ベースの役も兼ねる）
#     - キックの尾のすき間に、同じ音色の低い音がふくらんで入る（裏のベース）
#     - 上の方では、のばした和音・旋律が一定に鳴り続ける（ノコギリ波を何本も重ねた厚い音）
#     - 場面の変わり目に、上へ駆け上がるスイープ（0.5〜1 秒で 200Hz→4kHz）・雑音の上昇・ぴたっと止まる所
#     - 調べたこと（ハードスタイル系の作り方）: キックは「トク（5〜15ms のアタック）」と「尾（音程のある歪んだ音）」の2つでできていて、
#       歪ませる前に EQ をかけると、強く歪ませても音がにごらない。尾の音程は旋律に合わせて変える（いちばん大事）
#   作る音源（番号）:
#     345 kfbHardKick   音程のあるキック（尾が長い・ハードスタイル寄り）。鳴らす音の高さ＝尾の音程（E1〜E3 くらいで使う）
#     346 kfbPunchKick  音程のあるキック（尾が短い・速い曲やロックと混ぜる曲用）
#     347 kfbTailBass   キックの尾と同じ音色の、のばせる低音（裏のベース。表情の「ふくらませて入る」で、逆回しのベースになる）
#     348 kfbHardLead   厚いノコギリ波のリード（7本重ね・少し歪ませ、高い所は丸める）
#     349 kfbAnthemSaw  広がる和音用のノコギリ波（9本重ね・左右に広い）
#     350 kfbHardFx     場面転換の効果音（C4 雑音の上昇 7 秒・D4 雑音の下降 2 秒・E4 低い一撃・F4 逆回しのシンバル 2 秒・
#                       G4 駆け上がるスイープ 1 秒・A4 止まる音（テープが止まる感じ）・B4 細かく切れる音・C5 低い音が落ちる 2 秒）
# 使い方: python3 tools/surge/hard_set.py [--demo-only]
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sample as SM

SR = 44100; ROOT = SM.ROOT; WORK = "/tmp/kfbm/hard"; os.makedirs(WORK, exist_ok=True)
rng = np.random.default_rng(1220)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def filt(x, kind, f, order=2):
    f = np.atleast_1d(f); f = np.clip(f, 20, SR / 2 - 100)
    return sosfilt(butter(order, f if len(f) > 1 else f[0], kind, fs=SR, output="sos"), x, axis=0)
def peq(x, f0, q, db):
    A = 10 ** (db / 40); w = 2 * np.pi * f0 / SR; al = np.sin(w) / (2 * q); c = np.cos(w)
    b = np.array([1 + al * A, -2 * c, 1 - al * A]); a = np.array([1 + al / A, -2 * c, 1 - al / A])
    from scipy.signal import lfilter
    return lfilter(b / a[0], a / a[0], x, axis=0)
def fade(y, a=0.002, b=0.05):
    na, nb = int(a * SR), int(b * SR)
    if na: y[:na] *= np.linspace(0, 1, na)[:, None] if y.ndim > 1 else np.linspace(0, 1, na)
    if nb: y[-nb:] *= np.linspace(1, 0, nb)[:, None] if y.ndim > 1 else np.linspace(1, 0, nb)
    return y
def st(m): return np.stack([m, m], 1)

# ---- キック -----------------------------------------------------------------------------------------
def tail_tone(f, n, drive):
    """尾の音色: サイン＋2倍音を、歪ませる前に 2〜3 倍音の所を持ち上げてから、なめらかに歪ませる（にごらない）"""
    t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.18 * np.sin(2 * ph + 0.4)
    x = x + 0.6 * peq(x, 2.5 * float(np.median(f)), 1.2, 6) - 0.6 * x     # 歪ませる前の EQ
    y = np.tanh(drive * x) / np.tanh(drive)
    y = peq(y, 3000, 0.8, -6); y = filt(y, "lowpass", 7500)                # 耳に刺さる所（2〜4kHz）をおさえる
    return y

def kick(m, tail_s=0.42, drive=4.5, punch=1.0, start_mult=7.0, sec=0.75):
    n = int(sec * SR); t = np.arange(n) / SR; f0 = hz(m)
    f = f0 + (f0 * start_mult - f0) * np.exp(-t / 0.028)                    # 高い所から 0.1〜0.15 秒で尾の音程へ
    body = tail_tone(f, n, drive)
    env = np.where(t < tail_s, 1.0 - 0.25 * t / tail_s, (0.75) * np.exp(-(t - tail_s) / 0.06))
    env *= np.minimum(1, t / 0.0008)
    # トク: 短いサインの「とっ」＋かたい雑音のカチ（5〜12ms）
    tok_f = 180 + 900 * np.exp(-t / 0.004)
    tok = np.sin(2 * np.pi * np.cumsum(tok_f) / SR) * np.exp(-t / 0.012) * 0.9 * punch
    clk = filt(rng.normal(0, 1, n), "bandpass", [2000, 7000]) * np.exp(-t / 0.0025) * 0.35 * punch
    y = body * env * 0.85 + tok + clk
    y = np.tanh(1.3 * y) / np.tanh(1.3)                                     # まとめて軽く押さえる
    y = filt(y, "highpass", 28)
    return fade(st(y), 0.0003, 0.04)

def hard_kick(m): return kick(m, tail_s=0.42, drive=5.0, punch=1.0, sec=0.8)
def punch_kick(m): return kick(m, tail_s=0.16, drive=2.6, punch=1.2, start_mult=8.0, sec=0.42)

def tail_bass(m, sec=3.0):
    """キックの尾と同じ音色の、のばせる低音（ループする）"""
    n = int(sec * SR); t = np.arange(n) / SR
    f = hz(m) * 2 ** ((0.6 * np.sin(2 * np.pi * 0.3 * t)) / 1200) * np.ones(n)
    y = tail_tone(f, n, 4.5) * np.minimum(1, t / 0.006) * 0.8
    return st(filt(y, "highpass", 28))

# ---- ノコギリ波 ----------------------------------------------------------------------------------------
def blsaw(freq, n, phase):
    """帯域をしぼったノコギリ波（倍音を足して作る。高い音でもギザギザの折り返しが出ない）"""
    t = np.arange(n) / SR; ph = 2 * np.pi * freq * t + phase; y = np.zeros(n)
    k = 1
    while k * freq < 16000 and k < 60:
        y += np.sin(k * ph) / k * (1 if k * freq < 9000 else max(0, (16000 - k * freq) / 7000)); k += 1
    return y * 0.6

def stack(m, sec, dets, pans, oct_up=0.0, drive=1.6, lp=6500, attack=0.005):
    n = int(sec * SR); t = np.arange(n) / SR; f = hz(m); L = np.zeros(n); R = np.zeros(n)
    for d, p in zip(dets, pans):
        a = blsaw(f * 2 ** (d / 1200), n, rng.uniform(0, 6.28))
        if oct_up: a = a + oct_up * blsaw(2 * f * 2 ** (-d / 1200), n, rng.uniform(0, 6.28))
        L += a * (1 - p); R += a * p
    y = np.stack([L, R], 1) / len(dets) * 2.2
    y = np.tanh(drive * y) / np.tanh(drive)
    y = filt(y, "lowpass", min(lp, max(2500, f * 14))); y = peq(y, 3200, 0.9, -3.5); y = filt(y, "highpass", 90)
    return y * np.minimum(1, t / attack)[:, None]

def hard_lead(m): return stack(m, 4.0, (-28, -18, -9, 0, 9, 18, 28), (0.15, 0.3, 0.42, 0.5, 0.58, 0.7, 0.85), oct_up=0.22, drive=1.9, lp=7000)
def anthem_saw(m): return stack(m, 5.0, (-38, -27, -17, -8, 0, 8, 17, 27, 38), (0.0, 0.1, 0.25, 0.38, 0.5, 0.62, 0.75, 0.9, 1.0), oct_up=0.0, drive=1.2, lp=5200, attack=0.02)

# ---- 効果音 -------------------------------------------------------------------------------------------
def sweep_noise(sec, f_from, f_to, rise=True, q=0.6):
    n = int(sec * SR); t = np.arange(n) / SR; x = rng.normal(0, 1, (n, 2)); y = np.zeros((n, 2)); hop = 512
    for i in range(0, n, hop):
        r = (i / n); c = f_from * (f_to / f_from) ** (r if rise else r)
        seg = x[max(0, i - 2048):i + hop]
        y[i:i + hop] = filt(seg, "bandpass", [c / (1 + q), min(c * (1 + q), 18000)])[-len(y[i:i + hop]):]
    return y

def riser(sec=7.0):
    n = int(sec * SR); t = np.arange(n) / SR
    y = sweep_noise(sec, 300, 9000) * ((t / sec) ** 2.2)[:, None]
    return fade(y / (np.abs(y).max() + 1e-9) * 0.7, 0.05, 0.02)

def downlifter(sec=2.0):
    n = int(sec * SR); t = np.arange(n) / SR
    y = sweep_noise(sec, 9000, 250) * np.exp(-t / 0.6)[:, None]
    return fade(y / (np.abs(y).max() + 1e-9) * 0.7, 0.002, 0.2)

def impact(sec=3.0):
    n = int(sec * SR); t = np.arange(n) / SR
    f = 45 + 160 * np.exp(-t / 0.05)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.7)
    crack = filt(rng.normal(0, 1, (n, 2)), "bandpass", [300, 6000]) * np.exp(-t / 0.08)[:, None] * 0.5
    room = filt(rng.normal(0, 1, (n, 2)), "bandpass", [200, 3000]) * (np.exp(-t / 0.9) * 0.08)[:, None]
    y = st(np.tanh(1.8 * boom)) * 0.9 + crack + room
    return fade(y / (np.abs(y).max() + 1e-9) * 0.8, 0.0005, 0.3)

def reverse_cymbal(sec=2.0):
    n = int(sec * SR); t = np.arange(n) / SR
    c = filt(rng.normal(0, 1, (n, 2)), "highpass", 3500)
    for fr in (3150, 4410, 5690, 7230):
        c += st(np.sin(2 * np.pi * fr * t + rng.uniform(0, 6))) * 0.08
    c = filt(c, "lowpass", 14000) * np.exp(-t / 0.55)[:, None]
    return fade(c[::-1].copy() / (np.abs(c).max() + 1e-9) * 0.6, 0.05, 0.01)

def zip_up(sec=1.0):
    """駆け上がるスイープ: ノコギリ波の音程が 200Hz → 4kHz（参考の録音の「シュイーン」）"""
    n = int(sec * SR); t = np.arange(n) / SR
    f = 200 * (20 ** ((t / sec) ** 1.6)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = sum(np.sin(k * ph) / k * (f * k < 14000) for k in range(1, 12))
    L = y; R = np.roll(y, 40)
    out = np.stack([L, R], 1) * np.minimum(1, t / 0.05)[:, None] * 0.5
    return fade(filt(out, "highpass", 150), 0.01, 0.06)

def tape_stop(sec=0.8):
    """止まる音: 和音のような低い音が、テープが止まるように音程ごと落ちて消える"""
    n = int(sec * SR); t = np.arange(n) / SR; r = 1 - (t / sec) ** 0.7
    y = 0
    for m, a in ((40, 1.0), (52, 0.6), (59, 0.4), (64, 0.3)):
        ph = 2 * np.pi * np.cumsum(hz(m) * r) / SR; y = y + a * (np.sin(ph) + 0.3 * np.sin(2 * ph))
    y = np.tanh(1.5 * y) * np.sqrt(r)
    return fade(st(filt(y, "lowpass", 5000)) * 0.6, 0.002, 0.05)

def stutter(sec=0.5):
    """細かく切れる音: 32 分で切った雑音とサインが、だんだん細かくなる"""
    n = int(sec * SR); t = np.arange(n) / SR
    gate = (np.sin(2 * np.pi * (16 + 60 * t / sec) * t) > 0).astype(float)
    src = filt(rng.normal(0, 1, (n, 2)), "bandpass", [600, 5000]) * 0.4 + st(np.sin(2 * np.pi * 880 * t)) * 0.3
    return fade(src * gate[:, None] * np.linspace(1, 0.5, n)[:, None], 0.001, 0.03)

def sub_drop(sec=2.0):
    n = int(sec * SR); t = np.arange(n) / SR; f = 30 + 80 * np.exp(-t / 0.35)
    y = np.tanh(1.4 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t / 0.8)
    return fade(st(y) * 0.85, 0.001, 0.2)

# ---- 書き出し ------------------------------------------------------------------------------------------
def build_keyed(name, fn, keys, sustain=False, sec=4.0):
    d = os.path.join(WORK, name); os.makedirs(d, exist_ok=True); lines = []
    for k in keys:
        x = fn(k)
        loop = None
        if sustain:
            ls, le, c = SM.find_loop(x, int(1.2 * SR), int(sec * 0.92 * SR), int(0.8 * SR)); x = SM.crossfade_loop(x, ls, le, int(0.08 * SR)); x = x[:le + 2205]; loop = (ls, le)
        x = x / (np.abs(x).max() + 1e-12) * 0.85
        f = f"{name}_{k}.wav"; sf.write(os.path.join(d, f), x.astype(np.float32), SR, subtype="FLOAT")
        s_ = keys[1] - keys[0]; lo = 0 if k == keys[0] else k - s_ // 2; hi = 127 if k == keys[-1] else k + (s_ - s_ // 2) - 1
        lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={lo} hikey={hi}" + (f" loop_mode=loop_continuous loop_start={loop[0]} loop_end={loop[1]}" if loop else ""))
    return d, lines

FX = [("riser", riser, 60), ("downlifter", downlifter, 62), ("impact", impact, 64), ("revcym", reverse_cymbal, 65),
      ("zipup", zip_up, 67), ("tapestop", tape_stop, 69), ("stutter", stutter, 71), ("subdrop", sub_drop, 72)]

def run(cmd):
    o = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True); return (o.stdout.strip().splitlines() or [""])[-1] + " " + o.stderr.strip()[-300:]

if __name__ == "__main__":
    demo = "--demo-only" in sys.argv
    kick_keys = list(range(24, 63, 2)); low_keys = list(range(24, 67, 3)); lead_keys = list(range(36, 100, 3))
    for name, prog, fn, keys, sus, sec, rel in (("hard-kick", 345, hard_kick, kick_keys, False, 0.8, 0.06),
                                                ("punch-kick", 346, punch_kick, kick_keys, False, 0.42, 0.05),
                                                ("tail-bass", 347, tail_bass, low_keys, True, 3.0, 0.12),
                                                ("hard-lead", 348, hard_lead, lead_keys, True, 4.0, 0.35),
                                                ("anthem-saw", 349, anthem_saw, lead_keys, True, 5.0, 0.7)):
        d, lines = build_keyed(name, fn, keys, sus, sec)
        if demo: continue
        sfz = os.path.join(d, name + ".sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
        print(name, run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, f"kfb-{name}", "--program", str(prog), "--seconds", f"{sec + 0.1:.2f}", "--rr", "1", "--q", "7",
                         "--release", str(rel), "--fade", "0.03" if sus else "0.02", "--stereo"] + (["--loop"] if sus else [])))
    d = os.path.join(WORK, "hard-fx"); os.makedirs(d, exist_ok=True); lines = []
    keys = [k for _, _, k in FX]
    for i, (nm, fn, k) in enumerate(FX):
        sf.write(os.path.join(d, nm + ".wav"), fn().astype(np.float32), SR, subtype="FLOAT")
        lo = 0 if i == 0 else k; hi = 127 if i == len(FX) - 1 else keys[i + 1] - 1
        lines.append(f"<region> sample={nm}.wav pitch_keycenter={k} lokey={lo} hikey={hi}")
    if not demo:
        sfz = os.path.join(d, "hard-fx.sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
        print("hard-fx", run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, "kfb-hard-fx", "--program", "350", "--seconds", "7.1", "--rr", "1", "--q", "6",
                              "--release", "0.3", "--fade", "0.02", "--stereo", "--vel-atten", "480"]))
