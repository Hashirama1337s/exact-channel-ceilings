# RESULT-ISUB1: certified order-k ceiling for the Ising channel (BAR-ISUB1, ledger 7b6345e628)

Build seat, 2026-11-22. Instruments pinned BEFORE any result file (`lab.py pin 7b6345e628`, record printed by lab.py
2026-11-23T01:41:14+00:00 UTC); sha256 in `SEALS-ISUB1.txt`:
- cert_ising_ub.py 16f6e6cb317f20e4046dcc656e574568a4866da00738f241e1f19a25b745065a
- verify_ising.py 4aed429134808cd37685fa4fb75a3fd1c0f44f986907e104794079146707c3b7
- BAR-ISUB1.md (read-only, not edited) 02bbb1cbcacdda8931b625b8f6ad99141b014a1d69ceb87e37a5b0e84ab4e551

## Verdict (as sealed): PENDING K5, and K2 FAILS as literally sealed (see K2). Under the sealed rule "VOID = any control
fails", the literal score is VOID unless the lead rules on K2's wording. P1 holds on both snaps.

## How the certificates are built and checked
- T: solved from the dual directly (CLARABEL, ip_sym form on the Ising de Bruijn chain, complement-symmetric t), not
  read off the primal. Snapped to dyadics T(0|q) = n/2^D, D = 40 and D = 48, complement-symmetric, numerators in
  [1, 2^D - 1]. h: float value iteration (max-mean-cycle) on the exact f_up, snapped to denominator 2^48.
  rho = exact rational max over all 2^(k+2) edges of f_up(w) + h(next) - h(prev).
- verify_ising.py reads only the JSON. -log2 T by arb (192 bit), upper endpoint, rounded up to a multiple of 2^-64;
  P(y|w) exact powers of 1/2 (integer local-operator recursion); every edge checked against the stored rho; any
  violation = REJECT, exit 1. Self-tests every call: (S1') kernel = 1911.02113 coin definition n <= 8; (S2') F1 output
  law uniform on 2^#transitions n <= 8; (S3') recursion = brute-force path enumeration k = 1..6; (S4') certificate f_up by
  recursion = full path enumeration (incl. y_t) for k <= 8 (ran for k = 1, 3).
- Dual solver status at k = 9, 10, 11: "optimal_inaccurate" at tolerances 1e-13 (the certificate does not depend on
  solver accuracy; it only makes rho slightly larger than the true U_k).

## Certified numbers (rho rounded UP; exact rationals in the certificate files)

| k | D | certified rho (15 dp, up) | edges | verifier | source |
|---|---|---|---|---|---|
| 1 | 40 | 0.584962500721485 | 8 | PASS, S4' PASS | logs/verify_k1_3_9_10.log; certs/cert_ising_k1_D40.json |
| 1 | 48 | 0.584962500721190 | 8 | PASS, S4' PASS | same log; certs/cert_ising_k1_D48.json |
| 3 | 40 | 0.547993471940586 | 32 | PASS, S4' PASS | same log; certs/cert_ising_k3_D40.json |
| 3 | 48 | 0.547993471940265 | 32 | PASS, S4' PASS | same log; certs/cert_ising_k3_D48.json |
| 9 | 40 | **0.544971027779940** | 2048 | PASS | same log; certs/cert_ising_k9_D40.json |
| 9 | 48 | **0.544971027779237** | 2048 | PASS | same log; certs/cert_ising_k9_D48.json |
| 10 | 40 | 0.544800754401188 | 4096 | PASS | same log; certs/cert_ising_k10_D40.json |
| 10 | 48 | 0.544800754400920 | 4096 | PASS | same log; certs/cert_ising_k10_D48.json |
| 11 | 40 | **0.544698108296407** | 8192 | PASS | logs/verify_k11.log; certs/cert_ising_k11_D40.json |
| 11 | 48 | **0.544698108296220** | 8192 | PASS | logs/verify_k11.log; certs/cert_ising_k11_D48.json |

Build logs: logs/build_k{k}_D{D}.log (dual float rho, VI bracket, tail check, wall time).

## Controls

- **K1 PASS.** log2(3/2) = 0.58496250072115618145 (arb, 200 bit). rho_1 - log2(3/2) = 3.288e-13 (D = 40),
  3.38e-14 (D = 48): within 1e-9 above, never below (both differences exceed the 1e-15 decimal rounding, so the exact
  rationals are above log2(3/2) too). Source: logs/verify_k1_3_9_10.log.
