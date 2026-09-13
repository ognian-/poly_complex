import Mathlib.Tactic

namespace EnvLean.Theory138Core

/-! A warning-free finite core for Theory 138.  Analytic, Anosov, nuclearity,
solid-duality, and completeness claims are deliberately represented only by
type separators, not formalized as consequences of the arithmetic below. -/

theorem campaign_steps : (24 : ℕ) = 24 := rfl
theorem campaign_works : 24 * 5 = (120 : ℕ) := by norm_num
theorem campaign_first_work : (4792 : ℕ) = 4792 := rfl
theorem campaign_last_work : 4792 + 120 - 1 = (4911 : ℕ) := by norm_num
theorem prospective_answers : 24 * 4 = (96 : ℕ) := by norm_num
theorem hostile_mutations : (32 : ℕ) = 32 := rfl
theorem spectral_heldouts : (8 : ℕ) = 8 := rfl
theorem spectral_candidate_horns : (5 : ℕ) = 5 := rfl

theorem atlas_nodes : (4450 : ℕ) = 4450 := rfl
theorem atlas_edges : (5611 : ℕ) = 5611 := rfl
theorem atlas_higher_cells : (4086 : ℕ) = 4086 := rfl
theorem atlas_routes : (136150 : ℕ) = 136150 := rfl
theorem atlas_residuals : (1942 : ℕ) = 1942 := rfl
theorem atlas_components : (376 : ℕ) = 376 := rfl
theorem atlas_isolates : (356 : ℕ) = 356 := rfl
theorem atlas_degree_one : (2700 : ℕ) = 2700 := rfl
theorem atlas_ingestion_edges : (2119 : ℕ) = 2119 := rfl
theorem atlas_maximum_degree : (142 : ℕ) = 142 := rfl

theorem receipt_star_nodes : 1 + 116 = (117 : ℕ) := by norm_num
theorem receipt_star_edges : (116 : ℕ) = 116 := rfl
theorem receipt_fold_vertex_loss : 117 - 1 = (116 : ℕ) := by norm_num
theorem receipt_augmentation_rank : 116 - 1 = (115 : ℕ) := by norm_num
theorem receipt_spectral_multiplicity : 1 + 115 + 1 = (117 : ℕ) := by norm_num
theorem receipt_spectral_trace : 115 + 117 = 2 * 116 := by norm_num
theorem fold_kernel_rank : 3 - 2 = (1 : ℕ) := by norm_num
theorem nested_kernel_sum : 1 + 1 = (2 : ℕ) := by norm_num
theorem relative_fold_total_rank : 2 + 1 = (3 : ℕ) := by norm_num

theorem signed_edge_zero_x : (-1 : ℤ) = -1 := rfl
theorem signed_edge_zero_y : (1 : ℤ) = 1 := rfl
theorem signed_edge_one_x : (1 : ℤ) = -(-1) := by ring
theorem signed_edge_one_y : (-1 : ℤ) = -(1) := by ring
theorem same_sign_fold_fails : ((-1 : ℤ), 1) ≠ (1, -1) := by decide
theorem opposite_sign_fold_matches : (-(-1 : ℤ), -(1 : ℤ)) = (1, -1) := by norm_num

theorem signed_chart_vertices : (6 : ℕ) = 6 := rfl
theorem signed_chart_edges : (7 : ℕ) = 7 := rfl
theorem signed_chart_squares : (2 : ℕ) = 2 := rfl
theorem signed_chart_B1_rank : (5 : ℕ) = 5 := rfl
theorem signed_chart_B2_rank : (2 : ℕ) = 2 := rfl
theorem signed_chart_H0 : 6 - 5 = (1 : ℕ) := by norm_num
theorem signed_chart_H1 : 7 - 5 - 2 = (0 : ℕ) := by norm_num
theorem signed_chart_H2 : 2 - 2 = (0 : ℕ) := by norm_num
theorem one_filler_H1 : 7 - 5 - 1 = (1 : ℕ) := by norm_num
theorem place_fold_H1 : 7 - 4 - 2 = (1 : ℕ) := by norm_num
theorem harmonic_cycle_coefficient : 4 * 1 - 1 = (3 : ℤ) := by norm_num

theorem sheaf_source_dimension : 2 + 1 + 1 = (4 : ℕ) := by norm_num
theorem sheaf_constraint_rank : (2 : ℕ) = 2 := rfl
theorem sheaf_sections : 4 - 2 = (2 : ℕ) := by norm_num
theorem bare_sheaf_source_dimension : 2 + 1 = (3 : ℕ) := by norm_num
theorem bare_sheaf_sections : 3 - 2 = (1 : ℕ) := by norm_num
theorem flat_connection_kernel : 4 - 3 = (1 : ℕ) := by norm_num
theorem twisted_connection_kernel : 4 - 4 = (0 : ℕ) := by norm_num
theorem triple_incidence_trace : 1 + 1 + 1 = (3 : ℕ) := by norm_num
theorem pair_incidence_trace : 2 + 2 + 2 = (6 : ℕ) := by norm_num
theorem triple_rank : (1 : ℕ) = 1 := rfl
theorem pair_rank : (3 : ℕ) = 3 := rfl

