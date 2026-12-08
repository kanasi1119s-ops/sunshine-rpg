# GB01「凍った湖の二人（仮）」— 2026-12-08 人間「ギターのアルペジオとベースだけで完結する曲をください」。インスト（15曲のシリーズとは別）。
# 楽器は2つだけ: ギター（クリーン・コーラスなし。FSBS のクリーンの録音。はじめは Karoryfer の hofner）を左右2本、指弾きの5弦ベース（Black And Blue Basses の録音 bnb。はじめは Karoryfer のジャズベース）。
#   Lギター＝低い開放弦の形のアルペジオ（gtr2_lib の Strummer.arp: 弾いた弦は次に弾くまで鳴りつづける）。
#   Rギター＝まん中の弦の三和音のアルペジオ（同じく Strummer.arp）＋いちばん上の弦で旋律をつなぐ（フィンガースタイル）。
#   ベース＝ルートだけでなく、対旋律と、旋律そのもの（前ぶれ・役の入れかえ・終わり）も弾く。
# 物語: 凍った湖でスケートをする二人。ベース＝先に氷に出た人、ギター＝あとから来た人。ベースがひとりで最後のサビの旋律を先に滑ってみせる →
#   ギターが入ってそれぞれに滑る → だんだん速く → 並んで滑る → 役を入れかえる → 手をつないで回る（調を上げた別の和音のサビ）→ 片方が転んで止まる →
#   起き上がって二人で同じ旋律を滑る → 夕方、ギターが先に上がり、ベースがひとり芯の旋律を残して終わる。
# この曲だけの音: 二人＝ギターとベース。旋律の受けわたし・役の入れかえ・同じ旋律の重ね・転んで止まる2小節。
# 形: くじ（form_dice.py --skeleton 1208 270 88 --min-chorus 2）。始まり＝最後のサビの旋律を別の楽器で先に聞かせる（ベースで）。
#   引き直し: 終わり方「全員で1打して止まる」は10曲め（1130_1019b）と同じ → 「だんだん楽器が抜けて、1つだけ残る」（種 1210 の終わり方）。
#   旋律の芯（くじ）: 同じ2音をゆらしてから、5度上へ跳ぶ。崩し: 句の最後を次の句の頭に食いこませる／芯を1拍ずらして入る／6度以上の大きな跳び上がりでのばす。
# 単調にしないため: アルペジオの型を場面で変える（8分・16分・まばら・交互）、音の高さの場所を動かす、休み、調を1度上げる（ニ長調 → ホ長調 → ニ長調）。
from kp10_lib import *
import gtr2_lib as G2
from vp25_lib import rock_gtr_spec
import os as _os, sys as _sys
VOCAL = False

S = Song("99", "gb-01", "凍った湖の二人（仮）", "Two on the Frozen Lake", 88, 4, "D", "major", "ギターのアルペジオとベースのデュオ（インスト）")
S.kit = "naked"; # v3: v2（6.97）はギターが hofner・ベースが growly。サビだけでくらべて（ギター hofner 6.85・gretsch 6.87・fsbs-clean 7.36／ベース growly 7.36・finger 7.73・bnb 7.77・jpop 7.77）
#   → ギター fsbs-clean、ベース bnb（5弦の指弾き）
# v5（人間「ギター参考の39だけで」）: ギターは見本の39番だけ（instrument guitar・amp crystal・コーラスなし・--guitar を書かない標準の音・diGuitar は書かない）。
#   旋律のギターもジャズギターの音色をやめて39番に。ギターとベースの大きさの差は v4 と同じになるよう balance_check.py で合わせる
S.flags = "--bass bnb " + S.flags + " --space hall --space-wet 0.14"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}
def chk(name, bars):
    for k, s in enumerate(bars):
        t = sum(float(x.split(":")[1].rstrip("!")) for x in s.split())
        assert abs(t - 4) < 1e-6, (name, k, t, s)
    return bars

