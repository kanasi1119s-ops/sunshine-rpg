#!/usr/bin/env python3
"""歌の音が、伴奏の音と半音でぶつかっていないかを、音から調べる（0.15秒より長い音だけ）
  python3 tools/neo/clash.py nd_04_storm_in_a_bottle      （台本の名前。voices・band・mixdown(V, 出力, log) を持つ台本）
  出るもの: 小節・16分の番号・言葉・音名・長さ・そのとき鳴っている伴奏の音の、強い順
  9の和音・長7度の色（ト の和音の 嬰ヘ など）も出る。0.3秒より長い音と、メロディの決めの音を、先に直す"""
import sys, os, importlib, re; mod = sys.argv[1]; sys.argv = ["x"]; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H_, "../../assets-src/ai-songs/_gen"), H_]
import voice as Vm; from voice import *
REC = []; _sing = Teto.sing
def sing(self, N, total, kind="clear", mode="", seed=1, **o):
    if total > 20 and mode == "": REC.append([(float(a), float(d), (n2m(p) if isinstance(p, str) else float(p)), w) for a, d, p, w, *f in N])
    return _sing(self, N, total, kind, mode, seed, **o)
Teto.sing = sing
M_ = importlib.import_module(mod); V = M_.voices(); M_.band(V); y, M, vo = M_.mixdown(V, "/tmp/clash.flac", log=lambda *k: None)
B = mono(y).astype(np.float64) - 0; vo_ = mono(vo); g = np.dot(B[:len(vo_)], vo_) / np.dot(vo_, vo_); mus = sum(mono(x) for k, x in M.items() if not re.search("kick|heel|sole|snare|bolt|rain|hat|tick|shaker|grit|soil|stem|pollen|car|jing|thunder|wind|boom", k)); NM = "C C# D Eb E F F# G Ab A Bb B".split(); s = M_.s; tune = getattr(M_, "TUNE", 0.0)
N = sorted({(round(a, 3), round(d, 3), p, w) for a, d, p, w in REC[0]}); out = []
for a, d, p, w in N:
    if d < .15: continue
    i, j = int((a + .02) * SR), int((a + min(d, .6)) * SR); x = mus[i:j] * np.hanning(j - i); X = np.abs(np.fft.rfft(x, 65536)) ** 2; f = np.fft.rfftfreq(65536, 1 / SR); E = np.zeros(12)
    for m in range(45, 92):
        fc = 440 * 2 ** ((m + tune - 69) / 12); k = (f > fc * 2 ** (-.4 / 12)) & (f < fc * 2 ** (.4 / 12)); E[m % 12] += X[k].sum() * (1 if m < 80 else .6)
    E /= E.sum() + 1e-12; pc = round(p - tune) % 12; nb = max(E[(pc + 1) % 12], E[(pc - 1) % 12]); own = E[pc]
    if nb > .2 and own < .06:
        b = 0
        while s.t(b + 1) <= a + 1e-3: b += 1
        top = np.argsort(E)[::-1][:4]; out.append(f"{b}小節 {(a - s.t(b)) / (s.t(b, 1) - s.t(b)):.1f} 「{w}」{NM[pc]} {d:.2f}秒  伴奏: " + " ".join(f"{NM[k]}{E[k] * 100:.0f}" for k in top))
print(mod, "音", len(N), "ぶつかり", len(out)); print("\n".join(out))
