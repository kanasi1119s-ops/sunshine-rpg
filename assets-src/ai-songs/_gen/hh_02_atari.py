# HH 02「当たりが出たらもう1本」（仮）One More If You Win — インスト。Kawaii future bass × ヒップホップ（シャッフル）。124・B♭ → D♭（+3）。約4分20秒。
# 2026-12-03 人間「kawaiifutureベースでヒップホップ。テンポ120、シャッフルビート、転調、キーボードの早弾き」→ HH01・スケッチ・フック20個は「耳に残らない」。
#   人間が耳に残った曲として挙げた9曲（7色シグナル・愛してるゲーム・消灯ランデブー・深夜2時のメロンソーダ・カーテンのない朝・透過率100%・
#   コインランドリー・ディスコ・三時二分の白い天井・スヌーズ10回目）の作り方を読み、共通点をこの曲の決まりにした:
#   1. 物語の中の「物の音」が節になり、曲の中で何度も形を変えて戻ってくる（ここでは自販機のルーレット）
#   2. 4〜5分の中でその節が何度も戻る（ルーレットは4回。止まる音が毎回1つずつ上がる: C → D → E♭（1つずれ）→ F でそろう）
#   3. はっきり止まる瞬間（ルーレットが止まる・3回めのあとの1小節の無音）
#   4. 手本は同じ注文の「消灯ランデブー」: 音を少なく・間を大きく・2つの楽器の掛け合い
#   「作ってみて」（表: 夜の自販機の前、ルーレットが回るたびに数字がそろっていき、4回めでそろって当たり → 転調。最後はもう1本を2人で分ける）
# フック: ルーレットの止まる音から生まれた4音（同じ音2つ → 6度上へ跳ぶ → 1つ戻る）。ピアノ（主役）と矩形波（ルーレットの表示）の呼びかけと答え。
# 和音: Aメロは2つだけ（E♭maj9 ⇄ Dm11 を2小節ずつ。E♭ の上の A＝リディアの光る音）。サビは Gm9 → E♭maj9 → Dm7 → F7sus4。
# ドラム: 人がたたいたように（スネアのあと乗り・ゴースト・ハットの強弱とずれ）。HH01 より小さく（人間「ドラムの音が少しだけ大きい」）。
import sys, random, copy, json as _j
from cc4_lib import *
VOCAL = False
rnd = random.Random(2026)

