import Mathlib

/-!
Teeth control for ChanX.lean (must FAIL): the trapdoor order-2 bracket shifted up by one unit in the tenth digit.
The true root 0.66755507953... is below 0.6675550796, so the first inequality is false and norm_num cannot prove it.
-/

theorem chanx_trapdoor2_bracket_wrong :
    (65536 : ℝ) * (6675550796 / 10000000000) ^ 13 - 84375 * (1 - 6675550796 / 10000000000) ^ 5 < 0 ∧
    0 < (65536 : ℝ) * (6675550797 / 10000000000) ^ 13 - 84375 * (1 - 6675550797 / 10000000000) ^ 5 := by
  constructor <;> norm_num
