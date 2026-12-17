#!/usr/bin/env python3
"""作曲ソフトの曲（.json）を、楽譜（MusicXML）にする（2026-12-17 人間「一回楽譜にして」）。MuseScore などで開ける。
使い方: python3 tools/score/to_musicxml.py <曲.json> <出力.musicxml> [--parts 役の名前の一部,…]
  ・同じ名前の役（和音1〜4 など）は1段にまとめて和音で書く。ドラム（キック・スネア・ハイハット）は打楽器の段に。
  ・長さは 1拍を 24 に分けて表す（16分＝6・32分＝3・3連の16分＝4・3連の8分＝8）。小節をまたぐ音はタイでつなぐ。"""
import sys, json, re, collections, os
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vt3"))
import similar_check as SC
DIV = 24
ONLY = None
TYPES = {96: ("whole", 0, None), 72: ("half", 1, None), 48: ("half", 0, None), 36: ("quarter", 1, None), 24: ("quarter", 0, None), 18: ("eighth", 1, None),
         12: ("eighth", 0, None), 9: ("16th", 1, None), 6: ("16th", 0, None), 3: ("32nd", 0, None), 16: ("quarter", 0, 3), 8: ("eighth", 0, 3), 4: ("16th", 0, 3), 2: ("32nd", 0, 3), 1: ("64th", 0, 3)}   # 2・1 は3連の32分・64分（丸めの端数）
def split_dur(d):
    """長さ（24分の1拍の数）を、書ける長さの組に分ける"""
    out = []
    for v in (96, 72, 48, 36, 24, 18, 16, 12, 9, 8, 6, 4, 3, 2, 1):
        while d >= v:
            out.append(v); d -= v
    return out
STEP = [("C", 0), ("C", 1), ("D", 0), ("E", -1), ("E", 0), ("F", 0), ("F", 1), ("G", 0), ("A", -1), ("A", 0), ("B", -1), ("B", 0)]   # 調号が♭3つの曲向け（E♭・A♭・B♭）
def pitch_xml(m):
    st, al = STEP[m % 12]; oc = m // 12 - 1
    return f"<pitch><step>{st}</step>{f'<alter>{al}</alter>' if al else ''}<octave>{oc}</octave></pitch>"
def chord_xml(name):
    m = re.match(r"([A-G])([#b]?)(.*)", name.split("/")[0]); al = {"#": 1, "b": -1}.get(m[2], 0); q = m[3]
    kind = "minor" if q.startswith("m") and not q.startswith("maj") else "diminished" if "dim" in q else "augmented" if "aug" in q else "major"
    if "7" in q and kind == "major" and "maj" not in q: kind = "dominant"
    if "maj7" in q: kind = "major-seventh"
    if kind == "minor" and ("7" in q or "9" in q): kind = "minor-seventh"
    if "dim7" in q: kind = "diminished-seventh"
    for pat, k in (("maj9", "major-ninth"), ("m9", "minor-ninth"), ("m11", "minor-11th"), ("m6", "minor-sixth")):
        if q.startswith(pat): kind = k
    if q in ("9",): kind = "dominant-ninth"
    if q == "6": kind = "major-sixth"
    deg = ""
    for alt, val, typ in (("b9", 9, -1), ("#11", 11, 1)):
        if alt in q: deg += f"<degree><degree-value>{val}</degree-value><degree-alter>{typ}</degree-alter><degree-type>add</degree-type></degree>"
    bass = ""
    if "/" in name:
        b = re.match(r"([A-G])([#b]?)", name.split("/")[1]); bal = {"#": 1, "b": -1}.get(b[2], 0)
        bass = f"<bass><bass-step>{b[1]}</bass-step>{f'<bass-alter>{bal}</bass-alter>' if bal else ''}</bass>"
    return f'<harmony><root><root-step>{m[1]}</root-step>{f"<root-alter>{al}</root-alter>" if al else ""}</root><kind text="{escape(q)}">{kind}</kind>{bass}{deg}</harmony>'
OKL = (3, 4, 6, 8, 9, 12, 16, 18, 24, 36, 48, 72, 96)
def snap_l(x):
    """楽譜に書ける長さに丸める（いちばん短いのは32分。短く切った音（0.12拍など）は32分か16分になる）"""
    return min(OKL, key=lambda v: (abs(v - x), -v)) if x < 96 else int(round(x / 3) * 3)
