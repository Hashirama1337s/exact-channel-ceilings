# BAR-D2 (second seal of lane D): the count names the degree of a cell before it is certified

Follows BAR-D (seal 8fa58e0cf4, settled FAILED as sealed on its null item NA only; content items P1, P1x, P3 held; stop
rule: CONTINUE). Frame and credit as in BAR-D: the count of complex solutions as a degree bound is the maximum-
likelihood-degree / algebraic-degree frame (arXiv:math/0406533, arXiv:math/0611562, arXiv:1703.02251); nothing here
is claimed as new.

## In plain words

Analogy: weighing a parcel before opening it. For a cell with no certificate we take the tied set from the ordinary
decimal solve, count the complex solutions of its tie system, and write that number down as the field degree. Only then
do we run the exact builder, with its degree cap set to the predicted number, and check that the certified field has
exactly that degree. On the 17 cells of BAR-D (11 certified earlier, 6 certified inside that bar) count and degree
agreed every time; this bar tests the rule where the degree is not known to anyone.

## Targets (fixed here)

- Target A (scored; the bar's verdict): the no-two-ones flip channel RLL-BSC(1/5) at order 2. On file before this bar:
  two earlier builder runs ended INCONCLUSIVE at degree cap 64 (exact/results/rllbsc_1-5_k2.json and
  exact/posthoc/rllbsc_1-5_k2.json: "no integer polynomial of degree <= 64"), so the degree is unknown and probably
  above 64 or the old recognition failed.
- Target B (scored separately, does not enter the bar's verdict): Ising at order 5 (the release's own proposed test).
  Its count and its certification may both exceed the caps; then B is INCONCLUSIVE.

## Procedure (every step by a pinned instrument)

1. Tight set from the float solve: runs2/tight_<cell>.json (tight_float.py; hashed with this bar). For A: all 8 pairs,
   smallest mass 0.039; for B: 54 of 128 pairs, largest mass off the support 1.0e-9, largest dual residual off the tight
   set -8.5e-4, float table symmetric to 1.3e-13.
2. Primary system from that tight set (predict_d2.py -> sysbuild.py: symmetric subspace for B, full space for A) and
   NULL-A system (first pair, with its mirror for B, whose removal lowers J).
3. N := count of the primary system (mcount_d.py, formulation "one", three primes must agree; formulation "inv" must
   agree if it finishes; wall 200 s per prime). N' := count of the NULL-A system.
4. If N <= 128: xexact3.py with --dmax N, digits 3000 then 6000, wall 780 s (outer cap 840 s); then replay_x3.py.

## Prediction

P-A: the certified field degree of RLL-BSC(1/5) order 2 equals N. P-B: the same for Ising order 5.
Outcomes (verdict_d2.py): HOLD (EXACT, replay PASS, certificate tight set = the float tight set, degree = N);
DROP (the same with degree < N: the bound of Theorem D1 holds, the solutions split into several Galois orbits; scored
FAILED for the equality rule and reported as a drop); VOID (certificate tight set differs from the one used);
INCONCLUSIVE (no conclusive N, N > 128, or no EXACT certificate within the caps). A degree above N cannot be found
with dmax = N, so a wrong (too small) N shows as INCONCLUSIVE, not as a refutation; this is said here so that an
INCONCLUSIVE is not read as support.

Null with a witness computed under this seal, before certification: N' (one tied pair removed). The null has teeth
on a target only if N' is conclusive and N' != N; then it must miss the certified degree (REFUTED). If N' = N the
null is N/A on that target and reported as such (lesson from BAR-D item NA: a changed system is not a changed count).
Baseline (incumbent): the release's band 2^k - 1 <= deg <= n_T 2^(k+1); for target A with k = 2 and n_T = 4 free
entries: 3 <= deg <= 32, which the two earlier INCONCLUSIVE runs at cap 64 already put in doubt.

Controls: the float route reproduces the certificate-based primary system exactly on three known cells (RLL-BSC(1/4)
order 2, Ising order 3, trapdoor order 3; dev/d2reh, run before sealing); the instruments are those of BAR-D, whose
eight controls passed (toys, three engines, two formulations).

## Disclosed before sealing

- Float solves of A, B and trapdoor order 4 were run to get the tight sets (structure only). Trapdoor order 4 is not
  a target (the builder crashed on it in lane X: "singular matrix").
- No count of any target system has been computed. The equation degrees of the target systems have not been read.
- The scorer was rehearsed on mock pass / mock fail folders (dev/mock2_pass, dev/mock2_fail).

## Seal fields
formula_ref: <LAB>/degree/sysbuild.py:5-24, <LAB>/exact/x3/xexact3.py:431-433
calibrated_on: 8fa58e0cf4 (BAR-D: R1s = deg K on 11 certified and 6 fresh cells)
depends_on: 8fa58e0cf4, 3b1161c2a9
null_not_symmetry: NULL-A removes a tied pair (one unknown and one equation fewer); it is scored only when its count N' differs from N, computed under this seal before certification
target_form: integer: certified field degree = N exactly
parameters: channel = RLL-BSC(1/5) order 2 (A), Ising order 5 (B); order k = 2, 5
instruments: <LAB>/degree/sysbuild.py, <LAB>/degree/mcount_d.py, <LAB>/degree/predict_d2.py, <LAB>/degree/tight_float.py, <LAB>/degree/run_d2.sh, <LAB>/exact/x3/xexact3.py, <LAB>/exact/x3/xmodel3.py, <LAB>/exact/x3/replay_x3.py, <LAB>/exact/xmodel.py, <LAB>/exact/explore/xfloat.py
tolerances: none - integers; caps: count wall 200 s per prime, certification cap N <= 128, builder wall 780 s (the degree-59 cell took 108 s at 6000 digits)
incumbent: the release's calibrated band 2^k - 1 <= deg <= n_T 2^(k+1)
baseline: earlier builder runs on target A: INCONCLUSIVE at cap 64
ceiling: target A certified EXACT at exactly the predicted degree
toy_model: the float route on three known cells gives the certified systems (identical JSON equations), whose counts 48, 25, 44 equal the certified degrees (BAR-D)
runtime: count phase about 2 minutes (wall-capped at 10); certification at most 14 minutes per target (wall 780 s); no run over 15 minutes
