# HH 01「路地裏ねこサイファー」（仮）— インスト（声なし）。Kawaii future bass × ヒップホップ（シャッフル）。120・ニ長調 → ヘ長調 → ト長調。約4分22秒。
# 2026-12-03 人間「kawaiifutureベースでヒップホップ。テンポ120、シャッフルビートを入れて、転調も入れましょう。キーボードの早弾きも欲しいかな」
#   → 曲を決める表を見せて「良い。」
# 形: 夜の路地でねこたちがサイファー（ビートに乗って順番に回す）。ビートはずっと回り、主役（リード）が1匹ずつ交代する。
#     ボスねこ（鍵盤）の番で1回めの転調（ニ → ヘ）、最後に全員で回す所で2回めの転調（→ ト）。
# 強さ: 隣の部屋のこもったループ（小）→ 三毛（中）→ 合いの手（強め）→ 黒ねこ（いちばん静か）→ かけあい → ドロップ（強）
#      → レコードが止まって1拍の無音 → ボスねこの鍵盤（うまさの山）→ 全員のサイファー（最大）→ 朝、1匹ずつ帰って針を上げる。
# 旋律: ラップのように同じ音を刻む言い回し（裏拍から入る・ときどき6連）。リード ↔ トイピアノの呼びかけと答え。
#      鍵盤は6連と32分の早弾きに、ブルースの♭3 の装飾音。
# リズム: ヒップホップのシャッフル（8分の裏 swing 0.8・16分の裏 swing16 0.6）。番のあいだはスネア2・4拍、ドロップは半分の速さ（スネア3拍め）。
# この曲だけ: 「ねこが鍵盤の上を歩く」— ボスねこの番の頭で、でたらめな音の固まりが、そのまま完ぺきな早弾きに変わる。
# 新しい音: kfbVinylFx（スクラッチ・針を落とす／上げる・レコードが止まる。tools/surge/vinyl_fx.py で自作）
import random, os
VAR = os.environ.get("HH_VAR", "b")   # 2026-12-03 b（下書きの音の電子ピアノとベース）が 7.55 でいちばんよかった。c（スーパーソウ）7.26・d（重ねを減らす）7.54
from cc4_lib import *
VOCAL = False

