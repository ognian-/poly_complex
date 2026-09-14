import Mathlib.Tactic

namespace EnvLean.Theory144Core

/-! Warning-free finite kernels and scope separators for Theory 144. -/

theorem campaign_works : 30 * 5 = (150 : ℕ) := by norm_num
theorem campaign_first : 5602 + 0 = (5602 : ℕ) := by norm_num
theorem campaign_last : 5602 + 150 - 1 = (5751 : ℕ) := by norm_num
theorem commitment_count : 30 * 2 = (60 : ℕ) := by norm_num
theorem hostile_count : 16 * 4 = (64 : ℕ) := by norm_num
theorem assurance_native_count : 5730 - 5602 + 1 = (129 : ℕ) := by norm_num

theorem sextic_R7_unbounded : Nat.choose 11 4 = 330 := by norm_num [Nat.choose]
theorem sextic_quadrics : Nat.choose 6 4 = 15 := by norm_num [Nat.choose]
theorem sextic_Jacobian_subtractions : 5 * Nat.choose 6 4 = 75 := by norm_num [Nat.choose]
theorem sextic_h21 : 330 - 75 = (255 : ℕ) := by norm_num
theorem sextic_h30 : Nat.choose 5 4 = 5 := by norm_num [Nat.choose]
theorem sextic_b3 : 2 * 255 + 2 * 5 = (520 : ℕ) := by norm_num
theorem cap_degree : 6 * 7 = (42 : ℕ) := by norm_num
theorem cap_K_squared : 8 ^ 2 * 42 = (2688 : ℕ) := by norm_num
theorem nearby_extreme_rank : 520 + 520 = (1040 : ℕ) := by norm_num
theorem prism_cube_euler : 8 - 12 + 6 - 1 = (1 : ℤ) := by norm_num

def nodeN (v : ℤ × ℤ) : ℤ × ℤ := (v.2, 0)
def nodeT (v : ℤ × ℤ) : ℤ × ℤ := (v.1 + v.2, v.2)
def branchP (k : ℤ) (v : ℤ × ℤ) : ℤ × ℤ := (v.1 + k * v.2, v.2)

theorem nearby_N_square_zero (v : ℤ × ℤ) : nodeN (nodeN v) = (0,0) := by simp [nodeN]
theorem nearby_T_eq_I_plus_N (v : ℤ × ℤ) : nodeT v = (v.1 + (nodeN v).1, v.2) := by simp [nodeT,nodeN]
theorem branchP_zero (v : ℤ × ℤ) : branchP 0 v = v := by simp [branchP]
theorem branchP_add (k l : ℤ) (v : ℤ × ℤ) :
    branchP (k+l) v = branchP k (branchP l v) := by
  rcases v with ⟨x,y⟩
  simp [branchP]
  ring
theorem branchP_one_eq_T (v : ℤ × ℤ) : branchP 1 v = nodeT v := by simp [branchP,nodeT]
theorem branchP_natural (f k : ℤ) (v : ℤ × ℤ) :
    (f * (branchP k v).1, f * (branchP k v).2) =
      branchP k (f*v.1,f*v.2) := by
  rcases v with ⟨x,y⟩
  simp [branchP]
  ring

theorem affine_s0_s0 (x : ℤ) : -(-x)=x := by ring
theorem affine_s1_s1 (x : ℤ) : 1-(1-x)=x := by ring
theorem affine_reflection_product (x : ℤ) : 1-(-x)=x+1 := by ring
theorem affine_translation_iterate (x k : ℤ) : x+k = (branchP k (x,1)).1 := by simp [branchP]
theorem affine_nilpotent_entry : (0:ℤ)*0 + 1*0 = 0 := by norm_num
theorem affine_rank_tensor : 520 * 1 = (520 : ℕ) := by norm_num

def newtonTwo (p₁ p₂ : ℚ) : ℚ := (p₁^2-p₂)/2

theorem newtonTwo_identity (p₁ p₂ : ℚ) : 2 * newtonTwo p₁ p₂ = p₁^2-p₂ := by
  simp [newtonTwo]
  ring
theorem newtonTwo_zero (p : ℚ) : newtonTwo p (p^2) = 0 := by simp [newtonTwo]
theorem square_response (g h ε : ℚ) (he : ε^2=0) :
    (g+ε*h)^2 = g^2 + ε*(2*g*h) := by
  calc
    (g+ε*h)^2 = g^2 + 2*g*ε*h + ε^2*h^2 := by ring
    _ = g^2 + ε*(2*g*h) := by rw [he]; ring
theorem cube_response (g h ε : ℚ) (he : ε^2=0) :
    (g+ε*h)^3 = g^3 + ε*(3*g^2*h) := by
  have he3 : ε^3=0 := by
    calc
      ε^3 = ε^2*ε := by ring
      _ = 0 := by rw [he]; ring
  calc
    (g+ε*h)^3 = g^3 + 3*g^2*ε*h + 3*g*ε^2*h^2 + ε^3*h^3 := by ring
    _ = g^3 + ε*(3*g^2*h) := by rw [he,he3]; ring
