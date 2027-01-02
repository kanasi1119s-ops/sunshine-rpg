#!/usr/bin/env python3
"""プロ音源だけで1曲を書く道具: 文字の楽譜 → 音の並び → パートごとの音（ステム）→ ミックス → 仕上げ
使い方（台本から）:
  s = Song(154, 158, "/tmp/作業場所", swing=.02)            # テンポ・小節の数・ステムの置き場・8分の裏のおくれ（拍）
  s.use("bell", 83); s.mel("bell", 0, "B4:2+ G#5:2 | F#5:2 C#5:2", v=104)      # 名前（番号は見本帳と同じ）・小節・楽譜
  s.comp("chord", 2, ["G#3","B3","E4"], "O__o__o.o__o_.o_")                      # 和音を16分の型で。O＝強い o＝ふつう -＝弱い _＝のばす .＝休み
  s.six("oct", 8, "F5 Ab4 Ab4 Eb5 . Db4 ...")                                    # 16分を16こ
  s.dr("kit", 8, K="o.....x.", S="....o...")                                     # 太鼓
  s.render(); x = s.mix(表); …
楽譜の書き方: 音:長さ（拍。1/3 も書ける）。和音は , でつなぐ。r＝休み。うしろの印: + 強い ! とても強い - 弱い = とても弱い _ 次へつなげる . 短く ~ 最後までのばす"""
import sys, os, re, json, hashlib, time, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + "/demo"]
import play, patches, foley, master; from dsp import *; import synth as W; from gtr import G
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def n2m(s): m = re.match(r"([A-G])([#b]?)(-?\d)$", s.strip()); return PC[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]] + 12 * (int(m[3]) + 1)
TOK = re.compile(r"([A-Gr][^:]*):([\d./]+?)([+!\-=_~.]*)$"); MK = {"+": 12, "!": 20, "-": -14, "=": -26}
DK = dict(K="Kick", S="Snare", R="Rim", SS="SideStick", H="HatTight", HC="HatClosed", P="HatPedal", HH="HatHalf", O="HatOpen", T1="Tom1", T2="Tom2", T3="Tom3", T4="Tom4", RD="Ride", RB="RideBell", C1="Crash1", C2="Crash2", CH="China", SP="Splash", T5="Tom5", SN2="SideSn", ST="Stack")
# 見本帳の番号とは別の「バンドの音」（人間が聞いて決めた音色。render_band.py と同じ録音・同じ音づくり）
BAND = dict(naked="眠れない辞書と同じドラム", gospel="ゴスペル・チョップスのドラム（gospel.py）", steelsnare="スチール（鉄の胴）のスネアだけ。電子ドラムに重ねる（2027-01-01）", ampsaw="ギターアンプを通したシンセ・和音（ampsynth.py。2027-01-02）", amplead="ギターアンプを通したシンセ・1音ずつ（すべる）", ampbass="ギターアンプを通したシンセのベース", nakedsteel="眠れない辞書と同じドラムの、スネアだけスチール（鉄の胴）", gospelsteel="ゴスペル・チョップスの、スネアだけスチール", wallL="走る壁・左（歪み95）", wallR="走る壁・右（歪み95）", strumL="壁に重ねる、澄んだかき鳴らし", leadR="歌うリード（右・少し丸い）", leadL="歌うリード（左）", ringL="鳴らすアルペジオ", bassband="バンドのベース（指）", loudL="ラウドの壁・左（弦を下げたリフ）", loudR="ラウドの壁・右", openL="ラウドの、のばす和音・左", openR="ラウドの、のばす和音・右")
def band(name, ev, dur, seed=1):
    if name in ("ampsaw", "amplead", "ampbass"): import ampsynth; return ampsynth.play(ev, dur, name[3:], seed + 2)
    if name == "naked": import drums as D; return D.mix(D.render([(t, i, v) for t, i, v in ev], dur, seed), "jisho_stem", show=False)
    if name == "steelsnare":      # 電子ドラムのスネアに重ねる用: ほかの太鼓のマイクを使わずに、スネアの近くのマイクと、上のマイクだけで混ぜる
        import drums as D; B = D.render([(t, "SnareSteel", v) for t, i, v in ev], dur, seed); g = lambda d: 10 ** (d / 20); sn = eq(B["S1"] * .75 + B["S2"] * .55, hpf(120), pk(480, -3, 1.1), pk(5200, 3, .9), hs(9500, 2)) + eq(B["SB"], hpf(180), pk(6500, 2, .8)) * g(-5); return np.stack([sn, sn], 1) * .707 + eq(B["OH"], hpf(250)) * 1.3 + eq(B["CR"], hpf(200), lpf(9000)) * .35
    if name == "nakedsteel": import drums as D; return D.mix(D.render([(t, "SnareSteel" if i == "Snare" else i, v) for t, i, v in ev], dur, seed), "steel_stem", show=False)
    if name in ("gospel", "gospelsteel"): import gospel as Gp; M_ = {"SideStick": "Rim", "Splash": "Splash1", "China": "China1", "Ride2": "Ride"}; return Gp.mix(Gp.render([(t, M_.get(i, i), v) for t, i, v in ev], dur, seed, steel=name == "gospelsteel"))      # K S R T1〜T4 … のほかに、サブのスネア SN2・スタック ST・タム T5
    if name == "bassband": import bass as B; x = B.tone(B.render([(t, d, p, v) for t, d, p, v in ev], dur, seed), "pop", show=False); return x if x.ndim > 1 else np.stack([x, x], 1)
    import guitar as Gt; lib, tn, sd = dict(wallL=("green", "wall", 11), wallR=("black", "wallR", 12), strumL=("green", "strum", 11), leadR=("green", "leadR", 14), leadL=("green", "lead", 15), ringL=("green", "ring", 13), loudL=("green", "loudL", 21), loudR=("black", "loudR", 22), openL=("green", "openL", 23), openR=("black", "openR", 24))[name]; y = 0
    for k, N in ev.items():
        if N: z = Gt.string(N, dur, lib, sd * 100 + k); y = z if isinstance(y, int) else y + z
    x = Gt.tone(y, tn); x = np.pad(x, (0, max(0, int(dur * SR) - len(x))))[:int(dur * SR)]; return np.stack([x, x], 1)
