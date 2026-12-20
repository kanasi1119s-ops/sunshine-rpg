# U17-16「ミッドナイト・スイートトゥース」（仮）Midnight Sweet Tooth — える姉さんの曲 2（眠れない辞書の形のバンド＋Kawaii）。名前は歌詞に入れない
# 2026-12-20 人間「える姉さんという方の曲をkawaiiフューチャーベースと辞書ベースで2種類作りましょう。…」→（歌詞と曲を決める表）→「良い」
#   見せたあと作る前に気づいた「っ」「ー」: 「そっと」→「静かに」・「一杯」→「合図」・「鉄板」→「ごちそう」・「バター」→「脂（あぶら）」・「デザート」→「おやつ」（報告する）
# 物語: 夜のお店。となりのグラスは金色、わたしはメニューのいちばん下の、緑の海に白い島が浮かぶ一杯。すすめられた透明な火を、塩とライムでひと息に。
#   平気。でも好きじゃない。ほしいのは夜中の「じゅう」と鳴る厚いお肉と、甘いおやつ。好きを好きと言えることが、いちばん強い。氷が「からん」と鳴って、おやすみ。
# 92・変ニ長調・はねる16分（swing16 0.3・少しうしろノリ）・101小節（約4分23秒）。形の骨組みはくじ（tools/vt3/form_dice.py 種23 --skeleton）から。
# 始まり＝指を鳴らす音と、声の切れはし（あ）だけ → 楽器が順に加わる。終わり＝全員で1打して止まる。サビはくじどおり1回だけで、いちばんの山はうしろの B3（16小節）。
# 旋律の芯（くじ）: 付点で同じ音を3回打って、1オクターブ下へ落ちる（サビ頭「みどりの」・B3「つよく→なくても」「すきなものを」「いちばん」）。
#   崩し: 休みの入った「しゃっくり」の2音（早口「へいき へいき」）／同じ句を3回目だけ答えを変える（B3 の3句め）／句の最後を次の句の頭に食いこませる。
# この曲だけのもの: 自作の効果音 kfbSodaFx（tools/surge/soda_fx.py）の「じゅう」（鉄板）・「からん」（氷）・「ことん」（グラスを置く）。
#   調の外の A（bVI）の和音を、緑の一杯（サビ）と透明な火（静か1）にだけ使う。
# 音: 眠れない辞書のバンド（素直な生ドラム・指弾きのベース・左右のクリーンギター・ピアノ Salamander）＋ 鈴のような電子ピアノ（kfbDxTineEp・夜のお店の鍵盤）・
#   ガラスのベル（kfbOdinGlassybell・フック）・声のパッド・ベルとパッド・サブベース・指を鳴らす音（kawaiiFx の snap）。クラップは使わない（2026-12-07 の決まり）。
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, copy as _copy
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 92

