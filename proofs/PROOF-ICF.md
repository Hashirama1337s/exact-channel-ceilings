# PROOF-ICF: what "C_Ising = -log2 q*" says, and exact forms of the low-order ceilings

Status: PROOF DRAFT, one seat (lane lead), unrefereed. Nothing here is published. Novelty wording: pending gate/referee
(PRIOR-ART-ICF.md: tail identity PARTIAL, the k = 3 case is implied by arXiv:1911.02113 Theorem 8). Sealed data:
BAR-ICF d038d90400, result_icf_main.json. Sources: DESIGN-ISING.md F1-F3 (lab, AI-refereed CWF for F1, F2, C2; F3 "to
referee"); arXiv:1911.02113 (OPENED, lab copy TRAPDOOR/src/arxiv-1911.02113.txt:483-496); convex duality and
max-mean-cycle LP duality: STANDARD, not opened.

## Setting

Ising channel: y_t = x_t if x_t = x_{t-1}, else a fair coin. For an order-k output test law T (T(. given q) a law on
{0,1} for every q in {0,1}^k, all entries in (0,1)) and an input window w = (x_{t-k-1}, ..., x_t) put

    g_T(w) = - sum_y P(y_{t-k..t} given w) log2 T(y_t given y_{t-k..t-1}) - 1[x_t != x_{t-1}].

The windows are the edges of the de Bruijn graph on (k+1)-windows; mmc(T) is the maximal mean of g_T over its cycles;
U_k = min_T mmc(T). Facts used: (F2/C2) C <= mmc(T) for every T; (F3) U_k = max over shift-invariant laws nu on
(k+2)-windows of F_k(nu) = H_nu(Y_t given Y_{t-k..t-1}) - nu(x_t != x_{t-1}).

## Lemma 1 (loop lemma)

For every T: -log2 T(1 given 1^k) <= mmc(T) and -log2 T(0 given 0^k) <= mmc(T). If (T*, nu*) is an optimal pair of
order k (T* attains U_k, nu* attains max F_k) and nu*(1^(k+2)) > 0, then T*(1 given 1^k) = 2^(-U_k).

Proof. The window 1^(k+2) is a self-loop at the node 1^(k+1). Under it the outputs are all ones with probability one and
there is no switch, so g_T(1^(k+2)) = -log2 T(1 given 1^k); a self-loop is a cycle of length one, which gives the
inequality. For the equality: mmc(T*) = min over (rho, h) with rho + h(prev w) - h(next w) >= g_T*(w) for all w (LP dual
of the max-mean-cycle problem), and <g_T*, nu> <= mmc(T*) for every shift-invariant nu. F_k(nu*) <= <g_T*, nu*>
(cross-entropy is at least entropy) and F_k(nu*) = U_k = mmc(T*), so <g_T*, nu*> = mmc(T*), and summing the Bellman
inequalities against nu* (the h terms cancel by shift invariance) shows every window with nu*(w) > 0 is tight. For the
loop, tightness reads -log2 T*(1 given 1^k) = U_k (h cancels on a self-loop). QED

Remarks. (i) Nothing in the proof uses the Ising channel beyond "the constant input has a deterministic constant
output": the same statement holds for any channel with that property (sealed test P4: Ising(p = 0.3); the lab's
trapdoor identity, seats/dots-trapdoor.md:49-59, is the same lemma). When the constant input is noisy the statement
becomes "the loop reward equals U_k" (sealed N2, N2b). (ii) The hypothesis nu*(1^(k+2)) > 0 is NOT proved for general k.
It is observed: the loop is tight in every banked certificate k = 1..12 (builder print, ub/cert_ising_ub.py:107), and at
k = 1, 2, 3 the exact optimal laws put mass 1/6, 0.19446..., 0.10136... on each constant window (result files).
If the two loops are deleted from the graph the identity fails (sealed N3). (iii) The identity is necessary, not
sufficient, for optimality: lowering T(1 given 1^k) makes the loop the maximal cycle and keeps the identity at a worse
bound (sealed N1).

## Lemma 2 (limit)

lim_k U_k = C.

Proof. U_k >= C for all k (F2/C2) and U_k is non-increasing (an order-k law is an order-(k+1) law). Let nu_k attain
U_k and let P_k be any stationary process with (k+2)-window law nu_k (for instance its Markov extension). Along a
subsequence P_k converges weakly to a stationary P (compactness on {0,1}^Z). For fixed j and k >= j,
F_j(P_k) >= F_k(P_k) = U_k (conditioning on fewer outputs increases entropy), and F_j is continuous in the finite window
law, so F_j(P) >= lim U_k for every j. Letting j -> infinity, the information rate of P is
lim_j F_j(P) >= lim U_k. The Ising channel is indecomposable (the state is the last input), so C is the supremum of
information rates of stationary inputs (STANDARD: Gallager 1968 Sec. 4.6 / Feinstein; not opened), hence C >= lim U_k.
QED (the step "C = sup over stationary inputs of lim_j F_j" should be checked by the referee against an opened source.)

