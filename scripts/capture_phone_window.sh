#!/usr/bin/env bash
# Fallback phone capture: app-mode browser sized to a phone, captured by the
# desktop screenshot tool, then cropped to the viewport by crop_phone.py.
set -u
BASE="$(cd "$(dirname "$0")/.." && pwd)"
LABS=(Flutter_TP2 Flutter_TP3 FLutter_TP3_RestApi Flutter_Lab4)
PORT=8170

for LAB in "${LABS[@]}"; do
  PORT=$((PORT + 1))
  RAW="/tmp/opencode/${LAB}_phone_raw.png"
  echo "=== $LAB ==="
  (cd "$BASE/repos/$LAB/build/web" && python3 -m http.server "$PORT" --bind 127.0.0.1 >/dev/null 2>&1) &
  SERVER=$!
  brave --app="http://127.0.0.1:$PORT" \
        --user-data-dir="/tmp/opencode/win_${LAB}" \
        --no-first-run --window-size=430,1100 >/dev/null 2>&1 &
  BROWSER=$!
  sleep 28
  spectacle -i -b -n -o "$RAW" -f >/dev/null 2>&1
  if [ -f "$RAW" ]; then
    "$BASE/.venv/bin/python" "$BASE/scripts/crop_phone.py" "$RAW" "$BASE/screenshots/phone/${LAB}.png" || \
      cp "$RAW" "$BASE/screenshots/phone/${LAB}.png"
  fi
  kill "$BROWSER" "$SERVER" 2>/dev/null || true
  sleep 2
done
