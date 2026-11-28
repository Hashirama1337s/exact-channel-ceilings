> Saved by the lead from the hand-back (seat 673be34b, 2026-11-28). The text below is the seat's report verbatim.

# REFEREE-IRR-1 (seat referee-7) - PROOF-IRR.md, Theorems A and B

No report file written (seats may not); this message is the full report. I did not see a sealed BAR for this vector (none in `degree/irr/`), so there is nothing to score "as sealed".

## In plain words
The proof holds. I rebuilt the key step (Lemma 3) with my own code in a different formulation and got the same answer: the only polynomials with the same fingerprint as f are f and -f* (up to sign), for every 0 < m < n including n = 2m. The reduction, the Ljunggren device, the no-common-root lemma and the final argument are all correct as written. I found no missed branch. What remains is paperwork: one missing control in the seat's package, one stale docstring, an uncited method paper, and the prior-art gate, which had not landed when I finished.

## Verdicts

| # | Item | Verdict |
|---|------|---------|
| 1 | Lemma 0 (reduction, degree bookkeeping, G) | CORRECT |
| 2 | Lemma 1 (Ljunggren device) | CORRECT |
| 3 | Lemma 2 + Lean statement match | CORRECT (Lean not re-run by me) |
| 4 | Lemma 3 (key step) | CORRECT WITH FIXES (control gap only) |
| 5 | Theorem A conclusion; Theorem B | CORRECT |
| 6 | Controls | CORRECT WITH FIXES |
| 7 | Prior art | UNSUPPORTED (gate file absent); one citation fix |

### 1. Lemma 0 - CORRECT
- Re-derived by hand: r^n = s^m in both sign cases; w^m = r, w^n = s; s(1+r) = 1+2r gives P for m > 0 and, after multiplying by w^M, M_(M,n) for m = -M.
- Exact check (sympy resultants): Res_w(P(w), x - w^m) and Res_w(M(w), x w^M - 1) are constant multiples of G for all coprime pairs n <= 8: 42 checks, 0 failures.
- G(0) = -1, so G is primitive; the leading 2^M causes no content issue.
- eps formula 2 max(p, q-p)/gcd(q,2): 489 values with q <= 40, 0 failures.
- Nit: "since n > |m|" (PROOF-IRR.md:87) is not needed for the degree; n >= 1 suffices.

### 2. Lemma 1 - CORRECT
k* = g* h needs h** = h, i.e. h(0) != 0, which is stated. The coefficient of x^(N+d) in q q* is A_q(d). k_0 k_N = f(0) because f is monic.

### 3. Lemma 2 and Lean - CORRECT
- f + f* = -x^m(x^(n-m) + 1) for P and -(x^N + 1) for M; |1+2u|^2 - |1+u|^2 = |2+u|^2 - |1+u|^2 = 3 + 2 Re u >= 1. All verified by hand.
- ChanIrr.lean (sha f35b873ca748df8e, matches) states exactly Lemma 2: P with 0 < m < n, M with 0 < n; f and f* are typed correctly. This closes the "not yet compared by a second seat" note at PROOF-IRR.md:212-213.
- I did not rebuild Lean (the logged run peaked at 8.85 GB); the PASS id 23a7673d26 is taken from the seat.
- The seat's correction of the earlier referee's inference (REFEREE-D-1.md:57) is right: a self-reciprocal factor need not have roots on the unit circle.

### 4. Lemma 3 - CORRECT WITH FIXES
Independent reproduction; none of it imports lj_enum.py. Files are in `<LAB>/seats/referee-7/`.

**(a) SMT formulation (`ref_smt.py`).** One linear-real-arithmetic formula per coefficient vector, decided by an exact SMT solver (z3-solver 5.4.1.0, installed into `pylib/` in my folder only; log `pip_install.log`). Real exponents, m = 1 by scaling, n > m free, and no n != 2m split: the right-hand side is f's own autocorrelation written with if-then-else, so every coincidence ratio is covered in one run.
- P (`smt_P.out`): 40 vectors (4-term: 8, 7-term: 32). With the cell p1 = m, p2 = n excluded for the f and -f* vectors, all 40 are UNSAT. "RESULT: ONLY f AND MIRROR", 2.5 s.
- M (`smt_M.out`): 8 vectors, all UNSAT.
- Positive control (`smt_*_noexcl.out`): without the exclusion, f and -f* are found, including at n/m = 2.

**(b) Hand proofs.**
- M family: the seat's hand proof is correct. The absolute weights sum to 7 = |3| + |-3| + |-1|, so no cancellation.
- P family, 4-term vectors: the same counting works and the seat did not use it. Absolute weights 2+1+2+2+1 = 8 = 3+3+2, so no cancellation; I get exactly f and -f* by hand. Only the 32 seven-term vectors truly need the computer.

**(c) Integer brute force (`ref_brute.py`, `brute_30.out`).** All N = m+n <= 30, 38,164,000 candidates, 48.5 s.
- P: 210 polynomials (10 with n = 2m), exactly f and -f* in 210, violations 0.
- M: the same, 210 / 210 / 0.
- The seat's own brute force stopped at N <= 17.

**Coefficient-vector list.** Complete: 5 = 4+1 = 1+1+1+1+1 and 2 = 1+1 are the only decompositions into nonzero squares. My generator gives 40 (P) and 8 (M), as the seat's does.

