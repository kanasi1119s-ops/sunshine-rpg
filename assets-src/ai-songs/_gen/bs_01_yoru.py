# BS-01「光の川をさかのぼる（仮）」— 2026-12-07 人間（楽譜の写真の zip を見せて）「これで曲作ってください」→「まあ、１回作って見てください」
# 楽譜は既存の曲なので、旋律・和音・歌詞・展開は写さない（CLAUDE.md 1-1）。まねしたのは「編成」と「編曲の作り方」だけ:
#   鍵盤4つ（ピアノ・フィルターつきの自動アルペジオ・パッド・シンセのキメ）＋左右の歪みギター＋クリーンギター＋アコギ＋指弾きのベース＋ドラム、176・イ短調。
# 物語: 終電のあとのタクシー。高速の窓の外を光が川のように流れる。言えなかったことを頭の中でくり返す（同じ音の連打）→
#   別の和音のサビでは、旋律が1つの音に居すわって、まわりの景色（和音）だけが動く → 最後に1回だけ、まだ一度も出てこなかった旋律が「答え」として出る。
# この曲でしか出てこない音: 「別の和音のサビ」で旋律が E にとどまり、和音が Fmaj7 → E7 → Am9 → C7 → … と流れる所。いちばん高い音 A6 はそのサビの最後に1回だけ。
from cc3_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = False

S = Song("301", "bs-01-yoru", "光の川をさかのぼる（仮）", "Upstream on a river of lights", 176, 4, "A", "minor", "バンド × シンセ（鍵盤4つ・ギター4本・インスト）")
S.kit = "crocell-punch"; S.flags = "--bass finger " + S.flags
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32

HOOK = ["Am9", "Fmaj7#11", "Cmaj7", "G6|E7sus4"]
VA = ["Am9", "Em7", "Fmaj9", "Dm7|E7sus4"]
PRE = ["Fmaj7", "G6", "Em7", "Am7", "Dm9", "G", "Cmaj7", "E7"]
CHO = ["Dm9", "G13", "Cmaj7", "Fmaj7#11", "Bm7b5", "E7", "Am9", "Am9|G"]
FAKE = ["Fmaj7", "G6", "Em7", "Am7", "Dm9", "E7"]
ALT = ["Fmaj7", "E7sus4|E7", "Am9", "C7|C", "Fmaj7", "G6", "Em7", "A7sus4|A7"]
TALK = ["Am9", "Em7", "Fmaj9", "Fmaj9"]
END = ["Fmaj7", "G6", "Em7", "Am9", "Am9", "Am9"]
CH = {"フック": HOOK * 2, "ソロ": HOOK * 2, "静か": VA * 2, "A1": VA * 4, "B1": PRE, "サビ1": CHO * 2, "にせの立ち上げ": FAKE,
      "半分のサビ": CHO * 2, "ピアノのソロ": HOOK * 2, "A2": VA * 4, "B2": PRE, "別の和音のサビ": ALT * 2, "サビ3": CHO * 2,
      "語り": TALK * 2, "ドロップ": HOOK * 3, "終わり": END}
KIND = {"フック": "hook", "ソロ": "solo", "静か": "quiet", "A1": "verse", "B1": "pre", "サビ1": "chorus", "にせの立ち上げ": "fake",
        "半分のサビ": "half", "ピアノのソロ": "psolo", "A2": "verse", "B2": "pre", "別の和音のサビ": "alt", "サビ3": "chorus",
        "語り": "talk", "ドロップ": "drop", "終わり": "outro"}
