# RESULT-ISLB1 (BAR-ISLB1, seal 4e8845b468) - scored by the lead

Instruments pinned under 4e8845b468 before the run. A first launch produced no numbers (wrong memcap call form; logs kept in
run_islb1/failed_launch_1/); the run below is the first that executed. Logs: run_islb1/.

| control / prediction | measured | rule | verdict |
|---|---|---|---|
| K1 determinism | N=16 endpoint 0.54426840349315 | equals 0.54426840349315 exactly | PASS |
| K2 nb-independence | N=20, nb=15: 0.54430520384392 (difference 0) | within 1.061e-12 | PASS |
| K3 error model vs exact | selftest t_m3: 10 of 10 lines PASS | all PASS | PASS |
| K4 null | selftest t_m3_pert: 10 of 10 lines FAIL | all FAIL | PASS |
| K5 consistency | 0.54431132726796 < 0.544698108297 | strict | PASS |
| P1 | N=24 CERTIFIED LOWER ENDPOINT 0.54431132726796 (E = 7.227e-13, 709 s, peak 6.21 GB) | >= 0.5443100 | PASS |

**Verdict: HOLD.** Certified computation: L_24(m10a) - E(24) >= 0.54431132726796.
Referee REFEREE-ISLB1.md: Node B, rows, error lemma, driver CORRECT / CORRECT WITH FIXES; the Node B fix is NODE-B-ISING.md
(step 4 re-derived by the lead). With it: C_Ising >= 0.544311327267, proven assuming correctly rounded binary64 + - * /.
Together with ISUB1a: 0.544311327267 <= C_Ising <= 0.544698108297 (width 3.87e-4). No claim outside the lab.
Open: referee's Sec. 3 zero-row wording fix to ERROR-LEMMA-ISING.md (annotation, no number changes).
