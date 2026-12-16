# 弾き方にこたえるシンセを、もう10種類（番号 301〜310）。2026-12-16 人間「もう10種類作って」
#   作りは kfbLiveLead（tools/surge/live_lead.py）と同じ考え: 強さで段ごとに音色が変わる（弱・中・強）× 2通りの録音・音がのびる間も動く・
#   胴の響きは音の高さで動かない・ステレオは左右に置く・強さ→大きさの効き方は半分（音色で表情を出す）。ゲームの音に聞こえる矩形波・パルス波は使わない。
#   301 kfbLiveKeys  … エレピのようなキーボード（FM。強く弾くと「バーク」＝歪んだようなうなり、弱いと丸い）。のびずに減っていく
#   302 kfbLivePluck … はじく音（強いほど明るく長い）
#   303 kfbLiveBell  … ガラスのベル（倍音が整数でない。左右でゆっくりうなる）
#   304 kfbLivePad   … あたたかいパッド（ゆっくり立ち上がり、明るさがただよう）。段は2つ
#   305 kfbLiveSuper … 和音用の厚いノコギリ波（7本が同じ強さで広がる）
#   306 kfbLiveStab  … 和音を短く打つ音
#   307 kfbLiveVox   … 声のようなリード（弱＝「お」、中＝「あ」、強＝「あ〜え」。出だしで口が開く）
#   308 kfbLiveSync  … シンクのリード（するどく、出だしで音色がぐっと動く）
#   309 kfbLiveBass  … シンセベース（弱＝丸い、強＝歪んでうなる）
#   310 kfbLiveAir   … 息のような層（音の高さのあるノイズ）。主役やパッドのうしろに重ねる。段は2つ
#   使い方: python3 tools/surge/live_ten.py [名前…]   → assets-src/soundfont/extra/kfb-live-*.sf3
import os, sys, subprocess, shutil
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sample as SM
from live_lead import SR, OS, hz, lp, hp, bp, peak, hshelf, wander, saw, finish

ROOT = SM.ROOT
GDB = [2.0, 1.0, 0.0]                                        # 段ごとの大きさ（弱を少し持ち上げる）
def uni(f, n, rng, voices, drift=2.2, onset=None):
    """ユニゾン: voices=[(セント, 大きさ, 左右)]。1本ずつ別々にゆっくりただよう"""
    N = n * OS; L = np.zeros(N); R = np.zeros(N); on = 0 if onset is None else onset
    for det, g, pan in voices:
        y = saw(f, det + on + wander(rng, N, SR * OS, 0.33, drift), rng) * g
        L += y * np.sqrt((1 - pan) / 2); R += y * np.sqrt((1 + pan) / 2)
    return np.stack([resample_poly(L, 1, OS), resample_poly(R, 1, OS)], 1)[:n]
def morph(vs, b):
    """暗い→明るいの順にならべた音を、b（0〜len-1・時間で変わる）で混ぜる＝時間で動くフィルター"""
    b = np.clip(b, 0, len(vs) - 1)[:, None]; out = np.zeros_like(vs[0])
    for i, v in enumerate(vs): out += v * np.clip(1 - np.abs(b - i), 0, 1)
    return out
def norm(y): return y / (np.abs(y).max() + 1e-9)
def sat(y, d): return np.tanh(y * d) / np.tanh(d)
def chiff(rng, n, f0, tau, q=1.2):
    t = np.arange(n) / SR; c = bp(rng.normal(0, 1, (n, 2)), f0, q) * np.exp(-t / tau)[:, None]; return norm(c)

