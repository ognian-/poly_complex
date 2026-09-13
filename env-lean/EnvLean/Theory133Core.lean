import Mathlib.Tactic

namespace EnvLean.Theory133Core

/-! Finite arithmetic and type-separation core for Theory 133. This file does
not formalize imported analytic implications, motivic regulators, global
period maps, arbitrary-cycle passage, or unrestricted Hodge. -/

theorem perfect_matching_count : (15 : ℕ) = 15 := rfl
theorem plane_packet_size : 7^3 = 343 := by norm_num
theorem plane_occurrence_count : 15 * 7^3 = 5145 := by norm_num
theorem hyperplane_carrier_count : 15 * 7 = 105 := by norm_num
theorem carrier_ratio_count : 105 * 41 = 4305 := by norm_num
theorem low_support_count : 7^3 - 6^3 = 127 := by norm_num
theorem nonconstant_low_support : 127 - 1 = 126 := by norm_num
theorem carrier_rank_formula : 15 * 126 + 14 = 1904 := by norm_num
theorem carrier_cokernel : 5145 - 1904 = 3241 := by norm_num
theorem fully_mixed_dimension : 15 * 6^3 = 3240 := by norm_num
theorem degree_plus_mixed : 1 + 3240 = 3241 := by norm_num
theorem selected_witness_pairing : (1 : ℤ) ≠ 0 := by norm_num

theorem determinant_carrier_degree : 1 + 1 = 2 := by norm_num
theorem determinant_residual_cancels : (1 : ℤ) - 1 = 0 := by norm_num
theorem axis_surface_count : 15 * 7^2 * 3 = 2205 := by norm_num
theorem adjacent_matching_pairs : (45 : ℕ) = 45 := rfl
theorem remote_matching_pairs : (60 : ℕ) = 60 := rfl
theorem all_matching_pairs : 45 + 60 = 105 := by norm_num
theorem first_orbit_carrier_degree : 2 * 7 = 14 := by norm_num
theorem determinant_image_rank : (1904 : ℕ) = 1904 := rfl

theorem old_branch_rank : 2 * 6^2 = 72 := by norm_num
theorem extra_factor_rank : 6^2 = 36 := by norm_num
theorem nearby_total_rank : 72 * 36 = 2592 := by norm_num
theorem repaired_source_rank : 2 * 36 = 72 := by norm_num
theorem repaired_matrix_support : 6 * 72 = 432 := by norm_num
theorem conjugate_half_rank : 2592 / 2 = 1296 := by norm_num
theorem selected_orbit_rank : 2 * 6 = 12 := by norm_num
theorem first_response : (0 : ℤ) = 0 := rfl
theorem second_response : (12 : ℤ) ≠ 0 := by norm_num

theorem integral_C0_rank : (3 : ℕ) = 3 := rfl
theorem integral_C1_rank : (6 : ℕ) = 6 := rfl
theorem Smith_first : (1 : ℕ) = 1 := rfl
theorem Smith_second : (1 : ℕ) = 1 := rfl
theorem Smith_third : (2 : ℕ) = 2 := rfl
theorem integral_H1_free_rank : 6 - 3 = 3 := by norm_num
theorem mod2_gauge_rank : (2 : ℕ) = 2 := rfl
theorem mod2_H0_dimension : 3 - 2 = 1 := by norm_num
theorem mod2_H1_dimension : 6 - 2 = 4 := by norm_num
theorem Bockstein_torsion_order : (2 : ℕ) = 2 := rfl
theorem Hecke_free_rank : 3 * 3 = 9 := by norm_num
theorem Hecke_torsion_dimension : 1 * 3 = 3 := by norm_num

theorem Hecke_polynomial_at_two : (2 : ℤ)^2 - 2 - 2 = 0 := by norm_num
theorem Hecke_polynomial_at_minus_one : (-1 : ℤ)^2 - (-1) - 2 = 0 := by norm_num
theorem Hecke_root_gap : (2 : ℤ) - (-1) = 3 := by norm_num
theorem three_is_two_adic_unit_mod2 : (3 : ZMod 2) = 1 := by decide
theorem characteristic_three_collision : (2 : ZMod 3) = -1 := by decide
theorem Hecke_projector_ranks : 1 + 2 = 3 := by norm_num
theorem completed_index : (3 : ℕ) = 3 := rfl

theorem hyperbolic_trace : (47 : ℕ) > 2 := by norm_num
theorem Schottky_generator_count : (2 : ℕ) = 2 := rfl
theorem SFT_state_count : (4 : ℕ) = 4 := rfl
theorem SFT_row_sum : (3 : ℕ) = 3 := rfl
theorem SFT_fixed_one : 3^1 + 2 + (-1 : ℤ)^1 = 4 := by norm_num
theorem SFT_fixed_two : 3^2 + 2 + (-1 : ℤ)^2 = 12 := by norm_num
theorem SFT_fixed_three : 3^3 + 2 + (-1 : ℤ)^3 = 28 := by norm_num
theorem Fredholm_degree : (4 : ℕ) = 4 := rfl
theorem Fredholm_coefficient_sum : (1 : ℤ) - 4 + 2 + 4 - 3 = 0 := by norm_num
theorem pressure_rank : (3 : ℕ) = 3 := rfl
theorem pressure_determinant : (1 : ℚ) * 1 * (1 / 2) = 1 / 2 := by norm_num

