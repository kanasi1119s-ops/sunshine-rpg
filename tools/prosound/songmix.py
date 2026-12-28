#!/usr/bin/env python3
"""songkit で書いた曲を混ぜる道具: パートごとの音色（EQ・圧縮）→ 大きさ → 左右と奥行き → 場面ごとの上げ下げ → 全体の仕上げ
使い方: M = Mixer(song, 場面の表, 設定); x = M.run()（左右の音） ／ 設定は、パート名 → dict
  lv   鳴っている所の大きさ（LUFS）。先に全部そろえてから、下の上げ下げをする
  eq   [("hpf", 120), ("pk", 2500, -2, 1), ("hs", 7000, -2)] …  comp (しきい値dB（自分の平均から）, 比, 立ち上がりms, 戻りms)
  pan  -1（左）〜 1（右）   w 広がり（1＝そのまま）   lo この高さより下をまん中に
  tr   (打つ瞬間 dB, のばし dB)＝太鼓などの、立ち上がりを強く・あとの響きを短く（書かなければ何もしない）
  peak 山を、lv からこの dB までにおさえる（短くて鋭い音がとび出ないように）
  duck キックが鳴る間に下げる量 dB   dyn (主役のパート, 高さHz, はば, 下げる量dB)＝主役が鳴っている間だけ、その高さをゆずる
  rm / pl / hl  短い部屋・板・大きなホールの響きに送る量 dB（奥に置きたいパートほど大きく）
  eqs  {"場面": [("hs", 3000, 4)]}＝その場面だけ、音色を変える
  open [(拍, 長さ拍), …]＝その拍で、こもった音から、ゆっくり明るくひらく
  au   {"場面": dB}   pt [(拍, dB), …]＝なめらかな上げ下げ   pm [(拍, 左右), …]＝左右の場所が、なめらかに動く（書いたら pan は使わない）"""
import sys, os, json, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsp import *; from dsp import plate as _plate; import master, synth as W
FN = dict(pk=pk, hs=hs, ls=ls, hpf=hpf, lpf=lpf); E = lambda x, L: eq(x, *[FN[a[0]](*a[1:]) for a in L]) if L else x
def active(x, g=-45):
    """鳴っている所だけの大きさ（LUFS）"""
    return master.lufs(x)
