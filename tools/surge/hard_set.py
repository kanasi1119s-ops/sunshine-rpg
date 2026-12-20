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
#     351 kfbDarkWide   参考1の「のばす和音」に合わせた、左右にとても広い・こもったノコギリ波の和音
#     352 kfbTriLead    参考1の「リード」に合わせた、三角波に近い丸いリード（全体の平均だけで作ったので、人間「全然違う」）
#     358 kfbPulseGlide 353 を参考1のリードに近づけた版（やわらかい入り・音が重なってなめらかにつながる・下の層なし）
#     357 kfbSawKeys    明るいノコギリ波の鍵盤の和音（弾いた瞬間が明るく、落ちついてのびる。kfbDarkWide より明るい）
#     354 kfbSharpKick  音程のあるキックの鋭い版（音程が速く落ちる・出だしのカチッ・こもりをけずる）
#     353 kfbPulsePluck 参考1のリードを1音ずつ調べ直した音: ほぼ矩形波＋急なローパス（出だしだけ明るい）＋出だしだけのオクターブ上。16分の跳ねる分散和音用（B4〜C#7）
# 使い方: python3 tools/surge/hard_set.py [--demo-only] [--only dark-wide,tri-lead]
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

def sharp_kick(m, sec=0.6):
    """2026-12-20 人間「キックもっと鋭い音源を作って。これも良いけど」→ kfbHardKick は残して、別に作る（354 kfbSharpKick）。
    鋭さ: ①音程の落ち方を速く（0.028→0.012 秒）、高い所から（基音の約 14 倍）②出だしに 1〜2ms のかたい「カチッ」（3〜9kHz）と、
    909 の雑音のような短い「パッ」③こもる所（250〜400Hz）を少しけずり、アタックの 3〜5kHz を持ち上げる ④尾は少し短く（0.3 秒）、歪みはやや強く"""
    n = int(sec * SR); t = np.arange(n) / SR; f0 = hz(m)
    f = f0 + (f0 * 14 - f0) * np.exp(-t / 0.012)
    body = tail_tone(f, n, 6.0)
    env = np.where(t < 0.3, 1.0 - 0.3 * t / 0.3, 0.7 * np.exp(-(t - 0.3) / 0.05)) * np.minimum(1, t / 0.0004)
    tok_f = 250 + 2600 * np.exp(-t / 0.002)
    tok = np.sin(2 * np.pi * np.cumsum(tok_f) / SR) * np.exp(-t / 0.006) * 1.1
    clk = filt(rng.normal(0, 1, n), "bandpass", [3000, 9000]) * np.exp(-t / 0.0012) * 0.8
    pa = filt(rng.normal(0, 1, n), "bandpass", [1500, 6000]) * np.exp(-t / 0.008) * 0.25
    y = body * env * 0.8 + tok + clk + pa
    y = np.tanh(1.6 * y) / np.tanh(1.6)
    y = peq(y, 320, 1.0, -4); y = peq(y, 4000, 0.9, 3.5); y = filt(y, "highpass", 30)
    return fade(st(y), 0.0002, 0.03)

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

