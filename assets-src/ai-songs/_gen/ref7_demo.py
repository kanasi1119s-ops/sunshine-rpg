#!/usr/bin/env python3
# 参考の録音7（2026-12-26 人間「これ分析して音源つくって。」）から作った音を、まとめて鳴らす試し弾き（26小節・約38秒）。
#   旋律・和音・リズムは、この試しのために書いた自作（参考の曲の旋律・進行は写していない。テンポも調もちがう）。
#   鳴らす音: ① 前奏のギター ringing-arp ② 左右のギター running-wall ③ のびるリード kfbTwinSquare ④ ベース bnb-loud ⑤ ドラム crocell-warm
# 使い方: python3 …/ref7_demo.py 出力.json → stems.mjs … --drums crocell-warm --bass bnb-loud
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
GL = [T(f"左の壁{i+1}弦め", "distGuitar", "wall", guitarTone="running-wall", double=False, volume=0.085, pan=-0.95, **G) for i in range(6)]
GR = [T(f"右の壁{i+1}弦め", "distGuitar", "wall", guitarTone="running-wall", double=False, ampCabIr="jd-greenback-4x12-01", volume=0.085, pan=0.95, **G) for i in range(6)]
L, R = G2.Strummer(GL, S, 7), G2.Strummer(GR, S, 8); prev = None
PL = ["D-d-D-d-D-d-D-d-", "D-d-d-D-d-d-D-d-", "D-d-D-d-d-D-d-d-", "D-d-d-D-d-D-D-D-"]; PR = ["D-d-d-D-d-d-D-d-", "D-d-D-d-D-d-d-D-", "D-d-d-D-d-d-D-d-", "D-d-D-D-d-D-D-D-"]
for b in range(8, 24):
    prev = G2.triad(CH[b], prev); lo = G2.low_shape(CH[b]); pw = G2.low_shape(CH[b], with_third=False)
    L.bar(b, PL[b % 4], lo if b >= 16 else pw, feel="down"); R.bar(b, PR[b % 4], prev if b >= 16 else pw, feel="down")
for st, sh in ((L, G2.low_shape("Em")), (R, G2.low_shape("Em", with_third=False))): st.bar(24, "D---------------", sh, feel="down"); st.bar(25, "----------------", sh, feel="down"); st.end(26)
# ① 前奏のギター: 8分で1音ずつ、鳴らしたまま重ねる（4本の弦に分ける）
ARP = {"Em9": "B4 E5 D5 G4 B4 E5 D5 A4", "Cmaj7": "C5 E5 D5 G4 C5 E5 D5 G4", "G": "B4 D5 A4 G4 B4 D5 A4 G4", "D": "A4 E5 D5 F#4 A4 E5 D5 F#4"}      # 2度でとなり合う音を鳴らしたまま重ねる（半音はさける）
A = [T(f"前奏のギター{i+1}", "distGuitar", "arp", guitarTone="ringing-arp", volume=0.078, pan=0.0, sustain=1.2, release=0.6, chorus=0, humanPitch=0, noScoop=True, powerChord=False) for i in range(4)]
def arp(b, ch, v=0, n=8):
    for j, q in enumerate(ARP[ch].split()[:n]): A[(j + b) % 4].ev.append((b * 4 + j * 0.5, 1.96, f"{q}:1.96%{(98 if j % 3 == 0 else 86) + v + rng.randint(-4, 4)}"))
for b in range(0, 8): arp(b, CH[b], 0 if b < 4 else -4)
arp(24, "Em9", -10); arp(25, "Em9", -18, 3)
# ③ のびるリード: 前半は長い音、サビは旋律（自作）
LD = T("のびるリード", "lead", "lead", patch="kfbTwinSquare", volume=0.29, pan=0.0, reverb=0, fx=[{"type": "plate", "mix": 0.12, "size": 2.0, "predelay": 18, "lowcut": 300}])
def lead(b, txt, v=100):
    t = b * 4.0
    for x in txt.split():
        n, q = x.split(":"); d = float(q)
        if n != "R": LD.ev.append((t, d * 0.97, f"{n}:{d*0.97:.4g}%{v + rng.randint(-3, 3)}"))
        t += d
