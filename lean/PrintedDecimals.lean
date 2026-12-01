/-
Printed decimals of the exact ceilings, proved in Lean's kernel (version 1.1.1, GitHub only).

For every exact ceiling U_k of the README results table, a = 2^(-U_k) lies in the rational bracket (a_lo, a_hi) of
certificates/tight_brackets.json (width 1e-17). Each theorem `<cell>_printed` proves, for EVERY real a in that bracket,
    P - 10^-12 < -log2 a < P,
where P is the printed 12-decimal value. The README rounds every ceiling up ("Every ceiling is rounded up"), so a printed
P is right exactly when P - 10^-12 < U_k <= P; we prove the strict form.

What is proved here, and what is not:
  * Here (kernel-checked): bracket -> printed decimal, for all 29 exact ceilings; the three closed forms log2(3/2),
    log2(7)/4, log2(3)/4; six further decimals printed in README.md / paper.md (`*_paper_*`, `*_readme_*`); and, for the
    seven cells whose polynomial in a is short and increasing on [0, 1], that EVERY root a in [0, 1] of the printed
    polynomial lies in the bracket (`*_root_printed`).
  * Not here: for the other 22 cells, that the certificate's a lies in the bracket. That is checked outside Lean with
    exact integer arithmetic (tools/check_tight_brackets.py: sign change of the cell's integer polynomial at the bracket
    ends) together with the certificate replay (code/replay_x3.py). Lean also does not check that U_k = -log2 a
    (Proposition B; that is the certificate replay), as in lean/IcfA2.lean.

Numerical bounds on logarithms use the `interval` tactic from anthropics/formal-math (Apache-2.0), referenced, not
copied. Replay: see lean/PRINTED-DECIMALS.md. Every theorem depends only on propext, Classical.choice, Quot.sound.
Generated from certificates/tight_brackets.json; the numbers are not typed by hand.
-/
import QL.Num.Interval.Tactic

open Real

namespace ECCDecimals

/-! ## Two general facts -/

/-- -log2 is strictly decreasing on the positive reals. -/
theorem neg_logb_lt {x y : ℝ} (hx : 0 < x) (hxy : x < y) : -logb 2 y < -logb 2 x := by
  have := Real.logb_lt_logb (b := 2) (by norm_num) hx hxy
  linarith

/-- A bracket on a gives a bracket on -log2 a, from the two endpoint values. -/
theorem printed_of_bracket {lo hi Q P a : ℝ} (hlo0 : 0 < lo) (hlo : lo < a) (hhi : a < hi)
    (e1 : Q < -logb 2 hi) (e2 : -logb 2 lo < P) : Q < -logb 2 a ∧ -logb 2 a < P :=
  ⟨e1.trans (neg_logb_lt (hlo0.trans hlo) hhi), (neg_logb_lt hlo0 hlo).trans e2⟩

/-- The same bounds through the exponential, for decimals longer than 13 digits: the logarithm enclosure of
`interval` is too coarse there; the exponential series with the enclosure `QL.Interval.Ball.mem_ln2` of log 2 is not. -/
theorem lt_neg_logb_of_lt_exp {a Q : ℝ} (ha : 0 < a) (h : a < Real.exp (-(Q * Real.log 2))) : Q < -logb 2 a := by
  have h1 := Real.log_lt_log ha h
  rw [Real.log_exp] at h1
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h2 : Real.log a / Real.log 2 < -Q := by rw [div_lt_iff₀ hl]; linarith
  simp only [Real.logb]; linarith

theorem neg_logb_lt_of_exp_lt {a P : ℝ} (ha : 0 < a) (h : Real.exp (-(P * Real.log 2)) < a) : -logb 2 a < P := by
  have h1 := Real.log_lt_log (Real.exp_pos _) h
  rw [Real.log_exp] at h1
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h2 : -P < Real.log a / Real.log 2 := by rw [lt_div_iff₀ hl]; linarith
  simp only [Real.logb]; linarith

/-- A root of a strictly increasing function on [0,1] lies strictly between a point where it is negative and a point
where it is positive. -/
theorem root_between {f : ℝ → ℝ} (mono : ∀ x y : ℝ, 0 ≤ x → x < y → y ≤ 1 → f x < f y)
    {lo hi a : ℝ} (hlo0 : 0 ≤ lo) (hlohi : lo ≤ hi) (hhi1 : hi ≤ 1) (flo : f lo < 0) (fhi : 0 < f hi)
    (h0 : 0 ≤ a) (h1 : a ≤ 1) (hf : f a = 0) : lo < a ∧ a < hi := by
  constructor
  · by_contra h
    rcases (not_lt.mp h).lt_or_eq with h | h
    · have := mono a lo h0 h (by linarith); linarith
    · rw [h] at hf; linarith
  · by_contra h
    rcases (not_lt.mp h).lt_or_eq with h | h
    · have := mono hi a (by linarith) h h1; linarith
    · rw [← h] at hf; linarith

