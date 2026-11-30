# JF 01「じゃがいもフェスティバル」（仮）Potato Festival — 重音テト（クリア）のボカロ。Kawaii future bass × パンク。4分の4・180・ロ長調。204小節・約4分32秒（最後はだんだん遅く）。
# 2026-11-30 人間「じゃがいもフェスティバルという、曲を下書きのままの旋律、音の入れ方を主体にして、kawaiifutureベースとパンクを混ぜてテンポ180で作りましょう。ボカロ曲で」
# 「下書きのまま」（SC01・人間の楽譜から作った曲）から受けつぐもの:
#   ・歌の旋律: SC01 の主旋律（書き出し WR・書きたいこと WT・ほんとうの一行 HON・それでも SOR・消す KE1・迷い MAY・やめる YAM）をそのまま使う。
#     180 に合わせて音の長さを倍にする（SC01 の1小節 → この曲の2小節）。1オクターブ下げてテトの音域に入れ、G#3 だけ A#3 にした。
#   ・音の入れ方: 人間の楽譜の電子ピアノの主題（MOT）を場面ごとに間引いたり全部鳴らしたり／A#5 の点滅（カーソル → 提灯のまたたき）／
#     E（リディア）と G#m の行き来／16分で切る和音／立ち上げで和音がだんだん細かくなる（SC01 の「送信ボタン」）
# パンク: 左右のギターの8分のダウンのかき鳴らし（三和音）・ベースは8分の根音・前のめりの8ビートと縦ノリ（crocell-punch のキット）
# Kawaii future bass: スーパーソウ・ピロピロピーン・サブベース・効果音（上がる・当たる・きらめき）
# 形: くじ（form_dice.py --skeleton 1820 270 180 --min-chorus 3）。始まり＝手びょうしと声の切れはしだけ（2小節足した）→ いきなりサビ／終わり＝テンポを落として終わる。
#   最後の「語り・早口」は、やめる（YAM）ののばす旋律を使う「後夜祭」にした（お祭りの終わりで、テンポが落ちていく所に合わせる）。
# 物語: 秋の畑のじゃがいも掘りのお祭り。朝の畑であくび、手ぶくろをはめて「せーの」でつるを引っぱる。でるわでるわ、かごいっぱい、どろのおひげ。
#   屋台の煙、じゃがバタ・コロッケ・肉じゃが・ポテチ。芽が出たいもも、でこぼこなのも仲間。踊りの輪にみんなまざる。たき火がぱちぱち。
#   後夜祭: 「来年もね この畑で 待ってるからね」——テンポが落ちて、お祭りが終わる。
# この曲だけのもの: 曲のはじめの手びょうしが、最後の後夜祭でもう一度だけ鳴る（テンポが落ちていく中で、みんなの手びょうしがゆっくりになる）。
# 歌詞: 曲名の言葉（じゃがいもフェスティバル）はそのまま歌わない。
from kp10_lib import *
from vp25_lib import midi
import gtr2_lib as G2
import os as _os, re as _re2
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("69", "jagaimo", "じゃがいもフェスティバル（仮）", "Potato Festival", 180, 4, "B", "major", "Kawaii future bass × パンク（ボカロ）")
S.kit = "crocell-punch"; S.flags = "--bass pick --ref-tone glossy-jrock " + S.flags + " --space room --space-wet 0.07"
KB = Key("B", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
def dbl(lst): return [c for c in lst for _ in (0, 1)]

E, G, CM, DM, FS, F7, A11 = "Emaj7#11", "G#m11", "C#m9", "D#m7", "F#7sus4", "F#7", "Amaj7#11"
CHO = [E, E, G, G, E, E, FS, FS, CM, CM, G, G]
scene("手びょうし", 2, "intro", [E, E])
scene("サビ1", 12, "chorus", CHO)
scene("にせの立ち上げ1", 8, "pre", [CM, CM, DM, DM, E, E, FS, F7])
scene("朝の畑", 12, "verse", dbl([E, DM, CM, FS, E, DM]))
scene("立ち上げ", 8, "pre", [CM, CM, DM, DM, E, E, FS, F7])
scene("サビ2", 12, "chorus", CHO)
scene("フック1", 6, "drop", [E, E, G, G, E, E])
scene("でるわでるわ", 16, "verse", dbl([E, "F#/E", DM, G, CM, DM, E, FS]))
scene("にせの立ち上げ2", 8, "pre", [CM, CM, DM, DM, E, E, FS, F7])
scene("たき火", 6, "bridge", dbl([G, E, CM]))
scene("サビ3", 12, "chorus", CHO)
scene("屋台のメニュー", 8, "pre", dbl([CM, A11, FS, F7]))
scene("フック2", 12, "drop", [E, E, G, G] * 3)
scene("ギターのソロ", 8, "bridge", [E, E, G, G] * 2)
scene("屋台の煙", 16, "verse", dbl([E, "F#/E", DM, G, CM, DM, E, FS]))
scene("芽が出たいも", 16, "verse", dbl([G, "F#", E, DM, G, "F#", E, DM]))
scene("踊りの輪", 12, "verse", dbl([CM, FS, E, DM, CM, FS]))
scene("ギターのソロ2", 8, "bridge", [E, E, G, G, CM, DM, E, FS])
scene("ドロップ", 10, "drop", [E, E, G, G, CM, DM, E, FS, E, E])
scene("後夜祭", 12, "outro", dbl([G, "F#", E, DM, CM, E]))
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.24
_E = S.sc("後夜祭")[0]
S.tempo = [{"bar": _E + 6 + k, "bpm": v} for k, v in enumerate((176, 170, 162, 150, 136, 120))]
SCL = {11, 1, 3, 4, 6, 8, 10}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
EPR = [S.track(f"電子ピアノ（下書きのままの主題）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.055, pan=(0.12, 0.22, 0.3)[i], reverb=0.2, fx=[LP(6500)]) for i in range(3)]
BLINK = S.track("提灯のまたたき（矩形波・A#5 の点滅）", "lead", patch="kfbSquarePluck", volume=0.045, pan=0.3, reverb=0.2, fx=[LP(6200), DL(0.5, 0.22, 0.3)])
PIRO = S.track("ピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.045, pan=-0.28, reverb=0.25, fx=[LP(6500), DL(0.5, 0.3, 0.4)])
SAW = [S.track(f"スーパーソウ{i + 1}", "pad", patch="kfbSupersawWide", volume=0.026, pan=(-0.45, 0.45, 0)[i], reverb=0.28, duck=0.45, fx=[LP(5600)]) for i in range(3)]
CUT = [S.track(f"16分で切る和音{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.04, pan=(-0.2, 0.2, 0)[i], reverb=0.15, duck=0.25, fx=[LP(5600)]) for i in range(3)]
CHOPV = S.track("声の切れはし（声のようなリード）", "lead", patch="kfbFormantLead", volume=0.06, mono=True, pan=0.15, reverb=0.25, fx=[LP(5200), DL(0.5, 0.18, 0.3)])
SOLO = S.track("ソロ（矩形波のリード）", "lead", patch="kfbSquareLead", volume=0.058, mono=True, pan=0.06, reverb=0.22, fx=[LP(5400), DL(0.5, 0.12, 0.22)])
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k != "guitarTone"}, "sustain": 3.0, "release": 0.9}
GL = [S.track(f"Lギター{i + 1}弦め", "distGuitar", **GSP(0.11, -0.62)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "distGuitar", **GSP(0.105, 0.62)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1820), G2.Strummer(GR, S, 1821)
BASS = S.track("ベース（ピック）", "bass", volume=0.17, pan=0, duck=0.1, fx=[{"type": "eq", "low": 1, "mid": 2, "midHz": 900, "high": 1.5}])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.06, pan=0, duck=0.4)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（手びょうし・きらめき・グリッチ）", 0.05, -0.12, 0.25)])

# ================= 人間の楽譜の主題（下書きのまま と同じ音）=================
def M(d): return {k: [midi(x) for x in v.split("+")] for k, v in d.items()}
MOT = [M({0: "F#4+B4", 1: "C#5", 4: "F#5", 7: "A#4", 8: "F#5", 10: "D#4", 11: "A#4+A#5", 12: "F#5", 13: "B4", 14: "A#4", 15: "F#5"}),
       M({0: "F#4+B4", 1: "F#4+B4+C#5", 3: "B4", 4: "F#5", 5: "B4", 6: "A#4", 7: "F#5", 8: "B4", 10: "D#4", 11: "A#5", 12: "F#5", 13: "B4", 15: "F#5"}),
       M({0: "F#4+B4", 1: "C#5", 3: "B4", 4: "F#5", 5: "B4", 6: "A#4", 7: "F#5", 8: "B4", 12: "F#5", 14: "A#4", 15: "F#5"}),
       M({0: "B4", 1: "C#5", 2: "F#4+B4", 4: "C#5", 6: "A#4", 7: "A#5", 8: "B4", 10: "B4", 12: "B4", 13: "B4"})]
OKM = {E, G, CM, "F#/E", FS}
def motif(b, k, keep=None, shift=0):
    if S.chords[b] not in OKM: return
    m = MOT[k % 4]; ons = sorted(o for o in m if keep is None or o in keep)
    if not ons: return
    for j, t in enumerate(EPR):
        out, pos, any_ = [], 0, False
        for q, o in enumerate(ons):
            nx = ons[q + 1] if q + 1 < len(ons) else 16
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            ch = m[o]
            if j < len(ch): out.append(f"{N(ch[j] + shift)}:{(nx - o) / 4:g}"); any_ = True
            else: out.append(f"R:{(nx - o) / 4:g}")
            pos = nx
        if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
        if any_: t.bar(b, " ".join(out))
def blink(b, k):
    BLINK.bar(b, ("R:3 A#5:0.25 A#5:0.25 A#5:0.25 A#5:0.25", "R:0.5 A#5:0.25 B5:0.75 R:2 R:0.5", "R:0.5 A#5:0.5 R:0.75 A#5:0.25 A#5:0.5 A#5:0.25 A#5:0.25 A#5:0.25 A#5:0.25 R:0.5",
                  "A#5:0.25 R:0.5 A#5:0.25 R:0.75 A#5:0.25 R:2")[k % 4])

# ================= ギター（パンク: 8分のダウン・三和音）=================
def simple(ch):
    m = _re2.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
TRI = [None]
def shapes(b):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))); return lo, TRI[0]
def gtr(b, pl, pr=None, left=True, right=True):
    lo, hi = shapes(b)
    if left: SL.bar(b, pl, lo, feel="down" if set(pl) <= set("D-.") and pl.count("D") >= 8 else 8)
    if right: SR.bar(b, pr or pl, hi, feel="down" if set(pr or pl) <= set("D-.") and (pr or pl).count("D") >= 8 else 8)
P8 = "D-D-D-D-D-D-D-D-"                                                            # 8分を全部ダウン（パンク）
G8 = ("D-u-D-u-D-U-d-u-", "D-u-d-U-D-u-d-U-")
KEEP = ("D-------D---D---", "D-----U---U-D---")                                   # のばして、ところどころかき鳴らす

# ベース: まっすぐな8分の根音だけだと過去の曲と同じ形になったので、食い・オクターブ・つなぎの音を入れた8分にする（4つの型を小節ごとに回す）
BP8 = [("x-x-x-xxx-x-x-xx", "0 0 0 4 0 0 0 7 4"), ("x-x-x-x-x-xx-x-x", "0 0 7 0 0 4 4 2"), ("x-xx-x-x-x-x-xx-", "0 0 a 0 0 4 0 2 0"), ("x-x-x-x-xx-x-x-x", "0 0 0 0 4 4 2 0 a")]
def bass(b, pat=None, steps="0"):
    if pat is None: pat, steps = BP8[b % 4]
    walk(S, BASS, b, pat, steps, 35, SCL)
def sub(b, pat="x---------------"): ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else ch; SUB.bar(b, grid(pat, lambda i: low_root(bn, 28)))
def saw(b, pat="x---------------", center=68): chord_tracks(S, SAW, b, pat, center)
def cut(b, pat, center=70): chord_tracks(S, CUT, b, pat, center)
def piro(b, beat=3):
    v = sorted(voice(S.chords[b], 76, 4)); PIRO.at(S.bar_beat(b) + beat, " ".join(f"{N(x)}:0.25" for x in v[:3]) + f" {N(v[3])}:{max(0.25, 4 - beat - 0.75):g}")

# ================= ドラム（パンク）=================
DR = {
    "drive": [dict(k="X.....x.X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X.....x.", s="....X..o....X..o", h="x.x.x.x.x.x.x.xO")],
    "pogo": [dict(k="X...X...X...X...", s="....X.......X...", h="O.x.O.x.O.x.O.x."), dict(k="X...X...X...X.x.", s="....X.......X.xx", h="O.x.O.x.O.x.O.x.")],
    "two": [dict(k="X...X...X...X...", s="..x...X...x...X.", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X.X.X...", s="..x...X...x...X.", h="x.x.x.x.x.x.x.xO")],
    "ride": [dict(k="X.....x.X.x.....", s="....X..o....X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x...x.X...", s="....X.......X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
    "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
    "rim": [dict(k="X.........x.....", s="....o.......o...", h="..x...x...x...x."), dict(k="X.......x.......", s="....o.......o..o", h="..x...x...x..xx.")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")
    elif fill == "kime": D.S[b] = "X.....X.....X..."; D.K[b] = "X.....X.....X..."; D.H[b] = NO; D.cym(b, "C2:1.5! C2:1.5! C2:1!")

# ================= 歌（下書きのまま の旋律。1小節 → 2小節）=================
PUSH = [True]
SMALL = set("ゃゅょぁぃぅぇぉャュョァィゥェォ")
def morae(txt):
    out = []
    for ch in txt:
        if out and (ch in SMALL or ch == "っ"): out[-1] += ch
        else: out.append(ch)
    return out
def stretch(melbar, lyric):
    """SC01 の1小節（4拍）を、長さを倍にして2小節の (型, 度数, 歌詞) にする。小節をまたぐ音は、小節の終わりで切る"""
    toks = melbar.replace("6,:", "7,:").split(); pos = 0.0; ev = []
    for t in toks:
        dg, d = t.split(":"); d = float(d) * 2
        if dg != "R": ev.append([pos, d, dg])
        pos += d
    # リズム: 長さを倍にしただけだと4分と2分ばかりの形になる（過去の曲と同じ形）。拍の頭の長い音を、8分早く食って入る（パンクの前のめり）。音の高さは変えない
    flip = PUSH[0]
    for k in range(1, len(ev)):
        p, d, dg = ev[k]; pp, pd_, _ = ev[k - 1]
        if p % 1 == 0 and p % 4 != 0 and d >= 1 and pd_ >= 1.5 and abs(pp + pd_ - p) < 1e-6:
            if flip: ev[k][0] -= 0.5; ev[k][1] += 0.5; ev[k - 1][1] -= 0.5
            flip = not flip
    PUSH[0] = flip
    mo = morae(lyric); assert len(mo) == len(ev), (melbar, lyric, len(mo), len(ev))
    rows = []
    for h in (0, 1):
        g = ["."] * 16; ds = []; ly = ""
        for k, (p, d, dg) in enumerate(ev):
            if not (h * 4 <= p < h * 4 + 4): continue
            s0 = int(round((p - h * 4) * 4)); s1 = min(16, int(round((p + d - h * 4) * 4)))
            g[s0] = "x"
            for s_ in range(s0 + 1, s1): g[s_] = "-"
            ds.append(dg); ly += mo[k]
        rows.append(("".join(g), " ".join(ds), ly) if ds else ("R", "", ""))
    return rows
def sing(name, pairs):
    rows = []
    for mb, ly in pairs: rows += stretch(mb, ly)
    SG.sing(name, rows)

WR = ["3:0.5 2:0.5 3:0.5 5:1 3:0.5 2:1", "1:1.5 6,:0.5 1:2", "3:0.5 2:0.5 3:0.5 6:1 5:0.5 3:1", "2:1.5 1:0.5 2:2", "5:0.5 3:0.5 5:0.5 1':1 7:0.5 5:1", "6:1.5 5:0.5 3:2",
      "4:0.5 3:0.5 2:0.5 3:1 5:0.5 6:1", "5:3 R:1", "3:0.5 2:0.5 3:0.5 5:1 3:0.5 2:1", "1:1.5 6,:0.5 7,:2", "R:0.5 1:0.5 2:0.5 3:0.5 5:0.5 6:0.5 1':1", "7:2 R:2"]
WT = ["5:0.5 5:0.5 5:0.5 5:0.5 2':1 1':0.5 7:0.5", "6:1 5:0.5 3:0.5 5:2", "3:0.5 3:0.5 3:0.5 3:0.5 1':1 7:0.5 6:0.5", "5:1.5 3:0.5 2:2",
      "5:0.5 5:0.5 5:0.5 5:0.5 3':1 2':0.5 1':0.5", "7:1 6:0.5 5:0.5 6:2", "6:0.5 6:0.5 6:0.5 6:0.5 2':1 1':0.5 6:0.5", "5:3 R:1",
      "1':0.5 1':0.5 1':0.5 1':0.5 3':1 2':0.5 1':0.5", "7:1 5:0.5 3:0.5 5:2", "3:0.5 3:0.5 3:0.5 3:0.5 6:1 5:0.5 3:0.5", "2:1.5 1:0.5 2:2",
      "5:0.5 5:0.5 5:0.5 5:0.5 1':1 2':0.5 3':0.5", "2':1 1':0.5 7:0.5 1':2", "6:0.5 6:0.5 6:0.5 6:0.5 5:1 3:0.5 2:0.5", "5:3 R:1"]
KE1 = ["1':0.25 7:0.25 6:0.25 5:0.25 6:0.5 3:0.5 5:1 R:1", "R:3 3:0.25 5:0.25 6:0.25 1':0.25", "2':0.25 1':0.25 7:0.25 6:0.25 7:0.5 5:0.5 6:1 R:1", "R:3 5:0.25 6:0.25 1':0.25 2':0.25",
       "3':0.25 2':0.25 1':0.25 7:0.25 1':0.5 6:0.5 5:1 R:1", "R:3 2:0.25 3:0.25 5:0.25 6:0.25", "1':0.5 7:0.25 6:0.25 5:0.5 3:0.5 2:1 R:1", "R:4"]
HON = ["3':1.5 2':0.5 1':1 7:1", "6:1.5 5:0.5 3:2", "2':1.5 1':0.5 7:1 6:1", "5:2 4:1 3:1"]
MAY = ["R:1 5:1 6:1 7:1", "1':2 7:2", "1':2 7:1 6:1"]                                  # 2小節め: のばす1音を2音に（「ぱち」）
YAM = ["R:1 3:0.5 5:0.5 6:0.5 5:0.5 3:1", "2:4", "R:1 5:0.5 6:0.5 1':0.5 7:0.5 6:1", "5:4", "R:1 1':0.5 7:0.5 6:0.5 5:0.5 3:1", "2:4"]
SOR = ["3':1 2':0.5 1':0.5 7:1 5:1", "6:1.5 5:0.5 3:2", "3':1 2':0.5 1':0.5 7:0.5 1':0.5 2':1", "1':3 R:1", "5:0.5 6:0.5 1':0.5 2':0.5 3':1 2':1", "1':1.5 7:0.5 6:2"]

V = Voice(S, vol=0.17, delay=0.15, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KB, V, LY, oct=3)
CHL = ["じゃがいもを", "ほろう", "どろだらけで", "わっ", "ほくほくのひ", "まつり"]
for n_ in ("サビ1", "サビ2", "サビ3"): sing(n_, list(zip(SOR, CHL)))
sing("朝の畑", list(zip(WR[:6], ["あさのはたけ", "あくび", "てぶくろはめ", "せーの", "ひっぱるつるに", "ごろり"])))
sing("でるわでるわ", list(zip(WT[:8], ["でるわでるわよ", "おおきい", "ちいさいのもね", "ならぶ", "かごはいっぱいだ", "おもたい", "どろのおひげだ", "わっ"])))
sing("たき火", list(zip(MAY, ["たきび", "ぱち", "ぱちり"])))
sing("屋台のメニュー", list(zip(HON, ["じゃがばた", "ころっけ", "にくじゃが", "ぽてち"])))
sing("屋台の煙", list(zip(WT[8:], ["やたいのけむり", "もくもく", "はしをもつてが", "あつい", "しおとばたーで", "ふーふー", "ほっぺがおちるよ", "わっ"])))
sing("芽が出たいも", list(zip(KE1, ["めがでたいもも", "なかまだ", "でこぼこなのも", "いいかお", "ちいさいころの", "ぼくだね", "まるごとすき", ""])))
sing("踊りの輪", list(zip(WR[6:], ["おどりのわに", "よっ", "みんなまざって", "まわる", "ぼくもきみも", "はっ"])))
sing("後夜祭", list(zip(YAM, ["らいねんも", "ね", "このはたけ", "で", "まってるから", "ね"])))
BADS = SG.BAD
if BADS:
    for x in BADS: print("  ×", x)
    raise SystemExit("歌の音の数と歌詞の拍の数が合わない")

SO = ["F#5:0.5 D#5:0.5 B4:0.5 C#5:0.5 D#5:1 F#5:1", "G#5:0.5 F#5:0.5 D#5:0.5 B4:0.5 C#5:2", "B4:0.5 D#5:0.5 F#5:0.5 A#5:0.5 B5:1 A#5:1", "G#5:1.5 F#5:0.5 D#5:2",
      "E5:0.5 G#5:0.5 B5:0.5 G#5:0.5 F#5:1 E5:1", "D#5:0.5 F#5:0.5 A#5:1 G#5:0.5 F#5:0.5 D#5:1", "B4:0.5 D#5:0.5 E5:0.5 G#5:0.5 B5:1 A#5:1", "C#5:1 E5:1 F#5:2"]
assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in SO)

# ================= 伴奏 =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "手びょうし":                                                  # 手びょうしと声の切れはしだけ
        for at in (1, 3): FXB.add(b, at, "clap", 1)
        CHOPV.bar(b, ("R:1.5 B4:0.25 R:0.75 D#5:0.25 R:1.25", "R:0.5 F#5:0.25 R:0.75 B4:0.25 R:0.75 A#5:0.25 R:0.75")[i])
        if last: FXB.add(b, 2, "riser", 2)
    elif n.startswith("サビ"):                                             # パンク＋Kawaii future bass: 8分のダウン・スーパーソウ・主題を全部
        gtr(b, P8, G8[i % 2]); bass(b); sub(b, "x-------x-------"); saw(b, ("x--x--x---x-x---", "x-------x--x--x-")[i % 2], 68)
        motif(b, i, keep={0, 1, 4, 7, 8, 11, 12, 15}); blink(b, i)
        dr(b, "pogo" if n == "サビ3" and i >= 6 else "drive", i, crash_=i % 4 == 0, fill="kime" if last else "short" if i % 4 == 3 else None)
        if i % 4 == 1: piro(b)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1)
    elif n.startswith("にせの立ち上げ"):                                    # 上がっていって、落とす（2は静かな場面へ）
        cut(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[min(3, i // 2)], 66 + i); sub(b)
        bass(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "x-x-x-x-x-x-x-x-")[min(3, i // 2)])
        if i < 7: D.set(b, "X...X...X...X...", NO if i < 2 else ("....X.......X..." if i < 4 else "x.x.x.x.x.x.x.x." if i < 6 else "xxxxxxxxXXXXXXXX"), "x.x.x.x.x.x.x.x." if i < 6 else NO)
        if i >= 4 and i < 7: gtr(b, KEEP[i % 2], right=False)
        if i == 2: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 0, "down", 2) if n.endswith("2") else FXB.add(b, 0, "riser", 4)
    elif n == "立ち上げ":                                                  # 下書きのまま の「送信ボタン」: 和音がだんだん細かくなる → サビへ
        cut(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[i // 2], 66 + i); sub(b, "x---------------" if i < 4 else "x---x---x---x---")
        bass(b, "x-------x-------" if i < 4 else "x-x-x-x-x-x-x-x-")
        gtr(b, ("D---------------", "D-------D-------", P8, P8)[i // 2])
        D.set(b, "X.......X......." if i < 4 else "X...X...X...X...", NO if i < 2 else ("....X.......X..." if i < 4 else "x.x.x.x.x.x.x.x." if i < 6 else "xxxxxxxxXXXXXXXX"), "x.x.x.x.x.x.x.x." if i < 6 else NO)
        if i >= 4: blink(b, 2)
        if i == 4: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("朝の畑", "でるわでるわ", "屋台の煙", "芽が出たいも", "踊りの輪"):
        if n == "朝の畑":                                                   # 2ビート。左のギターだけ。主題は間引く（下書きのまま の書き出し）
            gtr(b, KEEP[i % 2], right=False); bass(b, "x-..x-..x-..x-..", "0 4"); dr(b, "two", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
            motif(b, i, keep={0, 1, 4, 8, 12})
            if i % 2 == 1: blink(b, i + 1)
        elif n in ("でるわでるわ", "屋台の煙"):                               # 前のめりの8ビート。左右のギター
            gtr(b, G8[i % 2], KEEP[i % 2]); bass(b); sub(b, "x-------x-------")
            dr(b, "drive" if n == "でるわでるわ" else "ride", i, crash_=i in (0, 8), fill="cresc" if last else "short" if i % 4 == 3 else None)
            if i >= 8: motif(b, i, keep={0, 1, 4, 7, 8, 11, 12})
            if i % 2 == 0: blink(b, i // 2)
        elif n == "芽が出たいも":                                            # 早口: 半分のノリ＋16分で切る和音（下書きのまま の「消す」）
            cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 69); bass(b, "x-x-x-x-x-x-x-x-", "0 0 4 0"); sub(b, "x-------x-------")
            dr(b, "half", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
            if i % 4 == 3: FXB.add(b, 2, "glitch", 1)
            if i >= 8: gtr(b, KEEP[i % 2], right=False)
        else:                                                               # 踊りの輪: 縦ノリ
            gtr(b, P8, G8[i % 2]); bass(b); sub(b, "x-------x-------"); dr(b, "pogo", i, crash_=i in (0, 4, 8), fill="cresc" if last else None)
            saw(b, "x-------x-------", 66)
            if i % 4 == 1: piro(b, 2)
        if last and n != "踊りの輪": FXB.add(b, 0, "riser", 4)
    elif n.startswith("フック"):                                           # 歌なしのフック: 下書きのまま の主題をギターの和音と全員で
        motif(b, i); motif(b, i + 1, shift=12, keep={1, 4, 8, 11, 15}) if n == "フック2" and i >= 4 else None
        gtr(b, P8); bass(b); sub(b, "X-..X-..X-..X-.."); cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70); blink(b, i)
        dr(b, "pogo", i, crash_=i % 4 == 0, fill="toms" if last else None)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
    elif n == "たき火":                                                    # 静か: ギターの和音をのばして、リムとライド
        gtr(b, "D---------------", right=False); EPR[0].bar(b, f"{N(sorted(voice(S.chords[b], 71, 3))[-1])}:4"); sub(b); dr(b, "rim", i, fill="cresc" if last else None)
        if i % 2 == 1: blink(b, 0)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "屋台のメニュー":                                            # B: メニューの名前を歌う。ハーフ＋スーパーソウ
        gtr(b, KEEP[i % 2]); saw(b, "x---------------", 66); bass(b, "x-------x-x-x---", "0 4 2 0"); sub(b)
        dr(b, "half", i, crash_=i == 0, fill="cresc" if last else None)
        if i % 2 == 1: piro(b)
        if last: FXB.add(b, 0, "riser", 4)
    elif n.startswith("ギターのソロ"):                                      # ソロ: 矩形波のリードが主旋律、ギターは8分のダウン
        SOLO.bar(b, SO[i]); gtr(b, P8, KEEP[i % 2]); bass(b); sub(b, "x-------x-------"); dr(b, "drive", i, crash_=i in (0, 4), fill="toms" if last else None)
        if n == "ギターのソロ" and i % 2 == 1: motif(b, i, keep={0, 4, 8, 12})
    elif n == "ドロップ":                                                  # Kawaii future bass のドロップ: 16分で切る和音・スーパーソウ・主題を1オクターブ上で
        cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70); saw(b, "x.x..x.xx.x..x.x", 68); motif(b, i, shift=12 if i >= 4 else 0)
        bass(b, "x-..x-..x-..x-..", "0 4"); sub(b, "X-..X-..X-..X-.."); dr(b, "four" if False else "pogo", i, crash_=i in (0, 4, 8), fill="toms" if last else None)
        if i % 2 == 1: piro(b)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "後夜祭":                                                    # 後夜祭: テンポが落ちていく。最初の手びょうしがもう一度
        gtr(b, KEEP[i % 2] if i < 8 else "D---------------"); bass(b, "x-------x-------", "0 4") if i < 10 else None; sub(b)
        if i < 8: dr(b, "half", i, crash_=i == 0)
        motif(b, i, keep={0, 4, 8, 12} if i < 10 else {0})
        if i >= 6: FXB.add(b, 1, "clap", 1); FXB.add(b, 3, "clap", 1)
        if last: blink(b, 1)
SL.end(S.nb); SR.end(S.nb)
FXB.write()
S.fade_out = 0
S.desc = ("仮: 重音テト（クリア）のボカロ。Kawaii future bass × パンク（180・ロ長調・約4分32秒）。歌の旋律と音の入れ方は「下書きのまま」（人間の楽譜から作った曲）から受けついだ。"
          "秋の畑のじゃがいも掘りのお祭り。手びょうしと声の切れはしで始まっていきなりサビ、最後は後夜祭でテンポが落ちて、手びょうしがゆっくりになって終わる。形はくじ（種 1820）")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import load, save
path = sys.argv[1]
js = load(path); print("  ギターの強さ:", SL.velocity(js) + SR.velocity(js)); js["diGuitar"] = "emily"; js["guitarWobble"] = False; save(path, js)
post(path, S, VOCAL, "clear", gains={"手びょうし": 3.0, "たき火": 1.5, "ドロップ": 1.5, "ギターのソロ2": 0.8, "後夜祭": 1.0}, swing=0.0, feel="pushed", human=0.38)
