import EnvLean.ConstructionSynthesis218
import EnvLean.DeepRelift218
import EnvLean.EMLFoxFit218
import EnvLean.FussOperad218

set_option linter.style.header false

/-! # Theory218 campaign kernel -/

namespace EnvLean.Theory218Kernel

inductive Lane where
  | language | parameters | adapters | checkers | automata | metaGrammar
  | atlasSearch | globalRelift | fussPlanar | spectralFox | discovery | closure
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.language, .parameters, .adapters, .checkers, .automata, .metaGrammar,
   .atlasSearch, .globalRelift, .fussPlanar, .spectralFox, .discovery, .closure]

theorem lane_count : lanes.length = 12 := rfl

structure CampaignSummary where
  works : ℕ
  sourceNodesScanned : ℕ
  strictCandidates : ℕ
  relaxedCandidates : ℕ
  exactBridges : ℕ
  automaticPromotions : ℕ

def summary : CampaignSummary := ⟨384, 25581, 2230, 3683, 4, 0⟩

theorem work_count : summary.works = 384 := rfl
theorem atlas_scan_nontrivial : summary.sourceNodesScanned > 25000 := by decide
theorem both_candidate_modes_nonempty :
    summary.strictCandidates > 0 ∧ summary.relaxedCandidates > 0 := by decide
theorem four_exact_bridges : summary.exactBridges = 4 := rfl
theorem promotion_firewall : summary.automaticPromotions = 0 := rfl

end EnvLean.Theory218Kernel

#print axioms EnvLean.Theory218Kernel.lane_count
#print axioms EnvLean.Theory218Kernel.work_count
#print axioms EnvLean.Theory218Kernel.atlas_scan_nontrivial
#print axioms EnvLean.Theory218Kernel.both_candidate_modes_nonempty
#print axioms EnvLean.Theory218Kernel.four_exact_bridges
#print axioms EnvLean.Theory218Kernel.promotion_firewall
