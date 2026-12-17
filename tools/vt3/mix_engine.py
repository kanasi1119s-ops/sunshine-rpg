#!/usr/bin/env python3
"""ミックスの処理（2026-12-15）。人間「ミックスダウンのやり方のクオリティ上げるために学習してこよう」。
これまでのミックスダウン（mixdown.py）は「パートごとの大きさ（dB）」を決めるだけだった。
調べたプロのやり方（docs/sound/mixdown-learning.md）から、大きさ以外の処理を足す:

  1. いらない低音を切る（ハイパス）… 和音・パッド・リードの低い所はベースとキックの場所。役ごとに 90〜160Hz で切る
  2. 低中域のこもり取り … 200〜500Hz が自分の中域より 6dB 以上大きいパートだけ、300Hz 付近を少しけずる
  3. キックが鳴った瞬間だけ、ベースの低い所（180Hz より下）を少し下げる（帯域を分けたサイドチェイン）
  4. 歌が鳴っている間だけ、伴奏の 1〜4kHz（歌の言葉が聞こえる帯域）を少しへこませる（ダイナミック EQ）
  5. ドラムのバス・コンプ（のり付け）… アタック遅め・リリース短めで、2〜3dB だけ。アタックを通すのでパンチは残る
  6. 全体のバス・コンプ（のり付け）… 2:1・アタック 30ms・リリース 200ms・100Hz より下は検出に使わない。1〜2dB だけ

使い方:
  python3 tools/vt3/mix_engine.py stems <曲.stems.json> <出力.wav> --gains '{"guitar":-1}' [--cfg 設定.json] [--report 記録.txt]
      … 1〜5 をしてステムを足した伴奏を書く（歌は入れない。歌は sing.py mix がこれまでどおり入れる）
  python3 tools/vt3/mix_engine.py bus <wav> [--cfg 設定.json] [--report 記録.txt]   … 6 をその場でかける
設定は DEFAULT の値を JSON で上書きできる（つまみの細かさ: dB は 0.1、Hz は 1、ms は 1）。
"""
import json, sys, os, argparse, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve

DEFAULT = {
    "hpf": {"guitar": 90, "keys": 100, "piano": 90, "pad": 150, "lead": 140, "fx": 200, "vocal": 0, "bass": 0, "drums": 0, "other": 80},
    "lowmid_cut_max_db": 3.0,          # 2: 低中域をけずる最大
    "lowmid_over_db": 6.0,             #    自分の中域よりこれ以上大きいときだけ
    "kick_duck_db": 3.0,               # 3: キックの瞬間にベースの低い所を下げる最大
    "kick_duck_hz": 180, "kick_duck_attack_ms": 1, "kick_duck_release_ms": 45,
    "vocal_carve_db": 2.5,             # 4: 歌のあいだ伴奏の 1〜4kHz を下げる最大
    "vocal_carve_lo": 1000, "vocal_carve_hi": 4000, "vocal_carve_attack_ms": 10, "vocal_carve_release_ms": 200,
    "drum_bus": {"ratio": 3.0, "attack_ms": 30, "release_ms": 120, "target_gr_db": 2.5},
    # 7（ためし・2026-12-16 人間「ドラムにラウド感あるエフェクトかけてみて欲しい。試しにね。」）: mix が 0 なら何もしない
    "drum_loud": {"mix": 0.0, "crush_ratio": 8.0, "crush_attack_ms": 2, "crush_release_ms": 60, "crush_gr_db": 10.0,
                  "drive": 2.2, "low_db": 3.0, "low_hz": 80, "high_db": 3.0, "high_hz": 7000, "room_mix": 0.35, "room_s": 0.45},
    "mix_bus": {"ratio": 2.0, "attack_ms": 30, "release_ms": 200, "target_gr_db": 1.5, "sc_hpf": 100},
    # 8（2026-12-17 人間「ミックスダウン、まだそこにあるってレベルなの。そこに存在感があるレベルに調整出来るようになって欲しい。」）
    #   大きさを上げずに「前に出る・太い・はっきり」させる。調べたこと（docs/sound/mixdown-learning.md「存在感」）:
    #   ・並列のコンプ（強くつぶした音を、元に少し混ぜる）… 小さい所が持ち上がり、音が途切れず太く・近く聞こえる。アタックは元のまま残る
    #   ・帯域をしぼった並列のサチュレーション（倍音を足す）… 中高域に倍音が増え、同じ大きさでも前に出る。耳が痛くならないよう帯域と量をしぼる
    #   ・ベースの倍音 … 低い所だけを歪ませて 200Hz より上の倍音だけを足す。小さなスピーカーでもベースの音程が聞こえる
    #   ・前後（奥行き）… 前に出す役（主役・歌）は乾いたまま、後ろの役（パッド）は高域を少し落とす。大きさ・明るさ・響きの3つで前後が決まる
    #   ・アタック（トランジェント）… 和音のはじく音・ドラムの頭を少し強めると、輪郭がはっきりする
    "presence": {
        "on": 1,
        "par_comp": {"keys": 0.22, "lead": 0.28, "guitar": 0.25, "piano": 0.18, "pad": 0.12, "bass": 0.25, "drums": 0.0, "fx": 0.0, "other": 0.12},
        "par_comp_ratio": 8.0, "par_comp_attack_ms": 3, "par_comp_release_ms": 80, "par_comp_gr_db": 10.0,
        "sat": {"keys": 0.18, "lead": 0.25, "guitar": 0.15, "piano": 0.12, "pad": 0.08, "fx": 0.0, "other": 0.1},
        "sat_lo": 700, "sat_hi": 5000, "sat_drive": 2.5,
        "bass_harm": 0.22, "bass_harm_lp": 160, "bass_harm_hp": 220, "bass_harm_drive": 3.0,
        "transient": {"keys": 2.0, "drums": 2.5, "piano": 1.5},          # dB（アタックを強める最大）
        "transient_fast_ms": 1, "transient_slow_ms": 25,
        "back_lpf": {"pad": 9000},                                       # 後ろに置く役の高域を少し落とす（Hz・6dB/oct）
        "vocal": {"par_comp": 0.3, "sat": 0.15, "sat_lo": 800, "sat_hi": 3000, "presence_hz": 4500, "presence_db": 1.5, "air_hz": 11000, "air_db": 1.0},
    },
}

