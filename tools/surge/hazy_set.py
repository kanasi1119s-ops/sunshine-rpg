# 2つで1組の音源を数式で作り、作曲ソフトの音源にする（2026-12-15）
#   kfbHazySinePluck（番号 274）: ぼやけたサインのプラック
#   kfbVelocityFallPad（番号 275）: 音程が落ちるパッド
#   人間が「学習ページ」のチャットで作らせた2つの音（「これセットで使うようにして」）を、こちらの作曲ソフトにも入れる。
#   2026-12-15 人間が試聴の録音2本（空間FXあり）を「音源素材」として渡した。録音そのものは使わず、同じ作り方（下）で一から合成し、
#   録音とくらべて音の明るさ・消え方・落ち方をそろえた。番号はあちらと同じ 274・275。
#   プラック: サイン波＋1オクターブ下のサイン波。左右に少しずらした2本。弾いた瞬間に立ち上がり、0.35秒ほどで消える。0.19秒ごとに音程がゆっくり揺れる。
#   パッド: 弾くと7半音上から始まり、1秒かけて本来の高さまで落ちる。柔らかいサイン系の音を4本重ね、押している間は伸び続ける（ループ）。
#   使い方: python3 tools/surge/hazy_set.py [--demo-only]   → assets-src/soundfont/extra/kfb-hazy-sine-pluck.sf3・kfb-velocity-fall-pad.sf3・見本 /tmp/kfbm/demo/
#   曲の台本では hazy_lib.hazy_set(S) で、2つを空間系の FX（残響＋広がり）と一緒に作る（片方だけ・FX なしでは使わない）。
import os, sys, subprocess
import numpy as np, soundfile as sf

SR = 44100; ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = "/tmp/kfbm/hazy"; os.makedirs(WORK, exist_ok=True); os.makedirs("/tmp/kfbm/demo", exist_ok=True)
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)

def pluck(m, sec=1.4):
    n = int(sec * SR); t = np.arange(n) / SR; f = hz(m)
    wob = 1 + (2 ** (8 / 1200) - 1) * np.sin(2 * np.pi * t / 0.19 * 0.5) * np.minimum(1, t / 0.08)   # 0.19秒ごとの山と谷で、ゆっくり揺れる（±8セント）
    env = np.minimum(1, t / 0.0025) * np.exp(-t / 0.115)                                             # 0.35秒で約 -26dB
    out = []
    for det, dl in ((-7, 0), (7, 0.004)):                                                           # 左右に少しずらした2本
        fr = f * 2 ** (det / 1200) * wob; ph = 2 * np.pi * np.cumsum(fr) / SR
        y = np.sin(ph) + 0.42 * np.sin(ph * 0.5) + 0.06 * np.sin(ph * 2) * np.exp(-t / 0.05)      # 体＋1オクターブ下＋ほんの少しの頭の明るさ
        y = y * env; k = int(dl * SR); y = np.concatenate([np.zeros(k), y[:n - k]]); out.append(y)
    st = np.stack(out, 1); return st / np.abs(st).max() * 0.8