S = Song("81", "neko-cypher", "路地裏ねこサイファー（仮）", "Alley Cat Cypher", 120, 4, "D", "major", "Kawaii future bass × ヒップホップ（シャッフル・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.22; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)

LOOP_D = ["Gmaj9", "Gm6", "F#m7", "B7", "Em9", "Ebmaj7#11", "Dmaj9", "A7sus4"]
HOOK_D = ["Em9", "Ebm9", "Dm9", "A7sus4", "Gmaj9", "F#m7", "Bm9", "A6"]
BK = ["Bm9", "Bm9", "Gmaj7#11", "Gmaj7#11"]
WALK_F = ["Gm9", "C9", "Fmaj9", "D7"]
SOLO_F = ["Gm9", "C9", "Fmaj9", "D7", "Gm9", "Bbm6", "Am7", "Abmaj7"]
HOOK_F = ["Gm9", "Gbm9", "Fm9", "C7sus4", "Bbmaj9", "Am7", "Dm9", "C6"]
HOOK_G = ["Am9", "Abm9", "Gm9", "D7sus4", "Cmaj9", "Bm7", "Em9", "D6"]
LOOP_G = ["Cmaj9", "Cm6", "Bm7", "E7", "Am9", "Abmaj7#11", "Gmaj9", "D7sus4"]

scene("隣の部屋", 8, "intro", LOOP_D)                 # 針を落とす → 壁ごしのループ
scene("三毛の番", 16, "verse", LOOP_D)                 # 1匹め: しゃべるプラック
scene("合いの手", 8, "chorus", HOOK_D)                 # 全員の合いの手（KFB の和音）
scene("黒ねこの番", 12, "bridge", BK)                  # 2匹め: ゴムのベース。いちばん静か
scene("かけあい", 8, "verse", LOOP_D)                  # 三毛 ↔ 黒ねこ 1小節ずつ
scene("ドロップ", 16, "drop", HOOK_D)                  # KFB のドロップ（半分の速さのシャッフル）→ 最後にレコードが止まる
scene("鍵盤を歩く", 4, "solo", WALK_F)                 # ヘ長調へ。ねこが鍵盤の上を歩く
scene("ボスねこの番", 16, "solo", SOLO_F)              # 鍵盤の早弾き
scene("合いの手F", 8, "chorus", HOOK_F)                # ヘ長調の合いの手
scene("つなぎ", 1, "break", ["D7sus4"])                # ト長調へ
scene("全員サイファー", 16, "chorus", HOOK_G)          # 2小節ずつ交代 → 全員
scene("まんげつ", 8, "drop", HOOK_G)                   # 全員のドロップ
scene("朝", 10, "outro", LOOP_G + ["Cmaj9", "Gmaj9"])  # 1匹ずつ帰る → 針を上げる

SCL = {"D": {2, 4, 6, 7, 9, 11, 1}, "F": {5, 7, 9, 10, 0, 2, 4}, "G": {7, 9, 11, 0, 2, 4, 6}}
TON = {"D": 62, "F": 65, "G": 67}
def key_of(b):
    n = S.scene_of(b)[0]
    if n in ("鍵盤を歩く", "ボスねこの番", "合いの手F"): return "F"
    if n in ("つなぎ", "全員サイファー", "まんげつ", "朝"): return "G"
    return "D"

D = S.drumkit(); LY = Lyrics(S)
SW = dict(swing=0.8, swing16=0.6)

# ---- 音色 ----
TALK = S.track("三毛（しゃべるプラック）", "lead", patch="kfbTalkPluck", volume=0.068, mono=True, pan=0.12, reverb=0.16, fx=[LP(6000), DL(0.75, 0.1, 0.2)])
RUB = S.track("黒ねこ（ゴムのベース）", "bass", patch="kfbRubberBass", volume=0.085, mono=True, pan=-0.05, reverb=0.06, fx=[LP(3200)])
RH = S.track("ボスねこ（DX7 の電子ピアノ・右手）", "keys", patch="surgeKeysDxEp" if "b" in VAR else "kfbDxTineEp", volume=0.062, mono=True, pan=0.16, reverb=0.2, fx=[LP(7000)])
EP = [S.track(f"鍵盤の和音（DX7 の電子ピアノ）{i + 1}", "keys", patch="surgeKeysFmEPiano135" if "b" in VAR else "kfbDxTineEp", volume=0.04, pan=(-0.2, 0.0, 0.2, -0.1)[i], reverb=0.18, fx=[LP(5200)]) for i in range(4)]
MUF = [S.track(f"隣の部屋の鍵盤{i + 1}", "keys", patch="kfbDxTineEp", volume=0.075, pan=0.0, reverb=0.3, fx=[LP(650)]) for i in range(4)]
MK = S.track("隣の部屋のキック", "kick", volume=0.16, pan=0, fx=[LP(260)])
MS = S.track("隣の部屋のスネア", "snare", volume=0.13, pan=0, fx=[LP(700)])
TOY = S.track("トイピアノ（こたえる）", "lead", patch="kfbToyPiano", volume=0.05, mono=True, pan=-0.22, reverb=0.24, fx=[LP(6200), DL(0.5, 0.14, 0.22)])
HK = S.track("合いの手（カチッと短いプラック）", "lead", patch="kfbSnapPluck", volume=0.058, mono=True, pan=0.0, reverb=0.2, fx=[LP(6400), DL(0.75, 0.12, 0.22)])
HK2 = S.track("合いの手（重ねたベル・1オクターブ上）", "lead", patch="kfbBellStack", volume=0.03, mono=True, pan=0.25, reverb=0.26, fx=[LP(5800)])
SCP = [S.track(f"KFB の和音（しゃくって入る）{i + 1}", "pad", patch="kfbSupersaw" if "c" in VAR else "kfbScoopChord", volume=0.022, pan=(-0.3, -0.12, 0.0, 0.12, 0.3)[i], reverb=0.16, duck=DUCK, fx=rack_supersaw(180, 4600)) for i in range(5)]
POW = [S.track(f"KFB の和音（ポワン）{i + 1}", "pad", patch="kfbSupersaw" if "c" in VAR else "kfbPowanChord", volume=0.024, pan=(-0.32, -0.14, 0.0, 0.14, 0.32)[i], reverb=0.14, duck=DUCK, fx=rack_supersaw(180, 4800)) for i in range(5)]
PIRO = S.track("ピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.04, pan=0.3, reverb=0.2, fx=[LP(5800), DL(0.75, 0.24, 0.32)])
PAD = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.022, pan=0.0, reverb=0.4, fx=[LP(5200)]) for i in range(3)]
BASS = S.track("ベース（DX7 の FM ベース）", "bass", patch="surgeBassWarmSquare" if "b" in VAR else "kfbDxFmBass", volume=0.07, pan=0, duck=0.2, fx=[LP(2000)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.09, pan=0, duck=0.3)
B808 = S.track("808（すべるベース）", "bass", patch="kfb808Slide", volume=0.075, pan=0, duck=0.25, fx=[LP(2400)])
VX = S.track("レコード（スクラッチ・針）", "guitar", patch="kfbVinylFx", volume=0.05, pan=0.08, reverb=0.12, modulate=False)
CLAP = S.track("手びょうし", "guitar", patch="kawaiiFx", volume=0.038, pan=0.0, reverb=0.2, modulate=False)
CRK = S.track("レコードのぱちぱち", "guitar", patch="kawaiiFx", volume=0.026, pan=0.0, reverb=0.05, modulate=False)
RIM = S.track("リム", "guitar", patch="kawaiiFx", volume=0.04, pan=0.1, reverb=0.12, modulate=False)
CK, CS = crush_tracks(S, 0.08, 0.06, bits=7)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.34), FXT("効果音2（きらめき）", 0.036, -0.15, 0.34)])

