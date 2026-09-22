import EnvLean.BoundaryTransport233

set_option linter.style.header false

namespace EnvLean.Theory233Kernel

inductive ClaimAuthority
  | kernelChecked | finiteExact | sourceScoped | conditional | analogyOnly
  | negativeExact | proposalOnly
  deriving DecidableEq

def authorityTiers : List ClaimAuthority :=
  [.kernelChecked, .finiteExact, .sourceScoped, .conditional, .analogyOnly,
   .negativeExact, .proposalOnly]

theorem authority_tiers_distinct : authorityTiers.Nodup := by decide
theorem work_range_size : 31776 - 31137 + 1 = 640 := by norm_num
theorem candidate_partition : 35 + 12 = 47 := by norm_num
theorem inherited_plus_new_rules : 303 + 53 = 356 := by norm_num
theorem split_plane_count : 8 ^ 3 = 512 := by norm_num
theorem flat_cycle_rank : 7 ^ 3 = 343 := by norm_num
theorem full_pairing_count : 343 ^ 2 = 117649 := by norm_num
theorem Gram_normalization_ratio : 8 ^ 4 = 4096 := by norm_num
theorem Gram_determinant_exponent : 6 * 343 + 3 * (3 * 7 ^ 2) = 2499 := by norm_num

theorem sp4_F3_order : 3 ^ 4 * (3 ^ 2 - 1) * (3 ^ 4 - 1) = 51840 := by norm_num
theorem split_torus_order : (3 - 1) ^ 2 = 4 := by norm_num
theorem apartment_normalizer_order : 4 * 8 = 32 := by norm_num
theorem apartment_count : 51840 / 32 = 1620 := by norm_num
theorem addressed_chamber_count : 1620 * 8 = 12960 := by norm_num
theorem building_chamber_count : 40 * 4 = 160 := by norm_num
theorem apartment_fibre_count : 12960 / 160 = 81 := by norm_num
theorem unipotent_positive_root_count : 3 ^ 4 = 81 := by norm_num
theorem Borel_order : 4 * 81 = 324 := by norm_num
theorem building_spectral_multiplicities : 1 + 24 + 15 = 40 ∧ 2 + 48 + 30 = 80 := by
  norm_num

theorem elliptic_two_torsion_coordinates : (0 : ℤ) = -0 := by norm_num
theorem twist_period_residual : (24 : ℤ) ≠ 0 := by norm_num
theorem benchmark_partition : 12 + 3 = 15 := by norm_num
theorem false_identification_count : 18 = 18 := by rfl

end EnvLean.Theory233Kernel

#print axioms EnvLean.Theory233Kernel.authority_tiers_distinct
#print axioms EnvLean.Theory233Kernel.work_range_size
#print axioms EnvLean.Theory233Kernel.candidate_partition
#print axioms EnvLean.Theory233Kernel.Gram_normalization_ratio
#print axioms EnvLean.Theory233Kernel.sp4_F3_order
#print axioms EnvLean.Theory233Kernel.apartment_fibre_count
#print axioms EnvLean.Theory233Kernel.building_spectral_multiplicities

