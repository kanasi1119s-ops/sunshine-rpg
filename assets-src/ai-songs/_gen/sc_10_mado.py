# SC 10「図書館の窓辺」（仮）Library Window — インスト。ジャズのピアノ・トリオのバラード。4分の4・65・変イ長調。73小節・約4分30秒。
# 2026-11-30 人間「曲作ってみて」（楽譜5つ。これは 5つめ: Transcription - ScreenRecording 2026-11-30 10:24・4小節・65 BPM・フラット4つ・Piano RH/LH）
#   「午前10時台の同じ5分間、町の5か所」の5曲め（10:24 の図書館）。
# 楽譜から読みとった素材（人間が作ったもの。この曲の芯）:
#   ・右手が Ab4〜Ab5 の間で、2〜3音の和音の固まりを16分で細かく打つ（間に16分休符が入る）。左手は Eb2・F2・Bb2・Db3 を16分の2つ組で
#   → この弾き方を「ページを指ではじく音」にして、「ページをめくる」で一瞬だけ、「しおりの手紙」で全部使う（速弾きの右手は別のトラック）
# 形: くじ（form_dice.py --skeleton 1024 270 65 --not-start ドラム --not-start 立ち上げ --not-start 歌）。始まり＝いちばん静かな場面から。
#   終わりは「テンポを落として終わる」が出たが、じゃがいもフェスティバル（テンポを落とす）と同じなので「始まりと同じ音にもどって終わる」に人が直した。
# 物語: 10時24分。町の図書館の閲覧室。壁の時計の音 → 返された本を開く → 窓の光が机の上を動く → ページをめくると、しおりの代わりに手紙がはさまっている
#   → 読んで手が止まる → もう一度読み返す → 新しいページへ。最後はまた時計の音（同じ音の連打）にもどる。
# この曲だけのもの: 最初の「同じ音を3回打ってから跳ぶ」句が時計。2つめの場面がいきなりベースのソロ（今までの曲にない置き方）。
#   ホ長調の和音（Emaj7）へ3度で飛ぶ所が、窓の光が動く所。
# 楽器（ジャズの条件）: 生ピアノ（録音・Salamander）、指で弾くベース（録音）、ドラム（Naked Drums。ブラシの代わりに小さいスネアとライド）。電子音・効果音なし。
# v4（2026-11-30 人間「sc10はピアノのとFXだけでいいんじゃないかな」）: ベースとドラムを外し、ピアノとFXだけにした。
#   ベースの役はピアノの左手（低い音）が受けもち、2つめの場面は「左手のソロ」（同じ旋律を1オクターブ上で）。
#   FX: 最初と最後の「じー」という針の音、場面の変わり目の逆回し・上がる音、窓の光と手紙のきらめき、止まる所の下がる音。旋律には、ピアノのこだま（遅れて響く2本め）を重ねる。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("74", "mado", "図書館の窓辺（仮）", "Library Window", 65, 4, "Ab", "major", "ジャズのピアノ・トリオのバラード（インスト）")
S.kit = "naked"; S.flags = "--piano salamander --bass finger " + S.flags + " --space room --space-wet 0.2"
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("静かな閲覧室", 12, "intro", ["Abmaj9", "Dbmaj7#11", "Abmaj9", "Dbmaj7#11", "Fm9", "Bbm9", "Eb7sus4", "Emaj7", "Dbmaj9", "Cm7", "Fm11", "Eb7sus4"])
scene("左手のソロ", 10, "solo", ["Fm9", "Fm9", "Dbmaj7#11", "Dbmaj7#11", "Bbm9", "Eb13", "Abmaj9", "Gm7b5", "C7b9", "Eb7sus4"])
scene("窓の光", 12, "verse", ["Dbmaj9", "Cm7", "Bbm9", "Abmaj9", "Gbmaj7", "Fm9", "Emaj7", "Eb7sus4", "Dbmaj9", "Dm7b5", "Dbm6", "Eb7sus4"])
scene("ページをめくる", 6, "pre", ["Abmaj9", "Dbmaj7#11", "Fm9", "Emaj7", "Bbm9", "Eb13"])
scene("しおりの手紙", 8, "chorus", ["Fm9", "Dbmaj7#11", "Bbm9", "Eb7sus4", "Fm9", "Dbmaj7#11", "Gbmaj7", "Eb13"])
scene("止まる", 1, "bridge", ["Emaj7"])
scene("読み返す", 12, "chorus", ["Dbmaj9", "C7b9", "Fm9", "Ebm7", "Ab13", "Dbmaj7#11", "Gbmaj7", "Fm11", "Emaj7", "Eb13", "Dbm6", "Eb7sus4"])
scene("新しい頁", 12, "outro", ["Abmaj9", "Fm9", "Dbmaj7#11", "Bbm9", "Eb7sus4", "Emaj7", "Dbmaj9", "Cm7", "Fm9", "Dbmaj7#11", "Eb7sus4", "Abmaj9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.12
SCL = {8, 10, 0, 1, 3, 5, 7}
S.drum_gain = {"snare": {"gainDb": -9}, "kick": {"gainDb": -7}, "hihat": {"gainDb": -6}}   # ブラシの代わり: 小さく、やわらかく
S.ride_vol = 0.055

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
PIANO = lambda v, pn, rv=0.26, **k: dict(volume=v, pan=pn, reverb=rv, sustain=1.7, bright=-0.25, **k)
PRH = S.track("ピアノ右手（旋律）", "piano", mono=True, **PIANO(0.15, 0.08))
PC = [S.track(f"ピアノ右手（和音）{i + 1}", "piano", **PIANO(0.055, (0.18, 0.24, 0.3)[i])) for i in range(3)]
PL = [S.track(f"ピアノ左手（3度と7度）{i + 1}", "piano", **PIANO(0.055, (-0.14, -0.2)[i])) for i in range(2)]
PROOT = S.track("ピアノ左手（低い音）", "piano", **PIANO(0.075, -0.22, 0.24))
PRUN = [S.track(f"ピアノの速弾き（ページをはじく）{i + 1}", "piano", **PIANO(0.05, (0.3, 0.38, 0.22)[i], 0.3)) for i in range(3)]
BASS = S.track("ピアノ左手（ベースの役）", "piano", **PIANO(0.085, -0.1, 0.22))      # v4: ベースを外し、ピアノの左手が低い音を受けもつ
PECHO = S.track("ピアノのこだま（遅れて響く2本め）", "piano", mono=True, **PIANO(0.045, -0.3, 0.55))
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.04, 0.1, 0.4), FXT("効果音の重ね2（針の音・きらめき・逆回し）", 0.035, -0.15, 0.45)])


