import Mathlib

/-!
Teeth control for ChanD.lean (lane D): the same statement with the hypothesis theta < 1 dropped is false
(theta = 100, r = 1 gives 100 < 6), so this file must FAIL in `lab.py lean`.
-/

theorem chand_deriv_num_no_hyp (r θ : ℝ) (hr : 0 < r) : θ * r < (1 + r) * (1 + 2 * r) := by
  nlinarith [mul_pos hr hr]