**Soundness of the seat's method.** I read it and found no hole: the top class is the full class and is dominance-maximal; only necessary conditions are used; the homogeneous strict Fourier-Motzkin step is right.

**Printed numbers recomputed.** 460 nodes, 1198 cuts, tree_P.txt 1618 lines, 118, 7080 and 4384 all match.

**Fix (control gap).** The seat's teeth (`enum_teeth.out`) exercise only 4-term vectors. The 7-term branch, which carries the whole P proof, had no positive control. I supplied one from neighbouring shapes where my brute force finds 7-term solutions:

| Shape (cN, cn, cm, c0) | 7-term solution at m/n | Integer instance |
|---|---|---|
| (1, 1, 2, -1) | 1/4 | (2, 8) |
| (1, -1, 2, -1) | 2/7 | (2, 7) |
| (1, 1, 2, 1) | 3/5 | (3, 5) |

My SMT and the seat's lj_enum.py both return exactly these 7-term leaves (`smt_teeth7_*.out`, `seat_enum_teeth7_*.out`). Add these three runs to run_all.sh and to the Controls section.

### 5. Theorems A and B - CORRECT
- k = ±f gives h* = ±h; k = ±f* gives g = ±g*. A root alpha of a factor q with q* = ±q is a common root of f and f*, contradicting Lemma 2.
- Gauss's lemma applies because P and M are monic.
- The cubic values in Remark 1 are right. The Rouche argument in Remark 2 is right (not used).
- Theorem B inherits "r is the optimum, K = Q(r)" from Theorem D2 (a), (b). The text says so; keep that sentence in any summary.

### 6. Controls - CORRECT WITH FIXES
- Own factorisation (`ref_factor.py 60`, `factor_60.out`, python-flint 0.9.0, 5.0 s), all 1 <= m < n <= 60 with n = 2m included: P 1770, M 1770, non-monic 2w^(n+M)+w^n-w^M-1 1770, G+ 1101, G- 1101; reducible: none.
- Teeth: x^8+x^7+x-1 = (x^2+1)(x^3+x^2-1)(x^3-x+1).
- My SMT on the teeth family (1,1,1,-1) finds the exception at n/m = 7, positions 0,4,6,8 and 0,2,4,8 (`smt_teeth.out`), the same two k as the seat's part (C).
- Fix 1: the irr_control.py docstring (lines 5-6) says "n = 2m is outside Theorem A unless m = 1". That is stale; Theorem A now includes n = 2m.
- Fix 2: enum_teeth.out lists "m/n = 1/2" leaves. These are artefacts of running the n != 2m targets without that constraint (harmless superset); say so, or add the constraint.

### 7. Prior art - UNSUPPORTED
- `PRIOR-ART-IRR.md` did not exist when I finished, and I ran no web gate of my own.
- From the scout's local texts in `irr/src/`:
  - OPENED (txt), Finch-Jones, Integers 6 (2006) A16, abstract: "let ε, γ, δ ∈ {-1, 1}. We give necessary and sufficient conditions ... for the irreducibility of f(x) = x^a + ... " - coefficients ±1 only, so it does not cover the coefficient 2. (The authors are Finch and Jones, not "Jakobson" as in the brief and REFEREE-D-1.)
  - OPENED (txt), Filaseta, "On the factorization of polynomials with small Euclidean norm" (1999), intro p. 2-3: "We will be interested in showing how to classify all polynomials f(x) ... with a fixed value of the Euclidean norm ... for which the non-reciprocal part of f(x) is irreducible ... we base our approach on the work of Ljunggren". So the method for fixed norm is published. PROOF-IRR.md does not cite it; add it under "classical".
  - Ljunggren 1960: `ljunggren_1960.txt` is 6 bytes, so NOT OPENED.
  - Fried-Schinzel, "Reducibility of quadrinomials", Acta Arith. 21 (1972): cited in the scout's sources, NOT OPENED. It is the most likely place for a covering general theorem.
- I found no statement of Theorem A in what I opened. That is a floor, not a gate.

## What blocks release
Nothing blocks the mathematics. Before any "new" wording or release:
1. The prior-art gate file, with Fried-Schinzel 1972 and the Schinzel/Filaseta framework checked, plus Zenodo.
2. The 7-term teeth added to the package.
3. The Filaseta 1999 citation and the docstring fix.

Best honest status line: **PROVED (computer-assisted, refereed once; Lemma 3 reproduced by an independent SMT formulation, by hand for all 4-term cases, and by brute force to degree 30; Lean covers Lemma 2 only; novelty not claimed, gate pending).**

## Single next strike
Have the scout open Fried-Schinzel 1972 and Filaseta 1999 section 3 and decide whether Theorem A is a stated corollary or a new worked instance. That decides the wording of the result and nothing else.

tricks checked: none needed (no run over 10 minutes; longest 48.5 s).

Files are in `<LAB>/seats/referee-7/`:
- ref_smt.py (sha256 first 16: fc66d1f0417b42f1)
- ref_brute.py (d87c84223ce45513)
- ref_factor.py (966681b57a918ed6)
- smt_P.out, smt_M.out, smt_P_noexcl.out, smt_M_noexcl.out
- smt_teeth.out, smt_teeth7_*.out, seat_enum_teeth7_*.out
- brute_16.out, brute_30.out
- factor_60.out
- pip_install.log