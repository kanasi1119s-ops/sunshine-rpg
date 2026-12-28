#!/usr/bin/env python3
# 【止めた曲・未完成・送っていない】2026-12-28 15:09「強いて言うなら、編曲のレベルが低い」を受けて止めた。台本だけ。歌も書き出しもしていない。使うときは、流れと編曲から作り直す
# U17-71「避雷針」（仮）— 重音テト（クリア）の、大きくゆれるラウドロック。8分の12（3つずつゆれる）・100・ロ短調。116小節・約4分40秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」（題材・ジャンル・歌詞は、こちらで決めた）。同じ日の「ラウド系のプロ用音源を20ぐらい作りましょう」で作った音を使う
# 物語: 町でいちばん高い所に立つ、鉄の棒。雨の日だけ、役に立つ。町の人は、窓をしめて、雷をきらう。でも「わたし」は知っている。きみは、だれかに、ふれたいだけ。
#   落ちておいで。だれの屋根にもふれないで、いちばん痛いところを、わたしにぜんぶくれればいい。あした、わたしは降ろされる。新しい塔が建つ。今夜が、さいごの嵐。
#   百万分の一秒だけ、空と地面がつながって、わたしときみは、ひとつになる。朝、町の人が見上げると、折れた鉄の先に、花の形の焦げあとが、ひとつ。
# この曲だけのもの:
#   ① 光ってから、鳴るまでの間。はじめは、光（ガラスの音）から音（全員の一撃）まで、7拍ある。嵐が近づくと、6・5・4・3・2・1拍と、短くなる。最後のサビの頭で、光と音が、はじめて同時に鳴る（ほんとうの雷と同じ）
#      サビの前の歌は、その間を数える（いち・に・さん、まだ遠い → いち・に、もう近い）
#   ② 旋律が、いなずまの形。まっすぐ上がったり下がったりせず、上・下・上・下と、折れまがりながら動く
#   ③ 「ひとつになる」の「なる」で、1回だけ、長調になる（レが、レ♯に）
#   ④ 曲の最後は、遠くで1つ光って、7拍あとに、小さく鳴る（きみは、また遠くにいる）
# 使わないもの: クラップ・上がっていく効果音・やまびこ・歌をなぞるリード・刻みで始まる前奏・オーケストラの楽器・ギターのビブラート・はねるリズム（ジャズのようなゆれ方。3つの8分は、いつもまっすぐ同じ長さ）
# 使い方: python3 u17_71_hiraishin.py sing [voc・dbl1・dbl2・voc2・voc3] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
GT.TU.update({6: 35, 5: 42, 4: 47, 3: 52, 2: 56, 1: 61})      # 低いシ・ファ♯・シ・ミ・ソ♯・ド♯
TITLE = "避雷針（仮）"; BPM = 100; T = 1 / 3
SC = [("光と音", 8), ("嵐", 8), ("鉄の棒", 8), ("まだ遠い", 6), ("落ちておいで", 14), ("雲の下", 4), ("窓の町", 8), ("もう近い", 6), ("こげてもいい", 14), ("今夜が最後", 8), ("ゼロ", 6), ("ひとつになる", 16), ("白", 1), ("朝", 9)]
KIND = {"光と音": "intro", "嵐": "solo", "鉄の棒": "verse", "まだ遠い": "pre", "落ちておいで": "chorus", "雲の下": "solo", "窓の町": "verse", "もう近い": "pre", "こげてもいい": "chorus", "今夜が最後": "bridge", "ゼロ": "solo", "ひとつになる": "chorus", "白": "bridge", "朝": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song71", seed=71, tail=7.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z
for n, p in dict(kt=126, k2=124, pc=21, bs=129, b2=29, sub=36, rf=133, gl=135, gr=134, cl=138, am=53, ld=48, l2=48, hs=139, gm=140, ss=79, cho=86, pad=85, air=84, pno=62, ps=63, gp=81, bell=83, imp=103, mel=88).items(): s.use(n, p, **(dict(opt=dict(pump=0, close=1)) if n == "ss" else dict(opt=dict(echo=0)) if n == "gp" else {}))
RF = "Bm|Bm|G|A|Bm|Bm|Cmaj7|F#7sus4"; V1 = "Bm7|Bm7|Gmaj7|Gmaj7|Dadd9|A/C#|Em7|F#7sus4"; PR = "Gmaj7|A|F#m7|Bm7|Em9|F#7sus4"; CO = "G|A|Bm7|D/F#|Gmaj7|A|Cmaj7|F#7sus4 F#7|G|A|F#m7|Bm7"
k.chords({"光と音": "Bm7|Gmaj7|Em9|Bm7|Gmaj7|Em9|Cmaj7|F#7sus4", "嵐": RF, "鉄の棒": V1, "まだ遠い": PR, "落ちておいで": CO + "|Gmaj7|A", "雲の下": "Bm|G|Em7|F#7sus4", "窓の町": V1, "もう近い": PR, "こげてもいい": CO + "|Gmaj7|F#7sus4", "今夜が最後": "Gmaj7|Gmaj7|Dadd9|Dadd9|Em9|Em9|F#m7|F#7sus4",
          "ゼロ": "Bm|Bm|G|A|Cmaj7|F#7sus4", "ひとつになる": "G|A|Bm7|D/F#|Gmaj7|A|Cmaj7|F#7sus4 B|B|G|A|F#m7|Bm7|Em9|D/F#|D/F#", "白": "B", "朝": "Badd9|G#m7|Emaj7|F#sus4|Badd9|Emaj7|B/F# B/F# F#sus4 F#|Badd9|Badd9"})
# ============ 歌（t＝1拍の3分の1。「~」＝前の音をのばす。「って」の「っ」は、短い休み） ============
HK = "F#5お1 D5い2t E5で4t B4こ1t B4こ1t D5え1t | E5お1 C#5ち2t D5て1t E5お2t F#5い1t A5で1"; UP = "B4お1t D5ち1t E5て1t"
SING = {
    "光と音": " | ".join(["r4"] * 8), "嵐": " | ".join(["r4"] * 8),
    "鉄の棒": "r1t F#4ま1t A4ち1t B4で1 B4い1t C#5ち1t D5ば1t C#5ん2t B4た1t | A4か1 F#4い2t r1t F#4と1t A4こ1t B4ろ1t A4に1 | r1t F#4わ1t A4た1t B4し2t D5わ1t C#5た1t r1t B4て1t A4い2t F#4る1t | ~1 r3 | "
             "r1t A4あ1t B4め1t D5の1 D5ひ1t C#5だ1t D5け1t E5や2t D5く1t | C#5に1 r1t B4た1t C#5つ1t ~1 r1 | r1t B4な1t D5ま1t E5え1 D5の1t B4な1t D5い1t B4て1t A4つ1t B4の1t | C#5ぼ1 B4お1 r2",
    "まだ遠い": "r1t B4ひ1t D5か1t r1t D5て1t E5か1t F#5ら1 r1t D5な1t E5る1t | E5ま1 C#5で2t A4お1t ~1 r1 | r1t C#5ゆ1t E5び1t E5で1 C#5か1t E5ぞ1t F#5え1t E5て1 | D5ま1t r1t D5て1t E5い2t D5る1t ~1 r1 | "
              "r1 E5い1t E5ち2t F#5に1 G5さ2t F#5ん1t | r1 r1t C#5ま1t E5だ1t F#5と1t E5お1t C#5い1t " + UP,
    "落ちておいで": HK + " | ~1 r2t B4だ1t C#5れ1t D5の1t D5や1t E5ね1t D5に1t C#5も1t | D5ふ1 F#5れ2t E5な1t D5い2t A4で4t | r1t B4き1t C#5み1t D5の1 D5い1t E5ち1t F#5ば1t E5ん1t F#5い2t | A5た1 F#5い2t E5と1t E5こ2t D5ろ1t C#5お1 | r1t B4わ1t B4た1t D5し1t E5に2t G5ぜ1 F#5ん1t E5ぶ2t | E5く2t D5れ1t C#5れ2t B4ば1t C#5い2t A#4い1t " + UP + " | "
                + HK + " | ~1 r2t B4わ1t C#5た1t E5し1t E5わ1t F#5こ1t E5こ1t C#5に1t | D5た2t r1t F#5て1 E5い1 D5る1 | ~2 r2 | r4",
    "雲の下": "r4 | r4 | r4 | r4",
    "窓の町": "r1t F#4ま1t A4ち1t B4の1 r1t B4ひ1t C#5と1t D5わ1 | B4ま1t C#5ど1t D5お1t C#5し1 B4め2t A4て1t ~1 | r1t F#4か1t A4み1t B4な1t B4り1t D5お1t C#5き1t B4ら1t r1t B4て1t A4い1t F#4る1t | ~1 r3 | "
             "r1t A4で1t B4も1t r1t D5わ1t D5た1t E5し1 F#5わ2t r1t | E5し1t r1t E5て1t D5い1t C#5る2t ~1 r1 | r1t B4き1t D5み1t E5わ1 D5た1t E5だ1t r1t D5ふ1t E5れ1t F#5た1t | E5い1 C#5だ2t B4け1t ~1 r1",
    "もう近い": "r1t B4ひ1t D5か1t r1t D5て1t E5か1t F#5ら1 r1t D5な1t E5る1t | E5ま1 C#5で2t A4が1t ~1 r1 | r1t C#5す1t C#5こ1t E5し1t E5ず1t E5つ1t r1t C#5み1t E5じ1t F#5か1t E5く2t | D5な1 E5る2 r1 | "
              "r1 E5い1t E5ち2t F#5に1 r1 | r1t F#5も1t E5お1t F#5ち1t E5か1t C#5い1t r1 " + UP,
    "こげてもいい": HK + " | ~1 r2t B4こ1t C#5げ1t D5て1t D5も1t E5い1t D5い1t C#5お1t | D5れ1 F#5て2t E5も1t D5い2t A4い4t | r1t B4き1t C#5み1t D5の1t D5い1t E5ち1t F#5ば1t E5ん1t F#5さ1t A5び1 | F#5し2t E5い1t E5と1t E5こ1t D5ろ1t C#5お1 r1 | r1t B4わ1t B4た1t D5し1t E5の2t G5な1 F#5か1t E5に2t | E5と2t D5お1t C#5し2t B4て1t C#5い2t A#4け1t " + UP + " | "
                + HK + " | ~1 r2t B4だ1t C#5れ1t E5も1t E5し1t F#5ら1t E5な1t C#5い1t | D5こ1 F#5い1 E5で2t E5い1t D5い1 | ~2 r2 | r4",
    "今夜が最後": "r1t B4あ1t B4し1t A4た1 r1t F#4わ1t B4た1t D5し1t B4わ2t | B4お1t A4ろ1t B4さ1t F#4れ1 F#4る1 r1 | r1t A4あ1t A4た1t D5ら1t C#5し1t A4い1t r1t A4と1t E5お1t D5が1 | r1t A4た1t B4つ1t C#5か1 B4ら2t A4と1t ~1 | "
               "r1t B4だ1t D5か1t E5ら1 r1t D5こ1t E5ん1t F#5や1t E5が2t | G5さ1 F#5い1t E5ご1t D5の1t E5よ1 B4る1 | ~1 r1 C#5ね1 E5え1 | r1t F#5き1t F#5い1t E5て1 C#5る1 r1",
    "ゼロ": "r4 | r4 | r4 | r4 | r4 | r3 " + UP,
    "ひとつになる": HK + " | ~1 r2t B4そ1t C#5ら1t D5と1t D5じ1t E5め1t D5ん1t C#5が1t | D5つ1 F#5な2t E5が1t D5る2t A4よ4t | r1t B4ひゃ1t C#5く1t D5ま1t D5ん1t E5ぶ1t F#5ん1t E5の1t r1t F#5い1t F#5ち2t | A5びょ1 F#5お2t E5だ1t C#5け2 | r1t B4わ1t B4た1t D5し1t E5と2t G5き1 F#5み1t E5わ2t | E5ひ2t D5と1t C#5つ2t B4に1t D#5な1 F#5る1 | ~2 r1 " + UP + " | "
                + HK + " | ~1 r2t B4こ1t C#5わ1t E5れ1t E5て1t F#5し1t E5ま1t C#5う1t | D5ほ1 F#5ど1 E5ふ2t D5れ1t D5て1 | ~1 r1t B4ふ1t E5れ1t G5て2 | ~2t r1t D5ふ1t F#5れ2t A5て2 | ~3 r1",
    "白": "r4",
    "朝": "r4 | r1t B4あ1t B4さ1t r1t D#5ま1t C#5ち1t B4の1 r1t B4ひ1t C#5と1t | D#5が1 r1t C#5み1t D#5あ1t C#5げ1t B4た1t G#4ら1t ~1 | r1t F#4お1t B4れ1t C#5た1 B4て1t C#5つ1t B4の1t F#4さ1t G#4き1t B4に1t | ~1 r2 r1t F#4は1t B4な1t | C#5の1 D#5か1t C#5た1t B4ち1t G#4の1 r1t B4こ1t D#5げ1t | C#5あ1t B4と1t G#4が1t r1 B4ひ1 A#4と1 | B4つ3 r1 | r4"}
NOTES = k.sung(SING); k.lead(NOTES)
_vo = k.voice
def voice_(c, reg="mid", lo=55, hi=74, n=4, root=False, avoid=()):
    """長7の和音では根音を、短9の和音では9度を、上の方で鳴らさない（ほかのパートと、半音でぶつかるから）"""
    r, q, nm, bs = split_(c); return _vo(c, reg, lo, hi, n, root, tuple(avoid) + tuple((r + x) % 12 for x in {"maj7": (11,), "maj9": (11,), "m9": (3,)}.get(nm, ())))
k.voice = voice_
# ============ 道具（1小節＝12の8分） ============
RG = np.random.default_rng(71); HOLD = "O___________"
def H2(b): return HOLD if len(k.cs(b)) == 1 else "O_____O_____"
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
def ch(st, b, pat, v, n=4, lo=55, hi=74, gate=.95, **o): k.comp(st, b, pat, v=v, reg=o.pop("reg", "ss"), n=n, lo=lo, hi=hi, gate=gate, **o)
WS = {"Bm": "0-0-0-2-6-x", "Bm7": "0-0-0-2-6-8", "B": "0-0-0-2-7-x", "Badd9": "0-0-0-2-7-0", "G": "8-8-8-7-x-x", "Gmaj7": "8-8-8-7-10-x", "A": "10-10-10-9-x-x", "D/F#": "7-3-3-2-x-x", "Cmaj7": "1-1-1-0-3-x", "F#7sus4": "7-7-7-7-8-x", "F#7": "7-7-7-6-8-x", "F#m7": "7-7-7-5-8-x", "Em7": "5-5-5-3-6-x", "Em9": "5-5-5-3-6-x", "Dadd9": "3-3-3-0-x-x", "A/C#": "2-3-2-0-x-x", "C": "1-1-1-0-x-x"}      # 歪みの和音（低い3本＋3度・7度）
P5 = {"C": 1, "Bm": 0, "Bm7": 0, "B": 0, "G": 8, "Gmaj7": 8, "A": 10, "Cmaj7": 1, "F#7sus4": 7, "F#7": 7, "F#m7": 7, "Em7": 5, "Em9": 5, "D/F#": 7}
for c_, sh_ in WS.items(): assert {(GT.TU[6 - i] + int(f)) % 12 for i, f in enumerate(sh_.split("-")) if f != "x"} <= set(pcs(c_)), (c_, sh_)
rf, gl, gr, cl, am, ld, l2 = (s.gtr(n, 7100 + i) for i, n in enumerate(("rf", "gl", "gr", "cl", "am", "ld", "l2")))
def pw(c): f = P5[c]; return f"{f}-{f}-{f}-x-x-x" if c != "D/F#" else "7-3-3-x-x-x"
def strum(g, b, pat, v, D=None, sp=.011, end=12):
    """12の8分。D/d 下へ・u 上へ（細い弦だけ）。鳴らしたら、次までのばす"""
    q = k.cs(b); w = 12 // len(q)
    for i, c in enumerate(q):
        sh = (D or WS.get)(c); L = sorted(g.fr(sh), reverse=True); I = [j for j, x in enumerate(pat) if x != "." and i * w <= j < (i + 1) * w]
        for n, j in enumerate(I): nx = I[n + 1] if n + 1 < len(I) else min(end, (i + 1) * w); x = pat[j]; g.strum(b * 4 + j * T, (nx - j) * T * .98, sh, "D" if x in "Dd" else "U", v * {"D": 1.08, "d": .88, "u": .76}[x] + RG.normal(0, 2), sp, only=L if x in "Dd" else L[-4:])
def riff(b, pat, run=(), v=108):
    """低い弦のリフ: 和音の根音の5度の塊 ＋ 小節の終わりの、1本の弦の動き（run＝[(12の何番目, フレット)]）"""
    strum(rf, b, pat, v, pw, .006, end=run[0][0] if run else 12); [rf.note(b * 4 + j * T, T * .95, 6, f, v - 4) for j, f in run]
for g_ in (ld, l2, am): g_.TU = {6: 40, 5: 45, 4: 50, 3: 55, 2: 59, 1: 64}      # 旋律のギターは、ふつうの合わせ方（高い所まで届く）
def pos(g, p, near=9, lo=1, hi=4):
    assert any(0 <= p - g.TU[x] <= 22 for x in range(lo, hi + 1)), ('ギターで弾けない高さ', p)
    return min(((x, p - g.TU[x]) for x in range(lo, hi + 1) if 0 <= p - g.TU[x] <= 22), key=lambda y: abs(y[1] - near))
def lick(g, b, t, v=96, lo=1, hi=4, near=9):
    """音:長さ（t＝3分の1拍）。^ 全音チョーキング（上げたまま）、/ 下からすべって入る"""
    q = b * 4.0
    for w in t.split():
        n, d = w.split(":"); d = float(d[:-1]) / 3 if d.endswith("t") else float(d); m = n.rstrip("^/")
        if m != "r":
            st, f = pos(g, n2m(m), near, lo, hi); near = .6 * near + .4 * f; a = v + (6 if abs(q - round(q)) < .01 else 0) + RG.normal(0, 2)
            if "/" in n: g.note(q, .1, st, max(0, f - 2), v - 14); g.note(q + .1, d * .98 - .1, st, f, a)
            elif "^" in n: g.note(q, d * .98, st, f - 2, v + 3, 2, .14)
            else: g.note(q, d * .98, st, f, a)
        q += d
def zig(st, b, order, v, lo=59, hi=80, n=5, L=2.4, g=None):
    """いなずまの形のアルペジオ（数字＝下から何番目）。g を渡すと、ギターで弾く"""
    for i, x in enumerate(order):
        if x == ".": continue
        q = b * 4 + i * T; V = sorted(k.voice(k.at(q + 1e-6), "zig" + st, lo, hi, n)); p = V[int(x) % len(V)] + (12 if int(x) >= len(V) else 0); a = v + (8 if i % 3 == 0 else 0) + RG.normal(0, 3); sg = 4 / len(k.cs(b)); e = min(L, (int(i * T / sg + 1e-6) + 1) * sg - i * T)
        if g: g.note(q, e, *pos(g, p, 7, 1, 5), a)
        else: s.add(st, q + RG.normal(0, .005), e, p, a)
def lh(b, pat, v, st="pno", lo=28):
    """左手: r 根音・R 1オクターブ上・5 5度"""
    N = len(pat)
    for i, x in enumerate(pat):
        if x in ".-": continue
        L = 1
        while i + L < N and pat[i + L] == "-": L += 1
        c = k.at(b * 4 + i * 4 / N + 1e-6); r = k.rt(c, lo); s.add(st, b * 4 + i * 4 / N, L * 4 / N * .98, r + {"r": 0, "R": 12, "5": 7 if (r + 7) % 12 in pcs(c) else 12}[x], v + (5 if i == 0 else -3) + RG.normal(0, 2))
FL, TH = [], []
def flash(beat, v=96, far=0.0):
    """光: ガラスの音が、折れまがって落ちる（0.1秒の中に5つ）"""
    V = sorted(k.voice(k.at(beat + 1e-6), "flash", 84, 101, 4)); O = [V[-1], V[0], V[-1 if len(V) < 3 else 2], V[1], V[0]]
    for j, p in enumerate(O): s.add("gp", beat + j * .045, 1.6, p, v - j * 5)
    s.add("bell", beat, 4.0, V[-1], v - 14); FL.append((beat, v / 100, far))
def thunder(beat, L=3.0, v=112, soft=False):
    """音: 全員の一撃"""
    b = int(beat // 4 + 1e-6); c0 = c = k.at(beat + 1e-6); c = {"Gmaj7": "G", "Em9": "Em7", "Bm7": "Bm", "Cmaj7": "C"}.get(c, c)      # 一撃は、にごらない形で
    if not soft: [g.strum(beat, L, sh, "D", v, .008) for g, sh in ((rf, pw(c) if c in P5 else WS[c]), (gl, WS[c]), (gr, WS[c]))]; [s.hit("kt", beat, x, w) for x, w in (("K", 122), ("S", 116), ("C1", 114), ("T4", 104))]; s.hit("k2", beat, "K", 112); s.add("bs", beat, L, k.rt(c, 28), v); [s.add("pno", beat, L, k.rt(c, 28) + o, v - 14) for o in (0, 12)]; [s.add("hs", beat, min(L * .8, 4 - beat % 4), p, 86) for p in k.voice(c0, "ss", 55, 74, 4)]
    s.add("sub", beat, L, k.rt(c, 26), 90 if not soft else 66); s.add("imp", beat, 3.5, 36, 104 if not soft else 70); TH.append((beat, 1.0 if not soft else .5))
# ============ 1. 光と音（7拍・6拍・5拍） ============
B = AT["光と音"]; Z = ("021324132031", "0.2.1.3.2.1.", "024135243021")
for i in range(8):
    b = B + i; zig("cl", b, Z[i % 2] if i < 6 else Z[2], 70 + i * 2, 57, 78, 5, 2.6, g=cl); ch("air", b, HOLD, 44 + i, 3, 60, 77); (i % 2 == 0 or i == 7) and s.add("ps", b * 4, 7.0 if i < 6 else 3.8, k.rt(k.ch(b), 28), 58)
for a, h, L in ((0, 7, 3.6), (12, 18, 3.6), (24, 29, 2.6)): flash(B * 4 + a, 100); thunder(B * 4 + h, L, 108)
s.dr("kt", B + 7, T2="......o.....", T3=".......oo...", T4=".........ooo", S="..........oo", v=.9)
# ============ 2. 嵐 ============
KR, SR_2 = ("O....OO..O..", "O..O.O...O.O"), ("......O.....", "......O...-.")
def band(b, i, v=100, end=False):
    """リフの場面の、太鼓・ベース"""
    j = i % 2; dr("kt", b, K=KR[j], S=SR_2[j] if not end else "......O.oooo", RD="x..x..x..x..", v=1.0); dr("k2", b, K=KR[j], S=SR_2[j].replace("-", "."), v=.84); k.bl("bs", b, "r----rr--r--" if j == 0 else "r--r-r---i--" if not end else "r--r-rr-.i..", v, gate=.97); s.add("sub", b * 4, 3.8 if j == 0 else 2.9, k.rt(k.ch(b), 26), 86)
RUN = ((), ((9, 3), (10, 2), (11, 0)), (), ((9, 10), (10, 7), (11, 3)), (), ((9, 5), (10, 3), (11, 2)), (), ((9, 7), (10, 5), (11, 3)))
B = AT["嵐"]; ZG = ("F#5:1 D5:2t E5:1t C#5:1 D5:1t B4:2t", "F#5:1 B5:2t A5:1t F#5:2", "D5:1 B4:2t D5:1t G5:1 F#5:1t D5:2t", "E5:1 C#5:2t E5:1t A5:2", "F#5:1 D5:2t E5:1t C#5:1 D5:1t B4:2t", "F#5:1 B5:2t C#6:1t D6:2", "B5:1 G5:2t E5:1t B5:1 G5:1", "F#5:1 E5:1 C#5:1 B4:1")
for i in range(8):
    b = B + i; band(b, i, 106, i == 7); riff(b, ("D....DD..D..", "D..D.D......")[i % 2], RUN[i], 110); strum(gl, b, "D.....D.....", 96); strum(gr, b, "D.....D.....", 98); lick(ld, b, ZG[i], 104); ch("hs", b, "O____OO__O__" if i % 2 == 0 else "O__O_O______", 78); ch("cho", b, HOLD, 62, 3, 57, 74); lh(b, "r-----R-----", 88)
s.hit("kt", B * 4, "C1", 114); s.hit("kt", (B + 4) * 4, "C2", 106)
# ============ 3・7. Aメロ（澄んだギターと、低い音だけ → 2番は、少し人がふえる） ============
def verse(B, two=False):
    for i in range(8):
        b = B + i; j = i % 2; zig("cl", b, ("0.2.1.3.2.1.", "0.3.1.2.3.1.")[j] if not two else ("021324132031", "0.2.1.3.2413")[j], 76 + i, 57, 76, 5, 2.4, g=cl); k.bl("b2" if not two else "bs", b, ("r-----------", "r--------5--")[j] if not two else ("r-----r--r--", "r-----r--5-i")[j], 88 + i + two * 6, gate=.97); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 74 + i)
        dr("pc", b, K=("o....o......", "o....o...o..")[j], SS="......x.....", H="x--x--x--x--" if i >= 2 or two else "............", v=.76 + i * .015); ch("pad", b, HOLD, 48 + i + two * 4, 3, 55, 72)
        if two: dr("kt", b, K="O....O......", S="......o.....", v=.72 + i * .02); ch("pno", b, ("O_____O_____", "O_____O__O__")[j], 70 + i, 4, 55, 74); i >= 4 and strum(gl, b, "D.....D.....", 74 + i * 2)
    s.dr("kt", B + 7, T3="........o...", T4=".........ooo" if two else "..........oo", v=.7)
verse(AT["鉄の棒"])
# ============ 4・8. 数える（光 → いち・に・さん → 音） ============
def count(B, D, two=False):
    for i in range(6):
        b = B + i; w = i * 2 + two * 5
        if i < 4:
            j = i % 2; ch("pno", b, "O__O__O__O__", 74 + w, 4, 55, 74, .9); lh(b, "r-----R-----", 78 + w); k.bl("bs", b, ("r--r--r--r--", "r--r--r--7--")[j], 94 + w, gate=.96); dr("kt", b, K="O..o..O..o..", SS="......x....." if not two else "............", S="............" if not two else "......o.....", RD="x..x..x..x..", v=.72 + i * .05); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 80); ch("cho", b, HOLD, 50 + w * 1.5, 3, 57, 74); strum(gl, b, "D.....D.....", 82 + w); strum(gr, b, "D...........", 84 + w); zig("cl", b, "0.2.1.3.2.1.", 78, 57, 76, 5, 2.0, g=cl)
        elif i == 4: flash(b * 4, 104); [s.add("ps", b * 4 + q, .9, k.rt("Em9", 40), 74 + q * 3) for q in range(1, D)]; ch("air", b, HOLD, 50, 3, 60, 77)      # 数えるあいだは、しん、とする
    thunder((B + 4) * 4 + D, 2.6 if D == 4 else 1.0, 110); b = B + 5
    if D == 3: thunder(b * 4, 2.6, 106)
    ch("cho", b, "O________...", 66, 3, 57, 74); s.dr("kt", b, S="..........oo" if not two else "........oooo", T3="......o.o...", T4=".........o.o", v=.88)
    for st in ("gl", "gr", "rf", "bs", "cho", "pno", "hs", "sub"): k.cut(st, b * 4 + 3.0, b * 4 + 4)
