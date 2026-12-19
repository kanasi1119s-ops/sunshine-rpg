#!/usr/bin/env python3
"""Surge XT のシンセを、作曲ソフトから「そのまま」鳴らす（2026-12-19）。
人間「作曲ソフトに surge つなげて」→ 録音して音源ファイルにする（sample.py）のではなく、曲の音符を Surge XT のエンジンに直接弾かせて、
パートの音（WAV）を作る。つまみ（パラメーター）は曲の JSON に名前と数値で書けて、1つ変えればその音で鳴り直す。

エンジン: Surge XT の Python 版（surgepy）。ソースから作った（/home/claude/ext/surge。VST やプラグインの画面は使わない）。
  置き場所は環境変数 SURGEPY_DIR（既定 /home/claude/ext/surge/build/src/surge-python）。
  工場出荷のプリセット・波形は /usr/local/share/surge-xt（ソースの resources/data へのリンク）。

使い方:
  python3 surgelive.py render <入力.json> <出力.wav>
      入力: {"sr":48000, "bpm":148, "patch":"名前 か .fxp のパス", "params":{"A Filter 1 Cutoff": 12.5, "A Osc 1 Unison Detune": "35%"},
             "mods":[["A Filter 1 Cutoff", "lfo1", 0.3]], "events":[{"t":0, "dur":1, "midi":60, "vel":100}, ...],
             "human_ms": 4, "tail": 3.0, "seed": 1}
  python3 surgelive.py params <パッチ>          … つまみの名前・いまの値・範囲・表示を一覧にする
  python3 surgelive.py list                     … 使えるパッチ（作った音・工場出荷）の名前

つまみの値:
  数字   … Surge XT の内部の値（つまみごとの範囲。params で確かめられる）
  "35%"  … つまみの一番下〜一番上を 0〜100% として（小数も可。"35.7%" のように細かく）
  "表示" … "type" のような切りかえは、表示の名前でも書ける（例 "A Osc 1 Type": "Wavetable"）
"""
import json, os, re, sys, glob
import numpy as np

SURGEPY_DIR = os.environ.get("SURGEPY_DIR", "/home/claude/ext/surge/build/src/surge-python")
sys.path.insert(0, SURGEPY_DIR)
import surgepy  # noqa: E402

C = surgepy.constants
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OWN = os.path.join(ROOT, "assets-src", "surge-patches")          # 自分で作った音（.fxp）
FACTORY = "/usr/local/share/surge-xt/patches_factory"
MOD = {"lfo1": C.ms_lfo1, "lfo2": C.ms_lfo2, "lfo3": C.ms_lfo3, "lfo4": C.ms_lfo4, "lfo5": C.ms_lfo5, "lfo6": C.ms_lfo6,
       "ampeg": C.ms_ampeg, "filtereg": C.ms_filtereg, "velocity": C.ms_velocity, "keytrack": C.ms_keytrack,
       "modwheel": C.ms_modwheel, "random": C.ms_random_bipolar, "alternate": C.ms_alternate_bipolar}
for k in ("slfo1", "slfo2", "slfo3", "slfo4", "slfo5", "slfo6"):
    if hasattr(C, f"ms_{k}"): MOD[k] = getattr(C, f"ms_{k}")


FX_TYPES = ["Off", "Delay", "Reverb 1", "Phaser", "Rotary", "Distortion", "EQ", "Freq Shift", "Conditioner", "Chorus", "Vocoder", "Reverb 2", "Flanger",
            "Ring Mod", "Airwindows", "Neuron", "Graphic EQ", "Resonator", "CHOW", "Exciter", "Ensemble", "Combulator", "Nimbus", "Tape", "Treemonster",
            "Waveshaper", "Mid-Side Tool", "Spring Reverb", "Bonsai", "Audio In", "Floaty Delay", "Convolution"]


def find_patch(name):
    """名前（作った音 → 工場出荷の順）か、そのままのパスから .fxp を探す"""
    if not name: return None
    if os.path.exists(name): return name
    for base in (OWN, FACTORY):
        hits = sorted(glob.glob(os.path.join(base, "**", name if name.endswith(".fxp") else name + ".fxp"), recursive=True))
        if hits: return hits[0]
    raise FileNotFoundError(f"Surge のパッチが見つかりません: {name}")