DM7, GM7, BM, A, AS, GM6, EM, FSM, BB, D = "Dmaj7", "Gmaj7", "Bm7", "A", "Asus4", "Gm6", "Em7", "F#m7", "Bbmaj7", "D"
CH = [GM7, A, FSM, BM, GM7, A, DM7, DM7]
SCN = [("前ぶれ", "verse", [GM7, A, FSM, BM]),          # v9: 前奏の大きさ合わせ（ベースひとりの音を1秒ごとに上げ下げしていた）をかけないため、場面の種類を verse に
       ("A1", "verse", [DM7, GM7, DM7, GM7, BM, A, GM7, GM6, DM7, EM, FSM, AS]),
       ("新しい歌", "verse", [BM, GM7, D, A, BM, GM7, EM, AS]),
       ("だんだん速く", "pre", [GM7, A, BM, D, GM7, A, BB, AS]),
       ("サビ1", "chorus", CH),
       ("入れかえ", "verse", [EM, FSM, GM7, A, EM, FSM, BB, AS]),
       ("静か", "break", [DM7, GM7, DM7, GM7, EM, AS]),
       ("サビ2", "chorus", CH[:7] + [D]),
       ("B", "pre", [BM, FSM, GM7, D, BM, FSM, GM6, AS]),
       ("手をつないで回る", "chorus", ["Amaj7", "B", "G#m7", "C#m7", "Amaj7", "B", "Emaj7", "Emaj7"]),
       ("転ぶ", "bridge", [BB, AS]),
       ("二人で", "verse", [DM7, GM7, DM7, GM7, BM, A, GM7, GM6, DM7, EM, FSM, GM7, BM, A, GM7, AS]),
       ("夕方", "outro", [DM7, GM7, DM7, GM6, DM7, DM7])]
for n, k, chs in SCN: S.scene(n, len(chs), k, chs)
S.plain_scenes = tuple(n for n, *_ in SCN)
LY = Lyrics(S)
c0 = lambda b: S.chords[b].split("|")[0]

# ================= 旋律 =================
# サビ（2小節の句）: 芯＝F#・E をゆらして B へ（5度上）。7小節めは D5 → B5 と6度跳び上がってのばす
MCH = chk("サビ1", ["R:0.5 F#5:0.5 E5:0.5 F#5:0.5 E5:0.5 B5:1.5!", "A5:1 G5:0.5 F#5:0.5 E5:2",
                    "R:0.5 E5:0.5 C#5:0.5 E5:0.5 C#5:0.5 A5:1.5!", "F#5:1 E5:0.5 D5:0.5 B4:2",
                    "R:0.5 F#5:0.5 E5:0.5 F#5:0.5 E5:0.5 B5:1.5!", "C#6:1 B5:0.5 A5:0.5 E5:2", "R:1 D5:1 B5:2!", "A5:4"])
# サビ2（3小節の句 → 3小節の句 → 2小節）: 芯を1拍ずらして入る。句の最後の音を、次の句の頭に食いこませる
MCH2 = chk("サビ2", ["R:1 F#5:0.5 E5:0.5 F#5:0.5 E5:0.5 B5:1", "B5:1 A5:1 G5:0.5 F#5:0.5 E5:1", "C#5:2 R:0.5 E5:0.5 C#5:0.5 E5:0.5",
                     "D5:2 F#5:1 B5:1!", "G5:1 F#5:1 E5:1 F#5:0.5 E5:0.5", "A5:2 R:2",
                     "R:0.5 F#5:0.5 E5:0.5 F#5:0.5 E5:0.5 D6:1.5!", "D6:2 R:2"])
