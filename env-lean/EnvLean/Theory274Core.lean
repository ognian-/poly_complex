import Mathlib.Tactic

/-! Reusable transport and factorization kernels. These do not formalize
the Chow resolution, the solid category, or Mellin convergence. -/
namespace Theory274

variable {V W U : Type*} [AddCommGroup V] [Module ℚ V]
  [AddCommGroup W] [Module ℚ W] [AddCommGroup U] [Module ℚ U]

theorem commuting_transport_preserves_minus (d g : V →ₗ[ℚ] V)
    (hc : d.comp g = g.comp d) (v : V) (hv : d v = -v) :
    d (g v) = -(g v) := by
  have h := LinearMap.congr_fun hc v
  simpa only [LinearMap.comp_apply, hv, map_neg] using h

theorem injective_transport_nonzero (g : V →ₗ[ℚ] W)
    (hg : Function.Injective g) (v : V) (hv : v ≠ 0) : g v ≠ 0 := by
  intro h
  apply hv
  apply hg
  simpa only [map_zero] using h

theorem factor_through_killed_map (q : W →ₗ[ℚ] U)
    (b : V →ₗ[ℚ] W) (a : U →ₗ[ℚ] V) (h : q.comp b = 0) :
    q.comp (b.comp a) = 0 := by
  ext x
  have hx := LinearMap.congr_fun h (a x)
  simpa only [LinearMap.comp_apply, LinearMap.zero_apply] using hx

theorem two_rate_partial_fraction (a b s : ℚ)
    (hab : b-a ≠ 0) (has : a-s ≠ 0) (hbs : b-s ≠ 0) :
    (a*b/(b-a))*(1/(a-s)-1/(b-s)) = a*b/((a-s)*(b-s)) := by
  field_simp
  ring

theorem proportional_coordinates {ι : Type*} (x y : ι → ℚ) (k : ι)
    (hx : x k ≠ 0) (h : ∀ j, y j * x k = y k * x j) :
    ∀ j, y j = (y k / x k) * x j := by
  intro j
  calc
    y j = (y j * x k) / x k := by field_simp
    _ = (y k * x j) / x k := by rw [h j]
    _ = (y k / x k) * x j := by ring

#print axioms commuting_transport_preserves_minus
#print axioms injective_transport_nonzero
#print axioms factor_through_killed_map
#print axioms two_rate_partial_fraction
#print axioms proportional_coordinates
end Theory274
