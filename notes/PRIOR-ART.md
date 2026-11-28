# Prior work: what we opened, what it says, what we did not open

Moki & Julio (AI-assisted) · version 1.0

## In plain words

Before saying anything about what is or is not in the literature we searched for it and read the sources. This file lists every source the release leans on, with the place in the source, and it lists the sources we could not open. It is a summary, written for this release, of three internal search reports dated 27 and 28 November 2026 (arXiv, Zenodo, INSPIRE, and the papers citing the main sources). A search that finds nothing is a floor on what exists, never a proof that nothing exists.

Labels: OPENED = we read the text or the figure. NOT OPENED = we could not get the text; nothing is concluded from it.

## Sources opened

| source | what we use | place |
|---|---|---|
| Huleihel, Sabag, Permuter, Kashyap, Shamai, IEEE Trans. Inf. Theory 67(9), 2021; arXiv:1911.02113. OPENED (journal text and arXiv v3) | the duality bound with Markov output models (method) | Sec. III |
| same | trapdoor order-1 ceiling $`\log_2(3/2)`$ | Theorem 7, Appendix D |
| same | Ising order-3 bound as a minimisation under four polynomial constraints, "approximately 0.5482" | Theorem 8, eq. (20), Appendix E |
| same | the quote "0.5451 ≤ C_Ising ≤ 0.551", attributed to Sharov and Roth | eq. (19) |
| same | "the minor improvement seen when k is increased" (Ising, orders above 3) | Sec. V-B |
| same | dicode erasure: curves "UB - Markov (k = 1)" and "(k = 2)", numerical only; Theorem 9 (a 3-node graph, equal to the feedback capacity) | Sec. V-C, Fig. 5 |
| Thangaraj, IEEE Trans. Inf. Theory 63(11), 2017; arXiv:1609.00189. OPENED | the bound as a common length-normalised cycle metric | Theorem 1, Sec. IV |
| same | no-two-ones erasure, order 1: $`(1-\varepsilon)^2\log_2(1/\beta) + \varepsilon(1-\varepsilon)\log_2(2-\beta)`$ with $`\beta^{2(1-\varepsilon)} = 1-\beta`$ | Theorem 3(1) |
| same | order 2 and flip-channel expressions that we could not reproduce numerically as printed | Theorems 3(2), 6 |
| same | "In general, for discrete channels, an algebraic characterization is possible" | Sec. III-C |
| same | "we have not made an attempt to prove the same" (global optimality of its test laws) | Sec. IV-E |
| same | the order-1 expression "is reminiscent of the noiseless capacity of (1, ∞) sequences" | Sec. III-A |
| Sharov, Roth, IEEE Trans. Inf. Theory 63, 2017, 2338-2356, DOI 10.1109/TIT.2016.2645560. OPENED (author copy; the conference version was also opened) | lower-bound functional, conditioning on $`X_1`$ | Theorem 2.1, eq. (4) |
| same | proof step "$`Y_i`$ does not depend on $`Y_1^{i-\zeta}`$ given $`X_{i-\zeta}`$" | Appendix A, before eq. (40) |
| same | the plotted lower bound $`\rho(6,7,p)`$ with axis ticks 0.551, 0.545, 0.511; the string 0.5451 does not occur in the paper | Fig. 4 |
| same | "The lower bound of Theorem 2.1 arises after assuming a certain Markovian property on the distribution of X" | Sec. II, after Example 2.3 |
| same | upper bound 0.551; feedback capacity "approximately 0.575522" quoted from earlier work | Theorem 2.2; Sec. I |
| Huleihel, Sabag, Permuter, Kostina, arXiv:2303.18008. OPENED | trapdoor with delayed feedback: numerical values only at delays above 2; no exact order-2 or order-3 ceiling | Sec. VI |
| our own earlier releases (DOI 10.5281/zenodo.24443961, 10.5281/zenodo.24472620) | certified decimal ceilings for the trapdoor, dicode erasure and no-two-ones channels; no exact forms. The decimal 0.701838731 for the dicode order-1 ceiling at eps = 1/2 appears in a design note of the second release | notes/DESIGN-ATLAS.md there |

## Not opened

- The conference version of arXiv:1911.02113 (ISIT 2019, DOI 10.1109/ISIT.2019.8849776) and the first author's doctoral thesis. Either could contain a formula for the dicode order-1 curve.
- Mohanan, Rajagopalan, Thangaraj, ISIT 2018 (DOI 10.1109/ISIT.2018.8437790), whose abstract mentions analytic upper bounds for an input-constrained flip channel, and Mohanan, Thangaraj, IEEE Trans. Commun. 67(10), 2019 (DOI 10.1109/TCOMM.2019.2927209). Either could contain low-order expressions related to our no-two-ones flip rows.
- The publisher's typeset version of the Sharov-Roth journal paper.

