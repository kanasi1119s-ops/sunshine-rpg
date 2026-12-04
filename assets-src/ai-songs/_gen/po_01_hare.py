# PO 01「ぜんぶ晴れのせい」（仮）Blame It All on the Sunshine — インスト。明るいエレクトロポップ。122・ト長調（最後のサビは変イ長調）。約4分20秒。
# 2026-12-04 人間「20種類使って明るいポップな曲作って欲しいな。ドラムは、バスドラがドン、ドン、ドンと単純でいいかな。電子系メインでいいな。
#   リズムを感じて、体で取りやすいリズム曲にして欲しいかな。」
# v3（2026-12-04 人間「ドア違うな。最初からサビみたいな盛り上がり方にして」）: エレベーターとドアの「止め」はやめた。
# 物語: 朝から雲ひとつない晴れ。窓をあけたとたんに体が動き出して、そのまま1日じゅう踊ってしまう。踊ってしまうのは、ぜんぶ晴れのせい。
# この曲だけのもの: 前奏の「合言葉」＝声のかけらとはじくプラックの2小節（ソ・ラ・シ…レ・シ／ド・ラ・ソ・ファ…レ・ド）。
#   人間「前奏で全て持っていくような感じで」「全部持ってくって言うのは相手の興味を、耳に残らせるということよ」「曲の長さは4分以上」
#   「長くするのが絶対じゃない。長い＝印象に残るわけじゃない」→ 前奏は8小節のまま、合言葉を少ない音ではっきり聞かせて耳に残す
#   （1〜2小節: 合言葉とキック・手びょうしだけ／3〜4: ベースと和音の刻み／5〜8: 全員・合言葉にフックが答える・最後は全員のキメ）。
#   合言葉はサビの終わり・間奏の頭・終わりにも戻ってくる。最後もサビの勢いのまま、全員でそろえた一打で終わる。
# ノリ（体で取りやすく）: キックは4つ打ちで単純に（ドン・ドン・ドン・ドン）。裏のハイハット・2と4拍の手びょうし・ベースの裏打ちのオクターブで揺らす。
#   指パッチン（A）・和音の裏の刻み（サビ）・声のかけら（間奏）で、場面ごとに体の揺れる所を変える。
# 似た曲との区別: 4つ打ちの SC09「コインランドリー・ディスコ」（128・ニューディスコ・イ長調）とは、テンポ・調・ノリ・音色（ギターなし）を変える。
# 20 の音源（電子の音が中心・ギターと生楽器なし）: 電子ドラム・フックのトランスリード・はずむ A の音（DNA シーケンス）・ソロのリード・矩形波の和音の刻み
#   ・ポップコーンのプラック・やわらかい和音・FM の電子ピアノ・ベルの「ポーン」・ちいさな声のかけら・サブベース・はずむベース・手びょうし（かわいい効果音）
#   ・指パッチン（季節の効果音）・ライザー・逆回しのふくらみ・逆回しのシンバル・シュッ（場面の変わり目）・キラキラのベル・デジタルのマレット。
from kp10_lib import *
import os as _os, random, re as _re
VOCAL = False

S = Song("93", "hare", "ぜんぶ晴れのせい（仮）", "Blame It All on the Sunshine", 122, 4, "G", "major", "明るいエレクトロポップ（インスト）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.35
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(c) if k == 0 else NAMES[(PCX[c] + n) % 12] for k, c in enumerate(ch.split("/")))

