#!/usr/bin/env python3
"""見本帳の試し聞き（mp3）と、ページを作る
使い方: python3 tools/prosound/demo/make.py <出力の置き場> [番号…]      … 置き場/a/001.mp3 〜 と index.html（番号を書かなければ、ぜんぶ）
        python3 tools/prosound/demo/make.py <出力の置き場> --page         … index.html だけ
- ドラム1〜16は、本物のドラマーの演奏（phrases/drums.json。Groove MIDI Dataset、CC BY 4.0）。そのほかのフレーズは、すべて自作（lines.py・gtr.py・kbd.py・syn.py）
- ベース・ギター・鍵盤・シンセは、はじめは音だけ、あとの半分は、ドラムやベースといっしょに鳴らす"""
import sys, os, json, html, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__)); P0 = os.path.dirname(HERE); sys.path[:0] = [P0, HERE]
import numpy as np
import patches, play, master, foley, kits, ekits, basses, guitars, keys, synths, sfx, lines, gtr, kbd, syn, epat; from dsp import *
SOFT = ("swing", "bossa", "folk", "chill", "onedrop", "shuffle"); SPEED = {"break": 1.22}; DP = json.load(open(P0 + "/phrases/drums.json"))
def drums(n):
    if n in epat.P: e, bpm, bars = epat.P[n](); b = 60 / bpm; ev = [(t * b + .08, i, v) for t, i, v in e]; f = ekits.play
    else: q = DP[n]; bars = q["bars"]; b = 60 / (q["bpm"] * SPEED.get(n, 1)); ev = [(max(0, t) * b + .08, i, v) for t, i, v in q["ev"]]; f = kits.play
    L = bars * 4 * b; s = n in ("jazz", "brush"); return master.finish(f(ev + [(L + .08, "Kick", 78 if s else 116), (L + .08, "Crash1", 72 if s else 112)], L + 3.2, n, 1), fade=1.2)
def band(kit, bt, bstyle, bl, roots, L, b, dur, bars, ref, t0, loud=-1.0, bdb=-2.0):
    """あとの半分の、ドラムとベース（ref＝主役の大きさ）"""
    q = lambda z: z[int((L * b + .2) * SR):int((2 * L * b) * SR)]; s = bt in SOFT; D = [(t + L, i, v) for t, i, v in lines.beat(bt, bars, 3)] + [(L, "Kick" if s else "Crash1", 60 if s else 92), (2 * L, "Kick", 70 if s else 108)] + ([] if s else [(2 * L, "Crash1", 100)]); y = (ekits if kit in ekits.SET else kits).play([(t * b + t0, i, v) for t, i, v in D], dur, kit, 1); o = y * 10 ** ((ref + loud - master.lufs(q(y))) / 20)
    if bl != "none": e = gtr.bassline(bl, roots, L) + [(2 * L, 2.2 / b, roots[0] + (12 if roots[0] < 28 else 0), 104)]; z = basses.play([(t * b + t0, d * b, p, v) for t, d, p, v in e], dur, bstyle); o = o + z * 10 ** ((ref + bdb - master.lufs(q(z))) / 20)
    return o
def mid(x, L, b): return master.lufs(x[int((L * b + .2) * SR):int((2 * L * b) * SR)])
def bass(n):
    bpm, bars, s, end, kit, bt, o = lines.BASS[n]; b = 60 / bpm; L = bars * 4; t0 = .12; ev = lines.line(s, 1, **o) + [(t + L, d, p, v) for t, d, p, v in lines.line(s, 7, **o)] + [(2 * L, (1.6 if n == "b808" else 2.2) / b, lines.n2m(end), 108)]; dur = 2 * L * b + 3.2; x = basses.play([(t * b + t0, d * b, p, v) for t, d, p, v in ev], dur, n); return master.finish(x + band(kit, bt, "", "none", [], L, b, dur, bars, mid(x, L, b), t0), fade=1.2, tilt=False)
