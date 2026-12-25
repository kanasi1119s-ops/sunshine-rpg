#!/usr/bin/env python3
# U17-44「ラの音をください」（仮）— ボカロ・重音テト（2026-12-25）
# 人間「次も作りましょう。同じような系統でお願いいたしますー」（鍵盤荘、空室ありのあと）→ 曲を決める表を見せて、そのまま作った（新しい曲。前の2曲は変えていない）
#
# 物語: 七年ふたがとじたままのピアノを、調律しに行く人。「あの子が帰ってくるんです」と電話をもらって、坂の上の家へ。欠けた鉛筆、五円玉、そっぽを向いた三本の糸。
#   ほんとうは、ぴたりと合うのは「遠くはなれた同じ音」（オクターブ）だけで、ほかの音はみんな、少しずつゆずり合っている。七つのぼれば、またはじめの音。
#   七年ぶりの「ただいま」。いっしょに鳴らした2つの「ラ」が、少しずれて、ゆれる。ゆれるのは、ふたつあるしるし。このゆれだけは、なおさないでおく。
#   （「調律」「ピアノ」「ラの音」は歌詞に入れない。「ら」と歌う音は、ほんとうに全部ラの音＝A4。だから曲の高さは変えられない）
# 形: 一音8 フック8 坂の上12 サビ1 8 ふたの中12 五円玉4 サビ2 16 耳8 ひみつ14 ただいま8 十二13 ラスサビ24 のこり10 ＝145小節（130・約4分28秒・ニ長調）
#   くじ（tools/vt3/form_dice.py 種20261225 --skeleton）の「和音を1回鳴らしてすぐ歌」「サビ（半分の速さ）→ 歌なしのフック → 語り → サビ → A（倍の速さ）→ 短いA」を骨組みにした。
#   くじの後ろ半分は、サビまでが長すぎたので、お話に合わせて並べかえた。静けさは曲のまん中（ひみつ）に置き、そこから最後のサビまで上がり続ける
# この曲だけのもの:
#   ① はじまりの「うなり」: 440Hz の音と、ほんの少し高い音をいっしょに鳴らすと、音が うわんうわん とゆれる。ゆれの速さは、2つの高さの差（Hz）と同じ。
#      130 のテンポに合わせて、8分（4.33Hz）→ 4分（2.17Hz）→ 2分（1.08Hz）→ ぴたり（0）。「もうすこし」の歌も、ソ → ソ♯ → ラ と半音ずつ合っていく。
#      おわりは同じ場面の答え: ゆれを1つだけ残して、ゆれの谷で曲が消える
#   ② サビの「ら」は7回、全部同じラの音。下の和音だけが7回とも変わる（ニ → ト → ハ → ヘ → 変ロ → 変ホ → イ＝4度ずつ）。
#      1つの音をふくむ長調は、12のうちちょうど7つ。七年・七つの音とも重なる。「同じわたしが、となりの音でちがう色」を、和音がそのままやって見せる
#   ③ 答えの句（となりの おとが …）は、どのサビでも同じ旋律。下の和音だけを、明るい・悲しい・うれしいに変える
#   ④ ひみつ: 「ぴたり合うのは、はなれた同じ音だけ」の所は、伴奏もオクターブだけ。「ななつのぼれば」の7文字は、レミファソラシドの7つの音をのぼって、また最初の音に着く
#   ⑤ 十二: 調律する順番（4度上・5度下をくり返す）で、12の調を1小節ずつ回って帰ってくる、2台のキーボードの連弾
#   ⑥ 坂の上の場面のピアノは、古い音（弦が少しずれている）。直したあとは、明るい音
# 旋律の芯（くじ）: 同じ2音をゆらしてから、5度上へ跳ぶ（「となりの｜お」＝ファ♯ソファ♯ソ → レ）。崩し（くじ）: 調の外の音を強い拍に置いて半音ですべりこむ（「る」のソ♯・「しる」のファ → ファ♯）・
#   いちばん高い音（ファ♯5）は、曲の中で1回だけ（最後の「しるし」）・分散和音で一気にかけ上がる（十二のおわり）
# 同じ系統にした所: 跳ぶシンセ（kfbPulseGlide）・細かい弾き方（曲1）・電子ドラム・録音のピアノ＋ガラスの電子ピアノ・低く話す Aメロ・明るい長調
# 前の2曲と変える所: 始まり方（1つの音を合わせる）と終わり方（ゆれが残って消える）・静けさの場所・4つ打ちではなく、はねるブレイクビート・1つの音のサビ・転調は十二の場面だけ
# 使わないもの: 上がる音（キュイーン）・クラップ・歌の旋律をなぞるリード・オーケストラの楽器・電子ドラムのライド
# 声: クリア（1曲通して1種類）。歌詞に「っ」「ー」は使わない
# 使い方:
#   python3 assets-src/ai-songs/_gen/u17_44_la.py 出力.json            … 歌入り（VB_VOCAL=0 で伴奏だけ）
#   BREAK=1 VB_VOCAL=0 python3 … 出力.json                              … 電子ドラムの下にうすく重ねる、生のドラムだけ（--drums naked で描く）
#   python3 assets-src/ai-songs/_gen/u17_44_la.py --after 曲.stems.json [--break 生のドラム.flac] … 書き出したステムに、うなりと生のドラムを足し、場面ごとの音量・音色をかける（ミックスダウンの前に1回だけ）
#   書き出しの引数: --drums electro --master -13.5 --widen 1.0 --space room --space-wet 0.08 --glue light --piano salamander
# 結果（2026-12-25）: 音質の点数 歌入り 8.21・伴奏だけ 8.25（目安 7.5・目標 8）。場面ごとは 歌入り 7.95〜8.39・伴奏だけ 8.05〜8.42（いちばん低いのは、音が2つだけになる「のこり」）。
#   雑音・音割れ 0。歌 − 伴奏は、どの場面も −2.5〜−3.1dB。全体の大きさ −13.5 LUFS（前の2曲と同じ）。1662 曲とくらべて、似すぎの目安をこえる曲なし。耳では確かめていない
import sys, os, json, zlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
import song1_expr as SX
SX.QUAL[:0] = [("maj7#11", [0, 4, 11, 6, 2]), ("m11", [0, 3, 7, 10, 2, 5]), ("m7b5", [0, 3, 6, 10]), ("dim7", [0, 3, 6, 9]), ("7#5", [0, 4, 8, 10])]      # maj7#11 は5度を抜く（#11 と半音でぶつかるため）
from song1_expr import Song1, chord as pc_chord

BPM = 130; BEATS = 4; VOCAL = os.environ.get("VB_VOCAL", "1") == "1"
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)

# ================= 場面と和音 =================（1小節に2つのときは「|」で分ける）
HOOK = ["D|Gmaj9", "C6|Fmaj7", "A#maj7|D#maj7#11", "A7sus4|A7"]                       # どの和音にも、ラが入っている（5度・9度・6度・3度・7度・#11度・根音）
M_NEUTRAL = ["Dmaj9", "E9|Em9", "Gmaj9", "A7sus4|A7"]                                # 答えの句の、下の和音4通り（旋律は同じ）
M_SAD = ["Bm9", "G#m7b5|Gmaj9", "Dmaj7/F#", "Gm6|A7"]                                    #   悲しい: ベースが半音ずつ下がる
M_GLAD = ["Gmaj9", "E7/G#|A6", "Bm7|A/C#", "Dadd9"]                                  #   うれしい: ベースが1段ずつ上がって、主和音に着く
M_YOU = ["Dmaj9", "E9|Em9", "Gmaj9|F#7", "Bm7|A7sus4"]                                     #   あなた: いちばん多くの和音が通りすぎる
CHS = [("一音", "intro", ["Asus2"] * 8),
       ("フック", "intro", HOOK + HOOK[:3] + ["A7sus4"]),
       ("坂の上", "verse", ["Dadd9", "Dmaj9", "Gmaj9", "A6", "F#m7", "B7sus4|B7", "Em9", "A7sus4|A7", "Gmaj9", "Gm6", "D/F#", "Em9|A7sus4"]),
       ("サビ1", "chorus", HOOK + M_NEUTRAL),
       ("ふたの中", "verse", ["Bm7|E9", "Bm7|E9", "Gmaj9|A6", "F#m7|B7", "Em9|A7", "F#m7|B7", "Em9|F#m7", "Gmaj9|A7sus4", "Bm7|E9", "Bm7|E9", "Gmaj9|G#dim7", "A7sus4|A7"]),
       ("五円玉", "break", ["Gmaj9", "F#m7", "Em9", "A7sus4|A7"]),
       ("サビ2", "chorus", HOOK + M_SAD + HOOK + M_GLAD),
       ("耳", "pre", ["Bm9", "E9", "Gmaj9", "F#7sus4|F#7", "Bm7|A6", "Gmaj9|D/F#", "Em9", "A7sus4"]),
       ("ひみつ", "bridge", ["D", "D", "Bm7", "Bm7", "Bm7", "Gmaj9", "Gmaj9", "Em9", "A7sus4", "A7sus4", "Gmaj9", "D/F#", "Em9", "A7sus4"]),
       ("ただいま", "pre", ["Dadd9", "A/C#", "Bm9", "F#m7", "Gmaj9", "D/F#", "Bm7|C#m7", "E7sus4|E7"]),
       ("十二", "solo", ["Amaj9", "D6", "Gmaj9", "C6", "Fmaj9", "A#6", "D#maj9", "G#6", "C#maj9", "F#6", "Bmaj9", "E9", "A7sus4|A7"]),
       ("ラスサビ", "chorus", HOOK + M_YOU + HOOK + M_GLAD + ["D", "Gmaj9", "C6", "Fmaj7", "A#maj7", "D#maj7#11", "A7sus4|A7#5", "D"]),
       ("のこり", "outro", ["D"] * 4 + ["Dsus2"] * 6)]
SC = [(n_, len(c_), k_) for n_, k_, c_ in CHS]
MAJ = [0, 2, 4, 5, 7, 9, 11]
def scale(r): return [(r + x) % 12 for x in MAJ]
#   和音ごとの、使ってよい音階（調の外の和音は、その和音の音階を書く）
KEYS = {"C6": scale(7), "Fmaj7": scale(5), "A#maj7": scale(5), "D#maj7#11": scale(10), "E9": scale(9), "E7/G#": scale(9), "E7sus4": scale(9), "E7": scale(9), "C#m7": scale(9), "Gm6": [7, 9, 10, 0, 2, 4, 6],
        "G#m7b5": scale(9), "G#dim7": [8, 11, 2, 5, 9, 4, 7], "B7": [11, 1, 3, 4, 6, 9, 7], "F#7": [6, 7, 10, 11, 1, 2, 4], "A7#5": [9, 10, 1, 2, 5, 7, 4], "F#7sus4": scale(2), "B7sus4": scale(2)}
B0 = {}; TOTAL = 0; CNH = []; KEYH = []
for n_, k_, c_ in CHS:
    B0[n_] = TOTAL; TOTAL += len(c_)
    for j_, x in enumerate(c_):
        h_ = x.split("|"); h_ = h_ if len(h_) == 2 else [h_[0], h_[0]]; CNH += h_
        for q_ in h_: KEYH.append(scale(NAMES.index(q_[:2] if q_[1:2] == "#" else q_[0]) + (0 if "9" in q_ and "maj" in q_ or "6" in q_ else 5)) if n_ == "十二" and j_ < 12 else KEYS.get(q_, scale(2)))
assert TOTAL == 145, TOTAL
LEN = {n_: L_ for n_, L_, _ in SC}
PCH = [pc_chord(c) for c in CNH]                                                     # 半小節ごとの (根音, 和音の音, ベース)
CN = [CNH[2 * b] if CNH[2 * b] == CNH[2 * b + 1] else CNH[2 * b] + "|" + CNH[2 * b + 1] for b in range(TOTAL)]
def hi_(b, cell=0): return 2 * b + (1 if cell >= 8 else 0)                           # 小節 b・マス cell の、半小節の番号
def split(b): return CNH[2 * b] != CNH[2 * b + 1]
def where(b):
    for n_, L_, k_ in SC:
        if B0[n_] <= b < B0[n_] + L_: return n_, b - B0[n_], L_, k_
# ================= 歌 =================（か/音/拍・R拍。「ら」は、全部ほんとうのラの音 A4）
def L(text, beats=8):
    out = []; t = 0.0
    for w in text.replace("|", " ").split():
        if w[0] == "R": d = float(w[1:]); out.append(("R", None, d))
        else: k, p, d = w.split("/"); d = float(d); out.append((k, p, d))
        t += d
    assert abs(t - beats) < 1e-6, (t, beats, text); return out
ITON = [L("R1 き/D4/.5 こ/E4/.5 え/F#4/.5 る/A4/1 R.5 | ゆ/G4/.5 れ/A4/.5 て/G4/.5 る/A4/.5 の/E5/1 R1"),
        L("R1 も/G4/.5 う/G4/.5 す/G4/.5 こ/A4/.5 し/G4/1 | R4"), L("R1 も/G#4/.5 う/G#4/.5 す/G#4/.5 こ/A4/.5 し/G#4/1 | R4"),   # ソ → ソ♯ → ラ: 歌の高さも、半音ずつ合っていく
        L("R1 は/E4/.5 い/A4/1 R1.5 | こ/A4/.5 こ/A4/.5 R3")]
SAKA = [L("さ/A3/.5 か/B3/.25 の/D4/.25 う/D4/.5 え/F#4/.25 の/E4/.25 し/D4/.5 ろ/E4/.25 い/F#4/.25 い/D4/.5 え/E4/.25 で/E4/1.25 R3"),
        L("ふ/B3/.5 た/D4/.25 は/B3/.25 な/D4/.25 な/E4/.25 ね/F#4/.25 ん/E4/.25 と/D4/.5 じ/B3/.25 た/A3/.25 ま/B3/.5 ま/A3/1.25 R3.25"),
        L("あ/F#4/.25 し/A4/.25 た/A4/.25 の/A4/.25 よ/A4/.5 る/B4/.25 に/A4/.25 か/F#4/.25 え/A4/.25 る/B4/.25 ん/C#5/.25 で/A4/.5 す/B4/1 R3.5"),
        L("で/G4/.25 ん/G4/.25 わ/F#4/.25 の/E4/.25 こ/D4/.5 え/E4/.25 が/D4/.25 は/B3/.5 ね/B4/.25 て/G4/.25 い/E4/.5 た/D4/1 R3.5"),
        L("お/D4/.5 も/D4/.25 い/B3/.25 か/A3/.25 ば/B3/.25 ん/D4/.25 を/B3/.25 お/E4/.5 ろ/D4/.25 し/B3/.25 た/B3/.5 ら/A#3/1.5 R3"),
        L("ま/A3/.5 ず/D4/.25 は/E4/.25 ひ/F#4/.5 と/A4/.25 つ/F#4/.25 R.5 き/E4/.25 か/F#4/.25 せ/F#4/.25 て/E4/.25 ね/A4/2 R2.5")]
RA = [L("ら/A4/.75 R1 ら/A4/1.25 R1", 4)] * 3
def ra(pick):
    """サビのはじめの4小節: 「ら」を7回。7回めをのばして、次の句の4文字（同じ2音のゆれ）を16分で先に入れる"""
    a = pick.split(); return RA + [L("ra/A4/2.5 R.5 ".replace("ra", "ら") + " ".join(f"{k}/{p}/.25" for k, p in zip(a, ("F#4", "G4", "F#4", "G4"))), 4)]
