#!/usr/bin/env python3
"""曲の台本（assets-src/ai-songs/_gen/u*.py。pk_lib の Kit で書いたもの）から、テトの動画づくりに使うファイルをまとめて作る。
作るもの（出力フォルダの中）: song.json（速さ）・song.ust（歌の音と言葉）・disp.json（漢字まじりの歌詞と、色をぬる場所）・en.json（英訳）・songs.tsv（曲名）・voc.wav（歌だけの音。口の動きを合わせるのに使う）
使い方: [PART=9] python3 tools/mv/kit_song_to_mv.py <曲の台本.py> <歌詞の表.txt> <音のファイル（長さを合わせる）> <出力フォルダ>
歌詞の表（1行に1つ）:
  1行目   曲名 | 英語の曲名
  2行目〜 歌詞 | 英訳        漢字は {漢字:よみ}、助詞の「は・へ」は {は:わ}{へ:え} と書く。「っ」は、歌の音にないときは自動で前の字にくっつける。「を」は「お」と同じに見る
2026-12-30 人間「初めの80秒でテト動画を作りましょう。インスタ用だけど全部使って」"""
import sys, os, json, re, runpy, subprocess
import numpy as np, soundfile as sf
SCRIPT, LY, AUDIO, OUT = [os.path.abspath(x) for x in sys.argv[1:5]]; os.makedirs(OUT, exist_ok=True)
LEAD = float(os.environ.get("MV_LEAD", "0.12"))      # 曲の1拍目が、音のファイルの何秒目か（songkit の書き出しは 0.12 秒）
G = {}
class _Stop(Exception): pass
src = open(SCRIPT, encoding="utf-8").read(); cut = src.index('if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "notes"')      # 歌の音がそろった所までを読む
sys.path.insert(0, os.path.dirname(SCRIPT)); sys.argv = [SCRIPT, "notes"]; exec(compile(src[:cut], SCRIPT, "exec"), G)
NOTES, BPM, s = G["NOTES"], G["BPM"], G["s"]; LB = LEAD * BPM / 60
# --- 速さと、歌の音（UST） ---
json.dump(dict(bpm=BPM, beats=4), open(f"{OUT}/song.json", "w"))
ev = []; q = 0
def put(L, w, p): ev.append((int(round(L)), w, p))
for b, d, p, w in NOTES:
    a, z = int(round((b + LB) * 480)), int(round((b + d + LB) * 480))
    if a > q: put(a - q, "R", 60)
    put(z - a, w, p); q = z
T = ["[#VERSION]", "UST Version1.2", "[#SETTING]", f"Tempo={BPM:.2f}"]
for i, (L, w, p) in enumerate(ev): T += [f"[#{i:04d}]", f"Length={L}", f"Lyric={w}", f"NoteNum={p}"]
open(f"{OUT}/song.ust", "wb").write(("\r\n".join(T + ["[#TRACKEND]"]) + "\r\n").encode("cp932"))
# --- 漢字まじりの歌詞と、色をぬる場所 ---
rows = [l.rstrip("\n") for l in open(LY, encoding="utf-8") if l.strip()]; TJ, TE = [x.strip() for x in rows[0].split("|")]
W = [n[3] for n in NOTES]; k = 0; disp = []; en = []
for r in rows[1:]:
    ja, e = [x.strip() for x in r.split("|")]; en.append(e); t = ""; un = []      # un: (よみの1字, 表示のはじめ, おわり)
    for m in re.finditer(r"\{([^:}]+):([^}]+)\}|(.)", ja):
        if m[1]:
            L, Y = len(m[1]), m[2]
            for i, c in enumerate(Y): un.append((c, len(t) + L * i / len(Y), len(t) + L * (i + 1) / len(Y)))
            t += m[1]
        else:
            if re.match(r"[ぁ-ゖー]", m[3]): un.append((m[3], len(t), len(t) + 1))
            elif re.match(r"[ァ-ヶ]", m[3]): un.append((chr(ord(m[3]) - 0x60), len(t), len(t) + 1))
            t += m[3]
    x = []; i = 0
    while i < len(un):
        if un[i][0] == "っ" and not (k < len(W) and W[k].startswith("っ")): x[-1][1] = un[i][2]; i += 1; continue
        assert k < len(W), ("歌の音が足りない", t); w = W[k]; got = "".join(u[0] for u in un[i:i + len(w)])
        assert got.replace("を", "お") == w.replace("を", "お"), ("歌とよみがちがう", t, "歌", W[k:k + 6], "表", got); x.append([un[i][1], un[i + len(w) - 1][2]]); i += len(w); k += 1
    disp.append(dict(t=t, n=len(x), x=x))
assert k == len(W), ("歌の音があまった", W[k:k + 12])
json.dump(disp, open(f"{OUT}/disp.json", "w"), ensure_ascii=False); json.dump(en, open(f"{OUT}/en.json", "w"), ensure_ascii=False); open(f"{OUT}/songs.tsv", "w", encoding="utf-8").write(f"01\t{TJ}\t{TE}\t\t\n")
# --- 歌だけの音 ---
v, sr = sf.read(f"{s.work}/stems/voc.flac", always_2d=True); o = int(round((s.t0 - LEAD) * sr)); v = v[o:] if o > 0 else np.pad(v, ((-o, 0), (0, 0)))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", AUDIO], capture_output=True, text=True).stdout); n = int(dur * sr) + 1
v = v[:n]; v = np.pad(v, ((0, max(0, n - len(v))), (0, 0))); sf.write(f"{OUT}/voc.wav", v, sr)
print("ok", TJ, "/", TE, len(NOTES), "音", len(disp), "行", round(dur, 2), "秒")
