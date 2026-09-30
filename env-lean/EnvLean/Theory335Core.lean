import Mathlib

/- Algebraic kernels only: not a formalization of topology or elliptic analysis. -/
namespace Theory335

theorem determinant_composition {R : Type*} [CommRing R]
    (a b c d e f g h : R) :
    (e*a+f*c)*(g*b+h*d)-(e*b+f*d)*(g*a+h*c) =
      (e*h-f*g)*(a*d-b*c) := by ring

theorem cup_period_transport {R : Type*} [CommRing R]
    (a b c d x y z w : R) :
    (a*x+b*y)*(c*z+d*w)-(c*x+d*y)*(a*z+b*w) =
      (a*d-b*c)*(x*w-y*z) := by ring

theorem shared_support_truncation (n r : ℕ) :
    n+r ≤ 2*r ↔ n ≤ r := by omega

theorem eventual_diagonal_absorption (j a r : ℕ) (h : j ≤ r) :
    j ≤ max a r := by omega

theorem Hermitian_shear_determinant {R : Type*} [CommRing R]
    (h₁ h₂ b₁ b₂ : R) :
    (h₂+h₁*(b₁*b₁+b₂*b₂))*h₁-h₁*h₁*(b₁*b₁+b₂*b₂) = h₁*h₂ := by ring

end Theory335
#print axioms Theory335.determinant_composition
#print axioms Theory335.cup_period_transport
#print axioms Theory335.shared_support_truncation
#print axioms Theory335.eventual_diagonal_absorption
#print axioms Theory335.Hermitian_shear_determinant
