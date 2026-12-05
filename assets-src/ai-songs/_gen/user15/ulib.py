# 人間の打ち込み（作曲ソフトの AI ソング形式）を読む道具。2026-12-05 人間「全部曲にしてみて」「聴けるように旋律を整えてアレンジも入れて」
import json, re
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def midi_of(n):
    m = re.match(r"([A-G])(#|b)?(-?\d)", n); return 12 * (int(m[3]) + 1) + PC[m[1]] + {"#": 1, "b": -1, None: 0}[m[2]]
def nm(m): return f"{NAMES[m % 12]}{m // 12 - 1}"
def events(notes):
    """"B4:0.17%35 R:1" → [(拍, 長さ, midi か 'x', 強さ)]"""
    t = 0.0; out = []
    for tok in notes.split():
        p = tok.split(":")
        mm = re.match(r"([0-9.]+)", p[1]); L = float(mm[1]) if mm else 0.0
        if p[0] != "R":
            v = re.search(r"%(\d+)", tok); vel = int(v[1]) if v else 100
            out.append((t, L, p[0] if p[0] == "x" else midi_of(p[0]), vel))
        t += L
    return out
def load(path):
    j = json.load(open(path)); parts = []
    for p in j["parts"]: parts.append(dict(role=p.get("role", ""), inst=p.get("instrument") or p.get("patch"), ev=events(p.get("notes", ""))))
    return j, parts


# ---------------- 旋律を整える（人間「聴けるように旋律を整えて」2026-12-05）----------------
def clean_melody(ev, key_pcs, q=0.25, min_len=0.12, lo=None, hi=None, keep_pcs=()):
    """打ち込み（録音から起こした音）の旋律を、聴ける形に整える。
    ① 短すぎる音（min_len 拍未満）はとなりにまとめる ② 前後から大きく外れた一瞬の音はオクターブを直すか消す
    ③ 調から外れた短い音は、前後と半音のゆれでなければ近い調の音へ ④ 16分の升目にそろえ、重なりを切る（1音ずつ）"""
    ns = [[t, L, m, v] for t, L, m, v in ev if m != "x"]
    ns.sort(key=lambda x: x[0])
    out = []
    for k, x in enumerate(ns):
        t, L, m, v = x
        if L < min_len:
            if out and t - (out[-1][0] + out[-1][1]) < 0.3: out[-1][1] = max(out[-1][1], t + L - out[-1][0])
            continue
        pr = out[-1][2] if out else None; nx = ns[k + 1][2] if k + 1 < len(ns) else None
        if pr is not None and nx is not None and abs(m - pr) >= 9 and abs(m - nx) >= 9:
            if abs(m - 12 - pr) <= 4: m -= 12
            elif abs(m + 12 - pr) <= 4: m += 12
            else: continue
        if lo is not None:
            while m < lo: m += 12
        if hi is not None:
            while m > hi: m -= 12
        if m % 12 not in key_pcs and m % 12 not in keep_pcs and L < 0.75:
            if not (pr is not None and abs(m - pr) == 1 and nx is not None and abs(nx - m) == 1 and (nx - m) == (m - pr)):   # 半音で通りぬける音は残す
                up, dn = m + 1, m - 1
                m = up if (up % 12 in key_pcs and (nx is None or nx >= m)) or dn % 12 not in key_pcs else dn
        out.append([t, L, m, v])
    res = []
    for t, L, m, v in out:
        a = round(t / q) * q; e = round((t + L) / q) * q
        if e <= a: e = a + q
        if res and a <= res[-1][0]: continue
        if res and res[-1][0] + res[-1][1] > a: res[-1][1] = a - res[-1][0]
        if res and res[-1][2] == m and a - (res[-1][0] + res[-1][1]) < 1e-6 and res[-1][1] < 0.5: res[-1][1] = e - res[-1][0]; continue   # 同じ高さの細かい連打は1音に
        res.append([a, e - a, m, v])
    return res
