import Mathlib

/-! Algebraic kernels used by Theory387. They do not certify that input matrices
come from cells, varieties, period maps, or integral geometric correspondences. -/
namespace Theory387MetricContraction

section Determinant
variable {n R : Type*} [Fintype n] [DecidableEq n] [CommRing R]

theorem metric_congruence_determinant (T G : Matrix n n R) :
    (T.transpose * G * T).det = T.det ^ 2 * G.det := by
  rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_transpose]
  ring
end Determinant

section Contraction
variable {R : Type*} [Ring R] (d h : R)
variable (dd : d * d = 0) (hh : h * h = 0) (hdh : h * d * h = h)
include dd hh hdh

theorem contraction_projection_idempotent :
    (1 - d * h - h * d) * (1 - d * h - h * d) = 1 - d * h - h * d := by
  have ee : (d * h) * (d * h) = d * h := by
    calc
      _ = d * (h * d * h) := by noncomm_ring
      _ = d * h := by rw [hdh]
  have ff : (h * d) * (h * d) = h * d := by
    calc
      _ = (h * d * h) * d := by noncomm_ring
      _ = h * d := by rw [hdh]
  have ef : (d * h) * (h * d) = 0 := by
    calc
      _ = d * (h * h) * d := by noncomm_ring
      _ = 0 := by rw [hh]; simp
  have fe : (h * d) * (d * h) = 0 := by
    calc
      _ = h * (d * d) * h := by noncomm_ring
      _ = 0 := by rw [dd]; simp
  simp only [sub_mul, mul_sub, one_mul, mul_one, ee, ff, ef, fe]
  abel

omit hh hdh in
theorem contraction_projection_commutes :
    d * (1 - d * h - h * d) = (1 - d * h - h * d) * d := by
  have left_zero : d * (d * h) = 0 := by rw [← mul_assoc, dd]; simp
  have right_zero : (h * d) * d = 0 := by rw [mul_assoc, dd]; simp
  simp only [mul_sub, sub_mul, mul_one, one_mul, left_zero, right_zero]
  simp [mul_assoc]

end Contraction

#print axioms metric_congruence_determinant
#print axioms contraction_projection_idempotent
#print axioms contraction_projection_commutes
end Theory387MetricContraction
