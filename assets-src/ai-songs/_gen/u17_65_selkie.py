#!/usr/bin/env python3
# U17-65「セルキー」（仮）— 重音テト（クリア）の、ケルト・ロック。陸は4分の4、海は8分の12（1拍の長さは、ずっと同じ108）。ト調のドリア〜変ロ長調。126小節・約4分45秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」の5曲め（題材・ジャンル・歌詞は、こちらで決めた）
# 物語: 北の海の古い言い伝え（毛皮をぬいで人になる、あざらしの民）をもとにした、子どもの側の話。母さんは、知らない言葉の子守歌をくれた。屋根うらの、鍵のかかった箱。嵐の夜、鍵がはずれて、銀いろの毛皮を見つける。
#   窓のくもりに書いた子守歌を、外から見たら、読めた。渡せば、母さんはいなくなる。それでも、砂の上を走って、肩にかけた。つぎの朝、窓の外がわに、新しい文字がある。 曲名の言葉も「あざらし」も、歌わない。
# この曲だけのもの:
#   ① 子守歌「るえか にみう るえあ かつい」は、うしろから読むと「いつか あえる うみに かえる」。サビは、その言葉で、旋律も、うしろから前へ歌う（音の高さも、12こぜんぶ逆の順）
#   ② 前からの子守歌と、うしろからのサビは、同時に歌うと、どの音も合う（ぜんぶ3度・4度・5度）。最後のサビで、母さんは海で子守歌を、子どもは陸でサビを、いっしょに歌う
#   ③ 陸（1拍を4つに割る）と、海（3つに割る）が入れかわる。拍の速さは変わらない
# 使わないもの: フィドル・笛・ハープ・アコーディオン・バンジョー・オーケストラの楽器・クラップ・上がっていく効果音・ギターのビブラート（ケルトの旋律は、2本のギターで弾く）
# 使い方: python3 u17_65_selkie.py sing [voc・mo・voc2] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
TITLE = "セルキー（仮）"; BPM = 108
SC = [("子守歌", 8), ("陸", 16), ("海", 8), ("鍵", 12), ("窓", 6), ("かえる1", 16), ("リール", 8), ("砂浜", 12), ("水ぎわ", 8), ("朝", 8), ("かえる2", 16), ("ゆっくり", 4), ("沖", 4)]
KIND = {"子守歌": "intro", "陸": "verse", "海": "pre", "鍵": "verse", "窓": "bridge", "かえる1": "chorus", "リール": "solo", "砂浜": "bridge", "水ぎわ": "solo", "朝": "bridge", "かえる2": "chorus", "ゆっくり": "chorus", "沖": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song65", seed=65, tail=5.5); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z
for n, p in dict(dr=6, rk=2, fl=10, bs=31, bc=22, sub=36, st=55, tw=59, fg=56, cr=45, wl=135, t1=49, t2=48, org=76, dp=85, air=84, pno=62, be=113, gl=140, mel=88).items(): s.use(n, p)
HK = ["Gm7 Bb", "Gm7 F"]; CHO = HK + ["Ebadd9", "F", "Gm7 Bb", "C F", "Ebadd9", "Dm7 Gm7", "F/A Bb", "Gm7 C", "Ebadd9 Bb", "F", "Gm7 Bb", "C F", "Ebadd9 F", "Gm7"]
k.chords({"子守歌": "G5|G5|G5|G5|Gm7|Bb|Gm7|F", "陸": "Gm7|C|Bb|F|Gm7|C|Ebadd9|F|Gm7|F/A|Bb|C|Ebadd9|Dm7|C|F", "海": "Gm7 Bb|Gm7 F|Gm7 Bb|C F|Ebadd9 Bb|Gm7 F|Ebadd9 Bb|C F",
          "鍵": "Gm7|F|Ebadd9|Bb|Gm7|F|Ebadd9|C|Gm7|Dm7|Ebadd9|F", "窓": "Ebadd9|F|Gm7|C|F|F", "かえる1": CHO, "リール": "Gm7|F|Gm7|F Gm7|Bb|F|Bb F|Gm7", "砂浜": "Ebadd9|Bb|C|Gm7|Ebadd9|Bb|F|Gm7|Ebadd9|Dm7|C|F", "水ぎわ": "Gm7|Bb|Ebadd9|F|Gm7|Bb|C|F",
          "朝": "Gm7|C|Bb|F|Ebadd9|Bb|C|F", "かえる2": CHO, "ゆっくり": "Gm7|Ebadd9|Bb|F", "沖": "Gm7|G5|G5|G5"})
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
T = 1 / 3
# ============ 歌（t＝1拍の3分の1。助詞の「は」は「わ」） ============
HOOK = "G4い2t A4つ1t C5か3t D5あ2t C5え1t Bb4る3t | G4う2t F4み1t Bb4に3t G4か2t C5え1t D5る3t"                    # うしろから読んだ子守歌
LUL = "D5る2t C5え1t G4か3t Bb4に2t F4み1t G4う3t | Bb4る2t C5え1t D5あ3t C5か2t A4つ1t G4い3t"                       # 母さんの子守歌
LUS = "D5る4t C5え2t G4か5t r1t | Bb4に4t F4み2t G4う5t r1t | Bb4る4t C5え2t D5あ5t r1t | C5か4t A4つ2t G4い5t r1t"      # ゆっくり
HOS = "G4い4t A4つ2t C5か5t r1t | D5あ4t C5え2t Bb4る5t r1t | G4う4t F4み2t Bb4に5t r1t | G4か4t C5え2t D5る6t"
SING = {
    "陸": "r0.5 D4か0.25 D4あ0.25 F4さ0.25 F4ん0.25 G4わ0.5 r0.25 Bb4い0.25 A4つ0.25 G4も0.75 r0.5 | r0.5 F4う0.25 G4み0.25 F4を0.5 D4み0.5 F4て0.25 G4い0.25 G4た1 r0.5 | r0.5 D4ま0.25 D4ど0.25 F4の0.5 r0.5 A4し0.5 G4お0.25 F4を0.25 r1 | r0.5 F4ふ0.25 G4き0.25 Bb4な0.5 A4が0.5 F4ら1 r1 | r0.5 D4と0.25 D4お0.25 F4さ0.25 F4ん0.25 G4が0.5 r0.5 Bb4か0.5 C5ぎ0.25 Bb4を0.25 r0.5 | r0.5 A4か0.25 Bb4け0.25 A4た0.5 r0.25 G4は0.25 F4こ0.5 G4が1 r0.5 | r0.5 D4や0.25 F4ね0.25 G4う0.25 F4ら0.25 G4で0.5 r0.5 Bb4と0.25 C5き0.25 Bb4ど0.25 G4き0.25 r0.5 | r0.5 A4な0.5 C5い0.5 A4た1.5 r1 | r0.5 D5ふ0.25 C5ゆ0.25 Bb4の0.5 r0.25 Bb4よ0.25 C5る0.5 Bb4に0.5 G4わ0.5 r0.5 | r0.5 A4う0.25 Bb4た0.25 C5を0.5 r0.5 A4く0.5 G4れ0.5 F4た0.5 r0.5 | r0.5 F4だ0.25 G4れ0.25 Bb4も0.5 r0.5 C5し0.25 Bb4ら0.25 A4な0.5 G4い0.5 r0.5 | r0.5 G4く0.25 A4に0.25 Bb4の0.5 D5こ0.5 C5と0.25 Bb4ば0.25 G4で1 r0.5 | r0.5 D5わ0.25 C5た0.25 D5し0.5 Bb4わ0.5 r0.5 C5ま0.5 D5ね0.25 C5て0.25 r0.5 | r0.5 A4ね0.5 C5む0.25 C5る0.25 A4だ0.5 F4け0.5 G4で1 r0.5 | r0.5 Bb4い0.25 A4み0.25 G4を0.5 r0.5 F4き0.25 G4い0.25 Bb4た0.5 r1 | r0.5 A4こ0.25 Bb4と0.25 A4わ0.5 F4な0.5 D4く0.5 F4て0.75 r0.75",
    "海": "r4 | r4 | r4 | r4 | " + LUL + " | " + LUL,
    "鍵": "r0.5 G4あ0.25 G4ら0.25 Bb4し0.25 Bb4の0.25 A4よ0.5 G4る0.5 F4に0.5 r1 | r0.5 F4か0.5 A4ぎ0.25 A4が0.25 C5は0.5 Bb4ず0.5 A4れ0.5 F4た0.5 r0.5 | r0.5 G4ぎ0.25 G4ん0.25 Bb4い0.25 Bb4ろ0.25 C5の0.5 D5よ0.5 C5る0.25 Bb4が0.75 r0.5 | r0.25 D5た0.5 C5た0.25 Bb4ま0.5 A4れ0.5 F4て0.5 G4い0.25 F4た0.75 r0.5 | r0.5 G4ふ0.25 Bb4れ0.25 A4る0.25 G4と0.25 r0.5 D5ぬ0.5 C5れ0.5 Bb4て0.5 r0.5 | r0.5 A4あ0.25 A4た0.25 C5た0.5 A4か0.5 G4く0.5 F4て1 r0.5 | r0.25 G4か0.25 G4あ0.5 Bb4さ0.25 Bb4ん0.25 C5の1 r1.5 | r0.5 E5に0.5 D5お0.25 C5い0.25 G4が0.5 A4し0.5 G4た1 r0.5 | r0.5 D5い0.25 C5き0.25 D5を0.5 r0.5 Bb4と0.5 C5め0.25 Bb4て0.75 r0.5 | r0.5 A4は0.25 C5こ0.25 A4を0.5 r0.5 F4と0.5 G4じ0.25 A4た0.75 r0.5 | r0.5 G4ま0.25 Bb4ど0.25 G4に0.5 r0.25 Bb4し0.25 C5ら0.5 D5な0.5 Bb4い0.5 r0.5 | r0.5 C5じ0.5 D5が0.5 C5ひ0.5 A4か0.5 C5る1 r0.5",
    "窓": "r1 G4ゆ0.5 G4う0.5 Bb4べ0.5 A4く0.5 G4も0.25 F4り0.25 G4に0.5 | r1 A4か0.5 C5い0.5 A4た0.5 r0.5 G4う0.25 F4た0.25 G4を0.5 | r1 D5そ0.5 C5と0.5 Bb4か0.5 C5ら1 r0.5 | r0.5 G4み0.5 A4た0.5 C5ら1 r1.5 | r1 A4よ0.5 C5め1 A4た1.5 | r4",
    "かえる1": HOOK + " | r2t D4か1t F4あ1t G4さ1t G4ん1t r1t Bb4あ1t A4れ1t G4わ2t r1t | r1t F4さ1t G4よ1t A4な2t C5ら1t Bb4の1t A4う1t F4た2t r2t | " + HOOK + " | r2t D4わ1t F4た1t G4し1t G4に1t r1t Bb4お1t C5し1t Bb4え1t G4て1t r1t | r1t A4く1t C5れ1t C5た2t r1t A4う1t G4た3t r2t | " + HOOK + " | r1t D5な2t C5み1t Bb4の1t r1t G4む1t A4こ1t Bb4う1t C5で2t r1t | r1t C5よ1t C5ん1t D5で2t C5い1t A4た1t Bb4ん1t A4だ3t r1t | " + HOOK + " | r2t D5わ1t C5た1t D5し1t Bb4わ1t r1t C5な1t D5に1t F5も2t r1t | r1t D5し1t C5ら1t Bb4な2t A4い1t G4ま1t A4ま1t G4で3t r1t",
    "砂浜": "r0.5 G4こ0.5 Bb4れ0.5 G4を0.5 r0.5 Bb4わ0.25 C5た0.25 D5せ0.5 Bb4ば0.5 | r0.5 D5あ0.5 C5な0.25 Bb4た0.25 F4わ0.5 r0.5 G4き0.5 Bb4え0.5 F4る0.5 | r0.5 G4わ0.5 C5か0.25 C5る0.25 D5の0.25 C5に0.25 r0.5 E5な0.5 D5ぜ0.5 C5か0.5 | r0.5 Bb4は0.5 D5こ0.5 Bb4を0.5 r0.5 G4だ0.5 A4い0.5 G4て0.5 | r0.5 G4す0.25 G4な0.25 Bb4の0.5 r0.25 Bb4う0.25 C5え0.5 D5を1 r0.5 | r0.5 D5は0.25 C5だ0.25 Bb4し0.5 F4で0.5 r0.25 G4は0.25 Bb4し0.5 C5る0.5 r0.5 | r0.5 C5さ0.5 C5む0.5 D5い0.5 C5で0.25 A4しょ0.5 G4う0.25 A4と0.5 r0.5 | r0.5 Bb4か0.5 D5た0.5 C5に0.5 r0.5 Bb4か0.5 A4け0.5 G4た0.5 | r0.5 D5か0.25 D5あ0.25 D5さ0.25 D5ん0.25 Bb4わ0.5 r0.5 C5は0.5 D5じ0.25 C5め0.25 Bb4て0.5 | r0.5 A4わ0.5 C5ら1 A4う1.5 r0.5 | r0.5 G4ち0.25 G4い0.25 A4さ0.25 A4な0.25 C5こ0.5 D5え0.5 C5で0.5 r1 | r0.5 A4あ0.5 C5り0.5 C5が0.5 D5と0.5 C5う1 r0.5",
    "朝": "r0.5 D4と0.25 D4お0.25 F4さ0.25 F4ん0.25 G4わ0.5 r0.5 Bb4な0.5 A4に0.5 G4も0.5 | r0.5 G4い0.5 A4わ0.5 C5な0.5 A4い0.5 G4で0.5 r1 | r0.5 D4き0.25 F4れ0.25 G4い0.25 F4な0.25 r0.5 Bb4ま0.5 A4ど0.5 G4を1 | r0.5 F4み0.5 A4て0.5 G4い0.5 F4た1 r1 | r0.5 G4だ0.25 Bb4れ0.25 G4の0.5 r0.5 Bb4ゆ0.5 C5び0.25 C5だ0.25 D5ろ0.5 Bb4う0.5 | r0.5 D5そ0.5 C5と0.5 Bb4が0.5 C5わ0.5 Bb4に1 r0.5 | r0.5 G4あ0.25 G4た0.25 C5ら0.5 C5し0.5 D5い0.5 r1.5 | r0.5 C5う0.5 D5た0.5 C5が0.5 r0.25 A4ひ0.25 C5か0.5 F5る1",
    "かえる2": HOOK + " | r2t D4か1t F4あ1t G4さ1t G4ん1t r1t Bb4き1t C5こ1t Bb4え1t G4る1t r1t | r1t F4わ1t G4た1t A4し2t A4の1t C5う2t A4た3t r1t | " + HOOK + " | r1t D4さ2t F4か1t G4さ1t G4ま1t Bb4の1t r1t C5せ1t Bb4か1t G4い1t r1t | r1t A4ま1t A4ん1t C5な2t C5か1t A4で4t r2t | " + HOOK + " | r1t D5な2t C5み1t Bb4の1t r1t G4む1t A4こ1t Bb4う1t C5で2t r1t | r1t C5う1t C5た1t D5い2t C5か1t A4え1t C5す1t A4よ3t r1t | " + HOOK + " | r2t D5も1t C5う1t D5わ1t C5か1t Bb4る1t r1t D5よ1t F5る2t r1t | r1t D5も1t C5さ1t Bb4む1t A4く1t r1t G4な2t A4い1t G4よ3t",
    "ゆっくり": HOS}
MO = {"子守歌": LUS + " | " + LUS, "海": LUL + " | " + LUL + " | r4 | r4 | r4 | r4", "かえる2": " | ".join([LUL, "r4 | r4"] * 4), "ゆっくり": LUS, "沖": "Bb4る4t C5え2t D5あ5t r1t | C5か4t A4つ2t G4い6t | r4 | r4"}
NOTES, MN = k.sung(SING), k.sung(MO); k.lead(NOTES + MN)
# たしかめ: サビは、子守歌を、言葉も高さも、うしろから前へ並べたもの。重ねると、ぜんぶ3度・4度・5度
_h = [re.match(r"([A-G]b?\d)([ぁ-ん])", w).groups() for w in HOOK.replace("|", "").split()]; _l = [re.match(r"([A-G]b?\d)([ぁ-ん])", w).groups() for w in LUL.replace("|", "").split()]; assert _h == _l[::-1]; assert all(abs(n2m(a[0]) - n2m(b[0])) in (3, 4, 5, 7) for a, b in zip(_h, _l))
# ============ 1. 子守歌（母さんの声と、低い音だけ → ギターが1本） ============
B = AT["子守歌"]; fg = s.gtr("fg", 651); st = s.gtr("st", 652); tw = s.gtr("tw", 653); cr = s.gtr("cr", 654); wl = s.gtr("wl", 655); t1, t2 = s.gtr("t1", 656), s.gtr("t2", 657)
s.add("dp", B * 4, 31.5, n2m("G2"), 70); s.add("dp", B * 4, 31.5, n2m("D3"), 64); s.add("org", B * 4 + 16, 15.6, n2m("G3"), 50); s.add("org", B * 4 + 16, 15.6, n2m("D4"), 46)
def rock6(g, b, v=84, sh=None, pos=2, pat=((0, 0, 8), (2, 2, -8), (3, 1, 0), (5, 3, -6), (6, 0, 4), (8, 2, -8), (9, 3, 2), (11, 1, -10))):
    """ゆれる8分の12の、指弾き（低い音を小節の頭とまん中に）"""
    q = k.cs(b)
    for i, j, a in pat:
        c = q[min(len(q) - 1, i * len(q) // 12)]; f = g.fr(sh or k.shape(c, pos=pos)); on = sorted(f, reverse=True); up = on[-4:]; x = on[0] if j == 0 else up[min(j - 1 + (len(up) - 3), len(up) - 1)]; end = (i * len(q) // 12 + 1) * 4 / len(q); g.note(b * 4 + i * T, min(1.9 if j == 0 else 1.2, end - i * T + .06), x, f[x], v + a)
for i in range(4, 8): rock6(fg, B + i, 78 + i)
# ============ 2. 陸（かき鳴らすアコギと、手でたたくような低い太鼓） ============
B = AT["陸"]; STR = ("D..uD.uDx.uDuDu.", "D..uD.uD..uDu.uD", "D.uDx.uDD..uDuDu", "D..uDu.D.uD.uDuD")
for i in range(16):
    b = B + i; full = i >= 8; k.strum(st, b, STR[i % 4], 84 + i * .6, pos=3, sp=.012); s.dr("dr", b, v=.72 + i * .012, T4=("o..x..x.o..x..x.", "o..x..x.o.x.x.xx")[i % 2], T3=("....x.......x...", "....x.......x...")[i % 2], P="....x.......x...")
    if i >= 2: k.bl("bs", b, ("r-----r-5---r-i-", "r-----r-R---5-i-")[i % 2], 92 + i * .6)
    if full: dr("dr", b, v=.86, K=("o.....o...o.....", "o.....o.o.......")[i % 2], S=("....o..-....o...", "....o..-..-.o...")[i % 2], H="x.-.x.-.x.-.x.-."); k.comp("org", b, "O_______________", v=56 + i, n=3, lo=55, hi=70); rock4 = k.strum(tw, b, "D.......D...D...", 74, pos=5, sp=.018)
for i, t in ((3, "r:2.5 D5:.5 C5:.5 Bb4:.5"), (7, "r:3 F4:.25 A4:.25 C5:.25 A4:.25")): [t1.note((B + i) * 4 + q, d * .95, *(lambda p: min(((x, p - GT.TU[x]) for x in (1, 2, 3) if 2 <= p - GT.TU[x] <= 14), key=lambda y: abs(y[1] - 6)))(n2m(n)), 80) for q, d, n in (lambda L: [(sum(x[1] for x in L[:j]), L[j][1], L[j][0]) for j in range(len(L)) if L[j][0] != "r"])([(w.split(":")[0], float(w.split(":")[1])) for w in t.split()])]
dr("dr", B + 15, S="........o.o.oooo", T4="..............oo", v=.8)
# ============ 3. 海（1拍が、3つに割れる） ============
B = AT["海"]
R12 = [dict(K="o....xo....x", S="...o.....o..", H="x-xx-xx-xx-x"), dict(K="o....xo..o..", S="...o.....o.-", H="x-xx-xx-xx-x")]
for i in range(8):
    b = B + i; rock6(fg, b, 80 + i); i >= 2 and k.bl("bs", b, ("r-..5-R-..i-", "r-.r5-R-.5i-")[i % 2], 90 + i); k.comp("dp", b, "O_____O_____", v=62 + i, n=3, lo=52, hi=69)
    if i >= 2: dr("dr", b, v=.62 + i * .035, T4="o..x..o..x.x", T3="...x.....x..") if i < 4 else dr("dr", b, v=.70 + i * .03, **R12[i % 2])
    if i >= 4: k.strum(tw, b, "D.......D.......", 78 + i, pos=3, sp=.02)
dr("dr", B + 7, S="......o.oooo", T4="..........oo", v=.82)
# ============ 4. 鍵（嵐の夜） ============
B = AT["鍵"]
for i in range(12):
    b = B + i; k.strum(st, b, ("D.x.D.x.D.xuD.x.", "D.x.D.xuD.x.DuDu")[i % 2] if i < 8 else STR[i % 4], 86 + i, pos=3, sp=.010); k.strum(cr, b, "D...............", 78 + i * 1.6, pos=1, strings=(6, 5, 4, 3), need=3) if i >= 2 else None; k.bl("bc", b, ("r-r-r-r-r-r-r-i-", "r-r-r-r-R-r-5-i-")[i % 2], 92 + i)
    dr("dr", b, v=.86 + i * .012, K=("o.....o.o.....o.", "o..o....o.o.....")[i % 2], S="....o.......o..." if i % 4 != 3 else "....o..-..o.o.oo", T4=("..x...x...x...x.", "..x...x...x..x.x")[i % 2], RD="x...x...x...x..." if i >= 8 else "................", **({"C1": "o..............."} if i in (0, 8) else {})); k.comp("org", b, "O_______________", v=60 + i * 1.5, n=3, lo=53, hi=69)
k.quiet(FIN("鍵") - .5, FIN("鍵"), keep=())
# ============ 5. 窓（音が、ほとんどなくなる） ============
B = AT["窓"]
for i in range(6):
    b = B + i; k.comp("air", b, "O_______________", v=66, n=3, lo=58, hi=74); s.add("sub", b * 4, 3.9, k.rt(k.ch(b), 28) + (12 if k.rt(k.ch(b), 28) < 31 else 0), 70 + i); i < 5 and s.add("be", b * 4 + (0 if i % 2 == 0 else 2), 2.5, n2m(("G5", "A5", "D6", "C6", "F5")[i]), 78)
    if i < 5: f = fg.fr(k.shape(k.ch(b), pos=4)); on = sorted(f, reverse=True); [fg.note(b * 4 + t, 3.6 - t, on[min(j, len(on) - 1)], f[on[min(j, len(on) - 1)]], v) for t, j, v in ((0, 0, 82), (.5, 2, 70), (1.5, 3, 76), (3, 1, 66))]
s.dr("rk", B + 5, S="........o..o..oo", T4="..........o..o.o", K="........o...o...", v=.94); k.cut("air", (B + 5) * 4 + 1.9, FIN("窓"))
# ============ 6・11. かえる（サビ） ============
C12 = [dict(K="o....oo..o.o", S="...o.....o..", RD="o-xo-xo-xo-x"), dict(K="o..o..o....o", S="...o....-o..", RD="o-xo-xo-xo-x"), dict(K="o....oo..o..", S="...o.....o.-", RD="o-xo-xo-xo-x"), dict(K="o.oo..o..o.o", S="...o.....o..", RD="o-xo-xo-xoxo")]
def strum12(g, b, pat, v, pos=3, **o):
    """8分の12のかき鳴らし（12こ）"""
    q = k.cs(b); I = [i for i, c in enumerate(pat) if c != "."]
    for n, i in enumerate(I): c = q[min(len(q) - 1, i * len(q) // 12)]; e = I[n + 1] if n + 1 < len(I) else 12; g.strum(b * 4 + i * T, (e - i) * T * .96, k.shape(c, pos, **o), "D" if pat[i] in "Dd" else "U", v + (8 if pat[i] in "DU" else -8), .013)
def sea(B, n, lv=0, lead=True):
    for i in range(n):
        b = B + i; v = lv * 4; hk = i % 4 < 2; dr("rk", b, v=.98 + lv * .03, **C12[i % 4], **({"C1": "o..........."} if i % 8 == 0 else {"C2": "o..........."} if i % 8 == 4 else {})); k.bl("bc", b, ("r-.r.rR-.5.i", "r-.r5.R-.r.i", "r-.r.r5-.R.i", "r-.r.rR-5.i-")[i % 4], 106 + v)
        strum12(tw, b, ("D.dD.uD.dD.u", "D.dD.uD.uDdu")[i % 2], 88 + v); strum12(st, b, ("D..D..D..D.u", "D.uD..D.uD..")[i % 2], 82 + v); q = k.cs(b)
        for j, c in enumerate(q): wl.strum(b * 4 + j * 4 / len(q), 4 / len(q) * .97, k.shape(c, 3, strings=(6, 5, 4, 3, 2), need=4), "D", 98 + v, .010)
        k.comp("org", b, "O_____O_____", v=78 + v, n=4, lo=55, hi=74); k.comp("gl", b, "O_____O_____", v=80 + v, n=3, lo=60, hi=78); k.comp("pno", b, "O_____O_____" if hk else "O..o..O..o.o", v=88 + v, n=4, lo=57, hi=75); [s.add("pno", b * 4 + j * 4 / len(q), 4 / len(q) * .95, k.rt(c, 31), 92 + v) for j, c in enumerate(q)]
def tl(g, beat, txt, v=96, dn=0, sl=0):
    """リードの旋律。dn＝ト調のドリアの中で、何段下を弾くか"""
    SCL = [0, 2, 3, 5, 7, 9, 10]; t = 0.0
    for w in txt.replace("|", " ").split():
        n, L = w.split(":"); d = float(L[:-1]) * T if L.endswith("t") else float(L)
        if n != "r":
            p = n2m(n); i = SCL.index((p - 7) % 12) - dn; base = p - (SCL[(i + dn) % 7]); p0 = p; p = p - ((SCL[i + dn] - SCL[i]) if i >= 0 else (SCL[i + dn] - SCL[i % 7] + 12)) if dn else p; P_ = pcs(k.at(beat + t)); p = next((x for x in range(p0 - 3, p0 - 10, -1) if x % 12 in P_), p) if dn and d > .6 else p
            C = [(x, p - GT.TU[x]) for x in (1, 2, 3, 4) if 2 <= p - GT.TU[x] <= 15]; x, f = min(C, key=lambda y: abs(y[1] - 7) + (y[0] == 4)); g.note(beat + t, d * .97, x, f, v + (4 if (t % 1) < .01 else -2), sl if d >= 1 else 0, .06 if sl and d >= 1 else 0)
        t += d
    return t
B = AT["かえる1"]; sea(B, 16)
for i, t in ((3, "r:8t D5:1t C5:1t Bb4:1t A4:1t"), (7, "r:7t G4:1t Bb4:1t C5:1t D5:2t"), (11, "r:9t F5:1t D5:1t C5:1t"), (15, "G4:3t r:3t D5:2t C5:1t Bb4:1t A4:1t F4:1t")): tl(t1, (B + i) * 4, t, 92); tl(t2, (B + i) * 4, t, 86, dn=2)
s.dr("rk", B + 7, S="......o.oooo", T4="..........oo", v=.92); s.dr("rk", B + 15, S="...o.oo.oooo", T3="......o.o...", v=.95)
# ============ 7. リール（陸の踊り。2本のギターで） ============
B = AT["リール"]; RE = ["G4:.5 Bb4:.25 A4:.25 G4:.25 F4:.25 D4:.25 F4:.25 G4:.5 G4:.25 A4:.25 Bb4:.5 C5:.5", "D5:.5 C5:.25 Bb4:.25 C5:.25 A4:.25 F4:.25 A4:.25 C5:.5 C5:.25 Bb4:.25 A4:.5 F4:.5", "G4:.5 Bb4:.25 A4:.25 G4:.25 F4:.25 D4:.25 F4:.25 G4:.5 A4:.25 Bb4:.25 C5:.5 D5:.5", "F5:.5 D5:.25 C5:.25 Bb4:.25 A4:.25 C5:.25 A4:.25 G4:1 r:.5 D4:.25 F4:.25",
    "Bb4:.25 D5:.25 F5:.5 D5:.25 Bb4:.25 D5:.5 C5:.25 A4:.25 F4:.5 A4:.5 C5:.5", "Bb4:.25 D5:.25 F5:.5 G5:.25 F5:.25 D5:.5 C5:.5 Bb4:.25 A4:.25 G4:.5 F4:.5", "Bb4:.25 D5:.25 F5:.5 D5:.25 Bb4:.25 D5:.5 C5:.25 A4:.25 F4:.5 A4:.5 C5:.5", "G4:.5 A4:.25 Bb4:.25 C5:.25 D5:.25 C5:.25 A4:.25 G4:.5 G4:.5 G4:1"]
for i in range(8):
    b = B + i; assert abs(tl(t1, b * 4, RE[i], 100) - 4) < 1e-6; i in (2, 3, 4, 5, 6, 7) and tl(t2, b * 4, RE[i], 94, dn=2); dr("rk", b, v=.98, K=("o...o...o...o...", "o...o..oo...o...")[i % 2], S=("..x...x...x...x.", "..x...x...x..xx.")[i % 2] if i < 4 else "....o..-....o..-", RD="o...o...o...o..." if i < 4 else "x.x.x.x.x.x.x.x.", **({"C1": "o..............."} if i in (0, 4) else {})); k.bl("bc", b, ("r-..r-.rR-..5-i-", "r-..r-.r5-..R-i-")[i % 2], 104); k.strum(st, b, STR[i % 4], 92, pos=3, sp=.010); k.strum(cr, b, "D.....D...D.....", 94, pos=1, strings=(6, 5, 4, 3), need=3) if len(k.cs(b)) == 1 else k.strum(cr, b, "D.....D.D...D...", 94, pos=1, strings=(6, 5, 4, 3), need=3)
dr("rk", B + 7, S="........o.o.....", v=.9); k.quiet(FIN("リール") - 1, FIN("リール"), keep=())
# ============ 8. 砂浜（ひとつずつ、足あとがふえるように） ============
B = AT["砂浜"]
for i in range(12):
    b = B + i; c = k.ch(b); f = fg.fr(k.shape(c, pos=3)); on = sorted(f, reverse=True); up = on[-4:]; [fg.note(b * 4 + t, min(1.8, 3.95 - t), on[0] if j < 0 else up[j % len(up)], f[on[0] if j < 0 else up[j % len(up)]], v + i) for t, j, v in ((0, -1, 84), (.5, 1, 68), (1, 2, 74), (1.75, 3, 80), (2.25, 1, 66), (2.75, 2, 72), (3.5, 0, 68))]; k.comp("dp", b, "O_______________", v=58 + i * 2, n=3, lo=52, hi=69)
    if i >= 4: k.bl("bs", b, "r-------r---5---", 80 + i * 2); dr("dr", b, v=.5 + i * .035, T4="o.......o......." if i < 8 else "o...o...o...o.x.", T3="....x.......x..." if i >= 6 else "................"); s.add("pno", b * 4, 3.8, k.rt(c, 31) + 12, 70 + i * 2); [s.add("pno", b * 4 + t, 1.8, p, 64 + i * 2) for t, p in zip((1, 2.5), k.voice(c, "pn", 62, 77, 2))]
    if i >= 8: k.strum(st, b, "D...D...D..uD.uD", 76 + (i - 8) * 4, pos=3, sp=.016); k.comp("org", b, "O_______________", v=64 + i * 2, n=3, lo=55, hi=71)
dr("dr", B + 11, S="....o...o.o.oooo", v=.82)
# ============ 9. 水ぎわ（大きな波。子守歌を、2本のギターが、ゆっくり） ============
B = AT["水ぎわ"]; WV = ["D5:4t C5:2t G4:6t", "Bb4:4t F4:2t G4:6t", "Bb4:4t C5:2t D5:6t", "C5:4t A4:2t G4:4t A4:1t Bb4:1t", "D5:4t F5:2t G4:3t Bb4:1t C5:1t D5:1t", "F5:4t D5:2t Bb4:4t C5:1t D5:1t", "E5:4t D5:2t C5:4t G4:1t A4:1t", "C5:4t A4:2t F4:6t"]
sea(B, 8, 1)
for i in range(8): tl(t1, (B + i) * 4, WV[i], 104, sl=1); tl(t2, (B + i) * 4, WV[i], 97, dn=2 if i not in (6,) else 0, sl=1); s.dr("rk", B + i, T4="..o..o..o..o", v=.6)
s.dr("rk", B + 7, S="...o..o.oooo", T4="........o.oo", v=.95); k.quiet(FIN("水ぎわ") - .7, FIN("水ぎわ"), keep=())
# ============ 10. 朝 ============
B = AT["朝"]
for i in range(8):
    b = B + i; c = k.ch(b); f = fg.fr(k.shape(c, pos=3)); on = sorted(f, reverse=True); up = on[-4:]; [fg.note(b * 4 + t, min(2.4, 3.95 - t), on[0] if j < 0 else up[j % len(up)], f[on[0] if j < 0 else up[j % len(up)]], v + i) for t, j, v in ((0, -1, 80), (.75, 2, 66), (1.5, 1, 70), (2.5, 3, 76), (3.25, 1, 64))]; i >= 4 and k.comp("dp", b, "O_______________", v=54 + i * 2, n=2, lo=53, hi=67); i >= 4 and s.add("be", b * 4, 2.5, n2m(("G5", "F5", "C6", "A5")[i - 4]), 72)
s.dr("rk", B + 7, S="............o.oo", T4="..............oo", v=.86)
# ============ 11. かえる2（母さんは子守歌を、わたしはサビを、同時に） ============
B = AT["かえる2"]; sea(B, 16, 2)
for i, t in ((3, "r:8t D5:1t C5:1t Bb4:1t A4:1t"), (7, "r:7t G4:1t Bb4:1t C5:1t D5:2t"), (11, "r:9t F5:1t D5:1t C5:1t")): tl(t1, (B + i) * 4, t, 96); tl(t2, (B + i) * 4, t, 90, dn=2)
s.dr("rk", B + 7, S="......o.oooo", T4="..........oo", v=.94); s.dr("rk", B + 15, S="...o..oooooo", T3="......o.o...", v=.98)
B = AT["ゆっくり"]
for i in range(4):
    b = B + i; c = k.ch(b); dr("rk", b, v=1.04, K="o.....o..o..", S="......o.....", RB="o..o..o..o..", T4=".........o.o", **({"C1": "o..........."} if i % 2 == 0 else {"C2": "o..........."})); wl.strum(b * 4, 3.9, k.shape(c, 3, strings=(6, 5, 4, 3, 2), need=4), "D", 108, .012); strum12(tw, b, "D..D..D..D.u", 96); strum12(st, b, "D..D..D..D..", 90); s.add("bc", b * 4, 3.8, k.rt(c), 114); [k.comp(x, b, "O___________", v=v, n=4, lo=55, hi=75) for x, v in (("org", 92), ("gl", 90), ("pno", 100))]; s.add("pno", b * 4, 3.8, k.rt(c, 31), 104)
s.dr("rk", B + 3, S="......o.oooo", T4="..........oo", v=.96)
# ============ 12. 沖 ============
B = AT["沖"]; q = B * 4; [s.hit("rk", q, x, v) for x, v in (("K", 112), ("C1", 104))]; wl.strum(q, 5.0, "3-5-5-3-3-3", "D", 96, .02); s.add("bc", q, 6.0, 31, 100); s.add("dp", q, 15.5, n2m("G2"), 70); s.add("dp", q, 15.5, n2m("D3"), 64); fg.strum(q, 7.5, "3-5-5-x-3-3", "D", 84, .04); fg.strum(q + 8, 7.5, "3-5-5-x-3-3", "D", 66, .06); s.add("be", q + 8, 4, n2m("G5"), 66)
VX = k.vox(); VX.N["voc"] = NOTES; VX.N["mo"] = MN; PCS = lambda b, d=0: pcs(k.at(b))
VX.N["voc2"] = sorted([e for a, e_ in ((2, 4), (6, 8), (10, 12), (14, 16)) for n in ("かえる1", "かえる2") for e in VX.under(NOTES, PCS, *z(n, a, e_))] + VX.under(NOTES, PCS, *z("かえる1", 8, 10)) + VX.under(NOTES, PCS, *z("かえる1", 12, 14)) + VX.under(NOTES, PCS, *z("砂浜", 8, 12)))
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); K = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if K == "chorus": return ("!" if x["head"] or L >= .6 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .6 else "") + ("~" if L >= .95 else "")
    if K == "bridge": return ("?" if L <= .25 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .45 else "") + ("~" if L >= 1 else "")
    return "!" if x["head"] else "?" if L <= .25 and q % 1 > .01 else "~" if L >= 1.4 else ""
def sing(only=()):
    W = lambda n: not only or n in only
    if W("voc"): VX.sing("voc", NOTES, "clear", tune, {"verse": 7, "chorus": 18, "pre": 12, "bridge": 13, "outro": 14}, k.dyn({"陸": (-.14, .06), "海": (-.1, .08), "鍵": (0, .16), "窓": (-.28, -.2), "かえる1": (.12, .22), "砂浜": (-.2, .12), "朝": (-.26, -.1), "かえる2": (.2, .3), "ゆっくり": (.34, .36)}), more=dict(consonant=2.0))
    if W("mo"): VX.sing("mo", MN, "clear", lambda x: "~" if x["len"] >= .95 else "", {"intro": 16, "pre": 14, "chorus": 14, "outro": 18}, [], human=.4, more=SV_(.4, .93, 1.4))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "clear", lambda x: "", {"chorus": 9, "bridge": 6}, [], human=.3, more=SV_(.45, 1.04))
k.melodize([e for e in NOTES] + [e for e in MN if k.where(e[0])[0] in ("子守歌", "海", "沖")])
# ============ 混ぜる ============
LOUD = {"子守歌": -16.6, "陸": -14.6, "海": -14.8, "鍵": -13.2, "窓": -17, "かえる1": -12.1, "リール": -12.4, "砂浜": -15.4, "水ぎわ": -11.8, "朝": -16.4, "かえる2": -11.4, "ゆっくり": -11.4, "沖": -17}
KTGT = [-6, 0, -2, -5, -6, -7.6, -9.4, -13.4, -19]; KICKS = ("rk", "dr"); BASSES = ("bc", "bs"); LEADS = {"*": ["mel"]}; SKIP = ("mel", "be"); FADE = 3.5; RAMP = .04; LUFS = -13.4; DESC = "仮（重音テトのケルト・ロック。子守歌を、うしろから読む話）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc+mo", f, 1.5, a)) if vocal else {}
    C = {
        "dr": d(lv=-18.5, peak=15, rm=-21, pl=-26), "rk": d(lv=-17.2, peak=15, rm=-24, pl=-28), "fl": d(lv=-24), "bs": d(lv=-18.5, eq=[H(36), ("pk", 240, -1.5, 1), ("pk", 850, 1.5, .8)], comp=(3, 2.2, 16, 140), peak=14, duck=1, rm=-26), "bc": d(lv=-17.8, eq=[H(34), ("pk", 230, -1.5, 1), ("pk", 850, 1.5, .8)], comp=(3, 2.3, 16, 140), peak=14, duck=1.2, rm=-28), "sub": d(lv=-24, eq=[H(26), ("lpf", 900)]),
        "st": d(lv=-20.5, eq=[H(120), ("pk", 230, -2.5, 1), ("hs", 7500, -1)], w=1.1, rm=-22, pl=-26, au={"かえる1": -2, "かえる2": -2, "水ぎわ": -2, "ゆっくり": -2}, **vk(2700, 2)), "tw": d(lv=-22.5, eq=[H(140), ("pk", 230, -2.5, 1), ("hs", 7500, -1)], w=1.15, pan=.1, rm=-22, pl=-24, **vk(2700, 2.5)), "fg": d(lv=-19, eq=[H(80), ("pk", 230, -1.5, 1)], rm=-20, hl=-20, **vk(2300, 1.5)),
        "cr": d(lv=-22.5, eq=[H(90), ("pk", 300, -1.5, 1)], w=1.1, rm=-24, pl=-28, **vk(2400, 3)), "wl": d(lv=-21.5, eq=[H(85), ("pk", 300, -1.5, 1), ("pk", 800, 2, .8), ("pk", 3200, -2, 1)], rm=-26, pl=-29, duck=.5, **vk(2400, 4)), "t1": d(lv=-19.5, eq=[H(170), ("pk", 3000, -1.5, 1), ("hs", 7000, -2)], pan=-.42, rm=-24, pl=-19, hl=-22, au={"リール": 1, "水ぎわ": 1.5}, **vk(2400, 3)), "t2": d(lv=-20.5, eq=[H(170), ("pk", 3000, -1.5, 1), ("hs", 7000, -2)], pan=.42, rm=-24, pl=-19, hl=-22, au={"リール": 1, "水ぎわ": 1.5}, **vk(2400, 3)),
        "org": d(lv=-25, eq=[H(150), ("pk", 340, -2, 1)], w=1.15, rm=-26, hl=-22, duck=1, **vk(1800, 3)), "gl": d(lv=-26.5, eq=[H(330)], w=1.15, duck=1.5, hl=-24, **vk(2600, 3)), "pno": d(lv=-20.5, eq=[H(60), ("pk", 300, -2, 1), ("pk", 3000, 1, 1)], comp=(4, 2, 14, 140), w=.95, duck=.6, rm=-24, pl=-24, hl=-24, **vk(2000, 2.5)),
        "dp": d(lv=-23.5, eq=[H(70), ("pk", 260, -1.5, 1)], w=1.15, hl=-19, **vk(1600, 2)), "air": d(lv=-28, eq=[H(240)], w=1.2, hl=-17), "be": d(lv=-27, eq=[H(300), ("hs", 7000, -2)], pan=.3, pl=-17, hl=-15), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18, eq=[H(180), ("pk", 2600, 1, 1)], comp=(4, 2.2, 12, 140), duck=.5, pl=-18, hl=-23)
    return C
VOX = dict(vx=VX, main="voc", duo=[("mo", -1.0, -.32, .45)], hold=2.0, bright=-.5, back=[("voc2", 8, .75)], target={"*": -2.0, "子守歌": 1.5, "陸": -1.2, "海": -1.4, "鍵": -1.6, "窓": 2.0, "かえる1": -2.2, "砂浜": -.6, "朝": .2, "かえる2": -2.3, "ゆっくり": -2.6, "沖": .5}, plate={"*": -18, "子守歌": -15, "窓": -14, "朝": -17, "沖": -14}, hall={"*": -24, "子守歌": -14, "海": -19, "窓": -17, "砂浜": -20, "朝": -20, "ゆっくり": -20, "沖": -12})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
