#!/usr/bin/env python3
"""プロ音源（ドラム）: Naked Drums の録音を、マイクごとに鳴らして、スタジオと同じ手順で混ぜる。
- 強さの層 × くり返し10通り。同じ録音が続かない。層のさかい目で大きさが飛ばないように、層ごとの大きさをそろえてから、強さの曲線を掛ける
- マイク: 近いマイク（キック2・スネア3・タム・ハット・ライド）、上のステレオ、中央の左右、近い部屋、遠い部屋
- 使い方: python3 tools/prosound/drums.py <MIDI> <出力.flac> [--mix studio] [--len 秒] [--stems 置き場]
録音は fetch_drums.py で取り寄せておく（/home/claude/pro/drums。環境変数 PRO_DRUMS で変えられる）。CC BY 4.0・クレジット必要"""
import sys, os, json, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import midi; from dsp import *
D = os.environ.get("PRO_DRUMS", "/home/claude/pro/drums/"); IX = json.load(open(D + "/index.json"))
GM = {36: "Kick", 38: "Snare", 40: "Snare", 37: "SideStick", 42: "HatTight", 44: "HatPedal", 46: "HatOpen", 95: "HatHalf", 50: "Tom1", 48: "Tom2", 47: "Tom2", 45: "Tom3", 43: "Tom4", 41: "Tom5", 51: "Ride", 59: "Ride", 53: "RideBell", 49: "Crash1", 57: "Crash2", 52: "China1", 55: "Splash1", 90: "China1", 91: "Splash1"}
HATS = {"HatTight", "HatClosed", "HatPedal", "HatHalf", "HatOpen"}; SHELL = {"Kick", "Snare", "SnareSteel", "SideStick", "Tom1", "Tom2", "Tom3", "Tom4", "Tom5"}
def steel(ref, cache="/home/claude/pro/steel.npz"):
    """スチール（鉄の胴）のスネア（2026-12-30 人間「スネアはスチール製の音のが良いかも」）。
    主役: Frankensnare（Karoryfer Samples、CC0）の 12x5 スチール（強さ7段 × 4通り）を、少し低く（-1.6半音＝胴の高さ 約247Hz・シの音）。胴の太さだけ、同じ録音集の 14x8 アルミを薄く重ねる
    部屋の音は録音に入っていないので、天井のマイクの音から作る。ref＝いまのスネア（マイクごとの大きさを、これにそろえる）"""
    from scipy.signal import oaconvolve
    K = os.path.join(os.path.dirname(os.path.normpath(D)), "kits/frk"); src = "/".join(str(os.path.getmtime(f"{K}/{x}.flac")) for x in ("S12", "S14a")) + "/v5"
    if os.path.exists(cache):
        z = np.load(cache, allow_pickle=False)
        if str(z["src"]) == src: return z["a"], z["c"]
    J = json.load(open(K + "/kit.json")); L = int(1.1 * SR); W = {}
    def hits(n, st):
        x = sf.read(f"{K}/{n}.flac", dtype="float32", always_2d=True)[0]; o = {}
        for h in J[n]["hits"]:
            y = x[h[2]:h[2] + h[3]]; p = np.abs(y[:, 0]).max(); i = max(0, int(np.argmax(np.abs(y[:, 0]) > .12 * p)) - 60); y = y[i:]; r = 2 ** (st / 12); y = resample_poly(y, 1000, int(round(1000 * r)), axis=0).astype(np.float32)[:L]; f = min(len(y), 1300); y[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))[:, None] ** 2; o.setdefault(h[0], []).append(np.pad(y, ((0, L - len(y)), (0, 0))))
        return o
    S, A = hits("S12", -1.6), hits("S14a", -.8); la = sorted(A); lv = lambda y: np.sqrt((y[:int(.08 * SR)] ** 2).mean()) + 1e-9; R = np.random.default_rng(12); a, c = [], []
    def ir(tau, pre, lo, hi, n):
        m = int(tau * 7 * SR); z = R.standard_normal((m, 2)).astype(np.float32) * np.exp(-np.arange(m) / SR / tau)[:, None]; z = eq(np.pad(z, ((int(pre * SR), 0), (0, 0))), hpf(lo), lpf(hi)); return z / np.sqrt((z ** 2).sum(0))
    near, far = ir(.05, .003, 240, 11000, 0), ir(.13, .012, 300, 8500, 0); cv = lambda y, h: np.stack([oaconvolve(y[:, k], h[:, k])[:L] for k in (0, 1)], 1).astype(np.float32)
    for l in sorted(S):
        al = A[la[min(len(la) - 1, int(round((l / max(S)) * (len(la) - 1))))]]
        for r in range(4):
            y = S[l][r % len(S[l])]; w = al[r % len(al)]; w = w * (lv(y[:, 0]) / lv(w[:, 0])); top = y[:, 0] + .42 * eq(w[:, 0], lpf(2600)); btm = y[:, 1] + .25 * w[:, 1]; oh = y[:, 2:4] + .28 * w[:, 2:4]
            ring = comp(eq(top, hpf(520), lpf(4200)), db(top) - 22, 8, .5, 160, 6, 0, rms=.5); ring *= .8 * lv(top) / lv(ring) * (1 - np.exp(-np.arange(L) / SR / .012)).astype(np.float32)      # 鉄の胴の「カンッ」という響き（520Hz〜4.2kHz）だけを、すこし長く残す
            top = eq(top, pk(247, -6, .9), pk(480, 2, 1.1), pk(900, 4, 1), pk(1450, 4, 1.2), pk(2900, 5, .8), hs(5500, 3)) + ring; oh = eq(oh, pk(247, -6, .9), pk(900, 2, 1.1), pk(1450, 3, 1.2), pk(3200, 3, .8), hs(6500, 1.5)); ms = oh.mean(1, keepdims=True) * .75 + oh * .25; a.append(np.concatenate([oh, ms, cv(oh, near), cv(oh, far)], 1)); c.append(np.stack([top, top, btm], 1))
    a, c = np.stack(a), np.stack(c); q = slice(-4, None); wl = lambda x, w_: np.sqrt((x[:, :int(w_ * SR)] ** 2).mean()) + 1e-9
    for j, w_ in ((0, .08), (2, .08), (4, .25), (6, .35)): a[:, :, j:j + 2] *= wl(ref.a[-ref.rr:, :, j:j + 2], w_) / wl(a[q][:, :, j:j + 2], w_)
    for j in range(3): c[:, :, j] *= wl(ref.c[-ref.rr:, :, j], .08) / wl(c[q][:, :, j], .08)
    np.savez(cache, a=a, c=c, src=src); return a, c