# ---- 参考1の「のばす和音」と「リード」（2026-12-20。人間「6と7が欲しいな」） ------------------------------------
#   6 のばす和音: 分けた音を測ると、低め（根音 80〜170Hz）の和音で、左右がとても広い（左右の相関 −0.3・左右の差がまん中より大きい）。
#     高い所はすぐ落ちる（1〜3kHz で −28dB・3〜6kHz で −42dB）＝こもらせたノコギリ波。音程が少しゆれる（15〜40 セント）。
#     立ち上がり約 50ms・0.3 秒後に −3.5dB。0.75 拍（付点8分）の間かくで弾き直している。
#   7 リード: 中央寄り（相関 0.6）。いちばん強いのは基音で、2倍音 −17dB・3倍音 −12dB・4倍音より上は −31dB 以下
#     ＝三角波に近い、奇数の倍音が少しある丸い音（ビブラートなし）。音域 A2〜C#5 くらい。1秒に13くらい音が動く（速い分散和音・駆け上がり）。
def dark_wide(m, sec=4.0):
    """左右で別々にずらしたノコギリ波4本ずつ（左右で中身がちがう＝とても広い）。1.3kHz あたりでこもらせ、出だしだけ少し明るい"""
    n = int(sec * SR); t = np.arange(n) / SR; f = hz(m); out = []
    for side, dets in ((0, (-22, -9, 6, 17)), (1, (-15, -4, 11, 24))):
        x = np.zeros(n)
        for d in dets:
            drift = 2 ** ((8 * np.sin(2 * np.pi * rng.uniform(0.15, 0.4) * t + rng.uniform(0, 6))) / 1200)
            ph = 2 * np.pi * np.cumsum(f * 2 ** (d / 1200) * drift) / SR + rng.uniform(0, 6.28)
            k = 1; v = np.zeros(n)
            while k * f < 12000 and k < 50: v += np.sin(k * ph) / k; k += 1
            x += v
        out.append(x / len(dets))
    y = np.stack(out, 1)
    cut = min(4500 + 3.0 * f, 9500)                                    # 2026-12-20 人間「もっと明るい」→ こもらせる所を約2倍上へ（はじめは 2200＋1.5f・上限 4000）
    bright = filt(y, "lowpass", cut * 2.0, 2); dark = filt(y, "lowpass", cut, 2)
    w = np.exp(-t / 0.12)[:, None]; y = bright * w * 0.6 + dark * (1 - w * 0.6)
    M = (y[:, 0] + y[:, 1]) / 2; S_ = (y[:, 0] - y[:, 1]) / 2; S_ = S_ * 1.2; M = M * 0.9   # 参考に合わせて、左右の差をまん中より大きく
    y = np.stack([M + S_, M - S_], 1)
    y = filt(y, "highpass", 60) * (np.minimum(1, t / 0.04) * (0.72 + 0.28 * np.exp(-t / 0.35)))[:, None]
    return y

def saw_keys(m, sec=3.0):
    """2026-12-20 人間「ソウがもっと明るくてキーボードに近い感じの和音の感じのが良い」→ 357 kfbSawKeys（kfbDarkWide は残す）。
    鍵盤らしさ: 立ち上がり 2ms・弾いた瞬間がいちばん明るく、0.4 秒かけて落ちつく（フィルターの包絡）・大きさも弾いたあと少し減ってのびる
    （ピアノや電子鍵盤の減り方）・弾いた瞬間のかたい当たり（ハンマーのような短い音）。ずらしは小さめ（±12 セント・4本）で、
    音程がにごらず和音がはっきり聞こえる。左右は広め（左右で別々のずらし）。高い所はこもらせない（明るい）"""
    n = int(sec * SR); t = np.arange(n) / SR; f = hz(m); out = []
    cut = np.minimum(f * (6 + 22 * np.exp(-t / 0.4)), 15000)                  # 出だし 約28倍音 → 0.4 秒で 約6倍音まで
    for dets in ((-12, -4, 5, 11), (-9, -2, 3, 12)):
        x = np.zeros(n)
        for d in dets:
            ph = 2 * np.pi * f * 2 ** (d / 1200) * t + rng.uniform(0, 6.28); k = 1
            while k * f < 16000 and k < 70:
                x += np.sin(k * ph) / k / np.sqrt(1 + (k * f / cut) ** 4); k += 1
        out.append(x / len(dets))
    y = np.stack(out, 1)
    M = (y[:, 0] + y[:, 1]) / 2; S_ = (y[:, 0] - y[:, 1]) / 2 * 1.15; y = np.stack([M + S_, M - S_], 1)
    hit = filt(rng.normal(0, 1, (n, 2)), "bandpass", [1500, 7000]) * np.exp(-t / 0.004)[:, None] * 0.15
    env = np.minimum(1, t / 0.002) * (0.55 + 0.45 * np.exp(-t / 0.35))
    return filt(y * env[:, None] + hit, "highpass", 80)

