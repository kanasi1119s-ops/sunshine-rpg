#!/usr/bin/env python3
"""neo の歌: テトの声を、音程の線を1音ずつ書いて歌わせる。拍ではなく秒で書くので、わずかな前のめり・もたつきも、そのまま入る
  T = Teto(); x = T.sing([(秒, 長さ, "C#5", "つ", "印"), …], 全体の秒, kind="clear", mode="")
  印: / 下からすくう  ^ 上から入る  \\ 終わりを落とす  V 大きく落とす  U 終わりで裏返る  ~ 前の音からゆっくりすべる  0 機械のように まっすぐ  v ゆらす  ! 強く  ? 弱く
  mode: whisper（ささやき） robot（まっすぐで、かたい声） beast（低い怪物の声。低音の楽器として使う）
  vox(x) … 前に出す歌の仕上げ。words(音の並び) … 声だけを機械に聞き取らせる"""
import os, sys, copy, hashlib, pickle, contextlib, io, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, ROOT + "/tools/singer"]
from neo import *
os.environ.setdefault("SUNSHINE_VOICEBANKS", "/home/claude/voicebanks")
import sing as S, pyworld as _pw
KIND = {"clear": dict(blend=dict(voice="teto-soft", amount=.22), formant=1.075, breathy=0.0, air=4.0, eq=[["peak", 220, .8, 2], ["peak", 1600, 1.2, 1.5], ["peak", 2000, 2.0, 7], ["hshelf", 6500, .7, 9]]),
        "cute": dict(blend=dict(voice="teto-soft", amount=.12), formant=1.13, breathy=0.0, air=4.5, eq=[["peak", 220, .8, 1], ["peak", 1600, 1.2, 2], ["peak", 2600, 2.0, 7], ["hshelf", 6500, .7, 9]]),
        "soft": dict(blend=dict(voice="teto-soft", amount=.75), formant=1.04, breathy=.3, air=5.0, eq=[["peak", 220, .8, 1], ["peak", 2000, 2.0, 5], ["hshelf", 6500, .7, 9]]),
        "cool": dict(blend=dict(voice="teto-soft", amount=.35), formant=.985, breathy=.06, air=3.0, eq=[["peak", 250, .8, 2], ["peak", 1400, 1.2, 1.5], ["peak", 2000, 2.0, 6], ["hshelf", 6500, .7, 7]])}
BASE = dict(voice="teto", consonant=1.25, hCons=1.9, zCons=2.0, sCons=1.3, consMain=1, burst=1.5, hiClean=.8, headFade=.03, debreath=.5, declick=1.0, deess=-3.0, endRelease=.35, endDecay=2.0, legato=0.0)
class _PW:
    """声を作る最後の所だけを入れかえる（ささやき・ロボット・怪物）"""
    mode = ""
    def __getattr__(s, k): return getattr(_pw, k)
    def synthesize(s, f0, sp, ap, sr, fp):
        if s.mode == "whisper": f = np.linspace(0, sr / 2, sp.shape[1]); return _pw.synthesize(np.zeros_like(f0), np.ascontiguousarray(sp * np.clip(f / 900, .02, 1.6)[None] ** 1.2), np.ones_like(ap), sr, fp)
        if s.mode == "robot": return _pw.synthesize(f0, sp, np.ascontiguousarray(np.clip(ap * .35, 1e-3, 1)), sr, fp)
        if s.mode == "beast": return _pw.synthesize(f0, sp, np.ascontiguousarray(np.clip(ap * .15, 1e-3, 1)), sr, fp)
        return _pw.synthesize(f0, sp, ap, sr, fp)
