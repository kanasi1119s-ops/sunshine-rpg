# U17-12「つまずきスター」（仮。はじめの仮の題は「へなちょこヒロイン」。2026-12-19 人間が題を変えた） — ゆにさん（ゲーム配信をしていて、ゲームがあまり得意ではない人）の曲。名前・ゲームの言葉は歌詞に入れない
# 2026-12-19 人間「kawaiiフューチャーベースでゆにさんという方の曲作りましょう。コンセプトはドジっ子かな？」→（ゆにさんのこと・名前は入れない・テトの歌入り 声3重 FX）
#   → 歌詞と曲を決める表を見せて「良い。」。見せた歌詞の「言ったのに」に小さい「っ」があったので「言いながら」に直した（人間に報告ずみ）。
# 物語: 画面のむこうで、また落ちる。流れる文字は笑いの雨。それでも「ごめんね」とは言わず胸をはる。配信のあと、くらい部屋でひとり練習している。
# 158・ヘ長調（ラスサビは半音上の変ト長調）・166小節（約4分12秒）。
#   始まり＝すべる「つるっ」、クッションに落ちる「ぽすっ」、静けさ、星の「きらん」（効果音だけ）／終わり＝もう一回すべって「きらん」で止まる。
# この曲だけのもの:
#   1) 自作の効果音 kfbSlipFx（tools/surge/slip_fx.py）: すべる・クッションに落ちる・星が出る。
#   2) 「つまずき」の芯: はずむ16分の句の途中で、1か所だけ16分が3つ連なって、つまずくように前へ出る（前奏のフック・A の「むこうで」・サビの「かずだけ」「どじな」）。
#   3) 「落ちた」「すいこまれ」で旋律が下へ落ちる。「すいこまれ」の小節は調の外の A♭（♭III）に吸いこまれる。
#   4) サビのハーフ（キックは1拍め、スネアは3拍め）の中で、3つめの句「なんて」のあとに全員が1小節だまる → 「いわない」で全員がもどる。
# 音: エレクトロのドラム・キラキラしたプラックのフック（kfbGlitterPluck・この曲の主役）・曲がって入る和音（kfbKawaiiBend）・キラキラした和音（kfbGlitterChord）・
#   2026-12-19 人間「新しいシンセでもうちょいキラキラしたのが良いかも」→ フックと和音を、一から作った新しいシンセ（tools/surge/glitter_set.py）に替えた。
#   はずむベース（kfbKawaiiPluckBass）＋サブベース・星の音（kfbKawaiiStar）・明るいリード（kfbKawaiiBrightLead・後半の間奏だけ）・パッド・ピアノ。
from kp10_lib import *
from groove_lib import Groove
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO, SHORT_STAC
import os as _os, sys as _sys, re as _re, copy as _copy
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 158

