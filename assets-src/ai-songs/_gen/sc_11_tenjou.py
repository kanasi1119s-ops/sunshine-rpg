# SC 11「三時二分の白い天井」（仮）3:02 AM Ceiling — 重音テト（ウィスパー）のボカロ。ダークなダンスロック。4分の4・132・変ロ短調（ドリア）。144小節・約4分22秒。
# 2026-12-02 人間「これも曲作って」（楽譜3つ。これは 1つめ: Transcription - 10/11 03:02・31ページ・132.5 BPM。Vocal・Guitar・Bass・Drums）。
#   楽譜に歌があるのでテトの歌入りにした。楽譜の時刻（夜中の3時2分）から「眠れない夜」の物語にした。
# 楽譜から読みとった素材（人間が作ったもの。この曲の芯）:
#   ・歌: F4 G4 G4 G#4 F4 F4（5・♮6・♮6・♭7・5・5。変ロ短調にナチュラルの G が入るドリアの色）。D#4 と F4 の行き来、D4 への半音の下がり
#   ・ギター: C#3 の上に F・A#（＝B♭m/D♭）と F・A（＝増三和音の色）の和音を、休みをはさんで付点8分で刻む
#   ・ベース: オクターブを跳ぶ16分の食い（G#1→G#2 など）。休みが多い
#   ・ドラム: 前半は鳴らず、途中から入る（→ 始まりはギターとベースだけ）
# 和音: B♭m9 → E♭9（ドリアの IV）→ D♭maj7 → Faug（楽譜の増三和音 F・A・C#）を基本にする。サビ（別の和音）は G♭maj7 → Faug → B♭m9 → A♭6。
# 形: くじ（form_dice.py --skeleton 1101 272 132 → 種 1102）。始まり＝くじは「ドラムだけ」→ 楽譜どおり「ギターとベースだけ」に直した。終わり＝フックをくり返しながら消えていく。
#   リズム: 主＝4つ打ち（four）、静かな場面＝ブレイクビート（break）
# 物語: 夜中の3時2分、眠れない。頭の中で昨日の言葉がまわる。窓の外の街の灯り。寝まきのまま、ひとりで床の上で踊りだす。
#   空が白みはじめるころ、まぶたに雪がふるように眠くなる。「あしたのわたしへ、バトンをわたすね」。
# この曲だけのもの: 「ひつじの数」＝ 曲の最初から最後まで、1小節に1つずつ数える小さなベル（数えるたびに 1 音ずつ上がり、8 つで 1 周する）。
#   眠れない夜に数えるひつじが、最後は数えきれずにフックといっしょに消えていく。
# 歌詞: 曲名の言葉（三時二分・白い天井）はそのまま歌わない。「っ」「ー」は言葉どおり。りゃ・きゃは使わない。
from kp10_lib import *
from vp25_lib import midi
import gtr2_lib as G2
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("148", "tenjou", "三時二分の白い天井（仮）", "3:02 AM Ceiling", 132, 4, "Bb", "minor", "ダークなダンスロック（ボカロ）")
S.kit = "crocell-punch"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.1"
KB = Key("Bb", "minor"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
BM, EB, DB, F5, GB, AB = "Bbm9", "Eb9", "Dbmaj7", "Faug", "Gbmaj7#11", "Ab6"
LOOP = [BM, EB, DB, F5]
ALTC = [GB, F5, BM, AB, GB, EB, F5, F5]
scene("フック", 8, "intro", LOOP * 2)
scene("眠れない", 8, "verse", LOOP * 2)
scene("A", 8, "verse", [BM, BM, EB, EB, DB, DB, F5, F5])
scene("窓", 8, "break", [GB, GB, DB, DB, BM, BM, F5, F5])
scene("止まる1", 2, "break", [F5, F5])
scene("サビ別1", 16, "chorus", ALTC * 2)
scene("立ち上げ1", 8, "pre", [GB, GB, AB, AB, BM, BM, F5, F5])
scene("サビ別2", 8, "chorus", ALTC)
scene("止まる2", 1, "break", [F5])
scene("立ち上げ2", 8, "pre", [EB, EB, GB, GB, AB, AB, F5, F5])
scene("サビ", 8, "chorus", LOOP * 2)
scene("にせ1", 6, "pre", [GB, AB, BM, DB, EB, F5])
scene("夜明け", 12, "verse", [DB, AB, GB, GB, DB, AB, EB, EB, BM, AB, GB, F5])
scene("にせ2", 8, "pre", [GB, GB, AB, AB, BM, DB, EB, F5])
scene("ギターのソロ", 8, "solo", LOOP * 2)
scene("ねえ", 4, "verse", [GB, AB, BM, F5])
scene("サビ半", 10, "chorus", [BM, BM, EB, EB, DB, DB, F5, F5, GB, F5])
scene("ドロップ", 8, "drop", LOOP * 2)
scene("バトン", 5, "outro", [BM, EB, DB, F5, BM])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.24
SCL = {10, 0, 1, 3, 5, 7, 8}                                                         # 変ロのドリア（B♭ C D♭ E♭ F G A♭）

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, "sustain": 1.6, **k}
GL = [S.track(f"Lギター（クリーン・和音の刻み）{i + 1}弦め", "guitar", **C39(0.13, -0.5, reverb=0.2)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン・分散和音）{i + 1}弦め", "guitar", **C39(0.11, 0.5, reverb=0.24)) for i in range(6)]
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k != "guitarTone"}, "guitarTone": "electro-rock", "sustain": 2.2, "release": 0.6}
DG = [S.track(f"歪みのリフギター{i + 1}弦め", "distGuitar", **GSP(0.085, (-0.6, 0.6)[i % 2])) for i in range(6)]
LG = S.track("リードギター（ソロ）", "leadGuitar", volume=0.17, mono=True, pan=0.1, reverb=0.22, guitarTone="warm-lead-a")
BASS = S.track("エレキベース（指弾き・オクターブを跳ぶ）", "bass", volume=0.18, pan=0, duck=0.12, fx=[{"type": "eq", "low": 1, "mid": 2, "midHz": 900, "high": 1}])
SUB = S.track("サブベース（4つ打ちの所）", "bass", patch="kfbSub", volume=0.06, pan=0, duck=0.45)
HOOK = S.track("フックのシンセ（ガラスの電子ピアノ）", "keys", patch="kfbGlassEp", volume=0.06, mono=True, pan=0.12, reverb=0.3, fx=[LP(5200), DL(0.75, 0.2, 0.3)])
SHEEP = S.track("ひつじの数（小さなベル）", "keys", patch="kfbGlocken", volume=0.03, mono=True, pan=-0.3, reverb=0.4, fx=[LP(6000), DL(0.5, 0.18, 0.3)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.022, pan=(-0.4, 0.4)[i], reverb=0.4, duck=0.35, fx=[LP(4200)]) for i in range(2)]
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.045, 0.1, 0.3), FXT("効果音の重ね2（逆回し・きらめき・グリッチ）", 0.035, -0.15, 0.35)])
SL, SR, DS = G2.Strummer(GL, S, 1103), G2.Strummer(GR, S, 2103), G2.Strummer(DG, S, 3103); SL.gap = SR.gap = 0.02

