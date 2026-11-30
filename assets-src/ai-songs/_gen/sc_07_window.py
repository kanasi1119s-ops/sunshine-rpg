# SC 07「窓側の席」（仮）Window Seat — インスト。トランス。4分の4・132・イ長調。148小節・約4分29秒。
# 2026-11-30 人間「曲作ってみて」（楽譜5つ。これは 2つめ: Transcription - ScreenRecording 2026-11-30 10:19 (2)・9小節・132 BPM・シャープ3つ。Synth RH・Synth LH・Synth Bass）
#   「午前10時台の同じ5分間、町の5か所」の2曲め（10:19 発の飛行機）。
# 楽譜から読みとった素材（人間が作ったもの）:
#   ・右手: G#5・E5・G#5 の16分から A5 へ。E5 を付点でのばして G#4・A4 の連打（A4 A4 A4）→ F#4。E5・G#4・A4 → B4
#   ・ベース: E→F#（のばす）／B（のばす）／D・E／D／E・F#／B／D・D#・E（半音で上がる）
#   → 進み方 F#m9 → Bm9 → Dmaj7 → E6 と、D → D#dim7 → E の半音
# 形: くじ（form_dice.py --skeleton 1193 270 132 → 種 1195。最初の2回は始まり方が前の曲と同じだったので引き直した）。
#   始まり＝歌なしのフックを全員で／終わり＝全員で1打して止まる。リズムは山を4つ打ち（トランス）に人が直し、静かな所はあと乗りのハーフ・3・3・2。
# 物語: 10時19分発の飛行機の窓側の席。搭乗口 → 搭乗を待つ → 席に着く → 滑走路 → 加速 → 離陸 → 雲の中 → 雲の上 → シートベルトのサインが消える → 巡航 → 窓の下の町。
# この曲だけのもの: 「止まる」2小節で、機内のチャイムのような2つの音（ポーン）だけが鳴る。雲の上の場面だけ、借りた和音（F・G）で空の色が変わる。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("71", "window", "窓側の席（仮）", "Window Seat", 132, 4, "A", "major", "トランス（インスト）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.12"
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
FM, BM, DM, E6, D9, EE, F11, B7, DD, ES, FF, G6, A9, CM = "F#m9", "Bm9", "Dmaj7", "E6", "Dmaj9", "E", "F#m11", "Bm7", "D#dim7", "E7sus4", "Fmaj7", "G6", "Amaj9", "C#m7"
CORE = [FM, BM, DM, E6]; CHO = [DM, E6, FM, BM]
scene("搭乗口", 8, "chorus", CORE * 2)
scene("待つ", 8, "pre", [D9, D9, EE, EE, F11, F11, B7, ES])
scene("席", 16, "verse", [D9, EE, F11, B7] * 4)
scene("滑走路", 16, "verse", CORE * 4)
scene("加速", 6, "pre", [B7, B7, D9, D9, ES, EE])
scene("離陸", 8, "chorus", CHO * 2)
scene("雲の中", 12, "verse", [FM, BM, DM, DD, E6, F11] * 2)
scene("雲の上", 8, "bridge", [FF, G6, DM, E6] * 2)
scene("ポーン", 2, "bridge", [ES, ES])
scene("巡航", 10, "drop", CORE * 2 + [DM, EE])
scene("サビ", 10, "chorus", CHO * 2 + [DM, ES])
scene("窓の下の町", 4, "bridge", [FF, G6, A9, A9])
scene("海の上", 12, "verse", CORE * 3)
scene("翼", 6, "bridge", [D9, D9, CM, CM, BM, ES])
scene("早口", 10, "pre", [FM, BM, DM, DD, E6] * 2)
scene("サビ2", 12, "chorus", CHO * 2 + [FF, G6, A9, "A"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
LEAD = S.track("トランスのリード", "lead", patch="kfbTranceLead", volume=0.058, mono=True, pan=0.04, reverb=0.32, fx=[LP(5600), DL(0.75, 0.18, 0.3)])
ARP = S.track("16分のアルペジオ（プラック）", "keys", patch="surgeNicePluck", volume=0.045, pan=-0.22, reverb=0.25, duck=0.3, fx=[LP(6000), DL(0.75, 0.2, 0.35)])
MOTT = [S.track(f"楽譜の右手（プラック）{i + 1}", "keys", patch="surgeChordPluckCharacter", volume=0.042, pan=(0.25, 0.35, 0.18)[i], reverb=0.22, fx=[LP(6200)]) for i in range(3)]
GATE = [S.track(f"刻むパッド（トランスゲート）{i + 1}", "pad", patch="surgePadNeverending", volume=0.03, pan=(-0.4, 0.4, 0)[i], reverb=0.3, duck=0.45, fx=[LP(5200)]) for i in range(3)]
SAW = [S.track(f"スーパーソウ{i + 1}", "pad", patch="kfbSupersaw", volume=0.026, pan=(-0.5, 0.5, 0)[i], reverb=0.35, duck=0.5, fx=[LP(5600)]) for i in range(3)]
CHIME = S.track("チャイム（ポーン）", "lead", patch="kfbBrightBells", volume=0.06, pan=0, reverb=0.45)
BASS = S.track("うねるベース", "bass", patch="surgeBassAnalogBassImaged", volume=0.06, pan=0, duck=0.35, fx=[LP(2000)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.09, pan=0, duck=0.45)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.35), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])