def keys(m, li, rng, dur=3.6):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); hi = np.clip((m - 48) / 48, 0, 1)
    I0 = [0.5, 1.5, 3.0][li] * rng.uniform(0.92, 1.08); I1 = [0.12, 0.28, 0.5][li]; tau = 2.0 - 1.1 * hi
    ratio = 9 if f * 9 < 15000 else 4 if f * 4 < 15000 else 2; tine = [0.08, 0.16, 0.26][li] * rng.uniform(0.8, 1.2)
    ch = []; ph = 2 * np.pi * f * t                                                                       # 左右は同じ高さ（高さをずらすと、モノラルで聞いたとき音が消えたり戻ったりする）
    for side in (0, 1):
        y = np.sin(ph + (I0 * np.exp(-t / 0.3) + I1) * rng.uniform(0.9, 1.1) * np.sin(ph + rng.uniform(0, 0.5)))   # 強いほど出だしで歪んだようにうなる（バーク）。左右で少しだけ音色がちがう
        y += tine * np.sin(ph * ratio * 1.003 + rng.uniform(0, 6.28)) * np.exp(-t / 0.07)                 # 金属の棒（タイン）の高い音
        ch.append(y)
    y = norm(np.stack(ch, 1)) + [0.05, 0.08, 0.12][li] * norm(lp(rng.normal(0, 1, (n, 2)), 900) * np.exp(-t / 0.006)[:, None])   # たたく音
    y = peak(y, 250, 2.0, 1.0); y = hshelf(y, 7000, -3.0)
    return y * ((1 - np.exp(-t / 0.002)) * np.exp(-t / tau))[:, None]

def pluck(m, li, rng, dur=2.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    y = uni(f, n, rng, [(0, 1, 0), (-6, 0.5, -0.7), (6, 0.5, 0.7)], 1.5); y[:, 0] += 0.5 * np.sin(2 * np.pi * f * t); y[:, 1] += 0.5 * np.sin(2 * np.pi * f * t)
    vs = [lp(lp(y, c, 0.9), c, 0.7) for c in (min(600 + 1.2 * f, 6000), min(1500 + 3 * f, 9000), min(4000 + 7 * f, 13000))]
    y = norm(morph(vs, [0.9, 1.5, 2.0][li] * np.exp(-t / [0.10, 0.16, 0.24][li]))) + [0.06, 0.10, 0.16][li] * chiff(rng, n, 3500, 0.006)
    y = sat(y, 1.2); y = hp(y, 120); y = peak(y, 1200, 2.0, 1.5)
    return y * ((1 - np.exp(-t / 0.0015)) * (0.85 * np.exp(-t / [0.35, 0.5, 0.7][li]) + 0.15 * np.exp(-t / 1.2)))[:, None]

def bell(m, li, rng, dur=3.6):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); hi = np.clip((m - 48) / 48, 0, 1); sc = 1.0 - 0.4 * hi
    amps = [[1, 0.35, 0.10, 0.03], [1, 0.5, 0.22, 0.08], [1, 0.65, 0.38, 0.18]][li]; L = np.zeros(n); R = np.zeros(n)
    for r, a, tau in zip((1, 2.76, 5.40, 8.93), amps, (2.0, 1.3, 0.7, 0.35)):
        if f * r > 16000: continue
        d = rng.uniform(0.0002, 0.0005); e = a * np.exp(-t / (tau * sc)); p1, p2 = rng.uniform(0, 6.28, 2)
        main = np.sin(2 * np.pi * f * r * t + p1)                                                          # 芯は左右同じ。相方（0.4）だけ左右で高さをほんの少しずらす＝ゆっくりうなるが、消えはしない
        L += e * (main + 0.4 * np.sin(2 * np.pi * f * r * (1 + d) * t + p2)); R += e * (main + 0.4 * np.sin(2 * np.pi * f * r * (1 - d) * t + p2))
    y = norm(np.stack([L, R], 1)) + [0.03, 0.06, 0.10][li] * chiff(rng, n, 4200, 0.004, 0.9)
    y = hshelf(y, 9000, -2.0)
    return y * (1 - np.exp(-t / [0.006, 0.003, 0.001][li]))[:, None]

def pad(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    y = uni(f, n, rng, [(-19, 1, -1), (19, 1, 1), (-11, 1, 0.6), (11, 1, -0.6), (-4, 1, -0.3), (4, 1, 0.3)], 3.0)
    y += 0.8 * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28))[:, None]
    vs = [lp(lp(y, c, 0.75), c, 0.6) for c in (min(500 + 1.0 * f, 5000), min(1200 + 2.2 * f, 8000))]
    y = norm(morph(vs, [0.3, 0.75][li] + wander(rng, n, SR, 0.7, 0.18)))
    y = sat(y, 1.1); y = hp(y, 150); y = peak(y, 900, 1.5, 1.2); y = hshelf(y, 7000, -4.0)
    return y * ((1 - np.exp(-t / 0.11)) * (1 + wander(rng, n, SR, 0.7, 0.04)))[:, None]

