# Exact ceilings for channels with memory

Moki & Julio (AI-assisted) · 2026 · version 1.1

## In plain words

For a channel with memory one usually cannot compute the capacity C, so one proves ceilings. A standard ceiling uses a table that predicts each output from the previous k outputs; the best such table gives a number $`U_k \ge C`$. In the literature most of them appear as decimals from an optimiser; a few low-order ones have published closed expressions (Section 4). We give a proof draft that, for five classic channels with rational parameters (the trapdoor channel through its collapsed chain), each is minus the base-2 logarithm of an algebraic number (refereed by our own referee seat, not peer reviewed), and we compute twenty-nine of them exactly (twenty in version 1.0) with certificates that a small independent program re-checks. Along the way: a certified window for the Ising channel's capacity that lies below a lower bound quoted in the literature; one exact plateau ($`U_3 = U_4`$ for the Ising channel) with its mechanism; and a closed form for a published ceiling curve of the dicode erasure channel.

Not claimed: any capacity; a closed form for the Ising capacity; peer review; tightness of the ceilings.

## 1. Setting

All quantities are in bits per channel use. Capacity means capacity without feedback.

**Channels.** (i) Ising: $`y_t = x_t`$ if $`x_t = x_{t-1}`$, else a fair coin. (ii) Trapdoor (Blackwell): treated through the collapsed chain of our trapdoor release (its PROOF-COLLAPSE.md, lines 112-116). (iii) Dicode erasure, DEC(eps): the receiver sees $`x_t - x_{t-1}`$, erased with probability eps. (iv) RLL-BEC(eps): binary inputs with no two consecutive ones, each symbol erased with probability eps. (v) RLL-BSC(p): the same input rule, each symbol flipped with probability p.

**One object.** Each of these is a finite control problem with rational data: states w, steps (w, a), a rational transition law, and for an order-k test law T (a conditional law of the next output given the last k outputs, entries in (0, 1]) a reward

```math
G_T(w,a) = \sum_{q,y} c_{w,a}(q,y)\,\bigl(-\log_2 T(y \mid q)\bigr) + \sum_r d_{w,a}(r)\,\log_2 r ,
```

with rational weights $`c, d \ge 0`$, $`\sum c = 1`$, and r rational in (0, 1). For input-driven channels the state is the last k + 1 inputs, the step is the next input, and the second sum is minus the conditional entropy of the output given the two inputs. Let mmc(T) be the best long-run average of $`G_T`$ (the maximal mean cycle), and

```math
U_k = \inf_T \mathrm{mmc}(T).
```

That $`C \le \mathrm{mmc}(T)`$ for every T is the duality bound with a Markov output model (arXiv:1911.02113; arXiv:1609.00189, which also gives the reading as the largest length-normalised cycle metric). We do not re-prove it. For the trapdoor channel $`U_k`$ is the optimum of the collapsed relaxation, in which the policy sees the old state; it is a valid ceiling and need not equal the plain order-k optimum.

## 2. Theorem A (algebraicity)

**Status: PROOF DRAFT. One hostile referee seat of our own judged it CORRECT WITH FIXES (referees/REFEREE-X-1.md, claim 1); the fixes (a), (b), (c) of that report are applied below. The fixed text has not been refereed again. Not peer reviewed.** The draft as the referee read it is proofs/PROOF-X.md.

**Theorem A.** In the setting of Section 1 (input-driven channels and the trapdoor collapsed chain), if all channel probabilities are rational, then for every k the number $`A_k = 2^{-U_k}`$ is a real algebraic number. Hence $`U_k`$ is minus the base-2 logarithm of an algebraic number.

*Proof sketch.* (1) For fixed T, mmc(T) is the value of a finite linear program, and by finite LP duality it equals the maximum of $`\langle \mu, G_T \rangle`$ over stationary occupation laws $`\mu`$; this needs no unichain assumption, so the multichain trapdoor model is covered. The feasible set is a polytope with finitely many rational vertices; call the set of vertices V. (2) For v in V,

```math
2^{-\langle v, G_T\rangle} = \kappa_v \prod_{q,y} T(y\mid q)^{e_v(q,y)}, \qquad \kappa_v = \prod_r r^{-\sum v\,d(r)} ,
```

with rational exponents. (3) So $`A_k = \sup_T \min_{v \in V} \kappa_v \prod T^{e_v}`$. Let N clear the denominators of all $`e_v`$ and of the exponents in all $`\kappa_v`$; then $`\kappa_v^N`$ is rational and

```math
S = \Bigl\{(T,s) : s > 0,\ T \text{ in the open product of simplices},\ s^N \le \kappa_v^N \prod T^{N e_v}\ \text{for all } v \in V \Bigr\}
```

is a semialgebraic set defined over the rationals, with $`A_k = \sup\{s : (T,s) \in S\}`$. (4) By the Tarski-Seidenberg theorem the projection of S to the s-axis is semialgebraic over the rationals, hence a finite union of points and intervals with real algebraic endpoints. Its supremum is finite ($`0 < A_k \le 1`$) and is one of those endpoints. ∎

*Remarks.* (i) No uniqueness, no finiteness of the set of optimisers and no assumption on the support is used. (ii) Erasure and flip entropies do not obstruct algebraicity: they enter through $`\kappa_v`$, for example $`2^{-h(\varepsilon)} = \varepsilon^{\varepsilon}(1-\varepsilon)^{1-\varepsilon}`$, which is algebraic for rational eps; they raise the degree of $`A_k`$ above that of the field of T. (iii) The rationality hypothesis is needed in kind. For the memoryless binary symmetric channel, $`2^{-C} = \tfrac12\,p^{-p}(1-p)^{-(1-p)}`$ and $`p^{p}(1-p)^{1-p} = (1-p)\,(p/(1-p))^{p}`$; for every algebraic irrational p in (0, 1) the last factor is transcendental by the Gelfond-Schneider theorem, so $`2^{-C}`$ is transcendental. (iv) $`U_k`$ itself is transcendental unless $`A_k`$ is a rational power of 2 (Gelfond-Schneider).

Tarski-Seidenberg and Gelfond-Schneider are textbook theorems cited by name; we did not open a source for either.

## 3. The exact certificate, the field rule, the plateau criterion

**Proposition B (certificate).** Status as Theorem A (referee claim 2, CORRECT WITH FIXES; fixes applied). Let K be a real number field and suppose:

