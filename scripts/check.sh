#!/bin/bash
set -e
cd --  "$(dirname -- "$0")"
cd ..
echo "=== CALCULATOR & BATCH_CALCULATOR QUALITY GATE ==="
python3 -m pytest -v
echo "QUALITY GATE PASSED"
