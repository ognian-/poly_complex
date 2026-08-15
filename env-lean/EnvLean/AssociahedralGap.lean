import Mathlib

set_option linter.style.header false

/-!
# Work 69: finite associahedral comparison certificates

This file certifies two literal integer matrices from the selected labelled
hexagon presentation.  It does not identify associahedral cells with rewrite
cells and proves nothing about other polygons or Grassmannians.

The columns of `faceCoordinates` are the nine oriented facet boundaries in
the fixed Work-53 fundamental-cycle basis.  The displayed primitive vector is
their unique relation at the level witnessed here: it lies in the kernel, and
deleting its first coordinate leaves an `8 x 8` minor of determinant one.

The second certificate composes the fixed graph-cycle-to-six-syzygy matrix
with projection to the polynomial Koszul coordinate.  The composite is
literally zero.  Thus the eight selected graph-cycle directions miss that one
minimal coordinate; no broader resolution or coherence claim is made.
-/

namespace EnvLean.AssociahedralGap

/-- Nine oriented associahedral facet boundaries in eight fixed fundamental-
cycle coordinates.  Rows are cycle coordinates and columns are facets. -/
def faceCoordinates : Matrix (Fin 8) (Fin 9) ℤ :=
  !![1, 0, 0, 0, 0, 0,  0,  1,  0;
     0, 0, 0, 0, 1, 0, -1,  0,  0;
     0, 1, 0, 0, 0, 0,  0,  0,  1;
     0, 0, 0, 0, 0, 1,  0, -1,  0;
     0, 0, 1, 0, 0,-1,  0,  0,  0;
     0, 0, 0, 1, 0, 1,  0,  0,  0;
     0, 0, 0, 0, 1,-1,  0,  0,  0;
     0, 0, 0, 0, 0, 1,  0,  0, -1]

/-- The fixed primitive, fully supported relation among the nine columns. -/
def faceRelation : Fin 9 → ℤ :=
  ![-1, -1, 1, -1, 1, 1, 1, 1, 1]

/-- The displayed relation has zero boundary in cycle coordinates. -/
theorem faceCoordinates_mulVec_faceRelation :
    faceCoordinates.mulVec faceRelation = 0 := by
  native_decide

/-- A unit coordinate certifies that the displayed integral relation is
primitive (its coefficients have no common nonunit divisor). -/
theorem faceRelation_has_unit_coordinate : faceRelation 2 = 1 := by
  rfl

/-- Delete the first facet column.  This is the exact square minor used as the
rank-eight and saturation witness. -/
def faceUnitMinor : Matrix (Fin 8) (Fin 8) ℤ :=
  fun row column ↦ faceCoordinates row column.succ

/-- The selected maximal minor is a unit.  In particular, the displayed
`8 x 9` map has full row rank over `ℤ` and over every field, and its image is
saturated. -/
theorem faceUnitMinor_det : faceUnitMinor.det = 1 := by
  native_decide

theorem faceUnitMinor_det_isUnit : IsUnit faceUnitMinor.det := by
  rw [faceUnitMinor_det]
  exact isUnit_one

/-- The displayed primitive relation spans the entire integral kernel.  This
is proved directly from the eight literal row equations, rather than inferred
from a numerical rank computation. -/
theorem faceRelation_spans_kernel (vector : Fin 9 → ℤ)
    (boundary : faceCoordinates.mulVec vector = 0) :
    ∃ coefficient : ℤ, vector = coefficient • faceRelation := by
  have row0 := congrFun boundary (0 : Fin 8)
  have row1 := congrFun boundary (1 : Fin 8)
  have row2 := congrFun boundary (2 : Fin 8)
  have row3 := congrFun boundary (3 : Fin 8)
  have row4 := congrFun boundary (4 : Fin 8)
  have row5 := congrFun boundary (5 : Fin 8)
  have row6 := congrFun boundary (6 : Fin 8)
  have row7 := congrFun boundary (7 : Fin 8)
  simp [faceCoordinates, Matrix.mulVec, dotProduct, Fin.sum_univ_succ] at row0 row1 row2 row3
  simp [faceCoordinates, Matrix.mulVec, dotProduct, Fin.sum_univ_succ] at row4 row5 row6 row7
  refine ⟨vector 5, ?_⟩
  funext index
  fin_cases index <;> simp [faceRelation] <;> omega

/-- Exact kernel classification for this one displayed matrix. -/
theorem faceCoordinates_mulVec_eq_zero_iff (vector : Fin 9 → ℤ) :
    faceCoordinates.mulVec vector = 0 ↔
      ∃ coefficient : ℤ, vector = coefficient • faceRelation := by
  constructor
  · exact faceRelation_spans_kernel vector
  · rintro ⟨coefficient, rfl⟩
    rw [Matrix.mulVec_smul, faceCoordinates_mulVec_faceRelation, smul_zero]

/-- The coefficient in the kernel classification is unique. -/
theorem faceRelation_coefficient_unique {left right : ℤ}
    (equality : left • faceRelation = right • faceRelation) : left = right := by
  have coordinate := congrFun equality (2 : Fin 9)
  simpa [faceRelation] using coordinate

/-- Coordinates of the eight graph cycles in the fixed five-element basis of
the six-generator defect syzygy module.  The fifth row is the polynomial
Koszul lift; the first four are constant redundancies. -/
def cyclesToSixSyzygies : Matrix (Fin 5) (Fin 8) ℤ :=
  !![0, 0,  0, 0,  0, 0, 0,  0;
     0, 0,  1, 0,  1, 1, 0,  1;
     0, 0, -1, 0, -1, 0, 1, -1;
     1, 0,  1, 1,  1, 0, 0,  1;
     0, 0,  0, 0,  0, 0, 0,  0]

/-- Projection from the five compressed syzygy coordinates to the one
minimal Koszul coordinate. -/
def sixToMinimalSyzygy : Matrix (Fin 1) (Fin 5) ℤ :=
  !![0, 0, 0, 0, 1]

/-- The selected graph cycles have zero image in the minimal Koszul
coordinate.  This is a finite matrix identity for the fixed presentation. -/
theorem cyclesToMinimalSyzygy_zero :
    sixToMinimalSyzygy * cyclesToSixSyzygies = 0 := by
  native_decide

end EnvLean.AssociahedralGap