class Inst:
    def __init__(s, n):
        if n == "SnareSteel":
            ref = Inst("Snare"); s.a, s.c = steel(ref); s.n = n; s.L = s.a.shape[1]; s.lay, s.rr = 7, 4; s.rng = [[1, 20], [21, 38], [39, 56], [57, 74], [75, 92], [93, 110], [111, 127]]; s.close = ref.close; w = int(.08 * SR); lv = lambda x: np.array([[db(x[l * 4 + r, :w]) for r in range(4)] for l in range(7)])
            A = lv(s.a[:, :, :2]); s.ga = np.clip(A[-1].mean() - A.mean(1), -14, 14); C = lv(s.c); s.gc = np.clip(C[-1].mean() - C.mean(1), -14, 14); s.last = {}; s.pan = ref.pan; return
        q = IX[n]; s.n = n; s.L = q["slot"]; s.lay = q["layers"]; s.rr = q["rr"]; s.rng = q["ranges"]; m = s.lay * s.rr
        s.a = sf.read(f"{D}/{n}-amb.flac", dtype="float32")[0].reshape(m, s.L, 8); s.c = sf.read(f"{D}/{n}-close.flac", dtype="float32", always_2d=True)[0].reshape(m, s.L, -1) if q["close"] else None; s.close = q["close"]; t = q["trim"]
        for j, k in enumerate(("OH", "MS", "CR", "FR")): s.a[:, :, 2 * j:2 * j + 2] *= 10 ** (t[k] / 20)
        if s.c is not None:
            for j, k in enumerate(q["close"]): s.c[:, :, j] *= 10 ** (t[k] / 20)
        w = int((0.08 if n in SHELL else 0.25) * SR); lv = lambda x: np.array([[db(x[l * s.rr + r, :w]) for r in range(s.rr)] for l in range(s.lay)])
        A = lv(s.a[:, :, :2]); s.ga = np.clip(A[-1].mean() - A.mean(1), -14, 14); C = lv(s.c) if s.c is not None else A; s.gc = np.clip(C[-1].mean() - C.mean(1), -14, 14); s.last = {}
        p = (s.a[-s.rr:, :w, :2] ** 2).mean((0, 1)); s.pan = float((p[1] - p[0]) / (p.sum() + 1e-12))      # 上のマイクで、右にどれだけ寄っているか（-1〜1）
    def pick(s, v, R):
        x = np.clip(v + R.normal(0, 2.5), 1, 127); l = next((i for i, (a, b) in enumerate(s.rng) if x <= b), s.lay - 1); o = s.last.get(l, []); c = [r for r in range(s.rr) if r not in o]; r = int(R.choice(c)); s.last[l] = (o + [r])[-min(4, s.rr - 1):]; return l, r