lead(4, "R:4 B3:4 D4:4 F#4:3 E4:1", 78); lead(8, "B4:3 G4:1 E4:4 E4:2 G4:2 F#4:4 D4:3 E4:1 F#4:4 G4:2 E4:2 A4:3 D4:1", 92)
lead(16, "G4:1.5 F#4:0.5 E4:1 C5:1 A4:2.5 F#4:0.5 D4:1 F#4:1.5 A4:0.5 B4:2 G4:1 F#4:1 E4:2 E4:1.5 G4:0.5 C5:2 A4:1 F#4:1 D4:2 B4:1.5 A4:0.5 G4:1 D4:1 D#4:2 F#4:1 A4:1", 104); lead(24, "G4:4 E4:3 R:1", 96)
# ④ ベース: 指弾き。8分の根音に、和音の間をつなぐ音
# 参考のベースは、ほとんど 60〜160Hz だけの丸い音（分けた音で、400Hz から上は −40dB）。人間の好み（こもらせない・一音一音はっきり）に合わせて、まん中より上は参考より 8〜10dB 残す
BASS_EQ = [{"type": "filter", "kind": "highpass", "freq": 38, "q": 0.7}, {"type": "eq", "low": 6, "mid": -6, "midHz": 500, "high": -5}, {"type": "eq", "low": 0, "mid": -4, "midHz": 1300, "high": 0}, {"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.7}]
BS = T("ベース（指弾き）", "bass", "bass", volume=0.33, pan=0, amp="bassSplit", ampDrive=0.35, fx=BASS_EQ)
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
    else: D["hihat"][b] = "X.x.X.x.X.x.X.x."
    if b % 4 == 0: D["crash"][b] = "X..............."
D["kick"][4] = D["kick"][5] = "X.......X......."; D["kick"][6] = "X...X...X...X..."; D["kick"][7] = "X.X.X.X.X......."; D["snare"][7] = "........x.x.XxXX"; D["hihat"][6] = "x...x...x...x..."
D["kick"][15] = "X..x..X.X......."; D["snare"][15] = "....X..o..x.XxXX"; D["snare"][23] = "....X..x.xX.XxXX"; D["ride"][23] = "X.x.X.x........."; D["crash"][24] = "X..............."; D["kick"][24] = "X..............."
for t in GL + GR + A + [LD, BS]: P.append((t, notes(t.ev)))
parts = [dict(role=t.role, instrument=t.inst, stem=t.stem, notes=n, noRestrike=True, humanTiming=0, **t.k) for t, n in P if any(not x.startswith("R") for x in n.split())]
js = dict(title="参考7の音の試し弾き", bpm=BPM, beats=4, bars=NB, key="E", scale="minor", barsPerChord=1, repeats=1, chords=" ".join(CH), autoAccompaniment=False, diGuitar="emily", mixRules=2, parts=parts)
L.velocity(js); R.velocity(js)
VOL = dict(kick=0.135, snare=0.12, hihat=0.064, crash=0.08, ride=0.06, tom=0.104)      # 参考の大きさの比（ギター 0・ベース +1・ドラム −1.6・リード −3.4dB）
for k, g in D.items():
    if not any(set(x) - {"."} for x in g): continue
    q = dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハイハット", "crash": "クラッシュ", "ride": "ライド", "tom": "タム"}[k], instrument="crash" if k == "ride" else k, volume=VOL[k], pan=0)
    # ライドは、クラッシュの楽器で D2（ライドの弓）を弾く
    q["notes"] = notes([(b * 4 + i * 0.25, 0.48, f"D2:0.48%{104 if c == 'X' else 84}") for b, x in enumerate(g) for i, c in enumerate(x) if c != "."]) if k == "ride" else "g:" + "".join(g)
    js["parts"].append(q)
json.dump(js, open(sys.argv[1], "w"), ensure_ascii=False); print("○ パート", len(js["parts"]), "・", round(NB * 240 / BPM, 1), "秒")
