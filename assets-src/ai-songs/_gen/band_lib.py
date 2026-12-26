#!/usr/bin/env python3
"""バンドの曲（生のドラム・指弾きのベース・左右とリードのギター）を書く道具（2026-12-26）。
U17-51「流星痕」の台本で作った道具を、どの曲でも使えるようにまとめた。場面・和音・歌・調声・ミックスは kenban_lib.py のものを使う。曲だけの音や型は、ここには入れない。

使い方:
  import kenban_lib as K; from kenban_lib import *; import band_lib as BL
  K.setup(…); （歌を place で置く）
  BL.gmd("ロック", 小節, もとの小節, 小節の数)   … 人がたたいた演奏（Groove MIDI Dataset・CC BY 4.0）を、ずれと強さのまま置く
  BL.grid(小節, "snare", "....X.......X...") ／ BL.hit(拍, "crash", 120, "C2") ／ BL.dcutb(拍, 拍)
  BL.use_drums("warm")                           … ドラムをパートにする（kit は書き出しの --drums と合わせる）
  BL.lock(小節) ／ BL.line(小節, "E2/.5 …")      … バスドラに合わせたベース／書いたベース。BL.live_bass() で指弾きの録音に
  G = BL.Guitars(); G.tr(6, "左のギター", "gtrL", "distGuitar", -0.9, …); G.strummer(…); G.write(出力, 曲名)
Groove MIDI の置き場所: 環境変数 GMD（なければ /tmp/vp25/gmd/groove）。もとは https://storage.googleapis.com/magentadata/datasets/groove/groove-v1.0.0-midionly.zip（3.3MB）"""
import os, sys, json, glob, random
import kenban_lib as K
from kenban_lib import *
sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
GMD = {"ロック": "drummer7/session2/64", "パンク": "drummer1/session2/62", "ゴースト": "drummer5/session1/16"}      # 145・144・136 BPM の、4拍子の通しの演奏
DH = []; KICKS = {}
_CACHE = {}
def _midi(name):
    if name not in _CACHE:
        from gmd_to_parts import read
        fs = glob.glob(os.path.join(os.environ.get("GMD", "/tmp/vp25/gmd/groove"), GMD[name] + "_*.mid")); assert fs, "Groove MIDI の演奏が見つかりません: " + GMD[name]; _CACHE[name] = read(fs[0])
    return _CACHE[name]
VEL = dict(kick=(48, 0.66), snare=(16, 0.86), hihat=(18, 0.8), tom=(28, 0.75), crash=(30, 0.7), ride=(24, 0.7))      # 人の演奏の強さ（0〜127）→ 作曲ソフトの強さ（100＝ふつう）。いちばん強い打でも 130 をこえないように（こえると、強弱がつぶれて、音も割れる）
def gmd(name, src, bar, n, vel=1.0, only=None, skip=(), swap=None, cym=1.0):
    """人の演奏 name の bar 小節めから n 小節を、src 小節へ置く。swap: シンバルの取りかえ（ライド → クラッシュなど）"""
    from gmd_to_parts import KIT
    lo, hi = bar * 4 - 0.06, (bar + n) * 4 - 0.06
    for pos, note, v in _midi(name):
        if not lo <= pos < hi: continue
        k = KIT[note]; inst, nm_ = k if isinstance(k, tuple) else ("hihat", "x*" if k == "hho" else "x") if k.startswith("hh") else ("snare", "x") if k == "snare_x" else (k, "x")
        if inst == "crash" and nm_ in ("D2", "F2"): inst = "ride"
        if swap and nm_ in swap: inst, nm_ = swap[nm_]
        if (only and inst not in only) or inst in skip: continue
        p = VEL[inst][0] + v * VEL[inst][1]; p = min(42, p) if k == "hhp" else p
        DH.append((max(0.0, pos - bar * 4) + src * 4, inst, nm_, p * vel * (cym if inst in ("crash", "ride") else 1)))