# 手をつないで回る（ホ長調・1小節の短い句をたたみかける）
MCH3 = chk("手をつないで回る", ["R:0.5 G#5:0.5 F#5:0.5 G#5:0.5 C#6:1! R:1", "R:0.5 F#5:0.5 D#5:0.5 F#5:0.5 B5:1! R:1",
                                "R:0.5 D#5:0.5 B4:0.5 D#5:0.5 G#5:1! R:1", "R:0.5 E5:0.5 C#5:0.5 E5:0.5 G#5:1! R:1",
                                "R:0.5 G#5:0.5 F#5:0.5 G#5:0.5 C#6:1! E6:1", "D#6:1 C#6:0.5 B5:0.5 F#5:2", "R:0.5 G#5:0.5 F#5:0.5 G#5:0.5 B5:2", "B5:4"])
# A（休みから入って最後をのばす）: 低めで、芯を A・F# のゆれで
# v2: v1 は旋律のリズムが前の曲（鍵盤ジャンクション 68.7%）と似ていた（「1拍休んで8分4つ → 4分」「全音符」）→ 16分と付点でゆらし、のばす音の終わりを動かす
MA = chk("A1", ["R:1.5 A4:0.25 F#4:0.25 A4:0.5 F#4:0.75 C#5:0.75", "B4:2.5 A4:0.5 B4:1", "R:1.5 A4:0.25 F#4:0.25 A4:0.5 F#4:0.75 E5:0.75", "D5:3 R:1",
                "R:1.5 B4:0.25 A4:0.25 B4:0.5 A4:0.75 F#5:0.75", "E5:2.5 D5:0.5 E5:1", "R:1.5 D5:0.25 B4:0.25 D5:0.5 B4:0.75 F#5:0.75", "E5:1.5 D5:2.5",
                "R:1.5 A4:0.25 F#4:0.25 A4:0.5 F#4:0.75 C#5:0.75", "B4:1.5 G4:2.5", "R:1.5 C#5:0.25 A4:0.25 C#5:0.5 A4:0.75 E5:0.75", "D5:3 R:1"])
MA2 = MA[:11] + chk("二人で", ["B4:1.5 D5:2.5", "R:1.5 B4:0.25 A4:0.25 B4:0.5 A4:0.75 F#5:0.75", "E5:2.5 D5:0.5 E5:1", "R:1.5 D5:0.25 B4:0.25 D5:0.5 B4:0.75 G5:0.75", "E5:1.5 D5:2.5"])
# 新しい歌（同じ音を連打してから跳ぶ）
MN1 = chk("新しい歌", ["R:0.5 D5:0.5 D5:0.5 D5:0.5 B5:1.5! A5:0.5", "F#5:2 R:2", "R:0.5 A4:0.5 A4:0.5 A4:0.5 F#5:1.5! E5:0.5", "E5:2 R:2",
                       "R:0.5 D5:0.5 D5:0.5 D5:0.5 D6:1.5! B5:0.5", "B5:1 A5:1 F#5:2", "R:0.5 B4:0.5 B4:0.5 B4:0.5 G5:1.5! F#5:0.5", "E5:2 D5:2"])
# だんだん速く: まばらに上がっていく
MU = chk("だんだん速く", ["R:2 B4:1 D5:1", "E5:2 C#5:1 E5:1", "F#5:2 D5:1 F#5:1", "A5:4", "R:2 B5:1 A5:1", "C#6:2 B5:1 A5:1", "D6:2 A5:2", "A5:4"])
# 入れかえ（ベースが旋律・高い音から下りてくる）
MBS = chk("入れかえ", ["B3:1! A3:0.5 G3:0.5 E3:1 D3:1", "C#4:1! B3:0.5 A3:0.5 F#3:2", "D4:1! C#4:0.5 B3:0.5 F#3:1 D3:1", "E3:2 A2:2",
                       "D4:1! B3:0.5 A3:0.5 G3:1 E3:1", "E4:1! C#4:0.5 A3:0.5 F#3:2", "F4:1! D4:0.5 A#3:0.5 F3:1 D3:1", "A2:4"])
