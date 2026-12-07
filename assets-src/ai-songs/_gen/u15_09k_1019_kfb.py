# U15-09「1130_1019（仮）」Kawaii future bass — 2026-12-08 人間「レゲエやめましょう」→ 曲調は「Kawaii future bass」（15曲の9曲め・作り直し）。インスト。
#   レゲエ版（u15_09_1019.py・8.04）は曲のページから外した（人間の指示）。
# 元: 打ち込み（耳コピ）11/30 10:19（1本目）。76.6 BPM・ロ長調・ギター6小節。主音 B を鳴らしながら、半音下の A# から何度もハンマリングで主音に上がる。
#   和音は C → Bmaj7 → Bmaj7 → Bsus4 → G#m7 → F#7（半音上の和音から主和音に落ちる ♭Ⅱ → Ⅰ）。
#   ここでは 1音上げて変ニ長調、テンポは2倍の 153（半分の速さのドラムで、元の 76.6 の歩みを残す）。
#   ハンマリング → 主役のリードが半音下から「すべり上がって」主音に着く（グライド `C5:0.25>C#5`）。♭Ⅱ → Ⅰ（Dmaj7 → D♭maj9）→ エレベーターのチャイム。
# 見本: docs/sound/kawaii-future-bass-100.md（半分の速さ・7th/9th の和音・浅いポンプ・グライド・ピロピロピーン・ドロップの前は全員休み）と、
#   8曲めの KFB 版で分かったこと（サビを場面の大きさで上げると、続けて鳴る音まで上下する → サビで強まるパートだけ上げる）。
#   これまでの KFB の曲（1129 の KFB 版・0516 の KFB 版）で使っていない音で組む: トランスのリード・曲がるスーパーソウ・まるい和音・ガラスのエレピ（DX の版は頭に「パチッ」が出たので替えた）・
#   DX のクリスタル・ベルの重ね・ゴムのベース・声の和音・electro のドラム。フルート・オカリナ・クラップは使わない。
# 物語: 午前10時19分発、雲の上の展望台へ上るガラスのエレベーター。地上の階 → チャイム → 雲の中 → 途中で一度止まる（非常灯）→ また動いて最上階へ → 扉が開く。
# 形: くじ（form_dice.py --skeleton 10193 262 153 --min-chorus 2）。始まり＝伴奏なしで1句。
#   引き直し: 終わり方「テンポを落として終わる」は 0516 のキュートコア版と同じ → 「始まりと同じ音にもどって終わる」（種 10196 の終わり方）。
#   種 10192 は始まり方・終わり方が 0516 の KFB 版と同じだったので使わなかった。
from cc4_lib import *
import os as _os, sys as _sys
VOCAL = False

S = Song("99", "u15-1019k", "1130_1019（仮）", "10:19 KFB", 153, 4, "Db", "major", "Kawaii future bass（インスト・人間の打ち込みの形から）")
S.kit = "electro"; S.flags = S.flags + " --space hall --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22
def chk(name, bars):
    for k, s in enumerate(bars):
        t = sum(float(x.split(":")[1].split(">")[0].rstrip("!")) for x in s.split())
        assert abs(t - 4) < 1e-6, (name, k, t, s)
    return bars

