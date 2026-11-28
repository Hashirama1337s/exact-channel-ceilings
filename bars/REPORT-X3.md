> Saved by the lead from the hand-back (seat 09578808, 2026-11-28). The text below is the seat's report verbatim.

# BAR-X3 lane report (seal 3b1161c2a9): settled FAILED, and only item L1x failed

## Verdict
BAR-X3 is settled **FAILED** as sealed. The cause is one item, L1x. Every other item held, including the new cell R4 and the new-content items N1 and L1.

L1x failed because of a mistake I made in the bar. I sealed a requirement that every primal mass be strictly positive. Proposition B only needs mu >= 0 with every context at positive mass (H2). At the counting-law optimum the input is periodic with period 3 (001001...), so the 3-block 101 has mass exactly 0. My own sealed analytic note implied this, and I did not catch it. The slip is recorded on the ledger.

POST HOC, not scored: on that certificate every other replay check passes, H2 included. Only P4 ("masses positive") fails.

## Seal, files and instrument hashes
- BAR: <LAB>/exact/x3/BAR-X3.md, sha256 bb1f1c65637fcacc11af304a503a6231318a22122af932005832ef67bfc675db
- Verdict script: <LAB>/exact/x3/verdict_x3.py, sha256 e0daafbcf198c46861519421bccace8e86dc1da2ed3618550d5ede2240ab7a1f
- launch-check exited 0. GO passed with 13 controls files. Verdict output: runs/verdict_x3.json, sha256 3aa3f663...
- The 9 pinned instruments:

| file | sha256 (first 16) |
|---|---|
| xexact3.py | 318a61eb05c88cf8 |
| xmodel3.py | 181243de55191e4c |
| replay_x3.py | 1cd43a6527f07ab6 |
| tamper_x3.py | 857f432af9198bda |
| crosscheck_x3.py | 6f8c1e8d046989a7 |
| formula_x3.py | 40435adb94e63e82 |
| run_x3.sh | 49916d3c72a55366 |
| exact/xmodel.py | e7c43998ca45ce9d |
| exact/explore/xfloat.py | 7d1192a24195b479 |

## What was built
- **xexact3.py** is xexact2 with these additions:
  - Dual-basis recognition is built in (dual first, power basis as fallback).
  - Recognition runs an incremental LLL against a cached reduced field basis. A generic probe measured 0.4 s against 11 s per entry. This is why trapdoor-3 took 14 s, against 75 s POST HOC.
  - After a failed candidate field, the search only tries multiples of that field's degree.
  - It has a wall clock.
  - It dumps the full certificate to `<cell>_cert.json`: f, the theta interval, T as coordinates, mu (free masses rationalised), the tight set, the circulation basis, h hints and balls, and the strict-pair residual balls.
- **replay_x3.py** imports nothing from xexact*, xmodel* or xfloat. It rebuilds the channel graph from its own channel definitions and re-checks Proposition B with H1 and H2 added, in exact plus ball arithmetic, without using any field inverse. Checks: F1, T1-T3, P1-P5, I1-I4, D1, S1-S3.
- **tamper_x3.py** applies 7 tampers: a T entry, a mass, the tight set, the basis, fake-tight with a full new basis, the theta interval, and the field polynomial.
- **crosscheck_x3.py** compares the replay's builder with xmodel3 pair by pair on 13 cells; they are equal on all 13.

One development finding: a fake-tight tamper that closes no new circulation leaves a valid certificate, and the replay correctly passes it. I rebuilt that tamper so it adds a new circulation, and I4 now refuses it.

## Per-item verdicts
- **C0-C6: all PASS.**
  - C0-C2: the Ising-1 toy, Ising-2 and trapdoor-2 are EXACT, replay PASS, and |dU| < 1e-50.
  - C3: both control certificates replay PASS honestly, and all 7 tampered copies of each are refused.
  - C4: the builder crosscheck matches on all 13 cells.
  - C5: the instrument nulls fire (tamper-T gives NOT CERTIFIED, fake-tight gives identities False), and power-first is EXACT.
  - C6: the formula toy gives (1/4)log2 7 at eps = 1/2, and matches the referee's eps = 1/3 value to 1e-38.
- **R1-R3: PASS.** Their values were already seen POST HOC. What is new is a sealed certificate that replays from its JSON alone.

| item | cell | deg K | replay | U agrees with POST HOC to | time |
|---|---|---|---|---|---|
| R1 | trapdoor-3 | 44 | PASS | < 1e-50 | 14 s |
| R2 | DEC(1/2)-2 | 28 | PASS | < 1e-50 | 5 s |
| R3 | RLL-BSC(1/4)-2 | 48 | PASS | < 1e-50 | 12 s |

