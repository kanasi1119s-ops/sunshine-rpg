// DAW 用の書き出しの部品（daw-lib.mjs）のテスト。  node --test tools/composer/daw-lib.test.mjs
// 本物のソフト（REAPER・Ardour）で開く確かめは daw-check.mjs。ここは、ソフトがなくても守れる決まりを確かめる。
import { test } from "node:test";
import assert from "node:assert";
import {
  SUPERCLOCK, ARDOUR_PPQN, readSmf, channelEvents, rescaleEvents, writeSmf0, tickToSec, notesOf, normalizeOverlaps, rewriteSmf,
  safeTrackNames, rppMidiLines, buildRpp, ardourTempoPoints, ardourBeatToSuperclock, buildArdourSession,
} from "./daw-lib.mjs";

const on = (tick, pitch, vel = 100, ch = 0) => ({ tick, status: 0x90 | ch, d1: pitch, d2: vel });
const off = (tick, pitch, ch = 0) => ({ tick, status: 0x80 | ch, d1: pitch, d2: 0 });

/** 形式1・2本（指揮者トラック＋音符のトラック）の小さな MIDI ファイルを手で作る。 */
function smallSmf({ division = 480, tempos = [[0, 500000]], notes = [], endTick = 1920, pc = null }) {
  const vlq = (n) => { const out = [n & 0x7f]; for (n >>>= 7; n > 0; n >>>= 7) out.unshift((n & 0x7f) | 0x80); return out; };
  const track = (bytes) => { const h = Buffer.alloc(8); h.write("MTrk", 0, "ascii"); h.writeUInt32BE(bytes.length, 4); return Buffer.concat([h, Buffer.from(bytes)]); };
  const cond = []; let prev = 0;
  for (const [tick, us] of tempos) { cond.push(...vlq(tick - prev), 0xff, 0x51, 0x03, (us >> 16) & 0xff, (us >> 8) & 0xff, us & 0xff); prev = tick; }
  cond.push(...vlq(endTick - prev), 0xff, 0x2f, 0x00);
  const body = []; prev = 0;
  if (pc !== null) body.push(0, 0xc0, pc);
  for (const e of notes) { body.push(...vlq(e.tick - prev), e.status, e.d1, e.d2); prev = e.tick; }
  body.push(...vlq(Math.max(0, endTick - prev)), 0xff, 0x2f, 0x00);
  const head = Buffer.alloc(14);
  head.write("MThd", 0, "ascii"); head.writeUInt32BE(6, 4); head.writeUInt16BE(1, 8); head.writeUInt16BE(2, 10); head.writeUInt16BE(division, 12);
  return Buffer.concat([head, track(cond), track(body)]);
}

test("MIDI ファイルを読む（テンポ・終わりの印・プログラムチェンジは2バイト）", () => {
  const smf = readSmf(smallSmf({ tempos: [[0, 500000], [960, 428571]], notes: [on(0, 60), off(480, 60)], pc: 5 }));
  assert.equal(smf.format, 1);
  assert.equal(smf.division, 480);
  assert.deepEqual(smf.tempos, [{ tick: 0, usPerQn: 500000 }, { tick: 960, usPerQn: 428571 }]);
  assert.equal(smf.endTick, 1920);
  assert.equal(smf.tracks.length, 2);
  assert.equal(smf.tracks[0].length, 0);
  assert.deepEqual(smf.tracks[1][0], { tick: 0, status: 0xc0, d1: 5, d2: undefined });
  assert.equal(notesOf(channelEvents(smf)).length, 1);
  assert.throws(() => readSmf(Buffer.from("RIFFxxxx")), /MIDI ファイルではありません/);
});

test("tick → 秒（途中でテンポが変わる）", () => {
  const tempos = [{ tick: 0, usPerQn: 500000 }, { tick: 960, usPerQn: 250000 }];
  assert.equal(tickToSec(0, 480, tempos), 0);
  assert.equal(tickToSec(480, 480, tempos), 0.5);
  assert.equal(tickToSec(960, 480, tempos), 1);
  assert.equal(tickToSec(1440, 480, tempos), 1.25);
});

