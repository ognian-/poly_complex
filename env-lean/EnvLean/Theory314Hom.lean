import Mathlib

namespace Theory314Hom

/-- A supplied invertible comparison identifies all other intertwiners with
the source centralizer. This does not construct the comparison or certify
that a bar logarithm is a coderivation. Those remain separate written proofs. -/
theorem complete_intertwiner_torsor
    {R : Type*} [Ring R] (bS bT f₀ i₀ f : R)
    (left_inverse : i₀ * f₀ = 1) (right_inverse : f₀ * i₀ = 1)
    (base : bT * f₀ = f₀ * bS) :
    bT * f = f * bS ↔ bS * (i₀ * f) = (i₀ * f) * bS := by
  have inverse_intertwines : bS * i₀ = i₀ * bT := by
    calc
      bS * i₀ = (i₀ * f₀) * bS * i₀ := by rw [left_inverse]; simp
      _ = i₀ * (f₀ * bS) * i₀ := by noncomm_ring
      _ = i₀ * (bT * f₀) * i₀ := by rw [base]
      _ = i₀ * bT * (f₀ * i₀) := by noncomm_ring
      _ = i₀ * bT := by rw [right_inverse]; simp
  constructor
  · intro hf
    calc
      bS * (i₀ * f) = (bS * i₀) * f := by rw [mul_assoc]
      _ = (i₀ * bT) * f := by rw [inverse_intertwines]
      _ = i₀ * (bT * f) := by rw [mul_assoc]
      _ = i₀ * (f * bS) := by rw [hf]
      _ = (i₀ * f) * bS := by rw [mul_assoc]
  · intro hg
    calc
      bT * f = (bT * f₀) * (i₀ * f) := by
        simp only [mul_assoc, ← mul_assoc f₀ i₀ f, right_inverse, one_mul]
      _ = (f₀ * bS) * (i₀ * f) := by rw [base]
      _ = f₀ * (bS * (i₀ * f)) := by rw [mul_assoc]
      _ = f₀ * ((i₀ * f) * bS) := by rw [hg]
      _ = f * bS := by simp only [← mul_assoc, right_inverse, one_mul]

/-- Every power of a commuting operator commutes. Together with closure
under sums and central rational coefficients this supports finite exp/log
transport; no convergence or coalgebra theorem is inferred here. -/
theorem centralizer_closed_under_powers
    {R : Type*} [Monoid R] (b x : R) (hx : b * x = x * b) (n : ℕ) :
    b * x ^ n = x ^ n * b := by
  exact (show Commute b x from hx).pow_right n

theorem centralizer_closed_under_addition
    {R : Type*} [NonUnitalNonAssocSemiring R] (b x y : R)
    (hx : b * x = x * b) (hy : b * y = y * b) :
    b * (x + y) = (x + y) * b := by
  rw [mul_add, add_mul, hx, hy]

#print axioms complete_intertwiner_torsor
#print axioms centralizer_closed_under_powers
#print axioms centralizer_closed_under_addition

end Theory314Hom
