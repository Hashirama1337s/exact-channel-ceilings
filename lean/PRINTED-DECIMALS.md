# Printed decimals, proved (version 1.1.1, GitHub only)

Every exact ceiling in the README is printed to 12 decimals and rounded up. So a printed value P is right exactly when
$`P - 10^{-12} < U_k \le P`$. This folder now proves that inequality for every printed digit, in Lean's kernel.

## What changed in 1.1.1

**The audit.** The certificates already held enough digits: each one stores $`U_k`$ and $`a = 2^{-U_k}`$ as balls of radius below $`10^{-60}`$, and its isolating interval for the field generator replays to the same precision (`code/replay_x3.py`). The short root brackets in the older Lean files did not. Those brackets have 10 decimals, which pins $`U_k`$ to only 9 digits:

| cell | printed $`U_k`$ | certificate (stored balls, field interval) | older Lean bracket | new bracket for a |
|---|---|---|---|---|
| ising_k1 | 0.584962500722 | SUPPORTED | - | (0.66666666666666666, 0.66666666666666667) |
| ising_k2 | 0.577700521286 | SUPPORTED | `IcfA2.lean`: TOO LOOSE (9 digits) | (0.67003087368138720, 0.67003087368138721) |
| ising_k3 | 0.547993471941 | SUPPORTED | - | (0.68397074684775839, 0.68397074684775840) |
| ising_k4 | 0.547993471941 | SUPPORTED | - | (0.68397074684775839, 0.68397074684775840) |
| trapdoor_k1 | 0.584962500722 | SUPPORTED | - | (0.66666666666666666, 0.66666666666666667) |
| trapdoor_k2 | 0.583041217354 | SUPPORTED | `ChanX.lean`: TOO LOOSE (9 digits) | (0.66755507953215488, 0.66755507953215489) |
| trapdoor_k3 | 0.578638550260 | SUPPORTED | - | (0.66959536647179901, 0.66959536647179902) |
| dec_1-2_k1 | 0.701838730515 | SUPPORTED | `ChanX.lean`: TOO LOOSE (9 digits) | (0.61478815295126436, 0.61478815295126437) |
| dec_1-2_k2 | 0.680922005407 | SUPPORTED | - | (0.62376650694379373, 0.62376650694379374) |
| dec_3-7_k1 | 0.789889390452 | SUPPORTED | - | (0.57838843454026603, 0.57838843454026604) |
| dec_1-10_k1 | 1.165526175681 | SUPPORTED | - | (0.44580163853569543, 0.44580163853569544) |
| dec_5-8_k1 | 0.541310668015 | SUPPORTED | - | (0.68714636267745277, 0.68714636267745278) |
| dec_2-9_k1 | 1.030986665909 | SUPPORTED | - | (0.48937534822350687, 0.48937534822350688) |
| rllbec_1-2_k1 | 0.396240625181 | SUPPORTED | `ChanX.lean`: TOO LOOSE (9 digits) | (0.75983568565159254, 0.75983568565159255) |
| rllbec_1-2_k2 | 0.393451906400 | SUPPORTED | - | (0.76130586284190367, 0.76130586284190368) |
| rllbec_1-2_k3 | 0.393221956279 | SUPPORTED | - | (0.76142721650468497, 0.76142721650468498) |
| rllbec_1-4_k1 | 0.553178934958 | SUPPORTED | - | (0.68151677105919863, 0.68151677105919864) |
| rllbsc_1-4_k1 | 0.162774056821 | SUPPORTED | `ChanX.lean`: TOO LOOSE (9 digits) | (0.89330574368817043, 0.89330574368817044) |
| rllbsc_1-4_k2 | 0.161436219987 | SUPPORTED | - | (0.89413450623504395, 0.89413450623504396) |
| rllbsc_1-5_k1 | 0.230625385200 | SUPPORTED | - | (0.85226536829170223, 0.85226536829170224) |
| rllbsc_1-5_k2_a1 | 0.228285681381 | SUPPORTED | - | (0.85364865879184351, 0.85364865879184352) |
| dec_3-11_k1 | 0.973677752485 | SUPPORTED | - | (0.50920632602967341, 0.50920632602967342) |
| dec_4-9_k1 | 0.770540818595 | SUPPORTED | - | (0.58619768732268163, 0.58619768732268164) |
| dec_7-12_k1 | 0.595776655196 | SUPPORTED | - | (0.66168814851136533, 0.66168814851136534) |
| dec_2-5_k1 | 0.824412196822 | SUPPORTED | - | (0.56471223856936711, 0.56471223856936712) |
| dec_2-7_k1 | 0.958770437180 | SUPPORTED | - | (0.51449521433494460, 0.51449521433494461) |
| dec_5-6_k1 | 0.252934476713 | SUPPORTED | - | (0.83918774986744230, 0.83918774986744231) |
| dec_3-13_k1 | 1.021361321344 | SUPPORTED | - | (0.49265126906389254, 0.49265126906389255) |
| dec_5-9_k1 | 0.631546292476 | SUPPORTED | - | (0.64548420911546028, 0.64548420911546029) |

