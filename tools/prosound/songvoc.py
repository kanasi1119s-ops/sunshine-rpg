#!/usr/bin/env python3
"""songkit で書いた曲に、テトの歌を入れる道具: 歌の楽譜 → 調声 → 歌わせる → 音色をととのえる → 伴奏に合わせて大きさを動かす
使い方（台本から）:
  VX = Vox(s, SC, AT, KIND); VX.sing("voc", notes, voice="cute", tune=関数, vib={…})      # notes=[(拍, 長さ, 高さ, かな)]
  h = VX.under(notes, 小節 → 和音の音, はじめ, おわり); VX.sing("voc2", h, …)                 # 下のハモリ
  混ぜるときは songrun.py が、treat（音色）→ ride（場面ごとの「歌 − 伴奏」の差をそろえる）→ space（ひびき）の順にかける
歌の声・調声の決まりは assets-src/ai-songs/_gen/vt3x_lib.py（TETO_VOICES・vocal_polish・sing_ends）と同じ。歌わせるのは tools/singer/sing.py"""
import sys, os, json, re, hashlib, subprocess, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, ROOT + "/assets-src/ai-songs/_gen"]
from dsp import *; from dsp import plate as _plate; import synth as W
NM = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]; nm = lambda p: f"{NM[p % 12]}{p // 12 - 1}"
class Scenes:
    """vt3x_lib の道具が読む、場面の表"""
    beats = 4
    def __init__(s, bpm, SC, AT, KIND): s.bpm = bpm; s.scenes = [(n, AT[n], l, KIND.get(n, "verse")) for n, l in SC]; s.nb = sum(l for _, l in SC)
    def scene_of(s, b):
        for n, b0, L, k in s.scenes:
            if b0 <= b < b0 + L: return n, b - b0, L, k
        n, b0, L, k = s.scenes[-1]; return n, L - 1, L, k
    def sc(s, name): return next(list(range(b0, b0 + L)) for n, b0, L, k in s.scenes if n == name)
def parse(js, which=0, shift=0.0, tr=0):
    """作曲ソフトの曲（JSON）の歌 → [(拍, 長さ, 高さ, かな)]"""
    o = []; t = 0.0; P = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    for k in js["vocals"][which]["notes"].split():
        q = k.split(":"); L = float(q[1]); m = re.match(r"([A-G])([#b]?)(-?\d)", q[0])
        if m: o.append((round(t + shift, 4), L, P[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]] + 12 * (int(m[3]) + 1) + tr, q[2]))
        t += L
    return o
