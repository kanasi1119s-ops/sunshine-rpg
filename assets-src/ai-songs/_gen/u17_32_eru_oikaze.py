#!/usr/bin/env python3
# U17-32「テイルウィンド」（仮）（もとの曲名「追い風」・2026-12-21 カタカナに変更）— える姉さんの曲 16・応援ソング 3（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「順番にあと10曲…辞書と夜明けで別別に似た曲を5曲ずつ…中で姉さん応援ソングを4曲」→ 辞書に似た曲の3曲め（応援ソング）
# 物語: 新しいことを始めるあなたへ。新しいくつのひもを結んで、まだかたいかかとが少し痛い。それでもドアをあけた横顔がまぶしい。
#   ふりむかなくていい、うしろはわたしが見てる。まえだけ見てすすんで、わたしが背中をおすから。どろだらけでもいい、笑われてもいい。
#   夜ひとりで手帳をひらき、できないことを数えたら、その隣に「今日もちゃんとすすんだよ」と書いて、小さなはなまる。
#   いつかあなたがふりかえる日、遠くで小さくわたしが大きく手をふる。最後は歌だけで「ふりむかなくていいよ」。
# 辞書に似せる所: 編成（主役のシンセ modernLead・左右のクリーンギター・指弾きのベース・素直な生ドラム Naked・ピアノ）・9th の響き・シンプルさ・
#   主役のシンセのフックが歌のない所で鳴る
# 辞書と変える所: イ長調・132 の速め・始まりはドラムだけ（2小節）・Aメロはまっすぐ4つ打ち、サビはあと乗りのハーフ・半分の速さのサビ・
#   終わりは歌だけで1句（伴奏なし）。この曲の色は、風のようなエアパッド（kfbProAirPad）
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1357 --skeleton）から。始まり方・終わり方・旋律の芯は、ほかの曲と同じにならないよう決めなおした
# 旋律の芯: 下から 1・3・5 とかけ上がって 6 で止まる（あ・た・ら・し…）。崩し: 同じ音を連打してから跳ぶ（静か）・1小節の短い句（静か2）
# 上がる音（キュイーン）は使わない。声: キュート（1曲通して1種類）
# 使い方: VB_VOCAL=1 python3 assets-src/ai-songs/_gen/u17_32_eru_oikaze.py 出力.json
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, random as _rnd
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 132

