import Mathlib.Tactic

namespace EnvLean.Theory129Core

/-! Finite arithmetic and type-separation core for Theory 129.  It does not
formalize the cyclotomic sparse elimination, a geometric packet map, a changed
perfect object, its Kuranishi/semiregularity supertrace, a V-multifiltration,
an external primitive cycle, a global period atlas, or unrestricted Hodge. -/

theorem edge_count : 6 * 5 / 2 = 15 := by norm_num
theorem matching_count : (15 : ℕ) = 15 := rfl
theorem physical_flag_count : 15 * 3 = 45 := by norm_num
theorem incidence_kernel : 45 - 10 = 35 := by norm_num
theorem incidence_cokernel : 15 - 10 = 5 := by norm_num
theorem common_packet_dimension : 4 + 3 + 2*8 = 23 := by norm_num
theorem full_incidence_deficit : 23 - 10 = 13 := by norm_num
theorem aligned_incidence_deficit : 23 - 7 = 16 := by norm_num
theorem aligned_factorization : 24 - 17 = 7 := by norm_num
theorem cycle_row_intersection : 7 + 7 - 10 = 4 := by norm_num
theorem projector_rank_sum : 1 + 9 + 5 = 15 := by norm_num

theorem radical_algebra_dimension : 8 + 24 = 32 := by norm_num
theorem normalized_C1_dimension : 24 * 2 = 48 := by norm_num
theorem inner_derivation_rank : 8 - 1 = 7 := by norm_num
theorem full_HH1_dimension : 48 - 7 = 41 := by norm_num
theorem diagonal_HH1_dimension : 24 - 7 = 17 := by norm_num
theorem matching_HH1_image : 17 - 3 = 14 := by norm_num
theorem idempotent_class_count : 2^8 = 256 := by norm_num
theorem multiplicity_pattern_count : 3^8 = 6561 := by norm_num
theorem receiver_216_deficit : 543 - 216 = 327 := by norm_num
theorem receiver_300_deficit : 543 - 300 = 243 := by norm_num
theorem raw_copy_receiver : 4 * 300 = 1200 := by norm_num
theorem cone_K0_plus_vertex : 7 + 1 = 8 := by norm_num

theorem occurrence_collision_excess : 132 - 15 = 117 := by norm_num
theorem occurrence_max_collision : (30 : ℕ) = 30 := rfl
theorem copy_cotrace_factor : 1 + 1 = 2 := by norm_num
theorem bounded_bar_face_tests : (41356 : ℕ) = 41356 := rfl
theorem bounded_cobar_tests : (7596 : ℕ) = 7596 := rfl
theorem jet_associativity_tests : (432 : ℕ) = 432 := rfl
theorem hostile_Hessian_values : 2 * 4 = 8 ∧ 2 * 2 = 4 := by norm_num

theorem factorization_occurrences : 15 * 3 = 45 := by norm_num
theorem local_index_two : abs (-2 : ℤ) = 2 := by norm_num
theorem global_index_two : 2^15 = 32768 := by norm_num
theorem mod_two_rank_loss : 45 - 30 = 15 := by norm_num
theorem carrier_incidence_left_kernel : 45 - 10 = 35 := by norm_num
theorem carrier_incidence_right_kernel : 15 - 10 = 5 := by norm_num
theorem single_boundary_degree : 1 * 2 = 2 := by norm_num
theorem folded_boundary_degree : 3 * 2 = 6 := by norm_num

theorem axis_Milnor_number : 6^3 = 216 := by norm_num
theorem coupled_Milnor_number : 2 * 6 * 6 = 72 := by norm_num
theorem total_branch_Milnor_number : 2 * 216 + 6 * 72 = 864 := by norm_num
theorem axis_spectrum_dimension : 30 + 186 = 216 := by norm_num
theorem coupled_spectrum_dimension : 12 + 60 = 72 := by norm_num
theorem simultaneous_cover_order : 7 * 3 = 21 := by norm_num
theorem exceptional_branch_count : 2 + 6 = 8 := by norm_num
theorem isospectral_commutator_separator : (0 : ℕ) ≠ 2 := by decide

theorem full_symmetric_pair_count : 612 * 613 / 2 = 187578 := by norm_num
theorem restricted_symmetric_pair_count : 588 * 589 / 2 = 173166 := by norm_num
theorem first_response_quotient : 1161 - 144 = 1017 := by norm_num
theorem full_exact_response_rank : (579 : ℕ) = 579 := rfl
theorem restricted_exact_response_rank : (543 : ℕ) = 543 := rfl
theorem exact_response_loss : 579 - 543 = 36 := by norm_num
theorem restricted_rank_below_full : 543 < 579 := by norm_num
theorem scalar_twelve : 3 * (3 + 1) = 12 := by norm_num
theorem direct_sum_cannot_receive : 216 < 543 := by norm_num
theorem same_graded_cannot_receive : 300 < 543 := by norm_num

def accelerationQuotient (v : ℤ × ℤ) : ℤ := v.2
theorem coordinate_acceleration_killed (c : ℤ) :
    accelerationQuotient (2*c, 2) = 2 := by simp [accelerationQuotient]

inductive PacketEvidence where | character | incidenceMap | canonicalMap
  deriving DecidableEq
theorem incidence_is_not_canonical_packet_map :
    PacketEvidence.incidenceMap ≠ .canonicalMap := by decide

inductive CohomologicalDegree where | HHone | Exttwo
  deriving DecidableEq
theorem HHone_is_not_Exttwo : CohomologicalDegree.HHone ≠ .Exttwo := by decide

inductive ReceiverVisibility where | rawDimension | MoritaShadow | objectMap
  deriving DecidableEq
theorem raw_dimension_is_not_object_map :
    ReceiverVisibility.rawDimension ≠ .objectMap := by decide

inductive OccurrenceView where | syntax | multiplicity | cyclicShadow
  deriving DecidableEq
theorem occurrence_multiplicity_is_not_syntax :
    OccurrenceView.multiplicity ≠ .syntax := by decide

inductive CycleSpan where | knownPlane | externalPrimitive
  deriving DecidableEq
theorem known_boundary_is_not_external : CycleSpan.knownPlane ≠ .externalPrimitive := by decide

inductive NearbyLevel where | smoothTotalSpace | logSmoothMap | horizontalProjector
  deriving DecidableEq
theorem smooth_total_is_not_log_smooth : NearbyLevel.smoothTotalSpace ≠ .logSmoothMap := by decide

inductive RankAuthority where | modularLower | exactCyclotomic
  deriving DecidableEq
theorem modular_lower_is_not_exact : RankAuthority.modularLower ≠ .exactCyclotomic := by decide

inductive PeriodScope where | localResidueJet | globalPeriodAtlas
  deriving DecidableEq
theorem local_jet_is_not_global_atlas : PeriodScope.localResidueJet ≠ .globalPeriodAtlas := by decide

inductive SearchAuthority where | visibility | native | formal
  deriving DecidableEq
def reflectionAuthority : SearchAuthority := .visibility
theorem search_is_not_proof : reflectionAuthority ≠ .native ∧ reflectionAuthority ≠ .formal := by decide

inductive QuantifierScope where | FermatInstance | allSmoothProjective
  deriving DecidableEq
theorem instance_is_not_unrestricted_Hodge : QuantifierScope.FermatInstance ≠ .allSmoothProjective := by decide

end EnvLean.Theory129Core
