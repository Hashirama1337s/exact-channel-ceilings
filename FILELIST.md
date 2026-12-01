# FILELIST

Moki & Julio (AI-assisted) · version 1.0

## In plain words

Every file in this package: what it is for, where it came from in the working folder, and whether it was changed on the way ("yes": see PATCHES.md), copied byte for byte ("no"), or written for this release ("new"). `MANIFEST.sha256` holds the checksum of every file listed here.

738 files listed here, plus `MANIFEST.sha256` itself.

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
| `bars/BAR-D.md` | degree rule: sealed test file, scorer, driver or lane report | degree/BAR-D.md | yes |
| `bars/BAR-D2-amend1.md` | degree rule: sealed test file, scorer, driver or lane report | degree/BAR-D2-amend1.md | yes |
| `bars/BAR-D2.md` | degree rule: sealed test file, scorer, driver or lane report | degree/BAR-D2.md | yes |
| `bars/BAR-ICF-amend1.md` | sealed test file, scorer or scored result | ising/v_closedform/BAR-ICF-amend1.md | yes |
| `bars/BAR-ICF.md` | sealed test file, scorer or scored result | ising/v_closedform/BAR-ICF.md | yes |
| `bars/BAR-ISLB1.md` | sealed test file, scorer or scored result | ising/lb/BAR-ISLB1.md | yes |
| `bars/BAR-ISUB1.md` | sealed test file, scorer or scored result | ising/BAR-ISUB1.md | yes |
| `bars/BAR-ISUB3.md` | sealed test file, scorer or scored result | ising/ub/BAR-ISUB3.md | yes |
| `bars/BAR-X.md` | sealed test file, scorer or scored result | exact/BAR-X.md | yes |
| `bars/BAR-X2.md` | sealed test file, scorer or scored result | exact/BAR-X2.md | yes |
| `bars/BAR-X3.md` | sealed test file, scorer or scored result | exact/x3/BAR-X3.md | yes |
| `bars/NOTE-ICF-1.md` | sealed test file, scorer or scored result | ising/v_closedform/NOTE-ICF-1.md | yes |
| `bars/REPORT-LANE-D.md` | degree rule: sealed test file, scorer, driver or lane report | degree/REPORT-LANE-D.md | yes |
| `bars/REPORT-X3.md` | sealed test file, scorer or scored result | exact/x3/REPORT-X3.md | yes |
| `bars/RESULT-ICF.md` | sealed test file, scorer or scored result | ising/v_closedform/RESULT-ICF.md | yes |
| `bars/RESULT-ISLB1.md` | sealed test file, scorer or scored result | ising/lb/RESULT-ISLB1.md | no |
| `bars/RESULT-ISUB1.md` | sealed test file, scorer or scored result | ising/ub/RESULT-ISUB1.md | no |
| `bars/RESULT-ISUB1a.md` | sealed test file, scorer or scored result | ising/ub/RESULT-ISUB1a.md | no |
| `bars/RESULT-ISUB3.md` | sealed test file, scorer or scored result | ising/ub/RESULT-ISUB3.md | no |
| `bars/RESULT-X.md` | sealed test file, scorer or scored result | exact/RESULT-X.md | no |
| `bars/RETRACT-X-1.md` | sealed test file, scorer or scored result | exact/RETRACT-X-1.md | no |
| `bars/run_d.sh` | degree rule: sealed test file, scorer, driver or lane report | degree/run_d.sh | yes |
| `bars/run_d2.sh` | degree rule: sealed test file, scorer, driver or lane report | degree/run_d2.sh | yes |
| `bars/run_x3.sh` | sealed test file, scorer or scored result | exact/x3/run_x3.sh | yes |
| `bars/verdict_d.py` | degree rule: sealed test file, scorer, driver or lane report | degree/verdict_d.py | no |
| `bars/verdict_d2.py` | degree rule: sealed test file, scorer, driver or lane report | degree/verdict_d2.py | no |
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
| `certificates/dec_2-5_k1_cert.json` | exact certificate (sealed run 8fa58e0cf4, item P3) | degree/runs/dec/dec_2-5_k1_cert.json | no |
| `certificates/dec_2-7_k1_cert.json` | exact certificate (sealed run 8fa58e0cf4, item P3) | degree/runs/dec/dec_2-7_k1_cert.json | no |
| `certificates/dec_2-9_k1_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/dec_2-9_k1_cert.json | no |
| `certificates/dec_3-11_k1_cert.json` | exact certificate (sealed run 8fa58e0cf4, item P3) | degree/runs/dec/dec_3-11_k1_cert.json | no |
| `certificates/dec_3-7_k1_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/dec_3-7_k1_cert.json | no |
| `certificates/dec_4-9_k1_cert.json` | exact certificate (sealed run 8fa58e0cf4, item P3) | degree/runs/dec/dec_4-9_k1_cert.json | no |
| `certificates/dec_5-6_k1_cert.json` | exact certificate (sealed run 8fa58e0cf4, item P3) | degree/runs/dec/dec_5-6_k1_cert.json | no |
| `certificates/dec_5-8_k1_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/dec_5-8_k1_cert.json | no |
| `certificates/dec_7-12_k1_cert.json` | exact certificate (sealed run 8fa58e0cf4, item P3) | degree/runs/dec/dec_7-12_k1_cert.json | no |
| `certificates/ising_k1_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/ising_k1_cert.json | no |
| `certificates/ising_k2_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/ising_k2_cert.json | no |
| `certificates/referee-posthoc/dec_3-13_k1_cert.json` | exact certificate built by the referee seat (POST HOC, unsealed) | seats/referee-6/dec_3-13_k1_cert.json | no |
| `certificates/referee-posthoc/dec_5-9_k1_cert.json` | exact certificate built by the referee seat (POST HOC, unsealed) | seats/referee-6/dec_5-9_k1_cert.json | no |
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
| `certificates/rllbsc_1-5_k2_a1_cert.json.gz` | exact certificate, degree 80 (run under amendment 944607f831) | degree/runs2/rllbsc_1-5_k2_a1_cert.json | no |
| `certificates/tight_brackets.json` | version 1.1.1: brackets for a = 2^-U tight enough for every printed decimal, with their polynomials and checks | new (version 1.1.1) | new |
| `certificates/trapdoor_k2_cert.json` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/trapdoor_k2_cert.json | no |
| `certificates/trapdoor_k3_cert.json.gz` | exact certificate (sealed run 3b1161c2a9) | exact/x3/runs/trapdoor_k3_cert.json | no |
| `code/README.md` | every command and its expected output | new | new |
| `code/channel_spec.py` | channel tables as exact rationals (byte-identical to the certified-memory-channels release) | published release: certified-memory-channels/code/channel_spec.py | no |
| `code/crosscheck_x3.py` | structure check: the checker's channel builder equals the builder's models | exact/x3/crosscheck_x3.py | yes |
| `code/degree/build_d.py` | driver that built every system of the sealed run (record; lab paths as placeholders) | degree/build_d.py | yes |
| `code/degree/count_d.py` | solution count modulo primes (Singular engine; Linux) | degree/count_d.py | no |
| `code/degree/make_mock.py` | mock systems (record) | degree/make_mock.py | yes |
| `code/degree/mcount_d.py` | solution count modulo primes (msolve engine; Linux) | degree/mcount_d.py | no |
| `code/degree/posthoc/field_q.py` | POST HOC: field read off the tie system over the rationals (has the filter bug described in proofs/CORRECTIONS-D.md) | degree/posthoc/field_q.py | no |
| `code/degree/predict_d2.py` | driver of the second sealed run (record) | degree/predict_d2.py | yes |
| `code/degree/proof/dec_T.py` | Theorem D2: symbolic derivation / table entries / factorisation scan | degree/proof/dec_T.py | no |
| `code/degree/proof/dec_sym.py` | Theorem D2: symbolic derivation / table entries / factorisation scan | degree/proof/dec_sym.py | no |
| `code/degree/proof/irr_scan.py` | Theorem D2: symbolic derivation / table entries / factorisation scan | degree/proof/irr_scan.py | no |
| `code/degree/r2_d.py` | toric (Kushnirenko) degree by the Gale formula | degree/r2_d.py | no |
| `code/degree/sysbuild.py` | builds the tie system of a cell from the channel model and a tied set | degree/sysbuild.py | yes |
| `code/degree/tight_float.py` | float tied set of an uncertified cell (record) | degree/tight_float.py | yes |
| `code/degree/uni_d.py` | exact count over the rationals for one-unknown systems | degree/uni_d.py | no |
| `code/formula_x3.py` | closed-form predictions (DEC order 1, counting law) | exact/x3/formula_x3.py | no |
| `code/irr/enum_M.json` | lab output of the enumeration or of a control | degree/irr/enum_M.json | no |
| `code/irr/enum_M.out` | lab output of the enumeration or of a control | degree/irr/enum_M.out | no |
| `code/irr/enum_M_n2m.out` | lab output of the enumeration or of a control | degree/irr/enum_M_n2m.out | no |
| `code/irr/enum_M_weak.out` | lab output of the enumeration or of a control | degree/irr/enum_M_weak.out | no |
| `code/irr/enum_P.json` | lab output of the enumeration or of a control | degree/irr/enum_P.json | no |
| `code/irr/enum_P.out` | lab output of the enumeration or of a control | degree/irr/enum_P.out | no |
| `code/irr/enum_P_n2m.out` | lab output of the enumeration or of a control | degree/irr/enum_P_n2m.out | no |
| `code/irr/enum_P_weak.out` | lab output of the enumeration or of a control | degree/irr/enum_P_weak.out | no |
| `code/irr/enum_teeth.out` | lab output of the enumeration or of a control | degree/irr/enum_teeth.out | no |
| `code/irr/enum_teeth7_1_-1_2_-1.out` | seven-term teeth control, run for this release | new | new |
| `code/irr/enum_teeth7_1_1_2_-1.out` | seven-term teeth control, run for this release | new | new |
| `code/irr/enum_teeth7_1_1_2_1.out` | seven-term teeth control, run for this release | new | new |
| `code/irr/irr_control.py` | controls: factorisation scan, brute force, teeth | degree/irr/irr_control.py | yes |
| `code/irr/irr_control_120_17.out` | lab output of the enumeration or of a control | degree/irr/irr_control_120_17.out | no |
| `code/irr/lj_enum.py` | Lemma 3: exhaustive real-exponent enumeration (exact integer arithmetic) | degree/irr/lj_enum.py | no |
| `code/irr/run_all.sh` | regenerates every enumeration output | degree/irr/run_all.sh | yes |
| `code/irr/tree_M.txt` | lab output of the enumeration or of a control | degree/irr/tree_M.txt | no |
| `code/irr/tree_P.txt` | lab output of the enumeration or of a control | degree/irr/tree_P.txt | no |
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
| `lean/ChanD.lean` | Lean 4 + Mathlib (Teeth = control that must fail) | Lean project: ChanD.lean | yes |
| `lean/ChanDTeeth.lean` | Lean 4 + Mathlib (Teeth = control that must fail) | Lean project: ChanDTeeth.lean | no |
| `lean/ChanIrr.lean` | Lean 4 + Mathlib (Teeth = control that must fail) | Lean project: ChanIrr.lean | yes |
| `lean/ChanIrrTeeth.lean` | Lean 4 + Mathlib (Teeth = control that must fail) | Lean project: ChanIrrTeeth.lean | yes |
| `lean/ChanX.lean` | Lean 4 + Mathlib: root brackets (Teeth = control that must fail) | Lean project: ChanX.lean | yes |
| `lean/ChanXTeeth.lean` | Lean 4 + Mathlib: root brackets (Teeth = control that must fail) | Lean project: ChanXTeeth.lean | no |
| `lean/IcfA2.lean` | Lean 4 + Mathlib: root brackets (Teeth = control that must fail) | Lean project: IcfA2.lean | yes |
| `lean/IcfA2Teeth.lean` | Lean 4 + Mathlib: root brackets (Teeth = control that must fail) | Lean project: IcfA2Teeth.lean | no |
| `lean/PRINTED-DECIMALS.md` | version 1.1.1: audit of the printed decimals, what the Lean proofs cover, how to replay them | new (version 1.1.1) | new |
| `lean/PrintedDecimals.lean` | version 1.1.1: Lean proofs of every printed decimal (`interval` tactic of anthropics/formal-math, referenced) | new (version 1.1.1) | new |
| `lean/PrintedDecimalsTeeth.lean` | version 1.1.1: 32 false decimal statements that must fail | new (version 1.1.1) | new |
| `notes/PRIOR-ART.md` | sources opened, sources not opened, search results | new | new |
| `paper.md` | the technical write-up | new | new |
| `paper.pdf` | the paper typeset as a PDF (title page, maths, figures); made from the Markdown by tools/make_pdf.py | new | new |
| `proofs/CORRECTIONS-D.md` | dated corrections to the degree-rule drafts and to one sealed amendment (version 1.1) | new | new |
| `proofs/ERROR-LEMMA-ISING.md` | proof draft as the referees read it (fixes: proofs/README.md, paper.md) | ising/lb/ERROR-LEMMA-ISING.md | no |
| `proofs/NODE-B-ISING.md` | proof draft as the referees read it (fixes: proofs/README.md, paper.md) | ising/lb/NODE-B-ISING.md | no |
| `proofs/PROOF-D.md` | proof draft as the referee read it (corrections: proofs/CORRECTIONS-D.md) | degree/PROOF-D.md | no |
| `proofs/PROOF-ICF.md` | proof draft as the referees read it (fixes: proofs/README.md, paper.md) | ising/v_closedform/PROOF-ICF.md | no |
| `proofs/PROOF-IRR.md` | irreducibility proof as the referee read it | degree/irr/PROOF-IRR.md | yes |
| `proofs/PROOF-X.md` | proof draft as the referees read it (fixes: proofs/README.md, paper.md) | exact/PROOF-X.md | no |
| `proofs/README.md` | what the proof drafts are, and where each referee fix is applied | new | new |
| `referees/BLIND-D-1.md` | referee or blind-seat report, verbatim | degree/BLIND-D-1.md | yes |
| `referees/BLIND-ICF-1.md` | referee or blind-seat report, verbatim | ising/v_closedform/BLIND-ICF-1.md | yes |
| `referees/BLIND-X-1.md` | referee or blind-seat report, verbatim | exact/BLIND-X-1.md | yes |
| `referees/REFEREE-D-1.md` | referee or blind-seat report, verbatim | degree/REFEREE-D-1.md | yes |
| `referees/REFEREE-ICF-1.md` | referee or blind-seat report, verbatim | ising/v_closedform/REFEREE-ICF-1.md | yes |
| `referees/REFEREE-IRR-1.md` | referee report on the irreducibility proof, verbatim | degree/irr/REFEREE-IRR-1.md | yes |
| `referees/REFEREE-IRR-2.md` | second referee report on the irreducibility proof: the proof part (lines 1-61) of the release referee's report, verbatim | excerpt (lines 1-61) of release-exact/REFEREE-RELEASE-V11-1.md; the pin is the sha256 of the excerpt | yes |
| `referees/REFEREE-ISLB1.md` | referee or blind-seat report, verbatim | ising/lb/REFEREE-ISLB1.md | yes |
| `referees/REFEREE-ISUB1.md` | referee or blind-seat report, verbatim | ising/REFEREE-ISUB1.md | yes |
| `referees/REFEREE-X-1.md` | referee or blind-seat report, verbatim | exact/REFEREE-X-1.md | yes |
| `referees/code/degree/realsol.out` | referee seat (degree rule): own derivation check, real-solution check, scan output (records) | seats/referee-6/realsol.out | no |
| `referees/code/degree/realsol.py` | referee seat (degree rule): own derivation check, real-solution check, scan output (records) | seats/referee-6/realsol.py | yes |
| `referees/code/degree/ref_dec.out` | referee seat (degree rule): own derivation check, real-solution check, scan output (records) | seats/referee-6/ref_dec.out | no |
| `referees/code/degree/ref_dec.py` | referee seat (degree rule): own derivation check, real-solution check, scan output (records) | seats/referee-6/ref_dec.py | no |
| `referees/code/degree/ref_irr_80.out` | referee seat (degree rule): own derivation check, real-solution check, scan output (records) | seats/referee-6/ref_irr_80.out | no |
| `referees/code/irr/brute_30.out` | referee output (lab run) | seats/referee-7/brute_30.out | no |
| `referees/code/irr/factor_60.out` | referee output (lab run) | seats/referee-7/factor_60.out | no |
| `referees/code/irr/ref_brute.py` | referee: integer brute force of the fingerprint | seats/referee-7/ref_brute.py | no |
| `referees/code/irr/ref_factor.py` | referee: own factorisation scan | seats/referee-7/ref_factor.py | no |
| `referees/code/irr/ref_smt.py` | referee: Lemma 3 as linear real arithmetic, decided by an SMT solver | seats/referee-7/ref_smt.py | yes |
| `referees/code/irr/seat_enum_teeth7_1_-1_2_-1.out` | referee output (lab run) | seats/referee-7/seat_enum_teeth7_1_-1_2_-1.out | no |
| `referees/code/irr/seat_enum_teeth7_1_1_2_-1.out` | referee output (lab run) | seats/referee-7/seat_enum_teeth7_1_1_2_-1.out | no |
| `referees/code/irr/seat_enum_teeth7_1_1_2_1.out` | referee output (lab run) | seats/referee-7/seat_enum_teeth7_1_1_2_1.out | no |
| `referees/code/irr/smt_M.out` | referee output (lab run) | seats/referee-7/smt_M.out | no |
| `referees/code/irr/smt_M_noexcl.out` | referee output (lab run) | seats/referee-7/smt_M_noexcl.out | no |
| `referees/code/irr/smt_P.out` | referee output (lab run) | seats/referee-7/smt_P.out | no |
| `referees/code/irr/smt_P_noexcl.out` | referee output (lab run) | seats/referee-7/smt_P_noexcl.out | no |
| `referees/code/irr/smt_teeth.out` | referee output (lab run) | seats/referee-7/smt_teeth.out | no |
| `referees/code/irr/smt_teeth7_1_-1_2_-1.out` | referee output (lab run) | seats/referee-7/smt_teeth7_1_-1_2_-1.out | no |
| `referees/code/irr/smt_teeth7_1_1_2_-1.out` | referee output (lab run) | seats/referee-7/smt_teeth7_1_1_2_-1.out | no |
| `referees/code/irr/smt_teeth7_1_1_2_1.out` | referee output (lab run) | seats/referee-7/smt_teeth7_1_1_2_1.out | no |
| `referees/code/irr2/fast_M_n2m.out` | second referee output (lab run) | seats/referee-8/fast_M_n2m.out | no |
| `referees/code/irr2/fast_P_gt.out` | second referee output (lab run) | seats/referee-8/fast_P_gt.out | no |
| `referees/code/irr2/fast_P_lt.out` | second referee output (lab run) | seats/referee-8/fast_P_lt.out | no |
| `referees/code/irr2/fast_P_n2m.out` | second referee output (lab run) | seats/referee-8/fast_P_n2m.out | no |
| `referees/code/irr2/fast_teeth7_gt.out` | second referee output: partial, positive control only (stopped at the time limit) | seats/referee-8/fast_teeth7_gt.out | no |
| `referees/code/irr2/out_1_1_-1_-2.txt` | second referee output, second family, both modes (lab run) | seats/referee-8/out_1_1_-1_-2.txt | no |
| `referees/code/irr2/out_teeth_mills.txt` | second referee output: teeth control (lab run) | seats/referee-8/out_teeth_mills.txt | no |
| `referees/code/irr2/r8_d2.py` | second referee: numerical check of the dicode optimum (Theorem D2) | seats/referee-8/r8_d2.py | no |
| `referees/code/irr2/r8_fast.py` | second referee: faster driver of the same search | seats/referee-8/r8_fast.py | no |
| `referees/code/irr2/r8_minfirst.py` | second referee: Lemma 3 by a bottom-up enumeration with certified exact linear programs | seats/referee-8/r8_minfirst.py | no |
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
| `results/degree/irr_scan_40.json` | factorisation scan of the dicode root polynomial, denominators up to 40 | degree/proof/irr_scan_40.json | no |
| `results/degree/posthoc/q_dec_1-10_k1_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_1-10_k1_sym.json | no |
| `results/degree/posthoc/q_dec_1-10_k1_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_1-10_k1_sym.ms | no |
| `results/degree/posthoc/q_dec_1-2_k2_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_1-2_k2_sym.json | no |
| `results/degree/posthoc/q_dec_1-2_k2_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_1-2_k2_sym.ms | no |
| `results/degree/posthoc/q_dec_2-5_k1_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_2-5_k1_sym.json | no |
| `results/degree/posthoc/q_dec_2-5_k1_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_2-5_k1_sym.ms | no |
| `results/degree/posthoc/q_dec_2-7_k1_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_2-7_k1_sym.json | no |
| `results/degree/posthoc/q_dec_2-7_k1_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_2-7_k1_sym.ms | no |
| `results/degree/posthoc/q_dec_2-9_k1_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_2-9_k1_sym.json | no |
| `results/degree/posthoc/q_dec_2-9_k1_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_2-9_k1_sym.ms | no |
| `results/degree/posthoc/q_dec_3-11_k1_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_3-11_k1_sym.json | no |
| `results/degree/posthoc/q_dec_3-11_k1_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_3-11_k1_sym.ms | no |
| `results/degree/posthoc/q_dec_3-7_k1_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_3-7_k1_sym.json | no |
| `results/degree/posthoc/q_dec_3-7_k1_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_3-7_k1_sym.ms | no |
| `results/degree/posthoc/q_dec_4-9_k1_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_4-9_k1_sym.json | no |
| `results/degree/posthoc/q_dec_4-9_k1_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_4-9_k1_sym.ms | no |
| `results/degree/posthoc/q_dec_5-6_k1_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_5-6_k1_sym.json | no |
| `results/degree/posthoc/q_dec_5-6_k1_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_5-6_k1_sym.ms | no |
| `results/degree/posthoc/q_dec_5-8_k1_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_5-8_k1_sym.json | no |
| `results/degree/posthoc/q_dec_5-8_k1_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_5-8_k1_sym.ms | no |
| `results/degree/posthoc/q_dec_7-12_k1_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_7-12_k1_sym.json | no |
| `results/degree/posthoc/q_dec_7-12_k1_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_dec_7-12_k1_sym.ms | no |
| `results/degree/posthoc/q_ising_k3_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_ising_k3_sym.json | no |
| `results/degree/posthoc/q_ising_k3_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_ising_k3_sym.ms | no |
| `results/degree/posthoc/q_ising_k4_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_ising_k4_sym.json | no |
| `results/degree/posthoc/q_ising_k4_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_ising_k4_sym.ms | no |
| `results/degree/posthoc/q_rllbec_1-2_k2.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_rllbec_1-2_k2.json | no |
| `results/degree/posthoc/q_rllbec_1-2_k2.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_rllbec_1-2_k2.ms | no |
| `results/degree/posthoc/q_rllbec_1-2_k3.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_rllbec_1-2_k3.json | no |
| `results/degree/posthoc/q_rllbec_1-2_k3.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_rllbec_1-2_k3.ms | no |
| `results/degree/posthoc/q_rllbsc_1-4_k2.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_rllbsc_1-4_k2.json | no |
| `results/degree/posthoc/q_rllbsc_1-4_k2.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_rllbsc_1-4_k2.ms | no |
| `results/degree/posthoc/q_rllbsc_1-5_k2.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_rllbsc_1-5_k2.json | no |
| `results/degree/posthoc/q_rllbsc_1-5_k2.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_rllbsc_1-5_k2.ms | no |
| `results/degree/posthoc/q_trapdoor_k3_sym.json` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_trapdoor_k3_sym.json | no |
| `results/degree/posthoc/q_trapdoor_k3_sym.ms` | POST HOC (unsealed): tie system solved over the rationals (input .ms, summary .json) | degree/posthoc/q_trapdoor_k3_sym.ms | no |
| `results/degree/runs/build.json` | sealed run 8fa58e0cf4 | degree/runs/build.json | yes |
| `results/degree/runs/build_fresh.json` | sealed run 8fa58e0cf4 | degree/runs/build_fresh.json | no |
| `results/degree/runs/build_hashes.json` | sealed run 8fa58e0cf4 | degree/runs/build_hashes.json | no |
| `results/degree/runs/build_hashes_fresh.json` | sealed run 8fa58e0cf4 | degree/runs/build_hashes_fresh.json | no |
| `results/degree/runs/cnt/dec_1-10_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-10_k1_actual.json | no |
| `results/degree/runs/cnt/dec_1-10_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-10_k1_null.json | no |
| `results/degree/runs/cnt/dec_1-10_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-10_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_1-10_k1_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-10_k1_sym_actual_inv.json | no |
| `results/degree/runs/cnt/dec_1-10_k1_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-10_k1_sym_genconst.json | no |
| `results/degree/runs/cnt/dec_1-10_k1_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-10_k1_sym_genforms.json | no |
| `results/degree/runs/cnt/dec_1-10_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-10_k1_sym_singular.json | no |
| `results/degree/runs/cnt/dec_1-2_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k1_actual.json | no |
| `results/degree/runs/cnt/dec_1-2_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k1_null.json | no |
| `results/degree/runs/cnt/dec_1-2_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_1-2_k1_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k1_sym_actual_inv.json | no |
| `results/degree/runs/cnt/dec_1-2_k1_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k1_sym_genconst.json | no |
| `results/degree/runs/cnt/dec_1-2_k1_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k1_sym_genforms.json | no |
| `results/degree/runs/cnt/dec_1-2_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k1_sym_singular.json | no |
| `results/degree/runs/cnt/dec_1-2_k2_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k2_actual.json | no |
| `results/degree/runs/cnt/dec_1-2_k2_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k2_null.json | no |
| `results/degree/runs/cnt/dec_1-2_k2_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k2_sym_actual.json | no |
| `results/degree/runs/cnt/dec_1-2_k2_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k2_sym_actual_inv.json | no |
| `results/degree/runs/cnt/dec_1-2_k2_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k2_sym_genconst.json | no |
| `results/degree/runs/cnt/dec_1-2_k2_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_1-2_k2_sym_genforms.json | no |
| `results/degree/runs/cnt/dec_2-5_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-5_k1_actual.json | no |
| `results/degree/runs/cnt/dec_2-5_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-5_k1_null.json | no |
| `results/degree/runs/cnt/dec_2-5_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-5_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_2-5_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-5_k1_sym_singular.json | no |
| `results/degree/runs/cnt/dec_2-7_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-7_k1_actual.json | no |
| `results/degree/runs/cnt/dec_2-7_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-7_k1_null.json | no |
| `results/degree/runs/cnt/dec_2-7_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-7_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_2-7_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-7_k1_sym_singular.json | no |
| `results/degree/runs/cnt/dec_2-9_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-9_k1_actual.json | no |
| `results/degree/runs/cnt/dec_2-9_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-9_k1_null.json | no |
| `results/degree/runs/cnt/dec_2-9_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-9_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_2-9_k1_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-9_k1_sym_actual_inv.json | no |
| `results/degree/runs/cnt/dec_2-9_k1_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-9_k1_sym_genconst.json | no |
| `results/degree/runs/cnt/dec_2-9_k1_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-9_k1_sym_genforms.json | no |
| `results/degree/runs/cnt/dec_2-9_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_2-9_k1_sym_singular.json | no |
| `results/degree/runs/cnt/dec_3-11_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-11_k1_actual.json | no |
| `results/degree/runs/cnt/dec_3-11_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-11_k1_null.json | no |
| `results/degree/runs/cnt/dec_3-11_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-11_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_3-11_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-11_k1_sym_singular.json | no |
| `results/degree/runs/cnt/dec_3-7_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-7_k1_actual.json | no |
| `results/degree/runs/cnt/dec_3-7_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-7_k1_null.json | no |
| `results/degree/runs/cnt/dec_3-7_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-7_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_3-7_k1_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-7_k1_sym_actual_inv.json | no |
| `results/degree/runs/cnt/dec_3-7_k1_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-7_k1_sym_genconst.json | no |
| `results/degree/runs/cnt/dec_3-7_k1_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-7_k1_sym_genforms.json | no |
| `results/degree/runs/cnt/dec_3-7_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_3-7_k1_sym_singular.json | no |
| `results/degree/runs/cnt/dec_4-9_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_4-9_k1_actual.json | no |
| `results/degree/runs/cnt/dec_4-9_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_4-9_k1_null.json | no |
| `results/degree/runs/cnt/dec_4-9_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_4-9_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_4-9_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_4-9_k1_sym_singular.json | no |
| `results/degree/runs/cnt/dec_5-6_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-6_k1_actual.json | no |
| `results/degree/runs/cnt/dec_5-6_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-6_k1_null.json | no |
| `results/degree/runs/cnt/dec_5-6_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-6_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_5-6_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-6_k1_sym_singular.json | no |
| `results/degree/runs/cnt/dec_5-8_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-8_k1_actual.json | no |
| `results/degree/runs/cnt/dec_5-8_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-8_k1_null.json | no |
| `results/degree/runs/cnt/dec_5-8_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-8_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_5-8_k1_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-8_k1_sym_actual_inv.json | no |
| `results/degree/runs/cnt/dec_5-8_k1_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-8_k1_sym_genconst.json | no |
| `results/degree/runs/cnt/dec_5-8_k1_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-8_k1_sym_genforms.json | no |
| `results/degree/runs/cnt/dec_5-8_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_5-8_k1_sym_singular.json | no |
| `results/degree/runs/cnt/dec_7-12_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_7-12_k1_actual.json | no |
| `results/degree/runs/cnt/dec_7-12_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_7-12_k1_null.json | no |
| `results/degree/runs/cnt/dec_7-12_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_7-12_k1_sym_actual.json | no |
| `results/degree/runs/cnt/dec_7-12_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/dec_7-12_k1_sym_singular.json | no |
| `results/degree/runs/cnt/ising_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k1_actual.json | no |
| `results/degree/runs/cnt/ising_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k1_null.json | no |
| `results/degree/runs/cnt/ising_k1_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k1_singular.json | no |
| `results/degree/runs/cnt/ising_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k1_sym_actual.json | no |
| `results/degree/runs/cnt/ising_k1_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k1_sym_actual_inv.json | no |
| `results/degree/runs/cnt/ising_k1_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k1_sym_genconst.json | no |
| `results/degree/runs/cnt/ising_k1_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k1_sym_genforms.json | no |
| `results/degree/runs/cnt/ising_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k1_sym_singular.json | no |
| `results/degree/runs/cnt/ising_k2_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k2_actual.json | no |
| `results/degree/runs/cnt/ising_k2_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k2_null.json | no |
| `results/degree/runs/cnt/ising_k2_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k2_singular.json | no |
| `results/degree/runs/cnt/ising_k2_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k2_sym_actual.json | no |
| `results/degree/runs/cnt/ising_k2_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k2_sym_actual_inv.json | no |
| `results/degree/runs/cnt/ising_k2_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k2_sym_genconst.json | no |
| `results/degree/runs/cnt/ising_k2_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k2_sym_genforms.json | no |
| `results/degree/runs/cnt/ising_k2_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k2_sym_singular.json | no |
| `results/degree/runs/cnt/ising_k3_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k3_actual.json | no |
| `results/degree/runs/cnt/ising_k3_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k3_null.json | no |
| `results/degree/runs/cnt/ising_k3_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k3_sym_actual.json | no |
| `results/degree/runs/cnt/ising_k3_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k3_sym_actual_inv.json | no |
| `results/degree/runs/cnt/ising_k3_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k3_sym_genconst.json | no |
| `results/degree/runs/cnt/ising_k3_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k3_sym_genforms.json | no |
| `results/degree/runs/cnt/ising_k4_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k4_actual.json | no |
| `results/degree/runs/cnt/ising_k4_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k4_null.json | no |
| `results/degree/runs/cnt/ising_k4_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k4_sym_actual.json | no |
| `results/degree/runs/cnt/ising_k4_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k4_sym_actual_inv.json | no |
| `results/degree/runs/cnt/ising_k4_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k4_sym_genconst.json | no |
| `results/degree/runs/cnt/ising_k4_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/ising_k4_sym_genforms.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k1_actual.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k1_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k1_actual_inv.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k1_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k1_genconst.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k1_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k1_genforms.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k1_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k1_singular.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k2_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k2_actual.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k2_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k2_actual_inv.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k2_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k2_genconst.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k2_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k2_genforms.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k2_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k2_null.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k2_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k2_singular.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k3_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k3_actual.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k3_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k3_actual_inv.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k3_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k3_genconst.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k3_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k3_genforms.json | no |
| `results/degree/runs/cnt/rllbec_1-2_k3_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-2_k3_null.json | no |
| `results/degree/runs/cnt/rllbec_1-4_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-4_k1_actual.json | no |
| `results/degree/runs/cnt/rllbec_1-4_k1_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-4_k1_actual_inv.json | no |
| `results/degree/runs/cnt/rllbec_1-4_k1_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-4_k1_genconst.json | no |
| `results/degree/runs/cnt/rllbec_1-4_k1_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-4_k1_genforms.json | no |
| `results/degree/runs/cnt/rllbec_1-4_k1_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbec_1-4_k1_singular.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k1_actual.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k1_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k1_actual_inv.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k1_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k1_genconst.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k1_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k1_genforms.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k1_null.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k1_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k1_singular.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k2_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k2_actual.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k2_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k2_actual_inv.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k2_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k2_genconst.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k2_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k2_genforms.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k2_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k2_null.json | no |
| `results/degree/runs/cnt/rllbsc_1-4_k2_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-4_k2_singular.json | no |
| `results/degree/runs/cnt/rllbsc_1-5_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-5_k1_actual.json | no |
| `results/degree/runs/cnt/rllbsc_1-5_k1_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-5_k1_actual_inv.json | no |
| `results/degree/runs/cnt/rllbsc_1-5_k1_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-5_k1_genconst.json | no |
| `results/degree/runs/cnt/rllbsc_1-5_k1_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-5_k1_genforms.json | no |
| `results/degree/runs/cnt/rllbsc_1-5_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-5_k1_null.json | no |
| `results/degree/runs/cnt/rllbsc_1-5_k1_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/rllbsc_1-5_k1_singular.json | no |
| `results/degree/runs/cnt/trapdoor_k1_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k1_actual.json | no |
| `results/degree/runs/cnt/trapdoor_k1_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k1_null.json | no |
| `results/degree/runs/cnt/trapdoor_k1_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k1_singular.json | no |
| `results/degree/runs/cnt/trapdoor_k1_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k1_sym_actual.json | no |
| `results/degree/runs/cnt/trapdoor_k1_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k1_sym_actual_inv.json | no |
| `results/degree/runs/cnt/trapdoor_k1_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k1_sym_genconst.json | no |
| `results/degree/runs/cnt/trapdoor_k1_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k1_sym_genforms.json | no |
| `results/degree/runs/cnt/trapdoor_k1_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k1_sym_singular.json | no |
| `results/degree/runs/cnt/trapdoor_k2_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k2_actual.json | no |
| `results/degree/runs/cnt/trapdoor_k2_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k2_null.json | no |
| `results/degree/runs/cnt/trapdoor_k2_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k2_singular.json | no |
| `results/degree/runs/cnt/trapdoor_k2_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k2_sym_actual.json | no |
| `results/degree/runs/cnt/trapdoor_k2_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k2_sym_actual_inv.json | no |
| `results/degree/runs/cnt/trapdoor_k2_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k2_sym_genconst.json | no |
| `results/degree/runs/cnt/trapdoor_k2_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k2_sym_genforms.json | no |
| `results/degree/runs/cnt/trapdoor_k2_sym_singular.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k2_sym_singular.json | no |
| `results/degree/runs/cnt/trapdoor_k3_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k3_actual.json | no |
| `results/degree/runs/cnt/trapdoor_k3_null.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k3_null.json | no |
| `results/degree/runs/cnt/trapdoor_k3_sym_actual.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k3_sym_actual.json | no |
| `results/degree/runs/cnt/trapdoor_k3_sym_actual_inv.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k3_sym_actual_inv.json | no |
| `results/degree/runs/cnt/trapdoor_k3_sym_genconst.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k3_sym_genconst.json | no |
| `results/degree/runs/cnt/trapdoor_k3_sym_genforms.json` | sealed run 8fa58e0cf4 | degree/runs/cnt/trapdoor_k3_sym_genforms.json | no |
| `results/degree/runs/dec/dec_2-5_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/dec_2-5_k1.json | no |
| `results/degree/runs/dec/dec_2-7_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/dec_2-7_k1.json | no |
| `results/degree/runs/dec/dec_3-11_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/dec_3-11_k1.json | no |
| `results/degree/runs/dec/dec_4-9_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/dec_4-9_k1.json | no |
| `results/degree/runs/dec/dec_5-6_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/dec_5-6_k1.json | no |
| `results/degree/runs/dec/dec_7-12_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/dec_7-12_k1.json | no |
| `results/degree/runs/dec/replay_dec_2-5_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/replay_dec_2-5_k1.json | yes |
| `results/degree/runs/dec/replay_dec_2-7_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/replay_dec_2-7_k1.json | yes |
| `results/degree/runs/dec/replay_dec_3-11_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/replay_dec_3-11_k1.json | yes |
| `results/degree/runs/dec/replay_dec_4-9_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/replay_dec_4-9_k1.json | yes |
| `results/degree/runs/dec/replay_dec_5-6_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/replay_dec_5-6_k1.json | yes |
| `results/degree/runs/dec/replay_dec_7-12_k1.json` | sealed run 8fa58e0cf4 | degree/runs/dec/replay_dec_7-12_k1.json | yes |
| `results/degree/runs/null/dec_1-10_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_1-10_k1.json | no |
| `results/degree/runs/null/dec_1-2_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_1-2_k1.json | no |
| `results/degree/runs/null/dec_1-2_k2.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_1-2_k2.json | no |
| `results/degree/runs/null/dec_2-5_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_2-5_k1.json | no |
| `results/degree/runs/null/dec_2-7_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_2-7_k1.json | no |
| `results/degree/runs/null/dec_2-9_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_2-9_k1.json | no |
| `results/degree/runs/null/dec_3-11_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_3-11_k1.json | no |
| `results/degree/runs/null/dec_3-7_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_3-7_k1.json | no |
| `results/degree/runs/null/dec_4-9_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_4-9_k1.json | no |
| `results/degree/runs/null/dec_5-6_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_5-6_k1.json | no |
| `results/degree/runs/null/dec_5-8_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_5-8_k1.json | no |
| `results/degree/runs/null/dec_7-12_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/dec_7-12_k1.json | no |
| `results/degree/runs/null/ising_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/ising_k1.json | no |
| `results/degree/runs/null/ising_k2.json` | sealed run 8fa58e0cf4 | degree/runs/null/ising_k2.json | no |
| `results/degree/runs/null/ising_k3.json` | sealed run 8fa58e0cf4 | degree/runs/null/ising_k3.json | no |
| `results/degree/runs/null/ising_k4.json` | sealed run 8fa58e0cf4 | degree/runs/null/ising_k4.json | no |
| `results/degree/runs/null/rllbec_1-2_k2.json` | sealed run 8fa58e0cf4 | degree/runs/null/rllbec_1-2_k2.json | no |
| `results/degree/runs/null/rllbec_1-2_k3.json` | sealed run 8fa58e0cf4 | degree/runs/null/rllbec_1-2_k3.json | no |
| `results/degree/runs/null/rllbsc_1-4_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/rllbsc_1-4_k1.json | no |
| `results/degree/runs/null/rllbsc_1-4_k2.json` | sealed run 8fa58e0cf4 | degree/runs/null/rllbsc_1-4_k2.json | no |
| `results/degree/runs/null/rllbsc_1-5_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/rllbsc_1-5_k1.json | no |
| `results/degree/runs/null/trapdoor_k1.json` | sealed run 8fa58e0cf4 | degree/runs/null/trapdoor_k1.json | no |
| `results/degree/runs/null/trapdoor_k2.json` | sealed run 8fa58e0cf4 | degree/runs/null/trapdoor_k2.json | no |
| `results/degree/runs/null/trapdoor_k3.json` | sealed run 8fa58e0cf4 | degree/runs/null/trapdoor_k3.json | no |
| `results/degree/runs/r2/dec_1-10_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_1-10_k1.json | no |
| `results/degree/runs/r2/dec_1-10_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_1-10_k1_sym.json | no |
| `results/degree/runs/r2/dec_1-2_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_1-2_k1.json | no |
| `results/degree/runs/r2/dec_1-2_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_1-2_k1_sym.json | no |
| `results/degree/runs/r2/dec_1-2_k2.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_1-2_k2.json | no |
| `results/degree/runs/r2/dec_1-2_k2_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_1-2_k2_sym.json | no |
| `results/degree/runs/r2/dec_2-5_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_2-5_k1.json | no |
| `results/degree/runs/r2/dec_2-5_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_2-5_k1_sym.json | no |
| `results/degree/runs/r2/dec_2-7_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_2-7_k1.json | no |
| `results/degree/runs/r2/dec_2-7_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_2-7_k1_sym.json | no |
| `results/degree/runs/r2/dec_2-9_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_2-9_k1.json | no |
| `results/degree/runs/r2/dec_2-9_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_2-9_k1_sym.json | no |
| `results/degree/runs/r2/dec_3-11_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_3-11_k1.json | no |
| `results/degree/runs/r2/dec_3-11_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_3-11_k1_sym.json | no |
| `results/degree/runs/r2/dec_3-7_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_3-7_k1.json | no |
| `results/degree/runs/r2/dec_3-7_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_3-7_k1_sym.json | no |
| `results/degree/runs/r2/dec_4-9_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_4-9_k1.json | no |
| `results/degree/runs/r2/dec_4-9_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_4-9_k1_sym.json | no |
| `results/degree/runs/r2/dec_5-6_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_5-6_k1.json | no |
| `results/degree/runs/r2/dec_5-6_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_5-6_k1_sym.json | no |
| `results/degree/runs/r2/dec_5-8_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_5-8_k1.json | no |
| `results/degree/runs/r2/dec_5-8_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_5-8_k1_sym.json | no |
| `results/degree/runs/r2/dec_7-12_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_7-12_k1.json | no |
| `results/degree/runs/r2/dec_7-12_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/dec_7-12_k1_sym.json | no |
| `results/degree/runs/r2/ising_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/ising_k1.json | no |
| `results/degree/runs/r2/ising_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/ising_k1_sym.json | no |
| `results/degree/runs/r2/ising_k2.json` | sealed run 8fa58e0cf4 | degree/runs/r2/ising_k2.json | no |
| `results/degree/runs/r2/ising_k2_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/ising_k2_sym.json | no |
| `results/degree/runs/r2/ising_k3.json` | sealed run 8fa58e0cf4 | degree/runs/r2/ising_k3.json | no |
| `results/degree/runs/r2/ising_k3_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/ising_k3_sym.json | no |
| `results/degree/runs/r2/ising_k4.json` | sealed run 8fa58e0cf4 | degree/runs/r2/ising_k4.json | no |
| `results/degree/runs/r2/ising_k4_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/ising_k4_sym.json | no |
| `results/degree/runs/r2/rllbec_1-2_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/rllbec_1-2_k1.json | no |
| `results/degree/runs/r2/rllbec_1-2_k2.json` | sealed run 8fa58e0cf4 | degree/runs/r2/rllbec_1-2_k2.json | no |
| `results/degree/runs/r2/rllbec_1-2_k3.json` | sealed run 8fa58e0cf4 | degree/runs/r2/rllbec_1-2_k3.json | no |
| `results/degree/runs/r2/rllbec_1-4_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/rllbec_1-4_k1.json | no |
| `results/degree/runs/r2/rllbsc_1-4_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/rllbsc_1-4_k1.json | no |
| `results/degree/runs/r2/rllbsc_1-4_k2.json` | sealed run 8fa58e0cf4 | degree/runs/r2/rllbsc_1-4_k2.json | no |
| `results/degree/runs/r2/rllbsc_1-5_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/rllbsc_1-5_k1.json | no |
| `results/degree/runs/r2/trapdoor_k1.json` | sealed run 8fa58e0cf4 | degree/runs/r2/trapdoor_k1.json | no |
| `results/degree/runs/r2/trapdoor_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/trapdoor_k1_sym.json | no |
| `results/degree/runs/r2/trapdoor_k2.json` | sealed run 8fa58e0cf4 | degree/runs/r2/trapdoor_k2.json | no |
| `results/degree/runs/r2/trapdoor_k2_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/trapdoor_k2_sym.json | no |
| `results/degree/runs/r2/trapdoor_k3.json` | sealed run 8fa58e0cf4 | degree/runs/r2/trapdoor_k3.json | no |
| `results/degree/runs/r2/trapdoor_k3_sym.json` | sealed run 8fa58e0cf4 | degree/runs/r2/trapdoor_k3_sym.json | no |
| `results/degree/runs/sys/dec_1-10_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_1-10_k1.json | no |
| `results/degree/runs/sys/dec_1-10_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_1-10_k1_sym.json | no |
| `results/degree/runs/sys/dec_1-2_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_1-2_k1.json | no |
| `results/degree/runs/sys/dec_1-2_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_1-2_k1_sym.json | no |
| `results/degree/runs/sys/dec_1-2_k2.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_1-2_k2.json | no |
| `results/degree/runs/sys/dec_1-2_k2_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_1-2_k2_sym.json | no |
| `results/degree/runs/sys/dec_2-5_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_2-5_k1.json | no |
| `results/degree/runs/sys/dec_2-5_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_2-5_k1_sym.json | no |
| `results/degree/runs/sys/dec_2-7_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_2-7_k1.json | no |
| `results/degree/runs/sys/dec_2-7_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_2-7_k1_sym.json | no |
| `results/degree/runs/sys/dec_2-9_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_2-9_k1.json | no |
| `results/degree/runs/sys/dec_2-9_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_2-9_k1_sym.json | no |
| `results/degree/runs/sys/dec_3-11_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_3-11_k1.json | no |
| `results/degree/runs/sys/dec_3-11_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_3-11_k1_sym.json | no |
| `results/degree/runs/sys/dec_3-7_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_3-7_k1.json | no |
| `results/degree/runs/sys/dec_3-7_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_3-7_k1_sym.json | no |
| `results/degree/runs/sys/dec_4-9_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_4-9_k1.json | no |
| `results/degree/runs/sys/dec_4-9_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_4-9_k1_sym.json | no |
| `results/degree/runs/sys/dec_5-6_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_5-6_k1.json | no |
| `results/degree/runs/sys/dec_5-6_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_5-6_k1_sym.json | no |
| `results/degree/runs/sys/dec_5-8_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_5-8_k1.json | no |
| `results/degree/runs/sys/dec_5-8_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_5-8_k1_sym.json | no |
| `results/degree/runs/sys/dec_7-12_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_7-12_k1.json | no |
| `results/degree/runs/sys/dec_7-12_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/dec_7-12_k1_sym.json | no |
| `results/degree/runs/sys/ising_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/ising_k1.json | no |
| `results/degree/runs/sys/ising_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/ising_k1_sym.json | no |
| `results/degree/runs/sys/ising_k2.json` | sealed run 8fa58e0cf4 | degree/runs/sys/ising_k2.json | no |
| `results/degree/runs/sys/ising_k2_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/ising_k2_sym.json | no |
| `results/degree/runs/sys/ising_k3.json` | sealed run 8fa58e0cf4 | degree/runs/sys/ising_k3.json | no |
| `results/degree/runs/sys/ising_k3_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/ising_k3_sym.json | no |
| `results/degree/runs/sys/ising_k4.json` | sealed run 8fa58e0cf4 | degree/runs/sys/ising_k4.json | no |
| `results/degree/runs/sys/ising_k4_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/ising_k4_sym.json | no |
| `results/degree/runs/sys/rllbec_1-2_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/rllbec_1-2_k1.json | no |
| `results/degree/runs/sys/rllbec_1-2_k2.json` | sealed run 8fa58e0cf4 | degree/runs/sys/rllbec_1-2_k2.json | no |
| `results/degree/runs/sys/rllbec_1-2_k3.json` | sealed run 8fa58e0cf4 | degree/runs/sys/rllbec_1-2_k3.json | no |
| `results/degree/runs/sys/rllbec_1-4_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/rllbec_1-4_k1.json | no |
| `results/degree/runs/sys/rllbsc_1-4_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/rllbsc_1-4_k1.json | no |
| `results/degree/runs/sys/rllbsc_1-4_k2.json` | sealed run 8fa58e0cf4 | degree/runs/sys/rllbsc_1-4_k2.json | no |
| `results/degree/runs/sys/rllbsc_1-5_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/rllbsc_1-5_k1.json | no |
| `results/degree/runs/sys/trapdoor_k1.json` | sealed run 8fa58e0cf4 | degree/runs/sys/trapdoor_k1.json | no |
| `results/degree/runs/sys/trapdoor_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/trapdoor_k1_sym.json | no |
| `results/degree/runs/sys/trapdoor_k2.json` | sealed run 8fa58e0cf4 | degree/runs/sys/trapdoor_k2.json | no |
| `results/degree/runs/sys/trapdoor_k2_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/trapdoor_k2_sym.json | no |
| `results/degree/runs/sys/trapdoor_k3.json` | sealed run 8fa58e0cf4 | degree/runs/sys/trapdoor_k3.json | no |
| `results/degree/runs/sys/trapdoor_k3_sym.json` | sealed run 8fa58e0cf4 | degree/runs/sys/trapdoor_k3_sym.json | no |
| `results/degree/runs/toy/toy1_inv.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy1_inv.json | no |
| `results/degree/runs/toy/toy1_one.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy1_one.json | no |
| `results/degree/runs/toy/toy1_r2.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy1_r2.json | no |
| `results/degree/runs/toy/toy1_uni.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy1_uni.json | no |
| `results/degree/runs/toy/toy2_inv.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy2_inv.json | no |
| `results/degree/runs/toy/toy2_one.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy2_one.json | no |
| `results/degree/runs/toy/toy2_r2.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy2_r2.json | no |
| `results/degree/runs/toy/toy2_uni.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy2_uni.json | no |
| `results/degree/runs/toy/toy3_inv.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy3_inv.json | no |
| `results/degree/runs/toy/toy3_one.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy3_one.json | no |
| `results/degree/runs/toy/toy3_r2.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy3_r2.json | no |
| `results/degree/runs/toy/toy4_one.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy4_one.json | no |
| `results/degree/runs/toy/toy5_one.json` | sealed run 8fa58e0cf4 | degree/runs/toy/toy5_one.json | no |
| `results/degree/runs/uni/ising_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/uni/ising_k1_sym.json | no |
| `results/degree/runs/uni/ising_k2_sym.json` | sealed run 8fa58e0cf4 | degree/runs/uni/ising_k2_sym.json | no |
| `results/degree/runs/uni/rllbec_1-2_k1.json` | sealed run 8fa58e0cf4 | degree/runs/uni/rllbec_1-2_k1.json | no |
| `results/degree/runs/uni/rllbec_1-4_k1.json` | sealed run 8fa58e0cf4 | degree/runs/uni/rllbec_1-4_k1.json | no |
| `results/degree/runs/uni/rllbsc_1-4_k1.json` | sealed run 8fa58e0cf4 | degree/runs/uni/rllbsc_1-4_k1.json | no |
| `results/degree/runs/uni/rllbsc_1-5_k1.json` | sealed run 8fa58e0cf4 | degree/runs/uni/rllbsc_1-5_k1.json | no |
| `results/degree/runs/uni/trapdoor_k1_sym.json` | sealed run 8fa58e0cf4 | degree/runs/uni/trapdoor_k1_sym.json | no |
| `results/degree/runs/uni/trapdoor_k2_sym.json` | sealed run 8fa58e0cf4 | degree/runs/uni/trapdoor_k2_sym.json | no |
| `results/degree/runs/verdict_d.json` | sealed run 8fa58e0cf4 | degree/runs/verdict_d.json | no |
| `results/degree/runs2/cnt_ising_k5_inv.json` | sealed run 41ee063577 | degree/runs2/cnt_ising_k5_inv.json | no |
| `results/degree/runs2/cnt_ising_k5_one.json` | sealed run 41ee063577 | degree/runs2/cnt_ising_k5_one.json | no |
| `results/degree/runs2/cnt_ising_k5_sym_one.json` | sealed run 41ee063577 | degree/runs2/cnt_ising_k5_sym_one.json | no |
| `results/degree/runs2/cnt_rllbsc_1-5_k2_inv.json` | sealed run 41ee063577 | degree/runs2/cnt_rllbsc_1-5_k2_inv.json | no |
| `results/degree/runs2/cnt_rllbsc_1-5_k2_null_inv.json` | sealed run 41ee063577 | degree/runs2/cnt_rllbsc_1-5_k2_null_inv.json | no |
| `results/degree/runs2/cnt_rllbsc_1-5_k2_null_one.json` | sealed run 41ee063577 | degree/runs2/cnt_rllbsc_1-5_k2_null_one.json | no |
| `results/degree/runs2/cnt_rllbsc_1-5_k2_one.json` | sealed run 41ee063577 | degree/runs2/cnt_rllbsc_1-5_k2_one.json | no |
| `results/degree/runs2/replay_rllbsc_1-5_k2_a1.json` | sealed run 41ee063577 | degree/runs2/replay_rllbsc_1-5_k2_a1.json | yes |
| `results/degree/runs2/rllbsc_1-5_k2.json` | sealed run 41ee063577 | degree/runs2/rllbsc_1-5_k2.json | no |
| `results/degree/runs2/rllbsc_1-5_k2_a1.json` | sealed run 41ee063577 | degree/runs2/rllbsc_1-5_k2_a1.json | no |
| `results/degree/runs2/struct_ising_k5.json` | sealed run 41ee063577 | degree/runs2/struct_ising_k5.json | no |
| `results/degree/runs2/struct_rllbsc_1-5_k2.json` | sealed run 41ee063577 | degree/runs2/struct_rllbsc_1-5_k2.json | no |
| `results/degree/runs2/sys_ising_k5.json` | sealed run 41ee063577 | degree/runs2/sys_ising_k5.json | no |
| `results/degree/runs2/sys_ising_k5_null.json` | sealed run 41ee063577 | degree/runs2/sys_ising_k5_null.json | no |
| `results/degree/runs2/sys_ising_k5_sym.json` | sealed run 41ee063577 | degree/runs2/sys_ising_k5_sym.json | no |
| `results/degree/runs2/sys_rllbsc_1-5_k2.json` | sealed run 41ee063577 | degree/runs2/sys_rllbsc_1-5_k2.json | no |
| `results/degree/runs2/sys_rllbsc_1-5_k2_null.json` | sealed run 41ee063577 | degree/runs2/sys_rllbsc_1-5_k2_null.json | no |
| `results/degree/runs2/tight_ising_k5.json` | sealed run 41ee063577 | degree/runs2/tight_ising_k5.json | no |
| `results/degree/runs2/tight_rllbsc_1-5_k2.json` | sealed run 41ee063577 | degree/runs2/tight_rllbsc_1-5_k2.json | no |
| `results/degree/runs2/tight_trapdoor_k4.json` | sealed run 41ee063577 | degree/runs2/tight_trapdoor_k4.json | no |
| `results/degree/runs2/verdict_d2.json` | sealed run 41ee063577 | degree/runs2/verdict_d2.json | no |
| `results/degree/runs2_a1/cnt_ising_k5_one.json` | run under amendment 944607f831 | degree/runs2_a1/cnt_ising_k5_one.json | no |
| `results/degree/runs2_a1/cnt_rllbsc_1-5_k2_inv.json` | run under amendment 944607f831 | degree/runs2_a1/cnt_rllbsc_1-5_k2_inv.json | no |
| `results/degree/runs2_a1/cnt_rllbsc_1-5_k2_null_inv.json` | run under amendment 944607f831 | degree/runs2_a1/cnt_rllbsc_1-5_k2_null_inv.json | no |
| `results/degree/runs2_a1/cnt_rllbsc_1-5_k2_null_one.json` | run under amendment 944607f831 | degree/runs2_a1/cnt_rllbsc_1-5_k2_null_one.json | no |
| `results/degree/runs2_a1/cnt_rllbsc_1-5_k2_one.json` | run under amendment 944607f831 | degree/runs2_a1/cnt_rllbsc_1-5_k2_one.json | no |
| `results/degree/runs2_a1/replay_rllbsc_1-5_k2.json` | run under amendment 944607f831 | degree/runs2_a1/replay_rllbsc_1-5_k2.json | yes |
| `results/degree/runs2_a1/rllbsc_1-5_k2.json` | run under amendment 944607f831 | degree/runs2_a1/rllbsc_1-5_k2.json | no |
| `results/degree/runs2_a1/struct_ising_k5.json` | run under amendment 944607f831 | degree/runs2_a1/struct_ising_k5.json | no |
| `results/degree/runs2_a1/struct_rllbsc_1-5_k2.json` | run under amendment 944607f831 | degree/runs2_a1/struct_rllbsc_1-5_k2.json | no |
| `results/degree/runs2_a1/tight_ising_k5.json` | run under amendment 944607f831 | degree/runs2_a1/tight_ising_k5.json | no |
| `results/degree/runs2_a1/tight_rllbsc_1-5_k2.json` | run under amendment 944607f831 | degree/runs2_a1/tight_rllbsc_1-5_k2.json | no |
| `results/degree/runs2_a1/tight_trapdoor_k4.json` | run under amendment 944607f831 | degree/runs2_a1/tight_trapdoor_k4.json | no |
| `results/degree/runs2_a1/verdict_d2_a1.json` | run under amendment 944607f831 | degree/runs2_a1/verdict_d2_a1.json | no |
| `results/degree/toy/toy1.json` | toy systems with hand counts | degree/toy/toy1.json | no |
| `results/degree/toy/toy1_count.json` | toy systems with hand counts | degree/toy/toy1_count.json | no |
| `results/degree/toy/toy1_mcount.json` | toy systems with hand counts | degree/toy/toy1_mcount.json | no |
| `results/degree/toy/toy1_r2.json` | toy systems with hand counts | degree/toy/toy1_r2.json | no |
| `results/degree/toy/toy1_uni.json` | toy systems with hand counts | degree/toy/toy1_uni.json | no |
| `results/degree/toy/toy2.json` | toy systems with hand counts | degree/toy/toy2.json | no |
| `results/degree/toy/toy2_count.json` | toy systems with hand counts | degree/toy/toy2_count.json | no |
| `results/degree/toy/toy2_mcount.json` | toy systems with hand counts | degree/toy/toy2_mcount.json | no |
| `results/degree/toy/toy2_uni.json` | toy systems with hand counts | degree/toy/toy2_uni.json | no |
| `results/degree/toy/toy3.json` | toy systems with hand counts | degree/toy/toy3.json | no |
| `results/degree/toy/toy3_count.json` | toy systems with hand counts | degree/toy/toy3_count.json | no |
| `results/degree/toy/toy3_mcount.json` | toy systems with hand counts | degree/toy/toy3_mcount.json | no |
| `results/degree/toy/toy3_r2.json` | toy systems with hand counts | degree/toy/toy3_r2.json | no |
| `results/degree/toy/toy4.json` | toy systems with hand counts | degree/toy/toy4.json | no |
| `results/degree/toy/toy5.json` | toy systems with hand counts | degree/toy/toy5.json | no |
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
| `results/referee-posthoc/dec_3-13_k1.json` | builder result of the referee seat's run (POST HOC, unsealed) | seats/referee-6/dec_3-13_k1.json | no |
| `results/referee-posthoc/dec_5-9_k1.json` | builder result of the referee seat's run (POST HOC, unsealed) | seats/referee-6/dec_5-9_k1.json | no |
| `results/referee-posthoc/replay_dec_3-13_k1.json` | checker output, referee seat (POST HOC) | seats/referee-6/replay_dec_3-13_k1.json | yes |
| `results/referee-posthoc/replay_dec_5-9_k1.json` | checker output, referee seat (POST HOC) | seats/referee-6/replay_dec_5-9_k1.json | yes |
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
| `tools/check_tight_brackets.py` | version 1.1.1: integer re-check of certificates/tight_brackets.json | new (version 1.1.1) | new |
| `tools/fill_table.py` | writes the results table and the window from the result files | new | new |
| `tools/make_manifest.py` | release kit (unchanged) | lab release kit | no |
| `tools/make_pdf.py` | typesets the paper as paper.pdf (Markdown, KaTeX, print to PDF) | new | new |
| `tools/make_tight_brackets.py` | version 1.1.1: builds certificates/tight_brackets.json from the certificates | new (version 1.1.1) | new |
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
| `transcripts/cleanroom/9_degree_v1.1.log` | fresh-copy run of the version 1.1 commands | new | new |
| `transcripts/cleanroom/README.md` | fresh-copy run of the documented commands | new (release check) | new |
| `transcripts/degree/runs/fresh.log` | sealed run 8fa58e0cf4 | degree/runs/fresh.log | no |
| `transcripts/degree/runs/main.log` | sealed run 8fa58e0cf4 | degree/runs/main.log | no |
| `transcripts/degree/runs/verdict_d.out` | sealed run 8fa58e0cf4 | degree/runs/verdict_d.out | no |
| `transcripts/degree/runs2/certify_A.log` | sealed run 41ee063577 | degree/runs2/certify_A.log | no |
| `transcripts/degree/runs2/certify_a1.log` | sealed run 41ee063577 | degree/runs2/certify_a1.log | yes |
| `transcripts/degree/runs2/count.log` | sealed run 41ee063577 | degree/runs2/count.log | no |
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
| `transcripts/lean-decimals/PrintedDecimals.log` | version 1.1.1: Lean check of PrintedDecimals.lean (PASS, 57 theorems) | new (version 1.1.1) | new |
| `transcripts/lean-decimals/PrintedDecimalsTeeth.log` | version 1.1.1: Lean run of the teeth file (32 errors, as required) | new (version 1.1.1) | new |
| `transcripts/posthoc/posthoc_batch.log` | POST HOC batch log | exact/posthoc_batch.log | no |
| `transcripts/x3/runs_controls.log` | sealed run 3b1161c2a9, controls | exact/x3/runs_controls.log | yes |
| `transcripts/x3/runs_main.log` | sealed run 3b1161c2a9, main | exact/x3/runs_main.log | yes |
