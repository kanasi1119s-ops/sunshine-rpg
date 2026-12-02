import json
import copy
# HUMMING RELAY（vt3）の作り直しで使う部品（2026-11-11）。決まりは docs/sound/vt3-remake-plan.md。
# 人間「全部完成度高めて。同じ感じにならないように。音の深み、スケール、空間、しゃくり、ビブラート。細部まで細かく。
#   特にギターは音の作り方も演奏の仕方もプロ仕様に」「電子系音源は Kawaii future bass 系に」
# どれも「使う曲だけ・曲ごとに値を決めて」呼ぶ（全曲に同じ処理をかけない）。台本の finish() のあとで、書き出した JSON を書きかえる。
import sys, os, json, re, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../tools/composer'))
from vb25_lib import midi, nm, voice, chord_pcs
from strum_groove import Groove, Lanes

TAKES = {   # GuitarSet（本物のギタリストの伴奏の録音データ）。ジャンルごとに、テンポの近い演奏から揺れ方を借りる
    "funk": ["00_Funk2-119-G_comp", "01_Funk2-119-G_comp", "02_Funk2-119-G_comp", "03_Funk2-119-G_comp", "00_Funk1-114-Ab_comp", "01_Funk1-114-Ab_comp",
             "04_Funk2-119-G_comp", "05_Funk2-119-G_comp", "02_Funk1-114-Ab_comp", "03_Funk3-112-C#_comp", "00_Funk3-112-C#_comp"],
    "funk_slow": ["00_Funk1-97-C_comp", "01_Funk1-97-C_comp", "02_Funk1-97-C_comp", "00_Funk3-98-A_comp", "01_Funk3-98-A_comp", "00_Funk2-108-Eb_comp", "01_Funk2-108-Eb_comp"],
}


def rests(r):
    """長い休みは 16 拍ずつに分ける（1つの休みは 16 拍まで）"""
    out = []
    while r > 16 + 1e-6: out.append("R:16"); r -= 16
    if r > 1e-4: out.append(f"R:{r:.4f}")
    return out


def load(path): return json.load(open(path))
def save(path, js): json.dump(js, open(path, "w"), ensure_ascii=False)


# ---------------------------------------------------------------- 歌
def vocal_polish(path, S, vib, scoop=0.6, slash=0.9, vib_min_beats=1.0, vib_start=0.42, auto=0.6, breaths=0.5, head_fade=0.05, **more):
    """歌の細かい歌い方を、曲ごとに決めた値にする。
    vib: {場面の名前 か 種類: ビブラートの深さ（セント）}。場面の中は同じ深さ（場面の境目でだけ変わる）。
    scoop: 句の頭のしゃくり（半音）。slash: 「/」をつけた音のしゃくり（半音）。プロの目安 0.5〜1.0。
    vib_min_beats: ビブラートをかける音の最短の長さ（拍）。vib_start: 音の長さの何割からかけ始めるか。"""
    js = load(path); main = js["vocals"][0]
    spb = 60.0 / S.bpm
    vm = []
    for n_, b0, L_, k_ in S.scenes:
        v = vib.get(n_, vib.get(k_, 24))
        vm += [[b0 * S.beats, v], [(b0 + L_) * S.beats - 0.01, v]]
    main.update(vibratoMap=vm, scoop=scoop, slashScoop=slash, vibMinSec=round(vib_min_beats * spb * 0.98, 3), vibStart=vib_start, auto=auto,
                breaths=breaths, hiClean=0.8, breathy=0.0, declick=1.0, headFade=head_fade)
    main.update(more)
    save(path, js)
    print(f"  歌い方: しゃくり {scoop}/{slash} 半音・ビブラートは {vib_min_beats} 拍以上の音の後ろ {round((1 - vib_start) * 100)}%・深さ {sorted(set(v for _, v in vm))} セント")


