#!/usr/bin/env python3
# U18-04「雨天決行」（仮）— 重音テト（キュート）。172・ト長調（転調なし）
# 2026-12-30 12:58 人間「次も同じような曲を作りますが、ドラムにゴスペルチョップスタイルを混ぜましょう。」／15:32「同じような感じでさらに君の知らない物語(supercell)みたいな曲を作りましょうか。」
#   16:08「君の知らない物語を真似るやつは曲の展開を真似てください」／16:12「ゴスペルは全部同じにするとうるさいので曲の展開が変わる場面やアクセントで入れてください。」
#   ならうのは「進み方」だけ（どこで楽器が増え、どこで静かになり、どこがいちばん高いか）: ピアノと歌だけの始まり → 全員の前奏 → Aメロ（またピアノだけ → とちゅうから全員）→ Bメロ（半分の速さ → はずむ）→ 短いサビ（一度軽くなって、もう一度）→ 短い間奏 → 2番A → 半分の長さのB（太鼓が消える → 一気に）→ 長いサビ → 静かに始まってふくらむ別れ → ピアノのソロ → ピアノだけ → 半分の速さ → 全員 → 低音なし → 低音がもどる → 最後のサビ → 後奏。調は変えない
#   旋律・和音・歌詞・お話・型は、この曲のために書いた。使わないもの: 星・夜空・指をさす・泣く・弦楽器。元の曲の調（イ長調）・始まりの和音の並び・サビの和音の並びも使わない
# ひと言: 雨で中止になった野外ライブの夜、だれもいない会場の前で、ふたりだけのライブをする歌
# この曲だけの決まり:
#   ① 「口ドラム」ドン・タン・ドドタン＝きみのリズム。ふだんの太鼓（kt）は、これと同じ形（キック・スネア・キックキック・スネア）を、そのままたたく。前奏の旋律と、サビの1行めの歌も、このリズム
#   ② ゴスペルの太鼓（gk・gs）は、場面が変わる所と、アクセントだけ（1つは1拍〜1小節。長くても、間奏の4小節）
#   ③ 歌詞に出てきた物から鳴る: 水たまりのステージ＝太鼓と低音だけ → 透明な傘＝アコギのかき鳴らし → 雨つぶの拍手＝雨の音が、拍手の音に変わる → 灯り＝光るシンセ → 世界のまん中＝だれもいない（楽器が消える）→ いちばん大きな歌＝全員
#   ④ サビの返事の小節では、きみの口ドラムが答える。最後のサビ（1年後の、本物のライブ）は、いちばん大きいのに、その返事だけが ない
#   ⑤ 場面が変わる所は、ゴスペルの太鼓か、ハイハットの「開いて閉じる」のどちらか（続けて同じにしない）
# 使い方: python3 u18_04_uten.py sing [voc…] | fx | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash。ONLY=場面,場面 で、その場面だけ
from pk_lib import *
import u18_04_sounds as V
TITLE = "雨天決行（仮）"; BPM = 172; SEED = 1804; PART = int(os.environ.get("PART", 0))
SC = [("歌いだし", 10), ("前奏", 12), ("はり紙", 6), ("フェンス", 10), ("水たまり", 8), ("サビ1", 8), ("まん中1", 8), ("間奏1", 4)]
if PART: SC = SC[:PART]
ONLY = os.environ.get("ONLY", ""); SC = [x for x in SC if x[0] in ONLY.split(",")] if ONLY else SC
KIND = {"歌いだし": "bridge", "前奏": "solo", "はり紙": "bridge", "フェンス": "verse", "水たまり": "pre", "サビ1": "chorus", "まん中1": "chorus", "間奏1": "solo"}
k = Kit(BPM, SC, KIND, "/tmp/song184" + (f"p{PART}" if PART else "") + (f"o{len(ONLY)}" if ONLY else ""), seed=SEED, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm; ON = lambda n: n in AT
PEDAL = []
for n, p in dict(gk="gospel", kt="naked", bs=22, sub=36, sm="strumL", cr=42, wl="wallL", wr="wallR", ol=136, ac=55, oj=91, cho=86, pad=84, gl=101, mel=88).items(): s.use(n, p, **(dict(opt=dict(echo=0)) if n == "oj" else {}))
s.use("gs", "gospel"); s.use("pn", 62, ped=PEDAL); s.use("ps", 62, rc=dict(keep=1.0, bright=3.0))
CHD = {"歌いだし": "Em9|Cmaj7|Bm7|Em9|Am9|Bm7|Am7|Cm6|D7sus4|D7sus4", "前奏": "Cmaj9|D/C|Bm7|Em9|Am9|Bm7|Cmaj7|D7sus4|Gadd9|Fadd9|Cadd9/E|D7sus4",
       "はり紙": "Em9|Cmaj7|Bm7|Em9|Am9|Bm7", "フェンス": "Cmaj7|D6|Em9|G5|G5|Am7|Bm7|Cmaj7|D7sus4|D7", "水たまり": "Cmaj7|C#m7b5|G/D|D#dim7|Em7|A7|D7sus4|D7",
       "サビ1": "Cmaj7|D/C|Bm7|E7|Am9|D7sus4|Gmaj7|G7", "まん中1": "Cmaj7|D|Bm7|Em7|Eb|F|Gadd9|Em7", "間奏1": "Gadd9|Fadd9|Cadd9/E|D7sus4"}
k.chords({n: c for n, c in CHD.items() if ON(n)})
# ============ 歌 ============
R8 = lambda n: " | ".join(["r4"] * n)
SING = {
    "歌いだし": "r.5 B4え.5 B4き.5 A4か.5 G4ら.5 r.5 G4は.5 A4し.5 | ~.5 B4た.5 r.5 G4な.5 B4つ.5 A4の.5 r.5 E4ゆ.5 | G4う.5 A4が.5 B4た1.5 r1.5 | "
               "r.5 B4げ1 D5え.5 C5と.5 A4に.5 r1 | B4い.5 C5ち.5 B4ま.5 A4い.5 r.5 D5し.5 E5ろ.5 D5い.5 | r.5 A4は.5 B4り.5 B4が.5 A4み1.5 r.5 | "
               "r.5 C5ら.5 D5い.5 E5ぶ.5 D5は.5 r.5 E5あ.5 D5め.5 | D5で.5 r.5 D5き.5 Eb5え.5 D5て.5 C5い.5 A4た1 | r4 | r4",
    "前奏": R8(12),
    "はり紙": "r.5 B4ぬ.5 D5れ.5 B4た.5 r.5 D5も.5 B4じ1 | A4を.5 r.5 D5だ.5 B4ま.5 r.5 A4て.5 E4よ.5 G4ん.5 | F#4で2 r2 | "
             "B4か.5 D5え.5 E5ろ1 D5う.5 C5か.5 r.5 B4て.5 | D5い2t D5い2t E5か2t G5け2t E5た2t D5と2t | B4き1.5 r2.5",
    "フェンス": "r1 B4き.5 D5み.5 C5が.5 r.5 C5ふぇ.5 D5ん.5 | B4す.5 B4を.5 r.5 A4た.5 A4た.5 C5き.5 D5だ.5 E5す.5 | ~1.5 r2.5 | r4 | r4 | "
              "r.5 E5ほ.5 E5ら1 r.5 C5は.5 D5じ.5 E5ま.5 | F#5る.5 G5よ1 r.5 F#5て.5 r1 B4き.5 | D5み.5 D5が.5 r.5 D5わ1 F#5ら.5 D5う1 | r4 | r4",
    "水たまり": "E4み1.5 G4ず1.5 B4た1 | C#5ま.5 B4り.5 G4は1 r.5 G4ま.5 B4る.5 C#5い.5 | D5す.5 D5て1.5 B4え.5 G4じ1.5 | r2 F#4と.5 A4う.5 C5め.5 B4い.5 | "
               "B4な1 r.5 E5か.5 D5さ.5 E5を1 r.5 | r.5 E5か.5 E5き.5 F#5な1 E5ら.5 C#5し.5 D5て.5 | ~2.5 r1.5 | r4",
    "サビ1": "G4あ1 D5ま1 C5つ.5 D5ぶ.5 E5み1 | D5ん.5 D5な.5 D5が.5 r.5 A4は.5 C5く.5 D5しゅ1 | G5に1 F#5な1.5 D5る1.5 | r4 | "
             "E5あ.25 r.25 E5か.5 D5り1.5 r.25 D5ひ.5 D5と.75 | G5つ1 E5が.5 r.5 C5す.5 D5ぽ1 G5と.5 | F#5ら1 D5い1 B4と1.5 r.5 | r4",
    "まん中1": "r.5 E5だ.5 D5れ.5 C5も.5 E5い1 D5な.5 C5い.5 | r.5 D5せ.5 F#5か1 E5い.5 D5の.5 r1 | D5ま1 D5ん.5 F#5な1 E5か.5 D5で1 | ~2 r2 | "
              "r.5 G5い.5 G5ち.5 F5ば.5 Eb5ん.5 r.5 Bb4お1 | Eb5お.5 F5き.5 F5な.5 r.5 A4う.5 C5た1 F5お.5 | D5う1 G5た1.5 r.5 G5た1 | ~3 r1",
    "間奏1": R8(4)}
NOTES = k.sung({n: t for n, t in SING.items() if ON(n)}); k.lead(NOTES)
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "notes": print(len(NOTES)); sys.exit()
exec(compile(open(os.path.dirname(os.path.abspath(__file__)) + "/pk_parts.py").read(), "pk_parts.py", "exec")); gA = s.gtr("ac", 71); ACS = lambda c: "x-2-0-2-0-x" if c == "Bm7" else SHU(c)      # アコギ: 歌の「に」（ソ）と、となりの音（ファ♯）がぶつからない押さえ方
# ============ 口ドラム・フェンス・雨・拍手 ============
MT = []; FE = []; RA = []; CL_ = []      # 口ドラムの音・フェンス（拍, 強さ, 高いか）・雨と拍手（はじめの拍, おわりの拍, はじめの dB, おわりの dB）
MTR, MBU, MNL = float(os.environ.get("MTR", -5)), float(os.environ.get("MBU", 1.9)), float(os.environ.get("MNL", .25)); MSP = float(os.environ.get("MSP", .25))
def mouth(b, form="A", fe=0.0, tr=None, v=1.0):
    """A＝ドン・タン・ドドタン／B＝ドン・タン・ドドタカ・タン"""
    P = {"A": ((0, "ど", .5), (.5, "ん", .3), (1, "た", .5), (1.5, "ん", .3), (2, "ど", .5), (2.5, "ど", .5), (3, "た", .5), (3.5, "ん", .3)), "B": ((0, "ど", .5), (.5, "ん", .3), (1, "た", .5), (1.5, "ん", .3), (2, "ど", .25), (2.25, "ど", .25), (2.5, "た", .25), (2.75, "か", .25), (3, "た", .5), (3.5, "ん", .3))}[form]
    tr = int(MTR) if tr is None else tr
    for q, w, d in P:
        if MSP:      # 「タン」「ドン」: 母音を短く切って、「ん」を早めに鳴らす（言葉がはっきりする）
            if w == "ん": q, d = q - .5 + MSP, .5 - MSP + MNL
            elif d == .5 and any(x[1] == "ん" and abs(x[0] - .5 - q) < .01 for x in P): d = MSP
        else: d = MNL if w == "ん" else d
        lo = w == "ど" or (w == "ん" and any(x[1] == "ど" and abs(x[0] + (MSP or .5) - q) < .01 for x in P)); MT.append((b * 4 + q, d, (64 if lo else 76) + tr, w))
        if fe and w in "どた": FE.append((b * 4 + q, fe * (1.0 if w == "た" else .8), w == "た"))
# ============ ふだんの太鼓: 口ドラムと同じ「ドン・タン・ドドタン」 ============
DON = "O.......O.O....."; TAN = "....O.......O..."
def beat(b, v=1.0, K=DON, S=TAN, **o): dr(b, v, K=K, S=S, **o)
def crash(b, q=0, c="C1", v=108): s.hit("kt", b * 4 + q, c, v)
# 前奏と間奏の、ピアノのひとふし（16分でかけ上がって、口ドラムの「タン」に着地する）
RIFF = ("G4:.25 B4:.25 D5:.25 G5:.25 G4,D5,B5:.5 A5:.5 B4,G5:.5 D5:.5 D5,G5,A5:1", "F4:.25 A4:.25 C5:.25 F5:.25 F4,C5,A5:.5 G5:.5 A4,F5:.5 C5:.5 C5,F5,G5:1", "E4:.25 G4:.25 C5:.25 E5:.25 E4,C5,G5:.5 E5:.5 G4,D5:.5 C5:.5 G4,C5,D5:.75 E5:.25", "D4,G4,C5:1 G4,C5,D5:1 C5,G5:.5 C5,G5:.5 A4,D5,A5:.6 r:.4")
# ============ 1. 歌いだし（ピアノと歌だけ。おわりに、口ドラムがひとりで鳴る） ============
if ON("歌いだし"):
    b0 = AT["歌いだし"]; RA.append((b0 * 4 - 2, (b0 + 9) * 4 + 4, -33, -27)); [ped(b0 + i) for i in range(8)]
    PN(b0, "E2,B2:4", 50); PN(b0, "r:1 F#3:.5 B3:.5 D4:1 F#4:1", 42); PN(b0 + 1, "C3,G3:4", 48); PN(b0 + 1, "r:1 B3:.5 E4:.5 G4:1 E4:1", 42); PN(b0 + 2, "B2,F#3:4", 50); PN(b0 + 2, "r:.5 A3,D4:1.5 F#5:.5 A5:.5 B5:1", 50)
    PN(b0 + 3, "E2,B2:4", 52); PN(b0 + 3, "r:1.5 G3,D4:1 B3,F#4:1.5", 44); PN(b0 + 4, "A2,E3:4", 52); PN(b0 + 4, "r:1 G3:.5 C4:.5 E4:1 G4,B4:1", 45); PN(b0 + 5, "B2,F#3:4", 52); PN(b0 + 5, "r:.5 A3,D4:2 r:.5 D5:.5 F#5:.5", 50)
    PN(b0 + 6, "A2,E3,C4,G4:4", 56); PN(b0 + 7, "C3,G3,Eb4,A4:3.6", 52)
    b = b0 + 8; mouth(b, "A"); mouth(b + 1, "B"); gchop((b + 1) * 4 + 3, 4, "!Ss1k", -8, 4)      # ★ さいごの1拍で、本物の太鼓が追いつく
# ============ 2. 前奏（口ドラムのリズムで、全員が入る。主役はピアノ） ============
def riff(b0, n=4, v=94, wal=100):      # ひとふし（4小節）。全員が、ドン・タン・ドドタン で打つ
    for i in range(n):
        b = b0 + i; ped(b); PN(b, RIFF[i], v); FORM("pn", b, "b,b+ . b,b+ . b,b+ b+ b,b+ .", v - 14, 29); wall(b, ("D...D...D.D.D...",), wal); seq(gS, b, ("D...D...D.D.D.U.",), 84, SHU); bass(b, ("r-..R-..r.r.R-5-", "r-..R-..r.r.R-..", "r-..R-..r.r.5-i-", "r-..r-..r.r.r-..")[i], 104); sub(b, "r-------r-------", 82); beat(b, 1.02, O="o...o...o...o..." if i < 3 else "o...o...........")
if ON("前奏"):
    b0 = AT["前奏"]
    PT = ("G4,D5,G5:1 B4,D5,B5:1 A4,A5:.5 G4,G5:.5 D4,G4,D5:1", "E4,A4,E5:1.5 F#4,F#5:.5 A4,D5,A5:1 G4,G5:.5 F#4,F#5:.5", "D4,A4,D5:1 F#4,B4,F#5:1 A4,A5:.5 B4,B5:.5 F#4,B4,F#5:1", "B4,D5,B5:1.5 A4,A5:.5 G4,D5,G5:1 D5:.25 E5:.25 G5:.25 B5:.25",
          "C5,E5,C6:1 B4,E5,B5:1 A4,A5:.5 B4,B5:.5 E5,B5,E6:1", "D5,F#5,D6:1.5 B4,B5:.5 A4,D5,A5:1 F#4,F#5:.75 A5:.25", "G4,C5,G5:.5 G4,C5,G5:.5 A4,A5:.5 B4,E5,B5:1 D5,D6:.5 B4,E5,B5:1", "A4,D5,A5:.75 A4,D5,A5:.75 D5,G5,D6:1.5 r:1")
    for i in range(8):
        b = b0 + i; ped(b); PN(b, PT[i], 96)
        if i < 7:
            FORM("pn", b, ("b,b+ . 5+ 1+ . 5+ b+ 5+", "b,b+ . 5+ . 1+ 5+ . 1+")[i % 2], 78, 29)
            beat(b, (.98, 1, 1, 1.02, 1, 1, 1.03)[i], K=(DON, "O..O....O.....O.", DON, "O.....O.O.O.....", DON, "O..O....O.O...O.", "O.O...O.O.O...O.")[i], S=(TAN, "....O..=.=..O...", TAN, "....O..=....O.xO", TAN, "....O..=.=..O...", "....O.......O.x.")[i], **({"H": ("o.x.o.x.o.x.o.x.", "o.x.o.x.o.x.o...")[i % 2], "O": ("................", "..............o.")[i % 2]} if i < 4 else {"RD": "o.x.o.x.o.x.o.x.", "RB": "O...............", "P": "....o.......o..."}))
            bass(b, ("r-..R-..r.r.5-7-", "r-..R-..r.r.R-i-", "r-..R-..r.r.5-R-", "r-..5-..R.R.5-i-", "r-..R-..r.r.5-7-", "r-..R-..r.R.5-i-", "r-..R-..5-..r-i-")[i], 102); sub(b, "r-------r-------", 82); ch("cho", b, "O_______________", (58, 60, 62, 66, 72, 74, 76)[i], 58, 76, gate=1.0, avoid=(11, 0) if i in (4, 6) else avr_(b))
    wall(b0, ("D...D...D.D.D...", "D.....D...D.D...", "D...D...D.D.D...", "D.....D...D...D.", "D...D...D.D.D...", "D.....D...D.D...", "D.D...D...D.D..."), 100); seq(gS, b0, ("D...D.U.D.D.D.U.", "D..uD.U.D.U.D.U.", "D...D.U.D.D.D.U.", "D..uD.U.D.U.DuDU", "D...D.U.D.D.D.U.", "D..uD.U.D.U.D.U.", "D.D.D.U.D.U.D.U."), 84, SHU)
    octg(gO, b0 + 4, "E5:1 D5:1 C5:.5 D5:.5 E5:1", 88); octg(gO, b0 + 5, "F#5:1.5 D5:.5 B4:1 A4:.5 B4:.5", 88); octg(gO, b0 + 6, "C5:.5 C5:.5 D5:.5 E5:1 G5:.5 E5:1", 90)
    b = b0 + 7; dr(b, 1.0, K="O..O..O.........", S="O..O..O........."); FORM("pn", b, "b,b+ . . b,b+ . . b,b+ . . . . . . . . .", 88, 29); wall(b, ("D..D..D...-.....",), 106); seq(gS, b, ("D..D..D...-.....",), 90, SHU); bass(b, "r--r--r---......", 104); sub(b, "r--r--r---......", 84); gchop(b * 4 + 3, 4, "!S1k2", 0, 6)      # ★
    riff(b0 + 8); [crash(b0 + q, 0, c, v_) for q, c, v_ in ((0, "C1", 114), (4, "C2", 108), (8, "C1", 116))]; crash(b0 + 7, 1.5, "C2", 110)
    gchop((b0 + 9) * 4 + 3.25, 4, "s1k", 0, 4); gchop((b0 + 10) * 4 + 2, 4, ".Sk1!2k3k", 0, 6); b = b0 + 11; dr(b, 1.05, O="........O...O...", H="..............x.")      # ★ と、ハイハットの「開いて閉じる」
# ============ 3. はり紙（また、ピアノと歌だけ） ============
if ON("はり紙"):
    b0 = AT["はり紙"]; RA.append(((b0 - .1) * 4, (b0 + 6) * 4 + 2, -31, -35)); [ped(b0 + i) for i in range(6)]
    for i, (lo_, up) in enumerate((("E2,B2:2.5 E3:1.5", "r:1 G3,D4:1.5 F#4:.5 B4:1"), ("C3,G3:2.5 C3:1.5", "r:1.5 B3,E4:1 G4:.5 E4:1"), ("B2,F#3:4", "A3,D4:2 D5:.5 F#5:.5 A5:.5 F#5:.5"), ("E2,B2:2 E3:2", "r:1 G3,D4:1 F#4,B4:2"), ("A2,E3:2.67 E3:1.33", "r:.67 C4,G4:1.33 B4:.67 E4,B4:1.33"), ("B2,F#3:4", "A3,D4:2"))): PN(b0 + i, lo_, 54 + 2 * i); PN(b0 + i, up, 46 + 2 * i)
    ch("pad", b0 + 4, "O_______________", 54, 58, 74, gate=1.0, avoid=(11, 0)); ch("pad", b0 + 5, "O_______________", 60, 58, 74, gate=1.0, avoid=avr_(b0 + 5))
    PN(b0 + 5, "r:2 D4:.25 F#4:.25 A4:.25 B4:.25 D5:.25 F#5:.25 A5:.25 B5:.25", 70); gchop((b0 + 5) * 4 + 2, 4, "gsgs!S1k3", -14, 6)      # ★ 全員が入る前の2拍
# ============ 4. フェンス（全員。「たたきだす」のあとは、フェンスと口ドラムだけ） ============
if ON("フェンス"):
    b0 = AT["フェンス"]; crash(b0, 0, "C1", 112); crash(b0 + 5, 0, "C2", 110)
    for i in range(10):
        b = b0 + i; ped(b)
        if i in (3, 4): mouth(b, "AB"[i - 3], fe=.95); continue
        if i < 8:
            beat(b, (.92, .92, .94, 0, 0, .98, .98, 1.0)[i], K=(DON, "O..O....O.O.....", "O.......", "", "", DON, "O..O....O.....O.", "O.....O.O.O.....")[i], S=(TAN, "....O..=.=..O...", "O.......", "", "", TAN, "....O..=.=..O..=", "....O..=....O.x.")[i], **({"H": "o.x.o.x.o.x.o.x."} if i < 2 else {"C1": "O......."} if i == 2 else {"HH": "o.x.o.x.o.x.o.x."}))
            bass(b, ("r-..R-..r.r.5-..", "r-..R-..r.R.5-i-", "r-------........", "", "", "r-..R-..r.r.5-7-", "r-..R-..r.R.5-i-", "r-R-..r-..R-5-i-")[i], 98, gate=.9); i != 2 and sub(b, "r-------r-------", 78)
            FORM("pn", b, ("b,b+ . 5+ . 1+ . 5+ 1+", "b,b+ . 5+ 1+ . 5+ . 1+", "b,b+ . . . . . . .", "", "", "b,b+ . 5+ . 1+ . 5+ 1+", "b,b+ . 5+ 1+ . 5+ . 1+", "b,b+ 5+ . 5+ 1+ . 5+ 1+")[i], 72 + i, 31); i != 2 and ch("ps", b, ("....O.....O.....", "..O...O.....O...")[i % 2], 72, 59, 76, n=3, gate=.5)
    arp(b0, "5 . 3 2 . 1 2 .", 74); arp(b0 + 1, "4 3 . 2 1 . 2 .", 74); seq(gS, b0 + 2, ("D.......-.......",), 88, SHU); wall(b0 + 2, ("D.......-.......",), 102); PN(b0 + 2, "G4,B4,E5,G5:2 r:2", 92)
    seq(gS, b0 + 5, ("D...D.U.D.U.D.U.", "D..uD.U.D.U.D.U.", "D...D.U.D.D.D.D."), 86, SHU); wall(b0 + 7, ("D.......D.D.D.D.",), 96); [ch("cho", b0 + i, "O_______________", 60 + 5 * (i - 5), 58, 76, gate=1.0, avoid=avr_(b0 + i)) for i in (5, 6, 7)]
    k.quiet((b0 + 3) * 4 - .6, (b0 + 5) * 4 - .02)
    b = b0 + 8; dr(b, 1.0, K="O.....O...O.O...", S="....O.......O...", HH="o.x.o.x.o.x.o.x."); bass(b, "r-....r-..r.r-i-", 102); sub(b, "r-------r-------", 82); PN(b, "D5,G5,A5:1.5 C5,D5,G5:1 A4,C5,D5:.5 G5:.25 A5:.25 C6:.5", 92); FORM("pn", b, "b,b+ . . b,b+ . b+ b,b+ .", 82, 29); wall(b, ("D.....D...D.D...",), 102); seq(gS, b, ("D...D.U.D.D.D.U.",), 88, SHU); octg(gO, b, "r:2 A4:.5 C5:.5 D5:1", 90)
    b = b0 + 9; dr(b, 1.05, K="O.......O...O...", S="O.......O...O...", O="........O...O...", H="..........x...x."); bass(b, "r-----..r...r...", 104); sub(b, "r-----..r...r...", 84); PN(b, "C5,F#5,A5,D6:1.5 r:.5 A4,C5,F#5:.5 r:.5 A4,C5,F#5:.5 r:.5", 96); FORM("pn", b, "b,b+ . . . b,b+ . b,b+ .", 88, 29); wall(b, ("D.....-.D.-.D.-.",), 106); seq(gS, b, ("D.....-.D.-.D.-.",), 90, SHU)
# ============ 5. 水たまり（半分の速さ: 太鼓と低音だけ＝ステージ → はずむ: アコギ＝傘。さいごの小節は★） ============
if ON("水たまり"):
    b0 = AT["水たまり"]; RA.append((b0 * 4, (b0 + 8) * 4 + .4, -36, -22))
    for i in range(4): b = b0 + i; dr(b, .96, K=("O.....O.........", "O.....O...x.....", "O.....O.........", "O.....O..x......")[i], SS="........O.......", T4=("..........o...x.", "............o.x.", "..........o...x.", "..........o.o.oo")[i], T2=("", "..............x.", "", "............x...")[i] or ".", H=("x...x...x...x...", "x...x...x...x.x.")[i % 2]); bass(b, ("r-----R---....5-", "r-----R---..5-i-", "r-----R---....5-", "r-----R-r-..5-i-")[i], 100); sub(b, "r-----r---------", 84); ch("pad", b, "O_______________", 56 + 3 * i, 60, 77, gate=1.0, avoid=avr_(b))
    [s.hit("gk", b0 * 4, "SP", 78), birds(b0 + 1, 40, seed=3), birds(b0 + 3, 44, seed=5)]
    for i in (4, 5, 6):
        b = b0 + i; ped(b); dr(b, .94 + .04 * (i - 4), K=("O.....O.O.....O.", "O.....O.O.O...O.", "O.O.O.O.O.O.O.O.")[i - 4], S=("o...o...o...o...", "o...o...o...o..x", "o...o...o.o.o.o.")[i - 4], O="..o...o...o...o."); bass(b, ("r-R-r-R-r-R-5-R-", "r-R-r-R-r-R-5-i-", "r-R-r-R-r-R-r-R-")[i - 4], 100 + 2 * i); sub(b, "r-------r-------", 82); FORM("pn", b, ("b,b+ . 5+ 1+ . 5+ 1+ .", "b,b+ . 5+ 1+ . 5+ 1+ .", "b,b+ 5+ 1+ 5+ b,b+ 5+ 1+ 5+")[i - 4], 74 + 4 * (i - 4), 31); ch("cho", b, "O_______________", 58 + 7 * (i - 4), 58, 76, gate=1.0, avoid=avr_(b))
        seq(gA, b, (("D..uD.uD.uDuD.uD", "D..uD.uD.uDuD.uD", "D.uDuDuDuDuDuDuD")[i - 4],), 86 + 4 * (i - 4), ACS, sp=.014)
    PN(b0 + 6, "r:1 G4,C5:.5 A4,D5:.5 C5,G5:.5 D5,A5:.5 G5,C6:.5 A5,D6:.5", 86); wall(b0 + 6, ("D.......D...D.D.",), 98)
    b = b0 + 7; ped(b); s.dr("kt", b, K="O...............", S="O..............."); crash(b, 0, "C2", 110); gchop(b * 4 + .5, 4, "s1k!S2kk", 0, 4); gchop(b * 4 + 2.25, 4, "!S1k2!S34", 4, 10, 0, "gs"); bass(b, "r-----..........", 106); PN(b, "C5,F#5,A5,D6:1.5 r:2.5", 96); FORM("pn", b, "b,b+ . . . . . . .", 90, 29); wall(b, ("D.....-.........",), 108); seq(gS, b, ("D.....-.........",), 90, SHU); seq(gA, b, ("D...............",), 96, ACS, sp=.016)
# ============ 6. サビ1（雨の音が、拍手に変わる。5小節めから、灯り） ============
def full(b, i, v=1.0, kick=None, sn=None, bl_=None, w=None, st=None, hat=None, pf=None):      # サビの1小節
    ped(b); beat(b, v, K=kick or DON, S=sn or TAN, **(hat or {"RD": "o.x.o.x.o.x.o.x.", "RB": "o...o...o...o...", "P": "....o.......o..."})); bass(b, bl_, 104); sub(b, "r-------r-------", 84); FORM("pn", b, pf or ("b,b+ . 5+ 1+ . 5+ 1+ 5+", "b,b+ . 5+ . 1+ 5+ . 1+")[i % 2], 80, 29); ch("cho", b, "O_______________", 72, 58, 76, gate=1.0, avoid=avr_(b))
if ON("サビ1"):
    b0 = AT["サビ1"]; B = lambda n: (b0 + n) * 4; RA.append((B(0) - .2, B(2), -26, -36)); CL_.append((B(0) - 1.0, B(8), -20, -29))
    KK = (DON, "O..O....O.....O.", DON, "O.....O.O.O.....", DON, "O..O....O.O.....", DON, "O...O...O.O....."); SN_ = (TAN, "....O..=.=..O...", TAN, "....O..=....O...", TAN, "....O..=.=..O...", TAN, "....O.......O...")
    BL = ("r-..R-..r.r.5-7-", "r-..R-..r.R.5-i-", "r-..R-..r.r.5-R-", "r-..R-..r.r.5-i-", "r-..R-..r.r.5-7-", "r-..R-..r.R.5-i-", "r-..R-..r.r.5-R-", "r-..R-..R-7-5-i-")
    for i in range(8): full(b0 + i, i, 1.02, KK[i], SN_[i], BL[i], hat=None if i not in (3, 7) else {"HH": "o.o.o.o.o.o.o.o."}); ch("ps", b0 + i, ("..O...O.....O...", "..O...O...O.....", "O.....O.....O...", "..O...O.O...O...")[i % 4], 76, 60, 77, n=3, gate=.55)
    crash(b0, 0, "C1", 118); crash(b0 + 2, 0, "C1", 114); crash(b0 + 4, 0, "C2", 110); wall(b0, ("D...D...D.D.D...", "D.....D...D.D...", "D...D...D.D.D...", "D...D...D.D.D...", "D...D...D.D.D...", "D.....D...D.D...", "D...D...D.D.D...", "D...D...D.D.D.D."), 104)
    seq(gA, b0, ("D...D.uDuD.uD.uD", "D..uD.uD.uD.D.uD", "D...D.uDuD.uD.uD", "D...D...D.D.D.uD") * 2, 84, ACS, sp=.014)
    [mouth(b0 + i, "AB"[i == 7]) for i in (3, 7)]; octg(gO, b0 + 3, "r:1.5 G#4:.5 B4:.5 D5:.5 E5:1", 92); octg(gO, b0 + 7, "r:.5 B4:.5 D5:.5 F5:1 E5:.5 D5:1", 92); PN(b0 + 3, "G#4,D5,G#5:1 B4,E5,B5:1 D5,D6:.5 E5,E6:.5 B4,G#5,B5:1", 92); PN(b0 + 7, "B4,F5,B5:1 D5,G5,D6:1 F5,F6:.5 E5,E6:.5 D5,G5,D6:1", 94)
    for i in range(4, 8): octv("oj", b0 + i, ("1 1+ . 1++ 5+ . 3+ 1++ . 5+ 1++ . 3++ . 5+ .", ". 1+ 1++ . 3+ . 5+ 1++ . 1+ 3++ . 5+ 1++ . 5+")[i % 2], 62); birds(b0 + i, 52, seed=21)
    k.quiet(B(1) + 1.92, B(2) - .55); CL_.append((B(1) + 1.6, B(2) + 1.0, -13, -20)); [s.hit("kt", B(2) - .5, c, v_) for c, v_ in (("K", 112), ("S", 116))]      # 「拍手に」の間だけ、全員が止まる（歌と、本物の拍手だけ）
# ============ 7. まん中（だれもいない: 楽器が消えて、半分の速さ → いちばん大きな歌: 全員） ============
if ON("まん中1"):
    b0 = AT["まん中1"]; B = lambda n: (b0 + n) * 4; RA.append((B(0), B(4), -34, -36)); CL_.append((B(4), B(8), -30, -18))
    for i in range(4): b = b0 + i; ped(b); dr(b, .9, K=("O.......", "O.....x.", "O.......", "O.....x.")[i], S="....O...", H=("x.x.x.x.", "x.x.x.xx")[i % 2]); bass(b, ("r-----------..5-", "r-----------..i-", "r-----------..5-", "r-------R-..5-i-")[i], 92); sub(b, "r---------------", 78); FORM("pn", b, ("b,b+ . 5+ . 1+ . 5+ .", "b,b+ . . 5+ . 1+ . .", "b,b+ . 5+ . 1+ . 5+ .", "b,b+ . 5+ 1+ . . . .")[i], 68, 31); ch("pad", b, "O_______________", 66, 60, 78, gate=1.0, avoid=(11,) if i == 0 else avr_(b)); arp(b, ("5 . 3 . 2 . 1 .", ". 4 . 3 . 2 . 1", "5 . 3 . 2 . 1 .", "4 . 3 2 . . . .")[i], 70)
    PN(b0 + 3, "r:2.5 B4:.5 E5:.5 G5:.5", 82); s.hit("gk", b0 * 4, "SP", 92); gchop(B(3) + 3, 4, "!S1k3", 2, 8)      # ★ 1拍
    for i in range(4, 8):
        b = b0 + i; full(b, i, 1.04, ("O...O...O...O...", "O...O...O.O.O.O.", DON, "O.......")[i - 4], ("O...O...O...O...", "O...O.O.OxOxOxOx", TAN, "O.......")[i - 4], ("r-R-r-R-r-R-r-R-", "r-R-r-R-r-R-r-R-", "r-..R-..r.r.5-R-", "r-------........")[i - 4], hat={"O": "o...o...o...o..."} if i < 7 else {"C1": "O......."}, pf=("b,b+ 5+ 1+ 5+ b,b+ 5+ 1+ 5+",) * 3 + ("b,b+ . . . . . . .",) if False else ("b,b+ 5+ 1+ 5+ b,b+ 5+ 1+ 5+" if i < 7 else "b,b+ . . . . . . ."))
        octv("oj", b, "1 1+ . 1++ 5+ . 3+ 1++ . 5+ 1++ . 3++ . 5+ .", 64) if i < 7 else None; birds(b, 56, seed=21); ch("pad", b, "O_______________", 72, 60, 78, gate=1.0, avoid=avr_(b))
    wall(b0 + 4, ("D.....D.....D.D.", "D.....D.....D.D.", "D...D...D.D.D...", "D.........-....."), 110); seq(gS, b0 + 4, ("D.....D.....D.D.", "D.....D.....D.D.", "D...D.U.D.D.D.U.", "D.........-....."), 92, SHU); seq(gA, b0 + 4, ("D..uD.uD.uD.D.uD", "D..uD.uDuDuDuDuD", "D...D.uDuD.uD.uD", "D..............."), 88, ACS, sp=.014)
    PN(b0 + 4, "G4,Bb4,Eb5,G5:1.5 Bb4,Eb5,G5,Bb5:1.5 Eb5,G5,Eb6:1", 98); PN(b0 + 5, "A4,C5,F5,A5:1.5 C5,F5,A5,C6:1.5 F5,A5,F6:1", 98); PN(b0 + 6, "B4,D5,G5,B5:1 D5,G5,D6:.5 A5:.5 G5:.5 D5:.5 B4:.5 A4:.5", 96); PN(b0 + 7, "G4,B4,E5,G5:1.5 r:2.5", 98); octg(gO, b0 + 4, "G4:1.5 Bb4:1.5 Eb5:1", 96); octg(gO, b0 + 5, "A4:1.5 C5:1.5 F5:1", 96); octg(gO, b0 + 6, "G5:1 D5:1 B4:.5 D5:.5 G5:1", 96)
    crash(b0 + 4, 0, "C1", 116); crash(b0 + 5, 0, "C2", 110); crash(b0 + 6, 0, "C1", 118); gchop(B(7) + 2, 4, "Kk!S1k2!S3", 4, 8, 0, "gs")      # ★
# ============ 8. 間奏1（前奏のひとふし。4小節だけ） ============
if ON("間奏1"):
    b0 = AT["間奏1"]; riff(b0, 4, 96, 104); crash(b0, 0, "C1", 116); [ch("cho", b0 + i, "O_______________", 70, 58, 76, gate=1.0, avoid=avr_(b0 + i)) for i in range(3)]; octg(gO, b0, "r:3 A4:1", 90); octg(gO, b0 + 1, "r:3 G4:1", 90); octg(gO, b0 + 2, "r:2 D5:.5 C5:.5 D5:1", 92); dr(b0 + 3, 1.05, O="........O...O...", H="..............x.")
MT.sort(); FE.sort()
fx_names = ("rain", "clp", "fen")
def custom(only=()):
    N = int(s.dur * SR); W = lambda n: not only or n in only; sv = lambda n, o: sf.write(s.path(n), o.astype(np.float32), SR, subtype="PCM_24")
    def bed(L, f, fi, fo):      # (はじめの拍, おわりの拍, はじめの dB, おわりの dB) → 音の帯
        o = np.zeros((N, 2), np.float32)
        for j, (a, z_, g0, g1) in enumerate(L):
            i0, i1 = max(0, int(s.sec(a) * SR)), min(N, int(s.sec(z_) * SR)); x = f((i1 - i0) / SR + .05, j)[:i1 - i0]; n_ = len(x); g = 10 ** (np.linspace(g0, g1, n_) / 20); a_, b_ = min(n_, int(fi * SR)), min(n_, int(fo * SR)); g[:a_] *= np.sin(np.linspace(0, np.pi / 2, a_)) ** 2; g[-b_:] *= np.cos(np.linspace(0, np.pi / 2, b_)) ** 2; x = x / (np.sqrt((x ** 2).mean()) + 1e-9); o[i0:i0 + n_] += x * g[:, None].astype(np.float32)
        return o
    if W("rain") and RA: sv("rain", bed(RA, lambda L, j: V.rain(L, seed=11 + j), .5, .5) * 2.2)
    if W("clp") and CL_: sv("clp", bed(CL_, lambda L, j: V.applause(L, 170, seed=5 + j, grow=.5), .3, 1.2) * 2.2)
    if W("fen") and FE:
        o = np.zeros((N, 2), np.float32)
        for j, (q, v, hi) in enumerate(FE): x = V.fence(j, v, hi); i = int(s.sec(q) * SR); m = min(len(x), N - i); o[i:i + m] += x[:m]
        sv("fen", o * .8)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if KIND[n] == "chorus": return ("!" if L >= .95 or x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 7 else "") + ("~" if L >= 1.9 else "")
    return ("?" if L <= .5 and not x["head"] and q % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .9 else "") + ("~" if L >= 1.9 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not ("maj" in k.at(b) and x == (split_(k.at(b))[0] + 11) % 12)] or pcs(k.at(b))
CHO = [n for n in ("サビ1", "まん中1") if ON(n)]; CN = [e for e in NOTES if k.where(e[0])[0] in CHO and not (k.where(e[0])[0] == "まん中1" and k.where(e[0])[1] < 15.9)]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VO = "cute"
VX.N["voc2"] = sorted(VX.under(NOTES, PCS, (AT["まん中1"] + 4) * 4 - .6, (AT["まん中1"] + 8) * 4 - .6)) if ON("まん中1") else []
HC = float(os.environ.get("HC", 1.8)); CL = dict(sCons=1.5, zCons=1.0, consMain=1, burst=float(os.environ.get("BU", 1.1)), rCons=.9)
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({n: v for n, v in {"歌いだし": (-.5, -.36), "はり紙": (-.42, -.2), "フェンス": (-.08, .14), "水たまり": (-.18, .24), "サビ1": (.2, .34), "まん中1": (.0, .44)}.items() if ON(n)})
    if W("voc"): VX.sing("voc", NOTES, VO, tune, {"verse": 9, "pre": 11, "chorus": 15, "bridge": 9}, DY, more=dict(human=.18, hCons=HC) | CL)
    if W("dbl1") and CN: VX.sing("dbl1", CN, VO, tune, {"chorus": 10}, [], human=.4, more=SV_(.2, .985) | CL)
    if W("dbl2") and CN: VX.sing("dbl2", CN, VO, tune, {"chorus": 10}, [], human=.4, more=SV_(.2, 1.02) | CL)
    if W("voc2") and VX.N["voc2"]: VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 9}, [], human=.3, more=SV_(.45, .97) | CL)
    if W("mth") and MT: VX.sing("mth", MT, VO, lambda x: "!" if x["head"] or x["len"] >= .5 else "", {}, [], human=.12, ends=False, more=dict(hCons=1.8) | CL | dict(burst=MBU))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"歌いだし": -19, "前奏": -11.6, "はり紙": -17.5, "フェンス": -13.4, "水たまり": -13.6, "サビ1": -10.8, "まん中1": -11.4, "間奏1": -11.2}
