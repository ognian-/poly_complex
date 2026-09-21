import EnvLean.MetricShape225
import EnvLean.HarmonicReceiver225
import EnvLean.CoxeterBuilding225
import EnvLean.HaloAuthority225

set_option linter.style.header false

/-! # Theory225 selective formal kernel -/

namespace EnvLean.Theory225Kernel

structure Summary where
  works : ℕ
  phases : ℕ
  hardBenchmarkObligations : ℕ
  hardBenchmarkDischarges : ℕ
  automaticPromotions : ℕ

def summary : Summary := ⟨640, 20, 15, 0, 0⟩

theorem campaign_shape : summary.works = 640 ∧ summary.phases = 20 := by decide
theorem honest_benchmark_state :
    summary.hardBenchmarkObligations = 15 ∧ summary.hardBenchmarkDischarges = 0 := by decide
theorem promotion_firewall : summary.automaticPromotions = 0 := rfl

end EnvLean.Theory225Kernel

#print axioms EnvLean.Theory225Kernel.campaign_shape
#print axioms EnvLean.Theory225Kernel.honest_benchmark_state
#print axioms EnvLean.Theory225Kernel.promotion_firewall
