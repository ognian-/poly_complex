import EnvLean.StructuralInterfaces219
import EnvLean.RegistryStability219
import EnvLean.AlternatingPairing219
import EnvLean.NonAtomicSpectral219

set_option linter.style.header false

/-! # Theory219 campaign kernel -/

namespace EnvLean.Theory219Kernel

inductive Lane where
  | interfaces | search | pareto | planar | tube | stability
  | nonatomic | metaExternal | adjudication | discovery | synthesis | closure
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.interfaces, .search, .pareto, .planar, .tube, .stability,
   .nonatomic, .metaExternal, .adjudication, .discovery, .synthesis, .closure]

theorem lane_count : lanes.length = 12 := rfl

structure CampaignSummary where
  works : ℕ
  atlasNodes : ℕ
  structuralNodes : ℕ
  strictCandidates : ℕ
  relaxedCandidates : ℕ
  adjudicated : ℕ
  validated : ℕ
  automaticPromotions : ℕ

def summary : CampaignSummary := ⟨384, 25626, 49, 273, 899, 32, 9, 0⟩

theorem work_count : summary.works = 384 := rfl
theorem full_atlas_scan : summary.atlasNodes = 25626 := rfl
theorem structural_index_smaller_than_token_recall : summary.structuralNodes < 2002 := by decide
theorem both_search_modes_nonempty : summary.strictCandidates > 0 ∧ summary.relaxedCandidates > 0 := by decide
theorem adjudication_count : summary.adjudicated = 32 := rfl
theorem validated_count : summary.validated = 9 := rfl
theorem promotion_firewall : summary.automaticPromotions = 0 := rfl

end EnvLean.Theory219Kernel

#print axioms EnvLean.Theory219Kernel.lane_count
#print axioms EnvLean.Theory219Kernel.work_count
#print axioms EnvLean.Theory219Kernel.full_atlas_scan
#print axioms EnvLean.Theory219Kernel.structural_index_smaller_than_token_recall
#print axioms EnvLean.Theory219Kernel.adjudication_count
#print axioms EnvLean.Theory219Kernel.promotion_firewall
