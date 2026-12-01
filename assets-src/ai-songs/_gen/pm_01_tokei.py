# PM 01「針のない時計塔」（仮）The Handless Clock Tower — 重音テト（クリア）のプログレッシブメタル。4分の4・150・ニ短調。176小節・約4分42秒。
# 2026-12-01 人間「ドリーム・シアターみたいなプログレメタルで、テトに歌わせて欲しい。特にドラムキーボードは超絶テクニックも入れて。
#   FX.シンセもバンバン入れて。テンポは150だが、リズムは複雑に。」
#   → 遊び心地（ジャンル）だけを参考にし、曲・リフ・旋律・歌詞・題名は全部オリジナル（CLAUDE.md 1-1）。
# 形: くじ（form_dice.py --skeleton 1501 285 150 --min-chorus 3 --not-start 静）。始まり＝いきなり全員でサビ。
#   終わりは「テンポを落とす」が出たが、スヌーズ・じゃがいもで使ったばかりなので「ユニゾンの走句から全員の一撃で切る」に人が直した。
#   リズムの取り方は「はねる16分」が出たがメタルに合わないので「前のめりの8分」に引き直した。
# 物語: 時計の針に追われる毎日（Aメロ・早口）。止まった時計塔に登り（B）、自分の鼓動で歯車を回す（サビ）。静かな部屋で、やっと息をする（静か）。
#   自分の足で走り出し（新1・ギターのソロ）、街の鐘を鳴らす（新2）。「わたしの時間は、わたしが決める」（A2）→ 朝の光の中で動き出す（B2）→ 一撃。
# 複雑なリズム（4拍子の上に重ねる）: 早口1・3のリフ＝7つ割り（16分 14 個で 1 周。2+2+3 の8分）／B＝5つ割り（16分 5 個ずつのアクセント）／
#   サビ2＝ダブルバス／キーボードのソロ＝6連の速弾き・スウィープ（和音を3オクターブ駆け上がる）・ギターとのユニゾン／ドラム＝3つ割りのハイハット（ポリリズム）・6連のタム回し。
# この曲だけのもの: 「時計の音」= 2小節に 7 回打つクロス（16分 14 個の周期）のリムショット。曲の最初から最後まで、時間がずれていく音としてときどき顔を出す。
# 歌詞: 曲名の言葉（はりのない・とけいとう）は歌わない。りゃ・きゃは使わない。「っ」「ー」は言葉どおり（2026-11-30 の歌い方）。
from vocalo_lib import *
from kp10_lib import put_bar, FxBus, low_root, voice, grid
import re as _re, os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("147", "tokei", "針のない時計塔（仮）", "The Handless Clock Tower", 150, 4, "D", "minor", "プログレッシブメタル（ボカロ）")
S.kit = "crocell-punch"; S.flags = "--bass finger --ref-tone glossy-jrock " + S.flags + " --space room --space-wet 0.08"
KA = Key("D", "minor")
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
CH = ["Dm9", "Bbmaj7#11", "Fmaj7", "C6", "Gm9", "Ebmaj7#11", "Bbmaj7", "A7sus4"]
CH2 = ["Bbmaj7", "A7b9", "Dm9", "Fmaj7", "Gm11", "Ebmaj7#11", "Cmaj9", "A7sus4"]
RIFF = ["Dm9", "Dm9", "Ebmaj7#11", "Dm9"]
AA = ["Dm9", "Cmaj9", "Bbmaj7#11", "Am7"]
BB = ["Gm9", "Am7", "Bbmaj7", "Cmaj9", "Dm9"]
QT = ["Fmaj9", "Am7", "Bbmaj7#11", "Fmaj9", "Gm9", "Dm9", "Ebmaj7#11", "A7sus4"]
NEW = ["Bbmaj7", "Cmaj9", "Am7", "Dm9", "Gm9", "Ebmaj7#11"]
scene("サビ0", 8, "chorus", CH)
scene("キーボードのソロ", 8, "solo", RIFF * 2)
scene("サビ別", 8, "chorus", CH2)
scene("早口1", 8, "verse", RIFF * 2)
scene("にせ1", 8, "pre", ["Gm9", "Am7", "Bbmaj7", "Cmaj9", "Dm9", "Dm9", "Ebmaj7#11", "A7sus4"])
scene("早口2", 4, "verse", ["Dm9", "Cmaj9", "Bbmaj7#11", "A7sus4"])
scene("A", 10, "verse", AA * 2 + ["Gm9", "A7sus4"])
scene("サビ1", 12, "chorus", CH + ["Gm9", "Ebmaj7#11", "Bbmaj7", "A7b9"])
scene("B", 16, "pre", BB * 3 + ["A7b9"])
scene("サビ2", 16, "chorus", CH * 2)
scene("サビ3", 8, "chorus", CH2)
scene("早口3", 10, "verse", RIFF * 2 + ["Ebmaj7#11", "A7b9"])
scene("静か", 16, "break", QT * 2)
scene("新1", 12, "verse", NEW * 2)
scene("にせ2", 8, "pre", ["Gm9", "Am7", "Bbmaj7", "Cmaj9", "Dm9", "Ebmaj7#11", "Ebmaj7#11", "A7sus4"])
scene("新2", 8, "verse", ["Bbmaj7", "Cmaj9", "Dm9", "Dm9", "Gm9", "A7b9", "Dm9", "A7sus4"])
scene("A2", 8, "verse", AA * 2)
scene("B2", 8, "outro", ["Gm9", "Am7", "Bbmaj7", "Cmaj9", "Ebmaj7#11", "Dm9", "A7b9", "Dm9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
SCL = {2, 4, 5, 7, 9, 10, 0}

# ================= 楽器 =================
V = Voice(S, vol=0.16, delay=0.2, bright=0.0, patch="kfbDreamLead", low=False)          # 歌なし版の旋律。歌の版ではパートごと外す
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DLY = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
BASS = S.track("ベース（指弾き・明るい）", "bass", volume=0.19, pan=0, duck=0.06, fx=[{"type": "eq", "low": 1, "mid": 2.5, "midHz": 1000, "high": 2}])
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k != "guitarTone"}, "guitarTone": "electro-rock", "sustain": 2.5, "release": 0.6}   # v2: 歪みのリフを消すと 6.88→7.56 だったので、ギターの音を 11 electro-rock に
GTL = S.track("歪みの左ギター（リフ）", "distGuitar", **GSP(0.13, -0.66))
GTR = S.track("歪みの右ギター（リフ）", "distGuitar", **GSP(0.125, 0.66))
LG = S.track("リードギター（ソロ・ユニゾン）", "leadGuitar", volume=0.2, mono=True, pan=0.12, reverb=0.16, guitarTone="warm-lead-a")
CLG = S.track("クリーンギター（分散和音）", "guitar", volume=0.13, pan=-0.3, reverb=0.25, amp="crystal", chorus=0)
KL = S.track("キーボードのリード（速弾き・6連・スウィープ）", "lead", patch="kfbHardcoreLead", volume=0.055, mono=True, pan=-0.12, reverb=0.18, fx=[LP(6500), DLY(0.75, 0.12, 0.2)])
KU = S.track("キーボードのユニゾン（リフをギターと）", "lead", patch="kfbSawStab", volume=0.04, mono=True, pan=0.2, reverb=0.12, fx=[LP(5200)])
PIA = [S.track(f"ピアノ{i + 1}", "piano", volume=0.05, pan=(-0.15, 0, 0.15, 0.08)[i], reverb=0.22, sustain=1.5, bright=-0.15) for i in range(4)]
PAD = [S.track(f"シンセのパッド{i + 1}", "pad", patch="kfbSupersawWide", volume=0.026, pan=(-0.45, 0.45, 0)[i], reverb=0.3, duck=0.35, fx=[LP(5200)]) for i in range(3)]
CLK = S.track("時計の音（7つ割りのクロス）", "keys", patch="kfbMusicBox", volume=0.05, mono=True, pan=0.3, reverb=0.25, fx=[LP(7000), DLY(0.5, 0.15, 0.25)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.05, 0.12, 0.35), FXT("効果音2（グリッチ・逆回し・低く落ちる）", 0.045, -0.12, 0.3)])
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
mel = lambda s: KA.mel(s, oct=4)                                                      # 1＝D4。歌は 5,（A3）〜 3'（F5）


