import Mathlib

namespace Theory307

/-- The second corrected piece of a one-sided cumulative flag.
The order of multiplication is essential in a noncommutative ring. -/
def repairedPiece {R : Type*} [Ring R] (e a b : R) : R := (e - a) * b

/-- Idempotence of the corrected piece. This is a ring kernel only:
no correspondence identity or faithfulness of realization is assumed. -/
theorem repaired_piece_idempotent {R : Type*} [Ring R] (e a b : R)
    (haa : a * a = a) (hbb : b * b = b)
    (hea : e * a = a) (hbe : b * e = b) (hba : b * a = a) :
    repairedPiece e a b * repairedPiece e a b = repairedPiece e a b := by
  have hqa : (e - a) * a = 0 := by rw [sub_mul, hea, haa, sub_self]
  have hbq : b * (e - a) = b - a := by rw [mul_sub, hbe, hba]
  dsimp [repairedPiece]
  calc
    (e - a) * b * ((e - a) * b) = (e - a) * (b * (e - a)) * b := by
      noncomm_ring
    _ = (e - a) * (b - a) * b := by rw [hbq]
    _ = ((e - a) * b) * b - ((e - a) * a) * b := by noncomm_ring
    _ = (e - a) * b := by rw [hqa, zero_mul, sub_zero, mul_assoc, hbb]

/-- Left orthogonality uses the right E-corner identity separately. -/
theorem repaired_piece_left_orthogonal {R : Type*} [Ring R] (e a b : R)
    (haa : a * a = a) (hae : a * e = a) :
    a * repairedPiece e a b = 0 := by
  dsimp [repairedPiece]
  rw [← mul_assoc, mul_sub, hae, haa, sub_self, zero_mul]

/-- Right orthogonality uses one-sided absorption b*a=a, not a*b=a. -/
theorem repaired_piece_right_orthogonal {R : Type*} [Ring R] (e a b : R)
    (haa : a * a = a) (hea : e * a = a) (hba : b * a = a) :
    repairedPiece e a b * a = 0 := by
  dsimp [repairedPiece]
  rw [mul_assoc, hba, sub_mul, hea, haa, sub_self]

/-- Adding the corrected orthogonal piece gives an actual cumulative
idempotent even when the original cumulative projectors do not commute. -/
theorem repaired_cumulative_idempotent {R : Type*} [Ring R] (e a b : R)
    (haa : a * a = a) (hbb : b * b = b)
    (hea : e * a = a) (hae : a * e = a)
    (hbe : b * e = b) (hba : b * a = a) :
    (a + repairedPiece e a b) * (a + repairedPiece e a b) =
      a + repairedPiece e a b := by
  have hd := repaired_piece_idempotent e a b haa hbb hea hbe hba
  have hl := repaired_piece_left_orthogonal e a b haa hae
  have hr := repaired_piece_right_orthogonal e a b haa hea hba
  calc
    (a + repairedPiece e a b) * (a + repairedPiece e a b) =
        a * a + a * repairedPiece e a b + repairedPiece e a b * a +
          repairedPiece e a b * repairedPiece e a b := by noncomm_ring
    _ = a + repairedPiece e a b := by rw [haa, hl, hr, hd]; simp

/-- These two absorptions imply equal cumulative images in every ordinary
representation, without falsely identifying the two cumulative operators. -/
theorem repaired_cumulative_absorption {R : Type*} [Ring R] (e a b : R)
    (hbb : b * b = b) (heb : e * b = b)
    (hbe : b * e = b) (hba : b * a = a) :
    (a + repairedPiece e a b) * b = b ∧
      b * (a + repairedPiece e a b) = a + repairedPiece e a b := by
  have hd : repairedPiece e a b = b - a * b := by
    dsimp [repairedPiece]
    rw [sub_mul, heb]
  constructor
  · rw [hd, add_mul, sub_mul, hbb, mul_assoc, hbb]
    noncomm_ring
  · calc
      b * (a + repairedPiece e a b) = b * a + (b * (e - a)) * b := by
        dsimp [repairedPiece]
        noncomm_ring
      _ = a + (b - a) * b := by rw [hba, mul_sub, hbe, hba]
      _ = a + repairedPiece e a b := by rw [sub_mul, hbb, hd]

/-- Complementing an idempotent inside an idempotent corner gives another
idempotent, orthogonal on both sides. Apply to the repaired cumulative sum. -/
theorem corner_complement {R : Type*} [Ring R] (e p : R)
    (hee : e * e = e) (hpp : p * p = p)
    (hep : e * p = p) (hpe : p * e = p) :
    (e - p) * (e - p) = e - p ∧ p * (e - p) = 0 ∧ (e - p) * p = 0 := by
  constructor
  · calc
      (e - p) * (e - p) = e * e - e * p - p * e + p * p := by noncomm_ring
      _ = e - p := by rw [hee, hep, hpe, hpp]; noncomm_ring
  constructor
  · rw [mul_sub, hpe, hpp, sub_self]
  · rw [sub_mul, hep, hpp, sub_self]

#print axioms repaired_piece_idempotent
#print axioms repaired_piece_left_orthogonal
#print axioms repaired_piece_right_orthogonal
#print axioms repaired_cumulative_idempotent
#print axioms repaired_cumulative_absorption
#print axioms corner_complement

end Theory307
