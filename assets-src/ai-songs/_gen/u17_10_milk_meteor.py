# U17-10「ミルク色の流星群」（仮）Milky Meteor Shower — ピアノだけの曲（30秒）。
# 2026-12-18 直し: 盛り上げの頭で前奏より 3dB 小さくなっていたので、和音・左手・分散を強くした（急に小さくしない）
# 2026-12-18 人間「同じ感じてピアノ早弾き系をkawaiiフューチャーベースっぽさだけ出して、ピアノオンリーで弾いてください」→（表）→「30秒でいいです。」
#   「同じ感じ」＝最初で最後（BGM）と同じ: ピアノだけ（Salamander）・歌なし・曲の効果音なし。
# 物語: 終電の窓から見える街の明かりが、流れ星のように後ろへ流れていく。ひとりで帰る夜なのに、少しうれしくなる。
# 165・イ長調・20小節（約30秒）。始まり（高い和音3つ）→ 前奏（左手のポンプ）→ 盛り上げ（3・3・2）→ ドロップ（32分のゆらし・オクターブの弾み）→ トンネル（高い単音だけ）→ 終わり（和音3つ・最後の音を長く）
# Kawaii future bass らしさをピアノだけで: 7th・9th・add9 の和音／左手を短く弾いてすぐ離す（シンセが息をするポンプ）／
#   和音の前に32分で下から駆け上がる「シュワッ」（シンセの音程が上がる代わり）／ドロップは和音を32分で細かくゆらす（ゆれるシンセの代わり）。
#   ゆらしの強さは、拍の頭で弱く・拍の終わりへ向かって強く（サイドチェインでへこんで戻る形）。
from kp10_lib import *
import os as _os, sys as _sys, re as _re
from expr_lib import mark, chain, LONG_DIM, RUN_LEGATO
BPM = 165
S = Song("99", "u17-10-milk-meteor", "ミルク色の流星群（仮）", "Milky Meteor Shower", BPM, 4, "A", "major", "ピアノだけ・Kawaii future bass の弾き方（165・イ長調・30秒）")
S.kit = "electro"; S.flags = S.flags + " --piano salamander --space room --space-wet 0.08"
KA = Key("A", "major")
CH = [("始まり", "intro", ["Amaj9"]), ("前奏", "intro", ["Dmaj9", "E6", "C#m7", "F#m9"]), ("盛り上げ", "build", ["Bm9", "C#m7", "Dmaj7", "E7sus4"]),
      ("ドロップ", "drop", ["Dmaj9", "E6", "C#m7", "F#m9", "Bm9", "E6", "C#7", "E7sus4"]), ("トンネル", "break", ["F#m9"]), ("終わり", "outro", ["Dmaj9", "Amaj9"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 16 + 4 - 0 and S.nb == 20, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

PFX = lambda hp: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": 0.24, "size": 3.0, "tone": -0.1, "predelay": 25, "lowcut": 300}]
PT = lambda name, pan, hp=120, ht=0.35: S.track(name, "piano", volume=0.15, pan=pan, reverb=0.0, fx=PFX(hp), humanTiming=ht)
PR = PT("ピアノ（右手の旋律）", 0.1)
PO = PT("ピアノ（右手の旋律・オクターブ下）", 0.06)
PA = [PT(f"ピアノ（右手のゆらし{i + 1}）", (0.16, 0.12)[i], ht=0.2) for i in range(2)]
PC = [PT(f"ピアノ（右手の和音{i + 1}）", (0.14, 0.08, 0.02)[i], ht=0.25) for i in range(3)]
PL = [PT(f"ピアノ（左手{i + 1}）", (-0.12, -0.08)[i], hp=35) for i in range(2)]
def ev(tr, t, L, note, vel): tr.ev.append((t, L, f"{N(note) if isinstance(note, int) else note}:{L:g}%{max(1, min(127, int(round(vel))))}"))
def bpc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def lo(b, base=33): return base + ((bpc(S.chords[b]) - base) % 12)                     # 左手の根音（A1〜G#2）
def tones(b, center, n=4): return sorted(voice(S.chords[b], center, n))
SCALE = sorted({(PCX["A"] + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)})
def swoosh(b, beat, n, top, v):
    """シュワッ: 32分で調の音を下から top まで駆け上がる（シンセの音程が上がる代わり）。だんだん強く"""
    notes = [x for x in range(top - 30, top + 1) if x % 12 in SCALE][-n:]
    for k, x in enumerate(notes): ev(PR, b * 4 + beat + k * 0.125, 0.125, x, v * (0.45 + 0.55 * k / (n - 1)))
def pump_lh(b, v, hits=(0, 4, 8, 12)):
    """左手のポンプ: オクターブを短く弾いてすぐ離す（16分の長さ）。1拍めと3拍めを強く"""
    r = lo(b)
    for st in hits:
        k = 1.0 if st in (0, 8) else 0.84
        ev(PL[0], b * 4 + st * 0.25, 0.25, r, v * k); ev(PL[1], b * 4 + st * 0.25, 0.25, r + 12, v * k * 0.8)
def offbeat(b, v, center=72):
    """右手の和音を8分の裏で。裏に向かってふくらむ（へこんで戻る）"""
    t3 = tones(b, center, 3)
    for q in range(4):
        for j, tr in enumerate(PC): ev(tr, b * 4 + q + 0.5, 0.4, t3[j], v * (0.9 if q % 2 else 1.0) - 3 * j)
def stab(b, pat, v, center=74, L=None):
    t3 = tones(b, center, 3); i = 0
    while i < 16:
        if pat[i] in "Xxo":
            n = 1
            while i + n < 16 and pat[i + n] == "-": n += 1
            for j, tr in enumerate(PC): ev(tr, b * 4 + i * 0.25, L or n * 0.25, t3[j], v * {"X": 1.12, "x": 1.0, "o": 0.66}[pat[i]] - 3 * j)
            i += n
        else: i += 1
def trem(b, v, center=76, upto=4.0):
    """ドロップ: 和音を32分で細かくゆらす（下の2音と上の2音を交互に）。拍の頭で弱く、拍の終わりへ強く（ポンプ）。3・3・2 の頭はもう一段強く"""
    t4 = tones(b, center, 4); k = 0
    while k * 0.125 < upto - 1e-6:
        pr = (t4[0], t4[2]) if k % 2 == 0 else (t4[1], t4[3]); ph = (k % 8) / 7
        acc = 1.12 if k in (0, 12, 24) else 1.0
        for j, x in enumerate(pr): ev(PA[j], b * 4 + k * 0.125, 0.125, x, v * (0.5 + 0.42 * ph) * acc - 2 * j)
        k += 1
def bounce(b, v):
    """ドロップの左手: オクターブが 3・3・2 で弾み、あいだに5度を短く"""
    r = lo(b)
    for st, L, k in ((0, 0.5, 1.0), (3, 0.25, 0.7), (6, 0.5, 0.92), (8, 0.25, 0.66), (10, 0.25, 0.8), (12, 0.5, 0.95), (15, 0.25, 0.7)):
        ev(PL[0], b * 4 + st * 0.25, L, r, v * k); ev(PL[1], b * 4 + st * 0.25, L, r + (12 if st in (0, 6, 12) else 7), v * k * 0.78)
def mel(tr, b, s, oct=4, v=80, ob=None):
    toks = s.split(); mk = [("!" if x.endswith("!") else "?" if x.endswith("?") else "") for x in toks]
    out = KA.mel(" ".join(x.rstrip("!?") for x in toks), oct=oct).split(); t = b * 4; tot = 0
    for x, m in zip(out, mk):
        nm, L = x.split(":")[0], float(x.split(":")[1]); tot += L
        if nm != "R":
            vv = v * (1.2 if m == "!" else 0.62 if m == "?" else 1)
            tr.ev.append((t, L, f"{nm}:{L:g}%{int(min(127, vv))}"))
            if ob is not None:
                mm = _re.match(r"([A-G][#b]?)(-?\d+)$", nm); ob.ev.append((t, L, f"{mm[1]}{int(mm[2]) - 1}:{L:g}%{int(min(127, vv * 0.72))}"))
        t += L
    assert abs(tot - 4) < 0.01, (s, tot)
# フック（1＝A4）: 16分の裏で跳ねて、高い所で止まる。2小節め は下から上へ。4小節めは3連符で上ってのばす
HK = ["3':0.5! 2':0.25 1':0.25 R:0.25 6:0.25 1':0.5 2':0.75! 1':0.25 6:0.5 5:0.5",
      "6:0.75! 5:0.25 3:0.5 5:0.5 6:0.25? 1':0.25 2':0.5 3':1!",
      "3':0.5! 2':0.25 1':0.25 R:0.25 6:0.25 1':0.5 2':0.75! 3':0.25 5':0.5 3':0.5",
      "2':1.5! 1':0.25 6:0.25 1':0.333 2':0.333 3':0.334 2':1"]

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "始まり":                                                  # 発車のベルのかわりに、高い所の和音を3つ（だんだん強く）→ 4拍めで左手が入る
        for k, (bt, v) in enumerate(((0, 58), (1.5, 66), (3, 74))):
            for j, x in enumerate(tones(b, 88, 3)): ev(PC[j], b * 4 + bt, 1.5 if k < 2 else 1.0, x, v - 3 * j)
        swoosh(b, 3.0, 8, 81, 70)
    elif n == "前奏":                                                  # 左手のポンプ・右手の和音は8分の裏・フック
        pump_lh(b, 76); offbeat(b, 58); mel(PR, b, HK[i], 4, 78, PO if i >= 2 else None)
    elif n == "盛り上げ":                                              # 3・3・2 で和音を食い込ませ、だんだん手数を増やす → 最後の2拍で2オクターブの「シュワッ」
        stab(b, "X-----x-----x---" if i < 2 else "X--x--x--x--x-x-", 80 + 3 * i)
        pump_lh(b, 78 + 2 * i, (0, 6, 12) if i < 2 else (0, 4, 6, 8, 10, 12, 14))
        t4 = tones(b, 70, 4)
        if i < 3:
            for st in range(16):
                ev(PA[st % 2], b * 4 + st * 0.25, 0.25, (t4 + [t4[0] + 12])[(0, 2, 1, 3, 4, 3, 1, 2)[st % 8]], (64 + 4 * i) * (0.7 + 0.3 * (st % 4 == 2)))
        else:
            mel(PR, b, "2':1! R:1 R:2", 4, 82)
            swoosh(b, 2.0, 16, 88, 88)
            for st in range(8): ev(PL[st % 2], b * 4 + st * 0.5, 0.25, lo(b) + (0, 12)[st % 2], 60 + 4 * st)
    elif n == "ドロップ":                                              # いちばんの早弾き: 32分のゆらし・オクターブの弾み・フックをオクターブで
        last_bar = i == 7
        trem(b, 82 if i < 4 else 90, upto=3.0 if i == 3 else 4.0)
        bounce(b, 88)
        mel(PR, b, HK[i % 4] if not last_bar else "3':0.5! 2':0.25 1':0.25 6:0.25 5:0.25 3:0.25 2:0.25 1:2!", 4, 92 if i < 4 else 98, PO)
        stab(b, "X.........x....." if i % 2 == 0 else "X.....x.........", 82)
        if i == 3: swoosh(b, 3.0, 8, 86, 86)                                            # 後半の前にもう一度「シュワッ」
    elif n == "トンネル":                                              # 一瞬まっくら: 高い単音だけ（ペダルで残る）
        mel(PR, b, "R:0.5 5':0.5? R:1 3':0.5? R:0.5 2':1", 4, 60)
    elif n == "終わり":                                                # 始まりの和音3つを少しゆっくり → 最後の和音と高い音を長く残す
        if i == 0:
            for k, (bt, v) in enumerate(((0, 70), (2, 62))):
                for j, x in enumerate(tones(b, 86, 3)): ev(PC[j], b * 4 + bt, 2, x, v - 3 * j)
            ev(PL[0], b * 4, 4, lo(b), 62); ev(PL[1], b * 4, 4, lo(b) + 7, 48)
        else:
            for j, x in enumerate(tones(b, 80, 3)): ev(PC[j], b * 4, 4, x, 64 - 3 * j)
            ev(PL[0], b * 4, 4, lo(b), 66); ev(PL[1], b * 4, 4, lo(b) + 12, 52)
            mel(PR, b, "5':4", 4, 58)

# 楽器の表情（2026-12-17 決まり）: 旋律はつなぐ音と、のばしながら小さくする音。和音の長い音は小さくしていく
mark(PR, chain(RUN_LEGATO, LONG_DIM))
for tr in PC: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.25 else "")
mark(PL[0], lambda e: ">" if e["L"] >= 2 else "")
S.fade_out = 0
S.desc = ("仮: ピアノだけの曲（30秒）。Kawaii future bass の弾き方（7th・9th の和音・左手のポンプ・32分の駆け上がり・32分のゆらし）をピアノだけで。165・イ長調。"
          "終電の窓に流れる街の明かりの曲。ピアノは Salamander Grand Piano（Alexander Holm）")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save
path = _sys.argv[1]
js = load(path)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["grooveFeel"] = "tight"; js["human"] = 0.3
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("instrument") not in ("kick", "snare", "hihat", "crash", "tom") and p_.get("patch") != "kfbSineLead"]
save(path, js)
