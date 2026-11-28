# code/

Moki & Julio (AI-assisted) · version 1.0

## In plain words

Two kinds of program live here. **Builders** search for the best prediction table and write a certificate; they use floating point, Newton iterations and lattice reduction, and they can be wrong without harm. **Checkers** read a certificate and decide, in exact arithmetic, whether it proves the ceiling. Only the checkers certify anything, and the main checker (`replay_x3.py`) shares no code with the builder: it rebuilds each channel from its own definitions.

Requirements: Python 3.11, python-flint (exact rationals, number fields, ball arithmetic), mpmath, numpy. The builder `xexact3.py` also needs sympy and cvxpy; the Ising ceiling builder needs scipy and cvxpy; the figures need matplotlib. Run every command below from this folder (`code/`). Times are from our machine.

## 1. Re-check an exact ceiling (seconds)

```
python replay_x3.py ../certificates/ising_k2_cert.json
```

Prints one line per check (`ok   F1_root_isolated`, `ok   T2_rows_sum_to_1`, ...), the replayed value `U_replay: [0.5777005212858650697692... +/- ...]` and, last, `REPLAY PASS ising_k2_cert.json`. Exit code 0 on PASS, 1 on FAIL, 2 if the file could not be read.

Certificates ending in `.gz` must be unpacked first:

```
gunzip -k ../certificates/trapdoor_k3_cert.json.gz
python replay_x3.py ../certificates/trapdoor_k3_cert.json
```

All certificates, with the last line each must print:

| certificate | cell | last line |
|---|---|---|
| `certificates/ising_k1_cert.json`, `ising_k2_cert.json` | Ising orders 1, 2 | `REPLAY PASS` |
| `certificates/trapdoor_k2_cert.json`, `trapdoor_k3_cert.json.gz` | trapdoor orders 2, 3 | `REPLAY PASS` |
| `certificates/dec_1-2_k2_cert.json.gz` | dicode erasure eps = 1/2, order 2 | `REPLAY PASS` |
| `certificates/dec_3-7_k1_cert.json`, `dec_1-10_k1_cert.json`, `dec_5-8_k1_cert.json`, `dec_2-9_k1_cert.json` | dicode erasure order 1 at four eps | `REPLAY PASS` |
| `certificates/rllbec_1-2_k3_cert.json.gz` | no-two-ones erasure eps = 1/2, order 3 (about 10 s) | `REPLAY PASS` |
| `certificates/rllbsc_1-4_k2_cert.json.gz` | no-two-ones flip p = 1/4, order 2 | `REPLAY PASS` |
| `certificates/release-built/*_cert.json` (nine files) | the cells rebuilt for this release | `REPLAY PASS` |
| `certificates/rll12bec_1-2_k1_cert.json` | counting-law cell | `REPLAY FAIL`, with `FAIL P4_masses_positive` as the only failed check |

The last row is expected: see "The counting law" in the top-level README. File names: `<channel>_<noise>_k<order>_cert.json`, where `1-2` means 1/2; channels `ising`, `trapdoor`, `dec` (dicode erasure), `rllbec` (no-two-ones erasure), `rllbsc` (no-two-ones flip), `rll12bec` (no two ones and no three zeros, erasure).

Note: with `--out FILE` the checker also writes a JSON summary, which records the full path of the certificate on your machine.

## 2. Check that the checker has teeth (seconds)

```
mkdir -p ../runs
cp ../certificates/trapdoor_k2_cert.json ../runs/
python tamper_x3.py ../runs/trapdoor_k2_cert.json ../runs/tamper_trapdoor_k2.json
```

Writes seven tampered copies next to the certificate (a table entry shifted, a mass shifted, a tied step dropped, a basis vector dropped, a false tie added, the root interval shifted, the field polynomial changed), runs the checker on each, and prints `honest: 0 REPLAY PASS ...`, seven lines `tamper <kind>: exit 1  REPLAY FAIL ...` and finally `TAMPER CONTROL PASS`.

## 3. Rebuild a certificate from nothing (seconds to minutes)

```
python xexact3.py ising 3 ../runs/ising_k3.json --dig 600,3000 --dmax 64
python replay_x3.py ../runs/ising_k3_cert.json
```

