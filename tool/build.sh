#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
if [[ -e probe ]]; then
  echo "probe already exists; refusing to overwrite. Use a fresh source archive." >&2
  exit 2
fi
g++ -std=c++17 -O2 -fno-lto src/probe.cpp -o probe
echo "Built probe. Run ./pathscope --help"
