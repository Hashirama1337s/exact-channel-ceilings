# BAR-ISUB1: certified order-k ceiling for the Ising channel (sealed before any certificate code)

Owner's pick 2026-11-22 ("Leak test + Ising"). Design: DESIGN-ISING.md (F1-F3). Channel (Berger-Bonomi Is(0.5)): y_t = x_t if
x_t = x_{t-1}, else a fair coin. Published window quoted in 1911.02113: "0.5451 <= C_Ising <= 0.5482".

## Prediction (PROBE values already seen by the lead: design seat ceil_probe.py and lead_check/lead_ceiling.py agree,
U_9 = 0.5449710077; this bar tests whether a RIGOROUS certificate confirms them)
- P1 (decisive): a certified upper bound C <= U_9cert with U_9cert < 0.5451 (strict, rounding upward).
- P2: certified U_11cert <= 0.54472 (rounding upward).
- P3: certified bounds are within 1e-6 of the float optima (U_9 0.5449710077, U_11 0.5446981 from the design log).

## Certificate (what counts)
For a rational (dyadic) test law T of order k and a rational potential h on the 2^(k+1) de Bruijn states, every edge
(window w of k+2 input bits) satisfies f_T(w) + h(next) - h(prev) <= rho, where f_T(w) = sum over output windows of
P(y|w) * (-log2 T(y_t | y_{t-k..t-1})) - 1[x_t != x_{t-1}], with every -log2 enclosed by ball arithmetic (python-flint arb)
and rounded upward; P(y|w) exact (powers of 1/2). Then C <= rho by the dual bound (1911.02113 Thm 1 / Sec. IV-B reduction)
plus telescoping (boundary terms vanish as n -> infinity). The certificate file stores T, h, rho as exact rationals and the
verifier re-checks every edge from the file alone.

## Controls (all must pass or VOID)
- K1 positive: k = 1 certificate gives rho within 1e-9 above log2(3/2) and never below it (log2(3/2) is a known exact value).
- K2 positive: k = 3 certified rho within 1e-8 above 0.5479935 (1911.02113 Theorem 8 formula as evaluated by the design seat).
- K3 null: multiply one interior T entry by 1.01 (renormalise) at k = 9: the verified rho must rise by more than 1e-7.
- K4 verifier null: hand-corrupt one edge inequality in a copy of the certificate (lower rho by 1e-6): verifier must REJECT.
- K5 independence: a second verifier written separately (lead or referee seat, exact Fractions + mpmath interval) re-checks
  the k = 9 certificate and reproduces rho to 1e-12.

## Seal fields
formula_ref: <TRAPDOOR>/src/arxiv-1911.02113.txt:499-501, <TRAPDOOR>/src/arxiv-1911.02113.txt:1266-1271, <LAB>/ising/DESIGN-ISING.md:49-55
calibrated_on: none - thresholds are the published constants 0.5451 and log2(3/2) plus the design seat's unsealed PROBE values (flagged in the Prediction header)
depends_on: none - no earlier settled bar is used
null_not_symmetry: K3 breaks the complement symmetry of T at one entry and raises the cross-entropy on the windows that use it; K4 corrupts the certificate itself; neither is a symmetry of f_T or of the verifier
target_form: P1: rho_9 rational, compared with 0.5451 = 5451/10000 exactly; P2: rho_11 <= 54472/100000 exactly; P3: |rho_k - U_k float| <= 1e-6
parameters: k = 9, 11 (headline); k = 1, 3 (controls); T snapping denominator = 2^40, 2^48 (two values; report both)
instruments: ising/ub/cert_ising_ub.py, ising/ub/verify_ising.py (to be pinned with lab.py pin before any result file); lead_check/lead_ceiling.py (float reference)
incumbent: published upper end 0.5482 (1911.02113 Theorem 8) and our own float probes
ceiling: none - this bar certifies an upper bound; the floor side is a separate bar
toy_model: k = 1 (exact log2(3/2)) through the same certifier and verifier
runtime: under 30 minutes total; no long run

## Verdict
HOLD = P1 and K1-K5 pass (P2, P3 reported; their failure is recorded, not fatal). FAILED = P1 fails with all controls passing.
VOID = any control fails. Score exactly as sealed; extras labelled POST HOC.
