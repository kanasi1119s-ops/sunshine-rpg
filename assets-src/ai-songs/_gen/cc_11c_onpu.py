# CC 11「楽譜から逃げた音符」（決まりから作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass × 本物のピアノ（ブレイクビーツ）。170・変ホ長調。約4分20秒。
# 2026-12-02 人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。」→ docs/sound/cutecore-rules.md の決まりから作った。
# ピアノは人間の決まり（右手と左手で弾くイメージ・コード弾きも入れる）どおり、右手の旋律＋右手の短く切る和音＋左手のオクターブ。
# 芯（決まりの1〜6）:
#   1 かわいい × 過激: 逃げた音符を、ピアノがグリッチで切り刻む（ビットクラッシュしたピアノの細かい連打）。つぶれたスネアがいっしょに鳴る。
#   2 KFB のドロップ: 半分の速さ・7th/9th のスーパーソウ・浅いポンプ・ドロップの1拍前は全員休み。
#   3 動く和音: サビは丸サ進行（Ⅳ△7 → Ⅲ7 → Ⅵm7 → Ⅰ7 → Ⅳ△7）でぐるぐる回る。スーパーソウは和音が変わる所で下からしゃくって入る。
#   4 声のチョップが旋律の相手: ピアノが弾いた音を、声がその音の名前（ど・れ・み・そ・ら・し。変ホを「ど」）で追いかける。
#   5 甘い旋律: 丸サ進行の上で、3度ずつ上がる節。
#   6 この曲だけ: 「音符の名前」＝ 逃げた音符が、自分の名前を言いながら走っていく。
# 形: くじ（form_dice.py --skeleton 9109 262 170 --min-chorus 2）。始まり＝いちばん静かな場面（ピアノだけの練習曲。4小節を前に足した）。
#   終わり＝音符が楽譜にもどる＝ピアノが音階を上って、最後に「ど」（くじは「全員で1打」だが CC10 と同じ）。ノリ: ブレイクビーツ（くじは 3・3・2 だが CC08 と同じ）。
# 物語: 夜の音楽室。退屈な練習曲から音符たちが逃げ出す。追いかけっこ、かくれんぼ。最後はみんなで並びなおして、前よりいい曲になって楽譜にもどる。
from cc3_lib import *
VOCAL = False

