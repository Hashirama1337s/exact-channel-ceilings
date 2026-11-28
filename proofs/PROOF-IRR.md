# PROOF-IRR: the dicode root polynomial is irreducible for every rational erasure rate

Status: PROOF DRAFT, one seat (proof seat), unrefereed. Computer-assisted in one step (Lemma 3, an exact finite
enumeration, 460 search nodes). Internal; nothing here is published, and no novelty is claimed (a prior-art scout is
running separately; the method is Ljunggren's classical device).

## In plain words

Think of a combination lock. The optimum of the dicode erasure channel at erasure rate eps is a number r that solves
one polynomial equation. "How complicated is r" means: what is the smallest whole-number equation r satisfies. The
lane had checked, case by case, that the obvious equation is already the smallest one for every denominator up to
80. Here that is proved for every rational eps at once.

The trick: if the equation could be split into two smaller ones, you could glue one piece to the mirror image of
the other and get a new polynomial with the same "fingerprint" (the same list of coefficient overlaps) as the
original. The original has only four terms with coefficients 1, 1, 2, 1, so the fingerprint is tiny, and a complete
search shows that the only polynomials with this fingerprint are the original and its mirror image. That forces one
piece to be its own mirror image, and that is ruled out because the equation has no solution on the unit circle.

## Statements

Notation. For integers 1 <= m < n put N = n + m and
      P_(m,n)(x) = x^(n+m) + x^n - 2 x^m - 1,        M_(m,n)(x) = x^(n+m) + x^n - x^m - 2.
For a polynomial q of degree d with q(0) != 0, q*(x) = x^d q(1/x) (the reciprocal polynomial).

**Theorem A.** For all integers 1 <= m < n (coprime or not), P_(m,n) and M_(m,n) are irreducible over Q.
(Steps: Lemmas 1, 2, 3. Lemma 3 is by exact enumeration: main mode for n != 2m, mode `--n2m` for n = 2m. Theorem B
only needs coprime pairs, where n = 2m means (m, n) = (1, 2), two cubics without rational roots.)

**Theorem B (degree formula).** Let eps be rational, 0 < eps < 1, and 2 eps - 1 = m/n in lowest terms (n >= 1).
Let r > 0 be the positive root of r^n (1+r)^m = (1+2r)^m (for m = -M < 0: r^n (1+2r)^M = (1+r)^M). Then
      [Q(r) : Q] = n + |m|,
and G_(m,n) (PROOF-D.md:79-80) is irreducible over Q. In terms of eps = p/q in lowest terms:
[Q(r) : Q] = 2 max(p, q - p) / gcd(q, 2).

Consequence for Theorem D2 of PROOF-D.md: item (c) holds with equality for every rational eps, and item (d) is no
longer limited to denominators up to 40. What Theorem B does NOT prove: that r is the optimum and K = Q(r); that is
Theorem D2 (a), (b) (PROOF-D.md:74-78, 86-105), used here as stated there and not re-proved.

## Sources

Outside sources. None is needed: every step is proved below or is a textbook fact.
- STANDARD, not opened: Gauss's lemma (a monic integer polynomial reducible over Q factors into monic integer
  polynomials); Rouche's theorem (used only in Remark 2, not in the proof).
- STANDARD, not opened: W. Ljunggren, "On the irreducibility of certain trinomials and quadrinomials", Math. Scand. 8
  (1960) 65-70, is where the device of Lemma 1 comes from (named in REFEREE-D-1.md:58 as SNIPPET only). I did not
  open it. Lemma 1 is proved in full below, so nothing rests on the citation. W. H. Mills, Math. Scand. 57 (1985),
  not opened: the exceptional polynomial x^8 + x^7 + x - 1 used as a teeth control is verified here by exact
  factorisation (irr_control_120_17.out, line (C)), not taken from the paper.
Lab results used.
- PROOF-D.md:74-80 (Theorem D2 (a)-(c)): the root equation and K = Q(r). Used only to connect Theorem B to the channel.
- REFEREE-D-1.md:56 (the substitution w = r^a s^b). Re-derived independently in Step 1; it is correct.
- REFEREE-D-1.md:57 ("no root on the unit circle, so no cyclotomic or reciprocal factor"). The first half is
  correct (Lean, below). The inference is NOT valid as written: a self-reciprocal factor has roots in pairs
  alpha, 1/alpha that need not lie on the unit circle. Lemma 2 supplies the missing step (f + f* is a binomial
  times a monomial, so a common root of f and f* does lie on the unit circle).

## Changes to the plan ("now make it better")

