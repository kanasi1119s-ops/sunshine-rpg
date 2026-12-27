#!/usr/bin/env python3
"""見本帳の試し聞き（mp3）と、ページを作る
使い方: python3 tools/prosound/demo/make.py <出力の置き場> [番号…]      … 置き場/a/001.mp3 〜 と index.html（番号を書かなければ、ぜんぶ）
        python3 tools/prosound/demo/make.py <出力の置き場> --page         … index.html だけ
- ドラム1〜16は、本物のドラマーの演奏（phrases/drums.json。Groove MIDI Dataset、CC BY 4.0）。そのほかのフレーズは、すべて自作（lines.py・gtr.py・kbd.py・syn.py）
- ベース・ギター・鍵盤・シンセは、はじめは音だけ、あとの半分は、ドラムやベースといっしょに鳴らす"""
import sys, os, json, html, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__)); P0 = os.path.dirname(HERE); sys.path[:0] = [P0, HERE]
import numpy as np
import patches, play, master, foley, kits, ekits, basses, guitars, keys, synths, sfx, lines, gtr, kbd, syn, epat, loud; from dsp import *
SOFT = ("swing", "bossa", "folk", "chill", "onedrop", "shuffle"); SPEED = {"break": 1.22}; DP = json.load(open(P0 + "/phrases/drums.json"))
def drums(n):
    if n in epat.P or n in loud.D: e, bpm, bars = (loud.D if n in loud.D else epat.P)[n](); b = 60 / bpm; ev = [(t * b + .08, i, v) for t, i, v in e]; f = ekits.play if n in ekits.SET else kits.play
    else: q = DP[n]; bars = q["bars"]; b = 60 / (q["bpm"] * SPEED.get(n, 1)); ev = [(max(0, t) * b + .08, i, v) for t, i, v in q["ev"]]; f = kits.play
    L = bars * 4 * b; s = n in ("jazz", "brush"); return master.finish(f(ev + [(L + .08, "Kick", 78 if s else 116), (L + .08, "Crash1", 72 if s else 112)], L + 3.2, n, 1), fade=1.2)
def band(kit, bt, bstyle, bl, roots, L, b, dur, bars, ref, t0, loud=-1.0, bdb=-2.0):
    """あとの半分の、ドラムとベース（ref＝主役の大きさ）"""
    q = lambda z: z[int((L * b + .2) * SR):int((2 * L * b) * SR)]; s = bt in SOFT; D = [(t + L, i, v) for t, i, v in lines.beat(bt, bars, 3)] + [(L, "Kick" if s else "Crash1", 60 if s else 92), (2 * L, "Kick", 70 if s else 108)] + ([] if s else [(2 * L, "Crash1", 100)]); y = (ekits if kit in ekits.SET else kits).play([(t * b + t0, i, v) for t, i, v in D], dur, kit, 1); o = y * 10 ** ((ref + loud - master.lufs(q(y))) / 20)
    if bl != "none": low = bstyle in ("dropgrit", "clank", "fuzzbass", "fusebass"); r0 = roots[0][2] if bl == "follow" else roots[0]; e = gtr.bassline(bl, roots, L, 21 if low else 28) + [(2 * L, 2.2 / b, r0 + (12 if r0 < (21 if low else 28) else 0), 104)]; z = basses.play([(t * b + t0, d * b, p, v) for t, d, p, v in e], dur, bstyle); o = o + z * 10 ** ((ref + bdb - master.lufs(q(z))) / 20)
    return o
def mid(x, L, b): return master.lufs(x[int((L * b + .2) * SR):int((2 * L * b) * SR)])
def bass(n):
    bpm, bars, s, end, kit, bt, o = lines.BASS[n]; b = 60 / bpm; L = bars * 4; t0 = .12; ev = lines.line(s, 1, **o) + [(t + L, d, p, v) for t, d, p, v in lines.line(s, 7, **o)] + [(2 * L, (1.6 if n == "b808" else 2.2) / b, lines.n2m(end), 108)]; dur = 2 * L * b + 3.2; x = basses.play([(t * b + t0, d * b, p, v) for t, d, p, v in ev], dur, n); return master.finish(x + band(kit, bt, "", "none", [], L, b, dur, bars, mid(x, L, b), t0), fade=1.2, tilt=False)
