# CC 05「いちごミルク・ハイパー」（3回め・下書きの音が土台・仮）— インスト（声なし）。キュートコア × Kawaii future bass（2ビート）。162・ヘ長調から半音ずつ上がる。約4分7秒。
# 2026-12-02 人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」／「ボカロは入れないで」。土台は cc4_lib.py。
# 主役: DX の電子ピアノの16分の切り和音（下書きのドロップの鳴らし方）。旋律は明るいベル。その曲だけの音: ベル。
# 芯: かわいい × 過激＝ ドロップの前のブレイクコアの爆発（つぶれたドラム）が 1小節 → 2小節 → 3小節 と長くなる。
#     KFB のドロップ＝ 半分の速さ、切り和音の刻みが 8分 → 16分 → 32分（ヴァヴァ → ミョワワ）と速くなる、うすいスーパーソウ、浅いポンプ。
#     フックは Gm9 → F#m7 → Fm9 → C7sus4（Ⅱm → ♭Ⅱm → Ⅰm → Ⅴ）。こたえる音＝ 矩形波の点滅がベルにこたえる。
#     この曲だけ＝ 「甘さのメーター」: ドロップが来るたびに調が半音上がる（ヘ → 嬰ヘ → ト → 変イ）。
# 形: くじ（form_dice.py --skeleton 10503 262 162 --min-chorus 2）。静かな場面を短くし、ブレイクコアの爆発を3つ足した。
#   始まり＝ドラムだけ（2小節を前に足した）／終わり＝フックの旋律をくり返しながら消える。ノリ: 2ビート（Naked）。
# d2（2026-12-02）: d1 は 7.89 だが「止まる」「電池がへる」が −23〜−24 LUFS と小さすぎたので、パッド・左手・サブを残すように直した。
# 物語: いちごミルクを3本飲んだら、甘さで体が止まらなくなる。走って、しゃべって、どんどん甘くなる。
from cc4_lib import *
from lm25_lib import tr_chord
VOCAL = False

S = Song("99", "ichigo", "いちごミルク・ハイパー（仮）", "Strawberry Milk Hyper", 162, 4, "F", "major", "キュートコア × Kawaii future bass（下書きの音・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.24; S.flags = S.flags + " --space room --space-wet 0.08"
UP = {}
def scene(name, n, kind, chs, up=0):
    chs = (chs * (n // len(chs) + 1))[:n]; chs = [tr_chord(c, up) for c in chs] if up else chs
    for b in S.scene(name, n, kind, chs): UP[b] = up
HOOK = ["Gm9", "F#m7", "Fm9", "C7sus4"]
SABI = ["Bbmaj9", "A7", "Dm9", "F7", "Bbmaj9", "Bbm6", "Am7", "D7"]
OTHER = ["Dm9", "Dbmaj7", "Cm7", "F7", "Bbmaj9", "Bbm6", "Am7", "Abmaj7"]
A = ["Fmaj9", "Dm9", "Bbmaj7#11", "C6"]; QUIET = ["Bbmaj9", "Am7", "Dm9", "C6"]
scene("ストロー", 2, "intro", ["Fmaj9", "C6"])           # ドラムだけ
scene("いきなり", 4, "drop", HOOK)                       # ドロップ0（ヘ長調）
scene("一口め", 12, "verse", A)                          # A 休みからのばす
scene("ひと息", 8, "break", QUIET)                       # 静か 5小節の句
scene("爆発1", 1, "break", ["C7sus4"])                   # ブレイクコア 1小節
scene("甘さ1", 8, "drop", HOOK, up=1)                    # ドロップ1（嬰ヘ長調）
scene("ストローのソロ", 8, "solo", HOOK, up=1)           # ソロ
scene("止まらない", 12, "chorus", SABI, up=1)            # サビ 下りてくる
scene("しゃべる", 8, "verse", A, up=1)                   # A たたみかけ
scene("止まる", 1, "break", ["C#7sus4"])
scene("二口め", 12, "verse", A, up=1)                    # A 4小節のばす
scene("爆発2", 2, "break", ["C#7sus4", "C#7sus4"])       # ブレイクコア 2小節
scene("甘さ2", 10, "drop", HOOK, up=2)                   # ドロップ2（ト長調）
scene("ゆらゆら", 8, "break", QUIET, up=2)               # 静か まん中から
scene("止まらない2", 12, "chorus", SABI, up=2)           # サビ 連打→跳ぶ
scene("あまあま", 4, "interlude", HOOK, up=2)            # フック（よびかけ↔こたえ）
scene("ちがう甘さ", 12, "chorus", OTHER, up=2)           # サビ（別の和音）連打→跳ぶ
scene("にせ", 6, "pre", ["Am9", "Bm7", "Cmaj9", "C#m7", "D7sus4", "D7sus4"])   # にせの立ち上げ
scene("電池がへる", 2, "break", ["Cmaj9", "D7sus4"])     # 止まる
scene("止まらない3", 10, "chorus", SABI, up=2)           # サビ たたみかけ
scene("最後のストロー", 8, "solo", HOOK, up=2)           # ソロ
scene("爆発3", 3, "break", ["D7sus4"] * 3)               # ブレイクコア 3小節
scene("甘さMAX", 12, "drop", HOOK, up=3)                 # ドロップ3（変イ長調）→ フックをくり返しながら消える
SCL0 = {5, 7, 9, 10, 0, 2, 4}
def scl(b): u = UP.get(b, 0); return {(x + u) % 12 for x in SCL0}
D = S.drumkit(); LY = Lyrics(S)
BS = Base(S, use=("epr", "epl", "cut", "blink", "pad", "bass", "saw"))
for t in BS.CUT: t.spec["volume"] = 0.054                # この曲は切り和音が主役
BELL = S.track("明るいベル（旋律）", "lead", patch="kfbBrightBells", volume=0.06, mono=True, pan=0.04, reverb=0.22, fx=[LP(5600), DL(0.75, 0.14, 0.22)])
CK, CS = crush_tracks(S, 0.1, 0.09)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.045, 0.1, 0.3), FXT("効果音2（きゅっ・ぴょん・きらめき・グリッチ）", 0.04, -0.15, 0.26)])
CH = {}

