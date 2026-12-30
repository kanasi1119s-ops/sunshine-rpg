import { describe, expect, it } from "vitest";
import { crc32, storeZip } from "../../tools/composer/zip";

describe("作曲ソフトの保存: 1つのファイルを zip に入れる", () => {
  it("CRC32 が、決まった答えと同じ", () => {
    expect(crc32(new TextEncoder().encode("123456789"))).toBe(0xcbf43926);
  });
  it("名前（日本語）・大きさ・中身が、そのまま入る（python の zipfile で開けることも、作ったときに確かめた）", () => {
    const data = new Uint8Array(5000).map((_, i) => (i * 7) & 255);
    const name = "わたしの曲.wav";
    const z = storeZip(name, data);
    const v = new DataView(z.buffer);
    expect(v.getUint32(0, true)).toBe(0x04034b50);
    const n = v.getUint16(26, true);
    expect(new TextDecoder().decode(z.slice(30, 30 + n))).toBe(name);
    expect(v.getUint32(18, true)).toBe(5000);
    expect(z.slice(30 + n, 30 + n + 5000)).toEqual(data);
    const central = v.getUint32(z.length - 6, true);
    expect(v.getUint32(central, true)).toBe(0x02014b50);
    expect(v.getUint32(central + 16, true)).toBe(crc32(data));
  });
});
