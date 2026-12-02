# CC 09「わたあめ流星群」（3回め・下書きの音が土台・仮）— インスト（声なし）。キュートコア × Kawaii future bass（2ステップ）。140・イ長調。約4分19秒。
# 2026-12-02 人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」／「ボカロは入れないで」。土台は cc4_lib.py。
# 主役: まるい音のシンセ（下書きの主旋律の音）。その曲だけの音: グロッケン（星が降る・こたえる音）。
# 芯: かわいい × 過激＝ 大きな流れ星が落ちる所で、ひずんだ（ビットクラッシュの）キックの衝撃、サブドロップ、グリッチ。
#     KFB のドロップ＝ 半分の速さ、DX の切り和音＋すべり落ちるスーパーソウ（和音の終わりが下へ落ちる）、浅いポンプ。フックは Bm9 → Bbm7 → Am9 → E7sus4（半音下り）。
#     こたえる音＝ グロッケンがまるいシンセにこたえる。サビは C#m7 → Cmaj7 で、同じ形の節が半音下がって追う。
#     この曲だけ＝ 「流れ星」: 句の終わりで、まるいシンセの最後の音が1オクターブすべり落ち、グロッケンが高い所から降ってくる。
# 形: くじ（form_dice.py --skeleton 10907 262 140 --min-chorus 2）。フック2つをドロップに、Bのあとにドロップ3（大流星）を足した。
#   始まり＝フックを全員で（4小節を前に足した）／終わり＝旋律の最後の音で、後奏なしに終わる（くじは「楽器が抜けて1つ」だが CC12 と同じ）。
# 物語: 夏祭りの帰り道、わたあめみたいな雲から流れ星がたくさん降ってくる。大きな星が落ちてきて、願いごとを数えるうちに朝になる。
from cc4_lib import *
VOCAL = False

S = Song("99", "wataame", "わたあめ流星群（仮）", "Cotton Candy Meteor Shower", 140, 4, "A", "major", "キュートコア × Kawaii future bass（下書きの音・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.24; S.flags = S.flags + " --space hall --space-wet 0.12"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["F#m9", "Dmaj9", "Bm9", "E6", "C#m7", "Cmaj7", "Bm9", "E7"]
HOOK = ["Bm9", "Bbm7", "Am9", "E7sus4"]; A = ["Amaj9", "Gmaj7", "F#m9", "Dmaj7#11"]; NEW = ["Bm9", "C#m7", "Dmaj7#11", "E6", "Fmaj7", "E7sus4"]
QUIET = ["Dmaj9", "Amaj9", "Bm9", "E6"]; B = ["Dmaj9", "Dm6", "C#m7", "F#m9", "Bm9", "E7sus4"]
scene("わたあめのフック", 4, "intro", HOOK)               # フックを全員で
scene("夜店", 8, "verse", A)                              # 1 A 低い→跳ぶ
scene("流れ星ドロップ", 8, "drop", HOOK)                  # 2 フック → ドロップ1
scene("流れ星", 16, "chorus", SABI)                       # 3 サビ 食って入る（芯の旋律）
scene("しずかな丘", 10, "break", QUIET + QUIET + QUIET[:2])   # 4 静か 休みからのばす
scene("星くずドロップ", 10, "drop", HOOK + HOOK + HOOK[:2])   # 5 フック → ドロップ2
scene("ひそひそ", 8, "verse", A)                          # 6 A（倍の速さ）まん中から
scene("雲の上", 12, "verse", A)                           # 7 A 2小節の句
scene("わたあめのフック2", 8, "interlude", HOOK)          # 8 フック
scene("願いごと", 10, "verse", NEW + NEW[:4])             # 9 早口 まん中から
scene("夜明け前", 12, "verse", NEW + NEW)                 # 10 新しい歌 連打→跳ぶ
scene("星が近づく", 10, "bridge", B + B[:4])              # 11 B 低い→跳ぶ
scene("大流星", 8, "drop", HOOK)                          # ドロップ3（足した）
scene("見上げる", 4, "break", QUIET)                      # 12 静か まん中から
scene("帰り道", 7, "verse", NEW + NEW[:1])                # 13 新しい歌 休みからのばす
scene("流れ星2", 16, "chorus", SABI[:7] + ["E7sus4"] + SABI[:6] + ["E7sus4", "Amaj9"])   # 14 サビ 4小節のばす → 旋律の最後の音
SCL = {9, 11, 1, 2, 4, 6, 8}
D = S.drumkit(); LY = Lyrics(S)
BS = Base(S, use=("epl", "cut", "lead", "pad", "bass", "saw"), saw_patch="kfbSupersawSwell")
GLK = S.track("グロッケン（星が降る）", "lead", patch="kfbGlocken", volume=0.05, mono=True, pan=-0.24, reverb=0.36, fx=[LP(6400), {"type": "delay", "beats": 0.5, "mix": 0.2, "feedback": 0.3}])
ANS = answer_track(S, "こたえる音（グロッケン）", "kfbGlocken", 0.048, 0.26, 0.3, [LP(6200), DL(0.75, 0.16, 0.24)])
CK, CS = crush_tracks(S, 0.13, 0.08, bits=5)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.042, 0.1, 0.34), FXT("効果音2（きらめき・レーザー・ぴょん）", 0.038, -0.15, 0.34)])
CH = {}

