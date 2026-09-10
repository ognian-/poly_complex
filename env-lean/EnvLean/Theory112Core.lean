import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace EnvLean.Theory112Core

/-! Bounded algebraic spine only. Self-adjoint unbounded operators, compact
resolvents, heat kernels, JLO entire estimates, Bott periodicity, and Connes
reconstruction remain in their native mathematical receivers. -/

def edgeCommutator (ell du : ℚ) : ℚ := du / ell

theorem edge_distance_witness (ell : ℚ) (h : ell ≠ 0) :
    edgeCommutator ell ell = 1 := by
  simp [edgeCommutator, h]

theorem unitary_scale_distance (ell c : ℚ) (hc : c ≠ 0) :
    (c * (1 / ell))⁻¹ = ell / c := by
  field_simp

def internalLipschitz (_x : ℚ) : ℚ := 0
def internalState₀ (x : ℚ) : ℚ := x
def internalState₁ (x : ℚ) : ℚ := -x

theorem morita_metric_kernel_unbounded (R : ℚ) :
    internalLipschitz (R / 2) = 0 ∧
    internalState₀ (R / 2) - internalState₁ (R / 2) = R := by
  constructor
  · rfl
  · simp [internalState₀, internalState₁]

theorem hostile_spectral_residual :
    (2 : ℚ) * (2 / 3) = 4 / 3 ∧
      (-2 : ℚ) * (2 / 3) = -4 / 3 := by
  norm_num

def edgeJLOCoefficient (ell : ℚ) (k : ℕ) (a₀ du : ℚ) : ℚ :=
  (-1 : ℚ) ^ k * ell⁻¹ ^ (2 * k) /
    (Nat.factorial (2 * k) : ℚ) * a₀ * du ^ (2 * k)

theorem edge_jlo_rank_one (ell a₀ du : ℚ) :
    edgeJLOCoefficient ell 1 a₀ du =
      -(ell⁻¹ ^ 2) / 2 * a₀ * du ^ 2 := by
  simp [edgeJLOCoefficient]

theorem graph_index_global_sum
    (vertices outSum inSum : ℤ) (h : outSum = inSum) :
    vertices + outSum - inSum = vertices := by
  linarith

theorem n14_second_row_dimensions :
    (3 * 14 : ℕ) = 42 ∧ 42 - 39 = 3 ∧ 39 + 3 = 42 := by
  norm_num

theorem fourier_commutator_coefficient (alpha : ℚ) (n k : ℤ) :
    ((n + k : ℤ) : ℚ) + alpha - ((n : ℚ) + alpha) = k := by
  push_cast
  ring

theorem resolvent_response_recurrence (x : ℚ) (hx : x ≠ 0) :
    -(x⁻¹ * x⁻¹) * x ^ 2 = -1 := by
  field_simp

theorem truncation_rank_one_never_zero : (1 : ℕ) ≠ 0 := by
  decide

theorem artin_fibres_separate :
    ([1, 2, 1] : List ℕ) ≠ [1, 2] ∧
      (3 : ℕ) ≠ 4 ∧ (3 : ℕ) ≠ 2 ^ 2 := by
  decide

def searchVisibility : Bool := true
def proofAuthority : Bool := false

theorem search_never_supplies_proof :
    searchVisibility = true ∧ proofAuthority = false := by
  decide

end EnvLean.Theory112Core
