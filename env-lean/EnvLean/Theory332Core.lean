import Mathlib

/- Reusable algebraic kernels, not analytic regularity or derived comparison. -/
namespace Theory332

theorem center_transport_triangle {R : Type*} [AddCommGroup R] (b0 b1 b2 : R) :
    (b2-b1)-(b2-b0)+(b1-b0)=0 := by abel

theorem nonexact_curvature_accounting {R : Type*} [AddCommGroup R]
    (D : R →+ R) (square_zero : ∀ x, D (D x)=0) (beta q counterterm : R) :
    D (beta-D q-counterterm)=D beta-D counterterm := by
  simp [map_sub, square_zero]

theorem residual_quotient_separator {R : Type*} [AddCommGroup R]
    (a b c : R) (h : a ≠ b+c) : a-b ≠ c := by
  intro e
  apply h
  rw [sub_eq_iff_eq_add] at e
  simpa [add_comm] using e

theorem totalization_next_sign (d0 d1 d2 d3 : ℤ) :
    (d0-d1)+(d1-d2)+(d2-d3)=d0-d3 := by omega

end Theory332
#print axioms Theory332.center_transport_triangle
#print axioms Theory332.nonexact_curvature_accounting
#print axioms Theory332.residual_quotient_separator
#print axioms Theory332.totalization_next_sign
