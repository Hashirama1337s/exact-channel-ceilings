# ERROR-LEMMA-ISING: why cert_ising_lb.py's printed endpoint is a lower bound on the Ising Birch floor L_N

Status: written by the floor build seat (stage 1), 2026-11-22. NOT refereed. For the referee: the arithmetic kernel is the
refereed trapdoor kernel, imported unchanged; this note re-derives every step of its error lemma (TRAPDOOR
release/RELEASE-V1/proofs/ERROR-LEMMA2.md, sha256 97c3dd25..., with ERROR-LEMMA2-FIX.md, sha256 dc130e9a...; refereed
in TRAPDOOR/REFEREE-LB4.md) for the Ising row pattern, and marks which steps used anything channel-specific.
Short answer: the trapdoor proof used only (i) at most two non-negative coefficients per (y, row), (ii) each stored
coefficient correctly rounded from an exact rational, (iii) the rows of A_0 + A_1 sum to exactly 1, (iv) a positive
smallest coefficient a_min with a_min^N / 2 > 2^-1000. It never used the values 1 and 1/2. The Ising rows satisfy (i)-(iv)
(checked exactly in ising_rows.py and by assert in cert_backward2.float_rows / cert_ising_lb.py), so the bound E(N) is
the same function of N as for the trapdoor.

Files: lb/cert_ising_lb.py (driver), lb/ising_rows.py (rows), imported unchanged from
TRAPDOOR/release/RELEASE-V1/code/floor/: cert_backward2.py (sha256 a7a0ae24...87dd: log2_rig, float_rows, apply,
run_kernel, xlogx_cols, tree sums, err_bound, LAMBDA) and trapcommon.py (sha256 01464639...1023: load_input, exact_pi).

## 0. What is certified

Input: a finite automaton with state set Q (|Q| = nq), rational Pr(X = 1 | q) = p1(q), deterministic update
q' = f(q, x), and a function last(q) with last(f(q, x)) = x for all q, x (asserted in ising_rows.build_rows_ising).
For q write v = last(q), p_rep(q) = Pr(X = v | q), p_sw(q) = 1 - p_rep(q).
Channel: y_t = x_t if x_t = x_{t-1}; otherwise y_t is a fair coin. Hidden state H_t = q_t (the channel state x_t =
last(q_t) is a function of q_t). M = nq.