def snap_t(x):
    """位置は 32分（3）か 3連（4）のマスへ"""
    a, b = round(x / 3) * 3, round(x / 4) * 4
    return int(a if abs(a - x) <= abs(b - x) else b)
NT = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def parse(notes):
    """[(拍, 長さ, 高さ, 強さ)]。休みは高さ None"""
    out, t = [], 0.0
    for tok in notes.split():
        a = tok.split(":")
        if len(a) < 2: continue
        m = re.match(r"[0-9.]+", a[1])
        if not m: continue
        L = float(m.group(0)); v = re.search(r"%(\d+)", a[1]); p = re.match(r"([A-G])([b#]?)(-?\d)", a[0])
        pit = 12 * (int(p[3]) + 1) + NT[p[1]] + (1 if p[2] == "#" else -1 if p[2] == "b" else 0) if p else None
        mk = re.match(r"[0-9.]+([^%>A-G]*[<>_']*)", a[1]); mk = mk[1] if mk else ""
        out.append((t, L, pit, int(v[1]) if v else 80, mk)); t += L
    return out
def notes_of(parts):
    ev = {}
    for p in parts:
        for t, L, m, v, mk in parse(p["notes"]):
            if m is None: continue
            k = snap_t(t * DIV)
            e = ev.setdefault(k, {"ms": set(), "vel": 0, "raw": 0, "mk": ""})
            e["ms"].add(m); e["vel"] = max(e["vel"], v); e["raw"] = max(e["raw"], L * DIV); e["mk"] += mk
    return [(t, snap_l(e["raw"]), sorted(e["ms"]), {"vel": e["vel"], "raw": e["raw"], "mk": e["mk"]}) for t, e in sorted(ev.items())]