count(AT["まだ遠い"], 4)
# ============ 5・9・12. サビ ============
KC, SC_ = ("O.....O.O...", "O....OO.O..."), ("...O.....O..", "...O.....O.-")
def full(b, i, lv, end=False, hold=False):
    """全員。2小節で1まわり。end＝まわりの終わり（休みを作る）・hold＝大きくのばす"""
    j = i % 2; v = lv * 3; two = len(k.cs(b)) == 2; p = "D.....D..D.." if j == 0 else "D.....D.D..."
    if end: p = "D.....D....."
    if hold: p = "D..........." if not two else "D.....D....."
    dr("kt", b, K=KC[j], S=SC_[j] if not end else "...O.....ooo", RD="x..x..x..x..", v=.98 + lv * .02); dr("k2", b, K=KC[j], S=SC_[j].replace("-", "."), v=.78 + lv * .05); lv and s.hit("kt", b * 4, "C2", 84)
    strum(gl, b, p, 98 + v); strum(gr, b, p, 100 + v); riff(b, "D.....D....." if two or j else "D....DD.....", (), 100 + v); k.bl("bs", b, ("r-----r--r--", "r----rr--r-i")[j] if not two else "r-----r-----", 106 + v, gate=.97); s.add("sub", b * 4, 1.9 if two else 3.8, k.rt(k.ch(b), 26), 86); two and s.add("sub", b * 4 + 2, 1.9, k.rt(k.ch(b, 1), 26), 86)
    ch("hs", b, H2(b) if not end else "O_____O__...", 80 + v); ch("cho", b, H2(b), 66 + v * 2, 4, 57, 76); ch("pno", b, "O__O__O__O__" if not hold else H2(b), 88 + v, 4, 55, 74, .92); lh(b, "r-----R-----", 90 + v); lv and ch("ss", b, H2(b), 80 + v); zig("gm" if lv > 1 else "cl", b, Z[0] if j == 0 else "0.2.1.3.2.1.", 70 + v, 62, 81, 5, 1.0, g=None if lv > 1 else cl)