ROLES = {}                                                # 設定の "roles": {"ステムの key": "役"} で、役をじかに決められる
# 自作のシンセ（kfb〜）は全部 楽器 lead で鳴らすので、名前（音色）から役を決める（2026-12-16: サブベースが「主役」あつかいで 140Hz より下を切られ、低音がなくなった）
PATCH_ROLE = (("sub", "bass"), ("bass", "bass"), ("growl", "bass"), ("pad", "pad"), ("swell", "pad"), ("air", "pad"), ("sticker", "other"), ("fx", "fx"), ("star", "fx"), ("sparkle", "fx"),
              ("celesta", "keys"), ("bell", "keys"), ("musicbox", "keys"), ("toypiano", "keys"), ("keys", "keys"), ("pluck", "keys"), ("chord", "keys"), ("bend", "keys"), ("stab", "keys"), ("super", "keys"))
def role(key):
    if key in ROLES: return ROLES[key]
    k = key.lower()
    if k.startswith("lead-kfb"):
        for s_, r in PATCH_ROLE:
            if s_ in k[8:]: return r
    for r in ("drums", "bass", "vocal", "guitar", "piano", "keys", "pad", "lead", "fx"):
        if k.startswith(r) or k == r: return r
    return "other"

def merge(a, b):
    o = dict(a)
    for k, v in (b or {}).items(): o[k] = merge(o[k], v) if isinstance(v, dict) and isinstance(o.get(k), dict) else v
    return o

def db(x): return 20 * np.log10(np.maximum(x, 1e-9))

def env(x, sr, att_ms, rel_ms, hop_ms=1.0):
    """1ms ごとの大きさ（RMS）を、アタック・リリースで追いかける。返すのは (dB の列, 1こま の長さ)"""
    mono = x.mean(1) if x.ndim > 1 else x
    hop = max(1, int(sr * hop_ms / 1000)); m = len(mono) // hop
    r = np.sqrt((mono[: m * hop].reshape(m, hop) ** 2).mean(1) + 1e-12)
    a = np.exp(-hop_ms / max(att_ms, 0.01)); rr = np.exp(-hop_ms / max(rel_ms, 0.01))
    out = np.empty(m); e = r[0] if m else 0.0
    for i in range(m):                                   # 27 万こまほど。1 秒かからない
        v = r[i]; c = a if v > e else rr; e = c * e + (1 - c) * v; out[i] = e
    return db(out), hop

def to_samples(curve_db, hop, n):
    t = np.arange(len(curve_db)) * hop + hop / 2
    g = np.interp(np.arange(n), t, curve_db) if len(curve_db) else np.zeros(n)
    return (10 ** (g / 20)).astype(np.float32)[:, None]

