import Mathlib

namespace Theory292

section Projection
variable {R M : Type*} [Ring R] [AddCommGroup M] [Module R M]

theorem projection_residual (P : M →ₗ[R] M)
    (hP : ∀ x, P (P x) = P x) (x : M) : P (x - P x) = 0 := by
  rw [map_sub, hP, sub_self]

theorem projection_split_unique (P : M →ₗ[R] M) (x y z : M)
    (hy : P y = y) (hz : P z = 0) (hx : x = y + z) :
    P x = y ∧ x - P x = z := by
  have hp : P x = y := by simp [hx, hy, hz]
  constructor
  · exact hp
  · rw [hp, hx]
    abel

end Projection

theorem odd_detector_nontrivial {G : Type*} [Monoid G] (g : G)
    (h2 : g ^ 2 = 1) (hne : g ≠ 1) (n : ℕ) : g ^ (2*n+1) ≠ 1 := by
  rw [pow_add, pow_mul, h2, one_pow, pow_one, one_mul]
  exact hne

#print axioms projection_residual
#print axioms projection_split_unique
#print axioms odd_detector_nontrivial

end Theory292
