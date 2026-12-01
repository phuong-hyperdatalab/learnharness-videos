#!/usr/bin/env bash
# Render mọi Scene trong một file Manim qua Docker, qua khoá render chung toàn máy (../_shared/render-lock.sh, xem ../RENDERING.md).
# Dùng: bash tools/render_all.sh episodes/<tập>/scenes/<file>.py [-ql|-qh]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd -W 2>/dev/null || pwd)"
LOCK="$(cd "$(dirname "$0")/../.." && pwd)/_shared/render-lock.sh"
FILE="$1"; Q="${2:--qh}"
EP="$(basename "$(dirname "$(dirname "$FILE")")")"
MSYS_NO_PATHCONV=1 ETA_MIN="${ETA_MIN:-45}" bash "$LOCK" harness "$EP" -- \
  docker run --rm --memory=3g --cpus=4 -v "$ROOT":/manim -w /manim manimcommunity/manim:stable \
  manim "$Q" -a --media_dir /manim/media "$FILE" 2>&1 | grep -E "Error|Traceback|Rendered|render-lock" || true
