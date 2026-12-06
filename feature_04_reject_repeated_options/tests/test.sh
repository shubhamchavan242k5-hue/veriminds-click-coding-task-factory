#!/bin/bash
set -euo pipefail

if [ -f /solution/reference.patch ]; then
  cp /solution/reference.patch /solution/solution.patch
fi

mkdir -p /logs/verifier
cd /app

if [ -f /tests/test_reject_repeated_options.py ]; then
  cp /tests/test_reject_repeated_options.py /app/tests/test_reject_repeated_options.py
fi

set +e
PYTHONPATH=/app/src python /tests/run_tests.py
status=$?
set -e

if [ -f /app/reward.txt ]; then
  cp /app/reward.txt /logs/verifier/reward.txt
fi
if [ -f /app/reward.json ]; then
  cp /app/reward.json /logs/verifier/reward.json
fi

exit $status
