import Mathlib

set_option linter.style.header false

/-! # Fixed-parameter positivity obstructions for Theory224 -/

namespace EnvLean.CoxeterPositivity224

/-- The fifth coefficient in the one-indexed coefficient convention of
`Q = 1 + x t Q - t Q^2`. -/
def qFive (x : ℤ) : ℤ := x ^ 4 - 10 * x ^ 3 + 30 * x ^ 2 - 35 * x + 14

/-- The sixth coefficient in the same convention. -/
def qSix (x : ℤ) : ℤ :=
  x ^ 5 - 15 * x ^ 4 + 70 * x ^ 3 - 140 * x ^ 2 + 126 * x - 42

theorem qFive_at_four : qFive 4 = -30 := by norm_num [qFive]
theorem qSix_at_six : qSix 6 = -870 := by norm_num [qSix]

theorem not_positive_through_five_at_four : ¬ (0 < qFive 4) := by
  norm_num [qFive]

theorem not_positive_through_six_at_six : ¬ (0 < qSix 6) := by
  norm_num [qSix]

theorem fixed_four_all_degree_claim_fails
    (allPositive : ∀ m : ℕ, 1 ≤ m → 0 < (if m = 5 then qFive 4 else 1)) : False := by
  have h := allPositive 5 (by decide)
  norm_num [qFive] at h

theorem fixed_six_all_degree_claim_fails
    (allPositive : ∀ m : ℕ, 1 ≤ m → 0 < (if m = 6 then qSix 6 else 1)) : False := by
  have h := allPositive 6 (by decide)
  norm_num [qSix] at h

noncomputable def finiteThresholds : List ℝ :=
  [2, (5 + Real.sqrt 5) / 2, 3, 4 + Real.sqrt 6]

end EnvLean.CoxeterPositivity224

#print axioms EnvLean.CoxeterPositivity224.qFive_at_four
#print axioms EnvLean.CoxeterPositivity224.qSix_at_six
#print axioms EnvLean.CoxeterPositivity224.fixed_four_all_degree_claim_fails
