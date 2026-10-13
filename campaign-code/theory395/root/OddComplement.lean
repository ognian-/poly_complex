import Mathlib

/- Only the reusable ring kernel is formalized. The Chow realization,
   inversion symmetry, H1 action and cup obstruction are separate proofs. -/
theorem retained_odd_complement {R : Type*} [Ring R] (e f : R)
    (he : e * e = e) (hf : f * f = f) (hfe : f * e = 0) :
    (e + (1 - e) * f) * (e + (1 - e) * f) = e + (1 - e) * f := by
  have hfm : f * (1 - e) = f := by simp [mul_sub, hfe]
  have heg : e * ((1 - e) * f) = 0 := by
    rw [← mul_assoc]
    simp [mul_sub, he]
  have hge : ((1 - e) * f) * e = 0 := by simp [mul_assoc, hfe]
  have hgg : ((1 - e) * f) * ((1 - e) * f) = (1 - e) * f := by
    calc
      _ = (1 - e) * (f * (1 - e)) * f := by simp only [mul_assoc]
      _ = (1 - e) * f := by rw [hfm, mul_assoc, hf]
  simp only [add_mul, mul_add, he, heg, hge, hgg, add_zero, zero_add]

#print axioms retained_odd_complement
