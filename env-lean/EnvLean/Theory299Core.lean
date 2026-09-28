import Mathlib

/-! Reusable metric algebra only: not the paper's global construction theorem,
geometric cycles, gauge reduction, or a spectral theorem. -/
namespace Theory299

theorem half_radius_relation (a b : ℝ) :
    ((a^2+a-b^2-b)/2)^2 =
      (a+b+1)^2 * ((a^2+a+b^2+b)/2+1/4-(a+b+1)^2/4) := by ring

theorem triangle_gram_det (p h : ℝ) : (p^2+h^2)*1-p*p=h^2 := by ring

theorem triangle_energy_split (p h l r v : ℝ) (hh : h ≠ 0) :
    h/2*((r-l)^2+((v-(1-p)*l-p*r)/h)^2) =
      h/2*(r-l)^2 + (v-(1-p)*l-p*r)^2/(2*h) := by
  field_simp

theorem positive_square_energy_zero (a b x y : ℝ) (ha : 0<a) (hb : 0<b) :
    a*x^2+b*y^2=0 ↔ x=0 ∧ y=0 := by
  constructor
  · intro h
    have hx : 0 ≤ a*x^2 := mul_nonneg (le_of_lt ha) (sq_nonneg x)
    have hy : 0 ≤ b*y^2 := mul_nonneg (le_of_lt hb) (sq_nonneg y)
    have hxx : x^2=0 := by nlinarith
    have hyy : y^2=0 := by nlinarith
    constructor <;> nlinarith [sq_nonneg x, sq_nonneg y]
  · rintro ⟨rfl,rfl⟩; simp

#print axioms half_radius_relation
#print axioms triangle_gram_det
#print axioms triangle_energy_split
#print axioms positive_square_energy_zero
end Theory299
