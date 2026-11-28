import Mathlib

/-!
TEETH CONTROL for ChanIrr.lean (<LAB>/degree/irr/PROOF-IRR.md, Lemma 2). This file MUST FAIL.
The coefficient 2 is replaced by 1: |1 + u| < |1 + u| is false, and x^(n+m) + x^n - x^m - 1 has the root x = 1 on
the unit circle. The proof script is the one of chanirr_norm_P, unchanged.
-/

theorem chanirr_teeth_norm (u : ℂ) (hu : ‖u‖ = 1) : ‖1 + u‖ < ‖1 + 1 * u‖ := by
  have h0 : ‖u‖ ^ 2 = 1 := by rw [hu]; norm_num
  rw [Complex.sq_norm, Complex.normSq_apply] at h0
  have h2 : ‖1 + u‖ ^ 2 < ‖1 + 1 * u‖ ^ 2 := by
    rw [Complex.sq_norm, Complex.sq_norm, Complex.normSq_apply, Complex.normSq_apply]
    simp only [Complex.add_re, Complex.add_im, Complex.one_re, Complex.one_im, Complex.mul_re,
      Complex.mul_im, Complex.re_ofNat, Complex.im_ofNat]
    nlinarith [sq_nonneg (u.re + 1), sq_nonneg u.im]
  by_contra h
  push_neg at h
  have h3 : ‖1 + 1 * u‖ ^ 2 ≤ ‖1 + u‖ ^ 2 := by
    apply sq_le_sq'
    · linarith [norm_nonneg (1 + 1 * u), norm_nonneg (1 + u)]
    · exact h
  linarith
