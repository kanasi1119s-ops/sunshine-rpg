# vb25 02r「サイダーカウントダウン」編曲し直し（2026-12-09 人間「サイダーカウントダウンの曲を一から編曲して」→ 旋律と歌詞は残す・ピアノとバンドで作り直す・歌入りとBGMの両方）
# 旋律・歌詞・和音の骨（A・B・サビ・Cメロ・導火線）は vb25_02_cidercountdown.py のまま。伴奏・楽器・前奏・間奏・ソロ・終わり方は一から書いた。
# 前の版とちがう所:
#   - 始まり: ゆっくりのピアノ（80）→ ベースだけで始まり、ピアノと「泡の音」、バンドへ（テンポは 178 のまま変えない）
#   - オーケストラの楽器（ストリングス・グロッケン）とクラップ・花火の効果音・シンバルの効果音はなし（2026-11-21・12-07 の人間の決まり）
#   - ギター: 光の川の作り（クリーンは crystal・コーラスなし、左右のうすい歪み）。サビは8分のかき鳴らし（ジャンジャン）、A2 はクリーンのアルペジオ
#   - この曲だけの音: サイダーの泡（短い四角い音が16分で駆け上がり、やまびこで最後の音が残る。人間が「気に入りました」と言った音）。前奏・間奏・花火のあと
#   - ソロ: ピアノ8小節 → ギター8小節の掛け合い（前の版はピアノだけ）
#   - 最後のサビ: 前半8小節はピアノと歌だけ → 花火が開くと全員。終わり: 全員で1回鳴らして止まり、泡の音だけが残る
#   - 歌の版では、歌をなぞるリードは入れない（2026-11-23 人間「歌に合わせたリードの音はいらない」）。BGM では、A と Cメロはピアノ、B とサビはリードギターが旋律
from vb25_lib import *
import gtr2_lib as G2
from vp25_lib import rock_gtr_spec
import os as _os, sys as _sys, re as _re, random as _r

S = Song("02", "cider-re", "サイダーカウントダウン（仮）", "Cider Countdown", 178, 4, "E", "major", "J-POP（ピアノとバンド・ボカロ）")
S.kit = "naked-x"
# 2026-12-09 ミックスダウンで分かったこと: 参考の音（--ref-tone glossy-jrock）は、全パートの EQ をギターバンドの EQ に置きかえる（ピアノの低い所 +11dB・200Hz +7.6dB）。
#   この曲で入れた EQ（置き場所）が全部消え、ピアノがこもっていた → ピアノが主役のこの曲には合わないので使わない（人間「曲に合わなければ使わなくてもよい」）
S.flags = "--bass bnb " + S.flags + " --piano salamander"
S.keep_vocal_notes = True
K = S.key; KF = Key("F#", "major")

A_CH = ["E", "B/D#", "C#m7", "A", "F#m7", "G#m7", "Amaj7", "B"]
B_CH = ["Amaj7", "B", "G#m7", "C#m7", "F#m7", "G#7", "C#m7", "B7sus4"]
C_CH = ["A", "E", "B", "C#m", "A", "E/G#", "F#m7", "B", "A", "E", "B", "C#m", "F#m7", "G#m7", "A", "B"]
HALF_CH = ["C#m7", "G#m7", "Amaj7", "E/G#", "F#m7", "E/G#", "Asus2", "B7sus4", "E", "Eaug", "A/E", "Am/E", "G#m7", "C#m7", "F#m7", "B7sus4"]
FUSE = ["Amaj7", "B", "C#sus4", "C#"]
LAST_CH = [tr_chord(c, 2) for c in C_CH]
INTRO = ["E", "E", "C#m7", "Asus2", "E", "B/D#", "C#m7", "A", "F#m7", "G#m7", "Amaj7", "B7sus4"]   # 1〜2 小節めはベースだけ
INTER = ["Amaj7", "B/A", "G#m7", "C#m7", "F#m7", "G#m7", "Asus2", "B"]                            # 間奏（新しく書いた）
SOLO_CH = ["C#m7", "A", "E", "B", "C#m7", "A", "E", "B", "F#m7", "G#m7", "Amaj7", "B", "F#m7", "G#m7", "A", "B7sus4"]
OUT = ["B", "C#", "D#m7", "F#", "F#", "F#", "F#", "F#", "F#", "F#", "F#", "F#"]                    # 5 小節めの頭で全員1回、あとは泡の音

SCN = [("栓を開ける", "intro", INTRO), ("A1", "verse", A_CH * 2), ("B1", "pre", B_CH), ("サビ1", "chorus", C_CH), ("間奏", "interlude", INTER),
       ("A2", "verse", A_CH * 2), ("B2", "pre", B_CH), ("サビ2", "chorus", C_CH), ("ソロ", "solo", SOLO_CH), ("Cメロ", "bridge", HALF_CH),
       ("導火線", "build", FUSE), ("最後のサビ", "chorus", LAST_CH * 2), ("花火のあと", "outro", OUT)]
for n_, k_, c_ in SCN: S.scene(n_, len(c_), k_, c_)
S.plain_scenes = {n_ for n_, *_ in SCN}

# ================= 歌の旋律と歌詞（前の版のまま）=================
VERSE = ["R:1 3:0.5 3:0.5 3:0.5 2:0.5 1:1", "2:2 R:2", "R:0.5 3:0.5 4:0.5 5:0.5 5:0.5 6:0.5 5:1", "3:2 R:2",
         "R:0.5 1:0.5 1:0.5 1:0.5 2:0.5 3:0.5 2:1", "7,:2 R:2", "R:0.5 6,:0.5 7,:0.5 1:0.5 2:0.5 3:0.5 4:1", "3:2 R:2",
         "R:0.5 3:0.5 3:0.5 3:0.5 4:0.5 5:0.5 6:1", "5:2 R:2", "R:0.5 5:0.5 6:0.5 1':0.5 7:0.5 6:0.5 5:1", "6:2 R:2",
         "R:1 4:0.5 3:0.5 2:1 4:1", "3:2 R:2", "R:1 4:0.5 3:0.5 2:0.5 2:0.5 3:1", "7,:2 R:2"]
