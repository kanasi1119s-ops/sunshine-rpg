# CC 03「シャボン玉の通学路」（決まりから作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass。150・ホ長調。約4分25秒。
# 2026-12-02 人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。色々足りてないと感じた。」→ docs/sound/cutecore-rules.md の決まりから作った。
# 芯（決まりの1〜6）:
#   1 かわいい × 過激: 泡がはじけるたびに、つぶれた（ビットクラッシュの）スネアがはじける。遅刻寸前の2小節は、ブレイクコアの爆発。
#   2 KFB のドロップ: 半分の速さ・7th/9th のスーパーソウ・浅いポンプ・ドロップの1拍前は全員休み。
#   3 動く和音: 和音が変わる所で、スーパーソウが下からしゃくって入る（ピッチが曲がって入る）。
#   4 声のチョップが旋律の相手: フックで、リードが2拍よびかけ → 声の「ぷ」が2拍こたえる。
#   5 甘い旋律: サビは短い節の順次進行。Fm7・Em9 で半音ずつ下がる所を、同じ形の節で追いかける。
#   6 この曲だけ: 「泡がはじける」＝ 和音が半拍止まり、すき間で「ぽっ」と泡と声の「ぷ」。止まる位置は小節ごとにずれる。
# リード: 矩形波のリード（人間「03のリードの音を変えよう」で選んだ音）。
# 形: くじ（form_dice.py --skeleton 9008 262 150 --min-chorus 2）。静かな場面が5つ（52小節）で KFB のドロップが1つしかなかったので、
#   合わない所を引き直した（静かな場面を短くして、立ち上げ→ドロップ1、ブレイクコア2小節→ドロップ2 を入れた）。
#   始まり＝歌なしのフックを全員で（4小節を前に足した）／終わり＝旋律の最後の音で、後奏なしに終わる。
#   ノリ: 主は前のめりの8ビート（drive）、サビとドロップは KFB の半分の速さ、静かな場面はブレイクビーツを弱く。
# 物語: 登校中にシャボン玉を見つけて追いかけ、遅刻ぎりぎりで校門にすべりこむ。
from cc3_lib import *
VOCAL = False

