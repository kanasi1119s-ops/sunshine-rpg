# SC 09「コインランドリー・ディスコ」（仮）Laundromat Disco — インスト。ニューディスコ。4分の4・128・イ長調。154小節・約4分49秒。
# 2026-11-30 人間「曲作ってみて」（楽譜5つ。これは 4つめ: Transcription - ScreenRecording 2026-11-30 10:22・10小節・128 BPM・シャープ3つ。Synth RH・Synth LH・Synth Bass）
#   「午前10時台の同じ5分間、町の5か所」の4曲め（10:22 のコインランドリー）。
# 楽譜から読みとった素材（人間が作ったもの）:
#   ・右手: A5・G#5・E5・C#5 と下りる16分／E4 の8分の連打／G#4+E4・A4+C#4 の重ねた音の連打／ときどき F（ナチュラル）・D#
#   ・ベース: 付点8分＋16分（タッ・タ）で同じ音を刻む。D → E → F#m → Bm を1小節ずつ（ディスコの跳ねるベース）
# 形: くじ（form_dice.py --skeleton 1022 270 128 → 種 1024）。始まり＝リードのシンセのソロから／終わり＝だんだん楽器が抜けて、ベースだけが残る。
#   リズム: くじは laid（主）と four だったが、ディスコなので山を four（4つ打ち・ウラの開いたハイハット）にし、半分の速さのサビを laid、B を funk16（16分の手数）にした。
# 物語: 10時22分。コインランドリーの乾燥機がまわる。丸い窓の中で洗濯物が踊る → 待ち時間に雑誌 → ブザー（止まる）→ 乾いたタオルのにおい。
# この曲だけのもの: 「止まる」は乾燥機のブザー（同じ音の短い3つ）だけ。新しい場面では借りた和音（F・G）で、洗濯物が窓の中で宙に浮く。
# 楽器: リードのシンセ・楽譜の右手（コードのプラック）・コードの刻み（ディスコのキーボード）・パッド・跳ねるベース・サブベース・ドラム（electro ではなく jpop のキット）・効果音。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("73", "laundry", "コインランドリー・ディスコ（仮）", "Laundromat Disco", 128, 4, "A", "major", "ニューディスコ（インスト）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.1"
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
D9, E6, F11, B9, D7, CM, ES, A9, FF, G6, EM, A7 = "Dmaj9", "E6", "F#m11", "Bm9", "Dmaj7", "C#m7", "E7sus4", "Amaj9", "Fmaj7", "G6", "Em7", "A7"
L4 = [D9, E6, F11, B9]
scene("乾燥機", 12, "verse", L4 * 3)
scene("丸い窓", 10, "chorus", [D7, D7, CM, CM, B9, B9, ES, ES, A9, A9])
scene("雑誌", 12, "pre", [B9, CM, D9, E6] * 3)
scene("乾燥機2", 6, "verse", [D9, E6, F11, B9, D9, ES])
scene("フック1", 8, "drop", L4 * 2)
scene("ブザー1", 1, "bridge", [ES])
scene("待ち時間", 12, "pre", [B9, CM, D9, E6] * 3)
scene("宙に浮く", 16, "bridge", [FF, G6, A9, A9] * 2 + [FF, G6, EM, A7] * 2)
scene("ブザー2", 2, "bridge", [A7, A7])
scene("ふわふわ", 12, "chorus", [D7, E6, CM, F11, B9, ES] * 2)
scene("たたむ", 8, "chorus", [D7, E6, CM, F11, B9, B9, ES, "E"])
scene("ドロップ", 10, "drop", L4 * 2 + [D9, "E"])
scene("早口1", 12, "verse", [F11, F11, D9, D9, B9, B9, E6, E6, F11, B9, D9, ES])
scene("フック2", 8, "drop", L4 * 2)
scene("宙に浮く2", 10, "bridge", [FF, G6, A9, A9, FF, G6, EM, A7, D9, E6])
scene("にせの立ち上げ", 6, "pre", [B9, B9, CM, CM, D9, ES])
scene("早口2", 9, "outro", L4 * 2 + [A9])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
LEAD = S.track("リードのシンセ", "lead", patch="surgeRetroWave", volume=0.058, mono=True, pan=0.05, reverb=0.26, fx=[LP(5400), DL(0.75, 0.15, 0.25)])
MOTT = [S.track(f"楽譜の右手（コードのプラック）{i + 1}", "keys", patch="surgeChordHappyOldVibe", volume=0.045, pan=(0.22, 0.32, 0.12)[i], reverb=0.2, fx=[LP(6000)]) for i in range(3)]
STAB = [S.track(f"ディスコのキーボード（刻み）{i + 1}", "keys", patch="surgeKeysBellPiano", volume=0.04, pan=(-0.28, -0.18, -0.36)[i], reverb=0.18, duck=0.25, fx=[LP(5600)]) for i in range(3)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadSparkly", volume=0.022, pan=(-0.4, 0.4)[i], reverb=0.35, duck=0.35, fx=[LP(4800)]) for i in range(2)]
BUZZ = S.track("乾燥機のブザー", "lead", patch="kfbSquareLead", volume=0.04, pan=0, reverb=0.15)
BASS = S.track("跳ねるベース", "bass", patch="surgeBassCatBass", volume=0.065, pan=0, duck=0.2, fx=[LP(2400)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.4)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.045, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.035, -0.15, 0.35)])