## Proposition 1 (what the conjecture says)

If the support hypothesis H_k: "some optimal order-k law charges the all-ones window" holds for infinitely many k, then

    C_Ising = lim_k -log2 T_k*(1 given 1^k),

i.e. C = -log2 q* with q* the limiting run-continuation probability of the optimal order-k output laws.
With the certified window 0.544311327267 <= C <= 0.544624982255 this gives 0.6855695... <= q* <= 0.6857186... (digits in
RESULT-ICF.md). Proof: Lemma 1 + Lemma 2.

Status of conjecture 4(b): it is Lemma 1 (complementary slackness on one particular cycle). It is true at every order
where the loop is active and it does not determine C: q* is defined through the optimiser, and the same identity holds
for other channels. It is one of infinitely many KKT equalities (one per cycle in the support). **It is not a closed
form**, and no closed form for C follows from it. What it does give: a free diagnostic for certificates, and (below) the
fact that each finite-order ceiling is -log2 of an algebraic number.

## Proposition 2 (finite orders are algebraic)

Fix k and an optimal pair (T, nu) with potential h and value U_k; put a = 2^(-U_k). The KKT conditions are:
(E1) for every tight window w: g_T(w) + h(next w) - h(prev w) = U_k; (E2) nu is a shift-invariant probability law
supported on tight windows; (E3) T(y given q) Q_nu(q) = Q_nu(q y), where Q_nu is the output block law, linear in nu with
dyadic coefficients. Eliminating h from (E1) (sum around each cycle of the tight graph) gives, for a cycle c of length n
with s switches,  prod over table entries of T(y given q)^(e_c(q,y)) = a^n 2^(-s) ... with dyadic exponents e_c(q,y)
(sums of window-to-output probabilities). Raising to a power of two clears the exponents. So (T, nu, a) solves a system
of polynomial equations with integer coefficients; whenever that system has finitely many solutions, a and all table
entries are algebraic numbers.

## Proposition 3 (orders 1, 2, 3)

- Order 1: support = the two loops and the period-4 cycle 0011. Loop: a = T(0 given 0). Cycle 0011: its four windows
  give 4 a^2 (1-a)^2 = a^4, i.e. a = 2/3. U_1 = log2(3/2) (the known value; 1911.02113 Theorem 7 gives the same number
  for the trapdoor channel, and the lab's k = 1 certificate for Ising).
- Order 2: support = the two loops and the cycle 0011 again (the window 0100 is tight with zero mass). With
  a = T(0 given 00), b = T(0 given 01): loop a = 2^(-U_2); cycle: 16 b (1-b)^3 (1-a)^3 = a^7; stationarity in b gives
  b = 1/4 (the maximiser of b (1-b)^3). Hence

      U_2 = -log2 a_2,   16 a_2^7 = 27 (1 - a_2)^3,   a_2 = 0.670030873681387209971102758937727...

  Checked: 80-digit KKT solve agrees with the root to 1e-61 (sealed control K2); the root is unique in [0,1] and lies in
  (0.6700308736, 0.6700308737): Lean 4, file k3lean/IcfA2.lean (see RESULT-ICF.md for the ledger id).
- Order 3 (the bound of 1911.02113 Theorem 8, exact evaluation): see RESULT-ICF.md for the integer polynomial of
  a_3 = 2^(-U_3) found from a 420-digit KKT solve (sealed P2). This is "verified numerically to 418 digits with a
  full primal-dual KKT check", not a symbolic derivation: the elimination from Theorem 8's constraint system (20) to
  the polynomial has not been done by hand or by Groebner basis.

## Proposition 4 (the order-3 = order-4 tie)

Let (T, h, U_3) be the order-3 optimum. Define T'(y given q') = T(y given last 3 symbols of q') and
h'(z') = h(last 4 symbols of z'). Then g_T'(w') = g_T(suffix of w'), the Bellman inequalities of order 4 hold for
(T', h', U_3), and a window w' is tight iff its 5-suffix is tight at order 3. By convex duality (same argument as
Lemma 1) T' is optimal at order 4 - equivalently U_4 = U_3 - if and only if there is a shift-invariant probability law
nu' on 6-windows, supported on the lifted tight windows, with T'(y given q') Q_nu'(q') = Q_nu'(q' y) for all q', y:
the output of nu' is exactly order-3 Markov on blocks of length 5. This is a linear feasibility problem in nu'.
Sealed P3 solves it; sealed K6/P3b run the same test where it must fail (1 -> 2, 2 -> 3, 4 -> 5).
So the tie is not a symmetry and has no reason to recur: it holds exactly when the order-(k) optimal input law can be
extended by one symbol so that the extra output symbol carries no information about the next output. Status: verified
to 50+ digits with exact rank bookkeeping in RESULT-ICF.md; an exact (symbolic) proof would need the number field of
the order-3 optimum (lab trick T5, not done here).
