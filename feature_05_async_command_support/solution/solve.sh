#!/bin/sh
set -eu

cd /app
git apply --check /solution/solution.patch
git apply --whitespace=nowarn /solution/solution.patch