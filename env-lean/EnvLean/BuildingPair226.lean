import Mathlib

set_option linter.style.header false

/-! # Graph-pair rank arithmetic for the Theory226 thick B2 client -/

namespace EnvLean.BuildingPair226

def connectedGraphCycleRank (edges vertices : ℤ) : ℤ := edges - vertices + 1

theorem graph_pair_rank_formula (eX vX eA vA : ℤ) :
    connectedGraphCycleRank eX vX - connectedGraphCycleRank eA vA =
      (eX - vX) - (eA - vA) := by
  simp [connectedGraphCycleRank]

theorem W2_building_cycle_rank : connectedGraphCycleRank 45 30 = 16 := by
  norm_num [connectedGraphCycleRank]

theorem W2_apartment_cycle_rank : connectedGraphCycleRank 8 8 = 1 := by
  norm_num [connectedGraphCycleRank]

theorem W2_relative_cycle_rank :
    connectedGraphCycleRank 45 30 - connectedGraphCycleRank 8 8 = 15 := by
  norm_num [connectedGraphCycleRank]

theorem normalizer_character_dimension : 2 * 8 - 1 = 15 := by
  norm_num

end EnvLean.BuildingPair226

#print axioms EnvLean.BuildingPair226.graph_pair_rank_formula
#print axioms EnvLean.BuildingPair226.W2_relative_cycle_rank
#print axioms EnvLean.BuildingPair226.normalizer_character_dimension
