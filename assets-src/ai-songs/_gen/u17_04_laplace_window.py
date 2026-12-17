# U17-04「Shatter Call」（仮・はじめの名前は「窓から来た朝」。2026-12-17 人間「曲名変えようか、英語がいいな」→ 案から選んだ） — NIKKE のラプラスの曲（名前・ゲームの言葉は歌詞に入れない）。ポップな Kawaii future bass。
#   2026-12-17 人間「声がちょっと小さいかな。」→ ミックスダウンが歌を -2.3dB 下げていたので、歌は +0.2dB（2.5dB 上げ）で混ぜ直した（v3_remix.sh --gain vocal=+0.2 --gain lead-kfbLiveSync=-0.5 --gain lead-kfbGlassFx=-2.0）。
# 2026-12-17 人間「次ミシリスの主要部隊」→（メティスの3人の情報）→「作ろう。ポップなkawaiiフューチャーベースで」→ 1人1曲。歌詞と表を見せて「良い」。
#   歌詞の「てっぺん」「決めポーズ」「間に合わなかった」「こわくないって」「鳴ってる」「届かなくなったら」「英雄だって」「つかまって」「きっと」「しかられたって」「笑ってる」は
#   小さい「っ」や「ー」が入るので「屋根の上」「決めのしぐさ」「おそすぎた」「こわくないと」「鳴りやまない」「届かなくなれば」「英雄でも」「にぎりしめて」「かならず」「しかられても」「笑うから」に直した。
# 物語: 呼ばれたら、どんなに高い所からでもガラスを割って飛びこむ。目立ちたがりに見えるけれど、本当は「おそすぎた日」を二度と作らないため。お礼を言われる前に、もう次の場所へ。
# 150・ニ長調・160小節（約4分16秒）。形: くじ（tools/vt3/form_dice.py --skeleton 121710 262 150 --min-chorus 3。合わない所はくじが引き直した）。
#   始まり＝ガラスが割れる音から、すぐサビ／終わり＝始まりと同じ（ガラスと最初の和音）にもどる／リズム: 主＝前のめりの8ビート・静かな場面＝ブレイクビート。
# この曲だけのもの:
#   1) 自作の効果音 kfbGlassFx（tools/surge/glass_fx.py）: 窓ガラスが割れる音と、和音の音の高さで落ちるガラスのかけら（サビのきらめき）。
#   2) 旋律の芯「3つ上がって、4つめで半音下がる」（ミ・ラ・レ↑・ド#）。飛びこむ強さのあとに、小さな弱さがのぞく。サビ・ドロップの声の切れはし・ソロが同じ芯。
#   3) サビの4小節めだけ、調の外の B♭（♭VI）。ガラスが割れたように明るさが変わる。最後のサビは B♭→C→D で上がって終わる。
# 音（メティスの3曲でそろえる「部隊の音」）: エレクトロのドラム・サブベース・きらきらした和音（kfbKawaiiChord）。この曲の主役はシンクのリード（kfbLiveSync）。
#   ほかに: 声の切れはし・厚いノコギリ波（ドロップ）・スタブ・はじく音・エレピ・曲がって入る和音・ベルとパッド・ピアノ。シンセの自動のやまびこは止める（noRestrike）。
from kp10_lib import *
from groove_lib import Groove
import os as _os, sys as _sys, re as _re, copy as _copy
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")
BPM = 150

