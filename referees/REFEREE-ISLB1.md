# REFEREE-ISLB1: certified Ising floor (node B, rows, error-lemma transfer, driver)

Referee seat (hostile, fair), 2026-11-22. Scripts and outputs: `<LAB>/ising/lb/referee/`. Every comparison below is POST HOC and unsealed. I saw the BAR's targets (P1, the K-values), but my checks do not depend on them.

## In plain words
The program's numbers are right. I wrote my own evaluator from the channel definition. It runs forward in time instead of backward, uses exact integers, and solves for the stationary law its own way. It matches the certifier to within 1.3e-15 in all 27 cases, which is at most 1.4% of the rigorous error budget. Every certified endpoint sits below the exact value. The mathematical step "capacity >= L_N" is true for this channel, but the lab has not written it down for Ising. It points at the trapdoor proof, and one line of that proof has to change because the Ising channel state is the last input bit, not the whole input context. The extra line is short (given below). Nothing I found blocks a release once that note exists.

## Node B: C_Ising >= H(Y_N | Y^{N-1}, S_0) - Pr(X_t != X_{t-1}) for every N >= 1 — CORRECT WITH FIXES
Source (OPENED, local copy `referee/src_1911.02113.pdf`, text `.txt` lines 103-120, 540): Huleihel-Sabag-Permuter-Kashyap-Shamai, arXiv 1911.02113.
- Def. 1: "An FSC is indecomposable if for any eps > 0, there exists an N such that, for all n >= N, |P(s_n|x^n,s_0) - P(s_n|x^n,s_0')| <= eps".
- Thm 1 (citing Gallager Ch. 4.6, which is a textbook I did not open, so STANDARD): "The capacity of an indecomposable FSC is C = lim max_{P(x^n)} (1/n) I(X^n;Y^n|S_0 = s_0), for any s_0".
- Sec. V-B: "The channel output, y_t, is equal to s_{t-1} or to x_t with probability 0.5. The new channel state is s_t = x_t". This matches the brief's definition.

Proof as I checked it:
1. Indecomposable. s_n = x_n, so P(s_n | x^n, s_0) does not depend on s_0 once n >= 1.
2. Because m >= 1, X_0 is part of S_0. Y^n depends on S_0 only through X_0, and the coins are independent. So H(Y^n | X^n, S_0) = sum_t Pr(X_t != X_{t-1}) = n pxs (stationarity makes every term equal). Hence I(X^n;Y^n|S_0) = H(Y^n|S_0) - n pxs.
3. Monotonicity. Given S_1, the pair (Y_2.., S_2..) is independent of (S_0, Y_1), because Y_1 is a function of (X_0, X_1, coin) and both bits sit in (S_0, S_1). Then h_k := H(Y_k|Y^{k-1},S_0) = H(Y_{k+1}|Y_2^k,S_1) = H(Y_{k+1}|Y_2^k,S_1,S_0,Y_1) <= h_{k+1}. So h_k is non-decreasing, and H(Y^n|S_0) >= (n-N+1) h_N. My values are non-decreasing for every law (table below).
4. Missing line (this is the fix). The trapdoor's PROOF-LB1 Lemma 3 conditions on the channel state. For Ising the channel state is X_0, not S_0, and the needed inequality is I(X^n;Y^n|X_0) >= I(X^n;Y^n|S_0). Proof: the chain rule on I(X^n,S_0;Y^n|X_0) gives I(X^n;Y^n|X_0) + 0 = I(S_0;Y^n|X_0) + I(X^n;Y^n|S_0). Each P(x^n | X_0 = s) is an admissible input law for initial state s. So (1/n) I(X^n;Y^n|X_0) <= max_s a_n(s), which tends to C by Thm 1. Combining: C >= h_N - pxs.

Answers to the brief's specific questions:
- Ergodicity and uniqueness of pi are not needed. Stationarity alone is enough.
- The input state must contain the last input (m >= 1). The code asserts K >= 1 and last[nxt[x][q]] == x.
- The result is a lower bound on the feedforward capacity. It is not a claim that C equals the information rate.

Fix: write `NODE-B-ISING.md` containing steps 1-4, with Gallager labelled STANDARD via 1911.02113 Thm 1. Do not rely on "PROOF-LB1 Lemmas 2-3 with Lemma 1 replaced by F1" (ERROR-LEMMA-ISING.md:37). Read literally, that route conditions on the full S_0 where the theorem needs the channel state.

## Rows (ising_rows.py) — CORRECT
- Law format, read from trapcommon.load_theta / markov_input, which ising_rows imports: one line per K-bit context in lexicographic order (asserted), oldest bit most significant, value = P(next x = 1 | context). Next context is ((c<<1)|x) & mask, and the last input is the lowest bit. exact_ln.py parses the same way (`p1[int(bits,2)]`, `step = (2c+x) % n`, `lastv = c % 2`), and so does my evaluator.
- Row entries: y = v gets p_rep at f(q,v) plus p_sw/2 at f(q,1-v); y = 1-v gets p_sw/2. This is the Ising law.
- The convention test can fail: a bit-reversed t_m3 gives L_4 = 0.272499413761125 against 0.271419236527359 (`referee/ref_t_m3_rev.log`), a gap of 1.1e-3, which is about 2e10 times E.
- A reducible law (`o1_frozen.txt`, constant inputs) stops loudly with "singular matrix in solve()". No certificate is printed.
- Sha256 of cert_ising_lb.py, ising_rows.py, cert_backward2.py and trapcommon.py all match the BAR and the lemma.

