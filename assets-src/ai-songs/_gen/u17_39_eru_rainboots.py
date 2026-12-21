#!/usr/bin/env python3
# U17-39「レインブーツ・ジャンプ」（仮）Rain Boots Jump — える姉さんの曲 23（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「オクターブで飛ぶシンセめっちゃいいね。これ次の曲で活かそう。というわけで姉さんのアコギに合わせて作ってみて」
#   （アコギの録音は届いていないので「アコギが主役の姉さん曲に、オクターブで跳ぶシンセを合わせる」と受け取った。表を見せて、そのまま作った）
# 物語: 長い雨の5日間、かさの中でため息を数えていた。けさ窓をあけたら雨の音がやんでいた。新しい長ぐつで、地面に落ちた空（水たまり＝曲名は歌わない）を
#   いち、にの、さんで跳び越える。大人でも跳んでいい、わたしのために。いちばん大きいのを跳んだら、しぶきがきらきら。角のお店で最後のいちごのタルト。
#   店員さんが「ごほうびですね」。夕焼けが小さな空に映って、跳ぶたび色が変わる。雨にありがとう、あしたも降れ。帰り道、箱の中で甘い虹がゆれる。
# 跳ぶシンセ（2026-12-21 のためし「ためし オクターブで跳ぶシンセ」を人間が「めっちゃいいね」）: 夜明けの窓口のシンセ kfbPulseGlide の動きの作り
#   ＝すべらずに 16分で 1〜2 オクターブ跳ぶ（6度〜1オクターブ 約3割・1オクターブより大 約2割）・同じ音の刻み・2音の和音まぜ・強さは拍の位置と跳び方で。
#   曲1の音は写さず、新しい和音の上で、くじ（決まった種）で線を作る。場面ごとに役を変える（歌の下は小さくまばら・フック／ソロ／ドロップは前へ）
# アコギ: 「光の川」と同じやわらかいアコギ（crystal・高い所をおさえる）を左右2本。「3・3・2」の位置を強くかき鳴らす
# ベース・左手の刻み: 曲1の弾き方を写す道具（song1_expr。12月20日の決まり）で、強さとタイミングを1音ずつ
# 形の骨組みはくじ（tools/vt3/form_dice.py 種2315 --skeleton）を少し短くした（140→124小節・約4分）。終わり方は、ほかの曲（楽器が抜けて1つ残る）と重なるので変えた
# 旋律の芯: サビは高い音から下りてくる。崩し: 3小節の句（A）・低い音から6度以上跳ぶ（A倍）・1拍早く食って入る（ラスサビ）
# この曲だけのもの: ドロップの「しぶき」（kfbKawaiiSparkle を、跳ぶシンセの2オクターブの跳びに合わせる）・調の外の B♭（地面に落ちた空の和音）・
#   終わりはアコギの最後のジャーンに、跳ぶシンセが高い1音だけで答える
# 上がる音（キュイーン）・クラップは使わない。声: キュート（1曲通して1種類）
# 使い方: VB_VOCAL=1 python3 assets-src/ai-songs/_gen/u17_39_eru_rainboots.py 出力.json
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, random as _rnd
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "../../../tools/composer"))
from song1_expr import Song1, chord as s1chord
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 124