VA = ["Gmaj9", "Bm7", "Cmaj9", "Cm6"]                                                   # A（Ⅳ → Ⅳm でくもって戻る）
VB = ["Am9", "Bm7", "Cmaj9", "Bbmaj7", "Am9", "Bm7", "Cmaj9", "D7sus4"]                 # B（♭Ⅵ に横ずれ）
CH = ["Gmaj9", "F6", "Cmaj9", "Cm6", "Em9", "D6", "Cmaj9", "D7sus4"]                    # サビ（Ⅰ → ♭Ⅶ の明るさ）
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("前奏", 8, "intro", CH)
scene("A1", 16, "verse", VA * 4)
scene("B1", 8, "pre", VB)
scene("サビ1", 16, "chorus", CH * 2)
scene("A2", 16, "verse", VA * 4)
scene("B2", 8, "pre", VB)
scene("サビ2", 16, "chorus", CH * 2)
scene("間奏", 16, "solo", CH * 2)
scene("最後のサビ", 16, "chorus", [tp(c, 1) for c in CH * 2][:14] + ["Emaj7", "Ab"])     # 頂上で1回だけ、思いがけないホ長調の和音へ飛ぶ
scene("終わり", 8, "outro", [tp(c, 1) for c in CH])
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（自作）=================
# フック（2026-12-04 人間「印象に残るメロディを」「型に囚われすぎて、基本に忠実なメロディばかり」「型にハマらないけどまとまったメロディが欲しい」）
#   まとまり: 1つの芯「同じ音を付点で3回打って、1オクターブ下へ落ちる」（タン・タン・タン・トン）を、句のはじめに何度も戻す。
#   型を外す所: 句の長さを 3・3・2 小節にする（2・2・2・2 にしない）／裏から入って4度をのばす（ヘの和音の上のシ♭）／6度の大きな跳び上がり
#     ／分散和音で一気にかけ上がる／しゃっくりのような休みの入った2音／最後は長調の中のファ♮を強い拍に置いて、半音ずつソへすべりこむ。
HOOK = [["D6:0.75! D6:0.75 D6:0.75 D5:0.75! G5:0.5 A5:0.5", "R:0.25 C6:0.5 A5:0.25 R:0.5 Bb5:1.5! A5:0.5 F5:0.5"],      # 句1（3小節）: 芯 → 裏から入って4度をのばす →
        ["G5:0.5 R:0.5 E6:2! D6:0.5 B5:0.5", "Eb6:0.75! Eb6:0.75 Eb6:0.75 Eb5:0.75! G5:0.5 A5:0.5"],                    #   6度跳んでのばす ／ 句2（3小節）: 芯をくもらせて（ミ♭）→
        ["G5:0.25 B5:0.25 E6:0.25 G6:0.25 R:0.5 F#6:1.5! E6:0.5 D6:0.5", "R:1 A6:0.25 F#6:0.25 R:0.5 A6:0.25 F#6:0.25 R:0.5 D6:1"],   # 一気にかけ上がる → しゃっくり
        ["E6:0.75! D6:0.75 B5:0.75 A5:0.75! G5:0.5 E5:0.5", "F5:1! F#5:0.5 G5:2.5"]]                                   # 句3（2小節）: 芯のリズムで下りて、ファ♮からソへすべる
HOOKB = HOOK                                                                                    # サビの後半も同じ旋律（覚えてもらう）。厚みだけ足す
VM2 = ["B4:0.75 D5:0.25 R:0.5 G5:0.5 F#5:0.5 D5:0.5 B4:1", "R:0.25 D5:0.25 F#5:0.5 A5:0.5 R:0.5 F#5:0.75 D5:0.25 B4:1",
       "E5:0.5 G5:0.25 E5:0.25 R:0.5 B5:0.5 A5:0.5 G5:0.5 E5:1", "G5:1 Eb5:0.5 D5:0.5 C5:1 R:1"]                    # A2: リズムを変えた答え
VM = ["B4:0.75 B4:0.75 R:0.5 D5:0.25 E5:0.25 G5:1 R:0.5", "F#5:0.75 F#5:0.75 R:0.5 A5:0.25 B5:0.25 D6:1! R:0.5",
      "G5:0.5 E5:0.25 R:0.25 B4:1.5 R:0.5 C5:0.25 D5:0.25 E5:0.5", "Eb5:1.5! D5:0.25 C5:0.25 R:0.5 A4:0.5 G4:1"]          # A: 芯の「同じ音を付点で」を低く小さく
BM = ["G5:0.75 G5:0.75 G5:0.5 R:0.5 G5:0.25 A5:0.25 G5:1", "G5:0.75 G5:0.75 F#5:0.5 R:0.5 F#5:0.25 G5:0.25 A5:1",
      "G5:0.75 G5:0.75 G5:0.5 R:0.5 B5:0.25 C6:0.25 D6:1", "F6:1.5! D6:0.5 R:0.5 Bb5:0.5 A5:1",
      "G5:0.75 G5:0.75 G5:0.5 R:0.5 E6:0.25 D6:0.25 C6:1", "B5:0.75 A5:0.75 F#5:0.5 R:0.5 D6:0.25 E6:0.25 F#6:1",
      "G6:2! E6:0.5 D6:0.5 B5:1", "R:4"]                                                                                # B: 旋律はソに居すわり、下の和音だけが動いてためる → 最後に一気に上へ
