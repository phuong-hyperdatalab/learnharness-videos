#!/usr/bin/env bash
# Render mọi Scene trong một file Manim qua Docker, qua hàng đợi chung toàn máy D:/Project/.studio-queue (xem ../RENDERING.md).
# Dùng: bash tools/render_all.sh episodes/<tập>/scenes/<file>.py [-ql|-qh] [Scene ...]
#   -qh = 1080p30 (media/videos/<file>/1080p30); -ql = 480p15 (nháp). Không gọi docker trực tiếp.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd -W 2>/dev/null || pwd)"
FILE="$1"; Q="${2:--qh}"; shift; [ $# -gt 0 ] && shift
SCENES=("$@"); [ ${#SCENES[@]} -eq 0 ] && SCENES=(-a)
EXTRA=(); [ "$Q" = "-qh" ] && EXTRA=(--fps 30)
LOG="$(mktemp)"
for try in 1 2 3; do
  set +e
  MSYS_NO_PATHCONV=1 python D:/Project/.studio-queue/studio_queue.py run render --project harness --eta 900 --     docker run --rm --memory=3g --cpus=4 -v "$ROOT":/manim -w /manim manimcommunity/manim:stable     manim "$Q" "${EXTRA[@]}" --media_dir /manim/media "$FILE" "${SCENES[@]}" > "$LOG" 2>&1
  rc=$?; set -e
  grep -E "Error|Traceback|Rendered" "$LOG" || true
  # Lỗi của hàng đợi (file đang mở trên Windows) thì thử lại; lỗi Manim thì dừng để sửa cảnh.
  if grep -q "studio_queue.py\|WinError 32" "$LOG" && ! grep -q "Rendered" "$LOG"; then echo "render_all: lỗi hàng đợi, thử lại lần $try"; sleep 10; continue; fi
  rm -f "$LOG"; exit $rc
done
rm -f "$LOG"; exit 1