def lr(b, lo=26): return low_root(S.chords[b], lo)                                     # ドロップ D（D1〜）
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def seq(tr, b, notes, step):
    out = [f"{nm(m)}:{step:g}" if m is not None else f"R:{step:g}" for m in notes]; t = step * len(notes)
    if 4 - t > 1e-6: out.append(f"R:{4 - t:g}")
    tr.bar(b, " ".join(out))

# ================= 歌 =================
BAD = []
def put(name, bars_s, segs):
    b0 = S.sc(name)[0]; lines = [x.strip() for x in bars_s.split("|")]; bars = list(range(b0, b0 + len(lines)))
    assert len(lines) <= len(S.sc(name)), (name, len(lines), len(S.sc(name)))
    for x in lines: assert abs(sum(float(y.split(":")[1]) for y in x.split()) - 4) < 1e-6, (name, x)
    nn = sum(1 for x in " ".join(lines).split() if not x.startswith("R")); mm = sum(mora(t) for t in segs)
    if nn != mm: BAD.append((name, nn, mm, [mora(t) for t in segs]))
    ml = [x if x == "R:4" else mel(x) for x in lines]
    for b, m in zip(bars, ml):
        if m != "R:4": V.bar(b, m)
    LY.flow(bars, ml, "/".join(segs), name)