test("形式0で書いて読み直すと、同じ音符になる（Ardour 用に細かさを変えても）", () => {
  const ev = [on(0, 60, 90), on(240, 64, 70, 1), off(480, 60), off(720, 64, 1)];
  const back = readSmf(writeSmf0(ev, 480, 1920));
  assert.equal(back.format, 0);
  assert.equal(back.tracks.length, 1);
  assert.equal(back.endTick, 1920);
  assert.deepEqual(back.tracks[0], ev);
  const scaled = rescaleEvents(ev, 480, ARDOUR_PPQN);
  assert.deepEqual(scaled.map((e) => e.tick), [0, 960, 1920, 2880]);
  assert.deepEqual(notesOf(readSmf(writeSmf0(scaled, ARDOUR_PPQN, 7680)).tracks[0]).map((n) => [n.start, n.end, n.pitch, n.vel, n.ch]), [[0, 1920, 60, 90, 0], [960, 2880, 64, 70, 1]]);
});

test("同じ高さが重なったら、先に鳴った音から閉じる（notesOf）", () => {
  const notes = notesOf([on(0, 60), on(100, 60), off(200, 60), off(300, 60)]);
  assert.deepEqual(notes.map((n) => [n.start, n.end]), [[0, 200], [100, 300]]);
});

test("重なりを直す: 後から鳴り始めた同じ高さは、前の音を次の音の頭で止める", () => {
  // 0〜960 の音が鳴っている途中（720）で、同じ高さをもう一度鳴らす
  const r = normalizeOverlaps([on(0, 60, 100), on(720, 60, 42), off(960, 60), off(1200, 60)], 480);
  assert.equal(r.trimmed, 1);
  assert.equal(r.merged, 0);
  assert.deepEqual(notesOf(r.events).map((n) => [n.start, n.end, n.vel]), [[0, 720, 100], [720, 1200, 42]]);
  // 同じ tick では「止める」が「鳴らす」より先に並ぶ（どのソフトで読んでも、2つめの音が切れない）
  const at720 = r.events.filter((e) => e.tick === 720).map((e) => e.status & 0xf0);
  assert.deepEqual(at720, [0x80, 0x90]);
});

test("重なりを直す: ほぼ同時（16分の1拍以内）の同じ高さは、1つにまとめる（長いほう・強いほう）", () => {
  const r = normalizeOverlaps([on(0, 60, 80), on(20, 60, 110), off(480, 60), off(900, 60)], 480);
  assert.equal(r.merged, 1);
  assert.equal(r.trimmed, 0);
  assert.deepEqual(notesOf(r.events).map((n) => [n.start, n.end, n.vel]), [[0, 900, 110]]);
});

test("重なりを直す: ドラムは、同じ tick のときだけまとめる（フラムを消さない）", () => {
  const flam = normalizeOverlaps([on(0, 38, 60, 9), on(20, 38, 110, 9), off(120, 38, 9), off(140, 38, 9)], 480);
  assert.equal(flam.merged, 0);
  assert.equal(flam.trimmed, 1);
  assert.deepEqual(notesOf(flam.events).map((n) => [n.start, n.end, n.vel]), [[0, 20, 60], [20, 140, 110]]);
  const same = normalizeOverlaps([on(0, 38, 60, 9), on(0, 38, 110, 9), off(120, 38, 9), off(140, 38, 9)], 480);
  assert.equal(same.merged, 1);
  assert.deepEqual(notesOf(same.events).map((n) => [n.start, n.end, n.vel]), [[0, 140, 110]]);
});

