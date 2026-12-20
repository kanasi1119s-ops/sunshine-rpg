# U17-15「フロート・クイーン」（仮）Float Queen — える姉さんの曲 1（Kawaii future bass）。名前は歌詞に入れない
# 2026-12-20 人間「える姉さんという方の曲をkawaiiフューチャーベースと辞書ベースで2種類作りましょう。コンセプトはお酒は好きではなく、甘いもの、ステーキが好き。
#   メロンソーダは好きでクリーム乗ってるとなお良い。好きではないがテキーラなどが飲める。」→（歌詞と曲を決める表）→「良い」
#   「ー」「っ」を使わない決まりなので、メロンソーダ＝緑の泡・クリーム＝白い雲・ステーキ＝厚いお肉・テキーラ＝塩とライムの小さなグラス、と言いかえた。
#   見せたあと作る前に気づいた「っ」: 「やっぱり」→「それでも」・「こっちがいい」→「こちらがいい」・「大人になるって」→「大人になるのは」（報告する）
# 物語: 甘い物と厚いお肉が大好きなお姉さん。まわりはお酒、自分の前だけ緑の泡。強いのをすすめられたら、ひと息で平気な顔。
#   でも「好きなのはこちら」と甘い一杯に戻る。強いのは平気、だけど選ばない。わたしの好きは、わたしが決める。
# 132・ホ長調・136小節（約4分7秒）。形の骨組みはくじ（tools/vt3/form_dice.py 種11 --skeleton）から、物語に合わせて直した。
# 始まり＝炭酸の泡がはじける「しゅわ」と声だけでサビの1句 → 3小節めから全員。終わり＝歌の最後の音（「く」）で全員が1打して、後奏なしで終わる。
# 旋律の芯（くじ）: 跳び下りてから、階段で戻る（7度下・2度上・2度上）＝サビ頭の「あわに」・フック・「つよいのわ」。
#   崩し: いちばん高い音（F#5）は、ラスサビの「さいごの」で1回だけ／最後の「あまく」は調の外の D を強い拍に置いて、D#→E と半音ですべりこむ／「ごほうびを」で6度跳び上がってのばす。
# この曲だけのもの: 自作の効果音 kfbSodaFx（tools/surge/soda_fx.py）の「しゅわ」（泡）と「ことん」（グラスを置く）。ドロップでテトが「しゅわ」と声の切れはしになる。
#   静かな場面は bVI（C）の和音で、のどが熱い一瞬を「ここだけ調の外」にする。
# 音: ぼやけたサインのフック（kfbHazySinePluck・主役）＋音程が落ちるパッド（kfbVelocityFallPad。2026-12-15 の決まりでセット・空間系のFXと一緒）・
#   ポワンと開く和音（kfbPowanChord・ドロップの主役）・ガラスの電子ピアノ（kfbDxGlassEp・Aメロ）・曲がって入る和音・はじくベース＋サブベース・エレクトロのドラム（4つ打ち）。
from kp10_lib import *
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO, SHORT_STAC
import os as _os, sys as _sys, re as _re, copy as _copy
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 132

