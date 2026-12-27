#!/usr/bin/env python3
"""プロ音源を、番号か名前で鳴らす入口（試聴ページ「プロ音源 見本帳」と同じ番号）
使い方: python3 tools/prosound/play.py list                                  … 一覧
        python3 tools/prosound/play.py <番号か名前> <MIDI> <出力.flac> [--ch 番号] [--bpm 120] [--len 秒] [--seed n]
        python3 tools/prosound/play.py credits 2 22 42                       … その音源を曲に使ったとき、書かなければいけないクレジット
        python3 tools/prosound/play.py check                                 … ぜんぶを短く鳴らして、こわれていないか確かめる
曲のステムを作るときは render_band.py の --patch（例: --patch "drums=arena,bass=flatpick,piano=felt"）"""
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import patches; from dsp import *
TU = {6: 40, 5: 45, 4: 50, 3: 55, 2: 59, 1: 64}
def strings(ev):
    """音の並び（秒, 長さ, 高さ, 強さ）を、ギターの6本の弦に割りふる（和音は1音ずつ別の弦へ。続く音は、近い所で弾く）"""
    ev = sorted(ev); S = {k: [] for k in TU}; i = 0; pos = 5.0
    while i < len(ev):
        j = i
        while j + 1 < len(ev) and ev[j + 1][0] - ev[i][0] < .045: j += 1
        G = sorted(ev[i:j + 1], key=lambda e: -e[2])[:6]; used = set(); fr = []
        for e in G:
            p = e[2]
            while p < 40: p += 12
            while p > 84: p -= 12
            C = [(abs((p - TU[s]) - pos) + (3 if p - TU[s] == 0 and len(G) == 1 else 0) + (6 if any(a[0] <= e[0] < a[0] + a[1] - .02 for a in S[s][-1:]) else 0), s) for s in TU if s not in used and 0 <= p - TU[s] <= 20]
            if not C: continue
            _, s = min(C); used.add(s); S[s].append((e[0], e[1], p, e[3])); fr.append(p - TU[s])
        if fr: pos = .6 * pos + .4 * float(np.mean([f for f in fr if f] or [pos]))
        i = j + 1
    return S
def render(patch, ev, dur, bpm=120.0, seed=1, ped=(), grid=None):
    """→ 左右の音（44.1kHz）。ドラムは ev=[(秒, 楽器の名前, 強さ)]、そのほかは [(秒, 長さ, 高さ, 強さ)]、ギターは {弦: [...]} でもよい"""
    p = patches.get(int(patch) if str(patch).isdigit() else patch); e, n = p["engine"], p["id"]
    if e == "kit": import kits; return kits.play(ev, dur, n, seed)
    if e == "ekit": import ekits; return ekits.play(ev, dur, n, seed)
    if e == "bass": import basses; return basses.play(ev, dur, n, seed)
    if e == "guitar":
        import guitars; c = guitars.CH[n]
        if c.get("split") and not isinstance(ev, list) or (c.get("split") and ev and not isinstance(ev[0], dict)): S = ev if isinstance(ev, dict) else strings(ev); return guitars.play([S, S], dur, n, seed, bpm)
        return guitars.play(ev if isinstance(ev, dict) or (ev and isinstance(ev[0], dict)) else strings(ev), dur, n, seed, bpm)
    if e == "keys": import keys; return keys.play(ev, dur, n, ped, seed)
    if e == "synth": import synths; return synths.play(ev, dur, n, bpm, grid)
    if e == "foley":
        import foley
        return foley.door(dur) if n == "slidedoor" else foley.chalk(ev, dur, seed) if n == "chalk" else getattr(foley, n)(ev, dur)
    import sfx; return sfx.make(n, dur, bpm, seed)
def free():
    """読みこんだ録音を忘れる（たくさんの音源を続けて鳴らすと、メモリーが足りなくなるため）"""
    for m, k in (("kits", "_P"), ("kits", "_J"), ("ekits", "_p"), ("sampler", "_L"), ("guitar", "_c"), ("piano", "_c")):
        if m in sys.modules: getattr(sys.modules[m], k).clear()
    import gc; gc.collect()
