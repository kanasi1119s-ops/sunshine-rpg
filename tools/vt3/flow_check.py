#!/usr/bin/env python3
# 曲の流れ（いつ静かで、いつ大きいか・いつ太鼓が入るか）が、これまでの曲と似ていないかの確かめ
# （2026-12-28 人間「とくに曲の流れは似たり寄ったりを感じる」）。similar_check.py は旋律・ベース・音色をくらべる。こちらは、できあがった音そのものから、流れだけをくらべる。
# 使い方:
#   python3 tools/vt3/flow_check.py <曲.flac・mp3>                       … できた曲を、これまでの曲とくらべる
#   python3 tools/vt3/flow_check.py --plan "幕8:3 六本16:4d 節8:7D ..."    … 書く前の表をくらべる。名前＋小節数:強さ（0〜10）。d＝太鼓が少し、D＝太鼓ぜんぶ、書かない＝太鼓なし
#   python3 tools/vt3/flow_check.py --index                              … 索引（assets-src/ai-songs/flow-index.json）に、新しい曲を足す
# くらべ方: 曲の長さを64等分して、①大きさ ②低い音（120Hz より下）③高い音（5kHz より上。ほとんどがシンバルと声）の、曲の中での上がり下がりを、点ごとにくらべる。数字は「ちがい」（dB）で、小さいほど似ている
import sys, os, re, json, glob, subprocess, signal
hasattr(signal, "SIGPIPE") and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
import numpy as np
SR, N, P = 22050, 2048, 64
HERE = os.path.dirname(os.path.abspath(__file__)); IDX = os.path.join(HERE, "../../assets-src/ai-songs/flow-index.json"); OUT = os.environ.get("SONGS", "/mnt/user-data/outputs/vt3/all")
SKIP = re.compile(r"BGM|bgm|-md|インスタ|秒|ためし|見本|カラオケ|オフ|ドラムだけ|ギターだけ|-c\d|テスト|くらべ|はじめの|（前）|（後）|試し|サビ")

def curve(f):
    """音のファイル → {"dur": 秒, "L"・"lo"・"hi": 64点の dB（曲の中でいちばん大きい所を 0 とする）}"""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32); n = len(x) // N
    if n < P * 4: return None
    p = np.abs(np.fft.rfft(x[:n * N].reshape(n, N) * np.hanning(N), axis=1)) ** 2; fr = np.fft.rfftfreq(N, 1 / SR); w = 1 / (1 + (90 / np.maximum(fr, 1)) ** 4) * (1 + .6 * (fr > 1500))
    B = {"L": (p * w).sum(1), "lo": p[:, fr < 120].sum(1), "hi": p[:, (fr > 5000) & (fr < 10000)].sum(1)}; e = np.linspace(0, n, P + 1).astype(int); o = {"dur": round(len(x) / SR, 1)}
    for k, v in B.items():
        d = 10 * np.log10(np.array([v[a:max(b, a + 1)].mean() for a, b in zip(e, e[1:])]) + 1e-9); o[k] = [round(float(q), 1) for q in np.clip(d - np.percentile(d, 95), -24, 3)]
    return o

def plan(t):
    """表 → 同じ形の線。強さ10＝0dB・1つ下がるごとに約 1.8dB"""
    L, lo, hi = [], [], []
    for w in t.split():
        m = re.match(r"(.*?)(\d+):(\d+(?:\.\d+)?)([dD]?)$", w); assert m, f"書き方: 名前＋小節数:強さ → {w}"; b, v = int(m[2]), float(m[3]); a = -(10 - v) * 1.8
        L += [a] * b; lo += [a if m[4] == "D" else a - 4 if m[4] else a - 12] * b; hi += [a if m[4] == "D" else a - 4 if m[4] else a - 11] * b
    e = np.linspace(0, len(L), P + 1); f = lambda v: [float(np.interp((x + y) / 2 - .5, range(len(v)), v)) for x, y in zip(e, e[1:])]
    o = {"L": f(L), "lo": f(lo), "hi": f(hi)}; return {k: [max(-24, q - max(v)) for q in v] for k, v in o.items()}

def dist(a, b): return float(np.sqrt(np.mean([1.0 * np.mean((np.array(a["L"]) - b["L"]) ** 2), .35 * np.mean((np.array(a["lo"]) - b["lo"]) ** 2), .35 * np.mean((np.array(a["hi"]) - b["hi"]) ** 2)])))
def pic(c, n=64): v = np.array(c["L"]); return "".join("▁▂▃▄▅▆▇█"[int(np.clip((q + 14) / 14 * 7.99, 0, 7))] for q in v[:: P // n])
def key(n): return re.sub(r"[（(].*?[）)]|\s*最新版|\s*プロ音源|[\s_]*v\d+\w*$", "", n).strip() or n
def index(sec=500):
    """曲ごとに、いちばん新しいファイルだけを読む。25曲ごとに書きこむので、途中で止まっても続きから足せる"""
    import time; t0 = time.time(); I = json.load(open(IDX, encoding="utf-8")) if os.path.exists(IDX) else {}; F = {}
    for f in glob.glob(OUT + "/*.mp3"):
        n = os.path.basename(f)[:-4]
        if SKIP.search(n) or (re.match(r"^[\x00-\x7f]+$", n) and "-" in n): continue
        k = key(n); t = os.path.getmtime(f)
        if k not in F or t > F[k][0]: F[k] = (t, f, n)
    todo = sorted((v[0], k, v[1], v[2]) for k, v in F.items() if k not in I or I[k]["t"] < v[0])[::-1]; save = lambda: json.dump(I, open(IDX, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("曲", len(F), "・これから読む", len(todo), flush=True)
    for i, (t, k, f, n) in enumerate(todo):
        if time.time() - t0 > sec: break
        c = curve(f); I[k] = {"t": t, **c} if c and 100 < c["dur"] < 480 else {"t": t, "dur": 0}
        if i % 25 == 24: save()
    save(); print("索引", sum(v["dur"] > 0 for v in I.values()), "曲"); return I

def main():
    if sys.argv[1] == "--index": index(); return 0
    I = json.load(open(IDX, encoding="utf-8")); c = plan(sys.argv[2]) if sys.argv[1] == "--plan" else curve(sys.argv[1]); me = "" if sys.argv[1] == "--plan" else key(os.path.basename(sys.argv[1]).rsplit(".", 1)[0])
    R = sorted((dist(c, v), k, v) for k, v in I.items() if k != me and v["dur"]); print("この曲      ", pic(c))
    for d, k, v in R[:6]: print(f"ちがい {d:4.1f}dB {pic(v)} {k}（{int(v['dur'] // 60)}:{int(v['dur'] % 60):02d}）{'  ← 流れが似ている' if d < LIM else ''}")
    L = np.array(c["L"]); m = np.convolve(L, np.ones(4) / 4, "valid"); i = 9 + int(np.argmin(m[9:54])); q = (i + 2) / 64; w = np.median(L) - m[i] > 1.5 and .6 <= q < .8
    print(f"いちばん静かな所: 曲の {q * 100:.0f}% の所{'  ← これまでの曲の約半分が、ここ（60〜79%）で静かになる。別の場所に置く' if w else ''}")
    n = sum(d < LIM for d, *_ in R) + w; print(f"目安: いちばん近い曲とのちがいが {LIM}dB 以上。{'→ 流れを変える' if n else '→ 目安どおり'}"); return int(n > 0)
LIM = 2.6
if __name__ == "__main__": sys.exit(main())
