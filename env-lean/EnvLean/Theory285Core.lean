import Mathlib

/-! Reusable algebraic kernels only: no formalization of geometric Hodge,
native condensed duality, Gamma analysis, or heuristic usefulness. -/
namespace Theory285

/-- The signed local pole jump underlying one Gamma recurrence step. -/
theorem pole_order_jump (k : ℤ) :
    (if k ≤ 0 then (1 : ℤ) else 0) -
      (if k + 1 ≤ 0 then (1 : ℤ) else 0) =
      (if k = 0 then (1 : ℤ) else 0) := by
  split_ifs <;> omega

def geom {R : Type*} [Ring R] (a : R) : ℕ → R
  | 0 => 0
  | n + 1 => geom a n + a ^ n

/-- Finite inverse residual without assuming the ambient ring commutative. -/
theorem geometric_residual {R : Type*} [Ring R] (a : R) (n : ℕ) :
    geom a n * (1 - a) = 1 - a ^ n := by
  induction n with
  | zero => simp [geom]
  | succ n ih =>
    simp only [geom, add_mul, ih, pow_succ]
    noncomm_ring

def doubledWord {A : Type*} (a : A) : ℕ → List A
  | 0 => [a]
  | n + 1 => doubledWord a n ++ doubledWord a n

/-- Deliberately nested named words can have exponential expanded length.
This does not formalize every part of the monoid counterexample. -/
theorem doubledWord_length {A : Type*} (a : A) (n : ℕ) :
    (doubledWord a n).length = 2 ^ n := by
  induction n with
  | zero => simp [doubledWord]
  | succ n ih => simp [doubledWord, ih, pow_succ, Nat.mul_two]

/-- Retaining group addresses makes translated support labels injective. -/
theorem translated_labels_injective {G : Type*} [Group G] (w : G) :
    Function.Injective (fun s : G => s * w) := by
  intro a b h
  exact mul_right_cancel h

#print axioms pole_order_jump
#print axioms geometric_residual
#print axioms doubledWord_length
#print axioms translated_labels_injective
end Theory285
