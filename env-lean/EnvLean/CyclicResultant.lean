import EnvLean.CyclicLaurentRepresentation
import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.RingTheory.Polynomial.Resultant.Basic
import Mathlib.Tactic

set_option linter.style.header false

/-!
# Cyclic determinants and resultant orientation

The first theorem is a general matrix identity.  It fixes the exact resultant
order, including the sign which disappears from the absolute-value evidence
in Theory 202.  The cyclic specialization is parameterized by the natural
characteristic-polynomial certificate.  A fully kernel-checked three-cycle
then supplies a hostile odd-degree/odd-cover test.
-/

namespace EnvLean.CyclicResultant

open Polynomial
open EnvLean.CyclicLaurentRepresentation

variable {R : Type*} [CommRing R] [Nontrivial R]
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- For a linear polynomial, determinant evaluation is exactly the resultant
with the characteristic polynomial in the first argument. -/
theorem det_sub_scalar_eq_resultant_charpoly_linear
    (A : Matrix ι ι R) (a : R) :
    Matrix.det (A - Matrix.scalar ι a) =
      A.charpoly.resultant (X - C a) (Fintype.card ι) 1 := by
  have hdeg : A.charpoly.natDegree ≤ Fintype.card ι := by
    rw [Matrix.charpoly_natDegree_eq_dim]
  rw [Polynomial.resultant_X_sub_C_right A.charpoly (Fintype.card ι) a hdeg]
  rw [Matrix.eval_charpoly]
  have hneg : A - Matrix.scalar ι a = -(Matrix.scalar ι a - A) := by
    abel
  rw [hneg, Matrix.det_neg]

variable (R)
variable (N : ℕ) [NeZero N]

/-- Once the cyclic permutation characteristic polynomial is registered, the
linear finite-cover determinant/resultant identity follows without any
further computation. -/
theorem cyclic_linear_det_eq_resultant
    (hchar : (cyclicShift R N).charpoly = X ^ N - 1) (a : R) :
    Matrix.det (cyclicPolynomialRep R N (X - C a)) =
      (X ^ N - 1 : R[X]).resultant (X - C a) N 1 := by
  rw [map_sub, cyclicPolynomialRep_X, cyclicPolynomialRep_C, ← hchar]
  simpa using
    (det_sub_scalar_eq_resultant_charpoly_linear (cyclicShift R N) a)

/-- Reversing the two resultant arguments contributes the parity sign. -/
theorem cyclic_linear_resultant_reverse
    (hchar : (cyclicShift R N).charpoly = X ^ N - 1) (a : R) :
    (X - C a).resultant (X ^ N - 1 : R[X]) 1 N =
      (-1 : R) ^ N * Matrix.det (cyclicPolynomialRep R N (X - C a)) := by
  rw [Polynomial.resultant_comm]
  simp only [one_mul]
  rw [← cyclic_linear_det_eq_resultant R N hchar a]

/-! ## Exact odd-cover hostile control -/

theorem cyclicShift_charpoly_three :
    (cyclicShift ℤ 3).charpoly = X ^ 3 - 1 := by
  let e : ZMod 3 ≃ Fin 3 := Equiv.refl (Fin 3)
  let P : Matrix (Fin 3) (Fin 3) ℤ :=
    !![0, 0, 1;
       1, 0, 0;
       0, 1, 0]
  have hmatrix : Matrix.reindex e e (cyclicShift ℤ 3) = P := by
    decide
  rw [← Matrix.charpoly_reindex e]
  rw [hmatrix, Matrix.charpoly, Matrix.det_fin_three]
  simp [Matrix.charmatrix, P]
  ring

theorem cyclic_three_linear_det_eq_resultant (a : ℤ) :
    Matrix.det (cyclicPolynomialRep ℤ 3 (X - C a)) =
      (X ^ 3 - 1 : ℤ[X]).resultant (X - C a) 3 1 := by
  exact cyclic_linear_det_eq_resultant ℤ 3 cyclicShift_charpoly_three a

/-- With odd cover degree and odd polynomial degree, the forward determinant
is `-7`; taking an absolute value would conceal the orientation. -/
theorem cyclic_three_X_sub_two_det :
    Matrix.det (cyclicPolynomialRep ℤ 3 (X - C 2)) = -7 := by
  rw [cyclic_three_linear_det_eq_resultant]
  rw [Polynomial.resultant_X_sub_C_right (X ^ 3 - 1 : ℤ[X]) 3 2 (by compute_degree)]
  norm_num

theorem cyclic_three_X_sub_two_resultant_forward :
    (X ^ 3 - 1 : ℤ[X]).resultant (X - C 2) 3 1 = -7 := by
  rw [Polynomial.resultant_X_sub_C_right (X ^ 3 - 1 : ℤ[X]) 3 2 (by compute_degree)]
  norm_num

theorem cyclic_three_X_sub_two_resultant_reverse :
    (X - C 2 : ℤ[X]).resultant (X ^ 3 - 1) 1 3 = 7 := by
  rw [Polynomial.resultant_X_sub_C_left (X ^ 3 - 1 : ℤ[X]) 3 2 (by compute_degree)]
  norm_num

end EnvLean.CyclicResultant
