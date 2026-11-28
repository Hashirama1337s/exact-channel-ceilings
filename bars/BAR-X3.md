# BAR-X3: clean re-certification of exact channel ceilings, with replayable certificates (lane X, 2026-11-28)

Owner go: "Yes, seal BAR-X3" (relayed by the main session). Lane lead writes, seals, runs and scores; the main session
verifies and runs an independent replay afterwards. Nothing here is published. No novelty word is used.

## In plain words
Analogy: a receipt you can re-add yourself. Each exact ceiling comes with its full receipt (the number field, the
best test table, the stationary law, the tied round trips and the strict detours), and a separate checker that knows
only the channel's definition re-adds the receipt from scratch. Three cells were certified before only POST HOC; here
they are re-run under seal and their receipts checked. Honest status: their VALUES were already seen (post hoc runs
and the referee's solver); what is new is the sealed instrument and a certificate anyone can replay from the stored
JSON alone. Two items carry new content: the referee's closed form for the dicode erasure channel at order 1, tested
at erasure rates never used for it, and a counting law at erasure 1/2 tested on a channel with a longer constraint.

## Instruments (pinned by this seal; all in <LAB>/exact/x3/)
- xexact3.py = xexact2.py (sha256 bbc6ae14...) + dual-basis recognition built in (dual first, power fallback), cached
  incremental LLL, multiples-of-d ladder after a failed candidate field, a wall clock, and a full certificate dump to
  <cell>_cert.json. The exact certificate (T)(P)(I)(D) is unchanged.
- xmodel3.py = xmodel.py (imported unchanged) + rll12bec / rllforb (forbidden-substring constraints).
- replay_x3.py: standalone checker. Imports nothing from xexact*/xmodel*/xfloat. Rebuilds the channel graph from its own
  definitions and re-verifies Proposition B (PROOF-X.md:53-68) with REFEREE-X-1 fix 2's hypotheses (H1) T defined on
  every (q, y) used by any pair, (H2) every context has positive mass. Checks F1, T1-T3, P1-P5, I1-I4, D1, S1-S3
  (docstring). No field inverse is used (identities cleared of denominators).
- tamper_x3.py (7 tampers), crosscheck_x3.py (structure only), formula_x3.py (closed forms only), run_x3.sh (driver),
  verdict_x3.py (scorer, sealed with this BAR). Unchanged dependencies: exact/xmodel.py, exact/explore/xfloat.py.

## Items

Controls (VOID if any fails):
- C0 toy: Ising k=1 through xexact3 + replay: EXACT, deg K 1, replay PASS, |U - log2(3/2)| < 1e-50.
- C1 Ising k=2: EXACT, deg K 7, replay PASS, |U - U_ISING2| < 1e-50.
- C2 trapdoor k=2: EXACT, deg K 13, replay PASS, |U - U_TRAP2| < 1e-50.
- C3 tampered JSON must FAIL: for both C1 and C2 certificates the honest replay exits 0 and all 7 tampered copies exit
  != 0 (T entry shift, mass shift, drop a tight pair, drop a basis vector, fake tight set with a full new basis,
  shifted theta interval, altered field polynomial).
- C4 crosscheck: replay's own channel builder equals xmodel3's model pair for pair (states, labels, transitions, c, d)
  on all 13 (spec, k) listed in crosscheck_x3.py (structure only, no solve).
- C5 instrument nulls on trapdoor k=2: --tamper-T gives NOT CERTIFIED; --fake-tight gives identities false;
  --power-first (fallback branch first) gives EXACT with |U - U_TRAP2| < 1e-50.
- C6 formula toy: the pinned formula_x3 gives (1/4) log2 7 at eps = 1/2 (diff < 1e-100) and the referee's solver value
  at eps = 1/3 (diff < 1e-38), and reproduces the DEC predictions printed below to 1e-50.

Re-certification under seal (values seen post hoc; scored = sealed certificate EXACT + replay PASS):
- R1 trapdoor k=3: EXACT, deg K = 44, replay PASS, |U - U_TRAP3| < 1e-50.
- R2 DEC(1/2) k=2: EXACT, deg K = 28, replay PASS, |U - U_DEC2| < 1e-50.
- R3 RLL-BSC(1/4) k=2: EXACT, deg K = 48, replay PASS, |U - U_BSC2| < 1e-50.
- R4 RLL-BEC(1/2) k=3 at degree cap 128, one tier of 6000 digits, wall 780 s (outer cap 900 s). Sealed rule:
  PASS = EXACT with deg K in {59, 118} and replay PASS (a degree-59 candidate for one entry was seen in two earlier
  INCONCLUSIVE runs; if it is that entry's true degree, [K:Q] is a multiple of 59, and the only multiples in [40, 128]
  are 59 and 118; 59 alone was refuted at 2900 digits with both bases, so 118 is the lead's expectation).
  INCONCLUSIVE = status INCONCLUSIVE (no relation within cap/digits, or the wall) or no result file (outer cap).
  FAIL = anything else (EXACT with another degree, NOT CERTIFIED, ERROR, or EXACT with replay FAIL).
  R4b (descriptive-scored): certifies with deg K in [40, 128]. R4 INCONCLUSIVE does not fail the bar (see Verdict).
  Projection (generic LLL probes, probe/lll_timing.py, lll_incr.py): dim-128 LLL 123 s at 3000 digits, > 270 s at 6000;
  incremental re-LLL per entry 0.4 s vs 11 s one-shot at dim 64. At 6000 digits a degree-118 relation is accepted
  only with coefficient height <= 39 digits (chance-size guard); expected wall time 10-14 min if found.

New content - DEC(eps) order-1 closed form (REFEREE-X-1.md:93), solve = xexact3 order-1 run (EXACT certificate if it
certifies, else its Newton value at >= 600 digits):
- N1 PASS iff at every eps in {3/7, 1/10, 5/8, 2/9}: |U_solve - U_formula| <= 1e-40.
- N1null PASS iff at every eps the wrong-exponent variant (r solving (1+2r)^(1-2eps) = r (1+r)^(1-2eps), same U
  formula) misses U_solve by more than 1e-3.
- N1x (descriptive-scored): every DEC solve is an EXACT certificate with replay PASS.
- eps = 2/9 was added by the lead: the doctrine-127 sweep found that DEC(1/10) order 1 was already certified by the
  ATLAS engine (atlas/run_atlas2/ub_dec_1-10/cert_dec_1-10_k1_D40.json, not opened by the lead), so 1/10 is not fresh
  in the lab (it was fresh for the referee's formula). 3/7, 5/8, 2/9 have no hit in <LAB>.

New content - counting law (UNTESTED lead, REFEREE-X-1.md:114):
- Count (by the lead, before any run): (1,2)-RLL forbids 11 and 000; its admissible noiseless 2-blocks are 00, 01, 10,
  so N = 3 (000 is a 3-block and does not remove a 2-block). Prediction: U_1((1,2)-RLL over BEC(1/2)) = (1/4) log2 3
  = 0.396240625180289045363434735986954127189953601923120265. Analytic note (lead, before running): the order-1
  objective depends only on the input 2-block law, and the period-3 input 001001... has uniform 2-blocks and obeys
  (1,2); so this cell can only CONFIRM the law (it equals the (1,inf) value); it cannot separate the counting law from
  "the (1,2) constraint is inactive at order 1". Said plainly per doctrine #70.
- L1 PASS iff |U_solve - (1/4) log2 3| <= 1e-40.  L1null PASS iff the wrong count N = 4 (value 1/2) misses by > 1e-3.
- L1x: the solve is an EXACT certificate with replay PASS (expected minimal polynomial of a: 3a^4 - 1).

Descriptive only (reported, not scored): field polynomials, minimal polynomials of a (skipped when deg K > 64),
supports, tight sets, circulation counts, M, run times, certificate sha256s, replay U balls.

## Comparators (verdict_x3.py repeats these verbatim)
- U_ISING1 = log2(3/2) (exact expression).
- U_ISING2 = 0.577700521285865069769294982729281857467312310109034074172740 (exact/results/ising_k2.json, BAR-X).
- U_TRAP2 = 0.583041217353709385732758026354010780471246290533988473013561 (exact/results2/trapdoor_k2.json, BAR-X2).
- U_TRAP3 = 0.578638550259688483480466855863798301427393991948788734158549 (exact/posthoc/trapdoor_k3.json, POST HOC).
- U_DEC2 = 0.680922005406052088013124346573760744998067506654352655710123 (exact/posthoc/dec_1-2_k2.json, POST HOC).
- U_BSC2 = 0.161436219986844136021625272018370859009889853283114162508279 (exact/posthoc/rllbsc_1-4_k2.json, POST HOC).
- DEC predictions (formula_x3.py, closed form only; U_formula / U_null):
  - eps = 3/7: 0.789889390451415435508638357189964787381959967559959698 / 0.845813607968383407965139480224
  - eps = 1/10: 1.16552617568095345534925580049532992021044152020779890 / 1.72548079380070143435721698101
  - eps = 5/8: 0.541310668014192396040834104545274698082059141454713564 / 0.481072843132342639074663735984
  - eps = 2/9: 1.03098666590866945736650742500766988706669102551400937 / 1.35076949395024760497131425877
- Counting: (1/4) log2 3 (exact expression; decimal above); null 1/2.

## Disclosed before sealing (doctrine #127 sweep of exact/, seats/, atlas/, release/)
- R1-R3 values, field degrees and supports: seen (post hoc runs; REFEREE-X-1 solver; BLIND-X-1 matched trapdoor-3).
- R4: two INCONCLUSIVE runs (results/ and posthoc/rllbec_1-2_k3.json) with primitive_chain_degrees [59]; float U
  0.393221956278777 (RESULT-X.md). No exact value exists.
- DEC(eps) order 1: referee values at eps = 1/2, 1/3, 1/4, 1/5, 2/3, 9/10; ATLAS certificates for DEC(1/10) at k = 1..11
  (not opened). Formula values at the four eps above were computed by the lead from the closed form only (they are the
  prediction). No solve at 3/7, 5/8, 2/9 exists in the project.
- Counting law: DEC(1/2) -> 7 and RLL-BEC(1/2) -> 3 known (sealed cells). (1,2)-RLL-BEC: Thangaraj Thm 4 bounds use
  memory 2 and 3 test laws (a different order), not evaluated here.
- Pre-seal development (allowed by the brief): xexact3 / replay / tamper / crosscheck on Ising k=2 and trapdoor k=2 only
  (x3/dev/); xmodel3 self-test; generic LLL timing probes (x3/probe/). One dev finding: a "fake tight" tamper that
  closes no new circulation leaves a VALID certificate (the replay rightly passed it); the tamper now adds a new
  circulation with a full basis, and I4 refuses it.

## Seal fields
formula_ref: <LAB>/exact/REFEREE-X-1.md:93, <LAB>/exact/PROOF-X.md:53-68, <LAB>/exact/x3/formula_x3.py:20-48
calibrated_on: 6f42977e2e (C0, C1 values from BAR-X results), 7b2ee0a667 (C2 value from BAR-X2 results2)
depends_on: 6f42977e2e, 7b2ee0a667
null_not_symmetry: N1null flips the exponent 2eps-1 inside the root equation, where it enters non-linearly (a power), at eps != 1/2, so r and U change (differences 0.056-0.56 computed from the closed forms); L1null changes the count 3 -> 4; C3 tampers change data the certificate's exact identities depend on (a table entry, a mass, the tight set, the basis, the field), never a relabelling or gauge; C5 nulls are xexact2's sealed nulls (perturbed row; added detour that closes a new circulation)
target_form: R1-R3: EXACT certificate, integer deg K, |U - comparator| < 1e-50; R4: deg K in {59, 118} or INCONCLUSIVE as defined; N1, L1: |U - closed form| <= 1e-40 (60-digit U strings); nulls: miss > 1e-3
parameters: eps = 3/7, 1/10, 5/8, 2/9 (DEC); k = 1, 2, 3; channels = trapdoor, DEC(1/2), RLL-BSC(1/4), RLL-BEC(1/2), (1,2)-RLL-BEC(1/2); counting law at eps = 1/2 fixed - the law is stated only there
instruments: <LAB>/exact/x3/xexact3.py, <LAB>/exact/x3/xmodel3.py, <LAB>/exact/x3/replay_x3.py, <LAB>/exact/x3/tamper_x3.py, <LAB>/exact/x3/crosscheck_x3.py, <LAB>/exact/x3/formula_x3.py, <LAB>/exact/x3/run_x3.sh, <LAB>/exact/xmodel.py, <LAB>/exact/explore/xfloat.py
tolerances: comparator 1e-50 against 60-digit stored values (10 digits headroom); formula 1e-40 (20 digits headroom); recognition holdout 60 digits and chance-size guard as xexact2; Newton stop 1e-(digits+20)
incumbent: trapdoor-3, DEC-2, RLL-BSC(1/4)-2 certified POST HOC by xexact2 + an unsealed monkeypatch, JSON without T/mu/basis (not replayable)
baseline: REFEREE-X-1 independent 70-digit mpmath solver agrees on all three to ~1e-64 or better (numerical agreement, not a proof)
ceiling: every cell EXACT with a certificate that replays from its JSON alone; R4 at most deg K 118 within cap 128
toy_model: Ising k=1 (3a = 2, U = log2(3/2)) through xexact3 + replay_x3 (C0); formula at eps = 1/2 = (1/4) log2 7 (C6)
runtime: controls < 3 min; R1-R3 and N1/L1 about 3 min together; R4 capped at 15 min (wall 780 s, outer 900 s); no run over 15 min

tricks checked: T5 (exact recognition over a number field + replay) is this method; no other registry method fits.
Speed lever used: incremental LLL against a cached reduced field basis (25x per entry in the probe).

## Verdict (verdict_x3.py)
VOID = any control C0-C6 fails. HOLD = all controls pass, R1, R2, R3, N1, N1null, L1, L1null, L1x pass, and R4 is
PASS or INCONCLUSIVE. FAILED = otherwise. R4 is reported as its own item (PASS / INCONCLUSIVE / FAIL); N1x and R4b are
reported, not part of HOLD.
