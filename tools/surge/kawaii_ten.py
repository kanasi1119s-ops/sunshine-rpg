# Kawaii future bass の音を、弾き方にこたえる作りで10種類（番号 311〜320）。2026-12-16 人間「kawaiiフューチャーベース系も10種類作りましょう」
#   作りは live_lead.py / live_ten.py と同じ（強さで段ごとに音色が変わる × 2通りの録音・のびる間も動く・ステレオは左右に置く・強さ→大きさは半分）。
#   調べたこと: Kawaii future bass の材料は、厚いが尖らないスーパーソーの和音（音程が「しゃくって」入り、ふくらむ）・ベルやオルゴール・はじく音・
#   声の切れはし（ボーカルチョップ）・きらきら・はずむサブベース。矩形波のチップ音はゲームの音に聞こえるので使わない。
#   311 kfbKawaiiChord    … きらきらした広い和音（1オクターブ上も重ねる。強いほど明るく、下から少ししゃくって入る）
#   312 kfbKawaiiSwell    … ふくらむ和音（弾いたあとに音量とフィルターが開いてくる。のばす和音に）
#   313 kfbKawaiiPluck    … きらっとはじく音（上のオクターブがきらめく。短い）
#   314 kfbKawaiiMusicBox … オルゴール（金属の歯の倍音。強いほどきらっと）
#   315 kfbKawaiiChop     … 声の切れはし（「や」。口が「い→あ」と動いて短く消える）
#   316 kfbKawaiiLead     … まるくて明るい主役（正弦波の芯＋ノコギリ波。上からほんの少し落ちて入る）
#   317 kfbKawaiiSparkle  … きらきら（1音ごとに高い粒がいくつか散る。弾くたびに散り方がちがう）
#   318 kfbKawaiiSub      … サブベース（正弦波。強いほど倍音が増えて、小さいスピーカーでも聞こえる）
#   319 kfbKawaiiPad      … 透明なパッド（正弦波の倍音がそれぞれゆっくり出入りする＋空気）
#   320 kfbKawaiiGrowl    … うなるベース（口の形が「お→あ→え」と動く。強いほど大きく動いて歪む）
#   使い方: python3 tools/surge/kawaii_ten.py [名前…]   → assets-src/soundfont/extra/kfb-kawaii-*.sf3
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import live_ten as T
from live_ten import SR, OS, hz, lp, hp, bp, peak, hshelf, wander, uni, morph, norm, sat, chiff, SUP, K_LEAD, K_KEYS, K_CHORD, K_BASS, V3, V2

T.VOW["i"] = (300, 2300, 3000)
def sine2(f, t, rng): return np.stack([np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)), np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28))], 1)
def scoop(n, cents, tau): return cents * np.exp(-np.arange(n * OS) / (SR * OS) / tau)

def chord(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); sp = [0.8, 1.0, 1.12][li]; on = scoop(n, [0, -15, -35][li], 0.045)      # 強いほど、下からしゃくって入る
    y = uni(f, n, rng, [(d * sp, g, p) for d, g, p in SUP], 2.5, on) + 0.35 * uni(f * 2, n, rng, [(-8, 1, -0.8), (8, 1, 0.8), (0, 0.6, 0)], 2.5, on)
    vs = [lp(lp(y, c, 0.8), c, 0.6) for c in (min(1500 + 2.5 * f, 9000), min(3500 + 5 * f, 11500), min(7000 + 9 * f, 14000))]
    y = norm(morph(vs, [0.7, 1.3, 1.75][li] + ([1.2, 1.8, 2.0][li] - [0.7, 1.3, 1.75][li]) * np.exp(-t / 0.25) + wander(rng, n, SR, 0.45, 0.08)))
    y = sat(y, [1.1, 1.35, 1.7][li]); y = hp(y, 200); y = peak(y, 3000, 1.5, 1.2); y = hshelf(y, 9500, -2.0)                   # 厚いが尖らない
    return y * ((1 - np.exp(-t / 0.002)) * (0.9 + 0.1 * np.exp(-t / 0.4)) * (1 + wander(rng, n, SR, 0.5, 0.03)))[:, None]