Six other decimals printed in README.md and paper.md also follow from these brackets and are proved: 0.547993471940176... (Ising order 3), 0.2282856813809... (no-two-ones flip p = 1/5, order 2), $`a_2`$ = 0.67003087..., $`a_3`$ = 0.68397074... and ≈ 0.68397, and 0.70184 (dicode erasure, eps = 1/2). No printed number changed.

Not covered: the Ising window, the sealed band and the order-5 ceiling come from checker logs, not from an exact form, and the Sharov-Roth values are evaluations of another paper's functional. The NOT CERTIFIED row prints the closed form $`\tfrac14\log_2 3`$; that closed form is proved, the row stays NOT CERTIFIED.

**The new brackets.** `certificates/tight_brackets.json` holds, for each of the 29 cells, a bracket of width $`10^{-17}`$ for a, and the integer polynomial R it is checked against. R is the minimal polynomial of $`y = a^M`$, the number-field element whose logarithm the certificate replay turns into $`U_k = -\log_2(y)/M`$. `tools/make_tight_brackets.py` built them: it runs the certificate replay, takes y from it, checks $`R(y) = 0`$ exactly in the number field, encloses a from the certificate's isolating interval, and checks that exactly one root of R meets $`[a_{lo}^M, a_{hi}^M]`$. A separate checker re-checks the brackets with integers only:

```
python tools/check_tight_brackets.py
```

It prints `ALL PASS`. It checks five things for each bracket: R changes sign between $`a_{lo}^M`$ and $`a_{hi}^M`$ (exact integers); the certificate's stored balls lie inside the bracket and inside $`(P - 10^{-12}, P)`$; P matches the README table; and the Lean file states the same numbers. If python-flint is installed, it also checks that R has exactly one root there. It takes a few seconds. Moving one bracket off its root makes it print FAIL.

## What the Lean file proves

[PrintedDecimals.lean](PrintedDecimals.lean), 57 theorems, all kernel-checked, standard axioms only (`propext`, `Classical.choice`, `Quot.sound`; no `sorry`, no `native_decide`):

- `<cell>_printed`, for all 29 exact ceilings: for every real a with $`a_{lo} < a < a_{hi}`$, $`P - 10^{-12} < -\log_2 a < P`$.
- `log2_three_halves_printed`, `quarter_log2_seven_printed`, `quarter_log2_three_printed`: the closed forms $`\log_2(3/2)`$, $`\tfrac14\log_2 7`$, $`\tfrac14\log_2 3`$ against their printed decimals.
- `<cell>_root_printed`, for the seven cells whose printed polynomial in a is short and increasing on [0, 1] (Ising 1 and 2, trapdoor 1 and 2, dicode eps = 1/2, no-two-ones erasure eps = 1/2 and 1/4): every root a in [0, 1] of the printed polynomial lies in the bracket, so it has the printed decimal.
- `*_paper_*`, `*_readme_*`: the six further decimals above.

**What Lean does not check.** For the other 22 cells, Lean proves "bracket gives the printed decimal"; that the certificate's a lies in the bracket is checked outside Lean, by the integer checker above and the certificate replay. Lean does not check that $`U_k = -\log_2 a`$ either; that is Proposition B, checked by `code/replay_x3.py`.

Teeth: [PrintedDecimalsTeeth.lean](PrintedDecimalsTeeth.lean) has 32 false statements: the older 10-digit bracket claiming a 10th digit, a decimal rounded down instead of up, a wrong 13th digit, and for every cell the printed value lowered by one unit in the last place. All 32 fail ("decide proved that the proposition ... is false"). The transcripts are in `transcripts/lean-decimals/`.

## How to replay

The logarithm bounds use the `interval` tactic from anthropics/formal-math (Apache-2.0). We reference it and do not copy it; nothing from that repository is shipped here. It needs its own Lean project:

```
git clone https://github.com/anthropics/formal-math
cd formal-math
git checkout 487d55985d80f85f6b749248c513ec43eae38336
cd lattices                              # Lean toolchain v4.34.1, Mathlib d13f23b723b8
lake exe cache get                       # prebuilt Mathlib files
lake build QL.Num.Interval.Tactic        # the tactic and what it needs (a few minutes, about 8 GB of memory)
lake env lean <this repository>/lean/PrintedDecimals.lean
lake env lean <this repository>/lean/PrintedDecimalsTeeth.lean
```

The first file must finish with no errors. Its last 57 lines print the axioms of each theorem, and each must be `[propext, Classical.choice, Quot.sound]`. The proofs take a few seconds; loading Mathlib takes most of the 15 seconds. The teeth file must report 32 errors, one per theorem. Our own run is lab Lean check 1c4d54aeeb (57 theorems, PASS, 15 s).

Credit: the `interval` tactic from anthropics/formal-math (Apache-2.0).
