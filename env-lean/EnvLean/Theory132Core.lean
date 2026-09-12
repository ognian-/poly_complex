import Mathlib.Tactic

namespace EnvLean.Theory132Core

/-! Finite arithmetic and type-separation core for Theory 132.  This does not
formalize imported analytic theorems, a multi-carrier higher-Chow boundary,
a selected nearby class, an infinite measured-groupoid theorem, or
unrestricted Hodge. -/

theorem trivalent_branch_count : (3 : ℕ) = 3 := rfl
theorem trivalent_determinant_balance : (2 : ℤ) - 1 - 1 = 0 := by norm_num
theorem trivalent_wall_rank : (2 : ℕ) = 2 := rfl
theorem nontrivalent_first_scaled_det : 2 * (1 : ℚ) = 2 := by norm_num
theorem nontrivalent_second_scaled_det : 3 * (2 / 3 : ℚ) = 2 := by norm_num
theorem first_normal_Schur : (1 / 4 : ℚ) = 1 / 4 := rfl
theorem second_normal_Schur : (1 / 9 : ℚ) = 1 / 9 := rfl
theorem normal_square_ratio : (1 / 4 : ℚ) / (1 / 9) = 9 / 4 := by norm_num
theorem rank_skip_intersection : 2 + 2 - 3 = 1 := by norm_num
theorem wall_holonomy_order : (4 : ℕ) = 4 := rfl
theorem distortion_trace : (1 : ℚ) + 4 = 5 := by norm_num
theorem distortion_determinant : (1 : ℚ) * 4 = 4 := by norm_num
theorem metric_x_length_squared : (4 : ℕ) = 4 := rfl
theorem metric_y_length_squared : 4 + 1 = 5 := by norm_num
theorem metric_cosine_squared : (4 : ℚ)^2 / (4 * 5) = 4 / 5 := by norm_num
theorem metric_area_squared : 4 * 5 - 4^2 = 4 := by norm_num
theorem singular_metric_rank : (1 : ℕ) = 1 := rfl
theorem singular_determinant_order : (2 : ℕ) = 2 := rfl

theorem axis_boundary_positive_terms : (7 : ℕ) = 7 := rfl
theorem axis_boundary_negative_terms : (7 : ℕ) = 7 := rfl
theorem axis_boundary_degree : (7 : ℤ) - 7 = 0 := by norm_num
theorem carrier_generator_count : 7 + 7 = 14 := by norm_num
theorem carrier_image_rank : 2 * 7 - 1 = 13 := by norm_num
theorem carrier_quotient_dimension : 7^2 - 13 = 36 := by norm_num
theorem line_self_intersection : (2 : ℤ) - 7 = -5 := by norm_num
theorem same_Fourier_pairing : (-1 / 7 : ℚ) = -1 / 7 := rfl
theorem cross_Fourier_pairing : (1 / 7 : ℚ) = 1 / 7 := rfl
theorem mixed_Picard_witness : 2 * ((-1 / 7 : ℚ) - 1 / 7) = -4 / 7 := by norm_num
theorem interpolation_midpoint : (63 / 64 : ℚ) ≠ 0 := by norm_num
theorem triangle_boundary_sum : (1 : ℤ) + 1 + 1 - 1 - 1 - 1 = 0 := by norm_num

theorem old_branch_Milnor : 2 * 6^2 = 72 := by norm_num
theorem extra_branch_Milnor : 6^2 = 36 := by norm_num
theorem suspended_Milnor : 72 * 36 = 2592 := by norm_num
theorem Hodge_bin_zero : (1 : ℕ) = 1 := rfl
theorem Hodge_bin_one : (435 : ℕ) = 435 := rfl
theorem Hodge_bin_middle : (1720 : ℕ) = 1720 := rfl
theorem Hodge_bin_sum : 1 + 435 + 1720 + 435 + 1 = 2592 := by norm_num
theorem Hodge_bin_symmetry_outer : (1 : ℕ) = 1 := rfl
theorem Hodge_bin_symmetry_inner : (435 : ℕ) = 435 := rfl
theorem cyclotomic_half_rank : 2592 / 2 = 1296 := by norm_num
theorem coupling_first_remainder : (0 : ℕ) = 0 := rfl
theorem coupling_second_remainder : (48 : ℕ) = 48 := rfl
theorem coupling_second_scalar : (12 : ℤ) ≠ 0 := by norm_num

