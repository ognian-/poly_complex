import Mathlib

set_option linter.style.header false

/-! # Incremental benchmark-halo authority firewall for Theory224 -/

namespace EnvLean.HaloAuthority224

inductive ObligationState where
  | open | discharged
  deriving DecidableEq, Repr

inductive EvidenceAuthority where
  | heuristic | proposal | sourceScoped | finiteExact | theorem | kernelChecked
  deriving DecidableEq, Repr

structure ClientState where
  obligations : List ObligationState
  routes : ℕ
  deriving DecidableEq

def addProposalRoute (state : ClientState) : ClientState :=
  { state with routes := state.routes + 1 }

theorem proposal_preserves_obligations (state : ClientState) :
    (addProposalRoute state).obligations = state.obligations := rfl

def allOpen (n : ℕ) : ClientState := ⟨List.replicate n .open, 0⟩

def fourClientObligationCounts : List ℕ := [3, 4, 4, 4]

theorem fifteen_hard_obligations : fourClientObligationCounts.sum = 15 := by decide

theorem proposal_route_does_not_discharge (n : ℕ) :
    (addProposalRoute (allOpen n)).obligations = List.replicate n .open := rfl

def automaticPromotion (_ : EvidenceAuthority) : Option EvidenceAuthority := none

theorem search_never_automatically_promotes (authority : EvidenceAuthority) :
    automaticPromotion authority = none := rfl

structure DeepLaneBudget where
  maximum : ℕ
  used : ℕ

def theory224Budget : DeepLaneBudget := ⟨2, 2⟩

theorem deep_lane_budget_respected : theory224Budget.used ≤ theory224Budget.maximum := by decide

end EnvLean.HaloAuthority224

#print axioms EnvLean.HaloAuthority224.proposal_preserves_obligations
#print axioms EnvLean.HaloAuthority224.fifteen_hard_obligations
#print axioms EnvLean.HaloAuthority224.search_never_automatically_promotes
