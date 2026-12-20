#!/usr/bin/env python3
"""曲1の「弾き方」を1音ずつ写し取って、新しい和音に当てはめる道具（2026-12-20）。

人間「夜明けの窓口めちゃくちゃ細かく表現されてるからあれぐらい細かく他の曲も表現して欲しい」
  → 夜明けの窓口が細かいのは、伴奏に旭さんの曲1の MIDI（右手・左手・ベース・ドラム）をそのまま使っているから。
    式で作った伴奏（16分をくじで並べる・決まったリズムのベース）では、その細かさが出ない。
  → 「これから作る曲から」使う（人間の答え）。

写し取るもの（小節ごと・音ごと）:
  ・いつ鳴らすか（16分より細かい位置もそのまま）・どれだけのばすか・強さ（ベロシティ）
  ・和音のどの音か（根音から何半音か）と、どの高さで弾くか（跳び方・2音3音の重ね方）
  ・ベースの経過音（次の和音へ近づく音）・ドラムの型（キック・スネア・ハット・強弱）
当てはめ方:
  ・元の和音の根音から新しい和音の根音へ、いちばん近い向きに動かす（元の高さのまわりに置く＝跳び方が残る）
  ・動かした音が新しい和音の音でも、調の音でもなければ、いちばん近い和音の音へ寄せる（3度の長短・7度・sus を新しい和音に合わせる）
  ・経過音（和音の外の短い音）は、新しい調の音階の上でいちばん近い音へ
  ・同じ瞬間に重なる音が、寄せた結果同じ高さになったら1つにまとめる
使い方（台本から）:
  from song1_expr import Song1
  S1 = Song1()                                # 既定は /tmp/song1in/s.mid（SONG1_MIDI で変えられる）
  S1.bars                                     # 使える元の小節（1〜24）
  S1.part("R", src_bar, new_chord, key_pcs, t0)  → [(はじめの拍, 拍, 音の高さ, 強さ)]   R＝右手・L＝左手・B＝ベース
  S1.drums(src_bar, t0)                       → [(拍, "kick"|"snare"|"hihat", 強さ)]
  S1.list()                                   # 小節ごとの音の数・強さの幅を表示
曲1そのものの音を別の曲に貼るのではなく、弾き方（リズム・強弱・和音の中の役わり・高さの動き）だけを写す。
"""
import os, re
import mido

