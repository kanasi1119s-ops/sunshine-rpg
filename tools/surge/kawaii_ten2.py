# Kawaii future bass の音を、弾き方にこたえる作りでさらに10種類（番号 321〜330）。2026-12-16 人間「もう10種類作りましょう」
#   作りは kawaii_ten.py と同じ（強さで段ごとに音色が変わる × 2通りの録音・のびる間も動く・左右に置く）。前の10種とちがう役の音をそろえる。
#   321 kfbKawaiiBend       … 音程が下から曲がって入る和音（future bass の看板。強いほど大きく曲がる）
#   322 kfbKawaiiCelesta    … チェレスタ（やわらかいハンマーの金属の板。まるくて甘い）
#   323 kfbKawaiiToyPiano   … トイピアノ（金属の棒。少し調子っぱずれで、かちっと鳴る）
#   324 kfbKawaiiVoxPad     … 声のパッド（「あー」。口の形が「お」と「あ」の間をゆっくり動く）。段は2つ
#   325 kfbKawaiiChopNa     … 声の切れはし「な」（鼻にかかった音から口が開く）
#   326 kfbKawaiiBrightLead … 明るく厚い主役（5本のノコギリ波＋1オクターブ上）
#   327 kfbKawaiiBellPad    … ベルが鳴って、パッドがのこる音
#   328 kfbKawaiiStar       … 流れ星（高い粒が上から下へ、左右に流れる）
#   329 kfbKawaiiPluckBass  … はじくベース（出だしでフィルターが開いてすぐ閉じる。はずむ）
#   330 kfbKawaiiHum        … 鼻歌のような主役（「ん〜」。やわらかい）
#   使い方: python3 tools/surge/kawaii_ten2.py [名前…]   → assets-src/soundfont/extra/kfb-kawaii-*.sf3
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import live_ten as T
from live_ten import SR, OS, hz, lp, hp, bp, peak, hshelf, wander, uni, morph, norm, sat, chiff, SUP, K_LEAD, K_KEYS, K_CHORD, K_BASS, V3, V2
from kawaii_ten import sine2, scoop

def bars(f, t, rng, spec, sc, partner=0.3):
    """金属の板・棒: spec=[(倍率, 大きさ, 減る時間)]。芯は左右同じ、相方だけ左右で高さを少しずらす"""
    n = len(t); L = np.zeros(n); R = np.zeros(n)
    for r, a, tau in spec:
        if a == 0 or f * r > 16000: continue
        d = rng.uniform(0.0002, 0.0004); e = a * np.exp(-t / (tau * sc)); p1 = rng.uniform(0, 6.28); p2 = p1 + np.pi / 2; main = np.sin(2 * np.pi * f * r * t + p1)   # 相方は芯と90度ずらして始める（出だしの大きさが録音ごとに変わらないように）
        L += e * (main + partner * np.sin(2 * np.pi * f * r * (1 + d) * t + p2)); R += e * (main + partner * np.sin(2 * np.pi * f * r * (1 - d) * t + p2))
    return np.stack([L, R], 1)

def bend(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); on = scoop(n, [-60, -120, -200][li], [0.07, 0.09, 0.11][li])           # 下から曲がって入る
    y = uni(f, n, rng, SUP, 2.5, on) + 0.3 * uni(f * 2, n, rng, [(-8, 1, -0.8), (8, 1, 0.8)], 2.5, on)
    vs = [lp(lp(y, c, 0.8), c, 0.6) for c in (min(1200 + 2.2 * f, 8500), min(3000 + 4.5 * f, 11000), min(6500 + 8.5 * f, 13500))]
    y = norm(morph(vs, [0.7, 1.25, 1.7][li] - [0.5, 0.6, 0.7][li] * np.exp(-t / 0.1) + wander(rng, n, SR, 0.45, 0.08)))             # 曲がりながら開く
    y = sat(y, [1.1, 1.35, 1.7][li]); y = hp(y, 200); y = hshelf(y, 9500, -2.0)
    return y * ((1 - np.exp(-t / 0.003)) * (1 + wander(rng, n, SR, 0.5, 0.03)))[:, None]

