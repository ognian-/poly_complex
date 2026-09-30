import Mathlib

/- Stable algebraic kernels, not formalizations of geometric or analytic claims. -/
namespace Theory334

theorem cup_edge_product_identity {R : Type*} [CommRing R] (a b c d : R) :
    b*d - (a+b)*(c+d) + a*c = -(a*d+b*c) := by ring

theorem binomial_numerator_identity {R : Type*} [CommRing R] (a b : R) :
    (a+b)*(a+b-1) - a*(a-1) - b*(b-1) = 2*a*b := by ring

theorem compact_escape_bound (b r t : ℕ) (h : max b r < t) :
    b < t ∧ r < t := by omega

theorem sobolev_radial_threshold (j s : ℝ) :
    j+1 < s ↔ 2*j+1-2*s < -1 := by constructor <;> intro h <;> linarith

end Theory334
#print axioms Theory334.cup_edge_product_identity
#print axioms Theory334.binomial_numerator_identity
#print axioms Theory334.compact_escape_bound
#print axioms Theory334.sobolev_radial_threshold