S = Song("99", "onpu", "楽譜から逃げた音符（仮）", "The Notes That Ran Off the Score", 170, 4, "Eb", "major", "キュートコア × Kawaii future bass × ピアノ（インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --piano salamander --space room --space-wet 0.11"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Abmaj7", "G7", "Cm7", "Eb7", "Abmaj7", "G7", "Cm7", "Bb7sus4"]                 # 丸サ進行
HOOK = ["Cm9", "Abmaj9", "Fm9", "G7"]; A = ["Ebmaj9", "Dbmaj7", "Cm9", "Bb7sus4"]; QUIET = ["Abmaj7#11", "Bb6", "Gm7", "Cm9"]
NEW = ["Fm9", "Gm7", "Abmaj7#11", "Am7", "Bb7sus4"]
scene("練習曲", 4, "intro", ["Ebmaj9", "Abmaj9", "Bb7sus4", "Ebmaj9"])   # いちばん静か（ピアノだけ）
scene("どれみ", 8, "interlude", HOOK)                  # 1 フック
scene("音符の言いわけ", 6, "verse", A + A[:2])         # 2 早口 連打→跳ぶ
scene("夜の音楽室", 10, "break", QUIET + QUIET + QUIET[:2])   # 3 静か 4小節のばす
scene("そわそわ", 10, "verse", NEW + NEW)              # 4 新しい歌 まん中から
scene("逃げた！", 8, "drop", HOOK)                     # 5 ドロップ1
scene("追いかけっこ", 16, "chorus", SABI)              # 6 サビ 3小節の句
scene("譜面台の下", 4, "verse", A)                     # 7 A 休みからのばす
scene("ゆっくり", 8, "chorus", SABI)                   # 8 サビ（半分）低い→跳ぶ
scene("言いわけ2", 8, "verse", A)                      # 9 早口 2小節の句
scene("追いかけっこ2", 8, "chorus", SABI)              # 10 サビ 4小節のばす
scene("かくれんぼ", 12, "verse", NEW + NEW + NEW[:2])  # 11 新しい歌 休みからのばす
scene("追いかけっこ3", 8, "chorus", SABI)              # 12 サビ 低い→跳ぶ
scene("ピアノの裏", 8, "verse", A)                     # 13 A 4小節のばす
scene("つかまえた？", 16, "chorus", SABI)              # 14 サビ 低い→跳ぶ
scene("もう一回", 8, "verse", A)                       # 15 A 4小節のばす
scene("どれみ2", 8, "interlude", HOOK)                 # 16 フック
scene("しーっ", 2, "break", ["Bb7sus4", "Bb7sus4"])    # 17 止まる
scene("ならびなおす", 10, "verse", A + A + A[:2])      # 18 A 休みからのばす
scene("前よりいい曲", 8, "drop", HOOK)                 # 19 ドロップ2
scene("楽譜にもどる", 4, "outro", ["Abmaj9", "Bb7sus4", "Bb7sus4", "Ebmaj9"])   # 音階を上って「ど」
SCL = {3, 5, 7, 8, 10, 0, 2}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_bass, relcut
RH = S.track("ピアノ右手（旋律・主役）", "piano", mono=True, volume=0.075, pan=0.06, reverb=0.22, sustain=1.0)
RC = [S.track(f"ピアノ右手（短く切る和音）{i + 1}", "piano", volume=0.04, pan=0.12, reverb=0.16, sustain=0.5) for i in range(3)]
LH = [S.track(f"ピアノ左手（オクターブ）{i + 1}", "piano", volume=0.05, pan=-0.12, reverb=0.2, sustain=1.2) for i in range(2)]
PNC = S.track("切り刻まれたピアノ（ビットクラッシュ）", "piano", mono=True, volume=0.045, pan=-0.24, reverb=0.12, sustain=0.3,
              fx=[{"type": "bitcrusher", "bits": 6}, {"type": "tubescreamer", "gain": 12}, LP(6000)])
SAW = [S.track(f"しゃくって入るスーパーソウ{i + 1}", "lead", patch="kfbSupersaw", volume=0.017, pan=0.0, reverb=0.14, duck=DUCK, fx=rack_supersaw(180, 4000)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
GRB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.03, pan=0, duck=0.3, fx=rack_bass() + [LP(2200)])
CK, CS = crush_tracks(S, 0.1, 0.08)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.036, 0.1, 0.32), FXT("効果音2（グリッチ・きゅっ・ぴょん）", 0.034, -0.12, 0.28)])
CH = {}

def lr(b, lo=27): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def chg(b): return b == 0 or S.chords[b] != S.chords[b - 1]
def saw(b, pat="x-------x-------", lo=60): scoop_chords(S, SAW, b, pat, lo, scoop=chg(b))
RCP = ["x.x...x...x.x...", "x...x.x...x...x.", "..x.x...x.x...x.", "x.x...x.x...x..."]
def cut(b, k=0, pat=None, c=66):
    for t, row in zip(RC, relcut(RC, S.chords[b], pat or RCP[k % 4], center=c, short=0.25)): t.bar(b, row)
