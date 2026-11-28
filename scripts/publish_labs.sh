#!/usr/bin/env bash
# Publish each verified lab as a public GitHub repository.
set -u
BASE="$(cd "$(dirname "$0")/.." && pwd)"
REPORT_URL="https://github.com/Houssemamor/Flutter_Labs_Report"
PDF_URL="$REPORT_URL/blob/main/Flutter_Labs_Report.pdf"

publish() {
  local LAB="$1" SOURCE="$2" TARGET="$3"
  local D="$BASE/repos/$LAB"
  echo "=== $LAB -> Houssemamor/$TARGET ==="

  mkdir -p "$D/proof" "$D/screenshots"
  cp "$BASE/proof/${LAB}_verify.log" "$D/proof/commands.log"
  cp "$BASE/proof/${LAB}_test_after.log" "$D/proof/test_after.log"
  cp "$BASE/proof/${LAB}_analyze_after.log" "$D/proof/analyze_after.log"
  cp "$BASE/proof/raw/${LAB}_analyze_before.log" "$D/proof/analyze_before.log"
  cp "$BASE/proof/raw/${LAB}_test_before.log" "$D/proof/test_before.log"
  cp "$BASE/screenshots/terminal/${LAB}_proof.png" "$D/screenshots/verification_terminal.png"
  if [ -f "$BASE/screenshots/live/${LAB}.png" ]; then
    cp "$BASE/screenshots/live/${LAB}.png" "$D/screenshots/app_live.png"
  fi

  grep -qxF 'build/' "$D/.gitignore" || echo 'build/' >> "$D/.gitignore"

  cat >> "$D/README.md" <<EOF

## Completion and verification

Source correction repository: https://github.com/$SOURCE
Verified on 2026-11-28 with Flutter 3.47.3:

    flutter pub get
    dart fix --apply
    flutter create . --platforms web
    flutter analyze
    flutter test
    flutter build web

Captured command output and before/after test logs are in \`proof/\`.
Screenshots of the verification transcript and the running application are in \`screenshots/\`.

Full lab report with all seven labs, command evidence and screenshots:
$PDF_URL
EOF

  git -C "$D" remote remove origin 2>/dev/null || true
  git -C "$D" add -A
  git -C "$D" commit -q -m "feat: complete lab with verified build and tests" || true
  gh repo create "Houssemamor/$TARGET" --public --source="$D" --remote=origin --push || {
    echo "  publish failed; retry with: git -C $D push -u origin HEAD"
  }
}

publish Flutter_TP1 Houssemamor/Flutter_TP1 Flutter_TP1
publish Flutter_TP2 Houssemamor/Flutter_TP2 Flutter_TP2
publish Flutter_TP3 Houssemamor/Flutter_TP3 Flutter_TP3
publish FLutter_TP3_RestApi Houssemamor/FLutter_TP3_RestApi Flutter_TP3_RestApi
publish Flutter_TP4 Houssemamor/Flutter_TP4 Flutter_TP4
publish Flutter_TP5 Houssemamor/Flutter_TP5 Flutter_TP5
publish Flutter_Lab4 Houssemamor/Flutter_Lab4 Flutter_Lab4
