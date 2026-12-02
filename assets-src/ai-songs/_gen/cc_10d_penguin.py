# CC 10「ペンギンの非常ベル」（3回め・下書きの音が土台・仮）— インスト（声なし）。キュートコア × Kawaii future bass（3・3・2）。134・ハ長調。約4分30秒。
# 2026-12-02 人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」／「ボカロは入れないで」。土台は cc4_lib.py。
# 主役: DX の電子ピアノ（下書きのこだまの音）の旋律と切り和音。その曲だけの音: フォルマントのサイレン（ぴーぽー）。
# 芯: かわいい × 過激＝ サイレンがだんだんひずんでいき（ビットクラッシュ）、「こわれたサイレン」の最後はブレイクコアの爆発。
#     KFB のドロップ＝ 半分の速さ、付点8分で刻む切り和音＋うすいスーパーソウ、浅いポンプ。フックは Dm9 → C#m7 → Cm9 → G7sus4（半音下り）。
#     こたえる音＝ フォルマントの短い音（ぴ・ぽ）が、DX の電子ピアノの句にこたえる。
#     この曲だけ＝ 「広がるサイレン」: ぴーぽーの2つの音の幅が、出てくるたびに広がる（2度→3度→4度→5度→6度→オクターブ）。
# 形: くじ（form_dice.py --skeleton 11008 262 134 --min-chorus 2）。フック2つのうち1つをドロップに、最後のドロップを長くした。
#   始まり＝いちばん静かな場面（水族館の夜。4小節を前に足した）／終わり＝全員で1打してベルを止める（くじは「フックをくり返して消える」だが CC05 と同じ）。
# 物語: 水族館のペンギンが、まちがえて非常ベルのボタンを押してしまう。みんな大あわて、サイレンはこわれ、最後に飼育員さんがベルを止める。
from cc4_lib import *
VOCAL = False

S = Song("99", "penguin", "ペンギンの非常ベル（仮）", "The Penguin's Alarm Bell", 134, 4, "C", "major", "キュートコア × Kawaii future bass（3・3・2・下書きの音・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.24; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Am9", "Fmaj9", "Dm9", "G6", "Em7", "Ebmaj7", "Dm9", "G7"]
OTHER = ["Dm9", "Dbmaj7", "Cmaj9", "B7", "Em7", "Ebmaj7", "Dm9", "G7sus4"]
HOOK = ["Dm9", "C#m7", "Cm9", "G7sus4"]; A = ["Cmaj9", "Bbmaj7", "Am9", "Abmaj7"]; QUIET = ["Am9", "Em7", "Fmaj9", "G6"]
B = ["Dm9", "Em7", "Fmaj9", "Fm6", "Em7", "Am9", "Dm9", "G7sus4"]; NEW = ["Am9", "Bbmaj7", "Cmaj9", "Dm9", "Ebmaj7", "G7sus4"]
scene("水族館の夜", 4, "intro", QUIET)                   # いちばん静か
scene("よちよち", 8, "verse", A)                         # 1 A 下りてくる
scene("ぴーぽー", 12, "drop", HOOK)                      # 2 ドロップ1（サイレン）
scene("みんなで行進", 8, "verse", NEW + NEW[:2])         # 3 新しい歌 4小節のばす
scene("非常ベル", 12, "chorus", SABI + SABI[:4])         # 4 サビ 3小節の句（芯の旋律）
scene("大さわぎ", 6, "pre", ["Dm9", "Em7", "Fmaj9", "G6", "Ab7", "G7sus4"])   # 5 にせの立ち上げ
scene("氷の上", 8, "verse", A)                           # 6 A 5小節の句
scene("ぴーぽーフック", 8, "interlude", HOOK)            # 7 フック
scene("水の中", 8, "verse", NEW + NEW[:2])               # 8 新しい歌 4小節のばす
scene("飼育員さん", 8, "chorus", OTHER)                  # 9 サビ（別の和音）2小節の句
scene("ぴーぽー2", 8, "drop", HOOK)                      # 10 フック → ドロップ2
scene("こわれたサイレン", 6, "pre", ["Dm9", "Em7", "Fmaj9", "G7sus4", "G7sus4", "G7sus4"])   # 11 にせ → こわれる → ブレイクコア
scene("ひそひそ", 8, "verse", A)                         # 12 A（倍の速さ）まん中から
scene("ぴーぽーMAX", 8, "drop", HOOK)                    # 13 ドロップ3（サイレンがオクターブまで）
scene("どうしよう", 8, "bridge", B)                      # 14 B 2小節の句
scene("すべって転ぶ", 6, "verse", A + A[:2])             # 15 早口 連打→跳ぶ
scene("ゆっくり", 8, "chorus", SABI)                     # 16 サビ（半分）休みからのばす
scene("ベルを止める", 9, "verse", A + A + ["Cmaj9"])     # 17 A たたみかけ → 全員で1打
SCL = {0, 2, 4, 5, 7, 9, 11}
D = S.drumkit(); LY = Lyrics(S)
BS = Base(S, use=("echo", "epl", "cut", "pad", "bass", "saw"), saw_patch="kfbSawStab")
DXL = S.track("DX の電子ピアノ（旋律・主役）", "keys", patch="surgeKeysDxEp", volume=0.072, mono=True, pan=0.06, reverb=0.22, fx=[LP(5800), DL(0.75, 0.12, 0.22)])
SIR = S.track("サイレン（フォルマント・ぴーぽー）", "lead", patch="kfbFormantLead", volume=0.048, mono=True, pan=-0.2, reverb=0.3, fx=[LP(4800), {"type": "delay", "beats": 1.0, "mix": 0.16, "feedback": 0.28}])
SIRC = S.track("こわれたサイレン（ビットクラッシュ）", "lead", patch="kfbFormantLead", volume=0.034, mono=True, pan=0.2, reverb=0.2, fx=[{"type": "bitcrusher", "bits": 6}, {"type": "tubescreamer", "gain": 12}, LP(4200)])
ANS = answer_track(S, "こたえる音（フォルマントの短い音）", "kfbFormantLead", 0.045, 0.26, 0.22, [LP(4800), DL(0.5, 0.12, 0.2)])
CK, CS = crush_tracks(S, 0.08, 0.075, bits=6)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.045, 0.1, 0.3), FXT("効果音2（きゅっ・ぴょん・グリッチ）", 0.04, -0.15, 0.26)])
CH = {}

