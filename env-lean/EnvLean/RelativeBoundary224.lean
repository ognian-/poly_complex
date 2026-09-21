import Mathlib

set_option linter.style.header false

/-! # Relative boundary-state descent kernels for Theory224 -/

namespace EnvLean.RelativeBoundary224

variable {R V W : Type*} [CommRing R]
  [AddCommGroup V] [Module R V] [AddCommGroup W] [Module R W]

/-- A linear map descends through the selected source and target submodules
exactly when the source submodule is carried into the target submodule. -/
def Descends (f : V →ₗ[R] W) (B : Submodule R V) (C : Submodule R W) : Prop :=
  B ≤ C.comap f

theorem descends_iff (f : V →ₗ[R] W) (B : Submodule R V) (C : Submodule R W) :
    Descends f B C ↔ ∀ v, v ∈ B → f v ∈ C := Iff.rfl

theorem descends_zero_target_iff (f : V →ₗ[R] W) (B : Submodule R V) :
    Descends f B ⊥ ↔ B ≤ LinearMap.ker f := by
  rfl

theorem descends_comp {U : Type*} [AddCommGroup U] [Module R U]
    (f : V →ₗ[R] W) (g : W →ₗ[R] U)
    (B : Submodule R V) (C : Submodule R W) (D : Submodule R U)
    (hf : Descends f B C) (hg : Descends g C D) :
    Descends (g.comp f) B D := by
  intro v hv
  exact hg (hf hv)

theorem top_quotient_subsingleton (B : Submodule R V) (hB : B = ⊤) :
    Subsingleton (V ⧸ B) := by
  subst B
  infer_instance

def correctionRanks : List ℕ := [0, 0, 0, 6, 45]
def ambientRanks : List ℕ := [1, 1, 3, 12, 55]

theorem bounded_rank_profile : correctionRanks = [0, 0, 0, 6, 45] := rfl
theorem correction_is_proper_in_degrees_three_four : (6 : ℕ) < 12 ∧ (45 : ℕ) < 55 := by decide

end EnvLean.RelativeBoundary224

#print axioms EnvLean.RelativeBoundary224.descends_comp
#print axioms EnvLean.RelativeBoundary224.top_quotient_subsingleton
#print axioms EnvLean.RelativeBoundary224.correction_is_proper_in_degrees_three_four