CHORUS_LY = ["まわれまわれ", "とまったじかん", "わたしのこどうで", "よあけをきざめ"]
put("サビ0", "5,:0.5 3:1 2:0.5 1:1 R:1 | 6,:0.5 4:1.5 R:2 | 7,:0.5 5:1 4:0.5 3:1 R:1 | 2:1 1:1 R:2 | 5,:0.5 4:1 3:0.5 4:0.5 5:0.5 R:1 | 6:1 5:0.5 3:0.5 R:2 | 1:0.5 1':1 7:0.5 6:0.5 5:0.5 R:1 | 4:1 5:1 R:2",
    CHORUS_LY)                                                                          # 低い音から6度以上跳ぶ
put("サビ別", "R:2 5:0.5 6:0.5 5:0.5 4:0.5 | 3:1 1:1 R:2 | R:2 4:0.5 5:0.5 6:0.5 5:0.5 | 4:0.5 3:0.5 2:1 R:2 | R:2 6:0.5 7:0.5 1':0.5 7:0.5 | 6:0.5 5:0.5 4:0.5 5:0.5 R:2 | R:2 1':0.5 7:0.5 6:0.5 5:0.5 | 5:1 4:1 R:2",
    ["ほそいせんで", "ぬりつぶされた", "まいにちのかたち", "もういらない"])                    # 小節のまん中から入る
put("早口1", "1:0.5 1:0.5 1:0.5 3:0.5 2:0.5 1:0.5 R:1 | 3:0.5 3:0.5 4:0.5 3:0.5 2:0.5 1:0.5 R:1 | 5:0.25 5:0.25 5:0.5 R:0.5 4:0.5 3:0.5 b2:0.5 R:1 | 1:0.5 2:0.5 3:0.5 R:0.5 3:0.5 2:0.5 1:0.5 R:0.5 | "
    "6:0.25 6:0.25 6:0.5 5:0.5 4:0.5 3:1 R:1 | 4:0.5 4:0.5 3:0.5 2:0.5 1:0.5 2:0.5 R:1 | 5:0.5 5:0.5 6:0.5 5:0.5 4:0.5 3:1 R:0.5 | 2:0.5 3:0.5 4:0.5 5:0.5 6:0.5 5:0.5 R:1",
    ["かちかちかち", "せなかをおす", "はやくはやく", "とけいのこえ", "いきつぐまも", "ないままでも", "あしはとまる", "それでいいの"])   # 1小節の短い句をたたみかける
put("早口2", "1:0.5 1:0.5 2:0.5 3:0.5 4:0.5 3:0.5 R:1 | 2:0.5 1:1 R:2.5 | 3:0.5 3:0.5 4:0.5 5:0.5 6:0.5 5:0.5 R:1 | 4:0.5 5:1.5 R:2",
    ["ほこりのかいだん", "ひとつずつのぼる"])                                               # 2小節の句
put("A", "1:0.5 1:0.5 2:0.5 3:0.5 5:0.5 4:0.5 3:0.5 R:0.5 | R:0.5 3:0.5 2:0.5 3:0.5 5:0.5 3:0.5 2:0.5 R:0.5 | 4:0.5 4:0.5 3:0.5 4:0.5 6:1 5:0.5 R:0.5 | R:0.5 5:0.5 5:0.5 4:0.5 3:0.5 1:0.5 2:0.5 R:0.5 | "
    "3:0.5 3:0.5 4:0.5 5:0.5 1':0.5 7:0.5 6:0.5 R:0.5 | 5:0.5 4:0.5 3:0.5 2:0.5 3:0.5 5:0.5 R:1 | R:0.5 6:0.5 1':0.5 2':0.5 3':0.5 2':0.5 1':0.5 R:0.5 | 1':0.5 7:0.5 5:1 R:0.5 4:0.5 3:0.5 R:0.5 | "
    "4:0.5 4:0.5 6:0.5 5:0.5 4:0.5 2:0.5 R:1 | R:0.5 1:0.5 2:0.5 4:0.5 5:0.5 4:0.5 2:0.5 R:0.5",
    ["めざましのおと", "にげるように", "かけだすあさ", "ゆびのさきで", "かぞえるよてい", "すきまもない", "そらをみたの", "いつだったっけ", "わすれたまま", "いきてきたの"])
put("サビ1", "R:1 5:0.5 5:0.5 6:0.5 5:0.5 3:1 | 2:4 | R:1 4:0.5 4:0.5 5:0.5 4:0.5 2:1 | 1:4 | R:1 6:0.5 6:0.5 7:0.5 1':0.5 7:0.5 6:0.5 | 5:1 6:3 | R:1 1':0.5 2':0.5 3':0.5 2':0.5 1':1 | 7:1 5:3 | "
    "R:1 5:0.5 6:0.5 7:0.5 1':0.5 2':0.5 1':0.5 | 7:0.5 6:0.5 5:0.5 4:2.5 | R:1 3':0.5 2':0.5 1':0.5 7:0.5 6:1 | 6:1 5:3",
    CHORUS_LY + ["だれのはやさでもない", "わたしのいまを"])                                   # 休みから入って最後をのばす
