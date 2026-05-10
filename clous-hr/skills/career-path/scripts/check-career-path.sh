#!/bin/bash
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Usage: check-career-path.sh <file>" >&2
  exit 1
fi

FILE="$1"

if [ ! -f "$FILE" ]; then
  echo "File not found: $FILE" >&2
  exit 1
fi

"$(dirname "$0")/validate-career-path.py" "$FILE"
