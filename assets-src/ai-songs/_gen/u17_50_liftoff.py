#!/usr/bin/env python3
# U17-50「リフトオフ」（仮）— ボカロ・重音テト（2026-12-26）
# 人間「夜明けの窓口のような曲でテンポ180少し元気が出る曲。前奏、イントロは印象に残る凝っているものにしてください」「あともっとドラマティックな歌にして欲しいな。日常系に歌詞が多くて飽きている感がある。」
#
# 物語: 打ち上げの夜。「わたし」は、秒読みをする係。ロケットに乗るのは、いちばん大切な「きみ」。数を1つ読むたびに、別れが近づく。手の下には、この夜を止められるボタンがある。
#   指をおろせば、あしたも となりに いられる。でも きみの目は、もう 空の中にある。指をはなして、十から数える。「ゼロ」だけが言えない。全部の音が止まって、無線のきみが、かわりに言う。「ゼロ」
#   発射。ロケットの段が切りはなされるたびに、調が上がる。音のない宇宙。「おかえり」は、まだ言わない。こんどは、いち、に、さん、と数が上がっていく。帰る日まで。
# しかけ: テンポ180では、3拍が ちょうど1秒。曲の始まりが 打ち上げの3分前で、135小節め（540拍）＝曲の3分ちょうどに「ゼロ」が来る。
#   秒針（3拍に1回）は、ほんものの1秒。4拍子の上を、ずれながら進む。1分・2分・2分半の所で、「あと二分」「あと六十」「あと三十秒」と告げる声が入る。
# 形: 前奏16 数を読む16 無線8 サビ1 16 間奏8 紙の翼12 鼓動8 サビ2 16 夜の海8 ゆび12 確認7 秒読み8 ＝135 ｜ 一段め12 二段め8 三段め16 無重力16 数えなおす6 ＝193小節（4分17秒）
# この曲だけのもの:
#   ① 「秒読みの句」: 3拍（1秒）のまとまりが10こ。上の線は ミレドシラソファミレド と1つずつ下り、もう1本の線は ラシドレミソラドレミ と昇って、6つめの同じ音（ソ）で出会う。前奏・秒読みで、この句が鳴る
#   ② 前奏では、10この あとの「ゼロ」が、無音の中の秒針1つだけ。最後の秒読みで、そこに声が入る
#   ③ サビのベースは、ファ・ファ♯・ソ・ソ♯・ラ・シ♭・シ・ド と、半音ずつ上がりつづける（足もとが、上がっていく）。Aメロのベースは、1段ずつ下がる
#   ④ 発射のあと、4小節の倍数ごとに半音ずつ、3回 調が上がる（ロケットの3つの段）。三段めは、同じ旋律が倍の長さになって、広がる
#   ⑤ サビの出だし「（い）かないで とは いわない」と、終わりの「（お）かえりは まだ いわない」は、同じ旋律
# 旋律: サビは、低いラから5度上のミへ跳び上がって、長くのばす。Aメロは、同じ高さの音を並べて話すように
# ノリ: Aメロは、半分の速さに感じるドラム（スネアは3拍め）。サビは、まっすぐな8ビート。三段めで、また半分の速さに広がる
# 前の曲と同じにした所: 跳ぶシンセ・録音のピアノ＋ガラスの電子ピアノ・電子ドラム・低く話す Aメロ
# 前の曲と変えた所: 短調・3拍の秒針と4拍の重なり・半音で上がるベース・最後のサビの左右のギター（歪ませない音のかき鳴らし＋軽く歪ませてのばす和音）・数が下がって始まり、上がって終わる
# 使わないもの: 上がる音（キュイーン）・クラップ・歌の旋律をなぞるリード・オーケストラの楽器・裏拍のオープンハイハット
# 声: クリア（1曲通して1種類）。歌詞に「っ」「ー」は使わない。助詞の は・へ は「わ・え」と書いて歌わせる
# 使い方は u17_45_horyuon.py と同じ（道具は kenban_lib.py）。ギターだけは GTR=1 で別の JSON に書き出す
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kenban_lib as K
from kenban_lib import *
BPM = 180; ZERO = 540                                                                  # ゼロの拍（3分ちょうど）
def tr(c, n):
    """和音の名前を n 半音上げる"""
    def up(s): r = s[:2] if s[1:2] == "#" else s[:1]; return NAMES[(NAMES.index(r) + n) % 12] + s[len(r):]
    return "|".join("/".join(up(p) for p in x.split("/")) for x in c.split("|"))

# ================= 場面と和音 =================（（場面, 種類, 和音, 何半音上げるか））
CA = ["Fmaj7", "F#m7b5", "C/G", "E7/G#", "Am7", "A#maj7", "G/B", "Cadd9"]; CB = ["Fmaj7", "F#m7b5", "C/G", "E7/G#", "Am7", "Dm9", "Fm6", "G7sus4|E7"]
PRE = ["Fmaj7", "Fm6", "C/E", "D#dim7", "Dm9", "G#dim7", "Am7", "E7sus4|E7"]; D2 = lambda cs: [c for c in cs for _ in range(2)]
SCENES = [("前奏", "intro", ["Am9", "Am9", "Am9", "Am7|E7/G#", "E7/G#|C/G", "C/G|D6/F#", "Fmaj7|C/E", "C/E|Dm7", "Dm7|Am7/C", "Bm7b5", "E7#5", "Fmaj7", "F#m7b5", "C/G", "E7/G#", "Am7"], 0),
          ("数を読む", "verse", ["Am9", "Am9", "Am9/G", "Am7/G", "F#m7b5", "F#m7b5", "Fmaj7", "Fmaj7", "C/E", "C/E", "Dm9", "Dm7", "Bm7b5", "Bm7b5", "E7sus4", "E7"], 0), ("無線", "pre", PRE, 0), ("サビ1", "chorus", CA + CB, 0),
          ("間奏", "solo", ["Am7", "E7/G#", "C/G", "D6/F#", "Fmaj7", "C/E", "Dm7", "E7sus4|E7"], 0),
          ("紙の翼", "verse", ["Am9", "Am7", "Am9/G", "Am7/G", "F#m7b5", "F#m7b5", "Fmaj7", "Fmaj7", "Dm9", "Dm9", "Bm7b5", "E7"], 0), ("鼓動", "pre", PRE, 0), ("サビ2", "chorus", CA + CB, 0),
          ("夜の海", "solo", ["A#maj7", "A#maj7", "Am7", "Am7", "Gm9", "C7sus4", "Fmaj7", "E7sus4|E7"], 0),
          ("ゆび", "bridge", D2(["Am9", "Fmaj7/A", "Dm9/A", "C/G", "Fmaj7"]) + ["Bm7b5", "E7sus4"], 0),
          ("確認", "bridge", ["Fmaj7", "G6", "E7/G#", "Am7", "Am7/G", "F#m7b5", "Fmaj7"], 0),
          ("秒読み", "pre", ["E7|Am7", "E7/G#", "C/G|D6/F#", "D6/F#|Fmaj7", "Fmaj7|C/E", "Dm7|Am7/C", "Am7/C|Bm7b5", "E7#5"], 0),
          ("一段め", "chorus", CA + CA[:4], 1), ("二段め", "chorus", CB, 2), ("三段め", "chorus", D2(["Fmaj7", "F#m7b5", "C/G", "E7/G#", "Am7", "Dm7", "Fm6", "G7sus4"]), 3),
          ("無重力", "bridge", D2(["Cmaj9", "Fmaj9", "Am7", "Fm6", "Cadd9", "Em7", "Fmaj9", "G7sus4"]), 3), ("数えなおす", "outro", ["Cmaj9", "Cmaj9", "Fmaj9", "Fmaj9", "Cadd9", "Cadd9"], 3)]
AHM = [9, 11, 0, 2, 4, 5, 8]; CHM = [0, 2, 4, 5, 7, 8, 11]; EHM = [4, 6, 7, 9, 11, 0, 3]
SPK = {"F#m7b5": scale(7), "D6/F#": scale(7), "E7/G#": AHM, "E7": AHM, "E7#5": AHM, "G#dim7": AHM, "D#dim7": EHM, "Fm6": CHM, "A#maj7": scale(5), "Gm9": scale(5), "C7sus4": scale(5)}
SHIFT = {n: s for n, _, _, s in SCENES}; CHS = [(n, k, [tr(c, s) for c in cs]) for n, k, cs, s in SCENES]
KEYS = {f"{n}:{tr(q, s)}": [(x + s) % 12 for x in SPK[q]] for n, _, cs, s in SCENES for c in cs for q in c.split("|") if q in SPK}
K.setup("リフトオフ", BPM, CHS, home=scale(0), keys=KEYS, scene_keys={n: scale(s) for n, s in SHIFT.items() if s}, total=193)
assert (B0["一段め"]) * 4 == ZERO