SC = list(CH)
ENG = {"hook": "intro", "quiet": "break", "fake": "build", "half": "interlude", "psolo": "solo", "alt": "chorus", "talk": "break"}
for n in SC: S.scene(n, len(CH[n]), ENG.get(KIND[n], KIND[n]), CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
c0 = lambda b: S.chords[b].split("|")[0]
c1 = lambda b: S.chords[b].split("|")[-1]

# ================= 旋律（すべてこの曲のために書いたもの） =================
# 芯: 1拍めを休んで、2拍めの裏から16分の4音で駆け上がり、のばす
M_H = ["R:1.5 E5:0.25 A5:0.25 B5:0.25 C6:0.25 E6:1.5",
       "D6:0.5 C6:0.5 B5:0.5 A5:0.25 B5:0.75 E5:1.5",
       "R:1.5 E5:0.25 G5:0.25 B5:0.25 C6:0.25 D6:1 B5:0.5",
       "C6:0.5 B5:0.5 G5:1 R:0.5 A5:0.25 B5:0.25 E6:1",
       "R:1.5 E5:0.25 A5:0.25 B5:0.25 C6:0.25 G6:1.5",
       "F6:0.5 E6:0.5 D6:0.5 C6:0.25 B5:0.75 A5:1.5",
       "R:1.5 G5:0.25 C6:0.25 D6:0.25 E6:0.25 B5:1 G5:0.5",
       "A5:0.5 G5:0.5 E5:0.5 D5:0.5 E5:2"]
# A: 低めで語る。休みを多く
P1 = ["R:1 A4:0.5 C5:0.5 E5:0.5 D5:0.5 C5:1", "B4:1.5 G4:0.5 R:0.5 B4:0.25 D5:0.25 E5:1",
      "R:0.5 F5:0.5 E5:0.5 C5:0.5 G5:1 E5:1", "D5:1 F5:0.5 A5:0.5 B4:1.5 R:0.5"]
P2 = ["R:1 A4:0.5 C5:0.5 E5:0.5 G5:0.5 B5:1", "G5:0.5 E5:0.5 D5:0.5 B4:0.5 R:1 E5:0.5 G5:0.5",
      "A5:1.5 G5:0.5 F5:0.5 E5:0.5 C5:1", "D5:2 R:0.5 E5:0.25 A5:0.25 B5:1"]
P3 = ["R:1 C5:0.5 E5:0.5 A5:0.5 G5:0.5 E5:1", "B4:1.5 G4:0.5 R:0.5 B4:0.25 D5:0.25 E5:1",
      "R:0.5 C6:0.5 B5:0.5 A5:0.5 G5:1 F5:1", "E5:1 D5:0.5 E5:0.5 B4:2"]
P4 = ["R:1 A4:0.5 C5:0.5 E5:0.5 G5:0.5 B5:1", "G5:0.5 A5:0.5 B5:0.5 D6:0.5 R:1 B5:1",
      "C6:1.5 A5:0.5 F5:1 E5:1", "D5:1 R:1 E5:0.25 G5:0.25 A5:0.25 B5:0.25 R:1"]
M_B = ["C5:1 F5:1 A5:1.5 G5:0.5", "E5:2 R:0.5 D5:0.5 E5:0.5 G5:0.5", "B5:1 G5:1 E5:1.5 D5:0.5", "C5:2 R:1 C5:0.5 E5:0.5",
       "F5:1 A5:1 C6:1.5 E6:0.5", "D6:2 B5:1 G5:1", "E5:0.5 G5:0.5 B5:0.5 C6:0.5 E6:1 D6:1", "B5:1.5 G#5:0.5 E5:1 R:1"]
# サビ: 言えなかったことを同じ音でくり返して、跳ぶ（4小節ごとに1段ずつ下がる）
M_C = ["R:0.5 A5:0.25 A5:0.25 A5:0.5 A5:0.5 E6:1.5 D6:0.5", "D6:0.5 C6:0.5 B5:1 E5:1 G5:1",
       "R:0.5 G5:0.25 G5:0.25 G5:0.5 G5:0.5 D6:1.5 C6:0.5", "C6:0.5 B5:0.5 A5:1 E5:1.5 R:0.5",
       "R:0.5 F5:0.25 F5:0.25 F5:0.5 A5:0.5 D6:1.5 C6:0.5", "B5:1 G#5:1 B5:0.5 D6:0.5 E6:1",
       "C6:1.5 B5:0.5 A5:2", "R:1 E5:0.25 A5:0.25 B5:0.25 C6:0.25 D6:1 B5:1"]
M_C2 = ["R:0.5 A5:0.25 A5:0.25 A5:0.5 C6:0.5 F6:1.5 E6:0.5", M_C[1],
        "R:0.5 G5:0.25 G5:0.25 G5:0.5 B5:0.5 E6:1.5 D6:0.5", M_C[3], M_C[4],
        "B5:0.5 C6:0.5 D6:0.5 E6:0.5 G#5:2", "A5:2 C6:0.5 B5:0.5 A5:1", "E5:2 R:2"]
M_C3 = M_C2[:6] + ["A5:2 C6:0.5 B5:0.5 A5:1", "A5:4!"]
# 別の和音のサビ: 旋律は E に居すわる（前半は E5、後半はオクターブ上の E6）。和音だけが動く。最後に1回だけ A6
PED = ["R:0.5 E5:0.5 E5:0.25 E5:0.75 E5:0.5 E5:0.5 E5:1", "E5:1.5 E5:0.5 R:0.5 E5:0.5 D5:0.25 E5:0.75",
       "R:0.5 E5:0.5 E5:0.25 E5:0.75 E5:0.5 E5:0.5 E5:1", "E5:1.5 E5:0.5 R:0.5 E5:0.5 F5:0.25 E5:0.75",
       "R:0.5 E5:0.5 E5:0.25 E5:0.75 E5:0.5 E5:0.5 E5:1", "E5:1.5 E5:0.5 R:0.5 E5:0.5 D5:0.25 E5:0.75",
       "E5:3 R:0.5 B4:0.25 D5:0.25", "E5:2 R:1 E5:0.25 A5:0.25 B5:0.25 C6:0.25"]
PED2 = [x.replace("E5", "E6").replace("D5", "D6").replace("F5", "F6").replace("B4", "B5") for x in PED[:7]] + ["E6:1 R:0.5 E6:0.25 G6:0.25 A6:2!"]
# 終わり: ここで1回だけ出る旋律（芯を逆さにして、下りていく）
M_E = ["R:1.5 C6:0.25 B5:0.25 A5:0.25 G5:0.25 F5:1.5", "E5:1 G5:1 D6:2", "B5:1.5 A5:0.5 G5:1 E5:1", "A5:4", "R:4", "R:4"]
R8 = lambda n: ["R:4"] * n
MEL = {"フック": M_H, "ソロ": R8(8), "静か": R8(8), "A1": P1 + P2 + P3 + P4, "B1": M_B, "サビ1": M_C + M_C2, "にせの立ち上げ": R8(6),
       "半分のサビ": R8(16), "ピアノのソロ": R8(8), "A2": P3 + P4 + P1 + P2, "B2": M_B, "別の和音のサビ": PED + PED2, "サビ3": M_C + M_C3,
       "語り": R8(8), "ドロップ": R8(12), "終わり": M_E}

def phrase(s, kd):
    out = []; pos = 0.0
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if kd in ("chorus", "hook") and L >= 1.5: mk = mk or "!"
        elif kd == "verse" and not on: mk = mk or ","
        out.append(f"{n}:{L:g}{mk}"); pos += L
    return " ".join(out)
def octv(s, k):
    return " ".join(_re.sub(r"^([A-G][#b]?)(\d)", lambda m: f"{m[1]}{int(m[2]) + k}", x) for x in s.split())

LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
SOFT = [HP(90), LP(6500)]
LEAD = S.track("主役（トランスのリード）", "lead", patch="kfbTranceLead", volume=0.06, pan=0.0, reverb=0.25, fx=[HP(200), LP(5200), DL(0.75, 0.16, 0.26)])
# 鍵盤1: ピアノ（右手の和音・左手の低い音・速弾き）
PRS = [S.track(f"ピアノ（右手）{k + 1}", "piano", volume=0.22, pan=-0.12, reverb=0.35, sustain=1.2) for k in range(3)]
PBS = [S.track(f"ピアノ（左手）{k + 1}", "piano", volume=0.24, pan=-0.12, reverb=0.35, sustain=1.2) for k in range(2)]
PR, PB = PRS[0], PBS[0]
PF = S.track("ピアノ（速弾き）", "piano", volume=0.3, pan=-0.05, reverb=0.3, sustain=0.6)
# 鍵盤2: フィルターつきの自動アルペジオ（拍に合わせてフィルターが開け閉めする）
ARPK = S.track("鍵盤2: フィルターつきの自動アルペジオ", "lead", patch="kfbDropPluck", volume=0.03, pan=0.3, reverb=0.2,
               fx=[{"type": "syncfilter", "beats": 0.5, "depth": 0.7, "freq": 1300}, LP(5000), DL(0.75, 0.2, 0.3)])
# 鍵盤3: パッド
PAD = [S.track(f"鍵盤3: きらめくパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.018, pan=(-0.55, 0.55, 0.0)[i], reverb=0.55, fx=[HP(250), LP(5000)]) for i in range(3)]
# 鍵盤4: シンセのキメ
STAB = [S.track(f"鍵盤4: シンセのキメ{i + 1}", "lead", patch="kfbSawStab", volume=0.024, pan=(-0.4, 0.4, 0.0, 0.15)[i], reverb=0.18, fx=[HP(220), LP(5200)]) for i in range(4)]
# ギター: 左右の歪み・クリーン（コーラスなし）・アコギ
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k not in ("guitarTone", "fx")}, "amp": "loudrock", "chorus": 0, "sustain": 3.0, "release": 0.9, "fx": [HP(150)]}
GL = [S.track(f"Lギター{i + 1}弦め", "distGuitar", **GSP(0.08, -0.65)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "distGuitar", **GSP(0.076, 0.65)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 17601), G2.Strummer(GR, S, 17602)
for _st in (SL, SR): _st.gap = 0.0
CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.25, "humanPitch": 0, "sustain": 1.8, "release": 0.5, "fx": [HP(110)]}
GC = [S.track(f"クリーンギター{i + 1}弦め", "guitar", **CSP(0.075, 0.3)) for i in range(6)]
SCg = G2.Strummer(GC, S, 17603)
AG = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.4, "bright": -0.4, "reverb": 0.16, "fx": SOFT}
GA = [S.track(f"アコギ{i + 1}弦め", "guitar", **AG(0.09, -0.35)) for i in range(6)]
SA = G2.Strummer(GA, S, 17604)
BASS = S.track("5弦の指弾きのベース", "bass", **{**rock_bass_spec(0.2), "amp": "bassSplit", "ampDrive": 0.3})
RIS = S.track("FX: 上がっていく音", "pad", patch="fxRiser", volume=0.022, pan=0, reverb=0.3)
REV = S.track("FX: 逆回しのふくらみ", "guitar", patch="kfbReverseSwell", volume=0.032, pan=0, reverb=0.3, modulate=False)
CYR = S.track("FX: シンバルの逆回し", "pad", patch="cymbalFx", volume=0.045, pan=0.0)
IMP = S.track("インパクト", "impactHit", volume=0.04, pan=0.0, reverb=0.4)

