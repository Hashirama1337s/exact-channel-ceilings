# BAR-D: a degree rule for the exact channel ceilings (lane D), sealed before any solution count of a real cell

Lane lead: lane D. Design: DESIGN-D.md (dry-run: only the gaps this bar closes). Gate: release-exact/PRIOR-ART-GAMES.md
section (b), verdict PARTIAL: "degree = number of complex critical points" is the maximum-likelihood-degree /
algebraic-degree-of-optimisation frame (arXiv:math/0406533, arXiv:math/0611562, arXiv:1703.02251). Nothing in this
bar is claimed as new; what the gate did not find (search floor) is a degree formula for channel dual ceilings.

## In plain words

Analogy: a lock with several pins. The best order-k prediction table sits where a fixed set of round trips all cost
the same. Those ties are polynomial equations with rational coefficients. They have finitely many complex solutions;
the true table is one, its algebraic conjugates are others. So the degree of the number field holding the table is at
most the number of solutions (Theorem D1, PROOF-D.md, proved before the run), and it equals that number exactly when
all solutions form one family (one Galois orbit). We count the solutions from the channel and the tied set alone, on
the 20 certified cells, and ask: is the count the degree? Separately we test a hand rule for the dicode erasure
channel at order 1 on six erasure rates that have no certificate yet.

## Objects (defined in sysbuild.py; no free numbers)

SYSTEM(P), R1(P), the lattice L0 and g: sysbuild.py:5-24. SYSTEM_s(P) and R1s(P): the same on the subspace fixed by the
model's bit-flip symmetry, when the model has it and P is invariant; otherwise R1s = R1. The PRIMARY system of a cell is
SYSTEM_s when the symmetry exists, else SYSTEM. P = the certificate's tight set (= its support in all 20 cells).
R2(P): r2_d.py:4-6 (degree of the lattice ideal of the tie exponents of the primary system: the count for generic
linear forms and generic constants; Kushnirenko). D1 (descriptive): the count with the true forms and random constants.
R3: for the dicode erasure channel at order 1 with 2 eps - 1 = m/n in lowest terms, deg K = n + |m| (verdict_d.py:22-24).

Counts are taken modulo three primes (536870909, 536870879, 536870869) with msolve; a count is conclusive only if all
three agree. They are modular evidence for the count over Q, not a proof; the exact-Q engine covers one-unknown systems.

## Outcomes per cell

