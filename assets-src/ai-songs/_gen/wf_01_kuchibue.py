# WF 01「全力疾走のバニラ」（仮）Vanilla at Full Sprint — 重音テト（キュート）のボカロ。アニメ調のキュートコアロック。200・イ短調（最後のサビは半音上）。約4分10秒。（もとは口笛のインスト「口笛は改札をすり抜けて」）
# 2026-12-03 人間「別の曲でこの録音を使って曲をアレンジしてインスト曲を作って」（録音 ec645d89-_____4.m4a・1分26秒・口笛のような澄んだ音）
#   → 「ジャズはやめて欲しいな。アニメ調のコアキュートロックにして。」→「ギターは参考の39番を使って。」
#   → v3 を聞いて（2026-12-04）「アクセントがないのと、もう少し聞きやすいまとまった編曲をした方がいい。録音の音はあくまで録音の音でしかないから。
#      ギターの引き方も色々入れて」「ドラムの音も変えよう。で空間をFXで作って。」「録音は今後その方向の旋律作りを必ず行うように決まりを作って。」
# v4（作り直し）:
#   旋律: 録音の音を写すのをやめ、録音の「形」（2音上がって同じ音をのばし、半音で下りて主音に落ちる／となりの音でゆれてから下がり、上へ登る）を元に、
#     句の終わりをのばす・休みで区切る・4つ目の句で落ち着く、聞きやすい旋律に作り直した。録音の半音のひっかかり（ド→ド♯）はフックの1か所だけ残す。
#   アクセント: サビの終わりの2小節は全員でそろえるキメ、Bメロの最後の1拍は全員止める、フックの頭は強いシンバルとキック。
#   ギター（見本の39番・コーラスなし）の弾き方: オクターブのリフ（走り出し・つなぎ）／8分のダウンのかき鳴らし（サビ）／短く切る和音と「チャッ」（A1）
#     ／16分で手を振るシンコペーション（A2・サビ2）／ほどいた和音（始まり・静けさ）／のばして響かせる和音（B・落ち）／単音のソロ（間奏）。
#   ドラム: crocell-punch → 生ドラム（Muldjord・jpop）。ゴースト・アクセント・ライド・フロアタム。
#   空間（FX）: 口笛＝ピンポンディレイ＋プレート／右ギター＝付点8分のディレイ＋プレート／左ギター＝ルーム／単音のギター＝ディレイ＋プレート
#     ／うすいきらきらのパッド（静かな場面）／逆回しのシンバル（サビの前）／ライザー／スネアだけ響きを足す／全体はホールの残響。
# 物語: 誰もいない朝の駅で口笛を吹きはじめる → 街が動き出す → 人ごみ → 赤信号 → 改札をすり抜けて走る → 口笛とギターのおいかけっこ
#   → ホームでひと息 → 電車が出る（半音上がる）→ ドアが閉まり、口笛だけが残る。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("90", "kuchibue", "全力疾走のバニラ（仮）", "Vanilla at Full Sprint", 200, 4, "A", "minor", "キュートコアロック（ボカロ・人間の録音から）")
S.kit = "crocell-punch"; S.flags = "--bass finger " + S.flags + " --space hall --space-wet 0.13"   # ドラム: 人間「バニラ、ドラムの音変えようか」（2026-12-04）→ TRiDENT の crocell-punch（7.65）と電子ドラム（7.38）をくらべて A
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(c) if k == 0 else NAMES[(PCX[c] + n) % 12] for k, c in enumerate(ch.split("/")))

HKC = ["Dm9", "Ammaj7", "Fmaj7", "Am7", "Dm7", "Em7", "Bm7b5", "E7sus4"]          # フック（前奏・走り出しの後半・静けさ）
CH = ["Bbmaj7", "Amaj7", "Fmaj7", "Am7", "Dm9", "Em7", "Fmaj7", "E7"]             # サビ（同じ旋律に、明るい長調の A）
R4 = ["Am9", "Fmaj7", "Dm9", "E7"]                                                 # リフ
VA = ["Am9", "Fmaj7", "Dm9", "Am7", "Am9", "Fmaj7", "Bm7b5", "E7"]                 # A
VB = ["Fmaj7", "E7", "Dm9", "Am9", "Fmaj7", "E7", "Gm7", "E7"]                     # B
IL = ["A7", "Ebmaj7", "Bbmaj7", "A", "Bbmaj7", "A", "Fmaj7", "E7"]                 # 間奏
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("始まり", 8, "intro", HKC)
scene("走り出し", 16, "drop", R4 * 2 + HKC)
scene("A1", 16, "verse", VA * 2)
scene("B1", 8, "pre", VB)
scene("サビ1", 16, "chorus", CH * 2)
scene("つなぎ", 8, "drop", R4 * 2)
scene("A2", 16, "verse", VA * 2)
scene("B2", 8, "pre", VB)
scene("サビ2", 24, "chorus", CH * 3)
scene("間奏", 24, "solo", IL * 3)
scene("静けさ", 16, "bridge", [c for c in HKC for _ in (0, 1)])
scene("落ち", 8, "pre", VB)
scene("溜め", 4, "break", ["Bbmaj7", "Bbmaj7", "E7", "E7"])
scene("最後のサビ", 24, "chorus", [tp(c, 1) for c in CH * 3])
scene("終わり", 10, "outro", [tp(c, 1) for c in HKC] + ["Bb", "Bb"])

