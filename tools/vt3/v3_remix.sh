#!/bin/bash
# 2026-12-01 ステムの混ぜ直し。使い方: v3_remix.sh <もとのJSONの名前> <新しい名前> <書き出しの曲名> [remix.mjs の引数: --mute drums --gain bass-kfbSub=-2 ...]
#   曲を作り直さず、残しておいたステムを混ぜ直して、仕上げ（v3_finish）までする（1〜2分）
cd /home/claude/wt-mix
export HF_HOME=/tmp/hf
src=$1; f=$2; name=$3; shift 3; Q=/mnt/user-data/outputs/vbq; sd=/tmp/vp25/stems/$src
[ -f $sd/$src.stems.json ] || { echo "× ステムがありません（先に v3_stems.sh で書き出す）: $src"; exit 1; }
for ext in json json.meta json.secs json.fade json.gain json.fx json.flags; do [ -f $Q/$src.$ext ] && cp $Q/$src.$ext $Q/$f.$ext; done
node tools/composer/remix.mjs $sd/$src.stems.json --out /tmp/vp25/cl/$f.wav "$@" || exit 1
ffmpeg -v error -y -i /tmp/vp25/cl/$f.wav -c:a flac /tmp/vp25/raw/$f.flac
bash /tmp/vp25/tools/v3_finish.sh /tmp/vp25/cl/$f.wav 2>&1 | tail -1
case "$f" in *vo) af="highshelf=f=5000:g=2:t=s:w=0.6,alimiter=limit=0.82:level=false";; *) af="highshelf=f=5000:g=3.5:t=s:w=0.6,highshelf=f=11000:g=1.5:t=s:w=0.6,alimiter=limit=0.82:level=false";; esac
in=/tmp/vp25/out/$f.fin.flac; [ -f $in ] || in=/mnt/user-data/outputs/vt3/all/$f.mp3
ffmpeg -v error -y -i $in -af "$af" -c:a libmp3lame -b:a 256k "/mnt/user-data/outputs/vt3/all/$name.mp3"
rm -f /tmp/vp25/cl/$f.wav /tmp/vp25/out/$f.wav /tmp/vp25/out/$f.fin.flac
echo "書き出し: $name"