class Synth:
    def __init__(self, sr=48000, patch=None):
        self.s = surgepy.createSurge(sr); self.sr = sr; self.bs = self.s.getBlockSize()
        if patch: self.s.loadPatch(find_patch(patch))
        self.refresh()

    def refresh(self):
        """パッチの中のつまみを「表示の名前 → つまみ」の表にする（種類を変えると名前が変わるので、そのたびに作り直す）"""
        for _ in range(64): self.s.process()   # FX の種類を変えたときは、何十回か動かしてから中身のつまみが使えるようになる（1回だけだと値が入らず、あとで既定に戻る）
        self.P = {}
        def walk(x):
            if isinstance(x, dict):
                for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
            elif type(x).__name__ == "SurgeNamedParamId" or "SurgeNamedParam" in repr(x):
                m = re.match(r"<SurgeNamedParam '(.*)'>", repr(x))
                if m: self.P[m.group(1)] = x
        walk(self.s.getPatch())

    def param(self, name):
        if name not in self.P:
            near = [k for k in self.P if name.lower().replace(" ", "") in k.lower().replace(" ", "")][:6]
            raise KeyError(f"つまみが見つかりません: {name}（近いもの: {near}）")
        return self.P[name]

    def set(self, name, value):
        p = self.param(name); lo, hi = self.s.getParamMin(p), self.s.getParamMax(p)
        mf = re.match(r"^(\d+)/(\d+)([td]?)$", value.strip()) if isinstance(value, str) else None
        if mf and "Rate" in name:      # 曲のテンポに合わせた速さ（"1/8"＝8分音符ごと、"1/4t"＝4分の3連、"1/8d"＝付点8分）。LFO の速さは log2(Hz)
            hzv = (getattr(self, "bpm", 120.0) / 60.0) * (int(mf.group(2)) / 4.0) / int(mf.group(1))
            hzv *= 1.5 if mf.group(3) == "t" else (2 / 3 if mf.group(3) == "d" else 1.0)
            self.s.setParamVal(p, max(lo, min(hi, float(np.log2(hzv))))); return self
        if isinstance(value, str) and value.strip().lower().endswith("db") and lo == 0 and hi == 1:   # 音量のつまみ（値の3乗が大きさ）に dB で
            self.s.setParamVal(p, min(1.0, 10 ** (float(value.strip()[:-2]) / 60))); return self
        if isinstance(value, str) and value.strip().endswith("%"):
            v = lo + (hi - lo) * float(value.strip()[:-1]) / 100
        elif isinstance(value, str) and name.endswith("FX Type"):   # FX の種類は表の番号で（順に試して切りかえると、FX が読みこまれず中身のつまみが使えなくなる）
            if value not in FX_TYPES: raise ValueError(f"FX の種類に「{value}」はありません（{FX_TYPES}）")
            v = FX_TYPES.index(value)
        elif isinstance(value, str):     # 表示の名前（種類の切りかえなど）
            for k in range(int(lo), int(hi) + 1):
                self.s.setParamVal(p, k); self.s.process()     # 表示は1回動かすと新しくなる（FX の種類など）
                if self.s.getParamDisplay(p).lower() == value.lower(): v = k; break
            else: raise ValueError(f"{name} に「{value}」はありません")
        else: v = float(value)
        self.s.setParamVal(p, max(lo, min(hi, v)))
        return self

    def apply(self, params):
        """種類（Type・Engine など）を先に決めてから、ほかのつまみを当てる。種類を変えると出てくるつまみ（FX の中身など）は次の回で当てる"""
        TYPE = ("Type", "Mode", "Configuration", "Engine")
        pending = sorted((params or {}).items(), key=lambda kv: 0 if kv[0].endswith(TYPE) else 1)
        for _ in range(4):
            later = []
            for k, v in pending:
                if k in self.P:
                    self.set(k, v)
                    if k.endswith(TYPE): self.refresh()
                else: later.append((k, v))
            self.refresh()
            if not later: return self
            pending = later
        raise KeyError(f"つまみが見つかりません: {[k for k, _ in pending]}")

    def mod(self, target, source, depth, scene=0, index=0):
        self.s.setModDepth01(self.param(target), self.s.getModSource(MOD[source]), float(depth), scene, index)
        return self

    def save(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True); self.s.savePatch(path); return path

    def render(self, events, bpm, tail=3.0, human_ms=0.0, seed=1, channel=0):
        """events: [{"t":拍, "dur":拍, "midi":音, "vel":1〜127}] を弾かせて、(n, 2) の float32 を返す"""
        spb = 60.0 / bpm; rng = np.random.default_rng(seed)
        acts = []
        for e in events:
            j = rng.normal(0, human_ms / 1000) if human_ms else 0.0
            on = max(0.0, e["t"] * spb + j); off = max(on + 0.01, (e["t"] + e["dur"]) * spb + j * 0.5)
            v = int(max(1, min(127, round(e.get("vel", 100)))))
            acts.append((on, 1, int(e["midi"]), v)); acts.append((off, 0, int(e["midi"]), 0))
        acts.sort(key=lambda a: (a[0], a[1]))          # 同じ時刻なら、離す → 押す の順
        end = (max(a[0] for a in acts) if acts else 0) + tail
        nblk = int(np.ceil(end * self.sr / self.bs)) + 1
        buf = self.s.createMultiBlock(nblk)
        blk = 0; i = 0
        held = {}
        while blk < nblk:
            # 次の出来事のある区画まで、まとめて進める
            nxt = int(acts[i][0] * self.sr / self.bs) if i < len(acts) else nblk
            if nxt > blk:
                n = min(nxt, nblk) - blk; self.s.processMultiBlock(buf, blk, n); blk += n; continue
            while i < len(acts) and int(acts[i][0] * self.sr / self.bs) <= blk:
                _, kind, m, v = acts[i]; i += 1
                if kind == 1:
                    if held.get(m): self.s.releaseNote(channel, m, 0)
                    self.s.playNote(channel, m, v, 0); held[m] = held.get(m, 0) + 1
                else:
                    if held.get(m):
                        held[m] -= 1
                        if held[m] == 0: self.s.releaseNote(channel, m, 0)
            self.s.processMultiBlock(buf, blk, 1); blk += 1
        out = buf.T[: int(end * self.sr)].astype(np.float32)
        return out