S.pw = _PW(); S.parse_notes = lambda x: copy.deepcopy(x)
def curve(ev, total, rng, vd):
    n = int(total * 200) + 2; t = np.arange(n) * .005; cur = np.full(n, np.nan); rb = vd.get("_mode") in ("robot", "beast"); gl = float(vd.get("_glide", .045))
    for e in ev: cur[(t >= e["s"]) & (t < e["e"])] = e["m"]
    i = np.where(~np.isnan(cur))[0]
    if not len(i): curve.vibpart = np.zeros(n); return t, np.full(n, 60.0)
    cur = np.interp(np.arange(n), i, cur[i]); out = cur.copy()
    for a, b in zip(ev, ev[1:]):
        if b["s"] - a["e"] > .09 or a["m"] == b["m"]: continue
        fl = b["fl"]; d = b["m"] - a["m"]; g = .13 if "~" in fl else (.008 if ("0" in fl or rb) else gl * (1 + .05 * min(abs(d), 12))); g = min(g, .55 * (b["e"] - b["s"]), .7 * (a["e"] - a["s"])); x0, x1 = b["s"] - .4 * g, b["s"] + .6 * g
        k = (t >= x0) & (t < x1 + .16); u = np.clip((t[k] - x0) / (x1 - x0), 0, 1); u = u * u * (3 - 2 * u); ov = 0 if ("0" in fl or rb) else np.sign(d) * min(.09 * abs(d), .55); out[k] = a["m"] + d * u + ov * np.exp(-np.clip(t[k] - x1, 0, None) / .045) * (t[k] > x1)
    vib = np.zeros(n)
    for j, e in enumerate(ev):
        fl, s0, e0 = e["fl"], e["s"], e["e"]; d = e0 - s0; head = j == 0 or s0 - ev[j - 1]["e"] > .09; tail = j + 1 == len(ev) or ev[j + 1]["s"] - e0 > .09
        dp, L = (-2.4, min(.11, .5 * d)) if "/" in fl else ((2.0, min(.07, .4 * d)) if "^" in fl else ((-.55, min(.05, .4 * d)) if head and not rb and "0" not in fl else (0, 0)))
        if dp: k = (t >= s0 - .03) & (t < s0 + L); u = np.clip((t[k] - s0 + .03) / (L + .03), 0, 1); out[k] += dp * (1 - u) ** 2
        dp, L = (-13, min(.2, .6 * d)) if "V" in fl else ((-3.2, min(.12, .5 * d)) if "\\" in fl else ((8, min(.06, .3 * d)) if "U" in fl else ((-.35, .08) if tail and not rb and d > .2 else (0, 0))))
        if dp: k = (t >= e0 - L) & (t < e0 + .1); u = np.clip((t[k] - e0 + L) / (L + .03), 0, 1); out[k] += dp * u ** 1.7
        if ("v" in fl or (d > .5 and not rb and "0" not in fl)): z = s0 + max(.16, .4 * d); k = (t >= z) & (t < e0); u = t[k] - z; y = (.24 if "v" in fl else .12) * np.clip(u / .35, 0, 1) * np.sin(2 * np.pi * 5.9 * u); out[k] += y; vib[k] += y
        if not rb and "0" not in fl: out[(t >= s0) & (t < e0)] += rng.normal(0, .045)
    if not rb: w = rng.standard_normal(n + 60); out += np.convolve(w, np.hanning(60) / np.sqrt((np.hanning(60) ** 2).sum()), "valid")[:n] * .035
    curve.vibpart = vib * .6; return t, out
S.pitch_curve = curve
class Teto:
    def __init__(s, cache="/tmp/neo-cache"): s.c = cache; os.makedirs(cache, exist_ok=True); s.B = {}
    def sing(s, N, total, kind="clear", mode="", seed=1, glide=.045, **o):
        vd = {**copy.deepcopy(BASE), **copy.deepcopy(KIND[kind]), "_mode": mode, "_glide": glide, **o}
        if mode in ("robot", "beast"): vd["blend"] = None; vd["breathy"] = 0.0
        N = sorted([(float(a), float(d), (n2m(p) if isinstance(p, str) else float(p)), w, (f[0] if f else "")) for a, d, p, w, *f in N]); key = s.c + "/" + hashlib.md5(pickle.dumps((N, total, sorted(vd.items(), key=lambda q: q[0]), seed, 5))).hexdigest() + ".flac"
        if os.path.exists(key): return sf.read(key, dtype="float32")[0]
        L = []; t = 0.0
        for a, d, p, w, f in N:
            if a - t > .012: L.append(dict(beat=t, len=a - t, midi=None, lyric=None, vel=1, fl=""))
            sok = len(w) > 1 and w[-1] == "っ"; L.append(dict(beat=a, len=d, midi=p, lyric=w[:-1] if sok else w, vel=1 + .18 * f.count("!") - .2 * f.count("?"), fl=f, sok=sok)); t = a + d
        S.pw.mode = mode; vd["notes"] = L; vd = {k: v for k, v in vd.items() if v is not None}; b = s.B.setdefault(vd["voice"], S.Bank(vd["voice"]))
        with contextlib.redirect_stderr(io.StringIO()): v = S.build_vocal(vd, 60.0, b, SR, total, seed=seed)
        if mode != "whisper": v = S.polish(v, SR, vd)
        a_ = np.abs(v) > 1e-4; v = v * (.1 / (np.sqrt(np.mean(v[a_] ** 2)) + 1e-12)); v = np.tanh(v / .9) * .9
        if mode == "": v = S.declick(S.declick(v, SR, 1.0), SR, 1.0); v = S.debreath(v, SR, float(vd["debreath"]))
        v = pad(v.astype(F), int(total * SR)); sf.write(key, np.clip(v, -1, 1), SR, subtype="PCM_24"); return v
