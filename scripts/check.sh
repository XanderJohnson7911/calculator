#!/bin/bash
set -e
cd ..
source /opt/python-venv/sccm-4910/bin/activate
cd --  "$(dirname -- "$0")"
echo "=== CALCULATOR & BATCH_CALCULATOR QUALITY GATE ==="
python3 -m pytest -v
echo "QUALITY GATE PASSED"
