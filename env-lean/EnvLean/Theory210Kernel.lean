import EnvLean.RelativeGreenHomology
import EnvLean.CapStableCocycle

set_option linter.style.header false

/-! # Theory210 Green/Rees and cap-stable comparison kernel -/

namespace EnvLean.Theory210Kernel

/-- Strict path-choice coherence is stronger than the degree-two comparison:
it additionally asks for the degree-three defect to be killed by native
rank-four structure. -/
structure CoherenceScope where
  h2Comparison : Prop
  h3DefectKilled : Prop
  nativeRankFourCompletion : Prop

def CoherenceScope.strict (scope : CoherenceScope) : Prop :=
  scope.h2Comparison ∧ scope.h3DefectKilled ∧ scope.nativeRankFourCompletion

theorem strict_has_h2 (scope : CoherenceScope) (strict : scope.strict) :
    scope.h2Comparison := strict.1

theorem strict_has_rank_four_completion (scope : CoherenceScope)
    (strict : scope.strict) : scope.nativeRankFourCompletion := strict.2.2

/-- A successful H2 comparison does not logically manufacture higher cells. -/
theorem h2_does_not_force_strict :
    ∃ scope : CoherenceScope, scope.h2Comparison ∧ ¬ scope.strict := by
  let scope : CoherenceScope := {
    h2Comparison := (0 = 0)
    h3DefectKilled := (0 = 1)
    nativeRankFourCompletion := (0 = 1)
  }
  refine ⟨scope, rfl, ?_⟩
  intro strict
  have impossible : (0 : Nat) = 1 := strict.2.1
  omega

/-- Authority levels used by Theory210 cannot be promoted by matching data. -/
inductive Authority where
  | finiteIntegral
  | sourceStructural
  | conditionalAllRank
  | conjecturalMatching
  deriving DecidableEq, Repr

theorem finite_ne_conditional : Authority.finiteIntegral ≠ .conditionalAllRank := by decide

theorem structural_ne_matching : Authority.sourceStructural ≠ .conjecturalMatching := by decide

theorem conditional_ne_matching : Authority.conditionalAllRank ≠ .conjecturalMatching := by decide

/-- Updated comparison contract: finite generation/nonvanishing and all-rank
propagation are different fields, as is strict higher coherence. -/
structure ComparisonContract where
  addressTransport : Prop
  finiteGeneration : Prop
  finiteNonvanishing : Prop
  capNaturality : Prop
  allRankUnitMatching : Prop
  strictHigherCoherence : Prop

def ComparisonContract.finiteClosed (contract : ComparisonContract) : Prop :=
  contract.addressTransport ∧ contract.finiteGeneration ∧
    contract.finiteNonvanishing ∧ contract.capNaturality

def ComparisonContract.allRankClosed (contract : ComparisonContract) : Prop :=
  contract.finiteClosed ∧ contract.allRankUnitMatching

def ComparisonContract.strictlyClosed (contract : ComparisonContract) : Prop :=
  contract.allRankClosed ∧ contract.strictHigherCoherence

theorem strict_closure_has_all_rank (contract : ComparisonContract)
    (closed : contract.strictlyClosed) : contract.allRankClosed := closed.1

theorem all_rank_closure_has_finite (contract : ComparisonContract)
    (closed : contract.allRankClosed) : contract.finiteClosed := closed.1

inductive Lane where
  | GreenRees
  | oneSidedFactor
  | collisionFold
  | integralMorse
  | relativeCocycle
  | capTower
  | higherCompletion
  | guardedPropagation
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.GreenRees, .oneSidedFactor, .collisionFold, .integralMorse,
    .relativeCocycle, .capTower, .higherCompletion, .guardedPropagation]

theorem lanes_length : lanes.length = 8 := rfl

end EnvLean.Theory210Kernel

#print axioms EnvLean.Theory210Kernel.h2_does_not_force_strict
#print axioms EnvLean.Theory210Kernel.finite_ne_conditional
#print axioms EnvLean.Theory210Kernel.strict_closure_has_all_rank
#print axioms EnvLean.Theory210Kernel.lanes_length
