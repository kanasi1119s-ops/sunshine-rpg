#!/usr/bin/env python3
# U17-30「フライデー・ルーフトップ」（仮）（もとの曲名「金曜日の屋上」・2026-12-21 カタカナに変更）— える姉さんの曲 14（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「順番にあと10曲…辞書と夜明けで別別に似た曲を5曲ずつ…」→ 辞書に似た曲の2曲め
# 物語: 月・火・水・木をかけぬけて、手紙の返事としめきりを今日で全部終わりにする。階段をのぼって、扉の向こうは夜。
#   街の明かりが下に広がり、星が少しだけ見える。みどりの缶をあけたら、甘い泡がのどを通る。七日分のため息を風にあずけて、
#   かわりに星をひとつ胸に入れて帰る。あしたは甘いものとぶあついお肉。また月曜日に笑えるように。
# 辞書に似せる所: 編成（主役のシンセ modernLead・左右のクリーンギター・指弾きのベース・素直な生ドラム Naked・ピアノ）・ゆったりしたテンポ（98）・
#   はねる16分のあと乗り・9th の響き・シンプルさ
# 辞書と変える所: ハ長調・始まりは最後のサビの旋律をクリーンのリードギターで先に聞かせる（8小節）・語りはファンクの16分・
#   ラスサビは別の和音（Am9 から。7小節め E7）・終わりは楽器が1つずつ抜けて、ピアノだけが残る
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1321 → 1322 --skeleton）を少し短くした
# 旋律の芯（くじ）: 跳び下りてから階段で戻る（C5 → D4 → E4 → F4、7度下・2度上・2度上）。崩し: 6度以上の跳び上がり（A の「かいだんを」）・芯を1拍ずらす（静けさ）
# この曲だけのもの: 前奏のリードギター（ラスサビの旋律）・チェレスタの星のまたたき（静か・サビ・終わり）・終わりにピアノだけが残ること。上がる音（キュイーン）は使わない
# 声: キュート（1曲通して1種類）
# 使い方: VB_VOCAL=1 python3 assets-src/ai-songs/_gen/u17_30_eru_okujo.py 出力.json
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, random as _rnd
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 98

