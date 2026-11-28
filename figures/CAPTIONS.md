# Figures: captions and sources

Moki & Julio (AI-assisted) · version 1.0

## In plain words

Three pictures, all drawn by `figures/make_figures.py` from files in this repository. This page says what each picture shows and where every plotted or printed number comes from. No number is typed into a plot by hand; the three values printed by other authors are in `figures/literature_values.json` with their sources.

## Figure 1: `ising_window.svg`

- **Point:** our certified window for the Ising capacity lies below the lower bound 0.5451 quoted in the literature.
- **Caption (README):** Figure 1. The certified window for the Ising capacity (green band) and two values printed by others. The certified ceiling is below the quoted 0.5451, so that number cannot stand as quoted; the 0.545 tick is a three-decimal label and is not contradicted on its own; see Fairness for what the original paper prints and what we checked.
- **Alt text:** Number line: our certified window for the Ising capacity lies below the lower bound 0.5451 quoted in the literature; the 0.545 axis tick of the plotted bound, a three-decimal label, is shown beside it.
- **Sources:** floor 0.544311327267 (rounded down from 0.54431132726796): `transcripts/ising-floor/P1_N24.log`, line `CERTIFIED LOWER ENDPOINT`. Ceiling 0.544571151943: `transcripts/ising-ceiling/verify_k13.log`, line `CERTIFIED: C_Ising <=`. 0.5451 and 0.545: `figures/literature_values.json` (arXiv:1911.02113 eq. (19); Sharov and Roth 2017, Fig. 4).

## Figure 2: `ising_orders.svg`

- **Point:** the ceiling improves at every order except from 3 to 4.
- **Caption (README):** Figure 2. Certified ceilings for the Ising channel at orders 1 to 13 and the certified floor. Log scale. The two orange points are the same algebraic number.
- **Alt text:** Certified Ising ceilings at orders 1 to 13: the ceiling drops at every order except from 3 to 4, where it stays exactly the same; the certified floor is the green line.
- **Sources:** each point is the `CERTIFIED: C_Ising <=` line of a checker log: orders 1, 3, 9, 11 from `transcripts/ising-ceiling/verify_orders_1-3-9-11.log`; orders 2, 4 to 8, 10 to 12 from `verify_orders_2-12.log` (where a certificate appears in both logs the later log is used); order 13 from `verify_k13.log`. Label 0.544572 = the order-13 ceiling rounded up to six decimals. Floor line and label 0.544311 (rounded down): as Figure 1. That orders 3 and 4 are the same number exactly is not read from this plot: `results/bar-x/ising_k3.json` and `ising_k4.json` hold the same minimal polynomial, and the release-built results the same field and value (checked by `tools/fill_table.py`).

## Figure 3: `dec_closed_form.svg`

- **Point:** one formula reproduces the order-1 ceiling of the dicode erasure channel at every exactly certified point.
- **Caption (README):** Figure 3. The closed form (curve, computed by the figure script from the formula) and the five exactly certified ceilings (points, from the result files).
- **Alt text:** The order-1 ceiling of the dicode erasure channel as a function of the erasure probability: the closed-form curve passes through five exactly certified points.
- **Sources:** curve: the formula of README section "The dicode erasure channel", evaluated by `dec_u1()` in the script (not data). Points: key `U` of `results/x3/dec_1-10_k1.json`, `dec_2-9_k1.json`, `dec_3-7_k1.json`, `dec_5-8_k1.json` and `results/release-built/dec_1-2_k1.json`; the script asserts that the curve passes through each point to 25 digits. Label 1.2716: the formula at eps = 0, which equals $`\log_2(1+\sqrt{2})`$, rounded up.
