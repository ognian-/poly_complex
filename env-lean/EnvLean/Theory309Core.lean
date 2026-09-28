import Mathlib

namespace Theory309
variable {R : Type*} [Ring R]

/-- Compression by the target idempotent makes a factor through the source
into a genuine retract. Raw `v*u` need not be idempotent. -/
theorem source_projector (u v e : R) (he : e * e = e) (huv : u * v = e) :
    (v * e * u) * (v * e * u) = v * e * u := by
  calc
    (v * e * u) * (v * e * u) = v * e * (u * v) * e * u := by noncomm_ring
    _ = v * e * e * e * u := by rw [huv]
    _ = v * e * u := by simp only [mul_assoc, he]

theorem retract_forward_backward (u v e : R) (he : e * e = e) (huv : u * v = e) :
    (e * u) * (v * e) = e := by
  calc
    (e * u) * (v * e) = e * (u * v) * e := by noncomm_ring
    _ = e := by rw [huv, he, he]

theorem retract_backward_forward (u v e : R) (he : e * e = e) :
    (v * e) * (e * u) = v * e * u := by
  calc
    (v * e) * (e * u) = v * (e * e) * u := by noncomm_ring
    _ = v * e * u := by rw [he]

theorem source_support (u v e : R) (he : e * e = e) (huv : u * v = e) :
    (e * u) * (v * e * u) = e * u := by
  calc
    (e * u) * (v * e * u) = e * (u * v) * e * u := by noncomm_ring
    _ = e * u := by rw [huv, he, he]

#print axioms source_projector
#print axioms retract_forward_backward
#print axioms retract_backward_forward
#print axioms source_support
end Theory309
