# SC 08「平日のおさんぽ」（仮）Weekday Stroll — 重音テト（キュート）のボカロ。ピアノのダンスポップ。4分の4・155・ヘ長調。172小節・約4分26秒。
# 2026-11-30 人間「曲作ってみて」（楽譜5つ。これは 3つめ: Transcription - ScreenRecording 2026-11-30 10:20・44小節・155 BPM・フラット1つ。
#   Lead/Vocal・Piano RH・Piano LH・Synth Bass・Drums）。楽譜に歌があるのでテトの歌入りにした。「午前10時台の同じ5分間、町の5か所」の3曲め（10:20 の駅前）。
# 楽譜から読みとった素材（人間が作ったもの）:
#   ・歌: A4・G4・F4 の行き来に、C5・A5 へ跳ぶ。16分の食いと、同じ音の連打（A4 A4 A4）
#   ・ピアノ: 右手は F・A・C の和音を8分で刻む。左手は16分のオクターブで走る
#   ・ベース: ウラの8分（ンタ ンタ）。B♭ → D → C → A の根音を2小節ずつ
#   ・ドラム: 4つ打ちのキックとウラのハイハット。最後に16分のスネアの連打 → クラッシュ
# 形: くじ（form_dice.py --skeleton 1020 270 155）。始まり＝いきなり歌（伴奏なしで1句）／終わり＝フックをくり返しながら消えていく。
#   リズム: くじは laid（主）と tresillo だったが、山は楽譜の4つ打ちにし、半分の速さのサビを laid、A を tresillo にした。
# 物語: 月曜の10時20分。みんなは会社、わたしは有給休暇。がらがらの電車、知らない駅で降りる。公園でハトとひなたぼっこ、スマホは機内モード。
#   本屋で立ち読み、お昼はカレーの大盛り。夕方、影がのびて少しさみしい。でも「あしたのことは、あしたのわたしにまかせた」。
# この曲だけのもの: 最初の1句は伴奏なしの歌だけ（月曜の朝の静かな駅前）。最後は楽譜の「16分のスネアの連打 → クラッシュ」を合図に、フックだけが遠ざかる。
# 歌詞: 曲名の言葉（平日のおさんぽ）はそのまま歌わない。
from kp10_lib import *
from vp25_lib import midi
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("72", "sanpo", "平日のおさんぽ（仮）", "Weekday Stroll", 155, 4, "F", "major", "ピアノのダンスポップ（ボカロ）")
S.kit = "jpop"; S.flags = "--piano salamander " + S.flags + " --space room --space-wet 0.1"
KF = Key("F", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
BB, DM, C6, AM, GM, CS, C7, F7, A7, DB, EB = "Bbmaj7", "Dm9", "C6", "Am7", "Gm9", "C7sus4", "C7", "Fmaj7", "A7", "Dbmaj7", "Eb6"
LOOP = [BB, BB, DM, DM, C6, C6, AM, AM]
scene("月曜の駅前", 12, "verse", LOOP + [BB, BB, CS, C7])
scene("フック1", 12, "drop", LOOP + [GM, GM, CS, C7])
scene("電車", 16, "pre", [GM, "C/E", F7, DM, GM, AM, BB, CS] * 2)
scene("公園", 12, "verse", LOOP + [BB, BB, CS, C7])
scene("フック2", 8, "drop", LOOP)
scene("サビ1", 10, "chorus", [BB, C6, AM, DM, GM, CS, F7, A7, DM, CS])
scene("本屋とカレー", 16, "bridge", [DB, EB, F7, F7] * 2 + [DM, AM, BB, CS] * 2)
scene("サビ2", 16, "chorus", [BB, BB, C6, C6, AM, AM, DM, DM, GM, GM, CS, CS, F7, F7, A7, A7])
scene("夕方", 8, "bridge", [GM, GM, AM, AM, BB, BB, CS, CS])
scene("ピアノのソロ", 10, "solo", LOOP + [GM, C7])
scene("立ち上げ", 8, "pre", [GM, GM, AM, AM, BB, BB, CS, C7])
scene("サビ3", 10, "chorus", [DM, AM, BB, C6, DM, AM, GM, CS, F7, F7])
scene("帰りの電車", 12, "verse", LOOP + [BB, BB, CS, CS])
scene("にせの立ち上げ", 4, "pre", [GM, AM, BB, CS])
scene("あしたも", 6, "bridge", [BB, BB, AM, AM, GM, CS])
scene("またね", 12, "outro", [DB, EB, F7, F7] * 3)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.26
SCL = {5, 7, 9, 10, 0, 2, 4}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
PR = [S.track(f"ピアノ右手（和音の刻み）{i + 1}", "piano", volume=0.075, pan=(0.12, 0.2, 0.28)[i], reverb=0.25) for i in range(3)]
PLH = S.track("ピアノ左手（16分のオクターブ）", "piano", volume=0.05, pan=-0.12, reverb=0.22)
PSOLO = S.track("ピアノのソロ", "piano", volume=0.11, mono=True, pan=0.05, reverb=0.25)
HOOK = S.track("フックのシンセ", "lead", patch="kfbSquareLead", volume=0.05, mono=True, pan=0.1, reverb=0.25, fx=[LP(5600), DL(0.5, 0.15, 0.25)])
BELL = S.track("きらきらのベル", "lead", patch="kfbBrightBells", volume=0.03, pan=0.3, reverb=0.32, fx=[LP(7000)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.02, pan=(-0.38, 0.38)[i], reverb=0.35, duck=0.3, fx=[LP(4600)]) for i in range(2)]
BASS = S.track("シンセベース（ウラの8分）", "bass", patch="surgeBassPop", volume=0.07, pan=0, duck=0.25, fx=[LP(2200)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.4)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.045, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.035, -0.15, 0.35)])

