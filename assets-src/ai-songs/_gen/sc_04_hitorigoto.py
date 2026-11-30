# SC 04「始発前のひとりごと」（仮）Monologue Before the First Train — 重音テト（ウィスパー）のボカロ。アコギ × ローファイ・ヒップホップ。4分の4・80・イ長調。94小節・約4分42秒。
# 2026-11-30 人間「これらで曲を作って」（楽譜3つ。これは 2つめ: Transcription - ScreenRecording 2026-11-30 05:14・13小節・80 BPM・シャープ4つ。Vocal・Ac. Guitar）
#   3つの楽譜の時刻から「夜明けの3曲」にした（これは 5:14）。楽譜に歌があるので、テトの歌入りにした。
# 楽譜から読みとった素材（人間が作ったもの。この曲の芯）:
#   ・歌: B3 の16分の連打（話すような）に、C#4・A3・G#3 がまざる。終わりで E4・F#4・G#4 へ上がる
#   ・アコギ: 16分のかき鳴らし。E と B（I と V）の行き来。休みをはさんで、低い弦と高い和音を弾き分ける
#   → テトの音域（A3〜F#5）に合わせて、ホ長調から5度上のイ長調にした（楽譜の B3 の連打 → E4 の連打）
# 形: くじ（form_dice.py --skeleton 514 270 80）。始まり＝効果音ひとつ → すぐAメロ／終わり＝だんだん楽器が抜けて、1つだけ残る（アコギ）。
#   場面: A → サビ → 立ち上げ → ドロップ（歌なし） → サビ2（1小節の短い句） → 止まる → アコギのソロ → A2 → 倍の速さ → サビ3 → 後奏
# 物語: 5時14分。眠れないまま朝になった。駅のホームのベンチ、自販機の明かり。きのう言えなかった言葉が、ポケットの中でまだあたたかい。
#   だれも聞いていないから、小さな声で言い直してみる。「きのうの自分」をたたんでポケットにしまう。いちばんの電車が、町のふたをあける。
# この曲だけのもの: Aメロは楽譜どおり「アコギと歌だけ」。ひとりごとなので、伴奏がほとんどない。サビ2 のあとで全部が2小節止まり、
#   アコギのソロ（言葉にならない所）になる。最後は楽器が1つずつ抜けて、アコギだけが残る（ホームにひとり）。
# 歌詞: 曲名の言葉（始発前・ひとりごと）は歌わない。
from kp10_lib import *
from vp25_lib import midi
import gtr2_lib as G2
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("66", "hitorigoto", "始発前のひとりごと（仮）", "Monologue Before the First Train", 80, 4, "A", "major", "アコギ × ローファイ・ヒップホップ（ボカロ）")
S.kit = "naked"; S.flags = "--bass finger --guitar shiny-acoustic " + S.flags + " --space room --space-wet 0.12"
KA = Key("A", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

A, EG, FM, DM, CM, BM = "A", "E/G#", "F#m7", "Dmaj7", "C#m7", "Bm7"
CHO = [DM, "E/D", CM, FM, BM, "Dm6", "A/C#", BM, "E7sus4", "E"]
scene("ホーム", 8, "verse", [A, EG, A, EG, A, EG, FM, "E"])
scene("サビ1", 10, "chorus", CHO)
scene("立ち上げ", 6, "pre", [BM, CM, DM, "E/D", CM, "E7sus4"])
scene("ドロップ", 12, "drop", [A, EG, FM, DM] * 3)
scene("サビ2", 8, "chorus", [DM, "E/D", CM, FM, BM, "Dm6", "A/C#", "E7sus4"])
scene("止まる", 2, "bridge", ["E7sus4", "E7sus4"])
scene("アコギのソロ", 8, "bridge", [A, EG, FM, DM] * 2)
scene("新聞のバイク", 12, "verse", [A, EG, A, EG, FM, "E", DM, CM, BM, "E", A, A])
scene("倍の速さ", 16, "pre", [A, EG, FM, DM] * 4)
scene("サビ3", 8, "chorus", [DM, "E/D", CM, FM, BM, "Dm6", "A/C#", "E7sus4"])
scene("後奏", 4, "outro", [A, EG, FM, A])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22
SCL = {9, 11, 1, 2, 4, 6, 8}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
SOFT = [{"type": "eq", "low": 0, "mid": 0, "high": -2.5}]                     # アコギはやわらかく（banned-sounds.md 20）
AG = lambda v, pn, rv=0.15: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.3, "bright": -0.4, "reverb": rv, "fx": SOFT}
GL = [S.track(f"Lアコギ{i + 1}弦め", "guitar", **AG(0.11, -0.45)) for i in range(6)]
GR = [S.track(f"Rアコギ{i + 1}弦め", "guitar", **AG(0.085, 0.5)) for i in range(6)]
SOLO = S.track("アコギのソロ（単音）", "guitar", **{**AG(0.16, 0.08, 0.22), "sustain": 1.0})
EPC = [S.track(f"電子ピアノ（やわらかい和音）{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.04, pan=(-0.25, 0.25, 0)[i], reverb=0.25, fx=[LP(3800)]) for i in range(3)]
MBX = S.track("オルゴール（ドロップのフック）", "lead", patch="kfbMusicBox", volume=0.05, pan=0.2, reverb=0.3, fx=[LP(6500), DL(0.75, 0.18, 0.28)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.022, pan=(-0.35, 0.35)[i], reverb=0.4, fx=[LP(4200)]) for i in range(2)]
BASS = S.track("エレキベース（録音・指弾き）", "bass", volume=0.18, pan=0, duck=0.1, fx=[{"type": "eq", "low": 1, "mid": 1.5, "midHz": 800, "high": 0}])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.045, 0.1, 0.3), FXT("効果音の重ね2（針の音・きらめき）", 0.04, -0.15, 0.35)])
SL, SR = G2.Strummer(GL, S, 514), G2.Strummer(GR, S, 1514); SL.gap = SR.gap = 0.02

