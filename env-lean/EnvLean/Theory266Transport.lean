import Mathlib

namespace Theory266

variable {V W : Type*} [AddCommGroup V] [AddCommGroup W]
  [Module ℚ V] [Module ℚ W]

theorem image_not_in_range_of_equivariant_retraction
    (J : V →ₗ[ℚ] W) (r : W →ₗ[ℚ] V)
    (Ns : V →ₗ[ℚ] V) (Nt : W →ₗ[ℚ] W)
    (hrJ : ∀ v, r (J v) = v) (hrN : ∀ w, r (Nt w) = Ns (r w))
    (v : V) (hv : v ∉ LinearMap.range Ns) : J v ∉ LinearMap.range Nt := by
  rintro ⟨w, hw⟩
  apply hv
  refine ⟨r w, ?_⟩
  calc
    Ns (r w) = r (Nt w) := (hrN w).symm
    _ = r (J v) := congrArg r hw
    _ = v := hrJ v

theorem transported_detector_annihilates
    {K : Type*} [AddCommGroup K] [Module ℚ K]
    (r : W →ₗ[ℚ] V) (P : V →ₗ[ℚ] K)
    (Ns : V →ₗ[ℚ] V) (Nt : W →ₗ[ℚ] W)
    (hrN : ∀ w, r (Nt w) = Ns (r w)) (hP : ∀ v, P (Ns v) = 0) :
    ∀ w, (P.comp r) (Nt w) = 0 := by
  intro w
  change P (r (Nt w)) = 0
  rw [hrN w, hP]

theorem transported_detector_retains_value
    {K : Type*} [AddCommGroup K] [Module ℚ K]
    (J : V →ₗ[ℚ] W) (r : W →ₗ[ℚ] V) (P : V →ₗ[ℚ] K)
    (hrJ : ∀ v, r (J v) = v) (v : V) : (P.comp r) (J v) = P v := by
  change P (r (J v)) = P v
  rw [hrJ v]

#print axioms image_not_in_range_of_equivariant_retraction
#print axioms transported_detector_annihilates
#print axioms transported_detector_retains_value

end Theory266