test("重なりを直す: 重なっていない音・ちがう高さ・ちがうチャンネル・音符以外は、そのまま", () => {
  const cc = { tick: 0, status: 0xb0, d1: 7, d2: 100 };
  const bend = { tick: 300, status: 0xe0, d1: 0, d2: 64 };
  const ev = [cc, on(0, 60), on(0, 64), on(0, 60, 100, 1), bend, off(480, 60), off(480, 64), off(480, 60, 1), on(480, 60), off(960, 60)];
  const r = normalizeOverlaps(ev, 480);
  assert.equal(r.trimmed + r.merged, 0);
  assert.equal(notesOf(r.events).length, 4);
  assert.ok(r.events.some((e) => e.status === 0xb0 && e.d1 === 7 && e.d2 === 100));
  assert.ok(r.events.some((e) => e.status === 0xe0 && e.tick === 300));
  // 直したあとは、どの時点でも、同じチャンネル・同じ高さの音が2つ同時に鳴っていない
  const sounding = new Set();
  for (const e of r.events) {
    const hi = e.status & 0xf0; if (hi !== 0x90 && hi !== 0x80) continue;
    const key = `${e.status & 0x0f}:${e.d1}`;
    if (hi === 0x90) { assert.ok(!sounding.has(key), `重なりが残っている ${key} @${e.tick}`); sounding.add(key); } else sounding.delete(key);
  }
});

test("重なりを直す: たくさん重なっても、直したあとは重なりが残らない", () => {
  // エコーつきの長い音のような形: 同じ高さを 360 tick おきに5回、どれも 960 tick の長さ
  const ev = [];
  for (let i = 0; i < 5; i++) { ev.push(on(i * 360, 72, 100 - i * 15)); }
  for (let i = 0; i < 5; i++) { ev.push(off(i * 360 + 960, 72)); }
  ev.sort((a, b) => a.tick - b.tick);
  const r = normalizeOverlaps(ev, 480);
  const notes = notesOf(r.events);
  assert.equal(notes.length, 5);
  for (let i = 1; i < notes.length; i++) assert.ok(notes[i - 1].end <= notes[i].start);
  assert.equal(notes[4].end, 4 * 360 + 960);
  assert.equal(r.trimmed, 4);
});

test("指揮者トラックはそのまま、音符のトラックだけ置きかえる（rewriteSmf）", () => {
  const src = smallSmf({ tempos: [[0, 500000], [960, 428571]], notes: [on(0, 60), on(100, 60), off(200, 60), off(300, 60)], endTick: 1920 });
  const fixed = normalizeOverlaps(channelEvents(readSmf(src)), 480);
  const out = readSmf(rewriteSmf(src, fixed.events, 1920));
  assert.equal(out.format, 1);
  assert.equal(out.tracks.length, 2);
  assert.deepEqual(out.tempos, [{ tick: 0, usPerQn: 500000 }, { tick: 960, usPerQn: 428571 }]);
  assert.equal(out.endTick, 1920);
  assert.deepEqual(notesOf(out.tracks[1]).map((n) => [n.start, n.end]), [[0, 100], [100, 300]]);
  // 1本めに音符があるファイル（指揮者トラックがない）は、ことわる
  const bad = writeSmf0([on(0, 60), off(10, 60)], 480, 100);
  assert.throws(() => rewriteSmf(bad, [], 100), /指揮者トラック/);
});

test("トラックの名前: 長い名前は切る・使えない字は置きかえる・同じ名前には番号", () => {
  assert.deepEqual(safeTrackNames(["ピアノ", "ピアノ", "ピアノ"]), ["ピアノ", "ピアノ 2", "ピアノ 3"]);
  assert.deepEqual(safeTrackNames(['a/b:c"d', "", null]), ["a-b-c-d", "track", "track 2"]);
  const long = safeTrackNames(["あ".repeat(60)])[0];
  assert.equal([...long].length, 40);
  assert.ok(long.endsWith("…"));
});

test("REAPER: 埋め込みの MIDI は、前の音からの tick・3バイト・最後に「全部の音を止める」", () => {
  const lines = rppMidiLines([{ tick: 0, status: 0xc0, d1: 5, d2: undefined }, on(0, 60, 100), off(480, 60)], 1920, "");
  assert.deepEqual(lines, ["E 0 c0 05 00", "E 0 90 3c 64", "E 480 80 3c 00", "E 1440 b0 7b 00"]);
});

