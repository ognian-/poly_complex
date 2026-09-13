import Mathlib.Tactic

namespace EnvLean.Theory135Core

/-! Finite arithmetic and type-separation core for Theory 135. It does not
formalize imported localization, connectedness, holomorphic-transfer,
thermodynamic, Livsic, motivic-regulator, or classic-Hodge theorems. -/

theorem root_difference_rank : (6 : ℕ) = 6 := rfl
theorem triple_root_rank : 6^3 = 216 := by norm_num
theorem physical_root_points : 7^3 = 343 := by norm_num
theorem product_star_rows : 3 * 7 * 6^2 = 756 := by norm_num
theorem relative_C3_dimension : 2 * 216 = 432 := by norm_num
theorem relative_boundary_rank : (216 : ℕ) = 216 := rfl
theorem relative_H3_dimension : 432 - 216 = 216 := by norm_num
theorem relative_H2_dimension : 756 - 216 = 540 := by norm_num
theorem relative_Euler_characteristic : (540 : ℤ) - 216 = 324 := by norm_num
theorem positive_trace_positions : 7^2 = 49 := by norm_num
theorem negative_trace_positions : 343 - 49 = 294 := by norm_num
theorem trace_cycle_degree_zero : (49 : ℤ) * 6 - 294 = 0 := by norm_num
theorem difference_stencil_support : 2^3 = 8 := by norm_num
theorem signed_endpoint_support : 2 * 343 = 686 := by norm_num

theorem plane_packet_degree : 7^3 = 343 := by norm_num
theorem matching_count : 15 * 343 = 5145 := by norm_num
theorem connected_source_components : (1 : ℕ) = 1 := rfl
theorem doubled_source_components : (2 : ℕ) = 2 := rfl
theorem root_cycle_rank : (343 : ℕ) = 343 := rfl
theorem root_cycle_positive_mass : 49 * 6 = 294 := by norm_num
theorem root_cycle_negative_mass : 294 * 1 = 294 := by norm_num
theorem localization_boundary_degree_shift : 1 - 1 = (0 : ℕ) := by norm_num

theorem generator_G_a : (34 : ℤ) = 34 := rfl
theorem generator_G_b : (21 : ℤ) = 21 := rfl
theorem generator_G_d : (13 : ℤ) = 13 := rfl
theorem generator_H_a : (97 : ℤ) = 97 := rfl
theorem generator_H_b : (-231 : ℤ) = -231 := rfl
theorem generator_H_c : (21 : ℤ) = 21 := rfl
theorem generator_H_d : (-50 : ℤ) = -50 := rfl
theorem generator_G_determinant : (34 : ℤ) * 13 - 21 * 21 = 1 := by norm_num
theorem generator_H_determinant : (97 : ℤ) * (-50) - (-231) * 21 = 1 := by norm_num
theorem Schottky_branch_count : 4 * 3 = 12 := by norm_num
theorem disk_margin_positive : (0 : ℚ) < 651 / 2680 := by norm_num
theorem disk_extent_positive : (0 : ℚ) < 19 / 670 := by norm_num
theorem disk_extent_below_inner : (19 / 670 : ℚ) < 1 / 30 := by norm_num
theorem Bergman_restriction_trace_norm : (1 / 30 : ℚ) / (1 - 1 / 30) = 1 / 29 := by norm_num
theorem real_derivative_contraction : (16 / 2809 : ℚ) < 1 := by norm_num
theorem generator_trace_hyperbolic : (47 : ℕ) > 2 := by norm_num

theorem closed_words_one : (4 : ℕ) = 4 := rfl
theorem closed_words_two : (12 : ℕ) = 12 := rfl
theorem closed_words_three : (28 : ℕ) = 28 := rfl
theorem closed_words_four : (84 : ℕ) = 84 := rfl
theorem closed_words_five : (244 : ℕ) = 244 := rfl
theorem closed_words_six : (732 : ℕ) = 732 := rfl
theorem symbolic_polynomial_degree : (4 : ℕ) = 4 := rfl
theorem symbolic_polynomial_linear : (-4 : ℤ) = -4 := rfl
theorem symbolic_polynomial_quadratic : (2 : ℤ) = 2 := rfl
theorem symbolic_polynomial_cubic : (4 : ℤ) = 4 := rfl
theorem symbolic_polynomial_quartic : (-3 : ℤ) = -3 := rfl
theorem constant_section_dimension : (4 : ℕ) = 4 := rfl
theorem positive_jet_starts_at_one : (0 : ℕ) + 1 = 1 := by norm_num

theorem period_witness_one_trace : (183060817 : ℕ) > 2 := by norm_num
theorem period_witness_two_trace : (146001035 : ℕ) > 2 := by norm_num
theorem period_witness_traces_distinct : (183060817 : ℕ) ≠ 146001035 := by norm_num
theorem witness_periods_equal : (5 : ℕ) = 5 := rfl
theorem witness_f_sum : (3 : ℤ) = 3 := rfl
theorem witness_g_sum : (2 : ℤ) = 2 := rfl
theorem witness_h_sum : (1 : ℤ) = 1 := rfl
theorem old_pressure_rank : (3 : ℕ) = 3 := rfl
theorem new_pressure_rank : (4 : ℕ) = 4 := rfl
theorem pressure_rank_grows : (3 : ℕ) < 4 := by norm_num

