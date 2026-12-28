#!/usr/bin/env python3
# 【止めた曲・未完成・送っていない】2026-12-28 15:09「強いて言うなら、編曲のレベルが低い」を受けて止めた。歌と楽器の書き出しまで。混ぜていない。使うときは、流れと編曲から作り直す
# U17-70「バックホーム」（仮）— 重音テト（キュート）の、速くて明るいギターロック。190・ニ長調。196小節・約4分10秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」（題材・ジャンル・歌詞は、こちらで決めた）
# 物語: 九回の裏、あとひとり。目の前に落ちた球をひろって、本塁へ投げる。この曲は、球が手をはなれてから、とどくまでの、ほんの3秒の話。
#   本塁で革の手をひらいているのは、小さいころ、空き地でいつも球を受けてくれた「きみ」。さいごのけんかから、もう五年、声を聞いていない。言えないままのごめんを、球にのせた。
#   球がいちばん高い所に来ると、時間がとまる。落ちてくる。まにあえ。「きみの その手が」――そこで歌も楽器も止まって、つぎに鳴るのは、球が革の手におさまる音だけ。
# この曲だけのもの:
#   ① 応援の「三三七拍子」が、前奏と間奏のリフになっている（昔からある手拍子の型。手拍子の音は使わず、バンド全員で打つ）
#   ② 曲ぜんぶが、球の道すじ。「放物線」でギターが低い所から高い所までのぼり、「いちばん高い所」で時間が止まり（2小節が1拍に聞こえる）、「落ちてくる」で、どんどん速くなって落ちる
#   ③ 最後の和音は、鳴らない。落ち着くはずの和音（ニ長調の和音）のかわりに、革の手の音が鳴って、終わる。歌の最後の言葉も、その音が言う
#   ④ はじめの音は、金属のバットの音。はじめの1打と、おわりの1球
# 使わないもの: クラップ・上がっていく効果音・やまびこ・歌をなぞるリード・オーケストラの楽器・ギターのビブラート・ミュートの刻み
# 使い方: python3 u17_70_backhome.py sing [voc・dbl1・dbl2・voc2・voc3] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
TITLE = "バックホーム（仮）"; BPM = 190
SC = [("打球", 16), ("夏の終わり", 16), ("届くかどうか", 8), ("帰れ", 16), ("三三七", 8), ("空き地", 16), ("五年", 8), ("はじめて投げた", 16), ("放物線", 16), ("いちばん高い所", 32), ("落ちてくる", 8), ("ぼくも帰る", 32), ("手のなか", 4)]
KIND = {"打球": "intro", "夏の終わり": "verse", "届くかどうか": "pre", "帰れ": "chorus", "三三七": "solo", "空き地": "verse", "五年": "pre", "はじめて投げた": "chorus", "放物線": "solo", "いちばん高い所": "bridge", "落ちてくる": "pre", "ぼくも帰る": "chorus", "手のなか": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song70", seed=70, tail=2.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z
for n, p in dict(kt=1, k2=20, bs=26, sub=36, gl=45, gr=135, ga=42, lc=138, am=53, ld=48, l2=48, ac=55, pno=65, og=75, air=84, ss=79, oj=91, bell=83, mel=88).items(): s.use(n, p, **(dict(opt=dict(pump=0, close=1)) if n == "ss" else {}))
R337 = "Dadd9|A/C#|G|A|Bm7|F#m7|G|A7sus4"; VS = "Dadd9|A/C#|Bm7|G|Dadd9|A/C#|G|A7sus4|Dadd9|A/C#|Bm7|F#m7|G|Em7|A7sus4|A7"; PR = "Bm7|E9|G|A|Bm7|E9|Gm6|A7sus4"; CO = "Gmaj9|A7|F#m7|Bm7|G|A|Bm7|D/F#|Gmaj9|A|F#7/A#|Bm7|Em9|Gm6|D/A|A7"
k.chords({"打球": R337 + "|Gmaj9|A7|F#m7|Bm7|Bm7/A|F#m7|G|A7sus4", "夏の終わり": VS, "届くかどうか": PR, "帰れ": CO, "三三七": R337, "空き地": VS, "五年": PR, "はじめて投げた": CO, "放物線": "Bm7|A/C#|Dadd9|Em7|D/F#|G|A|Bm7|A/C#|Dadd9|Em7|D/F#|G|Gm6|A7sus4|A7sus4",
          "いちばん高い所": "Gmaj7|Gmaj7|Dadd9|Dadd9|Gmaj7|Gmaj7|Bm7|Bm7|Gmaj7|Gmaj7|Dadd9|Dadd9|Em9|Em9|Gm6|Gm6|Dadd9|Dadd9|A/C#|A/C#|Gmaj7|Gmaj7|Dadd9|Dadd9|Em9|Em9|A7sus4|A7sus4|Gmaj7|Gmaj7|Gm6|Gm6", "落ちてくる": "Bm7|Bm7/A|Gmaj7|Gmaj7|Em9|Em9|A7sus4|A7",
          "ぼくも帰る": CO + "|Gmaj9|A7|F#m7|Bm7|G|A|Bm7|D/F#|Gmaj9|A|F#7/A#|Bm7|Em9|A7sus4|A7sus4|A7sus4", "手のなか": "Dadd9|Dadd9|Dadd9|Dadd9"})
# ============ 歌（「~」＝前の小節の音をのばす。は・へ は わ・え、お段＋う は お） ============
TAIL = "A4い.5 | D5え.5 D5な.5 D5い.5 F#5ま1 E5ま.5 D5の.5 r.5 | r.5 D5ご.5 E5め.5 F#5ん.5 A5を1 F#5の.5 E5せ.5 | D5て1.5 r1.5 A4か.5 D5え.5 | A5れ1.5 r.5 A4か.5 C#5え.5 E5れ1 | ~1 r.5 F#5あ.5 F#5い.5 E5つ1 C#5の.5 | D5も1 D5と1 F#5え2 | ~1 r3"
SING = {
    "打球": " | ".join(["r4"] * 16),
    "夏の終わり": "r.5 A4な.5 A4つ.5 A4の.5 D5お1 C#5わ.5 B4り.5 | A4の1 r.5 A4そ.5 C#5ら1 B4の.5 A4し.5 | F#4た2.5 r1.5 | r2.5 B4く.5 B4か.5 B4い.5 | A4の.5 D5う1 F#5ら1.5 r.5 D5あ.5 | E5と1 r.5 C#5ひ.5 E5と1.5 D5り.5 | ~1.5 r2.5 | r4 | "
              "r.5 A4し.5 A4ろ.5 A4い.5 D5ぼ1 C#5お.5 B4る.5 | A4が1 r.5 C#5め.5 E5の.5 F#5ま1 E5え.5 | D5に1 r.5 F#5お.5 F#5ち1 D5て.5 r.5 | r2.5 A4だ.5 C#5れ.5 C#5か.5 | D5の.5 D5あ1 G5し.5 F#5が1 r.5 E5さ.5 | G5ん.5 G5る1 E5い.5 D5を1 r.5 D5ま.5 | E5わ1 D5る2.5 r.5 | r4",
    "届くかどうか": "r.5 F#5と.5 F#5ど.5 F#5く.5 D5か1 D5ど.5 D5お.5 | E5か1 B4わ1 r.5 B4し.5 D5ら.5 E5な.5 | D5い2 r1 D5た.5 D5だ.5 | E5と1 E5お.5 C#5い1 r.5 C#5か.5 E5わ.5 | F#5の1 D5て.5 F#5の1 F#5ひ.5 F#5ら.5 E5が.5 | G#5み1 F#5え.5 E5た2 r.5 | r4 | r3 A4か.5 D5え.5",
    "帰れ": "A5れ1.5 r.5 A4か.5 D5え.5 F#5れ1 | ~1 r.5 E5う.5 F#5ち.5 G5え1 E5か.5 | F#5え.5 E5れ2 r1 C#5こ.5 | D5の.5 F#5て1 F#5を.5 r.5 D5は.5 E5な.5 F#5れ.5 | G5て1 r.5 B4ひ.5 D5と.5 G5す1 F#5じ.5 | E5に2.5 r1 " + TAIL + " | r3 A4か.5 D5え.5 | A5れ3 r1 | r4",
    "三三七": " | ".join(["r4"] * 8),
    "空き地": "r.5 A4こ.5 A4ど.5 A4も.5 D5の1 C#5こ.5 B4ろ.5 | A4の1 r.5 A4あ.5 C#5き1 B4ち.5 A4の.5 | F#4ゆ.5 A4う.5 B4ひ2 r1 | r2.5 B4き.5 B4み.5 B4わ.5 | A4い.5 D5つ1 F#5で1 D5も.5 r.5 D5しゃ.5 | E5が.5 C#5ん.5 C#5で1 r1 C#5い.5 D5た.5 | ~1.5 r2.5 | r4 | "
           "r.5 A4ど.5 A4ん.5 A4な.5 D5に1 C#5ひ.5 B4ど.5 | A4い1 r.5 C#5た.5 E5ま.5 F#5で1 E5も.5 | D5と1 r.5 F#5め.5 D5て1.5 r.5 | r2.5 A4い.5 C#5た.5 C#5い.5 | D5と.5 D5い1 G5わ.5 F#5ず1 r.5 E5に.5 | G5わ1.5 E5ら.5 D5う1 r1 | r4 | r4",
    "五年": "r.5 F#5さ.5 F#5い.5 F#5ご.5 D5の1 D5け.5 D5ん.5 | E5か1 B4わ1 r.5 B4ち.5 D5い.5 E5さ.5 | D5な1 B4こ.5 D5と1 D5で.5 r.5 D5も.5 | E5お1 E5ご.5 C#5ね1 C#5ん.5 E5も.5 r.5 | F#5こ1 D5え.5 F#5を1 r.5 F#5き.5 E5か.5 | G#5な1 F#5い2.5 r.5 | r4 | r3 A4か.5 D5え.5",
    "はじめて投げた": "A5れ1.5 r.5 A4か.5 D5え.5 F#5れ1 | ~1 r.5 E5う.5 F#5ち.5 G5え1 E5か.5 | F#5え.5 E5れ2 r1 C#5は.5 | D5じ.5 F#5め1 F#5て.5 r.5 D5ふ.5 E5た.5 F#5り.5 | G5で1 r.5 B4な.5 D5げ.5 G5た1 F#5よ.5 | E5お.5 E5に2 r1 " + TAIL + " | r4 | r4 | r4",
    "放物線": " | ".join(["r4"] * 16),
    "いちばん高い所": "r1 B4い1 B4ち1 B4ば1 | D5ん1 r1 D5た1 D5か1 | E5い2 r1 D5と1 | F#5こ1 E5ろ1 D5で2 | ~1 r3 | r2 B4し1 B4ろ1 | D5い1 D5ぼ1 F#5お1 E5る1 | D5が1 r1 F#5と1 E5ま1 | D5る3 r1 | r4 | r1 A4か1 D5ぜ1 E5も1 | F#5こ1 E5え1 D5も2 | r1 B4き1 D5え1 E5て1 | ~2 r2 | r1 D5あ1 D5お1 E5だ1 | D5け1 Bb4が1 D5あ1 D5る1 | "
                 "~3 r1 | r4 | r1 C#5こ1 C#5い1 E5と1 | E5い1 C#5う1 r1 B4か1 | D5わ1 D5り1 B4に2 | r2 D5き1 D5み1 | F#5わ2 r1 D5し1 | E5ず1 F#5か1 A5に2 | r2 G5か1 F#5わ1 | E5の1 r1 G5て1 F#5を1 | E5ひ1 D5ら1 E5く2 | ~2 r2 | r4 | r4 | r4 | r4",
    "落ちてくる": "r4 | r4 | r4 | r4 | r.5 E5あ.5 E5と.5 G5す1 F#5こ.5 E5し1 | r.5 F#5あ.5 F#5と.5 A5す1 G5こ.5 E5し1 | ~2 r2 | r3 A4か.5 D5え.5",
    "ぼくも帰る": "A5れ1.5 r.5 A4か.5 D5え.5 F#5れ1 | ~1 r.5 E5ぼ.5 F#5く.5 G5も1 E5か.5 | F#5え.5 E5る2 r1 C#5こ.5 | D5の.5 F#5な1 F#5つ.5 D5が.5 r.5 E5お.5 F#5わ.5 | G5る1 r.5 D5ま.5 G5え.5 F#5に1.5 | r3.5 " + TAIL + " | r4 | r4 | r3 A4か.5 D5え.5 | "
             "A5れ1.5 r.5 A4か.5 D5え.5 F#5れ1 | ~1 r.5 E5ま.5 F#5に.5 G5あ1 E5え.5 | r1 F#5ま.5 F#5に.5 A5あ1 F#5え1 | ~1 r1.5 D5つ.5 E5ち.5 F#5の.5 | G5け1 D5む.5 D5り1 D5の.5 r.5 D5そ.5 | E5の1 E5む.5 C#5こ1 C#5お.5 E5で1 | r.5 D5た.5 D5お.5 D5れ.5 F#5こ1 F#5む.5 D5ひ.5 | F#5と1 r.5 D5の.5 F#5び.5 A5る1 F#5ゆ.5 | "
             "F#5び.5 D5さ.5 D5き2 r1 | r4 | r1 F#5き.5 F#5み.5 F#5の2 | r1 F#5そ1 F#5の2 | G5て3 r1 | A5が4 | ~4 | r4",
    "手のなか": "r4 | r4 | r4 | r4"}
NOTES = k.sung(SING); k.lead(NOTES); KEY = {2, 4, 6, 7, 9, 11, 1}
_vo = k.voice
def voice_(c, reg="mid", lo=55, hi=74, n=4, root=False, avoid=()):
    """長7の和音では根音を、短9の和音では9度を、上の方で鳴らさない（ほかのパートと、半音でぶつかるから）"""
    r, q, nm, bs = split_(c); return _vo(c, reg, lo, hi, n, root, tuple(avoid) + tuple((r + x) % 12 for x in {"maj7": (11,), "maj9": (11,), "m9": (3,)}.get(nm, ())))
k.voice = voice_
# ============ 道具 ============
RG = np.random.default_rng(70); HOLD = "O_______________"
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
def ch(st, b, pat, v, n=4, lo=57, hi=76, gate=.95, **o): k.comp(st, b, pat, v=v, reg=o.pop("reg", "ss"), n=n, lo=lo, hi=hi, gate=gate, **o)
SH = {"Dadd9": "x-x-0-2-3-0", "A/C#": "x-4-2-2-2-0", "Bm7": "x-2-4-2-3-2", "G": "3-2-0-0-3-3", "A7sus4": "x-0-2-0-3-0", "F#m7": "2-4-2-2-2-2", "Em7": "0-2-0-0-3-0", "A7": "x-0-2-0-2-0", "E9": "0-2-0-1-0-2", "A": "x-0-2-2-2-0", "Gm6": "3-x-2-3-3-x", "Gmaj9": "3-x-0-2-0-2", "D/F#": "2-0-0-2-3-2", "F#7/A#": "x-1-2-3-2-2", "Em9": "0-2-0-0-0-0", "D/A": "x-0-0-2-3-2", "Gmaj7": "3-2-0-0-0-2", "Bm7/A": "x-0-4-4-3-2"}
PW = {"Dadd9": "x-5-7-7-x-x", "A/C#": "x-4-2-2-x-x", "Bm7": "x-2-4-4-3-x", "G": "3-5-5-4-x-x", "A7sus4": "5-7-5-7-x-x", "F#m7": "2-4-2-2-x-x", "Em7": "0-2-2-0-x-x", "A7": "5-7-5-6-x-x", "E9": "0-2-2-1-x-x", "A": "5-7-7-6-x-x", "Gm6": "3-5-5-3-x-x", "Gmaj9": "3-5-5-4-x-x", "D/F#": "2-x-4-2-3-x", "F#7/A#": "x-1-4-3-x-x", "Em9": "0-2-2-0-x-x", "D/A": "5-5-7-7-x-x", "Gmaj7": "3-5-4-4-x-x", "Bm7/A": "5-x-4-4-3-x"}
for D_x in (SH, PW):
    for c_ in {c for v in CH.values() for c in v.split()}: assert {(GT.TU[6 - i] + int(f)) % 12 for i, f in enumerate(D_x[c_].split("-")) if f != "x"} <= set(pcs(c_)), (c_, D_x[c_])
gl, gr, ga, lc, am, ld, l2, ac = (s.gtr(n, 7000 + i) for i, n in enumerate(("gl", "gr", "ga", "lc", "am", "ld", "l2", "ac")))
def strum(g, b, pat, v, D=SH, sp=.009):
    """手を止めない8分のかき鳴らし。1回ごとに、鳴らす弦の数と強さを変える"""
    sh = D[k.ch(b)]; L = sorted(g.fr(sh), reverse=True); I = [i for i, x in enumerate(pat) if x != "."]
    for n, i in enumerate(I):
        x = pat[i]; nx = I[n + 1] if n + 1 < len(I) else 16; only = L if x == "D" else L[:4] if x == "d" and RG.random() < .5 else L[-4:]; g.strum(b * 4 + i / 4, (nx - i) / 4 * .97, sh, "D" if x in "Dd" else "U", v * {"D": 1.08, "d": .86, "u": .74}[x] + RG.normal(0, 2), sp, only=only)
def lick(g, b, t, v=92, lo=1, hi=3, near=9):
    """音:長さ。^ 全音チョーキング（上げたまま）、/ 下からすべって入る"""
    q = b * 4.0
    for w in t.split():
        n, d = w.split(":"); d = float(d); m = n.rstrip("^/")
        if m != "r":
            p = n2m(m); st, f = min(((x, p - GT.TU[x]) for x in range(lo, hi + 1) if 0 <= p - GT.TU[x] <= 22), key=lambda y: abs(y[1] - near)); near = .6 * near + .4 * f; a = v + (6 if q % 1 < .01 else 0) + RG.normal(0, 2)
            if "/" in n: g.note(q, .1, st, f - 2, v - 14); g.note(q + .1, d * .98 - .1, st, f, a)
            elif "^" in n: g.note(q, d * .98, st, f - 2, v + 3, 2, .12)
            else: g.note(q, d * .98, st, f, a)
        q += d
def arp(g, b, order, v, step=.5, L=2.2):
    f = g.fr(SH[k.ch(b)]); on = sorted(f, reverse=True); up = on[-4:]
    for i, x in enumerate(order):
        if x != ".": st = on[0] if x == "0" else up[(int(x) - 1) % len(up)]; g.note(b * 4 + i * step, min(L, 4 - i * step), st, f[st], v + (8 if i % 4 == 0 else 0) + RG.normal(0, 3))
Q7 = lambda c: {"Dadd9": "D", "A/C#": "A", "E9": "E7", "Gmaj9": "Gmaj7", "D/F#": "D", "F#7/A#": "F#7", "Em9": "Em7", "D/A": "D", "Bm7/A": "Bm7"}.get(c, c)
def me(st, b, src, v, lo=57, hi=81, bars=2, half=True): s.s1(st, b, src, [Q7(k.ch(b + e)) for e in range(bars)], KEY, "R", v, 0, lo, hi, half=half)
def lh(b, v, two=True, lo=28): s.add("pno", b * 4, 1.8 if two else 3.7, k.rt(k.ch(b), lo), v); two and s.add("pno", b * 4 + 2, 1.8, k.rt(k.ch(b), lo) + 12, v - 8)
def hop(b, pat, v, lo=62, hi=78):
    """跳ぶシンセ: 声部の番号（0〜2）、^ 1オクターブ上、+ 2音の和音"""
    o = []
    for j, t in enumerate(pat.split()):
        if t == ".": o.append("."); continue
        T = sorted(k.voice(k.at(b * 4 + j * .25 + 1e-6), "hop", lo, hi, 3)); p = T[int(t[0]) % 3] + (12 if "^" in t else 0); o.append(songvoc.nm(p) + ("," + songvoc.nm(T[(int(t[0]) + 1) % 3] + (12 if "^" in t else 0)) if "+" in t else ""))
    s.six("oj", b, " ".join(o), v=v, d=.2, hi=hi - 2)
HP = ("0 0^ 0 . 1 1^ . 1 . 2 2^ . 0 0^ 0^ .", "0 0^ . 0 1 . 1^ 1 2+ . 2^+ . 2+ . 0 0^")
# ---- 三三七拍子 ----
H3 = ("D...D...D.......", "D...D...D.......", "D...D...D...D...", "D...D...D.......")
TOP3 = (("F#5:1 F#5:1 A5:2", "E5:1 E5:1 A5:2", "D5:1 E5:1 F#5:1 G5:1", "F#5:1 E5:1 C#5:2"), ("F#5:1 F#5:1 B5:2", "E5:1 E5:1 A5:2", "G5:1 F#5:1 D5:1 E5:1", "F#5:1 G5:1 E5:2"))
def cheer(B, n, v=1.0, top=True, fill=True):
    """4小節で1まわり: 3つ・3つ・7つ。休みの所は、太鼓だけが返事をする"""
    for i in range(n):
        b = B + i; j = i % 4; h = H3[j]; strum(gl, b, h, 100 * v); strum(gr, b, h, 104 * v, PW); strum(ac, b, h, 86 * v); k.bl("bs", b, h.replace("D...", "r---").replace(".", ".")[:16] if j == 2 else "r---r---r-----..", 108 * v); ch("og", b, h.replace("D...", "O___").replace("....", "...."), 76 * v, 3, 55, 70); ch("pno", b, h.replace("D", "O").replace("O...", "O__."), 92 * v); lh(b, 92 * v, False)
        dr("kt", b, K=h.replace("D", "O"), S=h.replace("D", "O"), T4=h.replace("D", "o"), T3="............o.o." if j in (0, 1) else "..............o." if j == 3 else "................", C1="O..............." if j == 0 else "................", v=.98 * v); dr("k2", b, K=h.replace("D", "O"), v=.8 * v); s.add("sub", b * 4, 2.8, k.rt(k.ch(b), 26), 80)
        if top: lick(ld, b, TOP3[(i // 4) % 2][j], 104 * v); notes_("pno", b, TOP3[(i // 4) % 2][j], 88 * v)
def notes_(st, b, t, v, oct=0):
    q = b * 4.0
    for w in t.split():
        n, d = w.split(":"); d = float(d); n = n.rstrip("^/")
        if n != "r": s.add(st, q, d * .95, n2m(n) + oct, v + (5 if q % 1 < .01 else 0) + RG.normal(0, 2))
        q += d
# ============ 1. 打球 ============
B = AT["打球"]; cheer(B, 8)
SL = ("D.d.D.d.d.D.d.du", "D.d.d.D.d.d.D.du"); WR = ("D.....D.d.d.....", "D.....D.D.......", "D.......D......."); BS = ("r-r-r-r-r-r-R-r-", "r-r-r-r-r-R-r-i-"); PN = ("O__O__O_O__O__O_", "O__O__O_..O_O___")
KK, SN = ("O.....O.O.......", "O.....O.O.....O."), ("....O.......O...", "....O.......O..-")
def full(b, i, lv=0, e=False, hold=False, two=False):
    """全員のかき鳴らし。2小節で1まわり。e＝まわりの終わり（休みを作る）、hold＝のばす、two＝2ビート"""
    j = i % 2; v = lv * 3; strum(gl, b, SL[j] if not e else "D.d.D.d.D.......", 94 + v); strum(gr, b, WR[j] if not (e or hold) else WR[2], 98 + v, PW); strum(ac, b, SL[j] if not e else "D.d.D.d.D.......", 80 + v)
    k.bl("bs", b, BS[j] if not e else "r-r-r-r-R-r---..", 106 + v, gate=.95); s.add("sub", b * 4, 3.4 if not e else 2.6, k.rt(k.ch(b), 26), 80); ch("pno", b, PN[j] if not e else "O__O__O_O_......", 88 + v, gate=.88); lh(b, 92, not e); ch("og", b, HOLD if not e else "O_________......", 70 + v, 3, 55, 70); lv and ch("ss", b, HOLD if not e else "O_________......", 78 + v)
    if two: dr("kt", b, K="O...O...O...O...", S="..O...O...O...O.", RD="x...x...x...x...", v=.98)
    else: dr("kt", b, K=KK[j], S=SN[j] if not e else "....O..-o.o.oo..", RD="x.x.x.x.x.x.x.x." if not e else "x.x.x.x.........", v=1.0); dr("k2", b, K=KK[j], S="....O.......O...", v=.75 + lv * .04)
HOOKL = ("A5:1.5 r:.5 A4:.5 D5:.5 F#5:1", "F#5:1 r:.5 E5:.5 F#5:.5 G5:1 E5:.5", "F#5:.5 E5:2 r:1 C#5:.5", "D5:.5 F#5:1 E5:.5 D5:2")
for i in range(8): b = B + 8 + i; full(b, i, 0, i == 7); lick(ld, b, HOOKL[i % 4] if i < 4 else ("F#5:1 F#5:1 B5^:2", "A5:1.5 F#5:.5 E5:1 C#5:1", "B4:.5 D5:.5 G5:1 F#5:1 D5:1", "E5:1 G5:.5 E5:.5 D5:1 r:1")[i - 4], 102)
s.hit("kt", (B + 8) * 4, "C1", 110); s.dr("kt", B + 7, T3="............o.o.", T4=".............o.o", v=.85)
# ============ 2・6. Aメロ（応援の太鼓の歩き方 → だんだん、バンドがそろう） ============
def verse(B, two=False):
    for i in range(16):
        b = B + i; h = i // 8; q = i % 2; tail = i in (15,) or (two and i == 14); v = h * 4 + two * 2
        if tail and i == 15:
            [strum(g, b, "D.......D...D...", 90, D) for g, D in ((gl, SH), (gr, PW), (ac, SH))]; k.bl("bs", b, "r-------r---r-i-", 104); dr("kt", b, K="O.......O...O...", S="........o.o.oooo", T4="O...O...........", v=.95); lh(b, 90, False); ch("og", b, HOLD, 66, 3, 55, 70); continue
        dr("kt", b, T4="O...o...O...o..." if h == 0 else "................", K=("O.......O.......", "O.......O.....O.")[q] if h == 0 else KK[q], S=("....o.......o...", "....o.......o..-")[q], H="................" if h == 0 and not two else "x.x.x.x.x.x.x.x.", v=.8 + h * .1); k.bl("bs", b, ("r-----r-r-----5-", "r-----r-r---5-i-")[q] if h == 0 else BS[q], 98 + v, gate=.95)
        arp(ga, b, ("03423243", "0342.342")[q], 84 + v); strum(ac, b, ("D...d.d.D.d.d.du", "D...d.d.D.D.d.du")[q], 78 + v); lh(b, 78 + v, h == 1); h == 1 and strum(gl, b, ("D.......D.d.....", "D.......D.......")[q], 84 + v); ch("og", b, HOLD, 50 + v * 2, 3, 55, 70)
    for j, x in enumerate((13, 14, 15, 16, 17, 18, 19) if not two else (18, 17, 20, 15, 14, 13, 16)): me("pno", B + j * 2, x, .74 + j * .012)
    lick(ld if two else ga, B + 6, "r:1 B4:.5 D5:.5 G5:1 F#5:1", 88); lick(ld if two else ga, B + 7, "E5:1.5 D5:.5 E5:2", 88)
B = AT["夏の終わり"]; verse(B)
def pre(B, two=False):
    for i in range(8):
        b = B + i; q = i % 2; v = i * 2 + two * 3
        if i < 6: strum(gl, b, "D.......D.d.d..." if i < 4 else SL[q], 88 + v); strum(ac, b, SL[q], 80 + v); i >= 4 and strum(gr, b, WR[q], 90 + v, PW); k.bl("bs", b, "r-r-r-r-r-r-r-r-" if q == 0 else "r-r-r-r-r-r-r-i-", 100 + v); dr("kt", b, K=("O.......O.......", "O.......O.....O.")[q], S=SN[q], RD="x...x...x...x..." if i < 4 else "x.x.x.x.x.x.x.x.", v=.88 + i * .02); ch("pno", b, ("O_______O___O___", "O_______O_O_O___")[q], 84 + v); lh(b, 88); ch("og", b, HOLD, 62 + v, 3, 55, 70)
        elif i == 6: [strum(g, b, "D...............", 100, D) for g, D in ((gl, SH), (gr, PW), (ac, SH))]; s.add("bs", b * 4, 3.4, 31, 110); s.add("sub", b * 4, 3.4, 31, 84); [s.hit("kt", b * 4, x, w) for x, w in (("K", 116), ("S", 110), ("C1", 106))]; ch("pno", b, HOLD, 92); ch("og", b, HOLD, 76, 3, 55, 70); lick(ld, b, "r:1 D5:.5 E5:.5 G5:1 Bb5:1", 96)
        else: s.dr("kt", b, S="O...O...O.O.....", T3="O...O...........", T4="........O.O.....", K="O...O...O.O.....", v=.98); k.bl("bs", b, "r---r---r-r-....", 108); [strum(g, b, "D...D...D.D.....", 98, D) for g, D in ((gl, SH), (gr, PW))]; ch("og", b, "O___O___O_O_....", 78, 3, 55, 70)
    for g in ("gl", "gr", "bs", "og", "pno"): k.cut(g, (B + 7) * 4 + 3.0, (B + 8) * 4)
pre(AT["届くかどうか"])
# ============ 4・8. 帰れ ============
def chorus(B, lv, end=(3, 7, 11), n=13):
    for i in range(n): full(B + i, i, lv, i in end, 4 <= i < 8)
    for i in (0, 4, 8, 12): i < n and s.hit("kt", (B + i) * 4, "C1" if i % 8 == 0 else "C2", 106 + lv * 3)
    s.dr("kt", B + 7, T3="........o.......", T4="...........o....", v=.9)
B = AT["帰れ"]; chorus(B, 0); full(B + 13, 1, 0, True); b = B + 14
[strum(g, b, "D...............", 102, D) for g, D in ((gl, SH), (gr, PW), (ac, SH))]; s.add("bs", b * 4, 3.4, 33, 110); s.add("sub", b * 4, 3.4, 33, 84); [s.hit("kt", b * 4, x, w) for x, w in (("K", 116), ("S", 110), ("C1", 110))]; ch("pno", b, HOLD, 94); ch("og", b, HOLD, 78, 3, 55, 70)
b = B + 15; s.dr("kt", b, S="O...O...O.O.OOOO", T3="....O...O.......", T4="........O.O.....", K="O...O...O...O...", v=.98); k.bl("bs", b, "r---r---r-r-r-i-", 108); strum(gl, b, "D...D...D.D.D.D.", 98); strum(gr, b, "D...D...D...D...", 100, PW); ch("og", b, HOLD, 76, 3, 55, 70)
lick(ld, B + 3, "r:2 D5:.5 F#5:.5 E5:1", 94); lick(ld, B + 12, "r:1 B4:.5 E5:.5 G5:1 F#5:1", 98); lick(ld, B + 13, "E5:1 G5:.5 Bb5:.5 D6:1 r:1", 100)
B = AT["三三七"]; cheer(B, 8)
verse(AT["空き地"], True); pre(AT["五年"], True)
B = AT["はじめて投げた"]; chorus(B, 1); [hop(B + i, HP[i % 2], 80) for i in (0, 1, 2, 4, 5, 6, 8, 9, 10, 12)]
for i in (13, 14, 15): full(B + i, i, 1, i == 15, True)
lick(ld, B + 3, "r:2 D5:.5 F#5:.5 A5:1", 98); lick(ld, B + 12, "r:1 G5:1 F#5:1 E5:1", 100); lick(ld, B + 13, "D5:1 E5:1 G5:1 Bb5:1", 102); lick(ld, B + 14, "A5:2 F#5:1 D5:1", 102); lick(ld, B + 15, "E5:1 C#5:1 A4:1 r:1", 100)
# ============ 9. 放物線（低い所から、いちばん高い所まで、のぼっていく） ============
B = AT["放物線"]
SOLO = ("B3:1 D4:.5 F#4:.5 A4:1 F#4:1", "E4:1 A4:.5 C#5:.5 E5:1 C#5:1", "F#4:.5 A4:.5 D5:1 E5:.5 D5:.5 A4:1", "G4:.5 B4:.5 E5:1.5 D5:.5 B4:1", "A4:.5 D5:.5 F#5:1.5 E5:.5 D5:1", "B4:.5 D5:.5 G5:1 F#5:.5 D5:.5 G5:1", "C#5:.5 E5:.5 A5:1.5 G5:.5 E5:1", "D5:.5 F#5:.5 A5:.5 F#5:.5 B5:2",
        "E5:.5 A5:.5 C#6:1 B5:.5 A5:.5 E5:1", "F#5:.5 A5:.5 D6:1.5 A5:.5 F#5:1", "G5:.5 B5:.5 D6:1 B5:.5 G5:.5 E5:1", "A5:.5 D6:.5 A5:.5 F#5:.5 A5:1 D6:1", "B5:.5 D6:.5 B5:.5 G5:.5 B5:1 D6:1", "Bb5:1 D6:1 Bb5:.5 G5:.5 D6:1", "D6:4", "r:4")
for i in range(16):
    b = B + i; full(b, i, 1 if i >= 8 else 0, i in (7,), i >= 12) if i < 14 else None; lick(ld, b, SOLO[i], 100 + i * .6, 1, 5 if i < 6 else 3, 4 + i * .7); 8 <= i < 14 and hop(b, HP[i % 2], 78)
for i, t in enumerate(("D5:1 F#5:.5 A5:.5 F#5:1 D5:1", "D5:1 G5:.5 B5:.5 G5:1 D5:1", "D5:1 G5:.5 Bb5:.5 G5:1 Bb5:1", "A5:4")): lick(l2, B + 11 + i, t, 96)
for i in (14, 15): b = B + i; i == 14 and ([strum(g, b, "D...............", 102, D) for g, D in ((gl, SH), (gr, PW), (ac, SH))], [s.hit("kt", b * 4, x, w) for x, w in (("K", 118), ("S", 112), ("C1", 114), ("C2", 104))], s.add("bs", b * 4, 7.0, 33, 110), s.add("sub", b * 4, 7.0, 33, 84), ch("pno", b, HOLD, 96)); ch("og", b, HOLD, 76 - (i - 14) * 14, 3, 55, 70); ch("ss", b, HOLD, 80 - (i - 14) * 16)
s.hit("kt", B * 4, "C1", 110); s.hit("kt", (B + 8) * 4, "C1", 110)
# ============ 10. いちばん高い所（時間が止まる。2小節で、太鼓が1つずつ） ============
B = AT["いちばん高い所"]
for i in range(32):
    b = B + i; e = i % 2 == 0; g = i // 8; w = (0, 4, 6, 8)[g]; arp(lc, b, ("0.3.2.4.", ".3.2.4.3")[i % 2], 78 + w, .5, 3.0); ch("air", b, HOLD, 54 + w, 3, 60, 77); e and s.add("pno", b * 4, 7.6, k.rt(k.ch(b), 28), 62 + w); e and s.add("sub", b * 4, 7.6, k.rt(k.ch(b), 26), 74 + w)
    if g >= 1: dr("kt", b, K="o..............." if e else "................", SS="................" if e else "x...............", RD="x.......x......." if g >= 2 else "x...............", v=.62 + g * .05)
    if g >= 2: k.bl("bs", b, "r-------------5-" if e else "r-------R-------", 84 + w)
    e and s.mel("bell", b, "%s:8" % songvoc.nm(max(k.voice(k.ch(b), "bell", 82, 94, 2))), v=66, metric=False)
for i, t in ((4, "r:2 D5:1 B4:1"), (5, "F#5:4"), (9, "r:1 B4:1 D5:1 F#5:1"), (13, "r:2 B4:1 D5:1"), (17, "r:1 F#5:1 E5:1 D5:1"), (28, "A5:2 F#5:2"), (29, "D5:4"), (30, "E5:2 D5:2"), (31, "Bb4:4")): lick(am, B + i, t, 92, near=9)
# ============ 11. 落ちてくる（高い所から、どんどん速くなって、落ちる） ============
B = AT["落ちてくる"]; FALL = ("F#6 D6 B5 A5", "F#5 D6 B5 A5 F#5 D5", "D6 B5 A5 F#5 D5 B5 A5 F#5", "B5 A5 F#5 D5 A5 F#5 D5 B4", "G5 F#5 E5 D5 B4 G5 F#5 E5 D5 B4 E5 D5", "F#5 E5 D5 B4 G4 E5 D5 B4 G4 E4 B4 G4", "E5 D5 A4 G4 E4 D5 A4 G4 E4 D4 A4 G4 E4 D4 A3 E4", "C#5 A4 G4 E4 C#4 A4 G4 E4 C#4 A3 G4 E4")
for i, t in enumerate(FALL):
    b = B + i; N = t.split(); st = 4 / (16 if i >= 6 else len(N)); [s.add("pno", b * 4 + j * st, st * 1.4, n2m(p), 74 + i * 3 + (6 if j % 4 == 0 else 0)) for j, p in enumerate(N)]; k.bl("bs", b, ("r---------------", "r-------r-------", "r---r---r---r---", "r---r---r---r---", "r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-r-r-", "r---r---r-r-....")[i], 88 + i * 3); s.add("sub", b * 4, 3.4, k.rt(k.ch(b), 26), 76)
    dr("kt", b, K=("O...............", "O.......O.......", "O...O...O...O...", "O...O...O...O...", "O...O...O...O...", "O...O...O...O...", "O...O...O...O...", "O...O...O.O.....")[i], S=("................", "........o.......", "....o.......o...", "....o.......o...", "o...o...o...o...", "o.o.o.o.o.o.o.o.", "oooooooooooooooo", "O...O...O.O.....")[i], T4="O...O...O.O....." if i == 7 else "................", v=.7 + i * .045); ch("og", b, HOLD if i < 7 else "O___O___O_O_....", 54 + i * 4, 3, 55, 70); i >= 2 and strum(ac, b, "D.d.d.d.D.d.d.d." if i < 7 else "D...D...D.D.....", 74 + i * 3); i >= 4 and strum(gl, b, "D.D.D.D.D.D.D.D." if i < 7 else "D...D...D.D.....", 74 + i * 4); i == 7 and strum(gr, b, "D...D...D.D.....", 100, PW)
for g in ("gl", "gr", "bs", "og", "pno", "ac", "sub"): k.cut(g, (B + 7) * 4 + 3.0, (B + 8) * 4)
# ============ 12. ぼくも帰る ============
B = AT["ぼくも帰る"]; chorus(B, 2); [full(B + i, i, 2, i == 15, True) for i in (13, 14, 15)]; [hop(B + i, HP[i % 2], 84) for i in list(range(0, 3)) + list(range(4, 7)) + list(range(8, 11)) + [12, 13, 14]]
lick(ld, B + 12, "r:1 B4:.5 E5:.5 G5:1 F#5:1", 104); lick(ld, B + 13, "E5:1 G5:.5 Bb5:.5 D6:2", 106); lick(ld, B + 14, "A5:1 D6:1 A5:1 F#5:1", 106); lick(ld, B + 15, "E5:1 G5:1 C#5:1 r:1", 104)
D0 = B + 16
for i in range(9): full(D0 + i, i, 2, i in (3,), False, 4 <= i < 8); (i < 3 or 4 <= i < 8) and hop(D0 + i, HP[i % 2], 84)
for i in (0, 4, 8): s.hit("kt", (D0 + i) * 4, "C1", 112)
for i, h in ((9, "D...D...D......."), (10, "D..............."), (11, "D...............")): b = D0 + i; [strum(g, b, h, 102, D) for g, D in ((gl, SH), (gr, PW), (ac, SH))]; k.bl("bs", b, h.replace("D...D...D.......", "r---r---r-------").replace("D...............", "r---------------"), 110); dr("kt", b, K=h.replace("D", "O"), S=h.replace("D", "O"), C1="O..............." if i > 9 else "................", T4="............o.oo" if i == 9 else "................", v=1.0); ch("pno", b, h.replace("D...D...D.......", "O___O___O_______").replace("D...............", HOLD), 94); lh(b, 94, False); ch("og", b, HOLD, 78, 3, 55, 70); s.add("sub", b * 4, 3.4, k.rt(k.ch(b), 26), 84)
for i in (12, 13, 14):      # 「てが」: 全員が、のばして、大きくなって……
    b = D0 + i; w = (i - 12) * 5; strum(gl, b, "D.D.D.D.D.D.D.D.", 84 + w); strum(gr, b, "D...D...D...D...", 92 + w, PW); strum(ac, b, "D.D.D.D.D.D.D.D.", 80 + w); k.bl("bs", b, "r-r-r-r-r-r-r-r-", 100 + w); dr("kt", b, K="O...O...O...O...", S="o.o.o.o.o.o.o.o." if i < 14 else "oooooooooooooooo", T4="o...o...o...o...", v=.74 + (i - 12) * .12); ch("pno", b, "O_O_O_O_O_O_O_O_", 84 + w); lh(b, 92, False); ch("og", b, HOLD, 74 + w, 3, 55, 70); ch("ss", b, HOLD, 78 + w); s.add("sub", b * 4, 3.9, k.rt(k.ch(b), 26), 84)
k.quiet((D0 + 15) * 4, 1e9, keep=())      # しん、となる
MITT = AT["手のなか"] * 4
# ============ 効果音: 金属のバット・革の手 ============
def fx():
    """はじめの1打（金属のバット）と、おわりの1球（革の手）。どちらも、計算で作る"""
    o = np.zeros((int(s.dur * SR), 2), np.float32); R = np.random.default_rng(700)
    n = int(1.5 * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for f, a, tau in ((2130, 1.0, .20), (3190, .8, .16), (4720, .55, .11), (5630, .4, .09), (7480, .28, .06), (980, .5, .05)): y += a * np.sin(2 * np.pi * f * t + R.uniform(0, 6)) * np.exp(-t / tau)
    y += R.normal(0, 1, n) * np.exp(-t / .0035) * 2.2; i = int(s.sec(0) * SR) - int(.46 * SR); o[max(0, i):max(0, i) + n] += (y / np.abs(y).max() * .5)[:, None].astype(np.float32) * np.array([.75, 1.0], np.float32)      # 右の方で、カキーン
    n = int(.6 * SR); t = np.arange(n) / SR; w = R.normal(0, 1, n); y = eq(w[:, None].astype(np.float32), hpf(500), pk(1500, 6, .9), pk(3300, 5, 1.0), lpf(7800))[:, 0] * np.exp(-t / .011) * 1.5 + eq(w[:, None].astype(np.float32), hpf(120), pk(240, 9, 1.0), lpf(950))[:, 0] * np.exp(-t / .042) * 1.6 + np.sin(2 * np.pi * (172 * t + 26 * .03 * (1 - np.exp(-t / .03)))) * np.exp(-t / .05) * 1.1
    i = int(s.sec(MITT) * SR); o[i:i + n] += (y / np.abs(y).max() * .95)[:, None].astype(np.float32); return o
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); K = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if K in ("chorus", "pre"):
        if L >= .95 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and L >= .9: mk += "/"
        return mk + ("~" if L >= 1.9 else "")
    if K == "bridge": return ("/" if up and x["midi"] >= x["prev"] + 3 and L >= 1.9 else "") + ("~" if L >= 1.9 else "")
    return ("!" if x["head"] else "?" if L <= .5 and q % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 5 and L >= .9 else "") + ("~" if L >= 1.4 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("9", "maj7")) and x == split_(k.at(b))[0] and d >= 1)] or pcs(k.at(b)); UPT = ((3, 0), (4, 0), (5, .8), (7, 2), (8, 1.2), (9, 1.2))
CHO3 = ("帰れ", "はじめて投げた", "ぼくも帰る"); CN = [e for e in NOTES if k.where(e[0] + 1.1)[0] in CHO3]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, AT[n] * 4 - 1.1, FIN(n)) for n in CHO3), []) + VX.under(NOTES, PCS, AT["落ちてくる"] * 4 + 16, AT["落ちてくる"] * 4 + 27)); VX.N["voc3"] = sorted(VX.under(NOTES, PCS, (AT["はじめて投げた"] + 5) * 4 + 3, FIN("はじめて投げた"), up=True, table=UPT) + VX.under(NOTES, PCS, (AT["ぼくも帰る"] + 5) * 4 + 3, FIN("ぼくも帰る"), up=True, table=UPT))
def held(N):
    """ハモリの長い音は、和音が変わる所で、その音が次の和音にない時だけ、先に終わる"""
    o = []
    for b, d, p, w in N:
        e = b + d
        for c in range(int(b // 4) + 1, int((e - .05) // 4) + 1):
            if p % 12 not in pcs(k.at(c * 4)): e = c * 4; break
        o.append((b, e - b, p, w))
    return o
VX.N["voc2"], VX.N["voc3"] = held(VX.N["voc2"]), held(VX.N["voc3"])
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"夏の終わり": (-.1, .06), "届くかどうか": (0, .18), "帰れ": (.18, .28), "空き地": (-.12, .06), "五年": (0, .2), "はじめて投げた": (.2, .3), "いちばん高い所": (-.3, -.1), "落ちてくる": (.1, .3), "ぼくも帰る": (.24, .38)})
    if W("voc"): VX.sing("voc", NOTES, "cute", tune, {"verse": 9, "pre": 11, "chorus": 15, "bridge": 12}, DY, more=dict(human=.18, hCons=1.7))
    if W("dbl1"): VX.sing("dbl1", CN, "cute", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, .985))
    if W("dbl2"): VX.sing("dbl2", CN, "cute", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, 1.02))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "cute", lambda x: "", {"chorus": 9}, [], human=.3, more=SV_(.45, .97))
    if W("voc3"): VX.sing("voc3", VX.N["voc3"], "cute", lambda x: "", {"chorus": 9}, [], human=.35, more=SV_(.5, 1.05))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"打球": -12, "夏の終わり": -14.2, "届くかどうか": -13.2, "帰れ": -11.6, "三三七": -12, "空き地": -14, "五年": -13, "はじめて投げた": -11.4, "放物線": -11.6, "いちばん高い所": -17.5, "落ちてくる": -13.6, "ぼくも帰る": -11, "手のなか": -30}
