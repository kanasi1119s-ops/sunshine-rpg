# U16-28「はなまる係」（仮）Gold Star Monitor — NIKKE ナガの曲。Kawaii future bass のポップ（かわいい感じ）。4分の4・162・ホ長調・168小節・約4分9秒。
#   （見せた表は場面の小節を足すと 160 だった＝3分57秒。約束の 168小節・4分9秒にするため、最後のドロップを 8 → 16小節にした）
# 2026-12-16 人間「ナガkawaiiフューチャーベースでポップソング作ろう。可愛い感じで」→ 歌詞と表を見せて「良い」。
#   今回は Kawaii future bass の指定なので、「眠れない辞書」の曲調と NIKKE 共通の音色（nikke_tone）は使わない。前のナガ3曲の旋律・和音・構成・歌詞も使わない。
# 物語: ナガはいつも、がんばった子に金の星（はって はがせる星）をはってあげる側。「大人みたい」と言われるが、本当は自分もはってほしくて、最後の1枚をないしょで残している。
#   夕方の教室で、きみ（ティア）がその1枚をはがして、ナガのほほにはる。
# 形: くじ（tools/vt3/form_dice.py --skeleton 121619 262 162 --min-chorus 3）。歌の場面が多すぎた所だけまとめた（21場面 → 20場面。並びはほぼくじのまま）。
#   始まり＝効果音ひとつ（星をはがす「ぺり」）→ すぐ歌／終わり＝後奏なし。歌の最後の音で終わる（同時に星の音がひとつ）／リズム: 主＝4つ打ち・静かな場面＝3・3・2。
# この曲だけのもの:
#   1) 2音の芯「ぺた・ぺた」（6度跳ぶ2音を、間を空けてくり返す）。サビの頭・「金の星」の所・ドロップの声の切れはし「な」が同じ芯。
#   2) にがい音（調の外の ♭6＝ド）。「大人みたい」の所だけ強い拍に出て、半音すべって甘い音（シ）に解ける。和音も Am6・G#7（どちらもドを含む）。
#   3) サビの和音は階段: ベースが ミ→ファ#→ソ#→ラ→ラ#→シ→ド#→レ と1段ずつ上がる（星を1枚はるたびに1段）。いちばん上のレ（♭VII）で歌がいちばん高くなる。
#   4) 効果音「はがす音・はる音」は一から作った（tools/surge/sticker_fx.py）。歌詞の「はがして」「ぺたり」の所で鳴る。
# 音: 2026-12-16 に作った「弾き方にこたえるシンセ」（曲がって入る和音・きらきらした広い和音・チェレスタ・声の切れはし「な」・明るく厚い主役・流れ星・ベルとパッド・サブベース）とピアノ。
#   シンセの自動のやまびこは止める（noRestrike）。空間は残響（plate）と広がりだけ。ギター・クラップなし。
from kp10_lib import *
from groove_lib import Groove
import os as _os, sys as _sys, re as _re, copy as _copy
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")                 # ためし聞き: 場面の名前をカンマで並べると、その場面だけの短い曲になる
BPM = 162

