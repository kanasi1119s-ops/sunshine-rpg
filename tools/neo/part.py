#!/usr/bin/env python3
"""長い曲（full.py を使う台本）の一部で、音を1つずつ抜いて、点をくらべる
  HF_HOME=/tmp/hf WIN=74-78 python3 tools/neo/part.py nd_02f_stay_red          … ぜんぶの音を、1つずつ抜く
  HF_HOME=/tmp/hf WIN=74-78 python3 tools/neo/part.py nd_02f_stay_red stab glow … その音だけ
  +0.1 より大きく上がる音は、直すか、小さくする"""
import sys, os, importlib, time; mod, only = sys.argv[1], sys.argv[2:]; sys.argv = ["x"]; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H_, "../../assets-src/ai-songs/_gen"), H_]
M = importlib.import_module(mod); from voice import *; import torch; from audiobox_aesthetics.infer import initialize_predictor
P_ = initialize_predictor(); s = M.s; t0 = time.time(); V = M.voices(); M.band(V); T0 = {k: v for k, v in s.T.items() if np.abs(v).max() > 1e-6}
def score(y):
    n = int(6 * SR); R = []
    for i in range(0, max(1, len(y) - n + 1), int(2 * SR)): R.append({"path": torch.from_numpy(y[i:i + n].T.copy()), "sample_rate": SR})
    o = P_.forward(R); return np.mean([q["PQ"] for q in o]), np.mean([q["CE"] for q in o])
def go(skip=None): s.T = {k: v.copy() for k, v in T0.items() if k != skip}; y, _ = M.mixdown(V, "/tmp/part.flac", log=lambda *k: None); return score(y)
b = go(); print(f"そのまま PQ {b[0]:.2f} CE {b[1]:.2f}  （{len(s.T)}・{round(time.time() - t0)}秒）", flush=True); R = []
for k in only or sorted(T0): c = go(k); R.append((c[0] - b[0] + (c[1] - b[1]) * .5, k, c[0] - b[0], c[1] - b[1]))
for _, k, a, c in sorted(R, reverse=True): print(f"  {k:<8}なし PQ {a:+.2f} CE {c:+.2f}", flush=True)
