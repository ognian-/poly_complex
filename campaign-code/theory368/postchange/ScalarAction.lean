import Mathlib

namespace Theory368

/-- A reusable additive kernel. The actual geometric/field antecedents are
separate written mathematics and are not asserted by this theorem. -/
theorem injective_scalar_intertwiner
    {M N : Type*} [AddCommGroup M] [AddCommGroup N]
    (i : M →+ N) (f : M →+ M) (n : Nat)
    (hi : Function.Injective i)
    (square : ∀ x, i (f x) = n • i x) :
    ∀ x, f x = n • x := by
  intro x
  apply hi
  simpa only [map_nsmul] using square x

/-- An actual distinguishing observation is enough to reject the square. -/
theorem separated_observation_no_intertwiner
    {M N R : Type*} [AddCommGroup M] [AddCommGroup N] [AddCommGroup R]
    (i : M →+ N) (f : M →+ M) (observe : M →+ R) (n : Nat) (x : M)
    (hi : Function.Injective i)
    (separated : observe (f x) ≠ observe (n • x)) :
    ¬ (∀ y, i (f y) = n • i y) := by
  intro square
  exact separated (congrArg observe (injective_scalar_intertwiner i f n hi square x))

#print axioms injective_scalar_intertwiner
#print axioms separated_observation_no_intertwiner

end Theory368
