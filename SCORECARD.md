# Scorecard: exact ceilings for channels with memory

Written from the lab ledger by the lab's scorecard tool (one call per test family, rows joined in sealing order); nothing here is typed by hand.

| Test | Verdict | Measured | Sealed |
|---|---|---|---|
| ISUB1: certified Ising order-k ceiling below published lower end 0.5451?<br>↳ amended: rerun with corrected K2 + lead K5 `53a5902cc4` | 🟠 VOID | K2 failed as sealed: certified rho_3 0.547993471940586 is 2.8e-8 below the seale | 2026-11-23 `7b6345e628` |
| ISING-LB1: bar-islb1.md | 🟢 HOLD | N=24 certified endpoint 0.54431132726796 >= 0.5443100; K1-K5 pass | 2026-11-23 `4e8845b468` |
| ISING-UB3: bar-isub3.md | 🟢 HOLD | rho_12 = 0.544624982255 certified; curve non-increasing k=1..12; K1-K3 pass | 2026-11-23 `8d3989be4a` |
| ICF: bar-icf.md, verdict_icf.py<br>↳ amended: bar-icf-amend1.md `b7bc75fd03`<br>⚠ disclosed slip: first main run stopped after 16 min in a descriptive PSLQ; runner amended (b7bc75fd03) after the lea | 🟢 HOLD<br>🟢 K1 🟢 K2 🟢 K3 🟢 K5 🟢 K6 🟢 P2 🟢 P3 🟢 P3b 🟢 P4 🟢 N1 🟢 N2 🟢 N2b 🟢 N3 | order-3 optimum to 420 digits (full KKT check): a_3 = 2^-U_3 = 0.683970746847758 | 2026-11-28 `d038d90400` |
| CHAN-X: bar-x.md, verdict_x.py<br>⚠ disclosed slip: lead: (1) the singular-KKT fallback was only exercised on the toy, not on a hidden-state cell; (2) f | 🟠 VOID<br>🟢 K1 🟢 K2 🟢 K3 🟢 K4 🟢 K5 🟢 K6 🟢 K7 🔴 K8 🔴 K9 🔴 P1 🔴 P2 🔴 P3 🔴 P4 🔴 P5 🔴 N1 🟢 N2 🔴 N3 🔴 N4 | VOID as sealed: controls K8, K9 failed because the instrument crashed on trapdoo | 2026-11-28 `6f42977e2e` |
| CHAN-X2: bar-x2.md, verdict_x2.py<br>⚠ disclosed slip: lead: nulls N3/N4 were tied to the same uncertified cell as P1, so one reach failure took them down; | 🔴 FAILED<br>🟢 C1 🟢 C2 🟢 C3 🟢 C4 🔴 P1 🔴 P2 🔴 P3 🔴 N3 🔴 N4 | Controls C1-C4 pass (Ising degree 25 and trapdoor degree 13 reproduced through x | 2026-11-28 `7b2ee0a667` |
| X3: bar-x3.md, verdict_x3.py<br>⚠ disclosed slip: lead bar error: L1x (and the instrument/replay P4 check) required every primal mass > 0, but Proposi | 🔴 FAILED<br>🟢 C0 🟢 C1 🟢 C2 🟢 C3 🟢 C4 🟢 C5 🟢 C6 🟢 R1 🟢 R2 🟢 R3 🟢 R4 🟢 R4b 🟢 N1 🟢 N1null 🟢 N1x 🟢 L1 🟢 L1null 🔴 L1x | Not HOLD as sealed: L1x FAIL. Controls C0-C6 PASS (Ising-1/2, trapdoor-2 EXACT + | 2026-11-28 `3b1161c2a9` |
| CHAN-D: bar-d.md, verdict_d.py<br>⚠ disclosed slip: lead bar error: NULL-A's per-cell witness (fewer unknowns) showed that the system changes, not that  | 🔴 FAILED<br>🟢 C0 🟢 C1 🟢 C2 🟢 C3 🟢 C4 🟢 C5 🟢 C6 🟢 C7 🟢 P1 🟢 P1impl 🟢 P1x 🟢 P3 🟢 P2a 🔴 P2b 🔴 P1full 🔴 NA 🟢 NB | Not HOLD as sealed: null item NA FAIL (NULL-A not refuted on 3 of 15 cells: DEC  | 2026-11-28 `8fa58e0cf4` |
| CHAN-D2: bar-d2.md, verdict_d2.py, tight_rllbsc_1-5_k2.json, tight_ising_k5.json<br>↳ amended: bar-d2-amend1.md `944607f831`<br>⚠ disclosed slip: lead bar error: digit tiers 3000/6000 were too low for a degree-80 field (coefficient heights about  | 🟢 HOLD<br>🟠 A_as_sealed 🟢 A_amend1 🟢 A_null 🟠 B | Target A (RLL-BSC(1/5) order 2): count N = 80 from the float tight set, fixed un | 2026-11-28 `41ee063577` |

4 HOLD · 3 FAILED · 2 VOID. Every row was sealed (hashed) before its run; FAILED and VOID rows are results, not deletions.

Note on CHAN-D2 (added by hand, version 1.1): its HOLD is a HOLD (amended). As sealed, target A was INCONCLUSIVE (the builder's digit cap); it held under amendment 1, which was sealed before its run, after the degree-80 polynomial had been seen in an unsealed computation. Target B (Ising order 5) is INCONCLUSIVE.