class Vox:
    def __init__(v, song, SC, AT, KIND): v.s = song; v.S = Scenes(song.bpm, SC, AT, KIND); v.N = {}
    def w(v, b): return (v.s.sec(b) - v.s.t0) / v.s.b                       # はね・だんだんおそく、を入れた拍
    def tokens(v, N):
        o = []; t = 0.0
        for b, d, p, k in sorted(N):
            a, z = v.w(b), v.w(b + d); g = a - t
            while g > 1e-4: o.append(f"R:{min(g, 16):.4f}"); g -= min(g, 16)
            o.append(f"{nm(p)}:{z - a:.4f}:{k}"); t = z
        return " ".join(o + [f"R:{max(.5, v.S.nb * 4 - t):.4f}"])
    def under(v, N, pcs, a, z, lo=55, table=((3, 0), (4, 0), (5, 1.2), (6, 5), (7, 2.4), (8, .6), (9, .6)), up=False):
        """a〜z 拍の歌に、和音の音で下（up=True なら上）に重ねる声。pcs(小節) → 和音の音（0〜11）。3度・6度を先に、前の音の近くへ"""
        o = []; pv = None
        for b, d, p, k in sorted(N):
            if not a - 1e-6 <= b < z - 1e-6: continue
            C = pcs(b, d); best = None
            for iv, c in table:
                q = p + iv if up else p - iv
                if q % 12 not in C or q < lo or q > 79: continue
                c += .18 * abs(q - pv) if pv is not None else 0
                if best is None or c < best[0]: best = (c, q)
            if best: pv = best[1]; o.append((b, d, pv, k))
        return o
    def chops(v, st, N, gate=.32, lead=.045, **o):
        """歌のかけら（ボーカルチョップ）: 本物の歌声で短く歌わせて、1つずつ、頭と終わりを切りそろえ、ステム st にする。gate＝鳴らす長さ（拍）。歌のない山のフックや、合いの手に使う"""
        raw = st + "0"; v.sing(raw, N, **o); s = v.s; f = s.path(st); key = f"{open(s.path(raw) + '.key').read()}/{gate}/{lead}/1"
        if os.path.exists(f) and os.path.exists(f + ".key") and open(f + ".key").read() == key: return
        x = sf.read(s.path(raw), dtype="float32", always_2d=True)[0]; y = np.zeros_like(x); a = int(lead * SR); f1, f2 = int(.006 * SR), int(.028 * SR)
        for b, d, p, w in sorted(N):
            i = int(s.sec(b) * SR) - a; n = a + int(min(d * .97, gate) * s.b * SR)
            if i < 0 or i + n > len(x) or n < f1 + f2: continue
            q = x[i:i + n].copy(); q[:f1] *= np.linspace(0, 1, f1)[:, None]; q[-f2:] *= (np.cos(np.linspace(0, np.pi / 2, f2)) ** 2)[:, None]; r = np.sqrt((q ** 2).mean()) + 1e-6; y[i:i + n] += q * min(3.0, .12 / r)      # 1つずつ、大きさをそろえる
        sf.write(f, y, SR, subtype="PCM_24"); open(f + ".key", "w").write(key)
    def sing(v, st, N, voice="cute", tune=None, vib=None, dyn=None, polish=None, human=.5, more=None, ends=True, log=print):
        """歌わせて、ステム st にする（楽譜と調声が同じなら、前の歌を使う）"""
        from vt3x_lib import teto_voice, remark, vocal_polish, sing_ends; import contextlib, io
        v.N[st] = sorted(N); s = v.s; path = f"{s.work}/{st}.vocal.json"; js = dict(title=st, bpm=s.bpm, beats=4, chords="C", parts=[], sections=[dict(kind=k, bars=L) for _, _, L, k in v.S.scenes], vocals=[dict(voice="teto", notes=v.tokens(N), volume=1.0, pan=0, reverb=0.0, vibrato=30)])
        json.dump(js, open(path, "w"), ensure_ascii=False); buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            teto_voice(path, voice); tune and remark(path, v.S, tune); vocal_polish(path, v.S, vib or {}, **{**dict(scoop=.12, slash=.4, vib_min_beats=1.25, vib_start=.42, auto=.55, breaths=0.0, head_fade=.06), **(polish or {})})
            j = json.load(open(path)); m = j["vocals"][0]; m["dynamics"] = dyn or []; m["debreath"] = .5; m["softCons"] = 0.0; m["reverb"] = 0.0; json.dump(j, open(path, "w"), ensure_ascii=False)
            if ends: sing_ends(path, v.S, human=human, throw=0.0)
            m_ = dict(more or {})
            if m_.get("draw"): m_["draw"] = [[round(v.w(b_), 4), d_] for b_, d_ in m_["draw"]]      # 1音ずつの音程の線（tuning.py）。拍は、はね を入れた拍に直す
            j = json.load(open(path)); j["vocals"][0].update(m_); j["vocals"][0].setdefault("declick2", 1.0); json.dump(j, open(path, "w"), ensure_ascii=False)
        key = hashlib.md5(open(path, "rb").read()).hexdigest() + f"/{s.dur:.3f}"; f = s.path(st)
        if os.path.exists(f) and os.path.exists(f + ".key") and open(f + ".key").read() == key: return f
        import time; t = time.time(); w = f"{s.work}/{st}.wav"; r = subprocess.run([sys.executable, ROOT + "/tools/singer/sing.py", "render", path, w, "--sr", str(SR)], capture_output=True, text=True, env={**os.environ, "SUNSHINE_VOICEBANKS": os.environ.get("SUNSHINE_VOICEBANKS", "/home/claude/voicebanks"), "HF_HOME": "/tmp/hf"})
        assert r.returncode == 0 and os.path.exists(w), r.stdout[-800:] + r.stderr[-1500:]
        x = sf.read(w, dtype="float32", always_2d=True)[0]; os.remove(w); n = int(s.dur * SR); o = np.zeros((n, 2), np.float32); i = int(s.t0 * SR); m = min(len(x), n - i); o[i:i + m] = x[:m, :2] if x.shape[1] > 1 else x[:m].repeat(2, 1); pk_ = float(np.abs(o).max()) or 1; sf.write(f, o * (.9 / pk_), SR, subtype="PCM_24"); open(f + ".key", "w").write(key); log(f"  歌 {st}: {len(N)}音 {time.time() - t:.0f}秒"); return f
    def resib(v, st, kana=("さ",), db=-8.0, span=(-.09, .058), seed=1):
        """ささやく声の「さ」を、息の音から作りなおす（2026-12-28「平熱」）。もとの声は、息の音と母音のあいだに 0.1 秒のすき間があって、「あ」「か」に聞こえた。もとの子音を消して、母音まで切れ目なく続く息の音に取りかえる。歌わせたあとに1回だけかける（使う曲だけ）"""
        s = v.s; f = s.path(st); k0 = open(f + ".key").read() + f"/{kana}/{db}/{span}"; g = f + ".resib"
        if os.path.exists(g) and open(g).read() == k0: return
        x = sf.read(f, dtype="float32", always_2d=True)[0]; R = np.random.default_rng(seed); ln = span[1] - span[0]; m = int(ln * SR); u = np.arange(m) / SR; c = 0
        for b, d, p, w in v.N[st]:
            if w not in kana: continue
            t0 = s.sec(b); q = x[int((t0 + .1) * SR):int((t0 + .1 + min(.4, d * .3)) * SR)]; r = np.sqrt((q ** 2).mean() + 1e-12); i, j = int((t0 - .13) * SR), int((t0 + .05) * SR); e = j - i
            x[i:j] *= np.clip(np.maximum(np.linspace(1, -8, e), np.linspace(-14, 1, e)), 0, 1)[:, None].astype(np.float32); n = R.standard_normal(m).astype(np.float32); y = eq(n, hpf(5000), hpf(5000), lpf(10500)) + .35 * eq(n, hpf(3000), lpf(5200))
            y *= r * 10 ** (db / 20) / np.sqrt((y ** 2).mean()); y *= np.clip(u / .03, 0, 1) * np.clip((ln - u) / .03, 0, 1); i = int((t0 + span[0]) * SR); x[i:i + m] += y[:, None].astype(np.float32); c += 1
        sf.write(f, x, SR, subtype="PCM_24"); open(g, "w").write(k0); [os.remove(q) for q in (f"{s.work}/{st}.treated.flac", f"{s.work}/{st}.treated.flac.key") if os.path.exists(q)]; print(f"  「さ」を作りなおした: {st} {c}音", flush=True)
