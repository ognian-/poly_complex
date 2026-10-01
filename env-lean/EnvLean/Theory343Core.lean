import Mathlib

/- Algebraic kernels only: not four-dimensional carriers, Smith reduction,
   heat remainders, operator domains, Mellin inversion or benchmark gates. -/
namespace Theory343

theorem kernel_translation_inverse {R M N : Type*} [CommRing R]
    [AddCommGroup M] [AddCommGroup N] [Module R M] [Module R N]
    (D : M →ₗ[R] N) (H : N →ₗ[R] M)
    (hz : ∀ y, D (H y) = 0) (v : M) :
    (v + H (D v)) - H (D (v + H (D v))) = v := by
  rw [D.map_add, hz, add_zero]
  abel

theorem section_translation {R M N : Type*} [CommRing R]
    [AddCommGroup M] [AddCommGroup N] [Module R M] [Module R N]
    (D : M →ₗ[R] N) (S H : N →ₗ[R] M) (y : N)
    (hs : D (S y) = y) :
    (S y + H (D (S y))) - S y = H y := by
  rw [hs]
  abel

theorem nonzero_translation_has_no_fixed_section {M : Type*} [AddCommGroup M]
    (v h : M) (hn : h ≠ 0) : v + h ≠ v := by
  intro heq
  apply hn
  apply add_left_cancel (a := v)
  simpa using heq

theorem weighted_cross_bound (b q e t : ℝ) :
    4*b*q*e*t ≤ (b*e+q*t)^2 := by
  nlinarith [sq_nonneg (b*e-q*t)]

#print axioms kernel_translation_inverse
#print axioms section_translation
#print axioms nonzero_translation_has_no_fixed_section
#print axioms weighted_cross_bound
end Theory343
