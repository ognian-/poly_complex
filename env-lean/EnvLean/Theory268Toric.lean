import Mathlib

/-! Reusable algebraic pieces of the integral convex support certificate.
These do not formalize toric varieties, projectivity or semistable reduction. -/
namespace Theory268

theorem consecutive_gap_nonneg (j k : ℤ) : 0 ≤ (j - k) * (j - k - 1) := by
  by_cases h : j - k ≤ 0
  · exact mul_nonneg_of_nonpos_of_nonpos h (by omega)
  · exact mul_nonneg (by omega) (by omega)

theorem support_gap_identity (m k j : ℚ) (hm : m ≠ 0) :
    -(j * (m - j)) -
      (-(m-k)*(m-k-1)*(j/m) - k*(k+1)*((m-j)/m)) =
        (j-k)*(j-k-1) := by
  field_simp
  <;> ring

theorem support_integrality_identity (m k : ℤ) :
    -(m-k)*(m-k-1) + k*(k+1) = m*(2*k+1-m) := by ring

theorem character_height (m k : ℚ) (hm : m ≠ 0) :
    k/m + (m-k)/m = 1 := by
  field_simp
  <;> ring

#print axioms consecutive_gap_nonneg
#print axioms support_gap_identity
#print axioms support_integrality_identity
#print axioms character_height
end Theory268
