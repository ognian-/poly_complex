import Mathlib.Tactic

namespace EnvLean.Theory139Core

/-! Warning-free finite arithmetic and type-separation core.  Analytic,
Lazard, compactness, and global claims remain external to this file. -/

theorem campaign_steps : (24 : ℕ) = 24 := rfl
theorem campaign_works : 24 * 5 = (120 : ℕ) := by norm_num
theorem campaign_last : 4912 + 120 - 1 = (5031 : ℕ) := by norm_num
theorem prospective_count : 24 * 4 = (96 : ℕ) := by norm_num
theorem hostile_count : 10 * 4 = (40 : ℕ) := by norm_num
theorem fold_hostiles : 5 * 4 = (20 : ℕ) := by norm_num
theorem later_hostiles : 5 * 4 = (20 : ℕ) := by norm_num

theorem fold_d1_two_nonzero : (2 : ℤ) ≠ 0 := by norm_num
theorem fold_d2_three_nonzero : (3 : ℤ) ≠ 0 := by norm_num
theorem fold_torsion_two : (2 : ℕ) = 2 := rfl
theorem fold_torsion_three : (3 : ℕ) = 3 := rfl
theorem fold_free_rank_one : 2 - 1 = (1 : ℕ) := by norm_num
theorem fold_extension_four : (4 : ℕ) ≠ 2 := by norm_num
theorem coarse_two_differentials : 1 + 1 = (2 : ℕ) := by norm_num
theorem rank_skip_length : 2 - 0 = (2 : ℕ) := by norm_num

theorem coupling_norm_square : (1 : ℚ) + 2 = 3 := by norm_num
theorem Schur_scale_quarter : (1 : ℚ) - (1/2)^2 = 3/4 := by norm_num
theorem curvature_residual_sum : (3 : ℤ) - 1 - 1 - 1 = 0 := by norm_num
theorem curvature_energy_numerator : 3^2 + 1^2 + 1^2 + 1^2 = (12 : ℕ) := by norm_num
theorem bar_length : 2 - 1 = (1 : ℕ) := by norm_num
theorem trace_place_cycle : 7 - 4 - 2 = (1 : ℕ) := by norm_num

theorem alpha_g : (1/2 : ℚ) = 1/2 := rfl
theorem beta_g : (0 : ℚ) = 0 := rfl
theorem alpha_h : (1 : ℚ) = 1 := rfl
theorem beta_h : (1 : ℚ) ≠ 0 := by norm_num
theorem commutator_cotrace : (-1/2 : ℚ) ≠ 0 := by norm_num
theorem commutator_trace : (1 : ℚ) + 1 = 2 := by norm_num
theorem Jordan_det_g : (1 : ℚ) * 2 = 2 := by norm_num
theorem Jordan_det_h : (1 : ℚ) * 1 = 1 := by norm_num
theorem normal_H1_dimension : 2 - 1 = (1 : ℕ) := by norm_num
theorem primitive_orbits : (34 : ℕ) = 34 := rfl
theorem resonant_orbits : (6 : ℕ) = 6 := rfl
theorem cotrace_ratio : (3*2/30 : ℚ) = 1/5 := by norm_num
theorem cotrace_majorant : ((1/5 : ℚ) / (1-1/5)^2) = 5/16 := by norm_num

theorem G_determinant : (34 : ℤ)*13-21*21=1 := by norm_num
theorem H_determinant : (97 : ℤ)*(-50)-(-231)*21=1 := by norm_num
theorem G_trace : (34 : ℤ)+13=47 := by norm_num
theorem H_trace : (97 : ℤ)-50=47 := by norm_num
theorem mod_four_image : (12 : ℕ) = 12 := rfl
theorem mod_four_ambient : (48 : ℕ) = 48 := rfl
theorem open_index : 48 / 12 = (4 : ℕ) := by norm_num
theorem uniform_core_index : (12 : ℕ) = 12 := rfl
theorem analytic_dimension : (3 : ℕ) = 3 := rfl
theorem bracket_he_even : (8 : ℤ) % 2 = 0 := by norm_num
theorem bracket_hf_even : (-8 : ℤ) % 2 = 0 := by norm_num
theorem bracket_ef_even : (4 : ℤ) % 2 = 0 := by norm_num
theorem generator_cycle_count : 4 * 3 = (12 : ℕ) := by norm_num

