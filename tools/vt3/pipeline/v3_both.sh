#!/bin/bash
# 歌入りと歌なし（BGM）を続けて書き出す。使い方: v3_both.sh <台本.py> <名前（ug-07-yuki）> <版（v3）> "<曲名（UG07 ふたりぶんの足あと）>"
# 2026-11-29: 作業場所が新しくなって /tmp の手順書きが消えたので、リポジトリに入れた（tools/vt3/pipeline/。/tmp/vp25/tools へ写して使う）
set -e; sc=$1; slug=$2; ver=$3; name=$4; G=/home/claude/wt-mix/assets-src/ai-songs/_gen; Q=/mnt/user-data/outputs/vbq
cd $G && VB_VOCAL=1 python3 $sc $Q/$slug-${ver}vo.json > /dev/null && python3 $sc $Q/$slug-$ver.json > /dev/null
bash /tmp/vp25/tools/v3_render.sh $slug-${ver}vo "$name（歌：重音テト・仮）$ver"
bash /tmp/vp25/tools/v3_render.sh $slug-$ver "$name（BGM・仮）$ver"
