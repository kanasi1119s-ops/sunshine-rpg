# U17-08「種火のゆくえ」（仮）Where the Ember Goes — NIKKE のインヘルト（ハラン）の曲（名前・ゲームの言葉は歌詞に入れない）。
# 2026-12-18 人間「次、インヘルノ部隊」→（インヘルトのこと）1人1曲・メティスと同じ →（歌詞と表）→「辞書と同じ感じだけど、8分音符以外も使い、強弱も入れて」→「おk」
#   歌詞の直し: 見せた歌詞の「にぎったままの」に「っ」が入っていたので「にぎりしめた」に直した（報告ずみ）
# 物語: 仲間に置き去りにされた「魔女」が、2人の後輩を育て、最後は空の上の敵へ向かう。芽（後輩と指揮官）に明日を託す。
# 眠れない辞書の形とバンド（左右のクリーンギター・指弾きのベース・ピアノ・素直な生ドラム）＋ Kawaii（ベルのフック・きらきらした和音・声のようなリード・パッド）。
# 112・変ホ長調 → ラスサビで半音上のホ長調。116小節（約4分8秒）。
# 8分音符だけにしない: 付点（ためて落とす）・16分の食い込み・4分と2分の長い音・Cメロは3連符。1音ずつ強い弱い・のばしながら小さく・ふくらませて入る。
# この曲だけの音（自作 kfbRavenFx）: 黒い鳥が飛び立つ羽音（始まり）・鎌をふる「ひゅっ」（Cメロと登る）・遠ざかる羽音（終わり）
# 始まり: 羽音 → 左のクリーンギターだけ → 全員。終わり: 「笑いなさい」を声だけで → 羽音が遠ざかる → ベルのフックで閉じる。
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, copy as _copy
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 112

