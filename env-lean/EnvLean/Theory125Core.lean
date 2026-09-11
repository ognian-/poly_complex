import Mathlib.Tactic

namespace EnvLean.Theory125Core

/-! Finite and typed core for Theory 125.  It does not formalize cyclotomic
rank calculations, Buchweitz--Flenner semiregularity, higher Chow groups,
mixed-Hodge-module nearby cycles, Kuranishi comparison, or any form of the
unrestricted Hodge conjecture. -/

theorem quadratic_pair_count : 7 * 6 / 2 = 21 := by norm_num
theorem grassmannian_incidence_parameters : 8 + 10 + 56 - 1 = 73 := by norm_num
theorem split_tangent_nullity : 74 - 73 = 1 := by norm_num
theorem full_first_response_rank : 108 + 36 = 144 := by norm_num
theorem full_first_response_kernel : 756 - 144 = 612 := by norm_num
theorem plane_normal_obstruction : 36 - 9 = 27 := by norm_num
theorem cyclic_degree_seven_rank_bound : 2 * 6 = 12 := by norm_num
theorem marked_nearby_split : 36 + 150 = 186 := by norm_num
theorem external_product_dimension : 36 * 36 = 1296 := by norm_num

def endpointBoundary (n : ℤ) : Fin 2 → ℤ
  | 0 => n
  | 1 => -n

theorem opposite_carrier_boundary_cancels (n : ℤ) :
    ∀ i, endpointBoundary n i + endpointBoundary (-n) i = 0 := by
  intro i
  fin_cases i <;> simp [endpointBoundary]

theorem same_carrier_inverse_multiplies_to_one (u : ℚ) (h : u ≠ 0) :
    u * u⁻¹ = 1 := by exact mul_inv_cancel₀ h

inductive ChowDegree where | ordinary | higherOne
  deriving DecidableEq

theorem higher_cycle_is_not_ordinary :
    ChowDegree.higherOne ≠ ChowDegree.ordinary := by decide

inductive FamilyCarrier where | fermat | cyclicCover | separableCollision | coupledCollision
  deriving DecidableEq

theorem cyclic_carrier_is_not_fermat :
    FamilyCarrier.cyclicCover ≠ FamilyCarrier.fermat := by decide

theorem separable_family_is_not_coupled :
    FamilyCarrier.separableCollision ≠ FamilyCarrier.coupledCollision := by decide

inductive ResponseOrder where | first | second
  deriving DecidableEq

theorem first_comparison_is_not_second :
    ResponseOrder.first ≠ ResponseOrder.second := by decide

inductive MonodromyMarking where | jointAxes | diagonalOnly
  deriving DecidableEq

theorem joint_marking_is_not_diagonal_only :
    MonodromyMarking.jointAxes ≠ MonodromyMarking.diagonalOnly := by decide

inductive SearchAuthority where | visibility | native | source | formal
  deriving DecidableEq

def reflectionAuthority : SearchAuthority := .visibility

theorem search_is_not_proof_authority :
    reflectionAuthority ≠ .native ∧ reflectionAuthority ≠ .source ∧
    reflectionAuthority ≠ .formal := by decide

end EnvLean.Theory125Core
