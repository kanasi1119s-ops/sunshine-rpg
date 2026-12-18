# U17-11「強がりバリア」（仮）Bravado Barrier — NIKKE のインヘルト（ノア）の曲（名前・ゲームの言葉は歌詞に入れない）。
# 2026-12-18 人間「ノアGO」→（歌詞と表）→「GO」
# 物語: 「いらない」と言われ、へやのすみでひざをかかえていた子。「へへ」と笑うおまじないで強がりを覚え、それを本物にしていく。
#   最後は門の前にひとりで立ち、くだけても止めてみせる。終わりは、静けさのあとのモニターの「ピッ」と、声だけの「へへ」（目をさます見込みを残す）。
# 眠れない辞書の形とバンド（左右のクリーンギター・指弾きのベース・ピアノ・素直な生ドラム）＋ Kawaii（ピアノのフック・きらきらした和音・パッド）。
# 172・ト長調 → ラスサビで半音上の変イ長調。174小節（約4分3秒）。歌は半分の速さに感じる置き方（人間が歌える速さ）。サビはドラムもハーフで、どっしり構える。
# 8分音符だけにしない: サビは付点と4分・2分の長い音。B の「へへ」は16分で跳ねる。A は休符の多い4分。Cメロは倍の速さのドラムの上で8分。
# この曲だけの音（自作 kfbShieldFx）: 盾に当たる「ガンッ」（Cメロ）・盾のひび（ラスサビの終わり）・モニターの「ピッ」（終わり）
# 始まり: ドラムだけ2小節 → 全員。終わり: 全員がいきなり止まる → 「ピッ」3回 → 声だけの「へへ」。
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, copy as _copy
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 172

