#!/usr/bin/env python3
"""歌の旋律が、のっぺりしていないかを数える道具（2026-12-29。「メロディどうにかならないか」「8分音符ばかり」への対策）
  python3 tools/neo/melo.py s3_01_suichu_hanabi [ほかの台本…]     … 歌の音の並び（(秒, 長さ, 音, かな, …)）を、台本から読んで数える
  くらべる相手は「夜明けの窓口」（人間がほめた曲）: 16分 40%・8分 47%・同じ形の小節が少ない（56小節で42種類）・同じ音の連打 25%
  TX(s, 小節, "う/D#5/3 み/A#4/3 R2 そ/F#4/1/! …") … 音の長さ（16分いくつ分）を、1音ずつ書く。R2 は休み。4つめは歌い方のしるし"""
import sys, os, re, math, collections, importlib
H = os.path.dirname(os.path.abspath(__file__)); G = os.path.join(H, "../../assets-src/ai-songs/_gen"); sys.path[:0] = [H, G]
NN = "C C# D D# E F F# G G# A A# B".split()
def num(p): m = re.match(r"([A-G])([#b]?)(-?\d)$", p); return NN.index(m[1]) + (m[2] == "#") - (m[2] == "b") + 12 * (int(m[3]) + 1)
def TX(s, bar, txt, up=0):
    q = s.b / 4; p = 0.0; o = []
    for w in txt.replace("|", " ").split():
        if w[0] == "R": p += float(w[1:]); continue
        k, n, d, *f = w.split("/"); d = float(d); o.append((s.t(bar, p), d * q * .97, num(n) + up, k, f[0] if f else "")); p += d
    assert min(p % 16, 16 - p % 16) < .02, (bar, p, txt); return o      # 3連符（2.667 など）も書ける
def TXq(s, q0, txt, up=0):
    """曲の頭から数えて q0 番めの16分から書く（小節の線とずれていく句のため）"""
    q = s.b / 4; p = 0.0; o = []
    for w in txt.replace("|", " ").split():
        if w[0] == "R": p += float(w[1:]); continue
        k, n, d, *f = w.split("/"); d = float(d); o.append((s.t(0, q0 + p), d * q * .97, num(n) + up, k, f[0] if f else "")); p += d
    return o
def count(name, N, log=print):
    N = sorted(set(N)); g = [round((b[0] - a[0]) * 4) for a, b in zip(N, N[1:])]; iv = [b[1] - a[1] for a, b, w in zip(N, N[1:], g) if w <= 8]; g = [w for w in g if w <= 16]; c = collections.Counter(min(w, 9) for w in g); n = len(g)
    B = collections.defaultdict(list); [B[int(t // 4)].append(round((t % 4) * 4)) for t, _ in N]; pat = {tuple(v) for v in B.values()}; pc = lambda k: 100 * c[k] / n
    r = dict(s16=pc(1), s8=pc(2), dot=pc(3), kinds=100 * len(pat) / len(B), leap=100 * sum(abs(v) >= 4 for v in iv) / len(iv), same=100 * sum(v == 0 for v in iv) / len(iv))
    bad = [w for w, x in (("8分音符が多すぎる（60% まで）", r["s8"] > 60), ("小節のリズムの種類が少ない（45% から）", r["kinds"] < 45), ("跳ぶ音が少ない（10% から）", r["leap"] < 10)) if x]
    log(f"{name:16s} 音{len(N):4d}  16分{r['s16']:3.0f}% 8分{r['s8']:3.0f}% 付点{r['dot']:3.0f}%  小節の形 {len(pat)}/{len(B)}（{r['kinds']:.0f}%）  跳び{r['leap']:3.0f}% 同じ音{r['same']:3.0f}%  {'→ ' + '・'.join(bad) if bad else '→ よし'}"); return r
def notes(M):
    s = M.s; ev = [e for k, v in vars(M).items() if isinstance(v, list) and v and isinstance(v[0], tuple) and len(v[0]) >= 4 and isinstance(v[0][3], str) and re.fullmatch("[ぁ-んァ-ヶ]{1,2}", v[0][3]) for e in v]; return {(round((e[0] - s.head) / s.b * 4) / 4, round(e[2])) for e in ev}
if __name__ == "__main__":
    A = sys.argv[1:]; sys.argv = ["x"]
    for a in A: count(a[:16], notes(importlib.import_module(a.replace(".py", ""))))
