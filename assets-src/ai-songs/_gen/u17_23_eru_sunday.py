#!/usr/bin/env python3
# U17-23「ブランク・サンデー」（仮）（もとの曲名「白紙の日曜日」・2026-12-21 カタカナに変更）Blank Sunday — える姉さんの曲 7（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-20）
# 人間「次これと辞書混ぜて姉さん曲作ろう」（これ＝曲1の曲調）→（歌詞と曲を決める表）→「良い」
# 物語: 目ざましを止めて、もう一度まくらへ。手帳の今日のところは白いまま。「今日は何もしないと決めた」。だれの頼みも聞かない日。
#   干した洗たく物・ねぐせのまま床にねころぶ・冷蔵庫の奥のプリンは「あとで」・電話が鳴っても聞こえないふり。うとうと、子どものころの休みの日。
#   とつぜん立ち上がってプリンをかかえて踊りだし、麦茶でひとり乾杯。夕焼けが部屋をそめたら、また強いわたしに戻る。でも今はもう少しこのままで。
#   （姉さんの曲で、はじめての昼の歌）
# 混ぜ方: 眠れない辞書のバンド（左右のクリーンギター・指弾きのベース・素直な生ドラム Naked・ピアノ Salamander・主役のシンセ modernLead）
#   × 曲1の芯（16分で大きく跳ぶ右手のシンセ kfbPulseGlide＝部屋に差す光のきらめき・ソウの鍵盤 kfbSawKeys）
# 124・ニ長調・はねる16分（swing16 0.3・あと乗り）。126小節（約4分4秒）。形の骨組みはくじ（tools/vt3/form_dice.py 種117 --skeleton）から、長い所を短くした。
# 始まり＝目ざまし（右手のシンセのピピピがだんだん速く高く）→ 止めて、いきなり無音。終わり＝クリーンのギターのソロで、だんだんゆっくりになって終わる（お昼寝）。
# 旋律の芯（くじ）: 3つ上がって、4つめで半音下がる（3 4 5 #4）。崩し: 句の最後を次の句の頭に食いこませる／A2 は F#5 を2小節のばす山（G5 は音域の外）／休みの入ったしゃっくり
# 和音: 辞書のような 9th・sus の響き。調の外は、静けさの Fmaj7（bIII・夢の中）と、サビ3 の Bbmaj7（bVI・ひとりの乾杯）だけ
# 声: キュート（1曲通して1種類）
# 2026-12-20 人間（十年越しの返信・午前二時のUターンで）「キュイーンはいらない」→ この曲も上がる音（riser）は使わない（目ざましは右手のシンセのピピピだけ）
# 使い方: VB_VOCAL=1 python3 assets-src/ai-songs/_gen/u17_23_eru_sunday.py 出力.json
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, random as _rnd
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 124