def tri_lead(m, sec=4.0):
    """三角波に近い丸いリード: 基音・3倍音（−12dB）・2倍音（−17dB）・その上はごく少し。まん中に、ほんの少しだけ広げる"""
    n = int(sec * SR); t = np.arange(n) / SR; f = hz(m); L = np.zeros(n); R = np.zeros(n)
    # 2026-12-20 人間「もっと明るい」→ 2〜8倍音を持ち上げた（はじめは 2倍音 −17・3倍音 −12・4倍音より上 −31dB 以下）
    amps = {1: 1.0, **{h: 10 ** (d / 20) for h, d in ((2, -10), (3, -7), (4, -12), (5, -14), (6, -17), (7, -19), (8, -22), (9, -24))},
            **{h: 10 ** ((-24 - 0.8 * (h - 9)) / 20) for h in range(10, 30)}}       # 高い倍音もうすく残して、上までのびる明るさに
    for det, pan in ((-4, 0.38), (4, 0.62)):
        ph = 2 * np.pi * np.cumsum(f * 2 ** (det / 1200) * np.ones(n)) / SR + rng.uniform(0, 6.28)
        v = sum(a * np.sin(h * ph) for h, a in amps.items() if f * h < 16000)
        L += v * (1 - pan); R += v * pan
    y = np.stack([L, R], 1)
    env = np.minimum(1, t / 0.012) * (0.85 + 0.15 * np.exp(-t / 0.2))
    return filt(y, "highpass", 120) * env[:, None]