def guitar_(n):
    g, bpm, bars, end, roots, kit, bt, bs, bl = gtr.ALL[n](); roots = gtr.follow(g) if roots == "follow" else roots; b = 60 / bpm; L = bars * 4; t0 = .12; dur = 2 * L * b + 3.4; Gs = g if isinstance(g, list) else [g]; SS = []; sc = lambda S, a: {k: [(q[0] * b + a, q[1] * b, *q[2:]) for q in N] for k, N in S.items()}
    for i, h in enumerate(Gs):
        e = gtr.G(99, Gs[0].TU); k, a = end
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
    bpm, bars, N, end, roots, kit, bt, bs, bl = syn.P[n]; b = 60 / bpm; L = bars * 4; t0 = .12; dur = 2 * L * b + 4.0; m = n in ("vocalchop", "voicelead", "silklead", "glasslead", "sawlead", "hyper", "wobble"); ev = [(max(0, t) * b + t0 + k * L * b, d * b, p, v) for k in (0, 1) for t, d, p, v in N] + [(2 * L * b + t0 + (0 if m else i * .004), 1.6 if m else 2.0, lines.n2m(q), 100) for i, q in enumerate(end.split(","))]
    x = synths.play(ev, dur, n, bpm); return master.finish(x + (band(kit, bt, bs, bl, roots, L, b, dur, bars, mid(x, L, b), t0, -.5, -2.0) if kit != "none" else 0), fade=1.4, tilt=False)
FX = dict(subdrop=(4, -15), impact=(6.5, -16), metalhit=(6, -17), downer=(5, -17), vinyl=(7, -27), tapestop=(4, -17), air=(8, -24), glitch=(4.5, -17), sparkle_fall=(6.5, -17), revcym=(2.2, -18), onehit=(4.6, -15), pickscrape=(1.8, -18))
def school(n):
    """学校の音（111〜113）"""
    b = 60 / 96
    if n == "chalk": ev = [(.1 + t * b / 2, k, v, *([L] if L else [])) for t, k, v, L in ((0, "Tap", 108, 0), (1.5, "Tick", 76, 0), (2, "Str", 100, .2), (3, "Tick", 70, 0), (3.5, "Tick", 84, 0), (4, "Tap", 106, 0), (5, "Str", 92, .16), (5.5, "Tick", 72, 0), (6, "Long", 104, .5), (7.5, "Tick", 80, 0), (8, "Tap", 108, 0), (8.5, "Tick", 74, 0), (9, "Str", 100, .2), (10, "Tap", 100, 0), (10.75, "Tick", 72, 0), (11, "Str", 96, .18), (11.5, "Tick", 84, 0), (12, "Long", 106, .8), (15, "Dot", 118, 0))]; return master.finish(foley.chalk(ev, 7.4), target=-24, tilt=False, fade=.6)
    F_ = lambda x, l=-18: master.finish(x, target=l, tilt=False, fade=1.2)
    if n == "drop": q = .36; return F_(foley.drop([(.15 + a * q, .2, p, v) for a, p, v in ((0, 93, 84), (3, 95, 88), (5, 92, 84), (7, 88, 92), (8, 93, 100), (11, 88, 80), (12, 88, 88), (12.5, 90, 92), (13, 95, 104), (14.5, 93, 90), (16, 88, 92), (16.5, 90, 92), (17, 97, 108), (18.5, 95, 90), (19.5, 93, 100), (22, 105, 72))], 10.5))
    if n == "windchime": P_ = [p for p in range(90, 121) if p % 12 in (9, 11, 1, 4, 6)]; return F_(foley.windchime([(.15 + 1.9 * (i / 16) ** .85, .3, p, 92 - 14 * abs(i / 16 - .4)) for i, p in enumerate(P_[:16])] + [(4.2 + 2.2 * (i / 16) ** .85, .3, p, 92 - 14 * abs(i / 16 - .4)) for i, p in enumerate(P_[:16][::-1])], 10.5), -21)
    if n == "talk":      # はじめは電話ごし、あとは、すぐとなり
        q = .4; A = lambda t0, N: [(t0 + sum(d for _, d in N[:i]) * q, d * q * .98, p, 100) for i, (p, d) in enumerate(N)]; M5 = ((65, .75), (63, .75), (61, .5), (60, 1), (56, 1.6)); MO = ((56, .5), (60, .5), (56, .5), (60, 1.1)); x = foley.talk(A(.1, MO) + A(1.6, M5) + A(4.4, MO) + A(5.9, M5), 8.6, say="もしもしあいしてる" * 2); i = int(4.2 * SR); y = eq(x[:i], hpf(320), hpf(320), lpf(3300), lpf(3300)); z = x[i:]; return F_(np.concatenate([y * 1.3, z + plate(z, 1.4)[:len(z)] * .12]))
    if n == "heart": return F_(foley.heart([(.1 + i * .95, .8, 60, 112 - (i % 2) * 6) for i in range(4)] + [(4.1 + i * .62, .5, 60, 112) for i in range(5)], 8.2), -20)
    if n == "phone": q = .4; return F_(foley.phone([(.1, 1.0, 68, 104), (2.0, 1.0, 68, 104), (3.7, .1, 36, 116)] + [(4.6 + a * q, d * q, 68, 108) for a, d in ((0, .72), (.75, .72), (1.5, .47), (2, .96), (3, .96))] + [(6.8, .1, 37, 116)], 7.6), -20)
    if n == "clock": return F_(foley.clock([(.1 + i * .5, .1, 36 + i % 2, 108) for i in range(8)] + [(4.1 + i * 1.25, 1.2, 52, 112) for i in range(3)], 10.5), -19)
    if n == "slidedoor": return master.finish(np.concatenate([np.zeros((6000, 2), np.float32), foley.door(1.6, .42), np.zeros((9000, 2), np.float32), foley.door(1.6, .30, 8)]), target=-20, tilt=False, fade=.5)
    return master.finish(foley.chime([(.1 + i * .82, 1.6, p, 108 if i in (0, 4) else 98) for i, p in enumerate((71, 80, 78, 73, 80, 76, 75, 76))], 10.5), target=-18, tilt=False, fade=1.5)
