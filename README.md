# PathScope: environment probe (research artifact)

This is a small Linux/WSL synthetic CPU-measurement diagnostic, not a complete performance-testing framework or validated anomaly detector. It uses deterministic synthetic kernels, bracketing sentinel measurements, thread CPU time and optional Linux hardware counters. It does not collect business data, complete call stacks or flame graphs. No production code is included.

## Requirements and optional reproduction
Linux/WSL, GCC with C++17 support, Python 3, Bash and GNU coreutils. From this directory, `sha256sum -c SHA256SUMS.txt` checks the candidate files without executing a workload. `bash reproduce.sh` would run a fresh synthetic measurement session; this is optional and not part of publication.

The original experimental rule required all held-out measurements to lie within 8% of a frozen fit median and all held-out sentinel pairs to meet their stability rule. In the archived container session the raw and normalized counts were 65/108 and 74/108; in the reported WSL session 101/108 and 99/108. Both sessions failed the original admission rules. The WSL raw receipt was not independently audited. These are descriptive results, not accuracy claims or guaranteed error bounds. Hardware counters were unavailable in both sessions. Sentinel ratios are diagnostic only, not substitutes for CPU budgets.

The implementation is preserved from the synthetic environment probe; it is not a released implementation of the broader PathScope architecture. No patent claim, novelty conclusion, full technical disclosure, raw private evidence or commercial readiness claim is included.