def kotae(w1, w2, w3, p2, w4, w5):
    """答えの句（どのサビでも同じ旋律）。w1: 3〜4文字・w2: 2文字・w3: 2〜3文字・p2: 次のゆれの4文字・w4: 3文字＋3文字・w5: 2文字"""
    a = w1.split(); b = w2.split(); c = w3.split(); d = w4.split(); e = w5.split()
    h1 = f"{a[0]}/D5/.75 {a[1]}/E5/.75 {a[2]}/C#5/.5" if len(a) == 3 else f"{a[0]}/D5/.5 {a[1]}/E5/.5 {a[2]}/E5/.5 {a[3]}/C#5/.5"
    h3 = f"{c[0]}/G#4/1 {c[1]}/A4/.5 {c[2]}/B4/.5 {c[3]}/F#4/.75 R.25" if len(c) == 4 else f"{c[0]}/G#4/1 {c[1]}/A4/.5 {c[2]}/B4/1.25 R.25"
    return [L(f"{h1} R.5 {b[0]}/A4/.5 {b[1]}/B4/1", 4), L(h3 + " " + " ".join(f"{k}/{p}/.25" for k, p in zip(p2.split(), ("F#4", "G4", "F#4", "G4"))), 4),
            L(f"{d[0]}/E5/.75 {d[1]}/D5/.75 {d[2]}/B4/.5 R.5 {d[3]}/B4/.5 {d[4]}/C#5/.5 {d[5]}/C#5/.5", 4), L(f"{e[0]}/D5/.75 {e[1]}/E5/2.25 R1", 4)]
SABI1 = ra("と な り の") + kotae("お と が", "か わ", "る だ け で", "お な じ わ", "た し が ち が う", "い ろ")
FUTA = [L("か/B4/.5 け/A4/.25 た/B4/.25 え/F#4/.5 ん/A4/.5 ぴ/A4/.5 つ/B4/.5 R1", 4), L("は/B4/.5 ね/A4/.25 が/B4/.25 い/F#4/.5 ち/A4/.5 ま/B4/.5 い/D5/.5 R1", 4),
        L("だ/B4/.5 れ/A4/.25 か/B4/.25 の/F#4/.5 か/A4/.25 み/B4/.25 ど/D5/.5 め/C#5/.5 R1", 4), L("ほ/C#5/.5 こ/A4/.5 り/C#5/.5 の/A4/.5 く/B4/.5 も/D#5/.5 R1", 4),
        L("ひ/D5/.5 と/B4/.25 つ/D5/.25 の/B4/.5 お/G4/.5 と/A4/.5 に/B4/.5 R1", 4), L("い/A4/.5 と/F#4/.25 が/A4/.25 さ/C#5/.5 ん/C#5/.5 ぼ/B4/.5 ん/B4/.5 R1", 4),
        L("そ/G4/.5 ろ/G4/.25 い/B4/.25 の/B4/.5 ふ/A4/.5 り/C#5/.5 で/C#5/.5 R1", 4), L("よ/D5/.5 そ/B4/.5 み/D5/.5 し/E5/.5 て/D5/1 R1", 4),
        L("R.5 は/B4/.5 ん/B4/.25 ぽ/A4/.25 お/F#4/.5 く/A4/.5 れ/B4/.5 る/B4/.5 R.5", 4), L("R.5 ま/B4/.5 ん/A4/.25 な/B4/.25 か/D5/.5 の/B4/.5 こ/G#4/.5 R1", 4),      # 「半歩 遅れる」: ここだけ、半拍遅れて入る
        L("て/B4/.5 を/B4/.5 ひ/D5/.5 い/D5/.5 て/B4/1 R1", 4), L("あ/D5/.25 げ/D5/.25 る/D5/.5 か/D5/.5 ら/D5/.5 お/D5/.5 い/E5/.5 で/C#5/.5 R.5", 4)]
GOEN = [L("お/D4/.5 く/F#4/.5 で/A4/.5 ひ/B4/.5 か/A4/.5 る/F#4/.5 R1 | ご/A4/.5 え/C#5/.5 ん/C#5/.5 だ/B4/.5 ま/A4/1 R1"),
        L("あ/G4/.5 な/B4/.5 た/B4/.5 の/A4/.5 ご/G4/.5 え/B4/.5 ん/B4/.5 も/A4/.5 | ま/E4/.5 だ/G4/.5 こ/A4/.5 こ/B4/.5 に/A4/1 R1")]
SABI2 = ra("か な し い") + kotae("お と の", "と な", "り で は", "お な じ わ", "た し が な い て", "い る") + ra("う れ し い") + kotae("お と の", "と な", "り な ら", "お な じ わ", "た し が わ ら う", "か ら")
MIMI = [L("R.5 ひ/D4/.5 と/F#4/.5 に/F#4/.5 あ/F#4/.5 わ/A4/.5 せ/A4/.5 て/B4/.5 | ば/B4/.75 か/A4/.75 り/F#4/.5 い/F#4/.5 る/E4/.5 と/F#4/1"),
        L("R.5 じ/D4/.5 ぶ/F#4/.5 ん/F#4/.5 の/F#4/.5 た/G4/.5 か/B4/.5 さ/B4/.5 | が/B4/.5 わ/C#5/.5 か/C#5/.5 ら/B4/.5 な/A#4/.5 い/C#5/1.5"),
        L("R.5 わ/F#4/.5 た/B4/.5 し/B4/.5 の/B4/.5 お/A4/.5 と/C#5/.5 は/C#5/.5 | だ/D5/.75 れ/D5/.75 に/B4/.5 き/A4/.5 け/B4/.5 ば/A4/1"),
        L("R1 い/G4/.5 い/B4/.5 ん/B4/.5 だ/D5/.5 ろ/D5/1 | う/E5/2 R2")]
HIMI = [L("R1 ほ/A3/.5 ん/D4/.5 と/D4/.5 は/D4/.5 ね/E4/1 | ぴ/D4/.5 た/F#4/.5 り/F#4/.5 あ/D4/.5 う/E4/.5 の/F#4/.5 は/E4/1"),
        L("R.5 と/D4/.5 お/D4/.5 く/D4/.5 は/D4/.5 な/F#4/.5 れ/F#4/.5 た/E4/.5 | お/D4/.5 な/D4/.5 じ/D4/.5 お/D5/.75 と/D5/.75 だ/B4/.5 け/A4/.5"), L("R4", 4),        # 「同じ 音」: 1オクターブ跳ぶ。つぎの1小節は、はなれた同じ音の返事を聞く
        L("R1 ほ/B3/.5 か/D4/.5 は/D4/.5 み/D4/.5 ん/E4/.5 な/D4/.5 | す/B3/.75 こ/D4/.75 し/E4/.5 ず/F#4/.75 つ/D4/1.25"),
        L("R.5 ゆ/G4/.5 ず/G4/.5 り/F#4/.5 あ/E4/.5 う/F#4/.5 か/G4/.5 ら/F#4/.5 | う/E4/.75 た/G4/.75 に/F#4/.5 な/E4/.5 る/E4/1.5"), L("R4", 4),
        L("な/D4/.5 な/E4/.5 つ/F#4/.5 の/G4/.5 ぼ/A4/.5 れ/B4/.5 ば/C#5/.5 ま/D5/.5 | た/D5/1 R.5 は/D4/.5 じ/D4/.5 め/D4/.5 の/D4/1"),                    # 7文字で7つの音をのぼり、「また」で1オクターブ上の同じ音に着く
        L("R.5 す/E4/.5 こ/G4/.5 し/G4/.5 た/G4/.5 か/B4/.5 い/D5/.5 R.5 | お/D4/.5 な/D4/.5 じ/D4/.5 お/D5/1 と/D5/1 R.5")]
TADA = [L("い/F#4/.5 し/F#4/.5 の/E4/.5 か/D4/.5 い/F#4/.5 だ/F#4/.5 ん/A4/1 | く/A4/.75 つ/A4/.75 の/F#4/.5 お/E4/.5 と/E4/1 R.5"),
        L("と/D4/.5 び/F#4/.5 ら/F#4/.5 の/F#4/.5 む/F#4/.5 こ/A4/.5 う/B4/1 | し/A4/.5 ろ/C#5/.75 い/A4/.75 い/F#4/.5 き/A4/1 R.5"),
        L("た/B4/.5 だ/B4/.5 い/B4/.5 ま/A4/.5 の/B4/.5 こ/D5/.5 え/D5/.5 は/B4/.5 | な/A4/.5 な/B4/.5 ね/D5/.5 ん/D5/.5 ぶ/E5/.75 ん/D5/.75 R.5"),
        L("す/D5/.5 こ/D5/.5 し/B4/.5 お/B4/.5 と/C#5/.5 な/C#5/.5 の/E5/1 | お/D4/.5 な/D4/.5 じ/D4/.5 お/D5/1 と/D5/1.5")]
LAST = ra("と な り に") + kotae("あ な た が", "い る", "だ け で", "お な じ わ", "た し が ち が う", "い ろ") + ra("ず れ て い") + kotae("る の は", "だ め", "じゃ な い", "ふ た つ あ", "る か ら ゆ れ る", "ん だ") + [
    L("ひ/F#4/.5 と/A4/.5 り/D5/1.5 の/C#5/.5 R1 | お/D5/.75 と/E5/.75 は/B4/1.5 R1"), L("ゆ/C5/.5 れ/E5/1 な/D5/.5 い/C5/1 R1 | の/A4/2 R1 ゆ/A4/.5 れ/C5/.5"),
    L("て/D5/1 い/D5/.5 る/F5/1 の/D5/.5 は/C5/.5 R.5 | ふ/D5/.5 た/D5/.5 り/F5/1 の/D5/1 R1"), L("し/E5/2 る/F5/2 | し/F#5/4")]                      # ミ → ファ → ファ♯: 半音ずつ合って、ここで1回だけ、いちばん高い音
NOKO = [L("R1 き/D4/.5 こ/E4/.5 え/F#4/.5 る/A4/1 R.5 | ゆ/G4/.5 れ/A4/.5 て/G4/.5 る/A4/.5 ね/F#4/1 R1"), L("R1 も/G4/.5 う/G4/.5 す/G4/.5 こ/A4/.5 し/B4/1 | R1 う/A4/.5 う/F#4/.5 ん/A4/1 R1"),
        L("R1 こ/A4/.5 の/A4/.5 ゆ/G4/.5 れ/A4/.5 だ/G4/.5 け/A4/.5 | は/F#4/1.5 R2.5"), L("な/A4/.5 お/A4/.5 さ/A4/.5 な/G4/.5 い/F#4/.5 で/E4/.5 お/D4/.5 く/E4/.5 | ね/D4/2.5 R1.5"), L("R8")]
VOC = []                                                                             # (はじめの拍, かな, 音MIDI, 拍)
def place(name, lines):
    t = B0[name] * BEATS
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((t, k, N(p), d))
            t += d
    assert abs(t - (B0[name] + LEN[name]) * BEATS) < 1e-6, (name, t / 4 - B0[name], LEN[name])
