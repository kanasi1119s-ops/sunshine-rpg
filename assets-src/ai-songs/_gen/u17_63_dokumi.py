#!/usr/bin/env python3
# U17-63「毒見」（仮）— 重音テト（キュート）の、暗くてきれいなダンス曲。4つ打ち・128・イ短調 → 最後は変ホ長調。134小節・約4分15秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」の3曲め（題材・ジャンル・歌詞は、こちらで決めた）
# 物語: 王さまの皿を、だれよりも先に食べる役の「わたし」。毎日、倒れなければ「まだ 生きてる」。台所の「あなた」が毎朝くれるスープは、なぜか少し苦い。
#   最後の宴。五つめの皿は、あの毎朝の味がした。「そうか」。あなたは毎朝、ほんの少しずつ飲ませて、わたしの体を強くしていた。冠が床に落ちて、立っているのは、わたしだけ。つぎの朝のスープは、甘い。
#   （少しずつ飲んで体を慣らす話は、大昔の王さまの言い伝えにもある。） 曲名の言葉は、歌わない。
# この曲だけのもの:
#   ① 「毒の音」＝ミ♭。イ短調から、いちばん遠い音。場面が進むたびに、鳴っている拍の数が、1・2・4・8・16・32・64 拍と、2倍ずつふえる（台本が、毎回数えて確かめる）
#   ② 耳が慣れたころ、そのミ♭が、帰る場所（主音）になる。毒と薬は、同じ音。最後の朝に1拍だけ鳴るラ（前の家の音）が、こんどは、よその音
#   ③ サビの旋律は、2回めだけ、レがミ♭に変わる（毒がまわる）
#   ④ 銀のさじの音（チャイム）が、1口ごとに鳴る。宮廷ふうの、弦をはじく鍵盤の3拍の形が、4つ打ちの上をずれていく
# 使わないもの: クラップ・上がっていく効果音・裏拍で開くハイハット・オーケストラの楽器・歌をなぞるリード
# 使い方: python3 u17_63_dokumi.py sing [voc・voc2・voc3・eco] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | doses | json 出力.json
from pk_lib import *
TITLE = "毒見（仮）"; BPM = 128
SC = [("銀の匙", 8), ("前菜", 16), ("まだ1", 16), ("朝のスープ", 12), ("魚と肉", 12), ("いつもの夜", 8), ("まだ2", 16), ("五つめの皿", 12), ("まだ3", 24), ("朝", 10)]
KIND = {"銀の匙": "intro", "前菜": "verse", "まだ1": "chorus", "朝のスープ": "bridge", "魚と肉": "solo", "いつもの夜": "verse", "まだ2": "chorus", "五つめの皿": "pre", "まだ3": "chorus", "朝": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song63", seed=63, tail=5.0); s = k.s; AT, LEN, CH = k.AT, k.LEN, k.CH; FIN = k.FIN
for n, p in dict(hs=17, pc=11, hy=20, bs=40, fm=39, sub=36, wr=99, ch=113, gl=81, pi=65, st=115, sb=95, cho=86, dp=85, oc=91, ss=79, ny=58, dr=78, ld=114, gt=92, mel=88).items(): s.use(n, p)
k.chords({
    "銀の匙": "Am|Am|Am|Am|Am|G6|Am|Am",
    "前菜": "Am9|Am9|Fmaj7|Fmaj7|Dm9|Dm9|E7sus4|E7sus4|Am9|G6|Fmaj7|C/E|Dm9|G7sus4|Cmaj7|B7 E7",
    "まだ1": "Fmaj7|G6|Am9|Am9|Fmaj7|G6|C|Cm|Fmaj7|G6|Am9|C/E|Dm9|E7sus4 E7|Am9|Am9",
    "朝のスープ": "Am9|Fmaj7|Cmaj7|G6|Dm9|Am9|F7|E7sus4|Dm9|Fmaj7|B7b9|E7sus4",
    "魚と肉": "Am9|Am9|Cm9|Cm9|Fmaj7|G6|Abmaj7|G7sus4|Am9|Fmaj7|F7|E7sus4",
    "いつもの夜": "Am7b5|D7b9|G7#5|Cm9|F9|B7b9|Am7b5|B7",
    "まだ2": "F7|G7#5|Am7b5|Am7b5|F7|G7#5|Cm9|Cm9|F9|G7#5|Am7b5|Cm9|D7b9|B7b9|Am7b5|Am7b5",
    "五つめの皿": "Am7b5|Am7b5|Am7b5|Am7b5|Ebmaj7#11|Ebmaj7#11|Ebmaj7#11|Ebmaj7#11|Ebmaj7#11|Ebmaj7#11|Bb7sus4|Bb7sus4 Bb7",
    "まだ3": "Abmaj7|Bb6|Cm7|Cm7|Abmaj7|Bb6|Eb|Eb/G|Abmaj7|Bb6|Cm7|Eb/G|Fm9|Bb7sus4|Eb|Eb|Abmaj7|Bb6|G7|Cm7|Fm9|Bb7sus4|Ebadd9|Ebadd9",
    "朝": "Ebadd9|Abadd9|Eb/G|Bb6|Fm9|Cm9|Abadd9|Bb7sus4|Ebadd9|Ebadd9"})
# ============ 歌 ============
SING = {
    "銀の匙": "r0.5 E4ひ0.5 A4と0.5 A4く0.5 B4ち0.5 C5め0.5 B4わ1 | r0.5 A4わ0.5 A4た0.5 G4し0.5 A4の0.5 E4も0.5 E4の1 | r4 | r4 | r0.5 E4ふ0.5 A4た0.5 A4く0.5 B4ち0.5 D5め0.5 C5わ1 | r0.5 B4お0.5 B4う0.5 A4さ0.5 B4ま0.5 G4の0.5 G4も0.5 A4の0.5 | r4 | r4",
    "前菜": "r0.5 E4き0.25 E4ん0.25 E4の0.5 G4ふ0.5 E4ち0.5 D4の0.5 r1 | r0.5 C4し0.25 D4ろ0.25 E4い0.5 A4お0.5 G4さ0.5 E4ら1 r0.5 | r0.5 E4さ0.25 E4き0.25 F4に0.5 A4ふ0.5 G4れ0.25 F4る0.25 E4の0.5 C4わ0.5 r0.5 | r0.5 C4わ0.25 D4た0.25 E4し0.5 C4の0.5 B3し0.5 A3た1 r0.5 | r0.5 D4ま0.25 D4つ0.25 E4よ0.5 r0.25 F4か0.25 A4ぞ0.5 G4え0.25 F4る0.75 r0.5 | r0.5 E4ひゃ0.5 D4く0.5 C4の0.5 D4びょ0.5 E4う1 r0.5 | r0.5 E4た0.25 E4お0.25 A4れ0.5 A4な0.25 G4け0.25 A4れ0.5 B4ば1 r0.5 | B4う0.25 A4た0.25 G4げ0.25 E4が0.25 r0.25 E4は0.25 D4じ0.25 E4ま0.25 E4る1 r1 | r0.5 E4だ0.25 E4れ0.25 A4も0.5 r0.25 C5わ0.25 B4た0.25 A4し0.25 G4の0.5 r1 | r0.5 G4な0.5 B4わ0.5 A4よ0.25 G4ば0.25 D4な0.5 E4い1 r0.5 | r0.5 E4た0.25 E4だ0.25 F4の0.5 r0.25 A4べ0.25 A4ん0.25 G4り0.25 F4な0.5 r1 | r0.5 E4か0.5 G4げ0.5 E4の0.5 D4や0.5 E4く1 r0.5 | r0.5 F4ほ0.25 F4ほ0.25 A4え0.5 C5む0.5 A4た0.25 G4び0.25 F4に0.5 r1 | r0.5 G4せ0.25 G4な0.25 A4か0.5 C5が0.5 C5ひ0.5 D5え0.25 C5る0.75 r0.5 | r0.5 E5つ0.25 D5ぎ0.25 C5の0.5 B4ひ0.25 C5と0.25 B4さ0.25 G4ら0.25 E4が0.5 r1 | B4さ0.5 B4い0.5 A4ご0.5 F#4か0.5 G#4も1 r1",
    "まだ1": "A4ひ0.5 A4と0.5 C5く0.5 B4ち1 r1.5 | A4ふ0.5 A4た0.5 D5く0.5 B4ち1 r1.5 | r0.5 C5ま0.5 C5だ1 r0.5 B4い0.5 A4き1 | B4て1 A4る2 r1 | A4あ0.5 A4か0.5 C5り0.5 B4が1 r1.5 | A4ゆ0.5 D5れ1 B4て1 r1.5 | r0.5 C5ま0.5 C5だ1 r0.5 D5い0.5 C5き1 | G4て1 C5る2 r1 | r0.5 C5お0.5 C5い0.25 D5し0.25 E5い0.5 r0.5 D5で0.25 C5す0.25 A4と1 | r0.5 B4あ0.25 C5た0.25 D5ま0.5 B4を0.5 r0.5 B4さ0.25 A4げ0.25 G4て1 | r0.5 C5か0.25 C5ら0.25 E5に0.5 r0.25 D5な0.25 C5る0.5 B4ま0.5 A4で1 | r0.5 G4の0.5 A4み0.5 C5ほ0.5 B4し0.5 G4て1 r0.5 | A4ひ0.5 A4と0.5 D5く0.5 C5ち0.5 A4ふ0.5 A4た0.5 E5く0.5 D5ち0.5 | r0.5 D5ま0.5 D5だ1 r0.5 C5い0.5 B4き1 | C5て1 A4る2 r1 | r0.5 A4ま0.25 A4だ0.25 C5い0.5 B4き0.5 G4て0.5 A4る1 r0.5",
    "朝のスープ": "r0.5 E4あ0.5 A4さ0.5 B4の0.5 C5だ0.5 B4い0.5 A4ど0.25 G4こ0.25 A4ろ0.5 | r0.5 A4ゆ0.5 C5げ0.5 A4の0.5 G4む0.5 F4こ0.5 E4う0.5 C4で0.5 | r0.5 E4あ0.5 G4な0.5 B4た0.5 A4わ0.5 r0.5 G4い0.5 E4つ0.5 | D4も1 r0.5 D4め0.5 G4を0.5 A4ふ0.5 B4せ0.5 G4る0.5 | r0.5 F4きょ0.5 A4う0.5 C5の0.5 r0.5 A4す0.5 G4う0.5 F4ぷ0.5 | E4も2 r2 | r0.5 A4す0.5 C5こ0.5 A4し0.5 r0.5 Eb5に0.5 D5が0.5 C5い0.5 | r4 | r0.5 D4の0.5 F4こ0.5 A4さ0.5 G4ず0.5 r0.5 F4の0.5 E4ん0.5 | C5で2 r2 | r0.5 B4そ0.5 C5れ0.5 A4だ0.5 F#4け0.5 r0.5 B4い0.5 A4う0.5 | r4",
    "いつもの夜": "r0.5 C5ね0.25 C5む0.25 Eb5れ0.5 C5ぬ0.5 A4よ0.25 G4る0.25 A4が0.5 r1 | r0.5 C5つ0.25 C5づ0.25 Eb5い0.5 D5た0.5 C5こ0.25 A4ろ0.25 F#4も0.5 r1 | r0.5 B4ね0.25 B4つ0.25 Eb5に0.5 r0.25 Eb5う0.25 B4な0.25 G4さ0.25 B4れ0.25 B4た0.75 r0.5 | r0.5 C5あ0.5 D5さ0.5 Eb5に0.5 D5も1 r1 | r0.5 A4な0.25 C5に0.25 Eb5も0.5 r0.25 Eb5い0.25 C5わ0.25 A4ず0.25 G4に0.5 r1 | r0.5 A4ひ0.5 B4を0.5 C5よ0.5 B4わ0.5 A4め1 r0.5 | r0.5 C5さ0.25 C5じ0.25 Eb5に0.5 r0.25 C5ひ0.25 D5と0.25 C5し0.25 A4ず0.25 G4く0.75 r0.5 | r0.5 A4お0.5 B4と0.5 D#5し0.5 D#5て0.5 B4た0.5 r1",
    "まだ2": "A4ひ0.5 A4と0.5 C5く0.5 B4ち1 r1.5 | A4ふ0.5 A4た0.5 Eb5く0.5 B4ち1 r1.5 | r0.5 C5ま0.5 C5だ1 r0.5 B4い0.5 A4き1 | B4て1 A4る2 r1 | A4か0.5 A4ね0.5 C5が1.5 r1.5 | A4な0.5 B4る0.5 Eb5よ0.5 B4る0.5 B4も0.5 r1.5 | r0.5 C5ま0.5 C5だ1 r0.5 D5い0.5 C5き1 | G4て1 C5る2 r1 | r0.5 C5こ0.5 C5わ0.25 D5く0.25 Eb5な0.5 r0.25 D5い0.25 C5よ0.5 A4と1 | r0.5 B4う0.25 C5そ0.25 Eb5ぶ0.5 B4き0.5 r0.25 B4な0.25 A4が0.5 G4ら1 | r0.5 C5あ0.25 C5な0.25 Eb5た0.5 r0.25 D5の0.25 C5な0.5 B4べ0.5 A4の1 | r0.5 G4お0.5 Bb4と0.5 C5を0.5 D5さ0.5 Eb5が0.5 C5す0.5 r0.5 | A4ひ0.5 A4と0.5 D5く0.5 C5ち0.5 A4ふ0.5 A4た0.5 Eb5く0.5 D5ち0.5 | r0.5 D#5ま0.5 D#5だ1 r0.5 C5い0.5 B4き1 | C5て1 A4る2 r1 | r0.5 A4ま0.25 A4だ0.25 C5い0.5 B4き0.5 G4て0.5 A4る1 r0.5",
    "五つめの皿": "r0.5 A4い0.5 C5つ0.5 A4つ0.5 G4め0.5 A4の0.5 Eb5さ0.5 C5ら0.5 | r0.5 C5ぎ0.25 C5ん0.25 D5の0.5 C5さ0.25 A4じ0.25 G4が0.5 A4く0.5 C5も0.5 A4る0.5 | r0.5 A4し0.5 C5た0.5 D5の0.5 Eb5う0.5 C5え0.5 A4に1 | r0.5 G4ひ0.5 A4ろ0.5 C5が0.5 D5る0.5 C5の0.5 A4わ1 | r1 G4あ0.5 Bb4の0.5 D5だ0.5 C5い0.5 Bb4ど0.5 C5こ0.5 | D5ろ0.5 C5の1.5 r2 | r1 Bb4ま0.5 D5い0.5 C5あ0.5 Bb4さ0.5 G4の1 | Bb4あ1 A4じ2 r1 | r4 | r1 G4そ0.5 Bb4う0.5 Eb5か1.75 r0.25 | r4 | r4",
    "まだ3": "C5ひ0.5 C5と0.5 Eb5く0.5 D5ち1 r1.5 | C5ふ0.5 C5た0.5 F5く0.5 D5ち1 r1.5 | r0.5 Eb5ま0.5 Eb5だ1 r0.5 D5い0.5 C5き1 | D5て1 C5る2 r1 | C5お0.5 C5う0.5 Eb5か0.5 D5ん0.5 C5が0.5 r1.5 | C5ゆ0.5 D5か0.5 F5に0.5 D5お0.5 Bb4ち0.5 C5て0.5 r1 | r0.5 Eb5ま0.5 Eb5だ1 r0.5 F5い0.5 Eb5き1 | Bb4て1 Eb5る2 r1 | r0.5 Eb5ま0.25 Eb5い0.25 F5あ0.5 Eb5さ0.5 r0.25 C5す0.25 D5こ0.25 C5し0.25 Bb4ず0.5 C5つ0.5 | r0.5 D5あ0.25 D5な0.25 F5た0.5 D5わ0.5 Bb4わ0.5 C5た0.5 D5し0.5 F5を0.5 | r0.5 Eb5つ0.5 F5よ0.5 Eb5く0.5 D5し0.25 C5て0.25 D5い0.5 Eb5た1 | r4 | C5ひ0.5 C5と0.5 F5く0.5 Eb5ち0.5 C5ふ0.5 C5た0.5 F5く0.5 Eb5ち0.5 | r0.5 F5ま0.5 F5だ1 r0.5 Eb5い0.5 D5き1 | D5て1 Eb5る2 r1 | r4 | r0.5 C5に0.5 Eb5が0.5 Eb5い0.5 r0.5 F5す0.5 Eb5う0.5 C5ぷ0.5 | D5わ1 r0.5 Bb4あ0.5 C5な0.5 D5た0.5 F5の1 | D5い0.5 B4の0.5 D5り1.5 r1.5 | r0.5 C5わ0.5 D5た0.5 Eb5し0.5 D5を0.5 r0.5 C5い0.5 D5か0.5 | C5す1 r0.5 Ab4や0.5 C5さ0.5 Eb5し0.5 F5い1 | Eb5に1 F5が1 D5さ1.5 r0.5 | r4 | r4",
    "朝": "r0.5 G4あ0.5 C5さ0.5 D5の0.5 Eb5だ0.5 D5い0.5 C5ど0.25 Bb4こ0.25 C5ろ0.5 | r0.5 C5ま0.5 Eb5ど0.5 C5が0.5 Bb4あ0.5 Ab4い0.5 G4て0.5 Eb4る0.5 | r0.5 G4あ0.5 Bb4な0.5 D5た0.5 C5わ0.5 r0.5 Bb4は0.5 G4じ0.5 | F4め0.5 G4て0.5 r0.5 F4め0.5 Bb4を0.5 C5あ0.5 D5げ0.5 Bb4る0.5 | r0.5 Ab4きょ0.5 C5う0.5 Eb5の0.5 r0.5 C5す0.5 Bb4う0.5 Ab4ぷ0.5 | G4わ2 r2 | r0.5 C5あ1 Eb5ま1 D5い0.5 r1 | Bb4ね2.5 r1.5 | r4 | r4"}
NOTES = k.sung(SING); k.lead(NOTES)
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
def court(b, v=92, st="wr", ph=0, orn=True, tr=0, half=False):
    """弦をはじく鍵盤: 6つの音（3拍）で1まわりする、宮廷の踊りの形。4拍子の上を、1拍ずつずれていく。3つめの頭に、短い飾り"""
    R = s.R(st, b, v)
    for i in range(8):
        t = b * 4 + i * .5; g = int((b * 8 + i + ph) % 6); c = k.at(t); r, q, nm, _ = split_(c); lo = 57 + (r - 57) % 12; T = sorted({lo + x for x in q[:4]} | {lo + 12, lo + 12 + q[1]}); p = [T[0], T[min(len(T) - 1, 4)], T[2], T[1], T[2], T[min(len(T) - 1, 3)]][g] + tr
        if half and g in (2, 4): continue
        w = v + (10 if g == 0 else 4 if g == 3 else -4) + R.normal(0, 3)
        if g == 3 and orn: up = next((p + x for x in (2, 1, 3) if (p + x) % 12 in {(r + y) % 12 for y in q} | {(p + 2) % 12} and (p + x) % 12 != 3), p + 2); s.add(st, t, .11, p, w - 6); s.add(st, t + .125, .11, up, w - 12); s.add(st, t + .25, .3, p, w)
        else: s.add(st, t, .46, p, w)
def spoon(beat, p="A5", v=100, d=1.6): s.add("ch", beat, d, n2m(p), v)
def offb(b, v=100, pat="..r-..r-..r-..r-", st="bs"): k.bl(st, b, pat, v, gate=.86)
# ============ 1. 銀の匙（歌1句 → さじの音。ミ♭は、ここで1拍だけ） ============
B = AT["銀の匙"]
spoon((B + 1) * 4 + 3.5, "E5", 84); [spoon((B + 2) * 4 + t, p, v) for t, p, v in ((0, "A5", 104), (1.5, "E5", 86), (3, "C6", 96))]; spoon((B + 3) * 4, "Eb5", 74, .9); [spoon((B + 3) * 4 + t, p, v) for t, p, v in ((1.5, "A5", 90), (2, "A5", 80))]
for i in range(8):
    b = B + i
    if i in (2, 3): court(b, 74 + i * 2)
    if i >= 4: court(b, 72 + i * 2, half=i < 6); s.add("sub", b * 4, 3.7, k.rt(k.ch(b)) if k.ch(b) != "Am" else 33, 76 + i * 2)
    if i >= 6: dr("hs", b, v=.8 + (i - 6) * .1, K="o...o...o...o...", H="..x...x...x...x." if i == 7 else "................")
s.add("dp", B * 4, 15, n2m("A2"), 60); s.add("dp", B * 4 + 8, 7.6, n2m("E3"), 56); [s.add("cho", (B + 4) * 4, 7.8, n2m(p), 58) for p in ("E3", "A3", "C4")]; [s.add("cho", (B + 6) * 4, 7.6, n2m(p), 64) for p in ("E3", "A3", "C4")]
s.dr("pc", B + 7, S="..........o.o.oo", v=.72); k.cut("hs", FIN("銀の匙") - .5, FIN("銀の匙"))
# ============ 2. 前菜 ============
B = AT["前菜"]
for i in range(16):
    b = B + i; dr("hs", b, v=.96, K="o...o...o...o...", H=("..x...x...x...x.", "..x...x...x..xx.")[i % 2]); i >= 8 and dr("pc", b, v=.74, S="....o.......o..."); dr("pc", b, v=.8, SS=("...x..x...x..x..", "...x..x...x.x...")[i % 2] if i < 8 else "......x...x.....")
    offb(b, 100, ("..r-..r-..r-..R-", "..r-..r-..5-..i-", "..r-..R-..r-..7-", "..r-..r-.rr-..i-")[i % 4]); court(b, 80 if i < 8 else 86, half=i < 4)
    if i >= 4: k.comp("dp", b, "O_______________", v=66 + i, n=3, lo=50, hi=69)
    if i >= 8: k.comp("st", b, ("..O...O...O...O.", "..O..O....O..O..")[i % 2] if len(k.cs(b)) == 1 else "..O...O...O...O.", v=80, n=3, lo=57, hi=74, gate=.8)
    if i in (3, 7, 11): spoon(b * 4 + 3, "A5" if i != 7 else "B5", 86)
s.dr("pc", B + 7, S="............oooo", v=.7); s.dr("pc", B + 15, S="........o.o.oooo", v=.8); k.cut("hs", FIN("前菜") - 1, FIN("前菜")); k.cut("bs", FIN("前菜") - 1, FIN("前菜"))
# ============ 3・7・9. まだ 生きてる ============
def hook(B, a, z, lv=0, tr=0, chop=True):
    """サビの伴奏。「ひとくち」のあとに、さじの音が2つ"""
    for i in range(a, z):
        b = B + i; v = lv * 4; c = k.ch(b); q = i % 8; r = split_(c)[0]
        dr("hs", b, v=1.0 + lv * .02, K="o...o...o...o...", H=("x.x-x.x-x.x-x.x-", "x.x-x.x-x.xxx.x-")[i % 2]); dr("pc", b, v=.94 + lv * .03, S=("....o.......o...", "....o..-....o.-.")[i % 2]); lv and dr("hy", b, v=.8, S="....o.......o...")
        offb(b, 106 + v, ("..r-..r-..r-r.R-", "..r-..R-..r-.ri-", "..r-..r-.rr-..R-", "..r-.rR-..5-..i-")[i % 4]); s.add("sub", b * 4, 3.6, k.rt(c, 28), 82 + v)
        k.comp("pi", b, ("O..O..O...O.O...", "O..O...O..O..O..", "O..O..O...O..O..", "..O..O..O.O...O.")[i % 4] if len(k.cs(b)) == 1 else "O..O..O.O.O.O...", v=92 + v, n=4, lo=55, hi=74, gate=.8); k.comp("sb", b, ("..O...O...O...O.", "..O...O..O....O.")[i % 2] if len(k.cs(b)) == 1 else "..O...O...O...O.", v=78 + v, n=3, lo=62, hi=79, gate=.7); court(b, 84 + v, orn=q % 2 == 1)
        k.comp("cho", b, "O_______________" if len(k.cs(b)) == 1 else "O_______O_______", v=74 + v, n=3, lo=57, hi=72)
        if q in (0, 1, 4) and chop:
            ps = [x for x in ("A5", "E5", "C6", "B5", "G5", "D6", "Eb6", "Bb5", "F5") if n2m(x) % 12 in pcs(c)]; spoon(b * 4 + 2.5, ps[0], 98 + v, 1.0); spoon(b * 4 + 3, ps[1], 88 + v, 1.0)
B = AT["まだ1"]; hook(B, 0, 16); s.hit("hs", B * 4, "C1", 96); s.dr("pc", B + 7, S="..........o.oooo", v=.82, T3="........o......."); s.hit("hs", (B + 8) * 4, "C2", 92); s.dr("pc", B + 13, S="........o..o..o.", v=.8)
b = B + 15; [k.cut(st, b * 4 + 2, b * 4 + 4) for st in s.P if st not in ("ch", "sub", "cho")]; spoon(b * 4 + 3, "E5", 92)
# ============ 4. 朝のスープ（台所。指で弾くナイロン弦と、低いパッドだけ） ============
B = AT["朝のスープ"]; ny = s.gtr("ny", 631); SOUP = ((0, 6, 0), (.5, 3, 1), (1.25, 2, 2), (2, 1, 3), (2.75, 3, 1), (3.25, 2, 2))
for i in range(12):
    b = B + i; c = k.ch(b); sh = ny.fr(k.shape(c, pos=2)); on = sorted(sh, reverse=True); lo = on[0]; up = [x for x in on if x != lo][-4:]
    ny.note(b * 4, 3.8, lo, sh[lo], 92 + (i % 4 == 0) * 4); L = ((.5, 1, 74), (1, 2, 80), (1.75, 0, 70), (2.5, 3, 84), (3.25, 2, 72)) if i % 2 == 0 else ((.75, 2, 78), (1.5, 1, 72), (2, 3, 86), (2.75, 2, 70), (3.5, 1, 74)); [ny.note(b * 4 + t, min(1.9, 3.95 - t), up[j % len(up)], sh[up[j % len(up)]], v) for t, j, v in L]
    k.comp("dp", b, "O_______________", v=58 + i, n=2, lo=48, hi=62); i >= 6 and s.add("sub", b * 4, 3.7, k.rt(c, 28), 66 + i)
    if i >= 8: dr("hs", b, v=.52 + (i - 8) * .1, K="o.......o......." if i < 10 else "o...o...o...o...")
s.dr("pc", B + 11, S="....o...o.o.o.oo", v=.72); spoon((B + 6) * 4 + 3.5, "C6", 76); spoon((B + 11) * 4, "B5", 80)
# ============ 5. 魚と肉（歌なし。はじく鍵盤と、跳ぶシンセのかけ合い） ============
B = AT["魚と肉"]
WL = ["A4:.75 C5:.25 E5:.5 A5:.75 G5:.25 E5:.5 C5:.5 D5:.5", "E5:.75 D5:.25 C5:.5 B4:1 r:.5 E4:.5 G4:.5", "G4:.75 C5:.25 Eb5:.5 G5:.75 F5:.25 Eb5:.5 C5:.5 D5:.5", "Eb5:.75 D5:.25 C5:.5 Bb4:1 r:.5 G4:.5 Bb4:.5", "A4:.75 C5:.25 F5:.5 A5:.75 G5:.25 F5:.5 E5:.5 C5:.5", "D5:.75 B4:.25 G4:.5 D5:.5 E5:.5 r:.5 B4:.5 D5:.5", "Eb5:.75 C5:.25 Ab4:.5 Eb5:.75 F5:.25 G5:.5 Eb5:.5 C5:.5", "D5:.75 C5:.25 G4:.5 F5:1 r:.5 D5:.5 F5:.5", "E5:.75 C5:.25 A4:.5 E5:.75 G5:.25 A5:.5 G5:.5 E5:.5", "F5:.75 E5:.25 C5:.5 A4:1 r:.5 C5:.5 E5:.5", "Eb5:.5 C5:.5 A4:.5 F4:.5 A4:.5 C5:.5 Eb5:.5 F5:.5", "E5:.5 D5:.5 B4:.5 A4:.5 r:2"]
OJ = ["", "E4 E5 . A4 . A5 E5 . C5 . E5 A5 . E5 . C5", "", "Eb4 Eb5 . G4 . G5 Eb5 . C5 . Eb5 G5 . D5 . C5", "F4 . F5 A4 . A5 . C5 E5 . A5 . E5 . C5 .", "G4 G5 . B4 . D5 G5 . E5 . D5 B5 . G5 . D5", "Ab4 . Ab5 C5 . Eb5 . G5 C5 . Ab5 . Eb5 . C5 .", "G4 G5 . C5 . F5 G5 . D5 . F5 C6 . G5 . F5", "A4 . A5 E5 . C6 . A5 E5 . C5 . E5 A5 . .", "F4 F5 . C5 . A5 F5 . E5 . C5 A5 . E5 . C5", "F4 F5 C5 . Eb5 . F5 A5 . Eb6 . C6 A5 . F5 .", "E4 E5 . B4 . A5 E5 . D5 . . . . . . ."]
for i in range(12):
    b = B + i; c = k.ch(b); hook(b, 0, 1, lv=1, chop=False); [k.cut(st, b * 4, b * 4 + 4) for st in ("wr", "sb", "cho")]; s.mel("wr", b, WL[i], v=104, metric=False, gate=.9); s.mel("wr", b, WL[i], v=90, tr=-12, metric=False, gate=.9); OJ[i] and s.six("oc", b, OJ[i], v=92, hi=76)
    k.bl("fm", b, ("r..r..r...r.r.i.", "r..r..R...r.5.i.")[i % 2], 96); k.comp("gt", b, "O_______________", v=70, n=4, lo=57, hi=76)
s.hit("hs", B * 4, "C1", 100); s.hit("hs", (B + 8) * 4, "C1", 96); s.dr("pc", B + 7, S="........o.o.o.oo", T3="......o........."); b = B + 11; k.quiet(b * 4 + 2, b * 4 + 4, keep=()); s.dr("pc", b, S=".........ooooooo", v=.8)
# ============ 6. いつもの夜（どの小節にも、ミ♭がいる） ============
B = AT["いつもの夜"]
for i in range(8):
    b = B + i; dr("hs", b, v=.9, K=("o.....o...o.....", "o..o......o..o..")[i % 2] if i < 6 else "o...o...o...o...", H="x.x.x.x.x.x.x.x."); dr("pc", b, v=.78, S="........o......." if i < 6 else "....o.......o..."); k.bl("bs", b, ("r-----r---5---i-", "r-----r-..R-7-i-")[i % 2], 100); court(b, 76, half=True); k.comp("dp", b, "O_______________", v=78, n=3, lo=51, hi=69); k.comp("pi", b, ("O_____O___......", "......O___O_....")[i % 2], v=80, n=4, lo=55, hi=73)
    s.six("oc", b, " ".join(("Eb5", ".", ".", "Eb5", ".", ".", "Eb5", ".", ".", ".", "Eb5", ".", ".", "Eb5", ".", ".")), v=52 + i * 3, d=.16)      # 同じ高さの、小さなミ♭
s.dr("pc", B + 7, S="........o.o.oooo", v=.84); k.quiet(FIN("いつもの夜") - .5, FIN("いつもの夜"), keep=())
# ============ 7. まだ2（すべての和音に、ミ♭が入る） ============
B = AT["まだ2"]; hook(B, 0, 16, lv=1); s.hit("hs", B * 4, "C1", 100); s.hit("hs", (B + 8) * 4, "C2", 96); s.dr("pc", B + 7, S="..........o.oooo", T3="........o.......", v=.86)
for i in range(16): b = B + i; s.six("oc", b, ("Eb5 . . Eb6 . . Eb5 . Eb6 . . Eb5 . . Eb6 .", "Eb5 . Eb6 . . Eb5 . . Eb6 . Eb5 . . Eb6 . Eb5")[i % 2], v=70, d=.17); dr("hs", b, RD="..x...x...x...x.", v=.8)
b = B + 15; [k.cut(st, b * 4 + 2, b * 4 + 4) for st in s.P if st not in ("ch", "sub", "cho", "oc")]
# ============ 8. 五つめの皿（ラとミ♭の、どちらが家か、分からない） ============
B = AT["五つめの皿"]
for i in range(9):
    b = B + i; lo = 33 if i < 4 else 39; s.add("sub", b * 4, 3.85, lo, 88 + i); k.comp("dp", b, "O_______________", v=70 + i * 2, n=3, lo=51, hi=69); k.comp("cho", b, "O_______________", v=54 + i * 3, n=3, lo=57, hi=74)
    if i < 8: court(b, 66 + i * 3, half=i < 4, orn=False); dr("hs", b, v=.66 + i * .04, K="o.......o......." if i < 4 else "o...o...o...o..."); i >= 4 and dr("pc", b, v=.4 + (i - 4) * .1, S="....x.......x..."); i >= 6 and k.bl("bs", b, "r.r.r.r.r.r.r.r.", 80 + i * 2)
    i in (0, 2, 4, 6) and spoon(b * 4, ("A5", "G5", "D6", "Bb5")[i // 2], 90)
k.quiet((B + 8) * 4 + 1.0, (B + 10) * 4, keep=()); spoon((B + 8) * 4, "Eb6", 104, 3.0); s.add("dr", (B + 9) * 4 + 1, 2.9, n2m("Eb3"), 80); [s.add("dr", (B + 9) * 4 + 2, 1.9, n2m(p), 78) for p in ("G3", "Bb3", "F4")]
for i in (10, 11): b = B + i; dr("hs", b, K="o...o...o...o..." if i == 10 else "o.o.o.o.o.......", v=.95); s.dr("pc", b, S="....o...o...o.o." if i == 10 else "o.o.o.ooo.o.....", v=.8 + (i - 10) * .12); s.add("bs", b * 4, 3.4 if i == 10 else 2.4, 34, 104); k.comp("ss", b, "O_______________" if i == 10 else "O___O_O_O_......", v=86, n=4, lo=57, hi=75); k.comp("cho", b, "O_______________" if i == 10 else "O_______O_......", v=80, n=3, lo=57, hi=74)
k.quiet(FIN("五つめの皿") - 1.0, FIN("五つめの皿"), keep=())
# ============ 9. まだ3（変ホ長調。ミ♭が、家になる） ============
B = AT["まだ3"]; hook(B, 0, 22, lv=2); s.hit("hs", B * 4, "C1", 108); s.hit("hs", (B + 8) * 4, "C1", 100); s.hit("hs", (B + 16) * 4, "C1", 104); s.hit("hs", (B + 4) * 4, "C2", 84); s.hit("hs", (B + 20) * 4, "C2", 90)
OC3 = ["0 0^ . 2 . 1^ . 2 0^ . 2^ . 1^ . 0 .", ". 0 0^ . 2 . 2^ . 1 1^ . 0^ . 2 . 0^", "0^ . 2 . 0 0^ . 1^ . 2^ . 0^ 2 . 1^ ."]
for i in range(22):
    b = B + i; k.comp("ss", b, ("O_____O___O_____", "O_____O_____O___")[i % 2], v=92 + i // 4, n=4, lo=58, hi=77); dr("hs", b, RD="x...x...x...x..." if i < 16 else "x.x.x.x.x.x.x.x.", v=.84); i >= 8 and dr("hy", b, v=.62, K="o..o..o.o..o..o."); r, q, _, _ = split_(k.ch(b)); T = [63 + (r + x - 63) % 12 for x in q[:3]]
    s.six("oc", b, " ".join("." if t == "." else f"{songvoc.nm(T[int(t[0])] + (12 if '^' in t else 0))}" for t in OC3[i % 3].split()), v=78, hi=76)
s.dr("pc", B + 7, S="..........o.oooo", T3="........o.......", v=.9); s.dr("pc", B + 15, S="....o.....o.o.oo", T3="........o.......", v=.94); s.dr("pc", B + 21, S="........o.o.oooo", T4="..............oo", v=.98)
q = (B + 22) * 4; [s.hit("hs", q, x, v) for x, v in (("K", 118), ("C1", 114), ("C2", 104))]; s.hit("pc", q, "S", 112); s.add("sub", q, 7.4, 39, 104); s.add("bs", q, 1.0, 39, 108); [k.comp(st, B + 22, "O_______________", v=v, n=4, lo=58, hi=77, gate=1.9) for st, v in (("ss", 100), ("cho", 92), ("pi", 104))]; [spoon(q + t, p, v) for t, p, v in ((0, "Eb6", 104), (1.5, "Bb5", 92), (3, "G5", 88), (4.5, "Eb5", 84))]
# ============ 10. 朝（ナイロン弦と、さじの音。1拍だけ、ラが鳴る） ============
B = AT["朝"]
for i in range(10):
    b = B + i; c = k.ch(b); sh = ny.fr(k.shape(c, pos=4)); on = sorted(sh, reverse=True); lo = on[0]; up = [x for x in on if x != lo][-4:]
    ny.note(b * 4, 3.8, lo, sh[lo], 88); i < 9 and [ny.note(b * 4 + t, min(1.9, 3.95 - t), up[j % len(up)], sh[up[j % len(up)]], v) for t, j, v in (((.5, 1, 72), (1, 2, 78), (1.75, 0, 68), (2.5, 3, 82), (3.25, 2, 70)) if i % 2 == 0 else ((.75, 2, 76), (1.5, 1, 70), (2, 3, 84), (2.75, 2, 68), (3.5, 1, 72)))]
    k.comp("dp", b, "O_______________", v=60, n=2, lo=50, hi=64)
spoon((B + 8) * 4, "Eb6", 90); spoon((B + 8) * 4 + 2, "Bb5", 78); spoon((B + 9) * 4, "A5", 70, .9); spoon((B + 9) * 4 + 1.5, "Eb5", 82, 3.0)
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); K = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if K == "chorus":
        if x["head"] or L >= .9: mk += "!"
        if up and x["midi"] >= x["prev"] + 3 and L >= .75: mk += "/"
        return mk + ("~" if L >= 1.5 else "")
    if n in ("朝のスープ", "朝"): return ("?" if L <= .25 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .5 else "") + ("~" if L >= 1.5 else "")
    if n == "五つめの皿": return ("!" if x["head"] else "") + ("~" if L >= 1 else "")
    return "!" if x["head"] else "?" if L <= .25 and q % 1 > .01 else ""
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).endswith(("9", "maj7")) and x == split_(k.at(b))[0] and d >= 1)] or pcs(k.at(b)); UPT = ((3, 0), (4, 0), (5, .8), (7, 2), (8, 1.2), (9, 1.2)); z = k.z
VX.N["voc2"] = sorted(VX.under(NOTES, PCS, *z("まだ1", 8)) + VX.under(NOTES, PCS, *z("まだ2")) + VX.under(NOTES, PCS, *z("まだ3")) + VX.under(NOTES, PCS, *z("五つめの皿", 4, 8)))
VX.N["voc3"] = sorted(VX.under(NOTES, PCS, *z("まだ3"), up=True, table=UPT))
VX.N["eco"] = sorted([(b + 2.0, d * .9, p, w) for n in ("まだ2", "まだ3") for b, d, p, w in NOTES if any(abs(b - (AT[n] + i) * 4 - t) < .01 for i in (0, 1) for t in (0, .5, 1, 1.5))])      # 「ひとくち」の、やまびこ（別の声）
def sing(only=()):
    W = lambda n: not only or n in only
    if W("voc"): VX.sing("voc", NOTES, "cute", tune, {"verse": 7, "chorus": 17, "pre": 10, "bridge": 14, "intro": 8, "outro": 13}, k.dyn({"銀の匙": (-.12, -.04), "前菜": (-.1, .04), "まだ1": (.1, .2), "朝のスープ": (-.26, -.06), "いつもの夜": (-.02, .1), "まだ2": (.16, .26), "五つめの皿": (-.16, .12), "まだ3": (.22, .34), "朝": (-.26, -.18)}), more=dict(consonant=1.9))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "cute", lambda x: "", {"chorus": 9, "pre": 6}, [], human=.3, more=SV_(.45, .97))
    if W("voc3"): VX.sing("voc3", VX.N["voc3"], "cute", lambda x: "", {"chorus": 9}, [], human=.35, more=SV_(.5, 1.05))
    if W("eco"): VX.sing("eco", VX.N["eco"], "cute", lambda x: "", {}, [], human=.3, more=SV_(.6, 1.08, 1.4))