DB, DS, GB, AB, A7S, FM, BBM, EBM, NP = "Dbmaj9", "Dbsus2", "Gbmaj9", "Ab6", "Ab7sus4", "Fm7", "Bbm9", "Ebm9", "Dmaj7"     # NP = ♭Ⅱ（チャイム）
CALT = [EBM, FM, GB, AB, EBM, FM, NP, DB]
Q1 = [DB, BBM, GB, AB] * 2
HOOK = [NP, DB, NP, DS, BBM, A7S, NP, DB]
CLOUD = [GB, GB, DB, DB, BBM, BBM, AB, AB, GB, GB, AB, AB]
CH = [GB, AB, FM, BBM, NP, DB, GB, AB, FM, BBM, EBM, A7S, NP, DB, GB, AB]                       # 5 + 5 + 6 小節
ACH = [DB, FM, GB, AB, BBM, DB, FM, GB, AB, EBM, A7S, AB]                                       # 5 + 5 + 2 小節
BCH = [BBM, AB, GB, FM] * 3                                                                     # 根音が1つずつ下りる
SCN = [("ひとりの1句", "intro", [DB, DB]), ("別の和音のサビ", "chorus", CALT), ("地上の階", "verse", Q1), ("チャイム", "drop", HOOK),
       ("雲の中", "break", CLOUD), ("サビ1", "chorus", CH), ("ガラスの外", "break", [DB, BBM, GB, AB] * 2), ("A1", "verse", ACH),
       ("B1", "pre", BCH), ("新しい歌", "verse", [BBM, GB, DB, AB]), ("ドロップ", "drop", [GB, AB, FM, BBM]), ("止まる", "bridge", [NP, NP]),
       ("非常灯", "break", [BBM, GB, EBM, A7S] * 2), ("A2", "verse", [DB, FM, GB, AB] * 4), ("サビ2", "chorus", CH),
       ("窓の雲", "verse", [GB, AB, FM, BBM, GB, AB]), ("B2", "pre", BCH[:8]), ("もうすぐ", "break", [DB, BBM, GB, AB, FM, A7S]),
       ("早口", "verse", [GB, AB, BBM] * 4), ("扉が開く", "outro", [DB, DB, NP, DB])]
for n, k, chs in SCN: S.scene(n, len(chs), k, chs)
S.plain_scenes = tuple(n for n, *_ in SCN)
D = S.drumkit(); LY = Lyrics(S)
c0 = lambda b: S.chords[b].split("|")[0]

# ================= 旋律（変ニ長調。C# D# F F# G# A# C）=================
SOLO = chk("ひとりの1句", ["C5:0.25>C#5 C#5:1.25 R:0.5 G#5:0.5! F5:0.5 D#5:1", "C5:0.25>C#5 C#5:0.75 A#4:0.5 G#4:0.5 R:0.5 C5:0.25>C#5 C#5:1.25"])
# 別の和音のサビ: 同じ音を連打してから跳ぶ
MALT = chk("別の和音のサビ", ["R:0.5 A#4:0.5 A#4:0.5 A#4:0.5 F5:1.5! R:0.5", "D#5:0.5 C5:0.5 G#4:1 R:2",
                              "R:0.5 A#4:0.5 A#4:0.5 A#4:0.5 F#5:1.5! R:0.5", "F5:0.5 D#5:0.5 C5:1 R:2",
                              "R:0.5 C#5:0.5 C#5:0.5 C#5:0.5 A#5:1.5! R:0.5", "G#5:0.5 F5:0.5 D#5:1 C5:1 R:1",
                              "R:0.5 C#5:0.5 C#5:0.5 F#5:0.5 A5:1! F#5:0.5 E5:0.5", "C5:0.25>C#5 C#5:3.75"])
# 地上の階: 2小節の句
MQ1 = chk("地上の階", ["R:1 F5:0.5 D#5:0.5 C#5:1 R:1", "R:0.5 A#4:0.5 C#5:0.5 D#5:0.5 F5:2", "R:1 F#5:0.5 F5:0.5 D#5:1 R:1", "R:0.5 C5:0.5 D#5:0.5 F5:0.5 D#5:2",
                       "R:1 F5:0.5 G#5:0.5 F5:1 R:1", "R:0.5 C#5:0.5 D#5:0.5 F5:0.5 A#5:2!", "R:1 A#5:0.5 G#5:0.5 F#5:1 F5:1", "D#5:1 C5:1 R:2"])
# 雲の中: 4小節のばす長い句
MCL = chk("雲の中", ["R:2 A#5:2", "G#5:3 F5:1", "F5:4", "R:2 C#5:1 D#5:1", "F5:2 C#5:2", "C5:4", "D#5:4", "R:2 C5:1 D#5:1",
                     "F#5:2 F5:1 D#5:1", "C#5:4", "D#5:2 C5:2", "C5:4"])
