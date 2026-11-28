import Mathlib

/-!
Lane X (exact low-order channel ceilings), <LAB>/exact/RESULT-X.md table: for each channel's lowest
nontrivial order the number a = 2^(-U_k) is a root of an explicit integer polynomial (exact certificates of seal
6f42977e2e, files results/trapdoor_k2.json, dec_1-2_k1.json, rllbec_1-2_k1.json, rllbsc_1-4_k1.json).
Checked here (finite statements only): the root brackets, and uniqueness of the root in [0, 1] where it is elementary.
  trapdoor, order 2:      2^16 a^13 = 3^3 5^5 (1 - a)^5,  a in (0.6675550795, 0.6675550796), unique in [0, 1];
  DEC(1/2), order 1:      7 a^4 = 1,                      a in (0.6147881529, 0.6147881530);
  RLL-BEC(1/2), order 1:  3 a^4 = 1,                      a in (0.7598356856, 0.7598356857);
  RLL-BSC(1/4), order 1:  186624 a^40 - 1178793 a^32 + 51274944 a^24 - 148801536 a^16 + 2699865856 a^8 - 1073741824
                          changes sign on (0.8933057436, 0.8933057437).
Not checked here: that U_k equals -log2 of these roots (that is the exact certificate of xexact.py).
-/

theorem chanx_trapdoor2_strict_mono (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y) (hy : y ≤ 1) :
    65536 * x ^ 13 - 84375 * (1 - x) ^ 5 < 65536 * y ^ 13 - 84375 * (1 - y) ^ 5 := by
  have h1 : x ^ 13 < y ^ 13 := pow_lt_pow_left₀ hxy hx (by norm_num)
  have h2 : (1 - y) ^ 5 < (1 - x) ^ 5 := pow_lt_pow_left₀ (by linarith) (by linarith) (by norm_num)
  linarith

theorem chanx_trapdoor2_bracket :
    (65536 : ℝ) * (6675550795 / 10000000000) ^ 13 - 84375 * (1 - 6675550795 / 10000000000) ^ 5 < 0 ∧
    0 < (65536 : ℝ) * (6675550796 / 10000000000) ^ 13 - 84375 * (1 - 6675550796 / 10000000000) ^ 5 := by
  constructor <;> norm_num

theorem chanx_dec1_bracket :
    (7 : ℝ) * (6147881529 / 10000000000) ^ 4 - 1 < 0 ∧ 0 < (7 : ℝ) * (6147881530 / 10000000000) ^ 4 - 1 := by
  constructor <;> norm_num

theorem chanx_rllbec1_bracket :
    (3 : ℝ) * (7598356856 / 10000000000) ^ 4 - 1 < 0 ∧ 0 < (3 : ℝ) * (7598356857 / 10000000000) ^ 4 - 1 := by
  constructor <;> norm_num

theorem chanx_rllbsc1_bracket :
    (186624 : ℝ) * (8933057436 / 10000000000) ^ 40 - 1178793 * (8933057436 / 10000000000) ^ 32
      + 51274944 * (8933057436 / 10000000000) ^ 24 - 148801536 * (8933057436 / 10000000000) ^ 16
      + 2699865856 * (8933057436 / 10000000000) ^ 8 - 1073741824 < 0 ∧
    0 < (186624 : ℝ) * (8933057437 / 10000000000) ^ 40 - 1178793 * (8933057437 / 10000000000) ^ 32
      + 51274944 * (8933057437 / 10000000000) ^ 24 - 148801536 * (8933057437 / 10000000000) ^ 16
      + 2699865856 * (8933057437 / 10000000000) ^ 8 - 1073741824 := by
  constructor <;> norm_num
