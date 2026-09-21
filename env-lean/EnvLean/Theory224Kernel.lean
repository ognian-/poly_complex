import EnvLean.RelativeBoundary224
import EnvLean.PlanarCorner224
import EnvLean.CoxeterPositivity224
import EnvLean.HaloAuthority224

set_option linter.style.header false

/-! # Theory224 selective formal kernel -/

namespace EnvLean.Theory224Kernel

structure Summary where
  works : ℕ
  phases : ℕ
  hardBenchmarkObligations : ℕ
  hardBenchmarkDischarges : ℕ
  deepLanes : ℕ
  automaticPromotions : ℕ

def summary : Summary := ⟨640, 20, 15, 0, 2, 0⟩

theorem campaign_shape : summary.works = 640 ∧ summary.phases = 20 := by decide
theorem honest_benchmark_state :
    summary.hardBenchmarkObligations = 15 ∧ summary.hardBenchmarkDischarges = 0 := by decide
theorem bounded_deep_lanes : summary.deepLanes ≤ 2 := by decide
theorem promotion_firewall : summary.automaticPromotions = 0 := rfl

end EnvLean.Theory224Kernel

#print axioms EnvLean.Theory224Kernel.campaign_shape
#print axioms EnvLean.Theory224Kernel.honest_benchmark_state
#print axioms EnvLean.Theory224Kernel.promotion_firewall
