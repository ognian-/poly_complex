import Mathlib

/- Reusable algebraic kernels only. The ordinary Baer/Zorn existence proof,
   cover topology and analytic boundary realization are not formalized here. -/
namespace Theory338

theorem right_inverse_commutation_kernel {G : Type*} [AddCommGroup G]
    (f r : G →+ G) (hr : ∀ z, f (r z) = z)
    (hc : ∀ z, r (f z) = f (r z)) (v : G) (hv : f v = 0) : v = 0 := by
  calc
    v = f (r v) := (hr v).symm
    _ = r (f v) := (hc v).symm
    _ = 0 := by simp [hv]

theorem split_normal_form_kernel {K I C : Type*}
    [AddCommGroup K] [AddCommGroup I] [AddCommGroup C]
    (v : K × I) : ((v.2, (0 : C)) : I × C) = 0 ↔ v.2 = 0 := by
  simp

theorem projection_filler_telescope {G : Type*} [AddCommGroup G]
    (direct first second : G) :
    direct - second = (direct - first) + (first - second) := by
  abel

#print axioms right_inverse_commutation_kernel
#print axioms split_normal_form_kernel
#print axioms projection_filler_telescope
end Theory338
