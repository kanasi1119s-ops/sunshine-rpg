# CC 11「楽譜から逃げた音符」（3回め・下書きの音が土台・仮）— インスト（声なし）。キュートコア × Kawaii future bass × 本物のピアノ（前のめりの8ビート）。148・変ホ長調。約4分23秒。
# 2026-12-02 人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」／「ボカロは入れないで」。土台は cc4_lib.py。
# ピアノは人間の決まり（右手と左手で弾くイメージ・コード弾きも入れる）どおり、右手の旋律＋右手の短く切る和音＋左手のオクターブ。
# 主役: 本物のピアノ（右手）と、下書きの FM の電子ピアノ（逃げる音符・16分の2音の重ね）。
# 芯: かわいい × 過激＝ 逃げた音符を、ピアノがグリッチで切り刻む（ビットクラッシュしたピアノ）＋つぶれたスネア。
#     KFB のドロップ＝ 半分の速さ、DX の切り和音＋うすいスーパーソウ、浅いポンプ。フックは Fm9 → Em7 → Ebm9 → Bb7sus4（半音下り）。サビは丸サ進行。
#     この曲だけ＝ 「逃げる音符」: ピアノの句の最後の音が、FM の電子ピアノで1オクターブ上へ跳ねて、16分で走って逃げる。ピアノが追いかける（よびかけ↔こたえ）。
# 形: くじ（form_dice.py --skeleton 11109 262 148 --min-chorus 2）。フックとドロップを KFB のドロップに、最後の A（倍）を終わりにした。
#   始まり＝ピアノの1句だけ（2小節を前に足した）／終わり＝音符が楽譜にもどる＝ ピアノが音階を上って、主音で止まる（くじは「フックをくり返して消える」だが CC05 と同じ）。
# 物語: 夜の音楽室。退屈な練習曲から音符たちが逃げ出す。追いかけっこ、かくれんぼ。最後はみんなで並びなおして、楽譜にもどる。
from cc4_lib import *
VOCAL = False

S = Song("99", "onpu", "楽譜から逃げた音符（仮）", "The Notes That Ran Off the Score", 148, 4, "Eb", "major", "キュートコア × Kawaii future bass × ピアノ（下書きの音・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.24; S.flags = S.flags + " --piano salamander --space room --space-wet 0.11"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Abmaj7", "G7", "Cm7", "Eb7", "Abmaj7", "G7", "Cm7", "Bb7sus4"]                 # 丸サ進行
OTHER = ["Cm9", "Bmaj7", "Bbm7", "Eb7", "Abmaj9", "Abm6", "Gm7", "C7"]
HOOK = ["Fm9", "Em7", "Ebm9", "Bb7sus4"]; A = ["Ebmaj9", "Dbmaj7", "Cm9", "Bb7sus4"]; NEW = ["Fm9", "Gm7", "Abmaj7#11", "Am7", "Bb7sus4"]
B = ["Abmaj9", "Abm6", "Gm7", "Cm9", "Fm9", "Bb7sus4"]
scene("練習曲", 2, "intro", ["Ebmaj9", "Bb7sus4"])        # ピアノの1句だけ
scene("そわそわ", 12, "verse", A)                         # 1 A 休みからのばす
scene("気づく", 4, "verse", NEW[:4])                      # 2 新しい歌 連打→跳ぶ
scene("追いかけっこ", 8, "chorus", SABI)                  # 3 サビ 下りてくる（芯の旋律）
scene("譜面台の下", 8, "verse", A)                        # 4 A 低い→跳ぶ
scene("かくれんぼ", 8, "bridge", B + B[:2])               # 5 B 4小節のばす
scene("追いかけっこ2", 8, "chorus", SABI)                 # 6 サビ 3小節の句
scene("逃げた音符", 12, "chorus", OTHER + OTHER[:4])      # 7 サビ（別の和音）低い→跳ぶ
scene("ピアノの裏", 8, "verse", A)                        # 8 A 休みからのばす
scene("にせ", 6, "pre", ["Fm9", "Gm7", "Abmaj7#11", "Am7", "Bb7sus4", "Bb7sus4"])   # 9 にせの立ち上げ
scene("言いわけ", 8, "verse", A)                          # 10 A（倍の速さ）休みからのばす
scene("ピアノのソロ", 8, "solo", HOOK)                    # 11 ソロ
scene("つかまえた？", 16, "chorus", SABI)                 # 12 サビ 食って入る
scene("逃げた！", 8, "drop", HOOK)                        # 13 フック → ドロップ1
scene("追いかけっこ3", 10, "chorus", SABI + SABI[:2])     # 14 サビ 4小節のばす
scene("しーっ", 1, "break", ["Bb7sus4"])                  # 15 止まる
scene("見失う", 6, "bridge", B)                           # 16 B 低い→跳ぶ
scene("ならびなおす", 8, "verse", A)                      # 17 A 下りてくる
scene("前よりいい曲", 8, "drop", HOOK)                    # 18 ドロップ2
scene("楽譜にもどる", 5, "outro", ["Abmaj9", "Bb7sus4", "Bb7sus4", "Ebmaj9", "Ebmaj9"])   # 19 たたみかけ → 音階を上って主音
SCL = {3, 5, 7, 8, 10, 0, 2}
D = S.drumkit(); LY = Lyrics(S)
from vocalo_lib import relcut
RH = S.track("ピアノ右手（旋律・主役）", "piano", mono=True, volume=0.075, pan=0.06, reverb=0.22, sustain=1.0)
RC = [S.track(f"ピアノ右手（短く切る和音）{i + 1}", "piano", volume=0.038, pan=0.12, reverb=0.16, sustain=0.5) for i in range(3)]
LH = [S.track(f"ピアノ左手（オクターブ）{i + 1}", "piano", volume=0.05, pan=-0.12, reverb=0.2, sustain=1.2) for i in range(2)]
PNC = S.track("切り刻まれたピアノ（ビットクラッシュ）", "piano", mono=True, volume=0.042, pan=-0.24, reverb=0.12, sustain=0.3, fx=[{"type": "bitcrusher", "bits": 6}, {"type": "tubescreamer", "gain": 12}, LP(6000)])
BS = Base(S, use=("epr", "cut", "pad", "bass", "saw"))
ESC = S.track("逃げる音符（FM の電子ピアノ）", "keys", patch="surgeKeysFmEPiano135", volume=0.055, mono=True, pan=0.3, reverb=0.24, fx=[LP(6000), DL(0.5, 0.14, 0.22)])
CK, CS = crush_tracks(S, 0.09, 0.08)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.32), FXT("効果音2（グリッチ・きゅっ・ぴょん）", 0.036, -0.15, 0.28)])

