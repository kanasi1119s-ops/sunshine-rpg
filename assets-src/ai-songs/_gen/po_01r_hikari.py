# PO 01（作り直し）「この先は光」（仮）Beyond Is Light — インスト。壮大なエレクトロポップ。124・ニ長調 → ホ長調。134小節・約4分20秒（最後はだんだん遅く）。
# 2026-12-04 人間「１回最初から作り直そう。」「下書きのままの始まり方は良い始まり方だった。」
#   「バスドラはドンドンって感じのポップ系がいいな。壮大に。新しい扉が開くような曲に」
#   それまでの指摘（ぜんぶ晴れのせい v1〜v9）: 型にハマらないけどまとまった、印象に残る旋律／音の鳴り方・のばし方が一定で単調／緩急と間がない／
#   ドラムのテンポに音を合わせなくてもいい。→ 鳴り方（短く切る・のばしきる・遅れてふくらむ・強く・弱く）は書くときに1音ずつ決める。
#   和音は場面によってドラムと別の割り方（4拍に3つ）、旋律は3連や食いでドラムの目から浮かせる。止まる所・息つぎで間を作る。
# 物語: 鍵をにぎって、知らない場所への入口の前に立つ。ためらい、一歩ふみ出し、光があふれて、向こう側へ。こわくなってひとりごと。
#   それでも走り出すと世界が広がり、ふりかえって、もう一度光の中へ。最後は新しい朝、手の中にはじめの小さな音だけが残る。
# 始まり方（下書きのままと同じ考え方・音は別）: 小さな3音のかたまり（ガラスのベル）だけ → 電子ピアノ → ベースとキック → 6小節目で全員が開く。
# 形: くじ（form_dice.py --skeleton 1204 260 124 --min-chorus 2）。終わり＝テンポを落として、楽器が1つずつ抜けて小さな3音だけ残る。
# 旋律の芯（くじ）: 7度跳び下りてから、階段で2つ戻る（ラ → シ・ド#・レ）。崩し: 芯をさかさま（7度跳び上がって階段で下りる）
#   ・裏から入って和音の外の音（4度・9度）をのばしてから解く・6度以上跳び上がってのばす。いちばん高い音（ファ#6）は場面ごとに1回まで。
# この曲だけのもの: 芯の3音（ラ・シ・ド#）がガラスのベルの合図になり、曲のはじめと終わりに同じ形で鳴る。
# 似た曲との区別: ぜんぶ晴れのせい（122・ト長調・裏打ちのオクターブのベース・4つ打ち一本）とは、調・和音・ベースの型（3・3・2）・
#   旋律の芯・始まり方・終わり方を変える。カーテンのない朝（シティポップ×ファンク）とは、ジャンル・大きさ・音色が別。
# 20 の音源: 電子ドラム（crocell-punch・キックに木と皮の「ドン」を重ねる）・夢のシンセ（主役）・声のクワイア・ふくらむスーパーソウ・シンセブラス
#   ・きらめくパッド・ガラスのベル（合図）・ティンの電子ピアノ・サブベース・FM ベース・インパクト・ライザー・逆回しのふくらみ・逆回しのシンバル
#   ・場面の変わり目のシュッ・天使のベル・ドロップのプラック・しゃべるプラック・のこぎり波のプラック・女声の「アー」。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("94", "hikari", "この先は光（仮）", "Beyond Is Light", 124, 4, "D", "major", "壮大なエレクトロポップ（インスト）")
S.kit = "electro"; S.flags = S.flags + " --space hall --space-wet 0.14"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(c) if k == 0 else NAMES[(PCX[c] + n) % 12] for k, c in enumerate(ch.split("/")))