k.melodize(NOTES)
# ============ 毒の音（ミ♭）が鳴っている拍を数える ============
def doses():
    E = [(a, a + d, p) for st in s.P if st not in s.g and s.ev[st] and not isinstance(s.ev[st][0][1], str) and st != "mel" for a, d, p, v in s.ev[st]] + [(n[0], n[0] + n[1], n[2]) for L in s.g.values() for g in L for N in g.S.values() for n in N] + [(b, b + d, p) for b, d, p, _ in NOTES]; o = {}
    for n, l in SC: a = AT[n] * 4; S = {int(q) for x, y, p in E if p % 12 == 3 for q in np.arange(np.floor(x + .06), y - .06) if a <= q < a + l * 4}; o[n] = len(S)
    return o
DOSE = {"銀の匙": 1, "前菜": 2, "まだ1": 4, "朝のスープ": 8, "魚と肉": 16, "いつもの夜": 32, "まだ2": 64}
# ============ 混ぜる ============
LOUD = {"銀の匙": -16, "前菜": -14, "まだ1": -12.6, "朝のスープ": -15.8, "魚と肉": -12.2, "いつもの夜": -14, "まだ2": -12.2, "五つめの皿": -14.8, "まだ3": -11.5, "朝": -16.6}
KTGT = [-4, 0, -3.2, -6.5, -7, -8.6, -10.2, -14, -19]; KICKS = ("hs",); BASSES = ("bs", "sub"); LEADS = {"*": ["wr"]}; SKIP = ("mel", "ch", "wr", "gl"); FADE = 2.5; RAMP = .03; LUFS = -13.3; DESC = "仮（重音テトの、暗くてきれいなダンス曲。王さまの皿を先に食べる役の話）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {
        "hs": d(lv=-16.2, rm=-30, pl=-34), "pc": d(lv=-21.5, rm=-22, pl=-26), "hy": d(lv=-25, rm=-26, pl=-28), "bs": d(lv=-18, eq=[H(34), ("pk", 240, -1.5, 1)], w=.5, lo=150, duck=4), "fm": d(lv=-23, eq=[H(60)], w=.6, lo=160, duck=3), "sub": d(lv=-22.5, eq=[H(26), ("lpf", 900)], duck=6),
        "wr": d(lv=-20.5, eq=[H(190), ("pk", 3200, -1.5, 1), ("hs", 8000, -2)], w=1.0, pan=-.22, rm=-22, pl=-22, au={"魚と肉": 2, "前菜": -1, "まだ2": -1, "まだ3": -2.5}, **vk(2600, 3)), "ch": d(lv=-25, eq=[H(300), ("hs", 7000, -2)], pan=.35, pl=-16, hl=-17), "pi": d(lv=-21, eq=[H(140), ("pk", 320, -2, 1)], comp=(4, 2.2, 10, 120), w=.95, duck=1.5, rm=-22, pl=-24, **vk(1900, 3)),
        "sb": d(lv=-24.5, eq=[H(210), ("hs", 8000, -2)], w=1.15, pan=.2, duck=2, pl=-21, **vk(2300, 3)), "st": d(lv=-24, eq=[H(190)], w=1.1, pan=.25, duck=1.5, pl=-21, **vk(2300, 3)), "cho": d(lv=-25.5, eq=[H(210), ("pk", 2500, -2, .8)], w=1.25, duck=4, hl=-19, pl=-22, **vk(1500, 3)), "dp": d(lv=-24, eq=[H(110), ("pk", 260, -1.5, 1)], w=1.15, duck=2, hl=-20, **vk(1500, 2)),
        "oc": d(lv=-24, eq=[H(230), ("pk", 3300, -1.5, 1), ("hs", 8000, -2)], w=1.0, pan=.18, duck=1.5, pl=-20, hl=-26, au={"魚と肉": 3, "まだ2": -1, "まだ3": -1.5}, **vk(2600, 3)), "ss": d(lv=-22, eq=[H(190), ("pk", 420, -1.5, 1), ("hs", 9000, -1.5)], w=1.15, duck=4, rm=-28, pl=-21, **vk(2300, 4)), "gt": d(lv=-26, eq=[H(260), ("hs", 7000, -1.5)], w=1.25, duck=3, pl=-23), "ny": d(lv=-18.5, eq=[H(80), ("pk", 230, -1.5, 1)], rm=-20, hl=-21, **vk(2300, 1.5)), "dr": d(lv=-22, eq=[H(70)], hl=-17), "gl": d(lv=-24), "ld": d(lv=-21, eq=[H(230)], pl=-19, hl=-22),
        "fx": d(lv=-23.5, rm=-28), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18, eq=[H(180), ("pk", 2600, 1, 1)], comp=(4, 2.2, 12, 140), duck=.5, pl=-18, hl=-24)
    return C
