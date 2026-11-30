# CM 01「不死鳥の唐揚げ」（仮）Phoenix Karaage — 重音テト（キュート）のコミックソング。超明るい Kawaii future bass × ヒップホップ × DJ。4分の4・170・ニ長調。185小節・約4分21秒。
# 2026-11-30 人間「不死鳥の唐揚げというコミック音楽を作って。とにかく熱く熱く、ほかほかな曲に。テンポ170で超明るいkawaiifutureベースで。
#   シンセ、キーボード、FX.DJ ヒップホップ混ぜ混ぜして。」「不死鳥の唐揚げは面白おかしい歌詞にして。テトに歌わせて」
# 形: くじ（form_dice.py --skeleton 2911 270 170 --min-chorus 3 → 種 2915）。始まり＝ベースだけ／終わり＝全員で1打して止まる。
#   静かな場面（16小節）は早い所では長いので 8小節にし、その分をサビ（10 → 18）にまわした。
#   リズム: くじは drive（前のめりの8ビート）と twobeat。Kawaii future bass の所はハーフ（半分の速さのノリ）、ラップの所はブーンバップにした。
# 物語: 商店街のはしの、あやしい屋台。おやじが「伝説の鳥」を揚げている。かじると「けーん！」と鳴いてよみがえり、皿の上にもどる。
#   食べ放題。レモンをかけると怒って火をふき、まゆげがこげる。マヨネーズなら許してくれる。冬でも半そで、雪だるまがとける。
#   夜も油の中で子守歌。商店街はいつも夏。最後は手を合わせて「いただきます」——全員で1打して止まる……と思ったら、もう一度「けーん」。
# この曲だけのもの: 鳥がよみがえるたびに、DJ が巻きもどしの音を入れる（よみがえる所だけ）。最後の1打のあと、1拍おいて鳥がもう一度鳴く。
# 和音: 曲調の確かめで「王道の進み方（IV→V→iii→vi）」が過去の曲と似ていたので、III7（F#7）・同主短調の iv（Gm6）・♭III（F）・♭VI（B♭）をまぜた。
# 歌詞: 曲名の言葉（不死鳥の唐揚げ）は歌わない。作品名・キャラの名前は出さない。
from kp10_lib import *
from vp25_lib import midi
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("67", "karaage", "不死鳥の唐揚げ（仮）", "Phoenix Karaage", 170, 4, "D", "major", "コミックソング（Kawaii future bass × ヒップホップ・ボカロ）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
KD = Key("D", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

G9, F7, BM, DA, GM6, DF, FM, AS, EM, D9, FSM, BB = "Gmaj9", "F#7", "Bm9", "D/A", "Gm6", "D/F#", "Fmaj7", "A7sus4", "Em9", "Dmaj9", "F#m7", "Bbmaj7"
HOOK = [G9, F7, BM, DA, GM6, DF, FM, AS, G9, F7, BM, AS]
scene("屋台", 12, "verse", [D9, D9, G9, G9, EM, AS, FM, FM, G9, AS, D9, D9])
scene("揚げる", 8, "bridge", [G9, G9, FSM, FSM, EM, EM, BB, AS])
scene("サビ半", 12, "chorus", HOOK)
scene("よみがえる", 8, "pre", [BM, BM, GM6, GM6, BM, BM, EM, AS])
scene("ドロップ1", 4, "drop", [G9, F7, BM, DA])
scene("DJのソロ", 4, "drop", [G9, F7, BM, DA])
scene("レモン", 8, "verse", [D9, D9, G9, G9, BM, BM, EM, AS])
scene("鍵盤のソロ", 10, "bridge", [G9, F7, BM, DA] * 2 + [EM, AS])
scene("立ち上げ", 4, "pre", [EM, FSM, G9, AS])
scene("冬", 8, "verse", [D9, D9, EM, EM, FSM, FSM, G9, AS])
scene("立ち上げ2", 6, "pre", [BM, BM, G9, G9, AS, "A"])
scene("けむり", 8, "bridge", [G9, G9, DF, DF, EM, EM, BB, AS])
scene("サビ", 18, "chorus", HOOK[:8] + [G9, F7, BM, AS, G9, F7, BM, DA, BB, AS])
scene("止まる", 2, "bridge", [AS, AS])
scene("ふーふー", 8, "pre", [BM, FSM, G9, D9] * 2)
scene("ラップ", 12, "verse", [BM, BM, G9, "A/G"] * 3)
scene("夜の油", 16, "verse", [D9, D9, G9, FM, BM, BM, EM, AS] * 2)
scene("ぽかぽか", 16, "chorus", [G9, F7, BM, DA] * 4)
scene("サビ半2", 12, "chorus", HOOK)
scene("にせの立ち上げ", 4, "pre", [EM, FSM, G9, AS])
scene("いただきます", 5, "outro", [G9, AS, D9, D9, D9])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.26
SCL = {2, 4, 6, 7, 9, 11, 1}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
SAW = [S.track(f"スーパーソウ（ほかほかの和音）{i + 1}", "pad", patch="kfbSupersawWide", volume=0.032, pan=(-0.45, 0.45, 0)[i], reverb=0.28, duck=0.45, fx=[LP(6000)]) for i in range(3)]
PIRO = S.track("ピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.048, pan=-0.25, reverb=0.25, fx=[LP(6500), DL(0.5, 0.3, 0.4)])
DLEAD = S.track("ドロップのリード（矩形波）", "lead", patch="kfbSquareLead", volume=0.06, mono=True, pan=0.06, reverb=0.25, fx=[LP(5600), DL(0.5, 0.15, 0.25)])
KEN = S.track("鳥の声（声のようなリード「けーん」）", "lead", patch="kfbFormantLead", volume=0.065, mono=True, pan=0.2, reverb=0.3, fx=[LP(5200), DL(0.75, 0.2, 0.3)])
EP = [S.track(f"キーボード（ガラスの電子ピアノ）{i + 1}", "keys", patch="kfbGlassEp", volume=0.045, pan=(-0.22, 0.22, 0)[i], reverb=0.25, duck=0.2, fx=[LP(5600)]) for i in range(3)]
KSOLO = S.track("キーボードのソロ（電子ピアノ）", "lead", patch="surgeKeysFmEPiano135", volume=0.07, mono=True, pan=0.1, reverb=0.22, fx=[LP(6500), DL(0.5, 0.12, 0.2)])
BELL = S.track("きらきらのベル", "lead", patch="kfbBrightBells", volume=0.032, pan=0.32, reverb=0.32, fx=[LP(7000), DL(0.75, 0.2, 0.3)])
BASS = S.track("FM ベース", "bass", patch="kfbFmBass", volume=0.065, pan=0, duck=0.2, fx=[LP(2400)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.1, pan=0, duck=0.4)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・グリッチ）", 0.04, -0.15, 0.35)])
DJ = FXT("DJ（スクラッチ・巻きもどし・テープストップ・針の音）", 0.055, 0.0, 0.05)
DJK = {"baby": "E6", "chirp": "F6", "stop": "F#6", "rewind": "G6", "vinyl": "A#5"}
def dj(b, at, kind, L): DJ.at(S.bar_beat(b) + at, f"{DJK[kind]}:{L:g}")

# ================= ドラム =================
DR = {
    "half": [dict(k="X.......x.x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.xxx.x.x.xx")],
    "drive": [dict(k="X.....x.X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X.x.....", s="....X.......X..o", h="x.x.x.x.x.x.x.xO")],
    "two": [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.......X...x...", s="....X.......X...", h="x.x.x.x.x.x.x.xO")],
    "boom": [dict(k="X......x..X.....", s="........X.......", h="x...x...x...x...", c="r...r...r...r..."), dict(k="X.....x...X..x..", s="........X.....o.", h="x...x...x.x.x...", c="r...r...r...r.r.")],
    "four": [dict(k="X...X...X...X...", s="....X.......X...", h="..O...O...O...O."), dict(k="X...X...X...X...", s="....X.......X..x", h="..O...O...O..xO.")],
    "rim": [dict(k="X.........x.....", s="....o.......o...", h="..x...x...x...x."), dict(k="X.......x.......", s="....o.......o..o", h="..x...x...x..xx.")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")


def saw(b, pat="x---------------", center=67): chord_tracks(S, SAW, b, pat, center)
def ep(b, pat, center=67): chord_tracks(S, EP, b, pat, center)
def bass(b, pat, steps): walk(S, BASS, b, pat, steps, 33, SCL)
def sub(b, pat="x---------------"): ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else ch; r = low_root(bn, 26); SUB.bar(b, grid(pat, lambda i: r))
def piro(b, beat=3):
    """和音を16分で駆け上がって、やまびこで最後の音が残る（ピロピロピーン）"""
    v = sorted(voice(S.chords[b], 76, 4)); PIRO.at(S.bar_beat(b) + beat, " ".join(f"{N(x)}:0.25" for x in v[:3]) + f" {N(v[3])}:{max(0.25, 4 - beat - 0.75):g}")
BF = [("x-..x-x-..x-x...", "0 0 4 0 7 4"), ("x-x-..x-..x-x-x-", "0 7 0 4 2 4 a"), ("x-..x-..x-x-..x-", "0 0 4 7 4"), ("x---..x-x---x-x-", "0 4 2 0 b")]
BH = [("x-------x-----x-", "0 0 4"), ("x-----x---x-----", "0 4 2")]

# ================= 歌（ニ長調: 1＝D4。テトの音域 A3〜F#5。キュート）=================
V = Voice(S, vol=0.155, delay=0.15, bright=-0.15, patch="kfbSineLead", low=False)      # v2: 歌入りが 7.44（BGM は 7.76）。声を少し小さく、高い所を少しやわらかく
SG = Singer(S, KD, V, LY, oct=4); R_ = ("R", "", "")
# 旋律のリズム: まっすぐな8分ばかりだと過去の曲（ゼロ番地・カーテン）と同じ形になったので、同じ音数のまま食い・3・3・2・ウラ入りに置きかえる。
#   場面ごとに置きかえの順番をずらす（サビのくり返しは同じ形のまま）
ALT = {8: ["x-x-xx-x-x-x-x--", "x--x--x-x-xx-x-x", "..x-x-x-xx-x-x-x", "x-x-x-x-x-x-x-x-"], 7: ["x--x--x-x-x-x-x-", "..x-x-xx-x-x-x--", "x-x--x-x-x--x-x-", "x-x-x-x-x-x-x---"],
       6: ["x--x--x-x-x-x---", "..x-x--x-x-x-x--", "x-x-x-x-x-x-----"], 5: ["x--x--x---x-x---", "..x-x-x--x-x----", "x-x-x-x-x-------"],
       4: ["x--x--x---x-----", "..x---x-x---x---", "x---x---x---x---", "x-xx-x----------"], 3: ["x--x--x---------", "....x--x--x-----", "x-------x---x---", "x---x---x-------"]}
OFF = {"屋台": 0, "揚げる": 2, "サビ半": 1, "サビ半2": 1, "よみがえる": 3, "レモン": 2, "冬": 1, "けむり": 3, "サビ": 1, "ふーふー": 0, "ラップ": 1, "夜の油": 2, "ぽかぽか": 0, "いただきます": 3}
_sing = SG.sing
def _vary(name, rows):
    out = []
    for k, r in enumerate(rows):
        if r[0] == "R" or "-" not in r[0] or r[0].startswith("......"): out.append(r); continue
        n_ = r[0].count("x"); alts = ALT.get(n_)
        out.append((alts[(k + OFF.get(name, 0)) % len(alts)], r[1], r[2]) if alts else r)
    return out
SG.sing = lambda name, rows, start=0: _sing(name, _vary(name, rows), start)
E7 = "x-x-x-x-x-x-x---"; E8 = "x-x-x-x-x-x-x-x-"; E6 = "x-x-x-x-x-x-----"; E5 = "x-x-x-x-x-------"; Q4 = "x---x---x---x---"; Q3 = "x---x---x-------"; L3 = "x-------x---x---"; E4 = "x-x-x-x---------"
SG.sing("屋台", [R_, R_, (E7, "3 3 3 3 1' 7 5", "しょうてんがいの"), (Q3, "6 5 3", "はしっこ"),
                (E8, "3 3 3 3 6 5 3 2", "あやしいやたいの"), (Q4, "4 2 1 2", "おやじが"),
                (E8, "b3 b3 b3 b3 2' 1' 6 5", "でんせつのとりを"), (E5, "6 5 6 1' 2'", "あげている"),
                (E8, "5 5 5 5 3' 2' 1' 6", "じゅわっとおとがなる"), (E4, "5 6 5 6", "ぱちぱち"),
                (E7, "1' 1' 1' 1' 3' 2' 1'", "においがはなを"), (Q4, "6 5 6 1'", "くすぐる")])
SG.sing("揚げる", [(Q4, "1 2 3 5", "ころもを"), (L3, "6 5 3", "まとって"), (Q4, "2 3 5 6", "あぶらの"), (L3, "5 3 2", "うみへ"),
                  (Q4, "1 2 3 5", "さらばだ"), (L3, "6 5 3", "とりよ"), (Q3, "b3 2 1", "いのち"), ("x-x-x---x---x---", "5 4 5 2 1", "ありがとう")])
HK = [(E8, "1' 1' 6 1' 2' 2' 1' 6", "あつあつほかほか"), (Q4, "3 #5 7 3'", "かじれば"), (L3, "3' 2' 3'", "けーん"), (E5, "2' 1' 6 5 6", "よみがえる"),
      (E8, "1' 1' b6 1' 2' 1' b6 5", "ほねまでおいしい"), (Q3, "5 3 5", "さらに"), (Q3, "b3' 2' 5", "もどって"), (Q3, "4 5 1'", "くるよ"),
      (E5, "1' 1' 6 5 3", "なんどでも"), (E6, "#5 3 #5 7 3' 2'", "たべほうだい"), (Q3, "3' 2' 1'", "あつい"), (Q3, "2' 1' 4", "あつい")]
SG.sing("サビ半", HK)
SG.sing("サビ半2", HK)
SG.sing("よみがえる", [(E8, "5 5 5 5 1' 7 6 5", "ひとくちたべたら"), (E4, "3 3 5 6", "ほねだけ"), (E6, "5 5 5 5 2' 1'", "なのにさらの"), (Q3, "b6 5 b3", "うえで"),
                     (E8, "6 6 6 6 2' 1' 6 5", "まばたきひとつで"), (E4, "6 5 6 1'", "まるまる"), (Q3, "1' 2' 3'", "ふっかつ"), (Q3, "1' 2' 1'", "したー")])
SG.sing("レモン", [(E8, "3 3 5 3 2 1 2 3", "れもんをかけたら"), (Q3, "5 6 5", "おこった"), (E5, "3 5 6 1' 6", "ひをふいて"), (Q4, "5 3 2 1", "まゆげが"),
                  (Q3, "2 3 5", "こげた"), (E6, "6 5 6 1' 2' 1'", "ごめんなさい"), (E7, "6 6 5 6 1' 2' 1'", "まよねーずなら"), (Q4, "6 5 3 5", "ゆるして")])
SG.sing("冬", [(E7, "5, 3 3 2 1 2 3", "ふゆのあさでも"), (Q4, "5 3 2 1", "はんそで"), (E7, "6, 4 4 3 2 3 4", "おなかのなかに"), (E5, "5 4 3 2 3", "たいようが"),
              (E6, "1 1' 7 6 5 6", "いるみたいで"), (E4, "5 6 5 6", "ぽかぽか"), (E6, "2 2' 1' 7 6 5", "ゆきだるまが"), (Q3, "6 5 3", "とけた")])
SG.sing("けむり", [(Q4, "3 5 6 1'", "けむりが"), (L3, "2' 1' 6", "そらに"), (Q3, "5 6 1'", "のぼって"), (L3, "2' 3' 2'", "ゆくよ"),
                  ("x---x---x---x-x-", "1' 2' 3' 2' 1'", "あのとりの"), (Q4, "6 5 6 1'", "かたちの"), (Q3, "2' 1' b6", "くもが"), (L3, "5 6 5", "うかぶ")])
SG.sing("サビ", [(E8, "1' 1' 6 1' 2' 2' 1' 6", "あつあつほかほか"), (E7, "3 #5 7 3' 3' 2' 3'", "かじればけーん"), (E5, "2' 1' 6 5 6", "よみがえる"),
                (E8, "1' 1' 6 1' 2' 3' 2' 1'", "ほねまでおいしい"), (E6, "b6 5 b6 1' 2' 1'", "さらにもどって"), (Q3, "2' 1' 6", "くるよ"),
                (E5, "1' 1' b3' 2' 5", "なんどでも"), (E5, "1' 1' 2' 1' 5", "なんどでも"), (E6, "3' 3' 2' 1' 2' 3'", "おなかいっぱい"),
                ("x-------x-------", "2' 3'", "でも"), (E5, "6 1' 2' 1' 6", "あとひとつ"), ("x-------x-------", "5 4", "だけ"),
                (E8, "1' 1' 6 1' 2' 2' 1' 6", "あつあつほかほか"), (E8, "3 #5 7 3' 3' 3' 2' 7", "せかいがぽかぽか"), (Q4, "6 5 6 1'", "あしたも"),
                (Q4, "2' 3' 2' 1'", "あいたい"), (L3, "b3' 2' b3'", "けーん"), R_])
M5 = "......x-x-x-x-x-"; M6 = "......x-x-x-x-xx"
SG.sing("ふーふー", [(M5, "5 5 6 5 3", "おちついて"), (E7, "5 5 6 6 1' 7 6", "ふーふーしても"), (M5, "5 5 6 1' 2'", "まだあつい"), (E6, "1' 6 5 6 5 3", "したのさきが"),
                    (M5, "3 3 5 6 5", "もえている"), (E7, "5 6 1' 2' 1' 6 5", "でもとまらない"), (M6, "5 5 6 1' 2' 3'", "はしがすすむ"), (Q4, "3' 2' 3' 1'", "あつあつ")])
SG.sing("ラップ", [(E8, "5 5 5 3 5 5 6 5", "おやじもうひとつ"), (E5, "5 3 5 6 5", "おおもりで"), (E8, "5 5 5 3 5 5 5 6", "ころもはかりかり"), (E6, "5 5 3 5 6 5", "なかはじゅわー"),
                  (E7, "5 5 5 3 5 6 5", "わさびもためす"), (E6, "5 5 3 5 6 1'", "はなにつーん"), (E7, "5 5 5 3 5 6 5", "でんせつなのに"), (E7, "5 5 3 5 6 5 3", "ねだんはやすい"),
                  (E7, "5 5 5 3 5 6 5", "むねにはさんで"), (E7, "5 5 3 5 6 1' 6", "ぱんにはさんで"), (E8, "5 5 5 5 6 6 1' 2'", "なんでもあいしょう"), (Q4, "3' 2' 1' 5", "ばつぐん")])
SG.sing("夜の油", [(E6, "3 3 3 3 1' 6", "よるになったら"), (E7, "5 6 5 3 2 1 2", "おみせはしまる"), (E7, "3 3 3 3 2' 1' 6", "でもあのとりは"), (E5, "5 4 5 b3 2", "ねむらない"),
                  (E7, "5 5 5 5 3' 2' 1'", "あぶらのなかで"), (Q4, "6 5 6 1'", "うたってる"), ("x-x-x---x-x-x---", "3' 2' 3' 3' 2' 1'", "けーんけーん"), (E5, "6 5 3 2 1", "こもりうた"),
                  (E7, "3 3 3 3 1' 7 6", "あしたもあげて"), (E7, "5 5 5 6 1' 2' 1'", "あしたもたべて"), (E7, "5 5 5 5 2' 1' 6", "ふしぎななかま"), (E5, "5 4 5 1' 2'", "ふえていく"),
                  (E7, "1' 1' 1' 1' 3' 2' 1'", "しょうてんがいは"), (E5, "6 5 6 1' 2'", "いつもなつ"), (E5, "3' 2' 1' 6 5", "あせだくで"), (Q4, "6 1' 2' 1'", "わらおう")])
SG.sing("ぽかぽか", [(E4, "1' 6 1' 6", "ぽかぽか"), (E4, "3' 2' 3' 2'", "ぽかぽか"), (E8, "3 5 6 1' 2' 1' 6 5", "からだのしんまで"), (E4, "1' 6 1' 6", "ぽかぽか"),
                    (E4, "2' 1' 2' 1'", "ぽかぽか"), (E8, "3 #5 7 3' 3' 2' 7 #5", "こころのすみまで"), (Q4, "5 6 1' 2'", "みんなで"), (Q4, "3' 2' 1' 6", "あげよう"),
                    (E4, "1' 6 1' 6", "ぽかぽか"), (E4, "3' 2' 3' 2'", "ぽかぽか"), (E7, "3 5 6 1' 2' 1' 6", "あたまのてっぺん"), (E4, "1' 6 1' 6", "ぽかぽか"),
                    (E4, "2' 1' 2' 1'", "ぽかぽか"), ("x-x-x-xx-x-x-x-x", "3 #5 7 3' 3' 2' 7 #5 3", "つまさきのさきまで"), (Q4, "5 6 1' 2'", "せーので"), R_])
SG.sing("いただきます", [(Q4, "5 3 2 1", "それでは"), (E6, "2 4 5 1' 5 4", "てをあわせて"), R_, (E6, "1' 1' 6 1' 2' 1'", "いただきます"), R_])
BADS = SG.BAD
if BADS:
    for x in BADS: print("  ×", x)
    raise SystemExit("歌の音の数と歌詞の拍の数が合わない")

# ================= 楽器の旋律（歌をなぞらない）=================
DRP = ["B5:0.5 F#5:0.5 D5:0.5 F#5:0.5 A5:1 B5:1", "A#5:0.5 F#5:0.5 C#5:0.5 F#5:0.5 E5:1 C#5:1", "D5:0.5 B4:0.5 F#4:0.5 B4:0.5 C#5:1 D5:1", "F#5:0.5 D5:0.5 A4:0.5 D5:0.5 E5:1 F#5:1"]
KS = ["D5:0.25 E5:0.25 F#5:0.5 A5:0.5 B5:0.5 A5:1 F#5:1", "E5:0.5 C#5:0.5 A#4:0.5 C#5:0.5 F#5:1 E5:1", "F#5:0.75 E5:0.25 D5:0.5 B4:0.5 C#5:1 D5:1", "A4:0.5 D5:0.5 F#5:1 A5:0.5 F#5:0.5 D5:1",
      "B5:0.5 A5:0.5 F#5:0.5 D5:0.5 E5:0.25 F#5:0.25 A5:0.5 B5:1", "A#5:0.5 F#5:0.5 E5:0.5 C#5:0.5 A#4:1 C#5:1", "D5:0.5 F#5:0.5 B5:1 A5:0.5 F#5:0.5 E5:1", "F#5:2 D5:1 A4:1",
      "E5:0.5 G5:0.5 B5:0.5 D6:0.5 B5:1 G5:1", "A5:1 G5:0.5 E5:0.5 D5:2"]
for L_ in (DRP, KS): assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in L_), L_
def ken(b, at=0): KEN.at(S.bar_beat(b) + at, "F#5:0.5 E5:0.25 F#5:1.25")      # 鳥が鳴く「けーん」

# ================= 伴奏 =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "屋台":                                                       # ベースだけで始まる → 針の音 → ドライブの8ビート
        bass(b, *BF[i % 4]); sub(b, "x-------x-------")
        if i == 1: dj(b, 0, "vinyl", 2)
        if i >= 2: dr(b, "drive" if i >= 4 else "rim", i, crash_=i == 4, fill="short" if i % 4 == 3 else None); ep(b, "x-----x---x-----" if i % 2 == 0 else "..x---x-----x---", 66)
        if i >= 8: saw(b, "x-------x-------", 66)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "揚げる":                                                   # 静か: ころもをまとって油の海へ（2ビートをリムで）
        ep(b, "x---------------", 64); sub(b); bass(b, *BH[i % 2]); dr(b, "two" if i >= 4 else "rim", i, fill="cresc" if last else None)
        if i % 2 == 1: BELL.bar(b, "R:2 " + N(sorted(voice(S.chords[b], 81, 3))[-1]) + ":2")
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("サビ半", "サビ半2", "サビ", "ぽかぽか"):                      # Kawaii future bass（ハーフのノリ）。スーパーソウは切ってリズムをとる所と、のばす所
        big = n == "サビ"
        saw(b, ("x--x--x---x-x---", "x-------x--x--x-", "x--x--x---x-x---", "x-----------x-x-")[i % 4] if not (n == "ぽかぽか" and i % 4 == 3) else "x---------------", 67)
        ep(b, "x-----x---x-----", 69); bass(b, *BF[i % 4]); sub(b, "X-..X-..X-..X-.." if big else "x-------x-------")
        dr(b, "four" if big and i >= 8 else "half", i, crash_=i % 4 == 0, fill="cresc" if last and n != "サビ" else "short" if i % 4 == 3 else None)
        if i % 4 == 1: piro(b)
        if i % 4 == 2 and n != "ぽかぽか": ken(b, 2.5)
        if n == "ぽかぽか" and i % 2 == 0: BELL.bar(b, DRP[i % 4])
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1)
        if n in ("サビ半", "サビ半2") and i == 3: dj(b, 2, "rewind", 2)          # 「よみがえる」で巻きもどし
        if big and i == 2: dj(b, 3, "rewind", 1)
        if last and n == "サビ": FXB.add(b, 2, "rev", 2)
    elif n == "よみがえる":                                                # まばたきひとつで復活: 巻きもどしの音。ドラムは前のめりの8ビート
        ep(b, "x--x--x---x-----", 68); bass(b, *BF[(i + 1) % 4]); sub(b, "x-------x-------"); dr(b, "drive", i, crash_=i == 0, fill="cresc" if last else None)
        if i == 6: dj(b, 0, "rewind", 2); ken(b, 2)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ドロップ1":                                                 # 全員: ドロップのリード（矩形波）とスーパーソウの刻み
        DLEAD.bar(b, DRP[i]); saw(b, "x.x..x.xx.x..x.x", 67); bass(b, *BF[i % 4]); sub(b, "X-..X-..X-..X-.."); dr(b, "four", i, crash_=i == 0)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i == 3: piro(b, 2)
    elif n == "DJのソロ":                                                  # DJ のソロ: スクラッチ（ここだけ）とブーンバップ
        dr(b, "boom", i, crash_=i == 0); bass(b, *BH[i % 2]); sub(b, "x-------x-------"); ep(b, "x-------..x-----", 67)
        dj(b, 0, "baby", 1); dj(b, 1.5, "chirp", 0.5) if i % 2 == 0 else dj(b, 2, "baby", 1)
        if last: dj(b, 3, "rewind", 1)
    elif n == "レモン":                                                   # レモンで怒る（ドライブ）。ベルが火花
        ep(b, "x-----x---x-----" if i % 2 == 0 else "..x---x-----x---", 66); bass(b, *BF[i % 4]); sub(b, "x-------x-------")
        dr(b, "drive", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
        if i == 2: FXB.add(b, 0, "glitch", 1)                                # 火をふく
        if i == 5: dj(b, 3, "chirp", 1)
    elif n == "鍵盤のソロ":                                                # キーボードのソロ
        KSOLO.bar(b, KS[i]); saw(b, "x-------x-------", 64); bass(b, *BF[i % 4]); sub(b, "x-------x-------")
        dr(b, "half", i, crash_=i in (0, 8), fill="short" if i % 4 == 3 else None)
        if i == 8: piro(b)
    elif n in ("立ち上げ", "立ち上げ2", "にせの立ち上げ"):                    # 立ち上げ（「にせ」は最後に静かな場面へ落とす）
        ep(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[min(3, i * 4 // L)], 66 + i)
        sub(b, "x---------------"); bass(b, "x-x-x-x-x-x-x-x-" if i >= L // 2 else "x-------x-------", "0 4 2 4")
        if not (n == "にせの立ち上げ" and last): D.set(b, "X...X...X...X...", NO if i == 0 else ("....X.......X..." if i < L - 1 else "x.x.x.x.xxxxXXXX"), "..O...O...O...O.")
        if i == 0: FXB.add(b, 0, "riser", 4)
        if last and n != "にせの立ち上げ": FXB.add(b, 0, "riser", 4)
        if last and n == "にせの立ち上げ": dj(b, 0, "stop", 2)              # テープストップで落とす
    elif n == "冬":                                                       # 冬でも半そで: 2ビート
        ep(b, "x-----x---x-----", 66); bass(b, *BH[i % 2]); sub(b, "x-------x-------"); dr(b, "two", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
        if i % 2 == 1: BELL.bar(b, "R:3 " + N(sorted(voice(S.chords[b], 81, 3))[-1]) + ":1")
    elif n == "けむり":                                                    # けむりが空へ: のばす和音とリム
        saw(b, "x---------------", 64); ep(b, "x-------..x-----", 67); sub(b); bass(b, *BH[i % 2]); dr(b, "rim", i, fill="cresc" if last else None)
        if i == 4: ken(b, 2)
    elif n == "止まる":                                                    # ジュワッ: テープストップで全部止まる
        if i == 0: dj(b, 0, "stop", 2); FXB.add(b, 2, "rev", 2)
    elif n == "ふーふー":                                                  # 舌がやけど: 前のめり
        ep(b, "x--x--x---x-----", 67); bass(b, *BF[(i + 2) % 4]); sub(b, "x-------x-------"); dr(b, "drive", i, crash_=i == 0, fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ラップ":                                                    # ヒップホップ: ブーンバップ・針の音・スクラッチは句の終わりに1回だけ
        dr(b, "boom", i, crash_=i == 0, fill="short" if last else None); bass(b, *BH[i % 2]); sub(b, "x-------x-------"); ep(b, "x-------..x-----", 66)
        if i == 0: dj(b, 0, "vinyl", 2)
        if i in (3, 7): dj(b, 3, "chirp", 1)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "夜の油":                                                    # 夜も油の中で子守歌: ハーフから4つ打ちへ
        ep(b, "x-----x---x-----" if i % 2 == 0 else "..x---x-----x---", 66); bass(b, *BF[i % 4]); sub(b, "x-------x-------")
        dr(b, "half" if i < 8 else "four", i, crash_=i in (0, 8), fill="short" if i % 4 == 3 else None)
        if i == 6: ken(b, 3)
        if i >= 8: saw(b, "x-------x-------", 66)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "いただきます":                                              # 手を合わせて「いただきます」→ 全員で1打 → 1拍おいて鳥がもう一度「けーん」
        if i < 4: ep(b, "x---------------", 66); sub(b)
        if i == 4:
            saw(b, "x---------------", 67); ep(b, "x---------------", 69); BASS.bar(b, f"{N(low_root(D9, 33))}:1 R:3"); SUB.bar(b, f"{N(low_root(D9, 26))}:1 R:3")
            D.set(b, "X...............", "X...............", NO); D.cym(b, "C2:4!"); FXB.add(b, 0, "impact", 2); ken(b, 2)
FXB.write()
S.fade_out = 0
S.desc = ("仮: 重音テト（キュート）のコミックソング。超明るい Kawaii future bass × ヒップホップ × DJ（170・ニ長調・約4分21秒）。"
          "商店街のあやしい屋台で揚げる伝説の鳥。かじると「けーん！」と鳴いてよみがえる。よみがえるたびに DJ の巻きもどし。最後は全員で1打して止まり、鳥がもう一度鳴く。形はくじ（種 2915）")
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "cute", gains={"揚げる": -0.5, "けむり": 0.0, "ドロップ1": 2.0, "サビ": 1.0, "ぽかぽか": 1.0, "サビ半2": 0.5, "いただきます": 1.5}, swing=0.0, feel="pushed", human=0.35)
