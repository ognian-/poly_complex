import Mathlib

/-! Reusable noncommutative algebra kernels. No assertion about absolute cycle
periods, von Neumann analysis, or smooth completion is formalized here. -/
namespace Theory298

theorem nested_loss {R : Type*} [Ring R] (b a r : R) :
    1 - b*r*a = (1-b*a) + b*(1-r)*a := by noncomm_ring

theorem nested_projection {R : Type*} [Ring R] (a b r : R)
    (hab : a*b=1) (hr : r*r=r) :
    (b*r*a)*(b*r*a)=b*r*a := by
  calc
    (b*r*a)*(b*r*a)=b*r*(a*b)*r*a := by noncomm_ring
    _ = b*r*a := by rw [hab]; simp only [mul_one]; simp only [mul_assoc, hr]

theorem composed_curvature {R : Type*} [Ring R] (v d e q u : R) :
    v*d*q*e*u = v*(d*e)*u - v*d*(1-q)*e*u := by noncomm_ring

theorem left_inverse_image_idempotent {R : Type*} [Monoid R]
    (t s : R) (h : s*t=1) : (t*s)*(t*s)=t*s := by
  calc
    (t*s)*(t*s)=t*(s*t)*s := by simp only [mul_assoc]
    _ = t*s := by rw [h]; simp

#print axioms nested_loss
#print axioms nested_projection
#print axioms composed_curvature
#print axioms left_inverse_image_idempotent
end Theory298
