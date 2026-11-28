# BAR-X2: trapdoor order 3 exactly, and nulls that can fire (second bar of lane X; sealed before its runs)

## In plain words

Analogy: the first bar (BAR-X, 6f42977e2e) was a measuring bench with one broken clamp: the solver crashed on the
trapdoor channel at order 3, which voided two controls, and two of the "must fail" checks were built so they could not
fire. This bar repairs the bench (new instrument file xexact2.py: when the best input law is not unique, the redundant
masses are frozen; the fake-trip null now adds a whole detour, not one edge) and re-asks the one new-content question
BAR-X never got to measure: what is the trapdoor order-3 ceiling exactly, and does 2^-U generate the whole field of the
toll table there, as it does at order 2 and for the Ising channel?

Method source and novelty wording: as in BAR-X (Thangaraj 1609.00189 for the cycle bound; gate PRIOR-ART-X.md lists
trapdoor orders 2-3 exact forms as OPEN; nothing is claimed new or first here).

NEW content: P1, P2, P3, N3, N4. Controls: C1-C4.

## Inputs fixed
- Instrument xexact2.py (= pinned xexact.py of 6f42977e2e with: gauge-fixed Gauss-Newton; fake-tight null adds the
  outside pairs of largest float residual until a new circulation closes, then drops the unneeded ones; --dig accepts a
  list). Model xmodel.py unchanged. Cells: run_x2.py CONTROL_CELLS then MAIN_CELLS. Tiers 600 and 3000 digits, degree
  cap 64, 15-minute cap per cell. No seeds.
- Comparators printed in full:
  - C1: the degree-25 Ising polynomial (high to low): 36, -192, 1128, -6024, 24848, -82632, 231768, -548312, 1091747,
    -1852408, 2722588, -3488864, 4142058, -4773584, 5067540, -4893656, 4423259, -3624128, 2746112, -2035712, 1328128,
    -702464, 352256, -172544, 57344, -8192.
  - C2: trapdoor order 2 (low to high): -84375, 421875, -843750, 843750, -421875, 84375, 0, 0, 0, 0, 0, 0, 0, 65536,
    i.e. 2^16 a^13 = 3^3 5^5 (1-a)^5 (measured under 6f42977e2e, results/trapdoor_k2.json).
  - C3: toy x^2 + x - 1.
  - C4: float value 0.578638550260 (explore/float_trapdoor_k3.json), tolerance 1e-9; support size 20.

## Controls (VOID if any fails)
- C1 regression: Ising order 3 through xexact2.py: exact certificate, same degree-25 polynomial.
- C2 regression: trapdoor order 2 through xexact2.py: exact certificate, same degree-13 polynomial.
- C3 toy with a non-unique law (rllbec:0, order 2) through the gauge-fixed path: exact certificate, x^2 + x - 1.
- C4 trapdoor order 3: Newton value within 1e-9 of 0.578638550260 and support of 20 pairs.

## Predictions (FAILED if any fails with all controls passing)
- P1: trapdoor order 3 gets a full exact certificate over a field K of degree between 7 and 64 inclusive (the BAR-X
  band, rule 2^k - 1 <= deg K <= n_T 2^(k+1) with n_T = 4; no trapdoor order-3 exact data has been seen).
- P2: there a = 2^-U_3 lies in K and deg a = deg K (Q(a) = K).
- P3: deg K at order 3 is larger than 13 (the order-2 degree).

## Content nulls (scored as predictions)
- N3 fake tight trips: adding outside pairs that close a new circulation makes the identity check (I) FAIL, on Ising
  order 3, trapdoor order 2 and trapdoor order 3.
- N4 tampered table (two entries of one row shifted by +-1/1000 in K): certificate refused by (P) inconsistent or (I)
  false, on trapdoor order 2 and order 3.

## Descriptive only
- Minimal polynomial, masses, exponent M at trapdoor order 3; which part N4 trips. The deep cells of run_x2.py (--deep)
  are NOT part of this bar: a probe on the descriptive trapdoor order-4 cell (degree cap 128, 6000 digits) did not
  finish its lattice reductions in 14 minutes, so the cells beyond degree 64 stay INCONCLUSIVE with this method.

## Disclosed before sealing
- Seen: everything in BAR-X's results (results/*.json, verdict_x.out), including trapdoor order 2 exactly. Trapdoor
  order 3: floats only (value, support 20, tight 20); the xexact.py crash produced no numbers. During the repair
  xexact2.py was run on ising 3, trapdoor 1, 2, the toy, and trapdoor 4 (Newton converged, rank defect 2; recognition
  INCONCLUSIVE at degree 64 and timed out at degree 128). Trapdoor 3 was NOT run through xexact2.py before this seal.

## Seal fields
formula_ref: <LAB>/exact/xexact2.py:11-22, <REPOS>/certified-trapdoor-channel/proofs/PROOF-COLLAPSE.md:112-116
calibrated_on: 6f42977e2e
depends_on: 6f42977e2e, d038d90400, 5b6f5bfa6b
null_not_symmetry: N3 adds round trips whose mean toll is strictly below the tied value (float residuals are negative by at least 1e-2), so a correct identity check must fail; N4 changes two table entries by 1/1000, which changes the tolls of every trip through that row; neither is a relabelling, sign change or overall factor
target_form: integer polynomials compared coefficient by coefficient up to sign; field degree an integer in [7, 64]; C4 |U - 0.578638550260| < 1e-9
parameters: k = 2, 3 (trapdoor has no channel parameter - fixed by definition); Ising p = 1/2 fixed - regression control only; toy eps = 0
instruments: xexact2.py, xmodel.py, run_x2.py, explore/xfloat.py
tolerances: float rank cut 1e-6 relative for the gauge fixing (the non-zero singular values seen are above 1e-3); support and tight cuts 1e-7 as in BAR-X; Newton stop 1e-(digits+20) and KKT residual below 1e-(digits-30)
incumbent: trapdoor order 3 as a float (0.5786385505, TRAPDOOR/DESIGN-SQUEEZE.md:175); orders 1, 2 exact (6f42977e2e)
baseline: 2303.18008 reports about 0.5782 for three-step delayed feedback (a different, smaller object); no exact form published (gate: OPEN)
ceiling: the exact trapdoor order-3 ceiling as an algebraic number with a proved certificate; no capacity statement
toy_model: rllbec:0 order 2 (golden ratio, x^2 + x - 1) through the gauge-fixed branch, the branch trapdoor orders 1, 3, 4 use
runtime: every cell capped at 15 minutes; expected seconds each

tricks checked: T5 (exact recognition + exact replay) is the method; none other fit. No run over 10 minutes is planned.

## Verdict
HOLD = C1-C4 pass and P1, P2, P3, N3, N4 pass. FAILED = a prediction or null fails with all controls passing.
VOID = a control fails.