HK = ["Dmaj9", "F#m7", "Gmaj9", "Bbmaj7#11", "Dmaj9/A", "Bm9", "Em11", "A7sus4"]           # フックの和音（Ⅲm と ♭Ⅵ で、ありがちな進行から外す）
HKE = [tp(c, 2) for c in HK]
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("鍵をにぎる", 12, "intro", HK + ["Dmaj9", "Gmaj9", "Bbmaj7#11", "A7sus4"])
scene("ためらい", 6, "verse", ["Bm9", "Gmaj9", "Dmaj9/F#", "Em11", "Gmaj9", "A7sus4"])
scene("一歩", 8, "verse", ["Dmaj9", "A/C#", "Bm9", "F#m7", "Gmaj9", "Dmaj9/F#", "Em11", "A7sus4"])
scene("ひらきはじめる", 12, "chorus", ["Gmaj9", "Bm7", "Dmaj9/F#", "Em9", "A7sus4", "Gmaj9", "Bm7", "Bbmaj7#11", "Cadd9", "A7sus4", "Dmaj9", "Dmaj9"])
scene("光があふれる", 8, "chorus", ["Dmaj9", "F#m7", "Gmaj9", "Bbmaj7#11"] * 2)
scene("向こう側", 8, "drop", HK)
scene("ひとりごと", 10, "bridge", ["Bm9", "Bm9", "Gmaj9", "Gmaj9", "Em11", "F#m7", "Gmaj9", "A7sus4", "Bbmaj7#11", "A7sus4"])
scene("合言葉", 12, "drop", HK + ["Gmaj9", "Bbmaj7#11", "Dmaj9/A", "A7sus4"])
scene("走り出す", 8, "verse", ["Dmaj9", "Bm9", "Gmaj9", "Em11", "Dmaj9", "Bm9", "Bbmaj7#11", "B7sus4"])
scene("世界が広がる", 16, "chorus", HKE * 2)
scene("ふりかえる", 10, "bridge", ["C#m9", "Amaj9", "F#m11", "B7sus4", "G#m7", "C#m9", "Amaj9", "Cmaj7#11", "F#m11", "B7sus4"])
scene("もう一度、光", 10, "chorus", HKE + ["Cmaj7#11", "B7sus4"])
scene("新しい朝", 14, "outro", ["Emaj9", "G#m7", "Amaj9", "Cmaj7#11"] * 3 + ["Emaj9", "Emaj9"])
_E = S.sc("新しい朝")[0]
S.tempo = [{"bar": _E + 8 + 1 + k, "bpm": v} for k, v in enumerate((120, 114, 106, 96, 84, 72))]
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（自作。記号: ! 強く ,弱く ' 短く切る _ つなぐ < 遅れてふくらむ）=================
# フック（8小節）: 芯「ラ → 7度下のシ → ド# → レ」を句のはじめに何度も戻す。裏から入る、9度・4度をのばす、6度跳んでのばす、
#   芯をさかさま（レ → 7度上のド → シ♭ → ラ）、2つの短い同じ音のしゃっくり、最後は休みで息をのむ。
HOOK = ["R:0.5 A5:1.5! B4:0.5' C#5:0.5' D5:1_",
        "R:0.5 B5:2!< A5:0.5 F#5:1",
        "R:0.5 F#6:1! G5:0.5' A5:0.5' B5:1.5",
        "R:1 D5:0.5' C6:1! Bb5:0.5 A5:1",
        "R:0.5 A5:1.5! B4:0.5' C#5:0.5' D5:1_",
        "D5:0.25' D5:0.25' R:0.5 F#5:0.5 A5:0.5 C#6:2!",
        "A5:0.75 G5:0.25 E5:1 R:0.5 B5:0.5 A5:1",
        "G5:1.5! F#5:0.5 E5:1 R:1"]
HOOK_END = "G5:1.5! F#5:0.5 E5:2_"                                                 # サビ: 休みから入って、最後をのばす
# ひらきはじめる（半分の速さに感じるサビ）: 5小節の句 ×2 ＋ のばし。芯を大きく引きのばす
HALF = ["R:1 D5:1 A5:2!<", "B4:2 C#5:1' D5:1", "R:0.5 E5:1.5 F#5:2_", "R:1 A5:1 B5:2!", "A5:2 F#5:1, E5:1,",
        "R:1 D5:1 A5:2!<", "B4:2 C#5:1' D5:1", "R:0.5 D5:0.5' C6:3!<", "Bb5:2 A5:1 G5:1", "D5:2 E5:2_", "F#5:4<", "R:4"]
# 光があふれる: 1小節の短い句をたたみかける（芯を半拍ずつに縮めて、高さを上げていく）
RUSH = ["A5:0.5! B4:0.25' C#5:0.25' D5:0.5 R:0.5 A5:0.5! B4:0.25' C#5:0.25' D5:1",
        "C#6:0.5! D5:0.25' E5:0.25' F#5:0.5 R:0.5 C#6:0.5! D5:0.25' E5:0.25' F#5:1",
        "D6:0.5! E5:0.25' F#5:0.25' G5:0.5 R:0.5 D6:0.5! E5:0.25' F#5:0.25' G5:0.5 A5:0.5",
        "R:0.5 F6:1.5!< D6:0.5 C6:0.5 A5:1",
        "A5:0.5! B4:0.25' C#5:0.25' D5:0.5 R:0.5 A5:0.5! B4:0.25' C#5:0.25' D5:0.5 F#5:0.5",
        "C#6:0.5! D5:0.25' E5:0.25' F#5:0.5 R:0.5 C#6:0.5! D5:0.25' E5:0.25' F#5:1",
        "D6:0.5! E5:0.25' F#5:0.25' G5:0.5 R:0.5 D6:0.5! E5:0.25' F#5:0.25' G5:0.5 A5:0.5",
        "R:0.5 F6:1.5!< E6:1 C#6:0.5 A5:0.5"]
