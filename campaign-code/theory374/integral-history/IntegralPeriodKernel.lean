import Mathlib

namespace Theory374

/-- Arithmetic shadow only: the native orbit and period formulas are external inputs. -/
theorem no_integer_period_one (a : ℤ) : 27 * a ≠ 1 := by
  omega

/-- An integer period supplied with the actual divisibility certificate cannot equal one. -/
theorem period_certificate_obstruction (a period : ℤ) (h : period = 27 * a) :
    period ≠ 1 := by
  subst period
  exact no_integer_period_one a

end Theory374
