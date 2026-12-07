# U15-08k「1130_0516（仮）Kawaii future bass 版」— 2026-12-07 人間「kawaii𝐅𝐮𝐭𝐮𝐫𝐞base版とキュートコア版も作りましょう」
# もとの版: u15_08_0516.py（ロック・7.54）。元の旋律（A・A2・A3・B・サビ・ソロ）と「B♭・B♭ → F」の時計の形はそのまま使う。
# 見本: docs/sound/cutecore-rules.md の KFB の道具箱・docs/sound/kawaii-future-bass-100.md（半分の速さ・7th/9th の和音・浅いポンプ・
#   Ⅱm→♭Ⅱm→Ⅰ→Ⅴ の半音下り・Ⅳ→Ⅳm・2回めの山で調を上げる・ドロップの前は全員休み・ピロピロピーン）。
#   前に分かったこと: kfbSupersawWide と16分のスーパーソウの刻みは点を下げた → 和音はポワン（kfbPowanChord）とスーパーソウのふくらみ（kfbSupersawSwell）。
#   kfbSub は小さめで足りる。kfbFormantLead は 6kHz より上が強いので、ローパスをかける。
# 物語: 同じ朝5時16分のライブハウス。閉店後のフロアで、消し忘れたミラーボールだけが回り、光の粒が壁をなぞっている。
#   上がっていく音 → いきなり（半分の速さの）サビ → 光の粒（新しい旋律）→ 時計のフック → A → B → サビ → ミラーボールだけ → 早口の A →
#   B → サビ（半音上げ）→ 静か → ドロップ → 半分のサビ → 新しい旋律を最後に1回だけ。光の粒が残ってフェード。
# この曲だけの音: 光の粒＝ガラスのベルの高い音が、左 → まん中 → 右 → まん中 と回る（ミラーボール）。
# 形: くじ（form_dice.py --skeleton 5160 250 140 --min-chorus 2）から、始まり方（立ち上げ → いきなり落とす）・終わり方（新しい旋律を最後に1回）・
#   場面の並び（半分のサビ → 新しい歌 → 歌なしのフック → A → … → 静か → ドロップ）を取り、サビの数（くじは5回）を元の旋律に合わせて減らした。
from cc4_lib import *
from vocalo_lib import rack_supersaw
import os as _os, sys as _sys, re as _re
VOCAL = False

S = Song("99", "u15-0516k", "1130_0516（仮）Kawaii future bass 版", "05:16 KFB", 140, 4, "G", "minor", "Kawaii future bass（インスト・人間の打ち込みの形から）")
S.kit = "naked"; S.flags = S.flags + " --space hall --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.24

PC = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLAT = {"C#": "Db", "D#": "Eb", "F#": "Gb", "G#": "Ab", "A#": "Bb"}
def tch(ch, k):
    """和音の名前を k 半音上げる"""
    if not k: return ch
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); p = PCX[m[1]]; r = PC[(p + k) % 12]; return FLAT.get(r, r) + m[2]
    return "|".join(one(c) for c in ch.split("|"))
def tmel(s, k):
    """旋律の音を k 半音上げる（R や記号はそのまま）"""
    if not k: return s
    out = []
    for tok in s.split():
        m = _re.match(r"^([A-G]#?\d)(:.*)$", tok)
        out.append(N(midi(m[1]) + k) + m[2] if m else tok)
    return " ".join(out)

