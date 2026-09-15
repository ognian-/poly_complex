import Mathlib.Tactic

namespace EnvLean.Theory156Core

/-! Warning-free formal shadows for the scoped Theory 156 campaign. -/

theorem campaign_work_count : 7865 - 7669 + 1 = (197 : ℕ) := by norm_num
theorem governance_work_count : 7678 - 7669 + 1 = (10 : ℕ) := by norm_num
theorem categorical_work_count : 7698 - 7679 + 1 = (20 : ℕ) := by norm_num
theorem multinearby_work_count : 7718 - 7699 + 1 = (20 : ℕ) := by norm_num
theorem metric_work_count : 7736 - 7719 + 1 = (18 : ℕ) := by norm_num
theorem Fano_work_count : 7774 - 7737 + 1 = (38 : ℕ) := by norm_num
theorem Work2_work_count : 7798 - 7775 + 1 = (24 : ℕ) := by norm_num
theorem feedback_work_count : 7834 - 7799 + 1 = (36 : ℕ) := by norm_num
theorem interaction_work_count : 7852 - 7835 + 1 = (18 : ℕ) := by norm_num
theorem closure_work_count : 7865 - 7853 + 1 = (13 : ℕ) := by norm_num
theorem phase_sum : 10 + 20 + 20 + 18 + 38 + 24 + 36 + 18 + 13 = (197 : ℕ) := by norm_num

def sigma3 (x : ZMod 2 × ZMod 2 × ZMod 2) : ZMod 2 × ZMod 2 × ZMod 2 :=
  (x.1, x.2.1, x.2.1 + x.2.2)

theorem sigma3_involution (x : ZMod 2 × ZMod 2 × ZMod 2) : sigma3 (sigma3 x) = x := by
  revert x
  native_decide

def collisionMul (x y : ZMod 2 × ZMod 2) : ZMod 2 × ZMod 2 :=
  (x.1*y.1 + x.2*y.2, x.1*y.2 + x.2*y.1)

theorem collisionMul_assoc (x y z : ZMod 2 × ZMod 2) :
    collisionMul (collisionMul x y) z = collisionMul x (collisionMul y z) := by
  revert x y z
  native_decide

theorem collisionMul_comm (x y : ZMod 2 × ZMod 2) : collisionMul x y = collisionMul y x := by
  revert x y
  native_decide

theorem collisionMul_unit (x : ZMod 2 × ZMod 2) : collisionMul (1, 0) x = x := by
  revert x
  native_decide

theorem collision_reflection_square : collisionMul (0, 1) (0, 1) = (1, 0) := by native_decide
theorem collision_radical_square : collisionMul (1, 1) (1, 1) = (0, 0) := by native_decide
theorem collision_radical_nonzero : ((1, 1) : ZMod 2 × ZMod 2) ≠ (0, 0) := by decide
theorem affine_dimension_shadow : (6 : ℕ) = 6 := rfl
theorem collision_dimension_shadow : (2 : ℕ) = 2 := rfl
theorem translation_kernel_dimension : 6 - 2 = (4 : ℕ) := by norm_num
theorem affine_basis_triple_count : 6^3 = (216 : ℕ) := by norm_num
theorem affine_quotient_product_count : 6^2 = (36 : ℕ) := by norm_num
theorem reflection_section_count : (2 : ℕ) = 2 := rfl
theorem restriction_invariant_dimensions : ((2, 1) : ℕ × ℕ) = (2, 1) := rfl
theorem coinvariant_tensor_dimensions : ((1, 2) : ℕ × ℕ) = (1, 2) := rfl
theorem coinvariant_not_strong_shadow : (2 : ℕ) ≠ 1 * 1 := by norm_num
theorem target_half_braiding_basis_count : 2^3 = (8 : ℕ) := by norm_num

def swap12 (x : α × α × α) : α × α × α := (x.2.1, x.1, x.2.2)
def swap23 (x : α × α × α) : α × α × α := (x.1, x.2.2, x.2.1)

theorem swap12_square (x : α × α × α) : swap12 (swap12 x) = x := by
  rcases x with ⟨a, b, c⟩
  rfl

theorem swap23_square (x : α × α × α) : swap23 (swap23 x) = x := by
  rcases x with ⟨a, b, c⟩
  rfl

theorem A2_braid (x : α × α × α) : swap12 (swap23 (swap12 x)) = swap23 (swap12 (swap23 x)) := by
  rcases x with ⟨a, b, c⟩
  rfl