def M(d): return {k: [midi(x) for x in v.split("+")] for k, v in d.items()}
MOT = [M({3: "A5", 4: "G#5", 5: "E5", 6: "C#5", 8: "E4", 12: "A5", 13: "G#5", 14: "E5", 15: "C#5"}), M({0: "E4", 2: "E4", 5: "E4", 7: "E4", 10: "E4", 12: "E4"}),
       M({0: "E4+G#4", 3: "E4+G#4", 6: "E4+G#4", 8: "E4+G#4", 11: "E4+G#4", 13: "G#4"}), M({0: "E4+E5", 2: "C#5", 3: "E4+F#5", 4: "F#5", 8: "E4", 10: "E4", 12: "E4+A5"})]
def motif(b, k, keep=None, shift=0):
    tones = set(x % 12 for x in voice(S.chords[b], 64, 5))
    m = MOT[k % 4]; ons = sorted(o for o in m if keep is None or o in keep)
    if not ons: return
    for j, t in enumerate(MOTT):
        out, pos = [], 0
        for q, o in enumerate(ons):
            nx = ons[q + 1] if q + 1 < len(ons) else 16
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            ch = m[o]
            if j < len(ch):
                x = ch[j] + shift
                if x % 12 not in tones: x = min((x + d for d in (-1, 1, -2, 2) if (x + d) % 12 in tones), key=lambda y: abs(y - x), default=x)
                out.append(f"{N(x)}:{min(nx - o, 2) / 4:g}")
                if nx - o > 2: out.append(f"R:{(nx - o - 2) / 4:g}")
            else: out.append(f"R:{(nx - o) / 4:g}")
            pos = nx
        if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
        t.bar(b, " ".join(out))

def root(b, lo): ch = S.chords[b]; return low_root(ch.split("/")[1] if "/" in ch else ch, lo)
# 楽譜のベース: 付点8分＋16分。オクターブで跳ねる型を小節ごとに入れかえる
BP = ["x--xx--xx--xx--x", "x--xO--xx--xO-xx", "x--Ox--xx-xxO--x", "x-xxO--xx--xO--x"]
def bass(b, pat=None):
    r = root(b, 33); pat = pat or BP[b % 4]; BASS.bar(b, grid(pat.replace("O", "x"), lambda i: r + (12 if pat[i] == "O" else 0)))
def sub(b, pat="x-------x-------"): r = root(b, 26); SUB.bar(b, grid(pat, lambda i: r))
def stab(b, pat, center=67): chord_tracks(S, STAB, b, pat, center)
def pad(b, center=63): chord_tracks(S, PAD, b, "x---------------", center)

