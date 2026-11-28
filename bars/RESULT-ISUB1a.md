# RESULT-ISUB1a (amendment 53a5902cc4 of BAR-ISUB1 7b6345e628) - scored by the lead

Instruments pinned under 53a5902cc4 before this run: cert_ising_ub.py 16f6e6cb..., verify_ising.py 4aed4291...,
lead_check/k5_verify.py 66ae5186.... Fresh rebuild into ub/rerun_a/ (build_k{1,3,9,11}.log, verify.log, k5.log).

| control / prediction | measured | rule | verdict |
|---|---|---|---|
| K1 | rho_1 = 0.584962500721485 (up), log2(3/2) = 0.584962500721156; difference +3.3e-13 | within 1e-9 above, never below | PASS |
| K2a | rho_3 = 0.547993471940586 | 0.5479934709 <= rho_3 <= 0.5479934819 | PASS |
| K3 | carried from ISUB1: perturbed T raises rho_9 by 5.696e-4 (logs/K3_verify.log) | > 1e-7 | PASS |
| K4 | carried from ISUB1: corrupted cert REJECTed by verify_ising.py (1168 of 2048 edges) | REJECT | PASS |
| K5 | lead verifier: k = 9 max edge value equals rho to ~2.6e-20 (PASS); K4 corrupt copy REJECT (rerun_a/k5.log) | to 1e-12; REJECT | PASS |
| K6 | rerun rho equals ISUB1 rho at all 15 printed decimals for k = 1, 3, 9, 11 | 1e-15 | PASS |
| P1 | rho_9 = 0.544971027779940 (up) < 0.5451; verify_ising: 0 of 2048 edges violate | strict | PASS |
| P2 | rho_11 = 0.544698108296407 (up) <= 0.54472; 0 of 8192 edges violate | | PASS |
| P3 | |rho_9 - 0.5449710077| = 2.0e-8; |rho_11 - 0.5446981| = 8.3e-9 | <= 1e-6 | PASS |

**Verdict: HOLD.** Certified: C_Ising <= 0.544698108297 (order-11 dual certificate, every logarithm enclosed and rounded up,
exact rational residual check, two independent verifiers). This is below the lower end 0.5451 quoted in 1911.02113 eq. (19)
for Sharov-Roth (IEEE TIT 2017). Not yet refereed; no claim made outside the lab.
