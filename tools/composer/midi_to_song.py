#!/usr/bin/env python3
"""人間が作った曲の MIDI を、作曲ソフトの曲（AIソング形式の JSON）にする（2026-12-20。人間「（曲1の楽譜）これを作ってみて」→ MIDI を受け取った）。
  - 1つのパートは同時に1音だけ鳴るので、和音のトラックは「声部」に分ける（重ならないように、空いている声部へ順に入れる）。
    高さで右手（C4 より上）と左手に分け、左右の位置を少しずつ変える。
  - MIDI の強さがどれも同じときは、人が弾くような強弱を付ける（拍の頭を強く・裏を弱く・同時の和音はいちばん上を少し強く・少しずらす）。
  - ドラム（チャンネル10）は、キック 35/36・スネア 38/40・クラップ 39・ハット 42/44・オープンハット 46・クラッシュ 49/57・ライド 51 を 16分の型にする。
使い方: python3 tools/composer/midi_to_song.py 曲.mid 出力.json --title 名前 [--map '{"1":{"patch":"kfbPulseGlide","instrument":"lead"}}'] [--chords "Esus2 C#m7 ..." --bpc 0.5]
  --map: トラック番号ごとの音（patch・instrument・volume・fx）。書かないトラックは lead＋MIDI の音色番号の近い音
"""
import sys, json, random
import mido

a = sys.argv[1:]
if len(a) < 2: print(__doc__); sys.exit(1)
opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
src, dst = a[0], a[1]; title = opt("--title", "曲"); MAP = json.loads(opt("--map", "{}")); chords = opt("--chords"); bpc = float(opt("--bpc", "1"))
random.seed(1220)
m = mido.MidiFile(src); tpb = m.ticks_per_beat
tempo = next((x.tempo for t in m.tracks for x in t if x.type == "set_tempo"), 500000); bpm = round(60e6 / tempo, 2)
ts = next(((x.numerator, x.denominator) for t in m.tracks for x in t if x.type == "time_signature"), (4, 4)); beats = ts[0] * 4 / ts[1]

def events(track):
    t = 0; on = {}; ev = []; ch = None
    for x in track:
        t += x.time
        if x.type == "note_on" and x.velocity > 0: on.setdefault(x.note, []).append((t, x.velocity)); ch = x.channel
        elif x.type == "note_off" or (x.type == "note_on" and x.velocity == 0):
            if on.get(x.note): s, v = on[x.note].pop(0); ev.append([s / tpb, (t - s) / tpb, x.note, v])
    return sorted(ev), ch
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def human_vel(start, flat):
    if not flat: return None
    pos = round((start % 1) * 4) % 4; v = (100, 74, 86, 70)[pos] + (6 if abs(start % beats) < 1e-6 else 0)
    return int(max(40, min(118, v + random.gauss(0, 5))))

total = 0; parts = []
for ti, tr in enumerate(m.tracks):
    ev, ch = events(tr)
    if not ev: continue
    total = max(total, max(s + d for s, d, _, _ in ev))
    flat = len(set(v for *_, v in ev)) <= 2
    if ch == 9:
        DR = {35: "kick", 36: "kick", 38: "snare", 40: "snare", 39: "clap", 42: "hihat", 44: "hihat", 46: "hihat", 49: "crash", 57: "crash", 51: "ride"}
        steps = int(round(max(s for s, *_ in ev) * 4)) + 16
        for inst in sorted(set(DR.get(p) for _, _, p, _ in ev if DR.get(p))):
            g = ["."] * steps
            for s, d, p, v in ev:
                if DR.get(p) != inst: continue
                k = int(round(s * 4)); acc = (k % 4 == 0) if inst in ("kick", "snare", "clap") else (k % 2 == 0)
                g[k] = ("O" if p == 46 else "X" if acc else "x")
            parts.append(dict(role={"kick": "キック", "snare": "スネア", "clap": "クラップ", "hihat": "ハット", "crash": "クラッシュ", "ride": "ライド"}[inst],
                              instrument=inst, notes="g:" + "".join(g), volume={"kick": 0.2, "snare": 0.16, "hihat": 0.11, "crash": 0.13, "ride": 0.1, "clap": 0.12}[inst], pan=0))
        continue
    spec = MAP.get(str(ti), {})
    hands = [("右手", [e for e in ev if e[2] >= 60]), ("左手", [e for e in ev if e[2] < 60])] if spec.get("split", True) and spec.get("instrument", "lead") != "bass" else [("", ev)]
    for hand, hev in hands:
        if not hev: continue
        voices = []                                                           # 声部ごとの [終わりの拍, [(はじめ, 長さ, 高さ, 強さ)]]
        for s, d, p, v in sorted(hev, key=lambda e: (e[0], -e[2])):
            free = [i for i, vo in enumerate(voices) if vo[0] <= s + 1e-6]
            if free: i = min(free, key=lambda i: abs(voices[i][1][-1][2] - p)); voices[i][0] = s + d; voices[i][1].append((s, d, p, v))
            else: voices.append([s + d, [(s, d, p, v)]])
        tops = {}
        for s, d, p, v in hev: tops[round(s, 4)] = max(tops.get(round(s, 4), 0), p)
        for vi, (_, notes) in enumerate(voices):
            out = []; t = 0.0
            for s, d, p, v in notes:
                if s > t + 1e-6: out.append(f"R:{fmt(s - t)}")
                hv = human_vel(s, flat)
                if hv and tops.get(round(s, 4)) == p: hv = min(118, hv + 6)
                out.append(f"{nm(p)}:{fmt(d)}%{hv if hv else v}"); t = s + d
            pan = spec.get("pan", 0) + ((-0.12, 0.12, -0.24, 0.24, 0.0, -0.3, 0.3, -0.06, 0.06)[vi % 9] if hand else 0) + (-0.08 if hand == "左手" else 0.06 if hand == "右手" else 0)
            P = dict(role=f"{spec.get('role', 'トラック' + str(ti))}{('・' + hand) if hand else ''}{vi + 1}", instrument=spec.get("instrument", "lead"), notes=" ".join(out),
                     volume=spec.get("volume", 0.12), pan=round(max(-0.9, min(0.9, pan)), 2), reverb=0, noRestrike=True, humanTiming=spec.get("humanTiming", 0.2))
            if spec.get("patch"): P["patch"] = spec["patch"]
            if spec.get("fx"): P["fx"] = spec["fx"]
            parts.append(P)
bars = int(-(-total // beats))
js = dict(title=title, bpm=bpm, beats=int(beats), barsPerChord=bpc if chords else 1, repeats=1, autoAccompaniment=False,
          chords=chords if chords else " ".join(["C"] * bars), parts=parts)
json.dump(js, open(dst, "w"), ensure_ascii=False, indent=1)
print(f"○ {title}: テンポ {bpm}・{bars} 小節・パート {len(parts)} → {dst}")