def glow(x, tgt=-19.0, lo=8000):
    """声の 3.8〜8kHz から倍音を作って、とても高い所の輝きを足す（雑音は足さない）"""
    m = np.abs(x).max() + 1e-9; b = eq(x, hp(3800, 4), lp(8000)); z = np.abs(b).max() + 1e-9; h = eq(clip(b / z, 9, 1.0, .15), hp(lo, 4), lp(16500)); w = 441; k = len(x) // w; P = lambda y: 10 * np.log10((mono(y)[:k * w].reshape(k, w) ** 2).mean(1) + 1e-12); e, eh, ea = P(x), P(eq(x, hp(lo, 4))), P(h); on = e > np.percentile(e, 95) - 26; want = 10 ** ((e + tgt) / 10) - 10 ** (eh / 10); g = np.where(on & (want > 0), np.sqrt(np.maximum(want, 0) / 10 ** (ea / 10)), 0); g = np.minimum(g, 6 * np.median(g[g > 0]) if (g > 0).any() else 0); g = np.convolve(g, np.hanning(9) / np.hanning(9).sum(), "same"); g = np.interp(np.arange(len(x)), np.arange(k) * w + w / 2, g).astype(F); return x + h * (g[:, None] if x.ndim > 1 else g)
def dess(x, amt=6.0, over=-8, f=6200):
    b = eq(x, bp(f, 11500)); e = 20 * np.log10(envf(b, .5, 25) + 1e-6); a = 20 * np.log10(envf(x, 3, 90) + 1e-5); g = dB(-np.clip((e - a - over) * .8, 0, amt)).astype(F); h = eq(x, hp(4200, 4)); return x - h + h * (g[:, None] if x.ndim > 1 else g)
def vox(x, drive=3.0, o=.22, tone=0.0):
    """前に出す歌: 低い所を切る → 速くおさえる → 帯ごとにそろえる → うすく歪ませる → サ行 → 輝き"""
    x = eq(x, hp(115, 3), pk(300, -2.2, 1.0), pk(900, -1.0, 1.0)); r = 20 * np.log10(np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)) + 1e-9); x = comp(x, r - 1, 5, 1.5, 55, 0); x = comp(x, r - 3, 2, 22, 220, 3); x = ott(x, o, t=r - 6, up=.35, down=.5, xo=(200, 2600)); y = clip(x / (np.abs(x).max() + 1e-9), drive, .8); x = x * .6 + y * (np.abs(x).max()) * .4 / dB(drive * .6)
    x = dess(x); x = eq(x, pk(3300, 1.2 + tone, .8), hs(9000, 1.5 + tone)); return glow(x)
def words(x, a=0.0, z=None):
    """機械に聞き取らせる（16kHz にして）"""
    sys.path.insert(0, "/tmp/fw"); from faster_whisper import WhisperModel; global _W
    if "_W" not in globals(): _W = WhisperModel("/tmp/fw-small", device="cpu", compute_type="int8", cpu_threads=2)
    y = mono(x)[int(a * SR):int(z * SR) if z else None]; y = signal.resample_poly(y / (np.abs(y).max() + 1e-9) * .8, 160, 441).astype(F); s, _ = _W.transcribe(y, language="ja", beam_size=5, vad_filter=False, condition_on_previous_text=False); return " / ".join(q.text for q in s)
