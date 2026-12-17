# U17-05「ヴィランズ・パレード」（仮）Villains' Parade — NIKKE のドレイクの曲（2026-12-18 人間「曲名を変えよう。カタカナが良い」→「ヴィランズ・パレード」。もとは「わるものの言いわけ」）。名前・ゲームの言葉は歌詞に入れない。ポップな Kawaii future bass（ダークで、楽しそうな悪の幹部）。
# 2026-12-17 人間「次ミシリスの主要部隊」→「作ろう。ポップなkawaiiフューチャーベースで」→ 旋律・アレンジ・ミックスの見直し（スケッチ1〜7）→「これで作ろう」→「作り始めて」
#   スケッチ7（u17_drake_sketch.py DARK=7）の音・テンポ・表情で1曲にする。歌詞の「発表します」は小さい「っ」が入るので「お知らせします」に直した。
# 物語: 悪役になりたくて黒いマントで街を見おろす。でも作戦は、いつも誰かを助けて終わる。仲間の記憶を消されそうになったとき、悪い子は言うことをきかずに、二人を忘れなかった。
# 156・ハ短調・176小節（約4分31秒）。形: くじ（form_dice.py --skeleton 121722 262 128 → 156 に上げたので場面を少しずつのばした）。
#   始まり＝和音を1回鳴らしてすぐ、ささやく語り／終わり＝楽器が抜けていき、歌の「ふふ」だけが残る（くじの「テンポを落とす」はレゼの曲と同じになるので変えた）
# この曲だけのもの: 自作の効果音 kfbVillainFx（マントの「ばさっ」・指の「ぱちん」）／ほくそ笑む同じ音の刻み・半音上で同じ形・3連の笑い／C の上の D♭（♭II）
# 音（スケッチ6・7と同じ）: 主役＝シンクのリード＋明るく厚い主役／和音＝厚いノコギリ波を16分で細かく切る（キックで沈む）／うなるベース・サブベース・低いシンセベース／
#   きらっとはじく音・声の切れはし（左右）・オルゴール・エレピの裏打ち・きらめき／空間系＝音程が落ちるパッドとぼやけたサインのプラックのセット・息の層
# 楽器の表情（2026-12-17 決まり）: expr_lib で、のばす音は小さく・ふくらませて入る・速い音はつなげる、など
from kp10_lib import *
import os as _os, sys as _sys, re as _re, copy as _copy
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")
BPM = 156
S = Song("99", "u17-05-drake-excuse", "ヴィランズ・パレード（仮）", "Villains' Parade", BPM, 4, "C", "minor", "ポップな Kawaii future bass（156・ハ短調・悪の幹部）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.06"
KA = Key("C", "minor")
D8 = ["Cm9", "Db/C", "Bdim7", "Abmaj7#11", "Cm9", "Db/C", "Fm6", "G7b9"]
D16 = D8 + D8[:6] + ["Gb7", "G7b9"]
CH = [("語り", "intro", ["Cm9", "Cm9", "Db/C", "G7b9"]),
      ("ドロップ1", "drop", D16), ("フック", "drop", D8),
      ("B", "verse", ["Abmaj7", "G7b9", "Cm9", "Bbm6", "Abmaj7", "Fm6", "Dbmaj7", "G7b9", "Abmaj7", "Bdim7", "Gsus4", "G7b9"]),
      ("サビ1", "chorus", D16), ("A1", "verse", ["Cm9", "Db/C"] * 2), ("A倍", "verse", ["Cm9", "Db/C"] * 4),
      ("A2", "verse", ["Cm9", "Db/C", "Cm9", "Abmaj7#11"] * 3), ("新しい歌", "pre", ["Abmaj7", "Bb6", "Cm9", "Cm9", "Abmaj7", "Bb6", "Gsus4", "G7b9"]),
      ("サビ2", "chorus", D16), ("止まる", "break", ["G7b9", "G7b9"]),
      ("静か", "bridge", ["Cm9", "Abmaj7", "Fm6", "G7b9"] * 3 + ["Cm9", "Abmaj7", "Dbmaj7", "G7b9"]),
      ("ドロップ2", "drop", D16), ("サビ3", "chorus", D16), ("サビ新", "chorus", D8),
      ("終わり", "outro", ["Cm9", "Db/C"] * 4 + ["Fm6", "G7b9", "Cm9", "Cm9", "Cm9", "Cm9"])]
if PREVIEW: CH = [c for c in CH if c[0] in PREVIEW.split(",")]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert PREVIEW or S.nb == 176, S.nb
S.keep_vocal_notes = True; S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3; S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝C4。テトの音域 A3〜F#5 の中で。B3〜F5） =================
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
_sing = SG.sing
SG.sing = lambda name, rows, start=0: _sing(name, rows, start) if name in SC else None
# 2026-12-18 人間「わるもの歌詞と曲の流れあってる？すんごい聴きにくいんだけど。」→「直して」
#   これまでは音の数だけ数えて型にはめていたので、言葉の途中で切れたり（「あくや・く」「わ・・た・・し」）、間があいたりしていた。
#   → 歌詞を言葉のまとまり（空白で区切る）ごとに置く。1つのまとまりは同じ細かさで続けて歌い、途中で休まない。
#   spec は、まとまりごとに「入る位置（16分で 0〜15）＋細かさ（s＝16分・e＝8分・d＝付点8分・q＝4分）」。最後の音は hold までのばし、そのあとが息つぎ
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
                nx = groups[gi + 1][0][0]; end = nx if nx - x <= 2 * u else x + u      # まとまりの間が近ければつなぎ、遠ければ切って休む
            else: end = max(hold, x + 1)
            pat[x] = "x"
            for q in range(x + 1, min(end, 16)): pat[q] = "-"
    return ("".join(pat), deg, kana)
SG.sing("語り", [row("こんやの よていを", "1 1 1 b3 1 1 #7, 1", "0s 6e"), row("おしらせ します", "b2 b2 b2 b3 b2 1 #7,", "2e 10s"),
                row("このまち ぜんぶ", "b2 b2 b2 1 b2 4 b3", "0s 6e"), row("いただきます", "1 b3 2 1 #7, 1", "2e", 15)])
SG.sing("ドロップ1", [R_] * 6 + [row("ふふ", "5 5", "12s"), row("ふふふ", "b6 5 b3", "12s", 15)] + [R_] * 8)
SG.sing("B", [row("くろい まんとを", "5 5 5 b6 5 b3 1", "0e 6e"), row("ひるがえし", "#7, 2 4 b3 2", "3e"), R_,
              row("びるの うえから", "4 4 4 5 4 b2 b7,", "0e 6e"), row("みおろせば", "1 b3 5 b6 5", "3e"), R_,
              row("ないてる こが", "b6 b6 4 b2 4 b3", "0e 10e"), row("ひとり いた", "#7, 2 4 b6 5", "2e 10e"), R_,
              row("しかたない から", "b6 b6 b6 4 2 #7, 2", "0s 6e"), row("てを かした", "1 2 4 5 5", "2e 8e"), R_])
C1 = [("あくやく だから", "5 5 5 b7 5 b3 4", "0s 6e"), ("ゆるさない", "b6 b6 b6 1' b6", "3e"),
      ("わたし いがいが", "#7, 2 4 b6 #7 b6 4", "0e 6e"), ("なかせるのわ", "1' b6 5 2 b3 1", "2e"),
      ("このまちの", "5 5 5 b7 1'", "3e"), ("なみだわ ぜんぶ", "b6 b6 b6 1' b2' 1' b6", "0e 10s"),
      ("わたしが", "1' 1' b6 4", "6e"), ("ぬすんで いく", "2 4 b6 #7 2' 1'", "0e 10e"),
      ("くろい りぼんで", "5 5 5 b7 5 b3 4", "0s 3e"), ("しばり あげて", "b6 b6 b6 1' b6 4", "2e 8e"),
      ("あさが くるまで", "#7, 2 4 b6 #7 b6 4", "0e 6e"), ("かえさない", "1' b6 5 2 1", "3e"),
      ("わらいごえ だけ", "5 5 5 b7 1' 2' b3'", "0s 6e"), ("そらに まいて", "b3' 2' 1' b7 b6 4", "2e 8e"),
      ("ほら", "b7 b5", "6e"), ("また きえていく", "2 4 b6 #7 2' 1' #7", "0e 4e", 15)]
cho = lambda L: [row(*x) for x in L]
SG.sing("サビ1", cho(C1)); SG.sing("サビ2", cho(C1))
SG.sing("A1", [row("たすけた なんて", "5 5 4 b3 2 1 2", "0s 6e"), row("いわないで", "b2 b2 1 #7, 1", "3e"), row("ただの", "5 b3 1", "6e"), row("きまぐれ", "b2 1 #7, 1", "0e", 12)])
SG.sing("A倍", [row("みちに まよう", "1 1 b3 1 #7, 1", "0e 6e", 12), row("おばあさん", "b2 b2 b3 b2 1", "2e", 12),
                row("にもつを かかえ", "1 1 1 b3 4 b3 1", "0s 6e", 12), row("いえまで つれてく", "b2 b2 b2 b3 b2 1 #7, 1", "0s 6e"),
                row("これも さくせん", "1 1 b3 b3 4 b3 1", "0s 4e", 12), row("しんよう させて", "b2 b2 4 b3 b2 1 #7,", "0s 6e", 12),
                row("あとで", "5 4 b3", "6e"), row("ぜんぶ いただくの", "b2 b2 b2 1 #7, 1 2 1", "0s 4e")])
SG.sing("A2", [row("となりの ぎしわ", "5 5 5 4 b3 4 5", "0e 8e"), row("ためいき ついて", "b6 b6 b6 5 4 b3 2", "0s 6e"),
               row("また いいことを", "5 5 b7 b7 5 4 5", "0e 4e"), row("したねと わらう", "b6 4 b6 1' b6 5 4", "0s 6e"),
               row("ちがう", "1' b7 5", "6e"), row("これわ けいかくの", "b6 b6 b6 4 b2 4 b3 2", "0s 4e"),
               row("ほんの", "5 4 b3", "6e"), row("はじまりに すぎないの", "b6 5 4 b3 2 1 2 b3 2 1", "0s 6e", 15),
               row("あのひと みたいな", "5 5 5 b7 1' b7 5 4", "0s 6e"), row("まぶしい ひかり", "b6 b6 1' b2' 1' b6 4", "0e 8e"),
               row("あこがれて なんか", "5 5 b7 1' 2' 1' b7 5", "0s 6e"), row("いないん だから", "b6 5 4 b3 2 b3 1", "0e 8e", 15)])
SG.sing("新しい歌", [row("さんにん ならんで", "1 b3 5 b6 5 b3 4 5", "0s 6e"), row("あるく よる", "4 5 b7 1' b7", "2e 10e"),
                     row("わたしだけ", "5 b3 1 b3 5", "3e"), row("かげを えらぶ", "1' b7 5 b3 4 5", "0e 8e"),
                     row("ひかりの よこにわ", "1 b3 5 b6 1' b7 b6 5", "0s 6e"), row("かげが いる", "4 5 b7 1' 2'", "2e 10e"),
                     row("それが", "1' 2' 5", "6e"), row("わたしの いばしょ", "2 #7, 2 4 b6 5 4", "0e 8e", 15)])
SG.sing("静か", [row("いつか", "5 b3 1", "8e"), row("だれかが", "1 b3 5 b3", "8e", 15), row("わたしの", "4 b6 5 4", "8e", 15), row("なかから", "2 4 b6 5", "8e", 15),
                 row("ふたりの", "b3 5 b7 5", "8e", 15), row("なまえを", "1' b6 5 b3", "8e", 15), row("けそうと", "4 4 b3 2", "8e", 15), row("したとき", "#7, 2 4 2", "8e", 15),
                 row("わるいこわ", "5 5 b3 4 5", "6e"), row("いうことを", "1' b6 5 b3 1", "6e"), row("きかないの", "4 b6 4 b3 2", "6e"), row("だから", "#7, 2 4", "8e"),
                 row("わすれて", "5 b7 1' b7", "8e", 15), row("あげない", "b6 5 b3 1", "8e", 15), row("けして", "b6 4 b2", "8e"), row("わすれない", "#7, 2 4 b6 #7", "6e")])
C3 = [("あくやく だから", "5 5 5 b7 5 b3 4", "0s 6e"), ("ゆるさない", "b6 b6 b6 1' b6", "3e"),
      ("わたしの なかまを", "#7, 2 4 b6 #7 b6 4 2", "0s 6e"), ("けすなんて", "1' b6 5 2 1", "2e"),
      ("このまちの", "5 5 5 b7 1'", "3e"), ("おもいで ぜんぶ", "b6 b6 b6 1' b2' 1' b6", "0e 10s"),
      ("わたしが", "1' 1' b6 4", "6e"), ("ぬすんで まもる", "2 4 b6 #7 2' 1' #7", "0e 8e"),
      ("だれにも", "b3' b3' 2' 1'", "0e", 10), ("あげない", "b2' 1' b6 4", "6e"),
      ("わたしの", "2' 2' #7 b6", "0e", 10), ("たからもの", "1' b6 5 2 1", "4e"),
      ("むねの おくの", "5 5 b7 1' 2' b3'", "0s 6e"), ("きんこの なか", "4' 4' b3' 1' b7 b6", "0e 10e"),
      ("かぎわ", "b7 b5 b7", "6e"), ("わたしが もつ", "2 4 b6 #7 2' 1'", "0e 10e", 15)]
SG.sing("サビ3", cho(C3))
SG.sing("サビ新", [row("ほめられ ても", "1 b6 5 b3 2 1", "0e 8e"), row("こまるのよ", "b2 b7 b6 4 b3", "3e"),
                  row("ありがとう なんて", "#7, b6 b6 4 2 #7, 2 4", "0s 6e"), row("にあわない", "1 b6 5 b3 1", "2e"),
                  row("あくやくわ", "1 b6 5 b3 4", "3e"), row("せなかで わらう", "b2 b7 b6 b6 4 b3 b2", "0e 8e"),
                  row("つぎの あくじの", "1 b6 b6 4 b3 2 1", "0s 3e"), row("じゅんびちゅう", "2 4 b6 #7 1'", "4e", 15)])
SG.sing("終わり", [row("こんやの よていを", "1 1 1 b3 1 1 #7, 1", "0s 6e"), row("へんこう します", "b2 b2 b2 b3 b2 1 #7,", "2e 10s"),
                  row("まちの どこかで", "5 5 4 b3 4 5 b3", "0e 6e"), row("なくこえが した", "b6 b6 4 b2 4 b3 2", "0s 6e"),
                  row("しかたない から", "5 5 b7 1' b7 5 4", "0s 6e"), row("とんでいく", "b6 4 b6 1' b6", "3e"),
                  row("これわ わるだくみ", "5 5 b7 1' 2' b3' 2' 1'", "0s 4e"), row("ほんとだよ", "b2' 1' b6 4 b3", "3e"),
                  row("まんとの すそを", "1' b6 4 b6 1' b6 4", "0e 8e"), row("なびかせて", "#7 2' 1' b6 5", "3e"),
                  row("わらいごえ だけ", "5 b3 1 b3 5 b3 1", "0s 6e"), row("のこしてく", "1 #7, 1 b3 1", "3e", 15), R_,
                  row("ふふ", "5 5", "6e", 8)])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
SPC = lambda mix, size, pre, lc, wide: [{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.1, "predelay": pre, "lowcut": lc}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
LEAD = NEW("主役のシンセ（シンクのリード）", "kfbLiveSync", 0, 0.0, SPC(0.3, 3.4, 35, 400, 0.35), humanTiming=0.1)
L2 = NEW("主役の重ね", "kfbKawaiiBrightLead", -7, -0.1, PL(0.24, 2.4, 250, 0.4))
CHD = [NEW(f"和音{i + 1}", "kfbLiveSuper", -6, (0.3, -0.3, 0.12, -0.12)[i], PL(0.2, 2.0, 200, 0.7), duck=0.8, humanTiming=0.0) for i in range(4)]
STB = [NEW(f"スタブ{i + 1}", "kfbLiveStab", -9, (-0.3, 0.3, 0.0)[i], PL(0.2, 2.0, 220, 0.4), duck=0.3, humanTiming=0.0) for i in range(3)]
PLK = NEW("きらっとはじく音（ほくそ笑む刻み）", "kfbKawaiiPluck", -5, 0.3, PL(0.24, 2.4, 250, 0.4))
CHL = NEW("声の切れはし（左）", "kfbKawaiiChop", -3, -0.55, PL(0.25, 2.4, 220, 0.2)); CHR = NEW("声の切れはし（右）", "kfbKawaiiChop", -3, 0.55, PL(0.25, 2.4, 220, 0.2))
CH2 = NEW("声の切れはし（ドロップ）", "kfbKawaiiChopNa", -3, 0.15, PL(0.26, 2.4, 220, 0.3))
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.0)
GRW = NEW("うなるベース", "kfbKawaiiGrowl", -3, 0.0, PL(0.08, 1.0, 120, 0.2), humanTiming=0.0)
LB = NEW("シンセベース（暗い層）", "kfbLiveBass", -9, 0.0, [], humanTiming=0.0)
MB = NEW("オルゴール（対旋律）", "kfbKawaiiMusicBox", -4, 0.35, PL(0.3, 3.0, 300, 0.5))
EP = [NEW(f"エレピ{i + 1}", "kfbLiveKeys", -8, (-0.2, 0.2, 0.0)[i], PL(0.2, 2.0, 200, 0.4), humanTiming=0.3) for i in range(3)]
SP = NEW("きらめき", "kfbKawaiiSparkle", -7, -0.25, PL(0.3, 3.0, 400, 0.7))
FP = [NEW(f"音程が落ちるパッド{i + 1}", "kfbVelocityFallPad", -10, (-0.6, 0.6, 0.0)[i], SPC(0.5, 4.6, 40, 450, 0.95), duck=0.5, humanTiming=0.0) for i in range(3)]
HZ = NEW("ぼやけたサインのプラック", "kfbHazySinePluck", -7, 0.0, SPC(0.48, 4.2, 30, 500, 0.9))
AIR = NEW("息の層", "kfbLiveAir", -15, 0.0, SPC(0.55, 5.0, 50, 600, 1.0), duck=0.4)
VFX = NEW("効果音（マント・指）", "kfbVillainFx", -2, 0.0, [{"type": "plate", "mix": 0.16, "size": 2.0, "tone": 0.0, "predelay": 10, "lowcut": 300}], humanTiming=0.0, keepBreak=True)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・低く落ちる・下がる）", 0.06, 0.1, 0.25), FXT("効果音の重ね2（逆回し・きらめき）", 0.05, -0.15, 0.3)])
CAPE, SNAP = "C4", "D4"

def ev(tr, t, L, note, vel): tr.ev.append((t, L, f"{N(note) if isinstance(note, int) else note}:{L:g}%{max(1, min(127, int(vel)))}"))
def line(tr, t, s, oct=4, vel=76):
    toks = s.split(); marks = [("!" if x.endswith("!") else "?" if x.endswith("?") else "") for x in toks]
    out = KA.mel(" ".join(x.rstrip("!?") for x in toks), oct=oct).split(); tot = 0
    for x, m in zip(out, marks):
        nm, L = x.split(":")[0], float(x.split(":")[1]); tot += L
        if nm != "R": tr.ev.append((t, L, f"{nm}:{L:g}%{110 if m == '!' else 46 if m == '?' else vel}"))
        t += L
    assert abs(tot - 4) < 0.01, (s, tot)
    return t
def steps(trs, b, pat, center, vmap={"X": 104, "x": 70, "o": 44}, gate=None):
    va = sorted(voice(S.chords[b], center, len(trs))); i = 0
    while i < 16:
        c = pat[i]
        if c in vmap:
            L = 1
            while i + L < 16 and pat[i + L] == "-": L += 1
            for j, tr in enumerate(trs): ev(tr, b * 4 + i * 0.25, gate or L * 0.25, va[j], vmap[c] - 3 * j)
            i += L
        else: i += 1
def bpc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def subn(b): return 36 + ((bpc(S.chords[b]) - 36) % 12)
def kick_sub(b, kp, vel=100):
    j = 0
    while j < 16:
        if kp[j] == "X":
            L = 1
            while j + L < 16 and kp[j + L] == ".": L += 1
            ev(SUB, b * 4 + j * 0.25, min(L, 3) * 0.25, subn(b), vel); j += L
        else: j += 1
def growl332(b, oct_move=False):
    if oct_move:
        for st, oc, v in ((0, 0, 110), (2, 12, 80), (3, 0, 90), (6, 12, 100), (8, 0, 110), (10, 12, 80), (11, 0, 90), (14, 7, 100)): ev(GRW, b * 4 + st * 0.25, 0.14, subn(b) + 12 + oc, v)
    else:
        for st in (0, 3, 6, 10, 13): ev(GRW, b * 4 + st * 0.25, 0.14, subn(b) + 12, 90 if st in (0, 6) else 66)
def pedal(b, cut_back=False, tail=False):
    for st, v in zip(range(16), "x.oox.oo..x.oo.o"):
        if v != "." and not (cut_back and st >= 8) and not (tail and st < 12): ev(PLK, b * 4 + st * 0.25, 0.2, "G5", {"x": 70, "o": 42}[v])
def kime(b, vel=110):
    """全員で 3・3・2 の同じ所を強く打つ。最後の半拍は無音"""
    va = sorted(voice(S.chords[b], 67, 4))
    for st in (0, 3, 6, 10, 12):
        for j, tr in enumerate(CHD): ev(tr, b * 4 + st * 0.25, 0.12, va[j], vel)
        ev(SUB, b * 4 + st * 0.25, 0.2, subn(b), vel); ev(GRW, b * 4 + st * 0.25, 0.12, subn(b) + 12, vel)
    D.set(b, "X..X..X...X.X...", "X..X..X...X.X...", "X..X..X...X.X...")
def fpad(b, v="x"): steps(FP, b, v + "-" * 15, 64)
def air(b): ev(AIR, b * 4, 4, sorted(voice(S.chords[b], 72, 3))[-1], 50)
def hazy(b, beats=(0.5, 2.75)):
    va = sorted(voice(S.chords[b], 79, 4))
    for bt, idx in zip(beats, (3, 1)): ev(HZ, b * 4 + bt, 1.5, va[idx], 56)
def answer(b):
    va = sorted(voice(S.chords[b], 84, 4))
    for k, idx in enumerate((3, 1)): ev(MB, b * 4 + 3 + k * 0.25, 0.25, va[idx], 68 - 10 * k)
def chops(b):
    for k in range(4): ev(CHL if k % 2 == 0 else CHR, b * 4 + 3 + k * 0.25, 0.2, "C5" if k < 3 else "G5", 66 + 8 * k)
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
HR = ("x.xox.xoxxxox.xo", "x.xox.xox.xoxxxx", "x.xox.xoxxxox.xo", "xxxxxxxxXxXxXXXX")
PCH = ("X..x..x.........", "x..x..X...x.x...", "X..x..x...o.o...", "x--x--x-........")
# 主役のシンセのフック（スケッチと同じ。1＝C4 / 前半6小節は1オクターブ上）
HK = ["1:0.25! 1:0.25 R:0.25 1:0.25 R:0.5 b3:0.25 2:0.25 1:0.5 #7,:0.5 1:1", "b2:0.25! b2:0.25 R:0.25 b2:0.25 R:0.5 4:0.25 b3:0.25 b2:0.5 1:0.5 #7,:1",
      "R:0.25 #7,:0.25 2:0.25 4:0.25 b6:0.75! #7:0.25 b6:0.5 4:0.5 2:0.5 R:0.5", "1':0.333! b6:0.333 5:0.334 2:0.333 b3:0.333 1:0.334 b6,:1.5 R:0.5",
      "5:0.25! 5:0.25 R:0.25 5:0.25 R:0.5 b7:0.25 b6:0.25 5:0.5 #4:0.5 5:1", "b6:0.25! b6:0.25 R:0.25 b6:0.25 R:0.5 1':0.25 b7:0.25 b6:0.5 5:0.5 4:1",
      "4,:0.125 b6,:0.125 1:0.125 2:0.125 4:0.125 b6:0.125 1':0.125 2':0.125 4':1.5! 2':0.5 1':0.5 b6:0.5",
      "b6':0.25! 5':0.25 4':0.25 2':0.25 #7:0.25 b6:0.25 5:0.25 4:0.25 2:0.25 #7,:0.25 R:0.5 5,:1"]
HK2 = HK[:6] + ["b5:0.25! b5:0.25 R:0.25 b5:0.25 R:0.5 b7:0.25 b6:0.25 b5:0.5 4:0.5 b2:1", "R:0.5 5,:0.25 5,:0.25 R:0.25 #7,:0.25 1:0.5! R:2"]
def hook_bar(b, i16, lead=True):
    s = (HK + HK2)[i16]; o = 5 if i16 % 8 < 6 else 4
    if lead: line(LEAD, b * 4, s, oct=o)
    if lead: line(L2, b * 4, s, oct=o, vel=66)
def glitch(tr, b):
    last = [e_ for e_ in tr.ev if b * 4 <= e_[0] < b * 4 + 3.25]
    if last:
        nm = last[-1][2].split(":")[0]
        for k in range(6): tr.ev.append((b * 4 + 3.25 + k * 0.125, 0.1, f"{nm}:0.1%{60 + 8 * k}"))

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "語り":                                                     # 和音を1回 → ささやく語り。空間系だけ。最後に指を「ぱちん」
        if i == 0: steps(CHD, b, "X---------------", 67, gate=2.0); fpad(b); ev(VFX, b * 4, 0.6, CAPE, 90)
        air(b)
        if i == 2: hazy(b)
        if last: ev(VFX, b * 4 + 3.5, 0.3, SNAP, 110); FXB.add(b, 0, "riser", 3)
    elif n in ("ドロップ1", "ドロップ2"):                                 # スケッチのフック。ドロップ2 はうなるベースが16分でうねり、声の切れはしが重なる
        i8 = i % 8; d2 = n == "ドロップ2"
        if i8 in (3, 7): kime(b); hook_bar(b, i)
        else:
            hook_bar(b, i); steps(CHD, b, PCH[i8 % 4], 67, gate=0.09); kick_sub(b, "X..X......X....." if i8 % 2 == 0 else "X..X......X..X..")
            growl332(b, oct_move=d2 or i >= 8)
            D.set(b, ("X..X......X....." if i8 % 2 == 0 else "X..X......X..X..") if not (d2 or i >= 8) else ("X..X......X..X.." if i8 % 2 == 0 else "X..X......X...X."), "........X......." if i8 % 4 != 2 else "........X.....o.", HR[i8 % 4])
            if not (d2 or i >= 8): pedal(b, i8 in (2, 7))
            if i8 in (0, 4): steps(STB, b, "........x.x...x.", 72)
        if i8 in (0, 4): fpad(b)
        air(b)
        if i % 4 == 0: CRASH(b) if i8 not in (3, 7) else None; FXB.add(b, 0, "impact", 2)
        if i in (0, 8): FXB.add(b, 0, "subdrop", 2)
        if i8 in (2, 6): chops(b); FXB.add(b, 2, "rev", 2)
        if i8 in (1, 5): glitch(LEAD, b)
        if d2 or i >= 8:
            va = sorted(voice(S.chords[b], 86, 4))
            if i8 not in (3, 7):
                for st, idx in zip((1, 4, 7, 9, 12, 15), (3, 0, 2, 1, 3, 2)): ev(SP, b * 4 + st * 0.25, 0.25, va[idx], 62)
        if i == 7 and n == "ドロップ1": ev(VFX, b * 4 + 3.5, 0.3, SNAP, 100)
    elif n == "フック":                                                  # オルゴールの答え・エレピの裏打ち・軽いドラム
        hook_bar(b, i, lead=(i % 2 == 0)); steps(EP, b, "..x...x...x...x.", 64); answer(b) if i % 2 == 1 else None
        kick_sub(b, "X.........X....."); D.set(b, "X.........X.....", "........X.......", "x.x.x.x.x.x.x.x.")
        if i % 4 == 0: fpad(b); hazy(b)
        if last: D.set(b, "X.........X.....", "........X...XXXX", NO); FXB.add(b, 2, "rev", 2)
    elif n == "B":                                                       # 3小節の句。音の種類を減らす: ベース・刻み・エレピ・パッド。3小節めにオルゴールが答える
        if i == 0: ev(VFX, b * 4, 0.6, CAPE, 96)
        ev(SUB, b * 4, 2.0, subn(b), 80); ev(LB, b * 4, 3.0, subn(b), 60)
        pedal(b, cut_back=(i % 3 != 2)); steps(EP, b, "x.....x.....x..." if i % 3 != 2 else "x---------------", 62)
        if i % 3 == 2: answer(b); hazy(b, (1.0,))
        D.set(b, "X.........X.....", "....o.......X...", "..x...x...x...x.")
        if i in (0, 6): fpad(b)
        if last: D.set(b, "X.......X.......", "....X...X.X.XXXX", "x.x.x.x........."); FXB.add(b, 0, "riser", 4)
    elif n in ("サビ1", "サビ2", "サビ3", "サビ新"):                      # サビ: 細かく切った和音・3・3・2 のうなるベース・刻み・左右の「ふふ」・4小節ごとのキメ
        i8 = i % 8; big = n == "サビ3"
        if i8 in (3, 7) and n != "サビ新": kime(b)
        else:
            steps(CHD, b, PCH[i8 % 4], 67, gate=0.09); kick_sub(b, "X..X......X....." if i8 % 2 == 0 else "X..X......X..X..")
            growl332(b, oct_move=big and i >= 8); pedal(b, tail=True)
            D.set(b, "X..X......X....." if i8 % 2 == 0 else "X..X......X..X..", "........X......." if n != "サビ新" else "....X.......X...", HR[i8 % 4] if n != "サビ新" else "x.x.x.x.x.x.x.x.")
            if i8 in (0, 4): steps(STB, b, "........x.x...x.", 72)
        if i8 in (0, 4): fpad(b)
        if i8 % 2 == 1: steps(EP, b, "..x...x...x...x.", 64)
        if i % 4 == 0 and not (i8 in (3, 7)): CRASH(b); FXB.add(b, 0, "impact", 2)
        if big:
            air(b); hazy(b) if i8 in (1, 5) else None
            va = sorted(voice(S.chords[b], 86, 4))
            if i8 not in (3, 7):
                for st, idx in zip((1, 4, 7, 9, 12, 15), (3, 0, 2, 1, 3, 2)): ev(SP, b * 4 + st * 0.25, 0.25, va[idx], 58)
        if i == 0 and n == "サビ1": ev(VFX, b * 4, 0.6, CAPE, 100)
        if last and n == "サビ2": FXB.add(b, 2, "down", 2)
        if last and n == "サビ3": FXB.add(b, 0, "riser", 4)
    elif n == "A1":                                                      # ベースとエレピだけ
        ev(LB, b * 4, 2.0, subn(b), 72); ev(SUB, b * 4, 1.5, subn(b), 80); steps(EP, b, "x--...x--...x---", 60)
        if last: D.set(b, NO, "............o.oX", NO)
    elif n == "A倍":                                                     # 早口: うなるベースが16分で切れる・まっすぐな4つ打ち
        growl332(b, oct_move=i >= 4); kick_sub(b, "X...X...X...X...")
        D.set(b, "X...X...X...X...", "....X.......X...", "..x...x...x...x." if i < 4 else "x.xxx.xxx.xxx.xx")
        if i % 2 == 1: steps(STB, b, "....x.......x...", 70)
        if last: D.set(b, "X...X...X.......", "....X...X.X.XXXX", NO); FXB.add(b, 2, "rev", 2)
    elif n == "A2":                                                      # エレピの裏打ち・刻み・サブ。1拍早く食って入る歌の下で、キックも食う
        steps(EP, b, "..x...x...x...x.", 63); pedal(b, tail=True); kick_sub(b, "X.......X.X.....")
        D.set(b, "X.......X.X.....", "....X.......X...", "x.x.x.x.x.x.x.x.")
        if i % 4 == 0: fpad(b)
        if i in (5, 11): ev(VFX, b * 4 + 3.5, 0.3, SNAP, 80)
        if last: D.set(b, "X.......X.......", "....X...X.X.XXXX", "x.x.x.x........."); FXB.add(b, 0, "riser", 4)
    elif n == "新しい歌":                                                 # 三人の夜: 息の層・パッド・ぼやけたプラック・オルゴール。少し明るく
        air(b); hazy(b); steps(EP, b, "x-----x-----x---", 60); ev(SUB, b * 4, 3.0, subn(b), 76)
        if i % 2 == 0: fpad(b)
        if i % 2 == 1: answer(b)
        D.set(b, "X.........X.....", "........X.......", "..x...x...x...x.")
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "止まる":                                                  # 指の「ぱちん」だけ
        if i == 0: ev(VFX, b * 4 + 1, 0.3, SNAP, 112)
        if i == 1: ev(VFX, b * 4 + 3, 0.6, CAPE, 70)
    elif n == "静か":                                                    # 音程が落ちるパッドとプラックだけ → 9小節めからサブ → 13小節めからエレピとキック
        if i % 2 == 0: fpad(b)
        hazy(b, (1.0, 3.0)); air(b) if i >= 4 else None
        if i >= 8: ev(SUB, b * 4, 2.0, subn(b), 70)
        if i >= 12: steps(EP, b, "x-----x-----x---", 58); D.set(b, "X.........X.....", NO, "..x...x...x...x." if i >= 14 else NO)
        if last: D.set(b, "X...X...X.......", "....X...X.X.XXXX", NO); FXB.add(b, 0, "riser", 4)
    elif n == "終わり":                                                  # 楽器が抜けていく → 最後は「ふふ」だけ
        if i < 4:
            steps(CHD, b, PCH[i % 4], 67, gate=0.09); kick_sub(b, "X..X......X....."); growl332(b); pedal(b)
            D.set(b, "X..X......X.....", "........X.......", HR[i % 4])
        elif i < 8: steps(EP, b, "..x...x...x...x.", 62); kick_sub(b, "X.........X....."); pedal(b, True); D.set(b, "X.........X.....", "........X.......", "x.x.x.x.x.x.x.x.")
        elif i < 12: ev(SUB, b * 4, 2.0, subn(b), 66); hazy(b); fpad(b) if i % 2 == 0 else None
        air(b) if i < 12 else None
        if i == 0: CRASH(b); ev(VFX, b * 4, 0.6, CAPE, 92)
        if i == 11: ev(VFX, b * 4 + 3, 0.6, CAPE, 70)
FXB.write()

# 楽器の表情（2026-12-17 決まり）
mark(LEAD, chain(RUN_LEGATO, LONG_DIM, SWELL_IN)); mark(L2, chain(RUN_LEGATO, LONG_DIM, SWELL_IN))
for tr in FP + [AIR]: mark(tr, lambda e: "<")
mark(HZ, lambda e: ">"); mark(MB, lambda e: ">" if e["L"] >= 0.25 else "")
mark(LB, lambda e: ">" if e["L"] >= 2 else "")
for tr in EP: mark(tr, lambda e: ">" if e["L"] >= 1 else "'" if e["L"] <= 0.25 else "")
S.fade_out = 0
S.desc = ("仮: NIKKE のドレイクの曲（名前・ゲームの言葉は歌詞に入れない）。重音テト（ウィスパー）のポップな Kawaii future bass（156・ハ短調・約4分31秒）。"
          "悪役になりたいのに、作戦はいつも誰かを助けて終わる人の歌。和音1回とささやく語りで始まり、楽器が抜けて「ふふ」だけ残って終わる。"
          "自作の効果音（マントの「ばさっ」・指の「ぱちん」）。形はくじ（種 121722）を 156 に合わせてのばした")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, TETO_VOICES
path = _sys.argv[1]
LYR_SC = ("語り", "ドロップ1", "B", "サビ1", "A1", "A倍", "A2", "新しい歌", "サビ2", "静か", "サビ3", "サビ新", "終わり")
if VOCAL:                                                                # 調声（この曲用）: ウィスパーの1種類。語りはまっすぐ小さく。サビは頭を強く、刻む同じ音は2つめから弱く。静かな場面はのばす音だけゆらす
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        same = x["prev"] is not None and x["midi"] == x["prev"]
        if k == "intro": return mk + "?"
        if k == "chorus":
            if x["head"]: mk += "!"
            elif same: mk += "?"
            if L_ >= 1: mk += "~"
        elif k in ("verse", "pre"):
            if x["head"]: mk += "/"
            elif same and L_ <= 0.25: mk += "?"
            if x["tail"] and L_ >= 1: mk += "~"
        elif k == "bridge":
            if x["tail"] and L_ >= 0.75: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 8, "chorus": 14, "bridge": 10, "outro": 8, "intro": 0, "drop": 0, "break": 0},
                 scoop=0.12, slash=0.35, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"intro": -0.3, "verse": -0.06, "pre": -0.02, "chorus": 0.12, "bridge": -0.2, "outro": -0.08, "drop": -0.1}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if n_ not in LYR_SC: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base.get(k_, 0) + (0.04 if n_ == "サビ3" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.24} for n_, b0, L_, k_ in S.scenes if k_ == "chorus"]
    save(path, js)
    voice_by_scene(path, S, {}, default="whisper")
    _hs = [x for x in [("サビ3", 8, 16, KA)] if x[0] in SC]
    if _hs: harmony(path, S, _hs, steps=2, vol=0.2)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 2026-12-17 人間「テトさんの声3重にして、調声して」: 重ねを小さな飾りから、聞いて分かる3つの声にする。
    #   真ん中＝ウィスパー（本線）・左＝クリア・右＝キュートを、ほぼ同じ大きさで重ねる。
    #   3つの声のビブラートの速さをそろえて、深さは重ねの2つを浅くする（速さがちがうと音がうねり、コーラスを掛けたような「きゅいんきゅいん」になる）。
    #   声ごとに音程のゆれ（humanPitch）を変えて、同じ人が3回歌ったような少しのずれを残す。
    #   語りと「静か」は、ささやきが主役なので重ねを引っこめる。サビは重ねを少し前に。
    main = js["vocals"][0]; new = []
    main["volume"] = 0.72; main["pan"] = 0.0; main["reverb"] = 0.24
    rng = {n_: (b0 * S.beats, (b0 + L_) * S.beats, k_) for n_, b0, L_, k_ in S.scenes}
    def lay_dyn(d0):
        out = []
        for t_, g_ in d0:
            k_ = next((k for a_, b_, k in rng.values() if a_ <= t_ < b_), "")
            out.append([t_, round(g_ + (-0.22 if k_ in ("intro", "bridge") else 0.05 if k_ == "chorus" else 0.0), 3)])
        return out
    for v_, vol_, pan_, hp_ in (("clear", 0.56, -0.32, 0.8), ("cute", 0.5, 0.32, 1.0)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_]))
        lay.update({"volume": vol_, "pan": pan_, "vibratoRate": main["vibratoRate"], "vibrato": 22, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.28,
                    "scoop": 0.08, "dynamics": lay_dyn(main["dynamics"])}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]
    js["vocalDouble"] = [{"from": a_, "to": b_, "amount": 0.12} for a_, b_, k_ in rng.values() if k_ == "chorus"]   # 3つ重ねたので、自動の二重は弱める
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["grooveFeel"] = "tight"; js["human"] = 0.3; js["lockToKick"] = True
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.9
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if "サブベース" in p_.get("role", "") or "シンセベース" in p_.get("role", ""): p_["lockToKick"] = True
    if p_.get("instrument") in ("kick", "snare", "hihat", "crash", "tom"): p_["volume"] = round(p_["volume"] * 0.8, 4)
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