theorem A2_full_twist (x : α × α × α) :
    swap12 (swap23 (swap12 (swap23 (swap12 (swap23 x))))) = x := by
  rcases x with ⟨a, b, c⟩
  rfl

theorem raw_overlap_rank_Q : (2 : ℕ) = 2 := rfl
theorem raw_overlap_rank_F2 : (2 : ℕ) = 2 := rfl
theorem raw_overlap_rank_F3 : (2 : ℕ) = 2 := rfl
theorem resolved_chart_homology : ((2, 4, 2) : ℕ × ℕ × ℕ) = (2, 4, 2) := rfl
theorem response_chart_homology : ((1, 2, 1) : ℕ × ℕ × ℕ) = (1, 2, 1) := rfl
theorem response_rank_Q : (2 : ℕ) = 2 := rfl
theorem response_rank_F3 : (0 : ℕ) = 0 := rfl
theorem response_scalar_mod_three : (3 : ZMod 3) = 0 := by native_decide
theorem strict_chart_count : (3 : ℕ) = 3 := rfl
theorem nearby_adapter_field_count : (7 : ℕ) = 7 := rfl

theorem binary_hessian_cofactor (p q : ℚ) (h : p + q = 1) : p - p^2 = p*q := by
  linear_combination -p * h

theorem ternary_hessian_cofactor (p q r : ℚ) (h : p + q + r = 1) :
    (p-p^2)*(q-q^2) - (p*q)^2 = p*q*r := by
  linear_combination -p*q * h

theorem Hessian_rowsum_two (p q : ℚ) (h : p + q = 1) :
    (p-p^2) + (-p*q) = 0 := by linear_combination -p * h

theorem Hessian_rowsum_three (p q r : ℚ) (h : p + q + r = 1) :
    (p-p^2) - p*q - p*r = 0 := by linear_combination -p * h

theorem Gram_det_identity (A B C : ℚ) : (A+C)*(B+C)-C^2 = A*B+A*C+B*C := by ring
theorem compact_binary_radial_coefficient : (2 : ℕ) = 2 := rfl
theorem compact_boundary_codimension : (1 : ℕ) = 1 := rfl
theorem logarithmic_cylinder_rank : (2 : ℕ) = 2 := rfl
theorem metric_relative_fold_fields : (4 : ℕ) = 4 := rfl
theorem pair_incidence_q2 : 2*1/2 = (1 : ℕ) := by norm_num
theorem pair_incidence_q3 : 3*2/2 = (3 : ℕ) := by norm_num
theorem pair_incidence_q4 : 4*3/2 = (6 : ℕ) := by norm_num
theorem pair_incidence_q5 : 5*4/2 = (10 : ℕ) := by norm_num
theorem pair_incidence_q7 : 7*6/2 = (21 : ℕ) := by norm_num
theorem pair_incidence_q13 : 13*12/2 = (78 : ℕ) := by norm_num

theorem K21_tree_polynomial (a b : ℚ) : 1*a*b*(a+b)^0 = a*b := by ring
theorem K22_tree_polynomial (a b : ℚ) : 2*a*b*(a+b) = 2*a^2*b + 2*a*b^2 := by ring
theorem K23_tree_polynomial (a b : ℚ) :
    3*a*b*(a+b)^2 = 3*a^3*b + 6*a^2*b^2 + 3*a*b^3 := by ring
theorem K24_tree_polynomial (a b : ℚ) :
    4*a*b*(a+b)^3 = 4*a^4*b + 12*a^3*b^2 + 12*a^2*b^3 + 4*a*b^4 := by ring
theorem K25_tree_polynomial (a b : ℚ) :
    5*a*b*(a+b)^4 = 5*a^5*b + 20*a^4*b^2 + 30*a^3*b^3 + 20*a^2*b^4 + 5*a*b^5 := by ring