S = Song("99", "u16-28-naga-hanamaru", "はなまる係（仮）", "Gold Star Monitor", BPM, 4, "E", "major", "Kawaii future bass のポップ（162・ホ長調）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key("E", "major")
ST8 = ["Emaj7", "F#m7", "Amaj7", "A#m7b5", "B6", "C#m9", "Dmaj7", "B7sus4"]            # サビの階段（ベースが1段ずつ上がる）
ST12 = ST8 + ["Amaj7", "G#m7", "F#m9", "B7"]                                           # 半分の速さのサビ: 階段のあと、4小節かけて下りてくる
A1C = ["Amaj7", "G#m7", "F#m9", "Emaj7/G#", "Amaj7", "C#m7", "F#m9", "B7sus4", "Amaj7", "A#m7b5", "B7sus4", "B7"]            # 6小節めは前半 G#m7・後半 C#m7（下の「前半だけの和音」）
B1C = ["C#m9", "G#m7", "Amaj7", "Emaj7/G#", "F#m9", "G#7sus4", "Amaj7", "B6", "C#m9", "A#m7b5", "Amaj7", "B7sus4"]
CH = [("ぺり", "intro", ["Amaj7"], {}),
      ("A1", "verse", A1C, {-6: "G#m7"}),
      ("サビ小", "chorus", ST8, {1: "G#m7", 7: "B7"}),
      ("Aダッシュ", "verse", ["Amaj7", "Am6", "E/G#", "G#7"], {}),
      ("B1", "pre", B1C, {5: "G#7"}),
      ("サビH1", "chorus", ST12, {1: "G#m7"}),
      ("ドロップ1", "drop", ST8, {1: "G#m7", 7: "B7"}),
      ("A2", "verse", A1C[:8], {-6: "G#m7"}),
      ("B2", "pre", ["C#m9", "G#m7", "Amaj7", "Emaj7/G#", "F#m9", "A#m7b5", "Amaj7", "B7sus4"], {}),
      ("サビ2", "chorus", ST8, {1: "G#m7", 7: "B7"}),
      ("C", "bridge", ["C#m9", "B/D#", "Emaj7", "Amaj7", "C#m9", "B/D#", "F#m9", "G#7sus4", "Amaj7", "G#m7", "F#m9", "B7sus4"], {}),
      ("ドロップ2", "drop", ST8[:6], {1: "G#m7"}),
      ("止まる1", "break", ["C#m9"], {}),
      ("D", "bridge", ["Amaj7", "G#m7", "C#m9", "Amaj7", "G#m7", "C#m9", "F#m9", "G#m7", "Amaj7", "F#m9", "B6", "B7sus4"], {}),
      ("止まる2", "break", ["B7sus4", "B7sus4"], {}),
      ("サビH2", "chorus", ST12, {1: "G#m7"}),
      ("サビ3", "chorus", ST8, {1: "G#m7", 7: "B7"}),
      ("ドロップ3", "drop", ST8 + ST8, {1: "G#m7", 7: "B7", 9: "G#m7", 15: "B7"}),
      ("A3", "verse", A1C, {-6: "G#m7"}),
      ("B3", "outro", ["Amaj7", "Am6", "E/G#", "C#m9", "F#m9", "Emaj7"], {4: "B7"})]
if PREVIEW: CH = [c for c in CH if c[0] in PREVIEW.split(",")]
SC = [c[0] for c in CH]; HALFB = {}; FIRSTB = {}        # HALFB＝小節の後半だけの和音／FIRSTB＝前半だけの和音（辞書のキーが負の数。-6＝6小節めの前半）
for n_, k_, c_, h_ in CH:
    S.scene(n_, len(c_), k_, c_)
    for i_, hc in h_.items(): (HALFB if i_ >= 0 else FIRSTB)[S.sc(n_)[i_ if i_ >= 0 else -i_ - 1]] = hc
assert PREVIEW or S.nb == 168, S.nb
S.keep_vocal_notes = True                               # 歌の旋律は和音に合わせて書いてある（にがい音・小節の途中で変わる和音を、自動で直させない）
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3; S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
GM, GQ = Groove("four"), Groove("tresillo")

# ================= 歌（1＝E4。この曲は A3〜F#5。キュート） =================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); R_ = ("R", "", "")
class _Flow:
    """Singer は歌詞を小節ごとに区切って渡すが、この曲は小節の中に間（休み）があり、句が小節をまたぐ。歌詞を、旋律の休み（0.45拍以上）で区切り直して渡す"""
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
_sing = SG.sing
SG.sing = lambda name, rows, start=0: _sing(name, rows, start) if name in SC else None
def cho(w):
    """サビ（8小節）: 休みから入って「ぺた・ぺた」の芯（6度跳ぶ2音）→ 句の最後をのばす。7小節め（階段のいちばん上）がいちばん高い"""
    return [("..x.x...x.x.x---", "3 1' 3 1' 7", w[0]), ("x.x.x..x.x.x....", "6 7 1' 6 5 3", w[1]), ("..x.x...x.x.x---", "4 1' 4 1' 6", w[2]), ("x.x.x..x.x--....", "1' 1' 6 3 6", w[3]),
            ("..x.x...x.x.x---", "2 7 2 7 5", w[4]), ("x.x.x..x.x.x....", "6 7 1' 7 6 3", w[5]), ("x.x.x.x.x.x.....", "6 1' 2' 2' 1' 6", w[6]), ("x.x.x..x.x--....", "1' 6 5 6 5", w[7])]
def cho_tail(w):
    """半分の速さのサビの続き（4小節）: 分散和音でかけ上がる → 下りる → 最後は上がってのばす"""
    return [("x.x.x.x.x.x.x.x.", "4 6 1' 6 1' 2' 1' 6", w[0]), ("x.x.x..x.x--....", "7 7 5 3 5", w[1]), ("..x.x.x.x.x.....", "6 1' 6 4 6", w[2]), ("x.x.x.x.x-------", "5 6 7 1' 2'", w[3])]
def a_rows(w, last=("x.x.x.x.x---....", "7 6 5 3 2")):
    """A（12小節）: 小節のまん中から入る。低い所から。9小節めでサビの芯を先に見せる"""
    return [("........x.x.x.x.", "5, 3 3 4", w[0]), ("x.x.x..xx.x.x.x.", "5 3 2 2 3 5 7 5", w[1]), ("........x.x.x.x.", "6, 4 4 6", w[2]), ("x.x.x..xx.x.x.x.", "5 3 1 1 2 3 5 3", w[3]),
            ("........x.x.x.x.", "3 4 6 1'", w[4]), ("x.x.x.xxx.x.x.x.", "7 7 5 3 5 7 1' 7 6", w[5]), ("....x-..x.x.x.x.", "2 4 6 4 2", w[6]), ("x.x..x.x.x......", "2 5 6 5 2", w[7]),
            ("..x.x...x.x.x---", "3 1' 3 1' 6", w[8]), ("x.x.x..x.x......", "6 1' 6 3 6", w[9]), ("....x.x.x..x.x..", "5 6 1' 6 5", w[10]), (last[0], last[1], w[11])]
BITTER = [("x.x.x.x.x.x.x...", "6 6 6 1' 1' 6 4"), ("x---x.x.x.x.x...", "b6 5 4 5 b6 5")]           # 「大人みたいと 言われる…」: にがい音（♭6）が強い拍に出て、半音下へ解ける
CHO1 = ["きらきらを", "きみにあげる", "がんばりの", "しるしだよ", "ないたひも", "ころんだひも", "ちゃんとみてる", "みてるから"]
CHO2 = ["きらきらを", "きみがくれた", "はじめての", "しるしだよ", "なきそうで", "わらえてきて", "ちゃんとみてた", "みてたんだ"]
SG.sing("A1", a_rows(["てちょうの", "すみにきんのほし", "はがして", "ぺたりきみのほほ", "ねぐせの", "ままではしるあさも", "まちがえた", "こたえにも", "できたねと", "わらうたび", "ひとつずつ", "へるだいし"]))
SG.sing("サビ小", cho(CHO1))
SG.sing("Aダッシュ", [BITTER[0] + ("おとなみたいと",), BITTER[1] + ("いわれるたび",), ("x.x.x.x.x.x.x...", "5 5 3 5 7 7 5", "くちびるとがる"), ("x.x.x...x.x-----", "7 b6 b6 3 b6", "にがいかお")])
SG.sing("B1", [("..x.x.x..x.x....", "6, 6, 5 3 5", "ほんとうは"), ("..x-----........", "7", "ね"), ("x.x.x..x.x......", "5, 5, 5 6 3", "くばるてが"), ("x.x.x.x.x.x.x.x.", "5 6 5 6 5 3 2 3", "ふるえるひもある"),
               ("x.x.x..x.x......", "6, 6, 6 1' 6", "えらいねは"), ("x.x.x.x.x.x.x.x.", "6 6 7 6 7 2' 7 3", "いうほうがとくい"), ("x.x.x..x.x.x....", "4, 4, 6, 4 6 4", "いわれるのは"), ("x..x..x.x.x.....", "5 7 5 2' 7", "こそばゆい"),
               ("x.x.x.x.x.x.x...", "6, 6, 6, 3 3 5 3", "だからないしょで"), ("..x.x.x.x.x.....", "3 6 6 1' 6", "のこしてる"), ("x.x.x.x.x.x.x...", "3 4 6 6 1' 1' 7", "さいごのほしを"), ("x.x.x.x...x.x---", "6 1' 6 5 6 5", "いちまいだけ")])
SG.sing("サビH1", cho(CHO1) + cho_tail(["よくできましたと", "はるたびに", "わたしまで", "ひかるんだ"]))
SG.sing("A2", [("x.x.x.x.x.x.x...", "1' 1' 6 6 4 6 1'", "くつしたさゆう"), ("..x.x.x.x.x.....", "7 5 3 5 7", "ちがうまま"), ("x.x.x.x.x.x.x...", "6 6 4 4 2 4 6", "それでもきみは"), ("x..x..x.x.x.....", "5 1' 5 1' 5", "てをふるの"),
               ("x.x.x.x.x.x.x...", "3 4 6 7 1' 1' 6", "ふえてくほしの"), ("x.x.x-..x---....", "7 5 7 1'", "てちょうを"), ("x.x.x.x.x.x.x...", "6 4 6 1' 6 1' 2'", "たからものだと"), ("x.x..x.x.x......", "1' 1' 6 5 6", "だきしめて")])
SG.sing("B2", [("x.x.x.x.x.x.x...", "6, 6, 5 3 5 6 5", "ずるいよそんな"), ("x.x.x..x.x.x....", "7 7 5 3 5 7", "かおされたら"), ("x.x.x.x.x.x.x...", "4, 4, 4 6 4 6 1'", "つよがりなんて"), ("x.x.x.x.x-......", "1' 7 5 3 1", "とけちゃうよ"),
               ("x.x.x.x.x.x.x...", "2 2 6 6 4 6 1'", "せのびもみえも"), ("x.x.x..x.x......", "1' 6 1' 3 6", "いらないね"), ("x.x.x.x.x.x.x...", "3 4 6 6 1' 1' 7", "こどものままで"), ("x.x.x...x.x-----", "5 6 1' 6 1'", "むねをはる")])
SG.sing("サビ2", cho(CHO1))
SG.sing("C", [("x..x.x.x..x.x.x.", "6 6 1' 7 6 5 3", "ゆうやけいろの"), ("x..x..x.x.x.....", "2 2 5 7 5", "きょうしつで"), ("x.x.x.x.x.x.x.x.", "5 5 3 5 7 7 5 3", "つくえにならべた"), ("x...x.x.x.x-....", "1' 6 4 3 4", "からだいし"),
              ("xx.x.x.x..x.x.x.", "6 6 1' 7 6 5 3 5", "のこりはいちまい"), ("..x.x...x.x.x---", "2 7 2 7 5", "きんのほし"), ("x.x.x.x.x.x.x.x.", "4 4 6 6 1' 6 4 2", "じぶんではるのは"), ("x.x.x..x.x.x.x..", "3 3 6 7 6 3 6", "ちがうきがして"),
              ("x..x.x.x..x.x.x.", "4, 4, 6, 6, 3 4 3", "かばんのおくに"), ("x.x.x.x.x-......", "5, 5, 2 3 5,", "しまいこむ"), ("x.x.x.x.x.x.x...", "2 2 4 6 4 6 1'", "だれかのこえを"), ("x.x.x...x.x-----", "1' 6 5 6 5", "まちながら")])
SG.sing("D", [("..x.x.x.x.x.x.x.", "3 3 4 6 4 3 4", "そのとききみが"), ("x..x..x-........", "5 7 5", "ふいに"), ("x.x.x.x.x---....", "3 5 6 1' 7", "てをのばす"),
              ("x.x.x.x.x.x.x...", "6 6 4 4 6 1' 6", "かくしたほしを"), ("x...x...x...x...", "7 5 3 2", "そろりと"), ("x.x.x.x-........", "3 5 6 6", "はがして"),
              ("x.x.x.x.x.x.x...", "4 4 6 6 1' 6 1'", "わたしのほほに"), ("x..x..x.x.......", "7 5 3 5", "ぺたりと"), ("x.x.x.x.x-......", "6 1' 6 1' 2'", "はりつける"),
              ("x.x.x..x.x......", "1' 6 4 6 2", "かたむいた"), ("..x.x...x.x.x---", "2 7 2 7 5", "きんのほし"), R_])
SG.sing("サビH2", cho(CHO2) + cho_tail(["よくできましたと", "いわれたら", "わたしこそ", "ひかるんだ"]))
SG.sing("サビ3", cho(CHO1))
SG.sing("A3", a_rows(["あしたの", "あさもきんのほし", "はがして", "ぺたりきみのほほ", "かえりに", "あたらしいのかおう", "こんどはね", "ふたりぶん", "できたねと", "わらいあい", "ひとつずつ", "ふえるほし"],
                     last=("x.x.x.x.x---....", "2 3 5 6 7")))                              # 最後の行は「減る」（下がる）の逆で、上がる
SG.sing("B3", [BITTER[0] + ("おとなみたいと",), BITTER[1] + ("いわれるより",), ("x.x.x.x.x.x.x...", "5 5 3 5 7 1' 7", "うれしいことば"), ("x.x.x..x.x--....", "1' 7 6 7 1'", "みつけたよ"),
               ("..x.x.x.x.x.x...", "4 6 1' 6 5 7", "よくできまし"), ("x-----------....", "1'", "た")])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", -5, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.15, humanTiming=0.0) for i in range(4)]
CHD = [NEW(f"きらきらした広い和音{i + 1}", "kfbKawaiiChord", -7, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
# ドロップ用の和音（同じ音色で 4dB 大きい。ドロップは和音が主役。大きさを小節ごとの強さ（barGain）で上げると、鳴る段が変わってしまうので、パートを分ける）
BENDD = [NEW(f"曲がって入る和音（ドロップ）{i + 1}", "kfbKawaiiBend", 1, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.15, humanTiming=0.0) for i in range(4)]
CHDD = [NEW(f"きらきらした広い和音（ドロップ）{i + 1}", "kfbKawaiiChord", -1, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -8, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
CEL = NEW("チェレスタ", "kfbKawaiiCelesta", -3, 0.25, PL(0.26, 2.6, 250))
CHOP = NEW("声の切れはし「な」", "kfbKawaiiChopNa", 4, -0.1, PL(0.3, 2.8, 220))
LEAD = NEW("明るく厚い主役", "kfbKawaiiBrightLead", 0, 0.1, PL(0.28, 2.6, 200, 0.5))
STAR = NEW("流れ星", "kfbKawaiiStar", 1, 0.0, PL(0.34, 3.2, 400, 0.6))
SUB = NEW("サブベース", "kfbKawaiiSub", 1, 0.0, [], humanTiming=0.3)
STK = NEW("効果音（星をはがす音・はる音）", "kfbStickerFx", 3, 0.05, [{"type": "plate", "mix": 0.12, "size": 1.4, "tone": 0.0, "predelay": 5, "lowcut": 300}], humanTiming=0.0)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.15, pan=(-0.12, 0.0, 0.12)[i], reverb=0.3, humanTiming=0.0) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.15, pan=-0.05, reverb=0.3, humanTiming=0.0)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])
# 強さと段（測った）: この曲は「曲全体の山」を打ち消している（finish の flat）ので、%の数字 × 0.9 くらいがそのまま MIDI の強さになる。
#   弱い段（〜38）＝%54 まで／中の段（39〜62）＝%55〜82／強い段（63〜）＝%83 から。段のまん中に当たる数字を使う（人間味のゆれで段が変わらないように）
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}


