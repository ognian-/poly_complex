import Mathlib

set_option linter.style.header false

/-! # Recurrent-halo authority state for Theory225 -/

namespace EnvLean.HaloAuthority225

inductive Authority where
  | heuristic | proposal | sourceScoped | boundedExact | theorem | kernelChecked
  deriving DecidableEq, Repr

inductive NativeState where
  | absent | formal | native
  deriving DecidableEq, Repr

structure Discharge where
  obligation : String
  coefficient : String
  nativeRealization : NativeState

def localizedChainDischarge : Discharge :=
  ⟨"LIE-EQUIVARIANT-CHAIN-MAP", "Z[1/2]", .absent⟩

theorem localized_discharge_is_not_native :
    localizedChainDischarge.nativeRealization = .absent := rfl

def hardObligationsBefore : ℕ := 15
def namedDischarges : ℕ := 0
def hardObligationsOpen : ℕ := hardObligationsBefore - namedDischarges

theorem fifteen_hard_obligations_remain : hardObligationsOpen = 15 := by decide

def automaticPromotion (_ : Authority) : Option Authority := none

theorem search_never_promotes (a : Authority) : automaticPromotion a = none := rfl

end EnvLean.HaloAuthority225

#print axioms EnvLean.HaloAuthority225.localized_discharge_is_not_native
#print axioms EnvLean.HaloAuthority225.fifteen_hard_obligations_remain
#print axioms EnvLean.HaloAuthority225.search_never_promotes
