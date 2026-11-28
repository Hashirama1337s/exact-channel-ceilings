# RESULT-ICF (BAR-ICF seal d038d90400, amendment b7bc75fd03) - scored by the lane lead with the sealed verdict_icf.py

Result file result_icf_main.json (sha256 3779062d...ad995), log run_main.log; runner run_icf_a1.py (amendment: descriptive
PSLQ of the other table entries at degree 28 only). Settled HOLD in the ledger. Lean row 890a465cc8 (PASS).

## In plain words
The conjecture "capacity = -log2 (chance a run of ones continues)" is true but empty as a formula: it is the standard
rule that all binding round trips cost the same, it holds for any channel whose constant input passes cleanly, and it
keeps holding for deliberately worsened tables. So there is no closed form for C in it. What IS exact: each finite-order
ceiling is -log2 of an algebraic number. Order 1: 2/3. Order 2: the root of 16 a^7 = 27 (1-a)^3. Order 3 (the bound of
1911.02113 Theorem 8, printed there as "approximately 0.5482"): the root of a degree-25 integer polynomial, value
0.547993471940176...; and order 4 buys exactly nothing because the order-3 optimal input can be extended by one symbol
so that the older output symbol carries no information.

## Scores

| item | measured | rule | verdict |
|---|---|---|---|
| K1 | abs(a_1 - 2/3) = 3.3e-61 | < 1e-50 | PASS |
| K2 | abs(a_2 - root) = 9.7e-62; b = 1/4 exactly; toy polynomial recovered | < 1e-50 | PASS |
| K3 | order-3 Newton residual 1.4e-421; max of 32 window residuals 2.9e-421; nu >= -2.4e-805; rho_3 = 0.547993471940176277982962351853... <= certified 0.547993471940586 | sealed band | PASS |
| K5 | small solver rho differs by 1.6e-11 | < 1e-7 | PASS |
| K6 | lift 1->2 L1 residual 1.28e-2; 2->3 7.53e-2 | > 1e-7 (must be infeasible) | PASS |
| P2 | integer polynomial for a_3, degree trial 28, height 315902, 418.2 agreeing digits (found on 360), perturbed null error 6.8e-346 | degree <= 40, >= 385 digits, null > 1e-350 | PASS |
| P3 | lift 3->4: L1 residual 0; 80-digit residual 7.8e-84; all 16 support masses >= 0.00703 | < 1e-9, < 1e-50, >= -1e-50 | PASS |
| P3b | lift 4->5 L1 residual 3.04e-3 | > 1e-7 | PASS |
| P4 | Ising(p = 0.3), k = 3: rho 0.5838765202; T(1 given 111) - 2^-rho = -3.1e-13 | abs < 1e-6 | PASS |
| N1 | up 1%: T1 - 2^-rho' = 8.9e-3, rho' - rho_3 = 4.3e-3; down 1%: identity exact (0.0) at rho' - rho_3 = 1.45e-2 | sealed | PASS |
| N2 | Ising + BSC(0.05): T(1 given 111) - 2^-rho = -9.0e-2 | abs > 1e-3 | PASS |
| N2b | same channel: loop reward - rho = 7.5e-13 | abs < 1e-6 | PASS |
| N3 | loops removed: gap -1.64e-1 (k = 3), -1.52e-1 (k = 4) | abs > 1e-4 | PASS |
| P1 | order-13 certificate not built | band [0.544560982255, 0.544586982255] | PENDING |

**Verdict: HOLD** (K1-K6 pass; P2, P3, P3b, P4, N1, N2, N2b, N3 pass). P1 pending by the bar's own rule.

Disclosed: (1) first main run stopped after 16 minutes inside a descriptive PSLQ; amendment sealed before the scored
items other than P2/K3 existed, but after the lead had seen K3 and the P2 partial output (same code path, same numbers).
(2) N2 and N3 thresholds were loose by two to three orders (measured gaps 9e-2 and 1.6e-1). (3) NOTE-ICF-1.md: the k = 3
loop identity is implied by 1911.02113 Theorem 8 (gate), so K3's identity clause and P2 are an exact evaluation of a
published bound, not a new bound. (4) The 0.5451 question is untouched by this bar and stays unsaid publicly.

