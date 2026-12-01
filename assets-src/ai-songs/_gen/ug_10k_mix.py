# UG 10K「愛してるゲーム（フューチャーロック版）」（仮）— 重音テト（キュート）のボカロ。Kawaii future bass × ロック。4分の4・150・変イ長調。173小節・約4分37秒。
# 2026-12-02 人間「愛してるゲームはkawaiifutureベースにロックを混ぜた版で作りましょう」→ ug_10_game.py（Kawaii future bass 版）を元に、ロックの楽器を混ぜた。
#   足したもの: かき鳴らしのギター（左右。v1・v2 は 11 electro-rock の歪み → v3 で 39 crystal だけに）、ピック弾きのベース、TRiDENT の音（--ref-tone glossy-jrock・crocell-punch）。
#   クリーンとソロのギターは元から 39 crystal。シンセ（広い和音・パッド・プラック・ふくらむ和音・効果音）は元の版のまま。
#   サビ: 広い和音のシンセと歪みギターが同じリズムで刻む。前奏の最後の全員の一打にもギターを入れる。
#   この曲だけのもの: ドロップでは、シンセの和音とギターが1拍ずつ交互に鳴る（シンセ版ともロック版ともちがう掛け合い）。
# UG 10「愛してるゲーム」（仮）I Love You, Your Move — 重音テト（キュート）のボカロ。Kawaii future bass。4分の4・150・変イ長調。173小節・約4分37秒。
#
# 2026-11-29 人間「愛してるゲームというボカロ曲を作ってください。音源は透過率100と同じで。テンポ210。交互の刻みと、FX上手く使ってください」
#   → 同日「テンポ150にしましょう」「曲は4〜5分、インスタは1分の切り抜き」「くじからやり直そう」。前の形（v1〜v6）は ug_10_game_old.py に残した。
#   音源は「透過率100%」（kfb_04_sky.py）と同じ: ドラム crocell-punch／ギター見本の39番（L・R・ソロ。crystal・コーラスなし）／フレットレスのベース（見本の22番）／
#   広い和音 kfbSupersawWide／きらめくパッド kfbSparklePad／ベルの混ざったピアノ surgeKeysBellPiano／矩形波のプラック kfbSquarePluck／フックのシンセ surgeTropics／
#   ふくらむ和音 kfbSupersawSwell／効果音 kawaiiFx・ウインドチャイム toysFx／声はキュート（同じ調整）。歌をなぞる正弦波のリードは、歌の版ではパートごと外す（「ヒョイ」の音）。
# 形: くじ（tools/vt3/form_dice.py --skeleton 3150 270 150 --min-chorus 3 --not-start リードギター --not-start 伴奏なし --not-groove twobeat）。
#   始まり＝ベースだけ（2小節）／終わり＝新しい旋律を最後に1回だけ歌って終わる／リズム＝トレシージョ「3・3・2」（主）・4分キックのたてノリ（静かな場面）。
# 物語: 夜の通話ごしの「愛してる」の言い合い。先に目をそらすか照れたほうが負け。わたしはずっと前から本気で、わざと負けたふりをしている（語り）。
#   最後に「こんどはきみが言って」と頼み、ふたりとも負け。最後の1回だけの旋律で「負けていいよ、あしたも言ってね」。
# 交互の刻み: 左ギター → ベルのピアノ → 右ギター → プラック の順（alt）。語りでは左ギターとベルのピアノの2つだけで8分の裏を交互に（ヒップホップの切り刻み）。
# FX: 上がる音・下がる音・逆回しのシンバル・当たる音・きらめき・低く落ちる音・グリッチ・ウインドチャイム・心臓の音（照れた所だけ）。「ヒョイ」に聞こえる音は使わない。
# この曲だけのもの: 前奏（呼び出し音 → 「あいしてる」の5音を4人で回す → 照れの間 → Abmaj9）。Dbm6 → Abmaj9 は最後の1回の旋律の和音で、最後に答え合わせになる。
# v9（2026-11-29 人間「前奏緩急つけた、交互の刻みから初めよう」）: 始まりを「ベースだけ」から「交互の刻みの前奏（8小節・緩急）」に替えた。
# v10（同日 人間「前奏とか、曲の始まりがオリジナリティーないのが多いよねー」）: 前奏を、この曲の物語からしか出てこない形にした（呼び出し音・5音を4人で回す順番・照れの間）。
# 歌詞: 曲名（あいしてるげーむ）はそのまま歌わない（「げーむ」は使わない）。
from vocalo_lib import *
import gtr2_lib as G2
from groove_lib import Groove
from kp10_lib import put_bar, rock_gtr_spec
import re as _re

S = Song("151", "game-mix", "愛してるゲーム（フューチャーロック版・仮）", "I Love You, Your Move (Future Rock)", 150, 4, "Ab", "major", "Kawaii future bass × ロック（ボカロ）")
S.kit = "crocell-punch"; S.flags = "--bass pick --ref-tone glossy-jrock " + S.flags + " --space room --space-wet 0.08"
KA = Key("Ab", "major")
CH = ["Fm9", "Dbmaj7", "Ab/C", "Ebsus4", "Fm9", "Dbmaj7", "Gbmaj7", "Eb"]
QT = ["Dbmaj7", "Cm7", "Bbm7", "Ebsus4"] * 2
NEW = ["Abmaj7", "Eb/G", "Fm9", "Dbmaj7", "Bbm7", "Cm7", "Dbmaj7", "Eb7sus4"]
RP = ["Fm9", "Fm9", "Dbmaj7", "Eb"]
DR = ["Fm9", "Dbmaj7", "Ab/C", "Ebsus4"]
SC = []


def scene(name, n, kind, chs):
    assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)


