#!/usr/bin/env python3
# 参考の録音7（2026-12-26 人間「これ分析して音源つくって。」）から作った音を、まとめて鳴らす試し弾き（26小節・約38秒）。
#   旋律・和音・リズムは、この試しのために書いた自作（参考の曲の旋律・進行は写していない。テンポも調もちがう）。
#   鳴らす音: ① 前奏のギター ringing-arp ② 左右のギター running-wall ③ のびるリード singing-sustain ④ ベース jpop ⑤ ドラム crocell-warm
#   2026-12-26 人間「新しい音もうちょっと精度あげようか」で、5つとも直した（前奏は4分音符で1本・リードはシンセからギターへ・ベースは参考と同じ丸い指弾き・スネアを取りかえた）
# 使い方: python3 …/ref7_demo.py 出力.json → stems.mjs … --drums crocell-warm --bass jpop
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gtr2_lib as G2
from gtr2_lib import nm
BPM = 164; NB = 26
CH = ["Em9", "Cmaj7", "G", "D"] * 2 + ["Em", "Em", "C", "D", "G", "D", "C", "Dsus4"] + ["C", "D", "Bm", "Em", "Am", "D", "G", "B7"] + ["Em", "Em"]
class S: bpm = BPM; nb = NB; bar_beat = staticmethod(lambda b: b * 4.0)
class T:
    def __init__(self, role, inst, stem, **k): self.role, self.inst, self.stem, self.k, self.ev = role, inst, stem, k, []
def notes(ev, total=NB * 4):
    """[(拍, 長さ, 音:長さ…)] → 休符を入れた1行"""
    o, t = [], 0.0
    def rest(d):
        while d > 1e-4: x = min(4.0, d); o.append(f"R:{x:.4g}"); d -= x
    for s, L, tok in sorted(ev, key=lambda e: e[0]):
        s = max(s, t); n, rest_ = tok.split(":", 1); tail = rest_.lstrip("0123456789."); L = min(L, total - s)
        if L <= 0.02: continue
        if s > t + 1e-4: rest(s - t)
        o.append(f"{n}:{L:.4g}{tail}"); t = s + L
    rest(total - t); return " ".join(o)
rng = random.Random(326); P = []
# ② 左右の歪みギター: 左＝根音・5度・オクターブ・10度、右＝根音・5度・オクターブ（サビは三和音）。別々に弾いた2本
G = dict(powerChord=False, sustain=1.6, release=0.5, chorus=0, humanPitch=0, noScoop=True)
GL = [T(f"左の壁{i+1}弦め", "distGuitar", "wall", guitarTone="running-wall", double=False, volume=0.2, pan=-0.95, **G) for i in range(6)]
GR = [T(f"右の壁{i+1}弦め", "distGuitar", "wall", guitarTone="running-wall", double=False, ampCabIr="jd-greenback-4x12-02", volume=0.2, pan=0.95, **G) for i in range(6)]
L, R = G2.Strummer(GL, S, 7), G2.Strummer(GR, S, 8); prev = None
PL = ["D-d-D-d-D-d-D-d-", "D-d-d-D-d-d-D-d-", "D-d-D-d-d-D-d-d-", "D-d-d-D-d-D-D-D-"]; PR = ["D-d-d-D-d-d-D-d-", "D-d-D-d-D-d-d-D-", "D-d-d-D-d-d-D-d-", "D-d-D-D-d-D-D-D-"]
for b in range(8, 24):
    prev = G2.triad(CH[b], prev); lo = G2.low_shape(CH[b]); pw = G2.low_shape(CH[b], with_third=False)
    L.bar(b, PL[b % 4], lo if b >= 16 else pw, feel="down"); R.bar(b, PR[b % 4], prev if b >= 16 else pw, feel="down")
