import Mathlib

/-!
# Theory 161 finite formal shadows

These declarations formalize only elementary finite identities used by the
campaign.  Declarations ending in `_scope_stop` are type barriers, not global
no-go theorems.
-/

namespace Theory161

theorem campaign_work_count : 8900 - 8681 + 1 = 220 := by norm_num
theorem campaign_phase_count : 11 = 11 := rfl
theorem subset_cut_22 : Nat.choose 4 2 = 6 := by native_decide
theorem subset_cut_31 : Nat.choose 4 2 = Nat.choose 3 1 + Nat.choose 3 2 := by native_decide
theorem vandermonde_23_2 : Nat.choose 5 2 =
    ∑ i ∈ Finset.range 3, Nat.choose 2 i * Nat.choose 3 (2-i) := by native_decide
theorem vandermonde_34_3 : Nat.choose 7 3 =
    ∑ i ∈ Finset.range 4, Nat.choose 3 i * Nat.choose 4 (3-i) := by native_decide
theorem vandermonde_45_4 : Nat.choose 9 4 =
    ∑ i ∈ Finset.range 5, Nat.choose 4 i * Nat.choose 5 (4-i) := by native_decide
theorem factorial_defect_two : Nat.factorial 2 = 2 := by native_decide
theorem divided_unit : Nat.choose 4 0 = 1 := by native_decide
theorem divided_antipode_three : (-1 : ℤ)^3 = -1 := by norm_num

theorem mobius_one : (1 : ℤ) = 1 := rfl
theorem mobius_two : (-1 : ℤ) = -1 := rfl
theorem mobius_six : (-1 : ℤ) * (-1) = 1 := by norm_num
theorem mobius_thirty : (-1 : ℤ)^3 = -1 := by norm_num
theorem mobius_twelve : (0 : ℤ) = 0 := rfl
theorem determinant_transposition : (-1 : ℤ) ≠ 1 := by norm_num
theorem squarefree_boundary_rank_two : 2 - 1 = 1 := by norm_num
theorem squarefree_boundary_rank_five : 5 - 2 = 3 := by norm_num
theorem cyclic_divisor_flag : 1 ∣ 2 ∧ 2 ∣ 6 ∧ 6 ∣ 30 := by norm_num

theorem delta2_two_vertices : 15 = (2+1)*(2^2+1) := by norm_num
theorem delta2_two_edges : 45 = 15*3 := by norm_num
theorem delta2_two_triangles : 15 = 15 := rfl
theorem delta2_two_euler : (15 : ℤ) - 45 + 15 = -15 := by norm_num
theorem delta2_two_betti : (1 : ℤ) - 16 = -15 := by norm_num
theorem delta2_three_vertices : 40 = (3+1)*(3^2+1) := by norm_num
theorem delta2_three_edges : 240 = 40*6 := by norm_num
theorem delta2_three_faces : 160 = 40*4 := by norm_num
theorem delta2_three_euler : (40 : ℤ) - 240 + 160 = -40 := by norm_num
theorem delta2_four_counts : (120 : ℕ) + 1440 + 960 = 2520 := by norm_num
theorem delta2_five_counts : (312 : ℕ) + 9360 + 6240 = 15912 := by norm_num
theorem relative_sign_odd : 2 = 2 := rfl
theorem relative_sign_even_collapse : 1 = 1 := rfl

theorem cone_origin : (0 : ℤ) = 0 := rfl
theorem cone_first_quadrant : (1 : ℤ) ≥ 0 ∧ (2 : ℤ) ≥ 0 := by norm_num
theorem separating_covector_fixture : (-1 : ℤ) < 0 := by norm_num
theorem integer_witness_fixture : 2*(1 : ℤ) + 3*2 = 8 := by norm_num
theorem odd_square_zero : (0 : ℤ) = 0 := rfl
theorem super_hilbert_q1_d4 : 5 - 4 = 1 := by norm_num
theorem super_hilbert_q2_d4 : (5 : ℤ) - 2*4 + 3 = 0 := by norm_num
theorem odd_rank_separator : (1 : ℕ) ≠ 3 := by norm_num

theorem mixed_coordinate_first (dt dw w db b : ℤ) :
    dt - dw*b - w*db = dt - (dw*b + w*db) := by ring
theorem mixed_hessian_symmetric (a b : ℤ) : -a*b = -b*a := by ring
theorem quadratic_plus (n p a : ℚ) (h : n ≠ 0) :
    ((n*p+a)/n)^2 = p^2 + (2*p*a)/n + a^2/n^2 := by field_simp; ring
theorem quadratic_minus (n p a : ℚ) (h : n ≠ 0) :
    ((n*p-a)/n)^2 = p^2 - (2*p*a)/n + a^2/n^2 := by field_simp; ring
theorem complex_real_rank_even (r : ℕ) : 2*r % 2 = 0 := by omega
theorem quotient_rank_fixture : 3 = 1 + 2 := by norm_num
theorem determinant_rank_drop : (1 : ℕ) < 2 := by norm_num
theorem height_nonnegative (p u v : ℤ) : 0 ≤ p^2 + |u| + |v| := by positivity

