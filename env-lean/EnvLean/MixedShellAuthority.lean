import Mathlib

set_option linter.style.header false

/-! # Authority and scope for mixed higher shells -/

namespace EnvLean.MixedShellAuthority

/-- These stages are intentionally distinct even when scalar observers agree. -/
inductive FillerAuthority where
  | observerCycle
  | freeAttachment
  | boundaryAdmissible
  | nativeFiller
  deriving DecidableEq, Repr

theorem observer_ne_free : FillerAuthority.observerCycle ≠ .freeAttachment := by decide
theorem free_ne_admissible : FillerAuthority.freeAttachment ≠ .boundaryAdmissible := by decide
theorem admissible_ne_native : FillerAuthority.boundaryAdmissible ≠ .nativeFiller := by decide

/-- A boundary-shape certificate has no filler-provenance field. -/
structure BoundaryShape where
  closed : Bool
  h₀ : ℕ
  h₁ : ℕ
  h₂ : ℕ
  h₃ : ℕ

def BoundaryShape.integralHomologyThreeSphere (shape : BoundaryShape) : Prop :=
  shape.closed = true ∧ shape.h₀ = 1 ∧ shape.h₁ = 0 ∧ shape.h₂ = 0 ∧ shape.h₃ = 1

/-- Native filling adds genuinely new data to a boundary-shape certificate. -/
structure NativeFill (Filler : Type*) where
  shape : BoundaryShape
  filler : Filler
  receiver : String

/-- A homology-sphere test can certify boundary admissibility but its output
type is not a native filler. -/
def boundaryAuthority (_shape : BoundaryShape) : FillerAuthority :=
  .boundaryAdmissible

theorem boundary_admissible_ne_native :
    FillerAuthority.boundaryAdmissible ≠ .nativeFiller := by decide

inductive ContextScope where
  | supportLocal
  | globalChainMap
  deriving DecidableEq, Repr

theorem local_ne_global : ContextScope.supportLocal ≠ .globalChainMap := by decide

/-- A measured context span and the complement that it does not explain. -/
structure ResidualSplit where
  totalRank : ℕ
  contextRank : ℕ
  bounded : contextRank ≤ totalRank

def ResidualSplit.primitiveComplement (split : ResidualSplit) : ℕ :=
  split.totalRank - split.contextRank

theorem primitiveComplement_positive (split : ResidualSplit)
    (proper : split.contextRank < split.totalRank) :
    0 < split.primitiveComplement := by
  simp [ResidualSplit.primitiveComplement, proper]

theorem odd_context_complement : (20 : ℕ) - 12 = 8 := by decide
theorem even_context_complement : (10 : ℕ) - 4 = 6 := by decide

/-- Once vertical fold homology is zero, a nonzero total top rank is a
horizontal obligation. -/
structure RankFiveLocalization where
  verticalH₄ : ℕ
  horizontalH₄ : ℕ
  totalH₄ : ℕ
  decomposes : totalH₄ = verticalH₄ + horizontalH₄

theorem zero_vertical_localizes (profile : RankFiveLocalization)
    (verticalZero : profile.verticalH₄ = 0) :
    profile.totalH₄ = profile.horizontalH₄ := by
  rw [profile.decomposes, verticalZero, zero_add]

end EnvLean.MixedShellAuthority

#print axioms EnvLean.MixedShellAuthority.boundary_admissible_ne_native
#print axioms EnvLean.MixedShellAuthority.local_ne_global
#print axioms EnvLean.MixedShellAuthority.primitiveComplement_positive
#print axioms EnvLean.MixedShellAuthority.odd_context_complement
#print axioms EnvLean.MixedShellAuthority.even_context_complement
#print axioms EnvLean.MixedShellAuthority.zero_vertical_localizes