CURVE = 1.55      # 強さ → 大きさ（64 で約 -9dB、35 で約 -17dB）
vol = lambda v: 10 ** (max(-36.0, 20 * CURVE * np.log10(max(v, 1) / 127)) / 20)
def render(ev, dur, seed=1, trim={}):
    """ev=[(秒, 楽器, 強さ)] → マイクごとの音（辞書）"""
    n = int(dur * SR); B = {k: np.zeros(n, np.float32) for k in ("KIn", "KSub", "S1", "S2", "SB", "Hat", "Ride")}; B.update({k: np.zeros((n, 2), np.float32) for k in ("Tom", "OH", "MS", "CR", "FR")}); R = np.random.default_rng(seed); I = {}
    ev = sorted(ev); by = {}
    for i, (t, k, v) in enumerate(ev): by.setdefault("hat" if k in HATS else k, []).append(i)
    stop = {}      # この音は、いつ、どれくらいで止まるか
    for g, L_ in by.items():
        for a, b in zip(L_, L_[1:]):
            if g == "hat": stop[a] = (ev[b][0], 0.035)
            elif g in SHELL: stop[a] = (ev[b][0], 0.05)
    for i, (t, k, v) in enumerate(ev):
        if k not in I: I[k] = Inst(k)
        s = I[k]; l, r = s.pick(v, R); q = l * s.rr + r; g = vol(v) * 10 ** (trim.get(k, 0) / 20); a0 = int(t * SR); m = min(s.L, n - a0)
        if m <= 0: continue
        e = np.ones(m, np.float32)
        if i in stop:
            z = int((stop[i][0] - t) * SR); f = int(stop[i][1] * SR)
            if z < m: w = min(f, m - z); e[z:z + w] = np.cos(np.linspace(0, np.pi / 2, f))[:w] ** 2; e[z + w:] = 0
        am = s.a[q, :m] * (g * 10 ** (s.ga[l] / 20) * e)[:, None]
        for j, b in enumerate(("OH", "MS", "CR", "FR")): B[b][a0:a0 + m] += am[:, 2 * j:2 * j + 2]
        if s.c is not None:
            cl = s.c[q, :m] * (g * 10 ** (s.gc[l] / 20) * e)[:, None]
            if k == "Kick": B["KIn"][a0:a0 + m] += cl[:, 0]; B["KSub"][a0:a0 + m] += cl[:, 1]
            elif k in ("Snare", "SnareSteel", "SideStick"): B["S1"][a0:a0 + m] += cl[:, 0]; B["S2"][a0:a0 + m] += cl[:, 1]; B["SB"][a0:a0 + m] += cl[:, 2]
            elif k.startswith("Tom"): p = np.clip(s.pan * 1.6, -0.75, 0.75); B["Tom"][a0:a0 + m] += cl * np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)], np.float32) * 1.414
            elif k in HATS: B["Hat"][a0:a0 + m] += cl[:, 0]
            else: B["Ride"][a0:a0 + m] += cl[:, 0]
    B["_pan"] = {k: s.pan for k, s in I.items()}; return B