class Mixer:
    def __init__(m, song, at, sc, cfg, kicks=(), duck=(.004, .035, .16), room=(.55, 7, 260, 7000), pla=(1.5, 18, 280, 8000), hall=(3.6, 34, 320, 7000), log=print, seg=None):
        """seg=(はじめの拍, 終わりの拍): そこだけを速く混ぜる（ためし用。パートの大きさは、前に全部を混ぜたときの測りを使う）"""
        m.off = max(0, int(song.sec(seg[0]) * SR)) if seg else 0; m.seg = seg
        m.s = song; m.at = at; m.sc = sc; m.c = cfg; m.k = sorted(kicks); m.dk = duck; m.room, m.pla, m.hall = room, pla, hall; m.log = log; m.n = (int(song.sec(seg[1]) * SR) if seg else int(song.dur * SR)) - m.off; m.lf = song.work + "/levels.json"; m.known = json.load(open(m.lf)) if seg and os.path.exists(m.lf) else {}; m.keys = {}; m.env = None; m.hook = {}; m.lvl = {}
    def smp(m, beat): return min(m.n, max(0, int(m.s.sec(beat) * SR) - m.off)) if m.seg else int(m.s.sec(beat) * SR)
    def load(m, st):
        x = sf.read(m.s.path(st), start=m.off, frames=m.n, dtype="float32", always_2d=True)[0] if m.seg else m.s.load(st); return np.pad(x, ((0, max(0, m.n - len(x))), (0, 0)))[:m.n]
    def auto(m, d, pt=None, ramp=.018):
        """場面ごとの上げ下げ → 時間ごとの倍率"""
        g = np.zeros(m.n, np.float32)
        for n, l in m.sc: g[max(0, m.smp(m.at[n] * 4) - int(.012 * SR)):m.smp((m.at[n] + l) * 4)] = d.get(n, 0.0)
        if not m.seg: g[:max(1, m.smp(0))] = d.get(m.sc[0][0], 0); g[m.smp((m.at[m.sc[-1][0]] + m.sc[-1][1]) * 4):] = d.get(m.sc[-1][0], 0)
        if any(d.values()): k = int(ramp * SR); c = np.cumsum(np.concatenate([np.full(k, g[0]), g, np.full(k, g[-1])]).astype(np.float64)); g = ((c[2 * k:] - c[:-2 * k])[:m.n] / (2 * k)).astype(np.float32)
        if pt: g = g + np.interp(np.arange(m.n), [m.smp(b) for b, _ in pt], [v for _, v in pt]).astype(np.float32)
        return 10 ** (g / 20)
    def panmove(m, x, pts, top=1.25):
        """左右の場所を、時間で動かす（2026-12-28「空砲」: 十歩、はなれていく2人）"""
        p = np.interp(np.arange(m.n), [m.smp(b) for b, _ in pts], [v for _, v in pts]); g = np.stack([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)], 1) * 1.4142; return x * np.minimum(g, top).astype(np.float32)
    def duckenv(m):
        """キックのたびに 0→1（1＝いちばん下げる）"""
        if m.env is None:
            e = np.zeros(m.n, np.float32); a, h, r = m.dk; na, nh, nr = int(a * SR), int(h * SR), int(r * 3.2 * SR); shp = np.concatenate([np.linspace(0, 1, na), np.ones(nh), np.exp(-np.arange(nr) / (r * SR)) * np.linspace(1, 0, nr) ** .3]).astype(np.float32)
            for t, v in m.k: i = int(t * SR) - na - m.off; w = min(len(shp), m.n - i) if 0 <= i else 0; (w > 0) and np.maximum(e[i:i + w], shp[:w] * min(1, v / 110), out=e[i:i + w])
            m.env = e
        return m.env
    def keyenv(m, st):
        """主役の大きさ（0〜1）"""
        if st not in m.keys:
            e = np.zeros(m.n, np.float32)
            for q in st.split("+"):
                if not os.path.exists(m.s.path(q)): continue
                x = m.load(q).mean(1); h = 441; k = len(x) // h; r = np.sqrt((x[:k * h].reshape(k, h) ** 2).mean(1)); r = r / ((np.percentile(r[r > 1e-4], 80) if (r > 1e-4).any() else 1) + 1e-9); r = np.convolve(np.clip(r, 0, 1), np.hanning(13) / np.hanning(13).sum(), "same"); e = np.maximum(e, np.interp(np.arange(m.n), np.arange(k) * h, r).astype(np.float32))
            m.keys[st] = e
        return m.keys[st]
    def part(m, st):
        c = m.c[st]; x = m.load(st)
        if not (np.abs(x) > 1e-4).any(): return None
        x = E(x, c.get("eq")); kn = m.known.get(st, {})
        if c.get("comp"): t, r, a, rl = c["comp"]; q = x[np.abs(x).max(1) > 1e-3]; ref = kn.get("db", db(q)); m.lvl.setdefault(st, {})["db"] = ref; x = comp(x, ref + t, r, a, rl, 8, 0, rms=4, hp=70 if c.get("chp", 1) else 0)
        if c.get("tr"): z = np.abs(x).max(); x = transient(x, *c["tr"]) if z > 0 else x
        if c.get("sat"): z = np.sqrt((x[np.abs(x).max(1) > 1e-3] ** 2).mean()) * 4; x = sat(x / z, *c["sat"]) * z
        if c.get("lo"): x = W.monolow(x, c["lo"])
        if c.get("w", 1) != 1: x = W.width(x, c["w"])
        p = c.get("pan", 0)
        if c.get("pm"): x = m.panmove(x, c["pm"]); p = 0
        if p: g = np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)], np.float32) * 1.4142; x = x * np.minimum(g, 1.25)
        L = kn.get("L") or active(x); m.lvl.setdefault(st, {})["L"] = L; x *= 10 ** ((c["lv"] - L) / 20)
        if c.get("peak"): x, _ = limit(x, c["lv"] + c["peak"], 1.5, 40)      # 短くて鋭い音（チョークなど）が、とび出ないように
        if c.get("dyn"):
            k, f, bw, d = c["dyn"]; w = 2 * np.pi * f / SR; al = np.sin(w) * bw / 2; b = sosfilt(np.array([[al / (1 + al), 0, -al / (1 + al), 1, -2 * np.cos(w) / (1 + al), (1 - al) / (1 + al)]]), x, axis=0).astype(np.float32); x = x + b * ((10 ** (-d * m.keyenv(k) / 20)) - 1)[:, None].astype(np.float32)
        for n, e in c.get("eqs", {}).items():      # 場面ごとの音色（Aメロは暗く、歌のない山は明るく、など）
            if n not in m.at: continue
            i, j = m.smp(m.at[n] * 4), m.smp((m.at[n] + dict(m.sc)[n]) * 4); f = int(.012 * SR)
            if j - i > 4 * f: w = np.ones(j - i, np.float32); w[:f] = np.linspace(0, 1, f); w[-f:] = np.linspace(1, 0, f); x[i:j] += (E(x[i:j], e) - x[i:j]) * w[:, None]
        if c.get("open"):      # 決めた拍で、こもった音から、花がひらくように明るくなる
            lo = eq(x, lpf(520), lpf(520)); G = np.ones(m.n, np.float32)
            for b, d in c["open"]:
                i, j = m.smp(b) - int(.01 * SR), m.smp(b + d); i = max(0, i)
                if j > i: G[i:j] = np.minimum(G[i:j], .06 + .94 * np.linspace(0, 1, j - i) ** 1.4)
            x = lo + (x - lo) * G[:, None]
        if c.get("duck"): x *= (10 ** (-c["duck"] * m.duckenv() / 20))[:, None].astype(np.float32)
        x *= m.auto(c.get("au", {}), c.get("pt"))[:, None]; return x
    def _sum(m, L):
        S = np.zeros((m.n, 2), np.float32); R = {k: np.zeros((m.n, 2), np.float32) for k in ("rm", "pl", "hl")}; T = {}
        for st in L:
            x = m.part(st)
            if x is None: continue
            if not m.seg: T[st] = [master.lufs(x[m.smp(m.at[n] * 4):m.smp((m.at[n] + l) * 4)]) for n, l in m.sc]
            S += x
            for k in R:
                if m.c[st].get(k) is not None: R[k] += x * 10 ** (m.c[st][k] / 20)
            for h in m.hook.get("part", ()): h(st, x)
        return S, R, T
    def run(m, only=None):
        L = [st for st in m.c if st[0] != "_" and (not only or st in only) and os.path.exists(m.s.path(st))]; m.duckenv()
        if m.seg or len(L) < 6: S, R, m.T = m._sum(L)
        else:      # 2つに分けて、同時に計算する
            d = f"/dev/shm/songmix-{os.getpid()}"; os.makedirs(d, exist_ok=True); pid = os.fork()
            if pid == 0:
                try:
                    S, R, T = m._sum(L[1::2]); np.save(d + "/S.npy", S); [np.save(f"{d}/{k}.npy", v) for k, v in R.items()]; json.dump([T, m.lvl], open(d + "/t.json", "w")); [np.save(f"{d}/h{i}.npy", b) for i, b in enumerate(m.hook.get("buf", ()))]; os._exit(0)
                except BaseException as e: print("だめでした", repr(e), flush=True); os._exit(1)
            S, R, m.T = m._sum(L[0::2]); _, st = os.waitpid(pid, 0); assert st == 0, "もう半分の計算が止まった"
            S += np.load(d + "/S.npy"); [np.add(R[k], np.load(f"{d}/{k}.npy"), out=R[k]) for k in R]; T, lv = json.load(open(d + "/t.json")); m.T.update(T); m.lvl.update(lv); m.T = {k: m.T[k] for k in L if k in m.T}
            for i, b in enumerate(m.hook.get("buf", ())): b += np.load(f"{d}/h{i}.npy")
            for f in os.listdir(d): os.remove(d + "/" + f)
            os.rmdir(d); json.dump(m.lvl, open(m.lf, "w"))
        for k, (sec, pre, lo, hi) in (("rm", m.room), ("pl", m.pla), ("hl", m.hall)): z = _plate(R[k], sec, pre, lo, hi, dict(rm=61, pl=62, hl=63)[k]); z *= (10 ** (-m.c.get("_verbduck", {}).get(k, 2.5) * m.duckenv() / 20))[:, None].astype(np.float32); S += z
        return S
    def table(m, x=None):
        """パートごと・場面ごとの大きさ（LUFS）の表"""
        ns = [n for n, _ in m.sc]; m.log("場面".ljust(8) + " ".join(n[:4].ljust(5, "　")[:5] for n in ns))
        if x is not None: m.log("全体    " + " ".join(f"{master.lufs(x[m.smp(m.at[n] * 4):m.smp((m.at[n] + l) * 4)]):6.1f}" for n, l in m.sc))
        for st, v in m.T.items(): m.log(st.ljust(8) + " ".join(f"{q:6.1f}" if q > -55 else "     ." for q in v))
