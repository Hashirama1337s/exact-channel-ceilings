# BAR-ISUB3: the ceiling curve, k = 2..12 (sealed before the run)

Why: the remaining window [0.544311, 0.544698] is mostly on the ceiling side (floor gains per order are flattening toward
about 0.54434; the ceiling still fell 2.73e-4 from k = 9 to k = 11). One more measured order shows where the ceiling curve
is heading. Method measurement, not digit chasing: stop after this run.

## Run
Pinned cert_ising_ub.py (sha 16f6e6cb...) for k = 2, 4, 5, 6, 7, 8, 10, 12 at D = 40 into ub/curve_b/ (k = 1, 3, 9, 11 exist
in rerun_a/); verify_ising.py and lead_check/k5_verify.py on every new certificate. k = 12 first as a 5-minute probe of
memory; memcap 8 GB.

## Controls (VOID if any fails)
- K1 determinism: k = 11 rebuilt into curve_b/ gives rho equal to rerun_a's 0.544698108296407 at all 15 printed decimals.
- K2: both verifiers ACCEPT every new certificate (0 violating edges; k5 max edge value <= rho).
- K3 null: verify_ising.py REJECTs the k = 12 certificate with one T numerator changed by 1% and rho unchanged.

## Predictions
- P1: the certified rho_k is non-increasing in k over k = 1..12 (each step rho_{k+1} <= rho_k + 1e-12).
- P2: rho_12 <= rho_11 - 1e-5 (the ceiling is still moving at order 12).
If k = 12 does not fit in 8 GB or 30 minutes: P2 INCONCLUSIVE (not VOID); P1 scored on k <= 11.

## Seal fields
formula_ref: <TRAPDOOR>/src/arxiv-1911.02113.txt:499-501, <LAB>/ising/DESIGN-ISING.md:49-55
calibrated_on: 53a5902cc4
depends_on: 53a5902cc4
null_not_symmetry: K3 corrupts one T entry of a certificate (content), not a relabelling
target_form: P1 rho_{k+1} <= rho_k + 1e-12 exactly as rationals; P2 rho_12 <= rho_11 - 1/100000
parameters: k = 2, 4, 5, 6, 7, 8, 10, 11, 12; D = 40
instruments: ising/ub/cert_ising_ub.py (16f6e6cb...), ising/ub/verify_ising.py (4aed4291...), ising/lead_check/k5_verify.py (66ae5186...)
incumbent: rho_11 = 0.544698108296407 (ISUB1a)
ceiling: none - upper-bound curve
toy_model: K1 rebuild of k = 11
runtime: k <= 11 about 5 minutes total; k = 12 about 10-20 minutes (ESTIMATE, nnz about 3e6), under 8 GB

## Verdict
HOLD = P1 and K1-K3 pass and P2 PASS or INCONCLUSIVE. FAILED = P1 or P2 fails with all controls passing. VOID = any control fails.
