# CC 08「ひみつの交換日記」（3回め・下書きの音が土台・仮）— インスト（声なし）。キュートコア × Kawaii future bass（下書きと同じファンクの16分）。118・ニ長調。約4分30秒。
# 2026-12-02 人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」／「ボカロは入れないで」。土台は cc4_lib.py。
# ギターは人間が決めた3種（Lギター・Rギター・リードギター）。音は「ギターの音 40種類」の 39 crystal（コーラスなし）。
# 主役: L・R・リードギター。下書きの音から: FM の電子ピアノ（左手と、日記の相手）、DX の切り和音、クリスタルのパッド、温かい矩形波のベース、Naked のドラム（ファンクの16分）。
# 芯: かわいい × 過激＝ ばれそうな所で、FM の電子ピアノがグリッチで割れ、ドラムがつぶれる（ビットクラッシュ）。「しーっ」の2小節はテープストップ。
#     KFB のドロップ＝ 半分の速さ、DX の切り和音＋うすいスーパーソウ、浅いポンプ。フックは Em9 → Ebm7 → Dm9 → A7sus4（半音下り）。
#     この曲だけ＝ 「交換日記」: サビで、リードギターが1小節書くと、次の1小節は FM の電子ピアノが返事を書く（ギターが最後に弾いた音から始まる）。
# 形: くじ（form_dice.py --skeleton 10806 262 118 --min-chorus 2）。ソロ4小節をドロップに、静かな場面とBを短くしてドロップ2を足した。
#   始まり＝リードギターのソロ（4小節を前に足した）／終わり＝最後のサビの途中で「パタン」と日記を閉じる（くじは「楽器が抜けて1つ」）。
# 物語: 二人だけの交換日記。片方が書くと、もう片方が返事を書く。ないしょの話、ばれそうなどきどき、そして日記を閉じる。
from cc4_lib import *
from vocalo_lib import gtr_strum, gtr_shape, gtr_velocity
import random as _r
VOCAL = False

S = Song("99", "koukan", "ひみつの交換日記（仮）", "The Secret Diary Exchange", 118, 4, "D", "major", "キュートコア × Kawaii future bass（クリーンギター・下書きの音・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.26; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Bm9", "Gmaj9", "Em9", "A7sus4", "F#m7", "Fmaj7", "Em9", "A7"]
OTHER = ["Em9", "Ebmaj7", "Dmaj9", "C#m7", "Cmaj7", "Bm9", "Bbmaj7", "A7sus4"]
HOOK = ["Em9", "Ebm7", "Dm9", "A7sus4"]; A = ["Dmaj9", "Bm9", "Gmaj7#11", "A6"]; B = ["Gmaj9", "Gm6", "F#m7", "Bm9", "Em9", "A7sus4"]; QUIET = ["Gmaj9", "F#m7", "Em9", "A6"]
scene("ギターのソロ", 4, "intro", A)                      # リードギターのソロ
scene("きのうのこと", 8, "verse", A)                      # 1 A まん中から
scene("にせ", 6, "pre", ["Em9", "F#m7", "Gmaj9", "Gm6", "A7sus4", "A7sus4"])   # 2 にせの立ち上げ
scene("ないしょ", 8, "verse", A)                          # 3 早口 たたみかけ
scene("交換日記", 12, "chorus", SABI + SABI[:4])          # 4 サビ 食って入る
scene("ないしょの話", 12, "chorus", OTHER + OTHER[:4])    # 5 サビ（別の和音）2小節の句
scene("ばれそう", 6, "bridge", B)                         # 6 B 休みからのばす
scene("どきどき", 4, "pre", ["Em9", "F#m7", "Gmaj9", "A7sus4"])   # 7 立ち上げ
scene("返事がきた", 8, "drop", HOOK)                      # 8 ドロップ1
scene("返事を待つ", 4, "break", QUIET)                    # 9 静か 連打→跳ぶ
scene("交換日記2", 8, "chorus", SABI)                     # 10 サビ 2小節の句
scene("にせ2", 6, "pre", ["Em9", "F#m7", "Gmaj9", "Gm6", "A7sus4", "A7sus4"])  # 11 にせの立ち上げ
scene("しーっ", 2, "break", ["A7sus4", "A7sus4"])         # 12 止まる
scene("夜", 8, "break", QUIET)                            # 13 静か 下りてくる
scene("見せたくない", 8, "bridge", B + B[:2])             # 14 B 連打→跳ぶ
scene("返事がきた2", 8, "drop", HOOK)                     # ドロップ2（足した）
scene("明日へ", 8, "verse", A)                            # 15 A 下りてくる
scene("最後のページ", 7, "verse", A + A[:3])              # 16 早口 食って入る
scene("交換日記3", 6, "chorus", SABI[:6])                 # 最後のサビ → 途中で「パタン」
SCL = {2, 4, 6, 7, 9, 11, 1}
D = S.drumkit(); LY = Lyrics(S); RNG = _r.Random(10806)
BS = Base(S, use=("epr", "epl", "cut", "pad", "bass", "saw"))
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, **k}
GL = [S.track(f"Lギター（かき鳴らし）{i + 1}弦め", "guitar", **C39(0.11, -0.55)) for i in range(6)]
GR = [S.track(f"Rギター（つまびく分散和音）{i + 1}弦め", "guitar", **C39(0.1, 0.55)) for i in range(6)]
LG = S.track("リードギター（旋律・主役）", "leadGuitar", patch="cleanGuitar", amp="crystal", chorus=0, volume=0.18, mono=True, pan=0.06, reverb=0.26, noScoop=True, humanPitch=0,
             fx=[{"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.22}])
EPC = S.track("割れた電子ピアノ（ビットクラッシュ）", "keys", patch="surgeKeysFmEPiano135", volume=0.045, mono=True, pan=-0.24, reverb=0.14, fx=[{"type": "bitcrusher", "bits": 5}, {"type": "tubescreamer", "gain": 12}, LP(5000)])
CK, CS = crush_tracks(S, 0.09, 0.085)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.042, 0.1, 0.32), FXT("効果音2（ページ・きらめき・グリッチ）", 0.038, -0.15, 0.3)])
_lgbar = LG.bar
def _lgclip(b, s):
    out = []
    for t in s.split():
        if t.startswith("R"): out.append(t); continue
        q = t.split(":"); m = midi(q[0]); out.append(":".join([N(m - 12 if m > 88 else m)] + q[1:]))
    _lgbar(b, " ".join(out))
