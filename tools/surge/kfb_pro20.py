# プロがよく使う Kawaii future bass の音 20種（番号 279〜298）を数式で作る（2026-12-15）
#   人間「プロが良く使うようなkawaiiフューチャーベースの音20種類ぐらい作って欲しいな…」
#   市販の Kawaii future bass 向けプリセット集（Serum）のよくある分け方（和音・プラック・ベル／鍵盤・リード・ベース・パッド・FX）にそって、
#   ジャンルの定番の作り方を一から合成した（既存のプリセットや録音は使っていない）。
#   決まり: クラップの音・「ポコポコ」・シンセのフルートやオカリナの音・ビブラート（ゴムが伸びる音）は入れない。高い所はとがらせない。
#   響き（空間系の FX）は焼きこまず、曲の中で付ける。
#   使い方: python3 tools/surge/kfb_pro20.py [名前 ...]   → assets-src/soundfont/extra/kfb-pro-<名前>.sf3 と /tmp/kfbm/pro20/demo-<名前>.wav
import os, sys, subprocess
import numpy as np, soundfile as sf
from scipy.signal import lfilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sample as SM

SR = 44100; ROOT = SM.ROOT; WORK = "/tmp/kfbm/pro20"; os.makedirs(WORK, exist_ok=True)
rng = np.random.default_rng(1215279)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def bq(x, kind, f, q):
    f = min(max(f, 20), SR * 0.45); w = 2 * np.pi * f / SR; a = np.sin(w) / (2 * q); c = np.cos(w); a0 = 1 + a
    if kind == "lp": b = [(1 - c) / 2, 1 - c, (1 - c) / 2]
    elif kind == "hp": b = [(1 + c) / 2, -(1 + c), (1 + c) / 2]
    else: b = [a, 0, -a]
    return lfilter(np.array(b) / a0, [1, -2 * c / a0, (1 - a) / a0], x)
