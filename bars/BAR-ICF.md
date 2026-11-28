# BAR-ICF: is the Ising no-feedback capacity "-log2 q*"? (sealed before the main run)

## In plain words

Toll road picture: an order-k ceiling is the cheapest toll table T such that no round trip of the sender costs more
than rho per step. "Send ones forever" is one round trip; its cost is -log2 T(1 given 1^k). Conjecture 4 of
CONJECTURES-2026-11-27 says this trip is always priced exactly at rho, and that in the limit the capacity is -log2 q*,
q* = the chance that a run of ones continues. The user-seat audit (AUDIT-USE-ICF.md) says: that equality is the ordinary
"binding trips cost the same" rule (complementary slackness), true for any such channel, so it is not a formula for the
capacity. What can be exact is each finite order: the binding trips give polynomial equations, so 2^-U_k should be an
algebraic number. This bar tests (1) that claim at order 3 (the order of the best published analytic bound, 1911.02113
Theorem 8), (2) the order-3 = order-4 tie as a yes/no linear problem, (3) the "formula" on channels where it should hold
and where it should break, and (4) one forecast of the order-13 ceiling.

What is NEW content: P1, P2, P3, P3b (as a mechanism test), P4, N1 (downward half), N2, N2b, N3. Implied by proved or
certified facts (instrument controls only): K1, K2, K3, K5, K6.

## Inputs fixed
- Channel: y_t = x_t if x_t = x_{t-1}, else a fair coin (Ising, Berger-Bonomi). Ising(p): on a switch y_t = x_t with
  probability 1-p, x_{t-1} with probability p. Ising + BSC(delta): the output passed through a BSC(delta).
- Start values and tight sets: banked certificates ub/certs/cert_ising_k1_D40.json, ub/curve_b/cert_ising_k2_D40.json,
  ub/certs/cert_ising_k3_D40.json (tight = Bellman residual > -1e-9).
- Banked comparators printed in full: certified rho_3 = 39487091136529367/72057594037927936 = 0.547993471940586 (rounded
  up); certified rho_12 = 0.544624982254611; certified floor 0.544311327267; U_1 = log2(3/2).
- Precision: toys 80 digits; order 3 at 420 digits; PSLQ finds on 360 digits, degrees tried 6, 10, 14, 20, 28, 40,
  coefficients up to 1e12; lift systems at 80 digits. No random seeds anywhere.

## Controls (VOID if any fails)
- K1 toy (positive control): icf_kkt.py at order 1 gives a_1 = 2^-U_1 with |a_1 - 2/3| < 1e-50 and nu > 0.
- K2 toy (positive control): order 2 gives |a_2 - r| < 1e-50 where r is the root in (0,1) of 16 a^7 - 27 (1-a)^3
  (hand-derived from the support {loops, period-4 cycle 0011}), |T(0 given 01) - 1/4| < 1e-50, and the guarded PSLQ
  returns exactly (-27, 81, -81, 27, 0, 0, 0, 16) up to sign from 50 digits.
- K3 instrument: the order-3 solve has Newton residual < 1e-380, every one of the 32 window residuals < 1e-380 (none
  positive beyond rounding), nu >= -1e-380, |T(1 given 111) - 2^-rho_3| < 1e-380, and rho_3 in
  [0.5479934709, 39487091136529367/72057594037927936] (upper edge = the certified bound, an exact rational; lower edge
  1.0e-9 below the float dual value 0.547993471940).
- K5 instrument: icf_small.py on Ising k = 3 gives rho within 1e-7 of the K3 value.
- K6 lift instrument must say NO where certified strict drops exist: lifts 1 -> 2 and 2 -> 3 have float L1 residual > 1e-7.

## Predictions (FAILED if any fails with all controls passing)
- P2 (algebraic order-3 ceiling): the guarded PSLQ finds an integer polynomial for a_3 = 2^-U_3 of degree <= 40 and
  height <= 1e12 that (i) agrees with a_3 to at least 385 digits (found on 360), (ii) is killed by the perturbed-x null
  (root error > 1e-350 when a_3 is multiplied by 1 + 1e-345), (iii) passes the height test
  (degree+1) * log10(height) < 0.8 * 360. FAILED if no such polynomial.
- P3 (the tie is exact): lift 3 -> 4 is feasible: float L1 residual < 1e-9, and the support system re-solved at 80 digits
  has residual < 1e-50 with all entries >= -1e-50. Then U_4 = U_3 to 50 digits. FAILED otherwise.
- P3b (break where it should): if P3 holds, the lifted order-4 point lifted once more (4 -> 5) is INFEASIBLE (float L1
  residual > 1e-7), matching the certified drop rho_5 < rho_4.
- P4 (the loop identity is not special to this channel): on Ising(p = 0.3) at k = 3 the optimal table has
  |T(1 given 111) - 2^-rho| < 1e-6 and |T(0 given 000) - 2^-rho| < 1e-6.