S = Song("99", "u17-08-harran-ember", "種火のゆくえ（仮）", "Where the Ember Goes", BPM, 4, "Eb", "major", "眠れない辞書の形 × Kawaii（112・変ホ長調→ホ長調）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("Eb", "major"); KE = Key("E", "major")
INTRO = ["Ebmaj9", "Bb/D", "Cm9", "Abmaj7", "Fm9", "Gm7", "Abmaj7", "Bb7sus4"]
AA = ["Ebmaj9", "Gm7", "Abmaj7", "Bb/D", "Cm9", "Gm7", "Abmaj7", "Bbsus4"]
BB = ["Fm9", "Gm7", "Abmaj7", "Bb7sus4"]
CHO = ["Abmaj7", "Bb/Ab", "Gm7", "C7", "Fm9", "Dbmaj7", "Ebmaj9/G", "Bb7sus4"]            # 6小節め: 調の外の Db（遠くの空）
CC = ["Cm9", "Gbmaj7", "Abm9", "Ebmaj9/G", "Cm9", "Gbmaj7", "Dbmaj7", "Bb7sus4"]         # Cメロ: 同じ主音の短調から借りた和音（赤い空）
CHE = ["Amaj7", "B/A", "G#m7", "C#7", "F#m9", "Dmaj7", "Emaj9/G#", "B7sus4"]
CH = [("前奏", "intro", ["Ebmaj9", "Ebmaj9"] + INTRO + ["Fm9", "Bb7sus4"]), ("A1", "verse", AA), ("B1", "pre", BB), ("サビ1", "chorus", CHO),
      ("間奏", "drop", INTRO + ["Ebmaj9", "Bb/D", "Cm9", "Bb7sus4"]), ("A2", "verse", AA), ("B2", "pre", BB), ("サビ2", "chorus", CHO),
      ("間奏2", "drop", INTRO), ("Cメロ", "pre", CC), ("落ち", "bridge", CHO), ("登る", "build", ["Fm9", "Gm7", "Abmaj7", "B7"]),
      ("ラスサビ", "chorus", CHE + ["F#m9", "Dmaj7", "Emaj9/G#", "B7sus4"]), ("後奏", "outro", ["Emaj9", "B/D#", "C#m9", "Amaj7", "F#m9", "G#m7", "Amaj7", "Bsus4"]),
      ("終わり", "outro", ["Amaj7", "Emaj9", "Emaj9", "Emaj9"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 116, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝Eb4。テトの音域 A3〜F#5 → 5,〜2'） =================
# 歌わせる文字: 助詞の「は」「へ」は、発音どおり「わ」「え」と書く
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); SGE = Singer(S, KE, V, LY, oct=4); R_ = ("R", "", "")
class _Flow:
    """歌詞を、旋律の休み（0.45拍以上）で区切り直して渡す"""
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
# 歌は言葉のまとまり（空白で区切る）ごとに置く（2026-12-18 の決まり）。spec は、まとまりごとに「入る位置（16分で 0〜15）＋細かさ（s＝16分・e＝8分・d＝付点8分・q＝4分）」。
#   最後の音は hold までのばし、そのあとが息つぎ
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
def sing_raw(name, rows, key=KA):
    """3連符の歌（16分の型に入らないもの）: 旋律をそのまま書く。rows＝[(旋律, かな)]"""
    if name not in SC: return
    bars = S.sc(name); assert len(bars) == len(rows), name; ml = []
    for b, (m, ly) in zip(bars, rows):
        mm = key.mel(m, oct=4); assert abs(sum(float(t.split(":")[1]) for t in mm.split()) - 4) < 0.01, m
        assert sum(1 for t in mm.split() if not t.startswith("R")) == len(morae(ly)), (m, ly); ml.append(mm); V.bar(b, mm)
    SG.LY.flow(bars, ml, "".join(ly for _, ly in rows), name)

SG.sing("A1", [row("おきざりの おかで", "5, 1 1 2 3 2 1 2", "2e 11s"), row("めを さました", "3 2 2 1 7, 1", "0q 8e", 15),
               row("こわれた むねに", "5, 1 1 2 3 4 3", "2e 10s"), row("かぜが とおる", "2 3 2 1 2 1", "0d 9e", 15),
               row("かえらぬ あいずを", "5, 1 2 3 5 4 3 2", "2e 10s"), row("にぎりしめた", "3 4 3 2 1 2", "0e"),
               row("つめたい ゆびを", "6, 1 2 3 5 6 5", "2e 10s", 15), row("ひとつずつ ほどいた", "4 3 2 1 2 3 2 1 1", "0s 6e", 15)])
SG.sing("B1", [row("なくのわ", "3 4 5 6", "4e"), row("あとに しよう", "1' 7 6 5 6 5", "0e 7d", 15),
               row("くろい はねの あんないで", "3 3 4 5 5 6 5 5 6 1' 7", "0s 3s 7s", 13), row("よるを こえてく", "5 6 1' 2' 1' 7 6", "0e 6e", 15)])
def chorus(second=False):
    return [row("おおきな かまで", "5 6 1' 2' 1' 7 1'", "0d 12s", 15), row("やみを はらえば", "2' 1' 6 5 6 1' 6", "0e 6e"),
            row("ちいさな めが ふたつ みつ", "3 4 5 6 5 6 5 6 5 1' 7", "0s 4s 7e 12s", 15) if second else row("ちいさな めが ひとつ", "3 4 5 6 5 6 5 3 2", "0s 5e 10e", 15),
            row("せを のばす", "6 5 3 5 6", "0e 6q", 15) if second else row("かおを だす", "6 5 3 5 3", "0e 6q", 15),
            row("わたしわ まじょで", "6 6 5 4 5 6 1'", "0e 8s"), row("かまわないから", "1' 6 4 2 4 2 1", "0e"),
            row("きみたちわ あすを", "5 5 6 5 3 2 3 5", "0s 6e"), row("わらいなさい", "5 4 3 2 3 2", "0e", 15)]
SG.sing("サビ1", chorus()); SG.sing("サビ2", chorus(True))
SG.sing("A2", [row("うつむく こにわ", "1 1 2 3 2 1 7,", "2e 10s"), row("すきを みつけてと", "2 3 5 3 2 1 2 1", "0e 6s"),
               row("ふるえる こにわ", "5, 1 1 2 3 4 3", "2e 10s"), row("わらいかたを", "2 3 2 1 2 1", "0d", 15),
               row("おしえた ことわ", "3 3 4 5 6 5 3", "2e 10s"), row("まほうじゃなくて", "4 3 2 3 4 3 2", "0e"),
               row("となりで あるいた", "1 2 3 5 6 5 3 2", "2s 8e", 15), row("それだけ", "3 2 1 1", "0q", 15)])
SG.sing("B2", [row("きみの てわ", "3 4 5 6 5", "4e 10e"), row("あたたかいね", "1' 7 6 5 6 5", "0d", 15),
               row("めぶいた こえが", "3 3 4 5 5 6 5", "0s 6e", 13), row("わたしを よぶ", "5 6 1' 2' 1' 7", "0e 8q", 15)])
sing_raw("Cメロ", [("3:0.333 4:0.333 5:0.334 6:0.5 5:0.5 6:0.5 1':1.5", "あかいひかりが"),
                   ("b7:0.333 1':0.333 2':0.334 2':0.5 1':0.5 b7:0.5 5:0.5 b7:1", "そらをぬりつぶす"),
                   ("R:0.5 1':0.333 b7:0.333 b6:0.334 b6:0.5 b7:0.5 1':0.5 b6:0.5 1':0.5", "ほどいたじゅもんを"),
                   ("3:0.333 2:0.333 1:0.334 2:0.5 3:0.5 5:1.5 R:0.5", "むねにのせて"),
                   ("R:0.5 5:0.333 6:0.333 1':0.334 2':0.5 1':0.5 6:0.5 1':1", "さいごのほしえ"),
                   ("2':0.333 1':0.333 b7:0.334 1':1 2':2", "とどくまで"),
                   ("R:1 b7:0.333 1':0.333 2':1.334 R:1", "はねよ"),
                   ("5:0.333 6:0.333 b7:0.334 1':0.333 2':0.333 1':0.334 2':2", "もうすこしだけ")])
SG.sing("落ち", [row("めよ", "5 6", "4q", 15), row("あとわ まかせたよ", "1' 7 6 5 6 1' 6 5", "0e 6s"),
                 row("わたしの なまえわ", "3 4 5 6 5 4 3 2", "0s 6e"), row("よばなくて いい", "3 5 6 5 3 2 3", "0e 10e", 15),
                 row("けれど いつか", "4 5 6 6 5 4", "2e 9e", 15), row("かてた ひにわ", "6 1' 2' 1' 6 4", "0s 6q", 15),
                 row("めがみだと ひとこと", "5 6 1' 2' 1' 6 5 3 5", "0e 10s"), row("よんでね", "6 5 4 5", "0q", 15)])
TAIL = [row("わたしわ まじょで", "6 6 5 4 5 6 1'", "0e 8s"), row("かまわないから", "1' 6 4 2 4 2 1", "0e"),
        row("きみたちわ あすを", "5 5 6 5 3 2 3 5", "0s 6e"), row("わらいなさい", "5 4 3 2 3 2", "0e", 15)]
SGE.sing("ラスサビ", [row("おおきな かまを", "5 6 1' 2' 1' 7 1'", "0d 12s", 15), row("しずかに おろせば", "2' 1' 6 5 6 5 1' 6", "0e 8s"),
                      row("ひろい のはらに", "3 4 5 6 5 6 5", "0s 5e"), row("めが ゆれている", "6 5 3 5 6 5 3", "0e 6s", 15)] + TAIL
     + TAIL[:3] + [row("わらいなさい", "5 6 1' 2' 1' 1'", "0e", 15)])
SGE.sing("終わり", [row("わらいなさい", "5 4 3 2 3 1", "0e", 15), R_, R_, R_])
assert not SG.BAD and not SGE.BAD, (SG.BAD, SGE.BAD)

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -8, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
VOX = [NEW(f"声のパッド{i + 1}", "kfbKawaiiVoxPad", -6, (-0.25, 0.25)[i], PL(0.34, 3.4, 220, 0.7), humanTiming=0.0) for i in range(2)]
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.3)
HOOK = NEW("ベルのフック（ためて落とす）", "kfbDxBell", -1, 0.12, PL(0.3, 3.0, 250, 0.4))
PLK = [NEW(f"はじく和音{i + 1}", "kfbLivePluck", -5, (-0.3, 0.3, 0.0)[i], PL(0.26, 2.6, 200, 0.5), humanTiming=0.3) for i in range(3)]
CHD = [NEW(f"きらきらした和音{i + 1}", "kfbKawaiiChord", -8, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", -7, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.15, humanTiming=0.0) for i in range(4)]
VOXL = NEW("声のようなリード（歌への答え・間奏の羽ばたき）", "kfbLiveVox", -3, -0.12, PL(0.3, 3.0, 220, 0.4), humanTiming=0.3)
RAV = NEW("効果音（羽音・鎌）", "kfbRavenFx", -2, 0.0, [{"type": "plate", "mix": 0.18, "size": 2.4, "tone": 0.0, "predelay": 10, "lowcut": 250}], humanTiming=0.0, keepBreak=True)
BASS = NT.bass(S)
KL, KR = NT.piano(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 1781), G2.Strummer(GR, S, 1782)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき）", 0.035, -0.15, 0.3)])
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
TAKE, SCYTHE, AWAY = "C4", "D4", "E4"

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
# フック（ベル）: 付点で「ためて」から下へ落とす。4小節め は長くのばして小さくしていく。1＝Eb4（高い所で尖らないように）
HK = ["5:0.75! 6:0.25 5:0.5 3:1.5? R:0.5 1:0.5", "2:0.75! 3:0.25 2:0.5 6,:1.5? R:0.5 5,:0.5", "1:0.75! 2:0.25 3:0.5 5:0.5 6:1 R:0.5 5:0.5?", "4:1.5! 3:0.25 2:0.25 1:2?"]
def hook(b, k, key=KA, vel=72): HOOK.bar(b, mv(HK[k % 4], key, 5, vel))
# 間奏の羽ばたき（声のようなリード・3連符）
WING = ["5:0.333! 6:0.333 5:0.334 3:1.5 R:0.5 2:0.333 3:0.333 5:0.334", "6:1.5! 5:0.5 3:0.333 2:0.333 1:0.334 2:1",
        "1':0.333! 7:0.333 6:0.334 5:0.75 6:0.25 1':1 2':1?", "2':1.5! 1':0.5 6:1 5:0.5? R:0.5"]
# サビで歌に答える（声のようなリード）: 歌がのばす所のうしろだけ、3つの音で下りる
VXA = ["R:4", "R:2.5 3':0.5? 2':0.5 1':0.5!", "R:4", "R:2.5 1':0.5? 7:0.5 5:0.5!"]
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

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "前奏":                                                    # 羽音（1小節）→ 左のクリーンギターだけ（1小節）→ 全員（10小節）
        if i == 0: fx(b, 0.5, TAKE, 2, 96)
        if i == 1: arp(b, 0, SL); hook(b, 3, vel=58)
        if 2 <= i <= 9:
            hook(b, i - 2, vel=(64, 70, 74, 66, 76, 80, 84, 72)[i - 2]); arp(b, i)
            D.set(b, KA_[i % 4], SA_[i % 4] if i >= 6 else "....X.......X...", HA_[i % 4]); bl(b, BR[i % 4]); piano(b, ((0, 6), (6, 10)), 52)
            if i >= 6: clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2]); chord(PADS, b, "o---------------", 62)
            if i == 2: CRASH(b); FXB.add(b, 0, "impact", 2)
        if i == 10: D.set(b, "X.......X.......", "....X.......X...", "x.x.x.x.x.x.x.x."); bl(b, "X-------x-------"); piano(b, ((0, 16),), 50); clean(b, "D---------------")
        if i == 11: put_bar(D, b, dict(k="X.....X.........", s="....X.......XoXX", h="x.x.x.x.........", t="........1.2.3...", c=NO)); bl(b, "X-----x-o-------"); clean(b, "D-----u---------"); FXB.add(b, 2, "riser", 2)
    elif n in ("A1", "A2"):                                           # A: すき間の多い8ビート。A1 の前半はキックとハイハットだけ。A2 はピアノが歌に答える
        soft = n == "A1" and i < 4
        D.set(b, KA_[i % 4], "............o..." if soft else SA_[i % 4], HA_[i % 4].replace("O", "o") if soft else HA_[i % 4])
        bl(b, BR[i % 4]); arp(b, i, SL if i % 2 else SR); sub(b, "x---------------")
        piano(b, ((0, 16),) if soft else ((0, 6), (6, 10)), 50 if soft else 54)
        if n == "A2" and i % 2 == 1: pn(KR[0], b, [(12, 2, N(sorted(voice(S.chords[b], 76, 3))[-1]), 62), (14, 2, N(sorted(voice(S.chords[b], 74, 3))[-1]), 50)])   # ピアノのかけ合い（歌の息つぎに2つの音）
        if n == "A2": chord(PLK, b, ("......o.....o...", "....o.....o.....")[i % 2], 66)
        if i == 7: put_bar(D, b, dict(k="X.......X.......", s="....X.....X.oXXX", h="x.x.x.x.........", t=NO, c=NO))
        if n == "A2" and i == 0: fx(b, 0, TAKE, 2, 60)
    elif n in ("B1", "B2"):                                           # B: ギターの和音とライドで前へ。最後の小節で曲がって入る和音がふくらむ
        clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2]); piano(b); bl(b, BN[i % 4]); chord(PADS, b, "o---------------", 62)
        put_bar(D, b, dict(k=("X.......X.....x.", "X.....x.X.......", "X.......X..x....", "X.......X.......")[i], s="....X.......X...", h=NO, t=NO, c="r.r.R.r.r.r.R.r."))
        if n == "B2": chord(VOX, b, "o---------------", 62)
        if last:
            put_bar(D, b, dict(k="X.......X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t="..........12.3.4" if n == "B1" else "........1.2.34..", c=NO)); FXB.add(b, 2, "riser", 2)
            chord(BEND, b, "........X-------", 64)
    elif n in ("サビ1", "サビ2", "ラスサビ"):                          # サビ: 辞書の8ビート・左右のギター・ピアノ ＋ きらきらした和音・曲がって入る和音・歌への答え
        key = KE if n == "ラスサビ" else KA; thin = n == "ラスサビ" and i >= 8            # ラスサビの最後のくり返しは、少しずつ楽器を減らす
        if not thin or i < 10: D.set(b, KC[i % 4], SC_[i % 4], HC[i % 4])
        elif i == 10: D.set(b, "X.......X.......", NO, "x.x.x.x.x.x.x.x.")
        if i % 4 == 0 and not (thin and i >= 10): CRASH(b)
        if not thin or i < 11:
            clean(b, ("D-D-D-DuD-D-D-Du", "D-D-D-D-D-D-DuD-")[i % 2] if n != "サビ2" or i % 4 < 2 else "D-d-d-d-D-d-d-d-", fe=16)
            if n == "サビ2" and i % 4 >= 2: arp(b, i, SR)
            else: arp(b, i)
        bl(b, BC[i % 4] if not thin else ("X-------x-------" if i < 10 else "X---------------"));
        if not thin: sub(b, "X---------------")
        piano(b, ((0, 8), (8, 8)) if not thin else ((0, 16),), 50 if not thin else 54)
        if not thin: chord(VOX, b, "o---------------", 64); chord(CHD, b, PCH[i % 4], 69)
        if n == "サビ2" and not thin: chord(PADS, b, "o---------------", 64)
        if i % 2 == 0 and not thin: chord(BEND, b, "X-------o-------" if i % 4 == 0 else "X---------------", 64)
        if i % 4 in (1, 3) and not thin: VOXL.bar(b, mv(VXA[i % 4], key, 4, 70))
        if i == 7 and n != "ラスサビ": put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t="..........12.3.4", c=NO))
        if n == "ラスサビ" and i == 0: fx(b, 0, SCYTHE, 1, 80)
    elif n in ("間奏", "間奏2"):                                        # 間奏: 声のようなリードの羽ばたき（3連符）→ 後半はベルのフックが重なる。ライドとシンコペーション
        put_bar(D, b, dict(k=("X.....x...x.....", "X.......x.x...x.", "X.....x...x.....", "X...x.....x.x...")[i % 4], s=("....X.......X...", "....X..o....X..o")[i % 2], h=NO, t=NO,
                           c=("R.r.r.R.r.r.r.r.", "r.r.R.r.r.r.R.r.")[i % 2] if i % 4 else "c.r.r.R.r.r.r.r."))
        bl(b, BC[(i + 1) % 4]); sub(b, "X---------x-----"); piano(b, ((0, 6), (6, 10)), 52); clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2])
        VOXL.bar(b, mv(WING[i % 4], KA, 4, 74 if i < 4 else 82)); chord(CHD, b, PCH[i % 4].replace("X", "x").replace("x", "o", 1), 69)
        if i >= 4: hook(b, i, vel=60)
        if i == 0: FXB.add(b, 0, "impact", 2); fx(b, 0, TAKE, 2, 70)
        if i == 4: FXB.add(b, 0, "kira", 2); chord(BEND, b, "X---------------", 64)
        if last: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "riser", 2)
        if n == "間奏" and i >= 8: chord(PADS, b, "o---------------", 60)
    elif n == "Cメロ":                                                 # 赤い空: 半分の速さのドラム・3連符のピアノ・ライドのベル。鎌の「ひゅっ」で上がっていく
        put_bar(D, b, dict(k="X.........x....." if i % 2 == 0 else "X.....x...x.....", s="........X......." if i < 7 else "........X...XXXX", h=NO, t=NO, c="u...r...u...r..."))
        bl(b, "X-------x-------" if i % 2 == 0 else "X-----------f---"); sub(b, "X---------------"); chord(VOX, b, "o---------------", 62); chord(PADS, b, "x---------------", 62)
        va = sorted(voice(S.chords[b], 70, 3))
        for q in range(4):                                             # ピアノの3連符（右手）: 上の音から、くるりと下りる
            for k_, nt in enumerate((va[2], va[1], va[0])): KR[k_].ev.append((b * 4 + q + k_ / 3, 1 / 3, f"{N(nt)}:{1/3:.4f}%{max(30, 58 - 6 * k_ + (8 if q == 0 else 0) + 2 * i)}"))
        pn(KL, b, [(0, 16, N(low(b, 43)), 60)])
        if i in (3, 7): fx(b, 3, SCYTHE, 1, 70 + 4 * i)
        if i % 2 == 1: clean(b, "D---------------")
        if last: FXB.add(b, 2, "riser", 2)
    elif n == "落ち":                                                  # 静けさ: ピアノと歌だけ（音の種類を減らす。音量は下げない）。後半、ベルが小さくフックを思い出す
        piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 56)
        if i >= 4: hook(b, i, vel=50)
        if i == 7: D.set(b, NO, "........o.o.x.xX", NO); FXB.add(b, 2, "riser", 2)
    elif n == "登る":                                                  # 一気に登る: スネアが細かくなり、鎌の音で半音上へ
        D.set(b, ("X...X...X...X...", "X...X...X...X...", "X.X.X.X.X.X.X.X.", "X.X.X.X.X.X.X.X.")[i], ("....X.......X...", "..X...X...X...X.", "x.x.x.x.x.x.x.x.", "xxxxxxxxXXXXXXXX")[i], NO)
        bl(b, "X-x-x-x-x-x-x-x-"); clean(b, "D-D-D-D-D-D-D-D-", fe=16); chord(VOX, b, "x---------------", 64)
        chord(CHD, b, ("o--o--o-o--o--o-", "o--o--x-o--x--x-", "x--x--x-x--x--x-", "X--X--X-X--X--X-")[i], 69); piano(b, ((0, 8), (8, 8)), 50 + 4 * i)
        if i == 2: fx(b, 0, SCYTHE, 1, 84)
        if i == 3: FXB.add(b, 0, "riser", 4); fx(b, 3, SCYTHE, 1, 96)
    elif n == "後奏":                                                  # ホ長調のフックを2回。2回めは楽器が少しずつ抜けていき、最後の小節でドラムが止まる
        hook(b, i, KE, (80, 76, 72, 66, 64, 60, 56, 50)[i]); piano(b, ((0, 16),), 52); arp(b, i)
        if i < 4: chord(CHD, b, PCH[i % 4].replace("X", "x"), 69)
        if i < 7: put_bar(D, b, dict(k="X.......X.......", s=NO, h=NO, t=NO, c="r...r...r...r..."))
        if i == 0: CRASH(b)
        bl(b, "X---------------" if i < 6 else "x---------------"); chord(PADS, b, "<"[:0] + "o---------------", 58)
    elif n == "終わり":                                                 # 「笑いなさい」を声だけ → 羽音が遠ざかる → ベルのフックの最後の小節で閉じる
        if i == 1: fx(b, 0, AWAY, 3, 70)
        if i == 3: hook(b, 3, KE, 56); piano(b, ((0, 16),), 44); chord(PADS, b, "o---------------", 52)
