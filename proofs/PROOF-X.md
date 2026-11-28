# PROOF-X: low-order dual ceilings of finite-state channels are algebraic; exact certificates; what predicts their shape

Status: PROOF DRAFT, one seat (lane lead), unrefereed. Nothing here is published. Novelty wording: pending referee;
gate PRIOR-ART-X.md: the cycle-metric dual bound is Thangaraj arXiv:1609.00189 (TAKEN, method source); an informal
remark there that "an algebraic characterization is possible" for discrete channels (PARTIAL); trapdoor order 1 and
RLL-BEC order 1 closed forms are published (controls). Sealed data: BAR-X 6f42977e2e (VOID as sealed; its exact cells
stand as measured), BAR-X2 7b2ee0a667 (FAILED: reach). POST HOC items are labelled. Sources: STANDARD = textbook fact,
not opened by this seat.

## Setting (one object for all channels; xmodel.py)

A finite control problem with RATIONAL data: states W, pairs (w, a), transition law P(w' | w, a) in Q, and for an
order-k test law T (T(. | q) a law on the outputs reachable after context q, entries in (0,1], an entry equal to 1 only
when it is the only reachable one) the reward

    G_T(w, a) = sum_(q,y) c_(w,a)(q, y) (-log2 T(y | q)) + sum_r d_(w,a)(r) log2 r,

with weights c, d >= 0 rational, sum_(q,y) c = 1, r rational in (0,1). Input-driven channels (Ising, DEC, RLL-BEC,
RLL-BSC): state = last k+1 inputs, action = next input, deterministic transition, G = f_T of atlas_verify_ub.py:11-14;
the second sum is -H(Y_t given x_(t-1), x_t). Trapdoor: the collapsed chain of PROOF-COLLAPSE.md:112-116; the second
sum is -(probability that input and state differ). mmc(T) := min over (rho, h) with G_T(w,a) + (P_a h)(w) - h(w) <= rho
for all pairs; U_k := inf_T mmc(T). C <= mmc(T) for every T is the published certificates' theorem (not re-proved here).

Fact F (LP duality for average reward, STANDARD): mmc(T) = max over stationary occupation laws mu (mu >= 0, mass 1,
sum_a mu(w', a) = sum_(w,a) mu(w,a) P(w' | w,a)) of <mu, G_T>. The feasible set is a polytope with rational vertices.

## Theorem A (algebraicity, no finiteness hypothesis)

If all channel probabilities are rational, then for every k the number A_k := 2^(-U_k) is a real algebraic number.
Consequently U_k = -log2 A_k is the logarithm of an algebraic number.

Proof. Let V be the finite set of vertices of the occupation polytope. For v in V,
2^(-<v, G_T>) = kappa_v prod_(q,y) T(y|q)^(e_v(q,y)), with e_v(q,y) = sum v(w,a) c_(w,a)(q,y) >= 0 rational and
kappa_v = prod_r r^(-sum v d(r)) a positive real algebraic number (a rational power of a positive rational). By Fact F,
A_k = sup over T of phi(T), phi(T) = min_(v in V) kappa_v prod T^(e_v). Let N clear all denominators of the e_v. Then
S = {(T, s): T in the open product of simplices, s > 0, s^N <= kappa_v^N prod T^(N e_v) for all v} is a semialgebraic
set defined by polynomial inequalities with real algebraic coefficients, and A_k = sup {s : (T, s) in S}. The
projection of S to the s-axis is semialgebraic and defined over the real algebraic numbers (Tarski-Seidenberg over the
real closed field of real algebraic numbers, STANDARD); such a subset of the line is a finite union of points and
intervals with real algebraic endpoints. Its supremum is finite (0 < A_k <= 1 because U_k >= C >= 0) and is one of
those endpoints. QED

Remarks. (i) No uniqueness, no "finitely many KKT solutions", no support hypothesis is needed (this removes the
caveat in PROOF-ICF.md:80). (ii) Erasure and flip entropies do NOT make the ceiling "log-mixed": they enter through
kappa_v, e.g. 2^(-h(eps)) = eps^eps (1-eps)^(1-eps), algebraic for rational eps (2^-1 at eps = 1/2; 3^(3/4)/4 at
eps = 1/4, degree 4). What they do is raise the degree of A_k above the degree of the field of T (Proposition C).
(iii) The hypothesis is sharp in kind: with an irrational channel probability the exponents e_v are irrational and the
argument fails; already for a memoryless BSC(p), 2^(-C) = (1/2) p^(-p) (1-p)^(-(1-p)), which for algebraic irrational p
is transcendental in general by Baker's theorem (STANDARD, not opened; not claimed for every p). So a transcendental
ceiling exists only off the rational parameter points; none of the lab's certified channels is such a point.
(iv) U_k itself is transcendental unless A_k is a rational power of 2 (Gelfond-Schneider, STANDARD).

## Proposition B (the exact certificate; xexact.py:11-22)

Let K be a real number field and suppose: (T) T has entries in K, rows summing to 1, entries in (0,1]; (I) for a
rational basis lambda_j of the signed stationary vectors supported on a set S_c of pairs, the numbers
X_j = prod T^(m E_j) prod r^(-m d_j) in K satisfy X_j^(s_0) = X_0^(s_j) (s_j = sum lambda_j, s_0 > 0); put
a := X_0^(1/(m s_0)), rho := -log2 a; (D) with h any solution of the equalities G_T + P h - h = rho on S_c, the strict
inequality G_T + P h - h < rho holds on every other pair; (P) there is mu >= 0 supported in S_c, stationary, of mass 1,
whose output law has conditional T (T(y|q) Q_mu(q) = Q_mu(q,y) for all reachable (q,y)). Then U_k = rho exactly.

Proof. (I) says <lambda_j, G_T - rho> = 0 for every j: taking log2 of X_j^(s_0) = X_0^(s_j) gives
s_0 <lambda_j, G_T> = s_j <lambda_0, G_T>, and rho = <lambda_0, G_T>/s_0 by definition of a. The linear system
"G_T + P h - h = rho on S_c" in h is solvable iff its right side is orthogonal to the left null space of the matrix
(P - I) restricted to S_c, which is spanned by the lambda_j: so h exists, and with (D), mmc(T) <= rho, hence
U_k <= rho. For the other direction, mu is a real combination of the lambda_j, so <mu, G_T> = rho <mu, 1> = rho; and by
(P) the cross-entropy term of <mu, G_T> is the conditional output entropy of mu, so for every test law T',
<mu, G_T'> >= <mu, G_T> (Gibbs), hence mmc(T') >= rho for all T' by Fact F, i.e. U_k >= rho. QED

