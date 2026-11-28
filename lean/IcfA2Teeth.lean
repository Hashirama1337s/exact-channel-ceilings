import Mathlib

/-!
TEETH CONTROL for IcfA2.lean (must FAIL): the bracket claim with the upper endpoint on the wrong side
(f(0.6700308737) < 0 is false; the true sign is positive).
-/

theorem icf_a2_bracket_wrong :
    (16 : ℝ) * (6700308737 / 10000000000) ^ 7 - 27 * (1 - 6700308737 / 10000000000) ^ 3 < 0 := by
  norm_num