def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def held(trs, b, c, s, ch=None):
    v = sorted(voice(ch or c0(b), c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def pad(b, c=64):
    if "|" in S.chords[b]:
        a, z = sorted(voice(c0(b), c, 3)), sorted(voice(c1(b), c, 3))
        for j, t in enumerate(PAD): t.bar(b, f"{N(a[j])}:2 {N(z[j])}:2")
    else: held(PAD, b, c, "?:4")
TRI = [None]
def gtr(b, pl, pr):
    if "|" in S.chords[b]: pl, pr = pl[:8] + "D" + pl[9:], pr[:8] + "D" + pr[9:]
    a, z = simple(c0(b)), simple(c1(b))
    lo, lo2 = G2.low_shape(a, with_third=True), G2.low_shape(z, with_third=True)
    TRI[0] = G2.triad(a, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))); t1 = TRI[0]
    t2 = G2.triad(z, t1, top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))) if z != a else None
    SL.bar(b, pl, lo, lo2 if z != a else None); SR.bar(b, pr, t1, t2)
def acou(b, pat):
    a, z = simple(c0(b)), simple(c1(b))
    if "|" in S.chords[b]: pat = pat[:8] + "D" + pat[9:]
    SA.bar(b, pat, G2.open_shape(a) or G2.low_shape(a, with_third=True), (G2.open_shape(z) or G2.low_shape(z, with_third=True)) if z != a else None)
