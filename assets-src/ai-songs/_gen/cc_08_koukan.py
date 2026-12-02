# CC 08「ひみつの交換日記」（仮）Secret Exchange Diary — インスト。キュートコア × ミッドウェスト・エモ（きらきらのクリーンギター）。4分の4・176・イ長調。約4分20秒。
# 2026-12-02 人間「コアキュートで10曲作って」の6曲め。
# 混ぜるもの: ミッドウェスト・エモ（クリーンギターの「きらきら」した分散和音・高い所のタッピング風の旋律・開いた響きの和音）。
#   ギターは人間が決めた3種（Lギター・Rギター・リードギター）。音は「ギターの音 40種類」の 39 crystal（コーラスなし）。
#   L＝かき鳴らし（見本1つめの 8分のかき鳴らしを土台に、場面で間をあける）／R＝指でつまびく分散和音／リード＝高い所の旋律。
#   キュートコアの部分は、生ドラムの細かいブレイクと、やさしいプラック（フレンドリー）。
# 形: くじ（form_dice.py --skeleton 5308 262 176 --min-chorus 2）。始まりと終わりは見せた表のとおり:
#   始まり＝ギターのソロ（リードギターだけで4小節。前に足した）／終わり＝始まりと同じ旋律にもどって終わる（くじの「テンポを落とす」は CC02 と重なるのでやめた）。
# 物語: 友だちと1冊のノートを回し書きする。書く番が来るたびに、相手の字と自分の字が交互にページを埋めていく。
# この曲だけのもの: 「交互の字」＝ 旋律を、リードギターとプラックが 1小節ずつ交代で書きつぐ（同じ句の前半と後半を、ちがう人が書く）。
#   最後の場面だけ、2人が同じ旋律を同時に書く（1オクターブちがいで重なる）。
from kp10_lib import *
from vp25_lib import midi
from vocalo_lib import gtr_strum, gtr_shape, gtr_velocity
import random as _r
VOCAL = False

S = Song("99", "koukan", "ひみつの交換日記（仮）", "Secret Exchange Diary", 176, 4, "A", "major", "キュートコア × ミッドウェスト・エモ（インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
A = ["Dmaj9", "Amaj7", "F#m11", "E6"]; A2 = ["Bm11", "Dmaj9", "Amaj7", "E7sus4"]
B = ["F#m11", "E6", "Dmaj7#11", "C#m7", "Bm11", "E7sus4"]; HALF = ["F#m11", "Dmaj9", "Amaj7", "E6", "Bm11", "Dmaj7#11", "Fmaj7", "E7sus4"]
OTHER = ["Dmaj9", "E6", "F#m11", "C#m7", "Dmaj7#11", "Fmaj7", "G6", "E7sus4"]; QUIET = ["Bm11", "Amaj7", "Dmaj7#11", "Dmaj7#11"]
NEW = ["C#m7", "F#m11", "Dmaj9", "E6", "Fmaj7", "G6", "Amaj7", "E7sus4"]; HOOK = ["Amaj7", "E6", "F#m11", "Dmaj7#11"]
scene("最初のページ", 4, "intro", ["Amaj7", "F#m11", "Dmaj9", "E7sus4"])   # 0 ギターのソロ（リードだけ）
scene("机の中", 10, "break", QUIET)            # 1 静か 5小節の句
scene("きのうの話", 16, "verse", A)            # 2 A 下りてくる
scene("ゆっくり読む", 16, "chorus", HALF)       # 3 サビ（半分）食って入る
scene("返事を書く", 16, "bridge", B)           # 4 B 低い→跳ぶ
scene("立ち上げ", 8, "pre", ["Bm9", "C#m7", "Dmaj9", "E6", "Fmaj7", "G6", "Fmaj7", "E7sus4"])  # 5
scene("ないしょ", 8, "chorus", OTHER)          # 6 サビ（別の和音）たたみかけ
scene("早口のページ", 10, "verse", A2)          # 7 早口 まん中から
scene("消しゴム", 12, "break", QUIET)           # 8 静か 食って入る
scene("止まる", 2, "break", ["E7sus4", "E7sus4"])  # 9
scene("シール", 12, "verse", NEW)               # 10 新しい歌 食って入る
scene("放課後", 6, "break", QUIET)              # 11 静か たたみかけ
scene("ふたりの字", 16, "verse", NEW)           # 12 新しい歌 連打→跳ぶ
scene("けんか", 8, "bridge", B)                 # 13 B たたみかけ
scene("仲なおり", 16, "verse", NEW)             # 14 新しい歌 2小節の句
scene("フック", 4, "interlude", HOOK)           # 15 フック
scene("夕方の窓", 6, "break", QUIET)            # 16 静か 2小節の句
scene("ギターのソロ", 8, "solo", HOOK * 2)       # 17 ソロ
scene("さいごのページ", 8, "chorus", OTHER)     # 18 サビ（別の和音）2小節の句
scene("ドロップ", 4, "drop", HOOK)              # 19 ドロップ
scene("表紙", 4, "outro", ["Amaj9", "C#m7", "Dmaj9", "Amaj9"])   # 20 始まりと同じ旋律にもどって終わる
SCL = {9, 11, 1, 2, 4, 6, 8}
D = S.drumkit(); LY = Lyrics(S); RNG = _r.Random(808)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, **k}
GL = [S.track(f"Lギター（かき鳴らし）{i + 1}弦め", "guitar", **C39(0.13, -0.55)) for i in range(6)]
GR = [S.track(f"Rギター（つまびく分散和音）{i + 1}弦め", "guitar", **C39(0.12, 0.55)) for i in range(6)]
LG = S.track("リードギター（高い所の旋律）", "leadGuitar", patch="cleanGuitar", amp="crystal", chorus=0, volume=0.17, mono=True, pan=0.06, reverb=0.24, noScoop=True, humanPitch=0)
PLK = S.track("やさしいプラック（交代で書く旋律）", "lead", patch="surgeFriendly", volume=0.052, mono=True, pan=-0.12, reverb=0.26, fx=[LP(6800), DL(0.75, 0.14, 0.22)])
PAD = [S.track(f"やわらかいパッド{i + 1}", "pad", patch="surgePadPad2Mw", volume=0.018, pan=(-0.3, 0.3)[i], reverb=0.36, duck=0.25, fx=[LP(6000)]) for i in range(2)]
BAS = S.track("ベース（指弾き）", "bass", volume=0.2, pan=0, duck=0.25)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.036, 0.1, 0.34), FXT("効果音2（ページをめくる・きらめき）", 0.032, -0.1, 0.3)])

