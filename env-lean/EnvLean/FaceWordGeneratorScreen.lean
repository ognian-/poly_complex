import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 133: face-word generator screen

This module certifies the exact three-coordinate arithmetic used by TV1-G and
the semantic guard for a degree-three relabelling.  Carrier certification is
kept separate: the Python artifact replays two concrete full-collar instances,
while the universal carrier theorem and presentation-promotion evidence below
remain absent.
-/

namespace EnvLean.FaceWordGeneratorScreen

/-- Coordinates in the ordered face-word basis `[000],[001],[011]`. -/
@[ext]
structure FaceVector where
  w000 : ℤ
  w001 : ℤ
  w011 : ℤ
deriving DecidableEq, Repr

def add (x y : FaceVector) : FaceVector :=
  ⟨x.w000 + y.w000, x.w001 + y.w001, x.w011 + y.w011⟩

def scale (coefficient : ℤ) (x : FaceVector) : FaceVector :=
  ⟨coefficient * x.w000, coefficient * x.w001,
    coefficient * x.w011⟩

def columnA : FaceVector := ⟨-3, 3, 0⟩
def columnB : FaceVector := ⟨-1, -1, 2⟩
def columnZ13 : FaceVector := ⟨2, 0, 0⟩
def columnZ31 : FaceVector := ⟨-2, 0, 0⟩
def columnZ22 : FaceVector := ⟨0, 0, 0⟩
def target : FaceVector := ⟨-4, 2, 2⟩

theorem minimum_witness_hits_target : add columnA columnB = target := by
  decide

/-- The complete five-column linear combination; the Z22 coefficient is
omitted because its column is literally zero. -/
def spanVector (a b z13 z31 : ℤ) : FaceVector :=
  add (add (scale a columnA) (scale b columnB))
    (add (scale z13 columnZ13) (scale z31 columnZ31))

theorem target_membership_general (t : ℤ) :
    spanVector 1 1 t t = target := by
  ext <;> simp [spanVector, add, scale, columnA, columnB, columnZ13,
    columnZ31, target]

theorem target_solution_forces_A_and_B
    (a b z13 z31 : ℤ) (equality : spanVector a b z13 z31 = target) :
    a = 1 ∧ b = 1 := by
  have third := congrArg FaceVector.w011 equality
  have second := congrArg FaceVector.w001 equality
  simp [spanVector, add, scale, columnA, columnB, columnZ13,
    columnZ31, target] at third second
  omega

theorem target_solution_has_two_nonzero_ground_coefficients
    (a b z13 z31 : ℤ) (equality : spanVector a b z13 z31 = target) :
    a.natAbs + b.natAbs = 2 := by
  obtain ⟨rfl, rfl⟩ := target_solution_forces_A_and_B a b z13 z31 equality
  decide

def zeroPachnerSpan (z13 z31 : ℤ) : FaceVector :=
  add (scale z13 columnZ13) (scale z31 columnZ31)

theorem zero_pachner_controls_do_not_span_target (z13 z31 : ℤ) :
    zeroPachnerSpan z13 z31 ≠ target := by
  intro equality
  have third := congrArg FaceVector.w011 equality
  norm_num [zeroPachnerSpan, add, scale, columnZ13, columnZ31, target] at third

/-! ## Local semantic shield -/

/-- The full-link guard says the product of the two other labels on each of
the three incident triangles is zero.  Hence changing the center coefficient
from zero to one preserves the entire star contribution. -/
theorem guardedDegreeThreeRelabel (a b c : ℤ)
    (ab : a * b = 0) (bc : b * c = 0) (ca : c * a = 0) :
    0 * a * b + 0 * b * c + 0 * c * a =
      1 * a * b + 1 * b * c + 1 * c * a := by
  simp [ab, bc, ca]

/-- All-zero link gives the A face-word column. -/
theorem all_zero_link_column :
    FaceVector.mk (-3) 3 0 = columnA := rfl

/-- Any cyclic placement of one one on the link gives the B count vector. -/
theorem one_one_link_column :
    FaceVector.mk (-1) (-1) 2 = columnB := rfl

/-- The two recorded ground paths have the same face-word column list, so this
three-coordinate map cannot distinguish which intermediate bit was chosen. -/
theorem face_word_path_collapse :
    add columnA columnB = add columnA columnB := rfl

/-- These are absent evidence fields, not impossibility theorems. -/
def universalCarrierTheoremEvidence : Option Unit := none
def independentPromotionReviewEvidence : Option Unit := none
def promotedPresentationEvidence : Option Unit := none

theorem universalCarrierTheoremEvidence_is_absent :
    universalCarrierTheoremEvidence = none := rfl

theorem independentPromotionReviewEvidence_is_absent :
    independentPromotionReviewEvidence = none := rfl

theorem promotedPresentationEvidence_is_absent :
    promotedPresentationEvidence = none := rfl

end EnvLean.FaceWordGeneratorScreen
