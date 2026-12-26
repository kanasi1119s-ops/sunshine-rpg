#!/usr/bin/env python3
# U17-51「流星痕」（りゅうせいこん・仮）— ボカロ・重音テト × ギターロックのバンド（2026-12-26）
# 人間「バンプオブチキンみたいな曲を作ってください。コンセプトは流れ星」
#
# 手本にしたのは、公開の分析記事に書かれている「作り方」だけ（docs/sound/guitar-rock-band-guide.md）: 同じ形をくり返すギターの下でベースが動く／分数コード／sus4 で待たせる／
#   同じ音をくり返してから動く旋律／物語のように進む歌詞／まっすぐな8ビート。実際の曲の旋律・歌詞・和音の並び・フレーズは写していない（CLAUDE.md 1-1）。
#
# 物語: 主人公（ぼく）は、流れ星のほう。46億年ただよってきた、名前のない砂つぶ。青い灯りに引かれて、曲がらずに落ちることを選ぶ。燃えるのは1秒だけ。
#   切れた街灯の下で、君がうつむいている。顔を上げた君と目が合い、君が「ナガレボシ」と言う。生まれて初めてついた名前。1秒しか使えない、一つだけの名前。
#   なのに君は、願いごとをするために、目を閉じてしまう。まぶたの裏は、まっくら。「三度も言わなくていいよ。初めの一度で聞こえた」。でも、ぼくは ただの石で、願いは叶えられない。
#   いちばん近くで その願いを聞いたのは、君の耳。だから、目をあけて。暗い場所にいたから、ぼくが見えたんだよ。——君が目をあけたとき、ぼくは
#   （ここで歌が切れる。地上から見た、本当の1秒が、1度だけ光る）もういない。白い傷（流星痕）が、風にほどけるまで、君はもう、下を向かない。
# 形: くらやみ4 点火8 砂つぶ16 青い灯り8 サビ1 16 間奏4 街灯8 目が合う8 サビ2 16 ソロ8 まぶた12 石の告白12 サビ3 16 さよなら8 一秒2 光のあと10 ＝156小節（154・約4分3秒）
#   骨組みは形のくじ（form_dice.py 1226・2718）から: 始まり＝最後のサビの旋律（の形）を、別の楽器で先に聞かせる／旋律の芯＝休みから入って、高い音を強く／
#   崩し＝旋律は1つの音に居すわり、下の和音だけが動く・いちばん高い音は曲の中で1回だけ・まぶたの句は3小節ずつ
# この曲だけのもの:
#   ① 動かない星と、落ちる星: ソ♯・ラ♯・レ♯ の3つの音は、ほとんどの和音に合う。ギターはこの3つを同じ形でくり返し（動かない星）、ベースだけが半音ずつ落ちていく（落ちる星）
#   ② サビの頭の「穴」: 「（ ）みつけて」は、1拍めが空いている（バンドの一打だけ）。最後のサビの「め・をあけて」は1音多く、「め」がその穴をうめる
#   ③ まぶたの裏では役が逆になる: ベースが動かず、上の和音だけが動く。ドラムは消える
#   ④ サビの和音は、最後の1回（さよなら）だけ、短調の影（ド♯m6）が消えて、明るいまま、いちばん高い音（ファ）に届く
#   ⑤ 本当の1秒: 歌が途中で切れたあと、前奏の8小節（星の3つの音と、落ちるベース）を、ちょうど1秒にちぢめて、左から右へ1度だけ鳴らす
# 旋律: Aメロは低いレ♯に、サビは1オクターブ上のレ♯に居すわる（同じ音が、暗い所と燃える所で鳴る）。最後の言葉も、低いレ♯で終わる
# ドラム: 人がたたいた演奏（Groove MIDI Dataset・CC BY 4.0）を、ずれと強さのまま使う。入り方・フィル・行進・キメは自分で書いた
# 使わないもの: クラップ・上がる音（キュイーン）・オーケストラの楽器・コーラスを掛けたギター・歌の旋律をなぞるリード。歌詞に「っ」「ー」は使わない。助詞の は・へ は「わ・え」と書いて歌わせる
# 声: クリア（1曲通して1種類）。「ナガレボシ」だけは、君の声（やわらかい声）
# 使い方は u17_50 と同じ（道具は kenban_lib.py）。ギターは GTR=1 で別の JSON に書き出し、ステムとして足す
import os, sys, json, random, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kenban_lib as K
from kenban_lib import *
BPM = 154; TITLE = "流星痕"

# ================= 場面と和音 =================
FALL = ["G#add9", "D#/G", "F#69", "C#add9/F", "C#m6/E", "G#/D#", "C#maj7", "D#7sus4"]                       # 落ちるベース: ソ♯ ソ ファ♯ ファ ミ レ♯ ド♯
PRE = ["C#maj7", "C7/E", "Fm7", "D#m7", "C#maj7", "A#7/D", "D#7sus4", "D#7"]
CHO = ["C#add9", "G#/C", "Bmaj7", "A#m7", "G#add9", "D#/G", "F#69", "F7sus4|F7", "A#m7", "Cm7", "C#maj7", "C#m6", "G#/D#", "D#7sus4|D#7"]
LID = ["G#maj7", "F#/G#", "C#/G#", "C#m/G#"]
CHS = [("くらやみ", "intro", FALL[:4]), ("点火", "intro", FALL), ("砂つぶ", "verse", FALL + FALL[:4] + ["A#m7", "G#/C", "C#maj7", "D#7sus4"]), ("青い灯り", "pre", PRE), ("サビ1", "chorus", CHO + ["G#add9", "G#add9"]),
       ("間奏", "solo", FALL[:4]), ("街灯", "verse", ["G#add9|D#/G", "F#69|C#add9/F", "C#m6/E|G#/D#", "C#maj7|D#7sus4"] * 2), ("目が合う", "pre", PRE), ("サビ2", "chorus", CHO + ["G#add9", "G#add9"]),
       ("ソロ", "solo", CHO[:8]), ("まぶた", "bridge", LID * 3), ("石の告白", "bridge", ["Fm7", "D#/G", "G#", "A#m7", "G#/C", "C#maj7", "A#7/D", "D#7sus4", "D#7sus4", "D#7sus4", "D#7", "D#7"]),
       ("サビ3", "chorus", CHO + ["Fm7", "F#69|F7"]), ("さよなら", "chorus", ["A#m7", "Cm7", "C#maj7", "C#maj7", "G#/D#", "A#7/D", "D#7sus4", "D#7sus4"]), ("一秒", "break", ["G#add9", "G#add9"]),
       ("光のあと", "outro", FALL[:7] + ["C#m6", "G#add9", "G#add9"])]
MIN4 = [8, 10, 0, 1, 3, 4, 7]                                                          # 変イ長調の6度だけ半音下（C#m6 の所）
KEYS = {"F#69": scale(1), "F#/G#": scale(1), "C#m6/E": MIN4, "C#m6": MIN4, "C#m/G#": MIN4, "C7/E": [5, 7, 8, 10, 0, 1, 4], "D#m7": scale(1), "A#7/D": scale(3), "Bmaj7": scale(6), "F7": [5, 7, 9, 10, 0, 1, 3], "F7sus4": scale(1)}
K.setup(TITLE, BPM, CHS, home=scale(8), keys=KEYS, total=156)

# ================= 歌 =================
A1 = ["R.5 す/C4/.5 な/D#4/.5 つ/D#4/.5 ぶ/D#4/.5 く/F4/.5 ら/D#4/.5 い/D#4/.5 | の/D#4/1.5 R2.5",
      "R1 ち/F#4/.5 い/D#4/.5 さ/D#4/.5 な/D#4/.5 ぼ/F4/.5 く/D#4/.5 | わ/C#4/2 R2",
      "R.5 な/C#4/.5 ま/D#4/.5 え/D#4/.5 も/D#4/.5 な/E4/.5 く/D#4/.5 て/C#4/.5 | R2 か/D#4/.5 え/C4/.5 る/C4/.5 ば/C4/.5",
      "しょ/D#4/.5 も/D#4/.5 な/F4/1 い/D#4/2.5 | R3.5",
      "よ/C4/.5 ん/D#4/.5 じゅ/D#4/.5 う/D#4/.5 ろ/D#4/.5 く/D#4/.5 お/F4/.5 く/D#4/.5 | ね/D#4/.5 ん/C4/1 R2.5",
      "R1.5 く/D#4/.5 ら/F#4/.5 い/F#4/.5 み/D#4/.5 ち/F4/.5 | を/F4/2 R2",
      "R.5 ひ/C#4/.5 と/F4/.5 り/D#4/.5 で/C#4/1 と/C#4/.5 お/D#4/.5 | く/D#4/1.5 R.5 な/D#4/.5 が/G#4/.5 れ/F4/.5 て/D#4/.5",
      "い/F4/.5 た/F4/2.5 R1 | R4"]
B1 = ["あ/F4/.5 お/G#4/.5 い/F4/1 あ/F4/.5 か/G#4/.5 り/G#4/.5 が/G#4/.5 | ひ/G4/.5 と/A#4/.5 つ/G4/.5 み/A#4/1 え/G4/.5 た/E4/1",
      "R.5 ち/F4/.5 か/G#4/.5 づ/G#4/.5 く/G#4/.5 ほ/C5/.5 ど/G#4/1 | か/F#4/.5 ら/A#4/.5 だ/A#4/.5 が/A#4/.5 あ/A#4/.5 つ/C#5/.5 い/A#4/1",
      "R.5 ま/G#4/.5 が/C5/.5 れ/C5/.5 ば/G#4/.5 ま/C5/.5 だ/G#4/1 | な/A#4/.5 が/D5/.5 い/A#4/.5 よ/D5/1 る/A#4/.5 だ/G#4/1",
      "そ/G#4/.5 れ/A#4/.5 で/A#4/.5 も/G#4/.5 ぼ/C#5/.5 く/A#4/.5 わ/G#4/1 | め/C#5/.5 を/A#4/.5 そ/G4/.5 ら/A#4/.5 さ/A#4/.5 な/C#5/.5 い/A#4/1"]
