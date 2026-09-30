import Mathlib

/-! Stable finite algebraic kernels. No formal assertion about analytic theta
degeneration, arbitrary Hodge cycles, infinite operator limits or Kummer
regulators. The ordinary Lean kernel checks exactly the statements below. -/
namespace Theory327

theorem incident_boundary_telescopes {G : Type*} [AddCommGroup G] (a b c : G) :
    (b-a)+(c-b)=c-a := by abel

theorem tensor_rank_two_obstruction (a b c d : ℚ)
    (h11 : a*c=1) (h12 : a*d=0) (h21 : b*c=0) (h22 : b*d=1) : False := by
  have H : (a*c)*(b*d)=(a*d)*(b*c) := by ring
  rw [h11,h22,h12,h21] at H
  norm_num at H

theorem gram_determinant {R : Type*} [CommRing R] (a b c d : R) :
    (a^2+c^2)*(b^2+d^2)-(a*b+c*d)^2=(a*d-b*c)^2 := by ring

theorem complementary_gram {R : Type*} [CommRing R] (a b c d : R) :
    (d^2+b^2, -(c*d+a*b), a^2+c^2) =
    (b^2+d^2, -(a*b+c*d), a^2+c^2) := by
  congr 1 <;> ring

theorem marked_isogeny_adjugate :
    (1*(-2)+(-2)*1 : ℤ) = -4 ∧ (1^2+(-2)^2 : ℤ)=5 := by norm_num

theorem genus_fold_residual : (9-6+1 : ℤ) + 6 = 1+(5*5-4*4) := by norm_num

theorem nonsplit_tangent_two (a b : ℝ) (hs : a+b=4) (hp : a*b=5) : False := by
  nlinarith [sq_nonneg (a-b)]

theorem nonsplit_tangent_three (a b : ℝ) (hs : a+b=5) (hp : a*b=7) : False := by
  nlinarith [sq_nonneg (a-b)]

#print axioms incident_boundary_telescopes
#print axioms tensor_rank_two_obstruction
#print axioms gram_determinant
#print axioms complementary_gram
#print axioms marked_isogeny_adjugate
#print axioms genus_fold_residual
#print axioms nonsplit_tangent_two
#print axioms nonsplit_tangent_three
end Theory327