# ---- 音色 ----
def _on(x, h=441): m = np.abs(x).max(1); k = len(m) // h; e = m[:k * h].reshape(k, h).max(1); return np.repeat(e > e.max() * .02, h)
def deess(x, f=7200, amt=5.0, over=-9):
    """サ行のとがりだけを、その瞬間だけおさえる"""
    b = eq(x, hpf(f * .72), lpf(f * 1.45)); h = 220; k = len(x) // h; e = np.sqrt((b[:k * h].mean(1).reshape(k, h) ** 2).mean(1) + 1e-12); a = np.sqrt((x[:k * h].mean(1).reshape(k, h) ** 2).mean(1) + 1e-12); a = np.maximum(a, np.percentile(a, 70) * .5); d = 20 * np.log10(e / a) - over; g = np.clip(d * .7, 0, amt); g = np.convolve(g, np.hanning(7) / np.hanning(7).sum(), "same"); G = np.interp(np.arange(len(x)), np.arange(k) * h + h / 2, g); return x + b * (10 ** (-G / 20) - 1)[:, None].astype(np.float32)
def treat(x, bright=0.0, body=0.0, back=False, ds=None):
    """歌の音色: 低いこもりを切る → 速い圧縮で山をそろえる → ゆっくりの圧縮で句をそろえる → サ行をおさえる → 言葉の帯域と空気感を少し。back＝うしろの声（やわらかく）"""
    x = eq(x, hpf(115), hpf(90), pk(290, -1.6 + body, 1.0), pk(1050, -.8, 1.1)); q = x[np.abs(x).max(1) > np.abs(x).max() * .02]; r = db(q)
    x = comp(x, r + 3, 3.2, 5, 85, 8, 0, rms=2, hp=120); x = comp(x, r - 1, 1.8, 28, 240, 10, 0, rms=12, hp=120); z = comp(x.copy(), r - 14, 6, 4, 120, 6, 0, rms=4, hp=120); z *= 10 ** ((db(q) - 9 - db(z[np.abs(z).max(1) > 1e-3])) / 20); x = x + z      # 並列の圧縮（小さい音をささえる）
    b = eq(x, hpf(800), lpf(3200)); zz = np.abs(b).max() + 1e-9; x = x + (sat(b / zz * 2.2, 1.6, 1.0, asym=.08, os_=4) / 2.2 * zz - b) * .55      # 言葉の帯域に、うすい倍音
    x = deess(x, 7200, (6.0 if not back else 9.0) if ds is None else ds, -10) if ds != 0 else x; x = eq(x, pk(3400, 1.0 + bright, .9), hs(9500, 1.2 + bright, .7)) if not back else eq(x, hpf(180), pk(2600, -1.5, .9), hs(7000, -2.5)); return x
