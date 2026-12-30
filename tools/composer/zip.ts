// 1つのファイルを、そのまま（圧縮なしで）zip に入れる。Claude の画面の中では、WAV・MIDI をそのまま保存できない決まりなので、zip にして渡す（2026-12-30）
const TABLE = /* @__PURE__ */ (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    t[n] = c >>> 0;
  }
  return t;
})();
export function crc32(b: Uint8Array): number {
  let c = 0xffffffff;
  for (let i = 0; i < b.length; i++) c = TABLE[(c ^ b[i]) & 255] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}
export function storeZip(name: string, data: Uint8Array): Uint8Array {
  const fn = new TextEncoder().encode(name);
  const crc = crc32(data);
  const head = (central: boolean): Uint8Array => {
    const b = new Uint8Array((central ? 46 : 30) + fn.length);
    const v = new DataView(b.buffer);
    v.setUint32(0, central ? 0x02014b50 : 0x04034b50, true);
    const o = central ? 6 : 4;
    if (central) v.setUint16(4, 20, true);
    v.setUint16(o, 20, true);
    v.setUint16(o + 2, 0x0800, true); // ファイル名は UTF-8
    v.setUint32(o + 10, crc, true);
    v.setUint32(o + 14, data.length, true);
    v.setUint32(o + 18, data.length, true);
    v.setUint16(o + 22, fn.length, true);
    b.set(fn, central ? 46 : 30);
    return b;
  };
  const a = head(false);
  const c = head(true);
  const end = new Uint8Array(22);
  const e = new DataView(end.buffer);
  e.setUint32(0, 0x06054b50, true);
  e.setUint16(8, 1, true);
  e.setUint16(10, 1, true);
  e.setUint32(12, c.length, true);
  e.setUint32(16, a.length + data.length, true);
  const out = new Uint8Array(a.length + data.length + c.length + 22);
  out.set(a, 0);
  out.set(data, a.length);
  out.set(c, a.length + data.length);
  out.set(end, a.length + data.length + c.length);
  return out;
}