S = Song("99", "u17-39-eru-rainboots", "レインブーツ・ジャンプ（仮）", "Rain Boots Jump", BPM, 4, "D", "major", "アコギと、オクターブで跳ぶシンセ（124・ニ長調・3・3・2）")
NT.setup(S); S.flags += " --piano salamander --glue light"            # まとめのコンプ（この曲だけ。ためしで点数 7.43→7.81）
KA = Key("D", "major"); KEYPCS = [2, 4, 6, 7, 9, 11, 1]
P_C = ["Gmaj9", "A6", "F#m7", "Bm9", "Em9", "A7sus4", "Dmaj9", "Bbmaj7"]
CHS = [("前奏", "intro", ["Dmaj9", "Bm9", "Gmaj9", "A6"]),
       ("サビ0", "chorus", P_C),
       ("B", "pre", ["Em9", "F#m7", "Gmaj9", "A7sus4"]),
       ("A", "verse", ["D/F#", "G6", "A", "Bm7", "Em9", "A7sus4", "Dmaj9", "Bm9", "Gmaj9", "Em9", "A6", "A7"]),
       ("サビ1", "chorus", P_C),
       ("フック", "drop", ["Gmaj9", "A6", "F#m7", "Bm9"] * 2),
       ("サビ半", "chorus", ["Gmaj9", "Gmaj9", "A6", "A6", "F#m7", "F#m7", "Bm9", "Bm9"]),
       ("ソロ", "drop", ["Em9", "F#m7", "Gmaj9", "A6"] * 2),
       ("B2", "pre", ["Gmaj9", "A6", "Bm9", "Bm9/A", "Gmaj9", "A6", "F#m7", "Bm9", "Em9", "F#m7", "Gmaj9", "A7sus4"]),
       ("ドロップ", "drop", ["Bbmaj7", "C6", "Dmaj9", "Dmaj9", "Bbmaj7", "C6", "Dmaj9", "A7sus4"]),
       ("A倍", "verse", ["D", "A/C#", "Bm7", "Gmaj9", "Em9", "A6", "D", "A7"]),
       ("サビ別", "chorus", ["Bm9", "Gmaj9", "Em9", "F#m7", "Bm9", "Gmaj9", "Em9", "A7sus4"]),
       ("ラスサビ", "chorus", P_C + ["Gmaj9", "A6", "Dmaj9", "Dmaj9"]),
       ("新しい", "bridge", ["Gmaj9", "A6", "Bm9", "Bm9/A", "Gmaj9", "A6", "Dmaj9", "Dmaj9"]),
       ("終わり", "outro", ["Gmaj9", "A6", "F#m7", "Bm9", "Em9", "A7sus4", "Dmaj9", "Dmaj9"])]
SC = [c[0] for c in CHS]
for n_, k_, c_ in CHS: S.scene(n_, len(c_), k_, c_)
assert S.nb == 124, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.2; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝D4。テトの音域 A3〜F#5 → この調では 5,〜3'） =================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); R_ = ("R", "", "")
class _Flow:
    def __init__(self, LY): self.LY = LY
    def flow(self, bars, ml, text, tag=""):
        ks = [k for p_ in text.split("/") for k in morae(p_)]; out = []; cur = []; k = 0; end = None
        for b, line in zip(bars, ml):
            t = b * S.beats
            for x in line.split():
                L_ = float(x.split(":")[1])
                if not x.startswith("R"):
                    if end is not None and t - end >= 0.45 and cur: out.append("".join(cur)); cur = []
                    cur.append(ks[k] if k < len(ks) else "あ"); k += 1; end = t + L_
                t += L_
        if cur: out.append("".join(cur))
        assert k == len(ks), (tag, k, len(ks))
        self.LY.flow(bars, ml, "/".join(out), tag)
SG.LY = _Flow(LY)
def row(text, deg, spec, hold=14):
    chunks = text.split(); specs = spec.split(); assert len(chunks) == len(specs), (text, spec)
    d = deg.split(); kana = "".join(chunks); assert len(d) == len(morae(kana)), (text, len(morae(kana)), len(d))
    groups = []
    for ch, sp in zip(chunks, specs):
        p = int(sp[:-1]); u = {"s": 1, "e": 2, "d": 3, "q": 4}[sp[-1]]
        groups.append(([p + k * u for k in range(len(morae(ch)))], u))
    flat = [x for g, _ in groups for x in g]
    assert all(a < b for a, b in zip(flat, flat[1:])) and flat[-1] < 16, (text, spec, flat)
    pat = ["."] * 16
    for gi, (g, u) in enumerate(groups):
        for k, x in enumerate(g):
            if k < len(g) - 1: end = g[k + 1]
            elif gi < len(groups) - 1:
                nx = groups[gi + 1][0][0]; end = nx if nx - x <= 4 else x + 2 * u
            else: end = max(hold, x + 1)
            pat[x] = "x"
            for q in range(x + 1, min(end, 16)): pat[q] = "-"
    return ("".join(pat), deg, kana)

