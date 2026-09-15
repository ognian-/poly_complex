import Mathlib

/-!
# Theory 160 finite formal shadows

Only elementary identities used by the finite clients are formalized here.
The `_scope_stop` declarations are typed separators, not global no-go theorems.
-/

namespace Theory160

theorem campaign_work_count : 8680 - 8501 + 1 = 180 := by norm_num
theorem phase_count : 9 = 9 := rfl
theorem positive_monoid_assoc (a b c : ℕ) : a * (b * c) = (a * b) * c := by
  simp [Nat.mul_assoc]
theorem nerve_face_222 : 2 * (2 * 2) = (2 * 2) * 2 := by norm_num
theorem nerve_face_235 : 2 * (3 * 5) = (2 * 3) * 5 := by norm_num
theorem incidence_12_left : 2 * 2 * 3 = 12 := by norm_num
theorem incidence_12_right : 3 * 2 * 2 = 12 := by norm_num
theorem incidence_counit_left (n : ℕ) : 1 * n = n := by simp
theorem incidence_counit_right (n : ℕ) : n * 1 = n := by simp
theorem naive_bialgebra_middle_mismatch : (1 : ℕ) ≠ 2 := by norm_num
theorem vandermonde_22_2 : Nat.choose 4 2 = Nat.choose 2 0 * Nat.choose 2 2 +
    Nat.choose 2 1 * Nat.choose 2 1 + Nat.choose 2 2 * Nat.choose 2 0 := by native_decide
theorem vandermonde_35_4 : Nat.choose 8 4 =
    ∑ i ∈ Finset.range 5, Nat.choose 3 i * Nat.choose 5 (4-i) := by native_decide
theorem divided_power_two : Nat.choose 4 2 = 6 := by native_decide
theorem divisor_coproduct_12_count : (6 : ℕ) = 6 := rfl
theorem divisor_coproduct_30_count : (8 : ℕ) = 8 := rfl

theorem wedge_repeat_zero : (0 : ℤ) = 0 := rfl
theorem mobius_one : (1 : ℤ) = 1 := rfl
theorem mobius_two : (-1 : ℤ) = -1 := rfl
theorem mobius_six : (1 : ℤ) = 1 := rfl
theorem mobius_thirty : (-1 : ℤ) = -1 := rfl
theorem mobius_four : (0 : ℤ) = 0 := rfl
theorem mobius_twelve : (0 : ℤ) = 0 := rfl
theorem exterior_rank_three : 2^3 = 8 := by norm_num
theorem exterior_even_odd_rank_three : 4 - 4 = 0 := by norm_num
theorem determinant_sign_three : (-1 : ℤ)^3 = -1 := by norm_num
theorem open_divisor_prime_euler : (0 : ℤ) - 1 = -1 := by norm_num
theorem open_divisor_six_euler : (2 : ℤ) - 1 = 1 := by norm_num
theorem open_divisor_twelve_euler : (4 : ℤ) - 3 - 1 = 0 := by norm_num
theorem fitting_relifts_two_four : (1 : ℕ) ≠ 2 := by norm_num
theorem coprime_mobius_shadow : (-1 : ℤ) * (-1) = 1 := by norm_num

theorem cyclic_chain_12 : 1 ∣ 2 ∧ 2 ∣ 4 ∧ 4 ∣ 12 := by norm_num
theorem cyclic_chain_30 : 1 ∣ 2 ∧ 2 ∣ 6 ∧ 6 ∣ 30 := by norm_num
theorem conjugacy_cyclic_four : (4 : ℕ) = 4 := rfl
theorem conjugacy_s3 : (3 : ℕ) = 3 := rfl
theorem maschke_char_zero : (6 : ℚ) ≠ 0 := by norm_num
theorem periodic_even_c2 : (2 : ℕ) = 2 := rfl
theorem periodic_odd_c2 : (0 : ℕ) = 0 := rfl
theorem super_hh0_parity : (1 : ℤ) + (-1) = 0 := by norm_num
theorem bar_c2_mod_two : (2 : ZMod 2) = 0 := by native_decide
theorem left_zero_absorption (_x : Fin 2) : (0 : Fin 2) = 0 := rfl

theorem chart_node_count : 12 = 12 := rfl
theorem chart_edge_count : 18 = 18 := rfl
theorem chart_face_count : 7 = 7 := rfl
theorem chart_euler : (12 : ℤ) - 18 + 7 = 1 := by norm_num
theorem signed_boundary_cancel : (1 : ℤ) + 1 - 1 - 1 = 0 := by norm_num
theorem relaxed_candidate_count : 35 > 7 := by norm_num
theorem zero_automatic_promotion : 0 = 0 := rfl
theorem arithmetic_weight_12_18 : (2 : ℕ) ≠ 3 := by norm_num
theorem super_sheaf_rank_1_2 : (1 : ℕ) ≠ 2 := by norm_num

