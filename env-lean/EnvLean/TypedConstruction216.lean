import Mathlib

set_option linter.style.header false

/-! # Typed construction language and Pareto bookkeeping -/

namespace EnvLean.TypedConstruction216

inductive Shape where
  | map | span | cospan | residualMap | cone | fibre
  | fold | trace | totalizer | higherDiagram
  deriving DecidableEq, Repr

def shapes : List Shape :=
  [.map, .span, .cospan, .residualMap, .cone, .fibre,
   .fold, .trace, .totalizer, .higherDiagram]

theorem shape_count : shapes.length = 10 := rfl

inductive ResidualFamily where
  | none | additive | group | chain | fold | descent | fox
  | factorization | nativeRealization
  deriving DecidableEq, Repr

def residualFamilies : List ResidualFamily :=
  [.none, .additive, .group, .chain, .fold, .descent, .fox,
   .factorization, .nativeRealization]

theorem residual_family_count : residualFamilies.length = 9 := rfl
theorem additive_ne_group : ResidualFamily.additive ≠ .group := by decide
theorem fox_ne_chain : ResidualFamily.fox ≠ .chain := by decide

inductive Authority where
  | nativeExact | formalExact | exactClient | analyticBound | sourceScoped
  | numerical | conditional | proposal | open
  deriving DecidableEq, Repr

structure Port where
  sort : String
  coefficient : String
  interface : String
  grading : String
  receiver : String
  deriving DecidableEq, Repr

def composeAllowed (output input : Port) : Bool := decide (output = input)

theorem composeAllowed_iff (output input : Port) :
    composeAllowed output input = true ↔ output = input := by
  simp [composeAllowed]

theorem mismatched_port_rejected (output input : Port) (h : output ≠ input) :
    composeAllowed output input = false := by
  simp [composeAllowed, h]

structure Cost where
  guardDebt : ℕ
  boundaryDefect : ℕ
  observerResidual : ℕ
  nativeDebt : ℕ
  complexity : ℕ
  authorityDebt : ℕ
  deriving DecidableEq, Repr

def WeaklyDominates (a b : Cost) : Prop :=
  a.guardDebt ≤ b.guardDebt ∧
  a.boundaryDefect ≤ b.boundaryDefect ∧
  a.observerResidual ≤ b.observerResidual ∧
  a.nativeDebt ≤ b.nativeDebt ∧
  a.complexity ≤ b.complexity ∧
  a.authorityDebt ≤ b.authorityDebt

theorem weaklyDominates_refl (a : Cost) : WeaklyDominates a a := by
  simp [WeaklyDominates]

theorem weaklyDominates_trans {a b c : Cost}
    (hab : WeaklyDominates a b) (hbc : WeaklyDominates b c) :
    WeaklyDominates a c := by
  rcases hab with ⟨h₁, h₂, h₃, h₄, h₅, h₆⟩
  rcases hbc with ⟨k₁, k₂, k₃, k₄, k₅, k₆⟩
  exact ⟨h₁.trans k₁, h₂.trans k₂, h₃.trans k₃,
    h₄.trans k₄, h₅.trans k₅, h₆.trans k₆⟩

def cheapGuarded : Cost := ⟨1, 0, 1, 2, 2, 7⟩
def expensiveDischarged : Cost := ⟨0, 0, 1, 1, 5, 6⟩

theorem Pareto_incomparable :
    ¬ WeaklyDominates cheapGuarded expensiveDischarged ∧
    ¬ WeaklyDominates expensiveDischarged cheapGuarded := by
  norm_num [WeaklyDominates, cheapGuarded, expensiveDischarged]

end EnvLean.TypedConstruction216

#print axioms EnvLean.TypedConstruction216.shape_count
#print axioms EnvLean.TypedConstruction216.residual_family_count
#print axioms EnvLean.TypedConstruction216.composeAllowed_iff
#print axioms EnvLean.TypedConstruction216.mismatched_port_rejected
#print axioms EnvLean.TypedConstruction216.weaklyDominates_trans
#print axioms EnvLean.TypedConstruction216.Pareto_incomparable