def chk(L):
    for s in L: assert abs(sum(float(x.split(":")[1].rstrip("!")) for x in s.split()) - 4) < 1e-6, s


# ================= ピアノ =================
def comp(b, pat, center=63): chord_tracks(S, PC, b, pat, center)
def shell(b, pat="x---------------", center=53): chord_tracks(S, PL, b, pat, center, 2)
def root_(b, pat="x---------------", lo=32): PROOT.bar(b, grid(pat, lambda i: low_root(S.chords[b], lo)))

SP = ["..x.xx.xx.x.xx.x", "x.xx.x..xx.x.xxx", ".xx.x.xx.x..xx.x", "x..xx.x.xxx.x..x"]   # 楽譜の右手の打ち方（16分の和音の固まり。間に休み）
def score_fig(b, k, only=None):
    """楽譜の右手: 2つの高さの和音を、打つたびに入れかえる（上の音が動いて聞こえる）。only=(から, まで) の16分だけ"""
    pat = SP[k % 4]
    if only: pat = "".join(c if only[0] <= i < only[1] else "." for i, c in enumerate(pat))
    v1, v2 = sorted(voice(S.chords[b], 67, 3)), sorted(voice(S.chords[b], 73, 3))
    hits = [i for i, c in enumerate(pat) if c == "x"]
    for j, t in enumerate(PRUN):
        out, pos = [], 0
        for q, o in enumerate(hits):
            nx = hits[q + 1] if q + 1 < len(hits) else 16
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            v = (v1, v2)[q % 2]; L_ = min(nx - o, 2)
            out.append(f"{N(v[j])}:{L_ / 4:g}" + ("!" if o in (0, 8) else ""))
            if nx - o > L_: out.append(f"R:{(nx - o - L_) / 4:g}")
            pos = nx
        if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
        t.bar(b, " ".join(out))
