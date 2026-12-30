#!/usr/bin/env python3
# U18-05「ブルーモーメント」（仮）— 重音テト（クリア）。166・変ロ長調（転調なし）・約6分・246小節・19場面
# 2026-12-30 15:32 人間「同じような感じでさらに君の知らない物語(supercell)みたいな曲を作りましょうか。」／16:08「君の知らない物語を真似るやつは曲の展開を真似てください」
#   20:28「いや、これ（雨天決行）とは別で言ったんだよ。しかも真似れてないし…」／20:31「あと、曲の展開多くて、時間も6分ぐらいある曲だからね」／20:37「曲名もうちょいどうにかして」→ 候補から「2」（ブルーモーメント）
#   前の曲（雨天決行）が似なかった理由（調べ直して分かった）: ①元の曲は、ピアノ・ギター2本・ベース・ドラム・歌だけ。口ドラム・拍手・シンセ・サブを入れすぎた ②元の歌は、低い音から大きく上がって、のばす、ゆったりした旋律（Aメロは1小節に4〜5文字、サビは3〜4文字）。前の曲は8分と休みで細かく切れていた ③元の和音は、合唱曲のような素直な三和音で、低い音が階段のように動き、1小節に2つ変わる。前の曲は9thの和音で、1小節に1つだった
#   ならうもの: 編成・場面の順番と長さ・和音の種類（三和音と、低い音の動く分数の和音）・歌の動き方の種類。写さないもの: 旋律・和音の並び（始まりの I/III→IV→V→VI、サビの I→V→IV→VI→V/VII→I→IVm→V）・歌詞・お話（星・指をさす・「見に行こう」）・調（イ長調）
# ひと言: 花火の帰りに迷いこんだ、さわると青く光る海で、言えなかった「すき」を水に書いた夏の歌
# この曲だけの決まり:
#   ① 「光る」（ひ・か・る）は、いつも 3つずつ、4度で上がる（ファ・シ♭・ミ♭）。そのあと、ピアノが高い所で、同じ形を鳴らす（さわると光る）
#   ② 二文字の合図＝2つの音（ファ→ド。5度上がって、止まる）。前奏・サビのあと・ソロに出てくる。曲のいちばん最後だけ、ファ→シ♭になって、落ちつく
#   ③ 音はバンドだけ（ピアノが主役）。効果音・シンセは入れない。ゴスペルの太鼓も入れない
#   ④ 静かな所は、音を小さくするのではなく、楽器を減らす
# 使い方: python3 u18_05_blue.py sing [voc…] | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash。PART=はじめの場面の数、ONLY=場面,場面 で、その場面だけ
from pk_lib import *
TITLE = "ブルーモーメント（仮）"; BPM = 166; SEED = 1805; PART = int(os.environ.get("PART", 0))
SC = [("歌いだし", 10), ("前奏", 16), ("砂浜", 8), ("呼ぶ声", 8), ("ともる", 8), ("サビ1", 18)]
if PART: SC = SC[:PART]
ONLY = os.environ.get("ONLY", ""); SC = [x for x in SC if x[0] in ONLY.split(",")] if ONLY else SC
KIND = {"歌いだし": "bridge", "前奏": "solo", "砂浜": "verse", "呼ぶ声": "verse", "ともる": "pre", "サビ1": "chorus"}
k = Kit(BPM, SC, KIND, "/tmp/song185" + (f"p{PART}" if PART else "") + (f"o{len(ONLY)}" if ONLY else ""), seed=SEED, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm; ON = lambda n: n in AT
PEDAL = []
for n, p in dict(kt="nakedsteel", bs=23, sm="strumL", cr=42, wl="wallL", wr="wallR", ol="leadR", mel=88).items(): s.use(n, p)
s.use("pn", 62, ped=PEDAL)
CHD = {"歌いだし": "Gm F/A|Bb Eb|Dm Gm|Cm F|Cm F/A|Bb|Gm Dm/F|Eb F/Eb|C/E|Fsus4 F",
       "前奏": "Eb F|D/F# Gm|Cm Dm|Eb F|Eb F/Eb|Dm G/B|Cm F|Bb|Eb F|D/F# Gm|Cm Dm|Eb F|Eb F/Eb|Dm G/B|C/E Ebm|Bb/F F",
       "砂浜": "Bb F/A|Gm Dm/F|Eb Bb/D|Cm F|D/F# Gm|Eb F|Bb/D Eb|Fsus4 F", "呼ぶ声": "Gm F/A|Bb Eb|Bb/D Cm|F D/F#|Gm Dm/F|Eb Bb/D|C/E|F",
       "ともる": "Eb|F/Eb|Dm Gm|Gm Bb/F|Cm Dm|Eb|C/E|Fsus4 F",
       "サビ1": "Eb F|Bb/D Gm|Cm F|Eb|Gm Bb/F|Eb Bb/D|Cm C/E|Fsus4 F|Eb F/Eb|Dm G/B|Cm F|Bb D/F#|Gm Bb/F|C/E Ebm|Bb/F F|Bb|Eb F/Eb|Fsus4 F"}
k.chords({n: c for n, c in CHD.items() if ON(n)})
# ============ 歌 ============
R8 = lambda n: " | ".join(["r4"] * n)
SING = {
    "歌いだし": "D4は.5 D4な.5 C4び.5 Bb3の.5 F4か1 F4え.5 Eb4り.5 | D4み.5 Eb4ち.5 F4お1 Bb3ま.5 G4ち.5 G4が1 | F4え1 D4て2 r1 | "
               "G4つ1 F4い.5 Eb4た.5 C4さ.5 Eb4き.5 F4わ1 | C4し.5 G4ら.5 G4な1 F4い1 A4う1 | F4み3 r1 | "
               "D4な.5 F4み1 Eb4の.5 D4お.5 F4と1 Eb4だ.5 | C4け1 r1 C4き.5 F4こ.5 F4え1 | G4て.5 A4い.5 Bb4た3 | ~2 r2",
    "前奏": R8(16),
    "砂浜": "Bb3さ.5 F4ん.5 F4だ1 F4る.5 Eb4お.5 C4りょ.5 F4お.5 | G4て1 F4に.5 D4ぶ.5 A4ら1 G4さ.5 F4げ.5 | G4て1.5 r1 Bb3き.5 D4み.5 F4が.5 | "
            "Eb4さ.5 G4き1 G4に.5 C4す.5 F4な1 F4お.5 | A4け.5 r.5 D4た2 r1 | Bb3ま.5 r.5 G4く.5 G4ら.5 A4だ1 F4ね.5 r.5 | "
            "F4て.5 D4わ.5 Bb4ら1 A4う.5 Bb4こ.5 G4え1 | F4が3 r1",
    "呼ぶ声": "D4み.5 G4ぎ.5 G4か1 A4ら.5 F4ひ.5 A4だ.5 A4り.5 | Bb4え1 r.5 G4か.5 C5け.5 Bb4て.5 G4い1 | F4く2 r.5 C4こ.5 Eb4わ.5 G4が.5 | "
              "F4る1 C4わ.5 F4た.5 F#4し1 A4お.5 D4よ.5 | G4び.5 A4な.5 Bb4が1 A4ら2 | Bb3つ.5 G4め.5 G4た1 F4い.5 D4み.5 F4ず.5 F4に.5 | "
              "C4と.5 G4び.5 Bb4こ1 Bb4ん.5 G4だ.5 A4と1 | C5き2.5 r1.5",
    "ともる": "Eb4あ1 G4お1 F4い.5 F4ひ.5 C5か1 | C5り1 A4が2 r1 | D4ひ.5 F4と1 F4つ.5 D4さ1 Bb4い1 | D5た3 r1 | "
              "C4あ.5 D4る.5 Eb4い.5 F4た.5 D4ぶ.5 Eb4ん.5 F4だ.5 G4け.5 | Bb4う1.5 G4み.5 G4が1 r.5 C5め.5 | Bb4お1 C5さ1 D5ま2 | C5す1.5 r.5 F4さ.5 D5わ1 r.5",
    "サビ1": "D5た2 A4と.5 C5こ.5 D5ろ1 | C5だ.5 Bb4け2.5 r1 | Bb4う1 G4み.5 G4が.5 F4ひ2t Bb4か2t Eb5る2t | ~2.5 r1 F4ふ.5 | "
             "D5た1 Eb5り.5 D5の1.5 Bb4あ.5 C5し.5 | D5あ.5 Bb4と.5 F4が2 r1 | G4あ1 Eb5お.5 D5く.5 C5つ.5 D5づ1.5 | C5く3 r1 | "
             "Eb5ど1 D5ん.5 C5な.5 r.5 A4は.5 C5な.5 C5び.5 | C5よ.5 D5り2 r.5 D5ま1 | Eb5ぶ1 D5し.5 C5い1 A4も.5 C5の1 | D5お2 r1 D4わ1 | "
             "Bb4た1 Bb4し.5 C5わ1 Bb4と.5 D5な.5 D5り.5 | C5で2 Bb4み1 Gb4て1 | F4い1 Bb4た1 A4ん1.5 Bb4だ.5 | ~2.5 r1.5 | r4 | r4"}
NOTES = k.sung({n: t for n, t in SING.items() if ON(n)}); k.lead(NOTES)
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "notes": print(len(NOTES)); sys.exit()
exec(compile(open(os.path.dirname(os.path.abspath(__file__)) + "/pk_parts.py").read(), "pk_parts.py", "exec"))
def crash(b, q=0, c="C1", v=108): s.hit("kt", b * 4 + q, c, v)
def lead1(b, spec, v=90, beat=0.0, tr=0):      # 歌うギター（1音ずつ）
    for q, d, n in spec_(spec): m = n2m(n) + tr; st = 1 if m >= 74 else 2 if m >= 67 else 3 if m >= 62 else 4; gO.note(b * 4 + beat + q, d * .98, st, m - TUNE[st], v)
def tones(b, q, lo, hi): c = k.at(b * 4 + q + 1e-6); P = set(pcs(c)); return [p for p in range(lo, hi + 1) if p % 12 in P]
def wave(b, form, v=74, lo=62, hi=91, n=16, st="pn"):      # 光る波: 和音の音を、下から順の番号で（. は休み）
    T = form.split(); assert len(T) == n
    for i, w in enumerate(T):
        if w == ".": continue
        L = tones(b, i * 4 / n, lo, hi); s.add(st, b * 4 + i * 4 / n, 4 / n * 1.6, L[min(int(w), len(L) - 1)], v + (8 if i % 4 == 0 else 0) + RG.normal(0, 3))
def glow(beat, v=70, P=("F5", "Bb5", "Eb6"), d=1.6): [s.add("pn", beat + i * 2 / 3, d, n2m(p), v + 5 * i) for i, p in enumerate(P)]      # 「光る」のこだま
def LR(b, lo_, up, v=52): PN(b, lo_, v); PN(b, up, v - 7)
CB = lambda c: k.shape(re.sub(r"sus2|add9", "", c))
# ============ 1. 歌いだし（ピアノと歌だけ。暗い海: 低い音は少なく、右手は高い所で、ぽつぽつ光る） ============
if ON("歌いだし"):
    b0 = AT["歌いだし"]; [ped(b0 + i) for i in range(10)]
    LR(b0, "G2,D3:2 A2,F3:2", "r:.5 Bb3:.5 D4:.5 G4:.5 r:.5 C4:.5 F4:1", 50); LR(b0 + 1, "Bb2,F3:2 Eb3,Bb3:2", "r:.5 D4:.5 F4:1 r:.5 G4:.5 Bb4:1", 50)
    LR(b0 + 2, "D3,A3:2 G2,D3:2", "r:.5 D4:.5 F4:1 Bb4:.5 D5:.5 G5:1", 50); LR(b0 + 3, "C3,G3:2 F2,C3:2", "r:.5 Eb4:.5 G4:1 r:.5 A3:.5 C4:.5 F4:.5", 52)
    LR(b0 + 4, "C3,G3:2 A2,F3:2", "r:.5 Eb4:.5 G4:1 r:.5 F4:.5 C5:1", 52); LR(b0 + 5, "Bb2,F3:4", "D4,F4:1 Bb4:.5 D5:.5 F5:.5 Bb5:.5 C6:1", 52)
    LR(b0 + 6, "G2,D3:2 F2,D3:2", "r:.5 Bb3:.5 D4:.5 G4:.5 r:.5 A3:.5 D4:.5 F4:.5", 52); LR(b0 + 7, "Eb2,Bb2:2 Eb2,C3:2", "G3,Bb3:.5 Eb4:.5 G4:.5 Bb4:.5 A3,C4:.5 F4:.5 A4:.5 C5:.5", 55)
    LR(b0 + 8, "E2,C3:4", "G3,Bb3:.5 C4:.5 E4:.5 G4:.5 Bb4:.5 C5:.5 E5:.5 G5:.5", 62); PN(b0 + 9, "F2,C3:2 F2,F3:2", 72); PN(b0 + 9, "Bb3,C4,F4:.5 Bb4:.5 C5:.5 F5:.5 A4:.25 C5:.25 F5:.25 A5:.25 C6:.5 F6:.5", 74)
    s.rollh("kt", (b0 + 9) * 4 + 2, 8, 2.0, "Snare", 46, 112); s.hit("kt", (b0 + 9) * 4 + 3.5, "T4", 108)
# ============ 2. 前奏（全員。主役はピアノ: 波のように上がる旋律。2回めは、ピアノが16分の波、ギターが旋律。おわりは急に止まって、ピアノだけ） ============
TT = ("G4,Eb5:.25 F5:.25 Bb4,G5:.5 Eb5,G5,Bb5:1 C5,A5:.5 Bb4,G5:.5 A4,C5,F5:1", "D5:.25 Eb5:.25 A4,F#5:.5 D5,F#5,A5:1 D5,Bb5:.5 A5:.5 Bb4,G5:.5 G5,D6:.5",
      "Eb5,G5,C6:1.5 G5,Bb5:.5 D5,F5,A5:1 A4,D5,F5:1", "Bb4,Eb5,G5:.5 A5:.5 Eb5,G5,Bb5:.5 C6:.5 A5:.5 F5,A5,C6:1 F5:.5",
      "Eb5:.25 F5:.25 Bb4,G5:.5 Eb5,G5,Bb5:.5 G5,D6:.5 F5,A5,C6:1 C5,F5,A5:1", "D5,F5,A5:.5 F5:.5 F5,A5,D6:1 D5,G5,B5:1 G5:.5 D5:.5",
      "C5:.25 Eb5:.25 G5:.5 Eb5,G5,C6:.5 G5,Eb6:.5 F5,A5,D6:.5 C6:.5 C5,F5,A5:1", "D5,F5:1 F5,Bb5,C6:2 r:1")
HATU = dict(H="o...o...o...o...", O="..o...o...o...o.")      # ウラで開くハイハット（走る感じ）
RIDE = dict(RD="..o...o...o...o.", RB="o...o...o...o...")
if ON("前奏"):
    b0 = AT["前奏"]
    for i in range(16):
        b = b0 + i; ped(b)
        if i < 7:
            PN(b, TT[i], 98); FORM("pn", b, ("b,b+ . 5+ 1+ b,b+ . 5+ 1+", "b,b+ . 5+ . b,b+ 5+ 1+ .")[i % 2], 80, 29)
            dr(b, 1.0, K=("O.....O.O.O.....", "O.....O.O.....O.", "O..O....O.O.....", "O.....O.O.O...O.", "O.....O.O.O.....", "O..O....O.....O.", "O...O...O.O.O.O.")[i], S=("....O.......O...", "....O..=....O...", "....O.......O..=", "....O..=.=..O.O.", "....O.......O...", "....O..=.=..O...", "....O...O...O.OO")[i], **(HATU if i < 4 else RIDE if i < 6 else {"C1": "O...O...O...O..."}))
            bass(b, ("r-r-r-R-r-r-r-i-", "r-r-r-r-r-r-R-5-", "r-r-r-R-r-r-r-i-", "r-r-R-r-r-R-5-i-", "r-r-r-R-r-r-r-i-", "r-r-r-r-r-R-5-i-", "r-r-r-r-r-R-5-i-")[i], 102)
        elif i == 7: PN(b, TT[7], 102); FORM("pn", b, "b,b+ . b,b+ . . . . .", 92, 29); s.dr("kt", b, K="O...O...........", S="O...O..........."); crash(b, 0, "C1", 116); crash(b, 1, "C2", 114); bass(b, "r---r---........", 106); s.dr("kt", b, S="............o.OO", T1="..........o.....", T3="...........o....", K="..............O.")
        elif i < 14:
            j = i - 8; wave(b, ("0 1 2 3 4 5 4 3 0 1 2 3 4 5 6 5", "1 2 3 4 5 4 3 2 1 2 3 4 5 6 5 4", "2 3 4 5 6 5 4 3 1 2 3 4 5 4 3 2", "0 1 2 3 4 5 6 5 0 1 2 3 4 5 6 7", "2 3 4 5 6 5 4 3 2 3 4 5 6 7 6 5", "1 2 3 4 5 6 5 4 2 3 4 5 6 5 4 3")[j], 78 + j, 62, 91); FORM("pn", b, ("b,b+ . 5+ . b,b+ . 5+ .", "b,b+ . 5+ 1+ b,b+ . . .")[j % 2], 82, 29)
            lead1(b, ("Bb4:2 A4:1.5 C5:.5", "A4:2 Bb4:1 D5:1", "Eb5:2 D5:1 F5:1", "G5:2 F5:1.5 Eb5:.5", "Eb5:1.5 G5:.5 F5:2", "D5:1.5 F5:.5 D5:1 B4:1")[j], 96)
            dr(b, 1.03, K=("O.....O.O.O.....", "O..O....O.....O.", "O.....O.O.O.....", "O..O....O.O...O.", "O.....O.O.O.....", "O...O...O.O.O.O.")[j], S=("....O.......O...", "....O..=.=..O...", "....O.......O..=", "....O..=....O.xO", "....O.......O...", "....O.......O.OO")[j], **(HATU if j not in (0, 4) else HATU | {"C1": "O..............."}))
            bass(b, ("r-r-r-R-r-r-r-i-", "r-r-r-r-r-R-5-i-", "r-r-R-r-r-r-R-i-", "r-r-r-R-r-R-5-i-", "r-r-r-R-r-r-R-5-", "r-r-r-r-r-R-5-i-")[j], 104)
        elif i == 14: PN(b, "G4,C5,E5,G5:1.5 Bb5:.5 Gb4,Bb4,Eb5,Gb5:1.5 Bb5:.5", 100); FORM("pn", b, "b,b+ . . . b,b+ . . .", 92, 29); lead1(b, "C5:2 Bb4:2", 98); s.dr("kt", b, K="O.....O.O.....O.", S="O.....O.O.....OO", C1="O.......O......."); bass(b, "r-----r-r-----r-", 106)
        else: PN(b, "F2,F3:1", 96); PN(b, "F4,Bb4,D5,F5:1 r:.5 F5:.5 D5:.5 C5:.5 A4:.5 F4:.5", 84); s.dr("kt", b, K="O...............", S="O..............."); crash(b, 0, "C2", 112); bass(b, "r--.............", 104)
    wall(b0, ("D...D.D.D.D.D.D.", "D...D.D.D.D.D.D.", "D...D.D.D.D.D.D.", "D...D.D.D.D.D.D.", "D...D.D.D.D.D.D.", "D...D.D.D.D.D.D.", "D.D.D.D.D.D.D.D.", "D...D.....-....."), 98)
    seq(gS, b0, ("D.......D.......", "D.......D...D...", "D.......D.......", "D.......D...D.U.", "D.......D.......", "D.......D...D...", "D.D.D.D.D.D.D.D.", "D...D.....-....."), 86, SHU)
    wall(b0 + 8, ("D..D..D.D..D..D.", "D..D..D.D..D..D.", "D..D..D.D..D..D.", "D..D..D.D.D.D.D.", "D..D..D.D..D..D.", "D..D..D.D.D.D.D.", "D.....D.D.....D.", "D..-............"), 102)
    seq(gS, b0 + 8, ("D...D.U.D...D.U.", "D...D.U.D...D.U.", "D...D.U.D...D.U.", "D...D.U.D.U.D.U.", "D...D.U.D...D.U.", "D...D.U.D.U.D.U.", "D.....D.D.....D.", "D..-............"), 88, SHU)
    crash(b0, 0, "C1", 120); crash(b0 + 4, 0, "C2", 110); crash(b0 + 8, 0, "C2", 116)
# ============ 3. 砂浜（また、ピアノと歌だけ → 5小節めから、低い音と、足のハイハットと、澄んだギター） ============
def brk(b, form, v=56, lo=58, hi=77, n=4):      # 右手の分散（番号＝置き方の下から）
    T = form.split(); N = len(T)
    for i, w in enumerate(T):
        if w == ".": continue
        q = b * 4 + i * 4 / N; V = k.voice(k.at(q + 1e-6), "brk", lo, hi, n); [s.add("pn", q, 8 / N, V[min(int(y) - 1, len(V) - 1)], v + (6 if i % (N // 2) == 0 else 0) + RG.normal(0, 2.5)) for y in w.split(",")]
if ON("砂浜"):
    b0 = AT["砂浜"]; [ped(b0 + i) for i in range(8)]
    for i in range(8):
        b = b0 + i; FORM("pn", b, ("b . . . b . . .", "b . 5+ . b . . .", "b . . . b . 5+ .", "b . . . b . 5+ .", "b . . . b . 5+ .", "b . 5+ . b . . .", "b . . . b . 5+ .", "b . . . b . 5+ .")[i], 60 + i, 34)
        brk(b, (". 1 2 3 . 1 2 3", ". 1 2 3 . 2 3 4", "2,3 . 1 . . 2 3 .", ". 1 2 3 . 1 3 2", "1,2,3 . . . . 2 3 4", ". 2 3 4 . 1 2 3", ". 1 2 3 . 2 3 2", "1,2,3 . 2 . 1,2,3 . . .")[i], 52 + i, 58, 75)
        if i >= 4: s.dr("kt", b, v=.8, P="....o.......o...", K=("O...............", "O.........O.....", "O...............", "O.........O.....")[i - 4]); bass(b, ("r-------r-----5-", "r-------r-------", "r-------r-----5-", "r-------r---5-i-")[i - 4], 84); arp(b, ("4 . 3 . 2 . 1 .", ". 3 . 2 . 1 . 2", "4 . 3 . 2 . 1 .", "3 . 2 . 1 . . .")[i - 4], 66)
    PN(b0 + 4, "r:1.5 F#5:.5 A5:.5 Bb5:.5 D6:1", 58); PN(b0 + 7, "r:1 C5:.5 F5:.5 A5:.5 C6:.5 A5:1", 60); dr(b0 + 7, .86, S="..........x.o.oo", O="..............o.")
# ============ 4. 呼ぶ声（全員。ギターは短い和音、だんだん増える。「とき」で、全員が止まる） ============
if ON("呼ぶ声"):
    b0 = AT["呼ぶ声"]; crash(b0, 0, "C1", 108)
    for i in range(6):
        b = b0 + i; ped(b); dr(b, .92 + .012 * i, K=("O.....O.O.......", "O.....O.O.....O.", "O.....O.O.......", "O..O....O.O.....", "O.....O.O.......", "O..O....O.O...O.")[i], S=("....O.......O...", "....O..=....O...", "....O.......O..=", "....O..=.=..O...", "....O.......O...", "....O..=.=..O.x.")[i], H="o.x.o.x.o.x.o.x." if i not in (1, 5) else "o.x.o.x.o.x.o...", O="." if i not in (1, 5) else "..............o.")
        bass(b, ("r-r-r-r-r-r-r-r-", "r-r-r-R-r-r-r-i-", "r-r-r-r-r-r-R-i-", "r-r-r-R-r-r-r-i-", "r-r-r-r-r-r-R-i-", "r-r-R-r-r-R-5-i-")[i], 94 + i, gate=.82)
        FORM("pn", b, ("b,b+ . 5+ . b,b+ . 5+ .", "b,b+ . 5+ 1+ b,b+ . 5+ .")[i % 2], 74 + i, 31); k.comp("pn", b, ("..o...o...o...o.", "..o...o.o...o...", "..o...o...o...o.", "..o...o.o.o.o...")[i % 4], v=66 + i, reg="rh", lo=60, hi=79, n=3, gate=.7)
    seq(gS, b0, ("..D...D...D...D.", "..D...D.D...D...", "..D...D...D...D.", "..D...D.D.D.D...", "D.D.D.D.D.D.D.D.", "D.D.D.D.D.D.D.D."), 80, SHU, d=.5); wall(b0, ("D...............", "D.......D.......", "D.......D.......", "D.......D.......", "D.......D.......", "D.......D...D.D."), 92)
    arp(b0, "5 . 3 . 2 . 1 .", 70); arp(b0 + 2, "4 . 3 . 2 . 1 .", 70); PN(b0 + 2, "r:.5 F5:.25 Bb5:.25 D6:1 r:2", 76); PN(b0 + 4, "r:2 A5:.5 D6:.5 F6:1", 78)
    b = b0 + 6; ped(b); dr(b, 1.0, K="O...O...O...O...", S="....O...o.o.OOOO", C1="O..............."); bass(b, "r-r-r-r-r-r-r-r-", 102); PN(b, "C4,G4,C5:.5 E4,Bb4,E5:.5 G4,C5,G5:.5 Bb4,E5,Bb5:.5 C5,G5,C6:.5 E5,Bb5,E6:.5 G5,C6,G6:1", 92); FORM("pn", b, "b,b+ b+ b,b+ b+ b,b+ b+ b,b+ b+", 84, 29); wall(b, ("D.D.D.D.D.D.D.D.",), 98); seq(gS, b, ("D.D.D.D.D.D.D.D.",), 86, SHU)
    b = b0 + 7; ped(b); s.dr("kt", b, K="O...............", S="O..............."); crash(b, 0, "C2", 116); bass(b, "r-----..........", 106); PN(b, "F2,F3:2", 98); PN(b, "F4,A4,C5,F5:2 r:2", 98); wall(b, ("D.....-.........",), 106); seq(gS, b, ("D.....-.........",), 90, SHU)
# ============ 5. ともる（半分の速さ。光がひとつ → 「歩いたぶんだけ」で、全員が8分で、いっしょに歩く → のぼる） ============
if ON("ともる"):
    b0 = AT["ともる"]
    for i in range(4):
        b = b0 + i; ped(b); dr(b, .84, K=("O.......", "O.....x.", "O.......", "O.....x.")[i], SS="....O...", H=("x...x...", "x...x.x.")[i % 2]); bass(b, ("r-------------5-", "r---------------", "r-------r-------", "r-------r---5-i-")[i], 88); LR(b, ("Eb2,Bb2:4", "Eb2,C3:4", "D2,A2:2 G2,D3:2", "G2,D3:2 F2,D3:2")[i], ("G3,Bb3,Eb4:2 r:2", "A3,C4,F4:2 r:2", "F3,A3,D4:2 G3,Bb3,D4:2", "G3,Bb3,D4:2 F3,Bb3,D4:2")[i], 64)
        arp(b, ("5 . 4 . 3 . 2 .", "4 . 3 . 2 . 1 .", "4 . 3 . 4 . 2 .", "4 . 3 . 2 . 1 .")[i], 72)
    glow((b0 + 1) * 4 + 2, 66, ("C6", "F6", "A6")); glow((b0 + 3) * 4 + 1.33, 74, ("Bb5", "D6", "G6")); s.hit("kt", b0 * 4, "C2", 66); s.hit("kt", (b0 + 3) * 4 + .5, "C1", 62); lead1(b0 + 3, "r:1 D5:1.5 F5:1.5", 78)
    b = b0 + 4; ped(b); dr(b, .94, K="O.O.O.O.O.O.O.O.", H="o.o.o.o.o.o.o.o.", S="............o..."); PN(b, "C3,C4:.5 D3,D4:.5 Eb3,Eb4:.5 F3,F4:.5 D3,D4:.5 Eb3,Eb4:.5 F3,F4:.5 G3,G4:.5", 80); k.bl("bs", b, "r-r-r-r-r-r-r-r-", 98, gate=.7); seq(gS, b, ("D.D.D.D.D.D.D.D.",), 80, SHU, d=.55)      # 足あと: 歌と同じ8分で、全員が歩く
    b = b0 + 5; ped(b); dr(b, .97, K="O.....O.O.O.....", S="....O.......O...", O="..o...o...o...o."); bass(b, "r-r-r-R-r-r-R-i-", 100); FORM("pn", b, "b,b+ 5+ 1+ 5+ b,b+ 5+ 1+ 5+", 80, 29); k.comp("pn", b, "O.....O.....O...", v=82, reg="rh", lo=62, hi=82, n=4, gate=.95); seq(gS, b, ("D...D.U.D.D.D.U.",), 86, SHU); wall(b, ("D.......D.......",), 98)
    b = b0 + 6; ped(b); dr(b, 1.0, K="O...O...O...O...", S="....O...o.o.O.O.", O="o...o...o...o..."); bass(b, "r-r-r-r-r-r-r-r-", 102); FORM("pn", b, "b,b+ b+ b,b+ b+ b,b+ b+ b,b+ b+", 86, 29); wave(b, "0 1 2 3 1 2 3 4 2 3 4 5 3 4 5 6", 84, 60, 90); seq(gS, b, ("D.D.D.D.D.D.D.D.",), 88, SHU); wall(b, ("D...D...D...D...",), 100); crash(b, 0, "C1", 108)
    b = b0 + 7; ped(b); s.dr("kt", b, K="O.....O.........", S="O.....O.........", C1="......O........."); crash(b, 0, "C2", 114); bass(b, "r-----r.........", 104); PN(b, "F4,Bb4,C5,F5:1.5 F4,A4,C5,F5:.5 r:2", 98); FORM("pn", b, "b,b+ . . b,b+ . . . .", 90, 29); wall(b, ("D.....D.-.......",), 104); seq(gS, b, ("D.....D.-.......",), 90, SHU); k.quiet(b * 4 + 2.02, b * 4 + 3.98)      # 「さわっ」は、歌だけ。「た」で、全員がいっぺんに光る
# ============ 6. サビ1（全員。ピアノは4分で打つ。「光る」のあとに、ピアノのこだま） ============
QP = ("O...o...O...o...", "O...o...o...O...", "O..o..o.O...o...", "O...o...O.o.o...")      # サビのピアノ（4分のアクセント）
def full(b, i, v=1.0, K=None, S=None, bl_=None, cy=None, pat=None, pv=84):      # サビの1小節
    ped(b); dr(b, v, K=K or ("O.....O.O.O.....", "O..O....O.....O.", "O.....O.O.O.....", "O..O....O.O...O.")[i % 4], S=S or ("....O.......O...", "....O..=....O...", "....O.......O..=", "....O..=.=..O...")[i % 4], **(cy or HATU))
    bass(b, bl_ or ("r-r-r-R-r-r-r-i-", "r-r-r-r-r-R-5-i-", "r-r-r-R-r-r-R-i-", "r-r-R-r-r-R-5-i-")[i % 4], 104); FORM("pn", b, ("b,b+ . b+ . b,b+ . b+ .", "b,b+ . 5+ . b,b+ . 5+ .")[i % 2], 82, 29); k.comp("pn", b, pat or QP[i % 4], v=pv, reg="rh", lo=62, hi=81, n=4, gate=.9)
if ON("サビ1"):
    b0 = AT["サビ1"]; B = lambda n: (b0 + n) * 4
    for i in range(16):
        b = b0 + i
        if i == 7: full(b, i, 1.0, "O.....O.O.O.O.O.", "....O.......OOOO"); continue
        if i in (8, 9, 10, 11): full(b, i, 1.0, cy=RIDE, pv=82); continue
        if i == 13: full(b, i, 1.0, "O.......O.......", "O.......O.....x.", "r-------r-------", {"C1": "O.......O......."}, "O.......O......."); continue
        if i == 14: full(b, i, 1.0, "O...O...O.O.O.O.", "....O...O...O.OO", "r-r-r-r-r-r-r-r-", {"O": "o...o...o...o..."}); continue
        if i == 15: full(b, i, 1.02, cy=HATU); continue
        full(b, i, 1.0)
    wall(b0, ("D...D.D.D...D.D.", "D...D.D.D...D.D.", "D...D.D.D...D.D.", "D...D.D.D.D.D.D.", "D...D.D.D...D.D.", "D...D.D.D...D.D.", "D...D.D.D...D.D.", "D.....D.D.D.D.D.", "D.......D.......", "D.......D.......", "D.......D.......", "D...D.D.D.D.D.D.", "D...D.D.D...D.D.", "D.......D.......", "D.D.D.D.D.D.D.D.", "D...D.D.D...D.D."), 100)
    seq(gS, b0, ("D...D.U.D.D.D.U.", "D..uD.U.D.U.D.U.", "D...D.U.D.D.D.U.", "D..uD.U.D.U.D.U.") * 3 + ("D...D.U.D.D.D.U.", "D.......D.......", "D.D.D.D.D.D.D.D.", "D...D.U.D.D.D.U."), 88, SHU)
    glow(B(3) + 1, 92, ("F5", "Bb5", "Eb6")); PN(b0 + 7, "r:1 F4,C5:.5 A4,F5:.5 C5,A5:.5 F5,C6:.5 A5,F6:1", 92); lead1(b0 + 7, "r:2 C5:.5 F5:.5 A5:1", 90); lead1(b0 + 8, "G5:2 F5:2", 84); lead1(b0 + 9, "F5:2 D5:2", 84); lead1(b0 + 10, "Eb5:2 C5:2", 84); lead1(b0 + 11, "D5:2 F#5:2", 86); PN(b0 + 11, "r:2.5 A5:.5 D6:.5 F#6:.5", 88)
    PN(b0 + 15, "r:2 D5,F5:.5 F5,Bb5:.5 Bb5,D6:1", 94); crash(b0, 0, "C1", 120); crash(b0 + 4, 0, "C2", 110); crash(b0 + 8, 0, "C1", 114); crash(b0 + 12, 0, "C2", 112); crash(b0 + 15, 0, "C1", 116)
    # サビのあと: 二文字の合図（ファ→ド）で、全員が打って止まる
    for i, (K_, n_) in enumerate((("O.....O.O.......", "Bb4,Eb5,G5:1.5 Bb5:.5 C5,F5,A5:1 G5:.5 F5:.5"), ("O...O...........", "F4,Bb4,F5:1 C5,F5,C6:3"))): b = b0 + 16 + i; ped(b); s.dr("kt", b, K=K_, S=K_ if i else "....O.......O...", **({} if i else HATU)); bass(b, ("r-r-r-r-r-r-R-i-", "r---r---........")[i], 104); PN(b, n_, 98); FORM("pn", b, ("b,b+ . 5+ 1+ b,b+ . 5+ 1+", "b,b+ . b,b+ . . . . .")[i], 88, 29); wall(b, (("D...D.D.D.D.D.D.", "D...D.....-.....")[i],), 104); seq(gS, b, (("D...D.U.D.D.D.U.", "D...D.....-.....")[i],), 90, SHU)
    crash(b0 + 17, 0, "C1", 114); crash(b0 + 17, 1, "C2", 114)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if KIND[n] == "chorus": return ("!" if L >= .95 or x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 7 else "") + ("~" if L >= 1.9 else "")
    return ("?" if L <= .5 and not x["head"] and q % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 5 and L >= .9 else "") + ("~" if L >= 1.9 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: pcs(k.at(b)); VO = "clear"
CHO = [n for n in ("サビ1",) if ON(n)]; SOLO = {"サビ1": [(0, 16)]}      # はじめの4行のうち、1行めは声を1つだけにする
CN = [e for e in NOTES if k.where(e[0])[0] in CHO and not any(a <= k.where(e[0])[1] + .1 < z_ for a, z_ in SOLO.get(k.where(e[0])[0], []))]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, (AT[n] + a) * 4 - .6, (AT[n] + z_) * 4 - .6) for n, a, z_ in (("サビ1", 8, 12), ("サビ1", 12, 16)) if ON(n)), []))
HC = float(os.environ.get("HC", 1.8)); CL = dict(sCons=1.5, zCons=1.0, consMain=1, burst=float(os.environ.get("BU", 1.1)), rCons=.9)
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({n: v for n, v in {"歌いだし": (-.5, -.2), "砂浜": (-.4, -.2), "呼ぶ声": (-.1, .2), "ともる": (-.25, .3), "サビ1": (.24, .4)}.items() if ON(n)})
    if W("voc"): VX.sing("voc", NOTES, VO, tune, {"verse": 10, "pre": 12, "chorus": 16, "bridge": 10}, DY, more=dict(human=.18, hCons=HC) | CL)
    if W("dbl1") and CN: VX.sing("dbl1", CN, VO, tune, {"chorus": 10}, [], human=.4, more=SV_(.2, .985) | CL)
    if W("dbl2") and CN: VX.sing("dbl2", CN, VO, tune, {"chorus": 10}, [], human=.4, more=SV_(.2, 1.02) | CL)
    if W("voc2") and VX.N["voc2"]: VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 9}, [], human=.3, more=SV_(.45, .97) | CL)
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"歌いだし": -18.5, "前奏": -11.2, "砂浜": -17, "呼ぶ声": -13, "ともる": -14, "サビ1": -10.8}
KTGT = [-4, 0, -2, -3, -3.4, -4.4, -6.2, -8.6, -13]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs",); LEADS = {"前奏": ["pn"], "*": []}; SKIP = ("mel",); FADE = 1.6; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テト。花火の帰りに迷いこんだ、さわると青く光る海で、言えなかった「すき」を水に書いた夏の歌）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {"kt": d(lv=-17.8, tr=(2, 0), peak=14, rm=-21, pl=-26, hl=-32), "bs": d(lv=-17.2, eq=[H(38), ("pk", 90, 1.5, .8), ("pk", 420, -1.5, .9), ("lpf", 6500)], comp=(-3, 3, 8, 90), w=.5, lo=150, duck=1.2),
        "pn": d(lv=-16.5, eq=[H(55), ("pk", 300, -1.5, 1), ("pk", 3000, 1.2, .9), ("hs", 8000, 1.2)], w=.95, pan=-.05, rm=-20, pl=-20, hl=-23, **vk(2300, 3)),
        "wl": d(lv=-23.2, eq=[H(95), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=-.85, rm=-24, pl=-26, **vk(2500, 4)), "wr": d(lv=-23.2, eq=[H(110), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=.85, rm=-24, pl=-26, **vk(2500, 4)),
        "sm": d(lv=-22.5, eq=[H(150), ("pk", 420, -1.5, 1)], pan=-.5, rm=-22, pl=-24, **vk(2500, 3)), "cr": d(lv=-22.5, eq=[H(140), ("pk", 420, -1.5, 1)], pan=.5, rm=-20, pl=-19, hl=-23, **vk(2400, 2)), "ol": d(lv=-21.5, eq=[H(170), ("pk", 420, -1.5, 1), ("hs", 7000, -1)], comp=(-3, 3, 6, 80), pan=.3, rm=-22, pl=-18, hl=-22, **vk(2400, 3)), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    BR = {n: [("pk", 3200, 2.2, .9), ("hs", 7500, 2.5)] for n in ("前奏",)}      # 歌のない所は、歌のぶんの明るさを、ピアノ・ギター・太鼓で足す
    for q_ in ("pn", "wl", "wr", "sm", "kt", "ol"): C[q_]["eqs"] = BR
    for q_, g_ in dict(pn=2.5, wl=-3, wr=-3, kt=-.7, bs=.8, ol=-1).items(): A_ = dict(C[q_].get("au", {})); [A_.__setitem__(n, A_.get(n, 0) + g_) for n in ("前奏",)]; C[q_]["au"] = A_
    if not vocal: C["mel"] = d(lv=-18)
    return C
LIFT = []
VOX = dict(vx=VX, main="voc", space=5.5, lift=LIFT, duo=[("dbl1", -10, -.85, .2), ("dbl2", -10, .85, .2)], hold=2.0, bright=0, air=-15.5, back=[("voc2", 7.5, .75)], target={"*": 3.4, "歌いだし": 6, "砂浜": 5.5, "呼ぶ声": 4, "ともる": 4.4}, plate={"*": -17, "歌いだし": -17, "砂浜": -19, "呼ぶ声": -23, "ともる": -18}, hall={"*": -23, "歌いだし": -20, "砂浜": -23, "呼ぶ声": -29, "ともる": -22})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
