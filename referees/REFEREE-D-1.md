> Saved by the lead from the hand-back (seat ec4ed819, 2026-11-28). The text below is the seat's report verbatim.

# REFEREE-D (seat referee-6, round 1): lane D degree rule, CHANNELS/degree

No Write of a report file was attempted (seats are refused). Scratch scripts and outputs are in `<LAB>/seats/referee-6/`. Tricks checked: none needed, longest run was under 3 minutes. This seat saw every target value (not blind).

## In plain words
The lane's core holds up. I re-derived the dicode order-1 optimum by hand and tested the degree rule at two erasure rates the lane never used (3/13 and 5/9); both came back exactly as predicted (degrees 20 and 10). Theorem D1 is right in substance, but its sign argument is hand-waved and the code's sign rule is not the one the proof needs. One sentence in PROOF-D section 4 is false as recorded: the Ising order-4 post hoc file contains no "positive" solution at all, because of a filter bug. The "count = degree" equality on the multi-unknown cells is evidence, not proof, and only about 6 of the 17 cells counted as new content are independent.

## Verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Theorem D1 (a)-(c) | CORRECT WITH FIXES |
| 2 | Symmetric-subspace reduction | CORRECT WITH FIXES (wording) |
| 3 | Modular counting as "R1s = deg K" | CORRECT as evidence; UNSUPPORTED as proof |
| 4 | K = Q(table) = Q(mu) | CORRECT WITH FIXES (conditional) |
| 5 | Theorem D2 (a)-(c) | CORRECT |
| 6 | Irreducibility scan; general proof | CORRECT; general proof open, one route found |
| 7 | BAR-D FAILED / BAR-D2 HOLD via amendment | CORRECT WITH FIXES |
| 8 | R2, P2b, P1full | CORRECT WITH FIXES |
| 9 | Nine "implied" cells | CORRECT WITH FIXES (undercounts what is implied) |
| 10 | Ising-4 halving | Plausible; localised by my run, explanation UNTESTED |

All 12 hashes in the lane report recompute correctly (BAR-D 9671c71671ab, verdict_d.py dfebeaf6ebe9, verdict_d.json f664a16a44eb, BAR-D2 a5f110e86987, verdict_d2.py 56895a28ba42, amend1 8b68721e96a2, 96d9f78ccfd5, 7fe271f0671e, cert 44dd72e88be9, dec_sym d2b70702c52159da, irr_scan_40 530c178a24552117, ChanD.lean 74a1c13e45ca).

### 1. Theorem D1 — CORRECT WITH FIXES
Steps (2)-(5) are sound. Three fixes:
- **Sign (PROOF-D.md:23-25).** "The parity form makes the right side the same positive rational" is not an argument. The correct sign is prod_i sign(f_i(mu))^(E_i), and sign(f_i(mu)) = sign(t_i) is fixed by the model. `sysbuild.py:242-243` instead sums Q(q,y)(lambda) over keys with t1/t2 < 0. The two agree mod 2 only if the sum of e_key over keys with (numerator positive, denominator negative) is an integer, which L does not enforce. Exact fix: `neg[j] = sum_i [t_i < 0] * Erow[i][j]`, and drop `neg` from `Phi`.
- **"Largest lattice" (sysbuild.py:24) is unproved.** L carries the extra condition neg in Z; if neg is half-integral somewhere, L has index 2 and twins come back. Print that index per cell.
- **Missing control.** No BAR-D control checks that the certified optimum solves SYSTEM(P); C4 and C5 cannot see a sign twin. Empirically it is fine: on all 18 post hoc systems one real solution reproduces the ceiling with residual below 1e-60 (`realsol.out`), including Ising 4, the only primary system with negative constants (-1, -1, -1/64, -16, -1/16).

### 2. Symmetric subspace — CORRECT WITH FIXES
Symmetric criticality is right. But "the optimum is symmetric" must read "the table is symmetric; a symmetric optimal law exists". My brute-force maximiser over all second-order Markov inputs reached the same U (difference -4.44e-16) at an asymmetric law at both eps: P(1|00), P(1|11) = 0.525670, 0.241977 against the symmetric 0.6208186, 0.3791814 at eps = 3/13. The maximiser is unique only modulo N.

