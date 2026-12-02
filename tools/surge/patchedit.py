"""Surge XT の .fxp パッチの中身（XML）を書きかえて、新しい .fxp を作る小道具。2026-12-03
人間「kawaiifutureベース用の音源もっと追加したい」→ プリセットを土台に、足りない動き（フィルターの開き・音の高さのうねりなど）だけ足す。
  set(params)  : <a_xxx type=".." value="..."/> の value を置きかえる
  mod(param, source, depth): その数値にモジュレーション（modrouting）を足す（同じ source があれば depth を置きかえ）
  write(path)  : 見出し（fxp の大きさ・sub3 の XML の長さ）を直して書き出す"""
import re, struct

class Patch:
    def __init__(self, path):
        d = open(path, "rb").read(); assert d[:4] == b"CcnK" and d[60:64] == b"sub3", path
        self.head = bytearray(d[:60]); sizes = struct.unpack("<7I", d[64:92]); self.wt = sizes[1:]
        self.xml = d[92:92 + sizes[0]].decode("utf-8", "replace"); self.rest = d[92 + sizes[0]:]
    def get(self, name):
        m = re.search(rf'<{name} type="\d+" value="([^"]+)"', self.xml); return m and m.group(1)
    def set(self, **kw):
        for k, v in kw.items():
            pat = rf'(<{k} type="\d+" value=")([^"]+)(")'
            if not re.search(pat, self.xml): raise KeyError(k)
            self.xml = re.sub(pat, lambda m: m.group(1) + (f"{v:.6f}" if isinstance(v, float) else str(v)) + m.group(3), self.xml, count=1)
        return self
    def mod(self, name, source, depth):
        m = re.search(rf'<{name} type="\d+" value="[^"]+"[^>]*?(/>|>)', self.xml)
        if not m: raise KeyError(name)
        r = f'<modrouting source="{source}" depth="{depth:.6f}" muted="0" source_index="0" source_scene="0" />'
        if m.group(1) == "/>":
            self.xml = self.xml[:m.end() - 2] + ">" + r + f"</{name}>" + self.xml[m.end():]
        else:
            end = self.xml.index(f"</{name}>", m.end()); body = self.xml[m.end():end]
            if re.search(rf'source="{source}"', body): body = re.sub(rf'(source="{source}" depth=")[^"]+', lambda q: q.group(1) + f"{depth:.6f}", body)
            else: body = r + body
            self.xml = self.xml[:m.end()] + body + self.xml[end:]
        return self
    def write(self, path):
        x = self.xml.encode("utf-8"); body = b"sub3" + struct.pack("<7I", len(x), *self.wt) + x + self.rest
        h = bytearray(self.head); struct.pack_into(">I", h, 56, len(body)); struct.pack_into(">I", h, 4, len(h) - 8 + len(body))
        open(path, "wb").write(bytes(h) + body); return path
