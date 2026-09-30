import Mathlib

/- Reusable exact kernels only. No analytic regularity, algebraic-cycle
   existence, or derived-section comparison is claimed to be formalized. -/
namespace Theory331

theorem scroll_syzygy_left {R : Type*} [CommRing R]
    (x0 x1 x2 x3 x4 : R) :
    x0 * (x1*x4-x2*x3) = x1*(x0*x4-x1*x3)-x3*(x0*x2-x1*x1) := by ring

theorem scroll_syzygy_right {R : Type*} [CommRing R]
    (x0 x1 x2 x3 x4 : R) :
    x1 * (x1*x4-x2*x3) = x2*(x0*x4-x1*x3)-x4*(x0*x2-x1*x1) := by ring

theorem principal_divisor_telescoping {R : Type*} [AddCommGroup R]
    (s u v a b c d e f : R) :
    (s+u+v-a-b)+(a-v-c)+(b-d-e)+(c-f)+(d-f)+(e-f) = s+u-3•f := by abel

theorem exact_correction_preserves_derivative {R : Type*} [AddCommGroup R]
    (D : R →+ R) (square_zero : ∀ x, D (D x)=0) (beta q : R) :
    D (beta+D q)=D beta := by simp [map_add, square_zero]

theorem nonzero_derivative_blocks_scalar_correction {R : Type*} [AddCommGroup R]
    (D : R →+ R) (square_zero : ∀ x, D (D x)=0) (beta : R)
    (h : D beta ≠ 0) : ∀ q, D (beta+D q) ≠ 0 := by
  intro q
  simpa [exact_correction_preserves_derivative D square_zero beta q] using h

theorem integral_native_filling {R : Type*} [CommRing R]
    (z p p0 q : R) (division : p-p0=(z-1)*q) (zero : p0=0) :
    (z-1)*q=p := by simpa [zero] using division.symm

theorem schur_flux_correction (a b g : ℝ) (nonzero : a+b ≠ 0) :
    g+(a+b)*(-g/(a+b))=0 := by field_simp; ring

end Theory331

#print axioms Theory331.scroll_syzygy_left
#print axioms Theory331.scroll_syzygy_right
#print axioms Theory331.principal_divisor_telescoping
#print axioms Theory331.exact_correction_preserves_derivative
#print axioms Theory331.nonzero_derivative_blocks_scalar_correction
#print axioms Theory331.integral_native_filling
#print axioms Theory331.schur_flux_correction