def pulse_pluck(m, sec=2.5):
    """2026-12-20 参考1のリードを1音ずつ調べ直した音（人間「リードの音が全然違う」。tools/audio-check/sound_recipe.py で測った）:
    16分で鳴る、大きく跳ねる分散和音（4〜5度・6度〜オクターブの跳躍が多い）。音域 B4〜C#7 くらい（高い）。
    倍音（出だし）: 2倍音 −15・3倍音 −11・4〜6倍音 −28〜−32・7倍音 −41dB。あと（120〜200ms）: 2倍音が −33 まで消え、3倍音 −15・4倍音より上 −49 以下。
    ＝ ほぼ矩形波（幅 48.5%。偶数の倍音が少しだけ）を、とても急な（36dB/oct）ローパスに通し（出だし 約4倍音 → あと 約2.6倍音で切る）、
       出だしだけ 1 オクターブ上のサインが一瞬（約50ms）重なる（2倍音が出だしだけ強いのはこのため）。出だしの一瞬は、上の倍音もうすく残る。
    大きさはゆっくり減る（200ms で −4.5dB）。立ち上がり約15ms。左右の相関 0.6（少し広い）"""
    n = int(sec * SR); t = np.arange(n) / SR; f = hz(m); d = 0.485
    floor = 0.35 * np.exp(-t / 0.05)                                       # 出だしの一瞬だけ、フィルターを通らない明るさが残る（6〜12倍音 −32〜−45dB）
    cut = f * (2.6 + 1.4 * np.exp(-t / 0.06))
    L = np.zeros(n); R = np.zeros(n)
    for det, pan in ((-6, 0.2), (6, 0.8)):
        ph = 2 * np.pi * f * 2 ** (det / 1200) * t + rng.uniform(0, 6.28); k = 1
        while k * f < 16000 and k < 60:
            g = np.maximum(1 / np.sqrt(1 + (k * f / cut) ** 12), floor)     # 36dB/oct の急なローパスの形
            v = abs(np.sin(np.pi * k * d)) / k * g * np.sin(k * ph); L += v * (1 - pan); R += v * pan; k += 1
        o = 10 ** (-12 / 20) * np.sin(2 * ph) * np.exp(-t / 0.05)           # 出だしだけのオクターブ上
        L += o * (1 - pan); R += o * pan
        # 2026-12-20 人間「リード少しきらめく感じを入れて」→ 2オクターブ上と、2オクターブ＋5度上のサインが、少しずらして左右に広がり、0.25 秒で消える
        # 2026-12-20 人間「これに煌めき足して音に深みと重さも入れて」→ きらめきを強く・長く（−21→−16dB・0.25→0.4 秒）、3オクターブ上も少し
        for mul, lvl, dc, pn in ((4, -16, 0.4, 0.15 if pan < 0.5 else 0.85), (6, -22, 0.3, 0.85 if pan < 0.5 else 0.15), (8, -28, 0.15, 0.5)):
            gl = 10 ** (lvl / 20) * np.sin(mul * ph * 2 ** (det * 0.8 / 1200) + rng.uniform(0, 6.28)) * np.exp(-t / dc) * (mul * f < 15000)
            L += gl * (1 - pn); R += gl * pn
    # 2026-12-20 人間「リードに少しキーボードっぽさを足して。ピアノを指で強くひいた時の音みたいな感じで」→ 強く弾いたピアノの層を重ねる:
    #   弦の硬さで上の倍音が少し高くずれる（B=0.0004）・強く弾いたので上の倍音まで明るい・高い倍音ほど早く消える・3本の弦のうなり・ハンマーの「コン」
    B = 0.0004 * (f / 523.0) ** 0.5; pn = np.zeros(n)
    for h in range(1, 25):
        fh = h * f * np.sqrt(1 + B * h * h)
        if fh > 15000: break
        amp = h ** -0.9 * np.exp(-h / 12); dec = 1 / (0.9 + 0.03 * fh ** 0.85)
        for c in (-0.9, 0.0, 0.9):
            pn += amp / 3 * np.sin(2 * np.pi * fh * 2 ** (c / 1200) * t + rng.uniform(0, 6.28)) * (0.65 * np.exp(-t / (dec * 0.12)) + 0.35 * np.exp(-t / dec))
    ham = filt(rng.normal(0, 1, n), "bandpass", [700, 5000]) * np.exp(-t / 0.003) * 0.35
    pn = (pn / (np.abs(pn).max() + 1e-12) + ham) * np.minimum(1, t / 0.001)
    k_ = 10 ** (-7 / 20) * (np.abs(np.stack([L, R], 1)).max() + 1e-12)     # 元の音より 7dB 小さく
    L += pn * k_ * 0.55; R += pn * k_ * 0.45
    # 重さ: 1オクターブ下の丸い音（サイン＋少しの3倍音）を、まん中に −9dB。ゆっくり消える（のばすと重さが残る）
    sub_ph = np.pi * f * t + rng.uniform(0, 6.28); sub = (np.sin(sub_ph) + 0.12 * np.sin(3 * sub_ph)) * np.exp(-t / 0.5)
    k2 = 10 ** (-9 / 20) * (np.abs(np.stack([L, R], 1)).max() + 1e-12) / 1.12
    L += sub * k2; R += sub * k2
    # 深み: 体の部分（250〜700Hz）を少し持ち上げ、軽くあたためる（なめらかに歪ませる）。左右に短い反射（11ms・17ms・−13dB）で奥行き
    y_ = np.stack([L, R], 1); y_ = peq(y_, 420, 0.8, 2.5); y_ = y_ / (np.abs(y_).max() + 1e-12); y_ = np.tanh(1.4 * y_) / np.tanh(1.4)
    d1, d2 = int(0.011 * SR), int(0.017 * SR); g_ = 10 ** (-13 / 20)
    L = y_[:, 0].copy(); R = y_[:, 1].copy(); L[d2:] += y_[:-d2, 1] * g_; R[d1:] += y_[:-d1, 0] * g_
    env = np.minimum(1, t / 0.002) * (0.35 + 0.65 * np.exp(-t / 0.07)) * np.exp(-t / 0.3)   # 2026-12-20 人間「これハギレよく」→ 立ち上がり 15→2ms・出だしのあとすぐ少し下がる（はじめは 200ms で −4.5dB）
    return filt(np.stack([L, R], 1), "highpass", 150) * env[:, None]