S = Song("99", "u17-12-yuni-heroine", "つまずきスター（仮）", "Stumble Star", BPM, 4, "F", "major", "ポップな Kawaii future bass（158・ヘ長調→変ト長調）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key("F", "major"); KE = Key("Gb", "major")
HOOKP = ["Fmaj9", "A7", "Dm9", "Bbm6", "Fmaj7/C", "Gm9", "Abmaj7", "C7sus4"]
A1C = ["Fmaj7", "Gm7/F", "Fmaj7", "Gm7/F", "Bbmaj7", "Am7", "Gm7", "C7sus4", "Dm9", "Dm9/C", "Bbmaj7", "A7", "Dm9", "Abmaj7", "Gm9", "C7"]
A2C = A1C[:12] + ["Gm9", "Gm7/F", "Ebmaj7", "C7"]
B1C = ["Bbmaj7", "C/Bb", "Am7", "Dm9", "Gm9", "Am7", "Bbmaj7", "C7sus4"]
B2C = ["Bbmaj7", "Bbmaj7", "Am7", "Am7", "Gm9", "Gm7/F", "Ebmaj7", "C7"]
CHO = ["Bbmaj7", "C7sus4", "Am7", "Dm9", "Gm9", "C7", "Fmaj7", "A7", "Bbmaj7", "Gm9", "C7sus4", "C7", "Bbmaj7", "C6", "Fmaj7", "C7sus4"]
CHE = ["Bmaj7", "Db7sus4", "Bbm7", "Ebm9", "Abm9", "Db7", "Gbmaj7", "Bb7", "Bmaj7", "Abm9", "Db7sus4", "Db7", "Bmaj7", "Db6", "Gbmaj7", "Gbmaj9"]
CC = ["Dm9", "Dm9", "Bbmaj7", "Bbmaj7", "Gm9", "Gm9", "A7sus4", "A7", "Dm9", "Am7", "Bbmaj7", "C/Bb", "Am7", "Dm9", "Gm9", "C7sus4"]
HOOKE = ["Gbmaj9", "Bb7", "Ebm9", "Bm6", "Gbmaj7/Db", "Abm9", "Amaj7", "Gbmaj9"]
CH = [("始まり", "intro", ["Fmaj9", "Fmaj9"]), ("前奏", "intro", HOOKP), ("A1", "verse", A1C), ("B1", "pre", B1C),
      ("サビ1", "chorus", CHO), ("間奏", "drop", HOOKP), ("A2", "verse", A2C), ("B2", "pre", B2C),
      ("サビ2", "chorus", CHO), ("間奏2", "drop", HOOKP + HOOKP[:6] + ["Abmaj7", "A7"]), ("Cメロ", "bridge", CC),
      ("落ちサビ", "bridge", CHO[:6] + ["Fmaj7", "C7sus4"]), ("登る", "build", ["Bbmaj7", "C7", "Dbmaj7", "Db7sus4"]),
      ("ラスサビ", "chorus", CHE), ("終わり", "outro", HOOKE)]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 166, S.nb
S.keep_vocal_notes = True
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.26; S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
GB, GP = Groove("bounce"), Groove("pogo")

# ================= 歌（1＝F4。テトの音域 A3〜F#5 → 3,〜1'。ラスサビは 1＝G♭4 で 3,〜1'） =================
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
# 歌は言葉のまとまりごとに置く。spec＝まとまりごとに「入る位置（16分で 0〜15）＋細かさ（s・e・d・q）」。最後の音は hold までのばす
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
                nx = groups[gi + 1][0][0]; end = nx if nx - x <= 4 else x + 2 * u          # 2026-12-19「もうちょい歌っぽく」: 言葉のまとまりの間も、短い間ならつなげて歌う
            else: end = max(hold, x + 1)
            pat[x] = "x"
            for q in range(x + 1, min(end, 16)): pat[q] = "-"
    return ("".join(pat), deg, kana)
def P(pat, deg, kana):                                                 # 手で書く型（サビ）
    assert pat.count("x") == len(deg.split()) == len(morae(kana)), (pat, deg, kana); return (pat, deg, kana)

# A: 話すような8分。1行を4小節に（2小節歌って、2小節はフックが答える）。「むこうで」は16分でつまずく。「落ちた」で下へ落ちる
SG.sing("A1", [row("がめんの むこうで", "3 5 6 5 3 2 3 5", "1e 9e", 15), row("また おちた", "6 5 3 1 5,", "0e 4q", 16), R_, R_,
               row("さんびょう まえの", "3 5 6 5 3 2 1", "1e 9e", 15), row("きめぜりふ", "2 3 5 6 5", "0e", 16), R_, R_,
               row("ここわ まかせてと", "5 6 1' 6 5 6 5 3", "1e 7e", 15), row("いいながら", "5 6 5 3 2", "0e", 16), R_, R_,
               row("かんたんな あなに", "2 3 5 3 2 1 2 3", "1e 11e", 15), row("すいこまれ", "b3 2 1 b7, b6,", "0d", 16), R_, R_])
SG.sing("A2", [row("ちずを ひらけば", "3 5 6 5 3 5 6", "2e 8e", 15), row("さかさまで", "1' 6 5 3 5", "0d", 16), R_, R_,
               row("たからばこにわ", "3 5 6 1' 6 5 6", "1e", 15), row("わな ばかり", "5 3 2 3 5", "0e 6e", 16), R_, R_,
               row("みんなが さけぶ", "3 5 6 5 6 1' 6", "2e 10e", 15), row("うしろ うしろ", "1' 1' 6 1' 1' 6", "0e 8e", 16), R_, R_,
               row("ふりむく ころにわ", "6 5 3 2 3 5 3 2", "1e 9e", 15), row("もう まにあわない", "1 2 3 2 1 6, 5, 1", "0e 4e", 16), R_, R_])
# B: 長くのぼる音。B2 は休みを多く
SG.sing("B1", [row("ながれる", "1 2 3 5", "0q", 16), row("もじわ", "6 5 6", "0q"), row("わらいの あめ", "6 5 3 5 6 1'", "0e 10q", 16), R_,
               row("やさしい", "2 3 5 6", "0q", 16), row("あめに", "1' 6 5", "0q"), row("ぬれながら", "3 5 6 5 6", "0d", 16), R_])
SG.sing("B2", [row("うまく", "3 2 3", "4e", 11), row("なれない", "5 3 2 1", "2e", 12), row("わたしの ことを", "1 2 3 5 6 5 3", "4e 12s", 15), R_,
               row("なぜか", "5 5 6", "4e", 11), row("みんなが", "1' 6 5 6", "2e", 12), row("まつ よる", "6 5 6 1'", "0q 8q", 16), R_])
# サビ（ハーフ）: 先食いで入り、「ふ」で高くのばす。「なんて」のあと1小節だまる
CH1 = [P("x---x---x---x---", "5 3 5 6", "だいじょう"), P("x-----------..x-", "1' 6", "ぶま"), P("x---x-x-x-x-----", "5 3 5 6 5", "だいけるよ"), R_,
       P("x-x-x-x-..xxx-x-", "3 5 6 5 3 3 5 6", "ころんだかずだけ"), P("x-x-x---x-------", "5 6 7 1'", "ほしがふ"), P("x---x-------....", "6 5", "える"), R_]
SG.sing("サビ1", CH1 + [P("xxx-....x-x-x-x-", "5 5 3 6 5 3 5", "どじなわたしで"), P("x-x-x-x-........", "6 5 3 2", "ごめんね"), P("x---x---x-------", "3 2 1", "なんて"), R_,
                        P("x-x-x-x-x-x-x---", "1' 1' 6 5 3 5 6", "いわないきょうも"), P("x-x-x---x-x-x---", "3 5 6 1' 6 1'", "むねをはるの"), R_, R_])
SG.sing("サビ2", CH1[:4] + [P("x-x-x---..xxx-x-", "3 5 6 3 3 5 6", "まけたかずだけ"), P("x-x-x---x-------", "5 6 7 1'", "こえがふ"), P("x---x-------....", "6 5", "える"), R_,
                            P("xxx-....x-x-x-x-", "5 5 3 6 5 3 5", "へたなわたしを"), P("x-x-x-----......", "6 5 3", "すきと"), P("x---x-------....", "2 1", "いう"), R_,
                            P("x-x-x-x-x-x-x---", "1' 1' 6 5 3 5 6", "へんなひとたち"), P("x-x-x-x-x-------", "5 6 1' 6 1'", "ありがとう"), R_, R_])
# Cメロ: 時計のように並ぶ8分。後半ほど高く
SG.sing("Cメロ", [row("ほんとわ", "6, 1 2 3", "2e", 16), row("すこし", "2 1 6,", "0q", 14), row("くやしくて", "3 2 1 6, 1", "0d", 16), R_,
                  row("はいしん おわりの", "3 3 3 2 3 5 3 2", "0e 8e", 15), row("くらい へや", "6, 1 2 1 6,", "0e 8q", 16), R_, R_,
                  row("だれにも ないしょで", "3 5 6 5 3 5 6 5", "0e 8e", 15), row("れんしゅう してる", "6 1' 6 5 6 5 3", "0e 10e", 15), R_, R_,
                  row("あしたの わたしに", "5 6 1' 6 5 6 1' 6", "0e 8e", 15), row("まけないように", "5 6 1' 1' 6 5 6", "0e", 16), R_, R_])
SG.sing("落ちサビ", CH1[:4] + [P("x-x-x-x-..xxx-x-", "3 3 2 1 2 2 3 5", "ちいさくつぶやく"), P("x-x-x---x-x-----", "6 5 3 5 6", "よるのまど"), R_, R_])
SGE.sing("ラスサビ", CH1[:4] + CH1[4:8] + [P("xxx-....x-x-x-x-", "5 5 3 6 5 3 5", "どじなわたしと"), P("x-x-x-x-........", "6 5 3 2", "ならんで"), P("x---x---x-------", "3 2 1", "わらう"), R_,
                                           P("x-x-x-x-x-x-x---", "1' 1' 6 5 3 5 6", "きみがいるから"), P("x-x-x---x-x-x---", "3 5 6 1' 6 1'", "またはじめる"), R_, R_])
assert not SG.BAD and not SGE.BAD, (SG.BAD, SGE.BAD)

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
HOOK = NEW("キラキラしたプラックのフック（主役・新しいシンセ）", "kfbGlitterPluck", 0, 0.08, PL(0.24, 2.4, 200, 0.4), humanTiming=0.15)
HOOK2 = NEW("フックの重ね（星）", "kfbKawaiiStar", -9, -0.2, PL(0.3, 3.0, 400, 0.6), humanTiming=0.0)
LEAD = NEW("明るいリード（後半の間奏）", "kfbKawaiiBrightLead", -3, 0.1, PL(0.28, 2.8, 220, 0.4), humanTiming=0.2)
CHD = [NEW(f"きらきらした和音{i + 1}（新しいシンセ）", "kfbGlitterChord", -8, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", -7, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
PADS = [NEW(f"パッド{i + 1}", "kfbKawaiiPad", -10, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
PBASS = NEW("はずむベース", "kfbKawaiiPluckBass", -4, 0.0, [], humanTiming=0.15)
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.3)
FXS = NEW("効果音（すべる・ぽすっ・きらん）", "kfbSlipFx", 0, 0.0, [{"type": "plate", "mix": 0.2, "size": 2.4, "tone": 0.0, "predelay": 10, "lowcut": 300}, {"type": "widen", "mix": 0.4}], humanTiming=0.0, keepBreak=True)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.15, pan=(-0.12, 0.0, 0.12)[i], reverb=0.3, humanTiming=0.0) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.15, pan=-0.05, reverb=0.3, humanTiming=0.0)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
_J = [0]
def vg(pat, pitch_of):
    """16マスの型を音にする。X＝強い段・x＝中の段・o＝弱い段・R/r＝1オクターブ上・-＝のばす・.＝休み"""
    assert len(pat) == 16, pat; out = []; i = 0
    while i < 16:
        c = pat[i]; L = 1
        if c in VEL:
            while i + L < 16 and pat[i + L] == "-": L += 1
            _J[0] += 1; v = VEL[c] + (_J[0] * 7 % 9 - 4) * (1 if c in "Xx" else 2)
            out.append(f"{N(pitch_of(i))}:{L * 0.25:g}%{max(30, min(120, v))}"); i += L
        else:
            while i + L < 16 and pat[i + L] not in VEL: L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)
def chord(tracks, b, pat, center):
    n = len(tracks); va = sorted(voice(S.chords[b], center, n))
    for j, t in enumerate(tracks): t.bar(b, vg(pat, lambda i, j=j: va[j]))
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def sub(b, pat, lo=29): SUB.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def pbass(b, pat, lo=36): PBASS.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def pno(b, pat, lpat=None, center=66):
    chord(KR, b, pat, center)
    if lpat: KL.bar(b, vg(lpat, lambda i: low(b, 41)))
def mv(line, key=KA, oct=4, vel=72):
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = key.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 1e-6, line
    return " ".join(t if t.startswith("R") else f"{t}%{110 if m == '!' else 46 if m == '?' else vel}" for t, m in zip(out, marks))
def ev(tr, b, at, note, L, vel): tr.ev.append((b * 4 + at, L, f"{note}:{L:g}%{vel}"))
SLIP, THUD, STAR = "C4", "D4", "E4"
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))