# ================= 和音（元の和音に 9th をのせ、KFB の動きを足す）=================
CA = ["Ebmaj9", "Gm9", "Ebmaj9", "Gm9", "Cm9", "Ebmaj7", "Bbsus4", "Gm9"]                  # 元の流れのまま
CB = ["Cm9", "Eb6", "Bbsus4", "Bb", "Cm9", "Ebmaj9", "F", "F7"]
CC = ["Ebmaj9", "F6", "Gm9", "Bbmaj9", "Ebmaj9", "Ebm6", "Bbsus4|Bb", "Bb"]                 # 6小節め: Ⅳ → Ⅳm（ふっと切ない）
HOOK = ["Cm9", "Bm7", "Bbmaj9", "F7sus4"]                                                     # Ⅱm → ♭Ⅱm → Ⅰ → Ⅴ（KFB の半音下り）
Q = ["Ebmaj9", "Gm9", "Cm9", "F6"]
UP = 1                                                                                        # サビ2から半音上げる
SCN = [("回り出す", "intro", ["Ebmaj9", "Ebmaj9"], 0), ("始まりのサビ", "chorus", CC, 0), ("光の粒", "verse", Q * 2, 0), ("時計のフック", "drop", HOOK * 2, 0),
       ("A1", "verse", CA * 2, 0), ("B1", "pre", CB, 0), ("サビ1", "chorus", CC * 2, 0), ("ミラーボールだけ", "break", Q * 2, 0),
       ("A2", "verse", CA * 2, 0), ("B2", "pre", CB, 0), ("サビ2", "chorus", CC * 2, UP), ("静かな床", "break", Q * 2, UP),
       ("ドロップ", "drop", HOOK * 4, UP), ("最後のサビ", "chorus", CC, UP), ("光が残る", "outro", Q + ["Ebmaj9", "Ebmaj9"], UP)]
KEY = {}
for n, k, chs, up in SCN: S.scene(n, len(chs), k, [tch(c, up) for c in chs]); KEY[n] = up
S.plain_scenes = tuple(n for n, *_ in SCN)
D = S.drumkit(); LY = Lyrics(S)
c0 = lambda b: S.chords[b].split("|")[0]

# ================= 旋律（元の旋律そのまま）=================
MA = ["R:0.5 G4:0.5 G4:0.5 A#4:1 G4:0.5 F4:1", "D4:2 R:1 F4:0.5 G4:0.5", "R:0.5 G4:0.5 G4:0.5 A#4:1 C5:0.5 A#4:1", "G4:2.5 R:1.5",
      "R:0.5 C5:0.5 C5:0.5 D#5:1 D5:0.5 C5:1", "A#4:1.5 G4:0.5 A#4:2", "R:0.5 D#5:0.5 D5:0.5 C5:0.5 A#4:1 F4:1", "G4:3 R:1"]
MA2 = MA[:4] + ["R:0.5 C5:0.5 D#5:0.5 G5:1.5! F5:1", "D#5:1 D5:1 C5:1 A#4:1", "C5:1.5 A#4:0.5 G4:1 F4:1", "G4:2 R:2"]
MA3 = ["R:0.75 G4:0.25 A#4:0.5 C5:0.5 A#4:0.5 G4:0.5 F4:1", "D4:1.5 F4:0.5 G4:1 R:1", "R:0.75 G4:0.25 A#4:0.5 D5:1 C5:0.5 A#4:1", "G4:1 A4:0.5 A#4:0.5 G4:2",
       "R:0.5 C5:0.25 D5:0.25 D#5:1.5 D5:0.5 C5:1", "A#4:0.5 C5:0.5 A#4:0.5 G4:0.5 A#4:2", "R:1 D#5:0.5 D5:0.5 C5:1 A#4:0.5 C5:0.5", "D5:3 R:1",
       "R:0.75 A#4:0.25 C5:0.5 D5:0.5 D#5:1 D5:1", "A#4:2 G4:1 F4:1", "R:0.75 A#4:0.25 C5:0.5 D5:0.5 G5:1.5! F5:0.5", "D5:2 C5:1 A#4:1",
       "R:0.5 G5:0.5 F5:0.5 D#5:0.5 D5:1 C5:1", "A#4:1 C5:0.5 D5:0.5 D#5:2", "D#5:1 D5:0.5 C5:0.5 A#4:1 C5:1", "G4:3 R:1"]
