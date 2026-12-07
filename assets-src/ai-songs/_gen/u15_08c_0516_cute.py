# U15-08c「1130_0516（仮）キュートコア版」— 2026-12-07 人間「kawaii𝐅𝐮𝐭𝐮𝐫𝐞base版とキュートコア版も作りましょう」
# もとの版: u15_08_0516.py（ロック・7.54）。元の旋律（A・A2・A3・B・サビ）と「B♭・B♭ → F」の時計の形はそのまま使い、1音上げる（イ短調／ハ長調）。
# 決まり: docs/sound/cutecore-rules.md（芯 1〜6）。土台の音は cc4_lib（下書きの音: FM と DX の電子ピアノ・Naked のドラム・温かい矩形波のベース）。
#   芯1 かわいい × 過激: ペダルを踏む「カチッ」で、同じ旋律が かわいい音 ↔ つぶれた音（ビットクラッシュ＋ひずみ）に切りかわる。フックの2小節はブレイクコアの爆発。
#   芯2 KFB のドロップ: 半分のサビ（半分の速さ・スーパーソウ・浅いポンプ・前の1拍は全員休み）。
#   芯3 動く和音: 切り和音の刻みが場面で 8分 → 16分 → 3・3・2 と変わる。スーパーソウは下からしゃくって入る。
#   芯4 こたえる役: ノイズの子（高い小人の声のシンセ）が、オルゴールの時計の形にこたえる（声は入れない）。
#   芯5 甘い旋律: 新しい歌は 低い音から6度以上跳ぶ／小節のまん中から入る。Ⅳ → Ⅳm → Ⅲm → Ⅵm のフック、Ⅳ → Ⅲm → Ⅵm の別の和音のサビ。
#   芯6 この曲だけ: ペダルの「カチッ」で音が切りかわる。最後はノイズの子が眠くなって、音の間がだんだん広がり（テンポを落とすように）、テープストップで止まる。
# 物語: 朝5時16分、片づけ中のライブハウス。うっかりエフェクターのスイッチを踏む「カチッ」。ペダルの中から、かわいいノイズの子が飛び出してフロアで暴れる。
#   時計が鳴ると、だんだん眠くなって、ペダルの中に帰っていく。
# 形: くじ（form_dice.py --skeleton 5162 255 170 --min-chorus 2 --not-start ドラム → 種 5163）。始まり＝効果音ひとつ → すぐ旋律。
#   引き直し: 終わり方「楽器が抜けて1つ残る」は 1129 の KFB 版（B5 が1つ残る）と同じなので、「テンポを落として終わる」にした（作曲ソフトは途中でテンポを変えられないので、音の長さを倍々にのばして書く）。
from cc4_lib import *
import os as _os, sys as _sys, re as _re
VOCAL = False

UPK = 2                                                                                        # 元の曲（ト短調）から1音上げる
S = Song("99", "u15-0516c", "1130_0516（仮）キュートコア版", "05:16 Cutecore", 170, 4, "A", "minor", "キュートコア × Kawaii future bass（インスト・人間の打ち込みの形から）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.24; S.flags = S.flags + " --space room --space-wet 0.1"

PC = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLAT = {"C#": "Db", "D#": "Eb", "F#": "Gb", "G#": "Ab", "A#": "Bb"}
def tch(ch, k=UPK):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); r = PC[(PCX[m[1]] + k) % 12]; return FLAT.get(r, r) + m[2]
    return "|".join(one(c) for c in ch.split("|"))
def tmel(s, k=UPK):
    out = []
    for tok in s.split():
        m = _re.match(r"^([A-G]#?\d)(:.*)$", tok)
        out.append(N(midi(m[1]) + k) + m[2] if m else tok)
    return " ".join(out)