- **R4: PASS (new exact cell).** RLL-BEC(1/2) order 3 is EXACT with field degree **59**. a^16 is in K, the minimal polynomial of a has degree 944, replay PASS, 108 s at 6000 digits. U = 0.393221956278777086432921834458666784615... In the bar I said I expected degree 118; the sealed rule accepted 59 or 118, and the true answer is 59.
- **N1, N1null: PASS (new content).** At eps = 3/7, 1/10, 5/8 and 2/9, the DEC solve is an EXACT certificate with replay PASS. It equals the referee's closed form to at most 3e-54; that limit comes from how many digits of the prediction were printed. The wrong-exponent null misses by 0.056 to 0.56.
  - The degree-127 sweep found that DEC(1/10) order 1 had already been certified by the ATLAS engine (I did not open that file). So I added eps = 2/9 as a value that is genuinely fresh.
  - Field degrees came out 8, 9, 5, 14. Each equals the degree of the r-equation once its exponent is cleared (the r-equation is (1+2r)^(2eps-1) = r(1+r)^(2eps-1)). I noticed this after the run; it is UNTESTED and was not sealed.
- **L1, L1null: PASS. L1x: FAIL** (the bar error described above).

## Counting law result
For (1,2)-RLL, the admissible 2-blocks are 00, 01 and 10, so N = 3 (000 is a 3-block and removes no 2-block). The prediction was U_1 = (1/4) log2 3 = 0.39624062518028904536...

The Newton value matches to 1.6e-61, and the minimal polynomial of a is 3a^4 - 1. The null (N = 4, value 1/2) misses as required.

This test can only confirm the law: the period-3 input satisfies (1,2), so the cell equals the (1,inf) value, and the bar said so before running.

## Certificates (<LAB>/exact/x3/runs/, sha256 first 16)

| cell | cert sha256 | replay file sha256 |
|---|---|---|
| trapdoor_k3_cert.json | 9418b4adbf6ecd87 | replay_trapdoor_k3.json 02423a25... |
| dec_1-2_k2_cert.json | 01caec8aa5d7b6ce | replay_dec_1-2_k2.json 6ab5e35a... |
| rllbsc_1-4_k2_cert.json | a97e5452c278d299 | replay_rllbsc_1-4_k2.json 8b668ddd... |
| rllbec_1-2_k3_cert.json | 618e6080f63b4ab4 | replay_rllbec_1-2_k3.json ae0c219c... |
| dec_3-7_k1_cert.json | bd92a9683842055a | — |
| dec_1-10_k1_cert.json | f720a8aabd28662d | — |
| dec_5-8_k1_cert.json | 237f139a8d6f4739 | — |
| dec_2-9_k1_cert.json | 2f611ba993448 | — |
| rll12bec_1-2_k1_cert.json | 43f6a0f668ebfe58 | replay FAIL, P4 only |
| ising_k2_cert.json (control) | f77d5dc0b5d210cf | — |
| trapdoor_k2_cert.json (control) | cb1ebc012e9e2248 | — |

Full hashes are in each result JSON under `certificate_sha256`. Logs: x3/runs_controls.log and x3/runs_main.log.

For your independent replay: `python <MEMCAP> 8 python <LAB>/exact/x3/replay_x3.py <cert>`

## Retraction
<LAB>/exact/RETRACT-X-1.md (sha256 8850541d...) is a new annotation file; no sealed or hashed file was edited.
- It withdraws the LOG.md line 43 statement "trapdoor order-3 field degree > 64". The true degree is 44, now under seal as R1. BAR-X2's FAILED verdict stands; only that explanation is withdrawn.
- It shows the "beyond reach" definition in RESULT-X.md:49 was false for RLL-BEC(1/2)-3. The earlier runs had chain [59], and R4 now certifies degree 59.
- It labels the two POST HOC summary sentences: REPORT-LANE-X.md:99 "all seven such cells" and RESULT-X.md:12 "degree 25-48".

## Housekeeping
- Logged to <LAB>/LOG.md (the seal and the settlement).
- No publishing, and I make no claim that any of this is new or first.
- Every Python run went under memcap. The longest single run was 108 s.

## Next steps
1. Seal a follow-up bar with a check that needs only mu >= 0 plus H2, to re-score the counting-law certificate under seal.
2. Gate the DEC(eps) order-1 closed form against prior art.
3. Run a where-else pass on R4 and N1.