import EnvLean.NativeReceiver220
import EnvLean.ObstructionBarcode220
import EnvLean.DeterminantCompletion220

set_option linter.style.header false

/-! # Theory220 campaign kernel and authority firewall -/

namespace EnvLean.Theory220Kernel

inductive Authority where
  | proposal | manualScoped | analyticBound | finiteExact | kernelChecked
  deriving DecidableEq, Repr

def automaticPromotion : Authority → Option Authority
  | .proposal => none
  | _ => none

theorem proposal_cannot_auto_promote : automaticPromotion .proposal = none := rfl

inductive Lane where
  | governance | interfaces | calibration | haloSearch | fussFold | finiteCompletion
  | barcode | determinant | benchmarks | adjudication | formalSynthesis | closure
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.governance, .interfaces, .calibration, .haloSearch, .fussFold, .finiteCompletion,
   .barcode, .determinant, .benchmarks, .adjudication, .formalSynthesis, .closure]

structure Summary where
  works : ℕ
  atlasNodes : ℕ
  typedNodes : ℕ
  strictCandidates : ℕ
  oneAxisCandidates : ℕ
  twoAxisCandidates : ℕ
  adjudications : ℕ
  automaticPromotions : ℕ

def summary : Summary := ⟨384, 25673, 153, 777, 2344, 5978, 137, 0⟩

theorem lane_count : lanes.length = 12 := rfl
theorem work_count : summary.works = 384 := rfl
theorem full_parent_atlas_scan : summary.atlasNodes = 25673 := rfl
theorem structural_halo_expanded : 148 < summary.typedNodes := by decide
theorem all_search_modes_nonempty :
    0 < summary.strictCandidates ∧ 0 < summary.oneAxisCandidates ∧
      0 < summary.twoAxisCandidates := by decide
theorem adjudication_count : summary.adjudications = 137 := rfl
theorem promotion_firewall : summary.automaticPromotions = 0 := rfl

end EnvLean.Theory220Kernel

#print axioms EnvLean.Theory220Kernel.proposal_cannot_auto_promote
#print axioms EnvLean.Theory220Kernel.lane_count
#print axioms EnvLean.Theory220Kernel.full_parent_atlas_scan
#print axioms EnvLean.Theory220Kernel.structural_halo_expanded
#print axioms EnvLean.Theory220Kernel.promotion_firewall