# ================= 和音（元の調で書いて、1音上げる）=================
CA = ["Ebmaj9", "Gm9", "Ebmaj9", "Gm9", "Cm9", "Ebmaj7", "Bbsus4", "Gm9"]
CB = ["Cm9", "Eb6", "Bbsus4", "Bb", "Cm9", "Ebmaj9", "F", "F7"]
CC = ["Ebmaj9", "F6", "Gm9", "Bbmaj9", "Ebmaj9", "F7sus4", "Bbsus4|Bb", "Bb"]
CALT = ["Ebmaj9", "Dm7", "Gm9", "Bbmaj9", "Cm9", "F7sus4", "Bbsus4|Bb", "Bb"]                # 別の和音のサビ: Ⅳ → Ⅲm → Ⅵm
HOOK = ["Ebmaj9", "Ebm6", "Dm7", "Gm9"]                                                       # Ⅳ → Ⅳm → Ⅲm → Ⅵm
N1 = ["Gm9", "Ebmaj9", "Bbmaj9", "F6"]; N2 = ["Cm9", "Dm7", "Ebmaj9", "F7sus4"]
BUILD = ["Cm9", "Dm7", "Ebmaj9", "F"]
SCN = [("カチッ", "intro", ["Gm9"]), ("飛び出す", "chorus", CC), ("にせの立ち上げ", "pre", BUILD * 2), ("B1", "pre", CB),
       ("ノイズの子", "verse", N1 * 4), ("B2", "pre", CB * 2), ("サビ1", "chorus", CC), ("フック", "drop", HOOK * 3),
       ("フロアを走る", "verse", N2 * 4), ("半分のサビ", "drop", CC), ("早口", "verse", CA * 2), ("にせの立ち上げ2", "pre", BUILD + BUILD[:2]),
       ("A", "verse", CA + CA[:2]), ("フック2", "drop", HOOK * 2), ("別の和音のサビ", "chorus", CALT * 2), ("A2", "verse", CA),
       ("最後のサビ", "chorus", CC * 2), ("眠くなる", "outro", ["Bb", "Bb", "Bb", "Bb"])]
for n, k, chs in SCN: S.scene(n, len(chs), k, [tch(c) for c in chs])
S.plain_scenes = tuple(n for n, *_ in SCN)
SCL = {9, 11, 0, 2, 4, 5, 7}                                                                  # イ短調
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
MB2 = MB[:4] + ["G5:0.5 F5:0.5 D#5:1 C5:1 D#5:1", "G5:2 A#5:2!", "A5:1 G5:1 F5:1 A5:1", "F5:3 R:1"]          # B2 の後半: 上から下りて、また上がる
MC = ["A#4:0.5! A#4:0.5 R:0.5 F5:1.5! D#5:0.5 D5:0.5", "C5:1 A4:1 F4:2", "A#4:0.5! A#4:0.5 R:0.5 F5:1.5! G5:0.5 F5:0.5", "D5:2 R:1 C5:0.5 D5:0.5",
      "D#5:0.5! D#5:0.5 R:0.5 A#5:1.5! G5:0.5 F5:0.5", "F5:1 D#5:0.5 D5:0.5 C5:2", "D#5:1 D5:1 C5:1 D5:1", "A#4:3 R:1"]
MC2 = MC + MC[:6] + ["D#5:0.5 F5:0.5 G5:1! F5:1 D#5:1", "D5:3 R:1"]
MCALT = MC[:1] + ["C5:1 A4:1 F4:2"] + MC[2:4] + ["D#5:0.5! D#5:0.5 R:0.5 A#5:1.5! G5:0.5 F5:0.5", "F5:1 D#5:0.5 D5:0.5 C5:2", "D#5:1 D5:1 C5:1 D5:1", "A#4:3 R:1"]
# 新しい歌1（ノイズの子）: くじの句「低い音から6度以上跳ぶ」
NEW1 = ["D4:0.5 R:0.25 A#4:0.75 A4:0.5 G4:0.5 R:0.5 F4:1", "G4:1.5 D#4:0.5 R:0.5 G4:0.5 A#4:1",
        "D4:0.5 R:0.25 C5:0.75 A#4:0.5 A4:0.5 R:0.5 F4:1", "A4:3 R:1",
        "D4:0.5 R:0.25 D5:0.75 C5:0.5 A#4:0.5 R:0.5 A4:1", "G4:1 A#4:0.5 G4:0.5 D#4:2",
        "F4:0.5 R:0.25 D5:0.75 C5:0.5 D5:0.5 R:0.5 F5:1", "D5:2 C5:1 R:1"]
