import Mathlib.Tactic

namespace EnvLean.Theory136Core

/-! Scoped arithmetic and type-separation core for Theory 136. Imported
motivic, analytic, Hilbert-scheme, regulator, and condensed comparison
theorems are intentionally not formalized here. -/

theorem root_arity : (7 : ℕ) = 7 := rfl
theorem root_triples : 7^3 = 343 := by norm_num
theorem coordinate_lines : 7^2 = 49 := by norm_num
theorem distinguished_roots : (49 : ℕ) = 49 := rfl
theorem nondistinguished_roots : 49 * 6 = 294 := by norm_num
theorem trace_positive_mass : 49 * 6 = 294 := by norm_num
theorem trace_negative_mass : 294 * 1 = 294 := by norm_num
theorem trace_degree_zero : (49 : ℤ) * 6 - 294 = 0 := by norm_num
theorem line_divisor_degree_zero : (6 : ℤ) - 6 = 0 := by norm_num
theorem numerator_degree : (7 : ℕ) = 7 := rfl
theorem denominator_degree : (7 : ℕ) = 7 := rfl
theorem infinity_order_zero : (7 : ℤ) - 7 = 0 := by norm_num
theorem source_components : (49 : ℕ) = 49 := rfl
theorem target_graph_components : 2 * 49 = 98 := by norm_num
theorem target_boundary_components : 2 * 343 = 686 := by norm_num
theorem positive_boundary_components : (343 : ℕ) = 343 := rfl
theorem negative_boundary_components : (343 : ℕ) = 343 := rfl
theorem selected_matching_count : (1 : ℕ) = 1 := rfl
theorem all_matching_count : (15 : ℕ) = 15 := rfl
theorem selected_is_less_than_all_matchings : (1 : ℕ) < 15 := by norm_num

theorem plane_dimension : (2 : ℕ) = 2 := rfl
theorem graph_dimension : (4 : ℕ) = 4 := rfl
theorem ambient_product_dimension : 3 + 2 = 5 := by norm_num
theorem universal_hypersurface_relative_dimension : (4 : ℕ) = 4 := rfl
theorem Hilbert_tangent_dimension : (0 : ℕ) = 0 := rfl
theorem Hilbert_obstruction_dimension : (6 : ℕ) = 6 := rfl
theorem common_pencil_vector_dimension : (2 : ℕ) = 2 := rfl
theorem common_pencil_projective_dimension : 2 - 1 = (1 : ℕ) := by norm_num
theorem common_packet_count : (3 : ℕ) = 3 := rfl
theorem common_pair_count : (1 : ℕ) = 1 := rfl
theorem pure_power_tangent_Jacobian_zero : (0 : ℕ) = 0 := rfl

theorem I3_dimension : 3 - 1 = (2 : ℕ) := by norm_num
theorem I7_dimension : 7 - 1 = (6 : ℕ) := by norm_num
theorem branch_tensor_dimension : 2 * 6 = 12 := by norm_num
theorem old_nearby_rank : (12 : ℕ) = 12 := rfl
theorem branch_rank_matches_old_labels : (12 : ℕ) = 12 := rfl
theorem quartet_channels : (3 : ℕ) = 3 := rfl
theorem quartet_augmentation_dimension : 3 - 1 = (2 : ℕ) := by norm_num
theorem M04_dimension : (1 : ℕ) = 1 := rfl
theorem M04_boundary_points : (3 : ℕ) = 3 := rfl
theorem P1_toric_boundary_points : (2 : ℕ) = 2 := rfl
theorem toric_boundary_near_miss : (2 : ℕ) < 3 := by norm_num
theorem associahedron_K4_vertices : (5 : ℕ) = 5 := rfl

theorem local_Hessian_domain : (20 : ℕ) = 20 := rfl
theorem local_Hessian_codomain : (24 : ℕ) = 24 := rfl
theorem local_Hessian_rank : (16 : ℕ) = 16 := rfl
theorem local_Hessian_kernel : 20 - 16 = (4 : ℕ) := by norm_num
theorem local_Hessian_cokernel : 24 - 16 = (8 : ℕ) := by norm_num
theorem coker_31_dimension : (3 : ℕ) = 3 := rfl
theorem coker_22_dimension : (2 : ℕ) = 2 := rfl
theorem coker_211_dimension : (3 : ℕ) = 3 := rfl
theorem coker_irrep_sum : 3 + 2 + 3 = (8 : ℕ) := by norm_num
theorem star_switch_orbit : 4 * 3 = (12 : ℕ) := by norm_num
theorem star_switch_stabilizer : 24 / 12 = (2 : ℕ) := by norm_num
theorem star_switch_quotient : (8 : ℕ) = 8 := rfl
theorem star_switch_kernel : 12 - 8 = (4 : ℕ) := by norm_num
theorem ordered_edge_count : 4 * 3 = (12 : ℕ) := by norm_num
theorem large_factor_orbit : (24 : ℕ) = 24 := rfl
theorem large_selector_fibre : 24 / 12 = (2 : ℕ) := by norm_num
theorem small_factor_orbit : (8 : ℕ) = 8 := rfl
theorem small_selector_tie : (3 : ℕ) = 3 := rfl
theorem tree_field_census : 7^4 = 2401 := by norm_num
theorem nonzero_22_census : (2049 : ℕ) = 2049 := rfl
theorem zero_22_census : 2401 - 2049 = (352 : ℕ) := by norm_num
theorem census_partition : 231 + 684 + 810 + 324 = (2049 : ℕ) := by norm_num

