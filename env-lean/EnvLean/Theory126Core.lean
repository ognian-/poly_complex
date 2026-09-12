import Mathlib.Tactic

namespace EnvLean.Theory126Core

/-! Finite and typed core for Theory 126. It does not formalize Griffiths--
Dwork reduction, analytic period maps, Kuranishi or semiregularity comparison,
mixed-Hodge-module nearby cycles, global Grassmannian schemes, higher Chow
nontriviality, correspondence existence, or any form of the unrestricted
Hodge conjecture. -/

theorem full_symmetric_pair_count : 612 * 613 / 2 = 187578 := by norm_num
theorem full_quotient_rank : 723 - 144 = 579 := by norm_num
theorem full_curried_radical : 612 - 420 = 192 := by norm_num
theorem eight_plane_obstruction_rank : 756 - 588 = 168 := by norm_num
theorem Hodge_object_domain_mismatch : 612 - 588 = 24 := by norm_num
theorem liftable_Hessian_loss : 579 - 543 = 36 := by norm_num
theorem liftable_curried_loss : 420 - 396 = 24 := by norm_num
theorem radical_survives_restriction : 588 - 396 = 192 := by norm_num
theorem typeB_subspace_count : 6 * 5 / 2 = 15 := by norm_num
theorem typeB_incidence_count : 15 * 3 = 45 := by norm_num
theorem F2_Grassmannian_count : ((2^6-1)*(2^6-2)*(2^6-2^2)*(2^6-2^3)) /
    ((2^4-1)*(2^4-2)*(2^4-2^2)*(2^4-2^3)) = 651 := by norm_num
theorem F3_Grassmannian_count : ((3^6-1)*(3^6-3)*(3^6-3^2)*(3^6-3^3)) /
    ((3^4-1)*(3^4-3)*(3^4-3^2)*(3^4-3^3)) = 11011 := by norm_num

def endpointBoundary (n : ℤ) : Fin 2 → ℤ
  | 0 => n
  | 1 => -n

theorem distinct_carrier_boundary_cancels (n : ℤ) :
    ∀ i, endpointBoundary n i + endpointBoundary (-n) i = 0 := by
  intro i
  fin_cases i <;> simp [endpointBoundary]

theorem coupled_critical_value_nonzero : (12 : ℚ) / 5 ≠ 0 := by norm_num
theorem coupled_Jacobian_rows_equal :
    (7 : ℚ) + 7/5 = 6*(7/5) := by norm_num

theorem kernel_image_annihilator {R : Type*} [CommRing R]
    (P g h ell : R) (hg : P * g = 0) : g * (P * h) * ell = 0 := by
  calc
    g * (P * h) * ell = (P * g) * h * ell := by ring
    _ = 0 := by simp [hg]

inductive CorrespondenceCodimension where | two | three
  deriving DecidableEq
inductive OrdinaryBoundaryTarget where | CH1 | CH2
  deriving DecidableEq

def localizationTarget : CorrespondenceCodimension → OrdinaryBoundaryTarget
  | .two => .CH1
  | .three => .CH2

theorem codimension_two_does_not_land_CH2 :
    localizationTarget .two ≠ .CH2 := by decide
theorem codimension_three_lands_CH2 :
    localizationTarget .three = .CH2 := rfl

inductive LiftDomain where | Hodge612 | object588
  deriving DecidableEq
theorem Hodge_domain_is_not_object_domain :
    LiftDomain.Hodge612 ≠ LiftDomain.object588 := by decide

inductive SearchAuthority where | visibility | native | source | formal
  deriving DecidableEq
def reflectionAuthority : SearchAuthority := .visibility
theorem search_is_not_proof_authority :
    reflectionAuthority ≠ .native ∧ reflectionAuthority ≠ .source ∧
    reflectionAuthority ≠ .formal := by decide

end EnvLean.Theory126Core
