#!/usr/bin/env python3
# U17-73「日付変更線」（仮）— 重音テト（キュート）の、船と電報のロック。3つずつゆれる・108（速い3拍子にも聞こえる）・変ロ → イ長調。
# 2026-12-28 15:43 「マリオネット（編曲しなおし）」のはじめの2分に「良い」。同じ作り方（物語から流れを決める・同時に6つまで・主役と返事と休みを1小節ずつ書く・はじめの部分だけ先に聞いてもらう）で、つぎの曲
# 物語: 船が、日付変更線を東へこえる。あすは、もう一度、きのうになる。きのう、港で「いかないで」と言えなかった。二度目のきのう、わたしは船の電信室から、電報を打つ。
#   返事の日付は、あした。「こっちは もう あしただよ。あしたで 待ってる」。きみは、線の向こうで、1日先にいる。
# この曲だけのもの:
#   ① 前奏のくり返しの形は、モールス信号の「アイタイ」（ツーツートツーツー・トツー・ツート・トツー）。長さが、ちょうど2小節（3つずつゆれる8分で24個）になる。長い音は低く、短い音は高く跳ぶ
#   ② サビの歌（11の音 × 4行）は、ぜんぶ「アイタイ」のリズムで歌う。きのうが もういちど くる ＝ ツーツートツーツー・トツー・ツート・トツー
#   ③ 電信室の場面で、はじめて種明かしをする（声が、信号をそのまま歌う）
#   ④ 線をこえた瞬間、曲の高さが、半音だけ落ちる（1日もどる）。返事が来たら、半音もどる（あしたになる）
#   ⑤ 「二度目の朝」は、「港」と、まったく同じ伴奏で始まる（同じ日だから）。ちがうことを歌った所から、伴奏もちがう道へ行く
#   ⑥ 返事の「アシタデマツ」は、「アイタイ」のちょうど2倍の長さ（48個）。最後は、2つの信号が重なって鳴る（後半で書く）
# 太鼓の一部は、本物のドラマーの演奏（Groove MIDI Dataset・CC BY 4.0。8分の6のロック）のずれと強さのまま
# 使わないもの: ジャズ・はねるリズム・クラップ・上がっていく効果音・やまびこ・歌をなぞるリード・ミュートの刻み・オーケストラの楽器・ギターのビブラート
# 使い方: python3 u17_73_idl.py sing [voc・dbl1・dbl2・voc2] | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
import mido
TITLE = "日付変更線（仮）"; BPM = 108; T = 1 / 3
SC = [("船長", 4), ("合図", 8), ("港", 8), ("間に合え", 10), ("二度目の朝", 10), ("電信室", 14), ("待つ", 8), ("返事", 8), ("あした", 16), ("重なる", 8), ("全員で打つ", 8), ("朝", 6)]
KIND = {"船長": "verse", "合図": "intro", "港": "verse", "間に合え": "chorus", "二度目の朝": "verse", "電信室": "pre", "待つ": "verse", "返事": "verse", "あした": "chorus", "重なる": "solo", "全員で打つ": "chorus", "朝": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song73", seed=173, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z
for n, p in dict(kt=2, bs=23, sub=36, pno=62, ac=56, gc=42, gd=42, gr=45, gl=135, ld=48, oj=91, pk=81, bell=83, og=75, mel=88).items(): s.use(n, p, **(dict(opt=dict(echo=0)) if n == "pk" else {}))
HARBOR = "Aadd9|D/A|Aadd9 D/A|Bm7/A"; HARBOR2 = "Bbadd9|Eb/Bb|Bbadd9 Eb/Bb|Cm7/Bb"
k.chords({"船長": "Bb|Bb|Gm7|F7sus4", "合図": "Aadd9|Aadd9|F#m7|F#m7|Dmaj7|Dmaj7|Bm7|E7sus4", "港": HARBOR + "|F#m7|D/A|Bm7|E7sus4", "間に合え": "Dadd9|A/C# Am7/C|Bm7|E7sus4 Fdim7|F#m7|C#m7 F#7|Bm7|E|Aadd9|F#m7 E7sus4",
          "二度目の朝": HARBOR + "|Dadd9|F#m7|Bm7|E7sus4|Aadd9|Aadd9", "電信室": "A5|A5|A5|A5|F#m7|F#m7|Dmaj7|Dadd9|Bm7|E7sus4|Aadd9|F#m7|Dadd9|E7sus4",
          "待つ": "F#m7|F#m7|Dmaj7|Dmaj7|Bm7|Bm7|C#m7|E7sus4", "返事": HARBOR2 + "|Gm7|Eb/Bb|Cm7|F7sus4", "あした": "Ebadd9|Bb/D|Cm7|F|Gm7|Ebadd9|Cm7|F|Ebadd9|F|Gm7|Dm7|Cm7|F7|Bbadd9|Bbadd9", "重なる": "Gm7|Ebadd9|Bbadd9|F|Gm7|Ebadd9|Cm7|F7sus4",
          "全員で打つ": "Ebadd9|F|Gm7|Dm7|Ebadd9|F|Bbadd9|Bbadd9", "朝": "Bbadd9|Eb/Bb|Bbadd9|Eb/Bb|Bbadd9|Bbadd9"})
# ---- モールス信号: (t, 長さ, 長い音か)。長い音＝2つ分・短い音＝1つ分・文字のあいだ＝1つ分 ----
CODE = dict(ア="11011", イ="01", タ="10", シ="11010", テ="01011", 濁="00", マ="1001", ツ="0110")
def morse(w):
    o, t = [], 0
    for c in w:
        for x in CODE[c]: L = 2 if x == "1" else 1; o.append((t, L, x == "1")); t += L
        t += 1
    return o, t - 1
AITAI, n_ = morse("アイタイ"); assert n_ == 21 and [t for t, *_ in AITAI] == [0, 2, 4, 5, 7, 10, 11, 14, 16, 18, 19]
REP, n_ = morse("アシタテ濁マツ"); assert n_ == 48 and len(REP) == 27      # 「アシタデマツ」。つぎの頭まで、ちょうど 48（4小節）＝「アイタイ」の2倍
def REPLY(kana, pitch, br=()):
    """27の音を、「アシタデマツ」のリズムにのせて、4小節の歌の楽譜にする。kana の「-」は休み。br＝うしろを1つ分けずって、息をつぐ番号"""
    K, H, o, q = kana.split(), pitch.split(), ["", "", "", ""], 0; assert len(K) == len(H) == 27, (kana, len(K), len(H)); T0 = [t for t, *_ in REP] + [48]
    def put(tok, L):
        nonlocal q; first = True
        while L: a = min(L, 12 - q % 12); o[q // 12] += (tok if first or tok == "r" else "~") + f"{a}t "; q += a; L -= a; first = False
    for i in range(27): L = T0[i + 1] - T0[i]; c = 1 if i in br and L > 1 else 0; put("r" if K[i] == "-" else H[i] + K[i], L - c); c and put("r", c)
    return " | ".join(x.strip() for x in o)
LAST = [("あ し た に き み が い る な ら そ れ だ け で こ の う み お こ え て ゆ け る", "F5 F5 G5 F5 D5 Eb5 F5 G5 F5 Bb5 A5 D5 F5 G5 F5 Eb5 D5 C5 D5 F5 D5 D5 G5 F5 Eb5 F5 D5", (10, 15, 25)),
        ("い か な い で わ も お い ら な い こ ん ど わ わ た し が ゆ く か ら ま - て", "D5 D5 F5 F5 G5 D5 D5 D5 F5 Bb5 A5 G5 D5 C5 D5 F5 F5 G5 A5 G5 F5 F5 A5 G5 F5 F5 F5", (11,)),
        ("き の お の わ た し が て お ふ る よ わ ら - て て お ふ る わ た し も ふ る", "G5 D5 D5 D5 F5 F5 A5 G5 F5 D5 F5 G5 D5 F5 A5 A5 Bb5 F5 D5 F5 D5 F5 G5 A5 D5 F5 G5", (11, 16)),
        ("う み わ ま る い だ か ら ゆ け る ひ と つ の あ さ が い ま ふ た り に く る", "G5 A5 Bb5 A5 F5 G5 A5 G5 F5 Eb5 F5 G5 F5 D5 F5 D5 F5 G5 A5 Bb5 A5 F5 G5 A5 F5 G5 F5", (11, 18))]
CHANT = REPLY(" ".join("つ" if d else "と" for _, _, d in REP), "Bb4 Bb4 F4 Bb4 G4 Bb4 C5 F4 A4 F4 G4 F4 F4 Bb4 F4 C5 Bb4 F4 F4 Bb4 F4 F4 C5 F4 D5 C5 F4", (4, 16, 22))
# ============ 歌（t＝1拍の3分の1。「~」＝前の音をのばす） ============
R8 = lambda n: " | ".join(["r4"] * n)
SING = {
    "船長": "r1 F4こ1t F4ん1t G4や1t A4こ1t A4の1t Bb4ふ1t C5ね2t Bb4わ1t | C5せ2t C5ん1t D5お1 Bb4こ1t C5え1t D5ま1t Bb4す1 | r1 D5あ1t D5す1t C5わ1t D5も1t D5お1t Eb5い1t F5ち2t D5ど1t | Eb5き2t D5の1t C5お1 C5で1 Bb4す1",
    "合図": "A4う4t r8t | " + R8(7),
    "港": "r2t E4み1t A4な2t A4と1t C#5で1 r2t B4き1t | C#5み2t B4が1t A4て2t F#4お1t A4ふ1t r1t B4た1t ~1 | r2t A4わ1t C#5た2t C#5し1t D5も1 r2t C#5わ1t | D5ら1t r1t C#5て1t B4て2t A4お1t F#4ふ1t r1t A4た1t ~1 | "
          "r1t C#5い1t C#5か1t E5な2t F#5い1t E5で1 r2t C#5が1t | r1t B4の1t C#5ど1t D5で1 r1t B4つ1t C#5か1t r1t A4え1t B4て1t | F#4き1t A4て1t B4き1t C#5が1 r1t B4か1t C#5わ1t D5り2t C#5に1t | r1t B4な1t C#5い1t D5て1 r1t C#5く1t D5れ1t E5た1",
    "間に合え": "E5き2t D5の2t D5お1t F#5が2t D5も3t D5お1t A5い1t | ~2t F#5ち2t C#5ど2t D5く1t E5る4t r1t | E5い2t F#5い2t D5そ1t F#5び2t E5れ3t C#5た1t F#5ひ1t | ~2t D5と2t C#5こ2t C#5と1t B4お4t r1t | "
             "E5う2t F#5み2t G#5わ1t A5ま2t G#5る3t E5く1t F#5で1t | ~2t G#5き2t E5て2t C#5い1t E5た4t r1t | F#5ま2t E5に2t F#5あ1t A5え2t G#5ま3t F#5に1t G#5あ1t | ~2t A5え2t E5き2t C#5の1t B4お5t | r4 | r4",
    "二度目の朝": "r2t E4こ1t A4よ2t A4み1t C#5お1 r2t B4め1t | C#5く1t r1t B4て1t A4ま2t F#4た1t A4も1t A4ど1t B4す1t ~1 | r2t A4お1t C#5な2t C#5じ1t D5ひ2t D5づ1t C#5け2t C#5の1t | D5あ2t C#5さ1t B4が1 F#4く2t A4る1t ~1 | "
              "r1t C#5ち1t C#5が1t E5う2t C#5の1t D5わ1 r1 | r1t F#5き1t E5み1t F#5が1 r1t E5い1t F#5な1t E5い2t C#5こ1t | C#5と2t B4と1t r1 r1t F#5わ1t F#5た1t E5し2t D5が1t | r1t C#5す1t D5こ1t E5し1 r1t C#5つ1t D5よ1t E5い1 | r1 C#5こ2t B4と1t ~2 | r4",
    "電信室": "r4 | r4 | A4で2t A4ん1t A4し2t A4ん1t A4し1t A4つ1t A4の1t r1 | A4と2t A4お1t E5た1t E5た1t C#5く1t r2 | r1t A4ふ1t A4る1t A4え1t A4る1t A4ゆ1t A4び1t A4で1t r1t r1t A4か1t A4ぎ1t | A4お1 E5う1t E5つ2t r2 | "
           "C#5と1t C#5ん1t C#5と1t E5つ1 C#5だ1t C#5け1t C#5で1t r1t C#5い1t C#5え1t | D5る2t D5な1t E5ら1 r2 | r1t D5も1t r1t D5と1t D5は1t D5や1t F#5く1 r1t E5い1t E5え1t | D5ば2t C#5よ1t D5か1t r1t E5た1t ~1 r1 | "
           + " | ".join(["A4つ2t A4つ2t E4と1t A4つ2t F#4つ2t r1t E4と1t E4つ1t | ~1t r1t F#4つ2t E4と1t r1t E4と1t A4つ3t r2t"] * 2),
    "待つ": "r1 C#5か1t C#5ね1t C#5が1t E5ひ1t C#5と1t B4つ1t ~1 | r1 r1t B4ま1t C#5だ1t A4こ2t F#4な1t F#4い1 | r1 C#5か1t C#5ね1t C#5が1t F#5み1t r1t E5つ1t ~1 | r1 r1t B4な1t C#5み1t D5の2t C#5お1t B4と1 | "
            "r1 C#5か1t C#5ね1t C#5が1t G#5い1t F#5つ1t E5つ1t ~1 | r1 r1t C#5ゆ1t D5び1t E5が2t D5つ1t C#5め1t B4た1t B4い1t | r1 C#5か1t C#5ね1t C#5が1t A5な1t G#5な1t E5つ1t ~1 | r1 r1t C#5き1t D5の1t E5お1t E5が2t D5お1t E5わ1t F#5る1t",
    "返事": "r4 | r4 | r2t D5し1t D5ら2t C5な1t D5い1 r2t C5り1t | Bb4ず2t C5む1t D5が1 D5か1t F5え1t r1t D5て1t C5く1t Bb4る1t | r2t C5と1t D5ど2t D5い1t F5た1 r1t D5ひ1t Eb5づ1t | F5け2t D5わ1t r1 r1t G5あ1t A5し1t F5た1 | ~1 r1t F5あ1t F5し1t F5た1 Eb5で1 | D5ま2t C5つ1t ~1 r2",
    "あした": " | ".join(REPLY(*x) for x in LAST), "重なる": R8(8), "全員で打つ": CHANT + " | " + CHANT,
    "朝": "r4 | r2t D5お1t F5は2t D5よ1t C5お1 ~1 | r4 | r2t Bb4い1t D5ま2t r1t C5つ1t Eb5く1t D5よ1t r1 | r1 r1t D5あ1t Eb5し1t F5た2 | ~3 r1"}
NOTES = k.sung(SING); k.lead(NOTES)
# ============ 道具（1小節＝12の8分。t で数える） ============
RG = np.random.default_rng(173)
def M(st, b, t, v=90, **o):
    """旋律・分散和音を、t の長さで書く（"A4:2 r:1 …"）"""
    s.mel(st, b, re.sub(r":(\d+(?:\.\d+)?)", lambda m: f":{float(m[1]):g}/3" if float(m[1]) % 1 == 0 else f":{float(m[1]) / 3:.4f}", t), v=v, **o)
def B(b, t, v=102, **o): M("bs", b, t, v, gate=.93, hum=.005, **o)
ac, gc, gr, gl = (s.gtr(n, 7300 + i) for i, n in enumerate(("ac", "gc", "gr", "gl")))
SH = {"Aadd9": "x-0-2-4-2-0", "F#m7": "2-4-2-2-2-0", "Dmaj7": "x-x-0-2-2-2", "Dadd9": "x-5-4-2-3-0", "Bm7": "x-2-4-2-3-2", "E7sus4": "0-2-0-2-0-0", "A/C#": "x-4-2-2-2-0", "Am7/C": "x-3-2-0-1-0", "Fdim7": "1-2-0-1-0-x", "C#m7": "x-4-6-4-5-4", "F#7": "2-4-2-3-2-2", "E": "0-2-2-1-0-0", "D/A": "x-0-0-2-3-2", "Bm7/A": "x-0-4-4-3-2", "A5": "x-0-2-2-x-x"}
PW = {"Aadd9": "5-7-9-6-x-x", "F#m7": "2-4-2-2-x-x", "Dmaj7": "x-5-7-6-7-x", "Dadd9": "x-5-4-2-5-x", "Bm7": "7-9-7-7-x-x", "E7sus4": "0-2-2-2-x-x", "A/C#": "x-4-2-2-5-x", "Am7/C": "x-3-5-5-5-x", "Fdim7": "1-2-3-1-x-x", "C#m7": "x-4-6-4-5-x", "F#7": "2-4-2-3-x-x", "E": "0-2-2-4-x-x", "A5": "5-7-7-x-x-x"}
for D_x in (SH, PW):
    for c_, sh_ in D_x.items(): assert {(GT.TU[6 - i] + int(f)) % 12 for i, f in enumerate(sh_.split("-")) if f != "x"} <= set(pcs(c_)), (c_, sh_, "音", sorted({(GT.TU[6 - i] + int(f)) % 12 for i, f in enumerate(sh_.split("-")) if f != "x"} - set(pcs(c_))))
def hit(g, b, t, L, D, v, sp=.010, dr_="D", only=None): q = b * 4 + t * T; g.strum(q, L * T, D[k.at(q + .02)], dr_, v + RG.normal(0, 2), sp, only=only)
def strum(g, b, pat, v, D=SH, sp=.012, end=12):
    """12の8分の、手を止めないかき鳴らし。D 強く・d ふつう・u 上へ（細い弦だけ）"""
    I = [i for i, x in enumerate(pat) if x != "."]
    for n, i in enumerate(I): q = b * 4 + i * T; sh = D[k.at(q + .02)]; L = sorted(g.fr(sh), reverse=True); x = pat[i]; nx = I[n + 1] if n + 1 < len(I) else end; g.strum(q, (nx - i) * T * .98, sh, "D" if x in "Dd" else "U", v * {"D": 1.10, "d": .86, "u": .72}[x] + RG.normal(0, 2), sp, only=L if x == "D" else L[:4] if x == "d" and RG.random() < .4 else L[-4:])
def pick(g, b, pat, v, D=SH):
    """指で1本ずつ: pat＝[(t, 弦, 強さの足し引き)]。小節の終わりまで、のばす"""
    for t, st, dv in pat: f = g.fr(D[k.at(b * 4 + t * T + .02)]); st in f and g.note(b * 4 + t * T + RG.normal(0, .006), ((6 if len(k.cs(b)) == 2 and t < 6 else 12) - t) * T * .98, st, f[st], v + dv + RG.normal(0, 3))
def two(g, b, t, L, n1, n2, v):
    """2つの弦を、いっしょに（細い弦どうし）"""
    for n, S in ((n2, (1, 2, 3)), (n1, (2, 3, 4))):
        p = n2m(n); c = [(x, p - GT.TU[x]) for x in S if 0 <= p - GT.TU[x] <= 14]; st, f = min(c, key=lambda y: (abs(y[1] - 6), y[0])); g.note(b * 4 + t * T + RG.normal(0, .004), L * T, st, f, v + RG.normal(0, 3))
def D(b, v=1.0, **I): s.dr("kt", b, v=v, hum=.004, **I)
GM = {36: "K", 38: "S", 40: "S", 37: "SS", 48: "T1", 50: "T1", 45: "T2", 47: "T2", 43: "T3", 58: "T4", 46: "HH", 26: "HH", 42: "HC", 22: "HC", 44: "P", 49: "C1", 55: "SP", 57: "C2", 52: "C2", 51: "RD", 59: "RD", 53: "RB"}
def _gmd(f):
    m = mido.MidiFile(f); o = []
    for tr in m.tracks:
        t = 0
        for x in tr:
            t += x.time
            if x.type == "note_on" and x.velocity > 0 and x.note in GM: o.append((t / m.ticks_per_beat, GM[x.note], x.velocity))
    return sorted(o)
GD = os.environ.get("GMD", "/tmp/vp25/gmd/groove") + "/drummer6/session1/"; RA, RBB = _gmd(GD + "4_rock_80_beat_6-8.mid"), _gmd(GD + "2_rock_70_beat_6-8.mid")
CY = {"RD": .72, "RB": .62, "HH": .62, "HC": .8, "C1": .8, "C2": .8, "SP": .7}
def real(b, src, n, v=1.0, R=None, drop=(), a=0, e=None, put=None):
    """本物の演奏（8分の6）の src 小節から n 小節。元の1小節（4分3つ）が、この曲の1小節（12の8分）になる。a〜e は t"""
    e = n * 12 if e is None else e
    for t, i, w in R or RA:
        q = (t - src * 3) * 4
        if a - .4 <= q < e - .4 and i not in drop: i = (put or {}).get(i, i); s.hit("kt", b * 4 + max(0, q) * T, i, float(np.clip(w * v * CY.get(i, 1), 14, 127)))
DASH = ("E5", "E5", "E5", "C#5", "B4", "C#5", "E5"); LOW = {"E5": "A4", "C#5": "E4", "B4": "E4"}      # 長い音の旋律と、下にそえる音
def signal(b, v=100, g=True, oj=True, dots=True, upto=24, tr=0):
    """前奏のくり返しの形: 長い音はギター（2つの弦）、短い音は1オクターブ上のガラス。シンセは、両方を跳びまわる。tr＝半音いくつ上"""
    up = lambda x: songvoc.nm(n2m(x) + tr)
    i = 0
    for t, L, dash in AITAI:
        if t >= upto: break
        if dash:
            n = DASH[i]; i += 1; g and two(gc, b, t, L * .92 if t < 19 else 4.5, up(LOW[n] if not (tr and n == "E5") else "E4"), up(n), v); oj and s.add("oj", b * 4 + t * T, L * T * .8, n2m(n) - 12 + tr, v - 6)
        else: dots and s.add("pk", b * 4 + t * T, T * .5, n2m("A5") + tr, v - 4); dots and s.add("pk", b * 4 + t * T, T * .5, n2m("A6") + tr, v - 22); oj and s.add("oj", b * 4 + t * T, T * .5, n2m("A5") + tr, v)
# ============ 1. 船長（声と、船の鐘だけ。八点鐘＝日付が変わる合図。2つずつ、4回） ============
for i, t in enumerate((0, 9, 0, 9)):
    for j in (0, 2): s.add("bell", (AT["船長"] + i) * 4 + (t + j) * T, 3.0 if i < 3 else (12 - t - j) * T, n2m("F5"), 96 - j * 4)
# ============ 2. 合図（全員。信号の形は変わらずに、下の和音だけが動く） ============
b0 = AT["合図"]
for i in (0, 2, 4, 6): signal(b0 + i, 104)
for i in range(8):
    b = b0 + i; last = i == 7
    hit(gl, b, 0 if i in (0,) else 0, 6.8 if i % 2 == 0 else 8.6, PW, 104); (i % 2 == 0) and hit(gl, b, 7, 4.8, PW, 98)
    strum(gr, b, ("D.d.D.d.d.D.", "D.d.D.d.D...")[i % 2] if not last else "D.d.D.d.....", 92, end=12 if not last else 9)
for i, t in enumerate(("A1:4 A1:3 E2:3 A1:2", "A1:4 E2:2 A2:1 E2:2 C#2:1 E2:1 G#1:1", "F#1:4 F#1:3 C#2:3 F#1:2", "F#1:4 C#2:2 F#2:1 E2:2 C#2:1 A1:1 E2:1", "D2:4 D2:3 A1:3 D2:2", "D2:4 A2:2 F#2:1 A2:2 F#2:1 E2:1 C#2:1", "B1:4 B1:3 F#2:3 B1:2", "E2:4 B1:2 D2:1 E2:2 r:3")): B(b0 + i, t, 106)
for i in range(7): D(b0 + i, K=("O.....O.o...", "O..o..O.....")[i % 2], S=("....O.....O.", "....O...-.O.")[i % 2] if i != 3 else "....O...ooOo", RD="x.x.x.x.x.x.", v=1.0)
D(b0 + 7, K="O.....O.....", S="....O...O...", T1=".........O..", T2="..........o.", T4="...........O", v=1.0); s.hit("kt", b0 * 4, "C1", 116); s.hit("kt", (b0 + 4) * 4, "C2", 108)
for i, t in ((1, "r:8 C#6:1 B5:1 A5:1 E5:1"), (3, "r:8 C#6:1 A5:1 F#5:1 C#5:1"), (5, "r:8 F#6:1 D6:1 A5:1 F#5:1")): M("pno", b0 + i, t, 96, dyn=(0, -8))      # 信号のすき間に、ピアノの返事
for i, t in ((4, "F#4,A4,C#5:6 F#4,A4,C#5:6"), (5, "F#4,A4,C#5:8 r:4"), (6, "F#4,A4,B4:6 F#4,A4,B4:6")): M("pno", b0 + i, t, 80)
for i in range(8): s.add("sub", (b0 + i) * 4, 3.5 if i < 7 else 2.6, k.rt(k.ch(b0 + i), 26), 72)
k.cut("gl", (b0 + 7) * 4 + 3.0, 1e9); k.cut("gr", (b0 + 7) * 4 + 3.0, 1e9)
# ============ 3. 港（アコギ1本。低い音は、ずっと同じ＝船が、まだ港につながれている） ============
PK = {"Aadd9": [(0, 5, 6), (2, 3, -4), (4, 2, 0), (6, 4, 2), (8, 3, -4), (9, 1, 2), (10, 2, -4)], "D/A": [(0, 5, 6), (2, 3, -4), (4, 2, 0), (5, 1, 2), (6, 4, 2), (8, 3, -4), (10, 2, -2)], "Bm7/A": [(0, 5, 6), (2, 3, -4), (4, 2, 0), (6, 4, 2), (8, 2, -2), (9, 1, 2), (10, 3, -6)], "F#m7": [(0, 6, 6), (2, 3, -4), (4, 2, 0), (6, 4, 2), (8, 3, -4), (10, 1, 0)], "Bm7": [(0, 5, 6), (2, 3, -4), (4, 2, 0), (6, 4, 2), (8, 3, -4), (10, 1, 0)], "E7sus4": [(0, 6, 6), (2, 3, -4), (4, 2, 0), (6, 5, 2), (8, 3, -2), (10, 1, 4)]}
def harbor(b, n, v=88): [pick(ac, b + i, PK[k.ch(b + i)], v) for i in range(n)]
b0 = AT["港"]; harbor(b0, 8)
for b, T_ in ((b0 + 1, ((9, "E5"), (11, "E5"))), (b0 + 3, ((9, "E5"), (11, "E5"))), (b0 + 4, ((1, "A5"), (2, "E5")))): [two(gc, b, t, 1.8, LOW.get(n, "E5"), n, 78) if n != "A5" else s.add("pk", b * 4 + t * T, T * .5, n2m(n), 74) for t, n in T_]      # 信号が、出かかって、止まる
for i, t in enumerate(("F#1:8 C#2:4", "A1:8 F#1:4", "B1:6 F#2:3 B1:3", "E2:6 B1:3 E2:3")): B(b0 + 4 + i, t, 88 + i * 3)
for i in range(4, 8): D(b0 + i, K="o.....x....." if i < 7 else "o.....x..x.x", SS="....o.....o.", HC="x.x.x.x.x.x." if i < 7 else "x.x.x.x.....", v=.62 + (i - 4) * .05)
D(b0 + 7, T4="..........ox", S="........-xoO", v=.8)
# ============ 4. 間に合え（歌が、信号のリズム。伴奏は、大きな波） ============
b0 = AT["間に合え"]
WV = ("D3 A3 D4 F#4 A4 D5 F#5 D5 A4 F#4 D4 A3", "C#3 A3 E4 A4 C#5 E5 C5 A4 G4 E4 C4 G3", "B2 F#3 B3 D4 F#4 A4 D5 A4 F#4 D4 B3 F#3", "E3 B3 D4 A4 B4 D5 B4 G#4 F4 D4 B3 F3", "F#3 C#4 E4 A4 C#5 E5 A5 E5 C#5 A4 E4 C#4", "C#3 G#3 B3 E4 G#4 B4 E5 C#5 A#4 F#4 E4 C#4", "B2 F#3 B3 D4 F#4 A4 D5 A4 F#4 D4 B3 A3", "E3 B3 E4 G#4 B4 E5 B4 G#4 E4 B3 G#3 E3")
for i, t in enumerate(WV): M("pno", b0 + i, " ".join(f"{n}{'' if j % 6 else ''}:1" for j, n in enumerate(t.split())), 84, gate=1.35, dyn=(6 if i % 2 == 0 else 0, 0))
for i in range(8):
    b = b0 + i; q = len(k.cs(b)); hit(gl, b, 0, 5.8 if q == 2 else 6.8, PW, 106); hit(gl, b, 6 if q == 2 else 7, 5.6 if q == 2 else 4.8, PW, 100)
    strum(gr, b, ("D.d.D.d.d.D.", "D.d.D.D.d.D.")[q - 1], 92); s.comp("og", b, [n2m(x) for x in {"Dadd9": "D4,F#4,A4", "A/C#": "C#4,E4,A4", "Bm7": "D4,F#4,A4", "E7sus4": "D4,E4,A4", "F#m7": "C#4,E4,A4", "C#m7": "C#4,E4,G#4", "E": "B3,E4,B4"}[k.ch(b)].split(",")], "O___________" if q == 1 else "O_____......", v=66, n=12); s.add("sub", b * 4, 1.9 if q == 2 else 3.6, k.rt(k.ch(b), 26), 74)
for i, t in enumerate(("D2:4 D2:3 A1:3 D2:2", "C#2:4 E2:2 C2:4 C2:2", "B1:4 B1:3 F#2:3 B1:2", "E2:4 B1:2 F2:4 F2:2", "F#1:4 F#1:3 C#2:3 F#1:2", "C#2:4 G#1:2 F#1:4 A#1:2", "B1:4 B1:3 F#2:3 B1:2", "E2:4 E2:3 B1:2 E2:1 G#1:2")): B(b0 + i, t, 108)
real(b0, 13, 7, 1.12, put={"SS": "S"}); real(b0 + 7, 21, 1, 1.05); s.hit("kt", b0 * 4, "C1", 116); s.hit("kt", b0 * 4, "K", 116); s.hit("kt", (b0 + 4) * 4, "C2", 108)
b = b0 + 8; signal(b, 104); hit(gl, b, 0, 6.8, PW, 106); hit(gl, b, 7, 4.8, PW, 100); hit(gl, b + 1, 0, 5.8, PW, 104); hit(gl, b + 1, 6, 2.6, PW, 104); strum(gr, b, "D.d.D.d.d.D.", 94); strum(gr, b + 1, "D.d.D.D.....", 94, end=9); B(b, "A1:4 A1:3 E2:3 A1:2", 108); B(b + 1, "F#1:4 C#2:2 E2:3 r:3", 108); D(b, K="O.....O.o...", S="....O.....O.", RD="x.x.x.x.x.x.", C1="O...........", v=1.0); D(b + 1, K="O.....O.....", S="....O.O.....", RD="x.x.x.......", v=1.0); s.add("sub", b * 4, 3.6, 33, 74); s.add("sub", b * 4 + 4, 1.9, 30, 74)
for g in ("gl", "gr"): k.cut(g, (b + 1) * 4 + 3.0, 1e9)      # きゅうに止まって、同じ朝が来る
# ============ 5. 二度目の朝（はじめの4小節は、「港」とまったく同じ。「ちがうのは」から、道がわかれる） ============
b0 = AT["二度目の朝"]; harbor(b0, 4)
for b, T_ in ((b0 + 1, ((9, "E5"), (11, "E5"))), (b0 + 3, ((9, "E5"), (11, "E5")))): [two(gc, b, t, 1.8, LOW[n], n, 78) for t, n in T_]
for i, (l, r_) in enumerate((("D2 A2 F#3", "A4,E5,F#5"), ("F#2 C#3 A3", "A4,C#5,E5"), ("B2 F#3 D4", "A4,D5,F#5"), ("E2 B2 A3", "B4,D5,E5"), ("A2 E3 C#4", "A4,B4,E5"))): l = l.split(); M("pno", b0 + 4 + i, f"{l[0]}:1 {l[1]}:1 {l[2]}:10", 70 + i * 3, gate=1.0); M("pno", b0 + 4 + i, f"r:2 {r_}:10", 62 + i * 3, gate=1.0, roll=.02)
for i, t in enumerate(("D2:12", "F#1:12", "B1:8 F#2:4", "E2:12", "A1:12")): B(b0 + 4 + i, t, 84 + i * 3)
for i in (6, 7): D(b0 + i, K="o.....x.....", SS="....o.....o.", v=.7)
# ============ 6. 電信室（電鍵をたたく音が、そのまま、リズムになる。ベースも、同じ信号） ============
b0 = AT["電信室"]
def key(b, v=1.0, upto=24):
    for t, L, dash in AITAI: t < upto and s.hit("kt", b * 4 + t * T, "SS", (104 if dash else 78) * v)
ROOT = {"A5": 33, "Dadd9": 38, "F#m7": 30, "Dmaj7": 38, "Bm7": 35, "E7sus4": 28, "Aadd9": 33}
def code_bass(b, v=104):
    for t, L, dash in AITAI: q = b * 4 + t * T; r = ROOT[k.at(q + .02)]; r = r if r >= 30 else r + 12; s.add("bs", q, L * T * .82 if dash else T * .42, r if dash else r + 12, v if dash else v - 8)
key(b0 - 1, .66, 10); key(b0, .92); code_bass(b0, 100)      # 前の小節から、電鍵の音だけが、先に聞こえてくる
for i in (2, 4, 6, 8): key(b0 + i, .9 if i < 6 else .8); code_bass(b0 + i, 102 + i // 2)
for i in range(10): D(b0 + i, K="o.....o....." if i < 6 else "o.....o.o...", HC="................"[:12] if i < 4 else "x.x.x.x.x.x.", S="............" if i < 6 else "....x.....x." if i < 8 else "....o.....o.", v=.86 + i * .014)
for b, t, N_ in ((b0 + 3, 6, ("E5", "E5")), (b0 + 5, 6, ("E5", "E5", "A5")), (b0 + 7, 6, ("E5", "E5", "A5", "E5", "C#5"))):
    q = t
    for n in N_: (two(gc, b, q, 1.8, LOW[n], n, 92) if n != "A5" else s.add("pk", b * 4 + q * T, T * .5, n2m(n), 92)); q += 2 if n != "A5" else 1      # 返事のかわりに、信号の頭だけ
for i in range(6, 10): hit(gl, b0 + i, 0, 11.6, PW, 84 + (i - 6) * 6); strum(gr, b0 + i, "D.....d.....", 82 + (i - 6) * 4)
real(b0 + 9, 8, 1, 1.0, drop=("RD", "RB", "K"), a=5.6)
# 全員で、信号を打つ
b = b0 + 10
for w in (0, 2):
    i = 0
    for t, L, dash in AITAI:
        q = (b + w) * 4 + t * T
        if dash: L_ = L * .9 if t < 19 else 4.4; hit(gl, b + w, t, L_, PW, 106); hit(gr, b + w, t, L_, SH, 98); s.hit("kt", q, "K", 116); r = ROOT[k.at(q + .02)]; s.add("bs", q, L_ * T, r if r >= 30 else r + 12, 110); n = DASH[i]; i += 1; s.add("oj", q, L * T * .8, n2m(n) - 12, 96)
        else: s.hit("kt", q, "S", 114); s.add("pk", q, T * .5, n2m("A5"), 98); s.add("pk", q, T * .5, n2m("A6"), 78); s.add("oj", q, T * .5, n2m("A5"), 100)
for i in range(4): D(b + i, RD="x.x.x.x.x.x." if i < 3 else "x.x.x.x.....", v=.95); s.add("sub", (b + i) * 4, 3.6 if i < 3 else 2.9, k.rt(k.ch(b + i), 26), 74)
s.hit("kt", b * 4, "C1", 116); s.hit("kt", (b + 2) * 4, "C2", 110); D(b + 1, T1="..........o.", T4="...........o", v=.95)
# ============ 7. 待つ（鐘が、1小節に1つずつふえる。送る信号は、だんだん短くなる。返事は、ない） ============
b0 = AT["待つ"]
for i in range(8):
    for j in range(i + 1): s.add("bell", (b0 + i) * 4 + (0, 1, 3, 4, 6, 7, 9, 10)[j] * T, 2.4 if i < 7 else (12 - (0, 1, 3, 4, 6, 7, 9, 10)[j]) * T, n2m("E5"), 82 + i + (4 if j % 2 == 0 else 0))
for w, n in ((0, 24), (2, 18), (4, 13), (6, 9)): signal(b0 + w, 66 - w, oj=False, upto=n)
for i, l, r_, n in ((0, "F#2 C#3 A3", "C#4,E4", 24), (2, "D2 A2 F#3", "A3,E4", 24), (4, "B1 F#2 D3", "A3,C#4", 24), (6, "C#2 G#2 E3", "B3,E4", 12), (7, "E2 B2 A3", "B3,D4", 12)): x = l.split(); M("pno", b0 + i, f"{x[0]}:1 {x[1]}:1 {x[2]}:{n - 2}", 62 + i, gate=1.0); M("pno", b0 + i, f"r:2 {r_}:{n - 2}", 54 + i, gate=1.0, roll=.02)
B(b0 + 4, "B1:24", 74); B(b0 + 6, "C#2:12", 80); B(b0 + 7, "E2:12", 86)
# ============ 8. 返事（曲の高さが、半音もどる＝あした。右から、知らないリズムが聞こえる。「港」のアコギが、向こう側で鳴っている） ============
def down(c):
    """和音の名前を、半音下げる（変ロの場面を、イの場面と同じ押さえ方で弾くため）"""
    f = lambda r: {"Bb": "A", "Eb": "D", "F": "E", "G": "F#", "C": "B", "D": "C#"}[r]; a = c.split("/"); n = 2 if a[0][1:2] == "b" else 1; return f(a[0][:n]) + a[0][n:] + ("/" + f(a[1]) if len(a) > 1 else "")
FL = {c for v in k.CH.values() for c in v.split() if re.match(r"(Bb|Eb|F(?!#)|Gm|Cm|Dm)", c) and c not in ("Fdim7",)}
SH["E7"] = "0-2-0-1-0-0"; PW["E7"] = "0-2-0-1-x-x"
SHB = {c: SH[down(c)] for c in FL if down(c) in SH}; PWB = {c: PW[down(c)] for c in FL if down(c) in PW}
a2, r2, l2 = s.gtr("ac", 7310), s.gtr("gr", 7311), s.gtr("gl", 7312); gd, ld = s.gtr("gd", 7313), s.gtr("ld", 7314)      # a2・r2・l2 は、カポを1つめにはめたギター
for g_ in (a2, r2, l2): g_.TU = {q: p + 1 for q, p in GT.TU.items()}
HIS = "F4 F4 F4 D4 F4 G4 D4 Eb4 D4 F4 G4 Bb4 A4 G4 F4".split()
def reply(b, v=96, up=0, dots=True, g=True):
    """「アシタデマツ」。長い音は、右のギターの低い所。短い音は、ガラス"""
    i = 0
    for t, L, dash in REP:
        q = b * 4 + t * T
        if dash:
            p = n2m(HIS[i]) + up; i += 1; c = [(x, p - GT.TU[x]) for x in (1, 2, 3, 4) if 0 <= p - GT.TU[x] <= 20]; st, f = min(c, key=lambda y: abs(y[1] - (8 if not up else 13))); g and gd.note(q + RG.normal(0, .004), L * T * .95, st, f, v + RG.normal(0, 3))
        elif dots: s.add("pk", q, T * .5, n2m("F5") + up, v - 6)
b0 = AT["返事"]; reply(b0, 92)
def harbor2(b, n, v=84, at=0): [pick(a2, b + i, PK[down(k.ch(b + i))], v, SHB) for i in range(at, n)]
harbor2(b0, 6, 84, 2)
for i, t in enumerate(("G1:8 D2:4", "Bb1:8 G1:4")): B(b0 + 4 + i, t, 86 + i * 4)
for i in (4, 5): D(b0 + i, K="o.....x.....", SS="....o.....o.", HC="x.x.x.x.x.x.", v=.66)
M("pno", b0 + 6, "C3,G3,Eb4:12", 60, gate=1.0); B(b0 + 6, "C2:12", 80)
real(b0 + 7, 22, 1, 1.05, drop=("RD",), a=5.6); B(b0 + 7, "F1:6 F1:2 F1:1 A1:1 C2:1 D2:1", 100, dyn=(-10, 8)); D(b0 + 7, K="......o.o.oo", v=.95)
# ============ 9. あした（歌が、返事のリズム。はじめて、きみと同じリズムで歌う） ============
def wall(b0, n, v=106):
    for i in range(n): b = b0 + i; hit(l2, b, 0, 6.8, PWB, v); hit(l2, b, 7, 4.8, PWB, v - 6)
b0 = AT["あした"]; wall(b0, 8); wall(b0 + 12, 4); MID = range(8, 12)      # 「きのうの わたしが 手を ふるよ」の4小節だけ、壁が消えて、港のアコギにもどる
PK |= {"Dadd9": [(0, 5, 6), (2, 3, -4), (4, 2, 0), (6, 4, 2), (8, 3, -4), (9, 1, 2), (10, 2, -4)], "E": [(0, 6, 6), (2, 3, -4), (4, 2, 0), (6, 4, 2), (8, 3, -4), (10, 1, 0)], "C#m7": [(0, 5, 6), (2, 3, -4), (4, 2, 0), (6, 4, 2), (8, 3, -4), (10, 1, 0)]}
harbor2(b0, 12, 94, 8)
WV2 = {"Ebadd9": "Eb3 Bb3 Eb4 G4 Bb4 F5 G5 F5 Bb4 G4 Eb4 Bb3", "Bb/D": "D3 Bb3 F4 Bb4 D5 F5 Bb5 F5 D5 Bb4 F4 D4", "Cm7": "C3 G3 C4 Eb4 G4 Bb4 Eb5 Bb4 G4 Eb4 C4 G3", "F": "F3 C4 F4 A4 C5 F5 A5 F5 C5 A4 F4 C4", "Gm7": "G2 D3 G3 Bb3 D4 F4 Bb4 F4 D4 Bb3 G3 D3", "Dm7": "D3 A3 D4 F4 A4 C5 F5 C5 A4 F4 D4 A3", "F7": "F2 C3 F3 A3 Eb4 A4 C5 A4 Eb4 C4 A3 F3", "Bbadd9": "Bb2 F3 D4 F4 Bb4 C5 F5 C5 Bb4 F4 D4 F3"}
BR = {"Ebadd9": ("Eb2:4 Eb2:3 Bb1:3 Eb2:2", "Eb2:4 G2:2 Bb2:1 G2:2 Eb2:1 F2:2"), "Bb/D": ("D2:4 D2:3 F2:3 D2:2",) * 2, "Cm7": ("C2:4 C2:3 G1:3 C2:2", "C2:4 Eb2:2 G2:1 Eb2:2 C2:1 G1:2"), "F": ("F1:4 F1:3 C2:3 F1:2", "F1:4 A1:2 C2:1 F2:2 C2:1 A1:2"), "Gm7": ("G1:4 G1:3 D2:3 G1:2",) * 2, "Dm7": ("D2:4 D2:3 A1:3 F1:2",) * 2, "F7": ("F1:4 F1:2 A1:1 C2:2 Eb2:1 F2:2",) * 2, "F7sus4": ("F1:4 F1:3 C2:3 F1:2",) * 2, "Bbadd9": ("Bb1:4 Bb1:3 F1:3 Bb1:2", "Bb1:4 D2:2 F2:1 Bb2:2 F2:1 D2:2")}
OG = {"Ebadd9": "Eb4,G4,Bb4", "Bb/D": "D4,F4,Bb4", "Cm7": "Eb4,G4,Bb4", "F": "C4,F4,A4", "Gm7": "D4,F4,Bb4", "Dm7": "D4,F4,A4", "F7": "C4,Eb4,A4", "F7sus4": "C4,Eb4,Bb4", "Bbadd9": "D4,F4,Bb4"}
def bed(b, v=66, bass=108): c = k.ch(b); s.comp("og", b, [n2m(x) for x in OG[c].split(",")], "O___________", v=v, n=12); s.add("sub", b * 4, 3.6, k.rt(c, 26), 74); bass and B(b, BR[c][b % 2], bass)
for i in range(16):
    b = b0 + i
    if i in MID: B(b, ("Eb2:7 Bb1:3 Eb2:2", "F1:7 C2:3 F1:2", "G1:7 D2:3 G1:2", "D2:7 A1:3 F1:2")[i - 8], 100); continue
    bed(b); strum(r2, b, ("D.d.D.d.d.D.", "D.d.D.dud.D.")[i % 2], 94, SHB)
    if i < 8: M("pno", b, " ".join(n + ":1" for n in WV2[k.ch(b)].split()), 86, gate=1.35, dyn=(4, 0))
for i in (8, 10, 12, 14): signal(b0 + i, 100 if i < 12 else 88, tr=1, oj=False)      # うしろ半分は、わたしの信号「アイタイ」が、歌の下で鳴りつづける
real(b0, 9, 7, 1.12, put={"SS": "S"}); real(b0 + 7, 12, 1, 1.12); [D(b0 + i, K="o.....o.....", SS="....o.....o.", HC="x.x.x.x.x.x.", v=.8) for i in (8, 9, 10)]; D(b0 + 11, K="o.....o.oo.o", SS="....o.......", S=".......-xooO", v=.94); real(b0 + 12, 13, 3, 1.14, put={"SS": "S"}); real(b0 + 15, 21, 1, 1.08)
for q, c_ in ((0, "C1"), (4, "C2"), (8, "C1"), (12, "C2")): s.hit("kt", (b0 + q) * 4, c_, 114)
# ============ 10. 重なる（左が「アイタイ」、右が「アシタデマツ」。2つの信号が、はじめて、同時に鳴る。その上で、ギターが歌う） ============
b0 = AT["重なる"]; wall(b0, 8, 108)
for i in (0, 2, 4, 6): signal(b0 + i, 100, tr=1, oj=False)
reply(b0, 104, up=12, dots=False); reply(b0 + 4, 106, up=12, dots=False)
for i in range(8): bed(b0 + i, 64); strum(r2, b0 + i, "D.....D.....", 88, SHB)
def lead(b, t, v=106):
    q = 0; near = 11
    for w in t.split():
        n, d = w.split(":"); d = float(d); m = n.rstrip("^/")
        if m != "r":
            p = n2m(m); c = [(x, p - GT.TU[x]) for x in (1, 2, 3) if 0 <= p - GT.TU[x] <= (24 if "^" in n else 22)]; st, f = min(c, key=lambda y: abs(y[1] - near)); near = .6 * near + .4 * f; B_ = b * 4 + q * T
            if "/" in n: ld.note(B_, .09, st, max(0, f - 2), v - 14); ld.note(B_ + .09, d * T - .1, st, f, v)
            elif "^" in n: ld.note(B_, d * T * .98, st, f - 2, v + 4, 2, .11)
            else: ld.note(B_ + RG.normal(0, .006), d * T * .98, st, f, v + RG.normal(0, 3))
        q += d
for i, t in enumerate(("D5:6 F5:3 G5/:3", "Bb5^:9 A5:3", "F5:5 G5:1 F5:3 D5:3", "C5:3 F5/:3 A5:6", "Bb5:6 C6:3 D6^:3", "D6:7 C6:2 Bb5:3", "C6/:4 Bb5:2 G5:3 F5:3", "F5:8 r:4")): lead(b0 + i, t)
real(b0, 13, 3, .94, RBB); real(b0 + 3, 16, 1, .94, RBB); real(b0 + 4, 15, 3, 1.1, put={"SS": "S"}); real(b0 + 7, 22, 1, 1.05); s.hit("kt", b0 * 4, "C1", 116); s.hit("kt", (b0 + 4) * 4, "C2", 112)
# ============ 11. 全員で打つ（声も、楽器も、みんなで「アシタデマツ」） ============
b0 = AT["全員で打つ"]
for w in (0, 4):
    for t, L, dash in REP:
        q = (b0 + w) * 4 + t * T; b = b0 + w + t // 12; tt = t % 12
        if dash: hit(l2, b, tt, L * .9, PWB, 108); hit(r2, b, tt, L * .9, SHB, 100); s.hit("kt", q, "K", 116); r_ = k.rt(k.at(q + .02), 30); s.add("bs", q, L * T * .88, r_, 110)
        else: s.hit("kt", q, "S", 114); [s.add("pk", q, T * .5, n2m(x), y) for x, y in (("Bb5", 98), ("Bb6", 78))]
    reply(b0 + w, 96, up=12, dots=False)
for i in range(8): s.add("sub", (b0 + i) * 4, 3.6 if i < 7 else 3.0, k.rt(k.ch(b0 + i), 26), 76); D(b0 + i, RD="x.x.x.x.x.x." if i < 7 else "x.x.x.x.x...", v=.95); i >= 4 and s.comp("og", b0 + i, [n2m(x) for x in OG[k.ch(b0 + i)].split(",")], "O___________", v=70, n=12)
for i in (0, 4): s.hit("kt", (b0 + i) * 4, "C1", 116)
s.hit("kt", (b0 + 7) * 4 + 11 * T, "K", 118); s.hit("kt", (b0 + 7) * 4 + 11 * T, "C2", 110); hit(l2, b0 + 7, 11, .8, PWB, 110); hit(r2, b0 + 7, 11, .8, SHB, 106); s.add("bs", (b0 + 7) * 4 + 11 * T, T * .8, 34, 112)
for g_ in ("gl", "gr"): k.cut(g_, (b0 + 8) * 4 - .02, 1e9)
# ============ 12. 朝（鐘が、1つだけ。新しい日） ============
b0 = AT["朝"]; s.add("bell", b0 * 4 + 2 * T, 6.0, n2m("F5"), 96)
harbor2(b0, 4, 78, 1); pick(a2, b0 + 4, [(0, 5, 6), (1, 4, 0), (2, 3, 0), (3, 2, 2)], 80, SHB)
for t, n, st in ((3, "Bb4", 3), (3, "F5", 1)): p = n2m(n); gd.note((b0 + 4) * 4 + (t + 6) * T, 5.0, st, p - GT.TU[st], 70)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if n in ("船長", "待つ", "朝"): return ("~" if L >= .95 else "")
    if n in ("間に合え", "電信室", "あした", "全員で打つ") and (n != "電信室" or q >= 40):
        if L >= .6 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and L >= .6: mk += "/"
        return mk + ("~" if L >= 1.3 else "")
    return ("!" if x["head"] else "?" if L <= .34 and x["pos"] % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .6 else "") + ("~" if L >= 1.3 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith("maj7") and x == split_(k.at(b))[0] and d >= .45)] or pcs(k.at(b))
CN = [e for e in NOTES if k.where(e[0])[0] in ("間に合え", "あした", "全員で打つ") or (AT["電信室"] + 10) * 4 - .1 <= e[0] < FIN("電信室")]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VX.N["voc2"] = sorted(VX.under(NOTES, PCS, (AT["間に合え"] + 4) * 4 - .1, (AT["間に合え"] + 8) * 4) + VX.under(NOTES, PCS, (AT["電信室"] + 12) * 4 - .1, FIN("電信室")) + VX.under(NOTES, PCS, (AT["あした"] + 4) * 4 - .1, (AT["あした"] + 8) * 4 - .1) + VX.under(NOTES, PCS, (AT["あした"] + 12) * 4 - .1, FIN("あした") - .1) + VX.under(NOTES, PCS, (AT["全員で打つ"] + 4) * 4 - .1, FIN("全員で打つ")))
VO = os.environ.get("VOICE", "cute")
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"船長": (-.3, -.2), "合図": (-.1, -.1), "港": (-.2, .06), "間に合え": (.18, .28), "二度目の朝": (-.2, .06), "電信室": (-.08, .26), "待つ": (-.32, -.14), "返事": (-.3, .02), "あした": (.24, .34), "全員で打つ": (.26, .32), "朝": (-.3, -.24)}); VB = {"verse": 11, "pre": 11, "chorus": 15, "intro": 10}
    if W("voc"): VX.sing("voc", NOTES, VO, tune, VB, DY, more=dict(human=.18, hCons=1.6, zCons=1.5, softTsu=.45))
    if W("dbl1"): VX.sing("dbl1", CN, VO, tune, {"chorus": 10, "pre": 9}, [], human=.4, more=SV_(.2, .985) | dict(zCons=1.2, softTsu=.6))
    if W("dbl2"): VX.sing("dbl2", CN, VO, tune, {"chorus": 10, "pre": 9}, [], human=.4, more=SV_(.2, 1.02) | dict(zCons=1.2, softTsu=.6))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 9, "pre": 9}, [], human=.3, more=SV_(.4, .97) | dict(zCons=1.2))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"船長": -17, "合図": -11.8, "港": -15.6, "間に合え": -11.4, "二度目の朝": -15.4, "電信室": -12.6, "待つ": -16, "返事": -15.4, "あした": -11.2, "重なる": -11.4, "全員で打つ": -11.2, "朝": -16.2}