S.plain_scenes = tuple(SC)       # キックを自動でばらさない（kick_vary・spice を止める。人間「キックがバラバラすぎて聞きにくい」2026-12-04）。手数は台本の型とフィルで出す
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（録音の形を元に作り直した。1つの句＝2小節）=================
# フック: 録音の「レ・ミ・ミ（のばす）・ド→ド♯（ひっかかり）・ラ・ソ♯・ラ」の形
HK = [["D6:0.5 E6:0.5 E6:1! R:0.5 C6:0.25 C#6:0.25 B5:0.5 A5:0.5", "G#5:1 A5:0.5 B5:0.5 A5:2"],
      ["E6:0.5 F6:0.5 E6:1! R:0.5 C6:0.5 D6:0.5 E6:0.5", "A5:1.5 G5:0.5 A5:2"],
      ["F6:0.5 E6:0.5 D6:1! R:0.5 A5:0.5 C6:0.5 D6:0.5", "E6:1.5 D6:0.5 C6:1 B5:1"],
      ["F6:0.5 E6:0.5 C6:0.5 D6:0.5 R:0.5 B5:0.5 C6:0.5 B5:0.5", "A5:3 R:1"]]
# A: 録音の出だしの「となりの音でゆれて、下がって、上へ登る」形（低めの音域）
VM = [["B5:0.5 C6:0.5 B5:0.5 A5:0.5 E5:1 R:0.5 G5:0.5", "A5:0.5 G5:0.5 A5:0.5 B5:0.5 C6:2"],
      ["A5:0.5 G#5:0.5 C6:0.5 D6:1 A5:0.5 B5:0.5 G5:0.5", "E5:1 A5:0.5 G5:0.5 E5:2"],
      ["B5:0.5 C6:0.5 B5:0.5 A5:0.5 E5:1 R:0.5 G5:0.5", "A5:0.5 G5:0.5 A5:0.5 B5:0.5 D6:2"],
      ["B5:0.5 A5:0.5 G#5:0.5 B5:0.5 E6:1 D6:0.5 B5:0.5", "G#5:2 E5:1 R:1"]]
# B: 録音の中ほどの「上から下りて、半音で登ってためる」形
BM = [["A5:1 G5:0.5 F5:0.5 E5:1 C5:1", "D5:0.5 E5:0.5 F5:0.5 G5:0.5 G#5:2"],
      ["R:0.5 E5:0.5 A5:0.5 B5:0.5 C6:1 B5:1", "A5:4"],
      ["A5:1 G5:0.5 F5:0.5 E5:1 C5:1", "D5:0.5 E5:0.5 F5:0.5 G5:0.5 Bb5:2"],
      ["B5:0.5 C6:0.5 D6:0.5 E6:0.5 G#5:1 B5:1", "R:4"]]
# 間奏: 口笛の呼びかけ（録音の後半の、長くのばす節の形）と、ギターの答え
CALL = [["C#6:0.5 C#6:0.5 E6:0.5 G6:0.5 F6:0.5 E6:0.5 C#6:1", "D#6:1 D6:1 Bb5:2"],
        ["Bb5:0.5 A5:0.5 Bb5:0.5 D6:0.5 C6:1 A5:1", "G#5:1 A5:1 E5:2"]]
ANS = ["D5:0.5 F5:0.5 A5:1! A#5:0.5 A5:0.5 F5:1", "E5:0.5 C#5:0.5 E5:0.5 A5:1.5! G#5:0.5 A5:0.5",
       "C5:0.5 E5:0.5 A5:0.5 C6:1! B5:0.5 A5:0.5 E5:0.5", "G#5:1.5 F5:0.5 D5:0.5 B4:0.5 G#4:1",
       "F5:0.25 G5:0.25 A5:0.5 D6:1! C6:0.5 A5:0.5 G5:0.5 F5:0.5", "E5:1 C#5:0.5 E5:0.5 G#5:0.5 A5:1.5!",
       "A5:0.5 G5:0.5 E5:0.5 C5:0.5 E5:1! G5:0.5 A5:0.5", "B5:1 G#5:1 E5:0.5 D5:0.5 B4:1"]
# リフ（左ギターのオクターブ。根音から跳ねて、拍の裏で食う）
RIFF = {"Am9": "A3:0.5! A3:0.5 C4:0.5 A3:0.5 D4:0.5! C4:0.25 A3:0.25 E4:1", "Fmaj7": "F3:0.5! F3:0.5 A3:0.5 F3:0.5 C4:0.5! A3:0.25 F3:0.25 E4:1",
        "Dm9": "D3:0.5! D3:0.5 F3:0.5 D3:0.5 A3:0.5! F3:0.25 D3:0.25 C4:1", "E7": "E3:0.5! G#3:0.5 B3:0.5 D4:0.5 E4:1! D4:0.5 B3:0.5"}


def tok(x, t=0, k=1):
    if x.startswith("R"): return f"R:{float(x.split(':')[1]) * k:g}"
    n_, d = x.split(":", 1); acc = "!" if d.endswith("!") else ""
    return f"{N(midi(n_) + t)}:{float(d.rstrip('!')) * k:g}{acc}"


def mel(tr, b, two, t=0, k=1):
    """2小節の句を b 小節めから置く（t＝半音ずらし・k＝長さの倍率）"""
    for j, s in enumerate(two): tr.bar(b + j * k, " ".join(tok(x, t, k) for x in s.split()))


