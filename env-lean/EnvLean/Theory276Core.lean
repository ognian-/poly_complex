import Mathlib.Tactic

/-! Reusable algebra kernels only. No formal claim about Chow groups,
native solid categories, the Dyson integral, or analytic convergence. -/
namespace Theory276

theorem distinct_scalar_intertwiner {K V W : Type*} [Field K]
    [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    (a b : K) (hab : b ≠ a) (f : V →ₗ[K] W)
    (commutes : ∀ x, b • f x = a • f x) : f = 0 := by
  ext x
  have hz : (b - a) • f x = 0 := by
    rw [sub_smul, commutes, sub_self]
  exact (smul_eq_zero.mp hz).resolve_left (sub_ne_zero.mpr hab)

theorem bezout_denominator_inverse {R : Type*} [CommRing R]
    (a b r s z : R) (bezout : r*a+s*b=1) (slope : a=b*z) :
    b*(r*z+s)=1 := by
  calc
    b*(r*z+s) = r*(b*z)+s*b := by ring
    _ = r*a+s*b := by rw [← slope]
    _ = 1 := bezout

theorem residual_sum_transport {V : Type*} [AddCommGroup V]
    (x y u v : V) (hx : x+u=0) (hy : y+v=0) : x-y= v-u := by
  have hxu : x = -u := eq_neg_of_add_eq_zero_left hx
  have hyv : y = -v := eq_neg_of_add_eq_zero_left hy
  rw [hxu, hyv]
  abel

theorem support_functional_descent {K V W : Type*} [Field K]
    [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    (j : V →ₗ[K] W) (ell : V →ₗ[K] K)
    (h : LinearMap.ker j ≤ LinearMap.ker ell)
    (x y : V) (same : j x = j y) : ell x = ell y := by
  have hxy : x-y ∈ LinearMap.ker j := by
    simp only [LinearMap.mem_ker, map_sub, same, sub_self]
  have he : ell (x-y)=0 := h hxy
  simpa only [map_sub, sub_eq_zero] using he

#print axioms distinct_scalar_intertwiner
#print axioms bezout_denominator_inverse
#print axioms residual_sum_transport
#print axioms support_functional_descent
end Theory276
