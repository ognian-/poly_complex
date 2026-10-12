import Mathlib

/-! Only the reusable orthogonal-remainder kernel. The concrete rational matrix
construction, source PDE, geometric realization and CM11 lattice are not
asserted to be formalized by this file. -/
namespace Theory388QuadraticMinimum

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem orthogonal_remainder (x v : E) (h : inner ℝ x v = 0) :
    ‖x + v‖ ^ 2 = ‖x‖ ^ 2 + ‖v‖ ^ 2 := by
  rw [norm_add_sq_real, h]
  ring

theorem orthogonal_minimum (x v : E) (h : inner ℝ x v = 0) :
    ‖x‖ ^ 2 ≤ ‖x + v‖ ^ 2 := by
  rw [orthogonal_remainder x v h]
  nlinarith [sq_nonneg ‖v‖]

theorem orthogonal_minimum_unique (x v : E) (h : inner ℝ x v = 0)
    (heq : ‖x + v‖ ^ 2 = ‖x‖ ^ 2) : v = 0 := by
  have hz : ‖v‖ ^ 2 = 0 := by
    rw [orthogonal_remainder x v h] at heq
    linarith
  have hn : ‖v‖ = 0 := by nlinarith [norm_nonneg v]
  exact norm_eq_zero.mp hn

#print axioms orthogonal_remainder
#print axioms orthogonal_minimum
#print axioms orthogonal_minimum_unique
end Theory388QuadraticMinimum