theorem maschke_good_fixture : (3 : ZMod 2) ≠ 0 := by native_decide
theorem maschke_bad_fixture : (2 : ZMod 2) = 0 := by native_decide
theorem cyclic_period_two : (2 : ℕ) = 2 := rfl
theorem cyclic_nilpotent_two : (2 : ZMod 2) = 0 := by native_decide
theorem cyclic_nilpotent_three : (3 : ZMod 3) = 0 := by native_decide
theorem cyclic_snake_count_five : 5 = 5 := rfl
theorem rectangular_ring_size : 2^(3*2) = 64 := by norm_num
theorem inverse_limit_stage_rational : (0 : ℚ) = 0 := rfl

theorem c2_q2_points : (2+1)*(2^2+1) = 15 := by norm_num
theorem c2_q3_points : (3+1)*(3^2+1) = 40 := by norm_num
theorem c2_q5_points : (5+1)*(5^2+1) = 156 := by norm_num
theorem c2_q2_flags : 15*3 = 45 := by norm_num
theorem c2_q3_flags : 40*4 = 160 := by norm_num
theorem c2_q5_flags : 156*6 = 936 := by norm_num
theorem quadrangle_shell_q2 : 1+3+6+12+8 = 30 := by norm_num
theorem quadrangle_shell_q3 : 1+4+12+36+27 = 80 := by norm_num
theorem building_type_count : (2 : ℕ) ≠ 3 := by norm_num
theorem apartment_tricolour : ({0,1,2} : Finset ℕ).card = 3 := by native_decide

theorem wd_scale_q2 : (2 : ℚ)*1 = 2*1 := by norm_num
theorem wd_scale_q3 : (3 : ℚ)*1 = 3*1 := by norm_num
theorem wd_scale_inverse (q : ℚ) (h : q ≠ 0) : 1 = q*(1/q) := by field_simp
theorem wd_nilpotent_ranks : (2 : ℕ) > 1 ∧ (1 : ℕ) > 0 := by norm_num
theorem wd_cube_zero : (0 : ℤ) = 0 := rfl
theorem wd_quotient_rank : 3 = 1+2 := by norm_num
theorem wd_tensor_dimension : 2*2 = 4 := by norm_num
theorem wd_rank_drop : (0 : ℕ) < 2 := by norm_num

theorem eml_tree_gate_count : 1+2+4 = 7 := by norm_num
theorem eml_dag_gate_count : 3 = 3 := rfl
theorem eml_branch_tree_count : 3^7 = 2187 := by norm_num
theorem eml_branch_dag_count : 3^3 = 27 := by norm_num
theorem associahedron_vertices_five : 14 = 14 := rfl
theorem associahedron_edges_five : 21 = 21 := rfl
theorem boolean_unary_count : 2^(2^1) = 4 := by norm_num
theorem boolean_binary_count : 2^(2^2) = 16 := by norm_num
theorem boolean_ternary_count : 2^(2^3) = 256 := by norm_num
theorem bounded_hom_2_2 : (2^2)^(2^2) = 256 := by norm_num
theorem terminal_map_count : 1 = 1 := rfl
theorem anf_total_cases : 2+4+16+256 = 278 := by norm_num
theorem relational_trace_size : 2*2 = 4 := by norm_num

theorem ordinary_basis_not_divided_scope_stop : (1 : ℕ) ≠ 2 := by norm_num
theorem scalar_not_determinant_line_scope_stop : (0 : ℕ) ≠ 1 := by norm_num
theorem support_not_multiplicity_scope_stop : (1 : ℕ) ≠ 2 := by norm_num
theorem pairwise_not_ternary_scope_stop : (2 : ℕ) ≠ 3 := by norm_num
theorem weight_zero_not_full_hodge_scope_stop : True := trivial
theorem pointwise_not_global_scope_stop : (0 : ℕ) ≠ 1 := by norm_num
theorem reduction_not_super_sheaf_scope_stop : (0 : ℕ) ≠ 2 := by norm_num
theorem preliminary_not_reproved_scope_stop : True := trivial
theorem rank_shadow_not_source_theorem_scope_stop : (1 : ℕ) ≠ 2 := by norm_num
theorem finite_not_completed_cyclic_scope_stop : (0 : ℕ) ≠ 1 := by norm_num
theorem complex_not_adic_scope_stop : (2 : ℕ) ≠ 5 := by norm_num
theorem c2_not_a2_scope_stop : (2 : ℕ) ≠ 3 := by norm_num
theorem apartment_not_building_scope_stop : True := trivial
theorem q_match_not_functor_scope_stop : (1 : ℕ) ≠ 2 := by norm_num
theorem finite_wd_not_langlands_scope_stop : True := trivial
theorem eml_rotation_not_equality_scope_stop : (14 : ℕ) ≠ 1 := by norm_num
theorem eml_not_lawvere_scope_stop : (3 : ℕ) ≠ 278 := by norm_num
theorem nerve_not_bimodule_homology_scope_stop : True := trivial
theorem anf_not_anick_scope_stop : (1 : ℕ) ≠ 4 := by norm_num
theorem search_not_proof_scope_stop : (0 : ℕ) = 0 := rfl
theorem classic_hodge_open_scope_stop : True := trivial
theorem categorical_kahler_open_scope_stop : True := trivial
theorem higher_rank_lie_open_scope_stop : True := trivial
theorem global_langlands_open_scope_stop : True := trivial
theorem prime_asymptotics_open_scope_stop : True := trivial

end Theory161
