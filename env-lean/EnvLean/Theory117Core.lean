import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace EnvLean.Theory117Core

/-! This file proves only the finite algebraic spine of Theory 117.  It does
not formalize Campbell traces, Drinfeld quotients, coderived categories,
IndCoh, pro-excision, BMS filtrations, or a categorical limit theorem. -/

def nilpotentRanks13 : List ℕ := [4, 2, 1, 0]
def nilpotentRanks22 : List ℕ := [4, 2, 0]
def positivePowerTraces13 : List ℤ := [0, 0, 0, 0]
def positivePowerTraces22 : List ℤ := [0, 0, 0, 0]

theorem nilpotent_rank_profiles_separate :
    nilpotentRanks13 ≠ nilpotentRanks22 := by
  decide

theorem ordinary_positive_traces_collide :
    positivePowerTraces13 = positivePowerTraces22 := by
  rfl

def derivedWordExponents13 : List ℕ := [1, 1, 1, 3]
def derivedWordExponents22 : List ℕ := [2, 2, 2, 2]

theorem derived_word_exponents_separate :
    derivedWordExponents13 ≠ derivedWordExponents22 := by
  decide

theorem wall_annihilator_identity (t x y : ℚ) :
    t ^ 2 * y ^ 3 = x ^ 2 * y - (x + t * y) * (x * y - t * y ^ 2) := by
  ring

def splitCell (a b i j : ℕ) : ℕ :=
  (if i < a then 1 else 0) + (if j < b then 1 else 0)

def coupledCell (a b i j : ℕ) : ℕ :=
  if i < a ∨ j < b then 1 else 0

def residualCell (a b i j : ℕ) : ℕ :=
  if i < a ∧ j < b then 1 else 0

theorem normal_crossing_cell_additivity (a b i j : ℕ) :
    splitCell a b i j = coupledCell a b i j + residualCell a b i j := by
  by_cases hi : i < a <;> by_cases hj : j < b <;>
    simp [splitCell, coupledCell, residualCell, hi, hj]

theorem perimeter_area_polynomial (a b z : ℤ) :
    (z - a) * (z - b) = z ^ 2 - (a + b) * z + a * b := by
  ring

def nodalSourceStageDimension (r : ℕ) : ℕ := 2 * r - 1
def nodalNormalizationStageDimension (r : ℕ) : ℕ := 2 * r

theorem nodal_residual_dimension_one (r : ℕ) (hr : r > 0) :
    nodalSourceStageDimension r + 1 = nodalNormalizationStageDimension r := by
  cases r with
  | zero => simp at hr
  | succ n => simp [nodalSourceStageDimension,
      nodalNormalizationStageDimension, Nat.mul_succ]

theorem parity_Euler_fold_zero (r : ℤ) : r - r = 0 := by
  ring

inductive ObserverResolution where
  | trace
  | object
  | history
  | presentation
  deriving DecidableEq

theorem trace_not_presentation :
    ObserverResolution.trace ≠ ObserverResolution.presentation := by
  decide

inductive SearchAuthority where
  | heuristic
  | native
  deriving DecidableEq

def reflectiveSearchAuthority : SearchAuthority := .heuristic

theorem search_never_certifies_itself :
    reflectiveSearchAuthority ≠ .native := by
  decide

end EnvLean.Theory117Core