S = Song("99", "u17-04-laplace-window", "Shatter Call（仮）", "Shatter Call", BPM, 4, "D", "major", "ポップな Kawaii future bass（150・ニ長調）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key("D", "major")
CHO8 = ["Dmaj7", "A/C#", "Bm7", "Bbmaj7", "G6", "F#m7", "Em9", "A7sus4"]
CHO16 = CHO8 + ["Gmaj7", "A/G", "F#m7", "B7", "Em9", "Gm6", "Dmaj7/A", "A7sus4"]
ALT16 = ["Gmaj7", "A6", "Bm7", "Bbmaj7", "Gmaj7", "A/G", "F#m7", "B7", "Em9", "F#m7", "Gmaj7", "Gm6", "Dmaj7/A", "Bbmaj7", "Cmaj7", "Dsus4"]
A16 = ["Dmaj9", "Em7/D", "F#m7/D", "Gmaj7/D"] * 2 + ["Bm7", "A6", "Gmaj7", "F#7sus4", "Bm7", "A6", "Em9", "A7sus4"]
CH = [("サビ0", "chorus", CHO8), ("A1", "verse", A16), ("サビ1", "chorus", CHO8),
      ("サビ半", "chorus", ["Gmaj7", "F#m7", "Em9", "Dmaj7", "Gmaj7", "F#7", "Bm9", "A7sus4"]),
      ("静か1", "bridge", ["Gmaj9", "Gmaj9", "F#m11", "F#m11", "Em9", "Em9", "A7sus4", "A7sus4"]),
      ("ドロップ", "drop", CHO8), ("ソロ", "drop", CHO8[:7] + ["A7"]),
      ("新しい歌", "verse", ["Gmaj7", "A6", "F#m7", "Bm7", "Gmaj7", "A6", "Dmaj7/F#", "Bm7", "Em9", "F#m7", "Gmaj7", "A7sus4"]),
      ("静か2", "bridge", ["Bm9", "Gmaj7", "Dmaj7/F#", "Em9", "Bm9", "Gmaj7", "Bbmaj7", "A7sus4", "Gmaj7", "F#m7", "Em9", "A7sus4"]),
      ("立ち上げ", "pre", ["Gmaj7", "A/G", "F#m7", "Bm7", "Gmaj7", "A/G", "Bbmaj7", "A7"]),
      ("サビ2", "chorus", CHO16), ("A2", "verse", A16[:8]), ("サビ3", "chorus", ALT16),
      ("早口", "verse", ["Bm9", "Gmaj7", "Dmaj7/F#", "Em9"] * 3 + ["Bm9", "Gmaj7", "A7sus4", "A7"]),
      ("終わり", "outro", CHO8[:7] + ["Dmaj7"])]
if PREVIEW: CH = [c for c in CH if c[0] in PREVIEW.split(",")]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert PREVIEW or S.nb == 160, S.nb
S.keep_vocal_notes = True
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3; S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
GM, GB = Groove("drive"), Groove("break")

# ================= 歌（1＝D4。この曲は A3〜F#5。いちばん高い F#5 は最後のサビの「さあ手をのばして」だけ） =================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); R_ = ("R", "", "")
class _Flow:
    """歌詞を、旋律の休み（0.45拍以上）で区切り直して渡す"""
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
_sing = SG.sing
SG.sing = lambda name, rows, start=0: _sing(name, rows, start) if name in SC else None

_RC = [0]
def rh(n, start=0, end=16, hold=16):
    """n 音の型を作る: start から8分で並べ、入りきらない分は16分に詰める。最後の音は hold までのばす"""
    slots = end - start; assert n <= slots, (n, start, end)
    if n * 2 <= slots: pos = [start + 2 * k for k in range(n)]
    else:
        m = n * 2 - slots; pos = []; p = start                       # はじめの m 音を16分に
        for k in range(n): pos.append(p); p += 1 if k < m else 2
    _RC[0] += 1
    if _RC[0] % 3 == 1 and n >= 4:                                     # 3行に1回: 3つめの音を16分早く食って入る・4つめを付点に（リズムが毎行同じにならないように）
        if pos[2] - 1 > pos[1]: pos[2] -= 1
        if n > 4 and pos[3] + 1 < pos[4]: pos[3] += 1
    pat = ["."] * 16
    for k, p in enumerate(pos):
        pat[p] = "x"; nxt = pos[k + 1] if k + 1 < n else hold
        for q in range(p + 1, min(nxt, 16, p + (hold - p if k == n - 1 else 2))): pat[q] = "-"
    return "".join(pat)
def row(kana, deg, start=0, end=16, hold=16, pat=None):
    n = len(morae(kana)); d = deg.split(); assert len(d) == n, (kana, n, len(d))
    return (pat or rh(n, start, end, hold), deg, kana)

# サビ（8小節）: 1小節の句をたたみかける。1・5小節めに芯（3つ上がって、4つめで半音下がる）
def cho(w3=("おちるより", "4 6 2' 1' 6"), w4=("はやくとぶ", "b6 1' 2' 1' b6"), w5="がらすのあめを", w6="くぐりぬけ"):
    return [("x.x.x.x---x.x...", "3 5 1' 7 6 5", "よばれたなら"), ("x.x.x..x.x------", "5 5 6 5 3", "どこえでも"),
            row(w3[0], w3[1], hold=12), row(w4[0], w4[1]),
            row(w5, "3 5 1' 7 6 5 3"), ("x.x.x..x.x------", "2 3 5 6 5", w6),
            ("x.x.x.x.x.x-....", "2 4 6 1' 2' 1'", "きみのまえに"), ("x...x...x-------", "1' 2' 5", "たつよ")]
SG.sing("サビ0", cho())
SG.sing("A1", [row("たかいびるの", "3 3 3 3 1' 7", 2), row("やねのうえで", "2 2 2 2 6 5", 2), row("かぜのなまえを", "3 3 3 3 3 1' 6", 2), row("かぞえてる", "6 5 3 2 1", 0, 12),
               row("とおくでちいさな", "3 3 3 3 5 5 1' 7"), row("こえがした", "6 5 6 1' 6", 0, 12), row("それだけでもう", "3 3 3 3 6 1' 2'"), row("あしがでる", "2' 1' 6 5 6", 0, 12),
               row("みんないうんだ", "2 2 2 2 4 3 2", 2), row("めだちたがり", "3 3 3 5 3 2", 2), row("きめのしぐさも", "2 2 2 2 5 4 3", 2), row("ながすぎる", "2 3 2 1 7,", 0, 12),
               row("でもねおそすぎたひを", "4 4 4 6 6 6 1' 1' 7 6"), row("にどとつくらない", "1' 1' 1' 2' 1' 6 5 6"), row("それだけ", "5 6 2' 1'", 0, 10), R_])
SG.sing("サビ1", cho(("まようじかんわ", "4 6 2' 1' 6 4 6"), ("おいていく", "b6 1' 2' 1' b6"), "ひかりのかけら", "ふりはらい"))
SG.sing("サビ半", [row("こわくないと", "2' 1' 6 5 3 5", 0, 16, 16), row("かおをして", "7 6 5 3 5", 2), row("ほんとわむねが", "2' 2' 1' 6 5 4 2"), row("なりやまない", "3 3 2 1 2 3"), R_, R_, R_, R_])
SG.sing("静か1", [row("ひとりのよるわ", "5 5 6 5 3 2 3", 2), R_, row("かぶとをひざに", "3 3 5 3 2 1 2", 2), R_, row("つめたいほしを", "2 2 4 6 1' 6 5", 2), R_, row("ながめてる", "6 5 4 2 1", 2), R_])
SG.sing("新しい歌", [row("となりでわらう", "1 3 5 5 6 5 3"), row("ふたりがいる", "3 2 3 5 3 2", 0, 12), row("ひとりわわるいこ", "3 3 5 6 5 3 2 3"), row("ぶりたがる", "5 6 4 3 2", 0, 12),
                    row("ひとりわこうぐを", "1 3 5 5 6 5 3 5"), row("はなさない", "6 5 3 2 3", 0, 12), row("みつのあしおと", "3 3 5 6 1' 6 5"), row("そろえば", "6 1' 2' 1'", 0, 12),
                    row("こわいものなんて", "2' 2' 1' 6 1' 6 5 6"), row("ないみたい", "5 3 5 6 5", 0, 12), row("だからきょうも", "3 5 6 1' 2' 1'"), row("とびこめる", "2' 1' 6 5 5")])
SG.sing("静か2", [row("もしもいつか", "6, 1 2 3 2 1", 4), row("ぼくのこえが", "1 2 3 5 3 2", 2, 16, 14), row("だれにも", "3 3 5 3", 4), row("とどかなくなれば", "2 3 2 1 2 1 7, 6,"),
                  row("そのときわ", "6, 1 2 3 2", 4), row("きみがよんで", "3 5 6 5 3 5", 2), row("いちばんたかい", "4 b6 1' 1' 2' 1' b6", 2), row("ところから", "5 4 2 1 5", 2),
                  row("おちてでも", "1' 7 6 5 3", 4), row("あいにいく", "3 5 6 5 3", 2), R_, R_])
SG.sing("サビ2", cho() + [row("ありがとうわ", "5 6 1' 2' 1' 6", 2), row("あとでいい", "1' 7 5 6 5"), row("なきやむまで", "3 5 6 1' 6 5", 2), row("ここにいる", "3 5 6 #1' 6"),
                          row("せいぎなんて", "2' 2' 1' 6 5 6", 0, 12), row("おおきななまえわ", "4 4 b6 1' 2' 1' b6 4"), row("きみのえがおひとつで", "3 5 6 1' 1' 1' 2' 1' 6 5"), row("いい", "2 1")])
SG.sing("A2", [row("ほこりだらけの", "3 3 3 3 3 1' 7", 2), row("まんとを", "2 2 6 5", 2), row("はらうひまも", "3 3 3 3 6 5", 2), row("ないけれど", "6 5 3 2 3", 0, 12),
               row("つぎのこえが", "3 3 3 5 1' 7", 2), row("するほうえ", "6 5 6 1' 6", 0, 12), row("くつひもを", "3 3 3 6 1'", 2), row("むすびなおす", "2' 1' 6 5 6 5")])
SG.sing("サビ3", [("x.x.x.x---x.x...", "3 5 1' 7 6 5", "よばれたなら"), ("x.x.x..x.x------", "5 5 6 5 3", "どこえでも"), row("よあけのいろを", "4 6 2' 1' 6 4 6", hold=12), row("つれてく", "b6 1' 2' 1'"),
                  row("くだけたそらの", "3 5 1' 7 6 5 3"), row("すきまから", "1' 7 5 6 5"), row("ひかりが", "3 5 1' 7"), row("ふりそそぐ", "3 5 6 #1' 6"),
                  row("えいゆうでも", "2' 2' 1' 6 5 6", 0, 12), row("ころぶけど", "6 5 3 2 3"), row("ころんだかずだけ", "1 3 5 6 1' 1' 7 6"), row("つよくなる", "b6 1' 2' 1' b6"),
                  row("さあてをのばして", "5 5 6 1' 2' 3' 2' 1'"), row("にぎりしめて", "2' 1' b6 4 b6 1'"), row("このまま", "1' b7 1' 2'", 2), row("とんでいこう", "5 6 1' 2' 1' 1'")])
RAPR = lambda kana, deg: row(kana, deg, 0, 12, 12)
SG.sing("早口", [RAPR("ほうこくします", "6, 6, 6, 1 6, 5, 6,"), RAPR("けがわなし", "5, 3 3 2 1"), RAPR("ねこもぶじ", "1 1 3 2 1"), RAPR("やねもぶじ", "5, 2 2 1 6,"),
                RAPR("がらすだいわ", "6, 6, 1 1 6, 5,"), RAPR("あとではらう", "5, 3 3 3 2 1"), RAPR("たぶんはらう", "1 1 3 3 2 1"), RAPR("かならずはらう", "5, 3 3 3 5 3 2"),
                RAPR("しかられても", "6, 6, 6, 1 2 1"), RAPR("かまわない", "5, 3 2 1 2"), RAPR("あのこがいま", "1 1 3 5 3 2"), RAPR("わらうから", "5, 3 3 5 6"),
                RAPR("それがぼくの", "6, 1 2 3 2 1"), RAPR("しごとです", "5, 3 3 2 1"), RAPR("じゃあまたね", "1 2 4 5 5"), row("つぎのばしょえ", "5 6 5 3 2 1", 0, 16, 14)])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
CHD = [NEW(f"きらきらした和音{i + 1}", "kfbKawaiiChord", -7, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
SUP = [NEW(f"厚いノコギリ波{i + 1}", "kfbLiveSuper", -8, (-0.3, 0.3, 0.0)[i], PL(0.24, 2.4, 200, 0.6), duck=0.25, humanTiming=0.0) for i in range(3)]
STB = [NEW(f"スタブ{i + 1}", "kfbLiveStab", -7, (-0.2, 0.2, 0.0)[i], PL(0.22, 2.2, 200, 0.4), duck=0.15, humanTiming=0.0) for i in range(3)]
PLK = [NEW(f"はじく和音{i + 1}", "kfbLivePluck", -5, (-0.3, 0.3, 0.0)[i], PL(0.26, 2.6, 200, 0.5), humanTiming=0.2) for i in range(3)]
KEYS = [NEW(f"エレピ{i + 1}", "kfbLiveKeys", -4, (-0.15, 0.15, 0.0)[i], PL(0.24, 2.4, 150, 0.4), humanTiming=0.3) for i in range(3)]
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", -7, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.15, humanTiming=0.0) for i in range(4)]
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -8, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
CHOP = NEW("声の切れはし", "kfbKawaiiChop", 3, -0.1, PL(0.3, 2.8, 220))
LEAD = NEW("シンクのリード（主役）", "kfbLiveSync", -1, 0.1, PL(0.28, 2.8, 220, 0.4), humanTiming=0.2)
LBASS = NEW("シンセベース（ドロップ）", "kfbLiveBass", -4, 0.0, [], humanTiming=0.0)
SUB = NEW("サブベース", "kfbKawaiiSub", 1, 0.0, [], humanTiming=0.3)
GLS = NEW("効果音（窓ガラス・かけら）", "kfbGlassFx", 0, 0.0, [{"type": "plate", "mix": 0.18, "size": 2.4, "tone": 0.0, "predelay": 10, "lowcut": 300}, {"type": "widen", "mix": 0.5}], humanTiming=0.0, keepBreak=True)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.15, pan=(-0.12, 0.0, 0.12)[i], reverb=0.3, humanTiming=0.0) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.15, pan=-0.05, reverb=0.3, humanTiming=0.0)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
_J = [0]
def vg(pat, pitch_of):
    """16マスの型を音にする。X＝強い段・x＝中の段・o＝弱い段・R/r＝1オクターブ上・-＝のばす・.＝休み。1音ずつ少し強さをゆらす（段は変えない）"""
    assert len(pat) == 16, pat; out = []; i = 0
    while i < 16:
        c = pat[i]; L = 1
        if c in VEL:
            while i + L < 16 and pat[i + L] == "-": L += 1
            _J[0] += 1; v = VEL[c] + (_J[0] * 7 % 9 - 4) * (1 if c in "Xx" else 2)
            out.append(f"{N(pitch_of(i))}:{L * 0.25:g}%{max(30, min(120, v))}"); i += L
        else:
            while i + L < 16 and pat[i + L] not in VEL: L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)