# サビ: 5小節の句 → 5小節の句 → 6小節の句
MCH = chk("サビ", ["R:0.5 C#5:0.5 D#5:0.5 F5:0.5 F#5:1! F5:0.5 D#5:0.5", "F5:1.5 D#5:0.5 C5:1 G#4:1", "R:0.5 C5:0.5 D#5:0.5 F5:0.5 G#5:1.5! F5:0.5",
                   "F5:1 D#5:1 C#5:1 C5:0.5 A#4:0.5", "A4:0.5 C#5:0.5 F#5:1! E5:0.5 C#5:0.5 C5:0.25>C#5 C#5:0.75",
                   "C#5:2 R:0.5 F5:0.5 G#5:0.5 A#5:0.5", "A#5:1.5! G#5:0.5 F#5:1 F5:1", "D#5:1 C5:0.5 D#5:0.5 F5:1 G#5:1", "G#5:1.5 F5:0.5 D#5:1 C5:1", "C#5:2 R:2",
                   "R:0.5 A#4:0.5 C#5:0.5 D#5:0.5 F#5:1! F5:0.5 D#5:0.5", "D#5:1 C#5:0.5 D#5:0.5 G#5:2", "R:0.5 F#5:0.5 A5:0.5 F#5:0.5 E5:1 C#5:1",
                   "C5:0.25>C#5 C#5:1.75 R:0.5 F5:0.5 G#5:0.5 C#6:0.5!", "A#5:1.5 G#5:0.5 F#5:1 F5:1", "D#5:3 R:1"])
MCH2 = MCH[:15] + ["D#5:2 F5:1 R:1"]
# A: 5小節の句 × 2 ＋ 2小節。低めで、休みから入る
MA = chk("A1", ["R:1 G#4:0.5 F4:0.5 G#4:1 C#5:1", "C5:2 R:1 G#4:1", "R:1 A#4:0.5 G#4:0.5 A#4:1 C#5:1", "C5:1.5 A#4:0.5 G#4:2", "F4:3 R:1",
                "R:1 G#4:0.5 F4:0.5 G#4:1 D#5:1", "C5:2 R:1 C5:1", "R:1 C#5:0.5 A#4:0.5 C#5:1 F5:1", "D#5:1.5 C#5:0.5 C5:2", "A#4:3 R:1",
                "R:1 C#5:0.5 D#5:0.5 F#5:1 F5:1", "D#5:4"])
# B: 高い音から下りてくる
MB = chk("B1", ["C#6:1! C6:0.5 A#5:0.5 G#5:1 F5:1", "D#5:1.5 C5:0.5 R:2", "A#5:1! G#5:0.5 F#5:0.5 F5:1 C#5:1", "C5:2 R:2",
                "C6:1! A#5:0.5 G#5:0.5 F5:1 C#5:1", "C5:1.5 D#5:0.5 R:2", "A#5:1! A#5:0.5 G#5:0.5 F#5:1 D#5:1", "F5:2 R:2",
                "F5:0.5 G#5:0.5 C#6:1! A#5:1 G#5:1", "G#5:1 F5:1 D#5:2", "F#5:1 F5:1 D#5:1 C#5:1", "C5:3 R:1"])
MN = chk("新しい歌", ["R:0.5 F5:0.5 G#5:0.5 F5:0.5 C#5:2", "R:0.5 F#5:0.5 F5:0.5 D#5:0.5 C#5:2", "R:0.5 F5:0.5 G#5:0.5 A#5:0.5 C#6:2!", "C6:2 R:2"])
MEM = chk("非常灯", ["R:1 C#5:0.5 C#5:0.5 F5:1 D#5:1", "C#5:2 R:2", "R:1 A#4:0.5 A#4:0.5 D#5:1 C#5:1", "A#4:2 R:2",
                     "R:1 C#5:0.5 C#5:0.5 F5:1 G#5:1", "F5:2 R:2", "R:1 F#5:0.5 F5:0.5 D#5:1 C#5:1", "D#5:2 R:2"])
# A2: 4小節のばす長い句
MA2 = chk("A2", ["R:1 G#4:0.5 F4:0.5 G#4:1 C#5:1", "C5:4", "R:1 A#4:0.5 G#4:0.5 A#4:1 C#5:1", "C5:4",
                 "R:1 G#4:0.5 F4:0.5 G#4:1 F5:1", "D#5:2 C5:2", "C#5:4", "C5:2 R:2",
                 "R:1 C#5:0.5 D#5:0.5 F5:1 G#5:1", "G#5:4", "F#5:2 F5:2", "D#5:4",
                 "R:1 F5:0.5 D#5:0.5 C#5:1 F5:1", "D#5:2 C5:2", "C#5:2 A#4:2", "C5:4"])
