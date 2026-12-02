# CC 06「雨の日の金魚」（3回め・下書きの音が土台・仮）— インスト（声なし）。キュートコア × Kawaii future bass（はねる16分）。110・変イ長調。約4分9秒。
# 2026-12-02 人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」／「ボカロは入れないで」。土台は cc4_lib.py。
# 主役: FM の電子ピアノ（右手の旋律と、16分の2音の重ね）。その曲だけの音: ガラスのエレピ（水の輪・こたえる音）。
# 芯: かわいい × 過激＝ 雷: 一瞬だけ、つぶれた（ビットクラッシュの）キックとスネア、電子ピアノのグリッチ、サブが落ちる。
#     KFB のドロップ＝ 半分の速さ、DX の切り和音＋拍で開け閉めするスーパーソウ（雨）、浅いポンプ、ドロップ前の1拍休み。
#     こたえる音＝ ガラスのエレピが、FM の電子ピアノの句にこたえる。サビは Dbmaj9 → Dbm6（Ⅳ → Ⅳm）。
#     この曲だけ＝ 「水の輪」: 金魚がはねる所で、ガラスのエレピの1音が3連のやまびこで広がって消える。
# 形: くじ（form_dice.py --skeleton 10604 262 110 --min-chorus 2）。フック3つのうち2つを KFB のドロップにした。
#   始まり＝電子ピアノの1句だけ（雨つぶ。2小節を前に足した。くじは「ベースだけ」だが CC04 と同じ）／終わり＝新しい旋律を最後に1回だけ（4小節足した）。
# 物語: 雨の日、窓辺の金魚鉢をながめている。金魚がはねるたびに水の輪が広がる。雷が鳴り、やがて雨がやんで日が差す。
from cc4_lib import *
VOCAL = False

S = Song("99", "kingyo", "雨の日の金魚（仮）", "Goldfish on a Rainy Day", 110, 4, "Ab", "major", "キュートコア × Kawaii future bass（下書きの音・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.24; S.flags = S.flags + " --space room --space-wet 0.12"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Dbmaj9", "Dbm6", "Abmaj9", "Fm9", "Bbm9", "Cm7", "Dbmaj9", "Eb7sus4"]
HOOK = ["Fm9", "Dbmaj9", "Bbm9", "Eb6"]; B = ["Bbm9", "Cm7", "Dbmaj9", "Dbm6", "Abmaj9", "Eb7sus4"]
NEW = ["Bbm9", "Cm7", "Dbmaj9", "Ebsus4", "Emaj7", "Eb7sus4"]; A = ["Abmaj9", "Fm9", "Dbmaj7#11", "Eb6"]
OTHER = ["Fm9", "Em7", "Ebm7", "Ab7", "Dbmaj9", "Dbm6", "Cm7", "Bmaj7"]
scene("ぽつぽつ", 2, "intro", ["Fm9", "Eb7sus4"])        # 電子ピアノの1句だけ
scene("金魚鉢", 8, "interlude", HOOK)                    # フック
scene("窓辺", 10, "bridge", B + B[:4])                   # B 低い→跳ぶ
scene("水の輪ドロップ", 10, "drop", HOOK)                # フック → ドロップ1
scene("ゆっくり泳ぐ", 8, "chorus", SABI)                 # サビ まん中から（芯の旋律）
scene("金魚鉢2", 12, "chorus", SABI + SABI[:4])          # サビ 食って入る
scene("エレピのソロ", 8, "solo", HOOK)                   # ソロ
scene("雷の水の輪", 8, "drop", HOOK)                     # フック → ドロップ2（雷）
scene("雨の音", 12, "verse", NEW + NEW)                  # 新しい歌 2小節の句
scene("どしゃぶり", 6, "verse", A + A[:2])               # A（倍の速さ）まん中から
scene("くもり空", 12, "chorus", OTHER + OTHER[:4])       # サビ（別の和音）下りてくる
scene("雨がやむ", 8, "verse", NEW + NEW[:2])             # 新しい歌 食って入る
scene("日が差す", 6, "verse", A + A[:2])                 # A 連打→跳ぶ
scene("晴れ", 4, "outro", ["Dbmaj9", "Eb6", "Fm9", "Abmaj9"])   # 新しい旋律を1回だけ
SCL = {8, 10, 0, 1, 3, 5, 7}
D = S.drumkit(); LY = Lyrics(S)
BS = Base(S, use=("epr", "epl", "cut", "pad", "bass", "saw"))
SAWR = BS.SAW
for t in SAWR: t.spec["fx"] = t.spec.get("fx", []) + [{"type": "syncfilter", "beats": 0.5, "depth": 0.7, "freq": 1300}]   # 雨: 拍で開け閉め
RING = S.track("水の輪（ガラスのエレピ・3連のやまびこ）", "lead", patch="kfbGlassEp", volume=0.045, mono=True, pan=-0.26, reverb=0.4, fx=[LP(5600), {"type": "delay", "beats": 0.333333, "mix": 0.38, "feedback": 0.55}])
ANS = answer_track(S, "こたえる音（ガラスのエレピ）", "kfbGlassEp", 0.05, 0.24, 0.26, [LP(5800), DL(0.75, 0.14, 0.22)])
EPC = S.track("雷の電子ピアノ（ビットクラッシュ）", "keys", patch="surgeKeysFmEPiano135", volume=0.045, mono=True, pan=0.0, reverb=0.14, fx=[{"type": "bitcrusher", "bits": 5}, {"type": "tubescreamer", "gain": 14}, LP(5000)])
CK, CS = crush_tracks(S, 0.12, 0.1, bits=5)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.042, 0.1, 0.34), FXT("効果音2（しずく・泡・きらめき）", 0.04, -0.15, 0.34)])
CH = {}

