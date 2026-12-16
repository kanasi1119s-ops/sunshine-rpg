# 弾き方にこたえるシンセ（kfbLiveLead・番号 299）と、うしろに広がる層（kfbBloomLayer・番号 300）を一から作る（2026-12-16）
#   人間「もう既存のシンセじゃ無理な気がする。」「既存のシンセの音プロみたいに使うの無理に感じるんだよね」「曲関係なく新しいシンセを作りましょう」
#   今までのシンセ（kfbCoreReso・kfbPro* など）が「ゲームっぽい」理由は音色ではなく作り:
#     ① 鍵ごとに1つの録音を鳴らすだけ（強く弾いても弱く弾いても同じ音色。大きさだけ変わる）② のびている間、音程もフィルターも止まっている
#     ③ 同じ音を何度弾いても完全に同じ ④ 音色が音の高さにぴったり付いて動く（楽器の胴のような、動かない響きがない）
#   この音は作りを変える:
#     1) 強さで3段（弱・中・強）。弱＝暗くやわらかい出だし、強＝明るく、出だしがはっきりし、ユニゾンが広がり、飽和で密になる
#     2) 段ごとに2通り（乱数のちがう別の「テイク」）。作曲ソフトの人間味づけで強さが少しずれると、弾くたびに別の録音が鳴る
#     3) のびている間も動く: 7本のユニゾンそれぞれの音程が、ゆっくり不規則に ±数セントただよう（ビブラートではない）。明るさ・大きさもわずかにただよう
#     4) フィルターは、弾いた瞬間に開いて、0.2〜0.35 秒でおさまる（強いほど大きく開く）
#     5) 動かない響き（胴）: 850Hz と 2.6kHz の山・8kHz より上を下げる。どの高さの音にも同じ場所に付く
#     6) 出だしの息（短いノイズ）と、ごく小さな音程の落ち着き（-5 セントから 20ms で）＝「弾いた」感じ
#     7) 芯は真ん中（中央の1本を強く）、まわりの6本は左右へ。別の音 kfbBloomLayer は、ゆっくり立ち上がる広い層（真ん中の芯のうしろに重ねる）
#   使い方: python3 tools/surge/live_lead.py   → assets-src/soundfont/extra/kfb-live-lead.sf3・kfb-bloom-layer.sf3
import os, sys, subprocess
import numpy as np, soundfile as sf
from scipy.signal import lfilter, resample_poly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sample as SM

SR = 44100; OS = 2; ROOT = SM.ROOT; WORK = "/tmp/kfbm/live-lead"; os.makedirs(WORK, exist_ok=True)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def biquad(x, b, a): return lfilter(np.array(b) / a[0], np.array(a) / a[0], x, axis=0)
def lp(x, f, q=0.707):
    f = min(f, SR * 0.45); w = 2 * np.pi * f / SR; al = np.sin(w) / (2 * q); c = np.cos(w)
    return biquad(x, [(1 - c) / 2, 1 - c, (1 - c) / 2], [1 + al, -2 * c, 1 - al])
def hp(x, f, q=0.707):
    w = 2 * np.pi * f / SR; al = np.sin(w) / (2 * q); c = np.cos(w)
    return biquad(x, [(1 + c) / 2, -(1 + c), (1 + c) / 2], [1 + al, -2 * c, 1 - al])
def bp(x, f, q):
    w = 2 * np.pi * f / SR; al = np.sin(w) / (2 * q); c = np.cos(w)
    return biquad(x, [al, 0, -al], [1 + al, -2 * c, 1 - al])
def peak(x, f, g, q):
    A = 10 ** (g / 40); w = 2 * np.pi * f / SR; al = np.sin(w) / (2 * q); c = np.cos(w)
    return biquad(x, [1 + al * A, -2 * c, 1 - al * A], [1 + al / A, -2 * c, 1 - al / A])
def hshelf(x, f, g):
    A = 10 ** (g / 40); w = 2 * np.pi * f / SR; c = np.cos(w); al = np.sin(w) / 2 * np.sqrt(2)
    return biquad(x, [A * ((A + 1) + (A - 1) * c + 2 * np.sqrt(A) * al), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - 2 * np.sqrt(A) * al)],
                  [(A + 1) - (A - 1) * c + 2 * np.sqrt(A) * al, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - 2 * np.sqrt(A) * al])
def wander(rng, n, sr, step, depth):
    """ゆっくり不規則にただよう線（step 秒ごとの乱数をなめらかにつなぐ）。平均 0・大きさ depth くらい"""
    k = int(n / sr / step) + 4; p = rng.normal(0, depth, k); p = np.convolve(p, [0.25, 0.5, 0.25], "same")
    t = np.arange(n) / sr / step; i = np.minimum(t.astype(int), k - 2); fr = t - i; fr = fr * fr * (3 - 2 * fr)
    return p[i] * (1 - fr) + p[i + 1] * fr
