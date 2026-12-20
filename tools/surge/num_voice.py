#!/usr/bin/env python3
# 数字だけで人間っぽい声を作る（2026-12-20。人間「数字の羅列で人間っぽい声を作って。」）。録音・歌声の音源（テトなど）は使わない。
#   声の作り（ソース・フィルター）:
#     1. 声帯: 1回の開け閉じの形を数式で書いたパルス（LF モデル。開いている割合 0.6・閉じる速さ 0.75）を、声の高さの回数だけ並べる。
#        人間らしさ: 1回ごとの高さのずれ（ジッター 0.6%）・大きさのずれ（シマー 4%）・ゆっくりした高さのゆれ（3Hz 前後・±6セント）・
#        のばしたら 0.35 秒あとから入るビブラート（5.6Hz・±28セント）・出だしのしゃくり（−80セントから 0.08 秒で戻る）。
#     2. 息: 声帯が開いている間だけ鳴る、帯域をしぼった雑音（息まじり）。
#     3. 口の中の響き: 5つの山（フォルマント F1〜F5 と、その幅）を直列につないだフィルター。母音ごとの数値（女性の声）:
#          あ 850/1350/2900/3800/4700  い 310/2650/3250/3900/4800  う 360/1450/2650/3700/4700  え 520/2150/2900/3800/4800  お 520/900/2800/3700/4700
#        山はゆっくりゆれる（±1.5%）。口から出る形（唇の放射）で高い所を持ち上げる。
#   作るもの:
#     355 kfbNumVoiceA  「あー」の声（のばせる。ビブラート入り）
#     356 kfbNumVoiceU  「うー」の声（やわらかいコーラス向け）
#     デモ（--demo 出力.wav）: 数字の列（高さ・長さ・母音）を歌う
# 使い方: python3 tools/surge/num_voice.py [--demo 出力.wav] [--speak 出力.wav（「ありがとうございました」）] [--no-sf3]
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
from scipy.signal import lfilter, butter, sosfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sample as SM
SR = 44100; ROOT = SM.ROOT; rng = np.random.default_rng(20261220)
VOW = {"a": ((850, 1350, 2900, 3800, 4700), (90, 110, 160, 220, 260)),
       "i": ((310, 2650, 3250, 3900, 4800), (60, 140, 200, 240, 280)),
       "u": ((360, 1450, 2650, 3700, 4700), (70, 120, 170, 230, 270)),
       "e": ((520, 2150, 2900, 3800, 4800), (75, 130, 180, 230, 270)),
       "o": ((520, 900, 2800, 3700, 4700), (80, 100, 170, 230, 260))}
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)

