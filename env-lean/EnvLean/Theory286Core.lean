import Mathlib

/-! Algebraic kernels only, not formal Hodge/condensed or analytic theorems. -/
namespace Theory286

/-- Cleared numerator of the two-step resolvent response defect.
The analytic use separately requires the two denominators nonzero. -/
theorem resolvent_richardson_numerator (t x : ℝ) :
    4*x*(1+t*x)-x*(2+t*x)-x*(2+t*x)*(1+t*x) = -(t^2*x^3) := by
  ring

/-- The independent two-time measurement errors have the advertised norm bound. -/
theorem two_time_noise (a b η t : ℝ) (ht : 0 < t)
    (ha : |a| ≤ η) (hb : |b| ≤ η) :
    |(-4*a+b)/t| ≤ 5*η/t := by
  rw [abs_div, abs_of_pos ht]
  apply div_le_div_of_nonneg_right _ (le_of_lt ht)
  calc
    |-4*a+b| ≤ |-4*a|+|b| := abs_add_le _ _
    _ = 4*|a|+|b| := by rw [abs_mul]; norm_num
    _ ≤ 5*η := by linarith

/-- A two-response Richardson combination eliminates the first error term. -/
theorem first_error_cancellation {R : Type*} [CommRing R]
    (a b t : R) : 2 * (a-t*b) - (a-2*t*b) = a := by ring

/-- Formal exponential second coefficient, used by triple-pole residues. -/
theorem exponential_second_coefficient (a₁ a₂ b₂ : ℚ)
    (h : 2*b₂ = a₁*a₁+2*a₂) : b₂ = a₁^2/2+a₂ := by
  nlinarith

#print axioms resolvent_richardson_numerator
#print axioms two_time_noise
#print axioms first_error_cancellation
#print axioms exponential_second_coefficient
end Theory286
