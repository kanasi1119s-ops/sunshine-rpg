# U17-41「ケンケンパ・オクターブ」（仮）Hopscotch Octaves — ピアノだけの曲（30秒）。2026-12-22
# 人間「オクターブ跳ねるピアノ曲を作りましょう。30秒曲でインストインスタ動画も作成してください。」
#   オクターブで跳ねる＝夜明けの窓口のシンセの動き（16分で1〜2オクターブ跳ぶ・同じ音の刻み・2音の和音をまぜる。2026-12-21「めっちゃいいね」）をピアノで
# 物語: 地面にチョークで描いたマス。片足で「ケン・ケン」と跳ね、両足で「パ」と着地しながら、だんだん遠くのマスへ。最後のマスに両足で着地する。
# この曲だけのもの: 「ケン」は単音（1オクターブ跳ぶ）、「パ」はいつも2音の和音（両足で着地）。着地の2音は曲の中でだんだん大きく開いていく（3度→6度→オクターブ→10度）
# 140・ト長調・17小節（約30秒）。始まり1 → A4 → B4 → 山4（4小節めだけ E♭maj7 を借りる）→ 静けさ2（音の種類を減らす）→ 終わり2
# ピアノは Salamander Grand Piano（Alexander Holm）。高い音は尖らないように G6 までにし、高いほど少し弱く
# 使い方: python3 assets-src/ai-songs/_gen/u17_41_hopscotch.py 出力.json
from kp10_lib import *
import os as _os, sys as _sys, re as _re, random as _rnd
from expr_lib import mark, chain, LONG_DIM, RUN_LEGATO
BPM = 140
S = Song("99", "u17-41-hopscotch", "ケンケンパ・オクターブ（仮）", "Hopscotch Octaves", BPM, 4, "G", "major", "ピアノだけ・オクターブで跳ねる（140・ト長調・30秒）")
S.kit = "naked"; S.flags = S.flags + " --piano salamander --space room --space-wet 0.1"
KA = Key("G", "major")
CH = [("始まり", "intro", ["G"]), ("A", "verse", ["Gmaj9", "Em9", "Cmaj7", "D6"]), ("B", "pre", ["Bm7", "Em9", "Am9", "D7sus4"]),
      ("山", "chorus", ["Cmaj9", "D6", "Bm7", "Ebmaj7"]), ("静けさ", "break", ["Cmaj9", "Am9"]), ("終わり", "outro", ["D7sus4", "Gmaj9"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 17, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

PFX = lambda hp: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": 0.2, "size": 2.6, "tone": -0.15, "predelay": 20, "lowcut": 300}]
PT = lambda name, pan, hp=110, ht=0.3: S.track(name, "piano", volume=0.15, pan=pan, reverb=0.0, fx=PFX(hp), humanTiming=ht)
PR = PT("ピアノ（右手の旋律・跳ぶ線）", 0.1, ht=0.2)
PD = PT("ピアノ（右手の旋律・着地の下の音）", 0.08, ht=0.15)
PC = [PT(f"ピアノ（和音{i + 1}）", (0.04, 0.0, -0.04)[i], ht=0.25) for i in range(3)]
PL = [PT(f"ピアノ（左手{i + 1}）", (-0.12, -0.08)[i], hp=35) for i in range(2)]
R = _rnd.Random(4141)
def ev(tr, t, L, note, vel): tr.ev.append((t, L, f"{N(note)}:{L:g}%{max(1, min(127, int(round(vel))))}"))
def bpc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def lo(b, base=31): return base + ((bpc(S.chords[b]) - base) % 12)                    # 左手の根音（G1〜F#2）
def tones(b, center, n=3): return sorted(voice(S.chords[b], center, n))
def pcs(b):
    c = S.chords[b]; return sorted({x % 12 for x in voice(c, 72, 5)} | {bpc(c)})
def pool(b, lo_=62, hi=91): return [p for p in range(lo_, hi + 1) if p % 12 in pcs(b)]
_prev = [79]
def vel_hi(p, v): return v - max(0, p - 84) * 1.2                                   # 高いほど少し弱く（尖らないように）
def hop(b, step, kind, v, wide=1.0):
    """跳ぶ線の次の音: 同じ音（刻み）・1オクターブ（2オクターブ）跳ぶ・6度以上跳ぶ・となり の4種類"""
    P = pool(b); p0 = _prev[0]; r = R.random()
    if r < 0.18 and p0 % 12 in pcs(b): p = p0
    elif r < 0.55:
        cands = [x for x in (p0 + 12, p0 - 12, p0 + 24 * (wide > 1.2), p0 - 24 * (wide > 1.2)) if x and 62 <= x <= 91 and x % 12 in pcs(b)]
        p = R.choice(cands) if cands else min(P, key=lambda x: abs(x - p0))
    elif r < 0.82:
        cands = [x for x in P if 8 <= abs(x - p0) <= 11 + 8 * (wide > 1.2)]; p = R.choice(cands) if cands else R.choice(P)
    else:
        cands = [x for x in P if 1 <= abs(x - p0) <= 4]; p = R.choice(cands) if cands else R.choice(P)
    _prev[0] = p; return p
def line(b, pat, v, wide=1.0, dy_iv=None):
    """16マスの型: x＝単音（ケン）、d＝2音（パ・着地）、-＝のばす、.＝休む。拍の頭を強く、16分の裏を弱く"""
    i = 0
    while i < 16:
        if pat[i] in "xd":
            L = 1
            while i + L < 16 and pat[i + L] == "-": L += 1
            p = hop(b, i, pat[i], v, wide); jump = abs(p - (_hist[-1] if _hist else p)); _hist.append(p)
            vv = v * (1.0 if i % 4 == 0 else 0.78 if i % 2 == 0 else 0.66) + (6 if jump >= 12 else 0) - (6 if jump == 0 else 0) + R.randint(-4, 4)
            ev(PR, b * 4 + i * 0.25, L * 0.25, p, vel_hi(p, vv))
            if pat[i] == "d":
                iv = dy_iv or 4; q = max([x for x in pool(b, 50, 90) if x <= p - iv] or [p - 12]); ev(PD, b * 4 + i * 0.25, L * 0.25, q, vel_hi(q, vv * 0.85))
            i += L
        else: i += 1
_hist = []
def kkp(b, half, v, notes, dy):
    """ケン・ケン・パ（8分・8分・4分）。notes＝(ケン1, ケン2, パの上) の高さ、dy＝パの2音の開き（半音）"""
    t0 = b * 4 + half * 2
    for k, (dt, L, p) in enumerate(((0, 0.5, notes[0]), (0.5, 0.5, notes[1]), (1.0, 1.0, notes[2]))):
        ev(PR, t0 + dt, L * 0.95, p, vel_hi(p, v * (0.82, 0.88, 1.0)[k]))
    ev(PD, t0 + 1.0, 1.0, notes[2] - dy, vel_hi(notes[2] - dy, v * 0.86)); _prev[0] = notes[2]
def soft_lh(b, v):
    r = lo(b) + 12; t = tones(b, 55, 2)
    ev(PL[0], b * 4, 2, r, v); ev(PL[1], b * 4 + 0.5, 1.5, t[-1], v * 0.7)
    ev(PL[0], b * 4 + 2, 2, r - 12 if r - 12 >= 31 else r, v * 0.85); ev(PL[1], b * 4 + 2.5, 1.5, t[0], v * 0.65)
def oct_bounce(b, v, hits=((0, 0), (2, 12), (4, 0), (6, 12), (8, 0), (10, 12), (12, 0), (14, 12))):
    r = lo(b)
    for st, o in hits: ev(PL[o // 12], b * 4 + st * 0.25, 0.45, r + o, v * (1.0 if st % 8 == 0 else 0.82 if o == 0 else 0.7))
def stab(b, pat, v, center=67):
    t3 = tones(b, center, 3)
    for i, c in enumerate(pat):
        if c in "Xx":
            for j, tr in enumerate(PC): ev(tr, b * 4 + i * 0.25, 0.4, t3[j], v * (1.1 if c == "X" else 0.9) - 3 * j)
G = lambda o: 7 + 12 * (o + 1)                                                    # G の高さ（オクターブ o）
RHA = ("x.x.d---x.x.d---", "x.x.d---xxx.xxd-", "x.x.d---x.x.d---", "xx.xxx.xd-x.xxd-")   # A: 前半はケンケンパ、だんだん16分の跳びがまじる
RHB = ("xxxdxx.xxxdxx.xd", "x.xxdxxxx.xdxxx-", "xxdxxx.xdxxxx.xd", "xdxxdxxdxxxxd---")
RHC = ("xxxxdxxxxxdxxxxd", "xxdxxxdxxxdxxdx-", "xxxxdxxxxxdxxxxd", "xdxdxxdxxdxxdd--")

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "始まり":                                                  # 最初のひと跳び: 高い G でケン・ケン（1オクターブ跳ぶ）・パ（3度の2音）を2回
        kkp(b, 0, 92, (G(4), G(5), 83), 4); kkp(b, 1, 98, (G(4) + 4, G(5) + 4, 86), 4)        # 前奏が小さすぎないように、はっきり跳ぶ
        ev(PL[0], b * 4, 2, G(2), 70); ev(PL[1], b * 4 + 2, 2, G(2) + 4, 64)                     # 左手も G と B を置く（地面）
    elif n == "A":                                                     # 片足で跳ねていく: 左手はやわらかい和音、パは6度
        soft_lh(b, 62 + 2 * i); line(b, RHA[i], 80 + 2 * i, 1.0, 9)
    elif n == "B":                                                     # だんだん速く遠くへ: 16分で跳ぶ線・同じ音の刻み・2音。左手もオクターブで弾む。パはオクターブ
        oct_bounce(b, 66 + 2 * i); line(b, RHB[i], 86 + 2 * i, 1.0 + 0.1 * i, 12)
        if i == 3: stab(b, "....X.....X.X...", 70)
    elif n == "山":                                                    # いちばん遠いマス: 2オクターブ跳び・左手は3・3・2・和音を3・3・2で食い込ませる。パは10度
        r = lo(b)
        for st, L_, k in ((0, 0.7, 1.0), (6, 0.7, 0.92), (12, 0.7, 0.96)):
            ev(PL[0], b * 4 + st * 0.25, L_, r, 90 * k); ev(PL[1], b * 4 + st * 0.25, L_, r + 12, 74 * k)
        stab(b, "X.....x.....x...", 74 + 2 * i); line(b, RHC[i], 92 + 2 * i, 1.6, 15)
    elif n == "静けさ":                                                # 息をととのえる: 高い所でゆっくりケンケンパ（4分・4分・2分）。左手は長い根音だけ。音の種類を減らす
        t0 = b * 4; hi = tones(b, 84, 3)
        for k, (dt, L_, p, v) in enumerate(((0, 1, hi[2], 86), (1, 1, hi[2] - 12, 80), (2, 2, hi[1], 88))):
            ev(PR, t0 + dt, L_ * 0.95, p, v)
        ev(PD, t0 + 2, 2, hi[1] - 12, 76); ev(PL[0], t0, 4, lo(b) + 12, 78); ev(PL[1], t0 + 2, 2, tones(b, 60, 2)[1], 64)   # 急に小さくしない（音の種類だけ減らす）
        for st in (2, 6, 10, 14): ev(PC[0], t0 + st * 0.25, 0.3, tones(b, 72, 3)[1], 46)        # 8分の裏でそっと刻む（足ぶみ）
    elif n == "終わり":                                                # 最後のマス: 1小節めは16分で跳びながら下りてくる → 2小節めで最後のケンケンパ（G の2オクターブの着地）
        if i == 0:
            seq = [86, 74, 81, 69, 79, 67, 76, 64, 74, 62, 72, 60, 69, 67, 74, 79]
            for k, p in enumerate(seq): ev(PR, b * 4 + k * 0.25, 0.25, p, vel_hi(p, 84 - k * 0.8 + (6 if k % 4 == 0 else 0)))
            oct_bounce(b, 72, ((0, 0), (4, 12), (8, 0), (12, 12)))
        else:
            ev(PR, b * 4, 0.45, G(4), 76); ev(PR, b * 4 + 0.5, 0.45, G(5), 82)
            ev(PR, b * 4 + 1, 3, G(5) + 4, 84); ev(PD, b * 4 + 1, 3, G(3) + 4, 78)            # パ: B3 と B5（2オクターブの着地）
            for j, x in enumerate(tones(b, 64, 3)): ev(PC[j], b * 4 + 1 + j * 0.06, 2.9, x, 66 - 3 * j)
            ev(PL[0], b * 4 + 1, 3, G(1), 80); ev(PL[1], b * 4 + 1, 3, G(2), 66)
            ev(PR, b * 4 + 2.5, 1.5, G(6) - 12, 52)                                             # 高い G を最後に（そっと）

# 楽器の表情（2026-12-17 決まり）: 跳ぶ線はつなぐ音と、のばしながら小さくする音。和音・左手の長い音は小さくしていく
mark(PR, chain(RUN_LEGATO, LONG_DIM)); mark(PD, LONG_DIM)
for tr in PC: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.4 else "")
for tr in PL: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "")
S.fade_out = 0
S.desc = ("仮: ピアノだけの曲（30秒）。オクターブで跳ねる（16分で1〜2オクターブ跳ぶ・同じ音の刻み・2音の着地）。140・ト長調。"
          "チョークで描いたマスを、ケン・ケン・パで跳んでいく曲。ピアノは Salamander Grand Piano（Alexander Holm）")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save
path = _sys.argv[1]
js = load(path)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["grooveFeel"] = "tight"; js["human"] = 0.3
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("instrument") not in ("kick", "snare", "hihat", "crash", "tom", "ride") and p_.get("patch") != "kfbSineLead"]
js.pop("vocals", None)
save(path, js)