def smooth_noise(n, rate, depth):
    k = max(1, int(SR / rate)); pts = rng.normal(0, 1, n // k + 3) * depth; i = np.arange(n); j, f = np.divmod(i, k)
    w = 0.5 - 0.5 * np.cos(np.pi * f / k); return pts[j] * (1 - w) + pts[j + 1] * w

def f0_curve(f0s, n, vib=True, scoop=True):
    """数字の列（サンプルごとの基本の高さ）に、人間のゆれを足す"""
    t = np.arange(n) / SR; c = smooth_noise(n, 3.0, 6.0)                          # ゆっくりしたゆれ（セント）
    if scoop: c += -80 * np.exp(-t / 0.035) * (t < 0.3)
    if vib:
        amt = np.clip((t - 0.35) / 0.4, 0, 1) * 28 * (1 + 0.15 * smooth_noise(n, 1.0, 1.0)); rate = 5.6 + 0.3 * smooth_noise(n, 0.7, 1.0)
        c += amt * np.sin(2 * np.pi * np.cumsum(rate) / SR)
    return f0s * 2 ** (c / 1200)

def glottal(f0, oq=0.6, sq=0.75):
    """LF に近い声帯のパルス（1回ずつ、ジッター・シマーつき）。返すのは「声帯を通る空気の速さの変化」（微分した形）"""
    n = len(f0); out = np.zeros(n); open_mask = np.zeros(n); i = 0
    while i < n:
        T = SR / (f0[i] * (1 + rng.normal(0, 0.006))); L = int(T)
        if L < 8: L = 8
        amp = 1 + rng.normal(0, 0.04); tp = oq * sq; te = oq                     # 開くピーク・閉じる瞬間（周期の割合）
        x = np.arange(L) / L; g = np.zeros(L)
        o = x < tp; g[o] = 0.5 - 0.5 * np.cos(np.pi * x[o] / tp)                 # 開いていく
        c = (x >= tp) & (x < te); g[c] = np.cos(0.5 * np.pi * (x[c] - tp) / (te - tp))   # 速く閉じる
        dg = np.diff(np.concatenate([[0], g])) * amp
        e = min(n, i + L); out[i:e] = dg[:e - i]; open_mask[i:e] = (x < te)[:e - i]; i += L
    return out, open_mask

def resonate(x, F, B):
    y = x
    for f, b in zip(F, B):
        r = np.exp(-np.pi * b / SR); th = 2 * np.pi * f / SR
        a = [1, -2 * r * np.cos(th), r * r]; y = lfilter([1 - r], a, y)
    return y

def voice(f0s, vowels, breath=0.06, vib=True, scoop=True):
    """f0s: サンプルごとの高さ（Hz）、vowels: サンプルごとの母音の数値（5つの山の高さと幅を、なめらかにつないだ列）"""
    n = len(f0s); f0 = f0_curve(f0s, n, vib, scoop)
    src, om = glottal(f0)
    br = sosfilt(butter(2, [800, 6000], "bandpass", fs=SR, output="sos"), rng.normal(0, 1, n)) * (0.3 + 0.7 * om) * breath
    x = src * 60 + br
    out = np.zeros(n); blk = 64; zi = [np.zeros(2) for _ in range(5)]          # 64 サンプルごとに山の数値を変える（母音のうつりでプチッとならない）
    Fw = 1 + 0.015 * smooth_noise(n, 2.0, 1.0)
    for s in range(0, n, blk):
        e = min(n, s + blk); F, B = vowels(s); seg = x[s:e]
        for k in range(5):
            f = F[k] * Fw[s]; b = B[k]; r = np.exp(-np.pi * b / SR); th = 2 * np.pi * f / SR
            seg, zi[k] = lfilter([1 - r], [1, -2 * r * np.cos(th), r * r], seg, zi=zi[k])
        out[s:e] = seg
    out = np.diff(np.concatenate([[0], out]))                                     # 唇の放射（高い所を持ち上げる）
    out = sosfilt(butter(2, 70, "highpass", fs=SR, output="sos"), out)
    return out / (np.abs(out).max() + 1e-12)

def vowel_fn(seq):
    """seq: [(サンプル位置, 母音)] → 位置ごとの山の数値（60ms でなめらかにうつる）"""
    def f(s):
        cur = seq[0][1]; prev = None; start = 0
        for p, v in seq:
            if p <= s: prev, cur, start = cur, v, p
        F1, B1 = VOW[cur]
        if prev and prev != cur and s - start < int(0.06 * SR):
            w = (s - start) / (0.06 * SR); F0_, B0_ = VOW[prev]
            return [a * (1 - w) + b * w for a, b in zip(F0_, F1)], [a * (1 - w) + b * w for a, b in zip(B0_, B1)]
        return F1, B1
    return f

def sustained(m, v, sec=4.0):
    n = int(sec * SR); y = voice(np.full(n, hz(m)), vowel_fn([(0, v)]), breath=0.07)
    t = np.arange(n) / SR; y = y * np.minimum(1, t / 0.05)
    L = y; R = np.roll(y, int(0.0004 * SR)) * 0.97                                  # ほんの少しだけ広げる
    return np.stack([L, R], 1)

def demo(path):
    """数字の列を歌う: (音の高さ MIDI, 長さ 秒, 母音)"""
    song = [(64, 0.5, "a"), (67, 0.5, "i"), (69, 0.75, "u"), (71, 0.25, "e"), (72, 1.2, "o"), (0, 0.3, "-"),
            (72, 0.4, "a"), (71, 0.4, "a"), (69, 0.4, "o"), (67, 0.4, "i"), (69, 1.6, "a"), (0, 0.4, "-"),
            (76, 0.35, "e"), (74, 0.35, "o"), (72, 0.35, "a"), (74, 0.35, "u"), (76, 2.0, "a")]
    out = []
    for m, d, v in song:
        n = int(d * SR)
        if m == 0: out.append(np.zeros(n)); continue
        y = voice(np.full(n, hz(m)), vowel_fn([(0, v)]), breath=0.07, vib=d > 0.6)
        t = np.arange(n) / SR; y *= np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.06)
        out.append(y)
    # 母音つなぎの例: 1音で あ→い→う→え→お
    n = int(3.0 * SR); seq = [(int(i * 0.6 * SR), v) for i, v in enumerate("aiueo")]
    y = voice(np.full(n, hz(67)), vowel_fn(seq), breath=0.07); t = np.arange(n) / SR; y *= np.minimum(1, t / 0.05) * np.minimum(1, (3.0 - t) / 0.2)
    out += [np.zeros(int(0.5 * SR)), y]
    # 3人で「あー」（和音）
    n = int(3.5 * SR); ch = sum(voice(np.full(n, hz(m)), vowel_fn([(0, "a")]), breath=0.08) for m in (64, 67, 71))
    t = np.arange(n) / SR; ch *= np.minimum(1, t / 0.2) * np.minimum(1, (3.5 - t) / 0.5)
    out += [np.zeros(int(0.5 * SR)), ch / np.abs(ch).max()]
    y = np.concatenate(out); y = y / np.abs(y).max() * 0.8
    # 小さな部屋の響き（数式の残響: 雑音が減っていく形をたたみこむ）
    ir_n = int(0.6 * SR); tt = np.arange(ir_n) / SR; ir = rng.normal(0, 1, ir_n) * np.exp(-tt / 0.18); ir[0] = 1 / 0.12
    from scipy.signal import fftconvolve
    wet = fftconvolve(y, ir * 0.12)[:len(y)]; y = y * 0.85 + wet * 0.15
    sf.write(path, np.stack([y, np.roll(y, 20)], 1) / np.abs(y).max() * 0.85, SR)