C1 = ["R1 み/A#4/.5 つ/D#5/.5 け/D#5/1 て/D#5/2 み/A#4/.5 つ/D#5/.5 け/D#5/1 て/D#5/1",
      "R.5 よ/D#5/.5 ぞ/D#5/.5 ら/C#5/.5 に/A#4/.5 つ/D#5/1 い/C#5/.5 | た/A#4/.5 き/A#4/.5 ず/C#5/2 R1",
      "R.5 い/A#4/.5 ち/A#4/.5 びょ/A#4/.5 う/A#4/.5 だ/C5/.5 け/A#4/1 | ひ/A#4/.5 か/C5/1 る/A#4/1.5 R1",
      "R1 ぼ/C#5/.5 く/A#4/.5 わ/A#4/1 こ/G#4/.5 こ/A#4/.5 | だ/A#4/2 よ/A4/1.5 R.5",
      "R.5 だ/C#5/.5 れ/A#4/.5 か/A#4/.5 し/A#4/.5 た/C#5/.5 を/A#4/.5 む/A#4/.5 | い/C5/.5 て/C5/.5 い/C5/.5 る/C5/.5 な/D#5/.5 ら/C5/1 R.5",
      "R.5 い/C5/.5 ま/G#4/.5 か/G#4/.5 お/C5/.5 を/C5/.5 あ/C#5/1 | げ/E5/1.5 て/C#5/1.5 R1",
      "R.5 こ/G#4/.5 の/C5/.5 こ/D#5/.5 え/C5/.5 が/C5/.5 と/A#4/.5 ど/C5/.5 | く/A#4/1 ま/C#5/.5 え/A#4/.5 に/G4/1 R1",
      "R.5 も/C5/.5 う/A#4/.5 も/G#4/.5 え/A#4/.5 つ/A#4/.5 き/C5/1 | る/A#4/.5 か/A#4/.5 ら/G#4/2 R1"]
A2 = ["き/D#4/.75 れ/C4/.25 た/C4/.5 ま/C4/.5 ま/D#4/.5 の/D#4/.5 が/C4/.5 い/D#4/.5 | と/F#4/.5 う/F#4/.5 の/F#4/.5 し/D#4/.5 た/F4/1 R1",
      "R.5 そ/C#4/.5 こ/E4/.5 だ/E4/.5 け/D#4/.5 よ/G#4/.5 る/D#4/.5 が/C4/.5 | こ/F4/.5 く/C#4/.5 な/C#4/.5 る/C#4/.5 ば/C#4/.5 しょ/D#4/1 R.5",
      "R.5 き/C4/.5 み/D#4/.5 わ/D#4/.5 ひ/D#4/.5 と/G4/.5 り/D#4/.5 で/D#4/.5 | う/D#4/.5 つ/F#4/.5 む/F#4/.5 い/D#4/.5 て/F4/.5 い/D#4/.5 た/C#4/1",
      "R.5 ぼ/E4/.5 く/C#4/.5 の/C#4/.5 こ/C4/.5 と/D#4/.5 な/C4/.5 ど/C4/.5 | し/C#4/.5 ら/F4/.5 な/F4/.5 い/D#4/.5 で/D#4/1.5 R.5"]
B2 = ["ふ/F4/.5 い/G#4/.5 に/G#4/1 き/F4/.5 み/G#4/.5 が/G#4/1 | か/G4/.5 お/A#4/.5 を/A#4/.5 あ/G4/1 げ/A#4/.5 た/C5/1",
      "こ/C5/.5 え/G#4/.5 も/G#4/.5 だ/F4/.5 さ/G#4/.5 ず/F4/.5 に/F4/1 | こ/F#4/.5 ち/A#4/.5 ら/A#4/.5 を/A#4/.5 み/C#5/1 て/A#4/.5 る/A#4/.5",
      "ひ/G#4/.5 ろ/C5/.5 い/G#4/.5 よ/C5/1 る/G#4/.5 で/G#4/1 | ぼ/D5/.5 く/A#4/.5 ら/A#4/1 ふ/A#4/.5 た/D5/.5 り/D5/1",
      "た/C#5/.5 し/A#4/.5 か/A#4/.5 に/G#4/.5 い/C#5/1 ま/A#4/1 | め/C#5/.5 が/A#4/.5 あ/C#5/.5 う/A#4/.5 ん/A#4/.5 だ/A#4/.5 R1"]
C2 = ["R1 み/A#4/.5 つ/D#5/.5 け/D#5/1 た/D#5/2 み/A#4/.5 つ/D#5/.5 け/D#5/1 た/D#5/1",
      "き/A#4/.5 み/D#5/.5 の/D#5/.5 め/D#5/.5 の/C#5/.5 な/D#5/.5 か/C#5/.5 に/A#4/.5 | ぼ/C#5/1 く/A#4/2 R1",
      "R.5 く/A#4/.5 ち/A#4/.5 び/A#4/.5 る/A#4/.5 が/C5/.5 う/A#4/1 | ご/C5/1 い/A#4/.5 て/A#4/1.5 R1",
      "R1 よ/A#4/.5 ん/C#5/.5 で/C#5/1 く/A#4/1 | れ/A#4/2 た/A4/1.5 R.5",
      "R.5 う/A#4/.5 ま/C#5/.5 れ/C#5/.5 て/C#5/.5 は/A#4/.5 じ/C#5/.5 め/A#4/.5 | て/C5/.5 つ/D#5/.5 い/C5/.5 た/C5/.5 な/C5/.5 ま/D#5/.5 え/D#5/1",
      "R8",
      "R.5 い/G#4/.5 ち/C5/.5 びょ/D#5/.5 う/C5/.5 し/C5/.5 か/A#4/.5 つ/A#4/.5 | か/A#4/1 え/A#4/.5 な/C#5/.5 い/G4/1 R1",
      "R.5 ひ/G#4/.5 と/C5/.5 つ/A#4/.5 だ/A#4/.5 け/A#4/.5 の/A#4/1 | な/G#4/.5 ま/A#4/.5 え/G#4/2 R1"]
LIDV = ["R1 ど/D#4/.5 う/C4/.5 し/C4/.5 て/C4/.5 R1 | い/C#4/.5 ま/A#3/1 R.5 め/C#4/.5 を/A#3/.5 と/A#3/.5 じ/C#4/.5 | る/C#4/.5 の/C#4/2 R1.5",
        "R1 ぼ/E4/.5 く/C#4/.5 わ/C#4/1 R1 | こ/C4/.5 こ/D#4/.5 に/D#4/1 い/D#4/.5 る/G4/.5 の/G4/.5 に/D#4/2.5 R2",
        "R1 さ/F4/.5 ん/C#4/.5 ど/C#4/.5 も/C#4/.5 R.5 い/C#4/.5 | わ/E4/.5 な/E4/.5 く/C#4/.5 て/C#4/1 R.5 い/E4/1 | い/D#4/.5 よ/C4/2 R1.5",
        "R1 は/A#3/.5 じ/C#4/.5 め/C#4/.5 の/C#4/.5 R.5 い/C#4/.5 | ち/F4/.5 ど/F4/.5 で/C#4/1 R.5 き/C#4/.5 こ/F4/.5 え/F4/.5 | た/E4/2.5 R1.5"]
D1 = ["で/F4/.5 も/D#4/1 R.5 ご/C4/.5 め/F4/.5 ん/F4/.5 ね/D#4/.5 | た/G4/.5 だ/D#4/.5 の/D#4/1 い/D#4/.5 し/G4/.5 だ/D#4/1",
      "R.5 ね/D#4/.5 が/G#4/.5 い/G#4/.5 ご/G#4/.5 と/G#4/.5 わ/D#4/1 | か/F4/.5 な/G#4/.5 え/G#4/.5 ら/G#4/.5 れ/G#4/.5 な/A#4/.5 い/F4/1",
      "R.5 そ/G#4/.5 れ/C5/.5 で/C5/.5 も/G#4/.5 き/G#4/.5 み/C5/.5 わ/C5/.5 | か/G#4/.5 お/C5/.5 を/C5/.5 あ/G#4/.5 げ/C5/.5 て/C5/1.5",
      "く/A#4/.5 ら/D5/.5 い/D5/1 よ/D5/.5 る/A#4/.5 に/A#4/1 | こ/D#5/.5 え/C#5/.5 を/A#4/1 だ/C#5/.5 し/A#4/.5 た/A#4/1",
      "R.5 い/A#4/.5 ち/C#5/.5 ば/C#5/.5 ん/C#5/.5 ち/A#4/.5 か/C#5/.5 く/A#4/.5 | で/A#4/.5 き/A#4/.5 い/C#5/.5 た/C#5/.5 の/C#5/.5 わ/A#4/1.5",
      "ぼ/D#5/1 く/A#4/.5 じゃ/A#4/1 R.5 な/C#5/1 | い/A#4/1 よ/G4/1 R2"]
C3 = ["め/D#5/1 を/A#4/.5 あ/A#4/.5 け/D#5/1 て/D#5/1 | め/D#5/1 を/A#4/.5 あ/A#4/.5 け/D#5/1 て/D#5/1",
      "ぼ/D#5/.5 く/C#5/.5 が/A#4/.5 も/A#4/.5 え/D#5/.5 て/D#5/.5 い/D#5/.5 る/C#5/.5 | う/A#4/.5 ち/C#5/1 に/C#5/1.5 R1",
      "R.5 ね/A#4/.5 が/A#4/.5 い/A#4/.5 ご/A#4/.5 と/C5/.5 わ/A#4/1 | も/C5/1 う/A#4/2 R1",
      "R1 き/A#4/.5 み/C#5/.5 の/C#5/.5 み/A#4/.5 み/C#5/.5 に/A#4/.5 | あ/A#4/2 る/A4/1.5 R.5",
      "R.5 そ/C#5/.5 ら/A#4/.5 に/A#4/.5 あ/A#4/.5 ず/C#5/.5 け/C#5/.5 な/C#5/.5 | い/C5/.5 で/C5/1 い/D#5/1 い/C5/.5 よ/C5/1",
      "そ/G#4/.5 の/C5/.5 て/C5/.5 が/G#4/.5 い/G#4/.5 ち/C5/.5 ば/C5/.5 ん/C5/.5 | あ/C#5/.5 つ/E5/1.5 い/C#5/1 R1",
      "R.5 く/G#4/.5 ら/C5/.5 い/C5/.5 ば/C5/.5 しょ/D#5/.5 に/C5/1 | い/A#4/1 た/C#5/.5 か/A#4/.5 ら/G4/1 R1",
      "R.5 ぼ/C5/.5 く/A#4/.5 が/G#4/.5 み/C5/.5 え/A#4/.5 た/G#4/1 | ん/A#4/1 だ/A#4/1 よ/A4/1.5 R.5"]
