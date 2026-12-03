# MN 01「午前1時の冷蔵庫」（仮）The Fridge Light at 1 A.M. — 重音テト（ウィスパーで通す）のボカロ。ローファイハウス。118・ト短調（サビは変ロ長調のひびき）。約4分4秒。
# 2026-12-03 人間「深夜2時のメロンソーダみたいな曲が欲しいな」→ 表を見て「良い」。
#   メロンソーダ（vt25_03）から受け継ぐもの: 夜の部屋の空気・ささやく低めの旋律・物語の小さな音・2小節だけ全部が消える静けさ・エレピの和音。
#   変えるもの: 物語（眠れない夜に冷蔵庫を開けて、その灯りの前で、送れないメッセージを打っては消す）・テンポ 122→118・調 Fm→Gm・和音の進み方
#   ・物語の音（冷蔵庫の低いうなり・氷の「カラン」・扉の「パタン」・返事の通知）・終わり方（扉を閉めて灯りが消える）・ドラム（電子 → 生ドラムの素直な音）。
# 場面と強さ: 灯り（とても弱い）→ A1（弱・16）→ サビ1（中）→ 止まる（2小節・うなりが止まって何も鳴らない）→ 間奏 → A2（弱・8）→ サビ2（中）
#   → ソロ（エレピ・フィルターが開く）→ Cメロ（とても弱い・「送信」を押す）→ サビ3（いちばん強い・でも控えめ。返事の通知が1回だけ）→ おわり（扉を閉める「パタン」）
# 旋律の性格: ささやくような低めの節（B♭3〜G4）。サビで少しだけ上がる（D4〜D5）。山は大きくしない。
# 歌詞: 曲名の言葉（冷蔵庫・午前1時）はそのまま歌わない。「っ」は使わない（人間 2026-11-30「っとーが上手く使えていない」）。
# v2: BGM 版の似た曲チェックで、エレピのソロが前の曲と 100% 重なった（メロンソーダのソロの形を写していた）→ ソロをこの曲のために書き直した。
# v1（7.74）: 前奏の最初の4秒が本体より −8dB → ベースを3小節めから・キックを5小節めから入れ、頭の和音を2回押す。
# 学び（2026-12-03）を最初から: 旋律は lead で鳴らす／チャンネル15まで（和音のパートは pan をそろえる）／前奏は場面の音量で持ち上げない／役割名に「リード」「旋律」を入れない。
from kp10_lib import *
import os as _os, random
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("86", "reizouko", "午前1時の冷蔵庫（仮）", "The Fridge Light at 1 A.M.", 118, 4, "G", "minor", "ローファイハウス（ボカロ）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.18"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.4
KA = Key("G", "minor")                       # oct 3 で 1 = G3
V_CH = ["Gm9", "Cm9", "Am7b5", "D7"]         # i → iv → ii° → V
C_CH = ["Ebmaj7", "F6", "Dm7", "Gm9", "Cm9", "F7sus4", "Bbmaj9", "D7"]
C_CH2 = ["Ebmaj7", "F6", "Dm7", "Gm9", "Cm9", "F7sus4", "Bbmaj9", "Bbmaj9"]
X_CH = ["Ebmaj7", "Ebm7", "Bbmaj9", "Gm9", "Cm9", "Cm9", "F7sus4", "F7"]       # Ⅳ → Ⅳm（ふっと切ない）
S.scene("灯り", 10, "intro", ["Gm9", "Ebmaj9"] * 5)
S.scene("A1", 16, "verse", V_CH * 4)
S.scene("サビ1", 16, "chorus", C_CH + C_CH2)
S.scene("止まる", 2, "break", ["Gm9", "Gm9"])
S.scene("間奏", 10, "break", V_CH * 2 + ["Ebmaj9", "D7"])
S.scene("A2", 8, "verse", V_CH * 2)
S.scene("サビ2", 16, "chorus", C_CH + C_CH2)
S.scene("ソロ", 8, "solo", C_CH)
S.scene("Cメロ", 8, "bridge", X_CH)
S.scene("サビ3", 16, "chorus", C_CH + C_CH2)
S.scene("おわり", 12, "outro", ["Ebmaj9", "F6", "Dm7", "Gm9", "Ebmaj9", "F6", "Bbmaj9", "Bbmaj9", "Gm9", "Gm9", "Gm9", "Gm9"])
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}