# ---- しゃべる（2026-12-20 人間「ありがとうございましたと作ったので喋ってみて。」）--------------------------------
#   子音も数字で作る: ら行＝舌で一瞬はじく（20ms ほど声が弱まり、山が少し動く）・が行＝口を閉じて声だけ低く鳴る（ボイスバー）→ 短い破裂（1.5〜3kHz）
#   た行＝無音のあと破裂（3〜6kHz）と息・ざ行＝高い雑音（4〜8kHz）と弱い声・ま行＝鼻に抜ける声（山を下げて幅を広げる）・しゃ行＝2.5〜6kHz の息だけ
#   「ました」の「し」は日本語では声を出さない（息だけ）。高さは 220Hz あたりから、「りが」で少し上がって、文の終わりに向かって下がる
PH = {"r": ((350, 1700, 2500, 3600, 4600), (90, 140, 200, 250, 280)), "m": ((280, 1150, 2400, 3600, 4600), (120, 300, 300, 300, 300)),
      "g": ((300, 1900, 2200, 3600, 4600), (90, 140, 200, 250, 280))}
def speak(phones, f0_points, path=None):
    """phones: [(音, 長さms)]。音は a i u e o / r g t z m sh / sil。f0_points: [(時刻秒, Hz)] を直線でつなぐ"""
    n = int(sum(d for _, d in phones) / 1000 * SR) + int(0.3 * SR); av = np.zeros(n); Fs = np.zeros((n, 5)); Bs = np.zeros((n, 5)); noise = np.zeros(n)
    pos = 0; last_v = "a"; nxt = lambda i: next((p for p, _ in phones[i + 1:] if p in VOW), "a")
    for i, (p, d) in enumerate(phones):
        L = int(d / 1000 * SR); seg = slice(pos, pos + L); tt = np.arange(L) / SR
        if p in VOW: F, B = VOW[p]; av[seg] = 1.0; last_v = p
        elif p in ("r",): F, B = PH["r"]; av[seg] = 0.7
        elif p == "m": F, B = PH["m"]; av[seg] = 0.55
        elif p == "g":
            F, B = PH["g"]; c = int(L * 0.6); av[pos:pos + c] = 0.3                       # 閉じて声だけ低く
            noise[pos + c:pos + L] += sosfilt(butter(2, [1500, 3200], "bandpass", fs=SR, output="sos"), rng.normal(0, 1, L - c)) * np.exp(-np.arange(L - c) / (0.004 * SR)) * 0.5
        elif p == "t":
            F, B = VOW[nxt(i)]; c = int(L * 0.45)
            k = L - c; noise[pos + c:pos + L] += sosfilt(butter(2, [3000, 6500], "bandpass", fs=SR, output="sos"), rng.normal(0, 1, k)) * (np.exp(-np.arange(k) / (0.003 * SR)) * 0.5 + 0.08)
        elif p == "z":
            F, B = VOW[nxt(i)]; av[seg] = 0.25
            noise[seg] += sosfilt(butter(2, [4000, 8500], "bandpass", fs=SR, output="sos"), rng.normal(0, 1, L)) * np.minimum(1, tt / 0.01) * 0.14
        elif p == "sh":
            F, B = VOW["i"]
            noise[seg] += sosfilt(butter(2, [2500, 6500], "bandpass", fs=SR, output="sos"), rng.normal(0, 1, L)) * np.minimum(1, tt / 0.02) * np.minimum(1, (d / 1000 - tt) / 0.02) * 0.2
        else: F, B = VOW[last_v]
        Fs[seg] = F; Bs[seg] = B; pos += L
    Fs[pos:] = Fs[pos - 1]; Bs[pos:] = Bs[pos - 1]
    from scipy.ndimage import uniform_filter1d as _uf
    ne = np.maximum(_uf(np.abs(noise), int(0.015 * SR)), 0); noise = noise * np.sqrt(np.clip(ne / (np.maximum(_uf(ne, int(0.03 * SR)), 0) + 1e-9), 0, 1))   # 雑音の出入りをなめらかに
    # なめらかに: 声の大きさは 12ms、山の動きは 35ms でならす
    from scipy.ndimage import uniform_filter1d
    # 2026-12-20 人間「もっと滑らかに喋って」→ 声の大きさ 12→22ms・山の動き 35→75ms でならし（となりの音へ早めにうつる＝つながる）、
    #   閉じる時間を短く（が 80→60%・た 65→45%）、ら・ま・がの声を強く、高さの線をなめらかに（0.15 秒でならす）、雑音の出入りもなめらかに
    av = uniform_filter1d(uniform_filter1d(av, int(0.022 * SR)), int(0.022 * SR)); Fs = uniform_filter1d(uniform_filter1d(Fs, int(0.075 * SR), axis=0), int(0.04 * SR), axis=0)
    Bs = uniform_filter1d(Bs, int(0.075 * SR), axis=0)
    tp, hzp = zip(*f0_points); f0s = uniform_filter1d(np.interp(np.arange(n) / SR, tp, hzp), int(0.15 * SR))
    y = voice(f0s, lambda s_: (Fs[s_], Bs[s_]), breath=0.09, vib=False, scoop=False) * av
    y = y / (np.abs(y).max() + 1e-12) + noise * 0.9
    y = y / (np.abs(y).max() + 1e-12) * 0.85
    if path: sf.write(path, np.stack([y, y], 1), SR)
    return y

