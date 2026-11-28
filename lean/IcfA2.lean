import Mathlib

/-!
ICF (Ising closed form), order-2 ceiling. Source: <LAB>/ising/v_closedform/AUDIT-USE-ICF.md section 2c and
PROOF-ICF.md Proposition 3: the order-2 ceiling of the Ising channel is U_2 = -log2 a_2 where a_2 is the root in (0,1) of
f(a) = 16 a^7 - 27 (1 - a)^3.  Checked here (finite statements only):
  (1) f is strictly increasing on [0, 1], so the root in [0, 1] is unique;
  (2) f(0.6700308736) < 0 < f(0.6700308737), so that root lies in (0.6700308736, 0.6700308737).
Not checked here: that U_2 equals -log2 of this root (that is the KKT argument of PROOF-ICF.md).
-/

theorem icf_a2_strict_mono (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y) (hy : y ≤ 1) :
    16 * x ^ 7 - 27 * (1 - x) ^ 3 < 16 * y ^ 7 - 27 * (1 - y) ^ 3 := by
  have h1 : x ^ 7 < y ^ 7 := pow_lt_pow_left₀ hxy hx (by norm_num)
  have h2 : (1 - y) ^ 3 < (1 - x) ^ 3 := pow_lt_pow_left₀ (by linarith) (by linarith) (by norm_num)
  linarith

theorem icf_a2_bracket :
    (16 : ℝ) * (6700308736 / 10000000000) ^ 7 - 27 * (1 - 6700308736 / 10000000000) ^ 3 < 0 ∧
    0 < (16 : ℝ) * (6700308737 / 10000000000) ^ 7 - 27 * (1 - 6700308737 / 10000000000) ^ 3 := by
  constructor <;> norm_num