### 3. Modular counting — evidence, not proof
- Three 29-bit primes agreeing, count_mult = count, two formulations and Singular: strong evidence. A mod-p count can differ from the count over Q in either direction, so it bounds neither side.
- msolve's rational lift: I could not confirm its status. arXiv:2104.03572 (ABSTRACT, opened) says nothing about probabilistic correctness. The lane's "Monte Carlo lift" sentence is unsourced: [SOURCE NEEDED].
- Cheap upgrades: (i) for dicode order 1 the count is exact by hand (see 5); (ii) substituting msolve's parametrisation modulo w exactly proves R1s >= deg w; (iii) the upper side needs a deterministic Groebner basis over Q.
- **False sentence, PROOF-D.md:124-125:** "the real solution with positive table reproduces the certified ceiling ... (posthoc/q_*.json)". `q_ising_k4_sym.json` has `positive_real_solutions: []`. Cause: `field_q.py:56` requires every primitive form positive, but forms are sign-normalised; the optimum there has 2 negative forms. My rerun without the filter gives U = 0.5479934719401762779829624 at that solution. Fix: filter on table entries. The same bug makes "exactly one real solution has every form positive" (target A) the wrong test of uniqueness.

### 4. K = Q(table) vs Q(mu) — conditional
Where w is irreducible of degree deg K, Q(mu) contains K with equal degree, so the table map is injective. That rests on the unverified lift. Not proved in general; Remark (i) states it correctly.

### 5. Theorem D2 — CORRECT (re-derived, two fresh eps)
- By hand, with A = 2x+2y, B = y+z: the y-equation minus the x- and z-equations gives 2xz = y^2; x minus z gives ((x+y)/(y+z))^(-theta) (z/x)^((1-theta)/2) = 2^((1+theta)/2); substitution gives r(1+r)^theta = (1+2r)^theta. Table entries match (b). h' = 1/r - theta/((1+r)(1+2r)) and both limits check. The Lean statement matches the numerator inequality and needs only theta < 1.
- eps = 3/13 (m,n = -7,13) and 5/9 (1,9), POST HOC, own code (`ref_dec.out`): full-space KKT residual 0.0 and 1.34e-51; the wrong-exponent null fails (0.18, 0.0635).
- The lab's general engine at these eps returns exactly my two hand equations (constants 1/2 and 1/8; 1/2 and 1/32). Modular counts 20 and 10.
- Lab builder: EXACT, replay PASS, field degrees 20 and 10. U = 1.02136132134326016531114058756402617690 and 0.63154629247569052321060970154515587101, equal to my closed-form values to every digit printed.
- Empty dual check: fine, all 8 pairs are tied.
- Not checked: the determinant -4(eps-1)^3 in dec_sym.py (my derivation does not need it).
- Bonus: eliminating with 2xz = y^2 shows R1s <= n+|m| exactly, so on this family "R1s = deg K" is proved wherever G is irreducible.

### 6. Irreducibility — CORRECT; general case open
- Own scan: 978/978 for n <= 40 in 0.6 s; extended POST HOC to n <= 80: 3930/3930. Non-coprime control (2,4) is reducible as it must be.
- Referee derivation (check it): with am + bn = 1 and w = r^a s^b, s = (1+2r)/(1+r), one gets r = w^m, s = w^n, Q(w) = Q(r). So G is irreducible iff w^(n+m) + w^n - 2w^m - 1 is (m > 0), or 2w^(n+M) + w^n - w^M - 1 (m = -M). Also 3930/3930.
- Route: this quadrinomial has no root on the unit circle (|1+u| = |1+2u| with |u| = 1 forces cos = -3/2), so no cyclotomic or reciprocal factor. Ljunggren's method then reduces reducibility to a finite comparison with polynomials of coefficient square-sum 7. UNTESTED. Eisenstein and Newton polygon: no obvious route (for m > 0, G is monic with G(0) = -1).
- Sources (SNIPPET only, not opened): Ljunggren 1960 and Mills 1985 (Math. Scand.), Finch-Jakobson 2006 (Integers 6, A16) treat coefficients +-1; the coefficient 2 is not covered there.

### 7. Bars — CORRECT WITH FIXES
- BAR-D FAILED on NA is scored as sealed. Never write it as a HOLD.
- BAR-D2: N = 80 and N' = 84 were fixed under the parent seal (04:11-04:12); amendment 04:21, run output 04:30. Digits cannot steer an integer degree and the exact replay excludes a spurious relation, so the HOLD is honest. Wording: "INCONCLUSIVE as sealed (digit cap); HOLD under amendment 1, sealed before its run, after the lead had seen the degree-80 polynomial post hoc." The scorecard's bare HOLD chip should say "HOLD (amended)".
- **Unsupported sentence, BAR-D2-amend1.md:4-5:** "the builder had found an irreducible degree-80 polynomial for its first table entry at 5900 digits". The result file's log shows only two "no integer polynomial of degree <= 80" lines; `primitive_chain_degrees [80]` does not show a found polynomial. Cite the line or withdraw the sentence.
- dmax = N makes the test one-sided (the bar says so). The null 84 is weak.

