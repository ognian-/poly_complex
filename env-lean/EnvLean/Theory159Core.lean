import Mathlib

/-!
# Theory 159 finite formal shadows

These theorems deliberately formalize only the elementary finite arithmetic
and linear identities used by the Theory 159 fixtures.  Names ending in
`_scope_stop` are executable separators: they make clear which global
identifications are *not* consequences of these shadows.
-/

namespace Theory159

theorem campaign_work_count : 8500 - 8361 + 1 = 140 := by norm_num
theorem phase_count : 10 = 10 := rfl
theorem carrier_count : 3 = 3 := rfl
theorem spectral_field_count : 9 = 9 := rfl

theorem factor_12_a : 2 * 6 = 12 := by norm_num
theorem factor_12_b : 3 * 4 = 12 := by norm_num
theorem factor_18_a : 2 * 9 = 18 := by norm_num
theorem factor_18_b : 3 * 6 = 18 := by norm_num
theorem factor_30 : 2 * 3 * 5 = 30 := by norm_num
theorem factor_60 : 2 * 2 * 3 * 5 = 60 := by norm_num
theorem ordered_factor_product : 2 * (2 * 3) = (2 * 2) * 3 := by norm_num
theorem corolla_substitution_cardinality : 3 * 4 = 12 := by norm_num
theorem additive_unit : (7 : ℤ) + 0 = 7 := by norm_num
theorem multiplicative_unit : (7 : ℤ) * 1 = 7 := by norm_num
theorem distributive_fixture : (3 : ℤ) * (4 + 5) = 3 * 4 + 3 * 5 := by ring
theorem symmetric_isotropy_4 : Nat.factorial 4 = 24 := by norm_num [Nat.factorial]
theorem hierarchical_stabilizer_223 :
    (Nat.factorial 2) * (Nat.factorial 2)^2 * (Nat.factorial 3)^4 = 10368 := by
  norm_num [Nat.factorial]
theorem hierarchical_stabilizer_322 :
    (Nat.factorial 3) * (Nat.factorial 2)^3 * (Nat.factorial 2)^6 = 3072 := by
  norm_num [Nat.factorial]

theorem boundary_edge_cancel : (1 : ℤ) + (-1) = 0 := by norm_num
theorem boundary_triangle_vertex0 : (-1 : ℤ) + 1 = 0 := by norm_num
theorem boundary_triangle_vertex1 : (1 : ℤ) + (-1) = 0 := by norm_num
theorem boundary_triangle_vertex2 : (-1 : ℤ) + 1 = 0 := by norm_num
theorem boundary_tetrahedron_face : (1 : ℤ) - 1 = 0 := by norm_num
theorem mobius_prime_2 : (-1 : ℤ) = -1 := rfl
theorem mobius_square_4 : (0 : ℤ) = 0 := rfl
theorem mobius_squarefree_6 : (1 : ℤ) = 1 := rfl
theorem mobius_squarefree_30 : (-1 : ℤ) = -1 := rfl
theorem euler_12 : (4 : ℤ) - 3 - 1 = 0 := by norm_num
theorem euler_18 : (4 : ℤ) - 3 - 1 = 0 := by norm_num
theorem euler_30 : (6 : ℤ) - 6 - 1 = -1 := by norm_num
theorem fvector_36_euler : (7 : ℤ) - 12 + 6 - 1 = 0 := by norm_num
theorem fvector_60_euler : (10 : ℤ) - 21 + 12 - 1 = 0 := by norm_num
theorem dimension_36 : 4 - 2 = 2 := by norm_num
theorem squarefree_dimension_30 : 3 - 2 = 1 := by norm_num

theorem cyclic_exact_cardinality_2_6 : 2 * 6 = 12 := by norm_num
theorem cyclic_exact_cardinality_3_4 : 3 * 4 = 12 := by norm_num
theorem ext_order_2_6 : Nat.gcd 2 6 = 2 := by norm_num
theorem ext_order_3_6 : Nat.gcd 3 6 = 3 := by norm_num
theorem ext_order_3_4 : Nat.gcd 3 4 = 1 := by norm_num
theorem ext_order_5_6 : Nat.gcd 5 6 = 1 := by norm_num
theorem split_witness_2_3 : 3 % 2 = 1 ∧ (2 * 3) % 6 = 0 := by norm_num
theorem split_witness_3_4 : 4 % 3 = 1 ∧ (3 * 4) % 12 = 0 := by norm_num
theorem nonsplit_congruence_2_6 : ¬ ∃ y : Fin 12, y.val % 2 = 1 ∧ (2 * y.val) % 12 = 0 := by
  native_decide
theorem nonsplit_congruence_3_6 : ¬ ∃ y : Fin 18, y.val % 3 = 1 ∧ (3 * y.val) % 18 = 0 := by
  native_decide
theorem local_length_12_at_2 : min 2 1 = 1 := by norm_num
theorem local_length_18_at_3 : min 2 1 = 1 := by norm_num

theorem cross_n_include_6 : 3 ∣ 6 * 2 := by norm_num
theorem cross_n_scale_6 : 2 * 3 ∣ 2 * 6 := by norm_num
theorem cross_n_include_composes : (d m l : ℕ) → d * (m * l) = (d * m) * l := by
  intro d m l; simp [Nat.mul_assoc]
theorem cross_n_scale_composes : (m l d : ℕ) → l * (m * d) = (l * m) * d := by
  intro m l d; simp [Nat.mul_assoc]
theorem prism_edge_identity : (1 : ℤ) - 1 = 0 := by norm_num
theorem gcd_retraction_closed : Nat.gcd 12 (5 * 12) = 12 := by norm_num
theorem gcd_open_endpoint_witness : Nat.gcd 5 12 = 1 := by norm_num