S = Song("99", "u17-30-eru-okujo", "フライデー・ルーフトップ（仮）", "Friday Rooftop", BPM, 4, "C", "major", "眠れない辞書のバンド（98・ハ長調・はねる16分のあと乗り）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("C", "major")
CH_S = ["Fmaj9", "G6", "Em7", "Am9", "Dm9", "G7sus4", "Cmaj9", "Cmaj9"]
CH_L = ["Am9", "Fmaj9", "G6", "Em7", "Dm9", "G7sus4", "Cmaj9", "E7", "Am9", "Fmaj9", "G6", "Cmaj9"]
CHS = [("前奏", "intro", CH_L[:8]),
       ("A倍", "verse", ["Am9", "Fmaj9", "G6", "Em7", "Dm9", "G7sus4"]),
       ("A", "verse", ["Cmaj9", "G/B", "Am9", "Fmaj9"]),
       ("静か", "bridge", ["Am9", "Em7", "Fmaj9", "Cmaj9", "Dm9", "Am9", "G6", "G7sus4"]),
       ("サビ1", "chorus", CH_S),
       ("語り", "verse", ["Dm9", "G7", "Dm9", "G7", "Em7", "A7"]),
       ("A2", "verse", ["Cmaj9", "G/B", "Am9", "Fmaj9", "Em7", "Am9", "Dm9", "G7sus4", "G7"]),
       ("フック", "drop", ["Am9", "Fmaj9", "G6", "Cmaj9"] * 2),
       ("B", "pre", ["Fmaj9", "G6", "Em7", "Am9", "Dm9", "G6", "Em7", "G7sus4"]),
       ("サビ2", "chorus", CH_S),
       ("静か2", "bridge", ["Am9", "Fmaj9", "G6", "Am9", "Fmaj9", "G7sus4"]),
       ("ラスサビ", "chorus", CH_L),
       ("終わり", "outro", ["Fmaj9", "G6", "Am9", "Am9", "Fmaj9", "G6", "Cmaj9", "Cmaj9"])]
SC = [c[0] for c in CHS]
for n_, k_, c_ in CHS: S.scene(n_, len(c_), k_, c_)
assert S.nb == 99, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝C4。テトの音域 A3〜F#5 → この調では 6,〜#4'） =================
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

# A（倍の速さ）: 同じ音を連打してから跳ぶ
SG.sing("A倍", [row("げつ か すい もく", "3 3 3 3 3 3 3", "0e 4e 6e 10e"), row("かけぬけて", "1' 6 5 4 5", "0e"),
                row("てがみの へんじと", "2 2 2 2 2 6 5 4", "0e 8s"), row("しめきりと", "5 7 5 3 5", "0e"),
                row("きょうで ぜんぶ", "2 2 2 2 2 1'", "0e 8e"), row("おわりに する", "1' 6 5 4 2 5", "0e 10e")])
# A: 低い音から6度以上跳ぶ
SG.sing("A", [row("かいだんを", "6, 4 3 2 3", "2e"), row("のぼる", "5 4 2", "0e"), row("とびらの むこうは", "6, 4 3 2 1 2 3 5", "0e 8e"), row("よる", "6 5", "0q")])
# 静か: 同じ音を連打してから跳ぶ（ピアノとギターだけ）
SG.sing("静か", [row("まちの あかりが", "3 3 3 3 3 6 5", "0e 8e"), row("したに ひろがる", "5 5 3 2 3 5 3", "0e 8e"),
                row("ほしが すこしだけ", "3 3 3 3 3 1' 6 5", "0e 6e"), row("みえる", "5 3 5", "0e"),
                row("みどりの かんを", "2 2 2 2 2 6 5", "0e 8e"), row("あけたら", "5 3 3 1", "0e"),
                row("あまい あわが", "2 2 2 5 6 5", "0e 8e"), row("のどを とおる", "4 5 4 2 1 2", "0e 8e")])
# サビ1: 4小節のばす長い句。芯＝跳び下りてから階段で戻る
SG.sing("サビ1", [row("かぜに", "1' 2 3", "0q"), row("あずけて", "2 5 6 5", "0q"), row("しまおう", "3 2 3 5", "0q"), R_,
                 row("なのか", "2' 3 4", "0q"), row("ぶんの", "5 6 5", "0q"), row("ためいき", "3 2 3 1", "0q"), R_])
# 語り: 小節のまん中から入る（ファンクの16分）
SG.sing("語り", [row("かちょうの こごとも", "2 2 2 1 2 4 4 2", "8s 12s"), row("こわれた プリンタも", "4 4 4 2 5 5 4 2 2", "0s 6s"),
                row("さめた おちゃの", "6 6 5 4 2 1", "8s 12s"), row("のこりも", "2 4 5 4", "0e"),
                row("ぜんぶ かぜが", "5 5 5 3 5 7", "8s 12s"), row("はこんで いく", "6 6 5 3 6 #1'", "0e 10e")])
# A2: 3小節の句
SG.sing("A2", [row("ほんとは すこし", "1' 2 3 4 5 6 5", "0e 8e"), row("なきそうで", "4 3 2 1 2", "0e"), R_,
               row("だれにも いえない", "1' 2 3 4 5 6 5 3", "0e 8e"), row("ことばかり", "5 5 3 2 3", "0e"), R_,
               row("でも ここに くれば", "1' 2 3 4 5 6 5 4", "0e 4e 10e"), row("もとどおり", "5 6 5 4 5", "0e"), R_])
# B: 同じ音を連打してから跳ぶ（ライドでだんだん厚く）
SG.sing("B", [row("あしたは なにを", "3 3 3 3 6 5 3", "0e 8e"), row("しようか", "5 3 5 6", "0e"),
              row("あまい ものを", "5 5 5 5 2' 7", "0e 8e"), row("たべにいこう", "6 5 3 2 3 1", "0e"),
              row("ぶあつい おにくも", "2 2 2 2 6 5 4 5", "0e 8e"), row("いいね", "6 5 2", "0q"),
              row("しゅうまつ だけの", "5 5 5 5 7 2' 7", "0e 8e"), row("わがまま", "1' 2' 1' 5", "0e")])
# サビ2: 高い音から下りてくる（2小節の句）
SG.sing("サビ2", [row("かぜに あずけて", "3' 2' 1' 6 5 6 5", "0e 8e"), row("しまおう", "4 3 2 3", "0e"),
                 row("なのかぶんの", "2' 7 7 5 6 5", "0e"), row("ためいき", "3 2 1 3", "0e"),
                 row("かわりに ほしを", "1' 7 6 5 6 5 4", "0e 8e"), row("ひとつ", "4 5 2", "0e"),
                 row("むねに いれて", "3' 2' 1' 7 6 5", "0e 8e"), row("かえろう", "6 5 3 1", "0e")])
# 静か2: 3小節の句
SG.sing("静か2", [row("らいしゅうの", "1' 2 3 4 5", "0e"), row("わたしへ", "6 5 3 5", "0q"), R_,
                 row("きょうの そらを", "1' 2 3 4 5 6", "0e 8e"), row("のこして おく", "5 6 5 3 2 3", "0e 8e"), R_])
# ラスサビ（別の和音）: 小節のまん中から入る。芯＝跳び下りてから階段で戻る（前奏のリードギターと同じ旋律）
SG.sing("ラスサビ", [row("かぜに", "1' 2 3", "8e"), row("あずけて しまおう", "4 5 6 5 3 2 3 1", "0e 8e"),
                    row("なのか", "2' 3 4", "8e"), row("ぶんの ためいき", "5 6 7 6 5 3 5", "0e 8e"),
                    row("かわり", "1' 2 3", "8e"), row("に ほしを ひとつ", "4 5 6 5 4 5 2", "0e 2e 8e"),
                    row("むねに", "3' 5 6", "8e"), row("いれて かえろう", "7 #5 7 2' 7 #5 7", "0e 8e"),
                    row("また", "1' 2", "8e"), row("げつようびに", "3 4 5 6 5 3", "0e"),
                    row("わらえる", "2' 3 4 5", "8e"), row("ように", "6 7 1'", "0q", 16)])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
LEAD = NT.lead(S, lp=4800, bright=0.0).a                 # 主役は modernLead だけ（重ねのパルスは使わない。辞書の家族の曲と音色を分ける）
GLEAD = S.track("リードギター（クリーン）", "guitar", volume=0.11, pan=0.1, amp="crystal", chorus=0, reverb=0.3, humanPitch=0, sustain=2.0, release=0.5,
                fx=[{"type": "filter", "kind": "highpass", "freq": 160, "q": 0.7}, {"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.25}])
BASS = NT.bass(S)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(-0.08, 0.0, 0.08)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=-0.04, reverb=0.35, sustain=1.6)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 3001), G2.Strummer(GR, S, 3002)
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
# この曲の色: チェレスタの星のまたたき（和音の高い音を、まばらに）
CEL = S.track("チェレスタ（星のまたたき）", "lead", patch="kfbProCeleste", volume=0.15, gainDb=-13, pan=0.22, reverb=0.0, noRestrike=True,
              fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "plate", "mix": 0.34, "size": 3.0, "tone": -0.2, "predelay": 30, "lowcut": 400}, {"type": "widen", "mix": 0.6}])