B = AT["落ちておいで"]; [full(B + i, i, 0, i in (3, 7, 11)) for i in range(14)]; [s.hit("kt", (B + i) * 4, "C1", 110) for i in (0, 4, 8, 12)]
for i, t in ((3, "r:2 D5:1 F#5:1"), (7, "r:3 F#5:1t A#5:1t C#6:1t"), (12, "F#5:1 D5:2t E5:1t B4:1 D5:1t F#5:2t"), (13, "E5:1 C#5:2t E5:1t A5:1 C#6:1")): lick(ld, B + i, t, 102)
# ============ 6. 雲の下 ============
B = AT["雲の下"]
for i in range(4): b = B + i; band(b, i, 108, i == 3); riff(b, ("D....DD..D..", "D..D.D......")[i % 2], RUN[(0, 3, 0, 7)[i]] if i % 2 else (), 112); strum(gl, b, "D.....D.....", 98); strum(gr, b, "D.....D.....", 100); lick(ld, b, ("F#5:1 B5:2t A5:1t F#5:1 D5:1", "G5:1 B5:2t D6:1t B5:2", "D6:1 B5:2t G5:1t E5:1 G5:1", "F#5:1 E5:1 C#5:1 r:1")[i], 106); lick(l2, b, ("D5:1 F#5:2t E5:1t D5:1 B4:1", "D5:1 G5:2t B5:1t G5:2", "G5:1 G5:2t E5:1t B4:1 E5:1", "C#5:1 B4:1 F#4:1 r:1")[i], 96); ch("hs", b, "O____OO__O__" if i % 2 == 0 else "O__O_O______", 82); lh(b, "r-----R-----", 90)
s.hit("kt", B * 4, "C1", 112)
verse(AT["窓の町"], True); count(AT["もう近い"], 3, True)
B = AT["こげてもいい"]; [full(B + i, i, 1, i in (3, 7, 11), i == 13) for i in range(14)]; [s.hit("kt", (B + i) * 4, "C1", 112) for i in (0, 4, 8, 12)]
for i, t in ((3, "r:2 F#5:1 A5:1"), (7, "r:3 A#4:1t C#5:1t E5:1t"), (12, "B5:1 F#5:2t G5:1t D5:1 F#5:1t B5:2t"), (13, "A5:1 F#5:1 E5:1 C#5:1")): lick(ld, B + i, t, 104); i >= 12 and lick(l2, B + i, ("D5:1 D5:2t E5:1t B4:1 D5:1t F#5:2t", "F#5:1 C#5:1 B4:1 F#4:1")[i - 12], 94)
# ============ 10. 今夜が最後（台風の目） ============
B = AT["今夜が最後"]
for i in range(8):
    b = B + i; lh(b, "r-----------" if i % 2 == 0 else "r-----5-----", 58 + i * 2, "ps"); zig("ps", b, ("0.2.1.3.2...", "0.1.3.2.....")[i % 2], 56 + i * 2, 57, 76, 4, 2.6); ch("air", b, HOLD, 48 + i, 3, 60, 77); i >= 4 and ch("cho", b, HOLD, 40 + i * 2, 3, 57, 74)
    lick(am, b, ("B4:4", "D5:2 F#5:2", "A4:4", "E5:2 D5:2", "G4:4", "B4:2 D5:2", "C#5:4", "B4:2 C#5:2")[i], 84, near=8)
