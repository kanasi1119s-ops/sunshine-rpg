#!/usr/bin/env python3
"""鍵盤の仲間（夜明けの窓口・鍵盤荘・ラの音 と同じ音の仲間）の曲を書く道具（2026-12-25）。
u17_43・u17_44 の台本の中にあった道具を、どの曲でも使えるようにまとめた。曲の形・和音・旋律・歌詞・その曲だけの音は、ここには入れない（曲の台本に書く）。

台本の書き方:
  import kenban_lib as K; from kenban_lib import *
  K.setup("曲名", BPM, CHS, home=scale(7), keys={...}, scene_keys={...}, swing=0.0)     … 場面と和音。1小節に2つのときは「|」で分ける
  place("場面", [L("お/D4/.5 ま/G4/.5 …"), …])                                            … 歌（かな/音/拍・R拍）
  comp / left / bs / jump / lick / pad / organ / dr …                                   … 伴奏（小節の番号は B0["場面"] ＋ i）
  K.main(dict(voice="clear", ride={…}, MIX={…}, BARS={…}, EQ={…}, tune=関数, after=関数 …))
"""
import sys, os, json, zlib, itertools
from types import SimpleNamespace
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
import song1_expr as SX
SX.QUAL[:0] = [("maj7#11", [0, 4, 11, 6, 2]), ("m11", [0, 3, 7, 10, 2, 5]), ("m7b5", [0, 3, 6, 10]), ("dim7", [0, 3, 6, 9]), ("7#5", [0, 4, 8, 10]), ("9sus4", [0, 5, 7, 10, 2]), ("69", [0, 4, 7, 9, 2]), ("mM7", [0, 3, 7, 11])]
from song1_expr import Song1, chord as pc_chord

BEATS = 4; VOCAL = os.environ.get("VB_VOCAL", "1") == "1"
BREAK = os.environ.get("BREAK") == "1"                                               # BREAK=1: 電子ドラムの下に薄く重ねる「生のドラム」だけの JSON（--drums naked で描く）
P = SimpleNamespace(bpm=120, total=0, swing=0.0, hat=0.0, title="")                    # swing: 全部の楽器がはねる量・hat: ハイハットだけがはねる量（2ステップ）
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)
MAJ = [0, 2, 4, 5, 7, 9, 11]
def scale(r): return [(r + x) % 12 for x in MAJ]

# ================= 場面と和音 =================
B0, LEN, SC, CNH, KEYH, PCH, CN = {}, {}, [], [], [], [], []
def root_pc(c): return NAMES.index(c[:2] if c[1:2] == "#" else c[0])
def setup(title, bpm, chs, home, keys=None, scene_keys=None, swing=0.0, total=None):
    """chs: [(場面, 種類, [和音 …])]。home: 調の音。keys: 和音ごとの、使ってよい音（調の外の和音）。scene_keys: 場面ごとの調（転調）。swing: 16分の裏のおくれ（0〜1。1 で三連符）"""
    P.bpm = bpm; P.title = title; P.swing = swing; keys = keys or {}; scene_keys = scene_keys or {}; t = 0
    for n_, k_, c_ in chs:
        B0[n_] = t; LEN[n_] = len(c_); SC.append((n_, len(c_), k_)); t += len(c_)
        for x in c_:
            h_ = x.split("|"); h_ = h_ if len(h_) == 2 else [h_[0], h_[0]]
            for q in h_: CNH.append(q); KEYH.append(keys.get(f"{n_}:{q}") or keys.get(q) or scene_keys.get(n_) or home); PCH.append(pc_chord(q))
    P.total = t; CN[:] = [CNH[2 * b] if CNH[2 * b] == CNH[2 * b + 1] else CNH[2 * b] + "|" + CNH[2 * b + 1] for b in range(t)]
    assert total is None or t == total, (t, total); return t
def hi_(b, cell=0): return 2 * b + (1 if cell >= 8 else 0)                           # 小節 b・マス cell の、半小節の番号
def split(b): return CNH[2 * b] != CNH[2 * b + 1]
def where(b):
    for n_, L_, k_ in SC:
        if B0[n_] <= b < B0[n_] + L_: return n_, b - B0[n_], L_, k_
    n_, L_, k_ = SC[-1]; return n_, L_ - 1, L_, k_
def sw(t, amt=None):
    """はねる（16分の裏をおくらせる）。拍の時刻 → はねたあとの時刻"""
    amt = P.swing if amt is None else amt
    if not amt: return t
    d = amt / 12; k = np.floor(t / 0.5 + 1e-9) * 0.5; x = t - k
    return float(k + (x * (0.25 + d) / 0.25 if x < 0.25 else 0.25 + d + (x - 0.25) * (0.25 - d) / 0.25))

# ================= 歌 =================（か/音/拍・R拍）
def L(text, beats=8):
    out = []; t = 0.0
    for w in text.replace("|", " ").split():
        if w[0] == "R": d = float(w[1:]); out.append(("R", None, d))
        else: k, p, d = w.split("/"); d = float(d); out.append((k, p, d))
        t += d
    assert abs(t - beats) < 1e-6, (t, beats, text); return out
VOC = []                                                                             # (はじめの拍, かな, 音MIDI, 拍)
def place(name, lines, shift=0, at=0):
    """歌を場面に置く。shift: 半音でずらす・at: はじめの小節"""
    t = (B0[name] + at) * BEATS
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((round(t, 4), k, N(p) + shift, d))
            t += d
    assert t <= (B0[name] + LEN[name]) * BEATS + 1e-6, (name, t / 4 - B0[name], LEN[name]); VOC.sort(); return t / 4 - B0[name]
VT = {"maj9": (4, 7, 11), "maj7": (4, 7, 11), "maj7#11": (4, 11, 2), "m9": (0, 3, 7), "m11": (0, 3, 7, 5), "m7": (0, 3, 7), "9": (0, 4, 7), "7": (0, 4, 7), "7#5": (0, 4, 8), "add9": (0, 4, 7), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9), "7sus4": (0, 5, 7), "sus2": (0, 2, 7),
      "sus4": (0, 5, 7), "": (0, 4, 7), "m": (0, 3, 7), "m7b5": (0, 3, 6), "dim7": (0, 3, 6), "dim": (0, 3, 6), "9sus4": (0, 5, 7), "69": (0, 4, 7, 9), "mM7": (0, 3, 7), "aug": (0, 4, 8)}
COST = {3: 0, 4: 0, 5: 1.2, 6: 5, 7: 2.4, 8: 0.6, 9: 0.6}
def harm(p, h, side, prev=None, main=None, short=False, lo=N("A3"), hi=N("F5")):
    """p の下（side=-1）か上（+1）に重ねる音を1つ選ぶ。和音の3つの音から、3度・6度を先に。main: 本線（p がもう重ねた声のとき）。本線と2度・7度・半音にならない音だけ"""
    if short and main is None: return next(q for q in (p + side * 3, p + side * 4, p + side * 2) if q % 12 in KEYH[h])      # 細かい音は、調の音の3度
    pcs = allow(h, VT); best = None
    for d in range(3, 10):
        q = p + side * d
        if not lo <= q <= hi or q % 12 not in pcs or (main is not None and abs(main - q) % 12 in (0, 1, 2, 6, 10, 11)): continue
        c = COST[d] + (0.18 * abs(q - prev) if prev is not None else 0)
        if best is None or c < best[0]: best = (c, q)
    if best: return best[1]
    if main is not None: return main - 12 if side < 0 or main + 12 > hi else main + 12
    return next(q for q in (p + side * 3, p + side * 4, p + side * 5) if q % 12 in KEYH[h])