S = Song("99", "u17-32-eru-oikaze", "テイルウィンド（仮）", "Tailwind", BPM, 4, "A", "major", "眠れない辞書のバンド（132・イ長調・4つ打ちとあと乗りのハーフ）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("A", "major")
CH_S = ["Dmaj9", "E6", "C#m7", "F#m9", "Bm9", "E7sus4", "Amaj9", "A/C#"]
CH_B = ["Bm9", "C#m7", "Dmaj9", "E6", "F#m9", "Dmaj9", "Bm9", "E7sus4"]
CHS = [("ドラム", "intro", ["Amaj9", "Amaj9"]),
       ("A0", "verse", ["Amaj9", "E/G#", "F#m9", "Dmaj9", "Bm9", "E7sus4", "Amaj9", "E7sus4"]),
       ("サビ1", "chorus", CH_S), ("サビ1b", "chorus", CH_B),
       ("フック", "drop", ["Amaj9", "E/G#", "F#m9", "Dmaj9"] * 2),
       ("語り", "verse", ["F#m9", "Dmaj9", "E6", "C#m7", "Bm9", "E7sus4"]),
       ("サビ2", "chorus", CH_S * 2),
       ("静か", "bridge", ["Dmaj9", "Dmaj9", "C#m7", "C#m7", "Bm9", "Bm9", "E7sus4", "E7sus4"] * 2),
       ("A", "verse", ["Amaj9", "E/G#", "F#m9", "E7sus4"]),
       ("サビ半", "chorus", ["Dmaj9", "E6", "F#m9", "Bm9", "E7sus4", "Amaj9", "Dmaj9", "E6", "C#m7", "Bm9", "E7sus4", "E7"]),
       ("フック2", "drop", ["Amaj9", "E/G#", "F#m9", "Dmaj9"] * 2),
       ("静か2", "bridge", ["Dmaj9", "E6", "C#m7", "F#m9", "Bm9", "C#m7", "Dmaj9", "E7sus4"]),
       ("新しい", "pre", ["Amaj9", "E/G#", "F#m9", "C#m7", "Dmaj9", "A/C#", "Bm9", "E7sus4", "Amaj9", "E/G#", "Dmaj9", "E7sus4"]),
       ("立ち上げ", "build", ["Bm9", "C#m7", "Dmaj9", "E7sus4"]),
       ("ラスサビ", "chorus", CH_S + CH_B),
       ("終わり", "outro", ["Amaj9", "Amaj9", "Amaj9"])]
SC = [c[0] for c in CHS]
for n_, k_, c_ in CHS: S.scene(n_, len(c_), k_, c_)
assert S.nb == 139, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝A4。テトの音域 A3〜F#5 → この調では 1,〜6） =================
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

# A0: 小節のまん中から入る。芯＝1・3・5 とかけ上がって 6
SG.sing("A0", [row("あたらしい", "1 3 5 6 5", "8s"), row("くつの ひもを むすぶ", "5 4 3 2 3 4 3 2 2", "0e 6e 12s"),
               row("まだ かたい", "1 3 5 6 5", "8s 10s"), row("かかとが すこし いたい", "5 4 3 2 3 2 1 2 3 3", "0e 8s 12s"),
               row("それでも", "1 3 5 6", "8s"), row("ドアを あけた あなたの", "5 4 3 2 3 4 5 4 3 2", "0e 6e 12s"),
               row("よこがおが", "1 3 5 6 5", "8s"), row("すこし まぶしい", "5 4 3 2 3 4 5", "0e 8e")])
# サビ1: 休みから入って最後をのばす
CH1 = [row("ふりむかなくて", "3 3 3 2 1 2 3", "2e"), row("いいよ", "5 6 5", "0e"),
       row("うしろは わたしが", "3 3 3 2 3 4 3 2", "2e 10s"), row("みてる", "1 2 3", "0e"),
       row("まえだけ みて", "4 4 4 3 2 3", "2e 10e"), row("すすんで", "2 3 4 5", "0e"),
       row("わたしが せなかを", "5 5 5 6 5 3 2 3", "2e 10s"), row("おすから", "2 3 2 1", "0q")]
# サビ1b（別の和音）: 小節のまん中から入る（芯）
CH1B = [row("どろだらけでも", "1 3 5 6 6 5 3", "8s"), row("いい", "5 3", "0q"),
        row("わらわれても", "1 3 5 6 6 5", "8s"), row("いい", "5 2", "0q"),
        row("その ひとあしが", "1 3 5 6 5 3 2", "8s 10s"), row("いちばん きれい", "3 3 3 2 3 5 6", "0e 8e"),
        row("わたしが", "1 3 5 6", "8s"), row("みとどける", "5 4 2 4 5", "0e")]
SG.sing("サビ1", CH1); SG.sing("サビ1b", CH1B)
# 語り: 低い音から6度以上跳ぶ
SG.sing("語り", [row("しりょうの やまも", "5, 3 3 2 1 2 3", "0e 8e"), row("ねぶそくの よるも", "5, 3 3 2 1 6, 1 2", "0e 10e"),
                row("まちがえた ひの", "6, 4 4 3 2 3 2", "0e 10e"), row("こえも", "2 2 3", "0e"),
                row("ぜんぶ あなたの", "5, 3 3 2 1 2 3", "0e 6e"), row("つよさの たね", "4 3 2 3 2 5", "0e 8e")])
# サビ2: 4小節のばす長い句
SG.sing("サビ2", [row("ふりむか", "3 3 2 1", "0q"), row("なくて", "2 3 5", "0q"), row("いいよ", "3 2 3", "0q", 16), R_,
                 row("うしろは", "4 4 3 2", "0q"), row("わたしが", "2 4 5 4", "0q"), row("みてる", "3 2 1", "0q", 16), R_,
                 row("まえだけ", "3 3 2 1", "0q"), row("みて", "2 5", "0q"), row("すすんで", "3 2 3 5", "0q"), R_,
                 row("わたしが", "4 4 3 2", "0q"), row("せなかを", "2 4 5 4", "0q"), row("おすから", "3 2 1 1", "0q", 16), R_])
# 静か: 同じ音を連打してから跳ぶ（ピアノとギター、エアパッド）
SG.sing("静か", [row("よる ひとりで", "3 3 3 3 3 6", "0e 4e"), row("てちょうを ひらく", "5 4 3 2 3 2 1", "0e 8e"),
                row("できない ことを", "3 3 3 3 6 5 3", "0e 8e"), row("かぞえて", "3 2 2 3", "0e"),
                row("ためいきを ひとつ", "2 2 2 2 2 5 4 3", "0e 10e"), row("ついたら", "4 3 2 1", "0e"),
                row("その となりに", "2 2 2 2 2 5", "0e 4e"), row("これを かいて", "4 4 2 4 5 4", "0e 8e"),
                row("きょうも ちゃんと", "3 3 3 3 3 6", "0e 6e"), row("すすんだよ", "5 4 3 2 1", "0e"),
                row("それだけで", "3 3 3 3 6", "0e"), row("じゅうぶんだから", "5 5 3 2 1 2 3", "0e"),
                row("あしたの わたしへ", "2 2 2 2 5 4 3 2", "0e 8e"), row("ちいさな", "1 2 3 4", "0e"),
                row("はなまる", "5 5 4 5", "0q"), R_])
# A: 低い音から6度以上跳ぶ
SG.sing("A", [row("あしたの あさが", "5, 3 3 2 1 2 3", "0e 8e"), row("きたら", "2 1 2", "0e"), row("また くつを", "6, 3 3 2 3", "0e 6e"), row("はいて", "2 4 5", "0e")])
# サビ半（半分の速さ）: 3小節の句
SG.sing("サビ半", [row("なきたい", "3 3 2 1", "0q"), row("ひは なけば", "2 3 5 5 6", "0q 8e"), row("いい", "5 3", "0q", 16),
                  row("かぜは", "4 4 3", "0q"), row("やむ ひも", "2 4 5 4", "0q 8e"), row("あるけど", "3 2 1 1", "0e", 16),
                  row("わたしは", "3 3 2 1", "0q"), row("ここに", "2 3 5", "0q"), row("いる", "3 3", "0q", 16),
                  row("いつまでも", "4 4 4 3 2", "0e"), row("ここに", "2 4 5", "0q"), row("いる", "5 5", "0q", 16)])
# 静か2: 1小節の短い句をたたみかける
SG.sing("静か2", [row("ひとあし", "3 2 1 3", "0e"), row("ふたあし", "5 4 2 5", "0e"), row("すこしずつ", "3 2 1 2 3", "0e"), row("まえへ", "3 5 6", "0e"),
                 row("とおくても", "4 3 2 1 2", "0e"), row("おそくても", "3 2 1 2 3", "0e"), row("かまわない", "3 3 5 6 5", "0e"), row("あなたの みち", "4 4 2 4 5 4", "0e 8e")])
# 新しい: 同じ音を連打してから跳ぶ
SG.sing("新しい", [row("いつか あなたが", "3 3 3 3 3 6 5", "0e 8e"), row("ふりかえる ひ", "5 4 3 2 3 2", "0e 10e"),
                  row("とおくに ちいさく", "3 3 3 3 6 5 3 2", "0e 8e"), row("わたしが みえる", "3 2 1 2 3 2 3", "0e 8e"),
                  row("そのとき てを", "3 3 3 3 3 6", "0e 10e"), row("ふるから", "5 3 2 1", "0e"),
                  row("おおきく おおきく", "2 2 2 2 2 5 4 3", "0e 8e"), row("てを ふるから", "4 5 4 2 4 5", "0e 6e"),
                  row("だから いまは", "3 3 3 3 6 5", "0e 8e"), row("まえを むいて", "5 4 2 3 2 2", "0e 8e"),
                  row("いけ いけ", "3 3 3 6", "0e 8e"), row("あなたの まま", "5 4 2 4 5 5", "0e 8e")])
# ラスサビ: サビ1 と サビ1b をつなげて。終わりは歌だけで1句
SG.sing("ラスサビ", CH1 + CH1B)
SG.sing("終わり", [row("ふりむかなくて", "3 3 3 2 1 2 3", "2e"), row("いいよ", "3 2 1", "0q", 16), R_])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
LEAD = NT.lead(S, lp=5000, bright=0.2).a                 # 主役は modernLead だけ（重ねのパルスは使わない。辞書の家族の曲と音色を分ける）
# この曲の色: 風のようなエアパッド（静かな場面と、サビのうしろ）
AIR = [S.track(f"エアパッド（風）{i + 1}", "pad", patch="kfbProAirPad", volume=0.15, gainDb=-16, pan=(-0.3, 0.3, 0.0)[i], reverb=0.0, noRestrike=True,
               fx=[{"type": "filter", "kind": "highpass", "freq": 200, "q": 0.6}, {"type": "plate", "mix": 0.4, "size": 3.4, "tone": -0.2, "predelay": 20, "lowcut": 300}, {"type": "widen", "mix": 0.7}]) for i in range(3)]
def air(b, v=50):
    va = sorted(voice(S.chords[b], 68, 3))
    for j in range(3): pn(AIR[j], b, [(0, 16, N(va[j]), v)])
BASS = NT.bass(S)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(-0.08, 0.0, 0.08)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=-0.04, reverb=0.35, sustain=1.6)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 3201), G2.Strummer(GR, S, 3202)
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
def piano(b, rs=((0, 8), (8, 8)), v=56, center=66):
    n, i, L, kind = S.scene_of(b); ph = i % 4; va = sorted(voice(S.chords[b], center, 3))
    arc = (3, 6, 5, 2)[ph] + (4 if i == 0 else 0)
    for j in range(3):
        pn(KR[j], b, [(i_, L_, N(va[j]), max(30, min(110, v + arc - 7 * k + (-6, -3, 4)[j] + (5 if k == 0 and i_ == 0 else 0)))) for k, (i_, L_) in enumerate(rs)])
    r = low(b, 43); pn(KL, b, [(0, 8, N(r), max(30, min(110, v + arc + 8))), (8, 8, N(r + 7), max(30, min(110, v + arc - 6)))])
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# 主役のシンセのフック（歌のない所だけ）: 1・3・5 とかけ上がって 6
HK = ["1:0.5 3:0.5 5:0.5 6:1.5 5:1", "4:0.5 3:0.5 2:1 3:2", "1:0.5 3:0.5 5:0.5 6:1 5:0.5 3:1", "2:1 3:0.5 2:0.5 1:2"]
def hook(b, k, vel=74): LEAD.bar(b, mv(HK[k % 4], KA, 5, vel))
# ドラム（素直な生ドラム）。この曲の型: A は4つ打ち、サビはあと乗りのハーフ
K4 = "X...X...X...X..."; S4 = "....x.......x..."; H4 = ("..x...x...x...x.", "..x...x...x...xO")
KLD = ("X.......X.x.....", "X.........x.....", "X.......X.x...x.", "X.....x...x.....")
SLD = ("........X.......", "........X.....o.", "........X.......", "........X..o....")
HL = ("x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.xOx.", "x.x.x.x.x.x.x.x.", "x.x.xOx.x.x.x.x.")
RB = ("r.r.R.r.r.r.R.r.", "r.r.R.r.r.rrR.r.")
FILLS = [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.........", t="........1.2.3.4.", c=NO),
         dict(k="X.....x.X.......", s="....X...o.o.X.XX", h="x.x.x.x.x.......", t=NO, c=NO),
         dict(k="X.......X..X....", s="....X.......X...", h="x.x.x.x.........", t="..........1.2233", c=NO),
         dict(k="X.......X.......", s="....X.....X.X.X.", h="x.x.x.x.x.......", t="..............44", c=NO)]