## Error lemma transfer and E(N) — CORRECT WITH FIXES (wording only)
I checked the kernel code against the lemma line by line.
- Column order. Each concatenation puts the new (earlier) symbol in the most significant bit, so columns 0::2 and 1::2 differ in the last output symbol, and (R2) gives the marginal.
- One-term rows. float_rows stores j2 = 0 and a2 = 0.0, and B[0]*0.0 = +0.
- Summation depth. Length N: nb + (N - nb) = N. Length N-1: N - 1. No padding, because there are exactly 2^r leaves.
- amin is taken over the stored floats, which is what the a-priori assert needs.
- E table recomputed (`referee/E_table_ref.log`): E(10) = 1.745050e-13, E(20) = 5.305127e-13, E(24) = 7.226538e-13. These equal the lemma's values, and 2E(20) = 1.061e-12 as in K2.
- Wording fix, Sec. 3 "Zero row" bullet. As written it is garbled. A y = v row is never all zero: if p_rep = 0 it still has p_sw/2. A y = 1-v row is zero iff p_sw = 0. Restate it that way. No number changes.
- The trapdoor kernel referee (`<TRAPDOOR>/REFEREE-LB4.md`, verdicts lines 42-49) left only the Sec. 2c wording fix, which is applied, plus assumption A1. A1 carries over unchanged and must be quoted: "proven assuming correctly rounded binary64 + - * /".

## Driver combination (cert_ising_lb.py) — CORRECT
- Signs. H~ = -SN because the kernel sums beta log2 beta.
- Exactness. Floats are converted with as_integer_ratio, and pi and pxs are exact fmpq.
- N and N-1 terms. err_bound(N,N,eps_N) + err_bound(N,N-1,eps'_N), with eps'_N = (1+eps_N)(1+u) - 1, which covers the extra addition.
- Rounding. floor_dec applies math.floor to the exact Fraction.
- The (1+eps_N)(1+u) < 2 assert closes a range gap the trapdoor driver left implicit.

## Independent re-implementation (POST HOC)
`referee/ref_eval.py`: forward recursion over (y-word, context) given c_0, exact Python integers (scale (2D)^t), its own Fraction elimination for pi, mpmath at 80 digits for the logs. Full table in `referee/compare.log`.

| law | N tested | max abs(L~ - ref) | worst ratio to E | endpoint <= ref |
|---|---|---|---|---|
| t_m3 (order 3) | 1-6, 8, 10, 12 | 4.71e-16 | <= 1.4e-2 overall | all 9 |
| m4 (order 4) | same | 9.49e-16 | | all 9 |
| o2_ref (order 2, new) | same | 1.27e-15 | | all 9 |

Sample values (ref): t_m3 L_12 = 0.281814241283296424, m4 L_12 = 0.540690436312519120, o2_ref L_12 = 0.524107360858700071.

Hand check at N = 1 (new case). Order-1 law with P(x=1) = 1/2 in both contexts gives L_1 = h(3/4) - 1/2 = 0.311278124459133. ref prints 0.311278124459132864, the cert prints L~ = 0.3112781244591328 and endpoint 0.31127812445912.

## Not checked
- The N = 24 sealed run itself.
- RESULT-ISUB1a (the ceiling 0.544698108297).
- One tension to flag for whoever referees ISUB1. The BAR calls the published lower end 0.5451 "impossible: above our certified ceiling". Either the cited 0.5451 is not a valid bound, or the ceiling is wrong. Do not print "impossible" about a published number until the ceiling has its own referee HOLD and the Sharov-Roth journal PDF (DOI 10.1109/TIT.2016.2645560) has been read to see how the bound was obtained.

## Verdicts
| Claim | Verdict |
|---|---|
| Node B (C >= L_N, any stationary order-m >= 1 input) | CORRECT WITH FIXES: write NODE-B-ISING.md with step 4 |
| Rows and law convention | CORRECT |
| Error-lemma transfer, E(N) | CORRECT WITH FIXES: Sec. 3 zero-row wording; quote A1 |
| Driver L_N - E combination | CORRECT |

**What blocks release:** NODE-B-ISING.md, steps 1-4 above (a one-page note). No code changes. Separately, the "0.5451 impossible" sentence must not ship until ISUB1 is refereed.

**Single next strike:** write NODE-B-ISING.md and have the lead re-derive step 4 (the user-seat rule). Then a HOLD on BAR-ISLB1 becomes a capacity floor quoted as "proven assuming correctly rounded binary64 + - * /".