KTGT = [-4, 0, -2, -3, -3.4, -4.4, -6.2, -8.6, -13]; TOP = 0.0; MONO = 130; KICKS = ("gk", "gs", "kt"); BASSES = ("bs", "sub"); LEADS = {"前奏": ["pn"], "間奏1": ["pn"], "*": []}; SKIP = ("mel",); FADE = 1.6; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テト。雨で中止になった野外ライブの夜に、ふたりだけでライブをする歌）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {"kt": d(lv=-17, tr=(2, 0), peak=14, rm=-22, pl=-26, hl=-32), "gk": d(lv=-15.5, eq=[("hs", 7000, 1)], tr=(1, 0), peak=14, rm=-24, pl=-27), "gs": d(lv=-14.5, eq=[("hs", 7000, 1)], tr=(1, 0), peak=14, rm=-22, pl=-25), "bs": d(lv=-19.5, eq=[H(45), ("pk", 800, -1.5, .8), ("pk", 2600, -2, .9), ("lpf", 6500)], comp=(-3, 3, 8, 90), w=.6, lo=150, duck=1.5), "sub": d(lv=-24, eq=[H(25), ("lpf", 700)], duck=2),
        "pn": d(lv=-18.5, eq=[H(60), ("pk", 300, -1.5, 1), ("pk", 3000, 1, .9), ("hs", 8000, 1)], w=.9, pan=-.12, rm=-20, pl=-20, hl=-23, au={"前奏": 1.5, "間奏1": 1.5, "サビ1": -1.0, "まん中1": -1.0}, **vk(2300, 3)), "ps": d(lv=-23.5, eq=[H(180), ("pk", 420, -1.5, 1), ("pk", 3200, -1, 1)], w=.6, pan=.38, rm=-20, pl=-22, **vk(2600, 4)),
        "wl": d(lv=-21, eq=[H(90), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=-.88, rm=-24, pl=-26, **vk(2500, 4)), "wr": d(lv=-21, eq=[H(110), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=.88, rm=-24, pl=-26, **vk(2500, 4)),
        "ac": d(lv=-22, eq=[H(150), ("pk", 300, -2, 1), ("hs", 9000, -1)], w=1.1, pan=0, rm=-20, pl=-22, au={"水たまり": 2.5}, **vk(2600, 4)), "sm": d(lv=-23.5, eq=[H(160), ("pk", 420, -1.5, 1)], pan=-.5, rm=-22, pl=-24, **vk(2500, 3)), "cr": d(lv=-23, eq=[H(140), ("pk", 420, -1.5, 1)], pan=.45, rm=-20, pl=-21, hl=-26, **vk(2400, 2)), "cho": d(lv=-25, eq=[H(220), ("pk", 400, -2, 1)], w=1.2, pl=-18, hl=-20, **vk(2000, 3)),
        "oj": d(lv=-25, eq=[H(300), ("pk", 3400, -1.5, 1), ("hs", 9000, -2)], w=1.1, pan=-.15, duck=.8, pl=-15, hl=-18, **vk(2500, 4)), "gl": d(lv=-27, eq=[H(500), ("hs", 9000, -2)], w=1.3, duck=.6, pl=-13, hl=-12, **vk(3000, 3)), "ol": d(lv=-22, eq=[H(160), ("pk", 420, -1.5, 1), ("hs", 7000, -1)], comp=(-3, 3, 6, 80), pan=.22, rm=-22, pl=-18, hl=-21), "pad": d(lv=-24.5, eq=[H(200), ("pk", 350, -2, 1)], w=1.2, pl=-18, hl=-18, duck=1, **vk(2300, 3)),
        "mth": d(lv=-16.2, eq=[H(130), ("pk", 220, 2, 1), ("pk", 3400, 2, 1), ("hs", 9000, 1)], comp=(-3, 4, 3, 60), tr=(2, 0), w=.8, rm=-18, pl=-24, hl=-26, au={"歌いだし": -3, "サビ1": 1}), "rain": d(lv=-35, w=1.2), "clp": d(lv=-28, w=1.2, pl=-22, hl=-20), "fen": d(lv=-22, w=1.0, rm=-18, pl=-22), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    BR = {n: [("pk", 3200, 2.2, .9), ("hs", 7500, 2.5)] for n in ("前奏", "間奏1")}      # 歌のない所は、歌のぶんの明るさを、ピアノ・ギター・太鼓で足す
    for q_ in ("pn", "wl", "wr", "sm", "kt", "ol", "cho"): C[q_]["eqs"] = BR
    if not vocal: C["mel"] = d(lv=-18)
    return C
LIFT = []
VOX = dict(vx=VX, main="voc", space=5.5, lift=LIFT, duo=[("dbl1", -10, -.85, .2), ("dbl2", -10, .85, .2)], hold=2.0, bright=0, air=-15.5, back=[("voc2", 7.5, .75)], target={"*": 3.4, "歌いだし": 6, "はり紙": 6, "フェンス": 3.9, "水たまり": 4.2, "サビ1": 3.4}, plate={"*": -17, "歌いだし": -18, "はり紙": -20, "フェンス": -24, "水たまり": -20}, hall={"*": -23, "歌いだし": -21, "はり紙": -24, "フェンス": -30, "水たまり": -25})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "fx": custom(sys.argv[2:]); sys.exit()
songrun.main(globals())
