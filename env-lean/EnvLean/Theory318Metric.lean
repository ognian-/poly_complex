import Mathlib

/-! Exact native fixed-s quartic jet. This does not formalize the analytic
local box modulus, the implicit-function argument, or the external source. -/
namespace Theory318Metric

noncomputable def jet (a b : ℝ) : ℝ :=
  ((-a + b + 1)^2 + (-a - 3*b - 1)^2 + (2*a + 1)^2) / 2

theorem jet_sos (a b : ℝ) :
    jet a b = 4/7 + 3*(a + 3/14 + (b + 5/14)/3)^2
      + (14/3)*(b + 5/14)^2 := by
  unfold jet
  ring

theorem jet_lower_bound (a b : ℝ) : 4/7 ≤ jet a b := by
  rw [jet_sos]
  nlinarith [sq_nonneg (a + 3/14 + (b + 5/14)/3),
    sq_nonneg (b + 5/14)]

theorem jet_equality (a b : ℝ) :
    jet a b = 4/7 ↔ a = -3/14 ∧ b = -5/14 := by
  constructor
  · intro h
    rw [jet_sos] at h
    have hb : b + 5/14 = 0 := by
      nlinarith [sq_nonneg (a + 3/14 + (b + 5/14)/3),
        sq_nonneg (b + 5/14)]
    have ha : a + 3/14 = 0 := by
      rw [hb] at h
      nlinarith [sq_nonneg (a + 3/14)]
    constructor <;> linarith
  · rintro ⟨rfl, rfl⟩
    norm_num [jet]

theorem obstruction_pairing (a b : ℝ) :
    3*(-a+b+1) + (-a-3*b-1) + 2*(2*a+1) = 4 := by ring

#print axioms jet_sos
#print axioms jet_lower_bound
#print axioms jet_equality
#print axioms obstruction_pairing

end Theory318Metric
