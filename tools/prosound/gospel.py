#!/usr/bin/env python3
"""ゴスペル・チョップスのドラム（2026-12-30 人間「ゴスペルチョップスタイルのドラムサウンドちょっと作ってみて」）
  音: Naked Drums の録音（5つのタム・スプラッシュ・チャイナ）を、教会のドラマーのセットのように整える
      高めに張った乾いたスネア／左に置く小さなサブのスネア／高めで、すっと消えるタム5つ／短くて、はっきり分かれるキック／重ねたシンバル（スタック）。クラッシュとライドは、止めずに伸ばす
  演奏: 手と足を、同時に鳴らさずに つなぐ（リニア）。「手2回＋足1回」「手4回＋足2回」のような組を、6連符や32分で、太鼓を移りながら回す。フィルは小節の頭をこえて着地することもある
      組み合わせ（ドラムの教則に共通の言葉）だけを使い、フレーズは、ぜんぶ自分で書いた
使い方: python3 tools/prosound/gospel.py <出力.flac>（見本の演奏）／ from gospel import chop, play"""
import sys, os, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drums import *; from drums import Inst
# 楽器: 名前 → (もとの録音, 音程 半音, 伸ばす長さ 秒, 消える速さ 秒, 大きさ dB)
KIT = {"Kick": ("Kick", .5, .13, .07, 0), "Snare": ("Snare", 3.0, .22, .12, 0), "SideSn": ("Snare", 6.5, .07, .05, -3.5), "Rim": ("SideStick", 1, None, 0, 1),
       "Tom1": ("Tom1", 5.0, .28, .17, 0), "Tom2": ("Tom2", 4.5, .30, .19, 0), "Tom3": ("Tom3", 2.6, .32, .21, 0), "Tom4": ("Tom4", 1.2, .36, .24, .5), "Tom5": ("Tom5", 1.5, .42, .30, 1),
       "HatTight": ("HatTight", .6, None, 0, 0), "HatClosed": ("HatClosed", .6, None, 0, 0), "HatHalf": ("HatHalf", .6, None, 0, 0), "HatOpen": ("HatOpen", .6, None, 0, 0), "HatPedal": ("HatPedal", .6, None, 0, 2),
       "Ride": ("Ride", 0, None, 0, 0), "RideBell": ("RideBell", .5, None, 0, 0), "Crash1": ("Crash1", 1, None, 0, 0), "Crash2": ("Crash2", .5, None, 0, 0), "China1": ("China1", 0, None, 0, 0), "Splash1": ("Splash1", .5, None, 0, 1), "Stack": ("China1", 4, .055, .05, 2)}
HATS = {"HatTight", "HatClosed", "HatHalf", "HatOpen", "HatPedal"}; SHELL = {k for k in KIT if k in ("Kick", "Snare", "SideSn", "Rim") or k.startswith("Tom")}
class Piece(Inst):
    def __init__(s, name):
        base, st, hold, fall, s.db = KIT[name]; super().__init__(base); s.name = name; r = 2 ** (st / 12)
        def shape(x):
            if x is None: return None
            if st: y = resample_poly(x, 1000, int(round(1000 * r)), axis=1).astype(np.float32)[:, :s.L]; x = np.pad(y, ((0, 0), (0, s.L - y.shape[1]), (0, 0)))
            if hold is not None: t = np.arange(s.L) / SR; x = x * np.exp(-np.maximum(t - hold, 0) / fall).astype(np.float32)[None, :, None]
            return x
        s.a, s.c = shape(s.a), shape(s.c)
STEEL = {"Snare": ("SnareSteel", 1.6, .20, .11, 0), "SideSn": ("SnareSteel", 5.0, .07, .05, -3.5)}      # スネアだけ、スチール（鉄の胴）に差しかえる版（2026-12-30 人間「スネアはスチール製の音のが良いかも」）
def render(ev, dur, seed=1, steel=False):
    K_ = dict(KIT); steel and KIT.update(STEEL)
    try: return _render(ev, dur, seed)
    finally: KIT.clear(); KIT.update(K_)
