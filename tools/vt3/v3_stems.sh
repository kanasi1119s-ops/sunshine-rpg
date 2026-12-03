#!/bin/bash
# 2026-12-01 ステムで書き出す版の v3_render.sh。使い方: v3_stems.sh <JSONの名前> <書き出しの曲名>
#   楽器ごとのステムを /tmp/vp25/stems/<名前>/ に残すので、あとで v3_remix.sh で「抜く・上下」が1分ほどでできる
cd /home/claude/wt-mix
export SUNSHINE_VOICEBANKS=/home/claude/voicebanks HF_HOME=/tmp/hf
f=$1; name=$2; j=/mnt/user-data/outputs/vbq/$f.json; sd=/tmp/vp25/stems/$f
timeout 3600 node tools/composer/stems.mjs $j $(cat $j.flags) --out $sd > /tmp/vp25/st-$f.log 2>&1 || { echo "× ステムの書き出し失敗: $name"; tail -5 /tmp/vp25/st-$f.log; exit 1; }
node tools/composer/remix.mjs $sd/$f.stems.json --out /tmp/vp25/cl/$f.wav >> /tmp/vp25/st-$f.log 2>&1 || { echo "× 混ぜ失敗"; tail -5 /tmp/vp25/st-$f.log; exit 1; }
ffmpeg -v error -y -i /tmp/vp25/cl/$f.wav -c:a flac /tmp/vp25/raw/$f.flac
python3 /tmp/vp25/tools/stems_compact.py $sd/$f.stems.json >> /tmp/vp25/st-$f.log 2>&1   # 2026-12-01 ディスクの空きが少ないので小さくする
bash /tmp/vp25/tools/v3_finish.sh /tmp/vp25/cl/$f.wav 2>&1 | tail -1
case "$f" in *vo) af="highshelf=f=5000:g=2:t=s:w=0.6,alimiter=limit=0.89:level=false";; *) af="highshelf=f=5000:g=3.5:t=s:w=0.6,highshelf=f=11000:g=1.5:t=s:w=0.6,alimiter=limit=0.89:level=false";; esac
ffmpeg -v error -y -i /mnt/user-data/outputs/vt3/all/$f.mp3 -af "$af" -c:a libmp3lame -b:a 256k "/mnt/user-data/outputs/vt3/all/$name.mp3"
rm -f /tmp/vp25/cl/$f.wav /tmp/vp25/out/$f.wav
grep "^  " /tmp/vp25/st-$f.log | head -20
echo "書き出し: $name"
# 2026-12-03 耳の代わりのチェック（人間「作った曲を確認できるシステムを作ろうか」）。結果の全部は /mnt/user-data/outputs/vt3/checks/<名前>.txt
timeout 1200 python3 /home/claude/wt-mix/tools/vt3/song_check.py "$f" "/mnt/user-data/outputs/vt3/all/$name.mp3" | head -2
