> Saved by the lead from the hand-back (seat 8fcac3d0, 2026-11-28). The text below is the seat's report verbatim.

# REFEREE-2 report: lane X (exact low-order channel ceilings), <LAB>/exact

No report file written (seat rule); this message is the full report. Scratch: `<LAB>/seats/referee-2/`. I saw all targets (not a blind seat). tricks checked: none needed, longest run 75 s.

## In plain words
The numbers hold. My own solver (own model builders, own primal solve, own two-sided check; nothing imported from `exact/`) reproduces every certified cell to about 50 digits, including the three POST HOC cells. Theorem A is correct and Proposition B's certificate logic is sound. What is wrong is wording: the "beyond reach" definition is false for at least one cell, the title's scope is wider than the setting, and two unlabelled POST HOC counts slipped into summary sentences. I derived by hand a closed form for DEC(eps) at order 1 outside the lane's set, and it matched at six eps values to 1e-71.

Limits of my check: my sandwich is 70-digit mpmath, not interval arithmetic, so it is independent numerical agreement, not a second proof. I could not rebuild the Lean files (no `lake` on this shell's PATH).

## Verdicts

| # | claim | verdict |
|---|---|---|
| 1 | Theorem A (algebraic, no finiteness hypothesis) | CORRECT WITH FIXES |
| 2 | Proposition B (passed certificate proves U_k = -log2 a) | CORRECT WITH FIXES |
| 3 | Certified table entries | CORRECT |
| 4 | POST HOC cells, dual-basis monkeypatch | CORRECT WITH FIXES (still unsealed) |
| 5 | Field rule as "observed" | CORRECT WITH FIXES |
| 6 | Seal honesty | CORRECT WITH FIXES |
| 7 | Lean statements vs table; teeth | CORRECT (statements); build NOT CHECKED |
| 8 | ref_order2.py docstring sign | CORRECT (audit confirmed) |

## Sources
- Thangaraj arXiv:1609.00189, OPENED (`exact/src/arxiv-1609.00189.txt`).
  - line 526: "In general, for discrete chan nels, an algebraic characterization is possible, while for Gaussian channels, we obtain a small-scale numerical computation".
  - lines 307-309, Thm 3(1): "C1,∞(ǫ) ≤ (1 − ǫ)2 log2(1/β∗) +ǫ(1 − ǫ) log2(2 − β∗) ... β2(1−ǫ) = 1 − β".
  - lines 852-854: "we have not made an attempt to prove the same".
- arXiv:2303.18008, ABSTRACT (fetched summary, not full text): trapdoor capacity "with delayed feedback of two time instances" is log2(3/2).
- One web search for a semialgebraic / Tarski statement of Theorem A: nothing found (SNIPPET level, a floor only).

## Evidence and fixes

**1. Theorem A: CORRECT WITH FIXES.**
- Fact F is plain finite LP strong duality (max over the occupation polytope = min over (rho, h)); it needs no unichain assumption, so the multichain trapdoor model is covered.
- Sign and limit checks pass: 2^-G carries r^(-d), so kappa_v >= 1; eps = 1/4 gives 3^(3/4)/4, and x^4 - 27 is irreducible (degree 4). Erasure constants are handled correctly.
- Not in Thangaraj: his line-526 sentence is an informal remark about his restricted equal-cycle family, with no theorem.
- Fix (a): let N also clear the denominators of the d-exponents. Then kappa_v^N is rational and S is defined over Q, a simpler proof.
- Fix (b), remark (iii): Baker is the wrong tool, because the exponents p and 1-p are Q-dependent with 1. Use p^p(1-p)^(1-p) = (1-p)(p/(1-p))^p (checked numerically, 1.3e-51). Gelfond-Schneider then gives transcendence for EVERY algebraic irrational p in (0,1); drop "in general".
- Fix (c), scope: the title says "finite-state channels" but the setting covers only input-driven channels and the trapdoor collapsed chain. The trapdoor U_k is the value of the collapsed relaxation (policy sees the old state), not the open-loop order-k dual optimum. Say so in the title and the table.

**2. Proposition B: CORRECT WITH FIXES.** I re-derived both directions.
- Upper side: (I) gives exact solvability of the tight system, the ball h encloses a true solution, and (D) holds on all other pairs.
- Lower side: needs only WEAK duality plus Gibbs. Replace "by Fact F" at PROOF-X.md:68 with the one-line summation against mu.
- Hypotheses the code enforces but the statement omits: T is defined on every (q,y) used by ANY pair, and every context has positive mass (xexact2.py:351, :523-528). Add both.
- Rationalised free potentials and free masses are harmless: any h and any stationary mu >= 0 with conditional law T serve.
- Real gap: the JSONs store neither T in K, nor mu, nor the circulation basis. The certificate cannot be replayed from the answer alone (doctrine #49). Fix: dump them and add a standalone checker.

**3. Table: CORRECT.** From `run1_all.out`, lower = upper to the printed digits:

| cell | my gap | distance of my a from the lane's root |
|---|---|---|
| trapdoor k=2, U = 0.58304121735370938573275802635401078047124629053399 | 2.26e-70 | 2.01e-70 |
| DEC(1/2) k=1, U = 0.70183873051440102686049232930795770216025665649154 | 1.81e-71 | 5.57e-72 |
| RLL-BEC(1/4) k=1, cubic in a^16 | 9.06e-72 | 8.03e-73 |
| RLL-BSC(1/4) k=1, quintic in a^8 | -2.26e-72 | 3.73e-71 |
| RLL-BEC(1/2) k=2, degree-88 polynomial | 4.98e-71 | 0.0 |
| Ising k=2 (control) | 3.08e-70 | 7.64e-71 |

- Flint confirms irreducibility of every recorded polynomial (`irr.out`: degrees 13, 40, 48, 88).
- Thm 3(1) equals my order-1 RLL-BEC value at eps = 1/4 and 1/3 (diffs 1.81e-71, 2.72e-71).
- RLL-BSC(1/5) k=1: I checked only that the degree-13 field polynomial is irreducible, not the value.
- Why DEC is 7: at eps = 1/2 the objective is (1/4)·H(D_(t-1), D_t), and exactly 7 pairs of consecutive differences are admissible, with the uniform law stationary. The same count gives 3 for RLL-BEC.
- Labelling fix: the RLL-BEC(1/2) k=2 and RLL-BSC(1/4) k=1 rows have PARTIAL prior art (Thm 3(2), Thm 6) not shown in the table. Thm 3(2) as printed gave me one solution with value 0.427774958915, against U_2 = 0.393451906399692652905434092859. That is above U_1, so the printed system does not reproduce and equality is unresolved.

**4. POST HOC: CORRECT WITH FIXES.**
- The patch is sound: it only changes the untrusted proposal step, returns an element of K, and calls the pinned `xexact2.run` (the JSON carries sha bbc6ae14...). It cannot fake a pass.
- I re-ran `posthoc_run.py trapdoor 3 3000 64`: EXACT, degree 44, 75.1 s.
- My independent solver agrees: trapdoor-3 U = 0.57863855025968848348046685586379830142739399194879, gap 5.34e-70, root distance 1.29e-64 on the degree-44 polynomial (irreducible; leading 189, constant 52428800000). DEC-2 U = 0.68092200540605208801312434657376074499806750665435, root distance 3.55e-72 on the degree-224 polynomial (irreducible). RLL-BSC(1/4)-2: only field irreducibility (48) checked.
- Fix: `posthoc/trapdoor_k3.json` has `a_minpoly_degree: None`. "deg a = 44" follows only because theta is the entry T(0|000) = a. Record that.
- These cells stay unsealed.

**5. Field rule: CORRECT WITH FIXES.**
- C(i) is a one-line fact. The M' values 4, 8, 16, 8, 4 recompute correctly.
- The evidence for "Q(a) = K" is thinner than "six cells": at order 1, K = Q trivially, and Ising-4 repeats Ising-3. Non-trivial sealed cells are Ising-2, Ising-3 and trapdoor-2, plus trapdoor-3 POST HOC.
- No counterexample found, but my search was weak. Perturbed trapdoor (thrown ball leaves w.p. 1/3): U_1 = 0.6451563791630970780507926757122012355508 (support 6/8), U_2 = 0.6443320154044201300265074670271780344994; the loop entry equals a in both; no polynomial of degree <= 12 for a at k=1.

**6. Seals: CORRECT WITH FIXES.**
- Hashes match (71337399407d53a5, 7564dddfbe9a7bfd, a0b8db1b4da6ff08, 05f95472a3b0257d). VOID (K8, K9) and FAILED (P1) follow the bars' own rules.
- Fix 1: "beyond reach = no integer polynomial of degree <= 64 ... for the first table entry" (RESULT-X.md:49) is false. RLL-BEC(1/2) k=3 has `primitive_chain_degrees [59]` in both runs: a degree-59 candidate was found and the later entries failed. The sealed trapdoor-3 run printed the same message with chain [44, 44, 44], and the true degree is 44. So LOG.md:43 "field degree > 64" is wrong and needs a narrow retraction. Only chain [] cells support the degree claim: DEC-3, Ising(1/4)-2, RLL-BSC(1/4)-3, RLL-BSC(1/5)-2.
- Fix 2: trapdoor-4 has no result file except the BAR-X crash; its row rests on a disclosed development run.
- Fix 3: REPORT-LANE-X.md:99 "all seven such cells" and RESULT-X.md:12 "degree 25-48" fold POST HOC cells in without the label.
- Fix 4: status "cert, sealed run" should read "certified; bar VOID".

**7. Lean: statements CORRECT; build NOT CHECKED.** Exact rational re-evaluation (`lean_stmt.out`): all four brackets True, teeth False, constants match the table. The teeth bite only the trapdoor bracket. I did not re-run ledger de6e852c58.

**8. Audit note: CORRECT.** At p = 1/2 the equation gives 16a^7 = 27(1-a)^3 only with 2^(+2h2(p)); the minus sign gives 4096a^7. The coded p = 3/10 polynomial also matches the plus sign.

## Outside the set (POST HOC, referee's own)
DEC(eps), order 1, derived by hand before running (symmetric Lagrange system, b^2 = s·d):

U_1(eps) = (1-eps)·[eps·log2(1+4r+2r^2) - (2eps-1)·log2(1+2r)], with r > 0 solving (1+2r)^(2eps-1) = r·(1+r)^(2eps-1).

| eps | solver U | formula diff | wrong-exponent null diff |
|---|---|---|---|
| 1/2 | 0.7018387305144010268604923293079577021603 | 9.06e-72 | 0.215 |
| 1/3 | 0.9034930400936163131501394425759241448011 | 1.81e-71 | 0.257 |
| 1/4 | 0.9995961388871935941063144304917680957074 | 1.81e-71 | 0.275 |
| 1/5 | 1.055876079329333789795565187827360482644 | 1.81e-71 | 0.284 |
| 2/3 | 0.4858345244729531619891596274708042427326 | 9.06e-72 | 0.16 |
| 9/10 | 0.1543622689284645864326524490666288650824 | 2.26e-72 | 0.151 |

At eps = 1/3 the equation is 2r^4 + r^3 - r - 1 = 0. This is not gated for prior art; no novelty word yet.

## Best honest statement
- **Theorem draft:** A (with fixes a-c), B, C(i).
- **Certified, bar VOID or FAILED:** Ising 1-4, trapdoor 1-2, DEC(1/2)-1, RLL-BEC(1/2) 1-2, RLL-BEC(1/4)-1, RLL-BSC(1/4)-1, RLL-BSC(1/5)-1.
- **Certified POST HOC, unsealed:** trapdoor-3, DEC(1/2)-2, RLL-BSC(1/4)-2.
- **Observed:** Q(a) = K (3 non-trivial sealed cells), M' values, supports, the single plateau.
- **Unknown:** every INCONCLUSIVE cell; RLL-BEC(1/2)-3 has a degree-59 lead.

Where-else leads (UNTESTED):
1. Counting law: at eps = 1/2, order-1 erasure ceilings = (1/4)·log2(number of admissible noiseless 2-blocks). Test on (1,2)-RLL against Thm 4.
2. The DEC(eps) closed form above, and the same Lagrange route for order 2.

## Blocks release
1. Three cells are POST HOC.
2. The false "beyond reach" definition and LOG.md:43.
3. Title and trapdoor scope.
4. Certificates not replayable from stored data.
5. Thm 3(2) and Thm 6 equality unresolved for the RLL rows.
6. Lean build not re-verified by a second seat.

## Single next strike
Seal BAR-X3: instrument = xexact2 plus dual-basis recognition, pinned, dumping T, mu and the circulation basis, with a standalone replay checker. Cells: the three POST HOC cells plus RLL-BEC(1/2)-3 at degree cap 128. New-content prediction: DEC(1/3) order 1 equals the closed form (quartic in r), with the wrong-exponent null.

## Files (sha256, first 16), all in <LAB>/seats/referee-2/
- ref2_core.py b20a785e4d0afa15 (v5; history in patch_note.txt c75d8dc85c52b088)
- ref2_run1.py 0e450189b234723d -> run1_all.out c78b1f6ffbb2ee25, ref2_run1_all.json a7e136f722165916
- ref2_run2.py 39e553c6443079a2 -> run2.out d4170073516bbfca, ref2_run2.json e95ed92463d61094
- ref2_irr.py 1b8d54d238293125 -> irr.out 4777283f39727f11
- ref2_lean_stmt.py 51f203e0bf62f8d4 -> lean_stmt.out 5949b69d0471f4be
- rerun_trapdoor_k3.out 09a19c9bf2e6dc20, rerun_trapdoor_k3.json 3795209a61aa91a0 (lane's posthoc_run.py, my output folder)
- run1_probe.out, run1_probe2.out, run1_probe3.out: SUPERSEDED probes from solver versions v1-v3, whose faults are in patch_note.txt; do not cite.
- lean_chanx.out, lean_teeth.out: only "lake not found".

Web sources: [arXiv 2303.18008](https://arxiv.org/abs/2303.18008), [arXiv 1911.02113](https://arxiv.org/abs/1911.02113), [arXiv 2401.05102](https://arxiv.org/abs/2401.05102)