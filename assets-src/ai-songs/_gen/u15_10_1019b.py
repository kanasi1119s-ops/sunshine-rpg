# U15-10「1130_1019b（仮）」— 2026-12-08 人間「次」（15曲の10曲め）。インスト。
# 元: 打ち込み（耳コピ）11/30 10:19（2本目）。132 BPM・イ長調・シンセ（声部5つ）とサブベース。2オクターブを行き来する跳ぶ分散和音
#   （G#5 → G#3 → E4 → B4 → A4 → E5 …）。和音は C → Amaj7 → A → E → Esus4 → A → F#m7 → F#m → Amaj7 → Esus4（調の外の C から主和音へ＝♭Ⅲ → Ⅰ）。
#   ベースは E → F# → B → D と動く。
# ジャンル: シンセポップ（80年代のシンセの音 × 今のブレイクビート）。これまでの全曲で1曲（vt3_25）だけ。9曲めのレゲエ版は人間に「やめましょう」と言われた。
# 決まり（15曲で学んだこと）: 元の形（跳ぶ分散和音・♭Ⅲ → Ⅰ）を土台にする。旋律・場面・音はこの曲のために書いた。
# 形: くじ（form_dice.py --skeleton 101961 262 132 --min-chorus 2）。始まり＝曲のいちばん静かな場面から／終わり＝全員で1打して止まる。
#   種 101955〜101960 は、始まり方か終わり方が最近の曲（0516 の KFB 版・キュートコア版・9曲め）と同じだったので使わなかった。
#   旋律の芯（くじ）: 休みから入って、高い音を1つだけ強く鳴らす。崩し: 句の長さを 3・3・2 小節に／わざと1小節まるごと休む／芯をさかさまにして戻す。
#   リズム（くじ）: 山はブレイクビート（16分のゴーストが入る型）、静かな場面と A は4つ打ち。
# 物語: 午前10時19分、ガソリンスタンドの洗車機。入口で順番を待つ車の中 → ゲートが上がって中へ → シャワーの水 → 色つきの泡（ピンクと水色）→
#   回るブラシ（シンセのソロ）→ 暗いトンネル → ワックス（ドロップ）→ ドライヤーの強い風（早口）→ 外へ出て光の中へ（全員で1打）。
# この曲だけの音: 回るブラシ＝小さく脈打つパッドを左右で交互に鳴らす「シュッシュッ」。元の跳ぶ分散和音＝シャワーの水の粒（プラック）。
#   ♭Ⅲ → Ⅰ（Cmaj7 → Amaj7）は泡の色が変わる所で、ベルを1つ。
# 音: やわらかいシンセのリード（はじめはレトロウェーブ）・FM のピアノ（和音）・明るいパッド・シンセのブラス・ポップなシンセベース（8分）・プラック・ベル・electro のドラム。
#   9曲め（KFB）で使った音は使わない。クラップ・フルート・オカリナ・オーケストラの楽器は使わない。
from cc4_lib import *
import os as _os, sys as _sys
VOCAL = False

S = Song("99", "u15-1019b", "1130_1019b（仮）", "10:19b", 132, 4, "A", "major", "シンセポップ（インスト・人間の打ち込みの形から）")
S.kit = "electro"; S.flags = S.flags + " --space hall --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.24
def chk(name, bars):
    for k, s in enumerate(bars):
        t = sum(float(x.split(":")[1].split(">")[0].rstrip("!")) for x in s.split())
        assert abs(t - 4) < 1e-6, (name, k, t, s)
    return bars