FXB.write()
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（2026-12-17 決まり）: どの楽器も打ち込んだまま鳴らさない
mark(HOOK, chain(RUN_LEGATO, LONG_DIM))
mark(VOXL, chain(RUN_LEGATO, LONG_DIM))
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.34 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
for tr in PADS + VOX: mark(tr, lambda e: "<")
for tr in BEND: mark(tr, lambda e: "<" if e["L"] >= 1 else "")
for tr in PLK: mark(tr, lambda e: "'")
S.fade_out = 0
S.desc = ("仮: NIKKE のハラン（インヘルト）の曲（名前・ゲームの言葉は歌詞に入れない）。眠れない辞書の形とバンド × Kawaii。112・変ホ長調（ラスサビは半音上のホ長調）・約4分8秒。"
          "仲間に置き去りにされた魔女が、後輩（芽）に明日を託す。羽音で始まり、声だけの「笑いなさい」と遠ざかる羽音・ベルのフックで終わる。効果音（羽音・鎌）は自作")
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
    def tune(x):                                                       # 調声（この曲用）: A は話すように静かに、行の終わりだけゆらす。サビは頭をしゃくって長い音をゆらす。Cメロは強く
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
    harmony(path, S, [("ラスサビ", 8, 12, KE)], steps=2, vol=0.18)           # ラスサビの最後のくり返しだけ、3度下の声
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