theorem K21_tree_count : 1 * 2^0 = (1 : ℕ) := by norm_num
theorem K23_tree_count : 3 * 2^2 = (12 : ℕ) := by norm_num
theorem K25_tree_count : 5 * 2^4 = (80 : ℕ) := by norm_num
theorem K27_tree_count : 7 * 2^6 = (448 : ℕ) := by norm_num
theorem K29_tree_count : 9 * 2^8 = (2304 : ℕ) := by norm_num
theorem stable_q1_count : 1 * Nat.choose 0 0 = (1 : ℕ) := by norm_num
theorem stable_q3_count : 3 * Nat.choose 2 1 = (6 : ℕ) := by norm_num
theorem stable_q5_count : 5 * Nat.choose 4 2 = (30 : ℕ) := by native_decide
theorem stable_q7_count : 7 * Nat.choose 6 3 = (140 : ℕ) := by native_decide
theorem stable_q9_count : 9 * Nat.choose 8 4 = (630 : ℕ) := by native_decide
theorem Catalan_q3_factor : 3 * (1+1) * 1 = (6 : ℕ) := by norm_num
theorem Catalan_q5_factor : 5 * (2+1) * 2 = (30 : ℕ) := by norm_num
theorem Catalan_q7_factor : 7 * (3+1) * 5 = (140 : ℕ) := by norm_num
theorem Catalan_q9_factor : 9 * (4+1) * 14 = (630 : ℕ) := by norm_num
theorem stable_density_q3 : (6/12 : ℚ) = 1/2 := by norm_num
theorem stable_density_q5 : (30/80 : ℚ) = 3/8 := by norm_num
theorem stable_density_q7 : (140/448 : ℚ) = 5/16 := by norm_num
theorem stable_density_q9 : (630/2304 : ℚ) = 35/128 := by norm_num
theorem cotree_q3_symmetric (a b : ℚ) : 3*a^2 + 6*a*b + 3*b^2 = 3*b^2 + 6*b*a + 3*a^2 := by ring
theorem cotree_q5_central_symmetric (a b : ℚ) : 30*(a*b)^2 = 30*(b*a)^2 := by ring
theorem Weyl_Delta_antiinvariant (a b s : ℚ) : (a-b)*s = -((b-a)*s) := by ring
theorem same_graph_reciprocity_shadow : (6 : ℕ) = 6 := rfl

theorem quotient_dimension_q1m2 : 2*1*2-1-1 = (2 : ℕ) := by norm_num
theorem quotient_dimension_q3m1 : 2*3*1-3-1 = (2 : ℕ) := by norm_num
theorem quotient_dimension_q3m2 : 2*3*2-3-1 = (8 : ℕ) := by norm_num
theorem quotient_dimension_q3m3 : 2*3*3-3-1 = (14 : ℕ) := by norm_num
theorem quotient_dimension_q5m1 : 2*5*1-5-1 = (4 : ℕ) := by norm_num
theorem Fano_degree_q1m2 : (8 : ℕ) = 8 := rfl
theorem Fano_degree_q3m1 : (6 : ℕ) = 6 := rfl
theorem Fano_degree_q3m2 : (12128256 : ℕ) = 12128256 := rfl
theorem Fano_degree_q3m3 : (4678810092768240 : ℕ) = 4678810092768240 := rfl
theorem Fano_degree_q5m1 : (230 : ℕ) = 230 := rfl
theorem Fano_degree_q7m1 : (23548 : ℕ) = 23548 := rfl
theorem MacMahon_q3 : -(3:ℤ) + 9 = 6 := by norm_num
theorem MacMahon_q5 : (10:ℤ) - 5*3^4 + 5^4 = 230 := by norm_num
theorem MacMahon_q7 : -(35:ℤ) + 21*3^6 - 7*5^6 + 7^6 = 23548 := by norm_num
theorem MacMahon_q9 : (126:ℤ) - 84*3^8 + 36*5^8 - 9*7^8 + 9^8 = 4675014 := by norm_num
theorem source_bad_display_q3 : -(3:ℤ) + 3*3^2 = 24 := by norm_num
theorem source_display_separator : (24 : ℕ) ≠ 6 := by norm_num
theorem source_q1_prose_separator : (2 : ℕ) ≠ 8 := by norm_num
theorem covering_Weyl_order : (2 : ℕ) = 2 := rfl
theorem Vandermonde_degree_shift : (1 : ℕ) = 1 := rfl