k.quiet((B + 8) * 4 - 1.0, (B + 8) * 4, keep=())
# ============ 11. ゼロ（光と音の間が、2拍 → 1拍 → 半分 → …） ============
B = AT["ゼロ"]
for i, (a, h) in enumerate(((0, 2), (4, 6), (8, 9), (12, 13))): flash(B * 4 + a, 104); thunder(B * 4 + h, (1.95, 1.95, 2.9, 2.9)[i], 112)
for i in (0, 1): b = B + i; s.dr("kt", b, K="......O..O.O", S=".........O..", T4="..........oo" if i else "............", v=.95); k.bl("bs", b, ".........r-r", 108); [rf.note(b * 4 + j * T, T * .95, 6, f, 108) for j, f in ((9, 0), (10, 1), (11, 3))]
for i in (2, 3): b = B + i; s.dr("kt", b, K="...O.O..O..O", S="......O.....", RD="...x..x..x..", v=1.0); s.dr("k2", b, K="...O.O..O..O", S="......O.....", v=.9)
for i in (4, 5):
    b = B + i; n = 4 if i == 4 else 3
    for q in range(n): flash(b * 4 + q, 92 + i); thunder(b * 4 + q + (.34 if i == 4 else .17), .6, 104 + q * 2)
    s.dr("kt", b, S="..o..o..o..o" if i == 4 else "oooooooooo..", v=.86); k.bl("bs", b, "r--r--r--r--" if i == 4 else "r--r--r--...", 110); s.add("sub", b * 4, 3.6 if i == 4 else 2.8, k.rt(k.ch(b), 26), 88); ch("cho", b, HOLD if i == 4 else "O________...", 70 + i * 2, 4, 57, 76)
