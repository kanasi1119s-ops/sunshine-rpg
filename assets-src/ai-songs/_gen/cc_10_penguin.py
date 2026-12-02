# CC 10「ペンギンの非常ベル」（仮）Penguin Alarm — インスト。キュートコア × ジャージークラブ。4分の4・186・変ホ長調。約4分25秒。
# 2026-12-02 人間「コアキュートで10曲作って」の8曲め。
# 混ぜるもの: ジャージークラブ（はずむ5つのキック「ドッ・ドッ・ドッドッ・ドッ」、短く切る和音、手拍子の連打）。
#   キュートコアの部分は、場面の終わりで刻みが細かく崩れる所と、明るい長調のかわいい音。
# この曲の主役: はねるシンセベース（うなるベース）。旋律もほとんどベースが弾く（人間「曲ごとに1つだけ入れる楽器はメインに」）。
# 形: くじ（form_dice.py --skeleton 5310 262 186 --min-chorus 2）。始まりと終わりは見せた表のとおり:
#   始まり＝上がっていく音（2小節。前に足した）→ いきなり落とす／終わり＝最後の音で終わる。
# 物語: 水族館の閉館後、ペンギンが非常ベルのボタンを押してしまう。警報に合わせて、ペンギンたちがよちよち踊り出す。
# v2（2026-12-02）: 7.39→7.21（ベースを「ねばりのある太い」音に替えたら下がった）。
# v3: ベースは v1 の「うなる」音にもどし、声のようなチョップをポップなベルに替え、非常ベルの高い所を丸くした。
# この曲だけのもの: 「ペンギンの非常ベル」＝声のような丸いパルスが、2つの音を行き来する「ピー・ポー」。ベルが鳴るたびに、
#   2つの音の幅が広がっていく（2度→3度→4度→5度）。最後は、ベルが主音で1回だけ鳴って止まる。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("99", "penguin", "ペンギンの非常ベル（仮）", "Penguin Alarm", 186, 4, "Eb", "major", "キュートコア × ジャージークラブ（インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.08"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
A = ["Ebmaj9", "Abmaj7", "Fm9", "Bb7sus4"]; A2 = ["Cm9", "Abmaj9", "Ebmaj7", "Bb6"]
B = ["Abmaj7#11", "Gm7", "Fm9", "Bb6", "Bmaj7", "Bb7sus4"]; SABI = ["Abmaj9", "Bb6", "Gm7", "Cm9", "Fm9", "Bb7sus4", "Bmaj7", "Db6"]
OTHER = ["Fm9", "Gm7", "Abmaj9", "Amaj7", "Bbm7", "Bmaj7", "Abmaj9", "Bb7sus4"]; QUIET = ["Abmaj7#11", "Gm7", "Fm9", "Ebmaj9"]
NEW = ["Fm9", "Gm7", "Abmaj7#11", "Bb6", "Bmaj7", "Bb7sus4"]; HOOK = ["Ebmaj9", "Bmaj7", "Abmaj9", "Bb7sus4"]
scene("ボタン", 2, "intro", ["Bb7sus4", "Bb7sus4"])        # 0 上がっていく音 → いきなり落とす
scene("よちよち", 16, "verse", A)                         # 1 A 連打→跳ぶ
scene("非常ベル", 8, "chorus", SABI)                       # 2 サビ 食って入る
scene("氷の上", 8, "break", QUIET)                         # 3 静か 4小節のばす
scene("行進", 12, "verse", A2)                             # 4 A 下りてくる
scene("水槽の前", 12, "verse", NEW)                        # 5 新しい歌 低い→跳ぶ
scene("すべる", 8, "verse", A)                             # 6 A 休みからのばす
scene("ペンギン会議", 16, "verse", A2)                     # 7 早口 4小節のばす
scene("赤いランプ", 8, "chorus", OTHER)                    # 8 サビ（別の和音）食って入る
scene("あわてる", 8, "verse", NEW)                         # 9 新しい歌 下りてくる
scene("ベルのフック", 8, "interlude", HOOK)                # 10 フック
scene("非常ベル2", 8, "chorus", SABI)                      # 11 サビ 2小節の句
scene("せまい通路", 8, "verse", A)                         # 12 A たたみかけ
scene("ひと休み", 6, "break", QUIET)                       # 13 静か 3小節の句
scene("止まる", 2, "break", ["Bb7sus4", "Bb7sus4"])        # 14
scene("また押した", 16, "verse", A2)                       # 15 A 4小節のばす
scene("非常ベル3", 8, "chorus", SABI)                      # 16 サビ 下りてくる
scene("ベースのソロ", 12, "solo", HOOK)                    # 17 ソロ（ベース）
scene("係の人", 8, "bridge", B)                            # 18 B 休みからのばす
scene("ごめんなさい", 8, "verse", NEW)                     # 19 新しい歌 3小節の句
scene("ベルのフック2", 12, "interlude", HOOK)              # 20 フック
scene("おやすみの水槽", 11, "bridge", B + ["Abmaj9", "Bb7sus4", "Ebmaj9", "Ebmaj9", "Ebmaj9"])  # 21 B → 最後の音で終わる
SCL = {3, 5, 7, 8, 10, 0, 2}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
BL = S.track("はねるシンセベース（主役・旋律もひく）", "bass", patch="surgeBassCatBass", volume=0.08, mono=True, pan=0, duck=0.15, fx=[LP(3800)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.05, pan=0, duck=0.3)
SIR = S.track("ペンギンの非常ベル（ピー・ポー）", "lead", patch="surgeFormantPulse", volume=0.036, mono=True, pan=0.2, reverb=0.28, fx=[LP(4800), DL(0.75, 0.14, 0.22)])
POP = [S.track(f"はずむ和音{i + 1}（短く切る）", "keys", patch="surgeDnaSeq", volume=0.024, pan=(-0.3, 0.0, 0.3)[i], reverb=0.2, fx=[LP(6000)]) for i in range(3)]
CHP = S.track("ポップなベル（合いの手）", "lead", patch="popBell", volume=0.03, mono=True, pan=-0.22, reverb=0.24, fx=[LP(6400), DL(0.5, 0.12, 0.2)])
PAD = [S.track(f"氷のパッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.02, pan=(-0.32, 0.32)[i], reverb=0.38, duck=0.3, fx=[LP(6200)]) for i in range(2)]
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.3), FXT("効果音2（手拍子・指パッチン・きらめき）", 0.04, -0.1, 0.2)])

