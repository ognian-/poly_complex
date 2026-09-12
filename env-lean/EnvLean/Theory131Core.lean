import Mathlib.Tactic

namespace EnvLean.Theory131Core

/-! Finite arithmetic and type-separation core for Theory 131. This file does
not formalize an Atiyah supertrace, rational equivalence, higher regulator,
global period atlas, global semistable model, Gram wall transport, tropical
Hurwitz comparison, or unrestricted Hodge. -/

theorem Ext2_self_sector : 8 * 27 = 216 := by norm_num
theorem Ext2_distance_one_sector : 12 * 14 + 12 * 13 = 324 := by norm_num
theorem Ext2_distance_two_sector : 24 * 1 = 24 := by norm_num
theorem Ext2_total : 216 + 324 + 24 = 564 := by norm_num
theorem projected_receiver_residual : 564 - 543 = 21 := by norm_num
theorem point_orbit_partition : 3 + 3 + 6 + 3 + 3 + 6 = 24 := by norm_num
theorem residual_candidate_dimension : 24 - 3 = 21 := by norm_num
theorem residual_candidate_count : (4 : ℕ) = 4 := rfl
theorem abstract_completion_count : 21 + 1 = 22 := by norm_num

theorem matching_occurrence_dimension : 720 + 2*1080 + 6*60 = 3240 := by norm_num
theorem matching_relation_dimension : 3240 - 1860 = 1380 := by norm_num
theorem Cech_C0 : (3240 : ℕ) = 3240 := rfl
theorem Cech_C1 : (1980 : ℕ) = 1980 := rfl
theorem Cech_C2 : (1200 : ℕ) = 1200 := rfl
theorem Cech_C3 : (900 : ℕ) = 900 := rfl
theorem Cech_C4 : (360 : ℕ) = 360 := rfl
theorem Cech_C5 : (60 : ℕ) = 60 := rfl
theorem Cech_Euler : (3240 : ℤ) - 1980 + 1200 - 900 + 360 - 60 = 1860 := by norm_num
theorem Cech_exact_C0 : 3240 - 1380 = 1860 := by norm_num
theorem Cech_exact_C1 : 1980 - 1380 - 600 = 0 := by norm_num
theorem Cech_exact_C2 : 1200 - 600 - 600 = 0 := by norm_num
theorem Cech_exact_C3 : 900 - 600 - 300 = 0 := by norm_num
theorem Cech_exact_C4 : 360 - 300 - 60 = 0 := by norm_num
theorem Cech_exact_C5 : 60 - 60 = 0 := by norm_num
theorem S6_intertwiner_dimension : (9 : ℕ) = 9 := rfl
theorem S6_intertwiner_determinant : abs (-200000000 : ℤ) = 200000000 := by norm_num

theorem marked_jet_tests : 2^3 * 4^2 = 128 := by norm_num
theorem hostile_Hessian_first : 2 * 2 = 4 := by norm_num
theorem hostile_Hessian_second : 2^2 * 2 = 8 := by norm_num
theorem hostile_cyclic_defect : ((4 : ℤ) - 8) / 2 = -2 := by norm_num
theorem relative_Hessian_dimension : 579 - 543 = 36 := by norm_num
theorem normal_quotient_dimension : 612 - 588 = 24 := by norm_num
theorem selected_cubic_rank : (24 : ℕ) = 24 := rfl

theorem mu3_scaled_covolume : (3 : ℕ) = 3 := rfl
theorem mu3_cone_count : (3 : ℕ) = 3 := rfl
theorem mu3_relative_determinant : 3 / 3 = 1 := by norm_num
theorem mu7_scaled_covolume : 7^2 = 49 := by norm_num
theorem mu7_cone_count : (5 : ℕ) = 5 := rfl
theorem mu7_relative_determinant : 49 / 49 = 1 := by norm_num
theorem local_SNC_chart_count : 3 + 3*5 = 18 := by norm_num

