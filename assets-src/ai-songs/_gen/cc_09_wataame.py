# CC 09「わたあめ流星群」（仮）Cotton Candy Meteor Shower — インスト。キュートコア × トランス。4分の4・200・ハ長調。218小節・約4分22秒。
# 2026-12-02 人間「コアキュートで10曲作って」の7曲め。
# 混ぜるもの: トランス（4つ打ちのキック、8分ウラで転がるベース、16分で回るアルペジオ、ふくらむスーパーソウ、長い立ち上げ）。
#   キュートコアの部分は、ドロップの中で 4つ打ちがブレイクに崩れて、また 4つ打ちにもどる所。
# 形: くじ（form_dice.py --skeleton 5309 262 200 --min-chorus 2）。始まりと終わりは見せた表のとおり:
#   始まり＝シンセのソロ（トランスのリードだけで4小節。前に足した）／終わり＝フェードアウト（最後のドロップを 2小節縮めて、後奏を足した）。
# 物語: 夏祭りの帰り道、わたあめを持ったまま空を見上げると、流れ星がたくさん降ってくる。
# v2（2026-12-02）: 7.02。始まりのリードだけが -28 と小さく、場面ごとの大きさが −9〜−15 とばらついた → 始まりにパッドとベース、場面の大きさをそろえ、リードとスーパーソウの高い所を丸く。
# v3（2026-12-02）: v1 7.02・v2 7.01。トランスのリード・アルペジオ・スーパーソウを、明るく抜けるリード・現代的なプラック・明るいパッドに替え、始まりにアルペジオも足した。
# この曲だけのもの: 「流れ星」＝ 3オクターブを 32分で一気にすべり落ちるベルの音。場面が進むほど 1小節に降る数が増え、
#   最後のドロップでは、星がアルペジオの代わりになって降りつづける。わたあめのパッドは、星が落ちるたびに少しふくらむ（ダッキングの逆）。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("99", "wataame", "わたあめ流星群（仮）", "Cotton Candy Meteor Shower", 200, 4, "C", "major", "キュートコア × トランス（インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space hall --space-wet 0.12"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
A = ["Cadd9", "Am9", "Fmaj7#11", "G6"]; A2 = ["Em7", "Am9", "Fmaj9", "G7sus4"]
B = ["Dm9", "Em7", "Fmaj9", "Abmaj7", "Bb6", "G7sus4"]; HALF = ["Fmaj9", "G6", "Em7", "Am9", "Dm9", "G7sus4", "Abmaj7", "Bb6"]
OTHER = ["Am9", "Fmaj9", "Cadd9", "G6", "Ebmaj7", "Fmaj9", "Abmaj7", "G7sus4"]; QUIET = ["Fmaj7#11", "Em7", "Dm9", "Cadd9"]
NEW = ["Dm9", "Em7", "Fmaj7#11", "G6", "Abmaj7", "G7sus4"]; HOOK = ["Am9", "Fmaj9", "Cadd9", "Gsus4"]; DROP = ["Am9", "Fmaj9", "Cadd9", "G6"]
scene("見上げる", 4, "intro", ["Cadd9", "Cadd9", "Fmaj7#11", "G7sus4"])   # 0 シンセのソロ
scene("ひとつめの星", 12, "interlude", HOOK)    # 1 フック（ベースから入る）
scene("屋台の灯り", 12, "verse", NEW)            # 2 新しい歌 まん中から
scene("帰り道", 12, "break", QUIET)              # 3 静か 3小節の句
scene("浴衣", 12, "verse", A)                    # 4 A 食って入る
scene("止まる", 1, "break", ["G7sus4"])          # 5
scene("降りはじめ", 6, "drop", DROP)             # 6 ドロップ
scene("手をのばす", 12, "verse", A2)             # 7 A 休みからのばす
scene("ゆっくりの夜空", 8, "chorus", HALF)        # 8 サビ（半分）下りてくる
scene("わたあめ", 8, "verse", A)                 # 9 A 3小節の句
scene("流星群", 8, "drop", DROP)                 # 10 ドロップ
scene("願いごと", 16, "chorus", OTHER)            # 11 サビ（別の和音）連打→跳ぶ
scene("金魚すくい", 6, "verse", NEW)             # 12 新しい歌 下りてくる
scene("ゆっくりの夜空2", 8, "chorus", HALF)       # 13 サビ（半分）3小節の句
scene("花火のあと", 6, "bridge", B)              # 14 B 連打→跳ぶ
scene("指さす", 4, "verse", A[:4])               # 15 A 下りてくる
scene("願いごと2", 12, "chorus", OTHER[:8] + ["Am9", "Fmaj9", "Ebmaj7", "G7sus4"])   # 16 サビ（別の和音）低い→跳ぶ
scene("立ち上げ", 8, "pre", ["Dm9", "Em7", "Fmaj9", "G6", "Abmaj7", "Bb6", "Abmaj7", "G7sus4"])  # 17
scene("ためいき", 6, "verse", NEW)               # 18 新しい歌 下りてくる
scene("にせの立ち上げ", 6, "pre", ["Dm9", "Em7", "Fmaj9", "Fmaj9", "G7sus4", "G7sus4"])  # 19
scene("かぞえる", 4, "verse", A2)                # 20 A 連打→跳ぶ
scene("ドロップ2", 8, "drop", DROP)              # 21
scene("星の川", 16, "bridge", B + B + ["Fmaj9", "Ebmaj7", "Fmaj9", "G7sus4"])  # 22 B 食って入る
scene("最後のフック", 8, "interlude", HOOK)      # 23 フック
scene("家の前", 12, "verse", A)                  # 24 A まん中から
scene("降りつづける", 5, "drop", DROP)            # 25 ドロップ（星がアルペジオの代わり）
scene("後奏", 8, "outro", ["Fmaj9", "G6", "Am9", "Fmaj9", "Fmaj9", "G6", "Cadd9", "Cadd9"])   # 26 フェードアウト
SCL = {0, 2, 4, 5, 7, 9, 11}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
LEAD = S.track("明るく抜けるリード（旋律）", "lead", patch="surgeTropics", volume=0.056, mono=True, pan=0.02, reverb=0.3, fx=[LP(5200), DL(0.75, 0.18, 0.3)])
STAR = S.track("流れ星（すべり落ちるベル）", "lead", patch="surgeBell1", volume=0.03, mono=True, pan=0.34, reverb=0.44, fx=[LP(7800), DL(0.5, 0.22, 0.3)])
ARP = S.track("16分のアルペジオ", "lead", patch="modernPluck", volume=0.028, mono=True, pan=-0.28, reverb=0.26, fx=[LP(6400), DL(0.75, 0.16, 0.25)])
RW = S.track("80年代風のきらめき（もう1つの旋律）", "lead", patch="surgeRetroWave", volume=0.044, mono=True, pan=-0.1, reverb=0.3, fx=[LP(6600)])
SAW = [S.track(f"明るいパッド{i + 1}", "pad", patch="surgePadBright", volume=0.02, pan=(-0.45, 0.45, 0)[i], reverb=0.3, duck=0.5, fx=[LP(4800)]) for i in range(3)]
CAN = [S.track(f"わたあめのパッド{i + 1}", "pad", patch="surgePadHineVertigo", volume=0.022, pan=(-0.35, 0.35)[i], reverb=0.4, duck=0.2, fx=[LP(6200)]) for i in range(2)]
BAS = S.track("転がるベース（8分ウラ）", "bass", patch="surgeBassAnalogBassImaged", volume=0.062, pan=0, duck=0.45, fx=[LP(3000)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.05, pan=0, duck=0.45)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.36), FXT("効果音2（きらめき・星の音）", 0.034, -0.1, 0.36)])