MQ = chk("静か", ["R:2 F#5:0.5 E5:0.5 F#5:1", "R:2 B5:1 A5:1", "R:2 F#5:0.5 E5:0.5 A5:1", "R:2 D6:1 B5:1", "R:2 G5:0.5 F#5:0.5 E5:1", "D5:4"])
MB = chk("B", ["R:0.5 F#5:0.5 E5:0.5 F#5:0.5 E5:1 D5:1", "C#5:2 A4:2", "R:0.5 G5:0.5 F#5:0.5 G5:0.5 F#5:1 D5:1", "D5:4",
               "R:0.5 F#5:0.5 E5:0.5 F#5:0.5 B5:2!", "A5:1 E5:1 C#5:2", "R:0.5 G5:0.5 E5:0.5 D5:0.5 A#4:1 D5:1", "E5:2 D5:2"])
ME = chk("夕方", ["D6:1 C#6:0.5 B5:0.5 A5:2", "B5:1 A5:0.5 F#5:0.5 D5:2", "A5:1 F#5:0.5 E5:0.5 C#5:2", "D5:2 R:2"])

# ================= 楽器 =================
# v7（人間「光の川とかギターサウンドめちゃくちゃ良かったのに。アルペジオ自体も酷かったね」→ よかった所は「クリーンのギター」と「全体の重なり方」）:
#   音: 光の川（bs_02_yoru_vo.py）と同じ作り。--guitar を書かない39番の音・クリーン（crystal・コーラスなし・sustain 1.8・release 0.5・HP110）＋
#       アコギ（crystal・bright -0.4・HP90・LP7000）＋ 左右のうすい歪み（overdrive）。重ね方も光の川のように、クリーンがまん中寄りの右・アコギが左・歪みが左右の外。
#   弾き方を一から作り直した（v6 までの悪い所: 「0-1-2-3-4-3-2-1」のように下から上・上から下をなぞるだけ／左右とも同じ8分のマス／強弱がない／飾りがない）。
#   調べたこと（2026-12-08）:
#     ・指の受け持ち: 親指＝6・5・4弦、人差し指＝3弦、中指＝2弦、薬指＝1弦。基本の1回しは「親指 → 薬指 → 中指 → 人差し指」（下から上へ順にではない）
#     ・トラヴィス: 親指が拍の頭で低い2本を交互に、ほかの指は拍の裏で高い弦（シンコペーション）。親指＋指の同時（ピンチ）を強く。ピンチの位置をずらすと新しいノリになる
#     ・開放弦を鳴らしたままにして響きを重ねる／全部の弦を弾かず選ぶ／sus2・sus4 から3度へハンマリングで飾る／弦の音が次の音で消えないように
#   型の書き方（16分のマス）: P＝親指（根音の弦）・Q＝親指（となりの低い弦）・i＝3弦・m＝2弦・a＝1弦。2文字で同時（ピンチ）。大文字は強く、- は鳴らしたまま、. は止める
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.25, "humanPitch": 0, "sustain": 1.8, "release": 0.5, "fx": [HP(110)]}
AGS = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.4, "bright": -0.4, "reverb": 0.16, "fx": [HP(90), LP(7000)]}
ODS = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k not in ("guitarTone", "fx")}, "amp": "overdrive", "chorus": 0, "sustain": 3.0, "release": 0.9, "fx": [HP(150)]}
GC = [S.track(f"Rギター（クリーン・指弾きのアルペジオ）{i + 1}弦め", "guitar", **CSP(0.12, 0.3)) for i in range(6)]
GA = [S.track(f"Lギター（アコギ・指弾きのアルペジオ）{i + 1}弦め", "guitar", **AGS(0.13, -0.3)) for i in range(6)]
GOL = [S.track(f"Lギター（うすい歪み・ゆっくりのアルペジオ）{i + 1}弦め", "distGuitar", **ODS(0.06, -0.65)) for i in range(6)]
GOR = [S.track(f"Rギター（うすい歪み・ゆっくりのアルペジオ）{i + 1}弦め", "distGuitar", **ODS(0.057, 0.65)) for i in range(6)]
SC, SA, SOL, SOR = G2.Strummer(GC, S, 1208), G2.Strummer(GA, S, 1209), G2.Strummer(GOL, S, 1210), G2.Strummer(GOR, S, 1211)
for _st in (SC, SA, SOL, SOR): _st.gap = 0.0
ALLST = (SC, SA, SOL, SOR)
TOP = S.track("Rギター（クリーン・いちばん上の弦の旋律）", "guitar", mono=False, **CSP(0.14, 0.15))   # v10: 弱く弾くぶん、少し大きく
BASS = S.track("指弾きのベース（5弦）", "bass", volume=0.24, pan=0, fx=[{"type": "eq", "low": 1.5, "mid": 1.0, "midHz": 800, "high": -1.5}, LP(3200),
                                                                         {"type": "compressor", "threshold": -18, "ratio": 2.5, "attack": 0.012, "release": 0.18}])