AM7, A, E, ES, FSM, DM7, CM7, BM, CSM = "Amaj7", "A", "E", "Esus4", "F#m7", "Dmaj7", "Cmaj7", "Bm7", "C#m7"
CH = [DM7, E, CSM, FSM, DM7, E, CM7, AM7, BM, CSM, DM7, ES]
CHH = [DM7, E, CSM, FSM, CM7, AM7, BM, ES]
VA = [A, E, FSM, DM7] * 2
HOOK = [CM7, AM7, CM7, AM7, FSM, ES, DM7, E]
SOL = [FSM, DM7, A, E] * 2
SCN = [("順番を待つ", "intro", [AM7, E, FSM, DM7, AM7, E, FSM, DM7, CM7, AM7]), ("ゲート", "verse", VA), ("シャワー", "pre", [BM, CSM, DM7, E]),
       ("B1", "pre", [FSM, E, DM7, ES]), ("泡のサビ", "chorus", CH), ("シャワー2", "pre", [BM, CSM, DM7, E, FSM, ES]), ("半分のサビ", "chorus", CHH),
       ("ブラシ", "solo", SOL), ("フック", "drop", HOOK), ("トンネル", "verse", [FSM, DM7, A, E] * 3), ("フック2", "drop", HOOK),
       ("B2", "pre", [FSM, E, DM7, BM, CSM, DM7, ES, E]), ("ブラシ2", "solo", SOL[:4]), ("A3", "verse", VA), ("色が変わるサビ", "chorus", CHH),
       ("ワックス", "drop", [DM7, E, FSM, CM7] * 2), ("最後のサビ", "chorus", CH), ("ドライヤー", "verse", [BM, CSM, DM7, E] * 2), ("外へ", "outro", [AM7])]
for n, k, chs in SCN: S.scene(n, len(chs), k, chs)
S.plain_scenes = tuple(n for n, *_ in SCN)
D = S.drumkit(); LY = Lyrics(S)
c0 = lambda b: S.chords[b].split("|")[0]

# ================= 旋律（イ長調）=================
MW = chk("順番を待つ", ["R:2 E5:0.5 F#5:0.5 A5:1!", "G#5:2 E5:1 R:1", "R:2 C#5:0.5 E5:0.5 A5:1!", "F#5:3 R:1",
                        "R:2 E5:0.5 F#5:0.5 B5:1!", "B5:1 G#5:1 E5:2", "R:2 F#5:0.5 E5:0.5 C#5:1", "C#5:4", "R:2 E5:0.5 G5:0.5 B5:1!", "G#5:2 R:2"])
# A: 1小節の短い句をたたみかける。6小節めはまるごと休む（息をのむ）。7小節めは芯をさかさま（上から下りる）
MA = chk("ゲート", ["R:0.5 C#5:0.5 E5:0.5 A5:0.5! E5:1 R:1", "R:0.5 B4:0.5 E5:0.5 G#5:0.5! E5:1 R:1", "R:0.5 A4:0.5 C#5:0.5 F#5:0.5! C#5:1 R:1",
                    "R:0.5 F#4:0.5 A4:0.5 D5:0.5! C#5:1 R:1", "R:0.5 C#5:0.5 E5:0.5 B5:1! A5:0.5 E5:1", "R:4",
                    "R:0.5 A5:0.5 F#5:0.5 C#5:0.5 A4:1 R:1", "R:0.5 F#4:0.5 A4:0.5 C#5:0.5 E5:2"])
MA3 = chk("A3", ["R:0.5 C#5:0.5 E5:0.5 A5:0.5! E5:1 R:1", "R:0.5 B4:0.5 E5:0.5 B5:0.5! G#5:1 R:1", "R:0.5 A4:0.5 C#5:0.5 A5:0.5! F#5:1 R:1",
                 "R:0.5 F#4:0.5 A4:0.5 F#5:0.5! E5:1 R:1", "R:0.5 E5:0.5 A5:0.5 C#6:1! B5:0.5 A5:1", "R:4",
                 "R:0.5 C#6:0.5 A5:0.5 F#5:0.5 C#5:1 R:1", "R:0.5 F#4:0.5 A4:0.5 C#5:0.5 D5:2"])
