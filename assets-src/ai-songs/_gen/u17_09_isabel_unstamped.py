# U17-09「消印のない恋」（仮）Unstamped — NIKKE のインヘルト（イサベル）の曲（名前・ゲームの言葉は歌詞に入れない）。
# 2026-12-18 人間「次」→（歌詞と表）→「良い」
#   歌詞の直し: 見せた歌詞の「笑って」に「っ」が入っていたので「笑いながら」に直した（報告ずみ）
# 物語: 戦いに負けて帰った町で、だれにも見られなくなった子。1枚の絵はがきで胸がまた動き、閉じこめたいほどの想いになる。
#   最後は鍵を返し、とびらを開けて見送る（閉じこめる想い → 見送る想い）。
# 眠れない辞書の形とバンド（左右のクリーンギター・指弾きのベース・ピアノ・素直な生ドラム）＋ Kawaii（おもちゃのピアノのフック・きらきらした和音・パッド）。
# 136・嬰ヘ短調（サビは明るい和音へ）。137小節（約4分2秒）。
# 8分音符だけにしない: A は16分で短く切ってつぶやく・B は2分音符の長い音・サビは拍の前に食い込む入りと長い音・Cメロは倍の速さのドラムといちばん高い音を2小節。
# この曲だけの音（自作 kfbKeyFx）: 鍵が開く「カチャリ」（終わり）・鍵のゆれ・絵はがきをなでる紙の音（A2）。A2 の心臓の音はキックで鳴らす。
# 始まり: 声だけの「いとしいひと」2回 → 全員。終わり: 「カチャリ」→ 声だけの「いとしいひと」→ おもちゃのピアノの1音。
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, copy as _copy
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 136