- (H1) T is defined on every (q, y) used by any step of the model;
- (T) T has entries in K, rows summing to 1, entries in (0, 1];
- (I) for a rational basis $`\lambda_j`$ of the signed stationary vectors supported on a set $`S_c`$ of steps, the numbers $`X_j = \prod T^{mE_j}\prod r^{-m d_j} \in K`$ satisfy $`X_j^{s_0} = X_0^{s_j}`$, where $`s_j = \sum \lambda_j`$ and $`s_0 > 0`$; put $`a = X_0^{1/(m s_0)}`$ and $`\rho = -\log_2 a`$;
- (D) with h any solution of $`G_T + Ph - h = \rho`$ on $`S_c`$, the strict inequality $`G_T + Ph - h < \rho`$ holds on every other step;
- (P) there is a stationary $`\mu \ge 0`$ of mass 1 supported in $`S_c`$ whose output law has conditional law T;
- (H2) every context q used by any step has positive mass under $`\mu`$.

Then $`U_k = \rho`$ exactly.

*Proof sketch.* (I) says every circulation in $`S_c`$ has mean reward $`\rho`$, which is exactly the solvability condition of the tight system for h; with (D), $`\mathrm{mmc}(T) \le \rho`$, so $`U_k \le \rho`$. Conversely $`\langle \mu, G_T\rangle = \rho`$, and by (P), (H1), (H2) the cross-entropy term of $`\langle \mu, G_{T'} \rangle`$ is minimised over T' at T' = T (Gibbs' inequality), so for every T', summing the dual inequalities of T' against $`\mu`$ gives $`\mathrm{mmc}(T') \ge \langle\mu, G_{T'}\rangle \ge \rho`$. This direction uses only weak duality. ∎

In the programs, (T), (P), (I) are exact computations in $`K = \mathbb{Q}[x]/(f)`$ and positivity and (D) are ball-arithmetic inequalities at an isolated real root of f. The float solve, the Newton iteration and the lattice-reduction recognition only propose (K, T); nothing certified depends on them. The checker `code/replay_x3.py` imports nothing from the builder, rebuilds the channel from its own definitions and tests (H1), (T), (P), (I), (D), (H2) from the certificate file alone. One difference from the proposition: the checker demands every mass in the stored support to be strictly positive (its rule P4), which is stronger than (P); see Section 6.2.

**Proposition C(i) (loop lemma).** If a step that is a self-loop with a deterministic output is in $`S_c`$, then a equals the corresponding table entry, so a lies in the field of the table. (One line: the loop's reward is minus the logarithm of that entry, and h cancels on a self-loop.) This holds for the Ising and trapdoor cells. *Observed, not proved:* in those cells the field of a equals the field of the whole table (non-trivially in three sealed cells: Ising 2, Ising 3, trapdoor 2; and trapdoor 3). In the cells with a noisy constant, a is not in the field of the table and only a power $`a^M`$ is; the table lists M.

**Proposition D (plateau criterion).** $`U_{k+1} \le U_k`$ always. $`U_{k+1} = U_k`$ if and only if the order-k optimal table, read as an order-(k+1) table that ignores the oldest symbol, admits an order-(k+1) stationary law whose output conditional law is that table (Proposition B at order k+1 with the same a). This is a linear feasibility problem. Status: stated in the draft, not refereed in general. The "if" direction is Proposition B at order k+1 and is all Section 5.3 uses; "only if" needs strong duality with attainment and is unrefereed.

## 4. Results

Ceilings rounded up; "field" = degree of K; "a" = degree of the minimal polynomial of a where the builder computed it.

<!-- TABLE:BEGIN -->
| channel | parameter | order k | ceiling $`U_k`$ (bits, rounded up) | exact form of $`a = 2^{-U_k}`$ | degrees | status | certificate |
|---|---|---|---|---|---|---|---|
| Ising | p = 1/2 | 1 | 0.584962500722 | $`3a = 2`$ | field 1; a 1 | CERTIFIED (bar FAILED; item C0 held) | `certificates/ising_k1_cert.json` (sealed run) |
| Ising | p = 1/2 | 2 | 0.577700521286 | $`16a^7 = 27(1-a)^3`$ | field 7; a 7 | CERTIFIED (bar FAILED; item C1 held) | `certificates/ising_k2_cert.json` (sealed run) |
| Ising | p = 1/2 | 3 | 0.547993471941 | root of a dense irreducible polynomial of degree 25 | field 25; a 25 | CERTIFIED (bar VOID; control held) | `certificates/release-built/ising_k3_cert.json` (release-built (POST HOC)) |
| Ising | p = 1/2 | 4 | 0.547993471941 | root of a dense irreducible polynomial of degree 25 | field 25; a 25 | CERTIFIED (bar VOID; control held) | `certificates/release-built/ising_k4_cert.json` (release-built (POST HOC)) |
| trapdoor | collapsed chain | 1 | 0.584962500722 | $`3a = 2`$ | field 1; a 1 | CERTIFIED (bar VOID; control held) | `certificates/release-built/trapdoor_k1_cert.json` (release-built (POST HOC)) |
| trapdoor | collapsed chain | 2 | 0.583041217354 | $`2^{16}a^{13} = 3^3 5^5 (1-a)^5`$ | field 13; a 13 | CERTIFIED (bar FAILED; item C2 held) | `certificates/trapdoor_k2_cert.json` (sealed run) |
| trapdoor | collapsed chain | 3 | 0.578638550260 | an entry of the best table, in a field of degree 44 | field 44 | POST HOC-now-sealed (item R1 held; bar FAILED) | `certificates/trapdoor_k3_cert.json.gz` (sealed run) |
| dicode erasure | eps = 1/2 | 1 | 0.701838730515 | $`7a^4 = 1`$ | field 1; a 4 | CERTIFIED (bar VOID) | `certificates/release-built/dec_1-2_k1_cert.json` (release-built (POST HOC)) |
| dicode erasure | eps = 1/2 | 2 | 0.680922005407 | $`a^{8}`$ lies in a field of degree 28 | field 28; a 224 | POST HOC-now-sealed (item R2 held; bar FAILED) | `certificates/dec_1-2_k2_cert.json.gz` (sealed run) |
| dicode erasure | eps = 3/7 | 1 | 0.789889390452 | $`a^{49}`$ lies in a field of degree 8 | field 8 | CERTIFIED (bar FAILED; item N1 held) | `certificates/dec_3-7_k1_cert.json` (sealed run) |
| dicode erasure | eps = 1/10 | 1 | 1.165526175681 | $`a^{100}`$ lies in a field of degree 9 | field 9 | CERTIFIED (bar FAILED; item N1 held) | `certificates/dec_1-10_k1_cert.json` (sealed run) |
| dicode erasure | eps = 5/8 | 1 | 0.541310668015 | $`a^{64}`$ lies in a field of degree 5 | field 5; a 320 | CERTIFIED (bar FAILED; item N1 held) | `certificates/dec_5-8_k1_cert.json` (sealed run) |
| dicode erasure | eps = 2/9 | 1 | 1.030986665909 | $`a^{81}`$ lies in a field of degree 14 | field 14 | CERTIFIED (bar FAILED; item N1 held) | `certificates/dec_2-9_k1_cert.json` (sealed run) |
| no-two-ones erasure | eps = 1/2 | 1 | 0.396240625181 | $`3a^4 = 1`$ | field 1; a 4 | CERTIFIED (bar VOID; control held) | `certificates/release-built/rllbec_1-2_k1_cert.json` (release-built (POST HOC)) |
| no-two-ones erasure | eps = 1/2 | 2 | 0.393451906400 | $`a^{8}`$ lies in a field of degree 11 | field 11; a 88 | CERTIFIED (bar VOID) | `certificates/release-built/rllbec_1-2_k2_cert.json` (release-built (POST HOC)) |
| no-two-ones erasure | eps = 1/2 | 3 | 0.393221956279 | $`a^{16}`$ lies in a field of degree 59 | field 59; a 944 | CERTIFIED (bar FAILED; item R4 held) | `certificates/rllbec_1-2_k3_cert.json.gz` (sealed run) |
| no-two-ones erasure | eps = 1/4 | 1 | 0.553178934958 | $`343y^3 + 330y^2 + 461y = 1`$, $`y = a^{16}`$ | field 3; a 48 | CERTIFIED (bar VOID; item N2 held) | `certificates/release-built/rllbec_1-4_k1_cert.json` (release-built (POST HOC)) |
| no-two-ones flip | p = 1/4 | 1 | 0.162774056821 | $`186624y^5 - 1178793y^4 + 51274944y^3 - 148801536y^2 + 2699865856y = 2^{30}`$, $`y = a^8`$ | field 5; a 40 | CERTIFIED (bar VOID) | `certificates/release-built/rllbsc_1-4_k1_cert.json` (release-built (POST HOC)) |
| no-two-ones flip | p = 1/4 | 2 | 0.161436219987 | $`a^{64}`$ lies in a field of degree 48 | field 48 | POST HOC-now-sealed (item R3 held; bar FAILED) | `certificates/rllbsc_1-4_k2_cert.json.gz` (sealed run) |
| no-two-ones flip | p = 1/5 | 1 | 0.230625385200 | $`a^{25}`$ lies in a field of degree 13 | field 13 | CERTIFIED (bar VOID; descriptive cell) | `certificates/release-built/rllbsc_1-5_k1_cert.json` (release-built (POST HOC)) |
| no-two-ones flip | p = 1/5 | 2 | 0.228285681381 | $`a^{125}`$ lies in a field of degree 80 | field 80 | CERTIFIED (HOLD under amendment; INCONCLUSIVE as sealed) | `certificates/rllbsc_1-5_k2_a1_cert.json.gz` (run under a sealed amendment, version 1.1) |
| dicode erasure | eps = 3/11 | 1 | 0.973677752485 | $`a^{121}`$ lies in a field of degree 16 | field 16 | CERTIFIED (bar FAILED; item P3 held) | `certificates/dec_3-11_k1_cert.json` (sealed run, version 1.1) |
| dicode erasure | eps = 4/9 | 1 | 0.770540818595 | $`a^{81}`$ lies in a field of degree 10 | field 10 | CERTIFIED (bar FAILED; item P3 held) | `certificates/dec_4-9_k1_cert.json` (sealed run, version 1.1) |
| dicode erasure | eps = 7/12 | 1 | 0.595776655196 | $`a^{144}`$ lies in a field of degree 7 | field 7 | CERTIFIED (bar FAILED; item P3 held) | `certificates/dec_7-12_k1_cert.json` (sealed run, version 1.1) |
| dicode erasure | eps = 2/5 | 1 | 0.824412196822 | $`a^{25}`$ lies in a field of degree 6 | field 6; a 150 | CERTIFIED (bar FAILED; item P3 held) | `certificates/dec_2-5_k1_cert.json` (sealed run, version 1.1) |
| dicode erasure | eps = 2/7 | 1 | 0.958770437180 | $`a^{49}`$ lies in a field of degree 10 | field 10 | CERTIFIED (bar FAILED; item P3 held) | `certificates/dec_2-7_k1_cert.json` (sealed run, version 1.1) |
| dicode erasure | eps = 5/6 | 1 | 0.252934476713 | $`a^{36}`$ lies in a field of degree 5 | field 5; a 180 | CERTIFIED (bar FAILED; item P3 held) | `certificates/dec_5-6_k1_cert.json` (sealed run, version 1.1) |
| dicode erasure | eps = 3/13 | 1 | 1.021361321344 | $`a^{169}`$ lies in a field of degree 20 | field 20 | POST HOC (referee seat, unsealed) | `certificates/referee-posthoc/dec_3-13_k1_cert.json` (referee seat, POST HOC, version 1.1) |
| dicode erasure | eps = 5/9 | 1 | 0.631546292476 | $`a^{81}`$ lies in a field of degree 10 | field 10 | POST HOC (referee seat, unsealed) | `certificates/referee-posthoc/dec_5-9_k1_cert.json` (referee seat, POST HOC, version 1.1) |
| no-two-ones-no-three-zeros erasure | eps = 1/2 | 1 | 0.396240625181 | $`3a^4 = 1`$ (value matched to 1e-40, item L1) | - | NOT CERTIFIED (bar FAILED on this cell, item L1x) | `certificates/rll12bec_1-2_k1_cert.json` (sealed run; the checker refuses it at P4 only) |
<!-- TABLE:END -->

The table is written by `tools/fill_table.py` from the result files. Status words: `CERTIFIED (bar FAILED; item held)` and `CERTIFIED (bar VOID; item or control held)` = an exact certificate produced in a sealed run whose bar did not settle HOLD, with the named item or control of this row passing; `CERTIFIED (bar VOID)` with no item named = the cell certified inside the sealed run, but the sealed item it belonged to (P1: each of the nine listed new cells gets a full exact certificate) FAILED because other cells did not certify, so no sealed item held for this row; `CERTIFIED (bar VOID; descriptive cell)` = reported by the sealed run, but listed by the bar as descriptive only, so no sealed item scored it; `POST HOC-now-sealed` = first certified outside a seal, then re-certified as a sealed item; `release-built (POST HOC)` certificates were rebuilt for this release with the shipped builder because the sealed run's builder did not store replayable certificates (they are outside any seal; each agrees with its sealed-run value to 50 digits and passes the checker).

Notes on single rows.

- Ising 3 is the exact value of the bound of arXiv:1911.02113, Theorem 8 (printed there as "approximately 0.5482"; the printed decimal is about 0.0002 above the exact minimum of the printed system, and we do not know why); our referee seat obtained the same degree-25 polynomial by symbolic elimination from that theorem's constraint system (referees/code/ref_thm8.py), and the exact value is 0.547993471940176... The loop identity at order 3 is implied by that theorem (its constraint $`a^3 \ge 2(1-a)cd`$ is active at the minimiser).
- Trapdoor 1 is arXiv:1911.02113, Theorem 7. RLL-BEC order 1 agrees with arXiv:1609.00189, Theorem 3(1) (our referee: to 70 digits at eps = 1/4 and 1/3).
- RLL-BEC(1/2) order 2 and RLL-BSC(1/4) order 1 have published expressions of the same kind (arXiv:1609.00189, Theorems 3(2) and 6). We could not reproduce those two as printed (the printed order-2 system gave our referee a value above $`U_1`$), so whether they equal our rows is unresolved.
- Cells we could not certify (no claim): trapdoor 4, DEC(1/2) 3, RLL-BSC(1/4) 3, RLL-BSC(1/5) 2, Ising(1/4) 2. For these the recognition found no field of degree at most 64; that is a limit of the method, not evidence about the degree (bars/RETRACT-X-1.md).

### 4.1 The degree rule (added in version 1.1)

**Tie system.** For a cell with tied set P, let the unknown be the stationary law on P modulo laws with the same output law. Every table entry is a ratio of rational linear forms in it, and every circulation in P gives a Laurent binomial equation in those forms with a rational constant. Call this SYSTEM(P) (`code/degree/sysbuild.py`); for a channel with the bit-flip symmetry the primary system is its restriction to symmetric laws.

**Theorem D1 (bound; proof draft, one internal referee: CORRECT WITH FIXES; proofs/PROOF-D.md, referees/REFEREE-D-1.md).** If the cell satisfies Proposition B, then the degree of the field K of the table is at most the number of complex solutions of SYSTEM(P), and, when the model, P and the table are bit-flip symmetric, at most the number of solutions of the symmetric system. Reason: the optimum is a solution; the system has rational coefficients, so field automorphisms permute its solutions and carry the table to its conjugates; a tuple generating K has exactly [K : Q] conjugates. Fixes applied here: the constant of each binomial has the sign $`\prod_i \mathrm{sign}(f_i(\mu))^{E_i}`$ (the draft's "parity" sentence was not an argument, and the shipped `sysbuild.py` computes the sign by a rule that agrees with this on the cells run but is not the rule the proof needs); and "the optimum is symmetric" must read "the table is symmetric, and a symmetric optimal law exists". This is the maximum-likelihood-degree principle (references 11) applied to the dual ceiling; we claim no more than the application.

**The rule.** [K : Q] is the size of the Galois orbit of the optimum among the solutions; equality with the full count holds exactly when the orbit is everything and the table map is injective on it.

**Scope of the equality.** Equality is a statement about the primary system: symmetric laws where the channel has the bit-flip symmetry, and the saturated lattice of tie exponents. Without the symmetry restriction the count exceeds the degree in 7 of 17 conclusive cells (item P1full of the first sealed test; 14 against 7 for Ising order 2). Without saturation the blind seat's system gives 18 = 9 + 9 for DEC(1/10), 10 = 5 + 5 for DEC(5/8) and 6 = 3 + 3 for RLL-BEC(1/4) (referees/BLIND-D-1.md, table).

**Evidence for equality on the primary system (modular; not a proof).** Counts modulo three primes below $`2^{29}`$ (msolve), cross-checked by a second formulation and by Singular (results/degree/runs/). Independent multi-unknown cells: Ising 3 (25), trapdoor 3 (44), DEC(1/2) 2 (28), RLL-BEC(1/2) 2 and 3 (11, 59), RLL-BSC(1/4) 2 (48): count = degree in all six. The remaining certified cells agree but are not independent tests (one-equation cells, where the bound is exact over the rationals: irreducible equations of degree 1, 7, 1, 13, 1, 3, 5, 13; the dicode order-1 cells, now covered by Section 6.3; Ising 4, which repeats the Ising 3 field). Unsealed, the systems were also solved over the rationals (results/degree/posthoc/): the eliminating polynomial is irreducible of degree equal to the count in all 17 multi-solution systems; msolve's rational lift is not a kernel-level proof and we could not source its exact status.

**Sealed prediction (CHAN-D2, seal 41ee063577, amendment 944607f831).** RLL-BSC(1/5), order 2: count N = 80 from the float tied set, alternative (null) count 84. As sealed the builder ended INCONCLUSIVE at 6000 digits. Under the amendment (12000 digits, no threshold changed, sealed before its run, with the unsealed degree-80 polynomial disclosed in it): EXACT, field degree 80, checker PASS, $`U_2 = 0.2282856813809\ldots`$ A blind seat using a Groebner computation in table variables independently reports 80 (count modulo two primes) and an irreducible eliminant (inferred from factor patterns modulo five primes; its characteristic-0 run timed out) (referees/BLIND-D-1.md; that seat disclosed having seen the two trapdoor degrees by accident, not this one). Status: HOLD (amended). The second target, Ising order 5, is INCONCLUSIVE (count hit the 200 s wall).

**First sealed test (CHAN-D, seal 8fa58e0cf4): FAILED as sealed**, on the null item NA only (removing one tied pair did not change the count on three dicode cells; our design error). Content items held; two items we had sealed expecting them to fail (P2b, P1full) are descriptive facts, not predictions, as the referee pointed out.

Corrections to the shipped drafts are in proofs/CORRECTIONS-D.md.

**Independent checks (version 1.0 cells).** A referee seat with its own solver (own models, own primal solve, own two-sided check; 70-digit floating point, not interval arithmetic) re-solved six cells of the first two sealed runs and two of the three post hoc cells (trapdoor 3, DEC(1/2) 2) and agreed with each to 60 digits or better; for RLL-BSC(1/4) 2 and RLL-BSC(1/5) 1 it checked only that the field polynomial is irreducible (referees/REFEREE-X-1.md, claims 3 and 4). A blind seat (primal barrier and KKT solver, fenced from the builder's code and values) recovered the same polynomials for trapdoor 2, trapdoor 3, DEC(1/2) 1, RLL-BEC(1/2) 2 and RLL-BSC(1/4) 1; it could not identify DEC(1/2) 2 or RLL-BSC(1/4) 2 within its budget (referees/BLIND-X-1.md). These are numerical agreements, not second proofs. In the sealed run X3, seven kinds of tampering applied to two certificates were all refused by the checker, and the checker's channel builder was compared with the builder's models on 13 cells (results/x3/).

**Lean.** Lean 4 with Mathlib checks the root brackets (and, for two of them, uniqueness of the root on [0, 1]) of the polynomials of trapdoor 2, DEC(1/2) 1, RLL-BEC(1/2) 1, RLL-BSC(1/4) 1 and Ising 2 (lean/ChanX.lean, lean/IcfA2.lean; ledger rows, all PASS: ChanX de6e852c58 (original run) and 0702bdc1c8 (re-run by the lab lead); IcfA2 890a465cc8 (original run) and c35c813b29 (re-run by the lab lead)). It does not check that $`U_k`$ is minus the logarithm of the root. The files named `*Teeth.lean` are controls that must fail to compile.

## 5. The Ising channel

### 5.1 Certified window

<!-- WINDOW:BEGIN -->
```math
0.544311327267 \le C_{\mathrm{Ising}} \le 0.544571151943
```

Width 0.0002599 (rounded up). Floor: `transcripts/ising-floor/P1_N24.log`. Ceiling: `transcripts/ising-ceiling/verify_k13.log`.
<!-- WINDOW:END -->

*Floor.* $`C \ge L_N - E(N)`$ for the Birch-type quantity $`L_N = H(Y_N \mid Y_1^{N-1}, S_0) - \Pr(X_t \ne X_{t-1})`$ of a stationary order-10 Markov input (floors/m10a.txt), N = 24, with E the kernel's rounding-error bound, 7.227e-13. Sealed test 4e8845b468, HOLD (bars/BAR-ISLB1.md, RESULT-ISLB1.md; transcripts/ising-floor/). Assumption: correctly rounded binary64 arithmetic. The error lemma and the coding step were refereed (referees/REFEREE-ISLB1.md: correct, or correct with fixes; proofs/NODE-B-ISING.md is the fix).

*Ceiling.* An order-13 test law with dyadic entries (denominator $`2^{40}`$) and rational potentials; the checker evaluates all 32,768 steps in exact rational arithmetic with logarithms rounded upward and finds none above the claimed value (transcripts/ising-ceiling/verify_k13.log). The value was predicted in a sealed band [0.544560982255, 0.544586982255] (bars/BAR-ICF.md, item P1). Orders 1 to 12 are in bars/RESULT-ISUB3.md.

### 5.2 Exact low orders

- $`U_1 = \log_2(3/2)`$.
- $`U_2 = -\log_2 a_2`$ with $`16a_2^7 = 27(1-a_2)^3`$, $`a_2 = 0.67003087\ldots`$ The tied set is the two constant loops and the period-4 cycle 0011; the optimal table has $`T(0\mid 01) = 1/4`$ exactly. Our referee seat proved this by weak duality alone, enumerating all 19 simple cycles in interval arithmetic (referees/code/ref_order2.py).
- $`U_3 = U_4 = -\log_2 a_3`$, $`a_3 = 0.68397074\ldots`$, a root of an irreducible integer polynomial of degree 25 (results/icf/posthoc_minpoly.json, results/bar-x/ising_k3.json).

At flip parameter 0.3 the order-2 formula does not carry over (the tied set changes), a floating-point finding of the referee seat.

### 5.3 The plateau

By the 'if' direction of Proposition D, $`U_4 = U_3`$ if the order-3 optimal input law extends to a law on 6-windows whose output is order-3 Markov with the same table. The referee seat solved this exactly over $`K = \mathbb{Q}(a_3)`$: 56 equations, 32 unknowns, rank of the matrix and of the augmented matrix both 32; the solution is the only one and its masses are positive (smallest about 0.00703). With $`T(0 \mid 010)`$ shifted by 1/1000 the augmented rank is 33 (referees/code/ref_tie.py, ref_tie_teeth.py and their outputs). The same test fails for 1 to 2, 2 to 3 and 4 to 5 in floating point (sealed items K6, P3b), and the strict drops are also certified by values: $`U_1 > U_2 > U_3`$ from the exact forms, and $`U_5 \le 0.547314072464 < U_4`$ from the order-5 certificate.

Status: the exact tie is one referee implementation plus an independent re-certification at order 4 over the same field by the builder (a different route). A blind seat reproduced $`U_4 = U_3`$ numerically to 299 digits and $`U_5 < U_3`$ (referees/BLIND-ICF-1.md). We have no structural reason why the tie occurs at 3 = 4.

### 5.4 What "C = -log2 q*" is

Let q* be the limit of $`T_k(1 \mid 1^k)`$, the chance under the best order-k table that a run of ones continues. By Proposition C(i), $`T_k(1 \mid 1^k) = 2^{-U_k}`$ whenever the all-ones loop is in the tied set, which is observed at every order from 1 to 13. If that holds for infinitely many k then $`C = -\log_2 q^*`$ (proofs/PROOF-ICF.md, Proposition 1; that proof relies on a strong-duality fact our referee flagged as not yet refereed for general k). This is complementary slackness on one cycle, it holds for other channels with a clean constant input, and it does not determine C. It is not a closed form.

## 6. Dicode erasure channel

### 6.1 Order-1 closed form

```math
U_1(\varepsilon) = (1-\varepsilon)\left[\varepsilon \log_2(1 + 4r + 2r^2) - (2\varepsilon - 1)\log_2(1 + 2r)\right],
\qquad (1+2r)^{2\varepsilon-1} = r\,(1+r)^{2\varepsilon-1},\quad r > 0 .
```

Derived by hand by the referee seat (a symmetric Lagrange system). Version 1.0 stated it as a formula verified at exactly certified points; the derivation is now Theorem D2 (Section 6.3). Sealed test (X3, item N1): at eps = 3/7, 1/10, 5/8, 2/9 the exact certificate's $`U_1`$ equals the formula within the sealed threshold 1e-40 (measured: at most 2.9e-54), and the variant with exponent $`1-2\varepsilon`$ in the root equation misses by 0.055 to 0.56 (item N1null). eps = 1/10 was not fresh for the lab (an earlier release had certified a decimal ceiling there), so 2/9 was added before sealing. Special values: r = 1 and $`U_1 = \tfrac14\log_2 7`$ at eps = 1/2; $`r = 1/\sqrt2`$ and $`U_1 = \log_2(1+\sqrt2)`$ as eps tends to 0.

This is the closed form of the k = 1 curve of arXiv:1911.02113, Fig. 5 ("UB - Markov (k = 1)"): the curve itself is published as numerics, and our values lie on it to plotting precision at eps = 0, 0.1, 0.3, 0.5. It is weaker than that paper's Theorem 9. The conference version of that paper (DOI 10.1109/ISIT.2019.8849776) and the first author's thesis were not opened and could contain the expression.

### 6.3 The optimum and the degree for every rational eps (added in version 1.1)

**Theorem D2 (proofs/PROOF-D.md; two internal referees: CORRECT; the first re-derived it by hand and at two fresh rates).** With $`\theta = 2\varepsilon - 1 = m/n`$ in lowest terms: (a) $`U_1`$ is attained by the symmetric law with $`\mu(000) : \mu(001) : \mu(010) = 1 : 2r : 2r^2`$, r the unique positive root of $`r^n (1+r)^m = (1+2r)^m`$; (b) every table entry is a rational function of r, so $`K = \mathbb{Q}(r)`$; (c) $`[K:\mathbb{Q}] \le n + |m|`$. The tie equations are obtained by an exact symbolic computation for general eps (`code/degree/proof/dec_sym.py`); uniqueness of r uses an inequality checked in Lean (lean/ChanD.lean); optimality is Proposition B with every step tied.

**Theorem A' (irreducibility; proofs/PROOF-IRR.md).** For all integers $`1 \le m < n`$, $`x^{n+m} + x^n - 2x^m - 1`$ and $`x^{n+m} + x^n - x^m - 2`$ are irreducible over the rationals.

**Theorem B (degree).** $`[\mathbb{Q}(r):\mathbb{Q}] = n + |m| = 2\max(p, q-p)/\gcd(q,2)`$ for eps = p/q in lowest terms.

**Status of the irreducibility and of the degree of $`\mathbb{Q}(r)`$: PROVED (computer-assisted, refereed twice; key step reproduced by three independent methods: an SMT solver, a certified exact-LP enumeration, and brute force to degree 30; Lean covers the no-common-root lemma).** Theorem D2 (the optimum and the field) stays a proof draft, with two internal referees.

*Proof outline.* With $`s = (1+2r)/(1+r)`$ and integers a, b with am + bn = 1, $`w = r^a s^b`$ satisfies $`r = w^m`$, $`s = w^n`$, $`\mathbb{Q}(w) = \mathbb{Q}(r)`$, and w is a root of one of the two quadrinomials f. If f = gh over the integers, then $`k = g h^*`$ ($`h^*`$ the reciprocal polynomial) has $`k k^* = f f^*`$ (Ljunggren's device), so k has the same coefficient autocorrelations as f, with sum of squares 7. Lemma 3: the only such k are $`\pm f, \pm f^*`$. Then a factor is self-reciprocal up to sign, which gives a common root of f and $`f^*`$; but $`f + f^*`$ is a monomial times a binomial, forcing that root onto the unit circle, where $`|1+2u|^2 - |1+u|^2 = 3 + 2\,\mathrm{Re}\,u \ge 1`$ excludes it (Lean: lean/ChanIrr.lean). Lemma 3 is by hand for the second family and for all four-term candidates, and by an exhaustive search with real exponents and exact Fourier-Motzkin elimination for the seven-term candidates (`code/irr/lj_enum.py`: 460 nodes, two leaves).

*Checks.* A second referee seat reproduced Lemma 3 by a third method, a certified exact-LP enumeration (report referees/REFEREE-IRR-2.md; programs and outputs in referees/code/irr2/). The first referee seat reproduced Lemma 3 with an SMT solver in a different formulation (40 + 8 coefficient vectors, all unsatisfiable once f and its mirror are excluded), by hand for the four-term cases, and by integer brute force for all degrees up to 30 (referees/code/irr/). Controls: the search finds Mills' exceptional $`x^8 + x^7 + x - 1`$ on a neighbouring family, and seven-term solutions on three neighbouring shapes (added on the referee's request); exact factorisation for all $`n \le 120`$. In the lab's first teeth output the leaves labelled m/n = 1/2 are artefacts of running the general mode without the constraint $`n \ne 2m`$ (a harmless superset).

*Against certificates.* Field degrees 8, 9, 5, 14, 16, 10, 7, 6, 10, 5, 20, 10 and 1 at eps = 3/7, 1/10, 5/8, 2/9, 3/11, 4/9, 7/12, 2/5, 2/7, 5/6, 3/13, 5/9 and 1/2 (the last two before 1/2 built by the referee seat, unsealed).

*Prior work.* Ljunggren (1960) for the device; Filaseta (1999) for fixed-norm classification by it; Fried and Schinzel (1972, Theorem 2) cover coprime exponents above an astronomically large degree; Filaseta, Ford and Konyagin (2000) and Sawin, Shusterman and Stoll (arXiv:1803.10811, Theorem 1.6; its robustness condition was not checked by us) cover n large compared with m; Ljunggren, Mills, and Finch and Jones treat coefficients $`\pm 1`$. Our dated search (2026-11-28) found no earlier statement of Theorem A' or B (notes/PRIOR-ART.md).

### 6.2 Counting law

At eps = 1/2 the order-1 objective for an erasure channel is a quarter of the entropy of two consecutive noiseless symbols (referee's observation), which suggests: *the order-1 ceiling at eps = 1/2 is* $`\tfrac14\log_2 N`$, *N the number of admissible noiseless 2-blocks*. N = 7 for DEC, 3 for RLL-BEC. Sealed test (X3, items L1, L1null): the (1,2)-RLL input rule (no 11, no 000) over BEC(1/2) has N = 3, and the solved value equals $`\tfrac14\log_2 3`$ to 1.7e-61; N = 4 misses. The bar stated before the run that this cell can only confirm, since the period-3 input 001001... already has uniform 2-blocks. The law is UNTESTED where it could fail.

That cell's certificate is refused by the checker at rule P4 only: the optimal input is the period-3 sequence, so one 3-window has mass exactly 0, and the sealed rule required every mass to be positive. Proposition B needs only non-negative masses with (H2), which that certificate satisfies; the sealed item L1x is nevertheless scored FAILED, and the row is NOT CERTIFIED until a corrected rule is sealed and run.

## 7. Tests

Nine sealed bars: 4 HOLD (one of them, CHAN-D2, under an amendment: INCONCLUSIVE as sealed), 3 FAILED, 2 VOID (SCORECARD.md, bars/). The two added in version 1.1, CHAN-D and CHAN-D2, are described in Section 4.1. In order: ISUB1 (VOID: a control constant rounded by us; its amendment held), ISING-LB1 (HOLD), ISING-UB3 (HOLD), ICF (HOLD, runner amended after a stopped first run; items that could not have failed were pointed out by the referee and are controls, not predictions: P3, N1 downward half, N2b), CHAN-X (VOID: instrument crash on trapdoor 3), CHAN-X2 (FAILED: recognition cap), X3 (FAILED on L1x; all other items held, including the previously unseen cell RLL-BEC(1/2) order 3, where the sealed rule allowed field degree 59 or 118 and we expected 118; it is 59).

Correction on record: bars/RETRACT-X-1.md withdraws the explanation "field degree > 64" for the CHAN-X2 failure and for RLL-BEC(1/2) order 3.

## 8. Fairness and prior work

Method: the duality bound with Markov output models is from arXiv:1911.02113 and arXiv:1609.00189; the cycle-metric reading is in arXiv:1609.00189. arXiv:1609.00189 says (Sec. III-C) that "for discrete channels, an algebraic characterization is possible" and gives implicit algebraic expressions for a restricted, equal-cycle family of test laws without claiming global optimality. Published values we reproduce are named in Section 4. A dated search (27 and 28 November 2026: arXiv, Zenodo, INSPIRE, and the papers citing the sources above) found no statement of Theorem A, no minimal polynomial for any of these ceilings, no plateau, and no closed form for the DEC order-1 curve; this is a search floor. notes/PRIOR-ART.md lists what was opened and what was not.

**The Ising lower bound.** arXiv:1911.02113, eq. (19), quotes "0.5451 ≤ C_Ising ≤ 0.551" from Sharov and Roth (IEEE Trans. Inf. Theory 63, 2017, 2338-2356, DOI 10.1109/TIT.2016.2645560). In the authors' copy of the journal paper the lower bound at p = 0.5 appears only as the curve $`\rho(6,7,p)`$ of Fig. 4, with axis ticks 0.551, 0.545, 0.511; the string 0.5451 does not occur. Our certified ceiling is below 0.5451 as quoted; against the tick the comparison is weaker, since a label printed to three decimals fits any value from 0.5445 to 0.5455 and our window reaches 0.544571, so the tick by itself does not conflict with our window. The authors write (Sec. II, after Example 2.3): "The lower bound of Theorem 2.1 arises after assuming a certain Markovian property on the distribution of X". The proof of the paper's Theorem 2.1 (Appendix A, before eq. (40)) uses "$`Y_i`$ does not depend on $`Y_1^{i-\zeta}`$ given $`X_{i-\zeta}`$", which holds for first-order Markov inputs. For an explicit order-3 input with rational transition probabilities, the printed functional with $`\mu = \zeta = 3`$ evaluates exactly to 0.565480012434 (referees/code/sharov-roth/sr_exact.log), above the paper's own upper bound 0.551 and above our ceiling; for a first-order control input the functional stays below the input's rate, as it should. At the plotted parameters (order 6, depth 7) the largest value of the printed functional our referee seat found is 0.5443464097 (a local search, so a floor; search log not shipped; the exact value at the rounded input is 0.544344492715, referees/code/sharov-roth/sr_exact.log), which is below our ceiling. We have not reproduced 0.545 or 0.5451, and do not know how it arose. We therefore ask, rather than assert, whether the bound as printed holds for input Markov order $`\mu`$ above 1 (the paper's own Example 2.3 uses $`\mu = 2`$ and its Fig. 4 uses $`\mu = 6`$), or whether a condition is intended that the text does not state. Caveats: the exact evaluation used the conference paper's statement of the theorem and we then read the same functional in the journal author copy; the publisher's version was not opened; the authors were not contacted; the referee notes shipped in referees/REFEREE-ISUB1.md were written against the conference version and use stronger words than we adopt here. Nothing else in that paper is questioned, and the window of Section 5.1 does not depend on this reading.

**Added prior art (28 November 2026).** Theorem A has close relatives that version 1 did not cite. (i) The undiscounted value of a finite zero-sum stochastic game with rational data is algebraic (Bewley and Kohlberg, 1976, not opened; as cited in Asadi and Chatterjee, arXiv:2609.11583, Sec. 1). Their technique is semi-algebraic (arXiv:1904.05151, Sec. 3), close to the Tarski-Seidenberg step of our proof. For data in the algebraic numbers, see Avrachenkov, Ejov, Filar, Moghaddam, arXiv:1712.05498. (ii) Entropy games (Asarin, Cervelle, Degorre, Dima, Horn, Kozyakin, arXiv:1506.04885) can be cast as stochastic mean-payoff games in which some action spaces are simplices and payments are relative entropies (Akian, Gaubert, Grand-Clement, Guillaud, arXiv:1904.05151). With integer weights, the value of an entropy game is an algebraic number, the Perron root of an integer matrix fixed by the optimal policies; the mean-payoff form has its logarithm as value (arXiv:1904.05151, Secs. 3 and 6). (iii) Baier, Chatterjee, Meggendorfer and Piribauer (arXiv:2307.06611) show that, with a rational base of exponentiation and rational inputs, all numbers produced by the exponentiation are algebraic, which reduces their problem to the existential theory of the reals; this is the analogue of our substitution a = 2^-U. (iv) For the input-constrained channels at zero noise (for example the no-two-ones channel at eps = 0), our ceilings at sufficient order reduce, by our own remark, to the capacity of a constrained system, the logarithm of a (weak) Perron number (Lind 1984; see arXiv:2608.28332 and arXiv:1402.2008). As far as we can see, none of these covers the ceilings here. Those results assume finitely many actions, or a distribution that each state may choose freely, whereas one row of our test table is shared by every state with the same recent outputs. But the problems are of the same kind, and what is new in Theorem A is the statement for order-k dual ceilings of channels with memory (and the exact certificates for the rows), not the method. For the degree question in "How we would attack the next level", the frame is the maximum-likelihood degree of algebraic statistics (Catanese, Hosten, Khetan, Sturmfels, arXiv:math/0406533; for monomial models, Amendola et al., arXiv:1703.02251) and the algebraic degree of optimisation (Nie, Ranestad, Sturmfels, arXiv:math/0611562). Our search was extended to this vocabulary on 28 November 2026 (arXiv, Zenodo, OpenAlex citers); it remains a floor, not a proof of absence.

## 9. Limits

- Theorem A and Proposition B are drafts with one internal referee round; the fixed text is not re-refereed.
- Exactness of each cell rests on the checker and on python-flint's exact and ball arithmetic. The release-built certificates are outside any seal.
- The trapdoor values are optima of the collapsed relaxation.
- The Ising floor assumes correctly rounded binary64 arithmetic.
- The counting law is not proved. The DEC closed form and degree formula rest on Theorem D2 (a proof draft, two internal referees) and the irreducibility proof (computer-assisted, refereed twice internally).
- Equality of solution count and field degree is modular evidence on seven independent cells, not a theorem.
- Plateau statements other than Ising 3 = 4 are floating-point observations at the stated orders.
- The Lean build was run by the lab lead only; the referee seats checked the Lean statements by exact arithmetic but did not rebuild them.

## 10. How we would attack the next level

**The question now: prove the degree rule, and find more degree formulas.** Version 1.1 gives the rule (degree = size of the optimum's Galois orbit among the solutions of the tie system), an upper bound (proof draft, one internal referee), equality on every cell counted for the primary (symmetric) tie system, and a complete formula for one family (dicode, order 1).

- **Engine to reuse:** `code/degree/sysbuild.py` (the tie system from the tied set alone), the counters, and `code/irr/lj_enum.py`, which takes any four coefficients and searches all exponents at once.
- **First tests:** (1) the order-1 root equations of the no-two-ones erasure and flip channels, by the same Ljunggren route; (2) the solution count of Ising order 5, which hit our 200 s limit, followed by a certificate; (3) a cell where the count and the degree differ, if one exists.
- Open collaboration, inbound only: if you take this further, we would be glad to see it built on.

## Open doors

- **A proof of the degree rule.** In every cell we counted, the solutions of the primary (symmetric) tie system form a single Galois orbit, so the count is the degree; we can prove only that the count is an upper bound. Is equality a theorem for these channels, or is there a cell where the degree drops? *Status:* UNTESTED observation from this work (seven independent cells, counts modulo primes). *Start here:* code/degree/, results/degree/ (the Ising order-5 system is in results/degree/runs2/), proofs/PROOF-D.md. *Ceiling:* a proof of equality for one channel family, or a certified counterexample.
- **Degree formulas for other channels at order 1.** The dicode channel now has a complete degree formula. The no-two-ones channels have one-parameter root equations at order 1 too, and the same fingerprint search may settle them. *Status:* UNTESTED observation from this work (not attempted). *Start here:* code/irr/lj_enum.py and proofs/PROOF-IRR.md. *Ceiling:* a proved degree formula for a second family.
- **Where plateaus happen.** The Ising channel has a plateau at orders 3 and 4 and, in our runs, nowhere else; at flip parameter 0.3 there is none. For which parameters, orders and channels does a longer memory buy exactly nothing? At the plateau the tie system loses exactly half of its solutions (50 with random constants, 25 with the true ones), which may be a way to detect plateaus. *Status:* UNTESTED observation from this work (one exact plateau; the rest is floating point). *Start here:* referees/code/ref_tie.py and the lift criterion in paper.md, Section 5. *Ceiling:* a criterion that predicts plateaus without solving both orders.
- **A case that could break the counting law.** The law has only been tested where it could confirm. A channel whose input rule binds at order 1 would be a real test. *Status:* UNTESTED observation from this work (three confirming instances). *Start here:* code/xmodel3.py (any forbidden-pattern rule: `rllforb:PATTERNS:EPS`) and code/formula_x3.py. *Ceiling:* a proof at erasure rate 1/2, or a counterexample.
- **The dicode closed form at order 2.** The order-1 formula is now derived; the order-2 curve is also plotted in the literature without a formula. *Status:* open as far as our dated search found (2026-11-28; arXiv, Zenodo, INSPIRE and the papers citing arXiv:1911.02113). *Start here:* results/degree/posthoc/q_dec_1-2_k2_sym.json (the degree-28 field at eps = 1/2 from the tie system). *Ceiling:* a closed form for the order-2 curve.
- **Does the all-ones loop stay tied at every order?** In every Ising certificate up to order 13 it does. If it always does, the capacity is the limit of minus the logarithm of one table entry. *Status:* UNTESTED observation from this work (seen at orders 1 to 13, not proved). *Start here:* proofs/PROOF-ICF.md, Lemma 1 and Proposition 1. *Ceiling:* a proof of the limit formula; still not a closed form.

## References

Opened by us (locators in notes/PRIOR-ART.md):

1. B. Huleihel, O. Sabag, H. H. Permuter, N. Kashyap, S. Shamai, "Computable upper bounds on the capacity of finite-state channels", IEEE Trans. Inf. Theory 67(9), 2021; arXiv:1911.02113.
2. A. Thangaraj, "Dual capacity upper bounds for noisy runlength constrained channels", IEEE Trans. Inf. Theory 63(11), 2017; arXiv:1609.00189.
3. A. Sharov, R. M. Roth, "On the capacity of generalized Ising channels", IEEE Trans. Inf. Theory 63, 2017, 2338-2356; DOI 10.1109/TIT.2016.2645560 (author copy).
4. B. Huleihel, O. Sabag, H. H. Permuter, V. Kostina, "Capacity of finite-state channels with delayed feedback", arXiv:2303.18008 (used only for the comparison values in notes/PRIOR-ART.md).
5. Our earlier releases: certified-trapdoor-channel (DOI 10.5281/zenodo.24443961) and certified-memory-channels (DOI 10.5281/zenodo.24472620).

Added 28 November 2026 (opened unless marked):

6. M. Akian, S. Gaubert, J. Grand-Clement, J. Guillaud, "The operator approach to entropy games", arXiv:1904.05151 (Theory Comput. Syst. 2019), Sec. 6.
7. E. Asarin, J. Cervelle, A. Degorre, C. Dima, F. Horn, V. Kozyakin, "Entropy games and matrix multiplication games", arXiv:1506.04885 (STACS 2016).
8. A. Asadi, K. Chatterjee, "Values of absorbing recursive games express all real algebraic numbers", arXiv:2609.11583, Sec. 1 (through which T. Bewley, E. Kohlberg, "The asymptotic theory of stochastic games", Math. Oper. Res. 1976, is cited; not opened). K. Avrachenkov, V. Ejov, J. A. Filar, A. Moghaddam, "Ordered field property for zero-sum stochastic games", arXiv:1712.05498 (abstract only).
9. C. Baier, K. Chatterjee, T. Meggendorfer, J. Piribauer, "Entropic risk for turn-based stochastic games", arXiv:2307.06611.
10. D. Lind, "The entropies of topological Markov shifts and a related class of algebraic integers", Ergodic Theory Dynam. Systems 4 (1984), not opened; cited through Y. Svoray, arXiv:2608.28332, and W. P. Thurston, arXiv:1402.2008.
11. F. Catanese, S. Hosten, A. Khetan, B. Sturmfels, "The maximum likelihood degree", arXiv:math/0406533; C. Amendola et al., arXiv:1703.02251; J. Nie, K. Ranestad, B. Sturmfels, "The algebraic degree of semidefinite programming", arXiv:math/0611562 (abstract only).

12. W. Ljunggren, "On the irreducibility of certain trinomials and quadrinomials", Math. Scand. 8 (1960) 65-70. Filaseta, "On the factorization of polynomials with small Euclidean norm" (1999). Fried, Schinzel, "Reducibility of quadrinomials", Acta Arith. 21 (1972) 153-171, Theorem 2. Filaseta, Ford, Konyagin, Illinois J. Math. 44 (2000) 633-643 (read as restated in arXiv:2209.08449, Theorem 2.1). Sawin, Shusterman, Stoll, arXiv:1803.10811, Theorem 1.6. Finch, Jones, Integers 6 (2006) A16. W. H. Mills, Math. Scand. 57 (1985) 44-50 (not opened; as described by Filaseta 1999).

Prepared with AI assistance; what was checked, and by what, is stated above.
