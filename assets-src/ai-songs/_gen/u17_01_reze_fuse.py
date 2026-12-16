# U17-01「ぬれた導火線」（仮）Wet Fuse — 『チェンソーマン』のレゼを題材にした、オリジナルの歌（名前・作中のせりふ・作中や映画の曲は使わない）。
#   Kawaii future bass × ロック × ヒップホップ。4分の4・148・ト短調・166小節・約4分31秒（おわりの歌を 16→20 小節にした。歌詞が入りきらないため）。歌は重音テト（クリアが本線・3つ重ね＋声の FX）。
# 2026-12-17 人間「チェーンソーマンのレゼをkawaiiフューチャーベースロックにヒップホップを混ぜて作りましょう。テトボイスは3重FXで」→ 歌詞と表を見せて「とりあえず、参考を1回作って」。
#   2026-12-17 参考（5場面）→ 前奏をピアノに →「良い。とりあえずフルで作ろう。」→ 残りの10場面を書いた。PREVIEW=場面,場面 で、ためし聞きも作れる。
# 物語: 雨・夜のプール・海。水のそばにいる間だけ火がつかない女の子。任務で近づいたはずなのに、うその笑顔の下で胸が鳴る。
# 形: くじ（tools/vt3/form_dice.py --skeleton 121701 262 148 --min-chorus 3 → 種 121702）。15場面はくじのまま。
#   始まり＝最後のサビ（別の和音）の旋律を、ピアノで先に聞かせる（雨の中）。2026-12-17 人間「最初のギターかな？リードの音シンセに変えようか」→ シンセ（kfbLiveLead）にしたら
#     「シンセのっぺりしてるな…ピアノにしてみようか」→ ピアノ（Salamander。右手＝旋律と和音・左手＝低い音と和音）。※ Salamander は CC BY 3.0（公開する時は作者 Alexander Holm のクレジットが必要）／終わり＝テンポを落として終わる（最後の言葉を言い切らない）
#   リズム: 主＝前のめりの8ビート（drive）。ラップとサビ（半分の速さ）は、ヒップホップの半分の速さ（スネアは3拍め・808・細かいハイハット）
#   旋律の芯: 休みから入って、高い音を1つだけ強く鳴らす ／ 崩し: 6度以上跳んでのばす・いちばん高い音（F5）は曲の中で1回だけ・句の終わりを次の句の頭に食いこませる
# この曲だけのもの: ①ピンを抜く音「かちっ」（自作）がサビの合図 ②プールの場面は伴奏が水の中にもぐる ③最後の言葉を歌わない
#   ラップの和音は、ベースが半音ずつ下がる線（ソ→ファ#→ファ→ミ）。サビは、ベースが ミ♭→ファ→ファ#→ソ と上がっていく（火が走る）。
from kp10_lib import *
from groove_lib import Groove
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, copy as _copy
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")
BPM = 148