def sfont(name, ev, dur, prog=None):
    """作曲ソフトの音源（assets-src/soundfont の SF3）を、そのままの音で鳴らす（2027-01-01）。s.use("sy", "sf:kfb-pulse-glide") のように書く。「夜明けの窓口」の跳ぶシンセなど、前の曲とまったく同じ音を使いたい時に"""
    import subprocess, tempfile; RT = os.path.dirname(os.path.dirname(H)); f = next(p for p in (f"{RT}/assets-src/soundfont/extra/{name}.sf3", f"{RT}/assets-src/soundfont/{name}.sf3") if os.path.exists(p))
    with tempfile.TemporaryDirectory() as d:
        json.dump(dict(dur=dur, ev=[[max(0, a), l, int(p), v] for a, l, p, v in ev], **({"program": prog} if prog is not None else {})), open(d + "/e.json", "w")); r = subprocess.run(["node", RT + "/tools/composer/sf-render.mjs", f, d + "/e.json", d + "/o.f32"], capture_output=True, text=True, cwd=RT); assert r.returncode == 0, r.stderr[-600:]
        x = np.fromfile(d + "/o.f32", dtype=np.float32).reshape(-1, 2); n = int(dur * SR); return np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]
def relcut(x, ev, keep=1.0, most=9.0, fade=.004, tail=0.0, bright=4.0, sq=1):
    """リリースカット（2026-12-29）: 鍵盤をはなした瞬間に、余韻まで、ぷつっと切る。今のボカロ・J-POPの、はじけるピアノの音。keep＝書いた長さの何倍まで鳴らすか・most＝長くても何秒まで・bright＝高い所を足す dB・sq＝つぶして前に出す"""
    n = len(x); e = np.zeros(n, np.float32); f = max(8, int(fade * SR))
    for t, d, *_ in ev: a, z = int(t * SR), int((t + min(most, d * keep)) * SR); e[max(0, a - 40):min(n, z)] = 1
    c = np.cumsum(np.concatenate([np.zeros(f), e]).astype(np.float64)); g = ((c[f:] - c[:-f])[:n] / f).astype(np.float32); y = x * (tail + (1 - tail) * g)[:, None]
    if sq: q = y[np.abs(y).max(1) > 1e-3]; y = comp(y, db(q) - 2, 4, 3, 60, 6, 0, rms=2, hp=90); y = sat(y / (np.abs(y).max() + 1e-9) * 1.4, 1.5, .5) / 1.4
    return eq(y, hpf(120), pk(330, -3, .9), pk(2600, 2.5, .8), hs(6500, bright)) if bright else y