V1 = "あとすこしで/はなびがあがる/ゆかたのそでを/ゆびでつまんだ/となりのきみは/そらをみている/いえるかな/のみこむかな"
V2 = "りんごあめを/ふたりでわけた/ちいさいころの/ゆびきりのうた/せのびしたかげ/すこしこわくて/いまならば/いえそうなの"
BM = ["R:1 3:0.5 4:0.5 5:1 5:1", "5:3 R:1", "R:1 5:0.5 6:0.5 7:1 7:1", "1':3 R:1",
      "R:1 2':0.5 2':0.5 1':0.5 1':0.5 7:0.5 7:0.5", "R:1 6:0.5 6:0.5 5:0.5 5:0.5 #4:1", "R:1 4:0.5 5:0.5 6:1 7:1", "1':2 R:2"]
P1 = "かぞえてるむねのなかじゅうきゅうはちななろくごとまらない"
P2 = "ほんとうはきみのこといつからかなわからないとまらない"
CH = ["5:0.5 5:0.5 5:0.5 6:0.5 1':0.5 7:1.5", "1':2 R:2", "6:0.5 6:0.5 6:0.5 5:0.5 3:0.5 5:1.5", "6:2 R:2",
      "5:0.5 5:0.5 5:0.5 6:0.5 1':0.5 7:1.5", "6:2 R:2", "6:0.5 5:0.5 4:0.5 3:0.5 4:0.5 5:1.5", "7:2 R:2",
      "R:0.5 1':0.5 1':0.5 7:0.5 1':2", "R:0.5 1':0.5 1':0.5 7:0.5 6:2", "R:0.5 6:0.5 6:0.5 6:0.5 7:0.5 1':0.5 7:1", "6:2 R:2",
      "5:0.5 5:0.5 6:0.5 5:0.5 3:0.5 5:0.5 6:1", "5:2 R:2", "4:0.5 5:0.5 6:0.5 1':0.5 1':0.5 7:1.5", "7:2 R:2"]
CH_END = CH[:14] + ["5:0.5 5:0.5 6:0.5 1':0.5 1':0.5 7:0.5 6:1", "7:0.5 6:0.5 1':3"]
C1 = "さんにいいちで/いうよきみにね/はなびのおとに/まけないように/すきだよ/すきだよ/とどけそらまで/はじけるさいだー/このむねのおと"
C2 = "あわことばをね/むかしからだよ/ゆびきりのうた/こゆびのおくに/すきだよ/すきだよ/とどけほしまで/はじけるさいだー/このむねのおと"
C3 = "さんにいいちで/いうよいまなら/はなびのおとに/かきけされても/すきだよ/すきだよ/ちゃんととどいた/きみがわらうから/このむねのおと"
C4 = "さんにいいちで/はなびがさいた/ふたりのそらに/ひかりのはなが/すきだよ/すきだよ/あわことばでね/はじけるさいだー/なつのかうんとだうん"
HM = ["R:1 3:1 5:1 6:1", "5:3 R:1", "R:0.5 6:0.5 6:0.5 1':0.5 2':1 1':1", "6:1 5:2 R:1",
      "R:1 4:1 5:1 6:1", "1':1 7:2 R:1", "R:1 6:1 7:1 1':1", "1':1 2':2 R:1",
      "R:0.5 3:0.5 3:0.5 5:0.5 1':1 7:1", "6:1 5:2 R:1", "R:0.5 4:0.5 4:0.5 6:0.5 1':1 2':1", "1':1 6:2 R:1",
      "R:1 6:1 7:1 1':1", "2':1 1':2 R:1", "R:1 1':1 7:1 6:1", "6:1 7:2 R:1"]
HV = "もしもねとどかなくてもこのなつをわすれないきみのとなりでみあげたそらはいつまでもひかるから"
FL = ["3:1 4:1 5:1 6:1", "5:1 6:1 7:1 1':1", "6:2 7:1 1':1", "6:1 b2':1 3':2"]

# ================= 楽器 =================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
# ミックスダウン（v4 のサビ1）: 和音の楽器の低中域がベースより +10.9dB（こもる）→ 音量は下げずに、ピアノとギターの 300〜400Hz を EQ でけずる
PNFX = [{"type": "eq", "low": -2, "mid": -4.5, "midHz": 330, "high": 1}, {"type": "eq", "low": 0, "mid": 2, "midHz": 3200, "high": 0}]
# 2026-12-09 人間「ピアノの音少し大きくしようか」→ ピアノ全部を 1.15 倍
def piano(role, vol, pan=-0.12): return S.track(role, "piano", volume=round(vol * 0.52 * 1.15, 4), pan=pan, reverb=0.18, fx=PNFX)
PR = piano("ピアノ（右手）", 0.16)
PL = piano("ピアノ（左手）", 0.16)
PC = [piano(f"ピアノ（右手の和音{i + 1}）", 0.14) for i in range(3)]
PM = piano("ピアノ（うた・ソロ）", 0.22, -0.05)        # 役の名前に「旋律」「リード」を入れない（入れると、歌とちがう音に自動で直されてしまう。歌の旋律と同じ音で弾く）
MUF = [S.track(f"こもったピアノ{i + 1}（導火線）", "piano", volume=0.15, pan=-0.12, reverb=0.3, fx=[LP(800)]) for i in range(2)]
CSP = {"amp": "crystal", "chorus": 0, "reverb": 0.24, "humanPitch": 0, "sustain": 1.8, "release": 0.6, "fx": [HP(140), {"type": "eq", "low": 0, "mid": -3.5, "midHz": 350, "high": 0}, {"type": "pingpong", "beats": 0.75, "mix": 0.14, "feedback": 0.3}]}
ODS = {**{k: v for k, v in rock_gtr_spec(0.07, 0).items() if k not in ("guitarTone", "fx", "volume", "pan")}, "amp": "overdrive", "chorus": 0, "sustain": 2.6, "release": 0.7,
       "fx": [HP(150), {"type": "eq", "low": 0, "mid": -2.5, "midHz": 400, "high": 0}]}
