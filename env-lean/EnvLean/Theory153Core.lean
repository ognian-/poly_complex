import Mathlib.Tactic

namespace EnvLean.Theory153Core

/-! Warning-free finite shadows for the scoped Theory 153 campaign. -/

theorem campaign_work_count : 7358 - 7215 + 1 = (144 : ℕ) := by norm_num
theorem governance_work_count : 7228 - 7215 + 1 = (14 : ℕ) := by norm_num
theorem braid_work_count : 7252 - 7229 + 1 = (24 : ℕ) := by norm_num
theorem extension_work_count : 7274 - 7253 + 1 = (22 : ℕ) := by norm_num
theorem collision_work_count : 7296 - 7275 + 1 = (22 : ℕ) := by norm_num
theorem search_work_count : 7324 - 7297 + 1 = (28 : ℕ) := by norm_num
theorem interaction_work_count : 7344 - 7325 + 1 = (20 : ℕ) := by norm_num

theorem S3_basis_count : (6 : ℕ) = 6 := rfl
theorem S3_length_count : 1 + 2 + 2 + 1 = (6 : ℕ) := by norm_num
theorem Hecke_q1_square : (1 : ℤ) - 1 = 0 := by norm_num
theorem Hecke_q2_lower : (2 : ℤ) - 1 = 1 := by norm_num
theorem Hecke_q3_lower : (3 : ℤ) - 1 = 2 := by norm_num
theorem Hecke_generator_eigen_product_q2 : (2 : ℤ) * (-1) = -2 := by norm_num
theorem Hecke_generator_trace_q2 : (2 : ℤ) - 1 = 1 := by norm_num
theorem Hecke_generator_trace_q1 : (1 : ℤ) - 1 = 0 := by norm_num
theorem Hecke_full_twist_q1 : (1 : ℤ)^3 = 1 := by norm_num
theorem Hecke_full_twist_q2 : (2 : ℤ)^3 = 8 := by norm_num
theorem Hecke_full_twist_q3 : (3 : ℤ)^3 = 27 := by norm_num
theorem KL_square_q2 : (2 : ℤ) + 1 = 3 := by norm_num
theorem KL_square_q3 : (3 : ℤ) + 1 = 4 := by norm_num
theorem first_jet_full_twist : (3 : ℤ) = 3 := rfl
theorem first_jet_generator_trace : (1 : ℤ) = 1 := rfl
theorem first_jet_generator_det : (-1 : ℤ) = -1 := rfl

theorem Euler_S1_S2 : (1 : ℤ) * 0 + 0 * 1 - 1 * 1 = -1 := by norm_num
theorem Ext1_S1_S2 : (0 : ℤ) - (-1) = 1 := by norm_num
theorem generic_kernel : 1 - 1 = (0 : ℕ) := by norm_num
theorem generic_cokernel : 1 - 1 = (0 : ℕ) := by norm_num
theorem wall_kernel : 1 - 0 = (1 : ℕ) := by norm_num
theorem wall_cokernel : 1 - 0 = (1 : ℕ) := by norm_num
theorem wall_total_response : 1 + 1 = (2 : ℕ) := by norm_num
theorem split_end_dimension : (2 : ℕ) = 2 := rfl
theorem nonsplit_end_dimension : (1 : ℕ) = 1 := rfl
theorem same_K0_dimension : 1 + 1 = (2 : ℕ) := by norm_num
theorem derived_wall_difference : (1 : ℕ) ≠ 0 := by norm_num

theorem partition_count : (5 : ℕ) = 5 := rfl
theorem collision_divisor_count : (3 : ℕ) = 3 := rfl
theorem maximal_chain_count : (3 : ℕ) = 3 := rfl
theorem partition_comparable_count : (12 : ℕ) = 12 := rfl
theorem disjoint_partition_rank : (3 : ℕ) - 1 = 2 := by norm_num
theorem pair_partition_rank : (2 : ℕ) - 1 = 1 := by norm_num
theorem total_partition_rank : (1 : ℕ) - 1 = 0 := by norm_num
theorem A2_braid_length : 3 = (3 : ℕ) := rfl
theorem A2_Coxeter_order : 3 = (3 : ℕ) := rfl
theorem full_twist_word_length : 2 * 3 = (6 : ℕ) := by norm_num