def lh(b, pat="x-------x-------"): r = lr(b, 39); [t.bar(b, grid(pat, lambda i, j=j: r + 12 * j)) for j, t in enumerate(LH)]
BP = [("x-----x---x-----", [0, 12, 7]), ("x-------..x-x---", [0, 7, 12]), ("x-----..x---x---", [0, 12, 10, 7]), ("x---x-----x-..x-", [0, 7, 12, 5])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x-------x-------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    GRB.bar(b, grid(p_, f))
def shred(b, m, at=2.0):                                     # 逃げた音符を切り刻む: ビットクラッシュしたピアノの細かい連打＋つぶれたスネア
    PNC.bar(b, f"R:{at:g} " + glitch(N(m), 4 - at, (2, 4, 8)))
    CS.bar(b, f"R:{at:g} " + lane16("x.x.xxxx", 4 - at) if 4 - at > 0 else "R:4"); FXB.add(b, at, "glitch", min(1, 4 - at))

SOL = {0: "ど", 2: "れ", 4: "み", 7: "そ", 9: "ら", 11: "し"}
def echo(b, s, every=2, lag=0.5):                           # 音符の名前: ピアノが弾いた音を、少し遅れて声が名前で追いかける
    t, ev = 0.0, []
    for tok in s.split():
        q = tok.split(":"); L_ = float(q[1].rstrip("!"))
        if q[0] != "R": ev.append((t, midi(q[0])))
        t += L_
    out, cur, k = [], 0.0, 0
    for (t0, m) in ev:
        pc = (m - 3) % 12
        if pc not in SOL or k % every: k += 1; continue
        at = t0 + lag
        if at < cur - 1e-6 or at + 0.25 > 4 + 1e-6: k += 1; continue
        if at - cur > 1e-6: out.append(f"R:{at - cur:g}")
        mm = m - 12 if m > 79 else m; out.append(f"{N(mm)}:0.25:{SOL[pc]}"); cur = at + 0.25; k += 1
    if out:
        if 4 - cur > 1e-6: out.append(f"R:{4 - cur:g}")
        CH[b] = " ".join(out)

THEME = ["Eb6:0.5 C6:0.25 R:0.25 G5:0.5 Ab5:0.5 Eb6:0.75 R:0.25 C6:0.5 G5:0.5", "D6:0.75 F6:0.25 R:0.5 B5:0.5 G5:1 R:0.5 F5:0.5",
         "G5:0.25 Bb5:0.25 C6:0.25 R:0.25 Eb6:0.5 C6:0.5 R:0.5 Bb5:0.5 G5:1", "Db6:2 R:0.5 Bb5:0.25 G5:0.25 Eb5:1",
         "C6:0.5 Ab5:0.25 R:0.25 Eb6:0.5 G6:0.75 R:0.25 F6:0.5 Eb6:1", "B5:0.75 D6:0.25 R:0.5 F6:0.5 G6:1 R:0.5 D6:0.5",
         "Eb6:0.25 G6:0.25 Bb6:0.25 R:0.25 G6:0.5 Eb6:0.5 R:0.5 C6:0.5 Bb5:1", "F6:2 R:1 Eb6:0.5 F6:0.5"]
def play(b, s, ech=True, every=2): RH.bar(b, s); echo(b, s, every) if ech else None
def theme(b, k, ech=True): play(b, THEME[k % 8], ech)
def ph(b, pat, steps_, lo=67, off=0, ech=True):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    play(b, grid(pat, lambda i: max(60, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91))), ech)
ST = {   # この曲の句のリズム（逃げるように細かく、急に止まる）
 "連打": [("xxxx.x......x---", "1 1 1 1 5 4"), ("x.xx.x.x--------", "4 3 2 1 0"), ("xxxx.x......x---", "0 0 0 0 4 3"), ("x-------xx.x....", "3 2 1 0")],
 "長い": [("xx.x------------", "0 1 2"), ("x---------------", "2"), ("......xx.x------", "3 2 4"), ("x-----------....", "3")],
 "まん中": [("........xx.x.x--", "0 1 2 3"), ("x-------xx.x----", "3 2 1"), ("........xx.x.x--", "1 2 4 3"), ("x-----------....", "3")],
 "3小節": [("xx.x.x--x-------", "0 1 2 3 4"), ("..xx.x.x--------", "3 2 1 0"), ("x-----------....", "1")],
 "休み": [("....xx.x.x------", "0 1 2 4"), ("....xx.x--------", "3 2 1"), ("....xx.x.x------", "1 2 3 5"), ("....x-----------", "4")],
 "跳ぶ": [("xx........xx.x--", "-3 -2 3 2 1"), ("..xx.x..x-------", "0 1 2 3"), ("xx........xx.x--", "-2 -1 4 3 2"), ("x-------....x...", "2 1")],
 "2小節": [("xx.x..x.........", "0 1 2 3"), ("x.xx.x--x-------", "4 3 2 1 2")],
}
def line(b, kind, i, off=0, ech=True): pat, st = ST[kind][i % len(ST[kind])]; ph(b, pat, st, 67, off, ech)

BRK = [dict(k="x.....x...x.....", s="....X.......X..o", h="x.x.x.x.x.x.x.x."), dict(k="x.x.......x..x..", s="....X..o.o..X...", h="x.x.x.xxx.x.x.x."),
       dict(k="x.....x.x.......", s="....X.......X.o.", h="x.xxx.x.x.x.x.x."), dict(k="x..x......x.....", s="....X..o....X..X", h="x.x.x.x.x.xxx.x.")]
