# CC 01「たった2文字」（仮）Just Two Letters — インスト。ピアノだけのキュートコア。4分の4・180・変ロ長調（最後の2場面だけロ長調）。192小節・約4分16秒。
# 2026-11-30 人間「ピアノのみで明るいキュートコアの曲を180テンポで作って。コンセプトは好きな気持ちを伝えたい。」
# v4（2026-11-30 人間「面白くない作り直し。」）: 一から作り直し。v3（ト長調・心臓の音で始まる・21場面）から考えた原因と直し方:
#   1) 弾き方が全部同じ（2ビート／あと乗り＋ウラの和音＋同じ駆け上がり）→ 場面ごとにピアノの技を変える
#      （手の交差の鈴・音の固まり・グリッサンド・3つ割りの分散和音・ストライド・オクターブのトレモロ・早口の同音連打）
#   2) 耳に残る旋律がない → 「すき」のテーマ（す・す・き＝16分2つ＋6度の跳躍）を、言い方を変えて何度も戻す
#   3) 目まぐるしさが足りない → 上の技と、急に止まる・半音ずれる所
#   4) 強弱が平ら → 場面の大きさをならしすぎない（急に落ちる所だけ作らない）
# ジャンルの見本: キュートコアは「かわいさ」を過剰なほどに押し出すネットの美学で、音ではハイパーポップやブレイクコアの速く目まぐるしい曲が合わせられる。
# 形: くじ（form_dice.py --skeleton 3127 250 180 --min-chorus 2 --not-start 静 --not-start 立ち上げ --not-start ドラム）。
#   始まり＝いきなり歌（伴奏なしで1句）→ 伴奏なしでテーマを1回。終わり＝歌の最後の音で、後奏なしに終わる。
#   リズムの取り方: 主＝前のめりの8分（drive）、静かな場面など＝3・3・2（tresillo）。
#   「語り・早口の場面」→ 16分の同じ音の早口、「楽器のソロ」→ ピアノのソロ（3つ割りの分散和音）と左手のストライドのソロ。
# 物語: 鏡の前で、告白の練習を何度もする。すき！ → 言い方を考える → 甘く → かっこよく → 顔から火が出る → 落ち着いて → 言い訳を早口で
#   → 頭の中が大さわぎ → もう一度まっすぐ → 心臓が勝手に → 深呼吸 → 下書き → 会いに行く → 目の前に → 声がふるえる（半音上がる）→ あふれる → すき（後奏なし）
from kp10_lib import *
from vp25_lib import midi
from lm25_lib import transpose
VOCAL = False

