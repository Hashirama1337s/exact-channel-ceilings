# RESULT-X: exact low-order dual ceilings (lane X), scored by the lane lead with the sealed verdict scripts

Seals: BAR-X 6f42977e2e -> VOID as sealed (verdict_x.out). BAR-X2 7b2ee0a667 -> FAILED (verdict_x2.out).
POST HOC rows are unsealed (posthoc/, posthoc_batch.log) and need their own bar or a referee before any claim.
Lean: k3lean/ChanX.lean, ledger de6e852c58 PASS (root brackets); teeth control fails as required.

## In plain words
Analogy: the best toll table of memory k ties several round trips at the same price; the ties are polynomial
equations, so 2^-U_k is always the root of an integer polynomial (proved in general for rational channel
probabilities, PROOF-X Theorem A; erasure entropies do not break this). At the lowest orders the equations are
strikingly simple (7 a^4 = 1 for the dicode erasure channel; 2^16 a^13 = 3^3 5^5 (1-a)^5 for the trapdoor channel at
order 2). One order higher they become dense polynomials of degree 25-48. Both sealed bars failed on their own terms:
the first on an instrument crash (trapdoor order 3) and nulls that could not fire, the second on a degree cap that the
recognition step could not reach; the repaired recognition (a better basis, found afterwards) certified the missing
cells in about a minute each, POST HOC.

## Scores as sealed
BAR-X (6f42977e2e): K1-K7 PASS; K8, K9 FAIL (crash on trapdoor order 3 left no value/support) -> VOID.
P1-P5, N1, N3, N4 FAIL as sealed; N2 PASS. Disclosed lead slips are on the ledger row.
BAR-X2 (7b2ee0a667): C1-C4 PASS; P1, P2, P3 FAIL (no certificate at degree cap 64 with power-basis recognition);
N3, N4 FAIL as sealed (their trapdoor order-3 halves could not run; the Ising order-3 / trapdoor order-2 halves fired).

## Exact table (a = 2^-U_k; K = field of the optimal test law; "cert" = full exact certificate (T)(P)(I)(D))

| channel | k | U_k | deg K | deg a | a in K | equation / minimal polynomial of a | support (pairs) | status |
|---|---|---|---|---|---|---|---|---|
| Ising(1/2) | 1 | 0.584962500721156 | 1 | 1 | yes | 3a = 2 | 6/8 | cert, sealed control |
| Ising(1/2) | 2 | 0.577700521285865 | 7 | 7 | yes | 16 a^7 = 27 (1-a)^3 | 6/16 | cert, sealed control |
| Ising(1/2) | 3 | 0.547993471940176 | 25 | 25 | yes | degree-25 polynomial of RESULT-ICF | 20/32 | cert, sealed control |
| Ising(1/2) | 4 | = U_3 exactly | 25 | 25 | yes | same polynomial, same root (PLATEAU) | 32/64 | cert, sealed control |
| trapdoor | 1 | 0.584962500721156 | 1 | 1 | yes | 3a = 2 (reproduces 1911.02113 Thm 7) | 8/8 | cert, sealed control |
| trapdoor | 2 | 0.583041217353709 | 13 | 13 | yes | 2^16 a^13 = 3^3 5^5 (1-a)^5 | 8/16 | cert, sealed run |
| trapdoor | 3 | 0.578638550259688 | 44 | 44 | yes | dense degree 44, leading 189 = 3^3 7, constant 2^24 5^5 (posthoc/trapdoor_k3.json) | 20/32 | cert, POST HOC |
| trapdoor | 4 | 0.5761557067 (float) | > 64 or unrecognised | - | - | - | 38/64 | beyond reach |
| DEC(1/2) | 1 | 0.701838730514401 | 1 | 4 | no | 7 a^4 = 1, i.e. U_1 = (1/4) log2 7 | 8/8 | cert, sealed run |
| DEC(1/2) | 2 | 0.680922005406052 | 28 | 224 | no | a^8 in K (posthoc/dec_1-2_k2.json) | 16/16 | cert, POST HOC |
| DEC(1/2) | 3 | 0.676315704753897 | - | - | - | - | 32/32 | beyond reach |
| RLL-BEC(1/2) | 1 | 0.396240625180289 | 1 | 4 | no | 3 a^4 = 1 (reproduces 1609.00189 Thm 3(1)) | 5/5 | cert, sealed control |
| RLL-BEC(1/2) | 2 | 0.393451906399692 | 11 | 88 | no | a^8 in K, K of degree 11 (results/rllbec_1-2_k2.json) | 8/8 | cert, sealed run |
| RLL-BEC(1/2) | 3 | 0.393221956278777 | - | - | - | - | 13/13 | beyond reach |
| RLL-BEC(1/4) | 1 | 0.553178934957058 | 3 | 48 | no | 343 y^3 + 330 y^2 + 461 y = 1, y = a^16 | 5/5 | cert, sealed run (N2 PASS) |
| RLL-BSC(1/4) | 1 | 0.162774056820473 | 5 | 40 | no | 186624 y^5 - 1178793 y^4 + 51274944 y^3 - 148801536 y^2 + 2699865856 y = 2^30, y = a^8 | 5/5 | cert, sealed run |
| RLL-BSC(1/4) | 2 | 0.161436219986844 | 48 | not computed (a^64 in K) | no | posthoc/rllbsc_1-4_k2.json | 8/8 | cert, POST HOC |
| RLL-BSC(1/4) | 3 | 0.161125011427449 | - | - | - | zero loop NOT in the support | 10/13 | beyond reach |
| RLL-BSC(1/5) | 1 | 0.230625385199969 | 13 | not computed (a^25 in K) | no | results/rllbsc_1-5_k1.json | 5/5 | cert, sealed run (descriptive) |
| RLL-BSC(1/5) | 2 | 0.228285681380926 | - | - | - | equals 2303.18008 Thm 9 value 0.2282856814 to 1e-9 | 8/8 | beyond reach (K7 PASS) |
| Ising(1/4) | 2 | 0.625179929780687 | > 64 or unrecognised | - | - | support differs from Ising(1/2) | 10/16 | beyond reach |