NEW1 = NEW1 + NEW1[:4] + ["D4:0.5 R:0.25 D5:0.75 F5:0.5 D5:0.5 R:0.5 A#4:1", "G4:1.5 A#4:0.5 D#5:2", "D5:0.5 C5:0.5 A#4:0.5 A4:0.5 F4:1 A4:1", "A4:3 R:1"]
# 新しい歌2（フロアを走る）: くじの句「小節のまん中から入る」
NEW2 = ["R:2 G5:0.5 F5:0.5 D#5:1", "D5:1.5 C5:0.5 A4:1 R:1", "R:2 G5:0.5 A#5:0.5 G5:1", "F5:3 R:1",
        "R:2 C6:0.5 A#5:0.5 G5:1", "A5:1 F5:1 D5:2", "R:2 D#5:0.5 F5:0.5 G5:1", "F5:2 D#5:1 F5:1"]
NEW2 = NEW2 + NEW2[:6] + ["R:2 D#5:0.5 D5:0.5 C5:1", "C5:3 R:1"]

# ================= 楽器 =================
BS = Base(S, use=("epr", "epl", "pad", "bass", "saw"), saw_patch="kfbScoopChord")
# 切り和音は下書きの DX ではなく、つぶれたスタブ（かわいい × 過激）。点滅は使わない（CC 04 の音色と重なりすぎたため）
CUT = [S.track(f"つぶれたスタブ（切り和音）{i + 1}", "keys", patch="kfbCrushStab", volume=0.035, pan=(-0.25, 0.0, 0.25)[i], reverb=0.15, duck=0.25, fx=[LP(5200)]) for i in range(3)]
BS.cut = lambda b, pat, center=70: chord_tracks(S, CUT, b, pat, center)
LC = S.track("主役（かわいい音・ペダルを切った音）", "lead", patch="kfbOdinSquareLead", volume=0.07, mono=True, pan=0.0, reverb=0.24, fx=[LP(5200), DL(0.75, 0.14, 0.24)])
LX = S.track("主役（つぶれた音・ペダルを踏んだ音）", "lead", patch="kfbOdinSquareLead", volume=0.034, mono=True, pan=0.0, reverb=0.16,
             fx=[{"type": "bitcrusher", "bits": 5}, {"type": "tubescreamer", "gain": 12}, LP(4600), DL(0.5, 0.1, 0.2)])
