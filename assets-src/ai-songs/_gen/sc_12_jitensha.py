# SC 12「12時40分、川ぞいの自転車」（仮）12:40, Riverside Bicycle — インスト。きらきらしたギターと電子ピアノのマスロック寄り。4分の4・144・ハ長調。161小節・約4分28秒。
# 2026-12-02 人間「これも曲作って」（楽譜3つ。これは 2つめ: Transcription - 10/25 12:40・23ページ・143.5 BPM。Keys/Synth RH・LH・Guitar・Bass・Drums）。
#   楽譜に歌がないのでインストにした。楽譜の時刻（土曜の昼 12:40）から「川ぞいを自転車で走る昼」の物語にした。
# 楽譜から読みとった素材（人間が作ったもの。この曲の芯）:
#   ・鍵盤の右手: D5 E5 C5 の16分の動き（2・3・1）と、C・E・G の短い和音。G4・A4 へ下りる
#   ・鍵盤の左手: F3・G3・E3・D3 の単音を、休みをはさんでぽつんと置く
#   ・ギター: E5・D5・B4・G4 の高い単音を、すき間に1つずつ（きらっと光る）
#   ・ベース: F4・E4 の高い所の音（メロディのようなベース）。休みが多い
#   ・ドラム: はじめは鳴らず、10小節めからハイハットだけ入る（→ 始まりは静か）
# 形: くじ（form_dice.py --skeleton 1201 268 144）。始まり＝曲のいちばん静かな場面から／終わり＝始まりと同じ音（D E C）にもどって終わる。
#   リズム: 主＝あと乗りのハーフ（laid）、静かな場面＝4つ打ち（four）
# 物語: 土曜の12時40分。お昼を食べて、自転車で川ぞいを走る。向かい風・橋の下・土手でひと休み・ペダルを速くこいで坂を下る・また走る。
# この曲だけのもの: 「ペダル」＝ギターの付点8分の分散和音（4拍子の上に3つ割りで回る）。速くこぐ場面（A 倍の速さ）では16分になり、ひと休みの場面で止まる。
from kp10_lib import *
from vp25_lib import midi
import gtr2_lib as G2
import os as _os
VOCAL = False