SUP = [(0, 0.8, 0), (-9, 0.7, -0.5), (9, 0.7, 0.5), (-18, 0.6, 0.8), (18, 0.6, -0.8), (-28, 0.5, -1), (28, 0.5, 1)]
def supersaw(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); sp = [0.8, 1.0, 1.15][li]
    y = uni(f, n, rng, [(d * sp, g, p) for d, g, p in SUP], 2.5)
    vs = [lp(lp(y, c, 0.8), c, 0.6) for c in (min(1200 + 2 * f, 9000), min(2500 + 4 * f, 11000), min(5000 + 8 * f, 13000))]
    y = norm(morph(vs, [0.5, 1.1, 1.6][li] + ([1.0, 1.6, 2.0][li] - [0.5, 1.1, 1.6][li]) * np.exp(-t / 0.3) + wander(rng, n, SR, 0.45, 0.08)))
    y = sat(y, [1.1, 1.4, 1.8][li]); y = hp(y, 180); y = peak(y, 2200, 1.5, 1.5); y = hshelf(y, 9000, -3.0)
    return y * ((1 - np.exp(-t / 0.002)) * (0.9 + 0.1 * np.exp(-t / 0.4)) * (1 + wander(rng, n, SR, 0.5, 0.03)))[:, None]

def stab(m, li, rng, dur=1.3):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    y = uni(f, n, rng, SUP, 2.0)
    vs = [lp(lp(y, c, 0.9), c, 0.7) for c in (min(900 + 1.5 * f, 7000), min(2500 + 4 * f, 11000), min(5000 + 8 * f, 13000))]
    y = norm(morph(vs, 0.3 + [0.8, 1.4, 1.7][li] * np.exp(-t / 0.09))) + [0.04, 0.07, 0.11][li] * chiff(rng, n, 3000, 0.005)
    y = sat(y, [1.2, 1.5, 1.9][li]); y = hp(y, 180); y = hshelf(y, 9000, -2.0)
    return y * ((1 - np.exp(-t / 0.002)) * np.exp(-t / [0.16, 0.22, 0.3][li]))[:, None]

VOW = {"o": (450, 800, 2500), "a": (800, 1200, 2600), "e": (520, 1850, 2600)}
def formant(x, v): return sum(g * bp(x, F, q) for F, g, q in zip(VOW[v], (1.0, 0.6, 0.3), (6, 8, 10))) * 3 + 0.12 * lp(x, 1200)
def vox(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); t2 = np.arange(n * OS) / (SR * OS)
    src = uni(f, n, rng, [(0, 1, 0), (-5, 0.45, -0.6), (5, 0.45, 0.6)], 3.0, onset=-6 * np.exp(-t2 / 0.02)); src = lp(src, 3500) + 0.3 * src   # のどの音（高い倍音を減らす）
    base = 0.6 * lp(lp(src, 1.6 * f), 1.6 * f)                                                            # 音の高さの芯（高い音では口の形の山が基音より下になり、芯が消えるので足す）
    fo, fa, fe = formant(src, "o") + base, formant(src, "a") + base, formant(src, "e") + base
    tgt = [0.7 * fo + 0.3 * fa, fa, 0.6 * fa + 0.4 * fe][li]; w = np.exp(-t / 0.06)[:, None]
    y = fo * w + tgt * (1 - w)                                                                             # 出だしは「お」から口が開く
    if li < 2: c = [2200, 4500][li]; y = lp(y, c)                                                          # 弱い段ほど、口をすぼめたように高い所を落とす
    y = norm(y) + ([0.015, 0.03, 0.045][li] * (1 + wander(rng, n, SR, 0.4, 0.3)))[:, None] * norm(bp(rng.normal(0, 1, (n, 2)), 2500, 2)) + [0.03, 0.06, 0.10][li] * chiff(rng, n, 2800, 0.012)
    y = sat(y, [1.2, 1.6, 2.2][li]); y = hp(y, 150); y = hshelf(y, 8000, -3.0)
    return y * ((1 - np.exp(-t / ([0.03, 0.018, 0.01][li] / 2.5))) * (0.88 + 0.12 * np.exp(-t / 0.5)) * (1 + wander(rng, n, SR, 0.5, 0.03)))[:, None]