def clean(b, pat):
    c = simple(c0(b)); SCg.arp(b, pat, G2.open_shape(c) or G2.low_shape(c, with_third=True))
# ピアノ: 右手は和音（裏で入る）、左手はオクターブの低い音
def hands(b, rh, lh):
    """rh/lh: [(音のリスト or None, 拍)]。1パート1音なので、和音は声部ごとのパートに分けて書く"""
    for k, t in enumerate(PRS): t.bar(b, " ".join(f"{N(sorted(v)[k % len(v)])}:{L:g}" if v else f"R:{L:g}" for v, L in rh))
    for k, t in enumerate(PBS): t.bar(b, " ".join(f"{N(v[k % len(v)])}:{L:g}" if v else f"R:{L:g}" for v, L in lh))
def piano(b, kind, c=67):
    a, z = sorted(voice(c0(b), c, 4))[1:], sorted(voice(c1(b), c, 4))[1:]; ra, rz = low_root(c0(b), 33), low_root(c1(b), 33)
    A, Z = [ra, ra + 12], [rz, rz + 12]
    if kind == "whole": hands(b, [(a, 2), (z, 2)], [(A, 2), (Z, 2)])
    elif kind == "push":                                          # 右手が裏で押す
        hands(b, [(a, 1), (None, 0.5), (a, 0.5), (None, 0.5), (z, 1), (z, 0.5)], [(A, 1.5), ([ra, ra], 0.5), (None, 0.5), (Z, 1.5)])
    elif kind == "quiet":                                         # 静かな所: 左手の低い音と、右手の和音をばらして（右手1本で）
        v = sorted(voice(c0(b), 64, 4)); PR.bar(b, f"R:0.5 {N(v[1])}:0.5 {N(v[2])}:0.5 {N(v[3])}:1.5 {N(v[2])}:1"); PB.bar(b, f"{N(ra)}:4")
