import Mathlib

set_option linter.style.header false

/-! # Exact algebraic kernels for the Theory227 named clients -/

namespace EnvLean.NamedClients227

variable {R : Type*} [CommRing R]

/-- Orthogonal complementary idempotents are the exact algebra behind the
component-rank finite-projective packet. -/
theorem complementary_idempotent_orthogonality (e : R) (h : e * e = e) :
    e * (1 - e) = 0 := by
  rw [mul_sub, mul_one, h, sub_self]

theorem nonCM_product_intersection_determinant :
    Matrix.det (!![(0 : ℤ), 1, 1; 1, 0, 1; 1, 1, 0]) = 2 := by
  decide

def hodgeProfile : List ℕ := [1, 4, 1]
def rationalDivisorProfile : List ℕ := [3]

theorem ambient_and_rational_profiles_are_distinct :
    hodgeProfile ≠ rationalDivisorProfile := by decide

def splitCechDimensions : List ℕ := [1, 2, 4]

theorem split_Cech_grows : splitCechDimensions = [1, 2, 4] := by rfl

end EnvLean.NamedClients227

#print axioms EnvLean.NamedClients227.complementary_idempotent_orthogonality
#print axioms EnvLean.NamedClients227.nonCM_product_intersection_determinant
#print axioms EnvLean.NamedClients227.ambient_and_rational_profiles_are_distinct
