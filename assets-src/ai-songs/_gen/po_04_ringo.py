# PO 04「ソドムのリンゴ」（仮）Apple of Sodom — インスト。近未来的な Kawaii future bass。144・嬰ト短調（i ⇄ ♭Ⅱ）。154小節・約4分17秒。
# 2026-12-04 人間「下書きのままがベースの、最初に爆発するような音の重ねがけからスタートする近未来的kawaii future baseの曲を作ってください。コンセプトはソドムのリンゴ」
#   （表を見せたあと「とりあえず作って」）
# 物語: ネオンの街に、完璧に光るリンゴがひとつ。手に取り、匂いに近づき、かじると中は灰と煙。それでも美しい。最後は煙になって消える。
# 下書きのまま（SC01）がベース: 場面はすべて物語の動作／物語の役を持つ音（ここでは「リンゴの艶」）／主題は電子ピアノの右手が和音ではずむ／フックは早めに短く。
#   始まり方だけは人間の指定どおり「爆発する音の重ねがけ」（1拍目に全部のシンセ・インパクト・ノイズ・サブの落ち）→ そのあと艶の音だけが残り、2小節ごとに楽器が加わる。
# この曲だけの音: リンゴの艶（ベルの重なり）。かじる所から、同じ音がビットクラッシュとグリッチで「灰」に崩れる。最後の1音が灰になって消える。
# 旋律の芯: 同じ音を16分で2回打って、増4度（#11）へ跳び、半音で下りる（レ♯・レ♯ → ラ → ソ♯）。近未来の不安定さ。
# 似た曲との区別: 下書きのまま（105・ロ長調・E ⇄ G#m）とは和音（G#m9 ⇄ Amaj7#11）・テンポ・始まり方・終わり方を変える。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("98", "ringo", "ソドムのリンゴ（仮）", "Apple of Sodom", 144, 4, "G#", "minor", "近未来的な Kawaii future bass（インスト）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
G, A = "G#m9", "Amaj7#11"
CHT = ["Emaj7", "F#6", "D#m7", G]
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("爆発", 2, "intro", [G, A])
scene("艶", 8, "intro", [G, A] * 4)
scene("見つける", 16, "verse", [G, A] * 4 + ["C#m9", "Bmaj9", "Emaj7", "D#7sus4"] * 2)
scene("フック", 4, "drop", [G, A, "C#m9", "D#7sus4"])
scene("甘い匂い", 16, "verse", ["Emaj7", "D#m7", "C#m9", A] * 4)
scene("ドロップ1", 16, "drop", [G, A, "C#m9", "D#7sus4"] * 4)
scene("かじる", 8, "verse", [G, A] * 4)
scene("ほんとうの味", 16, "chorus", CHT * 4)
scene("迷い", 12, "bridge", [A, G, "F#6", "Emaj7"] * 3)
scene("もう一口", 8, "pre", ["C#m9", "D#7sus4"] * 4)
scene("ドロップ2", 16, "drop", [G, A, "C#m9", "D#7sus4"] * 4)
scene("手放す", 8, "verse", ["Emaj7", "D#m7", "C#m9", "Bmaj9", A, G, "F#6", "D#7sus4"])
scene("それでも美しい", 16, "chorus", CHT * 4)
scene("煙", 8, "outro", [G, A] * 4)
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
CRUSH = {"type": "bitcrusher", "bits": 4, "mix": 0.7}

# ================= 旋律（自作。! 強く ,弱く ' 短く _ つなぐ < ふくらむ / すべる）=================
MOT = ["D#5:0.25 D#5:0.25' A5:0.5! G#5:0.25 F#5:0.25 D#5:0.5 R:0.5 B4:0.25 C#5:0.25 D#5:0.5 F#5:0.5",
       "D#5:0.25 D#5:0.25' A5:0.5! G#5:0.25 E5:0.25 C#5:0.5 R:0.5 E5:0.25 G#5:0.25 B5:0.5 C#6:0.5"]
