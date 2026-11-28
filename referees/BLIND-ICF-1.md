> Saved by the lead from the hand-back (seat 8893b0d0, 2026-11-28). The text below is the seat's report verbatim.

BLIND SEAT REPORT: CHANNELS / Ising channel, order-k dual upper bounds U_1..U_4 (seat folder <LAB>/seats/blind-1)

## Disclosures (read first)
- **Brief hygiene.** The brief gave no target numbers, but it did hint at structure:
  - that -log2 T(1|1^k) might equal U_k;
  - that 2^-U_2 might satisfy "a simple polynomial";
  - that U_4 might equal U_3.
  I fitted free forms first. The PSLQ searches used plain power bases with no assumed form.
- **Memory injection.** My session's auto-memory index was injected into my context. It contains a lab line saying "certified 0.544311 <= C_Ising <= 0.544698; quoted 0.5451". I did not use it, and no computation here depends on it.
- **Fence.** I opened nothing fenced. My shell's default working directory is the fenced <LAB>/ising/v_closedform. One backgrounded command lost its `cd`, and python then tried and failed to run `hp.py` there ("No such file"). Nothing was listed or read in that folder, so I believe independence is intact.
- **Not written.** No RESULT.md, because seats' report files are refused; this hand-back is the report.
- **Resume test.** `resume_tested`: not applicable. Nothing checkpoints, and every solve took under 15 s.
- **Tricks.** tricks checked: none. No run went over 10 minutes; the longest was a 247 s PSLQ.

## Formulation (derived by me; source: arXiv:1911.02113, abstract only)
- **Bound.** The dual-capacity bound on n-blocks is C <= max over x^n of (1/n) D( W(.|x^n) || T(y^n) ), with T an order-k Markov output law.
- **Why it reduces to a finite graph.** Each Y_j depends only on (x_j, x_{j-1}) plus independent noise. So, given a deterministic input sequence, the law of (Y_{-k..0}) depends only on the window w = (x_{-k-1}, ..., x_0) of k+2 inputs. The inner "max over inputs MDP" is therefore exactly a deterministic de Bruijn graph:
  - states: k+1 inputs;
  - edges: windows w;
  - edge reward r_w(T) = sum_y P(y_{-k..0}|w) log2[ W(y0|x0,x_{-1}) / T(y0|y_{-k..-1}) ].
- **Dual side.** U_k(T) = maximum cycle mean of r(T), computed with Karp's algorithm. U_k = min over T.
- **Saddle (primal) side.** Minimax holds: the objective is convex in T and linear in the edge measure. So U_k = max over stationary edge measures μ (circulations on the windows) of F(μ) = H(Y0|Y_{-k..-1}) - H(Y0|X0,X_{-1}), which is concave. Note this is the same upper bound seen from the other side, not a lower-bound surrogate.
- **Scope of the inputs.** Inputs do not see outputs (feedforward). If the inner MDP let x depend on output history (a feedback-type MDP), every U_k would be at least the feedback capacity. From recollection that is about 0.5755 [SOURCE NEEDED, not opened]. U_3 is below that, so a seat using the feedback-type MDP would get different numbers.

## Method (different route from the first seat's dual-side KKT)
1. **Double precision.** Equality-constrained log-barrier Newton on the primal F(μ), run from scratch from uniform μ. It works in the null space of the flow and normalisation constraints, with eps going to 1e-13. This identified the active set (support of μ) myself, without a known tight set.
2. **High precision.** mpmath Newton on the KKT system restricted to that support. Unknowns are μ_S, the potentials h (one gauge per connected component of the support graph) and λ. It converged quadratically in 5-6 iterations.
3. **Certificate.** For the solution I take T = the output conditionals induced by μ, then compute U(T) with Karp in mpmath. Any circulation gives F(μ) <= U_k and any T gives U_k <= U(T), so a near-zero gap sandwiches U_k. This is high-precision floating point, not interval arithmetic.

## Controls
- **k=0, hand-derived.** U_0 = 1 (choose x constant; H(Y0) = 1). The code gives 0.99999999999998, gap 1.6e-14 (double precision).
- **k=1, hand-derived (dual check).** With T(1|1) = 2/3 and T(1|0) = 1/3, the rewards by hand are:
  - 111: log2(3) - 1;
  - 011 and 100: log2(3) - 1/2;
  - 110 and 001: log2(3) - 3/2;
  - 010 and 101: log2(3) - 3/2.
  The cycle (0011)^∞ and the self-loop both have mean log2(3) - 1, and no cycle does better. So U_1 = log2 3 - 1 and 2^-U_1 = 2/3. The code agrees to 1.44e-78. I know of no published order-1 value, so this control is hand-derived only.
- **BSC(0.1) as a memoryless channel.** U_1 = U_2 = U_3 = 0.5310044064107187787464106696166795399028, which equals 1 - h(0.1) to within 1.9e-48.
- **Perturbed Ising, P(y = x_t) = 0.7, i.e. flip/delay probability 0.3** (80-digit runs, gaps at most 3.5e-77, 50-vs-80-digit differences at most 4e-46):