S = Song("99", "shabon", "シャボン玉の通学路（仮）", "Bubble Route to School", 150, 4, "E", "major", "キュートコア × Kawaii future bass（インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.08"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
HOOK = ["C#m9", "Amaj9", "F#m9", "B7sus4"]
SABI = ["Amaj9", "B6", "G#m7", "C#m9", "F#m9", "Fm7", "Em9", "B7sus4"]                 # Ⅱm → ♭Ⅱm → Ⅰm → Ⅴ（KFB の半音下り）
OTHER = ["Amaj9", "Am6", "G#m7", "C#7", "F#m9", "Fm7", "Emaj9", "E7"]                  # Ⅳ → Ⅳm、C#7（Ⅵ7）
A = ["Emaj9", "G#m7", "Amaj7#11", "B6"]; NEW = ["F#m9", "G#m7", "Amaj9", "Bsus4", "Cmaj7", "B7sus4"]; QUIET = ["C#m9", "Amaj9", "Bsus4", "G#m7"]
BUILD = ["F#m9", "G#m7", "Amaj9", "B7sus4"]
scene("泡のフック", 4, "intro", HOOK)               # 0 始まり: フックを全員で
scene("家を出る", 12, "verse", NEW)                 # 1 新しい歌 まん中から
scene("早口", 4, "verse", A)                        # 2 早口 食って入る
scene("泡のフック2", 4, "interlude", HOOK)          # 3 フック
scene("ひと息", 8, "break", QUIET)                  # 4 静か 食って入る
scene("追いかける", 4, "pre", BUILD)                # 5 立ち上げ（足した）
scene("はじける", 8, "drop", HOOK)                  # 6 ドロップ1（足した）
scene("ゆっくり浮かぶ", 8, "chorus", SABI)          # 7 サビ（半分）2小節の句
scene("泡のフック3", 8, "interlude", HOOK)          # 8 フック
scene("公園のベンチ", 8, "break", QUIET)            # 9 静か 休みからのばす
scene("ふわふわ", 8, "chorus", SABI)                # 10 サビ（半分）下りてくる
scene("信号", 6, "break", QUIET)                    # 11 静か 食って入る
scene("にせ", 8, "pre", ["F#m9", "G#m7", "Amaj9", "B6", "Cmaj7", "Cmaj7", "B7sus4", "B7sus4"])   # 12 にせの立ち上げ
scene("早口2", 10, "verse", A)                      # 13 早口 休みからのばす
scene("シャボン玉", 12, "chorus", SABI)             # 14 サビ 連打→跳ぶ
scene("曲がり角", 10, "verse", A)                   # 15 A たたみかけ
scene("坂の下", 8, "break", QUIET)                  # 16 静か 休みからのばす
scene("時計を見る", 6, "pre", BUILD[:2] + BUILD)    # 17 立ち上げ（足した）
scene("遅刻寸前", 2, "break", ["B7sus4", "B7sus4"]) # 18 ブレイクコアの爆発（足した）
scene("走る", 8, "verse", A)                        # 19 早口 4小節のばす
scene("校門が見える", 10, "drop", HOOK)             # 20 ドロップ2（対旋律つき）
scene("虹色", 10, "chorus", OTHER + ["Amaj9", "B7sus4"])   # 21 サビ（別の和音）2小節の句
scene("すべりこみ", 8, "break", QUIET[:3] + ["Amaj9", "B7sus4", "B7sus4", "Emaj9", "Emaj9"])   # 22 静か 低い→跳ぶ → 旋律の最後の音で終わる
SCL = {4, 6, 8, 9, 11, 1, 3}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
LEAD = S.track("矩形波のリード（旋律・主役）", "lead", patch="kfbSquareLead", volume=0.062, mono=True, pan=0.04, reverb=0.22, fx=[LP(4800), {"type": "delay", "beats": 0.75, "mix": 0.14, "feedback": 0.22}])
PIRO = S.track("ピロピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.04, mono=True, pan=-0.22, reverb=0.18, fx=rack_pluck(0.75) + [LP(5600)])
BELL = S.track("鉄琴（泡のきらめき・ドロップ2の対旋律）", "lead", patch="kfbGlocken", volume=0.034, mono=True, pan=0.3, reverb=0.3, fx=[LP(5400), {"type": "delay", "beats": 0.5, "mix": 0.16, "feedback": 0.24}])
SAW = [S.track(f"しゃくって入るスーパーソウ{i + 1}", "lead", patch="kfbSupersaw", volume=0.022, pan=0.0, reverb=0.12, duck=DUCK, fx=rack_supersaw(180, 4400)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.036, pan=0, duck=0.3, fx=rack_bass() + [LP(2400)])
CK, CS = crush_tracks(S)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.3), FXT("効果音2（泡・きゅっ・きらめき・グリッチ）", 0.04, -0.12, 0.24)])
CH = {}

def lr(b, lo=28): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def chg(b): return b == 0 or S.chords[b] != S.chords[b - 1]
def saw(b, pat="x-------x-------", lo=60): scoop_chords(S, SAW, b, pat, lo, scoop=chg(b))
POP = [("x---x---x-..x---", 2.5), ("x---x-..x---x---", 1.5), ("x-..x---x---x---", 0.5), ("x---x---x---x-..", 3.5)]   # 泡がはじける: 半拍止まる位置が小節ごとにずれる
def pop(b, k):                                            # 和音が半拍止まり、すき間で泡・つぶれたスネア・声の「ぷ」
    pat, at = POP[k % 4]; saw(b, pat); FXB.add(b, at, "awa", 0.5); pop_hit(CS, b, at)
    CH[b] = f"R:{at:g} {N(tones(b, 72, 84)[-1])}:0.25:ぷ" + (f" R:{4 - at - 0.25:g}" if 4 - at - 0.25 > 1e-6 else "")
BP = [("x-----x---x-x---", [0, 12, 7, 10]), ("x-..x-----x---x-", [0, 7, 12, 5]), ("x-----x-x-----x-", [0, 12, 7, 0]), ("x---..x---x-..x-", [0, 12, 7, 5])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x-------x-------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, grid(p_, f))