k.quiet((B + 6) * 4 - 1.0, (B + 6) * 4, keep=())
# ============ 12. ひとつになる（光と音が、はじめて、同時に鳴る） ============
B = AT["ひとつになる"]; flash(B * 4, 112); TH.append((B * 4, 1.0)); s.add("imp", B * 4, 3.5, 36, 112); [full(B + i, i, 2, i in (3, 12), i in (7, 8, 13, 14)) for i in range(15)]; [s.hit("kt", (B + i) * 4, "C1", 116) for i in (0, 4, 8, 9, 13)]; s.hit("kt", B * 4 + 30, "C1", 114)
for i, t in ((3, "r:2 A5:1 D6:1"), (7, "r:2 D#5/:1 F#5:1"), (8, "F#5:1 B5:2t C#6:1t B5:2"), (13, "B4:1 E5:2t G5:1t B5:2")): lick(ld, B + i, t, 108)
for i, t in ((7, "r:2 B4:1 D#5:1"), (8, "D#5:1 F#5:2t F#5:1t D#5:2")): lick(l2, B + i, t, 98)
s.dr("kt", B + 8, T2="......o.o...", T3="........o.o.", T4=".........o.o", v=.92); s.dr("kt", B + 13, S="......o..o..", T4="..........oo", v=.9); s.dr("kt", B + 14, S="o..o..o..ooo", v=.9)
b = B + 15; [strum(g, b, "DDDDDDDDDDDD", 92) for g in (gl, gr)]; dr("kt", b, S="oooooooooooo", K="O..O..O..O..", v=.95); k.bl("bs", b, "rrrrrrrrrrrr", 108); s.add("sub", b * 4, 3, k.rt("D/F#", 26), 88); [ch(st, b, "O________...", v, 4, 55, 76) for st, v in (("hs", 92), ("cho", 84), ("ss", 92), ("pno", 96))]; k.quiet(b * 4 + 3.0, (b + 2) * 4, keep=("imp",))
# ============ 13. 白・14. 朝 ============
flash((B + 15) * 4 + 3.0, 116); ch("air", AT["白"], HOLD, 40, 2, 66, 80); B = AT["朝"]
for i in range(9):
    b = B + i; fin = i >= 7; lh(b, "r-----R-----" if not fin else "r-----------", 60, "ps"); i < 7 and zig("ps", b, ("0.2.1.3.2.1.", "0.1.3.2.1...")[i % 2], 60, 57, 76, 4, 2.6); ch("air", b, HOLD, 44, 3, 60, 77); 2 <= i < 8 and lick(am, b, ("G#4:4", "F#4:2 C#5:2", "D#5:4", "G#4:4", "F#4:4", "B4:4")[i - 2], 80, near=8); i == 7 and [s.add("ps", b * 4 + j * .03, 7.0, n2m(p), 58) for j, p in enumerate(("F#3", "C#4", "D#4", "B4"))]
