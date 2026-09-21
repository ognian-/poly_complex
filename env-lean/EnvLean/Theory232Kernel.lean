import EnvLean.ExplicitRealization232

set_option linter.style.header false

namespace EnvLean.Theory232Kernel

inductive ClaimAuthority
  | kernelChecked
  | finiteExact
  | sourceScoped
  | conditional
  | analogyOnly
  | rejectedControl
  | proposalOnly
  deriving DecidableEq

def authorityTiers : List ClaimAuthority :=
  [.kernelChecked, .finiteExact, .sourceScoped, .conditional, .analogyOnly,
   .rejectedControl, .proposalOnly]

theorem authority_tiers_distinct : authorityTiers.Nodup := by decide
theorem work_range_size : 31136 - 30497 + 1 = 640 := by norm_num
theorem candidate_partition : 27 + 14 = 41 := by norm_num
theorem fermat_plane_count : 8 ^ 3 = 512 := by norm_num
theorem primitive_cycle_count : 7 ^ 3 = 343 := by norm_num
theorem full_pairing_count : 343 ^ 2 = 117649 := by norm_num
theorem tensor_Gram_exponent : 3 * 7 ^ 2 = 147 := by norm_num
theorem geometric_Gram_determinant_exponent : 6 * 343 + 3 * 147 = 2499 := by norm_num
theorem geometric_Gram_base8_exponent : 2499 / 3 = 833 := by norm_num
theorem finite_groupoid_Wedderburn_dimension : 2 * 8 ^ 2 = 128 := by norm_num
theorem finite_Hecke_corner_dimension : 16 / 2 = 8 := by norm_num
theorem extended_receiver_dimension : 128 * 8 * 3 = 3072 := by norm_num
theorem extended_inertia_addresses : 16 * 8 * 3 = 384 := by norm_num
theorem dicyclic_cocycle_triples : 48 ^ 3 = 110592 := by norm_num
theorem four_cut_simple_objects : 4 * 130 = 520 := by norm_num
theorem augmented_Cech_rank_exactness :
    3 - 1 - 2 = 0 ∧ 9 - 2 - 7 = 0 ∧ 27 - 7 - 20 = 0 ∧
      81 - 20 - 61 = 0 := by norm_num

end EnvLean.Theory232Kernel

#print axioms EnvLean.Theory232Kernel.authority_tiers_distinct
#print axioms EnvLean.Theory232Kernel.work_range_size
#print axioms EnvLean.Theory232Kernel.candidate_partition
#print axioms EnvLean.Theory232Kernel.fermat_plane_count
#print axioms EnvLean.Theory232Kernel.primitive_cycle_count
#print axioms EnvLean.Theory232Kernel.full_pairing_count
#print axioms EnvLean.Theory232Kernel.geometric_Gram_determinant_exponent
#print axioms EnvLean.Theory232Kernel.finite_groupoid_Wedderburn_dimension
#print axioms EnvLean.Theory232Kernel.dicyclic_cocycle_triples
#print axioms EnvLean.Theory232Kernel.augmented_Cech_rank_exactness
