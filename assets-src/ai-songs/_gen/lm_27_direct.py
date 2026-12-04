# LM 27「DIRECT HIT」（仮）— インストのラウドメタル。4分の4・120・ハ短調（ドロップC）。131小節・約4分22秒。
# 2026-12-04 人間「ラウドメタルも作りましょう。テンポは120でテクニカルでダイレクトに来る音。クラッシュ、チャイナ、スプラッシュ、テクニカルなフィル。
#   そこに混ぜるグルーブ。ラウドメタルにスラップベースのメロディ。インパクト音。ギターは3音を重ねがけ。」→（質問の答え）3本のギターを重ねる（Rギター・Lギター・リードギター）
# 物語: 夜の工業地帯。鉄塔に雷が落ちるまでと、落ちたあと。インパクトの音は「落雷」の役で、最初・まん中・最後の一撃の3回だけ大きく落とす。
# 形: くじ（form_dice.py --skeleton 1204120 270 120 --min-chorus 2）。始まり＝いきなり全員でフック／終わり＝旋律の最後の音で、後奏なしに一撃。
# 旋律の芯（くじ）: 3連で3つ上がって、4つめで半音下がる（ド・レ・ミ♭ → レ）。崩し: 句の最後を次の句に食いこませる・6度以上跳び上がってのばす・句の長さを 5・3。
# 音: ラウドのギター（参考の音 wide-dark-wall）＝Rギター・Lギター（左右のリズム）・リードギターの3本を重ねる／スラップベースが旋律（親指・はじく・ゴースト）＋指弾きの低い支え／
#   ドラム crocell-punch（キックはトリガー＋重みのあるキック）・クラッシュ・チャイナ・スプラッシュ・リニアと実演のフィル／刻む場面とはねる16分のグルーブの場面を混ぜる。
# 似た曲との区別: 空気を切る（ボカロ・120→140→160・ロ短調・キーボードとシンセが主役）とは、歌なし・テンポ一定・ハ短調・スラップが主役・始まりと終わり。
from vocalo_lib import *
import lm25_lib as L9
import re as _re, os as _os, random as _rnd
VOCAL = False