def sync(m, li, rng, dur=5.0):
    n = int(dur * SR); O = 4; N = n * O; t4 = np.arange(N) / (SR * O); t = np.arange(n) / SR; f = hz(m); ch = []
    r = [1.35, 1.7, 2.1][li] + ([1.8, 2.6, 3.4][li] - [1.35, 1.7, 2.1][li]) * np.exp(-t4 / 0.12) + wander(rng, N, SR * O, 0.5, 0.04)      # 出だしで音色がぐっと動く
    for det in (-5, 5):
        ph = (rng.uniform() + np.cumsum(f * 2 ** ((det + wander(rng, N, SR * O, 0.33, 2.0)) / 1200) / (SR * O))) % 1.0
        y = (2 * ((ph * r) % 1.0) - 1) * (1 - ph ** 6) + 0.35 * np.sin(2 * np.pi * ph)                    # 主の波がひと回りするたびに、速い波を頭から始め直す（シンク）
        ch.append(resample_poly(y, 1, O)[:n])
    y = np.stack(ch, 1); y = 0.75 * y + 0.25 * y[:, ::-1]
    c = [5000, 7500, 10000][li]; y = norm(lp(lp(y, c, 0.8), c, 0.6))
    y = sat(y, [1.2, 1.6, 2.0][li]); y = hp(y, 150); y = peak(y, 1500, 2.0, 1.5); y = hshelf(y, 9000, -3.0)
    return y * ((1 - np.exp(-t / ([0.012, 0.006, 0.003][li] / 2.5))) * (0.88 + 0.12 * np.exp(-t / 0.5)) * (1 + wander(rng, n, SR, 0.5, 0.03)))[:, None]

def bass(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    y = uni(f, n, rng, [(0, 1, 0), (-4, 0.4, -0.15), (4, 0.4, 0.15)], 1.2)
    vs = [lp(lp(y, c, 0.9), c, 0.7) for c in (min(200 + 2.5 * f, 2500), min(400 + 5 * f, 4500), min(800 + 10 * f, 7000))]
    b = [0.2, 0.8, 1.3][li] + ([0.8, 1.5, 2.0][li] - [0.2, 0.8, 1.3][li]) * np.exp(-t / [0.12, 0.15, 0.2][li]) + wander(rng, n, SR, 0.5, 0.05)
    y = norm(morph(vs, b)) + ([0.9, 0.7, 0.6][li] * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)))[:, None]
    y = sat(y, [1.2, 1.8, 3.0][li]); y = lp(y, 6000); y = hp(y, 30); y = peak(y, 90, 1.5, 1.0)             # 強い段は歪んでうなる
    return y * ((1 - np.exp(-t / ([0.008, 0.005, 0.003][li] / 2.5))) * (0.8 + 0.2 * np.exp(-t / 0.35)))[:, None]

def air(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); nz = rng.normal(0, 1, (n, 2)); y = np.zeros((n, 2))
    for h, g, q in zip((1, 2, 3, 4, 5), (1, 0.5, 0.3, 0.2, 0.15), (50, 45, 40, 35, 30)):
        if h > [3, 5][li] or f * h > 15000: break
        y += g * norm(bp(nz, f * h, q))                                                                    # 音の高さに共鳴させたノイズ＝息
    y = norm(y) + ([0.35, 0.15][li] * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)))[:, None]
    y = hp(y, 200); y = hshelf(y, 9000, -2.0)
    return y * ((1 - np.exp(-t / 0.06)) * (1 + wander(rng, n, SR, 0.6, 0.06)))[:, None]