def glue(x, thr=-3, ratio=1.7, att=30, rel=160, hp=90):
    """全体をまとめる、うすい圧縮"""
    q = x[np.abs(x).max(1) > 1e-3]; return comp(x, db(q) - thr if thr > 0 else db(q) + 3, ratio, att, rel, 10, 0, rms=10, hp=hp)
def tone(x, target, lim=2.5, amt=.8):
    """明るさを、手本の線へ寄せる（帯ごとに lim dB まで）"""
    C = [(a * b) ** .5 for a, b in BANDS]; l = ltas(x); l = l - l.max(); t = np.array(target, float); d = t - l; d -= np.average(d, weights=[.5, 1, 1, 1, 1, 1, 1, .7, .4]); d = np.clip(d * amt, -lim, lim); F = [ls(C[0] * 1.35, d[0], .7)] + [pk(C[i], d[i], .9) for i in range(1, 8)] + [hs(C[8] * .72, d[8], .7)]; return eq(x, *F), d
def finish(x, target=-13.3, ceil=-1.0, drive=.0):
    x = eq(x, hpf(24)); x = W.monolow(x, 110)
    if drive: z = np.abs(x).max(); x = sat(x / z * 1.2, drive, .5) * z / 1.2
    k = target - master.lufs(x)
    for _ in range(4): y, _g = limit(x * 10 ** (k / 20), ceil); k += target - master.lufs(y)      # いつも、もとの音からかけ直す（重ねがけすると、にごる）
    y, _g = limit(x * 10 ** (k / 20), ceil); return y, float(20 * np.log10(np.abs(x).max() + 1e-9) + k - ceil)
