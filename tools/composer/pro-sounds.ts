// プロ音源（見本帳の番号つき・147種類）を、作曲ソフトで選んで鳴らす（2026-12-30 人間「最新の音源、作曲ソフトで使える用にして」）
//   音源: assets-src/soundfont/pro/pro-番号.sf3 ／ 一覧: src/audio/pro-sounds.json（どちらも tools/prosound/to_composer.py が作る）
//   ドラムは「ドラム音源」（曲ぜんたい）として、ほかはトラックごとの音（program＝400＋番号）として鳴らす
import list from "../../src/audio/pro-sounds.json";
import { REST, type Instrument, type NoteEvent, type Score, type Track } from "../../src/audio/score";

export interface ProSound { no: number; id: string; cat: string; name: string; desc: string; program: number | null; credits: string[] }
export const PRO_SOUNDS = list as ProSound[];
const urls = import.meta.glob("../../assets-src/soundfont/pro/*.sf3", { query: "?url", import: "default", eager: true }) as Record<string, string>;
/** 番号 → 音源（"asset:…"） */
export const PRO_URL: Record<number, string> = Object.fromEntries(Object.entries(urls).map(([f, u]) => [Number(/pro-(\d+)\.sf3$/.exec(f)?.[1] ?? 0), u]));
export const PRO_CATS = ["ドラム", "ベース", "ギター", "鍵盤", "シンセ", "効果音"];
export const proOfProgram = (program: number | undefined): ProSound | undefined => (program === undefined ? undefined : PRO_SOUNDS.find((p) => p.program === program));

/** その種類の音を鳴らすときの、トラックの楽器（鳴り方の決まりは楽器で変わる。ギターは、もうアンプを通した音なので、アンプの付かない「リード」で鳴らす） */
const INST: Record<string, Instrument> = { ベース: "bass", ギター: "lead", 鍵盤: "keys", シンセ: "lead", 効果音: "lead" };
const PAD = new Set(["airpad", "deeppad", "choirpad", "grain", "glimmer", "gatepad", "supersaw", "futurechord", "hardsaw"]);
/** トラックを、選んだ音で鳴るようにする（音符・音量・左右は変えない） */
export function applyPro(t: Track, p: ProSound): void {
  if (p.program === null) return;
  t.program = p.program;
  t.instrument = p.cat === "シンセ" && PAD.has(p.id) ? "pad" : INST[p.cat] ?? "lead";
  t.noRestrike = true;      // 自動のやまびこは付けない（音源のほうで、できあがった音にしてあるため）
  delete t.amp;
}

/** いま曲で使っているプロ音源のクレジット（曲を公開するときに書くもの。同じ行は1つにまとめる） */
export function proCredits(score: Score, drumsId: string): string[] {
  const no = Number(/^pro-(\d+)$/.exec(drumsId)?.[1] ?? -1);
  const used = [...score.tracks.map((t) => proOfProgram(t.program)), PRO_SOUNDS.find((p) => p.no === no)];
  return [...new Set(used.flatMap((p) => p?.credits ?? []))];
}

const NM = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"];
const midiToNoteName = (m: number): string => `${NM[m % 12]}${Math.floor(m / 12) - 1}`;
const line = (notes: [number | null, number][], base: Partial<Track>): Track => ({ waveform: "sawtooth", volume: 0.2, ...base, notes: notes.map(([m, d]): NoteEvent => ({ note: m === null ? REST : midiToNoteName(m), durationBeats: d })) }) as Track;
/** 試し聞きの短いフレーズ（2小節） */
export function proDemo(p: ProSound): Score {
  const tracks: Track[] = [];
  const add = (notes: [number | null, number][], volume = 0.2, pan = 0): void => { const t = line(notes, { volume, pan }); applyPro(t, p); tracks.push(t); };
  if (p.cat === "ドラム") {
    const hit = (instrument: Instrument, pat: string, note: string, volume = 0.3): void => { tracks.push({ waveform: "square", instrument, volume, notes: [...pat].map((c) => ({ note: c === "." ? REST : note, durationBeats: 0.25, ...(c === "o" ? { velocity: 0.45 } : {}) })) } as Track); };
    hit("kick", "x.....x.x..x....x.....x.x.......", "C2"); hit("snare", "....x..o.o..x..o....x..o.o..xxxx", "D2"); hit("hihat", "x.x.x.x.x.x.x.x.x.x.x.x.x.x.....", "F#2", 0.2); hit("crash", "x...............................", "C#3", 0.2); hit("tom", "............................xxxx", "A2", 0.3);
  } else if (p.cat === "ベース") add([[33, 0.5], [33, 0.5], [45, 0.5], [40, 0.5], [36, 0.5], [36, 0.5], [43, 0.5], [40, 0.5], [31, 0.5], [31, 0.5], [38, 0.5], [35, 0.5], [33, 2]]);
  else if (p.cat === "効果音") add([[60, 8]], 0.25);
  else if (PAD.has(p.id)) for (const c of [[57, 55], [60, 59], [64, 62], [69, 67]]) add([[c[0], 4], [c[1], 4]], 0.14);
  else {
    add([[69, 0.5], [72, 0.5], [76, 0.5], [79, 0.5], [76, 1], [74, 0.5], [72, 0.5], [71, 0.5], [74, 0.5], [79, 0.5], [74, 0.5], [76, 2]], 0.2);
    if (p.cat === "鍵盤" || p.cat === "ギター") { add([[57, 4], [55, 2], [57, 2]], 0.14); add([[64, 4], [62, 2], [64, 2]], 0.12); }
  }
  return { tempoBpm: p.cat === "ドラム" ? 104 : 116, loop: false, mixRules: 2, tracks };
}
