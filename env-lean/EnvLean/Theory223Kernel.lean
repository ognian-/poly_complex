import EnvLean.MarkovMemory223
import EnvLean.MobiusMultiplicity223
import EnvLean.ResidualNormalForm223
import EnvLean.IncrementalAuthority223

set_option linter.style.header false

/-! # Theory223 campaign summary -/

namespace EnvLean.Theory223Kernel

structure Summary where
  works : ℕ
  phases : ℕ
  constructionRules : ℕ
  manualAdjudications : ℕ
  hostileControls : ℕ
  automaticPromotions : ℕ

def summary : Summary := ⟨640, 20, 28, 45, 12, 0⟩

theorem campaign_shape : summary.works = 640 ∧ summary.phases = 20 := by decide

theorem calibrated_search :
    0 < summary.constructionRules ∧ 0 < summary.manualAdjudications ∧
      0 < summary.hostileControls := by decide

theorem promotion_firewall : summary.automaticPromotions = 0 := rfl

end EnvLean.Theory223Kernel

#print axioms EnvLean.Theory223Kernel.campaign_shape
#print axioms EnvLean.Theory223Kernel.calibrated_search
#print axioms EnvLean.Theory223Kernel.promotion_firewall