KTGT = [-6, 0, -1.5, -2.5, -2.5, -3.6, -5.6, -9, -14.5]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs",); LEADS = {"*": ["ld"], "いちばん高い所": ["am"]}; SKIP = ("mel", "bell"); FADE = .4; RAMP = .02; LUFS = -12.6; DESC = "仮（重音テトの速いギターロック。球が手をはなれてから、とどくまでの話）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}; AU = {"打球": 1, "三三七": 1, "放物線": .5}
    return {"kt": d(lv=-16, tr=(3, -1), peak=15.5, rm=-19, pl=-26), "k2": d(lv=-23.5, rm=-30, pl=-34), "bs": d(lv=-15.6, eq=[H(38), ("pk", 230, -1.5, 1), ("pk", 850, 2, .8)], comp=(3, 2.3, 16, 140), peak=14, duck=1, rm=-28), "sub": d(lv=-25, eq=[H(26), ("lpf", 900)], duck=2),
        "gl": d(lv=-19.6, eq=[H(120), ("pk", 260, -2, 1)], w=.45, pan=-.8, rm=-24, pl=-25, au=AU, **vk(2500, 5)), "gr": d(lv=-20.4, eq=[H(95), ("pk", 300, -2, 1), ("pk", 800, 1.5, .8), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], w=.45, pan=.8, rm=-25, pl=-27, au=AU, **vk(2500, 5)), "ga": d(lv=-21, eq=[H(140), ("hs", 7500, -1)], w=.8, pan=.35, rm=-22, pl=-20, hl=-24, **vk(2500, 2)), "lc": d(lv=-19.5, eq=[H(150)], w=1.0, pan=-.15, pl=-16, hl=-17, **vk(2500, 2)), "am": d(lv=-21, eq=[H(180)], w=1.1, pl=-15, hl=-15), "ld": d(lv=-18, eq=[H(180), ("pk", 3000, -1.5, 1), ("hs", 7000, -2)], pan=.12, w=.8, rm=-24, pl=-19, hl=-22), "l2": d(lv=-22, eq=[H(180), ("pk", 3000, -1.5, 1)], pan=-.45, w=.7, rm=-24, pl=-19, hl=-22),
        "ac": d(lv=-25, eq=[H(180), ("pk", 230, -2.5, 1), ("hs", 7500, -1)], w=1.2, rm=-25, pl=-26, au={"夏の終わり": 2.5, "空き地": 2.5}, **vk(2700, 3)), "pno": d(lv=-22, eq=[H(55), ("pk", 300, -2, 1), ("pk", 3200, 1, 1)], comp=(4, 2, 14, 140), w=.95, duck=.6, rm=-23, pl=-24, hl=-27, au={"落ちてくる": 3, "いちばん高い所": 1}, **vk(2100, 3)), "og": d(lv=-26.5, eq=[H(170), ("pk", 340, -2, 1)], w=1.2, rm=-26, hl=-24, duck=1, **vk(1800, 3)), "air": d(lv=-25, eq=[H(220)], w=1.3, hl=-14), "ss": d(lv=-27.5, eq=[H(230), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.2, duck=2, pl=-22, hl=-25, **vk(2300, 4)),
        "oj": d(lv=-25, eq=[H(260), ("pk", 3300, -1.5, 1), ("hs", 8500, -2)], w=1.0, pan=-.25, duck=1.5, pl=-19, hl=-24, **vk(2600, 3)), "bell": d(lv=-27, eq=[H(400)], pl=-14, hl=-13), "fx": d(lv=-14, rm=-20, pl=-24), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)} | ({} if vocal else {"mel": d(lv=-18)})
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -10.5, -.85, .2), ("dbl2", -10.5, .85, .2)], hold=2.0, bright=0, air=-16.5, back=[("voc2", 7.5, .75), ("voc3", 9, .85)], target={"*": 1.2, "夏の終わり": 1.6, "届くかどうか": 1.6, "空き地": 1.6, "五年": 1.6, "いちばん高い所": 2.0}, plate={"*": -19, "いちばん高い所": -14}, hall={"*": -26, "いちばん高い所": -16})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