test("REAPER: プロジェクトの文字（テンポ・拍子・マスターの音量・消音・音と MIDI のアイテム）", () => {
  const rpp = buildRpp({
    num: 3, den: 4, masterGain: 0.6412,
    tempoPoints: [{ sec: 0, bpm: 120 }, { sec: 2, bpm: 90 }],
    tracks: [
      { name: "ピアノ", muted: false, items: [{ kind: "wave", file: "audio/01-piano.wav", length: 12.5, name: "ピアノ" }] },
      { name: 'MIDI "歌"', muted: true, items: [{ kind: "midi", division: 480, lines: rppMidiLines([on(0, 60), off(480, 60)], 960), length: 12.5, name: "MIDI" }] },
      { name: "flac", muted: false, items: [{ kind: "wave", file: "audio/02.flac", length: 1, name: "flac" }] },
    ],
  });
  assert.ok(rpp.startsWith('<REAPER_PROJECT 0.1 "7.0" 0\n'));
  assert.ok(rpp.includes("\n  TEMPO 120 3 4\n"));
  assert.ok(rpp.includes("\n  MASTER_VOLUME 0.6412 0 -1 -1 1\n"));
  // テンポの点: 1つめにだけ拍子（分子 + 分母×65536）がつく
  assert.ok(rpp.includes(`    PT 0.000000000000 120.0000000000 1 ${3 + 4 * 65536} 0 1\n`));
  assert.ok(rpp.includes("    PT 2.000000000000 90.0000000000 1\n"));
  assert.equal((rpp.match(/<TRACK /g) ?? []).length, 3);
  assert.deepEqual([...rpp.matchAll(/MUTESOLO (\d) 0 0/g)].map((m) => m[1]), ["0", "1", "0"]);
  assert.ok(rpp.includes('      <SOURCE WAVE\n        FILE "audio/01-piano.wav"\n      >'));
  assert.ok(rpp.includes('      <SOURCE FLAC\n        FILE "audio/02.flac"\n      >'));
  assert.ok(rpp.includes("      <SOURCE MIDI\n        HASDATA 1 480 QN\n        E 0 90 3c 64\n"));
  assert.ok(rpp.includes(`    NAME "MIDI '歌'"`)); // 名前の中の " は ' に
  // かっこの数が合っている（行の頭の < と、行だけの >）
  const opens = rpp.split("\n").filter((l) => l.trimStart().startsWith("<")).length;
  const closes = rpp.split("\n").filter((l) => l.trim() === ">").length;
  assert.equal(opens, closes);
  // テンポが1つだけなら、テンポの点は書かない
  assert.ok(!buildRpp({ tempoPoints: [{ sec: 0, bpm: 100 }], tracks: [] }).includes("TEMPOENVEX"));
});

test("Ardour: テンポの時刻は、4分音符1つ分を整数に丸めてから数える（Ardour と同じ数え方）", () => {
  assert.equal(SUPERCLOCK % 44100, 0);
  assert.equal(SUPERCLOCK % 48000, 0);
  const pts = ardourTempoPoints([{ beat: 0, bpm: 120 }, { beat: 4, bpm: 140 }]);
  assert.equal(pts[0].sclock, 0);
  assert.equal(pts[1].sclock, 2 * SUPERCLOCK); // 120 で 4拍 ＝ 2秒
  const spqn140 = Math.round((60 / 140) * SUPERCLOCK);
  assert.equal(ardourBeatToSuperclock(pts, 4), 2 * SUPERCLOCK);
  assert.equal(ardourBeatToSuperclock(pts, 5), 2 * SUPERCLOCK + spqn140);
  assert.equal(ardourBeatToSuperclock(pts, 2.5), 1.25 * SUPERCLOCK);
});

