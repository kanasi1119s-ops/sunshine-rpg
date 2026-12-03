# MN 02「言いかけの二文字」（仮）Two Letters I Almost Said — 重音テト（キュートで通す）のボカロ。2ステップ（UK ガラージ）× J-POP。128・イ長調。約4分20秒。
# 2026-12-03 人間「ボカロ曲を作りましょう。コンセプトは好きって言いたい。あとはおまかせ。」
# 形: くじ（tools/vt3/form_dice.py --skeleton 1214 270 128）の骨組みのまま。始まり＝いちばん静かな場面／終わり＝テンポを落として終わる。リズムの取り方＝2ステップ（主）・はねる16分（Aメロ）。
#   帰り道（静か6・低い音から跳ぶ）→ A1（16・休みから入って最後をのばす）→ サビ1（別の和音12・高い音から下りる）→ ソロ（8）→ 早口（10・2小節の句）
#   → B（12・連打してから跳ぶ）→ 立ち上げ（8）→ サビ2（別の和音16・2小節の句）→ サビ3（8・1小節の短い句をたたみかける）→ A2（8・小節のまん中から入る）
#   → サビ4（8・1拍早く食って入る）→ A3（12・2小節の句）→ 静けさ（6・休みから入って最後をのばす）→ ドロップ（8）→ おわり（2・テンポを落とす）
# 物語: 「好き」の二文字が毎日のど元まで来るのに言えない。帰り道・通話・明日こそ……。最後に、テトがひとりで初めて「すき」と歌う。
# この曲だけの音: グラスベルの「す・き」の2音（E5→C#5・下がる3度）。サビのたびに楽器だけで鳴り、歌では一度も言わない。最後の1小節だけ、テトがこの2音で「すき」と歌う。
# 歌詞: 曲名の言葉はそのまま歌わない。「っ」と「ー」は使わない（人間 2026-11-30）。「すき」は最後まで取っておく。
# 音色（ほかの曲と変える）: 2ステップのオルガンの和音（kfbCharmOrgan）・ガラスの電子ピアノ・フューチャーサックスのソロ・グラスベル・ゆれるベース。
# 学び（2026-12-03）を最初から: 旋律は lead／チャンネル15まで（和音のパートは pan をそろえる）／前奏は場面の音量で持ち上げない／役割名に「リード」「旋律」を入れない。
from kp10_lib import *
import os as _os, random
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("87", "nimoji", "言いかけの二文字（仮）", "Two Letters I Almost Said", 128, 4, "A", "major", "2ステップ × J-POP（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.35
KA = Key("A", "major")                         # oct 3 で 1 = A3
V_CH = ["Dmaj9", "C#m7", "F#m9", "Fmaj7"]       # Ⅳ → Ⅲm → Ⅵm → ♭Ⅵ（ふっと横にずれる）
C1 = ["Bm9", "E6", "C#m7", "F#m9", "Dmaj9", "Dm6", "Amaj9", "E7sus4"]    # 別の和音のサビ（Ⅳ → Ⅳm で一瞬くもる）
C2 = ["Dmaj9", "E6", "C#m7", "F#m9"]
B_CH = ["Bm7", "C#m7", "Dmaj7", "E6"]
S.scene("帰り道", 6, "intro", ["Amaj9", "Dmaj9", "Amaj9", "Dmaj9", "Bm9", "E7sus4"])
S.scene("A1", 16, "verse", V_CH * 4)
S.scene("サビ1", 12, "chorus", C1 + C1[:4])
S.scene("ソロ", 8, "solo", V_CH * 2)
S.scene("早口", 10, "verse", ["F#m9", "F#m9", "Dmaj9", "Dmaj9", "Bm9", "Bm9", "C#m7", "C#m7", "Dmaj9", "E7sus4"])
S.scene("B", 12, "pre", B_CH * 3)
S.scene("立ち上げ", 8, "pre", ["Bm9", "C#m7", "Dmaj9", "E7sus4"] * 2)
S.scene("サビ2", 16, "chorus", C1 * 2)
S.scene("サビ3", 8, "chorus", C2 * 2)
S.scene("A2", 8, "verse", V_CH * 2)
S.scene("サビ4", 8, "chorus", C2 * 2)
S.scene("A3", 12, "verse", V_CH * 3)
S.scene("静けさ", 6, "bridge", ["Dmaj9", "Dm6", "Amaj9", "Amaj9", "Bm9", "E7sus4"])
S.scene("ドロップ", 8, "drop", C2 * 2)
S.scene("おわり", 2, "outro", ["Amaj9", "Amaj9"])
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DUCK = globals().get("DUCK", 0.35)
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 歌（1 = A3。A3〜E5 の中で）=================
V = Voice(S, vol=0.17, delay=0.25, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
SG.sing("帰り道", [R_, R_, ("x.......x-------", "1 6", "ねえ"), R_, ("x.......x-------", "2 7", "あの"), R_])
a6, a7 = "....x.x.x.x.x.x-", "..x.x.x.x.x.x.x-"
SG.sing("A1", [(a6, "3 3 4 5 6 5", "かえりみちの"), (a6, "5 5 6 5 3 2", "まがりかどで"), (a6, "3 4 5 4 3 1", "のどでとまる"), R_,
               (a6, "3 3 4 5 6 5", "またあしたと"), (a6, "6 6 5 6 1' 7", "てをふるきみ"), (a6, "6 5 4 3 2 3", "わらいかえす"), R_,
               (a6, "5 5 6 1' 7 6", "ほんとうはね"), (a6, "6 6 5 6 5 3", "いいたいこと"), (a6, "3 4 5 6 5 5", "ふたつだけの"), R_,
               (a6, "3 3 4 5 6 5", "ちいさなおと"), (a7, "5 6 1' 7 6 5 3", "てのひらのなか"), (a6, "3 2 1 2 3 3", "にぎりしめた"), R_])
c6, c4 = "x.x.x.x.x.x-....", "x.x.x.x---------"
SG.sing("サビ1", [(c6, "3' 2' 1' 7 6 5", "いいたいのに"), (c6, "2' 1' 7 6 5 3", "いえないまま"), (c6, "1' 7 6 5 6 5", "にもじだけが"), R_,
                 (c6, "3' 3' 2' 1' 7 6", "のどのおくで"), (c6, "2' 2' 1' 7 6 5", "ひかるたまに"), (c6, "6 5 6 7 1' 1'", "まるくとけた"), R_,
                 (c6, "3' 2' 1' 7 1' 2'", "あしたこそは"), (c6, "3' 2' 1' 7 6 5", "きみのまえで"), (c4, "6 7 1' 1'", "ちゃんとね"), R_])
p10, p3 = "x.xxx.xx.xx.xx..", "x.x.x-----------"
SG.sing("早口", [(p10, "5 5 5 6 5 3 5 5 6 5", "けさのよほうはあめで"), (p3, "6 5 3", "ぬれた"), (p10, "6 6 6 1' 6 5 6 6 1' 6", "かばんのなかのでんわ"), (p3, "5 3 2", "しずか"),
                 (p10, "5 5 5 6 5 3 5 5 6 5", "よるのつうわのむこう"), (p3, "6 1' 6", "わらう"), (p10, "1' 1' 1' 2' 1' 6 1' 1' 2' 1'", "きみのなまえよぶたび"), (p3, "6 5 6", "ねつが"),
                 (p10, "5 5 5 6 5 3 5 5 6 5", "あしたいうよきめたよ"), (p3, "1' 6 5", "たぶん")])
r6 = "x.x.x.x.x.x-----"
SG.sing("B", [(r6, "3 3 3 3 6 5", "まよいながら"), (r6, "4 4 4 4 1' 7", "ことばさがす"), (r6, "5 5 5 5 2' 1'", "このきもちを"), R_,
              (r6, "3 3 3 3 6 5", "かくしたまま"), (r6, "4 4 4 4 1' 7", "いられないよ"), (r6, "5 5 5 5 3' 2'", "きめたんだよ"), R_,
              (r6, "6 6 6 6 2' 1'", "ふるえるこえ"), (r6, "7 7 7 7 3' 2'", "それでもいい"), (r6, "1' 1' 1' 1' 4' 3'", "つたえたいの"), R_])
s7, s5 = "..x.x.x.x.x.x.x.", "x.x.x.x.x-------"
SG.sing("サビ2", [(s7, "5 6 1' 3' 2' 1' 6", "いいたいのにね"), (s5, "5 6 5 3 2", "いえないよ"), (s7, "6 1' 2' 3' 2' 1' 7", "ひかるにもじが"), (s5, "6 7 1' 7 6", "とけていく"),
                 (s7, "5 6 1' 3' 2' 1' 6", "あしたこそはね"), (s5, "5 6 5 3 2", "まえをむく"), (s7, "6 1' 2' 4' 3' 2' 1'", "きみのまえでは"), (s5, "2' 1' 7 6 5", "ちいさくて"),
                 (s7, "5 6 1' 3' 2' 1' 6", "いいたいのにね"), (s5, "5 6 5 3 2", "いえないよ"), (s7, "6 1' 2' 3' 2' 1' 7", "ことばのかわり"), (s5, "6 7 1' 7 6", "わらいあう"),
                 (s7, "5 6 1' 3' 2' 1' 6", "ふたつのおとが"), (s5, "5 6 5 3 2", "むねでなる"), (s7, "6 1' 2' 4' 3' 2' 1'", "いつかとどけと"), (s5, "2' 3' 2' 1' 1'", "ねがうよる")])
t6 = "x.x.x...x.x.x---"
SG.sing("サビ3", [(t6, "3' 3' 2' 3' 3' 2'", "あのねあのね"), (t6, "1' 1' 7 1' 1' 7", "きいてきいて"), (t6, "6 6 5 6 6 5", "ねえねえねえ"), (t6, "5 5 3 5 5 6", "まだまだまだ"),
                 (t6, "3' 3' 2' 3' 3' 2'", "あのねあのね"), (t6, "1' 1' 7 1' 1' 7", "きいてきいて"), (t6, "6 1' 2' 3' 2' 1'", "こころのなか"), (t6, "2' 1' 7 6 5 5", "ふたつのおと")])
m5, m6 = "......x.x.x.x.x-", "......x.xxx.x.x-"
SG.sing("A2", [(m6, "3 3 4 5 6 5", "つないだまま"), (m6, "5 5 6 5 3 2", "なにもいわず"), (m5, "3 4 5 6 5", "きみのいき"), (m5, "6 5 4 3 2", "きこえるよ"),
               (m6, "3 3 4 5 6 5", "ねむいこえで"), (m6, "6 6 5 6 1' 7", "またあしたね"), (m6, "6 5 4 3 2 3", "いえずにいた"), (m6, "3 4 5 6 5 5", "にもじのこと")])
pk, l7, l8 = "............x.x.", "x.x.x.x.x.x.x---", "x.x.x.x.x.x.x.x-"
SG.sing("サビ4", [(pk, "5 6", "ねえ"), (l7, "1' 3' 2' 1' 7 6 5", "いいたいのにね"), (pk, "6 7", "ほら"), (l8, "1' 2' 3' 2' 1' 7 6 5", "ことばのかわりに"),
                 (pk, "5 6", "あと"), (l7, "1' 3' 2' 1' 7 6 6", "すこしのゆうき"), (pk, "6 7", "あの"), (l7, "1' 2' 3' 2' 1' 7 1'", "ふたつのおとを")])
q6, q3 = "x.x.x.x.x.x-----", "x.x.x-----------"
SG.sing("A3", [(q6, "3 3 4 5 6 5", "あしたのあさ"), (q3, "6 5 3", "はれる"), (q6, "5 5 6 5 3 2", "おなじかどで"), (q3, "3 2 1", "まつよ"),
               (q6, "3 4 5 6 5 4", "かぜがほどく"), (q3, "3 4 5", "むすび"), (q6, "6 6 5 6 1' 7", "にもじだけを"), (q3, "6 5 6", "かかえ"),
               (q6, "5 5 6 1' 7 6", "きみのまえで"), (q3, "6 5 3", "いきを"), (q6, "3 4 5 6 5 5", "ちいさくすう"), (q3, "5 6 1'", "いくよ")])
w5 = "....x.x.x.x.x---"
SG.sing("静けさ", [R_, (w5, "3 4 5 6 5", "いきをすう"), R_, (w5, "5 6 1' 2' 1'", "いまいうよ"), R_, R_])
SG.sing("おわり", [("x-------x-------", "5' 3'", "すき"), R_])                                  # 最後に初めて歌う「すき」（ベルの2音と同じ E5 → C#5）
assert not SG.BAD, SG.BAD

# ================= 音色（13 チャンネル）=================
BELL = S.track("「す・き」の2音（グラスベル）", "lead", patch="kfbOdinGlassybell", volume=0.06, pan=0.18, reverb=0.4, fx=[LP(7000), DL(0.75, 0.18, 0.25)])
ORG = [S.track(f"2ステップのオルガンの和音{i + 1}", "keys", patch="kfbCharmOrgan", volume=0.03, pan=0, reverb=0.16, fx=[LP(5200)]) for i in range(4)]
EP = [S.track(f"ガラスの電子ピアノ{i + 1}", "keys", patch="kfbGlassEp", volume=0.03, pan=-0.05, reverb=0.25, fx=[LP(4800)]) for i in range(4)]
SAX = S.track("フューチャーサックスのソロ", "lead", patch="kfbFutureSax", volume=0.07, pan=0.1, reverb=0.2, fx=[LP(6500), DL(0.75, 0.12, 0.2)])
PAD = [S.track(f"ふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.018, pan=0, reverb=0.35, duck=DUCK, fx=[LP(5000)]) for i in range(3)]
SUB = S.track("サブベース（低い正弦波）", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
WOB = S.track("ゆれるベース", "bass", patch="kfbOdinWobbleBass", volume=0.035, pan=0, duck=0.2, fx=[LP(1600)])
PIRO = S.track("ピロピロピーン", "lead", patch="kfbSquarePluck", volume=0.03, pan=0.28, reverb=0.2, fx=[LP(5800), DL(0.75, 0.24, 0.32)])
FX = S.track("効果音", "guitar", patch="kfbTransitionFx", volume=0.04, pan=-0.05, reverb=0.3, modulate=False)
SUKI = "E5:0.5 C#5:1.5"                                                                    # 「す・き」（ベル）

def pirorin(tr, S_, b, lo, hi, n=8, at=2.0, k=0):                  # ピロピロピーン: 和音の音を16分で駆け上がり、最後の音をのばす
    pcs = {PCX[root(S_.chords[b])]}; v = sorted(voice(S_.chords[b], 76, 4))
    ts = [m for m in range(lo, hi + 1) if m % 12 in {x % 12 for x in v}][:n]
    tr.bar(b, f"R:{at:g} " + " ".join(f"{N(m)}:0.25" for m in ts[:-1]) + f" {N(ts[-1])}:{4 - at - 0.25 * (len(ts) - 1):g}")
def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def bell(b, at=2.0): BELL.bar(b, (f"R:{at:g} " if at else "") + SUKI + (f" R:{4 - at - 2:g}" if 4 - at - 2 > 0 else ""))
ORGP = ("x..x..x...x..x..", "x.....x..x..x...", "..x..x...x..x..x", "x..x......x.x...")       # 2ステップの和音の押し方（4種）
SOLO = ["E5:0.75 C#5:0.25 B4:0.5 C#5:0.5 R:0.25 E5:0.25 F#5:0.5 A5:1", "G#5:0.5 F#5:0.5 E5:0.5 C#5:0.5 B4:1 R:1",
        "R:0.5 A4:0.25 C#5:0.25 E5:0.5 F#5:0.5 A5:0.75 G#5:0.25 F#5:0.5 E5:0.5", "F5:1.5 E5:0.5 C5:1 A4:1",
        "E5:0.25 E5:0.25 R:0.25 F#5:0.25 A5:0.5 B5:0.5 C#6:1 B5:0.5 A5:0.5", "G#5:0.75 E5:0.25 C#5:0.5 B4:0.5 C#5:1 R:1",
        "R:0.25 A5:0.25 G#5:0.25 F#5:0.25 E5:0.5 C#5:0.5 F#5:1 A5:1", "G5:1 F5:0.5 E5:0.5 C5:1 R:1"]
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "帰り道":                                                    # いちばん静か: ベルの「す・き」と、のばした電子ピアノだけ
        if i in (0, 2, 4): bell(b, 0)
        chords(EP, b, "x-------x-------", 62); SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:4") if i >= 2 else None
        if last: FX.bar(b, "R:2 C4:2")
    elif n in ("A1", "A2", "A3"):
        chords(EP, b, ("x.....x...x.....", "..x.....x..x....")[i % 2], 62)
        SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:2.5 R:0.5 {N(low_root(S.chords[b], 28) + 12)}:0.5 R:0.5")
        if n != "A1" and i % 2 == 1: chords(ORG, b, ORGP[i % 4], 62)
        if i % 4 == 3: bell(b, 2)
    elif n.startswith("サビ"):
        chords(ORG, b, ORGP[i % 4], 64); chords(PAD, b, "x---------------", 60) if i % 4 == 0 else None
        r = low_root(S.chords[b], 28)
        SUB.bar(b, f"{N(r)}:4"); WOB.bar(b, f"R:0.5 {N(r + 12)}:0.75 R:0.25 {N(r + 12)}:0.5 R:1 {N(r + 19)}:0.5 {N(r + 12)}:0.5")
        rest_bar = (n in ("サビ1",) and i % 4 == 3) or (n == "サビ2" and i % 2 == 1)
        if rest_bar: bell(b, 2)
        if n == "サビ3" and i % 4 == 3: pirorin(PIRO, S, b, 76, 95, n=8, at=2.0, k=b)
        if i == 0: FX.bar(b, "C5:2 R:2")
    elif n == "ソロ":                                                     # フューチャーサックスのソロ
        SAX.bar(b, SOLO[i]); chords(ORG, b, ORGP[i % 4], 62); chords(EP, b, "x-------x-------", 60)
        r = low_root(S.chords[b], 28); SUB.bar(b, f"{N(r)}:4"); WOB.bar(b, f"R:0.5 {N(r + 12)}:0.75 R:0.75 {N(r + 12)}:0.5 R:1.5")
    elif n == "早口":                                                     # 頭の中のひとりごと: 和音は短く、低い所を減らす
        chords(EP, b, "x...x...x...x...", 64, 3); SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:1 R:3" if i % 2 == 0 else "R:4")
    elif n in ("B", "立ち上げ"):
        chords(EP, b, "x.x.x.x.x.x.x.x." if n == "立ち上げ" and i >= 4 else "x-------x-------", 62)
        SUB.bar(b, f"{N(low_root(S.chords[b], 28))}:4")
        if n == "B" and i % 4 == 3: bell(b, 2)
        if n == "立ち上げ": chords(PAD, b, "x---------------", 60) if i % 2 == 0 else None
        if n == "立ち上げ" and i == 6: FX.bar(b, "R:0 C4:4")
    elif n == "静けさ":                                                   # 息をすう: 電子ピアノだけ（ドラムなし）
        chords(EP, b, "x---------------", 60)
        if i in (0, 4): bell(b, 2)
        if last: FX.bar(b, "R:0 C4:4")
    elif n == "ドロップ":                                                 # 歌なしのいちばん強い所: 和音・ゆれるベース・ベルの「す・き」が上で鳴る
        chords(ORG, b, ORGP[(i + 1) % 4], 64); chords(PAD, b, "x---------------", 62) if i % 2 == 0 else None
        r = low_root(S.chords[b], 28); SUB.bar(b, f"{N(r)}:4"); WOB.bar(b, f"{N(r + 12)}:0.5 R:0.25 {N(r + 12)}:0.25 R:0.5 {N(r + 19)}:0.5 R:0.5 {N(r + 12)}:0.75 R:0.25 {N(r + 24)}:0.5")
        bell(b, 0 if i % 2 == 0 else 2)
        if i % 4 == 3: pirorin(PIRO, S, b, 76, 95, n=8, at=2.0, k=b)
        if i == 0: FX.bar(b, "C5:2 R:2")
    elif n == "おわり":                                                   # テンポが落ちる中、テトがひとりで「すき」（伴奏は電子ピアノの1打だけ）
        if i == 0: chords(EP, b, "x---------------", 60)

# ================= ドラム（2ステップ: 1拍めと3拍めの裏のキック、2・4のスネア、はねるハット）=================
TWO = ("X.........X..x..", "....X.......X...", "..x.x.x...x.x.xo")
TWO2 = ("X......x..X.....", "....X.......X..x", "..x.x.x.x.x.x.x.")
BOUNCE = ("X.......X.......", "....x.......x...", "..x...x...x..x..")
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n in ("A1", "A2", "A3"):
        D.set(b, *BOUNCE) if not (n == "A1" and i < 4) else D.set(b, "X.......X.......", "................", "..x...x...x...x.")
    elif n.startswith("サビ") or n == "ドロップ":
        D.set(b, *(TWO if i % 2 == 0 else TWO2))
        if last and n != "ドロップ": D.set(b, TWO[0], "....X...x.x.xxXX", TWO[2])
    elif n == "ソロ":
        D.set(b, *(TWO2 if i % 2 else TWO))
    elif n == "早口":
        D.set(b, "X.......X.......", "....x.......x...", "x.x.x.x.x.x.x.x.") if i % 2 == 0 else D.set(b, "X.......X..x....", "....x.......x...", "x.x.x.x.x.x.x.x.")
    elif n == "B":
        D.set(b, "X.......X.......", "....x.......x...", "..x...x...x...x.")
    elif n == "立ち上げ":
        D.set(b, "X...X...X...X...", "x.x.x.x.x.x.x.x." if i >= 4 else "....x.......x...", "x.x.x.x.x.x.x.x.")
        if last: D.set(b, "X...X...X.......", "xxxxxxxxXXXX....", "................")
    elif n == "静けさ" and last:
        D.set(b, "................", "........x.x.xxxx", "................")

S.fade_out = 0
S.desc = ("仮: 重音テト（キュート）のボカロ。2ステップ（UK ガラージ）× J-POP・128・イ長調。「好き」の二文字が言えない毎日。グラスベルの「す・き」の2音がサビのたびに楽器だけで鳴り、"
          "最後にテンポが落ちる中、テトがひとりで初めて「すき」と歌って終わる。形はくじ（種 1214）。自作")
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "cute", gains={}, swing=0.15, feel="tight", human=0.3, kick=0.85)
import json as _jj; _js = _jj.load(open(sys.argv[1])); _js["rit"] = {"bar": S.nb - 3, "bars": 3, "to": 0.62}; _jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)   # 終わり: テンポを落として「すき」