S = Song("97", "direct", "DIRECT HIT（仮）", "Direct Hit", 120, 4, "C", "minor", "ラウドメタル（インスト）")
S.kit = "crocell-punch"; S.flags = S.flags + " --ref-tone wide-dark-wall --bass bnb-loud --space room --space-wet 0.06"
HK = ["Cm9", "Abmaj7", "Fm9", "Gsus4"]
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("落雷", 4, "drop", HK)
scene("鉄塔", 6, "pre", ["Cm9", "Cm9", "Abmaj7", "Bb", "Fm9", "Gsus4"])
scene("電線", 16, "verse", ["Cm9", "Cm9", "Db", "Db", "Cm9", "Cm9", "Bb", "Ab"] * 2)
scene("スラップのソロ", 8, "solo", ["Cm9", "Eb", "Fm9", "G7"] * 2)
scene("停電", 8, "bridge", ["Abmaj7", "Eb/G", "Fm9", "Cm9", "Abmaj7", "Bb", "Gsus4", "G"])
scene("再起動", 6, "pre", ["Fm9", "Gsus4", "Abmaj7", "Bb", "Db", "Gsus4"])
scene("サビ", 12, "chorus", ["Ab", "Bb", "Gm7", "Cm9"] * 3)
scene("火花", 6, "verse", ["Ebmaj7", "Bb/D", "Cm9", "Abmaj7", "Fm9", "Gsus4"])
scene("重いサビ", 8, "chorus", ["Cm", "Cm", "Db", "Db", "Ab", "Ab", "G", "G"])
scene("早口", 16, "verse", ["Cm9", "Cm9", "Bb", "Ab"] * 4)
scene("二度目の落雷", 8, "drop", HK * 2)
scene("嵐", 10, "chorus", ["Ab", "Bb", "Cm9", "Cm9", "Ab", "Bb", "Db", "Db", "Gsus4", "G"])
scene("ギターソロ", 12, "solo", ["Cm9", "Abmaj7", "Eb", "Bb"] * 3)
scene("最後の一撃", 11, "outro", HK * 2 + ["Ab", "G", "Cm"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
D = S.drumkit(); LY = Lyrics(S); N = lambda m: nm(m); FXH = {}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
_strip = lambda p: {k: v for k, v in p.items() if k not in ("role", "instrument", "notes")}

# ================= 3本のギター（R・L・リード）＋ベース（スラップの旋律と指弾きの低い支え）=================
_rf = L9.riff_parts("R:4", vol=0.1)[0]; _rh = L9.rhythm_parts("R:4", "R:4")
_rgs = {k: v for k, v in _strip(_rf).items() if k != "powerChord"}                                  # ラウドの壁: パワーコード（根音・5度・オクターブ）で
_rgs["fx"] = list(_rgs.get("fx", [])) + [{"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.6}]                 # 高い所のざらつきを切る
RG = S.track("Rギター（右のリズム）", "distGuitar", **{**_rgs, "pan": 0.8, "volume": 0.085})
LG = S.track("Lギター（左のリズム）", "distGuitar", **{**_rgs, "pan": -0.8, "volume": 0.085, "guitarTone": "loud-mid-hs"})
LEADG = S.track("リードギター", "distGuitar", **_strip(L9.lead_part("R:4", vol=0.17, pan=0.0)))
CLEANG = S.track("クリーンのギター（停電）", "distGuitar", **_strip(L9.clean_part("R:4", vol=0.13, pan=0.2)))
SLAP = S.track("スラップベース（旋律）", "slap", volume=0.26, gainDb=4, pan=0.0, fx=[{"type": "eq", "low": 1, "mid": 2, "midHz": 1800, "high": -1}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6},
               {"type": "compressor", "threshold": -18, "ratio": 4, "attack": 0.003, "release": 0.08}])
BASS = S.track("ベース（指弾きの低い支え）", "bass", volume=0.1, pan=0, amp="bassSplit", ampDrive=0.6, duck=0.2, fx=[{"type": "eq", "low": 0, "mid": 2, "midHz": 2200, "high": 1}])
PAD = [S.track(f"暗いパッド{i + 1}", "pad", patch="surgePadNewtonWasEvil", volume=0.05, pan=(-0.3, 0.3)[i], reverb=0.35, fx=[LP(4000)]) for i in range(2)]
IMP = S.track("落雷（インパクト）", "impactHit", volume=0.12, pan=0.0, reverb=0.4)
CYMFX = S.track("シンバルの効果音（逆回し・チャイナの逆回し）", "guitar", patch="cymbalFx", volume=0.06, pan=0, modulate=False)
GFX = S.track("ギターの効果音（ピックスクレイプ）", "distGuitar", **_strip(L9.gfx_part("R:4", vol=0.06)))
FX = lambda name, v, pn=0.0, rv=0.2: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXA, FXB = FX("効果音の重ね1（上がる・当たる・落ちる）", 0.055, 0.1, 0.3), FX("効果音の重ね2（逆回し・グリッチ）", 0.045, -0.15, 0.3)
FXK = {"riser": "F#4", "down": "G4", "rev": "G#4", "impact": "G5", "subdrop": "G#5", "kira": "D4", "glitch": "D#6", "wind": "C7"}
def fxh(b, at, name, L): FXH.setdefault(b, []).append((at, name, min(L, 4 - at)))
def thunder(b, big=True):
    """落雷: インパクト（ドン）・サブの落ち・当たる音を重ねる。前の小節の後半に逆回しのチャイナで吸いこむ"""
    IMP.bar(b, ("C2" if big else "E2") + ":4"); fxh(b, 0, "impact", 2); fxh(b, 0, "subdrop", 3)
    if b > 0: CYMFX.bar(b - 1, "R:2 D4:2")


def root(ch): return _re.match(r"([A-G][#b]?)", ch)[1]
PCX = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
def low_root(ch, lo=36): pc = PCX[root(ch)]; return lo + ((pc - lo) % 12)
SCALE = {0, 2, 3, 5, 7, 8, 10, 11}
def ladder(b, lo):
    ch = S.chords[b]; r = low_root(ch, lo); cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCALE if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]
    return L, L.index(r)
def tone(L, z, ch, r):
    if ch == "p": return r + 1
    if ch == "f": return r + 6
    if ch in "ab": return L[z - (1 if ch == "a" else 2)]
    return L[z + int(ch)]
def riff_notes(s, pitch, kick=False):
    out = []; kk = ["."] * 16; i = 0
    while i < 16:
        c = s[i]; L_ = 1
        if c not in ".-":
            while i + L_ < 16 and s[i + L_] == "-": L_ += 1
            acc = i == 0 or s[i - 1] == "."; out.append(f"{N(pitch(c))}:{L_ * 0.25:g}" + ("!" if acc else "")); kk[i] = "X" if acc else "x"
        else:
            while i + L_ < 16 and s[i + L_] in ".-": L_ += 1
            out.append(f"R:{L_ * 0.25:g}")
        i += L_
    return (" ".join(out), "".join(kk)) if kick else " ".join(out)

# リフ（自作。0〜9＝根音から上へ何段目、p＝半音上（フリジアン）、f＝増4度、a/b＝下へ）
RIFFS = {                                                                                      # ラウドの刻み（16分の連打・シンコペーション・低い開放弦のペダル）
    "hit":    ["0-----0.0.000p0.", "0-----0.0.003.2."],                                         # 落雷: のばして、刻んで返す
    "tower":  ["0.00.00.0p.00.3.", "0.00.00.0p.0p03."],                                         # 鉄塔
    "wire":   ["00000000p.0.7.6.", "00000000p.0.3.2.", "0000p0000p00p.7.", "00000000p.0.8.7."],  # 電線: 同じ音を連打してから跳ぶ
    "groove": ["0..0.0..0p..0.3.", "0..0.0..0p..00b."],                                         # グルーブ（djent のシンコペーション）
    "chug":   ["0000p0000p00p0p0", "0000p0000p0030p0"],                                         # 刻み
    "bd":     ["0.....0.0...0.0.", "0.....0.0..p0.0."],                                         # 重いサビ（ブレイクダウン）
    "gal":    ["0.00p.007.006.00", "0.004.005.006.77"],
    "long":   ["0---------------", "0-------3-------"],
    "stab":   ["0.0.....0.0...4.", "0.0.....0.0...p."],
    "run":    ["0123456776543210"],
}
GR = {}
def guitar(b, kind, double=True):
    n, i, Lsc, _ = S.scene_of(b); v = RIFFS[kind]; s = v[i % len(v)]
    if i == Lsc - 1 and kind in ("wire", "chug", "gal", "groove") and n not in ("最後の一撃",): s = RIFFS["run"][0]   # 場面の最後: 16分で駆け上がって下りる
    GR[b] = s; L, z = ladder(b, 36); r = L[z]
    RG.bar(b, riff_notes(s, lambda c: tone(L, z, c, r)))
    if double: LG.bar(b, riff_notes(s, lambda c: tone(L, z, c, r)))                            # Lギター: 同じリフを左で（左右の2本の壁＋リードの3本）


def slap_fill(b):
    """4小節ごとの最後: スラップのはじく音で16分の駆け上がり（スラップが前に出る所）"""
    ch = S.chords[b]; r = low_root(ch, 28); ok = [m for m in range(r, r + 25) if m % 12 in SCALE]
    up_ = ok[:8]; SLAP.bar(b, "R:2 " + " ".join(f"{N(m)}:0.25" + ("'" if k % 2 else "!") for k, m in enumerate(up_)))
def slap_riff(b):
    """リフの場面: スラップの親指がリフと同じ所を根音のオクターブで（はじく音とゴーストを足す）"""
    s = GR.get(b, "0---------------"); L, z = ladder(b, 28); r = L[z]
    toks = []; i = 0
    while i < 16:
        c = s[i]; L_ = 1
        if c not in ".-":
            while i + L_ < 16 and s[i + L_] == "-": L_ += 1
            m = tone(L, z, c, r); toks.append(f"{N(m)}:{L_ * 0.25:g}" + ("!" if i == 0 or s[i - 1] == "." else ""))
        else:
            while i + L_ < 16 and s[i + L_] in ".-": L_ += 1
            toks.append(f"{N(r + 12)}:0.25'" + (f" R:{(L_ - 1) * 0.25:g}" if L_ > 1 else "") if L_ >= 2 else f"{N(r)}:0.25,")   # 休みの頭ではじく／短い休みはゴースト
        i += L_
    SLAP.bar(b, " ".join(toks))


SLAPPAT = {"groove": ["T.gPT.gPTgP.TgPS", "T.gPT.gFT.PgT.PP"], "drive": ["T.P.T.P.T.PgT.PS", "TgP.TgP.T.P.TPTP"], "half": ["T-------g.P.T.P.", "T-------g.F.S.P."]}
def slap(b, kind):
    ch = S.chords[b]; r = low_root(ch, 28); f5 = r + 7; s7 = r + 10 if "maj" not in ch else r + 11
    pat = SLAPPAT[kind][b % 2]; toks = []; i = 0
    while i < 16:
        c = pat[i]; L_ = 1
        while i + L_ < 16 and pat[i + L_] == "-": L_ += 1
        d = f"{L_ * 0.25:g}"
        toks.append({"T": f"{N(r)}:{d}!", "P": f"{N(r + 12)}:{d}'", "F": f"{N(f5)}:{d}", "S": f"{N(s7)}:{d}'", "g": f"{N(r)}:{d},", ".": f"R:{d}"}[c]); i += L_
    SLAP.bar(b, " ".join(toks))


def low(b, pat="x---------------"):
    """指弾きの低い支え: リフのある小節は、リフの強い所（休みのあとの音）だけを根音で押さえる（キックと同じ所）"""
    r = low_root(S.chords[b], 24)
    if b in GR:
        kk = riff_notes(GR[b], lambda c: 60, kick=True)[1]; pat = "".join("x" if c == "X" else "." for c in kk)
        pat = "".join(pat[k] if pat[k] == "x" else ("-" if k and pat[:k].rstrip(".") and "x" in pat[:k] and all(c != "x" for c in pat[k:k + 1]) else ".") for k in range(16))
    BASS.bar(b, " ".join(_gn(pat, r)))
def _gn(pat, m):
    out = []; i = 0
    while i < 16:
        L_ = 1
        if pat[i] in "xX":
            while i + L_ < 16 and pat[i + L_] == "-": L_ += 1
            out.append(f"{N(m)}:{L_ * 0.25:g}" + ("!" if pat[i] == "X" else ""))
        else:
            while i + L_ < 16 and pat[i + L_] not in "xX": L_ += 1
            out.append(f"R:{L_ * 0.25:g}")
        i += L_
    return out
def pad(b): v = sorted(voice(S.chords[b], 60, 2)); [PAD[j].bar(b, f"{N(v[j])}:4") for j in range(2)]


# ================= 旋律（自作。記号: ! 強く ,弱く ' 短く _ つなぐ < ふくらむ ^ チョーキング）=================
def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s, t=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t) for x in s.split()))
# フック: 芯「ド・レ・ミ♭（3連）→ レ」→ 6度跳んでのばす → 芯を F で → 高くのばして次の句に食いこむ
HOOK = ["C4:0.1667! D4:0.1667 Eb4:0.1666 D4:1.5 R:0.5 G4:0.5' Bb4:0.5 C5:0.5",
        "R:0.5 C4:0.5' Ab4:2!< G4:0.5 Eb4:0.5",
        "F4:0.1667! G4:0.1667 Ab4:0.1666 G4:1.5 R:0.5 C5:0.5' Eb5:0.5 F5:0.5",
        "G5:2!< F5:0.5 D5:0.5 B4:1_"]