def guitar_(n):
    g, bpm, bars, end, roots, kit, bt, bs, bl = gtr.ALL[n](); b = 60 / bpm; L = bars * 4; t0 = .12; dur = 2 * L * b + 3.4; Gs = g if isinstance(g, list) else [g]; SS = []; sc = lambda S, a: {k: [(q[0] * b + a, q[1] * b, *q[2:]) for q in N] for k, N in S.items()}
    for i, h in enumerate(Gs):
        e = gtr.G(99); k, a = end
        if k == "strum": e.strum(2 * L, 2.6 / b, a, "D", 100, .03)
        elif k == "note": d, st, f, v = a; e.note(2 * L, d / b, st, f, v)
        elif len(Gs) > 1: d, *q = a; e.S[2].append([2 * L, d / b, q[i], 102, 0, 0.0, False])
        else: d, p, q = a; e.S[4].append([2 * L, d / b, p, 102, 0, 0.0, False]); e.S[2].append([2 * L + .01, d / b, q, 98, 0, 0.0, False])
        T = [sc(h.S, t0), sc(h.S, t0 + L * b), sc(e.S, t0)]; SS.append({k: sorted(sum((t.get(k, []) for t in T), [])) for k in range(1, 7)})
    x = guitars.play(SS if len(Gs) > 1 else SS[0], dur, n, 1, bpm); return master.finish(x + band(kit, bt, bs, bl, roots, L, b, dur, bars, mid(x, L, b), t0), fade=1.2, tilt=False)
def keys_(n):
    bpm, bars, N, ped, end, roots, kit, bt, bs, bl = kbd.P[n](); b = 60 / bpm; L = bars * 4; t0 = .12; dur = 2 * L * b + 4.0; ev = [(max(0, t) * b + t0 + k * L * b, d * b, p, v) for k in (0, 1) for t, d, p, v in N] + [(2 * L * b + t0 + i * .012, 2.6, lines.n2m(q), 68 if n in ("felt", "grandsoft", "dream") else 92) for i, q in enumerate(end.split(","))]; pd = [(a * b + t0 + k * L * b, z * b + t0 + k * L * b) for k in (0, 1) for a, z in ped] + ([(2 * L * b + t0 + .04, 2 * L * b + t0 + 3.2)] if ped else [])
    x = keys.play(ev, dur, n, pd, 1, fast=L * b + t0 if n == "rockorgan" else None); return master.finish(x + (band(kit, bt, bs, bl, roots, L, b, dur, bars, mid(x, L, b), t0, -1.5, -2.5) if kit != "none" else 0), fade=1.4, tilt=False)
def synth_(n):
    bpm, bars, N, end, roots, kit, bt, bs, bl = syn.P[n]; b = 60 / bpm; L = bars * 4; t0 = .12; dur = 2 * L * b + 4.0; m = n in ("vocalchop", "voicelead", "silklead", "glasslead", "sawlead", "hyper"); ev = [(max(0, t) * b + t0 + k * L * b, d * b, p, v) for k in (0, 1) for t, d, p, v in N] + [(2 * L * b + t0 + (0 if m else i * .004), 1.6 if m else 2.0, lines.n2m(q), 100) for i, q in enumerate(end.split(","))]
    x = synths.play(ev, dur, n, bpm); return master.finish(x + (band(kit, bt, bs, bl, roots, L, b, dur, bars, mid(x, L, b), t0, -.5, -2.0) if kit != "none" else 0), fade=1.4, tilt=False)
