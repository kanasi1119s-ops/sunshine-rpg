"""Surge 以外のシンセ（Dexed・Odin 2）を pedalboard で鳴らすための小道具（2026-12-03）。
人間「プロが使うような音源も欲しい」→「A許可！」（Dexed 1.1.1・Odin 2 の Linux 版を公式の GitHub から入れた）
  - set_state(plugin, blob): JUCE のプラグインの状態（VC2! で始まる中身）を、VST3 の IComponent に入れて読みこませる
  - odin_xml(path): Odin 2 のパッチ（.odin。JUCE の ValueTree をそのまま書いたもの）を読んで、プラグインの状態と同じ XML にする
  - dexed(plugin, voice): Dexed の各つまみを数字で設定する（DX7 の音作りを自分で書く）"""
import struct, re
import surgestate as S

def set_state(plugin, blob):
    raw = plugin.raw_state; x, m = S.split(raw)
    x2 = x[:m.start(1)] + S.jenc(blob) + x[m.end(1):]; xb = x2.encode()
    plugin.raw_state = raw[:4] + struct.pack("<I", len(xb)) + xb + raw[8 + struct.unpack("<I", raw[4:8])[0]:]
def get_state(plugin):
    x, m = S.split(plugin.raw_state); return S.jdec(m.group(1))
def vc2(xml):
    b = xml.encode("utf-8"); return b"VC2!" + struct.pack("<I", len(b) + 1) + b + b"\0"

class _R:
    def __init__(self, d): self.d = d; self.i = 0
    def byte(self): v = self.d[self.i]; self.i += 1; return v
    def cint(self):
        n = self.byte(); neg = n & 0x80; n &= 0x7f; v = int.from_bytes(self.d[self.i:self.i + n], "little"); self.i += n; return -v if neg else v
    def string(self):
        j = self.d.index(b"\0", self.i); s = self.d[self.i:j].decode("utf-8", "replace"); self.i = j + 1; return s
def _var(r):
    n = r.cint(); end = r.i + n; t = r.byte() if n else 9
    if t == 1: v = struct.unpack("<i", r.d[r.i:r.i + 4])[0]
    elif t == 2: v = True
    elif t == 3: v = False
    elif t == 4: v = struct.unpack("<d", r.d[r.i:r.i + 8])[0]
    elif t == 5: v = r.d[r.i:end].rstrip(b"\0").decode("utf-8", "replace")
    elif t == 6: v = struct.unpack("<q", r.d[r.i:r.i + 8])[0]
    else: v = ""
    r.i = end; return v
def _tree(r):
    name = r.string(); props = []
    for _ in range(r.cint()): k = r.string(); props.append((k, _var(r)))
    kids = [_tree(r) for _ in range(r.cint())]
    return name, props, kids
def _fmt(v):
    if isinstance(v, bool): return "1" if v else "0"
    if isinstance(v, float): return repr(v)
    return str(v)
def _esc(s): return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "&#10;")
def _xml(t):
    name, props, kids = t; a = "".join(f' {k}="{_esc(_fmt(v))}"' for k, v in props)
    return f"<{name}{a}/>" if not kids else f"<{name}{a}>" + "".join(_xml(k) for k in kids) + f"</{name}>"
def odin_xml(path):
    d = open(path, "rb").read(); t = _tree(_R(d)); return '<?xml version="1.0" encoding="UTF-8"?> ' + _xml(t)

def dexed(plugin, voice):
    """voice: {"algorithm":5, "feedback":6, "ops":[{"ratio":1, "fine":0, "detune":7, "level":99, "rates":[..4], "levels":[..4], "vel":2, "rs":0}, ...6]}（ops[0] が OP1）"""
    for k in ("algorithm", "feedback"):
        if k in voice: setattr(plugin, k, voice[k])
    for i, op in enumerate(voice["ops"], 1):
        P = f"op{i}_"
        setattr(plugin, P + "switch", True); setattr(plugin, P + "mode", False)
        setattr(plugin, P + "frequency_coarse", int(op.get("ratio", 1))); setattr(plugin, P + "frequency_fine", int(op.get("fine", 0)))
        setattr(plugin, P + "detune", int(op.get("detune", 7)) - 7); setattr(plugin, P + "output_level", int(op.get("level", 0)))
        for j, (rt, lv) in enumerate(zip(op.get("rates", [99, 50, 50, 50]), op.get("levels", [99, 90, 0, 0])), 1):
            setattr(plugin, P + f"eg_rate{j}", int(rt)); setattr(plugin, P + f"eg_level{j}", int(lv))
        setattr(plugin, P + "key_velocity", int(op.get("vel", 0))); setattr(plugin, P + "rate_scaling", int(op.get("rs", 0)))