S = Song("99", "u17-01-reze-fuse", "ぬれた導火線（仮）", "Wet Fuse", BPM, 4, "G", "minor", "Kawaii future bass × ロック × ヒップホップ（148・ト短調）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("G", "minor")
SB8 = ["Cm9", "Bb/D", "Ebmaj7", "F", "Cm9", "Bb/D", "Am7b5", "D7"]                                  # サビ（別の和音）: ベースが ド→レ→ミ♭→ファ と上がる（打ち上がる）
CH16 = ["Eb", "Bb/D", "Cm7", "D7sus4", "D7", "Eb", "F", "D7/F#", "Gm", "Gm/F", "Eb", "Bb/D", "Cm7", "Am7b5", "D7", "Gm"]
CHH = ["Gm9", "Gm9", "Ebmaj7", "D7", "Cm9", "Cm9", "Am7b5", "D7", "Gm9", "Gm9/F", "Ebmaj7", "D7sus4"]
RAPC = ["Gm", "D7/F#", "Gm7/F", "Em7b5", "Gm", "D7/F#", "Gm7/F", "Em7b5", "Ebmaj7", "D7"]             # ベースが半音ずつ下がる線
CH = [("フック1", "intro", SB8 + ["Gm", "Gm"]),
      ("A1", "verse", ["Gm9", "Ebmaj7", "Bb", "F/A", "Gm9", "D7sus4"]),
      ("ラップ1", "pre", RAPC),
      ("サビ1", "chorus", CH16),
      ("サビH1", "chorus", CHH),
      ("B", "bridge", ["Ebmaj7", "Ebmaj7", "Cm9", "Cm9", "Abmaj7", "Abmaj7", "D7sus4", "D7"]),          # 夜のプール: ♭II（ラ♭）の和音で、沈む
      ("フック2", "drop", SB8), ("ソロ", "drop", SB8),
      ("A2", "verse", ["Gm9", "Ebmaj7", "Bb", "F/A", "Gm9", "Ebmaj7", "Cm7", "D7sus4", "Ebmaj7", "F", "Dm7", "Gm", "Ebmaj7", "F", "D7sus4", "D7"]),
      ("ラップ2", "pre", RAPC[:7] + ["D7"]),
      ("サビH2", "chorus", CHH), ("サビ別", "chorus", SB8), ("フック3", "drop", SB8 + SB8[:4]), ("ドロップ", "drop", SB8 + SB8[:4]),
      ("おわり", "outro", ["Gm9", "Ebmaj7", "Bb", "F/A", "Gm9", "Ebmaj7", "Cm7", "D7sus4", "Ebmaj7", "F", "Dm7", "Gm", "Ebmaj7", "F", "Bb/D", "Ebmaj7", "Cm9", "Bb/D", "Ebmaj7", "Ebmaj7"])]
if PREVIEW: CH = [c for c in CH if c[0] in PREVIEW.split(",")]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.26; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
GD = Groove("drive")

# 歌わせる文字: 助詞の「は」「へ」は、発音どおり「わ」「え」と書く（歌声の音源は文字のとおりに歌う。「は」と書くと「ha」になる。2026-12-17 に気づいた）
# ================= 歌（1＝G4。A3〜F5。いちばん高い F5 は「サビ別」で1回だけ） =================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); R_ = ("R", "", "")
class _Flow:
    """歌詞を、旋律の休み（0.45拍以上）で区切り直して渡す（句が小節をまたぐため）"""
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
# サビ別（最後のサビ）の旋律: 高い音から下りてくる。フック1 では、これをピアノで先に聞かせる
SBROWS = [("x-x.x-..x-x.x-..", "5 4 3 6 5 4", "さいたさいた"), ("x.x.x.x.x.x.x---", "7 6 5 4 3 4 5", "よぞらいちめん"), ("..x.x.x...x.x.x.", "6 5 4 5 4 3", "きみをまきこ"), ("x.x.x.x.x.x.x---", "2 4 4 5 4 2 1", "むひかりとおと"),
          ("x-x.x-..x-x.x-..", "5 4 3 4 3 1", "すきもうそも"), ("..x.x.x.x.x.x---", "1 1 3 4 5 5", "ふきとばして"), ("x.x.x.x.x-......", "6 5 4 3 2", "のこるのわ"), ("..x.x.x.x.x.x---", "2 2 #7, 2 4 2", "みみなりだけ")]
SG.sing("A1", [("..x.x.x.x.x.x...", "5, 1 2 3 2 1", "あまやどりの"), ("x.x.x.x.x.x.x---", "3 4 5 5 4 3 1", "しかくいはこで"), ("..x.x.x...x.x.x.", "3 4 5 5 4 3", "きみわへたな"), ("x.x.x.x.x.x.x---", "4 4 5 6 5 4 2", "てじなをみせた"),
               ("..x.x.x.x.x.x.x.", "1 1 3 4 5 4 3", "くちからはなを"), ("x.x.x...x.x.x---", "4 4 5 5, 5, 4", "ひとつだして")])
# ラップ: 2〜3つの音で刻む（和音に合わせて音を選ぶ）。8分が中心で、16分は少しだけ。3小節の句 ×3 ＋ 1小節（ピンを抜く）
SG.sing("ラップ1", [("x.x.xxx.x.x.xxx.", "1 1 1 3 1 1 1 3 3 1", "いつものせきにがいく"), ("x.x.xxx.x.x.xxx.", "2 2 4 2 #7, 2 2 4 2 2", "ろいみずさとうさんば"), ("x.xxxxx.x.x.x...", "1 3 3 3 1 1 3 1 5,", "いまだたりないかお"),
                    ("x.xxxxx.x.x.x...", "1 1 3 3 1 1 3 1 1", "きょうしつもしらない"), ("x.x.xxx.x.x.xx..", "3 3 1 1 3 4 3 1 1", "きみにおしえてあげ"), ("x..xx.x.x.x.x.x.", "2 #7, 2 4 2 4 5 4", "るうそもまじえて"),
                    ("x.x.xxx.x.x.xxx.", "3 3 3 4 3 1 3 3 3 4", "わたしのなまえわたし"), ("x.x.xxx.x.x.xxx.", "3 1 1 3 1 1 3 3 4 3", "のえがおぜんぶおぼえ"), ("x.x.x.x.x.x.x-x-", "5 5 4 4 3 3 1 1", "たとおりのかくど"), R_])
# サビ: 休みから入って、高い音を1つだけ強く（「な」）。5小節の句 ＋ 5小節の句 ＋ 6小節の句。句の終わりの音が、次の小節の頭に食いこむ
SG.sing("サビ1", [("..x.x.x-x...x.x.", "1 1 5 4 1 1", "つかないつか"), ("x-x...x.x.x.x.x.", "6 5 3 4 5 4 3", "ないひがつかな"), ("x-..x.x.x.x.x...", "1 3 4 5 4 3", "いあめのひわ"), ("..x.x.x.x.x.x.x.", "2 2 4 5 4 2 2,", "ただのおんなの"), ("x-----------....", "#7,", "こ"),
                  ("..x.x.x-x...x.x.", "1 1 5 4 3 4", "ひきぬくはず"), ("x-x.x.x.x.x-....", "6 5 4 5 4 2", "のくびのわを"), ("..x.x.x.x.x.x...", "2 2 #7, 2 4 5", "きみのゆびが"), ("x-x.x.x.x.x-----", "6 5 3 4 3 1", "くすぐるから"), ("............x-x-", "4 5", "ねえ"),
                  ("x-x.x.x-..x.x.x.", "6 5 4 5 3 4 5", "このままふりや"), ("x---x.x.x-......", "6 5 4 5", "まないで"), ("x.x.x.x.x.x.x.x.", "1 1 3 4 5 4 3 4", "しずくのなかなら"), ("....x.x.x.x.x.x.", "5 6 5 4 3 2", "すきでいられ"), ("x-----------....", "2", "る"), R_])
# サビ（半分の速さ）: ヒップホップ。ゆったり歌う。おわりの4小節は「つかない」の合いの手
SG.sing("サビH1", [("x.x.x-..x.x.x.x.", "5 5 4 1 1 3 4", "ばんとはじける"), ("x.x.x.x.x---....", "5 4 3 1 2", "そのまえに"), ("..x.x.x.x.x.x.x.", "1 1 3 4 5 4 3", "もうすこしだけ"), ("x.x.x-.xx.x.x.x.", "2 2 #7, 2 4 5 4 2", "うそをつづけさせ"),
                   ("x-......x.x.x.x.", "1 3 3 4 5", "てきみがわ"), ("x.x.x-..x.x.x.x.", "5 4 3 1 1 3 4", "らうとよていが"), ("x---x---x-------", "6 5 4", "くるう"), R_,
                   ("..x.x.x-x.......", "1 1 5 4", "つかない"), ("..x.x.x-x.......", "1 1 6 5", "つかない"), ("x...x...x.x.x.x-", "3 4 5 4 3 1", "ひがつかない"), R_])
# B（夜のプール）: 低い所から6度・7度跳んで、長くのばす
SG.sing("B", [("....x-----x-x---", "5, 5, 3", "よるの"), ("x---x-x-x-x-x---", "4 3 1 1 2 3", "みずのそこで"), ("..x-x-x---x-x-x-", "5, 5, 4 4 3 2", "いきをとめて"), ("x---x-x---x-x---", "3 2 5 4 3", "めをあけて"),
              ("x.x.x.x.x-x-x---", "1 1 3 4 4 3 1", "およぎかたなら"), ("..x.x.x.x.x-x-x-", "3 3 4 6 6 4 3", "おしえてあげる"), ("x-x.x.x.x.x-x---", "5 5 4 2 2 1 2", "しずみかたしか"), ("..x.x.x.x.x.x-x-", "2 2 1 #7, 1 2 #7,", "しらないくせに")])
# A2（お祭り）: はじめは A1 と同じ旋律。後半は、花火が上がるのに合わせて上へ
SG.sing("A2", [("..x.x.x.x.x.x...", "5, 1 2 3 2 1", "ゆかたじゃない"), ("x.x.x.x.x.x.x---", "3 4 5 5 4 3 1", "わたしをつれて"), ("..x.x.x...x.x.x.", "3 4 5 5 4 3", "きんぎょすくい"), ("x.x.x.x.x.x-----", "4 4 5 6 4 2", "やぶれたかみ"),
               ("..x.x.x.x.x.....", "1 1 3 4 5", "りんごあめ"), ("x.x.x...x.x.x.x-", "4 4 5 5, 5, 3 3", "はんぶんかじる"), ("..x.x.x.x.x.x.x.", "1 3 4 4 5 6 5", "ひとごみぬけて"), ("x-x-x---x-x-----", "4 5 5 4 5", "おくじょうえ"),
               ("x.x.x.x...x.x.x-", "3 3 4 3 5 6 5", "とおくであがる"), ("x.x.x-x.x.x-----", "4 4 5 4 4 2", "さいしょのおと"), ("..x.x.x.x.x.x.x.", "2 2 4 5 4 2 4", "きみのよこがお"), ("x.x...x.x..xx.x-", "5 5 3 3 1 2 1", "あかあおみどり"),
               ("....x.x.x.x.x---", "3 4 5 5 6", "にげようか"), ("x.x.x.x...x-x-x-", "5 4 4 2 4 5 4", "ふたりでとおく"), ("..x.x.x.x.x.x.x.", "2 2 4 2 1 2 4", "こたえをきいて"), ("x---x-x---x-x---", "5 4 2 1 #7,", "めをとじた")])
# ラップ2: 1小節の短い句をたたみかける（1小節に 10〜12 音まで。早口にしない）。7小節めで旋律になる（胸が鳴る）。8小節めは止まって「どうして」
SG.sing("ラップ2", [("xxx.x.xxx.x.x.x.", "1 1 1 3 1 1 1 3 3 1", "いなかのねずみでいい"), ("x.xxx.xxx.x.x.x.", "2 2 4 2 2 2 #7, 2 4 2", "わなよりはたけのあさ"), ("xxx.xxx.x.xxx.x.", "1 1 3 1 1 3 1 3 3 3 7,", "だれがきめたのこのやく"),
                    ("xxxx.xxxx.x.x.x.", "1 1 3 3 1 1 3 1 5 3 1", "だいほんどおりのなみだ"), ("xxxx..xxxx..xxxx", "1 1 1 1 3 3 3 3 5 5 5 5", "くんれんくんれんくんれん"), ("..xxxxx.xxxxx.x.", "2 2 4 2 2 4 4 2 2 #7, 2", "わらいかたひゃくまんかい"),
                    ("xxx.x.xxx.xxx.x.", "1 1 3 4 5 5 4 3 3 4 5", "それでもむねがなるのわ"), ("x.xxx.xxx-..xxxx", "4 4 4 2 4 4 5 2 2 #7, 2", "よていにないよどうして")])
# サビ（半分の速さ）2回め: 「つかない」の合いの手から入る。9小節めで止まって「かちり」→ ピンを抜く音 → 3小節、火花が走る
SG.sing("サビH2", [("..x.x.x-x.......", "1 1 5 4", "つかない"), ("..x.x.x-x.......", "1 1 6 5", "つかない"), ("x...x...x.x.x.x-", "3 4 5 4 3 1", "ひがつかない"), R_,
                   ("x.x.x.x.x---....", "5 4 3 1 2", "はずなのに"), ("..x.x.x.x...x-x-", "1 1 3 4 6 5", "こんやわはれ"), ("x.x.x-.xx.x.x.x.", "2 2 1 2 4 6 4 2", "くびのわひきぬく"), ("x---x---x-------", "6 5 4", "おとが"),
                   ("x.x.x...........", "1 1 5,", "かちり"), R_, R_, R_])
SG.sing("サビ別", SBROWS)
# おわりの歌（20小節）: A の旋律で、ぽつぽつ歌う。17小節めで、前奏の旋律（最後のサビの頭）が帰ってくる。「きみに 会え」で切れる
SG.sing("おわり", [("..x.x.x.x.x.x...", "5, 1 2 3 2 1", "なみうちぎわ"), ("x.x.x.x.x.x.x.x-", "3 4 5 5 4 3 1 1", "びしょびしょのふたり"), ("..x.x.x.x.x.x.x.", "3 4 5 5 4 3 4", "うそだよぜんぶ"), ("x.x.x.x.x..xx.x-", "4 4 5 6 5 4 4 2", "うそだよとわらう"),
                   ("..x.x.x.x.x.x.x.", "1 1 3 4 5 4 3", "それでもきみわ"), ("x.x.x...x-x-----", "4 5 5 3 3", "まつという"), ("..x.x.x.xxx.x.x.", "1 3 4 4 4 5 6 5", "あのみせでひるに"), ("x.x.x...x-x-----", "4 5 5 2 2", "まつという"),
                   ("..x.x.x.x.x.x...", "3 3 4 3 5 5", "えきののりば"), ("x.x.x.x.x.x.x---", "4 4 5 4 2 1 2", "せなかをむけて"), ("....x.x.x.x.x---", "2 2 4 5 4", "かみきれを"), ("x.x.x.xxx.x.x---", "5 5 4 3 3 2 1 1", "にぎりつぶしてた"),
                   ("..x.x.x.x.x.x...", "1 1 3 4 5 5", "はなをひとつ"), ("x.x.x.x.x-------", "6 5 4 5 4", "かいにいく"), ("..x.x.x.x.x.x...", "3 3 4 5 5 4", "にがいみずの"), ("x.x.xxx.x.x.x.x-", "3 3 4 4 5 6 5 4 3", "においのするほうえ"),
                   ("....x.x.x.x.x---", "5 4 3 6 5", "あとすこし"), ("x.x.x.x.xxx.x.x-", "6 5 4 3 4 4 5 5 6", "あのかどをまがれば"), ("x---x---x---x-x.", "5 4 3 2 4", "きみにあえ"), R_])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", 0, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.15, humanTiming=0.0) for i in range(4)]
CHD = [NEW(f"きらきらした広い和音{i + 1}", "kfbKawaiiChord", -2, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -8, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
CEL = NEW("チェレスタ", "kfbKawaiiCelesta", -3, 0.25, PL(0.26, 2.6, 250))
CHOP = NEW("声の切れはし「な」", "kfbKawaiiChopNa", 3, -0.1, PL(0.3, 2.8, 220))
PFX = lambda hp: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": 0.24, "size": 3.0, "tone": -0.1, "predelay": 25, "lowcut": 300}]
PR = [S.track(f"ピアノ（右手）{i + 1}", "piano", volume=0.15, pan=0.1, reverb=0.0, fx=PFX(120), humanTiming=0.5) for i in range(3)]    # 1＝旋律・2＝オクターブ上／和音・3＝下の和音
PLH = [S.track(f"ピアノ（左手）{i + 1}", "piano", volume=0.15, pan=-0.12, reverb=0.0, fx=PFX(35), humanTiming=0.5) for i in range(3)]   # 1＝低い音・2と3＝和音（鳴らしたまま残す＝ペダル）
STAR = NEW("流れ星", "kfbKawaiiStar", 1, 0.0, PL(0.34, 3.2, 400, 0.6))
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.3)
B808 = NEW("808（すべるベース）", "kfb808Slide", 2, 0.0, [{"type": "filter", "kind": "lowpass", "freq": 2400, "q": 0.6}], humanTiming=0.2)
# keepBreak: 場面の種類が drop の前は、作曲ソフトが直前の1拍を全パート止める（stopBeat。src/audio/arrangement.ts）。ピンを抜く音はその1拍に置くので、止めさせない。
#   （2026-12-17 の書き出しは keepBreak を付ける前だったので、ドロップ前のピンの音は、ステムに同じ音を写して入れた）
FX = NEW("効果音（雨・ピンを抜く音・火花）", "kfbRainPinFx", 0, 0.0, [{"type": "plate", "mix": 0.1, "size": 1.6, "tone": 0.0, "predelay": 5, "lowcut": 300}], humanTiming=0.0, keepBreak=True)
FX2 = NEW("効果音（雨の2本め）", "kfbRainPinFx", 0, 0.03, [{"type": "plate", "mix": 0.1, "size": 1.6, "tone": 0.0, "predelay": 5, "lowcut": 300}], humanTiming=0.0)   # 雨を重ねてつなぐ時だけ（pan を変えて別のチャンネルに）
BASS = NT.bass(S)
GL, GR = NT.guitars(S)                                                              # クリーン（crystal）: 左＝和音・右＝旋律
SL, SR = G2.Strummer(GL, S, 1701), G2.Strummer(GR, S, 1702)
GT3_FX = [{"type": "eq", "low": 0, "mid": -2.5, "midHz": 300, "high": 0}, {"type": "eq", "low": 0, "mid": 1.5, "midHz": 1000, "high": -1.5},
          {"type": "peq", "freq": 3200, "gain": -2.5, "q": 1.4}, {"type": "hshelf", "freq": 5500, "gain": -3}, {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6}]
DGL, DGR = NT.guitars(S, sample=3, gainDb=-9, drive=0.22, fx=GT3_FX)                # 歪み（見本3）を左右に
DL, DR_ = G2.Strummer(DGL, S, 1705), G2.Strummer(DGR, S, 1706)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}                                # 強い段・中の段・弱い段（docs/sound/layering-techniques.md「強さの数字と段」）
RAIN, PIN, FUSE = "C4", "D4", "E4"


def vg(pat, pitch_of):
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
    n = len(tracks); va = sorted(voice(S.chords[b], center, n))
    for j, t in enumerate(tracks): t.bar(b, vg(pat, lambda i, j=j: va[j]))
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def sub(b, pat, lo=31): SUB.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def b808(b, pat, lo=36): B808.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def bass(b, pat, lo=31): BASS.bar(b, grid(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
BR = ("X-x-x-o-x-x-f-a-", "X-x-o-x-x-f-x-a-", "X--x--o-x-x-f-x-", "X-x-x-f-o-x-x-a-")       # ロックの場面のベース: 根音の8分に、オクターブ上（o）・5度（f）・次の和音へ半音下から入る音（a）をまぜる
def bl(b, pat, lo=31):
    """ベースの線。x＝根音（スラッシュの和音は下の音）・o＝オクターブ上・f＝5度（♭5 の和音は減5度。スラッシュの和音はオクターブ上）・a＝次の小節の根音の半音下。大文字は強く"""
    ch = S.chords[b]; r = low(b, lo); nx = low(min(b + 1, S.nb - 1), lo); fifth = r + 12 if "/" in ch else r + (6 if "b5" in ch else 7)
    pit = {"x": r, "o": r + 12, "f": fifth, "a": fifth if nx == r else nx - 1}
    BASS.bar(b, grid("".join("X" if c in "XOFA" else "x" if c in "xofa" else c for c in pat), lambda i: pit[pat[i].lower()]))
def mv(line, oct=4, vel=72):
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = KA.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 1e-6, line
    return " ".join(t if t.startswith("R") else f"{t}%{110 if m == '!' else 46 if m == '?' else vel}" for t, m in zip(out, marks))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def dist(b, pl, pr):
    """歪んだギター: パワーコード（3度なし）の8分。♭5 の和音では5度をぬく（にごるため）"""
    ch = S.chords[b]; shp = G2.low_shape(simple(ch), with_third=False)
    if "b5" in ch: r_ = PCX[root(ch)]; shp = [(s_, m_) for s_, m_ in shp if (m_ - r_) % 12 != 7]
    if pl: DL.bar(b, pl, shp, feel=16)
    if pr: DR_.bar(b, pr, shp, feel=16)
TRI = [None]
def clean(b, pat, fe=8):
    c = simple(S.chords[b]); SL.bar(b, pat, G2.open_shape(c) or G2.low_shape(c, with_third=True), feel=fe)
def row_line(row, oct):
    """歌の行（型・度数）を、ギターの単音の線（音名:拍）にする"""
    pat, degs = row[0], row[1].split(); out = []; i = 0; k = 0
    while i < 16:
        L = 1
        if pat[i] == "x":
            while i + L < 16 and pat[i + L] == "-": L += 1
            out.append(f"{degs[k]}:{L * 0.25:g}"); k += 1
        else:
            while i + L < 16 and pat[i + L] != "x": L += 1
            out.append(f"R:{L * 0.25:g}")
        i += L
    return KA.mel(" ".join(out), oct=oct)
def row_piano(row, oct, vels, scale=1.0):
    """歌の行（型・度数）を、ピアノの旋律にする。次の音がすぐ（16分1つ先）ならつなげる。句の切れめの休みは残す。16分だけの音は8分までのばす。強さは音ごとに vels で決める"""
    pat, degs = row[0], row[1].split(); ons = [i for i in range(16) if pat[i] == "x"]; out = []; pos = 0; at = []
    assert len(vels) == len(ons) == len(degs), row
    for k, i in enumerate(ons):
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        nxt = ons[k + 1] if k + 1 < len(ons) else 16
        if nxt - (i + L) <= 1: L = nxt - i
        elif L == 1: L = 2
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        at.append(len(out)); out.append(f"{degs[k]}:{L * 0.25:g}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    toks = KA.mel(" ".join(out), oct=oct).split(); assert len(toks) == len(out), row
    for k, j in enumerate(at): toks[j] += f"%{round(vels[k] * scale)}"
    return " ".join(toks)
def pn(tr, b, items):
    """ピアノの1小節: items＝[(16分の位置, 16分の長さ, 音名, 強さ)]。間は休み"""
    out = []; pos = 0
    for i, L, nm, v in items:
        assert i >= pos and i + L <= 16, items
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        out.append(f"{nm}:{L * 0.25:g}%{v}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    tr.bar(b, " ".join(out))
# ピアノの前奏（10小節）。前半4小節＝右手はひとつの線・左手はまばら（雨の中でひとり）／後半4小節＝右手はオクターブで重ね、左手が 3・3・2 で動く（火が近づく）
PV = [[88, 70, 76, 100, 78, 68], [108, 86, 80, 72, 66, 74, 84], [80, 68, 62, 74, 64, 58], [66, 76, 72, 86, 74, 62, 70],
      [96, 78, 84, 92, 76, 70], [70, 76, 86, 96, 108, 98], [112, 92, 82, 72, 64], [62, 68, 74, 84, 96, 80]]                      # 右手の旋律の強さ（句の山へ向かって強く、句の終わりは弱く）
PRH = [[(4, 4, "G4", 56), (12, 4, "D#4", 52)], [(12, 4, "A#4", 62)], [(14, 2, "G4", 48)], [(12, 4, "F4", 54)],
       [(4, 4, "G4", 62), (12, 4, "D#4", 58)], [(12, 4, "A#4", 74)], [(0, 4, "G4", 78)], [(12, 4, "F#4", 62)]]                   # 右手の下の和音（のばす音の下に3度・6度）
PRH2 = [[], [(12, 4, "F4", 56)], [], []]                                                                                        # 前半だけ: もう1音（後半は、この手でオクターブ上を弾く）
PLB = [[(0, 16, "C2", 72)], [(0, 12, "D2", 70), (12, 4, "D3", 58)], [(0, 16, "D#2", 68)], [(0, 16, "F2", 72)],
       [(0, 6, "C2", 82), (6, 6, "G2", 66), (12, 4, "C3", 72)], [(0, 6, "D2", 82), (6, 6, "A#2", 66), (12, 4, "D3", 74)], [(0, 8, "A2", 84), (8, 8, "D#3", 70)], [(0, 12, "D2", 90), (12, 4, "D3", 78)]]
PLM1 = [[(6, 10, "G3", 52)], [(4, 12, "F3", 54)], [(8, 8, "G3", 50)], [(6, 6, "A3", 54), (12, 4, "G3", 50)],
        [(4, 12, "A#3", 60)], [(4, 12, "F3", 62)], [(4, 6, "G3", 62), (10, 2, "A3", 66), (14, 2, "D#4", 82)], [(4, 12, "F#3", 66)]]
PLM2 = [[(6, 10, "A#3", 50)], [(4, 12, "A#3", 52)], [(8, 8, "A#3", 48)], [(6, 10, "C4", 52)],
        [(4, 12, "D4", 58)], [(4, 12, "A#3", 60)], [(4, 8, "C4", 60), (12, 4, "C4", 74)], [(4, 12, "C4", 64)]]
def piano_intro(b, i):
    if i < 8:
        PR[0].bar(b, row_piano(SBROWS[i], 4, PV[i])); pn(PR[2], b, PRH[i])
        if i < 4: pn(PR[1], b, PRH2[i])
        else: PR[1].bar(b, row_piano(SBROWS[i], 5, PV[i], 0.66))
        pn(PLH[0], b, PLB[i]); pn(PLH[1], b, PLM1[i]); pn(PLH[2], b, PLM2[i])
    elif i == 8:                                                      # のこった音を主音に下ろして、A1 へ（和音はばらして置く）
        pn(PR[0], b, [(0, 14, "G4", 74)]); pn(PLH[0], b, [(0, 16, "G2", 80)]); pn(PLH[1], b, [(1, 15, "D3", 58)]); pn(PLH[2], b, [(2, 14, "A#3", 60)])
PRS = (((0, 6), (6, 10)), ((4, 12),), ((0, 8), (10, 6)), ((6, 10),))                 # ピアノの和音を置く所（16分の位置, 長さ）。小節ごとに変える
def pacc(b, rs, ls=((0, 16),), rv=58, lv=68, center=62):
    """ピアノの伴奏: 右手＝和音3音（rs の位置に置いて、のばす）・左手＝低い音（ls。2つめはオクターブ上）"""
    va = sorted(voice(S.chords[b], center, 3)); lo = low(b, 36)
    for j in range(3): pn(PR[j], b, [(i_, L_, N(va[j]), rv + 5 * (j == 2) - 5 * (k > 0)) for k, (i_, L_) in enumerate(rs)])
    if ls: pn(PLH[0], b, [(i_, L_, N(lo + 12 * (k % 2)), lv - 8 * (k % 2)) for k, (i_, L_) in enumerate(ls)])
_PCN = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def nshift(text, semis):
    """音名の並び（音名:拍!）を、半音で移す"""
    out = []
    for x in text.split():
        if x.startswith("R"): out.append(x); continue
        nm, rest = x.split(":", 1); m = _re.match(r"([A-G])([#b]?)(-?\d)", nm)
        out.append(f"{N(_PCN[m[1]] + (1 if m[2] == '#' else -1 if m[2] == 'b' else 0) + 12 * (int(m[3]) + 1) + semis)}:{rest}")
    return " ".join(out)
# フック3 のロックのリフ（3・3・2 で根音を刻んで、上へ跳ねる）。左右の歪んだギターとベース（1オクターブ下）が同じ線を弾く
RF = {"Cm9": "C3:0.75! C3:0.75 C3:0.5 A#2:0.5 C3:0.5 G3:0.5! D#3:0.5", "Bb/D": "D3:0.75! D3:0.75 D3:0.5 A#2:0.5 D3:0.5 A#3:0.5! F3:0.5", "Ebmaj7": "D#3:0.75! D#3:0.75 D#3:0.5 A#2:0.5 D#3:0.5 A#3:0.5! G3:0.5",
      "F": "F3:0.75! F3:0.75 F3:0.5 C3:0.5 F3:0.5 C4:0.5! A3:0.5", "Am7b5": "A2:0.75! A2:0.75 A2:0.5 G2:0.5 A2:0.5 D#3:0.5! C3:0.5", "D7": "D3:1! R:0.5 D3:0.5 F#3:0.5! A3:0.5 C4:1!"}
def riff(b, text=None):
    text = text or RF[S.chords[b]]; DL.line(0, b * 4, text); DR_.line(0, b * 4, text); BASS.bar(b, nshift(text, -12))
# フック2 の声の切れはし（「つかない」の合いの手の形: 休みから入って、高い音を1つ強く）
HK2 = ["R:0.5 1:0.5 1:0.5 5:0.5! 4:1 R:1", "R:0.5 1:0.5 1:0.5 5:0.5! 3:1 R:1", "3:0.5 R:0.5 4:0.5 5:0.5! R:0.5 4:0.5 3:0.5 1:0.5", "R:4",
       "R:0.5 1:0.5 1:0.5 5:0.5! 4:0.5 5:0.5 R:1", "R:0.5 1:0.5 1:0.5 5:0.5! 3:0.5 5:0.5 R:1", "6:0.5! R:0.5 6:0.5 4:0.5 R:0.5 6:0.5 1':1!", "R:4"]
# ピアノのソロ（8小節）: 休みから入る・3・3・2・16分のかけ上がり。右手はオクターブで重ねる
SOLO = ["R:0.5 5,:0.5 1:0.5 3:0.5! 2:0.25 3:0.25 5:1! R:0.5", "4:0.75! 3:0.75 1:0.5 R:0.5 7,:0.5 1:0.5 3:0.5", "5:0.5! R:0.25 5:0.25 6:0.5 5:0.5 3:0.5 4:0.5 5:1", "4:1.5! 2:0.5 R:0.5 1:0.25 2:0.25 4:0.25 5:0.25 7:0.5!",
        "1':1! 5:0.5 3:0.5 R:0.5 4:0.5 3:0.5 1:0.5", "R:0.5 3:0.5 5:0.5 3:0.5! 7,:0.75 1:0.75 3:0.5", "6:0.5! 4:0.5 2:0.5 1:0.5 6,:0.5 1:0.5 2:0.5 4:0.5", "5:1! #7:0.5 5:0.5 2':2!"]
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
def fx_ev(b, at, key, L, vel, tr=None): (tr or FX).ev.append((b * 4 + at, L, f"{key}:{L:g}%{vel}"))   # 小節をまたいで鳴らす音（雨など）

ST_ROCK = ("D-D-D-D-D-D-D-D-", "D-D-D-D-D-D-D-Du")
PD = ("X--X--X-..x-X---", "X--X--X-x--X--x-", "X--X--X-..x-X---", "X-x-..X-X--X-x--")
KR = ("X.....X...X.....", "X.........X..X..", "X.....X...X.....", "X..X......X.....")           # ヒップホップ（半分の速さ）
SR_ = ("........X.......", "........X......o", "........X.......", "........X.....o.")
HR = ("x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.x.", "x.x.x.x.x.xxxxx.", "x.x.xxx.x.x.x.O.")
R808 = ("X-----x---x-----", "X---------x-x---", "X-----x-----x---", "X-------x-x-----")

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "フック1":                                                # 雨。最後のサビの旋律を、ピアノで先に（歌と同じ高さ。右手＝旋律と和音・左手＝低い音と和音）
        if i == 0: fx_ev(b, 0, RAIN, 40, 60)
        piano_intro(b, i)
        chord(PADS, b, "o---------------" if i < 8 else "x---------------", 62)
        if i >= 4: sub(b, "x---------------")
        if i == 8: clean(b, "D---------------"); D.set(b, "X.......x.......", NO, "..x...x...x...x.")
        if i == 9: clean(b, "D-------d---d-u-"); D.set(b, "X.......x...x...", "............x.xX", "..x...x...x.....")
        if i == 7: FXB.add(b, 2, "rev", 2)
    elif n == "A1":                                                  # 雨やどり: 歌・クリーンのギター・パッド・小さな4つ打ち
        if i == 0: fx_ev(b, 0, RAIN, 24, 50)
        clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2]); chord(PADS, b, "o---------------", 62); sub(b, "x---------------")
        if not last: D.set(b, "X.......x.......", NO, "..x...x...x...x.")
        else: D.set(b, "X...............", "............x.xX", "..x...x.........")
    elif n == "ラップ1":                                              # 喫茶店: 半分の速さ。808 が半音ずつ下がる。ドラムと 808 と声だけに近い
        if i < 9:
            D.set(b, KR[i % 4], SR_[i % 4], HR[i % 4]); b808(b, R808[i % 4])
            if i % 3 == 2: CEL.bar(b, mv(("R:3 5,:0.5? 3:0.5", "R:3 1:0.5? 5:0.5", "R:2.5 5:0.5? 3:0.5 1:0.5")[i // 3], 5, 72))     # 句の終わりに、チェレスタがひとこと
            if i in (0, 4): chord(CHD, b, "o---------------", 67)
        else:                                                         # 10小節め: 2拍で止まり、火花が走って、ピンを抜く「かちっ」
            D.set(b, "X...X...........", "....X...........", "x.x.x...........")
            b808(b, "X-----.........."); FX.bar(b, f"R:1 {FUSE}:2.5%85 {PIN}:0.5%105")
    elif n == "サビ1":                                                # ロック × Kawaii: 歪んだギターの8分・指弾きのベース・曲がって入る和音
        GD.drums(D, b, i)
        if i % 4 == 0 or i in (5, 10): put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
        if i in (4, 9): D.S[b] = "....X.......X.XX"
        hold = i in (4, 14); stop = i in (9, 15)
        if hold: dist(b, "D---------------", "D---------------"); bass(b, "X-------x---x-x-")
        elif stop: dist(b, "D-D-D-D-........", "D-D-D-D-........"); bass(b, "x-x-x-x-........")
        else: dist(b, ST_ROCK[i % 2], ST_ROCK[(i + 1) % 2]); bl(b, BR[i % 4])
        chord(BEND, b, "X-------X-------" if not (hold or stop) else "X---------------", 64)
        if not (hold or stop): chord(CHD, b, PD[i % 4], 69)
        if i == 0: STAR.bar(b, "D6:2%110 R:2"); FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i == 4: CHOP.bar(b, mv("R:1.5 5:0.5 3:0.5 5:0.5! R:1", 4, 72))                # のばす音のうしろで「な・な・な」
        if i == 9: CHOP.bar(b, mv("5:0.5! R:0.5 5:0.5 3:0.5 R:2", 4, 72))
        if i == 14: CHOP.bar(b, mv("R:1.5 2:0.5 4:0.5 5:0.5! R:1", 4, 72))
        if i == 15: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.....", h="x.x.x.x.........", t="..........12.3.4", c=NO)); FXB.add(b, 2, "down", 2)
    elif n == "サビH1":                                               # ヒップホップ（半分の速さ）: 808・細かいハイハット・曲がって入る和音・クリーンのギター
        if i < 11:
            D.set(b, ("X.....X...X.....", "X...X.....X..X..")[i % 2], SR_[i % 4], HR[(i + 1) % 4]); b808(b, R808[(i + 2) % 4]); sub(b, "X---------------")
            chord(BEND, b, "X---------x-----" if i % 2 == 0 else "X-----x---------", 64); clean(b, "D-------....d-u-" if i % 2 == 0 else "D-------........")
            if i == 0: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15)); FXB.add(b, 0, "impact", 2)
            if i in (1, 5): CHOP.bar(b, mv("R:3 5:0.5 1':0.5!", 4, 72))
            if i == 7: CHOP.bar(b, mv("5:0.5! R:0.5 5:0.5 3:0.5 R:0.5 5:0.5 1':1!", 4, 72)); CEL.bar(b, mv("R:2 5,:0.5? 1:0.5 3:0.5 5:0.5", 5, 72))
        else:                                                         # おわり（参考はここで終わる）: 1拍めだけ鳴らして、のばす
            D.set(b, "X...............", NO, NO); b808(b, "X-----------...."); chord(BEND, b, "X-----------....", 64); clean(b, "D---------------")
    elif n == "B":                                                   # 夜のプール: ピアノ（まばら）・パッド・サブ・しずく。ドラムなし。伴奏はステムで、水の中のようにこもらせる
        chord(PADS, b, "o---------------", 60); sub(b, "x---------------")
        pacc(b, ((8, 8),) if i % 2 == 0 else ((6, 10),), rv=54, lv=64)
        if i in (1, 5): CEL.bar(b, mv("R:2.5 5:0.5? 1':1?", 5, 60))
        if i in (0, 4): FXB.add(b, 0, "bubble", 2)
        if i == 7: FXB.add(b, 2, "rev", 2); D.set(b, NO, "............x.xX", NO)
    elif n == "フック2":                                              # 声の切れはしのフック: 半分の速さ（808・細かいハイハット）＋曲がって入る和音・きらきらした和音
        if i < 7: D.set(b, ("X.....X...X.....", "X...X.....X..X..")[i % 2], SR_[i % 4], HR[(i + 2) % 4])
        else: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.XXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "riser", 2)
        b808(b, R808[i % 4]); sub(b, "X---------------")
        chord(BEND, b, "X-----X---x-----" if i % 2 == 0 else "X---------X-----", 64); chord(CHD, b, PD[i % 4], 69)
        if HK2[i] != "R:4": CHOP.bar(b, mv(HK2[i], 4, 72))
        if i == 0: CRASH(b); FXB.add(b, 0, "impact", 2); STAR.bar(b, "D6:2%110 R:2")
        if i == 3: CEL.bar(b, mv("R:1 5,:0.5? 1:0.5 3:0.5 5:0.5 1':1", 5, 72))
    elif n == "ソロ":                                                 # ピアノのソロ: ロックの8ビート・歪んだギターはのばす（ピアノの場所をあける）
        GD.drums(D, b, i)
        if i % 4 == 0: CRASH(b)
        dist(b, "D---------------" if i % 2 == 0 else "D-----D---------", "D---------------" if i % 2 == 0 else "D-----D---------"); bl(b, BR[i % 4])
        chord(BEND, b, "X-------X-------", 64)
        PR[0].bar(b, mv(SOLO[i], 4, 88)); PR[1].bar(b, mv(SOLO[i].replace("!", ""), 5, 60))
        pn(PLH[0], b, [(0, 6, N(low(b, 36)), 86), (6, 10, N(low(b, 36) + 12), 72)])
        if i == 0: STAR.bar(b, "G6:2%110 R:2"); FXB.add(b, 0, "impact", 2)
        if i == 7: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.....", h="x.x.x.x.........", t="..........12.3.4", c=NO)); FXB.add(b, 2, "down", 2)
    elif n == "A2":                                                  # お祭り: 前半は A1 と同じ（クリーンのギター・パッド・小さなキック）。後半はベースとドラムが入って、遠くで花火
        if i < 8:
            clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2]); chord(PADS, b, "o---------------", 62); sub(b, "x---------------")
            if i != 7: D.set(b, "X.......x.......", NO, "..x...x...x...x.")
            else: D.set(b, "X.......x...x...", "............x.xX", "..x...x...x.....")
        elif i < 14:
            clean(b, ("D---d-u-d-u-d-u-", "D-u-d---d-u-d---")[i % 2]); bl(b, ("X-----x-f---o---", "X-----x-o---f-a-")[i % 2]); chord(PADS, b, "x---------------", 62)
            D.set(b, ("X.....X.X.......", "X.....X...X.....")[i % 2], "....X.......X...", "x.x.x.x.x.x.x.x." if i % 4 != 3 else "x.x.x.x.x.x.x.O.")
            pacc(b, ((4, 4), (10, 6)), ls=(), rv=60, center=66)
            if i == 8: CRASH(b); STAR.bar(b, "R:2 D6:2%72"); FXB.add(b, 2, "kira", 2)                  # 遠くで上がる、最初の音
            if i == 11: STAR.bar(b, "G6:2%72 R:2")
        elif i == 14: clean(b, "D---------------"); chord(PADS, b, "x---------------", 62); bass(b, "X---------------"); D.set(b, "X...............", NO, NO)
        else: chord(PADS, b, "o---------------", 62)                    # 「目を閉じた」: パッドと歌だけ
    elif n == "ラップ2":                                              # 半分の速さ。5小節め＝「訓練」3回に合わせて打つ／7小節め＝キックだけ（心臓）／8小節め＝止まる
        if i == 4: D.set(b, "X.....X.....X...", "......X.....X...", "x.x.x.x.x.x.x.x."); b808(b, "X-----X-----X---")
        elif i == 6: D.set(b, "X..X....X..X....", NO, NO); chord(PADS, b, "x---------------", 62)
        elif i == 7: D.set(b, "X...............", "X...............", NO); b808(b, "X---............")
        else: D.set(b, KR[(i + 1) % 4], SR_[(i + 1) % 4], HR[(i + 2) % 4]); b808(b, R808[(i + 1) % 4])
        if i in (0, 2): chord(CHD, b, "o---------------", 67)
        if i in (1, 3, 5): CEL.bar(b, mv(("R:3 5,:0.5? 3:0.5", "R:3 1:0.5? 5:0.5", "R:2.5 5:0.5? 3:0.5 1:0.5")[i // 2], 5, 72))
        if i in (4, 5): chord(BEND, b, "x---------------", 64)
    elif n == "サビH2":                                               # 半分の速さ。後半は歪んだギターがのびる。9小節めで止まって、ピンを抜く音。あと3小節は火花が走る
        if i < 8:
            D.set(b, ("X.....X...X.....", "X...X.....X..X..")[i % 2], SR_[i % 4], HR[(i + 1) % 4]); b808(b, R808[(i + 2) % 4]); sub(b, "X---------------")
            chord(BEND, b, "X---------x-----" if i % 2 == 0 else "X-----x---------", 64); clean(b, "D-------....d-u-" if i % 2 == 0 else "D-------........")
            if i >= 4: dist(b, "D---------------", "D---------------")
            if i == 0: CRASH(b); FXB.add(b, 0, "impact", 2)
            if i == 3: CHOP.bar(b, mv("5:0.5! R:0.5 5:0.5 3:0.5 R:0.5 5:0.5 1':1!", 4, 72))
        elif i == 8: D.set(b, "X...............", NO, NO); b808(b, "X---............"); FX.bar(b, f"R:2 {PIN}:0.5%110 R:1.5")
        else:
            j = i - 9; FX.bar(b, f"{FUSE}:4%{(70, 88, 106)[j]}"); chord(BEND, b, ("o---------------", "x---------------", "X-----------....")[j], 64)
            D.set(b, "X...X...X...X..." if j < 2 else "X...X...X.......", (NO, "x.x.x.x.x.x.x.x.", "xxxxxxxxXXXX....")[j], NO)
            if j == 1: FXB.add(b, 0, "riser", 4)
            if j == 2: FXB.add(b, 0, "riser", 3)
    elif n == "サビ別":                                               # 花火: 全部の音。流れ星が2小節ごとに上がる。いちばん高い音（F5）は2小節め
        if i < 7: GD.drums(D, b, i); dist(b, ST_ROCK[i % 2], ST_ROCK[(i + 1) % 2]); bl(b, BR[i % 4]); chord(CHD, b, PD[i % 4], 69)
        else: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.....", h="x.x.x.x.........", t="..........12.3.4", c=NO)); dist(b, "D-D-D-D-........", "D-D-D-D-........"); bass(b, "x-x-x-x-........")
        if i % 2 == 0 and i < 7: CRASH(b); STAR.bar(b, ("D6:2%110 R:2", "R:1 G6:2%110 R:1")[(i // 2) % 2])
        chord(BEND, b, "X-------X-------" if i < 7 else "X---------------", 64); sub(b, "X---------------")
        if i in (0, 4): FXB.add(b, 0, "impact", 2)
        if i == 0: FXB.add(b, 0, "subdrop", 2)
    elif n == "フック3":                                              # ロックのリフ（12小節）: 4小節＝ギターとベースとドラム → 曲がって入る和音 → 声の切れはしのフック。最後にピンを抜く音
        GD.drums(D, b, i)
        if i % 4 == 0: CRASH(b)
        riff(b, "F3:0.75! F3:0.75 F3:0.5 F3:0.5! F3:0.5! F3:0.5! R:0.5" if i == 11 else None)
        if i >= 4: chord(BEND, b, "X-------X-------" if i < 11 else "X-----------....", 64)
        if i >= 8:
            chord(CHD, b, PD[i % 4], 69) if i < 11 else None
            if HK2[i - 8] != "R:4": CHOP.bar(b, mv(HK2[i - 8], 4, 72))
        if i == 0: FXB.add(b, 0, "impact", 2)
        if i == 7: D.S[b] = "....X.......X.XX"
        if i == 11: put_bar(D, b, dict(k="X...X...X.......", s="x.x.xxxxXXXX....", h=NO, t=NO, c=NO)); FXB.add(b, 0, "riser", 3); FX.bar(b, f"R:3 {PIN}:0.5%110 R:0.5")
    elif n == "ドロップ":                                             # 前奏の旋律が、ピアノのオクターブで帰ってくる（8小節）→ 海に沈む（4小節: 音がへって、ステムでこもらせる。雨が戻る）
        if i < 8:
            GD.drums(D, b, i); dist(b, ST_ROCK[i % 2], ST_ROCK[(i + 1) % 2]); bl(b, BR[i % 4]); chord(BEND, b, "X-------X-------", 64); chord(CHD, b, PD[i % 4], 69); sub(b, "X---------------")
            PR[0].bar(b, row_piano(SBROWS[i], 5, PV[i])); PR[1].bar(b, row_piano(SBROWS[i], 4, PV[i], 0.8)); pn(PLH[0], b, [(0, 16, N(low(b, 36)), 88)])
            if i % 2 == 0: CRASH(b)
            if i in (0, 4): FXB.add(b, 0, "impact", 2); STAR.bar(b, "D6:2%110 R:2")
            if i == 0: FXB.add(b, 0, "subdrop", 2)
            if i == 7: D.S[b] = "....X.......X.XX"
        else:
            j = i - 8
            D.set(b, "X.......X......." if j < 2 else "X...............", "....X.......X..." if j == 0 else NO, NO)
            if j < 2: dist(b, "D---------------", "D---------------")
            bass(b, "X---------------"); sub(b, "X---------------"); chord(PADS, b, "x---------------", 62)
            if j < 3: chord(BEND, b, "x---------------", 64)
            if j == 0: CRASH(b); FXB.add(b, 0, "subdrop", 2)
            if j in (1, 3): FXB.add(b, 0, "bubble", 2)
            if j == 2: fx_ev(b, 0, RAIN, 48, 52, FX2)
    elif n == "おわり":                                               # ピアノと歌（8小節）→ パッドとサブとしずく → 17小節めからテンポを落とす → 「きみに 会え」で切れて、雨だけ
        if i < 19:
            pacc(b, PRS[i % 4] if i < 18 else ((0, 12),), ((0, 16),) if i % 2 == 0 else ((0, 10), (10, 6)), rv=56 + (4 if i >= 8 else 0), lv=66)
            if i >= 8: chord(PADS, b, "o---------------", 62)
            if 8 <= i < 17: sub(b, "x---------------")
            if i in (9, 13): CEL.bar(b, mv("R:2.5 5:0.5? 1':1?", 5, 60))
            if i in (14, 15): clean(b, "D---------------")
            if i == 8: fx_ev(b, 0, RAIN, 48, 55)
FXB.write()
for _st in (SL, SR, DL, DR_): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: Kawaii future bass × ロック × ヒップホップ（148・ト短調）。重音テト（クリアが本線・3つ重ね＋声の FX）。"
          "雨の中、最後のサビの旋律をピアノで先に聞かせて始まる。ドロップでその旋律がピアノのオクターブで帰り、最後は海に沈むようにこもって、ピアノと歌で終わる（「きみに 会え」で切れる）。ラップは半分の速さで、808 が半音ずつ下がる。ピンを抜く音を合図に、歪んだギターのサビへ。"
          "場面の並び・長さ・句の形は、くじ（form_dice.py・種 121702）。シンセと効果音（雨・ピンを抜く音・火花）は自作")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, TETO_VOICES
path = _sys.argv[1]
js = load(path)
def _vel_safe(st, js):
    for s_, tr in enumerate(st.tr):
        want = [v for _, v in sorted(st.vel[s_], key=lambda x: x[0])]
        for p_ in js["parts"]:
            if p_.get("role") != tr.role or not want: continue
            nn = [t for t in p_["notes"].split() if not t.startswith("R") and "%" not in t]
            if len(nn) != len(want): print(f"  強さを付けなかった弦: {tr.role}（{len(nn)} 音 / {len(want)}）"); continue
            out, k = [], 0
            for t in p_["notes"].split():
                if t.startswith("R") or "%" in t: out.append(t); continue
                out.append(f"{t}%{want[k]}"); k += 1
            p_["notes"] = " ".join(out)
for _st in (SL, SR, DL, DR_): _vel_safe(_st, js)
save(path, js)
if VOCAL:
    backing(path, 0.9)
    def tune(x):                                                       # 調声（この曲用）: ラップは飾らずまっすぐ・短く。サビは頭をしゃくって、のばす音をゆらす
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "pre": return mk + ("!" if x["head"] else "")
        if k == "verse":
            if x["head"]: mk += "/"
            if x["tail"] and L_ >= 0.75: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "/"
            if up and x["midi"] >= x["prev"] + 7: mk += "!/"              # 高い音を1つだけ強く
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "outro"):
            if L_ >= 1: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 0, "chorus": 16, "bridge": 8, "outro": 10, "intro": 8, "drop": 8, "break": 8},
                 scoop=0.14, slash=0.4, vib_min_beats=1.0, vib_start=0.4, auto=0.45, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.06, "pre": -0.02, "chorus": 0.14, "bridge": -0.2, "outro": -0.14}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_.startswith("フック"): continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] - (0.05 if n_.startswith("サビH") else 0)
            dyn += [[st, bs - 0.04], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.24} for n_, b0, L_, k_ in S.scenes if k_ == "chorus"]
    save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    if "サビ別" in SC: harmony(path, S, [("サビ別", 0, None, KA)], steps=2, vol=0.2)          # 花火のサビだけ、3度下の声を重ねる（場面が無い時は作らない。空の声は書き出しで落ちる）
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 声の3つ重ね（2026-12-17 人間「テトボイスは3重FXで」。パンくずの星座と同じやり方）: クリアの本線に、同じ旋律のキュート（少し左）とウィスパー（少し右）を小さく重ねる。
    #   ゆれの速さと人間らしい高さのずれを声ごとに変えて、ぴったり重なりすぎないようにする
    main = js["vocals"][0]; new = []
    for v_, vol_, pan_, rate_, hp_ in (("cute", 0.36, -0.2, 5.4, 0.85), ("whisper", 0.3, 0.2, 5.9, 0.95)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_])); lay.update({"volume": vol_, "vibratoRate": rate_, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.3, "pan": pan_}); new.append(lay)
    # 声の FX: ①サビは1オクターブ下の声（クール）をうすく重ねて土台に ②本線の残響を少し深く（空間系。エコーは使わない）
    lowv = _copy.deepcopy(main); lowv.update(_copy.deepcopy(TETO_VOICES["cool"]))
    rngs = [(b0 * S.beats, (b0 + L_) * S.beats) for n_, b0, L_, k_ in S.scenes if k_ == "chorus"]
    out = []; t = 0.0
    for tok in main["notes"].split():
        m = _re.match(r"^([A-G][b#]?)(-?\d)([^:]*):([0-9.]+):(.+)$", tok); L_ = float(tok.split(":")[1])
        if m and any(a - 1e-6 <= t < b_ for a, b_ in rngs): out.append(f"{m.group(1)}{int(m.group(2)) - 1}{m.group(3).replace('/', '').replace('!', '')}:{m.group(4)}:{m.group(5)}")
        else: out.append(f"R:{L_:g}")
        t += L_
    lowv.update({"notes": " ".join(out), "volume": 0.2, "pan": 0.0, "reverb": 0.35, "vibrato": 10, "vibratoMap": [], "dynamics": []})
    js["vocals"] += new + [lowv]; main["reverb"] = 0.32
    print("  声の重ね: クリア（本線）＋キュート 0.36（左寄り）＋ウィスパー 0.3（右寄り）＋サビだけ1オクターブ下のクール 0.2")
    save(path, js)
js = load(path); drum_center(js)
if "おわり" in SC: js["rit"] = {"bar": S.nb - 4, "bars": 4, "to": 0.7}                         # 終わり: 4小節かけてテンポを落とす
GD.apply(js); js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["diGuitar"] = "emily"
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("patch") in ("kfbKawaiiSub", "kfb808Slide"): p_["lockToKick"] = True
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