scene("刻み", 8, "intro", ["Dbmaj7", "Eb", "Fm9", "Fm9", "Dbm6", "Dbm6", "Dbm6", "Abmaj9"])   # v10: 物語から作った前奏（呼び出し音 → 順番の回る「あいしてる」→ 照れて止まる → 全員）
scene("通話", 8, "verse", QT)
scene("はじめよう", 4, "pre", ["Gbmaj7", "Fm7", "Dbm6", "Eb"])
scene("決まり", 16, "verse", NEW * 2)
scene("きみも", 4, "bridge", ["Dbmaj7", "Dbm6", "Abmaj7", "Eb"])
scene("サビ1", 8, "chorus", CH)
scene("本音", 8, "bridge", QT)
scene("サビ2", 8, "chorus", CH)
scene("サビ3", 8, "chorus", CH)
scene("ドロップ1", 8, "drop", DR * 2)
scene("フック1", 4, "break", ["Dbmaj7", "Eb", "Fm9", "Fm9"])
scene("語り1", 16, "verse", RP * 4)
scene("ソロ", 8, "solo", ["Dbmaj7", "Eb", "Cm7", "Fm9", "Bbm7", "Cm7", "Dbmaj7", "Eb7sus4"])
scene("ドロップ2", 12, "drop", DR * 3)
scene("語り2", 8, "verse", ["Dbmaj7", "Eb", "Fm9", "Fm9", "Dbmaj7", "Eb", "Gbmaj7", "Gbmaj7"])
scene("こんどは", 8, "verse", ["Abmaj7", "Eb/G", "Fm9", "Dbmaj7", "Bbm7", "Cm7", "Dbm6", "Eb"])
scene("フック2", 4, "break", ["Dbmaj7", "Eb", "Fm9", "Fm9"])
scene("かぞえる", 12, "bridge", ["Dbmaj7", "Eb", "Cm7", "Fm9", "Bbm7", "Gbmaj7", "Fm7", "Dbm6", "Ebsus4", "Eb", "Fm9", "Eb"])
scene("サビ半", 16, "chorus", CH * 2)
scene("最後の1回", 5, "outro", ["Dbmaj7", "Eb", "Fm9", "Dbm6", "Abmaj9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False)        # 歌なし版の旋律。歌の版ではパートごと外す
BASS = S.track("ベース（ピック弾き）", "bass", volume=0.18, pan=0, duck=0.08, fx=[{"type": "eq", "low": 1, "mid": 2, "midHz": 900, "high": 1.5}])
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k != "guitarTone"}, "guitarTone": "electro-rock", "sustain": 3.0, "release": 0.9}
# v3（2026-12-02 人間「愛してるゲームギター39だけにしよう」）: 歪みのギター（11）をやめて、かき鳴らしのギターも 39 crystal（クリーン・コーラスなし）にした
DGL = [S.track(f"かき鳴らしの左ギター（39 crystal）{i + 1}弦め", "guitar", volume=0.13, pan=-0.62, amp="crystal", chorus=0, humanPitch=0, noScoop=True) for i in range(6)]
DGR = [S.track(f"かき鳴らしの右ギター（39 crystal）{i + 1}弦め", "guitar", volume=0.125, pan=0.62, amp="crystal", chorus=0, humanPitch=0, noScoop=True) for i in range(6)]
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, **k}
GL = [S.track(f"Lギター{i + 1}弦め", "guitar", **C39(0.17, -0.55)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "guitar", **C39(0.165, 0.55)) for i in range(6)]
GS = [S.track(f"ソロのギター{i + 1}弦め", "guitar", **C39(0.3, 0.1, reverb=0.18)) for i in range(6)]
SL, SR, LS = G2.Strummer(GL, S, 41), G2.Strummer(GR, S, 62), G2.Strummer(GS, S, 13); SL.gap = SR.gap = 0.0
DL, DR = G2.Strummer(DGL, S, 1001), G2.Strummer(DGR, S, 1002)
PF = {"type": "pluckfilter", "freq": 2200, "depth": 0.6, "rate": 30, "hold": 4}
SAW = [S.track(f"広い和音{i + 1}", "lead", patch="kfbSupersawWide", volume=0.06, pan=(0, 0.25, -0.5, 0.5, -0.25)[i], reverb=0.22, duck=0.15, fx=[PF] + rack_supersaw(lp=4200, wide=0.5)) for i in range(5)]
PAD = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.06, pan=(-0.25, 0.25, 0)[i], reverb=0.35, fx=[{"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6}]) for i in range(3)]
EP = [S.track(f"ベルの混ざったピアノ{i + 1}", "keys", patch="surgeKeysBellPiano", volume=0.05, pan=(-0.2, 0, 0.2, 0.1)[i], reverb=0.22, fx=[{"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6}]) for i in range(4)]
EPX = S.track("ベルの混ざったピアノ（交互の刻み）", "keys", patch="surgeKeysBellPiano", volume=0.07, pan=-0.15, reverb=0.2, fx=[{"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6}])
ARP = S.track("シンセのかけ上がり（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.058, pan=0.2, reverb=0.22, fx=[{"type": "filter", "kind": "lowpass", "freq": 5500, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.2, "feedback": 0.3}])
HOOK = S.track("フックのシンセ（明るく抜けるリード）", "lead", patch="surgeTropics", volume=0.06, mono=True, pan=-0.1, reverb=0.3, fx=[{"type": "filter", "kind": "lowpass", "freq": 5500, "q": 0.6}])
SWELL = [S.track(f"ふくらむ和音{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.03, pan=-0.4 + 0.4 * i, reverb=0.3, fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6}]) for i in range(3)]
FXT = S.track("効果音（上がる音・下がる音・逆回しのシンバル・当たる音・きらめき・低く落ちる音・グリッチ）", "guitar", patch="kawaiiFx", volume=0.06, pan=0.1, reverb=0.3, modulate=False)
HB = S.track("効果音（心臓の音）", "guitar", patch="kawaiiFx", volume=0.07, pan=0, reverb=0.12, modulate=False)
WCH = S.track("効果音（ウインドチャイム）", "guitar", patch="toysFx", volume=0.05, pan=-0.2, reverb=0.3, modulate=False)
D = S.drumkit(); LY = Lyrics(S); N = lambda m: nm(m); FXH = {}
FXK = {"riser": "F#4", "down": "G4", "rev": "G#4", "impact": "G5", "kira": "D4", "subdrop": "G#5", "glitch": "D#6"}


def fxh(b, at, name, L): FXH.setdefault(b, []).append((at, name, min(L, 4 - at)))
def chime(b, at=0, down=False): WCH.bar(b, (f"R:{at:g} " if at else "") + f"{'D5' if down else 'C#5'}:{4 - at:g}")
def heart(b): HB.bar(b, "A4:0.25 R:0.5 A4:0.25 R:3")                                 # ドクン、ドクン（照れた所だけ）
mel = lambda s, up=0: KA.mel(s, oct=3 + up)                                          # 1＝Ab3。歌は 2（Bb3）〜 6'（F5）

# ================= 歌 =================
BAD = []


def put(name, bars_s, segs):
    b0 = S.sc(name)[0]; lines = [x.strip() for x in bars_s.split("|")]; bars = list(range(b0, b0 + len(lines)))
    assert len(lines) == len(S.sc(name)), (name, len(lines), len(S.sc(name)))
    for x in lines: assert abs(sum(float(y.split(":")[1]) for y in x.split()) - 4) < 1e-6, (name, x)
    nn = sum(1 for x in " ".join(lines).split() if not x.startswith("R")); mm = sum(mora(t) for t in segs)
    if nn != mm: BAD.append((name, nn, mm, [mora(t) for t in segs]))
    ml = [x if x == "R:4" else mel(x) for x in lines]
    for b, m in zip(bars, ml):
        if m != "R:4": V.bar(b, m)
    LY.flow(bars, ml, "/".join(segs), name)


put("通話", "R:3 5:0.5 6:0.5 | 7:1.5 6:0.5 5:2 | R:3 4:0.5 5:0.5 | 6:1.5 5:0.5 4:2 | R:3 5:0.5 6:0.5 | 1':0.75 7:0.75 6:0.5 5:1 3:1 | R:3 4:0.5 5:0.5 | 6:1.5 7:0.5 1':2",
    ["こんやもね", "つうわごし", "がめんのむこう", "きみがいる"])                                                                 # 1拍早く食って入る
put("はじめよう", "R:1 2':0.5 1':0.5 b7:1 6:1 | 5:4 | R:1 1':0.5 2':0.5 1':1 b6:1 | 5:4", ["じゃあやろう", "あいしてる"])          # 休みから入って最後をのばす
NL = ("3:0.5 1':1 2':0.5 3':1.5 2':0.5 | 1':1 7:1 R:2 | 3:0.5 1':1 3':0.5 2':1.5 1':0.5 | 6:1 5:0.5 3:0.5 R:2 | "
      "2:0.5 7:1 1':0.5 2':1.5 1':0.5 | 7:2 R:2 | 3:0.5 1':1 3':0.5 4':1.5 3':0.5 | 2':1 1':1 R:2 | "
      "3:0.5 1':1 2':0.5 3':1.5 5':0.5 | 4':1 3':0.5 2':0.5 R:2 | 3:0.5 1':1 3':0.5 5':1.5 4':0.5 | 3':1 1':1 R:2 | "
      "2:0.5 7:1 1':0.5 2':1 4':1 | 3':1.5 2':0.5 R:2 | 3:0.5 1':1 3':0.5 4':1 5':1 | 4':2 R:2")
put("決まり", NL, ["めをそらしたら", "まけになるんだって", "わらったほうも", "まけなんだってさ", "かんたんなはずが", "なぜかどきどき", "ことばのうらで", "こころがなる"])   # 低い音から6度以上跳ぶ
put("きみも", "R:1 1':1 7:1 6:1 | b6:2 5:1 R:1 | R:1 3':1 2':1 1':1 | 7:3 R:1", ["ねえきみも", "てれてる"])                     # 2小節の句
CHM = "6':0.75 5':0.75 4':0.5 3':1 1':1 | 3':0.5 4':1 3':2 R:0.5 | 5':0.75 4':0.75 3':0.5 2':1 1':1 | 2':0.5 1':1 2':2 R:0.5 | 6':0.75 5':0.75 4':0.5 3':1 1':1 | 3':0.5 5':1 4':2 R:0.5 | 5':0.75 4':0.75 2':0.5 1':1 b7:1 | 7:0.5 1':1 2':2.5"
put("サビ1", CHM, ["あいしてるっていう", "たびにまけそうで", "かおがあつくなる", "ずるいよきみのめ"])                               # 高い音から下りてくる
put("本音", "R:3 3':0.5 2':0.5 | 3':1 2':0.5 7:2.5 | R:3 2':0.5 1':0.5 | 6:1 1':0.5 2':2.5 | R:3 3':0.5 4':0.5 | 5':1 3':0.5 2':2.5 | R:3 2':0.5 3':0.5 | 4':1 2':0.5 1':2.5",
    ["ほんとはね", "まけたいの", "なんどでも", "いわせたい"])                                                                     # 1拍早く食って入る
put("サビ2", CHM, ["すきだよってかえす", "こえがうらがえる", "めはそらさないよ", "まけずぎらいだし"])
put("サビ3", "R:1 1':0.5 3':0.5 5':1 6':1 | 5':1 4':3 | R:1 1':0.5 3':0.5 5':1 3':1 | 2':1 1':3 | R:1 3':0.5 4':0.5 5':1 6':1 | 5':1 3':3 | R:1 4':0.5 5':0.5 4':0.5 2':0.5 1':1 | 1':1 7:3",
    ["いつのまにか", "ほんきになって", "このあそびは", "もうおわらない"])                                                         # 休みから入って最後をのばす
RAPL = ("3:0.5 1':0.5 1':0.5 7:0.5 6:0.5 5:0.5 6:1 | 5:0.5 6:0.5 1':0.5 6:0.5 5:1.5 R:0.5 | 3:0.5 1':0.5 1':0.5 2':0.5 1':0.5 7:0.5 6:1 | 5:0.5 6:0.5 7:0.5 1':0.5 2':1.5 R:0.5 | "
        "2:0.5 7:0.5 7:0.5 6:0.5 5:0.5 3:0.5 5:1 | 6:0.5 5:0.5 3:0.5 5:0.5 6:1.5 R:0.5 | 3:0.5 1':0.5 2':0.5 3':0.5 2':0.5 1':0.5 7:1 | 6:0.5 7:0.5 1':0.5 2':0.5 1':1.5 R:0.5 | "
        "3:0.5 1':0.5 1':0.5 7:0.5 1':0.5 2':0.5 3':1 | 2':0.5 1':0.5 7:0.5 6:0.5 5:1.5 R:0.5 | 3:0.5 1':0.5 3':0.5 4':0.5 3':0.5 1':0.5 7:1 | 6:0.5 5:0.5 6:0.5 7:0.5 1':1.5 R:0.5 | "
        "2:0.5 7:0.5 1':0.5 2':0.5 3':0.5 2':0.5 1':1 | 7:0.5 6:0.5 5:0.5 6:0.5 1':1.5 R:0.5 | 3:0.5 1':0.5 3':0.5 5':0.5 4':0.5 3':0.5 1':1 | 2':0.5 1':0.5 7:0.5 1':0.5 2':1.5 R:0.5")
put("語り1", RAPL, ["ていうかさきみずるくない", "そのえがおひとつでぼくは", "かんたんにまけちゃうんだよ", "ずっとまえからきづいてたよ",
                  "でもいわないこれはひみつ", "ばれたらぜんぶおしまいだ", "だからきょうもまけたふりを", "ほっぺたがあかいのはなぜか"])                 # 低い音から6度以上跳ぶ（早口）
put("語り2", "R:1 3':0.5 2':0.5 1':1 2':1 | 2':4 | R:1 1':0.5 7:0.5 6:1 5:1 | 6:3 R:1 | R:1 3':0.5 4':0.5 5':1 4':1 | 3':4 | R:1 4':0.5 5':0.5 4':1 2':1 | 1':4",
    ["きみのこえがほしくて", "よあけまでつづけたい"])                                                                             # 4小節のばす長い句
put("こんどは", "2:0.5 7:1 1':0.5 3':1 2':1 | 1':1 7:1 R:2 | 3:0.5 1':1 3':0.5 4':1 3':1 | 1':1 6:1 R:2 | 2:0.5 1':1 2':0.5 3':1 2':1 | 1':1 7:0.5 5:0.5 R:2 | "
              "2:0.5 1':1 2':0.5 1':1 b6:1 | 5:1 3:1 R:2", ["こんどはきみが", "いってみてよほら", "ちいさなこえでも", "ちゃんときくから"])     # 低い音から6度以上跳ぶ
put("かぞえる", "R:1 1':0.5 2':0.5 3':1 2':1 | 1':1.5 7:0.5 1':2 | R:1 7:0.5 1':0.5 2':1 3':1 | 4':2 3':1 R:1 | R:4 | "
                "R:1 4':0.5 3':0.5 2':1 1':1 | 1':1.5 6:0.5 5:2 | R:1 b6:0.5 5:0.5 4:1 5:1 | 6:2 5:1 R:1 | R:4 | R:1 3':1 2':1 1':1 | 7:3 R:1",
    ["かぞえきれないあいしてるの", "ほんとはひとつだけでいいの", "きみだけ"])                                                       # 5小節の句（5＋5＋2）
put("サビ半", "6':1.5 5':0.5 4':1 3':1 | 1':3.5 R:0.5 | 5':1.5 4':0.5 3':1 2':1 | 1':3.5 R:0.5 | 6':1.5 5':0.5 4':1 5':1 | 3':3.5 R:0.5 | 5':1 4':0.5 2':0.5 1':1 2':1 | 7:3.5 R:0.5 | "
              "6':1.5 5':0.5 4':1 3':1 | 1':3.5 R:0.5 | 5':1.5 4':0.5 3':1 2':1 | 1':3.5 R:0.5 | 6':1.5 5':0.5 4':1 5':1 | 3':3.5 R:0.5 | 5':1.5 4':0.5 2':1 1':1 | 7:4",
    ["あいしてる", "ほんとうに", "まけでいい", "ずっとこのまま", "てれたかお", "みせあおう", "まけたのは", "ふたりとも"])                 # 高い音から下りてくる（半分の速さ）
put("最後の1回", "R:2 5:0.5 6:0.5 1':1 | 2':1.5 1':0.5 7:2 | R:2 6:0.5 1':0.5 3':1 | 2':1 1':1 b6:2 | 1':4", ["まけていいよ", "あしたもいってね"])   # 最後に1回だけ歌う新しい旋律（小節のまん中から入る）
assert not BAD, BAD


# ================= 伴奏 =================
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); root, rest = m[1], m[2]
    return root + ("sus4" if "sus4" in rest else "dim" if ("m7b5" in rest or "dim" in rest) else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")


def bass(b, pat="r---------------"):
    ch = S.chords[b]; r = low(ch, "E1"); root, third, fifth, sev, _ = G2.chord_info(simple(ch)); t3 = ((third - root) % 12) if third is not None else 7
    off = {"r": 0, "3": t3, "5": 7, "7": 10, "R": 12, "9": 14}; out = []; i = 0
    while i < 16:
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        out.append(f"R:{L * 0.25:g}" if pat[i] == "." else f"{N(r + off[pat[i]])}:{L * 0.25:g}" + ("!" if i % 8 == 0 else "")); i += L
    BASS.bar(b, " ".join(out))


def _ch(tracks, b, pat, center, n, acc=False):
    v = sorted(voice(S.chords[b], center, n))
    for j in range(n):
        out = []; i = 0
        while i < 16:
            L = 1
            while i + L < 16 and pat[i + L] == "-": L += 1
            out.append(f"R:{L * 0.25:g}" if pat[i] == "." else f"{N(v[j])}:{L * 0.25:g}" + ("!" if acc and i % 4 else "")); i += L
        tracks[j].bar(b, " ".join(out))


def _pat(p16):
    """16マスの型（x＝ダウン、-＝のばす、.＝休み）を、Strummer の型にする"""
    st = []; i = 0
    while i < 16:
        if p16[i] == "x":
            L = 1
            while i + L < 16 and p16[i + L] == "-": L += 1
            st.append({"slot": i, "off": 0.0, "dir": "d", "n": 3, "lo": 0.0, "hi": 1.0, "spread": 7, "len": L * 0.25 * 0.92}); i += L
        else: i += 1
    return {"strokes": st}
def driven(b, p16):                                                                  # 歪みギター（左右）のかき鳴らし。左は低い形、右は3和音
    if "x" not in p16: return
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=False)[:3]
    G2.play(DL, b, _pat(p16), lo, half=0, human=0.5, all_down=True)
    TR2[0] = G2.triad(c, TR2[0], top_lo=62, top_hi=70, groups=((2, 3, 4), (3, 4, 5))); G2.play(DR, b, _pat(p16), TR2[0], half=0, human=0.5, all_down=True)
TR2 = [None]
def _mask(pat, keep):                                                                 # keep(拍) が真の拍だけ残す（ほかは休み）
    out = list(pat)
    for i in range(16):
        if not keep(i // 4): out[i] = "."
    for i in range(16):                                                               # 休みのあとの「のばす」は休みに
        if out[i] == "-" and (i == 0 or out[i - 1] == "."): out[i] = "."
    return "".join(out)
def saw(b, pat="x---------------", center=68):                                       # フューチャーロック版: 広い和音のシンセ＋歪みギター
    kind = S.scene_of(b)[3]; name = S.scene_of(b)[0]
    if kind == "drop":                                                                # この曲だけのもの: ドロップはシンセとギターが1拍ずつ交互
        _ch(SAW, b, _mask(pat, lambda k: k % 2 == 0), center, 5, acc=True); driven(b, _mask(pat, lambda k: k % 2 == 1))
    elif kind == "chorus" or name == "刻み":
        _ch(SAW, b, pat, center, 5, acc=True); driven(b, pat)                          # サビ: 同じリズムでいっしょに刻む
    else: _ch(SAW, b, pat, center, 5, acc=True)
def pad(b, center=66): _ch(PAD, b, "x---------------", center, 3)
def ep(b, pat="x-------x-------", center=66): _ch(EP, b, pat, center, 4)


def swell(b):
    v = sorted(voice(S.chords[b], 68, 3))
    for j in range(3): SWELL[j].bar(b, f"{N(v[j])}:4")


def arp(b, k=0):
    """16分のかけ上がり（人間が気に入った「ピロピロピロピーン」）"""
    t = sorted(voice(S.chords[b], 75, 4)); u = t + [t[0] + 12, t[1] + 12]
    o = ([0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3], [0, 2, 1, 3, 2, 4, 3, 5, 4, 3, 2, 1, -1, -1, -1, -1], [0, 1, 2, 3, -1, -1, 2, 3, 4, 5, -1, -1, 4, 3, 2, 1])[k % 3]
    ARP.bar(b, " ".join("R:0.25" if x < 0 else f"{N(u[x])}:0.25" for x in o))


TR = [None]
_ss = sorted(G2.patterns("弾き語り風"), key=lambda p: (abs(p["テンポ"] - 150), -p["打数"]))
PGL, PGR = [p["id"] for p in _ss[0:4:2]], [p["id"] for p in _ss[1:5:2]]
GARP = ("0---1---2---1---", "0---2---1---2---", "0-1-2---1---2---", "2---1---0---1---")


def strum(b, i, right=True):
    c = simple(S.chords[b]); G2.play(SL, b, PGL[(i // 2) % 2], G2.low_shape(c, with_third=True), half=i % 2, human=0.6, single=False)
    if right: TR[0] = G2.triad(c, TR[0], top_lo=64, top_hi=71, groups=((2, 3, 4), (3, 4, 5))); G2.play(SR, b, PGR[(i // 2) % 2], TR[0], half=i % 2, human=0.6, single=False)


def garp(b, i):
    TR[0] = G2.triad(simple(S.chords[b]), TR[0], top_lo=64, top_hi=71, groups=((2, 3, 4), (3, 4, 5))); G2.arp(SR, b, GARP[i % 4], TR[0])


def alt(b, pat, step=0.5):
    """交互の刻み: 左ギター(g) → ベルのピアノ(e) → 右ギター(r) → プラック(p) を pat の文字の順に回す。1文字＝step 拍（8分 0.5・16分 0.25）。'.'＝休み"""
    n = len(pat); assert abs(n * step - 4) < 1e-6, (pat, step)
    tones = sorted(voice(S.chords[b], 74, 4), reverse=True); k = 0; e_out, p_out, te, tp = [], [], 0.0, 0.0
    gl, gr = ["."] * 16, ["."] * 16
    c = simple(S.chords[b]); shL = G2.low_shape(c, with_third=True); TR[0] = G2.triad(c, TR[0], top_lo=64, top_hi=71, groups=((2, 3, 4), (3, 4, 5)))
    for s, ch in enumerate(pat):
        at = s * step
        if ch == ".": continue
        if ch in "gr":
            g = gl if ch == "g" else gr; q = int(at / 0.25); g[q] = str(k % 3)
            for z in range(q + 1, min(16, q + int(step / 0.25))): g[z] = "-"
        elif ch == "e":
            if at - te > 1e-6: e_out.append(f"R:{at - te:g}")
            e_out.append(f"{N(tones[k % 4])}:{step * 0.9:g}"); te = at + step * 0.9
        elif ch == "p":
            if at - tp > 1e-6: p_out.append(f"R:{at - tp:g}")
            p_out.append(f"{N(tones[k % 4] + 12)}:{step * 0.9:g}"); tp = at + step * 0.9
        k += 1
    if any(x != "." for x in gl): G2.arp(SL, b, "".join(gl), shL[-3:])
    if any(x != "." for x in gr): G2.arp(SR, b, "".join(gr), TR[0])
    if e_out: EPX.bar(b, " ".join(e_out + ([f"R:{4 - te:g}"] if 4 - te > 1e-6 else [])))
    if p_out: ARP.bar(b, " ".join(p_out + ([f"R:{4 - tp:g}"] if 4 - tp > 1e-6 else [])))


def fill(b, kind):
    if kind == 0: fill_cresc(D, b, 2, True)
    elif kind == 1: fill_cresc(D, b, 1, False)
    elif kind == 2: D.S[b] = D.S[b][:8] + "X.X..X.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25 A3:0.25! F3:0.5!")
    elif kind == 3: D.S[b] = D.S[b][:8] + "XX......"; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:2.5 C4:0.25 C4:0.25 A3:0.25 A3:0.25! F3:0.25! D3:0.25!")
    elif kind == 4: D.S[b] = D.S[b][:12] + "x.xX"; D.H[b] = D.H[b][:12] + "...."


# フック（歌なし・フックのシンセ・1＝Ab4）: 「き・み・の・ば・ん」と5つの音で相手に順番を渡すように、最後を上で止める。歌のサビとは別の形
HK = ("3':0.75 2':0.75 1':0.5 5:1 R:1", "R:1 6:0.5 1':0.5 2':2", "3':0.75 4':0.75 3':0.5 1':1 R:1", "5':2 R:2")
def hook(b, i): HOOK.bar(b, mel(HK[i % 4], 0))

GM = Groove("tresillo"); GQ = Groove("pogo")
NO = "................"
BM = ("r--r--r-r--r--5-", "r--r--5-r--R--r-", "r--r--r-5--r--3-", "r--5--r-R--r--5-")      # ベース（3・3・2）: キックのトレシージョにそろえる
BL = ("r-------5---R---", "r-----3-5-------", "r-------R---5-3-", "r---5---R-9-R-5-")
SOLO_PH = [p["id"] for p in sorted(G2.phrases(offbeat16=6, min_single=6), key=lambda p: (abs(p["テンポ"] - 150), p["id"]))[:6]]


def full(b, i, k=0, gtr=True):
    GM.drums(D, b, i + k); bass(b, BM[(i + k) % 4]); saw(b, GM.C[(i + k) % 4]); ep(b, ("x-------x-------", "x-----x---x-----")[i % 2])
    if gtr: strum(b, i + k)


def quiet(b, i, k=0): GQ.drums(D, b, i + k)
def light(b): D.set(b, "X.........X.....", NO, "..x...x...x...x.")



ROT = [0]
def rot_bar(b, step, k0=0):
    """「あ・い・し・て・る」の5つの音（サビの頭 6' 5' 4' 3' 1'）を、ベルのピアノ → プラック → 左ギター → リード の4つで順番に回す（k0＝通しの番号）"""
    mot = [77, 75, 73, 72, 68]                                                          # F5 Eb5 Db5 C5 Ab4（変イ長調の 6' 5' 4' 3' 1'）
    n = int(4 / step); outs = {"e": [], "p": [], "l": []}; tm = {"e": 0.0, "p": 0.0, "l": 0.0}; gl = ["."] * 16
    c = simple(S.chords[b]); shL = G2.low_shape(c, with_third=True)
    for s_ in range(n):
        k = k0 + s_; who = "epgl"[k % 4]; at = s_ * step; pitch = mot[k % 5]
        if who == "g":
            q = int(at / 0.25); gl[q] = str(k % 3)
            for z in range(q + 1, min(16, q + int(step / 0.25))): gl[z] = "-"
            continue
        if at - tm[who] > 1e-6: outs[who].append(f"R:{at - tm[who]:g}")
        outs[who].append(f"{N(pitch + (12 if who == 'p' else 0))}:{step * 0.9:g}"); tm[who] = at + step * 0.9
    for who, tr in (("e", EPX), ("p", ARP), ("l", HOOK)):
        if outs[who]:
            if 4 - tm[who] > 1e-6: outs[who].append(f"R:{4 - tm[who]:g}")
            tr.bar(b, " ".join(outs[who]))
    if any(x != "." for x in gl): G2.arp(SL, b, "".join(gl), shL[-3:])


_last = [None]
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "刻み":                                                     # 前奏（v10）: この曲の物語だけの始まり
        #   1〜2小節: 通話の呼び出し音を楽器で（ベルのピアノ「トゥルル、トゥルル」→ プラックが1つ上で返す）
        #   3〜6小節: サビの「あ・い・し・て・る」の5つの音を、4つの楽器（ベルのピアノ → プラック → 左ギター → リード）で順番に回す。
        #            5音を4人で回すので、回るたびに言い出す楽器がずれる＝「順番が回る遊び」。8分 → 16分で速くなる（急）
        #   7小節: 照れて全員が止まり、心臓の音だけ（間）。8小節: 全員で Abmaj9（最後の1回の旋律の和音を先に聞かせる）
        if i in (0, 1):
            tr = EPX if i == 0 else ARP; base = 80 if i == 0 else 84; sh_ = 0 if i == 0 else 2
            tr.bar(b, f"{N(base + sh_)}:0.25 {N(base - 3 + sh_)}:0.25 {N(base + sh_)}:0.25 R:0.25 {N(base + sh_)}:0.25 {N(base - 3 + sh_)}:0.25 {N(base + sh_)}:0.25 R:2.25")
            if i == 1: fxh(b, 2, "rev", 2)
            pad(b, 64)                                                  # v11: 呼び出し音だけだと -36dB と小さすぎたので、うすいパッドを下に敷く
        elif i in (2, 3, 4, 5):
            step = 0.5 if i < 4 else 0.25; rot_bar(b, step, k0=ROT[0]); ROT[0] += int(4 / step)
            if i == 2: D.set(b, "X.......X.......", NO, NO)
            if i == 3: D.set(b, "X.......X.......", "....x.......x...", NO); bass(b, "r---------------")
            if i == 4: GM.drums(D, b, 0); bass(b, BM[0]); fxh(b, 0, "riser", 8)
            if i == 5: GM.drums(D, b, 1); bass(b, BM[1]); D.S[b] = D.S[b][:8] + "x.x.xxxx"
        elif i == 6:
            heart(b); fxh(b, 3.5, "glitch", 0.5)                        # 照れた間: 心臓の音だけ
        else:
            GM.drums(D, b, 2); bass(b, "r-----3-5---R---"); saw(b, "x--x--x-x-------"); pad(b, 64); swell(b); crash(D, b, "C2", 4)
            fxh(b, 0, "impact", 2); fxh(b, 0.5, "kira", 1); D.set(b, D.K[b][:12] + "....", D.S[b][:12] + "....", D.H[b][:12] + "....")
    elif n == "通話":                                                   # 通話の夜: 右ギターの分散和音・パッド・ベース。5小節めから軽い4つ打ち（たてノリ）
        garp(b, i); pad(b, 64); bass(b, BL[i % 4])
        if i >= 4: quiet(b, i)
        if i == 0: chime(b, 0)
        if last: fill(b, 1); fxh(b, 2, "rev", 2)
    elif n == "はじめよう":                                             # 「じゃあやろう」: 一度しずまって、ふくらむ和音。最後に上がる音
        pad(b, 66); swell(b); bass(b, "r---------------"); light(b)
        if i == 1: heart(b)
        if last: fill(b, 0); fxh(b, 0, "riser", 4)
    elif n == "決まり":                                                 # ルールの説明: 全員のトレシージョ。2小節ごとの句の終わりに交互の刻み
        full(b, i, gtr=i % 2 == 0)
        if i % 2 == 1: alt(b, "....gerp" if i % 4 == 1 else "..g.e.rp")
        if i == 0: crash(D, b, "C2", 4); fxh(b, 0, "impact", 2)
        if i == 8: crash(D, b, "C2", 4)
        if last: fill(b, 3); fxh(b, 2, "rev", 2)
    elif n == "きみも":                                                 # 「ねえきみも照れてる？」: ほとんど止める。ベルのピアノと心臓の音だけ
        ep(b, "x---------------", 64); pad(b, 64); bass(b, "r---------------" if i >= 2 else "................")
        if i in (0, 2): heart(b)
        if last: fxh(b, 0, "riser", 4); D.set(b, NO, "........x.x.xxxx", NO)
    elif n in ("サビ1", "サビ2", "サビ3"):                              # サビ: 全員。「あいしてる」の頭にきらめき。4小節めと8小節めは交互の刻み
        k = {"サビ1": 0, "サビ2": 1, "サビ3": 2}[n]
        full(b, i, k=k, gtr=i % 4 != 3)
        if i % 4 == 3: alt(b, ("g.e.r.p.", "gerpgerp", "g.e.rprp")[k] if i == 7 else "....gerp")
        elif i % 2 == 1: arp(b, i + k)
        if i % 4 == 0: crash(D, b, "C2", 4)
        if i == 0: fxh(b, 0, "impact", 2); fxh(b, 0.5, "kira", 1)
        if i == 4: fxh(b, 0, "kira", 1)
        if last:
            fill(b, (2, 0, 3)[k])
            if n == "サビ1": fxh(b, 2, "down", 2)
            elif n == "サビ2": fxh(b, 2, "rev", 2)
            else: fxh(b, 3, "glitch", 0.5)
    elif n == "本音":                                                   # 本音: 静か。ベルのピアノ・パッド・チャイム・心臓の音。後半は軽い4つ打ち
        pad(b, 64); ep(b, "x---------------", 64); bass(b, BL[i % 4] if i >= 2 else "r---------------")
        if i >= 4: quiet(b, i)
        if i in (0, 4): chime(b, 0)
        if i in (1, 5): heart(b)
        if last: fill(b, 0); fxh(b, 0, "riser", 4)
    elif n in ("ドロップ1", "ドロップ2"):                                # ドロップ: 広い和音の刻みと、16分の交互の刻み。低く落ちる音で入る
        k = 0 if n == "ドロップ1" else 2
        GM.drums(D, b, i + k); bass(b, BM[(i + 1) % 4]); saw(b, "x--x--x-x--x--x-" if i % 2 == 0 else "x-x-x--x-x-x-x--"); swell(b)
        if not last: alt(b, "gerpgerpgerpgerp" if i % 2 else "gerpgerp", step=0.25 if i % 2 else 0.5)
        if i == 0: fxh(b, 0, "subdrop", 2); crash(D, b, "C2", 4)
        if i % 4 == 0 and i: fxh(b, 0, "kira", 1); crash(D, b, "C2", 4)
        if last: D.set(b, "X...............", "X...............", NO); fxh(b, 1, "glitch", 0.5); fxh(b, 2, "rev", 2)
    elif n in ("フック1", "フック2"):                                    # 歌なしのフック: フックのシンセが「きみの番」を渡す。交互の刻み（8分）
        full(b, i, k=1, gtr=False); hook(b, i); alt(b, "gerpgerp")
        if i == 0: crash(D, b, "C2", 4); fxh(b, 0, "impact", 2)
        if last: fxh(b, 2, "riser", 2)
    elif n == "語り1":                                                   # 語り（早口の本音）: トレシージョのドラムとベース。左ギターとベルのピアノが8分の裏で交互に切り刻む
        GM.drums(D, b, i); bass(b, BM[(i + 2) % 4]); pad(b, 62)
        alt(b, (".g.e.g.e", ".e.g..g.", ".g.e.e.g", "..g.e...")[i % 4])
        if i % 4 == 3: fxh(b, 3.5, "glitch", 0.5)
        if i == 8: crash(D, b, "C2", 4); fxh(b, 0, "kira", 1)
        if last: fill(b, 4); fxh(b, 2, "rev", 2)
    elif n == "ソロ":                                                    # リードギターのソロ（右ギターの分散和音とベースとドラム）
        GM.drums(D, b, i + 1); bass(b, BM[i % 4]); garp(b, i); saw(b, "x---------------")
        if i % 2 == 0: _last[0] = G2.play_phrase(LS, b, SOLO_PH[(i // 2) % len(SOLO_PH)], [simple(S.chords[b]), simple(S.chords[b + 1])], {8, 10, 0, 1, 3, 5, 7}, start=_last[0], lo=59, hi=80)
        if i == 0: crash(D, b, "C2", 4)
        if last: fill(b, 3)
    elif n == "語り2":                                                   # 長い句の語り: ふくらむ和音とパッド、軽い4つ打ち
        pad(b, 66); swell(b); bass(b, BL[i % 4]); quiet(b, i)
        if i == 0: chime(b, 0, down=True)
        if i in (3, 7): heart(b)
        if last: fill(b, 0); fxh(b, 0, "riser", 4)
    elif n == "こんどは":                                                # 「こんどはきみが言って」: 全員が戻る（ギターは左だけ）
        full(b, i, k=2, gtr=True)
        if i == 0: crash(D, b, "C2", 4); fxh(b, 0, "impact", 2)
        if i % 2 == 1: arp(b, i)
        if last: fill(b, 2)
    elif n == "かぞえる":                                                # 数えきれない「あいしてる」: 静かから始まり、9小節めから全員
        if i < 8:
            pad(b, 64); ep(b, "x-------x-------", 64); bass(b, BL[i % 4]); light(b) if i < 4 else quiet(b, i)
            if i in (2, 6): heart(b)
            if i == 0: chime(b, 0)
        else:
            full(b, i, k=3, gtr=i < 11); (i == 8 and crash(D, b, "C2", 4))
            if i == 11: alt(b, "gerpgerpgerpgerp", step=0.25); fxh(b, 2, "rev", 2)
    elif n == "サビ半":                                                  # 半分の速さのサビ: 長い音。ドラムは4分のキックで重く、ふくらむ和音とパッド。後半8小節は交互の刻みが重なる
        quiet(b, i); bass(b, BL[i % 4]); saw(b, "x-------x-------"); pad(b, 66); swell(b)
        if i >= 8 and i % 2 == 1: alt(b, "g.e.r.p." if i < 14 else "gerpgerp")
        if i in (0, 8): crash(D, b, "C2", 4); fxh(b, 0, "kira", 1)
        if i == 7: heart(b)
        if last: fill(b, 1); fxh(b, 2, "down", 2)
    elif n == "最後の1回":                                               # 最後に1回だけの旋律: ベルのピアノと右ギターの分散和音とパッド。最後の Abmaj9 は鳴らしたままで終わる
        pad(b, 64); garp(b, i); bass(b, "r---------------" if i < 4 else "r---------------")
        ep(b, "x-------x-------" if i < 4 else "x---------------", 64)
        if i == 0: chime(b, 0)
        if last: fxh(b, 0, "kira", 1)

for b, hits in FXH.items():
    out, t = [], 0.0
    for at, name, L_ in sorted(hits):
        if at < t - 1e-6: continue
        if at - t > 1e-6: out.append(f"R:{at - t:g}")
        out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
    if 4 - t > 1e-6: out.append(f"R:{4 - t:g}")
    if hits: FXT.bar(b, " ".join(out))
SL.end(S.nb); SR.end(S.nb); LS.end(S.nb); DL.end(S.nb); DR.end(S.nb)
S.fade_out = 0
S.desc = ("仮: 重音テトのカワイイ・フューチャーベース（150・変イ長調・約4分27秒）。夜の通話ごしの「あいしてる」の言い合い。わざと負けたふりの本音が、最後はふたりとも負けになる。"
          "音源は「透過率100%」と同じ。ベースだけで始まり、最後に1回だけの新しい旋律で終わる。トレシージョ（3・3・2）。交互の刻みと、照れた所の心臓の音。自作")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import *
path = sys.argv[1]
humanize(path, "シンセのかけ上がり（矩形波のプラック）", mid=90, down=12, up=10, seed=46)
js = load(path); print("  ギターの強さ:", SL.velocity(js) + SR.velocity(js) + LS.velocity(js) + DL.velocity(js) + DR.velocity(js)); save(path, js)
if VOCAL:
    backing(path, 0.9)
    remark(path, S, std_mark(("chorus",)))
    remark(path, S, lambda x: x["mark"].replace("!", "").replace("?", ""))
    vocal_polish(path, S, {"intro": 8, "verse": 8, "pre": 12, "chorus": 16, "bridge": 6, "outro": 6, "break": 8, "drop": 8, "solo": 8}, scoop=0.06, slash=0.25, vib_min_beats=1.5, vib_start=0.45, auto=0.6, breaths=0.0)
    harmony(path, S, [("サビ半", 8, None, KA)], vol=0.2)
    # v8 で声の高い所の持ち上げ（6.5kHz +10dB・2.6kHz +4dB）を +4・+2 に弱めたが、点は変わらなかった（7.16 → 7.13）ので、透過率100% と同じ調整にもどした
    voice_by_scene(path, S, {}, default="cute", tweak={"cute": {"formant": 1.15, "consonant": 2.0, "glide": 0.7, "legato": 0.0, "eq": [["peak", 220, 0.8, 1], ["peak", 1600, 1.2, 0], ["peak", 2600, 2.0, 4], ["hshelf", 6500, 0.7, 10]], "deess": -5.0}})
    sing_ends(path, S, human=0.3)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path); drum_center(js)
if VOCAL:                                                                           # 歌のあるサビは、広い和音とかけ上がりを 0.8 倍（透過率100% と同じ）
    for p_ in js["parts"]:
        if "広い和音" in p_["role"] or "かけ上がり" in p_["role"]:
            g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
            for name in ("サビ1", "サビ2", "サビ3", "サビ半"):
                for b in S.sc(name): g[b] = round(g[b] * 0.8, 4)
            p_["barGain"] = g[:S.nb]
INTRO_G = (1.0, 1.0, 0.75, 0.85, 0.95, 1.0, 1.0, 1.0)                                # 前奏の刻みの強さ（だんだん強く）
for p_ in js["parts"]:
    if any(k_ in p_["role"] for k_ in ("Lギター", "Rギター", "交互の刻み", "かけ上がり", "フックのシンセ")):
        g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
        for j_, b in enumerate(S.sc("刻み")): g[b] = round(g[b] * INTRO_G[j_], 4)
        p_["barGain"] = g[:S.nb]
js["guitarWobble"] = False
GM.apply(js)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]   # 歌の版: 歌をなぞるリードはパートごと外す
save(path, js)
final_gain(path, {"刻み": 2.0, "通話": 1.5, "ソロ": 1.0})                         # 2026-12-02: 前奏が -17 と小さかったので上げた（v2）
