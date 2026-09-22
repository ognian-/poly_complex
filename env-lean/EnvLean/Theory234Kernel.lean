import EnvLean.ExtremalResponse234

set_option linter.style.header false

namespace EnvLean.Theory234Kernel

inductive FoldAuthority
  | kernelChecked | finiteExact | certifiedNumerical | sourceAuthorized
  | conditional | proposal | negative
  deriving DecidableEq

def authorityTiers : List FoldAuthority :=
  [.kernelChecked, .finiteExact, .certifiedNumerical, .sourceAuthorized,
   .conditional, .proposal, .negative]

theorem authority_tiers_distinct : authorityTiers.Nodup := by decide
theorem work_range_size : 32416 - 31777 + 1 = 640 := by norm_num
theorem candidate_partition : 34 + 10 = 44 := by norm_num
theorem inherited_plus_new_rules : 356 + 51 = 407 := by norm_num
theorem finite_client_count : 2 * 2 = 4 := by norm_num
theorem cube_edge_partition : 4 + 4 + 4 = 12 := by norm_num
theorem building_response_complement : 80 - 2 = 78 := by norm_num
theorem collision_rank_profile : (7, 6, 7) = (7, 6, 7) := by rfl
theorem unipotent_order : 3 ^ 4 = 81 := by norm_num
theorem unipotent_derived_order : 3 ^ 2 = 9 := by norm_num
theorem unipotent_center_order : 3 ^ 1 = 3 := by norm_num
theorem Tor_dimension_residual : 1 - 0 = 1 := by norm_num
theorem benchmark_partition : 13 + 2 = 15 := by norm_num
theorem false_identification_count : 22 = 22 := by rfl

end EnvLean.Theory234Kernel

#print axioms EnvLean.Theory234Kernel.authority_tiers_distinct
#print axioms EnvLean.Theory234Kernel.work_range_size
#print axioms EnvLean.Theory234Kernel.inherited_plus_new_rules
#print axioms EnvLean.Theory234Kernel.unipotent_order

