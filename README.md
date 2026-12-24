# PathScope: environment probe (research artifact)

This is a small Linux/WSL synthetic CPU-measurement diagnostic, not a complete performance-testing framework or validated anomaly detector. It uses deterministic synthetic kernels, bracketing sentinel measurements, thread CPU time and optional Linux hardware counters. It does not collect business data, complete call stacks or flame graphs. No production code is included.

## Requirements and optional reproduction
Linux/WSL, GCC with C++17 support, Python 3, Bash and GNU coreutils. From this directory, `sha256sum -c SHA256SUMS.txt` checks the candidate files without executing a workload. `bash reproduce.sh` would run a fresh synthetic measurement session; this is optional and not part of publication.

The original experimental rule required all held-out measurements to lie within 8% of a frozen fit median and all held-out sentinel pairs to meet their stability rule. In the archived container session the raw and normalized counts were 65/108 and 74/108; in the reported WSL session 101/108 and 99/108. Both sessions failed the original admission rules. The WSL raw receipt was not independently audited. These are descriptive results, not accuracy claims or guaranteed error bounds. Hardware counters were unavailable in both sessions. Sentinel ratios are diagnostic only, not substitutes for CPU budgets.

The implementation is preserved from the synthetic environment probe; it is not a released implementation of the broader PathScope architecture. No patent claim, novelty conclusion, full technical disclosure, raw private evidence or commercial readiness claim is included.

## v0.1.0-rc1 — runnable preview / 可运行预发布

The public measurement probe is now packaged as a small offline CLI, still **an environment diagnostic, not a validated anomaly detector**. The diagnostic can run successfully while the environment admission gates fail. The Linux cloud smoke tests completed 240 measurements per run, and an owner-reported WSL2 smoke run also completed. That WSL summary was not independently replayed from its raw trace; neither run establishes general measurement stability.

### Downloads / 下载

- [Linux x86_64 binary archive](https://raw.githubusercontent.com/Hespethorn/PathScope/main/releases/v0.1.0-rc1/pathscope-0.1.0-rc1-linux-x86_64.tar.gz)
- [Source archive](https://raw.githubusercontent.com/Hespethorn/PathScope/main/releases/v0.1.0-rc1/pathscope-0.1.0-rc1-source.tar.gz)
- [SHA-256 checksums](releases/v0.1.0-rc1/SHA256SUMS.txt)
- [Release QA notes](releases/v0.1.0-rc1/RELEASE-QA.md)

The binary requires x86-64 Linux/WSL2, glibc 2.34+, Bash and Python 3.8+. Source build requires GCC with C++17 support. No root, account or network is needed during execution.

```bash
tar -xzf pathscope-0.1.0-rc1-linux-x86_64.tar.gz
cd pathscope-0.1.0-rc1-linux-x86_64
./pathscope --verify
./pathscope --output ./my-first-report
```

If optional hardware counters are unavailable, use `--cpu-only`. Raw and normalized gates are distinct. Exit 0 means the diagnostic completed, not that the measurement environment passed; `--strict-raw` returns 3 for a completed but failed raw gate.

### Build from this repository

```bash
cd tool
./pathscope --verify
bash build.sh
./pathscope --cpu-only
```

[tool/README.md](tool/README.md) documents report files, requirements and the precise scope. The exact original public snapshot is preserved inside `tool/upstream/`. The original root probe, runner, audit and protocol remain unchanged; the preview adds CLI packaging and an explicit hardware-counter skip option.

### Future work / 后续发展

- Improve repeatable measurement environment diagnosis and report usability.
- Improve portable builds and document platform compatibility, including WSL.
- Explore more workload types and measurement checks only when justified by reproducible evidence.
- Keep the diagnostic separate from any future path-level anomaly detection or production system.

No private traces, company code, patent disclosures or other private research are included. MIT licensed. No automated CI workflow is introduced by this update.
