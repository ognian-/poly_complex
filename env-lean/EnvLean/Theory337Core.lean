import Mathlib

/- Stable algebraic kernels only. No kernel-checked topology, covering
   realization, heat asymptotic or global conjecture is asserted. -/
namespace Theory337

theorem filtration_cocycle {G : Type*} [AddCommGroup G] (a b c : G) :
    (a - b) + (b - c) = a - c := by
  abel

theorem splitting_coordinate_transport {G : Type*} [AddCommGroup G]
    (y a b : G) : (y - (a - b)) + a = y + b := by
  abel

theorem normalized_transfer_cancel (d x : ℚ) (hd : d ≠ 0) :
    (d * x) / d = x := by
  field_simp

theorem four_sheet_integral_denominator (x : ℤ) : 4 * x ≠ 1 := by
  omega

#print axioms filtration_cocycle
#print axioms splitting_coordinate_transport
#print axioms normalized_transfer_cancel
#print axioms four_sheet_integral_denominator

end Theory337
