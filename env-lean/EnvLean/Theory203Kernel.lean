import EnvLean.ClaimAuthority
import EnvLean.TraceSupertraceSeparation
import EnvLean.FiniteGraphChain
import EnvLean.TwoTermMappingCone
import EnvLean.CommonSpineComparison
import EnvLean.Theory202K7TL6
import EnvLean.CyclicLaurentRepresentation
import EnvLean.CyclicCoverNaturality
import EnvLean.CyclicResultant
import EnvLean.PerfectMatching
import EnvLean.AnnularTLAction
import EnvLean.AnnularTLRotation
import EnvLean.AnnularTLNoncrossing
import EnvLean.AnnularTLGram

set_option linter.style.header false

/-!
# Theory203 formal-kernel barrel

This barrel places every Theory203 kernel in one default-build dependency.
It also records two small integration theorems: proof authority remains
separate from metadata, and exact finite separators from distinct lineages can
coexist without being identified.  The barrel does not promote the external
K7/TL6 enumeration, analytic determinant limits, or the open annular surgery
law.
-/

namespace EnvLean.Theory203Kernel

/-- The mathematical lanes whose reusable algebraic cores entered the Lean
kernel in Theory203. -/
inductive Lane where
  | authority
  | trace
  | graphCone
  | cyclicCover
  | resultant
  | annularMatching
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.authority, .trace, .graphCone, .cyclicCover, .resultant, .annularMatching]

theorem lanes_length : lanes.length = 6 :=
  rfl

/-- Authority typing and trace separation coexist as kernel theorems: an
external receipt has no universal eliminator, while the concrete faithful
positive trace differs from parity supertrace. -/
theorem authority_trace_bundle :
    (¬ (∀ P : Prop, ClaimAuthority.ExternalExactReceipt P → P)) ∧
      TraceSupertraceSeparation.pairFaithfulPositiveTrace.toAddMonoidHom ≠
        TraceSupertraceSeparation.pairSupertrace := by
  exact ⟨ClaimAuthority.no_universal_external_exact_promotion,
    TraceSupertraceSeparation.faithful_positive_trace_ne_supertrace⟩

/-- Two finite hostile controls from different lanes remain simultaneously
available: exact resultant orientation matters, and a graph one-skeleton is
not definitionally the missing tube two-cell stage. -/
theorem finite_scope_bundle :
    Matrix.det
        (CyclicLaurentRepresentation.cyclicPolynomialRep ℤ 3
          (Polynomial.X - Polynomial.C 2)) = -7 ∧
      Theory202K7TL6.ComparisonStage.graphOneSkeleton ≠
        Theory202K7TL6.ComparisonStage.tubeTwoCellLift := by
  exact ⟨CyclicResultant.cyclic_three_X_sub_two_det,
    Theory202K7TL6.graph_stage_ne_tube_two_cell_stage⟩

end EnvLean.Theory203Kernel

#print axioms EnvLean.Theory203Kernel.authority_trace_bundle
#print axioms EnvLean.Theory203Kernel.finite_scope_bundle
