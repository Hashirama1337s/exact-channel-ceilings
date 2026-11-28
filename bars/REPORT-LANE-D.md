> Saved by the lead from the hand-back (seat f1d43c88, 2026-11-28). The text below is the seat's report verbatim.

# Lane D (degree rule) hand-back

## Headline
The degree rule held on every cell tested, and it named the degree of an uncertified cell before the certificate existed. But BAR-D is settled **FAILED as sealed**, on one null item that was my bar error.

- **R1s = field degree** on all 20 certified cells and on 6 dicode cells certified inside the bar. No drop seen.
- **R3 (dicode order 1, deg = n + |m|)** held on six fresh erasure rates.
- **Second seal:** RLL-BSC(1/5) order 2 was predicted at degree 80 and certified at degree 80, under one sealed amendment.
- Nothing is claimed as new and nothing was published. The frame is the ML-degree / algebraic-degree-of-optimisation one from the gate (PRIOR-ART-GAMES.md section (b), PARTIAL), cited in both bars and PROOF-D.

Counts are modular (msolve, three primes below 2^29 must agree), so they are evidence for the count over Q, not proof. The exact-over-Q checks are listed separately below.

## The rule as sealed
- **System:** unknown is the stationary law on the tied set (modulo laws with the same output law). Each table entry is a ratio of rational linear forms, and each tie is a Laurent binomial in those forms with a rational constant.
- **Lattice:** the largest lattice on which the constant is rational. My first draft used the engine's cleared identities and counted root-of-unity twins (degree 6 for a degree-3 field); corrected before any count.
- **R1s:** the count on the subspace fixed by the channel's bit-flip symmetry (Ising, trapdoor, dicode); the plain count R1 otherwise. This is the primary system.
- **Outcomes per cell:** EQUAL, DROP (count above degree, several Galois orbits, scored as its own outcome), VIOLATION, INCONCLUSIVE (any cap).
- **Theorem D1** (written before the seal): deg K <= R1s always, so only equality is a prediction.

## Seals and hashes
| object | seal | sha256 (first 12) | verdict |
|---|---|---|---|
| BAR-D.md | 8fa58e0cf4 | 9671c71671ab | FAILED as sealed (item NA only) |
| verdict_d.py | same | dfebeaf6ebe9 | |
| runs/verdict_d.json | | f664a16a44eb | |
| BAR-D2.md | 41ee063577 | a5f110e86987 | HOLD (via the amendment) |
| verdict_d2.py | same | 56895a28ba42 | |
| BAR-D2-amend1.md | 944607f831 | 8b68721e96a2 | |
| runs2/verdict_d2.json (as sealed) | | 96d9f78ccfd5 | target A INCONCLUSIVE |
| runs2_a1/verdict_d2_a1.json | | 7fe271f0671e | target A HOLD |
| runs2/rllbsc_1-5_k2_a1_cert.json | | 44dd72e88be9 | EXACT, replay PASS |
| k3lean/ChanD.lean | lean 011b7298f1 | 74a1c13e45ca | PASS (teeth control f716679dd6 fails as required) |

launch-check exited 0 on both bars. DESIGN-D.md dry-run lists only the gaps the bar closes.

## BAR-D per-item verdicts
- **Controls C0-C7: all PASS.**
  - Toys with hand counts 12/12.
  - Exact-Q one-unknown engine equals the modular count, 8/8.
  - Two msolve formulations agree, 20/20.
  - Singular engine equals msolve, 19/19.
  - Count >= degree, 30/30.
  - Degree is a sub-sum of the Frobenius orbit sizes, 20/20.
  - R2 by formula equals the generic-forms count, 20/20.
- **P1 HOLD:** R1s = deg K on 11/11 new-content cells.
- **P1impl HOLD:** 9/9 cells where one equation's degree already forces equality.
- **P1x HOLD:** 6/6 fresh dicode cells.
- **P3 HOLD:** degrees 16, 10, 7, 6, 10, 5 at eps = 3/11, 4/9, 7/12, 2/5, 2/7, 5/6, each EXACT with replay PASS.
- **NB PASS:** the null formula num + den of eps misses 6/6.
- **P2a PASS:** R2 >= R1s, 20/20.
- **P2b FAILED, as I had sealed I expected:** R2 = R1s in only 10/20.
- **P1full FAILED, as expected:** the count without symmetry reduction gives 7 drops and 3 walls.
- **STOP rule: CONTINUE** (Ising 2 and 3 both EQUAL).
- **NA FAIL:** removing one tied pair left the count unchanged on dicode 3/7, 1/10 and 2/9.
  - This was my error. The per-cell witness I sealed was "fewer unknowns", which shows the system changes, not that the count does.
  - The null system's equation degree (8, 9, 14, equal to the field degree) was already in the design table and I did not read it. Recorded as a slip on the ledger.