def lr(b, lo=27): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
RCP = ["x...x.x...x.x...", "x.x...x...x...x.", "..x...x.x...x.x.", "x...x...x.x...x."]
def cut(b, k=0, pat=None, c=66):
    for t, row in zip(RC, relcut(RC, S.chords[b], pat or RCP[k % 4], center=c, short=0.25)): t.bar(b, row)
def lh(b, pat="x-------x-------"): r = lr(b, 39); [t.bar(b, grid(pat, lambda i, j=j: r + 12 * j)) for j, t in enumerate(LH)]
BWALK = (("x-x---x-x---x-x-", "0 0 4 7 6 4"), ("x---x-x---x-x---", "0 7 6 4 2"), ("x-x-x---x---x-x-", "0 4 7 6 4 a"), ("x---x---x-x-x-x-", "0 7 4 2 0 a"))   # この曲のベース（8分で前へ）
def bass(b, k): BS.bass(b, *BWALK[k % 4], SCL)
def shred(b, m, at=2.0):                                  # 逃げた音符を切り刻む
    PNC.bar(b, f"R:{at:g} " + glitch(N(m), 4 - at, (2, 4, 8))); CS.bar(b, f"R:{at:g} " + lane16("x.x.xxxx", 4 - at)); FXB.add(b, at, "glitch", min(1, 4 - at))
def last_note(s): ns = [t.split(":")[0] for t in s.split() if not t.startswith("R")]; return midi(ns[-1]) if ns else 75
def escape(b, m):                                         # 逃げる音符: 1オクターブ上へ跳ねて、16分で走って逃げる（後ろ2拍）
    ts = [x for x in range(m + 7, m + 20) if x % 12 in {v % 12 for v in voice(S.chords[b], 60, 4)}][:5]
    if len(ts) < 3: return
    ESC.bar(b, "R:2 " + " ".join(f"{N(min(x, 84))}:0.25" for x in ts[:4]) + f" {N(min(ts[-1], 84))}:1"); FXB.add(b, 3, "pyon", 0.5)
THEME = ["C6:0.5 Eb6:0.5 G6:0.75 Eb6:0.25 R:0.5 C6:0.5 Ab5:1", "B5:0.75 D6:0.25 R:0.5 F6:0.5 D6:1 R:0.5 B5:0.5",
         "Eb6:0.5 G6:0.5 Bb6:0.75 G6:0.25 R:0.5 Eb6:0.5 C6:1", "Db6:1.5 Bb5:0.5 G5:1 Eb5:1",
         "Ab5:0.5 C6:0.5 Eb6:0.75 G6:0.25 R:0.5 F6:0.5 Eb6:1", "D6:0.75 F6:0.25 R:0.5 B5:0.5 G5:1 R:0.5 F5:0.5",
         "G5:0.5 Bb5:0.5 Eb6:0.75 D6:0.25 R:0.5 C6:0.5 Bb5:1", "F5:2 R:1 Eb6:0.5 F6:0.5"]
