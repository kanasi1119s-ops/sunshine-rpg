#!/usr/bin/env python3
"""songkit で書いた曲（台本）の、書き出し・確かめをまとめて行う道具。台本の終わりに `import songrun; songrun.main(globals())` と書く
台本が用意するもの: s（Song）・SC [(場面, 小節)]・AT {場面: はじめの小節}・cfg(vocal)（パートごとの混ぜ方）・LOUD {場面: 大きさ LUFS}・KTGT（明るさの手本）・KICKS（キックのあるドラムのパート）
あれば使うもの: fx()（効果音のステムを作る）・VOX（歌: 下の voice）・POST(M, S)（混ぜたあとに足す音）・SHAPE [(拍, dB)…]（手で書く上げ下げ）・BLINK [(拍, 長さの拍)…]（まばたき: その間だけ、余韻もふくめて、ぜんぶの音を消す）・MIXHOOK(M)・EDIT（伴奏を切って編集する。下の edits）・TITLE・LEADS（似た曲さがしに渡す旋律のパート）・BASSES
  python3 台本.py render [パート…]      ステムを作る（変わった所だけ）
  python3 台本.py mix 出力.flac [bgm]    全部を混ぜる（bgm＝歌なし）
  python3 台本.py scenes 曲.flac         場面ごとの点・大きさ・明るさ
  python3 台本.py loo 場面[,場面]        1パートずつ抜いて、点がどう変わるか
  python3 台本.py clash [拍]             半音でぶつかって重なる所
  python3 台本.py json 出力.json         似た曲さがし・記録用の楽譜"""
import sys, os, json, collections, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from dsp import *; import master, songvoc as SV, synth as W; from songmix import Mixer, glue, tone, finish; from songkit import Song, n2m, PC
import re
NN = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
def kicks(G): s = G["s"]; return [(s.sec(max(0, q)), v) for d in G["KICKS"] for q, i, v in s.ev.get(d, ()) if i == "Kick" and v > 60]
def scene(G, b):
    for n, l in G["SC"]:
        if G["AT"][n] * 4 <= b < (G["AT"][n] + l) * 4: return n
    return G["SC"][-1][0] if b > 0 else G["SC"][0][0]
def treated(G, st, **k):
    """音色をととのえた歌（1回作ったら覚えておく）"""
    s = G["s"]; f = s.path(st); t = f"{s.work}/{st}.treated.flac"; key = f"{open(f + '.key').read()}/{sorted(k.items())}/{os.path.getmtime(H + '/songvoc.py')}"
    if not (os.path.exists(t) and os.path.exists(t + ".key") and open(t + ".key").read() == key): x = SV.treat(sf.read(f, dtype="float32", always_2d=True)[0], **k); sf.write(t, x * (.9 / np.abs(x).max()), SR, subtype="PCM_24"); open(t + ".key", "w").write(key)
    return t
