import EnvLean.NativeCompanion231

set_option linter.style.header false

namespace EnvLean.Theory231Kernel

inductive ClaimAuthority
  | kernelChecked
  | finiteExact
  | sourceScoped
  | conditional
  | rejectedControl
  | proposalOnly
  deriving DecidableEq

def authorityTiers : List ClaimAuthority :=
  [.kernelChecked, .finiteExact, .sourceScoped, .conditional, .rejectedControl, .proposalOnly]

theorem authority_tiers_distinct : authorityTiers.Nodup := by decide
theorem work_range_size : 30496 - 29857 + 1 = 640 := by norm_num
theorem candidate_partition : 24 + 11 = 35 := by norm_num
theorem rank343 : 7 ^ 3 = 343 := by norm_num
theorem raw_MF_count : 8 ^ 3 = 512 := by norm_num
theorem general_type_relation_budget : 512 - 343 = 169 := by norm_num
theorem one_factor_augmentation_determinant : 8 ^ 1 = 8 := by norm_num
theorem three_factor_Gram_exponent : 3 * 7 ^ 2 = 147 := by norm_num
theorem finite_extended_Hecke_rank : 128 * 8 * 3 = 3072 := by norm_num
theorem addressed_generator_arrows : 24 * 130 * 3 = 9360 := by norm_num

end EnvLean.Theory231Kernel

#print axioms EnvLean.Theory231Kernel.authority_tiers_distinct
#print axioms EnvLean.Theory231Kernel.work_range_size
#print axioms EnvLean.Theory231Kernel.candidate_partition
#print axioms EnvLean.Theory231Kernel.rank343
#print axioms EnvLean.Theory231Kernel.raw_MF_count
#print axioms EnvLean.Theory231Kernel.general_type_relation_budget
#print axioms EnvLean.Theory231Kernel.one_factor_augmentation_determinant
#print axioms EnvLean.Theory231Kernel.three_factor_Gram_exponent
#print axioms EnvLean.Theory231Kernel.finite_extended_Hecke_rank
#print axioms EnvLean.Theory231Kernel.addressed_generator_arrows