MB = ["G4:1 C5:1 D#5:1 G5:1", "F5:2 D#5:1 D5:1", "D#5:1.5 D5:0.5 C5:2", "D5:4", "G4:0.5 C5:0.5 D#5:1 G5:1 F5:1", "D#5:2 G5:2", "A5:2! G5:1 F5:1", "F5:3 R:1"]
MC = ["A#4:0.5! A#4:0.5 R:0.5 F5:1.5! D#5:0.5 D5:0.5", "C5:1 A4:1 F4:2", "A#4:0.5! A#4:0.5 R:0.5 F5:1.5! G5:0.5 F5:0.5", "D5:2 R:1 C5:0.5 D5:0.5",
      "D#5:0.5! D#5:0.5 R:0.5 A#5:1.5! G5:0.5 F5:0.5", "F5:1 D#5:0.5 D5:0.5 C5:2", "D#5:1 D5:1 C5:1 D5:1", "A#4:3 R:1"]
MC2 = MC + MC[:6] + ["D#5:0.5 F5:0.5 G5:1! F5:1 D#5:1", "D5:3 R:1"]
MS = ["G4:0.25 A#4:0.25 D5:0.25 F5:0.25 G5:1! F5:0.5 D5:0.5 A#4:1", "D5:0.5 F5:0.5 G5:0.5 A#5:1.5! A5:0.5 G5:0.5", "G5:1 F5:0.5 D#5:0.5 D5:1 A#4:1", "C5:0.5 D5:0.5 F5:1 G5:2!",
      "A#4:0.25 D5:0.25 F5:0.25 G5:0.25 A#5:1! A5:0.5 G5:0.5 F5:1", "G5:0.5 F5:0.5 D5:0.5 F5:1.5 G5:1", "A#5:1! G5:1 F5:1 D5:1", "G5:3 R:1"]
# 新しい旋律（光の粒）: くじの芯「跳び下りてから、階段で戻る（7度下・2度上・2度上）」。D6 → E♭5 → F5 → G5。いちばん高い F6 は曲の中で1回だけ
NEWM = ["R:0.5 D6:0.5! D#5:0.5 F5:0.5 G5:1 R:0.5 A#5:0.5", "A#5:1.5 G5:0.5 F5:1 R:1",
        "R:0.5 D6:0.5! D#5:0.5 F5:0.5 G5:1 R:0.5 C6:0.5", "A5:2 F5:1 R:1",
        "R:0.5 D6:0.5! D#5:0.5 F5:0.5 G5:0.5 A#5:0.5 D6:0.5 F6:0.5", "D6:1.5 C6:0.5 A#5:1 G5:1",
        "R:0.5 C6:0.5 A#5:0.5 G5:0.5 F5:1 D#5:0.5 F5:0.5", "F5:3 R:1"]
NEWM_END = NEWM[:4] + ["R:0.5 D6:0.5! D#5:0.5 F5:0.5 G5:1 R:0.5 A#5:0.5", "A#5:4"]          # 最後の1回: F6 には行かず、A♯5 にとどまる

