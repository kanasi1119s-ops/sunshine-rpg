#!/bin/bash
# MIDI のチャンネル（15）に入りきらない曲を、2回に分けて書き出して重ねる（2026-12-03 人間「20種類の音源を使って壮大なインスト曲を作って」）。
# 使い方: v3_render_split.sh <JSONの名前> <書き出しの曲名>   … <JSON>.groupA（役割名の言葉の list）に当たるパートとドラムを A、残りを B にする
cd /home/claude/wt-mix
export HF_HOME=/tmp/hf
f=$1; name=$2; j=/mnt/user-data/outputs/vbq/$f.json
python3 - $j <<'P'
import json, sys
j = sys.argv[1]; js = json.load(open(j)); ga = json.load(open(j + ".groupA")); DR = ("kick", "snare", "hihat", "tom", "crash", "ride")
isA = lambda p: p["instrument"] in DR or any(w in p.get("role", "") for w in ga)
for tag, keep in (("a", True), ("b", False)):
    o = dict(js); o["parts"] = [p for p in js["parts"] if isA(p) == keep]; o.pop("vocals", None)
    json.dump(o, open(j.replace(".json", f"-{tag}.json"), "w"), ensure_ascii=False)
    print(tag, len(o["parts"]), "パート")
P
for t in a b; do
  timeout 3600 node tools/composer/song.mjs build ${j%.json}-$t.json --wav $(cat $j.flags) --out /tmp/vp25/cl > /tmp/vp25/cl-$f-$t.log 2>&1
  grep -E "^×|チャンネル|出ない音" /tmp/vp25/cl-$f-$t.log | head -3
  [ -f /tmp/vp25/cl/$f-$t.wav ] || { echo "× $t の書き出し失敗"; tail -5 /tmp/vp25/cl-$f-$t.log; exit 1; }
done
python3 - /tmp/vp25/cl/$f-a.wav /tmp/vp25/cl/$f-b.wav /tmp/vp25/cl/$f.wav <<'P'
import sys, soundfile as sf, numpy as np
a, sr = sf.read(sys.argv[1]); b, sr2 = sf.read(sys.argv[2]); assert sr == sr2
n = max(len(a), len(b)); out = np.zeros((n, 2)); out[:len(a)] += a; out[:len(b)] += b
pk = np.abs(out).max(); out = out * (0.95 / pk) if pk > 0.95 else out
sf.write(sys.argv[3], out, sr, subtype="PCM_24"); print("重ねた:", round(n / sr, 1), "秒・ピーク", round(20 * np.log10(pk), 1), "dB")
P
rm -f /tmp/vp25/cl/$f-a.wav /tmp/vp25/cl/$f-b.wav ${j%.json}-a.json ${j%.json}-b.json
ffmpeg -v error -y -i /tmp/vp25/cl/$f.wav -c:a flac /tmp/vp25/raw/$f.flac
bash /tmp/vp25/tools/v3_finish.sh /tmp/vp25/cl/$f.wav 2>&1 | tail -1
af="highshelf=f=5000:g=3.5:t=s:w=0.6,highshelf=f=11000:g=1.5:t=s:w=0.6,alimiter=limit=0.89:level=false"
ffmpeg -v error -y -i /mnt/user-data/outputs/vt3/all/$f.mp3 -af "$af" -c:a libmp3lame -b:a 256k "/mnt/user-data/outputs/vt3/all/$name.mp3"
rm -f /tmp/vp25/cl/$f.wav /tmp/vp25/out/$f.wav
echo "書き出し: $name"
timeout 1200 python3 /home/claude/wt-mix/tools/vt3/song_check.py "$f" "/mnt/user-data/outputs/vt3/all/$name.mp3" | head -2