theorem Palm_intensity : (1 / 4 : ℚ) > 0 := by norm_num
theorem Kac_reciprocal : (1 : ℚ) / (1 / 4) = 4 := by norm_num
theorem induced_degree : 2 * (1 / 3 : ℚ) = 2 / 3 := by norm_num
theorem Markov_spectral_radius : (1 / 3 : ℚ) < 1 := by norm_num
theorem first_return_linear_coefficient : (3 : ℚ) / 9 = 1 / 3 := by norm_num
theorem periodic_state_mass : (1 / 4 : ℚ) = 1 / 4 := rfl
theorem Chabauty_radius_guard (r n : ℕ) (h : 2*r < n) : 2*r < n := h

theorem wall_rank_count : 1 + 3 + 3 + 1 = 8 := by norm_num
theorem ambient_metric_rank : (3 : ℕ) = 3 := rfl
theorem ambient_volume_squared : (1 : ℚ) * 1 * (1/2) = 1/2 := by norm_num
theorem holonomy_order : (4 : ℕ) = 4 := rfl
theorem holonomy_defect_rank : (2 : ℕ) = 2 := rfl
theorem seam_defect_rank : (1 : ℕ) = 1 := rfl
theorem bad_volume_squared : (2 : ℚ) * 1 * (1/2) = 1 := by norm_num
theorem volume_ratio : (1 : ℚ) / (1/2) = 2 := by norm_num

theorem reflection_rule_count : 61 + 1 + 9 = 71 := by norm_num
theorem reflection_signature_count : (34 : ℕ) = 34 := rfl
theorem strict_candidate_count : (10 : ℕ) = 10 := rfl
theorem relaxed_candidate_count : (765 : ℕ) = 765 := rfl
theorem heldout_count : 34 * 16 = 544 := by norm_num
theorem independent_check_count : (56 : ℕ) = 56 := rfl

inductive CycleStage where | homological | Gersten | admissible | regulator
  deriving DecidableEq
theorem Gersten_is_not_regulator : CycleStage.Gersten ≠ .regulator := by decide
theorem obstruction_is_not_precycle : CycleStage.homological ≠ .admissible := by decide

inductive NearbyStage where | factor | characterMap | filteredMap | normalFunction
  deriving DecidableEq
theorem factor_is_not_normal_function : NearbyStage.factor ≠ .normalFunction := by decide
theorem filtered_map_is_not_regulator : NearbyStage.filteredMap ≠ .normalFunction := by decide

inductive CoefficientStage where | integral | modTwo | twoAdic | realHilbert
  deriving DecidableEq
theorem modTwo_is_not_integral : CoefficientStage.modTwo ≠ .integral := by decide
theorem twoAdic_is_not_real_Hilbert : CoefficientStage.twoAdic ≠ .realHilbert := by decide

inductive DynamicalReceiver where | symbolicSFT | geometricFlow | MarkovCompression | fullKoopman
  deriving DecidableEq
theorem symbolic_is_not_geometric_flow : DynamicalReceiver.symbolicSFT ≠ .geometricFlow := by decide
theorem compression_is_not_full_Koopman : DynamicalReceiver.MarkovCompression ≠ .fullKoopman := by decide

inductive RootedGeometry where | occurrenceFactor | stabilizerSchreier
  deriving DecidableEq
theorem occurrence_is_not_Schreier : RootedGeometry.occurrenceFactor ≠ .stabilizerSchreier := by decide

inductive MetricLoop where | unfilledMonodromy | filledCurvatureObstruction
  deriving DecidableEq
theorem monodromy_is_not_curvature : MetricLoop.unfilledMonodromy ≠ .filledCurvatureObstruction := by decide

inductive SearchAuthority where | heuristic | native | formal
  deriving DecidableEq
theorem search_is_not_native_proof : SearchAuthority.heuristic ≠ .native := by decide
theorem search_is_not_formal_proof : SearchAuthority.heuristic ≠ .formal := by decide

inductive HodgeScope where | FermatInstance | arbitraryClass | universal
  deriving DecidableEq
theorem Fermat_is_not_arbitrary_cycle : HodgeScope.FermatInstance ≠ .arbitraryClass := by decide
theorem arbitrary_is_not_universal : HodgeScope.arbitraryClass ≠ .universal := by decide
theorem campaign_is_not_unrestricted_Hodge : HodgeScope.FermatInstance ≠ .universal := by decide

end EnvLean.Theory133Core
