import Mathlib

set_option linter.style.header false

/-! # Nested boundary images and separator stability -/

namespace EnvLean.RegistryStability219

section Linear

variable {R M : Type*} [CommSemiring R] [AddCommMonoid M] [Module R M]

def spanList (cells : List M) : Submodule R M :=
  Submodule.span R {cell | cell ∈ cells}

theorem spanList_mono {small large : List M}
    (h : ∀ cell, cell ∈ small → cell ∈ large) :
    spanList (R := R) small ≤ spanList (R := R) large := by
  apply Submodule.span_mono
  intro cell hcell
  exact h cell hcell

theorem target_membership_monotone {small large : List M} {target : M}
    (h : ∀ cell, cell ∈ small → cell ∈ large)
    (ht : target ∈ spanList (R := R) small) :
    target ∈ spanList (R := R) large :=
  spanList_mono (R := R) h ht

def Annihilates (functional : M →ₗ[R] R) (cells : List M) : Prop :=
  ∀ cell ∈ cells, functional cell = 0

theorem annihilates_append_iff (functional : M →ₗ[R] R) (old added : List M) :
    Annihilates functional (old ++ added) ↔
      Annihilates functional old ∧ Annihilates functional added := by
  constructor
  · intro h
    constructor
    · intro cell hcell
      exact h cell (List.mem_append_left added hcell)
    · intro cell hcell
      exact h cell (List.mem_append_right old hcell)
  · rintro ⟨hold, hadded⟩ cell hcell
    rcases List.mem_append.mp hcell with hcell | hcell
    · exact hold cell hcell
    · exact hadded cell hcell

theorem added_cell_kills_separator (functional : M →ₗ[R] R)
    (old : List M) (added : M)
    (hadded : functional added ≠ 0) :
    ¬ Annihilates functional (old ++ [added]) := by
  intro hall
  have hzero := hall added (by simp)
  exact hadded hzero

theorem annihilator_contravariant (functional : M →ₗ[R] R)
    {small large : List M} (h : ∀ cell, cell ∈ small → cell ∈ large)
    (hlarge : Annihilates functional large) :
    Annihilates functional small := by
  intro cell hcell
  exact hlarge cell (h cell hcell)

end Linear

structure TowerProfile where
  deepCells : ℕ
  finalRank : ℕ
  addressFailureStage : ℕ
  addressFillStage : ℕ

def addressTower : TowerProfile := ⟨204, 184, 89, 119⟩

theorem failure_precedes_fill :
    addressTower.addressFailureStage < addressTower.addressFillStage := by decide

theorem exact_deep_rank : addressTower.finalRank = 184 := rfl

end EnvLean.RegistryStability219

#print axioms EnvLean.RegistryStability219.spanList_mono
#print axioms EnvLean.RegistryStability219.target_membership_monotone
#print axioms EnvLean.RegistryStability219.annihilates_append_iff
#print axioms EnvLean.RegistryStability219.added_cell_kills_separator
#print axioms EnvLean.RegistryStability219.failure_precedes_fill
