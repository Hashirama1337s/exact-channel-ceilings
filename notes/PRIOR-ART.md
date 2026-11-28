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