def brk(b, k, cr=False): G_ = BRK[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def laid(b, cr=False): put_bar(D, b, {"k": "x.........x.....", "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "練習曲":                                        # 始まり: ピアノだけの、まじめで退屈な練習曲
        ts = tones(b, 63, 79); RH.bar(b, " ".join(f"{N(ts[q % len(ts)])}:0.5" for q in (0, 1, 2, 3, 2, 1, 2, 3))); lh(b, "x---------------")
        if i == 3: CH[b] = "R:3 " + f"{N(ts[2])}:0.25:{SOL.get((ts[2] - 3) % 12, 'ど')} R:0.75"; FXB.add(b, 3, "pyon", 0.5)
    elif n in ("どれみ", "どれみ2"):                          # フック: 声が「ど・れ・み」と音階を歌い、ピアノの短い和音が答える
        brk(b, i, cr=i % 4 == 0); bass(b); saw(b); cut(b, i, "....x.x.....x.x.")
        ts = [m for m in range(63, 80) if (m - 3) % 12 in SOL]; st = (i * 2) % (len(ts) - 4)
        CH[b] = " ".join(f"{N(ts[st + q])}:0.5:{SOL[(ts[st + q] - 3) % 12]}" for q in range(3)) + f" {N(ts[st + 4])}:1:{SOL[(ts[st + 4] - 3) % 12]} R:1.5"
        if i % 2 == 1: RH.bar(b, "R:2 " + " ".join(f"{N(m + 12)}:0.25" for m in ts[st:st + 4]) + f" {N(ts[st + 4] + 12)}:1")
        if i % 4 == 3: shred(b, ts[st + 4] + 12, 3.0)
        if last: break_crumble(D, b, i)
    elif n in ("逃げた！", "前よりいい曲"):                   # ドロップ: 半分の速さ、しゃくって入る和音、ピアノの切り刻み、声の名前
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b); lh(b); saw(b, "x-------x-..x---" if i % 2 else "x-------x-------")
        ts = tones(b, 67, 88)
        if i % 2 == 0: play(b, " ".join(f"{N(ts[(q * 2 + i) % len(ts)])}:0.25" for q in range(6)) + f" {N(ts[-1])}:2.5", every=2)
        else: shred(b, ts[-2], 1.0); CH[b] = f"R:0.5 {N(ts[1] - 12 if ts[1] > 79 else ts[1])}:0.5:{SOL.get((ts[1] - 3) % 12, 'ど')} R:3"
        if n == "前よりいい曲" and i >= 4: theme(b, i - 4)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: break_crumble(D, b, i)
    elif n in ("追いかけっこ", "追いかけっこ2", "追いかけっこ3", "つかまえた？", "ゆっくり"):   # サビ: 丸サ進行、ピアノの芯の旋律を、声が名前で追う
        if n == "ゆっくり": put_bar(D, b, {"k": "x...............", "s": "........X.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15}); bass(b, long=True); saw(b, "x---------------", 58)
        else: brk(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, "x-------x-..x---" if i % 2 else "x-------x-------"); cut(b, i)
        lh(b)
        md = {"追いかけっこ": "3小節", "追いかけっこ2": "長い", "追いかけっこ3": "跳ぶ", "つかまえた？": "跳ぶ", "ゆっくり": "跳ぶ"}[n]
        theme(b, i) if (i < 8 and n in ("追いかけっこ", "つかまえた？")) else line(b, md, i, off=2)
        if i % 4 == 3 and n != "ゆっくり": shred(b, tones(b, 79, 91)[-1], 2.5)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "glitch", 1)
    elif n in ("音符の言いわけ", "言いわけ2", "そわそわ", "譜面台の下", "かくれんぼ", "ピアノの裏", "もう一回", "ならびなおす"):   # A・早口・新しい歌
        kd = {"音符の言いわけ": "連打", "言いわけ2": "2小節", "そわそわ": "まん中", "譜面台の下": "休み", "かくれんぼ": "休み", "ピアノの裏": "長い", "もう一回": "長い", "ならびなおす": "休み"}[n]
        brk(b, i + 2, cr=i % 8 == 0) if n not in ("ピアノの裏", "譜面台の下") else laid(b, cr=i == 0)
        bass(b); lh(b, "x-------........" if i % 2 else "x-------x-------"); line(b, kd, i, off=1, ech=i % 2 == 1); cut(b, i + 1, "x...x...........")
        saw(b, "x-------........", 58) if i % 2 == 0 else None
        if n == "かくれんぼ" and i % 4 == 3: shred(b, tones(b, 79, 91)[0], 3.0)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n == "夜の音楽室":                                   # 静か: あと乗りの半分を弱く、ピアノだけが歌う
        laid(b, cr=i == 0); bass(b, long=True); lh(b, "x---------------"); line(b, "長い", i, off=-1, ech=i % 3 == 2)
        if last: FXB.add(b, 0, "up", 4)
    elif n == "しーっ":                                       # 止まる: テープストップ → 「しー」
        if i == 0:
            for t in SAW + RC: t.bar(b, "R:4")
            RH.bar(b, tape_stop("Bb5", 2, 12) + " R:2"); SUB.bar(b, tape_stop(N(lr(b)), 2, 7) + " R:2"); FXB.add(b, 0, "down", 2); D.set(b, "x" + "." * 15, "X" + "." * 15, "." * 16)
        else: CH[b] = "R:1 Bb4:2:し R:1"; FXB.add(b, 3, "up", 1)
    elif n == "楽譜にもどる":                                  # 終わり: 休みからの句 → ピアノが音階を上って、最後に「ど」
        if i < 2: brk(b, i, cr=i == 0); bass(b); lh(b); line(b, "休み", i, off=1)
        elif i == 2:
            sc = [m for m in range(75, 88) if (m - 3) % 12 in SCL]
            RH.bar(b, " ".join(f"{N(m)}:0.5" for m in sc[:8])); bass(b, long=True); lh(b, "x---------------")
            CH[b] = " ".join((f"{N(m - 12)}:0.25:{SOL[(m - 3) % 12]} R:0.25" if (m - 3) % 12 in SOL else "R:0.5") for m in sc[:8])
            put_bar(D, b, {"k": "x.......x.......", "s": "....o.......o...", "h": "x.x.x.x.x.x.x.x.", "t": "." * 16, "c": "." * 16})
        else:
            RH.bar(b, "Eb6:4"); cut(b, 0, "x---------------"); lh(b, "x---------------"); SUB.bar(b, f"{N(lr(b))}:4")
            put_bar(D, b, {"k": "x...............", "s": "................", "h": "................", "t": "." * 16, "c": "c" + "." * 15}); CH[b] = "R:0.5 Eb5:1.5:ど R:2"; FXB.add(b, 0, "kira", 1)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass × 本物のピアノ（ブレイクビーツ・170・変ホ長調・約4分20秒）。夜の音楽室で、練習曲から音符たちが逃げ出す物語。"
          "ピアノの右手の旋律と短く切る和音、左手のオクターブ、しゃくって入るスーパーソウ（浅いポンプ）、サビは丸サ進行。ピアノが弾いた音を声がその音の名前（ど・れ・み）で追いかけ、"
          "逃げた音符はビットクラッシュしたピアノで切り刻まれる。ピアノだけの練習曲で始まり、音階を上って「ど」で終わる。形はくじ（種 9109）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"練習曲": 12.0, "どれみ": 1.5, "音符の言いわけ": 1.5, "夜の音楽室": 2.9, "そわそわ": 1.5, "逃げた！": 1.5, "追いかけっこ": 1.5, "譜面台の下": 1.6,
                                         "ゆっくり": 2.0, "言いわけ2": 1.5, "追いかけっこ2": 1.5, "かくれんぼ": 1.5, "追いかけっこ3": 1.5, "ピアノの裏": 1.6, "つかまえた？": 1.5,
                                         "もう一回": 1.5, "どれみ2": 1.5, "しーっ": 2.0, "ならびなおす": 1.5, "前よりいい曲": 1.5, "楽譜にもどる": 2.0},
     swing=0.0, feel="tight", human=0.32)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.16)
from cc_fix import fix as _fix; _fix(sys.argv[1])
