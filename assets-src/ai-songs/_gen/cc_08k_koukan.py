# CC 08「ひみつの交換日記」（作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（3・3・2 で凹む）。155・ニ長調。約4分25秒。
# 2026-12-02 人間「kawaiifutureベースでキュートコア一から作り直して」→ 前の CC08（生ドラムのブレイク×クリーンギター）を捨てて、一から作った。
# ギターは人間が決めた3種（Lギター・Rギター・リードギター）。音は「ギターの音 40種類」の 39 crystal（コーラスなし。人間「クリーンはコーラスなしに」）。
# 芯（cc2_lib から）: 3・3・2 で凹むスーパーソウ（ポンプ）／ギターのかき鳴らし（L）とつまびき（R）／KFB のドラム＋場面の終わりの崩し／
#   テトの声のチョップ（キュート。「ね」）／ギターで弾くピロピロピロピーン／テープストップ／ページをめくる・きらめきの効果音。
# 形: くじ（form_dice.py --skeleton 6806 262 155 --min-chorus 2）。始まり＝ベースだけ（2小節を前に足した）。
#   終わり: くじは「フックをくり返しながら消える」だが、CC06 と同じになるので「日記を閉じる」に変えた＝ドラムとシンセが抜け、ギターのつまびきが1本ずつ減って、最後の1音。
# 物語: 二人だけの交換日記。片方が書くと、もう片方が「ね」と返事を書く。ないしょの話、返事を待つどきどき、最後のページを書いて日記を閉じる。
# この曲だけのもの: 「交換日記」＝ サビで、リードギターが1小節書くと、次の1小節は声の「ね」が返事を書く（ギターと声が1小節ずつ交代で旋律を書く）。
#   声の返事は、ギターが最後に弾いた音から始まる（前の人の字のつづきを書くように）。
from cc2_lib import *
from vocalo_lib import gtr_strum, gtr_shape, gtr_velocity
import random as _r
VOCAL = False

