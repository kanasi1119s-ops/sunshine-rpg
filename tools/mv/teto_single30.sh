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
# 2026-12-07 人間「上の切れてる部分直して」「横幅を上と下で合わせて」: 歌詞の枠は右はしまで（x 58〜975）、テトは枠のすぐ右から。枠のふちは x 64〜966・y 64〜1014（ピクセル単位で測った）。上下とも横 840 にそろえ、重ねずにすき間なくくっつける
# 2026-12-07 さらに: 枠の形（下のまん中が上がっている）に合わせて、テトの絵を枠の下に「もぐりこませ」、枠を上のレイヤーにして重ねる（人間「上の画像が下のよりレイヤーが上になれば重なっても違和感ない」）。
#   枠の外（背景）は tools/mv/teto_panel_mask.png で透明にする（舞台なしの背景から作った形。舞台ありの背景で使うときは、その背景から作り直す）
IGF="[0:v]split=3[a][b][c];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=108:192,boxblur=3:1,scale=1080:1920,eq=brightness=-0.15[bg];[b]crop=903:951:64:64,scale=840:885:flags=lanczos,format=rgba[p0];movie=/home/claude/wt-mix/tools/mv/teto_panel_mask.png,format=gray,loop=-1:1[m];[p0][m]alphamerge[p];[c]crop=953:1080:967:0,scale=840:952:flags=lanczos[t];[bg][t]overlay=120:917[x];[x][p]overlay=120:41:shortest=1"
ffmpeg -nostdin -y -v error -i $o -filter_complex "$IGF,fps=24[v]" -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "/tmp/v14/out/$no.igf.mp4"
ffmpeg -nostdin -y -v error -ss $ss -t 30 -i $o -filter_complex "$IGF,fps=24,fade=t=out:st=29.2:d=0.8[v];[0:a]afade=t=in:d=0.3,afade=t=out:st=28.5:d=1.5[a]" -map "[v]" -map "[a]" \
  -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "/tmp/v14/out/$no.ig30.mp4"
cp $o "$dst/$name（ボカロ・YouTube）.mp4"; cp /tmp/v14/out/$no.igf.mp4 "$dst/$name（ボカロ・Instagram・フル）.mp4"; cp /tmp/v14/out/$no.ig30.mp4 "$dst/$name（ボカロ・Instagram・30秒）.mp4"
rm -f $o /tmp/v14/out/$no.igf.mp4 /tmp/v14/out/$no.ig30.mp4
echo "ok $name"
