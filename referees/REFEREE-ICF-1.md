> Saved by the lead from the hand-back (seat ccb979a1, 2026-11-28). The text below is the seat's report verbatim.

No report file written (seat rule); scripts and outputs are in `<LAB>/seats/referee-1/`. No Write was refused.

# REFEREE-ICF round 1: hostile referee, lane I (Ising closed form), BAR-ICF d038d90400

## In plain words
The lane's main reading stands: "C = -log2 q*" is the ordinary binding-round-trip rule, not a formula for the capacity. Its exact finite-order numbers are right, and my own exact checks turn three of them from "matches to many digits" into computer-assisted exact statements: order 2, order 3, and the order-3 = order-4 tie. Those exact checks are one referee implementation and need a second reader before any "proved" wording. The degree-25 polynomial now comes out of symbolic elimination from the published Theorem 8 system, not only from PSLQ. One test outside the sealed set failed usefully: the order-2 formula does not carry over to Ising(p = 0.3). The sealed HOLD reproduces, but its result file records the wrong runner hash and several "predictions" could not have failed.

## Verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Lemma 1 (loop lemma) | CORRECT WITH FIXES |
| 2 | Lemma 2 / Prop 1 (limit; not a closed form) | CORRECT WITH FIXES |
| 3 | Prop 2-3 (algebraic ceilings, orders 1-3) | CORRECT WITH FIXES (orders 2 and 3 now exact) |
| 4 | Prop 4 / P3 (tie mechanism) | CORRECT (3->4 now exact over the number field; infeasible lifts stay float) |
| 5 | Lean statement match | CORRECT WITH FIXES (Lean not re-run by me) |
| 6 | Sealed HOLD honest | CORRECT WITH FIXES |

## Sources
- Sharov-Roth author copy, OPENED (lab `src/sharov-roth-tit2017-author.txt`, Appendix A, Remark A.1, lines 956-959): "[6, Th. 4] and the proof of [6, Th. 3] establish that the capacity of any indecomposable finite-state channel can be achieved by a family of stationary Markov sources." Lines 936-937: "an Ising channel is indecomposable". This is a secondary quote; Gallager 1968 itself is STANDARD, not opened.
- arXiv:1911.02113 Theorem 8, OPENED in the lab text copy (`TRAPDOOR/src/arxiv-1911.02113.txt:483-496`): "Evaluation of the bound shows that it is equal to approximately 0.5482". The overbars are lost in that copy; I did not re-open the PDF. The transcription in `thm8_check_posthoc.py` is validated by my elimination reproducing the lane's polynomial exactly.
- arXiv abstract page for 1911.02113, OPENED: it mentions the trapdoor 0.584, not the Ising channel.
- One web query for 0.5480 / 0.54799 / 0.5482 found no print of the exact value. This is a SNIPPET-level search, not a gate.
- Tarski-Seidenberg: STANDARD, not opened.

## Evidence and fixes

**1. Lemma 1.** The inequality is immediate. The equality needs only a pair (T, nu) with mmc(T) = F_k(nu); strong duality (F3, still "to referee") is used only to assert such a pair exists for every k. At k = 2 and 3 I exhibit the pair exactly, so there is no F3 reliance there.
- Fix (a): the report's "equality iff the loop is active" is proved in one direction only (mass > 0 implies equality). Tight-with-zero-mass windows exist (0100 at k = 2, 01011 at k = 3). Write "if".
- Fix (b): say that attainment of the minimum over the open cube is assumed for general k.

**2. Lemma 2 / Prop 1.** Compactness and continuity are fine. The proof needs only "every stationary input has information rate <= C", which is weaker than the cited "C = sup over stationary inputs"; say so and cite Gallager Sec. 4.6 through the quote above.
- Fix: the step F_k(P_k) = U_k uses F3 at every k, so Lemma 2 inherits F3's unrefereed status. State it as a dependency.
- "Not a closed form": agreed. Prop 1's hypothesis can be weakened to "the loop is tight", which shows how little the proposition says.