THEME = ["C#6:0.5 E6:0.5 R:0.25 B5:0.25 A5:0.5 G#5:1/ R:0.5 E5:0.5", "F#5:0.5 G#5:0.5 B5:0.5 D#6:1 R:0.5 C#6:0.5 B5:0.5",
         "D#6:0.75 B5:0.25 R:0.5 G#5:0.5 F#5:0.5 G#5:0.5 B5:1", "C#6:2/ R:0.5 D#6:0.25 E6:0.25 G#6:1",
         "A5:0.5 C#6:0.5 R:0.25 E6:0.25 F#6:0.5 E6:1 R:0.5 C#6:0.5", "G#5:0.5 C6:0.5 R:0.25 D#6:0.25 F6:0.5 D#6:1 R:0.5 C6:0.5",
         "G5:0.5 B5:0.5 R:0.25 D6:0.25 F#6:0.5 E6:1 R:0.5 B5:0.5", "F#5:1.5 A5:0.5 B5:1 R:1"]
def theme(b, k): LEAD.bar(b, THEME[k % 8])
def ph(b, pat, steps, lo=67, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or LEAD).bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91)))
ST = {
 "まん中": [("........x.x.x---", "0 1 2"), ("x-------x.x.x---", "3 2 1 2"), ("........x.x.x---", "1 2 4"), ("x-----------....", "3")],
 "食う": [("x---x...x.x.x---", "2 1 0 1 2"), ("--..x.x.x-------", "2 1 0"), ("x---x...x.x.x---", "3 2 1 2 4"), ("--..x-----------", "3")],
 "2小節": [("x...x.x.x.......", "0 1 2 3"), ("x.x.x---x-------", "4 3 2 3")],
 "休み": [("....x.x.x.x-----", "0 1 2 4"), ("....x.x.x-------", "3 2 1"), ("....x.x.x.x-----", "1 2 3 5"), ("....x-----------", "4")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x---x---", "5 4 3 2 1 0"), ("x-------x-......", "1 0")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x...x...", "3 2 1")],
 "たたみ": [("x.x.x-......x-..", "0 1 2 4"), ("x.x.x-..x.x.x---", "2 1 0 1 2 3")],
 "長い": [("x.x.x-----------", "0 1 2"), ("x---------------", "2"), ("....x.x.x-------", "3 2 4"), ("x-----------....", "3")],
 "跳ぶ": [("x.x.....x-x-x---", "-3 -2 3 2 1"), ("..x.x...x-------", "0 1 3"), ("x.x.....x-x-x---", "-2 -1 4 3 2"), ("x-------....x...", "2 1")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off, tr)
def call(b, i):                                          # よびかけ（リード2拍）→ こたえ（声の「ぷ」2拍）
    ts = tones(b, 71, 88); j = i % max(1, len(ts) - 3)
    LEAD.bar(b, f"{N(ts[j + 2])}:0.5 {N(ts[j + 1])}:0.25 {N(ts[j])}:0.25 {N(ts[j + 3])}:1 R:2")
    vs = tones(b, 64, 79); CH[b] = f"R:2 {N(vs[-1])}:0.25:ぷ {N(vs[-2])}:0.25:ぷ R:0.25 {N(vs[-3])}:0.25:ぷ {N(vs[-1])}:1:ぷ"

