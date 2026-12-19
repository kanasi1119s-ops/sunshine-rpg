# U17-13「夜ふかしコンパス」（仮）Night Owl Compass — ゆにさん（ゲーム配信をしている人）の曲の2曲め（名前・ゲームの言葉は歌詞に入れない）
# 2026-12-19 人間「ゆにさんで、辞書を元に作って。8分音符のみにはしないで。あとギターソロ入れるのと。Bメロにカッティング入れて。」→（歌詞と表）→「良い」
#   見せた歌詞の「コップ」には小さい「っ」があったので「マグ」に直した（人間に報告する）。
# 物語: 夜中の3時、同じ坂を何度ものぼる。まちがえた数だけ道を覚え、へたくそな地図にだけ書いてある近道を、君に見せたい。
#   ころんでも笑い、ひとりで光をため、ギターソロで坂をのぼりきる。最後は窓が白くなり、夜明けに音が残って終わる。
# 眠れない辞書の形とバンド（左右のクリーンギター・指弾きのベース・ピアノ・Naked Drums）＋ Kawaii（きらきらした和音・ベルのパッド）。
# 124・ニ長調 → ラスサビで1音上のホ長調。142小節（約4分35秒）。
# 8分音符だけにしない: A は付点（d）と4分の長い音を混ぜる。B は短い言葉の8分を跳ねる。サビは4分・2分の長い音（ハーフ）と先食い。
#   「へたくそな」「ぶきような」は16分でつまずく。ギターソロは16分の駆け上がり・長い音・チョーキングで上げたまま止める。
# Bメロのカッティング: 右のクリーンギターを16分で振り、ブラッシング（x/X）を混ぜる。2拍めのウラと4拍めにアクセント、間をあける（見本の2つめの詰めた刻みにしない）。
# 始まり: 時計の「カチ、カチ」（ハイハットの小さな刻み）と、右のギターのミュートの「チャッ」だけ → ピアノ → ベース → ドラム。
# 終わり: 夜明け。ギターの高い音とピアノの高い和音をのばして、音が残って終わる。
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, copy as _copy
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 124

