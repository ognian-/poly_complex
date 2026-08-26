import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 131: typed evidence import

This module freezes a small formal kernel for the TV0 import.  Its purpose is
negative as well as positive: the three certified comparison constructors
stay inside the post-123 representation component, while the proposed
cross-lineage and target-to-target arrows remain absent data.  This is a
typed registry, not a claim that all imported views inhabit one category.
-/

namespace EnvLean.TypedVirtualComplex

/-- Components are literal lineage/scope tags, not isomorphic objects. -/
inductive Component where
  | charter
  | primaryCarrier
  | post123Atlas
  | work2Topology
  | work2Integral
  | work2Graded
deriving DecidableEq, Repr

/-- The rank namespace is part of a rank, so equal numerals do not identify
geometric, rewrite, representation, or chain-linearization levels. -/
inductive RankKind where
  | geometric
  | rewrite
  | representation
  | chainLinearization
  | plainGrading
deriving DecidableEq, Repr

structure RankRef where
  kind : RankKind
  level : Nat
deriving DecidableEq, Repr

inductive SemanticMode where
  | exactInteger
  | f2
  | integralChain
  | safeRealPartial
  | formalPresentation
  | topological
deriving DecidableEq, Repr

inductive EvidenceScope where
  | unrestricted
  | allFinite
  | boundedPanel
  | towerRelative
  | localChart
  | fixedFixture
  | finitePresentation
deriving DecidableEq, Repr

inductive Disposition where
  | proved
  | computed
  | finiteEvidence
  | conditional
  | definition
  | presentationOnly
  | screen
  | retracted
  | open_ -- `open` is a keyword.
  | refuted
deriving DecidableEq, Repr

/-- Only the three positive Work-131 comparisons are constructors. -/
inductive View where
  | safeRealSource
  | emlTarget
  | direct5Target
  | chainCoordinates
  | globularCoordinates
  | primaryCarrier
  | faceWordGroup
  | work2Topology
  | work2Integral
  | work2Graded
deriving DecidableEq, Repr

def component : View → Component
  | .safeRealSource | .emlTarget | .direct5Target
  | .chainCoordinates | .globularCoordinates | .faceWordGroup => .post123Atlas
  | .primaryCarrier => .primaryCarrier
  | .work2Topology => .work2Topology
  | .work2Integral => .work2Integral
  | .work2Graded => .work2Graded

/-- Certified arrows in the TV0 registry.  The two compiler arrows are a
cospan from the common source; no target-to-target constructor is present. -/
inductive PositiveComparison : View → View → Type where
  | sourceToEML : PositiveComparison .safeRealSource .emlTarget
  | sourceToDirect5 : PositiveComparison .safeRealSource .direct5Target
  | chainToGlobular : PositiveComparison .chainCoordinates .globularCoordinates

theorem positive_comparison_stays_in_component
    {source target : View} (_ : PositiveComparison source target) :
    component source = component target := by
  cases ‹PositiveComparison source target› <;> rfl

/-- Records of missing arrows are data (`none`), not propositions inferred
from similarly named operations. -/
def emlDirect5SyntaxArrowEvidence : Option Unit := none
def primaryWork2RealizationEvidence : Option Unit := none
def integralGradedChainMapEvidence : Option Unit := none
def faceWordCarrierLiftEvidence : Option Unit := none

theorem eml_direct5_syntax_arrow_uninhabited :
    emlDirect5SyntaxArrowEvidence = none := rfl

theorem primary_work2_realization_uninhabited :
    primaryWork2RealizationEvidence = none := rfl

theorem integral_graded_chain_map_uninhabited :
    integralGradedChainMapEvidence = none := rfl

theorem face_word_carrier_lift_uninhabited :
    faceWordCarrierLiftEvidence = none := rfl

/-- Matching numeric levels do not erase the rank namespace. -/
theorem rank_kind_separation :
    RankRef.mk .rewrite 1 ≠ RankRef.mk .representation 1 := by
  intro equality
  cases equality

end EnvLean.TypedVirtualComplex