# ================= 楽器（Kawaii future bass）=================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LEAD = S.track("主役（声のようなリード）", "lead", patch="kfbFormantLead", volume=0.1, mono=True, pan=0.0, reverb=0.24, fx=[LP(5600), DL(0.75, 0.14, 0.24)])
TINE = [S.track(f"きらめく電子ピアノ（和音）{i + 1}", "keys", patch="kfbDxTineEp", volume=0.05, pan=(-0.3, 0.0, 0.3)[i], reverb=0.24, duck=0.12, fx=[HP(220), LP(6000)]) for i in range(3)]
POW = [S.track(f"ポワンと開く和音{i + 1}", "lead", patch="kfbPowanChord", volume=0.04, pan=(-0.45, -0.15, 0.15, 0.45)[i], reverb=0.2, duck=DUCK, fx=[HP(180), LP(5200)]) for i in range(4)]
SWL = [S.track(f"ふくらむスーパーソウ（ドロップ）{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.016, pan=(-0.5, -0.2, 0.0, 0.2, 0.5)[i], reverb=0.16, duck=DUCK, fx=rack_supersaw(200, 4200)) for i in range(5)]
DOT = [S.track(f"光の粒（ミラーボール）{['左', 'まん中', '右'][i]}", "bell", patch="kfbOdinGlassybell", volume=0.032, pan=(-0.65, 0.0, 0.65)[i], reverb=0.42, fx=[LP(5600), DL(0.75, 0.18, 0.28)]) for i in range(3)]
CHOP = S.track("時計の呼びかけ（声のチョップ）", "lead", patch="kfbChopAh", volume=0.03, mono=True, pan=-0.15, reverb=0.3, fx=[LP(4200), DL(0.5, 0.16, 0.22)])
ANS = S.track("時計のこたえ（しずくのプラック）", "lead", patch="kfbDropPluck", volume=0.04, mono=True, pan=0.2, reverb=0.3, fx=[LP(5200), DL(0.75, 0.2, 0.28)])
PLK = S.track("ピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.03, pan=-0.25, reverb=0.2, fx=[LP(4200), DL(0.75, 0.3, 0.36)])
BOX = S.track("オルゴール（時計の形）", "bell", patch="kfbMusicBox", volume=0.045, mono=True, pan=0.1, reverb=0.4, fx=[LP(6000)])
PAD = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.016, pan=(-0.3, 0, 0.3)[i], reverb=0.45, fx=[LP(4800)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.045, pan=0.0, duck=0.25)
FMB = S.track("FM のベース（中域）", "bass", patch="kfbFmBass", volume=0.03, pan=0.0, duck=0.2, fx=[LP(2400)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・落ちる）", 0.04, 0.1, 0.34), FXT("効果音2（きらめき）", 0.032, -0.15, 0.34)])

def tones(b, lo, hi): pcs = {v % 12 for v in voice(c0(b), 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def lead(b, s): LEAD.bar(b, tmel(s, KEY[S.scene_of(b)[0]]))
def ep(b, pat, center=66): chord_tracks(S, TINE, b, pat, center)
def powan(b, pat): pump_chords(S, POW, b, pat, 58)
def swell(b, pat): pump_chords(S, SWL, b, pat, 58)
def pad(b): chord_tracks(S, PAD, b, "x---------------", 64)
def sub(b, pat="x-------x-------"):
    out = []; pos = 0
    for ch, a, z in halves(b):
        r = low_root(ch, 28); hits = [q for q in range(a, z) if pat[q] == "x"] or [a]
        for k, o in enumerate(hits):
            nx = hits[k + 1] if k + 1 < len(hits) else z
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            out.append(f"{N(r)}:{(nx - o) / 4:g}"); pos = nx
    if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
    SUB.bar(b, " ".join(out))
def halves(b):
    cs = S.chords[b].split("|"); return [(cs[0], 0, 16)] if len(cs) == 1 else [(cs[0], 0, 8), (cs[1], 8, 16)]
FMP = ("x..x..x.x.x.x...", "x..x..x...x.x..x", "x..x..x.x...x.x.", "x.x..x..x..x.x..")         # 中域のベース: 根音と1オクターブ上をはねる（3・3・2）
def fmb(b, k):
    r = low_root(c0(b), 36); pat = FMP[k % 4]; seq = iter([r, r + 12, r, r + 7, r + 12, r, r + 10, r + 12] * 2)
    FMB.bar(b, grid(pat, lambda i: next(seq)))
def dots(b, every=2, lo=79, hi=91, k=0, last_hold=False, end=16):
    """光の粒: 和音の高い音を、左 → まん中 → 右 → まん中 と回して鳴らす（every＝何マスおきか）"""
    ts = tones(b, lo, hi); order = (0, 1, 2, 1); outs = [[] for _ in DOT]; pos = [0, 0, 0]
    for q, o in enumerate(range(0, end, every)):
        j = order[(q + k) % 4]; m = ts[(q * 2 + k) % len(ts)]
        L = 4 if (last_hold and o + every >= 16) else min(every, 3)
        if o > pos[j]: outs[j].append(f"R:{(o - pos[j]) / 4:g}")
        outs[j].append(f"{N(m)}:{min(L, 16 - o) / 4:g}"); pos[j] = o + min(L, 16 - o)
    for j, t in enumerate(DOT):
        if pos[j] < 16: outs[j].append(f"R:{(16 - pos[j]) / 4:g}")
        if len(outs[j]) > 1 or not outs[j][0].startswith("R"): t.bar(b, " ".join(outs[j]))
CLK = {"Cm9": ("A#4", "G5"), "Bm7": ("A4", "F#5"), "Bbmaj9": ("A#4", "F5"), "F7sus4": ("A#4", "F5"), "Ebmaj9": ("A#4", "G5"), "Gm9": ("A#4", "F5"), "F6": ("A4", "F5")}
def clock_pair(b, i):
    """元の鍵盤の「B♭・B♭ → F」: 声のチョップが呼びかけ、しずくのプラックが1オクターブ上でこたえる"""
    up = KEY[S.scene_of(b)[0]]; base = c0(b)
    raw = {tch(c, up): v for c, v in CLK.items()}.get(base, ("A#4", "F5"))
    a, f = midi(raw[0]) + up, midi(raw[1]) + up
    CHOP.bar(b, f"R:0.75 {N(a)}:0.25! {N(a)}:0.25 R:0.75 {N(f)}:0.5 R:1.5" if i % 2 == 0 else f"R:0.75 {N(a)}:0.25! {N(a)}:0.25 R:0.25 {N(a - 3)}:0.25 {N(f)}:0.5 R:1.75")
    ANS.bar(b, f"R:2.5 {N(f + 12)}:0.25 {N(a + 12)}:0.25 R:0.25 {N(f + 12 - (2 if i % 4 == 1 else 0))}:0.75" if i % 2 == 0 else f"R:3 {N(a + 12)}:0.5 {N(f + 12)}:0.5")
def box_clock(b, i):
    up = KEY[S.scene_of(b)[0]]; a, f = 70 + up, 77 + up
    BOX.bar(b, f"R:0.75 {N(a)}:0.25 {N(a)}:0.25 R:0.75 {N(f)}:2" if i % 2 == 0 else f"R:0.75 {N(a)}:0.25 {N(a)}:0.25 R:0.25 {N(a - 3)}:0.5 {N(f - 2)}:2")

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "回り出す":                                   # 上がっていく音と光の粒が速くなり、最後の1拍は全員休み（いきなり落とす）
        if i == 0: dots(b, 2, k=i)
        else: FXB.add(b, 0, "riser", 3)                     # k4: 上がる音は2小節めだけ（1小節めから鳴らすと、2つめの頭で下がって聞こえた）
        if last: dots(b, 1, k=1, end=12)                     # 光の粒が16分に速まって、最後の1拍は全員休み
    elif n in ("始まりのサビ", "最後のサビ"):              # 半分の速さのサビ: 主役・ポワンの和音（のばす）・サブ・半分のドラム
        lead(b, MC[i]); powan(b, "x-------------x-"); ep(b, "x-------x-------"); sub(b, "x-------------x-")
        dr(D, b, "half", i, crash_=i % 4 == 0, fill="short" if last and n == "始まりのサビ" else None)
        if i % 2 == 1: dots(b, 4, k=i)
        if i == 0: FXB.add(b, 0, "impact", 2); pad(b)
        if last and n == "最後のサビ": FXB.add(b, 2, "down", 2)
    elif n in ("光の粒", "光が残る"):                       # 新しい旋律（光の粒）: 電子ピアノの和音とサブだけ。光の粒が旋律のすき間を回る
        LEAD.bar(b, tmel((NEWM if n == "光の粒" else NEWM_END + ["R:4"] * 8)[i], KEY[n]) if n == "光の粒" or i < 6 else "R:4")
        ep(b, ("x-----x---x-----", "x-------x---x---")[i % 2]); sub(b, "x---------------")
        dots(b, 4 if n == "光の粒" else 2, k=i, last_hold=(n == "光が残る" and last))
        if n == "光の粒": dr(D, b, "soft", i, crash_=i == 0, fill="short" if last else None)
        elif i < 4: dr(D, b, "soft", i)
        if n == "光が残る" and i >= 4: pad(b)
    elif n == "時計のフック":                               # 歌なしのフック: 時計の形を声とプラックが掛け合う・半音下りの和音・半分のドラム
        clock_pair(b, i); powan(b, ("x-----x---x-----", "x-----x---x---x-")[i % 2]); sub(b, "x-----x---x-----"); fmb(b, i)
        dr(D, b, "half", i, crash_=i % 4 == 0, fill="toms" if last else None)
        if i == 0: FXB.add(b, 0, "impact", 1.5)
    elif kd == "verse":                                    # A: 主役は元の低い旋律。電子ピアノがはずみ、ドラムは2ステップ（A1 の前半はやわらかく）
        lead(b, (MA + MA2)[i] if n == "A1" else MA3[i])
        ep(b, ("x--x--x---x--x--", "x-----x-x-----x-")[i % 2]); sub(b, "x-------x-------")
        soft = n == "A1" and i < 8
        dr(D, b, "soft" if soft else ("twostep" if n == "A1" else "bounce"), i, crash_=i % 8 == 0, fill="short" if i % 8 == 7 else None)
        if i % 4 == 3: box_clock(b, i)
        if n == "A2" and i % 4 == 1: dots(b, 4, k=i)
    elif kd == "pre":                                      # B: ベースを抜いて一度下げる（KFB の型）→ スネアが詰まって、最後の1拍は全員休み
        lead(b, MB[i]); ep(b, "x-----x-x-----x-"); pad(b)
        if i < L - 2: dr(D, b, "four", i, crash_=i == 0)
        else: snare_build(D, b, 2 if i == L - 2 else 3)
        if i == L - 2: FXB.add(b, 0, "riser", 4)
        if last: pirorin(PLK, S, b, 72 + KEY[n], 96, 0, 8, 1.0, i); LEAD.bar(b, tmel("F5:3 R:1", KEY[n]))
    elif kd == "chorus":                                   # サビ: 主役・ポワンの和音（3・3・2）・2つのベース・ドラム。8小節ごとにピロピロピーン
        lead(b, MC2[i]); powan(b, ("x--x--x-x-------", "x--x--x-x---x---")[i % 2]); ep(b, "x-------x-------"); sub(b, "x--x--x-x-------"); fmb(b, i)
        dr(D, b, "bounce" if n == "サビ1" else "funk", i, crash_=i % 8 == 0, fill="cresc" if i % 8 == 7 else None)
        if i % 8 == 3: pirorin(PLK, S, b, 74 + KEY[n], 96, 0, 8, 2.0, i)
        if i % 4 == 1: dots(b, 4, k=i)
        if i == 0: FXB.add(b, 0, "impact", 2); pad(b)
    elif kd == "break":                                    # 静か: 楽器の種類を減らす（音量は下げない）。オルゴールの時計と光の粒だけ → 後半で電子ピアノとパッドが戻る
        box_clock(b, i); dots(b, 2, k=i)
        if i >= 2: sub(b, "x---------------")
        if i >= 4: ep(b, "x-------x-------"); pad(b)
        if n == "ミラーボールだけ" and i >= 4: lead(b, ["R:2 G5:0.5 F5:0.5 D5:1", "D#5:2 R:2", "R:2 G5:0.5 A#5:0.5 C6:1", "A5:3 R:1"][i - 4])   # たたみかける1小節の短い句
        if last: FXB.add(b, 0, "riser", 4)
        if n == "静かな床" and last: DOT[0].bar(b, "R:4"); DOT[1].bar(b, "R:4"); DOT[2].bar(b, f"{N(tones(b, 84, 96)[-1])}:3 R:1"); BOX.bar(b, "R:0.75 " + N(71) + ":0.25 " + N(71) + ":0.25 R:2.75")
    elif n == "ドロップ":                                   # ドロップ（主役なし）: ふくらむスーパーソウ＋ポワン・浅いポンプ・ソロの旋律は声のチョップ、後半は時計の掛け合い
        swell(b, ("x-------x-------", "x-------x---x---")[i % 2]); powan(b, "x--x--x-x--x--x-" if i >= 8 else "x--x--x-x-------"); sub(b, "x-------x-------"); fmb(b, i + 1)
        dr(D, b, "half", i, crash_=i % 8 == 0, fill="toms" if i % 8 == 7 else None)
        if i < 8: CHOP.bar(b, tmel(MS[i], UP + 12 if i in (0, 1, 3, 4) else UP + 12).replace("!", ""))
        else: clock_pair(b, i)
        if i in (0, 8): FXB.add(b, 0, "impact", 2)
        if i % 4 == 2: dots(b, 4, k=i)
FXB.write()
S.fade_out = 7.0
S.desc = ("仮: 1130_0516 の Kawaii future bass 版（インスト）。140・半分の速さ。元の旋律と「B♭・B♭→F」の時計の形はそのまま。"
          "閉店後のライブハウスで、消し忘れたミラーボールだけが回り、光の粒が壁をなぞる。上がっていく音からいきなり半分の速さのサビ。"
          "光の粒（ガラスのベルが左→まん中→右と回る）・声のチョップとしずくのプラックの時計の掛け合い・半音下りのフック・ポワンと開く和音・サビ2から半音上げ。"
          "最後は新しい旋律を1回だけ鳴らし、光の粒が残ってフェード。形はくじ（種 5160）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(_sys.argv[1], S, False, "clear", gains={"回り出す": 4.0, "始まりのサビ": 1.5, "光の粒": 0.8, "時計のフック": 1.2, "A1": 0.5, "B1": 0.3, "サビ1": 1.2,
                                             "ミラーボールだけ": 1.0, "A2": 0.5, "B2": 0.3, "サビ2": 1.3, "静かな床": 1.2, "ドロップ": 2.0, "最後のサビ": 1.3, "光が残る": 1.0},
     swing=0.06, feel="laidback", human=0.3)
from cc_fix import fix as _fix; _fix(_sys.argv[1])
from vt3x_lib import load, save, scene_gain
# k6: サビを場面の大きさで上げると、つづけて鳴る光の粒やパッドまで上がり、静かな場面へ入るときに下がって聞こえた（k5）。
#   → 場面の大きさはほぼそろえ、サビで「足される・強まる」パート（主役・ポワン・2つのベース・キック・スネア）だけを上げる
scene_gain(_sys.argv[1], S, {"始まりのサビ": 1.12, "サビ1": 1.3, "サビ2": 1.33, "最後のサビ": 1.3},
           only=lambda p: any(k in p["role"] for k in ("主役", "ポワン", "サブベース", "FM のベース", "キック", "スネア")))
js = load(_sys.argv[1])
# k2: k1（7.78）は 音割れ 22 点（ドラムの頭）・サビが A と B より小さい・前奏 -25 → 場面の大きさを付け直し、キックとスネアを少し下げる
# k6: k5（7.79）はサビ→静かな場面で -1.6dB 下がった（下のメモ）
# k4: k3（7.79）は フック→A・ミラーボール→A で -2dB 下がる → 場面の差を小さく。上がる音を2小節めだけに
# k3: k2 も 7.78。場面の大きさは dB の指定だった → サビを A より +2.7dB に付け直す。音割れはハイハットの頭も少し下げる
MIXDB = {"キック": -1.5, "スネア": -1.0, "ハイハット": -2.0}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(_sys.argv[1], js)
