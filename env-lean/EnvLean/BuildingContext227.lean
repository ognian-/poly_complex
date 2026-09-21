import Mathlib

set_option linter.style.header false

/-! # Graph and bounded-context arithmetic for Theory227 -/

namespace EnvLean.BuildingContext227

def connectedGraphCycleRank (edges vertices : ℤ) : ℤ := edges - vertices + 1

theorem W33_cycle_rank : connectedGraphCycleRank 160 80 = 81 := by
  norm_num [connectedGraphCycleRank]

theorem apartment_cycle_rank : connectedGraphCycleRank 8 8 = 1 := by
  norm_num [connectedGraphCycleRank]

theorem W33_relative_rank :
    connectedGraphCycleRank 160 80 - connectedGraphCycleRank 8 8 = 80 := by
  norm_num [connectedGraphCycleRank]

theorem normalizer_extension_order : (4 : ℕ) * 8 = 32 := by norm_num

structure ContextCompletionProfile where
  contextualEdges : ℕ
  residualPeaks : ℕ
  newEdges : ℕ
  finalPeaks : ℕ
  semanticClasses : ℕ
  recoveredClasses : ℕ

def oneContext : ContextCompletionProfile := ⟨638, 102, 88, 0, 500, 114⟩

theorem one_context_closes_bounded_peaks :
    oneContext.residualPeaks > 0 ∧ oneContext.newEdges = 88 ∧
    oneContext.finalPeaks = 0 := by decide

theorem one_context_not_semantically_complete :
    oneContext.recoveredClasses < oneContext.semanticClasses := by decide

end EnvLean.BuildingContext227

#print axioms EnvLean.BuildingContext227.W33_relative_rank
#print axioms EnvLean.BuildingContext227.one_context_closes_bounded_peaks
#print axioms EnvLean.BuildingContext227.one_context_not_semantically_complete