def split(x, sr, lo=None, hi=None):
    """位相のずれない分け方（ゼロ位相）。band と、残り（x - band）を返す"""
    if lo and hi: s = butter(4, [lo, hi], "bp", fs=sr, output="sos")
    elif hi: s = butter(4, hi, "lp", fs=sr, output="sos")
    else: s = butter(4, lo, "hp", fs=sr, output="sos")
    b = sosfiltfilt(s, x, axis=0); return b, x - b

def peak_eq(x, sr, f0, gain_db, q=0.9):
    A = 10 ** (gain_db / 40); w = 2 * np.pi * f0 / sr; al = np.sin(w) / (2 * q)
    b = np.array([1 + al * A, -2 * np.cos(w), 1 - al * A]); a = np.array([1 + al / A, -2 * np.cos(w), 1 - al / A])
    sos = np.concatenate([b / a[0], a / a[0]])[None, :]
    return sosfilt(sos, x, axis=0)

def band_level(x, sr, lo, hi):
    b, _ = split(x, sr, lo, hi); e, _ = env(b, sr, 5, 5, hop_ms=50)
    a = e[e > -70]; a = a[a > a.max() - 20] if len(a) else a
    return float(10 * np.log10(np.mean(10 ** (a / 10)))) if len(a) else -99.0

def compress(x, sr, ratio, att, rel, target_gr, sc=None, sc_hpf=0, log=None, name=""):
    """フィードフォワードのコンプ。しきい値は「大きい所（上から 5%）で target_gr dB 下がる」ように決める"""
    k = sc if sc is not None else x
    if sc_hpf: k = sosfilt(butter(2, sc_hpf, "hp", fs=sr, output="sos"), k, axis=0)
    e, hop = env(k, sr, att, rel)
    act = e[e > e.max() - 30]
    if not len(act): return x
    hi = np.percentile(act, 95)
    thr = hi - target_gr / (1 - 1 / ratio)                 # 大きい所で target_gr dB 下がる
    gr = np.minimum(0, (thr - e) * (1 - 1 / ratio))
    if log is not None: log.append(f"{name}: {ratio}:1・アタック {att}ms・リリース {rel}ms・しきい値 {thr:.1f}dB → 大きい所で {-np.percentile(gr[e > e.max() - 30], 5):.1f}dB・平均 {-gr[e > e.max() - 30].mean():.1f}dB 下げた")
    y = x * to_samples(gr, hop, len(x))
    return y * 10 ** (-np.median(gr[e > e.max() - 30]) / 20)   # 下げた分のふだんの量だけ戻す（メイクアップ）

def par_comp(x, sr, mix, P, log=None, name=""):
    """並列のコンプ: 強くつぶした音を元に mix だけ混ぜる。混ぜたあと、元と同じ大きさ（RMS）にそろえる"""
    if mix <= 0: return x
    c = compress(x, sr, P["par_comp_ratio"], P["par_comp_attack_ms"], P["par_comp_release_ms"], P["par_comp_gr_db"])
    rd = lambda y: float(np.sqrt((y.astype(np.float64) ** 2).mean()) + 1e-12)
    c = c * (rd(x) / rd(c)); y = x + mix * c; y = y * (rd(x) / rd(y))
    if log is not None: log.append(f"{name}: 並列のコンプ（{P['par_comp_ratio']}:1 で {P['par_comp_gr_db']}dB つぶした音を {mix:.2f}）")
    return y.astype(np.float32)
def par_sat(x, sr, mix, lo, hi, drive, log=None, name=""):
    """帯域をしぼった並列のサチュレーション: lo〜hi Hz だけを tanh で歪ませ、倍音を足す（元の大きさにそろえる）"""
    if mix <= 0: return x
    b, _ = split(x, sr, lo, hi); pk = np.abs(b).max() + 1e-9
    h = np.tanh(drive * b / pk) * pk / np.tanh(drive) - b                    # 歪みで生まれた分（倍音）だけ
    h = sosfilt(butter(2, lo, "hp", fs=sr, output="sos"), h, axis=0)
    rd = lambda y: float(np.sqrt((y.astype(np.float64) ** 2).mean()) + 1e-12)
    y = x + mix * h * (rd(b) / (rd(h) + 1e-12)); y = y * (rd(x) / rd(y))
    if log is not None: log.append(f"{name}: 倍音を足した（{lo}〜{hi}Hz を歪ませ {mix:.2f}）")
    return y.astype(np.float32)