def tv_lp(x, fc_curve, q=0.8, blocks=64):
    """時間で動くローパス（ブロックごとに係数をかえる・状態はつなぐ）"""
    from scipy.signal import lfilter_zi
    out = np.empty_like(x); n = len(x); step = max(1, n // blocks); zi = None
    for s in range(0, n, step):
        f = float(np.clip(fc_curve[min(s, n - 1)], 30, SR * 0.45)); w = 2 * np.pi * f / SR; a = np.sin(w) / (2 * q); c = np.cos(w); a0 = 1 + a
        b = np.array([(1 - c) / 2, 1 - c, (1 - c) / 2]) / a0; aa = np.array([1, -2 * c / a0, (1 - a) / a0])
        if zi is None: zi = lfilter_zi(b, aa) * x[0]
        out[s:s + step], zi = lfilter(b, aa, x[s:s + step], zi=zi)
    return out
def additive(f_curve, n, shape="saw", maxh=60, phase=None):
    """帯域を制限した波形（加算合成）。f_curve は時間ごとの基音"""
    ph0 = 2 * np.pi * np.cumsum(f_curve) / SR; y = np.zeros(n); fmax = float(np.max(f_curve)); K = int(min(maxh, 15000 / fmax))
    p = rng.uniform(0, 6.28) if phase is None else phase
    for k in range(1, K + 1):
        if shape == "saw": a = 1 / k
        elif shape == "square": a = (1 / k) if k % 2 else 0
        elif shape == "tri": a = ((-1) ** ((k - 1) // 2)) / (k * k) if k % 2 else 0
        else: a = 1.0 if k == 1 else 0
        if a: y += a * np.sin(k * (ph0 + p))
    return y
def supersaw(f, n, voices=7, spread=18, shape="saw", maxh=48):
    L = np.zeros(n); R = np.zeros(n)
    for i in range(voices):
        d = (i - (voices - 1) / 2) / ((voices - 1) / 2 or 1) * spread; pan = 0.5 + 0.45 * (i - (voices - 1) / 2) / ((voices - 1) / 2 or 1)
        y = additive(np.full(n, f * 2 ** (d / 1200)), n, shape, maxh)
        L += y * (1 - pan); R += y * pan
    return np.stack([L, R], 1) / voices
def env_adsr(n, a=0.005, d=0.2, s=0.7, curve=1.0):
    t = np.arange(n) / SR; e = np.where(t < a, t / max(a, 1e-4), s + (1 - s) * np.exp(-(t - a) / max(d, 1e-4)))
    return e ** curve
def fm(f, n, ratio, index, idx_decay, car_decay, a=0.002):
    t = np.arange(n) / SR; I = index * np.exp(-t / idx_decay)
    y = np.sin(2 * np.pi * f * t + I * np.sin(2 * np.pi * f * ratio * t))
    return y * np.minimum(1, t / a) * np.exp(-t / car_decay)
def st(y, spread_ms=6):
    if y.ndim == 2: return y
    k = int(spread_ms / 1000 * SR); return np.stack([y, np.concatenate([np.zeros(k), y[:-k]]) * 0.97], 1)
def soft(y, drive=1.2): return np.tanh(y * drive) / np.tanh(drive)
def formant_filter(x, vowel):
    F = {"a": ((800, 80, 1.0), (1150, 90, 0.5), (2900, 120, 0.25)), "o": ((450, 70, 1.0), (800, 80, 0.4), (2830, 100, 0.15)),
         "e": ((400, 60, 1.0), (2000, 90, 0.45), (2600, 100, 0.3)), "u": ((325, 50, 1.0), (700, 60, 0.3), (2530, 100, 0.1))}[vowel]
    return sum(bq(x, "bp", f, f / bw) * g for f, bw, g in F)

# ===== 20種 =====（名前・番号・説明・長さ・のばす音か・作る関数）
def p_supersaw(m, n):        # 1 広いスーパーソーの和音: 7本ユニゾン・上を丸めたローパス・ほんの少し飽和
    f = hz(m); y = supersaw(f, n, 7, 22); y = np.stack([bq(y[:, c], "lp", min(f * 10, 9000), 0.7) for c in (0, 1)], 1)
    return soft(y * env_adsr(n, 0.01, 0.6, 0.85)[:, None] * 2.2)
def p_stab(m, n):            # 2 のこぎり＋矩形のスタブ和音（短く切る「ジャッ」）: フィルターが一瞬開いて閉じる
    f = hz(m); y = supersaw(f, n, 5, 14) + 0.6 * supersaw(f, n, 3, 8, "square"); t = np.arange(n) / SR
    fc = f * (2 + 14 * np.exp(-t / 0.08)); y = np.stack([tv_lp(y[:, c], fc, 1.2) for c in (0, 1)], 1)
    return soft(y * env_adsr(n, 0.003, 0.18, 0.0)[:, None] * 2.0)
def p_wobble(m, n):          # 3 うねる和音: ローパスの位置がゆっくり上下（4Hz）。ワブルの柔らかい版
    f = hz(m); y = supersaw(f, n, 5, 16); t = np.arange(n) / SR; fc = f * (2.5 + 5.5 * (0.5 + 0.5 * np.sin(2 * np.pi * 4 * t - np.pi / 2)))
    y = np.stack([tv_lp(y[:, c], fc, 3.0, blocks=400) for c in (0, 1)], 1); return soft(y * env_adsr(n, 0.01, 0.4, 0.9)[:, None] * 2.0)
def p_vowelchord(m, n):      # 4 母音の和音: のこぎり波を「あ」→「お」の口の形に通す（声のような和音）
    f = hz(m); t = np.arange(n) / SR; y = supersaw(f, n, 3, 10).mean(1) * 3
    a = formant_filter(y, "a"); o = formant_filter(y, "o"); w = np.clip(t / 0.6, 0, 1); z = a * (1 - w) + o * w
    return st(soft(z / (np.abs(z).max() + 1e-9) * env_adsr(n, 0.02, 0.5, 0.85) * 1.6), 9)
def p_chipchord(m, n):       # 5 チップチューンの和音: 細い矩形波（25%）を少しだけビットを落とす
    f = hz(m); t = np.arange(n) / SR; ph = (f * t) % 1; y = np.where(ph < 0.25, 1.0, -0.33)
    y = bq(y, "lp", min(f * 12, 11000), 0.7); y = np.round(y * 24) / 24
    return st(y * env_adsr(n, 0.003, 0.3, 0.6) * 0.7, 4)
def p_sawpluck(m, n):        # 6 のこぎり波のプラック: 弾いた瞬間に明るく、すぐ丸くなる（Kawaii の定番）
    f = hz(m); y = supersaw(f, n, 3, 12); t = np.arange(n) / SR; fc = f * (1.2 + 18 * np.exp(-t / 0.06))
    y = np.stack([tv_lp(y[:, c], fc, 1.0) for c in (0, 1)], 1); return y * env_adsr(n, 0.002, 0.22, 0.0)[:, None] * 2.4
def p_glasspluck(m, n):      # 7 ガラスの FM プラック: 3.5倍の変調で、頭だけきらっと
    f = hz(m); y = fm(f, n, 3.5, 2.2, 0.08, 0.35) + 0.4 * fm(f * 2, n, 1.0, 0.8, 0.05, 0.2); return st(y * 0.8, 5)
def p_tripluck(m, n):        # 8 三角波のプラック（柔らかい・木のよう）
    f = hz(m); y = additive(np.full(n, f), n, "tri", 30) + 0.3 * np.sin(2 * np.pi * f * 2 * np.arange(n) / SR)
    return st(y * env_adsr(n, 0.002, 0.28, 0.0) * 1.2, 5)
def p_mallet(m, n):          # 9 シンセのマリンバ: 正弦波＋4倍の倍音を短く（たたく木の頭）
    f = hz(m); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.45) + 0.35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t / 0.05) + 0.15 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t / 0.012)
    return st(y * np.minimum(1, t / 0.0015) * 0.8, 4)
