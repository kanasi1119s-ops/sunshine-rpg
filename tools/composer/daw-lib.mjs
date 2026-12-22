// DAW 用の書き出しの部品（2026-12-23）。daw-export.mjs（書き出し）と daw-check.mjs（確かめ）が使う。
//   ・MIDI ファイル（SMF）の読み書き
//   ・REAPER のプロジェクト（.RPP）の文字
//   ・Ardour のセッション（.ardour）の文字
// 形は、本物で確かめて決めた:
//   REAPER 7.86 … 書き出した RPP を開いて保存し直し、REAPER 自身が書く形（プログラムチェンジは3バイト、テンポの点は PT 行）に合わせた。
//   Ardour 8.4  … ardour8-lua が作った空のセッション（ardour-template.mjs）に、音源・区間（リージョン）・テンポを書き足す。
import crypto from "crypto";
import * as T from "./ardour-template.mjs";

/** Ardour の時間の単位（1秒 ＝ 282240000）。44.1kHz でも 48kHz でも、1サンプルが整数になる。 */
export const SUPERCLOCK = 282240000;
/** Ardour の拍の細かさ（4分音符 ＝ 1920）。 */
export const ARDOUR_PPQN = 1920;

// ------------------------------------------------------------------ MIDI（SMF）

/** SMF を読む。tracks＝トラックごとのチャンネルメッセージ（絶対 tick）、tempos＝テンポの変わり目、endTick＝いちばん遅い終わりの印。 */
export function readSmf(input) {
  const buf = Buffer.isBuffer(input) ? input : Buffer.from(input);
  if (buf.toString("ascii", 0, 4) !== "MThd") throw new Error("MIDI ファイルではありません");
  const hlen = buf.readUInt32BE(4);
  const format = buf.readUInt16BE(8);
  const division = buf.readUInt16BE(12);
  let p = 8 + hlen;
  const tracks = []; const tempos = []; let endTick = 0;
  while (p + 8 <= buf.length) {
    const id = buf.toString("ascii", p, p + 4), len = buf.readUInt32BE(p + 4);
    p += 8;
    const end = p + len;
    if (id === "MTrk") {
      const ev = []; let q = p, tick = 0, running = 0;
      const vlq = () => { let v = 0, b; do { b = buf[q++]; v = (v << 7) | (b & 0x7f); } while (b & 0x80); return v; };
      while (q < end) {
        tick += vlq();
        let st = buf[q];
        if (st & 0x80) q++; else st = running;
        if (st === 0xff) {
          const type = buf[q++]; const l = vlq();
          if (type === 0x51 && l === 3) tempos.push({ tick, usPerQn: (buf[q] << 16) | (buf[q + 1] << 8) | buf[q + 2] });
          if (type === 0x2f) endTick = Math.max(endTick, tick);
          q += l; continue;
        }
        if (st === 0xf0 || st === 0xf7) { q += vlq(); continue; }
        running = st;
        const hi = st & 0xf0;
        const d1 = buf[q++];
        const d2 = hi === 0xc0 || hi === 0xd0 ? undefined : buf[q++];
        ev.push({ tick, status: st, d1, d2 });
      }
      tracks.push(ev);
    }
    p = end;
  }
  tempos.sort((a, b) => a.tick - b.tick);
  return { format, division, tracks, tempos, endTick };
}

/** 全トラックのチャンネルメッセージを、時間の順に1本にまとめる（同じ tick の中は、元の順のまま）。 */
export function channelEvents(smf) {
  const all = [];
  smf.tracks.forEach((t, ti) => t.forEach((e, i) => all.push({ ...e, _k: ti * 1e7 + i })));
  all.sort((a, b) => a.tick - b.tick || a._k - b._k);
  return all.map(({ _k, ...e }) => e);
}

/** tick の細かさを変える（例: 480 → 1920）。 */
export function rescaleEvents(events, from, to) {
  if (from === to) return events;
  return events.map((e) => ({ ...e, tick: Math.round((e.tick * to) / from) }));
}

const vlqBytes = (n) => {
  const out = [n & 0x7f];
  for (n >>>= 7; n > 0; n >>>= 7) out.unshift((n & 0x7f) | 0x80);
  return out;
};