def remark(path, S, fn):
    """歌の1音ずつの印（/ しゃくり・~ ビブラート・! 強く・? 弱く・\\ フォール）を、曲ごとの決まり fn で付け直す。
    fn(info) → 印の文字列（None なら今のまま）。info: {"scene","kind","bar","pos"（小節の中の拍）,"len"（拍）,"midi","kana","head","tail","prev","mark"}"""
    js = load(path); main = js["vocals"][0]; B = S.beats
    sec = {}
    for n_, b0, L_, k_ in S.scenes:
        for bb in range(b0, b0 + L_): sec[bb] = (n_, k_)
    toks = main["notes"].split(); ev = []; t = 0.0
    for i, tok in enumerate(toks):
        L = float(tok.split(":")[1]); m = re.match(r"^([A-G][b#]?-?\d)([^:]*):([0-9.]+):(.+)$", tok)
        ev.append((i, t, L, m)); t += L
    notes = [e for e in ev if e[3]]
    n = 0
    for j, (i, t, L, m) in enumerate(notes):
        prev = notes[j - 1] if j else None; nxt = notes[j + 1] if j + 1 < len(notes) else None
        head = prev is None or t - (prev[1] + prev[2]) > 0.4
        tail = nxt is None or nxt[1] - (t + L) > 0.4
        bar = min(int(t // B + 1e-6), S.nb - 1); sc = sec.get(bar, ("", ""))
        info = {"scene": sc[0], "kind": sc[1], "bar": bar, "pos": t - bar * B, "len": L, "midi": midi(m.group(1)), "kana": m.group(4), "head": head, "tail": tail,
                "prev": midi(prev[3].group(1)) if (prev and not head) else None, "mark": m.group(2)}
        mk = fn(info)
        if mk is not None and mk != m.group(2):
            toks[i] = f"{m.group(1)}{mk}:{m.group(3)}:{m.group(4)}"; n += 1
    main["notes"] = " ".join(toks); save(path, js)
    print(f"  歌の印を付け直した: {n} 音")


def harmony(path, S, spans, steps=2, vol=0.4, lowest=55, shift=0, **more):
    """サビなどに、下のハモリ（音階で steps 段下。2＝3度下）を足す。spans: [(場面の名前, 始まりの小節（場面の中）, 終わりの小節, Key)]
    ビブラートの深さと速さを本線と変え、やわらかい声を多めに混ぜる（2つの声が溶けすぎない）"""
    js = load(path); main = js["vocals"][0]; rng = []
    for name, a, b, key in spans:
        bs = S.sc(name); b = len(bs) if b is None else b
        pcs = sorted({(midi(key.mel(f"{d}:1", oct=4).split(":")[0]) + shift) % 12 for d in range(1, 8)})   # shift: 書き出しで全体を移す半音（歌の音はもう移っている）
        rng.append(((bs[0] + a) * S.beats, (bs[0] + b) * S.beats, pcs))
    out = []; t = 0.0; cnt = 0
    for tok in main["notes"].split():
        m = re.match(r"^([A-G][b#]?-?\d)([^:]*):([0-9.]+):(.+)$", tok); L_ = float(tok.split(":")[1])
        hit = [x for x in rng if x[0] - 1e-6 <= t < x[1]] if m else []
        if m and hit:
            q = midi(m.group(1)); k = 0
            while k < steps:
                q -= 1
                if q % 12 in hit[0][2]: k += 1
            mk = m.group(2).replace("/", "").replace("!", "")
            if q >= lowest: out.append(f"{nm(q)}{mk}:{m.group(3)}:{m.group(4)}"); cnt += 1
            else: out.append(f"R:{m.group(3)}")
        else: out.append(f"R:{L_:g}")
        t += L_
    harm = dict(main)
    harm.update({"notes": " ".join(out), "volume": vol, "pan": 0, "vibrato": 20, "vibratoRate": 5.9, "vibratoMap": [], "blend": {"voice": "teto-soft", "amount": 0.45},
                 "reverb": 0.26, "dynamics": [], "consonant": 1.2, "breaths": 0.0})
    harm.update(more)
    js["vocals"].append(harm); save(path, js)
    print(f"  ハモリ（{steps} 段下）: {cnt} 音")


# ---------------------------------------------------------------- テトの声の種類（2026-11-11 人間「テトボイス5種類ぐらい用意して欲しい」）
# 曲や場面に合わせて選ぶ。teto_voice(path, "smooth") で、その曲の歌（とハモリ）の声を切りかえる。数字は細かく直してよい（出発点）。
_EQ_CLEAR = [["peak", 220, 0.8, 3], ["peak", 1600, 1.2, 2], ["peak", 2000, 2.0, 9], ["hshelf", 6500, 0.7, 10]]
TETO_VOICES = {
    # 1 クリア: これまでの標準。透き通って少しアニメ声寄り・一字一字はっきり。ポップス・ロック全般
    "clear": {"voice": "teto", "blend": {"voice": "teto-soft", "amount": 0.22}, "formant": 1.075, "breathy": 0.0, "consonant": 1.6, "air": 4.0, "eq": _EQ_CLEAR, "deess": -3.0,
              "vibratoRate": 5.3, "glide": 1.0, "legato": 0.0},
    # 2 なめらか: 滑らか音源。音と音がつながる・子音はやわらかめ。バラード・シティポップ・R&B
    "smooth": {"voice": "teto-smooth", "blend": {"voice": "teto-soft", "amount": 0.15}, "formant": 1.05, "breathy": 0.05, "consonant": 1.25, "air": 3.5,
               "eq": [["peak", 220, 0.8, 2], ["peak", 1600, 1.2, 2], ["peak", 2000, 2.0, 6], ["hshelf", 6500, 0.7, 8]], "deess": -3.0, "vibratoRate": 5.0, "glide": 1.5, "legato": 0.03},
    # 3 ウィスパー: 弱音源を多く・息まじり・近くでそっと歌う。静かな Aメロ・夜の曲・チル
    "whisper": {"voice": "teto", "blend": {"voice": "teto-soft", "amount": 0.75}, "formant": 1.04, "breathy": 0.35, "consonant": 1.2, "air": 5.0,
                "eq": [["peak", 220, 0.8, 1], ["peak", 2000, 2.0, 5], ["hshelf", 6500, 0.7, 9]], "deess": -4.0, "vibratoRate": 4.9, "glide": 1.3, "legato": 0.02},
    # 4 キュート: 幼く明るい・子音くっきり・揺れは浅く速い。カワイイ・フューチャーベース、アイドルポップ、元気な曲
    "cute": {"voice": "teto", "blend": {"voice": "teto-soft", "amount": 0.12}, "formant": 1.13, "breathy": 0.0, "consonant": 1.85, "air": 4.5,
             "eq": [["peak", 220, 0.8, 1], ["peak", 1600, 1.2, 2], ["peak", 2600, 2.0, 8], ["hshelf", 6500, 0.7, 10]], "deess": -3.0, "vibratoRate": 6.0, "glide": 0.9, "legato": 0.0},
    # 5 クール: 少し大人っぽく落ち着いた声・滑らか音源を半分・高い成分は控えめ。ジャズ、トリップホップ、ロックの低い Aメロ
    "cool": {"voice": "teto", "blend": {"voice": "teto-smooth", "amount": 0.5}, "formant": 0.975, "breathy": 0.08, "consonant": 1.35, "air": 2.5,
             "eq": [["peak", 250, 0.8, 3], ["peak", 1400, 1.2, 2], ["peak", 2000, 2.0, 5], ["hshelf", 6500, 0.7, 6]], "deess": -3.0, "vibratoRate": 5.0, "glide": 1.2, "legato": 0.015},
}
TETO_VOICE_NAMES = {"clear": "クリア", "smooth": "なめらか", "whisper": "ウィスパー", "cute": "キュート", "cool": "クール"}


def teto_voice(path, name, which=None, **more):
    """曲の歌の声を、TETO_VOICES の種類に切りかえる。which: 何番目の歌か（None＝全部。0＝本線だけ）。more で個別に上書き"""
    js = load(path)
    for i, v in enumerate(js.get("vocals", [])):
        if which is not None and i != which: continue
        v.update(copy.deepcopy(TETO_VOICES[name])); v.update(more)
    save(path, js); print(f"  テトの声: {TETO_VOICE_NAMES[name]}")


def voice_by_scene(path, S, plan, default="clear", which=0, tweak=None):
    """場面ごとにテトの声の種類を変える（2026-11-11 人間「1.3.4 を主体に曲に反映しましょう」＝クリア・ウィスパー・キュートを主体に）。
    plan: {場面の名前 か 種類(verse/pre/chorus…): 声の名前}。歌を声の種類ごとの歌に分け、ほかの場面は休みにする（声ごとに別々に合成される）。
    tweak: {声の名前: {上書きする設定}}。ハモリ・チョップ（2番目より後ろの歌）はそのまま"""
    js = load(path); main = js["vocals"][which]; per = {}
    t = 0.0
    for tok in main["notes"].split():
        L_ = float(tok.split(":")[1]); b = min(S.nb - 1, int((t + 1e-6) // S.beats)); n, i, L, k = S.scene_of(b)
        name = plan.get(n, plan.get(k, default))
        for nm_ in set(list(per.keys()) + [name]): per.setdefault(nm_, [])
        for nm_, lst in per.items():
            while sum(x[1] for x in lst) < t - 1e-6: lst.append(("R", t - sum(x[1] for x in lst)))     # あとから出てきた声は、そこまで休み
            lst.append((tok, L_) if nm_ == name or tok.startswith("R:") else ("R", L_))
        t += L_
    outs = []
    for nm_, lst in per.items():
        toks = []; acc = 0.0
        for tok, L_ in lst:
            if tok == "R" or tok.startswith("R:"): acc += L_; continue
            if acc > 1e-6: toks.extend(rests(acc)); acc = 0.0
            toks.append(tok)
        if acc > 1e-6: toks.extend(rests(acc))
        v = copy.deepcopy(main); v.update(copy.deepcopy(TETO_VOICES[nm_])); v.update((tweak or {}).get(nm_, {})); v["notes"] = " ".join(toks); outs.append(v)
        print(f"  テトの声 {TETO_VOICE_NAMES[nm_]}: {sum(1 for x in lst if x[0] != 'R' and not x[0].startswith('R:'))} 音")
    js["vocals"] = js["vocals"][:which] + outs + js["vocals"][which + 1:]; save(path, js)


def chops(path, S, bars, vol=0.3, pan=0.25, shift=0, **more):
    """ボーカルチョップ（2026-11-11 人間が調べた「ブルーアーカイブの曲でよく使われる要素」）: テトの声で、短い音を切って音程をつけて鳴らす（歌詞の意味はない「や・は・あ・ら」など）。
    bars: {小節の番号: "E4:0.5:や R:0.25 E4:0.25:や ..."}（その小節の拍の合計ぶん書く。足りないぶんは休み）。音源は配らないので、音源（SF3）にはせず歌の声としてその場で合成する。
    揺らさない・息つぎなし・子音を強め。shift: 書き出しで全体を移す半音
    2026-12-03: more に chopFx を渡すと、チョップらしく加工できる（例: chopFx={"pitch": 12, "gate": 0.8}＝1オクターブ上の高い声、{"stutter": 0.125}＝32分で頭をくり返す、
    {"reverse": True, "crush": 0.35}＝逆再生＋ざらざら）。見本は /mnt/user-data/outputs/kfb-new/29 テトのボーカルチョップ（見本・仮）.mp3"""
    js = load(path); main = js["vocals"][0]; out = []; cnt = 0
    for b in range(S.nb):
        t = 0.0
        for tok in bars.get(b, "").split():
            q = tok.split(":"); L_ = float(q[1]); t += L_
            if q[0] == "R": out.append(f"R:{L_:g}")
            else: out.append(f"{nm(midi(q[0]) + shift)}:{L_:g}:{q[2]}"); cnt += 1
        if S.beats - t > 1e-6: out.extend(rests(S.beats - t))
    ch = dict(main)
    ch.update({"notes": " ".join(out), "volume": vol, "pan": pan, "vibrato": 0, "vibratoMap": [], "reverb": 0.3, "dynamics": [], "consonant": 1.3, "breaths": 0.0, "auto": 0, "scoop": 0})
    ch.update(more); js["vocals"].append(ch); save(path, js)
    print(f"  ボーカルチョップ: {cnt} 音")


# ---------------------------------------------------------------- ギター
GT_BASE = {"instrument": "distGuitar", "di": "emily", "sustain": 1.3, "release": 0.12, "chorus": 0, "humanPitch": 0, "noScoop": True, "stringNoise": True,
           "humanTiming": 0, "double": False, "powerChord": False}
RIGS = {
    # ファンクのカッティング（ストラトの中間の位置の音をねらう）: コンプで粒をそろえる → クリーンのアンプ（歪ませない）→ 低い所を切り、
    #   2.4kHz のはじく音を少し出し、7kHz から丸める → 小さな部屋。コーラスなし
    "funk_cut": {"amp": "funk", "ampDrive": 0.12, "fx": [
        {"type": "compressor", "threshold": -22, "ratio": 4, "attack": 0.008, "release": 0.12},
        {"type": "filter", "kind": "highpass", "freq": 190, "q": 0.7},
        {"type": "eq", "low": -2, "mid": 2.0, "midHz": 2400, "high": 0},
        {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.6},
        {"type": "room", "mix": 0.1}]},
    # ファンクの単音（「チキチキ」と歩く1本の線）: 少しだけ太く、やまびこなし
    # シティポップ・ネオソウルのカッティング（セミアコ寄りの丸いクリーン）: ゆるいコンプ → J-POP のクリーン → 6.5kHz から丸める → 部屋と短い板の残響
    # ★ 使わない（2026-11-12 人間「ポコポコ」「ファンファファファーン」「ギターっぽい音ではなかった」「他の曲にもやって欲しくない」。docs/sound/banned-sounds.md）
    "city_cut": {"di": "gretsch", "amp": "jpopClean", "ampDrive": 0.1, "fx": [
        {"type": "compressor", "threshold": -20, "ratio": 3, "attack": 0.012, "release": 0.15},
        {"type": "filter", "kind": "highpass", "freq": 170, "q": 0.7},
        {"type": "eq", "low": -1.5, "mid": 1.5, "midHz": 2000, "high": 0},
        {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6},
        {"type": "room", "mix": 0.12}]},
    # クリーンのアルペジオ（音を伸ばして重ねる）: コンプは弱く、明るさを少し残し、板の残響を長めに
    "clean_arp": {"di": "shiny", "amp": "jpopClean", "ampDrive": 0.06, "sustain": 1.8, "release": 0.3, "fx": [
        {"type": "compressor", "threshold": -18, "ratio": 2.5, "attack": 0.02, "release": 0.2},
        {"type": "filter", "kind": "highpass", "freq": 150, "q": 0.7},
        {"type": "eq", "low": -1, "mid": 0, "midHz": 1200, "high": 1.5},
        {"type": "filter", "kind": "lowpass", "freq": 8000, "q": 0.6},
        {"type": "plate", "mix": 0.18}]},
    # ネオソウル・R&B の合いの手（ハムバッカーのフロントの丸い音）: コンプ → クリーン → 900Hz を少し出し、5.2kHz から丸める → 板の残響
    "soul_clean": {"di": "hofner", "amp": "jpopClean", "ampDrive": 0.08, "sustain": 1.5, "release": 0.25, "fx": [
        {"type": "compressor", "threshold": -20, "ratio": 3.5, "attack": 0.01, "release": 0.18},
        {"type": "filter", "kind": "highpass", "freq": 160, "q": 0.7},
        {"type": "eq", "low": -1, "mid": 1.2, "midHz": 900, "high": -1},
        {"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.6},
        {"type": "plate", "mix": 0.16}]},
    # スカの裏打ち（「ンチャ」の上向きの短い音）: 明るいクリーン・短く切る・低い所は切る・小さな部屋
    "ska_up": {"di": "emily", "amp": "funk", "ampDrive": 0.14, "sustain": 0.6, "release": 0.06, "fx": [
        {"type": "compressor", "threshold": -22, "ratio": 4, "attack": 0.005, "release": 0.08},
        {"type": "filter", "kind": "highpass", "freq": 240, "q": 0.7},
        {"type": "eq", "low": -3, "mid": 2.5, "midHz": 2800, "high": 1},
        {"type": "filter", "kind": "lowpass", "freq": 7500, "q": 0.6},
        {"type": "room", "mix": 0.1}]},
    # 明るい単音の線（ハイライフ・タッピング・マスロックのクリーン）: 粒をそろえるコンプ → 明るいクリーン → 2.5kHz を出す → 小さな部屋
    "bright_line": {"di": "emily", "amp": "jpopClean", "ampDrive": 0.1, "sustain": 1.0, "release": 0.15, "fx": [
        {"type": "compressor", "threshold": -22, "ratio": 4, "attack": 0.006, "release": 0.1},
        {"type": "filter", "kind": "highpass", "freq": 200, "q": 0.7},
        {"type": "eq", "low": -2, "mid": 2.0, "midHz": 2500, "high": 1},
        {"type": "filter", "kind": "lowpass", "freq": 8000, "q": 0.6},
        {"type": "room", "mix": 0.1}]},
    "funk_line": {"amp": "funk", "ampDrive": 0.18, "fx": [
        {"type": "compressor", "threshold": -24, "ratio": 5, "attack": 0.006, "release": 0.1},
        {"type": "filter", "kind": "highpass", "freq": 220, "q": 0.7},
        {"type": "eq", "low": -2, "mid": 2.5, "midHz": 1500, "high": -1},
        {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6},
        {"type": "room", "mix": 0.08}]},
}


class GuitarRig:
    """1本のギター。弦ごとの線（Lanes）にためて、最後に DI ギターのパート（弦ごと）にする"""
    def __init__(self, S, role, rig, pan, vol, style="funk", seed=1, amount=0.85, **over):
        self.S = S; self.role = role; self.pan = pan; self.vol = vol; self.lanes = Lanes()
        self.g = Groove(seed=seed, amount=amount, takes=TAKES[style]); self.spec = dict(RIGS[rig]); self.spec.update(over)

    def bar(self, b, pat, vo, vo_next=None, vel=1.0):
        S = self.S
        self.lanes.add(self.g.bar(b, pat, vo, vo_next or vo, S.bpm, vel), chord_change=(b == 0 or S.chords[b] != S.chords[b - 1]))

    def stop(self, b): self.lanes.stop_at(b * self.S.beats)

    def parts(self):
        total = self.S.nb * self.S.beats; self.lanes.stop_at(total); out = []
        for st, n_ in enumerate(self.lanes.notes(total)):
            if not n_: continue
            p = copy.deepcopy(GT_BASE); p.update(self.spec); p.update(role=f"{self.role}・弦{st + 1}", pan=self.pan, volume=self.vol, notes=n_); out.append(p)
        return out


def top4(ch, center=64, prev=None):
    """高い4本の弦（4〜1弦）で押さえる和音。低い2本は弾かない（ファンク・シティポップのカッティングの押さえ方）"""
    v = sorted(voice(ch.split("|")[0].split("/")[0], center, 4, prev))
    return [None, None] + [nm(x) for x in v]


def line_part(S, role, rig, pan, vol, bars, shift=0, seed=5, jitter=0.01, **over):
    """DI ギターで弾く1本の線（アルペジオ・単音のリフ・リード）。bars: {小節の番号: "A3:0.5 C4:0.5 R:1 ..."}（その小節ぶん。足りなければ休み）。
    出だしを少し揺らし（jitter 拍）、強さも少し揺らす。音名のうしろに %強さ を書けばそれを使う"""
    import random as _r
    rr = _r.Random(seed); toks = []; cur = 0.0
    for b in sorted(bars):
        t = b * S.beats
        for tok in bars[b].split():
            q = tok.split(":"); L_ = float(q[1].split("%")[0])
            if q[0] != "R":
                st = max(cur, t + rr.uniform(-jitter, jitter)); vel = int(q[1].split("%")[1]) if "%" in q[1] else int(86 + rr.uniform(-8, 8))
                if st > cur + 1e-4: toks.extend(rests(st - cur))
                d = max(0.08, t + L_ - st); toks.append(f"{nm(midi(q[0]) + shift)}:{d:.4f}%{vel}"); cur = st + d
            t += L_
    tot = S.nb * S.beats
    if tot > cur + 1e-4: toks.extend(rests(tot - cur))
    p = copy.deepcopy(GT_BASE); p.update(RIGS[rig]); p.update(over); p.update(role=role, pan=pan, volume=vol, notes=" ".join(toks)); return p


def active_bars(path, prefix):
    """役の名前が prefix で始まるパートが鳴っている小節の番号（元の曲がどこでそのギターを弾いていたか）"""
    js = load(path); B = js.get("beats", 4); out = set()
    for p in js["parts"]:
        if not p.get("role", "").startswith(prefix): continue
        t = 0.0
        for tok in p["notes"].split():
            L_ = float(re.match(r"[0-9.]+", tok.split(":")[1]).group(0))
            if not tok.startswith("R"): out.update(range(int((t + 1e-6) // B), int((t + L_ - 1e-6) // B) + 1))
            t += L_
    return sorted(out)


def bar_voicing(js, prefix, b, beats=4):
    """元の曲で、役の名前が prefix で始まるパートたちが、その小節の頭で鳴らしていた音（MIDI・低い順）。かき鳴らしに作り直すときの押さえ方に使う"""
    out = []
    for p in js["parts"]:
        if not p.get("role", "").startswith(prefix): continue
        t = 0.0
        for tok in p["notes"].split():
            L_ = float(re.match(r"[0-9.]+", tok.split(":")[1]).group(0))
            if not tok.startswith("R") and t < (b + 1) * beats - 1e-6 and t + L_ > b * beats + 1e-6:
                out.append(midi(re.match(r"[A-G][b#]?-?\d", tok).group(0))); break
            t += L_
    return sorted(set(out))


def restrum(path, S, prefix, pan, pat_fn, seed=2, lag=0.012):
    """元の曲の、役の名前が prefix で始まる和音のパート（歪みのギターなど）を、同じ小節・同じ押さえ方のまま、型 pat_fn(場面, 場面の中の番号, 終わりの小節か, 小節) でかき鳴らし直す。
    音色（元のパートの設定）はそのまま。作ったパートを返す（add_parts の drop で元のパートを消すこと）"""
    js = load(path); spec = next(dict((k, v) for k, v in p.items() if k != "notes") for p in js["parts"] if p.get("role", "").startswith(prefix))
    ab = active_bars(path, prefix); bars = {}
    for b in ab:
        v = bar_voicing(js, prefix, b, S.beats)
        if not v: continue
        n, i, L, k = S.scene_of(b); bars[b] = (v, pat_fn(n, i, (b + 1) not in ab, b))
    return strum_parts(S, prefix, spec, pan, spec["volume"], bars, seed=seed, lag=lag)


def strum_parts(S, role, spec, pan, vol, bars, shift=0, seed=2, lag=0.012, human=0.008):
    """和音をかき鳴らすパート（歪みのギター・アコギなど、DI でない楽器）。bars: {小節: (音の番号のリスト（低い順・MIDI）, 型)}。
    型は16分×16文字: D＝強い下ろし・d＝下ろし・u＝上げ（弱く・高い弦から）・m＝短く切る・. と -＝前の音を伸ばす（次に弾くまで鳴る）・_＝音を止める。
    声部ごとのパートのリストを返す（下ろしは低い弦から、上げは高い弦から、少しずつずらして鳴らす）"""
    import random as _r
    rr = _r.Random(seed); nv = max(len(v[0]) for v in bars.values()); ev = [[] for _ in range(nv)]
    for b in sorted(bars):
        notes, pat = bars[b]; pat = (pat + "." * 16)[:16]; n = len(notes)
        for q, c in enumerate(pat):
            if c in ".-_": continue
            e = q + 1
            while e < 16 and pat[e] in ".-": e += 1          # 次に弾くまで鳴らしつづける（止めたい所は _）
            dur = (e - q) * 0.25 * (0.5 if c == "m" else 0.96); t0 = b * S.beats + q * 0.25 + rr.uniform(-human, human)
            vel = {"D": 104, "d": 88, "u": 72, "m": 80}[c] + rr.uniform(-5, 5)
            for j in range(n):
                if c == "u" and j < n - 2 and n > 2: continue                       # 上げは高い2本だけ
                k = (n - 1 - j) if c == "u" else j
                ev[j].append((max(0.0, t0 + lag * k), notes[j] + shift, max(0.08, dur - lag * k), int(vel - (0 if c != "u" else 4))))
    out = []
    for j in range(nv):
        toks = []; cur = 0.0
        for t, m_, d, v in sorted(ev[j]):
            if t < cur: d -= (cur - t); t = cur
            if d < 0.05: continue
            if t > cur + 1e-4: toks.extend(rests(t - cur))
            toks.append(f"{nm(m_)}:{d:.4f}%{v}"); cur = t + d
        tot = S.nb * S.beats
        if tot > cur + 1e-4: toks.extend(rests(tot - cur))
        p = copy.deepcopy(spec); p.update(role=f"{role}{j + 1}", pan=pan, volume=vol, notes=" ".join(toks)); out.append(p)
    return out


def pad_part(S, role, patch, bars, vol, pan=0, reverb=0.3, instrument="lead", **more):
    """シンセ・効果音のパートを1つ足す。bars: {小節の番号: "音:拍 ..."}"""
    toks = []; cur = 0.0
    for b in sorted(bars):
        t0 = b * S.beats
        if t0 > cur + 1e-6: toks.extend(rests(t0 - cur)); cur = t0
        L_ = sum(float(t.split(":")[1].split("%")[0]) for t in bars[b].split()); toks.append(bars[b]); cur += L_
    tot = S.nb * S.beats
    if tot > cur + 1e-6: toks.extend(rests(tot - cur))
    p = {"role": role, "instrument": instrument, "patch": patch, "notes": " ".join(toks), "volume": vol, "pan": pan, "reverb": reverb}; p.update(more); return p


def std_mark(scoop_kinds=("chorus",), jump=5, minlen=0.75, plain=()):
    """歌の印の決まり（remark に渡す）。scoop_kinds の場面では、2小節ごとの句の頭と、大きく跳んで伸ばす音を下からすくう。plain の場面は揺らさない"""
    def fn(x):
        mk = x["mark"].replace("/", "")
        if x["kind"] in scoop_kinds or x["scene"] in scoop_kinds:
            if x["head"] and x["pos"] < 1.01 and x["bar"] % 2 == 0: mk += "/"
            elif x["prev"] is not None and x["midi"] - x["prev"] >= jump and x["len"] >= minlen: mk += "/"
        elif x["prev"] is not None and x["midi"] - x["prev"] >= jump + 2 and x["len"] >= 1.0: mk += "/"
        if x["scene"] in plain or x["kind"] in plain: mk = mk.replace("~", "").replace("/", "")
        return mk
    return fn


def to_di(path, S, prefix, rig, pan=None, vol=None, role=None, mid=86, spread=9, seed=5, **over):
    """元の曲の、1本の線のギター（役の名前が prefix で始まる・標準音源）を、同じ音のまま DI ギター（録音のギターをアンプとエフェクターに通す音）に替える。
    1音ずつ強さを揺らす。元のパートは消す"""
    import random as _r
    js = load(path); rr = _r.Random(seed); out = []; keep = []
    for p in js["parts"]:
        if not p.get("role", "").startswith(prefix): keep.append(p); continue
        q = copy.deepcopy(GT_BASE); q.update(RIGS[rig]); q.update(over)
        q.update(role=role or p["role"], pan=p.get("pan", 0) if pan is None else pan, volume=p.get("volume", 0.06) if vol is None else vol,
                 notes=" ".join(t if t.startswith("R") or "%" in t else f"{t}%{int(mid + rr.uniform(-spread, spread))}" for t in p["notes"].split()))
        if "barGain" in p: q["barGain"] = p["barGain"]
        out.append(q)
    js["parts"] = keep + out; save(path, js); print(f"  DI ギターに替えた（{prefix}）: {len(out)}")


def humanize(path, match, mid=84, down=12, up=10, seed=6):
    """役の名前に match を含むパートの音の強さを、1音ずつ少し揺らす（指で弾く・たたく人の、音ごとの強さのちがい）。もう強さが書いてある音はそのまま"""
    import random as _r
    js = load(path); rr = _r.Random(seed); n = 0
    for p in js["parts"]:
        if match in p.get("role", ""):
            p["notes"] = " ".join(t if t.startswith("R") or "%" in t else f"{t}%{int(mid + rr.uniform(-down, up))}" for t in p["notes"].split()); n += 1
    save(path, js); print(f"  強さを揺らした（{match}）: {n}")


def final_gain(path, gains):
    """場面ごとの仕上げの大きさ（dB）。仕上げのいちばん最後に、歌も伴奏もいっしょに上げ下げする（v3_finish.sh が .gain を読む）。
    測ってから決める: サビ1 < サビ2 < 最後のサビ、Aメロ・Bメロ・間奏はサビより下、前奏は小さすぎない（最初の Aメロより 4dB 以上小さくしない）"""
    json.dump(gains, open(path + ".gain", "w"), ensure_ascii=False); print("  仕上げの大きさ:", gains)
    # 2026-11-17 人間「前奏のタッピングが急激に小さい音になる」「今後絶対にやらないように」: 場面の変わり目で全体を 1.5dB より大きく下げると、
    #   鳴りつづけている楽器が急に小さく聞こえる。下がる変わり目を知らせる（楽器が入れかわる場面でなければ、パートの音量で作り直す）
    try:
        secs = json.load(open(path + ".secs")); nm_ = [s_["name"] for s_ in secs]
        for a_, b_ in zip(nm_, nm_[1:]):
            d_ = gains.get(b_, 0.0) - gains.get(a_, 0.0)
            if d_ < -1.5 and not b_.startswith("_"): print(f"  ★ 仕上げの大きさが下がる変わり目: {a_} → {b_}  {d_:+.1f}dB（鳴りつづける楽器があるなら、パートの音量で作る）")
    except Exception: pass


def set_parts(path, match, **kw):
    """役の名前に match を含むパートの設定を書きかえる（例: ベースに sustain=1.15）"""
    js = load(path); n = 0
    for p in js["parts"]:
        if match in p.get("role", ""): p.update(kw); n += 1
    save(path, js); print(f"  設定を変えた（{match}）: {n}")


def add_parts(path, parts, drop=None):
    js = load(path)
    if drop: js["parts"] = [p for p in js["parts"] if not drop(p)]
    js["parts"] += parts; save(path, js)
    print(f"  パートを足した: {len(parts)}")


def scene_gain(path, S, gains, only=None):
    """場面ごとの大きさ（サビがいちばん大きく聞こえるように、測ってから決める）。only: パートを選ぶ関数"""
    js = load(path)
    for p in js["parts"]:
        if only and not only(p): continue
        g = p.get("barGain", [1] * S.nb)
        g = list(g) + [1] * (S.nb - len(g))
        for b in range(S.nb): g[b] = round(min(2.0, g[b] * gains.get(S.scene_of(b)[0], 1.0)), 4)
        p["barGain"] = g
    save(path, js)


def backing(path, ratio=0.9):
    """歌入りの版で、声以外（伴奏・ドラム全部）の音量を ratio 倍にする（2026-11-13 人間「声以外のバック音量0.9ぐらいにしようか」）。歌の大きさは変えない"""
    js = load(path)
    for p in js["parts"]: p["volume"] = round(p.get("volume", 0.1) * ratio, 4)
    save(path, js); print(f"  伴奏の音量を {ratio} 倍にした: {len(js['parts'])} パート")


def sing_ends(path, S, min_rest=1.0, keep=0.5, max_len=2.0, human=0.8, release=1.0, decay=4.0, throw=0.35):
    """歌の「余韻」と「音程の動き」を人の歌に近づける（2026-11-17 人間「歌の余韻とか音程が素人っぽく」）。使う曲だけ。
    測ってわかったこと（tools/vt3/vocal_shape.py・tools/song-analyzer/vocal_perf.py）:
      ・句の終わりが、どの音も同じ 0.1 秒で切れていた ・句の最後の音が短い（16 は中央値 0.34 秒）
      ・音程がまっすぐすぎる（音の中のゆれ 7〜10 セント。お手本の人の歌は 17〜34）・音が変わったあとの行きすぎが 7〜10%（お手本は 25〜36%）
    やること:
      1. 句の最後の音のあとに min_rest 拍以上の休みがあれば、休みを keep 拍だけ残して、最後の音を max_len 拍までのばす（主旋律とハモリ。声のチョップはそのまま）
      2. 歌声の設定: endRelease（のばした音ほど長く、句ごとに違う長さで消える）・endDecay（最後の音の後ろ半分をだんだん小さく）・
         humanPitch（行きすぎと、音の中のこまかいゆれ）・throw（主旋律だけ。句の最後の音にテンポに合ったやまびこ）
    返すもの: のばした音の数"""
    js = load(path); cnt = 0
    import math
    keep = max(keep, round(0.26 / (60.0 / float(js["bpm"])) * 4) / 4)     # 息をつぐ間として、0.26 秒くらいの休みは残す（速い曲では拍にすると長くなる）
    min_rest = max(min_rest, keep + 0.25)
    for vi, v in enumerate(js.get("vocals", [])):
        if float(v.get("auto", 0) or 0) == 0 and float(v.get("vibrato", 0) or 0) == 0: continue      # 声のチョップ
        tk = v["notes"].split(); i = 0
        while i < len(tk):
            q = tk[i].split(":")
            if q[0] != "R" and float(q[1]) < max_len:
                j = i + 1; rs = 0.0
                while j < len(tk) and tk[j].startswith("R:"): rs += float(tk[j].split(":")[1]); j += 1
                if j > i + 1 and rs >= min_rest - 1e-6:
                    add = min(rs - keep, max_len - float(q[1]))
                    if add > 1e-6:
                        q[1] = f"{float(q[1]) + add:g}"; tk[i] = ":".join(q); tk[i + 1:j] = [f"R:{rs - add:g}"]; cnt += 1 if vi == 0 else 0
            i += 1
        v["notes"] = " ".join(tk)
        v["endRelease"] = release; v["endDecay"] = decay; v["humanPitch"] = human if vi == 0 else human * 0.5
        if vi == 0 and throw > 0: v["throw"] = throw
    save(path, js); return cnt