# ================= 歌 =================（か/音/拍・R拍。い＝次の場面の頭へ先に入る音は、前の行の終わりに書く）
A1 = ["R1 あ/D4/.5 と/E4/.5 さ/A4/.5 ん/G4/.5 ぷ/E4/.5 ん/E4/.5 | と/D4/.5 つ/E4/.5 げ/G4/.5 た/G4/.5 こ/A4/.5 え/G4/.5 わ/E4/1", "R1 ふ/D4/.5 る/E4/.5 え/E4/.5 て/D4/.5 い/D4/.5 な/G4/.5 | い/E4/.5 と/D4/.5 お/C4/.5 も/D4/.5 う/E4/.5 け/D4/.5 ど/C4/1",
      "R1 が/C5/.5 ら/A4/.5 す/E4/.5 の/E4/.5 む/E4/.5 こ/A4/.5 | う/A4/.5 ぎ/C5/.5 ん/A4/.5 の/A4/.5 ふ/B4/.5 ね/C5/.5 に/A4/1", "R1 き/C5/.5 み/A4/.5 が/A4/.5 ひ/G4/.5 と/A4/.5 り/A4/.5 | で/G4/1 の/E4/.5 り/G4/.5 こ/A4/.5 ん/G4/.5 だ/E4/1",
      "R1 か/E4/.5 ず/G4/.5 を/E4/.5 よ/C5/.5 む/B4/.5 の/G4/.5 | が/G4/.5 わ/E4/.5 た/G4/.5 し/G4/.5 の/G4/.5 し/E4/.5 ご/D4/.5 と/E4/.5", "R1 ひ/F4/.5 と/A4/.5 つ/A4/.5 よ/C5/.5 む/A4/.5 た/A4/.5 | び/F4/1 と/D4/.5 お/F4/.5 く/A4/.5 な/G4/.5 る/F4/1",
      "R1 だ/D5/.5 れ/B4/.5 も/A4/.5 し/A4/.5 ら/B4/.5 な/B4/.5 | い/A4/.5 こ/F4/.5 の/A4/.5 て/B4/.5 の/A4/.5 し/A4/.5 た/B4/.5 に/D5/.5", "R.5 よ/D5/.5 る/B4/.5 を/A4/.5 と/A4/.5 め/B4/.5 ら/B4/.5 れ/D5/.5 | る/B4/.5 ぼ/G#4/.5 た/B4/.5 ん/B4/.5 が/G#4/.5 あ/D5/.5 る/B4/1"]
B1 = ["R.5 い/A4/.5 い/C5/.5 よ/E5/.5 る/C5/.5 だ/A4/.5 ね/C5/.5 と/A4/.5 | き/C5/.5 み/G#4/.5 わ/G#4/.5 わ/F4/.5 ら/G#4/.5 う/C5/1 R.5", "R.5 む/G4/.5 せ/C5/.5 ん/C5/.5 の/C5/.5 む/G4/.5 こ/C5/.5 う/D5/.5 | い/C5/.5 つ/A4/.5 も/A4/.5 ど/F#4/.5 お/A4/.5 り/C5/1 R.5",
      "R.5 ば/D5/.5 か/A4/.5 R.5 い/A4/.5 わ/D5/.5 な/E5/.5 い/D5/.5 | で/D5/.5 そ/B4/.5 ん/B4/.5 な/B4/.5 こ/D5/.5 え/F5/.5 で/D5/1", "さ/C5/.5 よ/E5/.5 な/E5/.5 ら/D5/.5 み/C5/.5 た/D5/.5 い/E5/.5 に/D5/.5 | き/B4/.5 こ/D5/.5 え/D5/.5 る/B4/.5 か/B4/.5 ら/G#4/.5 R.5 い/A4/.5"]
A2 = ["R1 ち/D4/.5 い/E4/.5 さ/A4/.5 な/G4/.5 な/G4/.5 つ/E4/.5 | の/D4/1 が/G4/.5 け/A4/.5 の/A4/.5 う/G4/.5 え/E4/1", "R1 か/D4/.5 み/E4/.5 の/E4/.5 つ/D4/.5 ば/G4/.5 さ/E4/.5 | を/D4/.5 な/E4/.5 ん/G4/.5 ど/G4/.5 も/E4/.5 な/D4/.5 げ/E4/.5 た/C4/.5",
      "R1 お/A4/.5 ち/C5/.5 て/A4/.5 も/A4/.5 き/C5/.5 み/A4/.5 | わ/A4/1 わ/E4/.5 ら/A4/.5 う/B4/.5 か/C5/.5 ら/A4/1", "R1 そ/C5/.5 ら/A4/.5 の/A4/.5 ほ/G4/.5 う/A4/.5 が/A4/.5 | R.5 あ/G4/.5 き/A4/.5 れ/C5/.5 て/A4/.5 た/E4/1.5",
      "か/F4/.5 ぜ/A4/.5 よ/D5/.5 し/D5/.5 R1 く/F4/.5 も/A4/.5 | よ/D5/.5 し/D5/.5 R.5 な/A4/.5 み/C5/.5 も/A4/.5 よ/D5/.5 し/E5/.5", "R.5 ぜ/D5/.5 ん/B4/.5 ぶ/A4/.5 よ/B4/.5 し/D5/.5 と/B4/1 | わ/G#4/.5 た/B4/.5 し/B4/.5 が/G#4/.5 い/D5/1 う/B4/1"]
B2 = ["R.5 が/A4/.5 め/C5/.5 ん/E5/.5 の/C5/.5 す/A4/.5 み/C5/.5 で/A4/.5 | き/C5/.5 み/G#4/.5 の/G#4/.5 こ/F4/.5 ど/G#4/.5 う/C5/.5 が/C5/.5 R.5", "R.5 わ/G4/.5 た/C5/.5 し/C5/.5 と/C5/.5 お/G4/.5 な/C5/.5 じ/D5/.5 | は/C5/.5 や/A4/.5 さ/A4/.5 で/F#4/.5 は/A4/.5 ね/C5/.5 る/C5/.5 R.5",
      "R.5 こ/D5/.5 わ/A4/.5 い/A4/.5 と/A4/.5 い/D5/.5 え/E5/.5 ば/D5/.5 | R.5 い/B4/.5 い/B4/.5 の/B4/.5 に/D5/.5 ね/F5/1.5", "ふ/C5/.5 た/E5/.5 り/E5/.5 と/D5/.5 も/C5/.5 R.5 う/D5/.5 そ/E5/.5 | が/D5/.5 へ/B4/.5 た/D5/.5 だ/D5/.5 か/B4/.5 ら/G#4/.5 R.5 い/A4/.5"]
C1 = "か/E5/1.5 な/E5/.5 い/D5/.5 で/C5/1 R.5 | と/A4/.5 わ/C5/.5 い/C5/.5 わ/D5/.5 な/E5/1 い/C5/1"; C2 = "R.5 も/G4/.5 え/C5/.5 る/D5/.5 く/E5/.5 つ/E5/.5 で/D5/1 | よ/F5/.5 る/E5/.5 を/D5/.5 か/B4/.5 け/D5/.5 あ/E5/.5 が/D5/.5 れ/B4/.5"
C3 = "だ/E5/1 れ/D5/.5 も/C5/.5 さ/C5/.5 わ/D5/.5 れ/E5/.5 な/E5/.5 | い/D5/1 あ/F5/1.5 さ/D5/.5 を/D5/1"; C4 = "R.5 ひ/D5/.5 と/D5/.5 つ/B4/.5 つ/B4/.5 れ/D5/.5 て/D5/.5 か/B4/.5 | え/C5/.5 る/D5/.5 ん/E5/.5 だ/E5/1.5 R.5 {}/A4/.5"
C5 = "た/E5/1.5 し/E5/.5 が/D5/.5 よ/C5/.5 む/C5/.5 R.5 | こ/A4/.5 の/C5/.5 か/E5/1 ず/D5/1 わ/C5/1"; C6 = "R.5 き/E5/.5 み/D5/.5 の/C5/.5 あ/C5/.5 し/E5/.5 も/E5/.5 と/D5/.5 | を/D5/.5 て/B4/.5 ら/D5/.5 す/D5/.5 ひ/E5/2"
C5b = "り/E5/1 む/E5/.5 か/D5/.5 な/D5/.5 い/C5/.5 で/C5/.5 R.5 | い/A4/.5 い/C5/.5 か/E5/1.5 ら/C5/1.5"; C6b = "R.5 せ/E5/.5 な/D5/.5 か/C5/.5 わ/C5/.5 わ/E5/.5 た/E5/.5 し/D5/.5 | が/D5/.5 ま/B4/.5 も/D5/.5 る/D5/.5 よ/E5/2"
C7 = "よ/E5/.5 み/E5/.5 お/E5/.5 わ/D5/.5 る/C5/1 そ/C5/.5 の/D5/.5 | ま/F5/1 え/E5/1 に/D5/1 R1"; C8 = "R.5 い/D5/.5 え/F5/.5 な/D5/.5 い/C5/.5 こ/C5/.5 と/D5/.5 ば/C5/.5 | が/C5/.5 ひ/C5/.5 と/D5/1 つ/E5/2"
Q = ["R1 こ/E4/.5 の/E4/.5 ゆ/A4/1 び/G4/.5 を/E4/.5 | R.5 お/C4/.5 ろ/D4/.5 せ/E4/1 ば/E4/1.5", "R1 よ/A4/1 る/G4/.5 わ/E4/.5 R.5 こ/E4/.5 | こ/E4/.5 で/G4/.5 と/A4/1 ま/G4/.5 る/E4/1.5", "R2 あ/D4/.5 と/F4/.5 さ/A4/.5 ん/G4/.5 | じゅ/F4/.5 う/F4/.5 びょ/A4/.5 お/A4/1.5 R1",
     "R.5 あ/G4/.5 し/C5/.5 た/C5/.5 も/A4/.5 と/G4/.5 な/C5/.5 り/C5/.5 | に/A4/.5 い/G4/.5 ら/A4/.5 れ/G4/1 る/E4/1.5", "R1 だ/A4/.5 け/C5/.5 ど/A4/.5 R.5 き/C5/.5 み/C5/.5 | の/A4/.5 そ/A4/.5 の/C5/.5 め/E5/1.5 わ/C5/1", "R1 も/D5/1 う/B4/.5 そ/A4/.5 ら/B4/.5 の/A4/.5 | な/A4/.5 か/B4/.5 に/D5/.5 あ/E5/1.5 る/B4/1"]