def check(only=None):
    """番号の順に短く鳴らして、無音・こわれた数・大きすぎる山・片側だけの音がないか見る"""
    bad = 0
    for p in patches.P:
        if only and p["no"] not in only: continue
        if p["engine"] in ("kit", "ekit"): ev = [(.1 + i * .25, k, v) for i, (k, v) in enumerate((("Kick", 110), ("HatTight", 80), ("Snare", 112), ("HatOpen", 90), ("Tom1", 100), ("Tom4", 105), ("Ride", 90), ("Crash1", 100)))]
        elif p["cat"] == "ベース": ev = [(.1 + i * .3, .27, n, 98) for i, n in enumerate((33, 36, 40, 45, 43, 28))]
        elif p["id"] in ("vocalchop", "voicelead", "silklead", "glasslead", "sawlead", "hyper"): ev = [(.1 + i * .3, .28, n, 98) for i, n in enumerate((64, 67, 71, 69, 72, 64))]
        elif p["id"] in ("drop", "windchime"): ev = [(.1 + i * .2, .2, n, 96) for i, n in enumerate((93, 97, 100, 104, 98, 102, 105, 109))]
        elif p["id"] == "talk": ev = [(.1 + a, d, n, 98) for a, d, n in ((0, .3, 65), (.3, .3, 63), (.6, .2, 61), (.8, .4, 60), (1.2, .7, 56))]
        elif p["id"] == "heart": ev = [(.1 + i * .8, .7, 60, 110) for i in range(3)]
        elif p["id"] == "clock": ev = [(.1, .1, 36, 110), (.6, .1, 37, 105), (1.1, 1.5, 52, 110)]
        elif p["id"] == "phone": ev = [(.1, .5, 68, 100), (.7, .5, 68, 100), (1.5, .1, 36, 110), (2.1, .1, 37, 110)]
        elif p["id"] == "chalk": ev = [(.1 + i * .25, k, 105) for i, k in enumerate(("Tap", "Tick", "Str", "Tap", "Long", "Dot"))]
        else: ev = [(.1 + i * .6, .55, n, 92) for i in range(3) for n in ((48, 55, 60, 64), (45, 57, 60, 64), (43, 55, 59, 62))[i]]
        try: x = render(p["no"], ev, 3.0, 120); a = np.abs(x); er = [m for c, m in ((not np.isfinite(x).all(), "数がこわれている"), (a.max() < .05, "ほとんど無音"), (a.max() > 1.0001, "山が大きすぎる"), (x.ndim != 2 or x.shape[1] != 2, "左右になっていない"), (abs(x.mean()) > .01, "まん中がずれている"), (abs(db(x[:, 0]) - db(x[:, 1])) > 7, "片側に寄りすぎ")) if c]
        except Exception as ex: er = [f"エラー {type(ex).__name__}: {ex}"]
        free(); bad += bool(er); print(f"{'×' if er else '○'} {p['no']:3d} {p['name']}", "・".join(er), flush=True)
    print("だめだった数", bad); return bad
if __name__ == "__main__":
    A = sys.argv[1:]
    if not A or A[0] == "list": [print(f"{p['no']:3d} {p['cat']} {p['id']:<13} {p['name']} … {p['desc']}（{p['src']}）") for p in patches.P]
    elif A[0] == "credits": print("\n".join(patches.credits([int(a) if a.isdigit() else a for a in A[1:]] or [p["no"] for p in patches.P])))
    elif A[0] == "check": sys.exit(check({int(a) for a in A[1:]} or None) > 0)
    else:
        import midi, soundfile as sf, piano, kits; opt = lambda k, d=None: A[A.index(k) + 1] if k in A else d; p = patches.get(int(A[0]) if A[0].isdigit() else A[0]); c = opt("--ch"); c = int(c) if c else None; R, _, _ = midi.read(A[1]); ev = kits.events(A[1]) if p["cat"] == "ドラム" else [(t, d, n, v) for t, d, h, n, v, i in R if h != 9 and (c is None or h == c)]; L = float(opt("--len", max(e[0] + (e[1] if p["cat"] != "ドラム" else 0) for e in ev) + 3)); y = render(p["no"], [e for e in ev if e[0] < L], L, float(opt("--bpm", 120)), int(opt("--seed", 1)), piano.pedals(A[1], c)); sf.write(A[2], y, SR, subtype="PCM_24"); print(p["name"], f"{len(ev)}音 {L:.1f}秒 大きさ {db(y):.1f}dB")
