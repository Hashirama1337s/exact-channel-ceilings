# BAR-X: exact low-order dual ceilings of the lab's certified channels (sealed before the exact runs it scores)

## In plain words

Analogy: a toll table. An order-k test law is a toll table that may look at the last k outputs; U_k is the smallest
worst-case average toll such a table can guarantee, and it is a ceiling on the capacity. At the best table several
round trips cost exactly the same, which gives polynomial equations. This bar asks, for the trapdoor channel, the dicode
erasure channel (DEC), and the no-two-ones erasure and flip channels (RLL-BEC, RLL-BSC): what is 2^-U_k exactly (its
minimal polynomial and degree), which trips are tied, does a = 2^-U_k live in the field of the toll table, and how do
the degrees grow with k. The Ising channel is the calibrated control.

Method source (prior art, gate PRIOR-ART-X.md): bounding the dual by the maximal length-normalised cycle metric is
Thangaraj, arXiv:1609.00189; Markov / Q-graph test laws are 1911.02113 and 2303.18008. Nothing here is claimed new or
first; the gate lists as OPEN: exact minimal polynomials and degrees at orders >= 2, trapdoor orders 2-3, DEC at every
order, plateaus. Contrast: arXiv:2603.17317 (feedback capacity undecidable in general).

What "algebraic" means here (stated carefully). For a channel whose probabilities are all RATIONAL, a_k := 2^-U_k is a
real algebraic number at every order (PROOF-X Theorem A, to be drafted: the noise constants enter as
2^-H = product of p^p, an algebraic number for rational p, and all exponents are rational). So "algebraic: yes" CANNOT
fail and is not a prediction. U_k itself is then the logarithm of an algebraic number. For an erasure channel with
eps = 1/2 the erasure entropy is exactly 1 bit; for eps = 1/4 the constant 2^-h(1/4) = 3^(3/4)/4 is algebraic of
degree 4, so a_k is algebraic over Q but in general of degree larger than the field of the test law. A transcendental
ceiling needs an irrational channel parameter and is outside this bar.

NEW content (scored predictions): P1, P2, P3, P4, P5, N1, N2 (field-degree clause), N3, N4.
Controls (implied by published or already-seen facts; "reproduces"): K1-K9.

## Inputs fixed
- Objects: U_k of xmodel.py (self-tested against the published verifiers): input-driven channels with the tables of
  certified-memory-channels/code/channel_spec.py; trapdoor = collapsed chain of PROOF-COLLAPSE.md. isingp:P is our own
  Ising(p) table.
