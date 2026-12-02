# CC 12「おやすみの手前」（仮）Just Before Sleep — インスト。キュートコア × シューゲイズ。4分の4・150（半分の速さに聞こえる）・嬰ヘ長調。約4分26秒。
# 2026-12-02 人間「コアキュートで10曲作って」の10曲め（最後）。
# 混ぜるもの: シューゲイズ（残響の深いギターをかき鳴らした「音の壁」、ぼやけたパッド、旋律が音の中に半分しずむ）。
#   キュートコアの部分は、遠くでかすかに鳴る細かいブレイクと、ベルのかわいい旋律だけ。ドラムは前に出さない。
#   ギターは歪ませず、39 crystal（コーラスなし）を深い残響で鳴らす（人間「歪みが強いと…」「きゅいんきゅいんは嫌い」）。
# 形: くじ（form_dice.py --skeleton 5312 265 150 --min-chorus 2）。始まりと終わりは見せた表のとおり:
#   始まり＝静かな1音（ベルが1つ）／終わり＝新しい旋律を1回だけ鳴らして終わる（くじの「フックをくり返して消える」は、最後の場面の中で使う）。
# 物語: 眠る直前の、ふわふわした数分。今日のことが少しずつぼやけて、夢の入り口が見えてくる。
# この曲だけのもの: 「まばたき」＝ ベルの旋律が、2回に1回だけ句の途中で消える（目を閉じて、また開ける）。
#   後半になるほどブレイクが弱く遠くなり（スネアがゴーストだけになる）、最後はベルとパッドだけが残る。
from kp10_lib import *
from vp25_lib import midi
from vocalo_lib import gtr_strum
import random as _r
VOCAL = False

