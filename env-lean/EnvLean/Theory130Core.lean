import Mathlib.Tactic

namespace EnvLean.Theory130Core

/-! Finite arithmetic and strict type-separation core for Theory 130.  This
does not formalize the cyclotomic sparse eliminations, the Atiyah/semiregularity
chain matrix, a strict multi-V module, a Chow or Abel--Jacobi relation, an
analytic period atlas, or unrestricted Hodge. -/

theorem plane_equation_count : (3 : ℕ) = 3 := rfl
theorem binary_factor_count : 3 * 2 = 6 := by norm_num
theorem cube_vertex_count : 2^3 = 8 := by norm_num
theorem cube_edge_count : 3 * 2^2 = 12 := by norm_num
theorem cube_square_count : 3 * 2 = 6 := by norm_num
theorem cube_flag_count : 12 * 2 = 24 := by norm_num
theorem adjacent_intersection_dimension : 2 - 1 = 1 := by norm_num
theorem central_Cech_dimension : 11 - 2 = 9 := by norm_num
theorem even_plane_count : 8 / 2 = 4 := by norm_num
theorem odd_plane_count : 8 / 2 = 4 := by norm_num
theorem strict_MC_composable_pairs : (0 : ℕ) = 0 := rfl
theorem equivariant_parameter_count : (3 : ℕ) = 3 := rfl
theorem gauge_zero_pattern_count : 2^3 = 8 := by norm_num

theorem twist10_Ext2 : 24 * 10 + 300 = 540 := by norm_num
theorem twist11_Ext2 : 24 * 11 + 300 = 564 := by norm_num
theorem receiver_crossing : 540 < 543 ∧ 543 ≤ 564 := by norm_num
theorem E11_degree0 : (8 : ℕ) = 8 := rfl
theorem E11_degree1 : 12 * (11 - 2) = 108 := by norm_num
theorem E11_degree2 : 24 * 11 + 300 = 564 := by norm_num
theorem E11_degree3 : 12 * (11 - 3) = 96 := by norm_num
theorem E11_degree4 : (24 : ℕ) = 24 := rfl
theorem cube_incidence_rank : 8 - 1 = 7 := by norm_num
theorem terminal_flag_rank : 3 * 6 = 18 := by norm_num
theorem EndH0 : 8 - 7 = 1 := by norm_num
theorem EndH1 : 108 - 7 = 101 := by norm_num
theorem EndH2 : 564 - 0 = 564 := by norm_num
theorem EndH3 : 96 - 18 = 78 := by norm_num
theorem EndH4 : 24 - 18 = 6 := by norm_num
theorem Euler_graded : (8 : ℤ) - 108 + 564 - 96 + 24 = 392 := by norm_num
theorem Euler_cohomology : (1 : ℤ) - 101 + 564 - 78 + 6 = 392 := by norm_num

theorem lift_locus_dimension : (588 : ℕ) = 588 := rfl
theorem normal_motion_rank : 3*2 + 6*4 = 30 := by norm_num
theorem line_incidence_conditions : 12 * 4 = 48 := by norm_num
theorem relative_edge_bundle_rank : (9 : ℕ) = 9 := rfl
theorem relative_plane_family_count : (8 : ℕ) = 8 := rfl
theorem relative_line_family_count : (12 : ℕ) = 12 := rfl
theorem symmetric_square_dimension : 588 * 589 / 2 = 173166 := by norm_num
theorem projected_response_rank : (543 : ℕ) = 543 := rfl
theorem response_receiver_residual : 564 - 543 = 21 := by norm_num
theorem projected_kernel_bound : 564 ≤ 543 + 21 := by norm_num

theorem selected_radical_dimension : (24 : ℕ) = 24 := rfl
theorem selected_symmetric_cube : 24 * 25 * 26 / 6 = 2600 := by norm_num
theorem lower_period_rank : (723 : ℕ) = 723 := rfl
theorem cubic_residual_rank : (24 : ℕ) = 24 := rfl
theorem formal_period_order : (3 : ℕ) = 3 := rfl

theorem axis_Milnor_dimension : 6^3 = 216 := by norm_num
theorem coupled_Milnor_dimension : 2 * 6 * 6 = 72 := by norm_num
theorem order21_cover : Nat.lcm 7 21 = 21 := by norm_num
theorem order42_branch_count : (6 : ℕ) = 6 := rfl
theorem axis_spectrum_partition : 30 + 186 = 216 := by norm_num
theorem coupled_spectrum_partition : 12 + 60 = 72 := by norm_num
theorem coupled_half_rank : 72 / 2 = 36 := by norm_num
theorem two_coupled_halves : 2 * 36 = 72 := by norm_num
theorem branch_holonomy_order : (7 : ℕ) = 7 := rfl
theorem Euler_phi21 : Nat.totient 21 = 12 := by native_decide
theorem primitive_order21_nonrational_half : ¬ 12 ∣ 30 := by norm_num

