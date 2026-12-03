# HH-B「（仮）夜ふかしの合図」— 1分のスケッチ（仮）。Kawaii future bass × ヒップホップ。118・F ドリア → G ドリア。インスト（声なし）。
# 2026-12-03 人間「違うかな。耳に残る感じがしない。下書きのままは耳に残った」→ 案B（下書きのままの作り方を決まりにして、私が節を作る。旋律は写さない）
# 下書きのまま（sc_01_shitagaki.py）が耳に残った理由を、この曲の決まりにする:
#   1. 芯は「ジグザグに跳ぶ1小節の鍵盤の節」（2音の重ね・1オクターブ近い跳び）。曲の土台でずっと回し、間引いたり足したりして変える
#   2. 和音は2つだけを2小節ずつ行き来（Fm9 ⇄ B♭9。下書きのままは E ⇄ G#m）。サビだけ4つの和音
#   3. 主旋律はやさしく口ずさめる線（同じ音を少し並べて動く・8分と4分・休符で始まる）
#   4. 1音だけの合図（D6 の短い連打）
#   5. 光る音: ドリアの6度（D）。B♭9 の上でいつも鳴り、主旋律ものばす
#   6. 落ちついたノリ（118・はねは小さめ）。ドラムは人がたたいたように（あと乗り・ゴースト・強弱）。ドラムは前より小さめ
import sys, random, copy, json as _j
from cc4_lib import *
VOCAL = False
rnd = random.Random(1203)
VER = sys.argv[2] if len(sys.argv) > 2 else ""