# ためらい: 小節のまん中から入る、弱く低く
TAME = ["R:2 F#4:0.5, A4:0.5 C#5:1_", "B4:2 R:0.5 D5:0.5, A4:1", "R:2 A4:0.5, C#5:0.5 E5:1_", "D5:1.5 B4:0.5 R:2",
        "R:2 B4:0.5, D5:0.5 F#5:0.75 A5:0.25", "G5:3< R:1"]
# 一歩: 高い音から下りてくる。3・3・2 の弾み
IPPO = ["A5:0.75! F#5:0.75' E5:0.5 D5:1 R:1", "E5:0.75 C#5:0.75' A4:0.5 R:2", "D6:0.75! C#6:0.75' A5:0.5 F#5:1.5 R:0.5",
        "E5:0.75 C#5:0.75' A4:0.5 R:0.5 B4:0.25 C#5:0.25 E5:1", "F#6:0.75! D6:0.75' B5:0.5 A5:1 R:1", "A5:0.75 F#5:0.75' E5:0.5 R:2",
        "G5:0.75! F#5:0.75' E5:0.5 B4:1.5 R:0.5", "R:1 A4:0.25 B4:0.25 C#5:0.5 E5:1< D5:1"]
# ひとりごと: 早口の16分。句は1拍早く食って入る
TALK = ["R:3 F#5:0.25 F#5:0.25 D5:0.25 F#5:0.25",
        "A5:0.5 F#5:0.25' F#5:0.25' E5:0.25 D5:0.25 B4:0.5 R:1 D5:0.25 E5:0.25 F#5:0.25 A5:0.25",
        "B5:1! A5:0.25 G5:0.25 F#5:0.25 D5:0.25 R:1 G5:0.25 G5:0.25 F#5:0.25 G5:0.25",
        "B5:0.5 G5:0.25' G5:0.25' F#5:0.25 E5:0.25 D5:0.5 R:2",
        "R:3 E5:0.25 G5:0.25 B5:0.25 D6:0.25",
        "C#6:1.5! A5:0.25 F#5:0.25 R:1 A5:0.25 A5:0.25 B5:0.25 A5:0.25",
        "G5:0.5 F#5:0.25 E5:0.25 D5:0.5 B4:0.5 R:1 D5:0.25 E5:0.25 G5:0.25 A5:0.25",
        "E5:2!< R:1 F5:0.25 F5:0.25 G5:0.25 A5:0.25",
        "D6:1! C6:0.25 Bb5:0.25 A5:0.25 F5:0.25 D5:1 R:1", "R:4"]
# 走り出す: 倍の速さに感じる A。16分で食って入る
RUN = ["R:0.75 A5:0.25 B4:0.25' C#5:0.25' D5:0.5 R:0.25 F#5:0.25 A5:0.5 F#5:0.25 E5:0.25 D5:0.5",
       "R:0.75 B5:0.25 C#5:0.25' D5:0.25' F#5:0.5 R:0.25 A5:0.25 C#6:0.5 B5:0.25 A5:0.25 F#5:0.5",
       "R:0.75 F#6:0.25 G5:0.25' A5:0.25' B5:0.5 R:0.25 D6:0.25 F#6:0.5 E6:0.25 D6:0.25 B5:0.5",
       "G5:1! R:0.5 E5:0.25 F#5:0.25 G5:0.5 A5:0.5 B5:1",
       "R:0.75 A5:0.25 B4:0.25' C#5:0.25' D5:0.5 R:0.25 F#5:0.25 A5:0.5 F#5:0.25 E5:0.25 D5:0.5",
       "R:0.75 B5:0.25 C#5:0.25' D5:0.25' F#5:0.5 R:0.25 A5:0.25 C#6:0.5 B5:0.25 A5:0.25 F#5:0.5",
       "R:0.75 C6:0.25 D5:0.25' E5:0.25' F5:0.5 R:0.25 A5:0.25 C6:0.5 D6:0.5 F6:0.5",
       "E6:2!< R:2"]
# ふりかえる: 同じ音を3回打ってから大きく跳ぶ（ホ長調）
BACK = ["E5:0.5 E5:0.5' E5:0.5' C#6:1.5!< R:1", "B5:1 G#5:0.5 E5:0.5 C#5:2_", "A4:0.5 A4:0.5' A4:0.5' F#5:1.5! R:1", "E5:2 F#5:1 B4:1",
        "D#5:0.5 D#5:0.5' D#5:0.5' B5:1.5!< R:1", "G#5:1 E5:0.5 C#5:0.5 D#5:2", "C#5:0.5 C#5:0.5' C#5:0.5' A5:1.5! R:1",
        "G5:0.5 G5:0.5' G5:0.5' F#6:2.5!<", "E6:1 C#6:0.5 A5:0.5 F#5:2", "R:4"]
AGAIN_END = ["R:0.5 B4:0.5' A5:3!<", "G#5:1 F#5:1 E5:2_"]                          # もう一度、光の最後: 芯をさかさまにしてのばす


def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s, t=0, oct_=0):
    assert abs(beats(s) - 4) < 1e-6, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t + 12 * oct_) for x in s.split()))