def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
DOT = "x..x..x..x..x..x"                                   # 付点8分の刻み（切り和音）
BWALK = (("x-----x---x--x--", "0 7 4 2"), ("x--x------x-x---", "0 0 7 4"), ("x-----x-x-----x-", "0 4 7 a"), ("x--x--x-----x---", "0 7 4 0"))   # この曲のベース（3・3・2）
def bass(b, k): BS.bass(b, *BWALK[k % 4], SCL)
WIDE = [2, 3, 5, 7, 9, 12]; LV = [0]
def siren(b, crushed=False):
    w = WIDE[min(LV[0], 5)]; ts = tones(b, 72, 84); lo = ts[0]; hi = lo + w
    (SIRC if crushed else SIR).bar(b, f"{N(hi)}:1 {N(lo)}:1 {N(hi)}:1 {N(lo)}:1")
THEME = ["E5:0.25 R:0.25 C5:0.25 R:0.25 G5:0.5 B5:0.5 R:0.5 A5:0.25 G5:0.25 E5:1", "A5:0.25 R:0.25 F5:0.25 R:0.25 C5:0.5 E5:1 G5:0.5 A5:1",
         "F5:0.25 R:0.25 A5:0.25 R:0.25 C6:0.5 A5:0.5 R:0.5 E5:0.25 F5:0.25 D5:1", "B4:1.5 R:0.5 D5:0.25 E5:0.25 G5:0.5 B5:1",
         "G5:0.25 R:0.25 E5:0.25 R:0.25 B4:0.5 D5:0.5 R:0.5 G5:0.25 B5:0.25 G5:1", "G5:0.5 Eb5:0.5 Bb4:0.5 D5:0.5 G5:2",
         "A5:0.25 R:0.25 C6:0.25 R:0.25 F5:0.5 A5:1 E5:0.5 D5:1", "F5:2 R:1 D5:0.5 B4:0.5"]