def root(b, lo): ch = S.chords[b]; return low_root(ch.split("/")[1] if "/" in ch else ch, lo)
def piano(b, pat="..x...x...x...x.", center=67): chord_tracks(S, PR, b, pat, center)
def lh(b, pat="x.x.x.x.x.x.x.x."):   # v2: 点数が 7.4 で目安に届かなかったので、左手を小さく・8分に（16分の低いオクターブが続くと濁る）
    pat = pat.replace("x.x.x.x.x.x.x.x.", "x...x.x.x...x.x.")
    r = root(b, 41); PLH.bar(b, grid(pat, lambda i: r + (12 if i % 2 else 0)))
# ベース: 楽譜のウラの8分。そのままだと過去の曲と同じ形になったので、16分の食い・オクターブを小節ごとに入れかえる
BV = ["..x...x...x..xx.", "..x...x.x.x...x.", "..x..xx...x...x.", "..x...x...xx..x."]
def bass(b, pat=None):
    r = root(b, 34); pat = pat or BV[b % 4]; BASS.bar(b, grid(pat, lambda i: r + (12 if i in (13, 9, 5) else 0)))
def sub(b, pat="x-------x-------"): r = root(b, 26); SUB.bar(b, grid(pat, lambda i: r))
def pad(b, center=63): chord_tracks(S, PAD, b, "x---------------", center)

