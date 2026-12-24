# PathScope v0.1.0-rc1 release candidate — local verification

Source: public Hespethorn/PathScope main. All seven original manifest entries verified. Exact original files copied into upstream/. Only CLI, release packaging and explicit skip-PMU flag (ENOTSUP) added; original run/audit and synthetic workload protocol unchanged. No private code, patent disclosure, private data or new algorithm included.

## Build and usage
- x86-64 Linux ELF, dynamically linked libc, requires glibc >= 2.34 (readelf symbol versions); Linux cloud test with Python 3.12 and GCC 14.2. No real WSL2 execution for this release.
- Source archive built successfully; same compiler output was byte-identical to the supplied probe on this host. Both final tar archives extracted and ran package integrity checks. Source package has no compiled binary.
- --version, --help, --verify, output path collision refusal, source build, binary diagnostic default and CPU-only mode verified.
- No administrator rights or network needed for running the tool.

## Execution vs environment admission
Two full diagnostic runs completed 240 measurements each, with JSONL and JSON output. Both failed the original raw and ratio gates. This is a successfully functioning diagnostic, not a successful performance environment admission or accuracy claim.

| Session | A raw/ratio | C raw/ratio | O raw/ratio | Sentinel pairs | Raw gate | Ratio gate |
|---|---:|---:|---:|---:|---|---|
| Default | 29/27 of 36 | 29/28 of 36 | 21/23 of 36 | 25/36 | FAIL | FAIL |
| CPU-only | 23/25 of 36 | 30/21 of 36 | 24/23 of 36 | 17/36 | FAIL | FAIL |

Default hardware counters returned errno 2 throughout; explicitly skipped counters recorded errno 95 throughout. These are not zero-valued valid counters. Tests are release smoke/functional checks, not a new comparative measurement study. No files in the remote repository changed. Not publicly published.