LAST_HIT = "C4:0.1667! D4:0.1667 Eb4:0.1666 D4:1.5 R:0.5 G4:0.5' Bb4:0.5 C5:0.5"
CHORUS = ["Eb5:1.5! C5:0.5 Ab4:1 C5:1", "D5:1.5 Bb4:0.5 F4:1 Bb4:1", "D5:0.5 R:0.5 G5:2^ F5:1",      # 3小節の句（崩し: 句の最後を次の句へ）
          "Eb5:0.1667! F5:0.1667 G5:0.1666 F5:1.5 R:0.5 C5:0.5' Eb5:0.5 G5:0.5", "Bb5:2!< Ab5:0.5 F5:0.5 D5:1_", "D5:1 Bb4:0.5 G4:0.5 G4:2",
          "Eb5:1.5! C5:0.5 Ab4:1 C5:1", "D5:1.5 Bb4:0.5 F4:1 Bb4:1", "D5:0.5 R:0.5 G5:2^ F5:1",
          "Eb5:0.1667! F5:0.1667 G5:0.1666 F5:1.5 R:0.5 C5:0.5' Eb5:0.5 G5:0.5", "C6:3!< Bb5:1", "G5:4_"]
SPARK = ["G5:1 F5:0.5 Eb5:0.5 D5:1 Bb4:1", "F5:1 D5:0.5 Bb4:0.5 F4:2", "Eb5:1 D5:0.5 C5:0.5 G4:1 Eb4:1", "C5:1 Bb4:0.5 Ab4:0.5 Eb4:2",
         "Ab4:0.5 C5:0.5 Eb5:0.5 F5:0.5 Ab5:2<", "G5:4"]