def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
BWALK = (("x-----x--x------", "0 7 4"), ("x--x-----x--x-..", "0 0 4 7"), ("x-------x--x----", "0 7 6"), ("x--x--x-----x---", "0 4 7 a"))   # この曲のベース（はねる）
def bass(b, k): BS.bass(b, *BWALK[k % 4], SCL)
def ripple(b, at=1.0):                                    # 水の輪
    ts = tones(b, 76, 88); a = ts[-1] if ts else 84
    RING.bar(b, (f"R:{at:g} " if at else "") + f"{N(a)}:{4 - at:g}"); FXB.add(b, at, "drop", 0.5)
def thunder(b, at=3.0):                                   # 雷
    CK.bar(b, f"R:{at:g} x:{4 - at:g}"); CS.bar(b, f"R:{at:g} " + lane16("xxxx", min(1.0, 4 - at)) + (f" R:{4 - at - 1:g}" if 4 - at - 1 > 1e-6 else ""))
    EPC.bar(b, f"R:{at:g} " + glitch(N(tones(b, 70, 82)[-1]), 4 - at, (2, 4, 8))); FXB.add(b, at, "glitch", min(1, 4 - at)); FXB.add(b, at, "subdrop", min(1, 4 - at))

THEME = ["Ab5:0.5 F5:0.25 R:0.25 C5:0.5 Eb5:0.5 F5:1 R:0.5 Ab5:0.5", "E5:0.75 Db5:0.25 R:0.5 Bb4:0.5 Ab4:1 R:0.5 Bb4:0.5",
         "C5:0.5 Eb5:0.25 R:0.25 G5:0.5 Bb5:0.5 Ab5:1 R:0.5 G5:0.5", "F5:2 R:0.5 G5:0.25 Ab5:0.25 C6:1",
         "Bb5:0.5 Ab5:0.25 R:0.25 F5:0.5 Db5:0.5 C5:1 R:0.5 Db5:0.5", "Eb5:0.75 G5:0.25 R:0.5 Bb5:0.5 G5:1 R:0.5 Eb5:0.5",
         "F5:0.5 Ab5:0.5 R:0.25 C6:0.25 Ab5:0.5 F5:1 R:0.5 Eb5:0.5", "Bb4:1.5 Db5:0.5 Eb5:2"]