LHP = ["x.x.....x.x.....", "x.x...x.....x.x.", "x.....x.x.x.....", "..x.x...x.x...x."]   # 楽譜の左手（16分の2つ組）
def score_lh(b, k): PROOT.bar(b, grid(LHP[k % 4], lambda i: low_root(S.chords[b], 39) + (7 if i % 4 == 2 else 0)))


# ================= ベース =================
def bass(b, pat, steps): walk(S, BASS, b, pat, steps, 36, SCL)
B2 = [("x-------x-------", "0 4"), ("x-------x---x---", "0 4 2"), ("x-----x-x-------", "0 2 4"), ("x-------x-----x-", "0 4 a")]
B4 = [("x---x---x---x---", "0 2 4 5"), ("x---x---x---x---", "0 4 2 a"), ("x---x---x--xx---", "0 1 2 4 a"), ("x---x---x---x---", "0 b a 1")]
BSOLO = ["F2:1 C3:0.5 Eb3:0.5 G3:1 Ab3:1", "G3:0.5 F3:0.5 Eb3:0.5 C3:0.5 Ab2:1.5 R:0.5", "Db2:1 Ab2:0.5 C3:0.5 F3:1.5 G3:0.5", "F3:1 Eb3:0.5 C3:0.5 Ab2:2",
         "Bb1:1 F2:0.5 Ab2:0.5 C3:0.75 Db3:0.25 C3:1", "Bb2:1 G2:0.5 Eb2:0.5 Db2:1 C2:1", "Ab1:1.5 Eb2:0.5 G2:0.5 Bb2:0.5 C3:1", "Db3:1 Bb2:0.5 G2:0.5 F2:1 Db2:1",
         "C2:0.5 E2:0.5 G2:0.5 Bb2:0.5 Db3:1.5 C3:0.5", "Bb2:1 Ab2:1 Eb2:1 R:1"]
chk(BSOLO)

# ================= ドラム（ブラシの代わり: 小さいスネアの回し・足のハイハット・ライド）=================
BR = {"swish": dict(k="o...............", s="o.o.x.o.o.o.x.o.", h="....x.......x..."),
      "swish2": dict(k="o.......o.......", s="o.o.x.o.o.o.x.oo", h="....x.......x..."),
      "light": dict(k="................", s="o.......o.......", h="....x.......x..."),
      "ride": dict(k="o.......o.......", s="....o..o....o...", h="....x.......x...", c="r...r.r.r...r.r."),
      "ride2": dict(k="o.....o.o.......", s="....x..o.o..x..o", h="....x.......x...", c="r...r.r.r...r.rr")}
def dr(b, kind, crash_=None, fill=None):
    return                                                                                  # v4: ドラムなし
    g = BR[kind]; c = g.get("c", NO)
    if crash_: c = crash_ + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": c})
    if fill == "drag": D.S[b] = D.S[b][:12] + "oxoX"; D.H[b] = D.H[b][:12] + "...."
    elif fill == "toms": D.S[b] = D.S[b][:8] + "o.x....."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:2.5 C4:0.5 A3:0.5! F3:0.5")
    elif fill == "cresc": fill_cresc(D, b, 2, True)

# ================= 旋律 =================
YOMI = ["Eb5:0.5 Eb5:0.5 Eb5:0.5 C6:1.5 R:1", "Bb5:0.75 Ab5:0.25 F5:1 G5:2", "Eb5:0.5 Eb5:0.5 Eb5:0.5 Bb5:1 Ab5:0.5 R:1", "F5:1.5 Eb5:0.5 C5:2",
        "R:0.5 C5:0.5 C5:0.5 C5:0.5 Ab5:2", "F5:0.75 Db5:0.25 C5:1 Bb4:2", "R:1 Ab4:0.5 Bb4:0.5 Db5:0.5 Eb5:0.5 F5:1", "G#5:1.5 F#5:0.5 D#5:2",
        "Eb5:0.5 Eb5:0.5 Eb5:0.5 Ab5:1 F5:1.5", "G5:1 Eb5:0.5 D5:0.5 C5:2", "R:0.5 Bb4:0.5 C5:0.5 Eb5:0.5 Ab5:1 G5:1", "F5:3 R:1"]