def lr(b, lo=27): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def pop(b, pat, c=68): chord_tracks(S, POP, b, pat, c)
def pad(b, c=65): chord_tracks(S, PAD, b, "x---------------", c)
def sub(b, pat="x-------x-------"): SUB.bar(b, grid(pat, lambda i: lr(b, 27)))
WIDE = [2, 3, 5, 7]
def siren(b, w=0, n=2):                                    # ピー・ポー（2つの音を行き来する。幅 w は 2度→3度→4度→5度）
    top = tones(b, 79, 86)[0] if tones(b, 79, 86) else 79; lo_ = top - WIDE[min(3, w)]
    seq = " ".join([f"{N(top)}:1 {N(lo_)}:1"] * n)
    SIR.bar(b, seq + (f" R:{4 - 2 * n:g}" if n < 2 else ""))
# ---- 旋律（ベースが弾く。低い所でもはっきり聞こえるよう、C3〜C4 のあたりで）----
THEME = ["G3:0.5 G3:0.5 Bb3:0.5 Eb4:1 D4:0.5 Bb3:1", "C4:0.75 Bb3:0.75 Ab3:0.5 G3:1 R:1", "F3:0.5 F3:0.5 Ab3:0.5 C4:1 Bb3:0.5 G3:1", "Ab3:3 R:1",
         "Bb3:0.5 Bb3:0.5 C4:0.5 F4:1 Eb4:0.5 C4:1", "D4:0.75 C4:0.75 Bb3:0.5 F3:1 R:1", "F#3:0.5 F#3:0.5 A#3:0.5 D#4:1 C#4:0.5 B3:1", "Bb3:3 R:1"]
