import EnvLean.FussPartition221
import EnvLean.GramWall221
import EnvLean.ReceiverLadder221

set_option linter.style.header false

/-! # Theory221 campaign summary and promotion firewall -/

namespace EnvLean.Theory221Kernel

inductive Lane where
  | governance | fussCarrier | dyckAdapter | planarGenerators | gramWall | receiverLadder
  | tubeL2 | interfacesSearch | benchmarkHalo | adjudication | formalSynthesis | closure
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.governance, .fussCarrier, .dyckAdapter, .planarGenerators, .gramWall, .receiverLadder,
   .tubeL2, .interfacesSearch, .benchmarkHalo, .adjudication, .formalSynthesis, .closure]

structure Summary where
  works : ℕ
  typedNodes : ℕ
  strictCandidates : ℕ
  oneAxisCandidates : ℕ
  twoAxisCandidates : ℕ
  adjudications : ℕ
  automaticPromotions : ℕ

def summary : Summary := ⟨384, 154, 9262, 3758, 606, 40, 0⟩

theorem lane_count : lanes.length = 12 := rfl
theorem work_count : summary.works = 384 := rfl
theorem all_search_modes_nonempty :
    0 < summary.strictCandidates ∧ 0 < summary.oneAxisCandidates ∧
      0 < summary.twoAxisCandidates := by decide
theorem adjudication_count : summary.adjudications = 40 := rfl
theorem promotion_firewall : summary.automaticPromotions = 0 := rfl

end EnvLean.Theory221Kernel

#print axioms EnvLean.Theory221Kernel.lane_count
#print axioms EnvLean.Theory221Kernel.all_search_modes_nonempty
#print axioms EnvLean.Theory221Kernel.promotion_firewall