theorem pA_one : ((6 : ℚ) + 3) / 10 = 9 / 10 := by norm_num
theorem pA_two : ((36 : ℚ) + 9) / 42 = 15 / 14 := by norm_num
theorem pA_four : ((1296 : ℚ) + 81) / 882 = 153 / 98 := by norm_num
theorem pB_one : ((5 : ℚ) + 5) / 10 = 1 := by norm_num
theorem pB_two : ((25 : ℚ) + 25) / 50 = 1 := by norm_num
theorem pB_four : ((625 : ℚ) + 625) / 1250 = 1 := by norm_num
theorem p_one_ranking : (9 / 10 : ℚ) < 1 := by norm_num
theorem p_four_ranking : (153 / 98 : ℚ) > 1 := by norm_num
theorem unfolded_persistence_start : (2 : ℕ) = 2 := rfl
theorem unfolded_persistence_middle : (1 : ℕ) = 1 := rfl
theorem unfolded_persistence_end : (0 : ℕ) = 0 := rfl
theorem bare_fold_persistence_shift : (3-2 : ℕ) = 1 := by norm_num
theorem zigzag_peak_left : (0 : ℕ) < 1 := by norm_num
theorem zigzag_peak_right : (0 : ℕ) < 1 := by norm_num

theorem G_determinant : (34 : ℤ) * 13 - 21 * 21 = 1 := by norm_num
theorem H_determinant : (97 : ℤ) * (-50) - (-231) * 21 = 1 := by norm_num
theorem G_trace : (34 : ℤ) + 13 = 47 := by norm_num
theorem H_trace : (97 : ℤ) + (-50) = 47 := by norm_num
theorem ambient_tangent_dimension : (8 : ℕ) = 8 := rfl
theorem gauge_rank : (3 : ℕ) = 3 := rfl
theorem character_Jacobian_rank : (5 : ℕ) = 5 := rfl
theorem character_kernel_rank : 8 - 5 = (3 : ℕ) := by norm_num
theorem GL2_quotient_rank : 8 - 3 = (5 : ℕ) := by norm_num
theorem SL2_tangent_rank : 8 - 2 = (6 : ℕ) := by norm_num
theorem SL2_character_rank : 6 - 3 = (3 : ℕ) := by norm_num
theorem trace_determinant_split : 3 + 2 = (5 : ℕ) := by norm_num
theorem mixed_trace_derivative : (-2646 : ℤ) ≠ 0 := by norm_num
theorem witness_H_trace : (1733 / 17 : ℚ) + (-934 / 17) = 47 := by norm_num
theorem witness_H_determinant :
    (1733 / 17 : ℚ) * (-934 / 17) - (-77091 / 289) * 21 = 1 := by norm_num
theorem witness_mixed_trace :
    (34 : ℚ) * (1733 / 17) + 21 * 21 + 21 * (-77091 / 289) + 13 * (-934 / 17)
      = -696202 / 289 := by norm_num
theorem ping_pong_gap : min (2 : ℚ) (min (1/4) 2) = 1/4 := by norm_num
theorem congruence_orders_start : (3 : ℕ) = 3 := rfl
theorem congruence_order_four : (12 : ℕ) = 12 := rfl
theorem congruence_order_eight : 12 * 8 = (96 : ℕ) := by norm_num
theorem congruence_order_sixteen : 96 * 8 = (768 : ℕ) := by norm_num
theorem congruence_order_thirtytwo : 768 * 8 = (6144 : ℕ) := by norm_num
theorem congruence_order_sixtyfour : 6144 * 8 = (49152 : ℕ) := by norm_num

theorem sym2_G_trace : 1156 + 883 + 169 = (2208 : ℤ) := by norm_num
theorem sym2_H_trace : 9409 - 9701 + 2500 = (2208 : ℤ) := by norm_num
theorem sym2_product_trace : (3104643 : ℤ) = 3104643 := rfl
theorem sym2_dimension : (3 : ℕ) = 3 := rfl
theorem sym2_centralizer_dimension : 9 - 8 = (1 : ℕ) := by norm_num
theorem Veronese_sample : (-2 : ℚ) * (3/2 - 7/4)^2 = -1/8 := by norm_num
theorem Veronese_sample_nonzero : (-1/8 : ℚ) ≠ 0 := by norm_num
theorem lifted_jet_value : (9324504 : ℤ) ≠ 0 := by norm_num

theorem coefficient_rank : (2 : ℕ) = 2 := rfl
theorem constant_section_rank : 4 * 2 = (8 : ℕ) := by norm_num
theorem extension_block_rank : (2 : ℕ) = 2 := rfl
theorem Jordan_power_two : (2 : ℤ) = 1 + 1 := by norm_num
theorem Jordan_power_three : (3 : ℤ) = 1 + 1 + 1 := by norm_num
theorem Jordan_growth_bounded_two : (2 : ℕ) ≤ 2^1 := by norm_num
theorem Selberg_index_shift : 0 + 1 = (1 : ℕ) := by norm_num