## Numbers (sealed run)

- Order 3 optimum (420 digits in the result file): rho_3 = U_3 = 0.54799347194017627798296235185364195769...
  a = T(0 given 000) = 2^-U_3 = 0.6839707468477583912152517834255021327365242697340701589519...
  T(0 given 001) = 0.20988177595280624748259303473892026397, T(0 given 010) = 0.87407101530935689928355601192677446814,
  T(0 given 011) = 0.35928746131827829468899679982350459681 (Theorem 8's b, c, d are 0.87407, 1 - 0.35929, 1 - 0.20988).
  Optimal window law (masses on complement classes): 00000 0.101362; 00001, 00011, 00111, 01111 0.054021 each;
  00110, 01100 0.070020 each; 00100, 01001, 01101 0.014171 each; 01011 tight with zero mass.
- P2 polynomial (low to high degree), a_3 is a root:
  -8192, 32768, -25088, -1536, -105984, 104960, 193536, -79104, -164800, -246501, 249849, 32221, 171327, 130270, -315902,
  -91414, -9178, 213423, -107707, 9665, 59483, -76056, 52392, -25032, 9968, -3180, 660, -84, 36.
- Lift 3->4: 24 equations, 22 unknowns, float rank 22: the 6-window law is UNIQUE; it lives on 16 window classes.
  Lifts 1->2 (6 x 6), 2->3 (12 x 8), 4->5 (48 x 44) are infeasible.
- q window (conditional on the support hypothesis; from the certified window): 0.685569587997 <= q* <= 0.685718653248.
  The conjecture note's [0.685535, 0.685719] used the stale k = 11 ceiling.

## POST HOC (not sealed; posthoc_factor.py, sympy factorisation over Z)

- The P2 polynomial factors as (x + 1)^3 times an irreducible degree-25 polynomial, the candidate minimal polynomial of
  a_3 (high to low): 36, -192, 1128, -6024, 24848, -82632, 231768, -548312, 1091747, -1852408, 2722588, -3488864, 4142058,
  -4773584, 5067540, -4893656, 4423259, -3624128, 2746112, -2035712, 1328128, -702464, 352256, -172544, 57344, -8192
  (value at a_3: 8.7e-398).
- T(0 given 011) also has an irreducible degree-25 integer polynomial (leading 1647, constant -102400; in
  posthoc_minpoly.json). T(0 given 001) and T(0 given 010): not found at degree 28 (they may need a higher degree; the
  degree-40 attempt was what stalled the first run).
- Status of "U_3 = -log2(root of the degree-25 polynomial)": VERIFIED NUMERICALLY to 418 digits with a full primal-dual
  optimality check; not derived symbolically from Theorem 8's system (20). "Lean-checked" applies only to the order-2
  root bracket and monotonicity (k3lean/IcfA2.lean, 890a465cc8; teeth control IcfA2Teeth.lean FAILS as required).

## Order-13 forecast (P1): hand-back, not run

Measured dual-solve times of the pinned builder: k = 9, 10, 11, 12: 8.2 s, 27 s, 138 s, 533 s (factors 3.3, 5.1, 3.9);
peaks 2.25, 2.35, 2.72, 3.84 GB. ESTIMATE for k = 13: 35-45 minutes, 5.5-7 GB. Over the 20-minute rule, so not launched.
Builder and verifier are pinned to this seal. Commands (each as its own command, watch-run on the first):

    cd <LAB-SH>/ising && python <MEMCAP> 12 python -u ub/cert_ising_ub.py 13 40 v_closedform/run_k13/cert_ising_k13_D40.json > v_closedform/run_k13/build_k13.log 2>&1
    cd <LAB-SH>/ising && python <MEMCAP> 8 python ub/verify_ising.py v_closedform/run_k13/cert_ising_k13_D40.json > v_closedform/run_k13/verify_k13.log 2>&1
    python <MEMCAP> 4 python <LAB>/ising/v_closedform/verdict_icf.py

The builder prints nothing until the solve ends (one line), so a stall watcher must use the process, not the log.