S = Song("99", "u17-23-eru-sunday", "ブランク・サンデー（仮）", "Blank Sunday", BPM, 4, "D", "major", "眠れない辞書のバンド × 曲1の跳ぶシンセ（124・ニ長調・はねる16分）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("D", "major")
CHS = [("始まり", "intro", ["Gmaj9", "A7sus4"]),
       ("B1", "pre", ["Gmaj9", "A/G", "F#m7", "Bm9"] * 3),
       ("半サビ", "chorus", ["Dmaj9", "A/C#", "Bm9", "Gmaj9", "Em9", "A7sus4", "Dmaj9", "F#m7", "Gmaj9", "A7sus4"]),
       ("A1", "verse", ["Dmaj9", "Bm9", "Em9", "A7sus4"] * 3),
       ("静けさ", "bridge", ["Gmaj9", "Gmaj9", "F#m7", "F#m7", "Em9", "Em9", "Fmaj7", "A7sus4"] * 2),
       ("B2", "pre", ["Gmaj9", "A/G", "F#m7", "Bm9", "Em9", "A7sus4"]),
       ("サビ1", "chorus", ["Dmaj9", "A/C#", "Bm9", "Gmaj9", "Em9", "A7sus4", "Dmaj9", "F#m7", "Gmaj9", "A7sus4"]),
       ("語り", "verse", ["Em9", "A7"] * 4),
       ("サビ2", "chorus", ["Bm9", "Gmaj9", "Dmaj9", "A/C#"] * 3),
       ("A2", "drop", ["Dmaj9", "Bm9", "Em9", "A7sus4"] * 2),
       ("サビ3", "chorus", ["Gmaj9", "A", "F#m7", "Bm9", "Gmaj9", "A", "Bbmaj7", "A7sus4"]),
       ("ラスサビ", "chorus", ["Dmaj9", "A/C#", "Bm9", "Gmaj9", "Em9", "A7sus4", "Dmaj9", "F#m7", "Gmaj9", "A7sus4", "Gmaj9", "A7sus4"]),
       ("終わり", "outro", ["Dmaj9", "Gmaj9"] * 4 + ["Dmaj9", "Dmaj9"])]
SC = [c[0] for c in CHS]
for n_, k_, c_ in CHS: S.scene(n_, len(c_), k_, c_)
assert S.nb == 126, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝D4。テトの音域 A3〜F#5） =================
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

# B1: 3小節の句（2小節歌って1小節あける）。芯＝3 4 5 #4
SG.sing("B1", [row("めざましを とめて", "3 4 5 #4 3 2 1 2", "0e 10e"), row("もういちど まくらえ", "3 3 2 1 2 3 2 1 1", "0e 9e"), R_,
               row("てちょうの きょうの", "3 4 5 #4 5 6 5", "0e 8e"), row("ところわ しろい まま", "6 5 3 2 3 2 1 2 1", "0e 8e 14s"), R_,
               row("きょうわ なにも", "5 5 6 5 3 2", "0e 8e"), row("しないと きめた", "3 4 5 #4 5 6 5", "0e 8e"), R_,
               row("えらい わたし", "1' 7 6 5 6 5", "0e 8e"), row("よく ねむる わたし", "3 3 2 1 2 3 2 1", "0e 4e 10e"), R_])
# 半サビ: 1拍早く食って入る（2句めから、前の小節の4拍目に頭を置く）
SG.sing("半サビ", [row("なにも しないを", "5 5 6 5 4 3 2", "0e 6e"), row("しよう だ", "2 1 1 5,", "0q 12q"),
                  row("れの たのみも", "6, 1 2 3 4 3", "0e 6e"), row("きかない ひ お", "3 4 5 #4 3 5", "0e 8e 12q"),
                  row("ひさまが へやを", "6 5 3 2 3 2 1", "0e 8e"), row("わたる そ", "2 3 1 5", "0q 12q"),
                  row("れだけを ながめて", "6 1' 7 6 5 6 5 3", "0e 8e"), row("いよう", "2 1 1", "0q"), R_, R_])
# A1: 低い音から6度以上跳ぶ
SG.sing("A1", [row("ほした せんたく", "5, 3 2 1 2 3 4", "0e 8e"), row("かぜに おどる", "5 4 3 2 3 1", "0e 8e"),
               row("ねぐせの まま", "5, 3 2 1 2 1", "0e 8e"), row("ゆかに ねころぶ", "1 2 3 4 3 2 1", "0e 8e"),
               row("れいぞうこの", "1 1 6 5 4 3", "0e"), row("おくの ぷりん", "3 4 5 6 5 #4", "0e 8e"),
               row("あとで たべよう", "5, 3 3 2 1 2 1", "0e 8e"), row("いまじゃない", "3 2 1 2 1", "0e"),
               row("でんわが ないても", "5, 4 3 2 1 1 2 3", "0e 8e"), row("きこえない ふり", "4 3 2 1 2 3 2", "0e 10e"),
               row("ひかりの しまを", "6, 4 5 6 5 4 3", "0e 8e"), row("ゆびで なぞる", "2 3 4 5 #4 5", "0e 8e")])
# 静けさ: 小節のまん中から入る（4小節で1句。ギターとピアノだけ）
SG.sing("静けさ", [row("うとうと", "3 3 2 2", "8e"), row("ゆめの へりで", "1 2 3 2 1 1", "0e 8e", 16), R_, R_,
                  row("こどもの", "5 5 6 5", "8e"), row("ころの やすみの ひを", "3 2 1 2 3 4 3 2 1", "0e 6e 14s"), R_, R_,
                  row("おもいだ", "1' 7 6 5", "8e"), row("して すこし わらう", "6 5 3 2 3 2 1 1", "0e 4e 10e"), R_, R_,
                  row("なにも", "5 5 6", "8e"), row("しないのが いちばん", "5 4 3 2 3 3 2 1 2", "0e 10s"), row("むずかしい", "3 4 5 #4 5", "0e"), R_])
# B2: 2小節の句
SG.sing("B2", [row("いつも だれかの", "1' 1' 7 6 5 4 3", "0e 8e"), row("ために まわる", "2 3 4 3 2 1", "0e 8e"),
               row("とけいの はりを", "1' 1' 7 6 5 6 5", "0e 8e"), row("きょうわ やすませて", "4 4 3 2 3 4 5 #4", "0e 6e"),
               row("ひとやすみ", "5 5 6 5 5", "0e"), R_])
# サビ1: 4小節のばす長い句
SG.sing("サビ1", [row("なにも", "3' 3' 2'", "0q"), row("しないを", "1' 7 6 5", "0q"), row("しよう", "6 5 5", "0q", 16), R_,
                 row("なまけものの", "3' 3' 2' 1' 7 1'", "0e"), row("わたしも", "2' 1' 6 5", "0q"), row("わたし", "6 5 5", "0q", 16), R_,
                 row("いいよね", "3' 2' 1' 2'", "0q", 16), R_])
# 語り: 1拍早く食って入る（句の頭を前の小節の4拍目に）。早口だが16分は短い所だけ
SG.sing("語り", [row("せんたくもの たたむのわ", "5 5 5 6 5 3 3 2 1 2 1", "0s 8s"), row("あした お", "3 2 1 5,", "0e 12q"),
                row("さらを あらうのも", "1 1 2 3 3 2 1 2", "0s 4s"), row("あした きょ", "3 2 1 5,", "0e 12q"),
                row("うの わたしわ", "5 6 5 3 3 2", "0s 4s"), row("おやすみちゅう ふ", "3 4 5 #4 5 6 5,", "0e 12q"),
                row("とんに しずむ", "1 1 2 3 2 1", "0s 4e"), row("ねこ みたい", "3 4 5 #4 5", "0e 6e", 16)])
# サビ2（別の和音）: 休みから入って最後をのばす
SG.sing("サビ2", [row("ひかりが うごくのを", "5 5 6 5 3 4 5 #4 5", "2e 10s"), row("みてる", "6 5 5", "0e"),
                 row("かげが のびて", "5 5 6 5 3 2", "2e 10s"), row("ゆくのを みてる", "1 2 3 2 3 2 1", "0e 8e"),
                 row("じかんが ちゃんと", "3' 3' 2' 1' 7 1' 2'", "2e 10e"), row("ながれてる", "1' 7 6 5 6", "0e"),
                 row("わたしも ちゃんと", "3' 3' 2' 1' 7 1' 2'", "2e 10e"), row("いきてる", "3' 2' 1' 1'", "0e", 16),
                 row("なにも しないを", "5 5 6 5 4 3 2", "2e 8e"), row("しよう", "1 1 1", "0q", 16),
                 row("それで じゅうぶん", "3 4 5 #4 5 6 5", "2e 8e"), row("だよね", "6 5 5", "0q", 16)])
# A2（倍の速さ）: 4小節のばす長い句。くじの「いちばん高い音を1回だけ」は G5 にしたかったが、テトの音域（〜F#5）の外なので、F#5 を2小節のばす山にした
SG.sing("A2", [row("とつぜん", "5 5 6 5", "0e"), row("たちあ", "5 6 1'", "0q", 16), row("がり", "2' 3'", "0d", 16), R_,
               row("ぷりんを かかえて", "5 5 6 5 3 4 5 #4", "0e 8e"), row("おどり", "5 6 1'", "0q", 16), row("だす", "2' 1'", "0q", 16), R_])
# サビ3（別の和音）: 3小節の句（3・3・2）
SG.sing("サビ3", [row("だれも みてない", "3' 3' 2' 1' 7 6 5", "0e 6e"), row("ひるさがり", "6 5 6 1' 2'", "0e", 16), R_,
                 row("わたしだけの", "3' 3' 2' 1' 7 1'", "0e"), row("ぶたい", "2' 1' 1'", "0q", 16), R_,
                 row("ひとりで かんぱい", "5 5 6 5 3' 2' 1' 2'", "0e 8e"), row("むぎちゃで", "1' 7 6 5", "0e", 16)])
# ラスサビ: 低い音から6度以上跳ぶ
SG.sing("ラスサビ", [row("なにも しないを", "5, 3 3 2 1 2 3", "0e 6e"), row("しよう", "3' 2' 2'", "0q"),
                    row("あしたの わたしに", "5 3' 3' 2' 1' 7 1' 2'", "0e 8e"), row("まかせよう", "3' 2' 1' 7 1'", "0e"),
                    row("ゆうやけが へやを", "5, 3 4 5 #4 5 6 5", "0e 10e"), row("そめたら", "6 5 3 2", "0e"),
                    row("また つよい", "5 3' 3' 2' 1'", "0e 6e"), row("わたしに もどる", "2' 1' 7 6 5 6 5", "0e 8e"),
                    row("でも いまわ", "3' 3' 2' 1' 7", "0e 6e"), row("もうすこし", "6 5 6 5 3", "0e"),
                    row("このま", "5 3 4", "0q", 16), row("まで", "#4 5", "0q", 16)])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.24, 2.6), **k)
