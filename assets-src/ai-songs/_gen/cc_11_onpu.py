# CC 11「楽譜から逃げた音符」（仮）The Notes That Ran Off the Score — インスト。キュートコア × いちばん細かいブレイク × ピアノ。4分の4・232・ロ長調。約4分20秒。
# 2026-12-02 人間「コアキュートで10曲作って」の9曲め。
#   見せた表では「プリンの反乱」だったが、これまでの曲（vt3-16「おやつ宣戦布告」）と物語が近いので、題と物語を変えた（音の作りは表のまま）。
# 混ぜるもの: ブレイクコアのいちばん細かい刻み（32分の連打・切り刻んだスネア）と、本物のピアノ（--piano salamander）の和音の連打。
#   ピアノは人間の決まり（右手と左手で弾くイメージ・コード弾きも入れる）どおり、右手の旋律＋右手の和音＋左手のオクターブに分ける。
#   CC01（ピアノだけのキュートコア）とは、ドラムがある・テンポ 232・ロ長調・和音の連打が主、で分ける。
# 形: くじ（form_dice.py --skeleton 5311 258 232 --min-chorus 2）。始まりと終わりは見せた表のとおり:
#   始まり＝ベースだけ（4小節。前に足した）／終わり＝始まりと同じ音（ベースの句）にもどって終わる。
# 物語: ピアノの練習中、退屈な練習曲から音符たちが逃げ出す。追いかけて、つかまえて、楽譜にもどすと、前よりいい曲になっていた。
# v2（2026-12-02）: 7.34。右手の和音の連打を下げ、スネアの 32分の連打とグリッチを弱め、静かな場面を静かに（v1 は −11 で、ほかと同じ大きさだった）。
# この曲だけのもの: 「逃げる音符」＝ 旋律の音が1つずつ、オクターブ上へ跳ねて逃げる（逃げた音は、細かいブレイクの中でこだまする）。
#   場面が進むと逃げる音が増え、「つかまえた」所で全部が元の高さにもどる。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("99", "onpu", "楽譜から逃げた音符（仮）", "The Notes That Ran Off the Score", 232, 4, "B", "major", "キュートコア × ブレイクコア × ピアノ（インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --piano salamander --space room --space-wet 0.11"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
A = ["Bmaj7", "G#m9", "Emaj7#11", "F#6"]; B = ["C#m9", "D#m7", "Emaj9", "Gmaj7", "F#7sus4"]
SABI = ["Emaj9", "F#6", "D#m7", "G#m9", "C#m9", "F#7sus4", "Gmaj7", "A6"]; OTHER = ["C#m9", "D#m7", "Emaj9", "Fmaj7", "F#6", "Gmaj7", "Emaj9", "F#7sus4"]
HALF = ["Emaj9", "D#m7", "C#m9", "Bmaj7"]; QUIET = ["Emaj7#11", "D#m7", "C#m9", "Bmaj7"]; NEW = ["C#m9", "D#m7", "Emaj7#11", "F#6", "Gmaj7", "F#7sus4"]
HOOK = ["Bmaj7", "Gmaj7", "Emaj9", "F#7sus4"]
scene("練習曲", 4, "intro", ["Bmaj7", "G#m9", "Emaj9", "F#7sus4"])      # 0 ベースだけ
scene("逃げた！", 6, "solo", HOOK + HOOK[:2])     # 1 ソロ（上がる音からいきなり落とす）
scene("静かな譜面", 8, "break", QUIET)            # 2 静か まん中から
scene("五線の外", 16, "chorus", OTHER * 2)        # 3 サビ（別の和音）2小節の句
scene("ト音記号", 16, "verse", NEW)               # 4 新しい歌 連打→跳ぶ
scene("立ち上げ1", 6, "pre", ["C#m9", "D#m7", "Emaj9", "F#6", "Gmaj7", "F#7sus4"])  # 5
scene("ピアノのソロ1", 10, "solo", HOOK)           # 6 ソロ
scene("八分音符", 8, "bridge", B)                 # 7 B 食って入る
scene("フック1", 4, "interlude", HOOK)            # 8
scene("ピアノのソロ2", 4, "solo", HOOK)           # 9
scene("休符", 8, "verse", NEW)                    # 10 新しい歌 下りてくる
scene("追いかける", 12, "chorus", SABI + ["Emaj9", "F#6", "Gmaj7", "F#7sus4"])   # 11 サビ 3小節の句
scene("もうすぐ", 8, "chorus", SABI)              # 12 サビ 下りてくる
scene("こだま", 12, "break", QUIET)               # 13 静か 3小節の句
scene("ゆっくり", 16, "chorus", HALF)             # 14 サビ（半分）2小節の句
scene("十六分音符", 10, "verse", NEW)             # 15 新しい歌 たたみかけ
scene("立ち上げ2", 8, "pre", ["C#m9", "D#m7", "Emaj9", "F#6", "Gmaj7", "A6", "Gmaj7", "F#7sus4"])  # 16
scene("つかまえた", 8, "chorus", SABI)            # 17 サビ 下りてくる（逃げた音が全部もどる）
scene("フック2", 8, "interlude", HOOK)            # 18
scene("並べなおす", 12, "verse", NEW)             # 19 新しい歌 休みからのばす
scene("早口1", 4, "verse", A)                     # 20 早口 2小節の句
scene("新しい譜面", 8, "bridge", B)               # 21 B 下りてくる
scene("早口2", 12, "verse", A)                    # 22 早口 連打→跳ぶ
scene("フック3", 12, "interlude", HOOK)           # 23
scene("弾いてみる", 8, "break", QUIET)            # 24 静か まん中から
scene("いい曲", 10, "verse", A + A[:2] + ["Bmaj7", "G#m9", "Emaj9", "F#7sus4"])   # 25 A 食って入る
scene("最後のソロ", 6, "solo", HOOK[:2] + ["Emaj9", "F#7sus4"])   # 26 ソロ
scene("おしまい", 4, "outro", ["Bmaj7", "G#m9", "Emaj9", "Bmaj7"])   # 27 始まりと同じ（ベースの句）で終わる
SCL = {11, 1, 3, 4, 6, 8, 10}
D = S.drumkit(); LY = Lyrics(S)
PIANO = lambda v, pn, rv=0.22: {"volume": v, "pan": pn, "reverb": rv, "sustain": 1.4}
RHM = S.track("ピアノ右手（旋律）", "piano", mono=True, **PIANO(0.07, 0.06))
RHC = [S.track(f"ピアノ右手（和音の連打）{i + 1}", "piano", **PIANO(0.032, 0.1)) for i in range(3)]
LHO = [S.track(f"ピアノ左手（オクターブ）{i + 1}", "piano", **PIANO(0.05, -0.12)) for i in range(2)]
ESC = S.track("逃げる音符（1オクターブ上のこだま）", "lead", patch="surgeKeysAliasGlassPiano2", volume=0.034, mono=True, pan=0.32, reverb=0.36,
              fx=[{"type": "filter", "kind": "lowpass", "freq": 7200, "q": 0.6}, {"type": "delay", "beats": 0.375, "mix": 0.3, "feedback": 0.35}])