ARIGATOU = [("sil", 120), ("a", 135), ("r", 30), ("i", 95), ("g", 45), ("a", 115), ("t", 60), ("o", 175), ("g", 45), ("o", 100), ("z", 65), ("a", 110),
            ("i", 115), ("m", 65), ("a", 110), ("sh", 105), ("t", 55), ("a", 230), ("sil", 250)]
ARIGATOU_F0 = [(0, 215), (0.12, 215), (0.27, 250), (0.38, 262), (0.5, 250), (0.75, 232), (1.0, 222), (1.3, 212), (1.5, 200), (1.75, 182), (1.95, 160), (2.2, 150)]

def build_sf3():
    work = "/tmp/kfbm/numvoice"; os.makedirs(work, exist_ok=True)
    for name, prog, v in (("num-voice-a", 355, "a"), ("num-voice-u", 356, "u")):
        d = os.path.join(work, name); os.makedirs(d, exist_ok=True); lines = []; keys = list(range(52, 86, 3))
        for k in keys:
            x = sustained(k, v)
            ls, le, c = SM.find_loop(x, int(1.5 * SR), int(3.7 * SR), int(1.0 * SR)); x = SM.crossfade_loop(x, ls, le, int(0.1 * SR)); x = x[:le + 2205]
            x = x / (np.abs(x).max() + 1e-12) * 0.8; f = f"{name}_{k}.wav"; sf.write(os.path.join(d, f), x.astype(np.float32), SR, subtype="FLOAT")
            lo = 0 if k == keys[0] else k - 1; hi = 127 if k == keys[-1] else k + 1
            lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={lo} hikey={hi} loop_mode=loop_continuous loop_start={ls} loop_end={le}")
        sfz = os.path.join(d, name + ".sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
        o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, f"kfb-{name}", "--program", str(prog), "--seconds", "4.0", "--rr", "1", "--q", "6",
                            "--release", "0.35", "--fade", "0.03", "--stereo", "--loop"], cwd=ROOT, capture_output=True, text=True)
        print(name, (o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-200:])
    shutil.rmtree(work, ignore_errors=True)

if __name__ == "__main__":
    if "--speak" in sys.argv: speak(ARIGATOU, ARIGATOU_F0, sys.argv[sys.argv.index("--speak") + 1])
    if "--demo" in sys.argv: demo(sys.argv[sys.argv.index("--demo") + 1])
    if "--no-sf3" not in sys.argv: build_sf3()