put("B", "4:0.5 4:0.5 5:0.5 6:0.5 R:2 | 5:0.75 3:0.75 1:0.5 R:2 | 4:0.5 6:0.5 1':0.75 7:0.75 6:0.5 R:1 | 5:0.75 3:1.25 R:2 | 1:1 R:3 | "
    "6:0.5 6:0.5 7:0.5 1':0.5 R:2 | 2':0.75 1':0.75 5:0.5 R:2 | 6:0.5 1':0.5 2':0.75 1':0.75 6:0.5 R:1 | 5:0.75 4:1.25 R:2 | R:4 | "
    "1':0.5 1':0.5 2':0.5 3':0.5 R:2 | 2':0.75 1':0.75 7:0.5 R:2 | 6:0.5 1':0.5 2':0.75 3':0.75 2':0.5 R:1 | 1':0.75 7:1.25 R:2 | R:4 | R:4",
    ["かぜのおとだけがひびくてっぺんで", "おおきなはぐるまがねむっている", "そっとてをのばしてゆびでおした"])   # 5小節の句（5つ割り）
put("サビ2", "3':1 2':0.5 1':0.5 7:1 6:1 | 5:2 R:2 | 2':1 1':0.5 7:0.5 6:1 5:1 | 4:2 R:2 | 3':0.5 3':0.5 2':0.5 1':0.5 7:1 6:1 | 5:1 4:1 R:2 | 1':0.5 2':0.5 1':0.5 7:0.5 6:1 5:1 | 5:2 R:2 | "
    "3':0.5 2':0.5 1':0.5 7:0.5 6:0.5 5:0.5 6:1 | 5:1 4:1 R:2 | 1':1 7:0.5 6:0.5 5:1 4:1 | 3:0.5 2:0.5 3:1 R:2 | 2':0.5 1':0.5 7:0.5 6:0.5 5:1 4:1 | 5:1 6:1 R:2 | 3':1 2':0.5 1':0.5 7:1 6:1 | 5:1 4:0.5 5:2.5",
    CHORUS_LY + ["ほそいせんをこえて", "ちいさなひかりが", "まちをてらしだす", "わたしのはやさで"])   # 高い音から下りてくる
put("サビ3", "R:3 5:1 | 6:0.5 7:0.5 1':0.5 2':0.5 1':0.5 6:0.5 R:1 | R:3 4:1 | 5:0.5 6:0.5 5:0.5 4:0.5 3:1 R:1 | R:3 6:1 | 7:0.5 1':0.5 2':0.5 3':0.5 2':0.5 1':0.5 7:1 | R:3 5:1 | 4:0.5 3:0.5 2:1 1:1 R:1",
    ["とおくのそらが", "あかくそまる", "きのうのわたしに", "さよならを"])                       # 1拍早く食って入る
put("早口3", "1:0.5 1:0.5 3:0.5 1:0.5 4:0.5 3:0.5 1:0.5 R:0.5 | 3:0.5 3:0.5 5:0.5 3:0.5 6:0.5 5:0.5 3:0.5 R:0.5 | 5:0.5 5:0.5 4:0.5 3:0.5 b2:0.5 3:0.5 4:0.5 R:0.5 | 1:0.5 1:0.5 3:0.5 5:0.5 1':0.5 7:0.5 R:1 | "
    "6:0.5 5:0.5 4:0.5 5:0.5 6:0.5 1':0.5 R:1 | 5:0.5 4:0.5 3:0.5 4:0.5 5:0.5 3:0.5 R:1 | R:0.5 6:0.5 5:0.5 4:0.5 3:0.5 b2:1 R:0.5 | 1':0.5 1':0.5 7:0.5 6:0.5 5:0.5 6:0.5 R:1 | 6:0.5 6:0.5 5:0.5 4:0.5 3:0.5 4:0.5 R:1 | 5:1 6:1 5:1 R:1",
    ["ぜんまいまいて", "はぐるまかんで", "ちょうしんたおし", "びょうしんけって", "こえをあげて", "かねをならす", "まちじゅうに", "ひびけひびけ", "いまだいまだ", "いまだ"])
put("静か", "R:1 1:0.5 2:0.5 3:1 2:1 | 1:0.5 5,:3.5 | R:1 3:0.5 4:0.5 5:0.5 4:0.5 3:1 | 2:1 3:3 | R:1 4:0.5 5:0.5 6:1 5:1 | 4:1 3:3 | R:1 6:0.5 5:0.5 4:0.5 5:0.5 6:1 | 5:1 4:3 | "
    "R:1 5:0.5 6:0.5 1':0.5 7:0.5 6:1 | 5:1 3:3 | R:1 6:0.5 7:0.5 1':0.5 2':0.5 1':1 | 7:1 1':3 | R:1 2':0.5 1':0.5 7:1 6:1 | 5:1 4:3 | R:1 3:0.5 4:0.5 5:1 6:1 | 4:1 5:3",
    ["ねじのとまった", "しずかなへやで", "わたしはやっと", "いきをしている", "まどのそとでは", "ゆきがおちてく", "ゆっくりでいい", "それがわたし"])   # 休みから入って最後をのばす