BAS = S.track("ベース（指弾き）", "bass", volume=0.21, pan=0, duck=0.25)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.036, 0.1, 0.3), FXT("効果音2（グリッチ・きらめき）", 0.034, -0.1, 0.26)])

def lr(b, lo=35): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def rhc(b, pat, c=68): chord_tracks(S, RHC, b, pat, c)
def lho(b, pat="x-------x-------"): r = lr(b, 35); [t.bar(b, grid(pat, lambda i, k=k: r + 12 * k)) for k, t in enumerate(LHO)]
BW = [("x-..x-.xx-..x-..", "0 4 5 0 2"), ("x---x-x---x-x---", "0 0 4 2 0"), ("x-.xx-..x-.x..x-", "0 2 4 0 5 4"), ("x-------x-x-x---", "0 4 2 a")]
BSTART = ["B1:0.5 R:0.5 B1:0.5 D#2:0.5 F#2:1 A#2:1", "G#1:0.5 R:0.5 G#1:0.5 B1:0.5 D#2:1 F#2:1", "E1:0.5 R:0.5 E1:0.5 G#1:0.5 B1:1 D#2:1", "F#1:2 C#2:1 E2:1"]
def bass(b, k=None, long=False):
    if long: BAS.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, st = BW[(k if k is not None else b) % 4]; walk(S, BAS, b, p_, st, 35, SCL)

