import Mathlib

/- Stable diagram and scalar Gram kernels, not infinite Baer or heat analysis. -/
namespace Theory341

theorem triangle_gauge_invariant {R : Type*} [AddCommGroup R]
    (h01 h12 h20 u0 u1 u2 : R) :
    (h01+u0-u1)+(h12+u1-u2)+(h20+u2-u0) = h01+h12+h20 := by
  abel

theorem functional_obstruction {R C0 C1 : Type*} [CommRing R]
    [AddCommGroup C0] [AddCommGroup C1] [Module R C0] [Module R C1]
    (D : C0 →ₗ[R] C1) (lam : C1 →ₗ[R] R) (h : C1)
    (hzero : ∀ u, lam (D u) = 0) (hobs : lam h ≠ 0) (u : C0) :
    h + D u ≠ 0 := by
  intro hh
  have hx := congrArg lam hh
  simp only [map_add, hzero, add_zero, map_zero] at hx
  exact hobs hx

theorem gram_shift_identity (a c br bi : ℝ) :
    a*(a+2*br+c)-((a+br)^2+bi^2) = a*c-(br^2+bi^2) := by
  ring

theorem positive_schur (a c br bi : ℝ) (ha : 0 < a)
    (hd : 0 < a*c-(br^2+bi^2)) :
    0 < c-(br^2+bi^2)/a := by
  have he : c-(br^2+bi^2)/a = (a*c-(br^2+bi^2))/a := by
    field_simp
  rw [he]
  exact div_pos hd ha

#print axioms triangle_gauge_invariant
#print axioms functional_obstruction
#print axioms gram_shift_identity
#print axioms positive_schur
end Theory341
