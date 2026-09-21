import Mathlib

set_option linter.style.header false

/-! # Pointed-forest multiplicity and positivity kernels for Theory223 -/

namespace EnvLean.MobiusMultiplicity223

theorem pointed_forest_double_count (n m coefficient denominator : ℚ) :
    m * (4 * n * coefficient / denominator) =
      2 * n * (2 * m * coefficient / denominator) := by
  ring

def closedMultiplicity (n m : ℕ) : ℕ :=
  (4 * n * Nat.choose (3 * n - m) (n - m)) / (3 * n - m)

theorem multiplicity_n5 :
    closedMultiplicity 5 1 = 1430 ∧ closedMultiplicity 5 2 = 440 ∧
    closedMultiplicity 5 3 = 110 ∧ closedMultiplicity 5 4 = 20 ∧
    closedMultiplicity 5 5 = 2 := by decide

theorem multiplicity_n6 :
    closedMultiplicity 6 1 = 8736 ∧ closedMultiplicity 6 2 = 2730 ∧
    closedMultiplicity 6 3 = 728 ∧ closedMultiplicity 6 4 = 156 ∧
    closedMultiplicity 6 5 = 24 ∧ closedMultiplicity 6 6 = 2 := by decide

theorem degreeFive_factor_exponents :
    440 + 110 + 20 + 2 = 572 ∧ 110 + 2 = 112 := by norm_num

theorem weighted_square_nonnegative {ι : Type*} [Fintype ι]
    (weight value : ι → ℝ) (positive : ∀ i, 0 < weight i) :
    0 ≤ ∑ i, weight i * value i ^ 2 := by
  apply Finset.sum_nonneg
  intro i _
  exact mul_nonneg (le_of_lt (positive i)) (sq_nonneg (value i))

end EnvLean.MobiusMultiplicity223

#print axioms EnvLean.MobiusMultiplicity223.pointed_forest_double_count
#print axioms EnvLean.MobiusMultiplicity223.multiplicity_n6
#print axioms EnvLean.MobiusMultiplicity223.weighted_square_nonnegative