S = Song("79", "yofukashi", "夜ふかしの合図（スケッチ・仮）", "Late-Night Signal", 118, 4, "F", "minor", "Kawaii future bass × ヒップホップ（1分のスケッチ・インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
V2 = ["Fm9", "Bb9"]; HK = ["Dbmaj9", "Cm7", "Fm9", "Bb9"]; HKG = ["Ebmaj9", "Dm7", "Gm9", "C9"]
S.scene("ふたつの和音", 2, "intro", V2)
S.scene("ノリが入る", 4, "verse", V2 * 2)
S.scene("やさしい旋律", 8, "verse", V2 * 4)
S.scene("止め", 2, "break", V2)
S.scene("合図のサビ", 8, "drop", HK * 2)
S.scene("ひと息", 1, "break", ["D7sus4"])
S.scene("一段上のサビ", 4, "drop", HKG)
S.scene("おわり", 1, "outro", ["Gm9"])
D = S.drumkit(); LY = Lyrics(S)
def key_of(b): return "G" if b >= S.sc("一段上のサビ")[0] or b == S.sc("ひと息")[0] else "F"

# ---------------- 音色 ----------------
LPf = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
OST = [S.track(f"鍵盤の節（DX7 のガラスの電子ピアノ・ジグザグ）{i + 1}", "keys", patch="kfbDxGlassEp", volume=0.058, pan=(0.1, 0.2, 0.28)[i], reverb=0.2, fx=[LPf(6500)]) for i in range(2)]
LH = [S.track(f"左手（古いアナログの鍵盤）{i + 1}", "keys", patch="kfbAnalogKeys", volume=0.05, pan=(-0.12, -0.05)[i], reverb=0.18, fx=[LPf(3200)]) for i in range(2)]
LEAD = S.track("やさしい旋律（声のようなシンセ）", "lead", patch="kfbMunchkinVox", volume=0.07, mono=True, pan=0.0, reverb=0.24, fx=[LPf(5600), DL(0.75, 0.12, 0.24)])
SIG = S.track("合図（D の短い連打）", "lead", patch="kfbFmBellPluck", volume=0.044, pan=-0.3, reverb=0.2, fx=[LPf(6000), DL(0.75, 0.2, 0.28)])
FILL = S.track("合いの手の早弾き（DX の電子ピアノ）", "keys", patch="surgeKeysDxEp", volume=0.05, mono=True, pan=0.22, reverb=0.2, fx=[LPf(6800)])
KFB = [S.track(f"KFB の和音（ポワン）{i + 1}", "pad", patch="kfbPowanChord", volume=0.02, pan=(-0.3, -0.12, 0.0, 0.12, 0.3)[i], reverb=0.15, duck=DUCK, fx=rack_supersaw(180, 4800)) for i in range(5)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.022, pan=(-0.3, 0.3, 0)[i], reverb=0.4, fx=[LPf(5000)]) for i in range(3)]
BASS = S.track("ベース（手で書いた線・ゴムのベース）", "bass", patch="kfbRubberBass", volume=0.07, pan=0, duck=0.2, fx=[LPf(1800)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.09, pan=0, duck=0.3)
B808 = S.track("808", "bass", patch="kfb808Slide", volume=0.066, pan=0, duck=0.25, fx=[LPf(2400)])
FX = S.track("効果音", "guitar", patch="kawaiiFx", volume=0.036, pan=0.05, reverb=0.3, modulate=False)
CLAP = S.track("指パッチンと手びょうし", "guitar", patch="kawaiiFx", volume=0.045, pan=0.1, reverb=0.16, modulate=False)

# ---------------- 鍵盤の節（この曲の芯。16分のマス → 音。+ は重ね）----------------
def M(d): return {k: [midi(x) for x in v.split("+")] for k, v in d.items()}
OSTF = {"Fm9": [M({0: "C5+F5", 1: "Ab5", 3: "G4", 4: "Eb5", 6: "D5", 7: "Bb4", 8: "C5+F5", 10: "Ab4", 11: "G5", 12: "Eb5", 14: "C5", 15: "D5"}),
                M({0: "C5+F5", 2: "Ab5", 3: "G4", 4: "Eb5", 7: "D5", 8: "C5+F5", 9: "C5", 11: "G5", 12: "Eb5", 13: "C5", 14: "D5"})],
        "Bb9": [M({0: "D5+F5", 1: "Ab5", 3: "C5", 4: "F5", 6: "D5", 7: "Bb4", 8: "C5+Ab5", 10: "F4", 11: "Bb5", 12: "F5", 13: "D5", 15: "C5"}),
                M({0: "D5+F5", 2: "Ab5", 3: "C5", 4: "F5", 7: "D5", 8: "C5+Ab5", 10: "F4", 11: "Bb5", 12: "F5", 14: "D5", 15: "Eb5"})]}
def ost(b, k, shift=0, keep=None, drop=()):
    ch = {"Gm9": "Fm9", "C9": "Bb9"}.get(S.chords[b], S.chords[b]); m = OSTF.get(ch, OSTF["Fm9"])[k % 2]; ons = sorted(o for o in m if (keep is None or o in keep) and o not in drop)
    for j, t in enumerate(OST):
        out, pos = [], 0
        for q, o in enumerate(ons):
            nx = ons[q + 1] if q + 1 < len(ons) else 16
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            notes = m[o]; out.append(f"{N(notes[j] + shift)}:{(nx - o) / 4:g}" if j < len(notes) else f"R:{(nx - o) / 4:g}"); pos = nx
        if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
        t.bar(b, " ".join(out))
def lh(b, k):
    r = low_root(S.chords[b], 41); v = sorted(voice(S.chords[b], 55, 2))
    LH[0].bar(b, (f"{N(r)}:1.5 {N(r)}:0.5 R:0.5 {N(r + 7)}:1.5", f"{N(r)}:2.5 {N(v[1])}:0.5 R:1")[k % 2])
    if k % 2 == 0: LH[1].bar(b, f"R:2 {N(v[0])}:1 R:1")
SIGP = ["R:2.5 D6:0.25 R:0.25 D6:0.25 D6:0.25 R:0.5", "R:0.75 D6:0.25 R:2 D6:0.25 D6:0.25 R:0.5", "R:2.5 D6:0.25 R:0.25 D6:0.25 D6:0.25 D6:0.25 R:0.25", "R:4"]
def sig(b, k, shift=0):
    s = SIGP[k % 4]; SIG.bar(b, " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + shift)}:{t.split(':')[1]}" for t in s.split()))

# ---------------- 旋律（音はそのまま。G ドリアでは +2）----------------
VERSE = ["R:0.5 C5:0.5 C5:0.25 C5:0.75 Eb5:0.5 R:0.5 C5:0.5 Bb4:0.5", "Ab4:1.5 R:0.5 F4:0.5 Ab4:1.5",
         "R:0.5 C5:0.5 C5:0.25 C5:0.75 F5:0.5 R:0.5 Eb5:0.5 C5:0.5", "D5:2 R:0.5 C5:0.5 Bb4:0.5 C5:0.5",
         "R:0.5 F5:0.5 F5:0.25 F5:0.75 Ab5:0.5 R:0.5 G5:0.5 F5:0.5", "D5:1.5 R:0.5 Eb5:0.5 F5:1.5",
         "R:0.5 Eb5:0.5 D5:0.25 C5:0.75 Bb4:0.5 R:0.5 C5:0.5 D5:0.5", "C5:3 R:1"]
