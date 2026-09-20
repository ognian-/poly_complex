import EnvLean.RelativeRankFive
import EnvLean.MellinPacket

set_option linter.style.header false

/-! # Theory213 synthesis kernel -/

namespace EnvLean.Theory213Kernel

inductive Lane where
  | relativeRankFive
  | thetaTetrahedron
  | mellinPacket
  | contourTransfer
  | residueJet
  | mellinConvolution
  | traceSpectral
  | guardedPropagation
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.relativeRankFive, .thetaTetrahedron, .mellinPacket, .contourTransfer,
    .residueJet, .mellinConvolution, .traceSpectral, .guardedPropagation]

theorem lanes_length : lanes.length = 8 := rfl

inductive ClaimAuthority where
  | kernelChecked
  | finiteExact
  | numerical
  | sourceScoped
  | proposal
  | open
  deriving DecidableEq, Repr

theorem exact_ne_numerical :
    ClaimAuthority.finiteExact ≠ .numerical := by decide

theorem source_ne_kernel :
    ClaimAuthority.sourceScoped ≠ .kernelChecked := by decide

theorem proposal_ne_exact :
    ClaimAuthority.proposal ≠ .finiteExact := by decide

structure RankFiveSummary where
  tl6Cells : ℕ
  tl6Rank : ℕ
  tl6H₄ : ℕ
  tl6H₅ : ℕ
  tl7Cells : ℕ
  tl7Rank : ℕ
  tl7H₄ : ℕ
  tl7H₅ : ℕ

def rankFive : RankFiveSummary := ⟨14, 14, 8, 0, 376, 340, 12, 36⟩

theorem tl6_rank_le_cells : rankFive.tl6Rank ≤ rankFive.tl6Cells := by decide
theorem tl7_rank_le_cells : rankFive.tl7Rank ≤ rankFive.tl7Cells := by decide
theorem tl7_dependency_count : rankFive.tl7Cells - rankFive.tl7Rank = 36 := by decide

structure PacketPilotSummary where
  exponentialPoints : ℕ
  mittagLefflerPoints : ℕ
  heatAtomPoints : ℕ
  zetaPoints : ℕ
  typedCoordinates : ℕ
  adapters : ℕ

def pilots : PacketPilotSummary := ⟨4, 3, 9, 3, 20, 10⟩

theorem pilot_total :
    pilots.exponentialPoints + pilots.mittagLefflerPoints +
      pilots.heatAtomPoints + pilots.zetaPoints = 19 := by decide

theorem coordinate_adapter_counts :
    pilots.typedCoordinates = 20 ∧ pilots.adapters = 10 := by decide

/-- A search proposal never changes proof authority by itself. -/
def searchResultAuthority : ClaimAuthority := .proposal

theorem search_does_not_promote :
    searchResultAuthority ≠ .finiteExact := by decide

end EnvLean.Theory213Kernel

#print axioms EnvLean.Theory213Kernel.lanes_length
#print axioms EnvLean.Theory213Kernel.exact_ne_numerical
#print axioms EnvLean.Theory213Kernel.source_ne_kernel
#print axioms EnvLean.Theory213Kernel.proposal_ne_exact
#print axioms EnvLean.Theory213Kernel.tl6_rank_le_cells
#print axioms EnvLean.Theory213Kernel.tl7_rank_le_cells
#print axioms EnvLean.Theory213Kernel.tl7_dependency_count
#print axioms EnvLean.Theory213Kernel.pilot_total
#print axioms EnvLean.Theory213Kernel.coordinate_adapter_counts
#print axioms EnvLean.Theory213Kernel.search_does_not_promote