/** トラック1本だけの SMF（形式0）を書く。Ardour は MIDI の区間1つにつき、トラック1本のファイルを読む。 */
export function writeSmf0(events, division, endTick) {
  const body = []; let prev = 0;
  for (const e of events) {
    body.push(...vlqBytes(e.tick - prev), e.status, e.d1, ...(e.d2 === undefined ? [] : [e.d2]));
    prev = e.tick;
  }
  body.push(...vlqBytes(Math.max(0, endTick - prev)), 0xff, 0x2f, 0x00);
  const head = Buffer.alloc(14);
  head.write("MThd", 0, "ascii"); head.writeUInt32BE(6, 4); head.writeUInt16BE(0, 8); head.writeUInt16BE(1, 10); head.writeUInt16BE(division, 12);
  const trk = Buffer.alloc(8);
  trk.write("MTrk", 0, "ascii"); trk.writeUInt32BE(body.length, 4);
  return Buffer.concat([head, trk, Buffer.from(body)]);
}

/** tick → 秒（ファイルの中のテンポの印で数える）。 */
export function tickToSec(tick, division, tempos) {
  let sec = 0, last = 0, us = 500000;
  for (const t of tempos) {
    if (t.tick >= tick) break;
    sec += ((t.tick - last) * us) / 1e6 / division;
    last = t.tick; us = t.usPerQn;
  }
  return sec + ((tick - last) * us) / 1e6 / division;
}

/** 音符の一覧（鳴り始め・終わりの tick、チャンネル、高さ、強さ）。同じ高さが重なったら、先に鳴ったものから閉じる。 */
export function notesOf(events) {
  const open = new Map(); const notes = [];
  for (const e of events) {
    const hi = e.status & 0xf0, ch = e.status & 0x0f;
    if (hi !== 0x90 && hi !== 0x80) continue;
    const key = ch * 128 + e.d1;
    if (hi === 0x90 && e.d2 > 0) {
      if (!open.has(key)) open.set(key, []);
      open.get(key).push({ start: e.tick, ch, pitch: e.d1, vel: e.d2 });
    } else {
      const q = open.get(key);
      if (q && q.length) { const n = q.shift(); notes.push({ ...n, end: e.tick }); }
    }
  }
  notes.sort((a, b) => a.start - b.start || a.pitch - b.pitch);
  return notes;
}

/** ドラムのチャンネル（10番＝0から数えて9）。 */
const DRUM_CHANNEL = 9;

/**
 * 同じチャンネルで、同じ高さの音が重なっている所を、どのソフトでも同じに読める形に直す。
 *
 * なぜ必要か（2026-12-23、REAPER で開いて分かった）: MIDI では「同じ高さの音が鳴っている間に、もう一度同じ高さを鳴らす」と、
 * どの「音を止める」がどちらの音のものか決まっていない。作曲ソフトの音源と Ardour は「先に鳴った音から止める」と読むが、
 * REAPER は「最初の止めるで、鳴っている同じ高さを全部止める」と読む。すると、2つめの音がほんの一瞬で切れてしまう。
 *
 * 直し方（ピアノロールで「重なった音を直す」のと同じ）:
 *   ・ほぼ同時（mergeTicks 以内）に鳴り始めた同じ高さ … 1つの音にまとめる（長いほうの終わりまで・強いほうの強さ）。重ねて弾いた音。
 *   ・それより後に鳴り始めた同じ高さ … 前の音を、次の音の鳴り始めで止める。弾き直し。
 *   ・ドラムは、まとめない（同じ tick のときだけまとめる）。フラム（装飾の2度打ち）を消さないため。
 * 音符以外（コントロールチェンジ・ピッチベンドなど）は、そのまま。
 */