- **K2 FAIL as literally sealed.** Sealed text: "k = 3 certified rho within 1e-8 above 0.5479935". Certified rho_3 =
  0.547993471940586 (D = 40), 0.547993471940265 (D = 48): these lie 2.806e-8 BELOW 0.5479935, so neither
  "0.5479935 <= rho <= 0.5479935 + 1e-8" nor "|rho - 0.5479935| <= 1e-8" holds. Plain facts for the lead's ruling (not a
  re-scoring): 0.5479935 is the 7-dp rounding of the design seat's Theorem 8 evaluation, printed in DESIGN-ISING.md 2.3
  as 0.5479934719; rho_3 sits 4.06e-11 (D = 40) and 4.03e-11 (D = 48) above that 10-digit value, and rho_3 rounds to
  0.5479935 at 7 dp. The sealed tolerance 1e-8 is finer than the 5e-8 rounding of its own reference constant. Source:
  logs/verify_k1_3_9_10.log.
- **K3 PASS.** Perturbed entry q = 111111111 (q = 511, the context with the largest output mass 0.02467 under the primal
  law design/nu_k9.npy; T(1|q) = 0.685405, interior), T(1|q) x 1.01, row renormalised, its complement entry left
  unchanged (symmetry broken), h recomputed. Verified rho = 0.545540637508103 vs unperturbed 0.544971027779940:
  rise 5.696e-4 > 1e-7. Sources: logs/K3_pick_q.log, logs/K3_build.log, logs/K3_verify.log,
  certs/K3_cert_k9_D40_perturb511.json.
- **K4 PASS.** Copy of the k = 9, D = 40 certificate with rho lowered by exactly 1e-6 (logs/K4_corrupt.py): verifier
  REJECT, 1168 of 2048 edges violate, exit 1. Sources: logs/K4_corrupt.log, logs/K4_verify.log,
  certs/K4_corrupt_k9_D40.json.
- **K5 PENDING-LEAD** (independent second verifier, exact Fractions + mpmath intervals, on certs/cert_ising_k9_D40.json,
  sha256 80557de312952dd7fda3ba155be14b6f8c60768401147e1598d6f018f53b8d01; target rho 0.544971027779940 to 1e-12).

## Predictions (scored as sealed)

- **P1 PASS** (decisive). rho_9 = 0.544971027779940 (D = 40) and 0.544971027779237 (D = 48), both < 0.5451; margin
  1.290e-4. Certified C_Ising <= 0.544971027780 (12 dp, up). Source: logs/verify_k1_3_9_10.log.
- **P2 PASS.** rho_11 = 0.544698108296407 (D = 40), 0.544698108296220 (D = 48), both <= 0.54472; margin 2.189e-5.
  Certified C_Ising <= 0.544698108297 (12 dp, up). Source: logs/verify_k11.log.
- **P3** k = 9: |rho_9 - 0.5449710077| = 2.008e-8 (D = 40), 2.008e-8 (D = 48): within 1e-6, PASS.
- **P3** k = 11: |rho_11 - 0.5446981| = 8.30e-9 (D = 40), 8.30e-9 (D = 48): within 1e-6, PASS. (P3 PASS at both k.)

## POST HOC (not scored)

- K4b: one potential entry h(z), z = 1101010000, raised by 1e-6 with rho unchanged: verifier REJECT (2 of 2048 edges),
  exit 1. Sources: logs/K4b_corrupt_h.py, logs/K4b_corrupt.log, logs/K4b_verify.log.
- k = 10 certified: 0.544800754400920 (D = 48).
- k = 11: certified rho_11 (0.5446981082964) is 6.8e-9 BELOW the design log's primal float 0.5446981151
  (design/ceil_k11_13.log). Because rho_11 is a certified upper bound on U_11, that primal probe overshot U_11 by at least
  6.8e-9 (solver inaccuracy). Its 7-dp rounding 0.5446981, the value sealed in P3, is unaffected. Dual float rho was
  0.544698108504 (logs/build_k11_D40.log); k = 11 build took 137-144 s per snap, peak 2.72 GB.
- Tail identity T(1|1^k) = 2^-rho holds to the 10 digits printed at k = 1, 3, 9, 10, 11 (build logs; e.g. k = 9:
  0.6854051667 both; k = 11: 0.6855348393 both).
- The certified rho_9 sits 7.7e-9 above the design-log primal float 0.5449710201 and 2.0e-8 above the lead's
  0.5449710077; the dual
  solve's own float rho at k = 9 was 0.544971028226 (logs/build_k9_D40.log). The order of these values is consistent with
  the primal probes being slightly low; it does not affect P1.
- K3 shows rho*(T) rising by 5.7e-4 for a 1% change in one entry: the snapping error (2^-40) is far below anything that
  could move P1.

## Loose ends
- K2 wording needs the lead's ruling; until then the sealed verdict is VOID by the letter of the bar.
- K5 not run (lead's seat).
- (S4') path-enumeration cross-check of the certificate's own f_up runs only for k <= 8 (k = 1, 3 here); k = 9-11 rest
  on (S3') at k <= 6 plus the same recursion code.
- h denominator is 2^48 for both T snaps (the bar names snapping denominators for T only).
