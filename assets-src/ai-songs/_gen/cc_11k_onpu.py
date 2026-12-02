# CC 11「楽譜から逃げた音符」（作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass × 本物のピアノ（ブレイクビーツ）。170・変ホ長調。約4分23秒。
# 2026-12-02 人間「kawaiifutureベースでキュートコア一から作り直して」→ 前の CC11（232 のブレイクコア×ピアノ）を捨てて、一から作った。
# ピアノは人間の決まり（右手と左手で弾くイメージ・コード弾きも入れる）どおり、右手の旋律＋右手の短く切る和音（リリースカット）＋左手のオクターブ。
# 芯（cc2_lib から）: キックで凹むスーパーソウ／ピアノ（主役）／ブレイクビーツ＋場面の終わりの崩し／テトの声のチョップ（キュート。「ど・れ・み」）／グリッチ／テープストップ。
# 形: くじ（form_dice.py --skeleton 7109 262 170 --min-chorus 2）。始まり＝曲でいちばん静かな場面から（ピアノの練習曲。4小節を前に足した）。
#   終わり: くじは「新しい旋律を最後に1回だけ」だが CC09 と同じになるので「音符が楽譜にもどる」に変えた＝ピアノが音階を上って、最後に「ど」。
#   リズム: くじの主は2ビートだが CC10 と同じになるので、ブレイクビーツ（break）に引き直した。静かな場面はあと乗りの半分。
# 物語: 夜の音楽室。退屈な練習曲から音符たちが逃げ出す。追いかけっこ、かくれんぼ。最後はみんなで並びなおして、前よりいい曲になって楽譜にもどる。
# この曲だけのもの: 「音符の名前」＝ ピアノが弾いた音のあとを、声のチョップが その音の名前（ど・れ・み・そ・ら・し。変ホを「ど」にした階名）で
#   こだまのように追いかける（逃げた音符が自分の名前を言いながら走っていく）。
from cc2_lib import *
VOCAL = False