# ---- 書く道具 ----
def mel(track, b, s, tonic, shift=0):
    """音を「主音からの半音の数:長さ」で書く（R は休み）。小節の長さが4拍でなければ止める"""
    out, tot = [], 0.0
    for tok in s.split():
        n, L = tok.split(":")[:2]; tail = tok[len(n) + len(L) + 1:]
        tot += float(L)
        out.append(f"R:{L}" if n == "R" else f"{N(tonic + int(n) + shift)}:{L}{tail}")
    assert abs(tot - 4) < 0.02, (track.role, b, tot, s)
    track.bar(b, " ".join(out))
VXK = {"baby": "C4", "chirp": "D4", "trans": "E4", "drop": "F4", "lift": "G4", "brake": "A4", "flare": "B4"}
VXH = {}
def vx(b, at, name, L): VXH.setdefault(b, []).append((at, VXK[name], L))
def lanes(track, H, name="x"):
    for b, hits in H.items():
        out, t = [], 0.0
        for at, k, L in sorted(hits):
            if at < t - 1e-6: continue
            if at > t + 1e-6: out.append(f"R:{at - t:g}")
            L = min(L, 4 - at); out.append(f"{k}:{L:g}"); t = at + L
        if t < 4 - 1e-6: out.append(f"R:{4 - t:g}")
        track.bar(b, " ".join(out))
CLH, RMH, CRH = {}, {}, {}
def clap(b, beats=(1, 3)):
    for x in beats: CLH.setdefault(b, []).append((x, FXK["clap"], 0.5))
def rim(b, at): RMH.setdefault(b, []).append((at, FXK["rim"], 0.25))
def crackle(b): CRH.setdefault(b, []).append((0, FXK["vinyl"], 4))

def tones(b, lo, hi): pcs = chord_pcs(S.chords[b]); return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def okset(b):
    cp = chord_pcs(S.chords[b]); sc = SCL[key_of(b)]
    return cp | {pc for pc in sc if not any((pc - c) % 12 in (1, 11) for c in cp)}
def answer(b, k):                                         # トイピアノがこたえる
    vs = tones(b, 74, 91)
    TOY.bar(b, (f"R:2.5 {N(vs[-1])}:0.25 R:0.25 {N(vs[-2])}:0.25 {N(vs[-3])}:0.75", f"R:3 {N(vs[-3])}:0.25 {N(vs[-2])}:0.25 {N(vs[-1])}:0.5",
                f"R:2.25 {N(vs[-2])}:0.25 R:0.5 {N(vs[-1])}:1")[k % 3])

BW = (("x.....x.x.......", "0 4 3"), ("x..x......x..x..", "0 7 4 2"), ("x.....x...x...x.", "0 a 0 4"), ("x.....x.x.x.....", "0 7 4 a"))
def bass(b, k, pat=None):
    p, st = BW[k % 4]; walk(S, BASS, b, pat or p, st, 28, SCL[key_of(b)])
def sub(b, pat="x---------------"): r = low_root(S.chords[b], 26); SUB.bar(b, grid(pat, lambda i: r))
def b808(b, k):
    r = low_root(S.chords[b], 26)
    B808.bar(b, grid(("X-----x---x-----", "X-----x-----x---", "X-------x-x-----", "X-----x---x---x-")[k % 4], lambda i: r + (12 if i in (10, 14) and k % 2 else 0)))
def comp(b, pat, center=62, tr=EP): chord_tracks(S, tr, b, pat, center)
COMP = ("x..x..x...x.x...", "x.....x..x..x...", "..x..x....x..x..", "x..x.....x..x.x.")

# ---- ドラム ----
G = {   # この曲の型（16分。シャッフルは書き出しの swing で付く）
 "boom": [dict(k="X.....x...x.....", s="....X..o....X.o.", h="x.x.x.x.x.x.x.xO"), dict(k="X..x......x..x..", s="....X......oX...", h="x.x.x.xxx.x.x.x."),
          dict(k="X.....x.x.....x.", s="..o.X..o....X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.x...", s="....X..o..o.XoXo", h="x.x.x.x.x.x.....")],
 "quiet": [dict(k="X.........x.....", s=NO, h="x...x...x...x..."), dict(k="X.....x...x.....", s=NO, h="x...x...x...x.x.")],
 "half": [dict(k="X.....x...x.....", s="........X.......", h="x.xxx.xxx.xxx.xx"), dict(k="X.....x...x..x..", s="........X.....o.", h="x.xxx.xxx.xxx.xO")],
 "solo": [dict(k="X..x..x...x..x..", s="....X..o.o..X..o", h=NO), dict(k="X.....x.x.....x.", s="..o.X..o....Xo..", h=NO)],
 "max": [dict(k="X.....x.x.x.....", s="....X..o....X..o", h="x.xxx.xxx.xxx.xO"), dict(k="X..x..x...x..x..", s="....X..o..o.X...", h="x.xxx.xxx.xxx.xx")],
}
def drum(b, kind, i, crash_=False, ride=False, fill=None):
    g = G[kind][i % len(G[kind])]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": ("C" if crash_ else ".") + NO[1:]}
    if ride: bar["c"] = ("C" if crash_ else "r") + ".r.r.r.r.r.r.r.r"[1:] if False else (("C" if crash_ else "r") + ".r.r.r.r.r.r.r.")[:16]
    if crash_: bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X.x..x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25 A3:0.25! F3:0.5!")

