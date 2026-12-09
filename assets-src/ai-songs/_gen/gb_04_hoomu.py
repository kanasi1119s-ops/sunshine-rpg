# GB04「始発のホーム（仮）」— 2026-12-09 人間「ギターのアルペジオとベースだけで完結する曲」→ GB03「坂の上の鐘」は「聴きにくい。別の曲で作りましょう」
#   どこが聴きにくかったか → 「そもそもベースとギターのメロディが良くない」。GB03 と差しかえる。
# 何がだめだったか（自分の書き方を見直した）:
#   - 旋律: 和音の音を拾って作り、付点のリズムで跳ぶ（アルペジオのような）線になっていた。口ずさめる線ではなかった
#   - ベース: 「根音・5度・オクターブ」の決まった型（toll・climb・wait）を並べただけで、線としてつながっていなかった
#   - ギター4〜5本・付点8分のやまびこ・開放弦を全部の和音で鳴らし続けたこと → 聴きにくさを増やした
# この曲の作り方（bs_02 v16〜17 で学んだ「歌の旋律の作り方」を、ギターの旋律にも使う）:
#   1. 旋律を先に書く。和音を見ずに、口ずさめる線を書く。となりの音へ進むのを基本にし、跳ぶのは句の頭と山の手前だけ。くり返しと答えで作る
#   2. 和音は旋律に合わせて、あとから決める。拍の頭とのばす音は和音の音にする
#   3. ベースは1本の線: 根音（2拍）→ 和音の音（1拍）→ 次の和音の根音へ、となりの音から近づく（1拍）。同じ音を続けない。句の終わりはのばす。
#      「走る車輪」では、ベースが旋律を歌う（自分で書いた線）
#   4. ギターは3本だけ: Rギター（クリーン・アルペジオ）、Lギター（アコギ・サビと最後だけ・4分の親指）、リードギター（クリーン・旋律）。歪みと付点8分のやまびこはやめる
#   5. アルペジオは docs/sound/arpeggio-guide.md: 押さえ方は前の和音からいちばん近い音へ（声部の進み）、型は3弦を軸にした行き来（上がるだけ・下がるだけにしない）
# 物語: 夜明け前の駅。電車が近づいて止まる → ホームで待つ → 走り出す → トンネル → 明るい所へ出る（1音上へ転調） → 遠ざかって消えていく。
# 形: くじ（form_dice.py --skeleton 5150 270 84 --min-chorus 2）の骨組み（始まり＝立ち上げからいきなり落とす／終わり＝フックをくり返しながら消える／
#   句＝休みから入って最後をのばす・同じ音を連打してから跳ぶ・低い音から6度以上跳ぶ）を使い、場面の並びは聴きやすさのために引き直した
from kp10_lib import *
from vp25_lib import nm, chord_pcs, parse_chord
import os as _os, sys as _sys, random as _r
VOCAL = False

S = Song("99", "gb-04", "始発のホーム（仮）", "First Train Platform", 84, 4, "G", "major", "ギターのアルペジオとベースだけの曲（インスト）")
S.kit = "naked"; S.flags = "--bass bnb " + S.flags + " --space hall --space-wet 0.12"
if True:   # NO_LEAD（下で決める）: リードなしは、まばらなアルペジオの山が仕上げ前で 1.14 まで出て、最後のリミッターが一音ごとに押さえた（-1.5〜1.9dB の段差）→ 仕上げの大きさを少し下げる
    S.flags = S.flags.replace("--master -13.5", "--master -15.0")
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}
def chk(name, bars):
    for k, s in enumerate(bars):
        t = sum(float(x.split(":")[1].rstrip("!")) for x in s.split())
        assert abs(t - 4) < 1e-6, (name, k, t, s)
    return bars

