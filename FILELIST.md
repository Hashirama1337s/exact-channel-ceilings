# FILELIST

Moki & Julio (AI-assisted) · version 1.0

## In plain words

Every file in this package: what it is for, where it came from in the working folder, and whether it was changed on the way ("yes": see PATCHES.md), copied byte for byte ("no"), or written for this release ("new"). `MANIFEST.sha256` holds the checksum of every file listed here.

235 files listed here, plus `MANIFEST.sha256` itself.

| file | purpose | source | changed |
|---|---|---|---|
| `.gitattributes` | keeps line endings byte-exact | new | new |
| `.zenodo.json` | Zenodo record metadata | new | new |
| `CITATION.cff` | citation metadata | new | new |
| `FILELIST.md` | this list | new | new |
| `LICENSE` | CC BY 4.0 licence text | new | new |
| `LICENSE-CODE` | MIT licence for the programs | new | new |
| `PATCHES.md` | every change made to a copied file | new | new |
| `README.md` | front page | new | new |
| `SCORECARD.md` | sealed tests and verdicts, from the lab ledger | lab scorecard tool | new |
| `SCORECARD.svg` | the same as a picture | lab scorecard tool rows | new |
| `bars/AMENDMENT-ISUB1a.md` | sealed test file, scorer or scored result | ising/AMENDMENT-ISUB1a.md | yes |
| `bars/BAR-ICF-amend1.md` | sealed test file, scorer or scored result | ising/v_closedform/BAR-ICF-amend1.md | yes |
| `bars/BAR-ICF.md` | sealed test file, scorer or scored result | ising/v_closedform/BAR-ICF.md | yes |
| `bars/BAR-ISLB1.md` | sealed test file, scorer or scored result | ising/lb/BAR-ISLB1.md | yes |
| `bars/BAR-ISUB1.md` | sealed test file, scorer or scored result | ising/BAR-ISUB1.md | yes |
| `bars/BAR-ISUB3.md` | sealed test file, scorer or scored result | ising/ub/BAR-ISUB3.md | yes |
| `bars/BAR-X.md` | sealed test file, scorer or scored result | exact/BAR-X.md | yes |
| `bars/BAR-X2.md` | sealed test file, scorer or scored result | exact/BAR-X2.md | yes |
| `bars/BAR-X3.md` | sealed test file, scorer or scored result | exact/x3/BAR-X3.md | yes |
| `bars/NOTE-ICF-1.md` | sealed test file, scorer or scored result | ising/v_closedform/NOTE-ICF-1.md | yes |
| `bars/REPORT-X3.md` | sealed test file, scorer or scored result | exact/x3/REPORT-X3.md | yes |
| `bars/RESULT-ICF.md` | sealed test file, scorer or scored result | ising/v_closedform/RESULT-ICF.md | yes |
| `bars/RESULT-ISLB1.md` | sealed test file, scorer or scored result | ising/lb/RESULT-ISLB1.md | no |
| `bars/RESULT-ISUB1.md` | sealed test file, scorer or scored result | ising/ub/RESULT-ISUB1.md | no |
| `bars/RESULT-ISUB1a.md` | sealed test file, scorer or scored result | ising/ub/RESULT-ISUB1a.md | no |
| `bars/RESULT-ISUB3.md` | sealed test file, scorer or scored result | ising/ub/RESULT-ISUB3.md | no |
| `bars/RESULT-X.md` | sealed test file, scorer or scored result | exact/RESULT-X.md | no |
| `bars/RETRACT-X-1.md` | sealed test file, scorer or scored result | exact/RETRACT-X-1.md | no |
| `bars/run_x3.sh` | sealed test file, scorer or scored result | exact/x3/run_x3.sh | yes |
| `bars/verdict_icf.py` | sealed test file, scorer or scored result | ising/v_closedform/verdict_icf.py | yes |
| `bars/verdict_x.py` | sealed test file, scorer or scored result | exact/verdict_x.py | yes |
| `bars/verdict_x2.py` | sealed test file, scorer or scored result | exact/verdict_x2.py | yes |
| `bars/verdict_x3.py` | sealed test file, scorer or scored result | exact/x3/verdict_x3.py | yes |
| `brand/doi.svg` | DOI badge (added after the Zenodo record was created) | certified-memory-channels release, DOI changed | no |
| `brand/lab.svg` | badge | certified-memory-channels release | no |
| `brand/licence.svg` | badge | certified-memory-channels release | no |
| `certificates/cert_ising_k13_D40.json.gz` | Ising order-13 ceiling certificate | ising/v_closedform/run_k13/cert_ising_k13_D40.json | no |
| `certificates/dec_1-10_k1_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/dec_1-10_k1_cert.json | no |
| `certificates/dec_1-2_k2_cert.json.gz` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/dec_1-2_k2_cert.json | no |
| `certificates/dec_2-9_k1_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/dec_2-9_k1_cert.json | no |
| `certificates/dec_3-7_k1_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/dec_3-7_k1_cert.json | no |
| `certificates/dec_5-8_k1_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/dec_5-8_k1_cert.json | no |
| `certificates/ising_k1_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/ising_k1_cert.json | no |
| `certificates/ising_k2_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/ising_k2_cert.json | no |
| `certificates/release-built/dec_1-2_k1_cert.json` | POST HOC (unsealed): built for this release with code/xexact3.py; exact certificate | new (release build, 2026-11-28) | new |
| `certificates/release-built/ising_k3_cert.json` | POST HOC (unsealed): built for this release with code/xexact3.py; exact certificate | new (release build, 2026-11-28) | new |
| `certificates/release-built/ising_k4_cert.json` | POST HOC (unsealed): built for this release with code/xexact3.py; exact certificate | new (release build, 2026-11-28) | new |
| `certificates/release-built/rllbec_1-2_k1_cert.json` | POST HOC (unsealed): built for this release with code/xexact3.py; exact certificate | new (release build, 2026-11-28) | new |
| `certificates/release-built/rllbec_1-2_k2_cert.json` | POST HOC (unsealed): built for this release with code/xexact3.py; exact certificate | new (release build, 2026-11-28) | new |
| `certificates/release-built/rllbec_1-4_k1_cert.json` | POST HOC (unsealed): built for this release with code/xexact3.py; exact certificate | new (release build, 2026-11-28) | new |
| `certificates/release-built/rllbsc_1-4_k1_cert.json` | POST HOC (unsealed): built for this release with code/xexact3.py; exact certificate | new (release build, 2026-11-28) | new |
| `certificates/release-built/rllbsc_1-5_k1_cert.json` | POST HOC (unsealed): built for this release with code/xexact3.py; exact certificate | new (release build, 2026-11-28) | new |
| `certificates/release-built/trapdoor_k1_cert.json` | POST HOC (unsealed): built for this release with code/xexact3.py; exact certificate | new (release build, 2026-11-28) | new |
| `certificates/rll12bec_1-2_k1_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/rll12bec_1-2_k1_cert.json | no |
| `certificates/rllbec_1-2_k3_cert.json.gz` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/rllbec_1-2_k3_cert.json | no |
| `certificates/rllbsc_1-4_k2_cert.json.gz` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/rllbsc_1-4_k2_cert.json | no |
| `certificates/trapdoor_k2_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/trapdoor_k2_cert.json | no |
| `certificates/trapdoor_k3_cert.json.gz` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/trapdoor_k3_cert.json | no |
| `code/README.md` | every command and its expected output | new | new |
| `code/channel_spec.py` | channel tables as exact rationals (byte-identical to the certified-memory-channels release) | published release: certified-memory-channels/code/channel_spec.py | no |
| `code/crosscheck_x3.py` | structure check: the checker's channel builder equals the builder's models | exact/x3/crosscheck_x3.py | yes |
| `code/formula_x3.py` | closed-form predictions (DEC order 1, counting law) | exact/x3/formula_x3.py | no |
| `code/ising/cert_backward2.py` | floor kernel with its written rounding-error bound (byte-identical to the certified-trapdoor-channel release) | published release: certified-trapdoor-channel/code/floor/cert_backward2.py | no |
| `code/ising/cert_ising_lb.py` | Ising floor CHECKER (Birch-type floor of a Markov input, refereed kernel) | ising/lb/cert_ising_lb.py | yes |
| `code/ising/cert_ising_ub.py` | Ising ceiling builder (search; trusted only through the checker) | ising/ub/cert_ising_ub.py | yes |
| `code/ising/ising_rows.py` | Ising rows for the floor kernel | ising/lb/ising_rows.py | yes |
| `code/ising/trapcommon.py` | loader and exact stationary solve used by the kernel (byte-identical to the certified-trapdoor-channel release) | published release: certified-trapdoor-channel/code/floor/trapcommon.py | no |
| `code/ising/verify_ising.py` | Ising ceiling CHECKER (exact rationals, upward-rounded logs) | ising/ub/verify_ising.py | no |
| `code/replay_x3.py` | standalone certificate CHECKER (imports nothing from the other programs) | exact/x3/replay_x3.py | no |
| `code/tamper_x3.py` | seven tampers of a certificate; the checker must refuse each | exact/x3/tamper_x3.py | yes |
| `code/xexact3.py` | certificate BUILDER (float solve, Newton, recognition, exact certificate, dump) | exact/x3/xexact3.py | yes |
| `code/xfloat.py` | untrusted float solver that proposes the support and a start point | exact/explore/xfloat.py | yes |
| `code/xmodel.py` | channel models (Ising, trapdoor collapsed chain, DEC, RLL-BEC, RLL-BSC) as exact rational control problems | exact/xmodel.py | yes |
| `code/xmodel3.py` | channel models: xmodel plus forbidden-substring input constraints | exact/x3/xmodel3.py | yes |
| `figures/CAPTIONS.md` | captions and the source of every number | new | new |
| `figures/dec_closed_form.svg` | Figure 3 | new | new |
| `figures/ising_orders.svg` | Figure 2 | new | new |
| `figures/ising_window.svg` | Figure 1 | new | new |
| `figures/literature_values.json` | values printed by other authors, with sources | new | new |
| `figures/make_figures.py` | draws the three figures from shipped files | new | new |
| `floors/m10a.txt` | the order-10 Markov input law behind the Ising floor | ising/lb/laws/m10a.txt | no |
| `lean/ChanX.lean` | Lean 4 + Mathlib: root brackets (Teeth = control that must fail) | Lean project: ChanX.lean | yes |
| `lean/ChanXTeeth.lean` | Lean 4 + Mathlib: root brackets (Teeth = control that must fail) | Lean project: ChanXTeeth.lean | no |
| `lean/IcfA2.lean` | Lean 4 + Mathlib: root brackets (Teeth = control that must fail) | Lean project: IcfA2.lean | yes |
| `lean/IcfA2Teeth.lean` | Lean 4 + Mathlib: root brackets (Teeth = control that must fail) | Lean project: IcfA2Teeth.lean | no |
| `notes/PRIOR-ART.md` | sources opened, sources not opened, search results | new | new |
| `paper.md` | the technical write-up | new | new |
| `proofs/ERROR-LEMMA-ISING.md` | proof draft as the referees read it (fixes: proofs/README.md, paper.md) | ising/lb/ERROR-LEMMA-ISING.md | no |
| `proofs/NODE-B-ISING.md` | proof draft as the referees read it (fixes: proofs/README.md, paper.md) | ising/lb/NODE-B-ISING.md | no |
| `proofs/PROOF-ICF.md` | proof draft as the referees read it (fixes: proofs/README.md, paper.md) | ising/v_closedform/PROOF-ICF.md | no |
| `proofs/PROOF-X.md` | proof draft as the referees read it (fixes: proofs/README.md, paper.md) | exact/PROOF-X.md | no |
| `proofs/README.md` | what the proof drafts are, and where each referee fix is applied | new | new |
| `referees/BLIND-ICF-1.md` | referee or blind-seat report, verbatim | ising/v_closedform/BLIND-ICF-1.md | yes |
| `referees/BLIND-X-1.md` | referee or blind-seat report, verbatim | exact/BLIND-X-1.md | yes |
| `referees/REFEREE-ICF-1.md` | referee or blind-seat report, verbatim | ising/v_closedform/REFEREE-ICF-1.md | yes |
| `referees/REFEREE-ISLB1.md` | referee or blind-seat report, verbatim | ising/lb/REFEREE-ISLB1.md | yes |
| `referees/REFEREE-ISUB1.md` | referee or blind-seat report, verbatim | ising/REFEREE-ISUB1.md | yes |
| `referees/REFEREE-X-1.md` | referee or blind-seat report, verbatim | exact/REFEREE-X-1.md | yes |
| `referees/code/out_order2_p05.txt` | referee output (lab run) | seats/referee-1/out_order2_p05.txt | no |
| `referees/code/out_thm8.txt` | referee output (lab run) | seats/referee-1/out_thm8.txt | no |
| `referees/code/out_thm8_polys.json` | referee output (lab run) | seats/referee-1/out_thm8_polys.json | no |
| `referees/code/out_tie.txt` | referee output (lab run) | seats/referee-1/out_tie.txt | no |
| `referees/code/out_tie_teeth.txt` | referee output (lab run) | seats/referee-1/out_tie_teeth.txt | no |
| `referees/code/ref_order2.py` | referee: order-2 ceiling exact by cycle enumeration | seats/referee-1/ref_order2.py | yes |
| `referees/code/ref_thm8.py` | referee: symbolic elimination of the published order-3 system | seats/referee-1/ref_thm8.py | yes |
| `referees/code/ref_tie.py` | referee: order 3 exact and the order-3 = order-4 tie over the number field | seats/referee-1/ref_tie.py | yes |
| `referees/code/ref_tie_teeth.py` | referee: order 3 exact and the order-3 = order-4 tie over the number field (teeth: perturbed table must fail) | seats/referee-1/ref_tie_teeth.py | yes |
| `referees/code/refchan.py` | referee's own Ising channel helper | seats/referee-1/refchan.py | no |
| `referees/code/sharov-roth/ref_sr_exact.py` | referee: exact evaluation of the printed lower-bound functional (record; lab paths as placeholders) | ising/referee/ref_sr_exact.py | no |
| `referees/code/sharov-roth/sr_exact.log` | its output | ising/referee/sr_exact.log | no |
| `results/bar-x/dec_1-2_k1.json` | sealed run 6f42977e2e (VOID) | exact/results/dec_1-2_k1.json | no |
| `results/bar-x/dec_1-2_k1_tamperT.json` | sealed run 6f42977e2e (VOID) | exact/results/dec_1-2_k1_tamperT.json | no |
| `results/bar-x/dec_1-2_k2.json` | sealed run 6f42977e2e (VOID) | exact/results/dec_1-2_k2.json | no |
| `results/bar-x/dec_1-2_k3.json` | sealed run 6f42977e2e (VOID) | exact/results/dec_1-2_k3.json | no |
| `results/bar-x/ising_k1.json` | sealed run 6f42977e2e (VOID) | exact/results/ising_k1.json | no |
| `results/bar-x/ising_k2.json` | sealed run 6f42977e2e (VOID) | exact/results/ising_k2.json | no |
| `results/bar-x/ising_k3.json` | sealed run 6f42977e2e (VOID) | exact/results/ising_k3.json | no |
| `results/bar-x/ising_k4.json` | sealed run 6f42977e2e (VOID) | exact/results/ising_k4.json | no |
| `results/bar-x/isingp_1-4_k2.json` | sealed run 6f42977e2e (VOID) | exact/results/isingp_1-4_k2.json | no |
| `results/bar-x/rllbec_1-2_k1.json` | sealed run 6f42977e2e (VOID) | exact/results/rllbec_1-2_k1.json | no |
| `results/bar-x/rllbec_1-2_k2.json` | sealed run 6f42977e2e (VOID) | exact/results/rllbec_1-2_k2.json | no |
| `results/bar-x/rllbec_1-2_k3.json` | sealed run 6f42977e2e (VOID) | exact/results/rllbec_1-2_k3.json | no |
| `results/bar-x/rllbec_1-4_k1.json` | sealed run 6f42977e2e (VOID) | exact/results/rllbec_1-4_k1.json | no |
| `results/bar-x/rllbsc_1-4_k1.json` | sealed run 6f42977e2e (VOID) | exact/results/rllbsc_1-4_k1.json | no |
| `results/bar-x/rllbsc_1-4_k2.json` | sealed run 6f42977e2e (VOID) | exact/results/rllbsc_1-4_k2.json | no |
| `results/bar-x/rllbsc_1-4_k3.json` | sealed run 6f42977e2e (VOID) | exact/results/rllbsc_1-4_k3.json | no |
| `results/bar-x/rllbsc_1-4_k3_faketight.json` | sealed run 6f42977e2e (VOID) | exact/results/rllbsc_1-4_k3_faketight.json | no |
| `results/bar-x/rllbsc_1-5_k1.json` | sealed run 6f42977e2e (VOID) | exact/results/rllbsc_1-5_k1.json | no |
| `results/bar-x/rllbsc_1-5_k2.json` | sealed run 6f42977e2e (VOID) | exact/results/rllbsc_1-5_k2.json | no |
| `results/bar-x/trapdoor_k1.json` | sealed run 6f42977e2e (VOID) | exact/results/trapdoor_k1.json | no |
| `results/bar-x/trapdoor_k2.json` | sealed run 6f42977e2e (VOID) | exact/results/trapdoor_k2.json | no |
| `results/bar-x/trapdoor_k2_faketight.json` | sealed run 6f42977e2e (VOID) | exact/results/trapdoor_k2_faketight.json | no |
| `results/bar-x/trapdoor_k3.json` | sealed run 6f42977e2e (VOID) | exact/results/trapdoor_k3.json | no |
| `results/bar-x/trapdoor_k3_faketight.json` | sealed run 6f42977e2e (VOID) | exact/results/trapdoor_k3_faketight.json | no |
| `results/bar-x/trapdoor_k3_tamperT.json` | sealed run 6f42977e2e (VOID) | exact/results/trapdoor_k3_tamperT.json | no |
| `results/bar-x/trapdoor_k4.json` | sealed run 6f42977e2e (VOID) | exact/results/trapdoor_k4.json | no |
| `results/bar-x/verdict_x.json` | scorer output, 6f42977e2e | exact/verdict_x.json | no |
| `results/bar-x2/ising_k3.json` | sealed run 7b2ee0a667 (FAILED) | exact/results2/ising_k3.json | no |
| `results/bar-x2/ising_k3_faketight.json` | sealed run 7b2ee0a667 (FAILED) | exact/results2/ising_k3_faketight.json | no |
| `results/bar-x2/rllbec_0_k2.json` | sealed run 7b2ee0a667 (FAILED) | exact/results2/rllbec_0_k2.json | no |
| `results/bar-x2/trapdoor_k2.json` | sealed run 7b2ee0a667 (FAILED) | exact/results2/trapdoor_k2.json | no |
| `results/bar-x2/trapdoor_k2_faketight.json` | sealed run 7b2ee0a667 (FAILED) | exact/results2/trapdoor_k2_faketight.json | no |
| `results/bar-x2/trapdoor_k2_tamperT.json` | sealed run 7b2ee0a667 (FAILED) | exact/results2/trapdoor_k2_tamperT.json | no |
| `results/bar-x2/trapdoor_k3.json` | sealed run 7b2ee0a667 (FAILED) | exact/results2/trapdoor_k3.json | no |
| `results/bar-x2/trapdoor_k3_faketight.json` | sealed run 7b2ee0a667 (FAILED) | exact/results2/trapdoor_k3_faketight.json | no |
| `results/bar-x2/trapdoor_k3_tamperT.json` | sealed run 7b2ee0a667 (FAILED) | exact/results2/trapdoor_k3_tamperT.json | no |
| `results/bar-x2/verdict_x2.json` | scorer output, 7b2ee0a667 | exact/verdict_x2.json | no |
| `results/icf/posthoc_minpoly.json` | POST HOC factorisation: the degree-25 polynomials | ising/v_closedform/posthoc_minpoly.json | no |
| `results/icf/result_icf_main.json` | sealed run d038d90400: Ising orders 1-5, lifts, nulls | ising/v_closedform/result_icf_main.json | no |
| `results/icf/result_icf_toys.json` | sealed run d038d90400: toy controls | ising/v_closedform/result_icf_toys.json | no |
| `results/posthoc/dec_1-2_k2.json` | POST HOC runs (unsealed), superseded by results/x3 | exact/posthoc/dec_1-2_k2.json | no |
| `results/posthoc/ising_k3_check.json` | POST HOC runs (unsealed), superseded by results/x3 | exact/posthoc/ising_k3_check.json | no |
| `results/posthoc/isingp_1-4_k2.json` | POST HOC runs (unsealed), superseded by results/x3 | exact/posthoc/isingp_1-4_k2.json | no |
| `results/posthoc/rllbec_1-2_k3.json` | POST HOC runs (unsealed), superseded by results/x3 | exact/posthoc/rllbec_1-2_k3.json | no |
| `results/posthoc/rllbsc_1-4_k2.json` | POST HOC runs (unsealed), superseded by results/x3 | exact/posthoc/rllbsc_1-4_k2.json | no |
| `results/posthoc/rllbsc_1-4_k3.json` | POST HOC runs (unsealed), superseded by results/x3 | exact/posthoc/rllbsc_1-4_k3.json | no |
| `results/posthoc/rllbsc_1-5_k2.json` | POST HOC runs (unsealed), superseded by results/x3 | exact/posthoc/rllbsc_1-5_k2.json | no |
| `results/posthoc/trapdoor_k3.json` | POST HOC runs (unsealed), superseded by results/x3 | exact/posthoc/trapdoor_k3.json | no |
| `results/posthoc/trapdoor_k3_faketight.json` | POST HOC runs (unsealed), superseded by results/x3 | exact/posthoc/trapdoor_k3_faketight.json | no |
| `results/posthoc/trapdoor_k3_tamperT.json` | POST HOC runs (unsealed), superseded by results/x3 | exact/posthoc/trapdoor_k3_tamperT.json | no |
| `results/release-built/dec_1-2_k1.json` | POST HOC (unsealed): built for this release with code/xexact3.py; builder result | new (release build, 2026-11-28) | new |
| `results/release-built/ising_k3.json` | POST HOC (unsealed): built for this release with code/xexact3.py; builder result | new (release build, 2026-11-28) | new |
| `results/release-built/ising_k4.json` | POST HOC (unsealed): built for this release with code/xexact3.py; builder result | new (release build, 2026-11-28) | new |
| `results/release-built/rllbec_1-2_k1.json` | POST HOC (unsealed): built for this release with code/xexact3.py; builder result | new (release build, 2026-11-28) | new |
| `results/release-built/rllbec_1-2_k2.json` | POST HOC (unsealed): built for this release with code/xexact3.py; builder result | new (release build, 2026-11-28) | new |
| `results/release-built/rllbec_1-4_k1.json` | POST HOC (unsealed): built for this release with code/xexact3.py; builder result | new (release build, 2026-11-28) | new |
| `results/release-built/rllbsc_1-4_k1.json` | POST HOC (unsealed): built for this release with code/xexact3.py; builder result | new (release build, 2026-11-28) | new |
| `results/release-built/rllbsc_1-5_k1.json` | POST HOC (unsealed): built for this release with code/xexact3.py; builder result | new (release build, 2026-11-28) | new |
| `results/release-built/trapdoor_k1.json` | POST HOC (unsealed): built for this release with code/xexact3.py; builder result | new (release build, 2026-11-28) | new |
| `results/x3/crosscheck.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/crosscheck.json | no |
| `results/x3/dec_1-10_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/dec_1-10_k1.json | no |
| `results/x3/dec_1-2_k2.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/dec_1-2_k2.json | no |
| `results/x3/dec_2-9_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/dec_2-9_k1.json | no |
| `results/x3/dec_3-7_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/dec_3-7_k1.json | no |
| `results/x3/dec_5-8_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/dec_5-8_k1.json | no |
| `results/x3/formula.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/formula.json | no |
| `results/x3/formula_predictions.json` | predictions computed before the sealed run | exact/x3/formula_predictions.json | no |
| `results/x3/ising_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/ising_k1.json | no |
| `results/x3/ising_k2.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/ising_k2.json | no |
| `results/x3/replay_dec_1-10_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_dec_1-10_k1.json | yes |
| `results/x3/replay_dec_1-2_k2.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_dec_1-2_k2.json | yes |
| `results/x3/replay_dec_2-9_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_dec_2-9_k1.json | yes |
| `results/x3/replay_dec_3-7_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_dec_3-7_k1.json | yes |
| `results/x3/replay_dec_5-8_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_dec_5-8_k1.json | yes |
| `results/x3/replay_ising_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_ising_k1.json | yes |
| `results/x3/replay_ising_k2.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_ising_k2.json | yes |
| `results/x3/replay_rll12bec_1-2_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_rll12bec_1-2_k1.json | yes |
| `results/x3/replay_rllbec_1-2_k3.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_rllbec_1-2_k3.json | yes |
| `results/x3/replay_rllbsc_1-4_k2.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_rllbsc_1-4_k2.json | yes |
| `results/x3/replay_trapdoor_k2.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_trapdoor_k2.json | yes |
| `results/x3/replay_trapdoor_k3.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/replay_trapdoor_k3.json | yes |
| `results/x3/rll12bec_1-2_k1.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/rll12bec_1-2_k1.json | no |
| `results/x3/rllbec_1-2_k3.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/rllbec_1-2_k3.json | no |
| `results/x3/rllbsc_1-4_k2.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/rllbsc_1-4_k2.json | no |
| `results/x3/tamper_ising_k2.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/tamper_ising_k2.json | yes |
| `results/x3/tamper_trapdoor_k2.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/tamper_trapdoor_k2.json | yes |
| `results/x3/trapdoor_k2.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/trapdoor_k2.json | no |
| `results/x3/trapdoor_k2_faketight.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/trapdoor_k2_faketight.json | no |
| `results/x3/trapdoor_k2_powerfirst.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/trapdoor_k2_powerfirst.json | no |
| `results/x3/trapdoor_k2_tamperT.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/trapdoor_k2_tamperT.json | no |
| `results/x3/trapdoor_k3.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/trapdoor_k3.json | no |
| `results/x3/verdict_x3.json` | sealed run 3b1161c2a9: result, replay or control output | exact/x3/runs/verdict_x3.json | no |
| `tools/canon.py` | release kit (unchanged) | lab release kit | no |
| `tools/check_pins.py` | release kit (unchanged) | lab release kit | no |
| `tools/fill_table.py` | writes the results table and the window from the result files | new | new |
| `tools/make_manifest.py` | release kit (unchanged) | lab release kit | no |
| `tools/path_patch.json` | the placeholder table and the patched-file hashes | new | new |
| `tools/pathpatch.py` | release kit (one comment clause naming a tool not shipped here removed) | lab release kit | no |
| `tools/pins.json` | sha256 of the lab file behind each copy | new | new |
| `tools/privacy_scan.txt` | report of the pre-release privacy scan (decode-and-scan) | new | new |
| `transcripts/bar-x/run_main.log` | sealed run 6f42977e2e | exact/run_main.log | no |
| `transcripts/bar-x/verdict_x.out` | scorer printout, 6f42977e2e | exact/verdict_x.out | no |
| `transcripts/bar-x2/verdict_x2.out` | scorer printout, 7b2ee0a667 | exact/verdict_x2.out | no |
| `transcripts/cleanroom/1_replay.log` | fresh-copy run of the documented commands | new (release check) | new |
| `transcripts/cleanroom/2_tamper.log` | fresh-copy run of the documented commands | new (release check) | new |
| `transcripts/cleanroom/3_rebuild.log` | fresh-copy run of the documented commands | new (release check) | new |
| `transcripts/cleanroom/4_formula_crosscheck.log` | fresh-copy run of the documented commands | new (release check) | new |
| `transcripts/cleanroom/5_ising.log` | fresh-copy run of the documented commands | new (release check) | new |
| `transcripts/cleanroom/6_referee.log` | fresh-copy run of the documented commands | new (release check) | new |
| `transcripts/cleanroom/7_figures.log` | fresh-copy run of the documented commands | new (release check) | new |
| `transcripts/cleanroom/8_floor_N24.log` | fresh-copy run of the documented commands | new (release check) | new |
| `transcripts/cleanroom/README.md` | fresh-copy run of the documented commands | new (release check) | new |
| `transcripts/icf/run_main.log` | sealed run d038d90400 | ising/v_closedform/run_main.log | yes |
| `transcripts/ising-ceiling/build_k13.log` | order-13 certificate build | ising/v_closedform/run_k13/build_k13.log | yes |
| `transcripts/ising-ceiling/verify_k13.log` | order-13 certificate check | ising/v_closedform/run_k13/verify_k13.log | no |
| `transcripts/ising-ceiling/verify_orders_1-3-9-11.log` | checks of the order 1, 3, 9, 11 certificates (53a5902cc4) | ising/ub/rerun_a/verify.log | no |
| `transcripts/ising-ceiling/verify_orders_2-12.log` | checks of the order 2, 4-8, 10-12 certificates (8d3989be4a) | ising/ub/curve_b/verify.log | no |
| `transcripts/ising-floor/K1_N16.log` | sealed floor run 4e8845b468 | ising/lb/run_islb1/K1_N16.log | no |
| `transcripts/ising-floor/K2_N20_nb15.log` | sealed floor run 4e8845b468 | ising/lb/run_islb1/K2_N20_nb15.log | no |
| `transcripts/ising-floor/K3_selftest.log` | sealed floor run 4e8845b468 | ising/lb/run_islb1/K3_selftest.log | no |
| `transcripts/ising-floor/K4_null.log` | sealed floor run 4e8845b468 | ising/lb/run_islb1/K4_null.log | no |
| `transcripts/ising-floor/P1_N24.log` | sealed floor run 4e8845b468 | ising/lb/run_islb1/P1_N24.log | no |
| `transcripts/posthoc/posthoc_batch.log` | POST HOC batch log | exact/posthoc_batch.log | no |
| `transcripts/x3/runs_controls.log` | sealed run 3b1161c2a9, controls | exact/x3/runs_controls.log | yes |
| `transcripts/x3/runs_main.log` | sealed run 3b1161c2a9, main | exact/x3/runs_main.log | yes |