def theme(b, k): DXL.bar(b, THEME[k % 8])
def ph(b, pat, steps_, lo=62, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    DXL.bar(b, grid(pat, lambda i: max(58, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 84))))
ST = {   # この曲の句（よちよち: 短い音と休みを交互に、3・3・2 にのる）
 "下りる": [("x..x..x.x.x.x---", "6 5 4 3 2 1 0"), ("x..x..x.x-------", "4 3 2 1")],
 "長い": [("x..x..x---------", "0 1 2"), ("x---------------", "2"), ("......x..x..x---", "3 2 4"), ("x-----------....", "3")],
 "3小節": [("x...x.x...x-----", "0 1 2 4"), ("..x...x.x-------", "3 2 1"), ("x-----------....", "1")],
 "5小節": [("x.x.x---x-------", "0 1 2 4"), ("..x...x.x-------", "3 2 1"), ("x-------x-------", "1 0"), ("..x...x.x---x---", "2 3 4 5"), ("x-----------....", "3")],
 "2小節": [("x...x.x.x.......", "0 1 2 3"), ("x.x.x---x-------", "4 3 2 3")],
 "まん中": [("........x...x.x-", "0 1 2"), ("x-------x...x.x-", "3 2 1 2")],
 "連打": [("x.x.x.x.....x---", "1 1 1 1 5"), ("x...x.x.x-------", "4 3 2 1")],
 "休み": [("....x...x.x.x---", "0 1 2 4"), ("....x...x-------", "3 2")],
 "たたみ": [("x.x.x.......x...", "0 1 2 4"), ("x.x.x...x.x.x---", "2 1 0 1 2 3")],
}
def line(b, kind, i, off=0): pat, st = ST[kind][i % len(ST[kind])]; ph(b, pat, st, 62, off)
def answer(b, i):                                         # フォルマントの短い音（ぴ・ぽ）がこたえる
    vs = tones(b, 67, 84); CH[b] = f"R:2.5 {N(vs[-1])}:0.25 R:0.25 {N(vs[-3])}:0.5 R:0.5" if i % 2 == 0 else f"R:3 {N(vs[-1])}:0.25 {N(vs[-1])}:0.25 {N(vs[-2])}:0.5"

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "水族館の夜":                                   # 始まり: いちばん静か（パッドと DX のこだまと、遠いサイレン1回）
        BS.pad(b, 63); BS.echo(b, "x-------..x-----", 70); BS.sub(b)
        if i == 2: siren(b)
        if i == 3: DXL.bar(b, "R:2 E5:0.5 G5:0.5 C6:1"); FXB.add(b, 3, "up", 1)
    elif n in ("よちよち", "氷の上", "ひそひそ", "すべって転ぶ", "みんなで行進", "水の中"):   # A・新しい歌: 3・3・2、DX の電子ピアノ
        dr(D, b, "tres", i, crash_=i % 8 == 0, fill="short" if i % 4 == 3 else None); bass(b, i); BS.sub(b, "x-------x-------"); BS.lh(b, i)
        line(b, {"よちよち": "下りる", "氷の上": "5小節", "ひそひそ": "まん中", "すべって転ぶ": "連打", "みんなで行進": "長い", "水の中": "長い"}[n], i)
        if i % 2 == 1: BS.echo(b, "....x.....x.....", 72); answer(b, i)
        if n == "すべって転ぶ" and i % 3 == 2: stop_bar(DXL, N(tones(b, 72, 84)[-1]), b, 1.0, 2.0, 12); FXB.add(b, 1, "down", 2)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("ぴーぽー", "ぴーぽー2", "ぴーぽーMAX"):        # ドロップ（KFB）: 半分の速さ、付点8分の切り和音＋うすいスタブ、広がるサイレン
        dr(D, b, "half", i, crash_=i % 4 == 0, fill="toms" if last and n != "ぴーぽーMAX" else None); bass(b, i + 1); BS.sub(b, "X-..X-..X-..X-.."); BS.lh(b, i)
        BS.cut(b, DOT, 70); BS.saw(b, DOT.replace(".", "-"))
        if n == "ぴーぽーMAX": LV[0] = 5
        elif i % 4 == 0 and i > 0: LV[0] += 1
        siren(b, crushed=n == "ぴーぽーMAX" and i >= 4) if i % 2 == 0 else answer(b, i)
        if i % 2 == 1: DXL.bar(b, "R:2 " + " ".join(f"{N(m)}:0.25" for m in tones(b, 67, 84)[:4]) + " " + f"{N(tones(b, 67, 84)[4])}:1")
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last and n == "ぴーぽー": LV[0] += 1
    elif n == "ぴーぽーフック":                               # フック: サイレン↔DX の電子ピアノ
        dr(D, b, "tres", i, crash_=i == 0); bass(b, i); BS.sub(b); BS.cut(b, "x...x...x...x...", 70)
        if i % 4 == 0 and i > 0: LV[0] += 1
        siren(b) if i % 2 == 0 else theme(b, i)
        if last: break_crumble(D, b, i)
    elif n in ("非常ベル", "飼育員さん", "ゆっくり"):            # サビ: DX の電子ピアノの芯の旋律、付点8分の切り和音、こたえる音
        if n == "ゆっくり": put_bar(D, b, {"k": "X...............", "s": "........X.......", "h": "x...x...x...x...", "t": NO, "c": ("C" if i == 0 else ".") + NO[1:]}); BS.sub(b); BS.pad(b, 64)
        else: dr(D, b, "tres", i + 1, crash_=i % 4 == 0, fill="cresc" if last else None); bass(b, i); BS.sub(b, "x-------x-------"); BS.cut(b, DOT, 70)
        BS.lh(b, i)
        if n == "非常ベル" and i < 8: theme(b, i)
        else: line(b, {"非常ベル": "3小節", "飼育員さん": "2小節", "ゆっくり": "休み"}[n], i, off=1)
        if i % 2 == 1: answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 1.5)
    elif n == "大さわぎ":                                      # にせの立ち上げ → テープストップで静かへ
        BS.sub(b); BS.cut(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-")[min(2, i // 2)], 70)
        D.set(b, "X...X...X...X...", ("....X.......X...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx")[min(2, i // 2)], "x.x.x.x.x.x.x.x.") if i < L - 1 else D.set(b, "X" + NO[1:], NO, NO)
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if last: DXL.bar(b, tape_stop("C6", 2, 12) + " R:2"); FXB.add(b, 0, "down", 2)
    elif n == "こわれたサイレン":                               # にせ → サイレンがひずんでいき、最後の2小節はブレイクコアの爆発
        LV[0] = max(LV[0], 3 + i // 3)
        if i < L - 2:
            BS.sub(b); BS.cut(b, ("x---x---x---x---", "x-x-x-x-x-x-x-x-")[i // 2], 70); siren(b, crushed=i >= 2)
            D.set(b, "X...X...X...X...", ("....X.......X...", "x.x.x.x.x.x.x.x.")[i // 2], "x.x.x.x.x.x.x.x.")
        else:
            burst(CK, CS, D, b, i); siren(b, crushed=True); BS.sub(b, "x-..x-..x-..x-.." if i == L - 2 else "x-..x-..x-......")
            if last: CK.bar(b, lane16("x.x.xxxxxxxx....")); CS.bar(b, lane16("xxxxxxxxxxxx....")); FXB.add(b, 0, "glitch", 1); FXB.add(b, 3, "down", 1)
    elif n == "どうしよう":                                     # B
        dr(D, b, "bounce", i, crash_=i == 0); bass(b, i + 2); BS.sub(b); BS.lh(b, i); line(b, "2小節", i, off=1)
        if i == 5: LV[0] = max(LV[0], 2); siren(b)
        if last: break_crumble(D, b, i)
    elif n == "ベルを止める":                                   # 終わり: A たたみかけ → 全員で1打して、ベルを止める
        if i < L - 1:
            dr(D, b, "tres", i, crash_=i == 0); bass(b, i); BS.sub(b, "x-------x-------"); BS.lh(b, i); line(b, "たたみ", i, off=1)
            if i >= L - 3: LV[0] = 5; siren(b, crushed=True)
        else:
            for t, m in zip(BS.CUT, sorted(voice("Cmaj9", 70, 3))): t.bar(b, f"{N(m)}:0.5 R:3.5")
            put_bar(D, b, {"k": "X" + NO[1:], "s": "X" + NO[1:], "h": NO, "t": NO, "c": "C" + NO[1:]}); BS.SUB.bar(b, "C1:1 R:3"); CK.bar(b, "x:0.5 R:3.5")
            DXL.bar(b, "C5:0.5 R:3.5"); FXB.add(b, 0, "impact", 2); CH[b] = "R:2 C5:0.25 R:1.75"
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。キュートコア × Kawaii future bass（3・3・2・134・ハ長調・約4分30秒）。下書きのままの音（DX と FM の電子ピアノ・クリスタルのパッド・Naked のドラム）が土台。"
          "水族館のペンギンが非常ベルを押してしまう物語。DX の電子ピアノの旋律と付点8分の切り和音に、フォルマントの短い音がこたえる。サイレンの幅が出てくるたびに広がり、"
          "だんだんひずみ、こわれたサイレンはブレイクコアの爆発に。いちばん静かな場面で始まり、全員で1打してベルを止める。形はくじ（種 11008）")
put_answers(ANS, CH)
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"水族館の夜": 3.0, "ぴーぽー": 1.25, "ぴーぽー2": 1.25, "ぴーぽーMAX": 1.3, "ゆっくり": 1.5}, swing=0.0, feel="pushed", human=0.32)
from cc_fix import fix as _fix; _fix(sys.argv[1])
