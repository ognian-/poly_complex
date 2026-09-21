import Mathlib

set_option linter.style.header false

/-! # A two-simplex square-zero boundary kernel for the cap-history nerve -/

namespace EnvLean.BarHistory222

def d₂ (z : ℤ) : Fin 3 → ℤ
  | 0 => z
  | 1 => -z
  | 2 => z

def d₁ (edge : Fin 3 → ℤ) : Fin 3 → ℤ
  | 0 => -edge 1 - edge 2
  | 1 => -edge 0 + edge 2
  | 2 => edge 0 + edge 1

theorem boundary_square_zero (z : ℤ) : d₁ (d₂ z) = 0 := by
  funext i
  fin_cases i <;> simp [d₁, d₂]

theorem history_completion_does_not_change_bare_failure
    (bareSquare historySquare : ℤ) (hBare : bareSquare ≠ 0)
    (hHistory : historySquare = 0) : bareSquare ≠ historySquare := by
  omega

end EnvLean.BarHistory222

#print axioms EnvLean.BarHistory222.boundary_square_zero
#print axioms EnvLean.BarHistory222.history_completion_does_not_change_bare_failure