# ================= 楽譜の右手 =================
def M(d): return {k: [midi(x) for x in v.split("+")] for k, v in d.items()}
MOT = [M({2: "A5", 7: "E4+A4+C#5", 10: "B4+C#5", 13: "A4"}), M({0: "E5", 6: "G#4", 8: "A4", 9: "A4", 11: "A4", 12: "F#4"}),
       M({0: "E5", 4: "G#4", 6: "A4", 10: "B4"}), M({1: "A4", 2: "A4", 3: "C#5", 4: "E5", 8: "E5", 12: "G#5", 13: "E5", 14: "G#5"})]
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
                out.append(f"{N(x)}:{min(nx - o, 3) / 4:g}")
                if nx - o > 3: out.append(f"R:{(nx - o - 3) / 4:g}")
            else: out.append(f"R:{(nx - o) / 4:g}")
            pos = nx
        if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
        t.bar(b, " ".join(out))


def arp(b, pat="0123", oct_=72):
    v = sorted(voice(S.chords[b], oct_, 4)); seq = [v[int(c)] for c in pat]
    ARP.bar(b, " ".join(f"{N(seq[k % len(seq)])}:0.25" for k in range(16)))
def gate(b, pat="xx.x.xx.x.xx.xx.", center=66): chord_tracks(S, GATE, b, pat, center)
def saw(b, center=67): chord_tracks(S, SAW, b, "x---------------", center)
def root(b, lo): ch = S.chords[b]; return low_root(ch.split("/")[1] if "/" in ch else ch, lo)
def roll(b, pat=".xxx.xxx.xxx.xxx"): r = root(b, 33); BASS.bar(b, grid(pat, lambda i: r + (12 if i % 4 == 3 else 0)))
def sub(b, pat="x---------------"): r = root(b, 26); SUB.bar(b, grid(pat, lambda i: r))