def dcutb(a, z, insts=None):
    """拍 a〜z の打を消す"""
    DH[:] = [h for h in DH if not (a - 0.05 <= h[0] < z - 0.05 and (insts is None or h[1] in insts))]
def hit(t, inst, v, nm_="x"): DH.append((t, inst, nm_, v))
def grid(b, inst, pat, nm_="x", X=122, x=92, o=52, late=0.0):
    """16マスの型を、小さなゆれをつけて置く"""
    r = random.Random(f"{b}{inst}{pat}"); assert len(pat) == 16, (pat, len(pat))
    for i, c in enumerate(pat):
        if c in "XxoO": DH.append((b * 4 + i * 0.25 + (r.uniform(-0.008, 0.01) if i else 0) + late, inst, nm_ + ("*" if c == "O" else ""), {"X": X, "x": x, "o": o, "O": x}[c] + r.uniform(-5, 5)))
def kicks():
    """バスドラの位置（16分のマス）を、小節ごとに読む。ベースを合わせるために、ドラムを書き終えてから呼ぶ"""
    KICKS.clear()
    for t, inst, nm_, v in DH:
        if inst == "kick" and v > 52: KICKS.setdefault(int((t + 0.1) // 4), set()).add(min(15, max(0, int(round((t % 4 if t % 4 < 3.95 else 0) * 4)))))
DVOL = dict(naked=dict(kick=(0.2, 0), snare=(0.15, 0), hihat=(0.1, 0), tom=(0.15, 0), crash=(0.12, 0), ride=(0.12, 0)), warm=dict(kick=(0.135, -13), snare=(0.12, -5), hihat=(0.1, 12), tom=(0.12, -8), crash=(0.13, 11), ride=(0.1, 12)))
_VOL = {}
def drum_parts(insts=None):
    out = []; end = P.total * 4
    for inst in ("kick", "snare", "hihat", "tom", "crash", "ride"):
        hs = sorted((max(0.0, t), n_, v) for t, i, n_, v in DH if i == inst); mg = []
        for h in hs:
            if mg and h[0] - mg[-1][0] < 0.03: mg[-1] = h if h[2] > mg[-1][2] else mg[-1]; continue
            mg.append(h)
        toks = []; t = 0.0
        for i, (a, n_, v) in enumerate(mg):
            while a - t > 1e-4: g = min(16.0, a - t); toks.append(f"R:{g:.4f}"); t += g
            z = mg[i + 1][0] if i + 1 < len(mg) else end; d = max(0.02, min(z - a, 8.0)); m_ = "*" if n_.endswith("*") else ""; toks.append(f"{n_.rstrip('*')}:{d:.4f}{m_}%{int(max(12, min(132, v)))}"); t = a + d
        while end - t > 1e-4: g = min(16.0, end - t); toks.append(f"R:{g:.4f}"); t += g
        vol, gd = _VOL[inst]; q = dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハイハット", "tom": "タム", "crash": "クラッシュ", "ride": "ライド"}[inst], instrument="crash" if inst == "ride" else inst, volume=vol, pan=0, humanTiming=0, notes=" ".join(toks))
        if gd: q["gainDb"] = gd
        if mg: out.append(q)
    return out
def use_drums(kit="warm", **vol):
    """vol: 楽器ごとに (volume, gainDb) を取りかえる"""
    _VOL.clear(); _VOL.update(DVOL[kit]); _VOL.update(vol); K.drum_parts = drum_parts

# ================= ベース =================
def lock(b, v=92, long_=False, lo=28, more=(), last="a"):
    """その小節のバスドラの形に、ベースを合わせる。次の小節の頭にバスドラがなく、この小節の終わりにあるときは、次の音を8分早く弾く（食い）"""
    ks = {c - c % 2 for c in KICKS.get(b, set())} | set(more); prevN = b > 0 and lock.ant.get(b - 1); cs = set(ks) | (set() if prevN else {0}); nk = KICKS.get(b + 1, set()); ant = 14 in cs and not ({0, 1} & nk) and b + 1 < P.total; lock.ant[b] = ant
    if prevN: cs.discard(0)
    cs = sorted(c for c in cs if c < 16); pat = ["."] * 16
    for i, c in enumerate(cs):
        z = cs[i + 1] if i + 1 < len(cs) else 16; pat[c] = "N" if (c == 14 and ant) else "R" if c == 0 else last if (c == 14 and i) else "r"
        for j in range(c + 1, z if (long_ or z - c <= 4) else min(z, c + 4)): pat[j] = "-"
    if prevN: z = cs[0] if cs else 16; e = ROLES["bass"][-1]; ROLES["bass"][-1] = (e[0], round((b * 4 + z * 0.25 - 0.04) - e[0], 4), e[2], e[3], e[4])      # 前の小節から食ってきた音を、次の打まで鳴らす
    if any(c not in ".-" for c in pat): bs(b, "".join(pat), v, lo)
lock.ant = {}
def line(b, s, v=94, role="bass"):
    """書いた線（音/拍 …）"""
    t = b * 4.0
    for w in s.replace("|", " ").split():
        if w[0] == "R": t += float(w[1:]); continue
        n_, d = w.split("/"); d = float(d); p = N(n_); ev(role, t, d - (0.04 if d < 2 else 0.02), p, v + (8 if abs(t % 2) < 1e-6 else 0) + jit(t, p, 3), ">" if d >= 2.5 else ""); t += d
BASSFX = [{"type": "filter", "kind": "highpass", "freq": 36, "q": 0.7}, {"type": "eq", "low": -2, "mid": -4, "midHz": 300, "high": 0}, {"type": "eq", "low": 0, "mid": 1.5, "midHz": 1000, "high": 0}]
def live_bass(fx=None, vol=0.3):
    """アンプを通さない指弾きの録音（書き出しの --bass で選ぶ）。輪郭が聞こえるように、まん中を少しだけ残す"""
    SPEC["bass"] = ["指弾きのベース", None, "bass", vol, 0, [], "", (0.0,)]; mp = K.make_parts
    def make_parts(*a, **k):
        ps = mp(*a, **k)
        for p in ps:
            if p["instrument"] == "bass": p.update(amp="direct", fx=fx or BASSFX)
        return ps
    K.make_parts = make_parts

# ================= 「眠れない辞書」のドラム =================
# 2026-12-26 人間「ラブオール辞書と同じドラムにしよう」。辞書（_gen/u15_02_0302a.py）と、音（Naked Drums・パートごとの大きさ・まん中への寄せ・ゆらぎ）も、たたき方（16マスで手で書いた8ビート）も同じ
NO = "." * 16
class Jisho:
    """使い方: D = Jisho(); D.beat(小節, "pop", i, fill="lin4", crash=True) …決まった型／D.bar(小節, k=…, s=…, h=…, t=…, c=…) …自分で書く／D.write(出力.json, 曲名)／D.use()（曲の JSON のドラムも、これにする）"""
    GR = {"pop": [dict(k="X.......X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.......X.....x.", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
          "pop16": [dict(k="X.......X.x.....", s="....X.......X...", h="xxx.xxx.xxx.xxx."), dict(k="X.....x.X.....x.", s="....X..o....X.o.", h="xxxxxxx.xxx.xxxO")],
          "rimv": [dict(k="X.........X.....", h="x...x...x...x..."), dict(k="X.......x.......", h="x...x...x.x.x...")],
          "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
          "ride": [dict(k="X.......X.x.....", s="....X.......X...", c="r.r.u.r.r.r.u.r."), dict(k="X.....x.X.......", s="....X..o....X.o.", c="r.r.u.r.r.r.u.r.")],
          "tom": [dict(k="X.......X.......", t="4...4...4...4..."), dict(k="X.......X.......", s="............x.x.", t="4...4...4.4.4...")]}
    LIN = {"lin4": ["SK1K", "1K4K", "S1S4", "K2K4"], "lin8": ["SK1K2K44", "S1S2K4K4", "SSK1K2K4", "1K2KSN44"]}; TOM = {"1": "C4", "2": "A3", "3": "F3", "4": "D3", "a": "C4", "b": "A3", "c": "F3", "d": "D3"}; CY = {"c": "C2", "g": "G2", "s": "A2", "n": "B2"}; RD = {"r": "D2", "u": "F2"}
    def __init__(self, seed=3020):
        self.B = {}; self.tr = random.Random(seed); self.lib = None; self.seed = seed
    def bar(self, b, **g): self.B[b] = {q: g.get(q, NO) for q in "kshtc"}; assert all(len(v) == 16 for v in self.B[b].values()), (b, g)
    def beat(self, b, kind, i=0, fill=None, crash=False, **over):
        """kind: 型の名前・i: 偶数と奇数で2つの型をかわるがわる・fill: lin4（1拍）・lin8（2拍）・gmd／gmd8（人の演奏のフィル集から、1小節／後ろ半分）・over: k= などで、その段だけ書きかえる"""
        g = {**self.GR[kind][i % 2], **over}; bar = {q: g.get(q, NO) for q in "kshtc"}
        if fill in ("gmd", "gmd8"):                                                    # gmd8: 小節の後ろ半分だけ（前半は、型のまま。1拍めのバスドラが消えない）
            if self.lib is None: from loud25_drums import Library; self.lib = Library(seed=self.seed)
            f = self.lib.gmd_fill_bar(bpm=P.bpm, energy=(0.45, 0.9))
            if f: bar.update({q: (bar[q][:8] if fill == "gmd8" else f[q][:8]) + f[q][8:] for q in "kshtc"})
            else: fill = "lin8"
        if fill in self.LIN:
            seq = self.tr.choice(self.LIN[fill]); L = {q: list(bar[q]) for q in "kshtc"}
            for j, ch in enumerate(seq):
                p = 16 - len(seq) + j
                for q in "kshtc": L[q][p] = "."
                if ch == "S": L["s"][p] = "X" if j == 0 else "x"
                elif ch == "K": L["k"][p] = "x"
                elif ch == "N": L["c"][p] = "N"; L["k"][p] = "X"
                else: L["t"][p] = ch
            bar = {q: "".join(L[q]) for q in "kshtc"}
        if crash: bar["c"] = ("C" if crash is True else crash) + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
        self.bar(b, **bar)
    def _notes(self, tab, long_=None):
        """タム・シンバル: 16マスの字 → 「音:拍」。long_ があれば、次に打つまで（いちばん長くて long_ 拍）鳴らしたままにする（シンバルを、とちゅうで止めない）"""
        ev = [(b * 4 + j / 4, tab[c.lower()], c.isupper()) for b in sorted(self.B) for j, c in enumerate(self.B[b]["t" if tab is self.TOM else "c"]) if c.lower() in tab]; out = []; z = 0.0; T = P.total * 4
        for i, (t, n, hard) in enumerate(ev):
            nx = ev[i + 1][0] if i + 1 < len(ev) else T; d = min(nx - t, long_ or 0.5, T - t)
            while t - z > 1e-6: g = min(16.0, t - z); out.append(f"R:{g:g}"); z += g
            out.append(f"{n}:{d:g}" + ("!" if hard else "")); z = t + d
        while T - z > 1e-6: g = min(16.0, T - z); out.append(f"R:{g:g}"); z += g
        return " ".join(out) if ev else ""
    def parts(self):
        """辞書の JSON と同じ、パートごとの大きさ・ゆらぎ・まん中への寄せ"""
        grid_ = lambda q, f=lambda c: c: "g:" + "".join("".join(f(c) for c in self.B[b][q]) if b in self.B else NO for b in range(P.total)); nar = lambda m: [{"type": "narrow", "mix": m}]; q = dict(pan=0, amp="auto", gainDb=-4)
        ps = [dict(q, role="キック", instrument="kick", volume=0.2277, human=0.6, fx=nar(0.7), notes=grid_("k")), dict(q, role="スネア", instrument="snare", volume=0.117, push=0.02, fx=nar(0.7), notes=grid_("s")),
              dict(q, role="ハイハット", instrument="hihat", volume=0.063, push=-0.012, human=1.2, fx=nar(0.4), notes=grid_("h", lambda c: "." if c == "O" else c)), dict(q, role="ハイハット（開く）", instrument="hihat", volume=0.0252, push=-0.012, human=1.2, fx=nar(0.4), notes=grid_("h", lambda c: c if c == "O" else ".")),
              dict(q, role="タム", instrument="tom", volume=0.1552, fx=nar(0.7), notes=self._notes(self.TOM)), dict(q, role="シンバル", instrument="crash", volume=0.0513, fx=nar(0.4), notes=self._notes(self.CY, 8.0)), dict(q, role="ライド（刻み）", instrument="crash", volume=0.045, pan=0.22, fx=nar(0.4), notes=self._notes(self.RD, 1.0))]
        return [p for p in ps if p["notes"].replace("g:", "").replace(".", "").replace("R:", "").strip(" 0123456789")]
    GLOBAL = dict(barsPerChord=1, repeats=1, autoAccompaniment=False, feel="vocaloid", tone="rock", dynamics="natural", human=0.35, humanProfile="role", humanDist="triangle", autoScoop=False, guitarWobble=False,
                  drumMix={"kick": {"level": 1.0}, "crash": {"level": 0.8}, "snare": {"level": 0.95}, "hat": {"level": 0.85}}, swing16=0.0, grooveFeel="laid")
    def write(self, path, title):
        """ドラムだけの JSON（1本のステムとして描く）: node tools/composer/stems.mjs <これ> --drums naked … --only drums"""
        json.dump(dict(self.GLOBAL, title=f"{title}（ドラム）", bpm=P.bpm, beats=4, bars=P.total, chords=" ".join(["C"] * P.total), parts=self.parts()), open(path, "w"), ensure_ascii=False); print("○ ドラム", len(self.parts()), "パート・", len(self.B), "小節")
    def use(self): K.drum_parts = lambda insts=None: self.parts()

# ================= ギター =================
def pl(mix, size=2.4, pre=14): return {"type": "plate", "mix": mix, "size": size, "tone": -0.1, "predelay": pre, "lowcut": 300}
GBASE = dict(powerChord=False, release=0.5, chorus=0, humanPitch=0, noScoop=True, double=False)
CLEAN = dict(GBASE, amp="crystal", sustain=1.6, fx=[{"type": "filter", "kind": "highpass", "freq": 130, "q": 0.6}, {"type": "eq", "low": 0, "mid": -1.5, "midHz": 400, "high": 0}, pl(0.2, 2.8)])
ACO = dict(GBASE, amp="crystal", bright=-0.35, sustain=1.4, fx=[{"type": "filter", "kind": "highpass", "freq": 110, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 8500, "q": 0.5}, pl(0.12, 2.0)])
class Track:
    def __init__(self, role, stem, inst, pan, **k): self.role, self.stem, self.inst, self.pan, self.k, self.ev, self.vel = role, stem, inst, pan, k, [], {}
class Guitars:
    """1弦ごとに1パート（弦ごとに鳴りつづける）。別の JSON に書き出して、ステムとして足す"""
    def __init__(self, seed=1):
        import gtr2_lib as G2
        self.G2 = G2; self.all = []; self.st = {}; self.rng = random.Random(seed); self.tot = P.total + 1; tot = self.tot
        class S: bpm = P.bpm; nb = tot; bar_beat = staticmethod(lambda b_: b_ * 4.0)
        self.S = S
    def tr(self, n, name, stem, inst, pan, **k):
        ts = [Track(f"{name}{i + 1}", stem, inst, pan, **k) for i in range(n)]; self.all.extend(ts); return ts
    def strummer(self, name, stem, inst, pan, seed, gap=0.02, **k):
        ts = self.tr(6, name, stem, inst, pan, **k); s = self.G2.Strummer(ts, self.S, seed); s.gap = gap
        for t in ts: self.st[id(t)] = s
        return s
    def rest(self, s, b): s.end(b); s.last = None                                     # b 小節の頭で、鳴っている弦を止める
    def note(self, t, beat, d, p, v, mk=""): t.ev.append((beat, d, p, v, mk))
    def ld(self, tr_, b, txt, v=100, up=0, slide="//@0.3"):
        """書いた旋律（音:拍。/ を付けた音は、下から滑りこむ）"""
        t = b * 4.0
        for x in txt.replace("|", " ").split():
            n_, q = x.split(":"); sl = q.endswith("/"); d = float(q.rstrip("/"))
            if n_ != "R": tr_.ev.append((t, d * (0.985 if d >= 1 else 0.96), N(n_) + up, v + self.rng.randint(-3, 3), (slide if sl else "") + (">" if d >= 2.5 else "")))
            t += d
        return t / 4 - b
    def write(self, path, title, di="emily", layers=None):
        """layers: {もとのステム: (新しいステム, アンプなどの設定)} … 同じ演奏を、別のアンプでも描いて重ねる（例: 歪みの壁に、澄んだ音を重ねる。和音の1音ずつが聞こえる）"""
        parts = []; tot = self.tot
        for t in self.all:
            if not t.ev: continue
            if id(t) in self.st:                                                       # かき鳴らし（Strummer）: 強さは別の並びに入っている
                s_ = self.st[id(t)]; k = s_.tr.index(t); vs = [v for _, v in sorted(s_.vel[k], key=lambda x: x[0])]; es = [(a, d, x.split(":")[0], v, "") for (a, d, x), v in zip(sorted(t.ev, key=lambda e: e[0]), vs)]
            else: es = [(a, d, nm(p), v, m_) for a, d, p, v, m_ in sorted(t.ev)]
            out = []; z = 0.0
            for i, (a, d, n_, v, m_) in enumerate(es):
                a = max(a, z, 0.0); nx = es[i + 1][0] if i + 1 < len(es) else tot * 4; d = min(d, nx - a, tot * 4 - a)
                if d <= 0.03: continue
                while a - z > 1e-4: g = min(16.0, a - z); out.append(f"R:{fmt(g)}"); z += g
                out.append(f"{n_}:{fmt(d)}{m_}%{int(max(35, min(120, v)))}"); z = a + d
            while tot * 4 - z > 1e-4: g = min(16.0, tot * 4 - z); out.append(f"R:{fmt(g)}"); z += g
            parts.append(dict(role=t.role, instrument=t.inst, stem=t.stem, notes=" ".join(out), pan=t.pan, noRestrike=True, humanTiming=0, reverb=0, **t.k))
        for src, (dst, k) in (layers or {}).items():
            for p in [p for p in parts if p["stem"] == src]: parts.append(dict({a: b for a, b in p.items() if a not in ("amp", "ampDrive", "ampCabIr", "guitarTone", "fx")}, stem=dst, role=p["role"] + "・" + dst, **k))
        only = os.environ.get("STEMS"); parts = [p for p in parts if not only or p["stem"] in only.split(",")]
        json.dump(dict(title=f"{title}（ギター）", bpm=P.bpm, beats=4, bars=tot, barsPerChord=1, repeats=1, autoAccompaniment=False, mixRules=2, instrumentCheck=False, diGuitar=di, chords=" ".join(["C"] * tot), parts=parts), open(path, "w"), ensure_ascii=False)
        print("○ ギター", len(parts), "パート・", sorted({p["stem"] for p in parts}))