def lr(b, lo=33): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def pad(b, c=64): chord_tracks(S, PAD, b, "x---------------", c)
STR = ["x-x-x-x-x-x-x-x-", "x---x-x-..x-x-x-", "x-x-..x-x-x-..x-", "x---..x---x-x---"]
def strum(b, k=0, pat=None): gtr_strum(GL, S, b, pat or STR[k % 4], S.chords[b], RNG, drive=False, lag_ms=9)
PICK = ["0 2 4 3 5 4 3 2", "0 3 2 4 3 5 4 2", "0 2 3 5 4 3 2 1", "0 4 2 5 3 4 2 3"]
def pick(b, k=0, step=0.5):                                 # 指でつまびく: ギターの押さえ方の弦を、8分（または16分）で上下に
    v = gtr_shape(S.chords[b]); idx = [int(x) for x in PICK[k % 4].split()]; n = int(4 / step); t0 = S.bar_beat(b)
    for q in range(n):
        j = min(len(v) - 1, idx[q % len(idx)]); GR[j].at(t0 + q * step, f"{N(v[j] + (12 if j >= 4 and q % 4 == 3 else 0))}:{step * 2:g}")
BW = [("x-----x-..x-----", "0 4 2"), ("x---x-----x-x---", "0 2 4 5"), ("x-------x-..x---", "0 4 a"), ("x-----x---x---x-", "0 2 4 2")]
def bass(b, k=None, long=False):
    if long: BAS.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, st = BW[(k if k is not None else b) % 4]; walk(S, BAS, b, p_, st, 33, SCL)

# ---- 旋律（交互の字: リードギターとプラックが 1小節ずつ交代）----
INTRO = ["C#6:0.5 E6:0.5 A6:1 G#6:0.5 E6:0.5 C#6:1", "B5:0.5 C#6:0.5 E6:1.5 R:1.5", "A5:0.5 B5:0.5 C#6:0.5 F#6:1 E6:0.5 D6:1", "E6:3 R:1"]
THEME = ["R:0.5 E6:0.5 C#6:0.5 A5:0.5 E6:1 D6:1", "C#6:1.5 B5:0.5 A5:2", "R:0.5 D6:0.5 B5:0.5 G#5:0.5 D6:1 C#6:1", "B5:1.5 A5:0.5 G#5:2",
         "R:0.5 F6:0.5 C6:0.5 A5:0.5 E6:1 D6:1", "D6:1.5 C#6:0.5 B5:2", "R:0.5 F6:0.5 E6:0.5 C6:0.5 G6:1 F6:1", "E6:3 R:1"]