flash((B + 8) * 4, 74, 1.0); thunder((B + 8) * 4 + 7, 4.0, 60, soft=True)
# ============ 雑音の部分: 光の「パリッ」と、雷の「ゴロゴロ」（計算の音） ============
def fx():
    o = np.zeros((int(s.dur * SR), 2), np.float32); R = np.random.default_rng(711)
    for q, a, far in FL:
        n = int(.5 * SR); t = np.arange(n) / SR; e = np.zeros(n)
        for d, w in ((0, 1.0), (.021, .5), (.048, .7), (.083, .35)): m = int(d * SR); e[m:] += w * np.exp(-(t[:n - m]) / (.006 if d else .012))
        y = np.stack([eq((R.normal(0, 1, n) * e)[:, None].astype(np.float32), hpf(2600 if not far else 1500), pk(6200, 4, .8), lpf(12500 if not far else 5000))[:, 0] for _ in range(2)], 1); i = int(s.sec(q) * SR); m = min(n, len(o) - i); o[i:i + m] += (y / np.abs(y).max() * .34 * a * (.3 if far else 1))[:m].astype(np.float32)
    for q, a in TH:
        n = int(3.2 * SR); t = np.arange(n) / SR; g = np.interp(t, np.arange(0, 3.3, .11), np.clip(R.normal(.55, .3, 30), .1, 1.2)); y = np.stack([eq((R.normal(0, 1, n) * g * np.exp(-t / .95) * np.minimum(1, t / .012))[:, None].astype(np.float32), hpf(38), lpf(210), lpf(300))[:, 0] for _ in range(2)], 1); m_ = y.mean(1, keepdims=True); y = m_ + (y - m_) * .5; i = int(s.sec(q) * SR); m = min(n, len(o) - i); o[i:i + m] += (y / np.abs(y).max() * .42 * a)[:m].astype(np.float32)
    return o
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); K = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if n == "ゼロ" or K == "chorus" or (K == "pre" and q >= 16):
        if L >= .65 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 4 and L >= .65: mk += "/"
        return mk + ("~" if L >= 1.3 else "")
    if K in ("bridge", "outro"): return ("?" if L < .4 and not x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 3 and L >= .9 else "") + ("~" if L >= 1.3 else "")
    return ("!" if x["head"] else "?" if L < .4 and x["pos"] % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 3 and L >= .65 else "") + ("~" if L >= 1.3 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("9", "maj7")) and x == split_(k.at(b))[0] and d >= .6)] or pcs(k.at(b)); UPT = ((3, 0), (4, 0), (5, .8), (7, 2), (8, 1.2), (9, 1.2))
