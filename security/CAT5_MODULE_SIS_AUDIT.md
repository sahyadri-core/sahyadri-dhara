# Sahyadri Dhara — NIST Category 5 Module-SIS Security Assessment

**Entity:** Sahyadri Labs
**Scope:** Lattice commitment binding & folding extraction hardness (`crypto/dhara`)
**Tooling:** Official `malb/lattice-estimator` (`bef23e57c6330c20e93a0935a01db859831b0e08`) in SageMath
**Status:** Reproducible lattice-estimator evaluation complete; independent third-party audit of full IVC/folding soundness pending.

## 1. Executive Overview

Sahyadri Dhara is a post-quantum, genesis-anchored IVC and lattice-folding engine over the Goldilocks prime field. Commitment binding reduces to **Module-SIS** over a degree-$D = 54$ cyclotomic ring. Evaluated via `malb/lattice-estimator` against NIST's Category 5 reference (`Dilithium5_MSIS_WkUnf` / ML-DSA-87), Dhara exceeds the Category 5 Core-SVP threshold both under strict binding ($2 B_{\text{term}}$) and under a conservative $16\times$ folding extraction slack.

## 2. Production Parameters Evaluated

| Parameter | Production Value | Source |
|---|---|---|
| Modulus (`q`) | $2^{64} - 2^{32} + 1 = 18446744069414584321$ | `src/field.rs` |
| Cyclotomic Ring Degree (`D`) | `54` | `src/ring.rs` |
| Commitment Rank (`kappa`) | `16` | `DEFAULT_KAPPA` (`src/params.rs`) |
| SIS Dimension (`n = kappa * D`) | `864` | Derived |
| Terminal Norm Bound (`B_term`) | `16,384` ($2^{14}$) | `TERMINAL_NORM_BOUND` (`src/terminal.rs`) |
| Conservative Witness Length (`m`) | `65,536` ($2^{16}$) | Audit upper bound |

## 3. Official `malb/lattice-estimator` Results

Raw output is preserved verbatim in `security/cat5_lattice_estimator_report.txt`.

| Parameter Set | Norm | Bound | Core-SVP (`β`) | Rough (`rop`) | Full (`rop`) | vs. NIST Cat 5 |
|---|---|---|---|---|---|---|
| **`Dilithium5_MSIS_WkUnf`** *(Cat 5 Ref)* | $L_\infty$ | `769,537` | `909` | $\approx 2^{265.4}$ | — | Baseline |
| **Dhara-Binding ($2 B_{\text{term}}$)** | $L_\infty$ | `32,768` | `1609` | $\approx 2^{469.8}$ | $2^{\infty}$ | Exceeds (+204 bits) |
| **Dhara-Binding ($\sqrt{m}\cdot 2 B_{\text{term}}$)** | $L_2$ | `8,388,608` | `1313` | $\approx 2^{383.4}$ | $\approx 2^{400.1}$ | Exceeds (+118 bits) |
| **Dhara-Slack ($16 B_{\text{term}}$)** | $L_\infty$ | `262,144` | `1150` | $\approx 2^{335.8}$ | $2^{\infty}$ | Exceeds (+70 bits) |
| **Dhara-Slack ($\sqrt{m}\cdot 16 B_{\text{term}}$)** | $L_2$ | `67,108,864` | `952` | $\approx 2^{278.0}$ | $\approx 2^{298.7}$ | Exceeds (+12.6 / +33.3 bits) |

## 4. Reproduction

```bash
git clone https://github.com/malb/lattice-estimator.git
cd lattice-estimator && git checkout bef23e57c6330c20e93a0935a01db859831b0e08

docker run --rm \
  -v "$(pwd)":/estimator:ro \
  -v /path/to/sahyadri-dhara/security:/audit:ro \
  sagemath/sagemath:latest sage -python /audit/verify_dhara_cat5.py
```

## 5. External Audit Scope

This report verifies Module-SIS lattice hardness of the commitment parameters. Full proof-system soundness additionally requires independent review of:

1. **CCS Folding & Decomposition:** Extraction slack across recursive folding rounds (`src/fold.rs`, `src/ccs_reduce.rs`, `src/decomp_reduce.rs`, `src/rlc_reduce.rs`).
2. **Sumcheck & Fiat-Shamir:** Challenge-space soundness (`src/sumcheck.rs`) and Poseidon2 transcript binding (`src/transcript.rs`, `src/poseidon2.rs`).
3. **Terminal Norm Enforcement:** Strict `|coeff| <= TERMINAL_NORM_BOUND` (`2^14`) checks in `src/terminal.rs`, `src/epoch_terminal.rs`, and `src/genesis_terminal.rs`.
