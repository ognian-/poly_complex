import Mathlib

/- Reusable algebraic guard kernels only. Closed contour realization, lattice
   markings, prismatic cohomology and entropy domains remain written premises. -/
namespace Theory360

theorem clock_log_derivative_bound (a b : ℝ) (ha : 0 < a) (hb : 0 ≤ b) :
    0 ≤ a*b/(a+b)^2 ∧ a*b/(a+b)^2 ≤ 1/4 := by
  have hp : 0 < (a+b)^2 := sq_pos_of_pos (by linarith)
  constructor
  · positivity
  · apply (div_le_iff₀ hp).mpr
    nlinarith [sq_nonneg (a-b)]

theorem complementary_admissibility (h₀ h₁ n₀ n₁ : ℝ)
    (ha : h₀ ≤ n₀) (hb : h₁ ≤ n₁) (ht : h₀+h₁=n₀+n₁) :
    h₀=n₀ ∧ h₁=n₁ := by
  constructor <;> linarith

theorem support_gap_polynomial (a b c r : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hr : r < 2) :
    0 < a^2+b^2+c^2-r*a*b := by
  have hab : 0 < a*b := mul_pos ha hb
  have hh : 0 < (2-r)*(a*b) := mul_pos (by linarith) hab
  have hc_sq : 0 < c^2 := sq_pos_of_pos hc
  nlinarith [sq_nonneg (a-b), hc_sq]

theorem crystalline_link_exponent (r s : ℕ) :
    (2:ℤ)^r * ((2:ℤ)^r)^s = (2:ℤ)^(r*(s+1)) := by
  rw [← pow_mul]
  have he : r*(s+1)=r+r*s := by ring
  rw [he, pow_add]

#print axioms clock_log_derivative_bound
#print axioms complementary_admissibility
#print axioms support_gap_polynomial
#print axioms crystalline_link_exponent
end Theory360
