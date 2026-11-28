# RETRACT-X-1: narrow corrections to lane X wording (REFEREE-X-1 fixes 6.1 and 6.3), 2026-11-28

Written by the lane lead. Annotation file only: the files named below are left unchanged (LOG.md is append-only;
RESULT-X.md and REPORT-LANE-X.md stay as written, this file is the banner). Format: doctrine #74 (sentence withdrawn,
what the evidence shows, what still stands).

## 1. LOG.md line 43 (fix 6.1)

Withdrawn (quoted): "CHAN-X2 7b2ee0a667 settled FAILED: trapdoor order-3 field degree > 64 (no certificate)".

What the evidence shows:
- The trapdoor order-3 field has degree 44, not > 64. Shown POST HOC (exact/posthoc/trapdoor_k3.json) and now under
  seal: BAR-X3 3b1161c2a9 item R1, exact/x3/runs/trapdoor_k3.json (EXACT, deg K 44) with a replayed certificate
  (exact/x3/runs/replay_trapdoor_k3.json, REPLAY PASS). The BAR-X2 run printed chain [44, 44, 44]: a degree-44
  candidate was found three times; only the power-basis recognition of the other entries failed at 2900 digits.
- The same mis-reading sits in the "beyond reach" definition (RESULT-X.md:49: "no integer polynomial of degree <= 64
  with about 2900 digits for the first table entry: evidence that the degree exceeds 64"). For RLL-BEC(1/2) order 3 it
  is false: both earlier runs (exact/results/ and exact/posthoc/rllbec_1-2_k3.json) record primitive_chain_degrees [59],
  i.e. a degree-59 polynomial WAS found for the first entry; the failure came later (the degree-59 field did not hold
  every entry, and the next candidate had no relation of degree <= 64). That is not evidence of degree > 64.
  BAR-X3 item R4 outcome (sealed, 3b1161c2a9): RLL-BEC(1/2) order 3 is EXACT with field degree 59 (the same degree-59
  candidate; at 6000 digits the dual-basis recognition placed all 60 table entries in it), a^16 in K, minimal
  polynomial of a of degree 944, certificate replayed (exact/x3/runs/rllbec_1-2_k3.json, replay_rllbec_1-2_k3.json).
  So for this cell the "> 64" reading was false in fact, not only unsupported.
- Only cells whose chain is empty ([]) carry the "first entry has no relation of degree <= 64 at 2900 digits" reading:
  DEC(1/2)-3, Ising(1/4)-2, RLL-BSC(1/4)-3, RLL-BSC(1/5)-2. Even there it is evidence (a recognition limit), not a proof.

What still stands: BAR-X2 7b2ee0a667 is FAILED as sealed (P1: no certificate at degree cap 64 with power-basis
recognition). The verdict is unchanged; only its explanation "field degree > 64" is withdrawn. The correct reading is
"no certificate with power-basis recognition at cap 64 and 2900 digits". LOG.md line 41's "7 cells beyond reach 64"
stands as a count of INCONCLUSIVE cells, not as a statement about their degrees.

## 2. Two unlabelled POST HOC summary sentences (fix 6.3)

(a) REPORT-LANE-X.md:99, "a is a table entry and Q(a) = K in all seven such cells".
Label: the seven cells are Ising 1-4 and trapdoor 1-3; trapdoor 3 was POST HOC when written (unsealed). Correct
reading at the time: six sealed cells + one POST HOC cell. As of BAR-X3 3b1161c2a9 R1, trapdoor 3 is certified under
seal (a in Q(T) = true, a = T(0|000)); the observation remains an OBSERVATION, not a theorem (PROOF-X Prop C).

(b) RESULT-X.md:12, "One order higher they become dense polynomials of degree 25-48".
Label: degree 25 (Ising order 3) was sealed; 44 (trapdoor order 3) and 48 (RLL-BSC(1/4) order 2 field) were POST HOC
when written. As of BAR-X3 3b1161c2a9 (R1, R3) both are certified under seal with replayable certificates; the range
25-48 then rests on sealed cells (BAR-X3 settled FAILED overall on item L1x only; R1, R3 held as items).

## What this retraction does not touch
Theorem A, Proposition B, the certified table values, the null results, the Lean brackets (de6e852c58).