**3. Prop 2-3.**
- Order 2, by hand: cycle 0011 gives 16 b (1-b)^3 (1-a)^3 = a^7. The support law gives Q(010) = c/4 and Q(011) = 3c/4, so b = 1/4 exactly, hence 16 a^7 = 27 (1-a)^3. a_2 = 0.6700308736813872099711027589377271367003, m = 0.19446429691614609433, c = 0.15276785154192695283.
- Order 2, exact (`ref_order2.py`): all 19 simple cycles enumerated with interval arithmetic. The two loops and 0011 are tight; the other 16 have mean - rho <= -0.0281532985809. So U_2 = -log2 a_2 by weak duality alone; the singular-Jacobian caveat is irrelevant.
- Fix: replace "stationarity in b gives b = 1/4 (the maximiser)" with the conditional-law computation.
- Order 3, symbolic (`ref_thm8.py`, 1.4 s): at the optimum g1 = 0.099943159 > 0 and g2 = g3 = g4 = 0, with Lagrange condition det d(g2,g3,g4)/d(b,c,d) = 0. The resultant in a has degree 57 and factors as two linear factors (multiplicities 11 and 21) times a degree-25 factor identical to the lane's. The lane's degree-28 PSLQ polynomial equals (x+1)^3 times it. The c-polynomial matches the lane's T_011 polynomial under x -> 1-x.
- Irreducibility: sympy, python-flint, and mod-p factor patterns (1,24) at p = 7, (7,18) at 31 and (10,15) at 37, which leave only degrees 0 and 25.
- Order 3, exact (`ref_tie.py`, parts A-C): all four table entries lie in K = Q(a_3). So the lane's "not found at degree 28" for T(0 given 001) and T(0 given 010) is a height limit, not a higher degree. Of the 179 simple cycles, 171 are strictly below rho (worst -0.00997635) and 8 are tight by exact monomial identity in K: 0, 1, 0011, 001, 011, 000011, 001111, 00001111. The optimal law is unique (25 equations, rank 20 = 20) and positive. So U_3 = -log2 a_3 exactly, a_3 = 0.68397074684775839121525178342550213273652427, U_3 = 0.547993471940176277982962351853641957691428479.
- The certified rho_3 exceeds U_3 by 4.09272e-13. Theorem 8's own minimum is about 2e-4 below its printed 0.5482.
- Fix: RESULT's "each finite-order ceiling is algebraic" is shown only for k <= 4. Either scope it, or drop the "finitely many solutions" condition with this argument (my sketch, unrefereed): substituting T = tau^(2^(k+1)) and H = 2^(-h) makes {a : some T has mmc(T) <= -log2 a} a semialgebraic set over Q, so its supremum is algebraic.
- Outside the sealed set (POST HOC): on Ising(p = 0.3) at order 2 the same support would give a^179 (3/10)^9 (7/10)^49 = ((79/100)(1-a))^79, root 0.6576991132. That is wrong: cycles 001 and 011 exceed rho by 0.02466, and the true a_2 is 0.6574843502362. The real support adds 0010, 0100, 1011, 1101 (mass 0.006493719 each), and T(0 given 01) = 0.229340236071, not 0.21. Closed forms are support-specific. There is also no tie at p = 0.3: U_4 - U_3 = -1.294e-3.