def fx(n):
    if n not in FX: return school(n)
    if n == "revcym":      # 吸いこまれた先に、次の場面の一打を置く（それだけだと、使い方が伝わらないので）
        o = np.zeros((int(6.2 * SR), 2), np.float32)
        for at, sec in ((0, 2.0), (3.1, 1.1)):
            r = sfx.make("revcym", sec, 112); i = int(at * SR) + 2000; o[i:i + len(r)] += r * .8; h = play.render("arena", [(0.0, "Kick", 118), (0.0, "Crash1", 104)], 1.0 if at == 0 else 2.0, 112); j = i + len(r); m = min(len(h), len(o) - j); o[j:j + m] += h[:m] / (np.abs(h).max() + 1e-9) * .8
        return master.finish(o, target=-18, tilt=False, fade=1.0)
    if n == "pickscrape":      # こすり下ろした先に、全員の一撃を置く（使い方が伝わるように）
        o = np.zeros((int(6.4 * SR), 2), np.float32); r = sfx.make("pickscrape", 1.75, 112); h = sfx.make("onehit", 4.4, 112); o[2000:2000 + len(r)] += r * .5; j = int(1.72 * SR) + 2000; m = min(len(h), len(o) - j); o[j:j + m] += h[:m]; return master.finish(o, target=-16, tilt=False, fade=1.0)
    s, l = FX[n]; return master.finish(np.concatenate([np.zeros((3000, 2), np.float32), sfx.make(n, s, 112)]), target=l, tilt=False, fade=.8)
MAKE = {"ドラム": drums, "ベース": bass, "ギター": guitar_, "鍵盤": keys_, "シンセ": synth_, "効果音": fx}
LOUD = ("ラウド系", "重い曲のための音です。124〜128番はドラムだけ。ほかは、はじめは音だけで、あとの半分はバンドといっしょに鳴らします。")
SUB = [("ドラム", "1〜16番は、本物のドラマーの演奏を鳴らしています。17〜21番は、電子のドラムです。"), ("ベース", "はじめは音だけ。あとの半分は、ドラムといっしょに鳴らします。"), ("ギター", "はじめは音だけ。あとの半分は、ドラムやベースといっしょに鳴らします。"), ("鍵盤", "はじめは音だけ。あとの半分は、ドラムやベースといっしょに鳴らします（67番は、ずっと1人で弾いています）。"), ("シンセ", "はじめは音だけ。あとの半分は、ドラムやベースといっしょに鳴らします（96番は、ずっと音だけです）。"), ("効果音", "1つずつ、そのまま鳴らします。")]
def page(out):
    T = [LOUD] + SUB; C = [c for c, _ in T]; D = [[p["no"], C.index(p.get("grp") or p["cat"]), p["name"], (p["cat"] + "。" if p.get("grp") else "") + p["desc"]] for p in patches.P if os.path.exists(f"{out}/a/{p['no']:03d}.mp3")]; J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")); cr = patches.credits([p["no"] for p in patches.P]) + ["Drum performances (1–16): Groove MIDI Dataset (Google Magenta; Gillick et al., 2019), CC BY 4.0, excerpted"]
    open(out + "/index.html", "w").write(open(HERE + "/page.html").read().replace("/*DATA*/", J(D)).replace("/*CATS*/", J(T)).replace("/*CR*/", "".join(f"<li>{html.escape(c)}</li>" for c in cr))); print("ページ", len(D), "種類")
if __name__ == "__main__":
    out = sys.argv[1].rstrip("/"); os.makedirs(out + "/a", exist_ok=True)
    if "--page" not in sys.argv:
        only = {int(a) for a in sys.argv[2:]}
        for p in patches.P:
            if only and p["no"] not in only: continue
            t = time.time(); y = (school if p["engine"] == "foley" else MAKE[p["cat"]])(p["id"]); master.mp3(y, f"{out}/a/{p['no']:03d}.mp3", f"{p['no']} {p['name']}"); play.free(); print(p["no"], p["name"], f"{len(y) / SR:.1f}秒", f"{time.time() - t:.0f}秒で作った", flush=True)
    page(out)