CHECK = [("R1 ゆ/A4/1 び/C5/.5 を/C5/.5 は/D5/.5 な/E5/.5 | し/D5/1 て/B4/1.5 R1.5", 8), ("ま/D5/.5 え/E5/1 を/D5/.5 み/E5/1 る/B4/1", 4), ("か/A4/.5 ぜ/A4/.5 わ/C5/.5 R.5 よ/E5/.5 し/E5/.5 R1", 4), ("く/A4/.5 も/G4/.5 わ/C5/.5 R.5 よ/E5/.5 し/E5/.5 R1", 4),
         ("つ/A4/.5 ば/A4/.5 さ/A4/.5 わ/C5/.5 よ/E5/.5 し/E5/.5 R1", 4), ("こ/A4/.5 こ/A4/.5 ろ/C5/.5 わ/A4/1 R1.5", 4)]
COUNT = "よ/B4/.5 し/E4/1 R.5 | じゅ/E5/1 う/E5/1 R1 きゅ/D5/1 う/D5/1 R1 は/C5/1 ち/C5/1 R1 な/B4/1 な/B4/1 R1 ろ/A4/1 く/A4/1 R1 ご/G4/1 お/G4/1 R1 よ/F4/1 ん/F4/1 R1 さ/E4/1 ん/E4/1 R1 に/D4/1 い/D4/1 R1 い/C4/.75 ち/C4/.75 R1.5"
F1 = "R1 い/C5/.5 け/E5/2 R.5 | い/C5/.5 け/E5/1 ふ/E5/.5 り/D5/.5 む/E5/.5 く/D5/.5 な/C5/.5"; F5 = "み/E5/1 の/E5/.5 ほ/D5/.5 の/E5/.5 お/D5/.5 で/C5/.5 R.5 | う/C5/.5 み/E5/.5 が/E5/.5 し/D5/.5 ら/E5/1 む/C5/1"; F6 = "R.5 な/E5/.5 い/E5/.5 て/D5/.5 な/E5/.5 い/D5/.5 よ/C5/.5 ま/C5/.5 | ぶ/D5/.5 し/E5/.5 い/D5/.5 だ/D5/.5 け/E5/2"
G = ["ぜ/E5/1 ろ/D5/.5 わ/C5/1 お/C5/.5 わ/D5/.5 り/E5/.5 | の/D5/.5 か/E5/1 ず/D5/.5 じゃ/C5/.5 な/E5/1 い/C5/.5", "ぜ/E5/1 ろ/D5/.5 の/C5/.5 つ/E5/.5 ぎ/D5/.5 わ/C5/1 | い/D5/1 ち/E5/1 だ/F5/.5 か/E5/.5 ら/D5/1",
     "こ/C5/.5 こ/E5/.5 か/D5/.5 ら/C5/1 わ/C5/.5 た/D5/.5 し/E5/.5 | が/D5/.5 か/F5/1 ぞ/E5/.5 え/D5/1 る/D5/1", "き/F5/1 み/D5/.5 が/C5/.5 か/C5/.5 え/D5/.5 る/C5/1 | そ/C5/.5 の/D5/.5 ひ/D5/1 ま/E5/.5 で/E5/1.5"]
T3 = ["R1 い/C5/1 け/E5/5 R1", "い/C5/1 け/E5/3 ど/D5/1 こ/E5/1 ま/D5/1 で/C5/1", "も/E5/3 R1 こ/C5/.5 の/D5/.5 こ/E5/1 え/D5/1 を/C5/1", "お/D5/1 い/E5/1 か/F5/1 ぜ/E5/1 に/D5/1 し/D5/1 て/E5/2",
      "い/E5/1 え/E5/1 な/D5/1 い/C5/1 こ/C5/1 と/D5/1 ば/E5/1 わ/C5/1", "い/D5/1 ま/F5/2 も/E5/3 R2", "き/D5/1 み/F5/1 の/D5/1 う/C5/1 し/C5/1 ろ/D5/1 で/C5/1 R1", "ひ/C5/1 か/F5/1.5 る/D5/.5 か/C5/1 ら/D5/4"]
W = ["R1 お/E4/.5 と/G4/.5 が/G4/.5 き/G4/.5 え/B4/.5 て/G4/.5 | R.5 い/E4/.5 き/G4/.5 だ/G4/.5 け/D4/.5 の/E4/.5 こ/G4/.5 る/E4/.5", "R1 ま/A4/.5 ど/G4/.5 の/E4/.5 そ/G4/.5 と/A4/.5 に/A4/.5 | あ/C5/.5 お/B4/.5 い/A4/.5 ふ/G4/.5 る/A4/.5 さ/E5/.5 と/C5/1",
     "R4 | R1 き/C5/.5 こ/E5/.5 え/D5/.5 る/C5/.5 よ/E5/1", "R7.5 お/G4/.5", "か/E5/1.5 え/E5/.5 り/D5/.5 わ/C5/1 R.5 | ま/A4/.5 だ/C5/.5 い/C5/.5 わ/D5/.5 な/E5/1 い/C5/1", "R1 か/G4/.5 ぞ/B4/.5 え/B4/.5 な/B4/.5 が/G4/.5 ら/B4/.5 | ま/D5/1 ち/B4/.5 つ/A4/.5 づ/B4/.5 け/G4/.5 る/E4/1"]
LL = lambda xs: [L(x) for x in xs]
place("前奏", [L("R1 あ/A3/.5 と/B3/.5 さ/E4/.5 ん/D4/.5 ぷ/C4/.5 ん/A3/1 R3.5")])            # 曲のはじめ（打ち上げの3分前）
place("数を読む", LL(A1)); place("無線", LL(B1)); place("サビ1", LL([C1, C2, C3, C4.format("わ"), C5, C6, C7, C8])); place("紙の翼", LL(A2)); place("鼓動", LL(B2)); place("サビ2", LL([C1, C2, C3, C4.format("ふ"), C5b, C6b, C7, C8]))
place("ゆび", LL(Q)); place("確認", [L(x, n) for x, n in CHECK]); place("秒読み", [L(COUNT, 32)])
place("一段め", LL([F1, C2, C3, C4.format("き"), F5, F6]), shift=1); place("二段め", LL(G), shift=2); place("三段め", LL(T3), shift=3); place("無重力", LL(W), shift=3)
place("数えなおす", [L("R2 い/C4/1 ち/C4/1 R1 に/D4/1 い/D4/1 R1 さ/E4/1 ん/E4/1 R1 し/G4/2 R11", 24)], shift=3)      # ゼロのあとの秒。こんどは、上がっていく（750・753・756・759 拍）
def say(name, t, text, d=0.5, shift=0):
    """重ねる声に、決めた拍から言葉を置く（か/音 か/音/拍 …）"""
    for w in text.split():
        q = w.split("/"); L_ = float(q[2]) if len(q) > 2 else d
        if q[0] != "R": HV.setdefault(name, []).append((round(t, 4), q[0], N(q[1]) + shift, L_))
        t += L_ if q[0] != "R" else float(q[1])
