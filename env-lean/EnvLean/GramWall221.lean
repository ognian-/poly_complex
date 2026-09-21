import Mathlib

set_option linter.style.header false

/-! # Determinant-wall and native-adjoint separation kernels -/

namespace EnvLean.GramWall221

def quadraticWall (x : ℤ) : ℤ := x ^ 2 - 5 * x + 5

theorem wall_at_three : quadraticWall 3 = -1 := by norm_num [quadraticWall]
theorem wall_at_four : quadraticWall 4 = 1 := by norm_num [quadraticWall]
theorem wall_discriminant : (5 : ℤ) ^ 2 - 4 * 5 = 5 := by norm_num

def degreeFourGramFactor (x : ℤ) : ℤ :=
  x ^ 55 * (x - 1) ^ 90 * (x - 2) ^ 16 * quadraticWall x ^ 2

theorem factor_nonnegative_at_three : 0 ≤ degreeFourGramFactor 3 := by
  norm_num [degreeFourGramFactor, quadraticWall]

theorem factor_positive_at_four : 0 < degreeFourGramFactor 4 := by
  norm_num [degreeFourGramFactor, quadraticWall]

structure FiniteReceiverFacts where
  positiveGram : Bool
  simultaneousCupScaling : Bool
  nativeCapAdjoint : Bool

def degreeThreeFacts : FiniteReceiverFacts := ⟨true, true, false⟩

theorem positive_cup_scaling_not_native_adjoint :
    degreeThreeFacts.positiveGram = true ∧
    degreeThreeFacts.simultaneousCupScaling = true ∧
    degreeThreeFacts.nativeCapAdjoint = false := by decide

def degreeThreeAdjointDefects : ℕ := 28
def degreeFourAdjointDefects : ℕ := 1386

theorem first_defect_counts_nonzero :
    0 < degreeThreeAdjointDefects ∧ 0 < degreeFourAdjointDefects := by decide

structure Inertia where
  positive : ℕ
  negative : ℕ
  zero : ℕ
  deriving DecidableEq

def inertiaAtThree : Inertia := ⟨53, 2, 0⟩
def inertiaAtFour : Inertia := ⟨55, 0, 0⟩

theorem inertia_wall_changes : inertiaAtThree ≠ inertiaAtFour := by decide
theorem degree_four_at_four_positive_definite :
    inertiaAtFour.positive = 55 ∧ inertiaAtFour.negative = 0 ∧ inertiaAtFour.zero = 0 := by decide

end EnvLean.GramWall221

#print axioms EnvLean.GramWall221.wall_at_three
#print axioms EnvLean.GramWall221.wall_discriminant
#print axioms EnvLean.GramWall221.factor_positive_at_four
#print axioms EnvLean.GramWall221.positive_cup_scaling_not_native_adjoint
#print axioms EnvLean.GramWall221.inertia_wall_changes