MW = chk("窓の雲", ["A#5:1! G#5:0.5 F#5:0.5 F5:2", "D#5:1 C5:1 R:2", "G#5:1! F5:0.5 D#5:0.5 C5:2", "C#5:2 R:2", "A#5:1! G#5:1 F#5:1 F5:1", "D#5:4"])
# B2: 1拍早く食って入る
MB2 = chk("B2", ["R:3.5 F5:0.5", "F5:1 D#5:0.5 C5:0.5 R:1.5 A#5:0.5", "A#5:1 G#5:0.5 F#5:0.5 F5:1.5 C5:0.5", "C5:2 R:1.5 C#6:0.5",
                 "C#6:1 A#5:0.5 G#5:0.5 F5:1.5 D#5:0.5", "D#5:1 C5:1 R:1.5 A#5:0.5", "A#5:1 G#5:0.5 F#5:0.5 D#5:1.5 C5:0.5", "C5:3 R:1"])
# もうすぐ: 低い音から6度以上跳ぶ
ML = chk("もうすぐ", ["F4:0.5 C#5:1.5 C5:0.5 G#4:1.5", "F4:0.5 C#5:1.5 A#4:2", "C#4:0.5 A#4:1.5 G#4:0.5 F#4:1.5", "D#4:0.5 C5:1.5 G#4:2", "C4:0.5 G#4:1.5 F4:2", "D#4:0.5 C#5:1.5 R:2"])
# 早口: 3小節の句 × 4
FQ = ["R:0.5 C#5:0.25 D#5:0.25 F5:0.5 F#5:0.5 A#5:0.5 F#5:0.5 F5:0.5 D#5:0.5", "D#5:0.25 F5:0.25 G#5:0.5 C6:0.5 G#5:0.5 F5:0.5 D#5:0.5 C5:0.5 D#5:0.5", "F5:1.5 C#5:0.5 A#4:1 R:1",
      "R:0.5 F5:0.25 F#5:0.25 A#5:0.5 F#5:0.5 F5:0.5 D#5:0.5 C#5:0.5 D#5:0.5", "F5:0.25 G#5:0.25 C6:0.5 G#5:0.5 F5:0.5 D#5:0.5 F5:0.5 G#5:0.5 F5:0.5", "C#6:1.5! A#5:0.5 F5:1 R:1"]
MFQ = chk("早口", FQ + FQ[:5] + ["C#6:2! C6:1 R:1"])