def air(x, tgt=-19.0, lo=8000, most=16.0):
    """歌の、とても高い所（8kHz〜）のきらめき。雑音は足さず、声の 3.8〜8kHz から倍音を作って、歌ぜんたいより tgt dB 下になるまで足す。
    もとから高い所が出ている瞬間（サ行など）には足さない。声のない所にも足さない（2026-12-28: 見本の歌は −16〜−19dB、うちの歌は −29dB だった）"""
    m = np.abs(x).max() + 1e-9; b = eq(x, hpf(3800), hpf(3800), lpf(8000)); z = np.abs(b).max() + 1e-9; h = sat(b / z * 3.0, 3.2, 1.0, asym=.18, os_=4); h = eq(h, hpf(lo), hpf(lo * .95), lpf(16500)); w = 441; n = len(x) // w
    P = lambda y: 10 * np.log10((y[:n * w].mean(1).reshape(n, w) ** 2).mean(1) + 1e-12); e, eh, ea = P(x), P(eq(x, hpf(lo), hpf(lo))), P(h); top = np.percentile(e[e > e.max() - 40], 85) if (e > e.max() - 40).any() else 0; on = e > top - 26; body = P(eq(x, lpf(1500))); on &= body > e - 9      # 声（母音）が鳴っている所だけ
    want = 10 ** ((e + tgt) / 10) - 10 ** (eh / 10); g = np.where(on & (want > 0), np.sqrt(np.maximum(want, 0) / 10 ** (ea / 10)), 0); g = np.minimum(g, 10 ** (most / 20) * np.median(g[g > 0]) if (g > 0).any() else 0); k = np.hanning(9); g = np.convolve(g, k / k.sum(), "same"); g = np.interp(np.arange(len(x)), np.arange(n) * w + w / 2, g); return x + h * g[:, None].astype(np.float32)
def space(B, V, depth=6.0, lo=350, hi=9000, n=2048, hop=512, block=240):
    """歌のために、伴奏の場所をあける（2026-12-29）: 歌が鳴っている瞬間だけ、歌と同じ高さの帯を、伴奏から depth dB まで引く。歌を大きくしなくても、言葉が聞き取れる。伴奏のほかの高さと、歌のない所は、変わらない"""
    w = np.hanning(n + 1)[:-1].astype(np.float32); f = np.fft.rfftfreq(n, 1 / SR); L = len(B); v = V.mean(1); K = int(np.ceil(L / hop)) + 1; pad = n; Bp = np.pad(B, ((pad, pad + n), (0, 0))); vp = np.pad(v, (pad, pad + n)); o = np.zeros_like(Bp); nrm = np.zeros(len(Bp), np.float32)
    E = np.unique(np.concatenate([[0], np.searchsorted(f, 100 * 2 ** (np.arange(0, 8, 1 / 3))), [len(f)]])); bi = np.repeat(np.arange(len(E) - 1), np.diff(E)); ce = np.array([f[a:b].mean() for a, b in zip(E, E[1:])]); W = np.clip(np.interp(np.log2(ce + 1), np.log2([lo * .5, lo * 1.6, hi, hi * 1.6]), [0, 1, 1, .4]), 0, 1); W[ce < lo * .6] = 0
    N = (len(Bp) - n) // hop; g0 = np.zeros(len(E) - 1); r_at, r_rl = np.exp(-hop / (.012 * SR)), np.exp(-hop / (.075 * SR))
    for s in range(0, N, block):
        I = np.arange(s, min(N, s + block)); ix = I[:, None] * hop + np.arange(n)[None]; X = np.fft.rfft(Bp[ix] * w[None, :, None], axis=1); Y = np.abs(np.fft.rfft(vp[ix] * w[None], axis=1)) ** 2; P = (np.abs(X) ** 2).mean(2); pv = np.add.reduceat(Y, E[:-1], axis=1); pb = np.add.reduceat(P, E[:-1], axis=1); r = np.sqrt(pv / (pv + pb * .5 + 1e-12)) * W[None]; g = np.zeros_like(r)
        for q in range(len(I)): c = np.where(r[q] > g0, r_at, r_rl); g0 = c * g0 + (1 - c) * r[q]; g[q] = g0
        G = 10 ** (-depth * g / 20); G = G[:, bi]; k_ = np.hanning(11)[1:-1]; k_ /= k_.sum(); G = np.apply_along_axis(lambda z: np.convolve(np.pad(z, 4, "edge"), k_, "valid"), 1, G) if False else G; Z = np.fft.irfft(X * G[:, :, None], n, axis=1).astype(np.float32) * w[None, :, None]
        for q, i in enumerate(I): o[i * hop:i * hop + n] += Z[q]; nrm[i * hop:i * hop + n] += w * w
    return (o / np.maximum(nrm, 1e-3)[:, None])[pad:pad + L].astype(np.float32)