# ================= アコギ（楽譜の16分のかき鳴らしを元に）=================
GP = {"score": "D..uDudud..uDu-.",       # 楽譜の 4〜6 小節め: 休みをはさんで弾く
      "score2": "D.du..duD.du-ud.",
      "full": "D-du-uduD-du-udu",        # サビ: 16分で振りつづける
      "drop": "DudUd.duDudUd-du",        # ドロップ: 楽譜の 8〜10 小節め（いちばん細かい所）
      "half": "D-------D-----du",
      "ring": "D---------------"}
TRI = [None]
def gl(b, key): SL.bar(b, GP[key], G2.open_shape(S.chords[b]), feel=16)
def gr(b, key): c = S.chords[b]; TRI[0] = G2.triad(c.split("/")[0], TRI[0], top_lo=66, top_hi=74, groups=((2, 3, 4), (3, 4, 5))); SR.bar(b, GP[key], TRI[0], feel=16)


def bass(b, pat, steps): walk(S, BASS, b, pat, steps, 33, SCL)
def epc(b, pat, center=64): chord_tracks(S, EPC, b, pat, center)
def pad(b, center=62): chord_tracks(S, PAD, b, "x---------------", center)
BP = [("x-----x-..x-x---", "0 0 2 1"), ("x--x--x---x-..x-", "0 0 4 2 1"), ("x-----x---x--x-x", "0 2 4 a 0"), ("x-------x-x-----", "0 4 2")]