STORM = ["R:0.5 Eb4:0.5' C5:3!<", "D5:2 Bb4:2", "C5:4^", "Eb5:2 D5:1 C5:1",                     # 4小節のばす長い句
         "R:0.5 Eb4:0.5' C5:3!<", "D5:2 F5:2", "Ab5:4^", "F5:2 Eb5:1 Db5:1", "D5:4<", "B4:2 D5:1 G5:1"]
# スラップのソロ（スラップ: 親指・はじく（'）・ゴースト（,））
SLAPSOLO = ["C2:0.25! C3:0.25' R:0.25 C2:0.25, Eb2:0.25 G2:0.25 C3:0.25' Bb2:0.25 G2:0.5! R:0.25 F2:0.25 G2:0.25 Bb2:0.25 C3:0.5'",
            "Eb2:0.25! Eb3:0.25' R:0.25 Eb2:0.25, G2:0.25 Bb2:0.25 Eb3:0.25' D3:0.25 Bb2:0.5! R:0.25 Ab2:0.25 Bb2:0.25 D3:0.25 Eb3:0.5'",
            "F2:0.25! F3:0.25' R:0.25 F2:0.25, Ab2:0.25 C3:0.25 Eb3:0.25' C3:0.25 G3:0.5! R:0.25 F3:0.25 Eb3:0.25 C3:0.25 Ab2:0.5'",
            "G2:0.1667! A2:0.1667 B2:0.1666 Bb2:0.5 R:0.25 G2:0.25, F2:0.25 D2:0.25 B1:0.5! R:0.5 D2:0.25 F2:0.25 G2:0.5",
            "C2:0.25! C3:0.25' R:0.25 C2:0.25, Eb2:0.25 G2:0.25 C3:0.25' Bb2:0.25 G2:0.5! R:0.25 F2:0.25 G2:0.25 Bb2:0.25 Eb3:0.5'",
            "Eb2:0.25! Eb3:0.25' R:0.25 Eb2:0.25, G2:0.25 Bb2:0.25 Eb3:0.25' F3:0.25 G3:0.5! R:0.25 F3:0.25 Eb3:0.25 D3:0.25 Bb2:0.5'",
            "F2:0.1667! G2:0.1667 Ab2:0.1666 G2:0.5 R:0.25 F2:0.25, C3:0.25 Eb3:0.25 F3:0.5! R:0.25 Eb3:0.25 C3:0.25 Ab2:0.25 F2:0.5",
            "G2:0.25! G2:0.25' R:0.25 G2:0.25' D3:0.25 F3:0.25 G3:0.5! R:2"]
