# U17-14「鉄の子守歌」（仮）Iron Lullaby — NIKKE のアブソルート（ウンファ）の曲（名前・ゲームの言葉は歌詞に入れない）。
# 2026-12-19 人間「次、NIKKE曲作りましょう。アブソリュートで」→（アブソルートのこと）1人1曲・眠れない辞書の曲調 →（歌詞と表）→「良い」
#   歌詞の直し（見せたあと、作る前に気づいた「っ」）: 「帰らなかった」→「帰らぬまま」・「顔を洗って」→「顔を洗い」・「結晶」→「水晶」・「朝になったら」→「朝が来たなら」（報告する）
# 物語: きつい言葉で後輩を鍛える人。昔、甘い言葉で送り出した部隊を全部失った。だから冷たい声で「ひとりも欠けずに帰れ」と言う。
#   友だちが手紙だけ残していなくなった傷と、終わらない悪夢。最後は「今夜だけは泣いてもいい」と、子守歌のように声をゆるめる。
# 眠れない辞書の形とバンド（左右のクリーンギター・指弾きのベース・ピアノ・素直な生ドラム）＋ Kawaii（ベルのフック・きらきらした和音・声のパッド）。音色はキャラクター曲どうしでそろえる（nikke_tone）。
# 118・イ短調。134小節（約4分33秒）。形の骨組みはくじ（tools/vt3/form_dice.py 種4 --skeleton）から、物語に合わせて直した。
# リズムの取り方: サビと早口は4つ打ちで押す。静かな場面（A・昔・手紙）は「3・3・2」。最後のサビは半分の速さ（ドラムを半分にする。テンポは変えない）。
# 8分音符だけにしない: 16分で食いこむ・付点・4分と2分の長い音・1小節まるごと休む。1音ずつ強い弱い・のばしながら小さく・ふくらませて入る。
# この曲だけの音（自作 kfbBoltFx）: 銃のボルトを引いて戻す「ガチャ・カシャ」（始まり）・手紙を開く音（手紙の場面）・遠くで金属が鳴る「キン」（悪夢・終わり）
# 始まり: ボルトの音 → いきなり全員でサビ。終わり: 歌なしのフックをくり返しながら、楽器が1つずつ抜けて消えていく → 「キン」。
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, copy as _copy
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 118

