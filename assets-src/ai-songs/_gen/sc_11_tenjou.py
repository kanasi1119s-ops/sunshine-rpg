# SC 11「三時二分の白い天井」（仮）3:02 AM Ceiling — 重音テト（クリア。v3 まではウィスパー）のボカロ。ダークなダンスロック。4分の4・132・変ロ短調（ドリア）。144小節・約4分22秒。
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
# v4: 声はウィスパー → クリア（1曲を通して1種類）
S.kit = "crocell-punch"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.1"
KB = Key("Bb", "minor"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
BM, EB, DB, F5, GB, AB = "Bbm9", "Ebm9", "Dbmaj7", "Fm7", "Gbmaj7#11", "Ab6"   # v8: Eb9→Ebm9・Faug→Fm7（歌が A♮・G♮ とぶつかって歌いにくかったので、和音を変ロの自然的短音階だけに）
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
scene("ギターのソロ", 8, "solo", LOOP * 2)                                                # v5: 名前はそのまま（中身はシンセのソロ）
scene("ねえ", 4, "verse", [GB, AB, BM, F5])
scene("サビ半", 10, "chorus", [BM, BM, EB, EB, DB, DB, F5, F5, GB, F5])
scene("ドロップ", 8, "drop", LOOP * 2)
scene("バトン", 5, "outro", [BM, EB, DB, F5, BM])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.24
SCL = {10, 0, 1, 3, 5, 6, 8}                                                         # 変ロのドリア（B♭ C D♭ E♭ F G A♭）

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, "sustain": 1.6, **k}
# v5（2026-12-02 人間「sc11のギター、キーボードに変えよう」）: ギターを全部キーボードにした
#   和音の刻み＝電子ピアノ／分散和音＝矩形波のプラック／歪みのリフ＝のこぎり波のスタブ（根音と5度）／ソロ＝シンセのリード
EPK = [S.track(f"電子ピアノ（和音の刻み）{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.045, pan=(-0.45, -0.3, -0.15)[i], reverb=0.2, fx=[LP(4600)]) for i in range(3)]
PLK = S.track("プラック（分散和音）", "keys", patch="kfbSquarePluck", volume=0.04, pan=0.45, reverb=0.24, fx=[LP(5200), DL(0.75, 0.15, 0.25)])
STB = [S.track(f"シンセのスタブ（リフ）{i + 1}", "keys", patch="kfbSawStab", volume=0.032, pan=(-0.55, 0.55)[i], reverb=0.12, fx=[LP(3800)]) for i in range(2)]
LG = S.track("シンセのソロ", "keys", patch="kfbTranceLead", volume=0.05, pan=0.1, reverb=0.22, fx=[LP(5600), DL(0.75, 0.12, 0.2)])
BASS = S.track("エレキベース（指弾き・オクターブを跳ぶ）", "bass", volume=0.18, pan=0, duck=0.12, fx=[{"type": "eq", "low": 1, "mid": 2, "midHz": 900, "high": 1}])
SUB = S.track("サブベース（4つ打ちの所）", "bass", patch="kfbSub", volume=0.06, pan=0, duck=0.45)
HOOK = S.track("フックのシンセ（ガラスの電子ピアノ）", "keys", patch="kfbGlassEp", volume=0.06, mono=True, pan=0.12, reverb=0.3, fx=[LP(5200), DL(0.75, 0.2, 0.3)])
SHEEP = S.track("ひつじの数（小さなベル）", "keys", patch="kfbGlocken", volume=0.03, mono=True, pan=-0.3, reverb=0.4, fx=[LP(6000), DL(0.5, 0.18, 0.3)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.016, pan=(-0.4, 0.4)[i], reverb=0.4, duck=0.35, fx=[LP(4200)]) for i in range(2)]
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.045, 0.1, 0.3), FXT("効果音の重ね2（逆回し・きらめき・グリッチ）", 0.035, -0.15, 0.35)])

def root(b, lo): ch = S.chords[b]; return low_root(ch.split("/")[0], lo)
def _hits(pat):                                                                         # ギターの型（D d U u -）を、鍵盤の打つ位置（x と -）にする
    return "".join("x" if c in "DdUu" else ("-" if c == "-" else ".") for c in pat)