def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def saw(b, pat="x-------x-------", fall=False):           # fall=True: 和音の最後の音が下へすべり落ちる
    v = wide9(S.chords[b], 60, 5)
    for j, t in enumerate(BS.SAW):
        s = grid(pat, lambda i, j=j: v[j]).split()
        if fall:
            for k in range(len(s) - 1, -1, -1):
                if not s[k].startswith("R"): s[k] = s[k] + "\\"; break
        t.bar(b, " ".join(s))
BWALK = (("x---x--x--x-----", "0 7 4 2"), ("x--x------x-x---", "0 4 7 6"), ("x-------x--x--x-", "0 7 4 a"), ("x---x-----x--x--", "0 4 2 0"))   # この曲のベース（2ステップ）
def bass(b, k): BS.bass(b, *BWALK[k % 4], SCL)
def star(b, at=2.0, k=0):                                 # 流れ星: 高い所からグロッケンが降ってくる
    ts = tones(b, 72, 96); top = len(ts) - 1 - (k % 3); seq = [ts[max(0, top - q)] for q in range(5)]
    GLK.bar(b, f"R:{at:g} " + " ".join(f"{N(m)}:0.25" for m in seq[:-1]) + f" {N(seq[-1])}:{4 - at - 1:g}"); FXB.add(b, at, "kira", 1)
def meteor(b, at=0.0):                                    # 大きな流れ星: ひずんだキックの衝撃・サブドロップ・グリッチ
    CK.bar(b, (f"R:{at:g} " if at else "") + "x:1 x:0.25 x:0.25" + (f" R:{4 - at - 1.5:g}" if 4 - at - 1.5 > 1e-6 else ""))
    FXB.add(b, at, "subdrop", 2); FXB.add(b, at + 1, "glitch", 1)
def tail(b, pitch, at=2.0, beats=1.5): BS.LEAD.bar(b, f"R:{at:g} " + tape_stop(pitch, beats, 12) + (f" R:{4 - at - beats:g}" if 4 - at - beats > 1e-6 else ""))
THEME = ["C#6:0.5 R:0.25 E6:0.25 G#6:0.5 E6:1 R:0.5 C#6:0.5 A5:0.5", "F#6:0.75 E6:0.25 R:0.5 C#6:0.5 A5:1 R:0.5 F#5:0.5",
         "D6:0.5 R:0.25 F#6:0.25 A6:0.5 F#6:1 R:0.5 D6:0.5 C#6:0.5", "B5:2.5 R:0.5 C#6:0.25 E6:0.25 G#6:0.5",
         "E6:0.5 R:0.25 G#6:0.25 B6:0.5 G#6:1 R:0.5 E6:0.5 C#6:0.5", "E6:0.5 R:0.25 G6:0.25 B6:0.5 G6:1 R:0.5 E6:0.5 C6:0.5",
         "D6:0.5 R:0.25 F#6:0.25 A6:0.5 F#6:1 R:0.5 D6:0.5 B5:0.5", "D6:1.5 B5:0.5 G#5:1 E5:1"]