S = Song("99", "u17-13-yuni-compass", "夜ふかしコンパス（仮）", "Night Owl Compass", BPM, 4, "D", "major", "眠れない辞書の形 × Kawaii（124・ニ長調→ホ長調）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("D", "major"); KE = Key("E", "major")
INTRO = ["Dmaj9", "F#m7", "Gmaj7", "A/G", "Bm9", "F#m7/A", "Gmaj7", "A7sus4"]
AA = ["Dmaj7", "Dmaj7/C#", "Bm9", "Bm9/A", "Gmaj7", "F#m7", "Bm7", "Bm7/A", "Gmaj9", "Gm6", "F#m7", "B7", "Em9", "A/G", "F#m7", "A7sus4"]
BB = ["Gmaj7", "A/G", "F#m7", "Bm7", "Em9", "F#m7", "Gmaj7", "A7sus4"]
CHO = ["Gmaj7", "C7sus4", "F#m7", "Bm9", "Em9", "A7", "Dmaj7", "D7", "Gmaj7", "A6", "F#m7", "B7", "Em9", "Gm6", "Dmaj7/A", "A7sus4"]
CHO = [c if c != "C7sus4" else "A6" for c in CHO]
CHE = ["Amaj7", "B6", "G#m7", "C#m9", "F#m9", "B7", "Emaj7", "E7", "Amaj7", "B6", "G#m7", "C#7", "F#m9", "Am6", "Emaj7/B", "Emaj9"]
SOLO = ["Bm9", "Gmaj7", "A6", "F#m7", "Bm9", "Gmaj7", "Em9", "A7sus4"]
CC = ["Gmaj7", "F#m7", "Em9", "Dmaj7/F#", "Gmaj7", "A/G", "Bm9", "A7sus4"]
CH = [("始まり", "intro", ["Dmaj9", "Dmaj9"]), ("前奏", "intro", INTRO), ("A1", "verse", AA), ("B1", "pre", BB),
      ("サビ1", "chorus", CHO), ("間奏", "drop", INTRO[:4]), ("A2", "verse", AA), ("B2", "pre", BB),
      ("サビ2", "chorus", CHO), ("ギターソロ", "solo", SOLO), ("Cメロ", "bridge", CC),
      ("落ちサビ", "bridge", ["Gmaj7", "A6", "F#m7", "Bm9", "Em9", "A7", "Dmaj7", "A7sus4"]), ("登る", "build", ["Cmaj7", "B7sus4"]),
      ("ラスサビ", "chorus", CHE), ("終わり", "outro", ["Emaj9", "Emaj9", "Amaj7", "Amaj7", "Emaj9", "Emaj9"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 142, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝D4。テトの音域 A3〜F#5 → 5,〜3'。ラスサビは 1＝E4 で 4,〜2'） =================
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
# 歌は言葉のまとまりごとに置く。spec＝まとまりごとに「入る位置（16分で 0〜15）＋細かさ（s・e・d・q）」。最後の音は hold までのばす。
# 短い間（4マス以内）は切らずにつなげて歌う（2026-12-19「もうちょい歌っぽく」）
def row(text, deg, spec, hold=15):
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

# A: 付点（d）と長い音。1行を4小節に（2小節歌って、2小節はギターとピアノが答える）
SG.sing("A1", [row("とけいの はりが", "5, 1 2 3 2 1 2", "0d 10e"), row("さんじを さして", "3 3 2 1 2 3 1", "0e 8e", 16), R_, R_,
               row("まぶたの おくで", "5, 1 2 3 5 3 2", "0d 10e"), row("ほしが にじむ", "3 2 1 6, 7, 1", "0e 6d", 16), R_, R_,
               row("もうすこしだけ", "3 3 5 6 5 3 2", "1e"), row("と いいながら", "1 2 4 2 1 2", "0q 4e", 16), R_, R_,
               row("おなじ さかみちを", "5, 1 2 3 3 2 3 5", "0e 6e"), row("また のぼる", "6 5 3 5 6", "0e 6q", 16), R_, R_])
SG.sing("A2", [row("まぐの なかの", "5, 1 2 3 2 1", "1d 10e"), row("ここあわ ひえて", "3 3 2 1 2 3 1", "0e 8e", 16), R_, R_,
               row("まどの むこうで", "5, 1 2 3 5 3 2", "1d 9e"), row("とりが なく", "3 2 1 6, 7,", "0e 8q", 16), R_, R_,
               row("くやしい きもち", "3 3 5 6 5 3 2", "1e 10e"), row("まくらに うめて", "1 2 4 2 1 2 1", "0e 8e", 16), R_, R_,
               row("もういちどだけ", "5, 1 2 3 3 2 3", "1e"), row("てを のばす", "3 5 6 1' 6", "0e 6q", 16), R_, R_])
# B: 短い言葉の8分を跳ねる。くり返すたびに少し高く
SG.sing("B1", [row("ころんでも", "3 3 5 3 2", "2e", 12), row("ころんでも", "5 5 6 5 3", "2e", 12),
               row("ひざの いたみわ", "6 6 5 6 1' 6 5", "0e 8e", 16), row("よるに とける", "3 5 6 5 6 5", "0e 8d", 16),
               row("わらう こえが", "5 6 1' 1' 6 5", "0e 8e", 16), row("みみに のこる", "6 1' 2' 1' 6 5", "0e 8d", 16), R_, R_])
SG.sing("B2", [row("みんなが", "3 3 5 3", "4e", 12), row("ねむる", "5 6 5", "4e", 12),
               row("その あいだ", "6 5 6 1' 6", "0e 6q", 16), R_,
               row("ちいさな ひかりを", "5 6 1' 1' 6 5 6 5", "0e 8e", 16), row("ためていく", "6 1' 2' 1' 6", "0d", 16), R_, R_])
# サビ（ハーフ）: 4分・2分の長い音で、先食い。「覚えた」で高くのばす。「へたくそな」は16分でつまずく
def P(pat, deg, kana):
    assert pat.count("x") == len(deg.split()) == len(morae(kana)), (pat, deg, kana); return (pat, deg, kana)
L1 = [row("やりなおそう", "3 5 6 5 6 1'", "0e", 16), row("あさが", "7 6 5", "0q", 12), row("くるまで", "6 5 3 5", "0e", 16), R_]
SG.sing("サビ1", L1 + [row("まちがえた", "5 5 6 5 3", "0e", 12), row("かずだけ みちを", "3 5 6 5 3 5 6", "0e 8e", 16), row("おぼえた", "1' 2' 3' 2'", "0q", 16), R_,
                       P("xxxxx-------....", "5 5 6 5 3", "へたくそな"), row("わたしの ちずに", "3 5 6 5 3 2 3", "0e 8e", 16), row("だけ", "5 3", "0q", 16), R_,
                       row("かいてある", "2 3 5 3 2", "2e", 12), row("ちかみちを", "1 2 4 2 1", "0e", 12), row("きみに みせたい", "3 5 6 1' 6 5 6", "0e 6e", 16), R_])
SG.sing("サビ2", L1 + [row("まちがえた", "5 5 6 5 3", "0e", 12), row("かずだけ つよく", "3 5 6 5 3 5 6", "0e 8e", 16), row("なれた", "1' 2' 3'", "0q", 16), R_,
                       P("xxxxx-------....", "5 5 6 5 3", "ぶきような"), row("わたしの", "3 5 6 5", "0e", 12), row("ほはばでも", "3 2 3 5 3", "0e", 16), R_,
                       row("とどく ばしょが", "2 3 5 3 2 3", "0e 8e", 16), row("あると いまわ", "3 5 6 5 3 5", "0e 8e", 16), row("しんじてる", "6 1' 2' 1' 1'", "0e", 16), R_])
# Cメロ: 自分をほめる。1行を2小節に、後半ほど高く
SG.sing("Cメロ", [row("ほんとわ だれかに", "3 3 2 1 2 3 2 1", "0e 8e", 16), row("ほめて ほしい", "2 3 5 3 2 1", "0e 6d", 16),
                  row("でも それより", "5 5 3 2 3 5", "2e 8e", 16), row("じぶんに いいたい", "6 5 3 5 6 5 6 1'", "0e 8e", 16),
                  row("えらいね えらいね", "1' 6 5 6 1' 6 5 3", "0e 8e", 16), row("ここまで きたね", "5 6 1' 6 5 3 5", "0e 8d", 16),
                  row("ねむい めを", "3 2 1 2 3", "0e 8q", 16), row("こすりながら わらうの", "5 5 6 5 3 2 3 5 6 5", "0e 12s", 16)])
SG.sing("落ちサビ", L1 + [row("まどの すきまが", "3 3 2 1 2 3 5", "0e 8e", 16), row("しろく なる", "6 5 3 2 1", "0e 8q", 16), R_, R_])
# ラスサビ（1＝E4）: 高い所は 2'（F#5）まで
SGE.sing("ラスサビ", [row("やりなおそう", "3 5 6 5 6 1'", "0e", 16), row("なんどでも", "7 6 5 6 5", "0d", 16), R_, R_,
                      row("まちがえた", "5 5 6 5 3", "0e", 12), row("かずだけ みちを", "3 5 6 5 3 5 6", "0e 8e", 16), row("おぼえた", "6 1' 2' 1'", "0q", 16), R_,
                      P("xxxxx-------....", "5 5 6 5 3", "へたくそな"), row("わたしの ちずに", "3 5 6 5 3 2 3", "0e 8e", 16), row("だけ", "5 3", "0q", 16), R_,
                      row("かいてある", "2 3 5 3 2", "2e", 12), row("ちかみちを", "1 2 4 2 1", "0e", 12), row("きみと あるきたい", "3 5 6 1' 6 5 6 5", "0e 6e", 16), R_])
assert not SG.BAD and not SGE.BAD, (SG.BAD, SGE.BAD)

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -9, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
CHD = [NEW(f"きらきらした和音{i + 1}", "kfbKawaiiChord", -9, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
SUB = NEW("サブベース", "kfbKawaiiSub", -3, 0.0, [], humanTiming=0.3)
HOOK = S.track("ピアノ（夜のフック）", "piano", volume=0.16, pan=0.08, reverb=0.0, fx=[{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.6}, {"type": "plate", "mix": 0.24, "size": 2.8, "tone": -0.15, "predelay": 25, "lowcut": 300}])
BASS = NT.bass(S)
# 2026-12-19 人間「曲の始まりで急にピアノの音が小さくなる現象やめて欲しい。2度とやるな」: 前奏のフック（0.22）とAメロの和音（0.04）で約22dB違っていた。
#   和音のピアノを 0.2、フックを 0.16 にして、前奏→Aメロでピアノの大きさがそろうようにした
# 2026-12-19 人間「ピアノ…強弱、伸ばしも入れて」: 辞書と同じピアノ（Salamander）のまま、音を長く残す（sustain）。強弱は piano() で句ごとに付ける
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(-0.08, 0.0, 0.08)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=-0.04, reverb=0.35, sustain=1.6)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 1913), G2.Strummer(GR, S, 1914)
# ギターソロ: 2026-12-19 人間「ギターソロのあのギターの音はありえない」「まず曲にあった音源だったか？クリーン系の音が流れてるのにあのギザギザの音はありえない」
#   → 歪み（見本28のオーバードライブ）をやめ、左右のギターと同じクリーン（crystal・コーラスなし）の単音のリードにする。
#   のばす音を残し（sustain）、部屋の残響を少しだけ。エコーは使わない（人間「空間系＝残響」）
# 2026-12-19 わかったこと: distGuitar は刻み用で、1つの音を弾くと 5度とオクターブが自動で重なっていた（ソロがパワーコードになっていた）。
#   → powerChord: false で単音にし、本物のギターの録音（fsbs）を、本物のアンプを学習したモデル（マーシャル JVM のゲイン2）に通す
# 2026-12-19 人間「歪みすぎ」「余韻が少ない」→ 軽い歪み（overdrive・ampDrive 0.35）、余韻を長く（release 1.8）、広い残響（エコーは使わない）
LG = S.track("リードギター（ソロ・録音のギター＋オーバードライブ）", "distGuitar", volume=0.075, pan=0.08, di="fsbs", amp="overdrive", ampDrive=0.35, powerChord=False,
             chorus=0, humanPitch=0, noScoop=True, noRestrike=True, sustain=3.5, release=1.8, reverb=0.3,
             fx=[{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.7}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.6},
                 {"type": "plate", "mix": 0.28, "size": 3.2, "tone": -0.15, "predelay": 35, "lowcut": 300}])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.045, 0.1, 0.3), FXT("効果音の重ね2（きらめき）", 0.032, -0.15, 0.3)])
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
def clean(st, b, pat, fe=8): st.bar(b, pat, sh_open(b), feel=fe)
ARP = ("0-3-2-4---1-3-2-", "0---2-4-3-1---3-", "1-3-0---4-2-3---", "0-2-4-3---1-2-4-")   # 上下をなぞるだけにしない
def arp(b, k, st): st.arp(b, ARP[k % 4], sh_open(b))
def pn(tr, b, items):
    out = []; pos = 0
    for i, L, nm, v in items:
        assert i >= pos and i + L <= 16, items
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        out.append(f"{nm}:{L * 0.25:g}%{v}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    tr.bar(b, " ".join(out))
def piano(b, rs=((0, 8), (8, 8)), v=56, center=66):
    """右手の和音を置いてのばす。強弱（2026-12-19）: 4小節の句で、1小節めを強く入り、2〜3小節めでふくらみ、4小節めで引く。
    2つめ以降の和音は少し弱く。上の音（旋律側）を少し強く、内側を弱く。左手は1拍めを深く、3拍めに5度を小さく足して残す"""
    n, i, L, kind = S.scene_of(b); ph = i % 4; va = sorted(voice(S.chords[b], center, 3))
    arc = (3, 6, 5, 2)[ph] + (4 if i == 0 else 0)                       # 句の終わりも大きくは引かない（急に小さくしない）
    for j in range(3):
        pn(KR[j], b, [(i_, L_, N(va[j]), max(30, min(110, v + arc - 7 * k + (-6, -3, 4)[j] + (5 if k == 0 and i_ == 0 else 0)))) for k, (i_, L_) in enumerate(rs)])
    r = low(b, 43); pn(KL, b, [(0, 8, N(r), max(30, min(110, v + arc + 8))), (8, 8, N(r + 7), max(30, min(110, v + arc - 6)))])
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# 夜のフック（ピアノ）: 3連符のように跳ねず、付点と休符で「考えながら歩く」。1＝D4
HK = ["3:0.5 5:0.25 6:0.25 R:0.5 1':0.75! 6:0.25 5:0.5 3:0.5 R:0.5", "2:0.5 3:0.25 5:0.25 R:0.5 6:1.5! R:1",
      "3:0.5 5:0.25 6:0.25 R:0.5 2':0.75! 1':0.25 6:0.5 5:0.25 3:0.25 R:0.5", "5:0.75 6:0.25 3:1 2:0.5 1:1.5"]
def hook(b, k, vel=70, key=None): HOOK.bar(b, mv(HK[k % 4], key or KA, 4, vel))
# Bメロのカッティング（右のクリーン・16分で振る）: 2拍めのウラと4拍めにアクセント、休み（.）で間をあける
CUTB = ("D.xUx-d.X.xUd-.u", "X.d.xUX-.Ux.D-xu")
# ギターソロ（8小節・リードギター）: 1＝D。高い音は E5 まで（人間「リードの高音は少しだけ低め」）。チョーキングは上げたまま止める（^^@0.5）。ビブラートは使わない。スライドは「音:長さ>行き先」
# 2026-12-19 人間「ソロなに盛り上がりがないかも」→ 8小節で山を作る形に書き直した:
#   1〜2小節め＝低い所で短い句（間をあける）→ 3〜4小節め＝同じ句を4度上で → 5〜6小節め＝16分で駆け上がってチョーキング → 7小節め＝同じ音を刻んで押し上げる
#   → 8小節め＝いちばん高いチョーキングを1小節のばしたまま（上げたまま止める）。バンドも 5小節めから厚く、7小節めでスネアをつめ、8小節めの頭で全員がそろう
SOLOL = ["R:1 F#4:0.5 A4:0.5 B4:1 A4:0.5 F#4:0.5",
         "D4:0.5 E4:0.5 F#4:1.5^@0.4 R:0.5 E4:0.5 D4:0.5",
         "R:1 B4:0.5 D5:0.5 E5:1 D5:0.5 B4:0.5",
         "A4:0.5 B4:0.5 C#5:1.5^@0.4 R:0.5 B4:0.25 A4:0.25 F#4:0.5",
         "B4:0.25 C#5:0.25 D5:0.25 E5:0.25 D5:0.25 B4:0.25 A4:0.25 B4:0.25 D5:1.5^^@0.4 R:0.5",
         "E5:0.5 D5:0.25 B4:0.25 D5:0.5 B4:0.25 A4:0.25 B4:0.5 A4:0.25 F#4:0.25 A4:1",
         "B4:0.25 B4:0.25 D5:0.25 B4:0.25 D5:0.25 D5:0.25 E5:0.25 D5:0.25 E5:0.25 E5:0.25 E5:0.25 D5:0.25 E5:1",
         "D5:4^^@1.0"]
# 2026-12-19 人間「1回頭から旋律変えたソロ作ってみて」→ 一から書き直した旋律（人間が「新しいソロ・オーバードライブ」を選んだ）
#   1〜2小節め＝和音のきれいな音（C#・F#）をのばして歌うように入る → 3〜4小節め＝短い音と休符で問いと答え、下から駆け上がる
#   → 5〜6小節め＝1小節めの形を高い所で、16分で上がり下がり → 7小節め＝16分で D6 まで駆け上がる（山）
#   → 8小節め＝人間の録音の形「た・た」と上がって、一歩ずつ下りて A5 をまっすぐのばす（チョーキング・ビブラートなし）
SOLO_NEW = [
 "C#5:1.5%84 B4:0.5%72 D5:0.75%80 C#5:0.25_%70 B4:1%78",
 "F#5:1.5%86 E5:0.5%74 D5:0.5%74 B4:0.5%72 D5:1%80",
 "R:0.5 E5:0.25_%82 F#5:0.25_%76 E5:0.5%78 C#5:0.5%74 A4:1%78 R:0.5 C#5:0.5%80",
 "E5:0.75%86 C#5:0.25_%72 A4:0.5%74 F#4:0.5%72 A4:0.5%76 C#5:0.5%80 E5:1%88",
 "F#5:1.5%94 E5:0.25_%80 D5:0.25_%78 C#5:0.5%82 D5:0.5%84 E5:1%90",
 "B5:0.5%100 A5:0.25_%86 F#5:0.25_%84 D5:0.25_%84 E5:0.25_%86 F#5:0.25_%88 A5:0.25_%90 B5:1%100 R:0.25 A5:0.25_%92 F#5:0.5%94",
 " ".join(f"{n}:0.25_%{v}" for n, v in zip("G5 F#5 E5 F#5 G5 A5 B5 A5 B5 C#6 D6 C#6".split(), range(96, 120, 2))) + " D6:1%116",
 "B5:0.5_%100 C#6:0.5_%106 D6:0.5%114 C#6:0.25_%108 B5:0.25_%110 A5:2%118"]
def solo_vel(line, k):
    """ソロの強弱（2026-12-19 人間「音の出方（強弱・伸ばし）」）: 句の頭は強く、16分のつなぎは弱く、のばす音とチョーキングは中くらいから。
    8小節で、5〜6小節めがいちばん強く、7小節めで少し引いて、8小節めのチョーキングで盛り上げる"""
    lift = (-6, -4, 0, 2, 8, 6, 12, 16)[k]; out = []; first = True                  # 8小節で、だんだん強く
    for t in line.split():
        if t.startswith("R"): out.append(t); first = True; continue
        L_ = float(re.match(r"[^:]+:([0-9.]+)", t).group(1))
        v = (88 if first else 64 if L_ <= 0.25 else 76 if L_ <= 0.75 else 80) + lift + (6 if "^" in t else 0)
        if ">" in t: h, tail = t.split(">", 1); out.append(f"{h}%{min(112, v)}>{tail}")
        else: out.append(f"{t}%{min(112, v)}")
        first = False
    return " ".join(out)
import re
# ドラム（Naked Drums）
KA_ = ("X.....x...x.....", "X.......x.....x.", "X.....x...X.....", "X.......x.x.....")
SA_ = ("....X..o....X...", "....X.......X..o", "....X..o....X...", "....X...o...X.oX")
HA_ = ("x.o.x.o.x.o.x.o.", "x.o.x.o.x.oOx.o.", "x.o.x.o.x.o.x.o.", "x.o.x.o.x.o.x...")
KB = ("X.......X.x.....", "X.....x...x.....", "X.......X.x...x.", "X.....x.X.......")
SB = ("....X.......X...", "....X..o....X...", "....X.......X..o", "....X..o....X...")
HB = ("xoxoxoxoxoxoxoxo", "xoxoxoxoxoxoxOxo", "xoxoxoxoxoxoxoxo", "xoxoxoxoxoxox...")
KC = ("X.......x.x.....", "X.....x...X.....", "X.......x.x...x.", "X.....x.X.....x.")
SC_ = ("....X.......X...", "....X.......X..o", "....X.......X...", "....X...o...X.oX")
RC = ("r.r.r.r.r.r.r.r.", "r.r.r.r.r.R.r.r.", "r.r.r.r.r.r.r.r.", "r.r.R.r.r.r.r.r.")
BA = ("X-------x---o---", "X-----x---f-----", "X-------x-------", "X-----x-o---a---")
BC = ("X-x-o-x-X-x-o-x-", "X-x-x-f-X-x-o-a-", "X-x-o-x-X-x-x-x-", "X-x-o-f-X-x-a-a-")
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "始まり":                                                 # 時計の「カチ、カチ」と、右のギターのミュートの「チャッ」だけ
        D.set(b, NO, NO, "o...o...o...o..." if i == 0 else "o...o...o...o.o.")
        SR.bar(b, "x.......x.......", sh_open(b), feel=8)
    elif n == "前奏":                                                 # ピアノのフック → ベース → ドラム（楽器が1つずつ加わる）
        hook(b, i, 66 + 2 * i); D.set(b, NO, NO, "o...o...o...o...") if i < 2 else None
        if i >= 2: bl(b, BA[i % 4]); piano(b, ((0, 16),), 48)
        if i >= 4:
            D.set(b, KA_[i % 4], SA_[i % 4] if i >= 6 else "....o.......o...", HA_[i % 4]); arp(b, i, SL); sub(b, "x---------------")
        if i == 4: CRASH(b); FXB.add(b, 0, "impact", 2)
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X...X.o.oXXX", h="x.o.x.o.........", t=NO, c=NO)); FXB.add(b, 2, "down", 2)
    elif n in ("A1", "A2"):                                          # A: 左のアルペジオとピアノ。歌のない2小節はピアノとギターが答える。A2 はピアノを主に
        sing = (i % 4) < 2
        if n == "A1":
            arp(b, i, SL); piano(b, ((0, 16),) if sing else ((0, 6), (6, 10)), 54); bl(b, BA[i % 4]); sub(b, "x---------------")
            D.set(b, KA_[i % 4] if i >= 4 else "X.........x.....", "....o.......o..." if i < 8 else SA_[i % 4], HA_[i % 4])
            if not sing and i % 4 == 3: hook(b, 3, 54)
        else:
            piano(b, ((0, 6), (6, 4), (10, 6)) if sing else ((0, 16),), 58, center=68); arp(b, i, SR); bl(b, BA[(i + 1) % 4]); sub(b, "x---------------")
            D.set(b, KA_[(i + 1) % 4], SA_[i % 4], ("r.r.r.r.r.r.r.r.", "r.r.r.r.r.r.R.r.")[i % 2].replace("r", "x").replace("R", "O"))
            chord(PADS, b, "o---------------", 58)
            if not sing and i % 4 == 2: hook(b, 0, 52)
        if i in (7,): put_bar(D, b, dict(k=D.K[b], s="....X.......X.oX", h=D.H[b], t=NO, c=NO))
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X...X.X.oXXX", h="x.o.x.o.........", t=NO, c=NO))
    elif n in ("B1", "B2"):                                          # B: 右のギターのカッティング＋左の長い和音。B2 はベースがすべり、休みを多く
        SR.bar(b, CUTB[i % 2], sh_open(b), feel=16)
        clean(SL, b, "D---------------" if i % 2 == 0 else "D-------d-------", fe=8)
        D.set(b, KB[i % 4], SB[i % 4], HB[i % 4]); piano(b, ((0, 8), (8, 8)), 50); chord(PADS, b, "o---------------", 60)
        bl(b, BC[i % 4] if n == "B1" else ("X-------X-----o-", "X-----x-------a-")[i % 2]); sub(b, "X---------------")
        if i == 4: FXB.add(b, 0, "riser", 4)
        if i >= 6:
            put_bar(D, b, dict(k="X.......X.......", s=("....X...X.X.X.X.", "x.x.x.x.XXXXXXXX")[i - 6], h=NO, t=NO, c=NO))
            chord(CHD, b, ("x---------------", "X-------x-x-x-x-")[i - 6], 66)
    elif n in ("サビ1", "サビ2", "ラスサビ"):                         # サビ: ライドで刻む8ビート。左右のかき鳴らし・きらきらした和音
        key = KE if n == "ラスサビ" else KA
        put_bar(D, b, dict(k=KC[i % 4], s=SC_[i % 4], h=NO, t="..........3.4..." if i % 8 == 7 else NO, c=("c" + RC[i % 4][1:]) if i % 8 == 0 else RC[i % 4]))
        clean(SL, b, ("D-D-D-DuD-D-D-Du", "D---D--uD-D-D-Du", "D-D-D-DuD---D--u", "D-D-D-DuD-D-DuDu")[i % 4], fe=16)
        clean(SR, b, ("D-------D---d--u", "D---d--uD-------", "D-------D--ud--u", "D---d---D--ud--u")[i % 4], fe=16)
        bl(b, BC[i % 4]); sub(b, "X---------------"); piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 50)
        chord(CHD, b, ("X-------x-------", "o-----x-o-------", "X--x--x-x--x--x-", "x-------o-----x-")[i % 4], 68)
        if n != "サビ1": chord(PADS, b, "o---------------", 62)
        if n == "サビ2" and i % 4 == 2: chord(CHD, b, "xx.xx.xx.x.xx.x.", 68)
        if i % 4 == 3: HOOK.bar(b, mv("R:2 5:0.25! 6:0.25 R:0.25 1':0.25 6:1", key, 4, 60))           # 息つぎで、ピアノが小さく答える
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last and n != "ラスサビ": put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.oXXX", h=NO, t="..........12.3.4", c=NO))
        if n == "ラスサビ" and last: put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
    elif n == "間奏":                                                 # 一息: ピアノのフックに、右のギターが短く答える
        hook(b, i, 70); arp(b, i, SR); bl(b, BA[i % 4]); sub(b, "x---------------")
        D.set(b, KA_[i % 4], SA_[i % 4], HA_[i % 4])
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X...X.X.oXXX", h="x.o.x.o.........", t=NO, c=NO))
    elif n == "ギターソロ":                                           # 坂をのぼりきる: リードギター。左右はかき鳴らし、ドラムは前へ進む
        LG.bar(b, SOLO_NEW[i]); piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 52)      # ピアノはソロの下でも和音を残す（急に消さない）
        big = i >= 4
        clean(SL, b, "D-D-D-DuD-D-D-Du" if big else "D---D--uD---D--u", fe=16); clean(SR, b, ("D-D-D-DuD-D-D-Du" if big else ("D-------D---d--u", "D---d--uD-D-d--u")[i % 2]) if i < 7 else "D---------------", fe=16)
        bl(b, BC[i % 4] if big else BA[i % 4]); sub(b, "X---------------"); chord(PADS, b, "o---------------", 60 + (3 if big else 0))
        if i < 4: put_bar(D, b, dict(k=("X.......X.x.....", "X.....x...x.....")[i % 2], s=("....X.......X...", "....X..o....X..o")[i % 2], h=NO, t=NO, c=("c" + RC[0][1:]) if i == 0 else RC[i % 4]))
        elif i < 6: put_bar(D, b, dict(k=("X.....x.X.x.....", "X.....x.X.....x.")[i % 2], s="....X.......X...", h=NO, t=NO, c=("c" + "r.R.r.R.r.R.r.R."[1:]) if i == 4 else "r.R.r.R.r.R.r.R."))
        elif i == 6: put_bar(D, b, dict(k="X.X.X.X.X.X.X.X.", s="....X...X.X.XXXX", h=NO, t="........11223344", c="r.r.r.r........."))     # 7小節め: つめて押し上げる
        else: put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))                            # 8小節め: 頭で全員がそろって、のばす
        if i >= 4: chord(CHD, b, ("X--x--x-x--x--x-", "X--x--x-x--x--x-", "X-x-X-x-X-x-X-x-", "X---------------")[i - 4], 68)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if i == 4: FXB.add(b, 0, "impact", 2)
        if i == 6: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 2, "down", 2)
    elif n == "Cメロ":                                                # 自分をほめる: ハーフのドラムとピアノから積み上げる
        piano(b, ((0, 16),) if i < 4 else ((0, 8), (8, 8)), 56 + i)
        D.set(b, "X.........x.....", "........X.......", "x...x...x...x..." if i < 4 else "x.x.x.x.x.x.x.x.")
        bl(b, "X---------------" if i < 4 else "X-------x-------"); sub(b, "x---------------")
        if i >= 2: arp(b, i, SL)
        if i >= 4: chord(PADS, b, "x---------------", 60); arp(b, i + 1, SR)
        if i == 4: FXB.add(b, 0, "riser", 4)
        if last: put_bar(D, b, dict(k="X...............", s="....x.x.X.X.XXXX", h=NO, t=NO, c=NO))
    elif n == "落ちサビ":                                             # 声とピアノと、ギターの高い音だけ（楽器を減らす。音量は落とさない）
        piano(b, ((0, 8), (8, 8)) if i % 2 == 0 else ((0, 4), (4, 4), (8, 8)), 60, center=68)
        SR.arp(b, ("0-------3-------", "----2-------4---")[i % 2], sh_open(b)); chord(PADS, b, "o---------------", 58)
        if i == 7: FXB.add(b, 0, "riser", 4); D.set(b, NO, "........o.o.x.xX", NO)
    elif n == "登る":                                                 # 1音上へ: スネアが細かくなる
        D.set(b, "X...X...X...X...", ("..X...X...X...X.", "xxxxxxxxXXXXXXXX")[i], NO)
        bl(b, "X-x-x-x-x-x-x-x-"); clean(SL, b, "D-D-D-D-D-D-D-D-", fe=16); chord(CHD, b, ("x--x--x-x--x--x-", "X--X--X-X--X--X-")[i], 68); piano(b, ((0, 8), (8, 8)), 54)
    elif n == "終わり":                                               # 夜明け: フックを1音上で、だんだん楽器が抜け、ギターの高い音とピアノの和音が残る
        if i < 4:
            hook(b, i, 64 - 3 * i, KE); arp(b, i, SR); piano(b, ((0, 16),), 52 - 2 * i, center=70)
            if i < 2: D.set(b, "X.......x.......", "....o.......o...", RC[i].replace("r", "x").replace("R", "O")); bl(b, "X---------------")
        elif i == 4:
            piano(b, ((0, 16),), 50, center=74); SR.arp(b, "0---2---4-------", sh_open(b)); chord(PADS, b, "x---------------", 56)
        else:
            pn(KR[0], b, [(0, 16, N(sorted(voice(S.chords[b], 78, 3))[-1]), 48)])
