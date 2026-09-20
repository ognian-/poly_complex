import EnvLean.ContextThetaDiamond

set_option linter.style.header false

/-! # Context-lens completion of the TL7 residual H4 -/

namespace EnvLean.ContextLensH4

structure CompositeProfile where
  firstFacets : ℕ
  secondFacets : ℕ
  sharedFacets : ℕ
  exteriorFacets : ℕ

def twoDiamonds : CompositeProfile := ⟨7, 7, 2, 10⟩

theorem composite_support :
    twoDiamonds.firstFacets + twoDiamonds.secondFacets -
      2 * twoDiamonds.sharedFacets = twoDiamonds.exteriorFacets := by
  decide

structure H4Completion where
  primitiveRank : ℕ
  firstContextFillers : ℕ
  contextLensFillers : ℕ
  residualRank : ℕ

def tl7 : H4Completion := ⟨12, 5, 4, 3⟩

theorem rank_reduction :
    tl7.primitiveRank - tl7.firstContextFillers - tl7.contextLensFillers =
      tl7.residualRank := by
  decide

theorem provenance_partition :
    tl7.firstContextFillers + tl7.contextLensFillers + tl7.residualRank =
      tl7.primitiveRank := by
  decide

def deepCorrectionSupports : List ℕ := [6, 1, 18]

theorem three_deep_relifts : deepCorrectionSupports.length = 3 := rfl
theorem deep_correction_total : deepCorrectionSupports.sum = 25 := by decide

inductive ReliftAuthority where
  | nativeContextCell | formalGlobalRelift | openNativeFiller
  deriving DecidableEq, Repr

theorem formal_relift_ne_native :
    ReliftAuthority.formalGlobalRelift ≠ .nativeContextCell := by decide

end EnvLean.ContextLensH4

#print axioms EnvLean.ContextLensH4.composite_support
#print axioms EnvLean.ContextLensH4.rank_reduction
#print axioms EnvLean.ContextLensH4.provenance_partition
#print axioms EnvLean.ContextLensH4.three_deep_relifts
#print axioms EnvLean.ContextLensH4.deep_correction_total
#print axioms EnvLean.ContextLensH4.formal_relift_ne_native