theorem SL2_F2_order : (6 : ℕ) = 6 := rfl
theorem SL2_mod4_order : 6 * 8 = 48 := by norm_num
theorem SL2_mod8_order : 48 * 8 = 384 := by norm_num
theorem SL2_mod16_order : 384 * 8 = 3072 := by norm_num
theorem congruence_kernel_order : (8 : ℕ) = 8 := rfl
theorem sl2_F2_dimension_cardinality : 2^3 = 8 := by norm_num
theorem completed_bistage_count : 5 * 4 = 20 := by norm_num
theorem Haar_valuation_level_one : -(3 * 1 - 2 : ℤ) = -1 := by norm_num
theorem Haar_valuation_level_four : -(3 * 4 - 2 : ℤ) = -10 := by norm_num
theorem derived_hostile_stage_count : (8 : ℕ) = 8 := rfl
theorem finite_ED_section_count : 5 * 3 * 3 = 45 := by norm_num
theorem cylinder_pairing_count : 4 * 4 = 16 := by norm_num
theorem Cayley_diameter_one : (3 : ℕ) = 3 := rfl
theorem Cayley_diameter_two : (6 : ℕ) = 6 := rfl
theorem Cayley_diameter_three : (12 : ℕ) = 12 := rfl
theorem Cayley_diameter_four : (16 : ℕ) = 16 := rfl
theorem finite_class_counts_sum : 3 + 10 + 30 = 43 := by norm_num

theorem finite_action_order : (6 : ℕ) = 6 := rfl
theorem finite_action_points : (3 : ℕ) = 3 := rfl
theorem stabilizer_order : (2 : ℕ) = 2 := rfl
theorem Schreier_labelled_edges : 3 * 3 = 9 := by norm_num
theorem invariant_transport_panels : 5 * 5 = 25 := by norm_num
theorem action_groupoid_arrows : 3 * 6 = 18 := by norm_num
theorem action_groupoid_mass : (1 / 2 : ℚ) ≠ 1 := by norm_num
theorem orbital_dimension : (2 : ℕ) = 2 := rfl
theorem Hecke_O_square_diagonal : 2 + 0 = 2 := by norm_num
theorem Hecke_O_square_off_diagonal : 0 + 1 = 1 := by norm_num
theorem orbital_trace_one : 2 + 2 * (-1 : ℤ) = 0 := by norm_num
theorem orbital_trace_two : 2^2 + 2 * (-1 : ℤ)^2 = 6 := by norm_num
theorem orbital_trace_three : 2^3 + 2 * (-1 : ℤ)^3 = 6 := by norm_num

theorem representation_tangent_dimension : 2 * 4 = 8 := by norm_num
theorem gauge_rank : (3 : ℕ) = 3 := rfl
theorem deformation_H0 : 4 - 3 = 1 := by norm_num
theorem deformation_H1 : 8 - 3 = 5 := by norm_num
theorem character_Jacobian_rank : (5 : ℕ) = 5 := rfl
theorem character_kernel_dimension : 8 - 5 = 3 := by norm_num
theorem identity_gauge_rank : (0 : ℕ) = 0 := rfl
theorem identity_deformation_H1 : 8 - 0 = 8 := by norm_num
theorem identity_character_rank : (2 : ℕ) = 2 := rfl
theorem identity_character_kernel : 8 - 2 = 6 := by norm_num
theorem Hecke_weight_panels : 7 * 7 = 49 := by norm_num
theorem degree_lift_C0 : 3 * 4 = 12 := by norm_num
theorem degree_lift_C1 : 3 * 8 = 24 := by norm_num
theorem degree_lift_H0 : 3 * 1 = 3 := by norm_num
theorem degree_lift_H1 : 3 * 5 = 15 := by norm_num

theorem Bernoulli_state_count : 2^3 = 8 := by norm_num
theorem Palm_parameter_count : (5 : ℕ) = 5 := rfl
theorem Campbell_basis_count : 5 * 8 = 40 := by norm_num
theorem Palm_groupoid_objects : (4 : ℕ) = 4 := rfl
theorem Palm_groupoid_arrows : (1 + 2 + 2 + 3 : ℕ) = 8 := by norm_num
theorem Palm_half_laws_meet : ((1 / 2 : ℚ)^2) = (1 - 1 / 2)^3 + (1 / 2)^3 := by norm_num
theorem Palm_generic_difference : ((1 - 1 / 3 : ℚ) * (1 - 2 / 3)) = 2 / 9 := by norm_num
theorem Palm_trace_panel_count : 5 * 8 = 40 := by norm_num
theorem modular_twisted_balance : (1 / 2 : ℚ) = 1 / 2 := rfl

theorem hyperbolic_trace : (3 : ℕ) > 2 := by norm_num
theorem hyperbolic_trace_second : 3^2 - 2 = 7 := by norm_num
theorem hyperbolic_trace_third : 3 * 7 - 3 = 18 := by norm_num
theorem periodic_trace_rows : (20 : ℕ) = 20 := rfl
theorem zeta_coefficient_count : 16 + 1 = 17 := by norm_num
theorem cyclic_pressure_Hessian : (0 : ℤ) = 0 := rfl
theorem Hecke_Fredholm_z2 : (3 : ℕ) = 3 := rfl
theorem Hecke_Fredholm_z3 : (2 : ℕ) = 2 := rfl
theorem Hecke_Fredholm_recurrence_z4 : 3 * 3 + 2 * 0 = 9 := by norm_num