The builder prints its steps and ends with `status: EXACT | certificate: ising_k3_cert.json`; the checker then prints `REPLAY PASS`. Usage: `xexact3.py SPEC k OUT.json [--dig N[,N2]] [--dmax D] [--wall SECONDS]`, with SPEC one of `ising`, `isingp:P`, `trapdoor`, `dec:EPS`, `rllbec:EPS`, `rllbsc:P`, `rll12bec:EPS`, `rllforb:PAT1+PAT2:EPS` (rational parameters such as `1/2`). `--dig` is the number of digits of the untrusted Newton solve, `--dmax` the largest field degree the recognition tries.

The commands of the sealed run, for the larger cells (times from that run):

| cell | command arguments | time |
|---|---|---|
| trapdoor order 3 | `trapdoor 3 OUT --dig 3000 --dmax 64` | 14 s |
| dicode erasure 1/2, order 2 | `dec:1/2 2 OUT --dig 3000 --dmax 64` | 5 s |
| no-two-ones flip 1/4, order 2 | `rllbsc:1/4 2 OUT --dig 3000 --dmax 64` | 12 s |
| no-two-ones erasure 1/2, order 3 | `rllbec:1/2 3 OUT --dig 6000 --dmax 128 --wall 780` | 108 s |

A rebuilt certificate need not be byte-identical to the shipped one (it records the hash of the builder file); compare the value `U` and the field degree.

## 4. The closed-form predictions and the structure check (seconds)

```
python formula_x3.py ../runs/formula.json
python crosscheck_x3.py ../runs/crosscheck.json
```

`formula_x3.py` evaluates the dicode order-1 closed form and its wrong-exponent variant at eps = 3/7, 1/10, 5/8, 2/9, and prints the calibration (`'minus_quarter_log2_7': '0.0'` at eps = 1/2) and `counting law (1,2)-RLL BEC(1/2) k=1: N = 3, U_pred = (1/4) log2 3 = 0.39624062518...`. `crosscheck_x3.py` compares the checker's channel builder with the builder's models on 13 cells and ends with `CROSSCHECK PASS`.

## 5. The Ising ceiling (seconds) and floor (seconds to 12 minutes)

```
gunzip -k ../certificates/cert_ising_k13_D40.json.gz
python ising/verify_ising.py ../certificates/cert_ising_k13_D40.json
```

Prints `edges violating f_up + h(next) - h(prev) <= rho: 0 of 32768 -> PASS`, `CERTIFIED: C_Ising <= 0.544571151943` and `RESULT: PASS`.

```
python ising/cert_ising_lb.py ../floors/m10a.txt 16
```

Prints `CERTIFIED LOWER ENDPOINT: 0.54426840349315` (about 4 s, 2.1 GB): this is the sealed determinism control. The floor of the window is the same command with `24` in place of `16`: `CERTIFIED LOWER ENDPOINT: 0.54431132726796` (about 12 minutes, 6.2 GB).

`ising/cert_ising_ub.py` is the builder of the order-13 certificate (a convex solve with cvxpy and the Clarabel solver: 27 minutes, 8.2 GB at order 13). It is shipped as a record; its output is trusted only through `verify_ising.py`.

## 6. The referee's exact checks (seconds)

From the repository root:

```
python referees/code/ref_order2.py 1/2
python referees/code/ref_thm8.py
python referees/code/ref_tie.py
python referees/code/ref_tie_teeth.py
```

`ref_order2.py 1/2`: the Ising order-2 ceiling by enumerating all 19 simple cycles. `ref_thm8.py`: symbolic elimination from the published order-3 system; prints `MATCH a: lane degree-25 polynomial == mine (up to sign): True`. `ref_tie.py`: the order-3 optimum and the order-3 = order-4 tie over the number field; prints `rank A = 32, rank [A|b] = 32 (exact over K)` and `TIE PROVED (exact over K, given A-C): True` (it prints long exact numbers; about 2.3 GB). `ref_tie_teeth.py`: the same with one table entry perturbed; prints `rank [A|b] = 33` and `INCONSISTENT over K: no such law`. These need sympy; `ref_tie*.py` also import cvxpy.

## 7. Package checks

From the repository root:

```
python tools/check_pins.py
python tools/fill_table.py --check
python figures/make_figures.py
```

`check_pins.py` ends with `check_pins: ALL MATCH`. `fill_table.py --check` ends with `0 file(s) would change`: the tables in README.md and paper.md are exactly what the result files give. `make_figures.py` redraws the three figures.

## 8. The degree rule and the dicode degree theorem (added in version 1.1)

Irreducibility search (seconds; Python only). From `code/irr/`:

