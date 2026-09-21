import EnvLean.ObserverRelative228

set_option linter.style.header false

/-! # Selective reusable kernel export for Theory228 -/

namespace EnvLean.Theory228Kernel

inductive ClaimAuthority
  | kernelChecked
  | finiteExact
  | independentlyReconstructed
  | sourceScoped
  | conditional
  | proposalOnly
  deriving DecidableEq

def authorityTiers : List ClaimAuthority :=
  [.kernelChecked, .finiteExact, .independentlyReconstructed,
   .sourceScoped, .conditional, .proposalOnly]

theorem authority_tiers_distinct : authorityTiers.Nodup := by decide

theorem sp4_F3_order : 3^4 * (3^2 - 1) * (3^4 - 1) = 51840 := by norm_num

theorem primitive_rank_m2_d8 : (8 - 1)^(2 + 1) = 343 := by norm_num

end EnvLean.Theory228Kernel

#print axioms EnvLean.Theory228Kernel.authority_tiers_distinct
#print axioms EnvLean.Theory228Kernel.sp4_F3_order
#print axioms EnvLean.Theory228Kernel.primitive_rank_m2_d8