S = Song("99", "koukan", "ひみつの交換日記（仮）", "The Secret Diary Exchange", 155, 4, "D", "major", "キュートコア × Kawaii future bass（クリーンギター・インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.12"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
HOOK = ["Gmaj9", "A6", "F#m7", "Bm9"]
SABI = ["Gmaj9", "A6", "F#m7", "Bm9", "Em9", "Fmaj7", "Gmaj9", "A7sus4"]          # ♭III（Fmaj7）で、ないしょの色
OTHER = ["Em9", "Ebmaj7", "Dmaj9", "C#m7", "Cmaj7", "Bm9", "Bbmaj7", "A7sus4"]      # 別の和音: 半音ずつ下がる
A = ["Dmaj9", "Bm9", "Gmaj7#11", "A6"]; B = ["Em9", "F#m7", "Gmaj9", "Fmaj7", "Em9", "A7sus4"]; BUILD = ["Em9", "F#m7", "Gmaj9", "A7sus4"]
scene("机の中", 2, "intro", ["Dmaj9", "Bm9"])                # 0 ベースだけ
scene("最初のページ", 10, "chorus", SABI)                  # 1 サビ たたみかけ
scene("ペンを取る", 8, "pre", BUILD)                       # 2 立ち上げ
scene("書きたいこと", 16, "chorus", SABI)                  # 3 サビ 連打→跳ぶ
scene("ね、きいて", 8, "interlude", HOOK)                  # 4 フック
scene("きのうのこと", 4, "verse", A)                       # 5 A 2小節の句
scene("ないしょの話", 16, "chorus", OTHER)                 # 6 サビ（別の和音）下りてくる
scene("ゆっくり読む", 16, "chorus", SABI)                  # 7 サビ（半分）2小節の句
scene("ギターのソロ", 12, "solo", HOOK)                    # 8 ソロ
scene("ね、きいて2", 4, "interlude", HOOK)                 # 9 フック
scene("返事を待つ", 6, "verse", A)                         # 10 A 休みからのばす
scene("返事がきた", 12, "drop", HOOK)                      # 11 ドロップ
scene("めくる", 4, "verse", A)                             # 12 A 低い→跳ぶ
scene("どきどき", 6, "pre", BUILD[:2] + BUILD)             # 13 立ち上げ
scene("返事がきた2", 12, "drop", HOOK)                     # 14 ドロップ
scene("ないしょの話2", 8, "chorus", OTHER)                 # 15 サビ（別の和音）休みからのばす
scene("交代のソロ", 8, "solo", HOOK)                       # 16 ソロ（ギターと声が2拍ずつ交代）
scene("最後のページ", 7, "verse", A + A[:3])               # 17 A 食って入る
scene("日記を閉じる", 12, "bridge", B + B)                 # 18 B 2小節の句 → ギターだけ残って閉じる
SCL = {2, 4, 6, 7, 9, 11, 1}
D = S.drumkit(); LY = Lyrics(S); RNG = _r.Random(8808)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_bass
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, **k}
GL = [S.track(f"Lギター（かき鳴らし）{i + 1}弦め", "guitar", **C39(0.12, -0.55)) for i in range(6)]
GR = [S.track(f"Rギター（つまびく分散和音）{i + 1}弦め", "guitar", **C39(0.11, 0.55)) for i in range(6)]
LG = S.track("リードギター（旋律・主役）", "leadGuitar", patch="cleanGuitar", amp="crystal", chorus=0, volume=0.18, mono=True, pan=0.06, reverb=0.26, noScoop=True, humanPitch=0,
             fx=[{"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.22}])
SAW = [S.track(f"3・3・2 で凹むスーパーソウ{i + 1}", "lead", patch="kfbSupersaw", volume=0.018, pan=0.0, reverb=0.14, duck=0.62, fx=rack_supersaw(180, 4200)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.4)
FMB = S.track("FMのベース（中域・旋律もひく）", "bass", patch="kfbFmBass", volume=0.036, pan=0, duck=0.35, fx=rack_bass() + [LP(2400)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.036, 0.1, 0.32), FXT("効果音2（ページ・きらめき・ぴょん）", 0.034, -0.12, 0.3)])
CH = {}
_lgbar = LG.bar
def _lgclip(b, s):                                         # リードギターの出る音（E6 まで）に収める: E6 より上はオクターブ下げる
    out = []
    for t in s.split():
        if t.startswith("R"): out.append(t); continue
        q = t.split(":"); m = midi(q[0]); out.append(":".join([N(m - 12 if m > 88 else m)] + q[1:]))
    _lgbar(b, " ".join(out))
LG.bar = _lgclip

def lr(b, lo=26): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
P332 = ["x-----x-----x---", "x-----x-----x-x-", "x-----x---..x---", "x---..x-----x---"]   # 3・3・2 で凹む
def saw(b, pat=None, k=0, lo=60): pump_chords(S, SAW, b, pat or P332[k % 4], lo)
STR = ["x---x-x-..x-x-x-", "x-x-..x-x-x-..x-", "x---..x---x-x---", "x-x-x-x-..x-x-x-"]
def strum(b, k=0, pat=None): gtr_strum(GL, S, b, pat or STR[k % 4], S.chords[b], RNG, drive=False, lag_ms=9)
PICK = ["0 2 4 3 5 4 3 2", "0 3 2 4 3 5 4 2", "0 2 3 5 4 3 2 1", "0 4 2 5 3 4 2 3"]
def pick(b, k=0, step=0.5, strings=6):                     # 指でつまびく（strings を減らすと、弦が1本ずつ減っていく）
    v = gtr_shape(S.chords[b])[:strings]; idx = [int(x) for x in PICK[k % 4].split()]; n = int(4 / step); t0 = S.bar_beat(b)
    for q in range(n):
        j = idx[q % len(idx)] % len(v); GR[j].at(t0 + q * step, f"{N(v[j])}:{step * 2:g}")
BP = [("x-----x-----x---", [0, 12, 7]), ("x-----x---..x-x-", [0, 7, 12, 10]), ("x-----x-----x-..", [0, 12, 0]), ("x---..x-----x---", [0, 10, 12])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x-----------x---", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, grid(p_, f))
def gpiro(b, at=2.0, k=0, n=7):                             # ギターで弾くピロピロピロピーン（16分でかけ上がって、最後をのばす）
    ts = tones(b, 69, 93); st = k % max(1, len(ts) - n); seq = ts[st:st + n]
    LG.bar(b, (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:0.25" for m in seq[:-1]) + f" {N(seq[-1])}:{4 - at - 0.25 * (len(seq) - 1):g}")

# ---- 交換日記: ギターが1小節書く → 声の「ね」が1小節返事を書く ----
THEME = ["D6:0.75 E6:0.25 F#6:0.5 A5:0.5 R:0.5 B5:0.5 A5:1", "A5:0.5 C#6:0.5 E6:0.75 F#6:0.25 E6:1 R:1",
         "F#6:0.75 E6:0.25 D6:0.5 B5:0.5 R:0.5 C#6:0.5 E6:1", "D6:2.5 R:1.5"]
LAST = {}                                                  # ギターが最後に弾いた音（声の返事はそこから始まる）
ANS = [("R:1 {0}:0.25:ね R:0.25 {1}:0.25:ね R:0.25 {2}:1:ね R:1", (0, -1, -2)), ("R:0.5 {0}:0.5:ね {1}:0.5:ね {2}:0.5:ね R:0.5 {3}:1:ね R:0.5", (0, 1, 2, 1)),
       ("R:1.5 {0}:0.25:ね {0}:0.25:ね {1}:1:ね R:1", (0, 2)), ("R:1 {0}:0.5:ね {1}:0.5:ね {2}:1.5:ね R:0.5", (0, -1, 0))]
def last_note(s): ns = [t.split(":")[0] for t in s.split() if not t.startswith("R")]; return midi(ns[-1]) if ns else 81
def write(b, s): LG.bar(b, s); LAST["m"] = last_note(s)
def answer(b, k):                                          # 声の返事: ギターの最後の音（から1オクターブ下）に近い和音の音から、段で動く
    ts = tones(b, 64, 81); m0 = LAST.get("m", 76) - 12; z = min(range(len(ts)), key=lambda j: abs(ts[j] - m0))
    fmt, st = ANS[k % 4]; CH[b] = fmt.format(*[N(ts[max(0, min(len(ts) - 1, z + d))]) for d in st])
def ph(b, pat, steps, lo=69, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    write(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 93)))
ST = {
 "たたみ": [("x.x.x-......x-..", "0 1 2 4"), ("x.x.x-..x.x.x---", "2 1 0 1 2 3")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x.x.x.x.x---x---", "0 0 0 0 4 3")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x.x.x.x.x-------", "5 4 3 2 1")],
 "2小節": [("x...x.x.x.......", "0 1 2 3"), ("x.x.x---x-------", "4 3 2 3")],
 "休み": [("....x.x.x.x-----", "0 1 2 4"), ("....x.x.x-------", "3 2 1")],
 "跳ぶ": [("x.x.....x-x-x---", "-3 -2 3 2 1"), ("....x.x.x.x-----", "0 1 2 4")],
 "食う": [("x---x.x.x-----..", "2 1 0 1"), ("x.x.x-------..x-", "2 1 0 2")],
}
def diary(b, i, kind=None, off=0):                        # 偶数の小節はギター、奇数の小節は声の返事
    if i % 2 == 0:
        if kind is None: write(b, THEME[(i // 2) % 4])
        else: pat, st = ST[kind][(i // 2) % len(ST[kind])]; ph(b, pat, st, 69, off)
    else: answer(b, i // 2)

TRES = [dict(k="x.....x.....x...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="x.....x.....x.x.", s="....X.......X..o", h="x.xxx.x.x.xxx.x."),
        dict(k="x.....x...x.x...", s="....X..o....X...", h="x.x.x.xxx.x.x.x."), dict(k="x..x..x.....x...", s="....X.......X.o.", h="x.x.x.x.x.x.xxx.")]
POGO = [dict(k="x...x...x...x...", s="....X.......X...", h="..x...x...x...x."), dict(k="x...x...x...x.x.", s="....X.......X..o", h="..x...x...x.x.x.")]
def tres(b, k, cr=False): G_ = TRES[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def pogo(b, k, cr=False): G_ = POGO[k % 2]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "机の中":                                       # 始まり: ベースだけ（FMのベースが小さな旋律をひく）
        FMB.bar(b, ("D3:0.75 F#3:0.25 A3:0.5 B3:0.5 R:0.5 A3:0.5 F#3:1", "B2:0.75 D3:0.25 F#3:0.5 A3:1 R:0.5 C#4:0.5 D4:0.5")[i])
        if i == 1: FXB.add(b, 3, "up", 1)
    elif n in ("最初のページ", "書きたいこと"):              # サビ: 交換日記（ギター1小節 ↔ 声1小節）
        tres(b, i, cr=i % 4 == 0); bass(b); saw(b, k=i); strum(b, i); pick(b, i) if n == "書きたいこと" else None
        diary(b, i, None if i < 8 else ("たたみ" if n == "最初のページ" else "連打"), off=2)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "glitch", 1)
    elif n in ("ペンを取る", "どきどき"):                    # 立ち上げ: スネアが詰まる、かき鳴らしが細かくなる
        bass(b); saw(b, "x.x.x.x.x.x.x.x." if i >= L // 2 else "x---x---x---x---"); snare_build(D, b, min(3, i * 4 // L))
        strum(b, pat="x-x-x-x-x-x-x-x-" if i < L - 1 else "x-x-x-x-x-x-....")
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if last: FXB.add(b, 3, "riser", 1)
    elif n in ("ね、きいて", "ね、きいて2"):                 # フック: 声の「ね」が主役。ギターはピロピロで飾る
        tres(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, "x-----x-----x-x-"); pick(b, i, 0.25, 5)
        ts = tones(b, 69, 81); CH[b] = (stutter_chop(N(ts[-1]), "ね", 4, 0.25, (N(ts[-3]), 1.0, "ね")) + " R:2") if i % 2 == 0 else f"R:2 {N(ts[-2])}:0.5:ね {N(ts[-1])}:1.5:ね"
        if i % 2 == 1: gpiro(b, 0.0, i, 6)
        if last: break_crumble(D, b, i)
    elif n in ("きのうのこと", "返事を待つ", "めくる", "最後のページ"):   # A: たてノリ、つまびき、リードギターが1人で書く
        pogo(b, i, cr=i == 0); bass(b); pick(b, i)
        line_kind = {"きのうのこと": "2小節", "返事を待つ": "休み", "めくる": "跳ぶ", "最後のページ": "食う"}[n]
        pat, st = ST[line_kind][i % 2]; ph(b, pat, st, 69, 1)
        saw(b, "x---------------", lo=58) if i % 2 == 0 else None
        if n == "返事を待つ" and i % 2 == 1: FXB.add(b, 3, "kira", 1)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("ないしょの話", "ないしょの話2"):              # サビ（別の和音）: 交換日記の続き。和音が半音ずつ下がる
        tres(b, i + 2, cr=i % 4 == 0); bass(b); saw(b, k=i + 1); strum(b, i + 1)
        diary(b, i, "下りる" if n == "ないしょの話" else "休み", off=2)
        if last: break_crumble(D, b, i)
    elif n == "ゆっくり読む":                                 # サビ（半分）: 半分の速さ、かき鳴らしはゆっくり、交換日記はギター2小節 ↔ 声2小節
        kfb_half(D, b, i, cr=i % 8 == 0); bass(b, long=i % 4 < 2); saw(b, "x---------------", lo=58); strum(b, pat="x-------x---..x-")
        if (i // 2) % 2 == 0: pat, st = ST["2小節"][i % 2]; ph(b, pat, st, 69, 1)
        else: answer(b, i)
    elif n == "ギターのソロ":                                 # ソロ: リードギターが細かく。最後はピロピロ
        tres(b, i, cr=i % 4 == 0); bass(b); saw(b, k=i); strum(b, i)
        if i % 4 == 3: gpiro(b, 1.0, i, 8)
        else:
            ts = tones(b, 69, 93); j = (i * 2) % max(1, len(ts) - 6)
            write(b, " ".join(f"{N(ts[j + (0, 1, 2, 1, 3, 2, 4, 3)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 5])}:1.5 R:0.5")
        if last: break_crumble(D, b, i)
    elif n == "交代のソロ":                                   # ソロ: ギターと声が2拍ずつ交代
        tres(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, k=i); pick(b, i, 0.25)
        ts = tones(b, 69, 88); j = i % max(1, len(ts) - 4)
        LG.bar(b, " ".join(f"{N(ts[j + q])}:0.25" for q in (0, 2, 1, 3, 2, 4)) + f" {N(ts[j + 3])}:0.5 R:2")
        CH[b] = "R:2 " + " ".join(f"{N(ts[j + q] - 12)}:0.25:ね" for q in (4, 3, 2)) + f" {N(ts[j + 1] - 12)}:1.25:ね"
        if last: break_crumble(D, b, i); FXB.add(b, 2, "up", 2)
    elif n in ("返事がきた", "返事がきた2"):                  # ドロップ: 旋律なし。凹む和音、かき鳴らし、声の「ね」の連打
        tres(b, i, cr=i % 4 == 0); bass(b); saw(b, "x.xx.x.xx.xx.x.x" if n == "返事がきた2" else "x-----x-----x-x-"); strum(b, i + 2)
        ts = tones(b, 69, 81)
        CH[b] = (stutter_chop(N(ts[-1]), "ね", 4, 0.25, (N(ts[-2]), 1.0, "ね")) + " R:2") if i % 2 == 0 else f"R:2.5 {N(ts[-3])}:0.25:ね R:0.25 {N(ts[-1])}:1:ね"
        if i % 2 == 1: gpiro(b, 0.0, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: break_crumble(D, b, i)
    elif n == "日記を閉じる":                                 # B → 終わり: ドラムとシンセが抜け、つまびきの弦が1本ずつ減って、最後の1音
        if i < 6:
            pogo(b, i, cr=i == 0); bass(b); pick(b, i); pat, st = ST["2小節"][i % 2]; ph(b, pat, st, 69, 0)
            saw(b, "x---------------", lo=58) if i < 4 else None
        elif i < L - 1:
            pick(b, i, 0.5, max(2, 6 - (i - 6))); bass(b, long=True) if i < 8 else None
            if i == 6: FXB.add(b, 0, "kira", 1)
            if i == 8: answer(b, 1)
        else:
            GR[0].bar(b, f"{N(gtr_shape(S.chords[b])[0] + 24)}:4"); FXB.add(b, 2, "pyon", 0.5)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（155・ニ長調・約4分25秒）。二人だけの交換日記の物語。"
          "クリーンのL・R・リードギター（39 crystal・コーラスなし）、3・3・2 で凹むスーパーソウ、声の「ね」。サビでギターと声が1小節ずつ交代で旋律を書く。"
          "ベースだけで始まり、最後はギターのつまびきが1本ずつ減って閉じる。形はくじ（種 6806）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"机の中": 3.0, "最初のページ": 1.5, "ペンを取る": 1.5, "書きたいこと": 1.5, "ね、きいて": 1.5, "きのうのこと": 1.5, "ないしょの話": 1.5,
                                         "ゆっくり読む": 2.0, "ギターのソロ": 1.5, "ね、きいて2": 1.5, "返事を待つ": 1.5, "返事がきた": 1.5, "めくる": 1.5, "どきどき": 1.5,
                                         "返事がきた2": 1.5, "ないしょの話2": 1.5, "交代のソロ": 1.5, "最後のページ": 1.5, "日記を閉じる": 2.0},
     swing=0.0, feel="tight", human=0.32)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.14)
import json as _j
js = _j.load(open(sys.argv[1])); gtr_velocity(js, "ギター（かき鳴らし）"); _j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
