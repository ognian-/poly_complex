import Mathlib

/- Algebraic kernels only. Chow intersection/composition, analytic existence,
all-degree D-module implications and derived infinite limits remain separately
scoped written/source proofs, not assertions formalized by these kernels. -/
namespace Theory330

theorem correspondence_idempotence_kernel {R : Type*} [Monoid R]
    (C G : R) (h : C * G = 1) : C * G * C = C := by
  rw [h, one_mul]

def gram : Matrix (Fin 2) (Fin 2) ℚ := !![3, 3; 3, 7]
def projectorCoefficients : Matrix (Fin 2) (Fin 2) ℚ :=
  !![7/12, -1/4; -1/4, 1/4]

theorem actual_gram_inverse : projectorCoefficients * gram = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.mul_apply, Fin.sum_univ_two, projectorCoefficients, gram]

theorem actual_correspondence_composition :
    projectorCoefficients * gram * projectorCoefficients = projectorCoefficients :=
  correspondence_idempotence_kernel _ _ actual_gram_inverse

theorem actual_correspondence_self_transpose :
    projectorCoefficients.transpose = projectorCoefficients := by
  ext i j
  fin_cases i <;> fin_cases j <;> norm_num [projectorCoefficients, Matrix.transpose_apply]

theorem flip_defect_identity (A d w e : ℚ) :
    (-e)*((-e)*w + A)-d*(-e) - (e*(e*w+A)-d*e) =
      -2*e*(A-d) := by ring

theorem flip_local_max_threshold (e a d w before after : ℚ)
    (h : after-before = 2*w-2*e*(a-d))
    (maximal : after ≤ before) : w ≤ e*(a-d) := by linarith

theorem class_comparison_requires_injectivity {A B : Type*} (f : A → B)
    (hf : Function.Injective f) (a b : A) (h : f a=f b) : a=b := hf h

end Theory330
#print axioms Theory330.correspondence_idempotence_kernel
#print axioms Theory330.actual_gram_inverse
#print axioms Theory330.actual_correspondence_composition
#print axioms Theory330.actual_correspondence_self_transpose
#print axioms Theory330.flip_defect_identity
#print axioms Theory330.flip_local_max_threshold
#print axioms Theory330.class_comparison_requires_injectivity