def run(b, up=True, hi=84):
    """ピアノの速弾き: 和音の音と調の音で16分を駆け上がる／下りる（最後は長め）"""
    cp = {x % 12 for x in voice(c0(b), 60, 4)}; sc = [0, 2, 4, 5, 7, 9, 11]
    ok = [m for m in range(hi - 34, hi + 1) if (m - 9) % 12 in sc or m % 12 in cp]
    ok = [m for m in ok if not any((m - c) % 12 == 1 for c in cp)]
    seq = ok[-14:] if up else ok[::-1][:14]
    PF.bar(b, " ".join(f"{N(m)}:0.25" for m in seq[:13]) + f" {N(seq[13])}:0.75")
def arpk(b, c=72, pat=None, oct_=0):
    v = sorted(voice(c0(b), c + oct_, 4)); w = sorted(voice(c1(b), c + oct_, 4))
    pat = pat or [0, 1, 2, 3, 2, 1, 3, 2]
    seq = [v[pat[k % len(pat)]] for k in range(8)] + [w[pat[k % len(pat)]] for k in range(8)]
    ARPK.bar(b, " ".join(f"{N(x)}:0.25" for x in seq))
def stab(b, s):
    held(STAB, b, 71, s)
# ベース: 和音が半分で変わる所は、そこで根音も変わる
def bass(b, kind):
    a, z = low_root(c0(b), 28), low_root(c1(b), 28)
    if kind == "8": BASS.bar(b, " ".join([f"{N(a)}:0.5"] * 4 + [f"{N(z)}:0.5"] * 4))
    elif kind == "walk":                                          # A: 根音 → 5度 → オクターブ → 次の和音へ近づく音
        nx = low_root(c0(min(b + 1, S.nb - 1)), 28)
        ap = nx - 1 if nx - 1 >= 28 else nx + 2
        BASS.bar(b, f"{N(a)}:1.5 {N(a)}:0.5 R:0.5 {N(a + 7)}:0.5 {N(z + 12)}:0.5 {N(ap)}:0.5" if a == z else f"{N(a)}:1.5 {N(a + 7)}:0.5 {N(z)}:1.5 {N(ap)}:0.5")
    elif kind == "drive": BASS.bar(b, f"{N(a)}:0.5 {N(a)}:0.25 {N(a)}:0.25 {N(a + 12)}:0.5 {N(a)}:0.5 {N(z)}:0.5 {N(z)}:0.25 {N(z)}:0.25 {N(z + 7)}:0.5 {N(z)}:0.5")
    elif kind == "half": BASS.bar(b, f"{N(a)}:2.5 {N(a + 7)}:0.5 {N(z)}:1" if a == z else f"{N(a)}:2 {N(z)}:2")
    elif kind == "hold": BASS.bar(b, f"{N(a)}:4")
    elif kind == "push": BASS.bar(b, f"{N(a)}:1 R:0.5 {N(a)}:0.5 R:0.5 {N(z)}:1 {N(z)}:0.5")
    elif kind == "low": BASS.bar(b, f"{N(a - 5 if a - 5 >= 23 else a)}:4")   # 5弦の低い音（B0 まで）