# シャワー（倍の速さ）: 高い音から下りてくる
MSH = chk("シャワー", ["F#5:0.25 E5:0.25 D5:0.25 B4:0.25 R:0.5 D5:0.5 F#5:0.5 A5:0.5! F#5:0.5 D5:0.5",
                       "G#5:0.25 E5:0.25 C#5:0.25 B4:0.25 R:0.5 C#5:0.5 E5:0.5 G#5:0.5! E5:0.5 C#5:0.5",
                       "A5:0.25 F#5:0.25 E5:0.25 C#5:0.25 R:0.5 F#5:0.5 A5:0.5 C#6:0.5! A5:0.5 F#5:0.5",
                       "B5:0.25 G#5:0.25 E5:0.25 B4:0.25 R:0.5 E5:1 G#5:1 R:0.5"])
# シャワー2（倍の速さ）: 低い音から6度以上跳ぶ
MSH2 = chk("シャワー2", ["R:0.5 D4:0.5 B4:1! A4:0.5 F#4:0.5 R:1", "R:0.5 E4:0.5 C#5:1! B4:0.5 G#4:0.5 R:1", "R:0.5 F#4:0.5 D5:1! C#5:0.5 A4:0.5 R:1",
                         "R:0.5 G#4:0.5 E5:1! D#5:0.5 B4:0.5 R:1", "R:0.5 A4:0.5 F#5:1! E5:0.5 C#5:0.5 R:1", "R:0.5 B4:0.5 A5:2! R:1"])
MB1 = chk("B1", ["R:1 C#5:1 E5:1 F#5:1", "G#5:2 E5:2", "R:1 D5:1 F#5:1 A5:1!", "A5:2 B5:2"])
# B2: 3小節の句 → 3小節の句 → 2小節（崩し: 3・3・2）
MB2 = chk("B2", ["R:1 C#5:1 E5:1 F#5:1", "G#5:2 B5:1! G#5:1", "F#5:4", "R:1 D5:1 F#5:1 A5:1", "B5:1! G#5:1 E5:2", "F#5:4", "R:2 A5:1 B5:1", "G#5:3 R:1"])
# 泡のサビ（別の和音）: 同じ音を連打してから跳ぶ
MCH = chk("泡のサビ", ["R:0.5 A4:0.5 A4:0.5 A4:0.5 F#5:1.5! E5:0.5", "E5:1 B4:1 G#4:2", "R:0.5 G#4:0.5 G#4:0.5 G#4:0.5 E5:1.5! C#5:0.5", "C#5:1 A4:1 F#4:1 R:1",
                       "R:0.5 A4:0.5 A4:0.5 A4:0.5 A5:1.5! F#5:0.5", "G#5:1 E5:1 B4:2", "R:0.5 G4:0.5 G4:0.5 G4:0.5 E5:1.5! D5:0.5", "C#5:3 R:1",
                       "R:0.5 B4:0.5 B4:0.5 B4:0.5 F#5:1.5! D5:0.5", "E5:1 G#5:1 B5:2!", "A5:1 F#5:1 C#5:1 E5:1", "E5:3 R:1"])
MCH4 = MCH[:10] + chk("最後のサビ", ["A5:1 C#6:1! B5:1 A5:1", "B5:2 E5:2"])
# 半分のサビ: 1小節の短い句をたたみかける
MHF = chk("半分のサビ", ["R:1 F#5:1! E5:1 C#5:1", "R:1 G#5:1! E5:1 B4:1", "R:1 E5:1! C#5:1 G#4:1", "R:1 A5:1! F#5:1 C#5:1",
                         "R:1 G5:1! E5:1 B4:1", "R:1 G#5:1! E5:1 C#5:1", "R:1 F#5:1! D5:1 B4:1", "A4:2 B4:2"])
# 色が変わるサビ: 1拍早く食って入る（次の小節の頭の音を 3.5 拍めから）
MCC = chk("色が変わるサビ", ["F#5:1.5! E5:0.5 C#5:1 R:0.5 G#5:0.5", "G#5:1 E5:1 B4:1 R:0.5 E5:0.5", "E5:1 C#5:1 G#4:1 R:0.5 A5:0.5", "A5:1 F#5:1 C#5:1 R:0.5 G5:0.5",
                             "G5:1 E5:1 B4:1 R:0.5 G#5:0.5", "G#5:1 E5:1 C#5:1 R:0.5 F#5:0.5", "F#5:1 D5:1 B4:1 R:0.5 B4:0.5", "A4:3 R:1"])
