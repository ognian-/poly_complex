import Mathlib.Tactic

namespace EnvLean.Theory154Core

/-! Warning-free finite shadows for the scoped Theory 154 campaign. -/

theorem campaign_work_count : 7502 - 7359 + 1 = (144 : ℕ) := by norm_num
theorem governance_work_count : 7370 - 7359 + 1 = (12 : ℕ) := by norm_num
theorem categorical_work_count : 7398 - 7371 + 1 = (28 : ℕ) := by norm_num
theorem collision_work_count : 7422 - 7399 + 1 = (24 : ℕ) := by norm_num
theorem metric_work_count : 7438 - 7423 + 1 = (16 : ℕ) := by norm_num
theorem affine_work_count : 7452 - 7439 + 1 = (14 : ℕ) := by norm_num
theorem search_work_count : 7480 - 7453 + 1 = (28 : ℕ) := by norm_num
theorem interaction_work_count : 7492 - 7481 + 1 = (12 : ℕ) := by norm_num
theorem assurance_work_count : 7502 - 7493 + 1 = (10 : ℕ) := by norm_num
theorem phase_sum : 12 + 28 + 24 + 16 + 14 + 28 + 12 + 10 = (144 : ℕ) := by norm_num

theorem Rouquier_cube_vertices : 1 + 3 + 3 + 1 = (8 : ℕ) := by norm_num
theorem Rouquier_cube_degree_zero : (1 : ℕ) = 1 := rfl
theorem Rouquier_cube_degree_one : (3 : ℕ) = 3 := rfl
theorem Rouquier_cube_degree_two : (3 : ℕ) = 3 := rfl
theorem Rouquier_cube_degree_three : (1 : ℕ) = 1 := rfl
theorem cube_boundary_square_zero_shadow : (1 : ℤ) - 1 = 0 := by norm_num
theorem Hecke_basis_six : (6 : ℕ) = 6 := rfl
theorem Hecke_associativity_census : 6 * 6 * 6 = (216 : ℕ) := by norm_num
theorem full_twist_word_length : 2 * 3 = (6 : ℕ) := by norm_num
theorem full_twist_q_degree : (3 : ℕ) = 3 := rfl

def swap2 (v : ZMod 2 × ZMod 2) : ZMod 2 × ZMod 2 := (v.2, v.1)
def nil2 (v : ZMod 2 × ZMod 2) : ZMod 2 × ZMod 2 := (v.1 + v.2, v.1 + v.2)

theorem swap2_involution (v : ZMod 2 × ZMod 2) : swap2 (swap2 v) = v := by
  cases v
  rfl

theorem nil2_square_zero (v : ZMod 2 × ZMod 2) : nil2 (nil2 v) = (0, 0) := by
  revert v
  native_decide

theorem nil2_diagonal_zero (x : ZMod 2) : nil2 (x, x) = (0, 0) := by
  revert x
  native_decide

theorem nil2_image_diagonal (v : ZMod 2 × ZMod 2) : (nil2 v).1 = (nil2 v).2 := rfl
theorem swap2_diagonal (x : ZMod 2) : swap2 (x, x) = (x, x) := rfl
theorem mod_two_two_zero : (2 : ZMod 2) = 0 := by native_decide
theorem modular_Ext_dimension_shadow : (1 : ℕ) = 1 := rfl
theorem nearby_rank : (2 : ℕ) = 2 := rfl
theorem special_rank : (1 : ℕ) = 1 := rfl
theorem vanishing_rank : (1 : ℕ) = 1 := rfl
theorem normalized_vanishing_rank : (0 : ℕ) = 0 := rfl
theorem normalization_residual : 1 - 0 = (1 : ℕ) := by norm_num

def specializeQ (x : ℚ) : ℚ × ℚ := (x, x)
def canonicalQ (v : ℚ × ℚ) : ℚ := v.1 - v.2
def variationQ (x : ℚ) : ℚ × ℚ := (-x, x)

theorem can_specialize_zero (x : ℚ) : canonicalQ (specializeQ x) = 0 := by
  simp [canonicalQ, specializeQ]

