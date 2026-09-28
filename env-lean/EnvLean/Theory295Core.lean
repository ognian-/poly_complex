import Mathlib

/-! Stable algebraic kernels only, not a formalization of Chow groups,
residue calculus, analytic contours or the octic correspondence. -/
namespace Theory295

theorem secondary_reduction {R : Type*} [Ring R]
    (B D Z eta C F dBC : R)
    (hF : F = B+B+D*C)
    (hd : dBC = (Z+D*eta)*C-B*(eta+eta)) :
    F*eta-Z*C = -dBC+D*(C*eta+eta*C) := by
  rw [hF, hd]
  noncomm_ring

theorem quadratic_anti_part {R : Type*} [Ring R]
    (B theta d u delta : R)
    (hu : u = 1-theta-theta)
    (hsq : u*u = delta)
    (hcentral : B*delta = delta*B)
    (hd : d = (B*theta-theta*B)*u) :
    d+d = u*B*u-delta*B := by
  have h : (B*theta-theta*B)*u + (B*theta-theta*B)*u =
      u*B*u-B*(u*u) := by
    rw [hu]
    noncomm_ring
  simpa [hd, hsq, hcentral] using h

theorem two_pole_cancellation {K : Type*} [Field K]
    (A B t e : K) :
    A/e + B/(-e)*t = (A-B*t)/e := by
  simp only [div_neg]
  ring

theorem transport_retraction {V : Type*} [AddCommGroup V]
    {W : Type*} [AddCommGroup W] (f : V →+ W) (g : W →+ V)
    (h : ∀ v, g (f v) = v) (v : V) : f v = 0 ↔ v = 0 := by
  constructor
  · intro hv
    have hh := h v
    rw [hv, map_zero] at hh
    exact hh.symm
  · intro hv
    simp [hv]

#print axioms secondary_reduction
#print axioms quadratic_anti_part
#print axioms two_pole_cancellation
#print axioms transport_retraction

end Theory295