theorem Fermat_character_count : (6666 : ℕ) = 6666 := rfl
theorem Fermat_Hodge_sum : 6 + 1161 + 4332 + 1161 + 6 = 6666 := by norm_num
theorem rational_Hodge_character_count : (1860 : ℕ) = 1860 := rfl
theorem rational_Galois_orbits : 1860 / 6 = 310 := by norm_num
theorem perfect_matching_count : (15 : ℕ) = 15 := rfl
theorem plane_packet_dimension : 6^3 = 216 := by norm_num
theorem matching_packet_direct_sum : 15 * 216 = 3240 := by norm_num
theorem plane_relation_kernel : 3240 - 1860 = 1380 := by norm_num
theorem packet_membership_total : 720 + 1080 + 60 = 1860 := by norm_num
theorem packet_weighted_memberships : 720 + 2*1080 + 6*60 = 3240 := by norm_num
theorem nerve_vertex_count : (15 : ℕ) = 15 := rfl
theorem nerve_edge_count : 15 * 14 / 2 = 105 := by norm_num
theorem nerve_H2_dimension : 200 - 91 - 100 = 9 := by norm_num
theorem matching_graph_degree : (6 : ℕ) = 6 := rfl
theorem matching_graph_edges : 15 * 6 / 2 = 45 := by norm_num
theorem matching_graph_spectrum_dimension : 1 + 9 + 5 = 15 := by norm_num

theorem folded_response_tests : 5^4 + 3^10 = 59674 := by norm_num
theorem codiagonal_factor : 1 + 1 = 2 := by norm_num
theorem factor_map_determinant : abs (-2 : ℤ) = 2 := by norm_num
theorem factor_two_cokernel_order : (2 : ℕ) = 2 := rfl
theorem jet_basis_dimension_two : 1 + 2 + 2*3/2 = 6 := by norm_num
theorem reflection_rule_count : 38 + 10 = 48 := by norm_num
theorem reflection_family_count : (7 : ℕ) = 7 := rfl
theorem reflection_candidate_count : (10 : ℕ) = 10 := rfl
theorem reflection_partial_count : (3 : ℕ) = 3 := rfl
theorem hostile_control_count : (30 : ℕ) = 30 := rfl
theorem heldout_count : 15 * 20 = 300 := by norm_num
theorem heldout_hostile_count : 15 * 3 = 45 := by norm_num

inductive ChainModel where | ambientKoszul | hypersurfaceMF
  deriving DecidableEq
theorem ambient_is_not_hypersurface_MF :
    ChainModel.ambientKoszul ≠ .hypersurfaceMF := by decide

inductive MapAuthority where | receiverCapacity | chainMap
  deriving DecidableEq
theorem capacity_is_not_chain_map :
    MapAuthority.receiverCapacity ≠ .chainMap := by decide

inductive ObjectLevel where | associatedGraded | twistedPerfect
  deriving DecidableEq
theorem graded_is_not_twisted_object :
    ObjectLevel.associatedGraded ≠ .twistedPerfect := by decide

inductive ObstructionLevel where | firstOrderLift | KuranishiSecondOrder
  deriving DecidableEq
theorem first_order_is_not_Kuranishi :
    ObstructionLevel.firstOrderLift ≠ .KuranishiSecondOrder := by decide

inductive PeriodScope where | formalOrderThree | convergentAtlas
  deriving DecidableEq
theorem formal_period_is_not_global :
    PeriodScope.formalOrderThree ≠ .convergentAtlas := by decide

inductive NearbyLevel where | germSymmetry | strictMultiV | rationalNearby
  deriving DecidableEq
theorem germ_symmetry_is_not_strict_multiV :
    NearbyLevel.germSymmetry ≠ .strictMultiV := by decide
theorem cyclotomic_is_not_rational_nearby :
    NearbyLevel.strictMultiV ≠ .rationalNearby := by decide

inductive CycleScope where | cohomology | Chow | AbelJacobi
  deriving DecidableEq
theorem cohomology_relation_is_not_Chow_relation :
    CycleScope.cohomology ≠ .Chow := by decide

inductive TraceScope where | ordinaryChern | markedAtiyah
  deriving DecidableEq
theorem ordinary_trace_is_not_marked_trace :
    TraceScope.ordinaryChern ≠ .markedAtiyah := by decide

inductive SimilarityScope where | equalRank | equivariantMap
  deriving DecidableEq
theorem equal_rank_is_not_adapter :
    SimilarityScope.equalRank ≠ .equivariantMap := by decide

inductive SearchAuthority where | visibility | nativeProof | formalProof
  deriving DecidableEq
def reflectionAuthority : SearchAuthority := .visibility
theorem search_is_not_proof :
    reflectionAuthority ≠ .nativeProof ∧ reflectionAuthority ≠ .formalProof := by decide

inductive QuantifierScope where | FermatX7 | allSmoothProjective
  deriving DecidableEq
theorem Fermat_instance_is_not_unrestricted_Hodge :
    QuantifierScope.FermatX7 ≠ .allSmoothProjective := by decide

end EnvLean.Theory130Core