def pick(st, b, pat, shape, emb=None, vel=1.0):
    """指弾き: pat は16分のマス16個（空白で区切ってもよい）。各マスは P Q i m a（大文字は強く）の組み合わせ・- ・ .
    emb＝(マス, 'sus2'|'sus4')。その弦を sus の音で弾いて、次のマスで3度へハンマリング（弾き直さない）"""
    toks = pat.split() if " " in pat else list(pat); assert len(toks) == 16, (pat, len(toks))
    S_ = st.S; t0 = S_.bar_beat(b); spb = 60.0 / S_.bpm
    if st.last is not None and st.last != b - 1:
        for s in list(st.ring): st._stop(s, S_.bar_beat(st.last + 1))
    st.last = b; p = dict(shape); strs = sorted(p)
    for s in list(st.ring):
        if s not in p or p[s] != st.ring[s][1]: st._stop(s, t0 - 0.03)
    def where(c):
        c = c.lower()
        if c == "p": return strs[0]
        if c == "q": return strs[1] if len(strs) > 1 else strs[0]
        want = {"i": 3, "m": 4, "a": 5}[c]
        return want if want in p else strs[min(len(strs) - 1, {"i": -3, "m": -2, "a": -1}[c] + len(strs))]
    third = None; minor = False; ham = None
    if emb:
        q = c0(b); minor = "m" in q.replace("maj", ""); root = shape[0][1] % 12; t3 = (root + (3 if minor else 4)) % 12
        third = next((s for s in strs if p[s] % 12 == t3 and s >= 2), None)
    for k, tok in enumerate(toks):
        t = t0 + k * 0.25
        if tok == "-": continue
        if tok == ".":
            for s in list(st.ring): st._stop(s, t)
            continue
        pinch = len(tok) > 1
        for c in tok:
            s = where(c); m = p[s]
            if emb and third is not None and s == third and k >= emb[0] and ham is None:   # emb のマスから先で3度の弦を弾く所を sus2（2度）か sus4（4度）にして、次のマスで3度へ
                m = p[s] - (1 if minor else 2) if emb[1] == "sus2" else p[s] + (2 if minor else 1); ham = k + 1
            base = 84 if c in "PQ" else (90 if c.isupper() else 66)
            v = (base + (8 if pinch else 0) + (6 if k % 4 == 0 else 0) + st.rng.uniform(-6, 6)) * vel * st.bright
            tt = t + st.rng.uniform(-0.006, 0.008) / spb + (0.012 if pinch and c in "imaIMA" else 0)
            st._stop(s, tt - 0.005); st.ring[s] = (max(t0, tt), m, int(max(30, min(118, v))))
        if ham is not None and k + 1 == ham and third in st.ring and ham < 16:
            st.hammer(b, ham, sorted(st.ring).index(third), p[third]); ham = 99

def hi_shape(b):
    """うすい歪みのギター用: まん中〜高い弦の三和音（光の川の左右のギターのように、低い所は弾かない）"""
    return G2.triad(c0(b), None, 62, 69)
