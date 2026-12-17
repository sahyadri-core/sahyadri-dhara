# Sahyadri DHARA

**DHARA — Dynamic Homomorphic Algebraic Ring Accumulator**

**Author:** Suraj Datir  
**Organization:** Sahyadri Labs  
**License:** Apache-2.0 (`Copyright (c) 2025-2026 Sahyadri Labs`, `Copyright (c) 2026, Suraj Datir`)  
**Status:** Reproducible `malb/lattice-estimator` Module-SIS evaluation complete; independent third-party audit of full IVC/folding soundness pending.

## Overview

DHARA is Sahyadri's post-quantum, genesis-anchored Incrementally Verifiable Computation (IVC) and lattice-folding engine over the Goldilocks prime field ($q = 2^{64} - 2^{32} + 1$). Commitment binding reduces to **Module-SIS** over a degree-$D = 54$ cyclotomic ring with commitment rank $\kappa = 16$ ($n = \kappa D = 864$) and terminal norm bound $B_{\text{term}} = 2^{14}$.

## NIST Category 5 Module-SIS Audit Summary

Evaluated with official `malb/lattice-estimator` (`bef23e57c6330c20e93a0935a01db859831b0e08`) in SageMath against `Dilithium5_MSIS_WkUnf` (ML-DSA-87):

| Parameter Set | Norm | Core-SVP (`β`) | Rough (`rop`) | Full (`rop`) |
|---|---|---|---|---|
| `Dilithium5_MSIS_WkUnf` *(NIST Cat 5 Ref)* | $L_\infty$ | `909` | $\approx 2^{265.4}$ | — |
| Dhara-Binding ($2 B_{\text{term}}$) | $L_\infty$ | `1609` | $\approx 2^{469.8}$ | $2^{\infty}$ |
| Dhara-Binding ($\sqrt{m} \cdot 2 B_{\text{term}}$) | $L_2$ | `1313` | $\approx 2^{383.4}$ | $\approx 2^{400.1}$ |
| Dhara-Slack ($16 B_{\text{term}}$) | $L_\infty$ | `1150` | $\approx 2^{335.8}$ | $2^{\infty}$ |
| Dhara-Slack ($\sqrt{m} \cdot 16 B_{\text{term}}$) | $L_2$ | `952` | $\approx 2^{278.0}$ | $\approx 2^{298.7}$ |

## Security & Reproduction Artifacts

- `security/CAT5_MODULE_SIS_AUDIT.md` — Full parameter table, estimator comparison, and external audit scope.
- `security/cat5_lattice_estimator_report.txt` — Verbatim SageMath + `malb/lattice-estimator` output.
- `security/verify_dhara_cat5.py` — Standalone reproduction script.

## Build & Test

```bash
cargo test --release
```