def gl(b, pat): chord_tracks(S, EPK, b, _hits(pat), 64)
def gr_arp(b, pat="0--1--2--1-3--2-"):                                                   # プラックの分散和音（数字＝和音の何番めの音、-＝のばす）
    ts = sorted(voice(S.chords[b], 70, 4)); out = []; k = 0
    while k < 16:
        L = 1
        while k + L < 16 and pat[k + L] == "-": L += 1
        out.append((f"{N(ts[min(3, int(pat[k]))])}" if pat[k].isdigit() else "R") + f":{L * 0.25:g}"); k += L
    PLK.bar(b, " ".join(out))
def riff(b, pat="D.d.D.d.D.d.D.d."):
    r = root(b, 46); h = _hits(pat)
    STB[0].bar(b, grid(h, lambda i_: r)); STB[1].bar(b, grid(h, lambda i_: r + 7))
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

# ---- v4（2026-12-02 人間「sc11は歌がかなり聞きにくい」「Sc11歌の部分の構築の仕方再検討して」）: 歌の作り方を作り直した ----
#   ① 声: ウィスパーは息が多く伴奏に埋もれたので、1曲を通してクリアに（声は1曲1種類のまま）
#   ② 高さ: 旋律がテトの低い所（B♭3〜F4）に集まっていた → Aメロは F4〜B♭4、サビは B♭4〜E♭5 を中心に。サビの頭は楽譜の 5・♮6・7・1' で駆け上がる
#   ③ リズム: 決まった型（ALT）を順番に当てていたのをやめ、1行ずつ手で書いた。8分を中心に、1小節は 7 音まで。句の終わりは休んで、すき間にギターが答える
#   ④ 伴奏: 歌のある小節は、歪みのリフとパッドを小さくする（下の riff・pad の音量）
# v8（同日 人間「音程が歌いにくいのよ」）: 歌の ♮6（G）と、和音の増三和音（A♮）・E♭9（G♮）がぶつかっていたのが根っこ。歌も和音も変ロの自然的短音階（G♭・A♭）だけにそろえた
# v7（2026-12-02 人間「音程だけ歌いやすくできないかな？」）: リズム・歌詞はそのままで、音程だけ直した。6度・7度の大きな跳びをやめて4度までに、いちばん高い音を E♭5 → D♭5 に、句の終わりは和音の音で落ちつける
X5 = "x-x-x-x---x-----"                                                                  # 「おどろうか」のフック: 最後の「か」を1拍遅らせる
sing("眠れない", [("x-x-x-x-x-x-----", "ねむれないの", "5 6 7 7 6 5"), ("x-x-x-x-x-------", "よるのそこ", "4 5 6 5 4"), ("x---------------", "に", "5"), None,
                ("x-x-x-x-xx-x----", "まくらのうらで", "5 6 7 1' 7 6 5"), ("x-x-x-x---------", "ひつじが", "1' 7 6 5"), ("x-x-x-----------", "にげた", "5 4 4"), None])
sing("A", [("x-x-x-xx-x-x----", "あたまのなかで", "5 5 6 7 6 5 4"), ("x-x-x-x-x-------", "まわるおと", "5 4 3 4 5"), ("x-x-x-xx-x-x----", "きのうのことば", "5 5 6 7 1' 7 6"),
           ("x-x-x-xx-x-x----", "ひろいあつめて", "6 7 1' 7 6 5 4"), ("x-x-x-----------", "かべに", "5 6 7"), ("x-x-x-x---------", "ならべる", "7 6 5 4"),
           ("x-x-x-x---------", "ひとりの", "5 5 4 5"), ("x-x-xx-x-x------", "てんらんかい", "6 5 4 4 3 4")])
sing("窓", [("........x-xx-x-x", "ゆびさきで", "1' 7 6 7 1'"), ("x-x-x-x-x-------", "なぞるのは", "7 6 5 6 7"), ("........x-xx-x-x", "ねむらない", "1' 2' 3' 2' 1'"),
           ("x-x-xx-xx-------", "まちのあかり", "7 6 7 1' 7 6"), ("........x-x-x-x-", "とおくで", "5 6 7 1'"), ("x-x-x---x-------", "だれかも", "7 6 5 5"),
           ("........x-xx-x-x", "おきてるの", "6 7 1' 7 6"), ("x-------x-------", "かな", "5 5")])                     # 小節のまん中から入る
