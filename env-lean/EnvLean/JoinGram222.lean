import Mathlib

set_option linter.style.header false

/-! # Zeta--diagonal Gram factorization kernel for Theory222 -/

namespace EnvLean.JoinGram222

open scoped BigOperators

variable {ι R : Type*} [Fintype ι] [DecidableEq ι] [CommRing R]

def zetaGram (Z : Matrix ι ι R) (h : ι → R) : Matrix ι ι R :=
  Z * Matrix.diagonal h * Z.transpose

theorem zetaGram_det (Z : Matrix ι ι R) (h : ι → R)
    (hZ : Z.det = 1) :
    (zetaGram Z h).det = ∏ i, h i := by
  simp [zetaGram, Matrix.det_mul, hZ]

theorem even_add {a b : ℕ} (ha : Even a) (hb : Even b) : Even (a + b) :=
  ha.add hb

theorem even_finset_sum {α : Type*} (s : Finset α) (degree : α → ℕ)
    (h : ∀ x ∈ s, Even (degree x)) : Even (∑ x ∈ s, degree x) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
      rw [Finset.sum_insert ha]
      exact (h a (by simp)).add (ih (by
        intro x hx
        exact h x (by simp [hx])))

end EnvLean.JoinGram222

#print axioms EnvLean.JoinGram222.zetaGram_det
#print axioms EnvLean.JoinGram222.even_finset_sum