test("Ardour: セッションの文字（音源・区間・プレイリスト・トラック・テンポ・拍子・id が重ならない）", () => {
  const xml = buildArdourSession({
    name: "test-song", sampleRate: 44100, num: 2, den: 4,
    tempoSegs: [{ beat: 0, bpm: 120 }, { beat: 8, bpm: 96 }], totalBeats: 16,
    audio: [{ name: "ピアノ & <歌>", file: "01-piano.wav", frames: 441000, channels: 2 }],
    midi: [{ name: "MIDI ピアノ", file: "01-piano.mid", beats: 16 }],
    muteMidi: true, masterGain: 0.5,
  });
  assert.ok(xml.startsWith('<?xml version="1.0" encoding="UTF-8"?>\n<Session version="'));
  assert.ok(xml.includes('name="test-song" sample-rate="44100"'));
  // 音はステレオ1本＝音源2つ（左・右）、MIDI は音源1つ
  assert.equal((xml.match(/<Source name="01-piano\.wav"[^>]*type="audio"/g) ?? []).length, 2);
  assert.ok(xml.includes('channel="0"') && xml.includes('channel="1"'));
  assert.equal((xml.match(/<Source name="01-piano\.mid"[^>]*type="midi"/g) ?? []).length, 1);
  // 区間の長さ: 音はサンプル数×(1秒の単位÷サンプルレート)、MIDI は拍×1920
  assert.ok(xml.includes(`length="a${441000 * (SUPERCLOCK / 44100)}@a0"`));
  assert.ok(xml.includes(`length="b${16 * ARDOUR_PPQN}@b0"`));
  // 名前の中の & < > は、XML の書き方に直す
  assert.ok(xml.includes('name="ピアノ &amp; &lt;歌&gt;"'));
  assert.ok(!xml.includes("<歌>"));
  // トラック: マスター＋音＋MIDI。MIDI は消音、音は消音なし
  assert.equal((xml.match(/<Route /g) ?? []).length, 3);
  assert.equal((xml.match(/<Playlist /g) ?? []).length, 2);
  const routeOf = (name) => xml.slice(xml.indexOf(`<Route `, xml.indexOf(`name="${name}"`) - 200));
  assert.ok(/<MuteMaster [^>]*muted="1"/.test(routeOf("MIDI ピアノ").split("</Route>")[0]));
  // マスターの音量と、マスターの入力（音のトラックの出力がつながる）
  assert.ok(xml.includes('flags="GainLike" value="0.5"'));
  assert.ok(xml.includes('<Connection other="ピアノ &amp; &lt;歌&gt;/audio_out 1"/>'));
  // テンポ2つ・拍子 2/4
  assert.equal((xml.match(/<Tempo npm=/g) ?? []).length, 2);
  assert.ok(xml.includes('<Tempo npm="96" enpm="96"'));
  assert.ok(xml.includes(`sclock="${4 * SUPERCLOCK}" quarters="8:0" bbt="5|1|0"`)); // 120 で 8拍 ＝ 4秒、2/4 なら5小節め
  assert.ok(xml.includes('<Meter note-value="4" divisions-per-bar="2"'));
  // 埋め残しがない・id が重ならない・id-counter はいちばん大きい id より大きい
  assert.ok(!xml.includes("{{"));
  const ids = [...xml.matchAll(/(?<![\w-])id="(\d+)"/g)].map((m) => Number(m[1]));
  // 同じ id が2回出てよいのは、トラックに置いた区間だけ（区間の一覧 <Regions> と、プレイリストの中の両方に書く。Ardour 自身の書き方）
  const twice = [...new Set(ids.filter((id, i) => ids.indexOf(id) !== i))];
  assert.equal(twice.length, 2);
  for (const id of twice) {
    assert.equal(ids.filter((x) => x === id).length, 2);
    assert.equal((xml.match(new RegExp(`<Region [^>]*(?<![\\w-])id="${id}"[^>]*whole-file="0"|<Region [^>]*whole-file="0"[^>]*(?<![\\w-])id="${id}"`, "g")) ?? []).length, 2);
  }
  const counter = Number(/id-counter="(\d+)"/.exec(xml)[1]);
  assert.ok(counter > Math.max(...ids));
  // 開くタグと閉じるタグの数が合っている
  for (const tag of ["Route", "Playlist", "Region", "Sources", "Regions", "Routes", "Playlists", "TempoMap", "Session"]) {
    const open = (xml.match(new RegExp(`<${tag}[ >]`, "g")) ?? []).length;
    const selfClose = (xml.match(new RegExp(`<${tag} [^>]*/>`, "g")) ?? []).length;
    const close = (xml.match(new RegExp(`</${tag}>`, "g")) ?? []).length;
    assert.equal(open - selfClose, close, tag);
  }
  // 割り切れないサンプルレートは、ことわる
  assert.throws(() => buildArdourSession({ name: "x", sampleRate: 44101, tempoSegs: [{ beat: 0, bpm: 120 }], totalBeats: 4 }), /割り切れません/);
});
