# CC 03「シャボン玉の通学路」（3回め・下書きの音が土台・仮）— インスト（声なし）。キュートコア × Kawaii future bass。128・ホ長調。約4分22秒。
# 2026-12-02 人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」。土台は cc4_lib.py（SC01「下書きのまま」の音と鳴らし方）。
# 主役: まるい音のシンセ（下書きの主旋律の音）。その曲だけの音: 泡（矩形波の点滅＝はじける泡、効果音の泡）。
# 声は入れない（人間「ボカロは入れないで」）。こたえる役は DX の電子ピアノの短い音（ANS）。
# 芯: かわいい × 過激＝ 泡がはじけるたびに、つぶれたスネア。遅刻寸前の2小節はブレイクコアの爆発。
#     KFB のドロップ＝ 半分の速さ、DX の電子ピアノの16分の切り和音＋下にうすいスーパーソウ、浅いポンプ、ドロップ前の1拍休み。
#     こたえる音＝ DX の電子ピアノの短い音が、まるいシンセにこたえる（声は入れない）。フックは KFB の半音下り（F#m9 → Fm7 → Em9 → B7sus4）。
# 形: くじ（form_dice.py --skeleton 10301 262 128 --min-chorus 2）。立ち上げの最後2小節をブレイクコアの爆発に、最後のフックをドロップにした。
#   始まり＝点滅（泡）のソロ（4小節を前に足した）／終わり＝泡が全部はじけて、最後の1音で止まる（くじは「楽器が抜けて1つ」）。
# 物語: 登校中にシャボン玉を見つけて追いかけ、遅刻ぎりぎりで校門にすべりこむ。
from cc4_lib import *
VOCAL = False

S = Song("99", "shabon", "シャボン玉の通学路（仮）", "Bubble Route to School", 128, 4, "E", "major", "キュートコア × Kawaii future bass（下書きの音・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.24; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Amaj9", "G#7", "C#m9", "E7", "Amaj9", "Am6", "G#m7", "C#7"]
HOOK = ["F#m9", "Fm7", "Em9", "B7sus4"]                                                # KFB の半音下り
A = ["Emaj9", "C#m9", "Amaj7#11", "B6"]; B = ["C#m9", "G#m7", "Amaj9", "F#m9", "Cmaj7", "B7sus4"]; NEW = ["F#m9", "G#m7", "Amaj9", "Bsus4", "Cmaj7", "B7sus4"]
QUIET = ["C#m9", "Amaj9", "Bsus4", "G#m7"]; OTHER = ["C#m9", "Cmaj7", "Bm7", "E7", "Amaj9", "Am6", "G#m7", "Gmaj7"]
scene("泡のソロ", 4, "intro", A)                  # 点滅（泡）のソロ
scene("家を出る", 4, "verse", A)                  # 1 A 低い→跳ぶ
scene("虹色", 8, "chorus", OTHER)                 # 2 サビ（別の和音）食って入る
scene("ふーっ", 12, "bridge", B + B)              # 3 B 5小節の句
scene("曲がり角", 10, "verse", A + A + A[:2])     # 4 A 食って入る
scene("泡のフック", 8, "drop", HOOK)              # 5 フック（KFB のドロップの形）
scene("風に乗る", 16, "verse", A)                 # 6 A 2小節の句
scene("ストローのソロ", 6, "solo", HOOK + HOOK[:2])   # 7 ソロ
scene("はじける", 8, "drop", HOOK)                # 8 ドロップ
scene("信号", 6, "verse", A + A[:2])              # 9 A 連打→跳ぶ
scene("公園のベンチ", 10, "break", QUIET + QUIET + QUIET[:2])   # 10 静か 食って入る
scene("見つけた", 8, "verse", NEW + NEW[:2])      # 11 新しい歌 低い→跳ぶ
scene("シャボン玉", 16, "chorus", SABI)           # 12 サビ 下りてくる（芯の旋律）
scene("坂道", 8, "bridge", B + B[:2])             # 13 B 2小節の句
scene("時計を見る", 6, "pre", ["F#m9", "G#m7", "Amaj9", "Bsus4", "B7sus4", "B7sus4"])   # 14 立ち上げ
scene("遅刻寸前", 2, "break", ["B7sus4", "B7sus4"])   # 14 の最後 → ブレイクコアの爆発
scene("すべりこみ", 8, "drop", HOOK[:3] + ["B7sus4", "Emaj9", "Emaj9", "Emaj9", "Emaj9"])   # 15 ドロップ2 → 泡が全部はじけて最後の1音
SCL = {4, 6, 8, 9, 11, 1, 3}
D = S.drumkit(); LY = Lyrics(S)
BS = Base(S, use=("epr", "epl", "cut", "lead", "blink", "pad", "bass", "saw"))
CK, CS = crush_tracks(S, 0.09, 0.085)
ANS = answer_track(S, "こたえる音（DX の電子ピアノの短い音）", "surgeKeysDxEp", 0.055, -0.2, 0.22, [LP(5600), DL(0.5, 0.16, 0.24)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.045, 0.1, 0.3), FXT("効果音2（泡・きゅっ・きらめき・グリッチ）", 0.04, -0.15, 0.34)])
CH = {}

