# SC 13「四月の雷」（仮）April Thunder — 重音テト（キュート）のボカロ。重いリフのロック。4分の4・103・ロ短調。114小節・約4分26秒。
# 2026-12-02 人間「これも曲作って」（楽譜3つ。これは 3つめ: Transcription - 2026-04-17・13ページ・103.4 BPM・シャープ2つ。Vocal・Guitar・Bass・Drums）。
#   楽譜に歌があるのでテトの歌入りにした。楽譜の日付（4月17日）から「春の雷の日」の物語にした。
# 楽譜から読みとった素材（人間が作ったもの。この曲の芯）:
#   ・ギター: B の16分の連打に A・D・F# をはさむリフ（B B B ・ A B ・ B B B B ・ B F# B）
#   ・ベース: B の16分の連打 → G → A（Bm → G → A）
#   ・ドラム: 16分で踏みつづけるキック（ダブルバス）と、8分ウラのスネア
#   ・歌: D と C# と B の行き来、A4 から下りる16分。ナチュラルの F（ブルーノートの ♭5）が混ざる
# 和音: Bm → G → A → F（楽譜の F の音を、借りた和音 F にした）。サビは G → A → Bm → F#m。
# 形: くじ（form_dice.py --skeleton 1301 276 103 → 種 1302）。始まり＝和音を1回鳴らしてすぐ歌。
#   終わり＝くじは「全員で1打して止まる」→ PM01 と同じなので「ギターのリフだけ残って終わる」に人が直した。
#   リズム: 主＝ファンクの16分（funk16。はね 0.12）→ 重いリフでは16分のキックをぎっしり踏む（楽譜）。静かな場面＝はねる16分（bounce）
# 物語: 4月の午後、春の雷。こわいのに、なぜか外へ走り出したくなる。光ってから鳴るまでを数える（いち・に・さん）。
#   雷さんに「こっちへおいで」と呼びかけて、雨の中でステップを踏む。雨があがって虹。「また来年も来てね」。
# この曲だけのもの: 「光ってから鳴るまで」＝ 光る音（きらめき）のあとに、雷（タムの連打＋低く落ちる音）が鳴る。
#   その間が 4拍 → 3拍 → 2拍 → 1拍 → 同時 と、曲が進むほど雷が近づいてくる。最後は雨があがって、リフだけが残る。
# 歌詞: 曲名の言葉（しがつのかみなり）はそのまま歌わない。「っ」「ー」は言葉どおり。りゃ・きゃは使わない。
from kp10_lib import *
from vp25_lib import midi
import gtr2_lib as G2
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("150", "haruraii", "四月の雷（仮）", "April Thunder", 103, 4, "B", "minor", "重いリフのロック（ボカロ）")
S.kit = "crocell-punch"; S.flags = "--bass finger --ref-tone glossy-jrock " + S.flags + " --space room --space-wet 0.07"
KB = Key("B", "minor"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
BM, G, A, F, FM, EM, D_ = "Bm", "Gmaj7", "A", "F", "F#m7", "Em9", "D"
LOOP = [BM, G, A, F]
CHL = [G, A, BM, FM]
scene("ごろごろ", 16, "verse", LOOP * 4)
scene("かけだす", 6, "verse", [EM, A, D_, BM, G, A])
scene("ドロップ1", 12, "drop", LOOP * 3)
scene("サビ1", 16, "chorus", CHL * 4)
scene("立ち上げ", 8, "pre", [EM, EM, G, G, A, A, F, F])
scene("サビ2", 8, "chorus", CHL * 2)
scene("ひかりの道", 4, "verse", [BM, G, A, F])
scene("サビ3", 16, "chorus", CHL * 4)
scene("サビ4", 8, "chorus", CHL * 2)
scene("にせ", 8, "pre", [EM, EM, G, G, A, A, F, F])
scene("虹", 12, "outro", [D_, A, BM, G, D_, A, G, G, EM, A, BM, BM])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.28
SCL = {11, 1, 2, 4, 6, 7, 9}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k != "guitarTone"}, "guitarTone": "electro-rock", "sustain": 2.0, "release": 0.5}   # v2: v1 は 6.68。PM01 と同じく、標準の歪みの音が点を下げていたので 11 electro-rock に
RL = S.track("歪みの左ギター（リフ）", "distGuitar", **GSP(0.12, -0.65))
RR = S.track("歪みの右ギター（リフ）", "distGuitar", **GSP(0.115, 0.65))
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, "sustain": 1.6, **k}
CG = [S.track(f"クリーンギター（雨の分散和音）{i + 1}弦め", "guitar", **C39(0.1, 0.35, reverb=0.25)) for i in range(6)]
LG = S.track("リードギター（歌のすき間の答え）", "leadGuitar", volume=0.15, mono=True, pan=-0.15, reverb=0.22, guitarTone="warm-lead-a")
BASS = S.track("ベース（指弾き・明るくゴリッと）", "bass", volume=0.2, pan=0, duck=0.08, fx=[{"type": "eq", "low": 1, "mid": 2.5, "midHz": 1000, "high": 1.5}])
BELL = S.track("光る音（明るいベル）", "keys", patch="kfbBrightBells", volume=0.035, pan=0.25, reverb=0.38, fx=[LP(7000), DL(0.75, 0.2, 0.3)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.018, pan=(-0.4, 0.4)[i], reverb=0.35, duck=0.4, fx=[LP(4200)]) for i in range(2)]
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（光る・上がる・当たる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（雷が低く落ちる・逆回し）", 0.045, -0.12, 0.35)])
CS = G2.Strummer(CG, S, 1303); CS.gap = 0.0