HOOK = ["F5:0.75 Ab5:0.25 R:0.5 C6:1 Bb5:0.5 Ab5:1", "G5:1.5 Eb5:0.5 R:0.5 G5:0.5 Bb5:1",
        "F5:0.75 Ab5:0.25 R:0.5 C6:1 Eb6:0.5 C6:1", "D6:2 C6:0.5 Bb5:0.5 Ab5:0.5 Bb5:0.5"]
def put(tr, b, s, shift=0):
    tot = sum(float(t.split(":")[1]) for t in s.split()); assert abs(tot - 4) < 1e-6, (b, s)
    tr.bar(b, " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + shift)}:{t.split(':')[1]}" for t in s.split()))

# ---------------- 人がたたいたようなドラム（hh_hook.py と同じ書き方）----------------
DG = {
 "boom": [dict(k="X.......x.x.....", s="....X..g.g..X...", h="A.h.A.hsA.h.A.hO"), dict(k="X..x......x..x..", s="....X.g.....X.g.", h="A.hsA.h.A.hsA.h.")],
 "boom2": [dict(k="X.......x.x...x.", s="....X..g.g..X..g", h="AshsAshsAshsAshO"), dict(k="X..x......x..x..", s="..g.X.g.....X.gg", h="AshsAshsAshsAshs")],
 "half": [dict(k="X.....x...x.....", s="........X......g", h="A.h.A.h.A.h.A.h."), dict(k="X.........x..x..", s="......g.X.......", h="A.h.A.h.A.hsA.hO")],
 "stop": [dict(k="X" + NO[1:], s=NO, h=NO, c=1)], "end": [dict(k="X" + NO[1:], s=NO, h=NO, c=1)],
}
VEL = {"k": {"X": 108, "x": 86}, "s": {"X": 116, "x": 98, "g": 38}, "h": {"A": 80, "h": 56, "s": 40, "O": 70}}
SW8, SW16 = 0.3, 0.15
EV = {"kick": [], "snare": [], "hihat": [], "crash": []}
def drums(b, mode, vs, fill=False):
    g = DG[mode][b % len(DG[mode])]
    for lane, part in (("k", "kick"), ("s", "snare"), ("h", "hihat")):
        pat = g[lane]
        if fill and lane == "s": pat = pat[:12] + "gxxX"
        for p, c in enumerate(pat):
            if c == ".": continue
            t = p / 4 + (SW8 / 6 if p % 4 == 2 else 0) + (SW16 / 12 if p % 2 == 1 else 0)
            t += 0.02 if (part == "snare" and c in "Xx") else (-0.006 + rnd.gauss(0, 0.004) if part == "snare" else (-0.005 + rnd.gauss(0, 0.007) if part == "hihat" else rnd.gauss(0, 0.004)))
            v = VEL[lane][c] * (0.82 + 0.18 * vs) + rnd.gauss(0, 5)
            EV[part].append((b * 4 + max(0.0, t), max(18, min(140, round(v))), "*" if c == "O" else ""))
    if g.get("c"): EV["crash"].append((b * 4, round(112 * vs), ""))
def drum_tokens(evs, total, name="x"):
    evs.sort(); out = []; t = 0.0
    for q, (st, v, mk) in enumerate(evs):
        if st < t - 1e-4: continue
        if st > t + 1e-4: out.append(f"R:{st - t:.4f}")
        nx = evs[q + 1][0] if q + 1 < len(evs) else total; d = max(0.02, min(nx - st, 1.0)); out.append(f"{name}:{d:.4f}{mk}%{v}"); t = st + d
    if t < total - 1e-4: out.append(f"R:{total - t:.4f}")
    return " ".join(out)
