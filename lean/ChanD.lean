import Mathlib

/-!
Lane D (degree rule for the exact channel ceilings), <LAB>/degree/PROOF-D.md Theorem D2, step 2:
the dicode erasure root equation  r (1+r)^theta = (1+2r)^theta  (theta = 2 eps - 1, -1 < theta < 1) has exactly one
positive root because h(r) = log r + theta (log(1+r) - log(1+2r)) is strictly increasing:
  h'(r) = 1/r - theta / ((1+r)(1+2r)) > 0.
Checked here (finite real inequalities only):
  chand_deriv_num : for r > 0 and theta < 1,  theta * r < (1 + r) * (1 + 2 r)   (the numerator of h')
  chand_deriv_pos : for r > 0 and theta < 1,  0 < 1/r - theta / ((1+r)(1+2r)).
Not checked here: the derivative formula itself, the limits of h at 0 and infinity, and that the ceiling is given by
this root (that is the exact certificate / Proposition B).
-/

theorem chand_deriv_num (r θ : ℝ) (hr : 0 < r) (hθ : θ < 1) : θ * r < (1 + r) * (1 + 2 * r) := by
  nlinarith [mul_pos hr hr, mul_pos hr (sub_pos.mpr hθ)]

theorem chand_deriv_pos (r θ : ℝ) (hr : 0 < r) (hθ : θ < 1) :
    0 < 1 / r - θ / ((1 + r) * (1 + 2 * r)) := by
  have h1 : 0 < (1 + r) * (1 + 2 * r) := by positivity
  have h2 : θ * r < (1 + r) * (1 + 2 * r) := chand_deriv_num r θ hr hθ
  have h3 : 1 / r - θ / ((1 + r) * (1 + 2 * r)) = ((1 + r) * (1 + 2 * r) - θ * r) / (r * ((1 + r) * (1 + 2 * r))) := by
    field_simp
  rw [h3]
  apply div_pos
  · linarith
  · positivity