S = Song("99", "u17-09-isabel-unstamped", "消印のない恋（仮）", "Unstamped", BPM, 4, "F#", "minor", "眠れない辞書の形 × Kawaii（136・嬰ヘ短調）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("F#", "minor")
INTRO = ["F#m9", "Dmaj7", "Bm9", "C#7sus4", "F#m9", "Dmaj7", "E6", "C#7"]
AA = ["F#m9", "C#m7", "Dmaj7", "Bm7", "F#m9", "C#m7", "Dmaj7", "C#7sus4"]
BB = ["Bm9", "C#m7", "Dmaj7", "E6", "Bm9", "C#m7", "Dmaj7", "C#7"]
CHO = ["Dmaj7", "E/D", "C#m7", "F#m9", "Bm9", "E7", "Amaj7", "C#7"]
CHOF = ["Dmaj7", "E/D", "C#m7", "F#m9", "Bm9", "E7", "Dmaj7", "F#m9"]                 # 最後のサビの終わり: 主音にもどる
CC = ["Dmaj7", "E6", "F#m9", "Amaj7/E", "Dmaj7", "E6", "C#7sus4", "C#7"]
CH = [("始まり", "intro", ["F#m9", "F#m9"]), ("前奏", "intro", INTRO + ["F#m9", "Dmaj7", "Bm9", "C#7sus4"]), ("A1", "verse", AA), ("B1", "pre", BB),
      ("サビ1", "chorus", CHO), ("間奏", "drop", INTRO + ["Bm9", "C#m7", "Dmaj7", "C#7"]), ("A2", "verse", AA), ("B2", "pre", BB), ("サビ2", "chorus", CHO),
      ("間奏2", "drop", INTRO + ["Bm9", "C#m7", "Dmaj7", "C#7"]), ("Cメロ", "pre", CC), ("落ち", "bridge", CHO), ("登る", "build", ["Bm9", "C#m7", "Dmaj7", "C#7"]),
      ("ラスサビ", "chorus", CHO + CHOF), ("後奏", "outro", INTRO + ["F#m9", "Dmaj7", "Bm9", "C#7sus4"]), ("終わり", "outro", ["F#m9", "F#m9", "Dmaj7"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 137, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝F#4。テトの音域 A3〜F#5 → 3,〜1'） =================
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

ITO = [row("いとしい ひと", "5 6 5 3 2 1", "0e 8q", 15), row("いとしい ひと", "5 6 7 1' 7 5", "0e 8q", 15)]     # 「いとしいひと」の芯（2つめは上へ）
SG.sing("始まり", ITO)
SG.sing("A1", [row("はたを おろした", "5, 1 1 2 3 2 1", "2s 8s", 12), row("かえりみち", "2 1 7, 1 1", "0e", 13),
               row("だれひとり わたしを", "3 3 2 1 2 3 4 3 2", "2s 8s", 13), row("みないまま", "1 7, 6, 7, 1", "0e", 14),
               row("ひびわれた まどに", "5, 1 1 2 3 2 1 2", "2s 9s", 13), row("うつるのわ", "3 2 1 2 3", "0d", 15),
               row("こころを なくした", "3 3 4 5 4 3 2 1", "2s 8s", 13), row("へいしの かお", "2 1 7, 1 2 1", "0e 10q", 15)])
SG.sing("B1", [row("すきな ものを", "1 2 3 3 2 3", "0q 12s", 15), row("ひとつ", "4 5 3", "0q", 15), row("みつけなさいと", "3 4 5 5 4 3 4", "0e", 15), R_,
               row("あの ひとわ", "5 5 6 7 6", "0q 8e", 15), row("わらいながら", "5 6 7 6 5 3", "0e", 15), row("いうけれど", "6 5 4 5 5", "0e", 15), R_])
def chorus(lines):
    return ITO + lines
SG.sing("サビ1", chorus([row("かぎを かけて", "3 4 5 5 4 3", "2s 6e"), row("しまいたいの", "4 3 2 1 2 1", "0e", 15),
                         row("あなたの めに", "6 6 5 4 5 6", "0s 6e", 13), row("うつる せかいわ", "7 1' 7 6 5 4 5", "0e 6s", 13),
                         row("わたしだけで", "1' 1' 7 6 5 3", "0d", 15), row("いいでしょう", "2 3 4 5 5", "0e", 15)]))
SG.sing("A2", [row("ちいさな えはがき", "5, 1 1 2 3 2 1 2", "2s 9s", 13), row("いちまい", "2 1 7, 1", "0e", 14),
               row("あおい うみの", "3 3 2 1 2 3", "2s 8s", 13), row("いろを してた", "4 3 2 1 7, 1", "0e 6e", 14),
               row("なんども よんで", "5, 1 1 2 3 2 1", "2s 8s", 13), row("なんども なでて", "1 2 3 4 3 2 1", "0s 6e", 14),
               row("とめていた むねが", "3 3 4 5 4 3 2 1", "2s 8s", 13), row("また うごく", "2 1 7, 1 1", "0q 8e", 15)])
SG.sing("B2", [row("ほかの だれかに", "1 2 3 3 2 3 4", "0e 6e", 15), R_, row("わらわないで", "5 4 3 4 5 6", "0e", 15), R_,
               row("その こえわ", "5 5 6 7 6", "0q 8e", 15), row("わたしの", "5 6 7 6", "0e", 15), row("ものだから", "6 5 4 5 5", "0e", 15), R_])
SG.sing("サビ2", chorus([row("とびらの そとわ", "3 4 5 5 4 3 2", "2s 7e"), row("あぶないの", "4 3 2 1 1", "0e", 15),
                         row("あなたの てを", "6 6 5 4 5 6", "0s 6e", 13), row("にぎる ゆびわ", "7 1' 7 6 5 4", "0e 6s", 13),
                         row("もう にどと", "1' 7 6 5 3", "0q 8e", 15), row("ほどけない", "2 3 4 5 5", "0e", 15)]))
SG.sing("Cメロ", [row("あかい そらえ", "5 6 7 1' 7 6", "0e 6e"), row("あのひとを おしあげる", "7 7 1' 7 6 5 6 7 1' 7", "0s 6s", 13),
                  row("みぎの うでが", "1' 7 6 5 4 5", "0e 6e"), row("くだけても かまわない", "5 6 7 1' 7 6 5 6 7 7", "0s 6s", 14),
                  row("とどいて", "6 7 1' 1'", "0q", 15), row("とどいて", "6 7 1' 7", "0q", 15), row("あと", "7 1'", "0q", 15), row("すこし", "1' 7 1'", "0e", 15)])
SG.sing("落ち", [row("ねえ", "5 6", "4q", 14), row("ひとめだけ あいたいな", "5 6 5 3 2 1 2 3 4 3", "0s 6s", 13),
                 row("かぎわ", "3 4 5", "4q", 15), row("あなたに かえすね", "5 4 3 2 1 2 3 1", "0s 6e", 15),
                 row("とびらを あけて", "6 6 5 4 5 6 7", "0e 8s", 13), row("いかせて あげる", "7 1' 7 6 5 4 5", "0e 8s", 14),
                 row("それが わたしの", "6 5 4 3 4 5 6", "0s 5e", 14), row("あいしかた", "5 4 3 2 1", "0e", 15)])
LAST = [row("とじこめないで", "3 4 5 5 4 3 2", "2s"), row("みおくるよ", "4 3 2 1 1", "0e", 15),
        row("あなたの めに", "6 6 5 4 5 6", "0s 6e", 13), row("うつる せかいが", "7 1' 7 6 5 4 5", "0e 6s", 13),
        row("ひかりで みちて", "1' 7 6 5 6 5 3", "0s 6e", 14)]
SG.sing("ラスサビ", chorus(LAST + [row("いますように", "2 3 4 5 4 5", "0e", 15)]) + chorus(LAST + [row("いますように", "2 3 4 3 2 1", "0e", 15)]))
SG.sing("終わり", [R_, row("いとしい ひと", "5 6 5 3 2 1", "0e 8q", 15), R_])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -8, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
VOX = [NEW(f"声のパッド{i + 1}", "kfbKawaiiVoxPad", -6, (-0.25, 0.25)[i], PL(0.34, 3.4, 220, 0.7), humanTiming=0.0) for i in range(2)]
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.3)
HOOK = NEW("おもちゃのピアノ（箱の中の宝物のフック）", "kfbKawaiiToyPiano", -1, 0.12, PL(0.3, 3.0, 250, 0.4))
PLK = [NEW(f"はじく和音{i + 1}", "kfbLivePluck", -5, (-0.3, 0.3, 0.0)[i], PL(0.26, 2.6, 200, 0.5), humanTiming=0.3) for i in range(3)]
CHD = [NEW(f"きらきらした和音{i + 1}", "kfbKawaiiChord", -8, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", -7, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.15, humanTiming=0.0) for i in range(4)]
VOXL = NEW("声のようなリード（間奏2の旋律）", "kfbLiveVox", -3, -0.12, PL(0.3, 3.0, 220, 0.4), humanTiming=0.3)
RAV = NEW("効果音（鍵・紙）", "kfbKeyFx", -2, 0.0, [{"type": "plate", "mix": 0.18, "size": 2.4, "tone": 0.0, "predelay": 10, "lowcut": 250}], humanTiming=0.0, keepBreak=True)
BASS = NT.bass(S)
KL, KR = NT.piano(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 1791), G2.Strummer(GR, S, 1792)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき）", 0.035, -0.15, 0.3)])
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
UNLOCK, JINGLE, PAPER = "C4", "D4", "E4"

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
# フック（おもちゃのピアノ）: 16分の裏から入って、くるりと回って上にのぼる（箱のふたを開ける）。4小節めは長くのばしてから小さく答える。1＝F#4
HK = ["R:0.25 1':0.25! 7:0.25 5:0.25 3:0.5 R:0.25 5:0.25? 7:0.5 1':1.5", "R:0.25 6:0.25! 5:0.25 3:0.25 1:0.5 R:0.25 3:0.25? 5:0.5 6:1.5",
      "R:0.25 4:0.25! 3:0.25 2:0.25 4:0.5 R:0.25 6:0.25? 5:0.5 4:0.5 3:1", "5:2! R:0.5 3:0.25? 4:0.25 5:0.5 R:0.5"]
def hook(b, k, vel=72): HOOK.bar(b, mv(HK[k % 4], KA, 4, vel))
# 間奏2の旋律（声のようなリード）: 長い音で上って、ゆっくり下りる
IM = ["3:0.5 4:0.5 5:1.5! 3:0.5 1:1", "2:0.5 3:0.5 4:1.5! 2:0.5 7,:1", "6:0.5 5:0.5 4:0.5 3:0.5 4:1! 6:1", "5:3! R:1"]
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


HB = ("X..x............", "X..x............", "X..x.......x....", "X..x....X..x....")       # A2 の心臓の音（どくん・どくん）
TOYA = ["R:4", "R:2 5:0.25? 6:0.25 1':0.5! 7:1", "R:4", "R:2.5 3:0.25? 4:0.25 5:1!"]   # サビの「ひと」をのばす所で、おもちゃのピアノが小さく答える
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "始まり":                                                  # 声だけ（2小節）。2小節めの終わりに、ドラムが1つ食い込む
        if i == 1: put_bar(D, b, dict(k=NO, s="............o.xX", h=NO, t=NO, c=NO))
    elif n == "前奏":                                                  # 全員がいきなり入る → フック（おもちゃのピアノ）。後半はギターのかき鳴らし
        hook(b, i, (84, 78, 74, 70, 80, 76, 72, 66, 74, 70, 66, 60)[i])
        D.set(b, KC[i % 4], SC_[i % 4], HC[i % 4]); bl(b, BC[i % 4]); sub(b, "X---------------"); piano(b, ((0, 6), (6, 10)), 54)
        clean(b, ("D-D-D-DuD-D-D-Du", "D-D-D-D-D-D-DuD-")[i % 2] if i < 8 else ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2], fe=16 if i < 8 else 8); arp(b, i)
        if i < 8: chord(CHD, b, PCH[i % 4], 69)
        if i in (0, 8): CRASH(b)
        if i == 0: FXB.add(b, 0, "impact", 2); chord(BEND, b, "X---------------", 64)
        if i >= 8: chord(PADS, b, "o---------------", 62); D.set(b, KA_[i % 4], SA_[i % 4], HA_[i % 4]); bl(b, BR[i % 4])
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X...X.o.oXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "riser", 2)
    elif n in ("A1", "A2"):                                           # A: つぶやき。A1 はすき間の多いドラム。A2 の前半はキックが心臓の音、後半から8ビート
        heart = n == "A2" and i < 4
        if heart: D.set(b, HB[i], NO, "....x.......x..." if i >= 2 else NO)
        else: D.set(b, KA_[i % 4], SA_[i % 4] if i >= 2 or n == "A2" else "....o.......o...", HA_[i % 4])
        bl(b, "X---------------" if heart else BR[i % 4]); arp(b, i, SL if i % 2 else SR); sub(b, "x---------------")
        piano(b, ((0, 16),) if heart else ((0, 6), (6, 10)), 52)
        if n == "A2" and i in (0, 4): fx(b, 0.5, PAPER, 1, 70)                # 絵はがきをなでる紙の音
        if n == "A2" and not heart: chord(PLK, b, ("......o.....o...", "....o.....o.....")[i % 2], 66)
        if i == 7: put_bar(D, b, dict(k="X.......X.......", s="....X.....X.oXXX", h="x.x.x.x.........", t=NO, c=NO))
    elif n in ("B1", "B2"):                                           # B: 長い音。ライドとハーフの重さ。B2 はピアノが同じ音を8分で刻んで迫る
        clean(b, ("D---------u-----", "D-------d-u-----")[i % 2]); bl(b, BN[i % 4]); chord(PADS, b, "o---------------", 62)
        put_bar(D, b, dict(k=("X.........x.....", "X.......x.......")[i % 2], s="........X.......", h=NO, t=NO, c="r...r...r...r..." if n == "B1" else "r.r.r.r.r.r.r.r."))
        if n == "B2":
            top = sorted(voice(S.chords[b], 74, 3))[-1]; KR[0].bar(b, " ".join(f"{N(top)}:0.5%{52 + 3 * k + 2 * i}" for k in range(8)))
            pn(KL, b, [(0, 16, N(low(b, 43)), 60)]); chord(VOX, b, "o---------------", 62)
        else: piano(b, ((0, 16),), 54)
        if last:
            put_bar(D, b, dict(k="X.......X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t="..........12.3.4" if n == "B1" else "........1.2.34..", c=NO)); FXB.add(b, 2, "riser", 2)
            chord(BEND, b, "........X-------", 64)
    elif n in ("サビ1", "サビ2", "ラスサビ"):                          # サビ: 辞書の8ビートに、拍の前に食い込むキック。おもちゃのピアノが「ひと」のあとに答える
        thin = n == "ラスサビ" and i >= 8; k8 = i % 8
        if not thin: D.set(b, ("X.......X.X....x", "X.......X......x", "X.......X.X.....", "X...X...X..X...x")[i % 4], SC_[i % 4], HC[i % 4])
        elif i < 14: put_bar(D, b, dict(k=("X.......X.......", "X.........x.....")[i % 2], s="....X.......X...", h=NO, t=NO, c="r.r.r.r.r.r.r.r."))
        if (i % 8 == 0 and not thin) or (n == "ラスサビ" and i == 8): CRASH(b)
        if not thin or i < 14:
            clean(b, ("D-D-D-DuD-D-D-Du", "D-D-D-D-D-D-DuD-")[i % 2] if (n != "サビ2" or k8 % 4 < 2) else "D-d-d-d-D-d-d-d-", fe=16)
            arp(b, i, SR)
        bl(b, BC[i % 4] if not thin else ("X-------x-------" if i < 14 else "X---------------"));
        if not thin: sub(b, "X---------------"); chord(VOX, b, "o---------------", 64); chord(CHD, b, PCH[i % 4], 69)
        piano(b, ((0, 8), (8, 8)) if not thin else ((0, 16),), 50 if not thin else 54)
        if n == "サビ2" or n == "ラスサビ" and not thin: chord(PADS, b, "o---------------", 64)
        if k8 % 2 == 0 and not thin: chord(BEND, b, "X-------o-------" if k8 % 4 == 0 else "X---------------", 64)
        if k8 == 1 and not (thin and i >= 14): HOOK.bar(b, mv(TOYA[1 if i < 8 else 3], KA, 4, 66))
        if i == 7 and n != "ラスサビ": put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t="..........12.3.4", c=NO))
    elif n in ("間奏", "間奏2"):                                        # 間奏: フックと、左右のギターのかき鳴らし・タムのグルーブ／間奏2: 声のようなリードの長い旋律
        put_bar(D, b, dict(k=("X.....x...x.....", "X.......x.x...x.")[i % 2], s=("....X.......X...", "....X..o....X..o")[i % 2], h=("x.x.x.x.x.x.x.x.", "x.x.x.xOx.x.x.x.")[i % 2] if n == "間奏" else NO,
                           t="..........3.4..." if i % 4 == 3 else NO, c=NO if n == "間奏" else ("R.r.r.R.r.r.r.r.", "r.r.R.r.r.r.R.r.")[i % 2]))
        bl(b, BC[(i + 1) % 4]); sub(b, "X---------x-----"); piano(b, ((0, 6), (6, 10)), 52); clean(b, ("D-D-D-DuD-D-D-Du", "D---d-u---u-d---")[i % 2], fe=16 if i % 2 == 0 else 8)
        if n == "間奏": hook(b, i, 74 if i < 8 else 66); chord(CHD, b, PCH[i % 4].replace("X", "x"), 69)
        else: VOXL.bar(b, mv(IM[i % 4], KA, 4, 76 if i < 4 else 84)); chord(PADS, b, "o---------------", 60)
        if i == 0: FXB.add(b, 0, "impact", 2); CRASH(b)
        if n == "間奏" and i == 4: fx(b, 0, JINGLE, 1, 66)
        if last: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "riser", 2)
    elif n == "Cメロ":                                                 # 赤い空: 倍の速さのドラム（スネアが毎拍）・ピアノの16分の駆け上がり。「とどいて」から最後まで、いちばん高い音
        D.set(b, "X.x.X.x.X.x.X.x.", "....X.......X...".replace(".", "o", 0) if i < 4 else "..X...X...X...X.", "xxxxxxxxxxxxxxxx" if i >= 4 else "x.x.x.x.x.x.x.x.")
        if i == 4: CRASH(b)
        bl(b, "X-x-x-x-X-x-x-x-"); sub(b, "X---------------"); chord(VOX, b, "o---------------", 64); clean(b, "D-D-D-D-D-D-D-D-", fe=16)
        va = sorted(voice(S.chords[b], 66, 4))
        run = [va[k % 4] + 12 * (k // 4) for k in range(8)]                 # 16分で2オクターブ駆け上がる（拍の後半）
        KR[0].bar(b, "R:2 " + " ".join(f"{N(x)}:0.25%{40 + 5 * k + (2 * i)}" for k, x in enumerate(run)))
        pn(KL, b, [(0, 8, N(low(b, 43)), 64), (8, 8, N(low(b, 43)), 58)])
        if i >= 4: chord(CHD, b, "X--X--X-X--X--X-", 69)
        if last: FXB.add(b, 2, "riser", 2)
    elif n == "落ち":                                                  # 静けさ: ギターのアルペジオとおもちゃのピアノと歌だけ（音量ではなく、楽器の数を減らす）
        arp(b, i, SL)
        if i % 2 == 1: HOOK.bar(b, mv(HK[(i // 2) % 4], KA, 4, 48))
        if i == 2: fx(b, 0, JINGLE, 1, 52)
        if i == 7: D.set(b, NO, "........o.o.x.xX", NO); FXB.add(b, 2, "riser", 2)
    elif n == "登る":                                                  # 一気に登る
        D.set(b, ("X...X...X...X...", "X...X...X...X...", "X.X.X.X.X.X.X.X.", "X.X.X.X.X.X.X.X.")[i], ("....X.......X...", "..X...X...X...X.", "x.x.x.x.x.x.x.x.", "xxxxxxxxXXXXXXXX")[i], NO)
        bl(b, "X-x-x-x-x-x-x-x-"); clean(b, "D-D-D-D-D-D-D-D-", fe=16); chord(VOX, b, "x---------------", 64)
        chord(CHD, b, ("o--o--o-o--o--o-", "o--o--x-o--x--x-", "x--x--x-x--x--x-", "X--X--X-X--X--X-")[i], 69); piano(b, ((0, 8), (8, 8)), 50 + 4 * i)
        if i == 3: FXB.add(b, 0, "riser", 4)
    elif n == "後奏":                                                  # フックをもう一度。楽器が少しずつ抜けていく（ドラム → ギター → ベース）
        hook(b, i, (76, 72, 70, 66, 64, 60, 58, 54, 52, 50, 48, 46)[i]); piano(b, ((0, 16),), 52 - i)
        if i < 6: put_bar(D, b, dict(k="X.......X.......", s="........X......." if i < 4 else NO, h=NO, t=NO, c="r...r...r...r..."))
        if i == 0: CRASH(b)
        if i < 8: arp(b, i)
        if i < 10: bl(b, "X---------------")
        if i < 4: chord(PADS, b, "o---------------", 58)
    elif n == "終わり":                                                 # 鍵が開く「カチャリ」→ 声だけの「いとしいひと」→ おもちゃのピアノの1音
        if i == 0: fx(b, 1, UNLOCK, 1, 92)
        if i == 2: HOOK.bar(b, mv("1':4?", KA, 4, 56))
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
S.desc = ("仮: NIKKE のイサベル（インヘルト）の曲（名前・ゲームの言葉は歌詞に入れない）。眠れない辞書の形とバンド × Kawaii。136・嬰ヘ短調・約4分2秒。"
          "閉じこめたいほどの想いが、最後に鍵を返して見送る想いに変わる。声だけの「いとしいひと」で始まり、鍵が開く音と声だけの「いとしいひと」で終わる。効果音（鍵・紙）は自作")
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
    def tune(x):                                                       # 調声（この曲用）: A はつぶやくように短く、ゆらさない。B は長い音をゆらす。サビは頭をしゃくって「ひと」をゆらす。Cメロはいちばん強く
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
    harmony(path, S, [("ラスサビ", 8, 16, KA)], steps=2, vol=0.18)           # ラスサビの2回めだけ、3度下の声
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