S = Song("99", "u17-16-eru-midnight", "ミッドナイト・スイートトゥース（仮）", "Midnight Sweet Tooth", BPM, 4, "Db", "major", "眠れない辞書の形 × Kawaii（92・変ニ長調・はねる16分）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("Db", "major")
HKB = ["Gbmaj9", "Fm7", "Bbm9", "Amaj7", "Gbmaj9", "Fm7", "Ebm9", "Ab7sus4"]
CH = [("フック1", "intro", HKB), ("B1", "pre", ["Bbm9", "Fm7/Ab", "Gbmaj9", "Fm7", "Ebm9", "Fm7", "Gbmaj9", "Ab7sus4"]),
      ("サビ", "chorus", ["Dbmaj9", "Fm7", "Bbm9", "Amaj7", "Gbmaj9", "Ab/Gb", "Fm7", "Bbm9"]), ("フック2", "drop", ["Gbmaj9", "Fm7", "Ebm9", "Ab7sus4"]),
      ("静か1", "bridge", ["Ebm9", "Ebm9", "Fm7", "Fm7", "Gbmaj9", "Gbmaj9", "Amaj7", "Amaj7", "Ab7sus4", "Ab7"]),
      ("早口", "verse", ["Bbm9", "Fm7/Ab", "Gbmaj9", "Ab7"] * 3), ("B2", "pre", ["Gbmaj9", "Fm7", "Ebm9", "Ab7sus4", "Gbmaj9", "Fm7", "Ebm9", "Ab7"]),
      ("A", "verse", ["Dbmaj9", "Bbm9", "Gbmaj9", "Ab7sus4"] * 3),
      ("B3", "pre", ["Gbmaj9", "Ab/Gb", "Fm7", "Bbm9", "Ebm9", "Fm7", "Gbmaj9", "Ab7sus4", "Gbmaj9", "Ab/Gb", "Fm7", "Bbm9", "Amaj7", "Gbmaj9", "Ab7sus4", "Ab7"]),
      ("静か2", "bridge", ["Gbmaj9", "Fm7", "Ebm9", "Ab7sus4", "Gbmaj9", "Fm7", "Amaj7", "Ab7sus4"]),
      ("A終わり", "outro", ["Dbmaj9", "Bbm9", "Gbmaj9", "Ab7sus4", "Gbmaj9", "Ab7sus4", "Dbmaj9"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 101, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝Db4。テトの音域 A3〜F#5 → #5,〜4'） =================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); R_ = ("R", "", "")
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
SG.LY = _Flow(LY)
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

# B: 高い音から下りてくる
SG.sing("B1", [row("ねおんの あめが", "3' 2' 1' 7 6 5 6", "0e 8e"), row("まどを すべる", "5 4 3 2 3 1", "0e 8e"),
               row("となりの ぐらすわ", "2' 1' 7 6 5 4 3 5", "0e 8e"), row("きんいろ", "6 5 3 1", "0q"),
               row("わたしわ めにゅうの", "2' 1' 7 6 5 4 5 6", "0e 8e"), row("いちばん したを", "5 5 4 3 3 2 1", "0e 8e"),
               row("しずかに ゆびで", "4 3 2 1 6, 1 2", "0e 8e"), row("なぞる", "3 2 1", "0q")])
# サビ（1回だけ）: 付点で同じ音を3回 → 1オクターブ下へ（芯）。調の外の A の小節は、A の和音の音（G#・E・C#）で
SG.sing("サビ", [row("みどりの", "5 5 5 5,", "0d"), row("うみに しろい", "1 1 1 6 5 3", "0e 8e"), row("しま", "4 5", "0q"),
                 row("あまく うかぶ", "5 5 5 b3' 1' 5", "0d 9e"), row("ぐらすが ひとつ", "3' 2' 1' 7 1' 7 6", "0e 8e"),
                 row("それが わたしの", "1' 1' 1' 7 6 5 6", "0d 9s"), row("いつもの", "5 4 3 4", "0e"), row("あいず", "6 6 6,", "0d")])
# 静か1: 低い音から6度以上跳ぶ。透明な火（調の外の A）
SG.sing("静か1", [row("だれかが いう", "6, 4 4 3 2 1", "2e 10e"), row("つよいのを のもうと", "3 3 2 1 2 3 4 3 2", "0s 8e"),
                  row("ちいさな ぐらすに", "1 6 6 5 4 3 4 5", "2e 10s"), row("とうめいな ひ", "6 5 4 3 4 5", "0e 12q"),
                  row("しおを なめて", "6, 4 4 3 2 3", "2e 10s"), row("らいむを かんで", "4 3 2 1 2 3 4", "0e 8e"),
                  row("ひといきで", "1 #5 5 b3 1", "2s"), row("からに して", "1 b3 1 5, 1", "0e 8e"), row("わらう", "2 1 1", "0q"), R_])
# 早口: 2小節の句。「へいき へいき」は休みの入ったしゃっくり
SG.sing("早口", [row("へいき へいき", "5 5 3 5 5 3", "0e 8e"), row("かおいろ ひとつ かえないで", "3 3 2 1 2 3 5 6 5 3 2 1", "0s 4s 8s"),
                 row("でもね ほんとわ", "1' 1' 6 5 6 5 3", "0e 8e"), row("すきじゃないの", "3 2 1 2 3 2", "0e"),
                 row("にがくて あつくて", "5 5 6 5 5 5 6 5", "0s 8s"), row("のどが やけるだけ", "3 2 1 1 2 3 2 1", "0e 8s"),
                 row("それより ほしいの", "4 4 5 6 1' 6 5 4", "0e 8e"), row("よなかの ごちそう", "5 5 6 5 4 3 2 2", "0s 8e"),
                 row("じゅうと なる", "6 6 5 6 1'", "0e 8e"), row("あつい おにく", "1' 6 5 6 5 3", "0e 8e"),
                 row("とろける あぶらと", "4 4 3 4 6 5 4 3", "0s 8e"), row("あまい あとあじ", "2 3 5 6 5 4 5", "0e 8e", 16)])
SG.sing("B2", [row("かえりみち", "3' 2' 1' 7 6", "0e"), row("ひとりで", "5 4 3 4", "4e"), row("よりみち", "2' 1' 6 5", "0e"), R_,
               row("あかりの きえない", "3' 2' 1' 6 1' 6 5 4", "0e 8e"), row("ちいさな みせ", "5 4 3 2 3 1", "0e 8q"), R_, R_])
# A: 小節のまん中から入る
SG.sing("A", [row("おやつわ べつばら", "5 5 6 5 3 3 2 1", "8s 12s", 16), row("なんて いわない", "3 5 6 5 3 2 3", "8s 11s", 15), R_,
              row("ちゃんと ぜんぶ", "1' 1' 6 5 6 5", "8s 12s", 15), row("わたしの おなか", "6 5 3 2 3 2 1", "8s 12s", 15), R_,
              row("ぷりんに ぱふぇに", "5 5 6 1' 6 5 6", "8s 12s", 15), row("やいた りんご", "1' 6 5 6 5 3", "8s 12s", 15), R_,
              row("よるわ あまく", "3 5 6 1' 6 5", "8s 12s", 15), row("おわらせたい", "5 6 5 4 3 4", "8s"), R_])
# B3（いちばんの山）: 4小節のばす長い句。3句めだけ答えを変える（高い F から）
SG.sing("B3", [row("つよく", "1' 1' 1'", "0d"), row("なくても", "1 2 3 5", "0e", 16), row("いいじゃ", "6 5 6", "0q"), row("ない", "5 6", "0q", 16),
               row("すきなものを", "2' 2' 2' 2 3 4", "0d", 16), row("すきと", "5 6 5", "0q"), row("いえることが", "4 5 6 1' 6 5", "0e", 16), R_,
               row("いちばん", "3' 3' 3' 3", "0d", 16), row("つよい", "4 5 6", "0q"), row("わたしで", "1' 6 5 6", "0e"), row("いたい", "1' 2' 1'", "0q", 16),
               row("あまいのが", "5 5 1' b3' 1'", "0e"), row("すき", "6 5", "0q", 16), row("おとなだけど", "5 4 3 2 1 2", "0e", 16), R_])
SG.sing("静か2", [row("ぐらすの こおりが", "3' 2' 1' 6 1' 6 5 4", "0e 8e"), row("からんと なる", "5 4 3 2 3 1", "0e 8q"), R_, R_,
                  row("さいごに もういちど", "3' 2' 1' 6 1' 6 5 4 5", "0e 8s"), row("あの みどりを", "6 5 3 2 1 2", "0e 6e"), R_, R_])
SG.sing("A終わり", [row("しろい しまが", "5 5 6 5 3 2", "8s 12s", 15), row("とけて きえたら", "3 2 1 2 3 2 1", "8s 12s", 16), R_,
                    row("こんやわ", "5 6 5 4", "8s", 16), row("おしまい", "3 2 1 2", "8e", 16), row("おやすみ", "3 2 2 1", "8e", 16), R_])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
TINE = [NEW(f"鈴のような電子ピアノ{i + 1}", "kfbDxTineEp", -5, (-0.2, 0.05, 0.25)[i], PL(0.26, 2.8, 150, 0.3), humanTiming=0.25) for i in range(3)]
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -9, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
VOX = [NEW(f"声のパッド{i + 1}", "kfbKawaiiVoxPad", -7, (-0.25, 0.25)[i], PL(0.34, 3.4, 220, 0.7), humanTiming=0.0) for i in range(2)]
SUB = NEW("サブベース", "kfbKawaiiSub", -2, 0.0, [], humanTiming=0.3)
HOOK = NEW("ガラスのベル（フック）", "kfbOdinGlassybell", -3, 0.15, PL(0.3, 3.0, 250, 0.4), humanTiming=0.2)
CHOPV = NEW("声の切れはし（あ）", "kfbChopAh", -6, -0.2, PL(0.28, 2.8, 250, 0.5), humanTiming=0.15)
FXS = NEW("効果音（じゅう・からん・ことん）", "kfbSodaFx", -2, 0.0, [{"type": "plate", "mix": 0.18, "size": 2.4, "tone": 0.0, "predelay": 10, "lowcut": 250}, {"type": "widen", "mix": 0.4}], humanTiming=0.0, keepBreak=True)
BASS = NT.bass(S)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(-0.08, 0.0, 0.08)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=-0.04, reverb=0.35, sustain=1.6)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 1861), G2.Strummer(GR, S, 1862)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき）", 0.035, -0.15, 0.3)])
SNAP = FXT("指を鳴らす音", 0.07, 0.18, 0.25)
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
ICE, SIZ, KNOCK = "D4", "E4", "F4"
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
def clean(b, pat, fe=8, st=None): (st or SL).bar(b, pat, sh_open(b), feel=fe)
ARP = ("0-2-1-3-4-3-2-1-", "0---2-1-3---4-2-", "1-0-2-3-4---2-1-", "0-3-2-4---3-1---")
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
    """右手の和音を置いてのばす。強弱: 4小節の句で、1小節めを強く入り、2〜3小節めでふくらみ、4小節めで少し引く（急に小さくしない）。
    2つめ以降の和音は少し弱く。上の音（旋律側）を少し強く、内側を弱く。左手は1拍めを深く、3拍めに5度を小さく足して残す"""
    n, i, L, kind = S.scene_of(b); ph = i % 4; va = sorted(voice(S.chords[b], center, 3))
    arc = (3, 6, 5, 2)[ph] + (4 if i == 0 else 0)
    for j in range(3):
        pn(KR[j], b, [(i_, L_, N(va[j]), max(30, min(110, v + arc - 7 * k + (-6, -3, 4)[j] + (5 if k == 0 and i_ == 0 else 0)))) for k, (i_, L_) in enumerate(rs)])
    r = low(b, 43); pn(KL, b, [(0, 8, N(r), max(30, min(110, v + arc + 8))), (8, 8, N(r + 7), max(30, min(110, v + arc - 6)))])
def fx(b, at, key, L, vel): FXS.ev.append((b * 4 + at, L, f"{key}:{L:g}%{vel}"))
def snap(b, pos=(4, 12), vel=(80, 74)):
    out = []; t = 0
    for p, v in zip(pos, vel):
        if p > t: out.append(f"R:{(p - t) * 0.25:g}")
        out.append(f"C5:0.25%{v}"); t = p + 1
    if t < 16: out.append(f"R:{(16 - t) * 0.25:g}")
    SNAP.bar(b, " ".join(out))
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# フック（ガラスのベル）: 付点で同じ音を3回打って、1オクターブ下へ落ちる（芯）＋休み
HK = ["1':0.75! 1':0.75 1':0.5 R:0.25 1:0.75? R:0.5 3:0.25 4:0.25", "6:0.75! 6:0.75 6:0.5 R:0.25 6,:0.75? R:0.5 1:0.25 2:0.25",
      "2':0.75! 2':0.75 2':0.5 R:0.25 2:0.75? R:0.5 4:0.25 5:0.25", "5:0.75! 4:0.25 3:0.5 2:0.5 R:0.5 1:0.25 2:0.25 1:1?"]
def hook(b, k, vel=72): HOOK.bar(b, mv(HK[k % 4], KA, 4, vel))
CHP = ["R:0.75 5:0.25! R:1 5:0.25 3:0.25 R:0.5 1':0.25? R:0.75", "R:0.75 6:0.25! R:1.5 5:0.25 6:0.25 R:1", "R:0.75 3:0.25! R:1 3:0.25 5:0.25 R:0.5 6:0.25? R:0.75", "R:0.5 2:0.25 1:0.25 R:3"]
# ドラム（素直な生ドラム・はねる16分）
KB = ("X......x..X.....", "X......x..X..x..", "X......x..X.....", "X..x...x..X.....")
SB = ("....X..o....X..o", "....X......oX...", "....X..o....X..o", "....X..o.o..X.oo")
HB = ("x.xox.xox.xox.xo", "x.xox.xox.xoxOxo", "x.xox.xox.xox.xo", "x.xox.xox.xoxOx.")
RB = ("r.rrR.rrr.rrR.rr", "r.rrR.rrr.rrR.r.")
FILL = dict(k="X.......X.......", s="....X...X.ooXoXX", h="x.x.x.x.........", t=NO, c=NO)
BB = ("X--x-o-x--x-----", "X--x-o-x--x--o-a", "X----o-x--x-x---", "X--x-o----x--o-a")      # 指弾きのベース（はねる）

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "フック1":                                                 # 指を鳴らす音と声の切れはしだけ → 楽器が順に加わる（電子ピアノ→ベース→ドラム）
        snap(b, (4, 12), (82, 76)) if i < 6 else snap(b, (4, 12, 14), (80, 70, 60))
        CHOPV.bar(b, mv(CHP[i % 4], KA, 4, 70))
        if i >= 2: chord(TINE, b, ("x-------..x-----", "x-----x-------..")[i % 2], 66)
        if i >= 4: bl(b, BB[i % 4])
        if i >= 6: put_bar(D, b, dict(k=KB[i % 4], s=NO, h=HB[i % 4], t=NO, c=NO)); hook(b, i, 66)
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X...X.ooXoXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "riser", 2)
    elif n in ("B1", "B2", "B3"):                                     # B: 高い所から下りる歌。ギターは8分のかき鳴らし、ライドで
        big = n == "B3"
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=NO if big else HB[i % 4], t=NO, c=RB[i % 2] if big else NO))
        bl(b, BB[i % 4]); piano(b, ((0, 8), (8, 8)) if big else ((0, 6), (6, 10)), 58 if big else 54)
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16) if big else clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2])
        arp(b, i, SR if big else SL)
        chord(PADS, b, "o---------------", 60 + (4 if big else 0))
        if big: chord(VOX, b, "o---------------", 62); sub(b, "X---------------")
        if big and i in (0, 8): CRASH(b); FXB.add(b, 0, "impact", 2)
        if n == "B1" and i == 0: CRASH(b)
        if last: put_bar(D, b, FILL); FXB.add(b, 2, "riser", 2)
    elif n == "サビ":                                                  # サビ（1回だけ）: いちばん厚く。調の外の A の小節で、緑の一杯
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4], t=NO, c=NO)); bl(b, BB[i % 4]); sub(b, "X-------x-------")
        piano(b, ((0, 8), (8, 8)), 60); clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); arp(b, i)
        chord(PADS, b, "o---------------", 64); chord(VOX, b, "o---------------", 62); chord(TINE, b, ("..x...x...x...x.", "..x...x.x.x...x.")[i % 2], 66)
        if i == 0: CRASH(b); FXB.add(b, 0, "impact", 2)
        if i == 3: fx(b, 0, ICE, 1.5, 70)                              # 白い島が浮かぶグラスの氷
        if i == 7: hook(b, 3, 70)
    elif n == "フック2":
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4], t=NO, c=NO)); bl(b, BB[i % 4]); hook(b, i, 76)
        chord(TINE, b, "x-------x-------", 64); snap(b)
        if last: put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c=NO)); FXB.add(b, 2, "down", 2)
    elif n in ("静か1", "静か2"):                                      # 静か: ドラムなし。指を鳴らす音と、ピアノ・電子ピアノ。音の種類を減らす（音量は下げない）
        snap(b, (4, 12), (76, 70)); piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 60)
        chord(TINE, b, ("x-------..x-----", "x-----x-------..")[i % 2], 64); bl(b, "X-------x-------")
        if n == "静か1" and S.chords[b] == "Amaj7": chord(VOX, b, "o---------------", 62)          # 透明な火
        if n == "静か1" and i == 0: fx(b, 0, KNOCK, 0.5, 92)                                       # 小さなグラスが置かれる
        if n == "静か2" and i == 1: fx(b, 0, ICE, 1.5, 96)                                         # 「からんと なる」
        if n == "静か2": arp(b, i, SL)
        if last:
            put_bar(D, b, dict(k="X.......X.......", s="....o...X.ooXoXX", h=NO, t=NO, c=NO)); FXB.add(b, 0, "riser", 4)
    elif n == "早口":                                                  # 早口: ベースが前に出て、ギターは短く切る。「じゅう」で鉄板の音
        put_bar(D, b, dict(k=("X......x..X.....", "X..x...x..X..x..")[i % 2], s=SB[i % 4], h=("x.xox.xox.xox.xo", "x.xox.xox.xoxOxo")[i % 2], t=NO, c=NO))
        bl(b, ("X--x-o-x--x--o-x", "X--x-o-x-ox--o-a")[i % 2]); sub(b, "x---------------")
        clean(b, ("D-..D-.uD-..D-..", "D-..D-..D-.uD-..")[i % 2], fe=16, st=SR); chord(TINE, b, ("....x.......x...", "....x.....x.x...")[i % 2], 64)
        if i == 8: fx(b, 0, SIZ, 2.4, 96)                                                          # 「じゅうと なる」
        if i in (3, 7): chord(PADS, b, "o---------------", 60)
        if last: put_bar(D, b, FILL); FXB.add(b, 2, "down", 2)
    elif n == "A":                                                     # A: 小節のまん中から入る歌。電子ピアノの和音と指弾きのベース、ハイハットはそっと
        put_bar(D, b, dict(k=KB[i % 4], s=("........X.......", "........X......o")[i % 2], h=HB[i % 4], t=NO, c=NO))
        bl(b, BB[i % 4]); piano(b, ((0, 6), (6, 10)), 54); chord(TINE, b, ("x-----x---x-----", "x---------x-x---")[i % 2], 64)
        if i % 3 == 2: hook(b, i, 64)
        clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2])
        if last: put_bar(D, b, FILL); FXB.add(b, 0, "riser", 4)
    elif n == "A終わり":                                                # 終わり: 歌のあとに全員で1打して止まる
        if not last:
            put_bar(D, b, dict(k=KB[i % 4], s=("........X.......", "........X......o")[i % 2], h=HB[i % 4], t=NO, c=NO))
            bl(b, BB[i % 4]); piano(b, ((0, 6), (6, 10)), 54); chord(TINE, b, "x-------x-------", 64); arp(b, i)
            chord(PADS, b, "o---------------", 60)
            if i == 5: put_bar(D, b, dict(k="X.......X.......", s="....X...X.ooXoXX", h="x.x.x.x.........", t=NO, c=NO))
        else:
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
            bl(b, "X---------------"); piano(b, ((0, 16),), 68); chord(TINE, b, "x---------------", 70); clean(b, "D---------------")
            chord(PADS, b, "o---------------", 62); chord(VOX, b, "o---------------", 62); fx(b, 0.5, ICE, 1.5, 70)
