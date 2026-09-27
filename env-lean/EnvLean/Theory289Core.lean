import Mathlib

/-! Reusable algebraic kernels. These do not formalize geometric residues,
infinite native fields, analytic Gamma bounds, or operator perturbation. -/
namespace Theory289

theorem opposite_period_injective (x y : ℂ)
    (hp : x + Complex.I*y = 0) (hm : x - Complex.I*y = 0) : x=0 ∧ y=0 := by
  have hx : x=0 := by linear_combination (hp+hm)/2
  refine ⟨hx, ?_⟩
  have hi : Complex.I*y=0 := by simpa [hx] using hp
  exact (mul_eq_zero.mp hi).resolve_left Complex.I_ne_zero

def twisted {R : Type*} [CommRing R] (f : R → R → R)
    (x y : R × R) : R × R := (x.1*y.1, x.1*y.2+x.2*y.1+f x.1 y.1)

theorem twisted_assoc {R : Type*} [CommRing R] (f : R → R → R)
    (hc : ∀ x y z, f x y*z+f (x*y) z=x*f y z+f x (y*z))
    (x y z : R × R) : twisted f (twisted f x y) z = twisted f x (twisted f y z) := by
  apply Prod.ext
  · simp [twisted, mul_assoc]
  · dsimp [twisted]
    linear_combination hc x.1 y.1 z.1

theorem algebra_section_criterion {R : Type*} [CommRing R]
    (f : R → R → R) (h : R → R) (x y : R) :
    twisted f (x,h x) (y,h y) = (x*y,h (x*y)) ↔
      x*h y+h x*y-h (x*y) = -f x y := by
  simp only [twisted, Prod.mk.injEq, true_and]
  constructor <;> intro hxy <;> linear_combination hxy

theorem noncentral_scalar_witness {K M : Type*} [Field K]
    [AddCommGroup M] [Module K M] (a : K) (m : M)
    (ha : a ≠ 0) (hm : m ≠ 0) : a • m ≠ 0 := by
  exact smul_ne_zero ha hm

#print axioms opposite_period_injective
#print axioms twisted_assoc
#print axioms algebra_section_criterion
#print axioms noncentral_scalar_witness
end Theory289