def transient(x, sr, amt_db, fast, slow, log=None, name=""):
    """アタックを強める: 速い追いかけと遅い追いかけの差（音の立ち上がり）の所だけ、最大 amt_db 上げる"""
    if amt_db <= 0: return x
    ef, hop = env(x, sr, fast, 60); es, _ = env(x, sr, slow, 60)
    d = np.clip(ef - es, 0, 6) / 6 * amt_db
    if log is not None: log.append(f"{name}: アタックを最大 {amt_db}dB 強めた")
    return (x * to_samples(d, hop, len(x))).astype(np.float32)
def presence(stems, sr, cfg, log):
    P = cfg["presence"]
    if not P.get("on"): return stems
    for k, x in list(stems.items()):
        r = role(k)
        if r == "bass":
            lo, _ = split(x, sr, hi=P["bass_harm_lp"]); pk = np.abs(lo).max() + 1e-9
            h = np.tanh(P["bass_harm_drive"] * lo / pk) * pk; h = sosfilt(butter(4, P["bass_harm_hp"], "hp", fs=sr, output="sos"), h, axis=0)
            rd = lambda y: float(np.sqrt((y.astype(np.float64) ** 2).mean()) + 1e-12)
            x = x + P["bass_harm"] * h * (rd(lo) / (rd(h) + 1e-12)) * 0.5; log.append(f"{k}: ベースの倍音（{P['bass_harm_lp']}Hz より下を歪ませ、{P['bass_harm_hp']}Hz より上だけ {P['bass_harm']}）")
        x = transient(x, sr, P["transient"].get(r, 0), P["transient_fast_ms"], P["transient_slow_ms"], log, k)
        x = par_comp(x, sr, P["par_comp"].get(r, 0), P, log, k)
        x = par_sat(x, sr, P["sat"].get(r, 0), P["sat_lo"], P["sat_hi"], P["sat_drive"], log, k)
        if r in P["back_lpf"]: x = sosfilt(butter(1, P["back_lpf"][r], "lp", fs=sr, output="sos"), x, axis=0).astype(np.float32); log.append(f"{k}: 後ろに置く（{P['back_lpf'][r]}Hz より上を少し落とす）")
        stems[k] = x.astype(np.float32)
    return stems

def cmd_vocal(a):
    """歌の存在感: 並列のコンプ・言葉の帯域の倍音・はっきりさせる帯域（4.5kHz）と空気感（11kHz）を少し。別のファイルに書く"""
    cfg = merge(DEFAULT, json.load(open(a.cfg)) if a.cfg else {}); P = cfg["presence"]; V = P["vocal"]; log = []
    x, sr = sf.read(a.wav, dtype="float32", always_2d=True)
    if P.get("on"):
        x = par_comp(x, sr, V["par_comp"], P, log, "歌")
        x = par_sat(x, sr, V["sat"], V["sat_lo"], V["sat_hi"], P["sat_drive"], log, "歌")
        x = peak_eq(x, sr, V["presence_hz"], V["presence_db"], 0.8)
        A = 10 ** (V["air_db"] / 40); w = 2 * np.pi * V["air_hz"] / sr; al = np.sin(w) / 2 * np.sqrt(2)
        cw = np.cos(w); b = np.array([A * ((A + 1) + (A - 1) * cw + 2 * np.sqrt(A) * al), -2 * A * ((A - 1) + (A + 1) * cw), A * ((A + 1) + (A - 1) * cw - 2 * np.sqrt(A) * al)])
        ad = np.array([(A + 1) - (A - 1) * cw + 2 * np.sqrt(A) * al, 2 * ((A - 1) - (A + 1) * cw), (A + 1) - (A - 1) * cw - 2 * np.sqrt(A) * al])
        x = sosfilt(np.concatenate([b / ad[0], ad / ad[0]])[None, :], x, axis=0)
        log.append(f"歌: {V['presence_hz']}Hz +{V['presence_db']}dB・{V['air_hz']}Hz より上 +{V['air_db']}dB")
    pk = np.abs(x).max()
    if pk > 0.98: x = x * (0.98 / pk)
    sf.write(a.out, x, sr, subtype="FLOAT"); report(a, log)