def _render(ev, dur, seed=1):
    """ev=[(秒, 楽器, 強さ)] → マイクごとの音。drums.render と同じ手順で、上のセットを鳴らす"""
    n = int(dur * SR); B = {k: np.zeros(n, np.float32) for k in ("KIn", "KSub", "S1", "S2", "SB", "Hat", "Ride")}; B.update({k: np.zeros((n, 2), np.float32) for k in ("Tom", "OH", "MS", "CR", "FR", "Side")}); R = np.random.default_rng(seed); ev = sorted(ev); by = {}
    for i, (t, k, v) in enumerate(ev): by.setdefault("hat" if k in HATS else k, []).append(i)
    stop = {}
    for g, L_ in by.items():
        for a, b in zip(L_, L_[1:]):
            if g == "hat": stop[a] = (ev[b][0], .030)
            elif g in SHELL: stop[a] = (ev[b][0], .045)
    pan_ = {}
    for name in sorted({k for _, k, _ in ev}):      # 1つずつ読みこんで、使い終わったら捨てる（記憶をへらす）
        s = Piece(name); pan_[name] = s.pan
        for i, (t, k, v) in enumerate(ev):
            if k != name: continue
            l, r = s.pick(v, R); q = l * s.rr + r; g = vol(v) * 10 ** (s.db / 20); a0 = int(t * SR); m = min(s.L, n - a0)
            if m <= 0: continue
            e = np.ones(m, np.float32)
            if i in stop:
                z = int((stop[i][0] - t) * SR); f = int(stop[i][1] * SR)
                if z < m: w = min(f, m - z); e[z:z + w] = np.cos(np.linspace(0, np.pi / 2, f))[:w] ** 2; e[z + w:] = 0
            am = s.a[q, :m] * (g * 10 ** (s.ga[l] / 20) * e)[:, None]
            for j, b in enumerate(("OH", "MS", "CR", "FR")): B[b][a0:a0 + m] += am[:, 2 * j:2 * j + 2]
            if s.c is None:
                if name in ("Stack", "Splash1", "China1"): B["Side"][a0:a0 + m] += am[:, :2] * 1.2      # 近いマイクのないシンバルは、上のマイクの音を少し足す
                continue
            cl = s.c[q, :m] * (g * 10 ** (s.gc[l] / 20) * e)[:, None]
            if name == "Kick": B["KIn"][a0:a0 + m] += cl[:, 0]; B["KSub"][a0:a0 + m] += cl[:, 1]
            elif name in ("Snare", "Rim"): B["S1"][a0:a0 + m] += cl[:, 0]; B["S2"][a0:a0 + m] += cl[:, 1]; B["SB"][a0:a0 + m] += cl[:, 2]
            elif name == "SideSn": y = cl[:, 0] * .75 + cl[:, 1] * .55 + cl[:, 2] * .5; B["Side"][a0:a0 + m] += y[:, None] * np.array([1.15, .55], np.float32)      # サブのスネアは、左に置く
            elif name.startswith("Tom"): p = {"Tom1": -.45, "Tom2": -.15, "Tom3": .15, "Tom4": .42, "Tom5": .65}[name]; B["Tom"][a0:a0 + m] += cl * np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)], np.float32) * 1.414
            elif name in HATS: B["Hat"][a0:a0 + m] += cl[:, 0]
            else: B["Ride"][a0:a0 + m] += cl[:, 0]
        del s
    B["_pan"] = pan_; return B
TARGET["gospel"] = [-3.5, 0, -5.0, -10.0, -15.5, -14.0, -14.5, -11.5, -14.0]
def mix(B, room=0.0, dry=-2.5, tgt="gospel", cl=5.0, show=False):
    """近くて、1つ1つが分かれて聞こえる混ぜ方。弱い音（ゴースト）も聞こえるように、太鼓をしっかりまとめる。部屋の響きは少なめ、シンバルは伸ばす"""
    P = B["_pan"]; g = lambda d: 10 ** (d / 20)
    k = eq(B["KIn"], hpf(36), pk(68, 3.5, 1.1), pk(320, -8, .9), pk(1100, -2, 1), pk(3400, 6, .9), hs(8000, 2)) + eq(B["KSub"], hpf(32), lpf(170), pk(62, 2, 1)) * g(-3); k = gate(k, -46, -16, 70, 60); k = transient(k, 4, -3); k = comp(k, -26, 4, 9, 60, 6, 5, rms=1)
    sn = eq(B["S1"] * .75 + B["S2"] * .55, hpf(110), pk(235, 3, 1.2), pk(560, -4, 1.1), pk(1050, -1.5, 1.4), pk(5000, 4, .9), hs(9500, 3)) + eq(B["SB"], hpf(220), pk(6500, 2, .8)) * g(-4); sn = transient(sn, 3, .5); sn = comp(sn, -30, 4.5, 5, 80, 6, 6.5, rms=1)
    t = eq(B["Tom"], hpf(62), pk(120, 3, 1), pk(430, -5, .9), pk(3800, 5.5, .9), hs(9000, 1.5)); t = transient(t, 3, -.5); t = comp(t, -26, 4, 8, 110, 6, 4.5, rms=1.5)
    sd = eq(B["Side"], hpf(240), pk(900, -2, 1), pk(5200, 3, .9)); sd = comp(sd, -28, 3.5, 5, 80, 6, 4, rms=1)
    h = pan(eq(B["Hat"], hpf(450), pk(1000, -3, 1), hs(9000, 1.5)), P.get("HatTight", -.3) * 1.5) * g(-2.5); r = pan(eq(B["Ride"], hpf(380), pk(3500, 1.5, 1)), P.get("Ride", .4) * 1.2) * g(-1.5)
    oh = eq(B["OH"], hpf(230), pk(420, -4, .8), hs(9000, 3)); oh = comp(oh, -28, 2.5, 14, 140, 8, 1.5, rms=6); ms = eq(B["MS"], hpf(160), pk(450, -3, .8), hs(9000, 2)) * g(-6)
    cr = eq(B["CR"], hpf(60), pk(480, -4, .8), lpf(11000)); cr = comp(cr, -34, 8, 3, 110, 6, 7, rms=2); fr = eq(B["FR"], hpf(120), pk(400, -3, .8)); fr = comp(fr, -42, 4, 6, 180, 6, 9, rms=3)
    sh = pan(k, 0) * .707 + pan(sn, 0) * .707 + t; par = comp(sh + sd * .6, -36, 10, 1.2, 60, 6, 13, rms=1); par = eq(par, hpf(60), pk(400, -4, .8))
    x = sh * g(dry) + sd * g(-3.5) + par * g(-11.5) + h + r + oh * g(1.5) + ms * g(2) + cr * g(-12 + room) + fr * g(-12 + room); x = comp(x, db(x) + 6, 2.5, 20, 110, 8, 1.0, rms=5, hp=90); x = sat(x / .5, 1.0, .5) * .5
    if tgt: x, d = match(x, TARGET[tgt]); show and print("  明るさの直し:", np.round(d, 1))
    return clip(x, cl * .7)
