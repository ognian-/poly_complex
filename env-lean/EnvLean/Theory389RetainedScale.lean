import Mathlib

/-! Reusable algebraic kernels only. This file does not formalize the concrete
Cantor measure, unbounded heat operator, metric matrices or geometric clients. -/
namespace Theory389RetainedScale

variable {R : Type*} [Ring R]

theorem detail_idempotent (e f : R) (hee : e * e = e)
    (hff : f * f = f) (hef : e * f = e) (hfe : f * e = e) :
    (f - e) * (f - e) = f - e := by
  simp only [sub_mul, mul_sub, hee, hff, hef, hfe, sub_self, sub_zero]

theorem coarse_detail_orthogonal (e f : R) (hee : e * e = e)
    (hef : e * f = e) (hfe : f * e = e) :
    e * (f - e) = 0 ∧ (f - e) * e = 0 := by
  constructor
  · rw [mul_sub, hef, hee, sub_self]
  · rw [sub_mul, hfe, hee, sub_self]

theorem no_integer_transitive_average (m : ℕ) (hm : 1 < m) (a : ℤ) :
    (m : ℤ) * a ≠ 1 := by
  intro h
  have hd : (m : ℤ) ∣ 1 := ⟨a, h.symm⟩
  have hle : (m : ℤ) ≤ 1 := Int.le_of_dvd (by norm_num) hd
  omega

theorem no_symmetric_integer_two_child_section (a b : ℤ)
    (hswap : a = b) : a + b ≠ 1 := by
  intro h
  omega

#print axioms detail_idempotent
#print axioms coarse_detail_orthogonal
#print axioms no_integer_transitive_average
#print axioms no_symmetric_integer_two_child_section
end Theory389RetainedScale