S = Song("99", "oyasumi", "おやすみの手前（仮）", "Just Before Sleep", 150, 4, "F#", "major", "キュートコア × シューゲイズ（インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space hall --space-wet 0.18"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
A = ["F#add9", "F#add9", "Badd9", "Badd9"]; B = ["D#madd9", "C#sus2", "Badd9", "F#add9", "G#m7", "C#sus4"]
SABI = ["Badd9", "F#add9", "C#sus2", "D#madd9", "Badd9", "F#add9", "Gmaj7", "C#sus4"]; HALF = ["Badd9", "Badd9", "F#add9", "F#add9"]
QUIET = ["Badd9", "F#add9", "Badd9", "C#sus2"]; NEW = ["D#madd9", "Badd9", "F#add9", "C#sus2", "Emaj7", "C#sus4"]; HOOK = ["F#add9", "Emaj7", "Badd9", "C#sus4"]
scene("でんきを消す", 8, "chorus", SABI)          # 1 サビ たたみかけ（はじめはベルの1音だけ）
scene("止まる", 1, "break", ["C#sus4"])          # 2
scene("天井", 12, "bridge", B + B + ["Badd9", "C#sus4"])  # 3 B 連打→跳ぶ
scene("にせの立ち上げ", 8, "pre", ["D#madd9", "C#sus2", "Badd9", "Badd9", "Emaj7", "Emaj7", "C#sus4", "C#sus4"])  # 4
scene("ゆっくり", 12, "chorus", HALF)             # 5 サビ（半分）連打→跳ぶ
scene("立ち上げ1", 8, "pre", ["D#madd9", "C#sus2", "Badd9", "F#add9", "Emaj7", "Gmaj7", "Emaj7", "C#sus4"])  # 6
scene("ひつじ", 8, "verse", NEW)                  # 7 新しい歌 連打→跳ぶ
scene("毛布", 8, "chorus", SABI)                  # 8 サビ まん中から
scene("ドロップ1", 8, "drop", HOOK)               # 9
scene("今日のこと", 8, "bridge", B)               # 10 B 休みからのばす
scene("立ち上げ2", 8, "pre", ["D#madd9", "C#sus2", "Badd9", "F#add9", "Emaj7", "Gmaj7", "Emaj7", "C#sus4"])  # 11
scene("まくら", 8, "chorus", SABI)                # 12 サビ たたみかけ
scene("フック", 10, "interlude", HOOK + HOOK + ["Badd9", "C#sus4"])   # 13
scene("ふとん", 8, "chorus", SABI)                # 14 サビ 4小節のばす
scene("夢の入り口のソロ", 12, "solo", HOOK)        # 15 ソロ
scene("あくび", 8, "verse", A)                    # 16 A 休みからのばす
scene("まぶた", 8, "bridge", B)                   # 17 B 4小節のばす
scene("うとうと", 8, "verse", A)                  # 18 A 下りてくる
scene("しずか", 8, "break", QUIET)                # 19 静か 食って入る
scene("夢", 7, "outro", HOOK[:4] + ["Badd9", "C#sus4", "F#add9"])   # 20 ドロップ → 新しい旋律1回で終わる（フックをくり返しながら消える）
SCL = {6, 8, 10, 11, 1, 3, 5}
D = S.drumkit(); LY = Lyrics(S); RNG = _r.Random(1212)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
BELL = S.track("ベル（旋律）", "lead", patch="popBell", volume=0.056, mono=True, pan=0.06, reverb=0.4, fx=[LP(6800), DL(0.75, 0.2, 0.32)])
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, "reverb": 0.62, **k}
GL = [S.track(f"Lギター（音の壁）{i + 1}弦め", "guitar", **C39(0.1, -0.6)) for i in range(6)]
GR = [S.track(f"Rギター（音の壁）{i + 1}弦め", "guitar", **C39(0.1, 0.6)) for i in range(6)]
VP = [S.track(f"響きの多いパッド{i + 1}", "pad", patch="surgePadVerbPad", volume=0.024, pan=(-0.4, 0.4)[i], reverb=0.5, duck=0.15, fx=[LP(5600)]) for i in range(2)]
GLS = S.track("ガラスの粒（もう1つの旋律）", "keys", patch="surgeKeysAliasGlassPiano2", volume=0.036, mono=True, pan=-0.3, reverb=0.48, fx=[LP(6400), DL(1.5, 0.24, 0.34)])
BAS = S.track("ベース（やわらかい）", "bass", patch="surgeBassWarmSquare", volume=0.06, pan=0, duck=0.2, fx=[LP(1800)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・下がる）", 0.032, 0.1, 0.5), FXT("効果音2（きらめき）", 0.028, -0.1, 0.5)])

def lr(b, lo=30): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def wall(b, pat="x-------x-------", both=True):
    gtr_strum(GL, S, b, pat, S.chords[b], RNG, drive=False, lag_ms=14)
    if both: gtr_strum(GR, S, b, pat.replace("x-------", "..x-----", 1) if pat.startswith("x-------") else pat, S.chords[b], RNG, drive=False, lag_ms=16)
def vpad(b, c=64): chord_tracks(S, VP, b, "x---------------", c)
BSH = [("x-----x---x-----", [0, 7, 12]), ("x---------x-x---", [0, 12, 10]), ("x-------x-----x-", [0, 7, 5]), ("x-----------x---", [0, 4])]
def bass(b, pat=None):                                     # やわらかく、小節ごとに形を変えて歩く（のばすだけにしない）
    if pat == "x---------------": BAS.bar(b, grid(pat, lambda i: lr(b))); return
    p_, iv = BSH[(b + b // 4) % 4]; k = [0]
    def f(i): v = lr(b) + iv[k[0] % len(iv)]; k[0] += 1; return v
    BAS.bar(b, grid(p_, f))
def grains(b, k=0):
    ts = tones(b, 74, 94); GLS.bar(b, " ".join(f"{N(ts[(q * 2 + k) % len(ts)])}:0.5" if q % 2 == 0 else "R:0.5" for q in range(8)))

THEME = ["R:0.5 A#5:0.5 C#6:0.5 F#6:1 F6:0.5 C#6:1", "D#6:2.5 C#6:0.5 A#5:1", "R:0.5 G#5:0.5 B5:0.5 D#6:1 C#6:0.5 A#5:1", "G#5:3 R:1",
         "R:0.5 F#5:0.5 A#5:0.5 D#6:1 C#6:0.5 A#5:1", "B5:2.5 A#5:0.5 G#5:1", "R:0.5 A5:0.5 D6:0.5 F#6:1 E6:0.5 D6:1", "C#6:3 R:1"]
def blink(s, on):                                         # まばたき: 句の後ろ半分を消す
    if on: return s
    out, t = [], 0.0
    for tok in s.split():
        a, c = tok.split(":"); c = float(c)
        out.append(tok if t < 2 - 1e-6 else f"R:{c:g}"); t += c
    return " ".join(out)
def ph(b, pat, steps, lo=68, off=0, tr=None, k=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or BELL).bar(b, blink(grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 88)), k % 2 == 0 or tr is not None))
ST = {
 "たたみ": [("x.x.x---........", "0 1 2"), ("x.x.x---x.x.x---", "2 1 0 1 2 3"), ("x.x.x---........", "1 2 4"), ("x---------------", "3")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x-x-x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x---x---", "3 2 1")],
 "まん中": [("........x-x-x---", "0 1 2"), ("x-------x-x-x---", "3 2 1 2"), ("........x-x-x---", "1 2 4"), ("x---------------", "3")],
 "休み": [("....x-x-x-------", "0 1 2"), ("....x-x-x-x-----", "3 2 1 2"), ("....x-x-x-------", "1 2 4"), ("....x-----x-----", "3 2")],
 "長い": [("x---------------", "3"), ("x-----------x---", "2 1"), ("x---------------", "0"), ("x---x---x-----..", "1 2 4")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x---x-x-x-------", "4 3 2 1"), ("x.x.x.x.x---x---", "5 4 3 2 1 0"), ("x-------x-------", "1 0")],
 "食う": [("x---x-x-x---..x-", "2 1 0 1 2"), ("--..x-x-x-------", "2 1 0"), ("x---x-x-x---..x-", "3 2 1 2 3"), ("--..x-----------", "4")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 68, off, tr, i)
def theme(b, k, up=0, blink_on=True):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    BELL.bar(b, blink(s, (k % 2 == 0) or not blink_on))

NO = "." * 16
FAR = [dict(k="x.........x.....", s="....o.......X..o", h="x.x.x.x.x.x.x.x."), dict(k="x.......x.x.....", s="....o..o....X...", h="x...x.x.x...x.x.")]   # 遠くの細かいブレイク（2ステップ）
def far(b, k, cr=False, soft=False):
    G_ = FAR[k % 2]; put_bar(D, b, {"k": G_["k"], "s": G_["s"] if not soft else G_["s"].replace("X", "o"), "h": G_["h"] if not soft else "x...x...x...x...", "t": NO, "c": ("c" if cr else ".") + "." * 15})
def half(b, cr=False): put_bar(D, b, {"k": "x.......x.......", "s": "........o.......", "h": "x...x...x...x...", "t": NO, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "でんきを消す":                                # 始まり: ベルの1音 → 音の壁がゆっくり立ち上がる
        if i == 0: BELL.bar(b, "C#6:4")
        elif i == 1: vpad(b, 63); BELL.bar(b, "R:4")
        else: vpad(b); wall(b, "x---------------"); bass(b, "x---------------"); line(b, "たたみ", i, off=1)
        if i >= 4: half(b, cr=i == 4)
    elif n == "止まる": BELL.bar(b, "A#5:0.5 R:3.5"); FXB.add(b, 0, "down", 4)
    elif n in ("天井", "今日のこと", "まぶた"):
        far(b, i, cr=i == 0, soft=True); bass(b); vpad(b, 64); wall(b, "x-----------x---", both=i % 2 == 0)
        line(b, {"天井": "連打", "今日のこと": "休み", "まぶた": "長い"}[n], i, off=1)
        if i % 4 == 3: grains(b, i)
    elif n in ("にせの立ち上げ", "立ち上げ1", "立ち上げ2"):
        vpad(b, 66); bass(b); wall(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-")[min(2, i // 3)])
        if n == "にせの立ち上げ" and i >= 6: [t.bar(b, "R:4") for t in GL + GR]
        else: D.set(b, "x.......x.......", ("........x.......", "....x.......x...", "..x...x...x...x.")[min(2, i // 3)], "." * 16)
        if i == L - 4: FXB.add(b, 0, "riser", 4)
        if n == "にせの立ち上げ" and i == 6: FXB.add(b, 0, "down", 4)
    elif n in ("ゆっくり",):
        half(b, cr=i % 8 == 0); bass(b, "x---------------"); vpad(b, 65); wall(b, "x---------------"); line(b, "連打", i, off=1)
    elif n in ("毛布", "まくら", "ふとん"):                # サビ: 音の壁が厚く、ベルが上で（まばたきしながら）歌う
        far(b, i, cr=i % 4 == 0); bass(b); vpad(b, 66); wall(b, "x-----x---x-----")
        if i < 4: theme(b, i)
        else: line(b, {"毛布": "まん中", "まくら": "たたみ", "ふとん": "長い"}[n], i, off=2)
        if i % 2 == 1: grains(b, i)
    elif n in ("ひつじ", "あくび", "うとうと"):
        far(b, i, cr=i == 0, soft=n != "ひつじ"); bass(b); wall(b, "x-------........", both=False); line(b, {"ひつじ": "連打", "あくび": "休み", "うとうと": "下りる"}[n], i)
        if i % 2 == 0: grains(b, i)
    elif n == "ドロップ1":                                  # ドロップ: 音の壁がいちばん厚い（ブレイクはここだけ少し前へ）
        far(b, i, cr=i % 4 == 0); bass(b); vpad(b, 68); wall(b, "x-x-x-x-x-x-x-x-"); theme(b, i, 12, blink_on=False); grains(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "フック":
        far(b, i, cr=i % 4 == 0); bass(b); wall(b, "x-------x-------"); grains(b, i); theme(b, i * 2, 0, blink_on=False) if i % 2 == 0 else None
    elif n == "夢の入り口のソロ":                          # ソロ: ガラスの粒が、ゆっくり上がって下りる（ベルは休み）
        far(b, i, cr=i % 4 == 0, soft=True); bass(b); vpad(b, 65); wall(b, "x---------------")
        ts = tones(b, 70, 94); j = i % max(1, len(ts) - 5); GLS.bar(b, " ".join(f"{N(ts[j + (0, 1, 2, 3, 4, 3, 2, 1)[q]])}:0.5" for q in range(8)))
    elif n == "しずか":                                    # 静か: ドラムなし。パッドだけ
        vpad(b, 63); bass(b, "x---------------"); line(b, "食う", i, off=-1); wall(b, "x---------------", both=False); far(b, i, soft=True)
    elif n == "夢":                                        # 終わり: フックをくり返しながら消える → 新しい旋律を1回だけ（ベル）
        if i < 4: far(b, i, soft=True); vpad(b, 64); wall(b, "x---------------", both=i < 2); grains(b, i); bass(b, "x---------------") if i < 2 else None
        else: BELL.bar(b, ("F#6:1.5 F6:0.5 C#6:2", "D#6:1 C#6:1 A#5:2", "F#5:4")[i - 4]); vpad(b, 62) if i == 4 else None
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。キュートコア × シューゲイズ（150・嬰ヘ長調・約4分26秒）。眠る直前の、ふわふわした数分の物語。"
          "深い残響のクリーンギター（39 crystal）の音の壁、響きの多いパッド、ベル。遠くでかすかに鳴る細かいブレイク。ベルの旋律が2回に1回途中で消える「まばたき」がこの曲だけの形。形はくじ（種 5312）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"でんきを消す": 3.5, "止まる": 2.5, "天井": 2.0, "にせの立ち上げ": 2.0, "ゆっくり": 2.0, "立ち上げ1": 2.0, "ひつじ": 2.0, "毛布": 2.5, "ドロップ1": 3.0,
                                         "今日のこと": 2.0, "立ち上げ2": 2.0, "まくら": 2.5, "フック": 2.5, "ふとん": 2.5, "夢の入り口のソロ": 2.5, "あくび": 2.0, "まぶた": 2.0,
                                         "うとうと": 2.0, "しずか": 3.5, "夢": 2.5}, swing=0.12, feel="laid", human=0.38)
import json as _j
from vocalo_lib import gtr_velocity
js = _j.load(open(sys.argv[1])); gtr_velocity(js, "音の壁", strong=(70, 82), mid=(58, 68), weak=(44, 54)); _j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)