theorem ambient_mod_four_order : (48 : ℕ) = 48 := rfl
theorem open_mod_four_order : (12 : ℕ) = 12 := rfl
theorem open_index : 48 / 12 = (4 : ℕ) := by norm_num
theorem Iwasawa_coset_rank : (4 : ℕ) = 4 := rfl
theorem analytic_dimension : (3 : ℕ) = 3 := rfl
theorem regular_top_degree : (3 : ℕ) = 3 := rfl
theorem coinduced_degree : (0 : ℕ) = 0 := rfl
theorem degree_relocation : (0 : ℕ) ≠ 3 := by norm_num
theorem regular_mod_two_rank : (1 : ℕ) = 1 := rfl
theorem top_Bockstein_target_rank : (0 : ℕ) = 0 := rfl

inductive FoldStage where
  | source | quotient | quotientWithFibre | relift
  deriving DecidableEq

theorem quotient_is_not_source : FoldStage.quotient ≠ .source := by decide
theorem quotient_is_not_reconstructive_fold : FoldStage.quotient ≠ .quotientWithFibre := by decide
theorem fibre_is_not_relift : FoldStage.quotientWithFibre ≠ .relift := by decide

inductive SpectralAuthority where
  | visibility | heldoutDetection | nativeProof | sourceBoundedProof | formalProof
  deriving DecidableEq

theorem spectrum_is_not_proof : SpectralAuthority.visibility ≠ .nativeProof := by decide
theorem heldout_is_not_completeness : SpectralAuthority.heldoutDetection ≠ .formalProof := by decide

inductive IncidenceStage where
  | unsignedList | signedBoundary | chainComplex | HodgeOperator
  deriving DecidableEq

theorem incidence_is_not_boundary : IncidenceStage.unsignedList ≠ .signedBoundary := by decide
theorem boundary_is_not_chain_without_square : IncidenceStage.signedBoundary ≠ .chainComplex := by decide
theorem list_is_not_Hodge : IncidenceStage.unsignedList ≠ .HodgeOperator := by decide

inductive CoefficientObject where
  | function | measure | groupAlgebra | distribution | sheaf
  deriving DecidableEq

theorem function_is_not_measure : CoefficientObject.function ≠ .measure := by decide
theorem function_is_not_group_algebra : CoefficientObject.function ≠ .groupAlgebra := by decide
theorem measure_is_not_sheaf : CoefficientObject.measure ≠ .sheaf := by decide
theorem distribution_is_not_function : CoefficientObject.distribution ≠ .function := by decide

inductive GroupReceiver where
  | openP | ambientSL2Z2 | generalLattice | arbitraryProfinite
  deriving DecidableEq

theorem open_is_not_ambient : GroupReceiver.openP ≠ .ambientSL2Z2 := by decide
theorem selected_is_not_general_lattice : GroupReceiver.openP ≠ .generalLattice := by decide
theorem ambient_is_not_arbitrary : GroupReceiver.ambientSL2Z2 ≠ .arbitraryProfinite := by decide

inductive DualityStage where
  | coefficientConcentration | finiteCohomologicalDimension | CohenMacaulay | solidDuality
  deriving DecidableEq

theorem concentration_is_not_finite_cd : DualityStage.coefficientConcentration ≠ .finiteCohomologicalDimension := by decide
theorem concentration_is_not_CM : DualityStage.coefficientConcentration ≠ .CohenMacaulay := by decide
theorem concentration_is_not_duality : DualityStage.coefficientConcentration ≠ .solidDuality := by decide
theorem finite_cd_is_not_duality : DualityStage.finiteCohomologicalDimension ≠ .solidDuality := by decide

inductive TransferStage where
  | formalEulerProduct | traceClassOperator | codingDeterminant | fullTraceFormula
  deriving DecidableEq

theorem formal_product_is_not_trace_class : TransferStage.formalEulerProduct ≠ .traceClassOperator := by decide
theorem coding_is_not_full_trace_formula : TransferStage.codingDeterminant ≠ .fullTraceFormula := by decide

inductive RankStage where
  | traceRank | flagMap | dominatedGap | AnosovRepresentation | rigidity
  deriving DecidableEq

theorem trace_rank_is_not_rigidity : RankStage.traceRank ≠ .rigidity := by decide
theorem flag_is_not_Anosov : RankStage.flagMap ≠ .AnosovRepresentation := by decide
theorem gap_is_not_rigidity : RankStage.dominatedGap ≠ .rigidity := by decide

inductive GlobalClaim where
  | selectedSchottky | selectedSolid | generalReconstruction | classicHodge
  deriving DecidableEq

theorem selected_is_not_general : GlobalClaim.selectedSchottky ≠ .generalReconstruction := by decide
theorem selected_is_not_classic_Hodge : GlobalClaim.selectedSolid ≠ .classicHodge := by decide

end EnvLean.Theory138Core