# サビ0: 高い音から下りてくる（芯）
SG.sing("サビ0", [row("じめんに おちた", "3' 2' 1' 6 6 5 3", "0e 8e"), row("そらを ひとつ", "2' 1' 6 5 6 3", "0e 8e"),
                  row("とびこえる", "3 5 6 5 3", "0e"), R_,
                  row("あたらしい くつで", "2' 1' 7 6 5 6 5 2", "0e 10e"), row("かるく ふみだせば", "1' 6 5 5 4 5 6 5", "0e 6e"),
                  row("せかいが はねる", "6 5 3 2 3 2 1", "0e 8e"), R_])
# B: 休みから入って最後をのばす
SG.sing("B", [row("いちにの", "5 5 6 5", "4e"), row("さんで", "6 5 6", "0e"), row("とんだら", "1' 2' 3' 2'", "4e"), row("そら", "1' 5", "0q")])
# A: 3小節の句（2小節うたって1小節休む）
SG.sing("A", [row("ながい あめの", "3 3 2 1 2 3", "0e 8e"), row("いつかかん", "5 5 6 5 3", "0e"), row("かさの なか", "2 1 6, 3 2", "0e 8q"),
              row("ためいきを", "3 3 2 1 2", "0e"), row("かぞえてた", "3 5 6 5 3", "0e"), R_,
              row("でも けさ", "1' 6 5 5", "0e 8e"), row("まどを あけたら", "3 3 2 1 2 3 5", "0e 8e"), row("おとが やんでた", "6 5 3 2 3 2 1", "0e 8e"),
              row("そらいろの", "2 3 5 6 5", "0e"), row("ながぐつが", "6 1' 6 5 3", "0e"), row("わらう", "2 3 5", "0e")])
# サビ1: 小節のまん中から入る
SG.sing("サビ1", [row("あめあがりの", "5 5 6 5 3 5", "8s", 16), row("まちかどへ", "6 5 3 2 3", "0e"),
                  row("ちいさな", "3 5 6 5", "8e", 16), row("おみせが まつ", "3 2 1 2 3 5", "0e 10e"),
                  row("いちばん", "5 5 6 5", "8e", 16), row("さいごの たると", "6 5 3 2 3 5 4", "0e 8e"),
                  row("まどの むこうで", "1' 7 6 5 6 5 3", "8s 12s", 16), row("てを ふる", "5 4 4 5", "0e 8q")])
# サビ半（半分の速さ）: まん中から入る・のばす
SG.sing("サビ半", [row("ゆびさきまで", "3 3 5 6 5 3", "8s", 16), row("あまい", "2 3 5", "0q"),
                   row("かぜが", "6 5 3", "8e", 16), row("ふいている", "2 3 5 6 5", "0e"),
                   row("くもの", "3 5 6", "8e", 16), row("きれまに", "5 3 2 3", "0q"),
                   row("ひかりの", "2 3 5 6", "8e", 16), row("はしご", "6 5 3", "0q")])
# B2: 2小節の句
SG.sing("B2", [row("おとなでも いい", "3 3 2 3 5 6 5", "0e 12e"), row("とびこえて", "6 5 3 2 3", "0e"),
               row("すこしの しぶき", "3 3 2 1 2 3 5", "0e 8e"), row("わらいとばして", "6 5 3 2 3 1 2", "0e"),
               row("こどもの ころの", "5 5 6 5 3 5 6", "0e 8e"), row("あしおとが", "1' 6 5 3 2", "0e"),
               row("むねの おくで", "3 5 6 5 3 2", "0e 8e"), row("めをさます", "3 2 1 2 3", "0e"),
               row("だれかの ためじゃ", "5 5 6 5 3 5 6", "0e 8e"), row("なくて いい", "6 6 5 6 5", "0e 8q"),
               row("わたしの ために", "3' 2' 1' 6 5 3 5", "0e 8e"), row("とぶ", "1' 5", "0q")])
# A倍: 低い音から6度以上跳ぶ（16分）
SG.sing("A倍", [row("さいごの ひとつ", "5, 3 3 2 1 2 3", "0s 8s"), row("あかい いちごの", "6, 3 3 3 2 1 2", "0s 8s"),
                row("たるとを ゆびさす", "6, 3 3 2 3 2 1 2", "0s 8s"), row("てんいん さんが", "5, 2 2 1 7, 1 2", "0s 8s"),
                row("ほほえんで", "3 3 2 1 2", "0s"), row("ごほうび ですね", "5 5 6 5 3 2 3", "0s 8s"),
                row("しろい はこを", "5, 3 3 2 1 2", "0s 8s"), row("だいじに だいて", "3 2 1 2 3 5 6", "0s 8s")])
