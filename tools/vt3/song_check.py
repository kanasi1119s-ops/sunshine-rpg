#!/usr/bin/env python3
"""曲の自動チェック（耳の代わり）。2026-12-03 人間「作った曲を確認できるシステムを作ろうか」→「Claude が耳の代わりに確かめる」。
書き出した曲（mp3）と曲の JSON（場面の秒 .secs も）を見て、5つの見方で ○・△・× を出す。× が1つでもあれば終了コード 1。

  1. 音量・聞きやすさ … 前奏が小さすぎないか／途中で急に小さくならないか／サビが前より小さくないか／高音のとがり／低音のこもり／ドラムの大きさ
  2. ノイズ・音の崩れ … 曲の全部（全パート）を noise_scan で調べ、言われた所を楽器ごとに分けて「打った音・子音」か「ほんとうの雑音のうたがい」かを分ける
  3. 単調さ・耳に残るか … 変化のない時間の長さ／場面の山と静けさの差／止め（間）の数／くり返す芯（フック）があるか／旋律のリズムの種類／ドラムの型と強弱
  4. 似た曲がないか … similar_check.py（今まで作った全曲とくらべる）
  5. 曲の流れが自然か … 山の位置／最後のサビ／場面のつなぎ目（サビへの入り）／途中で音が消えないか／始まりと終わり／長さ（4〜5分）

使い方: python3 tools/vt3/song_check.py <JSON の名前（例 hh-03-shukudai-v3）か JSON のパス> [曲の mp3] [--no-stems]
  mp3 を書かないときは /mnt/user-data/outputs/vt3/all/<名前>.mp3 を使う。
  パートごとの音（作曲ソフトのステム）は /tmp/vp25/stems/<名前>/ にあれば使う（v3_stems.sh で書き出すとできる）。
  ないときは、ノイズの仕分けとドラムの大きさが「要確認」になる。--no-stems でステムを使わない。
結果は画面と /mnt/user-data/outputs/vt3/checks/<名前>.txt・.json に書く。
目安の数字は、人間が「良い」と言った曲（02 深夜ラジオのペンネーム・SC01 下書きのまま など）を測って決めた（docs/sound/song-check.md）。
数字は基準。最後は耳で判断する（人間 2026-10-21）。"""
import sys, os, re, json, subprocess, tempfile, warnings, collections
warnings.filterwarnings("ignore")
import numpy as np, soundfile as sf
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
VBQ = "/mnt/user-data/outputs/vbq"; OUT = "/mnt/user-data/outputs/vt3"
sys.path.insert(0, HERE); import similar_check as SIM

# ---- 目安（docs/sound/song-check.md に理由） ----
TH = dict(
    intro_warn=-6.0, intro_bad=-9.0,          # 前奏の最初の4秒が、曲の本体（中央値）より何 dB 小さいと △／×
    drop_in_scene=3.0,                         # 同じ場面の中で、となりの2小節が何 dB 下がると ×
    drop_at_edge=6.0,                          # 場面の変わり目で何 dB 下がると △（静かな場面へ入るときは見ない）
    chorus_lower=0.5,                          # サビが直前の場面より何 dB 小さいと △
    harsh=-6.0,                                # 5〜10kHz と 250Hz〜2kHz の差（dB）がこれより大きいと「高音がとがり気味」△
    boomy=6.0,                                 # 60Hz より下と 250Hz〜2kHz の差がこれより大きいと「低音が多すぎ」△
    drums_loud=1.5,                            # ドラム − ほかの全部（K 特性）がこれより大きいと △（人間 2026-12-03「ドラムが少しだけ大きい」）
    flat_warn=16, flat_bad=32,                 # 大きな変化のない時間（小節）
    spread=3.0,                                # 場面ごとの大きさの幅（いちばん大きい − いちばん小さい）がこれ未満だと「山と静けさの差が小さい」△
    hook_min=3,                                # 2小節の芯（旋律の形）が何回以上くり返すと「芯がある」
    len_lo=230, len_hi=315,                    # 長さ（秒）: 4〜5分（人間 2026-11-29）。少しの幅を見る
)
QUIET = ("intro", "bridge", "break", "outro", "quiet", "drop", "interlude")


def find(arg):
    if arg.endswith(".json") and os.path.exists(arg): return arg
    p = os.path.join(VBQ, arg + ".json")
    if os.path.exists(p): return p
    sys.exit(f"× JSON が見つかりません: {arg}")