def theme(b, k): BS.LEAD.bar(b, THEME[k % 8])
def ph(b, pat, steps_, lo=69, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    BS.LEAD.bar(b, grid(pat, lambda i: max(62, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 93))))
ST = {   # この曲の句（2ステップ。2拍めのウラを空ける）
 "跳ぶ": [("x.x.......x-x---", "-3 -2 3 2"), ("..x.x...x-------", "0 1 3"), ("x.x.......x-x---", "-2 -1 4 3"), ("x-------....x...", "2 1")],
 "食う": [("x---x...x.x.x---", "2 1 0 1 2"), ("--..x.x.x-------", "2 1 0"), ("x---x...x.x.x---", "3 2 1 2 4"), ("--..x-----------", "3")],
 "休み": [("....x...x.x.x---", "0 1 2 4"), ("....x...x-------", "3 2"), ("....x...x.x.x---", "1 2 3 5"), ("....x-----------", "4")],
 "まん中": [("........x.x...x-", "0 1 2"), ("x-------x.x...x-", "3 2 1 2"), ("........x.x...x-", "1 2 4"), ("x-----------....", "3")],
 "2小節": [("x.x...x.x.......", "0 1 2 3"), ("x--.x.x-x-------", "4 3 2 3")],
 "連打": [("x.x.x.x...x-----", "1 1 1 1 5"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x...x-----", "0 0 0 0 4"), ("x-------x...x...", "3 2 1")],
 "長い": [("x.x.x-----------", "0 1 2"), ("x---------------", "2"), ("....x.x.x-------", "3 2 4"), ("x-----------....", "3")],
 "倍": [("x.xxx.xxx.x.x---", "0 1 2 3 4 3 2 1 2"), ("x.xxx.xxx-------", "4 3 2 1 0 1")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 69, off)
def answer(b, i):                                         # グロッケンがこたえる
    vs = tones(b, 79, 96); CH[b] = f"R:2.5 {N(vs[-1])}:0.5 {N(vs[-3])}:0.25 R:0.25 {N(vs[-2])}:0.5" if i % 2 == 0 else f"R:3 {N(vs[-2])}:0.25 {N(vs[-1])}:0.75"

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in ("わたあめのフック", "わたあめのフック2"):          # フック: 2ステップ、まるいシンセ↔グロッケン、切り和音
        dr(D, b, "twostep", i, crash_=i % 4 == 0, fill="short" if last else None); bass(b, i); BS.sub(b, "x-------x-------"); BS.lh(b, i)
        BS.cut(b, ("x...x.x...x.x...", "x.x...x...x.x.x.")[i % 2], 70); theme(b, (0, 2, 4, 6)[i % 4]); answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 1.5); BS.pad(b, 64)
        if last and n == "わたあめのフック2": break_crumble(D, b, i)
    elif n in ("流れ星ドロップ", "星くずドロップ", "大流星"):    # ドロップ（KFB）: 半分の速さ、すべり落ちるスーパーソウ、切り和音、星
        dr(D, b, "half", i, crash_=i % 4 == 0, fill="toms" if last else None); bass(b, i + 1); BS.sub(b, "X-..X-..X-..X-.."); BS.lh(b, i)
        saw(b, "x-------x-..x---" if i % 2 else "x-------x-------", fall=i % 2 == 1); BS.cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70)
        star(b, 2.0, i) if i % 2 == 1 else answer(b, i)
        if n == "大流星" and i in (0, 4): meteor(b, 0.0)
        if n == "星くずドロップ" and i == 6: meteor(b, 2.0)
        if n == "大流星" and i >= 4: theme(b, i - 4)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("流れ星", "流れ星2"):                            # サビ: 2ステップ、まるいシンセの芯の旋律、流れ星
        if n == "流れ星2" and i >= L - 2:                     # 終わり: 旋律の最後の音で、後奏なしに終わる
            if i == L - 2: dr(D, b, "soft", i); BS.sub(b); BS.lh(b, i); BS.LEAD.bar(b, "B5:0.5 C#6:0.5 E6:0.5 G#6:0.5 F#6:1 E6:1")
            else: BS.LEAD.bar(b, "A5:1 R:3"); BS.SUB.bar(b, "A1:1 R:3"); put_bar(D, b, {"k": "X" + NO[1:], "s": NO, "h": NO, "t": NO, "c": "C" + NO[1:]}); star(b, 1.0, 0)
            continue
        dr(D, b, "twostep", i + 1, crash_=i % 4 == 0, fill="cresc" if i % 8 == 7 else None); bass(b, i); BS.sub(b, "x-------x-------"); BS.lh(b, i); BS.cut(b, "x...x.x...x.x...", 70)
        if n == "流れ星" and i < 8: theme(b, i)
        else: line(b, "食う" if n == "流れ星" else "長い", i, off=2)
        if i % 4 == 3: star(b, 2.0, i); tail(b, N(tones(b, 76, 88)[-1]), 0.0, 1.5) if i >= 8 else None
        elif i % 2 == 1: answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 1.5); BS.pad(b, 64)
    elif n in ("夜店", "ひそひそ", "雲の上", "願いごと", "夜明け前", "帰り道"):   # A・新しい歌・早口
        dr(D, b, "twostep", i + 2, crash_=i % 8 == 0, fill="short" if i % 4 == 3 else None); bass(b, i); BS.sub(b, "x-------x-------"); BS.lh(b, i)
        line(b, {"夜店": "跳ぶ", "ひそひそ": "倍", "雲の上": "2小節", "願いごと": "まん中", "夜明け前": "連打", "帰り道": "休み"}[n], i, off=1)
        if i % 4 == 3: star(b, 2.5, i)
        if i % 4 == 1: answer(b, i)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("しずかな丘", "見上げる"):                       # 静か: やわらかいドラム、パッド、星がときどき
        dr(D, b, "soft", i, crash_=i == 0); BS.sub(b); BS.lh(b, i); BS.pad(b, 63); line(b, "休み" if n == "しずかな丘" else "まん中", i, off=-1)
        if i % 3 == 2: star(b, 1.0, i)
        if last: FXB.add(b, 0, "up", 4)
    elif n == "星が近づく":                                     # B → 立ち上げに近い: 最後の2小節はスネアが詰まって、1拍休み
        if i < L - 2: dr(D, b, "bounce", i, crash_=i == 0); bass(b, i); BS.sub(b); BS.lh(b, i); line(b, "跳ぶ", i, off=1)
        else:
            BS.sub(b, "x---x---x---x---" if i == L - 2 else "x---x---x---...."); BS.cut(b, "x-x-x-x-x-x-x-x-" if i == L - 2 else "xxxxxxxxxxxx....", 70)
            D.set(b, "X...X...X...X...", "x.x.x.x.x.x.x.x." if i == L - 2 else "xxxxxxxxXXXX....", NO); FXB.add(b, 0, "up", 4) if i == L - 2 else None
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。キュートコア × Kawaii future bass（2ステップ・140・イ長調・約4分19秒）。下書きのままの音（まるい音のシンセ・FM と DX の電子ピアノ・Naked のドラム）が土台。"
          "夏祭りの帰り道、わたあめの雲から流れ星が降る物語。まるいシンセの旋律にグロッケンがこたえ、句の終わりで最後の音がすべり落ち、星が高い所から降る。"
          "ドロップの和音は終わりが下へ落ち、大きな流れ星はひずんだ衝撃とサブドロップ。フックを全員で始まり、旋律の最後の音で終わる。形はくじ（種 10907）")
put_answers(ANS, CH)
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"流れ星ドロップ": 1.25, "星くずドロップ": 1.25, "大流星": 1.3, "しずかな丘": 1.8, "見上げる": 1.8}, swing=0.15, feel="laidback", human=0.34)
from cc_fix import fix as _fix; _fix(sys.argv[1])
