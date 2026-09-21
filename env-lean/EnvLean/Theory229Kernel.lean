import EnvLean.AdapterKernel229

set_option linter.style.header false

/-! # Selective reusable kernel export for Theory229 -/

namespace EnvLean.Theory229Kernel

inductive ClaimAuthority
  | kernelChecked
  | finiteExact
  | sourceScoped
  | conditional
  | proposalOnly
  deriving DecidableEq

def authorityTiers : List ClaimAuthority :=
  [.kernelChecked, .finiteExact, .sourceScoped, .conditional, .proposalOnly]

theorem authority_tiers_distinct : authorityTiers.Nodup := by decide

theorem primitive_rank_m2_d8 : (8 - 1)^(2 + 1) = 343 := by norm_num

theorem primitive_rank_m3_d8 : (8 - 1)^(3 + 1) = 2401 := by norm_num

theorem CY_label_relation_budget : 8^4 - 7^4 = 1695 := by norm_num

theorem MF_label_relation_budget : 8^3 - 7^3 = 169 := by norm_num

theorem tensor_Gram_exponent : 4 * 7^3 = 1372 := by norm_num

theorem normalizer_fibre_multiplicity : 32 / 8 = 4 := by norm_num

theorem normalizer_trace_gap : (81 : ℤ) - 9 = 72 := by norm_num

end EnvLean.Theory229Kernel

#print axioms EnvLean.Theory229Kernel.authority_tiers_distinct
#print axioms EnvLean.Theory229Kernel.primitive_rank_m2_d8
#print axioms EnvLean.Theory229Kernel.primitive_rank_m3_d8
#print axioms EnvLean.Theory229Kernel.CY_label_relation_budget
#print axioms EnvLean.Theory229Kernel.MF_label_relation_budget
#print axioms EnvLean.Theory229Kernel.tensor_Gram_exponent
#print axioms EnvLean.Theory229Kernel.normalizer_fibre_multiplicity
#print axioms EnvLean.Theory229Kernel.normalizer_trace_gap