## Table
R1 is the full-space count. R2 is the toric (Kushnirenko) degree by the Gale formula. D1 is the count with the true forms and random constants. R3 applies to dicode order 1 only.

| cell | deg K | R1s | R1 full | R2 | D1 | R3 |
|---|---|---|---|---|---|---|
| Ising 1 | 1 | 1 | 2 | 1 | 1 | |
| Ising 2 | 7 | 7 | 14 | 7 | 7 | |
| Ising 3 | 25 | 25 | 74 | 73 | 25 | |
| Ising 4 | 25 | 25 | wall | 1016 | 50 | |
| trapdoor 1 | 1 | 1 | 2 | 1 | 1 | |
| trapdoor 2 | 13 | 13 | 26 | 13 | 13 | |
| trapdoor 3 | 44 | 44 | wall | 132 | 48 | |
| DEC(1/2) 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| DEC(1/2) 2 | 28 | 28 | wall | 48 | 28 | |
| DEC 3/7 | 8 | 8 | 8 | 10 | 8 | 8 |
| DEC 1/10 | 9 | 9 | 18 | 17 | 9 | 9 |
| DEC 5/8 | 5 | 5 | 10 | 5 | 5 | 5 |
| DEC 2/9 | 14 | 14 | 14 | 24 | 14 | 14 |
| RLL-BEC(1/2) 1 | 1 | 1 | 1 | 1 | 1 | |
| RLL-BEC(1/2) 2 | 11 | 11 | 11 | 12 | 11 | |
| RLL-BEC(1/2) 3 | 59 | 59 | 59 | 132 | 64 | |
| RLL-BEC(1/4) 1 | 3 | 3 | 3 | 3 | 3 | |
| RLL-BSC(1/4) 1 | 5 | 5 | 5 | 5 | 5 | |
| RLL-BSC(1/4) 2 | 48 | 48 | 48 | 90 | 54 | |
| RLL-BSC(1/5) 1 | 13 | 13 | 13 | 13 | 13 | |

Fresh dicode order-1 cells, certified in this bar:

| eps | deg K | R1s | R1 full | R3 |
|---|---|---|---|---|
| 3/11 | 16 | 16 | 16 | 16 |
| 4/9 | 10 | 10 | 10 | 10 |
| 7/12 | 7 | 7 | 14 | 7 |
| 2/5 | 6 | 6 | 6 | 6 |
| 2/7 | 10 | 10 | 10 | 10 |
| 5/6 | 5 | 5 | 10 | 5 |

Descriptive and disclosed before sealing, so not a prediction: g times deg K equals the known degree of a in 14/14 cells (g is the generator of the lattice masses).

## Second seal: prediction and certification
- **Target A, RLL-BSC(1/5) order 2.** Two earlier lane X runs were INCONCLUSIVE at cap 64.
  - From the float tight set (all 8 pairs) the count is N = 80; the null count is 84.
  - As sealed (digits 3000 then 6000, dmax 80) the builder ended INCONCLUSIVE on a digits limit. It found a degree-80 polynomial for its first entry and could not write the others.
  - Amendment 944607f831 raised the digits to 12000 and changed no threshold. It was sealed before its run, with my post hoc knowledge disclosed inside it.
  - Result: EXACT, field degree 80, replay PASS, U_2 = 0.228285681380926055563673007131060282181814446687714221604, in 519 s. The null's 84 is refuted.
  - Under the bar as sealed, target A is INCONCLUSIVE; the HOLD rests on the amendment. The digit tiers were my bar error (slip recorded).
- **Target B, Ising order 5: INCONCLUSIVE.** The symmetric system (8 unknowns, equation degrees up to 29) hit the 200 s wall at all three primes. No certification was attempted.
- **A procedural deviation to know about:** I stopped the count driver after B's primary count walled, so B's second-formulation and null runs never completed. The driver survived the stop and I killed its tree by my own PIDs.
- Trapdoor order 4 was not a target (the lane X builder crashed on it).

## Post hoc, unsealed
`posthoc/field_q.py` solves the tie system over Q with msolve (multi-modular lift with a probabilistic check, so not kernel-level proof).
- For all 17 multi-solution primary systems the eliminating polynomial has degree equal to the count and is irreducible over Q: 25, 25, 44, 28, 8, 9, 5, 14, 11, 59, 48 and 16, 10, 7, 6, 10, 5.
- The real optimum reproduces the certified ceilings.
- For target A: degree 80, irreducible, coefficients up to 1035 digits, U agreeing with the builder's Newton value to 4.7e-61. This took 5 s, where LLL recognition failed at 6000 digits.
- Consequence: the tie system hands over the field polynomial directly, with no recognition step.

