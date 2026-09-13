import Mathlib.Tactic

namespace EnvLean.Theory141Core

/-! Warning-free finite arithmetic and type-separation kernel for Theory 141. -/

theorem campaign_works : 30 * 5 = (150 : ℕ) := by norm_num
theorem campaign_last : 5152 + 150 - 1 = (5301 : ℕ) := by norm_num
theorem prospective_count : 30 * 4 = (120 : ℕ) := by norm_num
theorem hostile_count : 16 * 4 = (64 : ℕ) := by norm_num

theorem mass_balanced : -(2 + 25 : ℤ) = -27 := by norm_num
theorem mass_small_negative : (-27 : ℤ) < 0 := by norm_num
theorem root_simple_left : (3 : ℤ) - 1 = 2 := by norm_num
theorem root_simple_right : (1 : ℤ) - (-4) = 5 := by norm_num
theorem root_composite : (3 : ℤ) - (-4) = 7 := by norm_num
theorem root_additivity : (2 : ℤ) + 5 = 7 := by norm_num
theorem energy_factor_exponent : (2:ℤ)*2 + 2*5 = 2*7 := by norm_num
theorem Cartan_trace : (3 : ℤ) + 1 - 4 = 0 := by norm_num
theorem Cartan_norm : (3:ℤ)^2 + 1^2 + (-4)^2 = 26 := by norm_num
theorem Gram_speed : (2:ℤ)^2 * 26 = 104 := by norm_num
theorem vertex_energy : (2:ℤ) * 104 = 208 := by norm_num
theorem inverse_pair : (2:ℤ)*3 + (-2)*3 = 0 := by norm_num

theorem rho_support : 2 * 343 = (686 : ℕ) := by norm_num
theorem rho_degree : 49 * 6 - 294 = (0 : ℤ) := by norm_num
theorem pair_orbits : 1 + (49 - 1) / 6 = (9 : ℕ) := by norm_num
theorem triple_orbits : 1 + (343 - 1) / 6 = (58 : ℕ) := by norm_num
theorem graph_orbits : 2 * 9 = (18 : ℕ) := by norm_num
theorem plane_orbits : 2 * 58 = (116 : ℕ) := by norm_num
theorem H3_coefficient : (1/7 : ℚ)^2 = 1/49 := by norm_num
theorem restriction_nonzero : (6 : ℚ) ≠ 0 := by norm_num

theorem wedge_bound1 : (2:ℚ) * 1^2 / 100 = 1/50 := by norm_num
theorem wedge_bound2 : (2:ℚ) * 2^2 / 100 = 2/25 := by norm_num
theorem wedge_bound3 : (2:ℚ) * 3^2 / 100 = 9/50 := by norm_num
theorem singular_bound3 : (4*(3:ℚ)-2)/100 = 1/10 := by norm_num
theorem feasible_cycle : (2:ℤ) - 3 + 0 ≤ 0 := by norm_num
theorem obstructed_cycle : (2:ℤ) - 1 + 0 > 0 := by norm_num

theorem chart_connected_nullity : 33 - 32 = (1 : ℕ) := by norm_num
theorem chart_cycle_rank : 48 - 33 + 1 = (16 : ℕ) := by norm_num
theorem chart_unfilled : 16 - 6 = (10 : ℕ) := by norm_num
theorem chart_L1_nullity : 48 - 38 = (10 : ℕ) := by norm_num
theorem search_rules : (10 : ℕ) > 0 := by norm_num
theorem search_candidates : (52 : ℕ) > 30 := by norm_num

inductive NCarrier where | nearby | root | mass | valued deriving DecidableEq
theorem nearby_ne_root : NCarrier.nearby ≠ .root := by decide
theorem root_ne_mass : NCarrier.root ≠ .mass := by decide
theorem mass_ne_valued : NCarrier.mass ≠ .valued := by decide
theorem nearby_ne_valued : NCarrier.nearby ≠ .valued := by decide

inductive RelationStatus where | exact | guarded | open | separator | heuristic deriving DecidableEq
theorem heuristic_ne_exact : RelationStatus.heuristic ≠ .exact := by decide
theorem open_ne_exact : RelationStatus.open ≠ .exact := by decide
theorem separator_ne_guarded : RelationStatus.separator ≠ .guarded := by decide

inductive HarmonicCarrier where | CayleyTree | SymmetricSpace | NormPath | FramedStar deriving DecidableEq
theorem map_ne_path : HarmonicCarrier.CayleyTree ≠ .NormPath := by decide
theorem symmetric_ne_nonarch : HarmonicCarrier.SymmetricSpace ≠ .NormPath := by decide
theorem star_ne_group : HarmonicCarrier.FramedStar ≠ .CayleyTree := by decide

inductive HodgeDirection where | algebraicToRelation | HodgeToAlgebraic deriving DecidableEq
theorem direction_separator : HodgeDirection.algebraicToRelation ≠ .HodgeToAlgebraic := by decide

inductive FoldOutcome where | zeroTension | retainedHolonomy | erasedResidual deriving DecidableEq
theorem tension_ne_holonomy : FoldOutcome.zeroTension ≠ .retainedHolonomy := by decide
theorem retained_ne_erased : FoldOutcome.retainedHolonomy ≠ .erasedResidual := by decide

end EnvLean.Theory141Core