FXB.write()
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
mark(HOOK, chain(RUN_LEGATO, LONG_DIM))
mark(CHOPV, lambda e: "'")
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
for tr in TINE: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.25 else "")
for tr in PADS + VOX: mark(tr, lambda e: "<")
S.fade_out = 0
S.desc = ("仮: える姉さんの曲（名前は歌詞に入れない）。眠れない辞書の形のバンド × Kawaii（92・変ニ長調・はねる16分・約4分23秒）。重音テト（3重・声にFX）。"
          "夜のお店で、すすめられた強い一杯は平気で飲みほす。でも好きなのは緑の海に白い島の一杯と、夜中の厚いお肉と甘いおやつ。"
          "指を鳴らす音と声の切れはしで始まり、全員の1打で終わる。効果音（kfbSodaFx の じゅう・からん・ことん）は自作")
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
    def tune(x):                                                       # 調声（この曲用）: サビは号令のように頭を強く、のばす音だけゆらす。早口はゆらさず切る。静かな場面は話すように
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 1: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "outro"):
            if L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 14, "bridge": 6, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.1, slash=0.3, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": 0.02, "chorus": 0.12, "bridge": -0.14, "outro": -0.16}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.08 if n_ == "B3" else 0.03 if n_ == "早口" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("B3", 8, 16, KA)], steps=2, vol=0.17)              # いちばんの山（B3 の後半）だけ、3度下の声
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 声の3つ重ね: 真ん中＝クリア（本線）・左＝ウィスパー・右＝キュート。ビブラートの速さはそろえる（うねり防止）。静かな場面は重ねを少し引っこめる
    main = js["vocals"][0]; new = []
    main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.18                # 2026-12-19 人間「声前の曲みたいにもう少しくっきりさせよう」: 夜ふかしコンパスと同じく残響を減らす
    rng = {n_: (b0 * S.beats, (b0 + L_) * S.beats, k_) for n_, b0, L_, k_ in S.scenes}
    def lay_dyn(d0):
        out = []
        for t_, g_ in d0:
            k_ = next((k for a_, b_, k in rng.values() if a_ <= t_ < b_), "")
            out.append([t_, round(g_ + (-0.15 if k_ in ("verse", "bridge", "outro") else 0.05 if k_ == "chorus" else 0.0), 3)])
        return out
    for v_, vol_, pan_, hp_ in (("whisper", 0.4, -0.32, 0.35), ("cute", 0.4, 0.32, 0.4)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_]))
        lay.update({"volume": vol_, "pan": pan_, "vibratoRate": main["vibratoRate"], "vibrato": 22, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.2,
                    "scoop": 0.08, "dynamics": lay_dyn(main["dynamics"])}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]
    js["vocalDouble"] = [{"from": a_, "to": b_, "amount": 0.05} for a_, b_, k_ in rng.values() if k_ == "chorus"]
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.3; js["grooveFeel"] = "laidback"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("patch") in ("kfbKawaiiSub",): p_["lockToKick"] = True
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