def lr(b, lo=28): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def saw(b, pat="x---------------", c=68): chord_tracks(S, SAW, b, pat, c)
def candy(b, c=66): chord_tracks(S, CAN, b, "x---------------", c)
RL = [("..x-..x-..xx..x-", [0, 0, 0, 12, 7]), ("x..x..x...x-..x-", [0, 12, 7, 0, 10]), ("..x-.xx-..x-..xx", [0, 7, 12, 0, 12, 7]), (".x.x..x-.x.x..x-", [0, 12, 0, 7, 0, 12])]
def roll(b, oct_=False):                                   # 転がるベース: トランスの8分ウラを土台に、小節ごとに形と音の動きを変える（ほかの曲の「ウラ打ちだけ」と分ける）
    pat, iv = RL[(b + (2 if oct_ else 0)) % 4]; k = [0]
    def p(i): v = lr(b) + iv[k[0] % len(iv)]; k[0] += 1; return v
    BAS.bar(b, grid(pat, p))
def sub(b): SUB.bar(b, grid("x---x---x---x---", lambda i: lr(b, 28)))
def arp(b, k=0, step=0.25):
    ts = tones(b, 64, 88); path = ts + ts[-2:0:-1]; n = int(4 / step)
    ARP.bar(b, " ".join(f"{N(path[(q + k * 3) % len(path)])}:{step:g}" for q in range(n)))
def stars(b, n=1, at=0.0):                                 # 流れ星: 3オクターブを 32分で一気に下りる（n 個）
    ts = [m for m in tones(b, 60, 98)][::-1]; out = []; t = 0.0
    for q in range(n):
        st = at + q * (4 / max(1, n))
        if st + 1 > 4 + 1e-6: break
        if st > t: out.append(f"R:{st - t:g}")
        seg = ts[:8]; out += [f"{N(m)}:0.125" for m in seg]; t = st + 1.0
        FXB.add(b, st, "kiradn", 1)
    if t < 4: out.append(f"R:{4 - t:g}")
    STAR.bar(b, " ".join(out))