CHO3 = ("落ちておいで", "こげてもいい", "ひとつになる"); CN = [e for e in NOTES if k.where(e[0] + 1.02)[0] in CHO3]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, AT[n] * 4 - 1.02, FIN(n)) for n in CHO3), []) + VX.under(NOTES, PCS, (AT["もう近い"] + 4) * 4 + 1, FIN("もう近い") - 1.1)); VX.N["voc3"] = sorted(VX.under(NOTES, PCS, (AT["こげてもいい"] + 7) * 4 + 3, FIN("こげてもいい"), up=True, table=UPT) + VX.under(NOTES, PCS, AT["ひとつになる"] * 4 - 1.02, FIN("ひとつになる"), up=True, table=UPT))
def held(N):
    """ハモリの長い音は、和音が変わる所で、その音が次の和音にない時だけ、先に終わる"""
    o = []
    for b, d, p, w in N:
        e = b + d
        for c in range(int(b // 2) + 1, int((e - .05) // 2) + 1):
            if p % 12 not in pcs(k.at(c * 2)): e = c * 2; break
        o.append((b, e - b, p, w))
    return o
VX.N["voc2"], VX.N["voc3"] = held(VX.N["voc2"]), held(VX.N["voc3"])
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"鉄の棒": (-.16, 0), "まだ遠い": (-.04, .18), "落ちておいで": (.2, .3), "窓の町": (-.12, .06), "もう近い": (0, .22), "こげてもいい": (.24, .34), "今夜が最後": (-.34, -.1), "ひとつになる": (.3, .42), "朝": (-.36, -.24)})
    if W("voc"): VX.sing("voc", NOTES, "clear", tune, {"verse": 9, "pre": 11, "chorus": 15, "bridge": 12, "outro": 12}, DY, more=dict(human=.18, hCons=1.7))
    if W("dbl1"): VX.sing("dbl1", CN, "clear", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, .985))
    if W("dbl2"): VX.sing("dbl2", CN, "clear", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, 1.02))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "clear", lambda x: "", {"chorus": 9}, [], human=.3, more=SV_(.45, .97))
    if W("voc3"): VX.sing("voc3", VX.N["voc3"], "clear", lambda x: "", {"chorus": 9}, [], human=.35, more=SV_(.5, 1.05))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"光と音": -16.5, "嵐": -11.8, "鉄の棒": -16, "まだ遠い": -13.8, "落ちておいで": -11.6, "雲の下": -11.6, "窓の町": -14.8, "もう近い": -13.2, "こげてもいい": -11.4, "今夜が最後": -18.5, "ゼロ": -12.4, "ひとつになる": -11, "白": -30, "朝": -19}