for n_, l_ in (("一音", ITON), ("坂の上", SAKA), ("サビ1", SABI1), ("ふたの中", FUTA), ("五円玉", GOEN), ("サビ2", SABI2), ("耳", MIMI), ("ひみつ", HIMI), ("ただいま", TADA), ("ラスサビ", LAST), ("のこり", NOKO)): place(n_, l_)
VOC.sort()
assert all(p == N("A4") for s, k, p, d in VOC if k == "ら" and where(int(s // 4))[0] in ("サビ1", "サビ2", "ラスサビ") and where(int(s // 4))[1] % 8 < 4 and where(int(s // 4))[1] < 16 and d > 0.5)
# ================= 音を置く道具 =================（鍵盤荘 u17_43 の道具を、半小節ごとに和音が変わっても使えるように書き直したもの）
ROLES = {}
def ev(role, t, L, p, v, mk=""): ROLES.setdefault(role, []).append((round(t, 4), L, int(p), int(max(30, min(120, v))), mk))
def jit(t, p, n):
    """強さの小さなゆらぎ（-n〜+n）。拍と高さで決まる（ほかの所を書き直しても、この音の強さは変わらない）"""
    return zlib.crc32(f"{t:.3f}/{p}".encode()) % (2 * n + 1) - n
S1 = Song1()
def s1(b, hand, role, src, vs=1.0, lo=None, hi=None, pick=None):
    """曲1の src 小節の弾き方（リズム・強さ・和音の中の役わり）を、その小節の和音に当てはめて置く。半小節で和音が変わるときは、前半と後半を別々に当てはめる。
    9度は使わず（短3度と半音でぶつかる）、和音の音のすぐ上の半音に当たった音は、その和音の音へ下ろす"""
    for half in (0, 1):
        h = 2 * b + half; name = CNH[h].replace("m9", "m7").replace("maj7#11", "maj7"); ct = pc_chord(name)[1]
        for t, L, p, v in S1.part(hand, src, name, KEYH[h], b * BEATS, vel_scale=vs, lo=lo, hi=hi):
            q = t - b * BEATS
            if p % 12 not in ct and (p - 1) % 12 in ct: p -= 1
            if (q >= 2 - 1e-6) == bool(half) and (pick is None or pick(q)): ev(role, t, min(L, 2 - q % 2) if split(b) else L, p, v)
GRID = {}
def dr(b, k="", s="", h="", c="", t=""):
    """ドラムの1小節（16マス）。k キック・s スネア・h ハット・c クラッシュ・t タム（1 高い 〜 4 低い）。ハットの 3・7・11・15 マスは、この音源では開いた音になるので使わない"""
    for inst, pat in (("kick", k), ("snare", s), ("hihat", h), ("crash", c), ("tom", t)):
        if not pat: continue
        assert len(pat) == 16, (inst, where(b), pat, len(pat)); g = GRID.setdefault(inst, {})
        for i, ch in enumerate(pat):
            if ch != ".":
                assert not (inst == "hihat" and i % 4 == 3), ("ハットの位置", where(b), pat); g[b * 16 + i] = ch
def cells(s, b=None):
    cs = s.split(); assert len(cs) == 16, (b, where(b) if b is not None else "", len(cs), s); out = []; i = 0
    while i < 16:
        if cs[i] in ".-": i += 1; continue
        L = 1
        while i + L < 16 and cs[i + L] == "-": L += 1
        out.append((i, L, cs[i].split("+"))); i += L
    return out
def jump(b, s, v=0, head=(0, 3, 6, 10, 13), gain=1.0, role="jump"):
    """跳ぶシンセ（1本で弾く。「+」の2つめからは重ねの役へ）。head: 強く打つマス。大きく跳び上がる所は少し強く"""
    prev = None
    for i, L, ns in cells(s, b):
        ps = [N(x) for x in ns]; p = ps[0]; t = b * 4 + i * 0.25
        a = (106 if i in head else 78) + (6 if i == 0 else 0) + (6 if prev is not None and p - prev >= 8 else 0) + jit(t, p, 5) + v
        ev(role, t, L * 0.25, p, a * gain, ">" if L >= 3 else "")
        for q in ps[1:]: ev(role + "2", t, L * 0.25, q, (a - 14) * gain, ">" if L >= 3 else "")
        prev = p
# ---- キーボード: ピアノの右手 pR・左手 pL と、ガラスの電子ピアノ gR（右手に重ねる。別々に弾くときは g=0 と G=1） ----
GL = [0.92]                                                                          # ガラスの強さ（ピアノに対して）。場面で変える
def kR(t, L, ps, v, mk="", roll=0.0, g=None, pn=1.0):
    """右手: 和音は下から上へ roll 拍ずつずらす。いちばん上の音を少し強く。g: ガラスの強さ・pn: ピアノの強さ（0 で弾かない）"""
    ps = sorted(ps); g = GL[0] if g is None else g
    for i, p in enumerate(ps):
        w = v + (6 if i == len(ps) - 1 else -3 if len(ps) > 1 else 0) + jit(t, p, 3)
        if pn > 0: ev("pR", t + roll * i, L - roll * i, p, w * pn, mk)
        if g > 0: ev("gR", t + roll * i, L - roll * i, p, w * g, mk)
def kL(t, L, ps, v, mk=""):
    for p in ps: ev("pL", t, L, p, v + jit(t, p, 3), mk)
# 和音の種類ごとに、右手（RH）とのばす和音（PADS）で使ってよい音（根音からの半音）。長7度の下に根音、9度の下に短3度のような「半音＋1オクターブ」の重なりを避ける
RH = {"maj9": (4, 7, 11, 2), "maj7": (4, 7, 11, 2), "maj7#11": (4, 11, 6, 2), "m9": (3, 7, 10, 2), "m11": (3, 7, 10, 5), "m7": (0, 3, 7, 10), "9": (4, 7, 10, 2), "7": (0, 4, 7, 10), "7#5": (0, 4, 8, 10), "add9": (0, 4, 7, 2),
      "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9), "7sus4": (0, 5, 7, 10), "sus2": (0, 2, 7), "": (0, 4, 7, 2), "m7b5": (0, 3, 6, 10), "dim7": (0, 3, 6, 9)}
PADS = {"maj9": (4, 7, 2), "maj7": (4, 7, 2), "maj7#11": (4, 2, 11), "m9": (0, 7, 10), "m11": (0, 7, 10), "m7": (3, 7, 10), "9": (4, 10, 2), "7": (0, 4, 10), "7#5": (0, 4, 8), "add9": (4, 7, 2), "6": (0, 4, 7), "m6": (0, 3, 9),
        "7sus4": (0, 5, 7), "sus2": (0, 2, 7), "": (0, 4, 7), "m7b5": (0, 3, 6), "dim7": (0, 3, 6)}
#   のばすオルガンは、長7度を使わない（歌や左手の根音と、半音でぶつかるため）
ORG = dict(PADS, **{"maj7#11": (4, 2, 6), "7": (4, 7, 10), "9": (4, 7, 10), "": (0, 4, 7), "6": (0, 4, 9)})
def qual(h): c = CNH[h].split("/")[0]; return c[2:] if len(c) > 1 and c[1] == "#" else c[1:]
def allow(h, table): r = PCH[h][0]; return sorted({(r + x) % 12 for x in table[qual(h)]})
_kv = {}
def kv(h, n, lo=57, hi=79, top=None, mem=None, move=True, table=None, need=None):
    """右手の和音を選ぶ（h: 半小節の番号・n 声）。前の和音から近い所へ動く。3度（sus は4度）を必ず入れ、ベースが弾く根音はなるべくはぶく。top: いちばん上の音を決める。need: かならず入れる音の名前（0〜11）"""
    r = PCH[h][0]; pcs = allow(h, table or RH); mem = mem or n
    third = next((x for x in (4, 3, 5, 2) if (r + x) % 12 in pcs), 4)                 # 3度 → sus4 → sus2
    must = {(r + third) % 12} & set(pcs) or set(pcs); ps = [p for p in range(lo, hi + 1) if p % 12 in pcs or p == top]; best = None; pv = _kv.get(mem)
    for c in itertools.combinations(ps, n):
        if top is not None and c[-1] != top: continue
        s = {p % 12 for p in c}
        if need is not None and need not in s: continue
        if len(s) < min(n, len(pcs)) or (n >= 2 and not must & s): continue
        gaps = [y - x for x, y in zip(c, c[1:])]
        if gaps and (min(gaps) < (3 if n == 2 else 2) or max(gaps) > 9): continue
        if n == 2 and gaps[0] == 6: continue
        if any((y - x) % 12 == 1 for x, y in itertools.combinations(c, 2)): continue      # 半音・半音＋1オクターブの重なりは使わない
        cost = sum(abs(x - y) for x, y in zip(c, pv)) if move and pv and len(pv) == n else abs(sum(c) / n - (lo + hi) / 2) * 2
        cost += 0.35 * abs(sum(c) / n - (lo + hi) / 2) + 3 * sum(1 for g in gaps if g == 2) + (2.5 if len(pcs) > n and r in s else 0)
        if move and pv and len(pv) == n and tuple(c) == tuple(pv): cost += 1.0           # まったく同じ和音が続きすぎないように
        if best is None or cost < best[0]: best = (cost, c)
    assert best, (where(h // 2), CNH[h], n, top); _kv[mem] = best[1]; return list(best[1])
def revoice(h, base, step, lo, hi):
    """いちばん上の音を、和音の音の階段で step 段動かし、下の音は近い所で支え直す（同じ和音を同じ形で打ち続けない）"""
    n = len(base); pcs = allow(h, RH); lad = [p for p in range(lo - 1, hi + 6) if p % 12 in pcs]; i = min(range(len(lad)), key=lambda k: abs(lad[k] - base[-1]))
    top = lad[max(n - 1, min(len(lad) - 1, i + step))]
    if n == 1: return [top]
    r = PCH[h][0]; third = next((x for x in (4, 3, 5, 2) if (r + x) % 12 in pcs), 4); best = None
    for c in itertools.combinations([p for p in lad if top - 19 <= p < top], n - 1):
        full_ = c + (top,); gaps = [y - x for x, y in zip(full_, full_[1:])]
        if min(gaps) < (3 if n == 2 else 2) or max(gaps) > 9 or (n == 2 and gaps[0] == 6) or any((y - x) % 12 == 1 for x, y in itertools.combinations(full_, 2)) or len({p % 12 for p in full_}) < min(n, len(pcs)): continue
        cost = sum(abs(x - y) for x, y in zip(c, base)) + (0 if any(p % 12 == (r + third) % 12 for p in full_) else 4)
        if best is None or cost < best[0]: best = (cost, full_)
    return list(best[1]) if best else base
def comp(b, pat, n, v=84, lo=57, hi=79, mk="", roll=0.0, g=None, pn=1.0, mem=None, line=(0,), top=None):
    """右手の伴奏の型（16マス）。X 強く・x ふつう・o 小さく短い合いの手（いちばん下の1音）・- のばす・. 休む。N/n＝次の半小節の和音を先に弾く（食い）。
    line: 打つごとの、いちばん上の音の動き（和音の音の階段で何段上か下か）。伴奏の上に、小さな旋律ができる"""
    assert len(pat) == 16, (where(b), pat, len(pat)); here = {}; i = 0; h_ = 0
    def at(h):
        h = min(h, 2 * TOTAL - 1)
        if h not in here: here[h] = kv(h, n, lo, hi, top, mem)
        return here[h]
    while i < 16:
        ch = pat[i]
        if ch in ".-": i += 1; continue
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        t = b * 4 + i * 0.25; h = hi_(b, i)
        if ch == "o": kR(t, 0.16, [at(h)[0]], v - 26 - (0 if i % 2 == 0 else 3), "'", g=g, pn=pn); i += L; continue
        if ch in "Nn": h += 1; ps = at(h)
        else: ps = revoice(h, at(h), line[h_ % len(line)], lo, hi) if line[h_ % len(line)] else at(h)
        w = {"X": 14, "N": 14, "x": 0, "n": 0}[ch] + v + (4 if i == 0 else 0) - (0 if i % 2 == 0 else 3); h_ += 1
        kR(t, L * 0.25 - (0.03 if L > 1 else 0.06), ps, w, mk if L >= 6 else "'" if L == 1 else "", roll if L >= 4 else 0, g=g, pn=pn); i += L
def base_of(h, lo): h = min(h, 2 * TOTAL - 1); return lo + ((PCH[h][2] - lo) % 12)
def left(b, pat, v=78, lo=43, oct_=False, role="pL"):
    """左手の型（16マス）。R/r 根音（強い・ふつう）・8 1オクターブ上・5 5度上・t 10度上・a 次の根音へ近づく音（調の音）・c 半音で近づく音・- のばす"""
    assert len(pat) == 16, (where(b), pat, len(pat)); i = 0
    while i < 16:
        ch = pat[i]
        if ch in ".-": i += 1; continue
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        h = hi_(b, i); r, pcs, bs_ = PCH[h]; root_ = base_of(h, lo); k = KEYH[h]; nh = h + 1 if (split(b) and i < 8) else 2 * (b + 1)
        fifth = next((x for x in (7, 8, 6, 5) if (bs_ + x) % 12 in pcs), 7); tenth = next((x for x in (16, 15, 17, 14) if (bs_ + x) % 12 in pcs), 12)
        nr = base_of(nh, lo); nr += 12 if nr < root_ - 6 else -12 if nr > root_ + 6 and nr - 12 >= lo - 5 else 0
        if ch in "Nn": p = nr                                                         # 次の和音の根音を先に（食い）
        elif ch == "a": p = next((q for q in ([nr - 1, nr - 2] if nr >= root_ else [nr + 1, nr + 2]) if q % 12 in k), root_)
        elif ch == "c": p = nr - 1 if nr >= root_ else nr + 1
        else: p = root_ + {"R": 0, "r": 0, "8": 12, "5": fifth, "t": tenth}[ch]
        for q in [p] + (([p + 12] if p + 12 != N("A#3") else [p - 12]) if oct_ and ch in "RrNn" else []): ev(role, b * 4 + i * 0.25, L * 0.25 - 0.03, q, v + (12 if ch in "RN" else 0) + (3 if i % 4 == 0 else 0) + jit(b * 4 + i * 0.25, q, 3), ">" if L >= 8 else "")
        i += L
def lick(b, s, v=88, g=None, mk="", pn=1.0):
    """書いた句（16マス・「+」で重ねる）"""
    prev = None
    for i, L, ns in cells(s, b):
        ps = [N(x) for x in ns]; w = v + (12, -8, 2, -10)[i % 4] + (5 if prev is not None and max(ps) - prev >= 5 else 0)
        kR(b * 4 + i * 0.25, L * 0.25 - (0.0 if L == 1 else 0.03), ps, w, mk if mk else ">" if L >= 4 else "", g=g, pn=pn); prev = max(ps)
def pad(b, v=54, L=4.0, t=0.0, mk="", n=3, lo=55, hi=74, role="keys", up=0):
    """のばす和音。半小節で和音が変わるときは、2拍ずつ"""
    for half in ((0, 1) if split(b) else (0,)):
        d = min(2.0, L - 2 * half) if split(b) else L
        if d <= 0: continue
        for p in kv(2 * b + half, n, lo, hi, mem=role, table=PADS): ev(role, b * 4 + t + 2 * half, d, p + up, v, mk)
def bs(b, pat, v=92, lo=28, role="bass"):
    """ベースの型（16マス）。R/r 根音・8 オクターブ上・5 5度・a 次の根音へ近づく音・c 半音で近づく音"""
    assert len(pat) == 16, (where(b), pat, len(pat)); i = 0
    while i < 16:
        ch = pat[i]
        if ch in ".-": i += 1; continue
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        h = hi_(b, i); r = base_of(h, lo); k = KEYH[h]; pcs = PCH[h][1]; nh = h + 1 if (split(b) and i < 8) else 2 * (b + 1); nr = base_of(nh, lo)
        f5 = next((x for x in (7, 8, 6, 5) if (PCH[h][2] + x) % 12 in pcs), 7); f5 = f5 if r + f5 <= 45 else f5 - 12 if r + f5 - 12 >= 26 else f5
        if ch in "Nn": p = base_of(nh, lo)                                            # 次の和音の根音を先に（食い）
        elif ch == "a": p = next((q for q in ([nr - 1, nr - 2] if nr > r else [nr + 1, nr + 2]) if q % 12 in k), r)
        elif ch == "c": p = nr - 1 if nr > r else nr + 1
        else: p = r + {"R": 0, "r": 0, "8": 12, "5": f5}[ch]
        t = b * 4 + i * 0.25; ev(role, t, L * 0.25 - (0.04 if L < 6 else 0), p, v + (14 if ch in "RN" else 0) + (4 if i == 0 else 0) + jit(t, p, 3), ">" if L >= 10 else ""); i += L
SRC = (13, 14, 15, 16, 17, 18, 19, 20)
# ================= 伴奏 =================
#   サビのはじめの4小節（ラが7回）。どの和音も、いちばん上は必ずラ。2つめの和音は16分だけ先に入る（食い）。歌（0〜2・7〜11 マス）のすき間（3〜6・12〜15 マス）で、跳ぶシンセが1オクターブちがうラを返す
RAJ = [". . . A4 A5 . A4 . . . . . A5 A6 . A5", ". . . A4 A5 . A6 . . . . . A6 A5 . A4", ". . . A4 A5 . A4 . . . . . A5 A6 . A5", ". . . . . . E5 G5 A5 C#6 E6 . C#6 A5 G5 E5"]
RAB = ["R--..R.N--8..r.a", "R--..R.N--8..r.a", "R--..R.N--8..r.a", "R-----5-8--5-a.."]
def rachord(b, i, v=96, hi_top=True, g=None, pn=1.0, n=4, mk=""):
    """ラをいちばん上に置いた和音を、0 マスと 7 マス（次の和音の食い）で弾く。i: 4小節の中の何小節めか"""
    top = N("A5") if hi_top else N("A4"); lo, hi = (57, 81) if hi_top else (50, 69)
    if i < 3:
        kR(b * 4, 0.7, kv(2 * b, n, lo, hi, top, "ra"), v + 6, mk, g=g, pn=pn); kR(b * 4 + 1.75, 1.0, kv(2 * b + 1, n, lo, hi, top, "ra"), v + 8, mk, g=g, pn=pn)
    else: kR(b * 4, 2.3, kv(2 * b, n, lo, hi, top, "ra"), v + 8, ">", g=g, pn=pn)
def organ(b, v=60, i=None, L=4.0, lo=55, hi=77, n=3):
    """かわいいオルガンの、のばす和音。i を書くと、サビのはじめの4小節（0・7 マス）の形"""
    if i is None:
        for half in ((0, 1) if split(b) else (0,)):
            d = min(2.0, L - 2 * half) if split(b) else L
            for p in kv(2 * b + half, n, lo, hi, mem="org", table=ORG) if d > 0 else []: ev("organ", b * 4 + 2 * half, d - 0.05, p, v, ("<" if half == 0 else ">") if split(b) else "<>"[b % 2])      # ふくらんで、しぼむ（のばしたまま止まらない）
        return
    for half, t, d in ((0, 0.0, 1.6), (1, 1.75, 2.15)) if i < 3 else ((0, 0.0, 3.6),):
        for p in kv(2 * b + half, n, lo, hi, mem="org", table=ORG): ev("organ", b * 4 + t, d, p, v + (4 if half == 0 else 0), ">" if d > 2 else "")
def hook(b, v=96, dv=0, line=False, wide=False, crash=True, jv=0, hats="x.X.x.X.x.X.x.X.", last=True):
    """サビのはじめの4小節（ラが7回）の伴奏。line: ガラスの電子ピアノが、和音の3度と7度をたどって下りる線（ファ♯ ファ♯ ミ ミ レ レ ド♯）を足す"""
    for i in range(4):
        x = b + i
        rachord(x, i, v, g=0.55 if line else None); organ(x, 58 + dv, i); bs(x, RAB[i] if i < 3 or last else "R-----5-8--5-...", 96 + dv); left(x, ("R--..R.N--8.....", "R--..R.N--8.....", "R--..R.N--8.....", "R-------5---....")[i], 84 + dv, lo=38, oct_=True)
        if line and i < 3: lick(x, LINE[i], 86 + dv, g=1.0, pn=0)
        jump(x, RAJ[i] if not line or i == 3 else ". . . . . . . . . . . . A5 A6 . A5", v=jv)
        dr(x, k=("X......X..x.....", "X......X..x...x.", "X......X..x..x..", "X.....x.X..x....")[i], s=("....X..o.o..X..o", "....X..o.o..X.o.", "....X..o.o..X..o", "....X..o....X.xX")[i] if last or i < 3 else "....X..o.o..X...", h=hats, c="X..............." if i == 0 and crash else "")
        if wide: pad(x, 54 + dv, 4.0, role="wide", up=12, lo=54, hi=72, mk=("", "<", "", ">")[i])
LINE = [". . . F#5 - D5 F#5 . . . F#5 - B4 D5 F#5 .", ". . . E5 - C5 E5 . . . E5 - A4 C5 E5 .", ". . . D5 - A#4 D5 . . . D5 - G4 A#4 D5 ."]
# ---------- 一音: ずれた2つの「ラ」（うなりの音は --after で足す）。うなりが 8分 → 4分 → 2分 とゆっくりになるのと入れちがいに、ドラムの刻みが 4分 → 8分 → 16分 と細かくなる ----------
b = B0["一音"]
for i, (k, h, s) in enumerate((("", "", ""), ("", "", ""), ("x.......x.......", "", ""), ("x...x...x...x...", "", ""), ("X...x...X...x...", "..x...x...x...x.", ""), ("X...x...X...x...", "x.x.x.x.x.x.x.x.", "............o..."), ("", "", ""), ("", "", ""))): dr(b + i, k=k, h=h, s=s)
ev("bass", (b + 4) * 4, 7.6, N("A1"), 84, "<")                                       # 5〜6小節め: 低いラ（歌はソ♯。もうすこしで合う）
for i, (t, s_, v) in enumerate(((7 * 4 + 2.0, "A2", 84), (7 * 4 + 2.25, "A3", 78), (7 * 4 + 2.5, "A4", 84), (7 * 4 + 2.75, "A5", 90), (7 * 4 + 3.0, "A2", 88), (7 * 4 + 3.25, "A3", 84), (7 * 4 + 3.5, "A4", 92), (7 * 4 + 3.75, "A5", 98))): ev("pL" if i % 4 < 2 else "pR", b * 4 + t, 0.4, N(s_), v); ev("jump", b * 4 + t, 0.25, N(s_) + 12 if s_ != "A2" else N("A3"), v - 6)      # 「ここ」のあと: オクターブを確かめて、フックへ
dr(b + 7, s="........x..xX.XX", k="........X...X...")
for t_, L_, v in ((0, 7.7, 104), (8, 7.7, 100), (16, 7.7, 100), (24, 5.6, 104)): ev("tune", b * 4 + t_, L_, N("A4"), v)            # 調律する人がたたく「ラ」（録音のピアノ。--after で、少しずれたもう1本の弦を足す）
# ---------- フック: 「ラ」が7回、和音だけが変わる。くり返しの4小節は、ガラスの電子ピアノの下りる線がかさなる ----------
b = B0["フック"]; GL[0] = 0.95; hook(b, 98, 2); _kv.pop("ra", None); hook(b + 4, 98, 2, line=True, crash=False, last=False)
x = b + 7                                                                              # 最後の小節: イの和音のまま、右手が上から下りて、坂の上の古いピアノへ
for role in ("jump",): ROLES[role] = [e for e in ROLES[role] if not (x * 4 <= e[0] < x * 4 + 4)]
lick(x, ". . . . . . B5 A5 . E5 D5 . B4 A4 G4 E4", 84)
# ---------- 坂の上: 古いピアノ（弦が少しずれている）。歌がひと息で話すと、あいた小節で、ピアノが答える ----------
b = B0["坂の上"]
def old(t, L, ps, v, mk=""):
    for p in ps: ev("oldR" if p >= 57 else "oldL", t, L, p, v + jit(t, p, 4), mk)
OLDL = ["D3 . . . F#3+A3 . . . A2 . . . F#3+A3 . . .", "D3 . . . F#3+C#4 . . . . . . . . . . .", "G2 . . . B3+D4 . . . D3 . . . B3+D4 . . .", "A2 . . . E3+C#4 . . . . . . . . . . .",
        "F#2 . . . A3+E4 . . . C#3 . . . A3+E4 . . .", "B2 . . . E3+A3 . . . . . . . . . . .", "E3 . . . G3+D4 . . . B2 . . . G3+D4 . . .", "A2 . . . D3+G3 . . . . . . . . . . .",
        "G2 . . . B3+F#4 . . . D3 . . . B3+F#4 . . .", "G2 . . . A#3+E4 . . . . . . . . . . .", "F#2 . . . A3+D4 . . . A2 . . . A3+D4 . . .", "E3 . . . G3+D4 . . . A2 . . . . . . ."]
OLDR = {1: ". . . . . . A4 D5 F#5 . E5 D5 . B4 A4 .", 3: ". . . . . . . E5 C#5 . A4 C#5 E5 . F#5 .", 5: ". . . . . . B4 E5 F#5 . A5 F#5 D#5 . B4 .", 7: ". . . . . . D5 E5 G5 . A5 G5 E5 C#5 A4 .",
        9: ". . . . . . . D5 A#4 . G4 . A#4 D5 E5 .", 11: ". . . . . . . . B4+E5 . . A4+D5 - - . ."}
for i in range(12):
    x = b + i
    for k, L, ns in cells(OLDL[i], x): old(x * 4 + k * 0.25, 0.7 if len(ns) == 1 else 0.35, [N(q) for q in ns], (88 if k == 0 else 80) if len(ns) == 1 else 66, "" if len(ns) == 1 else "'")
    if i in OLDR:
        prev = None
        for k, L, ns in cells(OLDR[i], x):
            ps = [N(q) for q in ns]; t = x * 4 + k * 0.25; old(t, L * 0.25 + (0.12 if L == 1 else 0), ps, 84 + (10, -6, 4, -8)[k % 4] + (6 if prev and max(ps) - prev >= 4 else 0)); prev = max(ps)
        k0 = cells(OLDR[i], x)[0]; q = N(k0[2][0]); old(x * 4 + k0[0] * 0.25 - 0.08, 0.08, [q - 1], 70)      # 句の頭に、つぶした前打ち（古いピアノらしく）
    bs(x, ("R-----..R---..5-", "R-----......r-a-")[i % 2] if i < 11 else "R-----..R---....", 84 + i)
    if i >= 4 and i < 11: organ(x, 38 + i, L=4.0 if i % 2 == 0 else 3.6, lo=55, hi=72, n=3)
    dr(x, k=("X.....x...x.....", "X.....x.......x.")[i % 2] if i < 11 else "X.....x.X.......", s=("....o.......o...", "....x.....o.x..o")[i % 2] if i < 4 else ("....x..o....x...", "....x..o.o..x.o.")[i % 2] if i < 11 else "....x..o........", h=("..x...x...x...x." if i < 4 else "x.x.x.x.x.x.x.x.") if i < 11 else "x.x.x.x.........")
jump(b + 3, ". . . . . . . . . . . . . . A4 A5", v=-24); jump(b + 7, ". . . . . . . . . . . . . . A5 A4", v=-22)
# ---------- サビ1: 「ら」7回 → 答えの句（ふつうの和音） ----------
def kotae_bg(b, pats, lines, left_pat, bass_pat, v=88, n=3, dv=0, org=True, wide=False, hats="x.X.x.X.x.X.x.X.", kick=None, snare=None, src=(14, 15, 16, 17), left_syn=0.9, lo=59, hi=81, crash=False):
    """答えの句の伴奏（4小節）。右手の和音・左手・ベース・曲1の左手（シンセ）・ドラム"""
    for i in range(4):
        x = b + i
        if pats[i]: comp(x, pats[i], n, v + dv, lo, hi, line=lines[i])
        left(x, left_pat[i], 80 + dv, lo=38, oct_=dv >= 6); bs(x, bass_pat[i], 94 + dv)
        if left_syn: s1(x, "L", "left", src[i], left_syn, lo=38, hi=62)
        if org: organ(x, 52 + dv, L=4.0 if i < 3 else 3.6)
        if wide: pad(x, 54 + dv, 4.0 if i < 3 else 3.5, role="wide", up=12, lo=54, hi=72, mk=("", "<", "", ">")[i])
        dr(x, k=(kick or ("X..x....X.x.....", "X......x..x.....", "X..x....X.x...x.", "X......x..x....."))[i], s=(snare or ("....X..o....X..o", "....X..o.o..X...", "....X..o....X..o", "....X..o.oo.X.oo"))[i], h=hats, c="X..............." if i == 0 and crash else "")
b = B0["サビ1"]; GL[0] = 0.92; _kv.clear(); hook(b, 92, -2, jv=-4)
kotae_bg(b + 4, ("X--..x.X..x.X.x.", "X--.x..X--..x.X.", "X--..x.X..x.X.x.", "X-----..X--.x.oX"), ((0, 1, 0, 2, 1), (0, -1, 0, 1, 2), (0, 1, 2, 1, 0), (0, 1, 2, 3)), ("R---..5-8---5---", "R---..5-R---..a-", "R---..5-8---5---", "R-------R---5---"),
         ("R--..r8.R--5..a.", "R--..r..R-..5.a.", "R--..r8.R--5..a.", "R-----5-R--.8.a."), 84)
jump(b + 4, ". . . . . . . . . D5 D6 . . . . .", v=-10); jump(b + 6, ". . . . . . . . . B4 B5 . . . . .", v=-10); jump(b + 7, ". . . . . . . . . . . . A5 A6 E5 E6", v=-8)
# ---------- ふたの中: 早口。1小節に3拍歌って、4拍めに中から出てきたものが返事をする。5〜8小節めは「三本の糸」（同じ音が3つ、少しずつずれて鳴る）。9〜10小節めの「半歩 遅れる」は、伴奏も半拍遅れる ----------
b = B0["ふたの中"]; GL[0] = 0.8
FC = {0: ("x..X.o.x..X.o...", (0, 1, 0, 2)), 1: ("x..X.o.x..X.o...", (1, 0, 2, 1)), 2: ("x..X.o.x..X.o...", (0, 2, 1, 0)), 3: ("x..X.o.x..X.....", (1, 2, 0, 1)), 8: ("..x..X.o.x..X.o.", (0, 1, 0, 2)), 9: ("..x..X.o.x..X.o.", (1, 0, 2, 1)),
      10: ("x..X.o.xX..X.o.x", (0, 1, 2, 3, 2)), 11: ("X--..x.X--..x...", (0, 1, 2, 1))}
FB = ["R..r8..rR..r8.a.", "R..r8..rR.8.r.a.", "R..r8..rR..r8.a.", "R..r8..rR.8.r.c.", "R...8.r.R...8.a.", "R...8.r.R...8.c.", "R...8.r.R..r8.a.", "R-----r.R-8.r.a.", "..R..r8...R..r8.", "..R..r8...R..r8.", "R..r8..rR..r8.a.", "R--.R--.R-..8.a."]
for i in range(12):
    x = b + i
    bs(x, FB[i], 94)
    if i in FC: comp(x, FC[i][0], 3, 80, 57, 76, line=FC[i][1])
    else:                                                                              # 三本の糸: 同じ高さの音を3つ、少しずつずらして弾く（まんなかの1本が、いつも遅れる）
        for h, t0 in ((0, 0.0), (0, 1.0), (1, 2.0)):
            q = kv(2 * x + h, 1, 69, 79, mem="ito")[0]
            for j, (dt, w) in enumerate(((0.0, 0), (0.0 if i == 7 else 0.09, -10), (0.0 if i == 7 else 0.19, -5))): ev(("pR", "gR", "pR")[j] if j < 2 else "pL", x * 4 + t0 + dt, 0.3, q if j < 2 else q - 12, 88 + w + (6 if t0 == 0 else 0), "'")
        comp(x, "......x.....x...", 3, 70, 57, 74, line=(0, 1))
    left(x, ("R..5....R..5....", "R..5....R...5...")[i % 2] if i < 8 else "..R..5....R..5.." if i < 10 else "R..5....R..5...." if i == 10 else "R---5---R---5---", 72, lo=40)
    if i >= 4: s1(x, "L", "left", (5, 6, 7, 8, 9, 10, 11, 5)[i - 4], 0.74, lo=38, hi=62, pick=(lambda q: q >= 3 or q < 1))
    kp = ("X..x....X.x.....", "X..x..x...X..x..", "X..x....X.x...x.", "X..x..x...X.....")[i % 4] if i not in (8, 9) else "..X..x....X..x.."
    sp = ("....X..o.o..X..o", "....X..o....X.o.", "....X..o.o..X..o", "....X..o..o.X.oo")[i % 4] if i not in (8, 9) else "......X..o....X."
    if i == 7: kp, sp = "X.....x.X.......", "....X..o....X.XX"
    if i == 11: kp, sp = "X...X...X.......", "....X.......X..."
    dr(x, k=kp, s=sp, h="xxx.xxx.xxx.xxx." if i not in (8, 9, 11) else "x.x.x.x.x.x.x.x.", c="X..............." if i == 0 else "")
#   返事（4拍め）: 鉛筆＝ピアノの低い2音 / 羽根＝ガラスがふわりと上へ / 髪留め＝跳ぶシンセ / ほこり＝ぼやけたプラックと、音程が落ちるパッド
for i, s_ in ((0, "B2 B3"), (4, "E3 E4")): kL((b + i) * 4 + 3, 0.22, [N(s_.split()[0])], 96, "'"); kL((b + i) * 4 + 3.25, 0.22, [N(s_.split()[1])], 84, "'"); kL((b + i) * 4 + 3.5, 0.22, [N(s_.split()[0])], 90, "'")
for i, s_ in ((1, "E5 G#5 B5 D6"), (6, "C#5 E5 F#5 A5")):
    for j, q in enumerate(s_.split()): kR((b + i) * 4 + 3 + j * 0.25, 0.5 if j < 3 else 0.9, [N(q)], 70 + j * 5, g=1.0, pn=0)
jump(b + 2, ". . . . . . . . . . . . C#5 C#6 . A5", v=-2); jump(b + 5, ". . . . . . . . . . . . B4 B5 . D#5", v=-2); jump(b + 9, ". . . . . . . . . . . . . . G#4 G#5", v=-4); jump(b + 10, ". . . . . . . . . . . . B4 B5 D5 D6", v=0)
def hazy(b, s, v=84):
    """ぼやけたサインのプラック（音程が落ちるパッドと、いつも組で使う）"""
    for i, L, ns in cells(s, b):
        for q in ns: ev("hazy", b * 4 + i * 0.25, L * 0.25, N(q), v + (8 if i % 4 == 0 else 0 if i % 2 == 0 else -8) + jit(b * 4 + i * 0.25, N(q), 4))
def fall(b, t, L, names, v=100):
    """音程が落ちるパッド: のばしきって、はなしたあとに落ちる（そっぽを向く糸）"""
    for q in names.split("+"): ev("fall", b * 4 + t, L, N(q), v)
hazy(b + 3, ". . . . . . . . . . . . D#5 B4 F#4 D#4"); fall(b + 3, 2.0, 1.25, "D#4+A4", 104); fall(b + 7, 0.0, 3.0, "B3+D4+F#4", 96); hazy(b + 7, ". . . . . . . . . . . . E5 D5 A4 G4")
for i in (0, 1, 2, 4, 5, 6, 8, 9, 10):                                                 # 後ろで小さく回るプラック（和音の音だけ。歌のすき間が明るくなる）
    for half in (0, 1):
        ps = kv(2 * (b + i) + half, 3, 62, 81, mem="hz")
        for j, c in enumerate((2, 5) if half == 0 else (1, 4, 6)): ev("hazy", (b + i) * 4 + half * 2 + c * 0.25, 0.25, ps[(j + i) % 3], 56 + jit((b + i) * 4 + c, j, 5))
# ---------- 五円玉: 全員が1打ずつで止まり、あいた所で、ガラスの電子ピアノが高く光る ----------
b = B0["五円玉"]; GL[0] = 1.0
GO = {0: ". . . . . . . . . . . . . . F#5 A5", 1: "C#6 - . . . . . . . . . . E5 A5 C#6 E6", 2: "D6 - . . . . . . . . . . . . . .", 3: ". . . . . . . . . . . . . . . ."}
for i in range(4):
    x = b + i; kR(x * 4, 0.45, kv(2 * x, 4, 57, 78), 92, "'", g=0.9); kL(x * 4, 0.45, [base_of(2 * x, 38), base_of(2 * x, 38) + 12], 90, "'"); bs(x, "R-.............." if i < 3 else "R-....R-R-R-R-a-", 98)
    lick(x, GO[i], 74, g=1.0, pn=0) if i < 3 else None
    organ(x, (52, 56, 60)[i], L=3.8, n=3, lo=57, hi=76) if i < 3 else None
    dr(x, k="X..............." if i < 3 else "X.....x.X.x.X...", s="" if i < 3 else "..........x.XxXX", h=("", "....o...o...o...", "....x...x...x...", "x...x...x...x...")[i])
for j, t in enumerate((2.0, 2.5, 3.0, 3.5)): kR((b + 3) * 4 + t, 0.3, kv(2 * (b + 3) + 1, 3, 57, 76, mem="go"), 78 + j * 6, "'")
ev("fx", (b + 1) * 4 + 3.0, 1.0, N("D4"), 96)                                         # 五円玉が「ちりん」（この歌詞の所だけ）
# ---------- サビ2: 前半＝悲しい音のとなり（ベースが半音ずつ下がる）・後半＝うれしい音のとなり（ベースが上がって主和音に着く）。歌の旋律は同じ ----------
b = B0["サビ2"]; GL[0] = 0.95; _kv.clear(); hook(b, 98, 4)
for i in range(4):                                                                     # 悲しい: 右手はのばす和音とため息の2音。左手は半音ずつ下りる
    x = b + 4 + i; ps = kv(2 * x, 3, 57, 76); kR(x * 4, 1.9 if split(x) else 2.9, ps, 84, ">", roll=0.03, g=1.0)
    if split(x): kR(x * 4 + 2, 1.9, kv(2 * x + 1, 3, 57, 76), 80, ">", roll=0.03, g=1.0)
    lick(x, (". . . . . . . . . . . . . . F#5 E5", ". . . . . . . . . . . . . . . .", ". . . . . . . . . . . . . . F#5 E5", ". . . . . . . . . . . . G5 - E5 C#5")[i], 72, g=1.0, pn=0.8) if i != 1 else None
    left(x, ("R---5---t---5---", "R---5---R---5---", "R---5---t---5---", "R---5---R---5---")[i], 78, lo=38); bs(x, ("R-----..r.R---a.", "R-----..R---..a.", "R-----..r.R---a.", "R-----..R-..8.a.")[i], 94)
    pad(x, 58, 4.0, role="wide", up=12, lo=54, hi=72, mk=("", "<", "", ">")[i]); s1(x, "L", "left", (5, 6, 7, 8)[i], 0.8, lo=38, hi=62)
    dr(x, k=("X.....x...X.....", "X.....x.X.......", "X.....x...X..x..", "X.....x.X.x.....")[i], s=("....X.......X..o", "....X..o....X...", "....X.......X..o", "....X..o....X.xX")[i], h="x...x...x...x..." if i < 3 else "x.x.x.x.x.x.x.x.")
_kv.pop("ra", None); hook(b + 8, 100, 6, line=True, wide=True, hats="x.X.xoX.x.X.xoX.")
kotae_bg(b + 12, ("X..X..x.X..x.oX.", "X..X..x.X..x.oX.", "X..X..X.X..X..X.", "X--.X--.X---...."), ((0, 1, 2, 0, 1, 2), (0, 1, 0, 1, 2, 1), (0, 1, 2, 1, 2, 3), (0, 1, 2)), ("R---8-5-R---8-5-", "R---8-5-R---8-a-", "R---8-5-R---8-a-", "R---R---R---...."),
         ("R-8.r.8-R-8.r.a-", "R-8.r.8-R-8.r.a-", "R-8.r.8-R-8.r.a-", "R-8.R-8.R---...."), 92, n=3, dv=6, wide=True, hats="x.X.xoX.x.X.xoX.", kick=("X..x....X.x...x.", "X......x..x...x.", "X..x....X.x...x.", "X...X...X......."), snare=("....X..o.o..X..o", "....X..o.o..X.o.", "....X..o.oo.X.xx", "....X..xX......."))
for i in range(3): s1(b + 12 + i, "R", "riff", (13, 14, 15)[i], 0.72, hi=89)
jump(b + 12, ". . . . . . . . . D5 D6 . . . . .", v=2); jump(b + 14, ". . . . . . . . . F#5 F#6 . . . . .", v=2)
x = b + 15                                                                             # 最後の小節: 2拍半で止まる（音の種類が減って、耳をすます場面へ）
for inst in ("kick", "snare", "hihat"): GRID[inst] = {k: c for k, c in GRID[inst].items() if not (x * 16 + 10 <= k < x * 16 + 16)}
for role in ("left", "organ", "wide"): ROLES[role] = [(t, min(L, x * 4 + 2.75 - t), p, v, mk) for t, L, p, v, mk in ROLES[role] if not (x * 4 + 2.5 <= t < x * 4 + 4)]
# ---------- 耳: 「人に 合わせてばかり」。伴奏の和音が、歌のリズムにそっくり合わせて動く（旋律はなぞらない）。5小節めから、自分の足で歩き出す ----------
b = B0["耳"]; GL[0] = 0.6
for s, k, p, d in VOC:
    if (b * 4 <= s < (b + 4) * 4): kR(s, d - 0.05, kv(int(s // 2), 3, 52, 71, mem="mimi"), 66 + (6 if s % 1 == 0 else 0), "")
for i in range(8):
    x = b + i
    if i < 4:
        left(x, ("R-------5-------", "R-------5---8---", "R-------5-------", "R-------R-------")[i], 74, lo=38)
        if i >= 2: bs(x, "R-------------..", 84); organ(x, 36 + i * 3, n=3, lo=55, hi=74)
        dr(x, h=("", "", "x...x...x...x...", "x...x...x.x.x.x.")[i], k="" if i < 2 else "X...............", s="" if i < 3 else "............o...")
    elif i < 7:
        for q in range(8 if i > 4 else 8):                                             # 8分で、上の音が1段ずつ上がっていく
            h = 2 * x + (1 if q >= 4 else 0); ps = kv(h, 3, 57, 79, mem="mimi2"); kR(x * 4 + q * 0.5, 0.42, revoice(h, ps, (0, 1, 0, 1)[q % 4] + (i - 4) // 2, 57, 79), 74 + (i - 4) * 5 + (12 if q in (0, 3, 6) else 0), "'" if q not in (0, 3, 6) else "", g=0.9)
        left(x, "R---R-5-R---R-a-", 80 + (i - 4) * 4, lo=38); bs(x, ("R--..r8.R--..r.a", "R--..r8.R--..r.a", "R--.r.8.R-r.8.a.")[i - 4], 92 + (i - 4) * 2); organ(x, 46 + (i - 4) * 5); s1(x, "L", "left", (9, 10, 11)[i - 4], 0.82, lo=38, hi=62)
        dr(x, k=("X..x....X.x.....", "X..x....X.x...x.", "X...X...X...X.X.")[i - 4], s=("....X..o....X..o", "....X..o.o..X..o", "....X..o..o.X.xx")[i - 4], h="x.x.x.x.x.x.x.x.")
    else:                                                                              # 最後の小節: 「う」で全員が止まり、息をのむ
        kR(x * 4, 1.8, kv(2 * x, 4, 57, 79), 100, ">", g=1.0); left(x, "R-------........", 92, lo=38, oct_=True); bs(x, "R-------........", 98); organ(x, 60, L=1.9); dr(x, k="X.....x.........", s="X...............", c="X...............")
# ---------- ひみつ: ぴたり合うのは、はなれた同じ音だけ。ここの伴奏は、同じ名前の音（オクターブ）しか鳴らない。5・10小節めは、歌が休んで、その音が返事をする ----------
b = B0["ひみつ"]
def octs(b_, seq, name):
    """同じ名前の音だけを、はなれた高さで鳴らす。seq: (拍, オクターブの番号, 長さ, 強さ)"""
    for t, o, L, v in seq: p = N(f"{name}{o}"); ev("pL" if p < 60 else "pR", b_ * 4 + t, L, p, v + jit(b_ * 4 + t, p, 3), ">" if L >= 1.5 else "")
OC = [("D", ((0, 2, 3.9, 98), (0, 3, 3.9, 84), (3.0, 5, 0.9, 76))), ("D", ((0, 2, 3.9, 92), (1.5, 4, 2.4, 78), (3.5, 6, 0.6, 68))), ("B", ((0, 1, 3.9, 96), (0, 2, 3.9, 82), (2.5, 4, 1.4, 76))), ("B", ((0, 2, 3.9, 90), (1.5, 3, 2.4, 78))),
      ("B", ((0, 1, 3.9, 98), (0.5, 2, 3.4, 86), (1.0, 3, 2.9, 84), (1.5, 4, 2.4, 86), (2.0, 5, 1.9, 88), (2.5, 6, 1.4, 84), (3.0, 5, 0.9, 72), (3.5, 4, 0.5, 66))),
      ("G", ((0, 1, 3.9, 96), (0, 2, 3.9, 84), (3.0, 4, 0.9, 74))), ("G", ((0, 2, 3.9, 92), (2.75, 5, 1.2, 78))), ("E", ((0, 2, 3.9, 96), (0, 3, 3.9, 82), (2.5, 5, 1.4, 74))), ("A", ((0, 1, 3.9, 98), (0, 2, 3.9, 84), (2.0, 4, 1.9, 76))),
      ("A", ((0, 1, 3.9, 102), (0.5, 2, 3.4, 88), (1.0, 3, 2.9, 88), (1.5, 4, 2.4, 90), (2.0, 5, 1.9, 92), (2.5, 6, 1.4, 88), (3.0, 5, 0.9, 76), (3.5, 4, 0.5, 68)))]
for i, (n_, seq) in enumerate(OC): octs(b + i, seq, n_)
#   オルガンも、はなれた同じ音だけを、まっすぐのばす（はじまりの2つの音とちがって、少しもゆれない）。人数はへらすが、音は小さくしない
for t_, L_, qs in ((0, 7.9, "D3 D4"), (8, 11.9, "B2 B3"), (20, 7.9, "G2 G3"), (28, 3.9, "E3 E4"), (32, 7.9, "A3 A4"), (40, 3.9, "G2 G3")):
    for q in qs.split(): ev("organ", b * 4 + t_, L_, N(q), 82, "")
jump(b + 4, ". . . . . . . . . . . . B4 B5 B6 B5", v=-10); jump(b + 9, ". . . . . . . . . . . . A4 A5 A6 A5", v=-8)      # 返事の終わりは、跳ぶシンセ（ずっとオクターブで跳んでいた、この音のひみつ）
#   「ななつ のぼれば」: 歌が レ から7つの音をのぼるあいだ、ガラスの電子ピアノは、高い レ から7つの音をおりてくる。「また」で、2つが同じ レ に出会う
for i, q in enumerate(("D6", "C#6", "B5", "A5", "G5", "F#5", "E5", "D5")): kR((b + 10) * 4 + i * 0.5, 0.5 if i < 7 else 1.9, [N(q)], 78 + i * 2 + (4 if i % 2 == 0 else 0), "" if i < 7 else ">", g=1.0, pn=0)
for i, (lo_, up_) in enumerate(((("G1", "G2"), ()), (("F#1", "F#2"), ("D4", "A4")), (("E2", "E3"), ("G3", "B3", "D4")), (("A1", "A2"), ("G3", "D4", "E4")))):         # 11小節めから、ほかの音が1つずつ帰ってくる
    x = b + 10 + i
    for j, q in enumerate(lo_): kL(x * 4, 3.9, [N(q)], 96 - j * 10, ">")
    for j, q in enumerate(up_): kR(x * 4 + 1 + j * 0.5, 2.9 - j * 0.5, [N(q)], 82 + j * 4 + i * 2, ">", g=0.8)
    if i >= 1: organ(x, 50 + i * 5, L=4.0 if i < 3 else 3.5, n=3, lo=55, hi=74)
bs(b + 12, "R---------------", 78); bs(b + 13, "R-----------....", 82); dr(b + 12, k="x.......x......."); dr(b + 13, k="x...x...x.......", h="..o...o...o.....")
# ---------- ただいま: 石の階段の靴の音（4分の低い足音と、1段ずつ上がる左手）→「ただいま」で、2台めのキーボード（ガラス）と、2人めの声が、右から入ってくる ----------
b = B0["ただいま"]; GL[0] = 0.0; _kv.clear()
STAIR = ["D3 . . . F#3 . . . A3 . . . D4 . . .", "C#3 . . . E3 . . . A3 . . . C#4 . . .", "B2 . . . D3 . . . F#3 . . . B3 . . .", "F#2 . . . C#3 . . . E3 . . . A3 . . ."]
for i in range(8):
    x = b + i
    if i < 4:
        for k, L, ns in cells(STAIR[i], x): kL(x * 4 + k * 0.25, 0.42, [N(ns[0])], 84 + k // 4 * 2, "'")
        comp(x, "..x...x...x...x.", 3, 60 + i * 3, 57, 76, line=(0, 1, 0, 2)); bs(x, "R---....R---....", 84 + i * 2); organ(x, 34 + i * 3, n=3, lo=55, hi=74)
        dr(x, k="X...x...X...x...", h=("", "..o...o...o...o.", "..x...x...x...x.", "x.x.x.x.x.x.x.x.")[i], s=("", "", "............o...", "....o.......x..o")[i])
    else:
        GL[0] = 1.0; j = i - 4
        comp(x, ("X-----x-X--x--x-", "X-----x-X--x--x-", "X--x--X-X--x--X-", "X--X--X-X-X-X-X-")[j], 3, 82 + j * 4, 59, 81, line=((0, 1, 0, 1, 2), (0, 1, 2, 1, 0), (0, 1, 2, 1, 2, 3), (0, 1, 0, 1, 2, 1, 2))[j])
        left(x, ("R---5---8---5---", "R---5---8---5-a-", "R---5-8-R---5-a-", "R---R---R-R-R-R-")[j], 82 + j * 3, lo=38, oct_=j >= 2); bs(x, ("R--..r8.R--..r8.", "R--..r8.R--..ra.", "R--..r8.R--..ra.", "R-R-R-R-R-R-R-R-")[j], 92 + j * 2)
        s1(x, "L", "left", 5 + j, 0.8 + j * 0.04, lo=38, hi=62); organ(x, 50 + j * 4); pad(x, 46 + j * 5, 4.0, role="wide", up=12, lo=54, hi=72, mk="<" if j == 0 else "")
        dr(x, k=("X..x....X.x.....", "X..x....X.x...x.", "X..x....X.x...x.", "X...X...X...X...")[j], s=("....X..o....X..o", "....X..o.o..X..o", "....X..o.o..X..o", "....X...xoxoXxXx")[j], h="x.x.x.x.x.x.x.x.", c="X..............." if j == 0 else "")
# ---------- 十二: 調律する順番（4度上がる・5度下がる をくり返す）で、12の調を1小節ずつ回る連弾。1〜4＝1小節ずつ交代・5〜8＝半分ずつ交代・9〜12＝2人いっしょ・13＝元の調のドミナントで、いっきにかけ上がる ----------
b = B0["十二"]; KEY12 = [9, 2, 7, 0, 5, 10, 3, 8, 1, 6, 11, 4]
DEG = {"1": 0, "2": 2, "3": 4, "4": 5, "5": 7, "6": 9, "7": 11, "8": 12, "9": 14, "10": 16, "11": 17, "12": 19, "13": 21, "15": 24, "17": 28, "0": -5, "-6": -3}
def deg(b_, i, s, base, v=90, who="P", g=None):
    """その調の何番めの音か、で書いた句（16マス）。base: 主音のいちばん低い高さ"""
    r = base + ((KEY12[i] - base) % 12); prev = None
    for k, L, ns in cells(s, b_):
        ps = [r + DEG[q] for q in ns]; w = v + (12, -8, 2, -10)[k % 4] + (5 if prev is not None and max(ps) - prev >= 5 else 0); prev = max(ps)
        kR(b_ * 4 + k * 0.25, L * 0.25 - (0 if L == 1 else 0.03), ps, w, ">" if L >= 4 else "", g=1.0 if who in "GB" else 0, pn=1.0 if who in "PB" else 0)
TOI = "5 . 8 9 . 10 . 9 8 . 5 6 . 8 5 3"                                               # 問い（ピアノ・左）と、答え（ガラス・右）。どの調でも、同じ形
KOTAE = "10 . 9 8 . 9 . 12 10 . 8 9 . 8 6 5"
for i in range(12):
    x = b + i
    if i < 4: deg(x, i, TOI if i % 2 == 0 else KOTAE, 57, 96, "P" if i % 2 == 0 else "G"); comp(x, "..x...x...x..x..", 3, 58, 55, 74, line=(0, 1), g=0.0 if i % 2 else 1.0, pn=1.0 if i % 2 else 0.0, mem="du")
    elif i < 8:
        deg(x, i, ("5 . 8 9 . 10 9 8 . . . . . . . .", "8 . 10 12 . 10 9 8 . . . . . . . .")[i % 2], 57, 98, "P"); deg(x, i, (". . . . . . . . 12 . 10 9 . 10 8 5", ". . . . . . . . 10 . 9 8 . 5 6 8")[i % 2], 57, 98, "G")
        for h in (0, 1): kR(x * 4 + 2 * h, 0.4, kv(2 * x, 3, 53, 71, mem="du"), 66, "'", g=1.0 if h == 0 else 0, pn=0.0 if h == 0 else 1.0)
    else: deg(x, i, ("8+10 5 8 9 10+12 8 9 10 12+15 10 9 8 10 9 8 5", "10+12 8 10 12 13 12 10 8 9 10 12 10 9 8 6 5")[i % 2], 57, 96 + (i - 8) * 2, "B")
    r3 = N("F3") + ((KEY12[i] - 5) % 12)                                                # 跳ぶシンセ: その調の主音を、オクターブで確かめる
    for k, d_, w in ((0, 12, 0), (1, 24, 4), (3, 12, -6)) if i < 8 else ((0, 12, 0), (1, 24, 4), (3, 12, -6), (8, 24, 0), (9, 12, -4), (11, 24, 2)): ev("jump", x * 4 + k * 0.25, 0.25, r3 + d_, 92 + w + jit(x * 4 + k, i, 4))
    lb = 29 + ((KEY12[i] - 5) % 12); p_ = ("R--..r8.R-..8.5.", "R--..r8.R-.8.r5.", "R-8.r.8-R-8.r.5-")[i // 4]     # ベースは、調律師が合わせていく順番の音をそのまま（ファ1〜ミ2 の中で、4度上・5度下）
    k = 0
    while k < 16:
        ch = p_[k]
        if ch in ".-": k += 1; continue
        L = 1
        while k + L < 16 and p_[k + L] == "-": L += 1
        ev("bass", x * 4 + k * 0.25, L * 0.25 - 0.04, lb + {"R": 0, "r": 0, "8": 12, "5": 7}[ch], 94 + (12 if ch == "R" else 0) + i // 2); k += L
    kL(x * 4, 0.9, [lb + 12], 84); kL(x * 4 + 2, 0.9, [lb + 19], 76)
    organ(x, 40 + i * 2); 
    if i >= 4: pad(x, 44 + i * 2, 4.0, role="wide", up=12, lo=54, hi=72)
    dr(x, k=("X..x....X.x.....", "X......x..x.....", "X..x....X.x...x.", "X......x..x...x.")[i % 4] if i < 8 else "X...X...X...X...", s=("....X.......X..o", "....X..o....X...", "....X..o....X..o", "....X..o..o.X.oo")[i % 4] if i < 4 else ("....X..o.o..X..o", "....X..o.o..X.o.", "....X..o.o..X..o", "....X..o.oo.X.xX")[i % 4],
       h="x.x.x.x.x.x.x.x." if i < 4 else "x.X.x.X.x.X.x.X." if i < 8 else "xxX.xxX.xxX.xxX.", c="X..............." if i in (0, 8) else "")
x = b + 12                                                                             # イの和音で、低いラから4オクターブをかけ上がる（左手 → 右手 → 2人）
RUN = ["A2", "D3", "E3", "G3", "A3", "D4", "E4", "G4", "A4", "C#5", "E5", "G5", "A5", "C#6", "E6", "G6"]
for q, s_ in enumerate(RUN): (kL(x * 4 + q * 0.25, 0.3, [N(s_)], 84 + q * 2) if q < 5 else kR(x * 4 + q * 0.25, 0.3, [N(s_)], 84 + q * 2, g=1.0)); ev("jump", x * 4 + q * 0.25, 0.25, N(s_) + (12 if q < 12 else 0), 72 + q * 2)
bs(x, "R---R---R-R-R-R-", 100); organ(x, 62); pad(x, 60, 4.0, role="wide", up=12, lo=54, hi=72, mk="<"); dr(x, k="X...X...X...X...", s="X...X...X.X.XXXX", h="x...x...x...x...")
# ---------- ラスサビ: 全員。「となりに あなたが いるだけで」→「ずれて いるのは だめじゃない」→ 1小節に1つの和音で、ラをのばしたまま「ふたりの しるし」へ ----------
b = B0["ラスサビ"]; GL[0] = 1.0; _kv.clear(); HB = "x.X.xoX.x.X.xoX."
hook(b, 102, 8, wide=True, hats=HB)
kotae_bg(b + 4, ("X.oX.oX.oX.oX.X.", "X.oX.oX.X.oX.oX.", "X.oX.oX.oX.oX.X.", "X..X..X.X-X-X---"), ((0, 1, 2, 1, 0, 1), (0, -1, 0, 1, 2, 1), (0, 1, 0, 2, 1, 2), (0, 1, 2, 1, 2, 3)), ("R---8-5-R---8-5-", "R---8-5-R---8-a-", "R---8-5-R---8-a-", "R---R---R-R-R-a-"),
         ("R-8.r.8-R-8.r.a-", "R-8.r.8-R-8.r.a-", "R-8.r.8-R-8.r.a-", "R-8.r.8-R-R-R-a-"), 94, n=3, dv=8, wide=True, hats=HB, kick=("X..x....X.x...x.", "X......x..x...x.", "X..x....X.x...x.", "X......x..x.X.x."), snare=("....X..o.o..X..o", "....X..o.o..X.o.", "....X..o.o..X..o", "....X..o..o.X.xX"))
for i in range(4): s1(b + 4 + i, "R", "riff", (13, 14, 15, 16)[i], 0.74, hi=89)
jump(b + 4, ". . . . . . . . . D5 D6 . . . . .", v=2); jump(b + 6, ". . . . . . . . . F#5 F#6 . . . . .", v=2)
_kv.pop("ra", None); hook(b + 8, 104, 10, line=True, wide=True, hats=HB, last=False)
for i in range(2):                                                                     # 「ずれて いるのは だめじゃない」: 2小節だけ、ドラムを半分の速さにして、言葉を前に出す（音の種類は減らさない）
    x = b + 12 + i; comp(x, ("X-----x-X-----x-", "X-----x-X-----x-")[i], 4, 90, 57, 79, line=(0, 1, 2, 1)); left(x, ("R-------8---5---", "R-------R---8---")[i], 88, lo=38, oct_=True); bs(x, ("R-------R-----a-", "R-------R---r-a-")[i], 100); organ(x, 62); pad(x, 62, 4.0, role="wide", up=12, lo=54, hi=72)
    dr(x, k=("X.......x.x.....", "X......xx.x.....")[i], s=("........X.......", "........X....o.o")[i], h="x...x...x...x...", c="X..............." if i == 0 else ""); s1(x, "L", "left", 13 + i, 0.9, lo=38, hi=62)
for i in range(2):                                                                     # 「ふたつ あるから ゆれるんだ」: もどって、さらに上へ
    x = b + 14 + i; comp(x, ("X.oX.oX.oX.oX.X.", "X..X..X.X-X-X-X-")[i], 4, 96, 57, 81, line=((0, 1, 2, 1, 2, 3), (0, 1, 2, 1, 2, 3, 2))[i]); left(x, ("R---8-5-R---8-a-", "R---8-5-R---5---")[i], 88, lo=38, oct_=True); bs(x, ("R-8.r.8-R-8.r.a-", "R-8.r.8-R-8.5.a-")[i], 102); organ(x, 62); pad(x, 62, 4.0, role="wide", up=12, lo=54, hi=72)
    s1(x, "L", "left", 15 + i, 0.94, lo=38, hi=62); s1(x, "R", "riff", 15 + i, 0.76, hi=89); dr(x, k=("X..x....X.x...x.", "X...X...X...X...")[i], s=("....X..o.o..X..o", "....X..o..o.X.XX")[i], h=HB)
#   さいごの8小節（別の和音・1小節に1つ）: 低い「ラ」から上へ広がる分散和音。ドラムは大きく、後ろへいくほど細かく
b2 = b + 16
for i in range(8):
    x = b2 + i; h = 2 * x
    if i < 6:
        ps = kv(h, 4, 57, 81, mem="big"); a_, b_, c_, d_ = ps; fig = (a_, c_, b_, d_, c_, b_, d_, c_) if i % 2 == 0 else (d_, b_, c_, a_, b_, c_, d_, c_)
        for q in range(16): kR(x * 4 + q * 0.25, 0.3, [fig[q % 8]] + ([d_ - 12] if q % 8 == 0 else []), 78 + i * 2 + (14 if q % 4 == 0 else 2 if q % 2 == 0 else -6))
        left(x, ("R---5---8---5---", "R---5---8---5-a-")[i % 2], 88, lo=38, oct_=True); bs(x, ("R-----..r-R---a-", "R-----..r-R---a-", "R--..r8.R--..ra-", "R--..r8.R--..ra-", "R-8.r.8-R-8.r.a-", "R-8.r.8-R-8.r.a-")[i], 102)
        dr(x, k=("X.......x.x.....", "X......x..x.....", "X..x....X.x.....", "X..x....X.x...x.", "X...X...X...X...", "X...X...X...X...")[i], s=("........X.......", "........X....o.o", "....X.......X..o", "....X..o.o..X.o.", "....X..o.o..X..o", "....X..o.oo.X.xx")[i], h=("x...x...x...x...", "x.x.x.x.x.x.x.x.", "x.X.x.X.x.X.x.X.", "x.X.x.X.x.X.x.X.", HB, HB)[i], c="X..............." if i in (0, 4) else "")
        s1(x, "L", "left", 13 + i, 0.9, lo=38, hi=62)
    elif i == 6:                                                                       # 「しる」: イの和音。後ろの2拍で、ミがファになる（あと半音）
        for q in range(8): kR(x * 4 + q * 0.5, 0.46, kv(h + q // 4, 4, 57, 81, mem="big"), 92 + q * 2, g=1.0)
        left(x, "R---R---R---R---", 94, lo=38, oct_=True); bs(x, "R-R-R-R-R-R-R-R-", 104); dr(x, k="X...X...X...X...", s="X...X...X.X.XXXX", h="x...x...x...x...")
    else:                                                                              # 「し」: 主和音。ここで1回だけ、いちばん高い音。全員で1打して、そのままのばす
        kR(x * 4, 3.9, [N(q) for q in ("D4", "A4", "D5", "F#5", "A5")], 106, ">", roll=0.012, g=1.0); kL(x * 4, 3.9, [N("D2"), N("A2"), N("D3")], 102, ">"); bs(x, "R---------------", 106); dr(x, k="X...............", s="X...............", c="X...............")
        jump(x, "A5 A6 . A4 A5 . A5 A6 - - . . . . . .", v=2)
    organ(x, 62 + i if i < 7 else 66, L=4.0); pad(x, 64 + i if i < 7 else 68, 4.0, role="wide", up=12, lo=54, hi=72, mk=">" if i == 7 else "")
    if i < 7: ev("jump", x * 4 + 3, 0.25, N("A5"), 84); ev("jump", x * 4 + 3.25, 0.25, N("A6"), 90); ev("jump", x * 4 + 3.75, 0.25, N("A5"), 78)      # ずっと鳴っているラ
# ---------- のこり: 2つの「ラ」だけ（うなりの音は --after で足す）。はじめの場面の答え。ゆれを1つだけ残して、ゆれの谷で消える ----------
b = B0["のこり"]; GL[0] = 0.8
for i, (t, L, ps, v) in enumerate(((3, 0.9, "A5", 54), (4 + 3, 0.9, "A3 A4", 50), (12 + 3, 0.9, "A5 A6", 48), (20 + 2.0, 1.9, "D4 F#4 A4", 58), (28 + 0.0, 3.6, "D3 A3", 56), (28 + 1.0, 2.8, "E4 A4", 50))):
    for j, q in enumerate(ps.split()): kR(b * 4 + t + j * 0.5, L, [N(q)], v + j * 3, ">", g=1.0 if i in (0, 2, 3) else 0.0, pn=0.0 if i in (0, 2) else 0.9)
for i, v in ((4, 40), (6, 42)): organ(b + i, v, L=7.6, n=3, lo=57, hi=74)
for t_, L_, v in ((0, 7.7, 100), (8, 7.7, 94), (16, 7.7, 96), (24, 15.0, 102)): ev("tune", b * 4 + t_, L_, N("A4"), v)              # わたしの「ラ」と、あなたの「ラ」（2本めは --after で足す）
# ================= 重ねる声 =================
#   はじめは、ずっとひとりの声。サビ2の「ら」に1オクターブ下の声（はなれた同じ音）。2人めの声（duet・右）は、「ただいま」で、はじめて入ってくる。「ううん」は、2人めの声が答える
VT = {"maj9": (4, 7, 11), "maj7": (4, 7, 11), "maj7#11": (4, 11, 2), "m9": (0, 3, 7), "m11": (0, 3, 7, 5), "m7": (0, 3, 7), "9": (0, 4, 7), "7": (0, 4, 7), "7#5": (0, 4, 8), "add9": (0, 4, 7), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9), "7sus4": (0, 5, 7), "sus2": (0, 2, 7), "": (0, 4, 7), "m7b5": (0, 3, 6), "dim7": (0, 3, 6)}
COST = {3: 0, 4: 0, 5: 1.2, 6: 5, 7: 2.4, 8: 0.6, 9: 0.6}
def harm(p, h, side, prev, main=None, short=False, lo=N("A3"), hi=N("F5")):
    """p の下（side=-1）か上（+1）に重ねる音を1つ選ぶ。和音の3つの音から、3度・6度を先に。main: 本線（p がもう重ねた声のとき）。本線と2度・7度・半音にならない音だけ"""
    if short and main is None: return next(q for q in (p + side * 3, p + side * 4, p + side * 2) if q % 12 in KEYH[h])      # 細かい音は、調の音の3度
    pcs = allow(h, VT); best = None
    for d in range(3, 10):
        q = p + side * d
        if not lo <= q <= hi or q % 12 not in pcs or (main is not None and abs(main - q) % 12 in (0, 1, 2, 6, 10, 11)): continue
        c = COST[d] + (0.18 * abs(q - prev) if prev is not None else 0)
        if best is None or c < best[0]: best = (c, q)
    if best: return best[1]
    if main is not None: return main - 12 if side < 0 or main + 12 > hi else main + 12
    return next(q for q in (p + side * 3, p + side * 4, p + side * 5) if q % 12 in KEYH[h])
HV = {"duet": [], "oct": [], "v2": [], "la": []}; PV = dict.fromkeys(HV); _last = -9
def add(hh, s, k, q, d): HV[hh].append((s, k, q, d)); PV[hh] = q
def is_ra(s, k):
    n_, i, *_ = where(min(int(s // 4), TOTAL - 1)); return k == "ら" and n_ in ("サビ1", "サビ2", "ラスサビ") and i % 8 < 4 and i < 16
KEEP = []; GUIDE = {}                                                                 # ラスサビの2回めの「ら」: 2人めの声は「あ」で、和音の3度と7度をたどって下りる
for j_, q_ in enumerate(("F#4", "F#4", "E4", "E4", "D4", "D4", "C#4")): GUIDE[round((B0["ラスサビ"] + 8) * 4 + (j_ // 2) * 4 + (0 if j_ % 2 == 0 else 1.75), 4)] = N(q_)
for s, k, p, d in VOC:
    b_ = min(int(s // 4), TOTAL - 1); n_, i, *_ = where(b_); h_ = 2 * b_ + (1 if s % 4 >= 2 - 1e-6 else 0)
    if s - _last > 1.0: PV.update(dict.fromkeys(HV))                                   # 句が切れたら、つながりを考えない
    _last = s + d
    if n_ == "のこり" and i == 3: add("duet", s, k, p, d); continue                       # 「ううん」は、2人めの声だけが歌う
    KEEP.append((s, k, p, d))
    if is_ra(s, k):
        if (n_ == "サビ2" and i >= 8) or n_ == "ラスサビ": add("oct", s, k, p - 12, d)
        if n_ == "ラスサビ" and i >= 8: add("duet", s, "あ", GUIDE[round(s, 4)], d)
        continue
    short = d < 0.5
    if n_ == "サビ2" and i >= 11: add("v2", s, k, harm(p, h_, -1, PV["v2"], short=short), d)
    elif n_ == "ただいま" and i >= 4: add("duet", s, k, harm(p, h_, -1, PV["duet"], short=short), d)
    elif n_ == "ラスサビ":
        q = harm(p, h_, -1, PV["duet"], short=short); add("duet", s, k, q, d)
        if i >= 11 and not short: add("v2", s, k, harm(p, h_, 1, PV["v2"], hi=N("G#5")) if p <= N("C#5") else harm(q, h_, -1, PV["v2"], main=p), d)
    elif n_ == "のこり" and i >= 4: add("duet", s, k, harm(p, h_, -1, PV["duet"], short=short), d)
VOC[:] = KEEP
for i in range(7): HV["la"].append(((B0["ラスサビ"] + 16 + i) * 4, "ら", N("A4"), 3.5)); HV["oct"].append(((B0["ラスサビ"] + 16 + i) * 4, "ら", N("A3"), 3.5))      # さいごの8小節: 「ラ」は、ずっと鳴っている
HV["oct"].sort()
def notes_of(vs):
    out = []; t = 0.0
    def rest(g):
        while g > 1e-6: out.append(f"R:{fmt(min(g, 16))}"); g -= min(g, 16)
    for s, k, q, d in sorted(vs): rest(s - t); out.append(f"{nm(q)}:{fmt(d)}:{k}"); t = s + d
    rest(TOTAL * BEATS - t); return " ".join(out)
if not VOCAL:                                                                        # 伴奏だけの版: 歌だけが旋律をになう所は、ガラスの電子ピアノが弾く（一音の言葉・ひみつ・のこり）
    for s, k, p, d in VOC + (HV["duet"] if True else []):
        n_, i, *_ = where(int(s // 4))
        if n_ == "ひみつ" or (n_ in ("一音", "のこり") and ((s, k, p, d) in VOC or i == 3)): ev("neon", s, d, p, 86 if d >= 1 else 78, ">" if d >= 1 else "")
# ================= パートにする =================
SP = [{"type": "plate", "mix": 0.2, "size": 2.6, "tone": -0.1, "predelay": 15, "lowcut": 350}]
FAR = [{"type": "plate", "mix": 0.3, "size": 3.0, "tone": -0.15, "predelay": 25, "lowcut": 400}]
KEYFX = [{"type": "plate", "mix": 0.14, "size": 2.2, "tone": 0.0, "predelay": 12, "lowcut": 350}]
HZ1 = [{"type": "filter", "kind": "highpass", "freq": 160, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5}, {"type": "plate", "mix": 0.38, "size": 2.8, "tone": -0.2, "predelay": 25, "lowcut": 300}, {"type": "widen", "mix": 0.6}]      # ぼやけたプラックと落ちるパッドは、いつも空間の響きと組で使う（hazy_lib.py と同じ形）
HZ2 = [{"type": "filter", "kind": "highpass", "freq": 160, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6}, {"type": "plate", "mix": 0.45, "size": 3.6, "tone": -0.3, "predelay": 15, "lowcut": 200}, {"type": "widen", "mix": 0.75}]
#   役: (名前, 音色, 楽器, volume, gainDb, fx, ステムを分ける名前, 左右の並び, ほか)。ステムの名前に keys・bass を入れると、ミックスで和音・ベースの役になる。ピアノは左より（わたし）・ガラスは右より（あなた）
SPEC = {"pR": ("ピアノの右手", None, "piano", 0.2, 0, KEYFX, "piano-keys", (-0.1, -0.24, 0.02, -0.18, -0.06, -0.3)),
        "pL": ("ピアノの左手", None, "piano", 0.2, 0, KEYFX, "piano-keys", (-0.2, -0.3, -0.12)),
        "oldR": ("古いピアノの右手", None, "piano", 0.2, 0, KEYFX, "oldpiano-keys", (-0.06, -0.2, 0.08)), "oldL": ("古いピアノの左手", None, "piano", 0.2, 0, KEYFX, "oldpiano-keys", (-0.22, -0.3, -0.14)),
        "tune": ("調律する人の「ラ」", None, "piano", 0.2, 0, KEYFX, "unari", (0.0,)),
        "gR": ("ガラスの電子ピアノ", "kfbDxGlassEp", "lead", 0.1, -2, KEYFX, "glass-keys", (0.18, 0.3, 0.04, 0.24, 0.1, 0.36)),
        "neon": ("歌のかわりのガラスの電子ピアノ", "kfbDxGlassEp", "lead", 0.1, 4, FAR, "neon-lead", (0.0,)),
        "organ": ("かわいいオルガン（のばす）", "kfbCharmOrgan", "lead", 0.09, 0, SP, "organ-keys", (-0.35, 0.35, -0.12, 0.12)),
        "jump": ("跳ぶシンセ", "kfbPulseGlide", "lead", 0.11, 2, SP, "jump", (0.06,)), "jump2": ("跳ぶシンセの重ね", "kfbPulseGlide", "lead", 0.11, -1, SP, "jump", (-0.16, 0.26)),
        "riff": ("曲1の右手（歌の下）", "kfbPulseGlide", "lead", 0.07, 0, SP, "riff", (-0.12, 0.12, -0.28, 0.28, 0.0)), "left": ("左手の刻み", "kfbPulseGlide", "lead", 0.09, 2, SP, "left-keys", (-0.14, 0.1, -0.26)),
        "hazy": ("ぼやけたサインのプラック", "kfbHazySinePluck", "lead", 0.09, 0, HZ1, "hazy-keys", (0.0, 0.3, -0.3)), "fall": ("音程が落ちるパッド", "kfbVelocityFallPad", "lead", 0.06, 0, HZ2, "fall-pad", (0.0, -0.3, 0.3)),
        "wide": ("広がる和音", "kfbSawKeys", "lead", 0.075, 4, FAR, "wide-pad", (-0.75, 0.75, 0.0)),
        "bass": ("ベース", "kfbDxFmBass", "bass", 0.24, 0, [], "", (0.0,)), "bass2": ("ベースの上の音", "kfbRubberBass", "bass", 0.2, 0, [{"type": "filter", "kind": "highpass", "freq": 230, "q": 0.7}], "top-bass", (0.0,)),
        "fx": ("五円玉の音", "kfbKeyFx", "lead", 0.12, 0, KEYFX, "keyfx", (0.2,))}
ROLES["bass2"] = list(ROLES["bass"])                                                  # ベースは2種類を重ねる: 低い所＝FM のベース・輪郭（230Hz より上だけ）＝ゴムのベース
GAIN = json.loads(os.environ.get("GAIN", "{}"))                                      # ためし用: 役ごとの上げ下げ
def track_notes(evs):
    out = []; t = 0.0
    for s, d, p, v, mk in evs:
        gap = s - t
        while gap > 1e-6: out.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)
        out.append(f"{nm(p)}:{fmt(d)}{mk}%{v}"); t = s + d
    gap = TOTAL * BEATS - t
    while gap > 1e-6: out.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)
    return " ".join(out)
parts = []
for role in SPEC:
    if role not in ROLES: continue
    name, patch, inst, vol, gain, fx, stem, pans = SPEC[role]; seen = {}; mono = inst == "bass" or role in ("jump", "fx", "neon", "tune"); cap = 1 if mono else 3 if role in ("pL", "oldL") else 6
    for e in ROLES[role]:                                                            # 同じ時・同じ高さは1つに（長い方・強い方）
        k = (e[0], e[2]); seen[k] = e if k not in seen or (e[1], e[3]) > (seen[k][1], seen[k][3]) else seen[k]
    voices = []
    for e in sorted(seen.values(), key=lambda e: (e[0], -e[2])):
        e = (max(0.0, e[0]),) + e[1:]
        for vo in voices:                                                             # 同じ高さの音がまだ鳴っていたら、弾き直す（前の音をそこで止める）
            s, d, p, v, mk = vo[1][-1]
            if p == e[2] and s < e[0] - 1e-6 < s + d - 1e-6: vo[1][-1] = (s, round(e[0] - s, 4), p, v, mk); vo[0] = e[0]
        free = [i for i, vo in enumerate(voices) if vo[0] <= e[0] + 1e-6]
        if free: i = min(free, key=lambda i: abs(voices[i][1][-1][2] - e[2])); voices[i][0] = e[0] + e[1]; voices[i][1].append(e)
        elif len(voices) >= cap:                                                      # 手（声）が足りない: いちばん近い音を、次の音の頭までで止める
            i = max(range(len(voices)), key=lambda i: -abs(voices[i][1][-1][2] - e[2])); s, d, p, v, mk = voices[i][1][-1]
            if e[0] - s < 0.05: continue
            voices[i][1][-1] = (s, round(e[0] - s, 4), p, v, mk); voices[i][0] = e[0] + e[1]; voices[i][1].append(e)
        else: voices.append([e[0] + e[1], [e]])
    for vi, (_, notes) in enumerate(voices):
        P = dict(role=name + (str(vi + 1) if len(voices) > 1 else ""), instrument=inst, notes=track_notes(notes), volume=vol, pan=pans[vi % len(pans)], reverb=0,
                 noRestrike=True, humanTiming=0.0 if role in ("fx", "tune") else 0.1 if inst == "bass" else 0.16 if role in ("pR", "pL", "gR") else 0.24 if role in ("oldR", "oldL") else 0.2)
        if patch: P["patch"] = patch
        g = gain + GAIN.get(role, 0)
        if g: P["gainDb"] = round(g, 2)
        if stem: P["stem"] = stem
        if fx: P["fx"] = fx
        if role in ("oldR", "oldL"):                                                   # 古いピアノ: 1つの鍵盤に弦が2本。片方が、ほんの少し高い（ずれは百分の10半音くらい）
            P["detune"] = -3; Q = dict(P, role=P["role"] + "（もう1本の弦）", detune=8, gainDb=-4.0); parts += [P, Q]
        else: parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
BREAK = os.environ.get("BREAK") == "1"                                               # BREAK=1: 電子ドラムの下に薄く重ねる「生のドラム」だけの JSON（同じ型に、とても小さい打音を足したもの。--drums naked で描く）
if BREAK:
    parts = []; SOFTB = ("フック", "サビ1", "ふたの中", "サビ2", "十二", "ラスサビ"); sn = GRID["snare"]
    for b_ in range(TOTAL):
        n_, i, *_ = where(b_)
        if n_ not in SOFTB:
            for inst in GRID: GRID[inst] = {k: c for k, c in GRID[inst].items() if not b_ * 16 <= k < (b_ + 1) * 16}
            sn = GRID["snare"]; continue
        if not any(b_ * 16 <= k < (b_ + 1) * 16 for k in sn): continue
        last = max([k for k in GRID["kick"] if b_ * 16 <= k < (b_ + 1) * 16] + [k for k in sn if b_ * 16 <= k < (b_ + 1) * 16]) % 16
        for c in (1, 3, 6, 9, 11, 14):
            k = b_ * 16 + c
            if c < last and k not in sn and k - 1 not in sn and zlib.crc32(f"g{b_ % 4}/{c}/{n_}".encode()) % 100 < 46: sn[k] = "o"
for inst in ("kick", "snare", "hihat", "crash"):
    g = GRID.get(inst, {}); parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst, notes="g:" + "".join(g.get(k, ".") for k in range(steps)), volume=VOL[inst], pan=0))
js = dict(title="ラの音をください（歌：重音テト・仮）" if VOCAL else "ラの音をください（伴奏・仮）",
          description="仮: 「夜明けの窓口」「鍵盤荘、空室あり」と同じ系統の、明るい新しい曲。七年ふたがとじたままのピアノを調律しに行く人のお話。サビは「ラ」を7回、下の和音だけが7回とも変わる（ニ長調・130・約4分28秒）。",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False, mixRules=2,
          chords=" ".join(CNH[2 * b].replace("maj7#11", "maj7").replace("m11", "m7").replace("7#5", "7").replace("dim7", "dim").replace("m7b5", "m7b5") for b in range(TOTAL)), parts=parts, sections=[{"kind": k, "bars": l} for _, l, k in SC])
RIDE = (("一音", 1.0), ("坂の上", 0.0), ("サビ1", 0.0), ("ふたの中", 1.7), ("五円玉", 0.6), ("サビ2", 0.0), ("耳", 0.6), ("ひみつ", 0.2), ("ただいま", 0.5), ("ラスサビ", 0.6), ("のこり", 1.6))
if VOCAL and not BREAK: js.update(vocals=[{"voice": "teto", "notes": notes_of(VOC), "volume": 0.74, "pan": 0, "reverb": 0.18, "vibrato": 30, "vibratoRate": 5.3}], vocalLevel=0.85, vocalRide=[[B0[n_] * BEATS, (B0[n_] + LEN[n_]) * BEATS, d_] for n_, d_ in RIDE])


class _S:                                                                            # vt3x_lib が使う最小限の「曲」
    bpm = BPM; beats = BEATS; nb = TOTAL; scenes = [(n_, B0[n_], l_, k_) for n_, l_, k_ in SC]
    def sc(self, name): return list(range(B0[name], B0[name] + LEN[name]))
    def scene_of(self, b): n_, i, l_, k_ = where(min(b, TOTAL - 1)); return n_, i, l_, k_


def build(path):
    json.dump(js, open(path, "w"), ensure_ascii=False, indent=1)
    print(f"○ パート {len(parts)}・{TOTAL} 小節（{TOTAL * 4 * 60 / BPM:.1f} 秒）・歌 {len(VOC)} 音（重ねる声 {' ・ '.join(h + str(len(v)) for h, v in HV.items())}）")
    if not VOCAL or BREAK: return
    # ================= 調声（この曲用） =================
    from vt3x_lib import teto_voice, vocal_polish, remark, sing_ends, backing, rests
    S = _S(); backing(path, 0.9); teto_voice(path, "clear")
    SOFT = ("一音", "坂の上", "ひみつ", "のこり"); RAS = {round(s, 4) for s, k, p, d in VOC if is_ra(s, k)}
    PHONE = (B0["坂の上"] + 4) * 4, (B0["坂の上"] + 6) * 4                                  # 電話の声（「あしたの よるに かえるんです」）: ここだけ、はずんで強く
    def tune(x):
        mk = ""; sc = x["scene"]; up = x["prev"] is not None and x["midi"] > x["prev"]; t = round(x["bar"] * 4 + x["pos"], 4); i = x["bar"] - B0[sc]
        if t in RAS: return "!" + ("~" if x["len"] >= 2.0 else "")                       # 「ら」は、まっすぐ。のばす7回めだけ、終わりをゆらす
        if sc == "一音": return ("?" if i < 6 else "") + ("/" if x["kana"] == "し" else "")     # 「もうすこし」の「し」は、下から合わせにいく
        if sc in SOFT and not PHONE[0] <= t < PHONE[1]: mk += "?"
        elif x["kind"] == "chorus" and x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and sc in ("サビ1", "サビ2", "ラスサビ", "耳", "ただいま"): mk += "/"      # 4度以上跳ぶ所でしゃくる
        if x["kana"] == "る" and nm(x["midi"]) == "G#4": mk = mk.replace("/", "")               # 「かわる」のソ♯は、しゃくらずに置く（和音がここで変わる）
        if x["len"] >= 1.0 and sc not in ("坂の上", "ふたの中", "一音"): mk += "~"                 # のばす音にビブラート（話すような所はまっすぐ）
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"一音": 4, "坂の上": 6, "ふたの中": 6, "五円玉": 10, "pre": 14, "chorus": 20, "ひみつ": 10, "intro": 0, "solo": 0, "のこり": 10}, scoop=0.3, slash=0.6, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
    base = {"一音": -0.1, "坂の上": -0.06, "サビ1": 0.0, "ふたの中": -0.02, "五円玉": -0.05, "サビ2": 0.08, "耳": -0.02, "ひみつ": -0.14, "ただいま": 0.02, "ラスサビ": 0.16, "のこり": -0.1}; dyn = []
    for n_, b0, l_, k_ in S.scenes:
        if n_ not in base: continue
        for q in range(0, l_, 2):
            st = (b0 + q) * BEATS; bs_ = base[n_] + (0.03 * q / 2 if n_ in ("耳", "ただいま") else 0.03 * max(0, q - 16) / 2 if n_ == "ラスサビ" else 0)       # 耳・ただいまは、だんだん強く
            dyn += [[st, bs_ - 0.04], [st + 3, bs_ + 0.04], [st + 7.5, bs_]]
    j = json.load(open(path)); m = j["vocals"][0]; m["dynamics"] = dyn; m["debreath"] = 0.5; m["rCons"] = 0.85      # 「ら」をやわらかく（強い子音のままだと「だ」「ラッ」に聞こえる）
    for h, (vol, pan) in {"duet": (0.42, 0.3), "oct": (0.3, -0.12), "v2": (0.16, -0.34), "la": (0.2, 0.0)}.items():        # 重ねる声: 2人めは右・1オクターブ下は少し左
        if not HV[h]: continue
        c = json.loads(json.dumps(m)); c.update(notes=notes_of(HV[h]), volume=vol, pan=pan, vibrato=18, vibratoRate=5.6, vibratoMap=[], blend={"voice": "teto-soft", "amount": 0.4}, reverb=0.26, dynamics=[], consonant=1.15, breaths=0.0)
        j["vocals"].append(c)
    json.dump(j, open(path, "w"), ensure_ascii=False)
    sing_ends(path, S, human=0.5); j = json.load(open(path)); fixed = 0                  # 句の終わりをのばす。「ら」は、もとの長さのまま（すき間で跳ぶシンセが返事をする）
    want = {round(s, 4): d for s, k, p, d in VOC + HV["oct"] + HV["duet"] if is_ra(s, "ら") and k in ("ら", "あ")}
    for v in j["vocals"]:
        t = 0.0; out = []
        for tk in v["notes"].split():
            q = tk.split(":"); L_ = float(q[1]); w = want.get(round(t, 4))
            if q[0] != "R" and w and L_ > w + 1e-6: q[1] = f"{w:g}"; out.append(":".join(q)); out += rests(L_ - w); fixed += 1
            else: out.append(tk)
            t += L_
        v["notes"] = " ".join(out)
    json.dump(j, open(path, "w"), ensure_ascii=False); print(f"  「ら」の長さを戻した: {fixed} 音")



# ================= 書き出したステムの仕上げ（ミックスダウンの前に1回だけ） =================
# うなり: 調律する人がたたく「ラ」（録音のピアノ。ステム piano-unari）と、それを fb Hz だけ高くした写しを、いっしょに鳴らす。2つが重なったり打ち消し合ったりして、1秒に fb 回ゆれる。
#   写しは、音を進める速さを (1＋fb/440) 倍にして作る（倍音は 2倍・3倍の速さでゆれるので、「うわん」と聞こえる）。下に、のびる音（倍音6つ）を同じゆれで、うすくしく
U8, U4, U2 = BPM / 60 * 2, BPM / 60, BPM / 60 / 2                                       # 8分・4分・2分音符の速さ（4.33・2.17・1.08Hz）
_e = B0["のこり"] * 4
UNARI = [(0, 8, U8, U4, 1.6, 3.4), (8, 8, U4, U2, 1.6, 3.4), (16, 8, U2, 0.0, 1.6, 3.6), (24, 6, 0.0, 0.0, 1.3, 2.8),      # (はじめの拍, 長さ, ゆれの速さ, おわりの2拍で向かう速さ, 下のうすい音の大きさ, 減り方 秒)
         (_e, 8, U2, U2, 1.1, 3.6), (_e + 8, 8, U2, U2, 1.1, 3.6), (_e + 16, 8, U2, U2, 1.1, 3.6), (_e + 24, 15.0, U2, U2, 1.4, 4.6)]           # さいごは、ゆれの谷（7回半）で終わる＝自分で消える
def unari(x, sr, under=0.5):
    """x: 調律する人の「ラ」だけのステム。返すのは、2本の弦の和 ＋ うすくしくのびる音（under: 大きさ）。録音のピアノの A4 は1秒で 30dB も小さくなるので、これがないと、ゆれが聞こえる前に消える（ピアノのほうを持ち上げると、ざらついて点が下がった）"""
    from scipy.ndimage import map_coordinates
    from scipy.signal import butter, sosfilt, fftconvolve
    n = len(x); spb = 60 / BPM; rng = np.random.default_rng(44); two = np.zeros_like(x); out = np.zeros((n, 2)); pre = int(0.03 * sr)
    for t0, L, f0, f1, amp, tau in UNARI:
        a = int(t0 * spb * sr); m = min(int(L * spb * sr) if L != 15.0 else n - a, n - a); t = np.arange(m) / sr; g = np.clip((t - (L - 2) * spb) / (2 * spb), 0, 1); fb = f0 + (f1 - f0) * g
        s = max(0, a - pre); shift = np.concatenate([np.zeros(a - s), np.cumsum(fb) / 440.0]); w = np.ones(len(shift)); k = min(pre, a - s)
        if k: w[:k] = np.linspace(0, 1, k)                                            # たたく直前の 30 ミリ秒で、前の写しから入れかえる
        for c in range(x.shape[1]):
            y = map_coordinates(x[:, c], [np.arange(s, a + m) + shift], order=3, mode="constant", prefilter=True); two[s:a + m, c] = two[s:a + m, c] * (1 - w) + y * w
        m = min(int(L * spb * sr), n - a); t = t[:m]; fb = fb[:m]; ph2 = 2 * np.pi * np.cumsum(fb) / sr; z = np.zeros((m, 2))
        for k_, ak in enumerate((1.0, 0.4, 0.18, 0.1, 0.05, 0.03), 1):
            q = 2 * np.pi * 440.0 * k_ * np.sqrt(1 + 0.0004 * k_ * k_); e = ak * np.exp(-t / (tau / (1 + 0.4 * (k_ - 1)))); s1_ = e * np.sin(q * t); s2_ = e * np.sin(q * t + k_ * ph2)
            z[:, 0] += 0.6 * s1_ + 0.4 * s2_; z[:, 1] += 0.4 * s1_ + 0.6 * s2_
        z *= np.minimum(1, t / 0.02)[:, None]; f = int((0.05 if L != 15.0 else 0.25) * sr); z[-f:] *= np.linspace(1, 0, f)[:, None]; out[a:a + m] += amp * z
    m = int(1.8 * sr); ir = rng.standard_normal((m, 2)) * np.exp(-6.9 * np.arange(m) / sr / 1.7)[:, None]; ir = sosfilt(butter(2, [350, 5000], "bp", fs=sr, output="sos"), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0))
    wet = np.stack([fftconvolve(out[:, c], ir[:, c])[:n] for c in (0, 1)], 1); return x + two + (out + 0.16 * np.vstack([np.zeros((int(0.015 * sr), 2)), wet])[:n]) * 0.11 * under
# 場面ごとの音量（dB）。書き出したステムを場面ごとに測って決める。"*" は歌以外の全部、"全部" は全部の場面。静かな場面は、音量ではなく音の種類を減らして作る
MIX = {"*": {"一音": 1.0, "五円玉": 1.5, "ひみつ": 6.0, "のこり": 1.5},
       "piano-unari": {"一音": 5.5, "のこり": 5.0},
       "piano-piano-keys": {"フック": 1.0, "サビ1": -0.8, "ふたの中": -1.0, "サビ2": -0.8, "ひみつ": 3.5, "ラスサビ": -1.5, "のこり": 3.0},
       "oldpiano-keys": {"全部": 0.5}, "glass-keys": {"フック": 1.0, "ふたの中": 1.0, "サビ2": 0.5, "十二": 1.5, "ひみつ": 2.0, "のこり": 3.0},
       "jump": {"全部": 5.0, "一音": 2.0, "フック": 1.0, "坂の上": 1.0, "ふたの中": -1.0}, "riff": {"全部": 1.5}, "left-keys": {"全部": 2.0},
       "hazy-keys": {"全部": 2.0}, "wide-pad": {"全部": 2.5}, "organ-keys": {"全部": 2.5, "ひみつ": -14.5}, "keyfx": {"五円玉": 1.0},
       "kfbDxFmBass": {"全部": -1.0, "坂の上": -1.0}, "top-bass": {"全部": -2.5, "坂の上": -0.5}, "drums": {"全部": 1.0, "坂の上": -0.5}, "drums-break": {"全部": -7.0}}
# 場面の中の一部の小節だけ（はじめ, おわりの次, dB）。歌以外の全部にかける
BARS = {"五円玉": [(0, 3, 1.0), (3, 4, -1.5)], "耳": [(0, 4, 2.0)], "ひみつ": [(0, 4, 1.5), (4, 5, -4.0), (5, 7, 3.0), (7, 9, 1.5), (9, 10, -2.5), (10, 11, -0.5), (12, 14, -2.0)], "十二": [(0, 8, 1.0)], "ラスサビ": [(0, 4, 0.8), (8, 12, 0.8), (16, 20, 1.8), (20, 23, 1.0), (23, 24, 3.5)]}
# 音色（EQ）: ("hs", 高さHz, dB) 高い所の棚・("pk", 高さHz, dB, Q) 山・("hp", 高さHz) いらない低音を切る・("lp", 高さHz)
EQ = {"piano-piano-keys": [("hp", 85), ("pk", 360, -2.0, 1.0), ("hs", 3200, 5.0)],            # 録音のピアノは暗めなので、明るく（350Hz のこもりを引き、上を持ち上げる）
      "oldpiano-keys": [("hp", 170), ("pk", 900, 3.0, 0.9), ("lp", 5200)],              # 古いピアノ: 低い所と高い所がやせて、まんなかが鳴る
      "glass-keys": [("hp", 160)], "organ-keys": [("hp", 180)], "top-bass": [("lp", 5000)], "drums-break": [("hp", 240), ("hs", 6000, -2.0)]}
def biquad(kind, sr, f, g=0.0, q=0.707):
    A = 10 ** (g / 40); w = 2 * np.pi * f / sr; c, sn = np.cos(w), np.sin(w); al = sn / (2 * q)
    if kind == "pk": b = [1 + al * A, -2 * c, 1 - al * A]; a = [1 + al / A, -2 * c, 1 - al / A]
    else:
        k = 2 * np.sqrt(A) * al
        b = [A * ((A + 1) + (A - 1) * c + k), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - k)]; a = [(A + 1) - (A - 1) * c + k, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - k]
    return np.array([[b[0] / a[0], b[1] / a[0], b[2] / a[0], 1.0, a[1] / a[0], a[2] / a[0]]])
def tone(x, sr, chain):
    from scipy.signal import butter, sosfilt
    for e in chain: x = sosfilt(butter(2, e[1], e[0], fs=sr, output="sos") if e[0] in ("hp", "lp") else biquad(e[0], sr, e[1], e[2], e[3] if len(e) > 3 else 0.707), x, axis=0)
    return x
def soften(x, sr, beats, th=0.008, sig=0.3, w_ms=1.6):
    """ベースの音の頭で、波形が一瞬で跳ぶ所（小さな「プチッ」）だけを、前後 1.6 ミリ秒でなめらかにする。beats: 音の始まり（拍）。ほかの所は変えない"""
    from scipy.ndimage import gaussian_filter1d
    d2 = np.abs(np.diff(x.mean(1), 2, prepend=0, append=0))[:len(x)]; w = int(w_ms / 1000 * sr); env = np.zeros(len(x)); lp = gaussian_filter1d(x, sig / 1000 * sr, axis=0); n = 0
    ramp = np.clip((0.5 - 0.5 * np.cos(np.pi * np.arange(2 * w + 1) / w)) * 1.6, 0, 1)
    for t in beats:
        a = max(0, int((t * 60 / BPM - 0.02) * sr)); b = min(len(x), a + int(0.07 * sr))
        for _ in range(2 if b - a > 100 else 0):                                      # 前の音の切れ目と、次の音の出だしの2か所まで
            seg = d2[a:b].copy(); seg[env[a:b] > 0] = 0; i = a + int(seg.argmax())
            if d2[i] < th or i - w < 0 or i + w + 1 > len(x): break
            env[i - w:i + w + 1] = np.maximum(env[i - w:i + w + 1], ramp); n += 1
    return x * (1 - env[:, None]) + lp * env[:, None], n
def scene_mix(key, n, sr):
    """そのステムの、時間ごとの dB の線（場面の変わり目は 40 ミリ秒でつなぐ）"""
    bar = BEATS * 60 / BPM; g = np.zeros(n); fade = int(0.04 * sr)
    for name, L_, _ in SC:
        d = sum(v.get(name, 0) + v.get("全部", 0) for k, v in MIX.items() if (k == "*" and key != "vocal") or (k != "*" and (key == k or key.endswith(k))))
        g[int(B0[name] * bar * sr):int((B0[name] + L_) * bar * sr) if name != SC[-1][0] else n] = d
        for a, z, e in BARS.get(name, []) if key != "vocal" else []: g[int((B0[name] + a) * bar * sr):int((B0[name] + z) * bar * sr)] += e
    c = np.cumsum(np.concatenate([np.full(fade, g[0]), g, np.full(fade, g[-1])])); return ((c[2 * fade:] - c[:-2 * fade]) / (2 * fade))[:n]
def after(sj):
    """うなりの音と、生のドラムの層（BREAK=1 で別に描いたもの。--break で場所を渡す）を足してから、場面ごとの音量と音色をかける"""
    import soundfile as sf
    j = json.load(open(sj)); mark = sj + ".after"; D = os.path.dirname(sj)
    assert not os.path.exists(mark), "もうかけてあります: " + mark
    u = next(s for s in j["stems"] if s["key"] == "piano-unari"); x, sr = sf.read(u["wav"], always_2d=True); n = len(x); sf.write(u["wav"], unari(x, sr), sr, subtype="PCM_24")
    if "--break" in sys.argv:
        y, sr2 = sf.read(sys.argv[sys.argv.index("--break") + 1], always_2d=True); assert sr2 == sr; y = np.vstack([y, np.zeros((max(0, n - len(y)), 2))])[:n]; f = os.path.join(D, "drums-break.flac"); sf.write(f, y, sr, subtype="PCM_24"); j["stems"].append(dict(key="drums-break", names=["生のドラム（薄く重ねる）"], wav=f))
    json.dump(j, open(sj, "w"), ensure_ascii=False, indent=1)
    for s in j["stems"] + ([dict(key="vocal", wav=j["vocal"]["wav"])] if j.get("vocal") else []):
        x, sr = sf.read(s["wav"], always_2d=True); g = scene_mix(s["key"], len(x), sr); ch = next((v for k, v in EQ.items() if s["key"].endswith(k)), None); y = x
        if ch: y = tone(y, sr, ch)
        if s["key"].endswith("kfbDxFmBass"): y, k_ = soften(y, sr, sorted({e[0] for e in ROLES["bass"]})); print(f"  {s['key']}: 音の頭を {k_} か所まるくした")
        if np.abs(g).max() > 0.01: y = y * (10 ** (g / 20))[:, None]
        if y is not x:
            pk = np.abs(y).max()
            if pk >= 0.99: print(f"  × 音が割れます: {s['key']} {pk:.2f}"); sys.exit(1)
            sf.write(s["wav"], y, sr, subtype="PCM_24"); print(f"  {s['key']}: 音量 {g.min():+.1f}〜{g.max():+.1f}dB{'・音色' if ch else ''}")
    open(mark, "w").write(json.dumps([MIX, BARS, EQ], ensure_ascii=False))


if __name__ == "__main__":
    if sys.argv[1] == "--after": after(sys.argv[2])
    else: build(sys.argv[1])
