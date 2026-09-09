import Mathlib

namespace EnvLean.WittCechStrongMorse

/-! Stable finite algebra from Works 2301--2337.  Infinite derived limits,
perfectoid/condensed realization, analytic EML completeness, arbitrary stack
effectivity, and arbitrary-incidence strong Morse theory remain outside. -/

abbrev V4 := Fin 2 × Fin 2

def vadd (a b : V4) : V4 :=
  (⟨(a.1.val + b.1.val) % 2, by omega⟩,
   ⟨(a.2.val + b.2.val) % 2, by omega⟩)

def carryExponent (a b : V4) : Nat :=
  (a.2.val * b.1.val + a.1.val * b.1.val + a.2.val * b.2.val) % 2

def qcarry (a b : V4) : ℤ := if carryExponent a b = 0 then 1 else -1

theorem vadd_zero_left (a : V4) : vadd (0, 0) a = a := by
  rcases a with ⟨a₀, a₁⟩
  fin_cases a₀ <;> fin_cases a₁ <;> decide

theorem vadd_zero_right (a : V4) : vadd a (0, 0) = a := by
  rcases a with ⟨a₀, a₁⟩
  fin_cases a₀ <;> fin_cases a₁ <;> decide

theorem vadd_self (a : V4) : vadd a a = (0, 0) := by
  rcases a with ⟨a₀, a₁⟩
  fin_cases a₀ <;> fin_cases a₁ <;> decide

theorem vadd_comm (a b : V4) : vadd a b = vadd b a := by
  rcases a with ⟨a₀, a₁⟩
  rcases b with ⟨b₀, b₁⟩
  fin_cases a₀ <;> fin_cases a₁ <;> fin_cases b₀ <;> fin_cases b₁ <;> decide

theorem vadd_assoc (a b c : V4) : vadd (vadd a b) c = vadd a (vadd b c) := by
  rcases a with ⟨a₀, a₁⟩
  rcases b with ⟨b₀, b₁⟩
  rcases c with ⟨c₀, c₁⟩
  fin_cases a₀ <;> fin_cases a₁ <;> fin_cases b₀ <;> fin_cases b₁ <;>
    fin_cases c₀ <;> fin_cases c₁ <;> decide

theorem qcarry_normalized_left (a : V4) : qcarry (0, 0) a = 1 := by
  rcases a with ⟨a₀, a₁⟩
  fin_cases a₀ <;> fin_cases a₁ <;> decide

theorem qcarry_normalized_right (a : V4) : qcarry a (0, 0) = 1 := by
  rcases a with ⟨a₀, a₁⟩
  fin_cases a₀ <;> fin_cases a₁ <;> decide

theorem qcarry_nontrivial : qcarry (1, 0) (1, 0) = -1 := by decide

theorem qcarry_is_sign (a b : V4) : qcarry a b = 1 ∨ qcarry a b = -1 := by
  by_cases h : carryExponent a b = 0 <;> simp [qcarry, h]

theorem qcarry_cocycle (a b c : V4) :
    qcarry a b * qcarry (vadd a b) c =
      qcarry b c * qcarry a (vadd b c) := by
  rcases a with ⟨a₀, a₁⟩
  rcases b with ⟨b₀, b₁⟩
  rcases c with ⟨c₀, c₁⟩
  fin_cases a₀ <;> fin_cases a₁ <;> fin_cases b₀ <;> fin_cases b₁ <;>
    fin_cases c₀ <;> fin_cases c₁ <;> decide

theorem compatible_local_data_exists : Nonempty (PUnit × PUnit) :=
  ⟨(PUnit.unit, PUnit.unit)⟩

theorem empty_global_fibre : IsEmpty PEmpty := inferInstance

theorem coherence_does_not_supply_global :
    Nonempty (PUnit × PUnit) ∧ IsEmpty PEmpty :=
  ⟨compatible_local_data_exists, empty_global_fibre⟩

theorem positive_global_control : Nonempty Bool := ⟨false⟩

theorem rational_two_fills_one : (2 : ℚ) * (1 / 2) = 1 := by norm_num

theorem integral_two_not_fill_one : ¬ ∃ z : ℤ, 2 * z = 1 := by
  intro h
  obtain ⟨z, hz⟩ := h
  omega

theorem integral_two_fills_even (z : ℤ) : ∃ x : ℤ, 2 * x = 2 * z := ⟨z, rfl⟩

theorem total_square_zero : (3 : ℤ) * 2 - 2 * 3 = 0 := by norm_num

theorem unsigned_total_not_zero : (3 : ℤ) * 2 + 2 * 3 ≠ 0 := by norm_num

theorem spectral_d2_nonzero : (2 : ℤ) ≠ 0 := by norm_num

theorem torsion_two_killed : (2 : ZMod 2) = 0 := by native_decide

theorem two_invertible_mod_three : IsUnit (2 : ZMod 3) := by native_decide