MADO = ["C6:1.5 Ab5:0.5 F5:1 Eb5:1", "G5:1.5 Eb5:0.5 Bb4:2", "Ab5:1.5 F5:0.5 Db5:1 C5:1", "Bb4:1 C5:1 Eb5:2",
        "Bb5:1.5 F5:0.5 Db5:1 Bb4:1", "Ab4:0.5 C5:0.5 Eb5:0.5 G5:0.5 Ab5:2", "G#5:1 F#5:0.5 E5:0.5 B4:2", "R:0.5 Ab4:0.5 Bb4:0.5 Db5:0.5 F5:1 Eb5:1",
        "C6:1 Bb5:0.5 Ab5:0.5 F5:1 Eb5:1", "F5:1.5 D5:0.5 C5:1 Ab4:1", "Ab4:1 Bb4:1 E5:2", "Eb5:1 Db5:0.5 Bb4:1.5 R:0.5 Eb5:0.5"]
PAGE = ["Eb5:0.5 Eb5:0.5 C6:1.5 Bb5:0.5 Ab5:1", "F5:2 R:1 Ab5:1", "G5:1 F5:0.5 Eb5:0.5 C5:2", "R:1 B4:0.5 D#5:0.5 G#5:2", "F5:1 Db5:1 C5:1 Ab5:1", "G5:3 R:1"]
KAESU = ["C6:1 Bb5:0.25 Ab5:0.25 F5:0.5 Ab5:1 Eb5:1", "E5:1.5 Db5:0.5 Bb4:1 G4:1", "Ab5:1.5 G5:0.5 F5:0.5 Eb5:0.5 C5:1", "Db5:1 Eb5:0.5 Gb5:0.5 Bb5:2",
         "F5:1 Gb5:0.5 F5:0.5 Eb5:1 C5:1", "Db5:0.5 F5:0.5 Ab5:0.5 C6:0.5 G5:2", "Bb5:1.5 F5:0.5 Db5:1 Bb4:1", "Ab4:0.5 C5:0.5 Eb5:0.5 Bb5:0.5 Ab5:1 G5:1",
         "B5:1 G#5:0.5 F#5:0.5 D#5:1 B4:1", "C5:0.5 Db5:0.5 Eb5:0.5 G5:0.5 Bb5:1 C6:1", "Bb5:1.5 Ab5:0.5 E5:1 Db5:1", "Eb5:1 F5:1 Bb4:2"]
ATARA = ["C5:1.5 Bb4:0.5 C5:1 Eb5:1", "Ab5:2 G5:1 F5:1", "G5:2.5 R:1.5", "Db5:1.5 C5:0.5 Db5:1 F5:1", "Bb5:2 Ab5:1 F5:1", "G#5:2.5 R:1.5",
         "Ab4:1 C5:1 F5:1 Eb5:1", "G5:1.5 F5:0.5 Eb5:2", "C5:3 R:1", "F5:2 R:2", "Eb5:0.5 Eb5:0.5 Eb5:0.5 R:2.5", "Eb5:0.5 Eb5:0.5 Eb5:0.5 C6:2.5"]