put("新1", "R:3 4:1 | 5:0.5 6:0.5 5:0.5 4:0.5 3:1 R:1 | R:3 1:1 | 5:0.5 6:0.5 1':0.5 7:0.5 6:0.5 5:0.5 R:1 | R:3 4:1 | 5:0.5 6:0.5 5:0.5 4:2.5",
    ["はしりだすの", "じぶんのあしで", "かぜをきって"])                                       # 1拍早く食って入る（後半6小節はギターのソロ）
put("新2", "5:0.5 5:0.5 5:0.5 3':1.5 R:1 | 2':1 1':1 R:2 | 1:0.5 1:0.5 1:0.5 1':1.5 R:1 | 7:0.5 6:0.5 5:1 R:2 | 4:0.5 4:0.5 4:0.5 2':1.5 R:1 | 6:1 5:0.5 3:0.5 R:2 | 3:0.5 3:0.5 3:0.5 1':1.5 R:1 | 1':1 2':1 5:1 R:1",
    ["ならせならせ", "まちのまんなか", "ねむるひとびと", "めをさますまで"])                     # 同じ音を連打してから跳ぶ
put("A2", "R:1 5,:0.5 1:0.5 3:1 5:1 | 6:2 5:2 | 4:4 | 3:2 R:2 | R:1 1:0.5 3:0.5 5:1 1':1 | 7:2 R:2 | 6:4 | 5:2 R:2",
    ["わたしのじかんは", "わたしがきめる"])                                                   # 4小節のばす長い句
put("B2", "4:0.5 5:0.5 6:0.5 R:0.5 6:0.5 7:0.5 1':1 | 2':1 1':1 7:2 | R:4 | 1':0.5 2':0.5 3':0.5 R:0.5 3':0.5 2':0.5 1':1 | 7:1 6:1 5:2 | R:4 | R:2 5:0.5 6:0.5 5:1",
    ["とけいがうごきだす", "あさのひかりのなか", "いまだ"])                                     # 3小節の句（3＋3＋2）。最後の小節は全員のユニゾンから一撃
assert not BAD, BAD

# ================= ドラム =================
NOH = NO
def drive(b, i, crash_=False, dbl=False, open_=False):                               # 前のめりの8分（主）。dbl＝ダブルバス（16分）
    k = "xxxxxxxxxxxxxxxx" if dbl else ("x.....x.x.....x." if i % 2 == 0 else "x.....x...x.x...")
    s = "....X.......X..." if i % 4 != 3 else "....X.......X.oX"
    h = "x.x.x.x.x.x.x.x." if not open_ else "x.O.x.O.x.O.x.O."
    put_bar(D, b, {"k": k, "s": s, "h": h, "t": NO, "c": ("c" if crash_ else ".") + "." * 15})
def poly7(b, crash_=False):                                                            # 7つ割り（16分 14 個の周期）: アクセントを 0・4・8 に。小節をまたいでずれていく
    k = "".join("x" if ((b * 16 + i) % 14) in (0, 8) else "." for i in range(16))
    s = "".join("X" if ((b * 16 + i) % 14) == 4 else ("o" if ((b * 16 + i) % 14) in (10, 12) else ".") for i in range(16))
    h = "".join("x" if i % 2 == 0 else "." for i in range(16))
    put_bar(D, b, {"k": k, "s": s, "h": h, "t": NO, "c": ("c" if crash_ else ".") + "." * 15})
def poly5(b, crash_=False):                                                            # 5つ割り: 16分 5 個ずつのアクセント（キック）と、2・4拍のスネア
    k = "".join("x" if ((b * 16 + i) % 5) == 0 else "." for i in range(16))
    put_bar(D, b, {"k": k, "s": "....X.......X...", "h": "x.x.x.x.x.x.x.x.", "t": NO, "c": ("c" if crash_ else ".") + "." * 15})
def hat3(b, half=True):                                                                # 3つ割りのハイハット（ポリリズム）＋ハーフのキックとスネア
    h = "".join("x" if ((b * 16 + i) % 3) == 0 else "." for i in range(16))
    put_bar(D, b, {"k": "x.........x.....", "s": "........X......." if half else "....X.......X...", "h": h, "t": NO, "c": NO})
def ride_half(b, crash_=False):                                                        # 静かな場面: ライドとハーフ
    put_bar(D, b, {"k": "x.........x.....", "s": "........x.......", "h": NO, "t": NO, "c": ("c" if crash_ else "r") + "...r...r...r..."})
