import EnvLean.TypedConstruction216
import Mathlib

set_option linter.style.header false

/-! # Bounded construction synthesis and authority firewall -/

namespace EnvLean.ConstructionSynthesis218

inductive DiagramKind where
  | map | span | cospan | residualMap | cone | fibre | fold | trace
  | totalizer | commutingSquare | higherDiagram
  deriving DecidableEq, Repr

def diagramKinds : List DiagramKind :=
  [.map, .span, .cospan, .residualMap, .cone, .fibre, .fold, .trace,
   .totalizer, .commutingSquare, .higherDiagram]

theorem eleven_diagram_kinds : diagramKinds.length = 11 := rfl

inductive CandidateOutcome where
  | validatedBridge | conditionalBridge | observerAnalogy | certifiedSeparator
  | boundedResultCorrected
  deriving DecidableEq, Repr

def outcomes : List CandidateOutcome :=
  [.validatedBridge, .conditionalBridge, .observerAnalogy, .certifiedSeparator,
   .boundedResultCorrected]

theorem five_outcomes : outcomes.length = 5 := rfl

inductive Authority where
  | proposal | checkedScoped | humanAdjudicated | theorem
  deriving DecidableEq, Repr

def automaticPromotion : Authority → Authority
  | .proposal => .proposal
  | .checkedScoped => .checkedScoped
  | .humanAdjudicated => .humanAdjudicated
  | .theorem => .theorem

theorem proposal_cannot_self_promote : automaticPromotion .proposal ≠ .theorem := by
  decide

structure SynthesisCost where
  typeDefect : ℕ
  guardDebt : ℕ
  boundaryDefect : ℕ
  observerResidual : ℕ
  nativeDebt : ℕ
  complexity : ℕ
  deriving DecidableEq, Repr

def WeaklyDominates (a b : SynthesisCost) : Prop :=
  a.typeDefect ≤ b.typeDefect ∧ a.guardDebt ≤ b.guardDebt ∧
  a.boundaryDefect ≤ b.boundaryDefect ∧
  a.observerResidual ≤ b.observerResidual ∧
  a.nativeDebt ≤ b.nativeDebt ∧ a.complexity ≤ b.complexity

theorem weaklyDominates_refl (a : SynthesisCost) : WeaklyDominates a a := by
  simp [WeaklyDominates]

theorem weaklyDominates_trans {a b c : SynthesisCost}
    (hab : WeaklyDominates a b) (hbc : WeaklyDominates b c) :
    WeaklyDominates a c := by
  rcases hab with ⟨h₁, h₂, h₃, h₄, h₅, h₆⟩
  rcases hbc with ⟨k₁, k₂, k₃, k₄, k₅, k₆⟩
  exact ⟨h₁.trans k₁, h₂.trans k₂, h₃.trans k₃,
    h₄.trans k₄, h₅.trans k₅, h₆.trans k₆⟩

def shortGuarded : SynthesisCost := ⟨0, 2, 0, 0, 2, 2⟩
def longNative : SynthesisCost := ⟨0, 0, 0, 0, 0, 7⟩

theorem incomparable_routes :
    ¬ WeaklyDominates shortGuarded longNative ∧
    ¬ WeaklyDominates longNative shortGuarded := by
  norm_num [WeaklyDominates, shortGuarded, longNative]

end EnvLean.ConstructionSynthesis218

#print axioms EnvLean.ConstructionSynthesis218.eleven_diagram_kinds
#print axioms EnvLean.ConstructionSynthesis218.five_outcomes
#print axioms EnvLean.ConstructionSynthesis218.proposal_cannot_self_promote
#print axioms EnvLean.ConstructionSynthesis218.weaklyDominates_trans
#print axioms EnvLean.ConstructionSynthesis218.incomparable_routes
