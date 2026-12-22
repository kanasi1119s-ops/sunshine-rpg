#!/usr/bin/env bash
# Ardour のセッションのひな形（tools/composer/ardour-template.mjs）を作り直す。
#   bash tools/composer/daw-check/make-ardour-template.sh
# いつ使うか: Ardour の新しい版で、書き出したセッションが開けなくなったとき。新しい版の Ardour に空のセッションを作らせ、そこから取り出し直す。
# 作り直したら、必ず daw-check.mjs で確かめる（docs/sound/daw-export.md）。
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
lua="${ARDOUR_LUA:-}"
if [ -z "$lua" ]; then
  for v in 9 8 7; do
    if command -v "ardour${v}-lua" >/dev/null 2>&1; then lua="$(command -v "ardour${v}-lua")"; break; fi
  done
fi
if [ -z "$lua" ]; then echo "× Ardour（ardourN-lua）が見つかりません。ARDOUR_LUA に場所を書いてください" >&2; exit 1; fi
version="$("$lua" --version 2>&1 | sed -n 's/.*version \([0-9][0-9.]*\).*/\1/p' | head -1)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
ARDOUR_REF_DIR="$work/ref1" "$lua" "$here/make-ardour-ref.lua" >/dev/null 2>&1 || true
if [ ! -f "$work/ref1/ref1.ardour" ]; then echo "× Ardour が空のセッションを作れませんでした" >&2; exit 1; fi
python3 "$here/gen-ardour-template.py" "$work/ref1/ref1.ardour" "$here/../ardour-template.mjs" "${version:-?}"
echo "○ ardour-template.mjs を作り直しました（Ardour ${version:-?}）"
