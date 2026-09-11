import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace EnvLean.Theory118Core

/-! This file proves only the finite algebraic spine of Theory 118. It does
not formalize derived categories, bicategorical or cyclotomic shadows,
presentable filtered categories, Milnor sequences, or source theorems. -/

def wordTwo13 : List ℕ := [1, 1, 1, 3]
def wordTwo22 : List ℕ := [2, 2, 2, 2]
def wordThree13 : List ℕ := [1, 1, 1, 1, 1, 1, 1, 3]
def wordThree22 : List ℕ := [2, 2, 2, 2, 2, 2, 2, 2]

theorem derived_word_two_separates : wordTwo13 ≠ wordTwo22 := by
  decide

theorem derived_word_three_separates : wordThree13 ≠ wordThree22 := by
  decide

structure Triple where
  first : ℤ
  second : ℤ
  third : ℤ
  deriving DecidableEq

def incidenceAlpha (x : ℤ) : Triple := ⟨x, x, x⟩

def incidenceBeta (x : Triple) : Triple :=
  ⟨x.second - x.first, x.third - x.first, x.third - x.second⟩

def incidenceGamma (x : Triple) : ℤ := x.first - x.second + x.third

theorem signed_beta_alpha_zero (x : ℤ) :
    incidenceBeta (incidenceAlpha x) = ⟨0, 0, 0⟩ := by
  simp [incidenceBeta, incidenceAlpha]

theorem signed_gamma_beta_zero (x : Triple) :
    incidenceGamma (incidenceBeta x) = 0 := by
  simp [incidenceGamma, incidenceBeta]

def singleCount (p q r : Prop) [Decidable p] [Decidable q] [Decidable r] : ℕ :=
  (if p then 1 else 0) + (if q then 1 else 0) + (if r then 1 else 0)

def coupledCount (p q r : Prop) [Decidable p] [Decidable q] [Decidable r] : ℕ :=
  if p ∨ q ∨ r then 1 else 0

def pairCount (p q r : Prop) [Decidable p] [Decidable q] [Decidable r] : ℕ :=
  (if p ∧ q then 1 else 0) + (if p ∧ r then 1 else 0) +
    (if q ∧ r then 1 else 0)

def tripleCount (p q r : Prop) [Decidable p] [Decidable q] [Decidable r] : ℕ :=
  if p ∧ q ∧ r then 1 else 0

theorem three_branch_inclusion_exclusion
    (p q r : Prop) [Decidable p] [Decidable q] [Decidable r] :
    singleCount p q r + tripleCount p q r =
      coupledCount p q r + pairCount p q r := by
  by_cases hp : p <;> by_cases hq : q <;> by_cases hr : r <;>
    simp [singleCount, coupledCount, pairCount, tripleCount, hp, hq, hr]

def metricPacket (a b c : ℤ) : Triple :=
  ⟨a + b + c, a * b + a * c + b * c, a * b * c⟩

theorem metric_cubic_identity (a b c z : ℤ) :
    (z - a) * (z - b) * (z - c) =
      z ^ 3 - (a + b + c) * z ^ 2 +
        (a * b + a * c + b * c) * z - a * b * c := by
  ring

theorem omit_e3_collision :
    (metricPacket 1 4 4).first = (metricPacket 2 2 5).first ∧
    (metricPacket 1 4 4).second = (metricPacket 2 2 5).second ∧
    (metricPacket 1 4 4).third ≠ (metricPacket 2 2 5).third := by
  norm_num [metricPacket]

theorem omit_e2_collision :
    (metricPacket 1 6 6).first = (metricPacket 2 2 9).first ∧
    (metricPacket 1 6 6).third = (metricPacket 2 2 9).third ∧
    (metricPacket 1 6 6).second ≠ (metricPacket 2 2 9).second := by
  norm_num [metricPacket]

theorem omit_e1_collision :
    (metricPacket 2 9 9).second = (metricPacket 3 3 18).second ∧
    (metricPacket 2 9 9).third = (metricPacket 3 3 18).third ∧
    (metricPacket 2 9 9).first ≠ (metricPacket 3 3 18).first := by
  norm_num [metricPacket]

def totalDimensions : List ℕ := [9, 15, 9, 2]
def totalRanks : List ℕ := [7, 7, 2]
def totalHomology : List ℕ := [2, 1, 0, 0]

theorem totalization_finite_profile :
    totalDimensions = [9, 15, 9, 2] ∧
    totalRanks = [7, 7, 2] ∧ totalHomology = [2, 1, 0, 0] := by
  decide

structure Pair where
  constant : ℤ
  linear : ℤ
  deriving DecidableEq

def nilpotentT (x : Pair) : Pair := ⟨0, x.constant⟩

theorem pro_transition_square_zero (x : Pair) :
    nilpotentT (nilpotentT x) = ⟨0, 0⟩ := by
  rfl

def semigroup23 (n : ℕ) : Prop := ∃ a b : ℕ, n = 2 * a + 3 * b

theorem semigroup23_one_missing : ¬ semigroup23 1 := by
  intro h
  rcases h with ⟨a, b, hab⟩
  omega

theorem semigroup23_twice_one_present : semigroup23 2 := by
  exact ⟨1, 0, by norm_num⟩

noncomputable def eml (x y : ℝ) : ℝ := Real.exp x - Real.log y

theorem EML_left_parenthesization : eml (eml 0 1) 1 = Real.exp 1 := by
  simp [eml]

theorem EML_right_parenthesization : eml 0 (eml 1 1) = 0 := by
  simp [eml]

theorem EML_is_not_associative_at_zero_one :
    eml (eml 0 1) 1 ≠ eml 0 (eml 1 1) := by
  rw [EML_left_parenthesization, EML_right_parenthesization]
  exact ne_of_gt (Real.exp_pos 1)

inductive SearchAuthority where
  | heuristic
  | native
  deriving DecidableEq

def relaxedSearchAuthority : SearchAuthority := .heuristic

theorem relaxed_search_never_certifies_itself :
    relaxedSearchAuthority ≠ .native := by
  decide

end EnvLean.Theory118Core