say("ann", 180, "あ/A3 と/A#3 に/F4 ふ/D4 ん/D4/1"); say("ann", 360, "あ/G3 と/B3 ろ/D4 く/D4 じゅ/D4 う/B3/1")          # 1分・2分ちょうど
MEM = ["な/A4 つ/E4 の/E4 が/A4 け/A4", "か/B4 み/G#4 の/G#4 と/B4 り/B4", "わ/C5 ら/G4 う/G4 こ/C5 え/C5", "つ/D5 な/A4 ぐ/A4 ゆ/D5 び/D5", "な/E5 が/C5 い/C5 よ/E5 る/E5", "ま/E5 ど/C5 の/C5 ゆ/G5 き/E5", "あ/F5 お/D5 い/D5 ほ/F5 し/F5", "き/G5 み/E5 の/E5 く/G5 せ/G5", "き/F5 み/D5 の/D5 な/F5 を/F5"]
for i, x in enumerate(MEM): say("mem", ZERO - 30 + 3 * i + 0.5, x)                                                            # 数と数のあいだに、思い出が1つずつ、昇っていく
say("ki", ZERO - 0.5, "ぜ/F#4/.5 ろ/A#4/2.5"); say("ki", (B0["無重力"] + 4) * 4 + 1, "き/E5 こ/D5 え/C5 る/E5/1.5", shift=3)                      # 無線のきみ
duet("v2", "無線", 6, 8, -1, most=True); duet("v2", "サビ1", 8, 16, -1, most=True); duet("v2", "鼓動", 4, 8, -1, most=True); duet("v2", "サビ2", 0, 16, -1, most=True); duet("v2", "一段め", 0, 12, -1, most=True); duet("v2", "二段め", 0, 8, -1, most=True)
duet("v2", "三段め", 0, 16, -1, most=True); duet("v3", "二段め", 0, 8, 1, hi=N("B5"), most=True); duet("v3", "三段め", 0, 16, 1, hi=N("C6"), most=True)

# ================= 伴奏 =================
SPEC.update({"tick": ["秒針", "kfbDigiMallet", "lead", 0.1, 0, SP, "tick-keys", (-0.4,)], "tock": ["秒針（もう半分）", "kfbDigiMallet", "lead", 0.1, 0, SP, "tick-keys", (0.4,)],
             "up": ["昇る線", "kfbDxCrystal", "lead", 0.1, 0, SP, "crystal-keys", (0.28,)], "organ": ["ベルのような、のばす和音", "kfbKawaiiBellPad", "lead", 0.08, 0, SP, "bell-pad", (-0.4, 0.4, -0.12, 0.12)]})