def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())


# ================= 音色（20 の音源）=================
DREAM = S.track("主役（夢のシンセ）", "lead", patch="kfbDreamLead", volume=0.078, pan=0.0, reverb=0.25, fx=[LP(6200), DL(0.75, 0.14, 0.24)])
CHOIR = S.track("声のクワイア（主役に重ねる）", "lead", patch="kfbVowelChoir", volume=0.04, pan=0.0, reverb=0.4, fx=[LP(5200)])
SAW = [S.track(f"ふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.025, pan=(-0.4, 0.4, 0.0)[i], reverb=0.35, duck=0.35, fx=[LP(5500)]) for i in range(3)]
BRS = [S.track(f"シンセブラス{i + 1}", "keys", patch="kfbSynthBrass", volume=0.024, pan=(-0.2, 0.2, 0.0)[i], reverb=0.3, fx=[LP(5000)]) for i in range(3)]
SHIM = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.02, pan=(-0.3, 0.3, 0.0)[i], reverb=0.45, fx=[LP(6000)]) for i in range(3)]
GLASS = S.track("ガラスのベル（合図の3音）", "keys", patch="kfbOdinGlassybell", volume=0.062, pan=0.15, reverb=0.35, fx=[LP(5200), DL(0.75, 0.22, 0.3)])
TINE = [S.track(f"ティンの電子ピアノ{i + 1}", "keys", patch="kfbDxTineEp", volume=0.03, pan=(-0.15, -0.05, 0.05, 0.15)[i], reverb=0.25, fx=[LP(5500)]) for i in range(4)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.054, pan=0, duck=0.3)
FMB = S.track("FM ベース（3・3・2）", "bass", patch="kfbFmBass", volume=0.045, pan=0, duck=0.2, fx=[LP(2200)])
IMP = S.track("インパクト（ドン）", "impactHit", volume=0.055, pan=0.0, reverb=0.4)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.034, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
CYM = S.track("シンバルの効果音（逆回し）", "guitar", patch="cymbalFx", volume=0.045, pan=0, modulate=False)
WSH = S.track("効果音（場面の変わり目のシュッ）", "guitar", patch="kfbTransitionFx2", volume=0.03, pan=0, reverb=0.3, modulate=False)
ANG = S.track("天使のベル（分散和音）", "keys", patch="kfbOdinEtherealBells", volume=0.02, pan=-0.3, reverb=0.4, fx=[LP(5500), DL(0.75, 0.18, 0.25)])
DROPP = S.track("ドロップのプラック", "keys", patch="kfbDropPluck", volume=0.032, pan=0.3, reverb=0.2, fx=[LP(6500), DL(0.5, 0.12, 0.2)])
TALKP = S.track("しゃべるプラック（ひとりごと）", "keys", patch="kfbTalkPluck", volume=0.06, pan=0.05, reverb=0.2, fx=[LP(6500), DL(0.75, 0.12, 0.2)])
SAWP = S.track("のこぎり波のプラック（一歩・走る）", "keys", patch="kfbOdinSawPluck", volume=0.047, pan=0.0, reverb=0.22, fx=[LP(6200), DL(0.75, 0.12, 0.22)])
AAH = [S.track(f"女声のアー{i + 1}", "pad", patch="kfbOdinFemaleAah", volume=0.022, pan=(-0.25, 0.25)[i], reverb=0.45, fx=[LP(5500)]) for i in range(2)]


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def held(trs, b, c, s):
    """和音をのばす（記号つき）。s は 1音の長さの並び（例 "R:1 ?:3<"）。? が和音の音になる"""
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def three4(trs, b, c, acc=True):
    """4拍に3つ（ドラムと別の割り方）"""
    held(trs, b, c, "?:1.25! R:0.0833 ?:1.25 R:0.0833 ?:1.3334" if acc else "?:1.25, R:0.0833 ?:1.25, R:0.0833 ?:1.3334,")
CHOP = ("X.xx.x.xX.xx.x.x", "X.x.xx.xX.x.xx.x")                                   # 2026-12-04 人間「音の連打とか刻みも欲しいな」
def chop(trs, b, k=0, c=66): chords(trs, b, CHOP[k % 2], c)                                   # 和音の16分の刻み
def tap(tr, b, pat="x.xxx.xxx.xxx.xx", c=79):                                                 # 同じ音の連打（和音のいちばん上の音）
    top = sorted(voice(S.chords[b], c, 4))[-1]; tr.bar(b, grid(pat, lambda i: top))
def dadada(trs, b, c=64): held(trs, b, c, "R:2 ?:0.25! ?:0.25' ?:0.25' ?:0.25' ?:1!")          # ブラスの連打「ダダダダン」
def broot(ch, lo=26):
    if "/" in ch: pc = PCX[ch.split("/")[1]]; return lo + ((pc - lo) % 12)
    return low_root(ch, lo)


