#!/usr/bin/env python3
"""長い曲（3〜4分）を、少ない記憶（メモリー）で仕上げる道具。一部だけを、全体と同じ大きさで作り直すこともできる
  台本の書き方:  from full import *
    F_ = Full(s, "/tmp/nd2f"); g = F_.sing(T)          … 歌（g(音の並び, seed=1, kind="clear", …)）
    F_.mix(V, out, LV=…, FX=…, RP=…, …)               … 仕上げ
  一部だけ:  WIN=69-83 python3 台本 mix out.flac      … 69〜83小節だけ（先に、全体を1回作っておく。歌も、その所だけ歌う）"""
import os, json, time
from voice import *
import neo
class Full:
    def __init__(s, song, work):
        s.s, s.w = song, work; os.makedirs(work, exist_ok=True); s.f = work + "/mem.json"; w = os.environ.get("WIN"); song.full = song.n / SR; s.win = None
        if w: a, z = [float(v) for v in w.split("-")]; s.win = (a, z); song.o = max(0.0, song.t(a) - .6); song.n = int((min(song.full, song.t(z) + .4) - song.o) * SR); neo.MEM.update(mode="read", d=json.load(open(s.f)))
        else: neo.MEM.update(mode="write", d={})
        s.tot = song.n / SR
    def sing(s, T, **base):
        """句（0.8秒より長いすきまで分ける）ごとに歌わせて、並べる。1つの句を直しても、ほかの句は、前に歌ったものを使う"""
        def g(N, seed=1, kind="clear", **o):
            q = s.s; N = sorted(N, key=lambda n: n[0]); C = []; out = np.zeros((q.n, 2), F)
            for n in N:
                if C and n[0] - max(m[0] + m[1] for m in C[-1][-3:]) < .8: C[-1].append(n)
                else: C.append([n])
            for c in C:
                t0 = c[0][0] - .35; tot = max(m[0] + m[1] for m in c) + .7 - t0; i = int(round((t0 - q.o) * SR))
                if i >= q.n or i + int(tot * SR) <= 0: continue
                x = st(T.sing([(round(a - t0, 5), round(d, 5), p, w, *f) for a, d, p, w, *f in c], round(tot, 5), kind, seed=seed, **{**base, **o})); a, b = max(0, -i), min(len(x), q.n - i); out[i + a:i + b] += x[a:b]
            return out
        return g
    def lv(s, key, x, L):
        """大きさを L にそろえる。おぼえるのは「もとの大きさ」（2026-12-29: 前は倍率をおぼえていて、WIN で一部だけ作る時に、LV を変えても効かなかった）"""
        l = neo.mem("lu_" + key, lambda: float(lufs(x))); return x * (dB(L - l) if l > -69 else 1.0)
    def tracks(s, LV, FX, RP, bus, DLV={}, log=None):
        """音を1つずつ仕上げて、束ねる（束ねたら、もとの音は捨てる）。bus: 名前 → 束の名前。RP: 名前 → [(小節, dB)…]"""
        G = {}; q = s.s; n = q.n
        for k in sorted(q.T):
            x = q.T.pop(k)
            if np.abs(x).max() < 1e-6: continue
            x = s.lv(k, pad(FX.get(k, lambda y: y)(st(x)), n), LV.get(k, -26) + DLV.get(k, 0)); x = x * s.steps(RP[k]) if k in RP else x; b = bus(k); G[b] = G[b] + x if b in G else x.astype(F)
        return G
    def steps(s, P):
        """[(小節, dB)…] を、階段のような音量の線に"""
        q = s.s; t = lambda b: q.t(*b) if isinstance(b, tuple) else q.t(b); return q.ramp([(0, P[0][1])] + [e for (a, v), z in zip(P, [b for b, _ in P[1:]] + [None]) for e in ((t(a) + (.002 if a else 0), v), ((t(z) if z is not None else q.full) - .002, v))])
    def loud(s, vo, mx, spans, log=print):
        q = s.s
        for a, z in spans:
            i, j = int((q.t(a) - q.o) * SR), int((q.t(z) - q.o) * SR)
            if i >= 0 and j <= q.n: log(f"  歌−伴奏 {a}-{z}小節 {lufs(vo[i:j]) - lufs(mx[i:j]):.1f}dB")
    def finish(s, y, out, tone, z=1500, log=print, bal=LIKED, wide=-8.0):
        q = s.s; y = y[:q.n]; y = fade(y, 1 if q.o == 0 else 40, z if q.o + s.tot >= q.full - .01 else 60); y = master(y, -13.5, tone=tone, log=log, bal=bal, wide=wide); sf.write(out, y, SR, subtype="PCM_24")
        if s.win is None: json.dump(neo.MEM["d"], open(s.f, "w"))
        return y