S = Song("149", "jitensha", "12時40分、川ぞいの自転車（仮）", "12:40, Riverside Bicycle", 144, 4, "C", "major", "マスロック寄りのインスト")
S.kit = "naked"; S.flags = "--bass finger --piano salamander " + S.flags + " --space room --space-wet 0.09"
KC = Key("C", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
F7, G6, EM, AM, DM, GS, C9, BB, E7, FM = "Fmaj7", "G6", "Em7", "Am7", "Dm9", "G7sus4", "Cmaj9", "Bbmaj7", "E7", "Fm6"
scene("お昼", 8, "intro", [F7, G6, EM, AM, DM, GS, C9, C9])
scene("走り出す", 12, "chorus", [F7, G6, EM, AM, F7, G6, AM, DM, GS, F7, GS, C9])
scene("向かい風", 4, "verse", [DM, EM, F7, GS])
scene("川面", 12, "chorus", [F7, G6, EM, AM, F7, G6, AM, DM, GS, F7, GS, C9])
scene("橋の下", 16, "verse", [AM, EM, F7, C9, DM, AM, BB, GS] * 2)
scene("すれちがう", 10, "verse", [DM, EM, F7, G6] * 2 + [BB, GS])
scene("坂道", 10, "verse", [AM, EM, F7, C9, DM, AM, BB, GS, F7, GS])
scene("立ち上げ", 8, "pre", [F7, F7, G6, G6, AM, AM, BB, GS])
scene("川ぞい", 12, "chorus", [F7, G6, EM, AM, F7, G6, AM, DM, GS, F7, GS, C9])
scene("土手", 12, "pre", [DM, EM, F7, G6, AM, DM, EM, F7, G6, AM, BB, GS])
scene("鳥", 4, "verse", [F7, G6, AM, GS])
scene("ひと休み前", 6, "bridge", [FM, C9, FM, C9, BB, GS])
scene("フック", 8, "drop", [F7, G6, EM, AM, F7, G6, C9, C9])
scene("ひと休み", 8, "break", [F7, F7, EM, EM, DM, DM, GS, GS])
scene("帰り道", 8, "chorus", [F7, F7, G6, G6, AM, AM, GS, GS])
scene("夕方の手前", 8, "chorus", [BB, C9, AM, DM, BB, C9, E7, AM])
scene("また来週", 15, "outro", [F7, G6, EM, AM, DM, GS, C9, C9, F7, G6, EM, AM, DM, GS, C9])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.24
SCL = {0, 2, 4, 5, 7, 9, 11}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, "sustain": 1.8, **k}
PEDL = [S.track(f"ペダルのギター（付点8分の分散和音）{i + 1}弦め", "guitar", **C39(0.1, -0.45, reverb=0.22)) for i in range(6)]
GTW = S.track("きらっと光るギター（高い単音・主役のかけ合い）", "guitar", **C39(0.15, 0.4, reverb=0.28, fx=[DL(0.75, 0.16, 0.25)]))
LEAD = S.track("電子ピアノの右手（主役の旋律）", "keys", patch="surgeKeysLightEp", volume=0.075, mono=True, pan=-0.05, reverb=0.25, fx=[LP(5600)])
EPC = [S.track(f"電子ピアノの和音{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.038, pan=(-0.25, 0.25, 0.05)[i], reverb=0.25, fx=[LP(4200)]) for i in range(3)]
EPL = S.track("電子ピアノの左手（ぽつんと置く単音）", "keys", patch="surgeKeysLightEp", volume=0.05, pan=-0.15, reverb=0.25, fx=[LP(3000)])
BASS = S.track("エレキベース（指弾き・高い所も歌う）", "bass", volume=0.17, pan=0, duck=0.08, fx=[{"type": "eq", "low": 1, "mid": 1.5, "midHz": 800, "high": 0.5}])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.016, pan=(-0.4, 0.4)[i], reverb=0.4, duck=0.3, fx=[LP(4000)]) for i in range(2)]
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（風・上がる・当たる）", 0.04, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.032, -0.15, 0.35)])
PD = G2.Strummer(PEDL, S, 1201); PD.gap = 0.0