STARS = ((0, 6, 11), (3, 8, 14), (2, 10), (5, 9, 13))
def star(b, k, v=58):
    ps = sorted(voice(S.chords[b], 86, 4)); pos = STARS[k % 4]
    pn(CEL, b, [(p_, 2, N(ps[(j * 2 + k) % len(ps)]), max(30, v - j * 6 + (k % 3) * 3)) for j, p_ in enumerate(pos)])
# 主役のシンセのフック（歌なしのフック）: 跳び下りてから階段で戻る
HK = ["1':1 2:0.5 3:0.5 5:1 3:1", "5:0.5 6:0.5 5:0.5 3:0.5 2:2", "2':1 3:0.5 4:0.5 5:1 4:1", "3:0.5 2:0.5 1:3"]
def hook(b, k, vel=74): LEAD.bar(b, mv(HK[k % 4], KA, 5, vel))
# 前奏: ラスサビの旋律を、クリーンのリードギターで先に
INTRO = ["R:2 1':0.5 2:0.5 3:1", "4:0.5 5:0.5 6:0.5 5:0.5 3:0.5 2:0.5 3:0.5 1:0.5", "R:2 2':0.5 3:0.5 4:1", "5:0.5 6:0.5 7:1 6:0.5 5:0.5 3:0.5 5:0.5",
         "R:2 1':0.5 2:0.5 3:1", "4:0.5 5:0.5 6:0.5 5:0.5 4:0.5 5:0.5 2:1", "R:2 3':0.5 5:0.5 6:1", "7:0.5 #5:0.5 7:0.5 2':0.5 7:0.5 #5:0.5 7:1"]
