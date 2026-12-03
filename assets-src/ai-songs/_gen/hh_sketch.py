# HH スケッチ（30秒 × 10案・仮）— Kawaii future bass × ヒップホップ。120・シャッフル・転調・鍵盤の早弾き。インスト（声なし）。
# 2026-12-03 人間「kawaiifutureベースでヒップホップ。テンポ120、シャッフルビートを入れて、転調も入れましょう。キーボードの早弾きも欲しいかな」
#   → HH01（ねこのサイファー）→「一から作り直しましょう。あと、ドラムの音が少しだけ大きいかな」→「10パターン作って欲しいかも」→「30秒のスケッチ10案」
# 10案は、物語・形（場面の並び）・シャッフルの量・ドラムの型・転調のしかた（幅も向きも）・早弾きの弾き方・主役の音色を全部変える。
# ドラムは HH01 より約1.5dB 下げる（キック 0.72・スネア 0.8・ハイハット 0.72）。
# 使い方: python3 hh_sketch.py <番号 1〜10> <出力.json>
import sys, random
from cc4_lib import *
VOCAL = False
K = int(sys.argv.pop(1))
MAJ, MIN = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 10]
TONIC = {"C": 60, "Db": 61, "D": 62, "Eb": 63, "E": 64, "F": 65, "F#": 66, "G": 67, "Ab": 68, "A": 69, "Bb": 70, "B": 71}
def scl(key): m = key.endswith("m"); t = TONIC[key[:-1] if m else key] % 12; return {(t + x) % 12 for x in (MIN if m else MAJ)}