RH = [NEW(f"シンセ（曲1の16分の右手）{i + 1}", "kfbPulseGlide", (-9, -13)[i], (0.12, -0.1)[i], PL(0.22, 2.6, 220, 0.4), humanTiming=0.15) for i in range(2)]
KEYS = [NEW(f"ソウの鍵盤{i + 1}", "kfbSawKeys", -14, (-0.2, 0.0, 0.2)[i], PL(0.26, 3.0, 200, 0.5), humanTiming=0.1) for i in range(3)]
FXH = NEW("効果音（上がる・当たる・下がる）", "kfbHardFx", -6, 0.0, [{"type": "plate", "mix": 0.2, "size": 2.6, "tone": 0.0, "predelay": 10, "lowcut": 250}], humanTiming=0.0, keepBreak=True)
LEAD = NT.lead(S, lp=5200, bright=0.5)
GLEAD = S.track("リードギター（クリーン）", "guitar", volume=0.11, pan=0.1, amp="crystal", chorus=0, reverb=0.3, humanPitch=0, sustain=2.0, release=0.5,
                fx=[{"type": "filter", "kind": "highpass", "freq": 160, "q": 0.7}, {"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.25}])
BASS = NT.bass(S)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(-0.08, 0.0, 0.08)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=-0.04, reverb=0.35, sustain=1.6)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2301), G2.Strummer(GR, S, 2302)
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
def bl(b, pat, lo=31):
    ch = S.chords[b]; r = low(b, lo); nx = low(min(b + 1, S.nb - 1), lo); fifth = r + 12 if "/" in ch else r + 7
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
ARP = ("0-2-1-3-2-4-1-3-", "0---3-1-4---2-1-", "1-0-3-2-4---3-1-", "0-4-2-3---1-2---")     # なぞるだけの上がり下がりにしない（跳ぶ・戻る）
def arp(b, k, st=None): (st or SR).arp(b, ARP[k % 4], sh_open(b))
def pn(tr, b, items):
    out = []; pos = 0
    for i, L, nm_, v in items:
        assert i >= pos and i + L <= 16, items
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        out.append(f"{nm_}:{L * 0.25:g}%{v}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    tr.bar(b, " ".join(out))
def piano(b, rs=((0, 8), (8, 8)), v=56, center=66):
    n, i, L, kind = S.scene_of(b); ph = i % 4; va = sorted(voice(S.chords[b], center, 3))
    arc = (3, 6, 5, 2)[ph] + (4 if i == 0 else 0)
    for j in range(3):
        pn(KR[j], b, [(i_, L_, N(va[j]), max(30, min(110, v + arc - 7 * k + (-6, -3, 4)[j] + (5 if k == 0 and i_ == 0 else 0)))) for k, (i_, L_) in enumerate(rs)])
    r = low(b, 43); pn(KL, b, [(0, 8, N(r), max(30, min(110, v + arc + 8))), (8, 8, N(r + 7), max(30, min(110, v + arc - 6)))])
# 曲1の芯: 16分で大きく跳ぶ右手（低い所と高い所を行き来し、ときどき2音）。音は和音から選ぶ
RNG = _rnd.Random(2312)
def rh16(b, dens=0.7, v=0, lo_c=67, hi_c=82, steps=16, unit=1):
    ch = S.chords[b]; lo_ = sorted(voice(ch, lo_c, 4)); hi_ = sorted(voice(ch, hi_c, 4)); A_, B_ = [], []; prev = None
    k = 0
    while k < 16:
        if k % 4 == 0 and RNG.random() < 0.92 or RNG.random() < dens:
            pool = hi_ if ((k // unit) % 2 == 1) ^ (RNG.random() < 0.2) else lo_
            p = RNG.choice([q for q in pool if q != prev] or pool); prev = p
            vel = (94, 64, 78, 62)[k % 4] + (8 if k == 0 else 0) + v + RNG.randint(-5, 5)
            A_.append((k, unit, N(p), max(32, min(116, vel))))
            if RNG.random() < 0.2 and pool is lo_:
                q = RNG.choice([x for x in lo_ if x != p] or lo_); B_.append((k, unit, N(q), max(30, min(104, vel - 12))))
        k += unit
    pn(RH[0], b, A_)
    if B_: pn(RH[1], b, B_)
def fxh(b, at, key, L, vel): FXH.ev.append((b * 4 + at, L, f"{key}:{L:g}%{vel}"))
RISER, DOWN, IMPACT, REV = "C4", "D4", "E4", "F4"
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# 主役のシンセ（辞書と同じ音）のフック: 3つ上がって半音下がる（芯）
HK = ["3:0.5 4:0.5 5:0.5 #4:1 R:0.5 3:0.5 2:0.5", "1:0.75 2:0.25 3:1 5,:1 R:1", "1':0.5 2':0.5 3':0.5 #2':1 R:0.5 1':0.5 7:0.5", "6:0.75 5:0.25 3:1 1:2"]
def hook(b, k, vel=74): LEAD.bar(b, mv(HK[k % 4], KA, 5, vel))
# ドラム（素直な生ドラム・はねる16分）。この曲の型（ミッドナイトとは別に書いた）
KB = ("X.....x.X.......", "X.....x.X.....x.", "X..x..x.X.......", "X.....x.X..x....")
SB = ("....X.......X...", "....X..o....X..o", "....X.......X.o.", "....X..o....X...")
HB = ("x.x.x.x.x.x.x.x.", "x.x.x.xox.x.x.xo", "x.x.x.x.x.x.x.x.", "x.x.x.xox.x.xOx.")
RB = ("r.r.R.r.r.r.R.r.", "r.r.R.r.r.r.R.rr")
FILLS = [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.........", t="........1.2.3.4.", c=NO),
         dict(k="X.....x.X.......", s="....X...o.o.X.XX", h="x.x.x.x.x.......", t=NO, c=NO),
         dict(k="X.......X..X....", s="....X.......X...", h="x.x.x.x.........", t="..........1.2233", c=NO),
         dict(k="X.......X.......", s="....X.....X.X.X.", h="x.x.x.x.x.......", t="..............44", c=NO)]
BB = ("X--x-o-f--x--o-a", "X--x-o-x--f--o-x", "X----o-x--x-f---", "X--x-o----x--o-a")      # 指弾きのベース（はねる）

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "始まり":                                              # 目ざまし: 右手のシンセのピピピが速くなり、上がる音 → 2小節目の終わりで止めて無音
        pat = ("x-..x-..x-..x-..", "x.x.x.x.x.x.xxxx")[i]
        RH[0].bar(b, vg(pat.replace("x", "X") if i else pat, lambda k: 81 + (k // 4)))
    elif n == "B1":                                                # 無音のあと、右のギターの分散和音とピアノ → ベース → ドラム
        arp(b, i); piano(b, ((0, 16),) if i < 3 else ((0, 8), (8, 8)), 50 + min(i, 6))
        if i >= 3: bl(b, "X-------x---o---" if i < 6 else BB[i % 4])
        if i >= 6: put_bar(D, b, dict(k=KB[i % 4], s=("........X......." if i < 9 else SB[i % 4]), h=HB[i % 4], t=NO, c=NO)); rh16(b, 0.22, -24, 72, 86)
        if i >= 9: clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2])
        if last: put_bar(D, b, FILLS[0]); fxh(b, 2, REV, 2, 70)
    elif n == "半サビ":                                            # 半サビ: ゆったり（スネアは3拍目）。最後の2小節は主役のシンセのフック
        put_bar(D, b, dict(k="X.......x.x.....", s="........X.......", h=HB[i % 4], t=NO, c=("c" + "." * 15) if i == 0 else NO))
        bl(b, "X-------x-----o-"); piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 56)
        clean(b, ("D-------d-u-----", "D---d---D-u-d---")[i % 2]); arp(b, i)
        chord(KEYS, b, "o---------------", 60); rh16(b, 0.35, -18, 70, 86)
        if i >= 8: hook(b, i - 8 + 2, 74)
        if i == 0: fxh(b, 0, IMPACT, 2, 80)
        if last: put_bar(D, b, FILLS[1])
    elif n == "A1":                                                # A1: 指弾きのベース・左のかき鳴らし（間をあける）・右の分散和音・光のきらめき
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4], t=NO, c=NO)); bl(b, BB[i % 4])
        clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---", "D-----u---u-d-u-", "D---d-----u-d---")[i % 4]); arp(b, i)
        piano(b, ((0, 6), (6, 10)), 52); rh16(b, 0.3, -20, 70, 86)
        if i % 4 == 3 and i < 11: put_bar(D, b, dict(k=KB[i % 4], s="....X.......X.oo", h="x.x.x.x.x.x.x...", t=NO, c=NO))
        if last: put_bar(D, b, FILLS[2]); fxh(b, 2, REV, 2, 60)
    elif n == "静けさ":                                            # 静けさ: ドラムなし。ギターの分散和音とピアノだけ（最後の4小節でベース）。Fmaj7 は夢の中の色
        arp(b, i); piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 58)
        if i >= 12: bl(b, "X-------x-------")
        if S.chords[b] == "Fmaj7": chord(KEYS, b, "o---------------", 58)
        if last: put_bar(D, b, dict(k="X.......X.......", s="....o...X.ooXoXX", h=NO, t="............1.2.", c=NO))
    elif n == "B2":                                                # B2: ライドで刻んで、だんだん厚く
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=NO, t=NO, c=RB[i % 2])); bl(b, BB[i % 4])
        clean(b, ("D-d-D-d-D-dud-d-", "D-d-D-dud-D-d-du")[i % 2], fe=16); arp(b, i, SR)
        piano(b, ((0, 8), (8, 8)), 58); chord(KEYS, b, "o---------------", 60 + i * 2); rh16(b, 0.4 + i * 0.05, -16, 70, 86)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[3])
    elif n in ("サビ1", "サビ2", "サビ3", "ラスサビ"):              # サビ: いちばん厚く。ラスサビはライドとハットの両方
        big = n == "ラスサビ"; ride = n in ("サビ2", "ラスサビ")
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4] if not (ride and not big) else NO, t=NO, c=RB[i % 2] if ride else NO))
        bl(b, BB[i % 4]); piano(b, ((0, 8), (8, 8)), 60)
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); arp(b, i)
        chord(KEYS, b, "o---------------", 64 + (4 if big else 0)); rh16(b, 0.62 if big else 0.52, -10 if big else -14, 70, 86)
        if i == 0: CRASH(b); fxh(b, 0, IMPACT, 2, 90)
        if i == 4 or (big and i == 8): CRASH(b)
        if n == "サビ1" and i in (3, 7): hook(b, 1, 70)                 # 歌の休みにだけ、フックの答え
        if n == "サビ3" and i in (2, 5): hook(b, (0, 2)[i == 5], 74)
        if n == "サビ1" and i == 9: hook(b, 3, 72)
        if last and n != "ラスサビ": put_bar(D, b, FILLS[(0, 1, 2, 3)[SC.index(n) % 4]]); fxh(b, 2, REV, 2, 70)
        if last and n == "ラスサビ": put_bar(D, b, FILLS[2])
    elif n == "語り":                                              # 語り: ファンクの16分。ピアノを短く、光のシンセをこく、ギターは2・4拍の短い「チャッ」
        put_bar(D, b, dict(k=("X..x..x...X..x..", "X..x..x...X...x.")[i % 2], s="....X..o.o..X..o", h="xxXxxxXxxxXxxxXx", t=NO, c=NO))
        bl(b, ("X--x--x-o-x--x-a", "X--x--x-o-x-x--a")[i % 2]); piano(b, ((0, 2), (6, 2), (10, 2)), 54)
        clean(b, "....D-......D-..", st=SR); rh16(b, 0.6, -14, 70, 86)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[3])
    elif n == "A2":                                                # A2（倍の速さ）: 踊りだす。ドラムが倍、ギターは8分のダウン、光のシンセがいちばんこい
        put_bar(D, b, dict(k="X...X...X...X...", s="..X...X...X...X.", h="xxxxxxxxxxxxxxxx", t=NO, c=("c" + "." * 15) if i in (0, 4) else NO))
        bl(b, "X-x-o-x-X-x-o-x-"); clean(b, "D-D-D-D-D-D-D-D-", fe=16); rh16(b, 0.8, -6, 70, 88)
        chord(KEYS, b, "x---x---x---x---", 62)
        if i in (3, 7): hook(b, (2, 3)[i == 7], 80)
        if last: put_bar(D, b, FILLS[0]); fxh(b, 2, REV, 2, 70)
    elif n == "終わり":                                            # 終わり: クリーンのギターのソロ → 6小節目からドラムが抜け、音がだんだん長くなって（ゆっくりに）止まる
        SOLO = ["5:0.5 6:0.5 1':1 7:0.5 6:0.5 5:1", "3:0.5 5:0.5 6:0.5 5:0.5 3:1 2:1", "1':0.75 7:0.25 6:0.5 5:0.5 6:1 3:1", "5:1 #4:1 5:2",
                "3:0.5 4:0.5 5:0.5 #4:0.5 5:1 6:1", "1':1.5 7:0.5 6:1 5:1", "3:1 2:1 1:2", "2:2 3:2", "5:4", "1':4"]
        GLEAD.bar(b, mv(SOLO[i], KA, 4, 76 - max(0, i - 5) * 6))
        piano(b, ((0, 16),) if i >= 6 else ((0, 8), (8, 8)), 56 - max(0, i - 5) * 3)
        if i < 6:
            put_bar(D, b, dict(k=KB[i % 4], s=("........X......." if i < 4 else "....o.......o..."), h=HB[i % 4], t=NO, c=NO)); bl(b, BB[i % 4] if i < 4 else "X-------x-------"); arp(b, i)
            rh16(b, 0.4 - i * 0.04, -16 - i * 2, 70, 86)
        elif i < 9:
            arp(b, i) if i < 8 else clean(b, "D---------------"); rh16(b, 0.0, -24 - (i - 6) * 4, 72, 86, unit=(2, 4, 8)[i - 6]); bl(b, "X---------------") if i == 6 else None
        else:
            clean(b, "D---------------"); chord(KEYS, b, "o---------------", 56); bl(b, "X---------------")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