def p_celeste(m, n):         # 10 チェレスタのようなベル: FM（比 7）を長めに、2本で少し広げる
    f = hz(m); y = fm(f, n, 7.0, 1.6, 0.25, 1.1) + 0.5 * fm(f * 2.001, n, 3.0, 0.6, 0.2, 0.7); return st(y * 0.7, 8)
def p_xylo(m, n):            # 11 おもちゃの木琴: 正弦波と、少しずれた3倍の倍音を短く
    f = hz(m); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 3.02 * t) * np.exp(-t / 0.08)) * np.exp(-t / 0.3) * np.minimum(1, t / 0.001)
    return st(y * 0.8, 3)
def p_ep(m, n):              # 12 Kawaii のエレピ: FM のエレピ（比 1）＋頭の金属の当たり（比 14）
    f = hz(m); y = fm(f, n, 1.0, 1.8, 0.4, 1.4) + 0.25 * fm(f, n, 14.0, 1.0, 0.02, 0.05); return st(y * 0.8, 7)
def p_sawlead(m, n):         # 13 明るいのこぎり波のリード: 3本ユニゾン・中域を少し前に（ビブラートなし）
    f = hz(m); y = supersaw(f, n, 3, 9); y = np.stack([bq(bq(y[:, c], "lp", min(f * 8, 8000), 0.8), "bp", 1500, 0.8) * 0.4 + bq(y[:, c], "lp", min(f * 8, 8000), 0.8) for c in (0, 1)], 1)
    return soft(y * env_adsr(n, 0.008, 0.3, 0.85)[:, None] * 2.0)
def p_squarelead(m, n):      # 14 チップの矩形波リード: 50% の矩形を少し丸めて（耳が痛くならない）
    f = hz(m); y = additive(np.full(n, f), n, "square", 40); y = bq(y, "lp", min(f * 9, 9000), 0.7)
    return st(y * env_adsr(n, 0.004, 0.25, 0.85) * 0.9, 3)
