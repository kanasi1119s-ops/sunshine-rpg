# MN 01「カーテンのない朝」（仮）A Morning Without Curtains — 重音テト（クリア）のボカロ。みのりちゃんの応援ソング（引っ越し・新しい門出）。
#   シティポップ × ファンク寄りのエレクトロ。4分の4・112・ホ長調。122小節・約4分21秒。
# 2026-11-30 人間「みのりちゃん応援ソング。下書きのままのような感じで、テトに歌わせて。引越しで新しい門出のような曲にして。」
#   「下書きのまま」に似せる所: IV のリディア（Amaj7#11）と vi（C#m11）を2小節ずつ行き来する／FM の電子ピアノの16分の主題（新しく作った）／
#     高い所で光る短い音（D#6＝A の #11。朝の光）／シンセベース＋サブベース／ファンクの16分のドラム（Naked）
#   歌をなぞるリードは入れない（2026-11-23）。主旋律は歌だけ。
# 形: くじ（form_dice.py --skeleton 5120 275 112）。始まり＝曲のいちばん静かな場面から／終わり＝始まりと同じ音にもどって終わる。
#   リズムはくじでは tresillo だったが、「下書きのまま」に寄せて funk16（静かな場面は bounce）にした（人間の「〜のような感じで」に合わせる）。
# v9（人間「好きなフィギュアっていうのも入れたほうがいいかも」）: 「窓べに 好きなフィギュア 並べて 名前をつけて」
# v8（人間「みのりちゃんってとこ君にとかに変更。ゲームはやらないけど、ゲームモンスターのフィギュア集めとかは好き」）:
#   名前は歌わず「きみ」に（「ねえ、きみの声」「焦らなくていい きみならね」）。「窓べに 魔物たちを 並べて 名前をつけて」（集めたモンスターのフィギュア）。作品名は出さない。
# v7（人間「体調部分が気になるのと、お酒が好きなのと、モンハンとか、ドラクエのキャラクターが好き」→ 体調が心配／ゲームはやらずキャラが好きなだけ）:
#   「からだのこと つらくないかな」「電話越しでまた乾杯 飲みすぎないで 約束ね」「窓辺に ぬいぐるみを 並べて 名前をつけて」。ゲームや作品・キャラの名前は出さない。
# v6（人間「みのりちゃんにしようか」）: 呼び名を「みのりちゃん」に（「ねえ、みのりちゃん」「みのりちゃんなら」）。
# 物語（v5・人間「直接的に会ってなくて、通話で伝える感じ。相手とは会ったことなくて。頑張ってる姿を優しく応援していく感じ。」）:
#   みのりちゃんとは会ったことがない。通話で、引っ越しの段ボールの音と、窓をあけたよと弾む声が聞こえる。
#   引っ越しの前の夜の通話で「不安だよ」と笑う声。会ったこともない、声だけ。それでも前向きなのがわかる。その声が好きで、元気が出る。
#   新しい駅・新しい人。「平気」って言うけれど。スマホの向こうでがんばるきみ（姿は見えない）。だから「無理しないで」と何度でも。
#   焦らなくていい、疲れたら少し休んで、遠くからずっと聴いてるよ。離れてても声は届く。会えなくても応援だよ。会ったことないけど、わかるんだ。
# v3（2026-11-30 人間「歌詞を負けないで頑張って感があるものに」）→ v4（人間「歌詞もっと優しい感じのがいいかな」）: サビを「あせらなくていい みのりなら」「つかれたら すこし やすんで」「とおくからずっと みまもるよ」に。強くはげますより、そっと背中を押す言葉へ。
# この曲だけのもの: サビ1 の「きみならね」のあと、伴奏が1拍だけ全部消える。次の小節で、ドアが開くように全員が入る。
# 歌詞: 曲名の言葉（カーテンのない朝）は歌わない。
from kp10_lib import *
from vp25_lib import midi
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("64", "curtain", "カーテンのない朝（仮）", "A Morning Without Curtains", 112, 4, "E", "major", "シティポップ × ファンク・エレクトロ（ボカロ・応援ソング）")
S.kit = "jpop"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.1"      # v2（2026-11-30 人間「ドラムとベースちょっと音変えようか」）: Naked → J-POP 用のドラム、シンセベース → 録音のエレキベース。v4（人間「ベースは2を使おう」＝ベースの音の見本40種の2番）: --bass finger（指弾き・FreePats の録音）
KE = Key("E", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

A, CM = "Amaj7#11", "C#m11"
HOOK = [A, A, CM, CM, "F#m9", "G#m7", A, "B7sus4"]
scene("からっぽの部屋", 8, "intro", [A, "G#m7", "F#m9", A, "G#m7", CM, "F#m9", "B7sus4"])
scene("サビ1", 8, "chorus", HOOK)
scene("通話の夜", 10, "verse", ["Emaj7", "Emaj7/G#", A, "B7sus4"] * 2 + [CM, "B7sus4"])
scene("心配", 16, "pre", ["F#m9", "G#m7", A, A, "F#m9", "G#m7", CM, CM, "F#m9", "G#m7", A, A, "F#m9", "G#m7", "B7sus4", "B7"])
scene("知らない角", 8, "verse", ["Dmaj7#11", "Emaj7", CM, "Dmaj7#11", "Emaj7", "F#m9", "G#7", "G#7"])
scene("サビ2", 12, "chorus", HOOK + [A, "G#m7", CM, "B7sus4"])
scene("ドロップ", 4, "drop", [A, A, CM, CM])
scene("サビ3", 16, "chorus", HOOK + [A, A, CM, CM, "F#m9", "G#m7", "Dmaj7#11", "B7sus4"])
scene("フック", 8, "drop", [A, A, CM, CM] * 2)
scene("同じ月", 4, "bridge", ["F#m9", "G#m7", A, "B7sus4"])
scene("遠くても", 8, "verse", ["Emaj7", "Emaj7", CM, CM, A, A, "B7sus4", "B7sus4"])
scene("サビ4", 12, "chorus", HOOK + [A, "G#m7", "F#m9", "B7sus4"])
scene("後奏", 8, "outro", [A, "G#m7", "F#m9", A, "G#m7", CM, "F#m9", A])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.26
SCL = {4, 6, 8, 9, 11, 1, 3}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
EPR = [S.track(f"電子ピアノ（右手・主題）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.055, pan=(0.12, 0.22, 0.3)[i], reverb=0.22, fx=[LP(6200)]) for i in range(3)]
EPL = [S.track(f"電子ピアノ（左手）{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.06, pan=(-0.12, -0.05)[i], reverb=0.18, fx=[LP(3000)]) for i in range(2)]
EPC = [S.track(f"電子ピアノ（和音）{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.04, pan=(-0.3, -0.22, -0.14)[i], reverb=0.25, fx=[LP(5600), {"type": "delay", "beats": 0.75, "mix": 0.1, "feedback": 0.22}]) for i in range(3)]
GLINT = S.track("朝の光（高いベル）", "lead", patch="kfbBrightBells", volume=0.04, pan=0.3, reverb=0.32, fx=[LP(7000), DL(0.75, 0.22, 0.3)])
PIRO = S.track("ピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.045, pan=-0.25, reverb=0.25, fx=[LP(6500), DL(0.75, 0.3, 0.42)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.03, pan=(-0.35, 0.35, 0)[i], reverb=0.4, fx=[LP(5000)]) for i in range(3)]
CUT = [S.track(f"16分で切る和音{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.042, pan=(-0.2, 0.2, 0)[i], reverb=0.15, duck=0.25, fx=[LP(5600)]) for i in range(3)]
BASS = S.track("エレキベース（録音・指弾き）", "bass", volume=0.19, pan=0, duck=0.1, fx=[{"type": "eq", "low": 1, "mid": 2, "midHz": 800, "high": 1.5}])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])

# ================= 主題（新しく作った。D#＝A の #11 が光る）=================
def M(d): return {k: [midi(x) for x in v.split("+")] for k, v in d.items()}
MOT = [M({0: "C#5+E5", 2: "B4", 5: "D#5", 7: "E5", 8: "G#4+C#5", 10: "B4", 13: "D#5", 15: "F#5"}),
       M({0: "C#5+E5", 3: "F#5", 5: "D#5", 7: "B4", 8: "E5", 10: "G#4+C#5", 12: "B4", 14: "D#5"}),
       M({0: "B4+E5", 2: "G#4", 5: "D#5", 7: "E5", 8: "G#4+B4", 10: "C#5", 13: "D#5", 15: "E5"}),
       M({0: "B4+D#5", 3: "E5", 5: "G#4", 7: "B4", 8: "C#5+E5", 11: "D#5", 13: "B4", 15: "G#4"})]
LHS = {A: ("A2:1.5 E3:1 A2:0.5 G#3:1", "A2:0.75 A2:0.75 E3:1 C#3:0.5 E3:1"), CM: ("C#3:1.5 G#3:1 B3:1.5", "C#3:0.75 C#3:0.75 G#3:1 E3:0.5 B3:1")}


def motif(b, k, tr=EPR, shift=0, keep=None, upto=16):
    """主題の1小節。keep＝鳴らすマス、upto＝このマスより前だけ鳴らす（1拍消すとき）"""
    m = MOT[k % 4]; ons = sorted(o for o in m if (keep is None or o in keep) and o < upto)
    for j, t in enumerate(tr):
        out, pos, any_ = [], 0, False
        for q, o in enumerate(ons):
            nx = min(ons[q + 1] if q + 1 < len(ons) else 16, upto)
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            ch = m[o]
            if j < len(ch): out.append(f"{N(ch[j] + shift)}:{(nx - o) / 4:g}"); any_ = True
            else: out.append(f"R:{(nx - o) / 4:g}")
            pos = nx
        if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
        if any_: t.bar(b, " ".join(out))


def lh(b, k=0, upto=16):
    ch = S.chords[b]
    if upto < 16: r = low_root(ch, 40); EPL[0].bar(b, f"{N(r)}:{upto / 4:g} R:{(16 - upto) / 4:g}"); return
    if ch in LHS: EPL[0].bar(b, LHS[ch][k % 2])
    else: r = low_root(ch, 40); v = sorted(voice(ch, 55, 2)); EPL[0].bar(b, f"{N(r)}:1.5 {N(v[0])}:1 {N(r)}:0.5 {N(v[1])}:1"); EPL[1].bar(b, f"R:1.5 {N(v[1])}:2.5")


def glint(b, k): GLINT.bar(b, ("R:2.5 D#6:0.25 R:1.25", "R:0.75 D#6:0.25 R:1 F#6:0.25 R:1.75", "R:3.5 D#6:0.25 E6:0.25", "R:1.5 D#6:0.25 R:2.25")[k % 4])
def piro(b, beat=3):
    """和音を16分で駆け上がって、やまびこで最後の音が残る（ピロピロピーン）"""
    v = sorted(voice(S.chords[b], 76, 4)); PIRO.bar(b, f"R:{beat:g} " + " ".join(f"{N(x)}:0.25" for x in v) + (f" R:{4 - beat - 1:g}" if beat < 3 else ""))
def epc(b, pat, center=70): chord_tracks(S, EPC, b, pat, center)
def cut(b, pat, center=69): chord_tracks(S, CUT, b, pat, center)
def pad(b, center=64): chord_tracks(S, PAD, b, "x---------------", center)
def sub(b, pat="x---------------"): r = low_root(S.chords[b], 28); SUB.bar(b, grid(pat, lambda i: r))
def bass(b, pat, steps): walk(S, BASS, b, pat, steps, 28, SCL)
BF = (("x--x--x---x-x-x-", "0 0 4 7 6 4"), ("x-x---x-x--x--x-", "0 4 0 7 6 4 2"), ("x--x----x-x--x--", "0 0 4 6 7"), ("x-----x-x-x---x-", "0 7 6 4 2"))
BL = (("x---------x-----", "0 4"), ("x-------x---x---", "0 7 4"))

# ================= ドラム =================
DR = {
    "funk": [dict(k="X......x..X.....", s="....X..o.o..X..o", h="x.xxx.xxx.xxx.xx"), dict(k="X.x....x..X...x.", s="....X..o....X.o.", h="x.xxx.xxx.xxx.xO")],
    "bounce": [dict(k="X.....x...X.....", s="....X..o....X.o.", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...X...x.", s="....X.......X..o", h="x.x.x.x.x.x.x.xO")],
    "rim": [dict(k="X.........x.....", s=NO, h="..x...x...x...x."), dict(k="X.......x.......", s=NO, h="..x...x...x...xO")],
}
def dr(b, kind, i, crash_=False, fill=None, upto=16):
    g = DR[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": "C" + NO[1:] if crash_ else NO}
    if crash_: bar["h"] = "." + bar["h"][1:]
    if upto < 16: bar = {k: v[:upto] + "." * (16 - upto) for k, v in bar.items()}
    put_bar(D, b, bar)
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")


# ================= 歌（ホ長調: 1＝E4。テトの音域 A3〜F#5）=================
V = Voice(S, vol=0.17, delay=0.18, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KE, V, LY, oct=4); R_ = ("R", "", "")
SG.sing("からっぽの部屋", [("x-x-x-x-x-x-x---", "3 3 2 1 2 3 5", "でんわのむこう"), ("x-x-x-x-x-x-x-x-", "5 5 6 5 3 2 1 2", "だんぼーるのおと"), ("x-x-x-x-x-x-----", "3 5 6 5 3 2", "きこえてくる"),
                        ("x-x-x-x-x-x-x---", "3 3 2 1 2 3 5", "まどあけたよと"), ("x-x-x-x-x-x-x---", "6 6 5 6 1' 7 6", "はずんだこえが"), ("x-x-x-x-x-x-----", "5 3 2 3 5 3", "かぜをはこぶ"),
                        ("x---x-x-x-x-x-x-", "5 6 1' 7 6 5 6", "ねえきみのこえ"), ("x-x-x-x---------", "5 3 2 1", "うれしい")])
# サビ: 同じ音を連打してから跳ぶ（サビ1・3・4 は同じ旋律）
H8 = "x-x-x-x-x--x-x-x"; H9 = "x-x-x-x-x-xx-x-x"; H7 = "x-x-x-x-x-x--x--"
HM = [(H8, "3 3 3 3 6 5 3 5"), ("x-x-x-x-x-------", "6 1' 7 6 5"), (H9, "5 5 5 5 1' 7 6 5 6"), ("x-x-x---x---x---", "5 3 2 3 1"),
      (H8, "6 6 6 6 2' 1' 7 6"), ("x-x-x---x-------", "5 3 5 6"), (H7, "5 5 5 5 1' 7 6"), ("x-x-x---x---x---", "6 5 6 1' 2'")]
def hook(words, alt=None): return [((alt or {}).get(k, (g, d)) + (w,)) for k, ((g, d), w) in enumerate(zip(HM, words))]
W1ALT = {1: ("x-xx-x-x-x-x----", "6 1' 1' 7 6 5 5")}           # 「みのりちゃんなら」（7音）: 2拍めを16分で詰める
W1 = ["あせらなくていい", "きみならね", "あたらしいとびらも", "ひらけるよ", "つかれたらすこし", "やすんで", "とおくからずっと", "きいてるよ"]
W2 = ["がんばってるこえが", "とどいてる", "ねむれないよるには", "でんわして", "でんわごしでまた", "かんぱい", "のみすぎないで", "やくそくね"]
SG.sing("サビ1", hook(W1))
SG.sing("サビ3", hook(W1) + hook(W2))
SG.sing("サビ4", hook(W1) + [(H8, "3 3 3 3 6 5 3 5", "あったことないけど"), ("x-x-x-x-x-------", "6 1' 7 6 5", "わかるんだ"),
                            ("x-x-x-x-x-x-----", "5 5 5 5 1' 2'", "きみはすごい"), ("x-x-x-x-x-------", "2' 1' 7 6 5", "いってらっしゃい")])
SG.sing("通話の夜", [("x-x-x-x-x-x-x---", "1 1 2 3 2 1 6,", "ひっこしのまえの"), ("x-x-x-x-x-x-x---", "1 2 3 5 3 2 3", "よるのつうわで"),
                    ("x-x-x-x-x-x-----", "3 3 5 3 2 1", "ふあんだよって"), ("x-x-x-x-x-x-----", "6, 1 2 3 2 1", "きみがわらう"),
                    ("x-x-x-x-x-x-x---", "3 3 5 6 5 3 2", "あったこともない"), ("x-x-x-x-x-x-x---", "3 5 6 5 3 2 1", "きみのこえだけ"),
                    ("x-x-x-x-x-x-x-x-", "3 3 5 6 1' 7 6 5", "それでもわかるよ"), ("x-x-x---x---x---", "5 6 1' 7 5", "まえむきね"),
                    ("x-x-x-x-x-x-x-x-", "6 6 5 6 1' 2' 1' 6", "そのこえがすきで"), ("x-x-x---x---x---", "5 4 2 4 5", "げんきでる")])
A8 = "..x-x-x-xx-x-x-x"; A7 = "..x-x-x-x-x-x-x-"; A6 = "..x-x-x-x-x-x---"
SG.sing("心配", [(A6, "5 5 6 5 3 2", "からだのこと"), ("x-x-x-x-x-x-x---", "3 5 6 1' 7 6 5", "つらくないかな"),
                (A8, "5 5 6 5 3 2 3 5", "あたらしいひとと"), ("x-x-x-xx-x-x-xx-", "6 6 5 6 1' 7 6 5 6", "なかよくなれるかな"),
                (A8, "5 5 6 5 3 2 3 5", "しんぱいしすぎて"), ("x-x-x-x-x-------", "6 5 3 2 3", "わらわれた"),
                (A7, "1' 1' 7 6 5 6 1'", "きみはへいきって"), ("x-x-x---x---x---", "2' 1' 7 6 5", "いうけれど"),
                (A8, "5 5 6 5 3 2 3 5", "すまほのむこうで"), ("x-x-x-x-x-x-----", "6 5 3 5 6 5", "がんばるきみ"),
                (A8, "5 5 6 1' 7 6 5 6", "すがたはみえない"), ("x-x-x-x---------", "5 3 2 3", "けれども"),
                (A7, "3 5 6 1' 7 6 5", "だからわたしは"), ("x-x-x-x-x-x-x---", "6 1' 2' 1' 7 6 5", "ここからいうよ"),
                (A6, "6 6 5 6 1' 2'", "むりしないで"), ("x-x-x-x-x-------", "2' 1' 7 6 7", "なんどでも")])
SG.sing("知らない角", [("x-x-x-x-x-x-x---", "1' 1' b7 6 b7 1' 2'", "しらないかどを"), ("x-x-x-x-x-x-----", "1' 7 6 5 6 7", "まがるたびに"), ("x-x-x-x-x-x-x-x-", "6 6 5 6 1' 7 6 5", "きみはつよくなる"),
                      ("x-x-x-x-x-x-x---", "1' 1' b7 6 b7 1' 2'", "まいごになっても"), ("x-x-x-x-x-x-x-x-", "1' 7 6 5 6 7 1' 2'", "それもちずになる"), ("x-------x-------", "1' 6", "から"),
                      ("x-x-x-x---------", "7 #5 7 2'", "ゆっくりで"), ("x-------x-------", "2' 7", "いい")])
M4 = "........x-x-x-x-"; M5 = "........x-x-x-xx"; M3 = "........x-x-x---"
SG.sing("サビ2", [(M4, "3 5 6 1'", "まどべに"), ("x-x-x-x-x-x-----", "2' 1' 7 6 5 6", "すきなふぃぎゅあ"),
                 (M4, "3 5 6 1'", "ならべて"), ("x-x-x-x-x-x-x---", "2' 1' 7 6 5 3 5", "なまえをつけて"),
                 (M5, "5 6 1' 2' 1'", "きみだけの"), ("x-x-x-x-x-x-----", "7 6 5 3 2 3", "ばしょにしてね"),
                 (M4, "3 5 6 1'", "なれたら"), ("x-x-x-x-x-x-x---", "2' 1' 6 5 6 7 1'", "しゃしんをおくって"),
                 (M3, "5 6 1'", "かぎの"), ("x-x-x-x-x-x-----", "2' 1' 7 6 5 6", "おとがひびく"),
                 (M5, "5 6 1' 2' 1'", "あたらしい"), ("x-x-x---x---x---", "7 6 5 6 5", "あさがくる")])
SG.sing("同じ月", [("x---x-x-x-x-x-x-", "6, 4 4 5 6 5 4", "ひとりじゃないよ"), ("x---x-x-x-x-x-x-", "7, 5 5 6 7 6 5", "そらはつながる"),
                  ("x---x-x-x-x-x---", "1 6 6 7 1' 7", "おなじつきを"), ("x---x---x---x---", "6 5 4 5", "みている")])
SG.sing("遠くても", [("x-x-x-x-x-x-----", "3 3 2 1 2 3", "はなれてても"), ("x-x-x-x-x-x-----", "5 3 2 3 5 6", "こえはとどく"), ("x-------x-------", "5 3", "ずっと"), R_,
                    ("x-x-x-x-x-x-----", "1' 7 6 5 6 1'", "あえなくても"), ("x-x-x-x-x-x-----", "2' 1' 6 5 3 5", "おうえんだよ"), ("x---------------", "5", "ね"), R_])
BADS = SG.BAD
if BADS:
    for x in BADS: print("  ×", x)
    raise SystemExit("歌の音の数と歌詞の拍の数が合わない")


# ================= 伴奏 =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in ("からっぽの部屋", "後奏"):                                       # いちばん静かな場面: 電子ピアノの主題だけで始まる。後奏は同じ音にもどる
        out = n == "後奏"
        motif(b, i, keep={0, 5, 8, 13} if i < 4 else {0, 2, 5, 8, 10, 13}); lh(b, i)
        if i >= 4: pad(b, 63)
        if i >= 6 and not out: sub(b)
        if out and i < 4: sub(b); bass(b, *BL[i % 2]); dr(b, "rim", i, crash_=i == 0)
        if i % 2 == 1: glint(b, i)
        if not out and last: FXB.add(b, 0, "riser", 4)
        if out and last: GLINT.bar(b, "R:2 D#6:0.5 R:1.5")                                     # 最後に朝の光が1回
    elif n.startswith("サビ"):
        big = n == "サビ3"
        gap = n == "サビ1" and i == 1                                     # 「きみならね」のあと、伴奏が1拍だけ全部消える
        up = 12 if gap else 16
        motif(b, i, keep=None if big else {0, 3, 5, 8, 10, 13}, upto=up); lh(b, i, upto=up)
        if not gap: epc(b, "x-----x---x-----" if i % 2 == 0 else "x---x-----x-----", 71); pad(b, 64); bass(b, *BF[i % 4]); sub(b, "x-------x-------")
        else: bass(b, "x-----x-----....", "0 4 7"); sub(b, "x-----------....")
        dr(b, "funk", i, crash_=i % 4 == 0 or (n == "サビ1" and i == 2), upto=up, fill=None if gap else "cresc" if last else "short" if i % 4 == 3 else None)
        if i % 2 == 0: glint(b, i)
        if big and i % 4 == 3: piro(b)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1)
        if n == "サビ1" and i == 2: FXB.add(b, 0, "impact", 2)                               # ドアが開く
        if last and n != "サビ4": FXB.add(b, 2, "rev", 2)
    elif n == "通話の夜":                                                 # 床にすわって乾杯: はねる16分、和音は軽く
        epc(b, "x-------..x-----", 69); lh(b, i); bass(b, *BL[i % 2]) if i < 4 else bass(b, *BF[i % 4]); sub(b)
        dr(b, "bounce", i, crash_=i == 0, fill="short" if last or i % 4 == 3 else None)
        if i in (4, 8): motif(b, i, keep={0, 5, 13})
    elif n == "心配":                                                     # 心配: 前半ははねる16分、後半はファンク。主題が少しずつもどる
        lh(b, i); sub(b, "x-------x-------"); bass(b, *BF[(i + 1) % 4])
        if i < 8: epc(b, "x-----x---x-----", 70); dr(b, "bounce", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
        else: motif(b, i, keep={0, 3, 5, 8, 13}); dr(b, "funk", i, crash_=i == 8, fill="cresc" if last else "short" if i % 4 == 3 else None)
        if i % 4 == 2: glint(b, i)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "知らない角":                                                # 知らない角: 16分で切る和音
        cut(b, ("x..x..x.x.x..x.x", "x..x..x.x..x.x..")[i % 2], 69); lh(b, i); bass(b, *BF[i % 4]); sub(b, "x-------x-------")
        dr(b, "funk", i, crash_=i in (0, 3), fill="cresc" if last else None)
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("ドロップ", "フック"):                                       # 主題を全員で。フックはピロピロピーン
        motif(b, i, shift=12 if n == "フック" and i >= 4 else 0); cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70); lh(b, i)
        bass(b, *BF[i % 4]); sub(b, "X-..X-..X-..X-.."); glint(b, i)
        dr(b, "funk", i, crash_=i in (0, 4), fill="toms" if last else None)
        if n == "フック" and i % 2 == 1: piro(b, 2 if i % 4 == 1 else 3)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last and n == "フック": FXB.add(b, 2, "rev", 2)
    elif n == "同じ月":                                                   # 同じ月: ドラムなし。パッドと電子ピアノの和音だけ
        pad(b, 63); epc(b, "x---------------", 68); sub(b); EPL[0].bar(b, f"{N(low_root(S.chords[b], 40))}:4")
        if i == 2: glint(b, 1)
    elif n == "遠くても":                                                 # 遠くても: リムとハイハットだけで、のばす句をささえる
        motif(b, i, keep={0, 8}); lh(b, i); pad(b, 63); sub(b); bass(b, *BL[i % 2])
        dr(b, "rim" if i < 4 else "bounce", i, crash_=i == 4, fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
FXB.write()
S.fade_out = 0
S.desc = ("仮: 重音テト（クリア）のボカロ。みのりちゃんの応援ソング（引っ越し・新しい門出）。シティポップ × ファンク・エレクトロ（112・ホ長調・約4分21秒）。"
          "「下書きのまま」の仲間（IV のリディアと vi の行き来・FM の電子ピアノの16分の主題・高く光る音）。からっぽの部屋の電子ピアノで始まり、同じ音にもどって終わる。"
          "サビ1 で「かぎをまわしたら」のあと伴奏が1拍消えて、ドアが開くように全員が入る。形はくじ（種 5120）")
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "clear", gains={"からっぽの部屋": 5.0, "同じ月": 7.5, "遠くても": 1.5, "後奏": 3.5}, swing=0.12, feel="laidback", human=0.38)
