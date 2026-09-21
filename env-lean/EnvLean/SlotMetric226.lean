import Mathlib

set_option linter.style.header false

/-! # Two-slot metric connection identities for Theory226 -/

namespace EnvLean.SlotMetric226

/-- Diagonal entry of the canonical connection for
`K(x)=[[1,1/x],[1/x,1]]`. -/
def gammaDiag (x : ℚ) : ℚ := 1 / (2 * x * (x ^ 2 - 1))

/-- Off-diagonal entry of the same connection. -/
def gammaOff (x : ℚ) : ℚ := -1 / (2 * (x ^ 2 - 1))

theorem metric_diagonal_entry {x : ℚ} (hx : x ≠ 0) (hw : x ^ 2 ≠ 1) :
    2 * (gammaDiag x + gammaOff x / x) = 0 := by
  have hd : x ^ 2 - 1 ≠ 0 := sub_ne_zero.mpr hw
  rw [gammaDiag, gammaOff]
  field_simp [hx, hd]
  ring

theorem metric_off_diagonal_entry {x : ℚ} (hx : x ≠ 0) (hw : x ^ 2 ≠ 1) :
    2 * (gammaOff x + gammaDiag x / x) = -1 / x ^ 2 := by
  have hd : x ^ 2 - 1 ≠ 0 := sub_ne_zero.mpr hw
  rw [gammaDiag, gammaOff]
  field_simp [hx, hd]
  ring

def symmetricEigenvalue (x : ℚ) : ℚ := -1 / (2 * x * (x + 1))
def antisymmetricEigenvalue (x : ℚ) : ℚ := 1 / (2 * x * (x - 1))

theorem slot_mixing_nonzero {x : ℚ} (hw : x ^ 2 ≠ 1) : gammaOff x ≠ 0 := by
  have hd : x ^ 2 - 1 ≠ 0 := sub_ne_zero.mpr hw
  exact div_ne_zero (by norm_num) (mul_ne_zero (by norm_num) hd)

end EnvLean.SlotMetric226

#print axioms EnvLean.SlotMetric226.metric_diagonal_entry
#print axioms EnvLean.SlotMetric226.metric_off_diagonal_entry
#print axioms EnvLean.SlotMetric226.slot_mixing_nonzero
