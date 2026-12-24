#!/usr/bin/env python3
"""Offline CLI for the public E03-R3 environment probe."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
VERSION = "0.1.0-rc1"

def verify():
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ", 1)
        target = ROOT / name
        if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest() != expected:
            raise RuntimeError(f"Integrity check failed: {name}")
    print("Package integrity: PASS")

def main():
    p = argparse.ArgumentParser(description="PathScope: offline synthetic CPU-measurement environment diagnostic")
    p.add_argument("--version", action="version", version=f"PathScope {VERSION}")
    p.add_argument("--verify", action="store_true", help="verify the package without executing a workload")
    p.add_argument("--output", type=Path, help="new report directory; must not already exist")
    p.add_argument("--cpu-only", action="store_true", help="skip optional hardware performance counters")
    p.add_argument("--strict-raw", action="store_true", help="exit 3 if the raw CPU admission gate fails")
    args = p.parse_args()
    try:
        verify()
        if args.verify:
            return 0
        if sys.platform != "linux":
            raise RuntimeError("Linux or WSL2 is required.")
        if not (ROOT / "probe").is_file():
            raise RuntimeError("No probe binary. In the source archive run bash build.sh first.")
        if args.output is not None:
            dest = args.output.resolve()
            dest.mkdir(parents=False, exist_ok=False)
        else:
            stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            dest = Path(tempfile.mkdtemp(prefix=f"pathscope-{stamp}-", dir=Path.cwd()))
        env = os.environ.copy()
        # Make the explicit CLI choice authoritative.
        env.pop("PATHSCOPE_DISABLE_PMU", None)
        if args.cpu_only:
            env["PATHSCOPE_DISABLE_PMU"] = "1"
        meta = dict(version=VERSION, platform=platform.system(), architecture=platform.machine(),
                    kernel=platform.release(), python=platform.python_version(),
                    cpu_only=args.cpu_only, protocol="E03-R3-environment-v1")
        (dest / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n")
        print(f"Running 240 synthetic measurements. Reports: {dest}", flush=True)
        try:
            with (dest / "run.log").open("x") as log:
                subprocess.run([sys.executable, str(ROOT / "src/run.py"), str(dest)],
                               stdout=log, stderr=subprocess.STDOUT, env=env, check=True)
            with (dest / "audit.log").open("x") as err:
                result = subprocess.run([sys.executable, str(ROOT / "src/audit.py"), str(dest / "runs.jsonl")],
                                        text=True, stdout=subprocess.PIPE, stderr=err, check=True)
            report = json.loads(result.stdout)
            (dest / "summary.json").write_text(result.stdout)
        except (subprocess.CalledProcessError, OSError, ValueError) as exc:
            raise RuntimeError(f"Run or audit did not complete; see report logs in {dest}. "
                               f"If a counter failed, retry in a NEW directory with --cpu-only. {exc}") from exc
        print("Kernel   Raw CPU    Sentinel ratio")
        for name, stats in report["kernels"].items():
            r, n = stats["raw_cpu"], stats["sentinel_ratio"]
            print(f"{name:<7} {r['pass']:>2}/{r['n']}      {n['pass']:>2}/{n['n']}")
        sentinel = report["sentinel"]
        print(f"Sentinel pairs: {sentinel['pass']}/{sentinel['n']}")
        print(f"Raw CPU gate: {'PASS' if report['raw_gate'] else 'FAIL'}")
        print(f"Ratio gate:   {'PASS' if report['ratio_gate'] else 'FAIL'} (diagnostic only)")
        print(f"PMU errno counts: {json.dumps(report['pmu_errno_counts'])}")
        print("Diagnostic complete. Gates describe this session only; FAIL is a valid measured outcome.")
        print(f"Full report: {dest / 'summary.json'}")
        return 3 if args.strict_raw and not report["raw_gate"] else 0
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"PathScope: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