for L_ in (YOMI, MADO, PAGE, KAESU, ATARA): chk(L_)
SCALE_UP = lambda m, ch: next(x for x in range(m + 1, m + 4) if x % 12 in SCL | {v % 12 for v in voice(ch, 60, 4)})
def orn(b, s, k):
    """ジャズのバラードの歌い方: 小節ごとに、あと乗り（16分遅れて入る）・上からの装飾音・ターン（回し）のどれかを入れる（ピアノの右手の指の表情）"""
    toks = [t.split(":") for t in s.split()]; toks = [[a, float(c)] for a, c in toks]; ch = S.chords[b]; kind = k % 3
    notes = [i for i, (a, c) in enumerate(toks) if a != "R"]
    if not notes: return s
    if kind == 0 and toks[0][0] != "R" and toks[notes[-1]][1] >= 0.75:                     # あと乗り
        toks[notes[-1]][1] -= 0.25; toks.insert(0, ["R", 0.25])
    elif kind == 1:                                                                          # 上の音から16分で落ちる
        i = next((i for i in notes if toks[i][1] >= 0.75), None)
        if i is not None:
            m = midi(toks[i][0]); toks[i][1] -= 0.25; toks.insert(i, [N(SCALE_UP(m, ch)), 0.25])
    else:                                                                                    # 長い音の途中で回す（上・元の音）
        i = next((i for i in notes if toks[i][1] >= 1.5), None)
        if i is not None:
            m = midi(toks[i][0]); L0 = toks[i][1]; toks[i][1] = 0.5
            toks[i + 1:i + 1] = [[N(SCALE_UP(m, ch)), 0.25], [toks[i][0], 0.25], [N(m - 1 if (m - 1) % 12 in SCL else m - 2), L0 - 1.0 if L0 - 1.0 > 0 else 0.5]] if L0 >= 2 else [[N(SCALE_UP(m, ch)), 0.25], [toks[i][0], L0 - 0.75]]
    out = " ".join(f"{a}:{c:g}" for a, c in toks); chk([out]); return out
ECHO_ON = {"窓の光", "読み返す", "新しい頁"}
def mel(b, s, k):
    o = orn(b, s, k); PRH.bar(b, o)
    if S.scene_of(b)[0] in ECHO_ON:                                                         # ピアノのこだま: 3/4拍遅れて、遠くで同じ旋律
        toks = [[a, float(c)] for a, c in (t.split(":") for t in o.split())]; out, t = ["R:0.75"], 0.75
        for a, c in toks:
            if t >= 4 - 1e-6: break
            c = min(c, 4 - t); out.append(f"{a}:{c:g}"); t += c
        PECHO.bar(b, " ".join(out))