def fill6(b, beats=2):                                                                 # 6連のタム回し（最後の beats 拍）
    n = int(beats * 6); seqt = ["C4", "C4", "A3", "A3", "F3", "D3"] * 4
    D.S[b] = D.S[b][:16 - beats * 4] + "." * (beats * 4); D.H[b] = D.H[b][:16 - beats * 4] + "." * (beats * 4); D.K[b] = D.K[b][:16 - beats * 4] + "x" + "." * (beats * 4 - 1)
    D.tom(b, f"R:{4 - beats:g} " + " ".join(f"{seqt[j]}:{1 / 6:.4f}" + ("!" if j % 6 == 0 else "") for j in range(n)))
def fill_snare16(b):                                                                   # スネアの16分の連打（最後の2拍）
    D.S[b] = D.S[b][:8] + "oxoxxXXX"; D.H[b] = D.H[b][:8] + "........"

# ================= 弦と鍵盤 =================
def riff7(b, tr=(GTL, GTR), octave=0, keys=False):                                     # 7つ割りのリフ（16分 14 個の周期・ニ短調＋♭2）
    cell = [0, 0, None, 3, 0, None, 5, None, 0, 6, 5, 3, None, 1]
    r = 26 + octave                                                                    # D1（ドロップ D）
    notes = [None if cell[(b * 16 + i) % 14] is None else r + cell[(b * 16 + i) % 14] for i in range(16)]
    for t in tr: seq(t, b, notes, 0.25)
    if keys: seq(KU, b, [None if m is None else m + 36 for m in notes], 0.25)
    BASS.bar(b, " ".join(f"{nm(m + 12)}:0.25" if m is not None else "R:0.25" for m in notes))
def power8(b, pat="x.x.x.x.x.x.x.x.", both=True):                                     # 歪みギターの8分（根音。distGuitar がパワーコードにする）
    r = lr(b, 26); out = grid(pat, lambda i: r)
    GTL.bar(b, out)
    if both: GTR.bar(b, out)
def bass8(b, pat="x.x.x.x.x.x.x.x."): BASS.bar(b, grid(pat, lambda i: lr(b, 38) + (7 if i in (6, 14) else 0)))
def piano(b, pat="x-------x-------", c=64): chord_tracks_(PIA, b, pat, c, 4)
def pad(b, c=66): chord_tracks_(PAD, b, "x---------------", c, 3)
def chord_tracks_(tracks, b, pat, center, n):
    v = sorted(voice(S.chords[b], center, n))
    for j in range(n): tracks[j].bar(b, grid(pat, lambda i, j=j: v[j]))
def cl_arp(b):                                                                          # クリーンギターの分散和音（16分。上がって下りる）
    ts = tones(b, 52, 76); path = ts + ts[-2:0:-1]; seq(CLG, b, [path[k % len(path)] for k in range(16)], 0.25)
def sextuplet_run(b, up=True, lo=62, hi=86):                                            # 6連の速弾き（音階を 1 拍に 6 音）
    sc = [m for m in range(lo, hi + 1) if m % 12 in SCL]; sc = sc if up else sc[::-1]; n = 24
    KL.bar(b, " ".join(f"{nm(sc[(k % len(sc))])}:{1 / 6:.4f}" for k in range(n)))
def sweep(b, tr=KL):                                                                    # スウィープ: 和音の音を3オクターブ駆け上がって下りる（16分）
    ts = tones(b, 55, 86); path = ts[:8] + ts[8:0:-1][:8]; seq(tr, b, path[:16], 0.25)
def kb_melody(b, s): KL.bar(b, mel(s))
def clock(b, k):                                                                        # 時計の音: 16分 14 個の周期で 2 回（0・7）に打つ。ずれていく時間
    notes = ["A5" if ((b * 16 + i) % 14) == 0 else "E5" if ((b * 16 + i) % 14) == 7 else None for i in range(16)]
    out = [f"{n_}:0.25" if n_ else "R:0.25" for n_ in notes]; CLK.bar(b, " ".join(out))
KSOLO = ["1':0.25 2':0.25 3':0.25 5':0.25 4':0.5 3':0.5 2':0.25 1':0.25 7:0.25 6:0.25 5:1", "6:0.25 7:0.25 1':0.25 2':0.25 3':0.25 2':0.25 1':0.25 7:0.25 1':1 R:1",
         "5':0.25 4':0.25 3':0.25 2':0.25 3':0.25 2':0.25 1':0.25 7:0.25 6:0.5 b2':0.5 1':1", "3':0.5 2':0.25 1':0.25 7:0.5 6:0.5 5:2"]
