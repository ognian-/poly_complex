import EnvLean.CurvedReceiver227
import EnvLean.BuildingContext227
import EnvLean.NamedClients227

set_option linter.style.header false

/-! # Selective reusable kernel export for Theory227 -/

namespace EnvLean.Theory227Kernel

inductive ClaimAuthority
  | kernelChecked
  | exactComputational
  | independentlyReconstructed
  | sourceScoped
  | manualScoped
  | proposalOnly
  deriving DecidableEq

def authorityTiers : List ClaimAuthority :=
  [.kernelChecked, .exactComputational, .independentlyReconstructed,
   .sourceScoped, .manualScoped, .proposalOnly]

theorem authority_tiers_distinct : authorityTiers.Nodup := by decide

end EnvLean.Theory227Kernel

#print axioms EnvLean.Theory227Kernel.authority_tiers_distinct