# ================= 歌（1 = G3。A3〜D5 の中で）=================
V = Voice(S, vol=0.17, delay=0.5, bright=-0.3, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
P7, P7b, P8, P6, P5 = "x.x.x.x.x.x.x-..", "x.xx.x.x.x.x--..", "x.x.x.x.x.x.x.x.", "..x.x.x.x.x.x-..", "..x.x.x.x.x-...."
SG.sing("A1", [(P7, "5 5 6 5 4 3 4", "しろいひかりが"), (P6, "3 4 5 4 3 2", "ゆかをてらす"), (P7b, "5 5 6 7 6 5 4", "ねむれないまま"), (P6, "4 3 2 3 4 3", "こおりがなる"),
               (P8, "5 5 6 5 4 3 4 5", "うちかけたことば"), (P7, "6 5 4 3 2 3 4", "まだおくれない"), (P7b, "3 4 5 6 5 4 3", "ひかるがめんに"), (P6, "4 3 2 3 2 3", "ゆびがとまる"),
               (P8, "5 5 6 5 4 3 4 5", "きどくのつかない"), (P6, "6 5 4 3 4 5", "ちいさなまど"), (P7b, "5 6 7 6 5 4 3", "ねむるまちには"), (P6, "4 3 2 3 4 3", "だれもいない"),
               (P7, "5 5 6 5 4 3 4", "もしもきみなら"), (P7b, "6 5 4 5 6 7 6", "なんていうかな"), (P7, "5 6 7 6 5 4 3", "とびらのおとが"), (P8, "4 3 4 5 4 3 2 3", "しずかにこたえる")])
SG.sing("A2", [(P7, "5 5 6 5 4 3 4", "あしたのことは"), (P6, "3 4 5 4 3 2", "あしたきめる"), (P7b, "5 5 6 7 6 5 4", "いまはこのまま"), (P6, "4 3 2 3 4 3", "ひかりのなか"),
               (P7, "5 5 6 5 4 3 4", "とけたこおりを"), (P6, "6 5 4 3 4 5", "ゆびでなぞる"), (P7b, "5 6 7 6 5 4 3", "かいてはけした"), (P7, "4 3 2 3 4 5 3", "ひとつのなまえ")])
Q7, Q5, Q8, Q5b = "..x.x.x.x.x.x.x.", "x---x.x.x---x-..", "..x.x.x.x.x.xxx.", "x.x.x---x---x-.."
def chorus(name, lines):
    deg = ["5 6 7 1' 7 1' 2'", "3' 2' 1' 7 1'", "5 6 7 1' 2' 1' 7", "6 7 1' 7 6",
           "5 6 7 1' 2' 3' 2' 1'", "2' 1' 7 6 5", "5 6 7 1' 7 1' 2'", "3' 2' 1' 2' 3'"]
    rh = [Q7, Q5, Q7, Q5b, Q8, Q5, Q7, Q5]
    rows = [(rh[k % 8], deg[k % 8], ly) for k, ly in enumerate(lines)]
    SG.sing(name, rows)
chorus("サビ1", ["おくらないけど", "おきてるよ", "しろいあかりの", "まえにいる", "つめたいてのひら", "あたためて", "きみのなまえを", "とじこめた",
                "おくらないけど", "おきてるよ", "こおりがとけて", "みずになる", "ことばのかずだけ", "ためいきが", "まどのむこうで", "まばたいた"])
chorus("サビ2", ["おくらないけど", "おきてるよ", "ねむいふりして", "まだおきて", "つめたいひかりが", "やさしくて", "きみのこえだけ", "さがしてる",
                "おくらないけど", "おきてるよ", "あさがくるまで", "このままで", "なにもいえずにね", "わらいあう", "まどのむこうは", "まだよるだ"])
chorus("サビ3", ["おくりだしたよ", "おきてるよ", "ちいさなおとが", "こたえたよ", "しろいあかりがね", "やわらいだ", "おやすみをいう", "まえにもう",
                "おくりだしたよ", "おきてるよ", "きみのことばが", "あたたかい", "とじたとびらのね", "むこうにも", "あしたのひかり", "まちわびる"])
SG.sing("Cメロ", [("x.x.x.x.x-------", "5 4 3 4 5", "ゆびさきで"), R_, ("x---x---x-------", "6 5 4", "おした"), R_,
                  ("x.x.x.x.x.x-----", "5 6 7 6 5 4", "しろいせかい"), R_, ("x---x---x---x---", "4 3 2 3", "しずまる"), R_])
assert not SG.BAD, SG.BAD

# ================= 音色（10 チャンネル）=================
EP = [S.track(f"エレピ（ガラスの電子ピアノ）{i + 1}", "keys", patch="kfbDxGlassEp", volume=0.05, pan=-0.05, reverb=0.3, sustain=0.9, fx=[LP(3600)]) for i in range(4)]
EPS = S.track("エレピのソロ（やわらかい電子ピアノ）", "lead", patch="surgeKeysLightEp", volume=0.1, pan=0.15, reverb=0.32, sustain=0.8, fx=[{"type": "pingpong", "beats": 0.75, "mix": 0.15, "feedback": 0.3}])
BASS = S.track("ベース", "bass", **finger_bass_spec(vol=0.2))
PAD = [S.track(f"やわらかいパッド{i + 1}", "pad", **pad_spec("surgePadPad2Mw", vol=0.035, pan=0, duck=0.3, sustain=1.6)) for i in range(3)]
HUM = S.track("冷蔵庫のうなり（低い正弦波）", "bass", patch="kfbSub", volume=0.035, pan=0)
ICE = S.track("氷の「カラン」（風鈴）", "pad", patch="seasonFx", volume=0.05, pan=0.4, reverb=0.35, sustain=0.6)
DOOR = S.track("扉の「パタン」・通知（効果音）", "guitar", patch="kawaiiFx", volume=0.05, pan=-0.2, reverb=0.25, modulate=False)
NOTE = S.track("返事の通知（ポップなベル）", "pad", patch="popBell", volume=0.06, pan=-0.3, reverb=0.25, sustain=0.4, fx=[{"type": "filter", "kind": "highpass", "freq": 700, "q": 0.7}])

# ================= エレピ（ローファイの和音。2拍めの裏と4拍めの裏で押す）・パッド =================
SOLO = ["G5:0.25 G5:0.25 R:0.5 Bb5:0.75 G5:0.25 F5:1 Eb5:0.5 D5:0.5", "C5:0.5 D5:0.25 F5:0.75 A5:1 R:0.5 G5:0.25 F5:0.75",       # この曲のために書いたソロ
        "F5:0.25 F5:0.25 R:0.5 A5:0.75 F5:0.25 D5:1 C5:0.5 A4:0.5", "Bb4:1.5 D5:0.5 G5:1 R:1",                                     # （同じ音2つ＋3度下がる＝氷の「カラン」の形）
        "Eb5:0.25 G5:0.25 Bb5:0.5 R:0.25 C6:0.75 Bb5:0.5 G5:0.5 Eb5:1", "F5:0.5 R:0.25 A5:0.25 C6:1 Bb5:0.25 A5:0.25 F5:1.5",
        "D6:0.75 C6:0.25 Bb5:0.5 F5:0.5 R:0.25 D5:0.25 F5:0.5 Bb5:1", "A5:0.5 F#5:0.5 D5:0.5 R:0.5 C5:0.25 A4:0.25 F#4:1 R:0.5"]
prev = None
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); ch = S.chords[b]
    v = voice(ch, 64, 4, prev=prev); prev = v
    if n == "止まる": continue
    if n == "おわり" and i >= 8:
        if i == 8:
            for j in range(4): EP[j].bar(b, f"{nm(v[j])}:4")
        continue
    if n in ("A1", "A2", "Cメロ", "灯り", "間奏"):
        if n == "灯り" and i < 2:
            for j in range(4): EP[j].bar(b, f"{nm(v[j])}:2.5 R:0.5 {nm(v[j])}:1")
        else:
            for j in range(4): EP[j].bar(b, f"R:1.5 {nm(v[j])}:2.5" if i % 2 == 0 else f"{nm(v[j])}:1.5 R:0.5 {nm(v[j])}:2")
    else:
        for j in range(4): EP[j].bar(b, f"R:0.5 {nm(v[j])}:1 R:1 {nm(v[j])}:0.5 R:0.5 {nm(v[j])}:0.5")
    if n == "ソロ": EPS.bar(b, SOLO[i])
    if n in ("サビ1", "サビ2", "サビ3", "ソロ", "おわり", "灯り"):
        pv = voice(ch, 60, 3)
        for j in range(3): PAD[j].bar(b, f"{nm(pv[j])}:4")

