#!/usr/bin/env bash
# Render một cảnh Manim (qua tools/render_all.sh, tức qua hàng đợi chung) rồi chép mp4 vào thư mục tập.
# Dùng: tools/render.sh episodes/<tập>/scenes/<file>.py S01Hook [-qh|-ql]
set -euo pipefail
FILE="$1"; SCENE="$2"; Q="${3:--qh}"
bash "$(dirname "$0")/render_all.sh" "$FILE" "$Q" "$SCENE"
EP_DIR="$(dirname "$FILE")"
OUT=$(ls -t media/videos/"$(basename "$FILE" .py)"/*/"$SCENE".mp4 | head -1)
cp "$OUT" "$EP_DIR/$SCENE.mp4"
echo "Rendered -> $EP_DIR/$SCENE.mp4"