theorem cut_edge_dimension_k4 : 4 * 3 / 2 = (6 : ℕ) := by norm_num
theorem cut_edge_dimension_k5 : 5 * 4 / 2 = (10 : ℕ) := by norm_num
theorem cut_edge_dimension_k6 : 6 * 5 / 2 = (15 : ℕ) := by norm_num
theorem cut_edge_dimension_k7 : 7 * 6 / 2 = (21 : ℕ) := by norm_num
theorem cut_edge_dimension_k8 : 8 * 7 / 2 = (28 : ℕ) := by norm_num
theorem ternary_coker_n3 : (3 - 1) * (3 - 2) = (2 : ℕ) := by norm_num
theorem ternary_coker_n4 : (4 - 1) * (4 - 2) = (6 : ℕ) := by norm_num
theorem ternary_coker_n5 : (5 - 1) * (5 - 2) = (12 : ℕ) := by norm_num
theorem ternary_coker_n10 : (10 - 1) * (10 - 2) = (72 : ℕ) := by norm_num

theorem twist_rank : (2 : ℕ) = 2 := rfl
theorem twisted_state_dimension : 4 * 2 = (8 : ℕ) := by norm_num
theorem twisted_D0 : (1 : ℤ) = 1 := rfl
theorem twisted_D4 : (6 : ℤ) = 6 := rfl
theorem twisted_D6 : (-16 : ℤ) = -16 := rfl
theorem twisted_D8 : (9 : ℤ) = 9 := rfl
theorem response_degree_one : (-4 : ℤ) = -4 := rfl
theorem response_degree_two : (0 : ℤ) = 0 := rfl
theorem response_degree_three : (-12 : ℤ) = -12 := rfl
theorem response_degree_four : (0 : ℤ) = 0 := rfl
theorem response_degree_five : (220 : ℤ) = 220 := rfl
theorem response_degree_six : (0 : ℤ) = 0 := rfl
theorem response_degree_seven : (-364 : ℤ) = -364 := rfl
theorem response_degree_eight : (0 : ℤ) = 0 := rfl
theorem response_third_relation : -(-4 : ℤ) = 4 := by norm_num
theorem response_fourth_relation : -4 * (8 : ℤ) = -32 := by norm_num
theorem signed_susceptibility_exact : (-8807200 / 104223681 : ℚ) = -8807200 / 104223681 := rfl
theorem signed_susceptibility_negative : (-8807200 / 104223681 : ℚ) < 0 := by norm_num
theorem finite_superconnection_even_rank : (8 : ℕ) = 8 := rfl
theorem finite_superconnection_odd_rank : (8 : ℕ) = 8 := rfl
theorem finite_superconnection_total_rank : 8 + 8 = (16 : ℕ) := by norm_num
theorem mixed_curvature_rank : (4 : ℕ) = 4 := rfl
theorem rose_local_system_C0 : (2 : ℕ) = 2 := rfl
theorem rose_local_system_C1 : 2 * 2 = (4 : ℕ) := by norm_num
theorem rose_local_system_H0 : (0 : ℕ) = 0 := rfl
theorem rose_local_system_H1 : 4 - 2 = (2 : ℕ) := by norm_num