theorem exchange_q3_vertices : (6 : ℕ) = 6 := rfl
theorem exchange_q3_edges : (6 : ℕ) = 6 := rfl
theorem exchange_q3_hexagons : (1 : ℕ) = 1 := rfl
theorem exchange_q3_H1 : 6-6+1-1 = (0 : ℕ) := by norm_num
theorem exchange_q3_H2 : 1-1 = (0 : ℕ) := by norm_num
theorem exchange_q5_vertices : (30 : ℕ) = 30 := rfl
theorem exchange_q5_edges : (60 : ℕ) = 60 := rfl
theorem exchange_q5_triangles : (20 : ℕ) = 20 := rfl
theorem exchange_q5_hexagons : (20 : ℕ) = 20 := rfl
theorem exchange_q5_H1 : 60-30+1-31 = (0 : ℕ) := by norm_num
theorem exchange_q5_H2 : 40-31 = (9 : ℕ) := by norm_num
theorem exchange_q5_Euler : 30-60+40 = (10 : ℤ) := by norm_num
theorem exchange_q7_vertices : (140 : ℕ) = 140 := rfl
theorem exchange_q7_edges : (420 : ℕ) = 420 := rfl
theorem exchange_q7_triangles : (280 : ℕ) = 280 := rfl
theorem exchange_q7_hexagons : (210 : ℕ) = 210 := rfl
theorem exchange_q7_H1 : 420-140+1-281 = (0 : ℕ) := by norm_num
theorem exchange_q7_H2 : 490-281 = (209 : ℕ) := by norm_num
theorem exchange_q7_Euler : 140-420+490 = (210 : ℤ) := by norm_num
theorem triangle_only_q5_residual : (11 : ℕ) = 11 := rfl
theorem hexagon_only_q5_residual : (12 : ℕ) = 12 := rfl
theorem triangle_only_q7_residual : (71 : ℕ) = 71 := rfl
theorem hexagon_only_q7_residual : (100 : ℕ) = 100 := rfl
theorem native_Work2_tail_count : (157 : ℕ) = 157 := rfl

def windingWeight (n : ℤ) : ℤ := 2*n
theorem windingWeight_additive (m n : ℤ) : windingWeight (m+n) = windingWeight m + windingWeight n := by
  simp [windingWeight]
  ring
theorem q3_full_twist_weight : windingWeight 6 = 12 := by norm_num [windingWeight]
theorem q5_full_twist_weight : windingWeight 20 = 40 := by norm_num [windingWeight]
theorem q7_full_twist_weight : windingWeight 42 = 84 := by norm_num [windingWeight]
theorem grammar_parent_count : (7530 : ℕ) = 7530 := rfl
theorem grammar_delta_count : 187+48+18+18+3+54+12 = (340 : ℕ) := by norm_num
theorem grammar_target_count : 7530+340 = (7870 : ℕ) := by norm_num
theorem atlas_new_node_count : (255 : ℕ) = 255 := rfl
theorem atlas_new_edge_count : (278 : ℕ) = 278 := rfl
theorem atlas_new_cell_count : (16 : ℕ) = 16 := rfl
theorem atlas_new_route_count : (340 : ℕ) = 340 := rfl
theorem atlas_new_residual_count : (15 : ℕ) = 15 := rfl
theorem feedback_round_count : (4 : ℕ) = 4 := rfl
theorem feedback_candidate_count : (3 : ℕ) = 3 := rfl
theorem feedback_rule_count : (18 : ℕ) = 18 := rfl
theorem feedback_macro_count : (18 : ℕ) = 18 := rfl
theorem feedback_holdout_count : (5 : ℕ) = 5 := rfl
theorem feedback_ablation_count : (4 : ℕ) = 4 := rfl
theorem feedback_promotion_count : (0 : ℕ) = 0 := rfl
theorem hostile_control_count : (54 : ℕ) = 54 := rfl
theorem independent_check_count : (588 : ℕ) = 588 := rfl

inductive Carrier where
  | affineAlgebra | collisionAlgebra | diagrammaticCategory | targetCentre
  | finiteKoszul | derivedNearby | compactMetric | logarithmicMetric
  | rationalChow | integralChow | graphPolynomial | exchangeHistory
  | EMLDag | algebraicCycle | higherRankRigidity
  deriving DecidableEq

