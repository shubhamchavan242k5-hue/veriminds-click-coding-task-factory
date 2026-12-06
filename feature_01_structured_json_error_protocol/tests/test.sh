#!/bin/bash
# Harbor verifier entrypoint. Harbor executes this from the task working
# directory after the agent finishes and uploads tests/ to /tests/.
#
# The reward must always be written, even on an unexpected failure.
set -u

mkdir -p /logs/verifier

# Copy new feature tests into the pinned source checkout so pytest node IDs in
# /app/tests/... resolve against the agent-modified code.
if [ -f /tests/test_json_error_protocol.py ]; then
    cp /tests/test_json_error_protocol.py /app/tests/test_json_error_protocol.py
fi

if command -v python >/dev/null 2>&1; then
    PYTHON=python
else
    PYTHON=python3
fi

"$PYTHON" /tests/run_tests.py || true

if [ ! -f /logs/verifier/reward.txt ]; then
    echo "Verifier did not write a reward; recording 0.0." >&2
    echo "0.0" > /logs/verifier/reward.txt
fi

exit 0
