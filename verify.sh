#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
mkdir -p build
SYMPY_GROUND_TYPES=python python3 -B checks/review.py > build/actual.txt
diff -u checks/expected.txt build/actual.txt
cat build/actual.txt