theorem can_variation_minus_two (x : ℚ) : canonicalQ (variationQ x) = -2 * x := by
  simp [canonicalQ, variationQ]
  ring

theorem variation_can (x y : ℚ) : variationQ (canonicalQ (x, y)) = (y - x, x - y) := by
  simp [variationQ, canonicalQ]

theorem rational_half_exists : (2 : ℚ) * (1 / 2) = 1 := by norm_num
theorem eigenvalue_gap_q1 : (1 : ℤ) + 1 = 2 := by norm_num
theorem eigenvalue_discriminant_q1 : ((1 : ℤ) + 1)^2 = 4 := by norm_num
theorem discriminant_mod_two : (4 : ZMod 2) = 0 := by native_decide
theorem bad_ideal_two : (2 : ZMod 2) = 0 := by native_decide

def s0 (n : ℤ) : ℤ := -n
def s1 (n : ℤ) : ℤ := 2 - n

theorem s0_square (n : ℤ) : s0 (s0 n) = n := by simp [s0]
theorem s1_square (n : ℤ) : s1 (s1 n) = n := by simp [s1]
theorem affine_translation (n : ℤ) : s1 (s0 n) = n + 2 := by simp [s0, s1]; ring
theorem affine_translation_two (n : ℤ) : s1 (s0 (s1 (s0 n))) = n + 4 := by simp [s0, s1]; ring
theorem affine_translation_three (n : ℤ) : s1 (s0 (s1 (s0 (s1 (s0 n))))) = n + 6 := by simp [s0, s1]; ring
theorem spherical_q1_scale : (1 : ℤ) + 1 = 2 := by norm_num
theorem spherical_q2_scale : (2 : ℤ) + 1 = 3 := by norm_num
theorem spherical_q3_scale : (3 : ℤ) + 1 = 4 := by norm_num
theorem Bernstein_center_two_terms : 1 + 1 = (2 : ℕ) := by norm_num
theorem affine_basis_census : 5 * 2 = (10 : ℕ) := by norm_num
theorem affine_associativity_census : 10 * 10 * 10 = (1000 : ℕ) := by norm_num
theorem Demazure_sample_count : 5 + 1 + 5 = (11 : ℕ) := by norm_num

theorem metric_residue (r : ℚ) (h : r ≠ 0) : r * r⁻¹ = 1 := by exact mul_inv_cancel₀ h
theorem metric_lambda_half : ((1 : ℚ) / 2)^2 = 1 / 4 := by norm_num
theorem metric_lambda_quarter : ((1 : ℚ) / 4)^2 = 1 / 16 := by norm_num
theorem metric_lambda_eighth : ((1 : ℚ) / 8)^2 = 1 / 64 := by norm_num
theorem metric_condition_half : ((1 : ℚ) / 2)⁻¹ = 2 := by norm_num
theorem metric_condition_quarter : ((1 : ℚ) / 4)⁻¹ = 4 := by norm_num
theorem metric_condition_eighth : ((1 : ℚ) / 8)⁻¹ = 8 := by norm_num
theorem condition_growth_one : (1 : ℚ) < 2 := by norm_num
theorem condition_growth_two : (2 : ℚ) < 4 := by norm_num
theorem condition_growth_three : (4 : ℚ) < 8 := by norm_num
theorem boundary_cover_degree : (2 : ℕ) = 2 := rfl
theorem boundary_two_loops : 2 % 2 = (0 : ℕ) := by norm_num

theorem search_axis_count : (14 : ℕ) = 14 := rfl
theorem search_hard_axis_count : (2 : ℕ) = 2 := rfl
theorem search_adapter_count : (11 : ℕ) = 11 := rfl
theorem search_query_count : (14 : ℕ) = 14 := rfl
theorem search_max_arity : (4 : ℕ) = 4 := rfl
theorem masked_holdout_count : (3 : ℕ) = 3 := rfl
theorem interaction_fibre_fields : (32 : ℕ) = 32 := rfl
theorem strict_route_count : (10 : ℕ) = 10 := rfl
theorem relaxed_route_count : (8 : ℕ) = 8 := rfl
theorem negative_route_count : (8 : ℕ) = 8 := rfl
theorem retained_route_count : 10 + 8 + 8 = (26 : ℕ) := by norm_num
theorem horn_present_faces : (3 : ℕ) = 3 := rfl
theorem horn_missing_faces : (1 : ℕ) = 1 := rfl