"beyond reach" = no integer polynomial of degree <= 64 with about 2900 digits for the first table entry: evidence that
the degree exceeds 64, not a proof. U values are truncated, not rounded.

## Nulls
- Fake tight trips (a detour whose toll is below the tied value added to the tight set): identity check fails on
  Ising order 3 and trapdoor order 2 (sealed BAR-X2 runs) and on trapdoor order 3 (POST HOC).
- Tampered table (+-1/1000 in one row): refused on DEC(1/2) order 1 (BAR-X), trapdoor order 2 (BAR-X2), trapdoor
  order 3 (POST HOC). On Ising and trapdoor the refusal comes from the identities (I), not from the primal system (P).
- Parameter nulls: RLL-BEC eps 1/2 -> 1/4 changes K from Q to a cubic field (sealed, PASS). Ising p 1/2 -> 1/4 changes
  the support (6 -> 10 pairs); the hand-derived binomial 2^32 3^9 x^29 = 13^13 (1-x)^13 assumed the old support and
  FAILED as sealed.

## UNTESTED observations (leads, not claims)
1. Binomial ladder: (a, 1-a) exponents (1,1), (7,3) for Ising and (1,1), (13,5) for trapdoor, constants n^n.
2. DEC(1/2) U_1 = (1/4) log2 7 next to RLL-BEC(1/2) U_1 = (1/4) log2 3: a closed form in eps for DEC order 1 probably
   exists (Thangaraj-type); not derived.
3. Only the primes 2, 3, 5, 7 appear in leading and constant coefficients (Ising-3: 2^2 3^2 and 2^13; trapdoor-3:
   3^3 7 and 2^24 5^5).
4. The Ising support changes between p = 0.3 (referee: old support) and p = 0.25 (10 pairs): a transition in p.
5. Step sizes U_k - U_(k+1) alternate large/small in k for Ising and trapdoor (floats, k <= 8).
6. RLL-BSC(1/5) order 2 equals the two-step delayed-feedback bound of 2303.18008 Thm 9 to 1e-9 (floats).

## Lever found (for the next bar)
Recognition in the dual basis theta^i / f'(theta) instead of powers of theta: trapdoor order 3 (degree 44) went from
"not found at 9000 digits" to certified at 3000 digits in 74 s. The cells still out of reach need either a higher
degree cap with this basis or a symbolic route.
