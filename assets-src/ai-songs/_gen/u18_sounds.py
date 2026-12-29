"""U18-01「ヘリウム」のために、一から計算で作った音（2026-12-30。人間「音は新しい音も使って欲しい」）。録音は使っていない（きみの声だけは、テトの歌を、和音の形に写したもの）
  sneeze   くしゃみの一撃: 息を吸う → 破裂 → 和音が、半音ぶん、ふわっと浮く（この曲の「10センチ」）
  floatch  うき上がる和音: 弾くたびに、半音下から浮いてきて、止まる
  squeak   風船が「きゅっ」と鳴る音（高さを選べる）
  page・shh・pencil・thud   図書室: ページ・「しーっ」・えんぴつ・本を置く音
  tick     メジャーの目盛り（1つごとに半音上がる）
  fuwa     「ふわ」と鳴るリード: 1つ弾くたびに、口の形が「う」から「あ」へ開く（倍音を1つずつ足して作る。言葉のない歌のような音）
  vocode   きみの声: 歌の口の動きを、和音の音に写す（「お大事に」と、和音がしゃべる）"""
import sys, os, functools, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../../../tools/neo"))
import trial as T
from trial import osc, saw, eq, hp, lp, pk, hs, fade, S2, nz, hz, F, SR
from scipy.signal import butter, sosfilt, lfilter
n_ = lambda sec: int(sec * SR); u_ = lambda n: np.arange(n) / SR
semi = lambda s: 2.0 ** (np.asarray(s) / 12)
def put(o, t, x, g=1.0, pan=0.0):
    """時刻 t（秒）に、左右を決めて足す"""
    i = int(round(t * SR)); a = max(0, -i); i = max(0, i); x = x[a:]; e = min(len(x), len(o) - i)
    if e > 0: w = np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * 1.4142; o[i:i + e] += (x[:e] * np.minimum(w, 1.3) * g).astype(F)
def _st(l, r): return np.stack([l, r], 1).astype(F)
def _voices(m, u, bend, det=(-7, 5, 11), ph=0):
    """1つの高さを、少しずれた のこぎり波 3つ（左・右）と、上の丸い音で"""
    f = float(440 * 2 ** ((m - 69) / 12)); R = np.random.default_rng(int(m) * 7 + ph); L = np.zeros(len(u)); Q = np.zeros(len(u))
    for i, c in enumerate(det):
        for ch, s in ((L, 1), (Q, -1)): w = f * semi(bend) * 2 ** (s * c / 1200); ch += (2 * ((np.cumsum(w) / SR + R.random()) % 1) - 1) * (1, .8, .7)[i % 3]
    z = np.sin(2 * np.pi * np.cumsum(f * 2 * semi(bend)) / SR + R.random()) * .5; return L + z, Q + z
def _open(x, f0, f1, tau, n=9):
    """だんだん明るくなる（段に分けて、なめらかにつなぐ）"""
    k = np.linspace(0, 1, n); FQ = f0 * (f1 / f0) ** k; u = u_(len(x)); p = (1 - np.exp(-u / tau)) * (n - 1); y = np.zeros_like(x)
    for q in range(n): w = np.clip(1 - np.abs(p - q), 0, 1).astype(F); y += eq(x, lp(FQ[q])) * w[:, None] if w.max() > 0 else 0
    return y
def floatch(notes, L, rise=1.0, tau=.09, bright=3600, att=.02, rel=.12, seed=0):
    """うき上がる和音: rise 半音下から入って、tau 秒くらいで浮いてくる。のびると、ゆっくりゆれる"""
    n = n_(L + rel); u = u_(n); v = np.clip((u - .35) / .5, 0, 1) * .10 * np.sin(2 * np.pi * 4.6 * u); b = -rise * np.exp(-(u / tau) ** 1.25) + v; o = np.zeros((n, 2))
    for i, m in enumerate(notes): l, r = _voices(m, u, b + .02 * np.sin(2 * np.pi * (.7 + .13 * i) * u + i), ph=seed + i); o += np.stack([l, r], 1) * (1.0 if i else 1.1)
    e = np.minimum(1, u / att) * (.62 + .38 * np.exp(-u / .22)) * np.clip((L + rel - u) / rel, 0, 1) ** 1.5; return (_open(eq(o.astype(F), hp(170)), 620, bright, .06) * e[:, None] / (3.2 * len(notes) ** .5)).astype(F)