BL = {"Fm9": ["F1:0.75 R:0.25 F2:0.25 R:0.5 Eb2:0.25 R:0.25 C2:0.5 R:0.25 Ab1:0.5 Bb1:0.5", "F1:0.75 R:0.25 F2:0.25 R:0.5 Eb2:0.25 R:0.25 C2:0.5 R:0.75 G1:0.5"],
      "Bb9": ["Bb0:1 R:0.5 Bb1:0.25 R:0.25 D2:0.5 F2:0.25 R:0.25 Ab1:0.5 G1:0.5", "Bb0:1 R:0.5 Bb1:0.25 R:0.25 D2:0.5 R:0.5 C2:0.25 D2:0.25 Eb2:0.5"],
      "Dbmaj9": ["Db1:1.5 R:0.5 Ab1:0.5 Db2:0.5 R:0.5 C2:0.5"], "Cm7": ["C1:1.5 R:0.5 G1:0.5 C2:0.5 Bb1:0.5 G1:0.5"],
      "Fm9#": ["F1:1.5 R:0.5 C2:0.5 F2:0.5 Eb2:0.5 C2:0.5"], "Bb9#": ["Bb0:1.5 R:0.5 F1:0.5 Ab1:0.5 Bb1:1"]}
def hbass(b, k, hook=False, shift=0):
    ch = S.chords[b]; key = {"Ebmaj9": "Dbmaj9", "Dm7": "Cm7", "Gm9": "Fm9", "C9": "Bb9"}.get(ch, ch)
    if hook and key in ("Fm9", "Bb9"): key += "#"
    s_ = BL[key][k % len(BL[key])]; put(BASS, b, s_, shift)
def bass_kick(b, mode):
    g = DG[mode][b % len(DG[mode])]; r = low_root(S.chords[b], 33); hits = [p for p, c in enumerate(g["k"]) if c != "."]; out = []; t = 0
    for q, p in enumerate(hits):
        nx = hits[q + 1] if q + 1 < len(hits) else 16
        if p > t: out.append(f"R:{(p - t) / 4:g}")
        n = r + (12 if (p % 4 != 0 and q % 2 == 1) else 0); L = max(1, int((nx - p) * 0.7)); out.append(f"{N(n)}:{L / 4:g}"); t = p + L
    if t < 16: out.append(f"R:{(16 - t) / 4:g}")
    BASS.bar(b, " ".join(out))
HITS = {}
def hit(tr, b, at, key, L): HITS.setdefault(id(tr), (tr, {}))[1].setdefault(b, []).append((at, key, L))
def flush():
    for tr, Hh in HITS.values():
        for b, hs in Hh.items():
            out, t = [], 0.0
            for at, k, L in sorted(hs):
                if at < t - 1e-6: continue
                if at > t + 1e-6: out.append(f"R:{at - t:g}")
                L = min(L, 4 - at); out.append(f"{k}:{L:g}"); t = at + L
            if t < 4 - 1e-6: out.append(f"R:{4 - t:g}")
            tr.bar(b, " ".join(out))
def run_down(b, at, beats, shift=0):
    """合いの手: F ドリアの5音（F Ab Bb C Eb）を6連で駆け下りる。半音下から滑りこむ"""
    pent = [m for m in range(62, 94) if (m - 65 - shift) % 12 in (0, 3, 5, 7, 10)]; top = pent[-1]; n = int(beats * 6)
    ev = [(top - 1, 1 / 12), (top, 1 / 12)] + [(pent[-2 - q], 1 / 6) for q in range(n - 1)]
    s = f"R:{at:g} " + " ".join(f"{N(m)}:{x:.6f}" for m, x in ev); rest = 4 - at - sum(x for _, x in ev)
    FILL.bar(b, s + (f" R:{rest:.6f}" if rest > 1e-3 else ""))

