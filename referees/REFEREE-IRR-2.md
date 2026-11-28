> Saved by the lead from the hand-back (seat 04fa493f, 2026-11-28). The text below is the seat's report verbatim.

# REFEREE-IRR-2 / RELEASE REFEREE round 1 (seat referee-8): exact-channel-ceilings staged v1.1

No Write of a report file was attempted. Scratch: `<lab>/seats/referee-8/`. Repo not edited. Not blind: I saw every target. Tricks checked: none needed (longest run 275 s).

## In plain words
The irreducibility proof holds. I rebuilt its key step (Lemma 3) with a third, different method and got the same answer: only the polynomial and its mirror image share the fingerprint, in both families, including n = 2m. The dicode optimum (Theorem D2) also checks out by hand and numerically at six erasure rates. The release is not ready as staged: the checksum manifest is stale for README.md, and several sentences claim more than the result files show, chiefly "count = degree in every cell", which is true only for the symmetric system. All fixes are text or regeneration; no number is wrong.

## PART 1: verdicts on the proof

| Item | Verdict |
|---|---|
| Lemma 0 (reduction, eps formula, G) | CORRECT |
| Lemma 1 (Ljunggren device) | CORRECT |
| Lemma 2 (no common root) + Lean statements | CORRECT (Lean not rebuilt by me) |
| Lemma 3, M family by hand | CORRECT |
| Lemma 3, P family 4-term by hand | CORRECT |
| Lemma 3, P family 7-term and n = 2m (computer) | CORRECT |
| Theorems A, B | CORRECT |
| Theorem D2 (a)-(c) | CORRECT |
| Prior-art wording (Fried-Schinzel, FFK, SSS) | CORRECT WITH FIXES |

**Lemma 0, by hand.** r^n = s^m in both sign cases; with am + bn = 1, w = r^a s^b gives w^m = r, w^n = s; s(1+r) = 1+2r gives P for m > 0 and M_(M,n) after multiplying by w^M. Degree of G is n + |m| with leading coefficient 1 or 2^M. The eps form checks in both parities of q, and against all 13 certified dicode degrees.

**Lemma 2, by hand.** f + f* = -x^m(x^(n-m) + 1) for P and -(x^N + 1) for M, so a common root has modulus 1; there |1+2u|^2 - |1+u|^2 = |2+u|^2 - |1+u|^2 = 3 + 2 Re u >= 1. `lean/ChanIrr.lean:72-100` states exactly this.

**Lemma 3, hand parts.** Fingerprints recomputed from the six term pairs: P gives A(m) = 3, A(n) = -3, A(n-m) = -2; M gives 3, -3, -1; for n = 2m, 1 and 2 at m. M family: weights 2+2+1+1+1 = 7 = 3+3+1, no cancellation, giving exactly f and -f*. P 4-term: weights 8 = 3+3+2, no cancellation; of the four sign cases two force q > p; the others are f and -f*.

**Lemma 3, own machine check.** `r8_minfirst.py` with driver `r8_fast.py` shares no code with lj_enum.py or the SMT check.
- Formulation: classes of equal exponent difference are peeled from the smallest difference upward (the proof seat works from the largest down). Exponents are real unknowns.
- Each node is an exact LP in my own Fraction simplex. Every answer is certified: a feasible point is re-checked on the raw constraints, an infeasible node by an exact Farkas vector.

| Run | Vectors | Nodes | Leaves | LP calls (feasible / Farkas) | Time |
|---|---|---|---|---|---|
| P, n < 2m | 40 | 13134 | 2 | 61038 (13136 / 47902) | 275.1 s |
| P, n > 2m | 40 | 7028 | 2 | 43978 (7030 / 36948) | 209.6 s |
| P, n = 2m | 40 | 6218 | 2 | 42114 (6220 / 35894) | 150.1 s |
| M, n < 2m and n > 2m | 8 | 36 and 30 | 2 and 2 | 116 (70 / 46) | 0.3 s |
| M, n = 2m | 8 | 20 | 2 | 44 (22 / 22) | 0.0 s |

Every leaf is ±f or ±f* with positions forced to p_1 = m, p_2 = n. No seven-term leaf.

Teeth:
- Shape (1,1,1,-1): my engine returns Mills' exception at m/n = 1/7, positions (0,4,6,8)/7 and (0,2,4,8)/7, the same two k as irr_control part (C).
- Shape (1,1,2,-1), n > 2m: it returns the seven-term leaf k = (-1,-1,1,-1,-1,-1,1) at m/n = 1/4, the same leaf lj_enum lists. This run hit my 560 s wall after 21 of 40 vectors (exit 143), so it is a positive control only, not a full enumeration.

**Theorem D2.** Step 2 derivative re-derived (h' = 1/r - theta/((1+r)(1+2r)) > 0). Step 3 is sound: a critical point on the symmetric subspace is critical on the whole space by flip invariance. Own check `r8_d2.py`: SLSQP over all stationary 3-window laws, no symmetry assumed, at eps = 3/11, 7/12, 3/13, 4/7, 9/10, 1/3 (last three POST HOC, unsealed).
- The claimed law attains the maximum; the worst gap is 2.1e-10, solver tolerance, at 3/11.
- T(0|-1) = (1-eps)/(1+r) to 12 digits.
- The closed form agrees with the three certificates to my 40-digit working precision.
- `dec_sym.py` reran: SYMBOLIC CHECK PASS.

**Sources.**
- OPENED (page image rendered from the lab's PDF), Fried-Schinzel 1972, p. 154, Theorem 2: "Lq(x) is reducible if and only if either q(x) can be divided into two parts which have a non-reciprocal common factor or it can be represented in one of the forms (1) ... or finally m = vm1, n = vn1, p = vp1, m1 < C(a, b, c, d) = exp2(3·2^(a²+b²+c²+d²+2) log(a²+b²+c²+d²)) and L(ax^m1 + bx^n1 + cx^p1 + d) is reducible."
  - Weaker reading than the release's paraphrase: the last clause is not "below a constant degree". It says q = q1(x^v) with q1 reducible of degree below C. That settles large degree only for coprime exponents (v = 1), which is all Theorem B needs.
- OPENED (page image), Ljunggren 1960, p. 65: "e1, e2, e3, take the values ±1."
- OPENED (lab text extraction, lines 176-181), Sawin-Shusterman-Stoll arXiv:1803.10811, Theorem 1.6: "... and that (c, d) is robust in the sense of Definition 4.2. Then we can take N0 ≤ (1 + deg c + deg d) 2^(‖c‖+‖d‖)".
- OPENED as restated (lab text of arXiv:2209.08449, lines 318-327), FFK: "n ≥ max{2 × 5^(2N-1), 2 max{deg f, deg g}(5^(N-1) + 1/4)}".
- SNIPPET, Filaseta 1999 (grep lines 34-38, 106-107). Mills 1985: not opened.

