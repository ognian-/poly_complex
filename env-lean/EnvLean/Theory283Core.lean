import Mathlib

/-!
Reusable finite algebra kernels for Theory283.

These statements do not formalize native solid categories, the existence of
the mapping extension, free-group spectral theory, gamma asymptotics,
contour deformation, or the Python supplied-input receiver.
-/

namespace Theory283

/-- A commutator is unchanged when the chosen lift is altered by an element
that commutes with the addressed scalar. No ambient commutativity is used. -/
theorem commutator_scalar_choice_independent {R : Type*} [Ring R]
    (f s a : R) (hsa : s * a = a * s) :
    (f + s) * a - a * (f + s) = f * a - a * f := by
  calc
    (f + s) * a - a * (f + s) =
        (f * a - a * f) + (s * a - a * s) := by noncomm_ring
    _ = f * a - a * f := by rw [hsa, sub_self, add_zero]

/-- Exact opposite-side pole equality, retaining the two occurrence indices.
This is an arithmetic equivalence, not a contour or singularity theorem. -/
theorem opposed_pole_collision_iff (alpha beta : ℚ) (n m : ℕ) :
    alpha - (n : ℚ) = beta + (m : ℚ) ↔
      (n : ℚ) + (m : ℚ) = alpha - beta := by
  constructor <;> intro h <;> linarith

/-- A uniform rational shift bound makes the opposed collision index set
finite. This is the actual reason the receiver can enumerate indices <=64. -/
theorem opposed_collision_index_bounds (alpha beta : ℚ) (n m : ℕ)
    (ha : alpha ≤ 32) (hb : -32 ≤ beta)
    (collision : alpha - (n : ℚ) = beta + (m : ℚ)) :
    n ≤ 64 ∧ m ≤ 64 := by
  have hn : (0 : ℚ) ≤ (n : ℚ) := Nat.cast_nonneg n
  have hm : (0 : ℚ) ≤ (m : ℚ) := Nat.cast_nonneg m
  have hn64 : (n : ℚ) ≤ 64 := by linarith
  have hm64 : (m : ℚ) ≤ 64 := by linarith
  constructor
  · exact_mod_cast hn64
  · exact_mod_cast hm64

/-- Cancellation of the complete negative Laurent polynomial under t -> -t.
The gamma expansion producing these coefficients is deliberately a premise
of the analytic manuscript, not a consequence of this field identity. -/
theorem anti_diagonal_cubic_principal_part {K : Type*} [Field K] [CharZero K]
    (t L C : K) (ht : t ≠ 0) :
    (-1 / (2 * t ^ 3) + L / (2 * t ^ 2) - C / t) +
      (1 / (2 * t ^ 3) + L / (2 * t ^ 2) + C / t) = L / t ^ 2 := by
  field_simp
  ring

#print axioms commutator_scalar_choice_independent
#print axioms opposed_pole_collision_iff
#print axioms opposed_collision_index_bounds
#print axioms anti_diagonal_cubic_principal_part

end Theory283
