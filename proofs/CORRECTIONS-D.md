# Corrections to the degree-rule drafts (28 November 2026)

Moki & Julio (AI-assisted) · version 1.1

## In plain words

The proof drafts and sealed files of the degree work are shipped exactly as our referees read them. The referees found a false sentence, an unsupported sentence and some loose wording. Sealed and hashed files are never edited, so the corrections are listed here instead. Each entry quotes the sentence, says what the evidence shows, and says what still stands.

## 1. PROOF-D.md, lines 124-125 (false for one cell)

Withdrawn: "and the real solution with positive table reproduces the certified ceiling to the digits printed (posthoc/q_*.json)", as far as it covers Ising order 4.

Evidence: `results/degree/posthoc/q_ising_k4_sym.json` has an empty list of "positive real solutions". The script `code/degree/posthoc/field_q.py` (line 56) keeps a real solution only if every primitive linear form is positive, but the forms are sign-normalised and the Ising order-4 optimum has two negative forms. The referee seat re-ran without the filter and obtained U = 0.5479934719401762779829624 at the right solution (referees/REFEREE-D-1.md, item 3; referees/code/degree/realsol.out). The correct filter is on the table entries. For the same reason "exactly one real solution has every form positive" (PROOF-D.md section 4 and BAR-D2-amend1.md, on the degree-80 cell) is not a valid test of uniqueness.

Still stands: the eliminating polynomials and their degrees; the agreement of the optimum with the certified ceiling on the other systems; nothing sealed depends on this unsealed section. The script is shipped unchanged, with the bug.

## 2. BAR-D2-amend1.md, lines 4-5 (unsupported)

Sentence: "after the builder had found an irreducible degree-80 polynomial for its first table entry at 5900 digits".

Evidence: the result file of that run (`results/degree/runs2/rllbsc_1-5_k2.json`) records `primitive_chain_degrees [80]` and two log lines "no integer polynomial of degree <= 80"; it does not show a found polynomial. The sentence is not supported by its own log (referee, item 7).

Still stands: the amendment's disclosure that a degree-80 polynomial had been seen in the unsealed exact solve, the amendment's scoring rule, and the result under it (EXACT, field degree 80, checker PASS).

## 3. PROOF-D.md, lines 23-25 (sign of the constant in Theorem D1)

The sentence "the sign bookkeeping (the parity form in L) makes the right side the same positive rational" is not an argument. Correct statement: for each circulation the constant of the binomial equation has sign

```math
\prod_i \mathrm{sign}\bigl(f_i(\mu)\bigr)^{E_i},
```

and the sign of each primitive form at the optimum is fixed by the model (it is the sign of the rational factor relating the form to a positive quantity). `code/degree/sysbuild.py` (lines 242-243) computes the sign by a different rule, which agrees with this one on every system run (in each of the 18 systems solved over the rationals one real solution reproduces the ceiling with residual below 1e-60, including Ising order 4, the only primary system with negative constants) but is not guaranteed to in general. The shipped file is the sealed instrument and is unchanged. Also: "the largest lattice" in that file's header is not proved to be the largest.

## 4. "The optimum is symmetric"

Read: "the optimal table is symmetric, and a symmetric optimal law exists". The optimal input law is determined only up to laws with the same output law; the referee seat found an asymmetric optimal law numerically.

## 5. How many cells support "count = degree"

REPORT-LANE-D.md and BAR-D2.md speak of 17 or of 20 + 6 cells. Independent multi-unknown tests are six (Ising 3, trapdoor 3, DEC(1/2) 2, RLL-BEC(1/2) 2 and 3, RLL-BSC(1/4) 2) plus the sealed prediction: 6 + 1. The dicode order-1 cells are implied by the root equation, the one-equation cells by the degree of that equation, and Ising 4 repeats the Ising 3 field.

## 6. PROOF-IRR.md and its controls

- The reduction quoted from REFEREE-D-1.md used "no root on the unit circle, so no reciprocal factor", which is not a valid inference; PROOF-IRR.md Lemma 2 replaces it (and says so).
- `irr_control.py` had a stale docstring sentence ("n = 2m is outside Theorem A unless m = 1"); corrected in the shipped copy (PATCHES.md).
- `code/irr/enum_teeth.out` lists leaves at m/n = 1/2. They are artefacts of running the general mode without the constraint n != 2m, a harmless superset, not extra solutions of the theorem's case.
- The seven-term branch of the search, which carries the proof for the first family, had no positive control. Three were added on the referee's request (`code/irr/run_all.sh`, outputs `enum_teeth7_*.out`; the referee's own runs are in referees/code/irr/).
- PROOF-IRR.md cites Ljunggren 1960 as "not opened"; it was opened afterwards (notes/PRIOR-ART.md), and Filaseta (1999), which the draft does not cite, is now credited.
- The Lean statements of ChanIrr.lean were compared with Lemma 2 by the referee seat; the Lean build itself was run by the proof seat only.

## 7. BAR-D.md, line 13

"(Theorem D1, PROOF-D.md, proved before the run)" reads: drafted before the run; refereed afterwards, correct with fixes (entry 3 above).