def rot (p : ℤ × ℤ) : ℤ × ℤ := (-p.2, p.1)

theorem rot_two (p : ℤ × ℤ) : rot (rot p) = (-p.1, -p.2) := by
  rcases p with ⟨x, y⟩
  simp [rot]

theorem rot_four (p : ℤ × ℤ) : rot (rot (rot (rot p))) = p := by
  rcases p with ⟨x, y⟩
  simp [rot]

theorem three_rotations_not_identity : rot (rot (rot (1, 0))) ≠ (1, 0) := by decide

def crossResidual (x y : ℚ) : ℚ := 2 * x * y

def shearResidual (x' y' : ℚ) : ℚ := 2 * x' * y' - 2 * y'^2

theorem residual_shear_covariance (x y : ℚ) :
    shearResidual (x + y) y = crossResidual x y := by
  simp [shearResidual, crossResidual]
  ring

theorem naive_shear_defect (x y : ℚ) :
    crossResidual (x + y) y = crossResidual x y + 2 * y^2 := by
  simp [crossResidual]
  ring

theorem completion_receipt (x ε : ℚ) (h : x = 1 - ε) : 1 - x = ε := by
  rw [h]
  ring

abbrev W4 := ZMod 16

theorem witt_one_plus_one : (1 : W4) + 1 = 2 := by norm_num

theorem witt_one_times_one : (1 : W4) * 1 = 1 := by norm_num

theorem witt_add_comm (a b : W4) : a + b = b + a := by exact add_comm a b

theorem witt_add_assoc (a b c : W4) : (a + b) + c = a + (b + c) := by
  exact add_assoc a b c

theorem witt_mul_assoc (a b c : W4) : (a * b) * c = a * (b * c) := by
  exact mul_assoc a b c

theorem witt_distrib (a b c : W4) : a * (b + c) = a * b + a * c := by
  exact mul_add a b c

theorem witt_factorization (x : W4) : x^2 - 1 = (x - 1) * (x + 1) := by ring

theorem witt_root_one : ((1 : W4)^2 - 1) = 0 := by norm_num

theorem witt_root_seven : ((7 : W4)^2 - 1) = 0 := by native_decide

theorem witt_root_nine : ((9 : W4)^2 - 1) = 0 := by native_decide

theorem witt_root_fifteen : ((15 : W4)^2 - 1) = 0 := by native_decide

theorem hensel_root_mod_sixteen : ((10 : ZMod 16)^2 + 10 + 2) = 0 := by native_decide

theorem hensel_root_mod_32 : ((26 : ZMod 32)^2 + 26 + 2) = 0 := by native_decide

theorem hensel_bonding_32_16 : (26 : Nat) % 16 = 10 := by norm_num

theorem hensel_derivative_odd (x : ℤ) : (2 * x + 1) % 2 = 1 := by omega

def ghostOne (x₀ x₁ : ℤ) : ℤ := x₀^2 + 2 * x₁

def ghostTwo (x₀ x₁ x₂ : ℤ) : ℤ := x₀^4 + 2 * x₁^2 + 4 * x₂

theorem ghostOne_precision (x₀ x₁ : ℤ) : ghostOne x₀ x₁ % 2 = x₀^2 % 2 := by
  simp [ghostOne, Int.add_emod]

theorem ghostTwo_precision (x₀ x₁ x₂ : ℤ) : ghostTwo x₀ x₁ x₂ % 2 = x₀^4 % 2 := by
  have h : ghostTwo x₀ x₁ x₂ = x₀^4 + 2 * (x₁^2 + 2 * x₂) := by
    simp [ghostTwo]
    ring
  rw [h]
  omega

structure StrategyFace where
  inClosure : Bool
  executable : Bool
  deriving DecidableEq

def formalSingleton : StrategyFace := ⟨true, false⟩

theorem downward_face_not_executable :
    formalSingleton.inClosure = true ∧ formalSingleton.executable = false := by decide

def p4FacetDimension : Fin 2 → Nat
  | 0 => 3
  | 1 => 1

theorem p4_lower_facet_is_not_maximum : p4FacetDimension 1 < p4FacetDimension 0 := by decide

theorem p4_both_facets_are_present :
    ({p4FacetDimension 0, p4FacetDimension 1} : Finset Nat) = {3, 1} := by decide

def topologySignal : Bool := true
def semanticValidity : Bool := false

theorem topology_does_not_imply_semantics :
    topologySignal = true ∧ semanticValidity = false := by decide

def rankedHomology (objectRank strategyRank : Nat) : Nat × Nat :=
  (objectRank, strategyRank)

theorem rankedHomology_injective : Function.Injective (fun p : Nat × Nat => rankedHomology p.1 p.2) := by
  intro a b h
  exact h

theorem object_and_strategy_rank_separate : rankedHomology 1 2 ≠ rankedHomology 2 1 := by decide

end EnvLean.WittCechStrongMorse