mark(GLEAD, chain(RUN_LEGATO, LONG_DIM))
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
for tr in KEYS: mark(tr, lambda e: "<")
for tr in RH: mark(tr, lambda e: "'" if e["L"] <= 0.25 and (int(e["t"] * 4) % 3 == 1) else "")
S.fade_out = 0
S.desc = ("仮: える姉さんの曲 7（名前は歌詞に入れない）。眠れない辞書のバンド × 曲1の跳ぶシンセ（124・ニ長調・はねる16分・約4分4秒）。重音テト（キュート）。"
          "何もしないと決めた日曜の昼。目ざましの音で始まり、止めて無音、クリーンのギターのソロでだんだんゆっくりになって終わる。")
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
    def tune(x):                                                       # 調声（この曲用）: サビの頭を強く・跳ぶ所でしゃくる・のばす音だけゆらす。語りと静けさはまっすぐ、話すように
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if x["scene"] in ("静けさ",): mk += "?"
        if k == "verse":
            if x["tail"] and L_ >= 0.75 and x["scene"] != "語り": mk += "~"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("chorus", "drop"):
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "outro"):
            if L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 14, "bridge": 6, "outro": 4, "intro": 0, "drop": 12, "build": 0},
                 scoop=0.15, slash=0.4, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": 0.02, "chorus": 0.12, "bridge": -0.16, "drop": 0.1, "outro": -0.16}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.06 if n_ == "ラスサビ" else -0.04 if n_ == "半サビ" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.18
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.3; js["grooveFeel"] = "laidback"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
