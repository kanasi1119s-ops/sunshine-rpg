#!/usr/bin/env python3
"""旋律が、これまでの曲と似ていないかを調べる（音の高さの動きだけ。調を変えても見つかる）
  python3 tools/neo/similar.py assets-src/ai-songs/_gen/nd_01_liar_in_bloom.py [ほかの台本…] [--min 9]
  これまでの曲: assets-src/ai-songs の下の JSON の旋律と、台本（.py）の中の "A4 D5 B4 …" の並びの、ぜんぶ
  出るもの: 同じ動きが長く続く所（同じ音の連打だけの所は数えない）。9音より長いものは、旋律を変える"""
import re, sys, glob, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); G = ROOT + "/assets-src/ai-songs"
PC = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11); NOTE = re.compile(r"^([A-G])([#b]?)(-?\d)")
def midi(t): m = NOTE.match(t); return None if not m else PC[m[1]] + (m[2] == "#") - (m[2] == "b") + 12 * (int(m[3]) + 1)
def phrases(path):
    """台本や JSON から、音の並びを取り出す"""
    o = []
    if path.endswith(".json"):
        try: s = json.load(open(path))
        except Exception: return o
        for p in (s.get("parts", []) if isinstance(s, dict) else []):
            if isinstance(p, dict) and isinstance(p.get("notes"), str) and re.search("メロ|リード|旋律|歌|ハモ|主役|ソロ", str(p.get("role", ""))): o.append([m for m in (midi(t) for t in p["notes"].split()) if m is not None])
    else:
        for q in re.findall(r'"([^"\n]{8,})"', open(path, encoding="utf-8", errors="ignore").read()):
            k = q.split()
            if len(k) >= 4 and sum(bool(NOTE.match(t)) for t in k) >= .7 * len(k) and all(len(t) < 14 for t in k): o.append([m for m in (midi(t) for t in k) if m is not None])
        for ln in open(path, encoding="utf-8", errors="ignore"):      # (拍, 長さ, "C5", "つ") と書いた台本
            k = re.findall(r'\(\s*[\d.]+\s*,\s*[\d.]+\s*,\s*"([A-G][#b]?\d)"\s*,\s*"[ぁ-んー]+"', ln)
            if len(k) >= 5: o.append([midi(t) for t in k])
        for q in re.findall(r'"([^"\n]{12,})"', open(path, encoding="utf-8", errors="ignore").read()):      # "う/D#5/3 み/A#4/3 …"（かな/音/長さ）と書いた台本
            k = re.findall(r"[ぁ-んー]{1,2}/([A-G][#b]?\d)/[\d.]+", q)
            if len(k) >= 5: o.append([midi(t) for t in k])
    return [x for x in o if len(x) >= 5]
def grams(P, n):
    for i, x in enumerate(P):
        d = [b - a for a, b in zip(x, x[1:])]
        for j in range(len(d) - n + 1): yield tuple(d[j:j + n]), i, j
if __name__ == "__main__":
    A = sys.argv[1:]; mn = int(A[A.index("--min") + 1]) if "--min" in A else 9; F_ = [a for a in A if a.endswith(".py")]; n = mn - 1
    past = [p for p in glob.glob(G + "/**/*.json", recursive=True) + glob.glob(G + "/_gen/**/*.py", recursive=True) if os.path.basename(p) not in {os.path.basename(f) for f in F_}]; DB = {}
    for p in past:
        for g, i, j in grams(phrases(p), n):
            if sum(v != 0 for v in g) >= .5 * n: DB.setdefault(g, set()).add(os.path.basename(p))
    print(f"くらべた相手: {len(past)}個のファイル、{len(DB)}通りの動き（{mn}音の並び）")
    M = {f: phrases(f) for f in F_}
    for f in F_:
        hit = {}
        for g, i, j in grams(M[f], n):
            if g in DB: hit.setdefault(i, []).append((j, DB[g]))
            for f2 in F_:
                if f2 != f and any(g == h for h, _, _ in grams(M[f2], n)) and sum(v != 0 for v in g) >= .5 * n: hit.setdefault(i, []).append((j, {"（今回）" + os.path.basename(f2)}))
        print(os.path.basename(f), "句", len(M[f]), "似ている所", len(hit))
        for i, h in hit.items(): print("   句", i + 1, "音", h[0][0] + 1, "から", len(h) + n, "音:", ", ".join(sorted(set().union(*(q for _, q in h))))[:200])