def transpose(s, k):
    if not k: return s
    out = []
    for t in s.split():
        n, v = t.split(":", 1)
        out.append(t if n == "R" else f"{N(midi(n) + k)}:{v}")
    return " ".join(out)
def top(b, s, k=0):
    """旋律の弦: 指で弾く強さ（強すぎると弾いた頭が「パチッ」と鳴った。v10）。強くする音（!）だけ少し強く"""
    v = int(_os.environ.get("TV_", "66"))
    TOP.bar(b, " ".join(t if t.startswith("R") else (t.rstrip("!") + f"%{v + 10}" if t.endswith("!") else t + f"%{v}") for t in transpose(s, k).split()))
op = lambda b: G2.open_shape(c0(b))
# 型（16分）。同じ型を続けない。場面ごとに「どの指がどこで鳴るか」を変える
FOLK = "P - a - m - i - Q - a - m - i -"            # 4本指の基本（親指 → 薬指 → 中指 → 人差し指）
FOLK2 = "P - a - m - a - Q - i - m - i -"
TRAV = "Pa - Q m P - Qi - P m Q - Pa - Q i"          # トラヴィス（親指は拍に、指は裏で。最初と4拍めの裏にピンチ）
TRAV_SH = "P - Qa - P m Q - P i Qm - P - Q a"        # ピンチを8分ずらしたトラヴィス（拍の裏で強く）
BAL16 = "P i m a m i Q i m a m i P i m i"           # バラードの16分
CIRC = "P i m a i m a i m a i m Q i m a"            # 3音ずつ回る（4拍の中に 3+3+3+3+4 のずれ）
SPARSE = "Pa - - - - - m - - - i - - - - -"
LOWONLY = "P - - - Q - - i P - - - Q - m -"
PINCH2 = "Pm - - - - - - - Qi - - - - - - -"
HIONLY = "- - a - - - m - - - i - - - m -"
SLOWOD = "i - - - m - - - a - - - m - - -"            # うすい歪み: 4分で高い3本をゆっくり
ONCE = "a - m - i - Q - P - - - - - - -"            # 転ぶ: 上から下へ1回だけ

def tone(ch, deg):
    q = ch.split("|")[0]; minor = "m" in q.replace("maj", "")
    third = 3 if minor else (5 if "sus4" in q else 4); fifth = 7
    sev = 11 if "maj7" in q else (10 if "7" in q else 9)
    return {"1": 0, "2": 2, "3": third, "5": fifth, "6": 9, "7": sev, "8": 12}[deg]
BP = {"hold": [(0, 8, "1"), (8, 4, "5"), (12, 4, "8")],
      "walk": [(0, 4, "1"), (4, 4, "3"), (8, 4, "5"), (12, 4, "a")],                           # a＝次の和音の根音へ半音で寄る
      "count": [(0, 3, "1"), (3, 1, "5"), (4, 2, "8"), (6, 2, "7"), (8, 3, "5"), (11, 1, "3"), (12, 4, "6")],     # 対旋律
      "push": [(0, 2, "1"), (2, 2, "1"), (4, 2, "8"), (6, 2, "5"), (8, 2, "1"), (10, 2, "3"), (12, 2, "5"), (14, 2, "8")],
      "root": [(0, 16, "1")], "half": [(0, 8, "1"), (8, 8, "5")]}
