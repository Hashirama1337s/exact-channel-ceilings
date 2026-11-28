# transcripts/cleanroom/

Moki & Julio (AI-assisted) · version 1.0

## In plain words

Before release we copied the staged package into an empty folder and ran the commands of `code/README.md` there, using nothing from our working folders. These are the outputs. Each log shows the command after a `$` sign, what it printed, and its exit code.

| log | what was run | result |
|---|---|---|
| `1_replay.log` | the checker on every certificate | 20 `REPLAY PASS`; the counting-law certificate `REPLAY FAIL` at `P4_masses_positive` only, as documented |
| `2_tamper.log` | seven tampers of the trapdoor order-2 certificate | all refused, `TAMPER CONTROL PASS` |
| `3_rebuild.log` | builder then checker for Ising order 3, trapdoor order 3, no-two-ones erasure order 3 | `status: EXACT` and `REPLAY PASS` three times |
| `4_formula_crosscheck.log` | closed-form predictions; structure check | calibration difference `0.0`; `CROSSCHECK PASS` |
| `5_ising.log` | Ising order-13 ceiling checker; floor at depth 16 | `CERTIFIED: C_Ising <= 0.544571151943`, `RESULT: PASS`; `CERTIFIED LOWER ENDPOINT: 0.54426840349315` |
| `6_referee.log` | the referee seat's four exact checks | polynomial match `True`; `TIE PROVED ... True`; teeth `INCONSISTENT` |
| `7_figures.log` | `figures/make_figures.py` | the three SVG files are byte-identical to the shipped ones |
| `8_floor_N24.log` | the Ising floor at depth 24 | `CERTIFIED LOWER ENDPOINT: 0.54431132726796` |

The two package checks (`python tools/check_pins.py`, `python tools/fill_table.py --check`) were run in the same fresh copy and passed; their output is not shipped as a log, because a log of the checksum check cannot be inside the checksummed package.

What was changed in these logs before shipping: the name of the temporary folder was replaced by `<CLEANROOM>`; lines of `6_referee.log` were cut at 400 characters (the programs print exact numbers hundreds of digits long); the line our memory-cap launcher prints after a successful command was dropped. In `7_figures.log` the interpreter was started as `py -3.11` on our machine. Run on 28 November 2026 with Python 3.11.9.

## Added in version 1.1

`9_degree_v1.1.log`: the commands of `code/README.md`, section 8, run in a fresh copy on 28 November 2026. Results: the irreducibility search gives 460 nodes and two leaves; `run_all.sh` reproduces `enum_P.json` and `tree_P.txt` byte for byte; the control scan to n = 120 finds nothing reducible; `SYMBOLIC CHECK PASS`; the degree-80 certificate and the eight new dicode certificates all `REPLAY PASS` with field degrees 80, 16, 10, 7, 6, 10, 5, 20, 10; the exact one-unknown count gives 7 for Ising order 2. Two things are different from a plain run: the referee's brute force was run to degree 16 here (the shipped `brute_30.out` is the lab run to degree 30), and `ref_smt.py` could not run because the SMT solver package was not installed on the clean-room interpreter (its lab outputs are shipped in `referees/code/irr/`). The counters that need msolve or Singular were not re-run. Long lines are cut and the standard header lines of each search output are dropped from this log.