def load(path, sr=44100):
    t = tempfile.mktemp(suffix=".wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ar", str(sr), "-ac", "2", t], check=True)
    y, _ = sf.read(t, always_2d=True); os.remove(t); return y.T.astype(np.float32)


def kweight(x, sr):
    """耳の感じ方に近い重み（K 特性。part_balance.py と同じ）"""
    bh, ah = signal.butter(2, 100 / (sr / 2), "high"); y = signal.lfilter(bh, ah, x)
    w0 = 2 * np.pi * 1500 / sr; G = 10 ** (4 / 40); al = np.sin(w0) / 2 * np.sqrt(2); cs = np.cos(w0); sq = 2 * np.sqrt(G) * al
    bb = [G * ((G + 1) + (G - 1) * cs + sq), -2 * G * ((G - 1) + (G + 1) * cs), G * ((G + 1) + (G - 1) * cs - sq)]; aa = [(G + 1) - (G - 1) * cs + sq, 2 * ((G - 1) - (G + 1) * cs), (G + 1) - (G - 1) * cs - sq]
    return signal.lfilter(np.array(bb) / aa[0], np.array(aa) / aa[0], y)


db = lambda e: 10 * np.log10(e + 1e-12)
mmss = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"


class Report:
    def __init__(s): s.items = collections.OrderedDict()
    def add(s, cat, mark, msg): s.items.setdefault(cat, []).append((mark, msg))
    def grade(s, cat):
        m = [k for k, _ in s.items.get(cat, [])]
        return "×" if "×" in m else "△" if "△" in m else "○"


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; stems_on = "--no-stems" not in sys.argv
    jp = find(a[0]); base = os.path.basename(jp)[:-5]
    mp3 = a[1] if len(a) > 1 else os.path.join(OUT, "all", base + ".mp3")
    js = json.load(open(jp)); bpm = float(js["bpm"]); beats = int(js.get("beats", 4)); BAR = beats * 60 / bpm
    secs = json.load(open(jp + ".secs")) if os.path.exists(jp + ".secs") else [{"t": 0.0, "name": "全体", "kind": "verse"}]
    title = js.get("title", base); R = Report()
    y = load(mp3); SR = 44100; mono = y.mean(0); dur = len(mono) / SR
    T = [s["t"] for s in secs] + [dur]
    def scene_at(t):
        for i in range(len(secs) - 1, -1, -1):
            if secs[i]["t"] <= t + 1e-6: return i
        return 0

    # ===== 0. 楽器の表情（2026-12-17 人間「これわりと普通のことじゃない？」「今後は必ず使う用に記録残して」） =====
    #   打ち込んだ音をそのまま鳴らさない。のばす音の「伸ばしながら小さく（>）・ふくらませて入る（<）」、速い音の「つなげる（_）」、刻みの「短く切る（'）」、
    #   ベンド・しゃくり・落とし・ゆれ、強さのばらつき。楽器の音（ドラム・効果音・歌の目安の音をのぞく）で数える
    C0 = "0 楽器の表情"; n_all = n_mk = n_long = n_long_sw = 0; vels = []
    for p_ in js.get("parts", []):
        nt = p_.get("notes", "")
        if nt.startswith("g:") or p_.get("instrument") in ("kick", "snare", "hihat", "crash", "tom") or "効果音" in p_.get("role", "") or p_.get("patch") == "kfbSineLead": continue
        for tok in nt.split():
            if tok.startswith("R") or ":" not in tok: continue
            d = tok.split(":", 1)[1]; m_ = re.match(r"([0-9.]+)([^%]*)(?:%(\d+))?", d)
            if not m_: continue
            L_ = float(m_[1]); mk = re.sub(r">[A-G].*$", "", m_[2]); n_all += 1
            if any(c in mk for c in "<>_'^/\\~"): n_mk += 1
            if L_ >= 1: n_long += 1; n_long_sw += any(c in mk for c in "<>~")
            if m_[3]: vels.append(int(m_[3]))
    if n_all:
        R.add(C0, "×" if n_mk == 0 else "△" if n_mk / n_all < 0.05 else "○", f"表情の記号が付いた楽器の音: {n_mk} / {n_all}（{n_mk / n_all:.0%}。0 なら送らない）")
        if n_long: R.add(C0, "△" if n_long_sw / n_long < 0.3 else "○", f"1拍以上のばす音のうち、小さくしていく・ふくらませる・ゆれのある音: {n_long_sw} / {n_long}（目安 30% 以上）")
        if len(vels) > 20: R.add(C0, "△" if np.std(vels) < 8 else "○", f"強さのばらつき（標準偏差）: {np.std(vels):.1f}（目安 8 以上。同じ強さばかりだと機械的）")

    # ---- 2小節ごとの大きさ（K 特性） ----
    kw = kweight(mono, SR); W = 2 * BAR
    wins = []
    for i in range(len(secs)):
        x = T[i]
        while x + W * 0.9 <= T[i + 1] + 1e-6:
            b = min(T[i + 1], x + W); wins.append((x, b, i, db(np.mean(kw[int(x * SR):int(b * SR)] ** 2)))); x += W
    lv = np.array([w[3] for w in wins]); live = lv > lv.max() - 40
    body = np.median([w[3] for w in wins if secs[w[2]].get("kind") not in ("intro", "outro") and w[3] > lv.max() - 40] or [np.median(lv)])
    scene_lv = [db(np.mean(kw[int(T[i] * SR):int(T[i + 1] * SR)] ** 2)) if T[i + 1] - T[i] > 0.5 else -99 for i in range(len(secs))]

    # ===== 1. 音量・聞きやすさ =====
    C = "1 音量・聞きやすさ"
    first = next((i for i in range(len(mono) // 2205) if np.sqrt(np.mean(mono[i * 2205:(i + 1) * 2205] ** 2)) > 10 ** (-50 / 20)), 0) * 0.05
    i4 = db(np.mean(kw[int(first * SR):int((first + 4) * SR)] ** 2)) - body
    R.add(C, "×" if i4 < TH["intro_bad"] else "△" if i4 < TH["intro_warn"] else "○", f"前奏の最初の4秒: 本体より {i4:+.1f}dB（目安 {TH['intro_warn']:+.0f}dB より上）")
    nd = 0
    for (a0, b0, s0, v0), (a1, b1, s1, v1) in zip(wins, wins[1:]):
        if v0 < lv.max() - 40: continue
        d = v1 - v0
        if s0 == s1 and d <= -TH["drop_in_scene"] and secs[s0].get("kind") != "outro": R.add(C, "×", f"{mmss(a1)} 同じ場面（{secs[s0]['name']}）の中で急に {d:+.1f}dB 小さくなる"); nd += 1
        elif s0 != s1 and d <= -TH["drop_at_edge"] and secs[s1].get("kind") not in QUIET and not secs[s1]["name"].startswith("_"):
            R.add(C, "△", f"{mmss(a1)} {secs[s0]['name']}→{secs[s1]['name']} で {d:+.1f}dB 小さくなる（わざとなら可）"); nd += 1
    if not nd: R.add(C, "○", "途中で急に小さくなる所: なし")
    raw = f"/tmp/vp25/raw/{base}.flac"
    if os.path.exists(raw):
        o = subprocess.run(["python3", os.path.join(HERE, "gain_step_check.py"), raw, mp3, jp + ".secs"], capture_output=True, text=True).stdout
        st = [l.strip() for l in o.splitlines() if re.match(r"\s+\d+:\d", l)]
        R.add(C, "×" if st else "○", "仕上げで鳴っている音が急に下がる所: " + ("／".join(st[:4]) if st else "なし"))
    for i, s in enumerate(secs):
        if s.get("kind") == "chorus" and i > 0 and scene_lv[i] < scene_lv[i - 1] - TH["chorus_lower"]:
            R.add(C, "△", f"{s['name']} が直前の {secs[i - 1]['name']} より {scene_lv[i] - scene_lv[i - 1]:+.1f}dB 小さい")
    f, _, Z = signal.stft(mono, SR, nperseg=4096, noverlap=2048); P = np.abs(Z) ** 2
    band = lambda lo, hi: P[(f >= lo) & (f < hi)].sum(0)
    act = P.sum(0) > np.percentile(P.sum(0), 30)
    harsh = db(band(5000, 10000)[act].mean()) - db(band(250, 2000)[act].mean()); boom = db(band(20, 60)[act].mean()) - db(band(250, 2000)[act].mean())
    hb = band(4000, 10000); hz = np.percentile(hb[act], 99.5) / (np.median(hb[act]) + 1e-12)
    R.add(C, "△" if harsh > TH["harsh"] else "○", f"高音（5〜10kHz）と中音の差 {harsh:+.1f}dB（目安 {TH['harsh']:+.0f} 以下）・高音のいちばん強い所は普段の {db(hz):.0f}dB 上")
    R.add(C, "△" if boom > TH["boomy"] else "○", f"いちばん低い音（60Hz 未満）と中音の差 {boom:+.1f}dB（目安 {TH['boomy']:+.0f} 以下）")

    # ===== パートごとの音（作曲ソフトのステム。v3_stems.sh で書き出すと /tmp/vp25/stems/<名前>/ にできる） =====
    st = None; man_f = f"/tmp/vp25/stems/{base}/{base}.stems.json"
    if stems_on and os.path.exists(man_f):
        man = json.load(open(man_f)); st = {}
        for s_ in man["stems"] + ([man["vocal"]] if man.get("vocal") else []):
            x, sr0 = sf.read(s_["wav"], dtype="float32", always_2d=True); x = x.mean(1)
            if sr0 != SR: x = signal.resample_poly(x, SR, sr0).astype(np.float32)
            # 聞こえない大きさ（−240dB）のざらつき: 長い無音にフィルタをかけると計算が 10〜30倍おそくなるのを防ぐ（2026-12-25）
            st[s_.get("key", "vocal")] = x + np.random.default_rng(1).standard_normal(len(x), dtype=np.float32) * np.float32(1e-12)
    if st is None: R.add(C, "△", "パートごとの音（ステム）がないので、ドラムの大きさは測っていない（v3_stems.sh で書き出すと測れる）")
    elif "drums" in st:
        n = min(len(v) for v in st.values()); kst = {k: kweight(v[:n], SR).astype(np.float32) for k, v in st.items()}; worst = []
        for i, s in enumerate(secs):
            a0, b0 = int(T[i] * SR), min(int(T[i + 1] * SR), n)
            if b0 - a0 < SR: continue
            d = db(np.mean(kst["drums"][a0:b0] ** 2)); r = db(np.mean(sum(kst[k][a0:b0] for k in kst if k != "drums") ** 2))
            if d > -60: worst.append((d - r, s["name"]))
        if worst:
            mx = max(worst); R.add(C, "△" if mx[0] > TH["drums_loud"] else "○", f"ドラム − ほかの全部: いちばん大きい場面 {mx[1]} {mx[0]:+.1f}dB（目安 {TH['drums_loud']:+.1f} 以下）・中央値 {np.median([w[0] for w in worst]):+.1f}dB")

    kst = None                                                 # ここで捨てる（ステムが 17本の曲で、メモリが足りずに止まったため・2026-12-25）
    # 2026-12-09 ミックスダウン（パートごとに数値で測って上げ下げ）をしたか。人間「ミックスダウンを調べて必ず行うようにして」。してなければ ×
    mx_f = f"/mnt/user-data/outputs/vt3/mixdown/{base}.txt"
    if os.path.exists(mx_f): R.add(C, "○", "ミックスダウン: " + " / ".join(l.strip() for l in open(mx_f).read().splitlines()[1:4]))
    else: R.add(C, "×", "ミックスダウンをしていない（v3_stems.sh でステムを書き出し、tools/vt3/mixdown.py で測って上げ下げする。手順は docs/sound/mixing-guide.md の「ミックスダウンの手順」）")

    # ===== 2. ノイズ・音の崩れ =====
    C = "2 ノイズ・音の崩れ"
    wav = tempfile.mktemp(suffix=".wav"); sf.write(wav, y.T, SR)
    o = subprocess.run(["python3", os.path.join(ROOT, "tools", "audio-check", "noise_scan.py"), wav, "--bpm", str(bpm)], capture_output=True, text=True).stdout; os.remove(wav)
    head = o.splitlines()[0] if o else ""; ev = []; kind = None
    for l in o.splitlines():
        m = re.match(r"\s+(パチパチ|プチッ|音の途切れ|音割れ|無音の所の雑音)", l)
        if m: kind = m.group(1); continue
        m = re.match(r"\s+([\d.]+)秒（(.*?)）", l)
        if m and kind: ev.append((kind, float(m.group(1)), m.group(2)))
    # 作曲ソフトの点検: 楽器の出せない音・MIDI のチャンネル不足（2026-12-03 PP01 で、旋律の高い音が鳴らず、チャンネルが足りずに別の楽器で鳴っていたのを見つけた）
    vo = subprocess.run(["node", os.path.join(ROOT, "tools", "composer", "song.mjs"), "build", jp, "--out", "/tmp/sc/val"], capture_output=True, text=True, cwd=ROOT, timeout=600).stdout
    subprocess.run(["rm", "-rf", "/tmp/sc/val"])
    bad = [l.replace("注意: ", "").split("。")[0] for l in vo.splitlines() if "出ない音" in l or "チャンネルが足りません" in l]
    R.add(C, "×" if bad else "○", "楽器の出せない音・チャンネル不足: " + ("／".join(x[:70] for x in bad[:4]) if bad else "なし"))
    pk = re.search(r"ピーク ([-\d.]+)dB", head); clip = int(np.sum(np.abs(y) >= 0.999))
    R.add(C, "×" if clip > 10 else "○", f"音割れ（0.999 をこえる点）: {clip} 点・ピーク {pk.group(1) if pk else '?'}dB")
    tail = [e for e in ev if e[0] == "無音の所の雑音" and e[1] < dur - 3]
    if tail: R.add(C, "△", f"鳴っていない所の「サー」: {len(tail)} か所（{mmss(tail[0][1])} など）")
    cand = [e for e in ev if e[0] in ("パチパチ", "プチッ", "音の途切れ")]
    if not cand: R.add(C, "○", "プチッ・パチパチ・音の途切れ: なし")
    elif st is None: R.add(C, "△", f"プチッ・パチパチ・音の途切れの候補 {len(cand)} か所（ステムがないので、打った音か雑音かは要確認。v3_stems.sh で書き出すと分けられる）")
    else:
        sos = signal.butter(4, 6000 / (SR / 2), "high", output="sos"); hp = {k: signal.sosfilt(sos, v).astype(np.float32) for k, v in st.items()}
        JN = {"drums": "ドラム", "vocal": "歌", "bass": "ベース", "guitar": "ギター・効果音", "keys": "鍵盤", "pad": "パッド・和音", "lead": "リード", "backing": "伴奏"}
        hit, sus = collections.Counter(), []
        base_e = {k: np.median(v[::441] ** 2) + 1e-12 for k, v in hp.items()}
        for k, t, p in cand:
            a0, b0 = int((t - 0.03) * SR), int((t + 0.05) * SR); e = {q: float(np.mean(v[a0:b0] ** 2)) for q, v in hp.items()}; top = max(e, key=e.get)
            if max(e.values()) < 1e-9: sus.append(f"{mmss(t)}（{p}・{k}・どのパートも鳴っていない＝仕上げでできた音）"); continue
            if top in ("drums", "vocal", "guitar"): hit["打った音・子音・効果音（" + JN.get(top, top) + "）"] += 1
            else: hit["音の立ち上がり（" + JN.get(top, top) + "）"] += 1
        # 伸びる音のパート（ベース・鍵盤・パッド・リード）は、そのパートだけで雑音を調べる（パートの中のプチッは本物のことが多い）
        for k in st:
            if k in ("drums", "guitar", "vocal", "backing"): continue
            w_ = tempfile.mktemp(suffix=".wav"); sf.write(w_, st[k], SR)
            o2 = subprocess.run(["python3", os.path.join(ROOT, "tools", "audio-check", "noise_scan.py"), w_, "--bpm", str(bpm)], capture_output=True, text=True).stdout; os.remove(w_)
            m2 = re.search(r"プチッ: (\d+)か所", o2); m3 = re.search(r"音の途切れ: (\d+)か所", o2)
            n2 = (int(m2.group(1)) if m2 else 0) + (int(m3.group(1)) if m3 else 0)
            if n2: sus.append(f"{JN.get(k, k)}のパートだけで プチッ・途切れ {n2} か所（{', '.join(re.findall(r'([\d.]+)秒', o2.split('プチッ')[-1])[:3])}秒 など）")
        R.add(C, "×" if any("仕上げ" in x for x in sus) else "△" if sus else "○", f"雑音のうたがい: {len(sus)} 件" + ("　" + "／".join(sus[:6]) if sus else "（伸びる音のパートにプチッ・途切れなし）"))
        if hit: R.add(C, "○", f"候補 {len(cand)} か所の内わけ: " + "・".join(f"{k} {v}" for k, v in hit.most_common()) + "（雑音ではない見込み）")
    if js.get("vocals") and st is not None and "vocal" in st:
        vw = tempfile.mktemp(suffix=".wav"); sf.write(vw, st["vocal"], SR)
        o = subprocess.run(["python3", os.path.join(ROOT, "tools", "audio-check", "noise_scan.py"), vw, "--vocal", "--bpm", str(bpm)], capture_output=True, text=True).stdout; os.remove(vw)
        m = re.search(r"母音のかすれ: (\d+)か所", o); R.add(C, "△" if m and int(m.group(1)) > 5 else "○", f"歌の母音のかすれ: {m.group(1) if m else 0} か所")

    # ===== 3. 単調さ・耳に残るか =====
    C = "3 単調さ・耳に残るか"
    import librosa
    y22 = librosa.resample(mono, orig_sr=SR, target_sr=22050); hop = 512
    bt = np.arange(0, dur, 60 / bpm); fr = librosa.time_to_frames(bt, sr=22050, hop_length=hop)
    ch = librosa.feature.chroma_stft(y=y22, sr=22050, hop_length=hop); S = np.abs(librosa.stft(y22, hop_length=hop)); fq = librosa.fft_frequencies(sr=22050)
    bands = np.stack([S[(fq >= lo) & (fq < hi)].sum(0) for lo, hi in ((20, 120), (120, 500), (500, 2000), (2000, 5000), (5000, 11000))])
    on = librosa.onset.onset_strength(S=librosa.amplitude_to_db(S), sr=22050)
    seg = lambda M: np.stack([M[:, a:b].mean(1) if b > a else M[:, a] for a, b in zip(fr, list(fr[1:]) + [M.shape[1]])], 1)
    F = np.vstack([seg(ch), np.log(seg(bands) + 1e-6) / 4, np.log(seg(on[None]) + 1e-3)]); F = (F - F.mean(1, keepdims=True)) / (F.std(1, keepdims=True) + 1e-6)
    Fn = F / (np.linalg.norm(F, axis=0, keepdims=True) + 1e-9); SSM = Fn.T @ Fn; K = 2 * beats
    g = np.outer(signal.windows.gaussian(2 * K, K / 2), signal.windows.gaussian(2 * K, K / 2)); g[:K, K:] *= -1; g[K:, :K] *= -1
    nov = np.array([np.sum(SSM[i - K:i + K, i - K:i + K] * g) if K <= i < len(bt) - K else 0 for i in range(len(bt))])
    pks, _ = signal.find_peaks(nov, height=np.percentile(nov, 70), distance=beats * 2)
    cps = [0] + list(pks) + [len(bt) - 1]; gaps = [(cps[i + 1] - cps[i]) / beats for i in range(len(cps) - 1)]; gi = int(np.argmax(gaps))
    R.add(C, "×" if gaps[gi] > TH["flat_bad"] else "△" if gaps[gi] > TH["flat_warn"] else "○", f"大きな変化のない時間: いちばん長い所 {gaps[gi]:.0f} 小節（{mmss(bt[cps[gi]])}〜・目安 {TH['flat_warn']} 小節まで）・変化の数 {len(pks)}（1分あたり {len(pks) / dur * 60:.1f}）")
    sl = [v for s_, v in zip(secs, scene_lv) if v > -60 and not s_["name"].startswith("_")]; spr = max(sl) - min(sl)
    R.add(C, "△" if spr < TH["spread"] else "○", f"場面ごとの大きさの幅 {spr:.1f}dB（目安 {TH['spread']:.0f}dB 以上）: " + " ".join(f"{s['name']}{v:.0f}" for s, v in zip(secs, scene_lv) if v > -60 and not s['name'].startswith('_')))
    fe = kw[:len(kw) // 2205 * 2205].reshape(-1, 2205); e = db(np.mean(fe ** 2, 1)); med = signal.medfilt(e, 81); low = (e < med - 8) & (med > e.max() - 35)
    stops = []; i = 0; mn = max(2, int(60 / bpm / 2 / 0.05))
    while i < len(low):
        if low[i]:
            j = i
            while j < len(low) and low[j]: j += 1
            if j - i >= mn and i * 0.05 < dur - 4: stops.append(i * 0.05)
            i = j
        else: i += 1
    R.add(C, "△" if not stops else "○", f"止め・間（音がふっと引く所）: {len(stops)} か所" + (f"（{'・'.join(mmss(t) for t in stops[:6])}）" if stops else "（緩急のための止めがない）"))
    mel, bass = SIM.pick(js)
    MW = ("右手", "主題", "楽譜", "フック", "芯", "旋律", "メロディ", "リード", "歌の役", "主役")
    cands = [p["notes"] for p in js["parts"] if any(w in p.get("role", "") for w in MW) and len(p.get("notes", "")) > 300]
    if mel and mel not in cands: cands.insert(0, mel)
    if not mel and cands: mel = cands[0]
    if mel:
        ev = [x for x in SIM.events(mel)]; restb = sum(L for _, L, p in ev if p is None); totb = sum(L for _, L, _ in ev) or 1
        sig = {}; bars = collections.defaultdict(list)
        for ci, notes in enumerate(cands):          # 旋律が場面ごとに別のパート（トイピアノ・サビの主役など）にあっても、全部まとめて「同じ形」を数える
            bb = collections.defaultdict(list)
            for t, L, p in SIM.events(notes):
                if p is not None: bb[int(t // beats + 1e-6)].append((SIM.q(t % beats), SIM.q(L), p))
            for b_ in bb:
                if ci == 0: bars[b_] = bb[b_]
                x = bb[b_] + [(o0 + beats, l0, p0) for o0, l0, p0 in bb.get(b_ + 1, [])]
                if len(x) >= 3 and b_ not in sig: sig[b_] = tuple((o0, l0, p0 - x[0][2]) for o0, l0, p0 in x)
        cnt = collections.Counter(sig.values())
        if cnt:
            top, nrep = cnt.most_common(1)[0]; where = sorted({secs[scene_at(b * BAR)]["name"] for b, s in sig.items() if s == top})
            inch = any(secs[scene_at(b * BAR)].get("kind") == "chorus" for b, s in sig.items() if s == top)
            R.add(C, "○" if nrep >= TH["hook_min"] and inch else "△", f"くり返す芯（2小節の同じ旋律の形）: いちばん多い形が {nrep} 回・出る場面 {'・'.join(where[:6])}" + ("" if inch else "（サビに出てこない）"))
        rh = collections.Counter(tuple((o0, l0) for o0, l0, _ in v) for v in bars.values() if len(v) >= 2); nb = sum(rh.values()) or 1
        var = len(rh) / nb; rng = max(p for _, _, p in ev if p is not None) - min(p for _, _, p in ev if p is not None)
        R.add(C, "△" if var > 0.85 or var < 0.12 else "○", f"旋律のリズムの種類: {len(rh)} 種／{nb} 小節（{var:.0%}。多すぎると覚えられず、少なすぎると単調。目安 12〜85%）・音域 {rng} 半音・休みの割合 {restb / totb:.0%}")
    else: R.add(C, "△", "旋律のパートが見つからない（役割名に「旋律・リード・歌」などを入れると測れる）")
    dr = collections.defaultdict(list)
    for p in js["parts"]:
        if p.get("instrument") in ("kick", "snare"):
            t = 0
            for tok in p["notes"].split():
                q = tok.split(":")
                if len(q) < 2: continue
                m = re.match(r"\d*\.?\d+", q[1])           # グリッド書き（g:X...）のドラムは数えない
                if not m: continue
                if not q[0].startswith("R"): dr[int(t // beats + 1e-6)].append((p["instrument"][0], SIM.q(t % beats)))
                t += float(m.group(0))
    if dr:
        pat = collections.Counter(tuple(sorted(v)) for v in dr.values()); fills = sum(1 for v in dr.values() if sum(1 for k, o0 in v if k == "s" and o0 >= beats - 1) >= 3)
        vel = [float(m) for p in js["parts"] if p.get("instrument") in ("snare", "hihat") for m in re.findall(r"%([0-9.]+)", p["notes"])]
        vs = np.std(vel) if vel else 0
        R.add(C, "△" if len(pat) <= 2 and len(dr) > 40 else "○", f"ドラム（キック・スネア）の型 {len(pat)} 種・フィルらしい小節 {fills}・スネアとハイハットの強弱のばらつき {vs:.2f}" + ("（強弱がない）" if vel and vs < 0.05 else ""))

    # ===== 4. 似た曲がないか =====
    C = "4 似た曲がないか"
    o = subprocess.run(["python3", os.path.join(HERE, "similar_check.py"), jp], capture_output=True, text=True, cwd=ROOT).stdout
    concl = [l.strip() for l in o.splitlines() if l.strip().startswith("→")]; near = [l.strip() for l in o.splitlines() if "近さ" in l][:1]
    ok = concl and "ありません" in concl[-1]
    R.add(C, "○" if ok else "×", (concl[-1] if concl else "similar_check の結果が読めない") + ("　いちばん近い: " + near[0] if near else ""))

    # ===== 5. 曲の流れが自然か =====
    C = "5 曲の流れが自然か"
    sm = np.convolve(lv, np.ones(4) / 4, "valid"); pi = int(np.argmax(sm)); pos = wins[pi][0] / dur
    R.add(C, "△" if pos < 0.35 else "○", f"いちばんの山（8小節）: {mmss(wins[pi][0])}（{secs[wins[pi][2]]['name']}・曲の {pos:.0%} の所）")
    vs_ = [lv[q] for q, w in enumerate(wins) if secs[w[2]].get("kind") == "verse"]; cs_ = [lv[q] for q, w in enumerate(wins) if secs[w[2]].get("kind") == "chorus"]
    if vs_ and cs_:
        dvc = np.median(cs_) - np.median(vs_); R.add(C, "△" if dvc < 1.5 else "○", f"サビと Aメロの大きさの差 {dvc:+.1f}dB（目安 +1.5dB 以上。サビが盛り上がって聞こえるか）")
    chs = [(i, scene_lv[i]) for i, s in enumerate(secs) if s.get("kind") == "chorus"]
    if len(chs) >= 2:
        last = chs[-1][1]; best = max(v for _, v in chs[:-1])
        R.add(C, "△" if last < best - 1.0 else "○", f"最後のサビ（{secs[chs[-1][0]]['name']}）{last:.1f}dB・それまでのサビでいちばん大きい {best:.1f}dB")
    for i in range(1, len(secs)):
        if secs[i].get("kind") != "chorus": continue
        t = T[i]; a0, b0 = np.searchsorted(bt, t - BAR), np.searchsorted(bt, t); c0, c1 = b0, np.searchsorted(bt, t + BAR)
        if b0 - a0 < 2 or c1 - c0 < 2: continue
        dF = float(np.linalg.norm(F[:, a0:b0].mean(1) - F[:, c0:c1].mean(1))); dL = scene_lv[i] - scene_lv[i - 1]
        fb = int(t / (60 / bpm)); fill = on[librosa.time_to_frames(t - 60 / bpm, sr=22050, hop_length=hop):librosa.time_to_frames(t, sr=22050, hop_length=hop)].mean() / (on.mean() + 1e-9)
        flat = dF < 1.5 and abs(dL) < 1.0 and fill < 1.3
        R.add(C, "△" if flat else "○", f"{secs[i - 1]['name']}→{secs[i]['name']} の入り: 音の変わり方 {dF:.1f}・大きさ {dL:+.1f}dB・直前の1拍の打ち込み {fill:.1f}倍" + ("（入りが平ら）" if flat else ""))
    sil = []; quiet = e < e.max() - 45; i = 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]: j += 1
            if (j - i) * 0.05 >= 1.0 and i * 0.05 > first + 1 and j * 0.05 < dur - 3: sil.append((i * 0.05, (j - i) * 0.05))
            i = j
        else: i += 1
    R.add(C, "△" if sil else "○", "途中で音が消える所: " + ("・".join(f"{mmss(t)}（{d:.1f}秒）" for t, d in sil[:4]) + "（わざとなら可）" if sil else "なし"))
    R.add(C, "△" if first > 0.5 else "○", f"音の出だし: {first:.2f} 秒から")
    endl = db(np.mean(kw[-int(1.0 * SR):] ** 2)) - body; lastn = db(np.mean(kw[-int(0.1 * SR):] ** 2)) - body
    R.add(C, "△" if lastn > -12 else "○", f"終わり: 最後の1秒 {endl:+.1f}dB・最後の0.1秒 {lastn:+.1f}dB（本体とくらべて）" + ("（ぶつ切りに聞こえるかも）" if lastn > -12 else ""))
    R.add(C, "△" if not TH["len_lo"] <= dur <= TH["len_hi"] else "○", f"長さ {mmss(dur)}（4〜5分）")

    # ---- 出す ----
    lines = [f"■ {title}（{base}）{mmss(dur)}・{bpm:g} BPM", "　" + "　".join(f"{c[2:]} {R.grade(c)}" for c in R.items)]
    for c, its in R.items.items():
        lines.append(f"\n{c}: {R.grade(c)}")
        for mk, msg in sorted(its, key=lambda x: {"×": 0, "△": 1, "○": 2}[x[0]]): lines.append(f"  {mk} {msg}")
    txt = "\n".join(lines)
    os.makedirs(os.path.join(OUT, "checks"), exist_ok=True)
    open(os.path.join(OUT, "checks", base + ".txt"), "w").write(txt + "\n")
    json.dump({"title": title, "base": base, "grades": {c: R.grade(c) for c in R.items}, "items": {c: v for c, v in R.items.items()}}, open(os.path.join(OUT, "checks", base + ".json"), "w"), ensure_ascii=False, indent=1)
    try: print(txt)                                   # 先にファイルへ書く（head でパイプが閉じても結果が残るように）
    except BrokenPipeError: pass
    sys.exit(1 if any(R.grade(c) == "×" for c in R.items) else 0)


if __name__ == "__main__": main()