KTGT = [-6, 0, -1.2, -2.2, -2.2, -3.2, -5.2, -8.4, -13.5]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs",); LEADS = {"合図": ["gc", "pk", "oj"], "重なる": ["ld"], "*": []}; SKIP = ("mel",); FADE = 1.2; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テトの、船と電報のロック。前奏とサビのリズムが、モールス信号の「アイタイ」）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    return {"kt": d(lv=-16.8, tr=(2, 0), peak=15, rm=-18, pl=-24), "bs": d(lv=-15.5, eq=[H(38), ("pk", 230, -1.5, 1), ("pk", 850, 2.5, .8)], comp=(3, 2.3, 16, 140), peak=14, duck=.8, rm=-27), "sub": d(lv=-25, eq=[H(25), ("lpf", 900)], duck=2),
        "pno": d(lv=-20, eq=[H(60), ("pk", 300, -2, 1), ("pk", 3200, 1, 1)], comp=(4, 2, 14, 140), w=1.1, rm=-20, pl=-18, hl=-21, au={"二度目の朝": 2.5, "待つ": 3, "返事": 2}, **vk(2100, 3)), "ac": d(lv=-16.5, eq=[H(85), ("pk", 240, -2, 1), ("hs", 7000, 1.5)], w=1.1, rm=-20, pl=-18, hl=-20, **vk(2300, 1.5)),
        "gc": d(lv=-17.5, eq=[H(150), ("pk", 2600, 1.5, .9), ("hs", 7500, 1)], w=1.0, pan=-.22, rm=-20, pl=-16, hl=-18, au={"あした": -5, "重なる": -1}, **vk(2500, 2)), "gd": d(lv=-18, eq=[H(120), ("pk", 2400, 1, .9)], w=1.0, pan=.32, rm=-20, pl=-15, hl=-17, au={"返事": 1.5, "全員で打つ": -2}, **vk(2500, 2)), "ld": d(lv=-19.2, eq=[H(180), ("pk", 3000, -2.5, 1), ("hs", 6500, -3)], pan=.05, w=.8, rm=-23, pl=-17, hl=-18), "gr": d(lv=-20, eq=[H(110), ("pk", 260, -2, 1)], w=.5, pan=.75, rm=-21, pl=-23, hl=-28, **vk(2500, 4)), "gl": d(lv=-19, eq=[H(98), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], w=.5, pan=-.75, rm=-22, pl=-24, hl=-29, **vk(2500, 4)),
        "oj": d(lv=-22, eq=[H(200), ("pk", 2800, -1, 1)], w=1.1, pan=.2, rm=-24, pl=-18, hl=-20, **vk(2300, 2)), "pk": d(lv=-21, eq=[H(400), ("hs", 9000, -1)], w=1.2, pan=.28, rm=-24, pl=-15, hl=-15, au={"あした": -5}), "bell": d(lv=-19, eq=[H(250), ("hs", 8000, -2)], w=1.1, rm=-22, pl=-13, hl=-11), "og": d(lv=-28, eq=[H(170), ("pk", 340, -2, 1)], w=1.2, rm=-26, hl=-24, **vk(1800, 3)), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)} | ({} if vocal else {"mel": d(lv=-18)})
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -9, -.85, .2), ("dbl2", -9, .85, .2)], hold=2.0, bright=0, air=-16.5, back=[("voc2", 8, .75)], target={"*": 2.0, "船長": 4.0, "港": 2.4, "間に合え": 1.9, "二度目の朝": 2.6, "電信室": 2.0, "待つ": 3.0, "返事": 2.8, "あした": 1.9, "全員で打つ": 1.6, "朝": 2.6}, plate={"*": -19, "船長": -13, "二度目の朝": -16, "待つ": -14, "返事": -15, "朝": -14}, hall={"*": -26, "船長": -14, "二度目の朝": -20, "待つ": -17, "返事": -18, "朝": -17})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