def celesta(m, li, rng, dur=2.8):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); sc = 1.0 - 0.45 * np.clip((m - 48) / 48, 0, 1)
    a = [[1, 0.3, 0.06, 0.02], [1, 0.45, 0.14, 0.05], [1, 0.6, 0.26, 0.1]][li]
    y = norm(bars(f, t, rng, list(zip((1, 2, 3, 5.2), a, (1.4, 0.9, 0.5, 0.2))), sc))
    y += [0.05, 0.08, 0.12][li] * norm(lp(rng.normal(0, 1, (n, 2)), 1200) * np.exp(-t / 0.006)[:, None])                         # やわらかいハンマー
    y = hp(y, 150); y = hshelf(y, 9000, -2.5)
    return y * (1 - np.exp(-t / [0.004, 0.002, 0.001][li]))[:, None]

def toypiano(m, li, rng, dur=2.2):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m) * 2 ** (rng.normal(0, 4) / 1200); sc = 1.0 - 0.4 * np.clip((m - 48) / 48, 0, 1)   # 1音ごとに少し調子っぱずれ
    a = [[1, 0.25, 0.10, 0.04], [1, 0.4, 0.2, 0.1], [1, 0.55, 0.35, 0.2]][li]
    y = norm(bars(f, t, rng, list(zip((1, 2.92, 5.85, 9.3), a, (0.9, 0.3, 0.15, 0.07))), sc, partner=0.45))
    y += [0.08, 0.13, 0.2][li] * chiff(rng, n, 2200, 0.008, 1.5)                                                                 # かちっ
    y = hp(y, 200); y = peak(y, 1800, 2.0, 1.5); y = hshelf(y, 9500, -2.0)
    return y * (1 - np.exp(-t / 0.001))[:, None]