S = Song("99", "u17-11-noah-barrier", "強がりバリア（仮）", "Bravado Barrier", BPM, 4, "G", "major", "眠れない辞書の形 × Kawaii（172・ト長調→変イ長調）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("G", "major"); KE = Key("Ab", "major")
INTRO = ["Gmaj9", "D/F#", "Em9", "Cmaj7", "Am9", "Bm7", "Cmaj7", "D7sus4"]
AA = ["Gmaj9", "Gmaj9", "Em9", "Em9", "Cmaj7", "Cmaj7", "Am9", "D7sus4"]                   # A は和音をゆっくり（2小節ずつ）
BB = ["Cmaj7", "D/C", "Bm7", "Em9", "Am9", "Bm7", "Cmaj7", "D7"]
CHO = ["Cmaj7", "Cmaj7", "D6", "D6", "Bm7", "E7", "Em9", "Em9", "Cmaj7", "Cmaj7", "D6", "D6", "Bbmaj7", "Bbmaj7", "D7sus4", "D7"]   # サビはハーフ: 和音は2小節ずつ。13〜14小節めは調の外の Bb（胸をはる）
CHE = ["Dbmaj7", "Dbmaj7", "Eb6", "Eb6", "Cm7", "F7", "Fm9", "Fm9", "Dbmaj7", "Dbmaj7", "Eb6", "Eb6", "Bmaj7", "Bmaj7", "Eb7sus4", "Abmaj9"]
CC = ["Em9", "Cmaj7", "Am9", "B7", "Em9", "Cmaj7", "Am9", "D7sus4"]
CH = [("始まり", "intro", ["Gmaj9", "D7sus4"]), ("前奏", "intro", INTRO + INTRO), ("A1", "verse", AA + AA), ("B1", "pre", BB),
      ("サビ1", "chorus", CHO), ("間奏", "drop", INTRO + INTRO), ("A2", "verse", AA + AA), ("B2", "pre", BB),
      ("サビ2", "chorus", CHO), ("間奏2", "drop", INTRO + ["Em9", "Cmaj7", "Am9", "B7"]), ("Cメロ", "pre", CC), ("落ち", "bridge", AA + AA),
      ("登る", "build", ["Am9", "Bm7", "Cmaj7", "Eb7"]), ("ラスサビ", "chorus", CHE), ("終わり", "outro", ["Abmaj9", "Abmaj9", "Abmaj9", "Abmaj9"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 174, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝G4。テトの音域 A3〜F#5 → 2,〜7） =================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); SGE = Singer(S, KE, V, LY, oct=4); R_ = ("R", "", "")
class _Flow:
    def __init__(self, LY): self.LY = LY
    def flow(self, bars, ml, text, tag=""):
        ks = [k for p_ in text.split("/") for k in morae(p_)]; out = []; cur = []; k = 0; end = None
        for b, line in zip(bars, ml):
            t = b * S.beats
            for x in line.split():
                L_ = float(x.split(":")[1])
                if not x.startswith("R"):
                    if end is not None and t - end >= 0.45 and cur: out.append("".join(cur)); cur = []
                    cur.append(ks[k] if k < len(ks) else "あ"); k += 1; end = t + L_
                t += L_
        if cur: out.append("".join(cur))
        assert k == len(ks), (tag, k, len(ks))
        self.LY.flow(bars, ml, "/".join(out), tag)
SG.LY = _Flow(LY); SGE.LY = SG.LY
# 歌は言葉のまとまりごとに置く（2026-12-18 の決まり）。spec＝まとまりごとに「入る位置（16分で 0〜15）＋細かさ（s・e・d・q）」。最後の音は hold までのばす
def row(text, deg, spec, hold=14):
    chunks = text.split(); specs = spec.split(); assert len(chunks) == len(specs), (text, spec)
    d = deg.split(); kana = "".join(chunks); assert len(d) == len(morae(kana)), (text, len(morae(kana)), len(d))
    groups = []
    for ch, sp in zip(chunks, specs):
        p = int(sp[:-1]); u = {"s": 1, "e": 2, "d": 3, "q": 4}[sp[-1]]
        groups.append(([p + k * u for k in range(len(morae(ch)))], u))
    flat = [x for g, _ in groups for x in g]
    assert all(a < b for a, b in zip(flat, flat[1:])) and flat[-1] < 16, (text, spec, flat)
    pat = ["."] * 16
    for gi, (g, u) in enumerate(groups):
        for k, x in enumerate(g):
            if k < len(g) - 1: end = g[k + 1]
            elif gi < len(groups) - 1:
                nx = groups[gi + 1][0][0]; end = nx if nx - x <= 2 * u else x + u
            else: end = max(hold, x + 1)
            pat[x] = "x"
            for q in range(x + 1, min(end, 16)): pat[q] = "-"
    return ("".join(pat), deg, kana)

# A: 休符の多い4分と8分。1行を4小節に（2小節歌って、2小節は息とピアノの答え）
SG.sing("A1", [row("いらないと", "5, 1 1 2 3", "4e", 15), row("いわれた ひ", "2 1 7, 1 1", "0e 10q", 15), R_, R_,
               row("へやの すみで", "5, 1 2 3 2 1", "4e 10s"), row("ひざを かかえてた", "1 2 3 4 3 2 1 2", "0e 8s"), R_, R_,
               row("ふるえる こえを", "3 3 4 5 4 3 2", "4e 12s", 15), row("かくすため", "2 1 7, 1 2", "0e", 15), R_, R_,
               row("ちいさく いきを", "5, 1 1 2 3 2 1", "4e 12s", 15), row("ころしてた", "2 1 7, 7, 1", "0e", 15), R_, R_])
SG.sing("A2", [row("めがね ごしの", "3 3 4 5 4 3", "4e 10s"), row("ひばなを ほめて", "5 6 5 3 2 3 2", "0e 8e", 15), R_, R_,
               row("ともだちが ひとり", "1 2 3 4 5 4 3 2", "4s 10e", 15), row("ふえた ひ", "3 2 1 1", "0e 8q", 15), R_, R_,
               row("はじめて じぶんの", "3 3 4 5 5 4 3 2", "4s 9e", 15), row("なまえが", "2 3 4 3", "0q", 15), R_, R_,
               row("すきに なれた", "5 6 5 3 4 5", "4e 10e", 15), row("きがしたの", "5 4 3 2 3", "0e", 15), R_, R_])
# B: 「へへ」は16分で跳ねる
SG.sing("B1", [row("わらいかたなら", "3 4 5 5 4 3 4", "0e"), row("おしえてあげると", "5 6 5 4 3 4 5 3", "0e", 15),
               row("あのひとが くれた", "3 4 5 6 6 5 4 5", "0s 6e", 13), row("おまじない", "6 5 4 3 2", "0e", 15),
               row("へへと わらえば", "5 5 3 6 5 4 3", "0s 4e", 13), row("こわくない", "6 5 4 5 5", "0e", 15), R_, R_])
SG.sing("B2", [row("へたくそな", "5 5 5 5 6", "0e"), row("つよさで いい", "6 5 4 5 5 5", "0e 10q", 15),
               row("へへと わらう", "5 5 3 6 5 4", "0s 4e", 13), row("たびに", "6 5 6", "0q", 15),
               row("ほんものに", "7 6 5 4 5", "0e"), row("なる", "6 7", "0q", 15), R_, R_])
# サビ: 付点と長い音で胸をはる（ハーフ）。1行を4小節に
L1 = [row("まかせなさい", "3 5 6 6 5 3", "0d", 15), row("わたしが", "2 3 5 5", "0e", 15), row("さいきょうの", "6 6 5 3 5", "0e", 15), row("たて", "6 5", "0q", 15)]
SG.sing("サビ1", L1 + [row("どんな あめも", "3 3 4 5 6 5", "0e 8e", 15), row("ここで", "6 7 6", "0q", 15), row("とめてあげる", "6 5 3 2 3 5", "0e", 15), R_,
                       row("うしろに いる", "3 3 5 6 5 3", "0e 10e", 15), row("きみわ", "5 6 5", "0q", 15), row("みなくて いい", "6 5 3 2 3 3", "0e 10q", 15), R_,
                       row("ふるえる ひざわ", "3 3 4 5 6 5 5", "0e 8e", 15), row("ないしょに", "6 7 6 5", "0q", 15), row("してて", "5 3 2", "0q", 15), R_])
SG.sing("サビ2", L1 + [row("どんな よるも", "3 3 4 5 6 5", "0e 8e", 15), row("ここで", "6 7 6", "0q", 15), row("とめてあげる", "6 5 3 2 3 5", "0e", 15), R_,
                       row("みんなの かえる", "3 3 5 6 5 3 2", "0s 6e", 14), row("ばしょ だけわ", "3 5 6 5 3", "0q 8e", 15), row("だれにも", "6 5 6 7", "0e", 15), row("さわらせない", "6 5 3 2 3 1", "0e", 15),
                       R_, R_, R_, R_])
# Cメロ: 倍の速さのドラムの上で8分。「こわいよ」は4分で小さく
SG.sing("Cメロ", [row("あかい ひかりが", "5 5 6 7 6 5 6", "0e 6e", 15), row("そらを うめても", "6 7 6 5 3 5 6", "0e 6e", 15),
                  row("ひとりきりで", "3 3 4 5 5 6", "0e", 15), row("たつ もんの まえ", "6 5 4 5 6 5 4", "0e 4e 10e", 15),
                  row("こわいよ", "3 3 2 1", "0q", 15), row("ほんとわ こわいよ", "2 3 4 5 5 4 3 2", "0e 8e", 15),
                  row("それでも ここわ", "5 5 6 7 6 6 6", "0e 8e", 14), row("どかないよ", "7 6 5 6 6", "0e", 15)])
SG.sing("落ち", [row("ねえ", "5 6", "4q", 14), row("もしも また", "3 3 2 1 2", "0e 8q", 15), row("めが さめて", "3 4 5 3 2", "0e 6e", 14), R_,
                 row("みんなが いない", "3 3 4 5 5 4 3", "0e 8e", 15), row("せかいでも", "4 3 2 1 2", "0e", 15), R_, R_,
                 row("へへと", "5 5 3", "4s", 14), row("わらえる かな", "3 4 5 6 5 3", "0e 10q", 15), R_, R_,
                 row("わらえる ように", "3 3 4 5 6 5 4", "0e 8e", 14), row("なれたかな", "5 4 3 2 1", "0e", 15), R_, R_])
SGE.sing("ラスサビ", L1 + [row("くだけても", "3 3 4 5 6", "0e"), row("ここで", "5 6 5", "0q", 15), row("とめてみせる", "6 5 3 2 3 5", "0e", 15), R_,
                           row("うしろに いる", "3 3 5 6 5 3", "0e 10e", 15), row("きみが", "5 6 5", "0q", 15), row("わらうなら", "6 5 3 2 3", "0e", 15), R_,
                           row("ふるえる ひざも", "3 3 4 5 6 5 5", "0e 8e", 15), row("ほこりに", "6 5 6 5", "0q", 15), row("なる", "2 1", "0q", 15), R_])
SGE.sing("終わり", [R_, R_, row("へへ", "5 3", "4e", 9), R_])
assert not SG.BAD and not SGE.BAD, (SG.BAD, SGE.BAD)

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -8, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
VOX = [NEW(f"声のパッド{i + 1}", "kfbKawaiiVoxPad", -6, (-0.25, 0.25)[i], PL(0.34, 3.4, 220, 0.7), humanTiming=0.0) for i in range(2)]
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.3)
HOOK = S.track("ピアノ（胸をはるフック）", "piano", volume=0.25, pan=0.1, reverb=0.0, fx=[{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.6}, {"type": "plate", "mix": 0.22, "size": 2.8, "tone": -0.1, "predelay": 25, "lowcut": 300}], humanTiming=0.3)   # 2026-12-18 人間「ボーカルチョップ、キーボードに変えようか。」→「エレピじゃなくてピアノのがいいかな。」
PLK = [NEW(f"はじく和音{i + 1}", "kfbLivePluck", -5, (-0.3, 0.3, 0.0)[i], PL(0.26, 2.6, 200, 0.5), humanTiming=0.3) for i in range(3)]
CHD = [NEW(f"きらきらした和音{i + 1}", "kfbKawaiiChord", -8, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", -7, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.15, humanTiming=0.0) for i in range(4)]
VOXL = NEW("声のようなリード（間奏2の旋律）", "kfbLiveVox", -3, -0.12, PL(0.3, 3.0, 220, 0.4), humanTiming=0.3)
RAV = NEW("効果音（盾・ひび・ピッ）", "kfbShieldFx", -2, 0.0, [{"type": "plate", "mix": 0.18, "size": 2.4, "tone": 0.0, "predelay": 10, "lowcut": 250}], humanTiming=0.0, keepBreak=True)
BASS = NT.bass(S)
KL, KR = NT.piano(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 1811), G2.Strummer(GR, S, 1812)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき）", 0.035, -0.15, 0.3)])
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
CLANG, CRACK, PING = "C4", "D4", "E4"

_J = [0]
def vg(pat, pitch_of):
    assert len(pat) == 16, pat; out = []; i = 0
    while i < 16:
        c = pat[i]; L = 1
        if c in VEL:
            while i + L < 16 and pat[i + L] == "-": L += 1
            _J[0] += 1; out.append(f"{N(pitch_of(i))}:{L * 0.25:g}%{max(30, min(120, VEL[c] + (_J[0] * 7 % 9 - 4) * 2))}"); i += L
        else:
            while i + L < 16 and pat[i + L] not in VEL: L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)
def chord(tracks, b, pat, center):
    n = len(tracks); va = sorted(voice(S.chords[b], center, n))
    for j, t in enumerate(tracks): t.bar(b, vg(pat, lambda i, j=j: va[j]))
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def sub(b, pat, lo=31): SUB.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def bl(b, pat, lo=31):
    ch = S.chords[b]; r = low(b, lo); nx = low(min(b + 1, S.nb - 1), lo); fifth = r + 12 if "/" in ch else r + (6 if "b5" in ch else 7)
    pit = {"x": r, "o": r + 12, "f": fifth, "a": fifth if nx == r else nx - 1}
    BASS.bar(b, grid("".join("X" if c in "XOFA" else "x" if c in "xofa" else c for c in pat), lambda i: pit[pat[i].lower()]))
def mv(line, key=KA, oct=4, vel=72):
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = key.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 0.01, line
    return " ".join(t if t.startswith("R") else f"{t}%{min(120, vel + 30) if m == '!' else max(30, vel - 26) if m == '?' else vel}" for t, m in zip(out, marks))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
def clean(b, pat, fe=8): SL.bar(b, pat, sh_open(b), feel=fe)
ARP = ("0-2-1-3-2-4-3-1-", "0---3-2-4---1-3-", "1-3-0-2-4---3-1-", "0-3-2---4-3-1---")
def arp(b, k, st=None): (st or SR).arp(b, ARP[k % 4], sh_open(b))
def pn(tr, b, items):
    out = []; pos = 0
    for i, L, nm, v in items:
        assert i >= pos and i + L <= 16, items
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        out.append(f"{nm}:{L * 0.25:g}%{v}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    tr.bar(b, " ".join(out))
def piano(b, rs=((0, 8), (8, 8)), v=56, center=66):
    """辞書のピアノ: 右手の和音を置いてのばす（rs＝(入る位置, 長さ)）。左手はベースより上"""
    va = sorted(voice(S.chords[b], center, 3))
    for j in range(3): pn(KR[j], b, [(i_, L_, N(va[j]), max(30, v - 4 * k + (6 if k == 0 and i_ == 0 else 0))) for k, (i_, L_) in enumerate(rs)])
    pn(KL, b, [(0, 16, N(low(b, 43)), v + 6)])
def fx(b, at, key, L, vel): RAV.ev.append((b * 4 + at, L, f"{key}:{L:g}%{vel}"))
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# フック（ピアノ）: 同じ音を2つ跳ねてから上へ。2小節めは下で答え、4小節めは長くのばす。1＝G4
HK = ["5:0.25! 5:0.25 R:0.25 3:0.25 5:0.5 6:0.25 R:0.25 1':0.5! 7:0.25 6:0.25 5:0.5 R:0.5", "3:0.25! 3:0.25 R:0.25 2:0.25 3:0.5 5:0.25 R:0.25 6:0.75! 5:0.25 3:0.5 R:0.5",
      "5:0.25! 5:0.25 R:0.25 3:0.25 5:0.5 6:0.25 R:0.25 1':0.5! 2':0.25 1':0.25 7:0.5 6:0.5", "5:1.5! 3:0.25 2:0.25 1:1 R:1"]
def hook(b, k, vel=72, key=None): HOOK.bar(b, mv(HK[k % 4], key or KA, 4, vel))
# 間奏2の旋律（声のようなリード）: 長い音で上って、ゆっくり下りる
IM = ["5:0.5 6:0.5 1':1.5! 6:0.5 5:1", "3:0.5 5:0.5 6:1.5! 5:0.5 3:1", "2:0.5 3:0.5 5:0.5 6:0.5 5:1! 3:1", "2:3! R:1"]
# ドラム（素直な生ドラム）: A＝すき間の多い8ビート＋ゴースト・オープン／B＝ライド／サビ＝辞書のまっすぐな8ビート／間奏＝ライドとシンコペーション／Cメロ＝半分の速さ
KA_ = ("X......x..x.....", "X.........x..x..", "X......x..X.....", "X.....x...x.x...")
SA_ = ("....X..o....X...", "....X......oX..o", "....X..o....X...", "....X...o.o.X.oX")
HA_ = ("x.o.x.o.x.o.xOo.", "x.o.x.o.x.oOx.o.", "x.o.x.o.x.o.xOo.", "x.o.x.o.x.o.x...")
KC = ("X.......X.X.....", "X.......X.....x.", "X.......X.X.....", "X...X...X..X....")
SC_ = ("....X.......X...", "....X.......X...", "....X.......X...", "....X.......X.xX")
HC = ("x.x.x.x.x.x.x.x.", "x.x.x.x.x.xOx.x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.O...")
BR = ("X-----x---o-----", "X-------f---a---", "X-----x---o-f---", "X-------x---a---")      # A のベース（のばす・まばら）
BC = ("X-x-x-x-x-x-x-x-", "X-x-o-x-x-x-f-a-", "X-x-x-f-o-x-x-x-", "X-x-o-x-f-x-x-a-")
BN = ("X-------x---x---", "X-----x-x---o---", "X-------f-------", "X---x---a---a-a-")      # B のベース（のばしてから入る）
PCH = ("X--x--o-x--x--o-", "X--x--o-x-o-x---", "X--x--o-x--x--o-", "X--x--o-..x-X-o-")



KH = ("X.......x.....x.", "X.....x...x.....", "X.......x.......", "X.....x.x...x...")       # サビ: ハーフ（スネアは3拍めだけ）で、どっしり
SH = ("........X.......", "........X.......", "........X.......", "........X.....oX")
HH = ("x.x.x.x.x.x.x.x.", "x.x.x.xOx.x.x.x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.O...")
CHA = ["R:4", "R:4", "R:2 5:0.25! 5:0.25 R:0.25 6:0.25 1':1", "R:4"]                       # サビの息つぎで、ピアノが小さく答える
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "始まり":                                                  # ドラムだけ。2小節めはタムのフィルで全員を呼ぶ
        if i == 0: D.set(b, "X.....x...x.....", "....X.......X..o", "x.x.x.x.x.x.x.xO")
        else: put_bar(D, b, dict(k="X.......X.......", s="....X...X.X.XXXX", h=NO, t="..1.2.3.4.......", c=NO))
    elif n == "前奏":                                                  # 胸をはって登場: ピアノのフック・はずむ16分・左右のギター
        hook(b, i, (84, 78, 80, 72)[i % 4] - (6 if i >= 8 else 0))
        D.set(b, ("X.....x...x.....", "X.......x.x...x.", "X.....x...x.....", "X...x.....x.x...")[i % 4], ("....X.......X...", "....X..o....X..o")[i % 2], HA_[i % 4])
        bl(b, BC[i % 4]); sub(b, "X---------------"); piano(b, ((0, 6), (6, 10)), 54)
        clean(b, ("D-D-D-DuD-D-D-Du", "D-D-D-D-D-D-DuD-")[i % 2], fe=16); arp(b, i)
        chord(CHD, b, PCH[i % 4] if i < 8 else PCH[i % 4].replace("X", "x"), 69)
        if i in (0, 8): CRASH(b); FXB.add(b, 0, "impact", 2) if i == 0 else None
        if i >= 8: chord(PADS, b, "o---------------", 62)
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X...X.o.oXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "down", 2)
    elif n in ("A1", "A2"):                                           # A1: 一気に音を減らす（ピアノだけ → 後半にキックとリム）。A2: 明るい8ビートで軽く
        if n == "A1":
            piano(b, ((0, 16),), 64 if i < 8 else 56)
            if i < 8:                                                  # 2026-12-18 直し: ピアノだけだと前奏から急に 9dB 小さくなったので、ベースの長い音・小さなキック・ハイハット・左のアルペジオを入れる
                D.set(b, "X.........x.....", NO, "x.o.x.o.x.o.x.o."); bl(b, "X---------------"); arp(b, i, SL)
            if i % 4 == 2: pn(KR[0], b, [(0, 2, N(sorted(voice(S.chords[b], 76, 3))[-1]), 58), (4, 2, N(sorted(voice(S.chords[b], 74, 3))[-2]), 50), (8, 8, N(sorted(voice(S.chords[b], 72, 3))[-1]), 52)])   # 歌の息つぎに、ピアノが小さく答える
            if i >= 8: D.set(b, ("X.........x.....", "X.......x.......")[i % 2], "....o.......o...", NO); arp(b, i, SL); bl(b, "X---------------")
            if i == 15: put_bar(D, b, dict(k="X.......X.......", s="....X.....X.oXXX", h=NO, t=NO, c=NO))
        else:
            D.set(b, KA_[i % 4], SA_[i % 4], HA_[i % 4]); bl(b, BR[i % 4]); arp(b, i, SL if i % 2 else SR); piano(b, ((0, 6), (6, 10)), 52); sub(b, "x---------------")
            chord(PLK, b, ("......o.....o...", "....o.....o.....")[i % 2], 66)
            if i % 4 == 2: hook(b, 3, 52)
            if i == 15: put_bar(D, b, dict(k="X.......X.......", s="....X.....X.oXXX", h="x.x.x.x.........", t=NO, c=NO))
    elif n in ("B1", "B2"):                                           # B: ドラムが少しずつ戻る。B2 は同じ音を刻むピアノで、じわじわ上がる
        put_bar(D, b, dict(k=("X.........x.....", "X.......x.......")[i % 2], s="....X.......X..." if i >= 2 else "........X.......", h=NO, t=NO, c="r.r.r.r.r.r.r.r." if i >= 4 else "r...r...r...r..."))
        clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2]); bl(b, BN[i % 4]); chord(PADS, b, "o---------------", 62)
        if n == "B2":
            top = sorted(voice(S.chords[b], 74, 3))[-1]; KR[0].bar(b, " ".join(f"{N(top)}:0.5%{52 + 3 * k + 2 * i}" for k in range(8))); pn(KL, b, [(0, 16, N(low(b, 43)), 60)])
        else: piano(b, ((0, 8), (8, 8)), 54)
        if i >= 6:
            put_bar(D, b, dict(k="X.......X.......", s=("....X...X.X.X.X.", "x.x.x.x.XXXXXXXX")[i - 6], h=NO, t=NO, c=NO)); chord(BEND, b, "........X-------" if i == 7 else NO.replace(".", "."), 64) if i == 7 else None
            if i == 7: FXB.add(b, 2, "riser", 2)
    elif n in ("サビ1", "サビ2", "ラスサビ"):                          # サビ: ハーフのドラムでどっしり。ギターは長い和音とかき鳴らし。息つぎでピアノが答える
        key = KE if n == "ラスサビ" else KA
        put_bar(D, b, dict(k=KH[i % 4], s=SH[i % 4], h=HH[i % 4] if n != "サビ2" else NO, t=NO, c=("c" + "." * 15 if i % 8 == 0 else NO) if n != "サビ2" else ("c.r.r.r.r.r.r.r." if i % 8 == 0 else "r.r.r.r.r.r.r.r.")))
        clean(b, ("D-------d-u-----", "D---d-u-d-u-d-u-", "D-D-D-DuD-D-D-Du", "D-------d-u-d---")[i % 4], fe=16 if i % 4 == 2 else 8); arp(b, i, SR)
        bl(b, ("X-------x-------", "X-----x-x-------", "X-------x---x---", "X-------x-x-x-x-")[i % 4]); sub(b, "X---------------")
        piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 52); chord(VOX, b, "o---------------", 64)
        chord(CHD, b, ("X-------x-------", "o-----x-o-------", "X--x--x-x--x--x-", "x-------o-----x-")[i % 4], 69)
        if n != "サビ1": chord(PADS, b, "o---------------", 64)
        if i % 4 == 0: chord(BEND, b, "X---------------", 64)
        if i % 4 == 3: HOOK.bar(b, mv(CHA[2], key, 4, 64))
        if n == "サビ2" and i >= 12: hook(b, i, 70)                                   # サビ2 の最後の4小節は、歌のかわりにフック
        if i == 15 and n != "ラスサビ": put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t="..........12.3.4", c=NO))
        if n == "ラスサビ" and i == 15:                                  # 最後の和音で、全員がいきなり止まる（盾にひびが入る）
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
            bl(b, "X---------------"); fx(b, 1.0, CRACK, 1, 84)
    elif n in ("間奏", "間奏2"):                                        # 間奏: 自慢げなピアノのフックとギターのかき鳴らし／間奏2: 声のようなリードの長い旋律 → 最後にドラムが倍の速さへ
        put_bar(D, b, dict(k=("X.....x...x.....", "X.......x.x...x.")[i % 2], s=("....X.......X...", "....X..o....X..o")[i % 2], h=("x.x.x.x.x.x.x.x.", "x.x.x.xOx.x.x.x.")[i % 2] if n == "間奏" else NO,
                           t="..........3.4..." if i % 4 == 3 else NO, c=NO if n == "間奏" else ("R.r.r.R.r.r.r.r.", "r.r.R.r.r.r.R.r.")[i % 2]))
        bl(b, BC[(i + 1) % 4]); sub(b, "X---------x-----"); piano(b, ((0, 6), (6, 10)), 52); clean(b, ("D-D-D-DuD-D-D-Du", "D---d-u---u-d---")[i % 2], fe=16 if i % 2 == 0 else 8)
        if n == "間奏": hook(b, i, 76 if i < 8 else 68); chord(CHD, b, PCH[i % 4].replace("X", "x"), 69)
        else: VOXL.bar(b, mv(IM[i % 4], KA, 4, 76 if i < 4 else 84)); chord(PADS, b, "o---------------", 60)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "riser", 2)
    elif n == "Cメロ":                                                 # ひとりで門の前: 倍の速さのドラム・盾に当たる「ガンッ」を2小節ごとに
        D.set(b, "X.x.X.x.X.x.X.x.", "....X.......X..." if i < 6 else "..X...X...X...X.", "xxxxxxxxxxxxxxxx" if i >= 4 else "x.x.x.x.x.x.x.x.")
        if i in (0, 4): CRASH(b)
        if i % 2 == 0: fx(b, 0, CLANG, 1, 78 + 3 * i)
        bl(b, "X-x-x-x-X-x-x-x-"); sub(b, "X---------------"); chord(VOX, b, "o---------------", 64); clean(b, "D-D-D-D-D-D-D-D-", fe=16)
        piano(b, ((0, 8), (8, 8)), 56); chord(CHD, b, "X--X--X-X--X--X-" if i >= 4 else "x-------x-------", 69)
        if i in (4, 5): D.set(b, "X.......X.......", "....o.......o...", "x.x.x.x.x.x.x.x.")          # 「こわいよ」の所だけ、ドラムを小さく
        if last: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.XXXX", h=NO, t=NO, c=NO)); FXB.add(b, 2, "down", 2)
    elif n == "落ち":                                                  # 静けさ: ピアノと歌だけ（楽器の数を減らす。音量は下げない）
        piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 58, center=64)
        if i % 4 == 2: pn(KR[0], b, [(0, 4, N(sorted(voice(S.chords[b], 78, 3))[-1]), 56), (4, 12, N(sorted(voice(S.chords[b], 76, 3))[-2]), 48)])
        if i >= 12: arp(b, i, SL)
        if i == 15: D.set(b, NO, "........o.o.x.xX", NO); FXB.add(b, 2, "riser", 2)
    elif n == "登る":                                                  # 一気に登る → 半音上へ
        D.set(b, ("X...X...X...X...", "X...X...X...X...", "X.X.X.X.X.X.X.X.", "X.X.X.X.X.X.X.X.")[i], ("....X.......X...", "..X...X...X...X.", "x.x.x.x.x.x.x.x.", "xxxxxxxxXXXXXXXX")[i], NO)
        bl(b, "X-x-x-x-x-x-x-x-"); clean(b, "D-D-D-D-D-D-D-D-", fe=16); chord(VOX, b, "x---------------", 64)
        chord(CHD, b, ("o--o--o-o--o--o-", "o--o--x-o--x--x-", "x--x--x-x--x--x-", "X--X--X-X--X--X-")[i], 69); piano(b, ((0, 8), (8, 8)), 50 + 4 * i)
        if i == 2: fx(b, 0, CLANG, 1, 90)
        if i == 3: FXB.add(b, 0, "riser", 4)
    elif n == "終わり":                                                 # 静けさ → モニターの「ピッ」が3回 → 声だけの「へへ」
        if i == 0: fx(b, 2, PING, 0.25, 70)
        if i == 1: fx(b, 0, PING, 0.25, 70); fx(b, 2, PING, 0.25, 72)