for st, sh in ((L, G2.low_shape("Em")), (R, G2.low_shape("Em", with_third=False))): st.bar(24, "D---------------", sh, feel="down"); st.bar(25, "----------------", sh, feel="down"); st.end(26)
# ① 前奏のギター: まん中の1本。4分音符で1音ずつ弾き、次の音に少しだけ重ねて切る（3本の弦に分ける）。2小節に1回、8分を入れて動かす
ARP = {"Em9": "E5 G4 D5 B4", "Cmaj7": "E5 G4 D5 C5", "G": "D5 G4 B4 A4", "D": "D5 F#4 A4 E5"}
A = [T(f"前奏のギター{i+1}", "distGuitar", "arp", guitarTone="ringing-arp", volume=0.2, pan=0.0, sustain=1.6, release=0.1, chorus=0, humanPitch=0, noScoop=True, powerChord=False) for i in range(3)]; NS = [0]
def pick(t, q, L, v): A[NS[0] % 3].ev.append((t, L, f"{q}:{L:.4g}%{v + rng.randint(-3, 3)}")); NS[0] += 1
def arp(b, ch, v=0, n=4):
    qs = ARP[ch].split()[:n]
    for j, q in enumerate(qs):
        if b % 2 and j == 2: pick(b * 4 + 2, q, 0.62, 98 + v); pick(b * 4 + 2.5, qs[1], 0.8, 90 + v)
        else: pick(b * 4 + j, q, 1.22, (104 if j == 0 else 96) + v)
for b in range(0, 8): arp(b, CH[b], 0 if b < 4 else -4)
arp(24, "Em9", -6); arp(25, "Em9", -10, 1)
# ③ のびるリード: 1本の歪みギター。長い音は、下から 0.1秒ほどで滑りこむ（//@0.3 ＝ 0.3拍で2半音下から）。旋律は自作
LD = T("のびるリード", "distGuitar", "lead", guitarTone="singing-sustain", volume=0.2, pan=0.0, sustain=2.0, release=0.25, chorus=0, humanPitch=0, noScoop=True, powerChord=False)
def lead(b, txt, v=100):
    t = b * 4.0
    for x in txt.split():
        n, q = x.split(":"); sl = q.endswith("/"); d = float(q.rstrip("/"))
        if n != "R": LD.ev.append((t, d * 0.985, f"{n}:{d*0.985:.4g}{'//@0.3' if sl else ''}%{v + rng.randint(-3, 3)}"))
        t += d
lead(4, "R:4 B4:4/ D5:4/ F#5:3/ E5:1", 92); lead(8, "B5:3/ G5:1 E5:4 E5:2 G5:2/ F#5:4 D5:3 E5:1 F#5:4/ G5:2 E5:2 A5:3/ D5:1", 100)
lead(16, "G5:3/ E5:1 F#5:2 A5:2/ F#5:3 D5:1 G5:2.5/ F#5:0.5 E5:1 E5:2 A5:1.5/ G5:0.5 F#5:3 E5:0.5 F#5:0.5 G5:2 D5:2 D#5:2 F#5:2/", 106); lead(24, "E5:7", 100)
# ④ ベース: 指弾き。8分の根音に、和音の間をつなぐ音
# 参考のベースは、ほとんど 60〜160Hz だけの丸い指弾き。音源 jpop がもともと近く（倍音の並びのずれ 4.0dB。bnb-loud は 6.5dB）、300Hz と 700Hz を引くだけで合う
BASS_EQ = [{"type": "filter", "kind": "highpass", "freq": 38, "q": 0.7}, {"type": "eq", "low": -4, "mid": -6, "midHz": 300, "high": 0}, {"type": "eq", "low": 0, "mid": -7, "midHz": 700, "high": 0}]
BS = T("ベース（指弾き）", "bass", "bass", volume=0.33, pan=0, amp="direct", fx=BASS_EQ)
RT = {"Em9": "E2", "Em": "E2", "Cmaj7": "C2", "C": "C2", "G": "G2", "D": "D2", "Dsus4": "D2", "Bm": "B1", "Am": "A1", "B7": "B1"}; WALK = {("Em", "C"): "D2", ("C", "D"): "C#2", ("D", "G"): "F#2", ("G", "D"): "E2", ("D", "C"): "C#2", ("Dsus4", "C"): "C#2", ("D", "Bm"): "C#2", ("Bm", "Em"): "D2", ("Em", "Am"): "B1", ("Am", "D"): "C2", ("G", "B7"): "A1", ("B7", "Em"): "D#2"}
for b in range(4, 8): BS.ev.append((b * 4, 3.9, f"{RT[CH[b]]}:3.9%96"))
for b in range(8, 24):
    r = RT[CH[b]]; nx = CH[b + 1]
    for j in range(8):
        q = WALK.get((CH[b], nx), r) if j == 7 else r; o = j in (3, 6) and b >= 16
        n = q if not o else q[:-1] + str(int(q[-1]) + 1); BS.ev.append((b * 4 + j * 0.5, 0.46, f"{n}:0.46%{(108 if j in (0, 3, 6) else 94) + rng.randint(-4, 4)}"))
