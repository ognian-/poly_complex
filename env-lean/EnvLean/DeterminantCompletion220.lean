import Mathlib

set_option linter.style.header false

/-! # Stable rational and ordered-exponential determinant kernels -/

namespace EnvLean.DeterminantCompletion220

def midpointLogBound (N : ℚ) : ℚ := 5 / (24 * N)

theorem midpointLogBound_positive {N : ℚ} (hN : 0 < N) :
    0 < midpointLogBound N := by
  simp [midpointLogBound, hN]

theorem midpointLogBound_halves (N : ℚ) :
    midpointLogBound (2 * N) = midpointLogBound N / 2 := by
  unfold midpointLogBound
  by_cases hN : N = 0
  · simp [hN]
  · field_simp [hN]

theorem exponential_error_transport {difference epsilon : ℝ}
    (lower : -epsilon ≤ difference) (upper : difference ≤ epsilon) :
    Real.exp (-epsilon) ≤ Real.exp difference ∧
      Real.exp difference ≤ Real.exp epsilon := by
  exact ⟨Real.exp_le_exp.mpr lower, Real.exp_le_exp.mpr upper⟩

structure DeterminantGuard where
  zeroModeRemoved : Bool
  logIntegrable : Bool
  degreewiseClosed : Bool

def compactClientGuard : DeterminantGuard := ⟨true, true, false⟩

theorem compact_client_is_determinant_ready : compactClientGuard.logIntegrable = true := rfl
theorem compact_client_not_torsion_ready : compactClientGuard.degreewiseClosed = false := rfl

end EnvLean.DeterminantCompletion220

#print axioms EnvLean.DeterminantCompletion220.midpointLogBound_positive
#print axioms EnvLean.DeterminantCompletion220.midpointLogBound_halves
#print axioms EnvLean.DeterminantCompletion220.exponential_error_transport
#print axioms EnvLean.DeterminantCompletion220.compact_client_not_torsion_ready