S = Song("99", "u17-14-eunhwa-lullaby", "鉄の子守歌（仮）", "Iron Lullaby", BPM, 4, "A", "minor", "眠れない辞書の形 × Kawaii（118・イ短調）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("A", "minor")
CHO = ["Am9", "F#m7b5", "Fmaj7", "E7sus4", "Dm9", "G/B", "Cmaj7", "E7"]                 # 2小節めに F#m7b5（調の外の F#・冷たい光）
AA = ["Am9", "Em7/G", "Fmaj7", "Dm9", "Am9", "Em7/G", "Fmaj7", "E7sus4"]
CH = [("始まり", "intro", ["Am9"]), ("サビ1", "chorus", CHO + ["Dm9", "Em7", "Fmaj7", "E7sus4"]),
      ("早口", "verse", ["Am9", "Am9", "Fmaj7", "G6", "Am9", "Am9", "Dm9", "E7sus4"]),
      ("昔", "bridge", ["Fmaj7", "Em7", "Dm9", "Cmaj7/E", "Fmaj7", "E7sus4"]), ("サビ2", "chorus", CHO),
      ("手紙", "bridge", ["Dm9", "Am/C", "Bbmaj7", "Fmaj7/A", "Dm9", "Am/C", "Bbmaj7", "E7sus4"]),          # Bb（半音上の和音）で胸がつまる
      ("A1", "verse", AA), ("悪夢", "bridge", ["Fmaj9", "Fmaj9", "Am/E", "Am/E", "Dm9", "Dm9", "Bbmaj7", "E7sus4", "Fmaj9", "Am/E", "Dm9", "E7"]),
      ("A2", "verse", AA + ["Dm9", "Em7", "Fmaj7", "E7sus4"]), ("B", "pre", ["Dm9", "Em7", "Fmaj7", "G6", "Dm9", "Em7", "Fmaj7", "E7"]),
      ("サビ3", "chorus", CHO + ["Dm9", "E7sus4"]), ("止まる", "build", ["E7"]), ("眠れそう", "bridge", ["Fmaj9", "Cmaj7/E", "Dm9", "E7sus4"]),
      ("A3", "verse", AA), ("サビ4", "chorus", CHO), ("ゆっくりサビ", "chorus", CHO + ["Dm9", "Am9"]),
      ("フック", "outro", ["Am9", "Fmaj7", "Dm9", "E7sus4", "Am9", "Fmaj7", "Dm9", "E7sus4", "Am9", "Am9"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 134, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝A4。テトの音域 A3〜F#5 → 1,〜#6） =================
# 歌わせる文字: 助詞の「は」は、発音どおり「わ」と書く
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
# 歌は言葉のまとまり（空白で区切る）ごとに置く。spec は、まとまりごとに「入る位置（16分で 0〜15）＋細かさ（s＝16分・e＝8分・d＝付点8分・q＝4分）」。
#   最後の音は hold までのばし、そのあとが息つぎ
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
                nx = groups[gi + 1][0][0]; end = nx if nx - x <= 2 * u else x + u
            else: end = max(hold, x + 1)
            pat[x] = "x"
            for q in range(x + 1, min(end, 16)): pat[q] = "-"
    return ("".join(pat), deg, kana)

# サビの芯: 1拍めを休んで、2拍めの裏から細かく入る（くじの「旋律の芯」）。2小節めは答えで頭から
CH_HEAD = [row("なくひまが あるなら", "5 5 6 5 3 4 3 2 3", "6s 11s", 15), row("まえを みなさい", "2 3 5 4 3 2 1", "0e 8s")]
CH_MID = [row("よわさわ おいていけ", "1 2 3 5 6 5 6 5 3", "6s 11s", 15), row("ここわ せんじょう", "2 3 4 5 5 4 2", "0e 6e")]
SG.sing("サビ1", CH_HEAD + CH_MID + [row("わたしの こえが", "3 4 5 6 5 3 4", "6s 11e"), row("つめたく きこえても", "4 3 2 1 2 3 4 3 2", "0e 9s"),
                                     row("それわ だれひとり", "3 4 5 6 6 5 6 5", "6s 10s"), row("うしなわないための", "3 3 2 1 2 3 2 1 #7,", "0s"),
                                     row("くさり", "6 5 4", "0q"), R_, R_, R_])
SG.sing("早口", [row("はしれ ふせろ", "5 5 3 5 5 3", "0e 8e"), row("いきを とめて みつ かぞえて", "3 3 2 3 3 2 4 4 3 3 2 1", "0s 3s 6s 8s"),
                 row("うて", "5 1", "0q"), row("おそい もういちど", "5 4 3 2 3 2 1 2", "0e 8s"),
                 row("ないても またない", "3 3 2 1 3 3 2 1", "0s 8s"), row("たてるなら たて", "5 5 4 3 4 5 3", "0s 8e"),
                 row("たてないなら てを のばせ", "3 3 2 1 2 3 4 3 2 1 2", "0s 6s 9s"), row("かえる ばしょまで じぶんの あしで", "1 2 3 3 2 3 5 6 5 3 2 3 2 1", "0s 3s 7s 11s")])
SG.sing("昔", [row("むかし わたしも", "3 3 3 3 3 6 5", "2e 8e", 15), row("しきを していた", "4 3 2 2 1 7, 5,", "0e 8e"),
              row("あまい ことばで", "1 1 1 1 1 4 3", "2e 8e", 15), row("おくりだして", "3 2 1 2 3 5", "0e"),
              row("だれも かえらぬまま", "5 5 5 6 5 3 2 1 1", "0e 8s"), R_])
SG.sing("サビ2", CH_HEAD + [row("そのなみだわ", "3 4 5 6 5 3", "6s", 15), row("かえりついたら", "4 3 2 3 4 5 4", "0e"), row("ながせ", "6 5 4", "0q"), R_, R_, R_])
SG.sing("手紙", [row("つくえの うえの", "1 1 1 1 5 4 3", "2e 10s"), row("いちまいの てがみ", "3 3 3 2 1 2 1 7,", "0s 8e"),
                row("さよならさえ", "4 4 4 4 6 5", "2e"), row("めを みて いえないの", "5 5 3 3 2 3 2 1 1", "0e 4e 8s"),
                row("ともだちなら", "1 1 1 1 4 3", "2e"), row("そんなこと しないでしょう", "3 3 2 1 2 3 3 2 1 7, 1", "0s 6s"),
                row("おこるふりで いまも", "4 4 4 3 4 6 5 6 5", "0s 8e"), row("よみかえしてる", "4 3 2 1 2 1 2", "0e")])
SG.sing("A1", [row("よあけまえの", "5, 1 1 2 3 2", "8s"), row("ぶきこわ", "1 7, 1 5,", "0e"), row("あぶらの", "3 3 2 3", "8s"), row("におい", "3 2 1", "0e"),
               row("ひとつずつ", "5, 1 2 3 3", "8s"), row("じゅうを ならべて", "2 1 7, 1 2 3 2", "0e 8s"), row("なまえを", "3 4 5 3", "8s"), row("よぶ", "2 1", "0q")])
SG.sing("悪夢", [row("めを とじれば", "5 3 2 3 2 1", "4q 12s", 15), row("おなじ", "1 2 3", "4q"), row("ゆめ", "2 1", "0q"),
                row("くずれる そら", "3 3 2 1 5 4", "4s 10e"), row("とどかない", "4 4 3 2 3", "4e"), row("こえ", "3 4", "0q"),
                row("なんど おきても", "4 4 4 6 5 4 3", "4s 8e", 15), row("おわらない", "2 3 2 1 2", "4e"), R_,
                row("よるわ まだ", "5 5 3 2 3", "4e 10e"), row("あけないまま", "4 3 2 1 2 1", "0e"), R_])
SG.sing("A2", [row("それでも あさわ", "5, 1 2 3 3 2 1", "4s 10e", 15), row("くるから", "1 2 1 7,", "2e"),
               row("かおを あらい", "3 3 4 5 4 3", "4s 9e"), row("かがみの まえで", "2 3 4 3 2 1 2", "2s 8e"),
               row("いつもの つめたい", "5, 1 1 2 3 3 2 3", "4s 10s"), row("かおを つくる", "5 4 3 2 1 7,", "2e 8e"),
               row("だれにも みせない", "3 3 4 5 6 5 4 3", "4s 10s"), row("ためいき ひとつ", "4 3 2 2 1 2 1", "2s 8e"),
               row("こうはいたちの", "4 4 3 4 6 5 4", "4s"), row("ねいきを かぞえて", "3 3 2 1 2 3 4 5", "0s 6e"),
               row("きょうも ぜんいん", "6 5 6 5 3 4 5", "4s 9s"), row("ここに いる", "4 3 2 2 1", "2e 8q")])
SG.sing("B", [row("やさしい", "5, 3 3 2", "4s"), row("ことばわ", "3 4 5 4", "0e"), row("やいばより", "1 6 6 5 6", "4s"), row("おもい", "5 4 2", "0e"),
              row("だから", "5, 3 4", "4e"), row("わたしわ", "5 5 4 5", "0e"), row("かたい こえで", "1 6 6 5 4 5", "2s 8e"), row("よぶ", "6 5", "0q")])
SG.sing("サビ3", CH_HEAD + CH_MID + [row("きらわれても", "3 4 5 6 5 4", "6s", 15), row("かまわないから", "4 3 2 1 2 3 2", "0e"),
                                     row("ひとりも かけずに", "3 5 6 6 5 6 5 3", "6s 11s", 15), row("かえるのよ", "4 3 2 2 1", "0e"), R_, R_])
SG.sing("眠れそう", [row("ねえ きこえる", "5, 3 3 2 1 2", "4e 10s"), row("こんやわ", "5, 3 3 2", "4s"), row("すこしだけ", "3 4 3 2 1", "0e"), row("ねむれそう", "2 3 2 1 1", "0e")])
SG.sing("A3", [row("まどのそと", "5, 1 1 2 3", "8s"), row("とおい", "2 1 7,", "0e"), row("すいしょうの", "3 3 4 5 3", "8s"), row("ひかり", "3 2 1", "0e"),
               row("あのこの", "5, 1 2 3", "8s"), row("てがみわ", "2 1 7, 5,", "0e"), row("ひきだしの", "3 4 5 6 5", "8s"), row("おくに", "4 2 1", "0q")])
SG.sing("サビ4", CH_HEAD + [row("ここわ かえる ばしょ", "3 4 5 6 5 6 5 3", "6s 9s 12e", 15), row("わたしたちの", "4 4 3 2 3 4", "0e"), row("ばしょ", "6 4", "0q"), R_, R_, R_])
SG.sing("ゆっくりサビ", [row("ないても いいよ", "5 5 4 3 4 3 1", "4s 10e", 15), row("こんやだけわ", "2 3 4 3 2 1", "2e"),
                       row("あさが きたなら", "3 4 5 6 5 4 3", "4s 9e"), row("また しかるから", "2 2 3 2 1 2 1", "2e 7e"),
                       row("おかえりも", "4 4 5 6 5", "4s"), row("ただいまも", "4 4 3 2 2", "2s"), row("いわないけど", "3 3 5 5 6 5", "2e"),
                       row("みんな", "4 3 2", "4q"), row("ここに", "1 2 3", "4e"), row("いる", "2 1", "0q", 15)])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -8, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
VOX = [NEW(f"声のパッド{i + 1}", "kfbKawaiiVoxPad", -6, (-0.25, 0.25)[i], PL(0.34, 3.4, 220, 0.7), humanTiming=0.0) for i in range(2)]
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.3)
HOOK = NEW("ベルのフック（2拍めの裏から細かく）", "kfbDxBell", -1, 0.12, PL(0.3, 3.0, 250, 0.4))
PLK = [NEW(f"はじく和音{i + 1}", "kfbLivePluck", -5, (-0.3, 0.3, 0.0)[i], PL(0.26, 2.6, 200, 0.5), humanTiming=0.3) for i in range(3)]
CHD = [NEW(f"きらきらした和音{i + 1}", "kfbKawaiiChord", -8, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", -7, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.15, humanTiming=0.0) for i in range(4)]
VOXL = NEW("声のようなリード（歌への答え）", "kfbLiveVox", -3, -0.12, PL(0.3, 3.0, 220, 0.4), humanTiming=0.3)
BOLT = NEW("効果音（ボルト・手紙・キン）", "kfbBoltFx", -3, 0.0, [{"type": "plate", "mix": 0.2, "size": 2.6, "tone": 0.0, "predelay": 10, "lowcut": 250}], humanTiming=0.0, keepBreak=True)
BASS = NT.bass(S)
# ピアノ（Salamander）: 辞書の音量 0.04 では小さすぎて静かな場面に穴があくので、夜ふかしコンパスと同じく大きくして、のばす（sustain）
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(-0.08, 0.0, 0.08)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=-0.04, reverb=0.35, sustain=1.6)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 1841), G2.Strummer(GR, S, 1842)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき）", 0.035, -0.15, 0.3)])
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
BOLTK, LETTER, PING = "C4", "D4", "E4"

_J = [0]
def vg(pat, pitch_of):
    assert len(pat) == 16, pat; out = []; i = 0
    while i < 16:
        c = pat[i]; L = 1
        if c in VEL:
            while i + L < 16 and pat[i + L] == "-": L += 1
            _J[0] += 1; out.append(f"{N(pitch_of(i))}:{L * 0.25:g}%{max(30, min(120, VEL[c] + (_J[0] * 7 % 9 - 4) * 2))}"); i += L
        else:
            while i + L < 16 and pat[i + L] not in VEL: L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)
def chord(tracks, b, pat, center):
    n = len(tracks); va = sorted(voice(S.chords[b], center, n))
    for j, t in enumerate(tracks): t.bar(b, vg(pat, lambda i, j=j: va[j]))
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def sub(b, pat, lo=31): SUB.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def bl(b, pat, lo=31):
    ch = S.chords[b]; r = low(b, lo); nx = low(min(b + 1, S.nb - 1), lo); fifth = r + 12 if "/" in ch else r + (6 if "b5" in ch else 7)
    pit = {"x": r, "o": r + 12, "f": fifth, "a": fifth if nx == r else nx - 1}
    BASS.bar(b, grid("".join("X" if c in "XOFA" else "x" if c in "xofa" else c for c in pat), lambda i: pit[pat[i].lower()]))
def mv(line, key=KA, oct=4, vel=72):
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = key.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 0.01, line
    return " ".join(t if t.startswith("R") else f"{t}%{min(120, vel + 30) if m == '!' else max(30, vel - 26) if m == '?' else vel}" for t, m in zip(out, marks))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
def clean(b, pat, fe=8, st=None): (st or SL).bar(b, pat, sh_open(b), feel=fe)
ARP = ("0-2-1-3-4-3-2-1-", "0---2-1-3---4-2-", "1-0-2-3-4---2-1-", "0-3-2-4---3-1---")
def arp(b, k, st=None): (st or SR).arp(b, ARP[k % 4], sh_open(b))
def pn(tr, b, items):
    out = []; pos = 0
    for i, L, nm, v in items:
        assert i >= pos and i + L <= 16, items
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        out.append(f"{nm}:{L * 0.25:g}%{v}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    tr.bar(b, " ".join(out))
def piano(b, rs=((0, 8), (8, 8)), v=56, center=66):
    """右手の和音を置いてのばす。強弱: 4小節の句で、1小節めを強く入り、2〜3小節めでふくらみ、4小節めで少し引く（急に小さくしない）。
    2つめ以降の和音は少し弱く。上の音（旋律側）を少し強く、内側を弱く。左手は1拍めを深く、3拍めに5度を小さく足して残す"""
    n, i, L, kind = S.scene_of(b); ph = i % 4; va = sorted(voice(S.chords[b], center, 3))
    arc = (3, 6, 5, 2)[ph] + (4 if i == 0 else 0)
    for j in range(3):
        pn(KR[j], b, [(i_, L_, N(va[j]), max(30, min(110, v + arc - 7 * k + (-6, -3, 4)[j] + (5 if k == 0 and i_ == 0 else 0)))) for k, (i_, L_) in enumerate(rs)])
    r = low(b, 43); pn(KL, b, [(0, 8, N(r), max(30, min(110, v + arc + 8))), (8, 8, N(r + 7), max(30, min(110, v + arc - 6)))])
def fx(b, at, key, L, vel): BOLT.ev.append((b * 4 + at, L, f"{key}:{L:g}%{vel}"))
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# フック（ベル）: サビの芯と同じく、1拍めを休んで2拍めの裏から細かく入り、のばして落とす。4小節めは長くのばして小さくしていく
HK = ["R:1.5 5:0.25! 6:0.25 5:0.25 3:0.25 1:1.5?", "R:0.5 3:0.5 R:0.5 3:0.25! 5:0.25 3:0.25 2:0.25 1:1 7,:0.5?",
      "R:1.5 6:0.25! 5:0.25 4:0.25 3:0.25 4:1.5?", "5,:1! R:0.5 2:0.25 1:0.25 2:2?"]
def hook(b, k, vel=72): HOOK.bar(b, mv(HK[k % 4], KA, 4, vel))                      # 1＝A4（高い所で尖らないように）
# サビで歌に答える（声のようなリード）: 歌がのばす所のうしろだけ
VXA = ["R:4", "R:2.75 5:0.25? 3:0.5 2:0.5!", "R:4", "R:2.75 3:0.25? 2:0.5 #7,:0.5!"]
# ドラム（素直な生ドラム）
K4 = ("X...X...X...X...", "X...X...X...X.x.", "X...X...X...X...", "X...X...X.x.X...")             # 4つ打ち
S4 = ("....X..o....X...", "....X.......X..o", "....X..o....X...", "....X...o...X.oX")
H4 = ("x.x.x.O.x.x.x.O.", "x.x.x.O.x.x.x.x.", "x.x.x.O.x.x.x.O.", "x.x.x.O.x.x.x...")
KT = ("X..x..x.X.......", "X..x..x...x.....", "X..x..x.X.......", "X..x..x...x.x...")             # 「3・3・2」
ST = ("....o.......X...", "............X..o", "....o.......X...", "........o...X...")
HT = ("x.o.x.o.x.o.x.o.", "x.o.x.o.x.o.xOo.", "x.o.x.o.x.o.x.o.", "x.o.x.o.x.o.x...")
BC = ("X-x-x-x-x-x-x-x-", "X-x-o-x-x-x-f-a-", "X-x-x-f-o-x-x-x-", "X-x-o-x-f-x-x-a-")
BT = ("X--x--x-x-------", "X--x--x---f-a---", "X--x--o-x-------", "X--x--x---x-a---")              # 「3・3・2」のベース
PCH = ("X--x--o-x--x--o-", "X--x--o-x-o-x---", "X--x--o-x--x--o-", "X--x--o-..x-X-o-")
FILL = dict(k="X.......X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t="..........12.3.4", c=NO)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "始まり":                                                  # ボルトを引いて戻す → スネアの細かい入り
        fx(b, 0.5, BOLTK, 2, 100)
        put_bar(D, b, dict(k=NO, s="............oXXX", h=NO, t=NO, c=NO))
    elif n in ("サビ1", "サビ2", "サビ3", "サビ4"):                     # サビ: 4つ打ちで押す。左右のギター・ピアノ ＋ きらきらした和音・曲がって入る和音・歌への答え
        tail = (n == "サビ1" and i >= 9) or (n in ("サビ2", "サビ4") and i >= 5) or (n == "サビ3" and i >= 8)   # 歌がない小節: フックが前に出る
        D.set(b, K4[i % 4], S4[i % 4], H4[i % 4])
        if i % 4 == 0: CRASH(b)
        clean(b, ("D-D-D-DuD-D-D-Du", "D-D-D-D-D-D-DuD-", "D-D-DuD-D-D-D-D-", "D-D-D-DuD-DuD-D-")[i % 4], fe=16)
        arp(b, i)
        bl(b, BC[i % 4]); sub(b, "X---------------")
        piano(b, ((0, 8), (8, 8)), 52)
        chord(VOX, b, "o---------------", 64); chord(CHD, b, PCH[i % 4], 69)
        if n in ("サビ3", "サビ4"): chord(PADS, b, "o---------------", 64)
        if i % 2 == 0: chord(BEND, b, "X-------o-------" if i % 4 == 0 else "X---------------", 64)
        if tail: hook(b, i - (9 if n == "サビ1" else 8 if n == "サビ3" else 5) + (1 if n == "サビ1" else 0), vel=78)
        elif i % 4 in (1, 3): VOXL.bar(b, mv(VXA[i % 4], KA, 4, 70))
        if last and n != "サビ4": put_bar(D, b, FILL); FXB.add(b, 2, "riser", 2)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "早口":                                                  # 号令をたたみかける: 4つ打ち＋16分のハイハット。ギターは短く切る。3小節めの「撃て」で全員がそろって止まる
        put_bar(D, b, dict(k=K4[i % 4], s=("....X.......X...", "....X..o....X.o.")[i % 2], h="x.xxx.xxx.xxx.xx", t=NO, c=NO))
        bl(b, ("X---X---X---X---", "X---X-x-X---X-o-")[i % 2]); sub(b, "X-------X-------")
        clean(b, ("D-..D-..D-..D-.u", "D-..D-.uD-..D-..")[i % 2], fe=16, st=SR)
        piano(b, ((0, 2), (8, 2)), 54)
        if i == 2:
            put_bar(D, b, dict(k="X.......X.......", s="....X...XXXX....", h="x.x.x.x.........", t=NO, c="c..............."))
            clean(b, "D-------D-------", fe=16, st=SR); chord(BEND, b, "........X-------", 66)
        if i in (3, 7): chord(PLK, b, "....o.......o...", 66)
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X.......oXXX", h="x.x.x.x.x.x.....", t=NO, c=NO)); FXB.add(b, 2, "down", 2)
    elif n in ("昔", "手紙", "A1", "A2", "A3"):                         # 静かな歌の場面: 「3・3・2」。昔・手紙はさらに薄く
        thin = n in ("昔", "手紙")
        if thin:
            put_bar(D, b, dict(k=("X.......X.......", "X..x..x.........")[i % 2], s=NO, h=NO, t=NO, c="r...r...r...r..."))
            bl(b, ("X-------x-------", "X-------f-------")[i % 2]); piano(b, ((0, 16),) if i % 2 == 0 else ((0, 6), (6, 10)), 54)
            arp(b, i, SL if n == "昔" else SR); chord(PADS, b, "o---------------", 60)
            if n == "手紙" and i == 0: fx(b, 0, LETTER, 2, 92)
            if n == "手紙" and i == 4: fx(b, 0.5, LETTER, 2, 70)
            if n == "手紙" and i % 2 == 1: pn(KR[0], b, [(12, 2, N(sorted(voice(S.chords[b], 76, 3))[-1]), 62), (14, 2, N(sorted(voice(S.chords[b], 74, 3))[-1]), 50)])
            if n == "昔" and i == 5: hook(b, 3, vel=62); D.set(b, NO, "........o.o.oXXX", NO); FXB.add(b, 2, "riser", 2)
            if n == "手紙" and last: put_bar(D, b, dict(k="X.......X.......", s="....o...X.X.oXXX", h=NO, t=NO, c=NO))
        else:
            soft = n == "A1" and i < 4
            D.set(b, KT[i % 4], "................" if soft else ST[i % 4], HT[i % 4])
            bl(b, BT[i % 4]); arp(b, i, SL if i % 2 else SR); sub(b, "x---------------")
            piano(b, ((0, 16),) if soft else ((0, 6), (6, 10)), 50 if soft else 54)
            if n in ("A2", "A3") and i % 2 == 1: chord(PLK, b, ("......o.....o...", "....o.....o.....")[i // 2 % 2], 66)
            if n == "A3": chord(VOX, b, "o---------------", 60)
            if n == "A2" and i >= 8: clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2])
            if last:
                put_bar(D, b, dict(k="X.......X.......", s="....X.....X.oXXX", h="x.x.x.x.........", t=NO, c=NO))
                if n != "A1": FXB.add(b, 2, "riser", 2)
            if n == "A1" and i == 0: fx(b, 0, PING, 2, 60)
    elif n == "悪夢":                                                  # 悪夢: ドラムなし。ピアノ・声のパッド・ベルとパッドだけ（音の種類を減らす。音量は下げない）。遠くで「キン」
        piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 64)
        chord(VOX, b, "o---------------", 64); chord(PADS, b, "o---------------", 62)
        arp(b, i, SL)
        if i in (0, 8): fx(b, 1, PING, 2, 66)
        bl(b, "X---------------")
        if last: D.set(b, NO, "........o.o.x.xX", NO); FXB.add(b, 2, "riser", 2)
    elif n == "B":                                                     # B: ギターの和音とライドで前へ。最後の小節で曲がって入る和音がふくらむ
        clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2]); piano(b); bl(b, ("X-------x-----x-", "X-----x-X-------", "X-------x---o---", "X---x---a---a-a-")[i % 4])
        chord(PADS, b, "o---------------", 62)
        put_bar(D, b, dict(k=("X.......X.....x.", "X.....x.X.......", "X.......X..x....", "X.......X.......")[i % 4], s="....X.......X...", h=NO, t=NO, c="r.r.R.r.r.r.R.r."))
        if i >= 4: chord(VOX, b, "o---------------", 62)
        if last:
            put_bar(D, b, dict(k="X.......X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t="..........12.3.4", c=NO)); FXB.add(b, 2, "riser", 2)
            chord(BEND, b, "........X-------", 64)
    elif n == "止まる":                                                 # 全員が止まって、息をのむ（1小節まるごと休む）
        pass
    elif n == "眠れそう":                                               # ドラムなし。ピアノとギターの分散和音・声のパッドで、そっと
        piano(b, ((0, 16),), 52); arp(b, i, SL); chord(VOX, b, "o---------------", 58)
        bl(b, "X---------------")
        if last: D.set(b, NO, "............oXXX", NO)
    elif n == "ゆっくりサビ":                                           # 半分の速さ: キックとスネアを半分に。のばす和音で、子守歌のように声をゆるめる
        put_bar(D, b, dict(k=("X.........X.....", "X.........x.....")[i % 2], s="........X.......", h=NO, t=NO, c="r...r...r...r..."))
        if i == 0: CRASH(b)
        bl(b, ("X-----------x---", "X---------------")[i % 2]); sub(b, "X---------------")
        piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 56); clean(b, ("D-------d-------", "D-------d-u-----")[i % 2])
        chord(PADS, b, "o---------------", 62); chord(VOX, b, "o---------------", 62)
        if i % 2 == 1: arp(b, i, SR)
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X...X...oXXX", h=NO, t=NO, c=NO)); FXB.add(b, 2, "riser", 2)
    elif n == "フック":                                                 # 歌なしのフックをくり返しながら、楽器が1つずつ抜けて消えていく → 「キン」
        hook(b, i, vel=(86, 84, 82, 78, 76, 72, 68, 64, 58, 50)[i])
        piano(b, ((0, 8), (8, 8)) if i < 6 else ((0, 16),), (54, 54, 54, 54, 52, 50, 48, 46, 42, 38)[i])        # ピアノは最後までのこす（急に消さない）
        if i < 6: arp(b, i)
        if i < 4:
            D.set(b, K4[i % 4], S4[i % 4], H4[i % 4]); bl(b, BC[i % 4]); sub(b, "X---------------")
            clean(b, ("D-D-D-DuD-D-D-Du", "D-D-D-D-D-D-DuD-")[i % 2], fe=16); chord(CHD, b, PCH[i % 4], 69)
        elif i < 6: D.set(b, "X.......X.......", NO, "x.x.x.x.x.x.x.x."); bl(b, "X-------x-------")
        elif i < 8: put_bar(D, b, dict(k=NO, s=NO, h=NO, t=NO, c="r...r...r...r...")); bl(b, "X---------------")
        else: bl(b, "x---------------")
        if i < 9: chord(PADS, b, "o---------------", 60 - 2 * i)
        if i == 0: CRASH(b); FXB.add(b, 0, "impact", 2)
        if i == 9: fx(b, 2, PING, 2, 70)
FXB.write()
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（2026-12-17 決まり）: どの楽器も打ち込んだまま鳴らさない
mark(HOOK, chain(RUN_LEGATO, LONG_DIM))
mark(VOXL, chain(RUN_LEGATO, LONG_DIM))
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
for tr in PADS + VOX: mark(tr, lambda e: "<")
for tr in BEND: mark(tr, lambda e: "<" if e["L"] >= 1 else "")
for tr in PLK: mark(tr, lambda e: "'")
S.fade_out = 0
S.desc = ("仮: NIKKE のウンファ（アブソルート）の曲（名前・ゲームの言葉は歌詞に入れない）。眠れない辞書の形とバンド × Kawaii。118・イ短調・約4分33秒。"
          "きつい言葉で仲間を守る人の歌。ボルトの音からいきなりサビで始まり、最後は半分の速さのサビで声をゆるめ、歌なしのフックが消えていく。効果音（ボルト・手紙・キン）は自作")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, TETO_VOICES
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
    def tune(x):                                                       # 調声（この曲用）: サビは号令のように頭を強く、のばす音だけゆらす。早口はゆらさず切る。静かな場面は話すように
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 1: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "outro"):
            if L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 14, "bridge": 6, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.1, slash=0.3, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.08, "pre": 0.0, "chorus": 0.12, "bridge": -0.16, "outro": -0.18}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (-0.14 if n_ == "ゆっくりサビ" else 0.04 if n_ == "早口" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("サビ4", 0, 5, KA)], steps=2, vol=0.18)           # 最後の号令のサビだけ、3度下の声
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 声の3つ重ね: 真ん中＝クリア（本線）・左＝ウィスパー・右＝キュート。ビブラートの速さはそろえる（うねり防止）。静かな場面は重ねを少し引っこめる
    main = js["vocals"][0]; new = []
    main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.18                # 2026-12-19 人間「声前の曲みたいにもう少しくっきりさせよう」: 夜ふかしコンパスと同じく残響を減らす
    rng = {n_: (b0 * S.beats, (b0 + L_) * S.beats, k_) for n_, b0, L_, k_ in S.scenes}
    def lay_dyn(d0):
        out = []
        for t_, g_ in d0:
            k_ = next((k for a_, b_, k in rng.values() if a_ <= t_ < b_), "")
            out.append([t_, round(g_ + (-0.15 if k_ in ("verse", "bridge", "outro") else 0.05 if k_ == "chorus" else 0.0), 3)])
        return out
    for v_, vol_, pan_, hp_ in (("whisper", 0.4, -0.32, 0.35), ("cute", 0.4, 0.32, 0.4)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_]))
        lay.update({"volume": vol_, "pan": pan_, "vibratoRate": main["vibratoRate"], "vibrato": 22, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.2,
                    "scoop": 0.08, "dynamics": lay_dyn(main["dynamics"])}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]
    js["vocalDouble"] = [{"from": a_, "to": b_, "amount": 0.05} for a_, b_, k_ in rng.values() if k_ == "chorus"]
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.08; js["grooveFeel"] = "tight"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("patch") in ("kfbKawaiiSub",): p_["lockToKick"] = True
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