def double(x, a=.8, d=(.012, .019), seed=(0., 1.7)):
    """左右に、少しずれた写しを2本（音の高さが数セントゆれて、べつの人に聞こえる）"""
    m = x.mean(1); t = np.arange(len(m)) / SR; o = np.zeros((len(m), 2), np.float32)
    for c, (d0, rt, ph) in enumerate(((d[0], .31, seed[0]), (d[1], .43, seed[1]))): i = np.arange(len(m)) - (d0 + .0016 * np.sin(2 * np.pi * rt * t + ph)) * SR; o[:, c] = np.interp(i, np.arange(len(m)), m, left=0) * a
    return o
def kw(z):
    """耳の感じ方に近い重み（tools/vt3/vocal_clarity.py と同じ）"""
    from scipy.signal import butter
    z = sosfilt(butter(2, 100, "hp", fs=SR, output="sos"), z.mean(1)); return z + .6 * sosfilt(butter(1, 1500, "hp", fs=SR, output="sos"), z)
def ride(M, V, B, N, target, gap=.75, most=6.0, hold=None):
    """句ごとに「歌 − 伴奏」（dB）を target(拍) にそろえる、なめらかな上げ下げ。N＝歌の音
    hold: 伴奏が急に消える所で、歌までいっしょに小さくならないように、まわりの句（前後3つ）より、この dB より下げない"""
    N = sorted(N); P = []; w = 2205; kv, kb = kw(V), kw(B); k = len(kv) // w; ev = (kv[:k * w].reshape(k, w) ** 2).mean(1); eb = (kb[:k * w].reshape(k, w) ** 2).mean(1); top = np.percentile(ev[ev > ev.max() * 1e-3], 90) if (ev > 0).any() else 1
    for b, d, p, _ in N:
        if P and b - P[-1][1] < gap and b + d - P[-1][0] <= 9: P[-1][1] = b + d
        else: P.append([b, b + d])
    R = []
    for a, z in P:
        i, j = M.smp(a) // w, max(M.smp(a) // w + 2, M.smp(z) // w); on = ev[i:j] > top * .01
        if j > k or on.sum() < 2: R.append((a, z, np.nan)); continue
        R.append((a, z, target((a + z) / 2) - 10 * np.log10(ev[i:j][on].mean() / max(1e-12, eb[i:j][on].mean())), 10 * np.log10(ev[i:j][on].mean())))
    g = np.array([r[2] for r in R]); med = np.nanmedian(g); g = np.where(np.isnan(g), med, np.clip(g, med - most, med + most)); X, Y = [], []
    if hold is not None and len(R) > 3:
        o = np.array([r[3] if len(r) > 3 else np.nan for r in R]) + g
        for i in range(len(R)):
            m = np.nanmedian(o[max(0, i - 3):i + 4])
            if o[i] < m - hold: g[i] += m - hold - o[i]
    for (a, z, *_), q in zip(R, g): X += [M.smp(a) - int(.03 * SR), M.smp(z) + int(.02 * SR)]; Y += [q, q]
    X = np.maximum.accumulate(np.array(X, float) + np.arange(len(X)) * 1e-3); c = np.interp(np.arange(len(V)), X, Y); return 10 ** (c / 20)[:, None].astype(np.float32) if False else (10 ** (c / 20)).astype(np.float32)[:, None]
def balance(M, V, B, SC, AT, N):
    """場面ごとの「歌 − 伴奏」（dB）"""
    w = 2205; kv, kb = kw(V), kw(B); o = {}
    for n, l in SC:
        i, j = M.smp(AT[n] * 4), M.smp((AT[n] + l) * 4); k = (j - i) // w
        if k < 4 or not any(AT[n] * 4 - .1 <= b < (AT[n] + l) * 4 for b, *_ in N): continue
        a = (kv[i:i + k * w].reshape(k, w) ** 2).mean(1); b = (kb[i:i + k * w].reshape(k, w) ** 2).mean(1); on = a > a.max() * .01; o[n] = round(float(10 * np.log10(a[on].mean() / max(1e-12, b[on].mean()))), 1)
    return o