# ドラム（素直な生ドラム・はねる16分のあと乗り）。この曲の型
KB = ("X......xX.......", "X.....x.X..x....", "X......xX....x..", "X.....x.X.......")
SB = ("....X.......X...", "....X..o....X..o", "....X.......X.o.", "....X..o....X...")
HB = ("x.xox.xox.xox.xo", "x.x.x.xox.x.x.xo", "x.xox.xox.xox.xO", "x.x.x.xox.x.x.x.")
RB = ("r.r.R.r.r.r.R.r.", "r.rrR.r.r.r.R.rr")
FILLS = [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.........", t="........1.2.3.4.", c=NO),
         dict(k="X.....x.X.......", s="....X...o.o.X.XX", h="x.x.x.x.x.......", t=NO, c=NO),
         dict(k="X.......X..X....", s="....X.......X...", h="x.x.x.x.........", t="..........1.2233", c=NO),
         dict(k="X.......X.......", s="....X.....X.X.X.", h="x.x.x.x.x.......", t="..............44", c=NO)]
BB = ("X--x-o-f--x--o-a", "X--x-o-x--f--o-x", "X----o-x--x-f---", "X--x-o----x--o-a")      # 指弾きのベース（はねる）

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "前奏":                                                # 前奏: ラスサビの旋律をリードギターで。右のギターの分散和音とピアノ → 5小節目からベースとリム
        GLEAD.bar(b, mv(INTRO[i], KA, 4, 74 + (i % 2) * 4)); arp(b, i); piano(b, ((0, 16),) if i < 4 else ((0, 8), (8, 8)), 50 + i)
        if i >= 4: bl(b, "X-------x-----o-"); put_bar(D, b, dict(k="X.......X.......", s="....x.......x...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO))
        if last: put_bar(D, b, FILLS[0])
    elif n == "A倍":                                               # A（倍の速さ）: 一週間をかけぬける。ドラムが倍、左のギターは8分のダウン
        put_bar(D, b, dict(k="X...X...X...X...", s="..X...X...X...X.", h="xxxxxxxxxxxxxxxx", t=NO, c=("c" + "." * 15) if i in (0, 4) else NO))
        bl(b, "X-x-o-x-X-x-o-x-"); clean(b, "D-D-D-D-D-D-D-D-", fe=16); piano(b, ((0, 4), (8, 4)), 54)
        if last: put_bar(D, b, dict(k="X...X...X.......", s="..X...X.X.X.XXXX", h="xxxxxxxx........", t=NO, c=NO))
    elif n == "A":                                                 # A: 階段をのぼる。ドラムなし、ギターの分散和音とピアノ、ベースはのばす
        arp(b, i); piano(b, ((0, 16),), 54); bl(b, "X---------------")
        if last: put_bar(D, b, dict(k="X...............", s="............o.o.", h=NO, t=NO, c=NO))
    elif n in ("静か", "静か2"):                                  # 静か: 夜の屋上。ピアノとギターの分散和音だけ（静か は後半からベースとリム）
        arp(b, i); piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 56); star(b, i, 56)
        if n == "静か" and i >= 4: bl(b, "X-------x-------"); put_bar(D, b, dict(k="X.......X.......", s="............x...", h="x...x...x...x...", t=NO, c=NO))
        if last: put_bar(D, b, FILLS[3] if n == "静か" else FILLS[0])
    elif n in ("サビ1", "サビ2", "ラスサビ"):                       # サビ: はねる16分のあと乗り。サビ2 はライド、ラスサビはライドとハット
        big = n == "ラスサビ"; ride = n in ("サビ2", "ラスサビ")
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4] if not (ride and not big) else NO, t=NO, c=RB[i % 2] if ride else NO))
        bl(b, BB[i % 4]); piano(b, ((0, 8), (8, 8)), 60 + (4 if big else 0))
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); arp(b, i)
        if i == 0 or (big and i == 8): CRASH(b)
        if i % 2 == 1 or big: star(b, i, 52 + (6 if big else 0))
        if n == "サビ1" and i in (3, 7): hook(b, (1, 3)[i == 7], 70)            # 4小節のばす句のすき間に、フックの答え
        if last: put_bar(D, b, FILLS[(1, 2, 2)[("サビ1", "サビ2", "ラスサビ").index(n)]])
    elif n == "語り":                                              # 語り: ファンクの16分。ピアノを短く、ギターは2・4拍の短い「チャッ」
        put_bar(D, b, dict(k=("X..x..x...X..x..", "X..x..x...X...x.")[i % 2], s="....X..o.o..X..o", h="xxXxxxXxxxXxxxXx", t=NO, c=NO))
        bl(b, ("X--x--x-o-x--x-a", "X--x--x-o-x-x--a")[i % 2]); piano(b, ((0, 2), (6, 2), (10, 2)), 54)
        clean(b, "....D-......D-..", st=SR)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[3])
    elif n == "A2":                                                # A2: 左のかき鳴らし（間をあける）・右の分散和音・はねる16分を小さく
        put_bar(D, b, dict(k=KB[i % 4], s="....x.......x...", h=HB[i % 4], t=NO, c=NO)); bl(b, BB[i % 4])
        clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---", "D-----u---u-d-u-")[i % 3]); arp(b, i); piano(b, ((0, 6), (6, 10)), 52)
        if last: put_bar(D, b, FILLS[1])
    elif n == "フック":                                            # フック（歌なし）: 主役のシンセのフック
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4], t=NO, c=("c" + "." * 15) if i in (0, 4) else NO)); bl(b, BB[i % 4])
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); arp(b, i); piano(b, ((0, 8), (8, 8)), 54); hook(b, i, 78)
        if last: put_bar(D, b, FILLS[2])
    elif n == "B":                                                 # B: ライドで刻んで、だんだん厚く
        put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=NO, t=NO, c=RB[i % 2])); bl(b, BB[i % 4])
        clean(b, ("D-d-D-d-D-dud-d-", "D-d-D-dud-D-d-du")[i % 2], fe=16); arp(b, i); piano(b, ((0, 8), (8, 8)), 56 + i * 2)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[0])
    elif n == "終わり":                                            # 終わり: 楽器が1つずつ抜けて、ピアノだけが残る（ドラム → ギター → ベース → 最後はピアノ）
        piano(b, ((0, 16),) if i >= 4 else ((0, 8), (8, 8)), 58 - max(0, i - 3) * 3)
        if i < 5: star(b, i, 54 - i * 3)
        if i < 2: put_bar(D, b, dict(k=KB[i % 4], s=SB[i % 4], h=HB[i % 4], t=NO, c=("c" + "." * 15) if i == 0 else NO)); hook(b, i, 70)
        if i < 4: clean(b, ("D-d-D-dud-D-d-du", "D---------------")[i >= 2], fe=16); arp(b, i)
        if i < 6: bl(b, BB[i % 4] if i < 2 else "X-------x-------" if i < 4 else "X---------------")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
mark(GLEAD, chain(RUN_LEGATO, LONG_DIM))
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
S.fade_out = 0
S.desc = ("仮: える姉さんの曲 14（名前は歌詞に入れない）。眠れない辞書のバンド（98・ハ長調・はねる16分のあと乗り・約4分2秒）。重音テト（キュート）。"
          "金曜日の夜、屋上で一週間のため息を風にあずける。ラスサビの旋律をリードギターで先に聞かせて始まり、楽器が1つずつ抜けてピアノだけが残る。")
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
        if x["scene"] in ("静か", "静か2", "A"): mk += "?"
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "pre"):
            if L_ >= 1.5 or (k == "pre" and L_ >= 1): mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 14, "bridge": 6, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.15, slash=0.4, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": 0.02, "chorus": 0.12, "bridge": -0.16}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.06 if n_ == "ラスサビ" else -0.03 if n_ == "サビ1" else 0)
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