Sub-stochastic matrices, exact rationals, A_y[q, j] = Pr(Y = y, Q' = j | Q = q):

    y = v     : A_y[q, f(q, v)] = p_rep(q),  A_y[q, f(q, 1-v)] = p_sw(q) / 2
    y = 1 - v : A_y[q, f(q, 1-v)] = p_sw(q) / 2
    (f(q, v) != f(q, 1-v) because last() differs; zero entries are omitted)

For a word w = (w_1, ..., w_m): beta_w(q) = (A_{w_1} ... A_{w_m} 1)(q) = Pr(Y_1..Y_m = w | Q_0 = q). Then

    L_N = sum_q pi_q ( H_N(q) - H_{N-1}(q) ) - pxs,   H_m(q) = - sum_{w in {0,1}^m} beta_w(q) log2 beta_w(q),
    pxs = sum_q pi_q p_sw(q) = Pr(X_t != X_{t-1}),

pi the exact stationary law (python-flint fmpq_mat solve; pi P = pi checked entrywise, pi >= 0, sum = 1). That C >= L_N
is the floor lemma (node B of DESIGN-ISING.md: PROOF-LB1.md Lemmas 2-3 + automaton addendum with Lemma 1 replaced by F1,
H(Y^n | X^n, X_0) = n * pxs); it is not part of this note. This note proves: printed endpoint <= L~_N - E <= L_N.

Row facts used below (all checked exactly by the program):
- (R1) For each (y, q) at most two non-zero entries (y = v: two if 0 < p_rep < 1; y = 1 - v: at most one). All entries > 0
  as rationals (zeros omitted). [ising_rows: assert max count <= 2; cert_backward2.float_rows: assert len <= 2]
- (R2) sum_y sum_j A_y[q, j] = p_rep + 2 (p_sw / 2) = 1 exactly for every q. [ising_rows: assert all row totals == 1]
  Consequences: beta_w(q) in [0, 1]; for every m, sum_{w in {0,1}^m} beta_w(q) = 1; and for |w| = m - 1,
  beta_w(q) = beta_{w0}(q) + beta_{w1}(q) (marginalising the LAST symbol: A_w (A_0 + A_1) 1 = A_w 1).
- (R3) Stored coefficients: a_float = float(Fraction a), correctly rounded, so a_float = a (1 + d), |d| <= u = 2^-53, and
  a_float > 0 (all coefficients are >= a_min >= 2^-1000 by Sec. 4's assert, far above the underflow threshold).
- Difference from the trapdoor (the only channel-dependent content): trapdoor rows are (h, j, p) and (h, j', p/2) with
  hidden state (context, ball), M = 2 nq; Ising rows are as above with M = nq, and the y = 1 - v row has ONE term. A
  one-term row is stored by float_rows with j2 = 0, a2 = 0.0 exactly.

## 1. Model of the arithmetic (whole list of assumptions; identical to ERROR-LEMMA2.md Sec. 1)

- A1. Each numpy elementwise +, -, *, / on float64 arrays is one correctly rounded IEEE binary64 operation (round to
  nearest), no flush-to-zero effect (no subnormal occurs, Sec. 4); numpy.frexp is exact; an operation whose exact result
  is representable is exact. u = 2^-53. For a product of factors (1 + delta_i), |delta_i| <= u_i, the relative deviation
  from 1 is at most prod(1 + u_i) - 1 on both sides, because 1 - prod(1 - u_i) <= prod(1 + u_i) - 1 (convexity:
  (1+a)^n + (1-a)^n >= 2, and more generally prod(1+u_i) + prod(1-u_i) >= 2).
- Exact objects: rationals of the law, rows, pi, pxs, the final combination L~_N, all error constants (Python Fraction /
  flint fmpq). Fraction -> float is correctly rounded (CPython). float.as_integer_ratio is exact.
- No assumption on numpy.log2 or any libm: the only logarithm on the certified path is log2_rig (Sec. 2).

## 2. Lemma L (logarithm routine) - imported unchanged, no channel content

log2_rig is cert_backward2.log2_rig, unchanged. ERROR-LEMMA2.md Sec. 2 with the REFEREE-LB4 Sec. 2c wording fix
(ERROR-LEMMA2-FIX.md) proves: for every float x with 2^-1000 <= x < 2, x != 1,

    |log2_rig(x) - log2 x| <= LAMBDA |log2 x|,   LAMBDA = (21/20) GAMMA_LOG (1+u) + u = 3.8671e-15,
    GAMMA_LOG = (1+u)^31 (1+rc) - 1 + TAU,  rc <= u (arb-checked at import),  TAU = 0.0295^10 / (21 * 0.9705) = 2.449e-17;

log2_rig(1) = 0 exactly; log2_rig(0) is a finite float (so 0 * log2_rig(0) = +-0 exactly). The proof is a statement
about the routine on its input range only; it does not depend on where the inputs come from. Its hypotheses (input in
[2^-1000, 2) or exactly 0) are discharged for the Ising rows in Sec. 4. Referee status: CORRECT WITH FIXES (REFEREE-LB4
Sec. 1; fix applied in ERROR-LEMMA2-FIX.md; LAMBDA unchanged, bit-equal recomputation).

## 3. Lemma 1' (the beta array) - re-derived for the Ising rows

Notation: beta~ is the computed array, eps_n := (1+u)^(3n) - 1.

Claim: for every n <= N, every word w of length n and every q: beta~_w(q) = beta_w(q) (1 + e), |e| <= eps_n; and
beta~_w(q) = 0 iff beta_w(q) = 0.

Proof by induction on n.
- n = 0: beta~ = 1.0 = beta exactly (np.ones), e = 0 = eps_0.
- Step. The kernel computes, for symbol y and row q (cert_backward2.apply):  t = fl( fl(B[j1] * a1f) + fl(B[j2] * a2f) ),
  B = beta~ at length n - 1 (column block).
  * Two-term row (y = v, 0 < p_rep < 1): exact value beta_{yw}(q) = a1 b1 + a2 b2 with a1 = p_rep, a2 = p_sw/2 > 0,
    b_i = beta_w(j_i) >= 0. Computed: fl(b1~ a1f) = a1 b1 (1+e1)(1+d1)(1+m1), |e1| <= eps_{n-1}, |d1| <= u (R3),
    |m1| <= u (A1); the same for term 2; the sum rounding contributes (1+s), |s| <= u. Both terms are >= 0, so the
    computed sum lies between (1 - eps_{n-1})(1 - u)^3 and (1 + eps_{n-1})(1 + u)^3 times the exact sum
    (each term individually lies in that range and the factor (1+s) is common). By A1's convexity remark the relative
    error is <= (1 + eps_{n-1})(1 + u)^3 - 1 = (1+u)^(3(n-1)) (1+u)^3 - 1 = eps_n.
  * One-term row (y = 1 - v, or y = v with p_rep = 0 or p_sw = 0): float_rows stores (j1, a1f) and a2f = 0.0 exactly,
    j2 = 0. fl(B[0] * 0.0) = +0.0 exactly because B[0] is finite (Sec. 4: all values are finite and < 2). Then
    fl(fl(b1~ a1f) + 0) = fl(b1~ a1f) exactly. Relative error <= (1+eps_{n-1})(1+u)^2 - 1 <= eps_n.
  * Zero row (all coefficients for this (y, q) are 0; happens when y = v and p_rep = 0, p_sw = 0 is impossible since
    p_rep + p_sw = 1; or y = 1 - v with p_sw = 0): a1f = a2f = 0.0, t = +0.0 = beta exactly.
  * Zero iff zero: a computed term is 0 iff (a_f = 0, i.e. no coefficient) or b~ = 0 (induction: iff b = 0); a positive
    float times a positive float is positive and, by Sec. 4, normal (no underflow to 0). A sum of non-negative floats is
    0 iff both are 0. So beta~ = 0 iff beta = 0.
- The length-(N-1) values are formed in each leaf as fl(beta~_{w0} + beta~_{w1}) (run_kernel: Bl[:, 0::2] + Bl[:, 1::2]);
  by (R2) the exact value is beta_{w0} + beta_{w1} = beta_w (the column order makes the two adjacent columns differ in
  the LAST output symbol: the kernel's first applied symbol is the last output, and each concatenation/DFS step
  prepends a symbol as the more significant column bit). Both summands >= 0 with relative error <= eps_N, so the
  computed length-(N-1) value has relative error <= eps'_N := (1 + eps_N)(1 + u) - 1, and is 0 iff beta_w = 0.
Nothing in this step used the numerical values of the coefficients: only (R1), (R3), non-negativity and finiteness.

## 4. Range and underflow (hypotheses of Lemma L) - re-derived

a_min := smallest positive stored coefficient over both y (computed by float_rows, printed in the log).
- Lower side. Claim: every positive computed value at length n (and every positive intermediate product a_f * b~ formed
  at level n) is >= a_min^n (1 - u)^(3n). Induction: level 0 values are 1. A positive value at level n is >= one of its
  positive terms fl(a_f b~) >= a_f b~ (1 - u) (monotone rounding, A1) >= a_min * a_min^(n-1) (1-u)^(3(n-1)) (1-u), and the
  sum rounding of two non-negative terms is >= the larger term times (1 - u) - in fact fl(x + y) >= fl(x) = x for
  y >= 0 by monotonicity - so the bound holds with room. Since 3 N u < 1/2 for N <= 2^50, (1-u)^(3n) >= 1/2, so every
  positive value is >= a_min^N / 2 (a_min <= 1). The program ASSERTS (exact rational test, before the run)
  a_min^N / 2 > 2^-1000. Hence every positive intermediate is a normal float >= 2^-1000: no subnormal, no underflow,
  and every positive argument of log2_rig is >= 2^-1000. The length-(N-1) sums are >= their larger summand, so the same
  holds for them.
  Ising-specific remark: a_min = min over q of {p_rep(q), p_sw(q)/2} among positive values. For laws snapped to
  denominator 10^5 with the 5e-4 zero rule, a_min >= 5e-4 / 2 = 2.5e-4, so a_min^N / 2 >= 2^-1000 holds for
  N <= floor(999 / log2(1/2.5e-4)) = floor(999 / 11.966) = 83. (For general rational laws the assert decides.)
- Upper side. beta~ <= (1 + eps_N) beta <= 1 + eps_N, and the program asserts 1 + eps_N < 2; length-(N-1) values are
  <= (1 + eps_N)(1 + u), and the program asserts (1 + eps_N)(1 + u) < 2 (an assert added in cert_ising_lb.py; the
  trapdoor driver left it implied). So every argument of log2_rig is in [2^-1000, 2) or exactly 0, Lemma L applies.
- Inside log2_rig all intermediates are normal for such inputs (ERROR-LEMMA2.md Sec. 3, unchanged: for x in [1/2, 2),
  x != 1, |m' - 1| >= 2^-53; for x < 1/2, |log2 x| >= 1), so t = x * log2_rig(x) is 0 exactly or a normal float.

## 5. Lemmas 2-3 (entropy sums and E) - re-derived, no channel content beyond (R2)

Fix q, a length m in {N, N-1}, and the relative error bound eps of the computed beta~ at that length (eps_N or
eps'_N). f(p) := -p log2 p.

(a) Perturbation of f. For beta~ = beta (1 + e), |e| <= eps (beta > 0; for beta = 0 both sides are 0):
    f(beta~) - f(beta) = -beta e log2 beta - beta (1 + e) log2(1 + e).
    |log2(1 + e)| <= |e| / ((1 - |e|) ln 2) (from |ln(1+e)| <= |e|/(1-|e|) for |e| < 1).
    So |f(beta~) - f(beta)| <= eps beta |log2 beta| + beta eps (1 + eps) / ((1 - eps) ln 2).
    Since (1 + eps)/((1 - eps) ln 2) <= 2 for eps <= 0.1 (1/ln 2 = 1.4427), summing over the 2^m words and using
    sum_w beta_w |log2 beta_w| = H_m(q) <= m (at most 2^m words, binary output) and sum_w beta_w = 1 (R2):
        sum_w |f(beta~_w) - f(beta_w)| <= eps m + 2 eps = eps (m + 2).
    Since f(beta_w) >= 0 (beta_w in [0,1]):  S := sum_w |f(beta~_w)| <= H_m + eps (m + 2) <= m + eps (m + 2).
(b) Term evaluation. t~_w = fl( beta~_w * log2_rig(beta~_w) ). By Lemma L and Sec. 4, log2_rig(beta~) = log2(beta~)(1 + d),
    |d| <= LAMBDA (exact 0 at beta~ = 1); the product rounding adds (1 + r), |r| <= u. So t~_w = -f(beta~_w)(1 + delta_w),
    |delta_w| <= eta := (1 + LAMBDA)(1 + u) - 1, and t~_w = 0 = f(0) when beta~_w = 0. Hence
        sum_w |t~_w| <= (1 + eta) S,   | sum_w t~_w + sum_w f(beta~_w) | <= eta S.
(c) Summation. xlogx_cols sums the 2^nb columns of a leaf by a halving tree (nb levels; nb - 1 levels for the
    length-(N-1) array), tree_sum_rows sums the 2^(N-nb) leaves by a halving tree (N - nb levels, power-of-two padding
    with exact zeros). Every term passes through at most N roundings, each a single binary64 addition (A1), so
        | fl(sum t~) - sum t~ | <= gamma_N sum |t~|,   gamma_N := (1 + u)^N - 1
    (standard bound for a summation tree of depth <= N: the computed sum is sum_i t~_i prod_{k in path(i)} (1 + s_k)).
    No np.sum / BLAS on the certified path (REFEREE-LB4 Sec. 2).
(d) With H~_m(q) := -fl(sum_w t~_w) (computed): |H~_m(q) - H_m(q)| <= E_m := gamma_N (1 + eta) S + eta S + eps (m + 2),
    S = m + eps (m + 2). [triangle inequality over (c), (b), (a)]
(e) L~_N := sum_q pi_q (H~_N(q) - H~_{N-1}(q)) - pxs, evaluated exactly in rationals (floats converted exactly by
    as_integer_ratio, pi and pxs exact). With pi_q >= 0, sum pi_q = 1:
        |L~_N - L_N| <= sum_q pi_q (E_N + E_{N-1}) = E := E_N(eps_N) + E_{N-1}(eps'_N).
    This is cert_backward2.err_bound(N, N, eps_N, LAMBDA) + err_bound(N, N-1, eps'_N, LAMBDA), exact Fractions. E depends
    on N only (lb/E_table.py, lb/logs/E_table.log): E(10) = 1.745e-13, E(16) = 3.668e-13, E(20) = 5.305e-13,
    E(24) = 7.2265e-13 (equal to REFEREE-LB4 Sec. 3's recomputation), E(26) = 8.294e-13, E(28) = 9.432e-13.
(f) Printed value: floor_14(L~_N - E) <= L~_N - E <= L_N. [floor_dec rounds toward -infinity in exact decimal arithmetic on
    the exact rational, as in the trapdoor driver]

## 6. Evidence (not part of the proof)

- Exact agreement (lb/selftest_exact.py, logs lb/logs/selftest_*.log): kernel vs an exact evaluator (lb/exact_ln.py:
  rationals for beta and pi, arb balls at 300 bits for the logs; channel law written in the summed form, own parser, own
  automaton; it shares no code with ising_rows.py or the kernel) for three laws: order-3 Markov with a forbidden pattern
  (t_m3, N = 1..10), run-length (4,3,2) with a deterministic class (t_rl432, N = 1..10), the snapped design order-6 law
  (d_m6, N = 8..10). All 23 cases: |L~_N - exact| <= E (worst ratio |L~ - exact| / E = 6.4e-3) and endpoint <= exact.
- Negative control: a law with one live entry changed by 3/1000 (t_m3_pert) against the unperturbed exact values fails
  by a factor 3e8 of E (lb/logs/selftest_negctl_t_m3_pert.log).

## 7. What a hostile referee should attack

1. The rows: does ising_rows.build_rows_ising implement the Ising law (agree -> y = x; differ -> fair coin) with the
   right "last input" (lowest context bit for Markov files; v for run-length files)? Evidence: the exact evaluator,
   written in a different form, agrees to 1e-16 at N <= 10.
2. One-term rows: the kernel's handling (a2 = 0.0, j2 = 0) relies on B[0] being finite; Sec. 4 shows all values are < 2.
3. The column-order claim in Sec. 3 (adjacent columns differ in the last output symbol), used for the length-(N-1) sums.
   It is channel-free and was refereed for the trapdoor kernel; for Ising it is additionally confirmed by the exact
   agreement at every N <= 10.
4. A1 (correctly rounded binary64 + - * / in numpy on this build), frexp exactness, Fraction -> float rounding, flint exact
   rationals: assumptions, as for the trapdoor.
5. Not in scope here: the floor lemma C >= L_N for the Ising channel (node B), and uniqueness of pi (not required by the
   floor lemma; the exact solve fails loudly if the linear system is singular).