theorem reflection_rule_count : 57 + 9 = 66 := by norm_num
theorem reflection_signature_count : (35 : ℕ) = 35 := rfl
theorem strict_pair_count : (0 : ℕ) = 0 := rfl
theorem relaxed_pair_count : (39 : ℕ) = 39 := rfl
theorem multi_candidate_count : (214 : ℕ) = 214 := rfl
theorem seeded_multi_count : (11 : ℕ) = 11 := rfl
theorem prospective_heldout_count : 30 * 16 = 480 := by norm_num
theorem independent_check_count : (33 : ℕ) = 33 := rfl

inductive MetricAuthority where | determinant | GramForm | relativeGram
  deriving DecidableEq
theorem determinant_is_not_Gram_form :
    MetricAuthority.determinant ≠ .GramForm := by decide

inductive MetricScope where | tangential | ambient
  deriving DecidableEq
theorem tangential_is_not_ambient_metric : MetricScope.tangential ≠ .ambient := by decide

inductive CycleScope where | homological | higherChow | rational
  deriving DecidableEq
theorem homological_is_not_higher_Chow : CycleScope.homological ≠ .higherChow := by decide
theorem higher_Chow_is_not_rational_equivalence : CycleScope.higherChow ≠ .rational := by decide

inductive NearbyScope where | wholeVHS | selectedClass
  deriving DecidableEq
theorem whole_VHS_is_not_selected_class : NearbyScope.wholeVHS ≠ .selectedClass := by decide

inductive DescentScope where | cyclotomicHalf | rationalFull
  deriving DecidableEq
theorem cyclotomic_half_is_not_rational_full : DescentScope.cyclotomicHalf ≠ .rationalFull := by decide

inductive CompletionConstructor where | solidification | derivedCompletion
  deriving DecidableEq
theorem solidification_is_not_derived_completion :
    CompletionConstructor.solidification ≠ .derivedCompletion := by decide

inductive MeasureReceiver where | integralSolid | realHaar | HilbertL2
  deriving DecidableEq
theorem integral_solid_is_not_real_Haar : MeasureReceiver.integralSolid ≠ .realHaar := by decide
theorem real_Haar_is_not_L2 : MeasureReceiver.realHaar ≠ .HilbertL2 := by decide

inductive ProfiniteScope where | relativeTwoAdic | fullProfinite
  deriving DecidableEq
theorem relative_completion_is_not_full_profinite :
    ProfiniteScope.relativeTwoAdic ≠ .fullProfinite := by decide

inductive GroupView where | stabilizerLaw | SchreierLaw | actionGroupoid | orbitalSpectrum
  deriving DecidableEq
theorem stabilizer_is_not_Schreier : GroupView.stabilizerLaw ≠ .SchreierLaw := by decide
theorem groupoid_is_not_orbital_spectrum : GroupView.actionGroupoid ≠ .orbitalSpectrum := by decide

inductive RootLaw where | Palm | ordinary
  deriving DecidableEq
theorem Palm_is_not_ordinary_root_law : RootLaw.Palm ≠ .ordinary := by decide

inductive GraphReceiver where | factorGraph | IRS_Schreier
  deriving DecidableEq
theorem factor_graph_is_not_IRS_Schreier : GraphReceiver.factorGraph ≠ .IRS_Schreier := by decide

inductive RepresentationPoint where | regular | stabilizerJump
  deriving DecidableEq
theorem regular_point_is_not_stabilizer_jump : RepresentationPoint.regular ≠ .stabilizerJump := by decide

inductive DynamicalProjection where | Cartan | stableJordan | boundaryFlag
  deriving DecidableEq
theorem Cartan_is_not_stable_Jordan : DynamicalProjection.Cartan ≠ .stableJordan := by decide
theorem stable_Jordan_is_not_boundary_flag : DynamicalProjection.stableJordan ≠ .boundaryFlag := by decide

inductive TraceScope where | finiteOrbit | globalSelberg
  deriving DecidableEq
theorem finite_trace_is_not_global_Selberg : TraceScope.finiteOrbit ≠ .globalSelberg := by decide

inductive SearchAuthority where | visibility | nativeProof | formalProof
  deriving DecidableEq
def reflectionAuthority : SearchAuthority := .visibility
theorem search_is_not_proof :
    reflectionAuthority ≠ .nativeProof ∧ reflectionAuthority ≠ .formalProof := by decide

inductive HodgeScope where | selectedFermatPacket | allSmoothProjective
  deriving DecidableEq
theorem campaign_is_not_unrestricted_Hodge :
    HodgeScope.selectedFermatPacket ≠ .allSmoothProjective := by decide

end EnvLean.Theory132Core