A_ = ["G", "Bm/F#", "Em7", "D", "C", "G/B", "Am7", "D"]
A2_ = ["G", "Bm/F#", "Em7", "D", "C", "G/B", "Am7|D7", "G"]
CH_ = ["Em7", "Cadd9", "Am7", "D", "Cmaj7", "Am7", "D", "G"]
HK_ = ["G", "Bm7", "Cmaj7", "D", "G", "Bm7", "Cm6", "D"]
UP = {"G": "A", "Bm7": "C#m7", "Cmaj7": "Dmaj7", "D": "E", "Cm6": "Dm6", "E7": "F#7", "Cadd9": "Dadd9", "Am7": "Bm7", "D7": "E7", "Gmaj7": "Amaj7"}
SCN = [("近づく電車", "verse", ["G", "Bm/F#", "Em7", "D"]),
       ("静かなホーム", "verse", ["G", "C/G", "Em7", "D"]),
       ("A", "verse", A_), ("A'", "verse", A2_),
       ("サビ", "chorus", CH_),
       ("フック", "drop", HK_),
       ("走る車輪", "pre", ["Em7", "Cmaj7", "Am7", "Bm7", "Cmaj7", "D", "Esus4", "E"]),
       ("サビ2", "chorus", ["Am7", "Bm7", "Cmaj7", "D"] + CH_),
       ("トンネル", "break", ["D", "D"]),
       ("最後のサビ", "chorus", ["E7", "Cadd9", "Am7", "D7", "Cmaj7", "Am7", "D", "Gmaj7"] + [UP[c] for c in ["E7", "Cadd9", "Am7", "D7", "Cmaj7", "Am7", "D", "G"]]),
       ("遠ざかる", "outro", [UP[c] for c in HK_] * 2)]
for n, k, chs in SCN: S.scene(n, len(chs), k, chs)
S.plain_scenes = tuple(n for n, *_ in SCN)
LY = Lyrics(S)
ch_at = lambda b: S.chords[b].split("|")

# ================= 旋律（先に書いた。和音はこれに合わせた）=================
# A: 「休みから入って、最後をのばす」句。2小節の問い（上がってのばす）→ 2小節の答え（同じ頭で始まり、上へ跳んで下りる）→ 4小節でしめくくる
# v2: リズムを、よくある形（2分・4分の並び。今までの曲と 71% 同じ形だった）から、この曲だけの「付点8分＋16分のはずみ（スキップ）」に変えた。音の高さの線は同じ
MA = chk("A", ["R:1 B4:0.75 C5:0.25 D5:1.5 B4:0.5", "A4:0.75 G4:0.25 A4:0.5 B4:2.5", "R:1 B4:0.75 C5:0.25 D5:1 G5:1", "F#5:1.5 E5:0.25 D5:2.25",
               "R:0.5 E5:0.5 E5:0.25 D5:0.75 C5:1 B4:1", "B4:1.5 A4:0.5 G4:0.75 B4:1.25", "C5:1.25 B4:0.25 A4:1.5 E5:1", "D5:3 R:1"])
MA2 = MA[:4] + chk("A'", ["R:0.5 E5:0.5 E5:0.25 F#5:0.75 G5:1 E5:1", "D5:1.5 B4:0.25 G4:0.75 B4:1.5", "C5:1.25 B4:0.25 A4:1.5 F#4:1", "G4:4"])
# サビ: 「同じ音を3回打ってから跳ぶ」。1回めは B5 へ（6度）、2回めは A5 へ（5度）と跳ぶ先を変える。後半は階段で上って B5 → 下りて G5 で落ち着く
MS = chk("サビ", ["R:0.5 D5:0.25 D5:0.25 D5:0.5 B5:2! A5:0.5", "G5:0.75 E5:1.25 D5:2", "R:0.5 D5:0.25 D5:0.25 D5:0.5 A5:2! G5:0.5", "F#5:1.25 E5:0.75 D5:2",
                  "R:0.5 E5:0.25 F#5:0.25 G5:0.5 A5:1.25 B5:1.25!", "A5:1.25 G5:0.25 E5:1.5 C5:1", "D5:0.75 E5:0.25 F#5:1 A5:1.25 F#5:0.75", "G5:4"])
# サビ2の前の4小節: 「低い音から6度以上跳ぶ」
MS2IN = chk("サビ2の入り", ["R:1 E4:0.5 C5:2.5", "B4:0.75 A4:1.25 F#4:2", "R:1 E4:0.5 E5:2.5", "D5:0.75 C5:0.25 B4:1 A4:2"])
# フック: 短い歌のような句。3小節めで、F# を一瞬かすめる。2回めの7小節めは Cm6 に合わせて E♭ を使う
MH = chk("フック", ["R:0.5 D5:0.25 G5:1.25 F#5:0.5 E5:0.5 D5:1", "E5:0.25 D5:0.75 B4:1 A4:2", "R:0.5 D5:0.25 G5:1.25 F#5:0.5 G5:0.5 A5:1", "B4:1.25 C5:0.25 D5:2.5",
                    "R:0.5 D5:0.25 G5:1.25 F#5:0.5 E5:0.5 D5:1", "E5:0.25 F#5:0.75 D5:1 B4:2", "R:0.5 C5:0.25 D#5:1.25 D5:0.5 C5:0.5 A4:1", "F#4:0.75 G4:0.25 A4:3"])
