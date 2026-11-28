# BAR-D2-amend1 (amends 41ee063577): more digits for the certification of target A, sealed before the new run

Why: the sealed certification of RLL-BSC(1/5) order 2 (dmax = N = 80, digits 3000 then 6000) ended INCONCLUSIVE:
"no integer polynomial of degree <= 80 at 5900 digits" on the second trial, after the builder had found an irreducible
degree-80 polynomial for its first table entry at 5900 digits (result file: primitive_chain_degrees [80]) and failed to
write another entry in that field. This is a digits limit of the recognition step, an instrument cap. Under BAR-D2 as
sealed target A stays INCONCLUSIVE; this amendment adds one more attempt and nothing else.

Disclosed before sealing this amendment (POST HOC, unsealed, posthoc/field_q.py): the tie system of target A solved
over Q by msolve has an eliminating polynomial of degree 80, irreducible over Q, with coefficients of up to 1035
digits; exactly one real solution has every form positive, and its U agrees with the builder's Newton value to
4.7e-61. So the prediction N = 80 and the likely field are known to me; the certificate is not.

Change: one run, xexact3.py rllbsc:1/5 2 --dig 12000 --dmax 80 --wall 780 (outer cap 840 s), then replay_x3.py.
Output files runs2/rllbsc_1-5_k2_a1.json, runs2/rllbsc_1-5_k2_a1_cert.json, runs2/replay_rllbsc_1-5_k2_a1.json.
Scoring: exactly as BAR-D2 item P-A with these files in place of runs2/rllbsc_1-5_k2.json (HOLD: EXACT, replay PASS,
certificate tight set = the float tight set, field degree = 80; DROP: degree < 80; INCONCLUSIVE: no EXACT certificate
within the wall; a wall hit is an instrument limit, never FAILED). The null N' = 84 has teeth (84 != 80) and is
REFUTED iff the certified degree is not 84. Estimated run time 10-13 minutes (the 6000-digit tier took about 3
minutes); the wall stops it at 13.

## Seal fields
formula_ref: <LAB>/degree/sysbuild.py:5-24
calibrated_on: 41ee063577 (count N = 80, null count 84, from runs2/count.log)
depends_on: 41ee063577, 8fa58e0cf4
null_not_symmetry: NULL-A removes a tied pair; its count 84 differs from N = 80, so the two predictions cannot both hold
target_form: integer: certified field degree = 80 exactly
parameters: channel = RLL-BSC(1/5) order 2 fixed - the amendment only raises the digits of one sealed run; digits = 12000
instruments: <LAB>/exact/x3/xexact3.py, <LAB>/exact/x3/xmodel3.py, <LAB>/exact/x3/replay_x3.py, <LAB>/exact/xmodel.py, <LAB>/exact/explore/xfloat.py
tolerances: none - integer; digits 12000 against coefficient heights of about 1000 digits seen in the system's own polynomial
incumbent: BAR-D2 run at 6000 digits: INCONCLUSIVE
baseline: earlier lane X runs at cap 64: INCONCLUSIVE
ceiling: EXACT certificate with field degree 80 that replays PASS
toy_model: none - the same builder certified degree 59 at 6000 digits in BAR-X3 (R4)
runtime: one run, wall 780 s, outer cap 840 s