def theme(b, k): BS.EPR[0].bar(b, THEME[k % 8])
def ph(b, pat, steps_, lo=64, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    BS.EPR[0].bar(b, grid(pat, lambda i: max(60, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 84))))
ST = {   # この曲の句（はねる16分に、しずくのように）
 "跳ぶ": [("x.x.......xx-x--", "-3 -2 3 2 1"), ("...x.x..x-------", "0 1 3"), ("x.x.......xx-x--", "-2 -1 4 3 2"), ("x-------....x...", "2 1")],
 "まん中": [("........xx.x----", "0 1 2"), ("x-------xx.x----", "3 2 1 2"), ("........xx.x-x--", "1 2 4 3"), ("x-----------....", "3")],
 "食う": [("x---xx.x..x-----", "2 1 0 1 2"), ("--..xx.x--------", "2 1 0"), ("x---xx.x..x-----", "3 2 1 2 4"), ("--..x-----------", "3")],
 "2小節": [("x.xx..x.........", "0 1 2 3"), ("xx.x--x---------", "4 3 2 3")],
 "倍": [("xxxx.xxx.x.x----", "0 1 2 3 4 3 2 1 2"), ("xxxx.xxx--------", "4 3 2 1 0 1"), ("x-----------....", "2")],
 "下りる": [("xx.xx.xx.x--x---", "6 5 4 3 2 1 0"), ("x---xx.x--------", "4 3 2 1"), ("xx.xx.xx.x--x---", "5 4 3 2 1 0 -1"), ("x-------x-......", "1 0")],
 "連打": [("x.x.x.x...xx-x--", "1 1 1 1 5 4"), ("x---xx.x--------", "4 3 2 1"), ("x.x.x.x...xx-x--", "0 0 0 0 4 3"), ("x-------xx.x....", "3 2 1")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 64, off)
def answer(b, i):                                         # ガラスのエレピがこたえる
    vs = tones(b, 72, 88); CH[b] = f"R:2.25 {N(vs[-1])}:0.25 R:0.5 {N(vs[-2])}:0.5 {N(vs[-3])}:0.5" if i % 2 == 0 else f"R:2.75 {N(vs[-2])}:0.25 {N(vs[-1])}:1"
LAST = {0: "F5:1 Ab5:0.5 C6:0.5 Bb5:2", 1: "G5:1 Bb5:0.5 Eb5:0.5 F5:2", 2: "Ab5:0.5 G5:0.5 F5:0.5 Eb5:0.5 C5:2", 3: "Eb5:4"}   # 最後に1回だけの新しい旋律

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ぽつぽつ":                                     # 始まり: 電子ピアノの1句だけ（雨つぶ）
        BS.EPR[0].bar(b, ("C5:0.25 R:0.75 Ab5:0.25 R:0.5 F5:0.25 R:0.25 Eb5:0.5 C5:1 R:0.25", "Bb4:0.5 R:0.25 Db5:0.25 Eb5:0.5 R:0.5 Ab5:1.5 R:0.5")[i])
        if i == 1: FXB.add(b, 3, "drop", 1)
    elif n == "金魚鉢":                                      # フック: はねる16分、電子ピアノの2音の重ね、水の輪
        dr(D, b, "bounce", i, crash_=i % 4 == 0, fill="short" if i % 4 == 3 else None); BS.sub(b, "x-------x-------"); bass(b, i); BS.lh(b, i)
        BS.dyads(b, ("x..x..x...x.xx..", "x.x...x..x..x.x.")[i % 2], 64, 84, shine=82, k=i)
        if i % 4 == 2: ripple(b, 1.0)
        if i % 2 == 1: answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 1.5); BS.pad(b, 64)
        if last: break_crumble(D, b, i)
    elif n in ("水の輪ドロップ", "雷の水の輪"):                # ドロップ（KFB）: 半分の速さ、切り和音＋雨のスーパーソウ、水の輪。ドロップ2は雷
        dr(D, b, "half", i, crash_=i % 4 == 0, fill="toms" if last else None); BS.sub(b, "X-..X-..X-..X-.."); bass(b, i + 1); BS.lh(b, i)
        BS.cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70); BS.saw(b, "x-------x-..x---" if i % 2 else "x-------x-------")
        if i % 2 == 1: ripple(b, 2.0)
        else: answer(b, i)
        if n == "雷の水の輪" and i in (3, 6): thunder(b, 3.0)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
    elif n in ("ゆっくり泳ぐ", "金魚鉢2", "くもり空"):          # サビ: はねる16分、FM の電子ピアノの芯の旋律、ガラスのエレピがこたえる
        if n == "ゆっくり泳ぐ": put_bar(D, b, {"k": "X.......x.......", "s": "........X.......", "h": "x...x...x...x...", "t": NO, "c": ("C" if i == 0 else ".") + NO[1:]}); BS.sub(b); BS.saw(b, "x---------------", 58)
        else: dr(D, b, "bounce", i + 1, crash_=i % 4 == 0, fill="cresc" if last else None); BS.sub(b, "x-------x-------"); bass(b, i); BS.cut(b, "x.x...x.x.x...x.", 70)
        BS.lh(b, i)
        if n != "くもり空" and i < 8: theme(b, i)
        else: line(b, {"ゆっくり泳ぐ": "まん中", "金魚鉢2": "食う", "くもり空": "下りる"}[n], i, off=1)
        if i % 2 == 1: answer(b, i)
        if i % 4 == 2: ripple(b, 1.0)
        if n == "くもり空" and i == 7: thunder(b, 3.0)
        if i == 0: FXB.add(b, 0, "impact", 1.5); BS.pad(b, 64)
    elif n == "窓辺":                                         # B: 3・3・2 を弱く、電子ピアノの2音の重ね
        dr(D, b, "tres", i, crash_=i == 0); BS.sub(b); bass(b, i + 2); BS.lh(b, i); BS.pad(b, 63) if i % 4 == 0 else None
        line(b, "跳ぶ", i, off=0)
        if i % 3 == 2: ripple(b, 2.0)
        if last: FXB.add(b, 0, "up", 4)
    elif n == "エレピのソロ":                                 # ソロ: 電子ピアノの2音の重ねが細かく
        dr(D, b, "funk", i, crash_=i == 0); BS.sub(b, "x-------x-------"); bass(b, i); BS.cut(b, "x.x...x.x.x...x.", 70)
        BS.dyads(b, "x.xx.xx.xx.x" + ("x.xx" if i % 2 else "x..."), 64, 84, shine=82, k=i)
        if i % 2 == 1: answer(b, i)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "up", 1)
    elif n in ("雨の音", "雨がやむ", "どしゃぶり", "日が差す"):   # 新しい歌・A
        dr(D, b, "bounce" if n != "どしゃぶり" else "funk", i + 2, crash_=i % 8 == 0, fill="short" if i % 4 == 3 else None); BS.sub(b, "x-------x-------"); bass(b, i); BS.lh(b, i)
        line(b, {"雨の音": "2小節", "雨がやむ": "食う", "どしゃぶり": "倍", "日が差す": "連打"}[n], i, off=1)
        if i % 2 == 1 and n != "どしゃぶり": BS.dyads(b, "....x.....x..x..", 64, 84, k=i)
        if i % 4 == 3: ripple(b, 2.0)
        if n == "雨がやむ": BS.pad(b, 64) if i % 2 == 0 else None
        if last: break_crumble(D, b, i)
    elif n == "晴れ":                                          # 終わり: それまで1度も出てこない旋律を1回だけ → 最後の1音
        BS.EPR[0].bar(b, LAST[i]); BS.lh(b, i); BS.pad(b, 64); BS.sub(b)
        if i < L - 1: dr(D, b, "soft", i, crash_=i == 0)
        else: put_bar(D, b, {"k": "X" + NO[1:], "s": NO, "h": NO, "t": NO, "c": "C" + NO[1:]}); RING.bar(b, "R:1 Eb6:3"); FXB.add(b, 0, "kira", 1)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。キュートコア × Kawaii future bass（はねる16分・110・変イ長調・約4分9秒）。下書きのままの音（FM と DX の電子ピアノ・Naked のドラム）が土台。"
          "雨の日、窓辺の金魚鉢をながめる物語。FM の電子ピアノの旋律と16分の2音の重ねに、ガラスのエレピがこたえる。1音が3連のやまびこで広がる「水の輪」。"
          "雷は一瞬だけつぶれたドラムと電子ピアノのグリッチ。電子ピアノの1句で始まり、最後に新しい旋律を1回だけ鳴らして終わる。形はくじ（種 10604）")
put_answers(ANS, CH)
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ぽつぽつ": 4.0, "窓辺": 1.4, "ゆっくり泳ぐ": 1.6, "晴れ": 1.6}, swing=0.3, feel="laidback", human=0.36)
from cc_fix import fix as _fix; _fix(sys.argv[1])
