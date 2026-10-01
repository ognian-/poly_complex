import Mathlib

/- Reusable algebraic kernels only: not carrier acyclicity, Smith existence,
   Hilbert domains, spectral distributions or Mellin asymptotic analysis. -/
namespace Theory342

theorem exterior_minor_basis {R : Type*} [CommRing R]
    (a b c d x₁ y₁ x₂ y₂ : R) :
    (a*x₁+b*y₁)*(c*x₂+d*y₂)-(c*x₁+d*y₁)*(a*x₂+b*y₂) =
      (a*d-b*c)*(x₁*y₂-y₁*x₂) := by
  ring

theorem section_annihilator {R M N : Type*} [CommRing R]
    [AddCommGroup M] [AddCommGroup N] [Module R M] [Module R N]
    (D : M →ₗ[R] N) (S : N →ₗ[R] M) (y : N) (r : R)
    (hs : D (S y) = y) (hz : r • y = 0)
    (hlifts : ∀ v, D v = y → r • v ≠ 0) : False := by
  apply hlifts (S y) hs
  calc
    r • S y = S (r • y) := (S.map_smul r y).symm
    _ = 0 := by rw [hz, S.map_zero]

theorem split_kernel_projection {R M N : Type*} [CommRing R]
    [AddCommGroup M] [AddCommGroup N] [Module R M] [Module R N]
    (D : M →ₗ[R] N) (S : N →ₗ[R] M)
    (hs : ∀ v, D (S (D v)) = D v) (v : M) :
    D (v-S (D v)) = 0 := by
  rw [D.map_sub, hs, sub_self]

theorem split_kernel_projection_idempotent {R M N : Type*} [CommRing R]
    [AddCommGroup M] [AddCommGroup N] [Module R M] [Module R N]
    (D : M →ₗ[R] N) (S : N →ₗ[R] M)
    (hs : ∀ v, D (S (D v)) = D v) (v : M) :
    (v-S (D v))-S (D (v-S (D v))) = v-S (D v) := by
  rw [split_kernel_projection D S hs v, S.map_zero, sub_zero]

#print axioms exterior_minor_basis
#print axioms section_annihilator
#print axioms split_kernel_projection
#print axioms split_kernel_projection_idempotent
end Theory342