UP = lambda s: " ".join(t if t.startswith("R") else N(midi(t.split(":")[0]) + 12) + ":" + t.split(":")[1] for t in s.split())

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "静かな閲覧室":                                                # ピアノひとり。左手は低い音と3度・7度だけ、間を長く
        mel(b, YOMI[i], b * 7 // 3); root_(b, "x---------------" if i % 2 == 0 else "x-------..x-----")
        shell(b, ("..x-------------", "x---------------", "......x---------")[i % 3], 53)
        if i >= 6: comp(b, "........x-------" if i % 2 == 0 else "....x-----------", 62)
    elif n == "左手のソロ":                                                # v4: 左手が歌う（もとはベースのソロ。1オクターブ上）。右手は小さな和音だけ
        BASS.bar(b, UP(BSOLO[i])); shell(b, "x---------------" if i % 2 == 0 else "......x---------", 55)
        if i >= 2 and i % 2 == 0: comp(b, "........x-------", 63)
        if i >= 4: dr(b, "light" if i < 7 else "swish", fill="drag" if last else None)
    elif n == "窓の光":                                                    # 3人がそろう。旋律は高い所から下りてくる
        mel(b, MADO[i], b * 7 // 3); comp(b, ("x-------..x-----", "..x-----x-------", "x-----x---------", "....x-------x---")[i % 4], 63); shell(b, "x---------------", 53)
        bass(b, *B2[i % 4]); dr(b, "swish" if i % 4 != 3 else "swish2", fill="drag" if last else None)
        if i == 6: comp(b, "x---------------", 66)                           # 窓の光が動く（Emaj7）: 和音をのばして高く
    elif n == "ページをめくる":                                            # 1拍早く食って入る。楽譜の速弾きが一瞬だけ（ページをはじく）
        mel(b, PAGE[i], b * 7 // 3); shell(b, "x-------..x-----", 53); bass(b, *B2[(i + 1) % 4])
        if i % 2 == 1: score_fig(b, i, only=(8, 16))
        else: comp(b, "x-------..x-----", 63)
        dr(b, "swish2", fill="toms" if last else None)
    elif n == "しおりの手紙":                                              # 旋律なし。楽譜の弾き方を全部（右手の速弾き＋左手の2つ組）。ライド
        score_fig(b, i); score_lh(b, i); bass(b, *B4[i % 4])
        dr(b, "ride" if i < 4 else "ride2", crash_="c" if i in (0, 4) else None, fill="drag" if i == 3 else None)
    elif n == "止まる":                                                    # 全員が止まる。手紙を読む（ピアノの和音がひとつ響くだけ）
        comp(b, "x---------------", 64); shell(b, "x---------------", 52); root_(b, "x---------------", 28)
        PRH.bar(b, "G#5:4"); BASS.bar(b, "E3:4")                  # v2: 1小節だけ −26 LUFS まで落ちたので、上の音・ベース・ライドの余韻を足して、止まっても響きは残す
    elif n == "読み返す":                                                  # 窓の光の旋律を別の和音で。ライドが伸びて広がる。曲でいちばん強い
        mel(b, KAESU[i], b * 7 // 3); comp(b, ("x-----x---x-----", "..x-----x---x---", "x-------x-x-----", "....x---x-----x-")[i % 4], 64); shell(b, "x---------------", 53)
        bass(b, *B4[i % 4]); dr(b, "ride2" if i < 10 else "ride", crash_="c" if i in (0, 8) else None, fill="toms" if i == 7 else "drag" if last else None)
        if i in (3, 9): score_fig(b, i + 1, only=(12, 16))                  # ページの音がまた少しだけ
    elif n == "新しい頁":                                                  # 3小節の句。だんだん人が減って、最後は時計の音（同じ音の連打）にもどる
        mel(b, ATARA[i], b * 7 // 3); shell(b, "x---------------", 53)
        if i < 9: comp(b, ("x-------..x-----", "x---------------", "....x-----------")[i % 3], 63)
        if i < 10: bass(b, *B2[i % 4]) if i < 8 else BASS.bar(b, f"{N(low_root(S.chords[b], 36))}:4")
        if i < 6: dr(b, "ride" if i < 3 else "swish")
        elif i < 9: dr(b, "light")
        if i >= 9: root_(b, "x---------------", 32)
        if last: comp(b, "........x-------", 66); BASS.bar(b, "R:2 Ab2:2")
    # ---- FX（場面の変わり目と、物語の所だけ）----
    if b == 0: FXB.add(b, 0, "vinyl", 4)                                                     # 最初の「じー」（針の音）
    if n == "静かな閲覧室" and last: FXB.add(b, 2, "rev", 2)
    if n == "左手のソロ" and last: FXB.add(b, 0, "riser", 4)
    if n == "窓の光" and i in (0, 6): FXB.add(b, 0, "kira", 1)                               # 窓の光（i=6 は光が動く Emaj7）
    if n == "窓の光" and last: FXB.add(b, 2, "rev", 2)
    if n == "ページをめくる" and last: FXB.add(b, 0, "riser", 4)
    if n == "しおりの手紙" and i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1)
    if n == "止まる": FXB.add(b, 0, "down", 4); FXB.add(b, 2, "rev", 2)                      # 手紙を読んで、手が止まる
    if n == "読み返す" and i in (0, 8): FXB.add(b, 0, "kira", 1)
    if n == "読み返す" and i == 0: FXB.add(b, 0, "impact", 2)
    if n == "読み返す" and last: FXB.add(b, 2, "rev", 2)
    if n == "新しい頁" and i == 9: FXB.add(b, 0, "kiradn", 2)
    if n == "新しい頁" and last: FXB.add(b, 2, "vinyl", 2)                                   # 最後にまた針の音（始まりにもどる）
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。ピアノとFXだけのジャズ・バラード（65・変イ長調・約4分30秒。v4 でベースとドラムを外した）。人間が作った楽譜（10:24。右手が2〜3音の和音を16分で細かく打つピアノ）を素材にした曲。"
          "町の図書館の閲覧室で、返された本に手紙がはさまっている。ピアノひとりの時計の音で始まり、同じ音にもどって終わる。形はくじ（種 1024）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"静かな閲覧室": 5.0, "左手のソロ": 3.0, "止まる": 2.5}, swing=0.28, feel="laidback", human=0.42)