def p_voxlead(m, n):         # 15 声のようなリード: のこぎり波を「え」の口の形に（Kawaii の「歌う」シンセ）
    f = hz(m); y = additive(np.full(n, f), n, "saw", 60); z = formant_filter(y, "e") + 0.3 * y
    return st(soft(z / (np.abs(z).max() + 1e-9) * env_adsr(n, 0.015, 0.3, 0.9) * 1.4), 6)
def p_pwmlead(m, n):         # 16 パルス幅が動くリード: 2つののこぎり波をずらして引く（PWM）。ゆっくり幅が変わる
    f = hz(m); t = np.arange(n) / SR; a = additive(np.full(n, f), n, "saw", 50, 0.0)
    off = 0.15 + 0.2 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.7 * t)); ph = 2 * np.pi * f * t
    b = sum(np.sin(k * (ph + 2 * np.pi * off)) / k for k in range(1, int(min(50, 15000 / f)) + 1)); y = bq(a - b, "lp", min(f * 8, 8500), 0.7)
    return st(y * env_adsr(n, 0.006, 0.3, 0.85) * 0.7, 5)
def p_sub(m, n):             # 17 サブベース: 正弦波＋ほんの少しの2倍（小さいスピーカーでも聞こえる）
    f = hz(m); t = np.arange(n) / SR; y = np.sin(2 * np.pi * f * t) + 0.12 * np.sin(4 * np.pi * f * t)
    y = y * np.minimum(1, t / 0.004); return np.stack([y, y], 1) * 0.8
def p_growl(m, n):           # 18 うなるベース（中低域）: のこぎり波を「お」→「あ」に動かし、飽和させる
    f = hz(m); t = np.arange(n) / SR; y = additive(np.full(n, f), n, "saw", 80); w = 0.5 + 0.5 * np.sin(2 * np.pi * 2.0 * t - np.pi / 2)
    z = formant_filter(y, "o") * (1 - w) + formant_filter(y, "a") * w + 0.5 * np.sin(2 * np.pi * f * t)
    z = soft(z / (np.abs(z).max() + 1e-9) * 2.2); return np.stack([z, z], 1) * env_adsr(n, 0.005, 0.3, 0.9)[:, None] * 0.8
def p_airpad(m, n):          # 19 空気のパッド: ゆっくり立ち上がるスーパーソー＋息のノイズを薄く
    f = hz(m); y = supersaw(f, n, 7, 14); y = np.stack([bq(y[:, c], "lp", min(f * 5, 5000), 0.7) for c in (0, 1)], 1)
    nz = np.stack([bq(rng.normal(0, 1, n), "bp", min(f * 4, 8000), 2) for _ in (0, 1)], 1) * 0.06
    return (y + nz) * env_adsr(n, 0.6, 1.0, 1.0)[:, None] * 1.6
def p_sweep(m, n):           # 20 上がっていくきらめき（ライザー）: ノイズの共鳴が鍵の高さから2オクターブ上へ
    f = hz(m); t = np.arange(n) / SR; prog = t / (n / SR); fc = f * 2 ** (2 * prog)
    y = np.stack([tv_lp(rng.normal(0, 1, n), fc, 6.0, blocks=300) for _ in (0, 1)], 1); return y * (prog ** 1.5)[:, None] * 0.6

