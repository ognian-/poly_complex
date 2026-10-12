import Mathlib

/-- The root Haar normalization for the actual bulk law, only an algebraic kernel. -/
theorem bulk_product (r : ℝ) (hr : r ^ 2 = 1609) :
    (1 / 2 + 13 * r / 3218) * (1 / 2 - 13 * r / 3218) = 360 / 1609 := by
  nlinarith [sq_nonneg r]

/-- A retained correlation is strictly positive on the declared positive root bracket. -/
theorem bulk_cov_positive (r : ℝ) (hr : r < 41) :
    0 < (3049 - 67 * r) / 6436 := by
  have h : 0 < 3049 - 67 * r := by linarith
  exact div_pos h (by norm_num)

/-- Row sums do not require rounding radical entries. -/
theorem doob_rows (r : ℝ) :
    (67 - r) / 36 + (r - 31) / 36 = 1 ∧
    (3 * r - 41) / 160 + (201 - 3 * r) / 160 = 1 := by
  constructor <;> ring