1. For m < 0 I use the monic form M_(m,n)(w) = w^(n+M) + w^n - w^M - 2 (the referee's 2w^(n+M) + w^n - w^M - 1 with
   w -> 1/w). Its end coefficients 1 and 2 use up 5 of the norm 7, so the comparison polynomial k has exactly four
   terms and the case is short enough to do by hand (Lemma 3, M family).
2. The unit-circle argument alone does not exclude a self-reciprocal factor (see Sources); Lemma 2 fixes that.
3. For m > 0 the comparison polynomial can have 7 terms with coefficients +-1 (1 + 1 + 5 ones). I did not
   case-bash this by hand: the search is written as an exact, exhaustive branch-and-cut over linear conditions with
   REAL exponents, so one run of 460 nodes covers every (m, n) at once; no bound on m, n and no factorisation
   enters the proof.
4. Newton polygons, Capelli and reductions mod 2 or 3 were considered and not needed. (For M_(m,n) the 2-adic
   Newton polygon has one segment of slope -1/m and length m, so any factorisation is "degree >= m with constant
   term +-2" times "constant term +-1"; this is weaker than Theorem A and is not used.)
5. Coprimality is not needed for Theorem A, which gave a free control: non-coprime pairs must be irreducible too
   (checked, see Controls).

## Step 1. Reduction of G to a quadrinomial (referee's substitution, re-derived)

**Lemma 0.** Let m != 0, gcd(m, n) = 1, n > |m| >= 1, and r > 0 the root of Theorem B. Put s = (1+2r)/(1+r) > 0.
Then there is a real w > 0 with r = w^m, s = w^n and Q(w) = Q(r); w is a root of P_(m,n) if m > 0 and of
M_(|m|,n) if m < 0. Hence [Q(r) : Q] <= n + |m|, with equality if that quadrinomial is irreducible; and then
G_(m,n) is irreducible.

Proof. In both sign cases the root equation reads r^n = s^m (m > 0: divide by (1+r)^m; m = -M: r^n = ((1+r)/(1+2r))^M
= s^(-M)). Choose integers a, b with am + bn = 1 and put w = r^a s^b, a positive real number in Q(r). Then
w^m = r^(am) s^(bm) = r^(am) r^(bn) = r and w^n = r^(an) s^(bn) = s^(am) s^(bn) = s. So r is in Q(w) and
Q(w) = Q(r). The identity s (1 + r) = 1 + 2r becomes w^n (1 + w^m) = 1 + 2 w^m. For m > 0 this is P_(m,n)(w) = 0.
For m = -M multiply by w^M: w^n (w^M + 1) = w^M + 2, i.e. M_(M,n)(w) = 0. Both are monic of degree n + |m|. If the
quadrinomial is irreducible it is the minimal polynomial of w, so [Q(r) : Q] = [Q(w) : Q] = n + |m|. G_(m,n) has
degree n + |m| (leading coefficient 1 for m > 0 and 2^M for m < 0, since n > |m|) and has r as a root, so it is a
rational multiple of the minimal polynomial of r, hence irreducible. QED

The case m = 0 (eps = 1/2, n = 1): the equation is r = 1, degree 1 = n + |m|.
The eps form: with eps = p/q in lowest terms, 2 eps - 1 = (2p - q)/q. If q is odd this is in lowest terms and
n + |m| = q + |2p - q| = 2 max(p, q - p). If q is even, p is odd, (2p - q)/q = (p - q/2)/(q/2) in lowest terms and
n + |m| = q/2 + |p - q/2| = max(p, q - p). (This is the pattern the blind seat reported from six values,
BLIND-D-1.md:102.)

## Step 2. Three lemmas

Let f be P_(m,n) or M_(m,n), N = n + m.
      P: f = x^N + x^n - 2 x^m - 1,   f* = 1 + x^m - 2 x^n - x^N,   sum of squared coefficients 7, f(0) = -1.
      M: f = x^N + x^n - x^m - 2,     f* = 1 + x^m - x^n - 2 x^N,   sum of squared coefficients 7, f(0) = -2.

**Lemma 1 (Ljunggren's device).** Suppose f = g h with g, h in Z[x] of degree >= 1. Put k = g h*. Then
k is in Z[x], deg k = N, k(0) != 0, and k k* = f f*. Writing k = sum k_i x^i and A_k(d) = sum_i k_i k_(i+d):
A_k(d) = A_f(d) for every d >= 0; in particular sum k_i^2 = 7 and k_0 k_N = f(0).

Proof. h(0) != 0 because f(0) != 0, so deg h* = deg h and h*(0) is the leading coefficient of h; hence deg k = N and
k(0) != 0. k* = x^N k(1/x) = g* h, so k k* = g h g* h* = f f*. For any q of degree N with q(0) != 0,
q(x) q*(x) = x^N q(x) q(1/x), whose coefficient at x^(N+d) is A_q(d). QED

**Lemma 2 (no common root).** f and f* have no common root in C.

Proof. P family: f + f* = -(x^n + x^m) = -x^m (x^(n-m) + 1). A common root alpha is non-zero (f(0) = -1), so
alpha^(n-m) = -1 and |alpha| = 1. M family: f + f* = -(x^N + 1), so alpha^N = -1 and |alpha| = 1. On the unit
circle, with u = alpha^m, |u| = 1: f(alpha) = 0 reads alpha^n (1 + u) = 1 + 2u (P) or alpha^n (1 + u) = 2 + u (M), so
|1 + u| = |1 + 2u| resp. |1 + u| = |2 + u|. But |1 + 2u|^2 - |1 + u|^2 = |2 + u|^2 - |1 + u|^2 = 3 + 2 Re u >= 1.
Contradiction. Kernel-checked: Lean 4 + Mathlib, k3lean/ChanIrr.lean, theorems chanirr_no_common_root_P
(hypotheses 0 < m < n) and chanirr_no_common_root_M (0 < n), see "Lean" below. QED

**Lemma 3 (the fingerprint determines the polynomial).** Let 0 < m < n be integers and let k in Z[x] have degree N,
k(0) != 0 and A_k(d) = A_f(d) for all d >= 0. Then k is one of f, -f, f*, -f*.

Proof. The fingerprint of f. A_f(N) = f(0), A_f(0) = 7, and for 0 < d < N, when n != 2m (so that 0 < m < n < N and
m, n, n - m are distinct):
      P:  A_f(m) = 3,  A_f(n) = -3,  A_f(n-m) = -2,  zero elsewhere;
      M:  A_f(m) = 3,  A_f(n) = -3,  A_f(n-m) = -1,  zero elsewhere.
(From the six pairs of terms: differences N-n = m, N-m = n, n-m, n, m with products of coefficients.) For n = 2m
the differences m and n - m coincide: P: A_f(m) = 1, A_f(n) = -3; M: A_f(m) = 2, A_f(n) = -3.

M family, n != 2m, by hand. k_0 k_N = -2 and sum k_i^2 = 7 leave 2 = 1 + 1 for the other coefficients:
k = a x^N + alpha x^p + beta x^q + b with 0 < q < p < N, ab = -2, alpha, beta in {1, -1}. Replacing k by -k, a > 0.
The five pairs other than (0, N) have (difference: weight)
      N-p: a alpha,   N-q: a beta,   p-q: alpha beta,   p: b alpha,   q: b beta,
with absolute weights summing to 7 (two weights +-2, three weights +-1). The fingerprint has
|3| + |-3| + |-1| = 7, so no cancellation can occur: the pairs group as {+2, +1} at difference m, {-2, -1} at
difference n and one -1 at n - m; in particular the two weights of absolute value 2 have opposite signs, so
beta = -alpha.
 (i) a = 2, b = -1. The +-2 weights sit at N-p < N-q. The +2 is at m and the -2 at n > m, so 2 alpha = 2 at
 N - p = m and 2 beta = -2 at N - q = n: p = n, q = m, alpha = 1, beta = -1, k = 2x^N + x^n - x^m - 1 = -f*.
 (ii) a = 1, b = -2. The +-2 weights sit at q < p, so -2 alpha = -2 at p = n and -2 beta = 2 at q = m:
 k = x^N + x^n - x^m - 2 = f.
Both are consistent with the remaining three pairs. So k is +-f or +-f*. (The script reproduces this: enum_M.out.)

P family (and both families for n = 2m), by exact enumeration. Here k_0 k_N = -1 and the other coefficients
have squares summing to 5 = 4 + 1 = 1 + 1 + 1 + 1 + 1, so k has four terms (middle coefficients +-2, +-1 in either
order) or seven terms (all +-1): 8 + 32 = 40 coefficient vectors up to an overall sign. For each vector the unknowns
are the exponents 0 = p_0 < p_1 < ... < p_(t-1) = N. The script lj_enum.py treats p_i, m, n as REAL unknowns and
uses only these necessary conditions:
 (a) Pairs i < j are ordered by dominance ((i,j) dominates (i',j') if i <= i' and j >= j'); a dominated pair has a
 strictly smaller difference p_j - p_i. So among the pairs not yet accounted for, the set A of pairs attaining the
 largest difference is a non-empty subset of the dominance-maximal ones.
 (b) The weight of A, sum k_i k_j, is A_f at that difference: either 0, and then the pairs of A share one
 difference; or the value at one of m, n, n-m not used so far, and then every pair of A has that difference.
 (c) Each choice in (a), (b) adds linear equations in (p_1, ..., p_(t-2), m, n). The branch is cut when these
 equations, together with 0 < p_1 < ... < p_(t-2) < m + n, 0 < m < n and "the class just removed is larger than the
 other dominance-maximal pairs", have no real solution. This is decided by Fourier-Motzkin elimination in exact
 integer arithmetic.
The search branches over every subset A and every admissible role in (b), so every k satisfying the hypotheses
lies in a surviving leaf. Result (enum_P.out; full decision log tree_P.txt, 1618 lines): 460 nodes, 1198 cuts, and
exactly two leaves, both with four terms and with positions forced to p_1 = m, p_2 = n:
      k = x^N + x^n - 2x^m - 1 = f      and      k = x^N + 2x^n - x^m - 1 = -f*.
No seven-term vector survives. For n = 2m (the equation n = 2m added at the root and the merged fingerprint used):
enum_P_n2m.out and enum_M_n2m.out, again exactly f and -f*. QED

The first two levels of the seven-term search, by hand, to show what the script does: with k_6 = 1, k_0 = -1, the
largest difference below N is max(N - p_1, p_5), carried by the pairs (1,6), (0,5) only. A single pair has weight
+-1, which is neither 0 nor a fingerprint value, so N - p_1 = p_5 and the two weights k_1 - k_5 sum to 0 (the sum
-2 would be the difference n - m, impossible before the larger difference n has appeared): p_5 = N - p_1,
k_5 = k_1. Next come the pairs (2,6), (0,4), (1,5) with weights k_2, -k_4, +1; the three cannot give -3, so two of
them cancel; and so on. The script carries this to the end in every branch.

## Step 3. Proof of Theorem A and Theorem B

Theorem A. Let f be P_(m,n) or M_(m,n) and suppose f = g h over Q with both degrees >= 1. f is monic, so by
Gauss's lemma g, h can be taken in Z[x]. By Lemma 1, k = g h* satisfies the hypotheses of Lemma 3, so k = +-f or
k = +-f*. If k = +-f = +-g h then h* = +-h. If k = +-f* = +-g* h* then g = +-g*. Either way f has a factor q of degree
>= 1 with q* = +-q. Let alpha be a root of q; alpha != 0, and q*(alpha) = alpha^(deg q) q(1/alpha) = 0, so 1/alpha
is a root of q, hence of f, hence alpha is a root of f*. So alpha is a common root of f and f*, contradicting
Lemma 2. QED

Theorem B. m = 0 is direct (Step 1). For m != 0, n > |m| >= 1 and gcd(|m|, n) = 1; by Theorem A the quadrinomial of
Lemma 0 is irreducible, and Lemma 0 gives [Q(r) : Q] = n + |m| and the irreducibility of G_(m,n). QED

Remark 1 (what is computer-assisted). Theorem B for m < 0 (eps < 1/2) uses no computer beyond the Lean check:
Lemma 3 for the M family with n != 2m is the hand argument above, and n = 2m with gcd = 1 is the cubic
x^3 + x^2 - x - 2 (values at 1, -1, 2, -2: -1, -1, 8, -4; no rational root). For m > 0 (eps > 1/2) the proof
rests on the enumeration of Lemma 3 (and for (1, 2) on the cubic x^3 + x^2 - 2x - 1, values at 1, -1: -1, 1).

Remark 2 (independent proof for m = 1, P family; not used). On |x| = 1, |x^N + x^n| = |1 + x^m| < |1 + 2x^m|, so by
Rouche P_(m,n) has as many roots in the open unit disc as 2x^m + 1, namely m, and none on the circle. For m = 1
there is one root inside; a factorisation into monic integer polynomials with constant terms +-1 would need a root
inside the disc in each factor. So P_(1,n) is irreducible (eps = (n+1)/(2n)) without Lemma 3.

## Controls (not evidence for the theorem; the proof does not use them)

- Teeth for the enumeration engine: on the family x^(n+m) + x^n + x^m - 1 it must find Mills' exceptional case.
  It does: enum_teeth.out lists a leaf m/n = 1/7 besides f and f* (x^8 + x^7 + x - 1 =
  (x^2+1)(x^3+x^2-1)(x^3-x+1), exact factorisation in irr_control_120_17.out). So the engine can return something
  other than "+-f, +-f*".
- Second cutting rule: `--weakcut` cuts only when an equation forces two neighbouring exponents together and tests
  the inequalities at the leaves only (3746 nodes for P). Same two leaves (enum_P_weak.out, enum_M_weak.out).
- Brute force, independent code path (irr_control.py part B): for all 118 polynomials P_(m,n), M_(m,n) with
  n != 2m and n + m <= 17, every integer vector of degree N with sum of squares 7 was tested for the fingerprint:
  only f and -f* (up to sign), no violation. Part C: the same brute force on x^8 + x^7 + x - 1 finds two further
  solutions (teeth).
- Exact factorisation scan (part A, python-flint 0.9.0), every pair 1 <= m < n <= 120, coprime or not:
  7080 P and 7080 M with n != 2m, all irreducible; the 60 pairs n = 2m, all irreducible; G_(m,n) and G_(-m,n)
  for the 4384 coprime pairs, all irreducible. 61.8 s.

## Lean

k3lean/ChanIrr.lean (Lean 4 + Mathlib; `lab.py lean`, tag IRR): PASS, check id 23a7673d26, sha256
f35b873ca748df8e, 6 theorems, axioms propext, Classical.choice, Quot.sound only. The Lean statements have not yet
been compared with this text by a second seat (lean-check skill, step 5).
Theorems: chanirr_norm_P, chanirr_norm_M (|1+u| < |1+2u|, |1+u| < |2+u| for |u| = 1), chanirr_no_unit_root_P / _M
(no root on the unit circle, any natural exponents), chanirr_no_common_root_P / _M (Lemma 2).
Not in Lean: Lemma 0, Lemma 1, Lemma 3 (the enumeration is Python with exact integer arithmetic), Gauss's lemma.
Teeth: ChanIrrTeeth.lean repeats the proof of chanirr_norm_P with the coefficient 2 replaced by 1 (a false
statement); `lab.py lean` must FAIL on it. Result: FAIL as required (check id 8388de06d9,
"linarith failed to find a contradiction"; lean_teeth.out).

## What is classical and what is this lane's

Classical: Gauss's lemma; Ljunggren's device k = g h* and the comparison of k k* with f f* (1960; here with
coefficient norm 7 instead of 4); Rouche. This lane's work: the reduction of the dicode root equation to these two
quadrinomial families (referee seat, REFEREE-D-1.md:56, verified here), Lemma 2 for them, and the exhaustive
real-exponent enumeration for norm 7. Whether these quadrinomials are covered by a published theorem is the
prior-art scout's question; nothing here says they are not.

## Open / not proved here

- Nothing is open in Theorem B as stated. It is a one-seat draft: Lemma 3 (P family) stands on one script, checked
  by a second cutting rule and by brute force up to degree 17, not by a second seat.
- Theorem B is about r only. "K = Q(r) and r is the optimum" is Theorem D2 (a), (b), with its own status.
- Orders k >= 2 and other channels: untouched.

## Files and hashes (<LAB>/degree/irr/; sha256, first 16 hex; full list SHA256SUMS.txt)

- lj_enum.py 1a5ab9566ff3e33d (the enumeration engine); run_all.sh 3da9d6c1e078c430
- enum_P.out c3aaf7ca7ece02bc, enum_P.json 6c1c9dbc02f06e70, tree_P.txt 471ffba863c3e908 (Lemma 3, P family)
- enum_M.out e322871ce05cc817, enum_M.json e5fbf4603ef06e18, tree_M.txt e667fe45eab0f395 (M family, cross-check of the hand proof)
- enum_P_n2m.out 64c5ce21ffb80175, enum_M_n2m.out 935d2dd0ae3648de (n = 2m)
- enum_P_weak.out d54599b280c396ad, enum_M_weak.out a3133a9693e4eda2, enum_teeth.out 3f2617b84af1c589 (controls)
- irr_control.py e90b9c13ec81d6b1, irr_control_120_17.out fccd219a0bcfda9c (controls A, B, C)
- <LEAN>/k3lean/ChanIrr.lean f35b873ca748df8e (lean check 23a7673d26 PASS);
  ChanIrrTeeth.lean 576aecbfadde561c (must fail; result in lean_teeth.out)
Regenerate: `bash run_all.sh` (under 10 s), `irr_control.py 120 17` (about 75 s). The .out files print a run time,
so their hashes change from run to run; lj_enum.py, the leaf lines and tree_P.txt do not.