| k | U_k (bits) |
|---|---|
| 1 | 0.6256272166806597882478890711314295920241 |
| 2 | 0.6049715398062266360763859554639404226549 |
| 3 | 0.5838765201721042802971577709399639189229 |
| 4 | 0.5825829030940631020296485093466672274661 |

  - P(y = x_t) = 0.3 gives identical values for every k. This fits time-reversal symmetry (a ↔ 1-a); it is a sanity pass, not something I proved.
  - Here U_4 < U_3, so the U_4 = U_3 equality below is special to a = 0.5.

## Results for a = 1/2 (60 digits shown; trusted digits far exceed 60)
Two precisions agree on every digit shown.

| k | two_pow_minus_U | U (bits) | gap | precisions compared, abs diff |
|---|---|---|---|---|
| 1 | 0.666666666666666666666666666666666666666666666666666666666667 (= 2/3) | 0.584962500721156181453738943947816508759814407692481060455753 | 1.3e-301 | 80 vs 300 |
| 2 | 0.670030873681387209971102758937727136700294284861991001831584 | 0.57770052128586506976929498272928185746731231010903407417274 | 2.7e-301 | 80 vs 300, 1.1e-78 |
| 3 | 0.68397074684775839121525178342550213273652426973407015895192 | 0.547993471940176277982962351853641957691428478887115219142225 | 8.6e-1002 at 1000 digits | 300 vs 1000, 2.4e-298 |
| 4 | same as k=3 to every printed digit | same as k=3 | 1.3e-301 | 80 vs 300, 3.4e-78 |

Extra test where it could break: U_5 = 0.5473140724628230155491483215894584773546, 2^-U_5 = 0.6842929208267259144494044101452067578506 (50 digits, gap 8.7e-51). So U_5 < U_3: the plateau ends at k=5.

**(2) |U_4 - U_3|.** U_4 primal at 300 digits minus U_3 Karp dual gives 0.0, and U_4 <= U_3 always holds. So |U_4 - U_3| < about 1e-299; it is zero to my precision. Structural reason: the optimal order-4 test law equals the order-3 law and does not depend on y_{-4}. All 16 entries match to 30+ digits (that comparison was done on the 80-digit runs).

**(3) T(1|1^k) at the optimum, and whether -log2 T(1|1^k) = U_k.**
- k=1: 2/3. k=2: 0.670030873681387209971102758937727136700294284861991001831584. k=3 and k=4: 0.68397074684775839121525178342550213273652426973407015895192.
- -log2 T(1|1^k) - U_k = 0.0 at working precision for k=1..4, and also for k=5 at 50 digits.
- Reason: the all-ones window carries positive mass (μ(1^{k+2}) ≈ 0.19 for k=2, 0.101 for k=3), and its reward is -log2 T(1|1^k) because the channel is noiseless on equal inputs. Complementary slackness then forces equality.

**Active sets** (windows x_{-k-1..0} with μ > 0; every other window has μ ≈ 1e-13 in the barrier run, and the Karp certificate confirms):
- k=1: {000, 001, 011, 100, 110, 111}. These are the input runs of length at least 2, with μ = 1/6 each.
- k=2: {0000, 0011, 0110, 1001, 1100, 1111}. These are the constant input plus the period-4 pattern 0011. μ(0000) = μ(1111) = 0.194464296916146094332..., and 0.152767851541926952833... for each of the other four.
- k=3 (20 windows): 00000, 00001, 00011, 00100, 00110, 00111, 01001, 01100, 01101, 01111, 10000, 10010, 10011, 10110, 11000, 11001, 11011, 11100, 11110, 11111.
- k=4 (32 windows): see results.json.
- Optimal T for k=2: T(1|01) = 3/4 exactly, T(1|10) = 1/4, T(1|11) = a2, T(1|00) = 1 - a2.

**(4) Polynomial for a2 = 2^-U_2.** The guarded identify tool PASSES the degree-7 relation (trusted 290 digits, find 80, holdout residual 2.1e-299, null kills it, height 13.4 of 80):

> 16 a^7 + 27 a^3 - 81 a^2 + 81 a - 27 = 0, i.e. **16 a^7 = 27 (1 - a)^3**

sympy says this polynomial is irreducible over Q and a2 is its only real root. A degree-12 search returns (1 + x) times the same polynomial, which is consistent. The residual at 300 digits is 1.7e-297.

**(5) Minimal polynomial degree for a3 = 2^-U_3: 25.**
- identify on the basis {1, x, ..., x^30} (trusted 990, find 700) PASSES a degree-29 relation: holdout residual 2.38e-1001, null kills it, height 171 of 700.
- sympy factors it as (x+1)^2 (x^2+x+1) times an irreducible degree-25 factor. The degree-25 factor vanishes at a3 to 3.1e-996:

> 36x^25 - 192x^24 + 1128x^23 - 6024x^22 + 24848x^21 - 82632x^20 + 231768x^19 - 548312x^18 + 1091747x^17 - 1852408x^16 + 2722588x^15 - 3488864x^14 + 4142058x^13 - 4773584x^12 + 5067540x^11 - 4893656x^10 + 4423259x^9 - 3624128x^8 + 2746112x^7 - 2035712x^6 + 1328128x^5 - 702464x^4 + 352256x^3 - 172544x^2 + 57344x - 8192

  Its real roots are 0.68397074684775839121 (= a3), 0.834164..., and 0.866439....
- **PSLQ glitch (unresolved).** Run directly on the exact degree-25 basis, PSLQ (identify, find 500 and 700; raw mp.pslq with maxcoeff 1e20) returned NO RELATION, even though this relation exists with height about 5e6. The degree-25 claim therefore rests on the identify PASS for the degree-29 multiple, plus sympy irreducibility, plus the direct 1000-digit evaluation. A cross-check by elimination or resultants would settle it.
- An earlier degree-10 hit from findpoly at 78 digits was chance: it vanished at 80+ digits.

**Exploratory, not identifications.** At k=3, integer relations among the logs of the optimal T values exist. For example, 2 T(1|000) T(1|001) T(1|011) = T(0|000)^3, i.e. 2(1-a3) b d = a3^3. This is consistent with the KKT system being algebraic (logs enter linearly with rational coefficients).

## Precision: why the digits can be trusted
- Every reported value has a primal/dual gap between 1e-301 and 1e-1001, depending on the run's precision.
- Two independent precisions agree to 78 digits or more (k=3: 298).
- Newton converged quadratically (k=3 at 300 digits: residual 1.7e-12, 2.2e-24, 2.7e-47, 3.8e-93, 7.6e-185, 1.9e-301).
- I trust at least 75 digits for k=1, 2, 4 and at least 290 for k=3.
- Not interval-certified; arithmetic is mpmath floating point.

## Surprises
1. U_4 = U_3 exactly at a = 1/2, with an identical test law. It breaks at a = 0.7 and at k = 5.
2. U_1 = log2 3 - 1 and T(1|01) = 3/4 at k=2: the low orders are exactly rational or algebraic.
3. U(0.3) = U(0.7) for every k, plausibly time reversal.
4. PSLQ fails on the exact degree-25 basis but finds the relation at degree 30.

## Files (<LAB>/seats/blind-1/, sha256)
- results.json: 05b681fadab0b2626c0fb71751db7159211aee9f7af2f8bff8834ff9188a637d (all keys; numbers as strings)
- ising_k.py: 90492d6a0ddff0e01e45cb6fb99aff877c855c80ec0753cb4e457a19fdad7d44
- barrier.py: eea90ef2e590d46aa50b43b45cb00133994b6e887124e69e884225bb1050df9f
- hp.py: 07d059bf1808c8728b7651731f1614f3ff92d15e48da118a8ac1737edd32c317
- collect.py: 805abe2bc150925686242b3dce45557d67d990a7e10487a082d4a12adf88ddd7
- ident_run.py: 60ccf4a21ced113dd0dc56229eb8e5b31769e3a2ab1c00fd5436b0523df6bbea
- fac3.py: 492f06989e777c23021c0630516f216d0f494d083b2ecf2a40fe4d6e54d442f6
- logrel.py: 675b7ad4734b91477ded0763f4fad1adc489ed5f3ce6efd9eebf89dfa7aff939
- hp_ising_0.5_k1_d300.json: 4756478ead9d04ceea88c1a30c764f4595db0bea32e048ebb659deba8ae49d56
- hp_ising_0.5_k2_d300.json: 9b8c095e402c8710cf2178e0c5901f8eb3de9b9cdd229b8c4495bc57862cbd33
- hp_ising_0.5_k3_d300.json: fecb88287ed298cf256f441e3e8d703771fb35de04fbaa0640df214d530c30e9
- hp_ising_0.5_k3_d1000.json: 54725d507962cea8537f6cac3eb82dd6be3aaec8dec99e17496c5d6d07c3f7c4
- hp_ising_0.5_k4_d300.json: eed1910607336e2110ad286a38309f09b34056d14a9ac896cf8c4db490cac658
- ident_k3_d30.txt: fe9c8399cba68bd7feaa3d97b76a8002a6e491788b35293ea47f987a04d35776
- ident_k3_d25_f700.txt: 189897367444124461a75c9db0bbf2c9e82d619f4a049525c136956f90109740
- Also in the folder (not hashed above): the a=0.7, a=0.3 and BSC run files hp_*.json, d50/d80 runs, ident_k3_d25.txt, pslq_probe.py, polyscan.py, irr.py, cmpT.py, and logs. All are hashed in results.json["sha256"] except the k5 file.

**Running process.** A capped pslq_probe.py job (degrees 26 and 27) may still be running in the background. It stops itself at its 900 s timeout and nothing in this report depends on it.