def root(b, lo): ch = S.chords[b]; return low_root(ch.split("/")[0], lo)
TRI = [None]
def gl(b, pat): c = S.chords[b]; TRI[0] = G2.triad(c, TRI[0], top_lo=63, top_hi=71, groups=((2, 3, 4), (3, 4, 5))); SL.bar(b, pat, TRI[0], feel=16)
def gr_arp(b, pat="0--1--2--1-3--2-"): G2.arp(SR, b, pat, G2.open_shape(S.chords[b]))
def riff(b, pat="D.d.D.d.D.d.D.d."): DS.bar(b, pat, G2.low_shape(S.chords[b], with_third=False), feel="down")
# 楽譜のギター: 休みをはさむ付点8分の刻み（D.. の形）
GP = {"score": "D..-D..-..D-.U--", "score2": "..D-D..-D..-.U-u", "push": "D-.uD-.uD-.uD-du", "ring": "D---------------", "half": "D-------D-------"}
# 楽譜のベース: オクターブを跳ぶ16分の食い
BV = ["x-....x+..x-.x+.", "x-..x+....x-.+x.", "x-....x-.x+...x+", "x-..x...x+..x-x+"]
def bass(b, pat=None):
    r = root(b, 34); pat = pat or BV[b % 4]; out = []
    i = 0
    while i < 16:
        c = pat[i]; L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        out.append("R:%g" % (L * 0.25) if c == "." else "%s:%g" % (N(r + (12 if c == "+" else 0)), L * 0.25)); i += L
    BASS.bar(b, " ".join(out))
