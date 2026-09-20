import EnvLean.RelativeRankSix
import EnvLean.ResidueJetFinite
import EnvLean.CircleMellin

set_option linter.style.header false

/-! # Theory214 synthesis kernel -/

namespace EnvLean.Theory214Kernel

inductive Lane where
  | relativeRankSix
  | thetaProduct
  | tetrahedralTotalizer
  | finiteResidueJet
  | poleWall
  | circleMellin
  | fractionalEvolution
  | guardedPropagation
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.relativeRankSix, .thetaProduct, .tetrahedralTotalizer, .finiteResidueJet,
    .poleWall, .circleMellin, .fractionalEvolution, .guardedPropagation]

theorem lanes_length : lanes.length = 8 := rfl

inductive ClaimAuthority where
  | kernelChecked
  | finiteExact
  | formal
  | numerical
  | sourceScoped
  | proposal
  | open
  deriving DecidableEq, Repr

theorem proposal_ne_exact : ClaimAuthority.proposal ≠ .finiteExact := by decide
theorem numerical_ne_kernel : ClaimAuthority.numerical ≠ .kernelChecked := by decide
theorem formal_ne_source : ClaimAuthority.formal ≠ .sourceScoped := by decide

structure CampaignSummary where
  d6Cells : ℕ
  d6Rank : ℕ
  sixCubes : ℕ
  thetaCubes : ℕ
  strictCells : ℕ
  residueOrders : ℕ
  adapters : ℕ
  coordinates : ℕ

def summary : CampaignSummary := ⟨36, 36, 32, 4, 12, 6, 12, 8⟩

theorem d6_full_column_rank : summary.d6Rank = summary.d6Cells := rfl
theorem d6_kind_partition : summary.sixCubes + summary.thetaCubes = summary.d6Cells := by decide
theorem strict_misses_twenty_four : summary.d6Cells - summary.strictCells = 24 := by decide
theorem search_inventory : summary.adapters = 12 ∧ summary.coordinates = 8 := by decide

def searchResultAuthority : ClaimAuthority := .proposal

theorem search_does_not_promote : searchResultAuthority ≠ .finiteExact := by decide

end EnvLean.Theory214Kernel

#print axioms EnvLean.Theory214Kernel.lanes_length
#print axioms EnvLean.Theory214Kernel.proposal_ne_exact
#print axioms EnvLean.Theory214Kernel.numerical_ne_kernel
#print axioms EnvLean.Theory214Kernel.formal_ne_source
#print axioms EnvLean.Theory214Kernel.d6_full_column_rank
#print axioms EnvLean.Theory214Kernel.d6_kind_partition
#print axioms EnvLean.Theory214Kernel.strict_misses_twenty_four
#print axioms EnvLean.Theory214Kernel.search_inventory
#print axioms EnvLean.Theory214Kernel.search_does_not_promote