def root(b, lo): ch = S.chords[b]; return low_root(ch.split("/")[0], lo)
# 楽譜のリフ: B の16分の連打に、A（-2）・D（+3）・F#（+7）をはさむ。None＝休み
RIFF = {"score": [0, 0, 0, None, -2, 0, None, 0, 0, 0, 0, None, 0, 7, 0, None],
        "score2": [0, 0, None, 3, 0, 0, None, -2, 0, 0, 0, None, 3, 2, 0, None],
        "push": [0, None, 0, 0, None, 0, 0, None, 0, None, 3, None, 5, None, 7, None],
        "half": [0, None, None, None, None, None, None, None, 0, None, None, None, -2, None, None, None]}
def seq(tr, b, notes, step=0.25):
    out = []; i = 0
    while i < len(notes):
        m = notes[i]; L = 1
        if m is None:
            while i + L < len(notes) and notes[i + L] is None: L += 1
            out.append("R:%g" % (L * step))
        else: out.append("%s:%g" % (N(m), step))
        i += L
    tr.bar(b, " ".join(out))
def riff(b, key="score", both=True):
    r = root(b, 35); notes = [None if x is None else r + x for x in RIFF[key]]
    seq(RL, b, notes)
    if both: seq(RR, b, notes)
    BASS.bar(b, " ".join("R:0.25" if m is None else "%s:0.25" % N(m) for m in notes))
def power(b, pat="x-------x---x---"):
    r = root(b, 35); out = grid(pat, lambda i: r); RL.bar(b, out); RR.bar(b, out)