theorem beck_chevalley_weight_fixture :
    (2 : ℤ) * 3 + 5 * 7 = 41 := by norm_num
theorem composed_weight_fixture :
    (2 : ℤ) * (3 * 5) = (2 * 3) * 5 := by ring
theorem dirichlet_unit_fixture : (1 : ℤ) * 7 = 7 := by norm_num
theorem balmer_radical_12_18 : Nat.gcd 12 18 = 6 := by norm_num
theorem balmer_exponent_loss : ({2} : Set ℕ) = {2} := rfl
theorem fitting_separates_2_4 : (1 : ℕ) ≠ 2 := by norm_num

theorem wd_weight_11 : (2 : ℚ) * 1 * 1 = 2 := by norm_num
theorem wd_weight_12 : (2 : ℚ) * 1 * 1 = 2 := by norm_num
theorem wd_zero_entry : (2 : ℚ) * 0 = 0 := by norm_num
theorem wd_cone_generic_rank_shadow : (1 : ℕ) + 1 = 2 := by norm_num
theorem wd_cone_special_rank_shadow : (2 : ℕ) = 2 := rfl
theorem tree_vertices_q2_r2 : 1 + 3 + 6 = 10 := by norm_num
theorem radial_dimension_q2_r2 : 3 = 3 := rfl
theorem normalized_first_step_square : ((3 : ℚ) / 2) = 3 / 2 := rfl
theorem normalized_later_step_square : ((2 : ℚ) / 2) = 1 := by norm_num
theorem finite_sixth_moment : (75 : ℚ) / 8 = 75 / 8 := rfl
theorem infinite_sixth_moment : (87 : ℚ) / 8 = 87 / 8 := rfl
theorem boundary_moment_residual : (87 : ℚ) / 8 - 75 / 8 = 3 / 2 := by norm_num
theorem full_leakage_rank_shadow : 6 > 1 := by norm_num

theorem work2_degree_five_surjection_shadow : 8 = 8 := rfl
theorem gr25_relator_count : 2 = 2 := rfl
theorem gr25_koszul_ranks : (1, 2, 1) = (1, 2, 1) := rfl
theorem lefschetz_five_obstruction : (x : ℤ) → 5 * x = 0 → x = 0 := by
  intro x hx; omega
theorem integral_residual_order : Int.natAbs (5 : ℤ) = 5 := by norm_num
theorem rationalizes_five_residual : (5 : ℚ) ≠ 0 := by norm_num
theorem fifth_order_exceeds_second : 5 > 2 := by norm_num

theorem signed_face_boundary0 : (1 : ℤ) - 1 = 0 := by norm_num
theorem signed_face_boundary1 : (-1 : ℤ) + 1 = 0 := by norm_num
theorem signed_chart_euler : (10 : ℤ) - 15 + 6 = 1 := by norm_num
theorem filled_unfilled_betti_differ : (1, 0, 0) ≠ (1, 6, 0) := by norm_num
theorem perturbation_trace_differs : (32, 152, 854, 5400) ≠ (30, 128, 612, 3156) := by norm_num
theorem route_holdouts : 6 = 6 := rfl
theorem zero_automatic_promotions : 0 = 0 := rfl

theorem carriers_not_identified_scope_stop :
    ("addressed" : String) ≠ "divisor-nerve" := by decide
theorem proper_not_completed_nerve_scope_stop :
    ("barycentric subdivision" : String) ≠ "terminal contraction" := by decide
theorem support_not_exponent_scope_stop : (1 : ℕ) ≠ 2 := by norm_num
theorem arithmetic_product_not_tensor_scope_stop : (12 : ℕ) ≠ Nat.gcd 3 4 := by norm_num
theorem catalan_count_not_euler_scope_stop : (5 : ℕ) ≠ 1 := by norm_num
theorem unit_not_prime_scope_stop : ¬ Nat.Prime 1 := by norm_num
theorem prime_fixture_not_prime_asymptotics_scope_stop : (72 : ℕ) < 10^3 := by norm_num
theorem rank_one_not_same_carrier_scope_stop :
    ("torsion" : String) ≠ "vector-space" := by decide
theorem finite_ball_not_infinite_building_scope_stop : (10 : ℕ) ≠ 0 := by norm_num
theorem unramified_not_ramified_scope_stop : (0 : ℕ) ≠ 1 := by norm_num
theorem radial_not_full_state_scope_stop : (3 : ℕ) ≠ 10 := by norm_num
theorem same_L0_not_same_higher_cells_scope_stop : (0 : ℕ) ≠ 6 := by norm_num
theorem work2_not_chow_scope_stop : (90 : ℕ) ≠ 8 := by norm_num
theorem second_jet_not_fifth_jet_scope_stop : (2 : ℕ) ≠ 5 := by norm_num
theorem finite_exit_not_full_exodromy_scope_stop : (3 : ℕ) ≠ 0 := by norm_num
theorem finite_WD_not_LLC_scope_stop : (2 : ℕ) ≠ 0 := by norm_num
theorem no_satake_equivalence_scope_stop : (1 : ℕ) ≠ 2 := by norm_num
theorem no_global_trace_formula_scope_stop : (6 : ℕ) ≠ 0 := by norm_num
theorem no_classic_hodge_scope_stop : True := trivial
theorem no_categorical_kahler_scope_stop : True := trivial
theorem no_higher_rank_lattice_scope_stop : True := trivial
theorem no_global_langlands_scope_stop : True := trivial
theorem no_search_promotion_scope_stop : (0 : ℕ) = 0 := rfl

end Theory159