S = Song("82", "atari", "当たりが出たらもう1本（仮）", "One More If You Win", 124, 4, "Bb", "major", "Kawaii future bass × ヒップホップ（シャッフル・インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
VAMP = ["Ebmaj9", "Ebmaj9", "Dm11", "Dm11"]; HOOK = ["Gm9", "Ebmaj9", "Dm7", "F7sus4"]; BRI = ["Cm9", "F13", "Bbmaj9", "Gm9"]
VAMP3 = ["Gbmaj9", "Gbmaj9", "Fm11", "Fm11"]; HOOK3 = ["Bbm9", "Gbmaj9", "Fm7", "Ab7sus4"]
SCN = [("自販機の前", 8, "intro", VAMP), ("1回め", 2, "break", ["F7sus4", "F7sus4"]), ("Aメロ1", 16, "verse", VAMP), ("サビ1", 8, "chorus", HOOK),
       ("間奏", 8, "solo", VAMP), ("2回め", 2, "break", ["F7sus4", "F7sus4"]), ("Aメロ2", 8, "verse", VAMP), ("サビ2", 16, "chorus", HOOK),
       ("3回め", 4, "break", ["Cm9", "F7sus4", "F7sus4", "F7sus4"]), ("もう一回だけ", 12, "bridge", BRI), ("4回め", 2, "break", ["Ab7sus4", "Ab7sus4"]),
       ("当たり", 8, "chorus", HOOK3), ("Aメロ3", 8, "verse", VAMP3), ("サビ4", 16, "chorus", HOOK3), ("ふたりで分ける", 12, "outro", ["Gbmaj9", "Fm11", "Ebm9", "Ab7sus4"]),
       ("最後のルーレット", 4, "outro", ["Gbmaj9", "Gbmaj9", "Dbmaj9", "Dbmaj9"])]
for n, L, k, chs in SCN: S.scene(n, L, k, (chs * (L // len(chs) + 1))[:L])
D = S.drumkit(); LY = Lyrics(S)
M4 = S.sc("4回め")[0]
def sh(b): return 3 if b >= M4 + 2 else 0                                          # 当たりのあとは +3（D♭）
def ok_scale(b): t = (10 + sh(b)) % 12; return {(t + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)}

# ---------------- 音色 ----------------
LPf = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
PIANO = S.track("ピアノ（主役・右手）", "piano", mono=True, volume=0.11, pan=0.06, reverb=0.2, sustain=0.5)
RUN = S.track("ピアノ（早弾き）", "piano", mono=True, volume=0.085, pan=0.14, reverb=0.2, sustain=0.4)
SQ = S.track("ルーレットの表示（矩形波）", "lead", patch="kfbSquarePluck", volume=0.05, mono=True, pan=-0.22, reverb=0.2, fx=[LPf(5600), DL(0.75, 0.16, 0.26)])
PIRO = S.track("ピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.04, pan=0.28, reverb=0.2, fx=[LPf(5800), DL(0.75, 0.24, 0.32)])
EP = [S.track(f"FM の電子ピアノ（左手）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.04, pan=(-0.18, -0.05, 0.1)[i], reverb=0.18, fx=[LPf(4200)]) for i in range(3)]
KFB = [S.track(f"KFB の和音（しゃくって入る）{i + 1}", "pad", patch="kfbScoopChord", volume=0.019, pan=(-0.3, -0.12, 0.0, 0.12, 0.3)[i], reverb=0.15, duck=DUCK, fx=rack_supersaw(180, 4600)) for i in range(5)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.02, pan=(-0.3, 0.3, 0)[i], reverb=0.4, fx=[LPf(4200)]) for i in range(3)]
SUB = S.track("ベース（低い正弦波）", "bass", patch="kfbSub", volume=0.085, pan=0, duck=0.3)
BSQ = S.track("ベース（あたたかい矩形波）", "bass", patch="surgeBassWarmSquare", volume=0.055, pan=0, duck=0.2, fx=[LPf(1500)])
HUM = S.track("自販機のブーン", "bass", patch="surgeBassWarmSquare", volume=0.028, pan=0, fx=[LPf(320)])
VX = S.track("自販機の音（コイン・缶）", "guitar", patch="kfbVinylFx", volume=0.055, pan=0.1, reverb=0.16, modulate=False)
FX = S.track("効果音", "guitar", patch="kawaiiFx", volume=0.036, pan=-0.05, reverb=0.3, modulate=False)
CLAP = S.track("手びょうし", "guitar", patch="kawaiiFx", volume=0.042, pan=0.08, reverb=0.16, modulate=False)

# ---------------- 道具 ----------------
def put(tr, b, s, t=0):
    tot = sum(float(x.split(":")[1]) for x in s.split()); assert abs(tot - 4) < 1e-3, (tr.role, b, tot, s)
    tr.bar(b, " ".join(x if x.startswith("R") else f"{N(midi(x.split(':')[0]) + t)}:{x.split(':')[1]}" for x in s.split()))
def tones(b, lo, hi): pcs = chord_pcs(S.chords[b]); return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def comp(b, pat, center=58): chord_tracks(S, EP, b, pat, center)
def pad(b): chord_tracks(S, PAD, b, "x---------------", 62)
def kfb(b, pat): pump_chords(S, KFB, b, pat, 60)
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
EVT = {}
def ev(tr, t_abs, m, L): EVT.setdefault(id(tr), (tr, []))[1].append((t_abs, m, L))
def flush_ev():
    """小節をまたぐ細かい音（ルーレット）を、小節ごとの書き方に直す"""
    for tr, es in EVT.values():
        es.sort(); bars = {}
        for t, m, L in es:
            b = int(t // 4); at = t - b * 4; L = min(L, 4 - at)
            if L >= 0.01: bars.setdefault(b, []).append((at, m, L))
        for b, hs in bars.items():
            out, t = [], 0.0
            for at, m, L in hs:
                if at < t - 1e-6: continue
                if at > t + 1e-6: out.append(f"R:{at - t:.5f}")
                out.append(f"{N(m)}:{L:.5f}"); t = at + L
            if t < 4 - 1e-6: out.append(f"R:{4 - t:.5f}")
            tr.bar(b, " ".join(out))

# ---------------- ルーレット（この曲の芯）----------------
def roulette(b0, nbars, stop, shift=0, spin_end=None):
    """矩形波の表示が4つの数字（音）を回り、だんだん遅くなって stop の音で止まる。ピアノが止まった音を受けとる。spin_end=None なら止まらない"""
    dig = [70, 74, 77, 81]; total = nbars * 4; t = 0.0; k = 0; seq = []
    while True:
        u = t / total; gap = 0.125 + (0.9 * u ** 2.2 if spin_end is not False else 0.0)
        if t + gap > total - (1.0 if spin_end is not False else 0): break
        seq.append((t, dig[k % 4] + 12 + shift, min(gap, 0.25))); t += gap; k += 1
    for tt, m, L in seq: ev(SQ, b0 * 4 + tt, m, L)
    if spin_end is not False:
        ev(SQ, b0 * 4 + total - 1.0, stop + 12 + shift, 1.0); ev(PIANO, b0 * 4 + total - 1.0, stop + shift, 1.0)

# ---------------- 旋律（音はそのまま書く。D♭ では +3）----------------
VERSE = ["R:0.5 Bb4:0.25 Bb4:0.25 G5:0.75 F5:0.5 R:0.5 D5:0.5 Eb5:0.75", "R:0.5 A4:0.5 Bb4:0.5 C5:0.5 D5:1.5 R:0.5",
         "R:0.5 A4:0.25 A4:0.25 F5:0.75 D5:0.5 R:0.5 C5:0.5 D5:0.75", "C5:0.5 A4:0.5 G4:1 R:2",
         "R:0.5 Bb4:0.25 Bb4:0.25 G5:0.75 F5:0.5 R:0.5 D5:0.5 Eb5:0.75", "R:0.5 A4:0.5 Bb4:0.5 C5:0.5 D5:1.5 R:0.5",
         "R:0.5 A4:0.25 A4:0.25 F5:0.75 G5:0.5 R:0.5 A5:0.5 F5:0.75", "G5:0.5 F5:0.5 D5:1 R:2"]
HK = ["F5:0.25 F5:0.25 D6:0.75 C6:0.5 R:0.25 Bb5:0.5 A5:0.5 G5:1", "Eb5:0.25 Eb5:0.25 C6:0.75 Bb5:0.5 R:0.25 G5:0.5 A5:0.5 F5:1",
      "D5:0.25 D5:0.25 Bb5:0.75 A5:0.5 R:0.25 F5:0.5 G5:0.5 A5:1", "Bb5:0.75 A5:0.25 G5:0.5 F5:0.5 R:2",
      "F5:0.25 F5:0.25 D6:0.75 C6:0.5 R:0.25 Bb5:0.5 A5:0.5 G5:1", "Eb5:0.25 Eb5:0.25 C6:0.75 Bb5:0.5 R:0.25 G5:0.5 A5:0.5 F5:1",
      "D5:0.25 D5:0.25 D6:0.75 C6:0.5 R:0.25 Bb5:0.5 A5:0.5 F5:1", "Bb5:1.5 A5:0.5 R:2"]
CALL = ["F6:0.25 F6:0.25 D7:0.75 R:2.75", "Eb6:0.25 Eb6:0.25 C7:0.75 R:2.75", "D6:0.25 D6:0.25 Bb6:0.75 R:2.75", "R:4"]      # 矩形波がフックの頭だけ先に言う（ルーレットの表示）
BRIDGE = ["R:1 G5:0.5 Bb5:0.5 Eb6:1.5 R:0.5", "R:0.5 F5:0.5 A5:0.5 C6:0.5 Eb6:1 D6:1", "R:1 F5:0.5 A5:0.5 D6:1.5 R:0.5", "Bb5:0.5 A5:0.5 G5:0.5 F5:0.5 D5:2"]

def run_down(b, at, beats, t=0):
    """ピアノの早弾き: 長調の5音音階を6連で駆け下りる（半音下から滑りこむ）"""
    ton = 58 + t; pent = [m for m in range(64, 96) if (m - ton) % 12 in (0, 2, 4, 7, 9)]; top = pent[-1]; n = int(beats * 6)
    evs = [(top - 1, 1 / 12), (top, 1 / 12)] + [(pent[-2 - q], 1 / 6) for q in range(n - 1)]
    s = (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:{x:.5f}" for m, x in evs); rest = 4 - at - sum(x for _, x in evs)
    RUN.bar(b, s + (f" R:{rest:.5f}" if rest > 1e-3 else ""))
def run_up(b, at, beats):
    """ピアノの早弾き: 和音の音を6連で駆け上がる"""
    ts = [m for m in tones(b, 62, 98)][:int(beats * 6)]
    s = (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:{1 / 6:.5f}" for m in ts); rest = 4 - at - len(ts) / 6
    RUN.bar(b, s + (f" R:{rest:.5f}" if rest > 1e-3 else ""))
def piro(b, at=2.0): pirorin(PIRO, S, b, 74 + sh(b), 98, n=8, at=at, k=b)

# ---------------- ベース（手で書く・キックと合わせる）----------------
BL = {"Ebmaj9": ["Eb1:0.75 R:0.25 Eb2:0.25 R:0.75 Bb1:0.5 R:0.25 G1:0.25 R:0.5 Bb1:0.5", "Eb1:1 R:0.5 Bb1:0.25 Eb2:0.25 R:1 D2:0.5 Bb1:0.5"],
      "Dm11": ["D1:0.75 R:0.25 D2:0.25 R:0.75 A1:0.5 R:0.25 F1:0.25 R:0.5 A1:0.5", "D1:1 R:0.5 A1:0.25 D2:0.25 R:1 C2:0.5 A1:0.5"]}
def bass(b, k):
    """矩形波のベースは手で書いた線。低い正弦波は同じリズムで根音だけ（2つのベースを重ねる）"""
    ch = S.chords[b]; base = {"Gbmaj9": "Ebmaj9", "Fm11": "Dm11"}.get(ch, ch)
    if base in BL: put(BSQ, b, BL[base][k % 2], 3 if ch != base else 0)
    else:
        r = low_root(ch, 33); f5 = r + 7; o = r + 12
        BSQ.bar(b, (f"{N(r)}:0.75 R:0.25 {N(o)}:0.25 R:0.25 {N(r)}:0.5 R:0.5 {N(f5)}:0.5 R:0.5 {N(o)}:0.5", f"{N(r)}:1 R:0.5 {N(f5)}:0.25 {N(o)}:0.25 R:1 {N(f5)}:0.5 {N(r)}:0.5")[k % 2])
    lr = low_root(ch, 26); toks = BSQ.ev and None
    src = [e for e in BSQ.ev if b * 4 <= e[0] < b * 4 + 4]; out = []; t = b * 4.0
    for st, L, nn in sorted(src):
        if st > t + 1e-6: out.append(f"R:{st - t:g}")
        out.append(f"{N(lr)}:{L:g}"); t = st + L
    if t < b * 4 + 4 - 1e-6: out.append(f"R:{b * 4 + 4 - t:g}")
    SUB.bar(b, " ".join(out))

# ---------------- 人がたたいたようなドラム ----------------
DG = {
 "kickhat": [dict(k="X.......X.......", s=NO, h="A.h.A.h.A.h.A.h.")],
 "groove": [dict(k="X.....x.x.....x.", s="....X..g.g..X..g", h="A.hsA.hsA.hsA.hO"), dict(k="X..x......X..x..", s="....X.g.....X.g.", h="A.h.A.hsA.h.A.hs")],
 "groove2": [dict(k="X.....x.x.x.....", s="....X..g....X.gg", h="AshsAshsAshsAshO"), dict(k="X..x..x...X..x..", s="..g.X..g..g.X...", h="AshsAshsAshsAshs")],
 "half": [dict(k="X.....x...x.....", s="........X......g", h="A.h.A.h.A.h.A.h."), dict(k="X.........x..x..", s="......g.X.......", h="A.h.A.h.A.hsA.hO")],
 "double": [dict(k="X.....x.x.....x.", s="....X..g....X..g", h="AsssAsssAsssAsss"), dict(k="X..x......x.x...", s="....X.g.....X.gg", h="AsssAsssAsssAsOs")],
 "stop": [dict(k="X" + NO[1:], s="X" + NO[1:], h=NO, c=1)], "crash": [dict(k="X" + NO[1:], s=NO, h=NO, c=1)],
}
VEL = {"k": {"X": 108, "x": 86}, "s": {"X": 116, "x": 98, "g": 38}, "h": {"A": 80, "h": 56, "s": 40, "O": 70}}
SW8, SW16 = 0.4, 0.2
EVD = {"kick": [], "snare": [], "hihat": [], "crash": []}
def drums(b, mode, vs, fill=False, crash=False, cut=None):
    g = DG[mode][b % len(DG[mode])]
    for lane, part in (("k", "kick"), ("s", "snare"), ("h", "hihat")):
        pat = g[lane]
        if fill and lane == "s": pat = pat[:12] + "gxxX"
        if crash and lane == "h": pat = "." + pat[1:]
        for p, c in enumerate(pat):
            if c == ".": continue
            t = p / 4 + (SW8 / 6 if p % 4 == 2 else 0) + (SW16 / 12 if p % 2 == 1 else 0)
            t += 0.02 if (part == "snare" and c in "Xx") else (-0.006 + rnd.gauss(0, 0.004) if part == "snare" else (-0.005 + rnd.gauss(0, 0.007) if part == "hihat" else rnd.gauss(0, 0.004)))
            if cut is not None and t >= cut: continue
            v = VEL[lane][c] * (0.8 + 0.2 * vs) + rnd.gauss(0, 5)
            EVD[part].append((b * 4 + max(0.0, t), max(18, min(140, round(v))), "*" if c == "O" else ""))
    if g.get("c") or crash: EVD["crash"].append((b * 4, round(110 * vs), ""))
def R_(x):
    out = []
    while x > 1e-4: d = min(x, 32.0); out.append(f"R:{d:.4f}"); x -= d                    # 長い休みは 32拍ずつに分ける（読めない長さがある）
    return " ".join(out)
def drum_tokens(evs, total, name="x"):
    evs.sort(); out = []; t = 0.0
    for q, (st, v, mk) in enumerate(evs):
        if st < t - 1e-4: continue
        if st > t + 1e-4: out.append(R_(st - t))
        nx = evs[q + 1][0] if q + 1 < len(evs) else total; d = max(0.02, min(nx - st, 1.0)); out.append(f"{name}:{d:.4f}{mk}%{v}"); t = st + d
    if t < total - 1e-4: out.append(R_(total - t))
    return " ".join(out)

# ---------------- 書く ----------------
COMPP = ("x.....x...x.....", "..x.....x..x....", "x.....x.....x...", "...x....x.....x.")
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); t = sh(b); last = i == L - 1
    if n == "自販機の前":                                     # ブーン → コイン → 電子ピアノの2つの和音 → ピアノがフックのかけらを小さく
        HUM.bar(b, f"{N(39)}:4"); comp(b, COMPP[i % 4] if i >= 2 else "x-------x-------"); pad(b) if i % 4 == 0 else None
        SUB.bar(b, f"{N(low_root(S.chords[b], 26))}:4") if i < 6 else bass(b, i)
        if i == 1: hit(VX, b, 1.0, "E5", 1.0)
        if i >= 4: put(PIANO, b, VERSE[(i - 4) % 2] if i < 6 else ("F5:0.25 F5:0.25 D6:0.75 R:2.75", "Eb5:0.25 Eb5:0.25 C6:0.75 R:2.75")[i % 2])
        if i >= 6: drums(b, "kickhat", 0.7, fill=i == 7)
    elif n in ("1回め", "2回め", "3回め", "4回め"):            # ルーレット: 止まる音が毎回1つずつ上がる（はずれ・おしい・1つずれ・当たり）
        if i == 0:
            nb_ = 4 if n == "3回め" else 2; stop = {"1回め": 72, "2回め": 74, "3回め": 75, "4回め": 77}[n]
            roulette(b, 2, stop, 0, None); hit(VX, b, 0.0, "E5", 1.0) if n != "4回め" else None
            drums(b, "stop", 0.9) if n == "1回め" else drums(b, "half" if n != "4回め" else "double", 0.82 if n != "4回め" else 0.95)
        elif not (n == "3回め" and i >= 2):
            drums(b, "half" if n != "4回め" else "double", 0.8 if n != "4回め" else 1.0, fill=n == "4回め")
        if n == "3回め" and i == 2: HUM.bar(b, "R:4")                         # 1つずれて止まる → 1小節の無音（間）
        elif n == "3回め" and i == 3: HUM.bar(b, f"R:1 {N(39)}:3"); hit(VX, b, 3.0, "E5", 1.0)      # もう1枚コインを入れる
        else:
            comp(b, "x---------------" if i == 0 else "x-------x-------"); SUB.bar(b, f"{N(low_root(S.chords[b], 26))}:4")
        if n == "4回め" and i == 1: piro(b, 2.0); FX.bar(b, f"R:3 {FXK['impact']}:1")
        if n == "1回め" and i == 1: FX.bar(b, f"R:3 {FXK['down']}:1")
    elif n.startswith("Aメロ"):                              # Aメロ: 2つの和音。ピアノのやさしい旋律
        g = "groove" if n != "Aメロ3" else "groove2"; drums(b, g, 0.86 if n == "Aメロ1" else 0.92, fill=i % 8 == 7, crash=i == 0)
        bass(b, i); comp(b, COMPP[i % 4], 58 + t)
        mel = VERSE[i % 8]
        if n == "Aメロ2" and i >= 4: put(PIANO, b, mel, t + 12 if i % 4 < 2 else t)
        else: put(PIANO, b, mel, t)
        if i % 4 == 3: answer_ = tones(b, 76, 94); SQ.bar(b, f"R:2.5 {N(answer_[-2])}:0.25 R:0.25 {N(answer_[-1])}:0.5 R:0.5") if answer_ else None
        if n == "Aメロ3" and i % 4 == 1: run_up(b, 2.5, 1.5)
        if i == 0 and n == "Aメロ1": pad(b)
    elif n in ("サビ1", "サビ2", "当たり", "サビ4"):            # サビ: ルーレットの4音のフック。矩形波が頭を言い、ピアノが受けて歌う
        g = "double" if (n == "当たり" or (n == "サビ2" and i >= 8)) else "groove2"
        drums(b, g, 1.0, fill=i % 4 == 3, crash=i % 8 == 0)
        for at in (1, 3): hit(CLAP, b, at + 0.02, FXK["clap"], 0.5)
        kfb(b, ("x-------x--x----", "x-----x---x-----")[i % 2]); bass(b, i)
        put(PIANO, b, HK[i % 8], t); put(SQ, b, CALL[i % 4], t)
        if i % 8 == 3: run_down(b, 2.0, 2.0, t)
        if i % 8 == 7: piro(b, 2.0)
        if i == 0: FX.bar(b, f"{FXK['impact']}:2 R:2")
        if i % 4 == 0: pad(b)
    elif n == "間奏":                                         # ピアノの番: フックの4音を変えながら、早弾きでつなぐ
        drums(b, "half", 0.86, fill=i == 7); bass(b, i); comp(b, COMPP[(i + 1) % 4])
        if i % 2 == 0: put(PIANO, b, ("Bb4:0.25 Bb4:0.25 G5:0.75 F5:0.5 R:2.25", "A4:0.25 A4:0.25 F5:0.75 E5:0.5 R:2.25")[i // 2 % 2].replace("E5", "D5"))
        if i % 2 == 0: run_down(b, 2.0, 2.0)
        else: run_up(b, 0.5, 2.0); hit(VX, b, 3.0, "C4", 0.5) if i == 5 else None      # 1回だけスクラッチ
    elif n == "もう一回だけ":                                 # 静かな場面（半分の速さ）→ 最後の4小節でノリが戻る
        drums(b, "half" if i < 8 else "groove", 0.72 if i < 8 else 0.92, fill=last); bass(b, i)
        comp(b, "x-------..x-----", 58); pad(b) if i % 4 == 0 else None
        put(PIANO, b, BRIDGE[i % 4])
        if i % 4 == 3 and i >= 4: run_up(b, 2.0, 2.0)
        if last: FX.bar(b, f"{FXK['riser']}:4")
    elif n == "ふたりで分ける":                               # ガコン（もう1本）→ 静かに、フックがゆっくり
        if i == 0: hit(VX, b, 0.0, "F5", 1.0)
        drums(b, "half" if i < 8 else "kickhat", 0.75 - 0.03 * (i // 4)) if i < 10 else None
        comp(b, "x-------x-------", 61); SUB.bar(b, f"{N(low_root(S.chords[b], 26))}:4"); pad(b) if i % 4 == 0 else None
        put(PIANO, b, ("Ab5:0.5 Ab5:0.5 F6:1.5 Eb6:1.5", "R:4", "Gb5:0.5 Gb5:0.5 Eb6:1.5 Db6:1.5", "R:4")[i % 4])
        if i % 4 == 1: SQ.bar(b, "R:1 Ab6:0.25 Ab6:0.25 F7:0.75 R:1.75")                    # 矩形波が遠くで答える
        HUM.bar(b, f"{N(42)}:4") if i >= 8 else None
    elif n == "最後のルーレット":                             # もう一度回るが、止まらないまま消える
        if i == 0: roulette(b, 4, 0, 3, False)
        HUM.bar(b, f"{N(42)}:4"); comp(b, "x---------------", 61) if i in (0, 2) else None; pad(b) if i == 0 else None
flush(); flush_ev()
S.fade_out = 4
S.desc = ("仮: インスト（声なし）。Kawaii future bass × ヒップホップ（シャッフル・124・B♭ → D♭）。夜の自販機の前。ルーレットが4回回り、止まる音が毎回1つずつ上がり、"
          "4回めでそろって当たり → 3半音上へ。ルーレットの止まる4音がフックになり、ピアノ（主役）と矩形波が呼びかけと答え。ピアノの早弾き。最後のルーレットは止まらずに消える")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"自販機の前": 2.0, "サビ1": 1.2, "サビ2": 1.2, "4回め": 1.0, "当たり": 2.2, "Aメロ3": 1.0, "サビ4": 2.0}, swing=SW16, feel="laidback", human=0.25, kick=0.72)
js = _j.load(open(sys.argv[1])); js["swing"] = SW8
ref = {p["instrument"]: p for p in _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "drum-refs", "prog100-naked.json")))["parts"]}
js["parts"] = [p for p in js["parts"] if not (p["instrument"] in ("kick", "snare", "hihat", "tom", "crash") and p["notes"].startswith("g:"))]
for part, nm_ in (("kick", "x"), ("snare", "x"), ("hihat", "x"), ("crash", "C2")):
    if not EVD[part]: continue
    p = copy.deepcopy(ref[part]); p["role"] = {"kick": "キック（人のノリ）", "snare": "スネア（人のノリ）", "hihat": "ハイハット（人のノリ）", "crash": "シンバル"}[part]
    p["notes"] = drum_tokens(EVD[part], S.nb * 4, nm_); p["volume"] = round(p["volume"] * 0.85, 4); p["human"] = 0.15; p.pop("push", None); js["parts"].append(p)
_j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