def saw(f, cents, rng):
    """帯域を制限したのこぎり波（polyBLEP）。2倍の細かさで作る。cents は時間で変わる音程のずれ"""
    inc = f * 2 ** (cents / 1200) / (SR * OS); ph = (rng.uniform() + np.cumsum(inc)) % 1.0; y = 2 * ph - 1
    a = ph < inc; t = ph[a] / inc[a]; y[a] -= t + t - t * t - 1
    b = ph > 1 - inc; t = (ph[b] - 1) / inc[b]; y[b] -= t * t + t + t + 1
    return y

# (セント, 大きさ, 左右)。まわりの6本は合わせても芯より 4dB 小さい（芯と同じ大きさだと、うなりで大きさが 9dB もゆれ、コーラスのように「きゅいん」と聞こえる）
UNI = [(0, 1.0, 0.0), (-7, 0.34, -0.6), (7, 0.34, 0.6), (-15, 0.24, 0.9), (15, 0.24, -0.9), (-24, 0.16, -1.0), (24, 0.16, 1.0)]
# 段の境（強さ 38・62）は、作曲ソフトの dynamics: natural での実際の強さに合わせた（パートの volume 0.15 で、%50→22・%70→31・%90→43・%100→50・%125→70・!→75 くらい。MIDI を書き出して確かめた）
#   強さ→大きさの効き方は半分に（--vel-atten 480）。既定のままだと %50 と %125 で 20dB も差がつき、弱い音が聞こえなくなる。大きさの差は 8dB ほどにして、音色で表情を出す
#        出だし(秒) 明るさ(出だし→のびる) おさまる(秒) ユニゾンの幅 飽和  息   落ち着き(セント) 大きさ(dB)
LAYER = {"soft": (0.024, 1.0, 0.25, 0.20, 0.7, 1.1, 0.05, 0.0, 2.0),
         "mid":  (0.011, 1.75, 0.85, 0.25, 1.0, 1.5, 0.10, -5.0, 1.0),
         "hard": (0.005, 2.0, 1.35, 0.35, 1.15, 2.0, 0.17, -7.0, 0.0)}

def lead(m, layer, seed, dur=5.0):
    att, b_att, b_sus, tau, spread, drive, chiff, settle, gdb = LAYER[layer]
    rng = np.random.default_rng(seed); n = int(dur * SR); N = n * OS; f = hz(m); t2 = np.arange(N) / (SR * OS); t = np.arange(n) / SR
    onset = settle * np.exp(-t2 / 0.02)
    L = np.zeros(N); R = np.zeros(N)
    for det, g, pan in UNI:
        c = det * spread + onset + wander(rng, N, SR * OS, 0.33, 2.2)             # 1本ずつ別々に、ゆっくり ±2 セントほどただよう
        y = saw(f, c, rng) * g
        L += y * np.sqrt((1 - pan) / 2); R += y * np.sqrt((1 + pan) / 2)
    sub = 0.2 * np.sin(2 * np.pi * np.cumsum(f / 2 * 2 ** (onset / 1200) / (SR * OS)) + rng.uniform(0, 6.28))
    y = np.stack([resample_poly(L + sub * 0.7, 1, OS), resample_poly(R + sub * 0.7, 1, OS)], 1)[:n]
    # フィルター: 暗い・中くらい・明るいの3つを作り、時間で混ぜる割合を変える（＝時間で動くフィルター）
    fc = [min(900 + 1.5 * f, 9000), min(1800 + 3 * f, 10500), min(3500 + 6 * f, 12000)]
    v = [lp(lp(y, c_, 0.8), c_, 0.6) for c_ in fc]
    b = np.clip(b_sus + (b_att - b_sus) * np.exp(-t / tau) + wander(rng, n, SR, 0.45, 0.10), 0, 2)[:, None]
    y = np.where(b < 1, v[0] * (1 - b) + v[1] * b, v[1] * (2 - b) + v[2] * (b - 1))
    y = y / (np.abs(y).max() + 1e-9)
    nz = rng.normal(0, 1, (n, 2)); ch = bp(nz, 3200, 1.2) * np.exp(-t / 0.012)[:, None]      # 出だしの息
    y = y + chiff * ch / (np.abs(ch).max() + 1e-9)
    y = np.tanh(y * drive) / np.tanh(drive)                                                   # 強いほど密に
    y = hp(y, 110); y = peak(y, 850, 3.0, 2.0); y = peak(y, 2600, 2.5, 3.0); y = peak(y, 400, -2.0, 1.2); y = hshelf(y, 8000, -4.0)   # 動かない響き（胴）
    env = (1 - np.exp(-t / (att / 2.5))) * (0.86 + 0.14 * np.exp(-t / 0.5)) * (1 + wander(rng, n, SR, 0.5, 0.03))
    return y * env[:, None], gdb