HV = {}                                                                              # 重ねる声: 名前 → [(拍, かな, 音, 拍)]
def duet(name, scene, a, z, side, lo=N("A3"), hi=N("F5"), most=False):
    """歌の a〜z 小節に、和音の音で重ねる声（side -1 下・+1 上）を足す。上の声は、合う音がない所では休む。
    most: 小節をまたいでのびる音は、いちばん長く重なる和音に合わせる（食いの音が、次の和音とぶつからないように）"""
    pv = None; t0 = (B0[scene] + a) * 4; t1 = (B0[scene] + z) * 4
    for s, k, p, d in VOC:
        if t0 <= s < t1:
            h = hi_(int(s // 4), int(round((s % 4) * 4)))
            if most: h = max(range(h, min(2 * P.total - 1, int((s + d - 1e-6) // 2)) + 1), key=lambda j: min(s + d, 2 * j + 2) - max(s, 2 * j))
            q = harm(p, h, side, pv, short=d < 0.4, lo=lo, hi=hi)
            if side < 0 or d < 0.4 or q % 12 in allow(h, VT): HV.setdefault(name, []).append((s, k, q, d)); pv = q
def fill(line, syl):
    """旋律の形（音/拍）に、言葉を当てはめる"""
    s = syl.split(); out = []; i = 0
    for w in line.replace("|", " ").split():
        if w[0] == "R": out.append(w)
        else: out.append(f"{s[i]}/{w}"); i += 1
    assert i == len(s), (i, len(s), syl); return " ".join(out)
def notes_of(vs):
    out = []; t = 0.0
    def rest(g):
        while g > 1e-6: out.append(f"R:{fmt(min(g, 16))}"); g -= min(g, 16)
    for s, k, q, d in sorted(vs):
        a, z = sw(s), sw(s + d); rest(a - t); out.append(f"{nm(q)}:{fmt(z - a)}:{k}"); t = z
    rest(P.total * BEATS - t); return " ".join(out)

# ================= 音を置く道具 =================
ROLES = {}
def ev(role, t, L_, p, v, mk=""): ROLES.setdefault(role, []).append((round(t, 4), L_, int(p), int(max(30, min(120, v))), mk))
def cut(role, a, z): ROLES[role] = [e for e in ROLES.get(role, []) if not a * 4 - 1e-6 <= e[0] < z * 4 - 1e-6]      # 小節 a〜z の、その役の音を消す
def jit(t, p, n):
    """強さの小さなゆらぎ（-n〜+n）。拍と高さで決まる（ほかの所を書き直しても、この音の強さは変わらない）"""
    return zlib.crc32(f"{t:.3f}/{p}".encode()) % (2 * n + 1) - n
_S1 = []
def s1(b, hand, role, src, vs=1.0, lo=None, hi=None, pick=None, root=False, tidy=False):
    """曲1の src 小節の弾き方（リズム・強さ・和音の中の役わり）を、その小節の和音に当てはめて置く。半小節で和音が変わるときは、前半と後半を別々に当てはめる。
    9度は使わず（短3度と半音でぶつかる）、和音の音のすぐ上の半音に当たった音は、その和音の音へ下ろす。root: 小節の頭（と、和音の変わり目）の音を、ベースの音にそろえる（左手の低い所で、長7度と根音がぶつからないように）
    tidy: 次の小節へのはみ出しと、和音の外の音ののばしをやめる。長7度の和音で、左手は長7度を根音へ、右手は根音を長7度へ寄せる（ほかの鍵盤が弾く根音・長7度と、半音でぶつからないように）"""
    if not _S1: _S1.append(Song1())
    for half in (0, 1):
        h = 2 * b + half; name = CNH[h].replace("m9", "m7").replace("maj7#11", "maj7").replace("69", "6").replace("9sus4", "7sus4").replace("mM7", "m7"); ct = pc_chord(name)[1]
        ns = list(_S1[0].part(hand, src, name, KEYH[h], b * BEATS, vel_scale=vs, lo=lo, hi=hi))
        if tidy: ns = [e for e in ns if e[2] % 12 in ct or not any(abs(o[0] - e[0]) < 1e-3 and o[2] % 12 in ct and abs(o[2] - e[2]) in (1, 13) for o in ns)]
        for t, L_, p, v in ns:
            q = t - b * BEATS
            if q >= 4 - 1e-3: continue                                                 # 次の小節の頭にかかる音は、次の和音とぶつかるので置かない
            if p % 12 not in ct and (p - 1) % 12 in ct: p -= 1
            if tidy:
                if "maj" in name: r_ = PCH[h][0]; p += (1 if (p - r_) % 12 == 11 else 0) if hand == "L" else (-1 if (p - r_) % 12 == 0 else 0)
                if p % 12 not in ct: L_ = min(L_, 0.25)                                # 和音の外の音は、通りすぎるだけにする
                L_ = min(L_, BEATS - q)                                                # 次の小節の和音へ、かからない
            if root and (q < 0.3 or (split(b) and 2 <= q < 2.3)): p += min(((PCH[h][2] - p) % 12, (PCH[h][2] - p) % 12 - 12), key=abs)
            if (q >= 2 - 1e-6) == bool(half) and (pick is None or pick(q)): ev(role, t, min(L_, 2 - q % 2) if split(b) else L_, p, v)
GRID = {}
def dr(b, k="", s="", h="", c="", r=""):
    """ドラムの1小節（16マス）。k キック・s スネア・h ハット（O＝開く。x X o＝閉じる）・c クラッシュ・r ライド（生のドラムの層だけで鳴る）"""
    for inst, pat in (("kick", k), ("snare", s), ("hihat", h), ("crash", c), ("ride", r)):
        if not pat: continue
        assert len(pat) == 16, (inst, where(b), pat, len(pat)); g = GRID.setdefault(inst, {})
        for i, ch in enumerate(pat):
            if ch != ".": g[b * 16 + i] = ch
def dcut(a, z, insts=("kick", "snare", "hihat", "crash", "ride")):
    """小節 a〜z（小数でもよい）のドラムを消す"""
    for i in insts: GRID[i] = {k: c for k, c in GRID.get(i, {}).items() if not a * 16 - 1e-6 <= k < z * 16 - 1e-6}
def cells(s, b=None):
    cs = s.split(); assert len(cs) == 16, (b, where(b) if b is not None else "", len(cs), s); out = []; i = 0
    while i < 16:
        if cs[i] in ".-": i += 1; continue
        L_ = 1
        while i + L_ < 16 and cs[i + L_] == "-": L_ += 1
        out.append((i, L_, cs[i].split("+"))); i += L_
    return out
def jump(b, s, v=0, head=(0, 3, 6, 10, 13), gain=1.0, role="jump", up=0):
    """跳ぶシンセ（1本で弾く。「+」の2つめからは重ねの役へ）。head: 強く打つマス。大きく跳び上がる所は少し強く"""
    prev = None
    for i, L_, ns in cells(s, b):
        ps = [N(x) + up for x in ns]; p = ps[0]; t = b * 4 + i * 0.25
        a = (106 if i in head else 78) + (6 if i == 0 else 0) + (6 if prev is not None and p - prev >= 8 else 0) + jit(t, p, 5) + v
        ev(role, t, L_ * 0.25, p, a * gain, ">" if L_ >= 3 else "")
        for q in ps[1:]: ev(role + "2", t, L_ * 0.25, q, (a - 14) * gain, ">" if L_ >= 3 else "")
        prev = p
def tone_of(h, tok, base=60):
    """その和音の何番めの音か（1 根音・3・5・7・8 オクターブ上・9・b ベースの音。' で1オクターブ上・, で下）→ MIDI の高さ。base: 根音のいちばん低い高さ"""
    r, pcs, bs_ = PCH[h]; o = tok.count("'") - tok.count(","); d = tok.strip("',")
    if d == "b": return base + ((bs_ - base) % 12) + 12 * o
    pick = lambda xs, df: next((x for x in xs if (r + x) % 12 in pcs), df)
    off = {"1": 0, "3": pick((4, 3, 5, 2), 4), "5": pick((7, 6, 8), 7), "7": pick((10, 11, 9), 12), "8": 12, "9": next((x for x in (14, 13, 15) if (r + x) % 12 in KEYH[h]), 14)}[d]
    return base + ((r - base) % 12) + off + 12 * o
def deg(b, s, base=60):
    """和音の何番めかで書いた句（16マス）を、音の名前の句に直す（jump・lick にそのまま渡せる）"""
    cs = s.split(); assert len(cs) == 16, (where(b), len(cs), s)
    return " ".join(c if c in ".-" else "+".join(nm(tone_of(hi_(b, i), q, base)) for q in c.split("+")) for i, c in enumerate(cs))
def play(role, b, s, v=84, head=(0, 4, 8, 12), mk="", up=0, g=6, long=0.0):
    """書いた句（16マス）を、決めた役で弾く。long: のびる長さを足す（拍）"""
    for i, L_, ns in cells(s, b):
        for x in ns: p = N(x) + up; t = b * 4 + i * 0.25; ev(role, t, L_ * 0.25 + long, p, v + (g if i in head else -g if i % 2 else 0) + jit(t, p, 3), mk if mk else ">" if L_ >= 4 else "")
# ---- キーボード: ピアノの右手 pR・左手 pL と、2台めの鍵盤 gR（右手に重ねる。別々に弾くときは g=0 と G=1） ----
GL = [0.92]                                                                          # 2台めの強さ（ピアノに対して）。場面で変える
def kR(t, L_, ps, v, mk="", roll=0.0, g=None, pn=1.0):
    """右手: 和音は下から上へ roll 拍ずつずらす。いちばん上の音を少し強く。g: 2台めの強さ・pn: ピアノの強さ（0 で弾かない）"""
    ps = sorted(ps); g = GL[0] if g is None else g
    for i, p in enumerate(ps):
        w = v + (6 if i == len(ps) - 1 else -3 if len(ps) > 1 else 0) + jit(t, p, 3)
        if pn > 0: ev("pR", t + roll * i, L_ - roll * i, p, w * pn, mk)
        if g > 0: ev("gR", t + roll * i, L_ - roll * i, p, w * g, mk)
def kL(t, L_, ps, v, mk=""):
    for p in ps: ev("pL", t, L_, p, v + jit(t, p, 3), mk)
# 和音の種類ごとに、右手（RH）とのばす和音（PADS）で使ってよい音（根音からの半音）。長7度の下に根音、9度の下に短3度のような「半音＋1オクターブ」の重なりを避ける
RH = {"maj9": (4, 7, 11, 2), "maj7": (4, 7, 11, 2), "maj7#11": (4, 11, 6, 2), "m9": (3, 7, 10, 2), "m11": (3, 7, 10, 5), "m7": (0, 3, 7, 10), "9": (4, 7, 10, 2), "7": (0, 4, 7, 10), "7#5": (0, 4, 8, 10), "add9": (0, 4, 7, 2),
      "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9), "7sus4": (0, 5, 7, 10), "sus2": (0, 2, 7), "sus4": (0, 5, 7), "": (0, 4, 7, 2), "m": (0, 3, 7), "m7b5": (0, 3, 6, 10), "dim7": (0, 3, 6, 9), "dim": (0, 3, 6), "9sus4": (5, 7, 10, 2), "69": (4, 7, 9, 2), "mM7": (3, 7, 11), "aug": (0, 4, 8)}
PADS = {"maj9": (4, 7, 2), "maj7": (4, 7, 2), "maj7#11": (4, 2, 11), "m9": (0, 7, 10), "m11": (0, 7, 10), "m7": (3, 7, 10), "9": (4, 10, 2), "7": (0, 4, 10), "7#5": (0, 4, 8), "add9": (4, 7, 2), "6": (0, 4, 7), "m6": (0, 3, 9),
        "7sus4": (0, 5, 7), "sus2": (0, 2, 7), "sus4": (0, 5, 7), "": (0, 4, 7), "m": (0, 3, 7), "m7b5": (0, 3, 6), "dim7": (0, 3, 6), "dim": (0, 3, 6), "9sus4": (5, 7, 2), "69": (4, 7, 2), "mM7": (0, 3, 7), "aug": (0, 4, 8)}
#   のばすオルガンは、長7度を使わない（歌や左手の根音と、半音でぶつかるため）
ORG = dict(PADS, **{"maj7#11": (4, 2, 6), "7": (4, 7, 10), "9": (4, 7, 10), "": (0, 4, 7), "6": (0, 4, 9)})
def qual(h): c = CNH[h]; c = c if "/" not in c or c.endswith("69") else c.split("/")[0]; return c[2:] if len(c) > 1 and c[1] == "#" else c[1:]
def allow(h, table): r = PCH[h][0]; return sorted({(r + x) % 12 for x in table[qual(h)]})
KV = {}
def kv(h, n, lo=57, hi=79, top=None, mem=None, move=True, table=None, need=None):
    """右手の和音を選ぶ（h: 半小節の番号・n 声）。前の和音から近い所へ動く。3度（sus は4度）を必ず入れ、ベースが弾く根音はなるべくはぶく。top: いちばん上の音を決める。need: かならず入れる音の名前（0〜11）"""
    r = PCH[h][0]; pcs = allow(h, table or RH); mem = mem or n
    third = next((x for x in (4, 3, 5, 2) if (r + x) % 12 in pcs), 4)                 # 3度 → sus4 → sus2
    must = {(r + third) % 12} & set(pcs) or set(pcs); ps = [p for p in range(lo, hi + 1) if p % 12 in pcs or p == top]; best = None; pv = KV.get(mem)
    for c in itertools.combinations(ps, n):
        if top is not None and c[-1] != top: continue
        s = {p % 12 for p in c}
        if need is not None and need not in s: continue
        if len(s) < min(n, len(pcs)) or (n >= 2 and not must & s): continue
        gaps = [y - x for x, y in zip(c, c[1:])]
        if gaps and (min(gaps) < (3 if n == 2 else 2) or max(gaps) > 9): continue
        if n == 2 and gaps[0] == 6: continue
        if any((y - x) % 12 == 1 for x, y in itertools.combinations(c, 2)): continue      # 半音・半音＋1オクターブの重なりは使わない
        cost = sum(abs(x - y) for x, y in zip(c, pv)) if move and pv and len(pv) == n else abs(sum(c) / n - (lo + hi) / 2) * 2
        cost += 0.35 * abs(sum(c) / n - (lo + hi) / 2) + 3 * sum(1 for g in gaps if g == 2) + (2.5 if len(pcs) > n and r in s else 0)
        if move and pv and len(pv) == n and tuple(c) == tuple(pv): cost += 1.0           # まったく同じ和音が続きすぎないように
        if best is None or cost < best[0]: best = (cost, c)
    assert best, (where(h // 2), CNH[h], n, top); KV[mem] = best[1]; return list(best[1])
def revoice(h, base, step, lo, hi):
    """いちばん上の音を、和音の音の階段で step 段動かし、下の音は近い所で支え直す（同じ和音を同じ形で打ち続けない）"""
    n = len(base); pcs = allow(h, RH); lad = [p for p in range(lo - 1, hi + 6) if p % 12 in pcs]; i = min(range(len(lad)), key=lambda k: abs(lad[k] - base[-1]))
    top = lad[max(n - 1, min(len(lad) - 1, i + step))]
    if n == 1: return [top]
    r = PCH[h][0]; third = next((x for x in (4, 3, 5, 2) if (r + x) % 12 in pcs), 4); best = None
    for c in itertools.combinations([p for p in lad if top - 19 <= p < top], n - 1):
        full_ = c + (top,); gaps = [y - x for x, y in zip(full_, full_[1:])]
        if min(gaps) < (3 if n == 2 else 2) or max(gaps) > 9 or (n == 2 and gaps[0] == 6) or any((y - x) % 12 == 1 for x, y in itertools.combinations(full_, 2)) or len({p % 12 for p in full_}) < min(n, len(pcs)): continue
        cost = sum(abs(x - y) for x, y in zip(c, base)) + (0 if any(p % 12 == (r + third) % 12 for p in full_) else 4)
        if best is None or cost < best[0]: best = (cost, full_)
    return list(best[1]) if best else base
def comp(b, pat, n, v=84, lo=57, hi=79, mk="", roll=0.0, g=None, pn=1.0, mem=None, line=(0,), top=None):
    """右手の伴奏の型（16マス）。X 強く・x ふつう・o 小さく短い合いの手（いちばん下の1音）・- のばす・. 休む。N/n＝次の半小節の和音を先に弾く（食い）。
    line: 打つごとの、いちばん上の音の動き（和音の音の階段で何段上か下か）。伴奏の上に、小さな旋律ができる"""
    assert len(pat) == 16, (where(b), pat, len(pat)); here = {}; i = 0; h_ = 0
    def at(h):
        h = min(h, 2 * P.total - 1)
        if h not in here: here[h] = kv(h, n, lo, hi, top, mem)
        return here[h]
    while i < 16:
        ch = pat[i]
        if ch in ".-": i += 1; continue
        L_ = 1
        while i + L_ < 16 and pat[i + L_] == "-": L_ += 1
        t = b * 4 + i * 0.25; h = hi_(b, i)
        if ch == "o": kR(t, 0.16, [at(h)[0]], v - 26 - (0 if i % 2 == 0 else 3), "'", g=g, pn=pn); i += L_; continue
        if ch in "Nn": h += 1; ps = at(h)
        else: ps = revoice(h, at(h), line[h_ % len(line)], lo, hi) if line[h_ % len(line)] else at(h)
        w = {"X": 14, "N": 14, "x": 0, "n": 0}[ch] + v + (4 if i == 0 else 0) - (0 if i % 2 == 0 else 3); h_ += 1
        kR(t, L_ * 0.25 - (0.03 if L_ > 1 else 0.06), ps, w, mk if L_ >= 6 else "'" if L_ == 1 else "", roll if L_ >= 4 else 0, g=g, pn=pn); i += L_
def base_of(h, lo): h = min(h, 2 * P.total - 1); return lo + ((PCH[h][2] - lo) % 12)
def left(b, pat, v=78, lo=43, oct_=False, role="pL"):
    """左手の型（16マス）。R/r 根音（強い・ふつう）・8 1オクターブ上・5 5度上・t 10度上・a 次の根音へ近づく音（調の音）・c 半音で近づく音・N/n 次の和音の根音を先に・- のばす"""
    assert len(pat) == 16, (where(b), pat, len(pat)); i = 0
    while i < 16:
        ch = pat[i]
        if ch in ".-": i += 1; continue
        L_ = 1
        while i + L_ < 16 and pat[i + L_] == "-": L_ += 1
        h = hi_(b, i); r, pcs, bs_ = PCH[h]; root_ = base_of(h, lo); k = KEYH[h]; nh = h + 1 if (split(b) and i < 8) else 2 * (b + 1)
        fifth = next((x for x in (7, 8, 6, 5) if (bs_ + x) % 12 in pcs), 7); tenth = next((x for x in (16, 15, 17, 14) if (bs_ + x) % 12 in pcs), 12)
        nr = base_of(nh, lo); nr += 12 if nr < root_ - 6 else -12 if nr > root_ + 6 and nr - 12 >= lo - 5 else 0
        if ch in "Nn": p = nr
        elif ch == "a": p = next((q for q in ([nr - 1, nr - 2] if nr >= root_ else [nr + 1, nr + 2]) if q % 12 in k), root_)
        elif ch == "c": p = nr - 1 if nr >= root_ else nr + 1
        else: p = root_ + {"R": 0, "r": 0, "8": 12, "5": fifth, "t": tenth}[ch]
        for q in [p] + (([p + 12] if p + 12 != N("A#3") else [p - 12]) if oct_ and ch in "RrNn" else []): ev(role, b * 4 + i * 0.25, L_ * 0.25 - 0.03, q, v + (12 if ch in "RN" else 0) + (3 if i % 4 == 0 else 0) + jit(b * 4 + i * 0.25, q, 3), ">" if L_ >= 8 else "")
        i += L_
def lick(b, s, v=88, g=None, mk="", pn=1.0, up=0):
    """書いた句（16マス・「+」で重ねる）"""
    prev = None
    for i, L_, ns in cells(s, b):
        ps = [N(x) + up for x in ns]; w = v + (12, -8, 2, -10)[i % 4] + (5 if prev is not None and max(ps) - prev >= 5 else 0)
        kR(b * 4 + i * 0.25, L_ * 0.25 - (0.0 if L_ == 1 else 0.03), ps, w, mk if mk else ">" if L_ >= 4 else "", g=g, pn=pn); prev = max(ps)
def pad(b, v=54, L_=4.0, t=0.0, mk="", n=3, lo=55, hi=74, role="wide", up=0, table=None):
    """のばす和音。半小節で和音が変わるときは、2拍ずつ。mk を "auto" にすると、ふくらんで・しぼむ"""
    for half in ((0, 1) if split(b) else (0,)):
        d = min(2.0, L_ - 2 * half) if split(b) else L_
        if d <= 0: continue
        m_ = mk if mk != "auto" else (("<" if half == 0 else ">") if split(b) else "<>"[b % 2])
        for p in kv(2 * b + half, n, lo, hi, mem=role, table=table or PADS): ev(role, b * 4 + t + 2 * half, d - 0.05, p + up, v, m_)
def organ(b, v=60, L_=4.0, lo=55, hi=77, n=3, hits=None):
    """かわいいオルガンの、のばす和音。hits: [(半分 0/1, 拍, 長さ)] で、打つ所を決める"""
    if hits is None: return pad(b, v, L_, mk="auto", n=n, lo=lo, hi=hi, role="organ", table=ORG)
    for half, t, d in hits:
        for p in kv(2 * b + half, n, lo, hi, mem="organ", table=ORG): ev("organ", b * 4 + t, d, p, v, ">" if d > 2 else "")
def bs(b, pat, v=92, lo=28, role="bass"):
    """ベースの型（16マス）。R/r 根音・8 オクターブ上・5 5度・t 3度（10度）・a 次の根音へ近づく音・c 半音で近づく音・N/n 次の和音の根音を先に"""
    assert len(pat) == 16, (where(b), pat, len(pat)); i = 0
    while i < 16:
        ch = pat[i]
        if ch in ".-": i += 1; continue
        L_ = 1
        while i + L_ < 16 and pat[i + L_] == "-": L_ += 1
        h = hi_(b, i); r = base_of(h, lo); k = KEYH[h]; pcs = PCH[h][1]; nh = h + 1 if (split(b) and i < 8) else 2 * (b + 1); nr = base_of(nh, lo)
        f5 = next((x for x in (7, 8, 6, 5) if (PCH[h][2] + x) % 12 in pcs), 7); f5 = f5 if r + f5 <= 45 else f5 - 12 if r + f5 - 12 >= 26 else f5
        th = next((x for x in (4, 3, 5, 2) if (PCH[h][2] + x) % 12 in pcs), 0)
        if ch in "Nn": p = nr
        elif ch == "a": p = next((q for q in ([nr - 1, nr - 2] if nr > r else [nr + 1, nr + 2]) if q % 12 in k), r)
        elif ch == "c": p = nr - 1 if nr > r else nr + 1
        else: p = r + {"R": 0, "r": 0, "8": 12, "5": f5, "t": th}[ch]
        t = b * 4 + i * 0.25; ev(role, t, L_ * 0.25 - (0.04 if L_ < 6 else 0), p, v + (14 if ch in "RN" else 0) + (4 if i == 0 else 0) + jit(t, p, 3), ">" if L_ >= 10 else ""); i += L_

# ================= パートにする =================
SP = [{"type": "plate", "mix": 0.2, "size": 2.6, "tone": -0.1, "predelay": 15, "lowcut": 350}]
FAR = [{"type": "plate", "mix": 0.3, "size": 3.0, "tone": -0.15, "predelay": 25, "lowcut": 400}]
KEYFX = [{"type": "plate", "mix": 0.14, "size": 2.2, "tone": 0.0, "predelay": 12, "lowcut": 350}]
HZ1 = [{"type": "filter", "kind": "highpass", "freq": 160, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5}, {"type": "plate", "mix": 0.38, "size": 2.8, "tone": -0.2, "predelay": 25, "lowcut": 300}, {"type": "widen", "mix": 0.6}]      # ぼやけたプラックと落ちるパッドは、いつも空間の響きと組で使う
HZ2 = [{"type": "filter", "kind": "highpass", "freq": 160, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6}, {"type": "plate", "mix": 0.45, "size": 3.6, "tone": -0.3, "predelay": 15, "lowcut": 200}, {"type": "widen", "mix": 0.75}]
KPAN = (0.18, 0.3, 0.04, 0.24, 0.1, 0.36)
#   役: [名前, 音色, 楽器, volume, gainDb, fx, ステムを分ける名前, 左右の並び]。ステムの名前に keys・bass を入れると、ミックスで和音・ベースの役になる。曲ごとに SPEC.update(...) で足す・取りかえる
SPEC = {"pR": ["ピアノの右手", None, "piano", 0.2, 0, KEYFX, "piano-keys", (-0.1, -0.24, 0.02, -0.18, -0.06, -0.3)],
        "pL": ["ピアノの左手", None, "piano", 0.2, 0, KEYFX, "piano-keys", (-0.2, -0.3, -0.12)],
        "gR": ["ガラスの電子ピアノ", "kfbDxGlassEp", "lead", 0.1, -2, KEYFX, "glass-keys", KPAN],
        "neon": ["歌のかわりのガラスの電子ピアノ", "kfbDxGlassEp", "lead", 0.1, 4, FAR, "neon-lead", (0.0,)],
        "organ": ["かわいいオルガン（のばす）", "kfbCharmOrgan", "lead", 0.09, 0, SP, "organ-keys", (-0.35, 0.35, -0.12, 0.12)],
        "jump": ["跳ぶシンセ", "kfbPulseGlide", "lead", 0.11, 2, SP, "jump", (0.06,)], "jump2": ["跳ぶシンセの重ね", "kfbPulseGlide", "lead", 0.11, -1, SP, "jump", (-0.16, 0.26)],
        "riff": ["曲1の右手（歌の下）", "kfbPulseGlide", "lead", 0.07, 0, SP, "riff", (-0.12, 0.12, -0.28, 0.28, 0.0)], "left": ["左手の刻み", "kfbPulseGlide", "lead", 0.09, 2, SP, "left-keys", (-0.14, 0.1, -0.26)],
        "hazy": ["ぼやけたサインのプラック", "kfbHazySinePluck", "lead", 0.09, 0, HZ1, "hazy-keys", (0.0, 0.3, -0.3)], "fall": ["音程が落ちるパッド", "kfbVelocityFallPad", "lead", 0.06, 0, HZ2, "fall-pad", (0.0, -0.3, 0.3)],
        "wide": ["広がる和音", "kfbSawKeys", "lead", 0.075, 4, FAR, "wide-pad", (-0.75, 0.75, 0.0)],
        "bass": ["ベース", "kfbDxFmBass", "bass", 0.24, 0, [], "", (0.0,)], "bass2": ["ベースの上の音", "kfbRubberBass", "bass", 0.2, 0, [{"type": "filter", "kind": "highpass", "freq": 230, "q": 0.7}], "top-bass", (0.0,)]}
MONO = {"jump", "neon"}; HUM = {"jump": 0.2, "pR": 0.16, "pL": 0.16, "gR": 0.16, "neon": 0.2}
VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12, "ride": 0.12}
def track_notes(evs):
    out = []; t = 0.0
    for s, d, p, v, mk in evs:
        a, z = sw(s), sw(s + d); gap = a - t
        while gap > 1e-6: out.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)
        out.append(f"{nm(p)}:{fmt(z - a)}{mk}%{v}"); t = z
    gap = P.total * BEATS - t
    while gap > 1e-6: out.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)
    return " ".join(out)
def make_parts(cap=None, detune=None):
    """役ごとの音を、声（同時に鳴る音の数）に分けて、パートにする。detune: {役: (1本めのずれ, 2本めのずれ, 2本めの dB)}"""
    parts = []; cap = cap or {}; detune = detune or {}; gainenv = json.loads(os.environ.get("GAIN", "{}"))
    for role in SPEC:
        if role not in ROLES or not ROLES[role]: continue
        name, patch, inst, vol, gain, fx, stem, pans = SPEC[role]; seen = {}; mono = inst == "bass" or role in MONO; cp = 1 if mono else cap.get(role, 3 if role == "pL" else 6)
        for e in ROLES[role]:                                                        # 同じ時・同じ高さは1つに（長い方・強い方）
            k = (e[0], e[2]); seen[k] = e if k not in seen or (e[1], e[3]) > (seen[k][1], seen[k][3]) else seen[k]
        voices = []
        for e in sorted(seen.values(), key=lambda e: (e[0], -e[2])):
            e = (max(0.0, e[0]),) + e[1:]
            for vo in voices:                                                         # 同じ高さの音がまだ鳴っていたら、弾き直す（前の音をそこで止める）
                s, d, p, v, mk = vo[1][-1]
                if p == e[2] and s < e[0] - 1e-6 < s + d - 1e-6: vo[1][-1] = (s, round(e[0] - s, 4), p, v, mk); vo[0] = e[0]
            free = [i for i, vo in enumerate(voices) if vo[0] <= e[0] + 1e-6]
            if free: i = min(free, key=lambda i: abs(voices[i][1][-1][2] - e[2])); voices[i][0] = e[0] + e[1]; voices[i][1].append(e)
            elif len(voices) >= cp:                                                   # 手（声）が足りない: いちばん近い音を、次の音の頭までで止める
                i = max(range(len(voices)), key=lambda i: -abs(voices[i][1][-1][2] - e[2])); s, d, p, v, mk = voices[i][1][-1]
                if e[0] - s < 0.05: continue
                voices[i][1][-1] = (s, round(e[0] - s, 4), p, v, mk); voices[i][0] = e[0] + e[1]; voices[i][1].append(e)
            else: voices.append([e[0] + e[1], [e]])
        for vi, (_, notes) in enumerate(voices):
            Q = dict(role=name + (str(vi + 1) if len(voices) > 1 else ""), instrument=inst, notes=track_notes(notes), volume=vol, pan=pans[vi % len(pans)], reverb=0, noRestrike=True, humanTiming=HUM.get(role, 0.1 if inst == "bass" else 0.2))
            if patch: Q["patch"] = patch
            g = gain + gainenv.get(role, 0)
            if g: Q["gainDb"] = round(g, 2)
            if stem: Q["stem"] = stem
            if fx: Q["fx"] = fx
            if role in detune: Q["detune"] = detune[role][0]; parts += [Q, dict(Q, role=Q["role"] + "（もう1本の弦）", detune=detune[role][1], gainDb=detune[role][2])]
            else: parts.append(Q)
    return parts
def drum_parts(insts=("kick", "snare", "hihat", "crash")):
    """ドラムをパートにする。ハットの4つめの16分は、この音源だと勝手に開くので、ほんの少し（0.004拍）ずらして閉じたまま鳴らす"""
    out = []; steps = P.total * 16; J = {"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ", "ride": "ライド"}
    for inst in insts:
        g = GRID.get(inst, {})
        if not g and inst == "ride": continue
        Q = dict(role=J[inst], instrument="crash" if inst == "ride" else inst, volume=VOL[inst], pan=0)
        if inst in ("hihat", "ride") or P.swing:
            t = 0.0; toks = []
            for k in sorted(g):
                a = sw(k * 0.25, max(P.swing, P.hat) if inst == "hihat" else None); a += 0.004 if inst == "hihat" and k % 4 == 3 and g[k] != "O" and abs(a - k * 0.25) < 0.004 else 0
                if a - t > 1e-6:
                    gap = a - t
                    while gap > 1e-6: toks.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)
                d = min(0.12 if inst != "ride" else 0.24, min((sw(q * 0.25, max(P.swing, P.hat) if inst == "hihat" else None) for q in (k + 0.5, k + 1) if q in g), default=9e9) - a - 0.002); toks.append(f"{g[k]}:{fmt(d)}" if inst != "ride" else f"D2:{fmt(d)}%{ {'X': 104, 'x': 84, 'o': 62}[g[k]]}"); t = a + d
            gap = P.total * BEATS - t
            while gap > 1e-6: toks.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)
            Q["notes"] = " ".join(toks)
        else: Q["notes"] = "g:" + "".join(g.get(k, ".") for k in range(steps))
        out.append(Q)
    return out
def ghosts(scenes, rate=46, cells_=(1, 3, 6, 9, 11, 14)):
    """生のドラムの層だけに、とても小さい打音（ゴースト）を足す。ほかの場面のドラムは消す"""
    sn = GRID.setdefault("snare", {})
    for b_ in range(P.total):
        n_ = where(b_)[0]
        if n_ not in scenes: dcut(b_, b_ + 1); sn = GRID["snare"]; continue
        here = [k for g in (GRID.get("kick", {}), sn) for k in g if b_ * 16 <= k < (b_ + 1) * 16]
        if not any(b_ * 16 <= k < (b_ + 1) * 16 for k in sn): continue
        last = max(here) % 16
        for c in cells_:
            k = b_ * 16 + c
            if c < last and k not in sn and k - 1 not in sn and zlib.crc32(f"g{b_ % 4}/{c}/{n_}".encode()) % 100 < rate: sn[k] = "o"
class _S:                                                                            # vt3x_lib が使う最小限の「曲」
    def __init__(self): self.bpm = P.bpm; self.beats = BEATS; self.nb = P.total; self.scenes = [(n_, B0[n_], l_, k_) for n_, l_, k_ in SC]
    def sc(self, name): return list(range(B0[name], B0[name] + LEN[name]))
    def scene_of(self, b): return where(min(b, P.total - 1))
CFG = {}
def song_json():
    parts = drum_parts(("kick", "snare", "hihat", "crash", "ride")) if BREAK else make_parts(CFG.get("cap"), CFG.get("detune")) + drum_parts()
    ch = lambda c: c.replace("maj7#11", "maj7").replace("m11", "m7").replace("7#5", "7").replace("dim7", "dim").replace("9sus4", "7sus4").replace("69", "6").replace("mM7", "m")
    js = dict(title=f"{P.title}（{'歌：重音テト' if VOCAL else '伴奏'}・仮）", description=CFG.get("desc", "仮"), bpm=P.bpm, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False, mixRules=2,
              chords=" ".join(ch(CNH[2 * b]) for b in range(P.total)), parts=parts, sections=[{"kind": k, "bars": l} for _, l, k in SC])
    if VOCAL and not BREAK:
        js.update(vocals=[{"voice": "teto", "notes": notes_of(VOC), "volume": 0.74, "pan": 0, "reverb": 0.18, "vibrato": 30, "vibratoRate": 5.3}], vocalLevel=CFG.get("level", 0.85),
                  vocalRide=[[B0[n_] * BEATS, (B0[n_] + LEN[n_]) * BEATS, d_] for n_, d_ in CFG.get("ride", {}).items()])
    return js
def build(path):
    if BREAK: ghosts(CFG.get("ghost", ()))
    js = song_json(); json.dump(js, open(path, "w"), ensure_ascii=False, indent=1)
    print(f"○ {P.title}: パート {len(js['parts'])}・{P.total} 小節（{P.total * 4 * 60 / P.bpm:.1f} 秒）・歌 {len(VOC)} 音（重ねる声 {' ・ '.join(h + str(len(v)) for h, v in HV.items())}）")
    if not VOCAL or BREAK: return
    # ================= 調声 =================
    from vt3x_lib import teto_voice, vocal_polish, remark, sing_ends, backing, rests
    S = _S(); backing(path, 0.9); teto_voice(path, CFG["voice"]); soft = CFG.get("soft", ()); plain = CFG.get("plain", ()); leap = CFG.get("leap", ())
    def tune(x):
        mk = ""; sc = x["scene"]; x["t"] = round(x["bar"] * 4 + x["pos"], 4); x["i"] = x["bar"] - B0[sc]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if sc in soft: mk += "?"
        elif x["kind"] == "chorus" and x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and (sc in leap or x["kind"] == "chorus"): mk += "/"      # 4度以上跳ぶ所でしゃくる
        if x["len"] >= 1.0 and sc not in plain: mk += "~"                                  # のばす音にビブラート（話すような所はまっすぐ）
        return CFG["tune"](x, mk) if "tune" in CFG else mk
    remark(path, S, tune); vocal_polish(path, S, CFG["vib"], **{**dict(scoop=0.3, slash=0.6, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05), **CFG.get("polish", {})})
    dyn = []; base = CFG.get("dyn", {}); rise = CFG.get("rise", {})
    for n_, b0, l_, k_ in S.scenes:
        if n_ not in base: continue
        for q in range(0, l_, 2):
            st = (b0 + q) * BEATS; bs_ = base[n_] + rise.get(n_, 0) * q / 2; dyn += [[st, bs_ - 0.04], [st + 3, bs_ + 0.04], [st + 7.5, bs_]]
    j = json.load(open(path)); m = j["vocals"][0]; m["dynamics"] = dyn; m["debreath"] = 0.5
    if "rcons" in CFG: m["rCons"] = CFG["rcons"]
    for h, (vol, pan) in CFG.get("voices", {}).items():                               # 重ねる声: やわらかい声を多めに、左右へ
        if not HV.get(h): continue
        c = json.loads(json.dumps(m)); c.update(notes=notes_of(HV[h]), volume=vol, pan=pan, vibrato=18, vibratoRate=5.6, vibratoMap=[], blend={"voice": "teto-soft", "amount": 0.4}, reverb=0.26, dynamics=[], consonant=1.15, breaths=0.0); c.update(CFG.get("voice_more", {}).get(h, {})); j["vocals"].append(c)
    json.dump(j, open(path, "w"), ensure_ascii=False)
    n0 = sing_ends(path, S, human=CFG.get("human", 0.5)); fixed = 0; keep = CFG.get("keep")      # 句の終わりをのばす。keep(拍, かな) が真の音は、書いた長さへ戻す（短く切る所・間を空ける所）
    if keep:
        j = json.load(open(path)); want = {}
        for s, k, p, d in VOC + [e for v in HV.values() for e in v]:
            if keep(s, k): want[round(sw(s), 3)] = sw(s + d) - sw(s)
        for v in j["vocals"]:
            t = 0.0; out = []
            for tk in v["notes"].split():
                q = tk.split(":"); L_ = float(q[1]); w = want.get(round(t, 3))
                if q[0] != "R" and w and L_ > w + 1e-3: q[1] = f"{w:g}"; out.append(":".join(q)); out += rests(L_ - w); fixed += 1
                else: out.append(tk)
                t += L_
            v["notes"] = " ".join(out)
        json.dump(j, open(path, "w"), ensure_ascii=False)
    print(f"  句の終わりをのばした: {n0} 音・書いた長さへ戻した: {fixed} 音")

# ================= 書き出したステムの仕上げ（ミックスダウンの前に1回だけ） =================
#   MIX: 場面ごとの音量（dB）。"*" は歌以外の全部、"全部" は全部の場面。静かな場面は、音量ではなく音の種類を減らして作る
#   BARS: 場面の中の一部の小節だけ（はじめ, おわりの次, dB）。歌以外の全部にかける
#   STOP: 止め。（はじめ, おわり, dB, 残す音）＝ 全員が同時に音を止めて、響きも引く所。譜面で休みにしても、残響で埋まって止まって聞こえないときに使う。おわりは次の小節の頭の少し手前（7.985 など）にする
#   EQ: ("hs", 高さHz, dB) 高い所の棚・("pk", 高さHz, dB, Q) 山・("hp", 高さHz) いらない低音を切る・("lp", 高さHz)
EQ0 = {"piano-piano-keys": [("hp", 85), ("pk", 360, -2.0, 1.0), ("hs", 3200, 5.0)], "glass-keys": [("hp", 160)], "organ-keys": [("hp", 180)], "top-bass": [("lp", 5000)], "drums-break": [("hp", 240), ("hs", 6000, -2.0)]}
def biquad(kind, sr, f, g=0.0, q=0.707):
    A = 10 ** (g / 40); w = 2 * np.pi * f / sr; c, sn = np.cos(w), np.sin(w); al = sn / (2 * q)
    if kind == "pk": b = [1 + al * A, -2 * c, 1 - al * A]; a = [1 + al / A, -2 * c, 1 - al / A]
    else:
        k = 2 * np.sqrt(A) * al
        b = [A * ((A + 1) + (A - 1) * c + k), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - k)]; a = [(A + 1) - (A - 1) * c + k, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - k]
    return np.array([[b[0] / a[0], b[1] / a[0], b[2] / a[0], 1.0, a[1] / a[0], a[2] / a[0]]])
def tone(x, sr, chain):
    from scipy.signal import butter, sosfilt
    x = x + (np.random.default_rng(1).standard_normal(len(x)) * 1e-12).reshape((-1,) + (1,) * (x.ndim - 1))      # 長い無音で計算がおそくなるのを防ぐ、聞こえないざらつき（mix_engine.py の grain と同じ）
    for e in chain: x = sosfilt(butter(2, e[1], e[0], fs=sr, output="sos") if e[0] in ("hp", "lp") else biquad(e[0], sr, e[1], e[2], e[3] if len(e) > 3 else 0.707), x, axis=0)
    return x
def eq_of(key): return next((v for k, v in {**EQ0, **CFG.get("EQ", {})}.items() if key.endswith(k)), None)
def soften(x, sr, beats, th=0.008, sig=0.3, w_ms=1.6):
    """ベースの音の頭で、波形が一瞬で跳ぶ所（小さな「プチッ」）だけを、前後 1.6 ミリ秒でなめらかにする。beats: 音の始まり（拍）。ほかの所は変えない"""
    from scipy.ndimage import gaussian_filter1d
    d2 = np.abs(np.diff(x.mean(1), 2, prepend=0, append=0))[:len(x)]; w = int(w_ms / 1000 * sr); env = np.zeros(len(x)); lp = gaussian_filter1d(x, sig / 1000 * sr, axis=0); n = 0
    ramp = np.clip((0.5 - 0.5 * np.cos(np.pi * np.arange(2 * w + 1) / w)) * 1.6, 0, 1)
    for t in beats:
        a = max(0, int((t * 60 / P.bpm - 0.02) * sr)); b = min(len(x), a + int(0.07 * sr))
        for _ in range(2 if b - a > 100 else 0):                                      # 前の音の切れ目と、次の音の出だしの2か所まで
            seg = d2[a:b].copy(); seg[env[a:b] > 0] = 0; i = a + int(seg.argmax())
            if d2[i] < th or i - w < 0 or i + w + 1 > len(x): break
            env[i - w:i + w + 1] = np.maximum(env[i - w:i + w + 1], ramp); n += 1
    return x * (1 - env[:, None]) + lp * env[:, None], n
def scene_mix(key, n, sr):
    """そのステムの、時間ごとの dB の線（場面の変わり目は 40 ミリ秒でつなぐ）"""
    bar = BEATS * 60 / P.bpm; g = np.zeros(n); fade = int(0.04 * sr); MIX = CFG.get("MIX", {}); BARS = CFG.get("BARS", {})
    for name, L_, _ in SC:
        d = sum(v.get(name, 0) + v.get("全部", 0) for k, v in MIX.items() if (k == "*" and key != "vocal") or (k != "*" and (key == k or key.endswith(k))))
        g[int(B0[name] * bar * sr):int((B0[name] + L_) * bar * sr) if name != SC[-1][0] else n] = d
        for a, z, e in BARS.get(name, []) if key != "vocal" else []: g[int((B0[name] + a) * bar * sr):int((B0[name] + z) * bar * sr)] += e
    c = np.cumsum(np.concatenate([np.full(fade, g[0]), g, np.full(fade, g[-1])])); g = ((c[2 * fade:] - c[:-2 * fade]) / (2 * fade))[:n]
    for name, items in CFG.get("STOP", {}).items():                                           # 止め: 30ミリ秒で引いて、8ミリ秒でもどす（次の音の頭にはかからない）
        for a, z, e, *skip in items:
            if key == "vocal" or any(key.endswith(k) for k in (skip[0] if skip else ())): continue
            i, j = int((B0[name] + a) * bar * sr), min(n, int((B0[name] + z) * bar * sr)); d, u = int(0.03 * sr), int(0.008 * sr); w = np.full(j - i, float(e)); w[:d] = e * np.arange(d) / d; w[-u:] = e * np.arange(u)[::-1] / u; g[i:j] += w
    return g
def shape(key, x, sr, say=False):
    """1本のステムに、その曲だけの音の処理（CFG["stem"]）→ 音色（EQ）→ 音の頭 → 場面ごとの音量 をかける"""
    if "stem" in CFG: x = CFG["stem"](key, x, sr)
    ch = eq_of(key); x = tone(x, sr, ch) if ch else x
    if key.startswith("bass-") and "top-bass" not in key: x, k_ = soften(x, sr, sorted({sw(e[0]) for e in ROLES["bass"]})); print(f"  {key}: 音の頭を {k_} か所まるくした") if say else None
    g = scene_mix(key, len(x), sr); return x * (10 ** (g / 20)).reshape((-1,) + (1,) * (x.ndim - 1)), (float(g.min()), float(g.max()), bool(ch))
def after(sj, brk=None):
    """生のドラムの層（BREAK=1 で別に描いたもの）を足してから、1本ずつ shape をかける"""
    import soundfile as sf
    j = json.load(open(sj)); mark = sj + ".after"; D = os.path.dirname(sj); assert not os.path.exists(mark), "もうかけてあります: " + mark
    n = max(sf.info(s["wav"]).frames for s in j["stems"]); sr = sf.info(j["stems"][0]["wav"]).samplerate
    if brk: y, sr2 = sf.read(brk, always_2d=True); assert sr2 == sr; y = np.vstack([y, np.zeros((max(0, n - len(y)), 2))])[:n]; f = os.path.join(D, "drums-break.flac"); sf.write(f, y, sr, subtype="PCM_24"); j["stems"].append(dict(key="drums-break", names=["生のドラム（薄く重ねる）"], wav=f))
    import glob
    for k_, pat in CFG.get("extra", {}).items():                                             # 別に描いたステム（左右のギターなど）を、名前（key）をつけて足す
        pat, bar0 = pat if isinstance(pat, (tuple, list)) else (pat, 0)                       # (場所, 何小節めから置くか)
        fs = sorted(glob.glob(pat)); assert fs, "足すステムがありません: " + pat; y = 0; lead_ = int(round(bar0 * BEATS * 60 / P.bpm * sr))
        for f_ in fs: x, sr2 = sf.read(f_, always_2d=True); assert sr2 == sr; x = np.vstack([np.zeros((lead_, 2)), x]); y = y + np.vstack([x, np.zeros((max(0, n - len(x)), 2))])[:n]
        f = os.path.join(D, k_ + ".flac"); sf.write(f, y, sr, subtype="PCM_24"); j["stems"].append(dict(key=k_, names=["別に描いた " + k_], wav=f)); print(f"  足した: {k_}（{len(fs)} 本）")
    json.dump(j, open(sj, "w"), ensure_ascii=False, indent=1)
    for s in j["stems"] + ([dict(key="vocal", wav=j["vocal"]["wav"])] if j.get("vocal") else []):
        x, sr = sf.read(s["wav"], always_2d=True); y, (a, z, eq) = shape(s["key"], x, sr, say=True); pk = np.abs(y).max()
        if pk >= 0.99: print(f"  × 音が割れます: {s['key']} {pk:.2f}"); sys.exit(1)
        sf.write(s["wav"], y, sr, subtype="PCM_24"); print(f"  {s['key']}: 音量 {a:+.1f}〜{z:+.1f}dB{'・音色' if eq else ''}（山 {pk:.2f}）")
    open(mark, "w").write(json.dumps([CFG.get("MIX"), CFG.get("BARS")], ensure_ascii=False))
def neon_of(pick, up=0):
    """伴奏だけの版: pick(場面, 小節, 拍, かな) が真の音だけ、歌のかわりにガラスの電子ピアノが弾く"""
    if VOCAL: return
    for s, k, p, d in VOC + CFG.get("neon_more", []):
        n_, i, *_ = where(int(s // 4))
        if pick(n_, i, s, k): ev("neon", s, d, p + up, 86 if d >= 1 else 78, ">" if d >= 1 else "")
def main(cfg, name):
    """name に __name__ を渡す。直接動かしたときだけ、書き出す"""
    CFG.update(cfg)
    if "bass" in ROLES and "bass2" in SPEC and "bass2" not in ROLES and not cfg.get("one_bass"): ROLES["bass2"] = list(ROLES["bass"])      # ベースは2種類を重ねる: 低い所と、輪郭（230Hz より上だけ）
    if name != "__main__": return
    if sys.argv[1] == "--after": after(sys.argv[2], sys.argv[sys.argv.index("--break") + 1] if "--break" in sys.argv else None)
    else: build(sys.argv[1])