# ---- 三毛（主音からの半音）----
MIKE = ["R:0.5 12:0.25 12:0.25 12:0.25 R:0.25 14:0.25 12:0.25 R:0.5 9:0.25 7:0.25 9:0.5 R:0.5",
        "8:0.25 8:0.25 R:0.25 7:0.25 5:0.5 R:0.25 2:0.25 5:0.25 7:0.25 8:0.5 R:1",
        "R:0.25 9:0.25 11:0.25 R:0.25 11:0.25 11:0.25 R:0.5 14:0.5 11:0.25 9:0.25 7:1",
        "13:0.166667 16:0.166667 19:0.166666 16:0.5 R:0.5 13:0.25 9:0.25 R:0.5 7:1.5",
        "R:0.5 14:0.25 14:0.25 R:0.25 14:0.25 17:0.5 R:0.25 14:0.25 12:0.25 R:0.25 9:0.5 R:0.5",
        "12:0.25 12:0.25 13:0.25 R:0.25 17:0.5 R:0.5 19:0.25 17:0.25 13:0.5 R:1",
        "R:0.25 16:0.25 14:0.25 12:0.25 R:0.25 11:0.25 R:0.25 9:0.25 R:0.5 7:0.5 4:1",
        "7:0.166667 9:0.166667 12:0.166666 14:0.5 R:0.5 R:2.5",
        "R:0.5 16:0.25 16:0.25 16:0.25 R:0.25 19:0.25 16:0.25 R:0.5 14:0.25 12:0.25 14:0.5 R:0.5",
        "20:0.25 20:0.25 R:0.25 19:0.25 17:0.5 R:0.25 14:0.25 17:0.25 19:0.25 20:0.5 R:1",
        "16:0.25 R:0.25 16:0.25 R:0.25 16:0.25 14:0.25 R:0.25 11:0.25 9:0.25 R:0.25 11:0.5 R:1",
        "R:0.5 13:0.25 13:0.25 16:0.25 13:0.25 9:0.25 R:0.25 7:0.5 R:1.5",
        None, None, None,
        "14:0.25 14:0.25 12:0.25 R:0.25 7:0.25 R:0.75 R:2"]
MIKE[12:15] = MIKE[4:7]
# ---- 黒ねこ（ゴムのベース。主音 D2 からの半音）----
KURO = ["-3:0.75 R:0.25 -3:0.25 0:0.25 R:0.5 4:0.5 7:0.25 R:0.25 9:0.5 R:0.5",
        "12:0.166667 11:0.166667 9:0.166666 7:0.5 R:0.5 4:0.25 R:0.25 -3:1.5 R:0.5",
        "5:0.75 R:0.25 5:0.25 9:0.25 R:0.5 11:0.5 12:0.25 R:0.25 16:0.5 R:0.5",
        "14:0.5 12:0.25 R:0.25 11:0.5 9:0.25 R:0.25 5:2",
        None, "9:0.25 9:0.25 12:0.25 R:0.25 16:0.5 14:0.166667 12:0.166667 9:0.166666 7:1 R:1",
        None, "16:0.25 14:0.25 12:0.25 11:0.25 9:0.25 7:0.25 5:0.5 R:2",
        None, None, None, "5:0.5 R:3.5"]
for a_, b_ in ((4, 0), (6, 2), (8, 0), (9, 1), (10, 2)): KURO[a_] = KURO[b_]
KURO_LOOP = {1: "5:0.5 8:0.25 R:0.25 12:0.5 14:0.25 R:0.25 12:0.25 8:0.25 5:0.5 R:1",
             3: "9:0.25 R:0.25 13:0.25 16:0.25 19:0.5 R:0.25 16:0.25 13:0.25 9:0.25 R:0.5 7:0.5 R:0.5",
             5: "1:0.5 R:0.25 5:0.25 8:0.5 12:0.5 R:0.5 7:0.25 R:0.25 1:1",
             7: "7:0.25 9:0.25 R:0.5 12:0.25 14:0.25 R:0.5 17:0.5 19:0.166667 17:0.166667 14:0.166666 12:1"}