BB = ("X---x-o-x---f---", "X---x-o---x-f-a-", "X-x---o-x---f---", "X---x-o-x-o-f-a-")            # 指弾きのベース（まっすぐ8分）
BH = ("X-------x---o---", "X-------x-o-----", "X-----o-x-------", "X-------x---o-a-")            # ハーフのサビ（ゆったり）

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ドラム":                                              # 始まり: ドラムだけ（4つ打ちとハット）
        put_bar(D, b, dict(k=K4, s=S4 if i else NO, h=H4[i], t=NO, c=NO))
    elif n == "A0":                                                # A0: 4つ打ち・指弾きのベース・右のギターの分散和音・ピアノ。5小節目から左のかき鳴らし
        put_bar(D, b, dict(k=K4, s=S4, h=H4[i % 2], t=NO, c=("c" + "." * 15) if i == 0 else NO)); bl(b, BB[i % 4]); arp(b, i)
        piano(b, ((0, 8), (8, 8)), 52)
        if i >= 4: clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2])
        if last: put_bar(D, b, FILLS[1])
    elif n in ("サビ1", "サビ1b", "サビ2", "ラスサビ"):               # サビ: あと乗りのハーフ（スネアは3拍め）。サビ2 はライド、ラスサビはライドとハット。エアパッドがうしろで風
        big = n == "ラスサビ"; ride = n in ("サビ2", "ラスサビ")
        put_bar(D, b, dict(k=KLD[i % 4], s=SLD[i % 4], h=HL[i % 4] if not (ride and not big) else NO, t=NO, c=RB[i % 2] if ride else NO))
        bl(b, BH[i % 4] if n != "ラスサビ" else BB[i % 4]); piano(b, ((0, 8), (8, 8)), 60 + (4 if big else 0))
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); arp(b, i); air(b, 44 + (6 if big else 0))
        if i == 0 or (L > 8 and i == 8): CRASH(b)
        if n == "サビ2" and i % 4 == 3: hook(b, (i // 4) % 4, 70)           # 4小節のばす句のすき間に、フックの答え
        if last and n != "ラスサビ": put_bar(D, b, FILLS[(2, 0, 3)[("サビ1", "サビ1b", "サビ2").index(n)]])
        if last and n == "ラスサビ": put_bar(D, b, dict(k="X.......X.......", s="........X.......", h="x.x.x.x.........", t=NO, c=NO)); bl(b, "X-------X-------")
    elif n in ("フック", "フック2"):                                # フック（歌なし）: 主役のシンセのフック、4つ打ち
        put_bar(D, b, dict(k=K4, s="....X.......X...", h=HL[i % 4], t=NO, c=("c" + "." * 15) if i in (0, 4) else NO)); bl(b, BB[i % 4])
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); arp(b, i); piano(b, ((0, 8), (8, 8)), 54); hook(b, i, 78)
        if last: put_bar(D, b, FILLS[2])
    elif n == "語り":                                              # 語り: ファンクの16分。ピアノを短く、ギターは2・4拍の短い「チャッ」
        put_bar(D, b, dict(k=("X..x..x...X..x..", "X..x..x...X...x.")[i % 2], s="....X..o.o..X..o", h="xxXxxxXxxxXxxxXx", t=NO, c=NO))
        bl(b, ("X--x--x-o-x--x-a", "X--x--x-o-x-x--a")[i % 2]); piano(b, ((0, 2), (6, 2), (10, 2)), 54)
        clean(b, "....D-......D-..", st=SR)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[3])
    elif n in ("静か", "静か2"):                                  # 静か: ピアノとギターの分散和音とエアパッド。静か は9小節目からベースとリム
        arp(b, i); piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 56); air(b, 48)
        if n == "静か" and i >= 8: bl(b, "X-------x-------"); put_bar(D, b, dict(k="X.......X.......", s="............x...", h="x...x...x...x...", t=NO, c=NO))
        if n == "静か2" and i >= 4: bl(b, "X---------------")
        if last: put_bar(D, b, FILLS[0])
    elif n == "A":                                                 # A: 4つ打ちを小さく、左のかき鳴らし
        put_bar(D, b, dict(k=K4, s=S4, h=H4[i % 2], t=NO, c=NO)); bl(b, BB[i % 4]); clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2]); piano(b, ((0, 8), (8, 8)), 52)
        if last: put_bar(D, b, FILLS[1])
    elif n == "サビ半":                                            # サビ（半分の速さ）: キックは1拍め、スネアは3拍めだけ。ギターはのばす、エアパッド
        put_bar(D, b, dict(k="X...............", s="........X.......", h="x...x...x...x...", t=NO, c=("c" + "." * 15) if i % 3 == 0 else NO))
        bl(b, "X-------x-------"); clean(b, "D-------D-------"); arp(b, i); piano(b, ((0, 16),), 58); air(b, 50)
        if last: put_bar(D, b, FILLS[3])
    elif n == "新しい":                                            # 新しい: ライドで刻んで、だんだん厚く
        put_bar(D, b, dict(k=KLD[i % 4] if i < 6 else K4, s=SLD[i % 4] if i < 6 else S4, h=NO, t=NO, c=RB[i % 2])); bl(b, BB[i % 4])
        clean(b, ("D-d-D-d-D-dud-d-", "D-d-D-dud-D-d-du")[i % 2], fe=16); arp(b, i); piano(b, ((0, 8), (8, 8)), 54 + i * 2)
        if i == 0 or i == 6: CRASH(b)
        if last: put_bar(D, b, FILLS[0])
    elif n == "立ち上げ":                                          # 立ち上げ: スネアが4分→8分→16分（上がる効果音なし）
        sn = ("x...x...x...x...", "x.x.x.x.x.x.x.x.", "x.x.x.x.xxxxxxxx", "xxxxxxxxXXXXXXXX")[i]
        put_bar(D, b, dict(k="X...X...X...X...", s=sn, h=NO, t=NO, c=NO)); bl(b, "x-x-x-x-x-x-x-x-"); clean(b, "D-D-D-D-D-D-D-D-", fe=16)
        piano(b, ((0, 4), (4, 4), (8, 4), (12, 4)), 54 + i * 4); air(b, 46 + i * 4)
    elif n == "終わり":                                            # 終わり: 歌だけで1句（伴奏なし）。最後の小節でギターの和音を1つだけ
        if i == 2: clean(b, "D---------------"); piano(b, ((0, 16),), 46)
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
S.fade_out = 0
S.desc = ("仮: える姉さんの曲 16・応援ソング 3（名前は歌詞に入れない）。眠れない辞書のバンド（132・イ長調・4つ打ちとあと乗りのハーフ・約4分13秒）。重音テト（キュート）。"
          "新しいことを始めるあなたの背中をおす。ドラムだけで始まり、歌だけの「ふりむかなくていいよ」で終わる。")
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
    def tune(x):                                                       # 調声（この曲用）: サビの頭を強く・跳ぶ所でしゃくる・のばす音だけゆらす。ありがとうと B はそっと
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if x["scene"] in ("静か", "静か2", "終わり"): mk += "?"
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "pre", "outro"):
            if L_ >= 1.5 or (k == "pre" and L_ >= 1): mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 14, "bridge": 6, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.15, slash=0.4, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": 0.02, "chorus": 0.12, "bridge": -0.16, "outro": -0.1}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.06 if n_ == "ラスサビ" else -0.04 if n_ == "サビ半" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.18
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["grooveFeel"] = "tight"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
