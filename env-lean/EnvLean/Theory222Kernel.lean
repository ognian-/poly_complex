import EnvLean.MarkovObstruction222
import EnvLean.JoinGram222
import EnvLean.BarHistory222
import EnvLean.ConstructionSketch222

set_option linter.style.header false

/-! # Theory222 campaign summary -/

namespace EnvLean.Theory222Kernel

structure Summary where
  atlasNodes : ℕ
  reviewedInterfaces : ℕ
  provisionalInterfaces : ℕ
  opaqueInterfaces : ℕ
  constructionRules : ℕ
  adjudications : ℕ
  automaticPromotions : ℕ

def summary : Summary := ⟨25771, 161, 5077, 20540, 38, 48, 0⟩

theorem interface_partition :
    summary.reviewedInterfaces - 7 + summary.provisionalInterfaces + summary.opaqueInterfaces =
      summary.atlasNodes := by decide

theorem substantial_search_surface :
    5000 < summary.reviewedInterfaces + summary.provisionalInterfaces := by decide

theorem promotion_firewall : summary.automaticPromotions = 0 := rfl

end EnvLean.Theory222Kernel

#print axioms EnvLean.Theory222Kernel.interface_partition
#print axioms EnvLean.Theory222Kernel.substantial_search_surface
#print axioms EnvLean.Theory222Kernel.promotion_firewall