def cell(b, soft_=False):
    """合図の3音（芯のかけら）。ラ → シ → ド# の形を、いまの和音の音で"""
    ch = S.chords[b]; v = sorted(voice(ch, 76, 4)); top = v[-1]; lo = v[0] + 12 if v[0] + 12 < top else v[0]; mid = v[1] + 12 if v[1] + 12 < top else v[1]
    if "Bb" in ch: top, lo, mid = midi("A5"), midi("C5"), midi("D5")
    m = "," if soft_ else ""
    GLASS.bar(b, f"{N(top)}:0.25{m} R:0.5 {N(lo)}:0.25' {N(mid)}:0.25 R:0.75 {N(top)}:0.25{m} R:0.5 {N(lo)}:0.25' {N(mid)}:0.5_ R:0.5")


def bass(b, kind):
    ch = S.chords[b]; r = broot(ch)
    if kind == "hold": SUB.bar(b, f"{N(r)}:4"); return
    if kind == "half": SUB.bar(b, f"{N(r)}:2.5 R:0.5 {N(r)}:1"); FMB.bar(b, f"{N(r + 12)}:0.75, R:2.25 {N(r + 12)}:0.5' {N(r + 19)}:0.5"); return
    if kind == "332":                                                                           # 3・3・2（ドン・ドン・ドンのキックとずれて揺れる）
        SUB.bar(b, f"{N(r)}:0.75! {N(r)}:0.75 {N(r)}:0.5 {N(r)}:0.75! {N(r)}:0.75 {N(r)}:0.5")
        FMB.bar(b, f"{N(r + 12)}:0.5' R:0.25 {N(r + 12)}:0.5' R:0.25 {N(r + 19)}:0.25' R:0.25 {N(r + 12)}:0.5' R:0.25 {N(r + 24)}:0.25' R:0.5 {N(r + 22 if '7' in ch and 'maj' not in ch else r + 19)}:0.25' R:0.25"); return
    if kind == "drive":
        SUB.bar(b, f"{N(r)}:1! {N(r)}:1 {N(r)}:1! {N(r)}:1")
        FMB.bar(b, f"R:0.5 {N(r + 12)}:0.25' R:0.25 R:0.5 {N(r + 12)}:0.25' {N(r + 19)}:0.25' R:0.5 {N(r + 12)}:0.25' R:0.25 R:0.25 {N(r + 12)}:0.25' {N(r + 24)}:0.5'"); return


