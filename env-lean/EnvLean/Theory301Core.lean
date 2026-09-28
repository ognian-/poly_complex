import Mathlib

namespace Theory301

/-- The total unsigned residue and pole recover the hidden positive mass.
Nonzero assumptions, not positivity, are sufficient for this algebra kernel. -/
theorem recover_mass (a m : ℝ) (ha : a ≠ 0) (hm : m ≠ 0) :
    (a^2 / m) / (a / m)^2 = m := by
  field_simp

/-- The same data recover the native stiffness coefficient. -/
theorem recover_stiffness (a m : ℝ) (ha : a ≠ 0) (hm : m ≠ 0) :
    (a^2 / m) / (a / m) = a := by
  field_simp

/-- Coincidence of two poles has an affine equation in the probe parameter. -/
theorem collision_equation (a b c d e : ℝ)
    (hc : 1 + e*c ≠ 0) (hd : 1 + e*d ≠ 0) :
    a/(1+e*c)=b/(1+e*d) ↔ a-b+e*(a*d-b*c)=0 := by
  rw [div_eq_div_iff hc hd]
  constructor <;> intro h <;> nlinarith

/-- A nonconstant affine collision equation excludes at most one probe. -/
theorem collision_unique (a b x y : ℝ) (hb : b ≠ 0)
    (hx : a+b*x=0) (hy : a+b*y=0) : x=y := by
  have h : b*(x-y)=0 := by nlinarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hb)

#print axioms recover_mass
#print axioms recover_stiffness
#print axioms collision_equation
#print axioms collision_unique
end Theory301