DRV = [dict(k="x.....x.x.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="x.......x.x.....", s="....X.......X..o", h="x.x.x.x.x.x.xxx."),
       dict(k="x.....x...x.x...", s="....X..o....X...", h="x.x.x.x.x.x.x.x."), dict(k="x.x.....x.......", s="....X.......X.o.", h="x.x.x.xxx.x.x.x.")]
def drv(b, k, cr=False): G_ = DRV[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def brk_soft(b, k, cr=False):
    put_bar(D, b, {"k": ("x.........x.....", "x.....x...x.....")[k % 2], "s": ("....o.......o...", "....o..o....o...")[k % 2], "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def fill(b, k):                                          # 8小節の区切りのフィル（後ろ1拍をタムかスネアで）
    D.T[b] = D.T[b][:12] + ("xxxx", "x.xx", "..xx")[k % 3] if hasattr(D, "T") else None

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in ("泡のフック", "泡のフック2", "泡のフック3"):       # フック: 半分の速さ、泡がはじける和音、リード↔声のよびかけとこたえ
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b); pop(b, i); call(b, i)
        if i % 4 == 3: pirorin(PIRO, S, b, at=2.0, n=6, k=i)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "glitch", 1)
    elif n in ("家を出る", "早口", "早口2", "曲がり角", "走る"):  # 新しい歌・早口・A: 前のめりの8ビート
        drv(b, i, cr=i % 8 == 0); bass(b)
        kd = {"家を出る": "まん中", "早口": "食う", "早口2": "休み", "曲がり角": "たたみ", "走る": "長い"}[n]; line(b, kd, i, off=0)
        saw(b, "x-------........", 58) if i % 2 == 0 else None
        if i % 4 == 3: BELL.bar(b, "R:3 " + " ".join(f"{N(m)}:0.25" for m in tones(b, 84, 96)[-4:][::-1]))
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("ひと息", "公園のベンチ", "信号", "坂の下"):    # 静か: ブレイクビーツを弱く、ベースはのばす、泡がときどき
        brk_soft(b, i, cr=i == 0); bass(b, long=True); saw(b, "x---------------", 56)
        kd = {"ひと息": "食う", "公園のベンチ": "休み", "信号": "食う", "坂の下": "休み"}[n]; line(b, kd, i, off=-1)
        if i % 3 == 2: FXB.add(b, 2.5, "awa", 0.5); CH[b] = "R:2.75 " + f"{N(tones(b, 72, 84)[-1])}:0.25:ぷ R:1"
        if last: FXB.add(b, 0, "up", 4)
    elif n in ("追いかける", "時計を見る"):                    # 立ち上げ: スネアが詰まる。最後の1拍は全員休み
        bass(b) if i < L - 1 else SUB.bar(b, grid("x-----------....", lambda q: lr(b)))
        saw(b, "x.x.x.x.x.x.x.x." if i >= L // 2 else "x---x---x---x---"); snare_build(D, b, min(3, i * 4 // L))
        if i == L - 2: FXB.add(b, 0, "up", 8)
        if last: pirorin(PIRO, S, b, at=0.0, k=i); [t.bar(b, grid("x.x.x.x.x.x.....", lambda q, t=t: wide9(S.chords[b], 60, 5)[SAW.index(t)])) for t in SAW]
    elif n in ("はじける", "校門が見える"):                    # ドロップ: 半分の速さ、しゃくって入る和音、声の「ぷ」の連打。ドロップ2は鉄琴の対旋律
        kfb_half(D, b, i + 1, cr=i % 4 == 0); bass(b); saw(b, "x-------x-..x---" if i % 2 else "x-------x-------")
        ts = tones(b, 67, 79); CH[b] = (stutter_chop(N(ts[-1]), "ぷ", 4, 0.25, (N(ts[-3]), 1.0, "ぷ")) + " R:2") if i % 2 == 0 else f"R:2 {N(ts[-2])}:0.25:ぷ R:0.25 {N(ts[-1])}:0.25:ぷ {N(ts[0])}:1.25:ぷ"
        if i % 2 == 1: pirorin(PIRO, S, b, at=0.0, k=i)
        if n == "校門が見える": ph(b, ("x.x.x---x.x.x---", "x---x.x.x-------")[i % 2], ("4 3 2 3 4 6", "5 4 3 2")[i % 2], 79, 0, BELL)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i % 4 == 3: pop_hit(CS, b, 3.5)
        if last: break_crumble(D, b, i)
    elif n in ("ゆっくり浮かぶ", "ふわふわ"):                  # サビ（半分）: ドラムは頭だけ、和音はのばす、芯の旋律
        put_bar(D, b, {"k": "x...............", "s": "........X.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); saw(b, "x---------------", 58)
        theme(b, i) if n == "ゆっくり浮かぶ" else line(b, "下りる", i, off=2)
        if i % 4 == 3: FXB.add(b, 3, "kira", 1)
    elif n == "にせ":                                         # にせの立ち上げ: 上がって → テープストップで静かな所へ
        bass(b); (saw(b, "x.x.x.x.x.x.x.x."), snare_build(D, b, min(3, i * 4 // L))) if i < L - 2 else saw(b, "x---------------", 58)
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if i == L - 2: stop_bar(LEAD, "E6", b, 0.0, 2.0, 12); FXB.add(b, 0, "down", 4)
    elif n == "シャボン玉":                                    # サビ: 半分の速さ＋泡、芯の旋律（Fm7・Em9 で半音ずつ下がる所を同じ形の節で追う）
        kfb_half(D, b, i + 2, cr=i % 4 == 0); bass(b); pop(b, i) if i % 2 == 0 else saw(b, "x-------x-..x---")
        theme(b, i) if i < 8 else line(b, "連打", i, off=2)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: break_crumble(D, b, i)
    elif n == "遅刻寸前":                                      # かわいい × 過激: ブレイクコアの爆発（つぶれたドラム・グリッチ・声の連打）→ ドロップ2の前の1拍は全員休み
        burst(CK, CS, D, b, i); bass(b)
        glitch_bar(LEAD, "B5", b) if i == 0 else LEAD.bar(b, "B5:0.25 B5:0.25 B5:0.125 B5:0.125 B5:0.125 B5:0.125 R:3")
        CH[b] = stutter_chop("B5", "ぷ", 8, 0.125, None) + " R:3" if i == 0 else "R:4"
        FXB.add(b, 0, "glitch", 1) if i == 0 else FXB.add(b, 0, "up", 3)
        if i == 1: CK.bar(b, lane16("xxxxxxxxxxxx....")); CS.bar(b, lane16("x.x.xxxxxxxx...."))
    elif n == "虹色":                                          # サビ（別の和音）: Ⅳ → Ⅳm。2小節の句。泡は2小節に1回
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b); pop(b, i) if i % 2 == 1 else saw(b, "x-------x-------"); line(b, "2小節", i, off=2)
        if last: break_crumble(D, b, i); FXB.add(b, 2, "up", 2)
    elif n == "すべりこみ":                                    # 終わり: 静か → 低い→跳ぶ → 旋律の最後の音で、後奏なしに終わる
        if i < L - 2: brk_soft(b, i, cr=i == 0); bass(b, long=True); saw(b, "x---------------", 56); line(b, "跳ぶ", i, off=0)
        elif i == L - 2: brk_soft(b, i); bass(b, long=True); LEAD.bar(b, "B5:0.5 C#6:0.5 E6:0.5 G#6:0.5 F#6:1 B5:1"); CH[b] = "R:3.5 B4:0.25:ぷ R:0.25"
        else:
            LEAD.bar(b, "E6:1 R:3"); SUB.bar(b, f"{N(lr(b))}:1 R:3"); put_bar(D, b, {"k": "x...............", "s": "................", "h": "................", "t": "." * 16, "c": "c" + "." * 15})
            for t, m in zip(SAW, wide9("Emaj9", 60, 5)): t.bar(b, f"{N(m)}:1 R:3")
            FXB.add(b, 0, "awa", 0.5); pop_hit(CS, b, 0.0)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（150・ホ長調・約4分25秒）。登校中にシャボン玉を追いかけ、遅刻ぎりぎりで校門にすべりこむ物語。"
          "矩形波のリードの旋律、しゃくって入るスーパーソウ（浅いポンプ）、声の「ぷ」がリードにこたえる。和音が半拍止まって泡がはじけ、そのたびにつぶれたスネアもはじける。"
          "遅刻寸前の2小節はブレイクコアの爆発。フックを全員で始まり、旋律の最後の音で終わる。形はくじ（種 9008）を、決まりに合わせて引き直した")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"泡のフック": 1.5, "家を出る": 1.5, "早口": 1.5, "泡のフック2": 1.5, "ひと息": 2.3, "追いかける": 1.5, "はじける": 1.5, "ゆっくり浮かぶ": 2.0,
                                         "泡のフック3": 1.5, "公園のベンチ": 2.3, "ふわふわ": 2.0, "信号": 2.3, "にせ": 1.5, "早口2": 1.5, "シャボン玉": 1.5, "曲がり角": 1.5,
                                         "坂の下": 2.3, "時計を見る": 1.5, "遅刻寸前": 1.5, "走る": 1.5, "校門が見える": 1.5, "虹色": 1.5, "すべりこみ": 2.0},
     swing=0.0, feel="pushed", human=0.32)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.14)
from cc_fix import fix as _fix; _fix(sys.argv[1])