def chord(tracks, b, pat, center):
    n = len(tracks); va = sorted(voice(S.chords[b], center, n))
    for j, t in enumerate(tracks): t.bar(b, vg(pat, lambda i, j=j: va[j]))
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def sub(b, pat, lo=33): SUB.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def lbass(b, pat, lo=33): LBASS.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def pno(b, pat, lpat=None, center=66):
    chord(KR, b, pat, center)
    if lpat: KL.bar(b, vg(lpat, lambda i: low(b, 43)))
def mv(line, oct=4, vel=72):
    """度数の線に強さを付ける。! は強い段（%110）、? は弱い段（%46）"""
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = KA.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 1e-6, line
    return " ".join(t if t.startswith("R") else f"{t}%{110 if m == '!' else 46 if m == '?' else vel}" for t, m in zip(out, marks))
def ev(tr, b, at, note, L, vel): tr.ev.append((b * 4 + at, L, f"{note}:{L:g}%{vel}"))
SMASH = "C4"
def smash(b, at=0.0, vel=100): ev(GLS, b, at, SMASH, 3.0, vel)
def shards(b, at=3.0, n=4, vel=60, center=81):
    """和音の音で、ガラスのかけらが上から順に落ちる（16分）"""
    va = sorted(voice(S.chords[b], center, 4), reverse=True)
    for k in range(n): ev(GLS, b, at + 0.25 * k, N(va[k % 4] - (12 if k >= 4 else 0)), 1.0, max(30, vel - 6 * k))
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))