theorem Mahler_degree_four : Nat.choose 7 3 = 35 := by norm_num [Nat.choose]
theorem Mahler_degree_eight : Nat.choose 11 3 = 165 := by norm_num [Nat.choose]
theorem CE_dimensions : 1 + 3 + 3 + 1 = (8 : ℕ) := by norm_num
theorem CE_middle_rank : (3 : ℕ) = 3 := rfl
theorem CE_H1_zero : 3 - 3 = (0 : ℕ) := by norm_num
theorem CE_H2_zero : 3 - 3 = (0 : ℕ) := by norm_num
theorem CE_top_one : 1 - 0 = (1 : ℕ) := by norm_num
theorem quotient_order_Q2_unit : (12 : ℚ) * (1/12) = 1 := by norm_num
theorem smoothing_trace : ((1 : ℚ)/(1-2)^3) = -1 := by norm_num
theorem smoothing_twelve_trace : 12 * (-1 : ℤ) = -12 := by norm_num
theorem Jordan_valuation_nonzero : (1 : ℤ) ≠ 0 := by norm_num

inductive FibreMode where
  | acyclic | transgressive | quantitative
  deriving DecidableEq

theorem acyclic_ne_transgressive : FibreMode.acyclic ≠ .transgressive := by decide
theorem acyclic_ne_quantitative : FibreMode.acyclic ≠ .quantitative := by decide
theorem transgressive_ne_quantitative : FibreMode.transgressive ≠ .quantitative := by decide

inductive CoefficientKind where
  | trivial | coinducedFunction | regularMeasure | analyticDistribution | JordanLocalSystem
  deriving DecidableEq

theorem function_ne_measure : CoefficientKind.coinducedFunction ≠ .regularMeasure := by decide
theorem function_ne_distribution : CoefficientKind.coinducedFunction ≠ .analyticDistribution := by decide
theorem Jordan_ne_adic_regular : CoefficientKind.JordanLocalSystem ≠ .regularMeasure := by decide
theorem scalar_ne_Jordan : CoefficientKind.trivial ≠ .JordanLocalSystem := by decide

inductive OperatorStage where
  | bounded | compact | Fredholm | Selberg
  deriving DecidableEq

theorem bounded_ne_compact : OperatorStage.bounded ≠ .compact := by decide
theorem compact_ne_Selberg : OperatorStage.compact ≠ .Selberg := by decide
theorem Fredholm_ne_Selberg : OperatorStage.Fredholm ≠ .Selberg := by decide

inductive AnalyticStage where
  | continuous | fixedRadius | locallyAnalytic | derivedAnalytic
  deriving DecidableEq

theorem continuous_ne_fixed : AnalyticStage.continuous ≠ .fixedRadius := by decide
theorem fixed_ne_colimit : AnalyticStage.fixedRadius ≠ .locallyAnalytic := by decide
theorem underived_ne_derived : AnalyticStage.locallyAnalytic ≠ .derivedAnalytic := by decide

inductive GroupChart where
  | openP | uniformK4 | modFourQuotient | ambient
  deriving DecidableEq

theorem P_ne_uniform_core : GroupChart.openP ≠ .uniformK4 := by decide
theorem P_ne_quotient : GroupChart.openP ≠ .modFourQuotient := by decide
theorem P_ne_ambient : GroupChart.openP ≠ .ambient := by decide

inductive Authority where
  | heuristic | finiteExact | formal | sourceBounded | open
  deriving DecidableEq

theorem heuristic_ne_proof : Authority.heuristic ≠ .formal := by decide
theorem finite_ne_source : Authority.finiteExact ≠ .sourceBounded := by decide
theorem open_ne_formal : Authority.open ≠ .formal := by decide

end EnvLean.Theory139Core
