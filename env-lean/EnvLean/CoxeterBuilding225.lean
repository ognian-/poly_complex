import Mathlib

set_option linter.style.header false

/-! # Coefficient walls and Coxeter-factor separators for Theory225 -/

namespace EnvLean.CoxeterBuilding225

def a3Factor (x : ℤ) : ℤ := x * (x ^ 3 - 6 * x ^ 2 + 10 * x - 5)
def a1i26Factor (x : ℤ) : ℤ := x * (x ^ 3 - 7 * x ^ 2 + 11 * x - 5)

/-- Rank three and group order twenty-four do not determine the factor. -/
theorem rank_order_erasure_is_hostile : a3Factor 2 ≠ a1i26Factor 2 := by
  norm_num [a3Factor, a1i26Factor]

theorem Reynolds_normalization : (1 / 4 : ℚ) * 4 = 1 := by norm_num

structure ConeHomologyProfile where
  h0TorsionOrder : ℕ
  h1FreeRank : ℕ

def integralB2Cone : ConeHomologyProfile := ⟨4, 1⟩

theorem integral_B2_cone_profile :
    integralB2Cone.h0TorsionOrder = 4 ∧ integralB2Cone.h1FreeRank = 1 := by
  decide

def buildingVertices (q : ℕ) : ℕ := 2 * (q + 1) * (q ^ 2 + 1)
def buildingEdges (q : ℕ) : ℕ := (q + 1) ^ 2 * (q ^ 2 + 1)
def buildingB1 (q : ℕ) : ℕ := q ^ 4
def relativeApartmentB1 (q : ℕ) : ℕ := q ^ 4 - 1

theorem order_two_building_profile :
    buildingVertices 2 = 30 ∧ buildingEdges 2 = 45 ∧
      buildingB1 2 = 16 ∧ relativeApartmentB1 2 = 15 := by
  decide

end EnvLean.CoxeterBuilding225

#print axioms EnvLean.CoxeterBuilding225.rank_order_erasure_is_hostile
#print axioms EnvLean.CoxeterBuilding225.integral_B2_cone_profile
#print axioms EnvLean.CoxeterBuilding225.order_two_building_profile