# トンネル: 4小節のばす長い句。3つめの句は芯をさかさまにして戻す
MTN = chk("トンネル", ["R:1 C#5:0.5 E5:0.5 A5:1! F#5:1", "F#5:4", "E5:4", "E5:2 R:2",
                       "R:1 C#5:0.5 F#5:0.5 A5:1! C#6:1", "A5:4", "A5:2 G#5:2", "B5:2 R:2",
                       "R:1 A5:0.5 F#5:0.5 C#5:1 A4:1", "A4:4", "C#5:4", "B4:2 R:2"])
# ブラシ（シンセのソロ）
MSO = chk("ブラシ", ["R:0.5 F#5:0.25 G#5:0.25 A5:0.5! C#6:0.5 A5:0.5 G#5:0.5 F#5:1", "D5:0.5 F#5:0.5 A5:0.5 C#6:1! A5:0.5 F#5:0.5 R:0.5",
                     "E5:0.25 F#5:0.25 A5:0.5 E5:0.5 C#5:0.5 A4:1 R:1", "B4:0.5 E5:0.5 G#5:0.5 B5:1! G#5:0.5 E5:1",
                     "R:0.5 C#6:0.5! B5:0.25 A5:0.25 F#5:0.5 E5:0.5 C#5:0.5 F#5:1", "A5:2 F#5:1 D5:1", "C#5:0.5 E5:0.5 A5:0.5 C#6:0.5 B5:0.5 A5:0.5 E5:1", "G#5:2 B5:2"])
# ドライヤー（早口）: 高い音から下りてくる
FQ = ["B5:0.25 A5:0.25 F#5:0.25 D5:0.25 B4:0.5 D5:0.5 F#5:0.5 D5:0.5 B4:0.5 A4:0.5", "C#6:0.25 B5:0.25 G#5:0.25 E5:0.25 C#5:0.5 E5:0.5 G#5:0.5 E5:0.5 C#5:0.5 B4:0.5",
      "C#6:0.25 A5:0.25 F#5:0.25 D5:0.25 A4:0.5 D5:0.5 F#5:0.5 A5:0.5 F#5:0.5 D5:0.5", "B5:0.25 G#5:0.25 E5:0.25 B4:0.25 G#4:0.5 B4:0.5 E5:0.5 G#5:0.5 B5:0.5! R:0.5"]
MFQ = chk("ドライヤー", FQ + FQ[:3] + ["B5:0.25 G#5:0.25 E5:0.25 B4:0.25 E5:1 G#5:1 R:1"])

