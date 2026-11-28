import Mathlib

/-!
Lane D, irreducibility of the dicode quadrinomials, <LAB>/degree/irr/PROOF-IRR.md, Lemma 2
("f and its reciprocal f* have no common complex root").
  P family:  f = x^(n+m) + x^n - 2 x^m - 1,   f* = 1 + x^m - 2 x^n - x^(n+m)      (0 < m < n)
  M family:  f = x^(n+m) + x^n - x^m - 2,     f* = 1 + x^m - x^n - 2 x^(n+m)      (0 < m, 0 < n)
Checked here:
  chanirr_norm_P, chanirr_norm_M : for complex u with |u| = 1,  |1 + u| < |1 + 2u|  and  |1 + u| < |2 + u|
  chanirr_no_unit_root_P / _M    : f has no root on the unit circle (any natural exponents)
  chanirr_no_common_root_P / _M  : f and f* have no common root in C
Not checked here: Ljunggren's device, the enumeration of Lemma 3 (script lj_enum.py), the reduction r -> w.
-/

theorem chanirr_norm_P (u : ℂ) (hu : ‖u‖ = 1) : ‖1 + u‖ < ‖1 + 2 * u‖ := by
  have h0 : ‖u‖ ^ 2 = 1 := by rw [hu]; norm_num
  rw [Complex.sq_norm, Complex.normSq_apply] at h0
  have h2 : ‖1 + u‖ ^ 2 < ‖1 + 2 * u‖ ^ 2 := by
    rw [Complex.sq_norm, Complex.sq_norm, Complex.normSq_apply, Complex.normSq_apply]
    simp only [Complex.add_re, Complex.add_im, Complex.one_re, Complex.one_im, Complex.mul_re,
      Complex.mul_im, Complex.re_ofNat, Complex.im_ofNat]
    nlinarith [sq_nonneg (u.re + 1), sq_nonneg u.im]
  by_contra h
  push_neg at h
  have h3 : ‖1 + 2 * u‖ ^ 2 ≤ ‖1 + u‖ ^ 2 := by
    apply sq_le_sq'
    · linarith [norm_nonneg (1 + 2 * u), norm_nonneg (1 + u)]
    · exact h
  linarith

theorem chanirr_norm_M (u : ℂ) (hu : ‖u‖ = 1) : ‖1 + u‖ < ‖2 + u‖ := by
  have h0 : ‖u‖ ^ 2 = 1 := by rw [hu]; norm_num
  rw [Complex.sq_norm, Complex.normSq_apply] at h0
  have h2 : ‖1 + u‖ ^ 2 < ‖2 + u‖ ^ 2 := by
    rw [Complex.sq_norm, Complex.sq_norm, Complex.normSq_apply, Complex.normSq_apply]
    simp only [Complex.add_re, Complex.add_im, Complex.one_re, Complex.one_im,
      Complex.re_ofNat, Complex.im_ofNat]
    nlinarith [sq_nonneg (u.re + 1), sq_nonneg u.im]
  by_contra h
  push_neg at h
  have h3 : ‖2 + u‖ ^ 2 ≤ ‖1 + u‖ ^ 2 := by
    apply sq_le_sq'
    · linarith [norm_nonneg (2 + u), norm_nonneg (1 + u)]
    · exact h
  linarith

theorem chanirr_no_unit_root_P (x : ℂ) (hx : ‖x‖ = 1) (m n : ℕ) :
    x ^ (n + m) + x ^ n - 2 * x ^ m - 1 ≠ 0 := by
  intro h
  rw [pow_add] at h
  have e : x ^ n * (1 + x ^ m) = 1 + 2 * x ^ m := by linear_combination h
  have hn : ‖x ^ n * (1 + x ^ m)‖ = ‖1 + x ^ m‖ := by
    rw [norm_mul, norm_pow, hx, one_pow, one_mul]
  have hu : ‖x ^ m‖ = 1 := by rw [norm_pow, hx, one_pow]
  have key := chanirr_norm_P (x ^ m) hu
  rw [e] at hn
  linarith

theorem chanirr_no_unit_root_M (x : ℂ) (hx : ‖x‖ = 1) (m n : ℕ) :
    x ^ (n + m) + x ^ n - x ^ m - 2 ≠ 0 := by
  intro h
  rw [pow_add] at h
  have e : x ^ n * (1 + x ^ m) = 2 + x ^ m := by linear_combination h
  have hn : ‖x ^ n * (1 + x ^ m)‖ = ‖1 + x ^ m‖ := by
    rw [norm_mul, norm_pow, hx, one_pow, one_mul]
  have hu : ‖x ^ m‖ = 1 := by rw [norm_pow, hx, one_pow]
  have key := chanirr_norm_M (x ^ m) hu
  rw [e] at hn
  linarith

/-- P family: a common root of f and f* would satisfy x^n + x^m = 0, hence lie on the unit circle. -/
theorem chanirr_no_common_root_P (x : ℂ) (m n : ℕ) (hm : 0 < m) (hmn : m < n)
    (h1 : x ^ (n + m) + x ^ n - 2 * x ^ m - 1 = 0)
    (h2 : 1 + x ^ m - 2 * x ^ n - x ^ (n + m) = 0) : False := by
  have hsum : x ^ n + x ^ m = 0 := by linear_combination -h1 - h2
  have hx0 : x ≠ 0 := by
    intro h0
    rw [h0, zero_pow (by omega), zero_pow (by omega), zero_pow (by omega)] at h1
    norm_num at h1
  obtain ⟨d, hd⟩ : ∃ d, n = m + d := ⟨n - m, by omega⟩
  have hd0 : d ≠ 0 := by omega
  rw [hd, pow_add] at hsum
  have h3 : x ^ m * (x ^ d + 1) = 0 := by linear_combination hsum
  have h4 : x ^ d + 1 = 0 := by
    rcases mul_eq_zero.mp h3 with h | h
    · exact absurd h (pow_ne_zero m hx0)
    · exact h
  have h5 : x ^ d = -1 := by linear_combination h4
  have h6 : ‖x‖ ^ d = 1 := by rw [← norm_pow, h5, norm_neg, norm_one]
  have h7 : ‖x‖ = 1 := (pow_eq_one_iff_of_nonneg (norm_nonneg x) hd0).mp h6
  exact chanirr_no_unit_root_P x h7 m n h1

/-- M family: a common root of f and f* would satisfy x^(n+m) = -1, hence lie on the unit circle. -/
theorem chanirr_no_common_root_M (x : ℂ) (m n : ℕ) (hn : 0 < n)
    (h1 : x ^ (n + m) + x ^ n - x ^ m - 2 = 0)
    (h2 : 1 + x ^ m - x ^ n - 2 * x ^ (n + m) = 0) : False := by
  have h5 : x ^ (n + m) = -1 := by linear_combination -h1 - h2
  have h6 : ‖x‖ ^ (n + m) = 1 := by rw [← norm_pow, h5, norm_neg, norm_one]
  have h7 : ‖x‖ = 1 := (pow_eq_one_iff_of_nonneg (norm_nonneg x) (by omega)).mp h6
  exact chanirr_no_unit_root_M x h7 m n h1