S = Song("99", "onpu", "楽譜から逃げた音符（仮）", "The Notes That Ran Off the Score", 170, 4, "Eb", "major", "キュートコア × Kawaii future bass × ピアノ（インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --piano salamander --space room --space-wet 0.11"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Abmaj9", "Bb6", "Gm7", "Cm9", "Fm9", "Emaj7", "Ebmaj9", "Bb7sus4"]           # Emaj7 → Ebmaj9（半音でもどる）
HOOK = ["Cm9", "Abmaj9", "Fm9", "G7"]; A = ["Ebmaj9", "Dbmaj7", "Cm9", "Bb7sus4"]; QUIET = ["Abmaj7#11", "Gm7", "Fm9", "Ebmaj9"]
NEW = ["Fm9", "Gm7", "Abmaj7#11", "Am7", "Bb7sus4"]; BUILD = ["Fm9", "Gm7", "Abmaj9", "Bb7sus4"]
scene("練習曲", 4, "intro", QUIET)                     # 0 いちばん静か（ピアノだけの練習曲）
scene("そわそわ", 8, "pre", BUILD)                     # 1 にせの立ち上げ
scene("最初に逃げた音", 8, "solo", HOOK)               # 2 ソロ
scene("追いかけっこ", 8, "chorus", SABI)               # 3 サビ 2小節の句
scene("譜面台の下", 8, "verse", A)                     # 4 A 休みからのばす
scene("見失う", 8, "break", QUIET)                     # 5 静か まん中から
scene("追いかけっこ2", 8, "chorus", SABI)              # 6 サビ 下りてくる
scene("ピアノの裏", 4, "verse", A)                     # 7 A たたみかけ
scene("どれみ", 6, "interlude", HOOK)                  # 8 フック
scene("追いかけっこ3", 8, "chorus", SABI)              # 9 サビ 休みからのばす
scene("しーっ", 2, "break", ["Bb7sus4", "Bb7sus4"])    # 10 止まる
scene("かくれんぼ", 6, "verse", NEW + NEW[:1])         # 11 新しい歌 2小節の句
scene("追いかけっこ4", 12, "chorus", SABI + SABI[:4])  # 12 サビ 下りてくる
scene("音符の言いわけ", 16, "verse", A)                # 13 早口 2小節の句
scene("にせ2", 8, "pre", BUILD)                        # 14 にせの立ち上げ
scene("しーっ2", 2, "break", ["Bb7sus4", "Bb7sus4"])   # 15 止まる
scene("つかまえた？", 8, "chorus", SABI)               # 16 サビ たたみかけ
scene("もう一回", 8, "verse", NEW + NEW[:3])           # 17 新しい歌 食って入る
scene("夜の音楽室", 8, "break", QUIET)                 # 18 静か 4小節のばす
scene("みんなでならぶ", 8, "pre", BUILD)               # 19 立ち上げ
scene("どれみ2", 4, "interlude", HOOK)                 # 20 フック
scene("ならびなおす", 6, "break", QUIET[:3] * 2)       # 21 静か 3小節の句
scene("どれみ3", 12, "interlude", HOOK)                # 22 フック
scene("前よりいい曲", 12, "verse", NEW + NEW + ["Fm9", "Bb7sus4"])   # 23 新しい歌 2小節の句
scene("楽譜にもどる", 4, "verse", ["Abmaj9", "Bb7sus4", "Bb7sus4", "Ebmaj9"])   # 24 早口 休みからのばす → 音階を上って「ど」
SCL = {3, 5, 7, 8, 10, 0, 2}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_bass, relcut
RH = S.track("ピアノ右手（旋律・主役）", "piano", mono=True, volume=0.075, pan=0.06, reverb=0.22, sustain=1.0)
RC = [S.track(f"ピアノ右手（短く切る和音）{i + 1}", "piano", volume=0.04, pan=0.12, reverb=0.16, sustain=0.5) for i in range(3)]
LH = [S.track(f"ピアノ左手（オクターブ）{i + 1}", "piano", volume=0.05, pan=-0.12, reverb=0.2, sustain=1.2) for i in range(2)]
SAW = [S.track(f"ポンプするスーパーソウ{i + 1}", "lead", patch="kfbSupersawWide", volume=0.017, pan=0.0, reverb=0.14, duck=0.62, fx=rack_supersaw(180, 4000)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.4)
GRB = S.track("うなるベース（中域）", "bass", patch="kfbGrowlBass", volume=0.028, pan=0, duck=0.4, fx=rack_bass() + [LP(1800)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.036, 0.1, 0.32), FXT("効果音2（グリッチ・きゅっ・ぴょん）", 0.034, -0.12, 0.28)])
CH = {}

def lr(b, lo=27): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def saw(b, pat="x-------x-------", lo=60): pump_chords(S, SAW, b, pat, lo)
RCP = ["x.x...x...x.x...", "x...x.x...x...x.", "..x.x...x.x...x.", "x.x...x.x...x..."]
def cut(b, k=0, pat=None, c=66):                            # 右手の和音: 短く切って、すき間を空けて刻む
    for t, row in zip(RC, relcut(RC, S.chords[b], pat or RCP[k % 4], center=c, short=0.25)): t.bar(b, row)
def lh(b, pat="x-------x-------"):                          # 左手: 根音のオクターブ
    r = lr(b, 39); [t.bar(b, grid(pat, lambda i, j=j: r + 12 * j)) for j, t in enumerate(LH)]
BP = [("x-----x---x-----", [0, 12, 7]), ("x-------..x-x---", [0, 7, 12]), ("x-----..x---x---", [0, 12, 10, 7]), ("x---x-----x-..x-", [0, 7, 12, 5])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x-------x-------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    GRB.bar(b, grid(p_, f))

SOL = {0: "ど", 2: "れ", 4: "み", 7: "そ", 9: "ら", 11: "し"}   # 変ホを「ど」にした階名（ふぁ は2文字なので言わない）
def echo(b, s, every=2, lag=0.5, start=0):                  # 音符の名前: ピアノが弾いた音を、少し遅れて声が名前で追いかける
    t, ev = 0.0, []
    for tok in s.split():
        q = tok.split(":"); L_ = float(q[1].rstrip("!"))
        if q[0] != "R": ev.append((t, midi(q[0])))
        t += L_
    out, cur, k = [], 0.0, 0
    for (t0, m) in ev[start:]:
        pc = (m - 3) % 12
        if pc not in SOL or k % every: k += 1; continue
        at = t0 + lag
        if at < cur - 1e-6 or at + 0.25 > 4 + 1e-6: k += 1; continue
        if at - cur > 1e-6: out.append(f"R:{at - cur:g}")
        mm = m - 12 if m > 79 else m; out.append(f"{N(mm)}:0.25:{SOL[pc]}"); cur = at + 0.25; k += 1
    if out:
        if 4 - cur > 1e-6: out.append(f"R:{4 - cur:g}")
        CH[b] = " ".join(out)

THEME = ["Eb6:0.5 C6:0.25 R:0.25 G5:0.5 Bb5:0.5 Eb6:0.75 R:0.25 Ab5:0.5 C6:0.5", "D6:0.75 F6:0.25 R:0.5 Bb5:0.5 G5:1 R:0.5 F5:0.5",
         "G5:0.25 Bb5:0.25 D6:0.25 R:0.25 F6:0.5 D6:0.5 R:0.5 Bb5:0.5 G5:1", "C6:2 R:0.5 D6:0.25 Eb6:0.25 G6:1",
         "Ab5:0.5 F5:0.25 R:0.25 C6:0.5 Eb6:0.5 G6:0.75 R:0.25 F6:0.5 C6:0.5", "G#5:0.75 B5:0.25 R:0.5 D#6:0.5 E6:1 R:0.5 B5:0.5",
         "Bb5:0.25 D6:0.25 F6:0.25 R:0.25 G6:0.5 F6:0.5 R:0.5 D6:0.5 Bb5:1", "F6:2 R:1 Eb6:0.5 F6:0.5"]
def play(b, s, ech=True, every=2): RH.bar(b, s); echo(b, s, every) if ech else None
def theme(b, k, ech=True): play(b, THEME[k % 8], ech)
def ph(b, pat, steps, lo=67, off=0, ech=True):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    play(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91)), ech)
ST = {
 "2小節": [("x...x.x.x.......", "0 1 2 3"), ("x.x.x---x-------", "4 3 2 3")],
 "休み": [("....x.x.x.x-----", "0 1 2 4"), ("....x.x.x-------", "3 2 1"), ("....x.x.x.x-----", "1 2 3 5"), ("....x-----------", "4")],
 "まん中": [("........x.x.x---", "0 1 2"), ("x-------x.x.x---", "3 2 1 2"), ("........x.x.x---", "1 2 4"), ("x-----------....", "3")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x---x---", "5 4 3 2 1 0"), ("x-------x-......", "1 0")],
 "たたみ": [("x.x.x-......x-..", "0 1 2 4"), ("x.x.x-..x.x.x---", "2 1 0 1 2 3")],
 "食う": [("x---x.x.x-----..", "2 1 0 1"), ("x.x.x-------..x-", "2 1 0 2")],
 "長い": [("x.x.x-----------", "0 1 2"), ("x---------------", "2"), ("....x.x.x-------", "3 2 4"), ("x-----------....", "3")],
 "3小節": [("x.x.x---x.x.x---", "0 1 2 3 2 4"), ("x.x.x.x.x---x---", "5 4 3 2 1 2"), ("x-----------....", "0")],
}
def line(b, kind, i, off=0, ech=True): pat, st = ST[kind][i % len(ST[kind])]; ph(b, pat, st, 67, off, ech)

BRK = [dict(k="x.....x...x.....", s="....X.......X..o", h="x.x.x.x.x.x.x.x."), dict(k="x.x.......x..x..", s="....X..o.o..X...", h="x.x.x.xxx.x.x.x."),
       dict(k="x.....x.x.......", s="....X.......X.o.", h="x.xxx.x.x.x.x.x."), dict(k="x..x......x.....", s="....X..o....X..X", h="x.x.x.x.x.xxx.x.")]
def brk(b, k, cr=False): G_ = BRK[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def stopall(b):
    for t in SAW + RC: t.bar(b, "R:4")
    RH.bar(b, tape_stop("Bb5", 2, 12) + " R:2"); SUB.bar(b, tape_stop(N(lr(b)), 2, 7) + " R:2"); FXB.add(b, 0, "down", 2); D.set(b, "x" + "." * 15, "X" + "." * 15, "." * 16)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "練習曲":                                        # 始まり: ピアノだけの、まじめで退屈な練習曲（左手のオクターブと右手の分散和音）
        ts = tones(b, 63, 79); RH.bar(b, " ".join(f"{N(ts[q % len(ts)])}:0.5" for q in (0, 1, 2, 3, 2, 1, 2, 3))); lh(b, "x---------------")
        if i == 3: CH[b] = "R:3 " + f"{N(ts[2])}:0.25:{SOL.get((ts[2] - 3) % 12, 'ど')} R:0.75"; FXB.add(b, 3, "pyon", 0.5)
    elif n in ("そわそわ", "にせ2", "みんなでならぶ"):         # 立ち上げ（にせの2つは静かな所へ落とす）
        bass(b); lh(b); cut(b, i); snare_build(D, b, min(3, i * 4 // L)) if i < L - 1 else None
        saw(b, "x.x.x.x.x.x.x.x." if i >= L // 2 else "x---x---x---x---")
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if last and n != "みんなでならぶ": stop_bar(RH, "Eb6", b, 0.0, 2.0, 12); FXB.add(b, 0, "down", 4)
        elif last: FXB.add(b, 3, "riser", 1)
    elif n == "最初に逃げた音":                              # ソロ: ピアノが細かく逃げ回る。グリッチで消える
        brk(b, i, cr=i % 4 == 0); bass(b); lh(b); saw(b, "x-------x---..x-")
        ts = tones(b, 67, 91); j = (i * 2) % max(1, len(ts) - 6)
        s = " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:2"
        play(b, s, every=3) if i % 4 != 3 else (glitch_bar(RH, N(ts[j + 4]), b), FXB.add(b, 0, "glitch", 1))
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: break_crumble(D, b, i)
    elif n in ("追いかけっこ", "追いかけっこ2", "追いかけっこ3", "追いかけっこ4", "つかまえた？"):   # サビ: ブレイクビーツ＋ポンプ、ピアノの芯の旋律を、声が名前で追う
        brk(b, i + 1, cr=i % 4 == 0); bass(b); lh(b); saw(b, "x-------x-..x---" if i % 2 else "x-------x-------"); cut(b, i)
        md = {"追いかけっこ": "2小節", "追いかけっこ2": "下りる", "追いかけっこ3": "休み", "追いかけっこ4": "下りる", "つかまえた？": "たたみ"}[n]
        theme(b, i) if (i < 4 or n in ("追いかけっこ", "追いかけっこ4") and i < 8) else line(b, md, i, off=2)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "glitch", 1)
    elif n in ("譜面台の下", "ピアノの裏", "音符の言いわけ", "かくれんぼ", "もう一回", "前よりいい曲"):   # A・早口・新しい歌
        kd = {"譜面台の下": "休み", "ピアノの裏": "たたみ", "音符の言いわけ": "2小節", "かくれんぼ": "2小節", "もう一回": "食う", "前よりいい曲": "2小節"}[n]
        brk(b, i + 2, cr=i % 8 == 0) if n in ("音符の言いわけ", "前よりいい曲", "ピアノの裏") else kfb_half(D, b, i, cr=i == 0)
        bass(b); lh(b, "x-------........" if i % 2 else "x-------x-------"); line(b, kd, i, off=1, ech=i % 2 == 1); cut(b, i + 1, "x...x...........")
        saw(b, "x-------........", 58) if i % 2 == 0 else None
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("見失う", "夜の音楽室", "ならびなおす"):          # 静か: あと乗りの半分を弱く、ピアノだけが歌う
        put_bar(D, b, {"k": "x.........x.....", "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); lh(b, "x---------------"); line(b, {"見失う": "まん中", "夜の音楽室": "長い", "ならびなおす": "3小節"}[n], i, off=-1, ech=i % 3 == 2)
        if last: FXB.add(b, 0, "up", 4)
    elif n in ("どれみ", "どれみ2", "どれみ3"):                # フック: 声が「ど・れ・み」と音階を歌い、ピアノの短い和音が答える
        brk(b, i, cr=i % 4 == 0); bass(b); saw(b, "x-------x-------"); cut(b, i, "....x.x.....x.x.")
        ts = [m for m in range(63, 80) if (m - 3) % 12 in SOL]; st = (i * 2) % (len(ts) - 4)
        CH[b] = " ".join(f"{N(ts[st + q])}:0.5:{SOL[(ts[st + q] - 3) % 12]}" for q in range(3)) + f" {N(ts[st + 4])}:1:{SOL[(ts[st + 4] - 3) % 12]} R:1.5"
        if i % 2 == 1: RH.bar(b, "R:2 " + " ".join(f"{N(m + 12)}:0.25" for m in ts[st:st + 4]) + f" {N(ts[st + 4] + 12)}:1")
        if last: break_crumble(D, b, i)
    elif n in ("しーっ", "しーっ2"):                         # 止まる: テープストップで落ちて、「しー」
        if i == 0: stopall(b)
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
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass × 本物のピアノ（170・変ホ長調・約4分23秒）。夜の音楽室で、練習曲から音符たちが逃げ出す物語。"
          "ピアノの右手の旋律と短く切る和音、左手のオクターブ、ポンプするスーパーソウ、ブレイクビーツ。ピアノが弾いた音を、声が その音の名前（ど・れ・み）で追いかける。"
          "ピアノだけの練習曲で始まり、最後は音階を上って「ど」で楽譜にもどる。形はくじ（種 7109）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"練習曲": 3.0, "そわそわ": 1.5, "最初に逃げた音": 1.5, "追いかけっこ": 1.5, "譜面台の下": 1.5, "見失う": 2.5, "追いかけっこ2": 1.5,
                                         "ピアノの裏": 1.5, "どれみ": 1.5, "追いかけっこ3": 1.5, "しーっ": 2.0, "かくれんぼ": 1.5, "追いかけっこ4": 1.5, "音符の言いわけ": 1.5,
                                         "にせ2": 1.5, "しーっ2": 2.0, "つかまえた？": 1.5, "もう一回": 1.5, "夜の音楽室": 2.5, "みんなでならぶ": 1.5, "どれみ2": 1.5,
                                         "ならびなおす": 2.5, "どれみ3": 1.5, "前よりいい曲": 1.5, "楽譜にもどる": 2.0},
     swing=0.0, feel="tight", human=0.32)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.16)
from cc_fix import fix as _fix; _fix(sys.argv[1])
