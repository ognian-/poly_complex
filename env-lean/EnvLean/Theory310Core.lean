import Mathlib

namespace Theory310
variable {V : Type*} [AddCommGroup V]

/-- The integral gluing obstruction is the projected residue, not a count
of rational dimensions. No finite-index or metric premise is needed. -/
theorem integral_projection_split (Λ : AddSubgroup V) (P : V →+ V)
    (hP : ∀ x, P (P x) = P x) (x : V) (hx : x ∈ Λ) :
    (∃ y ∈ Λ, ∃ z ∈ Λ, P y = y ∧ P z = 0 ∧ x = y + z) ↔ P x ∈ Λ := by
  constructor
  · rintro ⟨y, hy, z, hz, hpy, hpz, hsum⟩
    rw [hsum, map_add, hpy, hpz, add_zero]
    exact hy
  · intro hp
    refine ⟨P x, hp, x - P x, Λ.sub_mem hx hp, hP x, ?_, ?_⟩
    · rw [map_sub, hP, sub_self]
    · abel

/-- A multiplier kills the gluing class exactly when the same multiplier
makes its projected representative integral. In a lattice this identifies
the quotient exponent with the common projector denominator. -/
theorem integral_projection_multiple (Λ : AddSubgroup V) (P : V →+ V)
    (hP : ∀ x, P (P x) = P x) (x : V) (hx : x ∈ Λ) (n : ℤ) :
    (∃ y ∈ Λ, ∃ z ∈ Λ, P y = y ∧ P z = 0 ∧ n • x = y + z) ↔ n • P x ∈ Λ := by
  have h := integral_projection_split Λ P hP (n • x) (Λ.zsmul_mem hx n)
  simpa only [map_zsmul] using h

#print axioms integral_projection_split
#print axioms integral_projection_multiple
end Theory310