EQUAL: count = deg K (one Galois orbit). DROP: count > deg K (the bound holds; the solutions split into several
orbits: the channel's constants are special; this is a result, not an instrument failure). VIOLATION: count < deg K
(contradicts Theorem D1: instrument or proof is wrong). INCONCLUSIVE: a wall, cap, prime disagreement or missing
file. Caps are instrument limits and never score FAILED.

## Comparators (sealed here; the scorer carries the same table)

Field degrees deg K (from the certificates): Ising 1, 7, 25, 25 (orders 1-4); trapdoor 1, 13, 44 (1-3); DEC(1/2) 1, 28
(1-2); DEC order 1 at eps 3/7, 1/10, 5/8, 2/9: 8, 9, 5, 14; RLL-BEC(1/2) 1, 11, 59 (1-3); RLL-BEC(1/4) order 1: 3;
RLL-BSC(1/4) 5, 48 (1-2); RLL-BSC(1/5) order 1: 13.
R3 predictions at the fresh eps (R3 value; NULL-B value): 3/11 (16; 14), 4/9 (10; 13), 7/12 (7; 19), 2/5 (6; 7),
2/7 (10; 9), 5/6 (5; 11).
Toys (hand counts): toy1 2, toy2 1, toy3 6, toy4 no solution, toy5 infinitely many; R2 toy1 2, toy3 6.

## Controls (instrument; each can fail)

- C0: toys through msolve (both formulations), r2_d and uni_d give the hand counts; toy4 EMPTY; toy5 POSDIM.
- C1: exact-Q one-unknown engine (uni_d.py) = modular count on every system with one unknown (all, at least 6).
- C2: msolve formulations "one" and "inv" agree on the primary systems (all, at least 15).
- C3: Singular engine (count_d.py) = msolve on systems with at most two unknowns (all that finish, at least 5).
- C4: count >= deg K on every conclusive system (Theorem D1; a VIOLATION anywhere fails it).
- C5: deg K is a sub-sum of the Frobenius orbit sizes of the primary system at each of the three primes.
- C6: R2 by the Gale formula = count with random forms and constants, wherever the latter finishes (all, at least 5).
- C7: 20 cells built; certificate degrees equal the table above; tight = support; certified T symmetric where used.

## Predictions

- P1 (NEW CONTENT, 11 cells: Ising 3, 4; trapdoor 3; DEC(1/2) 2; DEC 3/7, 1/10, 5/8, 2/9; RLL-BEC(1/2) 2, 3;
  RLL-BSC(1/4) 2): the primary count R1s equals deg K in every cell. HOLD: no DROP, no VIOLATION, at least 9 EQUAL.
  FAILED: any DROP or VIOLATION (each DROP is reported as its own outcome with its orbit sizes). Otherwise INCONCLUSIVE.
- P1impl (IMPLIED, 9 cells: Ising 1, 2; trapdoor 1, 2; DEC(1/2) 1; RLL-BEC(1/2) 1; RLL-BEC(1/4) 1; RLL-BSC(1/4) 1;
  RLL-BSC(1/5) 1): EQUAL. These follow from Theorem D1 and the degree of one equation; they test the instrument only.
- P1full (secondary): the full-space count R1 equals deg K on all 20 cells. My expectation: FAILED on symmetric channels
  (asymmetric solutions exist); trapdoor 3 and Ising 4 probably INCONCLUSIVE (wall). HOLD needs 14 EQUAL and no DROP.
- P1x (NEW CONTENT, uncertified cells): R1s = deg K on the six fresh DEC cells, deg K from the certificate built in
  this run. HOLD: at least 4 EQUAL, no DROP or VIOLATION.
- P2a: R2 >= R1s wherever both are known (at least 15 cells). P2b (question, sealed expectation FAILED): R2 = R1s
  in every cell. P2b is reported and does not enter the overall verdict.
- P3 (NEW CONTENT): at eps = 3/11, 4/9, 7/12, 2/5, 2/7, 5/6 the builder xexact3 (dmax 64, digits 600 then 3000,
  600 s cap) returns an EXACT certificate that replays PASS, and its field degree is 16, 10, 7, 6, 10, 5. HOLD: at
  least 4 conclusive and all conclusive ones match. FAILED: any EXACT cell with another degree. A cell that is not EXACT
  within the caps is INCONCLUSIVE.
- Nulls. NA: on every cell with deg K > 1 and a NULL-A system, removing one tied pair (and its mirror) changes the
  primary count (or makes the system positive-dimensional). PASS: no NOT REFUTED, at least 10 REFUTED.
  NB: the formula num(eps) + den(eps) misses the certified degree at every conclusive fresh eps.
- STOP RULE: if the primary outcome at Ising order 2 or 3 is not EQUAL, the R1/R2 line stops (no second seal from R1)
  and is reported; R3 is scored regardless.
- Baseline (incumbent, descriptive): the release's calibrated band 2^k - 1 <= deg <= n_T 2^(k+1).

Overall: HOLD iff all controls PASS and P1, P1x, P2a, P3 hold and NA, NB pass. A failed control voids the items that
depend on it only (C1-C3, C6 are engine cross-checks; C4, C5 guard P1; C0, C7 guard everything).

Descriptive only (reported, not scored): D1; g R1s against the known degree of a; orbit sizes; multiplicities; timings.

## Disclosed before sealing (doctrine #127; seat folders swept)

1. Structure of every system (unknowns, equation degrees, g, symmetry) was read: DESIGN-D.md section 7. From it, EQUAL
   on the nine implied cells was visible, which is why they are not scored as new content. Bezout numbers of the
   new-content cells were visible too (e.g. RLL-BEC(1/2) 2: 12 against 11; DEC 3/7: 10 against 8).
2. g times deg K = known deg a in all 14 cells with a printed deg a: seen, hence descriptive.
3. The first draft of the lattice produced a degree-6 equation for RLL-BEC(1/4) order 1 (deg K 3); the lattice
   definition was corrected to L0 before any count (DESIGN-D.md section 2).
4. Blind rehearsal: timings and salted hashes of counts only. Through equal hashes I know that the two msolve
   formulations agree on four symmetric systems, that Singular agrees with msolve on RLL-BSC(1/4) 2, and that
   R1s(Ising 4) = R1s(Ising 3). No count value was seen.
5. Wild card (unsealed): discriminants and Galois groups of the certified fields (wild/); nothing that bears on counts.
6. eps = 1/3 and 9/10: the lead checked the closed form's VALUE there (LOOT-X.md:13), not the degree; both are excluded
   anyway. eps = 3/4 was dropped because the atlas holds float certificates there. No degree at any fresh eps is on
   file in CHANNELS/ (grep of the project for the six cell names and for solution-count words, 2026-11-28).
7. The symmetric-subspace system became primary after the full trapdoor 3 system hit the wall in rehearsal; it is also
   the smaller canonical system (DESIGN-D.md section 8, item 3).

## Seal fields
formula_ref: <LAB>/degree/sysbuild.py:5-24, <LAB>/degree/r2_d.py:4-6, <LAB>/degree/verdict_d.py:22-29, <LAB>/exact/PROOF-X.md:53-68
calibrated_on: 3b1161c2a9 (BAR-X3 certificates: the tight sets and field degrees used as comparators)
depends_on: 3b1161c2a9
null_not_symmetry: NULL-A deletes a tied pair, which removes one unknown and one equation of the system (witness J(P') < J(P) per cell in runs/build.json), not a relabelling; NULL-B reads eps where R3 reads 2 eps - 1, and the two integers differ at all six fresh eps (values printed above)
target_form: integers. P1/P1x: count = deg K exactly; P3: field degree = 16, 10, 7, 6, 10, 5 exactly; P2a: R2 >= R1s
parameters: eps = 3/11, 4/9, 7/12, 2/5, 2/7, 5/6 (fresh), 3/7, 1/10, 5/8, 2/9, 1/2 (certified); k = 1, 2, 3, 4; channels = Ising, trapdoor, DEC, RLL-BEC(1/2, 1/4), RLL-BSC(1/4, 1/5)
instruments: <LAB>/degree/sysbuild.py, <LAB>/degree/mcount_d.py, <LAB>/degree/count_d.py, <LAB>/degree/r2_d.py, <LAB>/degree/uni_d.py, <LAB>/degree/build_d.py, <LAB>/degree/run_d.sh, <LAB>/exact/x3/xexact3.py, <LAB>/exact/x3/xmodel3.py, <LAB>/exact/x3/replay_x3.py, <LAB>/exact/xmodel.py
tolerances: none - integer counts; walls 100 s per prime (rehearsal: primary systems under 1 s), xexact3 cap 600 s with dmax 64 against a largest predicted degree of 16
incumbent: the release's calibrated band 2^k - 1 <= deg <= n_T 2^(k+1) (an interval, not derived)
baseline: Bezout number of the primary system (product of the tie-equation degrees), read at design time
ceiling: EQUAL on all 11 new-content cells and all six fresh cells, R3 exact on six fresh eps; a proved formula for one family is the raid's ceiling and is not reached by this bar alone
toy_model: toy1-toy5 (hand counts 2, 1, 6, none, infinitely many) through the same counter; the nine implied cells
runtime: controls about 1 minute; main under 15 minutes (two full systems may spend 300 s each at the wall); fresh about 3 minutes
