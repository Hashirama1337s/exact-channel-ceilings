# BAR-ISLB1: certified Ising floor from the order-10 Markov input m10a (sealed before the N = 24 run)

Object: C_Ising >= L_N(m10a) - E(N), where L_N = H(Y_N | Y_1^{N-1}, S_0) - Pr(X_t != X_{t-1}) for the stationary order-10
Markov input laws/m10a.txt (S_0 = the full 10-bit input state, Birch-type floor conditioned on the whole automaton state),
computed by cert_ising_lb.py (refereed trapdoor kernel cert_backward2.py imported unchanged, Ising rows from ising_rows.py),
with E(N) the kernel's rigorous rounding bound (ERROR-LEMMA-ISING.md). Stage-1 probe values (PROBE, not sealed):
L_16 = 0.5442684, L_18 = 0.5442946, L_20 = 0.5443052 (logs/smoke_cert_m10a_N16.log, logs/selftest_float_m10a_N20.log).

## Run
N = 24, default nb, memcap 7 GB, into lb/run_islb1/. Controls first (cheap), then the main run.

## Controls (VOID if any fails); tolerances from the instrument's own error model
- K1 determinism: fresh N = 16 run of m10a prints CERTIFIED LOWER ENDPOINT 0.54426840349315 exactly (same pinned code and law;
  the pipeline is deterministic, so any difference is a code or law change).
- K2 nb-independence: N = 20 with --nb 15 gives an endpoint within 2 E(20) = 1.061e-12 of 0.54430520384392 (both endpoints are
  L~_N - E with |L~_N - L_N| <= E each; the blocking parameter changes only float rounding order).
- K3 error model vs exact arithmetic: selftest_exact.py on laws/t_m3.txt with logs/exact_t_m3.log (300-bit arb, separate
  parser) prints PASS on every line (|L~ - exact| <= E and endpoint <= exact).
- K4 null (content): selftest_exact.py on laws/t_m3_pert.txt against the SAME exact log prints FAIL on every line (a perturbed
  law must not be certified as the unperturbed one).
- K5 consistency: the N = 24 endpoint is strictly below the certified ceiling 0.544698108297 (RESULT-ISUB1a.md); above it means
  a bug somewhere, so VOID.

## Prediction
P1: N = 24 CERTIFIED LOWER ENDPOINT >= 0.5443100 (geometric extrapolation of the probe values gives about 0.544311).

## Seal fields
formula_ref: <LAB>/ising/lb/ERROR-LEMMA-ISING.md:159, <LAB>/ising/lb/cert_ising_lb.py:26-58
calibrated_on: 53a5902cc4
depends_on: 53a5902cc4
null_not_symmetry: K4 perturbs one transition probability of the test law (content change, not a relabelling); K2 changes only the float evaluation order
target_form: P1 endpoint >= 5443100/10000000 exactly (14-decimal printed endpoint, rounded down); K5 endpoint < 0.544698108297
parameters: law m10a.txt (sha256 63685744...525f); N = 16, 20, 24; nb default and 15
instruments: lb/cert_ising_lb.py (8478b521...811b), lb/ising_rows.py (72944fb5...0c53), TRAPDOOR/release/RELEASE-V1/code/floor/cert_backward2.py (a7a0ae24...dd6e), lb/exact_ln.py (50f5b6b0...d92b), lb/selftest_exact.py (cc8cb40e...b49)
incumbent: Sharov-Roth lower end 0.5451 as quoted (impossible: above our certified ceiling); float floors 0.5433501 (design), BGU 2025 simulated 0.5415
ceiling: 0.544698108297 (certified, ISUB1a)
toy_model: K3 on the order-3 test law against exact arithmetic
runtime: controls under 3 minutes; main N = 24 about 15 minutes, peak about 4.2 GB

## Verdict
HOLD = P1 and K1-K5 pass. FAILED = P1 fails with all controls passing. VOID = any control fails.
Node B (C >= L_N for this channel) and the error lemma's transfer to Ising rows go to a referee separately; a HOLD here is a
certified computation of L_N - E, and becomes a capacity floor only once the referee confirms both.