### 8. R2, P2b, P1full — CORRECT WITH FIXES
The Gale formula is right (regular triangulation by Gale duality; C6 20/20 is a real control). P2a is a theorem (isolated points of a linear section never exceed the degree), so it is a control. P2b and P1full are descriptive facts scored as predictions expected to fail: decoration. Move them to the descriptive table and drop their red chips.

### 9. Implied cells
The nine are chosen correctly. But given the root equation, the 4 dicode order-1 cells of P1 and all 6 of P1x are also implied; P1x and P3 are one prediction scored twice. Ising 4 is the Ising 3 field again. Independent multi-unknown content: 6 cells (Ising 3, trapdoor 3, DEC(1/2) 2, RLL-BEC 2 and 3, RLL-BSC(1/4) 2) plus target A. "17 cells" in BAR-D2 overstates.

### 10. Ising-4 halving
POST HOC (`cnt_isk4_*.json`): the system has three degree-2 ties with constants 1, -1, -1. Perturbing only those gives 50; perturbing only the three degree-7 constants leaves 25; one at a time gives 35, 31, 33. So the drop sits entirely in the unit-constant quadrics. Reading (UNTESTED): they are the "oldest context symbol does not matter" conditions of the plateau, and unit constants are the discriminant case of the frame.

## Prior art
Frame, not ours: critical-point count as degree bound; toric degree; drop for special scalings. arXiv:1703.02251, ABSTRACT opened: "We show that the ML degree is equal to the degree of the toric variety for generic scalings". "Cor. 8" was not opened: NOT CHECKED. Ours: the tie system of a channel dual ceiling and its symmetric version; Theorem D2. D1 is a direct application, not a theorem of note. The D2 closed-form gate (x3/PRIOR-ART-DEC.md) was not re-run and Zenodo was not queried here: "pending gate".

Best honest statement: "For the order-k dual ceiling, the field of the optimal table has degree at most the number of solutions of a rational binomial system read from the tied set (ML-degree frame). For the dicode erasure channel at order 1 the optimum is explicit, K = Q(r), and the degree is n+|m| for all denominators up to 80 (verified), conjecturally always. On 6 independent multi-unknown cells and one cell predicted under seal, count and degree agree (modular counts)."

Where-else: (1) use the tie system instead of LLL recognition in the exact builder (5 s against 519 s on target A); (2) one-parameter degree formulas for RLL-BEC and RLL-BSC order 1; (3) the quadrinomial as a stand-alone number theory lemma.

## Blocks release
1. PROOF-D.md:124-125 false for Ising 4; fix the field_q.py filter.
2. Amendment sentence unsupported by its log.
3. D1 sign text and code rule; add "the optimum solves SYSTEM(P)" as a control.
4. "Equality on 20+6 cells" must say modular evidence and count 6+1 independent cells.
5. D2 closed-form gate not re-run.
6. `wild/wild.json` lacks five rows (disclosed by the lane).

## Single next strike
Prove irreducibility of w^(n+m) + w^n - 2w^m - 1 and 2w^(n+M) + w^n - w^M - 1 for all coprime pairs by Ljunggren's norm-7 comparison. That turns D2 into a degree formula for every rational eps, which is the lane's stated ceiling.

Sources:
- [arXiv:1703.02251](https://arxiv.org/abs/1703.02251) (ABSTRACT)
- [arXiv:2104.03572](https://arxiv.org/abs/2104.03572) (ABSTRACT)
- [Finch-Jakobson, Integers 6 A16](https://emis.univie.ac.at/journals/INTEGERS/papers/g16/g16.pdf) (SNIPPET, not opened)
- [arXiv:1310.5346](https://arxiv.org/abs/1310.5346) (SNIPPET, not opened)

Files: `<LAB>/seats/referee-6/` — `ref_dec.py`, `ref_dec.out`, `ref_irr.py`, `ref_irr_40.out`, `ref_irr_80.out`, `realsol.py`, `realsol.out`, `ref_build.py`, `sys_dec_3-13_k1_sym.json`, `sys_dec_5-9_k1_sym.json`, `cnt_dec_*.json`, `dec_3-13_k1_cert.json`, `dec_5-9_k1_cert.json`, `replay_dec_*.json`, `ref_isk4.py`, `cnt_isk4_*.json`.