def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def gate(b, lv, c=70):                                    # ヴァヴァ → ミョワワ: 切り和音の刻みが 8分 → 16分 → 32分
    v = sorted(voice(S.chords[b], c, 3)); L_ = (0.5, 0.25, 0.125)[lv]; n = int(4 / L_)
    for j, t in enumerate(BS.CUT): t.bar(b, " ".join(f"{N(v[j])}:{L_ / 2:g} R:{L_ / 2:g}" for _ in range(n)))
BWALK = (("x---x---x-xx--x-", "0 7 0 4 7 6"), ("x-xx--x-x---x-x-", "0 0 4 7 6 4 2"), ("x---x-xx--x-x---", "0 4 7 6 4 2"), ("x-x---x-x-xx--x-", "0 7 4 2 0 a 0"))   # この曲のベース（2ビートに走る）
def bass(b, k): walk(S, BS.BASS, b, *BWALK[k % 4], 28, scl(b))
THEME = ["D6:0.5 F6:0.25 R:0.25 A5:0.5 C6:0.5 D6:1 R:0.5 C6:0.5", "C#6:0.75 E6:0.25 R:0.5 A5:0.5 G5:1 R:0.5 E5:0.5",
         "F5:0.5 A5:0.25 R:0.25 C6:0.5 E6:0.5 D6:1 R:0.5 A5:0.5", "Eb6:2 R:0.5 C6:0.25 A5:0.25 F5:1",
         "F5:0.5 Bb5:0.25 R:0.25 D6:0.5 F6:0.5 A6:1 R:0.5 F6:0.5", "Db6:0.75 F6:0.25 R:0.5 G6:0.5 F6:1 R:0.5 Db6:0.5",
         "C6:0.5 E6:0.5 R:0.25 G6:0.25 E6:0.5 C6:1 R:0.5 A5:0.5", "F#6:1.5 D6:0.5 C6:1 A5:1"]
def theme(b, k):
    u = UP.get(b, 0); s = THEME[k % 8]
    if u: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + u)}:{t.split(':')[1]}" for t in s.split())
    BELL.bar(b, s)
def ph(b, pat, steps_, lo=67, off=0):
    L, z = scale_ladder(S, b, lo, scl(b)); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    BELL.bar(b, grid(pat, lambda i: max(62, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 92))))
