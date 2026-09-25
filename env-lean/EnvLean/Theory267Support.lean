import Mathlib

/-!
The reusable support-descent kernel.  These are module statements about
SUPPLIED maps, not a formalization of Chow groups, specialization, nearby
cycles, or the quadric/octics geometry in Theory267.
-/
namespace Theory267

variable {R V W K : Type*} [Ring R]
  [AddCommGroup V] [AddCommGroup W] [AddCommGroup K]
  [Module R V] [Module R W] [Module R K]

/-- A detector factors through the image of a contraction exactly when it
annihilates that contraction's kernel.  No field or dimension hypothesis is
needed for descent to the image (as opposed to extension to all of W). -/
theorem detector_descends_to_image_iff
    (c : V →ₗ[R] W) (ell : V →ₗ[R] K) :
    (∃ d : LinearMap.range c →ₗ[R] K, d.comp c.rangeRestrict = ell) ↔
      LinearMap.ker c ≤ LinearMap.ker ell := by
  constructor
  · rintro ⟨d, hd⟩ v hv
    change ell v = 0
    have hcv : c v = 0 := hv
    have hzero : c.rangeRestrict v = 0 := Subtype.ext hcv
    calc
      ell v = (d.comp c.rangeRestrict) v := congrArg (fun f : V →ₗ[R] K => f v) hd.symm
      _ = d 0 := by rw [LinearMap.comp_apply, hzero]
      _ = 0 := map_zero d
  · intro h
    refine ⟨((LinearMap.ker c).liftQ ell h).comp
      c.quotKerEquivRange.symm.toLinearMap, ?_⟩
    ext v
    simp only [LinearMap.comp_apply, LinearEquiv.coe_coe]
    change (LinearMap.ker c).liftQ ell h
      (c.quotKerEquivRange.symm ⟨c v, LinearMap.mem_range_self c v⟩) = ell v
    rw [LinearMap.quotKerEquivRange_symm_apply_image]
    rfl

/-- The descended detector on the actual image is unique.  The matrix
producer's noncanonical choice only concerns extension beyond that image. -/
theorem descended_detector_unique
    (c : V →ₗ[R] W) (ell : V →ₗ[R] K)
    (d₁ d₂ : LinearMap.range c →ₗ[R] K)
    (h₁ : d₁.comp c.rangeRestrict = ell)
    (h₂ : d₂.comp c.rangeRestrict = ell) : d₁ = d₂ := by
  ext y
  obtain ⟨v, hv⟩ := y.property
  have hy : c.rangeRestrict v = y := Subtype.ext hv
  have heq : (d₁.comp c.rangeRestrict) v = (d₂.comp c.rangeRestrict) v := by
    rw [h₁, h₂]
  simpa only [LinearMap.comp_apply, hy] using heq

/-- A single lost-support witness obstructs descent, without finite-dimensional
or scalar-detector hypotheses. -/
theorem lost_support_obstructs_descent
    (c : V →ₗ[R] W) (ell : V →ₗ[R] K) (v : V)
    (hcv : c v = 0) (hell : ell v ≠ 0) :
    ¬ ∃ d : LinearMap.range c →ₗ[R] K, d.comp c.rangeRestrict = ell := by
  intro h
  have hker := (detector_descends_to_image_iff c ell).mp h
  exact hell (hker hcv)

/-- Any extension to the whole target is also ruled out by a lost witness. -/
theorem lost_support_obstructs_target_factorization
    (c : V →ₗ[R] W) (ell : V →ₗ[R] K) (v : V)
    (hcv : c v = 0) (hell : ell v ≠ 0) :
    ¬ ∃ d : W →ₗ[R] K, d.comp c = ell := by
  rintro ⟨d, hd⟩
  apply hell
  calc
    ell v = (d.comp c) v := congrArg (fun f : V →ₗ[R] K => f v) hd.symm
    _ = d 0 := by rw [LinearMap.comp_apply, hcv]
    _ = 0 := map_zero d

#print axioms detector_descends_to_image_iff
#print axioms descended_detector_unique
#print axioms lost_support_obstructs_descent
#print axioms lost_support_obstructs_target_factorization

end Theory267