# ================= ドラム（ブーンバップ。はね 16分）=================
DR = {
    "boom": [dict(k="X......x..X.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...X..x..", s="....X..o....X...", h="x.x.x.xxx.x.x.xO")],
    "rim": [dict(k="X.........x.....", s="....o.......o...", h="..x...x...x...x."), dict(k="X.......x.......", s="....o.......o..o", h="..x...x...x..xx.")],
    "dbl": [dict(k="X.....x.X.x.....", s="....X.......X...", h="xxXxxxXxxxXxxxXx"), dict(k="X.....x.X.....x.", s="....X..o....X.o.", h="xxXxxxXxxxXxxxXO")],
    "ride": [dict(k="X......x..X.....", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....x...X..x..", s="....X..o....X...", h=NO, c="r.r.r.r.r.rrr.r.")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")


# ================= 歌（イ長調: 1＝A3。テトの音域 A3〜F#5）=================
V = Voice(S, vol=0.17, delay=0.15, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=3); R_ = ("R", "", "")
SG.sing("ホーム", [("....x-x-xx-x-x-x", "5 5 5 6 5 4 3", "ねむれないまま"), ("..x-x-xx-x-x-x--", "3 3 4 5 5 3 2", "ほーむのべんち"),
                  ("x-xxx-x-x-x-x---", "5 5 5 5 6 5 3 5", "じはんきのあかり"), ("x-x-x-x-x-x-x---", "6 5 3 2 2 3 5", "ぼくだけてらす"),
                  ("x-x-x-xx-x-x-x--", "5 5 6 1' 1' 7 6 5", "きのういえなかった"), ("x-x-x-x-x-x-----", "6 5 5 3 2 3", "ことばがまだ"),
                  ("x-xx-x-x-x-x----", "5 5 6 5 3 5 6", "ぽけっとのなかで"), ("x-x-x-x-x-------", "5 3 2 1 2", "あたたかい")])
C7 = "x-x-x-x-x-x-x---"; C9 = "x-x-xx-xx-x-x-x-"
SG.sing("サビ1", [(C7, "1' 1' 2' 3' 2' 1' 6", "きのうのぼくを"), ("x-----x---x-x---", "2' 1' 7 5", "たたんで"),
                 (C7, "3' 3' 2' 3' 5' 3' 2'", "ぽけっとにしまう"), ("x-------x-------", "3' 1'", "まだ"),
                 ("..x-x-x-x-x-x---", "4' 3' 2' 1' 2' 4'", "だれもいない"), ("x-x-x-x-x-------", "4' b6' 4' 2' 1'", "そらのした"),
                 (C9, "3' 3' 3' 2' 1' 1' 2' 3' 5'", "いちばんのでんしゃが"), ("x-x-x-x-x-x-----", "4' 3' 2' 1' 2' 4'", "まちのふたを"),
                 ("x---x---x-------", "5' 4' 2'", "あけて"), ("x-------x-------", "1' 2'", "ゆく")])
G7 = "x-x-xx-x-x-x----"; G6 = "x-x-x-x-x-x-----"
SG.sing("サビ2", [(G7, "1' 1' 2' 3' 2' 1' 6", "かいさつぬけて"), (G7, "5 5 6 7 1' 2' 7", "かぜがつめたい"),
                 (G7, "3' 3' 2' 1' 7 1' 2'", "からすがいちわ"), (G7, "1' 1' 6 5 6 1' 3'", "わらってるみたい"),
                 (G6, "4' 4' 3' 2' 1' 2'", "それでもいい"), (G7, "4' 4' 4' 2' 1' 2' 4'", "いいたかったこと"),
                 (G6, "3' 3' 2' 1' 1' 3'", "こごえでいう"), ("x-x-x---x-------", "5' 4' 2' 1'", "おはよう")])
V9 = "x-x-xx-xx-x-x-x-"; V6 = "x-x-x-x-x-x-----"; V7 = "x-x-xx-x-x-x----"; V8 = "x-x-xx-x-x-x-x--"
SG.sing("新聞のバイク", [(V9, "5 5 5 6 5 4 3 2 3", "しんぶんのばいくが"), (V6, "5 5 6 5 3 2", "とおりすぎる"),
                       (V7, "5 5 5 6 1' 7 6", "まどのあかりが"), (V8, "5 5 6 5 3 2 3 5", "ひとつずつふえる"),
                       (V7, "6 6 1' 6 5 3 5", "だれかのあさに"), (V6, "5 5 6 7 6 5", "ぼくもまざる"),
                       (V8, "4 4 6 1' 3' 2' 1' 6", "わすれたいことは"), (V8, "5 5 3 5 6 5 3 2", "わすれなくていい"),
                       (V6, "4 4 2 1 2 4", "たたんだまま"), ("x-x-x-x-x-------", "5 6 5 2 5", "もっていこう"),
                       ("x---x-----------", "5 3", "そっと"), R_])
P7 = "..x-x-x-x-x-x-x-"; P8 = "..x-x-x-xx-x-x-x"; P9 = "..xx-xx-x-xx-x-x"
SG.sing("倍の速さ", [(P7, "3 3 5 6 5 3 5", "ぼくのせかいは"), ("x---x---x-------", "7 6 5", "せまい"),
                   (P7, "3 3 5 6 1' 6 5", "それでもまどが"), ("x-------x-------", "6 3'", "ある"),
                   (P8, "5 5 6 1' 1' 2' 3' 2'", "しろくなるそらに"), ("x-x-x-x-x-------", "2' 1' 7 6 5", "てをのばす"),
                   (P9, "6 6 6 5 6 1' 3' 2' 1'", "うまくいかなくても"), ("x---x---x-------", "1' 6 4", "いいって"),
                   (P8, "3 3 5 5 6 1' 2' 1'", "たたんだきのうが"), ("x---x---x-------", "2' 7 5", "わらう"),
                   (P7, "6 6 5 3 5 6 1'", "ちいさなこえで"), ("x-x-x-x-x-------", "1' 2' 3' 2' 1'", "いいなおす"),
                   ("..x-x-x-x-x-----", "3' 3' 2' 1' 2'", "おはようの"), ("x---x---x---x---", "2' 1' 2' 5", "れんしゅう"), R_, R_])
SG.sing("サビ3", [(C7, "1' 1' 2' 3' 2' 1' 6", "きのうのぼくを"), ("x-----x---x-x---", "2' 1' 7 5", "たたんで"),
                 (C7, "3' 3' 2' 3' 5' 3' 2'", "ぽけっとにしまう"), ("x-------x-------", "3' 1'", "ほら"),
                 ("..x-x-x-x-x-x---", "4' 3' 2' 1' 2' 4'", "ひかりがさす"), ("x-x-x-x-x-x-----", "4' b6' 4' 2' 1' 2'", "ほーむのはし"),
                 (C9, "3' 3' 3' 2' 1' 1' 2' 3' 5'", "いちばんのでんしゃが"), ("x-x-x-x-x-x-----", "4' 3' 2' 1' 7 1'", "ぼくをのせる")])
BADS = SG.BAD
if BADS:
    for x in BADS: print("  ×", x)
    raise SystemExit("歌の音の数と歌詞の拍の数が合わない")

# ================= オルゴールのフック（ドロップ）・アコギのソロ =================
HK = ["R:0.5 E5:0.5 C#5:0.25 E5:0.25 A5:1 G#5:0.5 E5:1", "B4:0.75 C#5:0.75 E5:0.5 B4:2", "R:0.5 F#5:0.5 E5:0.25 C#5:0.25 A4:1 B4:0.5 C#5:1", "A4:1.5 F#4:0.5 C#5:2"]
SO = ["R:0.5 E4:0.25 F#4:0.25 A4:0.5 C#5:0.5 B4:1 A4:1", "G#4:0.5 B4:0.5 E5:1.5 B4:0.5 G#4:1", "A4:0.5 C#5:0.5 E5:0.5 F#5:0.5 E5:1 C#5:1", "D5:0.5 C#5:0.5 A4:1 F#4:2",
      "R:0.5 C#5:0.25 D5:0.25 E5:0.5 A5:0.5 G#5:1 E5:1", "F#5:0.5 E5:0.5 B4:1 G#4:1 E4:1", "F#4:0.5 A4:0.5 C#5:0.5 E5:0.5 F#5:1 E5:1", "C#5:2 A4:2"]
for L_ in (HK, SO): assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in L_), L_

# ================= 伴奏 =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ホーム":                                                      # 楽譜どおり、アコギと歌だけ（ひとりごと）。針の音ひとつで始まる
        gl(b, "score" if i % 2 == 0 else "score2"); gr(b, "half" if i < 4 else "score2" if i % 2 == 0 else "score"); pad(b, 61)
        if i == 0: FXB.add(b, 0, "vinyl", 1)
        if i >= 4: bass(b, "x-------x-------", "0 4"); dr(b, "rim", i, fill="short" if last else None)      # v2: 前半4小節はアコギと歌だけ、後半からベースとリム（v1 は -20 LUFS で小さすぎた）
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("サビ1", "サビ2", "サビ3"):
        end = n == "サビ3"
        gl(b, "full" if not (end and i >= 6) else "half");
        if not (end and i >= 5): gr(b, "score2" if i % 2 else "score")
        if not (end and i >= 6): bass(b, *BP[i % 4])
        if not (end and i >= 4): epc(b, "x-----x---x-----" if i % 2 == 0 else "x---x-----x-----", 64)
        if not (end and i >= 3): dr(b, "ride" if end else "boom", i, crash_=i == 0, fill="short" if i % 4 == 3 and not end else None)
        elif end and i < 6: dr(b, "rim", i)
        pad(b, 62)
        if i == 0: FXB.add(b, 0, "kira", 1)
    elif n == "立ち上げ":                                                  # 立ち上げ（歌なし）: アコギが細かくなっていく
        gl(b, ("half", "score", "score2", "full", "full", "drop")[i]); gr(b, "full" if i >= 3 else "half")
        bass(b, "x-------x-------" if i < 4 else "x-x-x-x-x-x-x-x-", "0 4 2 4"); pad(b, 62)
        D.set(b, "X.......X......." if i < 4 else "X...X...X...X...", NO if i < 2 else ("....X.......X..." if i < 4 else "x.x.x.x.xxxxXXXX"), "x.x.x.x.x.x.x.x.")
        if i == 2: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ドロップ":                                                  # 歌なし: 楽譜のいちばん細かいかき鳴らし＋オルゴールのフック
        gl(b, "drop"); gr(b, "full"); MBX.bar(b, HK[i % 4]); bass(b, *BP[(i + 1) % 4]); epc(b, "x-------..x-----", 65)
        dr(b, "boom", i, crash_=i in (0, 4, 8), fill="toms" if last else "short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "止まる":                                                    # 全部が止まる（アコギを1回鳴らして響かせるだけ）
        if i == 0: gl(b, "ring")
        if i == 1: FXB.add(b, 2, "rev", 2)
    elif n == "アコギのソロ":                                              # 言葉にならない所: アコギの単音のソロ。右のアコギが支える
        SOLO.bar(b, SO[i]); gr(b, "score" if i % 2 == 0 else "score2"); bass(b, *BP[i % 4]); pad(b, 62)
        dr(b, "rim" if i < 4 else "boom", i, crash_=i == 4, fill="short" if last else None)
    elif n == "新聞のバイク":                                              # 2番: 町が起きはじめる（リム・ベースが入る）
        gl(b, "score" if i % 2 == 0 else "score2"); bass(b, *BP[i % 4]) if i >= 2 else None
        dr(b, "rim", i, fill="short" if i % 4 == 3 else None) if i >= 4 else None
        if i >= 6: epc(b, "x-------..x-----", 63)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "倍の速さ":                                                  # 倍の速さ（16分のハイハット）。休みから入って最後をのばす句
        gl(b, "full"); gr(b, "drop" if i >= 8 else "score"); bass(b, *BP[(i + 2) % 4]); pad(b, 63)
        if i >= 4: epc(b, "x-----x---x-----", 65)
        if i >= 12: MBX.bar(b, HK[i % 4])
        dr(b, "dbl", i, crash_=i in (0, 8), fill="cresc" if last else "short" if i % 4 == 3 else None)
        if i == 12: FXB.add(b, 0, "riser", 4)
    elif n == "後奏":                                                      # アコギだけが残る（ホームにひとり）
        gl(b, ("score", "score2", "half", "ring")[i])
FXB.write()
S.fade_out = 0
S.desc = ("仮: 重音テト（ウィスパー）のボカロ。アコギ × ローファイ・ヒップホップ（80・イ長調・約4分42秒）。人間が作った楽譜（5:14。話すような16分の歌・アコギの16分のかき鳴らし）を素材にした曲。"
          "眠れないまま朝になり、駅のホームで、きのう言えなかった言葉を小さな声で言い直す。Aメロはアコギと歌だけ、最後はアコギだけが残る。形はくじ（種 514）")
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "whisper", gains={"ホーム": 2.0, "止まる": 2.0, "アコギのソロ": 1.0, "後奏": 4.5}, swing=0.18, feel="laidback", human=0.4)
