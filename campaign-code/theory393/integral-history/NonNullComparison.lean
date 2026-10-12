import Mathlib

/-- A primitive integral observer obstructs nullhomotopy on an actual source cycle.
This kernel does not construct the source cycle, coefficient map, or topology. -/
theorem primitive_observer_not_nullhomotopic
    {A B C D : Type*}
    [AddCommGroup A] [Module ℤ A] [AddCommGroup B] [Module ℤ B]
    [AddCommGroup C] [Module ℤ C] [AddCommGroup D] [Module ℤ D]
    (d : A →ₗ[ℤ] B) (boundary : D →ₗ[ℤ] C)
    (f : A →ₗ[ℤ] C) (observer : C →ₗ[ℤ] ℤ) (cycle : A)
    (hcycle : d cycle = 0)
    (hboundary : ∀ z, observer (boundary z) = 0)
    (hprimitive : observer (f cycle) = 1) :
    ¬ ∃ (h : A →ₗ[ℤ] D) (k : B →ₗ[ℤ] C),
        ∀ x, f x = boundary (h x) + k (d x) := by
  rintro ⟨h, k, hhomotopy⟩
  have hz : observer (f cycle) = 0 := by
    rw [hhomotopy cycle, map_add, hcycle, map_zero, map_zero,
      hboundary (h cycle), add_zero]
  omega