# ================= 歌（重音テト・キュートで通す。口笛の旋律を歌える高さに下げ、細かい飾りは1文字にまとめた）=================
# 物語（2026-12-04 人間「曲名を変えよう。なんか、急ぎの曲にして。あと、歌入れよう」）: 夜、コンビニでアイスを2つ買った。家で待つ「きみ」へ、とける前に走って帰る。
#   はじめは「終電まであと四分」にしたが、「終電バイバイ」（終電の夜）・「日の出まであと2分」（〜まであと〜分）と似るので変えた。
# 歌詞: 「っ」「ー」は使わない。曲名の言葉（全力疾走・バニラ）は歌わない。比喩: 秒針＝はねるうさぎ。
def down(two, edit=None): return [" ".join(tok(x, -12) for x in bar_.split()) for bar_ in two]
VMV = [down(x) for x in VM]
BMV = [down(BM[0]), [down(BM[1])[0], "G#4:1 A4:3"], down(BM[2]), down(BM[3])]
HKV = [["D5:0.5 E5:0.5 E5:1! R:0.5 C#5:0.5 B4:0.5 A4:0.5", "G#4:1 A4:0.5 B4:0.5 A4:2"],
       down(HK[1]), down(HK[2]), [down(HK[3])[0], "B4:1 A4:2 R:1"]]
KIMEV = ["E5:0.75! E5:0.75! D5:1! C5:0.5! B4:1!", "A4:0.75! C5:0.75! E5:0.5! D5:0.5 A4:1.5!"]
LYA = {"A1": ["ふくろのなか", "ふたつぶん", "つめたいかけら", "かかえて", "はりのうさぎ", "はねていく", "いそげいそげと", "かぜ",
              "ひとのなみを", "すりぬけて", "かたをすくめて", "ごめんね", "ほどけたくつ", "そのままで", "まだまにあうよ", "ほら"],
       "A2": ["まどのあかり", "みえてきた", "あかいしんごう", "まばたき", "こころのおと", "うるさいよ", "ふくろをだいて", "とぶ",
              "ちいさなほし", "ひとつだけ", "よぞらのすみに", "ひかるよ", "いきがきれて", "もうすこし", "あきらめないで", "ゆけ"]}
LYB = {"B1": ["あかいいろ", "たちどまる", "こどうがね", "なる", "かぞえたら", "まにあうの", "はやくあおに", ""],
       "B2": ["ふりむけば", "きょうのこと", "ためいきが", "ふる", "それでもね", "あいたいの", "あおにかわれ", ""]}
CA = ["かどをまがり", "さかみち", "かけあがれば", "つきが", "ゆれてわらう", "まにあえ", "いまかけぬけて", "ゆけ"]
CB = ["ひかりのせん", "とびこえ", "にじむねおん", "ながれ", "うさぎのはり", "おいこせ"]
CC = ["とけるまえに", "とどけて", "まぶしいほど", "ひかれ", "どあのむこう", "まつひと"]
KIMEL = ["あとすこし", "とどけいま"]
LYC = {"サビ1": CA + CB + KIMEL, "サビ2": CA + CB + CA[6:] + CC + KIMEL, "最後のサビ": CA + CB + CA[6:] + CC + KIMEL}
LYQ = [("とまれじかん", "このまま"), ("あまいしずく", "おちる"), ("のばしたてが", "とどくよ"), ("ほしのかずだけ", "ほら")]


def vo(b, line, words, t=0, k=1):
    """歌を1小節（k=2 なら2小節ぶん）置く。音の数と歌詞の拍の数をそろえる"""
    if not words: return
    ln = " ".join(tok(x, t, k) for x in line.split()); V.bar(b, ln); LY.bar(b, ln, words)


# ================= 音色（14 チャンネル）=================
WH = S.track("口笛の主題（澄んだ電子の笛の音）", "lead", patch="kfbDreamLead", volume=0.09, pan=0.0, reverb=0.2,
             fx=[LP(6200), DL(0.75, 0.12, 0.22), {"type": "plate", "mix": 0.12}])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.25})
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, **k}   # 見本の39番（diGuitar は掛けない）
GL = [S.track(f"Lギター{i + 1}弦め", "guitar", **C39(0.17, -0.55, fx=[{"type": "room", "mix": 0.1}])) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "guitar", **C39(0.16, 0.55, fx=[{"type": "delay", "beats": 0.75, "mix": 0.08, "feedback": 0.18}, {"type": "plate", "mix": 0.1}])) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 9101), G2.Strummer(GR, S, 9102)
for _st in (SL, SR): _st.gap = 0.0
LG = S.track("単音のギター（ソロ・39番）", "guitar", **C39(0.28, 0.12, reverb=0.15, fx=[{"type": "delay", "beats": 0.75, "mix": 0.14, "feedback": 0.25}, {"type": "plate", "mix": 0.12}]))
SAW = [S.track(f"キラキラの和音{i + 1}", "keys", patch="kfbSupersawSwell", volume=0.018, pan=0, reverb=0.3, fx=[LP(6500)]) for i in range(4)]
AIR = [S.track(f"うすいきらきらのパッド{i + 1}", "pad", patch="surgePadSparkly", volume=0.02, pan=0, reverb=0.5, fx=[LP(6000)]) for i in range(3)]
BEL = S.track("鈴の分散和音", "lead", patch="kfbBrightBells", volume=0.024, pan=-0.25, reverb=0.35, fx=[DL(0.75, 0.18, 0.28)])
PIA = [S.track(f"ピアノの和音{i + 1}", "piano", volume=0.06, pan=-0.05, reverb=0.35) for i in range(4)]
CYM = S.track("シンバルの効果音（逆回し）", "guitar", patch="cymbalFx", volume=0.06, pan=0, modulate=False)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.04, pan=0, reverb=0.3)
# 2026-12-04 人間「バニラなんだけど音源4種類ぐらい追加して欲しいかも。シンセ、FXで」→ シンセ2つ・FX 2つを足した
PIRO = S.track("ピロピロピーン（四角いプラック）", "lead", patch="kfbSquarePluck", volume=0.028, pan=0.3, reverb=0.2, fx=[LP(5800), DL(0.75, 0.24, 0.32)])
STAB = [S.track(f"のこぎりの一打{i + 1}", "keys", patch="kfbSawStab", volume=0.024, pan=0, reverb=0.18, fx=[LP(6000)]) for i in range(3)]
DIVE = S.track("効果音（下へもぐるフィルター）", "pad", patch="kfbFilterDive", volume=0.035, pan=0, reverb=0.3)
SWP = S.track("効果音（場面の変わり目のシュッ）", "guitar", patch="kfbTransitionFx2", volume=0.035, pan=0, reverb=0.3, modulate=False)


