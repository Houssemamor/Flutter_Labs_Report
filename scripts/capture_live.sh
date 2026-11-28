#!/usr/bin/env bash
# Launch each lab on the Linux desktop and capture the rendered window.
# Requires: flutter, spectacle, and cmake/ninja on PATH (venv/bin).
set -u
BASE="$(cd "$(dirname "$0")/.." && pwd)"
export PATH="$BASE/.venv/bin:$PATH"
mkdir -p "$BASE/screenshots/live"

for LAB in Flutter_TP1 Flutter_TP2 Flutter_TP3 FLutter_TP3_RestApi Flutter_TP4 Flutter_TP5 Flutter_Lab4; do
  LOG="/tmp/opencode/${LAB}_linux.log"
  echo "=== $LAB ==="
  (cd "$BASE/repos/$LAB" && flutter run -d linux > "$LOG" 2>&1) &
  RUN_PID=$!
  READY=0
  for _ in $(seq 1 240); do
    if grep -q "Syncing files to device Linux" "$LOG" 2>/dev/null; then
      READY=1
      break
    fi
    if grep -qiE "^Error:|Build failed|Exception" "$LOG" 2>/dev/null; then
      break
    fi
    sleep 1
  done
  if [ "$READY" -eq 1 ]; then
    sleep 4
    spectacle -i -b -n -o "$BASE/screenshots/live/${LAB}.png" -f >/dev/null 2>&1
    if [ -f "$BASE/screenshots/live/${LAB}.png" ]; then
      echo "  captured $(basename "$BASE/screenshots/live/${LAB}.png")"
    else
      echo "  screenshot failed"
    fi
  else
    echo "  app did not start: $(tail -3 "$LOG" | tr '\n' ' ')"
  fi
  pkill -P "$RUN_PID" 2>/dev/null || true
  kill "$RUN_PID" 2>/dev/null || true
  sleep 2
done
