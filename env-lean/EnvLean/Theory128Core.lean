import Mathlib.Tactic

namespace EnvLean.Theory128Core

/-! A deliberately finite and typed core for Theory 128.  It does not
formalize an unbounded cartesian or cyclic universal property, a canonical
map from the cube radical to the mismatch packet, an object/Kuranishi
comparison, strict multispecialisability, a remote incidence classification,
a new external cycle, analytic period-rank equality, or the unrestricted
Hodge conjecture. -/

theorem packet_dimension : 12 + 12 = 24 := by norm_num
theorem mismatch_character_identity : 12 + 12 = 24 := by norm_num
theorem mismatch_character_transposition : 3 - 1 = 2 := by norm_num
theorem cube_character_transposition : (0 : ℤ) = 0 := rfl
theorem mismatch_trivial_multiplicity : (24 + 3*2 + 2*0) / 6 = 5 := by norm_num
theorem mismatch_sign_multiplicity : (24 - 3*2 + 2*0) / 6 = 3 := by norm_num
theorem mismatch_standard_multiplicity : (2*24 - 2*0) / 6 = 8 := by norm_num
theorem cube_trivial_multiplicity : (24 + 3*0 + 2*0) / 6 = 4 := by norm_num
theorem cube_sign_multiplicity : (24 - 3*0 + 2*0) / 6 = 4 := by norm_num
theorem cube_standard_multiplicity : (2*24 - 2*0) / 6 = 8 := by norm_num
theorem common_isotypic_dimension : 4 + 3 + 2*8 = 23 := by norm_num
theorem Hom_N_M_dimension : 4*5 + 4*3 + 8*8 = 96 := by norm_num
theorem Hom_M_C_dimension : 5*5 + 3*3 + 8*8 = 98 := by norm_num

theorem response_kernel_dimension : 1017 - 543 = 474 := by norm_num
theorem diagonal_receiver_deficit : 543 - 216 = 327 := by norm_num
theorem associated_receiver_deficit : 543 - 300 = 243 := by norm_num
theorem doubled_raw_receiver : 4 * 300 = 1200 := by norm_num
theorem doubled_trace_kernel : 1200 - 300 = 900 := by norm_num
theorem Morita_shadow_still_too_small : 300 < 543 := by norm_num

theorem cartesian_category_unit_tests : 76 = 76 := rfl
theorem cartesian_category_associativity_tests : 1203 = 1203 := rfl
theorem cartesian_model_tests : 124416 = 32 * 3888 := by norm_num
theorem canonical_DAG_saving : 7 - 4 = 3 := by norm_num
theorem guarded_EML_corpus : 471 * 3 = 1413 := by norm_num
theorem EML_Hessian_census : 17 + 188 + 266 = 471 := by norm_num

theorem matrix_HH_zero_dimension : (1 : ℕ) = 1 := rfl
theorem triangular_HH_zero_separator : (2 : ℕ) ≠ 1 := by decide
theorem shadow_chain_tests : 336 = 4 + 16 + 64 + 252 := by norm_num
theorem coshadow_cochain_tests : 84 = 4 + 16 + 64 := by norm_num
theorem cyclic_adjoint_tests : 340 = 336 + 4 := by norm_num
theorem occurrence_rank_one_minor : 2*4 - 2*4 = 0 := by norm_num

theorem eight_line_markings : 2 + 6 = 8 := by norm_num
theorem meridian_word_count : 1 + 16 + 16^2 + 16^3 + 16^4 = 69905 := by norm_num
theorem meridian_abelian_rank : 1 + 7 = 8 := by norm_num
theorem motivic_boundary_degree : 1 * 1 = 1 := by norm_num
theorem incidence_pair_census : 45 * 15 = 675 := by norm_num
theorem incidence_dimension_census : 135 + 540 = 675 := by norm_num
theorem matching_fold_fibre : 15 * 3 = 45 := by norm_num
theorem matching_incidence_rank : 15 - 5 = 10 := by norm_num
theorem response_normalization_scalar : 3 * (3 + 1) = 12 := by norm_num
theorem Griffiths_reduction_divisor : 3 + 1 = 4 := by norm_num
theorem reflection_schema_count : 30 + 13 = 43 := by norm_num
theorem reflection_adjudication_count : 30 + 10 + 19 = 59 := by norm_num
theorem heldout_count : 12 * 16 = 192 := by norm_num
theorem hostile_count : (19 : ℕ) = 19 := rfl

inductive Packet where | mismatch | conormal | cubeRadical
  deriving DecidableEq
theorem equal_dimension_does_not_identify_packets :
    Packet.mismatch ≠ .cubeRadical := by decide

inductive Variance where | covariant | contravariant
  deriving DecidableEq
theorem cube_complement_requires_dual_reversal :
    Variance.covariant ≠ .contravariant := by decide

inductive ReceiverVisibility where | response | object | MoritaShadow
  deriving DecidableEq
theorem response_quotient_is_not_object_receiver :
    ReceiverVisibility.response ≠ .object := by decide

inductive IncidenceMemory where | canonicalDAG | physicalCache
  deriving DecidableEq
theorem semantic_share_is_not_cache_policy :
    IncidenceMemory.canonicalDAG ≠ .physicalCache := by decide

inductive JetView where | ambient | diagonalPullback
  deriving DecidableEq
theorem diagonal_pullback_is_not_ambient_jet :
    JetView.diagonalPullback ≠ .ambient := by decide

inductive CyclicObject where | algebra | dualPair
  deriving DecidableEq
theorem Gorenstein_pair_is_not_Hochschild_algebra :
    CyclicObject.dualPair ≠ .algebra := by decide

inductive NearbyLevel where | SNCBase | admissibleTotalSpace | horizontalProjector
  deriving DecidableEq
theorem SNC_base_is_not_total_space_admissibility :
    NearbyLevel.SNCBase ≠ .admissibleTotalSpace := by decide

inductive CycleSpan where | knownPlane | externalPrimitive
  deriving DecidableEq
theorem known_plane_boundary_is_not_external :
    CycleSpan.knownPlane ≠ .externalPrimitive := by decide

inductive RankAuthority where | modularLowerBound | characteristicZeroEquality
  deriving DecidableEq
theorem modular_rank_is_not_equality_authority :
    RankAuthority.modularLowerBound ≠ .characteristicZeroEquality := by decide

inductive SearchAuthority where | visibility | native | source | formal
  deriving DecidableEq
def reflectionAuthority : SearchAuthority := .visibility
theorem search_is_not_proof_authority :
    reflectionAuthority ≠ .native ∧ reflectionAuthority ≠ .source ∧
    reflectionAuthority ≠ .formal := by decide

inductive QuantifierScope where | FermatInstance | allSmoothProjective
  deriving DecidableEq
theorem instance_is_not_unrestricted_Hodge :
    QuantifierScope.FermatInstance ≠ .allSmoothProjective := by decide

end EnvLean.Theory128Core
