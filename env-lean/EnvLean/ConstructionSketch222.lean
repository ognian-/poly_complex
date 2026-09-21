import Mathlib

set_option linter.style.header false

/-! # Typed authority and residual firewalls for ConstructionSketch v1 -/

namespace EnvLean.ConstructionSketch222

inductive InterfaceState where
  | reviewed | provisional | opaque
  deriving DecidableEq, Repr

inductive Authority where
  | heuristic | proposal | sourceScoped | finiteExact | proof | kernelChecked
  deriving DecidableEq, Repr

inductive DiagramShape where
  | map | span | cospan | cone | fibre | fold | square | higher
  deriving DecidableEq, Repr

structure CandidateDebt where
  typeDebt : ℕ
  guardDebt : ℕ
  nativeDebt : ℕ
  deriving DecidableEq, Repr

def automaticallyPromote (_ : Authority) : Option Authority := none

theorem no_authority_automatically_promotes (authority : Authority) :
    automaticallyPromote authority = none := rfl

def additiveResidual (left right : ℤ) : ℤ := left + right

theorem additiveResidual_assoc (a b c : ℤ) :
    additiveResidual (additiveResidual a b) c =
      additiveResidual a (additiveResidual b c) := by
  simp [additiveResidual, add_assoc]

def searchable : InterfaceState → Bool
  | .reviewed | .provisional => true
  | .opaque => false

theorem provisional_searchable_but_not_reviewed :
    searchable .provisional = true ∧ (.provisional : InterfaceState) ≠ .reviewed := by
  decide

end EnvLean.ConstructionSketch222

#print axioms EnvLean.ConstructionSketch222.no_authority_automatically_promotes
#print axioms EnvLean.ConstructionSketch222.additiveResidual_assoc
#print axioms EnvLean.ConstructionSketch222.provisional_searchable_but_not_reviewed