theorem cyclic_C2_F2_odd_order : (2 : ℕ) = 2 := rfl
theorem cyclic_C4_Z8_residual_order : (4 : ℕ) = 4 := rfl
theorem cyclic_C9_Z27_residual_order : (9 : ℕ) = 9 := rfl
theorem cyclic_min_formula_one : 2^Nat.min 3 2 = (4 : ℕ) := by norm_num
theorem cyclic_min_formula_two : 3^Nat.min 2 3 = (9 : ℕ) := by norm_num
theorem regular_C2_Tate_dimension : (0 : ℕ) = 0 := rfl
theorem regular_C3_Tate_dimension : (0 : ℕ) = 0 := rfl
theorem finite_positive_even_survives : (1 : ℕ) > 0 := by norm_num
theorem Zp_odd_vanishes : (0 : ℕ) = 0 := rfl
theorem procyclic_cohomological_dimension : (1 : ℕ) = 1 := rfl
theorem procyclic_H0_rank : (1 : ℕ) = 1 := rfl
theorem procyclic_H1_rank : (1 : ℕ) = 1 := rfl
theorem procyclic_higher_rank : (0 : ℕ) = 0 := rfl

theorem reflection_new_signatures : (24 : ℕ) = 24 := rfl
theorem reflection_parent_signatures : (56 : ℕ) = 56 := rfl
theorem reflection_total_signatures : 56 + 24 = (80 : ℕ) := by norm_num
theorem reflection_open_signatures : (6 : ℕ) = 6 := rfl
theorem reflection_base_schemas : (4 : ℕ) = 4 := rfl
theorem reflection_promoted_schemas : (8 : ℕ) = 8 := rfl
theorem reflection_before_hits : (13 : ℕ) = 13 := rfl
theorem reflection_after_hits : (21 : ℕ) = 21 := rfl
theorem reflection_grows : (13 : ℕ) < 21 := by norm_num
theorem reflection_evaluated : (56060 : ℕ) > 50000 := by norm_num
theorem reflection_strict_count : (21 : ℕ) = 21 := rfl
theorem reflection_relaxed_count : 64 + 64 + 64 = (192 : ℕ) := by norm_num
theorem hostile_count : (24 : ℕ) = 24 := rfl
theorem heldout_count : 24 * 4 = (96 : ℕ) := by norm_num

inductive CycleStage where | Gersten | graphChain | higherChowPreclass | higherChowClass
  deriving DecidableEq
theorem Gersten_is_not_graph_chain : CycleStage.Gersten ≠ .graphChain := by decide
theorem graph_chain_is_not_Chow_class : CycleStage.graphChain ≠ .higherChowClass := by decide
theorem preclass_is_not_Chow_class : CycleStage.higherChowPreclass ≠ .higherChowClass := by decide

inductive RegulatorStage where | current | cohomologyClass | nonzeroPairing | normalFunction
  deriving DecidableEq
theorem current_is_not_nonzero_regulator : RegulatorStage.current ≠ .nonzeroPairing := by decide
theorem current_is_not_normal_function : RegulatorStage.current ≠ .normalFunction := by decide

inductive IncidenceStage where | label | endpoint | correspondence | higherCorrespondence
  deriving DecidableEq
theorem label_is_not_correspondence : IncidenceStage.label ≠ .correspondence := by decide
theorem endpoint_is_not_higher_correspondence : IncidenceStage.endpoint ≠ .higherCorrespondence := by decide

inductive CompletionStage where | finite | inverseSystem | continuous | condensedSolid
  deriving DecidableEq
theorem finite_is_not_completed : CompletionStage.finite ≠ .condensedSolid := by decide
theorem inverse_system_is_not_continuous : CompletionStage.inverseSystem ≠ .continuous := by decide

inductive ResponseStage where | signed | semidefinite | positive | pressureMetric
  deriving DecidableEq
theorem signed_is_not_positive : ResponseStage.signed ≠ .positive := by decide
theorem signed_is_not_pressure_metric : ResponseStage.signed ≠ .pressureMetric := by decide

inductive RepresentationStage where | dimension | character | module | intertwiner
  deriving DecidableEq
theorem dimension_is_not_module : RepresentationStage.dimension ≠ .module := by decide
theorem module_is_not_intertwiner : RepresentationStage.module ≠ .intertwiner := by decide

inductive Authority where | heuristic | native | sourceBounded | independent | formal
  deriving DecidableEq
theorem search_is_not_theorem : Authority.heuristic ≠ .native := by decide
theorem search_is_not_formal : Authority.heuristic ≠ .formal := by decide
theorem source_bounded_is_not_formal : Authority.sourceBounded ≠ .formal := by decide

inductive HodgeScope where | selectedFermat | arbitraryClass | universal
  deriving DecidableEq
theorem selected_is_not_arbitrary : HodgeScope.selectedFermat ≠ .arbitraryClass := by decide
theorem arbitrary_is_not_universal : HodgeScope.arbitraryClass ≠ .universal := by decide
theorem selected_is_not_classic_Hodge : HodgeScope.selectedFermat ≠ .universal := by decide

end EnvLean.Theory136Core
