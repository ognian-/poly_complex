import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Algebra.Module.LinearMap.End

/-!
Finite nilpotent geometric-series inverses in an arbitrary ring.

Multiplication need not commute. Both product orders are proved separately,
and the endomorphism specialization records multiplication as composition.
This file does not formalize solid modules, infinite products, derived
limits, completions, or the analytic hypotheses of Theory269.
-/

namespace Theory269

section Ring

variable {R : Type*} [Ring R]

/-- Left multiplication by `1 - x` cancels the supplied finite series.
No commutative-ring or nontrivial-ring hypothesis is required. -/
theorem nilpotent_geometric_left_inverse (x : R) (n : ℕ) (h : x ^ n = 0) :
    (1 - x) * (∑ i ∈ Finset.range n, x ^ i) = 1 := by
  simpa only [h, sub_zero] using mul_neg_geom_sum x n

/-- The other multiplication order is also an inverse, in the same
possibly noncommutative ring. -/
theorem nilpotent_geometric_right_inverse (x : R) (n : ℕ) (h : x ^ n = 0) :
    (∑ i ∈ Finset.range n, x ^ i) * (1 - x) = 1 := by
  simpa only [h, sub_zero] using geom_sum_mul_neg x n

/-- The unit retains the exact inverse rather than just asserting that
`1 - x` is invertible. Its proof uses both noncommutative orientations. -/
def nilpotentGeometricUnit (x : R) (n : ℕ) (h : x ^ n = 0) : Rˣ where
  val := 1 - x
  inv := ∑ i ∈ Finset.range n, x ^ i
  val_inv := nilpotent_geometric_left_inverse x n h
  inv_val := nilpotent_geometric_right_inverse x n h

/-- A reusable invertibility conclusion with an explicit exponent guard. -/
theorem nilpotent_one_sub_isUnit (x : R) (n : ℕ) (h : x ^ n = 0) :
    IsUnit (1 - x) :=
  ⟨nilpotentGeometricUnit x n h, rfl⟩

end Ring

section Endomorphism

variable {R M : Type*} [Ring R] [AddCommGroup M] [Module R M]

/-- For a module endomorphism, ring multiplication is ordered composition.
The finite series is both a left and a right functional inverse of `1 - f`.
No dimension, coefficient-field, or scalar commutativity guard is imposed. -/
theorem nilpotent_endomorphism_two_sided_inverse
    (f : Module.End R M) (n : ℕ) (h : f ^ n = 0) :
    Function.LeftInverse (fun m => (∑ i ∈ Finset.range n, f ^ i) m)
      (fun m => (1 - f) m) ∧
    Function.RightInverse (fun m => (∑ i ∈ Finset.range n, f ^ i) m)
      (fun m => (1 - f) m) := by
  constructor
  · intro m
    have hm := congrArg (fun g : Module.End R M => g m)
      (nilpotent_geometric_right_inverse f n h)
    simpa only [Module.End.mul_apply, Module.End.one_apply] using hm
  · intro m
    have hm := congrArg (fun g : Module.End R M => g m)
      (nilpotent_geometric_left_inverse f n h)
    simpa only [Module.End.mul_apply, Module.End.one_apply] using hm

end Endomorphism

#print axioms nilpotent_geometric_left_inverse
#print axioms nilpotent_geometric_right_inverse
#print axioms nilpotent_one_sub_isUnit
#print axioms nilpotent_endomorphism_two_sided_inverse

end Theory269