def bloom(m, seed, dur=5.0):
    """うしろに広がる層: 9本を左右いっぱいに・ゆっくり立ち上がる（0.09 秒）・暗め。真ん中は少なめ"""
    rng = np.random.default_rng(seed); n = int(dur * SR); N = n * OS; f = hz(m); t = np.arange(n) / SR
    L = np.zeros(N); R = np.zeros(N)
    for det, pan in [(-26, -1), (26, 1), (-18, 0.9), (18, -0.9), (-11, -0.7), (11, 0.7), (-5, 0.5), (5, -0.5), (0, 0)]:
        y = saw(f, det + wander(rng, N, SR * OS, 0.4, 3.0), rng) * (0.5 if det == 0 else 1.0)
        L += y * np.sqrt((1 - pan) / 2); R += y * np.sqrt((1 + pan) / 2)
    y = np.stack([resample_poly(L, 1, OS), resample_poly(R, 1, OS)], 1)[:n]
    fc = [min(700 + 1.2 * f, 7000), min(1500 + 2.6 * f, 9000)]
    v = [lp(lp(y, c_, 0.75), c_, 0.6) for c_ in fc]
    b = np.clip(0.45 + 0.4 * np.exp(-t / 0.6) + wander(rng, n, SR, 0.6, 0.12), 0, 1)[:, None]
    y = v[0] * (1 - b) + v[1] * b; y = y / (np.abs(y).max() + 1e-9)
    y = np.tanh(y * 1.2) / np.tanh(1.2); y = hp(y, 180); y = peak(y, 1200, 2.0, 1.5); y = hshelf(y, 7000, -5.0)
    env = (1 - np.exp(-t / 0.045)) * (1 + wander(rng, n, SR, 0.6, 0.04))
    return y * env[:, None]

def finish(x, gdb, ref_rms):
    ls, le, c = SM.find_loop(x, int(1.6 * SR), int(4.7 * SR), int(2.0 * SR)); x = SM.crossfade_loop(x, ls, le, int(0.25 * SR)); x = x[:le + 2205]
    r = np.sqrt((x[int(0.5 * SR):] ** 2).mean()); x = x * (ref_rms / (r + 1e-12)) * 10 ** (gdb / 20)
    return x, ls, le

def build(name, out, program, keys, variants, release):
    """variants: [(名前, 強さの下, 強さの上, 作る関数(鍵, テイク) -> (波形, dB))]"""
    lines = []; pk = 0
    for k in keys:
        lo = 0 if k == keys[0] else k - 1; hi = 127 if k == keys[-1] else k + 1
        for vn, lv, hv, fn in variants:
            for take in (0, 1):
                x, gdb = fn(k, take); x, ls, le = finish(x, gdb, 0.16); pk = max(pk, np.abs(x).max())
                f = f"{name}_{k}_{vn}_{take}.wav"; sf.write(os.path.join(WORK, f), x.astype(np.float32), SR, subtype="FLOAT")
                lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={lo} hikey={hi} lovel={lv} hivel={hv} loop_mode=loop_continuous loop_start={ls} loop_end={le}")
    sfz = os.path.join(WORK, f"{name}.sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, out, "--program", str(program), "--seconds", "5.0", "--rr", "2", "--q", "6",
                        "--release", str(release), "--fade", "0.05", "--stereo", "--loop", "--vel-atten", "480"], cwd=ROOT, capture_output=True, text=True)
    print(name, f"山 {pk:.2f}", (o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:])

def main():
    keys = list(range(52, 98, 3))
    which = sys.argv[1:] or ["lead", "bloom"]
    if "lead" in which:
        mk = lambda lay, base: (lambda k, take: lead(k, lay, 1299 + k * 7 + base + take * 101))
        build("live", "kfb-live-lead", 299, keys, [("soft", 0, 38, mk("soft", 0)), ("mid", 39, 62, mk("mid", 1000)), ("hard", 63, 127, mk("hard", 2000))], 0.3)
    if "bloom" in which:
        build("bloom", "kfb-bloom-layer", 300, keys, [("one", 0, 127, lambda k, take: (bloom(k, 1300 + k * 5 + take * 77), 0.0))], 0.6)

if __name__ == "__main__": main()