export function normalizeOverlaps(events, division = 480) {
  const mergeTicks = Math.round(division / 16);
  const byKey = new Map(); const others = [];
  const open = new Map();
  events.forEach((e, i) => {
    const hi = e.status & 0xf0, ch = e.status & 0x0f;
    if (hi !== 0x90 && hi !== 0x80) { others.push({ ...e, _i: i }); return; }
    const key = ch * 128 + e.d1;
    if (hi === 0x90 && e.d2 > 0) {
      if (!open.has(key)) open.set(key, []);
      open.get(key).push({ start: e.tick, ch, pitch: e.d1, vel: e.d2, end: null, _i: i });
    } else {
      const q = open.get(key);
      if (q && q.length) {
        const n = q.shift(); n.end = e.tick;
        if (!byKey.has(key)) byKey.set(key, []);
        byKey.get(key).push(n);
      }
    }
  });
  let trimmed = 0, merged = 0;
  const notes = [];
  for (const list of byKey.values()) {
    list.sort((a, b) => a.start - b.start || a._i - b._i);
    let cur = null;
    for (const n of list) {
      if (cur && n.start < cur.end) {
        const near = n.ch === DRUM_CHANNEL ? n.start === cur.start : n.start - cur.start <= mergeTicks;
        if (near) { cur.end = Math.max(cur.end, n.end); cur.vel = Math.max(cur.vel, n.vel); merged++; continue; }
        cur.end = n.start; trimmed++;
      }
      cur = { ...n }; notes.push(cur);
    }
  }
  // 並べ直す: 同じ tick の中は「止める → 音符以外 → 鳴らす」の順（止めてから、同じ高さを鳴らし直す）
  const out = [];
  for (const n of notes) {
    if (n.end <= n.start) continue;
    out.push({ tick: n.start, status: 0x90 | n.ch, d1: n.pitch, d2: n.vel, _p: 2, _i: n._i });
    out.push({ tick: n.end, status: 0x80 | n.ch, d1: n.pitch, d2: 0, _p: 0, _i: n._i });
  }
  for (const e of others) out.push({ ...e, _p: 1 });
  out.sort((a, b) => a.tick - b.tick || a._p - b._p || a._i - b._i);
  return { events: out.map(({ _p, _i, ...e }) => e), trimmed, merged };
}

/**
 * 元の MIDI ファイル（1本めのトラック＝テンポ・拍子・印だけの「指揮者トラック」）の指揮者トラックをそのまま使い、
 * 音符のトラックを events で置きかえたファイルを作る（形式1・トラック2本）。
 */
export function rewriteSmf(original, events, endTick) {
  const buf = Buffer.isBuffer(original) ? original : Buffer.from(original);
  const hlen = buf.readUInt32BE(4);
  const division = buf.readUInt16BE(12);
  const p = 8 + hlen;
  if (buf.toString("ascii", p, p + 4) !== "MTrk") throw new Error("MIDI の1本めのトラックが読めません");
  const len = buf.readUInt32BE(p + 4);
  const conductor = buf.subarray(p, p + 8 + len);
  if (readSmf(Buffer.concat([buf.subarray(0, p), conductor])).tracks[0]?.length) throw new Error("MIDI の1本めのトラックに音符があります（指揮者トラックのはず）");
  const body = writeSmf0(events, division, endTick).subarray(14); // MTrk から後ろ
  const head = Buffer.alloc(14);
  head.write("MThd", 0, "ascii"); head.writeUInt32BE(6, 4); head.writeUInt16BE(1, 8); head.writeUInt16BE(2, 10); head.writeUInt16BE(division, 12);
  return Buffer.concat([head, conductor, body]);
}

// ------------------------------------------------------------------ 名前