/-! ## The 29 exact ceilings: bracket -> printed decimal (README results table, in table order) -/

/-- Ising, p = 1/2, order 1: printed 0.584962500722; a = 2^(-U) in (0.66666666666666666, 0.66666666666666667); a is a root of an integer polynomial of degree 1. -/
theorem ising_k1_printed (a : ℝ) (hlo : (0.66666666666666666 : ℝ) < a) (hhi : a < 0.66666666666666667) :
    (0.584962500721 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.584962500722 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- Ising, p = 1/2, order 2: printed 0.577700521286; a = 2^(-U) in (0.67003087368138720, 0.67003087368138721); y = a^4 is a root of an integer polynomial of degree 7. -/
theorem ising_k2_printed (a : ℝ) (hlo : (0.67003087368138720 : ℝ) < a) (hhi : a < 0.67003087368138721) :
    (0.577700521285 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.577700521286 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- Ising, p = 1/2, order 3: printed 0.547993471941; a = 2^(-U) in (0.68397074684775839, 0.68397074684775840); y = a^8 is a root of an integer polynomial of degree 25. -/
theorem ising_k3_printed (a : ℝ) (hlo : (0.68397074684775839 : ℝ) < a) (hhi : a < 0.68397074684775840) :
    (0.547993471940 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.547993471941 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- Ising, p = 1/2, order 4: printed 0.547993471941; a = 2^(-U) in (0.68397074684775839, 0.68397074684775840); y = a^16 is a root of an integer polynomial of degree 25. -/
theorem ising_k4_printed (a : ℝ) (hlo : (0.68397074684775839 : ℝ) < a) (hhi : a < 0.68397074684775840) :
    (0.547993471940 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.547993471941 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- trapdoor, collapsed chain, order 1: printed 0.584962500722; a = 2^(-U) in (0.66666666666666666, 0.66666666666666667); a is a root of an integer polynomial of degree 1. -/
theorem trapdoor_k1_printed (a : ℝ) (hlo : (0.66666666666666666 : ℝ) < a) (hhi : a < 0.66666666666666667) :
    (0.584962500721 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.584962500722 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- trapdoor, collapsed chain, order 2: printed 0.583041217354; a = 2^(-U) in (0.66755507953215488, 0.66755507953215489); y = a^4 is a root of an integer polynomial of degree 13. -/
theorem trapdoor_k2_printed (a : ℝ) (hlo : (0.66755507953215488 : ℝ) < a) (hhi : a < 0.66755507953215489) :
    (0.583041217353 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.583041217354 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- trapdoor, collapsed chain, order 3: printed 0.578638550260; a = 2^(-U) in (0.66959536647179901, 0.66959536647179902); y = a^8 is a root of an integer polynomial of degree 44. -/
theorem trapdoor_k3_printed (a : ℝ) (hlo : (0.66959536647179901 : ℝ) < a) (hhi : a < 0.66959536647179902) :
    (0.578638550259 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.578638550260 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 1/2, order 1: printed 0.701838730515; a = 2^(-U) in (0.61478815295126436, 0.61478815295126437); y = a^4 is a root of an integer polynomial of degree 1. -/
theorem dec_1_2_k1_printed (a : ℝ) (hlo : (0.61478815295126436 : ℝ) < a) (hhi : a < 0.61478815295126437) :
    (0.701838730514 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.701838730515 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 1/2, order 2: printed 0.680922005407; a = 2^(-U) in (0.62376650694379373, 0.62376650694379374); y = a^8 is a root of an integer polynomial of degree 28. -/
theorem dec_1_2_k2_printed (a : ℝ) (hlo : (0.62376650694379373 : ℝ) < a) (hhi : a < 0.62376650694379374) :
    (0.680922005406 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.680922005407 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 3/7, order 1: printed 0.789889390452; a = 2^(-U) in (0.57838843454026603, 0.57838843454026604); y = a^49 is a root of an integer polynomial of degree 8. -/
theorem dec_3_7_k1_printed (a : ℝ) (hlo : (0.57838843454026603 : ℝ) < a) (hhi : a < 0.57838843454026604) :
    (0.789889390451 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.789889390452 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 1/10, order 1: printed 1.165526175681; a = 2^(-U) in (0.44580163853569543, 0.44580163853569544); y = a^100 is a root of an integer polynomial of degree 9. -/
theorem dec_1_10_k1_printed (a : ℝ) (hlo : (0.44580163853569543 : ℝ) < a) (hhi : a < 0.44580163853569544) :
    (1.165526175680 : ℝ) < -logb 2 a ∧ -logb 2 a < 1.165526175681 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 5/8, order 1: printed 0.541310668015; a = 2^(-U) in (0.68714636267745277, 0.68714636267745278); y = a^64 is a root of an integer polynomial of degree 5. -/
theorem dec_5_8_k1_printed (a : ℝ) (hlo : (0.68714636267745277 : ℝ) < a) (hhi : a < 0.68714636267745278) :
    (0.541310668014 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.541310668015 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 2/9, order 1: printed 1.030986665909; a = 2^(-U) in (0.48937534822350687, 0.48937534822350688); y = a^81 is a root of an integer polynomial of degree 14. -/
theorem dec_2_9_k1_printed (a : ℝ) (hlo : (0.48937534822350687 : ℝ) < a) (hhi : a < 0.48937534822350688) :
    (1.030986665908 : ℝ) < -logb 2 a ∧ -logb 2 a < 1.030986665909 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- no-two-ones erasure, eps = 1/2, order 1: printed 0.396240625181; a = 2^(-U) in (0.75983568565159254, 0.75983568565159255); y = a^4 is a root of an integer polynomial of degree 1. -/
theorem rllbec_1_2_k1_printed (a : ℝ) (hlo : (0.75983568565159254 : ℝ) < a) (hhi : a < 0.75983568565159255) :
    (0.396240625180 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.396240625181 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- no-two-ones erasure, eps = 1/2, order 2: printed 0.393451906400; a = 2^(-U) in (0.76130586284190367, 0.76130586284190368); y = a^8 is a root of an integer polynomial of degree 11. -/
theorem rllbec_1_2_k2_printed (a : ℝ) (hlo : (0.76130586284190367 : ℝ) < a) (hhi : a < 0.76130586284190368) :
    (0.393451906399 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.393451906400 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- no-two-ones erasure, eps = 1/2, order 3: printed 0.393221956279; a = 2^(-U) in (0.76142721650468497, 0.76142721650468498); y = a^16 is a root of an integer polynomial of degree 59. -/
theorem rllbec_1_2_k3_printed (a : ℝ) (hlo : (0.76142721650468497 : ℝ) < a) (hhi : a < 0.76142721650468498) :
    (0.393221956278 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.393221956279 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- no-two-ones erasure, eps = 1/4, order 1: printed 0.553178934958; a = 2^(-U) in (0.68151677105919863, 0.68151677105919864); y = a^16 is a root of an integer polynomial of degree 3. -/
theorem rllbec_1_4_k1_printed (a : ℝ) (hlo : (0.68151677105919863 : ℝ) < a) (hhi : a < 0.68151677105919864) :
    (0.553178934957 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.553178934958 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- no-two-ones flip, p = 1/4, order 1: printed 0.162774056821; a = 2^(-U) in (0.89330574368817043, 0.89330574368817044); y = a^16 is a root of an integer polynomial of degree 5. -/
theorem rllbsc_1_4_k1_printed (a : ℝ) (hlo : (0.89330574368817043 : ℝ) < a) (hhi : a < 0.89330574368817044) :
    (0.162774056820 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.162774056821 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- no-two-ones flip, p = 1/4, order 2: printed 0.161436219987; a = 2^(-U) in (0.89413450623504395, 0.89413450623504396); y = a^64 is a root of an integer polynomial of degree 48. -/
theorem rllbsc_1_4_k2_printed (a : ℝ) (hlo : (0.89413450623504395 : ℝ) < a) (hhi : a < 0.89413450623504396) :
    (0.161436219986 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.161436219987 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- no-two-ones flip, p = 1/5, order 1: printed 0.230625385200; a = 2^(-U) in (0.85226536829170223, 0.85226536829170224); y = a^25 is a root of an integer polynomial of degree 13. -/
theorem rllbsc_1_5_k1_printed (a : ℝ) (hlo : (0.85226536829170223 : ℝ) < a) (hhi : a < 0.85226536829170224) :
    (0.230625385199 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.230625385200 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- no-two-ones flip, p = 1/5, order 2: printed 0.228285681381; a = 2^(-U) in (0.85364865879184351, 0.85364865879184352); y = a^125 is a root of an integer polynomial of degree 80. -/
theorem rllbsc_1_5_k2_a1_printed (a : ℝ) (hlo : (0.85364865879184351 : ℝ) < a) (hhi : a < 0.85364865879184352) :
    (0.228285681380 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.228285681381 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 3/11, order 1: printed 0.973677752485; a = 2^(-U) in (0.50920632602967341, 0.50920632602967342); y = a^121 is a root of an integer polynomial of degree 16. -/
theorem dec_3_11_k1_printed (a : ℝ) (hlo : (0.50920632602967341 : ℝ) < a) (hhi : a < 0.50920632602967342) :
    (0.973677752484 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.973677752485 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 4/9, order 1: printed 0.770540818595; a = 2^(-U) in (0.58619768732268163, 0.58619768732268164); y = a^81 is a root of an integer polynomial of degree 10. -/
theorem dec_4_9_k1_printed (a : ℝ) (hlo : (0.58619768732268163 : ℝ) < a) (hhi : a < 0.58619768732268164) :
    (0.770540818594 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.770540818595 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 7/12, order 1: printed 0.595776655196; a = 2^(-U) in (0.66168814851136533, 0.66168814851136534); y = a^144 is a root of an integer polynomial of degree 7. -/
theorem dec_7_12_k1_printed (a : ℝ) (hlo : (0.66168814851136533 : ℝ) < a) (hhi : a < 0.66168814851136534) :
    (0.595776655195 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.595776655196 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 2/5, order 1: printed 0.824412196822; a = 2^(-U) in (0.56471223856936711, 0.56471223856936712); y = a^25 is a root of an integer polynomial of degree 6. -/
theorem dec_2_5_k1_printed (a : ℝ) (hlo : (0.56471223856936711 : ℝ) < a) (hhi : a < 0.56471223856936712) :
    (0.824412196821 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.824412196822 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 2/7, order 1: printed 0.958770437180; a = 2^(-U) in (0.51449521433494460, 0.51449521433494461); y = a^49 is a root of an integer polynomial of degree 10. -/
theorem dec_2_7_k1_printed (a : ℝ) (hlo : (0.51449521433494460 : ℝ) < a) (hhi : a < 0.51449521433494461) :
    (0.958770437179 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.958770437180 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 5/6, order 1: printed 0.252934476713; a = 2^(-U) in (0.83918774986744230, 0.83918774986744231); y = a^36 is a root of an integer polynomial of degree 5. -/
theorem dec_5_6_k1_printed (a : ℝ) (hlo : (0.83918774986744230 : ℝ) < a) (hhi : a < 0.83918774986744231) :
    (0.252934476712 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.252934476713 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 3/13, order 1: printed 1.021361321344; a = 2^(-U) in (0.49265126906389254, 0.49265126906389255); y = a^169 is a root of an integer polynomial of degree 20. -/
theorem dec_3_13_k1_printed (a : ℝ) (hlo : (0.49265126906389254 : ℝ) < a) (hhi : a < 0.49265126906389255) :
    (1.021361321343 : ℝ) < -logb 2 a ∧ -logb 2 a < 1.021361321344 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- dicode erasure, eps = 5/9, order 1: printed 0.631546292476; a = 2^(-U) in (0.64548420911546028, 0.64548420911546029); y = a^81 is a root of an integer polynomial of degree 10. -/
theorem dec_5_9_k1_printed (a : ℝ) (hlo : (0.64548420911546028 : ℝ) < a) (hhi : a < 0.64548420911546029) :
    (0.631546292475 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.631546292476 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-! ## Closed forms printed in the table (and their roots) -/

/-- log2(3/2) = -log2(2/3): Ising order 1 and trapdoor order 1 (3a = 2), printed 0.584962500722. -/
theorem log2_three_halves_printed :
    (0.584962500721 : ℝ) < -logb 2 (2 / 3) ∧ -logb 2 (2 / 3) < 0.584962500722 := by
  constructor <;> interval

/-- log2(7)/4: dicode erasure eps = 1/2, order 1 (7a^4 = 1), printed 0.701838730515. -/
theorem quarter_log2_seven_printed : (0.701838730514 : ℝ) < logb 2 7 / 4 ∧ logb 2 7 / 4 < 0.701838730515 := by
  constructor <;> interval

/-- log2(3)/4: no-two-ones erasure eps = 1/2, order 1 (3a^4 = 1), printed 0.396240625181 (also printed for the
NOT CERTIFIED no-two-ones-no-three-zeros row, whose value only is matched to this closed form). -/
theorem quarter_log2_three_printed : (0.396240625180 : ℝ) < logb 2 3 / 4 ∧ logb 2 3 / 4 < 0.396240625181 := by
  constructor <;> interval

/-! ## Roots of the printed polynomials lie in the brackets (cells with a short increasing polynomial in a)

Each `*_root_printed` theorem: every root a in [0, 1] of the polynomial printed in the README row has
P - 10^-12 < -log2 a < P. The polynomial is strictly increasing on [0, 1], so it has at most one root there, and its
sign change at the bracket ends is checked by `norm_num` in exact rational arithmetic. -/

/-- The polynomial of the README row ising_k1 (3a = 2), as a function; zero exactly at the roots. -/
noncomputable def f_ising_k1 (x : ℝ) : ℝ := 3 * x - 2

theorem f_ising_k1_strictMono (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y) (hy : y ≤ 1) : f_ising_k1 x < f_ising_k1 y := by
  unfold f_ising_k1; linarith

/-- ising_k1: every root a in [0, 1] of 3a = 2 has the printed decimal 0.584962500722. -/
theorem ising_k1_root_printed (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (hf : 3 * a = 2) :
    (0.584962500721 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.584962500722 := by
  obtain ⟨hlo, hhi⟩ := root_between (lo := 0.66666666666666666) (hi := 0.66666666666666667) f_ising_k1_strictMono (by norm_num) (by norm_num)
    (by norm_num) (by unfold f_ising_k1; norm_num) (by unfold f_ising_k1; norm_num) h0 h1
    (by unfold f_ising_k1; linarith)
  exact ising_k1_printed a hlo hhi

/-- The polynomial of the README row trapdoor_k1 (3a = 2), as a function; zero exactly at the roots. -/
noncomputable def f_trapdoor_k1 (x : ℝ) : ℝ := 3 * x - 2

theorem f_trapdoor_k1_strictMono (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y) (hy : y ≤ 1) : f_trapdoor_k1 x < f_trapdoor_k1 y := by
  unfold f_trapdoor_k1; linarith

/-- trapdoor_k1: every root a in [0, 1] of 3a = 2 has the printed decimal 0.584962500722. -/
theorem trapdoor_k1_root_printed (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (hf : 3 * a = 2) :
    (0.584962500721 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.584962500722 := by
  obtain ⟨hlo, hhi⟩ := root_between (lo := 0.66666666666666666) (hi := 0.66666666666666667) f_trapdoor_k1_strictMono (by norm_num) (by norm_num)
    (by norm_num) (by unfold f_trapdoor_k1; norm_num) (by unfold f_trapdoor_k1; norm_num) h0 h1
    (by unfold f_trapdoor_k1; linarith)
  exact trapdoor_k1_printed a hlo hhi

/-- The polynomial of the README row ising_k2 (16a^7 = 27(1-a)^3), as a function; zero exactly at the roots. -/
noncomputable def f_ising_k2 (x : ℝ) : ℝ := 16 * x ^ 7 - 27 * (1 - x) ^ 3

theorem f_ising_k2_strictMono (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y) (hy : y ≤ 1) : f_ising_k2 x < f_ising_k2 y := by
  have h1 : x ^ 7 < y ^ 7 := pow_lt_pow_left₀ hxy hx (by norm_num)
  have h2 : (1 - y) ^ 3 < (1 - x) ^ 3 := pow_lt_pow_left₀ (by linarith) (by linarith) (by norm_num)
  unfold f_ising_k2; linarith

/-- ising_k2: every root a in [0, 1] of 16a^7 = 27(1-a)^3 has the printed decimal 0.577700521286. -/
theorem ising_k2_root_printed (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (hf : 16 * a ^ 7 = 27 * (1 - a) ^ 3) :
    (0.577700521285 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.577700521286 := by
  obtain ⟨hlo, hhi⟩ := root_between (lo := 0.67003087368138720) (hi := 0.67003087368138721) f_ising_k2_strictMono (by norm_num) (by norm_num)
    (by norm_num) (by unfold f_ising_k2; norm_num) (by unfold f_ising_k2; norm_num) h0 h1
    (by unfold f_ising_k2; linarith)
  exact ising_k2_printed a hlo hhi

/-- The polynomial of the README row trapdoor_k2 (2^16 a^13 = 3^3 5^5 (1-a)^5), as a function; zero exactly at the roots. -/
noncomputable def f_trapdoor_k2 (x : ℝ) : ℝ := 65536 * x ^ 13 - 84375 * (1 - x) ^ 5

theorem f_trapdoor_k2_strictMono (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y) (hy : y ≤ 1) : f_trapdoor_k2 x < f_trapdoor_k2 y := by
  have h1 : x ^ 13 < y ^ 13 := pow_lt_pow_left₀ hxy hx (by norm_num)
  have h2 : (1 - y) ^ 5 < (1 - x) ^ 5 := pow_lt_pow_left₀ (by linarith) (by linarith) (by norm_num)
  unfold f_trapdoor_k2; linarith

/-- trapdoor_k2: every root a in [0, 1] of 2^16 a^13 = 3^3 5^5 (1-a)^5 has the printed decimal 0.583041217354. -/
theorem trapdoor_k2_root_printed (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (hf : 2 ^ 16 * a ^ 13 = 3 ^ 3 * 5 ^ 5 * (1 - a) ^ 5) :
    (0.583041217353 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.583041217354 := by
  obtain ⟨hlo, hhi⟩ := root_between (lo := 0.66755507953215488) (hi := 0.66755507953215489) f_trapdoor_k2_strictMono (by norm_num) (by norm_num)
    (by norm_num) (by unfold f_trapdoor_k2; norm_num) (by unfold f_trapdoor_k2; norm_num) h0 h1
    (by unfold f_trapdoor_k2; norm_num at hf ⊢; linarith)
  exact trapdoor_k2_printed a hlo hhi

/-- The polynomial of the README row dec_1-2_k1 (7a^4 = 1), as a function; zero exactly at the roots. -/
noncomputable def f_dec_1_2_k1 (x : ℝ) : ℝ := 7 * x ^ 4 - 1

theorem f_dec_1_2_k1_strictMono (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y) (hy : y ≤ 1) : f_dec_1_2_k1 x < f_dec_1_2_k1 y := by
  have h1 : x ^ 4 < y ^ 4 := pow_lt_pow_left₀ hxy hx (by norm_num)
  unfold f_dec_1_2_k1; linarith

/-- dec_1-2_k1: every root a in [0, 1] of 7a^4 = 1 has the printed decimal 0.701838730515. -/
theorem dec_1_2_k1_root_printed (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (hf : 7 * a ^ 4 = 1) :
    (0.701838730514 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.701838730515 := by
  obtain ⟨hlo, hhi⟩ := root_between (lo := 0.61478815295126436) (hi := 0.61478815295126437) f_dec_1_2_k1_strictMono (by norm_num) (by norm_num)
    (by norm_num) (by unfold f_dec_1_2_k1; norm_num) (by unfold f_dec_1_2_k1; norm_num) h0 h1
    (by unfold f_dec_1_2_k1; linarith)
  exact dec_1_2_k1_printed a hlo hhi

/-- The polynomial of the README row rllbec_1-2_k1 (3a^4 = 1), as a function; zero exactly at the roots. -/
noncomputable def f_rllbec_1_2_k1 (x : ℝ) : ℝ := 3 * x ^ 4 - 1

theorem f_rllbec_1_2_k1_strictMono (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y) (hy : y ≤ 1) : f_rllbec_1_2_k1 x < f_rllbec_1_2_k1 y := by
  have h1 : x ^ 4 < y ^ 4 := pow_lt_pow_left₀ hxy hx (by norm_num)
  unfold f_rllbec_1_2_k1; linarith

/-- rllbec_1-2_k1: every root a in [0, 1] of 3a^4 = 1 has the printed decimal 0.396240625181. -/
theorem rllbec_1_2_k1_root_printed (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (hf : 3 * a ^ 4 = 1) :
    (0.396240625180 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.396240625181 := by
  obtain ⟨hlo, hhi⟩ := root_between (lo := 0.75983568565159254) (hi := 0.75983568565159255) f_rllbec_1_2_k1_strictMono (by norm_num) (by norm_num)
    (by norm_num) (by unfold f_rllbec_1_2_k1; norm_num) (by unfold f_rllbec_1_2_k1; norm_num) h0 h1
    (by unfold f_rllbec_1_2_k1; linarith)
  exact rllbec_1_2_k1_printed a hlo hhi

/-- The polynomial of the README row rllbec_1-4_k1 (343y^3 + 330y^2 + 461y = 1, y = a^16), as a function; zero exactly at the roots. -/
noncomputable def f_rllbec_1_4_k1 (x : ℝ) : ℝ := 343 * (x ^ 16) ^ 3 + 330 * (x ^ 16) ^ 2 + 461 * x ^ 16 - 1

theorem f_rllbec_1_4_k1_strictMono (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y) (hy : y ≤ 1) : f_rllbec_1_4_k1 x < f_rllbec_1_4_k1 y := by
  have h1 : x ^ 16 < y ^ 16 := pow_lt_pow_left₀ hxy hx (by norm_num)
  have h0 : 0 ≤ x ^ 16 := by positivity
  have h2 : (x ^ 16) ^ 2 < (y ^ 16) ^ 2 := pow_lt_pow_left₀ h1 h0 (by norm_num)
  have h3 : (x ^ 16) ^ 3 < (y ^ 16) ^ 3 := pow_lt_pow_left₀ h1 h0 (by norm_num)
  unfold f_rllbec_1_4_k1; linarith

/-- rllbec_1-4_k1: every root a in [0, 1] of 343y^3 + 330y^2 + 461y = 1, y = a^16 has the printed decimal 0.553178934958. -/
theorem rllbec_1_4_k1_root_printed (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (hf : 343 * (a ^ 16) ^ 3 + 330 * (a ^ 16) ^ 2 + 461 * a ^ 16 = 1) :
    (0.553178934957 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.553178934958 := by
  obtain ⟨hlo, hhi⟩ := root_between (lo := 0.68151677105919863) (hi := 0.68151677105919864) f_rllbec_1_4_k1_strictMono (by norm_num) (by norm_num)
    (by norm_num) (by unfold f_rllbec_1_4_k1; norm_num) (by unfold f_rllbec_1_4_k1; norm_num) h0 h1
    (by unfold f_rllbec_1_4_k1; linarith)
  exact rllbec_1_4_k1_printed a hlo hhi

/-! ## Further decimals printed in README.md and paper.md -/

/-- paper.md, Sec. 4 (Ising order 3): printed 0.547993471940176, truncated (...). -/
theorem ising_k3_paper_U (a : ℝ) (hlo : (0.68397074684775839 : ℝ) < a) (hhi : a < 0.68397074684775840) :
    (0.547993471940176 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.547993471940177 :=
  ⟨lt_neg_logb_of_lt_exp (lt_trans (by norm_num) hlo) (hhi.trans (by interval [QL.Interval.Ball.mem_ln2])),
    neg_logb_lt_of_exp_lt (lt_trans (by norm_num) hlo) (lt_trans (by interval [QL.Interval.Ball.mem_ln2]) hlo)⟩

/-- paper.md, Sec. 4.1 (no-two-ones flip p = 1/5, order 2): printed 0.2282856813809, truncated (...). -/
theorem rllbsc_1_5_k2_a1_paper_U (a : ℝ) (hlo : (0.85364865879184351 : ℝ) < a) (hhi : a < 0.85364865879184352) :
    (0.2282856813809 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.2282856813810 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

/-- paper.md, Sec. 5.2 (a_2): printed a = 0.67003087, truncated (...). -/
theorem ising_k2_paper_a (a : ℝ) (hlo : (0.67003087368138720 : ℝ) < a) (hhi : a < 0.67003087368138721) :
    (0.67003087 : ℝ) < a ∧ a < 0.67003088 :=
  ⟨lt_trans (by norm_num) hlo, lt_trans hhi (by norm_num)⟩

/-- paper.md, Sec. 5.2 (a_3): printed a = 0.68397074, truncated (...). -/
theorem ising_k3_paper_a (a : ℝ) (hlo : (0.68397074684775839 : ℝ) < a) (hhi : a < 0.68397074684775840) :
    (0.68397074 : ℝ) < a ∧ a < 0.68397075 :=
  ⟨lt_trans (by norm_num) hlo, lt_trans hhi (by norm_num)⟩

/-- README, The Ising plateau (a_3): printed a = 0.68397, approximately; holds truncated. -/
theorem ising_k3_readme_a (a : ℝ) (hlo : (0.68397074684775839 : ℝ) < a) (hhi : a < 0.68397074684775840) :
    (0.68397 : ℝ) < a ∧ a < 0.68398 :=
  ⟨lt_trans (by norm_num) hlo, lt_trans hhi (by norm_num)⟩

/-- README, dicode closed form (U_1 at eps = 1/2): printed 0.70184, rounded up (holds as P - 1e-5 < U < P). -/
theorem dec_1_2_k1_readme_U (a : ℝ) (hlo : (0.61478815295126436 : ℝ) < a) (hhi : a < 0.61478815295126437) :
    (0.70183 : ℝ) < -logb 2 a ∧ -logb 2 a < 0.70184 :=
  printed_of_bracket (by norm_num) hlo hhi (by interval) (by interval)

end ECCDecimals

/-! Each line below must print `[propext, Classical.choice, Quot.sound]` (or fewer). -/
#print axioms ECCDecimals.neg_logb_lt
#print axioms ECCDecimals.printed_of_bracket
#print axioms ECCDecimals.lt_neg_logb_of_lt_exp
#print axioms ECCDecimals.neg_logb_lt_of_exp_lt
#print axioms ECCDecimals.root_between
#print axioms ECCDecimals.ising_k1_printed
#print axioms ECCDecimals.ising_k2_printed
#print axioms ECCDecimals.ising_k3_printed
#print axioms ECCDecimals.ising_k4_printed
#print axioms ECCDecimals.trapdoor_k1_printed
#print axioms ECCDecimals.trapdoor_k2_printed
#print axioms ECCDecimals.trapdoor_k3_printed
#print axioms ECCDecimals.dec_1_2_k1_printed
#print axioms ECCDecimals.dec_1_2_k2_printed
#print axioms ECCDecimals.dec_3_7_k1_printed
#print axioms ECCDecimals.dec_1_10_k1_printed
#print axioms ECCDecimals.dec_5_8_k1_printed
#print axioms ECCDecimals.dec_2_9_k1_printed
#print axioms ECCDecimals.rllbec_1_2_k1_printed
#print axioms ECCDecimals.rllbec_1_2_k2_printed
#print axioms ECCDecimals.rllbec_1_2_k3_printed
#print axioms ECCDecimals.rllbec_1_4_k1_printed
#print axioms ECCDecimals.rllbsc_1_4_k1_printed
#print axioms ECCDecimals.rllbsc_1_4_k2_printed
#print axioms ECCDecimals.rllbsc_1_5_k1_printed
#print axioms ECCDecimals.rllbsc_1_5_k2_a1_printed
#print axioms ECCDecimals.dec_3_11_k1_printed
#print axioms ECCDecimals.dec_4_9_k1_printed
#print axioms ECCDecimals.dec_7_12_k1_printed
#print axioms ECCDecimals.dec_2_5_k1_printed
#print axioms ECCDecimals.dec_2_7_k1_printed
#print axioms ECCDecimals.dec_5_6_k1_printed
#print axioms ECCDecimals.dec_3_13_k1_printed
#print axioms ECCDecimals.dec_5_9_k1_printed
#print axioms ECCDecimals.log2_three_halves_printed
#print axioms ECCDecimals.quarter_log2_seven_printed
#print axioms ECCDecimals.quarter_log2_three_printed
#print axioms ECCDecimals.f_ising_k1_strictMono
#print axioms ECCDecimals.ising_k1_root_printed
#print axioms ECCDecimals.f_trapdoor_k1_strictMono
#print axioms ECCDecimals.trapdoor_k1_root_printed
#print axioms ECCDecimals.f_ising_k2_strictMono
#print axioms ECCDecimals.ising_k2_root_printed
#print axioms ECCDecimals.f_trapdoor_k2_strictMono
#print axioms ECCDecimals.trapdoor_k2_root_printed
#print axioms ECCDecimals.f_dec_1_2_k1_strictMono
#print axioms ECCDecimals.dec_1_2_k1_root_printed
#print axioms ECCDecimals.f_rllbec_1_2_k1_strictMono
#print axioms ECCDecimals.rllbec_1_2_k1_root_printed
#print axioms ECCDecimals.f_rllbec_1_4_k1_strictMono
#print axioms ECCDecimals.rllbec_1_4_k1_root_printed
#print axioms ECCDecimals.ising_k3_paper_U
#print axioms ECCDecimals.rllbsc_1_5_k2_a1_paper_U
#print axioms ECCDecimals.ising_k2_paper_a
#print axioms ECCDecimals.ising_k3_paper_a
#print axioms ECCDecimals.ising_k3_readme_a
#print axioms ECCDecimals.dec_1_2_k1_readme_U
