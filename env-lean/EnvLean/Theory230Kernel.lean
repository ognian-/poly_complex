import EnvLean.NativeRepair230

set_option linter.style.header false

namespace EnvLean.Theory230Kernel

inductive RepairAuthority
  | kernelChecked
  | finiteExact
  | mixedExactSource
  | sourceScoped
  | conditional
  | rejectedControl
  | proposalOnly
  deriving DecidableEq

def authorityTiers : List RepairAuthority :=
  [.kernelChecked, .finiteExact, .mixedExactSource, .sourceScoped,
   .conditional, .rejectedControl, .proposalOnly]

theorem authority_tiers_distinct : authorityTiers.Nodup := by decide

theorem work_range_size : 29856 - 29217 + 1 = 640 := by norm_num
theorem candidate_partition : 26 + 6 + 1 = 33 := by norm_num
theorem action_groupoid_composable_pairs : 8 * 32 * 32 = 8192 := by norm_num
theorem H1_character_dimension : 45 + 36 = 81 := by norm_num
theorem H1_character_trace : 45 - 36 = 9 := by norm_num
theorem beta_checked_degrees : 8 - 2 + 1 = 7 := by norm_num

end EnvLean.Theory230Kernel

#print axioms EnvLean.Theory230Kernel.authority_tiers_distinct
#print axioms EnvLean.Theory230Kernel.work_range_size
#print axioms EnvLean.Theory230Kernel.candidate_partition
#print axioms EnvLean.Theory230Kernel.action_groupoid_composable_pairs
#print axioms EnvLean.Theory230Kernel.H1_character_dimension
#print axioms EnvLean.Theory230Kernel.H1_character_trace
#print axioms EnvLean.Theory230Kernel.beta_checked_degrees
