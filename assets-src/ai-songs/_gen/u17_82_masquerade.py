#!/usr/bin/env python3
# U17-82「マスカレード」（仮）— 重音テト（キュート）。174・サビはホ短調。ワルツと、ドラムンベース
# 2026-12-29 0:20「良い」「全部」の5曲のうち、4曲め。サビの見本（hk_04）から作った。1:40「もうちょい夢ある歌詞にして欲しい」→ きつねの話
# 物語: 木の葉を頭にのせて、くるりと回って、人の顔。きつねが、お城の仮面舞踏会へ行く。しっぽは、ドレスの裾にかくした。壁ぎわの、白い仮面の人が、手をさしだす。どきどきしたら、耳が出ちゃう。
#   「きつねの ままでも いいですか」。（後半）相手の帽子の下にも、耳があった
# この曲だけのもの:
#   ① Aメロは、ほんもののワルツ（3拍子）。サビでは、歌と和音は3つずつ回りつづけて、太鼓だけが4つずつ進む
#   ② Aメロの和音は、4行のあいだに、短3度ずつ上へ回る（ト短調→変ロ短調→嬰ハ短調→ホ短調）。1行ごとに化けて、着いた所が、サビの調
#   ③ しっぽの鈴が、「チリン」と鳴る。耳が出そうになる所で、鈴だけが残る
#   ④ 「しっぽ」の場面の低い音は、半音ずつ上がる（胸の高鳴り）
# 使わないもの: 歪んだギター・クラップ・上がっていく効果音・ジャズ・やまびこ・オーケストラの楽器。題名の言葉は、歌詞に出さない
from hk_lib import *
g = HK(globals(), 174, [("輪", 6), ("お城", 12), ("しっぽ", 8), ("踊って", 18), ("あと", 4)], {"輪": "intro", "お城": "verse", "しっぽ": "pre", "踊って": "chorus", "あと": "solo"}, "/tmp/song82", seed=282,
       parts=dict(kc="club", kt=18, rs=38, sub=36, dk=93, ss=79, oj=91, pf=62, pad=84, gl=81, su=83, bw=22))
ch, sus, dr, bass, six, mel = g.ch, g.sus, g.dr, g.bass, g.six, g.mel
def by3(L):
    """3拍ずつ変わる和音 → 4拍子の小節ごと（1拍ずつ）"""
    q = [c for c in L.split() for _ in range(3)]; return "|".join(" ".join(q[x:x + 4]) for x in range(0, len(q), 4))
WH = by3("Em Cmaj7 Am6 B7")
k.chords({"輪": WH + "|" + WH, "お城": by3("Gm Ebmaj7 Cm6 F7 Bbm Gbmaj7 Ebm6 G#7 C#m Amaj7 F#m6 B7 Em Cmaj7 Am6 B7"), "しっぽ": "Gmaj7|G#dim7|Am7|A#dim7|Bm7|Cmaj7|C#m7b5|B7/D#",
          "踊って": WH + "|Em|Cmaj7|Am7|D|B7|B7|" + WH + "|Em|Cmaj7|Am7|D|Em|Em", "あと": WH + "|Em"})