def events(mid, map_=GM):
    R, N, P = midi.read(mid); return [(t, map_[a], v) for t, d, c, a, v, i in R if c == 9 and a in map_]
# 目標の明るさ（高さごとの量。いちばん大きい所を 0）。jisho＝人間が好きな「眠れない辞書」のドラムを、できあがりの曲の中で測ったもの
TARGET = {"steel_stem": [-2.5, 0, -5.4, -10.6, -17.4, -16.8, -18.2, -14.2, -16.8],      # スチールのスネアの版: 鉄の胴の明るさを、ならして消さないように、中〜高い所を少し高く
          "jisho": [-2.5, 0, -5.1, -10.5, -18.0, -16.4, -17.8, -12.6, -14.3],
          # いつものミックスと仕上げは、高い所ほど持ち上げる（ドラムのステムから、できあがりの曲までに +1〜+9dB。2026-12-27 に測った）。そのぶんを先に引いた、ステム用の目標（ぜんぶ引くと、曲ぜんたいが辞書より 4dB 暗くなったので、高い所は半分だけ引く）
          "jisho_stem": [-2.5, 0, -6.0, -12.3, -20.2, -19.8, -20.8, -15.8, -17.8]}
def match(x, tgt, lim=9.0):
    """高さごとの量を目標に近づける（なめらかな1本の曲線で。上げ下げは lim dB まで）"""
    import scipy.signal as ss
    L = ltas(x); d = np.array(tgt) - (L - L.max()); d -= np.average(d, weights=[1, 2, 2, 1, 1, 1, 1, 1, 1]); d = np.clip(d, -lim, lim); c = [np.sqrt(a * b) for a, b in BANDS]; f = np.linspace(0, SR / 2, 2049); g = 10 ** (np.interp(np.log(np.maximum(f, 20)), np.log(c), d) / 20)
    h = ss.firwin2(1023, f, g, fs=SR); return ss.oaconvolve(x, h[:, None], mode="same", axes=0).astype(np.float32), d
def pan(x, p): return x[:, None] * np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)], np.float32) * 1.414
def clip(x, over):
    """とびぬけた山だけを、まるくつぶす（over dB ぶん。耳には、大きさがそろって聞こえる。4倍の細かさで計算して、にごりを防ぐ）"""
    if over <= 0: return x
    c = np.abs(x).max() * 10 ** (-over / 20); y = resample_poly(x, 4, 1, axis=0); a = np.abs(y); y = np.sign(y) * np.where(a < .6 * c, a, .6 * c + .4 * c * np.tanh((a - .6 * c) / (.4 * c))); return resample_poly(y, 1, 4, axis=0)[:len(x)].astype(np.float32)