def voice_line(evs, nbar, melodic=False):
    """重なる音を1つの声部に。強弱・スタッカート・アクセント・テヌート・クレッシェンド・スラーの印を付ける（2026-12-17 人間「これ足せるものないの？強弱とか伸ばしとか。」）"""
    out = []
    for t, L, ms, inf in evs:
        if out and t < out[-1][0] + out[-1][1]: out[-1] = (out[-1][0], max(1, t - out[-1][0]), out[-1][2], out[-1][3])
        out.append((t, L, ms, dict(inf)))
    for k in range(len(out)):
        t, L, ms, inf = out[k]
        nxt = out[k + 1][0] if k + 1 < len(out) else nbar * 96
        slot = nxt - t
        if inf["raw"] < 0.6 * min(slot, 12) or inf["raw"] < 5:         # 短く切った音: 書く長さは次の音まで（最長8分）で、スタッカート
            w = min(slot, 12 if inf["raw"] >= 5 else 6); w = max(x for x in OKL if x <= max(3, w)); inf["stac"] = True; L = w
        elif 0 < slot - L < 3: L = slot
        inf["acc"] = inf["vel"] >= 100
        inf["ten"] = melodic and L >= 36
        out[k] = (t, min(L, nbar * 96 - t), ms, inf)
    # 強弱: 小節ごとの強さ（鳴り始めの強さの中ほど）が変わった所に p・mp・mf・f・ff
    def lvl(v): return "p" if v < 50 else "mp" if v < 63 else "mf" if v < 81 else "f" if v < 100 else "ff"
    byb = collections.defaultdict(list)
    for t, L, ms, inf in out: byb[t // 96].append(inf["vel"])
    prev = None
    for k, (t, L, ms, inf) in enumerate(out):
        b = t // 96; d = lvl(sorted(byb[b])[len(byb[b]) // 2])
        if d != prev and (k == 0 or out[k - 1][0] // 96 != b): inf["dyn"] = d; prev = d
    # クレッシェンド・デクレッシェンド: 4音以上、強さが続けて上がる（下がる）所
    k = 0
    while k < len(out) - 3:
        for sgn, kind in ((1, "crescendo"), (-1, "diminuendo")):
            e = k
            while e + 1 < len(out) and sgn * (out[e + 1][3]["vel"] - out[e][3]["vel"]) >= 4 and out[e + 1][0] - (out[e][0] + out[e][1]) < 12: e += 1
            if e - k >= 3:
                out[k][3]["wedge"] = kind; out[e][3]["wedge_stop"] = True; k = e; break
        k += 1
    # 1音の中の表情（作曲ソフトの記号）: > ＝伸ばしながら小さく（デクレッシェンド）・< ＝ふくらませて入る（クレッシェンド）・_ ＝つなげる（テヌート）
    for t, L, ms, inf in out:
        mk = inf.get("mk", "")
        if ">" in mk: inf["wedge"] = "diminuendo"; inf["wedge_stop"] = True; inf.pop("stac", None)
        elif "<" in mk: inf["wedge"] = "crescendo"; inf["wedge_stop"] = True; inf.pop("stac", None)
        if "_" in mk: inf["ten"] = True
    # スラー（旋律の役だけ）: 16分より短い音が4つ以上、すき間なく、なめらかに（4半音以内で）同じ向きに進む所
    if melodic:
        k = 0
        while k < len(out) - 3:
            e = k
            while (e + 1 < len(out) and out[e][1] <= 6 and out[e + 1][0] == out[e][0] + out[e][1] and not out[e][3].get("stac")
                   and 0 < abs(out[e + 1][2][-1] - out[e][2][-1]) <= 4): e += 1
            if e - k >= 3: out[k][3]["slur"] = "start"; out[e][3]["slur_stop"] = True; k = e
            k += 1
    return [o for o in out if o[0] < nbar * 96]
def measures(evs, nbar, drum=False):
    bars = [[] for _ in range(nbar)]; cur = 0
    def put(t, L, ms, inf):
        first = True
        while L > 0:
            b = t // 96; room = 96 - t % 96; l = min(L, room)
            bars[b].append((t % 96, l, ms, L > room, inf if first else None, inf if (inf and L <= room) else None))
            t += l; L -= l; first = False
    for e in evs:
        t, L, ms = e[0], e[1], e[2]; inf = e[3] if len(e) > 3 else None
        if t > cur: put(cur, t - cur, None, None)
        put(t, L, ms, inf); cur = t + L
    if cur < nbar * 96: put(cur, nbar * 96 - cur, None, None)
    return bars
def note_xml(d, ms, tie_start, tie_stop, drum=False, head=None, tail=None):
    xs = []
    for j, m in enumerate(ms if ms else [None]):
        x = "<note>" + ("<chord/>" if j else "")
        if m is None: x += "<rest/>"
        elif drum: x += f"<unpitched><display-step>{m[0]}</display-step><display-octave>{m[1]}</display-octave></unpitched>"
        else: x += pitch_xml(m)
        x += f"<duration>{d}</duration>"
        if tie_stop and m is not None: x += '<tie type="stop"/>'
        if tie_start and m is not None: x += '<tie type="start"/>'
        ty, dot, tup = TYPES.get(d, ("32nd", 0, None))
        x += f"<type>{ty}</type>" + ("<dot/>" * dot)
        if tup: x += "<time-modification><actual-notes>3</actual-notes><normal-notes>2</normal-notes></time-modification>"
        if drum and m is not None and m[2]: x += "<notehead>x</notehead>"
        nots = []
        if tie_stop and m is not None: nots.append('<tied type="stop"/>')
        if tie_start and m is not None: nots.append('<tied type="start"/>')
        if j == 0 and m is not None:
            arts = []
            if head:
                if head.get("acc"): arts.append("<accent/>")
                if head.get("stac"): arts.append("<staccato/>")
                if head.get("ten"): arts.append("<tenuto/>")
                if head.get("slur") == "start": nots.append('<slur type="start" number="1"/>')
            if tail and tail.get("slur_stop"): nots.append('<slur type="stop" number="1"/>')
            if arts: nots.append("<articulations>" + "".join(arts) + "</articulations>")
        if nots: x += "<notations>" + "".join(nots) + "</notations>"
        xs.append(x + "</note>")
    return "".join(xs)
def part_xml(pid, bars, chords=None, drum=False, clef="G", first=False, bpm=120, title=""):
    xml = [f'<part id="{pid}">']; prev_tie = False
    for b, items in enumerate(bars):
        xml.append(f'<measure number="{b + 1}">')
        if b == 0:
            xml.append(f'<attributes><divisions>{DIV}</divisions><key><fifths>-3</fifths><mode>minor</mode></key><time><beats>4</beats><beat-type>4</beat-type></time>'
                       + ('<clef><sign>percussion</sign></clef>' if drum else f'<clef><sign>{clef}</sign><line>{2 if clef == "G" else 4}</line></clef>') + '</attributes>')
            if first: xml.append(f'<direction placement="above"><direction-type><metronome><beat-unit>quarter</beat-unit><per-minute>{bpm}</per-minute></metronome></direction-type><sound tempo="{bpm}"/></direction>')
        if chords: xml.append(chord_xml(chords[b % len(chords)]))
        for pos, l, ms, cont, head, tail in items:
            if head and head.get("dyn"): xml.append(f'<direction placement="below"><direction-type><dynamics><{head["dyn"]}/></dynamics></direction-type></direction>')
            if head and head.get("wedge"): xml.append(f'<direction placement="below"><direction-type><wedge type="{head["wedge"]}"/></direction-type></direction>')
            parts_ = split_dur(l)
            for k, d in enumerate(parts_):
                last = k == len(parts_) - 1
                xml.append(note_xml(d, ms, tie_start=(not last) or cont, tie_stop=prev_tie, drum=drum, head=head if k == 0 else None, tail=tail if last else None)); prev_tie = (not last) or cont
            if ms is None: prev_tie = False
            if tail and tail.get("wedge_stop"): xml.append('<direction placement="below"><direction-type><wedge type="stop"/></direction-type></direction>')
        xml.append("</measure>")
    xml.append("</part>")
    return "".join(xml)
def main():
    global ONLY
    a = sys.argv[1:]; js = json.load(open(a[0])); out = a[1]
    ONLY = a[a.index("--parts") + 1].split(",") if "--parts" in a else None
    nodrum = "--no-drums" in a
    beats = js.get("beats", 4); chords = js["chords"].split() if isinstance(js.get("chords"), str) else js.get("chords", [])
    allp = js["parts"]
    def end_of(p):
        if p["notes"].startswith("g:"): return len(p["notes"]) - 2
        e = [t + L for t, L, m in SC.events(p["notes"])]; return max(e) if e else 0
    nbar = max(1, round(max((end_of(p) if not p["notes"].startswith("g:") else end_of(p) / 4 for p in allp), default=4) / beats))
    groups = collections.OrderedDict()
    for p in allp:
        if p.get("instrument") in ("kick", "snare", "hihat", "crash", "tom"): continue
        nm = re.sub(r"\d+$", "", p.get("role", "?")).strip()
        if "効果音" in nm: continue
        if ONLY and not any(w in nm for w in ONLY): continue
        groups.setdefault(nm, []).append(p)
    parts = []
    for i, (nm, ps) in enumerate(groups.items()):
        evs = voice_line(notes_of(ps), nbar, melodic=any(w in nm for w in ("旋律", "主役", "オルゴール", "きらめき")))
        low = sum(e[2][0] for e in evs) / max(1, len(evs)) < 55 if evs else False
        parts.append((f"P{i + 1}", nm, measures(evs, nbar), "F" if low else "G", False))
    DR = {"kick": ("F", 4, False), "snare": ("C", 5, False), "hihat": ("G", 5, True)}
    dev = collections.defaultdict(list)
    for p in allp:
        ins = p.get("instrument")
        if ins in DR and p["notes"].startswith("g:"):                     # ドラムは16分のマス（g:）で書いてある
            for q, c in enumerate(p["notes"][2:]):
                if c not in ".-": dev[q * 6].append(DR[ins])
    devs = sorted((t, 6, sorted(set(v))) for t, v in dev.items())
    if devs and not nodrum: parts.append((f"P{len(parts) + 1}", "ドラム", measures(devs, nbar, True), "perc", True))
    head = f'<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd"><score-partwise version="4.0"><work><work-title>{escape(js.get("title", ""))}</work-title></work><part-list>'
    head += "".join(f'<score-part id="{pid}"><part-name>{escape(nm)}</part-name></score-part>' for pid, nm, _, _, _ in parts) + "</part-list>"
    body = "".join(part_xml(pid, bars, chords if k == 0 else None, drum, clef, k == 0, js.get("bpm", 120)) for k, (pid, nm, bars, clef, drum) in enumerate(parts))
    open(out, "w", encoding="utf-8").write(head + body + "</score-partwise>")
    print(f"○ 楽譜: {out}（{len(parts)} 段・{nbar} 小節）")
main()
