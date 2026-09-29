import Mathlib

/-! Reusable algebraic/inequality kernels. The octonion Lie-group theorem,
measurable functional calculus and geometric cap maps are NOT formalized here. -/
namespace Theory316

theorem local_quadratic_repair_bound (d delta gap : ℝ)
    (hd : 0 ≤ d) (hr : d ≤ 1 / 2) (hg : 5 / 2 ≤ gap)
    (hdef : gap * d - d ^ 2 ≤ delta) : 2 * d ≤ delta := by
  nlinarith [mul_nonneg hd (sub_nonneg.mpr hr),
    mul_nonneg hd (sub_nonneg.mpr hg)]

theorem one_coordinate_schur_identity (a b c z : ℝ) (ha : a ≠ 0) :
    a * z ^ 2 + 2 * b * z + c = c - b ^ 2 / a + a * (z + b / a) ^ 2 := by
  field_simp
  <;> ring

theorem three_face_totalization_square
    {R : Type*} [Ring R] (a b c d : R)
    (h0 : a * a = 0)
    (h1 : a * b + b * a = 0)
    (h2 : b * b + a * c + c * a = 0)
    (h3 : b * c + c * b + a * d + d * a = 0)
    (h4 : c * c + b * d + d * b = 0)
    (h5 : c * d + d * c = 0)
    (h6 : d * d = 0) : (a + b + c + d) * (a + b + c + d) = 0 := by
  calc
    _ = (a * a) + (a * b + b * a) + (b * b + a * c + c * a) +
        (b * c + c * b + a * d + d * a) +
        (c * c + b * d + d * b) + (c * d + d * c) + (d * d) := by noncomm_ring
    _ = 0 := by rw [h0, h1, h2, h3, h4, h5, h6]; simp

#print axioms local_quadratic_repair_bound
#print axioms one_coordinate_schur_identity
#print axioms three_face_totalization_square

end Theory316
