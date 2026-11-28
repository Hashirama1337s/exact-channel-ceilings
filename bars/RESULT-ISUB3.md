# RESULT-ISUB3 (BAR-ISUB3, seal 8d3989be4a) - scored by the lead

Logs: ub/curve_b/ (build_k*.log, verify.log, k5.log, K3.log). k = 1, 3, 9 from rerun_a/.

| k | certified rho_k (rounded up) | drop from k-1 |
|---|---|---|
| 1 | 0.584962500721485 | |
| 2 | 0.577700521290952 | 7.26e-3 |
| 3 | 0.547993471940586 | 2.97e-2 |
| 4 | 0.547993471940586 | 0 (identical rational to 15 dp; ODDITY) |
| 5 | 0.547314072463097 | 6.79e-4 |
| 6 | 0.546803587472090 | 5.10e-4 |
| 7 | 0.545653282125802 | 1.15e-3 |
| 8 | 0.545269756170205 | 3.84e-4 |
| 9 | 0.544971027779940 | 2.99e-4 |
| 10 | 0.544800754401188 | 1.70e-4 |
| 11 | 0.544698108296407 | 1.03e-4 |
| 12 | 0.544624982254611 | 7.31e-5 |

| control / prediction | measured | verdict |
|---|---|---|
| K1 | k = 11 rebuild 0.544698108296407 = rerun_a at 15 dp | PASS |
| K2 | verify_ising 0 violating edges on all 9 new certs; k5 PASS on all 9 | PASS |
| K3 | corrupted k = 12 cert (T0_num[5] x 1.01): 135 of 16384 edges violate -> REJECT | PASS |
| P1 | non-increasing over k = 1..12 (k = 4 ties k = 3) | PASS |
| P2 | rho_12 = rho_11 - 7.31e-5 <= rho_11 - 1e-5 | PASS |

**Verdict: HOLD.** New certified ceiling: C_Ising <= 0.544624982255 (order 12, 16384 edges, two verifiers).
Window with ISLB1: [0.544311327267, 0.544624982255], width 3.14e-4.
POST HOC (not sealed): the drops shrink by factors 0.57, 0.60, 0.71 from k = 9 to 12 - slower than geometric, so no
reliable extrapolation of the limit; more orders buy less each time. Oddities for waypoints: rho_4 = rho_3 exactly; the
k = 7 drop is larger than the k = 6 drop (odd/even texture).