- Cells (run_x.py MAIN_CELLS, in that order), 15-minute cap each, precision tiers 600 then 3000 digits, degree cap 64.
- No random seeds. Thread count: default (the float solve only supplies a start point; the certificate is exact).
- Comparators printed in full:
  - K2 polynomial (low to high): -27, 81, -81, 27, 0, 0, 0, 16.
  - K3 polynomial (high to low): 36, -192, 1128, -6024, 24848, -82632, 231768, -548312, 1091747, -1852408, 2722588,
    -3488864, 4142058, -4773584, 5067540, -4893656, 4423259, -3624128, 2746112, -2035712, 1328128, -702464, 352256,
    -172544, 57344, -8192.
  - K7 comparator 0.2282856814 (2303.18008 Thm 9 at p = 0.2, gate seat's evaluation), tolerance 1e-9.
  - N1 polynomial: 2^32 * 3^9 * x^29 - 13^13 * (1 - x)^13 (hand-derived, AUDIT-USE-X.md row 4, before any run).
  - N2: beta = root in (0,1) of b^3 = (1-b)^2; U = (9/16) log2(1/beta) + (3/16) log2(2 - beta).

## Controls (VOID if any fails)
- K1 Ising order 1: exact certificate; minimal polynomial of a is 3x - 2.
- K2 Ising order 2: exact certificate; minimal polynomial 16 x^7 + 27 x^3 - 81 x^2 + 81 x - 27.
- K3 Ising order 3: exact certificate; minimal polynomial = the degree-25 polynomial above.
- K4 Ising order 4: exact certificate at order 4 with the SAME irreducible polynomial and the same isolated root
  (|a_4 - a_3| < 1e-50, derivative nonzero on the ball): U_4 = U_3 exactly.
- K5 trapdoor order 1: exact certificate, a = 2/3 (reproduces 1911.02113 Thm 7).
- K6 RLL-BEC(1/2) order 1: exact certificate, minimal polynomial 3 x^4 - 1 (reproduces 1609.00189 Thm 3(1): (1/4) log2 3).
- K7 RLL-BSC(1/5) order 2: Newton value within 1e-9 of 0.2282856814.
- K8 no plateau in the scored cells: U_k - U_(k+1) > 1e-6 for trapdoor k = 1..3, DEC(1/2) k = 1..2, RLL-BEC(1/2)
  k = 1..3, RLL-BSC(1/4) k = 1..3 (already seen in floats; the float gaps are at least 2.3e-4).
- K9 support sizes equal the exploration: trapdoor 8, 8, 20 (of 8, 16, 32 pairs); DEC 8, 16 (all); RLL-BEC 5, 8, 13
  (all); RLL-BSC(1/4) 5, 8, 10 (of 5, 8, 13).

## Predictions (FAILED if any fails with all controls passing)
- P1 (reach): each of the 9 new cells - trapdoor k = 2, 3; DEC(1/2) k = 1, 2; RLL-BEC(1/2) k = 2, 3; RLL-BSC(1/4)
  k = 1, 2, 3 - gets a full exact certificate (T)(P)(I)(D) over a number field of degree <= 64. FAILED if any cell is
  INCONCLUSIVE, times out or is not certified.
- P2 (field rule, deterministic constant input): trapdoor k = 2 and k = 3: a lies in the field K of the test law and
  deg a = deg K, i.e. Q(a) = K (as for Ising orders 2, 3).
- P3 (field rule, noisy constant input): in DEC(1/2) k = 1, 2; RLL-BEC(1/2) k = 2, 3; RLL-BSC(1/4) k = 1, 2, 3 the
  number a is NOT in the field of the test law (only a power a^M is).
- P4 (degree bands for deg K; a WEAK heuristic rule being tested: 2^k - 1 <= deg K <= n_T 2^(k+1) for the coin
  channels, n_T = free table parameters after symmetry, calibrated on Ising 1, 7, 25; hand-set bands for the erasure
  and flip channels): trapdoor k = 2: [3, 16]; trapdoor k = 3: [7, 64]; DEC k = 1: [1, 12]; DEC k = 2: [2, 48];
  RLL-BEC k = 2: [2, 24]; RLL-BEC k = 3: [4, 64]; RLL-BSC(1/4) k = 1: [1, 8]; k = 2: [2, 32]; k = 3: [4, 64]
  (integer degrees, both ends included). FAILED if any certified degree is outside its band or a cell is uncertified.
- P5 (growth): deg K is non-decreasing from order 1 to 2 in all four channels and strictly increasing from order 2 to 3
  for trapdoor, RLL-BEC(1/2), RLL-BSC(1/4).

## Content nulls (scored as predictions; each changes the answer)
- N1 perturbed parameter, sharp form: Ising(p = 1/4) at order 2 gets an exact certificate; T is rational (deg K = 1);
  the minimal polynomial of a divides 2^32 3^9 x^29 - 13^13 (1-x)^13 and is not the K2 polynomial.
- N2 perturbed parameter, erasure: RLL-BEC(1/4) at order 1 gets an exact certificate with deg K = 3 (K = Q at
  eps = 1/2), and U agrees with the 1609.00189 Thm 3(1) value to 1e-40 (the value clause is a control).
- N3 fake tight trip: adding to the tight set the outside pair with the largest float residual that closes a new
  circulation makes the identity check (I) FAIL: trapdoor k = 2, trapdoor k = 3, RLL-BSC(1/4) k = 3.
- N4 tampered table: two entries of one row of T shifted by +-1/1000 in K (row sum kept): the certificate is refused,
  by (P) inconsistent or by (I) false: trapdoor k = 3, DEC(1/2) k = 1.

## Descriptive only (reported, not scored)
- The minimal polynomials, deg a, the exponent M, masses and supports of every cell; RLL-BSC(1/5) (published p = 0.2)
  orders 1, 2; trapdoor order 4; DEC(1/2) order 3 (these may exceed the reach); which part of the certificate N4 trips.

## Disclosed before sealing
- Float values, supports and tight sets of every scored cell were seen (explore/float_*.json; AUDIT-USE-X.md last
  section), so K8, K9 are controls. The exact engine has been run only on ising k = 1..4, its two nulls and the toy
  rllbec:0. In development the first fake-tight null was vacuous (the added pair closed no circulation) and the
  tamper null did not trip (P) on Ising k = 3 (it tripped (I)); both nulls were restated accordingly BEFORE this seal.
- Sweep of CHANNELS and TRAPDOOR for earlier exact work on the targets: none (only float U_k values).

## Seal fields
formula_ref: <LAB>/exact/xexact.py:11-22, <LAB>/exact/xmodel.py:56-127, <REPOS>/certified-memory-channels/code/atlas_verify_ub.py:11-14, <REPOS>/certified-trapdoor-channel/proofs/PROOF-COLLAPSE.md:112-116, <LAB>/atlas/PRIOR-ART-ATLAS.md:42-42
calibrated_on: d038d90400
depends_on: d038d90400, a894857fdc, 5b6f5bfa6b
null_not_symmetry: N1 and N2 change a channel probability (1/2 to 1/4), which changes every exponent of the tie equations; N3 adds a round trip whose toll is strictly below the tied value; N4 changes two table entries by 1/1000; none is a relabelling, a sign change or an overall factor
target_form: integer minimal polynomials compared coefficient by coefficient (up to overall sign); field degrees as integers in closed bands; N2 value clause |U - formula| < 1e-40; K7 |U - 0.2282856814| < 1e-9
parameters: k = 1, 2, 3, 4; coin probability p = 1/2, 1/4 (Ising); eps = 1/2, 1/4 (RLL-BEC); flip p = 1/4, 1/5 (RLL-BSC); eps = 1/2 fixed for DEC - the dyadic point keeps exponents small, DEC order 1 at other eps is left to a later bar
instruments: xexact.py, xmodel.py, run_x.py, explore/xfloat.py
tolerances: support cut 1e-7 on float masses and tight cut 1e-7 on float residuals (smallest float mass in scope about 7e-3; nearest non-tight residual about -3e-2: 4 orders of headroom); Newton stop 1e-(digits+20); LLL finds on digits-100 and must hold on the 60 holdout digits; strictness in (D) is a ball inequality
incumbent: Ising orders 1-4 exact (ICF d038d90400 + REFEREE-ICF-1); elsewhere only float values of U_k and the published closed forms at order 1 (trapdoor, RLL-BEC)
baseline: published implicit forms: 1911.02113 Thm 7 (trapdoor order 1), 1609.00189 Thm 3(1) (RLL-BEC order 1), 2303.18008 Thm 9 (RLL-BSC, equals our order 2 at p = 1/5 in floats)
ceiling: a family table - every low-order ceiling of the four channels as an explicit algebraic number with a proved certificate - plus a rule for fields, degrees and plateaus; this bar cannot prove any capacity
toy_model: noiseless no-two-ones channel rllbec:0 (exact answer: a = 1/golden ratio, x^2 + x - 1, all orders equal) through the same xexact.py path including the singular-KKT branch: certified at k = 1, 2, 3 (dev/toy_rll0_k*.json)
runtime: each cell capped at 15 minutes by the runner; measured Ising cells 0.1-11 s; whole main run expected under 40 minutes, under 8 GB

tricks checked: T5 (exact recognition over a number field + exact replay) is the method used; T7, T10 not needed for the run (T10 Lean is used afterwards for root brackets).

## Verdict
HOLD = K1-K9 pass and P1-P5, N1-N4 pass. FAILED = any prediction or content null fails with all controls passing
(report which; the measured table stands as a result either way). VOID = any control fails.
