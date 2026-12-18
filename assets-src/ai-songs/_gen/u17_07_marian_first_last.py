# U17-07「最初で最後」（仮）First and Last — NIKKE のマリアンの曲（名前・ゲームの言葉は歌詞に入れない）。ピアノだけ（＋テトの声3重・FX）。
# 2026-12-18 人間「マリアンでピアノオンリー曲を作りましょう。規定通り8分音符以外も使う。伸ばし。強弱も着けるようにしてください。
#   ピアノはぬれた導火線と同じのを使いましょう。声は3重FXもつけましょう」→（表と歌詞）→「手数多め、テンポ140」
# 物語: 名前と花をくれた人を、記憶を消されても、体を変えられても想い続け、その人が生きる世界を守るために自分から遠く（黒い月）へ行く。
# 140・変ロ短調（最後のサビで変ニ長調へ抜ける）・164小節（約4分41秒）。形: くじ（form_dice.py --skeleton 121801 270）。テンポ 140 に上げたので場面を少しずつのばした
#   始まり＝ピアノの右手のソロ（くじ）／終わり＝くじは「テンポを落とす」だが、ぬれた導火線と同じになるので、最後の和音をペダルでのばして響きが消えるまで待つ形に変えた
# 旋律の芯（くじ）: 付点で同じ音を3回打ち、1オクターブ下へ落ちる。崩し: 調の外の音を強い拍に置いて半音ですべりこむ
# この曲だけのもの: 最初の歌の句（白い布をむすんでくれた所）を、終わりで1オクターブ高く・とても弱く弾き直す
# ピアノ: ぬれた導火線と同じ Salamander（--piano salamander）と同じ残響（plate 0.24・3.0）。手数多め: 左手の3・3・2と16分の分散、右手の16分の分散・駆け上がり・3連・付点
from kp10_lib import *
import os as _os, sys as _sys, re as _re, copy as _copy, math as _math
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 140
S = Song("99", "u17-07-marian-first-last", "最初で最後（仮）", "First and Last", BPM, 4, "Bb", "minor", "ピアノだけの歌（140・変ロ短調・名前をくれた人）")
S.kit = "electro"; S.flags = S.flags + " --piano salamander --space room --space-wet 0.08"
KA = Key("Bb", "minor")
CH = [("静か1", "intro", ["Bbm9", "Bbm9", "Gbmaj7#11", "Gbmaj7#11", "Ebm9", "Ebm9", "Fsus4", "F7b9", "Bbm9", "Bbm9", "Gbmaj9", "Gbmaj9", "Ebm9", "Ebm9", "Db/F", "Db/F", "Gbmaj7#11", "Ab6", "Fsus4", "F7b9"]),
      ("サビ別", "chorus", ["Gbmaj9", "Ab6", "Fm7", "Bbm9", "Gbmaj9", "Ab6", "Db/F", "Db/F", "Gbmaj9", "Ab6", "Fsus4", "F7b9"]),
      ("ドロップ", "drop", ["Bbm9", "Gbmaj7#11", "Ebm9", "F7b9"] * 3 + ["Bbm9", "Gbmaj7#11", "Fsus4", "F7b9"]),
      ("静か2", "verse", ["Ebm9", "Bbm9", "Cdim7", "Fsus4", "Gbmaj7#11", "Db/F", "Ebm9", "F7b9", "Bbm9", "Gbmaj9", "Ab6", "Fsus4"]),
      ("にせ1", "build", ["Gbmaj9", "Ab6", "Bbm9", "Ab6", "Gbmaj9", "Ab6", "Fsus4", "Fsus4"]),
      ("静か3", "verse", ["Bbm9", "Bbm9", "Gbmaj7#11", "Gbmaj7#11", "Ebm9", "Ebm9", "Fsus4", "F7b9"]),
      ("A1", "verse", ["Bbm9", "Ab6", "Gbmaj9", "Fm7", "Ebm9", "Fm7", "Gbmaj9", "Ab6"]),
      ("にせ2", "build", ["Ebm9", "Fm7", "Gbmaj9", "Ab6", "Ebm9", "Fm7", "Gbmaj9", "Fsus4"]),
      ("A2", "verse", ["Bbm9", "Ab6", "Gbmaj9", "F7b9", "Bbm9", "Ab6", "Gbmaj9", "Db/F", "Ebm9", "Fm7", "Gbmaj9", "Ab6", "Bbm9", "Gbmaj7#11", "Fsus4", "F7b9"]),
      ("A倍", "verse", ["Gbmaj9", "Ab6", "Bbm9", "Bbm9", "Gbmaj9", "Ab6", "Cdim7", "F7b9"]),
      ("新しい歌", "pre", ["Bbm9", "Gbmaj9", "Dbadd9", "Ab6", "Bbm9", "Gbmaj9", "Ebm9", "Fsus4", "Gbmaj9", "Ab6", "Fm7", "Bbm9", "Gbmaj9", "Ab6", "Dbadd9", "Db/F", "Gbmaj9", "Ab6", "Fsus4", "Ab6"]),
      ("サビ", "chorus", ["Dbmaj9", "Ab/C", "Bbm9", "Gbmaj9", "Dbmaj9", "Ab/C", "Gbmaj7#11", "Ab6"] * 2),
      ("終わり", "outro", ["Bbm9", "Gbmaj9", "Dbadd9", "Ab6", "Bbm9", "Gbmaj9", "Ebm9", "Fsus4", "Gbmaj9", "Ab6", "Dbmaj9", "Dbmaj9"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 164, S.nb
S.keep_vocal_notes = True; S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S)

# ================= 歌（1＝Bb3。テトの音域 A3〜F#5 → 7,〜5'） =================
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
# 歌のリズムは言葉のまとまりで置く（2026-12-18 決まり）。spec は、まとまりごとに「入る位置（16分。2小節なら 0〜31）＋細かさ（s16分・e8分・d付点8分・q4分・t3連の8分）」
def line(text, deg, spec, hold=None, bars=None):
    assert "っ" not in text and "ー" not in text, text
    chunks = text.split(); specs = spec.split(); assert len(chunks) == len(specs), (text, spec)
    d = deg.split(); ms = [m for c in chunks for m in morae(c)]; assert len(d) == len(ms), (text, len(ms), len(d))
    G = []
    for c, sp in zip(chunks, specs):
        p = int(sp[:-1]); u = {"s": 1, "e": 2, "d": 3, "q": 4}[sp[-1]]
        G.append([(p + k * u, u) for k in range(len(morae(c)))])
    flat = [x for g in G for x, _ in g]
    assert all(a < b for a, b in zip(flat, flat[1:])), (text, flat)
    nb = bars or (flat[-1] // 16 + 1); hold = hold if hold is not None else nb * 16 - 2
    ends = []
    for gi, g in enumerate(G):
        for k, (x, u) in enumerate(g):
            if k < len(g) - 1: e = g[k + 1][0]
            elif gi < len(G) - 1:
                nx = G[gi + 1][0][0]; e = nx if nx - x <= 2 * u else x + u
            else: e = max(hold, x + 1)
            ends.append(min(e, (x // 16 + 1) * 16))                                     # 小節をまたいでのばさない（小節の終わりで切る）
    rows = []
    for bi in range(nb):
        pat = ["."] * 16; dd = []; kk = []
        for x, e, dg, m in zip(flat, ends, d, ms):
            if x // 16 != bi: continue
            pat[x % 16] = "x"
            for q in range(x + 1, e): pat[q % 16] = "-"
            dd.append(dg); kk.append(m)
        rows.append(("".join(pat), " ".join(dd), "".join(kk)) if dd else R_)
    return rows
R = lambda n=1: [R_] * n
SG.sing("静か1", R(8) + line("てつの においの そらの したで", "5 5 b6 5 4 b3 4 5 b6 b7 1' b7 5", "8e 14e 22e 28s") + R()
        + line("あなたわ わたしの うでに まいた", "b3 4 5 b6 5 4 b3 4 5 4 b3 2 b3 1", "8e 16s 21e 27s") + R()
        + line("しろい ぬのを ゆびで むすんで", "5 5 5 5, 1 b3 4 5 4 b3 4 5 1", "8e 14e 20s 24e") + R()
        + line("いみなんて ないはずなのに", "b6 5 4 b3 4 5 4 b3 2 b3 1 1", "8e 18e") + R())
SG.sing("サビ別", line("ほどけ ないで", "5' 5' 5' 5 b6 5", "0d 9e", 15) + line("しろい むすびめ", "4' b3' 2' b3' 2' 1' b7", "0e 6e", 15)
        + line("むねの おくが", "b3' b3' b3' b3 4 5", "0d 9e", 15) + line("あたたかく なる", "b6 b7 1' 2' b3' 2' 1'", "0e 10e", 15)
        + line("めいれい よりも", "5 5 #4 5 b6 b7 1'", "0s 6e", 15) + line("はやく うごく", "2' 2' 2' 2 4 5", "0d 9e", 15)
        + line("これが こころと", "b6 b7 1' 2' 1' b7 b6", "0e 6e", 15) + line("はじめて しる", "5 b6 5 4 5 5", "0e 10e", 14)
        + line("ほどけ ないで", "5' 5' 5' 5 b6 5", "0d 9e", 15) + line("しろい むすびめ", "4' b3' 2' 1' b7 b6 5", "0e 6e", 14) + R(2))
SG.sing("静か2", line("あかく そまる めの おくで", "1 b3 4 4 b3 2 b3 4 5 b6 5", "4e 10e 16e 20e") + R()
        + line("あなたの こえが とおざかる", "b3 4 5 b6 5 4 b3 4 5 4 b3 2", "4e 12e 18e") + R()
        + line("あなたの てを ひたいえ みちびき", "5 5 b6 5 b6 b7 1' b7 b6 5 4 5 b6 5", "4s 8e 12s 16e") + R()
        + line("ありがとうと わらえたかな", "b3 4 5 b6 5 4 b3 2 b3 4 2 1", "4e 18e") + R())
SG.sing("静か3", line("なにもかも", "5 4 b3 2 1", "4e", 15) + R() + line("わすれても", "b3 2 1 7, 1", "4e", 15) + R()
        + line("なまえだけ", "5 b6 5 4 b3", "4e", 15) + R() + line("よんでいた", "4 b3 2 b3 1", "4e", 15) + R())
SG.sing("A1", line("しろい へやで めを さまして", "1 b3 4 5 4 b3 2 b3 4 5 4 b3", "14s 18e 24e 28s", 32)
        + line("ことばを ひとつ ずつ ならう", "b3 4 5 b6 5 4 b3 4 5 4 b3 4", "14s 18e 24e 28s", 32)
        + line("はじめて おぼえた ことばわ あなた", "5 5 b6 5 4 b3 4 5 b6 b7 1' b7 5 b6 5", "14s 18s 24e 34e", 46) + R())
SG.sing("A2", line("はなを ひとつ くれた ひを", "5 5 5 5, b7, 1 2 b3 4 5 b3", "0d 9e 16e 22e") + line("からだの どこにも ない ばしょで", "4 4 b3 4 5 b6 5 4 b3 2 b3 2 1", "0e 8e 16e 20e") + R()
        + line("わたしわ いまも おぼえてる", "5 5 5 5, 1 b3 4 5 b6 5 4 b3", "0d 12e 18e") + line("それを たましいと よぶ のなら", "b6 b6 b7 1' 2' b3' 2' 1' b7 b6 5 b6 5", "0e 6e 16e 20e") + R()
        + R(6))
SG.sing("A倍", line("よわいと いわれても", "5 5 4 b3 4 5 b6 5 4", "8s 12e") + line("まもりたい ものが ある", "b3 4 5 b6 b7 1' b7 b6 5 5", "8s 14e 20e")
        + line("こわくても もう にげない", "5' 5' 5' 5 4 b3 4 5 b6 5 4", "8s 14e 18e") + R(2))
SG.sing("新しい歌", line("あなたの いきる せかいの ため", "1 b3 4 5 b6 5 4 5 4 b3 2 b3 1", "0e 8e 14e 22e") + R()
        + line("わたしわ おうかんを えらぶの", "b3 4 5 b6 b7 1' b7 b6 5 4 5 b6 5", "0e 8e 18e") + R()
        + line("くろい つきに みを とじて", "5 5 b6 b7 1' b7 b6 5 4 5 4", "0e 6e 12e 16e") + R()
        + line("この ほしを そだて なおす", "b6 b7 1' 2' 1' b7 b6 b7 1' b7 b6", "0e 4e 10e 16e") + R()
        + line("なんねんも あえない けれど", "1' 1' 1' 1 b3 4 5 b6 5 4 b3 4", "0d 15e 23e") + R()
        + line("それでも いかなきゃ いけないの", "b6 b7 1' 2' b3' 2' 1' b7 1' b7 b6 5 4", "0e 8e 16e") + R() + R(2))
C1 = [("あなたが くれた しろい ぬくもり", "b3 1' 1' b7 b6 b7 1' b7 b6 5 4 5 b6 5", "0e 8e 14e 20e"),
      ("ほどけない まま そらえ つれてく", "b6 b7 1' 2' b3' 1' b7 b6 b7 1' b7 b6 5 b6", "0e 10e 16e 22e"),
      ("さよならわ いわないで", "4 2' 1' b7 b6 b6 b7 1' b7 b6", "0e 12e"),
      ("また あう ひまで はなを そだてる", "5 b6 b7 1' 2' 1' b7 b6 b7 1' b3' 2' 1' 1'", "0e 4e 8e 14e 20e")]
C2 = [("あなたが くれた しろい ぬくもり", "b3 1' 2' b3' 4' b3' 2' 1' b7 1' 2' 1' b7 1'", "0e 8e 14e 20e"),             # 2回め: いちばん高い音（5'）はここだけ
      ("ほどけない まま そらえ つれてく", "b6 b7 1' 2' b3' 4' 5' 4' b3' 2' b3' 2' 1' b7", "0e 10e 16e 22e"),
      ("さよならわ いわないで", "4 2' 1' b7 b6 b6 b7 1' 2' b3'", "0e 12e"),
      ("また あう ひまで はなを そだてる", "5 b6 b7 1' 2' 1' b7 b6 b7 1' b3' 2' b3' b3'", "0e 4e 8e 14e 20e")]
SG.sing("サビ", [r for x in C1 + C2 for r in line(*x)])
SG.sing("終わり", line("よばないで でも よんで ほしい", "5 5 b6 5 4 b3 4 5 4 b3 2 b3 1", "0e 10e 14e 20e") + line("かけてきた あなたの てに", "b3 4 5 b6 5 4 5 b6 5 4 5", "0e 12e 20e") + R()
        + line("はじめの ひと おなじ こえで", "5 5 5 5, b7, 1 2 b3 4 5 b3 4", "0d 12e 16e 22e") + line("わたしわ ここに いると こたえた", "4 4 b3 4 5 5 4 b3 4 5 b6 5 4 b3", "0e 8e 14e 20e", 31) + R(3))
assert not SG.BAD, SG.BAD

# ================= ピアノ（ぬれた導火線と同じ Salamander と残響） =================
PFX = lambda hp: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": 0.24, "size": 3.0, "tone": -0.1, "predelay": 25, "lowcut": 300}]
PT = lambda name, pan, hp=120, ht=0.4: S.track(name, "piano", volume=0.15, pan=pan, reverb=0.0, fx=PFX(hp), humanTiming=ht)
PR = PT("ピアノ（右手の旋律）", 0.1)
PO = PT("ピアノ（右手の旋律・オクターブ下）", 0.06)
PA = [PT(f"ピアノ（右手の分散{i + 1}）", (0.16, 0.12)[i]) for i in range(2)]
PC = [PT(f"ピアノ（右手の和音{i + 1}）", (0.14, 0.08, 0.02)[i], ht=0.3) for i in range(3)]
PL = [PT(f"ピアノ（左手{i + 1}）", (-0.12, -0.08)[i], hp=35) for i in range(2)]
FXT = lambda name, v, pn=0.0, rv=0.35: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
class _NoFx:                                                                             # 2026-12-18 人間「曲にFXはいらない。声にFXかけて欲しい。」→ 曲の効果音は入れない
    def add(self, *a, **k): pass                                                         #   声の FX は書き出したあとに tools/vt3/vocal_fx.py で歌のステムにかける（残響・きらめき・響きの広がり）
    def write(self): pass
FXB = _NoFx()

def ev(tr, t, L, note, vel): tr.ev.append((t, L, f"{N(note) if isinstance(note, int) else note}:{L:g}%{max(1, min(127, int(round(vel))))}"))
def bpc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def lo(b, base=34): return base + ((bpc(S.chords[b]) - base) % 12)                     # 左手の根音（A#1〜A2）
def tones(b, center, n=4): return sorted(voice(S.chords[b], center, n))
# 左手の型（step, 根音からの音程（'t'＝和音の中の音）, 長さ(拍), 強さの割合）
def lh(b, kind, v):
    r = lo(b); ct = tones(b, 52, 3)
    if kind == "hold":                                                                   # 根音と5度をのばす（ペダル）
        ev(PL[0], b * 4, 4, r, v); ev(PL[1], b * 4 + 2, 2, r + 7, v * 0.7)
    elif kind == "tres":                                                                 # 3・3・2（0・6・12）。オクターブで
        for st, L, k in ((0, 1.5, 1.0), (6, 1.5, 0.82), (12, 1.0, 0.9)):
            ev(PL[0], b * 4 + st * 0.25, L, r, v * k); ev(PL[1], b * 4 + st * 0.25, L, r + 12, v * k * 0.8)
    elif kind == "roll":                                                                 # 16分の分散（根音・5度・オクターブ・和音の音）。2つのトラックで交互に鳴らして響きを重ねる
        seq = [r, r + 7, r + 12, ct[1], ct[2], r + 12, r + 7, r + 12, r, r + 7, r + 12, ct[1], ct[2] + 12 if ct[2] + 12 < 72 else ct[2], ct[1], r + 12, r + 7]
        for st, n in enumerate(seq): ev(PL[st % 2], b * 4 + st * 0.25, 0.5, n, v * (1.0 if st % 4 == 0 else 0.62 if st % 2 else 0.74))
    elif kind == "four":                                                                 # 4つ打ちのオクターブ（サビ）
        for st in (0, 4, 8, 12):
            ev(PL[0], b * 4 + st * 0.25, 1.0, r, v * (1.0 if st in (0, 8) else 0.85)); ev(PL[1], b * 4 + st * 0.25, 1.0, r + 12, v * 0.8)
    elif kind == "tres16":                                                               # 3・3・2 の頭をオクターブで、あいだを16分の5度とオクターブで埋める
        for st in range(16):
            if st in (0, 6, 12): ev(PL[0], b * 4 + st * 0.25, 0.75 if st < 12 else 1.0, r, v)
            n = (r + 12, r + 7, r + 12)[st % 3] if st not in (0, 6, 12) else r + 12
            ev(PL[1], b * 4 + st * 0.25, 0.25, n, v * (0.8 if st in (0, 6, 12) else 0.5))
# 右手の分散（歌の下は弱く。16分で和音の音を上下に）
ARP = {"up": [0, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3], "wave": [0, 2, 1, 3, 2, 4, 3, 2, 0, 2, 1, 3, 2, 4, 3, 1], "fall": [4, 3, 2, 1, 3, 2, 1, 0, 4, 3, 2, 1, 2, 1, 0, 1]}
def arp(b, v, kind="wave", center=70, rest=()):
    t5 = tones(b, center, 4); t5 = t5 + [t5[0] + 12]
    for st, idx in enumerate(ARP[kind]):
        if st in rest: continue
        ev(PA[st % 2], b * 4 + st * 0.25, 0.5, t5[idx], v * (1.0 if st % 4 == 0 else 0.7 if st % 2 else 0.82))
def chords(b, pat, v, center=72, L=None):
    t3 = tones(b, center, 3); i = 0
    while i < 16:
        if pat[i] in "Xxo":
            n = 1
            while i + n < 16 and pat[i + n] == "-": n += 1
            for j, tr in enumerate(PC): ev(tr, b * 4 + i * 0.25, L or n * 0.25, t3[j], v * {"X": 1.12, "x": 1.0, "o": 0.66}[pat[i]] - 3 * j)
            i += n
        else: i += 1
def _down(nm):                                                                           # 音名を1オクターブ下に（例 Bb5 → Bb4）
    m = _re.match(r"([A-G][#b]?)(-?\d+)$", nm); return f"{m[1]}{int(m[2]) - 1}"
def mel(tr, b, s, oct=4, v=80, ob=None):                                                  # 旋律（1小節。!＝強く・?＝弱く）。ob があれば1オクターブ下を重ねる
    toks = s.split(); mk = [("!" if x.endswith("!") else "?" if x.endswith("?") else "") for x in toks]
    out = KA.mel(" ".join(x.rstrip("!?") for x in toks), oct=oct).split(); t = b * 4; tot = 0
    for x, m in zip(out, mk):
        nm, L = x.split(":")[0], float(x.split(":")[1]); tot += L
        if nm != "R":
            vv = v * (1.22 if m == "!" else 0.62 if m == "?" else 1)
            tr.ev.append((t, L, f"{nm}:{L:g}%{int(min(127, vv))}"))
            if ob is not None:
                ob.ev.append((t, L, f"{_down(nm)}:{L:g}%{int(min(127, vv * 0.72))}"))
        t += L
    assert abs(tot - 4) < 0.01, (s, tot)
def run(b, st, n, v, up=True, center=76):                                                 # 16分の駆け上がり／駆け下り（調の音で）
    pcs = sorted({(PCX["Bb"] + x) % 12 for x in (0, 2, 3, 5, 7, 8, 10)})
    start = center - (n // 2 if up else -n // 2)
    notes = [x for x in range(start - 12, start + 30) if x % 12 in pcs]
    k0 = min(range(len(notes)), key=lambda i: abs(notes[i] - start)); seq = notes[k0:k0 + n] if up else notes[k0 - n + 1:k0 + 1][::-1]
    for k, n_ in enumerate(seq): ev(PR, b * 4 + (st + k) * 0.25, 0.25, n_, v * (0.7 + 0.3 * k / max(1, len(seq) - 1)) if up else v * (1 - 0.3 * k / max(1, len(seq) - 1)))
def trip(b, beat, v, center=79):                                                           # 3連の8分で和音の上の音をくるりと
    t3 = tones(b, center, 3)
    for k, n_ in enumerate((t3[2], t3[1], t3[2])): ev(PR, b * 4 + beat + k / 3, 1 / 3, n_, v * (1.0, 0.75, 0.85)[k])
# 右手のソロの旋律（芯＝付点で同じ音を3回打ってオクターブ下へ。崩し＝#4・#7 を強い拍に）。1＝Bb4
SOLO = ["5':0.75! 5':0.75 5':0.5 5:1 R:0.5 b6:0.25 b7:0.25", "1':1.5 b7:0.25 b6:0.25 5:1 #4:0.5! 5:0.5",
        "b6':0.75! b6':0.75 b6':0.5 b6:1 b7:0.333 1':0.333 2':0.334", "b3':1.5 2':0.5 1':0.5 b7:0.5 1':1",
        "4':0.75! 4':0.75 4':0.5 4:0.5 5:0.25 b6:0.25 b7:0.25 1':0.25 2':0.25 b3':0.25", "4':1 b3':0.5 2':0.5 b3':0.75 2':0.25 1':0.5 b7:0.5",
        "5':0.5 4':0.25 b3':0.25 2':0.25 1':0.25 b7:0.25 b6:0.25 5:1 #4:0.5 5:0.5", "#7:1.5! 2':0.5 4':1 R:1"]
SOLO2 = ["5':0.75! 5':0.75 5':0.5 5:0.5 b6:0.25 b7:0.25 1':0.5 2':0.5", "b3':0.75! 2':0.25 1':0.5 b7:0.5 1':0.333 b7:0.333 b6:0.334 5:1",
         "b6':0.75! b6':0.75 b6':0.5 b6:0.25 b7:0.25 1':0.25 2':0.25 b3':0.5 4':0.5", "5':1.5 4':0.25 b3':0.25 2':1 1':1",
         "4':0.75! 4':0.75 4':0.5 4:0.25 5:0.25 b6:0.25 b7:0.25 1':0.5 2':0.5", "b3':0.333 2':0.333 1':0.334 b7:0.333 1':0.333 2':0.334 b3':1 4':1",
         "5':0.25! 4':0.25 b3':0.25 2':0.25 1':0.25 b7:0.25 b6:0.25 5:0.25 #4:0.5! 5:0.5 b6:0.5 #7,:0.5", "1:3! R:1"]
SV = {"静か1": 46, "サビ別": 70, "ドロップ": 84, "静か2": 50, "にせ1": 60, "静か3": 42, "A1": 58, "にせ2": 62, "A2": 64, "A倍": 74, "新しい歌": 56, "サビ": 94, "終わり": 66}

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1; v = SV[n]
    if n == "静か1":                                                                     # 右手のソロ → 5小節めから左手 → 9小節めから歌の下で弱い分散
        if i < 8:
            mel(PR, b, SOLO[i], v=v + 2 + i)                                        # 2026-12-18 確認: ソロのあと急に小さくなった（-9.6dB）→ ソロを控えめに
            if i >= 4: lh(b, "hold", v)
        else:
            lh(b, "tres" if i >= 12 else "hold", v + 6 + (i - 8)); arp(b, v - 2 + (i - 8), "wave", 68)
            if i == 8: run(b, 0, 6, v + 8)                                              # 歌が入るまでの半小節をつなぐ
            if i % 3 == 2: run(b, 10, 6, v + 6)                                          # 歌の休みに短い駆け上がり
        if last: FXB.add(b, 2, "riser", 2)
    elif n == "サビ別":                                                                   # 1小節の短い句の下で、左手が3・3・2で歩き出す。右手は弱拍に和音
        lh(b, "tres16", v); chords(b, "..x...x...x..o.." if i % 2 == 0 else ".x..x...x.x...o.", v - 6, 74)
        if i in (3, 7): trip(b, 3, v)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if i >= 10: arp(b, v - 4, "up", 72)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ドロップ":                                                                 # 歌なし。右手の旋律をオクターブで、左手は16分の分散。4小節ごとに駆け上がり・3連
        vd = v - (14 if last else 0)                                                   # 最後の小節は小さくしていって静か2へ
        mel(PR, b, (SOLO + SOLO2)[i], v=vd + (6 if i % 4 == 0 else 0), ob=PO); lh(b, "roll", vd - 6 + (i % 4) * 2)
        chords(b, "X.......o.......", v - 14, 64)
        if i % 4 == 3 and i < 15: run(b, 12, 4, v)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if i == 8: FXB.add(b, 0, "impact", 2)
        if last: FXB.add(b, 2, "down", 2)
    elif n == "静か2":                                                                   # 休みから入る歌の下で、のばす和音（小さくしていく）と弱い分散。3小節めごとに下る分散
        vq = v + (8 if i == 0 else 0)
        lh(b, "hold", vq); chords(b, "x---------------", vq - 4, 70)
        if i % 3 == 2: arp(b, v - 6, "fall", 74)
        else: arp(b, v - 14, "wave", 66, rest=tuple(range(0, 4)))
    elif n in ("にせ1", "にせ2"):                                                         # 盛り上がりかけて、1音だけ残して落とす
        top = L - 3; vv = v + min(i, top) * 5 - max(0, i - top + 1) * 8               # 2026-12-18 確認: 急に小さくなった → 2小節かけて小さくしていく
        if i < L - 1:
            lh(b, "roll" if 2 <= i < top else "tres16" if i < 2 else "tres", vv); arp(b, vv - 4, "up" if i <= top else "fall", 72 + 2 * min(i, top))
            if i < top: chords(b, "x.x.x.x.x.x.x.xX", vv - 8, 74)
            if i == top - 1: run(b, 8, 8, vv + 6); FXB.add(b, 0, "riser", 2)
            if i == top + 1: FXB.add(b, 0, "down", 2)
        else:                                                                             # 1音（と根音）を残し、弱い分散で次の静かな場面へつなぐ（FX をなくしたので急に小さくならないように）
            ev(PR, b * 4, 4, tones(b, 82, 3)[2], 46); ev(PL[0], b * 4, 4, lo(b), 46); arp(b, vv, "fall", 70)
    elif n == "静か3":                                                                   # 記憶をなくしても名前を呼ぶ: 右手の高い単音と左手の根音だけ
        ev(PL[0], b * 4, 4, lo(b), v); ev(PR, b * 4 + (0 if i % 2 else 2), 2, tones(b, 84, 3)[2], v - 4)
        if i % 2 == 1: trip(b, 3, v - 6, 84)
    elif n == "A1":                                                                      # 1拍早く食って入る歌。左手3・3・2、右手は分散
        lh(b, "tres", v); arp(b, v - 10, "wave", 68)
        if i % 2 == 1: chords(b, "..............x-", v - 2, 74)                          # 小節の終わりに食った和音
    elif n == "A2":                                                                      # 5小節の句。句のあいだ（休み）で右手が答える
        lh(b, "tres16" if i < 10 else "roll", v + (2 if i >= 10 else 0))
        sing = i in (0, 1, 2, 3, 5, 6, 7, 8)
        if sing: arp(b, v - 2, "wave", 68)
        else: mel(PR, b, SOLO2[(i - 4) % 8] if i >= 10 else SOLO[(i + 3) % 8], v=v - 8)
        if i in (4, 9): run(b, 8, 8, v)
    elif n == "A倍":                                                                     # 倍の速さ: 左手16分、右手は和音を細かく
        va = v - (12 if last else 0)
        lh(b, "roll", va); chords(b, "x.xx.x.xx.x.xx.x", va - 12, 72, L=0.2)
        if i % 2 == 1: run(b, 12, 4, v - 4, up=False, center=80)
    elif n == "新しい歌":                                                                # 決意: 少しずつ厚く。最初は3・3・2、後半は16分の分散と和音
        vv = v + int(i * 1.6)
        lh(b, "tres" if i < 8 else "tres16" if i < 14 else "roll", vv)
        arp(b, vv - 10, "wave" if i < 12 else "up", 68 + (i // 6) * 2)
        if i >= 8: chords(b, "x.......x.....o.", vv - 6, 76)
        if i % 3 == 2: run(b, 10, 6, vv)
        if i == 17: FXB.add(b, 0, "riser", 6)
        if last: run(b, 0, 16, vv + 10)                                                   # 最後の小節は16分で一気に駆け上がる
    elif n == "サビ":                                                                    # いちばん大きく: 左手4つ打ちのオクターブ、右手は和音と分散、2回めは旋律もオクターブで
        two = i >= 8; vv = v + (6 if two else 0)
        lh(b, "four", vv); chords(b, "X..x..x.X...x.x." if i % 2 == 0 else "X...x.x.X..x..x.", vv - 10, 76)
        arp(b, vv - 18, "up" if i % 2 == 0 else "fall", 82)
        if i % 4 == 3: trip(b, 3, vv - 6, 84)
        if i in (0, 8): FXB.add(b, 0, "impact", 2)
        if i == 7: FXB.add(b, 2, "rev", 2)
    elif n == "終わり":                                                                  # 音を減らしていく → 最後は、はじめの「白い布」の句を1オクターブ高く弱く → 最後の和音をのばして消えるまで
        vv = max(30, v - i * 3)
        if i < 9: lh(b, "tres" if i < 5 else "hold", vv); arp(b, vv - 14, "wave", 70, rest=tuple(range(8, 16)) if i >= 5 else ())
        if i == 9: mel(PR, b, "5':0.75? 5':0.75? 5':0.5? 5:1? R:1", oct=4, v=40); ev(PL[0], b * 4, 4, lo(b), 34)
        if i == 10:
            for j, n_ in enumerate(tones(b, 70, 3)): ev(PC[j], b * 4, 8, n_, 38 - 3 * j)                   # 最後の和音（2小節のばす）
            ev(PL[0], b * 4, 8, lo(b), 40); ev(PL[1], b * 4, 8, lo(b) + 12, 30)
FXB.write()

# 楽器の表情（2026-12-17 決まり）: ピアノは強さの上下・のばす音は小さく・速い音はつなぐ・短い和音は切る
mark(PR, chain(RUN_LEGATO, LONG_DIM)); mark(PO, chain(RUN_LEGATO, LONG_DIM))
for tr in PA: mark(tr, lambda e: "_")
for tr in PC: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.25 else "")
for tr in PL: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "")
S.fade_out = 0
S.desc = ("仮: NIKKE のマリアンの曲（名前・ゲームの言葉は歌詞に入れない）。重音テト（声3重）とピアノだけの曲（140・変ロ短調→変ニ長調・約4分41秒）。"
          "名前と花をくれた人を想い続け、その人の世界を守るために遠くへ行く子の歌。右手のソロで始まり、最後の和音の響きが消えて終わる。"
          "ピアノは Salamander Grand Piano（Alexander Holm）。形はくじ（種 121801）")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, TETO_VOICES
path = _sys.argv[1]
if VOCAL:                                                                # 調声（この曲用）: 静かな所は息まじりに弱く・のばす音の後ろだけゆらす。サビは頭を強く、高い音はしゃくって入る
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        same = x["prev"] is not None and x["midi"] == x["prev"]
        if k == "chorus":
            if x["head"]: mk += "!"
            elif x["prev"] is not None and x["midi"] - x["prev"] >= 7: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("intro", "verse", "outro"):
            if same and L_ <= 0.5: mk += "?"
            if x["tail"] and L_ >= 1: mk += "~"
        elif k == "pre":
            if x["head"]: mk += "/"
            if x["tail"] and L_ >= 1: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"intro": 4, "verse": 6, "pre": 8, "chorus": 12, "outro": 4, "build": 0, "drop": 0},
                 scoop=0.1, slash=0.3, vib_min_beats=1.0, vib_start=0.5, auto=0.35, breaths=0.0, head_fade=0.05)
    base = {"intro": -0.16, "verse": -0.08, "pre": -0.02, "chorus": 0.1, "outro": -0.14}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.05 if (n_ == "サビ" and q >= 8) else 0) + (0.02 * q / L_ if n_ == "新しい歌" else 0)
            dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("サビ", 8, 16, KA)], steps=2, vol=0.18)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v_ in js.get("vocals", []): v_["debreath"] = 0.5; v_["softCons"] = 0.0
    # 声の3つ重ね: 真ん中＝クリア（本線）・左＝ウィスパー・右＝キュート。ビブラートの速さはそろえ（うねり防止）、重ねは浅く。静かな所は重ねを引っこめる
    main = js["vocals"][0]; new = []
    main["volume"] = 0.72; main["pan"] = 0.0; main["reverb"] = 0.28
    rng = {n_: (b0 * S.beats, (b0 + L_) * S.beats, k_) for n_, b0, L_, k_ in S.scenes}
    def lay_dyn(d0):
        out = []
        for t_, g_ in d0:
            k_ = next((k for a_, b_, k in rng.values() if a_ <= t_ < b_), "")
            out.append([t_, round(g_ + (-0.18 if k_ in ("intro", "outro") else 0.05 if k_ == "chorus" else 0.0), 3)])
        return out
    for vv_, vol_, pan_, hp_ in (("whisper", 0.56, -0.32, 0.8), ("cute", 0.5, 0.32, 1.0)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[vv_]))
        lay.update({"volume": vol_, "pan": pan_, "vibratoRate": main["vibratoRate"], "vibrato": 22, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.32,
                    "scoop": 0.08, "dynamics": lay_dyn(main["dynamics"])}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]
    js["vocalDouble"] = [{"from": a_, "to": b_, "amount": 0.1} for a_, b_, k_ in rng.values() if k_ == "chorus"]
    save(path, js)
js = load(path)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["grooveFeel"] = "tight"; js["human"] = 0.35
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("instrument") not in ("kick", "snare", "hihat", "crash", "tom") and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