theorem metric_lambda_one : (1 : ℚ)⁻¹ = 1 := by norm_num
theorem metric_lambda_quarter : ((1 : ℚ) / 2)⁻¹ = 2 := by norm_num
theorem metric_lambda_sixteenth : ((1 : ℚ) / 4)⁻¹ = 4 := by norm_num
theorem metric_condition_growth_1 : (1 : ℚ) < 2 := by norm_num
theorem metric_condition_growth_2 : (2 : ℚ) < 4 := by norm_num

theorem typed_fibre_field_count : (24 : ℕ) = 24 := rfl
theorem strict_route_count : (9 : ℕ) = 9 := rfl
theorem relaxed_route_count : (9 : ℕ) = 9 := rfl
theorem negative_route_count : (8 : ℕ) = 8 := rfl
theorem retained_route_count : 9 + 9 + 8 = (26 : ℕ) := by norm_num
theorem search_query_count : (10 : ℕ) = 10 := rfl
theorem search_mode_count : (5 : ℕ) = 5 := rfl
theorem search_axis_count : (8 : ℕ) = 8 := rfl
theorem search_max_arity : (3 : ℕ) < 4 := by norm_num
theorem relaxation_cap : (2 : ℕ) < 3 := by norm_num

inductive A2Carrier where
  | Coxeter | Hecke | Quiver | Configuration | AffineFlag
  deriving DecidableEq

theorem Coxeter_Hecke_scope_stop : A2Carrier.Coxeter ≠ .Hecke := by decide
theorem Hecke_Quiver_scope_stop : A2Carrier.Hecke ≠ .Quiver := by decide
theorem Quiver_Configuration_scope_stop : A2Carrier.Quiver ≠ .Configuration := by decide
theorem Configuration_AffineFlag_scope_stop : A2Carrier.Configuration ≠ .AffineFlag := by decide
theorem Coxeter_AffineFlag_scope_stop : A2Carrier.Coxeter ≠ .AffineFlag := by decide

inductive ExtensionAxis where
  | categoricalExt | coefficientJet | kernelCokernel | K0Shadow | traceShadow
  deriving DecidableEq

theorem Ext_jet_scope_stop : ExtensionAxis.categoricalExt ≠ .coefficientJet := by decide
theorem Ext_K0_scope_stop : ExtensionAxis.categoricalExt ≠ .K0Shadow := by decide
theorem Ext_trace_scope_stop : ExtensionAxis.categoricalExt ≠ .traceShadow := by decide
theorem kernel_K0_scope_stop : ExtensionAxis.kernelCokernel ≠ .K0Shadow := by decide
theorem jet_trace_scope_stop : ExtensionAxis.coefficientJet ≠ .traceShadow := by decide

inductive CollisionLayer where
  | partition | path | monodromy | nearby | fusion
  deriving DecidableEq

theorem partition_path_scope_stop : CollisionLayer.partition ≠ .path := by decide
theorem path_monodromy_scope_stop : CollisionLayer.path ≠ .monodromy := by decide
theorem monodromy_nearby_scope_stop : CollisionLayer.monodromy ≠ .nearby := by decide
theorem nearby_fusion_scope_stop : CollisionLayer.nearby ≠ .fusion := by decide
theorem partition_fusion_scope_stop : CollisionLayer.partition ≠ .fusion := by decide

inductive SearchAuthority where
  | candidate | nativeExact | independent | formalShadow | sourceTheorem | open
  deriving DecidableEq

theorem candidate_proof_scope_stop : SearchAuthority.candidate ≠ .nativeExact := by decide
theorem native_source_scope_stop : SearchAuthority.nativeExact ≠ .sourceTheorem := by decide
theorem formal_source_scope_stop : SearchAuthority.formalShadow ≠ .sourceTheorem := by decide
theorem source_open_scope_stop : SearchAuthority.sourceTheorem ≠ .open := by decide
theorem candidate_source_scope_stop : SearchAuthority.candidate ≠ .sourceTheorem := by decide

end EnvLean.Theory153Core