S = Song("99", "u17-15-eru-float", "フロート・クイーン（仮）", "Float Queen", BPM, 4, "E", "major", "Kawaii future bass（132・ホ長調）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key("E", "major")
CHO8 = ["Amaj9", "B6", "G#m7", "C#m9", "F#m9", "Cmaj7", "B7sus4", "B7"]          # 6小節めに調の外の C（bVI）
HK4 = ["Amaj9", "B6", "G#m7", "C#m9"]
AQ = ["C#m9", "Amaj9", "Emaj7/G#", "F#m9", "C#m9", "Amaj9", "Gmaj7", "B7sus4"]    # 7小節めに調の外の G（bIII）
CHR = ["F#m9", "G#m7", "Amaj9", "B6", "C#m9", "Cmaj7", "B7sus4", "B7"] * 2      # サビ3（別の和音）: ii から上がる
CH = [("サビ1", "chorus", CHO8), ("A早口", "verse", ["Emaj9", "Emaj9/G#", "Amaj7", "B6", "Emaj9", "Emaj9/G#", "Amaj7", "B6", "C#m9", "B7sus4"]),
      ("A1", "verse", ["C#m9", "Amaj9", "Emaj7/G#", "F#m9", "C#m9", "Amaj9", "Emaj7/G#", "Gmaj7", "F#m9", "B7sus4"]),
      ("サビ2", "chorus", CHO8 + ["Amaj9", "B6", "C#m9", "B7sus4"]), ("ドロップ1", "drop", HK4 * 3), ("A2", "verse", AQ),
      ("B1", "pre", ["Amaj7", "B/A", "G#m7", "C#m9", "F#m9", "G#m7", "Amaj7", "B7"]), ("静か", "bridge", ["Cmaj7", "Cmaj7", "B7sus4", "B7"]),
      ("サビ3", "chorus", CHR), ("フック", "drop", HK4 * 2), ("ドロップ2", "drop", HK4 * 3), ("A3", "verse", AQ),
      ("B2", "pre", ["Amaj7", "B/A", "G#m7", "C#m9", "B7sus4"]), ("ラスサビ", "chorus", CHO8 + ["Amaj9", "B6", "G#m7", "C#m9", "F#m9", "B7", "Emaj9"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 136, S.nb
S.keep_vocal_notes = True
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.26; S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝E4。テトの音域 A3〜F#5 → 4,〜2'） =================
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
    """言葉のまとまり（空白で区切る）ごとに「入る位置（16分で 0〜15）＋細かさ（s・e・d・q）」。最後の音は hold までのばす"""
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

# サビ: 「あわに」で 7度下へ跳び下り、階段で戻る（芯）。2小節めは答え。6小節め（調の外の C）は G（♭3）で
HEAD = [row("みどりの あわに", "3 5 6 5 1' 2 3", "2s 8e"), row("しろい くも", "4 5 6 5 2", "0e 8q"), row("のせてよ", "3 5 7 5", "0e"), R_]
SG.sing("サビ1", HEAD + [row("それだけで", "6 6 5 6 1'", "2s"), row("せかいわ", "1' b6 5 b6", "0e"), row("あまく はれる", "5 6 1' 1' 6 5", "0e 8e"), R_])
# A（倍の速さ）: 小節のまん中から、16分で注文をたたみかける
SG.sing("A早口", [R_, row("いちごに ちょこに", "5 5 6 5 3 3 2", "8s 12s", 15), row("やきたての", "6 6 5 3 2", "8s"), row("あついおにく", "5 5 6 1' 6 5", "8s"),
                  row("ないふを みぎてに", "3 3 2 3 5 5 3 5", "8s 12s", 16), row("まよわず", "6 5 6 1'", "8s"), row("ちゅうもん", "1' 1' 6 5", "8e"), R_,
                  row("あまいの みつと", "3 3 2 3 5 3 5", "8s 12s", 15), row("おにくわ いちまい おおきめで", "5 5 6 5 3 3 2 3 5 6 5 4 5", "0s 4s 8s")])
# A: 低い音から6度以上跳ぶ
SG.sing("A1", [row("まわりの みんなわ", "6, 4 4 3 2 3 2 1", "2e 10s", 15), row("こはくの ぐらす", "3 2 1 2 3 1 6,", "0e 8e"),
               row("わたしの まえだけ", "5, 3 3 2 3 4 3 2", "2e 10s", 15), row("みどりいろ", "1 2 3 2 1", "0e"),
               row("こどもみたいと", "6, 4 4 3 2 1 2", "2s"), row("わらわれても", "3 2 1 6, 1 2", "0e"),
               row("すきなものわ", "5, 3 3 4 3 2", "2e"), row("すきと いえる", "2 b3 2 1 2 5,", "0e 8e"), R_, R_])
# サビ2: 同じ音を連打してから跳ぶ
SG.sing("サビ2", [row("みどりの あわに", "5 5 5 6 1' 2 3", "2s 8e"), HEAD[1], HEAD[2], R_,
                  row("ひとくちで", "3 3 3 1' 6", "2s"), row("ほほが ゆるむ", "5 b6 5 3 5 b6", "0e 8e"), row("まほう", "1' 6 5", "0q"), R_,
                  row("にがいのなんて", "3 3 3 3 2 1 2", "2s"), row("いらないの", "4 5 6 5 4", "0e"), row("あまい よるで", "3 5 6 1' 6 5", "0e 8e"),
                  row("かんぱいしよう", "5 6 1' 6 5 6 1'", "0e")])
# ドロップ1: テトが「しゅわ」と声の切れはしになる（前半8小節）
CHOP = [row("しゅわ しゅわ", "1' 5 1' 6", "2s 10s", 12), row("しゅわ", "5 3", "6s", 8), row("しゅわ しゅわ", "1' 5 2' 1'", "2s 10s", 12), row("しゅわ", "6 5", "2s", 4)]
SG.sing("ドロップ1", CHOP + CHOP + [R_, R_, R_, R_])
# A2: 小節のまん中から入る
SG.sing("A2", [row("となりの だれかが", "3 3 2 1 2 2 1 6,", "8s 12s", 16), row("ちいさな ぐらす", "3 3 4 3 2 1 1", "8s 12s", 15), R_, R_,
               row("しおと らいむを", "5 5 3 4 3 2 1", "8s 11s", 15), row("ならべて わらう", "1 2 3 5 6 5 3", "8s 12s", 15), R_, R_])
# B1: のめないんでしょと（言われる）→ ひと息で
SG.sing("B1", [row("のめないんでしょと", "3 3 4 5 5 4 3 5", "8s", 16), row("いわれたら", "6 5 6 1' 6", "0e"), R_, row("ひといきで", "5 5 6 5 3", "10s", 15),
               row("ほして", "1' 6 5", "0q"), row("へいきな かお", "3 3 5 6 5 3", "0e 8q"), R_, R_])
# 静か: 1小節の短い句をたたみかける（調の外の C の上）
SG.sing("静か", [row("のどが あつい", "b6 5 b6 1' b6 5", "0e 8e"), row("でも すきじゃない", "5 b6 5 3 b6 5 3", "0e 6e", 15),
                 row("それでも", "4 4 5 6", "4e"), row("こちらがいい", "3 4 5 6 5 5", "0e")])
# サビ3（別の和音）: 5小節の句。「つよいのわ」で芯（7度下→階段）。「ごほうびを」で6度跳び上がってのばす
SG.sing("サビ3", [row("つよいのわ", "1' 2 3 4 3", "2s"), row("へいき", "5 6 5", "0q"), row("だけど", "4 3 2", "4e"), row("えらばない", "5 5 3 5 6", "0e"), R_,
                  row("わたしの すきわ", "1' 2 b3 4 b3 2 b3", "2s 8e"), row("わたしが", "5 5 4 5", "0e"), row("きめる", "6 7 1'", "0q"),
                  row("みどりの あわと", "1' 2 3 4 6 5 4", "2s 8e"), R_,
                  row("しろい くもと", "3 3 5 6 5 3", "2s 8e"), row("あつく やいた", "5 6 1' 2 3 4", "0e 8e"), row("ごほうびを", "1 1 6 5 6", "0e"), R_, R_, R_])
SG.sing("A3", [row("おとなに", "5, 6, 1 2", "12s", 16), row("なるのわ", "3 3 2 1", "0e"), row("にがいを", "3 3 4 5", "12s", 16), row("しること", "6 5 3 2", "0e"), R_,
               row("そんな", "5 5 6", "12s", 16), row("きまりわ どこにも", "b3 2 1 2 b3 2 1 5,", "0e 8e", 15), row("ない", "2 1", "0q")])
# B2: 1小節の短い句をたたみかける
SG.sing("B2", [row("あまい", "3 5 6", "0e"), row("あつい", "4 6 1'", "0e"), row("うれしい", "5 7 1' 7", "0e"), row("それでいい", "6 5 3 2 3", "0e"), row("ほら", "5 1'", "8q", 16)])
# ラスサビ: いちばん高い F#5 は「さいごの」で1回だけ。最後は D（調の外）→ D# → E と半音ですべりこむ
SG.sing("ラスサビ", HEAD + [row("それだけで", "6 6 5 6 1'", "2s"), row("せかいわ", "1' b6 5 b6", "0e"), row("あまく はれる", "5 6 1' 1' 6 5", "0e 8e"), R_,
                           row("にがいのなんて", "3 3 3 3 2 1 2", "2s"), row("いらないの", "4 5 6 5 4", "0e"), row("さいごの", "5 6 1' 2'", "8s", 15),
                           row("ひとくちまで", "1' 6 5 3 5 6", "0e"), R_, row("あま", "b7 7", "8q", 16), row("く", "1'", "0q", 16)])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
HOOK = NEW("ぼやけたサインのフック（主役）", "kfbHazySinePluck", 0, 0.1, PL(0.3, 3.0, 200, 0.5), humanTiming=0.15)
FALL = [NEW(f"音程が落ちるパッド{i + 1}（フックとセット）", "kfbVelocityFallPad", -9, (-0.3, 0.3)[i], PL(0.36, 3.4, 220, 0.7), humanTiming=0.0) for i in range(2)]
POW = [NEW(f"ポワンと開く和音{i + 1}", "kfbPowanChord", -8, (0.28, -0.28, 0.12, -0.12)[i], PL(0.24, 2.4, 200, 0.5), duck=0.25, humanTiming=0.0) for i in range(4)]
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", -8, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
EP = [NEW(f"ガラスの電子ピアノ{i + 1}", "kfbDxGlassEp", -6, (-0.15, 0.0, 0.15)[i], PL(0.24, 2.4, 180, 0.3), humanTiming=0.2) for i in range(3)]
BELL = NEW("きらっとしたベル（答え）", "kfbBellStack", -8, -0.25, PL(0.3, 3.0, 400, 0.5), humanTiming=0.1)
PBASS = NEW("はじくベース", "kfbKawaiiPluckBass", -4, 0.0, [], humanTiming=0.15)
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.3)
FXS = NEW("効果音（しゅわ・ことん）", "kfbSodaFx", -2, 0.0, [{"type": "plate", "mix": 0.18, "size": 2.4, "tone": 0.0, "predelay": 10, "lowcut": 300}, {"type": "widen", "mix": 0.5}], humanTiming=0.0, keepBreak=True)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
FIZZ, ICE, SIZ, KNOCK = "C4", "D4", "E4", "F4"
_J = [0]
def vg(pat, pitch_of):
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
def sub(b, pat, lo=28): SUB.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def pbass(b, pat, lo=36): PBASS.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
def mv(line, key=KA, oct=4, vel=72):
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = key.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 1e-6, line
    return " ".join(t if t.startswith("R") else f"{t}%{110 if m == '!' else 46 if m == '?' else vel}" for t, m in zip(out, marks))
def ev(tr, b, at, note, L, vel): tr.ev.append((b * 4 + at, L, f"{note}:{L:g}%{vel}"))
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# フック（ぼやけたサインのプラック）: 1拍めは休み。7度下へ跳び下りて階段で戻る（芯）。休みを多く
HK = ["R:0.5 1':0.25! 2:0.25 3:0.5 4:0.5? R:0.5 6:0.25 5:0.25 3:1", "R:0.5 2':0.25! 3:0.25? 4:0.5 5:0.5 R:1 5:0.25 6:0.25 5:0.5",
      "R:0.5 7:0.25! 1:0.25? 2:0.5 3:0.5? R:0.5 5:0.5 7:1", "6:0.75! 5:0.25 3:0.5 2:0.5 R:0.5 3:0.25 2:0.25 1:1?"]
def hook(b, k, oct=4, vel=74):
    HOOK.bar(b, mv(HK[k % 4], KA, oct, vel))
    chord(FALL, b, "o-----------....", 60)                                # 音程が落ちるパッドとセット（離すと音程が落ちる）
# 答え（Aメロの歌のない小節）: ベル
ANS = ["R:2 5:0.25 6:0.25 1':0.5 6:1", "R:2.5 3:0.25 5:0.25 6:0.5 5:0.5"]
K4 = ("X...X...X...X...", "X...X...X...X.x.")
S4 = ("....X.......X...", "....X..o....X..o")
H4 = ("x.O.x.O.x.O.x.O.", "x.O.x.O.x.O.xxO.")
KT = ("X..x..x.X.......", "X..x..x...x.x...")                                 # 「3・3・2」
HT = ("x.o.x.o.x.o.x.o.", "x.o.x.o.x.o.xOo.")
FILL = dict(k="X.......X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t=NO, c=NO)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in ("サビ1", "サビ2", "サビ3", "ラスサビ"):
        if n == "サビ1" and i < 2:                                      # 泡の「しゅわ」と声だけで1句 → 3小節めから全員
            if i == 0: ev(FXS, b, 0.0, FIZZ, 2.0, 96)
            else: ev(FXS, b, 1.0, FIZZ, 2.0, 70); chord(FALL, b, "........o-------", 58); D.set(b, NO, "............oXXX", NO)
            continue
        if n == "ラスサビ" and i == 12:                                  # 最後の前に、1小節だけ ドラムが止まって和音だけのびる（音の種類を減らす）
            sub(b, "X---------------"); chord(BEND, b, "X---------------", 64); chord(EP, b, "x---------------", 66); chord(FALL, b, "o---------------", 60)
            D.set(b, "X...............", NO, NO); continue
        if n == "ラスサビ" and i == 14:                                  # 歌の最後の「く」で全員が1打 → のばして終わる（後奏なし）
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
            sub(b, "X---------------"); pbass(b, "X---------------"); chord(POW, b, "X---------------", 66); chord(EP, b, "x---------------", 66)
            chord(FALL, b, "o---------------", 60); ev(FXS, b, 0.0, FIZZ, 2.0, 80); continue
        D.set(b, K4[i % 2], S4[i % 2], H4[i % 2])
        if i % 4 == 0: CRASH(b)
        sub(b, "X-------x-------" if i % 2 == 0 else "X-------x---x---"); pbass(b, ("X-.x..X-..x.X-.r", "X-.x..X-..x.r-x.")[i % 2])
        chord(BEND, b, "X-------o-------" if i % 2 == 0 else "X---------o-----", 64)
        chord(POW, b, ("..x...x...x...x.", "..x...x.x.x...x.")[i % 2], 69)
        chord(EP, b, "x-------x-------", 66)
        if n in ("サビ3", "ラスサビ"): chord(FALL, b, "o---------------", 58)
        vrest = (n in ("サビ1",) and i in (3, 7)) or (n in ("サビ2",) and i in (3, 7)) or (n == "サビ3" and i in (4, 9, 13, 14, 15)) or (n == "ラスサビ" and i in (3, 7, 12))
        if vrest: hook(b, i, 4, 66)                                     # 歌のない小節は、フックが1オクターブ上で答える
        if n == "サビ1" and i == 2: FXB.add(b, 0, "impact", 2)
        if last and n != "ラスサビ": put_bar(D, b, FILL); FXB.add(b, 2, "riser", 2)
    elif n == "A早口":                                                  # 倍の速さ: キックが細かく、ハイハットは16分。ガラスの電子ピアノを短く
        put_bar(D, b, dict(k=("X.X...X.X.X...X.", "X.X...X.X.X.X...")[i % 2], s="....X.......X...", h="xxxxxxxxxxxxxxxx", t=NO, c=NO))
        sub(b, "X-------X-------"); pbass(b, ("X.x.X.x.X.x.X.x.", "X.x.X.x.X.x.r.x.")[i % 2])
        chord(EP, b, ("x.x...x.x.x...x.", "x.x...x...x.x...")[i % 2], 66)
        if i == 0: CRASH(b); ev(FXS, b, 0.0, FIZZ, 2.0, 70)
        if i in (3, 7): BELL.bar(b, mv(ANS[i // 4 % 2], KA, 4, 64))
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X...X.X.oXXX", h="x.x.x.x.........", t=NO, c=NO)); FXB.add(b, 2, "down", 2)
    elif n in ("A1", "A2", "A3"):                                      # A: 「3・3・2」のキック。ガラスの電子ピアノの和音と、はじくベース
        D.set(b, KT[i % 2], "................" if (n == "A1" and i < 4) else ("....o.......X...", "............X..o")[i % 2], HT[i % 2])
        pbass(b, ("X--x--x-X-------", "X--x--x---x.x...")[i % 2]); sub(b, "x---------------")
        chord(EP, b, ("x-----x---x-----", "x---------x-x---")[i % 2], 64)
        if (n == "A2" and i in (2, 3, 6)) or (n == "A1" and i in (8,)) or (n == "A3" and i in (4,)): BELL.bar(b, mv(ANS[i % 2], KA, 4, 62))
        if n in ("A2", "A3"): chord(FALL, b, "o---------------", 56)
        if S.chords[b] == "Gmaj7": chord(BEND, b, "X---------------", 62)  # 調の外の G で、和音が曲がって入る
        if n == "A2" and i == 0: ev(FXS, b, 0.0, KNOCK, 0.5, 90)            # となりのグラスが置かれる「ことん」
        if last: put_bar(D, b, FILL); FXB.add(b, 0, "riser", 4)
    elif n in ("B1", "B2"):                                            # B: 和音がふくらむ。ライドで前へ
        chord(BEND, b, "X-------o-------", 62); sub(b, "X-------X-------"); pbass(b, "X-------x-------")
        put_bar(D, b, dict(k=("X.......X.......", "X.....x.X.......")[i % 2], s="....X.......X...", h=NO, t=NO, c="r.r.R.r.r.r.R.r."))
        chord(EP, b, "x---x---x---x---", 64)
        if n == "B1" and i == 4: ev(FXS, b, 0.0, KNOCK, 0.5, 96)         # 「ひと息で ほして」→ グラスを置く
        if last:
            if n == "B1": put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c=NO)); FXB.add(b, 2, "rev", 2)
            else: put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c=NO)); FXB.add(b, 0, "riser", 4)      # ラスサビの前は、1打だけで止める
    elif n == "静か":                                                   # のどが熱い一瞬: ドラムなし。調の外の C の和音を、電子ピアノと落ちるパッドで
        chord(EP, b, "x-------x-------" if i < 2 else "x---------------", 62); chord(FALL, b, "o---------------", 60); sub(b, "x---------------")
        pbass(b, "X---------------")
        if i == 0: ev(FXS, b, 0.0, FIZZ, 2.0, 60)
        if last: D.set(b, NO, "........x.x.xXXX", NO); FXB.add(b, 0, "riser", 4)
    elif n in ("ドロップ1", "フック", "ドロップ2"):                        # ドロップ: 4つ打ち＋ポワンと開く和音（主役）＋フック。ドロップ1の前半はテトの「しゅわ」
        big = n == "ドロップ2"
        D.set(b, K4[i % 2], S4[i % 2], H4[i % 2] if big or n == "フック" else "..O...O...O...O.")
        sub(b, ("X--X--X-X--X--X-", "X--X--X-X--X--r-")[i % 2]); pbass(b, ("X-.x..X-..x.X-.r", "X-.x..X-..x.r-x.")[i % 2])
        chord(POW, b, ("X--x--x-x--x--x-", "X--x--x---x.x-x-")[i % 2] if n != "フック" else "X-------x-------", 70)
        if n == "フック" or (n == "ドロップ1" and i >= 8) or big: hook(b, i, 4, 78 if big else 72)
        if n == "フック": chord(EP, b, "x-------x-------", 64)
        if big and i >= 4: chord(BEND, b, "X-------o-------", 64)
        if i == 0: CRASH(b); FXB.add(b, 0, "impact", 2); ev(FXS, b, 0.0, FIZZ, 2.0, 84)
        if i == 8 and n != "フック": ev(FXS, b, 0.0, FIZZ, 2.0, 70)
        if last: put_bar(D, b, FILL); FXB.add(b, 2, "riser", 2)
FXB.write()

# ================= 楽器の表情（打ちこんだ音をそのまま鳴らさない） =================
mark(HOOK, chain(RUN_LEGATO, SHORT_STAC, LONG_DIM))
mark(BELL, chain(RUN_LEGATO, LONG_DIM))
for tr in EP: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.25 else "")
for tr in FALL: mark(tr, lambda e: "<")
for tr in BEND: mark(tr, lambda e: "<" if e["L"] >= 1 else "")
for tr in POW: mark(tr, lambda e: "'" if e["L"] <= 0.5 else "")
mark(PBASS, SHORT_STAC)
S.fade_out = 0
S.desc = ("仮: える姉さんの曲（名前は歌詞に入れない）。重音テト（キュート主体・3重・声にFX）の Kawaii future bass（132・ホ長調・約4分7秒）。"
          "お酒は好きではなく、甘い物と厚いお肉と、白い雲をのせた緑の泡が好きなお姉さん。強いのは平気、でも選ばない。"
          "泡の「しゅわ」と声だけで始まり、歌の最後の音で全員が1打して終わる。効果音（kfbSodaFx）は自作")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, TETO_VOICES
path = _sys.argv[1]
if VOCAL:
    backing(path, 0.9)
    def tune(x):                                                       # 調声（この曲用）: 早口はゆらさず切る。サビは頭を強く、大きく跳ぶ所でしゃくる。静かな場面は話すように
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":
            if L_ >= 1.0: mk += "~"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 0.75: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 0.75: mk += "~"
        elif k == "bridge":
            if L_ >= 1.0: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 5, "pre": 12, "chorus": 16, "bridge": 6, "outro": 8, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.14, slash=0.4, vib_min_beats=1.0, vib_start=0.45, auto=0.45, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": 0.0, "chorus": 0.13, "bridge": -0.18, "drop": -0.1}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.05 if n_ == "ラスサビ" else 0) + (-0.1 if n_ == "サビ1" and q == 0 else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    harmony(path, S, [("ラスサビ", 0, 12, KA)], steps=2, vol=0.17)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; new = []                                   # 声の3つ重ね: 真ん中＝キュート（本線）・左＝クリア・右＝ウィスパー
    main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.18
    rng = {n_: (b0 * S.beats, (b0 + L_) * S.beats, k_) for n_, b0, L_, k_ in S.scenes}
    def lay_dyn(d0):
        out = []
        for t_, g_ in d0:
            k_ = next((k for a_, b_, k in rng.values() if a_ <= t_ < b_), "")
            out.append([t_, round(g_ + (-0.15 if k_ in ("verse", "bridge") else 0.05 if k_ == "chorus" else 0.0), 3)])
        return out
    for v_, vol_, pan_, hp_ in (("clear", 0.42, -0.32, 0.35), ("whisper", 0.4, 0.32, 0.4)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_]))
        lay.update({"volume": vol_, "pan": pan_, "vibratoRate": main["vibratoRate"], "vibrato": 22, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.2,
                    "scoop": 0.08, "dynamics": lay_dyn(main["dynamics"])}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]
    js["vocalDouble"] = [{"from": a_, "to": b_, "amount": 0.06} for a_, b_, k_ in rng.values() if k_ == "chorus"]
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.06; js["human"] = 0.4
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("patch") in ("kfbKawaiiSub", "kfbKawaiiPluckBass"): p_["lockToKick"] = True
    if p_.get("instrument") in ("kick", "snare", "hihat", "crash", "tom"): p_["volume"] = round(p_["volume"] * 0.8, 4)
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