DR = {
    "four": [dict(k="X...X...X...X...", s="....X.......X...", h="..O...O...O...O."), dict(k="X...X...X...X...", s="....X.......X..x", h="x.O.x.O.x.O.xxO.")],
    "laid": [dict(k="X.........X.....", s="........X.......", h="x.x.x.x.x.x.x.x.", c="r...r...r...r..."), dict(k="X......x..X.....", s="........X.....o.", h="x.x.x.xxx.x.x.x.", c="r...r...r...r.r.")],
    "tres": [dict(k="X..X..X...X..x..", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X..X..X...X.....", s="....X.....o.X...", h="x.x.x.x.x.x.x.xO")],
    "rim": [dict(k="X.........x.....", s="....o.......o...", h="..x...x...x...x."), dict(k="X.......x.......", s="....o.....o.o...", h="..x...x...x..xx.")],
    "ride": [dict(k="X...X...X...X...", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X...X...X..xX...", s="....X.......X.o.", h=NO, c="r.r.r.r.r.r.r.ru")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "roll": D.S[b] = "xxxxxxxxXXXXXXXX"; D.H[b] = NO                 # 楽譜の最後の16分のスネアの連打

# ================= 歌（ヘ長調: 1＝F4。テトの音域 A3〜F5 で使う）=================
V = Voice(S, vol=0.17, delay=0.15, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KF, V, LY, oct=4); R_ = ("R", "", "")
# リズムの型（同じ音の数で、場面ごとに選ぶ）: 8分・食い・3・3・2・ウラ入り
ALT = {1: ["..x-------------", "x---------------"], 2: ["...x---x--------", "x-----x---------"], 3: ["...x--x-x-------", "x--x-x----------", ".x--x---x-------"],
       4: ["...x--x-x--x----", "x-x--x-x--------", ".x--x---x-x-----", "x--x-x---x------"], 5: ["...x--x-x--x-x--", "x-x--x-x--x-----", ".x--x-x--x-x----"],
       6: ["...x--x-x--x-x-x", "x-x--x-x--x-x---", ".x-x--x-x--x-x--"], 7: ["...x-xx-x--x-x-x", "x-x-xx-x--x-x---", ".x-x--x-xx-x-x--", "x-xx-x--x-x-x---"],
       8: ["...x-xx-x-xx-x-x", "x-x-xx-x-xx-x---", ".x-xx-x-x-xx-x--", "x-xx-x-xx-x-x---"]}
SMALL = set("ゃゅょぁぃぅぇぉャュョァィゥェォ")
def nmora(t):
    k = 0
    for ch in t:
        if ch in SMALL or ch == "っ": continue
        k += 1
    return k
def sing(name, lines, off=0, early=False):
    rows = []
    for k, ln in enumerate(lines):
        if ln is None: rows.append(R_); continue
        txt, dg = ln; n = nmora(txt); assert n == len(dg.split()), (name, txt, n, dg)
        alts = ALT[n]; g = alts[(k + off) % len(alts)]
        if early and g.startswith("x") and k > 0 and rows and rows[-1] == R_: g = g                       # 1拍早く: 前の小節の4拍めから（下で処理）
        rows.append((g, dg, txt))
    SG.sing(name, rows)

sing("月曜の駅前", [("げつようびの", "1' 7 6 5 3 2"), ("じゅうじにじゅっぷん", "3 3 2 1 2 3 2"), ("みんなは", "6 5 3 2"), ("かいしゃで", "3 2 1 2"),
                  ("わたしは", "1' 6 5 3"), ("ゆうきゅう", "5 3 2 1"), None, ("ふふっ", "5 6"), ("えきまえの", "1' 7 6 5 3"), ("きっさてんは", "5 3 2 1 2"),
                  ("まどぎわ", "3 2 3 5"), ("ひとりじめ", "6 5 3 2 1")], off=0)
sing("電車", [("がらがらの", "5, 3 3 2 1"), ("でんしゃにのって", "2 3 5 3 2 1"), ("ひかりが", "6, 4 4 3"), ("ゆかにゆれてる", "2 3 4 3 2 1 2"),
            ("いつもは", "1 6 6 5"), ("みないけしき", "4 3 2 3 4 5"), ("まどのそとを", "5, 3 4 5 6 5"), ("ながめてた", "3 2 1 2 3"),
            ("しらないえきで", "5, 3 3 3 2 1 2"), ("おりてみよう", "3 5 6 5 3 2"), ("かいさつぬけたら", "6, 4 4 4 3 2 3 4"), ("かぜがあまい", "5 4 3 2 1 2"),
            ("そらが", "1 6 5"), ("ひろい", "4 3 2"), None, None], off=1)
sing("公園", [("こうえんの", "3 3 2 3 5"), ("べんちで", "6 5 3 2"), ("はとと", "3 2 1"), ("ひなたぼっこ", "2 3 5 3 2"), ("すまほは", "3 3 2 3"), ("きないもーど", "5 6 5 3 2 1"),
            ("だれにも", "3 3 2 1"), ("ひみつの", "2 3 5 6"), ("ごぜんちゅう", "5 5 6 5 3"), ("ねえ", "2 3"), None, None], off=2)
CHO = [("きょうはわたしの", "5 5 6 1' 6 5 3"), ("ひだから", "5 6 5 6"), ("ね", "5"), ("だれのためでも", "3 3 5 6 5 3 2"), ("ない", "1 2"), None,
       ("しんこきゅう", "1' 6 5 6 5"), ("ひとつ", "3 2 1"), None, None]
sing("サビ1", CHO, off=1)
sing("本屋とカレー", [("ほんやで", "3 3 3 1'"), ("たちよみ", "6 5 3 2"), ("てんいんさんも", "3 3 3 3 6 5 3"), ("ねむそう", "2 3 2 1"), ("おひるは", "5 5 5 1'"), ("かれーの", "6 5 3 5"),
                    ("おおもりを", "5 5 5 6 1'"), ("たのもう", "6 5 3 2"), None, None, ("とけいは", "3 3 3 6"), ("みない", "5 3 2"), ("きょうだけは", "3 3 3 5 6"), ("ゆるして", "5 3 2 1"), None, None], off=0)
sing("サビ2", CHO[:9] + [("あしたの", "3 5 6 5"), ("ことは", "3 2 1"), None, ("あしたの", "3 5 6 5"), ("わたしに", "6 5 3 5"), ("まかせた", "6 5 6 1'"), None], off=2)
sing("夕方", [("ゆうがた", "3 2 1 2"), ("ちかづく", "3 5 3 2"), ("かげが", "1 2 3"), ("のびる", "2 1 7,"), ("ちょっとだけ", "3 3 2 1"), ("さみしい", "2 3 5 3"), None, None], off=1)
sing("サビ3", [("ほらわたしの", "5 5 6 1' 6 5"), ("ひだから", "5 6 5 6"), None, ("ゆっくり", "3 2 1"), ("あるこう", "2 3 5 6"), None, ("しんこきゅう", "1' 6 5 6 5"), ("ふたつ", "3 2 1"), None, None], off=0)
sing("帰りの電車", [("でんしゃの", "3 2 1 2"), ("まどに", "3 5 6"), ("うつる", "5 3 2"), None, ("わたしの", "3 3 2 1"), ("かおが", "2 3 5"), ("すこし", "6 5 3"), None,
                  ("わらってた", "5 6 5 3"), None, None, None], off=2)
sing("あしたも", [("あしたも", "3 2 1 2"), ("がんばれ", "3 5 6 5"), ("そうな", "3 2 1"), ("きがする", "2 3 2 1"), None, None], off=1)
sing("またね", [("またね", "5 3 2"), ("へいじつの", "3 3 2 1 2"), ("まんなか", "3 5 6 5"), ("またいつか", "6 5 3 2 1"), ("ね", "1"), None] + [None] * 6, off=0)
BADS = SG.BAD
if BADS:
    for x in BADS: print("  ×", x)
    raise SystemExit("歌の音の数と歌詞の拍の数が合わない")

# ================= 楽器の旋律 =================
HK = ["D5:0.5 F5:0.5 A5:0.5 G5:0.5 F5:1 D5:1", "C5:0.5 D5:0.5 F5:1 R:0.5 A4:0.5 C5:1", "D5:0.5 F5:0.5 A5:0.5 C6:0.5 A5:1 F5:1", "E5:1.5 D5:0.5 A4:2",
      "E5:0.5 G5:0.5 C6:0.5 A5:0.5 G5:1 E5:1", "C5:0.5 E5:0.5 G5:1 R:0.5 A5:0.5 G5:1", "E5:0.5 G5:0.5 A5:0.5 C6:0.5 A5:1 E5:1", "C5:2 A4:2",
      "D5:0.5 F5:0.5 A5:0.5 Bb5:0.5 A5:1 F5:1", "D5:2 Bb4:2", "C5:0.5 F5:0.5 G5:0.5 Bb5:0.5 A5:1 G5:1", "E5:2 G5:2"]
SO = ["F5:0.25 G5:0.25 A5:0.5 Bb5:0.5 D6:0.5 C6:1 A5:1", "Bb5:0.5 A5:0.5 F5:0.5 D5:0.5 F5:2", "A5:0.25 Bb5:0.25 A5:0.5 F5:0.5 D5:0.5 E5:1 F5:1", "D5:0.5 F5:0.5 A5:1 G5:0.5 F5:0.5 D5:1",
      "C5:0.25 E5:0.25 G5:0.5 C6:0.5 Bb5:0.5 A5:1 G5:1", "E5:0.5 G5:0.5 C6:2 Bb5:1", "A5:0.5 G5:0.5 E5:0.5 C5:0.5 E5:1 G5:1", "A5:3 R:1",
      "Bb5:0.5 A5:0.5 G5:0.5 F5:0.5 D5:1 Bb4:1", "C5:0.5 E5:0.5 G5:0.5 Bb5:0.5 C6:2"]
for L_ in (HK, SO): assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in L_), L_
PP = ("..x...x...x...x.", "x.x...x.x.x...x.", "..x.x.x...x.x.x.", "x...x.x...x.x...")

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in ("月曜の駅前", "公園", "帰りの電車"):                            # A: 3・3・2。最初の2小節は伴奏なし（いきなり歌）
        if n == "月曜の駅前" and i < 2: continue
        piano(b, PP[i % 2], 66); bass(b); sub(b); lh(b, "x...x...x...x...") if n != "帰りの電車" else lh(b, "x.......x.......")
        dr(b, "tres" if n != "帰りの電車" else "rim", i, crash_=(n == "月曜の駅前" and i == 2), fill="cresc" if last else "short" if i % 4 == 3 else None)
        if n == "月曜の駅前" and i == 2: FXB.add(b, 0, "impact", 2)
        if last: FXB.add(b, 0, "riser", 4)
    elif n.startswith("フック"):                                             # 歌なしのフック: 楽譜の4つ打ち・ピアノの刻み・左手の16分オクターブ
        HOOK.bar(b, HK[i % 12]); piano(b, PP[(i + 1) % 4], 67); lh(b); bass(b); sub(b, "X-..X-..X-..X-.."); pad(b)
        dr(b, "four", i, crash_=i % 4 == 0, fill="short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "kira", 1)
    elif n == "電車":                                                      # B: 低い音から6度跳ぶ。ライド
        piano(b, "x-------x---x---", 65); bass(b, "..x...x...x...x."); sub(b); pad(b, 62); lh(b, "x.......x.......")
        dr(b, "ride", i, crash_=i in (0, 8), fill="cresc" if last else "short" if i % 4 == 3 else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("サビ1", "サビ3"):                                           # サビ: 4つ打ち・全部
        piano(b, PP[i % 4], 68); lh(b); bass(b); sub(b, "X-..X-..X-..X-.."); pad(b, 64)
        dr(b, "four", i, crash_=i % 4 == 0, fill="roll" if last else "short" if i % 4 == 3 else None)
        if i % 4 == 1: BELL.bar(b, "R:2 " + N(sorted(voice(S.chords[b], 84, 3))[-1]) + ":2")
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "サビ2":                                                     # 半分の速さのサビ
        piano(b, "x-------x-------" if i % 2 == 0 else "x---x---x-x-x---", 67); lh(b, "x.......x...x..."); bass(b, "x-------..x-x---"); sub(b); pad(b, 64)
        dr(b, "laid", i, crash_=i % 4 == 0, fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "本屋とカレー":                                              # 新しい場面: 借りた和音（D♭・E♭）で寄り道
        piano(b, PP[i % 4], 66); lh(b, "x...x...x...x..."); bass(b); sub(b); dr(b, "tres" if i < 8 else "four", i, crash_=i in (0, 8), fill="short" if i % 4 == 3 else None)
        if i % 4 == 2: HOOK.bar(b, "R:2 " + N(sorted(voice(S.chords[b], 79, 3))[-1]) + ":2")
    elif n in ("夕方", "あしたも"):                                         # 静か: ピアノとパッド、リム
        piano(b, "x---------------", 64); pad(b, 62); sub(b); lh(b, "x---------------")
        dr(b, "rim", i, fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ピアノのソロ":                                              # ピアノのソロ
        PSOLO.bar(b, SO[i]); piano(b, "..x...x...x...x.", 62); lh(b); bass(b); sub(b); dr(b, "four", i, crash_=i in (0, 8), fill="short" if i % 4 == 3 else None)
    elif n in ("立ち上げ", "にせの立ち上げ"):
        piano(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[min(3, i * 4 // L)], 64 + i)
        sub(b, "x---------------"); bass(b, "..x...x...x...x." if i >= L // 2 else "x-------x-------")
        if not (n == "にせの立ち上げ" and last): D.set(b, "X...X...X...X...", NO if i == 0 else ("....X.......X..." if i < L - 2 else "x.x.x.x.xxxxXXXX"), "..O...O...O...O.")
        if i == 0: FXB.add(b, 0, "riser", 4)
        if last and n == "にせの立ち上げ": FXB.add(b, 0, "down", 2)
    elif n == "またね":                                                    # フックをくり返しながら消えていく（最初に楽譜の16分のスネアの連打）
        HOOK.bar(b, HK[i % 4]); piano(b, PP[i % 2], 66); lh(b, "x...x...x...x..."); bass(b); sub(b)
        if i < 8: dr(b, "four" if i else "four", i, crash_=i == 0)
        else: D.set(b, "X.......X.......", NO, "..x...x...x...x.")
FXB.write()
S.fade_out = 18
S.desc = ("仮: 重音テト（キュート）のボカロ。ピアノのダンスポップ（155・ヘ長調・約4分26秒）。人間が作った楽譜（10:20。歌・ピアノの刻みと16分のオクターブ・ウラの8分のベース・4つ打ち）を素材にした曲。"
          "月曜の10時20分、有給休暇で平日の町を歩く。いきなり歌だけで始まり、最後はフックをくり返しながら消えていく。形はくじ（種 1020）")
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, VOCAL, "cute", gains={"月曜の駅前": 0.0, "フック1": 0.5, "サビ1": 1.0, "サビ3": 1.0, "夕方": 0.5, "あしたも": 0.5, "帰りの電車": 1.0}, swing=0.0, feel="pushed", human=0.35)