## What the searches found and did not find

| statement in this release | search result |
|---|---|
| Theorem A (for input-driven channels and the trapdoor collapsed chain with rational parameters, the order-k optimum is minus the logarithm of an algebraic number) | only the informal remark of arXiv:1609.00189, Sec. III-C, for a restricted family; no theorem, proof, degree or polynomial found |
| Ising order 2: $`16a^7 = 27(1-a)^3`$ | not found |
| Ising order 3: degree-25 minimal polynomial | the bound is published (Theorem 8); its exact value and polynomial were not found |
| Ising $`U_3 = U_4`$ | not found; the nearest sentence is "minor improvement seen when k is increased" |
| trapdoor orders 2, 3 exact | not found |
| dicode erasure order-1 closed form; $`\tfrac14\log_2 7`$ | the curve is published as numerics (Fig. 5); the formula and the exact value were not found |
| counting law | not found; its no-two-ones instance follows from Theorem 3(1) of arXiv:1609.00189 at eps = 1/2 |
| certified window for the Ising capacity | not found |

## Added in version 1.1: the degree rule and the dicode irreducibility

Search reports dated 28 November 2026. Labels as above.

| source | what we use | place |
|---|---|---|
| Catanese, Hosten, Khetan, Sturmfels, "The maximum likelihood degree", arXiv:math/0406533; Amendola and others, arXiv:1703.02251; Nie, Ranestad, Sturmfels, arXiv:math/0611562. Abstracts OPENED; arXiv:1703.02251 "Cor. 8" NOT CHECKED | the frame of the degree rule: the algebraic degree of an optimum is bounded by a count of complex critical points; "the ML degree is equal to the degree of the toric variety for generic scalings" | abstracts |
| Ljunggren, Math. Scand. 8 (1960) 65-70, DOI 10.7146/math.scand.a-10593. OPENED (page image) | the device k = g h*; its theorem is for coefficients +1 and -1 only | p. 65 |
| Filaseta, "On the factorization of polynomials with small Euclidean norm" (1999). OPENED | "classify all polynomials f(x) ... with a fixed value of the Euclidean norm ... we base our approach on the work of Ljunggren"; also its account of Mills (1985) filling gaps in Ljunggren | pp. 1-3 |
| Fried, Schinzel, "Reducibility of quadrinomials", Acta Arith. 21 (1972) 153-171, DOI 10.4064/aa-21-1-153-171 (and the 2001 corrigendum, which does not touch Theorems 2, 3). OPENED | Theorem 2: for fixed coefficients a quadrinomial is reducible only for listed reasons, or if it is q1(x^v) with q1 reducible of degree below a constant C; for our coefficients that constant is above 10^899 (our derivation from the theorem) | p. 154 |
| Filaseta, Ford, Konyagin, Illinois J. Math. 44 (2000) 633-643. OPENED as restated in arXiv:2209.08449, Theorem 2.1 | covers n at least max(2 x 5^29, ...) for our families (our derivation) | Thm 2.1 |
| Sawin, Shusterman, Stoll, arXiv:1803.10811 (Acta Arith. 192, 2020). OPENED | Theorem 1.6: would cover n > 255 abs(m) + 128 if our pair is "robust" in its sense, which we did NOT check | p. 4 |
| Finch, Jones, Integers 6 (2006) A16. OPENED | irreducibility criterion for quadrinomials with coefficients +1, -1 only | abstract |
| Jankauskas, Glasnik Mat. 45 (2010) 31-41, DOI 10.3336/gm.45.1.03. OPENED | a worked use of Ljunggren's method at another fixed norm (x^i + x^j + x^k + 4) | pp. 31-32 |

Not opened: Mills, Math. Scand. 57 (1985) 44-50 (known to us only through Filaseta 1999).

| statement in version 1.1 | search result |
|---|---|
| irreducibility of x^(n+m) + x^n - 2x^m - 1 and x^(n+m) + x^n - x^m - 2 for all 1 <= m < n | not found; published theorems cover very large degrees only (rows above); no paper found that treats these two families |
| degree n + abs(m) of the dicode order-1 ceiling field | not found outside our own version 1.0, which listed four such degrees as an observation |
| degree rule for channel ceilings (count of solutions of a tie system) | the principle is the ML-degree one (first row); no application to channel capacity bounds found |