def ph(b, pat, steps, lo=46, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or BL).bar(b, grid(pat, lambda i: max(43, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 64))))
ST = {
 "連打": [("x.x.x.x.x-..x-..", "0 0 0 0 5 4"), ("x-.xx-..x-x-....", "3 2 1 0 1"), ("x.x.x.x.x-..x-..", "1 1 1 1 6 4"), ("x-..x-..x-x-x-..", "4 3 2 1 0")],
 "食う": [("x-.xx-..x-.x..x-", "2 1 0 1 2 3"), ("--..x-.xx-......", "3 2 1"), ("x-.xx-..x-.x..x-", "3 2 1 2 3 4"), ("--..x-..x-------", "2 1")],
 "長い": [("x-------x-x-x-..", "0 1 2 4"), ("x---------------", "3"), ("x-------x-x-x-..", "1 2 3 5"), ("x---------------", "4")],
 "下りる": [("x-x-x-x-x-..x-..", "6 5 4 3 2 1"), ("x-..x-..x-------", "3 2 1"), ("x-x-x-x-x-..x-..", "5 4 3 2 1 0"), ("x-------x-......", "1 0")],
 "跳ぶ": [("x-.x....x-x-x-..", "-2 -1 4 3 2"), ("..x-x-.xx-------", "0 1 2 4"), ("x-.x....x-x-x-..", "-1 0 5 4 3"), ("x---------------", "2")],
 "休み": [("....x-.xx-x-....", "0 1 2 3"), ("....x-..x-------", "4 3"), ("....x-.xx-x-....", "1 2 3 4"), ("....x-..x-------", "5 4")],
 "2小節": [("x-.xx-..x-x-x-..", "0 1 2 3 2"), ("x-------x-......", "1 0"), ("x-.xx-..x-x-x-..", "2 3 4 5 4"), ("x---------------", "3")],
 "たたみ": [("x.x.x-..........", "0 1 2"), ("x.x.x-..x.x.x-..", "2 1 0 1 2 3"), ("x.x.x-..........", "1 2 4"), ("x-------........", "3")],
 "3小節": [("x-.xx-..x-x-....", "0 1 2 3"), ("..x-x-.xx-------", "4 3 2 1"), ("x---------......", "0")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 46, off, tr)
def theme(b, k, tr=None, up=0):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    (tr or BL).bar(b, s)

NO = "." * 16
JC = [dict(k="x..x..x.x...x...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="x..x..x...x.x...", s="....X..o....X...", h="x.xxx.x.x.x.xxx."),
      dict(k="x..x..x.x..x.x..", s="....X.......X..X", h="x.x.x.x.x.xxx.x."), dict(k="x..x..x.x...xx..", s="....X..o....X.o.", h="x.x.x.xxx.x.x.x.")]
def jc(b, k, cr=False, claps=False, crumble=False):
    G_ = JC[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})
    if claps:
        for q in (1, 3): FXB.add(b, q, "clap", 0.25)
        FXB.add(b, 3.5, "clap", 0.25)
    if crumble: D.S[b] = D.S[b][:8] + "XoXXoXoX"; D.K[b] = D.K[b][:8] + "x.x...x."; D.H[b] = D.H[b][:8] + "........"
def pogo(b, cr=False): put_bar(D, b, {"k": "x...x...x...x...", "s": "....X.......X...", "h": "..O...O...O...O.", "t": NO, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ボタン":                                      # 上がっていく音 → いきなり落とす
        pad(b, 66); FXB.add(b, 0, "riser", 4); siren(b, 0, 1) if i == 1 else None
        if i == 1: D.set(b, "x...x...x...x...", "x.x.x.x.xxxxXXXX", "." * 16)
    elif n in ("よちよち", "行進", "すべる", "せまい通路", "また押した"):
        (pogo(b, cr=i == 0) if i < 4 else jc(b, i % 4, cr=i % 8 == 0, crumble=last)); sub(b) if i % 2 == 0 else None
        line(b, {"よちよち": "連打", "行進": "下りる", "すべる": "休み", "せまい通路": "たたみ", "また押した": "長い"}[n], i)
        pop(b, "..x...x...x...x." if i % 2 == 0 else "..x..x....x..x..")
        if i % 4 == 3: CHP.bar(b, grid("....x.x.....x-x-", lambda q: tones(b, 72, 86)[(q // 2) % 3]))
        if i == 0 and n in ("よちよち",): FXB.add(b, 0, "impact", 2)
    elif n in ("非常ベル", "非常ベル2", "非常ベル3", "赤いランプ"):   # サビ: ベースの旋律の上で、非常ベルが鳴る。ベルの幅は回ごとに広がる
        w = {"非常ベル": 0, "赤いランプ": 1, "非常ベル2": 2, "非常ベル3": 3}[n]
        jc(b, i % 4, cr=i % 4 == 0, claps=True, crumble=last); sub(b); pad(b, 66); pop(b, "x..x..x...x..x..")
        if i < 4 or n == "非常ベル": theme(b, i)
        else: line(b, {"赤いランプ": "食う", "非常ベル2": "2小節", "非常ベル3": "下りる"}[n], i, off=2)
        if i % 2 == 0: siren(b, w, 2)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("氷の上", "ひと休み"):                      # 静か: ドラムなし。ベースはのばして、パッドと氷
        pad(b, 64); line(b, "長い" if n == "氷の上" else "3小節", i, off=-1); pop(b, "x-------x-------", 66)
        if i >= 2: put_bar(D, b, {"k": "x.......x.......", "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        if i % 4 == 2: CHP.bar(b, grid("x-----x-----x---", lambda q: tones(b, 72, 86)[q // 6 % 3]))
    elif n in ("水槽の前", "あわてる", "ごめんなさい"):
        pogo(b, cr=i == 0) if n == "ごめんなさい" else jc(b, (i + 1) % 4, cr=i % 8 == 0); sub(b) if i % 2 else None
        line(b, {"水槽の前": "跳ぶ", "あわてる": "下りる", "ごめんなさい": "3小節"}[n], i, off=1); pad(b, 64)
    elif n == "ペンギン会議":                              # 早口: チョップがしゃべるように細かく、ベースは4小節のばす
        jc(b, i % 4, cr=i % 8 == 0); line(b, "長い", i)
        CHP.bar(b, grid(("x.x.x.x.x.x.x-..", "x.x.x-..x.x.x-..", "x.x.x.x.x-x-x-..", "x-x-x-x-x-------")[i % 4], lambda q: tones(b, 72, 88)[(q // 2 + i) % 4]))
    elif n in ("ベルのフック", "ベルのフック2"):           # フック: ベースのリフ＋非常ベル＋手拍子の連打
        jc(b, (i + 2) % 4, cr=i % 4 == 0, claps=True, crumble=last); sub(b); theme(b, i * 2 % 8, BL, 0); siren(b, min(3, i // 3), 2)
        if n == "ベルのフック2" and i >= 6: pop(b, "x.xx.x.xx.xx.x.x")
    elif n == "止まる":
        (BL.bar(b, "Eb3:0.25 R:3.75"), FXB.add(b, 0, "down", 4)) if i == 0 else SIR.bar(b, "R:2 Eb6:1 R:1")
        pad(b, 64)
    elif n == "ベースのソロ":                              # ソロ: ベースが 16分で細かくはねる（スラップのように、オクターブを行き来）
        jc(b, i % 4, cr=i % 4 == 0, crumble=i % 4 == 3); sub(b, "x---x---x---x---")
        r = lr(b, 39); BL.bar(b, grid(("x.xxx.x.x.xxx.x.", "xx.x.xx.x.x.xx.x", "x.x.xx.xx.x.x.xx", "x-x-x.x.x.xxx-x-")[i % 4], lambda q: r + (12 if q % 4 == 2 else 7 if q % 8 == 5 else 0)))
        if i % 2 == 1: FXB.add(b, 3, "snap", 0.5)
    elif n == "係の人":                                    # B: 休みからのばす。ライドで少し落ち着く
        put_bar(D, b, {"k": "x.......x.......", "s": "....X.......X...", "h": "." * 16, "t": NO, "c": "." * 16}); D.R.bar(b, "D2:1 D2:1 D2:1 D2:1")
        line(b, "休み", i, off=1); pad(b, 64)
    elif n == "おやすみの水槽":                            # 終わり: B → 最後に、ベルが主音で1回だけ鳴って止まる
        if i < 8: pad(b, 63); line(b, "休み", i, off=1); put_bar(D, b, {"k": "x...............", "s": "........X.......", "h": "x...x...x...x...", "t": NO, "c": ("c" if i == 0 else ".") + "." * 15})
        elif i < 10: BL.bar(b, "Eb3:4" if i == 8 else "R:4"); pad(b, 62) if i == 8 else None
        else: SIR.bar(b, "Eb6:1 R:3" if i == 10 else "R:4")
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。キュートコア × ジャージークラブ（186・変ホ長調・約4分25秒）。閉館後の水族館で、ペンギンが非常ベルを押してしまう物語。"
          "主役は、旋律もひく、はねるシンセベース。はずむ5つのキック、ポップなベルの合いの手。ベルの2つの音の幅が回ごとに広がる「ピー・ポー」がこの曲だけの音。形はくじ（種 5310）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ボタン": 2.5, "よちよち": 2.0, "非常ベル": 2.5, "氷の上": 3.5, "行進": 2.0, "水槽の前": 2.0, "すべる": 2.0, "ペンギン会議": 2.0, "赤いランプ": 2.5,
                                         "あわてる": 2.0, "ベルのフック": 2.5, "非常ベル2": 2.5, "せまい通路": 2.0, "ひと休み": 3.5, "また押した": 2.0, "非常ベル3": 3.0, "ベースのソロ": 2.5,
                                         "係の人": 2.5, "ごめんなさい": 0.5, "ベルのフック2": 3.0, "おやすみの水槽": 2.0, "止まる": 3.0}, swing=0.0, feel="tight", human=0.3)