def theme(b, k): RH.bar(b, THEME[k % 8]); escape(b, last_note(THEME[k % 8]) - 12) if k % 4 == 1 else None
def ph(b, pat, steps_, lo=67, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    RH.bar(b, grid(pat, lambda i: max(60, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91))))
ST = {   # この曲の句（前のめりの8分で走る）
 "休み": [("....x.x.x.x-----", "0 1 2 4"), ("....x.x.x-------", "3 2 1"), ("....x.x.x.x-----", "1 2 3 5"), ("....x-----------", "4")],
 "連打": [("x.x.x.x.x---x---", "1 1 1 1 5 4"), ("x.x.x.x.x-------", "4 3 2 1 0")],
 "下りる": [("x.x.x.x.x.x.x---", "6 5 4 3 2 1 0"), ("x---x.x.x-------", "4 3 2 1")],
 "跳ぶ": [("x.x.......x.x---", "-3 -2 3 2"), ("..x.x.x.x-------", "0 1 2 4"), ("x.x.......x.x---", "-2 -1 4 3"), ("x-------....x...", "2 1")],
 "長い": [("x.x.x-----------", "0 1 2"), ("x---------------", "2"), ("....x.x.x-------", "3 2 4"), ("x-----------....", "3")],
 "3小節": [("x.x.x---x.x.x---", "0 1 2 3 2 4"), ("x.x.x.x.x---x---", "5 4 3 2 1 2"), ("x-----------....", "0")],
 "食う": [("x---x.x.x-----..", "2 1 0 1"), ("x.x.x-------..x-", "2 1 0 2")],
 "たたみ": [("x.x.x.......x...", "0 1 2 4"), ("x.x.x...x.x.x---", "2 1 0 1 2 3")],
}
def line(b, kind, i, off=0, esc=False):
    pat, st = ST[kind][i % len(ST[kind])]; ph(b, pat, st, 67, off)