def ch_at(b, i): return HALFB.get(b, S.chords[b]) if i >= 8 else FIRSTB.get(b, S.chords[b])
def vg(pat, pitch_of):
    """16マスの型を音にする。X＝強い段（%110）・x＝中の段（%72）・o＝弱い段（%46）・R/r＝1オクターブ上（ベース）・-＝のばす・.＝休み"""
    assert len(pat) == 16, pat; out = []; i = 0
    while i < 16:
        c = pat[i]; L = 1
        if c in VEL:
            while i + L < 16 and pat[i + L] == "-": L += 1
            out.append(f"{N(pitch_of(i))}:{L * 0.25:g}%{VEL[c]}"); i += L
        else:
            while i + L < 16 and pat[i + L] not in VEL: L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)
def chord(tracks, b, pat, center):
    n = len(tracks); va = sorted(voice(ch_at(b, 0), center, n)); vb = sorted(voice(ch_at(b, 8), center, n))
    for j, t in enumerate(tracks): t.bar(b, vg(pat, lambda i, j=j: (vb if i >= 8 else va)[j]))
def bend(b, pat, center=64): chord(BEND, b, pat, center)
def chd(b, pat, center=69): chord(CHD, b, pat, center)
def pads(b, pat="x---------------", center=62): chord(PADS, b, pat, center)
def pno(b, pat, lpat=None, center=64):
    chord(KR, b, pat, center)
    if lpat: KL.bar(b, vg(lpat, lambda i: 40 + ((bass_pc(ch_at(b, i)) - 40) % 12)))
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def sub(b, pat, lo=31):
    SUB.bar(b, vg(pat, lambda i: lo + ((bass_pc(ch_at(b, i)) - lo) % 12) + (12 if pat[i] in "Rr" else 0)))
