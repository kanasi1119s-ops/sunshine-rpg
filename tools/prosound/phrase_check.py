#!/usr/bin/env python3
"""歌の句の作りを測る。書き出す前に、必ず通す（2026-12-28 人間「曲のレベル低すぎ」のあとに作った）
使い方: python3 tools/prosound/phrase_check.py 台本.py（songkit の歌入りの曲） または 曲.json（作曲ソフトの歌入りの楽譜）
合格の目安（ほめられた曲 = 深夜ラジオのペンネーム・眠れない辞書・光の川 と、だめだった曲 = ポリグラフ・毒見 を、同じはかり方でくらべて決めた。0.24秒より長い休みで、句を分ける）:
  句の長さ     まん中の値が 1.9 秒以上（ほめられた曲 2.7〜5.2 秒。だめだった曲 1.2〜1.4 秒）
  小節をまたぐ句 60% 以上（ほめられた曲 76〜100%。だめだった曲 23〜34%）
参考（合格・不合格には使わない）: 入る位置（同じ所に集まりすぎると単調）・同じ音のくり返し（旭さんの打ち込みの旋律は 30% ほど）・5半音以上の跳び（旭さんは 20% ほど）
数字は入口。最後は耳で確かめる。"""
import json, re, sys, os, collections, numpy as np
P = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def voc(js, which=0):
    o = []; t = 0.0
    for k in js["vocals"][which]["notes"].split():
        q = k.split(":"); m = re.match(r"([A-G])([#b]?)(-?\d)", q[0]); L = float(re.match(r"[\d.]+", q[1])[0])
        if m: o.append((round(t, 3), L, P[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]] + 12 * (int(m[3]) + 1), q[2] if len(q) > 2 else ""))
        t += L
    return o
def measure(N, bpm):
    N = sorted(N); Ph = [[N[0]]]
    for a, b in zip(N, N[1:]): Ph.append([b]) if (b[0] - (a[0] + a[1])) * 60 / bpm >= .24 else Ph[-1].append(b)
    st = collections.Counter(round((p[0][0] % 4) * 4) / 4 % 4 for p in Ph); L = [p[-1][0] + p[-1][1] - p[0][0] for p in Ph]; iv = [abs(b[2] - a[2]) for a, b in zip(N, N[1:])]
    return dict(句=len(Ph), 句の秒=float(np.median(L) * 60 / bpm), またぐ=float(np.mean([int(p[0][0] // 4) != int((p[-1][0] + p[-1][1] - .01) // 4) for p in Ph])), 入り=[(a, n / len(Ph)) for a, n in st.most_common(3)], 同じ音=float(np.mean([i == 0 for i in iv])), 跳び=float(np.mean([i >= 5 for i in iv])))
def report(name, N, bpm):
    m = measure(N, bpm); W = []
    if m["句の秒"] < 1.9: W.append("句が短い（ぶつ切りに聞こえる）")
    if m["またぐ"] < .6: W.append("句が、小節の中で終わりすぎる")
    print(f"{name}: 句 {m['句']}・句の長さ {m['句の秒']:.1f}秒・小節をまたぐ句 {m['またぐ']:.0%}・入る位置 {' '.join(f'{a:g}拍 {n:.0%}' for a, n in m['入り'])}・同じ音 {m['同じ音']:.0%}・跳び {m['跳び']:.0%}"); print("  ○ 目安どおり" if not W else "  × " + "／".join(W)); return not W
if __name__ == "__main__":
    ok = True; F = sys.argv[1:]
    for f in F:
        if f.endswith(".json"): J = json.load(open(f)); ok &= report(os.path.basename(f), voc(J), J["bpm"]); continue
        import importlib.util, io, contextlib; sys.argv = ["x"]; sys.path.insert(0, os.path.dirname(os.path.abspath(f))); sp = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(sp)
        with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(m)
        ok &= report(os.path.basename(f), list(m.VOX["vx"].N[m.VOX.get("main", "voc")]), m.s.bpm)
    sys.exit(0 if ok else 1)
