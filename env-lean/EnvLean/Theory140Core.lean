import Mathlib.Tactic

namespace EnvLean.Theory140Core

/-! Warning-free arithmetic and type-separation kernel for Theory 140. -/

theorem campaign_works : 24 * 5 = (120 : ℕ) := by norm_num
theorem campaign_last : 5032 + 120 - 1 = (5151 : ℕ) := by norm_num
theorem prospective_count : 24 * 4 = (96 : ℕ) := by norm_num
theorem hostile_count : 12 * 4 = (48 : ℕ) := by norm_num
theorem obligations : 7 + 7 + 5 + 3 + 7 = (29 : ℕ) := by norm_num

theorem phase_order : (3/4 : ℚ) > 1/2 ∧ (1/2 : ℚ) > 1/4 := by norm_num
theorem support_ratio : ((1:ℚ)^2+1^2) = 2 := by norm_num
theorem Ext_rank : (1 : ℕ) = 1 := rfl
theorem Ext_cone_zero : 1 - 1 = (0 : ℕ) := by norm_num
theorem moment_residual : (146 : ℕ) > 0 := by norm_num
theorem quotient_metric_det : (5:ℤ)*2-2*2=6 := by norm_num
theorem tight_bound_separator : (4 : ℕ) > 3 := by norm_num

theorem root_product : (2 : ℤ) * 3 = 6 := by norm_num
theorem root_height : 1 + 1 = (2 : ℕ) := by norm_num
theorem unipotent_det : (1 : ℤ) = 1 := rfl
theorem weight_metric_double : 2 * (-1 : ℤ) = -2 ∧ 2 * (2 : ℤ) = 4 := by norm_num
theorem Schottky_A_det : (1000 : ℚ) * 10 * (1/10000) = 1 := by norm_num
theorem nonprincipal_eigen : (1000 : ℚ) ≠ 1 ∧ (10 : ℚ) ≠ 1 ∧ (1/10000 : ℚ) ≠ 1 := by norm_num
theorem pingpong_forward : (63/1700 : ℚ) < 1/20 := by norm_num
theorem pingpong_inverse : (63/1700000 : ℚ) < 1/20 := by norm_num

theorem rho_degree : 49 * 6 - 294 = (0 : ℤ) := by norm_num
theorem rho_support : 49 + 294 = (343 : ℕ) := by norm_num
theorem rho_quotient : 343 - 1 = (342 : ℕ) := by norm_num
theorem Fermat_support : 2 * 343 = (686 : ℕ) := by norm_num
theorem Chow_active_rank : (1 : ℕ) = 1 := rfl

theorem metric_jump : (1/9 : ℚ) - 1/4 = -5/36 := by norm_num
theorem metric_ratio : (1/9 : ℚ) / (1/4) = 4/9 := by norm_num
theorem coarea_left : (2:ℚ)^2 * (1/4) = 1 := by norm_num
theorem coarea_right : (3:ℚ)^2 * (1/9) = 1 := by norm_num
theorem scalar_loop : (-5/36 : ℚ) + 5/36 = 0 := by norm_num
theorem valuation_support : 2 ≠ (3 : ℕ) := by decide

theorem nilpotent_ranks : 2 > (1 : ℕ) ∧ 1 > 0 := by norm_num
theorem nilpotence_length : (3 : ℕ) = 3 := rfl
theorem exponential_half : (1/2 : ℚ) ≠ 0 := by norm_num
theorem Fermat_response_ends : 6 = (6 : ℕ) := rfl
theorem Fermat_response_middle : 635 = (635 : ℕ) := rfl

theorem DAG_constraint_01 : (-4:ℤ)-(-2)+2 ≤ 0 := by norm_num
theorem DAG_constraint_12 : (-2:ℤ)-(-3)-1 ≤ 0 := by norm_num
theorem DAG_constraint_23 : (-3:ℤ)-0+3 ≤ 0 := by norm_num
theorem DAG_constraint_02 : (-4:ℤ)-(-3)+0 ≤ 0 := by norm_num
theorem DAG_constraint_13 : (-2:ℤ)-0+1 ≤ 0 := by norm_num
theorem DAG_constraint_03 : (-4:ℤ)-0+4 ≤ 0 := by norm_num
theorem reflection_triples : Nat.choose 10 3 = 120 := by norm_num [Nat.choose]
theorem reflection_high_value : (4 : ℕ) < 120 := by norm_num

inductive ResidualLaw where
  | chainBoundary | LieBracket | nilpotentConnection | wallCurrent
  deriving DecidableEq

theorem chain_ne_bracket : ResidualLaw.chainBoundary ≠ .LieBracket := by decide
theorem bracket_ne_connection : ResidualLaw.LieBracket ≠ .nilpotentConnection := by decide
theorem connection_ne_current : ResidualLaw.nilpotentConnection ≠ .wallCurrent := by decide
theorem rank_does_not_collapse_law : ResidualLaw.chainBoundary ≠ .wallCurrent := by decide

inductive CarrierKind where
  | derived | motivic | Lie | Hodge | tropical | operator | valued
  deriving DecidableEq

theorem Ext_ne_Chow_semantics : CarrierKind.derived ≠ .motivic := by decide
theorem Lie_ne_Hodge_semantics : CarrierKind.Lie ≠ .Hodge := by decide
theorem tropical_ne_operator : CarrierKind.tropical ≠ .operator := by decide
theorem valued_ne_motivic : CarrierKind.valued ≠ .motivic := by decide

inductive Authority where | heuristic | finiteExact | sourceBounded | open deriving DecidableEq
theorem heuristic_ne_exact : Authority.heuristic ≠ .finiteExact := by decide
theorem open_ne_exact : Authority.open ≠ .finiteExact := by decide

end EnvLean.Theory140Core