def tr(bars, k):
    out = []
    for s in bars:
        o = []
        for x in s.split():
            n, d = x.split(":", 1)
            o.append(x if n == "R" else f"{nm(midi(n) + k)}:{d}")
        out.append(" ".join(o))
    return out

# ================= 楽器 =================
TUN = [40, 45, 50, 55, 59, 64]
CSP = {"amp": "crystal", "chorus": 0, "reverb": 0.26, "humanPitch": 0, "sustain": 2.0, "release": 0.9,
       "fx": [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.7}, {"type": "eq", "low": 0, "mid": -2.0, "midHz": 350, "high": 0.5}]}
AGS = {"amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.5, "bright": -0.4, "reverb": 0.2,
       "fx": [{"type": "filter", "kind": "highpass", "freq": 110, "q": 0.7}, {"type": "eq", "low": 0, "mid": -3.0, "midHz": 300, "high": 0}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.6}]}
LSP = {"amp": "crystal", "chorus": 0, "reverb": 0.3, "humanPitch": 0, "sustain": 1.8, "release": 0.7,
       "fx": [{"type": "filter", "kind": "highpass", "freq": 160, "q": 0.7}, {"type": "compressor", "threshold": -20, "ratio": 3, "attack": 0.003, "release": 0.12}, {"type": "delay", "beats": 1.0, "mix": 0.12, "feedback": 0.25}, {"type": "filter", "kind": "lowpass", "freq": 7500, "q": 0.6}]}

class Gtr:
    def __init__(self, name, inst, spec, seed):
        self.tr = [S.track(f"{name}{6 - i}弦", inst, **spec) for i in range(6)]
        self.ring = {}; self.rng = _r.Random(seed); self.prev = {}
    def stop(self, s, t):
        if s in self.ring:
            t0, m, v, mx = self.ring.pop(s); L = max(0.08, min(t - t0, mx))
            self.tr[s].ev.append((t0, L, f"{nm(m)}:{L:.3f}%{int(max(30, min(118, v)))}"))
    def stop_all(self, t):
        for s in list(self.ring): self.stop(s, t)
    def pluck(self, s, t, m, v, mx=8.0):
        t = max(0.0, t); self.stop(s, t - 0.004); self.ring[s] = (t, m, v, mx)
    def voicing(self, ch, top=67):
        """和音の押さえ方: 低音の弦（6弦か5弦）に根音（分数和音なら下の音）、上の弦は「前の押さえ方の同じ弦の音」にいちばん近い和音の音（声部の進み）"""
        root, q, bass = parse_chord(ch); pcs = chord_pcs(ch); bp = midi(bass + "2") % 12
        cand = [(s, m) for s in (0, 1) for m in range(TUN[s], TUN[s] + 6) if m % 12 == bp]
        bs, bm = min(cand, key=lambda x: (x[1] < 40, abs(x[1] - self.prev.get("bass", 45)), x[0]))
        v = {bs: bm}
        for s in range(bs + 1, 6):
            opts = [m for m in range(TUN[s], TUN[s] + 8) if m % 12 in pcs and m <= top]
            if not opts: continue
            want = self.prev.get(s, TUN[s] + 2)
            v[s] = min(opts, key=lambda m: (abs(m - want), m))
        self.prev = {**{s: m for s, m in v.items() if s != bs}, "bass": bm}
        return v, bs
    def change(self, v, t):
        for s in list(self.ring):
            if s not in v or v[s] != self.ring[s][1]: self.stop(s, t - 0.03)