THEME = ["E6:1 D6:0.5 C6:0.5 G6:1.5 E6:0.5", "D6:1 C6:0.5 A5:0.5 C6:2", "C6:1 B5:0.5 A5:0.5 E6:1.5 D6:0.5", "D6:3 R:1",
         "A5:1 G5:0.5 F5:0.5 C6:1.5 A5:0.5", "G5:1 A5:0.5 C6:0.5 E6:2", "Eb6:1 D6:0.5 C6:0.5 Bb5:1.5 Ab5:0.5", "G5:3 R:1"]
def ph(b, pat, steps, lo=67, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or LEAD).bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 88)))
ST = {
 "まん中": [("........x-x-x---", "0 1 2"), ("x-------x-x-x---", "3 2 1 2"), ("........x-x-x---", "1 2 4"), ("x---------------", "3")],
 "3小節": [("x---x-x-x-------", "0 1 2 4"), ("..x-x-x---------", "3 2 1"), ("x---------------", "0")],
 "食う": [("x---x-x-x---..x-", "2 1 0 1 2"), ("--..x-x-x-------", "2 1 0"), ("x---x-x-x---..x-", "3 2 1 2 3"), ("--..x-----------", "4")],
 "休み": [("....x-x-x-------", "0 1 2"), ("....x-x-x-x-----", "3 2 1 2"), ("....x-x-x-------", "1 2 4"), ("....x-----x-----", "3 2")],
 "下りる": [("x-x-x-x-x---x---", "6 5 4 3 2 1"), ("x---x-x-x-------", "4 3 2 1"), ("x-x-x-x-x---x---", "5 4 3 2 1 0"), ("x-------x-------", "1 0")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x-x-x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x---x---", "3 2 1")],
 "跳ぶ": [("x-.x----x-x-x---", "-3 -2 3 2 1"), ("..x-x-x-x-------", "0 1 2 4"), ("x-.x----x-x-x---", "-2 -1 4 3 2"), ("x---------------", "2")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off, tr)
def theme(b, k, tr=None, up=0):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    (tr or LEAD).bar(b, s)

NO = "." * 16
def four(b, cr=False, open_=True): put_bar(D, b, {"k": "x...x...x...x...", "s": "....X.......X...", "h": "..O...O...O...O." if open_ else "x.x.x.x.x.x.x.x.", "t": NO, "c": ("c" if cr else ".") + "." * 15})
BRK = [dict(k="x.........x.....", s="....X..o.o..X..o", h="x.x.x.x.x.x.x.x."), dict(k="x.x.......x.....", s="....X.o...o.X.oo", h="x.xxx.x.x.xxx.x.")]
def crumble(b, k, cr=False): G_ = BRK[k % 2]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})
def half(b, cr=False): put_bar(D, b, {"k": "x.......x.......", "s": "........X.......", "h": "x...x...x...x...", "t": NO, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "見上げる":                                    # 始まり: トランスのリードだけ（シンセのソロ）
        LEAD.bar(b, ("C6:0.5 E6:0.5 G6:1 E6:0.5 D6:0.5 C6:1", "D6:1.5 E6:0.5 C6:2", "A5:0.5 C6:0.5 F6:1 E6:0.5 D6:0.5 C6:1", "B5:2 R:1 G5:1")[i])
        candy(b, 68); saw(b, "x---------------", 66); arp(b, i, 0.5); BAS.bar(b, grid("x-------x-------", lambda q: lr(b)))   # v2/v3: リードだけだと小さすぎた → パッド・アルペジオ・ベースを下に
        if i == 3: stars(b, 1, 2.0)
    elif n in ("ひとつめの星", "最後のフック"):            # フック: ベースから入って、4つ打ちが加わる
        roll(b); (four(b, cr=i == 4) if i >= 4 or n == "最後のフック" else None); arp(b, i) if i >= 2 else None
        theme(b, i, RW, 12 if n == "最後のフック" else 0) if i >= 4 else None; stars(b, 1 if n == "ひとつめの星" else 2, 1.0) if i % 4 == 3 else None
        if i >= 8: saw(b, "x-------x-------")
    elif n in ("屋台の灯り", "金魚すくい", "ためいき"):
        four(b, cr=i == 0, open_=False); roll(b); candy(b, 64); line(b, "まん中" if n == "屋台の灯り" else "下りる", i, off=1)
    elif n == "帰り道":                                    # 静か: ドラムなし、パッドとアルペジオ
        candy(b, 63); BAS.bar(b, grid("x---------------", lambda q: lr(b))); arp(b, i, 0.5); line(b, "3小節", i, off=-1); saw(b, "x---------------", 64)
        if i >= 2: put_bar(D, b, {"k": "x.......x.......", "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        if i % 3 == 2: stars(b, 1, 2.0)
    elif n in ("浴衣", "手をのばす", "わたあめ", "指さす", "かぞえる", "家の前"):
        four(b, cr=i % 8 == 0); roll(b); arp(b, i) if i % 2 else None
        line(b, {"浴衣": "食う", "手をのばす": "休み", "わたあめ": "3小節", "指さす": "下りる", "かぞえる": "連打", "家の前": "まん中"}[n], i)
        if i % 4 == 3: stars(b, 1, 2.5)
    elif n == "止まる":
        LEAD.bar(b, "G5:0.25 R:3.75"); FXB.add(b, 0, "down", 4); candy(b, 64)
    elif n in ("降りはじめ", "流星群", "ドロップ2", "降りつづける"):   # ドロップ: 4つ打ち → 途中でブレイクに崩れる → もどる。星が降る
        (crumble(b, i, cr=i % 4 == 0) if i % 4 in (2, 3) else four(b, cr=i % 4 == 0)); roll(b, oct_=True); sub(b); saw(b, "x--x--x-..x-x---", 70)
        nstar = {"降りはじめ": 1, "流星群": 2, "ドロップ2": 2, "降りつづける": 4}[n]; stars(b, nstar, 0.0)
        if n != "降りつづける": arp(b, i); theme(b, i, LEAD, 12 if n == "ドロップ2" else 0)
        else: theme(b, i + 4, RW, 12)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
    elif n in ("ゆっくりの夜空", "ゆっくりの夜空2"):     # サビ（半分の速さ）
        half(b, cr=i == 0); BAS.bar(b, grid("x-------x-------", lambda q: lr(b))); candy(b, 66); saw(b)
        line(b, "下りる" if n == "ゆっくりの夜空" else "3小節", i, off=1)
        if i % 2 == 1: stars(b, 1, 2.0)
    elif n in ("願いごと", "願いごと2"):                  # サビ（別の和音）: いちばん明るい
        four(b, cr=i % 4 == 0); roll(b, oct_=True); sub(b); saw(b, "x-------x-------"); candy(b, 68); arp(b, i)
        theme(b, i) if i < 4 or (n == "願いごと" and 8 <= i < 12) else line(b, "連打" if n == "願いごと" else "跳ぶ", i, off=2)
        if i % 4 == 2: stars(b, 2, 0.5)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("花火のあと", "星の川"):
        four(b, cr=i % 8 == 0, open_=False); roll(b); candy(b, 64); line(b, "連打" if n == "花火のあと" else "食う", i, off=1, tr=RW if i % 2 else None)
        if i % 4 == 1: stars(b, 1, 1.5)
    elif n in ("立ち上げ", "にせの立ち上げ"):
        candy(b, 66); roll(b); arp(b, i)
        if n == "立ち上げ" or i < 4: D.set(b, "x...x...x...x...", ("....x.......x...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxx")[min(3, i // 2)], "." * 16)
        if i == L - 4: FXB.add(b, 0, "riser", 4)
        if n == "にせの立ち上げ" and i == 4: FXB.add(b, 0, "down", 4)
    elif n == "後奏":                                      # 終わり: 星だけが降りつづけて、フェードアウト
        candy(b, 64); stars(b, 2 if i < 6 else 1, 0.5); arp(b, i, 0.5) if i < 6 else None
        if i < 4: four(b, cr=i == 0, open_=False); roll(b)
FXB.write()
S.fade_out = 12
S.desc = ("仮: インスト。キュートコア × トランス（200・ハ長調・約4分22秒）。夏祭りの帰り道、わたあめを持って流れ星を見上げる物語。"
          "明るく抜けるリード、16分のアルペジオ、転がるベース、明るいパッド。3オクターブを一気にすべり落ちる「流れ星」のベルがこの曲だけの音。形はくじ（種 5309）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"見上げる": 10.0, "ひとつめの星": 1.0, "屋台の灯り": 3.0, "帰り道": 5.5, "浴衣": 0.5, "止まる": 2.0, "降りはじめ": 1.5, "手をのばす": 0.5, "ゆっくりの夜空": 3.0, "わたあめ": 0.5, "流星群": 1.5, "願いごと": 1.0, "金魚すくい": 3.0, "ゆっくりの夜空2": 3.0, "花火のあと": 3.0, "指さす": 0.5, "願いごと2": 1.0, "立ち上げ": 2.0, "ためいき": 2.0, "にせの立ち上げ": 2.5, "かぞえる": 0.5, "ドロップ2": 1.5, "星の川": 3.0, "最後のフック": 1.0, "家の前": 0.5, "降りつづける": 1.5, "後奏": 3.0}, swing=0.0, feel="pushed", human=0.3)
