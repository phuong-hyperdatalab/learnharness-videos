#!/usr/bin/env bash
# Render một cảnh Manim bằng Docker (máy này chặn DLL của ManimPango nên không chạy Manim native).
# Dùng: tools/render.sh episodes/p0-01-vi-sao-can-harness/scenes/p0_01.py S01Hook [-qh|-ql|-qk]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd -W 2>/dev/null || pwd)"
FILE="$1"; SCENE="$2"; Q="${3:--qh}"
MSYS_NO_PATHCONV=1 docker run --rm -v "$ROOT":/manim -w /manim manimcommunity/manim:stable \
  manim "$Q" --media_dir /manim/media "$FILE" "$SCENE"
EP_DIR="$(dirname "$FILE")"
OUT=$(ls -t media/videos/"$(basename "$FILE" .py)"/*/"$SCENE".mp4 | head -1)
cp "$OUT" "$EP_DIR/$SCENE.mp4"
echo "Rendered -> $EP_DIR/$SCENE.mp4"