def ph(b, pat, steps, lo=69, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or LG).bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 90)))
ST = {
 "5小節": [("x-x-x---x-------", "0 1 2 4"), ("..x-x-x-x-------", "3 2 1 0"), ("x-------x-------", "1 0"), ("..x-x-x-x---x---", "2 3 4 5 4"), ("x---------------", "3")],
 "下りる": [("x-x-x-x-x---x---", "6 5 4 3 2 1"), ("x---x-x-x-------", "4 3 2 1"), ("x-x-x-x-x---x---", "5 4 3 2 1 0"), ("x-------x-------", "1 0")],
 "食う": [("x---x-x-x---..x-", "2 1 0 1 2"), ("--..x-x-x-------", "2 1 0"), ("x---x-x-x---..x-", "3 2 1 2 3"), ("--..x-----------", "4")],
 "跳ぶ": [("x-.x----x-x-x---", "-3 -2 3 2 1"), ("..x-x-x-x-------", "0 1 2 4"), ("x-.x----x-x-x---", "-2 -1 4 3 2"), ("x---------------", "2")],
 "たたみ": [("x.x.x---........", "0 1 2"), ("x.x.x---x.x.x---", "2 1 0 1 2 3"), ("x.x.x---........", "1 2 4"), ("x---------------", "3")],
 "まん中": [("........x-x-x---", "0 1 2"), ("x-------x-x-x---", "3 2 1 2"), ("........x-x-x---", "1 2 4"), ("x---------------", "3")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x-x-x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x---x---", "3 2 1")],
 "2小節": [("x-x-x-x-x---x---", "0 1 2 3 2"), ("x-------x-------", "1 0"), ("x-x-x-x-x---x---", "2 3 4 5 4"), ("x---------------", "3")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 69, off, LG if i % 2 == 0 else PLK)           # 交互の字（1小節ずつ交代）
def theme(b, k, both=False, up=0):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    (LG if k % 2 == 0 else PLK).bar(b, s)
    if both: (PLK if k % 2 == 0 else LG).bar(b, " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) - 12)}:{t.split(':')[1]}" for t in s.split()))

NO = "." * 16
DR = [dict(k="x.....x...x.....", s="....X.......X..o", h="x.x.x.x.x.x.x.x."), dict(k="x.........x.x...", s="....X..o....X...", h="x.x.xxx.x.x.x.x."),
      dict(k="x.x.......x.....", s="....X.o...o.X.oo", h="x.xxx.x.x.xxx.x."), dict(k="x.....x.x.......", s="....X..oX..o..X.", h="x.x.x.x.xxx.x.x.")]
POGO = dict(k="x...x...x...x...", s="....X.......X...", h="..O...O...O...O.")
def dr(b, k, cr=False, fill=None, ride=False):
    G_ = DR[k % 4]; h = G_["h"]
    if ride: h = "." * 16; D.R.bar(b, "D2:0.5 D2:0.5 F2:0.5 D2:0.5 D2:0.5 D2:0.5 F2:0.5 D2:0.5")
    put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": h, "t": NO, "c": ("c" if cr else ".") + "." * 15})
    if fill == "roll": D.S[b] = D.S[b][:12] + "oXoX"; D.H[b] = D.H[b][:12] + "...."
    elif fill == "toms": D.S[b] = D.S[b][:8] + "........"; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:2 C4:0.25 C4:0.25 A3:0.5 F3:0.5 D3:0.5")
def pogo(b, cr=False): put_bar(D, b, {**POGO, "t": NO, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "最初のページ":                                # 始まり: リードギターだけのソロ（この旋律に最後にもどる）
        LG.bar(b, INTRO[i])
        if i == 3: FXB.add(b, 2, "rev", 2)
    elif n in ("机の中", "消しゴム", "放課後", "夕方の窓"):    # 静か: Rギターのつまびきとパッドだけ
        pick(b, i); pad(b, 63); bass(b, long=True)
        if i >= 2 and n != "消しゴム": put_bar(D, b, {"k": "x.......x.......", "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})   # うすい半分の速さのドラム（ドラムなしだと小さすぎる）
        line(b, {"机の中": "5小節", "消しゴム": "食う", "放課後": "たたみ", "夕方の窓": "2小節"}[n], i, off=-1)
        if n == "消しゴム" and i >= 6: pogo(b, cr=i == 6)
    elif n in ("きのうの話", "シール", "ふたりの字", "仲なおり"):
        (pogo(b, cr=i == 0) if n in ("きのうの話",) and i < 8 else dr(b, i % 4, cr=i % 8 == 0, fill="roll" if last else None))
        bass(b, i); pick(b, i, 0.5); strum(b, i) if i % 2 == 0 or n == "ふたりの字" else None
        line(b, {"きのうの話": "下りる", "シール": "食う", "ふたりの字": "連打", "仲なおり": "2小節"}[n], i)
        if i % 4 == 3: FXB.add(b, 3, "kira", 1)
    elif n == "ゆっくり読む":                               # サビ（半分の速さ）: かき鳴らしは全音符、ドラムは半分
        put_bar(D, b, {"k": "x.......x.......", "s": "........X.......", "h": "x...x...x...x...", "t": NO, "c": ("c" if i % 8 == 0 else ".") + "." * 15})
        strum(b, pat="x---------------"); pick(b, i, 0.5); bass(b, long=True); pad(b, 65)
        theme(b, i) if i < 4 else line(b, "食う", i, off=2)
    elif n in ("返事を書く", "けんか"):
        dr(b, (i + 1) % 4, cr=i % 8 == 0, ride=n == "けんか"); bass(b, i); strum(b, i + 1); line(b, "跳ぶ" if n == "返事を書く" else "たたみ", i, off=1)
    elif n == "立ち上げ":
        strum(b, pat="x-x-x-x-x-x-x-x-" if i < 4 else "xxxxxxxxxxxxxxxx"); bass(b, i); pad(b, 66)
        D.set(b, "x...x...x...x...", ("x.......x.......", "x...x...x...x...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx")[i // 2], "." * 16)
        if i == 4: FXB.add(b, 0, "riser", 4)
    elif n in ("ないしょ", "さいごのページ"):               # サビ（別の和音）: いちばん明るい。ライド、かき鳴らし、つまびき全部
        dr(b, i % 4, cr=i % 4 == 0, fill="toms" if last else None, ride=i >= 4); bass(b, i); strum(b, 0); pick(b, i, 0.25 if i % 2 else 0.5); pad(b, 66)
        theme(b, i, both=n == "さいごのページ") if i < 4 or n == "さいごのページ" else line(b, "たたみ", i, off=2)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "早口のページ":
        dr(b, i % 4, cr=i == 0); bass(b, i); pick(b, i, 0.25); line(b, "まん中", i)
    elif n == "止まる":
        (LG.bar(b, "E6:0.25 R:3.75"), FXB.add(b, 0, "down", 4)) if i == 0 else PLK.bar(b, "R:3 A5:0.25 B5:0.25 C#6:0.25 E6:0.25")
    elif n == "フック":
        dr(b, 2 + i % 2, cr=i == 0); bass(b, i); strum(b, 2); theme(b, i * 2, up=12)
    elif n == "ギターのソロ":                              # ソロ: リードギターが細かくかけ上がって下りる（タッピング風の3連）
        dr(b, i % 4, cr=i % 4 == 0, fill="roll" if i % 4 == 3 else None); bass(b, i); strum(b, 1); pick(b, i, 0.5)
        ts = tones(b, 69, 93); j = (i * 2) % max(1, len(ts) - 7)
        LG.bar(b, " ".join(f"{N(ts[j + (0, 2, 4, 3, 5, 7, 6, 4, 2)[q]])}:0.333333" for q in range(9)) + f" {N(ts[j + 3])}:1")
    elif n == "ドロップ":
        dr(b, i % 4, cr=i % 2 == 0); bass(b, i); strum(b, pat="x.xx.x.xx.xx.x.x"); pick(b, i, 0.25); theme(b, i * 2 + 1, both=True)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "表紙":                                      # 終わり: 始まりと同じ旋律（リードギターだけ）にもどる。つまびきが下に残る
        LG.bar(b, INTRO[i]); pick(b, i) if i < 3 else GR[0].bar(b, f"{N(gtr_shape(S.chords[b])[0])}:4")
        if i == 0: D.cym(b, "C2:4")
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。キュートコア × ミッドウェスト・エモ（176・イ長調・約4分20秒）。友だちと1冊のノートを回し書きする物語。"
          "クリーンの L・R・リードギター（39 crystal・コーラスなし）、やさしいプラック、生ドラムの細かいブレイク。旋律を2人が1小節ずつ交代で書く「交互の字」がこの曲だけの形。形はくじ（種 5308）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"最初のページ": 3.0, "机の中": 3.5, "きのうの話": 2.0, "ゆっくり読む": 2.0, "返事を書く": 2.0, "立ち上げ": 2.0, "ないしょ": 2.5,
                                         "早口のページ": 2.0, "消しゴム": 3.0, "シール": 2.0, "放課後": 3.5, "ふたりの字": 2.0, "けんか": 2.0, "仲なおり": 2.0, "フック": 2.5,
                                         "夕方の窓": 3.5, "ギターのソロ": 2.5, "さいごのページ": 3.0, "ドロップ": 3.0, "表紙": 3.0, "止まる": 2.5}, swing=0.0, feel="pushed", human=0.38)
import json as _j
js = _j.load(open(sys.argv[1]))
gtr_velocity(js, "ギター（かき鳴らし）"); _j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)

from cc_fix import fix as _fix
_fix(sys.argv[1])