class Song:
    def __init__(s, bpm, bars, work, swing=0.0, pre=1, tail=4.0, seed=54):
        s.bpm = bpm; s.b = 60 / bpm; s.bars = bars; s.work = work; s.sw = swing; s.t0 = s.b * pre; s.dur = s.t0 + bars * 4 * s.b + tail; s.ev = {}; s.P = {}; s.O = {}; s.seed = seed; os.makedirs(work + "/stems", exist_ok=True); s.g = {}; s.rit = None; s.CH = {}
    def R(s, *k): return np.random.default_rng(int(hashlib.md5(repr((s.seed, *k)).encode()).hexdigest()[:8], 16))
    def use(s, name, patch, **o): s.P[name] = patch; s.O[name] = o; s.ev.setdefault(name, []); return name
    def sec(s, x):
        """拍 → 秒。rit=(はじめの拍, 終わりの拍, 速さの割合) を決めると、そこでだんだんおそくなる（終わりの拍より先は、そのおそさのまま）"""
        i = np.floor(x + 1e-9); f = x - i; w = f * (.5 + s.sw) / .5 if f < .5 else .5 + s.sw + (f - .5) * (.5 - s.sw) / .5; y = i + w
        if s.rit and y > s.rit[0]: a, z, r = s.rit; u = min(1, (y - a) / (z - a)); y = a + (z - a) * np.log(1 + (r - 1) * u) / (r - 1) + max(0, y - z) / r
        return s.t0 + y * s.b
    def add(s, st, beat, d, p, v): s.ev[st].append((float(beat), float(d), int(p), float(np.clip(v, 8, 127))))
    def mel(s, st, bar, txt, v=92, tr=0, gate=.94, hum=.003, dyn=(0, 0), roll=0.0, metric=True, beat=0.0, cut=None):
        """旋律・和音。dyn＝はじめと終わりの強さの足し引き、roll＝和音を下から順に弾くずれ（拍）"""
        R = s.R(st, bar, txt); t = 0.0; N = []
        for k in txt.replace("|", " ").split():
            m = TOK.match(k); assert m, f"読めません: {k}（{st} {bar}小節）"; d = eval(m[2]) if "/" in m[2] else float(m[2]); mk = m[3]
            if m[1] != "r": N.append((t, d, [n2m(q) + tr for q in m[1].split(",")], mk))
            t += d
        if abs(t / 4 - round(t / 4)) > 1e-6 and not beat:
            c = 0.0; L = []
            for z in txt.split("|"): c += sum(eval(TOK.match(k)[2]) if "/" in k else float(TOK.match(k)[2]) for k in z.split()); L.append(round(c, 3))
            raise ValueError(f"拍が合いません: {t:g}拍（{st} {bar}小節）区切りごとの合計 {L}「{txt}」")
        for t1, d, P, mk in N:
            q = v + sum(MK.get(c, 0) for c in mk) + dyn[0] + (dyn[1] - dyn[0]) * t1 / max(t, 1); f = (t1 + 1e-6) % 1
            if metric: q += 4 if f < .01 else 0 if abs(f - .5) < .02 else -5
            L = d + .07 if "_" in mk else d * .52 if "." in mk else d * .995 if "~" in mk else d * gate
            if cut: L = min(L, cut)
            for i, p in enumerate(P): s.add(st, bar * 4 + beat + t1 + R.normal(0, hum) + i * roll, max(.04, L - i * roll), p, q + R.normal(0, 2) - (len(P) - 1 - i) * 1.2)
        return s
    def comp(s, st, bar, ch, pat, v=92, tr=0, gate=.96, hum=.002, roll=0.0, n=16, end=None):
        """和音を、16分の型で"""
        pat = pat.replace(" ", ""); R = s.R(st, bar, pat); i = 0; P = [n2m(q) + tr if isinstance(q, str) else q + tr for q in (ch.split(",") if isinstance(ch, str) else ch)]; st_ = 4 / n
        while i < len(pat):
            c = pat[i]
            if c in "Oo-x":
                j = i + 1
                while j < len(pat) and pat[j] == "_": j += 1
                q = v + {"O": 12, "o": 0, "-": -20, "x": -9}[c]; h = R.normal(0, hum)
                for k, p in enumerate(P): s.add(st, bar * 4 + i * st_ + h + k * roll, max(.05, (j - i) * st_ * gate - k * roll), p, q + R.normal(0, 2))
                i = j
            else: i += 1
        return s
    def six(s, st, bar, txt, v=90, tr=0, d=.22, step=.25, acc=None, hi=None):
        """16分の並び。. ＝休み、音のうしろの + - で強弱、_ で長め。hi＝この高さより上は強く（跳ぶ音の、上の線が旋律に聞こえるように）"""
        R = s.R(st, bar, txt); K = txt.replace("|", " ").split(); assert step != .25 or len(K) % 16 == 0 or len(K) == 8, (st, bar, len(K))
        for i, k in enumerate(K):
            if k == ".": continue
            m = re.match(r"([^+\-_!=]+(?:-\d)?)([+\-_!=]*)$", k); P = [n2m(q) + tr for q in m[1].split(",")]; q = v + sum(MK.get(c, 0) for c in m[2])
            if hi is not None: q += 9 if max(P) >= hi else -13
            for p in P: s.add(st, bar * 4 + i * step + R.normal(0, .0025), d * (2.1 if "_" in m[2] else 1), p, q + R.normal(0, 2.5) + (3 if i % 4 == 0 else 0))
        return s
    def dr(s, st, bar, v=1.0, hum=.004, lag=0.0, **I):
        R = s.R(st, bar, sorted(I.items()))
        for k, pat in I.items():
            pat = pat.replace(" ", ""); n = len(pat); stp = 4 / n if n in (12, 16, 24, 32) else .25
            for i, c in enumerate(pat):
                if c == ".": continue
                q = {"O": 124, "o": 114, "x": 94, "-": 52, "=": 36}[c] * v; s.ev[st].append((bar * 4 + i * stp + R.normal(0, hum) + (lag if k in ("S", "SS", "R") else 0), DK[k], float(np.clip(q + R.normal(0, 3.5), 12, 127))))
        return s
    def hit(s, st, beat, inst, v): s.ev[st].append((float(beat), DK.get(inst, inst), float(v))); return s
    def rollh(s, st, beat, n, d, inst, v0, v1):
        for k in range(n): s.hit(st, beat + d * k / n, inst, v0 + (v1 - v0) * k / max(1, n - 1))
    def chords(s, b, names):
        """小節ごとの和音の名前（たしかめと、似た曲さがしに使う）"""
        for i, c in enumerate(names.split() if isinstance(names, str) else names): s.CH[b + i] = c
    def roll(s, st, bar, notes, v, step=.5, L=4.0, t0=0.0):
        """ピアノの分散和音: 1つずつ重ねて、のばす"""
        for i, n in enumerate(notes.split()):
            for p in n.split(","): s.add(st, bar * 4 + t0 + i * step + s.R(st, bar, i, p).normal(0, .006), max(.4, L - i * step) * 1.02, n2m(p), v - (0 if i == 0 else 8) + s.R(p, bar, i).normal(0, 2.5))
        return s
    def s1(s, st, bar, src, chs, key, part="R", v=1.0, add=0, lo=None, hi=None, half=False):
        """旭さんの曲1の弾き方（リズム・強さ・和音の中の役わり）を写す。chs: 小節ごとの和音（1小節に2つなら空白で分ける）。half=True: 2倍の長さで写す（元の1小節 → 2小節）"""
        sys.path.insert(0, os.path.join(H, "../composer")) if os.path.join(H, "../composer") not in sys.path else 0
        from song1_expr import Song1
        if not hasattr(s, "_s1"): s._s1 = Song1()
        k_ = 2 if half else 1; seg = []
        for i, c in enumerate(chs): q = c.split(); L = 4 / len(q); seg += [(i * 4 + k * L, L, x) for k, x in enumerate(q)]
        for a, L, c in seg:
            for t, d, p, vv in s._s1.part(part, src if half else (src if isinstance(src, int) else src[int(a // 4)]), c, key, 0, lo=lo, hi=hi):
                t2 = t * k_ if half else t + int(a // 4) * 4
                if a <= t2 < a + L - 1e-6: s.add(st, bar * 4 + t2 + s.R(st, bar, t, p).normal(0, .004), min(d * k_ * .97, a + L - t2), p, vv * v + add)
        return s
    def tidy(s, st, a, b, lead=()):
        """a〜b 小節で、半音（と、その1オクターブ上）でぶつかって長く重なる音の、弱い方を抜く。lead: 旋律のパート（こちらは残す）"""
        N = [e for e in s.ev[st] if a * 4 - .05 <= e[0] < b * 4 - .05]; bad = set(); M = [e for q in lead for e in s.ev[q] if a * 4 - .05 <= e[0] < b * 4 and e[1] > .4]
        for i, x in enumerate(N):
            for j in range(i + 1, len(N)):
                y = N[j]
                if i in bad or j in bad or abs(x[2] - y[2]) not in (1, 13): continue
                if min(x[0] + x[1], y[0] + y[1]) - max(x[0], y[0]) > .2: bad.add(i if x[3] < y[3] else j)
            if any(abs(x[2] - y[2]) in (1, 13) and min(x[0] + x[1], y[0] + y[1]) - max(x[0], y[0]) > .4 for y in M): bad.add(i)
        k = {id(N[i]) for i in bad}; s.ev[st] = [e for e in s.ev[st] if id(e) not in k]; return len(bad)
    def gtr(s, st, seed=1): s.g.setdefault(st, []).append(G(seed)); return s.g[st][-1]
    # ---- 鳴らす ----
    def events(s, st):
        if st in s.g:
            o = {k: [] for k in range(1, 7)}
            for g in s.g[st]:
                for k, N in g.S.items():
                    for n in N: a = s.sec(max(0, n[0])); o[k].append((a, max(.03, s.sec(max(0, n[0]) + n[1]) - a), n[2], n[3], n[4], n[5] * s.b, n[6]))
            return {k: sorted(v) for k, v in o.items()}
        E = sorted(s.ev[st]); lag = s.O[st].get("lag", 0.0)
        if E and isinstance(E[0][1], str):
            o = []; last = {}
            for e in E:      # 型とフィルが重なって、同じ太鼓が同時に2回書かれていたら、強い方だけ残す
                a = max(0, s.sec(max(0, e[0])) + lag); k = last.get(e[1])
                if k is not None and a - o[k][0] < .032 and len(e) == 3 and s.P[st] != "chalk":
                    if e[2] > o[k][2]: o[k] = (o[k][0], e[1], e[2])
                    continue
                last[e[1]] = len(o); o.append((a, *e[1:]))
            return o
        o = []
        for t, d, p, v in E: a = s.sec(max(0, t)); o.append((a + lag, max(.02, s.sec(max(0, t) + d) - a), p, v))
        return o
    def path(s, st): return f"{s.work}/stems/{st}.flac"
    def render(s, only=None, seed=1):
        for st in s.P:
            if only and st not in only: continue
            ev = s.events(st); n = sum(len(v) for v in ev.values()) if isinstance(ev, dict) else len(ev)
            if not n: continue
            o = s.O[st]; key = hashlib.md5(json.dumps([str(s.P[st]), ev if not isinstance(ev, dict) else sorted((k, v) for k, v in ev.items()), o.get("grid"), o.get("ped"), *([sorted(o["fo"].items())] if o.get("fo") else []), *([sorted(o["opt"].items())] if o.get("opt") else []), o.get("glide") and sorted(o["glide"].items()), *([str(o["rc"])] if o.get("rc") else []), s.bpm, round(s.dur, 3), seed], default=str).encode()).hexdigest(); kf = s.path(st) + ".key"
            if os.path.exists(kf) and open(kf).read() == key and os.path.exists(s.path(st)): continue
            t = time.time(); gr = o.get("grid", s.t0)
            if s.P[st] == "chalk": x = foley.chalk(ev, s.dur, seed)
            elif str(s.P[st]).startswith("sf:"): x = sfont(s.P[st][3:], ev, s.dur)
            elif s.P[st] in BAND: x = band(s.P[st], ev, s.dur, seed)
            elif o.get("fo"): x = getattr(foley, patches.get(s.P[st])["id"])(ev, s.dur, **o["fo"])      # fo＝foley の音に渡す決めごと（しゃべるシンセの say など）
            elif o.get("opt"): import synths; x = synths.play(ev, s.dur, patches.get(s.P[st])["id"], s.bpm, gr, o["opt"])      # opt＝シンセの決めごと（pump=0 へこみなし・echo=0 やまびこなし）
            elif o.get("glide"): import basses; x = basses.play(ev, s.dur, patches.get(s.P[st])["id"], seed, o["glide"])
            else: x = play.render(s.P[st], ev, s.dur, s.bpm, seed, [(s.sec(a), s.sec(b)) for a, b in o.get("ped", ())], gr)
            if o.get("rc"): x = relcut(x, ev, **(o["rc"] if isinstance(o["rc"], dict) else {}))
            play.free(); x = x * (.9 / max(1e-9, float(np.abs(x).max()))); sf.write(s.path(st), x, SR, subtype="PCM_24"); open(kf, "w").write(key); print(f"  {st:<10} {n:4d}音 {time.time() - t:5.1f}秒", flush=True)
    def load(s, st): return sf.read(s.path(st), dtype="float32", always_2d=True)[0]
    # ---- 似た曲さがしに使う、作曲ソフトの形の楽譜 ----
    def to_notes(s, st, mono=True):
        NM = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]; o = []; t = 0.0; Q = {}
        for a, d, p, v in sorted(s.ev[st]): a = round(a * 4) / 4; Q[a] = (max(p, Q[a][0]) if a in Q else p, d)
        K = sorted(Q)
        for i, a in enumerate(K):
            p, d = Q[a]; nx = K[i + 1] if i + 1 < len(K) else a + max(.25, round(d * 4) / 4); d = min(max(.25, round(d * 4) / 4), nx - a)
            if a > t: o.append(f"R:{a - t:g}")
            o.append(f"{NM[p % 12]}{p // 12 - 1}:{d:g}"); t = a + d
        return " ".join(o)