In the runs, (T), (P), (I) are exact computations in K = Q[x]/(m) (python-flint), positivity and (D) are ball
inequalities at the isolated real root. The float solve, the Newton iteration and the LLL recognition only PROPOSE
(K, T); they are not trusted. Minimal polynomial of a: g(X_0) = 0 checked in K, a is a root of g(x^M), and the other
irreducible factors of g(x^M) are ball-certified nonzero at a.

## Proposition C (field rule)

(i) If a pair that is a self-loop with a deterministic output (reward -log2 of one table entry) is in S_c, then
a equals that table entry, so a lies in the field K_T of the test law (Lemma 1 of PROOF-ICF; holds for Ising and
trapdoor loops). (ii) In general only a^M lies in K_T, M = m s_0, so deg a <= M deg K_T.
Observed (exact cells): in all six cells with a deterministic loop (Ising 1-4, trapdoor 1-2; trapdoor 3 POST HOC)
Q(a) = K_T. In all five noisy-constant cells a is NOT in K_T and deg a = M' deg K_T with M' = 4, 8, 16, 8, 4
(RLL-BEC(1/2) orders 1, 2; RLL-BEC(1/4) order 1; RLL-BSC(1/4) order 1; DEC(1/2) order 1). That Q(a) = K_T in the loop
case is an OBSERVATION, not a theorem (nothing forces the other entries into Q(a)).

## Proposition D (plateau criterion, any channel of the setting)

U_(k+1) <= U_k (an order-k table is an order-(k+1) table; for the trapdoor chain a longer delay only removes
policies). U_(k+1) = U_k iff the lifted optimal table T'(y | q') = T(y | last k symbols of q') admits an order-(k+1)
occupation law with conditional output law T' (Proposition B at order k+1 with the same a). Exact instance: Ising
order 4, certified here directly at order 4 over the same degree-25 field (control K4; a different route from the
lift test of REFEREE-ICF-1). No structural reason for the tie is proved; see "open" below.

## What the exact table shows (RESULT-X.md) and what rule survives

1. Algebraic: always (Theorem A); no counterexample at rational parameters, erasure channels included.
2. Shape at the lowest orders: binomial or radical equations whose constants are products n^n:
   Ising: a = 2(1-a); 2^4 a^7 = 3^3 (1-a)^3. Trapdoor: a = 2(1-a); 2^16 a^13 = 3^3 5^5 (1-a)^5.
   DEC(1/2): 7 a^4 = 1. RLL-BEC(1/2): 3 a^4 = 1 (published). From order 3 on (Ising 25, trapdoor 44 POST HOC) and for
   the erasure/flip channels from order 2 on (RLL-BEC(1/2): field degree 11) the polynomials are dense.
3. Fields: Proposition C.
4. Supports: erasure channels use every allowed pair at every order tested (interior optimum); coin channels (Ising,
   trapdoor) and the flip channel use a strict subset; the support is NOT stable in the channel parameter
   (Ising(1/4), order 2: 10 pairs; Ising(1/2): 6).
5. Plateaus: exactly one in the whole table (Ising, 3 = 4); none in floats for orders <= 8 (Ising, trapdoor,
   RLL-BSC(1/4)), <= 7 (RLL-BEC(1/2)), <= 4 (DEC(1/2)).

Open (not proved, not claimed): a rule for the degrees (the sealed band rule 2^k - 1 <= deg <= n_T 2^(k+1) is
consistent with 1, 7, 25 and 13, 44 but is calibrated, not derived); why Q(a) = K_T in the loop case; why the Ising
tie occurs at 3 = 4 and nowhere else; the exact forms beyond degree 64.

## Lean (finite steps only)

k3lean/ChanX.lean (ledger de6e852c58, PASS; teeth control ChanXTeeth.lean fails as required): root brackets for
trapdoor order 2 (with uniqueness on [0,1]), DEC(1/2) order 1, RLL-BEC(1/2) order 1, RLL-BSC(1/4) order 1; Ising
order 2 is k3lean/IcfA2.lean (890a465cc8). Lean checks the brackets as written, not that U_k is -log2 of the root.
