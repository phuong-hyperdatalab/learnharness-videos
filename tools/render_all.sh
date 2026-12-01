#!/usr/bin/env bash
# Render mọi Scene trong một file Manim qua Docker.
# Dùng: bash tools/render_all.sh episodes/<tập>/scenes/<file>.py [-ql|-qh]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd -W 2>/dev/null || pwd)"
FILE="$1"; Q="${2:--qh}"
MSYS_NO_PATHCONV=1 docker run --rm -v "$ROOT":/manim -w /manim manimcommunity/manim:stable \
  manim "$Q" -a --media_dir /manim/media "$FILE" 2>&1 | grep -E "Error|Traceback|Rendered" || true