# フック: はずむ16分と休み。4小節めで「つまずく」（16分が3つ連なる）。1＝F4
HK = ["5:0.25 6:0.25 1':0.5 R:0.25 6:0.25 5:0.5 3:0.5 R:0.5 5:0.25 3:0.25 2:0.5",
      "3:0.25 7:0.25 #5:0.5 R:0.25 3:0.25 2:0.5 3:1 R:1",
      "6:0.25 1':0.25 3':0.5 R:0.25 1':0.25 6:0.5 5:0.5 R:0.5 6:0.25 5:0.25 3:0.5",
      "4:0.25 b6:0.25 1':0.25 b6:0.25 R:0.5 4:0.25 2:0.25 1:1 R:1",
      "5:0.25 6:0.25 1':0.5 R:0.25 6:0.25 5:0.5 3:0.25 2:0.25 1:0.5 R:1",
      "2:0.25 4:0.25 6:0.5 R:0.25 4:0.25 6:0.25 1':0.25 2':1 R:1",
      "b3':0.25 1':0.25 b6:0.5 R:0.25 b7:0.25 1':0.5 5:1 R:1",
      "1':0.25 1':0.25 1':0.25 R:0.25 4:0.5 R:0.5 5:0.25 6:0.25 b7:0.25 7:0.25 1':1"]