def cmd_stems(a):
    cfg = merge(DEFAULT, json.load(open(a.cfg)) if a.cfg else {})
    ROLES.update(cfg.get("roles", {}))
    man = json.load(open(a.manifest)); gains = json.loads(a.gains or "{}"); log = []
    stems = {}; sr = None
    for s in man["stems"]:
        if s["key"] in (a.mute or "").split(","): continue
        x, sr = sf.read(s["wav"], dtype="float32", always_2d=True)          # float32: 16本でもメモリが足りるように（64bit だと 2〜3GB）
        stems[s["key"]] = x * np.float32(10 ** (gains.get(s["key"], 0) / 20))
    n = max(len(x) for x in stems.values())
    stems = {k: np.pad(x, ((0, n - len(x)), (0, 0))) for k, x in stems.items()}
    # 1・2: パートごとのハイパスと低中域
    for k, x in stems.items():
        r = role(k); f = cfg["hpf"].get(r, cfg["hpf"]["other"])
        if f: stems[k] = sosfilt(butter(2, f, "hp", fs=sr, output="sos"), x, axis=0).astype(np.float32); log.append(f"{k}: {f}Hz より下を切った（12dB/oct）")
        if r not in ("bass", "drums", "vocal"):
            lm, md = band_level(stems[k], sr, 200, 500), band_level(stems[k], sr, 1000, 4000)
            over = lm - md - cfg["lowmid_over_db"]
            if over > 0 and md > -90:
                c = min(cfg["lowmid_cut_max_db"], over); stems[k] = peak_eq(stems[k], sr, 300, -c, 0.8).astype(np.float32)
                log.append(f"{k}: 低中域が中域より {lm - md:+.1f}dB → 300Hz を {c:.1f}dB けずった")
    stems = presence(stems, sr, cfg, log)                               # 8: 存在感（並列のコンプ・倍音・アタック・前後）
    # 3: キック→ベースの低い所
    dk = [k for k in stems if role(k) == "drums"]; bk = [k for k in stems if role(k) == "bass"]
    if dk and bk and cfg["kick_duck_db"] > 0:
        kick, _ = split(sum(stems[k] for k in dk), sr, 40, 110)
        e, hop = env(kick, sr, cfg["kick_duck_attack_ms"], cfg["kick_duck_release_ms"])
        top = np.percentile(e[e > e.max() - 40], 90) if (e > e.max() - 40).any() else e.max()
        amt = np.clip((e - (top - 12)) / 12, 0, 1) * cfg["kick_duck_db"]          # キックの山の上 12dB の間で 0→最大
        g = to_samples(-amt, hop, n)
        for k in bk:
            lo, rest = split(stems[k], sr, hi=cfg["kick_duck_hz"]); stems[k] = (lo * g + rest).astype(np.float32)
        log.append(f"キック→ベース: {cfg['kick_duck_hz']}Hz より下を、キックの瞬間に最大 {cfg['kick_duck_db']}dB（平均 {amt[amt > 0.05].mean() if (amt > 0.05).any() else 0:.1f}dB）・アタック {cfg['kick_duck_attack_ms']}ms・リリース {cfg['kick_duck_release_ms']}ms")
    # 4: 歌のあいだ、伴奏の 1〜4kHz をへこませる
    vw = (man.get("vocal") or {}).get("wav")
    if vw and os.path.exists(vw) and cfg["vocal_carve_db"] > 0 and "vocal" not in (a.mute or ""):
        v, _ = sf.read(vw, dtype="float64", always_2d=True); v = np.pad(v, ((0, max(0, n - len(v))), (0, 0)))[:n]
        vb, _ = split(v, sr, cfg["vocal_carve_lo"], cfg["vocal_carve_hi"])
        e, hop = env(vb, sr, cfg["vocal_carve_attack_ms"], cfg["vocal_carve_release_ms"])
        act = e[e > e.max() - 35]; top = np.percentile(act, 75) if len(act) else e.max()
        amt = np.clip((e - (top - 25)) / 15, 0, 1) * cfg["vocal_carve_db"]          # 歌が鳴っているほど深く（無いときは 0）
        g = to_samples(-amt, hop, n); cnt = 0
        for k in stems:
            if role(k) in ("drums", "bass", "vocal"): continue
            b, rest = split(stems[k], sr, cfg["vocal_carve_lo"], cfg["vocal_carve_hi"]); stems[k] = (b * g + rest).astype(np.float32); cnt += 1
        log.append(f"歌→伴奏 {cfg['vocal_carve_lo']}〜{cfg['vocal_carve_hi']}Hz: {cnt} パートを、歌の間だけ最大 {cfg['vocal_carve_db']}dB（歌っている所の平均 {amt[amt > 0.1].mean() if (amt > 0.1).any() else 0:.1f}dB）")
    # 5: ドラムのバス
    if dk:
        dsum = sum(stems[k] for k in dk); d = cfg["drum_bus"]
        dc = compress(dsum, sr, d["ratio"], d["attack_ms"], d["release_ms"], d["target_gr_db"], log=log, name="ドラムのバス")
        for k in dk[1:]: stems[k] = 0 * stems[k]
        stems[dk[0]] = dc
    # 7: ラウドなドラム（つぶした並列のドラム）: 元のドラムはそのまま、強くつぶして歪ませ・低音と高音を足し・短い部屋の響きを
    #    足したドラムを、横から混ぜる（ニューヨーク・コンプレッション。部屋の響きごとつぶすので、鳴りが太く・前に・大きく聞こえる）
    dl = cfg["drum_loud"]
    if dk and dl["mix"] > 0:
        d0 = stems[dk[0]]; rng = np.random.default_rng(7); Lr = int(sr * dl["room_s"])
        ir = rng.standard_normal((Lr, 2)) * np.exp(-np.arange(Lr) / (sr * dl["room_s"] / 6))[:, None]
        ir = sosfilt(butter(2, [300, 6000], "bp", fs=sr, output="sos"), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0, keepdims=True))
        room = np.stack([fftconvolve(d0[:, c], ir[:, c])[:n] for c in range(2)], 1)
        p_ = d0 + dl["room_mix"] * room
        p_ = compress(p_, sr, dl["crush_ratio"], dl["crush_attack_ms"], dl["crush_release_ms"], dl["crush_gr_db"], log=log, name="ラウドなドラム（つぶす）")
        p_ = np.tanh(dl["drive"] * p_ / (np.abs(p_).max() + 1e-9)) / np.tanh(dl["drive"])
        p_ = peak_eq(p_, sr, dl["low_hz"], dl["low_db"], 0.7); p_ = peak_eq(p_, sr, dl["high_hz"], dl["high_db"], 0.7)
        rd = lambda y: np.sqrt((y ** 2).mean())
        p_ *= rd(d0) / (rd(p_) + 1e-12)                                     # 元と同じ大きさにそろえてから混ぜる
        stems[dk[0]] = (d0 + dl["mix"] * p_) / (1 + dl["mix"] * 0.5)
        log.append(f"ラウドなドラム: 部屋の響き {dl['room_mix']}・{dl['crush_ratio']}:1 で {dl['crush_gr_db']}dB つぶす・歪み {dl['drive']}・低 {dl['low_hz']}Hz +{dl['low_db']}dB・高 {dl['high_hz']}Hz +{dl['high_db']}dB を、元に {dl['mix']} 混ぜた")
    acc = sum(stems.values()); pk = np.abs(acc).max()
    if pk > 0.98: acc *= 0.98 / pk
    sf.write(a.out, acc, sr, subtype="PCM_16")
    report(a, log)

