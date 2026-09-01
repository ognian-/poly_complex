import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 702: generic two-dimensional distortion/Hodge/cofactor identities

This file formalizes only the algebraic spine used in Works 699--701.  It
does not formalize associahedron enumeration, positive geometry, analytic EML,
or the bounded affine-window theorem.
-/

namespace EnvLean.DistortionHodgeCofactor

open Matrix

variable {R : Type*} [CommRing R]

abbrev Mat2 (R : Type*) := Matrix (Fin 2) (Fin 2) R

/-- The standard oriented quarter-turn on a two-dimensional coefficient
fibre. -/
def hodge : Mat2 R := !![0, -1; 1, 0]

/-- Polynomial cofactor matrix; no invertibility is required. -/
def cofactor (A : Mat2 R) : Mat2 R :=
  !![A 1 1, -A 1 0; -A 0 1, A 0 0]

/-- Euclidean pullback-metric distortion. -/
def distortion (A : Mat2 R) : Mat2 R := A.transpose * A - 1

theorem hodge_sq : (hodge : Mat2 R) * hodge = -1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [hodge, Matrix.mul_apply, Fin.sum_univ_succ]

theorem hodge_transpose_mul : (hodge : Mat2 R).transpose * hodge = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [hodge, Matrix.mul_apply, Fin.sum_univ_succ]

/-- Hodge rotation intertwines the defining and cofactor representations. -/
theorem hodge_mul (A : Mat2 R) : hodge * A = cofactor A * hodge := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [hodge, cofactor, Matrix.mul_apply, Fin.sum_univ_succ]

/-- Cofactor is a genuine representation in dimension two. -/
theorem cofactor_mul (A B : Mat2 R) :
    cofactor (B * A) = cofactor B * cofactor A := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [cofactor, Matrix.mul_apply, Fin.sum_univ_succ] <;> ring

/-- The metric distortion is a transported additive cocycle. -/
theorem distortion_mul (A B : Mat2 R) :
    distortion (B * A) =
      A.transpose * distortion B * A + distortion A := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [distortion, Matrix.mul_apply, Fin.sum_univ_succ] <;> ring

/-- Generator-side and syzygy-side distortion are Hodge conjugates. -/
theorem cofactor_distortion (A : Mat2 R) :
    distortion (cofactor A) = hodge * distortion A * (-hodge) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [distortion, hodge, cofactor, Matrix.mul_apply,
      Matrix.vecMul, dotProduct, Fin.sum_univ_succ] <;> ring

/-- The two-arrow mixed naturality square. -/
theorem hodge_composite (A B : Mat2 R) :
    hodge * (B * A) = cofactor B * cofactor A * hodge := by
  rw [hodge_mul, cofactor_mul]

/-- The cofactor-side distortion obeys its own transported cocycle. -/
theorem cofactor_distortion_mul (A B : Mat2 R) :
    distortion (cofactor B * cofactor A) =
      (cofactor A).transpose * distortion (cofactor B) * cofactor A +
        distortion (cofactor A) := by
  exact distortion_mul (cofactor A) (cofactor B)

/-- The Hodge image of `(u,v)` is the minimal two-generator Koszul
boundary `(-v,u)`. -/
theorem hodge_generator (u v : R) :
    hodge.mulVec ![u, v] = ![-v, u] := by
  funext i
  fin_cases i <;> simp [hodge, Matrix.mulVec, dotProduct, Fin.sum_univ_succ]

/-- The weighted Koszul boundary has zero next boundary. -/
theorem koszul_sq_zero (u v : R) :
    dotProduct ![u, v] ![-v, u] = 0 := by
  simp [dotProduct, Fin.sum_univ_succ]
  ring

end EnvLean.DistortionHodgeCofactor
