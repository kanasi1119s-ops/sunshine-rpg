#!/bin/bash
# vt25（第2弾）の書き出し。使い方: vt_render.sh <JSONの名前（vt25-NN-slug-vX）> <書き出しの曲名（例: 02 サイダーカウントダウン（歌：重音テト・仮）v4）>
cd /home/claude/wt-mix
export SUNSHINE_VOICEBANKS=/home/claude/voicebanks HF_HOME=/tmp/hf   # 2026-11-04 作業場所が新しくなり、テトの音源は ~/voicebanks ではなく /home/claude/voicebanks に置いた
f=$1; name=$2; j=/mnt/user-data/outputs/vbq/$f.json
timeout 3600 node tools/composer/song.mjs build $j --wav $(cat $j.flags) --out /tmp/vp25/cl > /tmp/vp25/cl-$f.log 2>&1
grep -A3 "^×" /tmp/vp25/cl-$f.log | head -4
if grep -q "^×" /tmp/vp25/cl-$f.log || [ ! -f /tmp/vp25/cl/$f.wav ]; then echo "× 書き出し失敗（送らない）: $name"; sed -i "/^$f|/d" /tmp/vp25/v3q.done; exit 1; fi   # 失敗した書き出しは仕上げない（歌なしの版ができてしまうため）。待ち行列に戻す
bash /tmp/vp25/tools/v3_finish.sh /tmp/vp25/cl/$f.wav 2>&1 | tail -1
case "$f" in *vo) af="highshelf=f=5000:g=2:t=s:w=0.6,alimiter=limit=0.89:level=false";; *) af="highshelf=f=5000:g=3.5:t=s:w=0.6,highshelf=f=11000:g=1.5:t=s:w=0.6,alimiter=limit=0.89:level=false";; esac
ffmpeg -v error -y -i /mnt/user-data/outputs/vt3/all/$f.mp3 -af "$af" -c:a libmp3lame -b:a 256k "/mnt/user-data/outputs/vt3/all/$name.mp3"
mkdir -p /tmp/vp25/raw; ffmpeg -v error -y -i /tmp/vp25/cl/$f.wav -c:a flac /tmp/vp25/raw/$f.flac   # 2026-11-12: 仕上げ前の音を残す（場面の大きさだけ直すとき、書き出し直さなくてよい → v3_refinish.sh）
rm -f /tmp/vp25/cl/$f.wav /tmp/vp25/out/$f.wav
echo "書き出し: $name"
# 2026-12-03 耳の代わりのチェック（人間「作った曲を確認できるシステムを作ろうか」）。結果の全部は /mnt/user-data/outputs/vt3/checks/<名前>.txt
timeout 1200 python3 /home/claude/wt-mix/tools/vt3/song_check.py "$f" "/mnt/user-data/outputs/vt3/all/$name.mp3" | head -2