FXB.write()
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（2026-12-17 決まり）: どの楽器も打ち込んだまま鳴らさない
mark(HOOK, chain(RUN_LEGATO, LONG_DIM))
mark(VOXL, chain(RUN_LEGATO, LONG_DIM))
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.25 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
for tr in PADS + VOX: mark(tr, lambda e: "<")
for tr in BEND: mark(tr, lambda e: "<" if e["L"] >= 1 else "")
for tr in PLK: mark(tr, lambda e: "'")
S.fade_out = 0
S.desc = ("仮: NIKKE のノア（インヘルト）の曲（名前・ゲームの言葉は歌詞に入れない）。眠れない辞書の形とバンド × Kawaii。172・ト長調（ラスサビは変イ長調）・約4分3秒。"
          "「いらない」と言われた子が、強がりを本物にして、ひとりで門の前に立つ。ドラムだけで始まり、全員がいきなり止まったあと、モニターの「ピッ」と声だけの「へへ」で終わる。効果音（盾・ひび・ピッ）は自作")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, TETO_VOICES
path = _sys.argv[1]
js = load(path)
def _vel_safe(st, js):
    for s_, tr in enumerate(st.tr):
        want = [v for _, v in sorted(st.vel[s_], key=lambda x: x[0])]
        for p_ in js["parts"]:
            if p_.get("role") != tr.role or not want: continue
            nn = [t for t in p_["notes"].split() if not t.startswith("R") and "%" not in t]
            if len(nn) != len(want): print(f"  強さを付けなかった弦: {tr.role}（{len(nn)} 音 / {len(want)}）"); continue
            out, k = [], 0
            for t in p_["notes"].split():
                if t.startswith("R") or "%" in t: out.append(t); continue
                out.append(f"{t}%{want[k]}"); k += 1
            p_["notes"] = " ".join(out)
