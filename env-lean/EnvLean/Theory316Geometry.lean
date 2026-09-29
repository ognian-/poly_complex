import Mathlib

namespace Theory316Geometry

/-- The algebraic cancellation underlying closedness of the triple defect.
The differential Leibniz rule and the actual cup-one equations are separate
geometric inputs; no simplicial realization is claimed by this kernel. -/
theorem triple_defect_closed_kernel {R : Type*} [Ring R] (a b c : R) :
    a*(b*c-c*b) - b*(a*c-c*a) + c*(a*b-b*a)
      - (a*b-b*a)*c + (a*c-c*a)*b - (b*c-c*b)*a = 0 := by
  noncomm_ring

/-- Three-face totalization with signed boundary, pair correction and a
genuine third correction. Nil products are supplied by face-count grading. -/
theorem corrected_three_face_square {R : Type*} [Ring R] (d f g k : R)
    (dd : d*d = 0) (df : d*f+f*d = 0)
    (pair : f*f+d*g+g*d = 0)
    (triple : f*g+g*f = d*k+k*d)
    (fk : f*k = 0) (kf : k*f = 0) (gg : g*g = 0)
    (gk : g*k = 0) (kg : k*g = 0) (kk : k*k = 0) :
    (d+f+g-k)*(d+f+g-k) = 0 := by
  calc
    (d+f+g-k)*(d+f+g-k) = d*d + (d*f+f*d)
        + (f*f+d*g+g*d) + ((f*g+g*f)-(d*k+k*d))
        - f*k-k*f+g*g-g*k-k*g+k*k := by noncomm_ring
    _ = 0 := by
      rw [dd, df, pair, triple, fk, kf, gg, gk, kg, kk]
      noncomm_ring

#print axioms triple_defect_closed_kernel
#print axioms corrected_three_face_square

end Theory316Geometry
