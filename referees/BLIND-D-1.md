> Saved by the lead from the hand-back (seat b5cf6486, 2026-11-28). The text below is the seat's report verbatim.

Write status: every file I wrote is in <LAB>/seats/blind-3, and no Write was refused. Following the harness rule against report files, I did not write a RESULT.md; this message is the full report.

**Disclosure (read first)**
1. **I saw target numbers by accident.** While grepping paper.md (<REPOS>/exact-channel-ceilings/paper.md) to find its definition section, the matching lines 87-89 of the results table appeared in my grep output. They show the trapdoor values (k=1 0.584962500722, k=2 0.583041217354, k=3 0.578638550260), the k=2 relation 2^16 a^13 = 3^3 5^5 (1-a)^5, and "field 13" and "field 44". Line 113 also showed (it lists the uncertified cells). I then read only lines 11-29 of paper.md, the setting. My trapdoor counts 13 and 44 match the field degrees I saw, so treat those two cells as not blind. Every other cell was computed without any target.
2. **I read more of PROOF-COLLAPSE.md than the pointer.** paper.md sends you to lines 112-116 of <REPOS>/certified-trapdoor-channel/proofs/PROOF-COLLAPSE.md. I needed the reward g and the coin chain behind it, so I read lines 1-124: definitions, Lemma C1/K and the start of Lemma C2. This is not a fenced path.
3. **Fenced paths were never opened.** That covers <LAB>/degree/**, NEXT-BOSS-MENU, REPORT-LANE-D and BAR-D. From the certificates I printed only the key names, spec, k and the "tight" field (script get_tight.py). I read xmodel3.py, which holds definitions only.
4. **The brief itself handed me no target number or functional form.**

**Method**
- **Object.** F(mu) = H(Y_t | Y_{t-k..t-1}) - sum_e mu_e Hc_e, with Q(q,y) = sum_e mu_e c_e(q,y) and T = Q(q,y)/Q(q). I derived this myself (docstring of chmodel.py), no outside source.
  - dF/dmu_e = r_e = -sum c_e(q,y) log2 T(y|q) - h_e.
  - Being critical on the face S means r_e = lam + phi(w_e) - E[phi(w')|e] for every e in S.
  - Equivalently, sum_e c_e r_e = 0 for every c in N = {zero-mass stationary signed measures on S}. For deterministic chains this is "every tied cycle has equal mean reward". It also covers the stochastic collapsed trapdoor chain.
  - Each such relation is a binomial in the T entries times primes. I clear the 2^(..) constants by taking the saturated integer lattice span_Q ∩ Z^(nT+nprimes).
- **Unknowns.** Window law mu and table entries T. Equations: stationarity, normalisation, T·Q(q) = Q(q,y), row sums, the binomials, plus nonvanishing of every T entry and every Q(q).
  - Count = vdim of the T-only part of a Groebner basis in a block elimination order, i.e. the projection onto table variables.
  - Galois structure: I factor the eliminant of a random integer linear form in T. The orbit holding the real optimum is located with a separate numerical optimiser (numopt.py).
- **Engines.** Singular 4.4.1, which I installed from conda-forge into WSL ~/mamba/envs/cas. Every run capped with ulimit -v 8000000 and at most 840 s. A second, independent engine is my own numpy homotopy-continuation-with-monodromy code (monod.py). I never used a linear-form parametrisation of mu.
- **Two counting conventions, because the brief is ambiguous here and the numbers differ:**
  - **N_full:** every T entry is its own variable and the lattice is saturated in the full table space, with symmetric mu. On the symmetric locus the binomials then turn non-primitive, which adds a sign-twisted copy. That is why N_full = 2×N_sym in Ising, trapdoor and DEC (the "7+7", "13+13" pattern).
  - **N_sym:** I identify flip-classes first, then saturate. RLL has no symmetry, so N_sym = N_full there.
  - The orbit holding the real optimum is the same under both, and that is the convention-free number.
- **Speed levers.** None of the lab's tricks fit except T4 (two primes for mod-p counts), which I used.
  - LLL-reduced lattice basis.
  - Random rational slices on mu where the critical mu-set has flat directions (T unaffected; checked with two slices).
  - Merging identical rational T functions, and per-context inverses.
  - Every encoding was cross-checked against the others on the small cells, with identical counts.

**Controls**
- **Toy (out/toy.sing, out/toy.log):**
  - x²y = 2, x + y = 3: hand count 3, orbits 1+2. Got VDIM 3, factors 1+2.
  - t³ = 4s, s + t = 1: hand count 3, irreducible. Got 3, irreducible.
  - Saturation removes the x = 0 root: 2.
- **Hand-derived DEC order 1** gives exactly the Groebner N_sym for all six eps values, including the 1/3 null (details below). It also gives the same F as the optimiser to about 1e-15.
- **Perturbed-constant nulls change both count and Galois structure:**
  - DEC k=1, eps 1/2 → 1/3: N_sym 1 → 4 (and N_full 3 → 8).
  - Ising k=2, coin 1/2 → 1/3: 7 → 16.
  - RLL-BSC k=1, p 1/4 → 1/3: 5 → 7.
- **Model checks:**
  - KKT residual on S ≤ 5e-8 at the numerical optimum, with all window-law values positive.
  - A global optimiser over all stationary laws never beat the face optimum (equal to 1e-16 on DEC and RLL).
  - The face optima reproduce the trapdoor values I accidentally saw (0.583041217, 0.578638550).
- **Monodromy versus Groebner, exact agreement at the target:** Ising k=2 (7), trapdoor k=2 (13), DEC 3/7, 1/10, 2/9 (8, 18, 14), RLL-BSC 1/4 k=1 (5), 1/5 k=1 (13, after widening the loop spread), RLL-BSC 1/4 k=2 (48; generic 54, 6 paths diverge), Ising k=3 seed 1 (25).
- **Convergence evidence:**
  - Char-0 Groebner where it finished.
  - Otherwise two primes, 32003 and 1000003, plus two different slices for trapdoor k=3.
  - Old versus LLL basis, and four encodings, all give the same counts.
- **Resume:** there are no checkpoints, so resume does not apply.

**Results**
- N = complex solutions with all T and Q(q) ≠ 0, counted in the T-projection.
- orbits = degrees of the Q-irreducible factors; opt = size of the orbit holding the real optimum.
- F = locator only, from SLSQP and lambda agreeing to about 1e-9; I trust 8 digits.
- Times: the small cells take 0.1-6 s in Singular. Ising k=3 char 0: 25 s. Trapdoor k=3 char 0 with modStd: 217 s (mod p: 2.5 s). RLL-BSC 1/4 k=2 char 0: 120 s. RLL-BEC 1/2 k=2 v1: 74 s (merge encoding: 0.2 s). RLL-BSC 1/5 k=2 mod p: 15 s.

| Cell | N_sym | N_full | Orbits | opt | F (bits) |
|---|---|---|---|---|---|
| Ising k=1 | 1 | 2 | 1 (full 1+1) | 1 | 0.584962501 |
| Ising k=2 | 7 | 14 | 7 (full 7+7) | 7 | 0.577700521 |
| Ising k=3 | 25 | 100 (mod 32003 only) | 25, irreducible over Q | 25 | 0.547993472 |
| Ising k=4 | WALL | WALL | – | – | – |
| Trapdoor k=1 | 1 | 2 | 1 (full 1+1) | 1 | 0.584962501 |
| Trapdoor k=2 | 13 | 26 | 13 (full 13+13) | 13 | 0.583041217 |
| Trapdoor k=3 | 44 | not computed (timeout) | 44, irreducible over Q | 44 | 0.578638550 |
| DEC 1/2 k=1 | 1 | 3 | 1 (full 1+2) | 1 | 0.701838731 = log2(7)/4 exactly |
| DEC 1/2 k=2 | 56, numerical only | not computed | not determined | not determined | 0.680922005 |
| DEC 3/7 k=1 | 8 | 16 | 8 (full 8+8) | 8 | 0.789889390 |
| DEC 1/10 k=1 | 18 | 36 | 9+9 (full 9+9+18) | 9 | 1.165526176 |
| DEC 5/8 k=1 | 10 | 20 | 5+5 (full 5+5+10) | 5 | 0.541310668 |
| DEC 2/9 k=1 | 14 | 28 | 14 (full 14+14) | 14 | 1.030986666 |
| RLL-BEC 1/2 k=1 | 1 | 1 | 1 | 1 | 0.396240625 |
| RLL-BEC 1/2 k=2 | 11 | 11 | 11 | 11 | 0.393451906 |
| RLL-BEC 1/2 k=3 | WALL | WALL | – | – | 0.393221956 |
| RLL-BEC 1/4 k=1 | 6 | 6 | 3+3 | 3 | 0.553178935 |
| RLL-BSC 1/4 k=1 | 5 | 5 | 5 | 5 | 0.162774057 |
| RLL-BSC 1/4 k=2 | 48 | 48 | 48 | 48 | 0.161436220 |
| RLL-BSC 1/5 k=1 | 13 | 13 | 13 | 13 | 0.230625385 |
| RLL-BSC 1/5 k=2 | 80 | 80 | 80, irreducible over Q | 80 | 0.228285681 |

Notes on the table:
- **Ising k=3:** monodromy gives 26 generic and 25 at the target (one path diverges).
- **Trapdoor k=1:** the window law is not unique; it has a 1-dimensional flat family.
- **Trapdoor k=3:** irreducible both by char-0 factorisation and by the mod-p patterns {16,28} and {2,10,32}. It has one flat mu-direction, which I cut with a slice. Monodromy: 46 generic.
- **RLL cells:** all of them except RLL-BEC 1/2 k=3 (a wall) have a flat mu-direction.
- **RLL-BSC 1/5 k=2:** no certificate exists in the release, so the tied set is all 8 allowed windows.
  - The count 80 agrees at p = 32003 and 1000003.
  - Irreducibility comes from the mod-p factor patterns at five primes, which share no proper subset sum (out/galois_modp.json); the char-0 Groebner run timed out.
  - Monodromy found only 79 distinct points (path jumping), so 80 from Groebner is the reported value.

**DEC order 1 by hand (general rational eps; script dec_closed.py, output out/dec_closed.json)**
- Bit-flip-symmetric stationary 3-window laws correspond to the change chain c_t = [x_t ≠ x_{t-1}], with p00, p01 = p10 = a, p11. Write e = eps.
- F = (1-e)² [ -p00 log2 p00 - 2a log2 a - p11 log2 p11 + a ] + (1-e)(2e-1) h(p00+a) + e(1-e)(a+p11).
- The critical point satisfies a² = 2·p00·p11. With u = a/p00 it satisfies **u·((u+2)/(u+1))^(2e-1) = 4^e**, and then p00 = 2/D, a = 2u/D, p11 = u²/D, with D = u²+4u+2. The positive root is unique because the left side is increasing for u > 0.
- Table entries: T(0|0) = (1-e)/(1+u), T(0|±) = 2(1-e)/(u+2), T(0|E) = 2(1-e)(1+u)/D, T(E|·) = e. The field generated is Q(u).
- Root equation for e = m/n in lowest terms:
  - P(u) = u^n (u+2)^(2m-n) - 4^m (u+1)^(2m-n) when 2m ≥ n;
  - P(u) = u^n (u+1)^(n-2m) - 4^m (u+2)^(n-2m) when 2m < n.
  - P has degree 2·max(m, n-m). For n even it splits as A² - B².
- Field degree [Q(u):Q] for the cells: 1/2 → 1 (u = 2, so F = log2(7)/4); 3/7 → 8; 1/10 → 9; 5/8 → 5; 2/9 → 14; null 1/3 → 4.
- Pattern: 2·max(m, n-m)/gcd(n, 2). This is checked by factorisation for these six values only; I have not proved irreducibility in general.

**Walls (honest)**
- **Ising k=4:** Groebner did not finish. Monodromy gives 100 generic solutions with two seeds, but the target endgame merged paths at well-conditioned points (path jumping), so there is no count.
- **DEC 1/2 k=2:** Groebner mod p timed out at 840 s in three encodings.
  - Monodromy gives 56 generic solutions with seeds 1, 3 and 4. Seed 4 tracked all 56 to 56 distinct target points with no failures. Seed 3 gave 54 distinct, with 2 path jumps.
  - So 56 is numerical evidence only, and the Galois orbits are not determined.
- **RLL-BEC 1/2 k=3:** Groebner mod p timed out at 840 s (Singular also ran out of memory with one encoding). Monodromy gives 256 generic solutions with two seeds, but the target gave 239 and 190 distinct points. That is an unreliable endgame; 256 is an upper bound only if the target fiber is finite.
- **Late finding:** after I made the monodromy step acceptance coordinate-wise, Ising k=3 with seed 2 also merged endpoints at the target. My numerical endgame is therefore not trustworthy on the large cells. Only the Groebner counts are claimed. The monodromy agreements listed above came from earlier versions of monod.py, which were not kept or hashed.

**Surprises**
- The N_full/N_sym doubling is an artefact of saturating before imposing symmetry. Its "−" branch, T^v = −c, cannot hold for positive tables.
- Every Ising, trapdoor and RLL eliminant whose Galois structure was resolved is a single orbit; the one exception is RLL-BEC 1/4 k=1, with two orbits of 3.
- In DEC, an even n splits the eliminant into two orbits.

**Files** (in <LAB>/seats/blind-3)
- results.json — per-cell counts, orbits and log names (sha256 4b5b81e32dd3de75ce29fddb86efeeea7548cb1af05e8e57ac4eaabe0e03ca7d)
- SHA256SUMS.txt — hashes of every script and output
- chmodel.py (d4f6ac7e20140b5270a62eab98a4f2d65a6550f75d7595c2eaaac83ece142da2), chsing2.py (f853856f9e5bd0ae58c1d409027d6e0fb84f0153977cd33ad566b1b387d10b4c), run_cell.py (2423a12515fd8abae03765173e3b2156484b4b9eeec1af6405dc9dabe0e252b0), monod.py (691f7c18de453ebd6167a1d947d531ad532136c73546d2fd60f2fcdd22e29a16), numopt.py (e0610befe80b5e1a7ce268a7850a45f569b8a4ba6362f7095136a02991a57b49), orbit.py (cfa5b035a3df256aa78e3b32ef4578eb0d126348b61d83b3d8a2e6338759b60f), dec_closed.py (e8e18679d537160c119fd6fe8c668ea40f905b37a312a9a0b75dd10f98f0f6c0), galois_modp.py (caf2de3523af6fe46cef3c96a8402c13ef0cdbfe94f44de5a828d9cdb6e6cf82), tight_sets.json (f1f0b7551ab8c1000a90d25dcd6f044ad7f01be5fda369cbbc1bd8e74770e7b4)
- out/ — Singular scripts and logs (*.sing, *.log, *.minpoly), monodromy logs and JSON, out/toy.log, out/dec_closed.json, out/galois_modp.json
- Install log: WSL ~/cas_install.log (conda-forge Singular)