def sneeze(notes, L=1.1, big=1.0, up=1.0, seed=1):
    """くしゃみの一撃。返り値の 0.16 秒の所が、破裂の瞬間。notes は、浮いたあとの（新しい高さの）和音"""
    p = n_(.16); n = p + n_(L + .4); o = np.zeros((n, 2), F); a = u_(p); q = eq(nz(.17, 40 + seed)[:p], hp(1300), lp(6800)) * ((a / .16) ** 2.6 * np.minimum(1, (.16 - a) / .012))[:, None].astype(F); o[:p] += q * .30 * big      # 吸う
    m = n_(.5); u = u_(m); b = eq(nz(.51, 60 + seed)[:m], hp(650), lp(9800), pk(3300, 5, .8)) * (np.minimum(1, u / .0012) * (np.exp(-u / .034) + .22 * np.exp(-u / .11)))[:, None].astype(F); o[p:p + m] += b * .85 * big      # 「シュッ」
    th = np.sin(2 * np.pi * np.cumsum(62 + 150 * np.exp(-u / .022)) / SR) * np.exp(-u / .075); o[p:p + m] += S2(np.tanh(th * 1.6)) * .62 * big      # 体が、ぴょんと跳ねる
    w = n_(L + .4); u = u_(w); s = -up + up * (1 - np.exp(-(u / (.30 * L)) ** 1.7)) + np.clip((u - .4 * L) / .3, 0, 1) * .14 * np.sin(2 * np.pi * 5.0 * u); c = np.zeros((w, 2))
    for i, k in enumerate(notes): l, r = _voices(k, u, s, det=(-9, 6, 13), ph=seed * 9 + i); c += np.stack([l, r], 1)
    e = np.minimum(1, u / .012) * (.55 + .45 * np.exp(-u / .1)) * np.clip((L + .4 - u) / .45, 0, 1) ** 1.3; c = _open(eq(c.astype(F), hp(210)), 800, 6200, .25 * L) * (e / (3.0 * len(notes) ** .5))[:, None].astype(F); o[p:p + w] += c[:n - p] * .95; return o
def squeak(m, L=.085, seed=0):
    """風船をこする「きゅっ」: 高さがすばやく上がって、こすれて細かくふるえる"""
    n = n_(L + .02); u = u_(n); R = np.random.default_rng(seed + 11); f = float(440 * 2 ** ((m - 69) / 12)); g = f * semi(-3.6 * np.exp(-u / .014) + 1.1 * (u / L) ** 2); ph = 2 * np.pi * np.cumsum(g) / SR; j = 150 * (1 + .25 * np.cumsum(R.standard_normal(n)) / n ** .5); gr = .5 + .5 * np.sign(np.sin(2 * np.pi * np.cumsum(j) / SR)) * .8
    y = np.tanh(2.6 * np.sin(ph) + 1.1 * np.sin(2 * ph + .6)) * gr * np.minimum(1, u / .004) * np.clip((L + .015 - u) / .015, 0, 1) * np.sin(np.pi * np.clip(u / (L + .015), 0, 1)) ** .4; return eq(S2(y), hp(500), pk(2400, 5, 1), lp(8200)) * .5
VW = dict(u=((370, 900, 2650, 3900), (0, -11, -27, -34)), a=((880, 1380, 2950, 4250), (0, -4, -13, -19)), o=((520, 930, 2800, 3950), (0, -6, -22, -28)), i=((330, 2500, 3300, 4400), (0, -13, -15, -22)), e=((560, 2050, 2950, 4250), (0, -9, -14, -20)))
def fuwa(m, L, v=1.0, a="u", b="a", tm=.10, frm=0.0, vib=.20, breath=.5, seed=0, rel=.13):
    """口の形が a から b へ開くリード。frm: 何半音はなれた所から、すべって入るか"""
    n = n_(L + rel); u = u_(n); c = np.arange(0, n + 64, 64); uc = c / SR; q = 1 - np.exp(-(uc / tm) ** 1.5); R = np.random.default_rng(seed * 31 + int(m)); o = np.zeros((n, 2)); f0 = 440 * 2 ** ((m - 69) / 12)
    F1, G1, F2, G2 = (np.array(x, float) for x in (*VW[a], *VW[b])); Fk = F1 * (F2 / F1) ** q[:, None]; Gk = 10 ** ((G1 + (G2 - G1) * q[:, None]) / 20); Bk = np.array([95, 120, 190, 280.])
    bend = frm * np.exp(-u / .035) + vib * np.clip((u - .22) / .30, 0, 1) * np.sin(2 * np.pi * 5.4 * u + R.random()) + .03 * np.sin(2 * np.pi * 2.1 * u + 6 * R.random())
    for d, pl in ((-9, (1, .35)), (1.5, (.75, .75)), (8, (.35, 1))):
        ph = 2 * np.pi * np.cumsum(f0 * semi(bend + d / 100)) / SR
        for h in range(1, int(9500 / f0) + 1):
            A = (Gk / (1 + ((f0 * h - Fk) / Bk) ** 2) ** .5).sum(1) * h ** -.55 + .10 * h ** -1.3; y = np.interp(np.arange(n), c, A) * np.sin(h * ph + 6.28 * R.random()); o[:, 0] += y * pl[0]; o[:, 1] += y * pl[1]
    e = np.minimum(1, u / .016) ** .8 * (.80 + .20 * np.exp(-u / .16)) * np.clip((L + rel - u) / rel, 0, 1) ** 1.6; o *= e[:, None]; k = n_(.075); w = u_(k)
    o[:k] += eq(nz(.08, seed + 71)[:k], hp(900), pk(1700, 5, .8), lp(6500)) * (np.sin(np.pi * w / .075) ** 1.2)[:, None] * .35 * breath; return (o * .28 * v).astype(F)
