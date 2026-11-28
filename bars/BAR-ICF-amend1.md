# BAR-ICF-amend1: runner change for a descriptive item only (amends d038d90400; sealed before the data it covers)

## In plain words
The first main run (pinned run_icf.py) finished the order-3 solve and the scored recognition of a_3 in about one minute,
then spent 16 minutes inside the DESCRIPTIVE recognition of the next table entry (PSLQ at degree 40), against a sealed
runtime of "under 10 minutes". The lane lead stopped it by PID (6060/3476). No scored item other than P2 had been
computed. This amendment changes one line of the runner: the descriptive recognition of the three other table entries
tries degree 28 only (instead of 6, 10, 14, 20, 28, 40). Nothing else changes.

## Disclosure
Before this amendment the lead saw the partial file of the stopped run (kept as result_icf_main_stopped.partial.json and
run_main_stopped.log): the K3 quantities and the P2 result for a_3 (a polynomial found at degree trial 28, height 315902,
418 agreeing digits). The amended runner recomputes them by the identical code path (lines unchanged); P3, P3b, P4, N1,
N2, N2b, N3 and K5, K6 had not been computed.

## Change
- Instrument: run_icf_a1.py (sha256 798edc8e0c6a56e88d460e8d43184a2b5e16388c7cea5519572562ca9a50c083) = run_icf.py with
  line 121 changed from `findpoly_guarded(v3[i], DPS, DEGS, 10 ** 12)` to `findpoly_guarded(v3[i], DPS, [28], 10 ** 12)`.
- Controls, predictions, content nulls, thresholds, verdict rule and the scorer verdict_icf.py: unchanged (null: N1, N2,
  N3 as sealed; positive controls K1, K2 as sealed; FAILED if any prediction fails with all controls passing).
- Descriptive only: a "no polynomial" for another table entry at degree 28 means "not found at degree 28", nothing more.

## Seal fields
formula_ref: <LAB>/ising/v_closedform/run_icf_a1.py:121
calibrated_on: d038d90400
depends_on: 8d3989be4a, 4e8845b468
null_not_symmetry: unchanged from the parent - N1 one table entry by 1%, N2 a different channel, N3 two graph edges deleted
target_form: unchanged from the parent - P2 integer polynomial degree <= 40, height <= 1e12, >= 385 agreeing digits; P3 residual < 1e-50
parameters: unchanged from the parent - k = 1, 2, 3, 4, 5; p = 1/2, 3/10; delta = 0, 1/20
instruments: run_icf_a1.py, icf_kkt.py, icf_small.py
ceiling: unchanged from the parent - exact description of the order-3 = order-4 ceiling; no closed form for C itself
toy_model: unchanged from the parent - orders 1 and 2 through icf_kkt.py
baseline: parent bar d038d90400
runtime: under 10 minutes, under 8 GB

## Verdict
As the parent: scored by verdict_icf.py on result_icf_main.json written by run_icf_a1.py. The parent's verdict covers
this amendment; it is never settled on its own.
