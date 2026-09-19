import EnvLean.CatalanRotation
import EnvLean.KauffmanCocycle
import EnvLean.ComparisonAuthority

set_option linter.style.header false

/-! # Theory208 all-n comparison kernel barrel -/

namespace EnvLean.Theory208Kernel

inductive Lane where
  | catalanSource
  | rotationTransport
  | loopCocycle
  | barReceiver
  | comparisonAuthority
  | adaptiveSearch
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.catalanSource, .rotationTransport, .loopCocycle,
    .barReceiver, .comparisonAuthority, .adaptiveSearch]

theorem lanes_length : lanes.length = 6 := rfl

theorem five_leaf_connectivity (left right : CatalanRotation.Tree)
    (sameSize : CatalanRotation.internal left = CatalanRotation.internal right) :
    CatalanRotation.AssocEq left right :=
  CatalanRotation.any_two_connect sameSize

theorem authority_separation :
    ComparisonAuthority.Authority.abstractSource ≠ .targetRealized ∧
    ComparisonAuthority.Authority.sourceNative ≠ .comparisonEquivalent ∧
    ComparisonAuthority.Authority.targetRealized ≠ .comparisonEquivalent := by
  exact ⟨ComparisonAuthority.abstract_ne_target,
    ComparisonAuthority.sourceNative_ne_comparison,
    ComparisonAuthority.targetRealized_ne_comparison⟩

end EnvLean.Theory208Kernel

#print axioms EnvLean.Theory208Kernel.five_leaf_connectivity
#print axioms EnvLean.Theory208Kernel.authority_separation
