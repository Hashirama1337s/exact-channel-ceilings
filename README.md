# Exact ceilings for channels with memory

**For five classic channels with memory, at rational noise levels, each standard computed ceiling on capacity is minus the base-2 logarithm of an exact algebraic number (input-driven channels, and the trapdoor channel through its collapsed chain). We give a proof draft saying why, the exact numbers with certificates anyone can re-check, a certified window for the Ising channel, and the one place where a longer memory buys exactly nothing**

Moki & Julio (AI-assisted) · 2026 · version 1.0.1 (1.0.1 adds prior-art credit only; no number, certificate or proof changed) · DOI [10.5281/zenodo.24619820](https://doi.org/10.5281/zenodo.24619820) · code MIT, everything else CC BY 4.0 (LICENSE-CODE, LICENSE)

[![DOI 10.5281/zenodo.24619820](brand/doi.svg)](https://doi.org/10.5281/zenodo.24619820) ![Licence: text and data CC BY 4.0, code MIT](brand/licence.svg) [![Moki & Julio lab map](brand/lab.svg)](https://github.com/Hashirama1337s)

> A ceiling on a channel's capacity is usually a decimal out of an optimiser. For these channels 2 to the minus ceiling, a, is the root of an integer polynomial: $`3a = 2`$, $`16a^7 = 27(1-a)^3`$, $`7a^4 = 1`$, and at higher orders it lives in number fields of degree 25, 44 and 59.

## In plain words

A channel takes the symbols you send and hands a damaged version to the receiver. Its capacity C is the most information per symbol that can get through reliably. For channels with memory, where what comes out depends on what you sent before, C is usually unknown, and people prove ceilings: C is at most this much.

A standard way to get a ceiling is a prediction table. The table guesses each output symbol from the previous k output symbols (k is the **order**). Think of a toll road: every round trip the sender can drive through the graph of recent inputs pays an average toll set by the table, and the ceiling is the dearest round trip. The best table of order k makes several round trips cost exactly the same, and "these trips cost the same" is a polynomial equation. That is why, for the channels here with rational noise levels, the best order-k ceiling, which we call $`U_k`$, is not just a decimal: $`2^{-U_k}`$ is the root of a polynomial with whole-number coefficients (Theorem A below; a proof draft).

This package contains four things.

1. **A theorem draft (Theorem A).** For the channels below (input-driven channels, and the trapdoor channel through its collapsed chain), with rational noise levels, $`2^{-U_k}`$ is an algebraic number at every order k. The draft was checked by one hostile referee seat of our own (verdict: correct with fixes, and the fixes are applied here). It is not peer reviewed.
2. **Twenty exact ceilings** for five channel families (Ising, trapdoor, dicode erasure, and the no-two-ones channel with erasures or with flips), each with a certificate: a file holding the number field, the best table, the sender's best input law and the tied round trips. A separate checker of about 430 lines, which shares no code with the program that found them, re-adds every certificate from the channel's definition.
3. **A certified window for the Ising channel**, whose capacity is unknown:

<!-- WINDOW:BEGIN -->
```math
0.544311327267 \le C_{\mathrm{Ising}} \le 0.544571151943
```

Width 0.0002599 (rounded up). Floor: `transcripts/ising-floor/P1_N24.log`. Ceiling: `transcripts/ising-ceiling/verify_k13.log`.
<!-- WINDOW:END -->

4. **Two structural finds.** For the Ising channel the order-4 ceiling equals the order-3 ceiling exactly (a plateau), and we show the mechanism. For the dicode erasure channel the whole order-1 ceiling curve, already plotted in the literature, has a closed form.

![Number line: our certified window for the Ising capacity lies below the lower bound 0.5451 quoted in the literature; the 0.545 axis tick of the plotted bound, a three-decimal label, is shown beside it](figures/ising_window.svg)

*Figure 1. The certified window for the Ising capacity (green band) and two values printed by others. The certified ceiling is below the quoted 0.5451, so that number cannot stand as quoted; the 0.545 tick is a three-decimal label and is not contradicted on its own; see Fairness for what the original paper prints and what we checked. Sources of every number: figures/CAPTIONS.md.*

What this does **not** claim: the capacity of any of these channels; a closed form for the Ising capacity (we looked, and what looked like one is not, see below); that the theorem is peer reviewed; that the exact ceilings are tight (they are ceilings, and higher orders give lower ones); anything at parameters not listed.

## Start here

1. Read the results table. Each row is one channel, one noise level, one order.
2. Re-check any row yourself (seconds): `cd code`, then `python replay_x3.py ../certificates/ising_k2_cert.json` prints `REPLAY PASS`. Files ending in `.gz` need `gunzip -k` first. [code/README.md](code/README.md) lists every command and its expected output.
3. Re-check the Ising ceiling: `python ising/verify_ising.py ../certificates/cert_ising_k13_D40.json` prints `CERTIFIED: C_Ising <= 0.544571151943` and `RESULT: PASS`.
4. The sealed tests, failures included, are in the Scorecard section and in [bars/](bars/). The technical write-up is [paper.md](paper.md).

## Results

$`U_k`$ is the best ceiling an order-k prediction table can give, in bits per channel use, and $`a = 2^{-U_k}`$. Every ceiling is rounded up. "field" is the degree of the number field holding the best table; "a" is the degree of the minimal polynomial of a, where the builder computed it.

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
| no-two-ones-no-three-zeros erasure | eps = 1/2 | 1 | 0.396240625181 | $`3a^4 = 1`$ (value matched to 1e-40, item L1) | - | NOT CERTIFIED (bar FAILED on this cell, item L1x) | `certificates/rll12bec_1-2_k1_cert.json` (sealed run; the checker refuses it at P4 only) |
<!-- TABLE:END -->

This table is written by `tools/fill_table.py` from the result files; no number in it is typed by hand, and each short exact form is re-derived by the script from the stored minimal polynomial.

Reading the status column:

- `CERTIFIED (bar FAILED; item ... held)` or `CERTIFIED (bar VOID; item ... held)` / `(bar VOID; control held)`: the exact certificate was produced inside a pre-registered (sealed) run and the named item or control of this row passed, but the test as a whole did not settle as a pass. We keep the test's verdict as it was scored. Why each test failed is in the Scorecard.
- `CERTIFIED (bar VOID)` with no item named: the cell certified inside the sealed run, but the sealed item it belonged to (P1: each of the nine listed new cells gets a full exact certificate) FAILED because other cells did not certify; no sealed item held for this row.
- `CERTIFIED (bar VOID; descriptive cell)`: reported by the sealed run, but the bar listed this cell as descriptive only; no sealed item scored it.
- `POST HOC-now-sealed`: the cell was first certified outside any sealed test (so its value had been seen), then re-certified as a sealed item with a replayable certificate.
- `NOT CERTIFIED`: see "The counting law" below.
- Certificate column, `sealed run`: the certificate file written by the sealed run itself. `release-built (POST HOC)`: the sealed run of that cell used an older builder that did not save a replayable certificate, so we rebuilt the certificate for this release with the shipped builder. Those rebuilt files are outside any seal; the script checks that each agrees with the sealed-run value to 50 digits and the checker passes each one.

Four rows restate published values. The trapdoor order-1 ceiling $`\log_2(3/2)`$ is Theorem 7 of arXiv:1911.02113. The two no-two-ones erasure order-1 ceilings (eps = 1/2 and 1/4) agree with the formula of Theorem 3(1) of arXiv:1609.00189 (at eps = 1/2 its root is 1/2; at eps = 1/4 our referee seat matched it to 70 digits); that paper does not claim its bound is the best order-1 table, which is what the certificate adds. The Ising order-3 ceiling is the exact value of the bound of Theorem 8 of arXiv:1911.02113, which that paper prints as "approximately 0.5482". The printed decimal is about 0.0002 above the exact minimum of the printed system; we do not know why. For the trapdoor channel, "order k" refers to the collapsed chain of our earlier trapdoor release, a relaxation in which the test sees the old state; each value is a valid ceiling on the capacity and the exact optimum of that relaxation.

## Theorem A (draft): why the ceilings are algebraic

**Status: PROOF DRAFT, refereed by one hostile referee seat of our own with verdict CORRECT WITH FIXES.** The statement below has the referee's fixes applied. The fixed text has not had a second referee round and nothing here is peer reviewed. The draft the referee read is [proofs/PROOF-X.md](proofs/PROOF-X.md); the report is [referees/REFEREE-X-1.md](referees/REFEREE-X-1.md).

**Scope.** Input-driven channels (the output law depends on the current and the previous input: Ising, dicode erasure, the no-two-ones channels) and the collapsed chain of the trapdoor channel. Not all finite-state channels.

**Statement.** If every channel probability is a rational number, then for every order k the number $`A_k = 2^{-U_k}`$ is a real algebraic number.

**Proof sketch.** For a fixed table T the ceiling is the best average reward of a finite control problem. By finite linear-programming duality it equals the largest value over the finitely many corner points v of a polytope of stationary laws, and for each corner

```math
2^{-\langle v, G_T \rangle} = \kappa_v \prod_{q,y} T(y \mid q)^{e_v(q,y)}
```

with rational exponents $`e_v \ge 0`$ and $`\kappa_v`$ a rational power of rational numbers (this is where erasure and flip entropies go: they do not break algebraicity, they only raise the degree). Choose an integer N that clears every denominator. Then the set of pairs (T, s) with $`s^N \le \kappa_v^N \prod T^{N e_v}`$ for all corners v is cut out by polynomial inequalities with rational coefficients, and $`A_k`$ is the largest s in it. By the Tarski-Seidenberg theorem the set of such s is a finite union of points and intervals with algebraic endpoints, so its supremum is algebraic. No uniqueness or finiteness assumption is needed.

**The hypothesis matters.** Already for the memoryless binary symmetric channel with flip probability p algebraic and irrational, $`2^{-C} = \tfrac{1}{2}\,(1-p)^{-1}\,(p/(1-p))^{-p}`$ is transcendental, by the Gelfond-Schneider theorem. So "rational" cannot simply be dropped.

**The certificate (Proposition B).** A ceiling is exact when four things hold in a number field K: (T) the table's rows sum to 1 with entries in (0, 1]; (I) every independent round trip through the tied set has the same average reward, as exact identities in K; (D) every other step is strictly cheaper; (P) a stationary input law with non-negative masses lives on the tied set and its output law has exactly the table as its conditional law. Two hypotheses the referee asked us to state: (H1) the table is defined on every context any step can use, and (H2) every context has positive mass. Then $`U_k = -\log_2 a`$ exactly. The upper side is (I) with (D); the lower side needs only weak duality and Gibbs' inequality. The checker `code/replay_x3.py` tests exactly this, with (H1) and (H2).

**A small lemma (Proposition C(i)).** If a constant input passes through the channel unchanged and its self-loop is in the tied set, then a is itself an entry of the best table. This holds for the Ising and trapdoor rows above, and it is why, for the Ising channel, the "chance that a run of ones continues" under the best table equals $`2^{-U_k}`$.

The Tarski-Seidenberg and Gelfond-Schneider theorems are textbook results that we cite by name; we did not open a source for them. In Lean 4 we checked only the root brackets of five of the polynomials ([lean/](lean/)); Lean does not check that $`U_k`$ equals the root.

## The Ising channel: a certified window

In the Ising channel the output equals the input when the input repeats, and is a fair coin when the input changes. Its capacity without feedback is not known.

- **Floor** 0.544311327267: a proven lower bound on the information rate of one explicit order-10 Markov input, with every rounding error bounded (it assumes correctly rounded IEEE double arithmetic). Sealed test, verdict HOLD; [bars/RESULT-ISLB1.md](bars/RESULT-ISLB1.md).
- **Ceiling** 0.544571151943: an order-13 prediction table checked in exact rational arithmetic over all 32,768 steps, logarithms rounded upward. The value was predicted inside a sealed band before the run; [bars/RESULT-ICF.md](bars/RESULT-ICF.md), [transcripts/ising-ceiling/verify_k13.log](transcripts/ising-ceiling/verify_k13.log).

**The quoted 0.5451.** arXiv:1911.02113 (eq. (19)) quotes $`0.5451 \le C_{\mathrm{Ising}} \le 0.551`$ and attributes it to Sharov and Roth. Our certified ceiling is below 0.5451, so both cannot hold. We read the Sharov-Roth journal paper (author copy): it does not print 0.5451; its lower bound at this channel appears as a plotted curve with an axis tick at 0.545. Details and caveats are in Fairness.

![Certified Ising ceilings at orders 1 to 13: the ceiling drops at every order except from 3 to 4, where it stays exactly the same; the certified floor is the green line](figures/ising_orders.svg)

*Figure 2. Certified ceilings for the Ising channel at orders 1 to 13 (checker logs in transcripts/ising-ceiling/) and the certified floor. Log scale. The two orange points are the same algebraic number.*

## The Ising plateau: order 4 buys exactly nothing

$`U_3 = U_4`$ exactly: both are $`-\log_2 a_3`$, where $`a_3 \approx 0.68397`$ is a root of one irreducible integer polynomial of degree 25 (the polynomial is in `results/bar-x/ising_k3.json` and `ising_k4.json`; `tools/fill_table.py` checks that the two orders give the same polynomial, the same field and the same value).

**Mechanism.** A longer memory helps only if the extra, older output symbol tells you something about the next output. The order-3 best input law can be extended by one symbol in such a way that the output is still exactly an order-3 process: the older symbol carries no information. Our referee seat checked this in exact arithmetic over the degree-25 number field: 56 linear equations in 32 unknowns, rank 32 with and without the right-hand side, so the extended law exists, is the only one, and all its masses are positive ([referees/code/ref_tie.py](referees/code/ref_tie.py), output in `out_tie.txt`). With one table entry changed by 1/1000 the rank of the augmented system becomes 33 and no such law exists (`ref_tie_teeth.py`).

It is the one plateau in our table. The ceiling drops strictly before and after it: the certified order-5 ceiling 0.547314072464 is below the exact $`U_4`$. In floating point we saw no other plateau up to order 8 for the Ising, trapdoor and no-two-ones flip channels, order 7 for no-two-ones erasure, and order 4 for dicode erasure (runs not shipped). At Ising flip parameter 0.3 a floating-point run shows no plateau and a different tied set, so the exact forms above are special to the fair coin.

**Not a closed form for the capacity.** This work started from a guess: "the Ising capacity is minus the logarithm of the chance that a run of ones continues". The identity is true at every order where the all-ones loop is tied (Proposition C(i)), but it is the ordinary rule that tied round trips cost the same. It holds for worsened tables too, and it does not pin down C. We found no closed form for the Ising capacity.

## The dicode erasure channel: a closed form for a published curve

In the dicode erasure channel the receiver sees how the input changed (down, same, up), and each observation is erased with probability eps. Figure 5 of arXiv:1911.02113 plots its order-1 ceiling against eps as a numerical curve. We found that this curve has a closed form:

```math
U_1(\varepsilon) = (1-\varepsilon)\left[\varepsilon \log_2(1 + 4r + 2r^2) - (2\varepsilon - 1)\log_2(1 + 2r)\right],
\qquad (1+2r)^{2\varepsilon-1} = r\,(1+r)^{2\varepsilon-1},\quad r > 0 .
```

- At eps = 1/2 the root is r = 1 and $`U_1 = \tfrac{1}{4}\log_2 7`$.
- As eps goes to 0 the root is $`r = 1/\sqrt{2}`$ and the formula gives $`\log_2(1+\sqrt{2})`$, the left end of the published curve.

**Status.** The formula was derived by hand by our referee seat; no written proof is in this package. It was then tested under seal at four erasure rates never used for it (3/7, 1/10, 5/8, 2/9): at each, the exactly certified ceiling equals the formula to 40 digits (the sealed threshold; the measured differences are below 3e-54), and a deliberately wrong variant of the root equation misses by 0.055 to 0.56. So this is a formula verified at five exactly certified points, not a theorem. It is the closed form of the k = 1 curve of arXiv:1911.02113, Fig. 5, not a better bound: that paper's Theorem 9 gives a lower ceiling (0.67851 against 0.70184 at eps = 1/2). We could not open the conference version of that paper or the first author's thesis, which might contain the expression.

![The order-1 ceiling of the dicode erasure channel as a function of the erasure probability: the closed-form curve passes through five exactly certified points](figures/dec_closed_form.svg)

*Figure 3. The closed form (curve, computed by the figure script from the formula) and the five exactly certified ceilings (points, from the result files).*

## The counting law (a lead, tested only where it could confirm)

At erasure rate 1/2 the order-1 ceilings are $`\tfrac14 \log_2 7`$ for the dicode channel and $`\tfrac14 \log_2 3`$ for the no-two-ones channel. Seven is the number of allowed pairs of consecutive differences, and three is the number of allowed input pairs (00, 01, 10). The guess: **at erasure rate 1/2, the order-1 ceiling is a quarter of the base-2 logarithm of the number of allowed noiseless 2-blocks.**

`UNTESTED` beyond three instances. The one sealed test added a channel that also forbids three zeros in a row; its count is still 3, the prediction $`\tfrac14\log_2 3`$ matched to 40 digits, and a wrong count of 4 missed. But we said before running that this test could only confirm: the extra rule does not bind at order 1. That cell's certificate is also the one the checker refuses: the checker demands every input mass be strictly positive, the best input there has one mass exactly zero, and the theorem needs only non-negative masses. This was our error in writing the test, and the test is scored FAILED for it.

## Scorecard (pre-registered tests)

Every test was written and hashed before its run and scored afterwards without moving the bar. Failures are kept. The full table, generated from the lab ledger, is [SCORECARD.md](SCORECARD.md).

![Scorecard: three tests held, two failed, two were void](SCORECARD.svg)

| test | what it checked | verdict |
|---|---|---|
| ISUB1 | certified Ising ceiling at order 11 | `VOID` (a control constant was rounded by us); the amended re-run held |
| ISING-LB1 | certified Ising floor | `HOLD` |
| ISING-UB3 | certified Ising ceilings up to order 12 | `HOLD` |
| ICF | Ising orders 1 to 5: exact forms, the plateau, the order-13 ceiling inside a sealed band | `HOLD` (first run stopped by us after 16 minutes in a descriptive step; runner amended, disclosed) |
| CHAN-X | exact ceilings for four more channels | `VOID` (the builder crashed on trapdoor order 3, so two controls could not run); the cells it did certify are in the table |
| CHAN-X2 | trapdoor order 3 | `FAILED` (no certificate at the sealed degree cap of 64 with the first recognition method) |
| X3 | replayable certificates, the dicode closed form, the counting law | `FAILED` on one item (L1x: our own too-strict positivity rule); the other 17 items held |

`HOLD` all predictions passed · `FAILED` at least one prediction failed (kept, never re-scored) · `VOID` a control could not fire.

One correction is filed in the open ([bars/RETRACT-X-1.md](bars/RETRACT-X-1.md)): our log explained the CHAN-X2 failure as "field degree > 64". That was wrong. The degree is 44; what failed was the recognition method. The same wrong reading had been applied to the no-two-ones erasure order-3 cell, whose degree is 59.

## Fairness

**Sharov and Roth.** The lower bound 0.5451 is how arXiv:1911.02113 quotes A. Sharov and R. M. Roth, "On the Capacity of Generalized Ising Channels" (IEEE Trans. Inf. Theory 63, 2017). We read the authors' own copy of that paper. What it prints at this channel is a curve with an axis tick at 0.545 (its Fig. 4), not the number 0.5451, and we do not know where the fourth digit comes from. Our certified ceiling, 0.544571151943, is below 0.5451 as quoted. Against the tick the comparison is weaker: a label printed to three decimals fits any value from 0.5445 to 0.5455, and our window reaches 0.544571, so the tick by itself does not conflict with our window.

We looked for the reason. The proof of that paper's Theorem 2.1 uses a step ("$`Y_i`$ does not depend on $`Y_1^{i-\zeta}`$ given $`X_{i-\zeta}`$") that holds when the input is a first-order Markov chain. The plotted curve uses an input of order 6. At the plotted parameters (order 6, depth 7) the largest value of the printed functional our referee seat found is 0.5443464097 (a local search, so a floor; search log not shipped; the exact value at the rounded input is 0.544344492715, in referees/code/sharov-roth/sr_exact.log), which is below our ceiling. We have not reproduced 0.545 or 0.5451, and do not know how it arose. The authors themselves write (author copy, Sec. II, after Example 2.3): "The lower bound of Theorem 2.1 arises after assuming a certain Markovian property on the distribution of X". We raise this as a question for the authors and for readers, not as a finding: it may explain the gap, or the authors may have a condition in mind that the text does not state. Our referee seat's working notes on it are in [referees/REFEREE-ISUB1.md](referees/REFEREE-ISUB1.md) and [referees/code/sharov-roth/](referees/code/sharov-roth/). Those working notes were written against the conference version and use stronger words than we adopt here.

Caveats, plainly: this is our reading of the printed statement; our evaluations of the printed functional (the search above, and the exact order-3 example in paper.md, Section 8) used the conference version's statement of the theorem, and we then read the same formula in the journal author copy; we have not opened the publisher's typeset version; we have not contacted the authors, and they may have a condition in mind that the text does not state. The rest of that paper (its upper bound 0.551, its feedback results) is untouched by this, and its floor method is of the same Birch type as the one we use. If we have misread it, the certified window above still stands on its own: it does not depend on this explanation.

**Others.** The ceiling method (duality bounds with Markov output models) is from arXiv:1911.02113 and arXiv:1609.00189, and reading the bound as the dearest average round trip is in arXiv:1609.00189. arXiv:1609.00189 also remarks that "an algebraic characterization is possible" for discrete channels; Theorem A turns a remark of that kind into a statement with a proof draft for the full order-k optimum. Two papers we could not open may contain low-order closed forms for the no-two-ones flip channel or the dicode channel (DOI 10.1109/ISIT.2018.8437790 and 10.1109/ISIT.2019.8849776), and Theorem 3(2) and Theorem 6 of arXiv:1609.00189 give order-2 and flip-channel expressions that we could not reproduce numerically as printed, so we do not know whether they equal our rows. Our search for earlier statements of the results here (arXiv, Zenodo, citing papers; 27 and 28 November 2026) found none (the game-theory and algebraic-statistics vocabulary was added on 28 November 2026; see Added prior art), which is a floor on what exists, not a proof of absence.

**Added prior art (28 November 2026).** Theorem A has close relatives that version 1 did not cite. (i) The undiscounted value of a finite zero-sum stochastic game with rational data is algebraic (Bewley and Kohlberg, 1976, not opened; as cited in Asadi and Chatterjee, arXiv:2609.11583, Sec. 1). Their technique is semi-algebraic (arXiv:1904.05151, Sec. 3), close to the Tarski-Seidenberg step of our proof. For data in the algebraic numbers, see Avrachenkov, Ejov, Filar, Moghaddam, arXiv:1712.05498. (ii) Entropy games (Asarin, Cervelle, Degorre, Dima, Horn, Kozyakin, arXiv:1506.04885) can be cast as stochastic mean-payoff games in which some action spaces are simplices and payments are relative entropies (Akian, Gaubert, Grand-Clement, Guillaud, arXiv:1904.05151). With integer weights, the value of an entropy game is an algebraic number, the Perron root of an integer matrix fixed by the optimal policies; the mean-payoff form has its logarithm as value (arXiv:1904.05151, Secs. 3 and 6). (iii) Baier, Chatterjee, Meggendorfer and Piribauer (arXiv:2307.06611) show that, with a rational base of exponentiation and rational inputs, all numbers produced by the exponentiation are algebraic, which reduces their problem to the existential theory of the reals; this is the analogue of our substitution a = 2^-U. (iv) For the input-constrained channels at zero noise (for example the no-two-ones channel at eps = 0), our ceilings at sufficient order reduce, by our own remark, to the capacity of a constrained system, the logarithm of a (weak) Perron number (Lind 1984; see arXiv:2608.28332 and arXiv:1402.2008). As far as we can see, none of these covers the ceilings here. Those results assume finitely many actions, or a distribution that each state may choose freely, whereas one row of our test table is shared by every state with the same recent outputs. But the problems are of the same kind, and what is new in Theorem A is the statement for order-k dual ceilings of channels with memory (and the exact certificates for the rows), not the method. For the degree question in "How we would attack the next level", the frame is the maximum-likelihood degree of algebraic statistics (Catanese, Hosten, Khetan, Sturmfels, arXiv:math/0406533; for monomial models, Amendola et al., arXiv:1703.02251) and the algebraic degree of optimisation (Nie, Ranestad, Sturmfels, arXiv:math/0611562). Our search was extended to this vocabulary on 28 November 2026 (arXiv, Zenodo, OpenAlex citers); it remains a floor, not a proof of absence.

## How we would attack the next level

**The question: what sets the degree?** The field degrees in the table (1, 7, 25 for Ising; 1, 13, 44 for trapdoor; 1, 11, 59 for no-two-ones erasure) follow no rule we can derive. A band we calibrated on the first few, $`2^k - 1 \le \deg \le n_T\,2^{k+1}`$ with $`n_T`$ the number of free table entries, is consistent with the Ising and trapdoor rows and is not derived.

- **Engine to reuse:** `code/xexact3.py` (builder) and `code/replay_x3.py` (checker); Proposition B; the loop lemma, which makes a a table entry so that its degree is the field degree.
- **First test:** write a candidate rule, predict under seal the field degree of a cell not yet computed (Ising order 5, trapdoor order 4), then certify the cell. The lever that made degree 44 and 59 reachable was recognising table entries in the dual basis $`\theta^i / f'(\theta)`$ of the field instead of powers of $`\theta`$.
- Open collaboration, inbound only: if you take this further, we would be glad to see it built on.

## Open doors

- **A rule for the degrees.** Why 1, 7, 25 and 1, 13, 44? A formula for the degree of the order-k ceiling from the channel and the tied set would turn the table into a prediction. *Status:* UNTESTED observation from this work (a calibrated band, not derived). *Start here:* the results table, the certificates, and proofs/PROOF-X.md ("Open"). *Ceiling:* a proved degree formula for at least one channel family.
- **Where plateaus happen.** The Ising channel has a plateau at orders 3 and 4 and, in our runs, nowhere else; at flip parameter 0.3 there is none. For which parameters, orders and channels does a longer memory buy exactly nothing? *Status:* UNTESTED observation from this work (one exact plateau; the rest is floating point). *Start here:* referees/code/ref_tie.py and the lift criterion in paper.md, Section 5. *Ceiling:* a criterion that predicts plateaus without solving both orders.
- **A case that could break the counting law.** The law has only been tested where it could confirm. A channel whose input rule binds at order 1 would be a real test. *Status:* UNTESTED observation from this work (three confirming instances). *Start here:* code/xmodel3.py (any forbidden-pattern rule: `rllforb:PATTERNS:EPS`) and code/formula_x3.py. *Ceiling:* a proof at erasure rate 1/2, or a counterexample.
- **The dicode closed form at order 2, and a proof at order 1.** The order-2 curve is also plotted in the literature without a formula, and our order-1 formula has no written proof. *Status:* open as far as our dated search found (2026-11-28; arXiv, Zenodo, INSPIRE and the papers citing arXiv:1911.02113). *Start here:* the five certified points in results/, whose field degrees (8, 9, 5, 14 at eps = 3/7, 1/10, 5/8, 2/9) looked to us like the degree of the cleared root equation. *Ceiling:* a proved closed form for both curves.
- **Does the all-ones loop stay tied at every order?** In every Ising certificate up to order 13 it does. If it always does, the capacity is the limit of minus the logarithm of one table entry. *Status:* UNTESTED observation from this work (seen at orders 1 to 13, not proved). *Start here:* proofs/PROOF-ICF.md, Lemma 1 and Proposition 1. *Ceiling:* a proof of the limit formula; still not a closed form.

## How to cite

Moki & Julio, "Exact ceilings for channels with memory", version 1.0.1, 2026. Zenodo. https://doi.org/10.5281/zenodo.24619820 (all versions; version 1.0: https://doi.org/10.5281/zenodo.24619821). See [CITATION.cff](CITATION.cff).

## Related projects

- [certified-memory-channels](https://github.com/Hashirama1337s/certified-memory-channels): certified capacity windows for the dicode erasure and no-two-ones channels at fifteen noise levels (DOI 10.5281/zenodo.24472620). The exact ceilings here are the low-order members of the families certified there numerically.
- [certified-trapdoor-channel](https://github.com/Hashirama1337s/certified-trapdoor-channel): certified bounds for Blackwell's trapdoor channel, and the proof of the collapsed chain used here (DOI 10.5281/zenodo.24443961).

## Licence and assistance

Text, data, certificates and figures: CC BY 4.0 ([LICENSE](LICENSE)). Code: MIT ([LICENSE-CODE](LICENSE-CODE)). File list: [FILELIST.md](FILELIST.md); every change made to a copied file: [PATCHES.md](PATCHES.md); checksums: MANIFEST.sha256 (`python tools/check_pins.py`).

Prepared with AI assistance; what was checked, and by what, is stated above.