def pulse_glide(m, sec=3.0):
    """2026-12-20 人間「リードこれはこれで良いけど。違うんだよなー。とりあえず残して。でさらにこれを改良」→ 358 kfbPulseGlide（353 は残す）。
    参考1のリードと 353 を同じ高さ・同じ速さで並べて見くらべたら、ちがいは:
      ・参考は、1音1音が次の音と重なってなめらかにつながる（音が長く残り、線が切れない）。353 は1音ずつ切れて「ポツポツ」
      ・参考は、出だしに「カチッ」がない（立ち上がり 約35ms のやわらかい入り）。353 はハンマーと急な立ち上がりで、出だしが毎回はじける
      ・参考は、基音より下に音がない。353 は 1オクターブ下の重さの層がある
    → 音の形（倍音の並び＝ほぼ矩形波を急なローパス・出だしだけ少し明るい）は 353 と同じにして、立ち上がりをやわらかく（25ms）、
      大きさはほとんど減らさず、離したあと 0.45 秒残す（となりの音と重なる）。きらめきは うすく長く残す。下の層とハンマーはなし"""
    n = int(sec * SR); t = np.arange(n) / SR; f = hz(m); d = 0.485
    floor = 0.25 * np.exp(-t / 0.06); cut = f * (2.6 + 1.4 * np.exp(-t / 0.08))
    L = np.zeros(n); R = np.zeros(n)
    for det, pan in ((-6, 0.2), (6, 0.8)):
        ph = 2 * np.pi * f * 2 ** (det / 1200) * t + rng.uniform(0, 6.28); k = 1
        while k * f < 16000 and k < 60:
            g = np.maximum(1 / np.sqrt(1 + (k * f / cut) ** 12), floor)
            v = abs(np.sin(np.pi * k * d)) / k * g * np.sin(k * ph); L += v * (1 - pan); R += v * pan; k += 1
        o = 10 ** (-14 / 20) * np.sin(2 * ph) * np.exp(-t / 0.08); L += o * (1 - pan); R += o * pan
        for mul, lvl, dc, pn in ((4, -22, 0.6, 0.15 if pan < 0.5 else 0.85), (6, -28, 0.45, 0.85 if pan < 0.5 else 0.15)):
            gl = 10 ** (lvl / 20) * np.sin(mul * ph + rng.uniform(0, 6.28)) * np.exp(-t / dc) * (mul * f < 15000); L += gl * (1 - pn); R += gl * pn
    env = np.minimum(1, t / 0.025) ** 1.5 * np.exp(-t / 1.6)
    return filt(np.stack([L, R], 1), "highpass", 180) * env[:, None]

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
    ONLY = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
    kick_keys = list(range(24, 63, 2)); low_keys = list(range(24, 67, 3)); lead_keys = list(range(36, 100, 3))
    for name, prog, fn, keys, sus, sec, rel in (("hard-kick", 345, hard_kick, kick_keys, False, 0.8, 0.06),
                                                ("punch-kick", 346, punch_kick, kick_keys, False, 0.42, 0.05),
                                                ("sharp-kick", 354, sharp_kick, kick_keys, False, 0.6, 0.04),
                                                ("tail-bass", 347, tail_bass, low_keys, True, 3.0, 0.12),
                                                ("hard-lead", 348, hard_lead, lead_keys, True, 4.0, 0.35),
                                                ("anthem-saw", 349, anthem_saw, lead_keys, True, 5.0, 0.7),
                                                ("dark-wide", 351, dark_wide, list(range(33, 85, 3)), True, 4.0, 0.3),
                                                ("tri-lead", 352, tri_lead, list(range(43, 97, 3)), True, 4.0, 0.25),
                                                ("pulse-pluck", 353, pulse_pluck, list(range(55, 106, 3)), False, 2.5, 0.035),
                                                ("saw-keys", 357, saw_keys, list(range(36, 97, 3)), True, 3.0, 0.25),
                                                ("pulse-glide", 358, pulse_glide, list(range(55, 106, 3)), True, 3.0, 0.45)):
        if ONLY and name not in ONLY: continue
        d, lines = build_keyed(name, fn, keys, sus, sec)
        if demo: continue
        sfz = os.path.join(d, name + ".sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
        print(name, run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, f"kfb-{name}", "--program", str(prog), "--seconds", f"{sec + 0.1:.2f}", "--rr", "1", "--q", "7",
                         "--release", str(rel), "--fade", "0.03" if sus else "0.02", "--stereo"] + (["--loop"] if sus else [])))
    if ONLY and "hard-fx" not in ONLY: sys.exit(0)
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
