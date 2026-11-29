#!/bin/bash
# 1曲ぶんの「舞台で歌うテト」の動画: YouTube 用（1920×1080・48コマ/秒）と Instagram 用（縦 1080×1920 のフルと1分）を作る。
# 2026-11-29 人間「テトのいつものやつ使って。あと、良いやおkと言ったやつで作ってないのは全部テトの動画で作って」
# 使い方: teto_single.sh <番号> <songs.tsv> <歌の mp3> <vbq の名前（ug-14-friend-v1vo）> <UST> <英訳 json> <1分の切り抜きの始まり（秒）> <出力の名前> <出力フォルダ>
#   前もって: /tmp/yt2/tm（切り抜きを 0.66 倍）・/tmp/yt2/stage.png（舞台の絵）・並び（teto_mv.py の MV_DRY=1）を /tmp/v14/seq/<番号>.mp4.seq.json に
set -e
no=$1; tsv=$2; a=$3; b=$4; ust=$5; en=$6; ss=$7; name=$8; dst=$9
cd /home/claude/wt-mix; mkdir -p "$dst" /tmp/v14/out
o=/tmp/v14/out/$no.mp4
MV_ALBUM_J="サンシャイン・ピクセル・サウンド" MV_ALBUM_E="SUNSHINE PIXEL SOUND" MV_KANA=/mnt/user-data/outputs/vbq/$b.json.kana MV_EN=$en MV_SMOOTH=1 MV_FPS=48 \
  python3 tools/mv/stage_mv.py 01 "$tsv" "$a" /mnt/user-data/outputs/vbq/$b.json "$ust" /tmp/v14/seq/$no.mp4.seq.json /tmp/yt2/tm /tmp/yt2/stage.png $o.tmp.mp4 2>&1 | grep -v -i "warn\|pkg_res" | tail -2
mv $o.tmp.mp4 $o
# 縦（上に歌詞ボード、下に台のテト）。前と同じ形
IGF="[0:v]split=3[a][b][c];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=108:192,boxblur=3:1,scale=1080:1920,eq=brightness=-0.15[bg];[b]crop=889:951:71:60,scale=-2:880[p];[c]crop=960:1080:960:0,scale=-2:880[t];[bg][p]overlay=(W-w)/2:100[x];[x][t]overlay=(W-w)/2:980"
ffmpeg -nostdin -y -v error -i $o -filter_complex "$IGF,fps=24[v]" -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "/tmp/v14/out/$no.igf.mp4"
ffmpeg -nostdin -y -v error -ss $ss -t 60 -i $o -filter_complex "$IGF,fps=24,fade=t=in:d=0.6,fade=t=out:st=59.2:d=0.8[v];[0:a]afade=t=in:d=0.6,afade=t=out:st=58.5:d=1.5[a]" -map "[v]" -map "[a]" \
  -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "/tmp/v14/out/$no.ig1.mp4"
cp $o "$dst/$name（ボカロ・YouTube）.mp4"; cp /tmp/v14/out/$no.igf.mp4 "$dst/$name（ボカロ・Instagram・フル）.mp4"; cp /tmp/v14/out/$no.ig1.mp4 "$dst/$name（ボカロ・Instagram・1分）.mp4"
rm -f $o /tmp/v14/out/$no.igf.mp4 /tmp/v14/out/$no.ig1.mp4
echo "ok $name"