# 声の切れはし（ドロップ）: 芯「3つ上がって、半音下がる」を、声の切れはしで。1＝D4
HOOK = ["3:0.5! 5:0.5 1':0.5 7:1 R:0.5 6:0.5 5:0.5", "R:0.5 5:0.5 6:0.5 5:0.5 3:2", "4:0.5! 6:0.5 2':0.5 1':1 R:0.5 6:0.5 4:0.5", "b6:0.5 1':0.5 2':0.5 1':0.5 b6:2",
        "3:0.5! 5:0.5 1':0.5 7:1 R:0.5 6:0.5 5:0.5", "R:0.5 3:0.5 5:0.5 6:0.5 5:2", "2':0.5! 1':0.5 6:0.5 1':1.5 R:1", "1':0.25 1':0.25 1':0.25 1':0.25 R:1 5:0.5! R:0.5 1':1"]
# シンクのリードのソロ: 芯 → 芯をさかさまに → 調の外（B♭の小節で F）→ 6度の跳び
SOLO = ["3:0.75 5:0.75 1':0.5 7:2", "R:0.5 5:0.5 3':1! 2':0.5 1':1.5", "6:0.75 4:0.75 2:0.5 3:2", "b6:1! 1':0.5 2':0.5 b3':2",
        "3:0.75 5:0.75 1':0.5 7:2", "R:0.5 1':0.5 6:0.5 5:0.5 3:2", "2:0.5 4:0.5 6:0.5 2':1.5! 1':1", "1':0.5 2':0.5 1':0.5 5:0.5 4:2"]
