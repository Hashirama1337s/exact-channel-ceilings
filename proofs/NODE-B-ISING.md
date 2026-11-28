# NODE-B-ISING: why C_Ising >= H(Y_N | Y_1^{N-1}, S_0) - Pr(X_t != X_{t-1})

Written by the lead from REFEREE-ISLB1.md (Node B, steps 1-4); step 4 re-derived by the lead independently.
This replaces the pointer at ERROR-LEMMA-ISING.md:37 (which cites PROOF-LB1 Lemmas 2-3; read literally, those condition
on the full input state S_0, whereas the capacity theorem conditions on the channel state).

Setting. Channel: y_t = x_t if x_t = x_{t-1}, else a fair coin independent of everything; channel state s_t = x_t.
Input: stationary order-m Markov law, m >= 1, input state S_t = (x_{t-m+1}, ..., x_t); so X_0 is a function of S_0.
pxs := Pr(X_t != X_{t-1}). Capacity theorem (STANDARD, Gallager Sec. 4.6, as quoted in arXiv 1911.02113 Thm 1, OPENED by
the referee, local text lines 103-120): for an indecomposable finite-state channel, C = lim_n max_{P(x^n)} (1/n) I(X^n; Y^n | S_0 = s) for any initial channel state s.

1. Indecomposable: s_n = x_n, so the state after one step does not depend on the initial state.
2. Noise term: given (X_0, X^n), the outputs are deterministic at repeats and independent fair coins at switches, so
   H(Y^n | X^n, S_0) = H(Y^n | X^n, X_0) = n pxs (stationarity). Hence I(X^n; Y^n | S_0) = H(Y^n | S_0) - n pxs.
3. h_k := H(Y_k | Y^{k-1}, S_0) is non-decreasing in k: by stationarity h_k = H(Y_{k+1} | Y_2^k, S_1), and given S_1 the
   future (X_2, X_3, ..., coins 2, 3, ...) is independent of (S_0, Y_1), so
   h_k = H(Y_{k+1} | Y_2^k, S_1, S_0, Y_1) <= H(Y_{k+1} | Y_1^k, S_0) = h_{k+1} (conditioning on less: S_1 dropped).
   Therefore H(Y^n | S_0) = sum_{k<=n} h_k >= (n - N + 1) h_N for n >= N.
4. From S_0 to the channel state (lead's re-derivation). Chain rule two ways:
   I(X^n, S_0; Y^n | X_0) = I(X^n; Y^n | X_0) + I(S_0; Y^n | X^n, X_0) = I(S_0; Y^n | X_0) + I(X^n; Y^n | S_0)
   (using X_0 = function of S_0). Y^n depends on (S_0, X^n) only through (X_0, X^n), so I(S_0; Y^n | X^n, X_0) = 0, hence
   I(X^n; Y^n | X_0) = I(S_0; Y^n | X_0) + I(X^n; Y^n | S_0) >= I(X^n; Y^n | S_0).
   And I(X^n; Y^n | X_0) = sum_s Pr(X_0 = s) I(X^n; Y^n | X_0 = s) <= max_s max_{P(x^n)} I(X^n; Y^n | S_0 = s), since each
   P(x^n | X_0 = s) is an admissible input law for initial channel state s.
   Dividing by n and letting n -> infinity (Theorem, any s): C >= lim inf (1/n)[(n - N + 1) h_N - n pxs] = h_N - pxs.

Conclusion: C_Ising >= L_N := h_N - pxs for every N >= 1 and every stationary order-m (m >= 1) Markov input. Ergodicity or
uniqueness of the stationary law is not needed. The certified program computes L_N - E(N) with E(N) from ERROR-LEMMA-ISING.md,
proven assuming correctly rounded binary64 + - * / (assumption A1 of the trapdoor kernel referee).