def sub(b, pat="x---x---x---x---"): r = root(b, 26); SUB.bar(b, grid(pat, lambda i: r))
def pad(b, center=63): chord_tracks(S, PAD, b, "x---------------", center)
SHN = [0, 2, 3, 5, 7, 9, 10, 12]
def sheep(b, k): SHEEP.bar(b, "R:3 %s:1" % N(70 + SHN[k % 8]))                         # ひつじを1つ数える（4拍め）

DR = {
    "four": [dict(k="X...X...X...X...", s="....X.......X...", h="..O...O...O...O."), dict(k="X...X...X...X..x", s="....X.......X...", h="x.O.x.O.x.O.x.Ox")],
    "break": [dict(k="X.........X.....", s="....X.......X...", h="x.x.x.x.x.xxx.x."), dict(k="X.X.......X..x..", s="....X..o....X.o.", h="x.x.x.x.x.x.x.xO")],
    "rim": [dict(k="X.........x.....", s="....o.......o...", h="..x...x...x...x."), dict(k="X.......x.......", s="....o.....o.o...", h="..x...x...x..xx.")],
    "half": [dict(k="X.........X.....", s="........X.......", h=NO, c="r...r...r...r..."), dict(k="X......x..X.....", s="........X.....o.", h=NO, c="r...r...r...r.r.")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "tom": D.S[b] = D.S[b][:8] + "........"; D.tom(b, "R:2 C4:0.25 C4:0.25 A3:0.25 A3:0.25 F3:0.25 F3:0.25 D3:0.5!")

# ================= 歌（変ロ短調: 1＝B♭3。テトの音域 A3〜F5。#6＝G、7＝A♭、#3＝D）=================
V = Voice(S, vol=0.16, delay=0.15, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KB, V, LY, oct=3); R_ = ("R", "", "")
ALT = {1: ["x---------------", "..x-------------"], 2: ["x-----x---------", "...x---x--------"], 3: ["x--x-x----------", "...x--x-x-------", ".x--x---x-------"],
       4: ["x-x--x-x--------", "...x--x-x--x----", ".x--x---x-x-----"], 5: ["x-x--x-x--x-----", "...x--x-x--x-x--", ".x--x-x--x-x----"],
       6: ["x-x--x-x--x-x---", "...x--x-x--x-x-x", ".x-x--x-x--x-x--"], 7: ["x-x-xx-x--x-x---", "...x-xx-x--x-x-x", ".x-x--x-xx-x-x--"],
       8: ["x-xx-x-xx-x-x---", "...x-xx-x-xx-x-x", ".x-xx-x-x-xx-x--"]}
SMALL = set("ゃゅょぁぃぅぇぉャュョァィゥェォ")
def nmora(t): return sum(1 for ch in t if ch not in SMALL and ch != "っ")
def sing(name, lines, off=0):
    rows = []
    for k, ln in enumerate(lines):
        if ln is None: rows.append(R_); continue
        if len(ln) == 3: g, txt, dg = ln
        else: txt, dg = ln; g = None
        n = nmora(txt); assert n == len(dg.split()), (name, txt, n, dg)
        if g is None:
            alts = ALT[n]; g = alts[(k + off) % len(alts)]
            nxt = lines[k + 1] if k + 1 < len(lines) else None
            if nxt is not None and g.rfind("x") >= 12 + (nxt[0].find("x") if len(nxt) == 3 else 0): g = next(x for x in alts if x.rfind("x") <= 12)    # 次の小節がすぐ歌うので、早めに歌い終わる形にする
        assert len(g) == 16 and g.count("x") == n, (name, txt, g)
        rows.append((g, dg, txt))
    for k in range(len(rows) - 1):                                                   # 息つぎ: 次の句の前に 2 マス（8分1つ）以上の休みを作る
        g, dg, txt = rows[k]; nx = rows[k + 1][0]
        if g == "R" or nx == "R": continue
        ns = nx.find("x"); end = min(16, 14 + ns); last = g.rfind("x")
        if last + 1 <= end and end < 16: rows[k] = (g[:end] + "." * (16 - end), dg, txt)
    SG.sing(name, rows)

sing("眠れない", [("ねむれないの", "5 #6 #6 7 5 5"), ("よるのそこ", "4 3 4 5 4"), ("に", "5"), None,
                ("まくらのうらで", "5 #6 7 1' 7 5 5"), ("ひつじが", "4 3 4 5"), ("にげた", "4 3 1"), None], off=0)       # 4小節のばす長い句（楽譜の 5・♮6・♮6・♭7・5・5）
sing("A", [("あたまのなかで", "3 3 4 5 4 3 1"), ("まわるおと", "4 3 1 #7, 1"), ("きのうのことば", "3 3 4 5 7 5 4"), ("ひろいあつめて", "4 3 4 3 1 #7, 1"),
           ("かべに", "1 3 4"), ("ならべる", "5 4 3 1"), ("ひとりの", "4 4 3 1"), ("てんらんかい", "3 4 5 4 3 1")], off=1)     # 2小節の句
sing("窓", [("........x-xx-x-x", "ゆびさきで", "5 4 3 4 5"), ("x-x-x-x-x-------", "なぞるのは", "4 3 1 3 4"), ("........x-xx-x-x", "ねむらない", "5 #6 7 #6 5"),
           ("x-x-xx-xx-------", "まちのあかり", "4 3 4 5 4 3"), ("........x-x-x-x-", "とおくで", "1 3 4 5"), ("x-x-x---x-------", "だれかも", "4 3 1 1"),
           ("........x-xx-x-x", "おきてるの", "3 4 5 4 3"), ("x-------x-------", "かな", "1 #7,")])                         # 小節のまん中から入る
CHO = [("おどろうか", "5 #6 7 5 4"), ("ねまきのまま", "5 4 3 4 5 #6"), ("ゆかのうえで", "7 1' 7 #6 5 4"), ("かげとふたり", "5 4 3 1 3 4"),
       ("あさがくるまで", "5 5 #6 7 1' 7 5"), ("あとすこし", "7 1' 2' 1' 7"), ("このままで", "5 #6 5 4 3"), ("いさせて", "4 3 1 1")]
sing("サビ別1", CHO + [("まわるへやで", "5 #6 7 5 4 3"), ("こころだけ", "4 3 1 3 4"), ("はだしのまま", "5 #6 7 1' 7 5"), ("かけていく", "4 5 4 3 1"),
                     ("あさがくるまで", "5 5 #6 7 1' 7 5"), ("あとすこし", "7 1' 2' 1' 7"), ("ねむくなるまで", "5 #6 5 4 3 4 5"), ("おどろうか", "4 3 1 #7, 1")], off=0)   # 2小節の句
sing("サビ別2", [("おどろうか", "5 #6 7 5 4"), ("ひとりきり", "5 4 3 4 5"), ("おどろうか", "5 #6 7 1' 7"), ("ゆめのてまえ", "7 1' 7 5 4 5"),
               ("おどろうか", "5 #6 7 5 4"), ("つまさきで", "5 4 3 4 5"), ("おどろうか", "5 #6 7 1' 7"), ("まだいける", "7 5 4 3 1")], off=1)                    # 1小節の短い句をたたみかける
sing("サビ", [("こころのおくの", "5 5 #6 7 5 4 5"), ("とびらがひらく", "4 3 4 5 #6 5 4"), ("おと", "5 4"), ("ふみならして", "7 1' 7 5 4 5"), ("ゆかがなる", "5 4 3 4 5"),
             ("ほら", "4 3"), ("あさが", "1 3 4"), ("くる", "5 4")], off=2)                                                    # 3小節の句（3＋3＋2）
sing("夜明け", [("ああもうすぐ", "5 5 5 2' 1' 7"), ("そらがしらむ", "1' 7 5 4 5 #6"), ("めざましより", "4 4 4 1' 7 5"), ("さきに", "5 4 3"), None,
              ("まぶたのうえ", "3 3 3 7 #6 5"), ("ゆきがふるみたい", "5 4 3 4 5 4 3 1"), None,
              ("かたつむりの", "5 5 5 2' 1' 7"), ("はやさで", "7 5 4 5"), ("おちてく", "4 3 1 1"), None], off=0)                    # 同じ音を連打してから跳ぶ
sing("ねえ", [("x-x-x-x-x-------", "ねえきいて", "4 4 4 1' 7"), ("x-x-xx-x-x------", "まだおきてる", "7 5 4 5 #6 5"), ("x-x-x-x-x-------", "ふたりめの", "5 5 5 2' 1'"), ("x---x---x-------", "わたし", "7 5 4")])
sing("サビ半", [("x-x-x-x-x-------", "おどろうか", "5 #6 7 5 4"), ("x-x-x-x---------", "ゆっくりと", "5 4 3 4"), ("x-x-x-x-x-------", "おどろうか", "5 #6 7 1' 7"), ("x-x-x-x-x-------", "ねむるまで", "7 1' 7 5 4"), ("x-x-x-xx-x------", "まわれまわれ", "5 4 3 4 5 #6"),
              ("x-x-xx-x-x-x----", "ゆめのいりぐち", "7 1' 7 5 4 3 4"), ("x-x-x-x-x-------", "おどろうか", "5 #6 7 5 4"), ("x-x-x-x-x-------", "あとすこし", "5 4 3 1 3"), ("おやすみ", "4 3 1 1"), None], off=1)        # 1小節の短い句（息つぎのため、どれも小節の前半で歌い切る）
sing("バトン", [("あしたのわたしへ", "1 1 3 4 3 1 #7, 1"), ("..x-x-x-x-------", "ばとんを", "1 3 4 1"), ("....x-x-x-x-----", "わたすね", "3 4 3 1"), None, None], off=0)                 # 2小節の句・低くささやく
BADS = SG.BAD
if BADS:
    for x in BADS: print("  ×", x)
    raise SystemExit("歌の音の数と歌詞の拍の数が合わない")

# ================= 楽器の旋律 =================
# フック: 楽譜の歌の動き（5・♮6・♭7）を、ガラスの電子ピアノで1オクターブ上に。3つ目の音で半音の D（#3）ににじむ
HK = ["F5:0.75 G5:0.25 G5:0.5 Ab5:1 F5:0.5 Eb5:1", "Db5:0.5 Eb5:0.5 F5:1 R:0.5 Ab4:0.5 C5:1", "F5:0.75 G5:0.25 Ab5:0.5 Bb5:1 Ab5:0.5 F5:1", "D5:1 Eb5:0.5 F5:2.5"]
SO = ["F4:0.25 G4:0.25 Ab4:0.5 Bb4:0.5 Db5:0.5 C5:1 Ab4:1", "Bb4:0.5 C5:0.5 Db5:0.5 Eb5:0.5 F5:2", "Ab5:0.5 G5:0.5 F5:0.5 Eb5:0.5 Db5:1 C5:1", "A4:0.5 C5:0.5 Eb5:0.5 F5:0.5 Db5:2",
      "F5:0.25 Ab5:0.25 Bb5:0.5 Ab5:0.5 F5:0.5 Eb5:1 Db5:1", "Eb5:0.5 F5:0.5 G5:1 F5:0.5 Eb5:0.5 Db5:1", "C5:0.5 Db5:0.5 Eb5:0.5 F5:0.5 Ab5:1 G5:1", "F5:3 R:1"]
for L_ in (HK, SO): assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in L_), L_

k_sheep = 0
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n not in ("止まる1", "止まる2", "ドロップ") and not n.startswith("立ち上げ"): sheep(b, k_sheep); k_sheep += 1
    if n == "フック":                                                       # 始まり: 楽譜どおりギターとベースだけ。5小節めからフック
        gl(b, GP["score"] if i % 2 == 0 else GP["score2"]); bass(b)
        if i >= 4: HOOK.bar(b, HK[i % 4])
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("眠れない", "A"):                                            # 歌の場面: ブレイクビート（A から）。ギターは刻みと分散和音
        gl(b, GP["score"] if i % 2 == 0 else GP["score2"]); bass(b)
        if n == "A": gr_arp(b); dr(b, "break", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
        elif i >= 4: D.set(b, "X.........X.....", NO, "x.x.x.x.x.x.x.x.")
        if last and n == "A": FXB.add(b, 2, "down", 2)
    elif n == "窓":                                                         # 静か: 分散和音・パッド・リム
        gr_arp(b, "0---1---2---3---" if i % 2 == 0 else "3---2---1---0---"); pad(b, 61); sub(b, "x---------------")
        dr(b, "rim", i, fill="cresc" if last else None)
        if i == 0: FXB.add(b, 0, "kira", 1)
    elif n.startswith("止まる"):                                            # 止まる: 全部止める（ひつじの数も止まる）
        if i == 0: FXB.add(b, 0, "glitch", 1)
    elif n in ("サビ別1", "サビ別2", "サビ"):                                # サビ: 4つ打ち・歪みのリフ（11 electro-rock）・クリーンの刻み
        gl(b, GP["push"]); riff(b); bass(b); sub(b); pad(b, 64)
        if n == "サビ" and i % 2 == 1: gr_arp(b, "3-2-1-0-3-2-1-0-")
        dr(b, "four", i, crash_=i % 8 == 0, fill="tom" if last else "short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n.startswith("立ち上げ") or n.startswith("にせ"):                   # 立ち上げ（にせは静かな場面へ落とす）
        gl(b, ("D-------D-------", "D---D---D---D---", "D-d-D-d-D-d-D-d-", "D-duD-duD-duD-du")[min(3, i * 4 // L)]); sub(b, "x---------------"); bass(b, "x-..x-..x-..x-..")
        if not (n.startswith("にせ") and i >= L - 2): D.set(b, "X...X...X...X...", NO if i == 0 else ("....X.......X..." if i < L - 2 else "x.x.x.x.xxxxXXXX"), "..O...O...O...O.")
        if i == 0: FXB.add(b, 0, "riser", 4)
        if n.startswith("にせ") and i == L - 2: FXB.add(b, 0, "down", 2); pad(b, 60)
    elif n == "夜明け":                                                     # 新しい歌の場面: 空が白む。ハーフのライド、分散和音
        gr_arp(b); gl(b, GP["half"]); bass(b, "x-------..x-x+..") if i % 2 == 0 else bass(b, "x---..x-....x+..")
        dr(b, "half", i, crash_=i == 0, fill="cresc" if last else "short" if i % 4 == 3 else None); pad(b, 62)
    elif n == "ギターのソロ":                                               # ギターのソロ（4つ打ち）
        LG.bar(b, SO[i]); gl(b, GP["score"]); bass(b); sub(b); dr(b, "four", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
    elif n == "ねえ":
        gl(b, GP["score2"]); bass(b); dr(b, "break", i, fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "サビ半":                                                     # 半分の速さのサビ
        gl(b, GP["half"]); riff(b, "D-------D-------"); bass(b, "x-------..x-x+.."); sub(b, "x-------x-------"); pad(b, 64)
        dr(b, "half", i, crash_=i % 4 == 0, fill="cresc" if last else None)
    elif n == "ドロップ":                                                   # ドロップ: フック＋4つ打ち＋歪みのリフ
        HOOK.bar(b, HK[i % 4]); riff(b, "D.d.D.d.D-d.D.d."); gl(b, GP["push"]); bass(b); sub(b)
        dr(b, "four", i, crash_=i % 4 == 0, fill="short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "バトン":                                                     # 最後: フックをくり返しながら消えていく（ひつじの数はここで数えきれなくなる）
        HOOK.bar(b, HK[i % 4]); gl(b, GP["score"]); bass(b, "x-------........"); pad(b, 61)
        D.set(b, "X.........X.....", NO, "..x...x...x...x.")
FXB.write()
S.fade_out = 12
S.desc = ("仮: 重音テト（ウィスパー）のボカロ。ダークなダンスロック（132・変ロ短調・約4分22秒）。人間が作った楽譜（10/11 3:02。歌の 5・♮6・♭7 の動き・ギターの B♭m/D♭ と増三和音の刻み・オクターブを跳ぶベース）を素材にした曲。"
          "眠れない夜中、ひとりで床の上で踊りだす。ギターとベースだけで始まり、最後はフックをくり返しながら消えていく。ひつじを数える小さなベルが最初から最後まで鳴る。形はくじ（種 1102）")
finish(S, LY, V, 0, flat=True)
# v3（2026-12-02 人間「sc11は歌がかなり聞きにくい」）: ステムから歌 +3.5dB・伴奏 -1.5dB で混ぜ直した（v3_remix.sh --gain vocal=+3.5 --gain backing=-1.5）
post(sys.argv[1], S, VOCAL, "whisper", gains={"フック": 3.5, "眠れない": 2.5, "A": 2.5, "窓": 2.0, "立ち上げ1": 1.0, "立ち上げ2": 1.5, "にせ2": 1.5, "夜明け": 2.0, "ギターのソロ": 2.5, "ねえ": 2.0, "バトン": 1.5}, swing=0.0, feel="pushed", human=0.35)
if VOCAL:                                                                              # v3: 歌を +3.5dB・伴奏を -1.5dB（作り直しても同じになるように）
    from vt3x_lib import load, save
    js = load(sys.argv[1]); js["vocalLevel"] = js.get("vocalLevel", 1) * 10 ** (3.5 / 20)
    for p_ in js["parts"]: p_["volume"] = p_.get("volume", 1) * 10 ** (-1.5 / 20) if "volume" in p_ else p_.get("volume")
    js["parts"] = [{k: v for k, v in p_.items() if not (k == "volume" and v is None)} for p_ in js["parts"]]
    save(sys.argv[1], js)