HOOK = ["R:0.25 D#5:0.25' D#5:0.25' A5:0.75! G#5:0.5 R:0.5 B5:0.25/ C#6:0.25 D#6:0.5 R:0.5",
        "C#6:0.75 B5:0.25 R:0.5 G#5:0.25 E5:0.25 D#5:1.5_ R:0.5",
        "R:0.25 G#5:0.25' G#5:0.25' D#6:0.75! C#6:0.5 R:0.5 E6:0.25/ D#6:0.25 B5:0.5 R:0.5",
        "F#6:1! E6:0.5 D#6:0.5 C#6:0.5 B5:0.5 G#5:1_"]
FIND = ["R:2 D#5:0.25 F#5:0.25 G#5:0.5 B5:1", "A5:0.75 G#5:0.25 R:0.5 E5:0.5 C#5:2_", "R:2 D#5:0.25 F#5:0.25 A#5:0.5 D#6:1", "C#6:0.75 B5:0.25 R:0.5 G#5:0.5 E5:2_",
        "R:2 D#5:0.25 F#5:0.25 G#5:0.5 B5:1", "A5:0.75 G#5:0.25 R:0.5 B5:0.5 D#6:2_", "R:2 F#5:0.25 G#5:0.25 B5:0.5 D#6:1", "E6:0.75 D#6:0.25 R:0.5 C#6:0.5 G#5:2_",
        "R:2 E5:0.25 G#5:0.25 B5:0.5 D#6:1", "C#6:1.5 B5:0.5 F#5:2", "R:2 G#5:0.25 B5:0.25 D#6:0.5 E6:1", "C#6:1.5 A#5:0.5 G#5:2_",
        "R:2 E5:0.25 G#5:0.25 B5:0.5 D#6:1", "D#6:1.5 C#6:0.5 F#5:2", "R:2 G#5:0.25 B5:0.25 D#6:0.5 E6:1", "D#6:2! R:2"]
SWEET = ["R:0.75 B4:0.25 D#5:0.25 G#5:0.5' E5:0.25 D#5:0.5 R:0.5 B5:0.5/ G#5:0.5", "F#5:0.75 C#5:0.25 R:0.5 A#4:0.25 C#5:0.25 D#5:1.5_ R:0.5",
         "R:0.75 E5:0.25 G#5:0.25 D#6:0.5' B5:0.25 G#5:0.5 R:0.5 E6:0.5/ D#6:0.5", "C#6:0.75 G#5:0.25 R:0.5 E5:0.25 G#5:0.25 D#6:1.5_ R:0.5",
         "R:0.75 G#5:0.25 B5:0.25 E6:0.5' D#6:0.25 B5:0.5 R:0.5 G#6:0.5/ E6:0.5", "F#6:0.75 D#6:0.25 R:0.5 C#6:0.25 A#5:0.25 F#5:1.5_ R:0.5",
         "R:0.75 E5:0.25 G#5:0.25 D#6:0.5' B5:0.25 G#5:0.5 R:0.5 E6:0.5/ D#6:0.5", "C#6:0.5 B5:0.25 G#5:0.25 E5:0.5 D#5:0.5 R:0.5 A5:1.5_"]
CH = ["G#5:0.5 B5:0.5 E6:0.75! D#6:0.25 B5:0.5 G#5:0.5 R:0.5 F#5:0.5", "A#5:0.75 D#6:0.25 R:0.5 C#6:0.5 A#5:2_",
      "F#5:0.5 A#5:0.5 D#6:0.75! C#6:0.25 A#5:0.5 F#5:0.5 R:0.5 G#5:0.5", "A#5:1.5_ B5:0.5 G#5:2",
      "G#5:0.5 B5:0.5 G#6:0.75! F#6:0.25 E6:0.5 D#6:0.5 R:0.5 B5:0.5", "C#6:0.75 A#5:0.25 R:0.5 D#6:0.5 F#6:2_",
      "F#6:0.5 D#6:0.5 C#6:0.75! A#5:0.25 F#5:0.5 D#5:0.5 R:0.5 C#5:0.5", "D#5:4<"]