# 後半の間奏のリード: フックの芯をのばして歌う（音を長く・つなげて）
SOLO = ["5:0.75 6:0.25 1':1 6:0.5 5:1.5", "3:0.5 #5:0.5 7:1 2':2", "6:0.75 1':0.25 3':1 2':0.5 1':1.5", "4:0.5 b6:0.5 1':1 R:0.5 4:0.25 2:0.25 1:1",
        "5:0.75 6:0.25 1':1 3':1 2':1", "2:0.5 4:0.5 6:0.5 1':0.5 2':2", "b3':1 1':0.5 b6:0.5 b7:1 1':1", "1':0.5 7:0.5 6:0.5 5:0.5 6:2",
        "5:0.75 6:0.25 1':1 6:0.5 5:1.5", "3:0.5 #5:0.5 7:1 3':2", "6:0.75 1':0.25 3':1 2':0.5 1':1.5", "4:0.5 b6:0.5 1':1 2':1 b3':1",
        "5:0.25 6:0.25 1':0.25 3':0.25 2':1 R:0.5 1':0.5 6:1", "2:0.5 4:0.5 6:0.5 1':0.5 2':2", "b3':1 2':0.5 1':0.5 b6:2", "#5:1 7:1 2':1 3':1"]
# 答え（A の歌のない2小節）: フックの頭だけ、はじく
ANS = ["R:0.5 5:0.25 6:0.25 1':0.5 R:2.5", "R:1 6:0.25 5:0.25 3:0.5 R:2", "R:0.5 3:0.25 5:0.25 6:0.5 R:0.5 5:0.25 3:0.25 2:1 R:0.5", "R:4"]
HD8 = ("x.o.x.o.x.o.x.o.", "x.o.x.o.x.o.x.O.")
CHK = ("X......X..X.....", "X......X..X...X.")                          # サビ（ハーフ）: キックは1拍めと「ぴょん」と跳ねる2つ
CHS = ("........X.......", "........X.....o.")
CHH = ("x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.O.")