GC = Gtr("Rギター（クリーン・アルペジオ）", "guitar", {"volume": 0.12, "pan": 0.22, **CSP}, 3)
GA = Gtr("Lギター（アコギ・親指）", "guitar", {"volume": 0.09, "pan": -0.3, **AGS}, 5)
# ミックスダウン: 旋律の中域が伴奏と同じ（+0.0dB・目安 +2 以上）→ +2.5dB（0.13 → 0.173）
# 旋律のはじく頭が仕上げのリミッターを押して、0:26 で -1.6dB 下がった → 旋律に速いコンプ
LEAD = S.track("リードギター（クリーン・旋律）", "guitar", mono=True, volume=0.173, pan=-0.06, **LSP)
# ミックスダウン（mixdown.py）: ベース − ギターぜんぶ = -2.4dB → -2.1dB（0.07 → 0.055）、サビで測り直して -2.0dB、曲全体で測り直して +1.3dB（0.051）、旋律にコンプを入れたあと測り直して +3dB（0.072）、もう一度 +3dB（0.10）
BASS = S.track("指弾きのベース（5弦）", "bass", volume=0.10, pan=0, fx=[{"type": "eq", "low": 2.0, "mid": -1.5, "midHz": 700, "high": -3.0}, {"type": "filter", "kind": "lowpass", "freq": 1200, "q": 0.6},
                                                                         {"type": "compressor", "threshold": -18, "ratio": 2.5, "attack": 0.012, "release": 0.18}])

def arp(g, b, pat, base=72, ramp=0.0, mx=8.0):
    """アルペジオ。pat は16分のマス: p＝低音の弦、q＝その1本上、2〜5＝弦（5＝1弦）、-＝鳴らしたまま。小節の途中で和音が変わる（|）ときは、3拍めから後ろの和音"""
    t0 = S.bar_beat(b); chs = ch_at(b); half = None
    v, bs = g.voicing(chs[0]); g.change(v, t0)
    for i, c in enumerate(pat.replace(" ", "")):
        if i == 8 and len(chs) > 1:
            v, bs = g.voicing(chs[1]); g.change(v, t0 + 2)
        if c == "-": continue
        s = bs if c == "p" else bs + 1 if c == "q" else int(c)
        if s not in v: continue
        vel = base + g.rng.uniform(-6, 4) + ramp * i / 16 + (8 if i == 0 else 4 if i == 8 else 0) - (5 if s == 5 else 0)
        g.pluck(s, t0 + i * 0.25 + g.rng.uniform(-0.004, 0.008), v[s], vel, mx)

NO_LEAD = True   # 2026-12-09 人間「始発のホームリードギターいらないかな」→ 旋律のリードギターを外す（アルペジオ・アコギ・ベースだけ。はじめの頼み「アルペジオとベースだけで完結する曲」にもどる）
def lead(b, s, k=0, base=70):
    if NO_LEAD: return
    """旋律: 弾く強さは控えめ（強いと頭が「パチッ」と鳴る）。! だけ少し強く"""
    o = []
    for x in s.split():
        n, d = x.split(":"); acc = d.endswith("!"); d = d.rstrip("!")
        o.append(f"R:{d}" if n == "R" else f"{nm(midi(n) + k)}:{d}%{base + (10 if acc else 0)}")
    LEAD.bar(b, " ".join(o))

# ================= ベース（1本の線）=================
MOD_B = sum(len(c) for n, k, c in SCN[:[x[0] for x in SCN].index("最後のサビ")]) + 8    # ここからイ長調
KEY_PC = lambda b: [7, 9, 11, 0, 2, 4, 6] if b < MOD_B else [9, 11, 1, 2, 4, 6, 8]
prev_bass = [43]
def bpick(pc, near, lo=33, hi=50):                      # G1 より下は出だしにプチッが出た（62秒の G1）ので A1 から
    c = [m for m in range(lo, hi + 1) if m % 12 == pc]
    return min(c, key=lambda m: abs(m - near))
def bass_root(ch):
    r, q, bass = parse_chord(ch); return midi(bass + "2") % 12
def walk(b, end=False):
    """根音（2拍）→ 和音の音（1拍）→ 次の和音の根音へ、となりの音階の音から近づく（1拍）。句の終わり（end）は 根音3拍＋近づく音1拍"""
    chs = ch_at(b); r = bpick(bass_root(chs[0]), prev_bass[0])
    nxt = ch_at(b + 1)[0] if b + 1 < S.nb else chs[0]
    if len(chs) > 1:
        r2 = bpick(bass_root(chs[1]), r); tgt = bpick(bass_root(nxt), r2)
        a = app(tgt, r2, b, r, chord_pcs(chs[1])); BASS.bar(b, f"{nm(r)}:2 {nm(r2)}:1 {nm(a)}:1"); prev_bass[0] = a; return
    tgt = bpick(bass_root(nxt), r)
    pcs = sorted(chord_pcs(chs[0]))
    mids = [m for m in range(r + 3, r + 8) if m % 12 in pcs and m != r]
    mid = mids[0] if mids else r + 7
    a = app(tgt, r if end else mid, b, r, chord_pcs(chs[0]))
    if end: BASS.bar(b, f"{nm(r)}:3 {nm(a)}:1")
    else: BASS.bar(b, f"{nm(r)}:2 {nm(mid)}:1 {nm(a)}:1")
    prev_bass[0] = a