# サビ別（別の和音）: 2小節の句
SG.sing("サビ別", [row("ゆうやけが", "3' 2' 1' 7 6", "0e"), row("ちいさな そらに", "5 5 6 5 3 2 3", "0e 8e"),
                   row("うつりこんで", "2' 1' 7 6 5 6", "0e"), row("とけてく", "5 3 2 3", "0e"),
                   row("ひとつ とぶたび", "3' 2' 1' 7 6 5 6", "0e 8e"), row("いろが かわる", "5 6 5 3 2 3", "0e 8e"),
                   row("あかね むらさき", "2' 1' 6 5 6 5 2", "0e 8e"), row("きんいろ", "1 2 4 5", "0e")])
# ラスサビ: 1拍早く食って入る（前の小節の 12マスめから）
SG.sing("ラスサビ", [row("じめ", "3' 2'", "12e", 16), row("んに おちた", "1' 7 6 5 3", "0e 6e"),
                     row("そら", "6 5", "12e", 16), row("を いくつも", "3 2 3 5 6", "0e 4e"),
                     row("とびこえて", "2' 1' 7 6 5", "0e"), row("あた", "5 6", "12e", 16),
                     row("らしい あしたへ", "1' 6 5 6 5 3 2", "0e 8e"), row("かる", "5 4", "12e", 16),
                     row("く ふみだせば", "3 3 5 6 5 3", "0e 4e"), row("せかいが はねる", "3' 2' 1' 6 5 6 3", "0e 8e"),
                     row("もういちど", "1' 2' 3' 2' 1'", "0e"), row("はねる", "2' 3' 1'", "0q")])
# 新しい: のばす長い句
SG.sing("新しい", [row("あめに", "5 6 1'", "0q", 16), row("ありが とう", "2' 1' 6 5 6", "0e 8q", 16),
                   row("あしたも", "3' 2' 1' 7", "0q", 16), row("ふれ", "1' 6", "0q", 16),
                   row("そのたび", "5 6 5 3", "0q", 16), row("とんで", "2 3 5", "0q", 16), row("みせる", "3 2 1", "0q", 16), R_])
# 終わり: 高い音から下りてくる
SG.sing("終わり", [row("かえりみち", "3' 2' 1' 6 5", "0e"), row("ひとつずつ", "1' 6 5 3 2", "0e"),
                   row("そらを", "6 5 3", "0e"), row("かぞえて", "2 3 2 1", "0e"),
                   row("はこの なかで", "2' 1' 7 6 5 5", "0e 8e"), row("あまい", "6 5 5", "0e"),
                   row("にじが ゆれる", "3 2 1 2 3 1", "0e 8e"), R_])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
SP = [{"type": "plate", "mix": 0.22, "size": 2.6, "tone": -0.1, "predelay": 15, "lowcut": 350}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else SP, **k)
SYN = [NEW(f"跳ぶシンセ{i + 1}", "kfbPulseGlide", (-6, -9)[i], (0.06, -0.12)[i], SP, humanTiming=0.2) for i in range(2)]
SYNL = NEW("刻むシンセ（左手）", "kfbPulseGlide", -9, -0.1, SP, humanTiming=0.15)
KEYS = [NEW(f"ソウの鍵盤{i + 1}", "kfbSawKeys", -12, (-0.3, 0.0, 0.3)[i], SP, humanTiming=0.0) for i in range(3)]
SPARK = NEW("しぶき（きらきら）", "kfbKawaiiSparkle", -8, 0.0, [{"type": "plate", "mix": 0.3, "size": 3.0, "tone": -0.1, "predelay": 20, "lowcut": 500}, {"type": "widen", "mix": 0.6}], humanTiming=0.0, keepBreak=True)
BASS = NT.bass(S)
SOFT = [{"type": "eq", "low": 0, "mid": 0, "high": -2.5}]                      # アコギはやわらかく（banned-sounds.md 20・光の川と同じ）
AG = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.4, "bright": -0.4, "reverb": 0.16, "fx": SOFT}
# 2026-12-21 人間「アコギの音録音音源探そうか」→「良い」→「でアコギの音変えよう」: 録音のアコギ（Martin HD-28・Jeff Learman・CC0。patch martinGuitar）に変えた。
#   録音は低い所がふくらむ（250Hz より下が全体の 7 割）ので、120Hz から下を切り、低い所を -5dB・3kHz を +2dB・高い所を +4dB（ためしで測って決めた）
MARTIN_FX = [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.7}, {"type": "eq", "low": -5, "mid": 2, "midHz": 3000, "high": 4}]
AGM = lambda v, pn: {"volume": v, "pan": pn, "patch": "martinGuitar", "reverb": 0.16, "fx": MARTIN_FX}
ACOUSTIC = _os.environ.get("ACOUSTIC", "martin")                      # old ＝いままでのやわらかいアコギ（crystal）
GAL = [S.track(f"アコギL{i + 1}弦め", *(("lead",) if ACOUSTIC == "martin" else ("guitar",)), **(AGM(0.12, -0.38) if ACOUSTIC == "martin" else AG(0.09, -0.38))) for i in range(6)]
GAR = [S.track(f"アコギR{i + 1}弦め", *(("lead",) if ACOUSTIC == "martin" else ("guitar",)), **(AGM(0.11, 0.38) if ACOUSTIC == "martin" else AG(0.08, 0.38))) for i in range(6)]
SL, SR = G2.Strummer(GAL, S, 3901), G2.Strummer(GAR, S, 3902)
S1 = Song1()
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b])
    try: return G2.open_shape(c)
    except AssertionError: return G2.low_shape(c, with_third=True)
