import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace EnvLean.Theory116Core

/-! Finite algebraic and authority spine only. Smith normal-form uniqueness,
categorical localization, THH/TC, formal gluing, continuous K, pro-excision,
and factorization equivalences remain external source-backed mathematics. -/

def fitting13 : List ℕ := [4, 1, 0]
def fitting22 : List ℕ := [4, 2, 0]
def layers13 : List ℕ := [2, 1, 1]
def layers22 : List ℕ := [2, 2]

theorem equal_length_rank_two : 1 + 3 = 2 + 2 := by
  norm_num

theorem fitting_separates_rank_two : fitting13 ≠ fitting22 := by
  decide

theorem Rees_separates_rank_two : layers13 ≠ layers22 := by
  decide

def fitting114 : List ℕ := [6, 2, 1, 0]
def fitting123 : List ℕ := [6, 3, 1, 0]
def fitting222 : List ℕ := [6, 4, 2, 0]

theorem rank_three_profiles_pairwise_distinct :
    fitting114 ≠ fitting123 ∧ fitting114 ≠ fitting222 ∧
      fitting123 ≠ fitting222 := by
  decide

theorem metric_collision_total : 1 + 4 + 4 = 2 + 2 + 5 := by
  norm_num

theorem metric_collision_squared_norm :
    1 ^ 2 + 4 ^ 2 + 4 ^ 2 = 2 ^ 2 + 2 ^ 2 + 5 ^ 2 := by
  norm_num

theorem first_CI_identity (t x y : ℚ) :
    (x + t * y) * (x * y - t * y ^ 2) =
      x ^ 2 * y - t ^ 2 * y ^ 3 := by
  ring

theorem second_CI_identity (u p q : ℚ) :
    (p + u * q) * (p * q - u * q ^ 2) =
      p ^ 2 * q - u ^ 2 * q ^ 3 := by
  ring

theorem relative_annihilator_identity (t x y : ℚ) :
    t ^ 2 * y ^ 3 =
      x ^ 2 * y - (x + t * y) * (x * y - t * y ^ 2) := by
  ring

theorem commutative_HH0_relation_zero (r q : ℚ) : r * q - q * r = 0 := by
  ring

def nodalSourceQuotientDimension (r : ℕ) : ℕ := 2 * r - 1
def nodalNormalizationQuotientDimension (r : ℕ) : ℕ := 2 * r

theorem nodal_stage_gap (r : ℕ) (hr : r > 0) :
    nodalSourceQuotientDimension r + 1 =
      nodalNormalizationQuotientDimension r := by
  cases r with
  | zero => simp at hr
  | succ n => simp [nodalSourceQuotientDimension,
      nodalNormalizationQuotientDimension, Nat.mul_succ]

inductive ObserverResolution where
  | ambient
  | support
  | total
  | history
  | smith
  | marked
  deriving DecidableEq

theorem ambient_not_marked :
    ObserverResolution.ambient ≠ ObserverResolution.marked := by
  decide

inductive Authority where
  | heuristic
  | native
  deriving DecidableEq

def searchAuthority : Authority := .heuristic

theorem search_never_promotes_itself : searchAuthority ≠ .native := by
  decide

end EnvLean.Theory116Core