T1 = ["R.5 な/A#4/.5 ま/C#5/.5 え/C#5/.5 を/C#5/.5 く/A#4/.5 れ/C#5/.5 て/C#5/.5 | あ/C5/.5 り/D#5/1 が/C5/.5 と/C5/.5 う/C5/1.5",
      "い/C5/.5 ま/G#4/1 い/G#4/.5 ち/C5/.5 ば/C5/.5 ん/C5/1 | ひ/C5/.5 か/F5/2 る/D#5/1 R.5",
      "R.5 き/G#4/.5 み/C5/.5 が/C5/.5 め/D#5/1 を/C5/1 | あ/A#4/.5 け/D5/.5 た/D5/1 と/D5/.5 き/A#4/1 R.5",
      "ぼ/D#5/1 く/C#5/1 わ/D#5/2.25 R3.75"]
O1 = ["R.5 も/F4/.5 う/D#4/.5 い/D#4/.5 な/D#4/.5 い/D#4/.5 ぼ/F4/.5 く/D#4/.5 | の/D#4/.5 か/D#4/.5 わ/G4/.5 り/G4/.5 に/D#4/1.5 R.5",
      "R.5 し/D#4/.5 ろ/F#4/.5 い/D#4/.5 き/D#4/.5 ず/F#4/.5 が/F#4/1 | の/C#4/.5 こ/F4/.5 る/F4/.5 だ/F4/.5 ろ/F4/.5 う/D#4/1 R.5",
      "R.5 か/C#4/.5 ぜ/E4/.5 が/E4/1 そ/C#4/.5 れ/E4/.5 を/E4/.5 | ほ/C4/.5 ど/D#4/.5 く/C4/.5 ま/D#4/1 で/C4/1 R.5",
      "R.5 き/C#4/.5 み/F4/.5 わ/F4/.5 も/G#4/.5 う/F4/.5 し/D#4/.5 た/F4/.5 | を/E4/1 む/C#4/.5 か/E4/1 な/E4/1.5",
      "い/D#4/5 R3"]
for n_, ls in (("砂つぶ", A1), ("青い灯り", B1), ("サビ1", C1), ("街灯", A2), ("目が合う", B2), ("サビ2", C2), ("石の告白", D1), ("サビ3", C3), ("さよなら", T1), ("光のあと", O1)): place(n_, [L(x) for x in ls])
place("まぶた", [L(x, 12) for x in LIDV])
HV["kimi"] = [(B0["サビ2"] * 4 + 40 + t, k, N(p), d) for t, k, p, d in ((1, "な", "G#4", .5), (1.5, "が", "C5", .5), (2, "れ", "C5", 1), (3, "ぼ", "A#4", 1), (4, "し", "G#4", 2.75))]      # 君の声: 「ナガレボシ」
duet("v2", "サビ1", 8, 16, -1, most=True); duet("v2", "サビ2", 0, 10, -1, most=True); duet("v2", "サビ2", 12, 16, -1, most=True); duet("v2", "石の告白", 6, 12, -1, most=True); duet("v2", "サビ3", 0, 16, -1, most=True); duet("v2", "さよなら", 0, 8, -1, most=True)
duet("v3", "サビ3", 8, 16, 1, hi=N("G#5"), most=True); duet("v3", "さよなら", 0, 3, 1, hi=N("G#5"), most=True)

# ================= ドラム =================（(拍, 楽器, 音の名前, 強さ)。人の演奏は、ずれと強さのまま）
GMD = {k: glob.glob(f"/tmp/vp25/gmd/groove/{v}_*.mid") for k, v in {"ロック": "drummer7/session2/64", "パンク": "drummer1/session2/62", "ゴースト": "drummer5/session1/16"}.items()}
sys.path.insert(0, os.path.join(HERE, "../../../tools/composer")); DH = []; KICKS = {}
VEL = dict(kick=(48, 0.66), snare=(16, 0.86), hihat=(18, 0.8), tom=(28, 0.75), crash=(30, 0.7), ride=(24, 0.7))      # 人の演奏の強さ（0〜127）→ 作曲ソフトの強さ（100＝ふつう）。いちばん強い打でも 130 をこえないように（こえると、強弱がつぶれて、音も割れる）
def gmd(name, src, bar, n, vel=1.0, only=None, skip=(), swap=None, cym=1.0):
    """人の演奏 name の bar 小節めから n 小節を、src 小節へ置く。swap: シンバルの取りかえ（ライド → クラッシュなど）"""
    from gmd_to_parts import read, KIT
    lo, hi = bar * 4 - 0.06, (bar + n) * 4 - 0.06
    for pos, note, v in read(GMD[name][0]):
        if not lo <= pos < hi: continue
        k = KIT[note]; inst, nm_ = k if isinstance(k, tuple) else ("hihat", "x*" if k == "hho" else "x") if k.startswith("hh") else ("snare", "x") if k == "snare_x" else (k, "x")
        if inst == "crash" and nm_ in ("D2", "F2"): inst = "ride"
        if swap and nm_ in swap: inst, nm_ = swap[nm_]
        if (only and inst not in only) or inst in skip: continue
        p = VEL[inst][0] + v * VEL[inst][1]; p = min(42, p) if k == "hhp" else p
        DH.append((max(0.0, pos - bar * 4) + src * 4, inst, nm_, p * vel * (cym if inst in ("crash", "ride") else 1)))
def dcutb(a, z, insts=None):
    """拍 a〜z の打を消す"""
    DH[:] = [h for h in DH if not (a - 0.05 <= h[0] < z - 0.05 and (insts is None or h[1] in insts))]
def hit(t, inst, v, nm_="x"): DH.append((t, inst, nm_, v))
def grid(b, inst, pat, nm_="x", X=122, x=92, o=52, late=0.0):
    """16マスの型を、小さなゆれをつけて置く"""
    r = random.Random(f"{b}{inst}{pat}")
    for i, c in enumerate(pat):
        if c in "Xxo": DH.append((b * 4 + i * 0.25 + (r.uniform(-0.008, 0.01) if i else 0) + late, inst, nm_, {"X": X, "x": x, "o": o}[c] + r.uniform(-5, 5)))
b = B0["くらやみ"]                                                                     # 入り方: 遠い心臓の音 → フロアから高い方へ、かけ上がる
hit(b * 4 + 8, "kick", 62); hit(b * 4 + 10, "kick", 58); hit(b * 4 + 12, "kick", 70); hit(b * 4 + 13, "kick", 66)
for i, (nm_, v) in enumerate((("D3", 70), ("D3", 64), ("D3", 80), ("F3", 84), ("F3", 88), ("A3", 96), ("A3", 100), ("C4", 112))): hit(b * 4 + 14 + i * 0.25, "tom", v, nm_)
hit(b * 4 + 15, "kick", 92); hit(b * 4 + 15.5, "snare", 104); hit(b * 4 + 15.75, "snare", 122)
gmd("ロック", B0["点火"], 24, 8); hit(B0["点火"] * 4, "crash", 118, "C2"); hit(B0["点火"] * 4, "kick", 120)
gmd("ロック", B0["砂つぶ"], 0, 16, 0.88); dcutb((B0["砂つぶ"] + 7) * 4 + 3, (B0["砂つぶ"] + 8) * 4)
b = B0["青い灯り"]; gmd("パンク", b, 8, 8, 0.92)
for i in range(4, 8): grid(b + i, "hihat", "x.o.x.o.x.o.x.o.", X=84, x=70, o=46)
dcutb((b + 7) * 4, (b + 8) * 4); grid(b + 7, "kick", "x.x.x.x.x.x.x..."); grid(b + 7, "snare", "x.x.x.x.xxxxX...", X=126, x=100); grid(b + 7, "tom", "x.x.x.x.x.x.x...", "D3", x=104)      # 8分のユニゾン → 1拍の間 → サビの「穴」
def chorus_top(b_, vel=1.0): dcutb(b_ * 4, b_ * 4 + 0.9); hit(b_ * 4, "kick", 124 * vel); hit(b_ * 4, "crash", 124 * vel, "C2"); hit(b_ * 4, "snare", 112 * vel)      # サビの頭の「穴」: 一打だけ
b = B0["サビ1"]; gmd("ロック", b, 16, 8); gmd("ロック", b + 8, 32, 8); chorus_top(b); hit((b + 8) * 4, "crash", 112, "C2"); dcutb((b + 15) * 4, (b + 16) * 4); grid(b + 15, "kick", "x.x...x.x......."); grid(b + 15, "snare", "....X..o....X.xX"); grid(b + 15, "tom", "........xx......", "A3")
b = B0["間奏"]; gmd("ゴースト", b, 4, 4, 1.0); hit(b * 4, "crash", 116, "G2")
b = B0["街灯"]; gmd("ゴースト", b, 12, 8, 0.86); dcutb((b + 7) * 4 + 2, (b + 8) * 4); grid(b + 7, "hihat", "........O.......", X=84); hit((b + 7) * 4 + 3.5, "tom", 84, "D3")
b = B0["目が合う"]; gmd("パンク", b, 16, 4, 0.9); gmd("ロック", b + 4, 8, 4, 1.0)
dcutb((b + 7) * 4, (b + 8) * 4); grid(b + 7, "kick", "x..x..x.x.x....."); grid(b + 7, "snare", "....x...x.xX...."); grid(b + 7, "hihat", "O...O...O.O.....", X=96)      # 「目が合うんだ」のあと、1拍ぜんぶ止まる
b = B0["サビ2"]; gmd("ロック", b, 32, 8); gmd("ロック", b + 8, 16, 2); gmd("ロック", b + 12, 20, 4); chorus_top(b); hit((b + 8) * 4, "crash", 110, "C2")
hit((b + 10) * 4, "crash", 88, "D2"); hit((b + 10) * 4, "kick", 90); grid(b + 11, "tom", "............x.xx", "D3", x=88); grid(b + 11, "snare", "..............xX", x=96)      # 「ナガレボシ」: 打楽器は消える
hit((b + 12) * 4, "crash", 120, "G2"); hit((b + 12) * 4, "kick", 118)
b = B0["ソロ"]; gmd("ロック", b, 40, 6); gmd("ロック", b + 6, 22, 2); hit(b * 4, "crash", 122, "C2"); hit((b + 4) * 4, "crash", 116, "C2"); dcutb((b + 7) * 4, (b + 8) * 4); grid(b + 7, "kick", "x.x.x.x.x.x.x..."); grid(b + 7, "snare", "x.x.x.x.x.xxX...", X=126, x=104); grid(b + 7, "tom", "x.x.x.x.x.x.x...", "D3", x=108); hit((b + 7) * 4 + 3, "crash", 120, "C2")      # 最後の一打で、まぶたが閉じる
b = B0["石の告白"]                                                                     # 行進: スネアのロールが、だんだん近づく
MAR = ["x..xx.x.x..xx.xx", "x..xx.x.x.xxx.x.", "x..xx.x.x..xx.xx", "x..xx.x.xxxxx.xx"]
for i in range(12):
    g = 0.42 + 0.052 * i
    if i < 10: grid(b + i, "snare", MAR[i % 4], X=118 * g + 12, x=100 * g, o=60 * g)
    grid(b + i, "kick", "x.......x......." if i < 6 else "x...x...x...x..." if i < 10 else "x.x.x.x.x.......", x=62 + 5.2 * i)
    if i >= 4: grid(b + i, "tom", "x.......x......." if i < 8 else "x...x...x...x..." if i < 10 else "x.x.x.x.x.......", "D3", x=58 + 5 * i)
    if i >= 6 and i < 10: grid(b + i, "hihat", "x...x...x...x...", x=50 + 4 * i)