**4. Tie.**
- Independent float primal (`ref_primal.py`, no certificates): U_4 - U_3 = -5.407e-14; the order-4 maximiser's output has order-3 Markov defect 6.408e-13; U_5 - U_4 = -6.794e-4.
- Exact (`ref_tie.py`, part D): a 6-window law with both 5-window marginals equal to nu* and output order-3 Markov with table T. 56 equations, 32 unknowns, rank A = rank [A|b] = 32 over K. The solution is unique and every mass is positive, minimum 0.0070329925 (the lane's value).
- Teeth (`ref_tie_teeth.py`): T(0 given 010) + 1/1000 gives rank [A|b] = 33, inconsistent.
- Hence U_4 >= F_4(nu') = F_3(nu*) = U_3 >= U_4.
- Not exact-checked by me: the infeasibility of 1->2, 2->3 and 4->5. The first two strict drops now follow from the exact U_1, U_2, U_3.
- Fix: "has no reason to recur" is opinion; label it. Nothing certifies "no tie at k = 5..11" from below.

**5. Lean.** The two theorems match Prop 3's bracket and monotonicity. Exact rational re-check: f(0.6700308736) = -1.54e-9, f(0.6700308737) = +3.53e-10. I did not re-run Lean (no lake on this shell's PATH), so 890a465cc8 is NOT CHECKED.
- Fix: the file proves "at most one root, sign change", not existence; add an intermediate-value statement or say so.
- Fix: the teeth control fails only because a tactic cannot close a false goal. A stronger control proves the negation.

**6. HOLD.**
- The sealed scorer, re-run read-only, reproduces HOLD on every item with P1 PENDING, as the bar's rule allows.
- File hashes match the report table. File times are consistent: bar 20:51:04, stopped log 20:51:20. The stopped partial holds only K1, K2, k3, P2, with the same polynomial and rho_3 as the final file.
- I could not locate the ledger rows, so seal ids are NOT CHECKED.
- Fix (a), provenance bug: `result_icf_main.json` records the sha of `run_icf.py` (85bcc218...), but `run_icf_a1.py` (798edc8e...) produced it. Line 11 of the amended runner hashes the wrong filename.
- Fix (b): P3 was not at risk, because the blind seat's 1e-11 tie was known before the seal (AUDIT A7). N1-down and N2b cannot fail: 1.450e-2 is just -log2(0.99). The bar lists the N1 downward half as new content; relabel all three as controls.
- Fix (c): the report's "order-13 build was not run" is stale. `run_k13/build_k13.log` exists (0 bytes, 21:16).
- The q window is rounded safely: 0.685569587997415 and 0.685718653247856.

## Best honest statement of the find
No closed form for C. Exact: U_1 = log2(3/2); U_2 = -log2 a_2 with 16 a^7 = 27 (1-a)^3; U_3 = U_4 = -log2 a_3, where a_3 is the root near 0.68397 of an irreducible degree-25 integer polynomial. This is the exact value of the published Theorem 8 bound, and order 4 adds nothing. The tail identity is complementary slackness. The closed forms are special to p = 1/2.

## Where-else leads (ungated)
- The weak-duality recipe (enumerate simple cycles, intervals for strict ones, exact monomial identities for tight ones) on trapdoor, DEC and RLL at orders 1-3.
- Ties across the Ising(p) family: for which p, if any besides 1/2, does U_4 = U_3?
- How the order-2 support changes with p (a breakpoint lies between 0.3 and 0.5).

## Blocks release
1. A second reader or blind re-implementation of `ref_tie.py` before "proved" is written for U_2, U_3 or the tie.
2. F3 refereed, for the general-k Lemmas 1-2.
3. The runner-hash fix (6a).
4. The novelty gate, with Theorem 8 cited as the order-3 source.

## Single next strike
A blind exact replication of parts A-D in a different algebra system, then the same recipe on trapdoor order 2.

tricks checked: none needed; the longest run was 5 s. Number-field exactness (T5) is what `ref_tie.py` does.

## Files (sha256), all in `<LAB>/seats/referee-1/`

| File | sha256 |
|---|---|
| refchan.py | 58c1cf257903034c6d2ccc03213cb6cafdce75f062feff24d05977128c7d38b6 |
| ref_primal.py | 29f28e2b7eab243e569987cf943d89c51b88e89d33ec104e2e6958d19b56527c |
| out_primal_p05.txt | 5fe2eafe36edafd62d8c25593fb71623df188abce610201756e3f563e84c5614 |
| out_primal_p03.txt | e9fca7507affb70d70d095fbd287786f7168969127002db18faf43879e6c36f5 |
| ref_order2.py | 0509404ce0232d3e5d8eba412ebe455cee934471ac893e09d3ea5f182a35746c |
| out_order2_p05.txt | ab04a8f3049b56da0be33ce36227cae5285e9205731381debaa274b701fe0e71 |
| out_order2_p03.txt | 33b8e04fc715f6f9ac0624b98204cc859560e54107e49b510685a110309334da |
| ref_thm8.py | 1eda4e1328d190d7213df19deb0f965e4fd57941bfe01b5024acef50e67de815 |
| out_thm8.txt | a2a76e743a91ea9e281003949ff560ef478e273fbe8a7437227991ac4009bd97 |
| out_thm8_polys.json | 30dfdcf5a6676914ff388dab5fa126a11a00ba1bc6fd315a748c5bd9e5981879 |
| ref_tie.py | 33560de0109f279b1d5fb40b8838a2f136ab7ee2271dd2599b062aa039616290 |
| out_tie.txt | 39fe410af43fd86ee364951da6962402c15d1a46f2d278aa6d84124359e77e3b |
| ref_tie_teeth.py | 53d6a1e4e4b8d173e9a1b3161ccd64777ae4f4f5528f84be0ad76edc4430d9da |
| out_tie_teeth.txt | 754ac8bbe70393d81edfddef10bc351e19912fcef4f653501e865b532b131e63 |
| ref_misc.py | 41adb60f877c965f3049dede5a5fc21df80194c6d3e00ecf7e37406f915ce1ab |
| out_misc.txt | fe40823c45fd866405f701e9f3f4cd95e99f25ca50048e31c1866cc18978efee |
| ref_p03_support.py | aa94a974f2cd5149d35f16f36b54f7a1f41b7ac55e88dec483d7ee59ba422642 |
| out_p03_support.txt | 1a32540267bb82f784b0bd117ff5e59b891188e774ed5ae7ca34399a6e0301b1 |
| ref_lean_arith.py | 5baf1fe93d108de594042afaad6171a571a28d6fc4008a8ea6dc60448c319c50 |
| out_lean_arith.txt | 7abb08be34187bea9b74737ee1aa42086dd487d9dedb08742f0534b2e9d5a6e6 |

Lean files read: `<LEAN>/k3lean/IcfA2.lean` ef0279ac1479ac14cfa5962c22afdb7a22b2a23a8bac9b9241a5024aa97a26be; `<LEAN>/k3lean/IcfA2Teeth.lean` c590ec6f673e895789f99a7fd99809389b987d4ff2b153bc8618f44bd556dcb4.

Sources:
- [arXiv:1911.02113 abstract](https://arxiv.org/abs/1911.02113)
- [arXiv:1911.02113 PDF (search hit, not opened)](https://arxiv.org/pdf/1911.02113)
- [arXiv:2401.05102 (search hit, not opened)](https://arxiv.org/pdf/2401.05102)