# ギターソロ（速弾き・チョーキングは戻しをゆっくり）
GSOLO = ["C5:0.25 D5:0.25 Eb5:0.25 G5:0.25 C6:1^ Bb5:0.5 G5:0.5 Eb5:1", "Ab5:0.1667 G5:0.1667 F5:0.1666 Eb5:0.5 C5:1 R:0.5 Eb5:0.5 F5:0.5 G5:0.5",
         "Bb5:0.25 G5:0.25 Eb5:0.25 Bb4:0.25 G5:2^ F5:1", "D5:0.25 F5:0.25 Bb5:0.25 D6:0.25 C6:1 Bb5:1 F5:1",
         "C6:0.25 Bb5:0.25 G5:0.25 Eb5:0.25 C5:0.25 Eb5:0.25 G5:0.25 C6:0.25 Eb6:2^", "Eb6:0.5 C6:0.5 Ab5:0.5 Eb5:0.5 C5:2",
         "G5:0.1667 Ab5:0.1667 Bb5:0.1666 Ab5:0.5 G5:0.5 Eb5:0.5 Bb5:2<", "F5:0.25 G5:0.25 Bb5:0.25 D6:0.25 F6:2^ D6:1",
         "C6:0.25 D6:0.25 Eb6:0.25 G6:0.25 F6:0.25 Eb6:0.25 D6:0.25 C6:0.25 Bb5:0.5 G5:0.5 Eb5:1", "Ab5:1.5^ G5:0.5 F5:1 Eb5:1",
         "Eb5:0.25 G5:0.25 Bb5:0.25 Eb6:0.25 G6:2!^ F6:1", "D6:0.25 F6:0.25 D6:0.25 Bb5:0.25 F5:0.25 D5:0.25 Bb4:0.5 R:2"]
CLEAN = ["Eb4:0.5 C5:0.5 G4:0.5 Eb5:0.5 R:2", "G3:0.5 Eb4:0.5 Bb4:0.5 G4:0.5 R:2", "F3:0.5 Eb4:0.5 C5:3",                       # 停電: 低い音から6度以上跳ぶ
         "C4:0.5 Ab4:0.5 G4:1 Eb4:2", "Ab3:0.5 F4:0.5 Eb4:0.5 C5:0.5 R:2", "Bb3:0.5 G4:0.5 F4:3", "G3:0.5 Eb4:0.5 D4:3", "B3:4"]

# ================= ドラム（実際のドラマーの演奏のフレーズ集から選ぶ。ラウドのキックはリフとユニゾン）=================
from loud25_drums import Library
LIB = Library(seed=27120)
NO = "." * 16
CYMP = {"c": "C2", "g": "G2", "s": "A2", "n": "B2"}; RIDEP = {"r": "D2", "u": "F2"}
TOMQ = {"1": "C4", "2": "A3", "3": "F3", "4": "D3", "a": "C4", "b": "A3", "c": "F3", "d": "D3"}
DP = {"落雷": dict(kind="break", energy=(0.85, 1.0), styles=["metalcore", "metal", "loudrock"]),
      "鉄塔": dict(kind="pre", energy=(0.6, 0.9), styles=["metal", "metalcore", "loudrock"]),
      "電線": dict(kind="verse", energy=(0.6, 0.9), styles=["metal", "loudrock", "funk"]),
      "スラップのソロ": dict(kind="solo", energy=(0.5, 0.85), styles=["funk", "rock", "latin"], need_toms=True),
      "再起動": dict(kind="pre", energy=(0.6, 0.95), styles=["metal", "metalcore"]),
      "サビ": dict(kind="chorus", energy=(0.7, 1.0), styles=["metal", "loudrock", "metalcore"]),
      "火花": dict(kind="verse", energy=(0.4, 0.7), styles=["funk", "rock", "hiphop"]),
      "重いサビ": dict(kind="break", energy=(0.6, 1.0), feel="half"),
      "早口": dict(kind="verse", energy=(0.85, 1.0), styles=["metal", "metalcore", "punk"]),
      "二度目の落雷": dict(kind="break", energy=(0.85, 1.0), styles=["metalcore", "metal", "loudrock"]),
      "嵐": dict(kind="chorus", energy=(0.8, 1.0), styles=["metal", "metalcore", "loudrock"]),
      "ギターソロ": dict(kind="solo", energy=(0.6, 0.95), styles=["metal", "rock", "loudrock"], need_toms=True),
      "最後の一撃": dict(kind="chorus", energy=(0.85, 1.0), styles=["metalcore", "metal"])}