THEME = ["F#5:0.5 G#5:0.5 B5:0.5 D#6:1 C#6:0.5 B5:1", "C#6:0.75 B5:0.75 G#5:0.5 F#5:2", "E5:0.5 F#5:0.5 G#5:0.5 C#6:1 B5:0.5 G#5:1", "A#5:3 R:1",
         "G#5:0.5 A#5:0.5 B5:0.5 E6:1 D#6:0.5 C#6:1", "D#6:0.75 C#6:0.75 B5:0.5 A#5:2", "B5:0.5 D6:0.5 F#6:0.5 E6:1 D6:0.5 B5:1", "C#6:3 R:1"]
ESC_N = {"逃げた！": 1, "五線の外": 1, "追いかける": 2, "もうすぐ": 3, "ピアノのソロ1": 2, "ピアノのソロ2": 2}
def escape(b, s, n):
    """旋律 s の音を n 個、1オクターブ上へ逃がす（逃げた音はこだまのトラックで鳴らし、元の所は休み）"""
    toks = [[a, c] for a, c in (t.split(":") for t in s.split())]; idx = [j for j, (a, c) in enumerate(toks) if a != "R"]
    pick = set(idx[1::max(1, len(idx) // max(1, n))][:n]); main, esc = [], []
    for j, (a, c) in enumerate(toks):
        if j in pick: main.append(f"R:{c}"); esc.append(f"{N(midi(a) + 12)}:{c}")
        else: main.append(f"{a}:{c}"); esc.append(f"R:{c}")
    return " ".join(main), " ".join(esc)
def theme(b, k, esc=0, up=0):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    if esc: m_, e_ = escape(b, s, esc); RHM.bar(b, m_); ESC.bar(b, e_)
    else: RHM.bar(b, s)
def ph(b, pat, steps, lo=68, off=0, esc=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    s = grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91))
    if esc: m_, e_ = escape(b, s, esc); RHM.bar(b, m_); ESC.bar(b, e_)
    else: RHM.bar(b, s)
ST = {
 "まん中": [("........x-x-x---", "0 1 2"), ("x-------x-x-x---", "3 2 1 2"), ("........x-x-x---", "1 2 4"), ("x---------------", "3")],
 "2小節": [("x-x-x-.xx---x---", "0 1 2 3 2"), ("x-------x-------", "1 0"), ("x-x-x-.xx---x---", "2 3 4 5 4"), ("x---------------", "3")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x-x-x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x---x---", "3 2 1")],
 "食う": [("x---x-x-x---..x-", "2 1 0 1 2"), ("--..x-x-x-------", "2 1 0"), ("x---x-x-x---..x-", "3 2 1 2 3"), ("--..x-----------", "4")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x---x-x-x-------", "4 3 2 1"), ("x.x.x.x.x---x---", "5 4 3 2 1 0"), ("x-------x-------", "1 0")],
 "3小節": [("x---x-x-x-------", "0 1 2 4"), ("..x-x-x---------", "3 2 1"), ("x---------------", "0")],
 "たたみ": [("x.x.x-..x.x.x-..", "0 1 2 1 2 3"), ("x.x.x-..x.x.x-..", "3 2 1 2 1 0"), ("x.x.x-..x.x.x-..", "1 2 4 3 4 5"), ("x---------------", "2")],
 "休み": [("....x-x-x-------", "0 1 2"), ("....x-x-x-x-----", "3 2 1 2"), ("....x-x-x-------", "1 2 4"), ("....x-----x-----", "3 2")],
 "早口": [("x.x.x.x.x.x.x.x.", "0 1 2 1 2 3 4 3"), ("x.x.x.x.x-x-x---", "5 4 3 2 1 0 1"), ("x.x.x.x.x.x.x.x.", "1 2 3 2 3 4 5 4"), ("x.x.x.x.x-------", "4 3 2 1 0")],
}
def line(b, kind, i, off=0, esc=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 68, off, esc)

# ---- いちばん細かいブレイク（32分の連打と、切り刻んだスネア）----
NO = "." * 16
BK = [dict(k="x.........x.x...", s="....X..o.oo.X.oo", h="x.x.x.x.x.x.x.x."), dict(k="x.x.......x.....", s="....X.oo..o.X.oX", h="xxx.x.x.xxx.x.x."),
      dict(k="x......x..x.....", s="..o.X..oX.oo..X.", h="x.xxx.x.x.xxx.x."), dict(k="x..x......xx....", s="....X.o.X.o.XXoo", h="x.x.xxx.x.x.xxx.")]
def brk(b, k, cr=False, fill=None, ride=False):
    G_ = BK[k % 4]; h = G_["h"]
    if ride: h = "." * 16; D.R.bar(b, "D2:0.5 D2:0.5 F2:0.5 D2:0.5 D2:0.5 D2:0.5 F2:0.5 D2:0.5")
    put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": h, "t": NO, "c": ("c" if cr else ".") + "." * 15})
    if fill == "chop": D.S[b] = D.S[b][:8] + "XXoXXXoX"; D.K[b] = D.K[b][:8] + "x..x...."; D.H[b] = D.H[b][:8] + "........"
    elif fill == "snare32": D.S[b] = D.S[b][:12] + "oXoX"; D.H[b] = D.H[b][:12] + "...."
def half(b, cr=False): put_bar(D, b, {"k": "x.......x.......", "s": "........X.......", "h": "x...x...x...x...", "t": NO, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "練習曲": BAS.bar(b, BSTART[i]); FXB.add(b, 0, "riser", 4) if i == 2 else None
    elif n == "おしまい":                                   # 終わり: 始まりと同じベースの句。ピアノの左手がそっと重なる
        BAS.bar(b, BSTART[i] if i < 3 else "B1:4"); lho(b, "x---------------") if i == 3 else None
        if i == 0: D.cym(b, "C2:4")
    elif n in ("逃げた！", "ピアノのソロ1", "ピアノのソロ2", "最後のソロ"):   # ソロ: ピアノの右手が細かく駆ける。音符が上へ逃げる
        brk(b, i % 4, cr=i % 4 == 0, fill="snare32" if i % 4 == 3 else None); bass(b, i); lho(b, "x---x---x---x---")
        ts = tones(b, 68, 92); j = (i * 2) % max(1, len(ts) - 7); s = " ".join(f"{N(ts[j + (0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5)[q]])}:0.25" for q in range(12)) + f" {N(ts[j + 6])}:1"
        m_, e_ = escape(b, s, ESC_N.get(n, 2)); RHM.bar(b, m_); ESC.bar(b, e_)
        if n == "逃げた！" and i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("静かな譜面", "こだま", "弾いてみる"):       # 静か: ピアノの和音をのばすだけ。逃げた音のこだまが残る
        rhc(b, "x---------------", 66); lho(b, "x---------------"); bass(b, long=True)
        if i >= 2: put_bar(D, b, {"k": "x.......x.......", "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        line(b, {"静かな譜面": "まん中", "こだま": "3小節", "弾いてみる": "まん中"}[n], i, off=-1, esc=1 if n == "こだま" else 0)
    elif n in ("五線の外", "追いかける", "もうすぐ", "つかまえた"):   # サビ: 右手の和音の連打（16分）＋旋律。つかまえた所で、逃げた音が全部もどる
        brk(b, i % 4, cr=i % 4 == 0, fill="chop" if last else None, ride=n == "つかまえた"); bass(b, i); lho(b)
        rhc(b, ("x.xx.x.xx.xx.x.x", "x.x.xx.x.x.xx.x.")[i % 2] if n != "つかまえた" else "x-------x-------", 70)
        esc = 0 if n == "つかまえた" else ESC_N.get(n, 1)
        if i < 4 or n == "つかまえた": theme(b, i, esc, 12 if n == "つかまえた" and i >= 4 else 0)
        else: line(b, {"五線の外": "2小節", "追いかける": "3小節", "もうすぐ": "下りる"}[n], i, off=2, esc=esc)
        if n == "つかまえた" and i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1)
    elif n in ("ト音記号", "休符", "十六分音符", "並べなおす"):
        brk(b, (i + 1) % 4, cr=i % 8 == 0); bass(b, i); lho(b, "x-------x-------")
        rhc(b, "....x-......x-..", 68); line(b, {"ト音記号": "連打", "休符": "下りる", "十六分音符": "たたみ", "並べなおす": "休み"}[n], i, esc=1 if i % 4 == 2 else 0)
    elif n in ("立ち上げ1", "立ち上げ2"):
        bass(b, i); rhc(b, ("x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx")[0 if i < L // 2 else 1], 68); lho(b, "x---x---x---x---")
        D.set(b, "x...x...x...x...", ("x.......x.......", "x...x...x...x...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx")[min(3, i * 4 // L)], "." * 16)
        if i == L - 4: FXB.add(b, 0, "riser", 4)
    elif n in ("八分音符", "新しい譜面"):
        brk(b, i % 4, cr=i == 0, ride=True); bass(b, i); lho(b); rhc(b, "x---x---x---x---", 67); line(b, "食う" if n == "八分音符" else "下りる", i, off=1)
    elif n in ("フック1", "フック2", "フック3"):           # フック: 右手の和音の連打だけで旋律を作る（いちばん上の音が旋律）
        brk(b, (i + 2) % 4, cr=i % 4 == 0, fill="chop" if last else None); bass(b, i); lho(b)
        rhc(b, "x.xx.x..x.xx.x..", 72); theme(b, i * 2, 0, 12) if n == "フック3" and i >= 6 else None
    elif n == "ゆっくり":                                  # サビ（半分の速さ）
        half(b, cr=i % 8 == 0); bass(b, long=True); lho(b, "x---------------"); rhc(b, "x-------x-------", 67); line(b, "2小節", i, off=1)
    elif n in ("早口1", "早口2"):
        brk(b, i % 4, cr=i % 8 == 0, fill="snare32" if i % 4 == 3 else None); bass(b, i); lho(b, "x-------x-------"); line(b, "早口" if i % 2 == 0 else ("2小節" if n == "早口1" else "連打"), i)
    elif n == "いい曲":                                    # A: 楽譜にもどした音符で、前よりいい曲（逃げない）
        brk(b, i % 4, cr=i % 8 == 0); bass(b, i); lho(b); rhc(b, "x-----x-----x---", 68); line(b, "食う", i, off=1)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。キュートコア × いちばん細かいブレイク × 本物のピアノ（232・ロ長調・約4分20秒）。練習曲から逃げ出した音符を、追いかけてつかまえる物語。"
          "ピアノは右手の旋律・右手の和音の連打・左手のオクターブ。旋律の音が1オクターブ上へ逃げてこだまする「逃げる音符」がこの曲だけの形。形はくじ（種 5311）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"練習曲": 3.0, "逃げた！": 2.5, "静かな譜面": 1.5, "五線の外": 2.5, "ト音記号": 2.0, "立ち上げ1": 2.0, "ピアノのソロ1": 2.5, "八分音符": 2.0,
                                         "フック1": 2.5, "ピアノのソロ2": 2.5, "休符": 2.0, "追いかける": 2.5, "もうすぐ": 2.5, "こだま": 1.5, "ゆっくり": 2.0, "十六分音符": 2.0,
                                         "立ち上げ2": 2.0, "つかまえた": 3.0, "フック2": 2.5, "並べなおす": 2.0, "早口1": 2.0, "新しい譜面": 2.0, "早口2": 2.0, "フック3": 3.0,
                                         "弾いてみる": 1.5, "いい曲": 2.0, "最後のソロ": 2.5, "おしまい": 3.0}, swing=0.0, feel="pushed", human=0.32)