def cel(b, pat, order, center=76):
    k = [0]
    def p(i):
        t = sorted(voice(ch_at(b, i), center, 4)); x = order[k[0] % len(order)]; k[0] += 1; return t[x % 4] + 12 * (x // 4)
    CEL.bar(b, vg(pat, p))
def mv(line, oct=4, vel=72):
    """度数の線に強さを付ける。音のうしろの ! は強い段（%110）、? は弱い段（%46）"""
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = KA.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 1e-6, line
    return " ".join(t if t.startswith("R") else f"{t}%{110 if m == '!' else 46 if m == '?' else vel}" for t, m in zip(out, marks))
def star(b, at=0.0, note="B5", vel=72, L=2.0):
    STAR.bar(b, (f"R:{at:g} " if at else "") + f"{note}:{L:g}%{vel}" + (f" R:{4 - at - L:g}" if 4 - at - L > 1e-6 else ""))
def stk(b, at, key, L=1.0, vel=95):
    STK.bar(b, (f"R:{at:g} " if at else "") + f"{key}:{L:g}%{vel}" + (f" R:{4 - at - L:g}" if 4 - at - L > 1e-6 else ""))
PEEL, PRESS2, PRESS1 = "C4", "D4", "E4"

# チェレスタの答え（サビ）: 歌のすき間に「ぺた・ぺた」（6度跳ぶ2音）で答える。1＝E5
CELC = ["R:4", "R:3 5,:0.5? 3:0.5", "R:4", "R:3 1:0.5? 6:0.5", "R:4", "R:3 5,:0.5? 3:0.5", "R:3 4,:0.5? 2:0.5", "R:3 2:0.5? 7:0.5"]
CELT = ["R:4", "R:3 7,:0.5? 5:0.5", "R:3 6,:0.5? 4:0.5", "R:4"]
# ドロップのフック（声の切れはし「な」）: 芯の2音「ターン…タ・ターン」。4小節めはチェレスタが分散和音でかけ上がる。1＝E4
HOOK = ["3:1.5! R:0.5 3:0.5 1':1.5!", "2:1.5! R:0.5 2:0.5 7:1.5!", "4:1.5! R:0.5 4:0.5 2':1.5!", "R:4", "5:1.5! R:0.5 5:0.5 3':1.5!", "1':0.75! 7:0.75 6:0.5 5:1 3:1", "4:1.5! R:0.5 4:0.5 2':1.5!",
        "5:0.25 5:0.25 5:0.25 5:0.25 R:1 7:0.5! R:0.5 2':0.5! R:0.5"]
HOOK2 = ["1':0.75! 7:0.75 5:0.5 3:1 5:1", HOOK[1], HOOK[2], "R:4", HOOK[4], "1':0.5! R:0.5 1':0.5! R:2.5"]            # ドロップ2: 答えから始まり、2拍で止まる
HOOK3 = HOOK + HOOK[:7] + ["5:1.5! R:0.5 5:0.5 2':1.5!"]                                                      # ドロップ3（16小節）: 2回めは主役のシンセが1オクターブ下で重なる
RUN = "A#4:0.25%42 C#5:0.25%46 E5:0.25%52 G#5:0.25%60 A#5:0.25%70 C#6:0.25%80 E6:0.25%95 G#6:0.25%110 E6:1%72 R:1"       # A#m7b5 をかけ上がる（チェレスタ）
# 型
SUBA = ("X-----..x-----..", "X-----....x-x---", "X-----..x-----..", "X--x--x-..x-----")                   # A（静か）
SUBT = ("X--x--x-..x-----", "X--x--..x-----r-", "X--x--x-..x-----", "X--..x-.x--x--r-")                   # A（3・3・2）
SUBH = ("X---------x-x---", "X-----x---x-----", "X---------x--r--", "X-----x-----x-r-")                   # 半分の速さのサビ
SUBD = ("X-..X-..X-..X-x-", "X-..X-..X--xX---", "X-..X-..X-..X-x-", "X--X--X-X-..X-r-")                   # 4つ打ち（サビ・ドロップ）
KH = ("X.........X.....", "X.....X...X.....", "X.........X..X..", "X.....X.....X...")
SH = ("........X......o", "........X.......", "........X....o..", "........X.....oX")
HH = ("x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.O.", "x.x.x.x.x.x.x.x.", "x.xxx.x.x.x.xxxx")
KD = ("X...X...X...X...", "X...X...X...X..x", "X...X...X...X...", "X...X...X..xX...")
SD = ("....X.......X...", "....X.......X...", "....X.......X..o", "....X..o....X...")
HD = ("..O...O...O...O.", "..O...O...O.x.O.", "..O...O...O...O.", "x.O...O.x.O...O.")
HC = ("x.O.x.O.x.O.x.O.", "x.O.x.O.x.O.x.Ox", "x.O.x.O.x.O.x.O.", "x.O.x.Oxx.O.x.O.")
PD = ("X--X--X-..x-X---", "X--X--X-x--X--x-", "X--X--X-..x-X---", "X-x-..X-X--X-x--")                     # ドロップの和音の刻み（3・3・2 と休み）
PC = ("x--x--x-x--x--x-", "x--x--x-x-x-x---", "x--x--x-x--x--x-", "x--x--x-..x-x-x-")                     # サビの和音の刻み
CA = (("x..o..o.x..o..o.", (0, 2, 3, 1, 2, 3)), ("x..o..o.x.o.o...", (0, 2, 3, 1, 3, 5)), ("x..o..o.x..o..o.", (1, 2, 4, 0, 2, 3)), ("x.o..o.x..o.o...", (0, 1, 3, 2, 3, 4)))   # チェレスタの分散和音（3・3・2）
PT = ("x--x--x-x-------", "x--x--x-..x-x---", "x--x--x-x-------", "x--x--..x-x-x---")                     # ピアノ（3・3・2）
def cela(b, i, soft=False):
    pat, order = CA[i % 4]; cel(b, pat.replace("x", "o") if soft else pat, order)
def half_chorus(b, i, big):
    """半分の速さのサビ: キックは1拍め、スネアは3拍め。曲がって入る和音が開く"""
    D.set(b, KH[i % 4], SH[i % 4], HH[i % 4]); sub(b, SUBH[i % 4]); bend(b, "X---------x-----" if i % 2 == 0 else "X-----x---x-----"); pads(b, "X---------------")
    chd(b, "x-----------x---" if not big else PC[i % 4].replace("x", "o", 1))
    if i < 8: CEL.bar(b, mv(CELC[i], 5, 72)) if CELC[i] != "R:4" else None
    else: CEL.bar(b, mv(CELT[i - 8], 5, 72)) if CELT[i - 8] != "R:4" else None
    if big: pno(b, "o.o.o.o.o.o.o.o.", "x-------x-------", 71)
def full_chorus(b, i, top):
    """ふつうの速さのサビ: 4つ打ち"""
    D.set(b, KD[i % 4], SD[i % 4], HC[i % 4]); sub(b, SUBD[i % 4]); bend(b, "X-------x-------"); chd(b, PC[i % 4]); pads(b, "X---------------")
    if CELC[i] != "R:4": CEL.bar(b, mv(CELC[i], 5, 80))
    if top: pno(b, "x.o.x.o.x.o.x.o.", "x-------x-------", 71)
def drop(b, i, hook, k=0, lead=None):
    D.set(b, KD[(i + k) % 4], SD[(i + k) % 4], HD[(i + k) % 4]); sub(b, SUBD[(i + k) % 4]); chord(CHDD, b, PD[(i + k) % 4], 69); chord(BENDD, b, "X-----------X---" if i % 2 == 0 else "X-------X-------", 64)
    if hook[i] != "R:4": CHOP.bar(b, mv(hook[i], 4, 78))
    if lead and lead[i] != "R:4": LEAD.bar(b, mv(lead[i], 3, 78))
    if S.chords[b] == "A#m7b5": CEL.bar(b, RUN)
    else: cela(b, i + k, soft=True)


for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ぺり":                                                    # 星をはがす音ひとつ
        stk(b, 0, PEEL, 2.0, 100)
    elif n in ("A1", "A3"):                                            # A1: 歌とチェレスタ → 5小節めからピアノとキック → 9小節めから刻み。A3: はじめから 3・3・2 で進む
        cela(b, i)
        if i == 2: stk(b, 0, PEEL, 1.5, 80)                             # 「はがして」の前に、はがす音
        if i == 3: stk(b, 0, PRESS2, 1.0, 90)                          # 「ぺたり」で、はる音
        if n == "A1":
            if i < 8: pads(b, "o---------------")                    # 歌い出しが細くなりすぎないよう、ベルとパッドをうすく
            if i >= 4: pno(b, ("x-----x---x-----", "x-----x-....x---")[i % 2], "x-------x-------"); sub(b, SUBA[i % 4])
            if 4 <= i < 8: D.set(b, "X.....x...X.....", NO, "..x...x...x...x.")
            elif 8 <= i < 11: D.set(b, "X..X..X...X.....", "............x...", "x.x.x.x.x.x.x.x."); pads(b, "o---------------")
            elif i == 11: D.set(b, "X...............", "........o.x.x.X.", "x.x.x.x........."); pads(b, "x---------------"); FXB.add(b, 2, "rev", 2)
        else:
            pno(b, PT[i % 4], "x-----x---x-----"); sub(b, SUBT[i % 4] if i < 10 else "X-----------....")
            if i < 10: GQ.drums(D, b, i, snare=("....x.......x...", "....x.......x..o")[i % 2])
            elif i == 10: D.set(b, "X.....X...X.....", NO, "..x...x...x...x.")
            else: D.set(b, "X...............", NO, NO)
            if i == 0: star(b, 0, "B5", 70)
    elif n == "サビ小":                                                 # キックなしで、サビを先に小さく見せる（ベルとパッド・きらきらした和音・チェレスタの答え）
        pads(b, "x---------------"); chd(b, "o-------o-------"); sub(b, "x-------------..")
        D.set(b, NO, "........x.......", "..x...x...x...x." if not last else "..x...x.........")
        if CELC[i] != "R:4": CEL.bar(b, mv(CELC[i], 5, 66))
        if i == 0: star(b, 0, "B5", 72)
        if i >= 4: bend(b, "o---------------")
    elif n == "Aダッシュ":                                               # にがい音の場面: ピアノを短く切って、ぷいとする。4小節め（にがい顔）は止まる
        if i < 3: pno(b, "x...x...x...x...", "x-------x-------"); sub(b, "X-------x-------"); D.set(b, "X.......X.......", NO, "x...x...x...x...")
        else: pno(b, "x-----------....", "x-----------...."); sub(b, "X-----------...."); D.set(b, "X...............", NO, NO)
    elif n == "B1":                                                    # ベース抜き → 9小節めから上がっていく。最後の1拍は歌だけ
        cel(b, "o.o.o.o.o.o.o.o." if i < 8 else "x.x.x.x.x.x.x.x.", (0, 1, 2, 3, 2, 1, 2, 3) if i % 2 == 0 else (1, 2, 3, 4, 3, 2, 1, 2), 74)
        if i < 8: pno(b, "x-------x-------", "x---------------")
        else: pno(b, "x.x.x.x.x.x.x.x." if i < 11 else "x.x.x.x.x.x.....", "x-------x-------" if i < 11 else "x-------x---...."); sub(b, "X-------x-------" if i < 11 else "X-------x---....")
        if i >= 4: pads(b, "o---------------" if i < 8 else "x---------------")
        if i < 4: D.set(b, NO, NO, "x.x.x.x.x.x.x.x.")
        elif i < 8: D.set(b, "X.......X.......", "....x.......x...", "x.x.x.x.x.x.x.x.")
        elif i < 10: D.set(b, "X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x.")
        elif i == 10: D.set(b, "X...X...X...X...", "..X...X...X...X.", "x.x.x.x.x.x.x.x."); FXB.add(b, 0, "riser", 4)
        else: D.set(b, "X...X...X.......", "X.X.X.X.XXXX....", NO); FXB.add(b, 0, "riser", 3)
    elif n in ("サビH1", "サビH2"):
        big = n == "サビH2"; half_chorus(b, i, big)
        if i in (0, 8): put_bar(D, b, dict(k=KH[i % 4], s=SH[i % 4], h=HH[i % 4], t=NO, c="c" + "." * 15))
        if i == 0: star(b, 0, "B5", 110); FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i == 10 and not big: D.set(b, "X...............", NO, "x.x.x.x.x.x.x.x.")
        if i == 10: FXB.add(b, 0, "riser", 4)
        if i == 11: D.set(b, "X...X...X...X...", "x...x...x.x.xxXX", NO); FXB.add(b, 0, "riser", 4); FXB.add(b, 2, "rev", 2)
    elif n in ("ドロップ1", "ドロップ2", "ドロップ3"):                      # 歌なし。声の切れはし「な」が芯の2音を歌う
        hk = {"ドロップ1": HOOK, "ドロップ2": HOOK2, "ドロップ3": HOOK3}[n]; k = SC.index(n) % 4
        if n == "ドロップ2" and last:                                    # 2拍で全員が止まる
            D.set(b, "X...X...........", "....X...........", "..O....."  + "." * 8); sub(b, "X-..X-.........."); chord(CHDD, b, "X--.X--.........", 69); chord(BENDD, b, "X------.........", 64)
            CHOP.bar(b, mv(hk[i], 4, 78)); continue
        drop(b, i, hk, k, lead=(hk if (n == "ドロップ2" or i >= 8) else None))
        if n == "ドロップ1" and i in (5, 7): LEAD.bar(b, mv(hk[i], 3, 72))                               # ドロップ1: 答えの所だけ、主役のシンセが1オクターブ下で重なる
        if i % 4 == 0: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
        if i % 8 == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); FXB.add(b, 0, "kira", 2)
        if i % 8 == 3: D.S[b] = "....X.......X.XX"
        if i == 7 and not last: D.S[b] = "....X...X.X.XXXX"; D.H[b] = "..O...O........."
        if last and n == "ドロップ1": put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.....", h="..O...O.........", t="..........1.2.34", c=NO)); FXB.add(b, 2, "down", 2)
        if last and n == "ドロップ3": put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.X...", h="..O...O.........", t=".............234", c=NO)); FXB.add(b, 2, "down", 2)
    elif n == "A2":                                                    # 3・3・2 で、1小節の短い句をたたみかける
        GQ.drums(D, b, i, snare=("....x.......x...", "....x.......x..o")[i % 2] if not last else "....x.......x.xX"); sub(b, SUBT[i % 4]); pno(b, PT[i % 4], "x-----x---x-----")
        if i % 2 == 1: CEL.bar(b, mv(("R:3 5,:0.5? 3:0.5", "R:3 3:0.5? 1':0.5", "R:3 6,:0.5? 3:0.5", "R:2.5 2:0.5? 5:0.5 2':0.5")[i // 2], 5, 70))
        if i >= 4: pads(b, "o---------------")
    elif n == "B2":
        cel(b, "o.o.o.o.o.o.o.o." if i < 4 else "x.x.x.x.x.x.x.x.", (0, 1, 2, 3, 2, 1, 2, 3) if i % 2 == 0 else (1, 2, 3, 4, 3, 2, 1, 2), 74)
        pno(b, "x-------x-------" if i < 4 else "x.x.x.x.x.x.x.x.", "x-------x-------"); sub(b, "X-------x-------" if i < 4 else "x-..x-..x-..x-.."); pads(b, "x---------------")
        if i >= 4: bend(b, "x---------------")
        if i < 4: D.set(b, "X.......X.......", "....x.......x...", "x.x.x.x.x.x.x.x.")
        elif i < 6: D.set(b, "X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x.")
        elif i == 6: D.set(b, "X...X...X...X...", "..X...X...X...X.", "x.x.x.x.x.x.x.x."); FXB.add(b, 0, "riser", 4)
        else: D.set(b, "X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x."); fill_cresc(D, b, 2, True); FXB.add(b, 0, "riser", 4)
    elif n in ("サビ2", "サビ3"):
        full_chorus(b, i, n == "サビ3")
        if i in (0, 4): put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
        if i == 0: star(b, 0, "B5", 110); FXB.add(b, 0, "impact", 2)
        if i == 3: D.S[b] = "....X.......X.XX"
        if n == "サビ3" and i in (1, 5): CHOP.bar(b, mv("R:3 5:0.5 1':0.5!", 4, 72))                   # 最後のサビ: すき間で「な・な」が答える
        if last and n == "サビ2": put_bar(D, b, dict(k="X...X...X.......", s="....X...X.......", h="x.O.x.O.........", t=NO, c=NO)); FXB.add(b, 2, "down", 2)
        if last and n == "サビ3": fill_cresc(D, b, 1, True); FXB.add(b, 0, "riser", 4)
    elif n == "C":                                                     # 夕方の教室: 音の種類を減らす（ベルとパッドと歌。9小節めからサブベースと小さなキック）
        pads(b, "x---------------", 64)
        if i % 2 == 0: cel(b, "o---------------", (3,), 76)
        if i == 5: star(b, 2.0, "B5", 60)                              # 「金の星」
        if i >= 4: pno(b, "o---------------")
        if i >= 8: sub(b, "x---------------"); D.set(b, "X...............", NO, "....x.......x..." if not last else NO)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "止まる1": pass
    elif n == "D":                                                     # 3小節の句。少しずつ音が増える。「はがして」ではがす音、「ぺたりと」ではる音
        pads(b, "x---------------" if i < 9 else "X---------------", 64)
        if 3 <= i < 6: cel(b, "o-------o-------", (3, 2), 76)
        if i == 5: stk(b, 2.0, PEEL, 2.0, 95)
        if i == 7: stk(b, 0, PRESS2, 1.0, 100)
        if i == 8: star(b, 2.5, "B5", 95, 1.5)
        if i >= 6: sub(b, "x---------------" if i < 11 else "x-..x-..x-..x-.."); pno(b, "x---------------" if i < 9 else "x-------x-------", "x---------------")
        if 6 <= i < 9: D.set(b, "X...............", NO, NO)
        elif i in (9, 10): D.set(b, "X.......X.......", "............x...", "x.x.x.x.x.x.x.x."); bend(b, "o---------------")
        elif i == 11: D.set(b, "X...X...X...X...", "x...x...x.x.xxXX", NO); bend(b, "x---------------"); FXB.add(b, 0, "riser", 4)
        if i == 10: cel(b, "..x.x...x.x.x---", (1, 3, 1, 3, 2), 76)                # 「金の星」の芯を、チェレスタもいっしょに
    elif n == "止まる2":
        if i == 1: star(b, 0, "E6", 50, 2.0); FXB.add(b, 2, "rev", 2)
    elif n == "B3":                                                    # 終わり: ピアノとベルとパッドと歌。後奏なし。歌の最後の音で終わる
        pno(b, "x---------------" if i < 4 else "x-------x-------" if i == 4 else "x-----------....", "x---------------" if i != 4 else "x-------x-------")
        pads(b, "x---------------" if i < 5 else "X-----------....", 64); sub(b, "x---------------" if i < 4 else "x-------x-------" if i == 4 else "X-----------....")
        if i == 5: star(b, 0, "B5", 95, 3.0); stk(b, 0, PRESS1, 1.0, 90); cel(b, "x-----------....", (3,), 76)
FXB.write()
S.fade_out = 0
S.desc = ("仮: NIKKE ナガの曲。重音テト（キュート）の Kawaii future bass のポップ（162・ホ長調・約4分9秒）。がんばった子に金の星をはってあげる係のナガが、ないしょで残した最後の1枚を、きみにはってもらう歌。"
          "星をはがす音ひとつから歌で始まり、歌の最後の音で終わる。サビの和音はベースが1段ずつ上がる階段。「大人みたい」の所だけ、調の外のにがい音が出る。"
          "場面の並び・長さ・旋律の句の形・始まり方・終わり方・リズムの取り方は、くじ（form_dice.py・種 121619。合わない所は直した）。シンセと効果音は自作")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, scene_gain
path = _sys.argv[1]
LYR_SC = ("A1", "サビ小", "Aダッシュ", "B1", "サビH1", "A2", "B2", "サビ2", "C", "D", "サビH2", "サビ3", "A3", "B3")
if VOCAL:                                                              # 調声（この曲用）: キュートの1種類。A は軽く短く、サビは頭をしゃくって句の終わりをゆらす。にがい音はしゃくらず、まっすぐ当てて弱める
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]; on = abs(x["pos"] % 1) < 1e-6
        if x["midi"] % 12 == 0: return mk + ("?" if L_ < 1 else "")                                    # にがい音（ド）
        if k == "verse":
            if x["head"]: mk += "/"
            elif L_ <= 0.5 and not on: mk += "?"
            if x["tail"] and L_ >= 0.75: mk += "~"
        elif k == "pre":
            if up and x["midi"] >= x["prev"] + 7: mk += "/"                                            # 低い所から大きく跳ぶ音
            if L_ >= 1: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "!/"
            elif up and x["midi"] >= x["prev"] + 7: mk += "/"
            if L_ >= 1: mk += "~"
        elif k == "bridge":
            if L_ <= 0.5 and not on: mk += "?"
            if x["tail"] and L_ >= 0.75: mk += "~"
        elif k == "outro":
            if L_ >= 1: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 10, "chorus": 16, "bridge": 8, "outro": 10, "intro": 8, "drop": 8, "break": 8},
                 scoop=0.14, slash=0.4, vib_min_beats=1.0, vib_start=0.4, auto=0.45, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": -0.02, "chorus": 0.14, "bridge": -0.2, "outro": -0.14}
    soft = {"サビ小": -0.06, "C": -0.24, "D": -0.2}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if n_ not in LYR_SC: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = soft.get(n_, base[k_]); lift = (q / max(1, L_ - 1)) * (0.16 if k_ in ("pre", "bridge") else 0.05)
            dyn += [[st, bs + lift - 0.05], [st + 3, bs + lift + 0.05], [st + 7.5, bs + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.26} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ != "サビ小"]
    save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    _hs = [x for x in [("サビH2", 8, 12, KA), ("サビ3", 0, None, KA)] if x[0] in SC]
    if _hs: harmony(path, S, _hs, steps=2, vol=0.2)                                                   # 最後のサビだけ、3度下の声を重ねる（ためし聞きで場面が無いときは作らない。空の声は書き出しで落ちる）                 # 最後のサビだけ、3度下の声を重ねる
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path); drum_center(js)
GM.apply(js); js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if "サブベース" in p_.get("role", ""): p_["lockToKick"] = True
    if p_.get("instrument") in ("kick", "snare", "hihat", "crash", "tom"): p_["volume"] = round(p_["volume"] * 0.8, 4)                # ドラムのステムが 1.0 に当たって欠けていた（ためし聞きで 34 サンプル）
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:                            # 自作のシンセは、強さで鳴る段が決まる。音量 0.15 のまま（伴奏 0.9 倍のぶんは gainDb で下げる）
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