LOOP = (2.0, 4.0)                                                                                     # 伸ばす所（2秒）。音の高さを 0.5Hz 刻みにそろえ、ループのつなぎ目で切れないようにする
def fallpad(m, sec=4.2):
    n = int(sec * SR); t = np.arange(n) / SR; f_true = hz(m)
    f = round(f_true * 2) / 2; cents = 1200 * np.log2(f_true / f)                                    # 刻みに丸めたずれは、音源の tune で直す
    fall = 7 * np.exp(-t / 0.28) * (t < 1.0) + 7 * np.exp(-1 / 0.28) * np.clip(1 - (t - 1) / 0.05, 0, 1) * (t >= 1.0)   # 7半音上 → 1秒でもとの高さへ
    env = np.minimum(1, t / 0.12) ** 1.5
    layers = ((0.0, 1.0, 1), (0.5, 0.9, 1), (-0.5, 0.15, 2), (0.0, 0.12, 0.5))                         # （ずらし Hz, 大きさ, 倍音）: 2本の体・1オクターブ上・1オクターブ下
    L = np.zeros(n); R = np.zeros(n)
    for j, (dhz, a, mult) in enumerate(layers):
        fr = (f * mult + dhz) * 2 ** (fall / 12); ph = 2 * np.pi * np.cumsum(fr) / SR + j * 1.1
        y = (np.sin(ph) + 0.08 * np.sin(3 * ph)) * a                                                  # 柔らかい三角寄りのサイン
        pan = (-0.5, 0.5, -0.25, 0.25)[j]; L += y * (1 - pan) / 2 * 2; R += y * (1 + pan) / 2 * 2
    st = np.stack([L, R], 1) * env[:, None]; return st / np.abs(st).max() * 0.7, cents

KEYS = list(range(36, 97, 3))                                                                         # C2〜C7 を3半音ごと

def main(demo_only=False):
    pl, pd = [], []
    for k in KEYS:
        a = pluck(k); fa = f"pluck_{k}.wav"; sf.write(os.path.join(WORK, fa), a.astype(np.float32), SR, subtype="FLOAT")
        lo, hi = (0 if k == KEYS[0] else k - 1), (127 if k == KEYS[-1] else k + 1)
        pl.append(f"<region> sample={fa} pitch_keycenter={k} lokey={lo} hikey={hi}")
        b, c = fallpad(k); fb = f"pad_{k}.wav"; sf.write(os.path.join(WORK, fb), b.astype(np.float32), SR, subtype="FLOAT")
        pd.append(f"<region> sample={fb} pitch_keycenter={k} lokey={lo} hikey={hi} tune={c:.2f} loop_mode=loop_continuous loop_start={int(LOOP[0] * SR)} loop_end={int(LOOP[1] * SR)}")
    # 見本: プラックは16分の分散和音、パッドは和音を4拍ずつ（Am7・Fmaj7・C・G の形）
    bpm = 100; q = 60 / bpm; prog = [(57, 60, 64, 67), (53, 57, 60, 64), (48, 52, 55, 60), (55, 59, 62, 67)]
    tot = int((len(prog) * 4 * q + 3) * SR); dp = np.zeros((tot, 2)); dd = np.zeros((tot, 2))
    for ci, ch in enumerate(prog):
        for s in range(16):
            mm = ch[(0, 1, 2, 3, 2, 1)[s % 6]] + 12; x = pluck(mm); i = int((ci * 4 + s / 4) * q * SR); j = min(tot, i + len(x)); dp[i:j] += x[:j - i] * 0.5
        for mm in ch:
            x, _ = fallpad(mm); i = int(ci * 4 * q * SR); ln = int(4 * q * SR); x = x[:ln] * np.minimum(1, (ln - np.arange(ln)) / (0.15 * SR))[:, None]; dd[i:i + ln] += x * 0.3
    sf.write("/tmp/kfbm/demo/hazy-sine-pluck.wav", dp / np.abs(dp).max() * 0.8, SR); sf.write("/tmp/kfbm/demo/velocity-fall-pad.wav", dd / np.abs(dd).max() * 0.8, SR)
    if demo_only: return
    for name, lines, prog_no, secs, extra in (("kfb-hazy-sine-pluck", pl, 274, 1.4, []), ("kfb-velocity-fall-pad", pd, 275, 4.2, ["--loop"])):
        sfz = os.path.join(WORK, name + ".sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
        o = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, name, "--program", str(prog_no), "--seconds", f"{secs:.2f}", "--rr", "1", "--q", "7",
                            "--release", "0.25" if prog_no == 274 else "0.9", "--fade", "0.1", "--stereo"] + extra, cwd=ROOT, capture_output=True, text=True)
        print(name, (o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:])

if __name__ == "__main__": main("--demo-only" in sys.argv)