```
python lj_enum.py 1 1 -2 -1
python lj_enum.py 1 1 -1 -2
python lj_enum.py 1 1 2 -1
```

The first two print exactly two `LEAF` lines each, both `GENERIC: positions p_1.. = (1)m+(0)n, (0)m+(1)n` (the polynomial and its mirror image), and for the first `search nodes 460, branches cut 1198, leaves listed 2`. The third is a teeth control on a neighbouring shape: it must also list seven-term leaves at `m/n = 1/4`. `bash run_all.sh` regenerates every output file in that folder. `python irr_control.py 120 17` (about 75 s, needs python-flint) is the factorisation scan and brute-force control.

Dicode optimum, symbolic (needs sympy). From `code/degree/proof/`: `python dec_sym.py` ends with `SYMBOLIC CHECK PASS`.

The degree-80 certificate (about a minute). From `code/`:

```
gunzip -k ../certificates/rllbsc_1-5_k2_a1_cert.json.gz
python replay_x3.py ../certificates/rllbsc_1-5_k2_a1_cert.json
```

prints `field_degree: 80` and `REPLAY PASS`. The eight new dicode certificates (`certificates/dec_3-11_k1_cert.json` and so on; two in `certificates/referee-posthoc/`) replay the same way.

Tie systems and counts. `code/degree/sysbuild.py` builds the tie system of a cell from the channel model and a tied set; the systems of both sealed runs are shipped in `results/degree/runs/sys/` and `results/degree/runs2/`. For a one-unknown system the count is exact and needs only python-flint. From `code/degree/`:

```
mkdir -p ../../runs
python uni_d.py ../../results/degree/runs/sys/ising_k2_sym.json ../../runs/uni_ising_k2.json
python r2_d.py ../../results/degree/runs/sys/ising_k2_sym.json ../../runs/r2_ising_k2.json
```

`uni_d.py` prints `ising k=2: exact-Q count=7 orbits=[7]`. The counts modulo primes need external tools that we ran under Linux: `mcount_d.py` uses msolve 0.10.1, `count_d.py` and `posthoc/field_q.py` use Singular through the passagemath Python package. They are optional; their outputs for every cell are in `results/degree/`. `build_d.py`, `predict_d2.py`, `make_mock.py` and `tight_float.py` are the drivers of the sealed runs, shipped as records with our folder names replaced by placeholders (PATCHES.md).

The referee seat's independent checks of the irreducibility proof are in `referees/code/irr/`: `python ref_smt.py 1 1 -2 -1` (needs the z3-solver package) ends with `RESULT: ONLY f AND MIRROR`; `python ref_brute.py 30` is the brute force to degree 30.

The second referee seat's check, a different search with certified exact linear programs (Python only), is in `referees/code/irr2/`: `python r8_minfirst.py 1 1 -1 -2` (the second family, under a second) ends with `all certificates verified exactly`; `python r8_fast.py 1 1 -2 -1 lt` and `... gt` are the first family (a few minutes each; lab outputs `fast_P_lt.out`, `fast_P_gt.out`). `fast_teeth7_gt.out` is a partial run, a positive control only.

## Files

| file | role |
|---|---|
| `replay_x3.py` | CHECKER for exact ceilings: Proposition B with hypotheses H1 and H2, from the certificate file alone. Byte-identical to the sealed instrument |
| `xexact3.py` | BUILDER: float solve, Newton in ball arithmetic, recognition in a number field (dual basis first), exact certificate, certificate dump |
| `xmodel.py`, `xmodel3.py`, `channel_spec.py` | the channels as exact rational control problems (builder side) |
| `xfloat.py` | untrusted float solver that proposes the tied set and a start point |
| `tamper_x3.py`, `crosscheck_x3.py` | controls of the sealed run |
| `formula_x3.py` | closed-form predictions. Byte-identical to the sealed instrument |
| `ising/verify_ising.py` | CHECKER for the Ising ceiling |
| `ising/cert_ising_lb.py`, `ising/ising_rows.py`, `ising/cert_backward2.py`, `ising/trapcommon.py` | CHECKER for the Ising floor; the last two are the floor kernel of the certified-trapdoor-channel release, unchanged |
| `ising/cert_ising_ub.py` | Ising ceiling builder (record) |

Six of these files differ from the sealed instruments in one to four lines that named folders on our machine (PATCHES.md lists every such line with the hash of the original). `xmodel.py`'s own self-test needs two files of our earlier releases and is not part of any command above.