SOLO = ["G5:0.25 A5:0.25 B5:0.5 D6:0.5 R:0.5 B5:0.5 A5:0.5 G5:1", "A5:0.5 C6:0.5 R:0.5 A5:0.25 G5:0.25 F5:1 R:1",
        "E5:0.25 G5:0.25 B5:0.5 E6:1 D6:0.5 B5:0.5 G5:1", "Eb6:0.5 D6:0.5 C6:0.5 A5:0.5 G5:2",
        "B5:0.5 G5:0.25 E5:0.25 F#5:0.5 G5:0.5 B5:1 R:1", "A5:0.25 B5:0.25 A5:0.5 F#5:0.5 D5:0.5 E5:0.5 F#5:0.5 A5:1",
        "G5:0.5 E5:0.5 C5:0.5 E5:0.5 G5:0.5 B5:0.5 D6:1", "C6:1 A5:1 D6:2"]


def tok(x, t=0, k=1):
    if x.startswith("R"): return f"R:{float(x.split(':')[1]) * k:g}"
    n_, d = x.split(":", 1); acc = "!" if d.endswith("!") else ""
    return f"{N(midi(n_) + t)}:{float(d.rstrip('!')) * k:g}{acc}"


def put(tr, b, s, t=0):
    assert abs(sum(float(x.split(":")[1].rstrip("!")) for x in s.split()) - 4) < 1e-6, s
    tr.bar(b, " ".join(tok(x, t) for x in s.split()))