GCL = G2.Strummer([S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", volume=0.11, pan=0.35, **CSP) for i in range(6)], S, 21)
for _t in GCL.tr: _t.spec["volume"] = 0.087
GOL = G2.Strummer([S.track(f"Lギター（うすい歪み）{i + 1}弦め", "distGuitar", volume=0.021, pan=-0.5, **ODS) for i in range(6)], S, 22)
GOR = G2.Strummer([S.track(f"Rギター（うすい歪み）{i + 1}弦め", "distGuitar", volume=0.035, pan=0.6, **ODS) for i in range(6)], S, 23)
GLEAD = S.track("ギター（うた・合いの手・ソロ）", "distGuitar", volume=0.075, pan=0.05,
                **{**ODS, "sustain": 3.0, "release": 0.9, "fx": [HP(160), {"type": "compressor", "threshold": -20, "ratio": 3, "attack": 0.003, "release": 0.12},
                                                               {"type": "pingpong", "beats": 0.75, "mix": 0.16, "feedback": 0.3}, LP(6500)]})
# ミックスダウン（サビ1を測った）: ベース − ドラム = -15.6dB（目安 -3〜0）→ ベースを大きく（0.2 → 0.5・+8dB）、歪みギターとピアノを -2dB
# 2回め: ベース − ドラム = -6.7dB → ベース +4dB（0.8）、歪みギターとピアノ -1.7dB
# 3回め: サビで、ベースを消すと点数が上がった（6.57 → 7.29）。歪ませたロックのベース（rock_bass_spec＋bnb-loud）がにごっていた → 歪みのない指弾きに
# ミックスダウン（v3 のサビ1）: ベース − ドラム = -10.2dB → ベース +6dB（0.34 → 0.68）、クリーン・歪み・ピアノ -2dB
BASS = S.track("ベース（指弾き）", "bass", volume=0.68, pan=0, fx=[{"type": "eq", "low": 1.5, "mid": 1.0, "midHz": 800, "high": -1.0}, LP(3200),
                                                              {"type": "compressor", "threshold": -18, "ratio": 2.5, "attack": 0.012, "release": 0.18}])
FIZZ = S.track("サイダーの泡（四角い音のプラック）", "lead", patch="kfbSquarePluck", volume=0.04, mono=True, pan=0.25, reverb=0.2,
               fx=[{"type": "pingpong", "beats": 0.75, "mix": 0.3, "feedback": 0.38}, LP(5600)])
D = S.drumkit()
SIL = Silence(S)
sc = lambda name: S.sc(name)
ch_ = lambda b: S.chords[b]

# ================= 旋律（歌の版はテト、BGM は楽器）=================
LY = Lyrics(S)
def put(name, key, lines, text, inst=None, oct=4):
    bars = sc(name); mel = [key.mel(x, oct=oct) for x in lines]
    LY.flow(bars, mel, text, name)
    if not VOCAL and inst is not None:
        for b, m in zip(bars, mel): inst.bar(b, m)          # v5: ピアノの旋律を1オクターブ上げると、高い所がとがり（5〜10kHz が -4.7dB）A1 の入りで仕上げが -3.5dB 下げた → 歌と同じ高さで弾く
put("A1", K, VERSE, V1, PM); put("A2", K, VERSE, V2, PM)
put("B1", K, BM, P1, GLEAD); put("B2", K, BM, P2, GLEAD)
put("サビ1", K, CH, C1, GLEAD); put("サビ2", K, CH, C2, GLEAD)
put("Cメロ", K, HM, HV, PM)
bars = sc("最後のサビ"); mel = [KF.mel(x, oct=4) for x in CH + CH_END]
LY.flow(bars, mel, C3 + "/" + C4, "最後のサビ")
if not VOCAL:
    for i, (b, m) in enumerate(zip(bars, mel)): (PM if i < 8 else GLEAD).bar(b, m)

# ================= サイダーの泡（この曲だけの音）=================
def fizz(b, beat=2.0, n=6, lo="B4", hi="B6"):
    """和音の音を16分で駆け上がり、最後の音をのばす（やまびこで残る）"""
    t = tones(ch_(b), lo, hi)[:n]
    FIZZ.at(S.bar_beat(b) + beat, " ".join(f"{nm(x)}:0.25" for x in t[:-1]) + f" {nm(t[-1])}:1")
for i, b in enumerate(sc("栓を開ける")):
    if i in (2, 3, 6, 10): fizz(b, 2.0 if i != 3 else 1.0)
for i, b in enumerate(sc("間奏")):
    if i % 2 == 1: fizz(b, 2.5, 5)
for i, b in enumerate(sc("花火のあと")):
    if 4 <= i < 11 and i % 2 == 0: fizz(b, 0.5 if i == 4 else 1.0, 6 - (i - 4) // 2, "F#4", "F#6")

# ================= ピアノ =================
INR = ["5':0.75 3':0.75 1':0.5 6:0.5 1':0.5 3':1", "4':0.75 2':0.75 7:0.5 5:0.5 7:0.5 2':1", "3':0.75 1':0.75 6:0.5 4:0.5 6:0.5 1':1", "2':1 3':0.5 5':0.5 7':1 5':1"]   # 前奏・間奏のピアノの句（新しく書いた）
SOLO = ["5':0.5 3':0.25 5':0.25 1'':0.5 7':0.5 5':0.5 3':0.5 1':1", "6:0.5 1':0.25 3':0.25 6':0.5 5':0.5 3':0.5 1':0.5 6:1",
        "3':0.25 5':0.25 1'':0.5 7':0.25 6':0.25 5':0.5 3':0.5 5':0.5 7':1", "2'':1 1'':0.5 7':0.5 5':1 R:1",
        "5':0.5 6':0.5 7':0.5 1'':0.5 3'':1 1'':1", "6':0.75 5':0.25 3':0.5 1':0.5 6:1 R:1", "3':0.5 4':0.5 5':0.5 1'':0.5 7':1 5':1", "7':2 R:2"]
GSOLO = ["R:0.5 4':0.5 5':0.5 6':0.5 1'':1.5 7':0.5", "6':1 5':1 3':2", "R:0.5 5':0.5 6':0.5 7':0.5 2'':1.5 1'':0.5", "7':1 6':1 5':2",
         "R:0.5 4':0.5 6':0.5 1'':0.5 3'':1.5 2'':0.5", "1'':1 7':1 6':1 5':1", "4':0.5 5':0.5 6':0.5 7':0.5 1'':1 2'':1", "1'':2 7':2"]
GHOOK = ["R:0.5 3':0.5 5':1 4':0.5 3':0.5 2':1", "R:0.5 1':0.5 3':1 2':0.5 1':0.5 7:1", "R:0.5 6:0.5 1':1 3':0.5 2':0.5 1':0.5 6:0.5", "5:2 R:2"]   # 間奏のギターの短い旋律
rng = _r.Random(178)
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); ch = ch_(b); r = low(ch, "E2"); v3 = voice(ch, 66, 3)
    if n == "栓を開ける":
        if i < 2: continue                                                        # ベースだけ
        if i < 4:                                                                  # 泡: 裏の短い和音だけ
            for j in range(3): PC[j].bar(b, f"R:0.5 {nm(v3[j])}:0.25 R:1.25 {nm(v3[j])}:0.25 R:0.25 {nm(v3[j])}:0.25 R:1.25")
        else:
            PM.bar(b, K.mel(INR[i % 4], oct=4)); PL.bar(b, f"{nm(r)}:1.5 {nm(r + 12)}:1 {nm(r + 7)}:1.5")
    elif n in ("A1",):
        if i < 8:                                                                  # 泡の和音（裏の短い2つ）。左手はのばす
            for j in range(3): PC[j].bar(b, f"R:0.5 {nm(v3[j])}:0.25 R:0.75 R:0.5 {nm(v3[j])}:0.25 R:0.25 {nm(v3[j])}:0.25 R:1.25")
            PL.bar(b, f"{nm(r)}:4")
        else:
            for j in range(3): PC[j].bar(b, f"{nm(v3[j])}:1.5 {nm(v3[j])}:1 {nm(v3[j])}:1.5")
            PL.bar(b, f"{nm(r)}:2 {nm(r + 12)}:2")
    elif n == "A2":                                                               # 16分の分散和音（A1 とは弾き方を変える）
        PR.bar(b, piano_arp16(ch, "B3", "B5", (0, 2, 1, 3, 2, 1, 3, 2))); PL.bar(b, f"{nm(r)}:1.5 {nm(r + 7)}:1 {nm(r + 12)}:1.5")
    elif n.startswith("B"):
        if i == L - 1: continue                                                    # キメの小節は下で
        t = tones(ch, "C#5", "C#6"); PR.bar(b, " ".join(f"{nm(t[q % len(t)])}:0.5" for q in (0, 1, 2, 3, 0, 1, 2, 3)))   # 数え歌と上がる8分
        PL.bar(b, piano_left8(ch, "E2"))
    elif n in ("サビ1", "サビ2") or (n == "最後のサビ" and i >= 8):
        vv = voice(ch, 69, 4)                                                       # ピアノを前に: 右手は高い所の和音を8分で（2拍めと4拍めの裏を強く）
        for j in range(3): PC[j].bar(b, f"{nm(vv[j + 1])}:1 {nm(vv[j + 1])}:0.5 {nm(vv[j + 1])}:1 {nm(vv[j + 1])}:0.5 {nm(vv[j + 1])}:1")
        PL.bar(b, f"{nm(r)}:1.5 {nm(r + 12)}:1 {nm(r + 7)}:1.5")
    elif n == "最後のサビ":                                                        # 前半8小節: ピアノと歌だけ（のばす和音と、ゆっくりの分散）
        vv = voice(ch, 64, 4)
        for j in range(3): PC[j].bar(b, f"{nm(vv[j + 1])}:4")
        PL.bar(b, f"{nm(r)}:2 {nm(r + 7)}:2")
        t = tones(ch, "C#5", "C#6"); PR.bar(b, " ".join(f"{nm(t[q % len(t)])}:1" for q in (0, 2, 1, 3)))
    elif n == "間奏":
        PR.bar(b, piano_arp16(ch, "B4", "B5", (0, 1, 2, 3, 2, 1, 2, 3)) if i % 2 == 0 else " ".join(f"{nm(x)}:1" for x in tones(ch, "B4", "B5")[:4]))
        PL.bar(b, f"{nm(r)}:2 {nm(r + 12)}:2")
    elif n == "ソロ":
        if i < 8: PM.bar(b, K.mel(SOLO[i], oct=4))
        else:
            for j in range(3): PC[j].bar(b, f"R:0.5 {nm(v3[j])}:0.5 R:1 R:0.5 {nm(v3[j])}:0.5 R:1")
        PL.bar(b, f"{nm(r)}:1 {nm(r + 12)}:1 {nm(r + 7)}:1 {nm(r + 12)}:1")
    elif n == "Cメロ":
        vv = voice(ch, 64, 4)
        for j in range(3): PC[j].bar(b, f"{nm(vv[j + 1])}:4")
        PL.bar(b, f"{nm(r)}:4")
    elif n == "導火線":
        MUF[0].bar(b, piano_arp16(ch, "B3", "B5")); MUF[1].bar(b, piano_left8(ch, "E2"))
    elif n == "花火のあと":
        if i < 4:
            for j in range(3): PC[j].bar(b, f"{nm(v3[j])}:1.5 {nm(v3[j])}:1 {nm(v3[j])}:1.5")
            PL.bar(b, f"{nm(r)}:2 {nm(r + 12)}:2")
        elif i == 4:
            vv = voice(ch, 66, 4)
            for j in range(3): PC[j].bar(b, f"{nm(vv[j + 1])}:4")
            PL.bar(b, f"{nm(r)}:4")
        elif i in (6, 8, 10): PM.bar(b, KF.mel(["R:2 5':1 3':1", "R:2 1'':1 5':1", "R:1 3':3"][(i - 6) // 2], oct=4))

# ================= ギター =================
def strum(st, b, pat):
    # 4回め: サビで歪みギターを消すと点数が上がった（7.28 → 7.80）。パワーコードだけにすると下がった（7.0）→ 形はそのままで、音量を下げる（-4dB）
    st.bar(b, pat, G2.low_shape(ch_(b).split("/")[0]) if st is not GCL else G2.open_shape(ch_(b).split("/")[0]))
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); ch = ch_(b)
    if n == "栓を開ける" and i >= 4:
        strum(GCL, b, "D-u-D-U-D-u-D-U-" if i < 11 else "D-------D-------"); strum(GOL, b, "D---------------" if i < 11 else "D-------D-------")
    elif n == "A1" and i >= 8:
        strum(GCL, b, "D-----U-D-U-D-U-")
    elif n == "A2":
        GCL.arp(b, "0-2-4-3-5-3-4-2-" if i % 2 == 0 else "0-3-4-5-2-4-3-5-", G2.open_shape(ch.split("/")[0]))
    elif n.startswith("B") and i < L - 1:
        strum(GCL, b, "D-------D---D-U-" if i < 4 else "D-u-D-u-D-u-D-u-"); strum(GOL, b, "D---------------")
    elif n in ("サビ1", "サビ2") or (n == "最後のサビ" and i >= 8):
        p = "D-U-D-U-D-U-D-U-" if i % 2 == 0 else "D-U-D---D-U-D-U-"                # 8分のかき鳴らし（ジャンジャン）
        # 5回め: 歪みギターでかき鳴らすと、どの形・音量・弾き方でもサビの点数が下がった（消すと 7.80）。光の川でも左右の歪みは -10dB にしていた →
        #   かき鳴らしはクリーン（右）、歪みは左だけで小さく、のばす一打（ジャーン）にして厚みだけ足す
        strum(GCL, b, p); strum(GOL, b, "D---------------" if i % 2 == 0 else "D-------D-------")
    elif n == "間奏":
        strum(GCL, b, "D---D---D---D---"); strum(GOL, b, "D---------------")
        GLEAD.bar(b, K.mel(GHOOK[i % 4], oct=4))
    elif n == "ソロ":
        if i < 8: strum(GCL, b, "D-----U-D-U-D-U-")
        else: GLEAD.bar(b, K.mel(GSOLO[i - 8], oct=4)); strum(GCL, b, "D-U-D-U-D-U-D-U-")
    elif n == "Cメロ":
        GCL.arp(b, "0---2---4---3---" if i < 8 else "0-2-4-3-5-3-4-2-", G2.open_shape(ch.split("/")[0]))   # 光の川のクリーンのアルペジオ
    elif n == "花火のあと" and i < 4:
        strum(GCL, b, "D-U-D-U-D-U-D-U-"); strum(GOL, b, "D---------------")
    elif n == "花火のあと" and i == 4:
        strum(GCL, b, "D---------------"); strum(GOL, b, "D---------------")
# サビ2: 歌が休む小節（偶数小節）で、リードギターが合いの手（BGM では旋律がリードギターなので入れない）
if VOCAL:
    ANS = ["R:2 5':0.5 6':0.5 1'':1", "R:2 3':0.5 5':0.5 6':1", "R:2 1'':0.5 7':0.5 5':1", "R:2 4':0.5 5':0.5 7':1"]
    for i, b in enumerate(sc("サビ2")):
        if i % 2 == 1: GLEAD.bar(b, K.mel(ANS[(i // 2) % 4], oct=4))
for st in (GCL, GOL, GOR): st.end(min(S.nb, (st.last or 0) + 1))

# ================= ベース（1本の線）=================
# v3: 前の版と同じベースの型（sing_bass の walk・climb・drive・run）を使っていて、前の版と 75% 同じ形だった → この曲のために書き直す。
#   どの型も「根音 → 和音の音 → 次の根音へ、音階のとなりの音から近づく」線。同じ音を続けて打たない（人間「連打で引っかかる」）。8分で走る所はオクターブで行き来する
from vp25_lib import chord_pcs as _cpcs, parse_chord as _pch
MOD = sc("最後のサビ")[0]
SCALE = lambda b: ([4, 6, 8, 9, 11, 1, 3] if b < MOD else [6, 8, 10, 11, 1, 3, 5])
pb = [40]
def bpick(pc, near, lo=28, hi=47): return min((m for m in range(lo, hi + 1) if m % 12 == pc), key=lambda m: abs(m - near))
def broot(c): r_, q_, bs_ = _pch(c); return midi(bs_ + "2") % 12
def app(tgt, frm, b, avoid=()):
    sc_ = SCALE(b); ups = [m for m in range(tgt + 1, tgt + 3) if m % 12 in sc_]; dns = [m for m in range(tgt - 2, tgt) if m % 12 in sc_][::-1]
    for a in (dns + ups if frm < tgt else ups + dns) + [tgt - 1, tgt + 1]:
        if a not in (tgt, frm) + tuple(avoid): return a
    return tgt + 7
def bline(b, kind):
    c = ch_(b); r = bpick(broot(c), pb[0]); nxt = ch_(b + 1) if b + 1 < S.nb else c
    tgt = bpick(broot(nxt), r); pcs = sorted(_cpcs(c))
    mid = next((m for m in range(r + 3, r + 8) if m % 12 in pcs), r + 7)
    a = app(tgt, mid, b, (r,)); o = r + 12 if r + 12 <= 52 else r - 12
    t = {"long": f"{nm(r)}:4", "end": f"{nm(r)}:3 {nm(a)}:1", "walk": f"{nm(r)}:2 {nm(mid)}:1 {nm(a)}:1",
         "oct8": f"{nm(r)}:0.5 {nm(o)}:0.5 {nm(r)}:0.5 {nm(o)}:0.5 {nm(r)}:0.5 {nm(o)}:0.5 {nm(mid)}:0.5 {nm(a)}:0.5",
         "push": f"{nm(r)}:1.5 {nm(o)}:0.5 {nm(mid)}:1 {nm(a)}:1",
         "sync": f"{nm(r)}:1.5 {nm(mid)}:1 {nm(o)}:0.5 {nm(a)}:1"}[kind]
    BASS.bar(b, t); pb[0] = a if kind != "long" else r
BRIFF = ["E1:0.75! E2:0.25 R:0.5 B1:0.5 D2:0.5 D#2:0.5 E2:1", "E1:0.75! E2:0.25 R:0.5 G#1:0.5 A1:0.5 A#1:0.5 B1:1"]    # 前奏の頭: ベースだけの句（半音で上がって次へ）
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); r = low(ch_(b), "E1")
    if n == "栓を開ける":
        if i < 2: BASS.bar(b, BRIFF[i]); pb[0] = 35
        else: bline(b, "walk" if i < 4 else "oct8")
    elif n == "A1": bline(b, "end" if i < 8 else "walk")
    elif n == "A2": bline(b, "sync" if i % 2 == 0 else "walk")
    elif n.startswith("B"):
        if i < L - 1: bline(b, "walk" if i < 4 else "push")
    elif n in ("サビ1", "サビ2") or (n == "最後のサビ" and i >= 8): bline(b, "oct8" if i % 4 != 3 else "push")
    elif n == "最後のサビ": bline(b, "long")
    elif n == "間奏": bline(b, "oct8")
    elif n == "ソロ": bline(b, "sync" if i < 8 else "oct8")
    elif n == "Cメロ": bline(b, "long" if i < 8 else "walk")
    elif n == "導火線": BASS.bar(b, f"{nm(r)}:4" if i < 3 else f"{nm(r)}:1 {nm(r + 12)}:1 {nm(r + 7)}:1 R:1")
    elif n == "花火のあと" and i < 4: bline(b, "oct8")
    elif n == "花火のあと" and i == 4: BASS.bar(b, f"{nm(r)}:4")

# ================= B のおわりのキメ（全員）: B1 と B2 で形を変える =================
for name, kime, dr in (("B1", "X:1.5! X:1! X:1.5!", ("X.....X...X.....", "X.....X...X.xxXX")),
                       ("B2", "X:0.75! X:0.75! X:1.5! X:1!", ("X..X..X.....X...", "X..X..X.....xXXX"))):
    b = sc(name)[-1]; ch = ch_(b); pw = power(ch, "E2"); r = low(ch, "E1"); vv = voice(ch, 66, 3)
    BASS.bar(b, kime.replace("X", nm(r)))
    for j in range(3): PC[j].bar(b, kime.replace("X", nm(vv[j])))
    PL.bar(b, kime.replace("X", nm(low(ch, "E2"))))
    GOL.bar(b, "D-----D---D-----" if name == "B1" else "D--U--D-----D---", G2.low_shape(ch.split("/")[0]), feel=16)
    GOR.bar(b, "D-----D---D-----" if name == "B1" else "D--U--D-----D---", G2.low_shape(ch.split("/")[0]), feel=16)
    D.set(b, dr[0], dr[1], "." * 16); D.cym(b, "C2:1.5! G2:1! C2:1.5!" if name == "B1" else "C2:0.75! G2:0.75! C2:2.5!")

# ================= ドラム（Naked Drums。場面ごとに合う、シンプルな型を変える）=================
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n.startswith("B") and last: continue
    if n == "栓を開ける":
        if i < 2: D.set(b, "X...X...X...X...", "." * 16, "." * 16); continue    # v3: ベースだけだと小さすぎた（本体より -15.6dB）→ キックの4分をそえる
        if i < 4: D.set(b, "X.......X.......", "........" + ("....X.X." if i == 3 else "........"), "x.x.x.x.x.x.x.x.") if i == 3 else D.set(b, "." * 16, "." * 16, "x...x...x...x...")
        elif i < 11: vgroove(D, b, "beat8", ghosts=0.2, seed=b, h="X.x.X.x.X.x.X.xO" if i % 4 == 3 else None)
        else: put_fill(D, b, "tomdown")
        if i == 4: crash(D, b)
    elif n == "A1":
        if i < 8: vgroove(D, b, "half", ghosts=0.15, seed=b, h="x.x.x.x.x.x.x.x.")          # 半分の速さに感じる（歌を聞かせる）
        else:
            vgroove(D, b, "beat8", ghosts=0.25, seed=b); D.cym(b, ("F2:0.5 " if i % 4 == 0 else "D2:0.5 ") + "D2:0.5 " * 7); D.H[b] = "." * 16   # ライドで刻む
        if i == 7: put_fill(D, b, "small")
    elif n == "A2":
        vgroove(D, b, "vrock2", ghosts=0.4, seed=b, h="xxXxxxXxxxXxxxXx")                 # 16分のハイハット
        if i == 0: crash(D, b)
        if i == 7: put_fill(D, b, "tomtrip")
    elif n.startswith("B"):
        vgroove(D, b, "four" if i >= 4 else "beat8", ghosts=0.2, seed=b)
        if i == 0: crash(D, b, "G2")
        if i == L - 2: put_fill(D, b, "build")
    elif n in ("サビ1", "サビ2") or (n == "最後のサビ" and i >= 8):
        name = "vrock2" if (n != "サビ2" or i >= 8) else "bigbeat"
        vgroove(D, b, name, ghosts=0.3, seed=b, h="X.x.X.x.X.x.X.xO" if i % 4 == 3 else None)
        if (n == "最後のサビ" and i == 8) or (n != "最後のサビ" and i % 8 == 0): crash(D, b, "C2" if i % 16 in (0, 8) else "G2")
        if i % 8 == 7 and not last: put_fill(D, b, "snare16" if i % 16 == 7 else "tomtrip")
        if last and n != "最後のサビ": put_fill(D, b, "tomdown")
    elif n == "最後のサビ":                                                        # 前半8小節: ピアノと歌だけ（最後の小節だけ、スネアの助走）
        if i == 7: put_fill(D, b, "build")
    elif n == "間奏":
        vgroove(D, b, "break1", ghosts=0.35, seed=b)
        if i == 0: crash(D, b)
        if 4 <= i < 7: D.cym(b, "D2:0.5 " * 8); D.H[b] = "." * 16
        if last: put_fill(D, b, "snare16")
    elif n == "ソロ":
        vgroove(D, b, "break2" if i < 8 else "vrock2", ghosts=0.35, seed=b)
        if i in (0, 8): crash(D, b)
        if i == 7: put_fill(D, b, "tomtrip")
        if last: put_fill(D, b, "tomdown")
    elif n == "Cメロ":
        vgroove(D, b, "half", ghosts=0.2, seed=b, h="." * 16)
        D.cym(b, ("E2:1 " if i % 4 else "C2:1 ") + "E2:1 E2:1 E2:1")                     # ライドのカップ
        if i == 7: put_fill(D, b, "tomtrip")
        if last: put_fill(D, b, "build")
    elif n == "導火線":
        D.set(b, "X...X...X...X...", "." * 16, "." * 16)
        if i == 3: D.set(b, "X...X...X.X.XXXX", "." * 16, "." * 16)
    elif n == "花火のあと":
        if i < 4:
            vgroove(D, b, "vrock2", ghosts=0.25, seed=b)
            if i == 0: crash(D, b, "C2", 8)
            if i == 3: put_fill(D, b, "snare16")
        elif i == 4: D.set(b, "X" + "." * 15, "X" + "." * 15, "." * 16); crash(D, b, "C2", 8)   # 全員で1回

S.keep_drums = {sc("B1")[-1], sc("B2")[-1]}
SIL.add(sc("導火線")[-1], 3, 4)                    # 導火線の最後の1拍は無音
SIL.apply()
S.fade_out = 0
S.desc = ("仮: ボカロ曲（作り直し）の02を一から編曲し直した版。J-POP（ピアノとバンド）。E長調・178。最後のサビは +2（F#）。旋律と歌詞は前の版のまま。"
          "ベースだけで始まり、ピアノとサイダーの泡の音（四角い音の駆け上がり）、バンドへ。A1 は半分の速さに感じるドラムと裏の短い和音、A2 は16分のハイハットと分散和音、"
          "サビは8分のかき鳴らしと前に出したピアノ、ソロはピアノとギターの掛け合い、Cメロは光の川のクリーンのアルペジオ、最後のサビは前半ピアノと歌だけ。全員で1回鳴らして止まり、泡の音だけが残る。")
season(S, 0, "夕方の蝉", S.beats * 2, vol=0.06)
S.no_depth = True
S.flags += " --space hall --space-wet 0.14"
if not VOCAL: S.flags = S.flags.replace("--master -13.5", "--master -14.8")   # BGM: 仕上げで高い所を持ち上げる分、最後のサビの頭で山が 0.999 をこえた（14点）→ 少しだけ下げる（v15: 参考の音をもどしてまた 14点 → -14.8）
# v2: 仕上げの音量は人間の決めた標準（-13.5 LUFS）のまま。-11 にしていた v1 は、全員で鳴るサビで押しつぶされて点数が 5〜6 に下がった
teto(S, LY, None, vocal_level=0.62, settings={"legato": 0.03, "glide": 1.3, "gainSmooth": 0.07, "consonant": 2.0},
     special={"最後のサビ": 0.5, "Cメロ": -0.45, "A1": 0.25, "A2": 0.3})

# ---- 調声（この曲用。2026-12-05 人間「ボカロ曲作る時必ず調声するようにして」）。声は1種類（クリア）で通す ----
#   A: 語るように、句の頭を少し強く、のばす音だけゆらす。B: 数え歌の「じゅう、きゅう、はち」は1音ずつはっきり（強く）、上がる音はしゃくる。
#   サビ: 同じ音の3連打は2つめを少し弱く、跳んだ音はしゃくって強く、「すきだよ」ののばしはゆらす。Cメロ: やわらかく、のばす音を長くゆらす
if VOCAL:
    from vt3x_lib import load, save, remark
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k_ = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]; rep = x["prev"] is not None and x["midi"] == x["prev"]
        if k_ == "verse":
            if x["head"]: mk += "!"
            if L_ >= 1.5: mk += "~"
            if x["tail"] and L_ < 1: mk += "?"
        elif k_ == "pre":
            if L_ <= 0.5 and not rep: mk += "!"
            if up and x["midi"] >= x["prev"] + 2: mk += "/"
            if L_ >= 2: mk += "~"
        elif k_ == "chorus":
            if up and x["midi"] >= x["prev"] + 3: mk += "!/"
            elif x["head"]: mk += "!"
            elif rep and L_ <= 0.5: mk += "?"
            if L_ >= 1.5: mk += "~"
        elif k_ == "bridge":
            if L_ >= 1: mk += "~"
            if up and x["midi"] >= x["prev"] + 4: mk += "/"
        return mk
    remark(_sys.argv[1], S, tune)
    js = load(_sys.argv[1])
    # 声の芯は、人間が「めちゃくちゃ好き」と言った眠れない辞書（u15-02 v4vo）の調声を出発点にする（光の川と同じやり方）
    _nj = load("/mnt/user-data/outputs/vbq/u15-02-0302a-v4vo.json")["vocals"][0]
    for _k, _v in _nj.items():
        if _k not in ("notes", "dynamics", "vibratoMap"): js["vocals"][0][_k] = _v
    js["vocals"][0].update({"legato": 0.03, "consonant": 2.0, "auto": 0.8, "humanPitch": 0.8, "glideFloor": 0.06, "vibrato": 36})
    for p_ in js["parts"]:                       # 歌の版: 言葉の聞こえる帯域（2.4kHz）を、ピアノとギターで少しあける。伴奏は 0.9 倍（人間の決まり）
        if p_["role"].startswith(("ピアノ", "Lギター", "Rギター", "ギター（うた")):
            p_.setdefault("fx", []).append({"type": "eq", "low": 0, "mid": -3, "midHz": 2400, "high": 0})
        p_["volume"] = round(p_.get("volume", 0.1) * 0.9, 4)
    save(_sys.argv[1], js)
from vt3x_lib import load as _ld, save as _sv
js = _ld(_sys.argv[1])
if not VOCAL:
    # BGM の版: 歌がない分、高い所（ハイハット・シンバル・ピアノの上）がとがって、仕上げで音割れした（22点・5〜10kHz が -4.7dB）→ 高い所を少し下げる
    for p_ in js["parts"]:
        if p_["instrument"] in ("hihat", "crash", "ride"): p_["volume"] = round(p_.get("volume", 0.07) * 0.6, 4)
        if p_["instrument"] in ("kick", "snare", "tom"): p_["volume"] = round(p_.get("volume", 0.1) * 0.85, 4)   # 太鼓の頭の山が音割れの元（16点）
        if p_["role"].startswith(("ピアノ", "Rギター", "Lギター", "ギター（うた")): p_.setdefault("fx", []).append({"type": "eq", "low": 0, "mid": 0, "midHz": 1000, "high": -2.5})
for st in (GCL, GOL, GOR): st.velocity(js)
# ---- 音の置き場所（2026-12-09 人間「全体の音バランスみて。調整して最後にミックスダウンして。音の位置を左右、上下どのように配置するか考えて」）----
#   v6 まで: ピアノは全部 -0.12、ハイハット・シンバル・タムは真ん中で、左右がせまく、ピアノの和音とベースが同じ所（低中域）に重なっていた。
#   左右: 真ん中＝歌・キック・スネア・ベース・ピアノの旋律（いちばん大事な線は真ん中）。ピアノは本物のピアノの向き（低い音は左・高い音は右）に少し広げる。
#         ギターは左右に分ける（右＝クリーンのかき鳴らし、左＝うすい歪みののばし）。合いの手・ソロのギターは歌の反対の左寄り、泡の音は右から（やまびこで左右に回る）。
#         ドラムは叩く人から見た向き（ハイハット右・シンバル左）に少しだけ。
#   上下（音の高さの居場所）: 低い所（〜120Hz）はキックとベースだけ → ピアノの左手は 70Hz より下を切り、250Hz を少しへこませる。ピアノの和音は 180Hz より下を切る。
#         ベースは 300Hz を少しへこませて、ピアノとギターに低中域をゆずる。
#         ミックスダウンで、サビの「和音の楽器の低中域がベースより +10.5dB」（こもる）→ ピアノは主役なので下げず、ギターの低い弦の音を切る
#         （クリーンのかき鳴らしは 260Hz・歪みは 230Hz より下。ギターは和音の明るい所を受け持ち、低い所はベースとピアノの左手にまかせる）。歌の版では 2.4kHz を歌にあける（上で済み）。泡とハイハットはいちばん上。
#   前後（響きの量）: 歌とピアノの旋律がいちばん前（響き少なめ）、ピアノの和音・ベース・ドラムが中、ギターが少し奥、泡の音がいちばん奥
#         2回め: ギターの低い所を切っても数字が変わらなかった → 低中域の元はピアノ。左手（ベースと同じ根音をオクターブで弾く）は 120Hz より下を切って 250Hz を -4dB、
#         右手の和音は 230Hz より下を切って 350Hz を -2dB（ピアノの音量は下げない）
PLACE = [("ピアノ（左手）", -0.18, 0.16, [HP(120), {"type": "eq", "low": 0, "mid": -4.0, "midHz": 250, "high": 0}]),
         ("ピアノ（右手の和音", 0.12, 0.2, [HP(230), {"type": "eq", "low": 0, "mid": -2.0, "midHz": 350, "high": 0}]), ("ピアノ（右手）", 0.2, 0.2, [HP(150)]), ("ピアノ（うた・ソロ）", 0.0, 0.14, []),
         ("こもったピアノ", 0.0, None, []), ("Rギター（クリーン）", 0.5, 0.28, [HP(260)]), ("Lギター（うすい歪み）", -0.5, 0.3, [HP(230)]), ("Rギター（うすい歪み）", 0.55, 0.3, [HP(230)]),
         ("ギター（うた", -0.25, 0.18, []), ("サイダーの泡", 0.35, 0.3, [HP(400)]), ("ハイハット", 0.22, None, []), ("シンバル", -0.18, None, []),
         ("ベース", 0.0, None, [{"type": "eq", "low": 0, "mid": -1.5, "midHz": 300, "high": 0}])]
for p_ in js["parts"]:
    for key_, pan_, rv_, fx_ in PLACE:
        if p_["role"].startswith(key_):
            p_["pan"] = pan_
            if rv_ is not None: p_["reverb"] = rv_
            if fx_: p_["fx"] = list(p_.get("fx", [])) + fx_
            break
# ---- ミックスダウン（参考の音を外したあと、サビ1 と最後のサビを測った）----
#   ドラム -18.2・ベース -20.1・クリーンのかき鳴らし -29.4・歪み -27.5・ピアノ -33.2 dB。参考の音がピアノを大きく持ち上げていた分がなくなり、ピアノがいちばん小さかった。
#   ピアノとバンドの曲で、ピアノは主役 → ドラムの -3dB くらいに（+12dB）。クリーンは -6dB くらい（+5.5dB）、歪みは厚みだけ（+1.5dB）
GAIN = {"ピアノ": 12.0, "こもったピアノ": 6.0, "Rギター（クリーン）": 4.5, "Lギター（うすい歪み）": 0.5, "Rギター（うすい歪み）": 0.5, "ギター（うた": 3.0}   # 2回め: サビで低中域が +5.1dB → ギターだけ -1dB（ピアノは主役なので下げない）
for p_ in js["parts"]:
    for k_, v_ in GAIN.items():
        if p_["role"].startswith(k_): p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2); break
# 2026-12-09 3回め: 参考の音を外すと点が 7.85→7.38（歌）・7.91→7.04（BGM）に下がった（高い所を足しても戻らない）。
#   参考の音はドラム・ベース・ギターの音作りにも効いていた → 参考の音はもどし、ピアノ（とえらんだパート）だけ keepTone で外す
REFMODE = _os.environ.get("REFMODE", "p")   # p: ピアノだけ外す（試しで BGM 8.13。ギターも外す pg は 7.77）
if REFMODE:
    _fl = open(_sys.argv[1] + ".flags").read().strip()
    if "--ref-tone" not in _fl: open(_sys.argv[1] + ".flags", "w").write(_fl + " --ref-tone glossy-jrock")
    keep_ = ("ピアノ", "こもったピアノ") + (("Rギター", "Lギター", "ギター（うた") if REFMODE == "pg" else ())
    for p_ in js["parts"]:
        if p_["role"].startswith(keep_): p_["keepTone"] = True
        elif REFMODE == "p" and p_["role"].startswith(("Rギター", "Lギター", "ギター（うた")): p_["gainDb"] = round(p_.get("gainDb", 0) - GAIN.get(next((k for k in GAIN if p_["role"].startswith(k)), ""), 0), 2)
# ---- ミックスダウン 3回め（参考の音をもどした v13p をサビ1・最後のサビで測った）----
#   ドラム -15.6・ベース -18.2・クリーン -20.6・歪み -23.0・泡 -16.9・ピアノ -10.1 dB（最後のサビはピアノ -7.4）。
#   参考の音がドラムとギターを持ち上げた分、+12dB のピアノが前に出すぎ（高い所のとがりも +7〜13dB）→ ピアノ -4・泡 -4・ギター -2・ベース +0.5
#   4回め（v14）: 最後のサビでピアノ -10.8・泡の高い所のとがり +11.8dB → ピアノをもう -2・泡をもう -3（ギターはこれ以上下げるとバンドがやせるので下げない）
MIXFIX = {"ピアノ": -6.0, "こもったピアノ": -6.0, "サイダーの泡": -7.0, "Rギター": -2.0, "Lギター": -2.0, "ギター（うた": -2.0, "ベース": 0.5}
if REFMODE == "p":
    for p_ in js["parts"]:
        for k_, v_ in MIXFIX.items():
            if p_["role"].startswith(k_): p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2); break
MIXDB = {k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)}
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").replace("g:", "").replace(".", "").strip()]
_sv(_sys.argv[1], js)
# v3: サビがその前の B より小さかった（-1.0dB）・最後のサビが小さかった → 場面の大きさをそろえる（サビを上げ、B を少し下げる）
from vt3x_lib import scene_gain as _sg
_sg(_sys.argv[1], S, {"サビ1": 1.15, "サビ2": 1.15, "最後のサビ": 1.35, "B1": 0.92, "B2": 0.92, "栓を開ける": 1.6, **({} if VOCAL else {"A1": 1.3, "サビ1": 1.08, "栓を開ける": 1.35, "最後のサビ": 1.25})})   # v14: サビ1 の入りで仕上げが -1.6dB 下げた → BGM はサビ1 を少し下げ、そのぶん A1 も下げてサビとの差を残す   # BGM の A1 は歌がない分小さく、仕上げが前奏のあとで -3.4dB 下げた