PCH = ("X--x--x-x--x--x-", "X--x--x-x-x-x---", "X--x--x-x--x--x-", "X--x--x-..x-X-o-")          # 和音の刻み（3・3・2）
SUBD = ("X-..X-..X-..X-x-", "X-..X-..X--xX---", "X-..X-..X-..X-x-", "X--X--X-X-..X-r-")
KD = ("X.....X.X.......", "X.....X.X...X...", "X.....X.X.......", "X.....X.X..X..X.")         # 前のめりの8ビート（キックが前に食う）
SD = ("....X.......X...", "....X.......X..o", "....X.......X...", "....X..o....X.XX")
HD = ("x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.O.", "x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.O.")
K4 = ("X...X...X...X...", "X...X...X...X..x", "X...X...X...X...", "X...X...X..xX...")
HO = ("..O...O...O...O.", "..O...O...O.x.O.", "..O...O...O...O.", "x.O...O.x.O...O.")

def full(b, i, big=False):
    """サビ: 前のめりの8ビート・きらきらした和音の刻み・曲がって入る和音・サブベース・ピアノ"""
    D.set(b, KD[i % 4], SD[i % 4], HD[i % 4]); sub(b, SUBD[i % 4]); chord(CHD, b, PCH[i % 4], 69)
    if i % 2 == 0: chord(BEND, b, "X-------o-------", 64)
    pno(b, "x.o.x.o.x.o.x.o." if big else "x---o---x---o---", "x-------x-------", 66)
    if S.chords[b].startswith("Bb"): shards(b, 2.0, 6, 72)                     # 調の外の B♭: ガラスのかけらがいちばん多く落ちる
    elif i % 4 == 3: shards(b, 3.0, 4, 58)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "サビ0":                                                    # ガラスが割れて、すぐ全員でサビ
        full(b, i)
        if i == 0: smash(b, 0, 110); CRASH(b); FXB.add(b, 0, "impact", 2)
        if last: put_bar(D, b, dict(k="X.....X.X.......", s="....X...X.X.XXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "down", 2)
    elif n in ("A1", "A2"):                                            # A: ペダルの D の上で、はじく和音とエレピ。9小節めから8ビート
        chord(PLK, b, ("x..x..x...x.....", "..x..x..x...x...", "x..x..x...x..x..", "..x..x..x.....o.")[i % 4], 69)
        sub(b, "X-------x-------" if i < 8 else SUBD[i % 4]); KL.bar(b, vg("x-------x-------", lambda q: low(b, 43)))
        if n == "A1" and i < 4: D.set(b, "X.........X.....", NO, "..x...x...x...x.")
        elif i < 8: GB.drums(D, b, i)
        else: D.set(b, KD[i % 4], SD[i % 4], HD[i % 4]); chord(KEYS, b, "o-------o---o---", 62)
        if i == 7: FXB.add(b, 2, "rev", 2)
        if last: put_bar(D, b, dict(k="X.....X.X.......", s="....X...X.X.XXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 0, "riser", 4)
    elif n == "サビ1":
        full(b, i)
        if i == 0: CRASH(b); FXB.add(b, 0, "impact", 2); shards(b, 0.0, 6, 80)
    elif n == "サビ半":                                                 # 半分の速さ: キックは1拍め、スネアは3拍め。5小節めからは、かけらとシンクのリードが答える
        D.set(b, "X.........X.....", "........X.......", "x.x.x.x.x.x.x.x."); sub(b, "X---------x-----"); chord(BEND, b, "X---------------", 64); chord(PADS, b, "x---------------", 62)
        if i >= 4: shards(b, 0.0, 8, 66 + 2 * i); LEAD.bar(b, mv(("R:2 3:0.5 5:0.5 1':1!", "7:2 R:2", "R:2 4:0.5 6:0.5 2':1!", "1':1.5 R:0.5 5:2")[i - 4], 4, 70))
        if last: D.set(b, "X...............", "........x.x.XXXX", NO); FXB.add(b, 2, "rev", 2)
    elif n == "静か1":                                                 # 夜: ベルとパッドとピアノだけ。かけらが1つずつ
        chord(PADS, b, "x---------------" if i % 2 == 0 else "o---------------", 62); pno(b, "o-------o-------" if i % 2 == 0 else "o---------------", "x---------------", 64)
        if i in (1, 5): shards(b, 2.0, 2, 44)
        if i == 7: FXB.add(b, 0, "riser", 4); D.set(b, NO, "........o.o.x.xX", NO)
    elif n == "ドロップ":                                               # 声の切れはしが芯を歌う。厚いノコギリ波の 3・3・2・4つ打ち・2本のベース
        D.set(b, K4[i % 4], SD[i % 4], HO[i % 4]); sub(b, SUBD[i % 4]); lbass(b, ("X--X--X-X--X--X-", "X--X--X-X-x-X-r-", "X--X--X-X--X--X-", "X--X--X-..x-X-r-")[i % 4])
        chord(SUP, b, PCH[i % 4], 66); CHOP.bar(b, mv(HOOK[i], 4, 80))
        if i % 4 == 0: CRASH(b); FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i == 0: smash(b, 0, 96)
        if S.chords[b].startswith("Bb"): shards(b, 2.0, 6, 74)
    elif n == "ソロ":                                                   # シンクのリードが芯を変えて弾く。スタブの刻み
        D.set(b, KD[i % 4], SD[i % 4], HD[i % 4]); sub(b, SUBD[i % 4]); chord(STB, b, ("x..x..x.........", "x..x..x...x.x...", "x..x..x.........", "x..x..x...x..x..")[i % 4], 66)
        LEAD.bar(b, mv(SOLO[i], 4, 76)); chord(PADS, b, "o---------------", 62)
        if i == 0: CRASH(b)
        if last: put_bar(D, b, dict(k="X...............", s="....X...X.X.XXXX", h=NO, t=NO, c=NO)); FXB.add(b, 2, "down", 2)
    elif n == "新しい歌":                                               # 3人の足音: ブレイクビート・エレピの刻み・はじく和音
        GB.drums(D, b, i); sub(b, ("X-----x---x-----", "X-------x-----x-")[i % 2]); chord(KEYS, b, ("x--o--x---o-x---", "o-x---x--o--x---")[i % 2], 62)
        if i >= 6: chord(PLK, b, "..x..x..x...x...", 69)
        if i in (6, 7): KL.bar(b, vg("x-x.x-x.x-x.x-x.", lambda q: low(b, 43)))                     # 「三つの足音」: 左手が足音のように刻む
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "静か2":                                                 # いちばん静か: ピアノと歌だけ → 7小節め（B♭）でかけらが落ちる → ベルとパッド
        pno(b, "x---------------" if i < 6 else "x-------x-------", "x---------------", 62)
        if i >= 6: chord(PADS, b, "o---------------", 60)
        if i == 6: shards(b, 0.0, 8, 60)
        if i >= 8: sub(b, "x---------------")
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "立ち上げ":                                               # 3・2・1: スネアが細かくなり、和音の刻みが強くなっていく
        sub(b, "X-------X-------"); chord(CHD, b, ("o--o--o-o--o--o-", "o--o--o-o--o--o-", "x--x--x-x--x--x-", "x--x--x-x--x--x-", "x-x-x-x-x-x-x-x-", "x-x-x-x-x-x-x-x-", "X-x-X-x-X-x-X-x-", "X-X-X-X-X-X-X-X-")[i], 69)
        D.set(b, "X...X...X...X...", ("....X.......X...", "....X.......X...", "..X...X...X...X.", "..X...X...X...X.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx", "X.X.X...........")[i], "x.x.x.x.x.x.x.x." if i < 7 else NO)
        if i == 4: FXB.add(b, 0, "riser", 4)
        if i == 6: FXB.add(b, 0, "riser", 4)
        if last: CHOP.bar(b, mv("R:2 5:0.5! R:0.5 3:0.5! R:0.5", 4, 90)); FXB.add(b, 2, "rev", 2)               # 「3・2・1」: 2つの声で
    elif n == "サビ2":
        full(b, i, i >= 8)
        if i in (0, 8): CRASH(b); FXB.add(b, 0, "impact", 2)
        if i == 0: smash(b, 0, 100)
        if i == 7: D.S[b] = "....X...X.X.XXXX"
        if last: put_bar(D, b, dict(k="X...............", s="....X...........", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "down", 2)
    elif n == "サビ3":                                                  # 別の和音のサビ: いちばん大きい。厚いノコギリ波も重なり、最後は B♭→C→D で上がる
        full(b, i, True); chord(SUP, b, "x---------------" if i % 2 == 0 else "o---------------", 66)
        if i in (0, 8): CRASH(b); FXB.add(b, 0, "impact", 2); smash(b, 0, 90 if i == 0 else 80)
        if i >= 12: LEAD.bar(b, mv(("3:1 5:1 6:1 1':1", "2':2 1':1 b6:1", "b7:1.5 1':0.5 2':2", "3':4!")[i - 12], 4, 72))
        if i == 15: shards(b, 0.0, 8, 84); FXB.add(b, 0, "kira", 2)
    elif n == "早口":                                                   # 報告: ブレイクビート・サブベース・スタブ。8小節めで一度止まる
        GB.drums(D, b, i); sub(b, ("X-----x---x-----", "X-----x-....x---")[i % 2]); chord(STB, b, ("x.......x.......", "....x.......x...")[i % 2], 64)
        if i >= 8: chord(KEYS, b, "o---o---o---o---", 62)
        if i == 7: D.set(b, "X...............", NO, NO)
        if i == 12: FXB.add(b, 0, "riser", 4)
        if last: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.XXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 0, "riser", 4)
    elif n == "終わり":                                                 # シンクのリードのソロ → 最後の小節で、始まりと同じガラスと D の和音にもどって止まる
        if not last:
            D.set(b, KD[i % 4], SD[i % 4], HD[i % 4]); sub(b, SUBD[i % 4]); chord(CHD, b, PCH[i % 4], 69); LEAD.bar(b, mv(SOLO[i], 4, 76))
            if i == 0: CRASH(b); FXB.add(b, 0, "impact", 2)
            if i == 6: D.S[b] = "....X...X.X.XXXX"
        else:
            smash(b, 0, 110); put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="c" + "." * 15)); sub(b, "X---------------"); chord(CHD, b, "X---------------", 69)
            chord(BEND, b, "X---------------", 64); LEAD.bar(b, mv("3:0.5 5:0.5 1':3!", 4, 80)); shards(b, 1.0, 8, 70)
FXB.write()
S.fade_out = 0
S.desc = ("仮: NIKKE のラプラスの曲（名前・ゲームの言葉は歌詞に入れない）。重音テト（キュート）のポップな Kawaii future bass（150・ニ長調・約4分16秒）。"
          "呼ばれたらガラスを割って飛びこむ人の歌。ガラスが割れる音からすぐサビで始まり、同じガラスと最初の和音にもどって終わる。"
          "場面の並び・長さ・旋律の句の形・始まり方・終わり方・リズムの取り方は、くじ（form_dice.py・種 121710）。シンセと効果音（窓ガラス・かけら）は自作")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, TETO_VOICES
path = _sys.argv[1]
LYR_SC = ("サビ0", "A1", "サビ1", "サビ半", "静か1", "新しい歌", "静か2", "サビ2", "A2", "サビ3", "早口")
if VOCAL:                                                              # 調声（この曲用）: キュートの1種類。サビは頭をしゃくって強く、A と早口はまっすぐ短く。静かな場面は弱く、のばす音だけゆらす
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]; on = abs(x["pos"] % 1) < 1e-6
        if k == "verse":
            if x["head"]: mk += "/"
            elif L_ <= 0.25: mk += "?"
            if x["tail"] and L_ >= 1: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "!/"
            elif up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k == "bridge":
            if L_ <= 0.5 and not on: mk += "?"
            if x["tail"] and L_ >= 0.75: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 16, "bridge": 10, "outro": 10, "intro": 8, "drop": 8, "break": 8},
                 scoop=0.14, slash=0.4, vib_min_beats=1.0, vib_start=0.4, auto=0.45, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": -0.02, "chorus": 0.14, "bridge": -0.22, "outro": -0.1}
    soft = {"サビ半": 0.0, "早口": -0.02}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if n_ not in LYR_SC: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = soft.get(n_, base[k_]) + (0.04 if n_ == "サビ3" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.26} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ != "サビ半"]
    save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    _hs = [x for x in [("サビ3", 8, 16, KA)] if x[0] in SC]
    if _hs: harmony(path, S, _hs, steps=2, vol=0.2)                    # 最後のサビの後半だけ、3度下の声
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; new = []                                   # 声の3つ重ね: キュートの本線に、同じ旋律のクリア（少し左）とウィスパー（少し右）を小さく
    for v_, vol_, pan_, rate_, hp_ in (("clear", 0.32, -0.2, 5.6, 0.9), ("whisper", 0.26, 0.2, 5.3, 0.85)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_])); lay.update({"volume": vol_, "vibratoRate": rate_, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.3, "pan": pan_}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]; main["reverb"] = 0.28
    save(path, js)
js = load(path); drum_center(js)
GM.apply(js); js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if "サブベース" in p_.get("role", "") or "シンセベース" in p_.get("role", ""): p_["lockToKick"] = True
    if p_.get("instrument") in ("kick", "snare", "hihat", "crash", "tom"): p_["volume"] = round(p_["volume"] * 0.8, 4)
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
