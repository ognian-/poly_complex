import Mathlib

set_option linter.style.header false

/-!
# Theory 245: root-incidence pairing algebra

This formalizes the reusable algebraic deduction from a root-sum law and
an off-diagonal refined-intersection law.  It does **not** formalize the
geometric hypotheses producing either law or the smooth-octic Chow lift.
-/

namespace EnvLean.Theory245Core

theorem diagonal_from_root_sum (m n i d : ℚ)
    (h : d + 7 * i = m * n) : d = m * n - 7 * i := by
  linarith

theorem difference_pairing_from_root_sum (m n i d : ℚ)
    (h : d + 7 * i = m * n) :
    2 * (d - i) = 2 * m * n - 16 * i := by
  linarith

theorem primitive_pairing_identity (m n i : ℚ) :
    2 * m * n - 16 * i = -16 * (i - m * n / 8) := by
  ring

theorem cross_pair_residual : (98 : ℚ) - (8 * 14^2 + 56 * 2^2) / 128 = 84 := by
  norm_num

end EnvLean.Theory245Core

#print axioms EnvLean.Theory245Core.diagonal_from_root_sum
#print axioms EnvLean.Theory245Core.difference_pairing_from_root_sum
#print axioms EnvLean.Theory245Core.primitive_pairing_identity
#print axioms EnvLean.Theory245Core.cross_pair_residual