def strum(b, pat, st=None, fe=16): (st or SL).bar(b, pat, sh_open(b), feel=fe)
def both(b, pat, pat_r=None, fe=16): strum(b, pat, SL, fe); strum(b, pat_r or pat, SR, fe)
ARP = ("0-3-1-4-2-3-1-4-", "0---2-4-3---1-3-", "1-0-4-2-3---2-1-", "0-3-4-1---2-3---")
def arp(b, k, st=None): (st or SR).arp(b, ARP[k % 4], sh_open(b))
TRES = ("D-d-duD-dud-D-du", "D-d-duD-dud-D-d-")                        # 3・3・2 の位置（0・6・12）を強く
LAID = ("D-------du--D---", "D---------du----")
def ev(tr, t, L, p, v, mk=""): tr.ev.append((t, L, f"{N(p)}:{L:g}{mk}%{int(max(30, min(118, v)))}"))
def keys(b, v=56, mk="<"):
    r, ct, bs = s1chord(S.chords[b]); ps = sorted(60 + ((c - 60) % 12) for c in ct)[:3]
    for tr, p in zip(KEYS, ps): ev(tr, b * 4, 4, p, v, mk)
SRC = (9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)
def s1(b, hand, tr, k, vs=1.0, lo=None, hi=None):
    for t, L, p, v in S1.part(hand, SRC[k % len(SRC)], S.chords[b], KEYPCS, b * 4, vel_scale=vs, lo=lo, hi=hi): ev(tr, t, L, p, v)
def bassb(b, k, vs=1.0): s1(b, "B", BASS, k, vs, lo=28, hi=50)
def lefth(b, k, vs=0.9): s1(b, "L", SYNL, k, vs, lo=38, hi=62)
# ---- 跳ぶシンセ（くじの線。16分で 1〜2 オクターブ跳ぶ・同じ音の刻み・2音の和音） ----
R = _rnd.Random(3939)
RH = {"full": ["d.xxxxdxx.xxdxx-", "xxx.dxxxxxx.dx--", "dxxxx.xxdxxxx.x.", "dxxdxx.xdxxxdx--", "xxdxx.xxdxxx.xx-", "dxx.xxdxxxx.dxx-", "xxxdxx.xxdxxxx.x", "dxxdxxdx.xx.d---"],
      "under": ["x...x.x.....x...", "..x...x...x.....", "x.....x.x.......", "....x...x...x.x.", "x...x.....x.....", "..x...x.......x."],
      "sparse": ["x-------........", "......x-----....", "x---....x---....", "........x-------"]}
SCALE = KEYPCS
def pool(b, lo=62, hi=95):
    r, ct, bs = s1chord(S.chords[b]); return [p for p in range(lo, hi + 1) if p % 12 in ct]