def cmd_render(inp, outp):
    import soundfile as sf
    d = json.load(open(inp))
    syn = Synth(d.get("sr", 48000), d.get("patch"))
    syn.bpm = float(d["bpm"])
    side = (find_patch(d["patch"])[:-4] + ".json") if d.get("patch") else None
    sync = dict(json.load(open(side)).get("sync", {})) if side and os.path.exists(side) else {}
    sync.update(d.get("sync") or {})
    for k, v in sync.items(): syn.set(k, v)   # テンポに合わせる速さ（作った音の .json に書いた既定 → 曲の JSON の sync で上書き）
    syn.apply(d.get("params", {}))
    for m in d.get("mods", []): syn.mod(*m)
    y = syn.render(d["events"], d["bpm"], d.get("tail", 3.0), d.get("human_ms", 0.0), d.get("seed", 1))
    peak = float(np.max(np.abs(y))) if len(y) else 0.0
    sf.write(outp, y, syn.sr, subtype="FLOAT")
    print(json.dumps({"seconds": len(y) / syn.sr, "peak": peak}))


def cmd_params(patch):
    syn = Synth(48000, patch if patch != "-" else None)
    for k, p in syn.P.items():
        print(f"{k}\t{syn.s.getParamVal(p):.4g}\t[{syn.s.getParamMin(p):.4g} … {syn.s.getParamMax(p):.4g}]\t{syn.s.getParamDisplay(p)}")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "render": cmd_render(sys.argv[2], sys.argv[3])
    elif len(sys.argv) >= 2 and sys.argv[1] == "params": cmd_params(sys.argv[2] if len(sys.argv) > 2 else "-")
    elif len(sys.argv) >= 2 and sys.argv[1] == "list":
        for base in (OWN, FACTORY):
            for f in sorted(glob.glob(os.path.join(base, "**", "*.fxp"), recursive=True)): print(os.path.relpath(f, base))
    else: print(__doc__)
