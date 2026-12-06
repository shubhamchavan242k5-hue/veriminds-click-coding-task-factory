#!/bin/bash
# Harbor oracle entrypoint. Harbor copies solution/ to /solution and runs this
# script as the "oracle" agent.
set -euo pipefail

PATCH="/solution/reference.patch"
if [ ! -f "$PATCH" ]; then
    PATCH="/solution/solution.patch"
fi

if [ ! -f "$PATCH" ]; then
    echo "ERROR: reference patch missing at /solution/reference.patch" >&2
    exit 1
fi

cd /app

# Verify the patch still applies to the pinned checkout before applying it.
git apply --check --whitespace=nowarn "$PATCH"
git apply --whitespace=nowarn "$PATCH"

echo "Applied reference solution from $PATCH"