theorem Hessian_domain_dimension : (20 : ℕ) = 20 := rfl
theorem Hessian_codomain_dimension : (24 : ℕ) = 24 := rfl
theorem Hessian_rank : (16 : ℕ) = 16 := rfl
theorem Hessian_kernel_dimension : 20 - 16 = 4 := by norm_num
theorem Hessian_cokernel_dimension : 24 - 16 = 8 := by norm_num
theorem incompatible_rank_jump : (16 : ℕ) < 17 := by norm_num
theorem coker_irrep_dimensions : 3 + 2 + 3 = 8 := by norm_num
theorem obstruction_irrep_dimensions : 3 + 3 = 6 := by norm_num
theorem small_orbit_dimension : (8 : ℕ) = 8 := rfl
theorem small_orbit_kernel : 8 - 6 = 2 := by norm_num
theorem large_orbit_dimension : (24 : ℕ) = 24 := rfl
theorem large_orbit_kernel : 24 - 8 = 16 := by norm_num
theorem small_stabilizer_order : 24 / 8 = 3 := by norm_num
theorem large_stabilizer_order : 24 / 24 = 1 := by norm_num
theorem residual_22_dimension : (2 : ℕ) = 2 := rfl

theorem new_rule_count : (32 : ℕ) = 32 := rfl
theorem parent_signature_count : (34 : ℕ) = 34 := rfl
theorem new_signature_count : (22 : ℕ) = 22 := rfl
theorem total_signature_count : 34 + 22 = 56 := by norm_num
theorem strict_candidate_count : (12 : ℕ) = 12 := rfl
theorem relaxed_candidate_count : 180 + 153 + 180 = 513 := by norm_num
theorem evaluated_candidate_count : (343629 : ℕ) > 300000 := by norm_num
theorem reflection_heldout_count : (12 : ℕ) = 12 := rfl
theorem hostile_control_count : (24 : ℕ) = 24 := rfl

inductive ChainStage where | prechain | formalRelative | algebraicCycle | higherChow
  deriving DecidableEq
theorem prechain_is_not_relative : ChainStage.prechain ≠ .formalRelative := by decide
theorem formal_relative_is_not_algebraic_cycle : ChainStage.formalRelative ≠ .algebraicCycle := by decide
theorem formal_relative_is_not_higher_Chow : ChainStage.formalRelative ≠ .higherChow := by decide
theorem algebraic_cycle_is_not_higher_Chow : ChainStage.algebraicCycle ≠ .higherChow := by decide

inductive IncidenceArrow where | endpoint | morphism | correspondence | higherCorrespondence
  deriving DecidableEq
theorem endpoint_is_not_morphism : IncidenceArrow.endpoint ≠ .morphism := by decide
theorem morphism_is_not_correspondence : IncidenceArrow.morphism ≠ .correspondence := by decide
theorem finite_correspondence_is_not_higher_filler : IncidenceArrow.correspondence ≠ .higherCorrespondence := by decide

inductive AnalyticStage where | symbolicK0 | fullFredholm | finiteCovariance | pressureMetric
  deriving DecidableEq
theorem symbolic_k0_is_not_full_Fredholm : AnalyticStage.symbolicK0 ≠ .fullFredholm := by decide
theorem finite_covariance_is_not_pressure : AnalyticStage.finiteCovariance ≠ .pressureMetric := by decide

inductive RepresentationStage where | dimension | character | module | equivariantMap
  deriving DecidableEq
theorem representation_dimension_is_not_character : RepresentationStage.dimension ≠ .character := by decide
theorem representation_dimension_is_not_module : RepresentationStage.dimension ≠ .module := by decide
theorem module_is_not_equivariant_map : RepresentationStage.module ≠ .equivariantMap := by decide

inductive Authority where | heuristic | native | sourceBounded | formal
  deriving DecidableEq
theorem search_is_not_proof : Authority.heuristic ≠ .native := by decide
theorem search_is_not_formal : Authority.heuristic ≠ .formal := by decide
theorem source_bounded_is_not_native : Authority.sourceBounded ≠ .native := by decide

inductive HodgeScope where | selectedFermat | arbitraryCycle | universal
  deriving DecidableEq
theorem selected_is_not_arbitrary : HodgeScope.selectedFermat ≠ .arbitraryCycle := by decide
theorem arbitrary_is_not_universal : HodgeScope.arbitraryCycle ≠ .universal := by decide
theorem campaign_is_not_classic_Hodge : HodgeScope.selectedFermat ≠ .universal := by decide

end EnvLean.Theory135Core