grid(b + 10, "snare", "X.x.X.x.X.x.XxXx", X=120, x=96); dcutb((b + 11) * 4, (b + 12) * 4); grid(b + 11, "snare", "X.XxX.XXX.......", X=126, x=104); grid(b + 11, "kick", "x.x.x.x.x......."); grid(b + 11, "tom", "x.x.x.x.x.......", "D3", x=112); hit((b + 11) * 4 + 2, "crash", 108, "G2")      # 「よ」のあと、2拍の間
CR = {"D2": ("crash", "G2"), "F2": ("crash", "C2")}
b = B0["サビ3"]; gmd("ロック", b, 16, 7, 1.04, swap=CR, cym=0.8); gmd("ロック", b + 7, 23, 1, 1.0); gmd("ロック", b + 8, 32, 8, 1.04, swap=CR, cym=0.8); chorus_top(b, 1.02); hit((b + 8) * 4, "crash", 122, "C2"); hit(b * 4, "crash", 116, "G2")
b = B0["さよなら"]; gmd("ロック", b, 40, 6, 1.04); hit(b * 4, "crash", 124, "C2"); hit((b + 3) * 4, "crash", 126, "C2"); hit((b + 3) * 4 + 0.5, "crash", 118, "B2")
dcutb((b + 6) * 4, (b + 8) * 4); grid(b + 6, "kick", "x...x...x.x.x.x."); grid(b + 6, "snare", "X...X...x.x.xxXX", X=126, x=108); grid(b + 6, "tom", "x...x...x.x.....", "D3", x=112); hit((b + 6) * 4, "crash", 122, "G2"); hit((b + 6) * 4 + 1, "crash", 118, "C2")
hit((b + 7) * 4, "kick", 127); hit((b + 7) * 4, "snare", 124); hit((b + 7) * 4, "crash", 127, "C2")      # ここで、全員が切れる
for t, inst, nm_, v in DH:
    if inst == "kick" and v > 52: KICKS.setdefault(int((t + 0.1) // 4), set()).add(min(15, max(0, int(round((t % 4 if t % 4 < 3.95 else 0) * 4)))))
DVOL = dict(naked=dict(kick=(0.2, 0), snare=(0.15, 0), hihat=(0.1, 0), tom=(0.15, 0), crash=(0.12, 0), ride=(0.12, 0)), warm=dict(kick=(0.135, -13), snare=(0.12, -5), hihat=(0.1, 17), tom=(0.12, -8), crash=(0.13, 16), ride=(0.1, 17)))[os.environ.get("KIT", "warm")]
def drum_parts(insts=None):
    out = []; end = P.total * 4
    for inst in ("kick", "snare", "hihat", "tom", "crash", "ride"):
        hs = sorted((max(0.0, t), n_, v) for t, i, n_, v in DH if i == inst); mg = []
        for h in hs:
            if mg and h[0] - mg[-1][0] < 0.03: mg[-1] = max(mg[-1], h, key=lambda e: e[2]) if h[2] > mg[-1][2] else mg[-1]; continue
            mg.append(h)
        toks = []; t = 0.0
        for i, (a, n_, v) in enumerate(mg):
            while a - t > 1e-4: g = min(16.0, a - t); toks.append(f"R:{g:.4f}"); t += g
            z = mg[i + 1][0] if i + 1 < len(mg) else end; d = max(0.02, min(z - a, 8.0)); m_ = "*" if n_.endswith("*") else ""; toks.append(f"{n_.rstrip('*')}:{d:.4f}{m_}%{int(max(12, min(132, v)))}"); t = a + d
        while end - t > 1e-4: g = min(16.0, end - t); toks.append(f"R:{g:.4f}"); t += g
        vol, gd = DVOL[inst]; q = dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハイハット", "tom": "タム", "crash": "クラッシュ", "ride": "ライド"}[inst], instrument="crash" if inst == "ride" else inst, volume=vol, pan=0, humanTiming=0, notes=" ".join(toks))
        if gd: q["gainDb"] = gd
        if mg: out.append(q)
    return out
K.drum_parts = drum_parts
_mp = K.make_parts
def make_parts(*a, **k):
    """ベースは、アンプを通さない指弾きの録音（今日の新しい音と同じ jpop）。輪郭が聞こえるように、まん中を少しだけ残す"""
    ps = _mp(*a, **k)
    for p in ps:
        if p["instrument"] == "bass": p.update(amp="direct", fx=[{"type": "filter", "kind": "highpass", "freq": 36, "q": 0.7}, {"type": "eq", "low": -2, "mid": -4, "midHz": 300, "high": 0}, {"type": "eq", "low": 0, "mid": 1.5, "midHz": 1000, "high": 0}])
    return ps
K.make_parts = make_parts

# ================= ベース =================（指弾き。バスドラと同じ所で弾く。落ちる線がいつも聞こえるように、小節の頭か、その8分前に、その和音のいちばん下の音）
def lock(b, v=92, long_=False, lo=28, more=(), last="a"):
    """その小節のバスドラの形に、ベースを合わせる。次の小節の頭にバスドラがなく、この小節の終わりにあるときは、次の音を8分早く弾く（食い）"""
    ks = {c - c % 2 for c in KICKS.get(b, set())} | set(more); prevN = b > 0 and lock.ant.get(b - 1); cs = set(ks) | (set() if prevN else {0}); nk = KICKS.get(b + 1, set()); ant = 14 in cs and not ({0, 1} & nk) and b + 1 < P.total; lock.ant[b] = ant
    if prevN: cs.discard(0)
    cs = sorted(c for c in cs if c < 16); pat = ["."] * 16
    for i, c in enumerate(cs):
        z = cs[i + 1] if i + 1 < len(cs) else 16
        ch = "N" if (c == 14 and ant) else "R" if c == 0 else last if (c == 14 and i) else "r"
        pat[c] = ch
        for j in range(c + 1, z if (long_ or z - c <= 4) else min(z, c + 4)): pat[j] = "-"
    if prevN:                                                                          # 前の小節から食ってきた音を、次の打まで鳴らす
        z = cs[0] if cs else 16; e = ROLES["bass"][-1]; ROLES["bass"][-1] = (e[0], round((b * 4 + z * 0.25 - 0.04) - e[0], 4), e[2], e[3], e[4])
    if any(c not in ".-" for c in pat): bs(b, "".join(pat), v, lo)
lock.ant = {}
def line(b, s, v=94):
    """書いた線（音/拍 …）"""
    t = b * 4.0
    for w in s.replace("|", " ").split():
        if w[0] == "R": t += float(w[1:]); continue
        n_, d = w.split("/"); d = float(d); p = N(n_); ev("bass", t, d - (0.04 if d < 2 else 0.02), p, v + (8 if abs(t % 2) < 1e-6 else 0) + jit(t, p, 3), ">" if d >= 2.5 else ""); t += d
for i in range(8): lock(B0["点火"] + i, 98, more=(8,) if i % 2 == 0 else (4, 12))
for i in range(16):
    b = B0["砂つぶ"] + i
    if i == 15: line(b, "D#2/1.5 D#2/.5 A#1/.5 D#2/.5 F2/.5 G2/.5", 90)
    elif i == 7: line(b, "D#2/2 D#2/.5 C#2/.5 A#1/.5 G1/.5", 88)
    else: lock(b, 84 + (4 if i >= 8 else 0), long_=i < 8)
EIGHT = ["R-r-r-r-R-r-r-a-", "R-r-8-r-R-r-5-a-", "R-r-r-8-R-r-r-a-", "R-r-8-r-r-8-R-a-"]
for i in range(7): bs(B0["青い灯り"] + i, EIGHT[i % 4] if i >= 4 else "R---r-r-R---r-a-", 88 + i * 2)
line(B0["青い灯り"] + 7, "D#2/.5 D#2/.5 D#2/.5 D#2/.5 D#2/.5 D#2/.5 D#2/.5 R.5", 104)
def chorus_bass(b0, lv=0, tag=False):
    """サビ: 8分で走る。前半は和音と一緒に半音ずつ下り（ド♯ ド シ ラ♯ ｜ ソ♯ ソ ファ♯ ファ）、9〜11小節めで1段ずつ上る"""
    for i in range(8): bs(b0 + i, (["R-----r-R-r-8-a-"] + EIGHT[1:] + EIGHT)[i], 100 + lv)
    line(b0 + 8, "A#1/.5 A#1/.5 F2/.5 A#1/.5 A#1/.5 C#2/.5 F2/.5 B1/.5", 98 + lv); line(b0 + 9, "C2/.5 C2/.5 G2/.5 C2/.5 C2/.5 D#2/.5 G2/.5 C2/.5", 98 + lv)
    line(b0 + 10, "C#2/.5 C#2/.5 G#2/.5 C#2/.5 C#2/.5 F2/.5 G#2/.5 C#3/.5", 100 + lv); line(b0 + 11, "C#2/1 C#2/.5 G#1/.5 A#1/.5 C#2/.5 E2/.5 D2/.5", 98 + lv)
    line(b0 + 12, "D#2/.5 D#2/.5 G#2/.5 D#2/.5 D#2/.5 C2/.5 D#2/.5 G#2/.5", 98 + lv); line(b0 + 13, "D#2/.5 D#2/.5 A#1/.5 D#2/.5 D#2/.5 G2/.5 F2/.5 G2/.5", 98 + lv)
chorus_bass(B0["サビ1"]); line(B0["サビ1"] + 14, "G#1/.5 G#1/.5 D#2/.5 G#2/.5 G#2/.5 D#2/.5 C2/.5 A#1/.5"); line(B0["サビ1"] + 15, "G#1/1 G#1/.5 G#1/.5 D#2/.5 F2/.5 G2/1")
for i in range(4): lock(B0["間奏"] + i, 98, more=(8,))
for i in range(8):                                                                     # 街灯: 落ちる速さが倍。半小節ごとに、1段下りる
    b = B0["街灯"] + i; bs(b, ("R---r-a-R---r-a-", "R-r-..R-R---r-r-", "R---r-a-R-r---a-", "R-r---a-R---....")[i % 4] if i != 7 else "R-r---a-R-......", 88)
for i in range(7): bs(B0["目が合う"] + i, "R---r-r-R---r-a-" if i < 4 else EIGHT[i % 4], 90 + i * 2)
line(B0["目が合う"] + 7, "D#2/.75 D#2/.75 D#2/.5 D#2/.5 D#2/.5 R1", 106)
chorus_bass(B0["サビ2"]); cut("bass", B0["サビ2"] + 10, B0["サビ2"] + 12); line(B0["サビ2"] + 10, "C#2/3.9", 84); line(B0["サビ2"] + 11, "C#2/2.5 R.5 C#2/.5 D2/.5", 84); line(B0["サビ2"] + 14, "G#1/.5 G#1/.5 D#2/.5 G#2/.5 G#2/.5 F2/.5 D#2/.5 C2/.5"); line(B0["サビ2"] + 15, "G#1/.5 G#1/.5 C2/.5 D#2/.5 G#2/.5 F2/.5 D#2/.5 D2/.5")
for i in range(7): bs(B0["ソロ"] + i, EIGHT[(i + 1) % 4], 104)
line(B0["ソロ"] + 7, "F2/.5 F2/.5 F2/.5 F2/.5 F2/.5 F2/.5 F2/.5 R.5", 110)
for i in (0, 4, 8): line(B0["まぶた"] + i, "G#1/15.5" if i < 8 else "G#1/14", 66)      # まぶたの裏: ベースは動かない
b = B0["石の告白"]                                                                     # 1段ずつ、上っていく
for i, s in enumerate(("F1/3 F1/.5 F#1/.5", "G1/3 G1/.5 G1/.5", "G#1/2 G#1/1 G#1/.5 A1/.5", "A#1/2 A#1/1 A#1/.5 B1/.5", "C2/1 C2/1 C2/1 C2/1", "C#2/1 C#2/1 C#2/1 C#2/1", "D2/1 D2/1 D2/1 D2/.5 D2/.5", "D#2/1 D#2/1 D#2/1 D#2/.5 D#2/.5", "D#2/.5 " * 8, "D#2/.5 " * 8, "D#2/.5 " * 8, "D#2/.5 D#2/.5 D#2/.5 D#2/.5 D#2/.5 R1.5")): line(b + i, s, 72 + 3 * i)
chorus_bass(B0["サビ3"], 4); line(B0["サビ3"] + 14, "F2/.5 F2/.5 C2/.5 F2/.5 F2/.5 D#2/.5 C2/.5 G1/.5", 102); line(B0["サビ3"] + 15, "F#1/.5 F#1/.5 C#2/.5 F#2/.5 F1/.5 F1/.5 C2/.5 A1/.5", 104)
b = B0["さよなら"]
for i, s in enumerate(("A#1/.5 A#1/.5 F2/.5 A#2/.5 A#1/.5 C#2/.5 F2/.5 B1/.5", "C2/.5 C2/.5 G2/.5 C3/.5 C2/.5 D#2/.5 G2/.5 C2/.5", "C#2/.5 C#2/.5 G#2/.5 C#3/.5 C#2/.5 F2/.5 G#2/.5 C2/.5", "C#2/.5 C#2/.5 G#2/.5 C#3/.5 C3/.5 G#2/.5 F2/.5 C#2/.5", "D#2/.5 D#2/.5 G#2/.5 D#2/.5 C2/.5 D#2/.5 G#2/.5 D#2/.5", "D2/.5 D2/.5 F2/.5 A#2/.5 D2/.5 F2/.5 A#1/.5 D2/.5", "D#2/1 D#2/1 D#2/.5 D#2/.5 D#2/.5 D#2/.5", "D#2/.25 R3.75")): line(b + i, s, 104)
b = B0["光のあと"]
for i, n_ in enumerate(("G#1", "G1", "F#1", "F1", "E1", "D#1", "C#2", "C#2")): ev("bass", (b + i) * 4, 3.9, N(n_), 58 + (4 if i % 2 == 0 else 0), ">")
ev("bass", (b + 8) * 4, 7.5, N("G#1"), 60, ">")

# ================= 空と、またたき =================
SPEC["bass"] = ["指弾きのベース", None, "bass", 0.3, 0, [{"type": "filter", "kind": "highpass", "freq": 36, "q": 0.7}], "", (0.0,)]
SPEC["organ"] = ["夜の空（広がるパッド）", "kfbShimmerPad", "pad", 0.05, 0, [{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.5}, {"type": "plate", "mix": 0.35, "size": 3.4, "tone": -0.2, "predelay": 20, "lowcut": 300}], "sky-pad", (-0.6, 0.6, -0.2, 0.2)]
SPEC["hazy"] = ["またたき（小さなベル）", "kfbDxCrystal", "lead", 0.09, 0, [{"type": "filter", "kind": "highpass", "freq": 400, "q": 0.6}, {"type": "plate", "mix": 0.4, "size": 3.6, "tone": 0.0, "predelay": 20, "lowcut": 400}], "crystal-keys", (-0.7, 0.7, -0.35, 0.35, 0.0)]
SPEC["glint"] = [f"本当の1秒", "kfbDxCrystal", "lead", 0.12, 0, [{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "plate", "mix": 0.3, "size": 3.6, "tone": 0.05, "predelay": 10, "lowcut": 400}], "glint-keys", tuple(round(-0.9 + 1.8 * i / 7, 2) for i in range(8))]
def sky(b, v=52, n=3, lo=56, hi=75, L_=4.0): pad(b, v, L_, n=n, lo=lo, hi=hi, role="organ", mk="auto")
for i in range(8, 16): sky(B0["砂つぶ"] + i, 40)
for n_, v in (("青い灯り", 46), ("サビ1", 54), ("目が合う", 48), ("サビ2", 56), ("ソロ", 56), ("まぶた", 58), ("石の告白", 52), ("サビ3", 62), ("さよなら", 64)):
    for i in range(LEN[n_] - (1 if n_ == "さよなら" else 0)): sky(B0[n_] + i, v)
for i in range(10): sky(B0["光のあと"] + i, 40, 2, 56, 70)
STAR = [N("D#6"), N("A#5"), N("G#5")]
def twinkle(t, n, v=70, up=12):
    for j in range(n): ev("hazy", t + 0.25 * j, 1.5, STAR[j % 3] + (up if j < 3 else 0), v - 8 * j, ">")
for n_, i, n in (("くらやみ", 0, 1), ("砂つぶ", 1, 2), ("砂つぶ", 7, 3), ("砂つぶ", 11, 2), ("青い灯り", 1, 1), ("サビ1", 3, 3), ("サビ1", 15, 3), ("街灯", 3, 2), ("目が合う", 3, 1), ("サビ2", 3, 3), ("サビ2", 10, 2), ("サビ2", 15, 3), ("まぶた", 2, 1), ("まぶた", 6, 2), ("まぶた", 11, 1), ("サビ3", 3, 3), ("サビ3", 15, 3), ("光のあと", 1, 2), ("光のあと", 5, 1), ("光のあと", 8, 3)): twinkle((B0[n_] + i) * 4 + 2.5, n, 58 if n_ in ("まぶた", "光のあと", "砂つぶ", "くらやみ") else 72)
# 本当の1秒: 前奏の8小節（星の3つの音 ＋ 落ちるベース）を、ちょうど1秒に。1つ目の「星」から、ベースの音は 1オクターブずつ高くして、流れ星の尾のように下りていく
SEC = BPM / 60; t0 = B0["一秒"] * 4 + 1.0; DOWN = ["G#6", "G6", "F#6", "F6", "E6", "D#6", "C#6", "A#5"]
for i in range(8):
    for j, p in enumerate((N("D#7") - 0, N("A#6"), N(DOWN[i]))): ev("glint", t0 + SEC * (i * 3 + j) / 24, 0.9 + 0.12 * i, p, 100 - i * 4 - j * 6, ">")
K.MONO.discard("glint")

# ================= ギター（別の JSON に書き出して、ステムとして足す） =================
def guitars(path):
    """左・右・リードのギターと、星のアルペジオ・アコギ。1弦ごとに1パート（弦ごとに鳴りつづける）"""
    import gtr2_lib as G2
    tot = P.total + 1; TN = lambda s: N(s)
    class S: bpm = BPM; nb = tot; bar_beat = staticmethod(lambda b_: b_ * 4.0)
    class T:
        def __init__(self, role, stem, inst, pan, **k): self.role, self.stem, self.inst, self.pan, self.k, self.ev, self.vel = role, stem, inst, pan, k, [], {}
    allp = []; rng = random.Random(1546)
    def tr(n, name, stem, inst, pan, **k): ts = [T(f"{name}{i + 1}", stem, inst, pan, **k) for i in range(n)]; allp.extend(ts); return ts
    G = dict(powerChord=False, release=0.5, chorus=0, humanPitch=0, noScoop=True, double=False); pl = lambda mix, size=2.4, pre=14: {"type": "plate", "mix": mix, "size": size, "tone": -0.1, "predelay": pre, "lowcut": 300}
    CL = dict(G, amp="crystal", sustain=1.6, fx=[{"type": "filter", "kind": "highpass", "freq": 130, "q": 0.6}, {"type": "eq", "low": 0, "mid": -1.5, "midHz": 400, "high": 0}, pl(0.2, 2.8)])
    AMP = json.loads(os.environ.get("AMP", '{"amp":"namJVM2","ampDrive":0.5,"ampCabIr":"dd-v30-2x12-mix-balanced"}')); AR = dict(AMP, ampCabIr="jd-greenback-4x12-02") if "ampCabIr" in AMP else AMP
    CR_ = dict(G, sustain=1.7, fx=[{"type": "eq", "low": -4, "mid": -1.5, "midHz": 350, "high": 0}])
    # ---- 星のアルペジオ（クリーン。2回弾いて左右へ）: レ♯・ラ♯・ソ♯ を 3・3・2 でくり返す ----
    ST = [tr(4, f"星のアルペジオ（{'左' if k == 0 else '右'}）", "star", "guitar", (-0.55, 0.55)[k], volume=0.12, **CL) for k in (0, 1)]
    TW = {"C7/E": {"D#5": "E5", "G#4": "G4"}, "F7": {"G#4": "A4"}, "F7sus4": {"G#4": "G#4"}, "A#7/D": {"D#5": "D5"}, "Cm7": {"G#4": "G4"}, "C7": {"D#5": "E5"}, "D#7": {"G#4": "G4"}, "D#m7": {"G#4": "F#4"}}
    ORD = (("D#5", 0), ("A#4", 1), ("G#4", 2))
    def star(b, takes=(0, 1), v=84, pat="01201201", ring=1.6, tw=None, up=0):
        """1小節（8分8つ）。pat: 0 レ♯・1 ラ♯・2 ソ♯・- 休み。tw: (何番め, 音) だけ、別の音に（またたき）"""
        for k in takes:
            for i, c in enumerate(pat):
                if c == "-": continue
                n0, s = ORD[int(c)]; ch = CNH[2 * b + (i >= 4)]; n_ = TW.get(ch, {}).get(n0, n0)
                if tw and i == tw[0]: n_, s = tw[1], 3
                t = b * 4 + i * 0.5 + (0.012 if k else 0) + rng.uniform(-0.01, 0.012) * (i > 0); ST[k][s].ev.append((t, ring, TN(n_) + up, v + (12 if i in (0, 3, 6) else -4) + rng.randint(-4, 4), ""))
    for i in range(4): star(B0["くらやみ"] + i, (0,) if i < 2 else (0, 1), 78 + 4 * i, tw=(7, "C5") if i == 3 else None, ring=2.4)
    for i in range(8): star(B0["点火"] + i, v=88)
    P1 = ["01201201", "01201212", "01201201", "012-1201"]
    for i in range(16): star(B0["砂つぶ"] + i, (0,), 74 + (4 if i >= 8 else 0), P1[i % 4], tw=(7, "C5") if i % 8 == 7 else (6, "F5") if i % 8 == 3 else None)
    for i in range(16):
        if i not in (0, 15): star(B0["サビ1"] + i, v=80, pat="0-20-20-" if i < 8 else "01201201")
    for i in range(4): star(B0["間奏"] + i, v=88)
    for i in range(8): star(B0["街灯"] + i, (1,), 74, ("0-120-12", "01-201-2", "0-120-12", "012-0---")[i % 4])
    for i in range(16):
        if i in (10, 11): star(B0["サビ2"] + i, v=82, ring=2.6)
        elif i not in (0, 15): star(B0["サビ2"] + i, v=80, pat="01201201" if i < 8 else "0-20-20-")
    for i in range(16):
        if i != 15: star(B0["サビ3"] + i, v=86)
    for i in range(6): star(B0["さよなら"] + i, v=88)
    for i in range(8): star(B0["光のあと"] + i, (0, 1) if i % 2 == 0 else (0,), 70 - i, "01201201" if i < 6 else "012-01--" if i == 6 else "0-1---2-", ring=2.6)
    b = B0["光のあと"] + 8
    for j, (n_, t) in enumerate((("G#4", 0), ("A#4", 0.5), ("D#5", 1.0))): ST[0][j].ev.append((b * 4 + t, 7.0 - t, TN(n_), 70, ">"))
    ST[1][3].ev.append((b * 4 + 3, 4.6, TN("D#4"), 72, ">"))                          # 最後は、はじめと同じ1つの音だけが残る
    # ---- 左右のギター ----
    GL = tr(6, "左のギター", "gtrL", "distGuitar", -0.92, volume=0.17, **{**CR_, **AMP}); GR = tr(6, "右のギター", "gtrR", "distGuitar", 0.92, volume=0.17, **{**CR_, **AR}); SL, SR = G2.Strummer(GL, S, 5101), G2.Strummer(GR, S, 5102); SL.gap = SR.gap = 0.02
    AG = tr(6, "アコギ", "aco", "guitar", 0.3, volume=0.12, amp="crystal", bright=-0.35, sustain=1.4, **{**{k: v for k, v in G.items()}, "fx": [{"type": "filter", "kind": "highpass", "freq": 110, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 8500, "q": 0.5}, pl(0.12, 2.0)]}); SA = G2.Strummer(AG, S, 5103); SA.gap = 0.01
    DR_ = {"G#add9": ("G#2", "D#3", "G#3"), "G#": ("G#2", "D#3", "G#3"), "D#/G": ("G2", "D#3"), "F#69": ("F#2", "C#3", "F#3"), "C#add9/F": ("F2", "C#3", "G#3"), "C#m6/E": ("E2", "C#3", "G#3"), "C#m6": ("C#3", "G#3"), "G#/D#": ("D#3", "G#3"), "C#maj7": ("C#3", "G#3"), "C#add9": ("C#3", "G#3"), "D#7sus4": ("D#3", "G#3"),
           "D#7": ("D#3", "G3"), "G#/C": ("C3", "G#3"), "Bmaj7": ("B2", "F#3"), "A#m7": ("A#2", "F3"), "Cm7": ("C3", "G3"), "Fm7": ("F2", "C3", "G#3"), "D#m7": ("D#3", "F#3"), "F7sus4": ("F2", "C3"), "F7": ("F2", "C3", "A3"), "C7/E": ("E2", "C3"), "A#7/D": ("D3", "F3")}
    def drone(c):
        """落ちていく低い音 ＋ 鳴りっぱなしの ラ♯・レ♯（動かない星）"""
        lo = [TN(x) for x in DR_[c]]; top = [TN("A#3"), TN("D#4")]
        if c in ("F7",): top = [TN("D#4")]
        if c == "C7/E": top = [TN("A#3"), TN("E4")]
        if c == "A#7/D": top = [TN("A#3"), TN("D4")]
        ns = sorted(set(lo + top)); n = len(ns); return list(zip([0, 2, 3, 4, 5][-n:] if n < 5 else [0, 2, 3, 4, 5], ns))
    simp = lambda c: c.split("/")[0].replace("69", "6").replace("7sus4", "sus4").replace("add9", "").replace("maj7", "maj7"); tri = {"p": None}
    def triR(c): tri["p"] = G2.triad(simp(c), tri["p"], top_lo=61, top_hi=70); return tri["p"]
    def both(b, pl_, pr, f=8, fl="down"):
        c1, c2 = CNH[2 * b], CNH[2 * b + 1]; k = dict(shape2=None if c1 == c2 else drone(c2)); SL.bar(b, pl_, drone(c1), feel=fl, **k); a_ = triR(c1); SR.bar(b, pr, a_, None if c1 == c2 else triR(c2), feel=f)
    PLd = ["D-d-d-D-d-d-D-d-", "D-d-D-d-d-D-d-d-", "D-d-d-D-d-d-D-d-", "D-d-D-d-D-d-D-D-"]; PRu = ["D---D-U---U-D-u-", "D---D-U-d-U-D-U-", "D-u-D-U---U-D-u-", "D---D-U-D-U-D-U-"]
    for i in range(8): both(B0["点火"] + i, PLd[i % 4], PRu[i % 4])
    for i in range(8, 16): SR.bar(B0["砂つぶ"] + i, ("D-----u---u-----", "D-----u-d-u-----")[i % 2] if i < 15 else "D-------D---D-U-", triR(CNH[2 * (B0["砂つぶ"] + i)]))
    SR.end(B0["砂つぶ"] + 16); SR.last = None
    b = B0["青い灯り"]
    for i in range(7): both(b + i, "D-------d---d---" if i < 4 else PLd[i % 4], "----D-------D---" if i < 2 else "D---D-u---u-D---" if i < 4 else PRu[i % 4])
    both(b + 7, "D-D-D-D-D-D-D-..", "D-D-D-D-D-D-D-..", "down")
    HOLE = "D---....D-d-D-d-"
    def chorus_g(b0, n, full=False):
        for i in range(n):
            if i == 0: both(b0, "D-----..D-d-D-d-", "D-----..D-u-D-U-")      # 頭の「穴」: 一打のあと、歌が入る
            else: both(b0 + i, PLd[(i + (2 if full else 0)) % 4], PRu[(i + 1) % 4] if not full else ("D-u-D-U-d-U-D-U-", "D-U-D-u-D-U-D-U-")[i % 2])
    chorus_g(B0["サビ1"], 16)
    for i in range(4): both(B0["間奏"] + i, PLd[(i + 1) % 4], PRu[(i + 2) % 4])
    SL.end(B0["街灯"]); SR.end(B0["街灯"]); SL.last = SR.last = None
    for i in range(4, 8): SL.bar(B0["街灯"] + i, "D-------D-------" if i < 7 else "D-------D---....", drone(CNH[2 * (B0["街灯"] + i)]), drone(CNH[2 * (B0["街灯"] + i) + 1]), feel="down")
    b = B0["目が合う"]
    for i in range(7): both(b + i, "D---d---d---d---" if i < 4 else PLd[i % 4], "D-------D---d-u-" if i < 4 else PRu[i % 4])
    both(b + 7, "D-----D---D-D-..", "D-----D---D-D-..", "down")
    chorus_g(B0["サビ2"], 10); b = B0["サビ2"]; both(b + 10, "D---------------", "D---------------"); SL.end(b + 12); SR.end(b + 12); SL.last = SR.last = None
    for i in range(12, 16): both(b + i, PLd[i % 4], PRu[i % 4])
    for i in range(7): both(B0["ソロ"] + i, "D-d-D-d-D-d-D-d-" if i % 2 == 0 else PLd[1], ("D-u-D-U-d-U-D-U-", "D-U-D-u-D-U-D-U-")[i % 2])
    both(B0["ソロ"] + 7, "D-D-D-D-D-D-D...", "D-D-D-D-D-D-D...", "down"); SL.end(B0["まぶた"]); SR.end(B0["まぶた"]); SL.last = SR.last = None
    b = B0["石の告白"]
    for i in range(6, 12): both(b + i, "D-------d-------" if i < 8 else "D-d-d-d-D-d-d-d-" if i < 11 else "D-D-D-D-D-......", "D-------d-------" if i < 8 else "D-d-d-d-D-d-d-d-" if i < 11 else "D-D-D-D-D-......", "down")
    SL.end(b + 12); SR.end(b + 12); SL.last = SR.last = None
    chorus_g(B0["サビ3"], 16, True); b = B0["さよなら"]
    for i in range(6): both(b + i, "D-d-D-d-D-d-D-d-", ("D-U-D-u-D-U-D-U-", "D-u-D-U-d-U-D-U-")[i % 2])
    both(b + 6, "D---D---D-D-D-D-", "D---D---D-D-D-D-", "down"); both(b + 7, "D...............", "D...............", "down"); SL.end(b + 8); SR.end(b + 8)
    # ---- アコギ: サビの下で、細かくかき鳴らす。告白は、ひとりで始める ----
    AP = ["D---D-uu--u-D-uu", "D---D-u-d-uuD-u-", "D-u-D-uu--u-D-uu", "D---D-uud-u-D-uu"]; os_ = lambda c: G2.open_shape(simp(c)); f16 = lambda s: "".join(("d" if i % 2 == 0 else "u") if c in "du" and False else c for i, c in enumerate(s))
    def aco(b, pat):
        pat = list(pat)                                                                # 16分で振る: 0・2番めのマスはダウン、1・3番めはアップ
        pat = "".join(("D" if c in "DU" else "d") if (c in "DdUu" and i % 2 == 0) else ("U" if c in "DU" else "u") if c in "DdUu" else c for i, c in enumerate(pat)); c1, c2 = CNH[2 * b], CNH[2 * b + 1]; SA.bar(b, pat, os_(c1), None if c1 == c2 else os_(c2), feel=16)
    for n_ in ("サビ1", "サビ2", "ソロ", "サビ3", "さよなら"):
        for i in range(LEN[n_]):
            if n_ == "サビ2" and i in (10, 11): SA.end(B0[n_] + 10) if i == 10 else None; SA.last = None; continue
            if n_ == "さよなら" and i >= 6: aco(B0[n_] + i, "D---D---D-D-D-D-" if i == 6 else "D..............."); continue
            aco(B0[n_] + i, "D-------D-uuD-uu" if i == 0 and n_ != "ソロ" and n_ != "さよなら" else "D-D-D-D-D-D-D..." if n_ == "ソロ" and i == 7 else AP[i % 4])
        SA.end(B0[n_] + LEN[n_]); SA.last = None
    b = B0["石の告白"]
    for i in range(12): aco(b + i, "D-------d-------" if i < 2 else "D-----d-d-----u-" if i < 4 else AP[i % 4] if i < 11 else "D-D-D-D-D-......")
    SA.end(b + 12); SA.last = None
    # ---- まぶたの裏: 膨らむクリーンの分散和音（弾いた音の頭が、ゆっくり大きくなる） ----
    SW = tr(5, "膨らむギター", "swell", "guitar", 0.0, volume=0.13, attack=0.5, **dict(CL, fx=[{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.6}, pl(0.4, 3.6, 25)]))
    LV = {"G#maj7": ("D#4", "G4", "C5", "D#5"), "F#/G#": ("C#4", "F#4", "A#4", "C#5"), "C#/G#": ("C#4", "F4", "G#4", "C#5"), "C#m/G#": ("C#4", "E4", "G#4", "C#5")}
    for i in range(12):
        b = B0["まぶた"] + i; ns = LV[CNH[2 * b]]; od = ((0, 0), (1, 0.75), (2, 1.5), (3, 2.0), (1, 2.75), (2, 3.5)) if i % 2 == 0 else ((0, 0), (2, 0.75), (1, 1.5), (3, 2.5), (2, 3.25))
        for s, t in od: SW[s].ev.append((b * 4 + t, 2.2 if s else 3.6, TN(ns[s]), 76 + (8 if s == 3 else 0) + rng.randint(-4, 4), "<@0.5"))
    # ---- リードギター: 前奏の旋律・合いの手・ソロ ----
    LD = tr(1, "リードギター", "lead", "distGuitar", 0.06, volume=0.2, guitarTone="singing-sustain", **{k: v for k, v in G.items() if k != "double"}, sustain=1.0)[0]; AN = tr(2, "合いの手（クリーン）", "answer", "guitar", 0.42, volume=0.14, **CL)
    def ld(b, txt, v=100, tr_=LD, up=0):
        t = b * 4.0
        for x in txt.replace("|", " ").split():
            n_, q = x.split(":"); sl = q.endswith("/"); d = float(q.rstrip("/"))
            if n_ != "R": tr_.ev.append((t, d * (0.985 if d >= 1 else 0.96), TN(n_) + up, v + rng.randint(-3, 3), ("//@0.3" if sl else "") + (">" if d >= 2.5 else "")))
            t += d
    RIFF = ["R:1 A#4:.5 D#5:1.5/ F5:.5 D#5:.5", "C5:1 A#4:.5 G#4:.5 A#4:2", "R:1 A#4:.5 D#5:1.5/ F#5:.5 F5:.5", "D#5:1 C5:.5 A#4:.5 G#4:2", "R:1 A#4:.5 E5:1.5/ D#5:.5 C#5:.5", "C5:1 D#5:.5 G#5:2.5/", "F5:1/ D#5:.5 C5:1 D#5:.5 F5:1", "G#5:1.5/ F5:.5 D#5:2"]
    for i, x in enumerate(RIFF): ld(B0["点火"] + i, x, 100)
    for i, x in enumerate(("R:1 A#4:.5 D#5:1.5/ F5:.5 D#5:.5", "C5:.5 D#5:.5 G5:1.5/ D#5:.5 A#4:1", "R:1 A#4:.5 F#5:1.5/ F5:.5 D#5:.5", "C#5:.5 D#5:.5 F5:1/ D#5:2")): ld(B0["間奏"] + i, x, 100)
    for b_, x in ((B0["サビ1"] + 3, "R:3 F5:.5 G#5:.5"), (B0["サビ1"] + 5, "R:3 D#5:.5 G5:.5"), (B0["サビ1"] + 13, "R:3 G5:1/"), (B0["サビ1"] + 15, "R:3 D#5:.5 G5:.5"), (B0["サビ2"] + 3, "R:3 G#5:.5 F5:.5"), (B0["サビ2"] + 5, "R:3 G5:.5 A#5:.5"), (B0["サビ2"] + 13, "R:3 A#5:1/"), (B0["サビ3"] + 3, "R:3 F5:.5 G#5:.5"), (B0["サビ3"] + 5, "R:3 A#5:.5 G5:.5"), (B0["サビ3"] + 13, "R:3 G5:1/")): ld(b_, x, 92)
    for i, x in enumerate(("D#5:2/ F5:.5 G#5:1.5/", "G5:.5 F5:.5 D#5:1 C5:.5 D#5:1.5/", "F#5:1.5/ D#5:.5 A#4:1 D#5:1", "C#5:.5 D#5:.5 F5:2/ G#5:1", "A#5:1.5/ G#5:.5 D#5:1 C5:.5 D#5:.5", "G5:1.5/ A#5:.5 G5:.5 F5:.5 D#5:1", "F#5:.5 G#5:.5 A#5:3/", "A#5:2 A5:1.25")): ld(B0["ソロ"] + i, x, 106)
    A_ = lambda b_, x, y: (ld(b_, x, 86, AN[0]), ld(b_, y, 80, AN[1]))
    A_(B0["砂つぶ"] + 1, "R:2 G5:.5 A#5:1.5/", "R:2 D#5:.5 G5:1.5"); A_(B0["砂つぶ"] + 3, "R:2.5 F5:.5 G#5:1/", "R:2.5 C#5:.5 F5:1"); A_(B0["砂つぶ"] + 7, "R:.5 C#5:.5 D#5:.5 G#5:1.5/ F5:.5 D#5:.5", "R:.5 G#4:.5 A#4:.5 D#5:1.5 C#5:.5 A#4:.5")
    A_(B0["砂つぶ"] + 9, "R:2 A#5:.5 G5:.5 D#5:1", "R:2 G5:.5 D#5:.5 A#4:1"); A_(B0["砂つぶ"] + 11, "R:2.5 G#5:.5 F5:1/", "R:2.5 F5:.5 C#5:1"); A_(B0["街灯"] + 1, "R:3 F5:.5 G#5:.5", "R:3 C#5:.5 F5:.5"); A_(B0["街灯"] + 5, "R:3 G#5:.5 F5:.5", "R:3 F5:.5 C#5:.5")
    # ---- 伴奏だけの版（BGM）: 歌のかわりに、静かな場面はクリーン、サビと叫ぶ所はリードのギターが歌う（歌入りの版では使わない） ----
    NE = tr(1, "歌のかわりのリード", "neon", "distGuitar", 0.0, volume=0.2, guitarTone="singing-sustain", **{k: v for k, v in G.items() if k != "double"}, sustain=1.0)[0]; NC = tr(2, "歌のかわりのクリーン", "neonc", "guitar", 0.0, volume=0.15, **CL); mel = []
    for s, k, p_, d in sorted(VOC, key=lambda x: x[0]):
        n_ = where(int(s // 4))[0]
        if mel and mel[-1][2] == p_ and abs(mel[-1][0] + mel[-1][1] - s) < 0.02 and mel[-1][1] + d <= 1.01 and s % 1 != 0: mel[-1][1] += d      # 同じ高さの細かい音は、1つの音にまとめる（言葉がないので、弾き直さない）
        else: mel.append([s, d, p_, n_])
    for i, (s, d, p_, n_) in enumerate(mel):
        nx = mel[i + 1][0] if i + 1 < len(mel) else s + d; up_ = i and mel[i - 1][3] == n_ and 4 <= abs(p_ - mel[i - 1][2]) <= 7 and d >= 1 and s - mel[i - 1][0] - mel[i - 1][1] < 0.3
        if n_ in ("砂つぶ", "街灯", "まぶた", "光のあと"): NC[i % 2].ev.append((s, min(d + 0.6, max(d, 2 * (nx - s))) if nx - s < 2 else d + 0.8, p_, 84 + (8 if s % 2 == 0 else 0) + rng.randint(-4, 4), ""))
        else: NE.ev.append((s, d * (0.99 if nx - s - d < 0.05 else 0.96), p_, 98 + (6 if s % 2 == 0 else 0) + rng.randint(-3, 3), ("//@0.2" if up_ else "") + (">" if d >= 2 else "")))
    # ---- JSON へ ----
    parts = []
    st = {id(t): s for s, ts in ((SL, GL), (SR, GR), (SA, AG)) for t in ts}
    for t in allp:
        if not t.ev: continue
        if id(t) in st:                                                                # かき鳴らし（Strummer）: 強さは別の並びに入っている
            s_ = st[id(t)]; k = s_.tr.index(t); vs = [v for _, v in sorted(s_.vel[k], key=lambda x: x[0])]; es = [(a, d, x.split(":")[0], v, "") for (a, d, x), v in zip(sorted(t.ev, key=lambda e: e[0]), vs)]
        else: es = [(a, d, nm(p), v, m_) for a, d, p, v, m_ in sorted(t.ev)]
        out = []; z = 0.0
        for i, (a, d, n_, v, m_) in enumerate(es):
            a = max(a, z, 0.0); nx = es[i + 1][0] if i + 1 < len(es) else tot * 4; d = min(d, nx - a, tot * 4 - a)
            if d <= 0.03: continue
            while a - z > 1e-4: g = min(16.0, a - z); out.append(f"R:{fmt(g)}"); z += g
            out.append(f"{n_}:{fmt(d)}{m_}%{int(max(35, min(120, v)))}"); z = a + d
        while tot * 4 - z > 1e-4: g = min(16.0, tot * 4 - z); out.append(f"R:{fmt(g)}"); z += g
        parts.append(dict(role=t.role, instrument=t.inst, stem=t.stem, notes=" ".join(out), pan=t.pan, noRestrike=True, humanTiming=0, reverb=0, **t.k))
    # 左右のギターのアンプ（6通りをサビ3で描いてくらべた。点は 0.8 上がった）: 左 ＝ 澄んだ音に、軽い歪みを1段小さく重ねる（和音の1音ずつが聞こえる）／右 ＝ 浅い歪み。両方を深く歪ませると、和音の中の音がにごって、曲の全部がくもる
    NOAMP = ("amp", "ampDrive", "ampCabIr"); more = []
    for p in parts:
        if p["stem"] == "gtrL":
            q = {k: v for k, v in p.items() if k not in NOAMP}; more.append(dict(q, stem="gtrLo", role=p["role"] + "・軽い歪み", amp="overdrive")); [p.pop(k, None) for k in NOAMP]
            p.update(amp="clean", fx=[{"type": "eq", "low": -3, "mid": 0, "midHz": 350, "high": 2}])
        elif p["stem"] == "gtrR": p["ampDrive"] = 0.2
    parts += more
    only = os.environ.get("STEMS"); parts = [p for p in parts if not only or p["stem"] in only.split(",")]
    json.dump(dict(title=f"{TITLE}（ギター）", bpm=BPM, beats=4, bars=tot, barsPerChord=1, repeats=1, autoAccompaniment=False, mixRules=2, instrumentCheck=False, diGuitar="emily", chords=" ".join(["C"] * tot), parts=parts), open(path, "w"), ensure_ascii=False)
    print("○ ギター", len(parts), "パート・", sorted({p["stem"] for p in parts}))

def tune(x, mk):
    if x["scene"] in ("サビ1", "サビ2") and x["kana"] in ("つ",) and x["i"] in (0, 1): return mk + ("/" if "/" not in mk else "")
    if x["scene"] == "さよなら" and x["kana"] == "か" and x["len"] >= 1.5: return "!/~"
    return mk
neon_of(lambda n_, i, s, k: False)
GS = "/tmp/vp25/stems/u17-51-ryuseikon-gtr/"
cfg = dict(desc="仮（流れ星のほうが主人公。46億年ただよった砂つぶが、1秒だけ燃えて、君に名前を呼ばれる）", voice="clear", one_bass=True, soft=("砂つぶ", "まぶた", "光のあと"), plain=("砂つぶ", "街灯", "まぶた", "光のあと"), leap=("青い灯り", "目が合う", "石の告白"),
           vib={"砂つぶ": 6, "街灯": 6, "pre": 12, "chorus": 20, "まぶた": 6, "石の告白": 14, "光のあと": 8, "intro": 0, "solo": 0, "break": 0}, tune=tune,
           dyn={"砂つぶ": -0.06, "青い灯り": -0.02, "サビ1": 0.04, "街灯": -0.04, "目が合う": 0.0, "サビ2": 0.06, "まぶた": -0.14, "石の告白": -0.06, "サビ3": 0.12, "さよなら": 0.14, "光のあと": -0.12}, rise={"青い灯り": 0.03, "目が合う": 0.03, "石の告白": 0.03},
           voices={"v2": (0.24, -0.3), "v3": (0.14, 0.34), "kimi": (0.6, 0.35)}, keep=lambda s, k: where(int(s // 4))[0] in ("さよなら", "まぶた"),
           neon_gain={"全部": 2, "砂つぶ": 3, "街灯": 2.5, "まぶた": 2, "光のあと": 1}, final={"v": {"くらやみ": [(0, 2, 3), (2, 3, 2), (3, 4, 0.5)], "砂つぶ": -0.6, "サビ2": [(10, 12, 1.5)], "まぶた": [(0, 1, 0.5), (1, 2, 1.5), (2, 4, 4), (4, 5, 0.5), (5, 6, 2), (6, 7, 4), (7, 8, 3.5), (8, 9, 1), (9, 10, 2.5), (10, 11, 4), (11, 12, 3)],
                      "石の告白": [(0, 1, 1.5), (1, 2, 1)], "サビ3": 0.4, "さよなら": [(0, 7, 0.9)]},
                 "b": {"くらやみ": [(0, 2, 3.5), (2, 3, 2), (3, 4, 0.5)], "砂つぶ": -0.2, "サビ2": [(10, 12, 3)], "まぶた": [(1, 2, 1), (2, 4, 2.5), (5, 6, 2), (6, 7, 1.5), (7, 8, 2), (8, 9, 0.5), (9, 10, 1), (10, 11, 2), (11, 12, 2.5)],
                      "サビ3": 0.3, "さよなら": [(0, 7, 0.6)]}},      # 混ぜたあとの大きさの直し（tools/vt3/scene_gain.py）
           MIX={"pad-kfbShimmerPad-sky-pad": {"全部": 13.1, "青い灯り": -1.1, "サビ1": -2.1, "間奏": -2.1, "街灯": -2.1, "目が合う": -1.9, "サビ2": -2.3, "ソロ": -3.2, "まぶた": -1.3, "サビ3": -2.8, "さよなら": -1.1, "一秒": -1.1, "光のあと": 4.3},
                "lead-kfbDxCrystal-crystal-keys": {"全部": 10.2, "砂つぶ": -3.3, "青い灯り": -3.4, "サビ1": -7.9, "間奏": 6.7, "街灯": -5.4, "目が合う": -3.2, "サビ2": -7.1, "ソロ": 6.8, "まぶた": 0.3, "石の告白": 0.3, "サビ3": -8.0, "さよなら": 6.9, "一秒": 6.9, "光のあと": 1.0},
                "bass": {"全部": 13.6, "青い灯り": -0.8, "サビ1": -1.0, "間奏": 1.2, "街灯": -0.5, "目が合う": -0.8, "サビ2": -0.6, "ソロ": -1.1, "まぶた": 3.4, "石の告白": -0.9, "サビ3": -1.2, "さよなら": -1.8, "一秒": -1.8, "光のあと": 7.0},
                "lead-kfbDxCrystal-glint-keys": {"全部": 8.9},
                "drums-ki": {"全部": -5.8, "くらやみ": -3.0},
                "drums-sn": {"全部": -6.9},
                "drums-cy": {"全部": -4.0, "青い灯り": 3.0, "街灯": 3.0, "目が合う": 6.0, "ソロ": -3.5, "石の告白": 2.0, "サビ3": -2.5, "さよなら": -5.0},
                "drums-tm": {"全部": 2.6},
                "guitar-star": {"全部": 7.6, "くらやみ": 5.9, "点火": 0.9, "砂つぶ": 4.8, "青い灯り": 11.8, "サビ1": 0.4, "間奏": 1.2, "街灯": 5.9, "目が合う": 5.9, "サビ3": -0.5, "さよなら": 0.9, "一秒": 0.9, "光のあと": 7.6},
                "distGuitar-gtrL": {"全部": -0.7, "砂つぶ": 0.8, "間奏": -0.4, "街灯": -0.3, "石の告白": -0.6},
                "distGuitar-gtrLo": {"全部": -11.2, "砂つぶ": -0.5, "サビ2": 0.5, "石の告白": -0.9},
                "distGuitar-gtrR": {"全部": -1.1, "くらやみ": 0.7, "点火": 0.7, "砂つぶ": 1.2, "青い灯り": 0.3, "サビ1": 0.4, "間奏": 0.8, "街灯": 3.6, "目が合う": 0.6, "サビ2": 0.9, "石の告白": -2.1},
                "guitar-aco": {"全部": 1.1, "間奏": 9.3, "街灯": 9.3, "目が合う": 9.3, "ソロ": -0.3, "まぶた": -0.3, "石の告白": 6.6},
                "guitar-swell": {"全部": 14.8, "石の告白": 3.3, "サビ3": 3.3, "さよなら": 3.3, "一秒": 3.3, "光のあと": 3.3},
                "distGuitar-lead": {"全部": 2.5, "サビ1": -4.8, "間奏": 0.4, "街灯": -2.5, "目が合う": -2.5, "サビ2": -2.5, "ソロ": 1.9, "まぶた": 1.9, "石の告白": 1.9, "サビ3": -3.4, "さよなら": -3.4, "一秒": -3.4, "光のあと": -3.4},
                "guitar-answer": {"全部": 14.3, "くらやみ": -3.1, "点火": -3.1, "砂つぶ": -3.1, "青い灯り": -3.1, "サビ1": -3.1, "間奏": -3.1}}, EQ={"gtrLo": [("hs", 4500, -3.5)], "gtrR": [("hs", 4500, -3.5)], "gtrL": [("hp", 110)], "sky-pad": [("hp", 200), ("lp", 3000)], "crystal-keys": [("hp", 260)], "glint-keys": [("hp", 200)], "guitar-aco": [("hp", 170), ("hs", 6500, -1.5)], "drums-cy": [("hp", 180)]}, extra={k: f"{GS}*-{k.split('-')[-1]}.flac" for k in ("guitar-star", "distGuitar-gtrL", "distGuitar-gtrLo", "distGuitar-gtrR", "guitar-aco", "guitar-swell", "distGuitar-lead", "guitar-answer")})
if os.environ.get("GTR") == "1" and __name__ == "__main__": guitars(sys.argv[1])
else: K.main(cfg, __name__)
