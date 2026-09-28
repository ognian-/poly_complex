import Mathlib

/-! Reusable residual and spectral-gap kernels. No octonion/G2 or analytic
von Neumann realization is claimed formalized by these theorems. -/
namespace Theory315

theorem multiplication_residual_composes
    {A B C : Type*} [AddCommGroup A] [AddCommGroup B] [AddCommGroup C]
    (f : A →+ B) (g : B →+ C)
    (μA : A → A → A) (μB : B → B → B) (μC : C → C → C) (x y : A) :
    g (f (μA x y)) - μC (g (f x)) (g (f y)) =
      g (f (μA x y) - μB (f x) (f y)) +
      (g (μB (f x) (f y)) - μC (g (f x)) (g (f y))) := by
  rw [map_sub]
  abel

theorem associator_transport
    {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (f : A →+ B) (μA : A → A → A) (μB : B → B → B)
    (hmul : ∀ x y, f (μA x y) = μB (f x) (f y)) (x y z : A) :
    f (μA (μA x y) z - μA x (μA y z)) =
      μB (μB (f x) (f y)) (f z) - μB (f x) (μB (f y) (f z)) := by
  simp only [map_sub, hmul]

theorem finite_spectral_gap_bound
    {ι : Type*} (s : Finset ι) (eigen q : ι → ℝ) (gap : ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i) (hgap : ∀ i ∈ s, gap ≤ eigen i) :
    gap * (∑ i ∈ s, q i) ≤ ∑ i ∈ s, eigen i * q i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_right (hgap i hi) (hq i hi))

#print axioms multiplication_residual_composes
#print axioms associator_transport
#print axioms finite_spectral_gap_bound

end Theory315
