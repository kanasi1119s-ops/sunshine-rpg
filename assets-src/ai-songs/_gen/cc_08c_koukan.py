# CC 08「ひみつの交換日記」（決まりから作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（3・3・2）。155・ニ長調。約4分28秒。
# 2026-12-02 人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。」→ docs/sound/cutecore-rules.md の決まりから作った。
# ギターは人間が決めた3種（Lギター・Rギター・リードギター）。音は「ギターの音 40種類」の 39 crystal（コーラスなし）。
# 芯（決まりの1〜6）:
#   1 かわいい × 過激: 「ばれそう」な所で、声の「ね」がグリッチで細かく割れ、ドラムがつぶれる（ビットクラッシュ）。「しーっ」の2小節はテープストップ。
#   2 KFB のドロップ: フック2つを KFB のドロップに（半分の速さ・7th/9th のスーパーソウ・浅いポンプ・ドロップの1拍前は全員休み）。
#   3 動く和音: リリースカット＝ スーパーソウの和音を短く「ジャッ」と切って、すき間を空けて刻む（場面ごとに刻む位置を変える）。
#   4 声のチョップが旋律の相手: サビで、リードギターが1小節書くと、次の1小節は声の「ね」が返事を書く（ギターが最後に弾いた音から始まる）。
#   5 甘い旋律: サビの Asus4 → A（sus4 から3和音へ開く）、Fmaj7（♭Ⅲ）で、ないしょの色。
#   6 この曲だけ: 「交換日記」＝ ギターと声が1小節ずつ交代で旋律を書く。
# 形: くじ（form_dice.py --skeleton 8806 262 155 --min-chorus 2）。始まり＝ベースだけ（2小節を前に足した。くじは「フックを全員で」だが CC03 と同じ）／
#   終わり＝最後のサビの途中で「パタン」と日記を閉じて終わる（くじは「楽器が抜けて1つ残る」だが CC12 と同じ）。ノリ: 3・3・2（くじは2ビートだが CC10 と同じ）。
# 物語: 二人だけの交換日記。片方が書くと、もう片方が「ね」と返事を書く。ないしょの話、ばれそうなどきどき、そして日記を閉じる。
from cc3_lib import *
from vocalo_lib import gtr_strum, gtr_shape, gtr_velocity
import random as _r
VOCAL = False

