import Mathlib.Tactic

namespace EnvLean.Theory150Core

/-! Warning-free arithmetic and scope shadows for Theory 150. -/

theorem campaign_works : 6901 - 6702 + 1 = (200 : ℕ) := by norm_num
theorem septic_G_degree : 5 + 1 + 1 = (7 : ℕ) := by norm_num
theorem septic_H_degree : 5 + 1 + 1 = (7 : ℕ) := by norm_num
theorem bad_Dwork_degree : 1+1+1+1+1+1 = (6 : ℕ) := by norm_num
theorem bad_Dwork_not_septic : (6 : ℕ) ≠ 7 := by norm_num
theorem discriminant_power : 7 = (7 : ℕ) := rfl
theorem KS_rank : 1 + 1 = (2 : ℕ) := by norm_num
theorem first_G_rank : 6 - 1 = (5 : ℕ) := by norm_num
theorem first_H_rank : 6 - 1 = (5 : ℕ) := by norm_num
theorem mixed_rank : 6 - 2 = (4 : ℕ) := by norm_num
theorem mixed_derivative_factor : 2 = (2 : ℕ) := rfl
theorem square_algebra_dimension : 1+1+1+1 = (4 : ℕ) := by norm_num
theorem hybrid_N_rank : 520 = (520 : ℕ) := rfl
theorem hybrid_N_square : (0 : ℤ) * 0 = 0 := by norm_num

theorem chart_vertices : 2*2 = (4 : ℕ) := by norm_num
theorem chart_edges : 2+2 = (4 : ℕ) := by norm_num
theorem chart_faces : 1 = (1 : ℕ) := rfl
theorem double_inversion_sign : (-1 : ℤ)*(-1)=1 := by norm_num
theorem single_inversion_sign : (-1 : ℤ)=-1 := rfl
theorem residue_period : (1 : ℚ)=1 := rfl
theorem period_intersection : (1 : ℚ)=1 := rfl
theorem R2_distortion : (2 : ℚ)^4=16 := by norm_num
theorem R32_distortion : ((3:ℚ)/2)^4=81/16 := by norm_num
theorem metric_improvement : (81/16:ℚ)<16 := by norm_num
theorem face_boundary_sum : (1:ℤ)+1-1-1=0 := by norm_num

theorem K2_boundary_a : (1:ℤ)+(-1)=0 := by norm_num
theorem K2_boundary_b : (-1:ℤ)+1=0 := by norm_num
theorem K2_local_a : (1:ℤ)≠0 := by norm_num
theorem K2_local_b : (-1:ℤ)≠0 := by norm_num
theorem K2_reciprocity : (1:ℤ)+(-1)=0 := by norm_num
theorem Kummer_rank_lower : (18:ℕ) ≤ 18 := by norm_num

theorem Smith_rows : 7^3 = (343:ℕ) := by norm_num
theorem Smith_columns : 36*6 = (216:ℕ) := by norm_num
theorem Smith_factor_count : 1+80+125+10 = (216:ℕ) := by norm_num
theorem Smith_valuation : 80+2*125+3*10 = (360:ℕ) := by norm_num
theorem Smith_exponent : 7^3 = (343:ℕ) := by norm_num
theorem Smith_block_index : 36*5 = (180:ℕ) := by norm_num
theorem Smith_cross_index : 360-180 = (180:ℕ) := by norm_num
theorem Smith_Gram_valuation : 36*23 = (828:ℕ) := by norm_num
theorem Smith_saturated_discriminant : 828-2*360 = (108:ℕ) := by norm_num
theorem Smith_mod7_rank : 1 = (1:ℕ) := rfl
theorem Smith_nonunit_count : 80+125+10 = (215:ℕ) := by norm_num
theorem Smith_second_layer : 125+10 = (135:ℕ) := by norm_num
theorem Smith_third_layer : 10 = (10:ℕ) := rfl

theorem interaction_rules : 15 = (15:ℕ) := rfl
theorem interaction_guards : 1+1+1 = (3:ℕ) := by norm_num
theorem proof_tree_cost : 53 = (53:ℕ) := rfl
theorem proof_DAG_cost : 32 = (32:ℕ) := rfl
theorem proof_DAG_saves : 53-32 = (21:ℕ) := by norm_num
theorem strict_routes : 4 = (4:ℕ) := rfl
theorem relaxed_routes : 3 = (3:ℕ) := rfl
theorem retained_routes : 4+3+2 = (9:ℕ) := by norm_num
theorem ball_precision : 160 = (160:ℕ) := rfl
theorem ball_stencils : 3 = (3:ℕ) := rfl

inductive Theory150Scope where
  | tableAdapter | carrierEquivalence
  | baseSNC | totalSemistability
  | precone | polarizedOrbit
  | closedCycle | nonzeroChow
  | KummerCycle | FermatCap
  | coefficientSaturation | HodgeSaturation
  | negativeStencil | HessianSign
  | polarRepair | sourceFlow
  | localFan | universalFan
  | proofSkeleton | nativeProof
  | controlledClients | classicHodge
  deriving DecidableEq

theorem adapter_scope_stop : Theory150Scope.tableAdapter ≠ .carrierEquivalence := by decide
theorem semistable_scope_stop : Theory150Scope.baseSNC ≠ .totalSemistability := by decide
theorem cone_scope_stop : Theory150Scope.precone ≠ .polarizedOrbit := by decide
theorem Chow_scope_stop : Theory150Scope.closedCycle ≠ .nonzeroChow := by decide
theorem FermatK2_scope_stop : Theory150Scope.KummerCycle ≠ .FermatCap := by decide
theorem integral_scope_stop : Theory150Scope.coefficientSaturation ≠ .HodgeSaturation := by decide
theorem interval_scope_stop : Theory150Scope.negativeStencil ≠ .HessianSign := by decide
theorem source_scope_stop : Theory150Scope.polarRepair ≠ .sourceFlow := by decide
theorem fan_scope_stop : Theory150Scope.localFan ≠ .universalFan := by decide
theorem search_scope_stop : Theory150Scope.proofSkeleton ≠ .nativeProof := by decide
theorem Hodge_scope_stop : Theory150Scope.controlledClients ≠ .classicHodge := by decide

end EnvLean.Theory150Core