LG.bar = _lgclip

def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
STR = ["x---x-x-..x-x-x-", "x-x-..x-x-x-..x-", "x---..x---x-x---", "x-x-x-x-..x-x-x-"]
def strum(b, k=0, pat=None): gtr_strum(GL, S, b, pat or STR[k % 4], S.chords[b], RNG, drive=False, lag_ms=9)
PICK = ["0 2 4 3 5 4 3 2", "0 3 2 4 3 5 4 2", "0 2 3 5 4 3 2 1", "0 4 2 5 3 4 2 3"]
def pick(b, k=0, step=0.5):
    v = gtr_shape(S.chords[b]); idx = [int(x) for x in PICK[k % 4].split()]; n = int(4 / step); t0 = S.bar_beat(b)
    for q in range(n): j = idx[q % len(idx)] % len(v); GR[j].at(t0 + q * step, f"{N(v[j])}:{step * 2:g}")
BWALK = (("x--x..x-x---..x-", "0 4 7 6 4"), ("x-..x--x..x-x---", "0 7 4 2 0"), ("x--x--x-..x-x-..", "0 0 4 7 a"), ("x---..x-x--x--x-", "0 7 6 4 2"))   # この曲のベース（ファンクの16分）
def bass(b, k): BS.bass(b, *BWALK[k % 4], SCL)
def gpiro(b, at=2.0, k=0, n=7):
    ts = tones(b, 64, 88); st = k % max(1, len(ts) - n); seq = ts[st:st + n]
    LG.bar(b, (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:0.25" for m in seq[:-1]) + f" {N(seq[-1])}:{4 - at - 0.25 * (len(seq) - 1):g}")

GT = ["D5:0.5 F#5:0.5 A5:0.75 B5:0.25 R:0.5 C#6:0.5 B5:1", "G5:0.75 B5:0.25 R:0.5 E5:0.5 F#5:0.5 G5:0.5 D6:1",
      "A5:0.5 C#6:0.5 E6:0.75 C#6:0.25 R:0.5 A5:0.5 F#5:1", "B5:1.5 G5:0.5 F#5:0.5 E5:0.5 D5:1"]
LAST = {}
ANS = [("R:0.25 {0}:0.5 {1}:0.25 R:0.5 {2}:0.5 {3}:1 R:1", (0, -1, -2, 0)), ("{0}:0.75 R:0.25 {1}:0.25 {2}:0.75 R:1.5 {1}:0.5", (0, 1, 2)),
       ("R:1 {0}:0.25 {1}:0.25 {2}:0.5 R:0.5 {1}:1.5", (0, 2, 1)), ("R:0.5 {0}:0.25 {1}:0.25 R:0.5 {2}:2.5", (0, -1, 0))]
def last_note(s): ns = [t.split(":")[0] for t in s.split() if not t.startswith("R")]; return midi(ns[-1]) if ns else 81
def write(b, s): LG.bar(b, s); LAST["m"] = last_note(s)
def answer(b, k):                                         # 返事: FM の電子ピアノが、ギターの最後の音の近くから書く
    ts = tones(b, 62, 84); m0 = LAST.get("m", 76); z = min(range(len(ts)), key=lambda j: abs(ts[j] - m0))
    fmt, st = ANS[k % 4]; BS.EPR[0].bar(b, fmt.format(*[N(ts[max(0, min(len(ts) - 1, z + d))]) for d in st]))
def ph(b, pat, steps_, lo=67, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    write(b, grid(pat, lambda i: max(62, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 88))))
ST = {   # この曲の句（ファンクの16分に食う）
 "まん中": [("........x.xx..x-", "0 1 2 3"), ("x-------x.xx----", "3 2 1"), ("........x.xx.x--", "1 2 4 3"), ("x-----------....", "3")],
 "たたみ": [("x.xx..x.....x-..", "0 1 2 4"), ("x.xx..x.x.xx----", "2 1 0 1 2 3")],
 "食う": [("x--x.xx...x-----", "2 1 0 1 2"), ("--..x.xx--------", "2 1 0"), ("x--x.xx...x-----", "3 2 1 2 4"), ("--..x-----------", "3")],
 "2小節": [("x.xx..x.x.......", "0 1 2 3"), ("x--x.x--x-------", "4 3 2 3")],
 "休み": [("....x.xx.x------", "0 1 2 4"), ("....x.xx--------", "3 2 1")],
 "連打": [("x.x.x.x..xx-x---", "1 1 1 1 5 4 3"), ("x--x.xx---------", "4 3 2")],
 "下りる": [("x.xx.xx.x.x-x---", "6 5 4 3 2 1 0"), ("x--x.xx.--------", "4 3 2")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off)
def diary(b, i, kind=None, off=1):                        # 偶数の小節はギター、奇数の小節は電子ピアノの返事
    if i % 2 == 0:
        if kind is None and i < 8: write(b, GT[(i // 2) % 4])
        else: line(b, kind or "食う", i, off)
    else: answer(b, i // 2)
def caught(b):                                            # ばれそう: 電子ピアノがグリッチで割れ、ドラムがつぶれる
    EPC.bar(b, "R:2 " + glitch(N(tones(b, 70, 82)[-1]), 2, (2, 4, 8))); CK.bar(b, "R:2 " + lane16("x..x..x.", 2)); CS.bar(b, "R:2 " + lane16(".xx.xxxx", 2)); FXB.add(b, 2, "glitch", 1)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ギターのソロ":                                  # 始まり: リードギターのソロ（2小節目から左手の電子ピアノ）
        ts = tones(b, 64, 86); j = i % 3
        write(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:1.5 R:0.5" if i % 2 == 0 else f"{N(ts[j + 5])}:1 {N(ts[j + 3])}:0.5 {N(ts[j + 4])}:2.5")
        if i >= 2: BS.lh(b, i); BS.sub(b)
        if i == 3: FXB.add(b, 3, "up", 1)
    elif n in ("交換日記", "交換日記2", "交換日記3", "ないしょの話"):   # サビ: ファンクの16分、かき鳴らし、交換日記（ギター ↔ 電子ピアノ）
        if n == "交換日記3" and last:                         # 終わり: 2拍めで「パタン」と日記を閉じる
            write(b, "F#5:1 R:3"); strum(b, pat="x-......" + "." * 8); BS.SUB.bar(b, "D1:1 R:3"); BS.EPL[0].bar(b, "D3:1 R:3")
            put_bar(D, b, {"k": "X...X...........", "s": "....X...........", "h": "x.x.............", "t": NO, "c": NO})
            CK.bar(b, "R:1 x:0.5 R:2.5"); CS.bar(b, "R:1 x:0.5 R:2.5"); FXB.add(b, 1, "impact", 0.5)
            continue
        dr(D, b, "funk", i, crash_=i % 4 == 0, fill="cresc" if last else ("short" if i % 4 == 3 else None)); bass(b, i); BS.sub(b, "x-------x-------"); BS.lh(b, i); strum(b, i)
        diary(b, i, {"交換日記": None, "交換日記2": "2小節", "交換日記3": None, "ないしょの話": "2小節"}[n])
        if i == 0: FXB.add(b, 0, "impact", 1.5); BS.pad(b, 64)
    elif n in ("返事がきた", "返事がきた2"):                  # ドロップ（KFB）: 半分の速さ、切り和音＋うすいスーパーソウ、かき鳴らし、ギターのピロピロ
        dr(D, b, "half", i, crash_=i % 4 == 0, fill="toms" if last else None); bass(b, i + 1); BS.sub(b, "X-..X-..X-..X-.."); BS.lh(b, i)
        BS.cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70); BS.saw(b); strum(b, i + 2)
        if i % 2 == 1: gpiro(b, 0.0, i)
        else: answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
    elif n in ("きのうのこと", "ないしょ", "明日へ", "最後のページ"):   # A・早口: スコアのドラム（下書きのくずれたスネア）、つまびき
        dr(D, b, "score", i, crash_=i % 8 == 0, fill="short" if i % 4 == 3 else None); bass(b, i); BS.sub(b); BS.lh(b, i); pick(b, i)
        line(b, {"きのうのこと": "まん中", "ないしょ": "たたみ", "明日へ": "下りる", "最後のページ": "食う"}[n], i, off=1)
        if i % 2 == 1: BS.dyads(b, "....x.....x..x..", 64, 84, k=i)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("ばれそう", "見せたくない"):                    # B: ばれそうになると、電子ピアノが割れて、ドラムがつぶれる
        dr(D, b, "bounce", i, crash_=i == 0); bass(b, i + 2); BS.sub(b); pick(b, i); line(b, "休み" if n == "ばれそう" else "連打", i, off=1)
        if i % 3 == 2: caught(b)
        if last: break_crumble(D, b, i)
    elif n in ("返事を待つ", "夜"):                            # 静か: やわらかいドラム、つまびき、パッド
        dr(D, b, "soft", i, crash_=i == 0); BS.sub(b); BS.lh(b, i); pick(b, i); BS.pad(b, 63); line(b, "連打" if n == "返事を待つ" else "下りる", i, off=-1)
        if last: FXB.add(b, 0, "up", 4)
    elif n in ("にせ", "にせ2", "どきどき"):                   # 立ち上げ（にせは、テープストップで静かへ）
        BS.sub(b); BS.cut(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[min(3, i * 4 // L)], 70); strum(b, pat="x-x-x-x-x-x-x-x-")
        D.set(b, "X...X...X...X...", ("....X.......X...", "x.x.x.x.x.x.x.x.", "xxxxxxxxXXXXXXXX")[min(2, i * 3 // L)], "x.x.x.x.x.x.x.x.")
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if last and n != "どきどき": write(b, tape_stop("A5", 2, 12) + " R:2"); FXB.add(b, 0, "down", 2); D.set(b, "X" + NO[1:], NO, NO)
    elif n == "しーっ":                                         # 止まる
        if i == 0: write(b, tape_stop("A5", 2, 12) + " R:2"); BS.SUB.bar(b, tape_stop("A1", 2, 7) + " R:2"); D.set(b, "X" + NO[1:], "X" + NO[1:], NO); FXB.add(b, 0, "down", 2)
        else: BS.EPR[0].bar(b, "R:1 A4:0.25 R:0.75 E5:0.25 R:1.75"); FXB.add(b, 3, "up", 1)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。キュートコア × Kawaii future bass（ファンクの16分・118・ニ長調・約4分30秒）。下書きのままの音（FM と DX の電子ピアノ・クリスタルのパッド・Naked のドラム）が土台。"
          "二人だけの交換日記の物語。クリーンのL・R・リードギター（39 crystal・コーラスなし）。サビでリードギターと FM の電子ピアノが1小節ずつ交代で旋律を書く。"
          "ばれそうな所で電子ピアノがグリッチで割れ、ドラムがつぶれる。リードギターのソロで始まり、最後のサビの途中で「パタン」と閉じる。形はくじ（種 10806）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ギターのソロ": 3.2, "返事がきた": 1.25, "返事がきた2": 1.3, "返事を待つ": 1.8, "夜": 1.8, "しーっ": 3.5}, swing=0.12, feel="laidback", human=0.36)
import json as _j
js = _j.load(open(sys.argv[1])); gtr_velocity(js, "ギター（かき鳴らし）"); _j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