# ================= 音色（20 の音源）=================
HVOX = S.track("フックを歌う声のシンセ（主役に重ねる）", "lead", patch="kfbFormantLead", volume=0.045, pan=0.0, reverb=0.22, fx=[LP(6000), DL(0.75, 0.1, 0.2)])   # この曲だけの音: 声のようなシンセがフックを歌う
HOOKL = S.track("フックのトランスリード", "lead", patch="kfbTranceLead", volume=0.07, pan=0.0, reverb=0.2, fx=[LP(6500), DL(0.75, 0.12, 0.22)])
VERS = S.track("はずむ A の音（DNA シーケンス）", "lead", patch="surgeDnaSeq", volume=0.07, pan=0.05, reverb=0.18, fx=[LP(6500), DL(0.5, 0.1, 0.18)])
SOLOL = S.track("ソロのリード", "lead", patch="kfbOdinEdmLead", volume=0.065, pan=0.1, reverb=0.22, fx=[LP(6500), DL(0.75, 0.15, 0.25)])
SQC = [S.track(f"矩形波の和音の刻み{i + 1}", "keys", patch="kfbSquareChord", volume=0.026, pan=0, reverb=0.15, duck=0.35, fx=[LP(6000)]) for i in range(4)]
POP = S.track("ポップコーンのプラック", "lead", patch="surgePopcorn", volume=0.03, pan=-0.3, reverb=0.2, fx=[LP(6500), DL(0.75, 0.15, 0.22)])
MEL = [S.track(f"やわらかい和音{i + 1}", "pad", patch="kfbMellowChord", volume=0.02, pan=0, reverb=0.4, duck=0.3, fx=[LP(5000)]) for i in range(3)]
EP = [S.track(f"FM の電子ピアノ{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.03, pan=-0.1, reverb=0.25, fx=[LP(5000)]) for i in range(4)]
SNP = S.track("はじくプラック（裏の合いの手）", "lead", patch="kfbSnapPluck", volume=0.03, pan=0.35, reverb=0.18, fx=[LP(6500)])
VOX = S.track("ちいさな声のかけら", "lead", patch="kfbMunchkinVox", volume=0.04, pan=0.2, reverb=0.2, fx=[DL(0.5, 0.12, 0.2)])
SUB = S.track("サブベース（低い正弦波）", "bass", patch="kfbSub", volume=0.065, pan=0, duck=0.3)
POPB = S.track("はずむベース（裏打ちのオクターブ）", "bass", patch="surgeBassPop", volume=0.05, pan=0, duck=0.2, fx=[LP(2500)])
CLAP = S.track("手びょうし（かわいい効果音）", "guitar", patch="kawaiiFx", volume=0.035, pan=0.05, reverb=0.2, modulate=False)
SNAP = S.track("指パッチン", "guitar", patch="seasonFx", volume=0.03, pan=-0.2, reverb=0.15, modulate=False)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.035, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
CYM = S.track("シンバルの効果音（逆回し）", "guitar", patch="cymbalFx", volume=0.05, pan=0, modulate=False)
WSH = S.track("効果音（場面の変わり目のシュッ）", "guitar", patch="kfbTransitionFx", volume=0.03, pan=0, reverb=0.3, modulate=False)
BELL = S.track("キラキラのベル（分散和音）", "lead", patch="kfbBrightBells", volume=0.022, pan=0.3, reverb=0.35, fx=[DL(0.75, 0.18, 0.25)])
MAL = S.track("デジタルのマレット（合いの手）", "lead", patch="kfbDigiMallet", volume=0.03, pan=-0.25, reverb=0.25, fx=[LP(6500)])


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def broot(ch, lo=31):
    if "/" in ch: pc = PCX[ch.split("/")[1]]; return lo + ((pc - lo) % 12)
    return low_root(ch, lo)


def arp(tr, b, pat, center=79, up=True):
    v = sorted(voice(S.chords[b], center, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); tr.bar(b, grid(pat, lambda i: next(it)))


def swell(b, beats=2): CYM.bar(b, f"R:{4 - beats:g} C4:{beats:g}")


def bass(b, kind, i=0):
    """サブは拍の頭（キックと同じ）、はずむベースは裏のオクターブ。2つ合わせて「ドン・タ・ドン・タ」"""
    ch = S.chords[b]; r = broot(ch); nx = broot(S.chords[min(b + 1, S.nb - 1)]); ps = nx + 1 if nx < r else nx - 1 if nx > r else r + 7
    if kind == "sub": SUB.bar(b, f"{N(r)}:4"); return
    SUB.bar(b, f"{N(r)}:0.5! R:0.5 {N(r)}:0.5 R:0.5 {N(r)}:0.5! R:0.5 {N(r)}:0.5 R:0.5")
    P = {"off": f"R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 12)}:0.5",
         "walk": (f"R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 19)}:0.5 {N(r + 12)}:0.5 {N(r + 10)}:0.5",
                  f"R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 15 if 'm' in ch else r + 16)}:0.5 R:0.5 {N(r + 12)}:0.5 {N(ps + 12)}:0.5 R:0.5")[i % 2]}[kind]
    POPB.bar(b, P)


# ================= ドラム（キックは4つ打ちで単純に。裏のハイハットと手びょうしで揺らす）=================
KICK = "X...X...X...X..."
DR = {"breath": (KICK, "........X.......", "x.......x......."),         # サビの中の息つぎ（キックは4つのまま、ほかは半分に）
      "kick": (KICK, NO, NO), "off": (KICK, NO, "..x...x...x...x."), "pop": (KICK, "....X.......X...", "..x...x...x...x."),
      "pop2": (KICK, "....X.......X...", "x.O.x.O.x.O.x.O."), "pop16": (KICK, "....X.......X..o", "x.Oxx.Oxx.Oxx.Ox")}
def dr(b, kind, fill=None, crash=False, clap=True):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxxx"; h = h[:8] + "........"
    elif fill == "stop": k, s, h = "X...............", NO, NO
    D.set(b, k, s, h)
    if clap and s != NO and fill != "stop": CLAP.bar(b, "R:1 B4:1 R:1 B4:1")                         # 2・4拍の手びょうし
    if crash: D.cym(b, "C2:4")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "前奏":                                     # 前奏でフックそのものを聞かせる（少ない音から始めて、のぼる所で全員）
        if i % 2 == 0: (lambda two: [put(HOOKL, b + q, two[q]) for q in (0, 1)])(HOOK[i // 2])
        if i % 2 == 0: (lambda two: [put(HVOX, b + q, two[q]) for q in (0, 1)])(HOOK[i // 2])
        if i == 0: chords(MEL, b, "x---------------", 62)                                                    # 最初の1小節はフックだけ（ドラムなし）
        elif i < 4:
            dr(b, "pop", crash=i == 1); bass(b, "walk", i); chords(SQC, b, "..x...x...x...x.", 66); chords(MEL, b, "x---------------", 62) if i % 2 == 1 else None
            if i == 1: CLAP.bar(b, "G5:1 B4:1 R:1 B4:1")                                                       # 2小節目で全員が一気に入る
        elif not last:
            chords(SQC, b, ("..x...x...x...x.", "..x...x...x.x.x.")[i % 2], 66); arp(BELL, b, "x.x.x.x.x.x.x.x.", up=i % 2 == 0); arp(POP, b, "..x...x...x...x.")
            if i == 4: chords(MEL, b, "x---------------", 62); CLAP.bar(b, "G5:1 B4:1 R:1 B4:1")
            bass(b, "walk", i); dr(b, "pop16", crash=i == 4)
        else:                                              # 最後の小節: フックのソをのばしたまま、全員でキメ
            chords(SQC, b, "x..x..x...x.x...", 66); D.set(b, "X..X..X...X.X...", "X..X..X...X.XXXX", NO); D.cym(b, "C2:0.75! C2:0.75! C2:2.5!")
            SUB.bar(b, f"{N(broot(ch))}:0.75! {N(broot(ch))}:0.75! {N(broot(ch))}:1! R:0.5 {N(broot(ch))}:1!"); swell(b, 1)
        if i == 2: RIS.bar(b, "C4:8")
        if i == 3: swell(b, 2)
    elif n in ("A1", "A2"):                               # つま先でリズム: はずむ旋律、指パッチン、ベースの裏打ち
        put(VERS, b, VM[i % 4] if (n == "A1" or i % 8 < 4) else VM2[i % 4])
        # Aは引く（サビとの差で印象を作る）: キック・ベース・裏のハイハット・指パッチン・まばらな電子ピアノだけ
        chords(EP, b, ("x...............", "........x.......")[i % 2], 60)
        SNAP.bar(b, "R:1 C#5:1 R:1 C#5:1")
        if n == "A2" and i >= 8: MAL.bar(b, (f"R:2.5 {N(sorted(voice(ch, 79, 3))[2])}:0.5 {N(sorted(voice(ch, 79, 3))[1])}:0.5 R:0.5", "R:4")[i % 2])
        bass(b, "off", i); dr(b, "off", clap=False, crash=i == 0)
    elif n in ("B1", "B2"):                               # 肩が勝手にゆれる: 上へのぼる。手びょうしが増える
        put(VERS, b, BM[i])
        chords(MEL, b, "x---------------", 62); chords(EP, b, "x---x---x---x---" if i >= 4 else "x-------x-------", 62)
        bass(b, "off"); dr(b, "pop", fill="roll" if last else None)
        if i == 6: RIS.bar(b, "C4:8")
        if last: swell(b, 2)
    elif n in ("サビ1", "サビ2", "最後のサビ"):            # 晴れて体が勝手に動く
        t = 1 if n == "最後のサビ" else 0; j = i % 8
        top = n == "最後のサビ" and i >= 14
        if j % 2 == 0 and not top: (lambda two: [(put(HOOKL, b + q, two[q], t), put(HVOX, b + q, two[q], t)) for q in (0, 1)])((HOOK if i < 8 else HOOKB)[j // 2])
        if top:                                            # 頂上: 芯の形のままホ長調の和音へ飛び、高いドで変イ長調に戻る
            for tr in (HOOKL, HVOX): put(tr, b, ("G#5:0.75! G#5:0.75 G#5:0.75 G#4:0.75! B4:0.5 D#5:0.5", "C6:4!")[i - 14])
        chords(SQC, b, ("..x...x...x...x.", "..x...x...x.x.x.")[i % 2], 66)                              # 裏の和音の刻み
        chords(MEL, b, "x---------------", 62)
        arp(BELL, b, "x.x.x.x.x.x.x.x.", up=i % 2 == 0)
        arp(POP, b, "..x...x...x...x.", up=i % 2 == 1)
        if j in (1, 5): VOX.bar(b, " ".join(tok(x, t) for x in "R:3 D6:0.25 D6:0.25 B5:0.5".split()))   # 句の終わりの合いの手
        bass(b, "walk", i); dr(b, "breath" if j in (4, 5) else "pop2" if i < 8 else "pop16", crash=j in (0, 6), clap=j not in (4, 5))   # 5〜6小節目は息つぎ（緩急）
        if i == 0 and n != "最後のサビ": WSH.bar(b, "C4:2 R:2")
        if i == 0 and n == "最後のサビ": CLAP.bar(b, "G5:1 B4:1 R:1 B4:1")                                  # 無音のあと、衝撃音と一緒に半音上で入る
        if i >= 8 and j % 2 == 0: [put(SNP, b + q, (HOOK)[j // 2][q], t - 12) for q in (0, 1)]                 # 後半は、はじくプラックが1オクターブ下で重なる
    elif n == "間奏" and last:                           # 最後のサビの前: 1小節まるごと無音（息をのむ）
        D.set(b, NO, NO, NO)
    elif n == "間奏":                                    # 鏡の前でキメポーズ: ソロのリードと声のかけらの掛け合い
        put(SOLOL, b, SOLO[i % 8])
        if i in (0, 1): put(SNP, b, HOOK[0][i], -12)                                                                # 間奏の頭にもフックの頭
        if i % 2 == 1: VOX.bar(b, "R:3 G6:0.25 E6:0.25 D6:0.5")
        chords(SQC, b, "..x...x...x...x.", 66); arp(POP, b, "x.x.x.x.x.x.x.x.", up=i % 2 == 0)
        if i % 4 == 0: chords(MEL, b, "x---------------", 62)
        bass(b, "walk", i); dr(b, "pop16" if i >= 8 else "pop2", crash=i % 8 == 0, fill="roll" if last else None)
    elif n == "終わり":                                  # サビの勢いのまま、全員でそろえた一打で終わる
        if i < 6:
            if i % 2 == 0: (lambda two: [put(HOOKL, b + q, two[q], 1) for q in (0, 1)])(HOOK[i // 2])
            chords(SQC, b, "..x...x...x...x.", 67); arp(BELL, b, "x.x.x.x.x.x.x.x.", up=i % 2 == 0); arp(POP, b, "..x...x...x...x.")
            bass(b, "walk", i); dr(b, "pop16", crash=i == 0)
        elif i == 6:                                       # キメ: 和音とキックとベースをそろえる
            chords(SQC, b, "x..x..x...x.x...", 67); D.set(b, "X..X..X...X.X...", "X..X..X...X.X...", NO); D.cym(b, "C2:0.75! C2:0.75! C2:2.5!")
            SUB.bar(b, f"{N(broot(ch))}:0.75! {N(broot(ch))}:0.75! {N(broot(ch))}:1! R:0.5 {N(broot(ch))}:0.5! R:0.5")
            put(HOOKL, b, "D6:0.75! D6:0.75! D6:0.75! D5:0.75! G5:1!", 1)       # 最後のキメも芯の形
        else:                                              # 最後の一打をのばして終わる
            chords(MEL, b, "x---------------", 63); chords(SQC, b, "x...............", 67); D.set(b, "X...............", "X...............", NO); D.cym(b, "C2:4")
            SUB.bar(b, f"{N(broot(ch))}:4"); put(HOOKL, b, "G6:4!", 1)

S.fade_out = 0
S.desc = ("仮: インスト。明るいエレクトロポップ・122・ト長調（最後のサビは変イ長調）・20 の音源（電子の音が中心）。晴れて1日じゅう踊ってしまう。"
          "1小節目からサビで始まり、キックは4つ打ちで単純に、裏のハイハット・2と4拍の手びょうし・ベースの裏打ちで揺らす。最後もサビの勢いのまま、全員でそろえた一打で終わる。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="tight", human=0.2, kick=0.9)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]

# ================= 鳴り方・のばし方・間（2026-12-04 人間「音のなり方伸ばし方が一定なんだよね。ドラム以外が。だから単調に聞こえる。音の流れの緩急もないし間もない」）=================
import re as _re2
def _ev(notes):
    out, t = [], 0.0
    for tk in notes.split():
        m = _re2.match(r"^([^:]+):([0-9.]+)(.*)$", tk); d = float(m[2])
        out.append([t, d, m[1], m[3]]); t += d
    return out
def _str(ev):
    out, t = [], 0.0
    for s0, d, nm, mk in sorted(ev, key=lambda e: e[0]):
        if nm == "R" or d <= 1e-6: continue
        d = max(0.125, round(d * 8) / 8)                                   # 32分の目にそろえる
        if s0 > t + 1e-6:
            gap = round(s0 - t, 4)
            while gap > 4 + 1e-6: out.append("R:4"); gap = round(gap - 4, 4)
            out.append(f"R:{gap:g}")
        out.append(f"{nm}:{d:g}{mk}"); t = s0 + d
    return " ".join(out) if out else "R:4"
B_ = 4.0
def scene_at(t): return S.scene_of(min(int(t // B_), S.nb - 1))
def phrase_melody(ev):
    """旋律: 跳ねる短い音は短く切り、のばす音・句の終わりはそのまま。同じ音の連打は「タッ・タッ・ターン」"""
    notes = [e for e in ev if e[2] != "R"]
    for k, e in enumerate(notes):
        nxt = notes[k + 1] if k + 1 < len(notes) else None
        gap_after = (nxt[0] - (e[0] + e[1])) if nxt else 9
        if e[1] >= 1 or gap_after > 0.01: continue                      # のばす音・休みの前は、のばしきる
        same_next = nxt and nxt[2] == e[2]
        off = (e[0] % 1) > 0.01
        f = 0.45 if same_next else (0.55 if off else 0.85)
        e[1] = round(e[1] * f, 4)
        if off and "!" not in e[3] and "," not in e[3]: e[3] += ","
    return ev
def phrase_stab(ev):
    """和音の刻み: 4小節ひと回りで、短い刻み → 短い刻み → のばしてつなぐ → 1つだけ長くのばして残りは休む（間）"""
    out, seen = [], set()
    for e in ev:
        if e[2] == "R": continue
        bar = int(e[0] // B_); mode = bar % 4
        if mode == 2: e[1] = 0.6
        elif mode == 3:
            if bar in seen: continue
            seen.add(bar); e[1] = 2.5
        out.append(e)
    return out
def phrase_pad(ev):
    for e in ev:
        if e[2] != "R" and int(e[0] // B_) % 4 == 3 and e[1] >= 4: e[1] = 2.5         # 4小節ごとに息つぎ
    return ev
def phrase_ep(ev):
    for e in ev:
        if e[2] != "R" and (e[0] % 1) < 0.01 and e[1] <= 0.25: e[1] = 1.5                # 拍の頭の和音は響かせる
    return ev
def holes(ev, keep_melody):
    """間: サビの各8小節の最後の小節は、2拍目の裏から主役以外を止める（主役のすべりこみだけが聞こえる）。Aの8小節ごとの最後の拍も止める"""
    out = []
    for e in ev:
        if e[2] == "R": continue
        try: n_, i_, L_, k_ = scene_at(e[0])
        except Exception: out.append(e); continue
        bar0 = S.bar_beat(int(e[0] // B_)) if hasattr(S, "bar_beat") else int(e[0] // B_) * B_
        pos = e[0] - int(e[0] // B_) * B_
        if n_ in ("サビ1", "サビ2", "最後のサビ") and i_ % 8 == 7 and not keep_melody:
            if pos >= 1.5: continue
            e[1] = min(e[1], 1.5 - pos)
        if n_ in ("A1", "A2") and i_ % 8 == 7 and not keep_melody:
            if pos >= 3: continue
            e[1] = min(e[1], 3 - pos)
        out.append(e)
    return out
MELO = ("フック", "はずむ A", "ソロ")
for p_ in _js["parts"]:
    nt = p_.get("notes", ""); role = p_.get("role", "")
    if nt.startswith("g:") or p_.get("instrument") in ("crash",): continue
    ev = _ev(nt); mel_ = any(k in role for k in MELO)
    if mel_: ev = phrase_melody(ev)
    elif "和音の刻み" in role: ev = phrase_stab(ev)
    elif "やわらかい和音" in role: ev = phrase_pad(ev)
    elif "電子ピアノ" in role: ev = phrase_ep(ev)
    if "効果音" not in role: ev = holes(ev, mel_)
    p_["notes"] = _str(ev)
# ドラムも、サビの各8小節の最後の小節の4拍目は止める（キックも）
for p_ in _js["parts"]:
    nt = p_.get("notes", "")
    if not nt.startswith("g:"): continue
    g = list(nt[2:])
    for b_ in range(S.nb):
        n_, i_, L_, k_ = S.scene_of(b_)
        if n_ in ("サビ1", "サビ2", "最後のサビ") and i_ % 8 == 7:
            for c in range(b_ * 16 + 12, b_ * 16 + 16):
                if c < len(g): g[c] = "."
    p_["notes"] = "g:" + "".join(g)
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
