# proofs/

Moki & Julio (AI-assisted) · version 1.0

## In plain words

These are the proof drafts exactly as our referee seats read them, so that the referee reports in `referees/` can be checked against the text they judged. They are working notes, not polished papers, and they were written before the reports: where a report asked for a fix, the fix is applied in `paper.md`, not here. Nothing in this folder is peer reviewed.

| file | what it is | referee report | verdict |
|---|---|---|---|
| `PROOF-X.md` | Theorem A (algebraic ceilings), Proposition B (the certificate), C (field rule), D (plateau criterion) | `referees/REFEREE-X-1.md` | A, B, C: correct with fixes |
| `PROOF-ICF.md` | Ising channel: the loop lemma, the limit, the low-order exact forms, the tie | `referees/REFEREE-ICF-1.md` | correct, or correct with fixes |
| `ERROR-LEMMA-ISING.md`, `NODE-B-ISING.md` | the rounding-error bound of the Ising floor, and the coding step that makes the computed quantity a floor on capacity | `referees/REFEREE-ISLB1.md` | correct, or correct with fixes |

## Fixes asked for by the referees, and where they are applied

`PROOF-X.md` (report `REFEREE-X-1.md`):

1. Theorem A, fix (a): let the integer N also clear the denominators of the noise exponents, so the set S is defined over the rationals. Applied: paper.md, Section 2, step (3).
2. Theorem A, fix (b): remark (iii) cited the wrong theorem and said "in general". With $`p^p(1-p)^{1-p} = (1-p)(p/(1-p))^p`$ the Gelfond-Schneider theorem gives transcendence for every algebraic irrational p. Applied: paper.md, Section 2, remark (iii).
3. Theorem A, fix (c): the title said "finite-state channels"; the setting covers input-driven channels and the trapdoor collapsed chain, and the trapdoor value is the optimum of the collapsed relaxation. Applied: the scope sentences of README.md and paper.md.
4. Proposition B: state the two hypotheses the programs enforce (H1: the table is defined on every context any step uses; H2: every context has positive mass), and replace the appeal to strong duality on the lower side by weak duality. Applied: paper.md, Section 3.
5. Certificates must be replayable from stored data. Applied: the sealed run X3 and `code/replay_x3.py`.
6. The "beyond reach" definition was false for one cell. Applied: `bars/RETRACT-X-1.md`; paper.md, Section 4, last note.
7. Two summary sentences mixed post hoc cells in without a label; status "cert, sealed run" should read "certified; bar VOID". Applied: the status column of the results table.
8. The evidence for "the field of a equals the field of the table" is three non-trivial sealed cells, not six. Applied: paper.md, Proposition C(i).

`PROOF-ICF.md` (report `REFEREE-ICF-1.md`):

1. Lemma 1: "if", not "if and only if" (tied steps with zero mass exist). Applied: README.md and paper.md say "whenever the loop is in the tied set".
2. Lemma 2 and Proposition 1 depend on a strong-duality fact not yet refereed for general k. Applied: paper.md, Section 5.4, states the dependency.
3. Order 2: derive $`T(0 \mid 01) = 1/4`$ from the conditional law, and note that the referee's cycle enumeration proves the value by weak duality alone. Applied: paper.md, Section 5.2.
4. "Each finite-order ceiling is algebraic" was shown only for orders up to 4 in that draft. Applied: Theorem A.
5. "Has no reason to recur" is opinion. Applied: removed; paper.md says we have no structural reason for the tie.
6. Items of the sealed test that could not have failed (P3, the downward half of N1, N2b) are controls. Applied: paper.md, Section 7.
7. The result file `results/icf/result_icf_main.json` records the hash of the first runner, while the amended runner produced it (a one-line bug in the amended runner). Not fixed in the file, which is shipped as produced; stated here.

Still owed, and said so in paper.md, Section 9: a second referee round on the fixed text; a second exact implementation of the tie; a Lean build by a second seat.

## Added in version 1.1

| file | what it is | referee report | verdict |
|---|---|---|---|
| `PROOF-D.md` | Theorem D1 (degree bound from the tie system), Theorem D2 (dicode order 1: optimum, field, degree bound), sealed results | `referees/REFEREE-D-1.md` | D1 correct with fixes; D2 correct |
| `PROOF-IRR.md` | irreducibility of the two quadrinomial families; the dicode degree formula for every rational erasure rate | `referees/REFEREE-IRR-1.md`, `referees/REFEREE-IRR-2.md` | correct, twice (one control gap, since closed) |
| `CORRECTIONS-D.md` | dated corrections to sentences in the two drafts and in one sealed amendment | new | - |

The drafts are shipped as the referees read them; `CORRECTIONS-D.md` lists what is wrong or stale in them. PROOF-IRR.md still says "unrefereed" and "a prior-art scout is running" in its header; both are superseded by the report and by notes/PRIOR-ART.md.
