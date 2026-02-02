#!/bin/bash
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Usage: check-hreng-onboard-306090.sh <file>" >&2
  exit 1
fi

FILE="$1"

if [ ! -f "$FILE" ]; then
  echo "File not found: $FILE" >&2
  exit 1
fi

"$(dirname "$0")/validate-hreng-onboard-306090.py" "$FILE"