def swell(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); ts = [0.22, 0.16, 0.11][li]
    y = uni(f, n, rng, SUP, 2.5) + 0.25 * uni(f * 2, n, rng, [(-8, 1, -0.8), (8, 1, 0.8)], 2.5)
    vs = [lp(lp(y, c, 0.8), c, 0.6) for c in (min(700 + 1.5 * f, 6000), min(2500 + 4 * f, 10000), min(6000 + 8 * f, 13500))]
    y = norm(morph(vs, [0.9, 1.4, 1.8][li] - [0.8, 1.2, 1.5][li] * np.exp(-t / (ts * 1.3)) + wander(rng, n, SR, 0.45, 0.08)))     # 暗い所から開いてくる
    y = sat(y, 1.3); y = hp(y, 200); y = hshelf(y, 9500, -2.5)
    return y * ((1 - np.exp(-t / 0.004)) * (1 - [0.55, 0.7, 0.85][li] * np.exp(-t / ts)) * (1 + wander(rng, n, SR, 0.5, 0.03)))[:, None]   # 小さく始まって、ふくらむ

def pluck(m, li, rng, dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    y = uni(f, n, rng, [(0, 1, 0), (-7, 0.55, -0.8), (7, 0.55, 0.8)], 1.5) + 0.5 * sine2(f, t, rng)
    vs = [lp(lp(y, c, 0.9), c, 0.7) for c in (min(800 + 1.5 * f, 7000), min(2500 + 4 * f, 11000), min(6000 + 9 * f, 14000))]
    y = norm(morph(vs, [1.0, 1.6, 2.0][li] * np.exp(-t / [0.07, 0.10, 0.15][li])))
    if f * 2 < 14000: y += ([0.18, 0.28, 0.4][li] * np.exp(-t / 0.16))[:, None] * sine2(f * 2, t, rng)                           # 上のオクターブのきらめき
    if f * 4 < 14000: y += ([0.0, 0.08, 0.16][li] * np.exp(-t / 0.09))[:, None] * sine2(f * 4, t, rng)
    y = y + [0.05, 0.08, 0.12][li] * chiff(rng, n, 4500, 0.004); y = hp(y, 150); y = hshelf(y, 10000, -1.5)
    return y * ((1 - np.exp(-t / 0.0012)) * (0.88 * np.exp(-t / [0.22, 0.3, 0.42][li]) + 0.12 * np.exp(-t / 0.9)))[:, None]

def musicbox(m, li, rng, dur=3.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); sc = 1.0 - 0.45 * np.clip((m - 48) / 48, 0, 1); L = np.zeros(n); R = np.zeros(n)
    amps = [[1, 0.10, 0.12, 0.02], [1, 0.16, 0.22, 0.05], [1, 0.22, 0.35, 0.10]][li]
    for r, a, tau in zip((1, 2.0, 6.27, 17.55), amps, (1.6, 0.8, 0.35, 0.12)):                                                  # 片持ちの金属の歯の倍音（1・6.27・17.55 倍）＋甘さの2倍
        if f * r > 16000: continue
        d = rng.uniform(0.0002, 0.0004); e = a * np.exp(-t / (tau * sc)); p1, p2 = rng.uniform(0, 6.28, 2); main = np.sin(2 * np.pi * f * r * t + p1)
        L += e * (main + 0.3 * np.sin(2 * np.pi * f * r * (1 + d) * t + p2)); R += e * (main + 0.3 * np.sin(2 * np.pi * f * r * (1 - d) * t + p2))
    y = norm(np.stack([L, R], 1)) + [0.03, 0.05, 0.09][li] * chiff(rng, n, 5000, 0.003, 0.9)                                     # はじく瞬間の小さな音
    y = hp(y, 200); y = hshelf(y, 10000, -1.5)
    return y * (1 - np.exp(-t / 0.001))[:, None]

def chop(m, li, rng, dur=1.3):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    src = uni(f, n, rng, [(0, 1, 0), (-4, 0.45, -0.6), (4, 0.45, 0.6)], 2.5, scoop(n, [-12, -20, -28][li], 0.03)); src = lp(src, 3800) + 0.3 * src
    base = 0.6 * lp(lp(src, 1.6 * f), 1.6 * f)
    fi, fa, fe = T.formant(src, "i") + base, T.formant(src, "a") + base, T.formant(src, "e") + base
    tgt = [fa, fa, 0.6 * fa + 0.4 * fe][li]; w = np.exp(-t / [0.07, 0.05, 0.04][li])[:, None]
    y = fi * w + tgt * (1 - w)                                                                                                  # 口が「い」から「あ」へ動く＝「や」
    if li == 0: y = lp(y, 2600)
    y = norm(y) + [0.02, 0.04, 0.06][li] * chiff(rng, n, 3000, 0.01)
    y = sat(y, [1.2, 1.6, 2.1][li]); y = hp(y, 180); y = hshelf(y, 8500, -2.5)
    return y * ((1 - np.exp(-t / 0.004)) * np.exp(-t / [0.25, 0.32, 0.4][li]))[:, None]

def lead(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); on = scoop(n, [0, 12, 20][li], 0.025)                                   # 上からほんの少し落ちて入る（かわいい入り方）
    saws = uni(f, n, rng, [(0, 1, 0), (-4, 0.4, -0.7), (4, 0.4, 0.7)], 2.0, on)
    vs = [lp(lp(saws, c, 0.8), c, 0.6) for c in (min(800 + 2 * f, 7000), min(1800 + 4 * f, 10000), min(4000 + 7 * f, 12500))]
    b = [0.25, 0.85, 1.35][li] + ([0.9, 1.6, 2.0][li] - [0.25, 0.85, 1.35][li]) * np.exp(-t / [0.2, 0.25, 0.35][li]) + wander(rng, n, SR, 0.45, 0.10)
    ph = 2 * np.pi * np.cumsum(f * 2 ** (on[::OS][:n] / 1200)) / SR
    core = np.stack([np.sin(ph), np.sin(ph + 0.3)], 1) + 0.15 * np.stack([np.sin(2 * ph), np.sin(2 * ph + 0.5)], 1)              # まるい芯（正弦波）
    y = 0.6 * norm(morph(vs, b)) + [0.7, 0.55, 0.45][li] * core
    y = norm(y) + [0.03, 0.05, 0.08][li] * chiff(rng, n, 3500, 0.01)
    y = sat(y, [1.1, 1.4, 1.8][li]); y = hp(y, 130); y = peak(y, 1400, 2.0, 1.5); y = hshelf(y, 8500, -3.0)
    return y * ((1 - np.exp(-t / ([0.02, 0.01, 0.005][li] / 2.5))) * (0.88 + 0.12 * np.exp(-t / 0.5)) * (1 + wander(rng, n, SR, 0.5, 0.03)))[:, None]

def sparkle(m, li, rng, dur=2.2):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); y = np.zeros((n, 2))
    grains = [(0.0, 2.0, 1.0, 0.0)] + [(rng.uniform(0.02, [0.10, 0.14, 0.18][li]), rng.choice([2, 3, 4, 6, 8]), rng.uniform(0.35, 0.8), rng.uniform(-1, 1)) for _ in range([2, 3, 5][li])]
    for t0, r, a, pan in grains:                                                                                                # 1音ごとに、高い粒がいくつか少しずつ遅れて散る
        fg = f * r
        while fg > 11000: fg /= 2
        i0 = int(t0 * SR); tt = t[: n - i0]; g = a * (1 - np.exp(-tt / 0.001)) * np.exp(-tt / rng.uniform(0.25, 0.6)) * (np.sin(2 * np.pi * fg * tt + rng.uniform(0, 6.28)) + (0.25 * np.sin(2 * np.pi * fg * 2.76 * tt) * np.exp(-tt / 0.08) if fg * 2.76 < 15000 else 0))
        y[i0:, 0] += g * np.sqrt((1 - pan) / 2); y[i0:, 1] += g * np.sqrt((1 + pan) / 2)
    return hshelf(hp(norm(y), 300), 10500, -1.5)