def bass(b, pat="x-x-x-x-x-x-x-x-"): r = root(b, 35); BASS.bar(b, grid(pat, lambda i: r))
def rain(b, pat="0-1-2-3-4-3-2-1-"): G2.arp(CS, b, pat, G2.open_shape(S.chords[b]))
def pad(b, center=62): chord_tracks(S, PAD, b, "x---------------", center)
# 光ってから鳴るまで: 光る（kira）→ gap 拍あとに雷（タムの連打＋低く落ちる音）
def thunder(b, gap):
    FXB.add(b, 0, "kira", 1); t = gap
    tb, tbeat = b + int(t // 4), t % 4
    if tb < S.nb:
        FXB.add(tb, tbeat, "subdrop", 2)
        D.tom(tb, ("R:%g " % tbeat if tbeat else "") + "D3:0.25 D3:0.25 F3:0.25 D3:0.25!" + (" R:%g" % (4 - tbeat - 1) if 4 - tbeat - 1 > 0 else ""))

DR = {
    "funk": [dict(k="x.....x...x..x..", s="....X..o.o..X...", h="x.x.x.x.x.x.x.x."), dict(k="x.....x.x.....x.", s="....X..o....X.o.", h="x.x.x.xOx.x.x.x.")],
    "dbl": [dict(k="xxxxxxxxxxxxxxxx", s="..X...X...X...X.", h=NO, c="r...r...r...r..."), dict(k="xxxxxxxxxxxxxxxx", s="..X...X...X...X.", h=NO, c="r...r...r...rr..")],   # 楽譜: 16分のキックと8分ウラのスネア
    "bounce": [dict(k="x.........x.....", s="....o.......o...", h="x.xxx.xxx.xxx.x."), dict(k="x......x..x.....", s="....o.......o..o", h="x.xxx.xxx.xxx.xx")],
    "ride": [dict(k="x.....x...x.....", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="x.....x.x.....x.", s="....X.......X.o.", h=NO, c="r.r.r.r.r.r.rr.r")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ and g["h"] != NO else g["h"], "t": NO, "c": c})
    if fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "cresc": fill_cresc(D, b, 2, True)

# ================= 歌（ロ短調: 1＝B3。テトの音域 A3〜F#5。♭5＝F（楽譜のブルーノート））=================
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
            if nxt is not None and g.rfind("x") >= 12 + (nxt[0].find("x") if len(nxt) == 3 else 0): g = next(x for x in alts if x.rfind("x") <= 12)
        assert len(g) == 16 and g.count("x") == n, (name, txt, g)
        rows.append((g, dg, txt))
    for k in range(len(rows) - 1):                                                   # 息つぎ: 次の句の前に 2 マス（8分1つ）以上の休み
        g, dg, txt = rows[k]; nx = rows[k + 1][0]
        if g == "R" or nx == "R": continue
        ns = nx.find("x"); end = min(16, 14 + ns); last = g.rfind("x")
        if last + 1 <= end and end < 16: rows[k] = (g[:end] + "." * (16 - end), dg, txt)
    SG.sing(name, rows)

sing("ごろごろ", [("ごろごろって", "5 5 5 3' 2'"), ("そらがなった", "1' 7 6 5 3"), ("まどのそとは", "4 4 4 1' 7 5"), ("むらさきいろ", "6 5 4 b5 4 3"),
                ("かさをもたずに", "5 5 5 3' 2' 1' 7"), ("でてきちゃった", "6 5 4 3 1"), ("ほんとうは", "4 4 4 7 6"), ("こわいのに", "5 4 3 1 3"),
                ("むねのおくが", "5 5 5 3' 2' 1'"), ("ぴかぴか", "1' 7 6 5"), ("ひかるたびに", "4 4 4 1' 7 6"), ("はしりたくなる", "5 4 3 4 5 4 3"),
                ("いちにさん", "5 5 5 3' 1'"), ("かぞえて", "7 6 5 4"), ("まってる", "3 4 5"), None], off=0)                    # 同じ音を連打してから跳ぶ
sing("かけだす", [("x-xx-xx-x-xx----", "みずたまりとんで", "5 5 4 3 4 5 7 5"), ("x-x-x-x---------", "ぱしゃぱしゃ", "3' 2' 1' 7"),
                ("x-xx-xx-x-xx----", "かぜをおいこして", "5 5 4 3 4 5 1' 7"), ("x-x-x-----------", "すすめ", "3' 2' 1'"),
                ("x-xx-xx-x-xx----", "くもがまっくろでも", "5 5 4 3 4 5 7 6"), ("x-x-x-----------", "へいき", "5 4 3")])           # 倍の速さ・2小節の句
CHO = [("かみなりさん", "3' 3' 2' 1' 7 1'"), ("こっちへおいで", "2' 1' 7 6 5 6"), ("わたしのこえも", "3' 3' 2' 1' 7 1' 2'"), ("ひびかせたい", "2' 1' 7 5 4 5"),
       ("こわいきもちも", "3' 3' 2' 3' 4' 3' 2'"), ("まるめてなげて", "2' 1' 7 1' 2' 1' 7"), ("はるのそらに", "6 7 1' 2' 3' 2'"), ("とどけ", "1' 7 1'")]
sing("サビ1", CHO + [("かみなりさん", "3' 3' 2' 1' 7 1'"), ("もっとならして", "2' 1' 7 6 5 6"), ("ぴかっとひかる", "3' 3' 2' 1' 7 1'"), ("しゅんかんを", "2' 1' 7 5 4"),
                    ("つかまえたら", "3' 3' 2' 3' 4' 3'"), ("わたしのかち", "2' 1' 7 1' 2' 1'"), ("はるのあらし", "6 7 1' 2' 3' 2'"), ("だいすき", "1' 7 6 1'")], off=0)   # 2小節の句
sing("サビ2", [("....x-x-x-xx-x--", "かみなりさん", "3' 3' 2' 1' 7 1'"), ("x---------------", "ね", "1'"), ("....x-x-x-xx-x--", "いっしょにおどろ", "2' 1' 7 6 5 6"), ("x---------------", "う", "5"),
              ("....x-xx-x-xx-x-", "あめつぶたちと", "3' 3' 2' 1' 7 1' 2'"), ("x-------x-------", "ねえ", "1' 7"), ("....x-x-x-xx-x--", "すてっぷふんで", "2' 1' 7 6 5 6"), ("x---------------", "よ", "5")])   # 休みから入って最後をのばす
sing("ひかりの道", [("とおくのほうで", "5 5 5 3' 2' 1' 7"), ("ひかりのみち", "4 4 4 1' 7 5"), ("できてゆく", "5 5 5 2' 1'"), ("みて", "7 1'")], off=1)          # 同じ音を連打してから跳ぶ
sing("サビ3", [("かみなりさん", "3' 3' 2' 1' 7 1'"), ("x-----x-x-------", "わたし", "2' 1' 7"), ("x---------------", "も", "1'"), None,
              ("ひかってみたい", "3' 3' 2' 3' 4' 3'"), ("x-----x-x-------", "くもの", "2' 1' 7"), ("x-------x-------", "うえ", "1' 7"), None,
              ("こわかったのは", "3' 3' 2' 1' 7 1'"), ("x-----x-x-------", "きのう", "2' 1' 7"), ("x-------x-------", "まで", "1' 7"), None,
              ("いまはもう", "6 7 1' 2' 3'"), ("x-----x-x-------", "へいき", "2' 1' 7"), ("x-------x-------", "だよ", "1' 1'"), None], off=0)          # 4小節のばす長い句
sing("サビ4", [("........xx-xx-xx", "かみなりさん", "3' 3' 2' 1' 7 1'"), ("x-x-x-----------", "またね", "2' 1' 7"), ("........x-xx-x-x", "らいねんも", "3' 3' 2' 1' 7"), ("x-x-x-----------", "きてね", "2' 1' 7"),
              ("........xx-xx-xx", "さくらのころ", "3' 3' 2' 3' 4' 3'"), ("x-x-x-----------", "まってる", "2' 1' 7"), ("........x-xx-x-x", "ぴかぴかの", "6 7 1' 2' 3'"), ("x-x-x-x---------", "ひかりで", "2' 1' 7 1'")])   # 小節のまん中から入る
sing("虹", [("あめがあがって", "5 5 4 3 4 5"), ("x-----x-x-------", "にじが", "7 6 5"), ("x-------x-------", "でた", "4 3"), None,
           ("ぬれたかみも", "5 5 4 3 4 5"), ("x-----x-x-------", "わらって", "7 6 5"), ("x-------x-------", "いる", "4 5"), None,
           ("またあいたいな", "1' 7 6 5 4 3 4"), ("x-----x-x-------", "はるの", "3 4 5"), ("x-------x-------", "らい", "4 1"), None], off=1)   # 4小節のばす長い句
BADS = SG.BAD
if BADS:
    for x in BADS: print("  ×", x)
    raise SystemExit("歌の音の数と歌詞の拍の数が合わない")

# ================= 楽器の旋律 =================
ANS = ["R:2 3':0.25 2':0.25 1':0.5 5:1", "R:2 4':0.25 3':0.25 2':0.5 7:1", "R:2.5 5':0.25 4':0.25 3':1", "R:2 2':0.5 1':0.5 b5:0.5 4:0.5"]   # 歌のすき間の答え（歌をなぞらない）
for s_ in ANS: assert abs(sum(float(x.split(":")[1]) for x in s_.split()) - 4) < 1e-6, s_
mel = lambda s: KB.mel(s, oct=3)
TH = {"ごろごろ": (0, 4), "ドロップ1": (4, 3), "サビ1": (8, 2), "サビ3": (0, 1), "サビ4": (0, 0)}            # 光ってから鳴るまで（場面の何小節め・何拍）

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in TH and i == TH[n][0]: thunder(b, TH[n][1])
    if n == "ごろごろ":                                                     # 和音を1回鳴らしてすぐ歌: 最初は和音1回、そのあとリフがだんだん入る
        if i == 0: power(b, "x---------------"); FXB.add(b, 0, "impact", 2); put_bar(D, b, {"k": "X...............", "s": NO, "h": NO, "t": NO, "c": "C..............."}); continue
        if i < 4: rain(b); bass(b, "x-------x-------")
        else: riff(b, "score" if i % 2 == 0 else "score2", both=i >= 8); rain(b, "0---2---4---2---")
        if i >= 4: dr(b, "bounce" if i < 8 else "funk", i, crash_=i in (4, 8), fill="cresc" if last else "short" if i % 4 == 3 else None)
        if i % 4 == 3 and i >= 4: LG.bar(b, mel(ANS[(i // 4) % 4]))
    elif n == "かけだす":                                                   # 倍の速さ: 走り出す
        riff(b, "push"); dr(b, "funk", i, crash_=i == 0, fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n.startswith("ドロップ"):                                          # ドロップ: 楽譜のリフ＋16分のキック（ダブルバス）
        riff(b, "score" if i % 2 == 0 else "score2"); pad(b, 60)
        dr(b, "dbl" if i % 4 != 3 else "funk", i, crash_=i % 4 == 0, fill="short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if i % 4 == 2: BELL.bar(b, mel(("1'':0.5 5':0.5 3':0.5 1':0.5 R:2", "3'':0.5 1'':0.5 5':0.5 3':0.5 R:2")[(i // 4) % 2].replace("1''", "1'").replace("3''", "3'")))
    elif n.startswith("サビ"):                                              # サビ: 歪みの和音（8分）・雨の分散和音・ファンクの16分
        power(b, "x-x-x-x-x-x-x-x-" if n != "サビ2" else "x-------x---x---"); bass(b, "x-x-x-xxx-x-x-xx"); rain(b); pad(b, 64)
        dr(b, "funk" if n != "サビ3" or i % 8 < 6 else "dbl", i, crash_=i % 4 == 0, fill="cresc" if last else "short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if n == "サビ3" and i % 4 == 3: LG.bar(b, mel(ANS[(i // 4) % 4]))
    elif n in ("立ち上げ", "にせ"):                                         # 立ち上げ（にせは静かな場面へ落とす）
        power(b, ("x---------------", "x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-")[min(3, i // 2)]); bass(b, "x-------x-------")
        if not (n == "にせ" and i >= 6): D.set(b, "x...x...x...x...", NO if i < 2 else ("....X.......X..." if i < 6 else "x.x.x.x.xxxxXXXX"), "x.x.x.x.x.x.x.x.")
        if i == 0: FXB.add(b, 0, "riser", 8)
        if n == "にせ" and i == 6: FXB.add(b, 0, "down", 2); rain(b, "0---1---2---3---"); pad(b, 60)
        if n == "にせ" and i == 7: rain(b, "3---2---1---0---")
    elif n == "ひかりの道":
        rain(b); bass(b, "x-------x---x---"); dr(b, "bounce", i, fill="cresc" if last else None)
    elif n == "虹":                                                         # 雨があがって虹。最後の4小節はリフだけが残る
        if i < 8: rain(b, "0-2-4-2-1-3-5-3-"); bass(b, "x-------x-------"); pad(b, 62); dr(b, "ride" if i < 4 else "bounce", i, crash_=i == 0)
        else: riff(b, "score" if i % 2 == 0 else "score2", both=False); BASS.bar(b, "R:4")
        if i == 0: FXB.add(b, 0, "kira", 1)
FXB.write()
S.fade_out = 0
S.desc = ("仮: 重音テト（キュート）のボカロ。重いリフのロック（103・ロ短調・約4分26秒）。人間が作った楽譜（2026-04-17。B の16分の連打のリフ・Bm→G→A のベース・16分のキック・ブルーノートの F）を素材にした曲。"
          "春の雷の日、こわいのに外へ走り出す。和音を1回鳴らしてすぐ歌い、最後はリフだけが残る。光ってから雷が鳴るまでの間が、曲が進むほど短くなる。形はくじ（種 1302）")
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "cute", gains={"ひかりの道": 1.0, "虹": 0.5}, swing=0.12, feel="laidback", human=0.38)