def bars_of(notes, b0, nb, shift=0, beats=4):
    """整えた音の列から、b0 小節めから nb 小節ぶんを、作曲ソフトの小節の書き方（"B4:0.5 R:1 ..."）にする。小節をまたぐ音は切る"""
    out = []; pcs_list = []
    for b in range(b0, b0 + nb):
        s0, s1 = b * beats, (b + 1) * beats; t = s0; tk = []; pcs = {}
        for a, L, m, v in notes:
            e = a + L
            if e <= s0 or a >= s1: continue
            a2, e2 = max(a, s0), min(e, s1)
            if a2 > t + 1e-6: tk.append(f"R:{a2 - t:g}")
            d = e2 - a2; mk = "!" if v >= 112 else ("," if v < 70 else "")
            tk.append(f"{nm(m + shift)}:{d:g}{mk}" + ("_" if d >= 1.5 and not mk else "")); t = e2
            pcs[(m + shift) % 12] = pcs.get((m + shift) % 12, 0) + d * (1.6 if a2 % 1 == 0 else 1.0)
        if t < s1 - 1e-6: tk.append(f"R:{s1 - t:g}")
        out.append(" ".join(tk)); pcs_list.append(pcs)
    return out, pcs_list
def pitch_profile(parts_ev, b0, nb, beats=4):
    """伴奏（ギター・ベースなど）の小節ごとの音の重み（和音を選ぶ手がかり）"""
    res = []
    for b in range(b0, b0 + nb):
        s0, s1 = b * beats, (b + 1) * beats; pcs = {}
        for ev in parts_ev:
            for t, L, m, v in ev:
                if m == "x" or t + L <= s0 or t >= s1: continue
                d = min(t + L, s1) - max(t, s0); pcs[m % 12] = pcs.get(m % 12, 0) + d
        res.append(pcs)
    return res


# ---------------- 和音を選ぶ（旋律と、人間の打ち込んだ伴奏の音から）----------------
Q = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10), "maj7": (0, 4, 7, 11), "maj9": (0, 4, 7, 11, 2), "m9": (0, 3, 7, 10, 2),
     "sus4": (0, 5, 7), "7sus4": (0, 5, 7, 10), "add9": (0, 4, 7, 2), "maj7#11": (0, 4, 7, 11, 6), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9), "sus2": (0, 2, 7)}
PCN = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
def parse(ch):
    m = re.match(r"([A-G][#b]?)(.*)", ch); return PCN[m[1]], m[2]
def tones(ch):
    r, q = parse(ch); return [(r + i) % 12 for i in Q[q]]
def fit(pcs, ch, wcore=1.25, wout=1.6):
    t = tones(ch); core = t[:3]
    return sum(w * (wcore if pc in core else 1.0) for pc, w in pcs.items() if pc in t) - wout * sum(w for pc, w in pcs.items() if pc not in t)
def choose(prof, pal, force=None, hold=0.35, rep=1.6, swing=0.6):
    """小節ごとの音の重み prof から、pal の中の和音を動的計画法で選ぶ（同じ和音の3連続・A↔B の行き来を避ける）"""
    force = force or {}; C = pal; n = len(prof); INF = -1e9
    best = [[INF] * len(C) for _ in range(n)]; back = [[0] * len(C) for _ in range(n)]
    for j, c in enumerate(C): best[0][j] = fit(prof[0], c)
    for i in range(1, n):
        for j, c in enumerate(C):
            for k, c0 in enumerate(C):
                mv = (parse(c)[0] - parse(c0)[0]) % 12
                v = best[i - 1][k] + (0.25 if mv in (5, 7, 2, 10) else 0.0) - (hold if j == k else 0.0)
                if j == k and i >= 2 and back[i - 1][k] == k: v -= rep
                if j != k and i >= 2 and back[i - 1][k] == j: v -= swing
                if v > best[i][j]: best[i][j] = v; back[i][j] = k
            best[i][j] += fit(prof[i], c)
            if i in force and force[i] != c: best[i][j] -= 50
    if 0 in force:
        for j, c in enumerate(C):
            if c != force[0]: best[0][j] -= 50
    j = max(range(len(C)), key=lambda j: best[n - 1][j]); seq = [0] * n
    for i in range(n - 1, -1, -1): seq[i] = C[j]; j = back[i][j]
    for i, c in force.items(): seq[i if i >= 0 else n + i] = c
    return seq
def merge(a, b, wa=1.0, wb=0.6):
    out = {}
    for d, w in ((a, wa), (b, wb)):
        for k, v in d.items(): out[k] = out.get(k, 0) + v * w
    return out