def app(tgt, frm, b, r=None, pcs=()):
    """次の根音 tgt へ、音階のとなりの音から近づく。来た方向（frm の側）から入る。根音・直前の音・行き先と同じ音にはしない（同じ音の連打で「引っかかる」のを避ける）"""
    sc = KEY_PC(b)
    ups = [m for m in range(tgt + 1, tgt + 3) if m % 12 in sc]; dns = [m for m in range(tgt - 2, tgt) if m % 12 in sc][::-1]
    chrom = [tgt - 1, tgt + 1]
    order = (dns + ups if frm < tgt else ups + dns) + chrom
    for strict in (True, False):
        for a in order:
            if a in (tgt, frm, r): continue
            if strict and pcs and a % 12 not in sc: continue                       # まずは音階の音だけ
            if strict and pcs and a % 12 not in pcs and any((a + d) % 12 in pcs for d in (1, -1)) and (a + 1) % 12 not in sc and (a - 1) % 12 not in sc: continue
            if pcs and a % 12 not in pcs and any((a + d) % 12 in pcs and (a + d) % 12 not in sc for d in (1, -1)): continue   # 和音の音（音階の外）と半音でぶつかる音は使わない（Cm6 の E♭ と E）
            return a
    return tgt + 7
# 走る車輪: ベースが旋律を歌う（自分で書いた線。和音の音を道しるべに、となりの音でつなぐ）
BMEL = chk("ベースの旋律", ["E2:1 G2:0.5 B2:0.5 D3:1 B2:1", "C3:1.5 B2:0.5 G2:1 E2:1", "A2:1 C3:0.5 B2:0.5 A2:1 E2:1", "F#2:1.5 A2:0.5 B2:1 D2:1",
                           "C2:1 E2:0.5 G2:0.5 B2:1 C3:1", "D3:1.5 C3:0.5 A2:1 F#2:1", "E2:1 A2:0.5 B2:0.5 E3:2", "D3:1 B2:1 G#2:1 F#2:1"])

