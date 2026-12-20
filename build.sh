#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
export SOURCE_DATE_EPOCH=1797724800 FORCE_SOURCE_DATE=1 TZ=UTC
for pass in 1 2; do
 pdflatex -no-shell-escape -interaction=batchmode -halt-on-error -output-directory=build paper3.tex
done
if grep -E 'Overfull|undefined|multiply defined|^!' build/paper3.log; then exit 1; fi
cp build/paper3.pdf .