def cmd_bus(a):
    cfg = merge(DEFAULT, json.load(open(a.cfg)) if a.cfg else {}); log = []
    ROLES.update(cfg.get("roles", {}))
    x, sr = sf.read(a.wav, dtype="float64", always_2d=True); b = cfg["mix_bus"]
    y = compress(x, sr, b["ratio"], b["attack_ms"], b["release_ms"], b["target_gr_db"], sc_hpf=b["sc_hpf"], log=log, name="全体のバス")
    pk = np.abs(y).max()
    if pk > 0.98: y *= 0.98 / pk
    sf.write(a.wav, y, sr, subtype=sf.info(a.wav).subtype); report(a, log)

def report(a, log):
    for l in log: print("  " + l)
    if a.report:
        with open(a.report, "a") as f: f.write("\n".join(log) + "\n")

if __name__ == "__main__":
    p = argparse.ArgumentParser(); sp = p.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("stems"); s.add_argument("manifest"); s.add_argument("out"); s.add_argument("--gains"); s.add_argument("--mute"); s.add_argument("--cfg"); s.add_argument("--report")
    b = sp.add_parser("bus"); b.add_argument("wav"); b.add_argument("--cfg"); b.add_argument("--report")
    v = sp.add_parser("vocal"); v.add_argument("wav"); v.add_argument("out"); v.add_argument("--cfg"); v.add_argument("--report")
    a = p.parse_args(); {"stems": cmd_stems, "bus": cmd_bus, "vocal": cmd_vocal}[a.cmd](a)