ST = {   # この曲の句（2ビートにのって、走る）
 "休み": [("....x.xx.x------", "0 1 2 4"), ("....x.xx--------", "3 2 1"), ("....x.xx.x------", "1 2 3 5"), ("....x-----------", "4")],
 "5小節": [("x.xx.x--x-------", "0 1 2 4"), ("..x.xx..x-------", "3 2 1"), ("x-------x-------", "1 0"), ("..x.xx.xx---x---", "2 3 4 5 4"), ("x-----------....", "3")],
 "下りる": [("x.xx.xx.x---x---", "6 5 4 3 2 1"), ("x---x.xx--------", "4 3 2"), ("x.xx.xx.x---x---", "5 4 3 2 1 0"), ("x-------x-......", "1 0")],
 "たたみ": [("x.xx-.......x-..", "0 1 2 4"), ("x.xx-...x.xx----", "2 1 0 1 2 3")],
 "長い": [("x.xx------------", "0 1 2"), ("x---------------", "2"), ("......x.xx------", "3 2 4"), ("x-----------....", "3")],
 "まん中": [("........x.xx.x--", "0 1 2 3"), ("x-------x.xx----", "3 2 1"), ("........x.xx.x--", "1 2 4 3"), ("x-----------....", "3")],
 "連打": [("x.x.x.x.x.......", "1 1 1 1 5"), ("x---x.xx.x------", "4 3 2 1"), ("x.x.x.x.x.......", "0 0 0 0 4"), ("x-------x.xx....", "3 2 1")],
}
def line(b, kind, i, off=0): pat, st = ST[kind][i % len(ST[kind])]; ph(b, pat, st, 67, off)
def answer(b, i):                                         # 矩形波の点滅がベルにこたえる
    vs = tones(b, 72, 88); CH[b] = f"R:2.5 {N(vs[-1])}:0.25 {N(vs[-1])}:0.25 R:0.25 {N(vs[-2])}:0.75" if i % 2 == 0 else f"R:2 {N(vs[-3])}:0.5 R:0.5 {N(vs[-2])}:0.25 {N(vs[-1])}:0.75"