def bass(b, kind, lo=33):
    ch = c0(b); r = low_root(ch, lo); out = []; pos = 0
    nxt = low_root(c0(b + 1), lo) if b + 1 < S.nb else r
    for st, L, dg in BP[kind]:
        if st > pos: out.append(f"R:{(st - pos) / 4:g}")
        m = (nxt - 1 if nxt > r else nxt + 1) if dg == "a" else r + tone(ch, dg)
        out.append(f"{N(m)}:{L / 4:g}"); pos = st + L
    if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
    BASS.bar(b, " ".join(out))

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "前ぶれ":                                         # ベースがひとりで、最後のサビの旋律を2オクターブ下で先に弾いてみせる
        BASS.bar(b, " ".join(t if t.startswith("R") else t.rstrip("!") + "%84" for t in transpose(MCH[i], -24).split()))   # v8: ひとりのベースは少し弱く（仕上げの天井が頭で押し下げていた）
    elif n == "A1":                                           # クリーンが4本指の基本で入る（最初の4小節は親指と1本だけ）。5小節めからアコギがまばらなピンチで重なる
        top(b, MA[i]); bass(b, "hold")
        pick(SC, b, LOWONLY if i < 4 else (FOLK if i % 2 == 0 else FOLK2), op(b), emb=(4, "sus2") if i % 4 == 2 else None, vel=0.9)
        if i >= 4: pick(SA, b, SPARSE if i % 2 == 0 else PINCH2, op(b), vel=0.85)
    elif n == "新しい歌":                                     # 新しい歌: クリーンはトラヴィス、アコギは高い弦だけ（裏で）。ベースは歩く
        top(b, MN1[i]); bass(b, "walk")
        pick(SC, b, TRAV, op(b), emb=(8, "sus4") if i % 4 == 1 else None); pick(SA, b, HIONLY, op(b), vel=0.8)
    elif n == "だんだん速く":                                  # だんだん速く: クリーンは基本 → バラードの16分、アコギは8分ずらしのトラヴィスで押す。ベースは8分へ
        top(b, MU[i]); bass(b, "walk" if i < 4 else "push")
        pick(SC, b, FOLK if i < 4 else BAL16, op(b), vel=0.9 + 0.03 * i)
        pick(SA, b, SPARSE if i < 4 else TRAV_SH, op(b), vel=0.85 + 0.03 * i)
        if i >= 6: pick(SOL, b, SLOWOD, hi_shape(b), vel=0.8)
    elif kd == "chorus" and n != "手をつないで回る":           # 並んで滑るサビ: クリーンはバラードの16分（sus の飾り）、アコギはトラヴィス、左右のうすい歪みが4分でゆっくり
        top(b, (MCH if n == "サビ1" else MCH2)[i]); bass(b, "count" if i % 2 == 0 else "push")
        pick(SC, b, BAL16, op(b), emb=(2, "sus2") if i % 2 == 0 else None); pick(SA, b, TRAV if i % 2 == 0 else TRAV_SH, op(b))
        pick(SOL, b, SLOWOD, hi_shape(b)); pick(SOR, b, "- - - - i - - - m - - - a - - -", hi_shape(b))
    elif n == "手をつないで回る":                              # 調を上げて回る: クリーンは3音ずつ回る型（4拍とずれて回って聞こえる）、アコギはピンチを拍の裏に。歪みも4分で
        top(b, MCH3[i]); bass(b, "push" if i % 2 == 0 else "count", 35)
        pick(SC, b, CIRC, op(b)); pick(SA, b, TRAV_SH, op(b)); pick(SOL, b, SLOWOD, hi_shape(b)); pick(SOR, b, "- - - - i - - - m - - - a - - -", hi_shape(b))
    elif n == "入れかえ":                                     # 役の入れかえ: ベースが旋律。ギターは低い所の親指と、たまの1本だけ（アコギは休み）
        BASS.bar(b, MBS[i]); pick(SC, b, LOWONLY, op(b), vel=0.85)
        if i % 4 == 3: pick(SA, b, SPARSE, op(b), vel=0.75)
    elif n == "静か":                                         # 静か: 音の種類を減らす（クリーンの高い弦だけと、旋律。ベースはのばすだけ）
        top(b, MQ[i]); pick(SC, b, HIONLY if i < 4 else FOLK2, op(b), vel=0.85)
        BASS.bar(b, f"{N(low_root(c0(b), 33))}:2%80 {N(low_root(c0(b), 33) + 7)}:2%72")              # v8: 全音符の頭が強すぎた → 2分で弱く
    elif n == "B":                                            # B: クリーンは4本指、アコギはトラヴィス（前半）→ ピンチだけ（後半）
        top(b, MB[i]); bass(b, "half" if i < 4 else "walk")
        pick(SC, b, FOLK2 if i < 4 else BAL16, op(b), emb=(4, "sus4") if i == 2 else None); pick(SA, b, TRAV if i < 4 else PINCH2, op(b), vel=0.85)
    elif n == "転ぶ":                                         # 転ぶ: クリーンが上から下へ1回だけ、あとは止まる。ベースは2小節めに A をそっと
        if i == 0: pick(SC, b, ONCE, op(b), vel=0.8)
        else: BASS.bar(b, f"{N(low_root(AS, 33))}:4"); pick(SC, b, ". - - - - - - - - - - - - - - -", op(b))
    elif n == "二人で":                                       # 起き上がって二人で: 前半はクリーンの基本＋アコギのまばら、8小節めから旋律をベースと重ね、全部のギターで
        top(b, MA2[i])
        if i < 8:
            bass(b, "hold" if i % 2 == 0 else "walk"); pick(SC, b, FOLK if i % 2 == 0 else TRAV, op(b)); pick(SA, b, SPARSE, op(b), vel=0.8)
        else:
            BASS.bar(b, " ".join(t if t.startswith("R") else t.rstrip("!") + "%82" for t in transpose(MA2[i], -24).split()))
            pick(SC, b, BAL16, op(b)); pick(SA, b, TRAV_SH if i % 2 else TRAV, op(b)); pick(SOL, b, SLOWOD, hi_shape(b), vel=0.85)
    elif n == "夕方":                                         # 夕方: ギターが先に上がる（4小節で終わり）、ベースがひとり芯の旋律を残す
        if i < 4: top(b, ME[i]); pick(SC, b, (FOLK2, SPARSE, SPARSE, "P - - - - - - - a - - - - - - -")[i], op(b), vel=0.85 - 0.05 * i); bass(b, "root")
        elif i == 4: BASS.bar(b, "R:0.5 F#3:0.5 E3:0.5 F#3:0.5 E3:0.5 B3:1.5!")
        else: BASS.bar(b, "D3:4")