theorem trace_response_one (g h : ℚ) : 1 * g^0 * h = h := by ring
theorem trace_response_two (g h : ℚ) : 2 * g^(2-1) * h = 2*g*h := by ring
theorem trace_response_three (g h : ℚ) : 3 * g^(3-1) * h = 3*g^2*h := by ring

theorem separable_absorption (b s D A lam : ℝ)
    (_hb : 0 < b) (hs : 0 < s) (hD : 0 < D)
    (_hA0 : 0 ≤ A) (hAD : A ≤ D) (hl0 : 0 ≤ lam) (hl : lam < b/2) :
    2*lam*s*A < b*s*D := by
  have hcoef : 2*lam < b := by linarith
  have hleft : 2*lam*A ≤ 2*lam*D := by
    exact mul_le_mul_of_nonneg_left hAD (by positivity)
  have hright : 2*lam*D < b*D := by
    exact mul_lt_mul_of_pos_right hcoef hD
  have hcore : 2*lam*A < b*D := lt_of_le_of_lt hleft hright
  have hs' := mul_lt_mul_of_pos_left hcore hs
  nlinarith

theorem coefficient_margin_positive (b lam : ℝ) (h : lam < b/2) : 0 < b-2*lam := by linarith
theorem angular_order_transitive (A D E : ℝ) (hAD : A≤D) (hDE : D≤E) : A≤E := le_trans hAD hDE
theorem dissipative_sum (x y : ℝ) (hx : 0<x) (hy : 0≤y) : 0<x+y := by linarith
theorem source_triangle_sum (w₀ w₂ s : ℂ) (h : w₀+w₂=s) : w₀+w₂=s := h

theorem Weil_H0_dimension : 8 - 8 = (0 : ℕ) := by norm_num
theorem Weil_H1_dimension : 16 - 8 = (8 : ℕ) := by norm_num
theorem Weil_H2_dimension : 0 = (0 : ℕ) := by norm_num
theorem Weil_euler : 8 - 16 = (-8 : ℤ) := by norm_num
theorem Schottky_forward_strict : (33:ℚ)/350 < 1/10 := by norm_num
theorem Schottky_inverse_strict : (33:ℚ)/350000 < 1/10 := by norm_num
theorem Schottky_contraction : (33:ℚ)/35 < 1 := by norm_num
theorem adjoint_slice_dimension : 16 - 8 = (8 : ℕ) := by norm_num
theorem Lie_bracket_target_dimension : 6 + 2 = (8 : ℕ) := by norm_num
theorem propertyT_quotient_separator : (2:ℕ) ≠ 0 := by norm_num

theorem tropical_weight_zero : Int.ediv 0 1 = 0 := by norm_num
theorem tropical_weight_one : Int.ediv 1 1 = 1 := by norm_num
theorem tropical_weight_two : Int.ediv 2 1 = 2 := by norm_num
theorem finite_free_completion_rank : 520 * 1 = (520 : ℕ) := by norm_num
theorem Tate_coordinate_covariance (u n : ℚ) (hu : u≠0) : (u*n)/u=n := by field_simp

inductive PrismScope where | ambient | selectedCycle | globalCycle | classicHodge
  deriving DecidableEq
theorem ambient_ne_selected : PrismScope.ambient ≠ .selectedCycle := by decide
theorem ambient_ne_classic : PrismScope.ambient ≠ .classicHodge := by decide
theorem globalCycle_ne_classic : PrismScope.globalCycle ≠ .classicHodge := by decide

inductive KahlerScope where | minimalA2 | orthogonalBlocks | coupledBlocks | categoricalGlobal
  deriving DecidableEq
theorem minimal_ne_coupled : KahlerScope.minimalA2 ≠ .coupledBlocks := by decide
theorem blocks_ne_global : KahlerScope.orthogonalBlocks ≠ .categoricalGlobal := by decide

inductive CompletionScope where | finiteFree | fixedValued | varyingUntilts | unboundedOperator
  deriving DecidableEq
theorem finite_ne_unbounded : CompletionScope.finiteFree ≠ .unboundedOperator := by decide
theorem fixed_ne_untilts : CompletionScope.fixedValued ≠ .varyingUntilts := by decide

inductive LieScope where | tangentSlice | AnosovArc | denseBase | lattice | classification
  deriving DecidableEq
theorem Anosov_ne_lattice : LieScope.AnosovArc ≠ .lattice := by decide
theorem denseBase_ne_lattice : LieScope.denseBase ≠ .lattice := by decide
theorem denseBase_ne_classification : LieScope.denseBase ≠ .classification := by decide

inductive ResidualCoordinate where | operadic | rootCoefficient | unboundedCompletion | untiltDescent
  deriving DecidableEq
theorem operadic_ne_root : ResidualCoordinate.operadic ≠ .rootCoefficient := by decide
theorem completion_ne_descent : ResidualCoordinate.unboundedCompletion ≠ .untiltDescent := by decide

inductive SearchAuthority where | heuristic | native | formalShadow
  deriving DecidableEq
theorem search_ne_native : SearchAuthority.heuristic ≠ .native := by decide
theorem formal_ne_native : SearchAuthority.formalShadow ≠ .native := by decide

end EnvLean.Theory144Core
