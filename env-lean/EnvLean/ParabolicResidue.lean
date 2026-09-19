import Mathlib

set_option linter.style.header false

/-!
# Parabolic residue spheres

The finite TL clients remain external exact computations.  This module proves
the reusable algebra behind their interpretation: the Catalan convolution,
the local three-face cancellation, and the rank-one conclusion when transported
nonzero residue classes generate a quotient.
-/

namespace EnvLean.ParabolicResidue

open Finset

/-- The slotwise `C_i C_(m-i)` count is exactly the Catalan recurrence. -/
theorem catalan_residue_convolution (m : ℕ) :
    catalan (m + 1) = ∑ i : Fin m.succ, catalan i * catalan (m - i) :=
  catalan_succ m

/-- A three-face rank-two residue is the cyclic sum of three comparisons. -/
def residueBoundary {C : Type*} [AddCommGroup C] (first second third : C) : C :=
  (first - second) + (second - third) + (third - first)

theorem residue_boundary_zero {C : Type*} [AddCommGroup C]
    (first second third : C) :
    residueBoundary first second third = 0 := by
  simp [residueBoundary]

/-- Arithmetic profile of the addressed local `(V,E,F)=(5,6,3)` sphere. -/
theorem local_residue_betti_arithmetic :
    (5 - 4 = 1) ∧ (6 - 4 - 2 = 0) ∧ (3 - 2 = 1) := by
  norm_num

section TransportedClasses

variable {K Q ι : Type*} [Field K]
  [AddCommGroup Q] [Module K Q]

/-- If every addressed residue transports to the same nonzero class, its span
is one-dimensional. -/
theorem transported_residues_span_rank_one
    (residue : ι → Q) (base : ι)
    (transport : ∀ index, residue index = residue base)
    (nonzero : residue base ≠ 0) :
    Module.finrank K (Submodule.span K (Set.range residue)) = 1 := by
  have range_eq : Set.range residue = {residue base} := by
    ext value
    constructor
    · rintro ⟨index, rfl⟩
      simp [transport index]
    · intro membership
      have value_eq : value = residue base := by simpa using membership
      exact ⟨base, value_eq.symm⟩
  rw [range_eq]
  exact finrank_span_singleton nonzero

/-- Generation plus connected signed transport and one nonzero residue force
the entire receiver-relative residual space to have rank one. -/
theorem residual_rank_one
    (residue : ι → Q) (base : ι)
    (generation : Submodule.span K (Set.range residue) = ⊤)
    (transport : ∀ index, residue index = residue base)
    (nonzero : residue base ≠ 0) :
    Module.finrank K Q = 1 := by
  have rank := transported_residues_span_rank_one
    (K := K) residue base transport nonzero
  rw [generation, finrank_top] at rank
  exact rank

end TransportedClasses

/-- The six finite clients' residue counts; this is data-level arithmetic only,
not a proof that the external orbit enumerator is correct. -/
theorem finite_residue_count_sum : 1 + 2 + 5 + 14 + 42 + 132 = 196 := by
  norm_num

end EnvLean.ParabolicResidue

#print axioms EnvLean.ParabolicResidue.catalan_residue_convolution
#print axioms EnvLean.ParabolicResidue.residue_boundary_zero
#print axioms EnvLean.ParabolicResidue.residual_rank_one