PATCHES = [
    ("supersaw", 279, "kfbProSupersaw", "広いスーパーソーの和音", p_supersaw, 2.6, True),
    ("stab", 280, "kfbProStab", "のこぎり＋矩形のスタブ和音（短く切る）", p_stab, 1.0, False),
    ("wobble", 281, "kfbProWobble", "うねる和音（ローパスがゆっくり上下）", p_wobble, 2.6, True),
    ("vowelchord", 282, "kfbProVowelChord", "母音の和音（あ→お）", p_vowelchord, 2.6, True),
    ("chipchord", 283, "kfbProChipChord", "チップチューンの和音（細い矩形・少しローファイ）", p_chipchord, 1.6, True),
    ("sawpluck", 284, "kfbProSawPluck", "のこぎり波のプラック", p_sawpluck, 1.0, False),
    ("glasspluck", 285, "kfbProGlassPluck", "ガラスの FM プラック", p_glasspluck, 1.4, False),
    ("tripluck", 286, "kfbProTriPluck", "三角波のプラック（柔らかい）", p_tripluck, 1.2, False),
    ("mallet", 287, "kfbProMallet", "シンセのマリンバ", p_mallet, 1.6, False),
    ("celeste", 288, "kfbProCeleste", "チェレスタのようなベル", p_celeste, 2.6, False),
    ("xylo", 289, "kfbProXylo", "おもちゃの木琴", p_xylo, 1.2, False),
    ("ep", 290, "kfbProEP", "Kawaii のエレピ（FM）", p_ep, 2.6, False),
    ("sawlead", 291, "kfbProSawLead", "明るいのこぎり波のリード", p_sawlead, 2.4, True),
    ("squarelead", 292, "kfbProSquareLead", "チップの矩形波リード", p_squarelead, 2.4, True),
    ("voxlead", 293, "kfbProVoxLead", "声のようなリード（え）", p_voxlead, 2.4, True),
    ("pwmlead", 294, "kfbProPwmLead", "パルス幅が動くリード", p_pwmlead, 2.4, True),
    ("sub", 295, "kfbProSub", "サブベース", p_sub, 2.4, True),
    ("growl", 296, "kfbProGrowl", "うなるベース（中低域）", p_growl, 2.4, True),
    ("airpad", 297, "kfbProAirPad", "空気のパッド", p_airpad, 4.0, True),
    ("sweep", 298, "kfbProSweep", "上がっていくきらめき（ライザー・2秒）", p_sweep, 2.0, False),
]

def build(name, prog, fn, secs, sustain):
    keys = list(range(24 if name in ("sub", "growl") else 36, 100, 4)); lines = []
    if name in ("sub", "growl"): keys = [k for k in keys if k <= 72]
    for k in keys:
        n = int(secs * SR); x = fn(k, n)
        x = x - x.mean(0)
        if sustain:
            a, b = int(secs * 0.45 * SR), int(secs * 0.95 * SR)
            ls, le, c = SM.find_loop(x, a, b, int(secs * 0.3 * SR)); x = SM.crossfade_loop(x, ls, le, int(0.08 * SR)); x = x[:le + 2205]
        hf = int(0.02 * SR)
        if not sustain: x[-hf:] *= np.linspace(1, 0, hf)[:, None]
        x = x / (np.abs(x).max() + 1e-12) * 0.8
        f = f"{name}_{k}.wav"; sf.write(os.path.join(WORK, f), x.astype(np.float32), SR, subtype="FLOAT")
        lo = 0 if k == keys[0] else k - 2; hi = 127 if k == keys[-1] else k + 1
        lines.append(f"<region> sample={f} pitch_keycenter={k} lokey={lo} hikey={hi}" + (f" loop_mode=loop_continuous loop_start={ls} loop_end={le}" if sustain else ""))
    sfz = os.path.join(WORK, name + ".sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
    o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, f"kfb-pro-{name}", "--program", str(prog), "--seconds", f"{secs + 0.1:.2f}", "--rr", "1", "--q", "5",
                        "--release", "0.35" if sustain else "0.25", "--fade", "0.02", "--stereo"] + (["--loop"] if sustain else []), cwd=ROOT, capture_output=True, text=True)
    for k in keys: os.remove(os.path.join(WORK, f"{name}_{k}.wav"))
    print(name, (o.stdout.strip().splitlines() or [""])[-1][-90:], o.stderr.strip()[-200:])

if __name__ == "__main__":
    want = set(sys.argv[1:])
    for name, prog, key, label, fn, secs, sus in PATCHES:
        if want and name not in want: continue
        build(name, prog, fn, secs, sus)