CH_END = "A#5:2 B5:2_"
MAY = ["R:1 C#6:1 B5:1 G#5:1", "A#5:3 R:1", "R:1 A#5:1 F#5:1 D#5:1", "E5:3 R:1",
       "R:1 E5:1 D#5:1 B4:1", "A#4:3 R:1", "R:1 F#5:1 C#5:1 A#4:1", "B4:3 R:1",
       "R:1 C#6:1 E6:1 D#6:1", "A#5:3 R:1", "R:1 A#5:1 C#6:1 F#6:1", "D#6:2 E6:2_"]
PRE = ["G#5:0.25' G#5:0.25' G#5:0.25' B5:0.25 D#6:1 R:2", "A#5:0.25' A#5:0.25' A#5:0.25' C#6:0.25 D#6:1 R:2",
       "G#5:0.25' G#5:0.25' G#5:0.25' C#6:0.25 E6:1 R:2", "A#5:0.25' A#5:0.25' A#5:0.25' D#6:0.25 G#6:1 R:2",
       "G#5:0.25' G#5:0.25' G#5:0.25' B5:0.25 D#6:1 G#5:0.25' G#5:0.25' G#5:0.25' C#6:0.25 E6:1",
       "A#5:0.25' A#5:0.25' A#5:0.25' C#6:0.25 D#6:1 A#5:0.25' A#5:0.25' A#5:0.25' D#6:0.25 G#6:1",
       "G#5:0.25' G#5:0.25' G#5:0.25' B5:0.25 D#6:1 G#5:0.25' G#5:0.25' G#5:0.25' C#6:0.25 E6:1", "G#6:2! R:2"]
LET = ["R:2 B5:2_", "A#5:4", "R:2 G#5:2_", "F#5:4", "R:2 E5:2_", "D#5:4", "R:2 C#5:2_", "D#5:4<"]


def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s, t=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t) for x in s.split()))
def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())


