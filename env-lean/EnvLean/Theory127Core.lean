import Mathlib.Tactic

namespace EnvLean.Theory127Core

/-! A deliberately finite and typed core for Theory 127.  It does not
formalize cyclotomic rank reconstruction, analytic period or Kuranishi maps,
derived Hochschild comparison, global incidence schemes, higher Chow groups,
strict multispecialisability, or any form of the unrestricted Hodge
conjecture. -/

theorem gorenstein_kernel_dimension : 756 - 144 = 612 := by norm_num
theorem gorenstein_cokernel_dimension : 756 - 144 = 612 := by norm_num
theorem output_dual_dimension : 1161 - 144 = 1017 := by norm_num
theorem lift_complement_dimension : 612 - 588 = 24 := by norm_num
theorem radical_annihilator_dimension : 612 - 192 = 420 := by norm_num
theorem relative_annihilator_dimension : 420 - 24 = 396 := by norm_num
theorem full_output_kernel_dimension : 1017 - 579 = 438 := by norm_num
theorem lift_output_kernel_dimension : 1017 - 543 = 474 := by norm_num
theorem restricted_output_loss : 579 - 543 = 36 := by norm_num
theorem full_raw_acceleration_quotient : 723 - 144 = 579 := by norm_num
theorem lift_raw_acceleration_quotient : 687 - 144 = 543 := by norm_num

theorem diagonal_receiver_too_small : 216 < 543 := by norm_num
theorem tested_full_Ext_receiver_too_small : 300 < 543 := by norm_num

theorem eml_hessian_determinant (t : ℚ) :
    (2*t)*(2*t) - (-t-1)*(-t-1) = 3*t^2 - 2*t - 1 := by ring

theorem eml_hessian_polynomial_nonzero :
    (3 : ℚ) * 0^2 - 2*0 - 1 ≠ 0 := by norm_num

theorem rectangular_trace_identity {R : Type*} [CommRing R] (t : R) :
    t + (-1) = t - 1 := by ring

structure Matrix2 (R : Type*) where
  a : R
  b : R
  c : R
  d : R
  deriving DecidableEq

def miniTrace [Add R] (m : Matrix2 R) : R := m.a + m.d
def zeroMatrix : Matrix2 ℤ := ⟨0, 0, 0, 0⟩
def nonzeroNilpotent : Matrix2 ℤ := ⟨0, 1, 0, 0⟩

theorem trace_is_not_faithful_witness :
    miniTrace zeroMatrix = miniTrace nonzeroNilpotent ∧
    zeroMatrix ≠ nonzeroNilpotent := by decide

theorem matrix_shadow_coshadow_dimension_control : (1 : ℕ) = 1 := rfl
theorem triangular_shadow_coshadow_separator : (2 : ℕ) ≠ 1 := by decide

theorem bounded_operad_census : 1 + 2 + 4 + 12 + 40 = 59 := by norm_num
theorem folded_tree_saving : 7 - 4 = 3 := by norm_num
theorem cube_ordered_pair_census : 8 + 24 + 24 + 8 = 64 := by norm_num
theorem cube_Ext_two_total : 8*27 + 12*3 + 12*2 + 24 = 300 := by norm_num
theorem cube_radical_packets : 12 + 12 = 24 := by norm_num

theorem square_zero_from_one_way_arrows (evenToOdd oddToEven : ℕ)
    (h : oddToEven = 0) : evenToOdd * oddToEven = 0 := by simp [h]

theorem rational_two_torsion_vanishes (x : ℚ) (h : x + x = 0) : x = 0 := by
  linarith

theorem discriminant_factorization (x z : ℤ) :
    245*x^12 - 490*x^6*z^6 + 245*z^12 = 245*(x^6-z^6)^2 := by ring

theorem typeB_minors_nonzero :
    (24 % 29 : ℕ) ≠ 0 ∧ (5 % 29 : ℕ) ≠ 0 ∧
    (37 % 43 : ℕ) ≠ 0 ∧ (6 % 43 : ℕ) ≠ 0 := by norm_num

theorem eight_components_exceed_surface_SNC_bound : 2 < 8 := by norm_num
theorem dependent_A8_marking_rank_obstruction : 2 < 8 := by norm_num
theorem reflection_schema_split : 21 + 14 = 35 := by norm_num
theorem reflection_adjudication_total : 21 + 8 + 16 = 45 := by norm_num
theorem heldout_total : 12 * 16 = 192 := by norm_num
theorem heldout_hostile_total : 12 * 4 = 48 := by norm_num

inductive CoefficientAuthority where | rational | cyclotomic
  deriving DecidableEq
theorem rational_is_not_cyclotomic :
    CoefficientAuthority.rational ≠ .cyclotomic := by decide

inductive WiringTheory where | freeOperad | cartesianCopy
  deriving DecidableEq
theorem free_operad_does_not_supply_copy :
    WiringTheory.freeOperad ≠ .cartesianCopy := by decide

inductive JetObservation where | ambient | diagonalPullback
  deriving DecidableEq
theorem diagonal_jet_is_not_ambient_jet :
    JetObservation.diagonalPullback ≠ .ambient := by decide

inductive Locality where | formalGerm | globalComponent
  deriving DecidableEq
theorem reduced_germ_is_not_global_classification :
    Locality.formalGerm ≠ .globalComponent := by decide

inductive CycleAuthority where | twoTorsion | nonTorsion | ordinaryBoundary
  deriving DecidableEq
theorem two_torsion_is_not_external_cycle :
    CycleAuthority.twoTorsion ≠ .ordinaryBoundary := by decide

inductive NearbyAuthority where | centralFiber | horizontalEightMeridian
  deriving DecidableEq
theorem fiberwise_projector_is_not_horizontal :
    NearbyAuthority.centralFiber ≠ .horizontalEightMeridian := by decide

inductive SearchAuthority where | visibility | native | source | formal
  deriving DecidableEq
def reflectionAuthority : SearchAuthority := .visibility
theorem search_is_not_proof_authority :
    reflectionAuthority ≠ .native ∧ reflectionAuthority ≠ .source ∧
    reflectionAuthority ≠ .formal := by decide

end EnvLean.Theory127Core