FXB.write()
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（打ちこんだ音をそのまま鳴らさない）
mark(HOOK, chain(RUN_LEGATO, LONG_DIM))
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 2 else "_" if e["L"] >= 1 else "")          # 長い音は伸ばしながら小さく、中くらいの音は次へつなげる
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "_")
mark(LG, RUN_LEGATO)                                   # ソロは「伸ばしながら小さく」をつけない（余韻を残す）
for tr in PADS: mark(tr, lambda e: "<")
for tr in CHD: mark(tr, lambda e: "'" if e["L"] <= 0.5 else "")
S.fade_out = 0
S.desc = ("仮: ゆにさん（ゲーム配信をしている人）の曲の2曲め（名前・ゲームの言葉は歌詞に入れない）。眠れない辞書の形とバンド × Kawaii。124・ニ長調（ラスサビはホ長調）・約4分35秒。"
          "夜中の3時、同じ坂を何度ものぼり、まちがえた数だけ道を覚える。時計の音で始まり、Bメロは右のギターのカッティング、サビのあとにギターソロ、夜明けに音が残って終わる。"
          "ピアノは Salamander Grand Piano（Alexander Holm）。")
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
    def tune(x):                                                       # 調声（この曲用）: A は小さく語るが、のばす音はゆらす。B は頭をしゃくる。サビは大きく跳ぶ音を強く、長い音をゆらす。Cメロは弱く
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":
            if x["head"]: mk += "/"
            if L_ >= 0.75: mk += "~"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 0.75: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "/"
            if up and x["midi"] >= x["prev"] + 5: mk += "!"
            if L_ >= 0.75: mk += "~"
        elif k == "bridge":
            if L_ >= 0.75: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 16, "bridge": 10, "outro": 4, "intro": 0, "drop": 0, "build": 0, "solo": 0},
                 scoop=0.16, slash=0.45, vib_min_beats=0.9, vib_start=0.45, auto=0.45, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": 0.0, "chorus": 0.12, "bridge": -0.12}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.05 if n_ == "ラスサビ" else 0) + (0.08 * q / L_ if n_ == "Cメロ" else 0) + (-0.06 if n_ == "落ちサビ" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("ラスサビ", 0, 16, KE)], steps=2, vol=0.16)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 声の3つ重ね: 真ん中＝クリア（本線）・左＝ウィスパー・右＝キュート。A・Cメロ・落ちサビは重ねを少し引っこめる
    main = js["vocals"][0]; new = []
    main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.18                # 2026-12-19 人間「歌声もう少しだけぼやけてる感じを無くして」: 残響を減らす
    rng = {n_: (b0 * S.beats, (b0 + L_) * S.beats, k_) for n_, b0, L_, k_ in S.scenes}
    def lay_dyn(d0):
        out = []
        for t_, g_ in d0:
            k_ = next((k for a_, b_, k in rng.values() if a_ <= t_ < b_), "")
            out.append([t_, round(g_ + (-0.15 if k_ in ("verse", "bridge") else 0.05 if k_ == "chorus" else 0.0), 3)])
        return out
    for v_, vol_, pan_, hp_ in (("whisper", 0.4, -0.3, 0.35), ("cute", 0.4, 0.3, 0.4)):            # 重ねは小さく、音程のずれも小さく（ぼやけ防止）
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_]))
        lay.update({"volume": vol_, "pan": pan_, "vibratoRate": main["vibratoRate"], "vibrato": 22, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.2,
                    "scoop": 0.08, "dynamics": lay_dyn(main["dynamics"])}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]
    js["vocalDouble"] = [{"from": a_, "to": b_, "amount": 0.05} for a_, b_, k_ in rng.values() if k_ == "chorus"]
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.1; js["grooveFeel"] = "laidback"; js["human"] = 0.45; js["lockToKick"] = True; js["autoScoop"] = False
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("patch") in ("kfbKawaiiSub",): p_["lockToKick"] = True
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