_prev = [78]
def nxt(b, wild=0.0, lo=62, hi=95):
    prev = _prev[0]; P = pool(b, lo, hi); r = R.random()
    if r < 0.2 - wild * 0.1 and prev in P: return prev
    if r < 0.32 - wild * 0.1: cand = [p for p in range(prev - 2, prev + 3) if p % 12 in SCALE and p != prev]
    elif r < 0.44 - wild * 0.1: cand = [p for p in P if 3 <= abs(p - prev) <= 4]
    elif r < 0.56 - wild * 0.1: cand = [p for p in P if 5 <= abs(p - prev) <= 7]
    elif r < 0.84 - wild * 0.15: cand = [p for p in P if 8 <= abs(p - prev) <= 12]
    else: cand = [p for p in P if 13 <= abs(p - prev) <= 24]
    cand = [p for p in cand if lo <= p <= hi] or P
    return R.choice(cand)
def leap(b, k, kind="full", vel=0, wild=0.0, lo=62, hi=95, splash=False):
    """1小節ぶんの跳ぶシンセ。kind: full（前へ）・under（歌の下で小さく）・sparse（のばす高い音）。splash: 1オクターブより大きく跳んだ所にしぶき"""
    pat = RH[kind][k % len(RH[kind])]; i = 0
    while i < 16:
        if pat[i] in "xd":
            L = 1
            while i + L < 16 and pat[i + L] == "-": L += 1
            p = nxt(b, wild, lo, hi); jump = abs(p - _prev[0]); up = p > _prev[0]
            v = (104, 72, 86, 70)[i % 4] + (8 if i == 0 else 0) + (10 if jump >= 8 and up else 4 if jump >= 8 else 0) - (8 if p == _prev[0] else 0) + R.randint(-6, 6) + vel
            ev(SYN[0], b * 4 + i * 0.25, L * 0.25, p, v)
            if pat[i] == "d":
                lo2 = max([q for q in pool(b, 55, 90) if q < p - 2] or [p - 12]); ev(SYN[1], b * 4 + i * 0.25, L * 0.25, lo2, v - 14)
            if splash and jump > 12: ev(SPARK, b * 4 + i * 0.25, 1.0, p, 80 + R.randint(-6, 6))
            _prev[0] = p; i += L
        else: i += 1