sing("サビ別1", [(X5, "おどろうか", "5 6 7 1' 1'"), ("x-x-x-x-x-x-----", "ねまきのまま", "2' 1' 7 6 7 1'"), ("x-x-x-x-x-x-----", "ゆかのうえで", "3' 3' 2' 1' 2' 3'"),
               ("x-x-xx-x-x------", "かげとふたり", "2' 1' 7 1' 7 6"), ("x-x-x-xx-x-x----", "あさがくるまで", "5 6 7 1' 2' 3' 2'"), ("x-x-x-x-x-------", "あとすこし", "3' 3' 2' 1' 2'"),
               ("x-x-x-x-x-------", "このままで", "1' 7 6 7 1'"), ("x---x---x-x-----", "いさせて", "2' 1' 7 1'"),
               (X5, "おどろうか", "5 6 7 1' 1'"), ("x-x-x-x-x-x-----", "まわるへやで", "2' 1' 7 6 7 1'"), ("x-x-x-x-x-x-----", "はだしのまま", "3' 3' 2' 1' 2' 3'"),
               ("x-x-x-x-x-------", "かけていく", "2' 1' 7 6 5"), ("x-x-x-xx-x-x----", "あさがくるまで", "5 6 7 1' 2' 3' 2'"), ("x-x-x-x-x-------", "あとすこし", "3' 3' 2' 1' 2'"),
               ("x-x-x-xx-x-x----", "ねむくなるまで", "1' 7 6 7 1' 2' 1'"), (X5, "おどろうか", "5 6 7 1' 1'")])        # 2小節の句
sing("サビ別2", [(X5, "おどろうか", "5 6 7 1' 1'"), ("x-x-x-x-x-------", "ひとりきり", "2' 1' 7 6 5"), (X5, "おどろうか", "6 7 1' 2' 2'"), ("x-x-x-x-x-x-----", "ゆめのてまえ", "3' 2' 1' 7 1' 2'"),
               (X5, "おどろうか", "5 6 7 1' 1'"), ("x-x-x-x-x-------", "つまさきで", "2' 1' 7 1' 2'"), (X5, "おどろうか", "6 7 1' 2' 3'"), ("x-x-x-x-x-------", "まだいける", "3' 2' 1' 7 1'")])   # 1小節の句
sing("サビ", [("x-x-x-xx-x-x----", "こころのおくの", "5 5 6 7 1' 7 1'"), ("x-x-x-xx-x-x----", "とびらがひらく", "2' 2' 3' 2' 1' 7 1'"), ("x-------x-------", "おと", "2' 1'"),
             ("x-x-x-x-x-x-----", "ふみならして", "3' 3' 2' 1' 2' 3'"), ("x-x-x-x-x-------", "ゆかがなる", "3' 3' 2' 1' 2'"), ("x-------x-------", "ほら", "1' 7"),
             ("x---x---x-------", "あさが", "5 6 7"), ("x-------x-------", "くる", "1' 1'")])                                      # 3小節の句（3＋3＋2）
sing("夜明け", [("x-x-x-x-x-x-----", "ああもうすぐ", "5 5 5 1' 7 1'"), ("x-x-x-x-x-x-----", "そらがしらむ", "7 6 5 4 5 6"), ("x-x-x-x-x-x-----", "めざましより", "4 4 4 7 6 5"),
              ("x---x---x-------", "さきに", "6 5 4"), None, ("x-x-x-x-x-x-----", "まぶたのうえ", "5 5 5 1' 2' 1'"), ("x-x-x-x-xx-x-x--", "ゆきがふるみたい", "7 1' 7 6 5 6 7 1'"), None,
              ("x-x-x-x-x-x-----", "かたつむりの", "4 4 4 7 1' 7"), ("x-x-x-x---------", "はやさで", "1' 7 6 7"), ("x-x-x-x---------", "おちてく", "6 5 4 5"), None])   # 同じ音を連打してから跳ぶ
sing("ねえ", [("x-x-x-x-x-------", "ねえきいて", "5 5 5 1' 7"), ("x-x-xx-x-x------", "まだおきてる", "1' 7 6 7 1' 2'"), ("x-x-x-x-x-------", "ふたりめの", "5 5 5 2' 1'"), ("x---x---x-------", "わたし", "2' 1' 1'")])
sing("サビ半", [(X5, "おどろうか", "5 6 7 1' 1'"), ("x-x-x-x---------", "ゆっくりと", "2' 1' 7 1'"), (X5, "おどろうか", "6 7 1' 2' 2'"), ("x-x-x-x-x-------", "ねむるまで", "3' 2' 1' 7 1'"),
              ("x-x-x-x-x-x-----", "まわれまわれ", "1' 7 6 7 1' 2'"), ("x-x-x-xx-x-x----", "ゆめのいりぐち", "3' 2' 1' 7 6 7 1'"), (X5, "おどろうか", "5 6 7 1' 1'"),
              ("x-x-x-x-x-------", "あとすこし", "2' 1' 7 6 5"), ("x---x---x---x---", "おやすみ", "5 6 7 1'"), None])