# ---- ドラム（場面ごとに型を変える。フィルはアクセントのある短いもの） ----
DRS = {"hook": [dict(k="X.....x.X.x.....", s="....X.......X...", h=NO, c="C.r.r.r.r.r.r.r."), dict(k="X.....x...x.X...", s="....X..o....X.o.", h=NO, c="r.r.r.r.r.r.r.r.")],
       "verse": [dict(k="X.......X.x.....", s="....X.......X...", h="x...x...x...x..."), dict(k="X.....x.....X...", s="....X..o....X...", h="x...x...x...x.O.")],
       "verse2": [dict(k="X.......X.x.....", s="....X.......X...", h=NO, c="r.u.r.u.r.u.r.u."), dict(k="X.....x.....X...", s="....X..o....X...", h=NO, c="r.u.r.u.r.u.r.u.")],
       "pre": [dict(k="X.......X.......", s="....X.......X...", h=NO, t="..4...4...4...4."), dict(k="X.......X...X...", s="....X.......X...", h=NO, t="..4...4.4.4...4.")],
       "chorus": [dict(k="X.....x.X.x.....", s="....X.......X...", h="..O...O...O...O."), dict(k="X.....x.X.....x.", s="....X.......X..o", h="..O...O...O...O.")],
       "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
       "alt": [dict(k="X.......X.......", s="....X.......X...", h=NO, c="u...u...u...u..."), dict(k="X.....x.X.......", s="....X.......X...", h=NO, c="u...u...u.u.u...")],
       "top": [dict(k="X.x.....X.x.....", s="....X.......X...", h=NO, c="c...c...c...c..."), dict(k="X.x.....X.x...x.", s="....X.......X.x.", h=NO, c="c...c...c...c...")],
       "drop": [dict(k="X.........X.....", s="........X.......", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....X...X.....", s="........X...x...", h=NO, c="r.r.r.r.r.r.r.r.")],
       "light": [dict(k="X.......X.......", s="........X.......", h="x.......x.......")]}
TR = _rnd.Random(17605)
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "SKS1K2K4", "S.S.1144"]; LIN4 = ["SK1K", "1K4K", "SS4K", "K2K4", "S.4K"]
def put_lin(bar, seq):
    st = 16 - len(seq); L = {k: list(bar[k]) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": L[k][p] = "."
        if ch == "S": L["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": L["k"][p] = "x"
        elif ch == "N": L["c"][p] = "N"; L["k"][p] = "X"
        elif ch == ".": pass
        else: L["t"][p] = ch
    for k in "kshtc": bar[k] = "".join(L[k])
def drum(b, kind, fill=None, crash_=False, i=0, stop=False):
    g = DRS[kind][i % len(DRS[kind])]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "kick": bar.update(k="X...X...X.X.XXXX", s="....X.......X.X.", h=NO)
    if stop: bar = {k: bar[k][:12] + "...." for k in "kshtc"}
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)

G8L = ("D-u-D-u-D-U-d-u-", "D-u-d-U-D-u-d-U-", "D---D-U---U-D-u-", "D-u-D-U---U-D-U-")
G8R = ("D-U-d-u-D-U-d-u-", "D---d-U-D-u-d-U-", "D-u-D-u-d-U-D-U-", "D-U---U-D-U-d-u-")
GHI = ("D---------------", "D-------D---D---")
GHALF = ("D-------------u-", "D-------D-------")
AGP = ("D-u-D-U-D-u-D-U-", "D---D-U---U-D-U-", "D-u-d-U-D-u-d-U-")
CARP = ("0-2-1-3-2-4-3-1-", "0-1-2-3-4-3-2-1-", "0---2-1-3---2-4-", "0-2-3-1-4-2-3-5-")

for b in range(S.nb):
    n, i, L, _k = S.scene_of(b); kd = KIND[n]; last = i == L - 1
    LEAD.bar(b, phrase(MEL[n][i], kd))
    if kd == "hook":                                      # 歌なしのフックを全員で。主役の旋律に、キメと歪みギターがそろう
        gtr(b, G8L[i % 4], G8R[i % 4]); bass(b, "8"); arpk(b); pad(b); piano(b, "push")
        stab(b, ("?:0.5! R:1 ?:0.25 R:0.75 ?:0.5 R:1", "?:0.5! R:1.5 ?:0.25 R:0.25 ?:0.5 R:1")[i % 2])
        drum(b, "hook", fill="lin4" if i == 3 else ("lin8" if last else None), crash_=i in (0, 4), i=i)
        if i == 0: IMP.bar(b, "C2:4")
    elif kd == "solo":                                    # 自動アルペジオのソロ: フィルターの刻みだけが前に。オクターブ上へ広がり、後半はクリーンギターが分散和音で支える
        arpk(b, 72, [0, 2, 1, 3, 2, 3, 1, 2] if i % 2 else None, 12 if i >= 4 else 0); pad(b); bass(b, "half" if i < 4 else "8")
        drum(b, "half" if i < 4 else "verse", fill="lin8" if last else None, crash_=i == 4, i=i)
        if i >= 4: clean(b, CARP[i % 4])
        if i == 6: RIS.bar(b, "D4:8")
    elif kd == "quiet":                                   # 静か: ピアノとパッドだけ。後半からクリーンギターの分散和音がそっと
        piano(b, "quiet"); pad(b, 60)
        if i >= 4: clean(b, CARP[(i + 1) % 4])
        if last: REV.bar(b, "R:2 C4:2")
    elif kd == "verse":                                   # A: クリーンギターの分散和音・ベースの線・軽いドラム（A2 はアコギとライド）。9小節めから自動アルペジオが小さく
        clean(b, CARP[i % 4]); bass(b, "walk"); drum(b, "verse2" if n == "A2" else "verse", fill="lin4" if i % 8 == 7 else None, crash_=i == 0, i=i)
        if n == "A2": acou(b, AGP[i % 3])
        if i >= 8: arpk(b, 76, [0, 2, 3, 2])
        if i % 4 == 0 and i >= 8: pad(b, 60)
        if n == "A1" and i >= 12: piano(b, "whole", 72)
    elif kd == "pre":                                     # B: フロアタムの刻みで押し上げる。歪みギターとピアノの裏打ち、キメが後半から
        gtr(b, G8L[i % 4], G8R[i % 4]); bass(b, "push" if i < 4 else "8"); piano(b, "push"); pad(b)
        if n == "B2": acou(b, AGP[i % 3])
        if i >= 4: stab(b, "R:0.5 ?:0.25 R:0.75 ?:0.25 R:0.75 ?:0.25 R:0.75 ?:0.25 R:0.25")
        if i == L - 2: RIS.bar(b, "D4:8")
        if last:                                          # 静けさは音の種類を減らして作る: 最後の小節はギターとベースとキメだけ → 最後の1拍は全員休み
            drum(b, "pre", stop=True, i=i); CYR.bar(b, "R:1 C4:3")
            for t in (*PRS, *PBS, *PAD): t.bar(b, "R:4")
        else: drum(b, "pre", fill="lin8" if i == L - 2 else None, crash_=i == 0, i=i)
    elif kd == "chorus":                                  # サビ: 全員。サビ3はクラッシュで刻み、いちばん強く
        top = n == "サビ3"
        gtr(b, G8L[i % 4], G8R[i % 4]); bass(b, "drive" if top else "8"); arpk(b, 76); pad(b); piano(b, "push")
        acou(b, AGP[i % 3])
        if i % 2 == 1: stab(b, "R:0.5 ?:0.25 R:1.25 ?:0.25 R:0.25 ?:0.5 R:1")
        drum(b, "top" if top and i >= 8 else "chorus", fill=("lin8" if i % 8 == 7 else None), crash_=i % 8 == 0, i=i)
        if i % 8 == 0: IMP.bar(b, "C2:4")
        if i % 8 == 7 and not last: REV.bar(b, "R:2 C4:2")
    elif kd == "fake":                                    # にせの立ち上げ: サビが来るように見せて、1つずつ音が抜ける → 最後の小節は自動アルペジオだけ
        arpk(b, 72 + 2 * i);
        if i < 4: gtr(b, GHI[i % 2], GHI[i % 2]); bass(b, "8"); drum(b, "pre", i=i, crash_=i == 0)
        if i < 2: pad(b)
        if i == 4: bass(b, "hold"); drum(b, "light", i=i)
        if i == 3: RIS.bar(b, "D4:8")
    elif kd == "half":                                    # 半分の速さのサビ: 主役は休み。ピアノの右手がサビの旋律を1オクターブ下でうたい、自動アルペジオとアコギが支える
        PR.bar(b, octv((M_C + M_C2)[i], -1)); hands(b, [(None, 4)], [([low_root(c0(b), 33), low_root(c0(b), 33) + 12], 4)]) if False else (PBS[0].bar(b, f"{N(low_root(c0(b), 33))}:4"), PBS[1].bar(b, f"{N(low_root(c0(b), 33) + 12)}:4"))
        acou(b, AGP[0] if i % 2 == 0 else AGP[1]); bass(b, "half"); pad(b); drum(b, "half", fill="lin4" if i % 4 == 3 else None, crash_=i % 8 == 0, i=i)
        if i >= 8: arpk(b, 72, [0, 3, 1, 2]); gtr(b, GHALF[i % 2], GHALF[i % 2])
        if last: RIS.bar(b, "D4:4")
    elif kd == "psolo":                                   # ピアノのソロ: 速弾きが上がって下りる。歪みギターとベースは頭だけ（間を作る）
        run(b, up=i % 2 == 0, hi=84 + (5 if i >= 4 else 0)); (PBS[0].bar(b, f"{N(low_root(c0(b), 33))}:2 R:2"), PBS[1].bar(b, f"{N(low_root(c0(b), 33) + 12)}:2 R:2"))
        gtr(b, GHI[i % 2], GHI[i % 2]); bass(b, "half"); drum(b, "drop", fill="lin8" if last else None, crash_=i == 0, i=i); pad(b)
    elif kd == "alt":                                     # 別の和音のサビ: 旋律は E に居すわって、和音が流れていく。後半は全員で
        bass(b, "8" if i >= 8 else "push"); piano(b, "whole", 72); pad(b); acou(b, AGP[i % 3])
        if i >= 8: gtr(b, G8L[i % 4], G8R[i % 4]); arpk(b, 76)
        else: clean(b, CARP[i % 4])
        drum(b, "alt" if i < 8 else "chorus", fill="lin8" if i in (7, 15) else None, crash_=i in (0, 8), i=i)
        if i == 7: RIS.bar(b, "R:2 D4:2")
        if i == 8: IMP.bar(b, "C2:4")
    elif kd == "talk":                                    # 語り: 嵐のあとのように、クリーンギターとベースとパッドだけ（ドラムはなし）。最後に 5弦の低い音
        clean(b, CARP[(i + 2) % 4]); pad(b, 60); bass(b, "hold" if i < 7 else "low")
        if i >= 4: piano(b, "quiet")
        if i == 6: RIS.bar(b, "D4:8")
        if last: CYR.bar(b, "R:1 C4:3")
    elif kd == "drop":                                    # ドロップ: 自動アルペジオがフックの旋律を弾き、キメと歪みギターが頭をそろえる
        ARPK.bar(b, M_H[i % 8]); stab(b, ("?:0.5! R:1 ?:0.25 R:0.75 ?:0.5 R:1", "?:0.5! R:1.5 ?:0.25 R:0.25 ?:0.5 R:1")[i % 2])
        gtr(b, GHI[i % 2], GHI[i % 2]); bass(b, "drive"); pad(b)
        drum(b, "drop" if i < 8 else "hook", fill="lin8" if i in (7, 11) else None, crash_=i in (0, 8), i=i)
        if i == 0: IMP.bar(b, "C2:4")
    elif kd == "outro":                                   # 終わり: ここで1回だけの旋律。ピアノとパッドとクリーンギターが残り、のばして終わる
        piano(b, "whole" if i < 4 else "quiet"); pad(b, 60)
        if i < 4: clean(b, CARP[i % 4]); bass(b, "hold")
        if i < 2: drum(b, "light", i=i)
for _st in (SL, SR, SCg, SA): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 6.0
S.desc = ("仮: 楽譜の写真の編成（鍵盤4つ・ギター4本・5弦ベース・ドラム、176・イ短調）だけをまねた、旋律・和音・展開はオリジナルのインスト。"
          "終電のあと、高速の窓の外を光が川のように流れる。サビは同じ音のくり返しから跳ぶ。別の和音のサビは旋律が E に居すわり和音だけが動く。最後に1回だけの旋律。")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
for st in (SL, SR, SCg, SA): st.velocity(js)
save(path, js)
final_gain(path, {"フック": 1.0, "ソロ": 1.4, "静か": 3.0, "A1": 1.6, "B1": 1.2, "サビ1": 1.2, "にせの立ち上げ": 1.6, "半分のサビ": 1.6, "ピアノのソロ": 1.6,
                  "A2": 1.5, "B2": 1.2, "別の和音のサビ": 1.3, "サビ3": 1.3, "語り": 2.4, "ドロップ": 1.5, "終わり": 2.5})
scene_gain(path, S, {"A1": 0.9, "A2": 0.95, "サビ1": 1.1, "別の和音のサビ": 1.15, "サビ3": 1.2, "終わり": 0.9}, only=lambda p: "主役" in p["role"])
js = load(path); js["human"] = 0.3; js["guitarWobble"] = False; js["swing16"] = 0.0; js["grooveFeel"] = "tight"
# ミックスダウン（dB）: 1回めは測ってから決める（下は 1025 ロック版で測った値を出発点に）
MIXDB = {"Lギター": -10, "Rギター": -10, "主役（": 7, "自動アルペジオ": -1, "パッド": -2, "キメ": -2, "指弾き": 1, "ハイハット": -6, "シンバル": -6, "クリーンギター": 4, "アコギ": 0}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
