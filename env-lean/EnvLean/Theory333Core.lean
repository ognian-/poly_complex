import Mathlib

/- Algebraic kernels only: no current regularity or countable topology claim. -/
namespace Theory333

theorem restriction_hom_differential {R : Type*} [AddCommGroup R]
    (res d : R →+ R) (commutes : ∀ x, res (d x) = d (res x))
    (a b : R) : res (d a - d b) = d (res a - res b) := by
  simp only [map_sub, commutes]

theorem split_kernel_decomposition {R : Type*} [AddCommGroup R]
    (project lift : R →+ R) (right_inverse : ∀ x, project (lift x) = x)
    (a : R) : project (a - lift (project a)) = 0 := by
  simp [map_sub, right_inverse]

theorem supported_exact_contact_closed {R : Type*} [AddCommGroup R]
    (d : R →+ R) (square_zero : ∀ x, d (d x) = 0) (contact : R) :
    d (d contact) = 0 := square_zero contact

theorem observer_jet_separator {R : Type*} [AddCommGroup R]
    (observe : R →+ R) (ordinary contact : R)
    (zero_order : observe ordinary = 0) (nonzero_jet : observe contact ≠ 0) :
    ordinary ≠ contact := by
  intro h
  apply nonzero_jet
  rw [← h, zero_order]

end Theory333
#print axioms Theory333.restriction_hom_differential
#print axioms Theory333.split_kernel_decomposition
#print axioms Theory333.supported_exact_contact_closed
#print axioms Theory333.observer_jet_separator