GSOLO = ["1:0.25 3:0.25 5:0.25 1':0.25 3':0.5 2':0.25 1':0.25 7:0.5 6:0.5 5:1", "4:0.25 6:0.25 1':0.25 3':0.25 2':0.5 1':0.5 7:1 6:1",
         "5:0.25 6:0.25 7:0.25 1':0.25 2':0.25 3':0.25 2':0.25 1':0.25 7:0.5 5:0.5 6:1", "b2':0.5 1':0.5 7:0.5 6:0.5 5:0.25 4:0.25 3:0.25 2:0.25 1:1",
         "1':1.5 7:0.5 6:0.5 5:0.5 4:1", "5:0.25 1':0.25 3':0.25 5':0.25 3':0.25 1':0.25 5:0.25 3:0.25 2:2"]

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "サビ0":                                                                     # いきなり全員でサビ
        drive(b, i, crash_=i in (0, 4)); power8(b); bass8(b); pad(b); piano(b, "x--x--x---x-----", 66)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if i % 4 == 3: fill6(b, 1)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "キーボードのソロ":                                                         # キーボードのソロ: 6連の速弾き・スウィープ・ギターとのユニゾン
        poly7(b, crash_=i == 0); riff7(b, keys=i >= 4)
        if i in (0, 2): sextuplet_run(b, up=i == 0)
        elif i in (1, 3): sweep(b)
        else: kb_melody(b, KSOLO[i % 4])
        if i == 4: FXB.add(b, 0, "kira", 1)
        if last: fill6(b, 2); FXB.add(b, 2, "riser", 2)
    elif n == "サビ別":
        drive(b, i, crash_=i in (0, 4), open_=True); power8(b, "x.x.x.x.x..x.x.x"); bass8(b); pad(b); piano(b, "....x-------x---", 66)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: fill_snare16(b)
    elif n in ("早口1", "早口3"):                                                         # 早口: 7つ割りのリフと時計の音。早口3はドラムのフィルと掛け合う
        poly7(b, crash_=i == 0); riff7(b, keys=n == "早口3" and i % 2 == 1); clock(b, i)
        if n == "早口3" and i % 2 == 1 and i < 8: fill6(b, 1)
        if n == "早口3" and i >= 8: drive(b, i, crash_=i == 8, dbl=True); power8(b); bass8(b)
        if i == 0: FXB.add(b, 0, "glitch", 1)
        if last: FXB.add(b, 2, "riser" if n == "早口1" else "rev", 2)
    elif n in ("にせ1", "にせ2"):                                                        # にせの立ち上げ: 上がっていって、静けさへ落とす
        if i < 6: drive(b, i, dbl=i >= 4); power8(b, "x.x.x.x.x.x.x.x." if i < 4 else "xxxxxxxxxxxxxxxx"); bass8(b); (i >= 2) and sweep(b, KL)
        if i == 0: FXB.add(b, 0, "riser", 4)
        if i == 5: fill6(b, 2)
        if i >= 6: pad(b, 62); piano(b, "x---------------", 62); FXB.add(b, 0, "down" if i == 6 else "glitch", 4 if i == 6 else 1)
        if i == 6: crash(D, b, "C2", 4)
    elif n == "早口2":
        hat3(b); bass8(b, "x.......x...x..."); cl_arp(b)
        if last: FXB.add(b, 2, "riser", 2); fill_snare16(b)
    elif n == "A":                                                                         # Aメロ: 時計に追われる。2ステップのようなキックと、3つ割りのハイハット
        hat3(b, half=False); power8(b, "x..x..x.x..x..x." if i % 2 == 0 else "x..x..x...x.x...", both=i >= 4); bass8(b, "x..x..x.x..x..x."); piano(b, "x---------------", 64)
        if i % 4 == 0: clock(b, i)
        if last: fill6(b, 2); FXB.add(b, 2, "riser", 2)
    elif n in ("サビ1", "サビ2", "サビ3"):                                                # サビ: 全員。サビ2はダブルバス
        dbl = n == "サビ2" and i % 8 < 6
        drive(b, i, crash_=i % 4 == 0, dbl=dbl, open_=n != "サビ1"); power8(b); bass8(b); pad(b); piano(b, "x--x--x---x-----", 66)
        if i % 2 == 1 and n != "サビ1": sweep(b, KL) if i % 4 == 1 else None
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0.5, "kira", 1)
        if i % 8 == 7: fill6(b, 2 if n == "サビ2" else 1)
        if last and n == "サビ3": FXB.add(b, 2, "glitch", 1)
    elif n == "B":                                                                         # B: 5つ割り（時計塔を登る）。最後の小節は全員で止める
        if i < 15: poly5(b, crash_=i in (0, 5, 10)); power8(b, "".join("x" if ((b * 16 + j) % 5) == 0 else "." for j in range(16))); bass8(b, "".join("x" if ((b * 16 + j) % 5) == 0 else "." for j in range(16))); pad(b, 64)
        if i in (4, 9): sweep(b, KL)
        if i == 14: FXB.add(b, 0, "riser", 4)
        if last: put_bar(D, b, {"k": "x.x.x.....xx..x.", "s": "X.X.X.....XX..X.", "h": NO, "t": NO, "c": "c........c......"}); power8(b, "x.x.x.....xx..x.")
    elif n == "静か":                                                                      # 静か: ピアノとクリーンギター、ライドとハーフ
        piano(b, "x-------x-------" if i % 2 == 0 else "x---------------", 62); cl_arp(b); pad(b, 62)
        if i >= 8: ride_half(b, crash_=i == 8); BASS.bar(b, f"{nm(lr(b, 38))}:4")
        if i in (0, 8): FXB.add(b, 0, "kira", 1)
        if last: FXB.add(b, 0, "riser", 4); fill_snare16(b)
    elif n == "新1":                                                                       # 新1: 走り出す。後半6小節はリードギターのソロ（キーボードとハモる所も）
        drive(b, i, crash_=i in (0, 6), open_=i >= 6); power8(b); bass8(b); pad(b, 64)
        if i >= 6:
            LG.bar(b, mel(GSOLO[i - 6]))
            if i in (9, 10): KL.bar(b, mel(" ".join(t if t.startswith("R") else t for t in GSOLO[i - 6].split())))   # ユニゾン
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: fill6(b, 2)
    elif n == "新2":                                                                       # 新2: 鐘を鳴らす（ピアノの高い和音と、時計の音）
        drive(b, i, crash_=i in (0, 4), open_=True); power8(b); bass8(b); piano(b, "x--x--x-x--x--x-", 72); clock(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: fill6(b, 1)
    elif n == "A2":                                                                        # A2: 4小節のばす長い句。3つ割りのハイハットとピアノ
        hat3(b, half=True); bass8(b, "x-------x-------"); piano(b, "x-------x-------", 66); pad(b, 64)
        if i == 4: FXB.add(b, 0, "kira", 1)
        if last: fill6(b, 2); FXB.add(b, 2, "riser", 2)
    elif n == "B2":                                                                        # B2: 最後。ダブルバスで登って、最後の小節は全員のユニゾンの走句から一撃で切る
        if not last:
            drive(b, i, crash_=i in (0, 3, 6), dbl=i >= 3, open_=True); power8(b); bass8(b); pad(b); sweep(b, KL) if i in (2, 5) else None
        else:
            run = "2:0.25 3:0.25 4:0.25 5:0.25 6:0.25 7:0.25 1':0.25 2':0.25 3':0.25 2':0.25 1':0.25 7:0.25 1':0.5 R:1.5"
            for tr in (LG, KL): tr.bar(b, mel(run))
            GTL.bar(b, "D2:0.25 E2:0.25 F2:0.25 G2:0.25 A2:0.25 Bb2:0.25 C3:0.25 D3:0.25 E3:0.25 D3:0.25 C3:0.25 Bb2:0.25 D2:0.5 R:1.5")
            GTR.bar(b, "D2:0.25 E2:0.25 F2:0.25 G2:0.25 A2:0.25 Bb2:0.25 C3:0.25 D3:0.25 E3:0.25 D3:0.25 C3:0.25 Bb2:0.25 D2:0.5 R:1.5")
            BASS.bar(b, "D2:0.25 E2:0.25 F2:0.25 G2:0.25 A2:0.25 Bb2:0.25 C3:0.25 D3:0.25 E3:0.25 D3:0.25 C3:0.25 Bb2:0.25 D2:0.5 R:1.5")
            put_bar(D, b, {"k": "xxxxxxxxxxxxx...", "s": "o.o.o.o.XXXXX...", "h": NO, "t": NO, "c": "............c..."})
            FXB.add(b, 3, "impact", 1); chord_tracks_(PIA, b, "............x---", 62, 4)
FXB.write()
S.fade_out = 0
S.desc = ("仮: 重音テト（クリア）のプログレッシブメタル（150・ニ短調・約4分42秒）。止まった時計塔に登って、自分の鼓動で時間を動かす物語。"
          "4拍子の上の7つ割り・5つ割り・3つ割り、ダブルバス、6連のタム回し、キーボードの6連の速弾きとスウィープ、ギターとのユニゾン、時計の音。いきなりサビで始まり、ユニゾンの走句から一撃で終わる。形はくじ（種 1501）")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import *
path = sys.argv[1]
if VOCAL:
    backing(path, 0.9)
    remark(path, S, std_mark(("chorus",)))
    vocal_polish(path, S, {"intro": 8, "verse": 8, "pre": 12, "chorus": 16, "bridge": 6, "outro": 10, "break": 6, "drop": 8, "solo": 8}, scoop=0.05, slash=0.2, vib_min_beats=1.5, vib_start=0.45, auto=0.6, breaths=0.0)
    voice_by_scene(path, S, {}, default="clear")
    sing_ends(path, S, human=0.3)
js = load(path); drum_center(js)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbDreamLead")]
save(path, js)
