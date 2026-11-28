# REFEREE-ISUB1: hostile referee, Ising feedforward ceiling (BAR-ISUB1 7b6345e628 + amendment 53a5902cc4)

Referee seat (strongest tier), 2026-11-22. Scripts and logs: <LAB>/ising/referee/. No lab file edited except this report.
Doctrine read (sections 1-5).

## In plain words

The ceiling holds up. I rebuilt the upper-bound argument from first principles and wrote my own exact checker, sharing no code with the lab's. It accepts both certificates and reproduces the claimed bounds exactly: C <= 0.544698108297 at order 11 and C <= 0.544971027780 at order 9. The Sharov-Roth functional as printed in the conference paper is worse than "suspect": at (mu, zeta) = (3, 3) a rational order-3 input gives a rigorously enclosed value of 0.565480012434, far above the certified ceiling. So the printed Theorem 2.1 is false for mu > 1 unless C2 is wrong. What I could not establish is how 0.5451 itself was obtained. Our best value of the plotted (6,7) functional is 0.5443464, which is below the ceiling.

## C1. The bound itself: CORRECT WITH FIXES

My derivation: 1911.02113 eq. (7) (OPENED, TRAPDOOR/src/arxiv-1911.02113.txt:188, "I(X^n;Y^n) <= max_{x^n} D(P_{Y^n|X^n=x^n} || R_{Y^n})"). Fix s_0 = x_0 and set Q(y^n) = 2^-k prod_{t>k} T(y_t|y_{t-k..t-1}), with T in (0,1). Then:
- D = E[-log2 Q] - H(Y^n|x^n,x_0).
- By F1, H(Y^n|x^n,x_0) = #transitions, because each y_j is x_j or an independent fair coin.
- For t > k, the law of Y_{t-k..t} given x^n depends only on w_t = x_{t-k-1..t}. Hence D <= k + sum_{t=k+1}^n f_T(w_t).
- The edge inequality, with next(w_t) = prev(w_{t+1}), telescopes to D <= (n-k) rho + k + span(h).
- Every x^n is covered, so every input law that does not depend on outputs is covered. That is the feedforward capacity, C = lim (1/n) max I(X^n;Y^n|S_0=s_0) (1911.02113 Thm 1, OPENED :191). Sharov-Roth's sup-liminf definition is covered too.
- Feedback is not covered: inputs that depend on past outputs break the "max over x^n" step. Consistently, the feedback capacity 0.575522 is above rho.
- Limit case: k = 1 gives log2(3/2) (verified).

End-to-end numeric check against the coin definition (selftest.log, part B, n <= 12 at k = 1 and n <= 10 at k = 3): max_x D grows by rho per step and never exceeds the telescoped bound.

Fixes:
1. Cite eq. (7), not "Thm 1". Theorem 1 is Gallager's capacity formula, not the dual bound.
2. Write the boundary constant (k + span h) into the proof text.
3. Say plainly that no Bellman or Q-graph machinery is needed.

## C2. The certificates: CORRECT

Own verifier (ref_verify.py) uses:
- mpmath interval logs (256 bit), upper endpoint, ceiling on the 2^-64 grid;
- exact integer sums over the consistent output windows, divided by 2^#free;
- exact Fractions for h and rho.

Results (verify_k1_3_9.log, verify_k11.log):

| cert (sha256 prefix) | claimed rho | my exact max edge | violations |
|---|---|---|---|
| k9_D40 (80557de3) | 0.544971027779939221 | 0.544971027779939221 | 0 of 2048, PASS |
| k11_D40 (2bbd98e9) | 0.544698108296406636 | 0.544698108296406636 | 0 of 8192, PASS |
| k3 / k1 | 0.547993471940585564 / 0.584962500721484258 | equal | PASS |

Controls:
- Independent of the indexing: ref_selftest.py (A) recomputes the max edge from the coin definition alone and matches to <= 1.1e-16 at k = 3 and k = 9.
- The checker can fail: reading q with oldest = LSB REJECTs, with 10 of 32 edges violating at k = 3 and 1100 of 2048 at k = 9 (verify_flipq.log).

Soundness note: any T and any h give a valid bound, so an index mix-up can only cause a false REJECT, never a false PASS. The only things that must be right are the channel rule, the transition penalty and the direction of rounding. All three are checked above.

Brittleness (not a soundness problem): rho equals the exact max of the edge values with logs rounded up to 2^-64, so slack is zero. A verifier using a coarser log grid would reject. Fix: also state the published bound 0.544698108297 as the claimed rho.

Scoring: K2 failed as sealed, and ISUB1 was recorded VOID. The amendment discloses that it was written after the data. P1 is unaffected and was scored as sealed. Acceptable.

