import Mathlib

/- Stable noncommutative transport laws, not Baer existence or analytic Ward. -/
namespace Theory340

theorem gauge_composition {R : Type*} [Ring R]
    (bf af hf bg ag hg u v w : R) :
    bg * (hf + bf*u-v*af) + (hg+bg*v-w*ag)*af =
    (bg*hf+hg*af)+(bg*bf)*u-w*(ag*af) := by
  noncomm_ring

theorem identity_loop_gauge {R : Type*} [Ring R] (h u : R) :
    h + 1*u-u*1 = h := by simp

theorem three_arrow_defect {R : Type*} [Ring R]
    (af hf bg ag hg bh hh : R) :
    bh*(bg*hf+hg*af)+hh*(ag*af) =
    (bh*bg)*hf+(bh*hg+hh*ag)*af := by
  noncomm_ring

theorem annihilated_class_obstructs_gauge
    {R B K : Type*} [CommRing R] [AddCommGroup B] [AddCommGroup K]
    [Module R B] [Module R K] (h u : B →ₗ[R] K) (x : R) (v : B)
    (hx : x • v = 0) (hh : h v ≠ 0) : h v + x • u v ≠ 0 := by
  have hz : x • u v = 0 := by rw [← u.map_smul, hx, map_zero]
  simpa [hz] using hh

#print axioms gauge_composition
#print axioms identity_loop_gauge
#print axioms three_arrow_defect
#print axioms annihilated_class_obstructs_gauge
end Theory340