# ================= 音色 =================
GLOSS = [S.track(f"リンゴの艶{i + 1}（この曲だけの音）", "keys", patch="kfbBellStack", volume=0.035, pan=(-0.2, 0.2, 0.0)[i], reverb=0.35, fx=[LP(6500), DL(0.75, 0.2, 0.3)]) for i in range(3)]
ASH = [S.track(f"灰になった艶{i + 1}", "keys", patch="kfbBellStack", volume=0.035, pan=(-0.3, 0.3, 0.0)[i], reverb=0.3, fx=[CRUSH, LP(5500), DL(0.5, 0.15, 0.2)]) for i in range(3)]
LEAD = S.track("主役（曲がるのこぎり波）", "lead", patch="kfbTranceLead", volume=0.068, pan=0.0, reverb=0.22, fx=[LP(6000), DL(0.75, 0.12, 0.22)])
CHOP = S.track("声のかけら（チョップ）", "lead", patch="kfbChopAh", volume=0.045, pan=-0.15, reverb=0.28, fx=[LP(6200), DL(0.5, 0.12, 0.2)])
EPR = [S.track(f"電子ピアノ（右手・主題）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.05, pan=(0.12, 0.22, 0.3)[i], reverb=0.22, fx=[LP(6200)]) for i in range(3)]
EPL = [S.track(f"電子ピアノ（左手）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.055, pan=(-0.12, -0.05)[i], reverb=0.2, fx=[LP(3200)]) for i in range(2)]
POW = [S.track(f"ふくらむ和音（ポワン）{i + 1}", "pad", patch="kfbPowanChord", volume=0.028, pan=(-0.35, 0.35, 0.0)[i], reverb=0.3, duck=0.4, fx=[LP(6000)]) for i in range(3)]
SAW = [S.track(f"ふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.024, pan=(-0.45, 0.45, 0.0)[i], reverb=0.32, duck=0.4, fx=[LP(5500)]) for i in range(3)]
PLK = S.track("矩形波のプラック（かけ上がり）", "lead", patch="kfbSquarePluck", volume=0.04, pan=0.3, reverb=0.22, fx=[LP(6000), DL(0.75, 0.22, 0.3)])
LASER = S.track("レーザーの合いの手", "lead", patch="kfbLaserBlip", volume=0.03, pan=-0.3, reverb=0.25, fx=[LP(6500)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.06, pan=0, duck=0.3)
FMB = S.track("FM ベース", "bass", patch="kfbFmBass", volume=0.042, pan=0, duck=0.25, fx=[LP(2200)])
IMP = S.track("インパクト（爆発）", "impactHit", volume=0.06, pan=0.0, reverb=0.4)
DIVE = S.track("フィルターが落ちる音", "lead", patch="kfbFilterDive", volume=0.035, pan=0.0, reverb=0.3)
WSH = S.track("効果音（場面の変わり目のシュッ）", "guitar", patch="kfbTransitionFx2", volume=0.032, pan=0, reverb=0.3, modulate=False)
RIS = S.track("効果音（上がっていく音・ノイズ）", "pad", patch="fxRiser", volume=0.034, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
CYM = S.track("シンバルの効果音（逆回し）", "guitar", patch="cymbalFx", volume=0.045, pan=0, modulate=False)


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def broot(ch, lo=32): return low_root(ch.split("/")[0], lo)


def motif(b, k, thin=False):
    top = MOT[k % 2].split(); v = sorted(voice(S.chords[b], 62, 3))
    for j, t in enumerate(EPR):
        out = []
        for q, x in enumerate(top):
            if x.startswith("R"): out.append(x); continue
            n_, d = x.split(":", 1); L_ = _re.match(r"[0-9.]+", d)[0]
            if thin and j > 0 and q % 3: out.append(f"R:{L_}"); continue
            below = [p for p in v if p < midi(n_)]
            m_ = midi(n_) if j == 0 else (below[-j] if len(below) >= j else None)
            out.append(f"{N(m_)}:{d}" if m_ is not None else f"R:{L_}")
        t.bar(b, " ".join(out))
def lh(b, k=0):
    ch = S.chords[b]; r = low_root(ch, 44); v = sorted(voice(ch, 57, 2))
    EPL[0].bar(b, (f"{N(r)}:1 {N(v[0])}:1 {N(v[1])}:2", f"{N(r)}:1.75 {N(r)}:0.75 {N(v[0])}:0.25 {N(v[1])}:1.25")[k % 2])
    EPL[1].bar(b, (f"R:1 {N(v[1])}:1 R:2", f"R:2.5 {N(v[1])}:1.5")[k % 2])


GL = ("?:0.5! R:0.25 ?:0.25' R:0.5 ?:0.25' R:0.25 ?:1 R:1", "R:0.25 ?:0.25' ?:0.5 R:0.5 ?:0.25' R:0.25 ?:0.5 R:1.5")
def gloss(b, k=0):
    """リンゴの艶: ベルの和音が16分の間をあけて光る"""
    held(GLOSS, b, 79, GL[k % 2])
def ash(b, k=0, amount=1.0):
    """灰になった艶: 同じ和音が、ビットクラッシュで粗くなり、細かく刻まれて崩れる（グリッチ）"""
    s = ("?:0.125 ?:0.125 R:0.25 ?:0.125 R:0.375 ?:0.25' R:0.25 ?:0.125 ?:0.125 ?:0.125 R:0.625 ?:0.5, R:1",
         "R:0.25 ?:0.125 ?:0.125 ?:0.125 ?:0.125 R:0.5 ?:0.25' R:0.75 ?:0.125 R:0.375 ?:0.125 ?:0.125 R:1")[k % 2]
    held(ASH, b, 79, s)


def bass(b, kind):
    ch = S.chords[b]; r = broot(ch)
    if kind == "hold": SUB.bar(b, f"{N(r)}:4"); return
    if kind == "drop":
        SUB.bar(b, f"{N(r)}:0.75! R:0.25 {N(r)}:0.5 R:0.5 {N(r)}:0.75 R:0.25 {N(r)}:0.5 {N(r)}:0.5")
        FMB.bar(b, f"{N(r + 12)}:0.25' R:0.5 {N(r + 12)}:0.25' R:0.5 {N(r + 19)}:0.25' R:0.25 {N(r + 12)}:0.25' R:0.5 {N(r + 24)}:0.25' R:0.25 {N(r + 22)}:0.25' {N(r + 19)}:0.25' R:0.25"); return
    if kind == "verse":
        SUB.bar(b, f"{N(r)}:1.5 {N(r)}:0.5 R:0.5 {N(r)}:1.5")
        FMB.bar(b, f"{N(r + 12)}:0.25' R:1.25 {N(r + 12)}:0.25' R:0.75 {N(r + 19)}:0.25' R:0.25 {N(r + 24)}:0.25' R:0.75"); return
    if kind == "half": SUB.bar(b, f"{N(r)}:2.5 R:0.5 {N(r + 7)}:1"); return


def arp(b, up=True, pat="x.x.x.x.x.x.x.x."):
    v = sorted(voice(S.chords[b], 82, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); PLK.bar(b, grid(pat, lambda i: next(it)))
def chop_ans(b):
    v = sorted(voice(S.chords[b], 76, 4)); a, c = v[-1], v[-2]
    CHOP.bar(b, f"R:2 {N(a)}:0.25' {N(a)}:0.25' {N(c)}:0.5 R:0.25 {N(a + 12 if a + 12 < 88 else a)}:0.25' {N(c)}:0.25' R:0.25")
POWPAT = ("x.x.x..x.x.x..x.", "x..x..x.x..x.x..", "x---..x-x---..x-")


# ================= ドラム =================
DR = {"four": ("X...X...X...X...", "....X.......X...", "..x...x...x...x."),
      "drop": ("X..x..X...X..x..", "....X.......X...", "x.xxx.xxx.xxx.xx"),
      "drop2": ("X..x..X.X.X..x..", "....X..x....X..x", "xxxxxxxxxxxxxxxx"),
      "verse": ("X.....x...X.....", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "half": ("X.........X.....", "........X.......", "x...x...x...x..."),
      "build": ("X...X...X...X...", "x.x.x.x.xxxxXXXX", NO)}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    elif fill == "stop": k, s, h = k[:8] + "........", s[:8] + "........", h[:8] + "........"
    elif fill == "toms": s = s[:8] + "........"; h = h[:8] + "........"; D.tom(b, "C4:0.25! A3:0.25 A3:0.25 F3:0.25 F3:0.25! D3:0.25 D3:0.5", 2.0)
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")
def boom(b, big=True):
    IMP.bar(b, ("C2" if big else "E2") + ":4"); WSH.bar(b, "C4:1.5 R:2.5"); D.cym(b, "C2:4")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "爆発":                                     # 1拍目に全部の音を重ねて爆発する
        boom(b) if i == 0 else None
        held(SAW, b, 66, "?:4!" if i == 0 else "?:2 R:2"); held(POW, b, 66, "?:0.5! R:0.25 ?:0.5 R:0.25 ?:0.5 R:2" if i == 0 else "?:1 R:3")
        held(GLOSS, b, 79, "?:4!" if i == 0 else "?:3 R:1"); put(LEAD, b, HOOK[0] if i == 0 else "D#6:2! R:2")
        SUB.bar(b, f"{N(broot(S.chords[b]))}:4!" if i == 0 else f"{N(broot(S.chords[b]))}:2 R:2"); arp(b, pat="xxxxxxxxxxxxxxxx" if i == 0 else "xxxxxxxx........")
        LASER.bar(b, "R:1 D#6:0.25 G#6:0.25 R:2.5" if i == 0 else "R:4"); CHOP.bar(b, "G#5:0.25' G#5:0.25' D#6:0.5 R:3" if i == 0 else "R:4")
        if i == 0: RIS.bar(b, "A4:2 R:2"); D.set(b, "X...X...X...X...", "X...X...X..xXXXX", "xxxxxxxxxxxxxxxx")
        else: DIVE.bar(b, "G#5:2 R:2"); D.set(b, "X.......", NO, NO) if False else D.set(b, "X...............", NO, NO); REV.bar(b, "R:3 C4:1")
    elif n == "艶":                                     # 下書きのままと同じ置き方: 艶だけ → 右手の主題と左手 → ベース → ドラム
        gloss(b, i)
        if i >= 2: motif(b, i - 2, thin=i < 4); lh(b, i)
        if i >= 4: bass(b, "hold" if i == 4 else "verse")
        if i >= 6: dr(b, "verse", crash=i == 6, fill="roll" if last else None); held(POW, b, 64, "?:4")
        if i == 5: RIS.bar(b, "C4:4")
        if last: REV.bar(b, "R:2 C4:2")
    elif n == "見つける":                               # 主題（右手の和音）と主役。小節のまん中から入る
        put(LEAD, b, FIND[i]); lh(b, i); bass(b, "verse")
        if i % 2 == 1: motif(b, i, thin=True)
        if i % 4 == 0: gloss(b, i)
        dr(b, "verse", crash=i in (0, 8), fill="roll" if i in (7, 15) else None)
        if i >= 8: held(POW, b, 64, "?:4" if i % 2 == 0 else "R:0.5 ?:3.5<")
        if last: RIS.bar(b, "C4:4"); CYM.bar(b, "R:2 C4:2")
    elif n in ("フック", "ドロップ1", "ドロップ2"):     # ドロップ: 主役のフック、声のかけら、ポワンの刻み、休符で切る
        two = n == "ドロップ2"; j = i % 4
        put(LEAD, b, HOOK[j], 12 if two and i >= 8 else 0)
        if j % 2 == 1: chop_ans(b)
        chords(POW, b, POWPAT[(i // 2) % 3], 66)
        held(SAW, b, 66, "?:4" if i % 4 == 0 else "R:0.5 ?:3.5<") if (two or n == "フック") else None
        arp(b, up=i % 2 == 0, pat="x.x.x.x.x.x.x.x." if not two else "xxxxxxxxxxxxxxxx")
        bass(b, "drop"); dr(b, "drop2" if two and i >= 8 else "drop", crash=i in (0, 8), fill="stop" if (j == 3 and i % 8 == 7) else None)
        if j == 3 and i % 8 == 7: REV.bar(b, "R:2 C4:2")                                                 # 8小節ごとの終わりは2拍止めて吸いこむ（間）
        if i == 0: boom(b, big=n != "フック"); DIVE.bar(b, "R:3 G#5:1") if n == "フック" else None
        if i % 4 == 2: LASER.bar(b, "R:3 D#6:0.25 G#6:0.25 B6:0.25 R:0.25")
        if two: gloss(b, i) if i % 4 == 0 else None
    elif n == "甘い匂い":                               # 匂いに近づく: 16分の食いとテンション、声のかけらが答える
        put(LEAD, b, SWEET[i % 8]); lh(b, i); bass(b, "verse")
        if i % 2 == 1: chop_ans(b) if i >= 8 else motif(b, i, thin=True)
        held(POW, b, 64, "?:4" if i % 2 == 0 else "?:2 R:2")
        dr(b, "verse" if i < 8 else "four", crash=i in (0, 8), fill="roll" if last else None)
        if i % 4 == 0: gloss(b, i)
        if last: RIS.bar(b, "C4:4")
    elif n == "かじる":                                 # かじる: 艶が灰に崩れる。旋律は途中で途切れる
        ash(b, i); motif(b, i, thin=True)
        put(LEAD, b, ("D#5:0.25 D#5:0.25' A5:0.5! R:3", "R:4", "G#5:0.25 G#5:0.25' D6:0.5! R:3", "R:4")[i % 4])
        lh(b, i); bass(b, "half"); dr(b, "half", fill="stop" if last else None)
        if i % 2 == 1: DIVE.bar(b, "R:2 G#5:2")
        if last: REV.bar(b, "R:2 C4:2")
    elif n in ("ほんとうの味", "それでも美しい"):       # サビ（別の和音）: 高い所から下りる。後半は全部を重ねる
        big = n == "それでも美しい"
        put(LEAD, b, CH[i % 8] if i != 15 else CH_END); lh(b, i)
        held(SAW, b, 66, "?:4"); chords(POW, b, POWPAT[i % 2], 66) if big or i >= 8 else held(POW, b, 64, "?:4")
        arp(b, up=i % 2 == 0); bass(b, "drop"); dr(b, "drop" if not big else "drop2", crash=i in (0, 4, 8, 12), fill="roll" if last else None)
        if i % 2 == 1 and (big or i >= 8): chop_ans(b)
        if big and i % 4 == 0: gloss(b, i)
        if big and i % 4 == 2: ash(b, i)                                                              # それでも美しい: 艶と灰が交互に
        if i == 0: boom(b, big=big)
    elif n == "迷い":                                   # 静か: 電子ピアノとパッド、弱い旋律
        put(LEAD, b, soft(MAY[i])); lh(b, i); held(POW, b, 62, "?:4"); SUB.bar(b, f"{N(broot(S.chords[b]))}:4")
        if i >= 6: motif(b, i, thin=True)
        if i % 4 == 0: ash(b, i)
        if i >= 9: dr(b, "half")
        if i == 10: RIS.bar(b, "C4:8")
    elif n == "もう一口":                               # 立ち上げ: 同じ音の連打、だんだん速く
        put(LEAD, b, PRE[i]); lh(b, i); held(SAW, b, 64, "?:4<"); bass(b, "half" if i < 4 else "drop")
        dr(b, "four" if i < 4 else "build" if i >= 6 else "drop", fill="stop" if last else None)
        if i == 4: RIS.bar(b, "D4:16")
        if last: REV.bar(b, "R:2 C4:2"); CYM.bar(b, "R:2 C4:2")
    elif n == "手放す":                                 # 手放す: 休みから入って、のばす
        put(LEAD, b, LET[i]); lh(b, i); held(POW, b, 64, "?:4"); bass(b, "hold"); motif(b, i, thin=True)
        dr(b, "half", fill="roll" if last else None)
        if i % 2 == 0: gloss(b, i)
        if last: RIS.bar(b, "C4:4")
    elif n == "煙":                                     # 煙: 艶が少しずつ灰になり、最後の1音が消える
        if i < 6:
            motif(b, i, thin=True); lh(b, i); held(POW, b, 62, "?:4" if i < 4 else "?:2 R:2"); SUB.bar(b, f"{N(broot(S.chords[b]))}:4") if i < 4 else None
            (gloss(b, i) if i % 2 == 0 else ash(b, i))
            if i < 3: dr(b, "half")
        elif i == 6: ash(b, 0); held(POW, b, 62, "?:2 R:2")
        else: ASH[0].bar(b, f"{N(sorted(voice(S.chords[b], 79, 3))[-1])}:2, R:2")

S.fade_out = 0
S.desc = ("仮: インスト。近未来的な Kawaii future bass・144・嬰ト短調（G#m9 ⇄ Amaj7#11）。ネオンの街の完璧に光るリンゴ、かじると中は灰と煙。"
          "1拍目に全部の音を重ねた爆発で始まり、そのあと艶の音だけが残って、下書きのままと同じ置き方で楽器が加わる。リンゴの艶の音がかじる所から灰（ビットクラッシュ）に崩れ、最後の1音が消える。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"艶": 1.0, "迷い": 1.0, "ほんとうの味": 1.2, "それでも美しい": 1.4}, swing=0.0, feel="tight", human=0.25, kick=0.9)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