def bars4(o):
    """(拍, 長さ, 高さ, かな) の並び → 4拍子の小節ごとの楽譜（小節をまたぐ音は ~ でつなぐ）"""
    end = max(a + d for a, d, *_ in o); nb = int(np.ceil(end / 4 - 1e-6)); B = [[] for _ in range(nb)]; T = [0.0] * nb
    for a, d, p, w in o:
        b = int(a // 4 + 1e-9); x = a - b * 4
        if x - T[b] > 1e-6: B[b].append(f"r{x - T[b]:g}")
        m = min(d, 4 - x); B[b].append(f"{p}{w}{m:g}"); T[b] = x + m
        if d - m > 1e-6: B[b + 1].append(f"~{d - m:g}"); T[b + 1] = d - m
    for b in range(nb): T[b] < 4 - 1e-6 and B[b].append(f"r{4 - T[b]:g}")
    return " | ".join(" ".join(x) for x in B)
def waltz(t):
    """3拍子の小節（合計3拍）の楽譜 → 音の並び"""
    o = []; q = 0.0
    for i, bar in enumerate(t.split("|")):
        for w in bar.split():
            if w[0] == "r": q += float(w[1:]); continue
            if w[0] == "~": a, d, p, c = o[-1]; o[-1] = (a, d + float(w[1:]), p, c); q += float(w[1:]); continue
            m = re.match(r"([A-G][#b]?\d)([ぁ-ゖー]+)([\d.]+)$", w); o.append((q, float(m[3]), m[1], m[2])); q += float(m[3])
        assert abs(q - (i + 1) * 3) < 1e-6, (i, bar, q - i * 3)
    return o
def three(L):
    """3つで1組の言葉を、1拍半ずつ"""
    o = []; q = 0.0
    for P, W in L:
        for p, w in zip(P.split(), W): w != "っ" and o.append((q, .5, p, w)); q += .5
    return bars4(o)
V1 = [("B4 E5 F#5", ("お", "どっ", "て")), ("G5 F#5 E5", ("ま", "わっ", "て")), ("C5 E5 G5", ("と", "ん", "で")), ("A5 G5 E5", ("に", "げ", "て")), ("A4 E5 F#5", ("わ", "らっ", "て")), ("G5 F#5 E5", ("ば", "け", "て")), ("B4 D#5 F#5", ("ゆ", "れ", "て")), ("A5 F#5 D#5", ("と", "まっ", "て"))]
V2 = [("B4 E5 F#5", ("ま", "よっ", "て")), ("G5 F#5 E5", ("お", "ち", "て")), ("C5 E5 G5", ("う", "たっ", "て")), ("A5 G5 E5", ("だ", "い", "て")), ("A4 E5 F#5", ("と", "じ", "て")), ("G5 F#5 E5", ("あ", "け", "て")), ("B4 D#5 F#5", ("だ", "まっ", "て")), ("A5 A5 D#5", ("ま", "っ", "て"))]
N = g.sing({
    "お城": bars4(waltz("D4こ.5 G4の.5 A4は.5 Bb4お.5 A4い.5 G4ち.5 | D5ま.5 D5い.5 Bb4あ.5 G4た.5 F4ま.5 G4に.5 | A4の1 C5せ1 Eb5て1 | ~1.5 r1.5 | "
                        "F4く.5 Bb4る.5 C5り.5 Db5と.5 C5ま.5 Bb4わっ.5 | F5て1 Db5ひ.5 Bb4と.5 Ab4の.5 Bb4か.5 | C5お2 r1 | r3 | "
                        "G#4ふ.5 C#5さ.5 D#5ふ.5 E5さ.5 D#5しっ.5 C#5ぽ.5 | G#5わ1 E5ど.5 C#5れ.5 B4す.5 C#5に.5 | D#5か.5 F#5く.5 F#5し1 A5て1 | ~1.5 r1.5 | "
                        "B4お.5 E5し.5 F#5ろ.5 G5の.5 F#5あ.5 E5か.5 | G5り1 E5え.5 G5か.5 F#5け.5 E5て.5 | F#5い1 A5く2 | ~1.5 r1.5")),
    "しっぽ": "B4か.5 D5べ.5 D5ぎ.5 D5わ.5 B4に.5 r.5 D5ひ.5 F#5と.5 | F5り.5 r.5 D5し.5 F5ろ.5 D5い.5 B4か.5 D5め.5 D5ん.5 | C5さ.5 E5し.5 E5だ.5 C5す.5 E5て.5 G5の.5 G5ひ.5 G5ら.5 | G5あ.5 r.5 G5た.5 E5か.5 C#5い1 r1 | "
             "F#5だ.5 D5め.5 r.5 F#5だ.5 D5め.5 r.5 D5す.5 F#5ず.5 | G5よ.5 r.5 G5な.5 G5ら.5 G5な.5 E5い.5 E5で1 | G5ど.5 E5き.5 G5ど.5 E5き.5 B4し.5 C#5た.5 E5ら.5 r.5 | F#5み.5 F#5み.5 D#5が.5 A5で.5 A5ちゃ.5 F#5う.5 r1",
    "踊って": three(V1) + " | r.5 G5か.5 G5め.5 G5ん.5 F#5の.5 E5し.5 D5た.5 B4の.5 | C5わ.5 G5た.5 G5し1 E5お1 r1 | C5み.5 C5な.5 E5い.5 A5で1 r.5 F#5で.5 F#5も.5 | A5み1 F#5つ.5 F#5け1 D5て1.5 | r4 | r4 | "
             + three(V2) + " | G5き.5 G5つ.5 G5ね.5 F#5の.5 E5ま.5 D5ま.5 B4で.5 E5も.5 | C5い.5 G5い.5 G5で1 E5す.5 E5か.5 r1 | C5こ.5 C5の.5 E5て.5 A5お1 r.5 F#5は.5 F#5な.5 | A5さ.5 A5な.5 F#5い.5 E5で2.5 | r4 | r4"},
    voice="cute", harm=[("お城", 6, 12), ("しっぽ", 4, 6), ("踊って", 3, 7), ("踊って", 12, 16)], dyn={"お城": (-.2, .02), "しっぽ": (-.04, .2), "踊って": (.18, .32)}, dbl=[("踊って", 0, 18), ("しっぽ", 6, 8)])
nm_ = songvoc.nm
def notes(st, q, txt, d, v, gate=.95):
    for x in txt.split(","): s.add(st, q, d * gate, n2m(x), v)
# 3拍ずつの和音: (低い音, 上の音)
C3 = [("E2", "E3,G3,B3,E4"), ("C3", "E3,G3,B3,E4"), ("A2", "E3,G3,C4,E4"), ("B2", "D#3,F#3,A3,B3")]
def wheel(b0, v=88, sv=90, oj=False, arp=True):
    """3小節（12拍）を、3拍×4つの和音で回す"""
    for j, (r_, c) in enumerate(C3):
        q = b0 * 4 + j * 3; [s.add("ss", q + a, d, n2m(p), v + x) for a, d, x in ((0, 1.35, 6), (1.5, 1.35, 0)) for p in c.split(",")]; s.add("rs", q, 1.4, n2m(r_), 104); s.add("rs", q + 1.5, 1.4, n2m(r_), 98); s.add("sub", q, 2.8, n2m(r_) - (12 if n2m(r_) > 40 else 0), sv)
        if arp: [s.add("dk", q + n_ * .5, .4, n2m(p) + 24 if n2m(p) < 60 else n2m(p) + 12, 84 + (8 if n_ % 3 == 0 else 0)) for n_, p in enumerate((c.split(",") * 2)[:6])]
        oj and [s.add("oj", q + n_ * .25, .2, n2m(p) + (24 if n_ % 2 else 12), 74) for n_, p in enumerate((c.split(",")[1:] * 4)[:12])]
BK = ("O.........O.....", "O..-......O..o..")
def dnb(b, i, v=1.0, ride=False):
    """ドラムンベース: キックは1拍めと3拍めのうら、スネアは2と4。あいだに、とても小さいスネア"""
    q = i % 2; dr("kc", b, v, K=BK[q], S="....O..-.-..O..-" if q else "....O..-....O.-."); dr("kt", b, .9 * v, H="x.x.x.x.x.x.x.x." if not ride else "x.xxx.xxx.xxx.xx", O="..............x." if q else "................")
def bell(q, v=92):
    """しっぽの鈴: チリン"""
    s.add("su", q, .8, n2m("B6"), v); s.add("su", q + .12, 1.2, n2m("F#6"), v - 14); s.add("su", q + .24, 1.6, n2m("E7"), v - 24)
RIF = "E5 . . G5 . . F#5 . E5 . B4 .  E5 . . G5 . . B5 . G5 . E5 .  F#5 . . A5 . . G5 . F#5 . C5 .  F#5 . . A5 . . D#6 . B5 . . ."      # 3拍×4つの、回る節
# ============ 1. 輪（3拍ずつ回る節。4小節めから、太鼓。さいごに、くるりと化ける） ============
b0 = AT["輪"]; bell(b0 * 4, 96)
six("dk", b0, RIF, v=96, d=.3); [notes("pad", b0 * 4 + j * 3, c, 3.0, 72) for j, (_, c) in enumerate(C3)]; [s.add("sub", b0 * 4 + j * 3, 2.8, n2m(r_) - (12 if n2m(r_) > 40 else 0), 84) for j, (r_, _) in enumerate(C3)]
[s.hit("kt", b0 * 4 + j * 3 + x, "H", 78 - 8 * (x > 0)) for j in range(4) for x in (0, 1, 2)]; dr("kc", b0 + 2, 1.0, S="............OOOO")
wheel(b0 + 3, 92, oj=False, arp=False); six("dk", b0 + 3, RIF, v=100, d=.3); [dnb(b0 + 3 + i, i, 1.0, ride=True) for i in range(3)]; s.hit("kt", (b0 + 3) * 4, "C1", 112)
W1 = AT["お城"] * 4
for st in s.P:      # さいごの1拍半で、全員が止まって、ガラスの音だけが、くるりと落ちる
    if st not in ("gl", "mel", "su"): k.cut(st, W1 - 1.5, W1)
for j, p in enumerate("B6 G6 F#6 D6 Bb5 G5".split()): s.add("gl", W1 - 1.4 + j * .16, .3, n2m(p), 92 - j * 3)
# ============ 2. お城（3拍子。1行ごとに、短3度ずつ上へ化ける。1行めは鍵盤だけ、だんだん太鼓がふえる） ============
WC = [("G2", "Bb3,D4,G4"), ("Eb2", "Bb3,D4,G4"), ("C3", "A3,Eb4,G4"), ("F2", "A3,Eb4,F4"), ("Bb2", "Db4,F4,Bb4"), ("Gb2", "Db4,F4,Bb4"), ("Eb3", "C4,Gb4,Bb4"), ("G#2", "C4,F#4,G#4"),
      ("C#3", "E4,G#4,C#5"), ("A2", "E4,G#4,C#5"), ("F#2", "D#4,A4,C#5"), ("B2", "D#4,A4,B4"), ("E2", "G4,B4,E5"), ("C3", "G4,B4,E5"), ("A2", "F#4,C5,E5"), ("B2", "F#4,A4,D#5")]
for j, (lo, up) in enumerate(WC):
    q = W1 + j * 3; L = j // 4; nx = WC[(j + 1) % 16][0]
    s.add("bw", q, 1.6 if j % 4 != 3 else 2.4, n2m(lo) if n2m(lo) >= 28 else n2m(lo) + 12, 100); L >= 1 and s.add("sub", q, 2.6, n2m(lo) if n2m(lo) < 41 else n2m(lo) - 12, 80)
    for x in (1, 2): notes("pf", q + x, up, .55, 84 - 6 * (x == 2), 1.0)      # ズン・チャッ・チャッ
    L >= 1 and notes("pad", q, up, 3.0, 66 + 3 * L)
    U = [n2m(x) + 12 for x in up.split(",")]
    if L >= 2: [s.add("dk", q + n_ * .5, .4, (U + [U[1]] + U)[n_ % 4 if n_ < 4 else 6 - n_], 74) for n_ in range(6)]
    # 太鼓
    L >= 1 and s.hit("kc", q, "K", 108); L >= 1 and [s.hit("kt", q + x, "H", 84 - 10 * (x % 1 > 0)) for x in (0, 1, 1.5, 2, 2.5)]
    L == 2 and s.hit("kt", q + 2, "SS", 92); L == 3 and [s.hit("kc", q + 2, "S", 92), s.hit("kt", q + .5, "H", 70), s.hit("kc", q + 1.5, "K", 84)]
    if j % 4 == 3 and L < 3:      # 行の終わり: 次の調へ、くるりと上がる鍵盤と、鈴
        c = [n2m(x) + 12 for x in up.split(",")]; R_ = sorted(c + [x + 12 for x in c]); [s.add("gl", q + 1.5 + n_ * .25, .3, p, 82 + 2 * n_) for n_, p in enumerate(R_)]; bell(q + 3 - .01, 70 + 6 * L)
b_ = AT["しっぽ"]; [s.hit("kc", b_ * 4 - x, "S", 96 + 6 * n_) for n_, x in enumerate((1.0, .75, .5, .25))]
s.hit("kt", W1, "C2", 84)
# ============ 3. しっぽ（低い音が、半音ずつ上がる。だんだん細かくなって、さいごは鈴だけ） ============
b0 = AT["しっぽ"]
for i in range(8):
    b = b0 + i; q = i % 2
    if i < 4: dr("kc", b, .95, K="O.....O...O.....", S="....O.......O..."); dr("kt", b, .85, H="x.x.x.x.x.x.x.x."); bass("bw", b, "r-r.r-r.r-r.r-r." if i else "r-r.r-r.r-r.r-r.", 98, 28, gate=.85); ch("pf", b, "O.....O.....O...", 84, 55, 72, gate=.7); sus("pad", b, 70, 55, 72)
    elif i < 7: dnb(b, i, 1.0); bass("rs", b, "r.r.r.r.r.r.r.r.", 100, 28, gate=.8); bass("sub", b, "r---------------", 86, 28); ch("pf", b, "O.O.O.O.O.O.O.O.", 86, 55, 72, gate=.6); ch("ss", b, "O_______________", 78 + 5 * (i - 4), 53, 70, gate=1.0)
    else: dr("kc", b, 1.05, K="O.O.O.O.O.O.....", S="........O.O....."); bass("rs", b, "r.r.r.r.r.r.....", 106, 28, gate=.6); ch("pf", b, "O.O.O.O.O.O.....", 94, 55, 72, gate=.5); ch("ss", b, "O.O.O.O.O.O.....", 94, 53, 70, gate=.5)
bell((b0 + 4) * 4 + 1.0, 80); bell((b0 + 5) * 4 + 3.0, 88); bell((b0 + 7) * 4 + 3.0, 104)      # 「鈴よ 鳴らないで」「耳が 出ちゃう」
# ============ 4. 踊って（歌と和音は3つずつ、太鼓は4つずつ） ============
b0 = AT["踊って"]
for h in (0, 9):
    wheel(b0 + h, oj=h > 0); [dnb(b0 + h + i, i, 1.0, ride=h > 0) for i in range(3)]
    for i in range(3, 7):
        b = b0 + h + i; dnb(b, i, 1.0, ride=h > 0); bass("rs", b, "r-----r-r-r-----" if i % 2 else "r-----r-..r-r-i-", 104, 28); bass("sub", b, "r---------------", 94, 28); ch("ss", b, "O_______________" if i in (4,) else "O__O__O___O_____", 90, 52, 70, gate=.95, avoid=(72,) if i == 4 else ()); ch("pf", b, "O.O.O.O.O.O.O.O.", 84, 57, 74, gate=.6)
        h and six("oj", b, " ".join({"Em": "E5 E6 B4 B5 G5 G6 B4 B5", "Cmaj7": "E5 E6 C5 C6 G5 G6 E5 E6", "Am7": "E5 E6 C5 C6 A4 A5 E5 E6", "D": "D5 D6 A4 A5 F#5 F#6 A4 A5"}[k.ch(b)].split() * 2), v=70, d=.18)
    if h == 0:      # あいまの2小節: 太鼓が止まって、鍵盤と鈴が回る
        six("dk", b0 + 7, "F#5 . . D#5 . . A5 . . F#5 . . D#5 . B4 . B5 . . A5 . . F#5 . . D#5 . . B4 . . .", v=94, d=.3); dr("kc", b0 + 7, 1.0, K="O..............."); bass("sub", b0 + 7, "r-----..........", 94, 28); dr("kc", b0 + 8, 1.0, S="........O.O.OOOO"); bell((b0 + 7) * 4, 90); bell((b0 + 8) * 4, 84)
    else:
        for i in (7, 8): b = b0 + h + i; dnb(b, i, 1.0); bass("rs", b, "r-----r-r-r-----", 104, 28); bass("sub", b, "r---------------", 94, 28); ch("ss", b, "O__O__O___O_____", 90, 52, 70); six("dk", b, "E5 . . B4 . . F#5 . . G5 . . F#5 . E5 ." if i == 7 else "E5 . . B4 . . G5 . . B5 . . . . . .", v=94, d=.3); i == 8 and dr("kc", b, 1.0, S="............OOOO")
for q in (0, 36): s.hit("kt", b0 * 4 + q, "C1", 112)
# ============ 5. あと ============
b0 = AT["あと"]; wheel(b0, 92, oj=True, arp=False); six("dk", b0, RIF, v=98, d=.3); [dnb(b0 + i, i, 1.0, ride=True) for i in range(3)]; six("dk", b0 + 3, "E5 . . . . . . . . . . . . . . .", v=96, d=.8); s.hit("kc", (b0 + 3) * 4, "K", 120); s.hit("kt", (b0 + 3) * 4, "C2", 112); s.hit("kt", b0 * 4, "C2", 110); s.add("sub", (b0 + 3) * 4, 1.5, n2m("E2"), 100); [s.add("ss", (b0 + 3) * 4, 1.4, n2m(p), 98) for p in ("E3", "G3", "B3", "E4")]; bell((b0 + 3) * 4 + 2.0, 96)
def cfg(d, H, vk):
    return {"kc": d(lv=-16.5, tr=(2, -1), peak=15, rm=-26, pl=-28), "kt": d(lv=-22, tr=(2, -1), rm=-26), "rs": d(lv=-18, eq=[H(55), ("pk", 260, -2, 1), ("pk", 1000, 2, .8)], w=.8, lo=180, duck=2.5), "sub": d(lv=-19.5, eq=[H(25), ("lpf", 600)], duck=3.5), "bw": d(lv=-19, eq=[H(40), ("pk", 800, 2, .8)], comp=(3, 2.3, 14, 130), rm=-26), "dk": d(lv=-20.5, eq=[H(260), ("hs", 7000, -1)], pan=.2, rm=-22, pl=-19, hl=-22, **vk), "ss": d(lv=-19.5, eq=[H(200), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.2, duck=2.5, rm=-28, pl=-21, hl=-26, **vk), "oj": d(lv=-25, eq=[H(420), ("hs", 9000, -2)], w=1.15, pan=-.2, duck=1.5, pl=-18, hl=-21, **vk),
            "gl": d(lv=-22, eq=[H(400), ("hs", 9000, -2)], w=1.1, pan=-.15, pl=-17, hl=-18), "su": d(lv=-25, eq=[H(900), ("hs", 9000, -2)], pan=.35, rm=-22, pl=-16, hl=-16), "pf": d(lv=-22, eq=[H(180), ("pk", 320, -2.5, 1), ("hs", 5000, 2)], pan=-.35, rm=-23, pl=-20, hl=-25, **vk), "pad": d(lv=-22, eq=[H(180)], w=1.25, pl=-18, hl=-18, **vk)}
g.mix(cfg, {"輪": -12.4, "お城": -14.4, "しっぽ": -12.8, "踊って": -11, "あと": -11}, {"*": 4.4, "お城": 4.6, "踊って": 4.8}, KICKS=("kc",), BASSES=("rs", "sub", "bw"), title="マスカレード（仮）", SKIP=("su",))
VOX["space"] = 7
g.go()