BS.ev.append((96, 7.0, "E2:7%104"))
# ⑤ ドラム（1小節16マス）
KK = {8: "X..x..X.X..x..X.", 9: "X..x..X...X.X...", 10: "X..x..X.X..x..X.", 11: "X..x..X.X.X...x.", 16: "X.X...X.X.X...X.", 17: "X.X...X...X.X...", 18: "X.X...X.X.X...X.", 19: "X.X...X.X...X.X."}
D = {k: ["." * 16] * NB for k in ("kick", "snare", "hihat", "crash", "ride", "tom")}
for b in range(8, 24):
    c = b >= 16; D["kick"][b] = KK[(16 if c else 8) + b % 4]; D["snare"][b] = ("....X..o....X..o", "....X..o....X...", "....X..o.o..X..o", "....X.......X.oo")[b % 4]
    if c: D["ride"][b] = "X.x.X.x.X.x.X.x."
    else: D["hihat"][b] = "O.x.O.x.O.x.O.x."      # 参考は、7kHz から上がほとんど途切れない（シンバルが鳴りっぱなし）。表の拍で少し開く
    if b % 4 == 0: D["crash"][b] = "X..............."
D["kick"][4] = D["kick"][5] = "X.......X......."; D["kick"][6] = "X...X...X...X..."; D["kick"][7] = "X.X.X.X.X......."; D["snare"][7] = "........x.x.XxXX"; D["hihat"][6] = "x...x...x...x..."
D["kick"][15] = "X..x..X.X......."; D["snare"][15] = "....X..o..x.XxXX"; D["snare"][23] = "....X..x.xX.XxXX"; D["ride"][23] = "X.x.X.x........."; D["crash"][24] = "X..............."; D["kick"][24] = "X..............."
for t in GL + GR + A + [LD, BS]: P.append((t, notes(t.ev)))
parts = [dict(role=t.role, instrument=t.inst, stem=t.stem, notes=n, noRestrike=True, humanTiming=0, **t.k) for t, n in P if any(not x.startswith("R") for x in n.split())]
js = dict(title="参考7の音の試し弾き", bpm=BPM, beats=4, bars=NB, key="E", scale="minor", barsPerChord=1, repeats=1, chords=" ".join(CH), autoAccompaniment=False, diGuitar="emily", mixRules=2, parts=parts)
L.velocity(js); R.velocity(js)
VOL = dict(kick=0.135, snare=0.12, hihat=0.13, crash=0.16, ride=0.13, tom=0.104)      # 参考の大きさの比（ギター 0・ベース +1・ドラム −1.6・リード −3.4dB）
for k, g in D.items():
    if not any(set(x) - {"."} for x in g): continue
    q = dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハイハット", "crash": "クラッシュ", "ride": "ライド", "tom": "タム"}[k], instrument="crash" if k == "ride" else k, volume=VOL[k], pan=0, **({"gainDb": 18} if k in ("hihat", "crash", "ride") else {}))      # この音源のシンバルは小さく録られているので、18dB 上げる（上げないと、8kHz が参考より 10dB 足りない）
    # ライドは、クラッシュの楽器で D2（ライドの弓）を弾く
    q["notes"] = notes([(b * 4 + i * 0.25, 0.48, f"D2:0.48%{104 if c == 'X' else 84}") for b, x in enumerate(g) for i, c in enumerate(x) if c != "."]) if k == "ride" else "g:" + "".join(g)
    js["parts"].append(q)
json.dump(js, open(sys.argv[1], "w"), ensure_ascii=False); print("○ パート", len(js["parts"]), "・", round(NB * 240 / BPM, 1), "秒")