def voxpad(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    src = uni(f, n, rng, [(-12, 1, -1), (12, 1, 1), (-5, 1, 0.5), (5, 1, -0.5)], 3.0); src = lp(src, 3500) + 0.3 * src
    base = 0.6 * lp(lp(src, 1.6 * f), 1.6 * f); fo, fa = T.formant(src, "o") + base, T.formant(src, "a") + base
    w = np.clip([0.3, 0.7][li] + wander(rng, n, SR, 0.9, 0.2), 0, 1)[:, None]; y = fo * (1 - w) + fa * w                         # 口の形が「お」と「あ」の間をゆっくり動く
    if li == 0: y = lp(y, 3000)
    y = norm(y) + [0.03, 0.05][li] * norm(bp(rng.normal(0, 1, (n, 2)), 2800, 2))
    y = sat(y, 1.2); y = hp(y, 180); y = hshelf(y, 8500, -3.0)
    return y * ((1 - np.exp(-t / 0.1)) * (1 + wander(rng, n, SR, 0.7, 0.04)))[:, None]

def chopna(m, li, rng, dur=1.3):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    src = uni(f, n, rng, [(0, 1, 0), (-5, 0.13, -0.8), (5, 0.13, 0.8)], 2.5, scoop(n, [-12, -20, -28][li], 0.03)); src = lp(src, 3800) + 0.3 * src   # 声は1本が芯（わきの2本は小さく。大きいと打ち消し合って音ごとに大きさが変わる）
    base = 0.6 * lp(lp(src, 1.6 * f), 1.6 * f)
    fn = norm(1.2 * lp(lp(src, 450), 450) + 0.1 * bp(src, 2500, 8) + base); fa = norm(T.formant(src, "a") + base); fo = norm(T.formant(src, "o") + base)
    w = np.exp(-np.maximum(t - 0.03, 0) / [0.05, 0.04, 0.03][li])[:, None]                                                       # はじめの 0.03 秒は鼻にかかった「ん」、そこから口が開く
    y = fn * w + ([0.5 * fa + 0.5 * fo, fa, fa][li]) * (1 - w)
    if li == 0: y = lp(y, 2600)
    y = sat(norm(y), [1.2, 1.6, 2.1][li]); y = hp(y, 180); y = hshelf(y, 8500, -2.5)
    return y * ((1 - np.exp(-t / 0.006)) * np.exp(-t / [0.25, 0.32, 0.4][li]))[:, None]

def brightlead(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); on = scoop(n, [0, 10, 18][li], 0.025)
    y = uni(f, n, rng, [(0, 1, 0), (-6, 0.5, -0.6), (6, 0.5, 0.6), (-13, 0.32, 0.9), (13, 0.32, -0.9)], 2.2, on) + 0.3 * uni(f * 2, n, rng, [(-5, 1, -0.7), (5, 1, 0.7)], 2.2, on)
    vs = [lp(lp(y, c, 0.8), c, 0.6) for c in (min(1500 + 3 * f, 8000), min(3000 + 5 * f, 10000), min(5500 + 8 * f, 12000))]
    b = [0.5, 1.0, 1.4][li] + ([1.1, 1.6, 2.0][li] - [0.5, 1.0, 1.4][li]) * np.exp(-t / 0.28) + wander(rng, n, SR, 0.45, 0.10)
    y = norm(morph(vs, b)) + [0.04, 0.07, 0.11][li] * chiff(rng, n, 3500, 0.01)
    y = sat(y, [1.2, 1.5, 1.9][li]); y = hp(y, 150); y = peak(y, 2000, 2.0, 1.5); y = hshelf(y, 8500, -3.5)                      # 明るいが、高い所は尖らせない
    return y * ((1 - np.exp(-t / ([0.015, 0.008, 0.004][li] / 2.5))) * (0.88 + 0.12 * np.exp(-t / 0.5)) * (1 + wander(rng, n, SR, 0.5, 0.03)))[:, None]

def bellpad(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    bell = norm(bars(f, t, rng, list(zip((1, 2, 4, 5.4), [[1, 0.3, 0.08, 0.03], [1, 0.45, 0.18, 0.08], [1, 0.6, 0.3, 0.15]][li], (0.8, 0.6, 0.35, 0.2))), 1.0))
    p = uni(f, n, rng, [(-14, 1, -1), (14, 1, 1), (-6, 1, 0.5), (6, 1, -0.5)], 3.0)
    vs = [lp(lp(p, c, 0.75), c, 0.6) for c in (min(600 + 1.2 * f, 5000), min(1500 + 2.5 * f, 8500))]
    p = norm(morph(vs, [0.3, 0.55, 0.85][li] + wander(rng, n, SR, 0.7, 0.15))) * (1 - np.exp(-t / 0.35))[:, None]                 # ベルが消えるころにパッドがのこる
    y = 0.9 * bell * (1 - np.exp(-t / 0.002))[:, None] + 0.7 * p
    y = hp(y, 180); y = hshelf(y, 9000, -2.5)
    return y * (1 + wander(rng, n, SR, 0.7, 0.03))[:, None]

def star(m, li, rng, dur=2.4):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); y = np.zeros((n, 2)); steps = [31, 24, 19, 12, 7, 0, -5, -12][[2, 1, 0][li]: [6, 7, 8][li]]             # 強いほど高い所から始まり、低い所まで流れる
    direction = rng.choice([-1, 1]); t0 = 0.0
    for k, s_ in enumerate(steps):                                                                                               # 上から下へ（オクターブと5度だけ）。左右へ流れる
        fg = f * 2 ** (s_ / 12)
        while fg > 11000: fg /= 2
        pan = direction * (-0.9 + 1.8 * k / max(1, len(steps) - 1)); i0 = int(t0 * SR); tt = t[: n - i0]
        g = (1.0 - 0.07 * k) * (1 - np.exp(-tt / 0.001)) * np.exp(-tt / rng.uniform(0.3, 0.5)) * (np.sin(2 * np.pi * fg * tt + rng.uniform(0, 6.28)) + (0.2 * np.sin(2 * np.pi * fg * 2.76 * tt) * np.exp(-tt / 0.07) if fg * 2.76 < 15000 else 0))
        y[i0:, 0] += g * np.sqrt((1 - pan) / 2); y[i0:, 1] += g * np.sqrt((1 + pan) / 2); t0 += [0.07, 0.06, 0.05][li] * rng.uniform(0.8, 1.25)
    return hshelf(hp(norm(y), 250), 10500, -1.5)

def pluckbass(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    y = uni(f, n, rng, [(0, 1, 0), (-5, 0.2, -0.15), (5, 0.2, 0.15)], 1.2, scoop(n, [20, 40, 70][li], 0.02))                    # わきの2本は小さく（低い音はうなりが遅く、大きいと1音まるごと小さくなることがある）
    vs = [lp(lp(y, c, 0.9), c, 0.7) for c in (min(180 + 2.2 * f, 2200), min(500 + 5 * f, 4500), min(1200 + 11 * f, 7500))]
    b = [0.1, 0.3, 0.5][li] + ([1.0, 1.6, 2.0][li] - [0.1, 0.3, 0.5][li]) * np.exp(-t / [0.06, 0.09, 0.13][li])                   # 出だしで開いて、すぐ閉じる
    y = norm(morph(vs, b)) + 0.9 * norm(lp(lp(y, 1.4 * f, 0.7), 1.4 * f, 0.7))                                                  # 土台は同じ波の低い所から作る（別のサイン波を足すと、波どうしが打ち消して大きさがばらつく）
    y = sat(y, [1.2, 1.6, 2.2][li]); y = lp(y, 6000); y = hp(y, 30)
    return y * ((1 - np.exp(-t / 0.0015)) * (0.55 + 0.45 * np.exp(-t / 0.18)))[:, None]

def hum(m, li, rng, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    src = uni(f, n, rng, [(0, 1, 0), (-5, 0.15, -0.8), (5, 0.15, 0.8)], 3.0, scoop(n, [-8, -12, -16][li], 0.03)); src = lp(src, 2200)   # 声は1本が芯
    nas = 1.2 * lp(lp(src, 1.8 * f), 1.8 * f) + 0.12 * bp(src, 1000, 6) + 0.08 * bp(src, 2500, 8)                                 # 口を閉じた「ん」: 基音と、鼻の小さな山
    op = T.formant(src, "o") + 0.6 * lp(lp(src, 1.6 * f), 1.6 * f)
    w = ([0.0, 0.25, 0.5][li] * (1 - np.exp(-t / 0.08)))[:, None]; y = norm(nas) * (1 - w) + norm(op) * w                        # 強いほど、少し口が開く
    y = norm(y) + (0.02 * (1 + wander(rng, n, SR, 0.4, 0.3)))[:, None] * norm(bp(rng.normal(0, 1, (n, 2)), 2200, 2))
    y = sat(y, [1.05, 1.25, 1.5][li]); y = hp(y, 130); y = hshelf(y, 7000, -4.0)
    return y * ((1 - np.exp(-t / ([0.03, 0.02, 0.012][li] / 2.5))) * (1 + wander(rng, n, SR, 0.5, 0.03)))[:, None]

SPEC = {"bend": (321, bend, K_CHORD, V3, True, 0.35, 5.0), "celesta": (322, celesta, K_KEYS, V3, False, 0.7, 2.8), "toypiano": (323, toypiano, K_KEYS, V3, False, 0.5, 2.2),
        "voxpad": (324, voxpad, K_CHORD, V2, True, 0.8, 5.0), "chopna": (325, chopna, K_LEAD, V3, False, 0.2, 1.3), "brightlead": (326, brightlead, K_LEAD, V3, True, 0.3, 5.0),
        "bellpad": (327, bellpad, K_CHORD, V3, True, 0.8, 5.0), "star": (328, star, K_KEYS, V3, False, 0.9, 2.4), "pluckbass": (329, pluckbass, K_BASS, V3, True, 0.12, 5.0),
        "hum": (330, hum, K_LEAD, V3, True, 0.3, 5.0)}
T.SPEC = SPEC; T.PREFIX = "kfb-kawaii-"; T.RMS = {"bend": 0.11, "brightlead": 0.115, "bellpad": 0.12, "voxpad": 0.13, "pluckbass": 0.13}
T.BODY = {"celesta": (0.26, 0.03, 0.35), "toypiano": (0.19, 0.03, 0.35), "chopna": (0.14, 0.03, 0.35), "star": (0.15, 0.03, 0.6)}   # のびない4つは、鳴りはじめの中身の大きさで段をそろえる
if __name__ == "__main__":
    for nm in (sys.argv[1:] or list(SPEC)): T.build(nm)