# ================= ベース（この曲の型: 1拍めを長く、3拍めの裏から上がる）=================
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); ch = S.chords[b]; r = low_root(ch, 31); f5 = r + 7; o = r + 12
    if n in ("止まる",) or (n == "灯り" and i < 2) or (n == "おわり" and i >= 9): continue
    if n in ("A1", "A2", "Cメロ", "灯り"):
        BASS.bar(b, f"{nm(r)}:2 R:0.5 {nm(f5)}:0.5 {nm(o)}:0.5 R:0.5" if i % 2 == 0 else f"{nm(r)}:1 R:1 {nm(r)}:0.5 R:0.5 {nm(f5 - 12 if f5 - 12 >= 28 else f5)}:1")
    else:
        BASS.bar(b, f"{nm(r)}:0.75 R:0.25 {nm(r)}:0.5 R:0.5 {nm(o)}:0.5 R:0.25 {nm(f5)}:0.75 R:0.5" if i % 2 == 0 else f"{nm(r)}:0.75 R:0.75 {nm(o)}:0.5 R:0.5 {nm(f5)}:0.5 {nm(o)}:0.5 R:0.5")

# ================= 物語の音 =================
rnd = random.Random(101)
for b in range(S.nb):
    n, i, L, k = S.scene_of(b)
    if n == "止まる": continue                                                          # うなりが止まる（何も鳴らない）
    if n == "おわり" and i >= 9: continue                                                # 扉を閉めたら、うなりも消える
    HUM.bar(b, "G1:4")                                                                   # 冷蔵庫の低いうなり（ずっと、とても小さく）
    if (n in ("灯り", "間奏") and i % 2 == 1) or (n in ("A1", "A2") and i % 4 == 3) or (n == "Cメロ" and i in (2, 6)):
        ICE.bar(b, "R:3 F4:1")   # 氷の「カラン」（句の終わりの合いの手）