/** トラックの名前を、DAW で困らない形にそろえる（長すぎる名前を切る・使えない字を置きかえる・同じ名前に番号をつける）。 */
export function safeTrackNames(names, max = 40) {
  const seen = new Map();
  return names.map((raw) => {
    let s = String(raw ?? "").replace(/[\u0000-\u001f]/g, " ").replace(/[:/\\"<>|]/g, "-").trim() || "track";
    if ([...s].length > max) s = [...s].slice(0, max - 1).join("") + "…";
    const n = (seen.get(s) ?? 0) + 1; seen.set(s, n);
    return n > 1 ? `${s} ${n}` : s;
  });
}

// ------------------------------------------------------------------ REAPER（.RPP）

const hex2 = (n) => n.toString(16).padStart(2, "0");
const rppGuid = () => `{${crypto.randomUUID().toUpperCase()}}`;
const rppStr = (s) => `"${String(s).replace(/"/g, "'")}"`;

/**
 * MIDI を、RPP の埋め込みの形（E 前の音からの tick ステータス データ…）にする。
 * ・プログラムチェンジとチャンネルプレッシャーも3バイトで書く（REAPER 自身の書き方）。
 * ・最後に「全部の音を止める」(b0 7b 00) を曲の終わりの位置に置く。REAPER は、これを MIDI の長さの印として使う。
 */
export function rppMidiLines(events, endTick, indent = "        ") {
  const lines = []; let prev = 0;
  for (const e of events) {
    lines.push(`${indent}E ${e.tick - prev} ${hex2(e.status)} ${hex2(e.d1)} ${hex2(e.d2 === undefined ? 0 : e.d2)}`);
    prev = e.tick;
  }
  lines.push(`${indent}E ${Math.max(0, endTick - prev)} b0 7b 00`);
  return lines;
}

function rppItem(it) {
  const head = [
    "    <ITEM",
    "      POSITION 0",
    "      SNAPOFFS 0",
    `      LENGTH ${it.length.toFixed(9)}`,
    "      LOOP 0",
    "      ALLTAKES 0",
    `      NAME ${rppStr(it.name)}`,
    "      VOLPAN 1 0 1 -1",
    it.kind === "midi" ? "      SOFFS 0 0" : "      SOFFS 0",
    "      PLAYRATE 1 1 0 -1 0 0.0025",
  ];
  const src = it.kind === "wave"
    ? [`      <SOURCE ${/\.flac$/i.test(it.file) ? "FLAC" : "WAVE"}`, `        FILE ${rppStr(it.file)}`, "      >"]
    : ["      <SOURCE MIDI", `        HASDATA 1 ${it.division} QN`, ...it.lines, "      >"];
  return [...head, ...src, "    >"];
}

/**
 * REAPER のプロジェクト。
 * tempoPoints＝[{sec, bpm}]（1つめは 0 秒）。2つ以上あれば、テンポの点（四角＝その位置でいきなり変わる）として書く。
 * masterGain＝マスターの音量（1＝そのまま）。音を全部足すと割れるときに、下げておく。
 * tracks＝[{name, muted, items:[{kind:"wave", file, length, name} | {kind:"midi", division, lines, length, name}]}]
 */
export function buildRpp({ num = 4, den = 4, tempoPoints, tracks, masterGain = 1 }) {
  const bpm = tempoPoints[0].bpm;
  const out = [
    '<REAPER_PROJECT 0.1 "7.0" 0',
    "  RIPPLE 0",
    "  GROUPOVERRIDE 0 0 0",
    "  AUTOXFADE 129",
    `  TEMPO ${fmt(bpm)} ${num} ${den}`,
    `  MASTER_VOLUME ${fmt(masterGain)} 0 -1 -1 1`,
  ];
  if (tempoPoints.length > 1) {
    out.push("  <TEMPOENVEX", "    ACT 1 -1", "    VIS 1 0 1", "    LANEHEIGHT 0 0", "    ARM 0", "    DEFSHAPE 1 -1 -1");
    tempoPoints.forEach((p, i) => {
      // 1つめの点には拍子も書く（分子 + 分母×65536）
      out.push(`    PT ${p.sec.toFixed(12)} ${p.bpm.toFixed(10)} 1${i === 0 ? ` ${num + den * 65536} 0 1` : ""}`);
    });
    out.push("  >");
  }
  for (const t of tracks) {
    out.push(`  <TRACK ${rppGuid()}`, `    NAME ${rppStr(t.name)}`, "    VOLPAN 1 0 -1 -1 1", `    MUTESOLO ${t.muted ? 1 : 0} 0 0`);
    for (const it of t.items) out.push(...rppItem(it));
    out.push("  >");
  }
  out.push(">", "");
  return out.join("\n");
}

const fmt = (n) => String(Math.round(n * 1e6) / 1e6);

// ------------------------------------------------------------------ Ardour（.ardour）

const xmlEsc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

/** ひな形の id="数字" を新しい番号に付けかえ、{{…}} を埋める。 */
function instantiate(tpl, vars, nextId) {
  let s = tpl;
  for (const [k, v] of Object.entries(vars)) s = s.split(`{{${k}}}`).join(v);
  const map = new Map();
  return s.replace(/(?<![\w-])id="(\d+)"/g, (_, old) => {
    if (!map.has(old)) map.set(old, nextId());
    return `id="${map.get(old)}"`;
  });
}

/** 複数行をさしこむ（さしこむ先の字下げにそろえる）。 */
function fillLines(text, key, lines) {
  return text.split("\n").flatMap((l) => {
    if (!l.includes(`{{${key}}}`)) return [l];
    const ind = l.slice(0, l.length - l.trimStart().length);
    return lines.map((x) => ind + x);
  }).join("\n");
}

const triggers = (tpl) => Array.from({ length: 16 }, (_, i) => tpl.replace("{{INDEX}}", String(i))).join("\n");
const indentBlock = (text, n) => text.split("\n").map((l) => " ".repeat(n) + l).join("\n");

/** 拍（4分音符）→ Ardour の「拍:tick」。 */
const quartersStr = (beats) => {
  const ticks = Math.round(beats * ARDOUR_PPQN);
  return `${Math.floor(ticks / ARDOUR_PPQN)}:${ticks % ARDOUR_PPQN}`;
};
/** 拍（4分音符）→ 小節|拍|tick（拍子の1つ分＝4/分母 拍）。 */
const bbtStr = (beats, num, den) => {
  const perGrid = (4 * ARDOUR_PPQN) / den;                 // 拍子の1つ分の tick
  const ticks = Math.round(beats * ARDOUR_PPQN);
  const grid = Math.floor(ticks / perGrid);
  return `${Math.floor(grid / num) + 1}|${(grid % num) + 1}|${ticks - grid * perGrid}`;
};

/**
 * テンポの区間 [{beat, bpm}] に、Ardour と同じ数え方の時刻（superclock）をつける。
 * Ardour は「4分音符1つ分の superclock」を整数に丸めてから数えるので、同じ丸め方にする。
 */
export function ardourTempoPoints(segs) {
  const out = []; let sclock = 0;
  segs.forEach((s, i) => {
    if (i > 0) {
      const prev = segs[i - 1];
      const spqn = Math.round((60 / prev.bpm) * SUPERCLOCK);
      const dTicks = Math.round((s.beat - prev.beat) * ARDOUR_PPQN);
      sclock += Math.round((spqn * dTicks) / ARDOUR_PPQN);
    }
    out.push({ beat: s.beat, bpm: s.bpm, sclock });
  });
  return out;
}

/** Ardour の数え方で、拍 → superclock。 */
export function ardourBeatToSuperclock(points, beat) {
  let i = 0;
  while (i + 1 < points.length && points[i + 1].beat <= beat + 1e-9) i++;
  const p = points[i];
  const spqn = Math.round((60 / p.bpm) * SUPERCLOCK);
  return p.sclock + Math.round((spqn * Math.round((beat - p.beat) * ARDOUR_PPQN)) / ARDOUR_PPQN);
}

const REGION_FLAGS = 'muted="0" opaque="1" locked="0" video-locked="0" automatic="0"';
const REGION_FLAGS2 = 'import="0" external="0" sync-marked="0" left-of-split="0" right-of-split="0" hidden="0" position-locked="0" valid-transients="0"';

function audioRegionXml(r, whole) {
  const srcs = r.sources.map((id, i) => `source-${i}="${id}"`).join(" ");
  const masters = r.sources.map((id, i) => `master-source-${i}="${id}"`).join(" ");
  return [
    `<Region name="${xmlEsc(r.name)}" ${REGION_FLAGS} whole-file="${whole ? 1 : 0}" ${REGION_FLAGS2} start="a0" length="a${r.length}@a0" sync-position="a0" layer="0" stretch="1" shift="1" layering-index="0" tags="" contents="0" envelope-active="0" default-fade-in="1" default-fade-out="1" fade-in-active="1" fade-out-active="1" scale-amplitude="1" id="${r.id}" type="audio" first-edit="nothing" ${srcs} ${masters} channels="${r.sources.length}">`,
    '  <Envelope default="yes"/>',
    '  <FadeIn default="yes"/>',
    '  <FadeOut default="yes"/>',
    "</Region>",
  ].join("\n");
}

function midiRegionXml(r, whole) {
  return `<Region name="${xmlEsc(r.name)}" ${REGION_FLAGS} whole-file="${whole ? 1 : 0}" ${REGION_FLAGS2} start="b0" length="b${r.length}@b0" sync-position="b0" layer="0" stretch="1" shift="1" layering-index="0" tags="" contents="0" id="${r.id}" type="midi" first-edit="nothing" source-0="${r.source}" master-source-0="${r.source}"/>`;
}

/**
 * Ardour のセッション（.ardour の文字）を作る。
 *   name        … セッションの名前（フォルダ名・ファイル名・interchange の下のフォルダ名と同じにする。半角の英数字とハイフン）
 *   sampleRate  … 音のファイルのサンプルレート（全部同じにそろえておく）
 *   num/den     … 拍子
 *   tempoSegs   … [{beat, bpm}]（1つめは beat 0）
 *   totalBeats  … 曲の長さ（4分音符の数）
 *   audio       … [{name, file, frames, channels}]（file は interchange/<name>/audiofiles の中の名前）
 *   midi        … [{name, file, beats}]（file は interchange/<name>/midifiles の中の名前。beats＝区間の長さ）
 *   muteMidi    … MIDI のトラックを消音にする（音のトラックと二重に鳴らないように）
 *   masterGain  … マスターの音量（1＝そのまま）
 */
export function buildArdourSession({ name, sampleRate, num = 4, den = 4, tempoSegs, totalBeats, audio = [], midi = [], muteMidi = false, masterGain = 1, createdWith = "Sunshine Composer daw-export" }) {
  let counter = 100;
  const nextId = () => String(++counter);
  const perFrame = SUPERCLOCK / sampleRate;
  if (!Number.isInteger(perFrame)) throw new Error(`サンプルレート ${sampleRate} は Ardour の時間の単位に割り切れません`);
  const tempo = ardourTempoPoints(tempoSegs);

  const sources = []; const regions = []; const playlists = []; const routes = [];
  const masterIn1 = [], masterIn2 = [];
  let order = 1;
  let endClock = ardourBeatToSuperclock(tempo, totalBeats);

  for (const a of audio) {
    const srcIds = Array.from({ length: a.channels }, () => nextId());
    srcIds.forEach((id, ch) => sources.push(`<Source name="${xmlEsc(a.file)}" take-id="" type="audio" flags="" id="${id}" channel="${ch}" origin="" gain="1"/>`));
    const length = a.frames * perFrame;
    endClock = Math.max(endClock, length);
    const base = a.file.replace(/\.[^.]+$/, "");
    const whole = { id: nextId(), name: base, sources: srcIds, length };
    const reg = { id: nextId(), name: `${a.name}.1`, sources: srcIds, length };
    regions.push(audioRegionXml(whole, true), audioRegionXml(reg, false));
    const playlistId = nextId();
    const route = instantiate(fillLines(T.AUDIO_ROUTE_XML, "TRIGGERS", triggers(T.AUDIO_TRIGGER_XML).split("\n")), { NAME: xmlEsc(a.name), PLAYLIST: playlistId, ORDER: String(order++), MUTED: "0" }, nextId);
    const routeId = /^<Route [^>]*? id="(\d+)"/.exec(route)[1];
    routes.push(route);
    playlists.push([`<Playlist id="${playlistId}" name="${xmlEsc(a.name)}" type="audio" orig-track-id="${routeId}" pgroup-id="" shared-with-ids="" frozen="0" combine-ops="0">`, indentBlock(audioRegionXml(reg, false), 2), "</Playlist>"].join("\n"));
    masterIn1.push(`<Connection other="${xmlEsc(a.name)}/audio_out 1"/>`);
    masterIn2.push(`<Connection other="${xmlEsc(a.name)}/audio_out 2"/>`);
  }

  for (const m of midi) {
    const srcId = nextId();
    sources.push(`<Source name="${xmlEsc(m.file)}" take-id="" type="midi" flags="Writable,CanRename" id="${srcId}" origin=""/>`);
    const length = Math.round(m.beats * ARDOUR_PPQN);
    const base = m.file.replace(/\.[^.]+$/, "");
    const whole = { id: nextId(), name: base, source: srcId, length };
    const reg = { id: nextId(), name: `${m.name}.1`, source: srcId, length };
    regions.push(midiRegionXml(whole, true), midiRegionXml(reg, false));
    const playlistId = nextId();
    const route = instantiate(fillLines(T.MIDI_ROUTE_XML, "TRIGGERS", triggers(T.MIDI_TRIGGER_XML).split("\n")), { NAME: xmlEsc(m.name), PLAYLIST: playlistId, ORDER: String(order++), MUTED: muteMidi ? "1" : "0" }, nextId);
    const routeId = /^<Route [^>]*? id="(\d+)"/.exec(route)[1];
    routes.push(route);
    playlists.push([`<Playlist id="${playlistId}" name="${xmlEsc(m.name)}" type="midi" orig-track-id="${routeId}" pgroup-id="" shared-with-ids="" frozen="0" combine-ops="0">`, "  " + midiRegionXml(reg, false), "</Playlist>"].join("\n"));
  }

  let master = fillLines(T.MASTER_ROUTE_XML, "MASTER_IN_1", masterIn1);
  master = fillLines(master, "MASTER_IN_2", masterIn2);
  master = instantiate(master, { MASTER_GAIN: fmt(masterGain) }, nextId);

  const tempoXml = tempo.map((p) => `<Tempo npm="${fmt(p.bpm)}" enpm="${fmt(p.bpm)}" note-type="4" type="Constant" locked-to-meter="0" continuing="0" active="1" sclock="${p.sclock}" quarters="${quartersStr(p.beat)}" bbt="${bbtStr(p.beat, num, den)}" omega="0"/>`);
  const click = instantiate(T.CLICK_XML, {}, nextId);
  const locationId = nextId();

  const body = [
    `<ProgramVersion created-with="${xmlEsc(createdWith)}" modified-with="${xmlEsc(createdWith)}"/>`,
    T.MIDI_PORTS_XML,
    T.CONFIG_XML,
    "<Metadata/>",
    sources.length ? ["<Sources>", indentBlock(sources.join("\n"), 2), "</Sources>"].join("\n") : "<Sources/>",
    "<TriggerBindings/>",
    regions.length ? ["<Regions>", indentBlock(regions.join("\n"), 2), "</Regions>"].join("\n") : "<Regions/>",
    "<Selection/>",
    ["<Locations>", `  <Location id="${locationId}" name="session" start="a0" end="a${endClock}" flags="IsSessionRange" locked="0" timestamp="0" cue="0"/>`, "</Locations>"].join("\n"),
    "<Bundles/>",
    "<VCAManager/>",
    ["<Routes>", indentBlock([master, ...routes].join("\n"), 2), "</Routes>"].join("\n"),
    playlists.length ? ["<Playlists>", indentBlock(playlists.join("\n"), 2), "</Playlists>"].join("\n") : "<Playlists/>",
    "<UnusedPlaylists/>",
    "<RouteGroups/>",
    click,
    T.SPEAKERS_XML,
    [`<TempoMap superclocks-per-second="${SUPERCLOCK}">`, "  <Tempos>", indentBlock(tempoXml.join("\n"), 4), "  </Tempos>", "  <Meters>", `    <Meter note-value="${den}" divisions-per-bar="${num}" sclock="0" quarters="0:0" bbt="1|1|0"/>`, "  </Meters>", "  <MusicTimes/>", "</TempoMap>"].join("\n"),
    "<IOPlugins/>",
  ];
  const head = `<Session version="${T.SESSION_VERSION}" name="${xmlEsc(name)}" sample-rate="${sampleRate}" session-range-is-free="0" id-counter="${counter + 1}" rg-counter="0" name-counter="1" event-counter="0" vca-counter="1">`;
  return ['<?xml version="1.0" encoding="UTF-8"?>', head, indentBlock(body.join("\n"), 2), "</Session>", ""].join("\n");
}
