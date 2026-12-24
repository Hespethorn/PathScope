# PathScope 0.1.0-rc1 — CPU measurement environment diagnostic

[Public upstream repository](https://github.com/Hespethorn/PathScope) · MIT

PathScope checks repeatability of synthetic CPU measurements in one Linux/WSL2 session. It is not a profiler, stack collector, benchmark leaderboard, or software anomaly detector. A failed gate is a useful finding, not an application crash.

## Quick start

Binary package: Linux x86-64, glibc >= 2.34, Python 3.8+ and Bash. No compiler or root required. WSL2 on a compatible x86-64 Linux distro should work, but this candidate was verified in a Linux cloud environment only; native Windows/macOS executables are not supplied.

Extract the archive in Linux/WSL2, then:

```bash
./pathscope --version
./pathscope --verify
./pathscope --output ./my-first-report
```

If optional hardware counters are unsupported or unstable, choose `--cpu-only` to skip them explicitly. The measurement protocol still runs and the report records counter unavailability.

For the portable source archive, build locally using GCC supporting C++17:

```bash
bash build.sh
./pathscope --cpu-only
```

Source package verification covers the distributed source and scripts, not a new locally compiled executable. The binary package manifest additionally covers the distributed executable. No accounts, external services, network access or administrator privileges are required at runtime. It temporarily consumes CPU, so run in a suitable diagnostic environment rather than on a busy production server. The output directory must not already exist; existing reports are never overwritten.

## What you get

- A frozen protocol: 4 fit blocks and 12 holdout blocks, three repetitions per block, three target kernels bracketed by two sentinels. 240 measurement records in 48 groups.
- Per-kernel raw thread CPU and sentinel-ratio repeatability counts, plus sentinel-pair, CPU affinity and deterministic checksum checks.
- Optional Linux hardware-counter availability. An errno or unavailable counter is NOT a zero measurement. Hardware counts are usable only when errno=0 and time enabled equals time running and is positive.
- Local report directory: metadata.json, runs.jsonl, run.log, audit.log, summary.json on completed runs. Partial logs preserved if execution fails.

The frozen protocol demands all held-out deviations <= 8% of the fit median and all held-out sentinel pairs within their 8% rule, alongside affinity/checksum checks. This is a specific diagnostic threshold, not a universal standard or confidence interval. Raw and ratio gates are separate; ratios do not replace CPU budgets. The current session may fail one or both gates. Do not widen thresholds or rerun until an outcome passes.

Exit status: 0 = completed (or integrity check successful), even if a measurement gate fails; 1 = execution/integrity/audit error; 2 = invalid CLI arguments; with --strict-raw, 3 = completed but raw gate failed.

## 中文说明

这是 Linux/WSL2 下的 CPU 测量环境诊断小工具，**不是完整的性能异常检测器或火焰图工具**。可用来检查固定合成负载的重复测量是否符合公开的准入协议。默认保留原始 JSONL、摘要 JSON 和运行日志，不要求 root、不联网、不修改系统配置。

二进制包解压后直接运行 `./pathscope --output ./my-first-report`；无需编译，但需要 Python 3 和 Bash。源码包先执行 `bash build.sh`。如硬件性能计数器不可用，可以选择 `--cpu-only`；它不是数据修正。测量未通过并不意味着工具故障，也不能证明真实业务存在性能缺陷。

## Scope and provenance

Only already-public PathScope code and protocol are used. The exact original snapshot is included under upstream/; verify it independently with `(cd upstream && sha256sum -c SHA256SUMS.txt)`. The release adds a CLI, output handling, packaging and an explicit PMU skip switch (ENOTSUP). The synthetic kernels, frozen plan, run script and audit calculations are unchanged. Historical container and WSL report counts are documented in upstream/README.md; no private traces or patent material are included. This is an unpublished release candidate.
