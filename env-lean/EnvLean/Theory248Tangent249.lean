import Mathlib

/-!
The finite Jacobian-ring monomial kernel behind the Theory 248 selected
Fermat-octic tangent. This does not formalize the relative algebraic cycle.
The ring is `ℚ[z₀,…,z₅]/(zᵢ⁷)` at the level of exponent vectors.
-/

namespace Theory248Tangent249

abbrev Exp := Fin 6 → ℕ

def mulExp (a b : Exp) : Option Exp :=
  if ∀ i : Fin 6, a i + b i ≤ 6 then
    some (fun i => a i + b i)
  else none

def qLeft : Exp := ![4, 4, 0, 0, 0, 0]
def qRight : Exp := ![0, 0, 0, 4, 4, 0]

def pOne : Exp := ![0, 0, 5, 4, 4, 5]
def pThree : Exp := ![2, 2, 1, 6, 6, 1]
def pFive : Exp := ![4, 4, 5, 0, 0, 5]
def pSeven : Exp := ![6, 6, 1, 2, 2, 1]

def targetA : Exp := ![4, 4, 5, 4, 4, 5]
def targetB : Exp := ![6, 6, 1, 6, 6, 1]

theorem matching_first :
    mulExp qLeft pOne = some targetA ∧
    mulExp qRight pFive = some targetA := by
  decide

theorem matching_second :
    mulExp qLeft pThree = some targetB ∧
    mulExp qRight pSeven = some targetB := by
  decide

theorem off_diagonal_vanish :
    mulExp qRight pOne = none ∧
    mulExp qRight pThree = none ∧
    mulExp qLeft pFive = none ∧
    mulExp qLeft pSeven = none := by
  decide

theorem distinct_targets : targetA ≠ targetB := by
  decide

def tangentCoordinates (a b c d : ℚ) : ℚ × ℚ := (a - c, b - d)

theorem tangent_kernel (a b c d : ℚ) :
    tangentCoordinates a b c d = (0, 0) ↔ a = c ∧ b = d := by
  simp [tangentCoordinates, Prod.mk.injEq, sub_eq_zero]

theorem tangent_coordinates_surjective (x y : ℚ) :
    ∃ a b c d : ℚ, tangentCoordinates a b c d = (x, y) := by
  refine ⟨x, y, 0, 0, ?_⟩
  simp [tangentCoordinates]

/-! The exact finite multiplication supporting Theory 249's mixed-direction
period obstruction. Nonvanishing of the selected coefficient and the
geometric Gauss–Manin interpretation remain outside this module. -/

def qMixed : Exp := ![3, 1, 1, 1, 1, 1]
def mixedTarget : Exp := ![3, 1, 6, 5, 5, 6]
def periodTest : Exp := ![3, 5, 0, 1, 1, 0]
def socle : Exp := ![6, 6, 6, 6, 6, 6]

theorem mixed_one_survives : mulExp qMixed pOne = some mixedTarget := by
  decide

theorem mixed_other_three_vanish :
    mulExp qMixed pThree = none ∧
    mulExp qMixed pFive = none ∧
    mulExp qMixed pSeven = none := by
  decide

theorem mixed_period_pairing :
    mulExp qMixed periodTest = some pSeven ∧
    mulExp pOne pSeven = some socle := by
  decide

end Theory248Tangent249