DR = {
    "four": [dict(k="X...X...X...X...", s="....X.......X...", h="x.O.x.O.x.O.x.O."), dict(k="X...X...X...X...", s="....X.......X..x", h="x.O.x.O.x.O.xxO.")],
    "laid": [dict(k="X.........X.....", s="........X.......", h="x.x.x.x.x.x.x.x.", c="r...r...r...r..."), dict(k="X......x..X.....", s="........X.....o.", h="x.x.x.xxx.x.x.x.", c="r...r...r...r.r.")],
    "funk": [dict(k="X.....x...X..x..", s="....X..o.o..X..o", h="xxxxxxxxxxxxxxxx"), dict(k="X..x..x...X.....", s="....X..o....X.oo", h="xxxxxxxxxxxxxxxO")],
    "rim": [dict(k="X.........x.....", s="....o.......o...", h="..x...x...x...x."), dict(k="X.......x.......", s="....o.....o.o...", h="..x...x...x..xx.")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")

INTRO = ["A5:0.25 G#5:0.25 E5:0.5 C#5:0.5 E5:0.5 F#5:1 A5:1", "G#5:0.5 E5:0.5 B4:0.5 E5:0.5 G#5:2", "A5:0.5 G#5:0.25 F#5:0.25 C#5:0.5 E5:0.5 F#5:2", "D5:0.5 F#5:0.5 B5:1 A5:0.5 F#5:0.5 D5:1"]
AA = ["E4:0.5 E4:0.5 E4:0.5 E4:0.5 C#5:1 B4:0.5 A4:0.5", "G#4:0.5 G#4:0.5 G#4:0.5 G#4:0.5 E5:1 D5:0.5 B4:0.5", "A4:0.5 A4:0.5 A4:0.5 A4:0.5 F#5:1 E5:0.5 C#5:0.5", "B4:1.5 D5:0.5 F#5:2",
      "E5:0.5 E5:0.5 E5:0.5 E5:0.5 A5:1 G#5:0.5 F#5:0.5", "G#5:0.5 G#5:0.5 G#5:0.5 G#5:0.5 B5:1 A5:0.5 G#5:0.5", "A5:0.5 A5:0.5 A5:0.5 A5:0.5 C#6:1 B5:0.5 A5:0.5", "F#5:1.5 D5:0.5 B4:2"]
MARU = ["A4:0.5 D5:0.5 F#5:1 E5:0.5 D5:0.5 C#5:1", "D5:2 A4:2", "G#4:4", "G#4:0.5 C#5:0.5 E5:1 B4:0.5 C#5:0.5 E5:1", "F#5:2 E5:2", "D5:4",
        "A4:0.5 B4:0.5 E5:1 D5:0.5 B4:0.5 A4:1", "B4:2 E5:2", "C#5:4", "R:4"]
ZA = ["B5:1 A5:0.5 F#5:0.5 D5:1 C#5:1", "G#5:1 E5:0.5 C#5:0.5 B4:2", "A5:1 F#5:0.5 E5:0.5 C#5:1 A4:1", "B4:3 R:1", "D6:1 B5:0.5 A5:0.5 F#5:1 D5:1", "E5:1 C#5:0.5 B4:0.5 G#4:2",
      "F#5:1 E5:0.5 C#5:0.5 A4:1 F#4:1", "G#4:3 R:1", "A5:1 F#5:0.5 D5:0.5 B4:1 A4:1", "C#5:1 B4:0.5 G#4:0.5 E4:2", "F#4:1 A4:0.5 C#5:0.5 E5:1 F#5:1", "E5:3 R:1"]
A2 = ["E5:1.5 C#5:0.5 A4:1 R:0.5 E4:0.5", "F#4:1.5 G#4:0.5 B4:1 R:0.5 C#5:0.5", "E5:1.5 C#5:0.5 A4:1 R:0.5 A4:0.5", "D5:1.5 C#5:0.5 B4:1 R:0.5 A4:0.5", "F#4:1.5 A4:0.5 C#5:1 R:0.5 D5:0.5", "E5:3 R:1"]
MA = ["D5:1.5 C#5:0.5 B4:1 R:0.5 G#4:0.5", "B4:1.5 C#5:0.5 E5:1 R:0.5 F#4:0.5", "A4:1.5 D5:0.5 F#5:1 R:0.5 E5:0.5", "E5:1.5 D5:0.5 B4:1 R:0.5 D5:0.5",
      "F#5:1.5 E5:0.5 D5:1 R:0.5 B4:0.5", "E5:1.5 G#5:0.5 E5:1 R:0.5 A5:0.5", "F#5:1.5 E5:0.5 D5:1 R:0.5 C#5:0.5", "B4:1.5 G#4:0.5 E4:1 R:0.5 A4:0.5",
      "B4:1.5 D5:0.5 F#5:1 R:0.5 E5:0.5", "C#5:1.5 E5:0.5 G#5:1 R:0.5 A5:0.5", "F#5:1.5 E5:0.5 D5:1 R:0.5 E5:0.5", "E5:3 R:1"]
CHU = ["A4:0.5 C5:0.5 E5:1 F5:0.5 E5:0.5 C5:1", "D5:1.5 B4:0.5 G4:2", "A4:4", "R:2 C#5:0.5 E5:0.5 A5:1", "C6:1 A5:0.5 F5:0.5 E5:1 C5:1", "B4:1.5 D5:0.5 E5:2", "E5:4", "R:2 E5:0.5 F#5:0.5 G#5:1",
       "A5:0.5 G5:0.5 F5:0.5 E5:0.5 C5:1 A4:1", "B4:1.5 D5:0.5 G5:2", "G5:2 E5:1 D5:1", "C#5:2 R:2", "E5:0.5 F5:0.5 A5:1 C6:1 A5:1", "B5:1.5 G5:0.5 E5:2", "D5:2 B4:1 G4:1", "A4:2 C#5:1 E5:1"]
FUWA = ["F#5:1.5 E5:0.5 D5:1 R:0.5 E5:0.5", "E5:1.5 G#5:0.5 B5:1 R:0.5 G#5:0.5", "E5:1.5 C#5:0.5 B4:1 R:0.5 C#5:0.5", "C#5:1.5 E5:0.5 A5:1 R:0.5 F#5:0.5", "D5:1.5 F#5:0.5 B5:1 R:0.5 A5:0.5", "E5:3 R:0.5 A4:0.5",
        "D5:1.5 F#5:0.5 A5:1 R:0.5 B5:0.5", "G#5:1.5 E5:0.5 B4:1 R:0.5 E5:0.5", "G#5:1.5 E5:0.5 C#5:1 R:0.5 E5:0.5", "F#5:1.5 A5:0.5 C#6:1 R:0.5 B5:0.5", "A5:1.5 F#5:0.5 D5:1 R:0.5 B4:0.5", "E5:4"]
TATA = ["R:1 A4:0.5 D5:0.5 F#5:2", "R:1 B4:0.5 E5:0.5 G#5:2", "R:1 G#4:0.5 C#5:0.5 E5:2", "R:1 A4:0.5 C#5:0.5 F#5:2", "R:1 D5:0.5 F#5:0.5 B5:2", "R:1 A5:0.5 F#5:0.5 D5:2", "R:1 B4:0.5 D5:0.5 E5:2", "R:1 G#5:0.5 B5:0.5 E6:2"]
HAYA = ["C#5:0.25 E5:0.25 F#5:0.25 A5:0.25 G#5:0.5 F#5:0.5 E5:0.5 C#5:0.5 A4:1", "B4:0.25 C#5:0.25 E5:0.5 F#5:1 R:2", "D5:0.25 F#5:0.25 A5:0.25 C#6:0.25 B5:0.5 A5:0.5 F#5:0.5 E5:0.5 D5:1", "C#5:0.5 E5:0.5 A5:1 R:2",
        "B4:0.25 D5:0.25 F#5:0.25 A5:0.25 F#5:0.5 D5:0.5 C#5:0.5 B4:0.5 F#4:1", "R:4", "E5:0.25 G#5:0.25 B5:0.25 C#6:0.25 B5:0.5 G#5:0.5 E5:0.5 C#5:0.5 B4:1", "G#4:0.5 B4:0.5 E5:1 R:2",
        "A5:0.25 G#5:0.25 F#5:0.25 E5:0.25 C#5:0.5 A4:0.5 C#5:1 E5:1", "F#5:2 R:2", "A5:0.25 F#5:0.25 E5:0.25 D5:0.25 C#5:0.5 D5:0.5 F#5:1 A5:1", "B5:2 A5:2"]
CHU2 = ["A4:1 C5:1 E5:1 G5:1", "D5:2 E5:2", "C#5:2 E5:2", "A5:4", "R:4", "C6:1 A5:1 F5:1 E5:1", "D5:2 B4:2", "G5:2 E5:2", "F#5:2 E5:1 D5:1", "E5:4"]
HAYA2 = ["R:2 F#5:0.5 E5:0.5 D5:1", "E5:2 R:2", "R:2 A5:0.5 G#5:0.5 F#5:1", "D5:2 R:2", "R:2 F#5:0.5 A5:0.5 D6:1", "B5:2 R:2", "R:2 C#6:0.5 B5:0.5 A5:1", "E5:2 R:2", "R:4"]
# リズムの形: 窓側の席（同じ日の5曲の2曲め）と同じ形になったので、長さの並びだけをディスコの食いに置きかえる（音の高さはそのまま）
REMAP = {(1, 0.5, 0.5, 1, 1): (0.75, 0.75, 0.5, 0.75, 1.25), (1, 0.5, 0.5, 2): (0.75, 0.75, 0.5, 2), (3, 1): (2.5, 1.5), (1, 0.5, 0.5, 1, 1, 0): (0, 0),
         (1, 0.5, 0.5, 2.0): (0.75, 0.75, 0.5, 2), (1, 1, 1, 1): (1.5, 0.5, 1.5, 0.5), (2, 2): (2.5, 1.5)}
def remap(bars):
    out = []
    for s_ in bars:
        t = s_.split(); ds = tuple(float(x.split(":")[1]) for x in t); nd = REMAP.get(ds)
        if s_.startswith("R:1 ") and len(t) == 4: nd = (0.5, 0.75, 0.75, 2)
        out.append(" ".join(f"{x.split(':')[0]}:{d:g}" for x, d in zip(t, nd)) if nd and len(nd) == len(t) else s_)
    return out
ZA, TATA, CHU2 = remap(ZA), remap(TATA), remap(CHU2)
for L_ in (INTRO, AA, MARU, ZA, A2, MA, CHU, FUWA, TATA, HAYA, CHU2, HAYA2): assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in L_), L_
def lead(b, s): LEAD.bar(b, s)
SP = ("..x-..x-..x-..x-", "x.x-..x-x.x-..x-", "..x-.xx-..x-.x.x", ".x.x..x-.x.x..x-")

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "乾燥機":                                                      # リードのシンセのソロから始まる（4小節）→ 楽譜の E4 の連打から跳ぶ旋律
        if i < 4:
            lead(b, INTRO[i]); pad(b, 62)
            if i >= 2: sub(b)
            if i == 3: FXB.add(b, 0, "riser", 4)
        else:
            lead(b, AA[(i - 4) % 8]); motif(b, i, keep={0, 2, 5, 8, 10, 12}); bass(b); sub(b); stab(b, SP[i % 4], 66)
            dr(b, "four", i, crash_=i == 4, fill="short" if i % 4 == 3 else None)
            if i == 4: FXB.add(b, 0, "impact", 2)
    elif n in ("丸い窓",):                                                  # 半分の速さのサビ（3小節の句）
        lead(b, MARU[i]); pad(b, 64); stab(b, "x-------x-------", 67); bass(b, "x-------x--x----"); sub(b)
        dr(b, "laid", i, crash_=i in (0, 6), fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("雑誌", "待ち時間"):                                          # B: 16分の手数（ファンク）
        lead(b, (ZA if n == "雑誌" else MA)[i]); stab(b, SP[(i + 1) % 4], 66); bass(b); sub(b)
        dr(b, "funk", i, crash_=i == 0, fill="cresc" if last else "short" if i % 4 == 3 else None)
        if i % 4 == 2: motif(b, 0, keep={3, 4, 5, 6})
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "乾燥機2":
        lead(b, A2[i]); motif(b, i + 1, keep={0, 2, 5, 7}); bass(b); sub(b); stab(b, SP[i % 4], 66); dr(b, "four", i, crash_=i == 0, fill="short" if last else None)
    elif n.startswith("フック") or n == "ドロップ":                           # 楽譜の右手を全部。ドロップは1オクターブ上も
        motif(b, i); bass(b); sub(b, "X-..X-..X-..X-.."); stab(b, SP[i % 4], 68); pad(b, 64)
        if n == "ドロップ" and i % 2 == 1: motif(b, i + 1, shift=12, keep={0, 3, 8, 12})
        dr(b, "four", i, crash_=i % 4 == 0, fill="toms" if last else "short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1)
    elif n.startswith("ブザー"):                                            # 乾燥機のブザー（短い3つ）だけ
        if i == 0: BUZZ.bar(b, "E6:0.25 R:0.25 E6:0.25 R:0.25 E6:0.5 R:2.5")
        if last: FXB.add(b, 2, "rev", 2)
    elif n.startswith("宙に浮く"):                                          # 借りた和音（F・G）。3小節・5小節の句。ドラムはリムとライド
        lead(b, (CHU if n == "宙に浮く" else CHU2)[i]); pad(b, 64); stab(b, "x-------..x-----", 66); bass(b, "x-------x-------"); sub(b)
        dr(b, "rim" if i < 8 else "laid", i, fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("ふわふわ", "たたむ"):                                       # サビ: 4つ打ち・全部
        lead(b, (FUWA if n == "ふわふわ" else TATA)[i]); motif(b, i, keep={0, 3, 8, 12}); bass(b); sub(b, "X-..X-..X-..X-.."); stab(b, SP[i % 4], 68); pad(b, 65)
        dr(b, "four", i, crash_=i % 4 == 0, fill="toms" if last else "short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "早口1":                                                     # 早口（5小節の句）
        lead(b, HAYA[i]); bass(b); sub(b); stab(b, SP[(i + 2) % 4], 66); dr(b, "funk", i, crash_=i in (0, 5, 10), fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "にせの立ち上げ":
        stab(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[min(3, i * 4 // L)], 64 + i); sub(b)
        bass(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "x-x-x-x-x-x-x-x-")[min(3, i * 4 // L)])
        if not last: D.set(b, "X...X...X...X...", NO if i == 0 else ("....X.......X..." if i < L - 2 else "x.x.x.x.xxxxXXXX"), "..O...O...O...O.")
        if i == 1: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 0, "down", 2)
    elif n == "早口2":                                                     # 終わり: 小節のまん中から入る句。楽器が1つずつ抜けて、跳ねるベースだけが残る
        if i < 7: lead(b, HAYA2[i])
        bass(b)
        if i < 6: stab(b, SP[i % 4], 66)
        if i < 5: motif(b, i, keep={0, 3, 8})
        if i < 4: dr(b, "four", i)
        elif i < 6: D.set(b, "X...X...X...X...", NO, NO)
        if i < 3: sub(b)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。ニューディスコ（128・イ長調・約4分49秒）。人間が作った楽譜（10:22。A5→C#5 と下りる右手・E4 の連打・付点8分＋16分で跳ねるベース・D→E→F#m→Bm）を素材にした曲。"
          "コインランドリーの乾燥機がまわる。リードのシンセのソロから始まり、乾燥機のブザーだけの所があり、最後は跳ねるベースだけが残る。形はくじ（種 1024）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"乾燥機": 1.0, "ブザー1": 3.0, "ブザー2": 3.0, "宙に浮く": 1.0, "早口2": 1.0}, swing=0.08, feel="tight", human=0.32)