# ============ フレーズの書き方 ============
# 1文字＝1打。S スネア（強く）s 同（そっと）n 同（ふつう） q サブのスネア Q 同（強く） 1〜5 タム（ふつう） ! を前に付けると強く k 足 K 足（強く） h ハット o 開いたハット p 足で踏むハット r ライド b ベル x スタック P スプラッシュ C・D クラッシュ H チャイナ . 休み
#   [ ] でかこむと、同時に鳴らす（[KC] など）
LET = {"S": ("Snare", 120), "s": ("Snare", 40), "n": ("Snare", 84), "q": ("SideSn", 84), "Q": ("SideSn", 116), "1": ("Tom1", 94), "2": ("Tom2", 95), "3": ("Tom3", 97), "4": ("Tom4", 100), "5": ("Tom5", 104), "k": ("Kick", 98), "K": ("Kick", 118), "h": ("HatTight", 84), "g": ("HatTight", 46),
       "o": ("HatOpen", 92), "O": ("HatOpen", 112), "p": ("HatPedal", 92), "r": ("Ride", 88), "b": ("RideBell", 98), "x": ("Stack", 108), "P": ("Splash1", 106), "C": ("Crash1", 116), "D": ("Crash2", 114), "H": ("China1", 112), "R": ("Rim", 100)}
def parse(t):
    o = []; i = 0; t = t.replace(" ", "").replace("|", "")
    while i < len(t):
        if t[i] == "[": j = t.index("]", i); o.append(t[i + 1:j]); i = j + 1
        elif t[i] == "!": o.append(t[i:i + 2]); i += 2
        else: o.append(t[i]); i += 1
    return o
class Player:
    def __init__(s, bpm, seed=5): s.b = 60 / bpm; s.ev = []; s.R = np.random.default_rng(seed)
    def hit(s, beat, c, dv=0, ms=0.0):
        acc = c.startswith("!")
        for z in c.strip("!"):
            if z == ".": continue
            i, v = LET[z]; v = min(125, v + 22) if acc else v; lay = {"Snare": 5 if v > 100 else 1, "Kick": 1.5, "HatTight": -2, "HatOpen": -1}.get(i, 0); s.ev.append((beat * s.b + (ms + lay + s.R.normal(0, 2.6)) / 1000, i, float(np.clip(v + dv + s.R.normal(0, 3), 10, 126))))
    def chop(s, beat, per, txt, v0=0, v1=None, push=0.0):
        """beat 拍から、1拍に per 打ずつ。v0→v1 で、だんだん強く（弱く）。push＝フレーズのまん中で、少し前のめりになる量（ミリ秒）。2打続く音の2つめは、少し弱い"""
        T = parse(txt); v1 = v0 if v1 is None else v1; pv = None
        for i, c in enumerate(T):
            u = i / max(1, len(T) - 1); same = pv is not None and c == pv and c not in ".[" and per >= 6; s.hit(beat + i / per, c, v0 + (v1 - v0) * u - (9 if same else 0), -push * np.sin(np.pi * u)); pv = c
        return beat + len(T) / per
    def play(s, tail=3.0, seed=1): dur = max(t for t, *_ in s.ev) + tail; return mix(render([(t + .12, i, v) for t, i, v in s.ev], dur + .12, seed))
