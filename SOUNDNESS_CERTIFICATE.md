# Sahyadri DHARA — Soundness Certificate

**Entity:** Sahyadri Labs
**Scheme:** DHARA (Dynamic Homomorphic Algebraic Ring Accumulator)
**Security Target:** NIST Post-Quantum Category 5, Module-SIS commitment-binding hardness
**Certificate Status:** COMMITMENT-BINDING HARDNESS CERTIFIED — FULL IVC/FOLDING SOUNDNESS PROOF PENDING
**Issued:** 2026-12-18 · **Tooling:** official `malb/lattice-estimator` (`bef23e57c6330c20e93a0935a01db859831b0e08`) in SageMath

## 1. Scope of This Certificate

This certifies **one thing**: that breaking the Ajtai/Module-SIS commitment binding underlying DHARA's accumulator, at production parameters (`q = 2^64-2^32+1`, ring degree `D=54`, commitment rank `kappa=16`, `n=864`, `TERMINAL_NORM_BOUND=2^14`), is at least as hard as the NIST Category 5 reference lattice problem (`Dilithium5_MSIS_WkUnf` / ML-DSA-87).

It does **not** certify that the full CCS-folding IVC protocol's knowledge-soundness reduces to this hardness assumption — that is a separate, still-open proof obligation (Section 4).

## 2. Certified Result

Comparing official-estimator Core-SVP cost (`β`, Rough `rop`) on a like-for-like basis against the Cat 5 reference:

| Parameter Set | Norm | Core-SVP `β` | Rough `rop` | Margin vs. Cat 5 ref (`β=909`, `2^265.4`) |
|---|---|---|---|---|
| Dhara-Binding (`sqrt(m)*2*B_term`) | $L_2$ | 1313 | $2^{383.4}$ | **+118.0 bits** |
| Dhara-Slack (`sqrt(m)*16*B_term`) | $L_2$ | 952 | $2^{278.0}$ | **+12.6 bits** |

The `sqrt(m)*16*B_term` row is the binding one-line claim: it is the worst-case norm growth across the folding scheme's extraction slack (κ=16), and still exceeds the Cat 5 Core-SVP reference by 12.6 bits.

**Known limitation, stated plainly:** the $L_\infty$-norm parameter sets (raw `2*B_term`, `16*B_term` without the `sqrt(m)` scaling) return a non-convergent "Full" cost estimate (`rop ≈ 2^inf`) from the official estimator's non-core-SVP model — only the Rough/Core-SVP figure is available for those rows. This certificate does not use those $L_\infty$ rows as its headline claim; see `security/cat5_lattice_estimator_report.txt` for the raw, unedited output.

Full raw output: `security/cat5_lattice_estimator_report.txt`. Reproduction: `security/verify_dhara_cat5.py` (see `security/CAT5_MODULE_SIS_AUDIT.md` for the Docker/Sage invocation).

## 3. Production Parameters Evaluated

| Parameter | Value | Source |
|---|---|---|
| Modulus `q` | `18446744069414584321` ($2^{64}-2^{32}+1$) | `src/field.rs` |
| Ring degree `D` | 54 | `src/ring.rs` |
| Commitment rank `kappa` | 16 (`DEFAULT_KAPPA`) | `src/params.rs` |
| SIS dimension `n = kappa*D` | 864 | derived |
| Terminal norm bound `B_term` | `16384` ($2^{14}$) | `src/terminal.rs` |

## 4. Explicitly NOT Certified — Open Proof Obligations

1. **Folding/decomposition extraction slack** across recursive rounds (`src/ccs_reduce.rs`, `src/decomp_reduce.rs`, `src/rlc_reduce.rs`) — does the constructed reduction actually carry knowledge-soundness down to the Module-SIS hardness above, round over round?
2. **Sumcheck + Fiat-Shamir challenge-space soundness** (`src/sumcheck.rs`) and Poseidon2 transcript binding (`src/transcript.rs`, `src/poseidon2.rs`).
3. **Terminal norm enforcement correctness** — that `|coeff| <= TERMINAL_NORM_BOUND` is actually enforced in-circuit at every accumulator transition, not just witness-supplied (`src/terminal.rs`, `src/epoch_terminal.rs`, `src/genesis_terminal.rs`).
4. Independent third-party cryptographic review of all of the above.

No claim of "NIST Category 5" for the DHARA *protocol* should be made until items 1-4 are closed. The claim that stands today is narrower and stated in Section 2: commitment-binding hardness alone meets Cat 5.

## 5. Reproduction

```bash
git clone https://github.com/malb/lattice-estimator.git
cd lattice-estimator && git checkout bef23e57c6330c20e93a0935a01db859831b0e08
docker run --rm \
  -v "$(pwd)":/estimator:ro \
  -v /path/to/sahyadri-dhara/security:/audit:ro \
  sagemath/sagemath:latest sage -python /audit/verify_dhara_cat5.py
```
