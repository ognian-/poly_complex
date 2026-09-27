import Mathlib

/-! Reusable algebraic kernels for addressed zigzag witnesses. The existence of
native field embeddings, analytic normalization and cycle classes is NOT
formalized here. -/
namespace Theory291

def Gap {R : Type*} [Zero R] {n : ℕ} (g : ℕ) (A : Matrix (Fin n) (Fin n) R) : Prop :=
  ∀ i j, j.val < i.val + g → A i j = 0

theorem gap_mul {R : Type*} [Ring R] {n g h : ℕ}
    {A B : Matrix (Fin n) (Fin n) R} (ha : Gap g A) (hb : Gap h B) :
    Gap (g + h) (A * B) := by
  intro i j hij
  rw [Matrix.mul_apply]
  apply Finset.sum_eq_zero
  intro k _
  by_cases hik : k.val < i.val + g
  · rw [ha i k hik, zero_mul]
  · have hkj : j.val < k.val + h := by omega
    rw [hb k j hkj, mul_zero]

theorem gap_two_triple_zero {R : Type*} [Ring R]
    {A B C : Matrix (Fin 5) (Fin 5) R}
    (ha : Gap 2 A) (hb : Gap 2 B) (hc : Gap 2 C) : A * B * C = 0 := by
  have habc := gap_mul (gap_mul ha hb) hc
  ext i j
  exact habc i j (by have := j.isLt; omega)

/-- The observer must annihilate the WHOLE forbidden submodule, not merely
one sampled generator; a nonzero witness then certifies genuine separation. -/
theorem detector_separates {K V W : Type*} [Field K]
    [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    (f : V →ₗ[K] W) (S : Submodule K V) (x : V)
    (annihilates : S ≤ LinearMap.ker f) (detected : f x ≠ 0) : x ∉ S := by
  intro hx
  exact detected (annihilates hx)

#print axioms gap_mul
#print axioms gap_two_triple_zero
#print axioms detector_separates
end Theory291
