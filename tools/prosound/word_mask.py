#!/usr/bin/env python3
"""歌の言葉の頭（子音）を、伴奏のどのパートがかくしているかを調べる（2027-01-01「Blinker」で作った）
使い方: python3 tools/prosound/word_mask.py 台本.py 場面[,場面] [いくつ見せるか]
  歌の子音は、拍の 0.02〜0.11 秒前に鳴る。その時間の 2〜9kHz を、歌と伴奏でくらべて、歌のほうが小さい順に、かくしているパートの名前といっしょに出す
  見方: 大事な言葉（サビの言葉・曲名にあたる言葉）の t・k・p・s が 0dB より小さければ、伴奏のほうを、その前の16分音符1つだけ空ける（歌を大きくするより、よく聞こえる）。w・m・n・母音で始まる言葉は、もともと高い音が少ないので、マイナスでもよい"""
import sys, os, io, contextlib, importlib.util, numpy as np; from scipy import signal
def main():
    A = sys.argv[1:]; sys.argv = ["x"]; sys.path.insert(0, os.path.dirname(os.path.abspath(A[0]))); sp = importlib.util.spec_from_file_location("m", A[0]); m = importlib.util.module_from_spec(sp)
    with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(m)
    import songrun as R; G = vars(m); s, SR = m.s, 44100; bp = signal.butter(4, [2000, 9000], "band", fs=SR, output="sos"); top = int(A[2]) if len(A) > 2 else 20; N = sorted(m.VOX["vx"].N[m.VOX.get("main", "voc")]); E = lambda x, i, j: 10 * np.log10((x[i:j] ** 2).mean() + 1e-12); q = lambda t: None
    for n in A[1].split(","):
        a = m.AT[n]; z = a + dict(m.SC)[n]; C = m.cfg(True); M = R.Mixer(s, m.AT, m.SC, C, R.kicks(G), log=q, seg=(max(0, a - 1) * 4, (z + 1) * 4)); M.G = G; F = {p: signal.sosfiltfilt(bp, M.run([p]).mean(1)) for p in R.parts_on(G, n, C)}; B = M.run(None); B = R.edits(G, M, B) if G.get("EDIT") else B; V = signal.sosfiltfilt(bp, R.voice(G, M, B, q).mean(1)); B = signal.sosfiltfilt(bp, B.mean(1)); O = []
        for t, d, p, w in N:
            if not a * 4 - .01 <= t < z * 4 or w in ("~", "ー"): continue
            c = M.smp(t); i, j = c - int(.11 * SR), c + int(.02 * SR)
            if i >= 0: b = E(B, i, j); O.append((E(V, i, j) - b, t, w, sorted(((E(F[k], i, j) - b, k) for k in F), reverse=True)[:3]))
        O.sort(); print(f"== {n}（まん中の値 {np.median([o[0] for o in O]):+.1f}dB）")
        for v, t, w, K in O[:top]: print(f"  {v:+5.1f}dB 小節{int(t // 4) - a + 1} 拍{t % 4 + 1:.2f} {w:<12} かくす音: {' '.join(f'{k}{e:+.0f}' for e, k in K)}")
if __name__ == "__main__": main()