DRV = DR["drive"]

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "練習曲":                                        # 始まり: ピアノの1句だけ
        RH.bar(b, ("Eb5:0.5 G5:0.5 Bb5:0.5 Eb6:0.5 D6:0.5 Bb5:0.5 G5:1", "F5:0.5 Ab5:0.5 Bb5:0.5 D6:0.5 Eb6:2")[i]); lh(b, "x---------------")
        if i == 1: escape(b, 75); FXB.add(b, 3, "up", 1)
    elif n in ("追いかけっこ", "追いかけっこ2", "追いかけっこ3", "つかまえた？", "逃げた音符"):   # サビ: 前のめりの8ビート、ピアノの芯の旋律、逃げる音符
        dr(D, b, "drive", i, crash_=i % 4 == 0, fill="cresc" if last else ("short" if i % 4 == 3 else None)); bass(b, i); BS.sub(b, "x-------x-------"); lh(b); cut(b, i)
        md = {"追いかけっこ": "下りる", "追いかけっこ2": "3小節", "追いかけっこ3": "長い", "つかまえた？": "食う", "逃げた音符": "跳ぶ"}[n]
        if n in ("追いかけっこ", "つかまえた？") and i < 8: theme(b, i)
        else: line(b, md, i, off=2)
        if i % 4 == 3 and n != "追いかけっこ": shred(b, tones(b, 79, 91)[-1], 2.5)
        elif i % 2 == 1 and n != "追いかけっこ" and n != "つかまえた？": escape(b, 72)
        if i == 0: FXB.add(b, 0, "impact", 1.5); BS.pad(b, 64)
    elif n in ("逃げた！", "前よりいい曲"):                    # ドロップ（KFB）: 半分の速さ、DX の切り和音＋うすいスーパーソウ、FM の電子ピアノの重ね音、切り刻み
        dr(D, b, "half", i, crash_=i % 4 == 0, fill="toms" if last else None); bass(b, i + 1); BS.sub(b, "X-..X-..X-..X-.."); lh(b)
        BS.cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70); BS.saw(b)
        if i % 2 == 0: BS.dyads(b, "x.xx.x.xx.x.x.xx", 64, 84, k=i)
        else: shred(b, tones(b, 79, 91)[-2], 1.0); escape(b, 70)
        if n == "前よりいい曲" and i >= 4: theme(b, i - 4)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
    elif n in ("そわそわ", "気づく", "譜面台の下", "ピアノの裏", "言いわけ", "ならびなおす"):   # A・新しい歌
        dr(D, b, "drive" if n in ("気づく", "言いわけ") else "soft", i + 1, crash_=i % 8 == 0, fill="short" if i % 4 == 3 else None); bass(b, i); BS.sub(b); lh(b, "x-------........" if i % 2 else "x-------x-------")
        line(b, {"そわそわ": "休み", "気づく": "連打", "譜面台の下": "跳ぶ", "ピアノの裏": "休み", "言いわけ": "休み", "ならびなおす": "下りる"}[n], i, off=1)
        cut(b, i + 1, "x...x...........")
        if i % 4 == 3: escape(b, 72)
        if n == "ピアノの裏" and i % 4 == 1: shred(b, tones(b, 79, 91)[0], 3.0)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("かくれんぼ", "見失う"):                        # B: はねるドラム、FM の電子ピアノの重ね音が隠れたり出たり
        dr(D, b, "bounce", i, crash_=i == 0); bass(b, i + 2); BS.sub(b); lh(b)
        line(b, "長い" if n == "かくれんぼ" else "跳ぶ", i, off=1)
        if i % 2 == 1: BS.dyads(b, "x..x..x.....x.x.", 64, 84, k=i)
        if last: break_crumble(D, b, i)
    elif n == "にせ":                                          # にせの立ち上げ → テープストップで静かへ
        BS.sub(b); BS.cut(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-")[min(2, i // 2)], 70)
        D.set(b, "X...X...X...X...", ("....X.......X...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx")[min(2, i // 2)], "x.x.x.x.x.x.x.x.") if i < L - 1 else D.set(b, "X" + NO[1:], NO, NO)
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if last: RH.bar(b, tape_stop("Bb5", 2, 12) + " R:2"); FXB.add(b, 0, "down", 2)
    elif n == "ピアノのソロ":                                  # ソロ: ピアノが細かく、FM の電子ピアノが逃げる
        dr(D, b, "drive", i, crash_=i == 0); bass(b, i); BS.sub(b, "x-------x-------"); lh(b); BS.cut(b, "x.x...x.x.x...x.", 70)
        ts = tones(b, 67, 91); j = (i * 2) % max(1, len(ts) - 6)
        RH.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:2")
        if i % 2 == 1: escape(b, ts[j + 4] - 12)
        if last: break_crumble(D, b, i)
    elif n == "しーっ":                                         # 止まる
        RH.bar(b, tape_stop("Bb5", 2, 12) + " R:2"); BS.SUB.bar(b, tape_stop("Bb1", 2, 7) + " R:2"); D.set(b, "X" + NO[1:], "X" + NO[1:], NO); FXB.add(b, 0, "down", 2)
    elif n == "楽譜にもどる":                                   # 終わり: たたみかけ → ピアノが音階を上って、主音で止まる
        if i < 2: dr(D, b, "drive", i, crash_=i == 0); bass(b, i); BS.sub(b); lh(b); line(b, "たたみ", i, off=1)
        elif i < 4:
            sc = [m for m in range(63, 88) if (m - 3) % 12 in SCL]
            RH.bar(b, " ".join(f"{N(m)}:0.5" for m in sc[(i - 2) * 8:(i - 2) * 8 + 8])); BS.sub(b); lh(b, "x---------------")
            put_bar(D, b, {"k": "x.......x.......", "s": "....o.......o...", "h": "x.x.x.x.x.x.x.x.", "t": NO, "c": NO})
        else:
            RH.bar(b, "Eb6:4"); cut(b, 0, "x---------------"); lh(b, "x---------------"); BS.SUB.bar(b, "Eb1:4")
            put_bar(D, b, {"k": "X" + NO[1:], "s": NO, "h": NO, "t": NO, "c": "C" + NO[1:]}); FXB.add(b, 0, "kira", 1)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。キュートコア × Kawaii future bass × 本物のピアノ（前のめりの8ビート・148・変ホ長調・約4分23秒）。下書きのままの音（FM と DX の電子ピアノ・Naked のドラム）が土台。"
          "夜の音楽室で、練習曲から音符たちが逃げ出す物語。ピアノの右手の旋律と短く切る和音、左手のオクターブ。句の最後の音が FM の電子ピアノで1オクターブ上へ跳ねて走って逃げ、"
          "逃げた音符はビットクラッシュしたピアノで切り刻まれる。サビは丸サ進行。ピアノの1句で始まり、音階を上って主音で終わる。形はくじ（種 11109）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"練習曲": 8.5, "楽譜にもどる": 1.5, "しーっ": 2.6, "逃げた！": 1.0, "前よりいい曲": 1.05}, swing=0.0, feel="pushed", human=0.34)
from cc_fix import fix as _fix; _fix(sys.argv[1])