DR = {
    "four": [dict(k="X...X...X...X...", s="....X.......X...", h="..O...O...O...O."), dict(k="X...X...X...X...", s="....X.......X..x", h="x.O.x.O.x.O.xxO.")],
    "laid": [dict(k="X.........X.....", s="........X.......", h="x.x.x.x.x.x.x.x.", c="r...r...r...r..."), dict(k="X......x..X.....", s="........X.....o.", h="x.x.x.xxx.x.x.x.", c="r...r...r...r.r.")],
    "tres": [dict(k="X..X..X...X..x..", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X..X..X...X.....", s="....X.....o.X...", h="x.x.x.x.x.x.x.xO")],
    "rim": [dict(k="X.........x.....", s="....o.......o...", h="..x...x...x...x."), dict(k="X.......x.......", s="....o.....o.o...", h="..x...x...x..xx.")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")

# ================= 主旋律 =================
GATEm = ["C#6:1 A5:0.5 G#5:0.5 E5:1 C#5:1", "D5:2 B4:1 R:1", "A5:1 F#5:0.5 E5:0.5 C#5:1 A4:1", "B4:3 R:1", "E6:1 C#6:0.5 B5:0.5 A5:1 F#5:1", "F#5:2 D5:1 R:1", "E5:1 C#5:0.5 A4:0.5 F#4:1 A4:1", "G#4:3 R:1"]
SEAT = ["R:2.5 F#4:0.5 A4:0.5 C#5:0.5", "B4:2 G#4:1 E4:1", "R:2.5 A4:0.5 C#5:0.5 E5:0.5", "D5:1.5 C#5:0.5 B4:2", "R:2.5 A4:0.5 C#5:0.5 F#5:0.5", "E5:2 B4:1 G#4:1", "R:2.5 C#5:0.5 E5:0.5 A5:0.5", "F#5:1.5 E5:0.5 D5:2"]
RUN = ["E5:1.5 G#4:0.5 A4:0.25 A4:0.25 A4:0.25 F#4:1.25", "E5:1 G#4:0.5 A4:0.5 R:0.5 B4:1.5", "A4:0.25 A4:0.25 C#5:0.25 E5:0.75 R:0.5 E5:0.5 F#5:1.5", "E5:0.5 C#5:0.5 B4:1 G#4:2"]
RUN2 = ["A5:1.5 G#5:0.5 A5:0.25 A5:0.25 A5:0.25 F#5:1.25", "E5:1 G#5:0.5 A5:0.5 R:0.5 B5:1.5", "A5:0.25 A5:0.25 C#6:0.25 E6:0.75 R:0.5 C#6:0.5 B5:1.5", "G#5:0.5 E5:0.5 B4:1 E5:2"]
CHO_M = ["A4:0.5 C#5:0.5 E5:0.5 F#5:1 E5:0.5 C#5:1", "B4:1.5 C#5:0.5 E5:2", "A4:0.5 C#5:0.5 E5:0.5 A5:1 G#5:0.5 E5:1", "F#5:1.5 E5:0.5 C#5:2",
         "A4:0.5 C#5:0.5 E5:0.5 F#5:1 A5:0.5 G#5:1", "E5:1.5 F#5:0.5 G#5:2", "A5:0.5 G#5:0.5 E5:0.5 C#5:1 E5:0.5 F#5:1", "F#5:1.5 G#5:0.5 A5:2"]
LOWJ = ["E4:0.5 C#5:1 B4:0.5 A4:0.5 C#5:0.5 E5:1", "B3:0.5 G#4:1 F#4:0.5 E4:0.5 G#4:0.5 B4:1", "C#4:0.5 A4:1 G#4:0.5 F#4:0.5 A4:0.5 C#5:1", "D4:0.5 B4:1 A4:0.5 F#4:0.5 B4:0.5 D5:1",
        "A4:0.5 F#5:1 E5:0.5 C#5:0.5 E5:0.5 F#5:1", "B4:0.5 G#5:1 F#5:0.5 E5:0.5 F#5:0.5 G#5:1", "C#5:0.5 A5:1 G#5:0.5 E5:0.5 F#5:0.5 A5:1", "B4:0.5 G#5:1 F#5:0.5 E5:2"]
KUMO = ["F#4:0.5 D5:1 C#5:0.5 A4:0.5 C#5:0.5 F#5:1", "D4:0.5 B4:1 A4:0.5 F#4:0.5 A4:0.5 D5:1", "A4:0.5 F#5:1 E5:0.5 C#5:0.5 E5:0.5 A5:1", "A4:0.5 F#5:1 D#5:0.5 C5:0.5 D#5:0.5 F#5:1",
        "B4:0.5 G#5:1 E5:0.5 C#5:0.5 E5:0.5 G#5:1", "A5:1.5 G#5:0.5 F#5:2"]
UE = ["C5:0.25 C5:0.25 C5:0.25 C5:0.25 A5:1.5 G5:0.5 E5:1", "B4:0.25 B4:0.25 B4:0.25 B4:0.25 G5:1.5 E5:0.5 D5:1", "A4:0.25 A4:0.25 A4:0.25 A4:0.25 F#5:1.5 E5:0.5 C#5:1", "G#4:0.25 G#4:0.25 G#4:0.25 G#4:0.25 E5:1.5 C#5:0.5 B4:1"]
MACHI = ["R:3.5 C5:0.5", "E5:1.5 D5:0.5 B4:1 R:0.5 C#5:0.5", "E5:1.5 G#5:0.5 A5:2", "E5:2 C#5:2"]
UMI = ["R:1 C#5:0.5 E5:0.5 F#5:2", "R:1 D5:0.5 C#5:0.5 B4:2", "R:1 A4:0.5 C#5:0.5 E5:2", "R:1 E5:0.5 D5:0.5 B4:2"]
UMI2 = ["R:1 E5:0.5 F#5:0.5 A5:2", "R:1 F#5:0.5 E5:0.5 D5:2", "R:1 C#5:0.5 E5:0.5 A5:2", "R:1 G#5:0.5 F#5:0.5 E5:2"]
TSUBASA = ["F#5:1 E5:0.5 C#5:0.5 A4:2", "B4:3 R:1", "G#5:1 E5:0.5 C#5:0.5 B4:2", "G#4:3 R:1", "F#5:1 D5:0.5 C#5:0.5 B4:2", "B4:2 E5:2"]
HAYA = ["A4:0.25 C#5:0.25 E5:0.5 C#5:0.5 R:2.5", "B4:0.25 D5:0.25 F#5:0.5 D5:0.5 R:2.5", "A4:0.25 D5:0.25 F#5:0.5 A5:0.5 R:2.5", "A4:0.25 C5:0.25 D#5:0.5 F#5:0.5 R:2.5", "G#4:0.25 B4:0.25 E5:0.5 G#5:1 R:2"]
SAME = ["A4:0.25 A4:0.25 A4:0.25 A4:0.25 F#5:1 E5:0.5 C#5:0.5 E5:1", "B4:0.25 B4:0.25 B4:0.25 B4:0.25 G#5:1.5 E5:0.5 B4:1", "C#5:0.25 C#5:0.25 C#5:0.25 C#5:0.25 A5:1 G#5:0.5 E5:0.5 F#5:1", "F#5:0.25 F#5:0.25 F#5:0.25 F#5:0.25 D5:1.5 C#5:0.5 B4:1"]
FINAL = ["C5:0.25 C5:0.25 C5:0.25 C5:0.25 A5:1.5 G5:0.5 E5:1", "D5:0.25 D5:0.25 D5:0.25 D5:0.25 B5:1.5 A5:0.5 G5:1", "E5:0.5 A5:0.5 C#6:1 B5:1 A5:1", "A5:1 R:3"]
for L_ in (GATEm, SEAT, RUN, RUN2, CHO_M, LOWJ, KUMO, UE, MACHI, UMI, UMI2, TSUBASA, HAYA, SAME, FINAL):
    assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in L_), L_
def lead(b, s): LEAD.bar(b, s)
GP = ("xx.x.xx.x.xx.xx.", "x.xx.x.xx.x.xx.x")

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "搭乗口":                                                      # 歌なしのフックを全員で → 高い所から下りてくる旋律
        lead(b, GATEm[i]); motif(b, i); arp(b, "0123"); gate(b, GP[i % 2]); roll(b); sub(b, "x-------x-------")
        dr(b, "four", i, crash_=i in (0, 4), fill="short" if i == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1)
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("待つ", "加速"):                                            # 待つ＝にせの立ち上げ（最後に静かへ落とす）／加速＝ほんとうの立ち上げ
        gate(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[min(3, i * 4 // L)], 64 + i)
        sub(b); roll(b, ("x-------x-------", "x---x---x---x---", ".xxx.xxx.xxx.xxx", ".xxx.xxx.xxx.xxx")[min(3, i * 4 // L)])
        if not (n == "待つ" and last): D.set(b, "X...X...X...X...", NO if i == 0 else ("....X.......X..." if i < L - 2 else "x.x.x.x.xxxxXXXX"), "..O...O...O...O.")
        if i == 0 or i == L // 2: FXB.add(b, 0, "riser", 4)
        if last and n == "待つ": FXB.add(b, 0, "down", 2)
        if n == "加速" and i >= 2: arp(b, "0123")
    elif n == "席":                                                        # 席に着く: 小節のまん中から入る句。あと乗りのハーフ
        lead(b, SEAT[i % 8]); gate(b, "x-------x-------", 64); roll(b, "x-------x-------") if i < 8 else roll(b, "x---x---x---x---"); sub(b)
        dr(b, "laid", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
        if i >= 8: arp(b, "0213", 76)
        if i % 4 == 2: motif(b, 1, keep={0, 6, 8, 9, 11})
    elif n in ("滑走路", "海の上"):                                         # 滑走路: 楽譜の旋律（同じ音を連打してから跳ぶ）。3・3・2
        lead(b, (RUN if (i // 4) % 2 == 0 else RUN2)[i % 4] if n == "滑走路" else (UMI if i < 8 else UMI2)[i % 4])
        motif(b, i, keep={0, 2, 6, 8, 12}); arp(b, "0123" if i % 2 == 0 else "0312"); roll(b); sub(b, "x-------x-------")
        dr(b, "tres" if i < 8 else "four", i, crash_=i in (0, 8), fill="cresc" if last else "short" if i % 4 == 3 else None)
        if i >= 8: gate(b, GP[i % 2])
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("離陸", "サビ", "サビ2"):                                    # 山: 4つ打ち・スーパーソウ・刻むパッド
        if n == "離陸": lead(b, CHO_M[i])
        elif n == "サビ": lead(b, LOWJ[i]) if i < 8 else lead(b, ("A4:0.5 F#5:1 E5:0.5 D5:0.5 C#5:0.5 A4:1", "E5:2 R:2")[i - 8])
        else: lead(b, SAME[i % 4]) if i < 8 else lead(b, FINAL[i - 8])
        end = n == "サビ2" and last
        if not end:
            saw(b); gate(b, GP[i % 2]); arp(b, "0123" if i % 2 == 0 else "3210"); roll(b); sub(b, "X-..X-..X-..X-.."); motif(b, i, keep={0, 2, 4, 8, 12})
            dr(b, "laid" if n == "離陸" else "four", i, crash_=i % 4 == 0, fill="toms" if (n != "サビ2" and last) else "short" if i % 4 == 3 else None)
        else:                                                               # 全員で1打して止まる
            chord_tracks(S, SAW, b, "x---------------", 67); chord_tracks(S, GATE, b, "x---------------", 66); BASS.bar(b, f"{N(root(b, 33))}:1 R:3"); SUB.bar(b, f"{N(root(b, 26))}:1 R:3")
            D.set(b, "X...............", "X...............", NO); D.cym(b, "C2:4!"); FXB.add(b, 0, "impact", 2)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
    elif n == "雲の中":                                                    # 雲の中: 低い音から6度跳ぶ。D#dim7 の半音
        lead(b, KUMO[i % 6]); arp(b, "0213", 70); roll(b, "x-x-x-x-x-x-x-x-"); sub(b, "x-------x-------"); gate(b, "x-------x-------", 64)
        dr(b, "tres", i, crash_=i == 0, fill="short" if i % 6 == 5 else None)
    elif n == "雲の上":                                                    # 雲の上: 借りた和音（F・G）。同じ音の連打から跳ぶ。ドラムはライドだけ
        lead(b, UE[i % 4]); chord_tracks(S, GATE, b, "x---------------", 65); saw(b, 64); sub(b)
        D.set(b, "X.........X.....", NO, NO)
        if i == 0: FXB.add(b, 0, "kira", 1)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ポーン":                                                    # シートベルトのサインが消える: チャイムの2つの音だけ
        if i == 0: CHIME.bar(b, "R:1 C#6:1.5 A5:1.5")
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "巡航":                                                      # ドロップ: 楽譜の右手を全部・1オクターブ上も
        motif(b, i); motif(b, i + 1, shift=12, keep={2, 4, 8, 12}) if i % 2 else None; arp(b, "0123"); gate(b, GP[i % 2]); saw(b); roll(b); sub(b, "X-..X-..X-..X-..")
        dr(b, "four", i, crash_=i in (0, 4, 8), fill="toms" if last else None)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
    elif n == "窓の下の町":                                                # 窓の下の町: 1拍早く食って入る。ドラムなし
        lead(b, MACHI[i]); chord_tracks(S, GATE, b, "x---------------", 65); arp(b, "0123", 76); sub(b)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "翼":                                                        # 静か: 高い所から下りてくる。ハーフ
        lead(b, TSUBASA[i]); gate(b, "x-------x-------", 64); sub(b); dr(b, "rim", i, fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "早口":                                                      # 語り・早口（楽器の）: 1小節の短い句をたたみかける
        lead(b, HAYA[i % 5]); arp(b, "0123" if i % 2 == 0 else "0312"); roll(b); sub(b, "x-------x-------"); gate(b, GP[i % 2])
        dr(b, "tres" if i < 5 else "four", i, crash_=i in (0, 5), fill="cresc" if last else None)
        if i == 5: FXB.add(b, 0, "riser", 4)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。トランス（132・イ長調・約4分29秒）。人間が作った楽譜（10:19 (2)。E5 をのばして G#4・A4 の連打へ下りる右手・F#m→Bm→D→E と D#dim の半音）を素材にした曲。"
          "10時19分発の飛行機の窓側の席。離陸して雲の上へ。シートベルトのサインが消えるチャイムだけの2小節がある。最後は全員で1打して止まる。形はくじ（種 1195）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"待つ": 0.0, "雲の上": 0.0, "ポーン": 5.0, "窓の下の町": -1.0, "翼": -0.5, "離陸": 1.0, "巡航": 1.8, "サビ": 1.0, "サビ2": 1.2}, swing=0.0, feel="tight", human=0.3)