# ============ 見本の演奏（94・17小節） ============
def lay(pl_, beat, **V):
    """グルーヴ: 楽器ごとに16分の型を重ねる"""
    for t in V.values():
        for i, c in enumerate(parse(t)): pl_.hit(beat + i / 4, c, 0, 2.0 if i % 2 else 0.0)
def demo(bpm=94):
    p = Player(bpm); B = lambda n: 2 + n * 4
    p.chop(0, 8, "ssS12k3k 445kS5kk", -8, 8)                                                                   # 入り: 半小節のフィルから
    # 1. ポケット（ゴーストを細かく入れた16分のグルーヴ）→ 6連符の「手2＋足1」
    lay(p, B(0), h=".ghhhghghghhhgO.", k="K..K..K..k.K....", s="..s.S..s.s..S.ss"); p.hit(B(0), "C")
    lay(p, B(1), h="hghghhhghghghghO", k="K.k...K.K..k..k.", s=".s..S.s..s.sS..s")
    lay(p, B(2), h="hghhhghghghhhgOp", k="K..K..K..k.K..k.", s="..s.S..s.sq.S.sq")
    lay(p, B(3), h="hghh", k="K..k", s="..s."); p.chop(B(3) + 1, 6, "Ssk 1sk S12 k23 k34 k5k", -4, 8, 4)
    # 2. リニアのグルーヴ（1打ずつ、かさならない）→ 32分の「手4＋足2」。小節の頭をこえて、2拍めに着く
    for i, t in enumerate(("[KC]hqkShkqhkksShop", "[Kb]shkSqkhKsbkSkop", "[Kb]hqkSskhkhksSqoP")): lay(p, B(4 + i), a=t)
    p.chop(B(7), 4, "[Kb]hsk"); e = p.chop(B(7) + 1, 8, "Ss12kk S123kk Qn23kk S345kk", -2, 6, 5); p.chop(e, 8, "S14kk5kk", 6, 10)
    # 3. 足で4分を打って前に進む → 止める所と、うめる所
    p.hit(B(8) + 1, "[KCS]".strip("[]")); lay(p, B(8), k="........K...K...", o="......O...O...O.", s="......snsnssSsns"); lay(p, B(9), k="K..kK...K..kK.k.", o="..O...O...O...O.", s="ssnsSssnsnssSsqS")
    p.chop(B(10), 8, "[KxS]...12kk [KHS]...34kk"); p.chop(B(10) + 2, 8, "SsSs1122 334455kk", -14, 8, 4)
    p.hit(B(11), "KCD"); lay(p, B(11), p="....p...p...p...", s=".......sss.qs.sn", q=".........q......"); p.chop(B(11) + 3.5, 8, "sSqQ", -8, 4)
    # 4. ソロ4小節: ヘルタ（短・短・長）→ 手1＋足2 → ささやきから大きく（6連符）→ 手5＋足1
    p.chop(B(12), 8, "Ss1.2. Ss2.3. Ss3.4. Ss4.5. Qq1.k. kk", 0, 4); p.hit(B(12), "KC")
    p.chop(B(13), 8, "!1kk!2kk!3kk Skk !2kk!3kk!4kk Skk !4kk!5kk S5", -4, 6, 3)
    p.chop(B(14), 6, "sskssk sqksqk 12k12k 234k!4!5", -34, 12); p.chop(B(15), 8, "!S12s1k !S23s2k !S34s3k !S45s4k !Q11q5k kk", 0, 8, 5)
    p.hit(B(16), "KCD"); [p.hit(B(16) + 1 + i * 2 / 3, c) for i, c in enumerate(("KSH", "K5x", "KSC"))]; p.chop(B(16) + 3, 8, "S122kk5k", 0, 10); p.hit(B(17), "KSCDH", 4)
    return p
if __name__ == "__main__":
    p = demo(); x = p.play(4.2); m = np.abs(x).max(); import master; L = master.lufs(x); x = x * 10 ** ((-13.5 - L) / 20); pk_ = np.abs(x).max()
    if pk_ > .89: x = clip(x, 20 * np.log10(pk_ / .89)); x *= .89 / np.abs(x).max()
    print(f"打音 {len(p.ev)} 長さ {len(x) / SR:.1f}秒 大きさ {master.lufs(x):.1f} 山 {20 * np.log10(np.abs(x).max()):.1f}dB 高さごと {np.round(ltas(x) - ltas(x).max(), 1)}"); f = np.ones(len(x)); q = int(1.6 * SR); f[-q:] = np.cos(np.linspace(0, np.pi / 2, q)) ** 2; sf.write(sys.argv[1], (x * f[:, None]).astype(np.float32), SR, subtype="PCM_24")