def fx():
    """宴の太鼓・冠が床に落ちる音（上がっていく音は使わない）"""
    import sfx; o = np.zeros((int(s.dur * SR), 2), np.float32)
    def put(x, beat, lv): i = int(s.sec(beat) * SR); m = min(len(x), len(o) - i); o[i:i + m] += x[:m] * 10 ** (lv / 20)
    im = sfx.make("impact", 6.0, BPM); mt = sfx.make("metalhit", 5.0, BPM); sd = sfx.make("subdrop", 4.0, BPM); q = lambda n, b=0: (AT[n] + b) * 4
    for n, b, v in (("まだ1", 0, -9), ("魚と肉", 0, -7), ("まだ2", 0, -8), ("まだ3", 0, -5), ("まだ3", 16, -8), ("まだ3", 22, -5)): put(im, q(n, b), v)
    put(mt, q("五つめの皿", 8), -9); put(mt, q("まだ3", 5) + 3.0, -13); put(sd, q("まだ3"), -8); return o
VOX = dict(vx=VX, main="voc", hold=2.0, bright=-.5, back=[("voc2", 7.5, .75), ("voc3", 9, .85), ("eco", 7, .9)], target={"*": -1.6, "銀の匙": 1.0, "前菜": -.4, "まだ1": -1.4, "朝のスープ": .2, "いつもの夜": -.8, "まだ2": -1.3, "五つめの皿": -.4, "まだ3": -1.2, "朝": .3}, plate={"*": -18, "銀の匙": -16, "朝のスープ": -17, "五つめの皿": -15, "朝": -17}, hall={"*": -25, "銀の匙": -19, "朝のスープ": -20, "五つめの皿": -19, "朝": -20})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
if __name__ == "__main__": D = doses(); print("ミ♭の拍", {n: (D[n], DOSE.get(n)) for n in D}) if len(sys.argv) < 2 or sys.argv[1] in ("doses", "count") else None
songrun.main(globals())