def pirorin(b, at=2.0, n=8):                                          # 和音の音を16分で駆け上がり、最後の音をのばす（やまびこで残る）
    v = sorted(voice(S.chords[b], 76, 4)); ts = [m for m in range(64, 92) if m % 12 in {x % 12 for x in v}][:n]
    PIRO.bar(b, f"R:{at:g} " + " ".join(f"{N(m)}:0.25" for m in ts[:-1]) + f" {N(ts[-1])}:{4 - at - 0.25 * (len(ts) - 1):g}")


V = Voice(S, vol=0.17, delay=0.18, bright=0.0, patch="kfbSineLead", low=False)       # 歌の役（歌の版では声に置きかわる）


def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")


TRI = [None]
def gtr(b, pl, pr=None, feel="down", left=True, right=True, fr=None):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5)))
    if left and pl: SL.bar(b, pl, lo, feel=feel)
    if right and (pr or pl): SR.bar(b, pr or pl, TRI[0], feel=fr or feel)


def garp(b, pat, who="R"):
    c = simple(S.chords[b]); sh = G2.open_shape(c) or G2.low_shape(c, with_third=True); (SR if who == "R" else SL).arp(b, pat, sh)


def riff(b, t=0):
    s = RIFF[S.chords[b]]; t0 = S.bar_beat(b)
    SL.line(4, t0, " ".join(tok(x, 12 + t) for x in s.split())); SL.line(1, t0, " ".join(tok(x, t) for x in s.split()))   # オクターブで弾く


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def broot(ch, lo=28):
    if "/" in ch: pc = PCX[ch.split("/")[1]]; return lo + ((pc - lo) % 12)
    return low_root(ch, lo)