# ---- 合いの手（主音からの半音。ト長調・ヘ長調では主音が変わるだけ）----
HOOK = ["19:0.5 R:0.25 17:0.25 R:0.5 14:0.5 16:0.25 R:0.25 14:0.25 12:0.25 R:1",
        "20:0.5 R:0.25 16:0.25 R:0.5 13:0.5 15:0.25 R:0.25 13:0.25 11:0.25 R:1",
        "19:0.5 R:0.25 15:0.25 R:0.5 12:0.5 14:0.25 R:0.25 12:0.25 10:0.25 R:1",
        "12:0.25 14:0.25 R:0.25 14:0.25 R:0.5 17:1.5 R:1",
        "21:0.75 19:0.25 R:0.5 16:0.5 R:0.25 14:0.25 16:0.5 R:1",
        "21:0.25 R:0.25 19:0.5 16:0.5 R:0.5 14:0.25 16:0.25 R:0.5 11:1",
        "14:0.5 16:0.25 R:0.25 21:0.5 R:0.5 19:0.25 16:0.25 R:0.5 14:0.5 R:0.5",
        "16:0.25 14:0.25 11:0.25 R:0.25 9:0.25 R:0.25 7:2.5"]
HOOKT = {"D": 0, "F": 3, "G": 5}
def staccato(s):
    """合いの手の旋律を、ドロップ用に短く切る（長い音は 1/4 拍だけ鳴らして休む）"""
    out = []
    for tok in s.split():
        n, L = tok.split(":"); L = float(L)
        if n == "R" or L <= 0.25 + 1e-6: out.append(tok)
        else: out += [f"{n}:0.25", f"R:{L - 0.25:g}"]
    return " ".join(out)
# 全員のドロップ（まんげつ）だけの新しい対旋律（三毛が受け持つ）
COUNTER = ["R:1 9:0.25 12:0.25 R:0.25 14:0.25 R:0.5 16:0.5 R:1", "R:1 8:0.25 11:0.25 R:0.25 13:0.25 R:0.5 15:0.5 R:1",
           "R:0.5 7:0.25 10:0.25 R:0.25 12:0.5 R:0.25 14:0.166667 15:0.166667 17:0.166666 19:1 R:0.5", "R:0.25 17:0.25 14:0.25 12:0.25 R:0.5 9:0.25 R:0.25 7:2",
           "R:1 11:0.25 14:0.25 R:0.25 16:0.25 R:0.5 19:0.5 R:1", "R:1 9:0.25 12:0.25 R:0.25 14:0.25 R:0.5 16:0.5 R:1",
           "R:0.5 14:0.25 16:0.25 R:0.25 19:0.5 R:0.25 21:0.166667 19:0.166667 16:0.166666 14:1 R:0.5", "12:0.25 R:0.25 11:0.25 R:0.25 9:0.25 R:0.25 7:2.5"]

# ---- ボスねこの鍵盤（早弾き）----
class Keys:
    def __init__(self): self.cur = 77
    def ladder(self, b, lo=60, hi=96): ok = okset(b); return [m for m in range(lo, hi + 1) if m % 12 in ok]
    def arp_up(self, b, n, step):
        ts = tones(b, 60, 96); i = next((k for k, m in enumerate(ts) if m >= self.cur - 2), 0)
        if i + n > len(ts): i = max(0, next((k for k, m in enumerate(ts) if m >= 67), 0))
        if i + n > len(ts): i = max(0, len(ts) - n)
        seq = ts[i:i + n]; assert len(seq) == n, (b, n, len(ts)); self.cur = seq[-1]; return [(m, step) for m in seq]
    def scale_down(self, b, n, step):
        L = self.ladder(b); j = max((k for k, m in enumerate(L) if m <= self.cur + 2), default=len(L) - 1)
        if j - n < 0: j = min(len(L) - 1, n + 4)
        seq = [L[max(0, j - k)] for k in range(n)]; self.cur = seq[-1]; return [(m, step) for m in seq]
    def blues(self, b):
        r = low_root(S.chords[b], 67); self.cur = r + 4
        return [(r + 3, 1 / 12), (r + 4, 1 / 6), (r + 7, 1 / 6), (r + 10, 1 / 6), (r + 12, 0.5), (r + 10, 0.25), (r + 7, 0.25), (r + 3, 1 / 12), (r + 4, 1 / 3)]
    def trill(self, b, beats):
        ts = tones(b, 72, 91); a = min(ts, key=lambda m: abs(m - self.cur)); L = self.ladder(b, 70, 96); up = next((m for m in L if m > a), a + 2)
        n = int(round(beats * 6)); self.cur = a; return [((a, up)[k % 2], 1 / 6) for k in range(n)]
    def hold(self, b, beats): ts = tones(b, 72, 91); a = min(ts, key=lambda m: abs(m - self.cur)); self.cur = a; return [(a, beats)]
    def bar(self, b, plan):
        ev = []
        for kind, a in plan:
            if kind == "up": ev += self.arp_up(b, *a)
            elif kind == "down": ev += self.scale_down(b, *a)
            elif kind == "blues": ev += self.blues(b)
            elif kind == "trill": ev += self.trill(b, a)
            elif kind == "hold": ev += self.hold(b, a)
            elif kind == "rest": ev.append((None, a))
        tot = sum(L for _, L in ev); assert abs(tot - 4) < 0.02, (b, plan, tot)
        RH.bar(b, " ".join(f"R:{L:.6f}" if m is None else f"{N(m)}:{L:.6f}" + ("!" if k == 0 else "") for k, (m, L) in enumerate(ev)))