DROPS = {"いきなり": 0, "甘さ1": 1, "甘さ2": 2, "甘さMAX": 3}

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ストロー":                                     # 始まり: ドラムだけ（2ビート）
        dr(D, b, "two", i, crash_=False, fill="short" if i == 1 else None)
        if i == 1: FXB.add(b, 3, "up", 1)
    elif n in DROPS:                                         # ドロップ: 半分の速さ、刻みが速くなる切り和音、うすいスーパーソウ、点滅
        lv = DROPS[n]; dr(D, b, "half", i, crash_=i % 4 == 0, fill="toms" if last and n != "甘さMAX" else None)
        BS.sub(b, "X-..X-..X-..X-.."); bass(b, i); BS.saw(b, "x-------x-------"); BS.lh(b, i)
        gate(b, min(2, i // 3) if lv < 3 else 1 + (i // 4) % 2)
        if i % 2 == 1: BS.blink(b, tones(b, 79, 91)[0], i)
        if lv >= 2: BS.dyads(b, "x.xx.x.xx.x.x.xx", 64, 84, k=i)                       # ドロップ2から電子ピアノの対旋律
        if n == "甘さMAX" and i >= 4: theme(b, i - 4)          # 終わり: フックの旋律をくり返しながら消える
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); FXB.add(b, 0, "pyon", 1)
        if i % 4 == 3 and n != "甘さMAX": CS.bar(b, "R:3.5 x:0.25 x:0.25")
    elif n in ("爆発1", "爆発2", "爆発3"):                      # ブレイクコアの爆発（だんだん長くなる）→ 最後の1拍は全員休み
        burst(CK, CS, D, b, i); BS.sub(b, "x-..x-..x-..x-.." if not last else "x-..x-..x-......")
        if i == 0: glitch_bar(BELL, N(tones(b, 72, 84)[-1]), b)
        if last: CK.bar(b, lane16("x.x.xxxxxxxx....")); CS.bar(b, lane16("xxxxxxxxxxxx....")); FXB.add(b, 0, "up", 3)
    elif n in ("止まらない", "止まらない2", "止まらない3", "ちがう甘さ"):   # サビ: 2ビート、ベルの旋律、切り和音、点滅のこたえ
        dr(D, b, "two", i + 1, crash_=i % 4 == 0, fill="cresc" if last else ("short" if i % 4 == 3 else None)); BS.sub(b, "x-------x-------"); bass(b, i + 1); BS.lh(b, i)
        BS.cut(b, ("x.x...x.x.x...x.", "x...x.x...x.x.x.")[i % 2], 70)
        if n == "止まらない" and i < 8: theme(b, i)
        else: line(b, {"止まらない": "下りる", "止まらない2": "連打", "止まらない3": "たたみ", "ちがう甘さ": "連打"}[n], i, off=2)
        if i % 2 == 1: answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2); BS.pad(b, 64)
    elif n == "あまあま":                                     # フック: ベル↔点滅のよびかけとこたえ
        dr(D, b, "two", i, crash_=i == 0); BS.sub(b); bass(b, i); theme(b, i); answer(b, i); BS.cut(b, "x...x...x...x...", 70)
        if last: break_crumble(D, b, i)
    elif n in ("一口め", "しゃべる", "二口め"):                 # A: 2ビート、ベル、左手、電子ピアノの重ね音
        dr(D, b, "two", i + 2, crash_=i % 8 == 0, fill="short" if i % 4 == 3 else None); BS.sub(b, "x-------x-------"); bass(b, i); BS.lh(b, i)
        line(b, {"一口め": "休み", "しゃべる": "たたみ", "二口め": "長い"}[n], i, off=1)
        if i % 2 == 1: BS.dyads(b, "....x.x...x.x.x.", 64, 84, k=i)
        if n == "しゃべる" and i % 2 == 0: CH[b] = "R:2 " + " ".join(f"{N(m)}:0.25" for m in tones(b, 72, 86)[-4:]) + " R:1"
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("ひと息", "ゆらゆら"):                          # 静か: やわらかいドラム、パッド
        dr(D, b, "soft", i, crash_=i == 0); BS.sub(b); BS.lh(b, i); BS.pad(b, 63); line(b, "5小節" if n == "ひと息" else "まん中", i, off=-1)
        if last: FXB.add(b, 0, "up", 4)
    elif n in ("ストローのソロ", "最後のストロー"):            # ソロ: ベルがストローを吸うように上がって下がる → グリッチ
        dr(D, b, "funk", i, crash_=i == 0); BS.sub(b, "x-------x-------"); bass(b, i); BS.cut(b, "x.x...x.x.x...x.", 70)
        ts = tones(b, 67, 91); j = (i * 3) % max(1, len(ts) - 6)
        BELL.bar(b, " ".join(f"{N(ts[j + (0, 1, 2, 3, 4, 3, 2, 1)[q % 8]])}:0.25" for q in range(12)) + f" {N(ts[j + 5])}:1") if i % 4 != 3 else glitch_bar(BELL, N(ts[j + 4]), b)
        if last: break_crumble(D, b, i)
    elif n in ("止まる", "電池がへる"):                         # 止まる（電池がへる: テープストップ）
        BS.pad(b, 63); BS.lh(b, i); BS.sub(b)                 # 止まっても音がなくならないように（パッドと左手とサブは残す）
        if n == "止まる" or i == 0: BELL.bar(b, tape_stop(N(tones(b, 72, 84)[-1]), 2, 12) + " R:2"); FXB.add(b, 0, "down", 2)
        else: dr(D, b, "soft", i); BS.dyads(b, "x..x..x...x..x..", 64, 84, k=i); FXB.add(b, 2, "up", 2)
    elif n == "にせ":                                          # にせの立ち上げ → 電池がへる
        BS.sub(b); BS.cut(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-")[min(2, i // 2)], 70)
        D.set(b, "X...X...X...X...", ("....X.......X...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx")[min(2, i // 2)], "x.x.x.x.x.x.x.x.")
        if i == 3: FXB.add(b, 0, "up", 8)
FXB.write()
S.fade_out = 14
S.desc = ("仮: インスト（声なし）。キュートコア × Kawaii future bass（2ビート・162・ヘ長調から半音ずつ上がる・約4分7秒）。下書きのままの音（DX と FM の電子ピアノ・矩形波の点滅・Naked のドラム）が土台。"
          "いちごミルクを3本飲んで、甘さで止まらなくなる物語。DX の電子ピアノの切り和音が主役で、ドロップのたびに刻みが速くなり、調が半音上がる。旋律は明るいベル、点滅がこたえる。"
          "ドロップの前のブレイクコアの爆発が 1→2→3小節と長くなる。ドラムだけで始まり、フックをくり返しながら消える。形はくじ（種 10503）")
put_answers(BS.BLINK, CH)
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ストロー": 3.6, "ひと息": 2.0, "ゆらゆら": 2.0, "電池がへる": 2.0, "止まる": 2.0}, swing=0.0, feel="pushed", human=0.32)
from cc_fix import fix as _fix; _fix(sys.argv[1])