def page(seed=0, soft=1.0):
    """ページをめくる: 紙がしなって、「ぱらっ」と落ちる"""
    n = n_(.42); u = u_(n); R = np.random.default_rng(seed + 21); z = nz(.43, seed + 22)[:n]; e = .35 * np.exp(-((u - .07) / .045) ** 2) + np.exp(-((u - .205) / .018) ** 2) + .55 * np.exp(-((u - .26) / .03) ** 2); k = np.repeat(R.uniform(.25, 1, n // 90 + 1), 90)[:n]; k = lfilter([.02], [1, -.98], k)
    return (eq(z * (e * k)[:, None].astype(F), hp(1100), pk(3600, 4, .8), lp(9000)) * 1.5 * soft).astype(F)
def shh(L=.3, seed=0):
    """「しーっ」（ハイハットのかわり）"""
    n = n_(L); u = u_(n); return (eq(nz(L + .01, seed + 31)[:n], hp(2600), pk(4300, 8, 1.2), pk(7600, 3, 1), lp(11000)) * (np.minimum(1, u / .035) * np.clip((L - u) / (.45 * L), 0, 1))[:, None].astype(F) * .5).astype(F)
def pencil(k=5, step=.052, seed=0):
    """えんぴつで書く「かりかり」"""
    n = n_(k * step + .06); o = np.zeros((n, 2), F); R = np.random.default_rng(seed + 41)
    for i in range(k): m = n_(.042); u = u_(m); x = eq(nz(.05, seed * 13 + i)[:m], hp(2000), pk(5200, 6, 1), lp(10500)) * (np.sin(np.pi * u / .042) ** .7 * R.uniform(.5, 1))[:, None].astype(F); put(o, i * step + R.normal(0, .004), x, .55, .15 * (-1) ** i)
    return o
def thud(seed=0, w=1.0):
    """本を置く「どさっ」（辞書のおもり）"""
    n = n_(.42); u = u_(n); y = np.sin(2 * np.pi * np.cumsum(58 + 95 * np.exp(-u / .016)) / SR) * np.exp(-u / .085) * 1.0; x = S2(np.tanh(1.5 * y)) * .8 * w + eq(nz(.43, seed + 51)[:n], hp(250), lp(3200)) * (np.minimum(1, u / .002) * np.exp(-u / .03) + .15 * np.exp(-((u - .09) / .03) ** 2))[:, None].astype(F) * .55; return x.astype(F)
def tick(m, seed=0):
    """メジャーの目盛り「チッ」"""
    n = n_(.12); u = u_(n); f = float(440 * 2 ** ((m - 69) / 12)); y = sum(a * np.sin(2 * np.pi * f * r * u) * np.exp(-u / t) for r, a, t in ((1, .8, .030), (2.76, .45, .012), (5.4, .25, .006))) * np.minimum(1, u / .0008); return (S2(y) * .5 + eq(nz(.13, seed + 61)[:n], hp(4000)) * np.exp(-u / .003)[:, None].astype(F) * .3).astype(F)
def vocode(mod, car, bands=30, lo=130, hi=9500, noise=.22):
    """mod（歌）の口の動きを、car（和音）に写す"""
    m = mod.mean(1); c = car.mean(1) if car.ndim > 1 else car; E = np.geomspace(lo, hi, bands + 1); n = len(m); o = np.zeros(n); R = np.random.default_rng(5); w = R.standard_normal(n) * np.sqrt((c ** 2).mean()); env = lambda x, t: sosfilt(butter(2, 1 / (2 * np.pi * t), fs=SR, output="sos"), np.abs(x))
    for i in range(bands):
        a, b = E[i], E[i + 1]; s = butter(2, [a / 1.02, min(b * 1.02, SR * .47)], "bp", fs=SR, output="sos"); x = sosfilt(s, m); g = np.maximum(env(x, .006 if a > 1500 else .010), 0); k = noise * (0 if a < 2600 else min(1, (a - 2600) / 2500)); y = sosfilt(s, c * (1 - .7 * k / max(noise, 1e-6)) + w * k * 4); y = y / (np.sqrt((y ** 2).mean()) + 1e-9); o += y * g
    return o.astype(F)