def angel(b, up=True, pat="x.x.x.x.x.x.x.x."):
    v = sorted(voice(S.chords[b], 84, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); ANG.bar(b, grid(pat, lambda i: next(it)))


# ================= ドラム（ポップの「ドン・ドン」。キックに木と皮の「ドン」を重ねる）=================
FOUR = "X...X...X...X..."
DR = {"four": (FOUR, "....X.......X...", "..x...x...x...x."),
      "big": (FOUR, "....X.......X...", "x.O.x.O.x.O.x.O."),
      "big16": (FOUR, "....X.......X..x", "xxOxxxOxxxOxxxOx"),
      "two": ("X.......X.......", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "half": ("X.........X.....", "........X.......", "x...x...x...x..."),
      "run": (FOUR, "..X...X...X...X.", "x.x.x.x.x.x.x.x."),
      "kick": (FOUR, NO, NO), "doon": ("X.......X.......", NO, NO)}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    elif fill == "toms": s = s[:8] + "........"; h = h[:8] + "........"; D.tom(b, "C4:0.25! A3:0.25 A3:0.25 F3:0.25 F3:0.25! D3:0.25 D3:0.5", 2.0)
    elif fill == "stop3": k, s, h = k[:8] + "........", s[:8] + "........", h[:8] + "........"        # 3拍目から止める（間）
    elif fill == "last": k, s, h = k[:12] + "....", s[:12] + "....", h[:12] + "...."                    # 4拍目だけ止める
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")
def impact(b, off=0.0, note="C2"): IMP.bar(b, f"{note}:4", off)


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "鍵をにぎる":
        if i < 8:                                     # 2026-12-04 人間「最初からいっきに盛り上がるようにしよう」: 1拍目から全員でフック
            put(DREAM, b, HOOK[i]); put(CHOIR, b, soft(HOOK[i]), oct_=-1); put(DROPP, b, HOOK[i], oct_=-1) if i >= 4 else None
            if i % 4 < 2: held(SAW, b, 66, "?:4" if i not in (1, 5) else "R:0.5 ?:3.5<")
            else: chop(SAW, b, i)                                                                   # 3・4小節目は和音を16分で刻む
            if i % 4 == 3: dadada(BRS, b)
            else: held(BRS, b, 64, ("?:0.75! R:0.75 ?:0.5' R:2", "R:1.5 ?:0.5' R:0.5 ?:1.5!")[i % 2])
            if i >= 4: tap(TALKP, b, ("x.xxx.xxx.xxx.xx", "xxx.xxx.xxx.x.x.")[i % 2])             # 後半は同じ音の連打がフックの下で走る
            angel(b, up=i % 2 == 0); bass(b, "332"); cell(b, True)
            dr(b, "big16" if i >= 4 else "big", crash=i in (0, 4))
            if i == 0: impact(b)
            # 2026-12-04 人間「音の数で最初インパクト作って」: 最初の4小節は、使える音を全部重ねる
            if i < 4:
                held(AAH, b, 64, "?:4"); held(SHIM, b, 70, "?:4")
                chords(TINE, b, ("X.....x...x.....", "x.....x...x...x.")[i % 2], 60)
                if i == 0:                             # 1拍目の一撃: 和音の音を全部の楽器でいっせいに（主役は半拍あとから入る）
                    v = sorted(voice(S.chords[b], 72, 4))
                    for tr_, m_ in ((SAWP, v[-1] + 12), (TALKP, v[-1]), (GLASS, v[-1] + 12), (DROPP, v[0] + 12)):
                        tr_.bar(b, f"{N(m_)}:0.5!")
                    WSH.bar(b, "C4:1 R:3")
                else:
                    put(SAWP, b, HOOK[i], oct_=-1) if i % 2 == 1 else None    # 答えるように1オクターブ下で重なる
        else:                                         # フックのあと: 合図の3音がドラムの上に残り、和音は4拍に3つ。最後の拍で止まる
            cell(b); three4(SAW, b, 66, i % 2 == 0); bass(b, "drive")
            dr(b, "big", fill="stop3" if last else None, crash=i == 8)
            if i == 10: RIS.bar(b, "C4:4")
            if last: REV.bar(b, "R:2 C4:2")
    elif n == "ためらい":                               # 引く: ドラムなし。弱い旋律、パッドは遅れてふくらむ、電子ピアノはまばら
        put(DREAM, b, TAME[i], oct_=0)
        held(SHIM, b, 64, ("R:0.5 ?:3.5<", "?:3 R:1", "R:1 ?:3<", "?:2 R:2", "R:0.75 ?:3.25<", "?:4")[i])
        chords(TINE, b, ("x...............", "........x.......")[i % 2], 60); SUB.bar(b, f"{N(broot(ch))}:3 R:1")
        if i in (2, 4): cell(b, True)
        if last: REV.bar(b, "R:2 C4:2")
    elif n == "一歩":                                   # 一歩ふみ出す: 高い所から下りる旋律、3・3・2 のベース、キックは1と3
        put(SAWP, b, IPPO[i])
        chords(TINE, b, ("x..x..x.........", "x..x..x...x.....")[i % 2], 62); bass(b, "332")
        dr(b, "two", fill="roll" if last else None, crash=i == 0)
        if i % 4 == 0: held(SHIM, b, 66, "R:0.5 ?:3.5<")
        if i == 4: RIS.bar(b, "C4:16")
    elif n == "ひらきはじめる":                         # 半分の速さに感じるサビ: のばす旋律、ブラスの一打、天使のベルは走る
        put(DREAM, b, HALF[i]); put(CHOIR, b, soft(HALF[i]), oct_=-1)
        if i < 11: held(AAH, b, 64, "?:4" if i % 5 else "R:0.5 ?:3.5<")
        if i < 11:
            held(SAW, b, 66, "?:4" if i % 5 != 0 else "R:1 ?:3<")
            if i % 5 in (0, 3): held(BRS, b, 62, "?:1.5! R:2.5")
            angel(b, up=i % 2 == 0, pat="x...x.x.x.xxxxxx")                                    # はじめはゆっくり、だんだん走る
            bass(b, "half"); dr(b, "half", crash=i in (0, 5), fill="roll" if i == 10 else None)
        else:                                                                                       # 息つぎ: キックだけ、パッドの残り
            held(SHIM, b, 66, "?:4"); dr(b, "doon"); SUB.bar(b, f"{N(broot(ch))}:2 R:2"); CYM.bar(b, "R:2 C4:2")
        if i == 0: impact(b)
    elif n == "光があふれる":                           # 光があふれる: 短い句のたたみかけ。和音は4拍に3つ
        put(DREAM, b, RUSH[i]); put(CHOIR, b, soft(RUSH[i]), oct_=-1)
        three4(SAW, b, 66, i % 2 == 0); bass(b, "drive"); angel(b, up=i % 2 == 1)
        if i % 4 == 3: held(BRS, b, 62, "R:0.5 ?:1.5! R:2")
        dr(b, "big16" if i >= 4 else "big", crash=i in (0, 4), fill="toms" if last else None)
        if i == 0: impact(b); WSH.bar(b, "C4:2 R:2")
        if last: CYM.bar(b, "R:2 C4:2")
    elif n == "向こう側":                               # ドロップ: 旋律は1オクターブ上のクワイアとプラック、ブラスは裏、和音は4拍に3つ
        put(DREAM, b, HOOK[i] if i != 7 else HOOK_END); put(CHOIR, b, soft(HOOK[i] if i != 7 else HOOK_END), oct_=-1)   # クワイアは1オクターブ下で弱く（同じ高さで重ねると点が下がる）
        put(DROPP, b, HOOK[i] if i != 7 else HOOK_END, oct_=-1)
        three4(SAW, b, 66, True); held(BRS, b, 64, ("?:0.75! R:0.75 ?:0.5' R:2", "R:1.5 ?:0.5' R:0.5 ?:1.5!")[i % 2])
        bass(b, "drive"); dr(b, "big16", crash=i in (0, 4), fill="stop3" if last else None)
        if i == 0: impact(b); WSH.bar(b, "C4:2 R:2")
    elif n == "ひとりごと":                             # こわくなって早口のひとりごと。ハーフのドラム、ベースはのばす
        put(TALKP, b, TALK[i])
        if not last:
            held(SHIM, b, 62, ("?:4", "?:3 R:1", "R:1 ?:3<", "?:4", "R:0.5 ?:3.5<", "?:2 R:2", "?:4", "?:3 R:1", "R:1 ?:3<")[i])
            chords(TINE, b, "x.......x.......", 60) if i % 2 == 0 else None
            bass(b, "half"); dr(b, "half" if i >= 2 else "doon")
            if i == 6: RIS.bar(b, "C4:16")
        else:                                                                                       # 間: 全員止まって、逆回しだけがふくらむ
            REV.bar(b, "R:1 C4:3"); CYM.bar(b, "R:2 C4:2")
    elif n == "合言葉":                                 # 歌のないフック。主役がフックを全部、後半4小節は高く答える
        j = i % 8
        if i < 8: put(DREAM, b, HOOK[j]); put(CHOIR, b, soft(HOOK[j]), oct_=-1)
        else: put(DREAM, b, (HOOK[2], HOOK[3], "R:0.5 A5:1.5! B4:0.5' C#5:0.5' D5:1_", "R:0.5 E6:2!< C#6:0.5 A5:1")[i - 8]); put(CHOIR, b, soft(HOOK[(2, 3, 0, 7)[i - 8]]), oct_=-1)
        if i >= 8 or j % 4 == 2: chop(SAW, b, i)
        else: held(SAW, b, 66, "?:4" if j not in (1, 5) else "R:0.5 ?:3.5<")
        angel(b, up=i % 2 == 0)
        if j in (0, 2, 4, 6): held(BRS, b, 64, "?:0.75! R:0.75 ?:0.5' R:2")
        if j in (3, 7): dadada(BRS, b)
        if i >= 8: tap(TALKP, b)
        if i >= 4: put(DROPP, b, HOOK[j] if i < 8 else HOOK[(2, 3, 0, 7)[i - 8]], oct_=-1)
        bass(b, "332" if i < 8 else "drive"); dr(b, "big" if i < 8 else "big16", crash=i in (0, 8), fill="roll" if last else None)
        if i == 0: impact(b)
        if i == 10: RIS.bar(b, "C4:8")
    elif n == "走り出す":                               # それでも走り出す: 倍の速さに感じるドラム、16分の旋律
        put(SAWP, b, RUN[i]); chords(TINE, b, "x..x..x...x..x..", 62)
        if not last: bass(b, "drive"); dr(b, "run", crash=i == 0)
        else: held(SAW, b, 66, "?:2! R:2"); dr(b, "four", fill="stop3"); SUB.bar(b, f"{N(broot(ch))}:2 R:2"); REV.bar(b, "R:2 C4:2")   # 3拍目から止まる
        if i == 4: RIS.bar(b, "C4:12")
    elif n == "世界が広がる":                           # 世界が広がる（ホ長調）。後半はクワイアとブラスが重なって大きく
        j = i % 8; second = i >= 8
        s = HOOK[j] if j != 7 else HOOK_END
        put(DREAM, b, s, 2); put(CHOIR, b, soft(s), 2, oct_=-1)
        if second: put(DROPP, b, s, 2, oct_=-1)
        if second and j % 2 == 1: chop(SAW, b, i)
        else: held(SAW, b, 66, "?:4" if j not in (1, 5) else "R:0.5 ?:3.5<")
        if second and j not in (5, 7): tap(TALKP, b, ("x.xxx.xxx.xxx.xx", "xxx.xxx.xxx.x.x.")[i % 2])
        if j == 3 and not (j in (4, 5) and not second): dadada(BRS, b)
        elif j in (0, 2, 4, 6) or second: held(BRS, b, 64, ("?:0.75! R:0.75 ?:0.5' R:2", "R:1.5 ?:0.5' R:0.5 ?:1.5!")[i % 2])
        if second: held(AAH, b, 64, "?:4")
        angel(b, up=i % 2 == 0)
        if j in (4, 5) and not second: bass(b, "half"); dr(b, "doon")                              # 5〜6小節目は息つぎ（キックだけ）
        else: bass(b, "332" if not second else "drive"); dr(b, "big16" if second else "big", crash=j in (0, 6), fill="last" if j == 7 else None)
        if i in (0, 8): impact(b, note="D2" if second else "C2")
        if i == 0: WSH.bar(b, "C4:2 R:2")
    elif n == "ふりかえる":                             # ふりかえる: 別の和音。女声のアーと主役、同じ音を打ってから跳ぶ
        put(DREAM, b, BACK[i])
        if not last:
            held(AAH, b, 62, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<"); held(SHIM, b, 66, "?:4")
            chords(TINE, b, ("x.....x.....x...", "x.......x.......")[i % 2], 62)
            bass(b, "half"); dr(b, "two" if i >= 4 else "half", crash=i in (0, 4))
            if i == 7: RIS.bar(b, "C4:8")
        else:                                                                                       # 間: 女声のアーだけ残って、ひと息
            held(AAH, b, 64, "?:2.5 R:1.5"); CYM.bar(b, "R:2 C4:2")
    elif n == "もう一度、光":                           # もう一度、光の中へ。いちばん大きい
        s = HOOK[i] if i < 8 else AGAIN_END[i - 8]; t = 2 if i < 8 else 0
        put(DREAM, b, s, t); put(CHOIR, b, soft(s), t, oct_=-1); put(DROPP, b, s, t, oct_=-1)
        (chop(SAW, b, i) if i % 2 == 1 and i < 8 else held(SAW, b, 66, "?:4")); held(AAH, b, 64, "?:4")
        if i < 8: tap(TALKP, b, ("x.xxx.xxx.xxx.xx", "xxx.xxx.xxx.x.x.")[i % 2])
        if i in (3, 7): dadada(BRS, b)
        else: held(BRS, b, 64, ("?:0.75! R:0.75 ?:0.5' R:2", "R:1.5 ?:0.5' R:0.5 ?:1.5!")[i % 2] if i < 8 else "?:4!")
        angel(b, up=i % 2 == 0, pat="xxxxxxxxxxxxxxxx" if i >= 8 else "x.x.x.x.x.x.x.x.")
        bass(b, "drive"); dr(b, "big16", crash=i in (0, 4, 8), fill="roll" if last else None)
        if i == 0: impact(b, note="D2"); WSH.bar(b, "C4:2 R:2")
    elif n == "新しい朝":                               # 新しい朝: だんだん遅く、楽器が1つずつ抜けて、合図の3音だけが残る
        if i < 4: put(DREAM, b, HOOK[i], 2); held(SAW, b, 66, "?:4"); bass(b, "332"); dr(b, "big", crash=i == 0)
        elif i < 8: put(DREAM, b, soft(HOOK[i]), 2); held(SHIM, b, 66, "?:4"); SUB.bar(b, f"{N(broot(ch))}:4")
        if 4 <= i < 6: dr(b, "doon")
        if i < 10: chords(TINE, b, "x.......x.......", 60)
        if 8 <= i < 12: held(SHIM, b, 66, "?:4" if i < 11 else "?:3 R:1")
        if 4 <= i < 13: cell(b, i >= 11)
        if i == 13: GLASS.bar(b, f"{N(midi('B5'))}:0.25 R:0.5 {N(midi('C#5'))}:0.25' {N(midi('D#5'))}:3_")    # 最後: 芯の3音（ホ長調）をのばして終わる
        if i == 0: impact(b)

S.fade_out = 0
S.desc = ("仮: インスト。壮大なエレクトロポップ・124・ニ長調→ホ長調・20 の音源。知らない場所への入口の前に立ち、一歩ふみ出して、光の向こう側へ。"
          "小さなガラスのベルの3音だけで始まり、電子ピアノ、ベースとキックが加わって6小節目で全員が開く（下書きのままの始まり方の考え方）。"
          "キックはポップの「ドン・ドン」に木と皮の音を重ね、ベースは3・3・2で揺らす。最後はテンポを落として楽器が抜け、はじめの3音だけ残る。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"一歩": -1.0, "ひらきはじめる": 0.4, "走り出す": -1.2, "世界が広がる": 0.6, "もう一度、光": 0.5}, swing=0.0, feel="tight", human=0.25, kick=0.95)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
for p_ in _js["parts"]:
    if p_.get("instrument") == "kick": p_["trigger"] = "knock"; p_["triggerVolume"] = 0.55          # ポップの「ドン」: 木と皮の中域を重ねる
for k_, v_ in (("crash", 0.8), ("hihat", 0.85)): _js.setdefault("drumMix", {}).setdefault(k_, {})["level"] = v_     # 高い音のとがりを少し下げる
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
open(sys.argv[1] + ".flags", "w").write("--drums crocell-punch --master -13.5 --widen 1.0 --space hall --space-wet 0.14")
