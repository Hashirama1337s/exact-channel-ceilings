> Saved by the lead from the hand-back (seat 5036e94c, 2026-11-28). The text below is the seat's report verbatim.

RESULT.md was not written: the lab brief says seats don't write report files, so this message is the full report. The data is in results.json (paths at the end).

# Blind-2 report: order-k dual-capacity bounds U_k, primal route

## Disclosures (brief hygiene and fences)
- **Targets I was given:** the brief named the Ising control values (U_1 = log2(3/2); 2^-U_2 is a root of 16a^7 = 27(1-a)^3; U_3 = U_4). I computed them without imposing any form: the integer-relation search had no basis restriction. All three came back out.
- **Other numbers I saw:** the two published READMEs print higher-order certified ceilings (orders 10 to 15), the published RLL-BEC(0.5) ceiling 0.39624062518 and the trapdoor bound log2(3/2). These bear only on k=1 controls. No k≥2 target was visible.
- **Fences:** I never opened anything under CHANNELS/exact/**, seats/referee-1/** or CONJECTURES-2026-11-27/**.
  - The session's default working directory was CHANNELS/exact. I never read or ran anything there; all work ran from seats/blind-2.
  - I listed the CHANNELS/ and atlas/ folders, which showed only file names.
- **Brief paths that don't exist:** <LAB>/atlas/atlas_verify_ub.py and <TRAPDOOR>/PROOF-COLLAPSE.md are not at those locations. I read the only files with those names, within the allowed line ranges:
  - <LAB>/atlas/seats/design-1/engine/atlas_verify_ub.py, lines 1-40
  - <TRAPDOOR>/build-ub3/PROOF-COLLAPSE.md, lines 100-130
- **Reused code:** I read my lab's earlier blind-1 solver (ising_k.py, barrier.py, hp.py) and generalised it into new code in blind-2.
- tricks checked: T7 (curve ladder), which doesn't apply here. No run went over about 2 minutes except the background LLL sweeps (about 13 min, in chunks of 10 min or less).
- resume_tested: not applicable. Nothing checkpoints, and nothing from python-flint is pickled.

## Method
The derivation is in NOTES-blind2.md.
- **Reward (my own derivation):** D(P_{Y^n|x^n,s0} || Q_T) = Σ_t E[-ln T(Y_t | Y_{t-k..t-1})] - H(Y^n | x^n, s0). Each step's expectation depends only on one edge e of a finite graph or MDP:
  - **Input-driven channels (Ising, DEC, RLL+BEC, RLL+BSC):** e is the input window (x_{t-k-1}..x_t), with H = Σ_t H(Y_t | x_{t-1}, x_t).
  - **Trapdoor:** the state is (S_{t-k-1}, x_{t-k..t-1}) and the action is x_t. The state bit moves by the ball kernel, and H(Y^n | x^n, s0) = Σ_t P(x_t ≠ S_{t-1}) bits, because the coin can be read off the output. The policy may depend on the state bit, as the brief allows.
- **Primal side:** U_k = max over stationary edge (or state-action) measures μ of the concave F(μ) = H_μ(Y_t | Y_{t-k..t-1}) - Σ_e μ_e Hc_e. Its gradient is r(T(μ)).
- **Pipeline:**
  1. A float log-barrier Newton (eps down to 1e-14) finds the support.
  2. An mpmath Newton on the KKT system solves on that support: r_e(T(μ)) = λ + Σ P h - h(src) on the support, plus flow balance and normalisation.
  3. The dual side is evaluated independently on the induced T at full precision. For graphs this is Karp's maximum cycle mean over all edges, with no potentials. For the trapdoor it is Howard policy iteration followed by rho_cert = max over all state-actions of (r + Ph - h), which is an upper bound for any h.
  4. The reported gap is dual minus primal.
- **Integer relations:** found by python-flint LLL on (1, y, …, y^D) with y = a^M, using about 60% of the trusted digits. Each relation is then checked three ways:
  - **Holdout:** it must hold on all trusted digits.
  - **Perturbation null:** perturbing y must kill it.
  - **Height budget:** deg·log10(H) must be below 0.8 × the digits used to find it.

  Once a's polynomial is known, the exact minimal polynomials of a^M come from the characteristic polynomial of the companion matrix raised to the power M. When a relation is first found at some M > 1, a's polynomial comes from factoring P(z^M) exactly. Irreducibility was checked with both flint and sympy.

## Controls (all passed)
- **Ising:** U_1 = 0.58496250072115618145373894394781650875981440769248106045575 = log2(3/2), so a = 2/3 (lab identify: PASS).
- **Ising k=2:** the free search found 16a^7 + 27a^3 - 81a^2 + 81a - 27 = 16a^7 - 27(1-a)^3. Lab identify: PASS, holdout residual 4.67e-1299.
- **Ising plateau:** U_3 - U_4 = 0.0 at 1300 digits, and both share one irreducible polynomial of degree 25 and height 10^6.70. U_5 = 0.547314072462716 in floats, below U_4, so the plateau holds only between k=3 and k=4.
- **Trapdoor k=1:** U_1 = log2(3/2) to 1300 digits. This matches the Huleihel et al. Thm 7 bound as cited in our trapdoor README (snippet only; I did not open the paper).
- **RLL-BEC k=1:** U_1 = 0.396240625180289… = log2(3)/4, matching the published ceiling 0.39624062518 in the README. Lab identify PASS, relation [-4, 0, 1, 0, …], holdout 1.19e-1001.
- **Reward instrument:** brute-force D(P || Q_T) over all output words equals the boundary term plus the sum of edge rewards, to 1e-15. Checked for trapdoor k=2,3, DEC k=2, Ising k=2 and RLL-BSC k=2, with random T and random input words.
- **Trapdoor dual cross-check:** I enumerated every deterministic policy (256 at k=2, 65,536 at k=3), each evaluated by row-renormalised P^(2^24). The best gain equals the policy-iteration dual to 13 digits: 0.5830412173537 at k=2 and 0.5786385502597 at k=3.
- **Nulls:**
  - Perturbing one row of T by 1e-4 or 1e-6 raises the dual above the primal linearly in the perturbation (for example trapdoor k=2: +1.44e-4 and +1.44e-6 bits), so the sandwich has teeth.
  - BSC p = 0.26 instead of 1/4 gives U_2 = 0.14945, so the parameter is live.
- **M-scan control:** RLL-BEC k=1 gives a of degree 4 that is a polynomial in a^4, and the a^4 minimal polynomial has degree 1 (3a^4 = 1).

## Convergence
- Every cell was solved at 80, 200, 300, 1000 and 1300 digits. The three cells not identified at first (trapdoor k=3, DEC k=2, RLL-BSC k=2) were also solved at 2000 and 2600 digits.
- Trusted digits = agreement between the two highest precisions, capped by the primal/dual gap, minus 5. That gives about 992 digits, or about 1992 for the cells run to 2600.
- The primal/dual gap is at the working-precision floor in every cell (about 1e-1001 at 1000 digits, 1e-1301 at 1300, 1e-2600 at 2600).
- **Singular Jacobians:** for trapdoor k=3, DEC k=1,2, RLL-BEC k=1,2 and RLL-BSC k=1,2 the KKT Jacobian is rank-deficient by 1 or 2. That means the optimal measure μ is not unique while T and U are. I used a minimum-norm SVD Newton step there; the sandwich still closes to working precision.
- **Undefined T rows:** zero in every cell (no off-support edge reaches an output past the optimum leaves undefined).

## Results
U_k is in bits and a = 2^-U_k. Values are shown to 60+ digits; about 990 digits are trusted (about 1990 where noted), and the full strings are in results.json.

**(1) Trapdoor k=2**
- U_2 = 0.583041217353709385732758026354010780471246290533988473013561317832
- a = 0.667555079532154884280560394503445442364008150162899995425258145430
- Primal/dual gap 1.86e-1300; support 8 of 16 edges. The optimal policy depends on the state bit.
- a has an irreducible polynomial of degree 13 and height 84375: 2^16 a^13 = 3^3 · 5^5 · (1-a)^5.
- My guarded check passed, with relation found on 595 digits, holdout residual 2.0e-1296, and height budget 77.0 of 476. Lab identify returned NO RELATION (find step); see surprise 1.
- Every a^M (M up to 64) also has degree 13. a itself is the low-degree object.

**(1) Trapdoor k=3**
- U_3 = 0.578638550259688483480466855863798301427393991948788734158549221747
- a = 0.669595366471799010491163181860628115659063753765616812649182529875
- Gap 1.46e-2600 at 2600 digits; support 20 of 32 edges; about 1992 trusted digits.
- a has an irreducible polynomial of degree 44 and height 10^14.43, leading coefficient 189, constant 52428800000. Coefficients, low to high:
  52428800000, -734003200000, 4771020800000, -19084083200000, 52494336000000, -105119744000000, 158220288000000, -181609717760000, 156260065280000, -85435105280000, -15554680640000, 127401527680000, -222589302720000, 272219556096000, -266651662732800, 217317729305600, -137150426938752, 36636874643328, 61779072467968, -127623752048064, 146745255014528, -129880768721536, 96431626350400, -59620769418080, 26447619900144, -1589392848560, -12699009804576, 17388945045248, -15657328384448, 11166566572248, -6642132959696, 3343025124616, -1424786582048, 516371597312, -159175446338, 41113018314, -9106097457, 1702785908, -203673730, 28496372, -189556, -290116, 8716, -1566, 189
- Guarded check passed: found on 1195 digits, holdout 5.58e-2594, budget 635.1 of 956, null passed.
- The relation also holds on the separate 1000-, 1300- and 2000-digit solutions (|P(a)|/H = 7.7e-1009, 2.4e-1308, 2.1e-2008). It needs more than 595 digits to appear: the search at 595 digits found nothing.
- a^M has degree 44 for every M up to 64. a itself is the low-degree object.

**(2) DEC(1/2) k=1**
- U_1 = 0.701838730514401026860492329307957702160256656491535195919322931018 = log2(7)/4
- a = 7^(-1/4) = 0.614788152951264365216339305530187813028575101890468003657785130524
- Gap 1.3e-1301; support 8 of 8 edges.
- a has degree 4 (7a^4 - 1, irreducible) and only a^4 is low degree: it is rational (degree 1).
- Lab identify on U·ln2 against logs of small primes: PASS, 4·U·ln2 = ln 7, holdout 4.76e-1001. On the polynomial basis lab identify returned NO RELATION, because the polynomial has no linear term.

**(2) DEC(1/2) k=2**
- U_2 = 0.680922005406052088013124346573760744998067506654352655710123442841
- a = 0.623766506943793734599435942531667182933339568572435168710396031567
- Gap 0.0 at both 2000 and 2600 digits; support 16 of 16 edges.
- **Not identified:** no relation of degree up to 160 for any M in {1, 2, 4, 8, 16, 32, 64}, within height budget deg·log10(H) < 956 (found on 1195 of 1993 trusted digits). The lab log-prime probe also found NO RELATION.
- This is a floor, not an exclusion (truncated scan). At M=64 the search returned one spurious degree-1 hit caused by the tiny value of a^64; the holdout correctly rejected it (FAIL, 7.6e-14).

**(3) RLL + BEC(1/2) k=2**
- U_2 = 0.393451906399692652905434092859237489748827286618477767992834130480
- a = 0.761305862841903679329909137533324257261810282318783425472030326348
- Gap 6.4e-1302; support 8 of 8 edges.
- Nothing found for a itself up to degree 48 at 595 digits. a^2 has degree 44, a^4 degree 22, and a^8 degree 11 with height 532194: 4436y^11 - 80874y^10 + 380381y^9 - 532194y^8 - 5228y^7 - 9703y^6 + 7214y^5 - 325y^4 + 263y^3 + y^2 + 5y - 1 = 0, where y = a^8.
- Guarded check passed (holdout 4.46e-1298, budget 63.0 of 476). Lab identify also PASSED at M=8 and M=16; it returned NO RELATION at M=32.
- Exact descent: a's minimal polynomial has degree 88, irreducible (flint and sympy), and contains only powers of a^8. So only a^8 is low degree.

**(4) RLL + BSC(1/4) k=1**
- U_1 = 0.162774056820473155047504572667161482657563590962572164556282227645
- a = 0.893305743688170432243752027898369259176061606523061611294740925125
- Gap 1.1e-1301; support 5 of 5 edges.
- a has degree 40, irreducible, and its polynomial contains only powers of a^8. With y = a^8: 186624y^5 - 1178793y^4 + 51274944y^3 - 148801536y^2 + 2699865856y - 1073741824 = 0. Height 10^9.43; 186624 = 2^8·3^6 and 1073741824 = 2^30.
- Guarded check: a at degree 40 passed (holdout 1.25e-1290, budget 377 of 476), and a^8 at degree 5 passed separately (budget 47 of 476).
- Lab identify was not run at degree 40 (above 16, too slow in pure-Python PSLQ). Only a^8 is low degree.

**(4) RLL + BSC(1/4) k=2**
- U_2 = 0.161436219986844136021625272018370859009889853283114162508279398552
- a = 0.894134506235043954694436636270932976878049714637568022268777264277
- Gap 1.8e-2601; support 8 of 8 edges.
- **Not identified:** no relation of degree up to 160 for any M in {1, 2, …, 64}, same budget and floor caveat as DEC k=2. The log-prime probe also found NO RELATION.

**Ising k=3 polynomial (control, degree 25, low to high):** -8192, 57344, -172544, 352256, -702464, 1328128, -2035712, 2746112, -3624128, 4423259, -4893656, 5067540, -4773584, 4142058, -3488864, 2722588, -1852408, 1091747, -548312, 231768, -82632, 24848, -6024, 1128, -192, 36. a = 0.683970746847758391215251783425502132736524269734070158951920446140.

**Plateaus up to k=5 (floats):** apart from Ising k=3 to 4, none. U_k falls strictly in every channel. The smallest drop is RLL-BEC from k=4 to k=5, 2.0e-6, against float gaps of 1e-14. Float U_k for k=1..5:

| channel | k=1 | k=2 | k=3 | k=4 | k=5 |
|---|---|---|---|---|---|
| trapdoor | 0.584962500721 | 0.583041217354 | 0.578638550260 | 0.576155706703 | 0.575689544877 |
| DEC | 0.701838730514 | 0.680922005406 | 0.676315704754 | 0.675322355017 | 0.675080351070 |
| RLL-BEC | 0.396240625180 | 0.393451906400 | 0.393221956279 | 0.393200726692 | 0.393198700302 |
| RLL-BSC | 0.162774056820 | 0.161436219987 | 0.161125011427 | 0.161081643514 | 0.161044190838 |

## Surprises
1. **The lab identify tool couldn't confirm most of these polynomials. Neither failure is a sign the relations are wrong:**
   - It requires a nonzero coefficient on x itself, so polynomials without a linear term (7a^4 - 1, and any polynomial in a^8) always return NO RELATION.
   - Its PSLQ tolerance, 10^-(find-3), is below the rounding floor of about H·10^-find once the height H is above roughly 10^3. Reproduction: the exact minimal polynomial of a^4 for Ising k=2 (degree 7, height 1.56e7, which I also confirmed with an exact resultant) gives FAIL holdout at 117 find digits and NO RELATION at 150.

   So the polynomial identifications rest on my own guarded check (same three guards, with a height-aware tolerance) plus exact algebra. Lab identify confirmed the k=1 log identities and RLL-BEC a^8 / a^16. Lead: please judge whether this meets the identify.py-only rule.
2. **Trapdoor k=2 has the same shape as Ising k=2:** 2^16 a^13 = 3^3 5^5 (1-a)^5 versus 2^4 a^7 = 3^3 (1-a)^3. At k=3 the polynomials are no longer of that two-term type (degree 25 and 44). (UNTESTED pattern.)
3. **Several k=1 values are logarithms in closed form:** DEC(1/2) k=1 = log2(7)/4, RLL-BEC(1/2) k=1 = log2(3)/4, and trapdoor k=1 = Ising k=1 = log2(3/2).
4. **Power structure:** for erasure and BSC channels, a's minimal polynomial contains only powers of a^8 (RLL-BEC k=2, RLL-BSC k=1) or a^4 (k=1 cells). For trapdoor and Ising, a itself is the low-degree object.

## Files
All in <LAB>/seats/blind-2/. sha256 values:
- results.json: 2270e0b53de618fb02b53271bf9b966529e525ae5253960e71e34ab3c400002a
- NOTES-blind2.md (derivation): c4c8e13218c490c46c06bd3b078c33df1b0d37e9c30c5f5c5fbff96b3557ce74
- chan.py: 348fb345c9fda9c03f66a6d9867be178eb0a72c1873077f5ef7156a2d9dd55df
- hpn.py: 7740bdfcd6aca10ec316a3409345082017b9f3057dd5f141c3545af0d7ccf232
- runall.py: be0e278a3b156746735b25a66763a3df45520e6d3ccb1cdc7d8adb9baabaca48
- ident.py: 81055a14d0cb095dfbf927e170414a3984da4a3079a720337bf5fa51f25a6640
- scoutM.py: c157f3e58d4cbabafe3fdac67d35284f205b41c153a5fab73695cabd5d122883
- analyze_scout.py: 62dac3a7e058fdfcaa3b7e7fdd4b85defd31809047dbd7038c100b22f8e716f9
- descend.py: ac9f6004bf1a4f638ada534aef701e6f416b924f66c216585cb6a088d8fc1de9
- compile.py: 3ea58a67a9836574804e13bfe1656bf50eae34b5521b735e22ea1f628a8edb8f
- nullctl.py: 660590596d24e5fd4dc62a175af32ef6268e1afc1880b6891f2800f2f14e9b7f
- ctl_reward.py: d3efa75cb9cad2f6b6fc0cf2662e65d730b44cfdf724634217342cb4073fb5cc
- polenum.py: 9157367afe0bf11dd59b5a9a7e881cf7beb6b3656a6ca67f75d7183371e8c128
- logprobe.py: f08d7f9b90c247a2b1a63769bdecf539cb57f218c9e547923e46f863429ec049
- xcheck_t3.py: 52f3056c5ff22632d73b939215254f08e5cc782fa31aa074d4a86ffbf78f7885
- runs/descend.json: 6f1f7a52adb56cc7be16d97571c50b649f478948d6b992b15c5a29f4e486bbc7
- runs/analyze_trapdoor_k3.json: 55a98d7258d65f1563675262539bbcf87e8f7c14443796fb179fa2b8aa58bea1

Other files in runs/:
- Solver outputs: hp_<cell>_d{80,200,300,1000,1300,2000,2600}.json
- Scans: ident_<cell>.json, scout_*_d2600.json
- Logs: ident.log, ident2.log, sweep2.log, float_all.log, nullctl.log, logprobe.log, polenum_k3.log, runall_*.log