ANS = answer_track(S, "ノイズの子（こたえる高い声のシンセ）", "kfbMunchkinVox", 0.045, 0.24, 0.3, [LP(5200), DL(0.5, 0.16, 0.22)])
BOX = S.track("オルゴール（時計の形）", "bell", patch="kfbMusicBox", volume=0.05, mono=True, pan=-0.2, reverb=0.4, fx=[LP(6000)])
PLK = S.track("ピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.028, pan=0.25, reverb=0.2, fx=[LP(4200), DL(0.75, 0.3, 0.36)])
CK, CS = crush_tracks(S, 0.12, 0.08, bits=5)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・落ちる）", 0.04, 0.1, 0.34), FXT("効果音2（きらめき・グリッチ・ぴょん）", 0.034, -0.15, 0.34)])
CH = {}
PEDAL = {}                                                                                    # 小節 → つぶれた音か（True）

def tones(b, lo, hi): pcs = {v % 12 for v in voice(c0(b), 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def lead(b, s, crushed=False):
    (LX if crushed else LC).bar(b, tmel(s)); PEDAL[b] = crushed
def click(b, at=3.75):
    """ペダルを踏む「カチッ」: つぶれたスネアの短い1発＋グリッチ"""
    pop_hit(CS, b, at, 0.125); FXB.add(b, at, "glitch", 0.25)
def saw(b, pat): scoop_chords(S, BS.SAW, b, pat, 58)
def bass(b, k):
    BW = (("x..x..x.x.......", "0 0 4 3"), ("x..x..x...x..x..", "0 7 0 6 4"), ("x.....x.x..x....", "0 2 4 7"), ("x..x....x..x..x.", "0 0 4 4 2"))   # この曲のベース: 時計の 3・3・2
    BS.bass(b, *BW[k % 4], SCL)
CLK = {"Gm9": ("A#4", "F5"), "Ebmaj9": ("A#4", "G5"), "Ebm6": ("A#4", "F5"), "Dm7": ("A4", "F5"), "Bb": ("A#4", "F5"), "Bbmaj9": ("A#4", "F5")}
def clk_notes(b):
    org = {tch(c): v for c, v in CLK.items()}.get(c0(b), ("A#4", "F5")); return midi(org[0]) + UPK, midi(org[1]) + UPK
def box_clock(b, i):
    a, f = clk_notes(b)
    BOX.bar(b, f"R:0.75 {N(a)}:0.25 {N(a)}:0.25 R:0.75 {N(f)}:2" if i % 2 == 0 else f"R:0.75 {N(a)}:0.25 {N(a)}:0.25 R:0.25 {N(a - 3)}:0.5 {N(f - 2)}:2")
def kid(b, i):
    """ノイズの子がこたえる（オルゴールの時計の形のあと、拍のうらで高く）"""
    a, f = clk_notes(b)
    CH[b] = (f"R:3 {N(f + 12)}:0.25 {N(a + 12)}:0.25 R:0.25 {N(f + 12)}:0.25", f"R:2.5 {N(a + 12)}:0.5 {N(f + 12)}:0.5 R:0.25 {N(f + 14)}:0.25",
             f"R:3 {N(f + 12)}:0.25 {N(f + 12)}:0.25 {N(a + 12)}:0.5", f"R:2.5 {N(f + 10)}:0.25 {N(f + 12)}:0.25 {N(a + 12)}:1")[i % 4]

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "カチッ":                                       # 効果音ひとつ: ペダルを踏む「カチッ」 → すぐ旋律（つぶれた音で飛び出す）
        click(b, 0.0); FXB.add(b, 1.0, "kira", 1.5); FXB.add(b, 3.0, "pyon", 1.0)      # c2: 1秒の無音で始まっていた → 頭で「カチッ」
    elif kd == "chorus":                                    # サビ: 4小節ごとにペダルを踏みかえる（つぶれた ↔ かわいい）。ドラムは前のめりの8ビート
        mel = {"飛び出す": MC, "サビ1": MC, "別の和音のサビ": MCALT * 2, "最後のサビ": MC2}[n][i]
        cr = (i // 4) % 2 == (0 if n == "飛び出す" else 1)
        lead(b, mel, cr); BS.lh(b, i); BS.sub(b, "x-------x-------"); bass(b, i)
        BS.cut(b, ("x.x.x.x.x.x.x.x.", "x..x..x.x..x..x.")[i % 2] if cr else ("x...x.x...x.x...", "x.x...x...x.x.x.")[i % 2], 72)
        dr(D, b, "drive" if not cr else "score", i, crash_=i % 4 == 0, fill="short" if i % 4 == 3 else None)
        if cr and i % 2 == 1: CK.bar(b, "R:2 x:0.25 x:0.25 R:1.5")
        if i % 4 == 3 and not last: click(b)
        if i % 8 == 7 and n != "最後のサビ": pirorin(PLK, S, b, 74, 96, 0, 8, 2.0, i)
        if i == 0: FXB.add(b, 0, "impact", 1.5); BS.pad(b, 64)
    elif n in ("にせの立ち上げ", "にせの立ち上げ2"):          # にせの立ち上げ: スネアが詰まって上がるのに、最後で静かな場面へ落とす（つぶれたキックの「ドン」1発）
        step = min(2, i * 3 // (L - 1))                     # c3: 4分 → 8分 → 16分 のまま最後の小節で止める（途中で1拍空けると、そこで下がって聞こえた）
        if not last:                                        # c2: 最後の小節は全員止める（ベースと切り和音が残ると「急に小さくなる」に聞こえた）
            BS.sub(b, "x---x---x---x---"); BS.cut(b, ("x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[i % 2 if i >= L // 2 else 0], 70); snare_build(D, b, step); lead(b, ["R:0.5 A#4:0.5 C5:0.5 D5:0.5 R:0.5 D5:0.5 D#5:1", "F5:0.75 D#5:0.25 D5:0.5 C5:0.5 R:1 A#4:1", "R:0.5 D5:0.5 D#5:0.5 F5:0.5 R:0.5 F5:0.5 G5:1",
                                                     "A5:0.75 G5:0.25 F5:0.5 D#5:0.5 R:1 D5:1", "R:0.5 F5:0.5 G5:0.5 A5:0.5 R:0.5 A5:0.5 A#5:1", "C6:0.75 A#5:0.25 A5:0.5 G5:0.5 R:1 F5:1"][i % 6])
        else:
            D.set(b, "x" + "." * 15, "." * 16, "." * 16); CK.bar(b, "x:1 R:3"); FXB.add(b, 0, "subdrop", 2); BOX.bar(b, "R:2 " + N(clk_notes(b)[0]) + ":0.25 " + N(clk_notes(b)[0]) + ":0.25 R:1.5")
        if i == L - 2: FXB.add(b, 0, "riser", 4)
    elif kd == "pre":                                       # B: ベースを抜き、FM の電子ピアノの2音がはずむ。最後の小節は全員休みの前に崩す
        lead(b, (MB if n == "B1" else MB + MB2)[i]); BS.dyads(b, "x.x...x.x.x...x.", 64, 84, k=i); BS.pad(b, 63)
        dr(D, b, "four", i, crash_=i % 8 == 0, fill="cresc" if last else None)
        if i % 4 == 2: box_clock(b, i); kid(b, i)
        if last: pirorin(PLK, S, b, 74, 96, 0, 8, 1.0, i); lead(b, "F5:3 R:1")
    elif kd == "drop":                                      # フック・半分のサビ（KFB）: 半分の速さ・しゃくって入るスーパーソウ・浅いポンプ。フックはオルゴール ↔ ノイズの子、2小節のブレイクコアの爆発
        BS.lh(b, i); BS.sub(b, "X-..X-..X-..X-.." if (n != "半分のサビ" and not last) else "x-------x-------")   # c4: 場面の最後はふつうの刻みにもどして、次へなめらかに; bass(b, i + 1)
        saw(b, ("x-------x-------", "x-------x--x--x-", "x--x--x-x-------")[i % 3])
        if n == "半分のサビ":
            lead(b, MC[i], i in (4, 5)); kfb_half(D, b, i, cr=i % 4 == 0, roll=last)
            if i in (3, 5): click(b)
        else:
            box_clock(b, i); kid(b, i); BS.cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 72)
            if n == "フック" and i in (6, 7): burst(CK, CS, D, b, i)                         # ブレイクコアの爆発（ノイズの子が暴れる）
            else: kfb_half(D, b, i, cr=i % 4 == 0)
            if n == "フック2" and last: break_crumble(D, b, i)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif kd == "verse":                                     # 新しい歌・早口・A: たてノリ（4分キック・開いたハイハット）。FM の電子ピアノの2音、ノイズの子が4小節に1回
        mel = {"ノイズの子": NEW1, "フロアを走る": NEW2, "早口": MA3, "A": MA + MA2[6:8], "A2": MA2}[n][i]
        lead(b, mel, n == "早口" and i >= 8); BS.lh(b, i); BS.sub(b, "x-------x-------"); bass(b, i)
        BS.dyads(b, ("x.x...x.x.x...x.", "x...x.x...x.x.x.")[i % 2], 64, 84, k=i)
        dr(D, b, "four" if n in ("ノイズの子", "A2") else ("funk" if n == "フロアを走る" else "bounce"), i, crash_=i % 8 == 0, fill="short" if i % 4 == 3 else None)
        if i % 4 == 1: kid(b, i)
        if n == "早口" and i == 7: click(b)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
        if i == 0 and n == "ノイズの子": FXB.add(b, 0, "pyon", 1)
    elif n == "眠くなる":                                    # テンポを落とすように: 音の間が 4分 → 2分 → 全音符 → テープストップ。ドラムも抜けていく
        a, f = clk_notes(b)
        if i == 0:
            lead(b, "A#4:1 A#4:1 F5:2"); BOX.bar(b, f"{N(a)}:1 {N(a)}:1 {N(f)}:2"); D.set(b, "x.......x.......", "....x.......x...", "x...x...x...x..."); BS.sub(b); BS.lh(b, 0); BS.pad(b, 63)
        elif i == 1:
            lead(b, "D5:2 C5:2"); BOX.bar(b, f"{N(a)}:2 {N(f)}:2"); D.set(b, "x...............", "........x.......", "x.......x......."); BS.sub(b)
        elif i == 2:
            lead(b, "A#4:4"); BOX.bar(b, f"{N(a)}:4"); D.set(b, "x...............", "." * 16, "." * 16); BS.pad(b, 63)
        else:
            stop_bar(LC, N(midi("A#4") + UPK), b, 0.0, 3.0, 12); FXB.add(b, 0, "down", 3)
FXB.write()
S.fade_out = 0
S.desc = ("仮: 1130_0516 のキュートコア版（インスト）。170・1音上げてイ短調。元の旋律と「B♭・B♭→F」の時計の形はそのまま。"
          "片づけ中のライブハウスで、うっかりエフェクターを踏む「カチッ」。ペダルからかわいいノイズの子が飛び出して暴れる。"
          "カチッのたびに、同じ旋律がかわいい音 ↔ つぶれた音に切りかわる。オルゴールの時計にノイズの子がこたえ、フックはブレイクコアの爆発。"
          "最後は眠くなって、音の間がだんだん広がり、テープストップで止まる。形はくじ（種 5163）")
put_answers(ANS, CH)
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(_sys.argv[1], S, False, "clear", gains={"カチッ": 1.0, "飛び出す": 1.0, "にせの立ち上げ": 0.6, "B1": 0.6, "ノイズの子": 0.8, "B2": 0.6, "サビ1": 1.2, "フック": 1.0,
                                             "フロアを走る": 1.0, "半分のサビ": 1.2, "早口": 0.8, "にせの立ち上げ2": 0.6, "A": 0.8, "フック2": 1.0,
                                             "別の和音のサビ": 1.3, "A2": 0.8, "最後のサビ": 1.4, "眠くなる": 1.4}, swing=0.0, feel="pushed", human=0.3)
from cc_fix import fix as _fix; _fix(_sys.argv[1])
from vt3x_lib import load, save, scene_gain
# c2: c1（7.74）はサビが A より +0.2dB しか大きくない → サビで強まるパートだけを上げる（場面全体を上げると、続けて鳴る音まで上下する）
scene_gain(_sys.argv[1], S, {"飛び出す": 1.25, "サビ1": 1.3, "別の和音のサビ": 1.3, "最後のサビ": 1.35},
           only=lambda p: any(k in p["role"] for k in ("主役", "サブベース", "温かい矩形波のベース", "つぶれた", "キック", "スネア", "電子ピアノ（左手）")))
# c5: フックは仕上げの段差合わせで +1.5dB 持ち上げられ、次の場面で下ろされていた（-1.6dB の下り段差）→ 編曲の側（パートの音量）でフックを大きくする
scene_gain(_sys.argv[1], S, {"フック": 1.3, "フック2": 1.3})
js = load(_sys.argv[1])
MIXDB = {}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "popLeadClear"]
save(_sys.argv[1], js)
