import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Typed composition core for the finite adapter atlas

This file formalizes only the structure used in Work 154: arrows carry literal
source and target objects, composition requires equality of the middle object,
sector preservation survives composition, and ordinary function composition
is associative.  Concrete controls retain the P4 connecting class, the root
deck shift, and the fact that an equality certificate does not inhabit an
independently empty higher-cell type.
-/

namespace EnvLean.ComposedAdapterAtlas

inductive Sector where
  | p4
  | root
  | factor
  | coefficient
  | branching
  deriving DecidableEq, Repr

inductive AtlasObj where
  | p4Fine | p4Coarse | p4Neutral
  | rootMinusRelation | rootMinusCover | rootMinusEml
  | rootPlusRelation | rootPlusCover | rootPlusEml
  | factorFactored | factorShared | factorCopy | factorBoundary
  | coefficientWork2 | coefficientCurrent | coefficientCommon
  | branchPath | branchTerminals | branchHull
  deriving DecidableEq, Repr

def objectSector : AtlasObj → Sector
  | .p4Fine | .p4Coarse | .p4Neutral => .p4
  | .rootMinusRelation | .rootMinusCover | .rootMinusEml
  | .rootPlusRelation | .rootPlusCover | .rootPlusEml => .root
  | .factorFactored | .factorShared | .factorCopy | .factorBoundary => .factor
  | .coefficientWork2 | .coefficientCurrent | .coefficientCommon => .coefficient
  | .branchPath | .branchTerminals | .branchHull => .branching

/-- An atlas arrow retains its literal endpoints and evidence that it stays in
one declared sector. -/
structure TypedArrow where
  source : AtlasObj
  target : AtlasObj
  sectorPreserved : objectSector source = objectSector target

def Composable (first second : TypedArrow) : Prop :=
  first.target = second.source

def TypedArrow.comp
    (first second : TypedArrow) (middle : Composable first second) : TypedArrow where
  source := first.source
  target := second.target
  sectorPreserved := by
    calc
      objectSector first.source = objectSector first.target := first.sectorPreserved
      _ = objectSector second.source := congrArg objectSector middle
      _ = objectSector second.target := second.sectorPreserved

theorem composable_sector_agreement
    (first second : TypedArrow) (middle : Composable first second) :
    objectSector first.source = objectSector second.target :=
  (TypedArrow.comp first second middle).sectorPreserved

def p4FineCoarse : TypedArrow :=
  ⟨.p4Fine, .p4Coarse, rfl⟩

def p4CoarseNeutral : TypedArrow :=
  ⟨.p4Coarse, .p4Neutral, rfl⟩

def rootMinusRelationCover : TypedArrow :=
  ⟨.rootMinusRelation, .rootMinusCover, rfl⟩

def rootMinusCoverEml : TypedArrow :=
  ⟨.rootMinusCover, .rootMinusEml, rfl⟩

def factorFactoredShared : TypedArrow :=
  ⟨.factorFactored, .factorShared, rfl⟩

def factorSharedCopy : TypedArrow :=
  ⟨.factorShared, .factorCopy, rfl⟩

def factorCopyBoundary : TypedArrow :=
  ⟨.factorCopy, .factorBoundary, rfl⟩

def branchPathTerminals : TypedArrow :=
  ⟨.branchPath, .branchTerminals, rfl⟩

def branchTerminalsHull : TypedArrow :=
  ⟨.branchTerminals, .branchHull, rfl⟩

theorem p4_pair_composable :
    Composable p4FineCoarse p4CoarseNeutral := rfl

theorem root_pair_composable :
    Composable rootMinusRelationCover rootMinusCoverEml := rfl

theorem factor_triple_interfaces :
    Composable factorFactoredShared factorSharedCopy ∧
      Composable factorSharedCopy factorCopyBoundary := by
  exact ⟨rfl, rfl⟩

theorem branching_pair_composable :
    Composable branchPathTerminals branchTerminalsHull := rfl

/-- A representative cross-sector ordered pair is rejected by literal middle
types rather than coerced through a common vocabulary. -/
theorem p4_root_cross_pair_not_composable :
    ¬ Composable p4FineCoarse rootMinusRelationCover := by
  simp [Composable, p4FineCoarse, rootMinusRelationCover]

/-! ## Semantic maps and associativity -/

def compose {A B C : Type*} (first : A → B) (second : B → C) : A → C :=
  fun value => second (first value)

theorem compose_assoc
    {A B C D : Type*} (first : A → B) (second : B → C) (third : C → D) :
    compose (compose first second) third = compose first (compose second third) := by
  rfl

theorem composite_eq_direct_of_pointwise
    {A B C : Type*} (first : A → B) (second : B → C) (direct : A → C)
    (witness : ∀ value, second (first value) = direct value) :
    compose first second = direct := by
  funext value
  exact witness value

def factorStep₁ : Fin 27 → Fin 27 := id
def factorStep₂ : Fin 27 → Fin 27 := id
def factorStep₃ : Fin 27 → Fin 27 := id
def factorDirect : Fin 27 → Fin 27 := id

theorem factor_three_step_left_equals_direct :
    compose (compose factorStep₁ factorStep₂) factorStep₃ = factorDirect := by
  rfl

theorem factor_three_step_right_equals_direct :
    compose factorStep₁ (compose factorStep₂ factorStep₃) = factorDirect := by
  rfl

/-! ## Frozen structural controls -/

/-- The nonzero order-two class remains nonzero under the identity target
vertical map in the P4 naturality square. -/
theorem connectingClassTransport_nonzero :
    id (1 : Fin 2) = 1 ∧ id (1 : Fin 2) ≠ 0 := by
  decide

def deckShift (sheet : Fin 2) : Fin 2 := sheet + 1

theorem deckShift_nontrivial : deckShift 0 = 1 := by
  decide

theorem deckShift_involutive (sheet : Fin 2) :
    deckShift (deckShift sheet) = sheet := by
  fin_cases sheet <;> decide

/-- Equality certificates are not silently promoted to semantic comparison
cells.  The declared cell type is independently empty. -/
inductive SemanticComparisonCell : Type

theorem noSemanticComparisonCell : IsEmpty SemanticComparisonCell :=
  ⟨fun cell => nomatch cell⟩

theorem equality_does_not_supply_comparison_cell
    {A : Type*} {left right : A} (_equal : left = right) :
    IsEmpty SemanticComparisonCell :=
  noSemanticComparisonCell

end EnvLean.ComposedAdapterAtlas
