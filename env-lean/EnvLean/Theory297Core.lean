import Mathlib

/-! Reusable operator-algebra shadows only: no analytic functional calculus,
geometric cycle calibration, or native regulator authority is formalized here. -/
namespace Theory297

theorem coisometry_initial_idempotent {R : Type*} [Monoid R]
    (a b : R) (h : a * b = 1) : (b * a) * (b * a) = b * a := by
  calc
    (b * a) * (b * a) = b * (a * b) * a := by simp only [mul_assoc]
    _ = b * a := by rw [h]; simp

theorem compression_boundary_defect {R : Type*} [Ring R]
    (w d e q v : R) (h : d * e = 0) :
    w * d * q * e * v = -(w * d * (1-q) * e * v) := by
  calc
    w * d * q * e * v = -(w * d * (1-q) * e * v) + w * (d*e) * v := by
      noncomm_ring
    _ = -(w * d * (1-q) * e * v) := by rw [h]; simp

theorem intertwining_preserves_square_zero {R : Type*} [Ring R]
    (d e q : R) (he : q * e = e) (h : d * e = 0) : d * q * e = 0 := by
  rw [mul_assoc, he, h]

theorem rational_redundant_weights : (3/5 : ℚ)^2 + (4/5 : ℚ)^2 = 1 := by
  norm_num

#print axioms coisometry_initial_idempotent
#print axioms compression_boundary_defect
#print axioms intertwining_preserves_square_zero
#print axioms rational_redundant_weights

end Theory297
