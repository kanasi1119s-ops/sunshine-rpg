#!/usr/bin/env python3
# U17-38「スリープ・コール」（仮）Sleep Call — える姉さんの曲 22（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「辞書を元にしたkawaiiフューチャー系のバラードを作ろう」→（曲を決める表を見せて、そのまま作った）
# 物語: 雪の夜。遠くの人と電話をつないで「もしもし、まだ起きてる」。今日あったこと（電車をひとつ乗りすごした・ホームの猫・雨が雪に）を早口で話す。
#   声が少しずつやわらかくなる。あくびのあとで笑うくせが好き。「このまま切らないで、寝息が聞こえるまで」。何も言わなくていい、つながるだけでいい。
#   まぶたが重い。雪はまだやまない、でも寒くない。「おやすみなさい」。
# 辞書を元にする所: ピアノ（Salamander・右手と左手）・左右のクリーンギター（分散和音は跳ぶ・戻る）・指弾きのベース・素直な生ドラム Naked・9th の響き
# Kawaii future bass の所（2026-12-21 調べたこと）: 74 は「150 の半分の速さ」のノリ（スネアは2・4拍）・ふくらむスーパーソウの和音を
#   キックに合わせてゆっくり息をさせる（kfbKawaiiSwell・lockToKick）・声の切れはし（kfbKawaiiChop）・チェレスタ・サブベース・ドロップは歌なしで「スローモーション」。
#   主役は鼻歌のような kfbKawaiiHum（眠る前の歌なので）。弾き方にこたえる kfbKawaii の音に、それぞれ役を持たせる
# 形の骨組みはくじ（tools/vt3/form_dice.py 種2212 --skeleton）のまま（サビのない形）。終わりの「全員で1打」のあとに、寝息のパッドを2小節足した
# 旋律の芯（くじ）: 2音だけで、間を空けてくり返す（ターン…タ・ターン）＝ B の「もしもし」・ドロップとフックのリード・終わりの「そろそろ」「ゆきわ」
#   崩し: 同じ句を3回、3回めだけ答えを変える（静かの「このまま きらないで」→「あさが くるまで」だけ高く長く）／
#   調の外の音を強い拍に置いて、半音ですべりこむ（新しいの「ほどけて」の B♭→B）
# この曲だけのもの: 始まりの4小節は電話越しの音（ピアノとつながる合図を電話の帯域にしぼる）→ 5小節めで音が開く・
#   後半でホ長調からト長調へ（D6 を橋に）・終わりはパッドが寝息のようにふくらんでは消える
# 上がる音（キュイーン）・クラップは使わない。声: ウィスパー（1曲通して1種類）
# 使い方: VB_VOCAL=1 python3 assets-src/ai-songs/_gen/u17_38_eru_sleepcall.py 出力.json
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 74