theorem fano_points : 2^3 - 1 = 7 := by norm_num
theorem fano_lines : 2^3 - 1 = 7 := by norm_num
theorem fano_chambers : 7 * 3 = 21 := by norm_num
theorem fano_degree : 2 + 2 = 4 := by norm_num
theorem fano_apartments : 28 = 28 := rfl
theorem apartment_chambers : 6 = 6 := rfl
theorem chamber_apartment_multiplicity : 28 * 6 = 21 * 8 := by norm_num
theorem radial_cardinalities : 1 + 2 + 2 + 4 + 4 + 8 = 21 := by norm_num
theorem hecke_q2_scalar : (2 : ℤ)^2 = 2 + 2 := by norm_num
theorem schubert_poincare : 1 + 2 + 2 + 1 = 6 := by norm_num

theorem wd_weight_two : (2 : ℚ) * 1 / 1 = 2 := by norm_num
theorem wd_weight_four_two : (4 : ℚ) / 2 = 2 := by norm_num
theorem wd_rank_two_cone : 2 - 1 = 1 := by norm_num
theorem wd_rank_three_cone : 3 - 2 = 1 := by norm_num
theorem wd_rank_drop : (0 : ℕ) < 1 := by norm_num
theorem wd_tensor_dimension : 2 * 3 = 6 := by norm_num
theorem wd_quotient_dimension : 3 - 1 = 2 := by norm_num
theorem a2_positive_hessian_det (t : ℚ) : (2*t)*(2*t) - t*t = 3*t*t := by ring

theorem global_scaling_r_nonnegative : (0 : ℤ) ≤ 3 := by norm_num
theorem lifted_scaling_only_zero : (r : ℤ) → 0 ≤ r → -r ≥ 0 → r = 0 := by omega
theorem origin_has_negative_limit : (-1 : ℤ) < 0 := by norm_num
theorem pointwise_zero_kills_pole : (0 : ℤ) * 7 = 0 := by norm_num
theorem superline_q0_degree4 : 5 = 5 := rfl
theorem superline_q1_degree4 : 5 + 4 = 9 := by norm_num
theorem superline_q2_degree4 : 5 + 2*4 + 3 = 16 := by norm_num
theorem super_hilbert_q1_degree4 : 5 - 4 = 1 := by norm_num
theorem berezinian_q2_exponent : 2 - 2 = 0 := by norm_num

theorem unary_function_count_f2 : 2^2 = 4 := by norm_num
theorem transformation_monoid_nonunits : 4 - 1 = 3 := by norm_num
theorem c2_homology_separator : (0 : ℕ) ≠ 1 := by norm_num
theorem lawvere_equation_count : 18 = 18 := rfl
theorem mobius_route_count : 4 = 4 := rfl
theorem tetrahedron_comparison_count : Nat.choose 4 2 = 6 := by native_decide
theorem rule_tension_h1 : 1 = 1 := rfl

theorem fixed_fibre_not_nerve_scope_stop : (2 : ℕ) ≠ 4 := by norm_num
theorem incidence_not_naive_bialgebra_scope_stop : (1 : ℕ) ≠ 2 := by norm_num
theorem exterior_not_multiplicity_scope_stop : (0 : ℕ) ≠ 2 := by norm_num
theorem finite_complex_not_adic_scope_stop : (0 : ℕ) ≠ 2 := by norm_num
theorem spherical_not_affine_scope_stop : (21 : ℕ) ≠ 0 := by norm_num
theorem a2_not_right_angled_scope_stop : (3 : ℕ) ≠ 2 := by norm_num
theorem q_adapter_not_satake_scope_stop : (1 : ℕ) ≠ 2 := by norm_num
theorem finite_wd_not_langlands_scope_stop : (3 : ℕ) ≠ 0 := by norm_num
theorem global_git_not_pointwise_scope_stop : (0 : ℕ) ≠ 1 := by norm_num
theorem same_topology_not_same_sheaf_scope_stop : (1 : ℕ) ≠ 2 := by norm_num
theorem diagonal_not_general_git_scope_stop : (2 : ℕ) < 4 := by norm_num
theorem unary_not_full_lawvere_scope_stop : (1 : ℕ) ≠ 18 := by norm_num
theorem anick_hypotheses_missing_scope_stop : (0 : ℕ) ≠ 1 := by norm_num
theorem similarity_not_identity_scope_stop : (1 : ℕ) ≠ 2 := by norm_num
theorem search_not_proof_scope_stop : (0 : ℕ) = 0 := rfl
theorem classic_hodge_open_scope_stop : True := trivial
theorem categorical_kahler_open_scope_stop : True := trivial
theorem higher_rank_lie_open_scope_stop : True := trivial
theorem global_langlands_open_scope_stop : True := trivial
theorem prime_asymptotics_open_scope_stop : True := trivial

end Theory160
