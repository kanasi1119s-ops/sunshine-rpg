#!/usr/bin/env python3
# 作った音が「音ごと・録音ごとに大きさがばらつかないか」を確かめる（2026-12-16）。
#   組み立てと同じ乱数・同じ大きさのそろえ方で1音ずつ作り、鳴りはじめ（0.03〜0.35秒）の大きさを測る。
#   「録音の差」＝同じ鍵・同じ段の2通りの録音の差（0 に近いほどよい。大きいと、同じ音を続けて弾いたとき大きさがそろわない）。
#   「鍵の幅」＝段の中で、鍵による大きさの幅。
# 使い方: python3 tools/surge/check_even.py live|kawaii|kawaii2 [名前…]
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import live_ten as T
which = sys.argv[1]
if which == "kawaii": import kawaii_ten
if which == "kawaii2": import kawaii_ten2
SR = T.SR
for name in (sys.argv[2:] or list(T.SPEC)):
    program, fn, keys_, vels, loop, release, secs = T.SPEC[name]; ks = [keys_[int(round(i))] for i in np.linspace(0, len(keys_) - 1, 5)]; out = []
    for li in range(len(vels)):
        gdb = T.GDB[li] if len(vels) == 3 else [1.5, 0.0][li]; lv = []
        for k in ks:
            r = []
            for take in (0, 1):
                x = fn(k, li, np.random.default_rng(program * 1000 + k * 13 + li * 101 + take * 7))
                if loop: x = T.finish(x, gdb, T.RMS.get(name, 0.16))[0]
                elif name in T.BODY: r_, t0, t1 = T.BODY[name]; x = x * (r_ / (np.sqrt((x[int(t0 * SR):int(t1 * SR)] ** 2).mean()) + 1e-9)) * 10 ** (gdb / 20)
                else: x = T.norm(x) * 0.7 * 10 ** (gdb / 20)
                m = x.mean(1)[int(.03 * SR):int(.35 * SR)]; r.append(20 * np.log10(np.sqrt((m ** 2).mean()) + 1e-9))
            lv.append(r)
        lv = np.array(lv); out.append(f"録音の差 {np.abs(lv[:, 0] - lv[:, 1]).max():4.1f} 鍵の幅 {lv.mean(1).max() - lv.mean(1).min():4.1f} 平均 {lv.mean():5.1f}dB")
    print(f"{name:11s}", " | ".join(out), flush=True)