MIDI = os.environ.get("SONG1_MIDI", "/tmp/song1in/s.mid")
# 曲1の小節ごとの和音（夜明けの窓口 u17_19 の SKETCH_CH と同じ。1〜24小節）
SONG1_CH = ["Esus2", "C#m7", "Esus2", "C#m7", "Asus2", "C#m7", "Asus2", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7",
            "Aadd9", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7", "C#m7", "Aadd9/C#", "C#m7/E", "Esus4"]
SONG1_KEY = [1, 3, 4, 6, 8, 9, 11]          # 嬰ハ短調（ホ長調）の音
PCN = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
QUAL = [("m7b5", [0, 3, 6, 10]), ("maj9", [0, 4, 7, 11, 2]), ("maj7", [0, 4, 7, 11]), ("m9", [0, 3, 7, 10, 2]), ("m7", [0, 3, 7, 10]),
        ("7sus4", [0, 5, 7, 10]), ("sus2", [0, 2, 7]), ("sus4", [0, 5, 7]), ("add9", [0, 4, 7, 2]), ("dim", [0, 3, 6]), ("aug", [0, 4, 8]),
        ("m6", [0, 3, 7, 9]), ("6", [0, 4, 7, 9]), ("9", [0, 4, 7, 10, 2]), ("7", [0, 4, 7, 10]), ("m", [0, 3, 7]), ("", [0, 4, 7])]


def chord(name):
    """和音の名前 → (根音, 和音の音のピッチクラス, ベースの音)"""
    m = re.match(r"([A-G][#b]?)([^/]*)(?:/([A-G][#b]?))?$", name.strip()); assert m, name
    r = PCN[m[1]]; q = m[2]
    for k, iv in QUAL:
        if q == k: return r, sorted({(r + i) % 12 for i in iv}), PCN[m[3]] if m[3] else r
    raise ValueError(f"和音が読めません: {name}")


def _read(path):
    m = mido.MidiFile(path); tpb = m.ticks_per_beat; out = {}
    for ti, tr in enumerate(m.tracks):
        t = 0; on = {}; ev = []
        for x in tr:
            t += x.time
            if x.type == "note_on" and x.velocity > 0: on.setdefault(x.note, []).append((t, x.velocity))
            elif x.type == "note_off" or (x.type == "note_on" and x.velocity == 0):
                if on.get(x.note): s, v = on[x.note].pop(0); ev.append((s / tpb, (t - s) / tpb, x.note, v))
        if ev: out[ti] = sorted(ev)
    return out


class Song1:
    def __init__(self, path=MIDI, beats=4):
        T = _read(path); self.beats = beats
        syn, bas, drm = T[1], T[2], T[3]
        self.src = {"R": [e for e in syn if e[2] >= 60], "L": [e for e in syn if e[2] < 60], "B": bas, "D": drm}
        self.bars = list(range(1, len(SONG1_CH) + 1))

    def _bar(self, part, b):
        s0, s1 = (b - 1) * self.beats, b * self.beats
        return [(s - s0, d, p, v) for s, d, p, v in self.src[part] if s0 <= s < s1]

    def part(self, part, src_bar, new_chord, key_pcs, t0, keep_len=True, vel_scale=1.0, vel_add=0, lo=None, hi=None):
        """元の1小節（part の src_bar）を、新しい和音 new_chord・調 key_pcs に当てはめて、t0（拍）から置く"""
        r0, ct0, b0 = chord(SONG1_CH[src_bar - 1]); r1, ct1, b1 = chord(new_chord)
        shift = ((r1 - r0 + 6) % 12) - 6                               # いちばん近い向き（-6〜+5 半音）
        if part == "B": shift = ((b1 - b0 + 6) % 12) - 6                # ベースは分数和音のベースの音どうしで動かす
        out = {}
        for s, d, p, v in self._bar(part, src_bar):
            q = p + shift; pc = q % 12; was_ct = (p % 12) in ct0 or (part == "B" and p % 12 == b0)
            if part == "B" and p % 12 == b0: q = q - (q % 12) + b1 if abs((q - (q % 12) + b1) - q) <= 6 else q   # ベースの音はそのまま新しいベースの音
            elif was_ct and pc not in ct1:
                q = min((q + k for k in range(-2, 3) if (q + k) % 12 in ct1), key=lambda x: (abs(x - q), x < q), default=q)
            elif not was_ct and pc not in key_pcs and pc not in ct1:
                q = min((q + k for k in range(-2, 3) if (q + k) % 12 in key_pcs), key=lambda x: abs(x - q), default=q)
            if lo is not None:
                while q < lo: q += 12
            if hi is not None:
                while q > hi: q -= 12
            vv = int(max(30, min(118, (self._acc(s, p, part, src_bar) if v == 90 else v) * vel_scale + vel_add)))
            key_ = (round(s, 4), q)
            if key_ not in out or out[key_][3] < vv: out[key_] = (t0 + s, d if keep_len else min(d, 0.25), q, vv)
        return sorted(out.values())

    def _acc(self, s, p, part, b):
        """曲1の MIDI は強さが全部 90 なので、夜明けの窓口と同じ強弱を付ける: 16分の位置で 100・74・86・70、小節の頭 +6、
        同じ瞬間でいちばん上の音（旋律側）+6、少しだけゆらす（同じ曲・同じ音ならいつも同じ値）"""
        pos = round((s % 1) * 4) % 4; v = (100, 74, 86, 70)[pos] + (6 if abs(s) < 1e-6 else 0)
        same = [q for t, d, q, w in self._bar(part, b) if abs(t - s) < 1e-6]
        if part == "R" and same and p == max(same): v += 6
        if part == "R" and len(same) > 1 and p == min(same): v -= 6                # 下の重ねは少し弱く
        h = (int(s * 97) * 31 + p * 17 + b * 13) % 11 - 5                          # 決まったゆらぎ（-5〜+5）
        return v + h

    def drums(self, src_bar, t0, vel_scale=1.0):
        MAP = {36: "kick", 35: "kick", 38: "snare", 40: "snare", 37: "snare", 42: "hihat", 44: "hihat", 46: "hihat", 49: "crash", 57: "crash", 51: "ride"}
        return [(t0 + s, MAP[p], int(min(127, (self._acc(s, p, "D", src_bar) if v == 90 else v) * vel_scale))) for s, d, p, v in self._bar("D", src_bar) if p in MAP]

    def list(self):
        for b in self.bars:
            r = self._bar("R", b); l = self._bar("L", b); bs = self._bar("B", b); dr = self._bar("D", b)
            vs = [self._acc(t, q, "R", b) for t, d, q, v in r] or [0]
            print(f"{b:2d} {SONG1_CH[b - 1]:9s} 右手 {len(r):3d} 音（強さ {min(vs)}〜{max(vs)}）・左手 {len(l):2d}・ベース {len(bs):2d}・ドラム {len(dr):2d}")


if __name__ == "__main__":
    S1 = Song1(); S1.list()
    print(S1.part("R", 13, "Gmaj9", [7, 9, 11, 0, 2, 4, 6], 0)[:12])
    print(S1.part("B", 13, "Gmaj9", [7, 9, 11, 0, 2, 4, 6], 0))