KTGT = [-5.5, 0, -1.8, -3.6, -4.0, -5.0, -7.0, -10.8, -16.3]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs", "b2"); LEADS = {"*": ["ld"], "今夜が最後": ["am"], "朝": ["am"], "光と音": ["cl"]}; SKIP = ("mel", "gp", "bell", "imp"); FADE = 4.0; RAMP = .02; LUFS = -12.8; DESC = "仮（重音テトの、8分の12のラウドロック。避雷針と雷の話。光ってから鳴るまでの間が、だんだん短くなる）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    return {"kt": d(lv=-16.5, tr=(3, -1), peak=14.5, rm=-19, pl=-26), "k2": d(lv=-22.5, rm=-30, pl=-34), "pc": d(lv=-23.5, w=1.1, rm=-24, pl=-24), "bs": d(lv=-16.2, eq=[H(30), ("pk", 230, -1.5, 1), ("pk", 900, 1.5, .8)], comp=(3, 2.4, 16, 150), peak=14, duck=1.2, rm=-30), "b2": d(lv=-18.5, eq=[H(30), ("pk", 230, -1.5, 1)], comp=(3, 2.2, 16, 140), peak=14, duck=1, rm=-26), "sub": d(lv=-24.5, eq=[H(24), ("lpf", 900)], duck=2),
        "rf": d(lv=-19.5, eq=[H(62), ("pk", 300, -1.5, 1), ("pk", 800, 2, .8), ("pk", 3200, -2, 1)], rm=-28, duck=.8, au={"落ちておいで": -3, "こげてもいい": -3, "ひとつになる": -3}, **vk(2400, 3)), "gl": d(lv=-20.5, eq=[H(78), ("pk", 280, -2, 1)], w=.45, pan=-.85, rm=-25, pl=-28, duck=.6, au={"窓の町": -4}, **vk(2400, 5)), "gr": d(lv=-20.5, eq=[H(72), ("pk", 300, -1.5, 1), ("pk", 800, 2, .8), ("pk", 3200, -1.5, 1)], w=.45, pan=.85, rm=-25, pl=-28, duck=.6, **vk(2400, 5)),
        "cl": d(lv=-20.5, eq=[H(110), ("hs", 7000, 1)], w=1.05, pl=-17, hl=-18, au={"落ちておいで": -4, "こげてもいい": -5, "まだ遠い": -2, "もう近い": -2}, **vk(2500, 3)), "am": d(lv=-21, eq=[H(180)], w=1.1, pl=-15, hl=-14), "ld": d(lv=-18, eq=[H(170), ("pk", 420, -1.5, 1), ("pk", 3000, -1.5, 1), ("hs", 7000, -2)], pan=.12, w=.8, rm=-24, pl=-18, hl=-20), "l2": d(lv=-21, eq=[H(170), ("pk", 3000, -1.5, 1)], pan=-.45, w=.7, rm=-24, pl=-18, hl=-20),
        "hs": d(lv=-23.5, eq=[H(180), ("pk", 420, -1.5, 1), ("hs", 8500, -1.5)], w=1.15, duck=1.5, pl=-22, hl=-26, **vk(2300, 4)), "gm": d(lv=-25.5, eq=[H(330)], w=1.15, duck=1.5, pl=-18, hl=-20, **vk(2600, 3)), "ss": d(lv=-24.5, eq=[H(200), ("pk", 420, -1.5, 1), ("hs", 9000, -1.5)], w=1.2, duck=2, pl=-21, **vk(2300, 4)), "cho": d(lv=-25.5, eq=[H(200)], w=1.25, hl=-17, duck=1, **vk(2000, 3)), "pad": d(lv=-26, eq=[H(110), ("pk", 300, -1.5, 1)], w=1.2, hl=-17, **vk(1800, 2)), "air": d(lv=-27, eq=[H(240)], w=1.3, hl=-14),
        "pno": d(lv=-22, eq=[H(50), ("pk", 300, -2, 1), ("pk", 3200, 1, 1)], comp=(4, 2, 14, 140), w=.95, duck=.6, rm=-23, pl=-23, hl=-25, **vk(2100, 3)), "ps": d(lv=-19, eq=[H(40), ("pk", 280, -1.5, 1), ("hs", 6000, 1.5)], w=1.0, rm=-22, pl=-17, hl=-17, **vk(2100, 1.5)), "gp": d(lv=-19, eq=[H(500)], w=1.2, pl=-12, hl=-10), "bell": d(lv=-25, eq=[H(500)], pl=-13, hl=-11), "imp": d(lv=-19, w=1.1, hl=-16), "fx": d(lv=-21, rm=-22, pl=-20, hl=-15), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)} | ({} if vocal else {"mel": d(lv=-18, pl=-16, hl=-19)})
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -10.5, -.85, .2), ("dbl2", -10.5, .85, .2)], hold=2.2, bright=0, air=-16.5, back=[("voc2", 7.5, .75), ("voc3", 9, .85)], target={"*": 1.2, "鉄の棒": 2, "まだ遠い": 1.8, "窓の町": 1.8, "もう近い": 1.8, "今夜が最後": 2.6, "朝": 2.6}, plate={"*": -18, "今夜が最後": -14, "朝": -14}, hall={"*": -24, "今夜が最後": -16, "朝": -15})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