def root(b, lo): ch = S.chords[b]; return low_root(ch.split("/")[0], lo)
def mel(s): return KC.mel(s, oct=4)                                               # 1＝C4
# ペダル: 付点8分（3マスごと）で和音の音を1本ずつ。小節をまたいで回りつづける（3つ割り）
def pedal(b, fast=False):
    if fast: G2.arp(PD, b, "0123321001233210", G2.open_shape(S.chords[b])); return
    pat = "".join(str(((b * 16 + i) // 3) % 4) if (b * 16 + i) % 3 == 0 else "-" for i in range(16))
    G2.arp(PD, b, pat, G2.open_shape(S.chords[b]))
def ep(b, pat="x-..x-....x-....", center=64): chord_tracks(S, EPC, b, pat, center)
def lh(b, pat="......x-........"): r = root(b, 50); EPL.bar(b, grid(pat, lambda i: r))       # 楽譜の左手: 休みのあとにぽつんと
# ベース: 根音と、楽譜の「高い所で歌う」音（10度上）
BV = ["x-....x-..x-.+..", "x-..x-....x+....", "x-......x-..x-+-", "x-....x-..x...+."]
def bass(b, pat=None):
    r = root(b, 36); pat = pat or BV[b % 4]; out = []; i = 0
    while i < 16:
        c = pat[i]; L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        out.append("R:%g" % (L * 0.25) if c == "." else "%s:%g" % (N(r + (16 if c == "+" else 0)), L * 0.25)); i += L
    BASS.bar(b, " ".join(out))
def pad(b, center=62): chord_tracks(S, PAD, b, "x---------------", center)
def twinkle(b, k):                                                                   # 楽譜のギター: すき間に高い単音を1つ
    ts = [m for m in voice(S.chords[b], 76, 4) if 67 <= m <= 88]; m = sorted(ts)[-1 - (k % 2)] if ts else 76
    GTW.bar(b, ("R:2.75 %s:1.25", "R:1.75 %s:2.25", "R:3.25 %s:0.75", "R:0.75 %s:3.25")[k % 4] % N(m))

DR = {
    "laid": [dict(k="X.........X.....", s="........X.......", h="x.x.x.x.x.x.x.x.", c=NO), dict(k="X......x..X.....", s="........X.....o.", h="x.x.x.xOx.x.x.x.", c=NO)],
    "ride": [dict(k="X.........X.....", s="........X.......", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X......x..X..x..", s="........X...o...", h=NO, c="r.r.r.r.r.r.rr.r")],
    "four": [dict(k="X...X...X...X...", s="....o.......o...", h="..x...x...x...x.", c=NO), dict(k="X...X...X...X...", s="....o.......o..o", h="..x...x...x.x.x.", c=NO)],
    "fast": [dict(k="X.x...x.X.x...x.", s="....X.......X...", h="x.x.x.x.x.x.x.x.", c=NO), dict(k="X.x...x.X.x.x...", s="....X.......X.o.", h="x.x.x.x.x.x.x.xO", c=NO)],
    "hat": [dict(k=NO, s=NO, h="..x...x...x...x.", c=NO), dict(k=NO, s=NO, h="..x...x...x.x.x.", c=NO)],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g["c"]
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "tom": D.S[b] = D.S[b][:8] + "........"; D.tom(b, "R:2 C4:0.25 A3:0.25 A3:0.25 F3:0.25 F3:0.5 D3:0.5!")

# ================= 主役の旋律（電子ピアノの右手。1＝C4、1'＝C5）=================
# 楽譜の芯「2' 3' 1'」（D5 E5 C5 の16分）から作る
M = {}
M["お昼"] = ["R:0.5 2':0.5 3':0.25 1':0.75 R:1 5:0.5 6:0.5", "1':1.5 7:0.5 5:2", "R:0.5 2':0.5 3':0.25 1':0.75 R:1 6:0.5 1':0.5", "2':1 3':0.5 2':0.5 1':2",
            "R:0.5 4':0.5 3':0.25 2':0.75 R:1 1':0.5 2':0.5", "3':1.5 5':0.5 3':2", "R:0.5 2':0.5 3':0.25 1':0.75 6:1 5:1", "5:4"]                  # 2小節の句
CH = ["3':0.5 5':1 3':0.5 2':0.5 1':0.5 2':1", "1':1.5 6:0.5 5:2", "R:1 6:0.5 1':0.5 2':0.5 3':0.5 5':1", "3':4", "R:0.5 5:0.5 1':0.5 2':0.5 3':1 5':1",
      "6':1 5':0.5 3':0.5 2':1 1':1", "2':1.5 3':0.5 1':2", "R:1 6:0.5 7:0.5 1':0.5 2':0.5 3':1", "2':4", "R:0.5 1':0.5 2':0.5 3':0.5 5':1 3':1", "2':0.5 3':0.25 1':3.25", "R:4"]
M["走り出す"] = CH                                                                         # 5小節の句（5＋5＋2）
M["向かい風"] = ["2':0.25 3':0.25 2':0.5 1':0.5 6:0.5 R:2", "3':0.25 4':0.25 3':0.5 2':0.5 7:0.5 R:2", "4':0.25 5':0.25 4':0.5 3':0.5 1':0.5 R:2", "5':0.25 6':0.25 5':0.5 4':0.5 2':0.5 R:2"]   # 1小節の短い句
M["川面"] = ["R:1 3':0.5 5':1 3':0.5 2':1", "1':4", "R:1 6:0.5 1':0.5 2':1 3':1", "2':4", "R:1 5':0.5 6':0.5 5':1 3':1", "2':1 1':3", "R:1 6:0.5 7:0.5 1':1 2':1",
             "3':4", "R:1 2':0.5 3':0.5 5':1 3':1", "2':4", "R:1 1':0.5 2':0.5 3':0.5 2':0.5 1':1", "1':4"]                                  # 休みから入って最後をのばす
LEAP = ["3:0.5 1':1 7:0.5 6:0.5 5:0.5 3:1", "2:0.5 7:1.5 6:0.5 5:1.5", "3:0.5 3':1 2':0.5 1':0.5 6:0.5 5:1", "6:4", "2:0.5 7:1 6:0.5 5:0.5 4:0.5 2:1", "3:0.5 1':1.5 7:1 6:1",
        "4:0.5 2':1 1':0.5 6:1 4:1", "5:4"]
M["橋の下"] = LEAP + ["3:0.5 1':1 7:0.5 6:0.5 5:0.5 3:1", "2:0.5 7:1.5 6:0.5 5:1.5", "5:0.5 5':1 4':0.5 3':0.5 1':0.5 6:1", "1':4", "2:0.5 7:1 6:0.5 5:0.5 4:0.5 2:1",
                       "3:0.5 3':1.5 2':1 1':1", "4:0.5 2':1 1':0.5 6:1 4:1", "5:4"]                                                       # 低い音から6度以上跳ぶ
M["すれちがう"] = ["5:0.25 6:0.25 5:0.5 3:0.5 R:2.5", "6:0.25 7:0.25 6:0.5 3':0.5 R:2.5", "1':0.25 2':0.25 1':0.5 5:0.5 R:2.5", "2':0.25 3':0.25 2':0.5 6:0.5 R:2.5"] * 2 + \
                ["3':0.25 2':0.25 1':0.5 6:0.5 R:2.5", "2':1 R:3"]                                                                             # 1小節の短い句
M["坂道"] = ["3:0.25 5:0.25 1':0.25 3':0.25 2':0.5 1':0.5 6:0.5 5:0.5 3:1", "2:0.25 5:0.25 7:0.25 2':0.25 1':0.5 7:0.5 5:1 R:1",
             "3:0.25 6:0.25 1':0.25 4':0.25 3':0.5 2':0.5 1':0.5 6:0.5 5:1", "5:0.25 7:0.25 2':0.25 5':0.25 4':0.5 3':0.5 2':1 R:1",
             "2:0.25 4:0.25 6:0.25 2':0.25 1':0.5 6:0.5 4:0.5 2:0.5 3:1", "3:0.25 6:0.25 1':0.25 3':0.25 2':0.5 1':0.5 7:1 R:1",
             "4:0.25 6:0.25 1':0.25 4':0.25 3':0.5 2':0.5 1':0.5 6:0.5 5:1", "5:0.25 7:0.25 2':0.25 4':0.25 3':0.5 2':0.5 1':1 R:1",
             "4:0.25 6:0.25 1':0.25 3':0.25 2':0.5 1':0.5 6:1 R:1", "5:0.25 1':0.25 2':0.25 4':0.25 5':2 R:1"]                               # 倍の速さ・低い音から跳ぶ
M["川ぞい"] = ["2:0.5 1':1 2':0.5 3':1 5':1", "3':1.5 2':0.5 1':2", "3:0.5 2':1 3':0.5 5':1 6':1", "5':4", "2:0.5 7:1 1':0.5 2':1 3':1",
               "2':1 1':1 6:2", "3:0.5 1':1 2':0.5 3':0.5 5':0.5 6':1", "5':2 3':2", "4:0.5 2':1 3':0.5 5':1 3':1", "2':4", "5:0.5 3':1 2':0.5 1':1 2':1", "1':4"]   # 低い所から跳ぶサビ
M["土手"] = ["R:0.5 1':0.5 2':0.5 3':1 2':1.5", "1':1 6:1 5:2", "R:0.5 6:0.5 1':0.5 2':1 3':1.5", "2':4", "R:4",
             "R:0.5 3':0.5 4':0.5 5':1 4':1.5", "3':1 1':1 6:2", "R:0.5 2':0.5 3':0.5 4':1 5':1.5", "3':4", "R:4", "R:0.5 5:0.5 6:0.5 1':1 2':1.5", "1':4"]         # 5小節の句
M["鳥"] = ["5':0.5 5':0.5 5':0.5 R:0.5 2':2", "6':0.5 6':0.5 6':0.5 R:0.5 3':2", "5':0.5 5':0.5 5':0.5 R:0.5 1':2", "2':4"]                                   # 同じ音を連打してから跳ぶ
M["ひと休み前"] = ["3:0.5 1':1.5 b7:1 6:1", "5:4", "3:0.5 2':1.5 1':1 b7:1", "5:4", "4:0.5 3':1.5 2':1 1':1", "2':4"]                                       # 低い音から跳ぶ（借りた和音 Fm6）
M["ひと休み"] = ["R:2 5:0.5 6:0.5 1':0.5 2':0.5", "3':2 R:2", "R:2 6:0.5 5:0.5 3:0.5 5:0.5", "6:2 R:2", "R:2 4':0.5 3':0.5 2':0.5 1':0.5", "2':2 R:2",
                 "R:2 2':0.5 3':0.25 1':1.25", "1':2 R:2"]                                                                                     # 小節のまん中から入る（楽譜の 2・3・1）
M["帰り道"] = ["3':1 2':1 1':1 5':1", "5':4", "R:4", "R:4", "6':1 5':1 3':1 2':1", "3':4", "R:4", "R:4"]                                                    # 4小節のばす長い句（半分の速さ）
M["夕方の手前"] = ["6':0.5 5':0.5 4':0.5 3':0.5 2':1 1':1", "2':0.5 1':0.5 7:1 5:2", "5':0.5 4':0.5 3':0.5 2':0.5 1':1 6:1", "7:2 R:2",
                   "6':0.5 5':0.5 3':0.5 2':0.5 1':1 7:1", "1':0.5 7:0.5 6:1 5:2", "#5':0.5 4':0.5 3':0.5 2':0.5 7:1 #5:1", "6:4"]                  # 高い音から下りてくる（別の和音）
M["また来週"] = ["R:0.5 2':0.5 3':0.25 1':0.75 R:2", "R:4", "R:0.5 2':0.5 3':0.25 1':0.75 R:1 6:0.5 1':0.5", "2':2 R:2", "R:0.5 4':0.5 3':0.25 2':0.75 R:2", "3':2 R:2",
                 "R:0.5 2':0.5 3':0.25 1':0.75 R:2", "R:4", "R:0.5 2':0.5 3':0.25 1':0.75 R:2", "R:4", "R:4", "R:4", "R:4", "R:0.5 2':0.5 3':0.25 1':0.75 R:2", "R:4"]   # 2小節の句・最後は始まりと同じ 2・3・1
HK = ["2':0.25 3':0.25 1':0.5 5:0.5 2':0.25 3':0.25 1':0.5 6:0.5 5:1", "2':0.25 3':0.25 1':0.5 6:0.5 2':0.25 3':0.25 1':0.5 7:0.5 1':1",
      "4':0.25 5':0.25 3':0.5 1':0.5 4':0.25 5':0.25 3':0.5 2':0.5 1':1", "2':0.25 3':0.25 1':0.5 5:0.5 3':1 2':1.5"]                                         # フック: 2・3・1 をたたみかける
for k, v in list(M.items()) + [("フック", HK)]:
    for s_ in v: assert abs(sum(float(x.split(":")[1]) for x in s_.split()) - 4) < 1e-6, (k, s_)
for n in SC:
    if n in M: assert len(M[n]) == len(S.sc(n)), (n, len(M[n]), len(S.sc(n)))

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in M and M[n][i] != "R:4": LEAD.bar(b, mel(M[n][i]))
    if n == "お昼":                                                         # いちばん静かな場面から: 電子ピアノの和音と左手、ギターの光る単音だけ
        ep(b, "x-------..x-....", 62); lh(b); twinkle(b, i)
        if i >= 4: dr(b, "hat", i)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("走り出す", "川面", "川ぞい"):                                 # サビ: あと乗りのハーフ・ペダル・ベースが歌う
        pedal(b); ep(b, "x-..x-....x-x-..", 64); bass(b); twinkle(b, i + 1)
        dr(b, "laid" if n != "川ぞい" else "ride", i, crash_=i in (0, 5, 10) if n != "川面" else i % 4 == 0, fill="tom" if last else "short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("向かい風", "すれちがう", "鳥"):                               # 1小節の句: 向かい風。4つ打ち
        pedal(b); ep(b, "x-..x-..x-..x-..", 63); bass(b, "x-..x-..x-..x-..")
        dr(b, "four", i, fill="cresc" if last else None)
        if i == 0: FXB.add(b, 0, "rev", 1)
    elif n == "橋の下":                                                     # 橋の下: 響きを広く。ライド・パッド
        pedal(b); ep(b, "x-------x-------", 62); pad(b); bass(b, BV[(b + 1) % 4]); lh(b, "........x-......")
        dr(b, "ride", i, crash_=i == 0 or i == 8, fill="cresc" if last else "short" if i % 4 == 3 else None)
    elif n == "坂道":                                                       # 坂道: ペダルが16分に（速くこぐ）
        pedal(b, fast=True); ep(b, "x-..x-..x-..x-..", 64); bass(b, "x-x-x-x-x-x-x-x-")
        dr(b, "fast", i, crash_=i == 0, fill="cresc" if last else "short" if i % 4 == 3 else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "立ち上げ":
        pedal(b); ep(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[min(3, i // 2)], 63 + i); bass(b, "x---x---x---x---")
        D.set(b, "X...X...X...X...", NO if i < 2 else ("....X.......X..." if i < 6 else "x.x.x.x.xxxxXXXX"), "..x...x...x...x.")
        if i == 0: FXB.add(b, 0, "riser", 8)
    elif n == "土手":                                                       # 土手: 4つ打ちに戻る。ベースは歌う
        pedal(b); ep(b, "x-..x-....x-....", 64); bass(b); twinkle(b, i)
        dr(b, "four", i, crash_=i in (0, 5, 10), fill="short" if i % 5 == 4 else None)
    elif n == "ひと休み前":                                                 # 借りた和音（Fm6）で少しかげる
        ep(b, "x---------------", 62); pad(b, 60); bass(b, "x---------------"); lh(b, "x---------------")
        D.set(b, NO, NO, "x.x.x.x.x.x.x.x." if i < 4 else NO)
        if last: FXB.add(b, 0, "down", 2)
    elif n == "フック":                                                     # 歌なしのフック: 電子ピアノとギターのユニゾンで 2・3・1 をたたみかける
        LEAD.bar(b, mel(HK[i % 4])); GTW.bar(b, mel(HK[i % 4])); pedal(b); ep(b, "x-..x-....x-x-..", 64); bass(b)
        dr(b, "laid", i, crash_=i % 4 == 0, fill="short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "ひと休み":                                                   # ひと休み: ペダルが止まる。電子ピアノと左手だけ、4つ打ちのキックは小さく
        ep(b, "x---------------", 61); lh(b, "x-------........"); pad(b, 60)
        D.set(b, "X.......X.......", NO, "..x...x...x...x.")
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "帰り道":                                                     # 半分の速さ: のばす旋律の下で、ペダルとベースが動く
        pedal(b); ep(b, "x-------x-------", 63); bass(b); pad(b, 62); twinkle(b, i)
        dr(b, "laid", i, crash_=i in (0, 4), fill="cresc" if last else None)
    elif n == "夕方の手前":                                                 # 別の和音: 高い所から下りる
        pedal(b); ep(b, "x-..x-....x-x-..", 64); bass(b); pad(b, 63)
        dr(b, "ride", i, crash_=i in (0, 4), fill="tom" if last else "short" if i == 3 else None)
    elif n == "また来週":                                                   # 終わり: 始まりと同じ静けさに戻り、2・3・1 で終わる
        ep(b, "x-------..x-....", 62); lh(b); twinkle(b, i)
        if i < 8: pedal(b)
        if i < 6: dr(b, "hat", i)
FXB.write()
S.fade_out = 6
S.desc = ("仮: インスト。きらきらしたギターと電子ピアノのマスロック寄り（144・ハ長調・約4分28秒）。人間が作った楽譜（10/25 12:40。鍵盤の D E C の16分・ぽつんと置く左手・ギターの高い単音・高い所で歌うベース）を素材にした曲。"
          "土曜の昼、川ぞいを自転車で走る。いちばん静かな場面から始まり、始まりと同じ音にもどって終わる。ペダルのギター（付点8分の3つ割り）が最初から最後まで回る。形はくじ（種 1201）")
finish(S, LY, V := Voice(S, vol=0.0, delay=0.0, bright=0.0, patch="kfbSineLead", low=False), 0, flat=True)
post(sys.argv[1], S, VOCAL, "clear", gains={"お昼": 4.0, "ひと休み": 3.5, "ひと休み前": 1.0, "また来週": 3.0}, swing=0.0, feel="laidback", human=0.4)