# ================= 楽器 =================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LEAD = S.track("主役（すべるトランスのリード）", "lead", patch="kfbTranceLead", volume=0.075, mono=True, pan=0.0, reverb=0.24, fx=[LP(5200), DL(0.75, 0.14, 0.24)])
BEND = [S.track(f"曲がるスーパーソウ{i + 1}", "lead", patch="kfbBendSaw", volume=0.02, pan=(-0.5, -0.2, 0.0, 0.2, 0.5)[i], reverb=0.16, duck=DUCK, fx=[HP(200), LP(4400)]) for i in range(5)]
MELL = [S.track(f"まるい和音{i + 1}", "lead", patch="kfbMellowChord", volume=0.04, pan=(-0.4, -0.13, 0.13, 0.4)[i], reverb=0.22, duck=DUCK, fx=[HP(180), LP(5000)]) for i in range(4)]
GEP = [S.track(f"DX のガラスのエレピ{i + 1}", "keys", patch=_os.environ.get("EPP", "kfbDxGlassEp"), volume=float(_os.environ.get("EPV", "0.05")), pan=(-0.3, 0.0, 0.3)[i], reverb=0.24, duck=0.12, attack=0.022, fx=[HP(220), LP(4000)]) for i in range(3)]   # k3: DX のガラスのエレピは頭に「パチッ」が出た（ドラムを抜いても 5 か所）→ 頭をやわらげ（attack 0.022・4kHz より上を切る）3 か所の弱いもの（尖度 26〜31）に。
#   k3・k4 で DX ではない版（kfbGlassEp）に替えたら 7.49・7.50 に下がった。A だけでくらべて（DX のガラス 8.24・DX のタイン 8.20・ガラス 8.00・アナログ 7.96）DX のガラスにもどした
CRY = S.track("DX のクリスタル（きらめきの分散和音）", "bell", patch="kfbDxCrystal", volume=0.03, pan=0.35, reverb=0.36, fx=[LP(5600), DL(0.75, 0.18, 0.28)])
BELL = S.track("チャイム（ベルの重ね）", "bell", patch="kfbBellStack", volume=0.05, mono=True, pan=-0.15, reverb=0.45, fx=[LP(6000)])
VOW = [S.track(f"声の和音{i + 1}", "pad", patch="kfbVowelChoir", volume=0.022, pan=(-0.35, 0.0, 0.35)[i], reverb=0.45, fx=[LP(4800)]) for i in range(3)]
PAD = [S.track(f"シンセウェーブのパッド{i + 1}", "pad", patch="kfbOdinSynthwavePad", volume=0.016, pan=(-0.3, 0, 0.3)[i], reverb=0.4, fx=[LP(4400)]) for i in range(3)]
PLK = S.track("ピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.03, pan=-0.25, reverb=0.2, fx=[LP(4200), DL(0.75, 0.3, 0.36)])
RUB = S.track("ゴムのベース（中域）", "bass", patch="kfbRubberBass", volume=0.035, pan=0.0, duck=0.2, fx=[LP(2200)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.045, pan=0.0, duck=0.25)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・落ちる）", 0.04, 0.1, 0.34), FXT("効果音2（きらめき）", 0.03, -0.15, 0.34)])

def tones(b, lo, hi): pcs = {v % 12 for v in voice(c0(b), 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def bend(b, pat): scoop_chords(S, BEND, b, pat, 58)
def mell(b, pat): pump_chords(S, MELL, b, pat, 58)
def gep(b, pat, center=66): chord_tracks(S, GEP, b, pat, center)
def vow(b): chord_tracks(S, VOW, b, "x---------------", 62)
def pad(b): chord_tracks(S, PAD, b, "x---------------", 64)
def sub(b, pat="x-------x-------"):
    r = low_root(c0(b), 25); hits = [q for q in range(16) if pat[q] == "x"] or [0]; out = []; pos = 0
    for k, o in enumerate(hits):
        nx = hits[k + 1] if k + 1 < len(hits) else 16
        if o > pos: out.append(f"R:{(o - pos) / 4:g}")
        out.append(f"{N(r)}:{(nx - o) / 4:g}"); pos = nx
    SUB.bar(b, " ".join(out))
RUBP = ("x..x..x.x.......", "x..x..x...x..x..", "x.....x.x..x..x.", "x..x....x..x....")                  # 3・3・2 をもとに
def rub(b, k):
    """ゴムのベース: 根音とオクターブ上をはねて、小節の最後は次の根音へすべる（グライド）"""
    r = low_root(c0(b), 37); nxt = low_root(S.chords[b + 1].split("|")[0], 37) if b + 1 < S.nb else r
    pat = RUBP[k % 4]; hits = [q for q in range(16) if pat[q] == "x"]; seq = [r, r + 12, r, r + 7, r + 12, r, r + 12]; out = []; pos = 0
    for j, o in enumerate(hits):
        nx = hits[j + 1] if j + 1 < len(hits) else 16; m = seq[j % len(seq)]; L = (nx - o) / 4
        if o > pos: out.append(f"R:{(o - pos) / 4:g}")
        tg = min((nxt + 12 * q for q in (-1, 0, 1)), key=lambda v: abs(v - m))        # すべる先は ±12 半音まで → いちばん近い高さの根音へ
        out.append(f"{N(m)}:{L:g}>{N(tg)}" if (j == len(hits) - 1 and tg != m and k % 2 == 1) else f"{N(m)}:{L:g}"); pos = nx
    RUB.bar(b, " ".join(out))
def crystal(b, k, every=2):
    """DX のクリスタル: 和音の高い音を下から上へ（休みをはさむ）"""
    ts = tones(b, 75, 92); out = []; pos = 0; steps = [o for o in range(0, 16, every) if not (k % 2 and o in (6, 14))]
    for j, o in enumerate(steps):
        if o > pos: out.append(f"R:{(o - pos) / 4:g}")
        out.append(f"{N(ts[(j + k) % len(ts)])}:{min(every, 2) / 4:g}"); pos = o + min(every, 2)
    if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
    CRY.bar(b, " ".join(out))
def chime(b, first=True):
    """エレベーターのチャイム: ♭Ⅱ（Dmaj7）の A から、主和音（D♭）の A♭ へ半音で下りる"""
    BELL.bar(b, "R:0.5 A5:1.5! F#5:2" if first else "G#5:1.5! F5:2.5")
def lead(b, s): LEAD.bar(b, s)

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "ひとりの1句":                                   # 伴奏なしで1句（元の打ち込みの「下からすべり上がる」形）。2小節めの最後にチャイムの予感
        lead(b, SOLO[i])
        if last: FXB.add(b, 3, "kira", 1)
    elif n == "扉が開く":                                     # 始まりと同じ1句にもどる → チャイム（♭Ⅱ → Ⅰ）で扉が開く
        if i < 2: lead(b, SOLO[i]); pad(b)
        if i == 2: chime(b, True); gep(b, "x---------------", 64); FXB.add(b, 0, "kira", 2)
        if i == 3: chime(b, False); gep(b, "x---------------", 65); pad(b)
    elif kd == "chorus":                                      # サビ: 主役・曲がるスーパーソウ（しゃくって入る）・2つのベース・半分の速さ → 後半は前のめりの8ビート
        mel = {"別の和音のサビ": MALT, "サビ1": MCH, "サビ2": MCH2}[n][i]; lead(b, mel)
        bend(b, ("x--x--x-x-------", "x--x--x-x---x---")[i % 2]); gep(b, "x-------x-------"); sub(b, "x--x--x-x-------"); rub(b, i)
        half = n == "別の和音のサビ" or i < 8
        if half: kfb_half(D, b, i, cr=i % 4 == 0, roll=(i % 8 == 7))
        else: dr(D, b, "drive", i, crash_=i % 4 == 0, fill="cresc" if i == L - 2 else None)
        if c0(b) == NP: chime(b, True)
        if i % 8 == 3: pirorin(PLK, S, b, 73, 96, 0, 8, 2.0, i)
        if i % 4 == 1: crystal(b, i, 4)
        if i == 0: FXB.add(b, 0, "impact", 2); pad(b)
    elif n == "チャイム":                                      # 歌なしのフック: ♭Ⅱ → Ⅰ のチャイムが2小節ごとに鳴る。まるい和音のポンプ・クリスタル・半分の速さ
        if c0(b) == NP: chime(b, True)
        elif i % 2 == 1 and S.chords[b - 1] == NP: chime(b, False)
        mell(b, ("x-------x-------", "x--x--x-x-------")[i % 2]); crystal(b, i, 2); sub(b, "x-------x--x----"); rub(b, i)
        kfb_half(D, b, i, cr=i % 4 == 0, roll=last)
        if i == 0: FXB.add(b, 0, "impact", 1.5)
    elif n == "ドロップ":                                      # 短いドロップ（主役なし）: 曲がるスーパーソウの3・3・2、サブドロップ、ピロピロピーン
        bend(b, "x--x--x-x--x--x-" if i % 2 else "x--x--x-x-------"); sub(b, "x-------x-------"); rub(b, i + 1); crystal(b, i, 2)
        kfb_half(D, b, i, cr=i == 0, roll=last)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if i == 2: pirorin(PLK, S, b, 73, 96, 0, 8, 2.0, i)
    elif n == "止まる":                                        # エレベーターが止まる: 1小節めの頭で音が落ちて、あとは声の和音がかすかに残るだけ
        if i == 0: FXB.add(b, 0, "down", 3); BELL.bar(b, "A5:4")
        vow(b)
    elif kd == "break":                                       # 静か: 楽器の種類を減らす（音量は下げない）
        if n == "雲の中": lead(b, MCL[i]); vow(b); pad(b); sub(b, "x---------------"); crystal(b, i, 4)
        elif n == "ガラスの外": lead(b, MQ1[i]); gep(b, "x-----x---x-----"); sub(b, "x---------------"); dr(D, b, "soft", i, crash_=i == 0)
        elif n == "非常灯": lead(b, MEM[i]); vow(b); gep(b, "x-------x-------", 62)
        else: lead(b, ML[i]); pad(b); gep(b, "x---------------", 64); sub(b, "x---------------")
        if last and n in ("雲の中", "もうすぐ"): FXB.add(b, 0, "riser", 4)
        if n == "非常灯" and i >= 4: dr(D, b, "soft", i)
    elif kd == "pre":                                         # B: ベースを抜く。エレピとまるい和音、最後の2小節でスネアが詰まり、最後の1拍は全員休み
        lead(b, (MB if n == "B1" else MB2)[i]); gep(b, "x-----x-x-----x-"); mell(b, "x---------------"); pad(b)
        if i < L - 2: dr(D, b, "four", i, crash_=i % 8 == 0)
        else: snare_build(D, b, 2 if i == L - 2 else 3)
        if i == L - 2: FXB.add(b, 0, "riser", 4)
        if last: pirorin(PLK, S, b, 73, 96, 0, 8, 1.0, i)
    elif kd == "verse":                                       # A・地上・新しい歌・窓の雲・早口: エレピがはずみ、ドラムは場面ごとに変える
        mel = {"地上の階": MQ1, "A1": MA, "新しい歌": MN, "A2": MA2, "窓の雲": MW, "早口": MFQ}[n][i]; lead(b, mel)
        gep(b, ("x--x--x---x--x--", "x-----x-x-----x-")[i % 2]); sub(b, "x-------x-------")
        if n in ("A1", "A2", "早口", "新しい歌"): rub(b, i)
        style = {"地上の階": "soft", "A1": "twostep", "新しい歌": "bounce", "A2": "bounce", "窓の雲": "two", "早口": "drive"}[n]
        dr(D, b, style, i, crash_=i % 8 == 0, fill="short" if (i % 4 == 3 and not last) else ("cresc" if last and n == "早口" else None))
        if n == "地上の階" and i % 2 == 0: crystal(b, i, 4)
        if n == "A2" and i % 4 == 2: crystal(b, i, 4)
        if n == "早口" and i % 3 == 2: pirorin(PLK, S, b, 73, 92, 0, 6, 2.0, i)
        if last and n in ("新しい歌",): D.set(b, "x...x...x...x...", "............xxxx", "x.x.x.x.x.x....."); FXB.add(b, 0, "riser", 4)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass（153・半分の速さ中心・変ニ長調）。人間の打ち込み（11/30 10:19（1本目）。主音を鳴らしながら半音下からハンマリングするギター・♭Ⅱ→Ⅰ）を土台にした曲。"
          "午前10時19分発、雲の上の展望台へ上るガラスのエレベーター。伴奏なしのリードの1句（半音下からすべり上がる）から始まり、♭Ⅱ→Ⅰ がエレベーターのチャイム。"
          "途中で一度止まり（非常灯）、また動いて最上階へ。最後は始まりと同じ1句にもどり、チャイムで扉が開く。形はくじ（種 10193）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(_sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="pushed", human=0.3)
from cc_fix import fix as _fix; _fix(_sys.argv[1])
from vt3x_lib import load, save, scene_gain
# k5: エレピは DX のガラス（頭をやわらげた版）。A・B の下げ幅は k4 のまま
# k2: k1（7.84）は サビが A より -0.6dB・ドロップ -20・チャイム -20（KFB の山が A より小さい）→ 編曲の側（パートの音量）で
#   A・B を少し下げ、サビ・ドロップ・チャイムで強まるパートを上げる。伴奏なしの1句も上げる
scene_gain(_sys.argv[1], S, {"A1": 0.88, "A2": 0.88, "B1": 0.88, "B2": 0.88, "地上の階": 0.88, "窓の雲": 0.85, "早口": 0.88, "新しい歌": 0.85, "ひとりの1句": 2.0})
scene_gain(_sys.argv[1], S, {"別の和音のサビ": 1.3, "サビ1": 1.5, "サビ2": 1.55, "ドロップ": 1.7, "チャイム": 1.45},
           only=lambda p: p["role"].startswith(("主役", "曲がるスーパーソウ", "まるい和音", "サブベース", "ゴムのベース", "キック", "スネア", "DX のクリスタル", "チャイム")))
js = load(_sys.argv[1])
MIXDB = {}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "popLeadClear"]
save(_sys.argv[1], js)