V3 = [(0, 38), (39, 62), (63, 127)]; V2 = [(0, 50), (51, 127)]
K_LEAD = list(range(52, 98, 3)); K_KEYS = list(range(48, 97, 4)); K_CHORD = list(range(40, 89, 4)); K_BASS = list(range(28, 65, 3))
#        名前      番号 関数      鍵       段  のびる 離したあと 長さ
SPEC = {"keys":  (301, keys,     K_KEYS,  V3, False, 0.35, 3.6), "pluck": (302, pluck, K_KEYS, V3, False, 0.3, 2.0), "bell": (303, bell, K_KEYS, V3, False, 0.8, 3.6),
        "pad":   (304, pad,      K_CHORD, V2, True,  0.9, 5.0),  "super": (305, supersaw, K_CHORD, V3, True, 0.35, 5.0), "stab": (306, stab, K_CHORD, V3, False, 0.2, 1.3),
        "vox":   (307, vox,      K_LEAD,  V3, True,  0.3, 5.0),  "sync":  (308, sync,  K_LEAD, V3, True, 0.3, 5.0),
        "bass":  (309, bass,     K_BASS,  V3, True,  0.15, 5.0), "air":   (310, air,   K_CHORD, V2, True, 0.7, 5.0)}

RMS = {"super": 0.11, "vox": 0.115, "sync": 0.12}                # のびる音の大きさ（ふつうは 0.16）。山が 1 を超えて割れる音は下げる
PREFIX = "kfb-live-"                                             # 書き出すファイル名の頭（kawaii_ten.py は "kfb-kawaii-" に変えて同じ build を使う）
BODY = {}   # 名前 → (中身の大きさ, 測る区間のはじめ秒, おわり秒)。のびない音で、段ごとの大きさを中身でそろえたいときに入れる
def build(name):
    program, fn, keys_, vels, loop, release, secs = SPEC[name]; work = f"/tmp/kfbm/{PREFIX}{name}"; os.makedirs(work, exist_ok=True); lines = []; pk = 0
    for k in keys_:
        lo = 0 if k == keys_[0] else k - (keys_[1] - keys_[0]) // 2; hi = 127 if k == keys_[-1] else k + (keys_[1] - keys_[0] - 1) // 2
        for li, (lv, hv) in enumerate(vels):
            gdb = GDB[li] if len(vels) == 3 else [1.5, 0.0][li]
            for take in (0, 1):
                x = fn(k, li, np.random.default_rng(program * 1000 + k * 13 + li * 101 + take * 7))
                if loop: x, ls, le = finish(x, gdb, RMS.get(name, 0.16)); tail = f" loop_mode=loop_continuous loop_start={ls} loop_end={le}"
                elif name in BODY:                                                                                             # 鳴りはじめの中身の大きさでそろえる（出だしの「かちっ」が大きい段ほど中身が小さくなるのを防ぐ）
                    r_, t0_, t1_ = BODY[name]; x = x * (r_ / (np.sqrt((x[int(t0_ * SR):int(t1_ * SR)] ** 2).mean()) + 1e-9)) * 10 ** (gdb / 20); tail = ""
                else: x = norm(x) * 0.7 * 10 ** (gdb / 20); tail = ""
                pk = max(pk, np.abs(x).max()); f = f"{name}_{k}_{li}_{take}.wav"; sf.write(os.path.join(work, f), x.astype(np.float32), SR, subtype="FLOAT")
                lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={lo} hikey={hi} lovel={lv} hivel={hv}{tail}")
    sfz = os.path.join(work, f"{name}.sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, f"{PREFIX}{name}", "--program", str(program), "--seconds", str(secs), "--rr", "2", "--q", "5",
                        "--release", str(release), "--fade", "0.05" if loop else "0.3", "--stereo", "--vel-atten", "480"] + (["--loop"] if loop else []), cwd=ROOT, capture_output=True, text=True)
    print(name, f"山 {pk:.2f}", (o.stdout.strip().splitlines() or [""])[-1].split("assets-src/")[-1], o.stderr.strip()[-300:], flush=True)
    shutil.rmtree(work, ignore_errors=True)

if __name__ == "__main__":
    for nm in (sys.argv[1:] or list(SPEC)): build(nm)
