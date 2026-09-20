import EnvLean.ContextThetaDiamond
import EnvLean.FoxTailBound
import EnvLean.PlanarTraceSpectral

set_option linter.style.header false

/-! # Theory215 synthesis kernel -/

namespace EnvLean.Theory215Kernel

inductive Lane where
  | contextualH4
  | highRankRecursion
  | FoxAnalytic
  | TLJCatalan
  | pointedTube
  | JonesDualObserver
  | guardedPropagation
  | publication
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.contextualH4, .highRankRecursion, .FoxAnalytic, .TLJCatalan,
    .pointedTube, .JonesDualObserver, .guardedPropagation, .publication]

theorem lanes_length : lanes.length = 8 := rfl

inductive ClaimAuthority where
  | kernelChecked
  | nativeExact
  | exactClient
  | analyticBound
  | numerical
  | sourceScoped
  | proposal
  | open
  deriving DecidableEq, Repr

theorem source_ne_native : ClaimAuthority.sourceScoped ≠ .nativeExact := by decide
theorem numerical_ne_bound : ClaimAuthority.numerical ≠ .analyticBound := by decide
theorem proposal_ne_exact : ClaimAuthority.proposal ≠ .exactClient := by decide

structure CampaignSummary where
  oldH4 : ℕ
  nativeH4Fillers : ℕ
  newH4 : ℕ
  globalShells : ℕ
  relativeOnly : ℕ
  MarkovKernel : ℕ
  phases : ℕ

def summary : CampaignSummary := ⟨12, 5, 7, 4, 3, 4, 8⟩

theorem H4_arithmetic : summary.oldH4 - summary.nativeH4Fillers = summary.newH4 := by decide
theorem residual_partition : summary.nativeH4Fillers + summary.globalShells + summary.relativeOnly = 12 := by decide
theorem phase_count : summary.phases = 8 := rfl
theorem Markov_kernel_four : summary.MarkovKernel = 4 := rfl

def searchAuthority : ClaimAuthority := .proposal
theorem search_does_not_promote : searchAuthority ≠ .nativeExact := by decide

end EnvLean.Theory215Kernel

#print axioms EnvLean.Theory215Kernel.lanes_length
#print axioms EnvLean.Theory215Kernel.source_ne_native
#print axioms EnvLean.Theory215Kernel.numerical_ne_bound
#print axioms EnvLean.Theory215Kernel.proposal_ne_exact
#print axioms EnvLean.Theory215Kernel.H4_arithmetic
#print axioms EnvLean.Theory215Kernel.residual_partition
#print axioms EnvLean.Theory215Kernel.phase_count
#print axioms EnvLean.Theory215Kernel.Markov_kernel_four
#print axioms EnvLean.Theory215Kernel.search_does_not_promote