for st in ALLST:                                                                                 # 最後に弾いた小節の終わりで止める
    for s_ in list(st.ring): st._stop(s_, S.bar_beat(min(S.nb, (st.last or 0) + 1)) - 0.01)
S.fade_out = 0
S.desc = ("仮: インスト。ギターのアルペジオ（左右2本）と指弾きのベースだけのデュオ（88・ニ長調・途中でホ長調）。"
          "凍った湖でスケートをする二人（ベースとギター）。ベースがひとりで最後のサビの旋律を先に滑ってみせて始まり、"
          "役を入れかえ、手をつないで回り（調を上げる）、片方が転んで止まり、最後は二人で同じ旋律を滑る。ギターが先に上がり、ベースが芯の旋律を残して終わる。形はくじ（種 1208）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save
js = load(_sys.argv[1])
for st in ALLST: st.velocity(js)                                                              # 弦ごとの音の強さ（仕上げの前に）
save(_sys.argv[1], js)
post(_sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="laidback", human=0.35)
from vt3x_lib import scene_gain
scene_gain(_sys.argv[1], S, {"サビ1": 1.3, "サビ2": 1.32, "手をつないで回る": 1.38})          # v3: サビが A と同じ大きさ（+0.1dB）だった
scene_gain(_sys.argv[1], S, {"前ぶれ": 1.5, "静か": 1.45})          # v6: 39番にしたら、ベースだけの前ぶれと静かな場面を仕上げが持ち上げて下ろす段差が出た → パートの音量で大きく
js = load(_sys.argv[1])
MIXDB = {}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "popLeadClear"]
save(_sys.argv[1], js)