KY = Keys()
T6, T8 = 1 / 6, 1 / 8
SOLO_PLAN = [
    [("up", (9, T6)), ("hold", 1.0), ("rest", 0.5), ("down", (8, T8))],
    [("blues", 0), ("rest", 0.5), ("up", (9, T6))],
    [("hold", 1.0), ("down", (16, T8)), ("hold", 1.0)],
    [("trill", 1.0), ("up", (6, T6)), ("hold", 1.5), ("rest", 0.5)],
    [("rest", 0.5), ("up", (9, T6)), ("down", (8, T8)), ("hold", 1.0)],
    [("hold", 1.0), ("trill", 1.0), ("rest", 0.5), ("down", (12, T8))],
    [("up", (12, T6)), ("hold", 2.0)],
    [("down", (12, T8)), ("rest", 0.5), ("up", (6, T6)), ("hold", 1.0)],
    [("up", (6, T6)), ("down", (8, T8)), ("up", (6, T6)), ("hold", 1.0)],
    [("blues", 0), ("blues", 0)],
    [("up", (9, T6)), ("down", (12, T8)), ("trill", 1.0)],
    [("up", (8, T8)), ("up", (8, T8)), ("hold", 2.0)],
    [("rest", 1.0), ("hold", 0.5), ("down", (20, T8))],
    [("trill", 2.0), ("up", (6, T6)), ("hold", 1.0)],
    [("up", (12, T6)), ("down", (6, T6)), ("hold", 1.0)],
    [("hold", 2.0), ("rest", 2.0)],
]
def cat_walk(b, i):
    """ねこが鍵盤の上を歩く: でたらめ → 音階の中でばらばら → 少しまちがえる上り → 完ぺきな早弾き"""
    rnd = random.Random(300 + i); ev = []; t = 0.0
    if i == 0:
        while t < 4 - 1e-6:
            L = min(rnd.choice((0.125, 1 / 6, 0.25, 1 / 3, 0.5)), 4 - t)
            if rnd.random() < 0.22: ev.append((None, L))
            else: ev.append((rnd.randint(57, 86), L))
            t += L
    elif i == 1:
        lad = KY.ladder(b, 62, 88)
        while t < 4 - 1e-6:
            L = min(rnd.choice((T6, T6, 0.25, 1 / 3)), 4 - t); ev.append((rnd.choice(lad) if rnd.random() > 0.12 else None, L)); t += L
    elif i == 2:
        lad = KY.ladder(b, 62, 90); seq = lad[:24]; bad = {5, 14}
        for k, m in enumerate(seq):
            if t >= 4 - 1e-6: break
            L = min(T6, 4 - t); ev.append((m + (1 if k in bad else 0), L)); t += L
        if t < 4 - 1e-6: ev.append((None, 4 - t))
    else:
        KY.cur = 65; KY.bar(b, [("up", (12, T6)), ("hold", 1.5), ("rest", 0.5)]); return
    RH.bar(b, " ".join(f"R:{L:.6f}" if m is None else f"{N(m)}:{L:.6f}" for m, L in ev))