def hook_bar(b, i, oct=4, key=KA, star=False):
    HOOK.bar(b, mv(HK[i % 8], key, oct, 76))
    if star: HOOK2.bar(b, mv(HK[i % 8], key, oct + 1, 60))
def chorus_bar(b, i, big=False, key=KA):
    D.set(b, CHK[i % 2], CHS[i % 2], CHH[i % 2] if big else HD8[i % 2])
    sub(b, "X-------x-------" if i % 2 == 0 else "X-------x---x---"); pbass(b, ("X-.x..X-..x.X-.r", "X-.x..X-..x.r-x.")[i % 2])
    chord(BEND, b, "X-------o-------" if i % 2 == 0 else "X---------o-----", 64)        # 曲がって入る和音（ぐらぐら）
    chord(CHD, b, ("..x...x...x...x.", "..x...x.x.x...x.")[i % 2], 70)               # うらで刻むきらきら
    pno(b, "x-------x-------" if big else "x---------------", None, 66)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "始まり":                                                   # 効果音だけ: つるっ → ぽすっ → 静けさ → きらん
        if i == 0: ev(FXS, b, 0.0, SLIP, 0.5, 100); ev(FXS, b, 0.75, THUD, 0.5, 96)
        else: ev(FXS, b, 1.0, STAR, 2.0, 92)
    elif n == "前奏":                                                   # フックがはずむ。前半はピアノの和音だけの上、後半からドラム
        hook_bar(b, i)
        pno(b, "x-------x-------" if i < 4 else "x---------------", "x-------x-------" if i < 4 else None, 64)
        if i >= 4:
            GB.drums(D, b, i); sub(b, "X-------x-------"); pbass(b, ("X-.x..X-..x.X-..", "X-.x..X-..x.X-.r")[i % 2])
            chord(CHD, b, "..x...x...x...x.", 70)
        if i == 3: ev(FXS, b, 3.0, SLIP, 0.5, 70)                                            # つまずく小節で、小さくすべる
        if last: FXB.add(b, 2, "rev", 2); D.S[b] = "....X...X.X.XXXX"
    elif n in ("A1", "A2"):                                            # A: 歌のあいだはピアノとはずむベース。歌のない2小節はフックの頭が答える
        sing = (i % 4) < 2
        pno(b, ("x--o--x---o-x---" if sing else "o-------o-------"), "x-------x-------", 64)
        sub(b, "X-------x-------"); pbass(b, ("X-.x..X-..x.....", "X-.x..X-..x.X-.r")[i % 2] if n == "A2" or i >= 8 else "X-------x-------")
        if n == "A1" and i < 8: D.set(b, "X.....X...X.....", "....x.......x...", "..x...x...x...x.")
        else: GB.drums(D, b, i)
        if not sing: HOOK.bar(b, mv(ANS[(i % 4) - 2 + (2 if i >= 8 else 0)], KA, 4, 66))
        if n == "A1" and i == 1: ev(FXS, b, 2.5, THUD, 0.5, 56)                              # 「落ちた」のあとに小さく「ぽすっ」
        if n == "A1" and i == 13: chord(PADS, b, "o---------------", 60)                      # 「すいこまれ」: A♭ のパッドに吸いこまれる
        if n == "A2" and i == 9: ev(FXS, b, 2.5, SLIP, 0.5, 60)                               # 「うしろ うしろ」
        if last: put_bar(D, b, dict(k="X.....X.X.......", s="....X...X.X.XXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 0, "riser", 4)
    elif n in ("B1", "B2"):                                            # B: 和音がふくらんでいく。B2 は休みを多く
        chord(PADS, b, "x---------------", 62); sub(b, "X---------------" if n == "B2" and i % 2 else "X-------X-------")
        if n == "B1":
            chord(CHD, b, ("x---x---x---x---", "x---x---x-x-x-x-")[i >= 4], 68); D.set(b, "X.......X.......", "....X.......X...", "x.x.x.x.x.x.x.x.")
            pno(b, "x-------x-------", "x---------------", 64)
        else:
            pno(b, "x---------------" if i % 2 == 0 else "....x-----------", "x---------------", 64); D.set(b, "X.........X.....", "........X.......", "..x...x...x...x.")
        if i == 4: FXB.add(b, 0, "riser", 4)
        if last: put_bar(D, b, dict(k="X...............", s="....X...X.X.XXXX", h=NO, t=NO, c=NO)); FXB.add(b, 2, "rev", 2)
    elif n in ("サビ1", "サビ2", "ラスサビ"):
        k_ = KE if n == "ラスサビ" else KA; big = n != "サビ1"
        if i == 11:                                                    # 「なんて」のあと1小節: ドラムと刻みが止まり、和音とベースだけがのびて息をのむ（音量は落とさず、音の種類を減らす）
            put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c=NO)); sub(b, "X---------------"); chord(BEND, b, "X---------------", 64)
            chord(PADS, b, "x---------------", 64); pno(b, "x---------------", "x---------------", 66); ev(FXS, b, 2.0, SLIP, 0.5, 70); FXB.add(b, 2, "rev", 2)
            continue
        chorus_bar(b, i, big, k_)
        if n == "サビ2" and i % 4 == 3: chord(CHD, b, "xx.xx.xx.x.xx.x.", 70)                 # サビ2: きざんだ和音
        if n == "ラスサビ": chord(PADS, b, "o---------------", 62)
        if i in (0, 12): CRASH(b); FXB.add(b, 0, "impact", 2)
        if i == 3 or i == 7: HOOK.bar(b, mv(ANS[0] if i == 3 else ANS[2], k_, 5, 62))          # 歌のない小節に、フックが1オクターブ上で答える
        if i == 6: ev(FXS, b, 1.0, STAR, 2.0, 64)                                              # 「星がふえる」
        if i == 10: D.S[b] = "....X...X.X.XXXX"
        if last and n != "ラスサビ": put_bar(D, b, dict(k="X...............", s="....X...X.X.XXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "down", 2)
    elif n == "間奏":                                                   # フックが1オクターブ上で、星の重ねと一緒に。4つ打ち
        hook_bar(b, i, 5, KA, True); D.set(b, "X...X...X...X...", "....X.......X...", "..O...O...O...O.")
        sub(b, ("X--X--X-X--X--X-", "X--X--X-X--X--r-")[i % 2]); chord(CHD, b, ("x..x..x.x..x..x.", "x..x..x...x.x...")[i % 2], 70)
        if i == 0: CRASH(b); FXB.add(b, 0, "impact", 2); ev(FXS, b, 0.0, STAR, 2.0, 84)
        if last: put_bar(D, b, dict(k="X...............", s="....X...X.X.XXXX", h=NO, t=NO, c=NO)); FXB.add(b, 2, "rev", 2)
    elif n == "間奏2":                                                  # 前半: 明るいリードがフックをのばして歌う／後半: フックとリードが重なる
        D.set(b, ("X...X...X...X...", "X...X...X..xX...")[i % 2], "....X.......X...", "..O...O...O...O."); sub(b, ("X--X--X-X--X--X-", "X--X--X-X-x-X-r-")[i % 2])
        pbass(b, ("X-.x..X-..x.X-.r", "X-.x..X-..x.r-x.")[i % 2]); chord(BEND, b, "X-------o-------", 64)
        LEAD.bar(b, mv(SOLO[i], KA, 4, 74))
        if i >= 8: hook_bar(b, i, 5)
        if i in (0, 8): CRASH(b); FXB.add(b, 0, "impact", 2)
        if i == 7: D.S[b] = "....X...X.X.XXXX"
        if last: put_bar(D, b, dict(k="X...............", s="....X...X.X.XXXX", h=NO, t=NO, c=NO)); FXB.add(b, 0, "down", 4)
    elif n == "Cメロ":                                                  # 半分の速さのドラムとピアノから、だんだん積み上がる
        pno(b, "x-------x-------" if i < 8 else "x---x---x---x---", "x---------------" if i < 8 else "x-------x-------", 62)
        D.set(b, "X.........X.....", "........X.......", "x...x...x...x..." if i < 8 else "x.x.x.x.x.x.x.x.")      # はじめから半分の速さのドラム（いきなり小さくしない）
        sub(b, "X---------------" if i < 8 else "X-------X-------"); chord(PADS, b, "x---------------", 60 + (2 if i >= 8 else 0))
        if i < 8: pbass(b, "X-------x-------")
        if i >= 12: chord(CHD, b, "x.x.x.x.x.x.x.x.", 66)
        if i == 12: FXB.add(b, 0, "riser", 4)
        if i == 14: FXB.add(b, 0, "riser", 4)
        if last: put_bar(D, b, dict(k="X...............", s="xxxxxxxxXXXXXXXX", h=NO, t=NO, c=NO)); FXB.add(b, 2, "rev", 2)
    elif n == "落ちサビ":                                               # 声とピアノの和音だけ
        pno(b, "x---x---x---x---" if i % 2 == 0 else "x---x---x-x-x---", "x-------x-------", 64)                     # ピアノの和音を4分で（声とピアノと、うすいパッドだけ）
        chord(PADS, b, "o---------------", 60); sub(b, "x---------------")
        if i == 7: FXB.add(b, 0, "riser", 4)
    elif n == "登る":                                                   # 半音上へ: スネアが細かくなり、和音が強くなる
        sub(b, "X-------X-------"); chord(CHD, b, ("x--x--x-x--x--x-", "x-x-x-x-x-x-x-x-", "X-x-X-x-X-x-X-x-", "X-X-X-X-X-X-X-X-")[i], 69)
        D.set(b, "X...X...X...X...", ("....X.......X...", "..X...X...X...X.", "x.x.x.x.x.x.x.x.", "xxxxxxxxXXXXXXXX")[i], "x.x.x.x.x.x.x.x." if i < 3 else NO)
        if i == 0: FXB.add(b, 0, "riser", 4)
        if i == 2: FXB.add(b, 0, "riser", 4)
    elif n == "終わり":                                                 # 半音上のフック → 最後にもう一回すべって「きらん」
        if not last:
            hook_bar(b, i, 5, KE, True); D.set(b, "X...X...X...X...", "....X.......X...", "..O...O...O...O."); sub(b, "X--X--X-X--X--X-"); chord(CHD, b, "x..x..x.x..x..x.", 70)
            if i == 0: CRASH(b); FXB.add(b, 0, "impact", 2)
            if i == 6: put_bar(D, b, dict(k="X.....X.X.......", s="....X...X.X.XXXX", h="x.x.x.x.........", t=NO, c=NO)); ev(FXS, b, 3.0, SLIP, 0.5, 96)
        else:
            ev(FXS, b, 0.0, THUD, 0.5, 90); ev(FXS, b, 1.0, STAR, 2.0, 96); chord(PADS, b, "x---------------", 60)
            pno(b, "....x-----------", "....x-----------", 64)

# ================= 楽器の表情（打ちこんだ音をそのまま鳴らさない） =================
mark(HOOK, chain(RUN_LEGATO, SHORT_STAC, LONG_DIM))
mark(HOOK2, SHORT_STAC)
mark(LEAD, chain(SWELL_IN, RUN_LEGATO, LONG_DIM))
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.25 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
for tr in PADS: mark(tr, lambda e: "<")
for tr in BEND: mark(tr, lambda e: "<" if e["L"] >= 1 else "")
for tr in CHD: mark(tr, lambda e: "'" if e["L"] <= 0.5 else "")
mark(PBASS, SHORT_STAC)
FXB.write()
S.fade_out = 0
S.desc = ("仮: ゆにさん（ゲーム配信をしていて、ゲームがあまり得意ではない人）の曲（名前・ゲームの言葉は歌詞に入れない）。重音テト（キュート主体・3重）のポップな Kawaii future bass"
          "（158・ヘ長調→ラスサビは変ト長調・約4分12秒）。ころんでも「ごめんね」とは言わず胸をはる、へなちょこなヒロインの歌。"
          "すべる「つるっ」とクッションの「ぽすっ」、星の「きらん」で始まり、もう一回すべって「きらん」で終わる。効果音（kfbSlipFx）は自作")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, TETO_VOICES
path = _sys.argv[1]
if VOCAL:                                                              # 調声（この曲用）: A は話すように短く（のばす語尾だけゆらす）、B は頭をしゃくってのびやかに、
    backing(path, 0.9)                                                 #   サビは頭を強く・大きく跳ぶ音でしゃくる、Cメロは弱く、短い音はそっと
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]; on = abs(x["pos"] % 1) < 1e-6
        if k == "verse":                                               # 2026-12-19「もうちょい歌っぽく」: 短い音を弱めない・のばす音はゆらす
            if x["head"]: mk += "/"
            if L_ >= 0.75: mk += "~"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 0.75: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 0.75: mk += "~"
        elif k == "bridge":
            if L_ >= 0.75: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 12, "chorus": 16, "bridge": 10, "outro": 8, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.16, slash=0.45, vib_min_beats=0.9, vib_start=0.45, auto=0.45, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.02, "pre": 0.0, "chorus": 0.13, "bridge": -0.16}
    soft = {"落ちサビ": -0.2, "Cメロ": -0.12}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = soft.get(n_, base[k_]) + (0.05 if n_ == "ラスサビ" else 0) + (0.08 * q / L_ if n_ == "Cメロ" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    harmony(path, S, [("ラスサビ", 0, 16, KE)], steps=2, vol=0.17)            # ラスサビだけ、3度下の声
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 声の3つ重ね: 真ん中＝キュート（本線）・左＝クリア・右＝ウィスパー。ビブラートの速さはそろえる。A と Cメロ・落ちサビは重ねを引っこめる
    main = js["vocals"][0]; new = []
    main["volume"] = 0.72; main["pan"] = 0.0; main["reverb"] = 0.26
    rng = {n_: (b0 * S.beats, (b0 + L_) * S.beats, k_) for n_, b0, L_, k_ in S.scenes}
    def lay_dyn(d0):
        out = []
        for t_, g_ in d0:
            k_ = next((k for a_, b_, k in rng.values() if a_ <= t_ < b_), "")
            out.append([t_, round(g_ + (-0.15 if k_ in ("verse", "bridge") else 0.05 if k_ == "chorus" else 0.0), 3)])
        return out
    for v_, vol_, pan_, hp_ in (("clear", 0.5, -0.32, 0.9), ("whisper", 0.48, 0.32, 0.8)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_]))
        lay.update({"volume": vol_, "pan": pan_, "vibratoRate": main["vibratoRate"], "vibrato": 22, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.3,
                    "scoop": 0.08, "dynamics": lay_dyn(main["dynamics"])}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]
    js["vocalDouble"] = [{"from": a_, "to": b_, "amount": 0.12} for a_, b_, k_ in rng.values() if k_ == "chorus"]
    save(path, js)
js = load(path); drum_center(js)
GB.apply(js); js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.1; js["human"] = 0.4
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("patch") in ("kfbKawaiiSub", "kfbKawaiiPluckBass"): p_["lockToKick"] = True
    if p_.get("instrument") in ("kick", "snare", "hihat", "crash", "tom"): p_["volume"] = round(p_["volume"] * 0.8, 4)
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