def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
THEME = ["C#6:0.5 B5:0.25 A5:0.25 E5:0.5 G#5:1 R:0.5 B5:0.5 C#6:0.5", "D#6:0.75 C6:0.25 R:0.5 G#5:0.5 F#5:1 R:0.5 G#5:0.5",
         "E6:0.5 D#6:0.25 C#6:0.25 G#5:0.5 B5:1 R:0.5 C#6:0.5 D#6:0.5", "E6:2 R:0.5 D6:0.25 B5:0.25 G#5:1",
         "A5:0.5 C#6:0.25 E6:0.25 G#6:1 R:0.5 F#6:0.5 E6:1", "C6:0.75 E6:0.25 R:0.5 F#6:0.5 E6:1 R:0.5 C6:0.5",
         "B5:0.5 D#6:0.5 R:0.25 F#6:0.25 D#6:0.5 B5:1 R:0.5 G#5:0.5", "F6:1.5 C#6:0.5 B5:1 G#5:1"]
def theme(b, k): BS.LEAD.bar(b, THEME[k % 8])
def ph(b, pat, steps_, lo=66, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    (tr or BS.LEAD).bar(b, grid(pat, lambda i: max(62, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 90))))
ST = {   # この曲の句（4つ打ちにのる、ぽんぽん跳ねる句）
 "跳ぶ": [("x..x......x.x---", "-3 -1 3 2"), ("..x..x..x-------", "0 1 3"), ("x..x......x.x---", "-2 0 4 3"), ("x-------..x.....", "2 1")],
 "食う": [("x--x..x...x-----", "2 1 0 1"), ("--..x..x.x------", "2 1 0"), ("x--x..x...x-----", "3 2 1 2"), ("--..x-----------", "3")],
 "5小節": [("x..x..x-x-------", "0 1 2 4"), ("..x..x..x-------", "3 2 1"), ("x-------x-------", "1 0"), ("..x..x.xx---x---", "2 3 4 5 4"), ("x-----------....", "3")],
 "2小節": [("x..x..x.........", "0 1 2"), ("x..x.x--x-------", "4 3 2 3")],
 "連打": [("x.x.x.x...x.....", "1 1 1 1 5"), ("x..x..x.x-------", "4 3 2 1"), ("x.x.x.x...x.....", "0 0 0 0 4"), ("x-------x..x....", "3 2")],
 "下りる": [("x..x..x.x.x.x---", "6 5 4 3 2 1 0"), ("x--x..x.x-------", "4 3 2 1"), ("x..x..x.x.x.x---", "5 4 3 2 1 0 -1"), ("x-------x.......", "1 0")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 66, off, tr)
BWALK = (("x-..x-..x-x-..x-", "0 7 0 4 7 6"), ("x-x-..x-x-..x-x-", "0 0 4 2 4 7 6"), ("x-..x-x-..x-x-..", "0 4 6 7 4 2"), ("x---x-..x-x-x-..", "0 7 4 2 a"))   # この曲のベース（4つ打ちにはねる）
def bass(b, k): BS.bass(b, *BWALK[k % 4], SCL)
POP = [("x---x---x-..x---", 2.5), ("x---x-..x---x---", 1.5), ("x-..x---x---x---", 0.5), ("x---x---x---x-..", 3.5)]
def pop(b, k):                                           # 泡がはじける: 切り和音が半拍止まり、すき間で泡・つぶれたスネア・こたえる音
    pat, at = POP[k % 4]; BS.cut(b, pat.replace("-", "."), 70); FXB.add(b, at, "awa", 0.5); pop_hit(CS, b, at)
    CH[b] = f"R:{at:g} {N(tones(b, 72, 84)[-1])}:0.5:ぷ" + (f" R:{4 - at - 0.5:g}" if 4 - at - 0.5 > 1e-6 else "")
def answer(b, i):                                        # こたえる音がまるいシンセにこたえる
    vs = tones(b, 64, 79); CH[b] = (f"R:2.5 {N(vs[-1])}:0.25:ぷ R:0.25 {N(vs[-2])}:0.25:ぷ {N(vs[-1])}:0.75:ぷ" if i % 2 == 0 else f"R:3 {N(vs[-3])}:0.5:ぷ {N(vs[-1])}:0.5:ぷ")
HIGH = 80                                                # 泡の点滅の音（G#5）

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "泡のソロ":                                    # 始まり: 点滅（泡）のソロ → 電子ピアノの重ね音 → ベース
        BS.blink(b, HIGH + (0, 0, 4, 7)[i], i)
        if i >= 1: BS.dyads(b, "x..x..x...x..x..", 64, 84, k=i)
        if i >= 2: BS.lh(b, i); BS.sub(b)
        if i == 3: FXB.add(b, 2, "up", 2); CH[b] = "R:3 E5:0.25:ぷ R:0.25 B5:0.5:ぷ"
    elif n in ("家を出る", "曲がり角", "風に乗る", "信号"):   # A: 4つ打ち、まるいシンセ、左手、うすい重ね音
        dr(D, b, "four", i, crash_=i % 8 == 0, fill="short" if i % 4 == 3 else None); BS.lh(b, i); BS.sub(b, "x-------x-------"); bass(b, i)
        line(b, {"家を出る": "跳ぶ", "曲がり角": "食う", "風に乗る": "2小節", "信号": "連打"}[n], i)
        if i % 2 == 1: BS.dyads(b, "....x.....x..x..", 64, 84, k=i)
        if i % 4 == 2: BS.blink(b, HIGH, i)
        if i % 4 == 3: answer(b, i)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("虹色", "シャボン玉"):                       # サビ: 4つ打ち＋泡がはじける切り和音、まるいシンセの旋律
        dr(D, b, "four", i + 1, crash_=i % 4 == 0, fill="cresc" if last else None); BS.lh(b, i); BS.sub(b, "x-------x-------"); bass(b, i + 1); BS.pad(b, 64) if i % 4 == 0 else None
        pop(b, i) if i % 2 == 0 else BS.cut(b, "x.x...x.x.x...x.", 70)
        if n == "シャボン玉" and i < 8: theme(b, i)
        else: line(b, "食う" if n == "虹色" else "下りる", i, off=2)
        if i % 2 == 1: answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("ふーっ", "坂道"):                           # B: 3・3・2 を弱く、電子ピアノの重ね音が主役になる
        dr(D, b, "tres", i, crash_=i == 0); BS.lh(b, i); BS.sub(b); bass(b, i + 2)
        BS.dyads(b, "x..x..x.x..x..x.", 64, 86, shine=HIGH, k=i); line(b, "5小節" if n == "ふーっ" else "2小節", i, off=1) if i % 2 == 0 else None
        if last: break_crumble(D, b, i); FXB.add(b, 3, "up", 1)
    elif n in ("泡のフック", "はじける", "すべりこみ"):        # ドロップ（KFB）: 半分の速さ、16分の切り和音＋うすいスーパーソウ、泡、こたえる音
        if n == "すべりこみ" and i >= 4:                   # 終わり: 泡が全部はじける → 最後の1音
            if i < L - 1:
                dr(D, b, "half", i); BS.sub(b); BS.blink(b, HIGH + 7 - i, i); FXB.add(b, (i - 4) * 1.0 + 0.5, "awa", 0.5); pop_hit(CS, b, 0.5 + (i - 4))
                BS.LEAD.bar(b, ("B5:1 R:3", "R:1 G#5:1 R:2", "R:2 E6:1 R:1")[i - 4])
            else:
                BS.LEAD.bar(b, "E6:1 R:3"); BS.SUB.bar(b, "E1:1 R:3"); put_bar(D, b, {"k": "X" + NO[1:], "s": NO, "h": NO, "t": NO, "c": "C" + NO[1:]})
                for t, m in zip(BS.CUT, sorted(voice("Emaj9", 70, 3))): t.bar(b, f"{N(m)}:1 R:3")
                FXB.add(b, 0, "awa", 0.5); CH[b] = "R:1.5 B4:0.5:ぷ R:2"
            continue
        dr(D, b, "half", i, crash_=i % 4 == 0, fill="toms" if last else None); BS.sub(b, "X-..X-..X-..X-.."); bass(b, i)
        BS.cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70); BS.saw(b, "x-------x-------"); BS.lh(b, i)
        ts = tones(b, 64, 79)
        CH[b] = f"{N(ts[-1])}:0.25:ぷ R:0.25 {N(ts[-1])}:0.25:ぷ {N(ts[-2])}:0.75:ぷ R:0.5 {N(ts[-3])}:0.5:ぷ R:1.5" if i % 2 == 0 else f"R:1.5 {N(ts[0])}:0.5:ぷ R:0.5 {N(ts[-2])}:0.25:ぷ {N(ts[-1])}:1.25:ぷ"
        if i % 2 == 1: BS.blink(b, HIGH, i)
        if i % 4 == 3: pop_hit(CS, b, 3.5)
        if n == "すべりこみ": BS.dyads(b, "x.xx.x.xx.x.x.xx", 72, 92, k=i)     # ドロップ2: 電子ピアノの対旋律
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
    elif n == "ストローのソロ":                              # ソロ: まるいシンセが細かく → グリッチ
        dr(D, b, "score", i, crash_=i == 0); BS.sub(b, "x-------x-------"); bass(b, i); BS.cut(b, "x.x...x.x.x...x.", 70)
        ts = tones(b, 66, 90); j = (i * 2) % max(1, len(ts) - 6)
        BS.LEAD.bar(b, " ".join(f"{N(ts[j + (0, 1, 2, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 5])}:2") if i < L - 1 else glitch_bar(BS.LEAD, N(ts[j + 4]), b)
        if last: FXB.add(b, 0, "glitch", 1)
    elif n == "公園のベンチ":                              # 静か: やわらかいドラム、パッド、左手、泡がときどき
        dr(D, b, "soft", i, crash_=i == 0); BS.pad(b, 63); BS.lh(b, i); BS.sub(b); line(b, "食う", i, off=-1)
        if i % 3 == 2: FXB.add(b, 2.5, "awa", 0.5); CH[b] = f"R:2.75 {N(tones(b, 70, 82)[-1])}:0.25:ぷ R:1"
        if last: FXB.add(b, 0, "up", 4)
    elif n == "見つけた":                                  # 新しい歌: 4つ打ち、点滅、跳ぶ句
        dr(D, b, "four", i, crash_=i == 0, fill="short" if i % 4 == 3 else None); BS.lh(b, i); BS.sub(b, "x-------x-------"); bass(b, i + 1); line(b, "跳ぶ", i, off=1); BS.blink(b, HIGH, i + 1)
        if last: break_crumble(D, b, i)
    elif n == "時計を見る":                                 # 立ち上げ: 切り和音が細かくなる
        BS.cut(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[min(3, i * 4 // L)], 68 + i); BS.sub(b, "x---x---x---x---")
        D.set(b, "X...X...X...X...", ("....X.......X...", "x.x.x.x.x.x.x.x.", "xxxxxxxxXXXXXXXX")[min(2, i // 2)], "x.x.x.x.x.x.x.x.")
        if i == 2: FXB.add(b, 0, "riser", 8)
    elif n == "遅刻寸前":                                   # かわいい × 過激: ブレイクコアの爆発 → 最後の1拍は全員休み
        burst(CK, CS, D, b, i); BS.sub(b, "x-..x-..x-..x-.." if i == 0 else "x-..x-..x-......")
        if i == 0: glitch_bar(BS.LEAD, "B5", b); CH[b] = stutter_chop("B5", "ぷ", 8, 0.125, None) + " " + stutter_chop("E5", "ぷ", 4, 0.25, None) + " R:2"
        else: CK.bar(b, lane16("x.x.xxxxxxxx....")); CS.bar(b, lane16("xxxxxxxxxxxx....")); FXB.add(b, 0, "up", 3)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（128・ホ長調・約4分22秒）。下書きのままの音（FM と DX の電子ピアノ・まるい音のシンセ・矩形波の点滅・Naked のドラム）が土台。"
          "登校中にシャボン玉を追いかけ、遅刻ぎりぎりで校門にすべりこむ物語。まるいシンセの旋律にDX の電子ピアノがこたえ、切り和音が半拍止まって泡がはじけ、つぶれたスネアもはじける。"
          "遅刻寸前の2小節はブレイクコアの爆発。点滅（泡）のソロで始まり、泡が全部はじけて最後の1音で止まる。形はくじ（種 10301）")
put_answers(ANS, CH)
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"泡のソロ": 2.5, "公園のベンチ": 2.0, "ふーっ": 1.3, "坂道": 1.3}, swing=0.08, feel="laidback", human=0.36)
from cc_fix import fix as _fix; _fix(sys.argv[1])