DOOR.bar(0, f"{FXK['snap']}:0.5 R:3.5")                                                    # はじめ: 扉を開ける小さな音
DOOR.bar(S.sc("おわり")[8], f"R:2 {FXK['rim']}:0.5 R:1.5")                                 # おわり: 扉を閉める「パタン」
NOTE.bar(S.sc("サビ3")[3], "R:2.5 D5:0.25 G5:0.75 R:0.5")                                  # サビ3: 返事の通知（1回だけ）

# ================= ドラム（ローファイハウス。生ドラムの素直な音で、4つ打ちを軽く）=================
LOFI_H = "..x...x...x...xx"
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "灯り":
        if i >= 4: D.set(b, "X...X...X...X...", "................", LOFI_H if i >= 6 else "................")
    elif n in ("A1", "A2"):
        D.set(b, "X...X...X...X...", "....x.......x..o" if i % 2 else "....x.......x...", LOFI_H if i % 4 != 3 else "..x...x...x.O.x.")
    elif n in ("サビ1", "サビ2", "サビ3"):
        D.set(b, "X...X...X...X..x" if i % 4 == 3 else "X...X...X...X...", "....X..o....X...", "x.x.x.x.x.x.x.xO" if i % 2 else "x.O.x.O.x.O.x.O.")
        if i % 8 == 0: D.set(b, "X...X...X...X...", "....X..o....X...", ".xO.x.O.x.O.x.O.")
    elif n == "間奏":
        D.set(b, "X...X...X...X...", "................", LOFI_H if i >= 2 else "................")
    elif n == "ソロ":
        D.set(b, "X.....x...X.....", "....X.......X..o", "x.x.x.x.x.x.x.x.")
    elif n == "Cメロ":
        D.set(b, "X.......X.......", "................", "x...x...x...x..." if i >= 4 else "................")
        if last: D.set(b, "X.......X.......", "........x.x.xxxx", "................")
    elif n == "おわり":
        if i < 6: D.set(b, "X...X...X...X...", "....x.......x...", LOFI_H)
        elif i < 8: D.set(b, "X...X...X...X...", "................", "................")

S.fade_out = 0
S.desc = ("仮: 重音テト（ウィスパー）のボカロ。ローファイハウス・118・ト短調（サビは変ロ長調のひびき）。眠れない夜、冷蔵庫を開けて、その灯りの前で送れないメッセージを打っては消す。"
          "冷蔵庫の低いうなり・氷の「カラン」、2小節だけうなりが止まって何も鳴らない静けさ、エレピのソロ、Cメロで送信、サビ3で返事の通知、扉を閉める「パタン」で終わる。自作")
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "whisper", gains={}, swing=0.12, feel="laidback", human=0.3, kick=0.8)