def _cut(M, f): x = sf.read(f, start=M.off, frames=M.n, dtype="float32", always_2d=True)[0]; return np.pad(x, ((0, max(0, M.n - len(x))), (0, 0)))[:M.n]
def voice(G, M, B, log=print):
    """歌を、伴奏 B に合わせてのせる。VOX = dict(vx=Vox, main="voc", target={場面: 歌−伴奏 dB, "*": …}, eq={場面: [("pk", 高さ, dB, はば) …]}, back=[(ステム, 本線より何 dB 下, 左右の広がり)], duo=[(ステム, 本線との差 dB（または [(拍, dB)…] で動かす）, 左右, 広がり)]（かけ合いの相手）, deq={ステム: [("hs", 3000, -5) …]}（duo の声の音色）, plate={…}, hall={…}, bright=…, space=歌の間だけ、伴奏の同じ高さを引く dB（4〜8。書かなければ何もしない）, hold=伴奏が消えても歌をこれ以上小さくしない dB, lift=[(はじめの拍, 終わりの拍, dB) …]（大事な言葉だけ上げる）)"""
    X = G["VOX"]; vx = X["vx"]; N = [e for e in vx.N[X.get("main", "voc")] if not M.seg or M.seg[0] <= e[0] < M.seg[1]]; T = X["target"]; tg = lambda b: T.get(scene(G, b), T["*"])
    DS = {"ds": X["ds"]} if "ds" in X else {}; V = _cut(M, treated(G, X.get("main", "voc"), bright=X.get("bright", 0.0), body=X.get("body", 0.0), **DS))      # ds＝サ行をおさえる量（書かなければ、これまでと同じ。0＝おさえない: 英語の歌は、おさえると言葉が消える）
    if not N: return np.zeros_like(B)
    for n, e in X.get("eq", {}).items():      # 場面ごとの、歌の音色（言葉のない「あ」だけの所の、鼻にかかる高さをへらす、など）
        i, j = M.smp(G["AT"][n] * 4), M.smp((G["AT"][n] + dict(G["SC"])[n]) * 4)
        if j - i > SR // 2: k = SR // 100; w = np.ones(j - i, np.float32); w[:k] = np.linspace(0, 1, k); w[-k:] = np.linspace(1, 0, k); V[i:j] += (eq(V[i:j], *[dict(pk=pk, hs=hs, ls=ls, hpf=hpf, lpf=lpf)[q[0]](*q[1:]) for q in e]) - V[i:j]) * w[:, None]
    if X.get("air") is not None: V = SV.air(V, X["air"])      # 歌の、とても高い所のきらめき（書かなければ、これまでと同じ）
    V = V * SV.ride(M, V, B, N, tg, hold=X.get("hold")); L_ = X.get("lift", [])
    if L_:      # 大事な言葉だけ、手で少し上げる [(はじめの拍, 終わりの拍, dB)…]
        X_, Y_ = [], []
        for p, q, d in sorted(L_): X_ += [M.smp(p) - 900, M.smp(p), M.smp(q), M.smp(q) + 900]; Y_ += [0, d, d, 0]
        V = V * (10 ** (np.interp(np.arange(len(V)), np.maximum.accumulate(np.array(X_, float) + np.arange(len(X_)) * 1e-3), Y_) / 20)).astype(np.float32)[:, None]
    PM = X.get("pm", {})      # 歌の左右の場所を、時間で動かす {"voc": [(拍, 左右)…], "vb": […]}（書かなければ、これまでと同じ）
    if X.get("main", "voc") in PM: V = M.panmove(V, PM[X.get("main", "voc")], 1.42)
    wet = V.copy(); out = V.copy()
    for st, off, pan, wide in X.get("duo", ()):      # もう1人の主役（かけ合いの相手など）: 本線と同じように、伴奏に合わせて大きさを動かして、左右のどこかに置く [(ステム, 本線との差 dB, 左右, 広がり)]
        Nd = [e for e in vx.N[st] if not M.seg or M.seg[0] <= e[0] < M.seg[1]]
        if not Nd or not os.path.exists(M.s.path(st)): continue
        y = _cut(M, treated(G, st, bright=X.get("bright", 0.0), body=X.get("body", 0.0), **DS)); y = eq(y, *[dict(pk=pk, hs=hs, ls=ls, hpf=hpf, lpf=lpf)[q[0]](*q[1:]) for q in X["deq"][st]]) if X.get("deq", {}).get(st) else y; of_ = (lambda b, o=off: float(np.interp(b, [q for q, _ in o], [v for _, v in o]))) if isinstance(off, (list, tuple)) else (lambda b, o=off: o); y = y * SV.ride(M, y, B, Nd, lambda b: tg(b) + of_(b), hold=X.get("hold")); y = M.panmove(y, PM[st], 1.42) if st in PM else y * (np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)], np.float32) * 1.4142); y = y * (1 - wide) + SV.double(y, wide * 1.15); out += y; wet += y
    kv = SV.kw(out)
    for st, down, wide in X.get("back", ()):
        if not os.path.exists(M.s.path(st)): continue
        y = _cut(M, treated(G, st, back=True)); ky = SV.kw(y); on = np.abs(y).max(1) > 1e-3
        if on.sum() < SR // 4: continue
        g = 10 ** ((10 * np.log10((kv[on] ** 2).mean() / ((ky[on] ** 2).mean() + 1e-12) + 1e-12) - down) / 20); y = y * g; y = y * (1 - wide) + SV.double(y, wide * 1.15); out += y; wet += y * 1.4
    pl = SV._plate(eq(wet, hpf(260)), 1.7, 32, 420, 8000, 91) * M.auto({n: X.get("plate", {}).get(n, X.get("plate", {}).get("*", -17)) for n, _ in G["SC"]}, ramp=.25)[:, None]; hl = SV._plate(eq(wet, hpf(320)), 3.8, 48, 480, 6800, 92) * M.auto({n: X.get("hall", {}).get(n, X.get("hall", {}).get("*", -24)) for n, _ in G["SC"]}, ramp=.25)[:, None]
    if X.get("wetduck"):      # 歌っている間だけ、歌の響きを引く（dB）。言葉のすき間で、響きが広がる（言葉がはっきりしたまま、空間も残る。書かなければ、これまでと同じ）
        h = 441; r = np.sqrt((out[:len(out) // h * h].mean(1).reshape(-1, h) ** 2).mean(1)); r = np.clip(r / (np.percentile(r[r > 1e-4], 70) if (r > 1e-4).any() else 1), 0, 1) ** .7; c = np.exp(-h / SR / .18); e = 0.0
        for i_ in range(len(r)): e = max(r[i_], e * c); r[i_] = e
        q = (10 ** (-X["wetduck"] * np.interp(np.arange(len(out)), np.arange(len(r)) * h + h // 2, r) / 20)).astype(np.float32)[:, None]; pl = pl * q; hl = hl * q
    if not M.seg: log("歌 − 伴奏", SV.balance(M, out, B, G["SC"], G["AT"], N))
    return out + pl + hl
def blink(G, M, n):
    """まばたき（2026-12-28）: 余韻もふくめて、ぜんぶの音を一瞬だけ消す。はじめ 6ミリ秒で閉じて、終わり 4ミリ秒で開く"""
    if not G.get("BLINK"): return 1.0
    X_, Y_ = [0], [1]
    for b, d in sorted(G["BLINK"]): i, j = M.smp(b), M.smp(b + d); X_ += [i - int(.006 * SR), i, j - int(.004 * SR), j]; Y_ += [1, 0, 0, 1]
    return np.interp(np.arange(n), X_, Y_).astype(np.float32)[:, None]
def edits(G, M, x):
    """できあがった伴奏（歌はのぞく）を、今のダンス曲のように切って編集する（2026-12-29）。EDIT = [(拍, 長さ, "stut", 1つの長さ) その音のかけらを、くり返す / (拍, 長さ, "stop") 回転がおそくなって止まる / (拍, 長さ, "lpf", はじめHz, 終わりHz) こもる・ひらく / (拍, 長さ, "gate", 型) 16分の型で切る（x 鳴らす・. 消す） / (拍, 長さ, "rev") 逆から / (拍, 長さ, "half") 半分の速さ / (拍, 長さ, "frz", 大きさdB, [(秒, "snap"/"heart", dB, 左右, 高さ)…], 前から何秒, 消えるか, 響きを取る拍, ここから先の音は通す拍) 直前の響きが凍る（freeze.py）]"""
    for b, d, k, *a in sorted(G.get("EDIT", ()), key=lambda q: q[0]):
        i, j = M.smp(b), M.smp(b + d); n = j - i
        if n < 200 or j <= i or (M.seg and b < M.seg[0] - 1e-6): continue      # 場面だけを混ぜるとき、前の場面からはみ出した編集は、しない
        z = x[i:j].copy(); f = int(.004 * SR)
        if k == "stut":
            y = np.zeros_like(z); c = 0.0
            while c < d - 1e-6: p, q = M.smp(b + c) - i, min(n, M.smp(b + c + a[0]) - i); w = z[:q - p].copy(); g = min(f, len(w) // 4); w[:g] *= np.linspace(0, 1, g)[:, None]; w[-g:] *= np.linspace(1, 0, g)[:, None]; y[p:p + len(w)] = w; c += a[0]
        elif k == "stop": u = np.arange(n) / n; s_ = np.cumsum((1 - u) ** 1.35); s_ = np.minimum(s_, n - 1); y = np.stack([np.interp(s_, np.arange(n), z[:, c]) for c in (0, 1)], 1).astype(np.float32) * (np.minimum(1, (1 - u) * 4) ** .8)[:, None].astype(np.float32)
        elif k == "rev": y = z[::-1].copy()
        elif k == "frz": import freeze as FZ; y = FZ.frozen(x, M.smp(a[4]) if len(a) > 4 and a[4] is not None else i, n, *a[:4]) + (0 if len(a) < 6 or a[5] is None else z * np.clip((np.arange(n) - M.smp(b + a[5]) + i) / 800, 0, 1)[:, None].astype(np.float32))      # 時間が止まる（2026-12-31）: 直前の響き（5つめに拍を書けば、その拍の直前の響き）を凍らせて、鳴らしつづける。中に、指の音と心臓の音を置ける。6つめ（はじまりからの拍）を書けば、そこから先に書いた音は、凍った中でも聞こえる
        elif k == "half": y = np.stack([np.interp(np.arange(n) * .5, np.arange(n), z[:, c]) for c in (0, 1)], 1).astype(np.float32)
        elif k == "gate":
            P = a[0].replace(" ", ""); g = np.ones(n, np.float32)
            for q, c in enumerate(P):
                if c == ".": g[M.smp(b + q * d / len(P)) - i:M.smp(b + (q + 1) * d / len(P)) - i] = 0
            h = np.hanning(int(.005 * SR)); y = z * np.convolve(g, h / h.sum(), "same")[:, None].astype(np.float32)
        elif k == "lpf":      # いくつかの段に分けて、なめらかにつなぐ
            N = 9; F = np.geomspace(a[0], a[1], N); u = np.linspace(0, N - 1, n); y = np.zeros_like(z); L = max(0, i - 4000); pre = x[L:j]
            for q in range(N): w = np.clip(1 - np.abs(u - q), 0, 1).astype(np.float32); y += eq(pre, lpf(F[q]), lpf(F[q]))[i - L:] * w[:, None] if w.max() > 0 else 0
        else: raise ValueError(k)
        g = min(f, n // 4); w = np.ones(n, np.float32); w[:g] = np.linspace(0, 1, g); w[-g:] = np.linspace(1, 0, g); x[i:j] = z * (1 - w[:, None]) + y * w[:, None]
    return x
def mix(G, vocal=True, seg=None, only=None, C=None, log=print):
    """seg=(はじめの小節, 終わりの小節) なら、そこだけを速く混ぜる"""
    s, SC, AT = G["s"], G["SC"], G["AT"]; bars = sum(l for _, l in SC); V = "VOX" in G and vocal
    if "fx" in G and (not os.path.exists(s.path("fx")) or os.environ.get("FX")): sf.write(s.path("fx"), G["fx"](), SR, subtype="PCM_24"); os.environ.pop("FX", None)
    C = C or G["cfg"](V); pre = max(0, seg[0] - 1) if seg else 0; M = Mixer(s, AT, SC, C, kicks(G), log=log, seg=(pre * 4, min(bars, seg[1] + 1) * 4) if seg else None); M.G = G
    if "MIXHOOK" in G and not seg: G["MIXHOOK"](M)
    S = M.run(only)
    if "POST" in G: S = G["POST"](M, S)
    if G.get("EDIT"): S = edits(G, M, S)
    if V:
        v_ = voice(G, M, S, log)
        if G["VOX"].get("space"): S = SV.space(S, v_, G["VOX"]["space"])      # 歌が鳴っている瞬間だけ、歌と同じ高さの帯を、伴奏から引く（書いた曲だけ）
        S = S + v_
    x = glue(S); tf = s.work + f"/tone{'' if V else '-bgm'}.json"; c = [(p * q) ** .5 for p, q in BANDS]
    if seg:
        x = W.monobass(x, G["MONO"]) if G.get("MONO") else x; T = json.load(open(tf)) if os.path.exists(tf) else [0] * 9; x = eq(x, ls(c[0] * 1.35, T[0], .7), *[pk(c[i], T[i], .9) for i in range(1, 8)], hs(c[8] * .72, T[8], .7)); i, j = M.smp(seg[0] * 4), M.smp(seg[1] * 4); return (x * blink(G, M, len(x)))[i:j]
    LD = G["LOUD"]; W_ = [l for _, l in SC]
    for k in range(2):      # 場面の大きさ: 決めた強さに合わせる（なめらかに）
        L = [master.lufs(x[M.smp(AT[n] * 4):M.smp((AT[n] + l) * 4)]) for n, l in SC]; T_ = [LD[n] for n, _ in SC]; off = np.average([q - w for q, w in zip(L, T_)], weights=W_); g = {n: float(np.clip(w + off - q, -4.5, 4.5)) for (n, _), q, w in zip(SC, L, T_)}; log("場面の上げ下げ", {k_: round(v, 1) for k_, v in g.items() if abs(v) > .15}) if k == 0 else 0; x = x * M.auto(g, ramp=G.get("RAMP", .08))[:, None]
    if G.get("SHAPE"): x = x * (10 ** (np.interp(np.arange(len(x)), [M.smp(b) for b, _ in G["SHAPE"]], [v for _, v in G["SHAPE"]]) / 20)).astype(np.float32)[:, None]      # 拍ごとの、手で書いた上げ下げ [(拍, dB)…]（前奏の、はじめの1音が小さすぎないように など）
    x = W.monobass(x, G["MONO"]) if G.get("MONO") else x      # 低い所をまん中へ（見本と、ほめてもらった曲は、120Hz より下の左右の差が 0.01〜0.07）
    x, dt = tone(x, G["KTGT"], 3.2, .8); x = eq(x, hs(9000, G.get("TOP", -2.0))); json.dump([float(q) for q in dt], open(tf, "w")); log("明るさの直し", np.round(dt, 1)); x, g = finish(x, G.get("LUFS", -13.3), -1.0); x = x * blink(G, M, len(x)); M.table(x) if log is print else 0; log("いちばん下げた量", round(g, 1)); f = int(G.get("FADE", 2.2) * SR); x[-f:] *= (np.cos(np.linspace(0, np.pi / 2, f)) ** 2)[:, None].astype(np.float32)
    z = G.get("END"); x = x[int((s.t0 - .12) * SR):]; return x[:int(z * SR)] if z else x
def span(G, n): s = G["s"]; a = G["AT"][n]; l = dict(G["SC"])[n]; return int((s.sec(a * 4) - s.t0 + .12) * SR), int((s.sec((a + l) * 4) - s.t0 + .12) * SR)
def scenes(G, f):
    from score import score
    x, sr = sf.read(f, dtype="float32", always_2d=True); P, Q, W = [], [], []; print(os.path.basename(f))
    for n, l in G["SC"]:
        a, z = span(G, n); y = x[a:z]; d = score(y, sr); P.append(d["PQ"]); Q.append(d["CE"]); W.append(l); L = ltas(y); print(f"  {n:<7} PQ {d['PQ']:.2f} CE {d['CE']:.2f}  {master.lufs(y):6.1f}LUFS  明るさ {' '.join(f'{v:.0f}' for v in L - L.max())}", flush=True)
    print(f"  場面の平均 PQ {np.average(P, weights=W):.2f} CE {np.average(Q, weights=W):.2f}"); d = score(x, sr); L = ltas(x); print(f"  曲の全部   PQ {d['PQ']:.2f} CE {d['CE']:.2f}  {master.lufs(x):.1f}LUFS 山 {20 * np.log10(np.abs(x).max()):.1f}dB 明るさ {' '.join(f'{v:.0f}' for v in L - L.max())}")
def parts_on(G, n, C):
    s = G["s"]; a, z = G["AT"][n] * 4, (G["AT"][n] + dict(G["SC"])[n]) * 4; return [k for k in C if k[0] != "_" and (k in ("fx",) or k in s.g or any(a - .1 <= e[0] < z for e in s.ev.get(k, ())))]
def loo(G, names, vocal=True):
    from score import score
    q = lambda x: (lambda d: f"PQ {d['PQ']:.2f} CE {d['CE']:.2f}")(score(x, SR))
    for n in names.split(","):
        a = G["AT"][n]; z = a + dict(G["SC"])[n]; C = G["cfg"](vocal and "VOX" in G); x = mix(G, vocal, (a, z), log=lambda *k: None); print(f"== {n} {q(x)} 大きさ {master.lufs(x):.1f}", flush=True); on = parts_on(G, n, C)
        for k in on: print(f"   {k:<7}を抜く {q(mix(G, vocal, (a, z), [p for p in on if p != k], log=lambda *k: None))}", flush=True)
def _all(G):
    s = G["s"]; E = [(t, t + d, p, v, st) for st in s.P if st not in s.g and s.ev[st] and not isinstance(s.ev[st][0][1], str) for t, d, p, v in s.ev[st]]
    for st, L in s.g.items():
        for g in L:
            for k, N in g.S.items(): E += [(n[0], n[0] + n[1], n[2], n[3], st) for n in N if not n[6]]
    if "VOX" in G: E += [(t, t + d, p, 100, st) for st, N in G["VOX"]["vx"].N.items() for t, d, p, _ in N]
    return E
def clash(G, th=.6, skip=()):
    s = G["s"]; nm = lambda p: NN[p % 12] + str(p // 12 - 1); bar = collections.defaultdict(list); seen = set(); out = collections.defaultdict(list)
    for e in _all(G):
        if e[4] in skip or e[4] in G.get("SKIP", ()): continue
        for b in range(int(e[0] // 4), int((e[1] - 1e-6) // 4) + 1): bar[b].append(e)
    for b in sorted(bar):
        for i, x in enumerate(bar[b]):
            for y in bar[b][i + 1:]:
                iv = abs(x[2] - y[2]); ov = min(x[1], y[1]) - max(x[0], y[0])
                if iv not in (1, 13) or ov < th: continue
                lo, hi = (x, y) if x[2] < y[2] else (y, x); k = (round(max(x[0], y[0]) * 2) / 2, lo[2], hi[2], lo[4], hi[4])
                if k not in seen: seen.add(k); out[b].append((round(max(x[0], y[0]) - b * 4, 2), f"{lo[4]}:{nm(lo[2])}", f"{hi[4]}:{nm(hi[2])}", round(ov, 2), iv))
    for b in sorted(out): print(b, scene(G, b * 4), s.CH.get(b), "; ".join(f"{t:g}拍 {a}×{c}（{o:g}{'・となり' if iv == 1 else ''}）" for t, a, c, o, iv in sorted(out[b]))[:330])
    print("ぶつかり", sum(len(v) for v in out.values()))
def export(G, path):
    s, SC, AT = G["s"], G["SC"], G["AT"]; bars = sum(l for _, l in SC); t = Song(s.bpm, bars, s.work); t.use("m", 89); t.use("b", 36); L = G.get("LEADS", {}); vn = list(G["VOX"]["vx"].N[G["VOX"].get("main", "voc")]) if "VOX" in G else []
    for n, l in SC:
        a, z = AT[n] * 4 - .05, (AT[n] + l) * 4 - .05; v = [(b, d, p, 100) for b, d, p, _ in vn if a <= b < z]; src = L.get(n, L.get("*", [])); E = v or [e for q in src for e in s.ev.get(q, ()) if a <= e[0] < z and e[2] >= 60]; t.ev["m"] += E; t.ev["b"] += next((E for q in G["BASSES"] if (E := [e for e in s.ev.get(q, ()) if a <= e[0] < z])), [])
    K = ["." * 16] * bars
    for d in G["KICKS"]:
        for q, i, v in s.ev.get(d, ()):
            if i == "Kick" and v > 60 and 0 <= q < bars * 4: b = int(q + .06) // 4; j = int(round((q - b * 4) * 4)) % 16; K[b] = K[b][:j] + "x" + K[b][j + 1:]
    ch = []
    for b in range(bars): ch.append("|".join((s.CH.get(b) or (ch[-1].split("|")[-1] if ch else "C")).split()))
    J = dict(title=G["TITLE"], bpm=s.bpm, beats=4, chords=" ".join(ch), sections=[dict(name=n, bars=l, kind=n) for n, l in SC], parts=[dict(role="主旋律", instrument="lead", patch="prosound89", notes=t.to_notes("m")), dict(role="ベース", instrument="bass", patch="prosound36", notes=t.to_notes("b")), dict(role="キック", instrument="kick", notes=" ".join(K))] + [dict(role=n, instrument="synth", patch=f"prosound{p}", notes="") for n, p in s.P.items() if n not in G["KICKS"] and (s.ev[n] or n in s.g)], description=G.get("DESC", "仮"))
    json.dump(J, open(path, "w"), ensure_ascii=False, indent=1); json.dump([dict(t=round(span(G, n)[0] / SR, 3), name=n, kind=G.get("KIND", {}).get(n, G.get("KIND", {}).get("*", "verse"))) for n, _ in SC], open(path + ".secs", "w"), ensure_ascii=False); return J
def main(G):
    if G["__name__"] != "__main__": return
    a = sys.argv[1] if len(sys.argv) > 1 else "count"; r = sys.argv[2:]
    if a == "render": G["s"].render(set(r) or None)
    elif a == "mix": x = mix(G, "bgm" not in r); sf.write(r[0], x, SR, subtype="PCM_24"); print("大きさ", round(master.lufs(x), 1), "山", round(20 * np.log10(np.abs(x).max()), 2), "長さ", round(len(x) / SR, 1), r[0])
    elif a == "scenes": [scenes(G, f) for f in r]
    elif a == "loo": loo(G, r[0], "bgm" not in r)
    elif a == "clash": clash(G, float(r[0]) if r else .6)
    elif a == "json": export(G, r[0]); print("書いた", r[0])
    else:
        s = G["s"]; [print(n, p, len(s.ev[n]) if n not in s.g else sum(len(v) for v in s.events(n).values())) for n, p in s.P.items()]; print("長さ", round(s.dur, 1), "秒・小節", sum(l for _, l in G["SC"]))
