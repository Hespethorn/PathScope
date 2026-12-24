#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS.txt
out=$(mktemp -d "$PWD/reproduction-XXXXXX")
cp -r src protocol "$out/"
g++ -std=c++17 -O2 -fno-lto "$out/src/probe.cpp" -o "$out/probe"
python3 "$out/src/run.py" "$out" | tee "$out/run.log"
python3 "$out/src/audit.py" "$out/runs.jsonl" | tee "$out/summary.json"