def mix(B, tgt="jisho", room=3.0, dry=-3.5, show=True, dens=1.0, cl=5.0):
    """スタジオの手順: 1本ずつ音を作る → 太鼓だけをまとめて、つぶした音をうすく足す → 部屋をつぶして足す → 全体を軽くまとめる → 目標の明るさへ"""
    P = B["_pan"]; g = lambda d: 10 ** (d / 20); S = "キック・スネア" if show else None
    # キック: 胴鳴り（300Hz）を抜き、当たる音（3.5kHz）を出す。外のマイクは低い所だけ
    k = eq(B["KIn"], hpf(32), pk(62, 3, 1.1), pk(330, -7, 0.9), pk(1100, -2, 1), pk(3600, 5, 0.9), hs(8000, 2)); s = eq(B["KSub"], hpf(28), lpf(160), pk(55, 1.5, 1)); k = k + s * g(-2.5); k = gate(k, -46, -14, 120, 90); k = transient(k, 3.5, -2); k = comp(k, -19 - 6 * dens, 4, 14, 80, 6, 2.5 + 2 * dens, rms=1, show=show and "キック")
    # スネア: 上2本＋下（ひびき線）。200Hz の胴、5kHz の当たり
    s1 = B["S1"] * 0.75 + B["S2"] * 0.55; s2 = eq(B["SB"], hpf(180), pk(6500, 2, 0.8)); sn = eq(s1, hpf(85), pk(195, 3, 1.2), pk(480, -4, 1.1), pk(950, -2, 1.4), pk(5200, 4, 0.9), hs(9500, 3)) + s2 * g(-5.5); sn = transient(sn, 2.5, 1.5); sn = comp(sn, -21 - 6 * dens, 4, 7, 110, 6, 3 + 2 * dens, rms=1, show=show and "スネア"); k = clip(k, cl); sn = clip(sn, cl)
    t = eq(B["Tom"], hpf(55), pk(105, 3.5, 1), pk(420, -6, 0.9), pk(4200, 5, 0.9)); t = gate(t, -44, -16, 260, 260); t = comp(t, -20, 4, 12, 160, 6, 2.5, rms=2)
    h = pan(eq(B["Hat"], hpf(420), pk(1000, -3, 1), hs(9000, 1)), P.get("HatTight", -0.3) * 1.5) * g(-3); r = pan(eq(B["Ride"], hpf(380), pk(3500, 1.5, 1)), P.get("Ride", 0.4) * 1.2) * g(-2)
    oh = eq(B["OH"], hpf(170), pk(420, -3.5, 0.8), hs(9000, 3)); oh = comp(oh, -26, 2, 18, 160, 8, 1, rms=8, show=show and "上のマイク"); ms = eq(B["MS"], hpf(130), pk(450, -3, 0.8), hs(9000, 2)) * g(-5)
    cr = eq(B["CR"], hpf(50), pk(480, -4, 0.8), lpf(11000)); cr = comp(cr, -34, 8, 3, 130, 6, 7, rms=2, show=show and "近い部屋"); fr = eq(B["FR"], hpf(110), pk(400, -3, 0.8)); fr = comp(fr, -42, 4, 6, 200, 6, 9, rms=3, show=show and "遠い部屋")
    sh = pan(k, 0) * 0.707 + pan(sn, 0) * 0.707 + t; par = comp(sh.copy(), -34, 10, 1.5, 70, 6, 12, rms=1, show=show and "つぶした音"); par = eq(par, hpf(60), pk(400, -4, 0.8))
    x = sh * g(dry) + par * g(-13) + h + r + oh * g(3.5) + ms * g(2) + cr * g(-10 + room) + fr * g(-7 + room)
    if show: print("  割合:", {a: round(db(b) - db(x), 1) for a, b in (("太鼓", sh), ("つぶし", par * g(-13)), ("ハット", h), ("ライド", r), ("上", oh * g(3.5)), ("中央", ms * g(2)), ("近い部屋", cr * g(-10 + room)), ("遠い部屋", fr * g(-7 + room)))})
    x = comp(x, db(x) + 9 - 4 * dens, 2.5, 24, 120, 8, 0.8, rms=6, hp=90, show=show and "まとめ"); x = sat(x / 0.5, 0.9, 0.5) * 0.5
    if tgt: x, d = match(x, TARGET[tgt]); show and print("  明るさの直し:", np.round(d, 1))
    x = clip(x, cl * 0.6)
    return x
if __name__ == "__main__":
    a = sys.argv; opt = lambda n, d: a[a.index(n) + 1] if n in a else d; ev = events(a[1]); dur = float(opt("--len", max(t for t, _, _ in ev) + 7)); B = render([e for e in ev if e[0] < dur], dur, int(opt("--seed", 1)), json.loads(opt("--trim", "{}")))
    x = mix(B, room=float(opt("--room", 3)), dry=float(opt("--dry", -3.5))); p = np.abs(x).max(); print(f"大きさ {db(x):.1f}dB 山 {p:.2f} 山/平均 {20 * np.log10(p) - db(x):.1f} 左右の相関 {np.corrcoef(x[:, 0], x[:, 1])[0, 1]:.2f}"); x *= min(1, 0.89 / p)
    print("高さごと", np.round(ltas(x) - ltas(x).max(), 1)); sf.write(a[2], x, SR, subtype="PCM_24")