S = Song("99", "u17-38-eru-sleepcall", "スリープ・コール（仮）", "Sleep Call", BPM, 4, "E", "major", "辞書を元にした Kawaii future bass のバラード（74・ホ長調→ト長調）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("E", "major"); KG = Key("G", "major")
DROP_A = ["Amaj9", "G#m7", "C#m9", "Cmaj7", "F#m9", "G#m7", "Amaj9", "B7sus4"]
CHS = [("B", "pre", ["C#m9", "Amaj9", "E/G#", "F#m11", "C#m9", "Amaj9", "Bsus4", "B"]),
       ("ドロップ1", "drop", DROP_A + DROP_A[:4]),
       ("語り", "verse", ["F#m9", "G#m7", "Amaj9", "B6", "G#m7", "C#m9"]),
       ("A", "verse", ["Emaj9", "B/D#", "C#m9", "Amaj9", "Emaj9", "B/D#", "C#m9", "F#m9", "Bsus4", "B"]),
       ("ドロップ2", "drop", ["Amaj9", "G#m7", "C#m9", "Cmaj7", "Amaj9", "B7sus4"]),
       ("静か", "bridge", ["Amaj9", "Amaj9", "G#m7", "G#m7", "F#m9", "F#m9", "E/G#", "E/G#", "Amaj9", "B6", "G#m7", "C#m9", "Amaj9", "B6", "Cmaj7", "D6"]),
       ("フック", "drop", ["Cmaj9", "Bm7", "Em9", "Ebmaj7", "Am9", "Bm7", "Cmaj9", "D7sus4"]),
       ("新しい", "chorus", ["Cmaj9", "D6", "Bm7", "Em9", "Am9", "D7sus4", "Gmaj9"]),
       ("A終わり", "outro", ["Gmaj9", "D/F#", "Em9", "Cmaj9", "Gmaj9", "D/F#", "Em9", "Am9", "D7sus4", "Gmaj9"]),
       ("寝息", "outro", ["Gmaj9", "Gmaj9"])]
SC = [c[0] for c in CHS]
for n_, k_, c_ in CHS: S.scene(n_, len(c_), k_, c_)
assert S.nb == 85, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.2; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
G_SCENES = ("フック", "新しい", "A終わり", "寝息")

# ================= 歌（ホ長調 1＝E4・ト長調 1＝G4。テトの音域 A3〜F#5） =================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); SGG = Singer(S, KG, V, LY, oct=4); R_ = ("R", "", "")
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
SG.LY = _Flow(LY); SGG.LY = SG.LY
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
                nx = groups[gi + 1][0][0]; end = nx if nx - x <= 4 else x + 2 * u
            else: end = max(hold, x + 1)
            pat[x] = "x"
            for q in range(x + 1, min(end, 16)): pat[q] = "-"
    return ("".join(pat), deg, kana)

# B: 小節のまん中から入る。芯「ターン…タ・ターン」（も…しもし）
SG.sing("B", [row("も しもし", "3 3 2 3", "8e 13s", 16), row("まだ おきてる", "3 3 6, 1 2 3", "0e 6e"),
              row("まどの そとわ", "5 5 6 5 3 2", "8s 12s"), row("ゆきの おと", "6 5 4 3 1", "0e 8q"),
              row("きこえる かな", "3 3 2 3 5 3", "8s 12s", 16), row("こえの すきまに", "6 5 3 2 3 5 6", "0e 8e"),
              row("ふたりぶんの", "1' 1' 6 5 4 5", "8s", 16), row("しずけさ", "5 2 3 2", "0q")])
# 語り: 高い音から下りてくる早口
SG.sing("語り", [row("きょうわね あさから", "2' 1' 6 6 6 5 4 3", "0s 8s"),
                 row("でんしゃを ひとつ のりすごして", "1' 7 6 5 5 5 3 3 2 1 2 3 5", "0s 5s 9s"),
                 row("えきの ほうむで ねこを みた", "1' 1' 6 6 5 6 5 3 3 2 3 3", "0s 4s 8s 12s"),
                 row("それから あめが ゆきに なり", "2' 1' 7 6 5 5 6 5 4 3 2 2", "0s 5s 9s 13s"),
                 row("かさを ささずに あるいた", "1' 7 5 5 5 6 5 3 2 3 5", "0s 4s 9s"),
                 row("ねえ きいてる", "3 3 5 3 2 3", "0e 6e")])
# A: 休みから入って最後をのばす
SG.sing("A", [row("こえが すこしずつ", "3 3 5 6 5 3 2 3", "4e 10s"), row("やわらかく なる", "5 6 5 3 2 3 2", "0e 12e"),
              row("あくびの", "3 5 6 5", "4e"), row("あとで わらう", "6 5 3 2 1 3", "0e 8e"),
              row("その くせが", "5 6 1' 7 6", "4e 10e"), row("すきだよ", "7 6 5 2", "0q"),
              row("とおい まちの", "3 5 6 5 3 2", "4e 10e"), row("ひかりの かずを", "6 6 5 4 6 5 4", "0e 10e"),
              row("かぞえる まえに", "4 5 6 5 4 2 1", "4s 10e"), row("ねむく なる", "5 4 3 2 5,", "0e 8q")])
# 静か: 1拍早く食って入る。同じ句を3回（3回めだけ答えを変える）
CUT = row("まま きらないで", "6 5 3 2 3 5 6", "0e 6e")
SG.sing("静か", [row("この", "5 5", "12e", 16), CUT, row("ねいきが", "5 6 5 3", "4e"), row("きこえるまで", "3 2 1 2 3 5", "0e"),
                 row("この", "5 5", "12e", 16), CUT, row("ゆめの", "5 6 5", "4e"), row("いりぐちまで", "3 2 1 2 3 3", "0e"),
                 row("この", "5 5", "12e", 16), CUT, row("あさが", "6 1' 2'", "4e"), row("くるまで", "2' 1' 7 1'", "0q", 16),
                 row("とおくても", "3 5 6 5 3", "4e"), row("ここに いるよ", "2 3 5 6 5 5", "0e 8e"),
                 row("まくらの", "3 5 3 b3", "4e"), row("となりに", "2 2 4 5", "0e")])
# 新しい（ト長調）: 休みから入って最後をのばす。いちばんの山。「ほどけて」の B♭ を強い拍に置いて B へすべりこむ
SGG.sing("新しい", [row("なにも", "3 5 6", "4e", 16), row("いわなくて いい", "6 5 3 2 3 5 5", "0e 12e"),
                   row("つながる", "3 5 6 5", "4e"), row("だけで いい", "3 2 3 5 6", "0e 8q"),
                   row("こころの ひもが", "6 6 5 6 7 6 5", "0e 10e"), row("ほ どけて いく", "b3 3 2 1 2 1", "0s 1e 8q"), R_])
# A終わり（ト長調）: 小節のまん中から入る。最後の「な」で全員1打 →「さい」だけ残る
SGG.sing("A終わり", [row("そろそろ", "3 3 2 3", "8e", 16), row("まぶたが おもい", "5 3 2 1 2 3 2", "0e 8e"),
                    row("あしたも", "3 3 5 6", "8e", 16), row("また こえを きかせて", "5 3 2 3 5 6 5 3 2", "0e 4e 10s"),
                    row("ゆきわ", "3 2 3", "8e", 16), row("まだ やまない", "5 5 6 5 3 2", "0e 6e"),
                    row("でも", "3 5", "8e", 16), row("さむくない", "6 5 3 2 3", "0e"),
                    row("おやすみ", "5 5 4 2", "8e", 16), row("なさい", "3 2 1", "0e", 16)])
assert not SG.BAD and not SGG.BAD, (SG.BAD, SGG.BAD)

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
PHONE = [{"type": "filter", "kind": "highpass", "freq": 480, "q": 0.8}, {"type": "filter", "kind": "lowpass", "freq": 2900, "q": 0.8}, {"type": "eq", "low": 0, "mid": 3, "midHz": 1500, "high": 0}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
SAW = [NEW(f"ふくらむ和音{i + 1}", "kfbKawaiiSwell", -9, (-0.3, 0.0, 0.3)[i], [{"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.6}] + PL(0.24, 2.8, 180, 0.6), humanTiming=0.0) for i in range(3)]
PAD = [NEW(f"きらめくパッド{i + 1}", "kfbKawaiiPad", -10, (-0.25, 0.25)[i], PL(0.34, 3.4, 220, 0.7), humanTiming=0.0) for i in range(2)]
DREAM = NEW("鼻歌のような主役", "kfbKawaiiHum", -5, -0.08, [{"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.6}] + PL(0.28, 3.0, 220, 0.3), humanTiming=0.2)
CHOP = NEW("声の切れはし（や）", "kfbKawaiiChop", -7, 0.18, PL(0.3, 3.0, 260, 0.5), humanTiming=0.15)
BELL = NEW("きらめくベル", "kfbKawaiiCelesta", -11, 0.24, PL(0.34, 3.2, 320, 0.6), humanTiming=0.1)
CHIME = NEW("つながる合図（電話越し）", "kfbFmBellPluck", -9, 0.0, PHONE + [{"type": "plate", "mix": 0.12, "size": 1.6, "tone": -0.2, "predelay": 10, "lowcut": 500}], humanTiming=0.0)
SUB = NEW("サブベース", "kfbKawaiiSub", -3, 0.0, [], humanTiming=0.3)
BASS = NT.bass(S)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(-0.08, 0.0, 0.08)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=-0.04, reverb=0.35, sustain=1.6)
KRP = [S.track(f"電話越しのピアノ{i + 1}", "piano", volume=0.2, pan=0.0, reverb=0.12, sustain=1.5, fx=PHONE) for i in range(3)]
KLP = S.track("電話越しのピアノ（左手）", "piano", volume=0.2, pan=0.0, reverb=0.12, sustain=1.6, fx=PHONE)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 3801), G2.Strummer(GR, S, 3802)
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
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
    va = sorted(voice(S.chords[b], center, len(tracks)))
    for j, t in enumerate(tracks): t.bar(b, vg(pat, lambda i, j=j: va[j]))
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def sub(b, pat, lo=28): SUB.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def bl(b, pat, lo=28):
    ch = S.chords[b]; r = low(b, lo); nx = low(min(b + 1, S.nb - 1), lo); fifth = r + 12 if "/" in ch else r + 7
    pit = {"x": r, "o": r + 12, "f": fifth, "a": fifth if nx == r else nx - 1}
    BASS.bar(b, grid("".join("X" if c in "XOFA" else "x" if c in "xofa" else c for c in pat), lambda i: pit[pat[i].lower()]))
def key_of(b): return KG if S.scene_of(b)[0] in G_SCENES else KA
def mv(line, key=KA, oct=4, vel=72):
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = key.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 0.01, line
    return " ".join(t if t.startswith("R") else f"{t}%{min(120, vel + 30) if m == '!' else max(30, vel - 26) if m == '?' else vel}" for t, m in zip(out, marks))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b])
    try: return G2.open_shape(c)
    except AssertionError: return G2.low_shape(c, with_third=True)
def clean(b, pat, fe=8, st=None): (st or SL).bar(b, pat, sh_open(b), feel=fe)
ARP = ("0-3-1-4-2-3-1-4-", "0---2-4-3---1-3-", "1-0-4-2-3---2-1-", "0-3-4-1---2-3---")      # 跳ぶ・戻る分散和音（なぞるだけにしない）
def arp(b, k, st=None): (st or SR).arp(b, ARP[k % 4], sh_open(b))
def pn(tr, b, items):
    out = []; pos = 0
    for i, L, nm_, v in items:
        assert i >= pos and i + L <= 16, items
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        out.append(f"{nm_}:{L * 0.25:g}%{v}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    tr.bar(b, " ".join(out))
def piano(b, rs=((0, 8), (8, 8)), v=56, center=66, kr=None, kl=None, left=((0, 8), (8, 8))):
    """右手の和音を置いてのばす。4小節の句で、1小節めを強く入り、2〜3小節めでふくらみ、4小節めで少し引く。上の音を少し強く、内側を弱く。
    左手は1拍めを深く、3拍めに5度を小さく足して残す"""
    kr = kr or KR; kl = kl or KL
    n, i, L, kind = S.scene_of(b); ph = i % 4; va = sorted(voice(S.chords[b], center, 3))
    arc = (3, 6, 5, 2)[ph] + (4 if i == 0 else 0)
    for j in range(3):
        pn(kr[j], b, [(i_, L_, N(va[j]), max(30, min(110, v + arc - 7 * k + (-6, -3, 4)[j] + (5 if k == 0 and i_ == 0 else 0)))) for k, (i_, L_) in enumerate(rs)])
    r = low(b, 40)
    pn(kl, b, [(i_, L_, N(r if k == 0 else r + 7), max(30, min(110, v + arc + (8 if k == 0 else -6)))) for k, (i_, L_) in enumerate(left)])
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# 夢のようなリード（ドロップ・フック）: 芯「ターン…タ・ターン」。歌の旋律はなぞらない
LA = ["3:1! R:0.5 2:0.25 3:1.25 5,:1", "5,:0.5 6,:0.5 7,:1? R:0.5 6,:0.5 5,:1", "3:1! R:0.5 2:0.25 3:1.25 1:1", "b3:0.5 2:0.5 1:2 R:1",
      "1:1! R:0.5 7,:0.25 1:1.25 6,:1", "5,:0.5 7,:0.5 2:1 R:0.5 1:0.5 7,:1", "3:1.5 2:0.5 3:0.5 5:0.5 3:1", "2:1 1:1 6,:1? R:1"]
LG = ["3':1! R:0.5 2':0.25 3':1.25 5:1", "5:0.5 6:0.5 7:1? R:0.5 6:0.5 5:1", "3':1! R:0.5 2':0.25 3':1.25 1':1", "b3':0.5 2':0.5 1':2 R:1",
      "1':1! R:0.5 7:0.25 1':1.25 6:1", "5:0.5 7:0.5 2':1 R:0.5 1':0.5 7:1", "3':1.5 2':0.5 3':0.5 5':0.5 3':1", "2':1 1':1 6:1? R:1"]
def lead(b, k, vel=74):
    if key_of(b) is KG: DREAM.bar(b, mv(LG[k % 8], KG, 4, vel))
    else: DREAM.bar(b, mv(LA[k % 8], KA, 5, vel))
# 声の切れはし（あ）: 和音の音を短く、裏で
CHP = ((3, 10), (3, 6, 14), (3, 10, 12), (6, 11))
def chop(b, k, v=70):
    ps = sorted(voice(S.chords[b], 74, 3)); pos = CHP[k % 4]
    pn(CHOP, b, [(p_, 1, N(ps[(j + k) % 3]), max(30, v - j * 5 + (6 if j == 0 else 0))) for j, p_ in enumerate(pos)])
# きらめくベル: 和音の高い音を、まばらに
BELLS = ((0, 6, 11), (3, 8, 14), (2, 10), (5, 9, 13))
def bell(b, k, v=56):
    ps = sorted(voice(S.chords[b], 86, 4)); pos = BELLS[k % 4]
    pn(BELL, b, [(p_, 2, N(ps[(j * 2 + k) % len(ps)]), max(30, v - j * 6 + (k % 3) * 3)) for j, p_ in enumerate(pos)])
# ドラム
KBD = ("X......x..X.....", "X.........X..x..", "X......x..X.....", "X..x......X.....")      # ドロップ: キックは1拍と裏、スネアは2・4拍（150 の半分の速さのノリ）
SBD = ("....X.......X...", "....X.......X..o", "....X.......X...", "....X...o...X.oo")
HBD = ("xoxoxoxoxoxoxoxo", "xoxoxoxoxoxoxxXx", "xoxoxoxoxoxoxoxo", "xoxoxoXoxoxoxxxx")
KBV = ("X.......x.x.....", "X.....x...x.....", "X.......x.x..x..", "X.....x.........")      # A: やさしい8分
HBV = ("x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.O.", "x.x.x.x.x.x.x.x.", "x.x.x.xox.x.x.x.")
RB = ("r.r.R.r.r.r.R.r.", "r.rrR.r.r.r.R.rr")
FILLS = [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.........", t="........1.2.3.4.", c=NO),
         dict(k="X.....x.X.......", s="....X...o.o.X.XX", h="x.x.x.x.x.......", t=NO, c=NO),
         dict(k="X.......X..X....", s="....X.......X...", h="x.x.x.x.........", t="..........1.2233", c=NO),
         dict(k="X.......X.......", s="....X.....X.X.X.", h="x.x.x.x.x.......", t="..............44", c=NO)]
BBV = ("X-------x---o---", "X-----x-x-------", "X-------x-o-x---", "X-----x---x--o-a")       # 指弾きのベース（バラード）
BBD = ("X--x------x-----", "X---------x--o-a", "X--x------x-x---", "X---------x--o-a")       # ドロップ2・フックの指弾き（サブの上で動く）

def drop_bar(b, i, n, heavy=False):
    put_bar(D, b, dict(k=KBD[i % 4] if not heavy else ("X......x..X.x...", "X..x......X..x..")[i % 2], s=SBD[i % 4], h=HBD[i % 4], t=NO, c=NO))
    chord(SAW, b, "o---------------", 66 if key_of(b) is KA else 64); sub(b, "X-------x-------")
    if heavy: bl(b, BBD[i % 4])

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "B":                                                       # B: はじめ4小節は電話越し（ピアノとつながる合図を電話の帯域で）→ 5小節めで音が開く
        if i == 0: CHIME.bar(b, mv("5':0.25 R:0.25 1'':0.5 R:3", KA, 4, 70))
        if i < 4: piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 54, 66, KRP, KLP, ((0, 16),))
        else:
            piano(b, ((0, 16),) if i == 4 else ((0, 8), (8, 8)), 56 + (i - 4) * 2); sub(b, "x---------------") if i >= 5 else None
            if i >= 5: chord(PAD, b, "o---------------", 64)
            if i >= 6: put_bar(D, b, dict(k="X.......x.......", s="............o...", h="x...x...x...x...", t=NO, c=NO))
            if last: put_bar(D, b, dict(k="X.......X.......", s="....o...o.o.X.XX", h="x.x.x.x.........", t=NO, c=NO))
    elif n in ("ドロップ1", "ドロップ2"):                              # ドロップ: 歌なし。ふくらむ和音がキックで息をする・声の切れはし・夢のようなリード
        heavy = n == "ドロップ2"; drop_bar(b, i, n, heavy)
        lead(b, (i if i < 8 else i - 8) if not heavy else (0, 1, 2, 3, 6, 7)[i], 72 + (4 if heavy else 0))
        chop(b, i, 66 + (4 if heavy else 0))
        if i >= 8 or heavy: bell(b, i, 54)
        if not heavy and i >= 4: bl(b, BBD[i % 4])                     # ドロップ1は後半から指弾きのベースが入って、ふくらんでいく（2026-12-21 1回めはドロップ1が A より 4.5dB 小さかった）
        if i in (0, 8) or (heavy and i == 0): CRASH(b)
        if last and not heavy: put_bar(D, b, FILLS[0])
        if last and heavy: put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="c..............."))
    elif n == "語り":                                                  # 語り: 早口。ピアノは短く、ベースは細かく、ギターは「チャッ」
        put_bar(D, b, dict(k=("X..x..x...X..x..", "X..x..x...X...x.")[i % 2], s="....X..o.o..X..o", h="x.xxx.xxx.xxx.xX", t=NO, c=NO))
        bl(b, ("X--x--x-o-x--x-a", "X--x--x-o-x-x--a")[i % 2]); piano(b, ((0, 2), (6, 2), (10, 3)), 54)
        clean(b, "....D-......D-..", st=SR)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[3])
    elif n == "A":                                                     # A: やさしい8分のドラム・指弾きのベース・ピアノ・右のギターの分散和音（4小節めから左のかき鳴らしをまばらに）
        put_bar(D, b, dict(k=KBV[i % 4], s=("....o.......X...", "....o.......X..o")[i % 2], h=HBV[i % 4], t=NO, c=NO))
        bl(b, BBV[i % 4]); piano(b, ((0, 6), (6, 10)), 54); arp(b, i)
        if i >= 4: clean(b, ("D-------d-----u-", "D---------u-d---")[i % 2])
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[1])
    elif n == "静か":                                                  # 静か: 音量ではなく楽器の数で静かに。歌とピアノ → パッド → ベース → ハットとギター → スネアで橋（D6）
        piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 56 + (i // 4) * 2)
        if i >= 4: chord(PAD, b, "o---------------", 62)
        if i >= 8: bl(b, "x---------------" if i < 12 else "X-------x-------")     # ベースはそっと入る（1回めは 50小節めで急に 10dB 大きくなった）
        if i >= 8: bell(b, i, 48 + (i - 8) * 2)
        if i >= 12: put_bar(D, b, dict(k="X.......x.......", s="............o...", h="x...x...x...x...", t=NO, c=NO)); arp(b, i)
        if i == 14: sub(b, "x---------------")
        if last: put_bar(D, b, dict(k="X.......X...X...", s="....o.o.o.ooX.XX", h=NO, t="........1.2.3.44", c=NO)); sub(b, "x-------x-------")
    elif n == "フック":                                                # フック（ト長調）: いちばん大きい山。和音は調の外の E♭ を1つ
        drop_bar(b, i, n, heavy=True); lead(b, i, 80); chop(b, i, 72); bell(b, i, 58)
        clean(b, "D---------------" if i % 2 == 0 else "D-------d-------")
        if i in (0, 4): CRASH(b)
        if last: put_bar(D, b, FILLS[2])
    elif n == "新しい":                                                # 新しい: 歌のいちばんの山。ライドで刻む・かき鳴らしと分散和音・ピアノ・パッド・和音
        put_bar(D, b, dict(k=("X......x..X.....", "X.....x...X..x..")[i % 2], s=SBD[i % 4], h=NO, t=NO, c=RB[i % 2]))
        bl(b, BBV[i % 4]); sub(b, "X---------------"); piano(b, ((0, 8), (8, 8)), 60)
        clean(b, ("D---d-u-D---d-u-", "D---d-u-D-u-d-u-")[i % 2]); arp(b, i)
        chord(PAD, b, "o---------------", 64); chord(SAW, b, "o---------------", 62)
        if i % 2 == 1: bell(b, i, 52)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[0])
    elif n == "A終わり":                                               # A終わり: 楽器が少しずつ抜ける（ドラム → ギター → ベース）。最後の「な」で全員1打
        if not last:
            piano(b, ((0, 8), (8, 8)) if i < 6 else ((0, 16),), 58 - max(0, i - 4) * 2)
            if i < 4: put_bar(D, b, dict(k=KBV[i % 4], s="............o...", h=NO, t=NO, c=RB[0]))
            elif i < 7: put_bar(D, b, dict(k="X...............", s=NO, h="x...x...x...x...", t=NO, c=NO))
            if i < 6 or i == 8: arp(b, i)
            if i < 9: bl(b, BBV[i % 4] if i < 4 else "X---------------" if i < 8 else "x---------------")   # 最後の1打の前の小節も、ベースと分散和音を小さく残す（1回めは 81小節めで急に 6dB 小さくなった）
            if i >= 6: chord(PAD, b, "o---------------", 62)
            if i in (2, 6): bell(b, i, 48)
        else:
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
            bl(b, "X---------------"); sub(b, "X---------------"); piano(b, ((0, 16),), 66, left=((0, 16),))
            clean(b, "D---------------"); chord(SAW, b, "o-------........", 60); chord(PAD, b, "o---------------", 60)
    elif n == "寝息":                                                  # 寝息: パッドだけが、寝息のようにふくらんでは消える
        for tr, pc in zip(PAD, sorted(voice(S.chords[b], 62, 2))):
            v0 = 52 - i * 10
            tr.bar(b, f"{N(pc)}:1.75%{v0} R:0.25 {N(pc)}:1.75%{max(30, v0 - 5)} R:0.25")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
mark(DREAM, chain(RUN_LEGATO, LONG_DIM, SWELL_IN))
mark(CHOP, lambda e: "'")
mark(BELL, LONG_DIM)
for tr in KR + KRP: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
for tr in (KL, KLP): mark(tr, lambda e: ">" if e["L"] >= 1.5 else "")
for tr in SAW: mark(tr, lambda e: "<@0.8")
for tr in PAD: mark(tr, lambda e: "<@1.2" if e["L"] <= 2 else "<")
S.fade_out = 0
S.desc = ("仮: える姉さんの曲 22（名前は歌詞に入れない）。辞書を元にした Kawaii future bass のバラード（74・ホ長調→ト長調・約4分36秒）。重音テト（ウィスパー）。"
          "雪の夜、遠くの人と電話をつないだまま眠るまで。電話越しの音で始まり、最後はパッドが寝息のようにふくらんで消える。")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends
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
    def tune(x):                                                       # 調声（この曲用）: 寝る前の小さな声。静かと終わりは話すようにそっと、新しいだけ頭を少し強く。のばす音だけゆらす
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if x["scene"] in ("静か", "A終わり", "B"): mk += "?"
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "pre", "outro"):
            if L_ >= 1.5: mk += "~"
            if up and x["midi"] >= x["prev"] + 7: mk += "/"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 5, "pre": 6, "chorus": 12, "bridge": 6, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.12, slash=0.3, vib_min_beats=1.25, vib_start=0.5, auto=0.4, breaths=0.0, head_fade=0.06)
    base = {"verse": -0.04, "pre": -0.08, "chorus": 0.1, "bridge": -0.12, "outro": -0.14}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.05 * min(1, q / 8) if n_ == "静か" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="whisper")
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.2
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.12; js["grooveFeel"] = "laidback"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("patch") in ("kfbKawaiiSub", "kfbKawaiiSwell"): p_["lockToKick"] = True        # ふくらむ和音とサブベースはキックで息をする
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