# ================= 場面ごと =================
P_PIV = ["p-3-5-3-4-3-5-3-", "p-3-4-3-5-3-4-q-"]           # 3弦を軸にした行き来（上がるだけ・下がるだけにしない）
P_CH = ["p-4-3-5-q-4-3-5-", "p-3-5-4-q-3-4-5-"]
P_16 = ["p3534353q3534353", "p3435343q3435343"]
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "近づく電車":                                        # 16分のアルペジオが少しずつ大きくなる（電車が近づく）
        arp(GC, b, P_16[i % 2], base=(64 if NO_LEAD else 58) + 9 * i, ramp=8)     # 始まりが小さすぎた（本体より -11dB）ので、小さめから始めて大きくする幅をせまく
        if i >= 2: BASS.bar(b, f"{nm(bpick(bass_root(ch_at(b)[0]), 43))}:4")
    elif n == "静かなホーム":                                    # いきなり落とす: 4分のゆっくりと、ベースののばす音だけ
        arp(GC, b, "p---3---5---4---", base=84 if NO_LEAD else 62)   # リードなし: 仕上げ（vb25_intro）が、まばらな4分の音の小さい所だけを +1.5dB 持ち上げたり戻したりした（-1.9dB の段差）→ 前奏を元から大きく
        walk(b, end=True)
    elif n in ("A", "A'"):
        arp(GC, b, P_PIV[i % 2], base=64)
        lead(b, (MA if n == "A" else MA2)[i])
        walk(b, end=(i % 4 == 3))
    elif n == "サビ":
        arp(GC, b, P_CH[i % 2], base=70); arp(GA, b, "p---5---q---4---", base=70)
        lead(b, MS[i]); walk(b, end=(i == 7))
    elif n == "フック":
        arp(GC, b, P_PIV[(i + 1) % 2], base=68)
        lead(b, MH[i]); walk(b, end=(i % 4 == 3))
    elif n == "走る車輪":                                        # 16分のアルペジオ（車輪）、ベースが旋律
        arp(GC, b, P_16[i % 2], base=60 + i)
        BASS.bar(b, BMEL[i]); prev_bass[0] = midi(BMEL[i].split()[-1].split(":")[0])
    elif n == "サビ2":
        if i < 4: arp(GC, b, P_PIV[i % 2], base=66); lead(b, MS2IN[i]); walk(b)
        else:
            arp(GC, b, P_CH[i % 2], base=72); arp(GA, b, "p---5---q---4---", base=72)
            lead(b, MS[i - 4]); walk(b, end=(i == L - 1))
    elif n == "トンネル":                                        # 止まる: 1回だけ和音を鳴らして、2小節めは無音
        GA.stop_all(S.bar_beat(b) - 0.02)
        if i == 0:
            v, bs = GC.voicing(ch_at(b)[0]); GC.change(v, S.bar_beat(b))
            for k, s in enumerate(sorted(v)): GC.pluck(s, S.bar_beat(b) + 0.03 * k, v[s], 76 - 2 * k, 3.5)
            BASS.bar(b, f"{nm(bpick(2, prev_bass[0]))}:3")
        else: GC.stop_all(S.bar_beat(b) - 0.5)
    elif n == "最後のサビ":                                      # 後半8小節で1音上へ（イ長調）
        k = 2 if i >= 8 else 0
        arp(GC, b, P_CH[i % 2], base=74); arp(GA, b, "p-5-q-4-p-5-q-4-" if i >= 8 else "p---5---q---4---", base=72)
        lead(b, MS[i % 8], k=k, base=72); walk(b, end=(i == 7))
    elif n == "遠ざかる":                                        # フックをくり返しながら消えていく（弾く強さを少しずつ弱く。音量を後から絞るフェードは、仕上げで急に下がって聞こえたのでやめた）
        f = 1 - i / L
        if last:
            v, bs = GC.voicing(ch_at(b)[0]); GC.change(v, S.bar_beat(b))
            for k, s_ in enumerate(sorted(v)): GC.pluck(s_, S.bar_beat(b) + 0.05 * k, v[s_], 44 - 2 * k, 4.0)
            BASS.bar(b, f"{nm(bpick(9, prev_bass[0]))}:4"); continue
        arp(GC, b, P_PIV[i % 2] if i < 12 else "p---3---5---4---", base=40 + 30 * f)
        if i < 12: lead(b, MH[i % 8], k=2, base=int(48 + 22 * f))
        walk(b, end=(i % 4 == 3) or i >= 12)
for g in (GC, GA): g.stop_all(S.bar_beat(S.nb))
S.fade_out = 0
S.desc = ("仮: インスト。ギターのアルペジオ（クリーン・サビだけアコギ）と、旋律のクリーンギター、指弾きのベースだけ（84・ト長調 → 最後のサビの後半でイ長調）。"
          "旋律を先に書き、和音とベースの線をあとから合わせた。夜明け前の駅で電車が近づいて止まり、走り出し、トンネルを抜けて明るい所へ出て、遠ざかって消える。形はくじ（種 5150）の骨組み")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, scene_gain
post(_sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="laidback", human=0.25)
scene_gain(_sys.argv[1], S, {"サビ": 1.12, "サビ2": 1.05, "最後のサビ": 1.18})   # サビ2 は 1.12 だと、入る所で仕上げが -1.6dB 下げた       # サビが A より +0.8dB しか大きくなかった（目安 +1.5dB）
js = load(_sys.argv[1])
for p_ in js["parts"]:                                   # ベースは音と音をつなぐ（切れ目でプチッとならないように）
    if p_["instrument"] == "bass":
        p_["notes"] = " ".join(t if t.startswith("R") or "_" in t else (t.replace("%", "_%", 1) if "%" in t else t + "_") for t in p_["notes"].split())
# 2026-12-09 ミックスダウン（リードなし v2）: guitar -22.6・bass -19.7 → ベースが和音の楽器より +2.9dB（ドラムのない曲の目安 -6〜-3）。
#   リードを外したので、主役はアルペジオ → アルペジオを +3dB・アコギ +1dB・ベース -4.5dB（ベースの線は残し、アルペジオの下に）
if NO_LEAD:
    for p_ in js["parts"]:
        r_ = p_["role"]
        d_ = 3.0 if r_.startswith("Rギター（クリーン・アルペジオ") else 1.0 if r_.startswith("Lギター（アコギ") else -4.5 if p_["instrument"] == "bass" else 0
        if d_: p_["gainDb"] = round(p_.get("gainDb", 0) + d_, 2)
MIXDB = {k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)}
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "popLeadClear"]
save(_sys.argv[1], js)