## Content nulls (scored as predictions; each changes the answer)
- N1 perturbed q: at order 3, T(1 given 111) (and its mirror) multiplied by 1.01: T1 - 2^-rho' > 1e-3 and
  rho' - rho_3 > 1e-6 (identity broken, bound worse). Multiplied by 0.99: |T1 - 2^-rho'| < 1e-9 although
  rho' - rho_3 > 1e-3 (identity HOLDS at a worse bound: it is necessary, not sufficient).
- N2 wrong channel through the same formula: Ising + BSC(0.05) at k = 3 has |T(1 given 111) - 2^-rho| > 1e-3 and
  |T(0 given 000) - 2^-rho| > 1e-3. N2b: there the generalised identity holds, |loop reward - rho| < 1e-6 for both loops.
- N3 pattern-breaking table: the Ising graph with the two constant windows removed (runs capped at k+1) has
  |T(1 given 1^k) - 2^-rho| > 1e-4 at k = 3 and k = 4.

## P1 (heavy run, scored separately when the certificate exists; PENDING does not block the verdict)
- P1: the order-13 certified ceiling built by the pinned banked builder (ub/cert_ising_ub.py 13 40, sha 16f6e6cb...)
  into run_k13/cert_ising_k13_D40.json and accepted by ub/verify_ising.py satisfies
  0.544560982255 <= rho_13 <= 0.544586982255 (that is rho_12 minus 6.4e-5 and minus 3.8e-5: step ratio 0.52 to 0.875
  of the last step 7.31e-5; the solver's "optimal_inaccurate" slack of about 2e-8 is 500 times smaller than the margin
  to either edge of the point forecast 0.544574).
  Descriptive: whether it lies in the conjecture note's band [0.544566, 0.544582]; T(1 given 1^13) against 2^-rho_13.

## Descriptive only (reported, not scored)
- The polynomials of the other order-3 table entries; the supports and masses of the optimal window laws; the dimension
  (rank deficit) of the lift system; the q window 2^-0.544624982255 <= q* <= 2^-0.544311327267 (conditional on the
  support hypothesis); any extrapolated value of C (ESTIMATE, never a bound).

## Seal fields
formula_ref: <LAB>/ising/v_closedform/icf_kkt.py:45-68, <LAB>/ising/v_closedform/run_icf.py:39-98, <LAB>/ising/v_closedform/icf_small.py:38-52, <LAB>/ising/DESIGN-ISING.md:44-55
calibrated_on: 8d3989be4a
depends_on: 8d3989be4a, 4e8845b468
null_not_symmetry: N1 changes one table entry by 1% (content; the downward half is predicted to KEEP the identity, the upward half to break it); N2 changes the channel (noisy constant input); N3 deletes the two loop edges from the graph; none is a relabelling or sign flip
target_form: P2 integer polynomial, degree <= 40, height <= 1e12, >= 385 agreeing digits; P3 residual < 1e-50; P1 band [544560982255/10^12, 544586982255/10^12] exact rationals, certified value compared as a rational
parameters: k = 1, 2, 3, 4, 5 (lifts), 13; p = 1/2, 3/10; delta = 0, 1/20; perturbation factors 1.01, 0.99
instruments: icf_kkt.py, icf_small.py, run_icf.py
tolerances: tight-set cut 1e-9 (next residual at order 3 is -6.98e-2: 7 orders of headroom); Newton stop 1e-405 at 420 digits (K3 asks 1e-380); PSLQ find 360 of 420 digits (>= 25 holdout digits asked); float LP feasibility cut 1e-9 against infeasibility cut 1e-7; small-solver cuts 1e-6 against CLARABEL tolerance 1e-12
incumbent: certified window 0.544311327267 <= C <= 0.544624982255 (ISLB1, ISUB3); order-3 bound: ours 39487091136529367/72057594037927936 (certified upper, ISUB3); the 1911.02113 Theorem 8 text gives only a 4-digit approximation
baseline: conjecture note band for rho_13 [0.544566, 0.544582]; trapdoor tail identity (seats/dots-trapdoor.md:49-59)
ceiling: an exact description (algebraic number + proof of the tie) of the order-3 = order-4 ceiling and a proved statement of what "C = -log2 q*" does and does not say; a closed form for C itself is NOT reachable by this bar
toy_model: order 1 (a = 2/3 exactly) and order 2 (16 a^7 = 27 (1-a)^3) through the same icf_kkt.py code path
runtime: main run under 10 minutes, under 8 GB; order-13 build ESTIMATE 35-45 minutes, 5.5-7 GB (not run by this seat)

tricks checked: T5 (exact recognition + holdout + perturbed null) used in P2; the order-13 build is the only run over 10 minutes and uses the pinned banked builder (no registry method replaces a convex solve).

## Verdict
HOLD = K1, K2, K3, K5, K6 pass and P2, P3, P3b, P4, N1, N2, N2b, N3 all pass. FAILED = any prediction or content null
fails with all controls passing (report which). VOID = any control fails. P1 is scored on its own line when the order-13
certificate exists and is reported with the verdict; it never changes HOLD/FAILED/VOID of the items above.