GROOVE = ("電線", "スラップのソロ", "火花")                                                   # はねる16分のグルーブを混ぜる場面（後半）
PRE = {}
for _n in SC:
    if _n not in DP: continue
    _b0 = S.sc(_n)[0]; _L = len(S.sc(_n)); _c = dict(DP[_n]); _kind = _c.pop("kind")
    for _j, _bar in enumerate(LIB.fit(_L, kind=_kind, bpm=120, **_c)): PRE[_b0 + _j] = _bar
TR = _rnd.Random(2712)
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "S.SK1.4N", "K1K2K4SS", "SKS1K2KN", "1S2S4KKN", "SK2K4K4N", "1122K4NN", "S1S2S3S4"]
LIN4 = ["SK1K", "1K4K", "SS4N", "K2K4", "S1S4", "N.SN"]
def _set(bar, k, p, v): x = list(bar[k]); x[p] = v; bar[k] = "".join(x)
def put_lin(bar, seq):
    st = 16 - len(seq); Ls = {k: list(bar[k]) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": Ls[k][p] = "."
        if ch == "S": Ls["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": Ls["k"][p] = "x"
        elif ch == "N": Ls["c"][p] = "N"; Ls["k"][p] = "X"
        elif ch.isdigit(): Ls["t"][p] = "ABCD"[int(ch) - 1] if j % 4 == 0 else ch
    for k in "kshtc": bar[k] = "".join(Ls[k])
    bar["_fill"] = True
for b, bar in sorted(PRE.items()):                                                             # テクニカルに: 4小節ごとのフィル、チャイナ、スプラッシュ、ツーバス
    n, i, L, _ = S.scene_of(b); last = i == L - 1; has_fill = any(c != "." for c in bar["t"])
    if (i % 4 == 3 or last) and not has_fill:
        if (i // 4) % 2 == 1 and not last:
            g = LIB.gmd_fill_bar(bpm=120, energy=(0.6, 1.0))
            if g: bar.update({k: g[k] for k in "kshtc"}); bar["_fill"] = True
        else: put_lin(bar, TR.choice(LIN8) if not last or L > 4 else TR.choice(LIN4))
    if bar.get("_fill"): continue
    if i % 4 == 1 and bar["c"][14] == ".": _set(bar, "c", 14, "s"); _set(bar, "h", 14, ".")      # スプラッシュ: 4拍目の裏
    if n in ("重いサビ",): bar["h"] = NO; bar["c"] = "N...n...N...n..." if i % 2 else "N.......N...n.n."   # ハーフの上でチャイナ
    if n in ("早口", "嵐", "最後の一撃", "落雷", "二度目の落雷"):
        if i % 2 == 1: bar["k"] = bar["k"][:12] + "xxxx"                                        # ツーバスの連打
        else:
            for q in (4, 12): _set(bar, "c", q, "N"); _set(bar, "h", q, ".")                      # 2・4拍にチャイナ
    if n in ("サビ",) and i % 3 == 0: bar["c"] = "C" + bar["c"][1:]                              # 3小節の句の頭にクラッシュ
def write_bar(b, bar, crash=False):
    D.set(b, bar["k"], bar["s"], bar["h"])
    c = bar["c"]
    if crash and c[0] == ".": c = "C" + c[1:]
    tm = L_lane(bar["t"], TOMQ, False); cy = L_lane(c, CYMP, True); rd = L_lane(c, RIDEP, True)
    if tm: D.tom(b, tm)
    if cy: D.cym(b, cy)
    if rd: D.R.bar(b, rd)
def L_lane(s, table, ring):
    out = []; hits = [k for k, c in enumerate(s) if c.lower() in table]
    if not hits: return None
    if hits[0] > 0: out.append(f"R:{hits[0] * 0.25:g}")
    for j, k in enumerate(hits):
        e = hits[j + 1] if j + 1 < len(hits) else 16; L_ = (e - k) if ring else min(e - k, 2)
        out.append(f"{table[s[k].lower()]}:{L_ * 0.25:g}" + ("!" if s[k].isupper() else ""))
        if not ring and e - k > L_: out.append(f"R:{(e - k - L_) * 0.25:g}")
    return " ".join(out)
CRASH = set()
def drums(b, crash=False):
    if crash: CRASH.add(b)
    if b in PRE: write_bar(b, PRE[b], crash)
def unison():
    """リフの場面: キックをギターのリフと同じ所に（グルーブの場面とフィルの小節はフレーズのまま）。1小節おきにリフの強い所へチャイナ"""
    for b, bar in PRE.items():
        n, i, L, _ = S.scene_of(b)
        if b not in GR or i == L - 1 or bar.get("_fill") or any(c != "." for c in bar["t"]): continue
        if n in GROOVE and i >= L // 2: continue
        kk = riff_notes(GR[b], lambda c: 60, kick=True)[1]; bar["k"] = kk
        if i % 2 == 1 and n not in ("重いサビ",):
            for q in range(8, 16):
                if kk[q] == "X": _set(bar, "c", q, "N"); _set(bar, "h", q, ".")
        write_bar(b, bar, b in CRASH)


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "落雷":                                       # いきなり全員でフック。1拍目に落雷
        guitar(b, "hit"); put(LEADG, b, HOOK[i]); (slap_fill(b) if i % 4 == 3 and not last else slap_riff(b)); low(b, "X-----------x-x-"); drums(b, crash=i in (0, 2))
        if i == 0: thunder(b)
        if last: fxh(b, 2, "rev", 2)
    elif n == "鉄塔":                                     # 小節のまん中から入るリフ。スラップが答える
        guitar(b, "tower"); slap(b, "drive" if i % 2 else "groove"); low(b, "x-------x-------"); drums(b, crash=i == 0)
        if i == 0: fxh(b, 0, "impact", 2)
        if last: fxh(b, 0, "riser", 4)
    elif n == "電線":                                     # 連打から跳ぶリフ。後半ははねる16分のグルーブ
        if i < 8: guitar(b, "wire"); slap_riff(b)
        else: guitar(b, "groove"); slap(b, "groove")
        low(b, "x-------x-------"); drums(b, crash=i in (0, 8))
        if i == 8: GFX.bar(b, "C2:1 R:3")
        if last: fxh(b, 2, "rev", 2)
    elif n == "スラップのソロ":                           # スラップベースが旋律。ギターは短い刺し
        put(SLAP, b, SLAPSOLO[i]); guitar(b, "stab"); drums(b, crash=i in (0, 4))
        if i == 0: fxh(b, 0, "impact", 2)
        if last: fxh(b, 0, "riser", 4)
    elif n == "停電":                                     # 静か: クリーンのギターと暗いパッド。低い音から6度以上跳ぶ
        put(CLEANG, b, CLEAN[i]); pad(b); low(b, "x---------------")
        if i >= 2: put(SLAP, b, ("R:2 Eb3:0.5 D3:0.5 C3:1", "R:2 Bb2:0.5 Ab2:0.5 G2:1", "R:2 C3:0.5' Bb2:0.5 G2:1", "R:4", "R:2 G2:0.5' F2:0.5 D2:1", "R:4")[i - 2])
        if i == 6: D.set(b, NO, "....x.......x.x.", "x.x.x.x.x.x.x.x."); fxh(b, 0, "riser", 8)
        if last: D.set(b, "X.......X.......", "x.x.x.x.xxxxXXXX", NO)
    elif n == "再起動":                                   # 1拍早く食って入る。フィルで上がる
        guitar(b, "chug"); slap(b, "drive"); low(b, "X-------x-------"); drums(b, crash=i == 0)
        put(LEADG, b, ("R:3 C5:0.25 D5:0.25 Eb5:0.5", "F5:2 R:1 D5:0.25 Eb5:0.25 F5:0.5", "G5:2 R:1 Eb5:0.25 F5:0.25 G5:0.5", "Bb5:2 R:1 F5:0.25 G5:0.25 Ab5:0.5", "Ab5:3^ R:1", "G5:2 R:2")[i])
        if last: fxh(b, 0, "riser", 4); CYMFX.bar(b, "R:2 C4:2")
    elif n == "サビ":                                     # サビ（別の和音）: 3小節の句、クラッシュの壁
        guitar(b, "long" if i % 3 == 0 else "stab"); put(LEADG, b, CHORUS[i]); slap(b, "drive"); low(b, "X-------x-------"); drums(b, crash=True)
        if i == 0: fxh(b, 0, "impact", 2); fxh(b, 0, "subdrop", 2)
        if last: fxh(b, 2, "rev", 2)
    elif n == "火花":                                     # 新しい旋律、高い所から下りる。グルーブ
        guitar(b, "groove"); put(LEADG, b, SPARK[i]); slap(b, "groove"); low(b, "x-------x-------"); drums(b, crash=i == 0)
        if last: fxh(b, 0, "riser", 4)
    elif n == "重いサビ":                                 # 半分の速さ。ブレイクダウン気味、チャイナで刻む
        guitar(b, "bd"); slap(b, "half"); low(b, "X-----..X-..X-.."); drums(b, crash=i in (0, 4))
        if i == 0: fxh(b, 0, "impact", 2); fxh(b, 0, "subdrop", 2)
        if last: fxh(b, 2, "rev", 2)
    elif n == "早口":                                     # ギターとスラップのユニゾン。連打から跳ぶ。テクニカルなフィル
        guitar(b, "gal" if i % 4 < 2 else "chug"); (slap_fill(b) if i % 4 == 3 and not last else slap_riff(b)); low(b, "X-.xX-.xX-.xX-.x"); drums(b, crash=i in (0, 8))
        if i in (7, 15): GFX.bar(b, "R:3 D2:1")
        if last: CYMFX.bar(b, "R:2 D4:2")
    elif n == "二度目の落雷":                             # 歌なしのフック。2度目の落雷
        guitar(b, "hit"); put(LEADG, b, HOOK[i % 4], 12 if i >= 4 else 0); (slap_fill(b) if i % 4 == 3 and not last else slap_riff(b)); low(b, "X-----------x-x-"); drums(b, crash=i in (0, 4))
        if i == 0: thunder(b)
        if last: fxh(b, 0, "riser", 4)
    elif n == "嵐":                                       # 4小節のばす長い句。ドラムがいちばん忙しい
        guitar(b, "chug"); put(LEADG, b, STORM[i]); slap(b, "drive"); low(b, "X-------x-------"); drums(b, crash=i in (0, 4, 8))
        if i == 0: fxh(b, 0, "impact", 2)
        if last: fxh(b, 2, "rev", 2)
    elif n == "ギターソロ":                               # リードギターのソロ。速弾きとチョーキング
        guitar(b, "groove" if i < 4 else "chug" if i < 8 else "gal"); put(LEADG, b, GSOLO[i]); slap(b, "groove" if i < 4 else "drive"); low(b, "x-------x-------"); drums(b, crash=i in (0, 4, 8))
        if i == 0: fxh(b, 0, "impact", 2)
        if last: fxh(b, 0, "riser", 4); CYMFX.bar(b, "R:2 D4:2")
    elif n == "最後の一撃":                               # 小節のまん中から入る。旋律の最後の音で、後奏なしに一撃
        if i < 8:
            guitar(b, "hit"); put(LEADG, b, ("R:2 C5:0.5' Eb5:0.5 G5:1", HOOK[1], HOOK[2], HOOK[3], "R:2 C5:0.5' Eb5:0.5 G5:1", HOOK[1], HOOK[2], HOOK[3])[i], 12 if i >= 4 else 0)
            (slap_fill(b) if i % 4 == 3 and not last else slap_riff(b)); low(b, "X-----------x-x-"); drums(b, crash=i in (0, 4))
        elif i == 8:
            guitar(b, "chug"); put(LEADG, b, "Ab5:2! G5:1 F5:1"); slap(b, "drive"); low(b, "X-------x-------"); drums(b, crash=True)
        elif i == 9:
            guitar(b, "stab"); put(LEADG, b, "G5:0.1667! A5:0.1667 B5:0.1666 Bb5:0.5 R:1 B4:0.25 C5:0.25 D5:0.25 Eb5:0.25 F5:0.25 G5:0.25 B5:0.5"); slap(b, "drive"); low(b, "X-------x-------")
            D.set(b, "X.X.X.X.XXXXXXXX", "....X..X.XXXXXXX", NO); D.tom(b, "R:2 C4:0.25 C4:0.25 A3:0.25 A3:0.25 F3:0.25 F3:0.25 D3:0.25 D3:0.25"); CYMFX.bar(b, "R:2 D4:2")
        else:                                             # 最後の一撃: 全員で1音。落雷のインパクト
            RG.bar(b, f"{N(36)}:4!"); LG.bar(b, f"{N(43)}:4!"); put(LEADG, b, "C6:4!"); SLAP.bar(b, f"{N(36)}:1! R:3"); BASS.bar(b, f"{N(24)}:4!")
            D.set(b, "X...............", "X...............", NO); D.cym(b, "C2:4!"); thunder(b)

unison()
for b, hits in FXH.items():
    A_, B__ = [], []
    for at, name, L_ in sorted(hits): (A_ if name in ("riser", "impact", "subdrop", "down") else B__).append((at, name, L_))
    for tr, lst in ((FXA, A_), (FXB, B__)):
        out, t = [], 0.0
        for at, name, L_ in lst:
            if at < t - 1e-6: continue
            if at - t > 1e-6: out.append(f"R:{at - t:g}")
            out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
        if 4 - t > 1e-6: out.append(f"R:{4 - t:g}")
        if lst: tr.bar(b, " ".join(out))
S.fade_out = 0
S.desc = ("仮: インストのラウドメタル・120・ハ短調（ドロップC）。夜の工業地帯、鉄塔に雷が落ちる。Rギター・Lギター・リードギターの3本の重ね、スラップベースの旋律、"
          "クラッシュ・チャイナ・スプラッシュとテクニカルなフィル、刻みとはねるグルーブ。落雷のインパクトは最初・まん中・最後の一撃の3回。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)

from vt3x_lib import *
path = sys.argv[1]
final_gain(path, {"停電": 1.0, "サビ": 1.0, "重いサビ": 0.6})
js = load(path); drum_center(js); js["guitarWobble"] = False; js["human"] = 0.4
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
for k_, v_ in (("crash", 0.82), ("hihat", 0.8)): js["drumMix"].setdefault(k_, {})["level"] = v_                  # 高い音のとがりを下げる
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
for p_ in js["parts"]:
    if p_.get("instrument") == "kick": p_["trigger"] = "punch"; p_["triggerVolume"] = 0.6              # ラウドのキック: トリガー＋重みのあるキック
save(path, js)