# ---------------- 書く ----------------
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); sh = 2 if key_of(b) == "G" else 0
    if n == "ふたつの和音":                                        # 鍵盤の節だけ（ドラムなし）。2小節めから合図
        ost(b, i, keep=None if i else {0, 1, 3, 4, 6, 7, 8}); lh(b, i); SUB.bar(b, f"{N(low_root(S.chords[b], 26))}:4")
        if i == 1: sig(b, 0); hit(CLAP, b, 3, FXK["snap"], 0.5)
    elif n == "ノリが入る":                                          # ドラムとベースが入る。まだ旋律はなし
        drums(b, "boom", 0.82 + 0.04 * i, fill=i == 3); hbass(b, i); ost(b, i); lh(b, i); sig(b, i)
        if i == 0: FX.bar(b, f"{FXK['impact']}:1.5 R:2.5")
    elif n == "やさしい旋律":                                        # 口ずさめる旋律。節は間引いて旋律の場所を空ける
        drums(b, "boom", 0.9, fill=i == 7); hbass(b, i); lh(b, i); put(LEAD, b, VERSE[i])
        ost(b, i, drop=(4, 6, 12, 14) if i % 2 == 0 else (11, 12)); sig(b, i + 2) if i % 4 == 3 else None
        if i == 0: chord_tracks(S, PAD, b, "x---------------", 62)
    elif n == "止め":                                                # 全員が1拍めで止まり、鍵盤の節だけが残る → 早弾き
        drums(b, "stop" if i == 0 else "half", 0.85); ost(b, i, keep={0, 1, 3, 4, 6, 7, 8, 10, 11} if i == 0 else None)
        BASS.bar(b, f"{N(low_root(S.chords[b], 33))}:0.5 R:3.5" if i == 0 else f"{N(low_root(S.chords[b], 33))}:2 R:2")
        if i == 1: run_down(b, 2.0, 2.0); FX.bar(b, f"R:2 {FXK['riser']}:2")
        else: sig(b, 0)
    elif n in ("合図のサビ", "一段上のサビ"):                         # サビ: 和音が4つになる。KFB のドロップ（半分の速さ）
        drums(b, "half" if i % 8 < 4 and n == "合図のサビ" else "boom2", 1.0, fill=i % 4 == 3)
        pump_chords(S, KFB, b, ("x-------x--x----", "x-----x---x-----")[i % 2], 60)
        hbass(b, i, hook=True, shift=sh); SUB.bar(b, grid("x-------x-------", lambda q: low_root(S.chords[b], 26)))
        put(LEAD, b, HOOK[i % 4], sh); sig(b, i, sh)
        ost(b, i, shift=sh, drop=(2, 3, 9, 10)) if S.chords[b] in ("Fm9", "Bb9", "Gm9", "C9") else chord_tracks(S, OST, b, "x..x..x...x..x..", 72)   # 芯の節はサビでも回る
        if i % 4 == 0: chord_tracks(S, PAD, b, "x---------------", 62)
        for at in (1, 3): hit(CLAP, b, at + 0.015, FXK["clap"], 0.5)
        if i == 0: FX.bar(b, f"{FXK['impact']}:2 R:2")
        if i == 3 and n == "合図のサビ": run_down(b, 3.0, 1.0)
    elif n == "ひと息":                                              # 1拍の無音 → 2半音上へ
        put(LEAD, b, "R:1 A5:0.5 Bb5:0.5 C6:2"); FX.bar(b, f"R:1 {FXK['riser']}:3"); lh(b, 0)
    elif n == "おわり":
        drums(b, "end", 1.0); pump_chords(S, KFB, b, "x---------------", 60); put(LEAD, b, "G5:2 R:2"); SUB.bar(b, f"{N(low_root('Gm9', 26))}:2 R:2")
        SIG.bar(b, "R:1 E6:0.25 R:0.25 E6:0.25 R:2.25")                       # 合図を最後に1回だけ
flush()
S.fade_out = 0
S.desc = ("仮: 1分のスケッチ（インスト・声なし）。Kawaii future bass × ヒップホップ・118・F ドリア → G ドリア。下書きのままの作り方（ジグザグの鍵盤の節・2つの和音の行き来・"
          "やさしい主旋律・1音の合図・光る音）を決まりにして作った。旋律は写していない")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"合図のサビ": 1.5, "一段上のサビ": 2.0, "ひと息": 1.0, "おわり": 2.0}, swing=SW16, feel="laidback", human=0.2, kick=0.72)
js = _j.load(open(sys.argv[1])); js["swing"] = SW8
ref = {p["instrument"]: p for p in _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "drum-refs", "prog100-naked.json")))["parts"]}
js["parts"] = [p for p in js["parts"] if not (p["instrument"] in ("kick", "snare", "hihat", "tom", "crash") and p["notes"].startswith("g:"))]
for part, nm_ in (("kick", "x"), ("snare", "x"), ("hihat", "x"), ("crash", "C2")):
    if not EV[part]: continue
    p = copy.deepcopy(ref[part]); p["role"] = {"kick": "キック（人のノリ）", "snare": "スネア（人のノリ）", "hihat": "ハイハット（人のノリ）", "crash": "シンバル"}[part]
    p["notes"] = drum_tokens(EV[part], S.nb * 4, nm_); p["volume"] = round(p["volume"] * 0.85, 4); p["human"] = 0.15; p.pop("push", None); js["parts"].append(p)
_j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
