import Mathlib

/-!
Reusable authority boundaries for Theory405. These lemmas do not formalize
the K3 automorphism, the period enclosure, or the geometric correspondence.
They prove the integer-isolation and linear-kernel implications once those
separate hypotheses have been supplied.
-/

namespace Theory405

theorem integer_isolation (m n : ℤ)
    (lower : (n : ℝ) - 1 / 2 < (m : ℝ))
    (upper : (m : ℝ) < (n : ℝ) + 1 / 2) : m = n := by
  have hu : (m : ℝ) < ((n + 1 : ℤ) : ℝ) := by
    push_cast
    linarith
  have hl : ((n - 1 : ℤ) : ℝ) < (m : ℝ) := by
    push_cast
    linarith
  have hu' : m < n + 1 := by exact_mod_cast hu
  have hl' : n - 1 < m := by exact_mod_cast hl
  omega

theorem integer_matrix_isolation {ι κ : Type*} (M N : Matrix ι κ ℤ)
    (lower : ∀ i j, (N i j : ℝ) - 1 / 2 < (M i j : ℝ))
    (upper : ∀ i j, (M i j : ℝ) < (N i j : ℝ) + 1 / 2) : M = N := by
  ext i j
  exact integer_isolation (M i j) (N i j) (lower i j) (upper i j)

section Correspondence

variable {V W : Type*} [AddCommGroup V] [Module ℚ V]
    [AddCommGroup W] [Module ℚ W]

theorem correspondence_kernel_iff
    (C : V →ₗ[ℚ] W) (D : W →ₗ[ℚ] V) (P : V →ₗ[ℚ] V)
    (hDC : ∀ x, D (C x) = (12 : ℚ) • P x)
    (hCP : ∀ x, C (P x) = C x) (x : V) : C x = 0 ↔ P x = 0 := by
  constructor
  · intro hx
    have hz : (12 : ℚ) • P x = 0 := by rw [← hDC, hx, map_zero]
    exact (smul_eq_zero.mp hz).resolve_left (by norm_num)
  · intro hx
    rw [← hCP, hx, map_zero]

theorem correspondence_projector_idempotent
    (C : V →ₗ[ℚ] W) (D : W →ₗ[ℚ] V) (P : V →ₗ[ℚ] V)
    (hDC : ∀ x, D (C x) = (12 : ℚ) • P x)
    (hCP : ∀ x, C (P x) = C x) (x : V) : P (P x) = P x := by
  have heq : (12 : ℚ) • P (P x) = (12 : ℚ) • P x := by
    rw [← hDC, hCP, hDC]
  have hz : (12 : ℚ) • (P (P x) - P x) = 0 := by
    rw [smul_sub, heq, sub_self]
  exact sub_eq_zero.mp ((smul_eq_zero.mp hz).resolve_left (by norm_num))

end Correspondence

#print axioms integer_isolation
#print axioms integer_matrix_isolation
#print axioms correspondence_kernel_iff
#print axioms correspondence_projector_idempotent

end Theory405