NOT CHECKED: the D48 and k10 certificates, and the lab's own S1'-S4' code (not read, by brief).

## C3. Sharov-Roth Theorem 2.1 as printed: CORRECT WITH FIXES (the explanation must be restated)

Source OPENED: the ISIT 2015 PDF, page 2, Thm 2.1: "cap(p) >= rho(mu,zeta,p) = sup_{M_mu in M_mu, X ~ M_mu} { H(Y_{zeta+1} | Y_2^zeta X_1) - H(p) Prob(X_2 != X_1) }", with "mu, zeta in Z+". Page 1 also fixes "X_0 = 1". Page 2 says the proofs are "omitted due to space limitations".

My recomputation (ref_sr.py; a brute-force path enumeration ref_sr_brute.py agrees to 10 digits):

| input | functional S | own rate: Birch L_N, G_N |
|---|---|---|
| lab th_sr67 (mu 6) | S(6,7) = 0.5443444929; S(6,3) = 0.5473730534 | L_21 = 0.5418129676, G_21 = 0.5418774897 |
| lab th_markov6 | S(6,7) = 0.5439782994; S(6,3) = 0.5466564939 | L_21 = 0.5433501000, G_21 = 0.5433657663 |
| my opt (3,3), rational den 1e6 | S(3,3) in [0.565480012434107] (exact rational + 200-bit interval, sr_exact.log) | L_16 = 0.3055479168, G_16 = 0.3064096804 (sr_eval_opt33.log) |
| control mu = 1, th = 0.3 | S(1,8) = 0.5165036579 <= rate 0.5165036613 | valid, as expected |


Index note: my L_{N+1} equals the design's L_N; for example my L_21 = 0.5433501000 is the design's L_20. My G_20 = 0.5418853554 matches the design.

Readings:
- Printed reading (condition on X_1 only, any zeta): false for mu > 1. At (3,3), S = 0.565480 > C2's 0.544698. The design's mechanism is correct: X_1 is not a Birch state when mu > 1.
- Valid readings: condition on the full Markov state X_{2-mu..1}, which is the standard Birch bound; mu = 1; or zeta -> infinity.
- Under X_0 = 1 with a non-stationary start, the functional of a stationary chain is unchanged, so this does not rescue it.
- At the plotted (6,7), the best I found is 0.5443464097 (non-symmetric, 3 starts; sr_opt_67_full.log). That is below the ceiling. The (6,7) maximiser overshoots its own rate by about 2.5e-3 but does not exceed C.

Cannot be concluded from the conference version alone:
- which configuration or convention produced 0.5451;
- whether the journal theorem differs (journal NOT opened).

Fix: replace the claim "the functional explains 0.5451" with three statements:
(i) the printed Thm 2.1 is false at (3,3), by a rigorous rational example;
(ii) at (6,7) it overshoots the input's rate;
(iii) the origin of 0.5451 is unknown, so obtain the journal text.

PRIOR-ART-ISING.md row 1 ("A valid bound for any fixed input") is wrong for mu > 1 and must be corrected.

## C4. Consistency: CORRECT

Ordering: 0.5 <= 0.5415 (simulated) < 0.5433501 (float floor) < 0.544698108 (ceiling) < 0.575522 (feedback).

| number | label | source and locator |
|---|---|---|
| zero-error capacity 0.5 | OPENED | Sharov-Roth p1: "established the value 0.5 of the zero-error capacity [4, Th. 6]" |
| feedback capacity 0.575522 | OPENED | same page: "found its capacity to be approximately 0.575522" |
| BGU 0.5415 | OPENED | ising/src/arxiv-2506.15836.txt:689-690: "the optimized input distribution achieves MI of 0.5415" |
| order-6 float floor 0.5433501000 | recomputed | my L_21; below the ceiling, gap 1.35e-3 |

arXiv ids: the API returned HTTP 429. Titles were verified on the abs pages instead (OPENED): 1911.02113 "Computable Upper Bounds on the Capacity of Finite-State Channels"; 2506.15836 "Code Rate Optimization via Neural Polar Decoders".

## Release blockers

1. Write the C1 proof, with the boundary constant, into the release text and fix the eq. (7) citation.
2. Restate the C3 explanation as above, and correct PRIOR-ART-ISING.md.
3. Get the Sharov-Roth TIT 2017 text before saying anything public about how 0.5451 arose. The owner can fetch it: DOI 10.1109/TIT.2016.2645560.

Neither the ceiling's validity nor its rigour blocks release.

## Next strike

Open the journal version and re-run ref_sr_exact.py on whatever functional it prints.