theorem Catalan_C1 : Nat.choose 2 1 / 2 = 1 := by native_decide
theorem Catalan_C2 : Nat.choose 4 2 / 3 = 2 := by native_decide
theorem Catalan_C3 : Nat.choose 6 3 / 4 = 5 := by native_decide
theorem Catalan_C4 : Nat.choose 8 4 / 5 = 14 := by native_decide
theorem Catalan_C5 : Nat.choose 10 5 / 6 = 42 := by native_decide
theorem Catalan_C6 : Nat.choose 12 6 / 7 = 132 := by native_decide
theorem Catalan_C7 : Nat.choose 14 7 / 8 = 429 := by native_decide
theorem Catalan_C8 : Nat.choose 16 8 / 9 = 1430 := by native_decide
theorem Catalan_n3_chart_edges : (3-1) * 5 / 2 = 5 := by norm_num
theorem Catalan_n4_chart_edges : (4-1) * 14 / 2 = 21 := by norm_num
theorem Catalan_n5_chart_edges : (5-1) * 42 / 2 = 84 := by norm_num
theorem Catalan_n3_common_edges : Nat.choose 4 1 = 4 := by native_decide
theorem Catalan_n4_common_edges : Nat.choose 6 2 = 15 := by native_decide
theorem Catalan_n5_common_edges : Nat.choose 8 3 = 56 := by native_decide
theorem genus2_theta_determinant : 2 * 2 * 2 = 8 := by norm_num
theorem genus2_dumbbell_scaled_determinant : 2 * 1 * 2 = 4 := by norm_num
theorem theta_multiplicity : 8 / 2^3 = 1 := by norm_num
theorem dumbbell_multiplicity : 2 * 2 / 2^2 = 1 := by norm_num
theorem matching_graph_edges : 15 * 6 / 2 = 45 := by norm_num
theorem matching_graph_genus : 45 - 15 + 1 = 31 := by norm_num
theorem matching_gonality_bound : (31 + 1) / 2 + 1 = 17 := by norm_num

theorem reflection_schema_count : 39 + 6 = 45 := by norm_num
theorem reflection_signature_count : (20 : ℕ) = 20 := rfl
theorem reflection_candidate_count : (35 : ℕ) = 35 := rfl
theorem reflection_one_axis_count : (11 : ℕ) = 11 := rfl
theorem reflection_two_axis_count : 11 + 9 = 20 := by norm_num
theorem prospective_heldout_count : 16 * 20 = 320 := by norm_num
theorem independent_check_count : (17 : ℕ) = 17 := rfl

inductive CoordinateAuthority where | skeleton | chainRepresentative
  deriving DecidableEq
theorem skeleton_is_not_chain_representative :
    CoordinateAuthority.skeleton ≠ .chainRepresentative := by decide

inductive ResidualAuthority where | dimensionBound | intrinsicKernel
  deriving DecidableEq
theorem residual_bound_is_not_kernel :
    ResidualAuthority.dimensionBound ≠ .intrinsicKernel := by decide

inductive CycleEquivalence where | homological | rational | higherChow
  deriving DecidableEq
theorem homological_is_not_rational_equivalence :
    CycleEquivalence.homological ≠ .rational := by decide

inductive PeriodScope where | localGerm | globalAtlas
  deriving DecidableEq
theorem local_period_is_not_global : PeriodScope.localGerm ≠ .globalAtlas := by decide

inductive ResolutionScope where | localToric | globalSemistable
  deriving DecidableEq
theorem local_fan_is_not_global_model :
    ResolutionScope.localToric ≠ .globalSemistable := by decide

inductive NearbyScope where | strictMultiV | rationalDescent
  deriving DecidableEq
theorem strict_multiV_is_not_rational_descent :
    NearbyScope.strictMultiV ≠ .rationalDescent := by decide

inductive CatalanIncidence where | adjacentSwap | TamariRotation
  deriving DecidableEq
theorem wall_incidence_is_not_Tamari :
    CatalanIncidence.adjacentSwap ≠ .TamariRotation := by decide

inductive MetricShadow where | normalizedVolume | GramShape
  deriving DecidableEq
theorem multiplicity_is_not_Gram_shape :
    MetricShadow.normalizedVolume ≠ .GramShape := by decide

inductive BranchCarrier where | combinatorialSet | metricMultiset
  deriving DecidableEq
theorem branch_set_is_not_metric_multiset :
    BranchCarrier.combinatorialSet ≠ .metricMultiset := by decide

inductive NumberMeaning where | dimension | characterOrder | degreeBound
  deriving DecidableEq
theorem dimension_is_not_character_order :
    NumberMeaning.dimension ≠ .characterOrder := by decide
theorem dimension_is_not_degree_bound :
    NumberMeaning.dimension ≠ .degreeBound := by decide

inductive ChartRelation where | partialChart | equivalenceChart
  deriving DecidableEq
theorem partial_chart_is_not_equivalence :
    ChartRelation.partialChart ≠ .equivalenceChart := by decide

inductive SearchAuthority where | visibility | nativeProof | formalProof
  deriving DecidableEq
def reflectionAuthority : SearchAuthority := .visibility
theorem search_is_not_proof :
    reflectionAuthority ≠ .nativeProof ∧ reflectionAuthority ≠ .formalProof := by decide

inductive HodgeScope where | FermatFourfold | allSmoothProjective
  deriving DecidableEq
theorem campaign_is_not_unrestricted_Hodge :
    HodgeScope.FermatFourfold ≠ .allSmoothProjective := by decide

end EnvLean.Theory131Core