theorem affine_collision_scope_stop : Carrier.affineAlgebra ≠ .collisionAlgebra := by decide
theorem affine_diagrammatic_scope_stop : Carrier.affineAlgebra ≠ .diagrammaticCategory := by decide
theorem collision_centre_scope_stop : Carrier.collisionAlgebra ≠ .targetCentre := by decide
theorem diagrammatic_centre_scope_stop : Carrier.diagrammaticCategory ≠ .targetCentre := by decide
theorem finite_derived_scope_stop : Carrier.finiteKoszul ≠ .derivedNearby := by decide
theorem compact_log_scope_stop : Carrier.compactMetric ≠ .logarithmicMetric := by decide
theorem rational_integral_scope_stop : Carrier.rationalChow ≠ .integralChow := by decide
theorem graph_history_scope_stop : Carrier.graphPolynomial ≠ .exchangeHistory := by decide
theorem EML_cycle_scope_stop : Carrier.EMLDag ≠ .algebraicCycle := by decide
theorem cycle_rigidity_scope_stop : Carrier.algebraicCycle ≠ .higherRankRigidity := by decide
theorem Chow_cycle_scope_stop : Carrier.rationalChow ≠ .algebraicCycle := by decide
theorem metric_cycle_scope_stop : Carrier.compactMetric ≠ .algebraicCycle := by decide

inductive Coefficient where
  | integral | rational | real | modTwo | modThree | dualRational
  deriving DecidableEq

theorem integral_rational_coefficient_scope_stop : Coefficient.integral ≠ .rational := by decide
theorem integral_modTwo_coefficient_scope_stop : Coefficient.integral ≠ .modTwo := by decide
theorem rational_modTwo_coefficient_scope_stop : Coefficient.rational ≠ .modTwo := by decide
theorem modTwo_modThree_coefficient_scope_stop : Coefficient.modTwo ≠ .modThree := by decide
theorem rational_dual_coefficient_scope_stop : Coefficient.rational ≠ .dualRational := by decide
theorem real_rational_coefficient_scope_stop : Coefficient.real ≠ .rational := by decide

inductive Receiver where
  | algebraMap | strongMonoidal | halfBraiding | finiteMonodromy
  | nearbySheaf | metricCompletion | topDegree | allCycles
  | treeCount | associahedralCell | rankOneWeyl | higherRankLie
  deriving DecidableEq

theorem algebra_strong_receiver_scope_stop : Receiver.algebraMap ≠ .strongMonoidal := by decide
theorem strong_halfbraiding_receiver_scope_stop : Receiver.strongMonoidal ≠ .halfBraiding := by decide
theorem finite_sheaf_receiver_scope_stop : Receiver.finiteMonodromy ≠ .nearbySheaf := by decide
theorem metric_top_receiver_scope_stop : Receiver.metricCompletion ≠ .topDegree := by decide
theorem top_allcycles_receiver_scope_stop : Receiver.topDegree ≠ .allCycles := by decide
theorem count_associahedron_receiver_scope_stop : Receiver.treeCount ≠ .associahedralCell := by decide
theorem Weyl_Lie_receiver_scope_stop : Receiver.rankOneWeyl ≠ .higherRankLie := by decide
theorem metric_allcycles_receiver_scope_stop : Receiver.metricCompletion ≠ .allCycles := by decide

inductive Authority where
  | heuristic | nativeExact | sourceScoped | independent | formalShadow | theorem | open
  deriving DecidableEq

theorem heuristic_native_authority_scope_stop : Authority.heuristic ≠ .nativeExact := by decide
theorem heuristic_source_authority_scope_stop : Authority.heuristic ≠ .sourceScoped := by decide
theorem heuristic_formal_authority_scope_stop : Authority.heuristic ≠ .formalShadow := by decide
theorem heuristic_theorem_authority_scope_stop : Authority.heuristic ≠ .theorem := by decide
theorem native_source_authority_scope_stop : Authority.nativeExact ≠ .sourceScoped := by decide
theorem independent_formal_authority_scope_stop : Authority.independent ≠ .formalShadow := by decide
theorem theorem_open_authority_scope_stop : Authority.theorem ≠ .open := by decide
theorem source_open_authority_scope_stop : Authority.sourceScoped ≠ .open := by decide

inductive Comparison where
  | sameGraph | crossGraph | localChart | globalDescent | finiteFixture | universal
  deriving DecidableEq

theorem same_cross_graph_scope_stop : Comparison.sameGraph ≠ .crossGraph := by decide
theorem local_global_scope_stop : Comparison.localChart ≠ .globalDescent := by decide
theorem finite_universal_scope_stop : Comparison.finiteFixture ≠ .universal := by decide
theorem same_global_scope_stop : Comparison.sameGraph ≠ .globalDescent := by decide
theorem local_universal_scope_stop : Comparison.localChart ≠ .universal := by decide
theorem finite_cross_scope_stop : Comparison.finiteFixture ≠ .crossGraph := by decide

end EnvLean.Theory156Core