SPEC["jump"][7] = (-0.08,)
def nt(h, tok, base): return tone_of(h, tok.replace("8", "7").replace("1", "3") if "maj" in CNH[h] else tok, base)      # のばす音: 長7度の和音では、根音を弾かない
def chord_at(t): return next((pc_chord(CELL[int((t - a) // 3)][0])[1] for a in (12, ZERO - 30) if a <= t < a + 30), PCH[int(t // 2)][1])      # その拍で鳴っている和音（秒読みの句の中では、3拍ごとの和音）
def dj(b, s, base=60):
    """deg と同じ。長7度の和音では、オクターブの根音（8）のかわりに長7度（7）を使う（右手の長7度と、半音＋1オクターブでぶつからないように）"""
    return deg(b, " ".join(c.replace("8", "7") if "maj" in CNH[hi_(b, i)] else c for i, c in enumerate(s.split())), base)
# ---------- 秒読みの句: 3拍（1秒）のまとまりが10こ。上の線は1つずつ下り、昇る線と、6つめで出会う ----------
CELL = [("Am7", "E6", "A4"), ("E7/G#", "D6", "B4"), ("C/G", "C6", "C5"), ("D6/F#", "B5", "D5"), ("Fmaj7", "A5", "E5"), ("C/E", "G5", "G5"), ("Dm7", "F5", "A5"), ("Am7/C", "E5", "C6"), ("Bm7b5", "D5", "D6"), ("E7#5", "C5", "E6")]
def under(top, pcs, n=2):
    """top の下に、和音の音を n 個（3〜7半音ずつはなして）"""
    out = [top]
    while len(out) <= n: out.append(next(p for p in range(out[-1] - 3, out[-1] - 9, -1) if p % 12 in pcs))
    return sorted(out)
def cells10(t0, v=0, jump_=lambda i: True, up_=lambda i: True, pno=lambda i: 2, bass_=lambda i: 2, pad_=lambda i: True, grow=0):
    for i, (c, T, U) in enumerate(CELL):
        t = t0 + 3 * i; r, pcs, bp = pc_chord(c); T = N(T); U = N(U); w = v + grow * i; lo = T - 12; lad = [p for p in range(lo + 1, T) if p % 12 in pcs and (p - U) % 12 not in (1, 11)]
        if jump_(i):
            for s, d, p, a in ((0, .75, T, 114), (.75, .75, lo, 84), (1.5, .5, max(lad), 98), (2.0, .5, lo, 80), (2.5, .5, min(lad), 92)): ev("jump", t + s, d, p, a + w + jit(t + s, p, 3), ">" if s == 0 else "")
        if up_(i): ev("up", t, 2.9, U, 92 + w, ">"); ev("up", t + 1.5, 1.4, U - 12, 70 + w)
        if pno(i):
            ps = under(U, pcs)
            for s, d, a in ((0, 1.2, 92), (1.5, .45, 80), (2.0, .3, 72), (2.5, .45, 84))[:1 if pno(i) == 1 else 4]: kR(t + s, d if pno(i) > 1 else 2.8, ps if s in (0, 1.5) else ps[-1:], a + w, ">" if pno(i) == 1 else "'", g=0.7)
            q = 36 + (bp - 36) % 12; kL(t, 2.8, [q, q + 12] if q + 12 < 58 else [q], 88 + w, ">")
        if bass_(i):
            q = 28 + (bp - 28) % 12
            for s, d, a in ((0, 1.4, 104), (1.5, .45, 90), (2.0, .45, 84), (2.5, .45, 94))[:1 if bass_(i) == 1 else 4]: ev("bass", t + s, d if bass_(i) > 1 else 2.8, q + (12 if s == 2.0 else 0), a + w)
        if pad_(i):
            for p in under(U if U < N("C#5") else U - 12, pcs): ev("wide", t, 2.95, p, 52 + w + i * 2)
b = B0["前奏"]; KV.clear(); GL[0] = 0.9
kL(0, 7.5, [N("A1"), N("A2"), N("E2")], 100, ">"); ev("bass", 0, 6, N("A1"), 96, ">"); pad(b, 46, 4.0, mk="<", role="wide"); pad(b + 1, 48, 4.0, role="wide"); pad(b + 2, 50, 4.0, role="wide", mk=">")
for t, ns in ((6, "E5 A5 B5"), (9, "E5 A5 B5 E6")): [ev("jump", t + 1.5 + 0.5 * (i - (1 if len(ns.split()) > 3 else 0)), .5, N(n), 74 + i * 6) for i, n in enumerate(ns.split())]      # 秒針のあとに、跳ぶシンセが、そっと上がってくる
cells10(12, 0, up_=lambda i: i >= 2, pno=lambda i: 1 if i < 3 else 2, bass_=lambda i: 0 if i < 3 else 1 if i < 5 else 2, pad_=lambda i: i >= 3, grow=1)
for i, (k, s, h) in enumerate((("", "", ""), ("X...............", "", "x...x...x...x..."), ("X.......X.......", "", "x...x...x...x..."), ("X...X...X...X...", "", "x.x.x.x.x.x.x.x."), ("X...X...X...X...", "....X.......X...", "x.x.x.x.x.x.x.x."), ("X...X...X...X.X.", "....X..o....X..o", "x.x.x.x.x.x.x.x."), ("X...X.X.X...X.X.", "....X..o.o..X.xX", "x.x.x.x.x.x.x.x."), ("..X.X.X.........", "..X.X.X.........", ""))): dr(b + 3 + i, k=k, s=s, h=h)
# ---------- 昇る句（前奏の後半）: ベースが ファ・ファ♯・ソ・ソ♯・ラ と上がる。サビの足もとの予告 ----------
HK = ["A5 - - G5 - - A5 - C6 - - A5 - - G5 -", "A5 - - E5 - - A5 - C6 - - B5 - - A5 -", "G5 - - E5 - - G5 - C6 - - D6 - - E6 -", "D6 - - B5 - - G#5 - B5 - - D6 - - E6 -", "C6 - - - E6 - . . A5 . . . . . . ."]
RUN = ["1 . . 5 . . 8 . 3' . . 5' . . 8' .", "1 . . 3 . . 5 . 8 . . 3' . . 5' .", "1 . . 5 . . 8 . 3' . . 5' . . 8' .", "3 . . 5 . . 8 . 3' . . 5' . . 8' .", "8' . 5' . 3' . 8 . 1 . . . . . . ."]
for i in range(5):
    x = b + 11 + i; last = i == 4
    for k_, L_, ns in cells(HK[i], x): p = N(ns[0]); ev("gR", x * 4 + k_ * .25, L_ * .25, p, 104 if k_ in (0, 3, 6, 8, 11, 14) else 88); ev("pR", x * 4 + k_ * .25, L_ * .25, p, 100); ev("pR", x * 4 + k_ * .25, L_ * .25, p - 12, 82)
    play("jump", x, deg(x, RUN[i], 57), 92, head=(0, 6, 8, 14)); bs(x, "R.r.R.rRR.r.R.ra" if not last else "R.....R.R.......", 104); left(x, "R--5--8-R--5--8-" if not last else "R-----8-R.......", 90, lo=36, oct_=True); pad(x, 58, 4.0 if not last else 2.0, role="organ", mk="auto", table=ORG); pad(x, 54, 4.0 if not last else 2.0, role="wide", up=12, lo=54, hi=72)
    dr(x, k=("X..X..X.X..X..X.", "X..X..X.X..X..X.", "X..X..X.X..X..X.", "X..X..X.X..X..X.", "X.....X.X.......")[i], s=("....X.......X...", "....X..o....X..o", "....X.......X...", "....X..o.xx.XxXX", "....X.....X.....")[i], h="x.x.x.x.x.x.x.x." if not last else "", c="X..............." if i in (0,) else "")
# ---------- Aメロ: 半分の速さのドラム。ぼやけたプラックが、3拍の輪（秒針の仲間）で、4拍子の上をずれながら回る ----------
RING = [1, 0, 2, 0, 3, 0]                                                                                        # 3拍＝8分が6つ: 低・高・低・高…（番号は和音の音の階段）
def clock(b0, n, v=72, lo=57, hi=76, role="hazy", dbl=False):
    for k_ in range(n * 8):
        t = b0 * 4 + k_ * 0.5; h = hi_(int(t // 4), int((t % 4) * 4)); lad = [p for p in range(lo, hi + 1) if p % 12 in allow(h, PADS)]; j = int(round(t * 2)) % 6
        p = lad[min(len(lad) - 1, (0, 3, 1, 4, 2, 3)[j])]; ev(role, t, 0.5, p, v + (14 if j == 0 else 0) + jit(t, p, 3))
        if dbl and j in (0, 3): ev(role, t, 0.5, p + 12, v - 8)
VC = ["X-----..........", "........x--x--..", "X-----..........", "....x--x--......"]; VB = ["R-----------..5.", "R-------..r-..a.", "R-----------..5.", "R-------..r-8-a."]
VK = ["X.........X.....", "X.....X...X.....", "X.........X..X..", "X.....X...X..X.."]
def verse(b, n, lv=0):
    KV.clear(); GL[0] = 0.0 if not lv else 0.55
    clock(b, n, 66 + lv * 6, dbl=bool(lv))
    for i in range(n):
        x = b + i; end = i == n - 1
        comp(x, VC[i % 4] if not end else "X-------X---X-..", 3, 72 + i // 2 + lv * 5, 57, 74, line=(0, 1, 0, 2)); bs(x, VB[i % 4] if not end else "R-------R---R-a.", 88 + i // 2 + lv * 4)
        left(x, ("R-------5---8---", "R-------8---5---")[i % 2] if not end else "R-------R---R-..", 74 + i // 3 + lv * 4, lo=38)
        if i % 2 == 0 and i >= 8 or lv: pad(x, 44 + i + lv * 4, 4.0, mk="auto", role="organ", table=ORG)
        if i % 4 == 0 and (i >= 4 or lv): ev("fall", x * 4, 3.9, tone_of(2 * x, "1", 57), 60 + lv * 4); ev("fall", x * 4, 3.9, tone_of(2 * x, "5", 57), 56 + lv * 4)
        if end: dr(x, k="X.......X...X...", s="........X.....xX", h="x...x...x...x...")
        elif i < 2 and not lv: dr(x, k="X...............", h="x.......x.......")
        else: dr(x, k=VK[i % 4], s=("........X.......", "........X......o", "........X.......", "........X..o...o")[i % 4], h=("x...x...x...x...", "x.x.x.x.x.x.x.x.")[i >= 8 or lv], c="X..............." if lv and i == 0 else "")
        if i in ((3, 7, 11) if not lv else (1, 3, 7)): s1(x, "R", "riff", (6, 10, 14, 18)[(i // 4) % 4], 0.62, lo=60, hi=84, tidy=True)                       # 歌のすきまに、曲1の右手
verse(B0["数を読む"], 16)
# ---------- 無線: ベースが半音ずつ下がる和音。4つ打ちのキックが、鼓動になる ----------
def pre(b, lv=0):
    KV.clear(); GL[0] = 0.85
    for i in range(8):
        x = b + i
        comp(x, ("X--x--x-X--x--x-", "X--x--x-X--x--..", "X--x--x-X--x--x-", "X--x--x-X--x--..", "X--X--X-X--X--X-", "X--X--X-X--X--X-", "X-X-X-X-X-X-X-X-", "X-----X-X---....")[i], 3 if i < 7 else 4, 80 + i * 2 + lv * 3, 57, 77, line=((0, 1, 2), (0, 2, 1))[i % 2])
        left(x, "R---5---8---5---" if not split(x) else "R-----R-R---....", 80 + i * 2, lo=36, oct_=i >= 4); bs(x, ("R-..r.r.R-..r.a.", "R-..r.r.R-..r.a.", "R-..r.r.R-..r.a.", "R-..r.r.R-..r.a.", "R.r.R.r.R.r.R.a.", "R.r.R.r.R.r.R.a.", "RrR.RrR.RrR.RrR.", "R-----R-R---....")[i], 92 + i * 2 + lv * 2)
        pad(x, 50 + i * 3 + lv * 3, 4.0 if i < 7 else 3.0, mk="auto", role="organ", table=ORG)
        if i >= 4: pad(x, 44 + i * 3, 4.0 if i < 7 else 3.0, role="wide", up=12, lo=54, hi=72, mk="<" if i == 4 else "")
        if i in (1, 3): jump(x, deg(x, (". . . . . . . . . . . . 5 . 8 3'", ". . . . . . . . . . . . 3 . 8 5'")[i // 2], 60), v=-8)
        if lv: s1(x, "L", "left", 5 + i, 0.7, lo=40, hi=64, root=True, tidy=True) if i < 7 else None
        dr(x, k="X...X...X...X..." if i < 6 else ("X...X...X.X.X.X.", "X.....X.X.......")[i - 6], s=("", "", "", "............o.x.", "....X.......X...", "....X..o....X..o", "x.x.X.x.x.x.XxXX", "X.....X.X.......")[i] if not lv else ("....X.......X...", "....X..o....X...", "....X.......X..o", "....X..o....X.x.", "....X..o....X..o", "....X..o....X.oo", "x.x.X.x.x.xxXxXX", "X.....X.X.......")[i], h="x.x.x.x.x.x.x.x." if i < 6 else "")
pre(B0["無線"])
# ---------- サビ: ベースは半音ずつ上がる。右手は8分で押し、4小節ごとに、跳ぶシンセが かけ上がる ----------
CP = ["X.x.X.x.X.x.X.x.", "X.x.X.xXX.x.X.x.", "X.x.X.x.X.x.X.x.", "X.x.X.xX.X.xX.X."]; CK = ["X.....X.X.......", "X..X..X.X.....X.", "X.....X.X..X....", "X..X..X.X.X....."]
def sabi_bg(b, n=16, lv=0, v=88, drums=True, ld=None):
    for i in range(n):
        x = b + i; q = i % 8; w = lv * 4
        comp(x, CP[i % 4] if not split(x) else "X.x.X.x.X.X.X.X.", 3 if lv < 2 else 4, v + w, 59, 80, line=((0, 0, 1, 0, 2, 0, 1, 0), (0, 1, 0, 2, 0, 1, 0, 2))[i % 2])
        bs(x, ("R.r.R.r.R.r.R.r.", "R.r.R.rRR.r.R.r.", "R.r.R.r.R.r.R.r.", "R.r.R.rR.R.rR.a.")[i % 4], 100 + lv * 2); left(x, ("R---5---8---5---", "R---5---8---t---")[i % 2] if not split(x) else "R---5---R---5-a-", 84 + w, lo=36, oct_=lv >= 1)
        pad(x, 54 + w, 4.0, mk="auto", role="organ", lo=55, hi=77, table=ORG); pad(x, 50 + lv * 5, 4.0, role="wide", up=12, lo=54, hi=72, mk=("", "<", "", ">")[i % 4])
        s1(x, "L", "left", (5, 6, 7, 8, 21, 22, 23, 24)[q], 0.7 + lv * 0.05, lo=40, hi=64, root=True, tidy=True)
        if i % 4 == 1: play("jump", x, dj(x, ". . . . . . . . . . . . . . 5 8", 60), 84)
        if i % 4 == 3 and i % 8 != 7: play("jump", x, dj(x, (". . . . . . . . 1 5 8 3' 5' 8' 5' 3'", ". . . . . . . . 3 5 8 3' 5' 3' 8 5")[lv % 2], 60), 92)
        if lv and i % 2 == 0: ev("up", x * 4, 3.8, tone_of(2 * x, ("5'", "3'", "8'", "5'")[(i // 2) % 4], 60), 76 + lv * 4, ">")
        if drums: dr(x, k=CK[i % 4] if lv < 2 else "X.X...X.X.X...X.", s=("....X.......X...", "....X..o....X...", "....X.......X..o", "....X..o....X.x.")[i % 4] if q != 7 else "....X..x.xx.XxXX", h=("X.x.X.x.X.x.X.x.", "XxX.XxX.XxX.XxX.")[lv == 1], c="X..............." if q == 0 or (lv >= 2 and q == 4) else "")
b = B0["サビ1"]; KV.clear(); GL[0] = 0.92; sabi_bg(b, 16, 0, 88)
# ---------- 間奏: 秒読みの句が、4拍子にのび、ひと回り。下りる線は跳ぶシンセ、昇る線はピアノの和音の上 ----------
def inter(b, lv=0):
    KV.clear(); GL[0] = 1.0
    for i, (c, T, U) in enumerate(CELL[:8]):
        x = b + i; T = N(T); r, pcs, bp = PCH[2 * x]; lo = T - 12; lad = [p for p in range(lo + 1, T) if p % 12 in pcs and (p - N(U)) % 12 not in (1, 11)]
        if i < 7:
            for s, d, p, a in ((0, .75, T, 116), (.75, .75, lo, 88), (1.5, .5, max(lad), 102), (2.0, .75, lo, 88), (2.75, .75, max(lad), 98), (3.5, .5, min(lad), 92)): ev("jump", x * 4 + s, d, p, a, ">" if s == 0 else "")
            ps = under(N(U), pcs);
            for s, d, a in ((0, 1.4, 96), (1.5, .45, 86), (2.0, .7, 90), (2.75, .7, 84), (3.5, .4, 88)): kR(x * 4 + s, d, ps if s in (0, 2.0) else ps[-2:], a, "'" if s else ">", g=0.9)
            ev("up", x * 4, 3.9, N(U), 90 + i * 2, ">")
        else: comp(x, "X--X--X-X-X-....", 4, 98, 60, 82, line=(0, 1, 2, 1, 2)); play("jump", x, deg(x, "8' . . 5' . . 3' . 8 . 5 . . . . .", 60), 104)
        left(x, "R--5--8-R--5--8-" if i < 7 else "R--5--8-R-R-....", 88, lo=36, oct_=True); bs(x, "R..R..R.r.R.r.a." if i < 7 else "R..R..R.R.R.....", 104); pad(x, 58, 4.0 if i < 7 else 2.6, mk="auto", role="organ", table=ORG); pad(x, 54, 4.0 if i < 7 else 2.6, role="wide", up=12, lo=54, hi=72)
        dr(x, k=("X..X..X.X.....X.", "X..X..X.X..X....", "X..X..X.X.....X.", "X..X..X.X..X..X.")[i % 4] if i < 7 else "X..X..X.X.X.....", s=("....X.......X...", "....X..o....X..o")[i % 2] if i < 7 else "....X..x.xX.....", h="x.x.x.x.x.x.x.x." if i < 7 else "", c="X..............." if i in (0, 4) else "")
inter(B0["間奏"])
verse(B0["紙の翼"], 12, 1)
for i, (a, z) in enumerate(((1, 2), (3, 4), (6, 7.5))):                                                          # 風よし・雲よし・波もよし: 「よし」のたびに、全員で1つ打つ
    t = (B0["紙の翼"] + 8) * 4 + (1, 4, 7)[i]; h = int(t // 2); kR(t, 0.4, kv(h, 4, 58, 78, mem="ok"), 104, "'", g=1.0); ev("bass", t, 0.45, base_of(h, 28), 108); GRID["snare"][int(t * 4)] = "X"; GRID["kick"][int(t * 4)] = "X"
pre(B0["鼓動"], 1)
b = B0["サビ2"]; KV.clear(); GL[0] = 0.95; sabi_bg(b, 16, 1, 90)
# ---------- 夜の海: 発射台の灯り。ピアノが低い所から、大きく波うつ。跳ぶシンセは、3拍の句のまま ----------
b = B0["夜の海"]; KV.clear(); GL[0] = 0.8
SEA = ["1 5 8 3' 5' 8' 5' 3' 8 5 8 3' 5' 3' 8 5", "1 5 8 9' 5' 3' 8 5 3 5 8 3' 5' 8' 5' 3'"]
for i in range(8):
    x = b + i
    if i < 6:
        for k_, tk in enumerate(SEA[i % 2].split()):
            if k_ % 2 == 0 or i >= 4: p = tone_of(hi_(x, k_), tk.replace("9'", "9"), 46); (kL if p < 60 else kR)(x * 4 + k_ * .25, 0.5 if k_ % 4 else 0.9, [p], 96 - (0 if k_ % 8 == 0 else 14) + i * 2)
        for k_ in range(0, 16, 6): ev("jump", x * 4 + k_ * .25, .75, tone_of(hi_(x, k_), ("8'", "5'", "3'")[k_ // 6], 60), 104 - k_); ev("jump", x * 4 + k_ * .25 + .75, .5, tone_of(hi_(x, k_), ("8", "5", "3")[k_ // 6], 60), 82) if k_ < 12 else None
        bs(x, ("R-----R-R-----R-", "R-----R-R---R-a-")[i % 2], 98 + i); dr(x, k=("X.....X.X.......", "X.....X...X.....")[i % 2], s=("....X.......X...", "....X..o....X..o")[i % 2], h="x.x.x.x.x.x.x.x.", c="X..............." if i == 0 else "")
    else:
        comp(x, ("X--X--X-X--X--X-", "X---X---X-......")[i - 6], 4, 96 if i == 6 else 88, 58, 80, line=(0, 1, 2, 3, 2, 1)); left(x, ("R--5--8-R--5--8-", "R---R---R-......")[i - 6], 90, lo=36, oct_=True); bs(x, ("R..R..R.R..R..R.", "R---R---R-......")[i - 6], 102)
        dr(x, k=("X..X..X.X..X..X.", "X...X...X.......")[i - 6], s=("....X..o....X.xX", "....X...X.......")[i - 6], h="x.x.x.x.x.x.x.x." if i == 6 else "")
    pad(x, 58 if i < 7 else 52, 4.0 if i < 7 else 2.4, mk="auto" if i < 7 else ">", role="organ", table=ORG); pad(x, 54, 4.0 if i < 7 else 2.4, role="wide", up=12, lo=54, hi=72)
# ---------- ゆび: 時計だけが進む。ピアノは1つの音。ベースはラのまま動かない ----------
b = B0["ゆび"]; KV.clear(); GL[0] = 0.4
for i in range(12):
    x = b + i
    if i % 2 == 0: kR(x * 4, 7.6 if i < 10 else 3.8, kv(2 * x, 3, 55, 72), 66 + i, ">", roll=0.06); kL(x * 4, 7.6 if i < 10 else 3.8, [base_of(2 * x, 33), base_of(2 * x, 33) + 12], 70 + i, ">")
    if i == 11: kR(x * 4, 3.8, kv(2 * x, 3, 55, 74), 80, ">", roll=0.06); kL(x * 4, 3.8, [N("E2"), N("E3")], 80, ">")
    if i >= 4: pad(x, 44 + i * 2, 4.0, mk="auto", role="organ", table=ORG)
    if i % 2 == 0: [ev("fall", x * 4, 7.8 if i < 10 else 3.8, tone_of(2 * x, k_, 57), v_) for k_, v_ in (("3" if "maj" in CNH[2 * x] else "1", 58), ("5", 54))]
    if i >= 6: bs(x, "R---------------" if i % 2 == 0 or i == 11 else "R-----------5---", 78 + i)
    if i in (1, 3): ev("up", x * 4 + 2.5, 1.4, N(("E5", "C5")[i // 2]), 74, ">"); ev("up", x * 4 + 3.0, 1.0, N(("B5", "A5")[i // 2]), 66, ">")
    if i >= 8: dr(x, k="X...............", h="x...x...x...x..." if i >= 10 else "")
# ---------- 確認: 「よし」のたびに、全員が1つ打つ。「こころは」のあとだけ、だれも打たない ----------
b = B0["確認"]; KV.clear(); GL[0] = 1.0
for i in range(3):
    x = b + i; comp(x, ("X--x--x-X--x--x-", "X--x--x-X--x--x-", "X-X-X-X-X-..X...")[i], 3 + (i == 2), 82 + i * 5, 57, 78, line=(0, 1, 2)); left(x, ("R---5---8---5---", "R---5---8---5---", "R-R-R-R-R-..R...")[i], 82 + i * 4, lo=36, oct_=i == 2); bs(x, ("R-..r.r.R-..r.a.", "R-..r.r.R-..r.a.", "R.R.R.R.R...R...")[i], 94 + i * 3)
    pad(x, 56 + i * 4, 4.0, mk="<", role="organ", table=ORG); pad(x, 50 + i * 5, 4.0, role="wide", up=12, lo=54, hi=72); dr(x, k=("X...X...X...X...", "X...X...X...X...", "X.X.X.X.X...X...")[i], s=("....X.......X...", "....X..o....X.oo", "X.X.X.X.X...X...")[i], h="x.x.x.x.x.x.x.x." if i < 2 else "")
for i in range(3, 7):
    x = b + i; kR(x * 4, 0.3, kv(2 * x, 3, 57, 76), 70, "'", g=0.6); ev("bass", x * 4, 1.6, base_of(2 * x, 28), 84); pad(x, 48 + i * 2, 4.0 if i < 6 else 3.0, role="organ", table=ORG, mk="" if i < 6 else ">")
    if i < 6: kR(x * 4 + 2, 0.7, kv(2 * x + 1, 4, 60, 81, mem="ok"), 110, ">", g=1.0); kL(x * 4 + 2, 0.7, [base_of(2 * x + 1, 36), base_of(2 * x + 1, 36) + 12], 106); ev("bass", x * 4 + 2, 0.7, base_of(2 * x + 1, 28), 112); dr(x, k="X.......X.......", s="........X......."); ev("jump", x * 4 + 3, .5, tone_of(2 * x + 1, "8'", 60), 92); ev("jump", x * 4 + 3.5, .5, tone_of(2 * x + 1, "8", 60), 78)
    else: dr(x, k="X...............")
# ---------- 秒読み: 前奏の句が帰ってくる。1つ数えるたびに、楽器が1つ増える。「いち」のあと、全部止まる ----------
b = B0["秒読み"]; KV.clear(); GL[0] = 1.0; kR(b * 4, 1.8, [N("G#4"), N("D5"), N("E5")], 64, ">", roll=0.08, g=0.0)
cells10(ZERO - 30, 0, jump_=lambda i: i >= 2, up_=lambda i: i >= 1, pno=lambda i: 1 if i < 4 else 2, bass_=lambda i: 1 if i < 3 else 2, pad_=lambda i: i >= 2, grow=1)
cut("jump", ZERO / 4 - 0.5, ZERO / 4); cut("pR", ZERO / 4 - 0.55, ZERO / 4); cut("gR", ZERO / 4 - 0.55, ZERO / 4); cut("bass", ZERO / 4 - 0.55, ZERO / 4)
for r in ("up", "wide", "pL", "pR", "gR", "bass", "jump"): ROLES[r] = [(t, min(d, max(0.2, ZERO - 2.4 - t)), p, v, mk) if ZERO - 3.01 <= t < ZERO else (t, d, p, v, mk) for t, d, p, v, mk in ROLES[r]]
for i, (k, s, h) in enumerate((("........X.......", "", ""), ("X.......X.......", "", ""), ("X...X...X...X...", "", "x...x...x...x..."), ("X...X...X...X...", "", "x.x.x.x.x.x.x.x."), ("X...X...X...X...", "............x.x.", "x.x.x.x.x.x.x.x."), ("X.X.X.X.X.X.X.X.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.x."), ("X.X.X.X.X.X.X.X.", "xxxxxxxxXxXxXxXx", ""), ("XXXXX...........", "XXXXX...........", ""))): dr(b + i, k=k, s=s, h=h)
# ---------- 発射: 一段め（半音上）→ 二段め（もう半音上）→ 三段め（もう半音上・倍に広がる） ----------
b = B0["一段め"]; KV.clear(); GL[0] = 1.0; sabi_bg(b, 12, 2, 90)
b = B0["二段め"]; KV.clear(); sabi_bg(b, 8, 2, 92); [play("jump2", b + i, deg(b + i, "1 . 5 . 8 . 3' . 5' . 8' . 5' . 3' .", 60), 76) for i in range(8)]
b = B0["三段め"]; KV.clear()
for i in range(16):
    x = b + i; last = i == 15
    comp(x, ("X-----x-X---x---", "X---x---X-----x-")[i % 2] if not last else "X---------------", 4, 98, 60, 82, line=(0, 1, 2, 1) if i not in (10, 11) else (0,), top=N("F5") if i in (10, 11) else None); left(x, ("R-------5---8---", "R---8---5---8---")[i % 2] if not last else "R---------------", 94, lo=36, oct_=True); bs(x, ("R-----R-R---5---", "R-----R-R---R-a-")[i % 2] if not last else "R---------------", 106)
    pad(x, 62, 4.0, mk="auto", role="organ", lo=55, hi=79, table=ORG); pad(x, 60, 4.0, role="wide", up=12, lo=54, hi=74)
    if not last: play("jump", x, dj(x, ("8 . 5' . 3' . 8' . 5' . 3' . 8 . 5' .", "3' . 8' . 5' . 3' . 8 . 5' . 3' . 5 .")[i % 2] if i != 11 else "8 . 5' . 8 . 8' . 5' . 8 . 8 . 5' .", 60), 86); s1(x, "L", "left", (13, 14, 15, 16)[i % 4], 0.8, lo=40, hi=64, root=True, tidy=True)
    if i % 2 == 0: ev("up", x * 4, 7.6, tone_of(2 * x, ("5'", "8'", "5'", "3'")[(i // 2) % 4], 60), 92, ">")
    dr(x, k=("X.........X.....", "X.....X...X...X.", "X.........X..X..", "X.....X...X.X.X.")[i % 4] if not last else "X...............", s=("........X.......", "........X......o", "........X.......", "........X...xxXX")[i % 4] if not last else "", h=("X...X...X...X...", "X.x.X.x.X.x.X.x.")[i >= 8] if not last else "", c="X..............." if i % 4 == 0 or last else "")
# ---------- 無重力: ドラムもベースも消える。落ちるパッドと、ぼやけたプラックと、昇る線だけ ----------
b = B0["無重力"]; KV.clear(); GL[0] = 0.7
for i in range(16):
    x = b + i
    if i % 2 == 0:
        ev("fall", x * 4, 7.8, nt(2 * x, "1", 57), 64); ev("fall", x * 4, 7.8, tone_of(2 * x, "5", 57), 60); pad(x, 50, 8.0 if not split(x) else 4.0, role="organ", table=ORG, mk="<" if i % 4 == 0 else ">")
        kR(x * 4, 7.4, kv(2 * x, 3, 60, 79), 68, ">", roll=0.08, pn=0.9); ev("up", x * 4 + 3, 4.5, nt(2 * x, ("8'", "5'", "3'", "5'", "8'", "5'", "3'", "8'")[i // 2], 60), 78, ">")
        if i >= 8: kL(x * 4, 7.4, [base_of(2 * x, 36), base_of(2 * x, 36) + 12], 66, ">")
    for k_ in range(0, 16, 6): t = x * 4 + k_ * .25; ev("hazy", t, 1.2, nt(hi_(x, k_), ("8", "5'", "3'")[(k_ // 6 + i) % 3], 60), 74 - (k_ // 6) * 6)
    if i >= 12: bs(x, "R---------------", 76 + (i - 12) * 3)
# ---------- 数えなおす: 秒針が、もう1回動きだす。昇る線を、1つずつ ----------
b = B0["数えなおす"]; KV.clear()
for i in (0, 2): x = b + i; kR(x * 4, 7.6, kv(2 * x, 4, 58, 77), 74, ">", roll=0.07); kL(x * 4, 7.6, [base_of(2 * x, 36), base_of(2 * x, 36) + 12], 72, ">"); bs(x, "R---------------", 76); pad(x, 50, 8.0, role="organ", table=ORG, mk=">")
x = b + 4; kR(x * 4 + 2, 5.5, [N(n) + 3 for n in ("G4", "C5", "D5", "E5")], 78, ">", roll=0.09, g=0.8); kL(x * 4 + 2, 5.6, [N("C2") + 3, N("G2") + 3, N("C3") + 3], 74, ">"); ev("bass", x * 4 + 2, 5.5, N("C2") + 3, 74, ">")
for j, n in enumerate(("B4", "D5", "E5", "G5", "A5", "C6", "D6")): ev("up", 750 + 3 * j, 2.8, N(n) + 3, 86 - j * 3, ">")          # 昇る線: 1つ数えるたびに、1つ上へ
# ---------- 秒針: ほんものの1秒（3拍）。ゼロで消えて、数えなおすところで、また動きだす ----------
TK = {"前奏": 104, "数を読む": 74, "無線": 64, "サビ1": 58, "間奏": 62, "紙の翼": 72, "鼓動": 64, "サビ2": 58, "夜の海": 66, "ゆび": 92, "確認": 90, "秒読み": 108}
for k_ in range(0, ZERO // 3): t = 3 * k_; w = TK[where(t // 4)[0]] + (10 if t == 42 else 0); ev("tick" if k_ % 2 == 0 else "tock", t, 0.25, next(q for q in map(N, ("E6", "D6", "C6", "G6", "F6", "A6") if k_ % 2 == 0 else ("B5", "A5", "C6", "G5", "D6", "F5")) if "9" in CNH[int(t // 2)] and "maj" not in CNH[int(t // 2)] and q % 12 in PCH[int(t // 2)][1] or not any((q - c) % 12 in (1, 11) for c in chord_at(t))), w)
for k_ in range(7): ev("tick" if k_ % 2 == 0 else "tock", 750 + 3 * k_, 0.25, (N("G6") if k_ % 2 == 0 else N("A#5")), 96 - k_ * 5)

# ================= 左右のギター（発射のあとだけ。別の JSON に書き出して、ステムとして足す） =================
def guitars(path):
    """左右のギターを2枚重ねる: ①歪ませない音で8分のかき鳴らし（gclean） ②軽く歪ませて、のばす和音（ghold）。三段めは、半分の速さの大きなかき鳴らし。
    はじめは、左右の歪みの壁（running-wall）を8分で鳴らしたが、全体がにごって、この場面の点が 8.06（ギターなし）→ 7.38 に下がった。8通りを試して、この重ね方なら 8.14（ギターは前より 5dB 大きいのに）"""
    import gtr2_lib as G2
    b0 = B0["一段め"]; nb = LEN["一段め"] + LEN["二段め"] + LEN["三段め"]; tot = nb + 1
    class S: bpm = BPM; nb = tot; bar_beat = staticmethod(lambda b_: b_ * 4.0)
    class T:
        def __init__(self, role, pan, **k): self.role, self.pan, self.k, self.ev = role, pan, k, []
    base = dict(powerChord=False, sustain=1.7, release=0.5, chorus=0, humanPitch=0, noScoop=True, double=False); parts = []
    s_ = lambda c: c.split("|")[0].split("/")[0].replace("maj7", "").replace("m7b5", "m").replace("add9", "").replace("7sus4", "sus4").replace("m9", "m").replace("m7", "m").replace("m6", "m").replace("E7", "E").rstrip("7")
    PAT = ["D-d-D-d-D-d-D-d-", "D-d-d-D-d-d-D-d-", "D-d-D-d-D-d-D-d-", "D-d-d-D-d-D-d-D-"]; WIDE = ["D-----d-D---d-d-", "D---d-d-D-----d-", "D-----d-D---d-d-", "D---d-d-D---D-d-"]
    LAYERS = [("gclean", dict(amp="clean", fx=[{"type": "eq", "low": -3, "mid": 0, "midHz": 350, "high": 2}]), {}, 21), ("ghold", dict(amp="namJVM2", ampDrive=0.35, ampCabIr="dd-v30-2x12-mix-balanced", fx=[{"type": "eq", "low": -4, "mid": -2, "midHz": 350, "high": 0}]), dict(ampCabIr="jd-greenback-4x12-02"), 31)]
    for stem, k, kr, seed in LAYERS:
        GLt = [T(f"{stem} 左{i + 1}弦め", -0.95, **base, **k) for i in range(6)]; GRt = [T(f"{stem} 右{i + 1}弦め", 0.95, **base, **{**k, **kr}) for i in range(6)]; A, B_ = G2.Strummer(GLt, S, seed), G2.Strummer(GRt, S, seed + 1); pv = None
        for i in range(nb):
            n_, q, *_ = where(b0 + i); c = s_(CN[b0 + i]); lo = G2.low_shape(c); pv = G2.triad(c, pv, top_lo=60, top_hi=68); wide = n_ == "三段め"
            if stem == "ghold": p1 = p2 = "D---------------" if not (wide and q % 2 == 1) else "----------------"
            else: p1, p2 = (WIDE[q % 4], WIDE[(q + 1) % 4]) if wide else (PAT[i % 4], PAT[(i + 1) % 4])
            if wide and q == LEN["三段め"] - 1 and stem == "gclean": p1 = p2 = "D---------------"
            A.bar(i, p1, lo, feel="down"); B_.bar(i, p2, pv, feel="down")
        A.end(nb); B_.end(nb); ps = []
        for t in GLt + GRt:
            if not t.ev: continue
            out = []; z = 0.0
            for a, d, tok in sorted(t.ev, key=lambda e: e[0]):
                nt_, rest_ = tok.split(":", 1); tail = rest_.lstrip("0123456789."); a = max(a, z); d = min(d, nb * 4 - a)
                if d <= 0.02: continue
                while a - z > 1e-4: g = min(16.0, a - z); out.append(f"R:{fmt(g)}"); z += g
                out.append(f"{nt_}:{fmt(d)}{tail}"); z = a + d
            while tot * 4 - z > 1e-4: g = min(16.0, tot * 4 - z); out.append(f"R:{fmt(g)}"); z += g
            ps.append(dict(role=t.role, instrument="distGuitar", stem=stem, notes=" ".join(out), volume=0.2, pan=t.pan, noRestrike=True, humanTiming=0, reverb=0, **t.k))
        js = dict(parts=ps, bpm=BPM, beats=4); A.velocity(js); B_.velocity(js); parts += ps
    json.dump(dict(title="リフトオフ（左右のギター）", bpm=BPM, beats=4, bars=tot, barsPerChord=1, repeats=1, autoAccompaniment=False, mixRules=2, instrumentCheck=False, diGuitar="emily", chords=" ".join(["C"] * tot), parts=parts), open(path, "w"), ensure_ascii=False); print("○ ギター", len(parts), "パート・", b0, "小節めから", tot, "小節")

def tune(x, mk):
    if x["scene"] == "秒読み": return "!" if x["i"] >= 1 and x["len"] >= 1 else "?"
    if x["scene"] in ("一段め", "三段め") and x["kana"] == "け": return "!~" if x["len"] >= 1.5 else "!"       # 「いけ」は強く
    return mk
neon_of(lambda n_, i, s, k: n_ in ("サビ1", "サビ2", "一段め", "二段め", "三段め", "無線", "鼓動", "無重力", "ゆび"))
cfg = dict(desc="仮（打ち上げの夜。秒読みをする係の「わたし」と、ロケットに乗る「きみ」。3分ちょうどでゼロ）", voice="clear", soft=("前奏", "数を読む", "ゆび", "無重力", "数えなおす"), plain=("前奏", "数を読む", "紙の翼", "確認", "秒読み", "数えなおす"), leap=("無線", "鼓動"),
           vib={"前奏": 0, "数を読む": 6, "紙の翼": 6, "pre": 14, "chorus": 20, "ゆび": 10, "確認": 0, "秒読み": 0, "無重力": 12, "intro": 0, "solo": 0, "数えなおす": 0}, tune=tune,
           dyn={"数を読む": -0.06, "無線": -0.02, "サビ1": 0.0, "紙の翼": -0.03, "鼓動": 0.0, "サビ2": 0.05, "ゆび": -0.12, "確認": 0.0, "秒読み": 0.0, "一段め": 0.12, "二段め": 0.12, "三段め": 0.14, "無重力": -0.08}, rise={"無線": 0.03, "鼓動": 0.03, "ゆび": 0.02},
           voices={"v2": (0.24, -0.3), "v3": (0.15, 0.34), "ann": (0.34, 0.45), "mem": (0.3, -0.35), "ki": (0.62, 0.25)}, keep=lambda s, k: where(int(s // 4))[0] in ("確認", "秒読み", "前奏", "数えなおす"),
           ride={"ゆび": 0.8, "無重力": 0.8},
           MIX={"*": {"数を読む": -0.8, "紙の翼": -1.0, "無線": -0.8, "鼓動": -0.8, "ゆび": 2.5, "三段め": 0.8, "無重力": 3.0, "数えなおす": 3.0}, "piano-piano-keys": {"サビ1": -1.0, "サビ2": -1.5, "一段め": -2.0, "二段め": -2.0, "三段め": -1.5}, "glass-keys": {"全部": 1.0}, "crystal-keys": {"全部": 2.0, "前奏": 3.0, "間奏": 3.0, "秒読み": 3.0}, "tick-keys": {"全部": 2.0, "前奏": 6.0, "ゆび": 5.0, "確認": 4.0, "秒読み": 4.0}, "distGuitar-gclean": {"全部": -2.0}, "distGuitar-ghold": {"全部": -2.4, "三段め": 2.0}, "bell-pad": {"全部": 3.0}, "wide-pad": {"全部": 6.0},
                "jump": {"全部": 5.0}, "left-keys": {"全部": 3.0}, "riff": {"全部": 2.0}, "hazy-keys": {"全部": 3.0}, "fall-pad": {"全部": 2.0}, "bass-kfbDxFmBass": {"全部": -0.5}, "top-bass": {"全部": 1.0}, "drums-break": {"全部": -7.0}, "drums": {"全部": 1.0}},
           bgm_ups=[["数を読む", 0, 16, 0.8], ["無線", 0, 8, 0.6], ["紙の翼", 0, 12, 0.8], ["鼓動", 0, 8, 0.6]], BARS={"前奏": [(0, 3, 5.0), (3, 5, 2.5)]},      # はじまりが小さすぎた（はじめの4秒が、本体より 9dB 小さい）
           STOP={"前奏": [(10.56, 10.985, -16.0, ("tick-keys",))], "無線": [(7.78, 7.985, -14.0)], "鼓動": [(7.78, 7.985, -14.0)], "秒読み": [(7.42, 7.985, -18.0)]},      # 前奏の「ゼロ」は、秒針1つだけ。最後の秒読みは、何も鳴らない
           EQ={"crystal-keys": [("hp", 220)], "tick-keys": [("hp", 300)], "bell-pad": [("hp", 180)]}, extra={f"distGuitar-{k}": (f"/tmp/vp25/stems/u17-50-liftoff-gtr/*{k}*.flac", 135) for k in ("gclean", "ghold")}, ghost=("前奏", "サビ1", "間奏", "サビ2", "夜の海", "一段め", "二段め", "三段め"))
if os.environ.get("GTR") == "1" and __name__ == "__main__": guitars(sys.argv[1])
else: K.main(cfg, __name__)