S = Song("99", "koukan", "ひみつの交換日記（仮）", "The Secret Diary Exchange", 155, 4, "D", "major", "キュートコア × Kawaii future bass（クリーンギター・インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.12"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Gmaj9", "Asus4", "A", "F#m7", "Bm9", "Em9", "Fmaj7", "A7sus4"]                  # sus4 → 3和音、♭Ⅲ（Fmaj7）
OTHER = ["Em9", "Ebmaj7", "Dmaj9", "C#m7", "Cmaj7", "Bm9", "Bbmaj7", "A7sus4"]
DROP = ["Bm9", "Gmaj9", "Em9", "A7sus4"]; A = ["Dmaj9", "F#m7", "Gmaj7#11", "A6"]; NEW = ["Em9", "F#m7", "Gmaj9", "Gm6", "A7sus4", "A7sus4"]
B = ["Gmaj9", "Gm6", "F#m7", "Bm9", "Em9", "A7sus4"]; QUIET = ["Bm9", "Gmaj9", "Em9", "A7sus4"]
scene("机の中", 2, "intro", ["Dmaj9", "Bm9"])               # ベースだけ
scene("ね、きいて", 6, "interlude", DROP + DROP[:2])        # 1 フック
scene("ギターのソロ", 4, "solo", DROP)                      # 2 ソロ
scene("ゆっくり読む", 16, "chorus", SABI)                   # 3 サビ（半分）まん中から
scene("ギターのソロ2", 6, "solo", DROP + DROP[:2])          # 4 ソロ
scene("ないしょの話", 12, "chorus", OTHER + OTHER[:4])      # 5 サビ（別の和音）休みからのばす
scene("きのうのこと", 12, "verse", A)                       # 6 早口 3小節の句
scene("返事がきた", 8, "drop", DROP)                        # 7 フック → ドロップ1
scene("返事を待つ", 8, "break", QUIET)                      # 8 静か 食って入る
scene("めくる", 4, "verse", A)                              # 9 A 下りてくる
scene("しーっ", 2, "break", ["A7sus4", "A7sus4"])           # 10 止まる
scene("新しいページ", 12, "verse", NEW + NEW)               # 11 新しい歌 まん中から
scene("ないしょの話2", 8, "chorus", OTHER)                  # 12 サビ（別の和音）4小節のばす
scene("ばれそう", 8, "bridge", B + B[:2])                   # 13 B まん中から（グリッチ・つぶれたドラム）
scene("返事がきた2", 6, "drop", DROP + DROP[:2])            # 14 フック → ドロップ2
scene("最後のページ", 4, "verse", A)                        # 15 A まん中から
scene("書きたいこと", 4, "verse", NEW[:4])                  # 16 新しい歌 休みからのばす
scene("交代のソロ", 8, "solo", DROP)                        # 17 ソロ（ギターと声が2拍ずつ）
scene("夜", 4, "break", QUIET)                              # 18 静か たたみかけ
scene("書きたいこと2", 8, "chorus", SABI)                   # 19 サビ 休みからのばす
scene("見せたくない", 8, "bridge", B + B[:2])               # 20 B 食って入る
scene("明日へ", 16, "verse", A)                             # 21 A 低い→跳ぶ
scene("交換日記", 7, "chorus", SABI[:7])                    # 22 サビ → 途中で「パタン」と閉じる
SCL = {2, 4, 6, 7, 9, 11, 1}
D = S.drumkit(); LY = Lyrics(S); RNG = _r.Random(8808)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_bass
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, **k}
GL = [S.track(f"Lギター（かき鳴らし）{i + 1}弦め", "guitar", **C39(0.11, -0.55)) for i in range(6)]
GR = [S.track(f"Rギター（つまびく分散和音）{i + 1}弦め", "guitar", **C39(0.1, 0.55)) for i in range(6)]
LG = S.track("リードギター（旋律・主役）", "leadGuitar", patch="cleanGuitar", amp="crystal", chorus=0, volume=0.18, mono=True, pan=0.06, reverb=0.26, noScoop=True, humanPitch=0,
             fx=[{"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.22}])
SAW = [S.track(f"短く切るスーパーソウ{i + 1}", "lead", patch="kfbSupersaw", volume=0.019, pan=0.0, reverb=0.14, duck=DUCK, fx=rack_supersaw(180, 4200)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
FMB = S.track("FMのベース（中域・旋律もひく）", "bass", patch="kfbFmBass", volume=0.036, pan=0, duck=0.3, fx=rack_bass() + [LP(2400)])
CK, CS = crush_tracks(S, 0.1, 0.09)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.036, 0.1, 0.32), FXT("効果音2（ページ・きらめき・グリッチ）", 0.034, -0.12, 0.3)])
CH = {}
_lgbar = LG.bar
def _lgclip(b, s):                                         # リードギターの出る音（E6 まで）に収める
    out = []
    for t in s.split():
        if t.startswith("R"): out.append(t); continue
        q = t.split(":"); m = midi(q[0]); out.append(":".join([N(m - 12 if m > 88 else m)] + q[1:]))
    _lgbar(b, " ".join(out))
LG.bar = _lgclip

def lr(b, lo=26): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
CUT = ["x.....x.....x...", "x.....x...x.x...", "..x...x.....x.x.", "x.x...x.....x..."]      # リリースカット: 短く切って、すき間を空けて刻む
def saw(b, pat=None, k=0, lo=60, short=True):
    v = wide9(S.chords[b].split("|")[0], lo, len(SAW)); pat = pat or CUT[k % 4]
    for j, t in enumerate(SAW): t.bar(b, steps(pat, [nm(v[j])], short=0.25) if short else grid(pat, lambda i, j=j: v[j]))
STR = ["x---x-x-..x-x-x-", "x-x-..x-x-x-..x-", "x---..x---x-x---", "x-x-x-x-..x-x-x-"]
def strum(b, k=0, pat=None): gtr_strum(GL, S, b, pat or STR[k % 4], S.chords[b], RNG, drive=False, lag_ms=9)
PICK = ["0 2 4 3 5 4 3 2", "0 3 2 4 3 5 4 2", "0 2 3 5 4 3 2 1", "0 4 2 5 3 4 2 3"]
def pick(b, k=0, step=0.5):
    v = gtr_shape(S.chords[b]); idx = [int(x) for x in PICK[k % 4].split()]; n = int(4 / step); t0 = S.bar_beat(b)
    for q in range(n): j = idx[q % len(idx)] % len(v); GR[j].at(t0 + q * step, f"{N(v[j])}:{step * 2:g}")
BP = [("x-----x---x-..x-", [0, 7, 12, 10]), ("x--x--x-----x---", [0, 12, 7, 5]), ("x-----x---..x-x-", [0, 12, 10, 7]), ("x---..x-x-----x-", [0, 7, 12, 0])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x-----x---------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, grid(p_, f))
def gpiro(b, at=2.0, k=0, n=7):
    ts = tones(b, 64, 88); st = k % max(1, len(ts) - n); seq = ts[st:st + n]
    LG.bar(b, (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:0.25" for m in seq[:-1]) + f" {N(seq[-1])}:{4 - at - 0.25 * (len(seq) - 1):g}")

# ---- 交換日記: ギターが1小節書く → 声の「ね」が1小節返事を書く ----
GT = {"Gmaj9": "D5:0.5 G5:0.5 B5:0.75 A5:0.25 R:0.5 F#5:0.5 A5:1", "A": "C#6:0.75 E6:0.25 R:0.5 A5:0.5 E5:0.5 A5:0.5 C#6:1",
      "Bm9": "D6:0.5 B5:0.5 F#5:0.75 A5:0.25 R:0.5 C#6:0.5 B5:1", "Fmaj7": "E6:1.5 C6:0.5 A5:0.5 F5:0.5 A5:1"}
LAST = {}
ANS = [("R:0.5 {0}:0.5:ね R:0.5 {1}:0.25:ね {2}:0.25:ね R:0.5 {3}:1:ね R:0.5", (0, -1, -2, 0)), ("{0}:0.75:ね R:0.25 {1}:0.5:ね {2}:0.5:ね R:1 {1}:0.5:ね R:0.5", (0, 1, 2)),
       ("R:1.5 {0}:0.25:ね {1}:0.25:ね R:0.5 {2}:1.5:ね", (0, 2, 1)), ("R:0.75 {0}:0.25:ね {1}:0.75:ね R:0.25 {2}:1:ね R:1", (0, -1, 0))]
def last_note(s): ns = [t.split(":")[0] for t in s.split() if not t.startswith("R")]; return midi(ns[-1]) if ns else 81
def write(b, s): LG.bar(b, s); LAST["m"] = last_note(s)
def answer(b, k):
    ts = tones(b, 62, 79); m0 = LAST.get("m", 76) - 12; z = min(range(len(ts)), key=lambda j: abs(ts[j] - m0))
    fmt, st = ANS[k % 4]; CH[b] = fmt.format(*[N(ts[max(0, min(len(ts) - 1, z + d))]) for d in st])
def ph(b, pat, steps_, lo=67, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    write(b, grid(pat, lambda i: max(62, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 88))))
ST = {   # この曲の句のリズム（3・3・2 に乗る）
 "まん中": [("........x..x..x-", "0 1 2"), ("x-----x-x..x..x-", "3 2 1 2 3"), ("........x..x.x--", "1 2 4"), ("x-----------....", "3")],
 "休み": [("....x..x..x-----", "0 1 2"), ("....x..x.x------", "3 2 1"), ("....x..x..x.x---", "1 2 3 5"), ("....x-----------", "4")],
 "3小節": [("x..x..x.x-------", "0 1 2 4"), (".x..x..xx-------", "3 2 1 0"), ("x-----------....", "1")],
 "食う": [("x--x..x.x-----.x", "2 1 0 1 2"), ("--..x..x.x------", "2 1 0"), ("x--x..x.x-----.x", "3 2 1 2 3"), ("--..x-----------", "4")],
 "下りる": [("x..x..x.x.x.x---", "6 5 4 3 2 1 0"), ("x--x..x.x-------", "4 3 2 1"), ("x..x..x.x.x.x---", "5 4 3 2 1 0 -1"), ("x------x-.......", "1 0")],
 "長い": [("x..x..x---------", "0 1 2"), ("x---------------", "2"), ("......x..x..x---", "3 2 4"), ("x-----------....", "3")],
 "跳ぶ": [("x..x....x--x.x--", "-3 -2 3 2 1"), ("..x..x..x-------", "0 1 3"), ("x..x....x--x.x--", "-2 -1 4 3 2"), ("x-------...x....", "2 1")],
 "たたみ": [("x.xx-.......x-..", "0 1 2 4"), ("x.xx-...x.xx----", "2 1 0 1 2 3")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off)
def diary(b, i, kind=None, off=2):                         # 偶数の小節はギター、奇数の小節は声の返事
    if i % 2 == 0:
        ch = S.chords[b]
        if kind is None and ch in GT: write(b, GT[ch])
        else: line(b, kind or "休み", i, off)
    else: answer(b, i // 2)

TRES = [dict(k="x.....x.....x...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="x.....x.....x.x.", s="....X.......X..o", h="x.xxx.x.x.xxx.x."),
        dict(k="x.....x...x.x...", s="....X..o....X...", h="x.x.x.xxx.x.x.x."), dict(k="x..x..x.....x...", s="....X.......X.o.", h="x.x.x.x.x.x.xxx.")]
def tres(b, k, cr=False): G_ = TRES[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def laid(b, k, cr=False): put_bar(D, b, {"k": ("x.........x.....", "x.....x...x.....")[k % 2], "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def caught(b, k):                                          # ばれそう: 声の「ね」がグリッチで割れ、ドラムがつぶれる
    ts = tones(b, 64, 76); CH[b] = stutter_chop(N(ts[-1]), "ね", 8, 0.125, None) + " " + stutter_chop(N(ts[-2]), "ね", 4, 0.0625, None) + " R:2.75"
    CK.bar(b, "R:2 " + lane16("x..x..x.", 2)); CS.bar(b, "R:2 " + lane16(".xx.xxxx", 2)); FXB.add(b, 2, "glitch", 1)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "机の中":                                       # 始まり: ベースだけ（FMのベースが小さな旋律）
        FMB.bar(b, ("D3:0.75 F#3:0.25 A3:0.5 B3:0.5 R:0.5 A3:0.5 F#3:1", "B2:0.75 D3:0.25 F#3:0.5 A3:1 R:0.5 C#4:0.5 D4:0.5")[i])
        if i == 1: FXB.add(b, 3, "up", 1)
    elif n in ("ね、きいて",):                                # フック: 声の「ね」が主役、ギターのピロピロが飾る
        tres(b, i, cr=i % 4 == 0); bass(b); saw(b, k=i); pick(b, i, 0.25)
        ts = tones(b, 64, 79); CH[b] = f"{N(ts[-1])}:0.5:ね R:0.25 {N(ts[-1])}:0.25:ね {N(ts[-2])}:0.5:ね R:0.5 {N(ts[-3])}:1.5:ね R:0.5" if i % 2 == 0 else f"R:1 {N(ts[-2])}:0.25:ね {N(ts[-1])}:0.75:ね R:2"
        if i % 2 == 1: gpiro(b, 2.0, i, 6)
        if last: break_crumble(D, b, i)
    elif n in ("返事がきた", "返事がきた2"):                  # ドロップ: 半分の速さ、短く切る和音、かき鳴らし、声の「ね」
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b); saw(b, "x...x.x...x.x.x." if n == "返事がきた2" else None, k=i); strum(b, i + 2)
        ts = tones(b, 64, 79)
        CH[b] = f"R:0.5 {N(ts[-1])}:0.25:ね {N(ts[-1])}:0.25:ね R:0.5 {N(ts[-2])}:0.5:ね R:1 {N(ts[-3])}:1:ね" if i % 2 == 0 else f"{N(ts[0])}:0.75:ね R:1.25 {N(ts[-2])}:0.25:ね R:0.25 {N(ts[-1])}:1.5:ね"
        if i % 2 == 1: gpiro(b, 0.0, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: break_crumble(D, b, i)
    elif n in ("ギターのソロ", "ギターのソロ2"):              # ソロ: リードギターが細かく。最後はピロピロ
        tres(b, i, cr=i == 0); bass(b); saw(b, k=i + 1); strum(b, i)
        if i == L - 1: gpiro(b, 1.0, i, 8)
        else:
            ts = tones(b, 64, 88); j = (i * 2) % max(1, len(ts) - 6)
            write(b, " ".join(f"{N(ts[j + (0, 1, 2, 1, 3, 2, 4, 3)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 5])}:1.5 R:0.5")
    elif n in ("ゆっくり読む",):                              # サビ（半分）: 交換日記（ギター2小節 ↔ 声2小節）
        laid(b, i, cr=i % 8 == 0); bass(b, long=i % 4 < 2); saw(b, "x---------------", 58, short=False); strum(b, pat="x-------x---..x-")
        if (i // 2) % 2 == 0: line(b, "まん中", i, off=1)
        else: answer(b, i)
    elif n in ("ないしょの話", "ないしょの話2", "書きたいこと2", "交換日記"):   # サビ: 3・3・2、短く切る和音、交換日記
        if n == "交換日記" and last:                         # 終わり: 2拍めで「パタン」と日記を閉じる
            write(b, "F#5:1 R:3"); strum(b, pat="x-......" + "." * 8); SUB.bar(b, f"{N(lr(b))}:1 R:3")
            put_bar(D, b, {"k": "x...X...........", "s": "....X...........", "h": "x.x.............", "t": "." * 16, "c": "." * 16})
            CK.bar(b, "R:1 x:0.5 R:2.5"); CS.bar(b, "R:1 x:0.5 R:2.5"); FXB.add(b, 1, "impact", 0.5); CH[b] = "R:0.5 A4:0.25:ね R:3.25"
            continue
        tres(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, k=i); strum(b, i + 1)
        diary(b, i, {"ないしょの話": "休み", "ないしょの話2": "長い", "書きたいこと2": None, "交換日記": None}[n])
        if i == 0: FXB.add(b, 0, "impact", 1.5)
        if last: break_crumble(D, b, i)
    elif n in ("きのうのこと", "めくる", "新しいページ", "最後のページ", "書きたいこと", "明日へ"):   # A・新しい歌・早口
        tres(b, i + 2, cr=i % 8 == 0); bass(b); pick(b, i)
        kd = {"きのうのこと": "3小節", "めくる": "下りる", "新しいページ": "まん中", "最後のページ": "まん中", "書きたいこと": "休み", "明日へ": "跳ぶ"}[n]; line(b, kd, i, off=1)
        saw(b, "x---------------", 58, short=False) if i % 4 == 0 else None
        if i % 4 == 3: FXB.add(b, 3, "kira", 1)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("返事を待つ", "夜"):                           # 静か: あと乗りの半分、つまびき、ギターがのばす
        laid(b, i, cr=i == 0); bass(b, long=True); pick(b, i); line(b, "食う" if n == "返事を待つ" else "たたみ", i, off=-1)
        if last: FXB.add(b, 0, "up", 4)
    elif n == "しーっ":                                       # 止まる: テープストップ → 「しー」
        if i == 0:
            for t in SAW: t.bar(b, "R:4")
            write(b, tape_stop("A5", 2, 12) + " R:2"); SUB.bar(b, tape_stop(N(lr(b)), 2, 7) + " R:2"); D.set(b, "x" + "." * 15, "X" + "." * 15, "." * 16); FXB.add(b, 0, "down", 2)
        else: CH[b] = "R:1 A4:2:し R:1"; FXB.add(b, 3, "up", 1)
    elif n in ("ばれそう", "見せたくない"):                    # B: ばれそうになると、声がグリッチで割れて、ドラムがつぶれる
        tres(b, i, cr=i == 0); bass(b); pick(b, i); saw(b, k=i + 2)
        line(b, "まん中" if n == "ばれそう" else "食う", i, off=1)
        if i % 4 == 3: caught(b, i)
        if last: break_crumble(D, b, i)
    elif n == "交代のソロ":                                    # ソロ: ギターと声が2拍ずつ交代
        tres(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, k=i); pick(b, i, 0.25)
        ts = tones(b, 64, 86); j = i % max(1, len(ts) - 4)
        LG.bar(b, " ".join(f"{N(ts[j + q])}:0.25" for q in (0, 2, 1, 3, 2, 4)) + f" {N(ts[j + 3])}:0.5 R:2")
        CH[b] = "R:2 " + " ".join(f"{N(ts[j + q] - 12)}:0.25:ね" for q in (4, 3)) + f" R:0.25 {N(ts[j + 1] - 12)}:1.25:ね"
        if last: break_crumble(D, b, i); FXB.add(b, 2, "up", 2)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（3・3・2・155・ニ長調・約4分28秒）。二人だけの交換日記の物語。"
          "クリーンのL・R・リードギター（39 crystal・コーラスなし）、短く切るスーパーソウ（浅いポンプ）、声の「ね」。サビでギターと声が1小節ずつ交代で旋律を書く。"
          "ばれそうな所で声がグリッチで割れ、ドラムがつぶれる。ベースだけで始まり、最後のサビの途中で「パタン」と日記を閉じる。形はくじ（種 8806）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"机の中": 3.0, "ね、きいて": 1.5, "ギターのソロ": 1.5, "ゆっくり読む": 2.0, "ギターのソロ2": 1.5, "ないしょの話": 1.5, "きのうのこと": 1.5,
                                         "返事がきた": 1.5, "返事を待つ": 2.2, "めくる": 1.5, "しーっ": 2.0, "新しいページ": 1.5, "ないしょの話2": 1.5, "ばれそう": 1.5,
                                         "返事がきた2": 1.5, "最後のページ": 1.5, "書きたいこと": 1.5, "交代のソロ": 1.5, "夜": 2.2, "書きたいこと2": 1.5, "見せたくない": 1.5,
                                         "明日へ": 1.5, "交換日記": 1.5},
     swing=0.0, feel="tight", human=0.32)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.14)
import json as _j
js = _j.load(open(sys.argv[1])); gtr_velocity(js, "ギター（かき鳴らし）"); _j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