# 2026-11-30 人間「たった2文字を電子ピアノバージョンと、キーボードシンセバージョンも作って。」
#   CC_VER=ep（電子ピアノ版）・CC_VER=synth（キーボードシンセ版）。旋律・形・弾き方は同じで、楽器だけを役ごとに選び直す。既定はピアノ版
import os as _os
VER = _os.environ.get("CC_VER", "piano")
_VN = {"piano": ("", "ピアノだけ"), "ep": ("-ep", "電子ピアノだけ"), "synth": ("-synth", "キーボードシンセだけ")}[VER]
S = Song("98", "futamoji" + _VN[0], "たった2文字（仮）", "Just Two Letters", 180, 4, "Bb", "major", f"{_VN[1]}のキュートコア（インスト）")
S.flags = ("--piano salamander " if VER == "piano" else "") + S.flags + " --space room --space-wet 0.12"
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); S.scene(name, n, kind, chs)
THEME = ["Bbmaj9", "Dmaj7", "Gm9", "Ebmaj7#11", "Cm9", "Dm7", "Ebmaj7#11", "F7sus4"]
scene("鏡の前", 8, "intro", ["Bbmaj9", "Dmaj7", "Gm9", "Ebmaj7#11", "Cm9", "F7sus4", "Bbmaj9", "F7sus4"])
scene("すき！", 8, "chorus", THEME)
scene("オルゴール", 8, "interlude", ["Ebmaj9", "F6", "Dm7", "Gm9", "Ebmaj9", "F6", "Gbmaj7", "F7sus4"])
scene("言い方を考える", 10, "verse", ["Gm9", "Cm9", "F7sus4", "Bbmaj9", "Gm9", "Cm9", "Abmaj7", "F7sus4", "Ebmaj7#11", "F7sus4"])
scene("止まる", 1, "bridge", ["Gbmaj7"])
scene("甘く言うなら", 12, "chorus", THEME + ["Gm9", "C7", "Ebm6", "F7sus4"])
scene("かっこよく言うなら", 8, "chorus", ["Gm9", "Ebmaj7#11", "Cm9", "D7b9", "Gm9", "Ebmaj7#11", "Abmaj7", "F7sus4"])
scene("顔から火が出る", 10, "drop", ["Bbmaj9", "Dmaj7", "Gm9", "Gbmaj7"] * 2 + ["Ebmaj7#11", "F7sus4"])
scene("落ち着いて", 8, "chorus", ["Ebmaj9", "Dm7", "Cm9", "Bbmaj9", "Ebmaj9", "Dm7", "Gbmaj7", "F7sus4"])
scene("言い訳を早口で", 8, "verse", ["Gm9", "C7", "Fmaj7", "Dm7", "Gm9", "C7", "Ebmaj7#11", "F7sus4"])
scene("頭の中が大さわぎ", 8, "solo", ["Bbmaj9", "Gm9", "Ebmaj7#11", "F7sus4"] * 2)
scene("もう一度、まっすぐ", 12, "chorus", ["Ebmaj9", "F6", "Dm7", "Gm9", "Cm9", "Dmaj7", "Gm9", "Gbmaj7", "Ebmaj9", "F6", "Bbmaj9", "F7sus4"])
scene("心臓が勝手に", 10, "solo", ["Bbmaj9", "G7b9", "Cm9", "F13", "Dm7", "G7b9", "Cm9", "F13", "Bbmaj9", "F7sus4"])
scene("深呼吸", 6, "break", ["Ebmaj9", "Ebmaj9", "Dm7", "Dm7", "Cm9", "F7sus4"])
scene("下書き", 12, "verse", ["Gm9", "Ebmaj7#11", "F7sus4", "Gm9", "Ebmaj7#11", "Abmaj7", "Gm9", "Ebmaj7#11", "F7sus4", "Dm7", "Gbmaj7", "F7sus4"])
scene("会いに行く", 16, "pre", ["Ebmaj9", "F6", "Dm7", "Gm9", "Ebmaj9", "F6", "Bbmaj9", "Bbmaj9", "Cm9", "Dm7", "Ebmaj9", "Edim7", "F7sus4", "F7sus4", "Gbmaj7", "F7sus4"])
scene("目の前に", 8, "verse", ["Bbmaj9", "Dmaj7", "Gm9", "Ebmaj9", "F6", "Dm7", "Gbmaj7", "F7sus4"])
scene("声がふるえる", 12, "break", ["Gm9", "Gm9", "Ebmaj9", "Ebmaj9", "Cm9", "Dm7", "Ebmaj9", "F7sus4", "Gm9", "Ebmaj9", "Abmaj7", "F#7sus4"])
scene("あふれる", 10, "chorus", ["Emaj9", "F#6", "D#m7", "G#m9", "Emaj9", "F#6", "C#m9", "D#m7", "Gmaj7", "F#7sus4"])
scene("すき", 7, "chorus", ["Bmaj9", "D#maj7", "G#m9", "Emaj7#11", "C#m9", "F#7sus4", "Bmaj9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}
UP1 = {"あふれる", "すき"}                                                       # ここはロ長調（変ロ長調で書いて半音上げる）
LY = Lyrics(S); D = S.drumkit(); NO16 = "." * 16

PIANO = lambda v, pn, rv=0.2, br=-0.15, **k: dict(volume=v, pan=pn, reverb=rv, sustain=1.0, bright=br, **k)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
# 役ごとの楽器（音色・音量の倍率・高い音を削る周波数・ほかのエフェクト）。高い音が尖らないよう、どれも上を削る
ROLE = {
 "ep": {"mel": ("surgeKeysFmEPiano135", 0.62, 6800, []), "oct": ("surgeKeysLightEp", 0.75, 5200, []), "comp": ("surgeKeysLightEp", 0.85, 5600, []),
        "bell": ("kfbGlassEp", 0.7, 7000, [DL(0.75, 0.18, 0.3)]), "run": ("surgeKeysDxEp", 0.7, 6500, []), "arp": ("surgeKeysDxEp", 0.75, 5600, []),
        "cl": ("surgeKeysDxTonez", 0.75, 5800, []), "lb": ("surgeKeysLightEp", 0.9, 2600, []), "lc": ("surgeKeysLightEp", 0.85, 3200, [])},
 "synth": {"mel": ("surgeKeysNanowaveWithNimbus", 0.55, 6500, []), "oct": ("surgeKeysNanowave2Oscs", 0.6, 5000, []), "comp": ("surgeKeysBellKeys2156", 0.7, 6000, []),
        "bell": ("kfbBrightBells", 0.6, 7200, [DL(0.75, 0.22, 0.35)]), "run": ("kfbSquarePluck", 0.65, 6500, [DL(0.5, 0.25, 0.35)]), "arp": ("kfbSquarePluck", 0.6, 6000, [DL(0.75, 0.2, 0.3)]),
        "cl": ("kfbSawStab", 0.55, 5200, []), "lb": ("kfbSub", 0.62, 900, []), "lc": ("surgeKeysNanowave2Oscs", 0.75, 3600, [])}}
_LBL = {"ep": "電子ピアノ", "synth": "キーボードシンセ"}
# 2026-12-01 人間「もう少し切れ味ある音にできないかな？」（電子ピアノ版・キーボードシンセ版）:
#   ①高い音を削る所を上げる（5〜7kHz → 8.5〜11kHz）②2.5kHz あたりと 4.5kHz より上を少し持ち上げる
#   ③コンプのアタックを遅く（25ms）・戻りを速く: 音の立ち上がりだけが前に出る ④響き・やまびこを減らす
#   ⑤和音・音の固まり・左手の和音は短く切る（スタッカート）。旋律はのばしたまま
CUT = {"mel": 1.0, "oct": 1.0, "comp": 0.375, "bell": 1.0, "run": 1.0, "arp": 0.5, "cl": 0.25, "lb": 1.0, "lc": 0.375}
SHARP = lambda lp: [{"type": "eq", "low": -1.0, "mid": 2.0, "midHz": 2600, "high": 2.5 if VER == "ep" else 0.0},
                    {"type": "compressor", "threshold": -22, "ratio": 3.5, "attack": 0.025, "release": 0.08}, LP(lp)]
# キーボードシンセ版 v5: 測ると、のこぎり波・矩形波の 5〜10kHz が v1 より 2.7dB 多く、低いサブベースが全体の大半を占めていた。
#   高い所は v1 のまま開けず、2.6kHz だけ持ち上げ、サブベースを下げて（0.9→0.62）輪郭を出す。
# キーボードシンセ版 v3: v2 は 7.24 点に下がった。のこぎり波・矩形波は上を開けすぎると耳に痛いので、上げ幅を小さくした（上限 8.5kHz・高い所 +1dB）
def _staccato(s, cap):
    out = []
    for t in s.split():
        n, L_ = t.split(":")[0], t.split(":")[1]; L = float(L_.rstrip("!"))
        if n == "R" or L <= cap: out.append(t); continue
        out.append(t.replace(":" + L_, f":{cap:g}" + ("!" if L_.endswith("!") else ""), 1)); out.append(f"R:{L - cap:g}")
    return " ".join(out)
def TR(name, role, v, pn, rv=0.2, br=-0.15, mono=False):
    mk = {"mono": True} if mono else {}
    if VER == "piano": return S.track(name, "piano", **mk, **PIANO(v, pn, rv, br))
    patch, vf, lp, more = ROLE[VER][role]
    lp2 = (min(11000, int(lp * 1.6)) if VER == "ep" else lp) if role not in ("lb",) else lp
    more2 = [{**d, "mix": round(d["mix"] * 0.6, 3)} if d.get("type") in ("delay", "pingpong") and VER == "ep" else d for d in more]   # シンセ版 v6: やまびこは v1 のまま
    t = S.track(name.replace("ピアノ", _LBL[VER]) + f"（{patch}）", "keys", patch=patch, **mk, volume=round(v * vf, 4), pan=pn, reverb=max(0.08, rv - 0.06) if VER == "ep" else rv + 0.04, modulate=False, fx=SHARP(lp2) + more2)
    cap = CUT[role] if VER == "ep" else {"comp": 0.5, "cl": 0.25}.get(role, 1.0)   # シンセ版 v4: 左手の和音まで切ると体が薄くなり 7.2 点台に下がったので、切るのは右手の和音と固まりだけ
    if cap < 1.0:
        _bar = t.bar; t.bar = lambda b, s, _bar=_bar, cap=cap: _bar(b, _staccato(s, cap))
    return t
PRH = TR("ピアノ右手（すきのテーマ・旋律）", "mel", 0.16, 0.05, 0.2, -0.25, True)
POCT = TR("ピアノ（旋律の1オクターブ下・両手のオクターブ）", "oct", 0.08, -0.05, 0.18, -0.2, True)
PC = [TR(f"ピアノ右手（和音）{i + 1}", "comp", 0.048, (0.18, 0.24, 0.3)[i]) for i in range(3)]
PX = TR("ピアノ（手の交差・高い鈴の音）", "bell", 0.07, 0.34, 0.32, -0.3, True)
PRUN = TR("ピアノ（グリッサンド・ソロの速弾き）", "run", 0.07, 0.22, 0.24, -0.25, True)
PARP = TR("ピアノ（分散和音・左手の早口）", "arp", 0.06, -0.12, 0.2, -0.2, True)
PCL = [TR(f"ピアノ（音の固まり・てのひら打ち）{i + 1}", "cl", 0.04, (0.12, 0.2, 0.28)[i], 0.22) for i in range(3)]
PLB = TR("ピアノ左手（低い音）", "lb", 0.085, -0.18, 0.16, -0.1)
PLO = TR("ピアノ左手（低い音の1オクターブ上）", "lc", 0.05, -0.22, 0.16, -0.1)
PLC = [TR(f"ピアノ左手（和音）{i + 1}", "lc", 0.045, (-0.26, -0.32)[i], 0.16) for i in range(2)]


def chk(L):
    for s in L: assert abs(sum(float(x.split(":")[1].rstrip("!")) for x in s.split()) - 4) < 1e-6, s
def lr(b, lo=34): return low_root(S.chords[b], lo)
def nxt(b): return min(b + 1, S.nb - 1)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
SCALE = lambda b: ({11, 1, 3, 4, 6, 8, 10} if S.scene_of(b)[0] in UP1 else {10, 0, 2, 3, 5, 7, 9})
def seq(track, b, notes, step):                                                 # 同じ長さの音を並べる（余りは休み）
    out = [f"{N(m)}:{step:g}" for m in notes]; t = step * len(notes)
    if 4 - t > 1e-6: out.append(f"R:{4 - t:g}")
    track.bar(b, " ".join(out))

# ================= 左手 =================
def drive(b):                                                                   # 前のめりの8分オクターブ。最後の8分は次の和音を先取り
    pat = "x-x-x-x-x-x-x-x-"
    PLB.bar(b, grid(pat, lambda i: lr(nxt(b)) if i == 14 else lr(b))); PLO.bar(b, grid(pat, lambda i: (lr(nxt(b)) if i == 14 else lr(b)) + 12))
def tres(b, chord=True):                                                        # 3・3・2（根音・5度・オクターブ）
    r = lr(b); PLB.bar(b, grid("x-----x-----x---", lambda i: {0: r, 6: r + 7, 12: r + 12}[i]))
    if chord: chord_tracks(S, PLC, b, "...x-.....x-....", 56, 2)
def stride(b):                                                                  # ストライド: 1・3拍に低い音（オクターブ）、2・4拍に和音
    r = lr(b, 31); PLB.bar(b, grid("x---....x---....", lambda i: r if i == 0 else r + 7)); PLO.bar(b, grid("x---....x---....", lambda i: r + 12 if i == 0 else r + 19))
    chord_tracks(S, PLC, b, "....x-......x-..", 57, 2)
def trem(b):                                                                    # 左手のオクターブのトレモロ（16分）
    r = lr(b); PLB.bar(b, " ".join(f"{N(r + (12 if k % 2 else 0))}:0.25" for k in range(16)))
def hold(b, lo=34): PLB.bar(b, f"{N(lr(b, lo))}:4"); PLO.bar(b, f"{N(lr(b, lo) + 12)}:4")

# ================= 右手・飾り =================
def comp(b, pat, center=70): chord_tracks(S, PC, b, pat, center)
def cluster(b, pat, center=78):                                                 # 音の固まり: 音階の隣り合う3音を同時に（てのひらで打つ感じ）
    sc = sorted(m for m in range(center - 4, center + 8) if m % 12 in SCALE(b))[:3]
    for j, t in enumerate(PCL): t.bar(b, grid(pat, lambda i, j=j: sc[j]))
def gliss(b, up=True, lo=62, hi=91, at=2.0):                                    # グリッサンド: 音階を32分で一気に
    sc = [m for m in range(lo, hi + 1) if m % 12 in SCALE(b)]
    if not up: sc = sc[::-1]
    n = min(len(sc), int((4 - at) / 0.125)); out = [f"R:{at:g}"] if at else []
    out += [f"{N(m)}:0.125" for m in sc[:n]]; t = at + n * 0.125
    if 4 - t > 1e-6: out.append(f"R:{4 - t:g}")
    PRUN.bar(b, " ".join(out))
def triplets(b, down=False):                                                    # 3つ割り: 16分を3つずつ上がる（4拍子とずれていく）
    ts = tones(b, 60, 96); ts = ts[::-1] if down else ts; out = []
    for k in range(16): g, r_ = divmod(k, 3); out.append(ts[min(g + r_, len(ts) - 1)])
    seq(PRUN, b, out, 0.25)
def arp8(b, lo=62, hi=82, down=False):                                          # 8分の分散和音（上がって下りる）
    ts = tones(b, lo, hi); path = ts + ts[-2:0:-1]; path = path[::-1] if down else path
    seq(PARP, b, [path[k % len(path)] for k in range(8)], 0.5)
def patter(b, lo=50, hi=70):                                                    # 左手の早口: 和音の音を16分で
    ts = tones(b, lo, hi); seq(PARP, b, [ts[(k * 2 + (k // 4)) % len(ts)] for k in range(16)], 0.25)
BELL = ["Bb6:0.5 R:1 F6:0.5 R:1 D6:0.5 R:0.5", "C7:0.5 R:1 A6:0.5 R:1 F6:0.5 R:0.5", "A6:0.5 R:1 F6:0.5 R:1 D6:0.5 R:0.5", "Bb6:0.5 R:0.5 A6:0.5 R:0.5 G6:0.5 R:1 D6:0.5",
        "G6:0.5 R:1 Eb6:0.5 R:1 Bb5:0.5 R:0.5", "A6:0.5 R:1 F6:0.5 R:1 C6:0.5 R:0.5", "Bb6:0.5 R:1 F6:0.5 R:1 Db6:0.5 R:0.5", "C7:0.5 R:0.5 Bb6:0.5 R:0.5 F6:1 R:1"]
def bell(b, k): PX.bar(b, BELL[k % 8] if S.scene_of(b)[0] not in UP1 else transpose(BELL[k % 8], 1))


def mel(b, s, octave=False):
    if S.scene_of(b)[0] in UP1: s = transpose(s, 1)
    PRH.bar(b, s)
    if octave: POCT.bar(b, " ".join(t if t.startswith("R") else N(midi(t.split(":")[0]) - 12) + ":" + t.split(":")[1] for t in s.split()))


# ================= 旋律（変ロ長調で書く。ロ長調の場面は半音上げる）=================
T = ["F5:0.25 F5:0.25 D6:1.5 R:0.5 C6:0.5 Bb5:0.5 C6:0.5", "C#6:0.75 A5:0.25 F#5:0.5 R:0.5 E5:0.5 F#5:0.5 A5:1",      # すき（す・す・き＝16分2つ＋6度の跳躍）
     "D5:0.25 D5:0.25 Bb5:1.5 R:0.5 A5:0.5 G5:0.5 A5:0.5", "Bb5:0.75 G5:0.25 A5:0.5 R:0.5 F5:0.5 G5:0.5 Bb5:1",
     "Eb5:0.25 Eb5:0.25 C6:1.5 R:0.5 Bb5:0.5 G5:0.5 D6:0.5", "C6:0.75 A5:0.25 F5:0.5 R:0.5 D5:0.5 F5:0.5 A5:1",
     "Bb5:0.5 R:0.25 Bb5:0.25 G5:0.5 R:0.25 G5:0.25 Eb6:2", "D6:0.5 C6:0.5 Bb5:0.5 R:0.5 F5:0.25 F5:0.25 R:1.5"]
M = {
 "鏡の前": [T[0], T[1], "D5:0.25 D5:0.25 R:3.5", "R:2 G5:0.25 G5:0.25 R:1.5", "Eb5:0.25 Eb5:0.25 C6:1.5 R:2", "R:4",
            "F5:0.25 F5:0.25 D6:2.5 R:1", "C6:0.5 Bb5:0.5 G5:0.5 F5:2.5"],
 "すき！": T,
 "言い方を考える": ["Bb5:0.5 R:0.5 A5:0.5 R:0.5 G5:0.25 A5:0.25 Bb5:0.5 R:1", "Eb6:0.5 R:0.5 D6:0.5 R:0.5 C6:0.25 D6:0.25 Eb6:0.5 R:1",
            "C6:0.5 Bb5:0.5 G5:0.5 F5:0.5 R:2", "R:1 D6:0.25 C6:0.25 Bb5:0.5 F5:1 R:1", "G5:0.5 R:0.5 Bb5:0.5 R:0.5 D6:0.25 C6:0.25 Bb5:0.5 R:1",
            "Eb5:0.5 R:0.5 G5:0.5 R:0.5 Bb5:0.25 C6:0.25 D6:0.5 R:1", "C6:0.5 Eb6:0.5 G5:0.5 Ab5:0.5 R:2", "R:1 Bb5:0.25 C6:0.25 Eb6:0.5 F5:1 R:1",
            "G5:0.5 A5:0.5 Bb5:0.5 D6:0.5 R:2", "C6:0.5 R:0.5 Bb5:0.5 R:0.5 F5:0.25 F5:0.25 R:1.5"],
 "甘く言うなら": ["F6:0.25 F6:0.25 D6:1.5 R:0.5 C6:0.5 Bb5:0.5 A5:0.5", "A5:0.75 F#5:0.25 E5:0.5 D5:0.5 R:2", "D6:0.25 D6:0.25 Bb5:1.5 R:0.5 A5:0.5 G5:0.5 F5:0.5",
            "G5:0.75 Eb5:0.25 D5:0.5 R:0.5 Bb4:2", "Eb6:0.25 Eb6:0.25 C6:1.5 R:0.5 Bb5:0.5 G5:0.5 Eb5:0.5", "F5:0.75 D5:0.25 C5:0.5 R:0.5 A4:2",
            "Bb5:0.5 A5:0.5 G5:0.5 F5:0.5 Eb5:0.5 D5:0.5 Bb4:1", "C5:2 R:1 F5:0.25 F5:0.25 R:0.5", "D6:1.5 C6:0.5 Bb5:0.5 A5:0.5 G5:1",
            "E5:1.5 G5:0.5 Bb5:1 C6:1", "Gb5:1.5 F5:0.5 Eb5:1 C5:1", "Bb4:2 R:1.5 F5:0.25 F5:0.25"],
 "かっこよく言うなら": ["G4:0.5 F5:1 D5:0.5 R:0.5 Bb4:0.5 D5:0.5 F5:0.5", "G5:1.5 R:0.5 Bb4:0.5 G5:1.5", "C5:0.5 Bb5:1 G5:0.5 R:0.5 Eb5:0.5 G5:0.5 Bb5:0.5",
            "A5:1.5 R:0.5 F#4:0.5 Eb5:1.5", "D5:0.5 C6:1 Bb5:0.5 R:0.5 G5:0.5 A5:0.5 Bb5:0.5", "G5:1.5 R:0.5 Bb4:0.5 A5:1.5",
            "Eb5:0.5 C6:1 G5:0.5 R:0.5 Eb5:0.5 Ab5:0.5 C6:0.5", "Bb5:2 R:1 F5:0.25 F5:0.25 R:0.5"],
 "落ち着いて": ["Bb5:4", "A5:2 F5:2", "G5:4", "F5:2 R:1 F5:0.25 F5:0.25 R:0.5", "G5:0.25 G5:0.25 Eb6:3.5", "D6:4", "Db6:4", "C6:2 R:2"],
 "言い訳を早口で": ["D6:0.25 D6:0.25 D6:0.25 D6:0.25 C6:0.25 C6:0.25 Bb5:0.5 A5:0.25 A5:0.25 A5:0.25 Bb5:0.25 R:1", "C6:0.25 C6:0.25 Bb5:0.25 G5:0.25 E5:1 R:2",
            "C6:0.25 C6:0.25 C6:0.25 C6:0.25 A5:0.25 A5:0.25 G5:0.5 F5:0.25 F5:0.25 F5:0.25 G5:0.25 R:1", "A5:0.25 A5:0.25 C6:0.25 D6:0.25 A5:1 R:2",
            "Bb5:0.25 Bb5:0.25 Bb5:0.25 Bb5:0.25 A5:0.25 A5:0.25 G5:0.5 F5:0.25 F5:0.25 F5:0.25 G5:0.25 R:1", "Bb5:0.25 Bb5:0.25 G5:0.25 E5:0.25 C5:1 R:2",
            "Bb5:0.25 Bb5:0.25 Bb5:0.25 Bb5:0.25 A5:0.25 A5:0.25 G5:0.25 G5:0.25 F5:0.25 F5:0.25 Eb5:0.25 Eb5:0.25 D5:1", "C5:0.25 Eb5:0.25 F5:0.25 Bb5:0.25 R:1.5 F5:0.25 F5:0.25 R:1"],
 "もう一度、まっすぐ": ["Bb4:0.25 Bb4:0.25 G5:1.5 R:0.5 F5:0.5 Eb5:0.5 F5:0.5", "C5:0.25 C5:0.25 A5:1.5 R:0.5 G5:0.5 F5:0.5 D5:0.5", "A4:0.25 A4:0.25 F5:1.5 R:0.5 E5:0.5 D5:0.5 C5:0.5",
            "D5:0.5 Bb5:2 R:1 A5:0.5", "G4:0.25 G4:0.25 Eb5:1.5 R:0.5 D5:0.5 C5:0.5 D5:0.5", "A4:0.25 A4:0.25 F#5:1.5 R:0.5 E5:0.5 D5:0.5 E5:0.5",
            "Bb4:0.5 G5:2 R:1 F5:0.5", "Bb4:0.5 F5:1.5 Db5:1 Bb4:1", "Bb4:0.25 Bb4:0.25 G5:1.5 R:0.5 Bb5:0.5 C6:0.5 D6:0.5", "D6:2 C6:1 A5:1",
            "F5:0.25 F5:0.25 D6:2.5 R:1", "R:4"],
 "心臓が勝手に": [None, None, None, None, "F5:0.25 F5:0.25 D6:1 R:2.5", None, "Eb5:0.25 Eb5:0.25 C6:1 R:2.5", None, None, None],
 "深呼吸": ["R:2 G5:0.5 Bb5:0.5 D6:1", "D6:4", "R:2 F5:0.5 A5:0.5 C6:1", "C6:4", "R:2 Eb5:0.5 G5:0.5 D6:1", "C6:4"],
 "下書き": ["G5:0.25 G5:0.25 A5:0.25 Bb5:0.25 R:0.5 D6:0.25 D6:0.25 R:2", "Bb5:0.25 A5:0.25 G5:0.25 F5:0.25 R:0.5 G5:0.25 A5:0.25 Bb5:1 R:1", "C6:1 R:0.5 Bb5:0.25 G5:0.25 F5:2",
            "D5:0.25 D5:0.25 F5:0.25 G5:0.25 R:0.5 Bb5:0.25 Bb5:0.25 R:2", "G5:0.25 F5:0.25 Eb5:0.25 D5:0.25 R:0.5 Eb5:0.25 F5:0.25 G5:1 R:1", "Ab5:1 R:0.5 G5:0.25 Eb5:0.25 C5:2",
            "G5:0.25 G5:0.25 A5:0.25 Bb5:0.25 R:0.5 D6:0.25 D6:0.25 R:2", "Bb5:0.25 A5:0.25 G5:0.25 F5:0.25 R:0.5 G5:0.25 A5:0.25 Bb5:1 R:1", "Eb6:1 R:0.5 D6:0.25 C6:0.25 Bb5:2",
            "A5:0.25 A5:0.25 C6:0.25 D6:0.25 R:0.5 F5:0.25 F5:0.25 R:2", "Bb5:0.25 Db6:0.25 F5:0.25 Gb5:0.25 R:0.5 F5:0.25 Db5:0.25 Bb4:1 R:1", "C5:1 R:0.5 Eb5:0.25 F5:0.25 Bb5:2"],
 "会いに行く": ["G5:0.5 G5:0.5 G5:0.5 Eb6:2.5", "D6:1 C6:1 A5:2", "F5:0.5 F5:0.5 F5:0.5 D6:2.5", "C6:1 Bb5:1 G5:2",
            "Bb5:0.5 Bb5:0.5 Bb5:0.5 F6:2.5", "D6:1 C6:1 A5:2", "D5:0.5 D5:0.5 D5:0.5 C6:2.5", "D6:2 R:2",
            "Eb5:0.5 Eb5:0.5 Eb5:0.5 D6:2.5", "C6:1 A5:1 F5:2", "G5:0.5 G5:0.5 G5:0.5 F6:2.5", "Db6:1 Bb5:1 G5:2",
            "F5:0.25 F5:0.25 F5:0.25 F5:0.25 C6:0.5 R:0.5 Eb6:2", "C6:2 Bb5:2", "Bb5:0.25 Bb5:0.25 Bb5:0.25 Bb5:0.25 Db6:0.5 R:0.5 F6:2", "Eb6:1 C6:1 R:1 F5:0.25 F5:0.25 R:0.5"],
 "目の前に": ["D6:1.5 C6:0.5 Bb5:2", "A5:1.5 F#5:0.5 E5:2", "D5:3 R:1", "G5:1.5 F5:0.5 Eb5:2", "F5:1.5 A5:0.5 C6:2", "A5:3 R:1", "Bb5:1 Db6:1 F6:2", "Eb6:2 R:2"],
 "声がふるえる": ["D5:0.25 D5:0.25 D5:0.25 R:0.25 Bb5:3", "A5:2 G5:2", "Bb4:0.25 Bb4:0.25 Bb4:0.25 R:0.25 G5:3", "F5:2 Eb5:2",
            "G4:0.25 G4:0.25 G4:0.25 R:0.25 Eb5:3", "D5:2 C5:2", "G5:0.25 G5:0.25 G5:0.25 R:0.25 D6:3", "C6:4",
            "D5:0.25 D5:0.25 D5:0.25 R:0.25 Bb5:3", "G5:4", "C6:0.25 C6:0.25 C6:0.25 R:0.25 Eb6:3", "C#6:2 R:1 F#5:0.25 F#5:0.25 R:0.5"],
 "あふれる": ["Bb5:4", "A5:4", "F5:2 A5:2", "D6:4", "Eb6:4", "C6:4", "Bb5:2 D6:2", "F6:4", "Db6:4", "C6:2 R:1 F5:0.25 F5:0.25 R:0.5"],
 "すき": [T[0], T[1], T[2], T[3], T[4], "C6:0.75 Bb5:0.25 F5:0.5 R:0.5 Eb5:0.5 F5:0.5 R:1", "F5:0.25 F5:0.25 D6:3.5"],
}
for k_, L_ in M.items(): chk([x for x in L_ if x])

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1; m = M.get(n)
    if m and m[i]: mel(b, m[i], octave=n in ("すき！", "もう一度、まっすぐ", "会いに行く", "すき") and not (n == "会いに行く" and i < 8))
    if n == "鏡の前":                                                  # 伴奏なしでテーマを1回 → 左手の3・3・2がそっと入る
        if i >= 2: tres(b, chord=i >= 4)
        if i >= 6: arp8(b, 62, 80)
    elif n == "すき！":                                                # テーマ。前のめりの8分オクターブ、右手は短い和音
        drive(b); comp(b, ("x--x--x-..x-.x--", "..x-..x--x--x-..")[i % 2], 72)
        if last: gliss(b, True, 66, 90, 2.5)
    elif n == "オルゴール":                                            # 手の交差: 左手が右手を越えて高い鈴を打つ。右手は8分の分散和音
        bell(b, i); arp8(b, 60, 79, i % 2 == 1); PLB.bar(b, grid("x-------x-------", lambda j: lr(b) if j == 0 else lr(b) + 7))
    elif n == "言い方を考える":                                        # 短い句と、短く切った和音（3・3・2）
        tres(b); comp(b, "x..x..x.........", 70)
        if i in (4, 8): PX.bar(b, "R:3 D7:0.5 R:0.5")
    elif n == "止まる":                                                # 和音の響きだけ。遠くで鈴がひとつ
        comp(b, "x---------------", 66); hold(b); PX.bar(b, "R:2 F6:2")
    elif n == "甘く言うなら":                                          # テーマを高い所から下ろす。左手はゆったり分散和音
        PLB.bar(b, grid("x-------x-------", lambda j: lr(b) if j == 0 else lr(b) + 7)); arp8(b, 55, 72)
        comp(b, ("....x-----------", "x-------........")[i % 2], 68)
        if i in (3, 7): PX.bar(b, "R:2 Bb6:0.5 R:0.5 F6:0.5 R:0.5")
    elif n == "かっこよく言うなら":                                    # 低い所から跳ぶ。左手は前のめりの8分、右手は鋭い和音
        drive(b); comp(b, "x-.x-.x-....x-.x", 66)
        if last: gliss(b, True, 60, 88, 2.0)
    elif n == "顔から火が出る":                                        # 音の固まり（てのひら打ち）と、2小節ごとのグリッサンド
        drive(b); cluster(b, ("..x...x...x.x..x", "x..x..x...x..x..")[i % 2], 76)
        if i % 2 == 1: gliss(b, i % 4 == 1, 64, 93, 1.0)
        else: bell(b, i)
    elif n == "落ち着いて":                                            # のばす旋律。右手の和音もゆっくり
        tres(b, chord=False); comp(b, ("x-------x-------", "....x-------x---")[i % 2], 66)
    elif n == "言い訳を早口で":                                        # 早口（16分の同じ音）。左手は3・3・2
        tres(b); comp(b, "......x.......x.", 66)
    elif n == "頭の中が大さわぎ":                                      # ピアノのソロ: 3つ割りの分散和音（4拍子とずれていく）
        triplets(b, i % 2 == 1); PLB.bar(b, grid("x-----x-----x---", lambda j: lr(b) + (0, 7, 12)[j // 6]))
        if i % 4 == 3: cluster(b, "x...x...x.x.x.x.", 78)
    elif n == "もう一度、まっすぐ":                                    # 低い所から跳ぶテーマ。両手のオクターブ、左手は前のめり
        drive(b); comp(b, ("..x-..x-..x-.x--", "x-.x-.x-..x-..x-")[i % 2], 70)
        if i in (3, 7): gliss(b, False, 66, 90, 2.0)
    elif n == "心臓が勝手に":                                          # 左手のソロ: ストライド。右手はたまに短い和音と、テーマのかけら
        stride(b); comp(b, ("......x.....x...", "...x.......x....")[i % 2], 74)
        if last: gliss(b, True, 62, 86, 2.5)
    elif n == "深呼吸":
        hold(b); arp8(b, 62, 80, i % 2 == 1)
    elif n == "下書き":                                                # 3小節の句の早口（文字を打つ感じ）。左手は3・3・2、時々消す（休む）
        tres(b, chord=i % 3 != 2); comp(b, "x.........x.....", 68)
    elif n == "会いに行く":                                            # 同じ音の連打から跳ぶ。左手は8分 → 後半はオクターブのトレモロでだんだん大きく
        if i < 8: drive(b); comp(b, "..x-..x-..x-..x-", 70)
        else: trem(b); comp(b, "x-x-x-x-x-x-x-x-", 70 + (i - 8) // 2)
        if i == 15: gliss(b, True, 62, 92, 1.0)
    elif n == "目の前に":                                              # 3小節の句。左手は長い音、右手は鈴
        hold(b); comp(b, "x---------------", 66)
        if i % 3 == 2: bell(b, i)
    elif n == "声がふるえる":                                          # ふるえる同じ音から跳ぶ。静か。最後に半音上がる準備
        PLB.bar(b, grid("x---------------", lambda _: lr(b))); arp8(b, 58, 74, i % 2 == 1)
        if last: gliss(b, True, 63, 90, 2.0)
    elif n == "あふれる":                                              # のばす旋律の下で、左手が早口。右手の和音は前のめり
        patter(b); drive(b); comp(b, "x-.x-.x-.x-.x-x-", 72)
        if i % 2 == 1: bell(b, i)
    elif n == "すき":                                                  # テーマを両手のオクターブで。最後の「き」の音で後奏なしに終わる
        if not last: drive(b); comp(b, ("x--x--x-..x-.x--", "..x-..x--x--x-..")[i % 2], 74); bell(b, i)
        else: comp(b, "....x-----------", 74); hold(b)
S.fade_out = 0
S.desc = ("仮: インスト。ピアノだけのキュートコア（180・変ロ長調→最後にロ長調・約4分10秒）。鏡の前で告白の練習をくり返す物語。"
          "「すき」のテーマ（16分2つ＋6度の跳躍）が、甘く・かっこよく・早口で・ふるえて、と言い方を変えて戻り、最後は両手のオクターブで言って後奏なしに終わる。"
          "手の交差・音の固まり・グリッサンド・3つ割り・ストライドなど場面ごとに弾き方を変えた。形はくじ（種 3127）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
GAINS = {"鏡の前": 1.5, "オルゴール": 2.0, "止まる": 2.0, "顔から火が出る": 2.5, "落ち着いて": 2.0, "言い訳を早口で": -0.5, "心臓が勝手に": 3.0, "深呼吸": 1.5, "目の前に": 1.0, "声がふるえる": 1.5}
if VER == "ep": GAINS.update({"止まる": 9.5, "オルゴール": 4.0})          # 電子ピアノは音の消えが速く、止まる所が −22 LUFS まで落ちたため（v2）
post(sys.argv[1], S, False, "clear", gains=GAINS, swing=0.0, feel="pushed", human=0.36)