# ================= 楽器 =================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
# v2: v1（8.00）は レトロウェーブのリードの頭に「パチッ」（ドラムを抜いても残り、リードだけでも出た）→ リードだけで4つ試して、出ない2つのうち
#   サビだけでくらべて点の高い surgeFriendly に替えた（レトロウェーブ 7.85・surgeFriendly 7.95・surgeConvex 7.92）
LEAD = S.track("主役（やわらかいシンセのリード）", "lead", patch=_os.environ.get("LP_", "surgeFriendly"), volume=0.07, mono=False, pan=0.0, reverb=0.22, attack=0.015, release=0.12, fx=[LP(4800), DL(0.75, 0.14, 0.24)])
FMP = [S.track(f"FM のピアノ（和音）{i + 1}", "keys", patch="surgeKeysFmPiano1", volume=0.05, pan=(-0.3, 0.0, 0.3)[i], reverb=0.22, duck=0.12, fx=[HP(200), LP(5200)]) for i in range(3)]
PAD = [S.track(f"明るいパッド{i + 1}", "pad", patch="surgePadBright", volume=0.018, pan=(-0.35, 0, 0.35)[i], reverb=0.35, fx=[LP(4600)]) for i in range(3)]
BRS = [S.track(f"シンセのブラス{i + 1}", "lead", patch="kfbSynthBrass", volume=0.03, pan=(-0.4, -0.12, 0.12, 0.4)[i], reverb=0.2, duck=DUCK, fx=[HP(200), LP(4400)]) for i in range(4)]
# v3: プラック（surgeNicePluck）は跳ぶ音の頭に「パチパチ」（ドラムを抜いた後半 45 小節で 6 か所、水の粒だけで 12 か所）→ 水の粒だけで4つ試して、
#   出なかった ベルのピアノ（surgeKeysBellPiano）に替えた（FM のベルのプラック 3・DX のプラック 5）
DROP = S.track("シャワーの水の粒（跳ぶ分散和音のベルのピアノ）", "lead", patch=_os.environ.get("WP_", "surgeKeysBellPiano"), volume=0.032, pan=0.3, reverb=0.3, attack=float(_os.environ.get("WA_", "0")), fx=[LP(int(_os.environ.get("WL_", "5200"))), DL(0.75, 0.2, 0.3)])
BR = [S.track(f"回るブラシ（{['左', '右'][i]}）", "pad", patch="surgePadMwPulsating", volume=0.02, pan=(-0.7, 0.7)[i], reverb=0.2, fx=[HP(400), LP(4200)]) for i in range(2)]
BELL = S.track("泡の色が変わるベル", "bell", patch="surgeBell1", volume=0.045, mono=True, pan=-0.2, reverb=0.45, fx=[LP(6000)])
BASS = S.track("ポップなシンセベース（8分）", "bass", patch="surgeBassPop", volume=0.06, pan=0.0, duck=0.2, fx=[LP(2400)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.035, pan=0.0, duck=0.25)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・落ちる）", 0.04, 0.1, 0.34), FXT("効果音2（きらめき）", 0.03, -0.15, 0.34)])

def tones(b, lo, hi): pcs = {v % 12 for v in voice(c0(b), 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def fmp(b, pat, center=64): chord_tracks(S, FMP, b, pat, center)
def pad(b): chord_tracks(S, PAD, b, "x---------------", 64)
def brass(b, pat): pump_chords(S, BRS, b, pat, 60)
def bass8(b, k=0, mode="8"):
    """ポップなシンセベース: 8分で根音、ときどきオクターブ上と5度（シンセポップの型）"""
    r = low_root(c0(b), 33)
    if mode == "8": seq = [r, r, r + 12, r, r, r + 7, r + 12, r] if k % 2 == 0 else [r, r, r + 12, r, r + 7, r, r + 10 if "m" in c0(b) and "maj" not in c0(b) else r + 12, r + 7]
    else: seq = [r, None, None, r, None, None, r + 12, None]
    out = []
    for m in seq: out.append(f"{N(m)}:0.5" if m is not None else "R:0.5")
    BASS.bar(b, " ".join(out))
def sub(b): SUB.bar(b, f"{N(low_root(c0(b), 21))}:4")
def water(b, k, dense=False):
    """シャワーの水の粒: 元の打ち込みの「2オクターブを行き来する跳ぶ分散和音」（高い → 低い → 中 → 上）"""
    hi = tones(b, 76, 88); lo = tones(b, 52, 62); md = tones(b, 64, 76)
    seq = [hi[-1], lo[0], md[0], md[2 % len(md)], md[1], hi[0], md[1], lo[1 % len(lo)]]
    if dense: DROP.bar(b, " ".join(f"{N(seq[(j + k) % 8])}:0.5" for j in range(8)))
    else: DROP.bar(b, f"R:0.5 {N(seq[0])}:0.5 R:0.5 {N(seq[1])}:0.5 {N(seq[2])}:0.5 R:0.5 {N(seq[3])}:0.5 {N(seq[5])}:0.5")
def brush(b, k):
    """回るブラシ: 小さく脈打つパッドを、左右で交互に（8分の裏表）"""
    v = sorted(voice(c0(b), 62, 3))
    BR[0].bar(b, " ".join(f"{N(v[j % 3])}:0.5 R:0.5" for j in range(4)))
    BR[1].bar(b, " ".join(f"R:0.5 {N(v[(j + 1) % 3] + 12)}:0.5" for j in range(4)))
def color(b): BELL.bar(b, "R:0.5 G5:1.5! E5:2" if c0(b) == CM7 else "G#5:2! E5:2")         # ♭Ⅲ → Ⅰ（G → G#）

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "順番を待つ":                                    # いちばん静か: 待つ車の中。FM のピアノとパッド、旋律は小節のまん中から。後半で4つ打ちのキックだけ
        LEAD.bar(b, MW[i]); fmp(b, "x-------x-------" if i % 2 else "x---------------", 64); pad(b)
        if i >= 4: sub(b)
        if i >= 6: D.set(b, "x...x...x...x...", "." * 16, "..x...x...x...x.")
        if c0(b) == CM7 or (i == 9): color(b)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "外へ":                                         # 外へ出て光の中へ: 全員で1打して止まる
        LEAD.bar(b, "A5:1! R:3"); brass(b, "x---............"); fmp(b, "x---............", 64); BASS.bar(b, f"{N(low_root(AM7, 33))}:1 R:3"); SUB.bar(b, f"{N(low_root(AM7, 21))}:1.5 R:2.5")
        D.set(b, "X...............", "X...............", "................"); D.cym(b, "C2:4"); FXB.add(b, 0, "impact", 2)
    elif kd == "verse":                                       # ゲート・トンネル・A3・ドライヤー
        if n in ("ゲート", "A3"):
            LEAD.bar(b, (MA if n == "ゲート" else MA3)[i]); fmp(b, ("x--x--x---x--x--", "x-----x-x-----x-")[i % 2]); bass8(b, i); sub(b)
            if (n == "ゲート" and i == 5) or (n == "A3" and i == 5):                         # 1小節まるごと休む（息をのむ）: ドラムも止めて、ブラシの音だけ
                brush(b, i)
            else: dr(D, b, "four", i, crash_=i == 0, fill="short" if i == L - 1 else None)
            if i % 4 == 2: water(b, i)
        elif n == "トンネル":                                  # 暗いトンネル: 長くのばす旋律、パッドとブラシ、ベースは半分
            LEAD.bar(b, MTN[i]); pad(b); brush(b, i); bass8(b, i, "half"); sub(b)
            dr(D, b, "soft", i, crash_=i % 4 == 0, fill="short" if i % 4 == 3 else None)
            if last: FXB.add(b, 0, "riser", 4)
        else:                                                 # ドライヤーの強い風: 16分の早口、ブラスと水の粒、前のめりの8ビート
            LEAD.bar(b, MFQ[i]); brass(b, "x--x--x-x--x--x-"); water(b, i, True); bass8(b, i); sub(b)
            dr(D, b, "drive", i, crash_=i % 4 == 0, fill="cresc" if last else None)
            if last: FXB.add(b, 0, "riser", 4)
    elif kd == "pre":                                         # シャワー（倍の速さ）・B
        if n.startswith("シャワー"):
            LEAD.bar(b, (MSH if n == "シャワー" else MSH2)[i]); water(b, i, True); fmp(b, "x-x-x-x-x-x-x-x-", 66); bass8(b, i); sub(b)
            dr(D, b, "drive", i, crash_=i == 0, fill="cresc" if last else None)
            if last: FXB.add(b, 0, "riser", 4)
        else:
            LEAD.bar(b, (MB1 if n == "B1" else MB2)[i]); fmp(b, "x-----x-x-----x-"); pad(b); bass8(b, i, "half"); sub(b)
            if i < L - 2: dr(D, b, "four", i, crash_=i == 0)
            else: snare_build(D, b, 2 if i == L - 2 else 3)
            if i == L - 2: FXB.add(b, 0, "riser", 4)
    elif kd == "chorus":                                      # サビ: ブラス（3・3・2）・FM のピアノ・8分のベース・ブレイクビート（半分のサビは半分の速さ）
        mel = {"泡のサビ": MCH, "半分のサビ": MHF, "色が変わるサビ": MCC, "最後のサビ": MCH4}[n][i]; LEAD.bar(b, mel)
        brass(b, ("x--x--x-x-------", "x--x--x-x---x---")[i % 2]); fmp(b, "x-------x-------", 66); bass8(b, i); sub(b)
        if n == "半分のサビ": kfb_half(D, b, i, cr=i % 4 == 0, roll=last)
        else: dr(D, b, "funk", i, crash_=i % 4 == 0, fill="toms" if i == L - 1 else ("short" if i % 4 == 3 else None))
        if c0(b) in (CM7,) or (c0(b) == AM7 and i > 0 and S.chords[b - 1] == CM7): color(b)
        if i % 4 == 1: water(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2); pad(b)
    elif kd == "solo":                                        # 回るブラシ（シンセのソロ）: ブラシの左右・FM のピアノ・ベース
        LEAD.bar(b, MSO[i]); brush(b, i); fmp(b, "x--x--x---x--x--"); bass8(b, i); sub(b)
        dr(D, b, "bounce", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
    elif kd == "drop":                                        # フック（歌なし）・ワックス（ドロップ）: 水の粒の分散和音・ブラス・色が変わるベル
        water(b, i, True); brass(b, ("x-------x--x--x-", "x--x--x-x-------")[i % 2]); bass8(b, i); sub(b)
        if n == "ワックス": dr(D, b, "score", i, crash_=i % 4 == 0, fill="toms" if last else None); pad(b) if i % 4 == 0 else None
        else: dr(D, b, "funk", i, crash_=i % 4 == 0, fill="short" if last else None)
        if c0(b) == CM7 or (c0(b) == AM7 and S.chords[b - 1] == CM7): color(b)
        if i == 0: FXB.add(b, 0, "impact", 2)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。シンセポップ（132・イ長調）。人間の打ち込み（11/30 10:19（2本目）。2オクターブを跳ぶ分散和音・♭Ⅲ→Ⅰ）を土台にした曲。"
          "午前10時19分、ガソリンスタンドの洗車機。順番を待つ車の中 → シャワー → 色つきの泡 → 回るブラシ（左右で交互に脈打つパッド・シンセのソロ）→ トンネル → ワックス → "
          "ドライヤーの風 → 外へ出て、全員で1打して止まる。元の跳ぶ分散和音はシャワーの水の粒、♭Ⅲ→Ⅰ は泡の色が変わるベル。形はくじ（種 101961）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(_sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="pushed", human=0.3)
from cc_fix import fix as _fix; _fix(_sys.argv[1])
from vt3x_lib import load, save, scene_gain
# v4: v3（7.97）は トンネル→フック2 で仕上げが -1.8dB 下げる段差（静かなトンネルを持ち上げて、次で下ろしていた）・最後のサビがワックスより小さい・
#   サビと A の差 +1.4dB → トンネルはパートの音量で大きくし、サビ（とくに最後）で強まるパートを上げる
scene_gain(_sys.argv[1], S, {"トンネル": 1.35})
scene_gain(_sys.argv[1], S, {"泡のサビ": 1.45, "半分のサビ": 1.4, "色が変わるサビ": 1.45, "最後のサビ": 1.75, "フック": 1.3, "フック2": 1.3, "ワックス": 1.5},
           only=lambda p: p["role"].startswith(("主役", "シンセのブラス", "ポップなシンセベース", "サブベース", "キック", "スネア", "シャワーの水の粒")))
js = load(_sys.argv[1])
MIXDB = {}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "popLeadClear"]
save(_sys.argv[1], js)