# ドラム（素直な生ドラム）
KT = ("X.....x.....x...", "X.....x.....x..x", "X.....x.....x...", "X.....x...x.x...")      # 3・3・2（0・6・12）
ST = ("....X.......X...", "....X.......X..o", "....X..o....X...", "....X.......X.oo")
HT = ("x.xox.xox.xox.xo", "x.xox.xox.xoxOxo", "x.xox.xox.xox.xo", "x.xox.xox.x.x.xO")
KL_ = ("X.......x.......", "X.......x..x....")                                             # あと乗りのハーフ
RB = ("r.r.R.r.r.r.R.r.", "r.rrR.r.r.r.R.rr")
FILLS = [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.........", t="........1.2.3.4.", c=NO),
         dict(k="X.....x.X.......", s="....X...o.o.X.XX", h="x.x.x.x.x.......", t=NO, c=NO),
         dict(k="X.......X..X....", s="....X.......X...", h="x.x.x.x.........", t="..........1.2233", c=NO),
         dict(k="X.......X.......", s="....X.....X.X.X.", h="x.x.x.x.x.......", t="..............44", c=NO)]
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
def tres(b, i, ride=False): put_bar(D, b, dict(k=KT[i % 4], s=ST[i % 4], h=NO if ride else HT[i % 4], t=NO, c=RB[i % 2] if ride else NO))

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "前奏":                                                    # 跳ぶシンセのソロから。3小節めでアコギとベース、4小節めの終わりにフィル
        leap(b, i, "full", -4)
        if i >= 2: both(b, TRES[i % 2]); bassb(b, i, 0.85)
        if last: put_bar(D, b, dict(k="X...........X...", s="........o.o.X.XX", h="x.x.x.x.........", t=NO, c=NO))
    elif n in ("サビ0", "サビ1", "サビ別", "ラスサビ"):                 # サビ: 3・3・2 のかき鳴らし。跳ぶシンセは歌の下で小さく、まばらに
        big = n == "ラスサビ"; tres(b, i, ride=n in ("サビ別", "ラスサビ") and i % 8 >= 4)
        both(b, TRES[i % 2]); bassb(b, i); keys(b, 54 + (4 if big else 0))
        leap(b, i, "under", -14 + (4 if big else 0), lo=74, hi=95)
        if big and i >= 8: lefth(b, i, 0.8)
        if S.chords[b] == "Bbmaj7": leap(b, i + 1, "sparse", -6, lo=74, hi=93)                 # 地面に落ちた空（調の外の B♭）で、跳ぶシンセが高くのばす
        if i in (0, 8): CRASH(b)
        if last: put_bar(D, b, FILLS[(0, 1, 2, 3)[SC.index(n) % 4]])
    elif n in ("B", "B2"):                                             # B: 8分のかき鳴らしで、だんだん厚く。ライドで刻む
        put_bar(D, b, dict(k=("X.......X.......", "X.....x.X.......")[i % 2], s="....X.......X...", h=NO, t=NO, c=RB[i % 2]))
        both(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2]); bassb(b, i, 0.9)
        if n == "B2" and i >= 6: leap(b, i, "under", -12, lo=70, hi=93)
        if n == "B2" and i >= 8: keys(b, 52 + i)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, FILLS[1])
    elif n == "A":                                                     # A: あと乗りのハーフ。アコギはまばら＋右の分散和音、ベースは曲1の弾き方を小さく
        put_bar(D, b, dict(k=KL_[i % 2], s="........X.......", h="x.x.x.x.x.x.x.x.", t=NO, c=NO))
        strum(b, LAID[i % 2], SL); arp(b, i); bassb(b, i, 0.8)
        if i % 3 == 2: leap(b, i, "sparse", -10, lo=76, hi=93)                                    # 3小節の句の休みに、高い音を1つ
        if last: put_bar(D, b, FILLS[3])
    elif n in ("フック", "ソロ"):                                       # フック・ソロ: 跳ぶシンセが前へ（ソロはいちばん大きく跳び回る）。左手の刻みとアコギ
        solo = n == "ソロ"; tres(b, i)
        leap(b, i + (3 if solo else 0), "full", 4 if solo else 0, wild=0.5 if solo else 0.0, splash=not solo and i % 4 == 3)
        lefth(b, i); bassb(b, i); both(b, TRES[i % 2])
        if i in (0, 4): CRASH(b)
        if last: put_bar(D, b, FILLS[2] if solo else FILLS[0])
    elif n == "サビ半":                                                # サビ半: 半分の速さ。アコギは2拍ごとにのばし、跳ぶシンセはのばす高い音
        put_bar(D, b, dict(k="X...............", s="........X.......", h="x...x...x...x...", t=NO, c=NO))
        both(b, ("D-------D-------", "D-------d-------")[i % 2]); bassb(b, i, 0.75); keys(b, 50)
        leap(b, i, "sparse", -8, lo=74, hi=93)
        if last: put_bar(D, b, FILLS[0])
    elif n == "ドロップ":                                              # ドロップ: いちばん大きい水たまり。1小節めは2拍めで全員止まり、跳ぶシンセが2オクターブ跳んで、しぶき
        if i == 0:
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
            both(b, "D---------------"); ev(BASS, b * 4, 1.0, low(b, 28), 108)
            ev(SYN[0], b * 4 + 2, 0.5, 70, 96); ev(SYN[0], b * 4 + 2.5, 1.5, 94, 112, ">"); ev(SPARK, b * 4 + 2.5, 1.5, 94, 92)
        else:
            tres(b, i); leap(b, i, "full", 6, wild=0.4, splash=True); lefth(b, i); bassb(b, i, 1.05); both(b, TRES[i % 2]); keys(b, 60)
            if i == 4: CRASH(b)
            if last: put_bar(D, b, FILLS[3])
    elif n == "A倍":                                                   # A倍: お店へ。ドラムは倍（キック4つ・ハット16分）、アコギは16分を短く、ベースは曲1
        put_bar(D, b, dict(k="X...X...X...X...", s="....X.......X...", h="xxXxxxXxxxXxxxXx", t=NO, c=("c" + "." * 15) if i == 0 else NO))
        both(b, ("D-..D-.uD-..D-..", "D-..D-..D-.uD-..")[i % 2]); bassb(b, i)
        if i % 2 == 1: leap(b, i, "under", -14, lo=74, hi=93)
        if last: put_bar(D, b, FILLS[1])
    elif n == "新しい":                                                # 新しい: 雨にありがとう。ドラムはライドだけ、アコギと鍵盤をのばし、跳ぶシンセは高い音をのばす
        put_bar(D, b, dict(k="X.......x.......", s="............o...", h=NO, t=NO, c=RB[i % 2]))
        both(b, ("D-------d-------", "D--------u--d---")[i % 2]); keys(b, 56); bassb(b, i, 0.8)
        leap(b, i, "sparse", -6, lo=76, hi=95)
        if last: put_bar(D, b, FILLS[0])
    elif n == "終わり":                                                # 終わり: 帰り道。だんだん軽く → 最後はアコギのジャーンに、跳ぶシンセが高い1音で答える
        if not last:
            if i < 4: tres(b, i)
            elif i < 6: put_bar(D, b, dict(k="X.......x.......", s="............o...", h="x...x...x...x...", t=NO, c=NO))
            both(b, TRES[i % 2] if i < 4 else ("D-------d-------", "D--------u--d---")[i % 2]); bassb(b, i, 0.9 - i * 0.04)
            if i < 4: leap(b, i, "under", -14, lo=74, hi=93)
            elif i < 6: keys(b, 52)
            if i == 6: keys(b, 48); ev(BASS, b * 4, 4.0, low(b, 28), 80)
        else:
            put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="c..............."))
            both(b, "D---------------"); ev(BASS, b * 4, 2.0, low(b, 28), 96)
            ev(SYN[0], b * 4 + 2, 2.0, 86, 100, ">")                                                 # 高い D（D6）を1つだけ
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
for tr in SYN: mark(tr, chain(RUN_LEGATO, LONG_DIM))
mark(SYNL, lambda e: "'" if e["L"] <= 0.25 and e["next"] - (e["t"] + e["L"]) >= 0.25 else "")
mark(SPARK, LONG_DIM)
S.fade_out = 0
S.desc = ("仮: える姉さんの曲 23（名前は歌詞に入れない）。アコギと、オクターブで跳ぶシンセ（124・ニ長調・3・3・2・約4分）。重音テト（キュート）。"
          "雨上がり、新しい長ぐつで地面に落ちた空を跳び越えながら、角のお店へ最後のいちごのタルトを買いに行く。跳ぶシンセのソロで始まり、アコギのジャーンに高い1音で答えて終わる。")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends
path = _sys.argv[1]
js = load(path)
def _vel_safe(st, js):
    for s_, tr in enumerate(st.tr):
        want = [v for _, v in sorted(st.vel[s_], key=lambda x: x[0])]
        for p_ in js["parts"]:
            if p_.get("role") != tr.role or not want: continue
            nn = [t for t in p_["notes"].split() if not t.startswith("R") and "%" not in t]
            if len(nn) != len(want): print(f"  強さを付けなかった弦: {tr.role}（{len(nn)} 音 / {len(want)}）"); continue
            out, k = [], 0
            for t in p_["notes"].split():
                if t.startswith("R") or "%" in t: out.append(t); continue
                out.append(f"{t}%{want[k]}"); k += 1
            p_["notes"] = " ".join(out)
for _st in (SL, SR): _vel_safe(_st, js)
for s_ in js.get("sections", []): s_["from"] = "none"
save(path, js)
if VOCAL:
    backing(path, 0.9)
    def tune(x):                                                       # 調声（この曲用）: はずむ歌。サビの頭を強く・跳ぶ所でしゃくる・のばす音だけゆらす。A と新しいはそっと
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if x["scene"] in ("A", "新しい", "サビ半"): mk += "?"
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
            if up and x["midi"] >= x["prev"] + 7: mk += "/"
        elif k == "chorus":
            if x["head"] and x["scene"] != "サビ半": mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "pre", "outro"):
            if L_ >= 1.25: mk += "~"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 14, "bridge": 6, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.15, slash=0.4, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": 0.02, "chorus": 0.12, "bridge": -0.1, "outro": -0.12}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.06 if n_ == "ラスサビ" else -0.08 if n_ == "サビ半" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.18
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["grooveFeel"] = "tight"; js["human"] = 0.4; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
