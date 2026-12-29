#!/usr/bin/env python3
"""伴奏のリズムが、8分音符ばかりになっていないかを数える道具（2026-12-29 23:23 人間「8分音符以外も使ってる？」への対策）
  python3 tools/neo/rhythm.py s5_01_band [ほかのバンドの台本…]      … songkit の Song（s）を持つ台本
  見る所: 8分が 50% をこえるパート・裏の16分で始まる音が 15% より少ないパートに「→」を付ける。歌は tools/neo/melo.py で数える
  例（スペルミス）: 直す前は ベース 8分77%・裏の16分 0%、直した後は 8分33%・裏の16分 33%"""
import sys, os, importlib, collections
H = os.path.dirname(os.path.abspath(__file__)); G = os.path.join(H, "../../assets-src/ai-songs/_gen"); sys.path[:0] = [H, G]
A = sys.argv[1:]; sys.argv = ["x"]
for f in A:
    s = importlib.import_module(os.path.basename(f).replace(".py", "")).s; print(f"== {f}（{s.bpm}）")
    for k in s.P:
        ev = s.events(k); ev = [e for v in ev.values() for e in v] if isinstance(ev, dict) else ev
        if len(ev) < 40: continue
        T = sorted({round((e[0] - s.t0) / s.b * 4) for e in ev}); g = [b - a for a, b in zip(T, T[1:]) if b - a <= 16]
        if not g: continue
        c = collections.Counter(min(x, 5) for x in g); n = len(g); p = lambda i: 100 * c[i] / n; off = 100 * sum(q % 2 for q in T) / len(T)
        w = [m for m, x in (("8分が多い", p(2) > 50), ("16分の裏の音が少ない", off < 15)) if x]; print(f"  {k:5s} 音{len(T):5d}  16分{p(1):3.0f}% 8分{p(2):3.0f}% 付点{p(3):3.0f}% 4分{p(4):3.0f}% 長い{p(5):3.0f}%  裏の16分{off:3.0f}%" + ("  → " + "・".join(w) if w else ""))
