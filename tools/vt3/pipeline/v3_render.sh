#!/bin/bash
# v3（UG 曲）の書き出し（作業場所が新しくなったので tools/vt25-pipeline/vt_render.sh から作り直した）。使い方: v3_render.sh <JSONの名前> <書き出しの曲名>
cd /home/claude/wt-mix
export SUNSHINE_VOICEBANKS=/home/claude/voicebanks HF_HOME=/tmp/hf
f=$1; name=$2; j=/mnt/user-data/outputs/vbq/$f.json
timeout 3600 node tools/composer/song.mjs build $j --wav $(cat $j.flags) --out /tmp/vp25/cl > /tmp/vp25/cl-$f.log 2>&1
grep -A3 "^×" /tmp/vp25/cl-$f.log | head -4
if grep -q "^×" /tmp/vp25/cl-$f.log || [ ! -f /tmp/vp25/cl/$f.wav ]; then echo "× 書き出し失敗: $name"; tail -5 /tmp/vp25/cl-$f.log; exit 1; fi
ffmpeg -v error -y -i /tmp/vp25/cl/$f.wav -c:a flac /tmp/vp25/raw/$f.flac
bash /tmp/vp25/tools/v3_finish.sh /tmp/vp25/cl/$f.wav 2>&1 | tail -1
case "$f" in *vo) af="highshelf=f=5000:g=2:t=s:w=0.6,alimiter=limit=0.89:level=false";; *) af="highshelf=f=5000:g=3.5:t=s:w=0.6,highshelf=f=11000:g=1.5:t=s:w=0.6,alimiter=limit=0.89:level=false";; esac
ffmpeg -v error -y -i /mnt/user-data/outputs/vt3/all/$f.mp3 -af "$af" -c:a libmp3lame -b:a 256k "/mnt/user-data/outputs/vt3/all/$name.mp3"
rm -f /tmp/vp25/cl/$f.wav /tmp/vp25/out/$f.wav
echo "書き出し: $name"