for _st in (SL, SR): _vel_safe(_st, js)
for s_ in js.get("sections", []): s_["from"] = "none"
save(path, js)
if VOCAL:
    backing(path, 0.9)
    def tune(x):                                                       # 調声（この曲用）: A は小さく、ゆらさない。B の「へへ」は短く跳ねる。サビは頭をしゃくって長い音をゆらし、胸をはる。Cメロはいちばん強く
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 1: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "/"
            if up and x["midi"] >= x["prev"] + 5: mk += "!"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "outro"):
            if L_ >= 1: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 14, "bridge": 8, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.12, slash=0.35, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.1, "pre": 0.0, "chorus": 0.12, "bridge": -0.14, "outro": -0.18}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.05 if n_ == "ラスサビ" else 0.04 if n_ == "Cメロ" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("ラスサビ", 0, 16, KE)], steps=2, vol=0.16)           # ラスサビだけ、3度下の声
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 声の3つ重ね: 真ん中＝クリア（本線）・左＝ウィスパー・右＝キュート。ビブラートの速さはそろえる（うねり防止）。A と落ちは重ねを少し引っこめる
    main = js["vocals"][0]; new = []
    main["volume"] = 0.72; main["pan"] = 0.0; main["reverb"] = 0.26
    rng = {n_: (b0 * S.beats, (b0 + L_) * S.beats, k_) for n_, b0, L_, k_ in S.scenes}
    def lay_dyn(d0):
        out = []
        for t_, g_ in d0:
            k_ = next((k for a_, b_, k in rng.values() if a_ <= t_ < b_), "")
            out.append([t_, round(g_ + (-0.15 if k_ in ("verse", "bridge", "outro") else 0.05 if k_ == "chorus" else 0.0), 3)])
        return out
    for v_, vol_, pan_, hp_ in (("whisper", 0.56, -0.32, 0.8), ("cute", 0.5, 0.32, 1.0)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_]))
        lay.update({"volume": vol_, "pan": pan_, "vibratoRate": main["vibratoRate"], "vibrato": 22, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.3,
                    "scoop": 0.08, "dynamics": lay_dyn(main["dynamics"])}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]
    js["vocalDouble"] = [{"from": a_, "to": b_, "amount": 0.1} for a_, b_, k_ in rng.values() if k_ == "chorus"]
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.12; js["grooveFeel"] = "laidback"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("patch") in ("kfbKawaiiSub",): p_["lockToKick"] = True
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
