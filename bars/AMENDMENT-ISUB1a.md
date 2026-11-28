# AMENDMENT-ISUB1a (amends BAR-ISUB1, 7b6345e628, settled VOID)

Why: ISUB1 was VOID only because control K2 compared the certified k = 3 bound with 0.5479935, the lead's 7-digit rounding of
the design seat's Theorem 8 evaluation 0.5479934719 (DESIGN-ISING.md sec. 2.3), with a 1e-8 tolerance finer than that
rounding. DISCLOSED: this corrected K2 is written AFTER seeing ISUB1's numbers (rho_3 = 0.547993471940586). Everything else
is BAR-ISUB1 unchanged.

## Run (fresh, from the pinned instruments, into ising/ub/rerun_a/)
cert_ising_ub.py (sha 16f6e6cb317f20e4046dcc656e574568a4866da00738f241e1f19a25b745065a) for k = 1, 3, 9, 11 at D = 40; then
verify_ising.py (sha 4aed429134808cd37685fa4fb75a3fd1c0f44f986907e104794079146707c3b7) and the lead's independent verifier
lead_check/k5_verify.py on every new certificate.

## Controls (VOID if any fails)
- K1, K3, K4: as sealed in BAR-ISUB1 (K3, K4 results from ISUB1 carried; K1 re-run).
- K2a: 0.5479934709 <= rho_3 <= 0.5479934819 (the 10-digit Theorem 8 evaluation 0.5479934719, minus 1e-9 for its own
  rounding, plus 1e-8 as sealed).
- K5: lead_check/k5_verify.py accepts the k = 9 certificate with max edge value equal to rho to 1e-12, and REJECTs
  certs/K4_corrupt_k9_D40.json.
- K6 (new): the rerun certificates have the same rho as the ISUB1 certificates to 1e-15 (the pipeline is deterministic).

## Predictions: P1, P2, P3 exactly as in BAR-ISUB1.

## Seal fields
formula_ref: <TRAPDOOR>/src/arxiv-1911.02113.txt:499-501, <LAB>/ising/DESIGN-ISING.md:49-55
calibrated_on: 7b6345e628
depends_on: 7b6345e628
null_not_symmetry: as BAR-ISUB1 (K3 breaks the complement symmetry of T; K4 corrupts the certificate)
target_form: P1 rho_9 < 5451/10000 exactly; P2 rho_11 <= 54472/100000 exactly; K2a interval above
parameters: k = 1, 3, 9, 11; D = 40, 48 (48 carried from ISUB1)
instruments: ising/ub/cert_ising_ub.py, ising/ub/verify_ising.py, ising/lead_check/k5_verify.py
incumbent: published upper end 0.5482 (1911.02113 Theorem 8)
ceiling: none - upper-bound certification
toy_model: k = 1 against log2(3/2)
runtime: under 15 minutes

## Verdict
HOLD = P1 and K1, K2a, K3-K6 pass. FAILED = P1 fails with all controls passing. VOID = any control fails.