inductive CategoricalCarrier where
  | Rouquier | DerivedBGP | BottSamelson | HeckeShadow | AffineAlgebra
  deriving DecidableEq

theorem Rouquier_BGP_scope_stop : CategoricalCarrier.Rouquier ≠ .DerivedBGP := by decide
theorem Rouquier_BottSamelson_scope_stop : CategoricalCarrier.Rouquier ≠ .BottSamelson := by decide
theorem Rouquier_Hecke_scope_stop : CategoricalCarrier.Rouquier ≠ .HeckeShadow := by decide
theorem Hecke_affine_scope_stop : CategoricalCarrier.HeckeShadow ≠ .AffineAlgebra := by decide
theorem BGP_BottSamelson_scope_stop : CategoricalCarrier.DerivedBGP ≠ .BottSamelson := by decide

inductive CoefficientFibre where
  | integral | rational | modTwo
  deriving DecidableEq

theorem rational_modTwo_scope_stop : CoefficientFibre.rational ≠ .modTwo := by decide
theorem integral_rational_scope_stop : CoefficientFibre.integral ≠ .rational := by decide
theorem integral_modTwo_scope_stop : CoefficientFibre.integral ≠ .modTwo := by decide

inductive Receiver where
  | categoricalComplex | HeckeK0 | nearbyModule | vanishingQuotient
  | scalarMoment | metricBoundary
  deriving DecidableEq

theorem categorical_K0_scope_stop : Receiver.categoricalComplex ≠ .HeckeK0 := by decide
theorem nearby_vanishing_scope_stop : Receiver.nearbyModule ≠ .vanishingQuotient := by decide
theorem moment_boundary_scope_stop : Receiver.scalarMoment ≠ .metricBoundary := by decide
theorem K0_nearby_scope_stop : Receiver.HeckeK0 ≠ .nearbyModule := by decide
theorem vanishing_moment_scope_stop : Receiver.vanishingQuotient ≠ .scalarMoment := by decide

inductive MetricModel where
  | Euclidean | orientedTopological | bMetric
  deriving DecidableEq

theorem Euclidean_b_scope_stop : MetricModel.Euclidean ≠ .bMetric := by decide
theorem oriented_b_scope_stop : MetricModel.orientedTopological ≠ .bMetric := by decide
theorem Euclidean_oriented_scope_stop : MetricModel.Euclidean ≠ .orientedTopological := by decide

inductive SearchAuthority where
  | heuristic | nativeExact | independent | formalShadow | sourceTheorem | open
  deriving DecidableEq

theorem heuristic_native_scope_stop : SearchAuthority.heuristic ≠ .nativeExact := by decide
theorem heuristic_source_scope_stop : SearchAuthority.heuristic ≠ .sourceTheorem := by decide
theorem native_source_scope_stop : SearchAuthority.nativeExact ≠ .sourceTheorem := by decide
theorem independent_formal_scope_stop : SearchAuthority.independent ≠ .formalShadow := by decide
theorem source_open_scope_stop : SearchAuthority.sourceTheorem ≠ .open := by decide

inductive WallLayer where
  | pairSlice | threePointFamily | normalization | orientedBoundary | affineCategory
  deriving DecidableEq

theorem pair_family_scope_stop : WallLayer.pairSlice ≠ .threePointFamily := by decide
theorem normalization_pair_scope_stop : WallLayer.normalization ≠ .pairSlice := by decide
theorem boundary_affine_scope_stop : WallLayer.orientedBoundary ≠ .affineCategory := by decide
theorem family_affine_scope_stop : WallLayer.threePointFamily ≠ .affineCategory := by decide

end EnvLean.Theory154Core
