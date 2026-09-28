import Mathlib

namespace Theory315Geometry

/-- Algebraic core of a two-face homotopy-coherent total differential.
`d` is already the signed ordinary boundary. The hypotheses retain the
actual homotopy rather than assert strict commuting faces. -/
theorem corrected_two_face_square
    {R : Type*} [Ring R] (d f h : R)
    (d_square : d*d = 0) (mixed : d*f+f*d = 0)
    (curvature : f*f = d*h+h*d)
    (face_homotopy : f*h = 0) (homotopy_face : h*f = 0)
    (homotopy_square : h*h = 0) :
    (d+f-h)*(d+f-h) = 0 := by
  calc
    (d+f-h)*(d+f-h) = d*d + (d*f+f*d) + (f*f-(d*h+h*d))
        - (f*h+h*f) + h*h := by noncomm_ring
    _ = 0 := by
      rw [d_square, mixed, curvature, face_homotopy, homotopy_face, homotopy_square]
      noncomm_ring

/-- Degree-(2,2) cup-one coboundary identity on one ordered 4-simplex.
Closedness is supplied by the needed cocycle equations meeting vertex0.
This verifies the coefficient/sign kernel, not a general cap construction. -/
theorem cup_one_coboundary
    {R : Type*} [CommRing R]
    (a012 a013 a014 a023 a024 a034 a124 a134 a234 : R)
    (b012 b013 b014 b023 b024 b034 b123 b124 b134 b234 : R)
    (ha124 : a124 = a024-a014+a012)
    (ha134 : a134 = a034-a014+a013)
    (ha234 : a234 = a034-a024+a023)
    (hb123 : b123 = b023-b013+b012)
    (hb124 : b124 = b024-b014+b012)
    (hb134 : b134 = b034-b014+b013)
    (hb234 : b234 = b034-b024+b023) :
    (a124*b234-a134*b123) - (a024*b234-a034*b023)
      + (a014*b134-a034*b013) - (a014*b124-a024*b012)
      + (a013*b123-a023*b012) = a012*b234-b012*a234 := by
  rw [ha124, ha134, ha234, hb123, hb124, hb134, hb234]
  ring

#print axioms corrected_two_face_square
#print axioms cup_one_coboundary

end Theory315Geometry