def sub(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    ph = 2 * np.pi * np.cumsum(f * 2 ** ([25, 50, 90][li] * np.exp(-t / 0.03) / 1200)) / SR                                      # 出だしだけ高い所から落ちる＝はずむ
    y = np.sin(ph) + [0.03, 0.08, 0.14][li] * np.sin(2 * ph + 0.5)
    y = sat(y, [0.9, 1.6, 2.6][li]) + [0.02, 0.04, 0.07][li] * norm(lp(rng.normal(0, 1, n), 1500) * np.exp(-t / 0.004))          # 強いほど倍音が増える
    y = np.stack([y, y], 1); y = lp(y, 5000); y = hp(y, 25)
    return y * ((1 - np.exp(-t / 0.0015)) * (0.85 + 0.15 * np.exp(-t / 0.3)))[:, None]

def pad(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); y = np.zeros((n, 2))
    for h, a in zip((1, 2, 3, 4, 5, 6), [(1, 0.5, 0.25, 0.12, 0, 0), (1, 0.6, 0.4, 0.25, 0.15, 0.1)][li]):
        if a == 0 or f * h > 14000: continue
        pan = rng.uniform(-0.8, 0.8); e = a * (1 + wander(rng, n, SR, 0.8, 0.35)).clip(0.2, 2)                                   # 倍音がそれぞれ別々に、ゆっくり出入りする
        s_ = e * np.sin(2 * np.pi * f * h * (1 + rng.normal(0, 0.0004)) * t + rng.uniform(0, 6.28))
        y[:, 0] += s_ * np.sqrt((1 - pan) / 2); y[:, 1] += s_ * np.sqrt((1 + pan) / 2)
    y = norm(y) + 0.25 * norm(lp(uni(f, n, rng, [(-9, 1, -1), (9, 1, 1)], 3.0), min(600 + f, 4000)))
    nz = rng.normal(0, 1, (n, 2)); y += [0.05, 0.10][li] * norm(bp(nz, min(f * 4, 12000), 20) + 0.6 * bp(nz, min(f * 2, 12000), 25))      # 空気
    y = hp(y, 180); y = hshelf(y, 9500, -2.0)
    return y * ((1 - np.exp(-t / 0.12)) * (1 + wander(rng, n, SR, 0.7, 0.04)))[:, None]

def growl(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    src = uni(f, n, rng, [(0, 1, 0), (-9, 0.6, -0.2), (9, 0.6, 0.2)], 1.5); base = lp(lp(src, 2.2 * f), 2.2 * f)
    vs = [norm(T.formant(src, v) + 0.5 * base) for v in ("o", "a", "e")]
    b = [0.1, 0.7, 1.2][li] + ([0.6, 1.4, 2.0][li] - [0.1, 0.7, 1.2][li]) * np.exp(-t / 0.09) + wander(rng, n, SR, 0.3, [0.08, 0.2, 0.3][li])   # 口の形が動く。のびている間もうごめく
    y = norm(morph(vs, b)) + (0.8 * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)))[:, None]
    y = sat(y, [1.5, 2.5, 4.0][li]); y = lp(y, 5500); y = hp(y, 30); y = peak(y, 90, 1.5, 1.0)
    return y * ((1 - np.exp(-t / 0.002)) * (0.85 + 0.15 * np.exp(-t / 0.3)))[:, None]

SPEC = {"chord":  (311, chord,  K_CHORD, V3, True, 0.35, 5.0), "swell": (312, swell, K_CHORD, V3, True, 0.5, 5.0), "pluck": (313, pluck, K_KEYS, V3, False, 0.25, 1.6),
        "musicbox": (314, musicbox, K_KEYS, V3, False, 0.8, 3.0), "chop": (315, chop, K_LEAD, V3, False, 0.2, 1.3), "lead": (316, lead, K_LEAD, V3, True, 0.3, 5.0),
        "sparkle": (317, sparkle, K_KEYS, V3, False, 0.9, 2.2), "sub": (318, sub, K_BASS, V3, True, 0.12, 5.0), "pad": (319, pad, K_CHORD, V2, True, 0.9, 5.0),
        "growl": (320, growl, K_BASS, V3, True, 0.15, 5.0)}
T.SPEC = SPEC; T.PREFIX = "kfb-kawaii-"; T.RMS = {"chord": 0.11, "swell": 0.11, "lead": 0.13, "growl": 0.13}
if __name__ == "__main__":
    for nm in (sys.argv[1:] or list(SPEC)): T.build(nm)