# ---- 書く ----
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1; k_ = key_of(b); ton = TON[k_]
    if n == "隣の部屋":                                      # 針を落とす → 壁ごしのループ（こもった音）
        crackle(b)
        if i == 0: vx(b, 0, "drop", 1.6)
        if i >= 1:
            comp(b, COMP[i % 4], 62, MUF); MK.bar(b, lane16(G["boom"][i % 4]["k"])); MS.bar(b, lane16(G["boom"][i % 4]["s"].replace("o", ".")))
            bass(b, i)
        if i == 6: FXB.add(b, 0, "riser", 4) if False else None
        if last: FXB.add(b, 0, "riser", 4); vx(b, 2.5, "chirp", 0.5); vx(b, 3.25, "chirp", 0.5)
    elif n == "三毛の番":                                    # 1匹め: しゃべるプラック（ラップのように刻む）
        drum(b, "boom", i, crash_=i == 0, fill="short" if i % 8 == 7 else None); bass(b, i); comp(b, COMP[i % 4])
        mel(TALK, b, MIKE[i], ton)
        if i % 4 == 3: answer(b, i // 4)
        if i % 8 == 7: vx(b, 3, "baby", 0.5)
        if i == 0: FXB.add(b, 0, "impact", 1.5)
        if i in (0, 8): sub(b)
    elif n in ("合いの手", "合いの手F", "全員サイファー"):    # 合いの手（KFB の和音・手びょうし）
        sh = HOOKT[k_]; hookline = HOOK[i % 8]; base_ton = TON["D"]
        drum(b, "max" if n == "全員サイファー" else "boom", i, crash_=i % 4 == 0, fill="cresc" if last else ("short" if i % 4 == 3 else None))
        clap(b); bass(b, i + 1); sub(b, "x-------x-------")
        scoop_chords(S, SCP, b, ("x-------x--x----", "x-----x---x-----")[i % 2], 60, scoop=i % 4 == 0)
        if i % 4 == 0 and "d" not in VAR: chord_tracks(S, PAD, b, "x---------------", 64)
        if n == "全員サイファー" and i < 8:                 # 2小節ずつ交代: 三毛 → 黒ねこ → ボスねこ → トイピアノ
            who = i // 2
            if who == 0: mel(TALK, b, hookline, base_ton + sh)
            elif who == 1: mel(RUB, b, hookline, base_ton + sh - 24)
            elif who == 2: KY.cur = 76; KY.bar(b, SOLO_PLAN[(8, 10)[i % 2]] if i % 2 == 0 else [("up", (9, T6)), ("down", (12, T8)), ("hold", 1.0)])
            else: mel(TOY, b, hookline, base_ton + sh + 12)
            if who != 2: comp(b, COMP[i % 4])
        else:
            mel(HK, b, hookline, base_ton + sh)
            if "d" not in VAR: mel(HK2, b, hookline, base_ton + sh + 12)
            if n == "全員サイファー": mel(TALK, b, COUNTER[i % 8], base_ton + sh - 12)
            if i % 2 == 1 and n != "合いの手F": vx(b, 3, "chirp", 0.5)
            if n == "合いの手F" and i % 4 == 3: KY.cur = 72; KY.bar(b, [("rest", 2.5), ("up", (9, T6))])
            if n == "合いの手F" and i % 4 != 3: comp(b, COMP[i % 4])
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last and n == "合いの手": vx(b, 2, "flare", 1.0)
    elif n == "黒ねこの番":                                  # 2匹め: ゴムのベースが旋律。いちばん静か（キック・リム・ハイハットだけ）
        drum(b, "quiet", i); rim(b, 1); rim(b, 3); rim(b, 3.75) if i % 4 == 3 else None
        mel(RUB, b, KURO[i], 38)
        if i % 2 == 0: comp(b, "x---------------", 60)
        if i % 4 == 1: answer(b, i)
        if i == 10: FXB.add(b, 0, "riser", 4) if False else None
        if last: vx(b, 1, "trans", 1.0); vx(b, 2.5, "baby", 0.5); FXB.add(b, 0, "riser", 4)
    elif n == "かけあい":                                    # 三毛 ↔ 黒ねこ（1小節ずつ）
        drum(b, "boom", i + 1, fill="short" if last else None); comp(b, COMP[(i + 2) % 4])
        if i % 2 == 0: mel(TALK, b, MIKE[(0, 2, 4, 6)[i // 2]], ton); bass(b, i)
        else: mel(RUB, b, KURO_LOOP[i], 38); rim(b, 1)
        if last: FXB.add(b, 0, "riser", 4); vx(b, 3, "chirp", 0.5)
    elif n in ("ドロップ", "まんげつ"):                      # KFB のドロップ: 半分の速さのシャッフル・ポワンと開く和音・808・ピロピロピーン
        sh = HOOKT[k_]; base_ton = TON["D"]
        drum(b, "half", i, crash_=i % 4 == 0, fill="toms" if i % 8 == 7 and not last else None)
        pump_chords(S, POW, b, ("x-------x-------", "x-------x--x----")[i % 2], 60); b808(b, i); sub(b, "x-------x-------")
        mel(HK, b, staccato(HOOK[i % 8]), base_ton + sh + 12)
        if i % 4 == 2: pirorin(PIRO, S, b, 74, 98, n=8, at=2.0, k=i)
        if n == "まんげつ":
            mel(TALK, b, COUNTER[i % 8], base_ton + sh)
            if i % 2 == 1: KY.cur = 79; KY.bar(b, [("rest", 2.0), ("trill", 1.0), ("up", (6, T6))])
            clap(b, (2,))
        else:
            if i % 2 == 1: answer(b, i)
            if i == 12: KY.cur = 74; KY.bar(b, [("rest", 3.0), ("up", (6, T6))])     # ボスねこが少しだけ顔を出す
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i == 8 and n == "ドロップ": vx(b, 0, "trans", 1.0)
        if last and n == "ドロップ":                         # レコードが止まる → 1拍の無音
            D.K[b] = "X......." + "." * 8; D.S[b] = NO; D.H[b] = NO
            for t_ in POW: t_.ev = [e for e in t_.ev if e[0] < b * 4 + 1]
            HK.ev = [e for e in HK.ev if e[0] < b * 4 + 1]; B808.ev = [e for e in B808.ev if e[0] < b * 4 + 1]; SUB.ev = [e for e in SUB.ev if e[0] < b * 4 + 1]
            TOY.ev = [e for e in TOY.ev if e[0] < b * 4]; PIRO.ev = [e for e in PIRO.ev if e[0] < b * 4]
            vx(b, 1, "brake", 2.0)
        if last and n == "まんげつ": vx(b, 3, "flare", 1.0)
    elif n == "鍵盤を歩く":                                  # ヘ長調へ。ねこが鍵盤の上を歩く
        cat_walk(b, i)
        if i == 0: put_bar(D, b, {"k": NO, "s": NO, "h": NO, "t": NO, "c": NO})
        elif i == 1: put_bar(D, b, {"k": "X.........x.....", "s": NO, "h": "x...x...x...x...", "t": NO, "c": NO}); sub(b)
        elif i == 2: drum(b, "quiet", 1); bass(b, 0); comp(b, "x---------------", 58)
        else: drum(b, "solo", 0, fill="short"); bass(b, 1); comp(b, "x.....x.........", 58); FXB.add(b, 0, "riser", 4)
    elif n == "ボスねこの番":                                # 鍵盤の早弾き（ライドで刻む）
        drum(b, "solo", i, crash_=i == 0, ride=True, fill="cresc" if last else ("short" if i % 4 == 3 else None))
        KY.bar(b, SOLO_PLAN[i]); bass(b, i); comp(b, ("x.....x...x.....", "..x.....x..x....", "x.....x.....x...", "...x....x.....x.")[i % 4], 57)
        if i % 8 == 0: sub(b)
        if i % 8 == 5: vx(b, 3, "chirp", 0.5)
        if i == 0: FXB.add(b, 0, "impact", 1.5)
    elif n == "つなぎ":                                       # ト長調へ: 全員が止まって、スクラッチとライザー
        put_bar(D, b, {"k": "X" + NO[1:], "s": "........xxxxXXXX", "h": NO, "t": NO, "c": NO})
        vx(b, 0, "trans", 1.0); vx(b, 1.5, "chirp", 0.5); FXB.add(b, 0, "riser", 4); comp(b, "x---------------", 60)
    elif n == "朝":                                           # 1匹ずつ帰る → 針を上げる
        crackle(b)
        if i < 8:
            if i < 6: drum(b, "boom" if i < 4 else "quiet", i, crash_=i == 0)
            else: put_bar(D, b, {"k": "X.........x.....", "s": NO, "h": NO, "t": NO, "c": NO}); rim(b, 1); rim(b, 3)
            if i < 6: bass(b, i)
            comp(b, COMP[i % 4])
            if i < 2: mel(TALK, b, MIKE[(0, 2)[i]], TON["G"])
            if i < 4 and i >= 2: mel(RUB, b, KURO_LOOP[(1, 3)[i - 2]], 43)
            if 4 <= i < 6: KY.cur = 79; KY.bar(b, [("rest", 1.0), ("up", (6, T6)), ("hold", 2.0)])
            if i in (1, 3, 5, 7): answer(b, i)
        elif i == 8:
            comp(b, "x---------------", 62); TOY.bar(b, f"R:1 {N(83)}:0.5 {N(79)}:0.5 {N(76)}:0.5 {N(74)}:1.5")
        else:
            comp(b, "x---------------", 62); vx(b, 2.0, "lift", 1.0); FXB.add(b, 0, "kira", 1)

lanes(VX, VXH); lanes(CLAP, CLH); lanes(RIM, RMH); lanes(CRK, CRH)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。Kawaii future bass × ヒップホップ（シャッフル・120・ニ長調 → ヘ長調 → ト長調・約4分22秒）。"
          "夜の路地でねこたちがサイファーをする物語。三毛（しゃべるプラック）→ 黒ねこ（ゴムのベース）→ ボスねこ（DX7 の電子ピアノの早弾き）と主役が交代し、"
          "最後は全員で回す。ねこが鍵盤の上を歩く「でたらめ → 早弾き」の場面。針を落として始まり、針を上げて終わる。スクラッチは自作の音源 kfbVinylFx")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"隣の部屋": -2.5, "合いの手": 0.5, "黒ねこの番": -1.0, "ドロップ": 1.0, "ボスねこの番": 0.5, "合いの手F": 1.0, "全員サイファー": 2.0, "まんげつ": 2.0, "朝": 1.0}, swing=SW["swing16"], feel="laidback", human=0.36)
import json as _j
_js = _j.load(open(sys.argv[1])); _js["swing"] = SW["swing"]; _j.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