## Wild card
Nothing rare; by the blind menu's own stop rule this is closed.
- Degree-7 field: discriminant -2^6 3^6 835207, where 835207 = 7^7 + 2^4 3^6 is the distance of 27/16 from the branch value of a^7/(1-a)^3. So it is a three-point-cover fibre, but at a generic point. Galois group S7.
- Degree 13: 2^12 3^12 5^12 times a 15-digit prime.
- Degrees 8, 9, 11, 13, 14, 25, 28, 44: full symmetric group by cycle types, with large stray primes.
- The run stopped at dicode 3/7 on a missing PARI data file and I relaunched it; the rerun covers the remaining cells, but its output file drops the first five rows (Ising 2 and 3, trapdoor 2 and 3, DEC(1/2) 2), whose results appear only in my session transcript, not in `wild/wild.json`.

## PROOF-D status (draft, one seat, unrefereed)
- **Theorem D1:** deg K <= R1s, deg Q(K, a) <= g R1s, and the symmetric version. Written before the seal.
- **Exact corollary:** on the eight one-unknown cells the equation is irreducible over Q (degrees 1, 7, 1, 13, 1, 3, 5, 13), so the bound is proved from the tied set alone.
- **Theorem D2 (dicode order 1, every rational eps):**
  - The optimum is mu(000) : mu(001) : mu(010) = 1 : 2r : 2r^2, with r the unique positive root of r^n (1+r)^m = (1+2r)^m. This is the lane X referee's closed form, now derived.
  - K = Q(r), so deg K <= n + |m|.
  - The derivation is an exact symbolic computation for general eps (`proof/dec_sym.py`, PASS). Uniqueness of r rests on an inequality checked in Lean.
  - Equality holds iff the root polynomial is irreducible. That is verified exactly for all 978 coprime pairs with n <= 40. It is **not proved in general**.
- **Against the ceiling:** a proved degree formula for one family is reached for denominators up to 40 and is conjectural beyond. Nothing is proved for orders >= 2.

## Curiosities (all UNTESTED)
1. Ising order 4: the symmetric system has 50 solutions with random constants and 25 with the true ones, which is exactly the order-3 count and field. The plateau shows up as a halving.
2. The true constants lose solutions in three more cells (trapdoor 3: 48 to 44; RLL-BEC 3: 64 to 59; RLL-BSC(1/4) 2: 54 to 48), yet the remainder is still one orbit.
3. Dicode full-space count is double R1s exactly when n - m is odd (1/10, 5/8, 7/12, 5/6), except at eps = 1/2.
4. For dicode with m < 0 the count does not notice whether the all-zeros loop is in the tied set; in the one m > 0 cell tested (5/8) it does.
5. Predicted and not checked: deg a = 25 x 80 = 2000 for target A.

## For the blind replicator (a different route)
Give it only this: for a channel and a tied pair set, write the KKT system of "maximise conditional output entropy plus a linear term over stationary laws on that pair set" in table-entry variables (row sums, stationarity, T Q(q) = Q(q,y), monomial tie equations). Restrict to bit-flip-symmetric laws where the channel has that symmetry. Count the solutions with all table entries non-zero.
- Use a different engine: Gröbner in table variables with Macaulay2 or Singular, or numerical homotopy with monodromy. Do not use my linear-form parametrisation.
- Outputs: 20 + 6 integers and the count for RLL-BSC(1/5) order 2.
- Forbidden: `degree/runs*`, `degree/posthoc`, `degree/dev`, both bars.
- State the conventions explicitly: dicode output is x_t - x_(t-1) with erasure probability eps; state is the last k+1 inputs; the trapdoor uses the collapsed chain.

## Referee items
1. Theorem D1 step (1): the sign and parity bookkeeping of the constants, and that the lattice is the right one.
2. The symmetric-subspace claim: that the optimum is symmetric, and that a critical point on the subspace is critical on the whole space.
3. Modular count against count over Q: bad primes, and whether the random linear form separates points. Also the status of msolve's rational lift.
4. Whether K = Q(table) equals Q(mu), i.e. the table map is injective on the solution set, beyond the cells where degrees force it.
5. Theorem D2 step 1: re-derive the two tie equations by hand. Step 3: the use of Proposition B with an empty dual check.
6. The irreducibility scan, and whether a general proof exists.
7. The amendment: is raising digits after the post hoc field computation clean, given N was fixed under the parent seal?
8. R2: the Gale formula and my reading of it as the Kushnirenko bound.
9. My selection of the nine "implied" cells.

## Housekeeping
- Logged to `<LAB>/LOG.md` (seals, settlements).
- Inbox posts: LESSON ec8ca863de (null witness must show the scored quantity changes) and one ENGINE post.
- Where-else pass is due on 41ee063577; I did not run it.
- Memory: Windows Python ran under memcap; WSL runs (msolve, Singular) capped their own address space at 8 GB instead, since the job object does not reach the WSL VM.
- Longest single run: 519 s.

Everything is in `<LAB>/degree/`; open `PROOF-D.md` first, then `BAR-D.md`, `BAR-D2.md`, `BAR-D2-amend1.md` and `DESIGN-D.md`.