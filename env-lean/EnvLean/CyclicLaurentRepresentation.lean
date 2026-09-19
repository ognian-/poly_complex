import Mathlib.Algebra.Polynomial.Laurent
import Mathlib.Data.ZMod.Basic
import Mathlib.LinearAlgebra.Matrix.Charpoly.Basic
import Mathlib.LinearAlgebra.Matrix.Permutation

set_option linter.style.header false

/-!
# Cyclic polynomial representation and Laurent-ready shift

This module isolates the exact finite-cover algebra used by Theory 202.  The
coefficient ring is arbitrary and the cyclic shift is a genuine permutation
matrix, bundled both as a matrix and as a unit so that a future Laurent
functional calculus has the required invertible image of `X`.  In particular,
none of the structural results below is a finite numerical shadow.
-/

namespace EnvLean.CyclicLaurentRepresentation

open Polynomial

variable (R : Type*) [CommRing R]
variable (N : ℕ) [NeZero N]

/-- Translation by one on the cyclic deck group. -/
def cyclicPerm : Equiv.Perm (ZMod N) :=
  Equiv.addRight 1

/-- The matrix which sends a vector `v` to `i ↦ v (i - 1)`. -/
def cyclicShift : Matrix (ZMod N) (ZMod N) R :=
  ((cyclicPerm N)⁻¹).permMatrix R

/-- The cyclic shift, bundled as a unit. -/
def cyclicShiftUnit : (Matrix (ZMod N) (ZMod N) R)ˣ :=
  (Matrix.permMatrixHom (R := R)).toHomUnits (cyclicPerm N)

@[simp]
theorem coe_cyclicShiftUnit :
    ↑(cyclicShiftUnit R N) = cyclicShift R N :=
  rfl

/-- Evaluation of an ordinary polynomial on the cyclic shift. -/
def cyclicPolynomialRep :
    R[X] →+* Matrix (ZMod N) (ZMod N) R :=
  Polynomial.eval₂RingHom' (Matrix.scalar (ZMod N)) (cyclicShift R N)
    (fun a ↦ Matrix.scalar_commute a (fun _ ↦ Commute.all _ _) _)

@[simp]
theorem cyclicPolynomialRep_C (a : R) :
    cyclicPolynomialRep R N (C a) = Matrix.scalar (ZMod N) a := by
  simp [cyclicPolynomialRep]

@[simp]
theorem cyclicPolynomialRep_X :
    cyclicPolynomialRep R N X = cyclicShift R N := by
  simp [cyclicPolynomialRep]

@[simp]
theorem cyclicPolynomialRep_add (p q : R[X]) :
    cyclicPolynomialRep R N (p + q) =
      cyclicPolynomialRep R N p + cyclicPolynomialRep R N q :=
  map_add _ _ _

@[simp]
theorem cyclicPolynomialRep_mul (p q : R[X]) :
    cyclicPolynomialRep R N (p * q) =
      cyclicPolynomialRep R N p * cyclicPolynomialRep R N q :=
  map_mul _ _ _

/-- Factorization is visible at every finite cyclic level. -/
theorem det_cyclicPolynomialRep_mul (p q : R[X]) :
    Matrix.det (cyclicPolynomialRep R N (p * q)) =
      Matrix.det (cyclicPolynomialRep R N p) *
        Matrix.det (cyclicPolynomialRep R N q) := by
  rw [cyclicPolynomialRep_mul, Matrix.det_mul]

/-- Pointwise form of the cyclic shift action. -/
theorem cyclicShift_mulVec (v : ZMod N → R) :
    Matrix.mulVec (cyclicShift R N) v = fun i ↦ v (i - 1) := by
  rw [cyclicShift, Matrix.permMatrix_mulVec]
  ext i
  simp [cyclicPerm, sub_eq_add_neg]

end EnvLean.CyclicLaurentRepresentation