# ---------------- 10案 ----------------
# sec: (名前, 小節, 役, 和音, 調)。役: intro / verse / runs / break / drop / outro
SK = {
 1: dict(slug="camera", title="インスタントカメラの3枚", en="Three Instant Photos", genre="写真を撮る → ふる → 浮かび上がる。E♭ → G♭（3半音上・いきなり）",
         sec=[("ジーッ", 1, "intro", ["Abmaj9"], "Eb"), ("朝の駅", 4, "verse", ["Abmaj9", "Gm7", "Cm9", "Bb7sus4"], "Eb"),
              ("ふる", 2, "runs", ["Bbm7", "C#7sus4"], "Eb"), ("浮かぶ", 8, "drop", ["Bmaj9", "A#m7", "D#m9", "C#7sus4"], "F#")],
         sw=(0.5, 0.45), groove=dict(verse="boom", runs="stop", drop="half"), runs=("tremolo", "gospel"),
         lead="kfbToyPiano", ans="kfbFmBellPluck", ch="kfbPowanChord", ch0="kfbMellowChord", comp="surgeKeysFmEPiano135", keys="surgeKeysDxEp", bass=("boom", "808"),
         A=[("..x..x.x..x.x...", "0 2 4 2 1 0"), ("..x..x.x..x.x-..", "1 3 4 3 1 2"), ("x--x..x...x..x..", "4 3 1 2 0"), ("x.x.x...x-------", "2 1 0 -1")],
         B=[("x--x..x-..x.x---", "4 3 2 0 1 2"), ("..x.x.x---..x---", "1 2 3 1"), ("x--x..x-..x.x---", "5 4 3 2 3 4"), ("x-x-x-----------", "3 2 1"),
            ("x--x..x-..x.x---", "4 3 2 0 1 2"), ("..x.x.x---..x---", "1 2 3 1"), ("x.x.x.xx..x-x---", "4 5 6 5 4 3 2"), ("x---x---x-------", "2 3 4")],
         chpat=("x-------x-------", "x-------x--x----")),
 2: dict(slug="nightbus", title="夜行バスの最後尾", en="Back Seat of the Night Bus", genre="うしろに遅れるけだるいノリ（シャッフル強め）。D♭ → E♭（ii-V で2半音上）",
         sec=[("窓の外", 4, "verse", ["Gbmaj9", "Fm7", "Ebm9", "Ab7sus4"], "Db"), ("トンネル", 1, "runs", ["Bb7sus4"], "Eb"),
              ("夜明け前", 8, "drop", ["Abmaj9", "Gm7", "Fm9", "Bb7sus4", "Abmaj9", "Gm7", "Cm9", "Bb6"], "Eb"), ("停車", 2, "outro", ["Abmaj9", "Ebmaj9"], "Eb")],
         sw=(0.7, 0.9), groove=dict(verse="laid", runs=None, drop="laid2", outro="soft"), runs=("gospel",),
         lead="kfbOdinGlassybell", ans="kfbDxBell", ch="kfbScoopChord", comp="surgeKeysFmEPiano135", keys="surgeKeysFmEPiano135", bass=("boom", "boom"),
         A=[("....x--x..x-----", "2 1 0"), ("..x..x--x-------", "1 0 -1"), ("....x--x..x.x---", "3 2 1 0"), ("x-------........", "-1")],
         B=[("x-------..x--x--", "0 1 2"), ("x-----x---x-----", "3 2 3"), ("x-------..x--x--", "2 3 4"), ("x---------------", "5"),
            ("x-------..x--x--", "0 1 2"), ("x-----x---x-----", "3 2 3"), ("..x--x--x-------", "4 5 6"), ("x-------x-------", "7 5")],
         chpat=("x-------x-------", "x-----x-----x---")),
 3: dict(slug="dance-club", title="ひみつのダンス部", en="The Secret Dance Club", genre="8カウントの手びょうし → 先生が来てテープが止まる → 半音上でごまかし踊り（F → F#）",
         sec=[("8カウント", 2, "intro", ["Bbmaj7", "C7sus4"], "F"), ("練習", 4, "verse", ["Bbmaj7", "Am7", "Dm9", "C7sus4"], "F"),
              ("先生が来た", 1, "break", ["C7"], "F"), ("ごまかし踊り", 8, "drop", ["Bmaj7", "A#m7", "D#m9", "C#7sus4"], "F#")],
         sw=(0.6, 0.55), groove=dict(intro="claps", verse="bounce", drop="bounce2"), runs=("chromatic",),
         fill_every=2, lead="kfbDigiMallet", ans="kfbChopAh", ch="kfbSynthBrass", comp="surgeKeysFmEPiano135", keys="kfbDxGlassEp", bass=("rubber", "rubber"),
         A=[("x.x.x.x.x...x.x.", "0 0 1 1 2 3 2"), ("x.x.x.x.x-x-....", "2 2 1 1 0 -1"), ("x.x.x.x.x...x.x.", "0 0 2 2 4 3 2"), ("x-x-x-x-x-------", "4 3 2 1 0")],
         B=[("..x...x...x.x...", "2 1 2 4"), ("x..x..x...x-....", "3 2 1 0"), ("..x...x...x.x...", "4 3 4 6"), ("x..x..x.x-------", "5 4 3 2"),
            ("..x...x...x.x...", "2 1 2 4"), ("x..x..x...x-....", "3 2 1 0"), ("..x.x.x.x.x.x...", "2 3 4 5 6 5"), ("x-------x---x---", "7 4 7")],
         chpat=("x..x..x...x.x...", "x..x......x..x..")),
 4: dict(slug="moon-skate", title="月面のスケートパーク", en="Skatepark on the Moon", genre="808 がすべる半分の速さ。B♭ マイナー → D♭ メジャー（平行調・ふわっと明るく）",
         sec=[("無重力", 2, "intro", ["Gbmaj9", "Ebm9"], "Bbm"), ("滑走", 6, "verse", ["Bbm9", "Gbmaj9", "Ebm9", "F7sus4", "Bbm9", "Gbmaj9"], "Bbm"),
              ("大ジャンプ", 1, "runs", ["Ab7sus4"], "Db"), ("着地", 6, "drop", ["Gbmaj9", "Fm7", "Bbm9", "Ab7sus4", "Gbmaj9", "Dbmaj9"], "Db")],
         sw=(0.4, 0.35), groove=dict(verse="trap", drop="halfride"), runs=("arp12",),
         lead="kfbOdinSquareLead", ans="kfbLaserBlip", ch="kfbBendSaw", comp="kfbDxCrystal", keys="kfbDxGlassEp", bass=("808", "808"),
         A=[("x-------x--x----", "0 2 1"), ("x-----x---------", "3 2"), ("x-------x--x----", "4 2 3"), ("x---x---x-------", "1 0 -1"), ("x-------x--x----", "0 2 1"), ("x---------------", "4")],
         B=[("x--x--x---x-x---", "2 3 4 6 4"), ("x-------..x-x---", "3 1 2"), ("x--x--x---x-x---", "4 5 6 8 7"), ("x---------------", "6"),
            ("x--x--x-x-x-x---", "6 5 4 3 2 3"), ("x---x---x-------", "4 2 0")],
         chpat=("x-------x-------", "x-------x-------")),
 5: dict(slug="arcade-rain", title="雨のアーケード", en="Rain in the Shopping Arcade", genre="雨音のぱちぱち＋ブーンバップ → 傘を閉じて3半音下へ（G → E）。下がるのに明るくなる",
         sec=[("雨やどり", 4, "verse", ["Cmaj9", "Bm7", "Em9", "D7sus4"], "G"), ("走り出す", 2, "runs", ["Am9", "B7"], "G"),
              ("傘を閉じる", 1, "break", ["B7sus4"], "E"), ("晴れ間", 8, "drop", ["Amaj9", "G#m7", "C#m9", "B7sus4", "Amaj9", "G#m7", "F#m9", "B6"], "E")],
         sw=(0.55, 0.5), groove=dict(verse="boom2", runs="build", drop="half2"), runs=("hanon",),
         lead="kfbTapeBox", ans="kfbGlocken", ch="kfbWarmDrive", comp="surgeKeysFmEPiano135", keys="surgeKeysFmEPiano135", bass=("boom", "boom"),
         A=[("x.x...x.x...x.x.", "4 4 2 2 0 1"), ("....x.x.x.x.x---", "1 2 3 2 1"), ("x.x...x.x...x.x.", "5 5 3 3 1 2"), ("x---x---x-------", "2 1 0")],
         B=[("x-------x--x--x-", "0 4 5 4"), ("x---x---x-------", "7 5 4"), ("x-------x--x--x-", "2 6 7 6"), ("x---------------", "8"),
            ("x-------x--x--x-", "0 4 5 4"), ("x---x---x-------", "7 5 4"), ("x--x--x--x--x---", "9 8 7 6 5"), ("x-------x-------", "4 7")],
         chpat=("x-------x--x----", "x-----x---x-----")),
 6: dict(slug="gacha", title="ガチャガチャ2回目", en="Second Try at the Capsule Toy", genre="スクラッチの「ガチャガチャ」とつぶれた和音のグリッチホップ。A → D（Bm を足場に4度上）",
         sec=[("ハンドル", 3, "intro", ["Dmaj9", "C#m7", "Bm9"], "A"), ("1回目", 4, "verse", ["Dmaj9", "C#m7", "F#m9", "E7sus4"], "A"),
              ("カプセル", 1, "runs", ["Bm9"], "D"), ("2回目", 7, "drop", ["Gmaj9", "F#m7", "Bm9", "A7sus4", "Gmaj9", "Em9", "A6"], "D")],
         sw=(0.6, 0.6), groove=dict(intro="glitch", verse="glitchhop", runs="stop", drop="half"), runs=("tremolo",),
         lead="kfbDropPluck", ans="kfbLaserBlip", ch="kfbCrushStab", comp="surgeKeysDxEp", keys="surgeKeysDxEp", bass=("boom", "808"),
         A=[("x.x.x...x.x.x...", "0 1 2 1 2 3"), ("x.x.x.x.x---....", "4 3 2 1 0"), ("x.x.x...x.x.x...", "2 3 4 3 4 5"), ("x-x-x-x---------", "6 4 2 0")],
         B=[("x--x--x-x--x--x-", "2 1 0 2 4 3 2"), ("x-------x-x-x---", "4 3 2 1"), ("x--x--x-x--x--x-", "3 2 1 3 5 4 3"), ("x---x---x---x---", "6 5 4 2")],
         chpat=("x..x..x...x.x...", "x.x...x..x..x...")),
 7: dict(slug="konbini", title="深夜コンビニのドア", en="Late-Night Convenience Store", genre="ライドとウォーキングベースのジャズ・ヒップホップ（8分のスイング）。C → A♭（♭6度の明るい転調）",
         sec=[("ドアのチャイム", 1, "intro", ["Fmaj9"], "C"), ("雑誌コーナー", 6, "verse", ["Fmaj9", "Em7", "Am9", "D9", "Dm9", "G13"], "C"),
              ("新商品", 1, "runs", ["Eb7sus4"], "Ab"), ("夜食", 7, "drop", ["Dbmaj9", "Cm7", "Fm9", "Eb7sus4", "Dbmaj9", "Bbm9", "Eb6"], "Ab")],
         sw=(0.9, 0.5), groove=dict(verse="jazz", drop="halfride2"), runs=("bebop",),
         verse_fill=1, fill_every=2, lead="kfbOdinEtherealBells", ans="kfbBrightBells", ch="kfbAnalogKeys", comp="piano", keys="piano", bass=("walk", "boom"),
         A=[("..x-x-x...x.x---", "2 3 4 3 2"), ("x--x..x---x.....", "1 0 -1 0"), ("..x-x-x...x.x---", "4 5 6 5 4"), ("x-------x---x---", "3 2 0"), ("..x.x.x.x.x.x...", "0 1 2 3 4 5"), ("x---------------", "6")],
         B=[("x---x---x--x----", "0 2 4 3"), ("x--x--x---------", "2 1 0"), ("x---x---x--x----", "3 4 6 5"), ("x---------------", "4"), ("x--x--x--x--x---", "5 4 3 2 1"), ("x---x-----------", "2 0"), ("x---------------", "0")],
         chpat=("x-----x---x-----", "x--x-----x------")),
 8: dict(slug="boxing", title="マシュマロ・ボクシング", en="Marshmallow Boxing", genre="ジャブのような刻みとつぶれたドラム。ダウンして E → C（4半音下）で起き上がる",
         sec=[("ゴング", 1, "intro", ["Amaj9"], "E"), ("1ラウンド", 6, "verse", ["Amaj9", "G#m7", "C#m9", "B7sus4", "Amaj9", "B7"], "E"),
              ("ダウン", 1, "break", ["G7sus4"], "C"), ("2ラウンド", 7, "drop", ["Fmaj9", "Em7", "Am9", "G7sus4", "Fmaj9", "Dm9", "G6"], "C")],
         sw=(0.45, 0.4), groove=dict(intro="gong", verse="punch", drop="punch2"), runs=("sweep",),
         fill_every=2, lead="kfbBendSaw", ans="kfbSnapPluck", ch="kfbSquareChord", comp="surgeKeysDxEp", keys="surgeKeysDxEp", bass=("boom", "boom"),
         A=[("x.x.....x.x.x...", "0 0 2 3 2"), ("x.x.....x-x-x---", "4 4 3 2 1"), ("x.x.....x.x.x...", "0 0 4 5 4"), ("x.x.x.x.x-------", "5 4 3 2 1"), ("x.x.....x.x.x...", "2 2 4 5 6"), ("x.x.x.x.x.x.x.x.", "7 6 5 4 3 2 1 0")],
         B=[("x-----x---x-----", "0 2 4"), ("x-------x--x----", "5 4 2"), ("x-----x---x-----", "2 4 6"), ("x---x---x-------", "7 6 4"), ("x--x--x--x--x---", "4 5 6 7 8"), ("x-------x-------", "9 7"), ("x---------------", "7")],
         chpat=("x.x.....x.x.....", "x.x...x...x.x...")),
 9: dict(slug="sunshower", title="天気雨のバス停", en="Sunshower at the Bus Stop", genre="3連のシャッフル（いちばん強いはね）とピアノのゴスペルの早弾き。A マイナー → A メジャー（同じ主音で明るく）",
         sec=[("晴れているのに", 4, "verse", ["Fmaj9", "E7sus4", "Am9", "Gsus4"], "Am"), ("虹", 2, "runs", ["Dm9", "E7"], "Am"),
              ("バスが来る", 9, "drop", ["Dmaj9", "C#m7", "F#m9", "E7sus4", "Dmaj9", "C#m7", "Bm9", "E7sus4", "Amaj9"], "A")],
         sw=(1.0, 1.0), groove=dict(verse="trip", runs="stop", drop="trip2"), runs=("gospel",),
         lead="kfbFmBellPluck", ans="kfbDxBell", ch="kfbSupersaw", comp="piano", keys="piano", bass=("boom", "808"),
         A=[("x.xx.xx.x.......", "0 1 2 1 0 -1"), ("x.xx.xx.x.x.....", "2 3 4 3 2 1 0"), ("x.xx.xx.x.......", "4 5 6 5 4 3"), ("x---x---x-------", "2 1 0")],
         B=[("x---x--x--x-----", "0 2 4 2"), ("x-------x--x----", "4 3 2"), ("x---x--x--x-----", "2 4 6 4"), ("x---------------", "5"),
            ("x---x--x--x-----", "0 2 4 2"), ("x-------x--x----", "4 3 2"), ("x--x--x--x--x---", "4 5 6 7 8"), ("x-------x-------", "7 6"), ("x---------------", "7")],
         chpat=("x-------x-------", "x-----x---x-----")),
 10: dict(slug="robot-hum", title="ロボットのはじめての鼻歌", en="A Robot's First Hum", genre="まっすぐ（はねない）ロボットの旋律が、はねるドラムに合わない → 再起動して増4度上（C → F#）でノリを覚える",
         sec=[("起動", 2, "intro", ["Cmaj7", "Am7"], "C"), ("練習", 5, "verse", ["Fmaj7", "Em7", "Dm7", "G7", "Cmaj7"], "C"),
              ("再起動", 1, "break", ["C#7"], "F#"), ("ノリを覚えた", 7, "drop", ["Bmaj9", "A#m7", "D#m9", "C#7sus4", "Bmaj9", "G#m9", "C#6"], "F#")],
         sw=(0.6, 0.55), groove=dict(verse="boom", drop="bounce"), runs=("arp8",),
         lead="kfbMunchkinVox", ans="kfbDxPluck", ch="kfbSawStab", comp="surgeKeysFmEPiano135", keys="kfbDxPluck", bass=("boom", "808"),
         A=[("x.x.x.x.x.x.x.x.", "0 1 2 3 4 3 2 1"), ("x.x.x.x.x.x.x...", "0 2 4 2 0 2 4"), ("x.x.x.x.x.x.x.x.", "1 2 3 4 5 4 3 2"), ("x.x.x.x.x-------", "4 3 2 1 0"), ("x---x---x---x---", "0 2 4 7")],
         B=[("..x..x..x.x.x---", "2 4 5 4 2"), ("x--x--x---x-----", "3 2 1 0"), ("..x..x..x.x.x---", "4 6 7 6 4"), ("x--x--x-x-------", "5 4 3 2"), ("..x.x.x.x.x.x...", "2 3 4 5 6 7"), ("x-------x-------", "8 7"), ("x---------------", "7")],
         chpat=("x..x..x...x.x...", "x..x......x..x..")),
}
C = SK[K]
# 2026-12-03 2回め: 人間「全部テンポ早めの曲にして、ピアノや、キーボードの音をメインにして。手数多めでしっかり流れるようなメロディにして」
BPM = {1: 152, 2: 140, 3: 165, 4: 145, 5: 158, 6: 170, 7: 160, 8: 174, 9: 148, 10: 162}[K]
MAIN = {1: 'piano', 2: 'surgeKeysFmEPiano135', 3: 'kfbDxGlassEp', 4: 'surgeKeysDxEp', 5: 'kfbAnalogKeys', 6: 'kfbToyPiano', 7: 'piano', 8: 'kfbOdinToyPiano', 9: 'kfbDxTineEp', 10: 'kfbDxPluck'}[K]
C["sec"] = [(a, max(1, round(n * BPM / 120)) if r in ("verse", "drop") else n, r, c, k) for a, n, r, c, k in C["sec"]]
S = Song(str(90 + K), f"sketch-{C['slug']}", f"{C['title']}（スケッチ・仮）", C["en"], BPM, 4, C["sec"][0][4].rstrip("m"), "minor" if C["sec"][0][4].endswith("m") else "major",
         "Kawaii future bass × ヒップホップ（30秒のスケッチ・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.2; S.flags = S.flags + " --space room --space-wet 0.1"
KEYOF = {}
for name, n, role, chs, key in C["sec"]:
    b0 = S.nb; S.scene(name, n, role, (chs * (n // len(chs) + 1))[:n])
    for b in range(b0, S.nb): KEYOF[b] = key
D = S.drumkit(); LY = Lyrics(S)

# ---------------- 音色 ----------------
def T(name, patch, vol, pan=0.0, rv=0.2, mono=False, fx=None, **kw):
    if patch == "piano": return S.track(name, "piano", volume=vol * 1.25, pan=pan, reverb=rv, mono=mono, sustain=0.6, **kw)
    return S.track(name, "lead" if mono else "keys", patch=patch, volume=vol, pan=pan, reverb=rv, mono=mono, fx=fx if fx is not None else [LP(6000)], **kw)
LEAD = T("主役の旋律（鍵盤・右手）", MAIN, 0.07, 0.04, 0.18, True, [LP(7000), DL(0.75, 0.08, 0.18)])
LEAD2 = T("主役の旋律（ノリを覚えたあと）", MAIN, 0.07, 0.04, 0.18, True, [LP(7000), DL(0.75, 0.08, 0.18)]) if K == 10 else None
if K == 10: LEAD.spec["swing"] = 0; LEAD.spec["swing16"] = 0                      # ロボット: まっすぐ（はねない）
ANS = T("こたえる音", C["ans"], 0.045, -0.24, 0.26, True, [LP(6200), DL(0.5, 0.14, 0.22)])
KEYS = T("鍵盤の早弾き", C["keys"], 0.058, 0.16, 0.2, True, [LP(7000)])
COMP = [T(f"鍵盤の和音{i + 1}", C["comp"], 0.036, (-0.18, 0.0, 0.18)[i], 0.18) for i in range(3)]
CH = [S.track(f"KFB の和音{i + 1}", "pad", patch=C["ch"], volume=0.022, pan=(-0.3, -0.12, 0.0, 0.12, 0.3)[i], reverb=0.15, duck=DUCK, fx=rack_supersaw(180, 4800)) for i in range(5)]
CH0 = [S.track(f"こもった和音（浮かび上がる前）{i + 1}", "pad", patch=C["ch0"], volume=0.026, pan=(-0.2, 0.0, 0.2)[i], reverb=0.2, fx=[LP(1600)]) for i in range(3)] if C.get("ch0") else None
BASSP = {"boom": "surgeBassWarmSquare", "rubber": "kfbRubberBass", "walk": "surgeBassWarmSquare"}
BASS = S.track("ベース", "bass", patch=BASSP.get(C["bass"][0], "surgeBassWarmSquare"), volume=0.062, pan=0, duck=0.2, fx=[LP(1900)])
B808 = S.track("808", "bass", patch="kfb808Slide", volume=0.07, pan=0, duck=0.25, fx=[LP(2400)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.085, pan=0, duck=0.3)
VX = S.track("レコードとカメラの音", "guitar", patch="kfbVinylFx", volume=0.05, pan=0.08, reverb=0.12, modulate=False)
CLAP = S.track("手びょうし", "guitar", patch="kawaiiFx", volume=0.034, pan=0.0, reverb=0.18, modulate=False)
AMB = S.track("まわりの音", "guitar", patch="kawaiiFx", volume=0.024, pan=0.0, reverb=0.1, modulate=False)
CK, CS = crush_tracks(S, 0.07, 0.055, bits=7)
FXB = FxBus([S.track("効果音1", "guitar", patch="kawaiiFx", volume=0.038, pan=0.1, reverb=0.32, modulate=False),
             S.track("効果音2", "guitar", patch="kawaiiFx", volume=0.034, pan=-0.15, reverb=0.32, modulate=False)])

# ---------------- 書く道具 ----------------
def ok(b):
    cp = chord_pcs(S.chords[b]); sc = scl(KEYOF[b])
    return cp | {pc for pc in sc if not any((pc - c) % 12 in (1, 11) for c in cp)}
def ladder(b, lo, hi): o = ok(b); return [m for m in range(lo, hi + 1) if m % 12 in o]
def tones(b, lo, hi): pcs = chord_pcs(S.chords[b]); return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def line(tr, b, pat, steps, lo=67, hi=88):
    L = ladder(b, lo - 14, hi + 6); r = chord_pcs(S.chords[b]); root = low_root(S.chords[b], 0) % 12
    z = next(k for k, m in enumerate(L) if m >= lo and m % 12 == root) if any(m >= lo and m % 12 == root for m in L) else next(k for k, m in enumerate(L) if m >= lo)
    st = [int(x) for x in steps.split()]; it = iter(st * 4)
    tr.bar(b, grid(pat, lambda i: max(L[0], min(L[max(0, min(len(L) - 1, z + next(it)))], hi + 4))))
def fill_path(a, c, n, top, seed):
    """a から n 個の音（となり・1つとばし）で進み、最後は c のとなりに着く。同じ音は続けない。上がって下りる弧になるよう、ときどき目標の先まで行って戻る"""
    rnd = random.Random(seed * 7 + a * 3 + c)
    def go(x, k, prev):
        if k == 0: return [] if (n == 0 or abs(c - x) in (1, 2)) else None
        dirs = [1 if c > x else -1 if c < x else rnd.choice((1, -1))]; dirs.append(-dirs[0])
        for d in dirs:
            for st in (1, 2):
                y = x + d * st
                if y < 0 or y >= top or y == prev or (k == 1 and y == c): continue
                if abs(c - y) - 1 > 2 * (k - 1): continue
                r = go(y, k - 1, x)
                if r is not None: return [y] + r
        return None
    return go(a, n, None) or [max(0, min(top - 1, a + (1 if i % 2 == 0 else -1))) for i in range(n)]
def flow(tr, b, pat, steps, lo=67, hi=88, breathe=False):
    """骨組みの音（pat の x）を拍の位置に置き、そのあいだを音階の16分でつないで流れる旋律にする（手数多め）。
    同じ音が続くときは、上の隣の音と行き来する。breathe=True なら最後の2マスは息つぎ"""
    L = ladder(b, lo - 14, hi + 6); root = low_root(S.chords[b], 0) % 12
    z = next((k for k, m in enumerate(L) if m >= lo and m % 12 == root), next(k for k, m in enumerate(L) if m >= lo))
    st = [int(x) for x in steps.split()]; ons = [i for i, c in enumerate(pat) if c in "xX"]
    idx = [max(0, min(len(L) - 1, z + st[q % len(st)])) for q in range(len(ons))]
    end = 14 if breathe else 16; seq = {}
    for q, o in enumerate(ons):
        nx = ons[q + 1] if q + 1 < len(ons) else end; a = idx[q]; c_ = idx[q + 1] if q + 1 < len(ons) else a
        gap = max(1, nx - o); n_ = min(gap, end - o) - 1
        seq[o] = a
        path = fill_path(a, c_, n_, len(L), q + b) if n_ > 0 else []
        for g, v in enumerate(path, 1): seq[o + g] = v
    out = []; i = 0
    while i < 16:
        if i in seq:
            m = min(L[seq[i]], hi + 4); out.append(f"{N(m)}:0.25" + ("!" if i in ons else ""))
        else: out.append("R:0.25")
        i += 1
    tr.bar(b, merge_rests(" ".join(out)) if "merge_rests" in globals() else " ".join(out))
LO = {1: 67, 2: 70, 3: 65, 4: 67, 5: 67, 6: 69, 7: 67, 8: 64, 9: 69, 10: 67}[K]
VXK = {"baby": "C4", "chirp": "D4", "trans": "E4", "drop": "F4", "lift": "G4", "brake": "A4", "flare": "B4", "shutter": "C5", "eject": "D5"}
HITS = {}
def hit(tr, b, at, key, L): HITS.setdefault(id(tr), (tr, {}))[1].setdefault(b, []).append((at, key, L))
def vx(b, at, name, L): hit(VX, b, at, VXK[name], L)
def clap(b, beats=(1, 3)):
    for x in beats: hit(CLAP, b, x, FXK["clap"], 0.5)
def flush():
    for tr, H in HITS.values():
        for b, hs in H.items():
            out, t = [], 0.0
            for at, k, L in sorted(hs):
                if at < t - 1e-6: continue
                if at > t + 1e-6: out.append(f"R:{at - t:g}")
                L = min(L, 4 - at); out.append(f"{k}:{L:g}"); t = at + L
            if t < 4 - 1e-6: out.append(f"R:{4 - t:g}")
            tr.bar(b, " ".join(out))
def answer(b, k):
    vs = tones(b, 74, 91)
    ANS.bar(b, (f"R:2.5 {N(vs[-1])}:0.25 R:0.25 {N(vs[-2])}:0.25 {N(vs[-3])}:0.75", f"R:3 {N(vs[-3])}:0.25 {N(vs[-2])}:0.25 {N(vs[-1])}:0.5")[k % 2])
BW = (("x.....x.x.......", "0 4 3"), ("x..x......x..x..", "0 7 4 2"), ("x.....x...x...x.", "0 a 0 4"), ("x.....x.x.x.....", "0 7 4 a"))
def bass(b, k, mode):
    if mode == "808": r = low_root(S.chords[b], 26); B808.bar(b, grid(("X-----x---x-----", "X-------x-x-----")[k % 2], lambda i: r + (12 if i == 10 and k % 2 else 0)))
    elif mode == "walk": walk(S, BASS, b, "x---x---x---x---", ("0 2 4 5", "0 4 2 a", "0 2 3 4")[k % 3], 28, scl(KEYOF[b]))
    elif mode == "rubber": walk(S, BASS, b, ("x..x..x...x.x...", "x.....x..x..x.x.")[k % 2], ("0 7 4 2 0", "0 4 7 4 2")[k % 2], 28, scl(KEYOF[b]))
    else: walk(S, BASS, b, *BW[k % 4], 28, scl(KEYOF[b]))
def sub(b, pat="x---------------"): r = low_root(S.chords[b], 26); SUB.bar(b, grid(pat, lambda i: r))
def comp(b, pat, center=62): chord_tracks(S, COMP, b, pat, center)
COMPP = ("x..x..x...x.x...", "x.....x..x..x...", "..x..x....x..x..", "x..x.....x..x.x.")

# ---------------- 早弾き ----------------
def run(b, style, at=0.0, beats=4.0, k=0):
    """at 拍から beats 拍、style の弾き方で。いつも小節の頭からの休みを足して 4拍にする"""
    ev = []; L = ladder(b, 60, 98); ts = tones(b, 60, 98); key_t = TONIC[KEYOF[b].rstrip("m")]
    pent = [m for m in range(60, 99) if (m - key_t) % 12 in ((0, 2, 4, 7, 9) if not KEYOF[b].endswith("m") else (0, 3, 5, 7, 10))]
    n6 = int(round(beats * 6))
    if style == "tremolo":          # カメラ（カプセル）をふる手: 音とその1オクターブ上を32分で行き来し、和音の音で上がっていく
        seq = []; base = [m for m in ts if 64 <= m <= 80]
        for q in range(int(beats * 8)): a = base[(q // 8) % len(base)]; seq.append((a + (12 if q % 2 else 0), 0.125))
        ev = seq
    elif style == "gospel":         # 5音音階を6連で駆け下りる。最初に半音下からの滑りこみ
        top = max(m for m in pent if m <= 93); i = pent.index(top); seq = [(top - 1, 1 / 12), (top, 1 / 12)]
        rest = n6 - 1; seq += [(pent[max(0, i - 1 - q)], 1 / 6) for q in range(rest)]; ev = seq
    elif style == "chromatic":      # 半音で駆け上がって和音の音に着く（16分）
        tgt = min([m for m in ts if m >= 79], default=84); n = int(beats * 4); ev = [(tgt - n + 1 + q, 0.25) for q in range(n)]
    elif style == "arp12":          # 和音の音を12連で上がって下りる（宇宙の跳ね）
        up = [m for m in ts if m >= 62][:int(beats * 6)]; dn = up[::-1]; seq = (up + dn)[:int(beats * 12)]
        while len(seq) < int(beats * 12): seq.append(seq[-1])
        ev = [(m, 1 / 12) for m in seq]
    elif style == "hanon":          # 音階を16分で上って下りる（練習曲の指の運び）
        st = [m for m in L if m >= 64][:9]; seq = (st + st[-2::-1])[:int(beats * 4)]
        while len(seq) < int(beats * 4): seq.append(st[0])
        ev = [(m, 0.25) for m in seq]
    elif style == "bebop":          # 和音の音を上と下から囲む（3連の8分）
        seq = []
        for t_ in [m for m in ts if m >= 72][:int(beats)]:
            up = next((m for m in L if m > t_), t_ + 2); seq += [(up, 1 / 3), (t_ - 1, 1 / 3), (t_, 1 / 3)]
        ev = seq
    elif style == "sweep":          # グリッサンドのように 32分で一気に下りる
        st = [m for m in L if 62 <= m <= 96][::-1]; seq = (st * 3)[:int(beats * 8)]; ev = [(m, 0.125) for m in seq]
    elif style == "arp8":           # ロボットの分散和音（まっすぐの8分）
        up = [m for m in ts if m >= 64][:8]; seq = (up + up[::-1])[:int(beats * 2)]; ev = [(m, 0.5) for m in seq]
    tot = sum(x for _, x in ev); s = (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:{x:.6f}" + ("!" if q == 0 else "") for q, (m, x) in enumerate(ev))
    rest = 4 - at - tot
    if rest > 1e-3: s += f" R:{rest:.6f}"
    KEYS.bar(b, s)

# ---------------- ドラム ----------------
G = {
 "boom": [dict(k="X.....x...x.....", s="....X..o....X.o.", h="x.x.x.x.x.x.x.xO"), dict(k="X..x......x..x..", s="....X......oX...", h="x.x.x.xxx.x.x.x.")],
 "boom2": [dict(k="X......xX.x.....", s="....X..o....X..o", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.x.....x.", s="..o.X.......X...", h="x.x.x.x.x.x.xxxO")],
 "laid": [dict(k="X.........x.....", s="....X......o..X.", h="x...x...x...x..."), dict(k="X......x..x.....", s=".....X......X...", h="x...x.x.x...x...")],
 "laid2": [dict(k="X.....x...x..x..", s="....X......o.X..", h="x.x.x.x.x.x.x.x."), dict(k="X......xX.......", s=".....X.o....X...", h="x.x.x.x.x.x.x.xO")],
 "soft": [dict(k="X...............", s=NO, h="x...x...x...x...")],
 "claps": [dict(k="X.......X.......", s=NO, h=NO)],
 "bounce": [dict(k="X.....x...X.....", s="....X..o....X.o.", h="x.X.x.X.x.X.x.X."), dict(k="X.....x...X...x.", s="....X.......X..o", h="x.X.x.X.x.X.x.XO")],
 "bounce2": [dict(k="X.....x.x.X.....", s="....X..o....X.o.", h="xxX.xxX.xxX.xxX."), dict(k="X..x..x...X...x.", s="....X..o..o.X..o", h="xxX.xxX.xxX.xxXO")],
 "trap": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.xxxx"), dict(k="X.....x...x..x..", s="........X.....o.", h="x.x.x.xxx.x.x.x.")],
 "half": [dict(k="X.....x...x.....", s="........X.......", h="x.xxx.xxx.xxx.xx"), dict(k="X.....x...x..x..", s="........X.....o.", h="x.xxx.xxx.xxx.xO")],
 "half2": [dict(k="X.........X.....", s="........X..o....", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...X...x.", s="........X.......", h="x.x.x.x.x.xxx.xO")],
 "halfride": [dict(k="X.........x.....", s="........X.......", h=NO, ride=1), dict(k="X.....x...x.....", s="........X.....o.", h=NO, ride=1)],
 "halfride2": [dict(k="X.....x...x.....", s="........X......o", h=NO, ride=1), dict(k="X......x..x.....", s="....o...X.......", h=NO, ride=1)],
 "jazz": [dict(k="x.......x.......", s="............X...", h="....x.......x...", ride=1), dict(k="x.....x.........", s="....o.......X..o", h="....x.......x...", ride=1)],
 "glitch": [dict(k="X..x..x.........", s="........x.......", h="xxxx....xxxx....")],
 "glitchhop": [dict(k="X.....x...x.....", s="....X..o....X...", h="x.x.x.x.xxxxx.x."), dict(k="X..x......x..x..", s="....X......oX.xx", h="x.x.x.x.x.x.x.x.")],
 "punch": [dict(k="X.x.....X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.x...x.X.......", s="....X..o....X.XX", h="x.x.x.x.x.x.x...")],
 "punch2": [dict(k="X.x...x.X.x.....", s="....X.......X...", h="xxX.xxX.xxX.xxX."), dict(k="X.x.....X.x...x.", s="....X..o....X..o", h="xxX.xxX.xxX.xxXO")],
 "trip": [dict(k="X.....x...x.....", s="....X.......X...", h="xxxxxxxxxxxxxxxx"), dict(k="X.........x..x..", s="....X..o....X...", h="xxxxxxxxxxxxxxxO")],
 "trip2": [dict(k="X.....x.x.x.....", s="....X..o....X..o", h="xxxxxxxxxxxxxxxx"), dict(k="X..x......x..x..", s="....X......oX...", h="xxxxxxxxxxxxxxxO")],
 "build": [dict(k="X...X...X...X...", s="x...x...x...x...", h=NO), dict(k="X...X...X...X...", s="x.x.x.x.x.x.x.x.", h=NO)],
 "gong": [dict(k="X" + NO[1:], s=NO, h=NO)],
}
def drum(b, kind, i, crash_=False, fill=None):
    g = G[kind][i % len(G[kind])]; c = ("C" if crash_ else ".") + NO[1:]
    if g.get("ride"): c = ("C" if crash_ else "r") + ".r.r.r.r.r.r.r."[: 15] if False else ((("C" if crash_ else "r") + ".r.r.r.r.r.r.r.")[:16])
    bar = {"k": g["k"], "s": g["s"], "h": "." + g["h"][1:] if crash_ else g["h"], "t": NO, "c": c}
    put_bar(D, b, bar)
    if fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "cresc": fill_cresc(D, b, 2, True)

# ---------------- 書く ----------------
sec_i = {}
for b in range(S.nb):
    n, i, L, role = S.scene_of(b); last = i == L - 1; final = b == S.nb - 1
    gname = C["groove"].get(role); pat_i = sec_i.get(n, 0)
    if role == "verse":
        drum(b, gname, i, crash_=i == 0, fill="short" if last else None); bass(b, i, C["bass"][0]); comp(b, COMPP[(i + K) % 4])
        flow(LEAD, b, *C["A"][i % len(C["A"])], lo=LO, breathe=i % 2 == 1)
        if i % 2 == 1: answer(b, i)
        if i == 0: sub(b)
        if C.get("verse_fill") and i % 2 == 1 and not last: run(b, C["runs"][-1], at=2.0, beats=2.0)
        if K == 3 and last: run(b, "chromatic", at=2.0, beats=2.0)
    elif role == "drop":
        drum(b, gname, i, crash_=i % 4 == 0 and not final, fill="cresc" if i % 4 == 3 and not last else None)
        bass(b, i, C["bass"][1]); sub(b, "x-------x-------")
        if CH0 and i < 2: chord_tracks(S, CH0, b, "x---------------", 60)              # 浮かび上がる前: こもった和音
        else: pump_chords(S, CH, b, C["chpat"][i % 2], 60)
        flow(LEAD2 if K == 10 else LEAD, b, *C["B"][i % len(C["B"])], lo=LO + 5, breathe=i % 4 == 3)
        if i % 2 == 1 and i % 4 != 3: answer(b, i)
        ev_ = C.get("fill_every", 4)
        if i % ev_ == ev_ - 1 and not last: run(b, C["runs"][-1], at=2.5, beats=1.5)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if gname in ("bounce2", "punch2", "trip2", "half") and K in (3, 6, 8, 9): clap(b)
    elif role == "runs":
        sty = C["runs"][i % len(C["runs"])]; run(b, sty, 0, 4, i)
        if gname == "stop": put_bar(D, b, {"k": "X..x......x.....", "s": "....X.......X...", "h": NO, "t": NO, "c": NO})
        elif gname == "build": drum(b, "build", i)
        comp(b, "x---------------", 60); sub(b)
        if last: FXB.add(b, 0, "riser", 4)
    elif role in ("intro", "break", "outro"):
        if gname: drum(b, gname, i)
    # ---- その案だけのもの ----
    if K == 1:
        if n == "ジーッ": vx(b, 0, "eject", 1.4); comp(b, "....x---------..", 60); FXB.add(b, 2, "kira", 1)
        if n == "朝の駅" and last: vx(b, 3.5, "shutter", 0.5)
        if n == "浮かぶ" and i == 2: FXB.add(b, 0, "kira", 2)                            # 写真が浮かび上がる
    if K == 2:
        if n == "窓の外": hit(AMB, b, 0, FXK["vinyl"], 4)
        if n == "トンネル": FXB.add(b, 0, "riser", 4)
        if n == "停車":
            comp(b, "x---------------", 60); sub(b); line(LEAD, b, *(("x-------x-------", "4 2"), ("x---------------", "0"))[i], lo=LO + 5)
            if i == 0: FXB.add(b, 0, "down", 2)
    if K == 3:
        if n == "8カウント":
            clap(b, (0, 1, 2, 3)); ANS.bar(b, ("C5:0.25 R:0.75 D5:0.25 R:0.75 E5:0.25 R:0.75 F5:0.25 R:0.75", "G5:0.25 R:0.75 A5:0.25 R:0.75 Bb5:0.25 R:0.75 C6:0.25 R:0.75")[i])
            bass(b, i, "rubber")
        if n == "先生が来た":
            stop_bar(LEAD, "C6", b, 0.0, 2.0, 12); vx(b, 0, "brake", 2.0); put_bar(D, b, {"k": "X" + NO[1:], "s": NO, "h": NO, "t": NO, "c": NO})
    if K == 4:
        if n == "無重力": chord_tracks(S, COMP, b, "x---------------", 60); B808.bar(b, f"{N(low_root(S.chords[b], 26))}:4"); FXB.add(b, 0, "kira", 2)
        if n == "大ジャンプ": FXB.add(b, 0, "riser", 4)
    if K == 5:
        if n in ("雨やどり", "走り出す"): hit(AMB, b, 0, FXK["vinyl"], 4)
        if n == "傘を閉じる": FXB.add(b, 0, "subdrop", 2); B808.bar(b, f"{N(low_root(S.chords[b], 26))}:2 R:2"); comp(b, "x-------........", 60)
    if K == 6:
        if n == "ハンドル":
            vx(b, 0, "trans", 1.0); vx(b, 2, "chirp", 0.5); vx(b, 3, "chirp", 0.5)
            CS.bar(b, lane16("..x...x...x.x..."))
            pump_chords(S, CH, b, "x..x..x.........", 60)
        if n == "カプセル": FXB.add(b, 3, "impact", 1)
    if K == 7:
        if n == "ドアのチャイム": ANS.bar(b, "A5:0.5 E5:0.5 F5:3"); comp(b, "....x-----------", 58)
        if n == "新商品": FXB.add(b, 2, "riser", 2)
    if K == 8:
        if n == "ゴング": ANS.bar(b, "E6:4"); CK.bar(b, "x:1 R:3")
        if n == "ダウン":
            run(b, "sweep", 0, 1.5); put_bar(D, b, {"k": "X" + NO[1:], "s": NO, "h": NO, "t": NO, "c": NO}); FXB.add(b, 0, "down", 2)
            ANS.bar(b, "R:2 G5:0.25 R:0.25 G5:0.25 R:0.25 G5:0.25 R:0.75")            # 3つ数えて起き上がる
    if K == 10:
        if n == "起動":
            run(b, "arp8", 0, 4, i); comp(b, "x-------x-------", 60); sub(b, "x-------x-------")
            line(LEAD, b, *(("x.x.x.x.x.x.x.x.", "0 1 2 3 4 3 2 1"), ("x.x.x.x.x-------", "4 3 2 1 0"))[i], lo=LO)   # ロボットが鼻歌を試す（まっすぐ）
            if i == 0: FXB.add(b, 0, "kira", 1)
        if n == "再起動": glitch_bar(KEYS, "C#6", b, 2.0); FXB.add(b, 2, "riser", 2); put_bar(D, b, {"k": "X.......", "s": NO[:8] + "xxxxXXXX"[:8], "h": NO, "t": NO, "c": NO} | {"k": "X" + NO[1:]})
    if final:                                                                            # 30秒の終わり: 全員で1打して和音をのばす
        put_bar(D, b, {"k": "X" + NO[1:], "s": NO, "h": NO, "t": NO, "c": "C" + NO[1:]})
        for t_ in CH: t_.ev = [e for e in t_.ev if e[0] < b * 4]
        pump_chords(S, CH, b, "x---------------", 60); B808.ev = [e for e in B808.ev if e[0] < b * 4]; sub(b)
        KEYS.ev = [e for e in KEYS.ev if e[0] < b * 4]; ANS.ev = [e for e in ANS.ev if e[0] < b * 4]

flush(); FXB.write()
S.fade_out = 0
S.desc = f"仮: 30秒のスケッチ（インスト・声なし）。Kawaii future bass × ヒップホップ・120・シャッフル。{C['genre']}。鍵盤の早弾き: {'・'.join(C['runs'])}"
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={}, swing=min(C["sw"][1], 0.35), feel="laidback", human=0.36, kick=0.72)
import json as _j
_js = _j.load(open(sys.argv[1])); _js["swing"] = min(C["sw"][0], 0.7)
dm = _js.setdefault("drumMix", {}); dm.setdefault("snare", {})["level"] = 0.8; dm.setdefault("hat", {})["level"] = 0.72; dm.setdefault("crash", {})["level"] = 0.7   # 人間「ドラムの音が少しだけ大きい」
_j.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