FX = dict(subdrop=(4, -15), impact=(6.5, -16), metalhit=(6, -17), downer=(5, -17), vinyl=(7, -27), tapestop=(4, -17), air=(8, -24), glitch=(4.5, -17), sparkle_fall=(6.5, -17))
def school(n):
    """学校の音（111〜113）"""
    b = 60 / 96
    if n == "chalk": ev = [(.1 + t * b / 2, k, v, *([L] if L else [])) for t, k, v, L in ((0, "Tap", 108, 0), (1.5, "Tick", 76, 0), (2, "Str", 100, .2), (3, "Tick", 70, 0), (3.5, "Tick", 84, 0), (4, "Tap", 106, 0), (5, "Str", 92, .16), (5.5, "Tick", 72, 0), (6, "Long", 104, .5), (7.5, "Tick", 80, 0), (8, "Tap", 108, 0), (8.5, "Tick", 74, 0), (9, "Str", 100, .2), (10, "Tap", 100, 0), (10.75, "Tick", 72, 0), (11, "Str", 96, .18), (11.5, "Tick", 84, 0), (12, "Long", 106, .8), (15, "Dot", 118, 0))]; return master.finish(foley.chalk(ev, 7.4), target=-24, tilt=False, fade=.6)
    if n == "slidedoor": return master.finish(np.concatenate([np.zeros((6000, 2), np.float32), foley.door(1.6, .42), np.zeros((9000, 2), np.float32), foley.door(1.6, .30, 8)]), target=-20, tilt=False, fade=.5)
    return master.finish(foley.chime([(.1 + i * .82, 1.6, p, 108 if i in (0, 4) else 98) for i, p in enumerate((71, 80, 78, 73, 80, 76, 75, 76))], 10.5), target=-18, tilt=False, fade=1.5)
def fx(n):
    if n not in FX: return school(n)
    s, l = FX[n]; return master.finish(np.concatenate([np.zeros((3000, 2), np.float32), sfx.make(n, s, 112)]), target=l, tilt=False, fade=.8)
MAKE = {"ドラム": drums, "ベース": bass, "ギター": guitar_, "鍵盤": keys_, "シンセ": synth_, "効果音": fx}
SUB = [("ドラム", "1〜16番は、本物のドラマーの演奏を鳴らしています。17〜21番は、電子のドラムです。"), ("ベース", "はじめは音だけ。あとの半分は、ドラムといっしょに鳴らします。"), ("ギター", "はじめは音だけ。あとの半分は、ドラムやベースといっしょに鳴らします。"), ("鍵盤", "はじめは音だけ。あとの半分は、ドラムやベースといっしょに鳴らします（67番は、ずっと1人で弾いています）。"), ("シンセ", "はじめは音だけ。あとの半分は、ドラムやベースといっしょに鳴らします（96番は、ずっと音だけです）。"), ("効果音", "1つずつ、そのまま鳴らします。")]
def page(out):
    C = [c for c, _ in SUB]; D = [[p["no"], C.index(p["cat"]), p["name"], p["desc"]] for p in patches.P if os.path.exists(f"{out}/a/{p['no']:03d}.mp3")]; J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")); cr = patches.credits([p["no"] for p in patches.P]) + ["Drum performances (1–16): Groove MIDI Dataset (Google Magenta; Gillick et al., 2019), CC BY 4.0, excerpted"]
    open(out + "/index.html", "w").write(open(HERE + "/page.html").read().replace("/*DATA*/", J(D)).replace("/*CATS*/", J(SUB)).replace("/*CR*/", "".join(f"<li>{html.escape(c)}</li>" for c in cr))); print("ページ", len(D), "種類")
if __name__ == "__main__":
    out = sys.argv[1].rstrip("/"); os.makedirs(out + "/a", exist_ok=True)
    if "--page" not in sys.argv:
        only = {int(a) for a in sys.argv[2:]}
        for p in patches.P:
            if only and p["no"] not in only: continue
            t = time.time(); y = MAKE[p["cat"]](p["id"]); master.mp3(y, f"{out}/a/{p['no']:03d}.mp3", f"{p['no']} {p['name']}"); play.free(); print(p["no"], p["name"], f"{len(y) / SR:.1f}秒", f"{time.time() - t:.0f}秒で作った", flush=True)
    page(out)
