import Mathlib

/-! Local reusable algebra; no geometric cycle or spectral theorem is inferred. -/
namespace Theory300

theorem singular_norm (u v R : ℝ) (h : v-u=1) (q : u*v+R^2=0) :
    u^2+v^2+2*R^2=1 := by nlinarith [sq_nonneg (v-u)]

theorem two_point_variance (x y : ℝ) :
    (x-(x+y)/2)^2+(y-(x+y)/2)^2=(x-y)^2/2 := by ring

theorem three_point_variance (x y z : ℝ) :
    3*(x^2+y^2+z^2)-(x+y+z)^2=(x-y)^2+(x-z)^2+(y-z)^2 := by ring

theorem hodge_multiplicity (d1 d2 d3 : ℤ)
    (h1 : -3*d1-2*d2-d3=0) (h2 : d1+2*d2-d3=0) :
    d2 = -d1 ∧ d3 = -d1 := by omega

#print axioms singular_norm
#print axioms two_point_variance
#print axioms three_point_variance
#print axioms hodge_multiplicity
end Theory300