sing("バトン", [("x-x-x-xx-x-x-x--", "あしたのわたしへ", "5 5 6 7 6 5 4 5"), ("..x-x-x-x-------", "ばとんを", "5 4 3 4"), ("....x-x-x-x-----", "わたすね", "4 5 6 5"), None, None])
BADS = SG.BAD
if BADS:
    for x in BADS: print("  ×", x)
    raise SystemExit("歌の音の数と歌詞の拍の数が合わない")

# ================= 楽器の旋律 =================
# フック: 楽譜の歌の動き（5・♮6・♭7）を、ガラスの電子ピアノで1オクターブ上に。3つ目の音で半音の D（#3）ににじむ
HK = ["F5:0.75 Gb5:0.25 Gb5:0.5 Ab5:1 F5:0.5 Eb5:1", "Db5:0.5 Eb5:0.5 F5:1 R:0.5 Ab4:0.5 C5:1", "F5:0.75 Gb5:0.25 Ab5:0.5 Bb5:1 Ab5:0.5 F5:1", "Db5:1 Eb5:0.5 F5:2.5"]
SO = ["F4:0.25 Gb4:0.25 Ab4:0.5 Bb4:0.5 Db5:0.5 C5:1 Ab4:1", "Bb4:0.5 C5:0.5 Db5:0.5 Eb5:0.5 F5:2", "Ab5:0.5 Gb5:0.5 F5:0.5 Eb5:0.5 Db5:1 C5:1", "Ab4:0.5 C5:0.5 Eb5:0.5 F5:0.5 Db5:2",
      "F5:0.25 Ab5:0.25 Bb5:0.5 Ab5:0.5 F5:0.5 Eb5:1 Db5:1", "Eb5:0.5 F5:0.5 Gb5:1 F5:0.5 Eb5:0.5 Db5:1", "C5:0.5 Db5:0.5 Eb5:0.5 F5:0.5 Ab5:1 Gb5:1", "F5:3 R:1"]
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
S.desc = ("仮: 重音テト（クリア）のボカロ。ダークなダンスロック（132・変ロ短調・約4分22秒）。人間が作った楽譜（10/11 3:02。歌の 5・♮6・♭7 の動き・ギターの B♭m/D♭ と増三和音の刻み・オクターブを跳ぶベース）を素材にした曲。"
          "眠れない夜中、ひとりで床の上で踊りだす。ギターとベースだけで始まり、最後はフックをくり返しながら消えていく。ひつじを数える小さなベルが最初から最後まで鳴る。形はくじ（種 1102）")
finish(S, LY, V, 0, flat=True)
# v3（2026-12-02 人間「sc11は歌がかなり聞きにくい」）: ステムから歌 +3.5dB・伴奏 -1.5dB で混ぜ直した（v3_remix.sh --gain vocal=+3.5 --gain backing=-1.5）
post(sys.argv[1], S, VOCAL, "clear", gains={"フック": 2.5, "眠れない": 1.0, "A": 0.5, "窓": 0.5, "立ち上げ1": 1.0, "立ち上げ2": 2.0, "にせ2": 1.5, "夜明け": 0.5, "ギターのソロ": 2.0, "ねえ": 0.5, "ドロップ": 2.5, "バトン": 1.5}, swing=0.0, feel="pushed", human=0.35)
if VOCAL:                                                                              # v4: 歌を +2dB・伴奏を -1dB（v3 は +3.5／-1.5。声をクリアにしたので少し戻した）
    from vt3x_lib import load, save
    js = load(sys.argv[1]); js["vocalLevel"] = js.get("vocalLevel", 1) * 10 ** (2.0 / 20)
    for p_ in js["parts"]: p_["volume"] = p_.get("volume", 1) * 10 ** (-1.0 / 20) if "volume" in p_ else p_.get("volume")
    js["parts"] = [{k: v for k, v in p_.items() if not (k == "volume" and v is None)} for p_ in js["parts"]]
    save(sys.argv[1], js)