def bells(b, pat="x.x.x.x.x.x.x.x.", up=True):
    v = sorted(voice(S.chords[b], 76, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); BEL.bar(b, grid(pat, lambda i: next(it)))


def swell(b, beats=2): CYM.bar(b, f"R:{4 - beats:g} C4:{beats:g}")               # 次の小節の頭に山が来る逆回しのシンバル


# ================= ベース =================
def bass(b, kind, i=0):
    ch = S.chords[b]; r = broot(ch); nx = broot(S.chords[min(b + 1, S.nb - 1)]); ap = nx - 1 if abs(nx - 1 - r) <= 7 and nx - 1 != r else nx + 1
    m3 = r + 3 if "m" in simple(ch) else r + 4
    P = {"drive": [f"{N(r)}:0.5! {N(r)}:0.5 {N(r)}:0.5 {N(r)}:0.5 {N(r)}:0.5! {N(r)}:0.5 {N(r + 12)}:0.5 {N(r + 7)}:0.5",
                   f"{N(r)}:0.5! {N(r)}:0.5 {N(r)}:0.5 {N(r + 12)}:0.5 {N(r)}:0.5! {N(r)}:0.5 {N(r + 7)}:0.5 {N(ap)}:0.5"],
         "verse": [f"{N(r)}:1.5! {N(r)}:0.5 R:0.5 {N(r + 12)}:0.5 {N(r + 7)}:1", f"{N(r)}:1! R:0.5 {N(r)}:0.5 {N(r + 10 if 'm' in simple(ch) else r + 11)}:1 {N(ap)}:1"],
         "half": [f"{N(r)}:3! {N(r + 7)}:1", f"{N(r)}:2! {N(r + 12)}:1 {N(ap)}:1"],
         "whole": [f"{N(r)}:4", f"{N(r)}:4"],
         "push": [f"{N(r)}:0.5! {N(r)}:0.5 R:0.5 {N(r)}:0.5 {N(r + 12)}:0.5! R:0.5 {N(r + 7)}:0.5 {N(ap)}:0.5",
                  f"{N(r)}:0.5! R:0.5 {N(r)}:0.5 {N(r + 7)}:0.5 {N(r + 12)}:0.5 {N(r + 10)}:0.5 {N(r + 7)}:0.5 {N(ap)}:0.5"],
         "riff": [f"{N(r)}:0.5! {N(r)}:0.5 {N(m3)}:0.5 {N(r)}:0.5 {N(r + 5)}:0.5! {N(m3)}:0.25 {N(r)}:0.25 {N(r + 7)}:1"] * 2,
         "stop": [f"{N(r)}:1! {N(r + 12)}:1 {N(r + 7)}:1 R:1"] * 2}[kind]
    BASS.bar(b, P[i % 2])


# ================= ドラム（Naked Drums。アクセント X・ふつう x・ゴースト o）=================
LIB = Library(seed=9101); TR = _rnd.Random(9101)
GR_ = {   # 2026-12-04 人間「キックのパターンがもう少し良いのないかな？バラバラすぎて聞きにくい。ドコドコもあるといいな」
    #   → キックは場面ごとに1つの型にそろえる（2小節とも同じ）。手数はスネアのゴースト・ハイハット・フィルで出す。サビの後半と最後のサビは「ドコドコ」（8分の連打）
    "two": [dict(k="X.x.....X.x.....", s="....X..o....X..o", h="X.x.x.x.X.x.x.xO"), dict(k="X.x.....X.x.....", s="....X..o.o..X.oo", h="X.x.x.xOX.x.x.x.")],
    "beat": [dict(k="X.....x.X.....x.", s="....X..o.o..X..o", h="X.x.x.x.X.x.x.xO"), dict(k="X.....x.X.....x.", s="....X..o..o.X.o.", h="X.x.X.x.X.x.X.x.")],
    "doko": [dict(k="X.x.X.x.X.x.X.x.", s="....X.......X...", h=NO, c="C...r.r.u.r.r.r."), dict(k="X.x.X.x.X.x.X.x.", s="....X..o....X..o", h=NO, c="u.r.r.r.u.r.r.r.")],
    "ride": [dict(k="X.......X.x.....", s="....X..o.o..X..o", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.......X.x.....", s="....X..o..o.X.o.", h=NO, c="u.r.r.r.u.r.r.r.")],
    "light": [dict(k="X.......X.x.....", s="....x..o.o..x..o", h="x.x.x.x.x.x.x.xO"), dict(k="X.......X.x.....", s="....x..o....x.oo", h="x.x.x.xOx.x.x.x.")],
    "half": [dict(k="X.........x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x."), dict(k="X.........x.....", s="..o.....X..o..o.", h="x.x.x.x.x.x.x.xO")],
    "floor": [dict(k="X.......X.......", s="..o.....X..o....", h=NO, t="4.4.4.4.4.4.4.4."), dict(k="X.......X.......", s="........X.o...o.", h=NO, t="4.4.4.4.4.4.3.3.")],
    "rim": [dict(k="X.......X.......", s=NO, h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.......X.......", s=NO, h=NO, c="r.r.r.r.r.r.r.r.")],
}
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "SKS1K2K4", "1S2S4KKN"]
LIN4 = ["SK1K", "1K4K", "SS4K", "K2K4", "S1S4"]


def put_lin(bar, seq):
    st = 16 - len(seq); L = {k: list(bar[k]) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": L[k][p] = "."
        if ch == "S": L["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": L["k"][p] = "x"
        elif ch == "N": L["c"][p] = "N"; L["k"][p] = "X"
        else: L["t"][p] = ch
    for k in "kshtc": bar[k] = "".join(L[k])


KIME = [dict(k="X..X..X...X.X...", s="X..X..X...X.X...", h=NO, t=NO, c="c..c..c...c.c..."),       # 全員でそろえる
        dict(k="X..X..X.X.X.X...", s="X..X..X.x.x.XXXX", h=NO, t=NO, c="c..c..c.........")]


def drum(b, kind, i, fill=None, crash_=False):
    g = GR_[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "toms": bar.update(k=bar["k"][:8] + "X.......", s=bar["s"][:8] + "........", h=bar["h"][:8] + "........", t="........1.1.3.4.", c=bar["c"][:8] + "........")
    elif fill in ("kime0", "kime1"): bar = dict(KIME[int(fill[-1])])
    elif fill == "stop": bar.update(k=bar["k"][:12] + "....", s=bar["s"][:8] + "x.xXX...", h=bar["h"][:8] + "........", t=NO, c=bar["c"][:12] + "....")   # 最後の1拍は全員止まる
    elif fill == "gmd":
        gm = LIB.gmd_fill_bar(bpm=200, energy=(0.55, 1.0))
        if gm: bar.update({k: gm[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]; bar["k"] = "X" + bar["k"][1:]
    put_bar(D, b, bar)


def fills_for(i, L, quiet=False):
    """フィル: 場面の終わり・8小節ごとは大きく、4小節ごとは2拍、2小節ごとに1拍の小さなフィル（手数を増やす）"""
    if i == L - 1: return ("toms", "gmd", "lin8")[TR.randrange(3)] if not quiet else "lin4"
    if i % 8 == 7: return ("gmd", "lin8", "toms")[TR.randrange(3)] if not quiet else "lin4"
    if i % 4 == 3 and not quiet: return ("lin8", "gmd", "lin8")[TR.randrange(3)]
    if i % 2 == 1 and not quiet: return ("lin4", None, "lin4", "lin4")[TR.randrange(4)]
    return None


# ギターの弾き方の型（feel="down": 8分を全部ダウン／16: 16分で手を振る。. は手で止める＝短く切る、x は「チャッ」）
G_DRIVE = ("D-d-d-D-d-d-D-d-", "D-d-D-d-D-d-D-d-")            # 8分のダウン（3・3・2 のアクセント）
G_STAB = ("D.....D...D.D...", "D...x...D.D.x...")              # 短く切る和音と「チャッ」
G_SYNC = ("D--U--D---D-dU--", "D---d--U--D--U-u")             # 16分で手を振るシンコペーション（feel 16）
G_RING = "D---------------"
G_KIME = ("D..U..D...D.D...", "D..U..D.D.D.D---")             # キメ（feel 16）

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "始まり":                                     # 誰もいない駅: ほどいた和音（右）と口笛。うすいパッドとピアノで空気を作る
        if i % 2 == 0: mel(WH, b, HK[i // 2])
        garp(b, ("0-1-2-3-2-1-2-3-", "0-2-1-3-2-4-3-1-")[i % 2]); chords(AIR, b, "x---------------", 64) if i % 2 == 0 else None
        chords(PIA, b, "x-------x-------" if i >= 4 else "x---------------", 60)                  # 前奏が小さすぎないよう、最初からピアノの和音
        if i >= 2: bass(b, "whole", i)
        if i == 6: RIS.bar(b, "C4:8")
        if last: swell(b, 2); D.tom(b, "R:2 C4:0.5! A3:0.5 F3:0.5! D3:0.5!"); D.set(b, "........X.X.X.X.", "........X.......", NO)
    elif n in ("走り出し", "つなぎ"):                    # 街が動き出す: オクターブのリフ → フック
        if (n == "走り出し" and i < 8) or n == "つなぎ":
            riff(b); SR.bar(b, ("D-------D.....D.", "D---D.......D...")[i % 2], G2.triad(simple(ch), None, top_lo=64, top_hi=72, groups=((2, 3, 4),)), feel="down")
            chords(STAB, b, ("x.....x.........", "x..x............")[i % 2], 62)                     # のこぎりの一打で、リフの頭を強く
            bass(b, "riff", i); drum(b, "two" if i < 4 else "doko", i, fill="kime1" if (i == 7 and n == "走り出し") else fills_for(i, 8), crash_=i % 4 == 0)
            if n == "つなぎ" and last: swell(b, 2)
            if i == 7: pirorin(b, at=2.0)
        else:
            j = i - 8
            if j % 2 == 0: mel(WH, b, HK[j // 2])
            gtr(b, G_DRIVE[i % 2], G_RING if j % 2 == 0 else "D-------D-d-D-d-")
            chords(SAW, b, "x-------x-------", 66); bells(b, up=i % 2 == 0)
            bass(b, "drive", i); drum(b, "beat", i, fill="stop" if last else fills_for(j, 8), crash_=j % 4 == 0)
    elif n in ("A1", "A2"):                              # 人ごみ: 短く切る和音と「チャッ」（A2 は 16分のシンコペーション）、左はほどいた和音
        vo(b, VMV[(i // 2) % 4][i % 2], LYA[n][i])
        if n == "A1":
            gtr(b, None, G_STAB[i % 2], left=False)
            if i >= 8: garp(b, ("0-1-2-1-3-2-1-2-", "0-2-1-2-3-1-2-1-")[i % 2], who="L")
        else:
            gtr(b, "D-------D-------" if i % 4 == 0 else None, G_SYNC[i % 2], left=i % 4 == 0, fr=16)
            bells(b, "x...x...x...x...", up=i % 2 == 0)
            if i % 4 == 3: LG.bar(b, ("R:2 E5:0.5 G5:0.5 A5:1!", "R:2 C6:0.5 B5:0.5 G#5:1!")[(i // 4) % 2])            # 口笛の句のすきまに、ひとこと
        bass(b, "verse", i)
        drum(b, "light" if n == "A1" else "ride", i, fill=fills_for(i, L), crash_=i in (0, 8))
    elif n in ("B1", "B2"):                              # 赤信号: のばして響かせる和音、フロアタムの刻み。最後の1拍は全員止まる
        vo(b, BMV[i // 2][i % 2], LYB[n][i])
        if not last: gtr(b, G_RING, "D-------D-------" if i % 2 == 0 else "D---d---D-------")
        else: gtr(b, "D-d-D-d-D-d-....", "D-d-D-d-D-d-....")
        chords(AIR, b, "x---------------", 62) if i % 2 == 0 else None
        if i >= 4: chords(SAW, b, "x-------x-------" if not last else "x-------x---....", 64)
        bass(b, "stop" if last else "half", i)
        drum(b, "floor" if i < 6 else "beat", i, fill="stop" if last else ("lin4" if i == 3 else None), crash_=i == 0)
        if last: swell(b, 1); DIVE.bar(b, "R:1 C4:3")                                                     # サビの前に、下へもぐる音
        if i == L - 2: RIS.bar(b, "C4:8")
    elif n.startswith("サビ") or n == "最後のサビ":       # 改札をすり抜けて走る: 8分のダウン。終わりの2小節は全員でキメ
        t = 1 if n == "最後のサビ" else 0; j = i % 8; kime = i >= L - 2
        if not kime: vo(b, HKV[j // 2][j % 2], LYC[n][i], t=t)
        else: vo(b, KIMEV[i - (L - 2)], LYC[n][i], t=t)                                                  # キメも歌う
        if kime: gtr(b, G_KIME[i - (L - 2)], G_KIME[i - (L - 2)], feel=16)
        elif n == "サビ2" and 8 <= i < 16: gtr(b, G_DRIVE[i % 2], G_SYNC[i % 2], fr=16)
        else: gtr(b, G_DRIVE[i % 2], G_DRIVE[(i + 1) % 2])
        chords(SAW, b, ("x-------x-------", "x-----x-----x---")[i % 2] if not kime else "x..x..x...x.x...", 66)
        if kime: chords(STAB, b, "x..x..x...x.x...", 64)                                                 # キメはのこぎりの一打もそろえる
        elif j in (3, 7) and i >= 8: pirorin(b, at=2.5, n=6)                                               # 歌の句の終わりのすきまで「ピロピロピーン」
        if i == 0: SWP.bar(b, "C4:2 R:2")
        if not kime: bells(b, "x.x.x.x.x.x.x.x." if i % 2 == 0 else "x.x.x.x.x.......", up=i % 2 == 0)
        if kime: BASS.bar(b, (f"{N(broot(ch))}:0.75! {N(broot(ch))}:0.75! {N(broot(ch))}:1! {N(broot(ch) + 12)}:0.5! {N(broot(ch))}:1!",
                              f"{N(broot(ch))}:0.75! {N(broot(ch))}:0.75! {N(broot(ch))}:0.5! {N(broot(ch))}:0.5 {N(broot(ch) + 12)}:0.5! {N(broot(ch) + 7)}:1!")[i - (L - 2)])
        else: bass(b, "drive" if i % 4 < 2 else "push", i)
        kind = "beat" if (i < 8 and n != "最後のサビ") else "doko"                                         # 後半は「ドコドコ」
        drum(b, kind, i, fill=("kime0", "kime1")[i - (L - 2)] if kime else fills_for(i, L - 2), crash_=(i % 4 == 0 and not kime))
        if i == L - 3 and n != "最後のサビ": swell(b, 2)
    elif n == "間奏":                                    # 口笛とギターのおいかけっこ（口笛2小節 → 単音のギター2小節）
        j = i % 8; rnd_ = i // 8
        if j in (0, 4): mel(WH, b, CALL[j // 4])
        if j in (2, 3, 6, 7): LG.bar(b, ANS[(j - 2 if j < 4 else j - 4) + (4 if rnd_ == 1 else 0)])
        if rnd_ == 2 and j % 2 == 0 and j not in (2, 6): mel(LG, b, HK[j // 2], t=-12)
        if rnd_ == 0: gtr(b, "D-------D.....D." if j % 2 == 0 else "D...x...D...x...", "D---------------" if j % 2 == 0 else None, right=j % 2 == 0)
        else: gtr(b, G_DRIVE[i % 2], G_SYNC[i % 2], fr=16)
        if rnd_ > 0: chords(SAW, b, "x-------x-------", 64)
        if j == 3: pirorin(b, at=2.0)
        if i == 0: SWP.bar(b, "C4:2 R:2")
        bass(b, "push" if rnd_ > 0 else "drive", i); drum(b, ("two", "beat", "doko")[rnd_], i, fill=fills_for(i, L), crash_=i % 8 == 0)
    elif n == "静けさ":                                 # ホームでひと息: ピアノとほどいた和音、口笛はフックを半分の速さで
        if i % 4 == 0: vo(b, HKV[i // 4][0], LYQ[i // 4][0], k=2); vo(b + 2, HKV[i // 4][1], LYQ[i // 4][1], k=2)     # ささやくように、半分の速さ
        chords(PIA, b, ("x-------x-------", "x---x---x-------")[i % 2], 62); chords(AIR, b, "x---------------", 64) if i % 2 == 0 else None
        garp(b, ("0-1-2-3-2-1-2-3-", "0-2-1-3-2-4-3-1-")[i % 2]); bass(b, "whole", i)          # 鳴りを切らさない（場面の中で急に小さくしない）
        if i >= 8: drum(b, "rim", i, fill="lin4" if last else None)
    elif n == "落ち":                                   # ベースが旋律を低くなぞり、口笛が答える。のばす和音で鳴りを切らさない
        if i % 4 == 0: mel(BASS, b, BM[i // 4 * 2], t=-24)
        if i % 4 == 2: mel(WH, b, BM[i // 4 * 2 + 1])
        if i % 4 >= 2: bass(b, "half", i)                                                    # 口笛が答える間も、ベースは鳴らしつづける
        gtr(b, G_RING, "D-------D-------"); chords(SAW, b, "x---------------", 60); chords(AIR, b, "x---------------", 62) if i % 2 == 0 else None
        drum(b, "half", i, fill="toms" if last else None, crash_=i == 4)
    elif n == "溜め":                                   # 電車が来る: スネアがだんだん細かく、ギターは8分で刻み始める
        gtr(b, G_RING if i < 2 else "D-d-D-d-D-d-D-d-", left=i >= 1)
        BASS.bar(b, f"{N(broot(ch))}:4" if i < 2 else " ".join(f"{N(broot(ch))}:0.5" for _ in range(8)))
        D.set(b, ("X...............", "X.......X.......", "X.x.X.x.X.x.X.x.", "XxXxXxXxXxXxXxXx")[i], ("....X.......X...", "..X...X...X...X.", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxXXXXX")[i], NO)   # キックもだんだんドコドコに
        if i == 2: RIS.bar(b, "C4:8")
        if i == 3: swell(b, 2); chords(SAW, b, "x---------------", 64); DIVE.bar(b, "C4:4")
    elif n == "終わり":                                 # ドアが閉まり、口笛だけが残る
        if i < 8:
            if i % 2 == 0 and i < 6: mel(WH, b, HK[i // 2], t=1)
            if i < 2: gtr(b, G_DRIVE[i % 2], "D---------------"); bass(b, "drive", i); drum(b, "beat", i, crash_=i == 0)
            elif i < 4: gtr(b, "D-------D-------", None, right=False); bass(b, "half", i); drum(b, "half", i)
            elif i < 6: garp(b, "0-1-2-3-2-1-2-3-"); chords(AIR, b, "x---------------", 64) if i == 4 else None
            elif i == 6: garp(b, "0-1-2-3---------")
        if i == 7: vo(b, "E5:0.5 D5:0.5 C5:1 A4:2", "ただいま", t=1)                    # 歌の最後のことば
        if i == 8: WH.bar(b, " ".join(tok(x, 1) for x in "D6:0.5 E6:0.5 E6:3".split()))
        if i == 9: SR.end(b)
SL.end(S.nb); SR.end(S.nb)

S.fade_out = 0
S.desc = ("仮: インスト。アニメ調のキュートコアロック・200・イ短調（最後のサビは半音上）。人間の録音（口笛・1分26秒）の旋律の形を元に、聞きやすく作り直した旋律が主題。"
          "ギターは見本の39番で、オクターブのリフ・8分のダウン・短く切る和音・16分のシンコペーション・ほどいた和音・単音のソロ。"
          "サビの終わりは全員のキメ、Bメロの最後は1拍止まる。ドラムは Naked Drums、空間はディレイ・プレート・逆回しのシンバル・ホール。自作")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import load, save, backing, remark, std_mark, vocal_polish, voice_by_scene, sing_ends
path = sys.argv[1]
js = load(path); print("  ギターの強さ:", SL.velocity(js) + SR.velocity(js)); save(path, js)
if VOCAL:
    backing(path, 0.9)                                                    # 伴奏は 0.9 倍（人間 2026-11-13）
    remark(path, S, std_mark(("chorus",)))
    # 調声（2026-12-04 人間「歌の調声して欲しいかも」）: 場面ごとに、強く・弱く・しゃくり・ビブラート・フォールを1音ずつ決める
    def idx_in(x): return x["bar"] - S.sc(x["scene"])[0] if x["scene"] else 0
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("\\", ""); k = x["kind"]; i_ = idx_in(x); L_ = x["len"]
        if k == "verse":                                  # A: 走って息がはずむ。句の頭を強く、裏の8分は軽く。のばす句の終わりだけ揺らす
            if x["head"]: mk += "!"
            elif L_ <= 0.5 and (x["pos"] % 1) >= 0.5: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "pre":                                  # B: 前半はこらえて弱く、後半はだんだん強く。上へのばす音は下からすくう
            if i_ < 4: mk += "" if x["head"] else "?"
            else: mk += "!" if (x["head"] or L_ >= 1) else ""
            if L_ >= 1.5: mk += "~" + ("/" if "/" not in mk and x["prev"] is not None and x["midi"] > x["prev"] else "")
        elif k == "chorus":                               # サビ: のばす高い音を強く（しゃくって当てる）、句の終わりをビブラートで、キメは全部強く
            if i_ >= S.sc(x["scene"])[-1] - S.sc(x["scene"])[0] - 1: mk += "!"
            elif L_ >= 1 and x["pos"] < 2: mk += "!" + ("/" if "/" not in mk else "")
            elif L_ <= 0.5 and not x["head"]: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
            if x["scene"] == "最後のサビ" and x["tail"] and L_ >= 1.5 and i_ in (6, 7, 14, 15): mk = mk.replace("~", "") + "\\"   # 最後のサビの句の終わりは、ふっと落とす
        elif k == "bridge":                               # 静けさ: ささやくように全部弱く、しゃくらない。のばす音だけ細く揺らす
            mk = mk.replace("/", "") + "?" + ("~" if L_ >= 2 else "")
        elif k == "outro":                                # 「ただいま」: やさしく入って、最後の「ま」をのばして揺らす
            mk += "?" if not x["tail"] else "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "bridge": 10, "pre": 12, "chorus": 18, "outro": 12, "break": 6, "drop": 8, "solo": 8, "intro": 8},
                 scoop=0.14, slash=0.5, vib_min_beats=1.5, vib_start=0.4, auto=0.55, breaths=0.0)
    voice_by_scene(path, S, {}, default="cute")                           # 1曲通してキュートの声
    sing_ends(path, S, human=0.55)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path); drum_center(js); js["human"] = 0.38; js["guitarWobble"] = False; js["swing16"] = 0.0; js["grooveFeel"] = "tight"
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.9
js["drumMix"].setdefault("hat", {})["level"] = 0.8; js["drumMix"].setdefault("crash", {})["level"] = 0.8   # 手数を増やした分、高い音が出すぎないように
js["drumMix"].setdefault("snare", {})["reverb"] = 0.22                    # スネアにだけ響きを足して、空間の奥行き
js["drumMix"].setdefault("tom", {})["spread"] = 0.7
js["rit"] = {"bar": S.nb - 3, "bars": 3, "to": 0.7}
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))   # 丸めで長さ0になった休み
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
